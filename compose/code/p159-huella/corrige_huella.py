#!/usr/bin/env python3
"""pasada 159 - corrige las celdas que publican la huella 11.041 B / 6fd8d5f09ee1.

Medido el 2026-12-31 leyendo los BYTES, rama por defecto resuelta con
`git ls-remote --symref`.  Ninguno de los cuatro repositorios mide 11.041 B.
Escribe la cifra Y LA FECHA en la celda (144-G1, decimosexta pasada).
"""
import re, sys, pathlib

MEDIDO = "2026-12-31"
# slug -> (bytes, huella12)
REAL = {
    "TelivityAI/otaip":            ("11.357", "c71d239df917"),
    "MobilityData/gtfs-validator": ("11.327", "4ca8bf86d222"),
    "MobilityData/gtfs":           ("11.328", "9ebd66b7d7dd"),
    "dbinfrago/openstation-docs":  ("11.344", "21a84bedec7f"),
}
# (fichero, linea 1-indexada, slug)
OBJETIVO = [
    ("agents/top.md",          6530, "TelivityAI/otaip"),
    ("agents/top.md",          6604, "MobilityData/gtfs-validator"),
    ("repos/foundations.md",   6636, "TelivityAI/otaip"),
    ("repos/foundations.md",   6685, "MobilityData/gtfs"),
    ("repos/foundations.md",   6703, "MobilityData/gtfs-validator"),
    ("repos/foundations.md",   6706, "dbinfrago/openstation-docs"),
    ("repos/foundations.md",   6748, "dbinfrago/openstation-docs"),
    ("verticals/solutions.md", 3922, "MobilityData/gtfs-validator"),
]

raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
cambios, fallos = 0, []

for rel, nlin, slug in OBJETIVO:
    p = raiz / rel
    lineas = p.read_text(encoding="utf-8").split("\n")
    i = nlin - 1
    orig = lineas[i]
    # control: la linea DEBE nombrar el slug acusado, si no, no se toca
    if slug not in orig:
        fallos.append(f"{rel}:{nlin} NO nombra {slug} -- NO tocada")
        continue
    if "6fd8d5f09ee1" not in orig and "11.041" not in orig:
        fallos.append(f"{rel}:{nlin} no lleva la huella acusada -- NO tocada")
        continue
    b, h = REAL[slug]
    nueva = orig
    # 1) "11.041 B, `6fd8d5f09ee1`"  /  "cuerpo 11.041 B, huella `6fd8d5f09ee1`"
    nueva = re.sub(r"11\.041 B", f"{b} B", nueva)
    nueva = re.sub(r"`6fd8d5f09ee1`", f"`{h}`", nueva)
    # 2) la FECHA de medicion, que es lo que 144-G1 lleva 15 pasadas pidiendo
    nueva = re.sub(r"\(([^()]*`" + re.escape(h) + r"`)\)",
                   lambda m: f"({m.group(1)}, medido {MEDIDO})", nueva, count=1)
    if nueva == orig:
        fallos.append(f"{rel}:{nlin} la sustitucion no cambio nada")
        continue
    lineas[i] = nueva
    p.write_text("\n".join(lineas), encoding="utf-8")
    cambios += 1
    print(f"OK {rel}:{nlin} [{slug}] -> {b} B / {h} / medido {MEDIDO}")

print(f"\nceldas corregidas: {cambios} de {len(OBJETIVO)}")
if fallos:
    print("NO TOCADAS (control):")
    for f in fallos:
        print("  -", f)
