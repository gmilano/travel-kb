#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Muestra SELLADA de la pasada 147, generada ANTES del sello y commiteada CON el.
Regla deterministica publicada: sorted(slugs_ausencia)[::8], recortada a 30.
Se publica la lista ENTERA para que estrechar la poblacion despues de ver el
resultado (retail 89-D5 / 146-D5) sea imposible sin que se note en el diff."""
import json, pathlib
d = json.load(open(pathlib.Path(__file__).with_name("censo147.json"), encoding="utf-8"))
todos = d["slugs_ausencia"]
m = todos[::8][:30]
print(f"# poblacion total de ausencia: {len(todos)} slugs distintos")
print(f"# regla: sorted(slugs_ausencia)[::8][:30]  ->  {len(m)} slugs")
for i, s in enumerate(m, 1):
    print(f"{i}\t{s}")
