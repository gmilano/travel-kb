#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Obligacion sellada de `143-P2`: un 200 SIN LA FECHA de su celda no cuenta como celda caducada.
La fecha de una celda = la del encabezado FECHADO mas cercano por ARRIBA en su mismo fichero.
CERO RED (lee los ficheros ya en disco). `Patron 283`: solo una linea que empieza por `|` es celda."""
import re, json, collections

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
FECHA_H = re.compile(r'^#{1,4} .*?(20\d\d-\d\d-\d\d)')
PASADA_H = re.compile(r'pasada\s+(\d+)', re.I)
SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+)')
AUSENCIA = re.compile(r'sin concesi[oó]n|NO USAR|no le[ií]do|404 en las|0 de \d+ graf|'
                      r'sin fichero|SIN LICENCIA|no declara', re.I)

def mapa_fechas():
    """{fichero: [(linea, fecha, pasada)]} de encabezados fechados, en orden."""
    out = {}
    for f in DELIV:
        hs = []
        for i, ln in enumerate(open(f, encoding="utf-8"), 1):
            if ln.startswith("#"):
                m = FECHA_H.match(ln)
                if m:
                    p = PASADA_H.search(ln)
                    hs.append((i, m.group(1), p.group(1) if p else "?"))
        out[f] = hs
    return out

def fecha_de(hs, linea):
    best = None
    for (i, d, p) in hs:
        if i < linea:
            best = (i, d, p)
        else:
            break
    return best

def main():
    hits = {}
    for nom, arch in [("P2", "compose/code/p143-caducidad/p2_hits.txt"),
                      ("P3", "compose/code/p143-caducidad/p3_hits.txt")]:
        for ln in open(arch):
            p = ln.split()
            if len(p) >= 5:
                hits.setdefault(p[0], []).append((nom, p[1], p[2], p[4]))

    hs = mapa_fechas()
    print(f"encabezados fechados leidos: " +
          ", ".join(f"{f}={len(v)}" for f, v in hs.items()))

    # --- CONTROL: el mapa de fechas debe resolver una linea conocida ---
    ctl = fecha_de(hs["agents/top.md"], 8932)
    print(f"CONTROL  agents/top.md:8932 (la celda de trip-optimizer, «404 en las 15 grafias») "
          f"-> fecha {ctl[1] if ctl else None}, pasada {ctl[2] if ctl else None}  (esperado: no None)")
    ctl2 = fecha_de(hs["agents/top.md"], 3)
    print(f"CONTROL  agents/top.md:3 (antes de todo encabezado fechado) -> {ctl2}  (esperado None)\n")

    celdas = collections.defaultdict(list)
    for f in DELIV:
        for i, line in enumerate(open(f, encoding="utf-8"), 1):
            if not line.lstrip().startswith("|"):
                continue
            for m in SLUG.finditer(line):
                s = m.group(1).rstrip('.').removesuffix('.git')
                if s in hits:
                    celdas[s].append((f, i, bool(AUSENCIA.search(line)), line.strip()[:200]))

    print(f"=== LOS {len(hits)} SLUGS CON FICHERO DE CONCESION HOY, CON LA FECHA DE SU CELDA ===\n")
    filas = []
    for s in sorted(hits):
        aus = [c for c in celdas.get(s, []) if c[2]]
        print(f"--- {s}  ({len(hits[s])} grafia(s) en 200, {len(celdas.get(s,[]))} celdas, "
              f"{len(aus)} que afirman ausencia) ---")
        for (nom, rama, graf, by) in hits[s]:
            print(f"    [{nom}] {graf}@{rama}  {by} B")
        if not aus:
            print("    🔴 NINGUNA celda de este slug casa el vocabulario de ausencia: "
                  "el censo lo incluyo por otra via. NO cuenta como celda caducada.")
        for (f, i, _, txt) in aus:
            fe = fecha_de(hs[f], i)
            fstr = f"{fe[1]} (pasada {fe[2]})" if fe else "SIN ENCABEZADO FECHADO"
            print(f"    celda {f}:{i}  fecha={fstr}")
            print(f"       {txt[:170]}")
            filas.append({"slug": s, "ref": f"{f}:{i}", "fecha": fe[1] if fe else None,
                          "pasada": fe[2] if fe else None,
                          "grafias": [f"{g}@{r}" for (_, r, g, _) in hits[s]]})
        print()

    caducadas = [r for r in filas if r["fecha"]]
    print(f"=== CELDAS CADUCADAS CON FECHA (la obligacion sellada): {len(caducadas)} "
          f"sobre {len(set(r['slug'] for r in caducadas))} slugs ===")
    por_fecha = collections.Counter(r["fecha"] for r in caducadas)
    for d, n in sorted(por_fecha.items()):
        print(f"   {d}: {n} celdas")
    json.dump({"hits": {k: v for k, v in hits.items()}, "celdas_caducadas": filas},
              open("compose/code/p143-caducidad/fecha143.json", "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
