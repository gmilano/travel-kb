#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`141-P1` -- nominacion 3 de la 140 / `Patron 294`. CERO RED.

La regla del veredicto esta SELLADA en `compose/predictions_pasada141.md` y la regex `FAM` se
copia LITERAL de `compose/code/p140-formas/censo_celdas.py`. No se toca despues de ver el numero.

  veredicto(celda) = conjunto de familias que casa FAM sobre esa fila
  contradicen(a,b)  = a y b no vacios Y a interseccion b = vacio

`Patron 283`: solo una linea que empieza por `|` es una celda. La prosa NO es una celda.
"""
import re, json, collections

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]

# ---- COPIADA LITERAL de censo_celdas.py (pasada 140) ----
FAM = re.compile(r'\b(AGPL-3\.0|GPL-3\.0|LGPL-3\.0|Apache-2\.0|MIT|MPL-2\.0|BSD-3-Clause|'
                 r'BSD-2-Clause|OSL-3\.0|AFL-3\.0|BUSL-1\.1|BUSL|Elastic-2\.0|EPL-2\.0|'
                 r'ODbL-1\.0|ISC|CC-BY-SA|EULA|propietari[ao]|sin concesi[oó]n|NO USAR|'
                 r'OTRA|no le[ií]do)\b', re.I)
SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+)')

def norm(fams):
    return frozenset(f.upper().replace("PROPIETARIA", "PROPIETARIO") for f in fams)

def main():
    celdas = collections.defaultdict(list)
    for f in DELIV:
        for i, line in enumerate(open(f, encoding="utf-8"), 1):
            if not line.lstrip().startswith("|"):
                continue
            for m in SLUG.finditer(line):
                s = m.group(1).rstrip('.').removesuffix('.git')
                fams = norm(set(x.group(0) for x in FAM.finditer(line)))
                celdas[s].append({"ref": f"{f}:{i}", "fam": fams, "fila": line.strip()[:260]})

    multi = {k: v for k, v in celdas.items() if len(v) > 1}
    print("=== POBLACION (debe casar con el censo previo del sobre) ===")
    print(f"slugs distintos en celda : {len(celdas)}   (sobre: 1788)")
    print(f"celdas con slug          : {sum(len(v) for v in celdas.values())}   (sobre: 3173)")
    print(f"slugs en >1 celda        : {len(multi)}   (sobre: 577)")

    contras = {}
    for s, cs in multi.items():
        pares = []
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                a, b = cs[i]["fam"], cs[j]["fam"]
                if a and b and not (a & b):
                    pares.append((cs[i], cs[j]))
        if pares:
            contras[s] = pares

    print(f"\n=== `141-P1` MEDIDO: {len(contras)} de {len(multi)} slugs con >=1 par que se contradice ===")
    print("   (sellado: 45 · ACIERTO [25,75] · REFUTADA <=10 o >=120)")

    # --- OBLIGACION SELLADA: separar ASIMETRIA LEGITIMA de CONTRADICCION ---
    # Asimetria legitima = alguna celda del slug publica las DOS familias juntas en la misma fila
    # (p.ej. QloApps «OSL-3.0 el core + AFL-3.0 los modulos»): el par no es incompatible, es un
    # reparto que otra celda cita a medias.
    asim, real = {}, {}
    for s, pares in contras.items():
        todas = [c["fam"] for c in celdas[s]]
        legit = False
        for (a, b) in pares:
            u = a["fam"] | b["fam"]
            if any(u <= t for t in todas):   # alguna celda las publica JUNTAS
                legit = True
        (asim if legit else real)[s] = pares
    print(f"   de los cuales ASIMETRIA LEGITIMA (alguna celda publica las dos juntas): {len(asim)}")
    print(f"   de los cuales CONTRADICCION de verdad                                 : {len(real)}")

    print("\n=== TRAMPA DECLARADA EN EL SOBRE: QloApps ===")
    q = "Qloapps/QloApps"
    print(f"   QloApps clasificado como: "
          f"{'ASIMETRIA LEGITIMA (trampa NO pisada)' if q in asim else ('CONTRADICCION (TRAMPA PISADA)' if q in real else 'sin par contradictorio')}")

    orden = sorted(real.items(), key=lambda x: -len(celdas[x[0]]))
    print(f"\n=== LOS 5 MAS CITADOS CON CONTRADICCION REAL: fichero + linea + los dos veredictos ===")
    for s, pares in orden[:5]:
        print(f"\n--- {s}  ({len(celdas[s])} celdas, {len(pares)} pares) ---")
        for (a, b) in pares[:3]:
            print(f"    {a['ref']}  -> {sorted(a['fam'])}")
            print(f"    {b['ref']}  -> {sorted(b['fam'])}")
            print(f"      A: {a['fila'][:150]}")
            print(f"      B: {b['fila'][:150]}")
    json.dump({"medido": len(contras), "asimetria": len(asim), "contradiccion": len(real),
               "multi": len(multi), "slugs_contradiccion": sorted(real),
               "slugs_asimetria": sorted(asim)},
              open("compose/code/p141-contradiccion/contradice141.json", "w"), indent=1)

if __name__ == "__main__":
    main()
