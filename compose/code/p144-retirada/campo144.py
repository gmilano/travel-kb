#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-D2` / `Patron 308` -- EN QUE CAMPO de la fila vive la cadena de ausencia.

Las cuatro pasadas que describieron `Patron 294` contaron FILAS. Una fila de tabla
markdown tiene CAMPOS, y en esta KB el campo que dice «sin concesion» es, casi siempre,
la COLUMNA «lo que deciamos» de una tabla de correccion, cuya columna siguiente trae la
familia verdadera. Retirar ese campo BORRA LA PRUEBA de que la correccion ocurrio.
CERO RED.
"""
import re, json, collections

FICHEROS = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
AUS = re.compile(r"(sin\s+(archivo\s+de\s+)?licencia|sin\s+fichero\s+de\s+(licencia|concesi[oó]n)"
                 r"|sin\s+concesi[oó]n|no\s+(tiene|hay)\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)"
                 r"|no\s+(tiene|hay)\s+licencia|SIN\s+ARCHIVO\s+DE\s+LICENCIA)", re.I)
CITA = re.compile(r"\b(agents|repos|verticals|intel|compose)/[a-z_]+\.md:\d+")
SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
NO_REPO = {"orgs","topics","search","features","apps","settings","about","pricing",
           "collections","sponsors","login","marketplace"}
FAM = re.compile(r"\b(MIT|Apache-?2\.0|BSD-?[234]-Clause|AGPL-?3\.0|GPL-?3\.0(?:-or-later)?|GPL-?2\.0"
                 r"|LGPL-?3\.0|LGPL-?2\.1|MPL-?2\.0|OSL-?3\.0|AFL-?3\.0|EPL-?2\.0|ISC|Unlicense|Zlib"
                 r"|CC0(?:-1\.0)?|CC[- ]?BY(?:-NC)?(?:-SA)?(?:-ND)?(?:[- ]?[34]\.0)?|EUPL-?1\.2"
                 r"|UPL-?1\.0|ODbL(?:-1\.0)?|ODC-?BY|PDDL|Artistic-?2\.0|WTFPL)\b", re.I)

# --- las tres causas de FALSO POSITIVO que esta pasada descubre -------------------
DE_PATENTE = re.compile(r"sin\s+concesi[oó]n\s+de\s+patente", re.I)            # otro sustantivo
SOBRE_LA_API = re.compile(r"(la\s+API|el\s+badge|la\s+insignia)[^|]{0,60}"
                          r"(sin\s+licencia|lo\s+deja\s+sin|sin\s+concesi[oó]n)", re.I)
OTRO_REPO = re.compile(r"\(`?[A-Za-z0-9._-]+`?,\s*sin\s+licencia\)", re.I)      # «(X, sin licencia)»

def campos(l):
    p = l.rstrip("\n").split("|")
    if p and p[0].strip()=="": p=p[1:]
    if p and p[-1].strip()=="": p=p[:-1]
    return p
def slugs_de(t):
    out=[]
    for o,r in SLUG.findall(t):
        if o.lower() in NO_REPO: continue
        r=r[:-4] if r.endswith(".git") else r
        s=f"{o}/{r}"
        if s not in out: out.append(s)
    return out

print("=== CONTROLES DE LAS TRES CAUSAS, ANTES DEL VEREDICTO (mismas regex) ===")
ctl = [("POS DE_PATENTE", "| x | atribuir y derivar, SIN concesión de patente | 933 |", DE_PATENTE, True),
       ("NEG DE_PATENTE", "| x | 🔴 SIN LICENCIA · no hay fichero | 0 |",               DE_PATENTE, False),
       ("POS SOBRE_API",  "| x | `None` | ✅ MIT | la API lo deja sin licencia |",       SOBRE_LA_API, True),
       ("NEG SOBRE_API",  "| x | sin concesión | ✅ MIT | restrictiva |",                SOBRE_LA_API, False),
       ("POS OTRO_REPO",  "| x | plugins propio (`AIS-Catcher-PLUGINS`, sin licencia) |",OTRO_REPO, True),
       ("NEG OTRO_REPO",  "| x | 🔴 SIN LICENCIA · la API lo etiqueta MIT |",            OTRO_REPO, False)]
for nom, linea, rx, esp in ctl:
    got = bool(rx.search(linea))
    print(f"   {nom:16s} -> {got!s:5s}  esperado {esp!s:5s}  {'OK' if got==esp else '🔴 FALLA'}")
print()

filas=[]
for f in FICHEROS:
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        if not l.startswith("|") or not AUS.search(l): continue
        ss=slugs_de(l)
        if not ss: continue
        cs=campos(l)
        # campo donde vive la ausencia, y si un campo POSTERIOR trae familia
        idx=[i for i,c in enumerate(cs) if AUS.search(c)]
        i0=idx[0] if idx else -1
        fam_despues = any(FAM.search(cs[j]) for j in range(i0+1,len(cs))) if i0>=0 else False
        filas.append({"fichero":f,"linea":n,"slugs":ss,"campo_aus":i0,"n_campos":len(cs),
                      "fam_despues":fam_despues,"cita":bool(CITA.search(l)),
                      "de_patente":bool(DE_PATENTE.search(l)),
                      "sobre_api":bool(SOBRE_LA_API.search(l)),
                      "otro_repo":bool(OTRO_REPO.search(l)),"texto":l})

def clase(r):
    if r["cita"]:        return "CITA de otra celda"
    if r["de_patente"]:  return "OTRO SUSTANTIVO (de patente)"
    if r["sobre_api"]:   return "VEREDICTO DE LA API, no del repo"
    if r["otro_repo"]:   return "AUSENCIA DE OTRO REPO"
    if r["fam_despues"]: return "COLUMNA «antes» de tabla de correccion"
    return "AFIRMACION VIVA"

cnt=collections.Counter(clase(r) for r in filas)
print("=== `144-D2` -- REPARTO DE LAS FILAS QUE CASAN EL VOCABULARIO DE AUSENCIA ===")
print(f"   filas que casan el vocabulario: {len(filas)}\n")
for k,v in cnt.most_common():
    print(f"   {v:5d}  {v*100.0/len(filas):5.1f} %   {k}")
print()
vivas=[r for r in filas if clase(r)=="AFIRMACION VIVA"]
print(f"   >>> AFIRMACIONES VIVAS DE AUSENCIA: {len(vivas)} de {len(filas)}")
print()
print("=== DISTRIBUCION DEL CAMPO donde vive la ausencia (1 = primera columna) ===")
for k,v in sorted(collections.Counter(r["campo_aus"]+1 for r in filas).items()):
    print(f"   campo {k}: {v}")
json.dump({"filas":len(filas),"reparto":dict(cnt),"vivas":len(vivas),
           "lista_vivas":[{k:v for k,v in r.items() if k!="texto"} for r in vivas]},
          open("compose/code/p144-retirada/campo144.json","w"),indent=1,ensure_ascii=False)
