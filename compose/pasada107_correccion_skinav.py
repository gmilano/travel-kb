#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`107-H1` -- correccion EN SU PROPIA FILA de la licencia de datos de `RHerAle/SkiNav`.
Obligacion 113: anclaje con CONTEO. Se TACHA, no se borra.
"""
import io, sys, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = "agents/top.md"
VIEJO = "| https://github.com/RHerAle/SkiNav | 0★ | AGPL-3.0 (34.523 B, `0d96a4ff68ad`) + datos CC-BY-SA-4.0 ⚠️ | motor de ruteo, Dijkstra multicriterio, 82 estaciones |"
NUEVO = ("| https://github.com/RHerAle/SkiNav | 0★ | AGPL-3.0 (34.523 B, `0d96a4ff68ad`) + datos "
         "~~CC-BY-SA-4.0~~ → **ODbL** (`main/LICENSE-DATA`, 25.278 B, `607680718977`, **leída esta pasada**) ⚠️ "
         "| motor de ruteo, Dijkstra multicriterio, 82 estaciones · 🔴 **corregido pasada 107**: el fichero de "
         "datos es la ODC Open Database License (0 menciones de Creative Commons, 8 de ODbL). **La ODbL impone "
         "*share-alike* sobre la BASE DE DATOS derivada; CC-BY-SA no es equivalente.** |")
t = io.open(F, encoding="utf-8").read()
n = t.count(VIEJO)
print(f"  ancla SkiNav -> {n} coincidencia(s) (se espera 1)")
if n != 1: sys.exit("🔴 ABORTA obligacion 113")
io.open(F, "w", encoding="utf-8").write(t.replace(VIEJO, NUEVO, 1))
print("  ✅ fila corregida, TACHADA y no borrada")
