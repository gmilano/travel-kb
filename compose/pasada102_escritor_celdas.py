#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`102-P3`: escribir la version en las celdas RESUELTAS -- pasada 102 (travel).

🔴 obligacion 113: TODA EDICION SE ANCLA CON UN CONTEO DE COINCIDENCIAS. Si el
   conteo no es exactamente 1, NO SE TOCA y se informa.
🔴 obligacion 120: la fila se localiza por CONTENIDO, nunca por linea heredada.
🔴 `101-P1c`: ni una celda fuera de la lista cambia de valor. Se difiere el censo
   completo antes y despues.
"""
import sys, json, importlib.util

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
LEC = carga("compose/pasada102_lector_arreglado.py", "lec102")
FAM = LEC.FAM

# (fichero, texto viejo, texto nuevo, por que)
EDICIONES = [
 ("repos/foundations.md",
  "| Apache (gemspec, cadena no-SPDX) |",
  "| Apache 2.0 (gemspec, cadena no-SPDX; `s.license` en `master/ije.gemspec`) |",
  "leido: master/ije.gemspec declara s.license = 'Apache 2.0' (cadena NO-SPDX). "
  "Sin fichero de licencia en 32 sondas: la concesion vive en el GEMSPEC."),
 ("verticals/solutions.md",
  "**EUPL**, 13.827 B / `6fc9e709ccbf",
  "**EUPL-1.2**, 13.827 B / `6fc9e709ccbf",
  "leido: master/LICENSE.txt, 13.827 B, `6fc9e709ccbf` -- titulo European Union Public Licence v1.2"),
 ("compose/patterns.md",
  "| `lxml` 6.1.3 | BSD |",
  "| `lxml` 6.1.3 | BSD-3-Clause |",
  "leido: lxml/lxml master/LICENSE.txt, 1.507 B, `8fc2b5681335` -- titulo 'BSD 3-Clause License'"),
 ("intel/trends.md",
  "| [`eurostat/restatapi`](https://github.com/eurostat/restatapi) | 35 | `NONE` | **`EUPL`** |",
  "| [`eurostat/restatapi`](https://github.com/eurostat/restatapi) | 35 | `NONE` | **`EUPL`** "
  "⚠️ **DESNUDA EN LA FUENTE** (`master/DESCRIPTION`: `License: EUPL`, sin version) |",
  "leido: master/DESCRIPTION, 1.120 B, `16bc1b8c0d02` -- declara `EUPL` SIN version. "
  "La celda era FIEL: el que no declara version es el upstream, y es Eurostat."),
 ("compose/patterns.md",
  "| **EUPL** (vía `DESCRIPTION`) |",
  "| **EUPL** (vía `DESCRIPTION`) ⚠️ **desnuda EN LA FUENTE** |",
  "mismo artefacto que la anterior: Eurostat declara `EUPL` a secas."),
]

if __name__ == "__main__":
    antes, _ = FAM.celdas_de_columna_licencia()
    censo_antes = sorted(LEC.valor_declarado_102(c) for c, f, i in antes)
    hechas, saltadas = [], []
    for fichero, viejo, nuevo, razon in EDICIONES:
        t = open(fichero, encoding="utf-8").read()
        n = t.count(viejo)
        if n != 1:
            saltadas.append((fichero, viejo, n))
            print(f"  🔴 SALTADA ({n} coincidencias, se exige 1): {fichero} :: {viejo[:60]!r}")
            continue
        open(fichero, "w", encoding="utf-8").write(t.replace(viejo, nuevo, 1))
        hechas.append((fichero, viejo, nuevo, razon))
        print(f"  ✅ {fichero}\n      {viejo[:70]!r}\n   -> {nuevo[:90]!r}\n      razon: {razon}")
    desp, _ = FAM.celdas_de_columna_licencia()
    censo_desp = sorted(LEC.valor_declarado_102(c) for c, f, i in desp)
    # `101-P1c`: cuantos valores cambiaron FUERA de las ediciones
    da, dd = set(censo_antes) - set(censo_desp), set(censo_desp) - set(censo_antes)
    print(f"\n  censo de valores: antes {len(set(censo_antes))} distintos · despues {len(set(censo_desp))}")
    print(f"  valores que DESAPARECEN: {sorted(da)}")
    print(f"  valores que APARECEN:    {sorted(dd)}")
    print(f"\n  ediciones hechas: {len(hechas)} · saltadas: {len(saltadas)}")
    json.dump({"hechas": [(f, v, n, r) for f, v, n, r in hechas],
               "saltadas": saltadas,
               "desaparecen": sorted(da), "aparecen": sorted(dd)},
              open("compose/pasada102_escritor_resultado.json", "w"), indent=1, ensure_ascii=False)
