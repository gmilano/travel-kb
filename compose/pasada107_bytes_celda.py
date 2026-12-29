#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`107-P2` -- nominacion 2 de la 106: LA GUARDIA DE TAMANYO sobre las columnas de licencia.
CERO RED. 🔴 SOLO LA CELDA, NUNCA LA LINEA (`106-D6` / `Patron 156`).

La 105 estreno la guardia de bytes sobre las familias PERMISIVAS (`105-P2b`, 7 filas marcadas de
1.039). La nominacion 2 pide extenderla a las OTRAS columnas con las huellas que esta KB ya midio
varias veces cada una.

COMO SE JUZGA UNA CONTRADICCION, y por que hay DOS clases y no una:
  (A) CONTRADICCION DURA -- el recuento de bytes de la celda coincide EXACTAMENTE con la huella
      canonica de una familia DISTINTA de la que la celda declara. Es la prueba mas afilada que
      existe aqui: no depende de ninguna tolerancia.
  (B) IMPLAUSIBLE -- el recuento no coincide con ninguna huella canonica y esta fuera de rango
      para la familia declarada. 🔴 SE DECLARA MAS DEBIL QUE (A) y se cuenta aparte, porque un
      LICENSE corto puede ser legitimamente un stub (la 104 publico una concesion de 45 B).
Solo se juzgan celdas cuya familia declarada tiene huella canonica MEDIDA POR ESTA KB. El resto
se cuenta como NO JUZGABLE y se dice, en vez de inventar un tamanyo (obligacion 82).
"""
import re, json, os, collections
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

# huellas canonicas MEDIDAS POR ESTA KB, varias veces cada una (sobre.107, nominacion 2 de la 106)
CANON = {7048: "CC0-1.0", 18657: "CC-BY-4.0", 11357: "Apache-2.0",
         34523: "AGPL-3.0", 32607: "GPL-3.0"}
FAMILIAS = {
 "CC0-1.0": [r'CC0(?:-1\.0)?'], "CC-BY-4.0": [r'CC[\s\-]?BY[\s\-]?4\.0'],
 "Apache-2.0": [r'Apache[\s\-]?2\.0'], "AGPL-3.0": [r'AGPL[\s\-]?3\.0'],
 "GPL-3.0": [r'(?<![A-Z])GPL[\s\-]?3\.0'],
}
RANGOS = {"CC0-1.0": (6000, 8200), "CC-BY-4.0": (17000, 20500), "Apache-2.0": (10000, 12500),
          "AGPL-3.0": (33000, 36000), "GPL-3.0": (31000, 35500)}
# 🔴 `107-D2`, defecto MIO cazado en la primera ejecucion de ESTE fichero: este corpus escribe
#    los bytes con ESPACIO como separador de millares (`34 523 B`, `11 357 B`, `7 048 B`) ademas de
#    con punto. La primera version leia solo `[.,]` y por tanto parseaba `34 523 B` como **523 B**,
#    66 veces menos, y acusaba de CONTRADICCION a 88 celdas CORRECTAS. Familia exacta de `106-D6` y
#    de `89-D4` de `retail`: EL INSTRUMENTO PEOR QUE EL CORPUS, y el error en la direccion que acusa.
SEP = '.,\u00a0\u202f\u2009 '
RX_BYTES = re.compile(r'(\d{1,3}(?:[' + SEP + r']\d{3})+|\d{3,6})\s*B\b')

def familias_en(celda):
    out = []
    for f, pats in FAMILIAS.items():
        if any(re.search(p, celda, re.I) for p in pats): out.append(f)
    # GPL-3.0 es subcadena de AGPL-3.0: si estan las dos por el mismo texto, manda AGPL
    if "AGPL-3.0" in out and "GPL-3.0" in out and not re.search(r'(?<![A-Z])GPL[\s\-]?3\.0', celda):
        out.remove("GPL-3.0")
    return out

celdas, duras, impl, nojuzg = [], [], [], []
for f in CONT:
    for ln, l in enumerate(open(f, encoding="utf-8").read().splitlines(), 1):
        if not l.startswith("|"): continue
        for celda in [c.strip() for c in l.strip().strip("|").split("|")]:
            mb = RX_BYTES.search(celda)
            if not mb: continue
            fams = familias_en(celda)
            if not fams: continue
            b = int(re.sub('[' + SEP + ']', '', mb.group(1)))
            reg = {"fichero": f, "linea": ln, "bytes": b, "familias_en_celda": fams,
                   "celda": celda[:150]}
            celdas.append(reg)
            juzgables = [x for x in fams if x in RANGOS]
            if not juzgables: nojuzg.append(reg); continue
            if b in CANON and CANON[b] not in fams:
                reg["huella_de"] = CANON[b]; duras.append(reg); continue
            if all(not (RANGOS[x][0] <= b <= RANGOS[x][1]) for x in juzgables) and b not in CANON:
                impl.append(reg)

den = len(celdas)
print(f"=== `107-P2a` (MEDIDA, no se cobra) celdas con bytes Y familia EN LA MISMA CELDA: {den}")
print(f"    de ellas NO JUZGABLES (familia sin huella canonica medida): {len(nojuzg)}")
print(f"\n=== `107-P2b` tasa de CONTRADICCION sobre {den}")
print(f"    (A) DURA      -- los bytes son la huella EXACTA de otra familia: {len(duras)}")
print(f"    (B) IMPLAUSIBLE (mas debil, aparte)                           : {len(impl)}")
tasa_d = len(duras)/den if den else 0.0
tasa_t = (len(duras)+len(impl))/den if den else 0.0
print(f"    tasa DURA = {tasa_d:.4f}   ·   tasa DURA+IMPLAUSIBLE = {tasa_t:.4f}")
print(f"    bar sellado: [0,01 , 0,20]. Falsador de DOS LADOS: < 0,01 o > 0,20")
for r in duras[:12]:
    print(f"      🔴 DURA {r['fichero']}:{r['linea']} {r['bytes']} B = huella de {r['huella_de']}, "
          f"la celda declara {r['familias_en_celda']}")
    print(f"         :: {r['celda'][:120]}")
for r in impl[:10]:
    print(f"      ⚠️ IMPL {r['fichero']}:{r['linea']} {r['bytes']} B vs {r['familias_en_celda']}")
    print(f"         :: {r['celda'][:120]}")
est = "ACIERTO" if 0.01 <= tasa_d <= 0.20 else "REFUTADA"
print(f"\n    VEREDICTO sobre la tasa DURA (la que se sello como contradiccion): {est}")
json.dump({"107-P2a": {"denominador_celdas": den, "no_juzgables": len(nojuzg)},
           "107-P2b": {"bar": "[0,01 , 0,20] de dos lados", "dura": len(duras),
                       "implausible": len(impl), "tasa_dura": round(tasa_d,4),
                       "tasa_dura_mas_implausible": round(tasa_t,4), "estado": est,
                       "nota": "solo la CELDA (106-D6); (B) se cuenta aparte por ser mas debil"},
           "duras": duras, "implausibles": impl, "canon": {str(k): v for k,v in CANON.items()}},
          open("compose/pasada107_bytes_celda.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada107_bytes_celda.json")

# =====================================================================================
# `107-D3` / `107-M1` -- LA CELDA TAMPOCO ES UN REGISTRO, y es `106-D6` un nivel MAS ABAJO
# -------------------------------------------------------------------------------------
# El sobre de esta pasada ordeno «SOLO LA CELDA, NUNCA LA LINEA (106-D6)». Al leer las 61
# IMPLAUSIBLES una a una resulta que **la celda arrastra el mismo defecto que la linea**: una
# sola celda puede nombrar DOS ficheros y DOS familias (`LICENSE-MIT 1.061 B` + `LICENSE-APACHE
# 11.334 B`), y ligar el recuento a la familia por CO-OCURRENCIA EN LA CELDA es exactamente el
# error que `106-D6` nombro para la linea. 🔑 Mi propia regla sellada era insuficiente, y lo es
# por la misma razon por la que lo era la anterior. Se MIDE en vez de narrarse.
import sys as _sys
_d = json.load(open("compose/pasada107_bytes_celda.json", encoding="utf-8"))
_impl = _d["implausibles"]
multi_fam = [r for r in _impl if len(r["familias_en_celda"]) > 1]
multi_byt = [r for r in _impl if len(RX_BYTES.findall(r["celda"])) > 1]
multi_any = [r for r in _impl if len(r["familias_en_celda"]) > 1
             or len(RX_BYTES.findall(r["celda"])) > 1]
# marca EXPLICITA en la propia celda de que la anomalia esta declarada por la KB
RX_DECL = re.compile(r'modificad|alterad|cabecera corta|aviso|renuncia|no lleva t[ií]tulo|'
                     r'NOASSERTION|short|stub|truncad|\bo\b\s*\*{0,2}Apache|MIT \*?o', re.I)
declaradas = [r for r in _impl if RX_DECL.search(r["celda"])]
cubiertas = {id(r) for r in multi_any} | {id(r) for r in declaradas}
resto = [r for r in _impl if id(r) not in cubiertas]
print("\n=== `107-M1` -- ¿de que son en realidad las 61 IMPLAUSIBLES?")
print(f"    celdas con MAS DE UNA familia nombrada            : {len(multi_fam)}")
print(f"    celdas con MAS DE UN recuento de bytes            : {len(multi_byt)}")
print(f"    celdas multi-fichero por cualquiera de las dos    : {len(multi_any)}")
print(f"    celdas que DECLARAN la anomalia en su propio texto: {len(declaradas)}")
print(f"    RESTO, ni multi-fichero ni declarado              : {len(resto)}")
print(f"    => la celda tampoco liga: {len(multi_any)}/{len(_impl)} = "
      f"{len(multi_any)/len(_impl):.4f} de las acusadas son multi-fichero")
for r in resto[:12]:
    print(f"      ❓ {r['fichero']}:{r['linea']} {r['bytes']} B vs {r['familias_en_celda']}")
    print(f"         :: {r['celda'][:120]}")
_d["107-M1_la_celda_tampoco_es_un_registro"] = {
  "implausibles": len(_impl), "multi_familia": len(multi_fam), "multi_bytes": len(multi_byt),
  "multi_fichero_cualquiera": len(multi_any), "declaradas_en_la_celda": len(declaradas),
  "resto_sin_explicar": len(resto),
  "leccion": ("el sobre ordeno SOLO LA CELDA por 106-D6, y la CELDA arrastra el mismo defecto: "
              "nombra dos ficheros y dos familias. Ligar bytes a familia por co-ocurrencia EN LA "
              "CELDA es 106-D6 un nivel mas abajo. La unidad que liga es el FICHERO, no la celda."),
  "resto": resto}
json.dump(_d, open("compose/pasada107_bytes_celda.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  actualizado compose/pasada107_bytes_celda.json con `107-M1`")
