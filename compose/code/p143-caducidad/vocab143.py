#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`143-D7` -- el vocabulario de familias que la 140 escribio y la 141, la 142 y la cota
`143-P1` heredaron NO CONTIENE las familias de CREATIVE COMMONS sueltas ni `CC0`, y travel es
la industria cuyo plano fundacional (GTFS, GBFS, OSM, feeds) se concede precisamente con esas.
Se mide el efecto sobre la clasificacion de los 17. CERO RED."""
import re, json, collections, sys
sys.path.insert(0, "compose/code/p143-caducidad")
import fam143 as F, clase143 as C

# familias presentes en ESTA KB que el vocabulario heredado NO casa
EXTRA = (r'CC0(?:-1\.0)?|CC[- ]?BY(?:-NC)?(?:-ND)?(?:[- ]?[34]\.0)?|EUPL-?1\.2|UPL-?1\.0|'
         r'Sustainable Use License|BSL|OpenStreetMap|ODC-?BY|PDDL|Unlicense|Zlib|'
         r'Artistic-?2\.0|LGPL-?2\.1|GPL-?2\.0|MPL-?1\.1|CDDL|WTFPL|BSD-?4-Clause')
V_ANCHO = F.V_4 + '|' + EXTRA

print("=== QUE FAMILIAS LE FALTAN AL VOCABULARIO HEREDADO, MEDIDO SOBRE LOS 3 ENTREGABLES ===")
re_extra = re.compile(r'\b(' + EXTRA + r')\b', re.I)
cnt = collections.Counter()
for f in C.DELIV:
    for ln in open(f, encoding="utf-8"):
        if ln.lstrip().startswith("|"):
            for m in re_extra.finditer(ln):
                cnt[m.group(0).upper()] += 1
for k, v in cnt.most_common(14):
    print(f"   {k:28s} {v:5d} celdas que el vocabulario de la 140 NO ve")
print(f"   TOTAL de apariciones en celda que el vocabulario heredado ignora: {sum(cnt.values())}")
print()

celdas_ancho = F.celdas_con(V_ANCHO)
clase2 = {}
for s in sorted(C.hits):
    cs = celdas_ancho.get(s, [])
    aus = [c for c in cs if C.AUS.search(c["fila"])]
    fams = set()
    for c in cs:
        fams |= set(c["fam"])
    clase2[s] = ("C_ARTEFACTO" if not aus else
                 ("B_PATRON_294" if fams else "A_CADUCIDAD_REAL"))

a1 = collections.Counter(C.clase.values()); a2 = collections.Counter(clase2.values())
print("=== EFECTO DEL VOCABULARIO SOBRE LA CLASIFICACION DE LOS 17 ===")
print(f"{'clase':22s} {'heredado (140)':>16s} {'ancho (143)':>14s}")
for k in ["A_CADUCIDAD_REAL", "B_PATRON_294", "C_ARTEFACTO"]:
    print(f"{k:22s} {a1.get(k,0):>16d} {a2.get(k,0):>14d}")
print()
movidos = [s for s in clase2 if clase2[s] != C.clase[s]]
print(f"=== SLUGS QUE CAMBIAN DE CLASE AL ARREGLAR EL VOCABULARIO: {len(movidos)} ===")
for s in movidos:
    fams = sorted(set().union(*[c["fam"] for c in celdas_ancho[s]])) if celdas_ancho.get(s) else []
    print(f"   {s}: {C.clase[s]} -> {clase2[s]}   familia que el vocabulario heredado no veia: {fams}")
print()
print("=== `143-P2`, LA LECTURA HONESTA ===")
reales = sorted([s for s in clase2 if clase2[s] == "A_CADUCIDAD_REAL"])
print(f"15 de 238 devuelven 200 en las 5 grafias (+2 en las 11 restantes = 17).")
print(f"De los 17, CELDAS DE AUSENCIA REALMENTE CADUCADAS: {len(reales)} -> {reales}")
json.dump({"clase_ancho": clase2, "movidos": movidos, "caducidad_real": reales,
           "familias_ignoradas": dict(cnt)},
          open("compose/code/p143-caducidad/vocab143.json", "w"), indent=1, ensure_ascii=False)
