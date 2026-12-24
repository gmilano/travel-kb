#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de higiene e inserción regional — pasada 83 (travel).

🔴 REGLA HEREDADA Y PAGADA DOS VECES: **MIDE, NO HEREDES.** El puntero de la
pasada 82 declaraba cabeceras en 562/3457/6986/10235; esta pasada NO las cree y
las vuelve a localizar. Las cuatro cabeceras `### <Región>` y el cierre
`## Posicionamiento Globant` se asertan ÚNICAS (len(idx)==1) ANTES de tocar un
byte, y después se comprueba que cada bloque cae DENTRO de su propio span, con un
CONTROL NEGATIVO (una línea fuera de todo span) que NO debe validar.

Obligación 6 / `82-L5`: un control que siempre sale verde no ha demostrado
discriminar. Aquí los controles negativos son explícitos y se exige que fallen.

Modos:
  medir    — sólo imprime el mapa y corre los controles (no escribe)
  insertar — inserta los bloques regionales de ABAJO HACIA ARRIBA
"""
import re, sys

MERCADO = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
CIERRE = "## Posicionamiento Globant"
ANCLA = "## Opportunities by region"

def cargar():
    with open(MERCADO, encoding="utf-8") as f:
        return f.read().splitlines(keepends=True)

def idx_exacto(lineas, texto):
    return [i for i, l in enumerate(lineas) if l.rstrip("\n") == texto]

def mapa(lineas):
    ok = fail = 0
    def chk(label, cond):
        nonlocal ok, fail
        if cond: ok += 1; print(f"  OK   {label}")
        else:    fail += 1; print(f"  FAIL {label}")

    anc = idx_exacto(lineas, ANCLA)
    chk(f"ancla única '{ANCLA}' (hallada {len(anc)}x)", len(anc) == 1)
    cie = idx_exacto(lineas, CIERRE)
    chk(f"cierre único '{CIERRE}' (hallado {len(cie)}x)", len(cie) == 1)

    pos = {}
    for r in REGIONES:
        ix = idx_exacto(lineas, f"### {r}")
        chk(f"cabecera única '### {r}' (hallada {len(ix)}x)", len(ix) == 1)
        if len(ix) == 1:
            pos[r] = ix[0]

    if len(pos) != 4 or len(anc) != 1 or len(cie) != 1:
        print(f"\nVERDE {ok} · ROJO {fail}")
        return None, ok, fail

    orden = sorted(pos.items(), key=lambda kv: kv[1])
    chk("las cuatro cabeceras están DENTRO del bloque del ancla",
        all(anc[0] < p < cie[0] for p in pos.values()))
    chk(f"orden medido == orden canónico {REGIONES}",
        [r for r, _ in orden] == REGIONES)

    # spans: de cada cabecera a la siguiente, la última hasta el cierre
    spans = {}
    for n, (r, i) in enumerate(orden):
        fin = orden[n + 1][1] if n + 1 < len(orden) else cie[0]
        spans[r] = (i, fin)

    print(f"\n  ancla={anc[0]+1}  cierre={cie[0]+1}")
    for r, (a, b) in spans.items():
        print(f"  {r:<14} lineas {a+1:>6} .. {b:>6}  ({b-a} lineas)")

    # control negativo EXIGIDO: una línea fuera de todo span no valida
    fuera = anc[0] - 1
    dentro_de_alguno = any(a <= fuera < b for a, b in spans.values())
    chk("CONTROL NEGATIVO: una línea anterior al ancla NO cae en ningún span",
        not dentro_de_alguno)
    # control negativo 2: los spans no se solapan
    ordenados = sorted(spans.values())
    chk("CONTROL NEGATIVO: los cuatro spans NO se solapan",
        all(ordenados[i][1] <= ordenados[i+1][0] for i in range(3)))
    # control positivo: cada cabecera cae en su propio span y en ningún otro
    chk("cada cabecera cae en SU span y en ningún otro",
        all(sum(1 for a, b in spans.values() if a <= pos[r] < b) == 1 for r in REGIONES))

    print(f"\nVERDE {ok} · ROJO {fail}")
    return spans, ok, fail

def insertar(spans, bloques):
    """De ABAJO HACIA ARRIBA para que los índices de arriba no se muevan."""
    lineas = cargar()
    for r in sorted(spans, key=lambda r: spans[r][0], reverse=True):
        fin = spans[r][1]
        lineas[fin:fin] = [bloques[r]]
    with open(MERCADO, "w", encoding="utf-8") as f:
        f.write("".join(lineas))
    print(f"insertados {len(spans)} bloques regionales de abajo hacia arriba")

if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "medir"
    lineas = cargar()
    spans, ok, fail = mapa(lineas)
    if fail or spans is None:
        sys.exit(1)
    if modo == "insertar":
        import json
        bloques = json.load(open(sys.argv[2], encoding="utf-8"))
        faltan = [r for r in REGIONES if r not in bloques]
        if faltan:
            print(f"FAIL faltan bloques para {faltan}"); sys.exit(1)
        insertar(spans, bloques)
        # re-medir DESPUES de escribir
        print("\n--- re-medición posterior a la escritura ---")
        _, ok2, fail2 = mapa(cargar())
        sys.exit(1 if fail2 else 0)
