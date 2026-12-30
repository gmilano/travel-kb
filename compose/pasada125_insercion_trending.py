#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 125 (travel) -- PREPEND en los dos trending.md.
Los ficheros son APPEND-ONLY: seccion fechada nueva ARRIBA, historia DEBAJO.
Se EXIGE encontrar la cabecera de la pasada 124 en la linea medida y se ABORTA si no.
"""
import io, sys, os
KB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBJETIVO = {  # fichero -> (linea medida con sed -n '1,20p' | cat -n, bloque)
 "agents/trending.md": 17,
 "repos/trending.md": 16,
}
BLOQUES = {
 "agents/trending.md": """## 2026-12-30 — pasada 125: 🥇🥇🥇 **El buscador lleva TRES pasadas devolviendo este mismo KB, y el hallazgo de la pasada no salió de ninguna búsqueda: salió de abrir un módulo que tres artefactos citaban sin haber abierto**

> **Serie de ruido #65.** `125-P1` **REFUTADA** (5 de 28, bar ≥ 8) · `125-P2` **REFUTADA** (1, bar ≥ 2)
> · `125-P3` **ACIERTO** · `125-P4` **ACIERTO en 0** (undécima saturación regional) ·
> `125-P5` **REFUTADA en 0** · `125-P6` **ACIERTO en 1**. **SCORECARD: 3 ACIERTO / 3 REFUTADA.**

- 🔴 **CERO AGENTES NUEVOS, tercera pasada consecutiva.** Las ocho consultas obligadas devolvieron
  **9 slugs nombrables** y **los 9 ya estaban en el corpus** (comprobado con `grep -ril` sobre los
  ocho ficheros, no a ojo: 12, 10, 8, 8, 7, 4, 3 y 1 ficheros los citaban ya). **El único slug con 0
  citas es `aneelv75/github-trending`, un rastreador de trending que NO es de travel.**
  **Padding con licencia verificada sigue siendo padding** — cuarta aplicación de la lección de
  `retail` pasada 89.
- 🥇 **La nominación que esta pasada tenía que ejecutar NO TENÍA NADA QUE EJECUTAR, y se supo con
  cero red.** `122-D4` (caja en las grafías de licencia) **está arreglado desde la pasada 122**:
  `lector_concesion_v2.py` tiene **36 grafías** e **incluye `license.txt` en minúscula**. Las «21
  grafías» que `Patrón 239` atribuía al módulo son la **transcripción a mano** del comentario de
  `pasada124_canal_tree0.sh`, que **perdió 14 de las 36** — **11 de ellas justo las variantes de
  caja de `122-D4`**. ⇒ **`Kamra-PMS/kamra-pms` es un FALSO POSITIVO** y el «2 de 30» de `124-P3`
  **es 1 de 30**. Ver `Patrón 240`; corolario de `Patrón 239` **retractado in situ sin borrar**.
- 🔴 **Advertencia nueva sobre un agente YA publicado:** `TelivityAI/haip` (Apache-2.0, 73★) trae
  `THIRD_PARTY_LICENSES`, que **no es una concesión** sino **atribución de modelos**: dice que
  **no redistribuye pesos** y que el modelo va aparte como **GGUF para Ollama**, derivado de
  **Gemma 4 E4B** y **Qwen 3.5-4B**. **El código es Apache-2.0 y el modelo es otra cadena de
  licencias que no está en el repositorio.**
- 🟢 **Una fila CORREGIDA en vez de una fila nueva:** `GIScience/openrouteservice` publica
  **`LGPL-3.0` y estaba bien**; la «discrepancia» de la 124 era su propio `head -1`
  (`LICENSE` = GPL, pero **`LICENSE.LESSER` = LGPL** es el que concede). `125-P3` **ACIERTO**.
""",
 "repos/trending.md": """## 2026-12-30 — pasada 125: 🥇🥇🥇 **Dos cotas refutadas con el denominador CORRECTO: contar la composición fija el denominador y NO fija la tasa — y un 30 % que acusaba al corpus entero resulta ser 1,5 % sobre la población que acusaba**

> **Serie de ruido #65.** Nominaciones 1 y 3 de la 124, **ejecutadas**; nominación 2,
> **cerrada sin trabajo** porque no había nada que arreglar (`125-M1`).
> Instrumentos: `compose/pasada125_cardinalidad.sh`, `compose/pasada125_sinconcesion.py`,
> `compose/pasada125_grafias.py`. **Cero blobs de código descargados.**

- 🥇 **CARDINALIDAD DE CONCESIÓN, estrato entero (28 vivos de 30):** **23 con un fichero · 4 con dos
  · 1 con tres**. ⇒ **5 de 28**, contra un bar de **≥ 8**: `125-P1` **REFUTADA**. Y familias que
  difieren **contando sólo concesiones: 1** (`openrouteservice` = `GPL` + `LGPL`), contra **≥ 2**:
  `125-P2` **REFUTADA**.
- 🔑 **Por qué fallaron, que es lo que vale:** el sobre contó bien el **denominador** (28, no 30) y
  luego **dedujo convenciones de fichero desde la familia de licencia**. Medido: la convención GNU
  `COPYING` + `COPYING.LESSER` se cumple en **0 de 2** LGPL (`odoo` trae `LICENSE` + `COPYRIGHT`;
  `OpenTripPlanner`, sólo `LICENSE`) y la Apache `LICENSE` + `NOTICE` en **2 de 7**.
  **Una tasa supuesta sobre un denominador correcto falla igual de fuerte** → `Patrón 241`.
- 🟢 **El control declarado ANTES de medir evitó un ACIERTO falso:** familias distintas en **bruto =
  2** (habría despejado el bar) contra **concesiones = 1**. El segundo era `liketrek/TREK` =
  `AGPL-3.0` + un `NOTICE.md` sin familia. **Nombrar el modo de fallo antes del número fue lo único
  que lo impidió.**
- 🥇 **`Patrón 238` FUERA del estrato insignia: 1 de 67 (1,5 %), no 30 %.** De las filas que el
  corpus archiva como **sin concesión**, con rama resuelta por `ls-remote --symref`:
  **48 `main` · 18 `master` · 1 fuera** (`etalab/transport-profil-netex-fr` → **`v2.4`**).
  Re-sondeado en su rama verdadera: **ningún fichero de concesión en la raíz** ⇒ **0 de 67
  veredictos invalidados por la rama.** El 30 % describía **el criterio que eligió el estrato**
  —las filas mejor documentadas, que son proyectos grandes en ramas de release— **y no el mundo**
  → `Patrón 242`. **`Patrón 238` no se retracta: se le pone ámbito.**
- 🔬 **La API de GitHub como canal, medida en 9 filas y 3 canales: 7 coinciden · 2 `NOASSERTION`
  (`odoo`, `OpenTripPlanner`) · 1 INCORRECTA** (`openrouteservice` → `GPL-3.0` donde se concede
  `LGPL-3.0`). 🟢 **Y nombra `MIT` leyendo un `LICENSE.template`**, la grafía que **mi propio
  clasificador rechazó** (`125-D1`): **en esa fila la API es mejor instrumento que el mío.**
  🔴 **Donde se equivoca, se equivoca en dirección RESTRICTIVA.**
""",
}
for rel, linea in OBJETIVO.items():
    p = os.path.join(KB, rel)
    ls = io.open(p, encoding="utf-8").read().split("\n")
    i = linea - 1
    if not ls[i].startswith("## 2026-12-30 — pasada 124"):
        print("ABORTADO %s: linea %d no es la cabecera de la 124, es: %r"
              % (rel, linea, ls[i][:80]), file=sys.stderr)
        sys.exit(1)
    print("✅ %s linea %d = cabecera de la 124, verificada" % (rel, linea))
    ls[i:i] = BLOQUES[rel].rstrip("\n").split("\n") + ["", ""]
    io.open(p, "w", encoding="utf-8").write("\n".join(ls))
    print("   prependido, %d lineas" % (BLOQUES[rel].count("\n") + 2))
