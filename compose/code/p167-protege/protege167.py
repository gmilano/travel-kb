#!/usr/bin/env python3
"""167-P4 - pone una nota de proteccion JUNTO A cada una de las 5 cabeceras de 166-G1.

Additivo: inserta una linea ENCIMA de la cabecera. NO toca ninguna fila de datos.
Se inserta de ABAJO ARRIBA por fichero para que los numeros de linea no se desplacen.
"""
import sys
NOTA = ("> 🔒 **FILAS FALSAS POR DISEÑO (`166-G1`, protegidas en la pasada 167).** La columna "
        "marcada es la **CREENCIA QUE ESTA KB CORRIGE**, no una afirmación suya. "
        "**No reconciliar: «repararlas» destruye un aviso correcto.**\n")
OBJETIVO = {
    "agents/top.md": [313, 436, 1094],
    "repos/trending.md": [5721],
    "intel/trends.md": [14465],
}
for path, lineas in OBJETIVO.items():
    src = open(path, encoding="utf-8").readlines()
    for ln in sorted(lineas, reverse=True):          # de abajo arriba
        i = ln - 1
        assert src[i].startswith("|"), f"{path}:{ln} no es una cabecera de tabla: {src[i][:60]!r}"
        src.insert(i, NOTA)
    open(path, "w", encoding="utf-8").writelines(src)
    print(f"{path}: {len(lineas)} nota(s) insertada(s) en {sorted(lineas, reverse=True)}")
