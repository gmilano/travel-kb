#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pasada 145 — `145-P5`: escribir la OBLIGACION DE PRODUCTO en las filas que la heredan
(`Receta P144-2`, nominacion 4 de la 144). CERO RED.

🔴 `145-D3`: las 103 referencias de `obligacion144.json` son `fichero:linea` y `145-P4` acaba
de INSERTAR lineas en dos de los tres ficheros (+1 en repos/foundations.md tras la 797, +3 en
verticals/solutions.md). Toda referencia por linea posterior a una insercion esta CORRIDA.
Por eso las filas se RE-DERIVAN contra HEAD con la MISMA regex, no se leen del artefacto.

`OBLIG`, `NO_OBLIG` y `DICE_OBLIG` se copian LITERAL de obligacion144.py.
"""
import re, sys, json, collections

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+)')
OBLIG = re.compile(r'\b(CC[- ]?BY(?:[- ]?SA|[- ]?NC)?(?:[- ]?[34]\.0)?|ODbL(?:-1\.0)?|'
                   r'ODC-?BY|GFDL|OpenStreetMap)\b', re.I)
NO_OBLIG = re.compile(r'\b(CC0(?:-1\.0)?|PDDL|MIT-0)\b', re.I)
DICE_OBLIG = re.compile(r'atribu(ir|ci[oó]n)\s+en\s+(la\s+)?(UI|interfaz|producto)|'
                        r'compartir\s+la\s+base\s+(de\s+datos\s+)?derivada|'
                        r'share[- ]alike\s+de\s+datos|obligaci[oó]n\s+de\s+producto', re.I)
MARCA = "⚖️ Obligación de producto:"

def deber(linea):
    """El DEBER CONCRETO, por familia. No una etiqueta generica."""
    fams = {m.group(0).upper().replace(" ", "-") for m in OBLIG.finditer(linea)}
    nc = any("NC" in f for f in fams)
    sa = any("SA" in f for f in fams) or any("ODBL" in f for f in fams)
    osm = any("OPENSTREETMAP" in f for f in fams)
    gfdl = any("GFDL" in f for f in fams)
    partes = []
    if nc:
        partes.append("🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, "
                      "no un deber que se pueda cumplir")
    if sa or osm:
        partes.append("**atribuir en la interfaz del producto Y publicar la base de datos derivada "
                      "bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código "
                      "que lo lee)")
    elif gfdl:
        partes.append("**atribuir y redistribuir la documentación derivada bajo la misma licencia**")
    elif not nc:
        partes.append("**atribuir en la interfaz del producto del cliente** — el deber viaja al "
                      "entregable, no se queda en el repositorio")
    return f"{MARCA} " + "; ".join(partes) + "."

def filas_objetivo():
    out = []
    for f in DELIV:
        for i, ln in enumerate(open(f, encoding="utf-8"), 1):
            if not ln.lstrip().startswith("|"):
                continue
            if not SLUG.search(ln):
                continue
            if not OBLIG.search(ln):
                continue
            out.append({"f": f, "i": i, "linea": ln.rstrip("\n")})
    return out

print("=== CONTROLES (misma ruta de codigo, ANTES de escribir) ===")
ok, pos_ok = 0, True
pruebas = [
 ("POS", "| [r](https://github.com/a/b) | **CC-BY-4.0** |", True),
 ("POS", "| [r](https://github.com/a/b) | **ODbL-1.0** |", True),
 ("NEG", "| [r](https://github.com/a/b) | **CC0-1.0** |", False),
 ("NEG", "| [r](https://github.com/a/b) | **MIT** |", False),
]
for tipo, txt, esp in pruebas:
    got = bool(OBLIG.search(txt))
    bien = got == esp
    ok += int(bien)
    if tipo == "POS" and not bien:
        pos_ok = False
    print(f"{tipo}  esperado={esp!s:5s} medido={got!s:5s} {'OK ' if bien else '🔴 '} {txt[:52]}")
# control de que el DEBER distingue familias
d_nc = deber("| x | CC-BY-NC-4.0 |"); d_sa = deber("| x | CC-BY-SA-4.0 |"); d_by = deber("| x | CC-BY-4.0 |")
c5 = ("VETO" in d_nc) and ("share-alike" in d_sa) and ("VETO" not in d_by) and ("share-alike" not in d_by)
print(f"POS  el deber DISTINGUE NC / SA / BY                     = {c5}   (esperado True)")
ok += int(c5); pos_ok = pos_ok and c5
print(f"CONTROLES: {ok}/5")
if not pos_ok:
    print("🔴 UN CONTROL POSITIVO NO PASA — no se escribe nada"); sys.exit(1)
print()

objetivo = filas_objetivo()
ya = [r for r in objetivo if DICE_OBLIG.search(r["linea"]) or MARCA in r["linea"]]
pend = [r for r in objetivo if r not in ya]
print(f"=== `145-P5`: filas que heredan obligacion de producto, RE-DERIVADAS contra HEAD: {len(objetivo)} ===")
print(f"    (la 144 publico 103 con numeros de linea hoy CORRIDOS por `145-P4` — `145-D3`)")
print(f"    ya la nombran : {len(ya)}")
print(f"    pendientes    : {len(pend)}")
print(f"    (sellado: 103 de 103 · ACIERTO [95,103] · REFUTADA [0,94])")
print()

escritas, fallidas = [], []
por_f = collections.defaultdict(list)
for r in pend:
    por_f[r["f"]].append(r)

for f, rs in por_f.items():
    L = open(f, encoding="utf-8").read().split("\n")
    antes = len(L)
    for r in sorted(rs, key=lambda x: -x["i"]):
        vieja = L[r["i"] - 1]
        if vieja.rstrip() != r["linea"].rstrip():
            fallidas.append({"ref": f"{f}:{r['i']}", "motivo": "la linea cambio bajo los pies"})
            continue
        p0 = vieja.count("|")
        txt = deber(vieja)
        assert "|" not in txt, "la anotacion no puede contener una barra"
        s = vieja.rstrip()
        if s.endswith("|"):
            nueva = s[:-1].rstrip() + " " + txt + " |"
        else:
            fallidas.append({"ref": f"{f}:{r['i']}", "motivo": "la fila no termina en barra"})
            continue
        if nueva.count("|") != p0:
            fallidas.append({"ref": f"{f}:{r['i']}", "motivo": f"columnas {p0}->{nueva.count('|')}"})
            continue
        L[r["i"] - 1] = nueva
        escritas.append(f"{f}:{r['i']}")
    despues = len(L)
    print(f"   {f}: {antes} -> {despues} lineas  {'OK  (ninguna linea anadida)' if antes == despues else '🔴 CAMBIO DE LINEAS'}")
    if antes != despues:
        print("   🔴 NO SE ESCRIBE"); sys.exit(1)
    open(f, "w", encoding="utf-8").write("\n".join(L))

print()
print(f"=== `145-P5` MEDIDO: {len(escritas)} de {len(objetivo)} filas anotadas "
      f"sin cambiar el numero de columnas ===")
print(f"    fallidas: {len(fallidas)}")
for x in fallidas[:10]:
    print(f"      🔴 {x['ref']}  {x['motivo']}")
fam = collections.Counter()
for r in pend:
    for m in OBLIG.finditer(r["linea"]):
        fam[m.group(0).upper().replace(" ", "-")] += 1
print("    reparto por familia de las filas anotadas:")
for k, v in fam.most_common():
    print(f"      {k:20s} {v:4d}")

json.dump({"controles": f"{ok}/5", "objetivo": len(objetivo), "ya_la_nombran": len(ya),
           "cota_145_P5": len(escritas), "fallidas": fallidas,
           "refs_escritas": escritas, "por_familia": dict(fam)},
          open("compose/code/p145-denominador/obligacion145.json", "w"), indent=1, ensure_ascii=False)
