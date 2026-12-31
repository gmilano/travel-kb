#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-D3` -- mi propio clasificador miraba SOLO los campos POSTERIORES a la cadena de
ausencia. `repos/foundations.md:3557` y `:7164` traen la familia ANTES de la cadena, en el
MISMO campo, y salieron «afirmacion viva» siendo correcciones ya hechas.
Es `143-D5` (frontera por un solo lado) cometido en la pasada que lo audita.
Regla simetrica: la familia cuenta este donde este en la fila. CERO RED."""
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
DE_PATENTE   = re.compile(r"sin\s+concesi[oó]n\s+de\s+patente", re.I)
SOBRE_LA_API = re.compile(r"(la\s+API|el\s+badge|la\s+insignia)[^|]{0,60}"
                          r"(sin\s+licencia|lo\s+deja\s+sin|sin\s+concesi[oó]n)", re.I)
OTRO_REPO    = re.compile(r"\(`?[A-Za-z0-9._-]+`?,\s*sin\s+licencia\)", re.I)

def campos(l):
    p=l.rstrip("\n").split("|")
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

print("=== CONTROLES DE LA REGLA SIMETRICA (las dos que `144-D3` dejo pasar) ===")
for f,n,esp in [("repos/foundations.md",3557,"familia ANTES, debe ser CORRECCION"),
                ("repos/foundations.md",7164,"familia ANTES, debe ser CORRECCION"),
                ("verticals/solutions.md",2610,"sin familia, debe ser AFIRMACION VIVA")]:
    l=open(f,encoding="utf-8").read().split("\n")[n-1]
    print(f"   {f}:{n:<6} familia_en_fila={bool(FAM.search(l))!s:5s}  ({esp})")
print()

filas=[]
for f in FICHEROS:
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        if not l.startswith("|") or not AUS.search(l): continue
        if not slugs_de(l): continue
        filas.append({"fichero":f,"linea":n,"slugs":slugs_de(l),"n_campos":len(campos(l)),
                      "fam":bool(FAM.search(l)),"cita":bool(CITA.search(l)),
                      "de_patente":bool(DE_PATENTE.search(l)),
                      "sobre_api":bool(SOBRE_LA_API.search(l)),
                      "otro_repo":bool(OTRO_REPO.search(l)),"texto":l})
def clase(r):
    if r["cita"]:       return "CITA de otra celda de esta KB"
    if r["de_patente"]: return "OTRO SUSTANTIVO («de patente»)"
    if r["sobre_api"]:  return "VEREDICTO DE LA API/badge, no del repo"
    if r["otro_repo"]:  return "AUSENCIA DE OTRO REPO nombrado en prosa"
    if r["fam"]:        return "CORRECCION YA HECHA (la fila trae la familia)"
    return "AFIRMACION VIVA Y DESNUDA"

cnt=collections.Counter(clase(r) for r in filas)
print("=== RE-ENUMERACION SIMETRICA (la respuesta de la nominacion 1) ===")
print(f"   filas que casan el vocabulario de ausencia: {len(filas)}\n")
for k,v in cnt.most_common():
    print(f"   {v:5d}  {v*100.0/len(filas):5.1f} %   {k}")
vivas=[r for r in filas if clase(r)=="AFIRMACION VIVA Y DESNUDA"]
print(f"\n   >>> POBLACION REAL DE AUSENCIA: {len(vivas)} filas, "
      f"{len({s for r in vivas for s in r['slugs']})} slugs distintos")
print(f"   >>> INFLACION del denominador heredado: "
      f"{len(filas)-len(vivas)} filas = {(len(filas)-len(vivas))*100.0/len(filas):.1f} %")
json.dump({"filas":len(filas),"reparto":dict(cnt),"vivas":len(vivas),
           "slugs_vivas":sorted({s for r in vivas for s in r['slugs']}),
           "lista_vivas":[{k:v for k,v in r.items() if k!="texto"} for r in vivas]},
          open("compose/code/p144-retirada/simetrico144.json","w"),indent=1,ensure_ascii=False)
