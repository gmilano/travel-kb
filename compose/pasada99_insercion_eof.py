#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apendices al final de fichero -- pasada 99 (travel).
Obligacion 113: guarda de idempotencia anclada a CABECERA PROPIA, con conteo.
`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`,
`compose/patterns.md` e `intel/trends.md` APENDAN AL FINAL (medido en el repo).
"""
import re, sys

def apendar(ruta, ancla, bloque):
    src = open(ruta, encoding="utf-8").read()
    n = src.count(ancla)
    if n:
        print(f"  ABORTA {ruta}: el ancla propia {ancla!r} ya aparece {n} vez/veces")
        return False
    antes = len(src.split("\n"))
    src = src.rstrip("\n") + "\n\n" + bloque.strip("\n") + "\n"
    open(ruta, "w", encoding="utf-8").write(src)
    print(f"  {ruta}: {antes} -> {len(src.split(chr(10)))} lineas "
          f"(+{len(src.split(chr(10)))-antes}); ancla {ancla!r} x1")
    return True

TOP = """
## 🥇🥇🥇 Pasada 99 (2026-12-29) — **las 26 huellas publicadas reproducen, y la que la 98 dio por rota era un fallo del RE-CHEQUEO**

> **Nominación 2 de la pasada 98, cumplida.** `n_min` sellado **antes** del primer byte de red: **18**.
> **Medido: 26 de 26 = 100,0 %**, comparando **bytes Y los 12 primeros hex del sha256**, con la ruta y la rama
> que cada fila publica, y barriendo 19 grafías × 2 ramas donde la fila no publica ruta.

🔴 **LO QUE SE RETIRA DE ESTA KB.** Las filas de `riege` de este mismo fichero (líneas ~1944-1945) publican
**1.873 B / `a217930c3503`**. La 98 midió «1.871 B / `d4a5559ce0ab`» y lo publicó como **la primera huella de
esta KB que no reproduce**. **Medido hoy: 1.873 B / `a217930c3503`, exactamente lo publicado.** El fichero
termina en **dos saltos de línea** y **`rstrip()` del contenido da 1.871 B / `d4a5559ce0ab`, al byte y al hash
la cifra de la 98.** 🔑 **El fichero nunca cambió; la medida que falló fue la que denunciaba el fallo.** Las dos
filas de `riege` **quedan confirmadas tal como estaban publicadas** y `98-D7` queda **retirado**. ⇒ `Patrón 131`.

### 🔴 Obligación 117, que esta pasada propone y se aplica a sí misma

**UNA HUELLA SE PUBLICA CON LA RUTA Y LA RAMA QUE LA PRODUJERON, O NO ES RE-COMPROBABLE.** De las 26
afirmaciones, **17 traen ruta y 9 no**; **ninguna de las 26 traía rama.** Las dos de `riege` sólo se pudieron
re-comprobar **porque sí traían `main/LICENSE.md` y `main/LICENSE`** — sin eso, un fallo no distingue «el
fichero cambió» de «miré el fichero equivocado». **Las filas nuevas de esta pasada traen ruta Y rama.**

### 🆕 La fila nueva de la pasada (una, y se dice que es una)

De los **12 candidatos** de las ocho consultas obligadas, **11 ya estaban publicados** (`grep` antes de
escribir, no después). Queda **uno**:

| Agente / artefacto | Repo | Licencia (leída por bytes, con ruta y rama) | ★ | `pushed_at` | Rol real |
|---|---|---|---|---|---|
| awesome-travel | [`unseen1980/awesome-travel`](https://github.com/unseen1980/awesome-travel) | **MIT** — `master/LICENCE` (**grafía británica**), 1.077 B, sha256 `7eabcc6d4b52`, «Copyright (c) 2022 Christos Koutsiaris» | **421** | 2026-12-03 | Índice curado de APIs y recursos de viaje. 🔴 **Documentación, no código**: se cita como mapa de proveedores, **no** como base sobre la que construir |

🔴 **Apareció en el intento 20 de 38.** Las grafías `LICENSE`, `LICENSE.md` y `license` dan 404 en las dos
ramas: **una sonda de 3 grafías habría publicado «sin concesión» sobre un MIT válido de 421★.**

### 📌 Lo que esta pasada NO escribe, y por qué

🔴 **Cero filas de relleno.** Las ocho consultas obligadas no devolvieron ningún otro repositorio de travel que
no estuviera ya aquí. **Las 4 regionales: 0, decimosexta pasada consecutiva.** Las 4 globales: **1**, el de
arriba — **`99-P4b` REFUTADA**, y es la primera vez en tres pasadas que el canal global produce.
⚠️ **`yealexchen/flyai` vuelve por vigésima vez** con el mismo *«MIT»* de README: **38 sondas, 0 concesiones.**
**No se le cambia la fila.**
"""

FOUND = """
## 🔍 Pasada 99 (2026-12-29) — **el estrato, medido entero: 65 de 105 declaran en manifiesto y sólo 3 traen dos**

> Nominación 3 de la 98: *«un arreglo sin caso que lo pruebe es una hipótesis»*. Barridos los **105** slugs del
> estrato `99-M2` (citados por ≥5 de los 8 ficheros) × **9 manifiestos** × **2 ramas**.

| magnitud | valor | contra lo sellado |
|---|---|---|
| repos con ≥1 manifiesto legible | **65 de 105** (61,9 %) | — |
| repos con **≥2** manifiestos | **3** | `99-P3` sellaba **≥8** ⇒ 🔴 **REFUTADA** |
| de ésos, con licencias que **discrepan** tras normalizar | **0** | `99-P3b` ⇒ 🔴 **REFUTADA** |

🔑 **Y el porqué se ve, que vale más que la cifra: cuando un repositorio trae dos manifiestos, sólo UNO lleva
el campo de licencia.** En los tres casos exactamente uno declara y el otro lo deja vacío. 🔴 **Para que el
`break` que la 98 quitó del locus 2 importase haría falta un repo donde LOS DOS declaren, y en 105 no hay
ninguno.** El arreglo se queda, pero **se declara como lo que es: correcto y sin ejercitar.**

### 🔴 El estrato ≥4 ficheros, y la cifra heredada que SÍ reproduce

**Obligación 116** (la 98 nació de una cifra de nominación que no reproducía). La nominación 5 de la 98 dice
que *«el escalón de 4 ficheros añade 131»*. **Medido con la misma definición de cita: `99-M2` = 105 (≥5),
`99-M3` = 236 (≥4), diferencia = 131, exacto.** 📌 **Se declara porque esta vez reproduce.**

| identificador | definición | valor |
|---|---|---|
| `99-M1` | slugs `github.com/owner/repo` distintos en los 8 ficheros | **1.712** |
| `99-M2` | estrato ≥5 de los 8 ficheros, sin tope de tamaño | **105** |
| `99-M3` | estrato ≥4 de los 8 ficheros, sin tope | **236** |
| `99-M4` | afirmaciones de huella auditadas (19 canal 1 + 7 canal 2) | **26** |

### 📌 Límites de fuente medidos en esta pasada

✅ **FUNCIONA:** `raw.githubusercontent.com` · `git ls-remote --symref` · `gh api search/repositories`
(devuelve `license.spdx_id`, `stargazers_count`, `pushed_at`) · `WebSearch` (las 8 consultas).
🔴 **NO FUNCIONA:** `curl -sI` (**403, vigesimoprimera pasada** — se usa `curl -s -o … -w '%{http_code}'`) ·
`gh api repos/{slug}` (403 para repos ajenos).
🔴 **`gh api search/repositories` devuelve SIN ITEM para repositorios que existen y `ls-remote` resuelve**
(`slasert/DarkPatternGuard`, `rok/ssim`): **la ausencia en el índice de búsqueda no es ausencia del
repositorio**, que es lo que `89-P3`/`retail` ya midió por la vía del renombrado.
📌 **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`: presupuéstese, cuarta pasada.**
"""

SOL = """
## 🏭 Pasada 99 (2026-12-29) — **la columna «Licencia» de estas tablas no es un campo: es PROSA, y se midió**

> Censo completo de **620 tablas** con columna de licencia en los 8 ficheros ⇒ **3.579 celdas**, **509 valores
> distintos**. 🔴 **Detectadas por POSICIÓN** (cabecera con separadora debajo), **no por forma** (`98-D6`).

| clase del valor publicado | valores | celdas |
|---|---|---|
| identificador de licencia que el lector resuelve | **84** | **2.454** |
| **declaración de AUSENCIA** (`NINGUNA`, `SIN CONCESIÓN`, …) | **46** | **505** |
| **familia DESNUDA, sin versión** (`Apache`, `GPL`, `EUPL`) | **11** | **95** |
| prosa, cifras, slugs y celdas que no declaran licencia | **368** | **525** |

🔑 **Para una plataforma vertical esto es lo accionable: el 14,1 % de las celdas de licencia de esta KB son
declaraciones de AUSENCIA, y hasta esta pasada se archivaban junto a «no lo leí».** Para un estudio
**«no hay permiso» y «no lo comprobé» son respuestas OPUESTAS**: la primera cierra la puerta, la segunda es una
tarea. **Ahora se distinguen** (`AUSENCIA:NINGUNA` contra `DESCONOCIDO:`).

### 🔴 Y lo que NO se arregla, a propósito: **`Apache` a secas no es una licencia**

**95 celdas** publican una familia **sin versión**: `Apache` (44), `GPL` (16), `EUPL` (14), `AGPL` (5),
`MPL` (4), `BSD` (4), `CC BY` (4). 🔑 **El lector tiene RAZÓN al negarse a resolverlas, y el defecto está en la
PUBLICACIÓN, no en el lector:** GPL-2.0 y GPL-3.0 son **incompatibles entre sí**, y `-only` contra
`-or-later` **cambia quién puede relicenciar**. Se marcan `INFRAESPECIFICADA:` **en vez de adivinar una
versión**. 🔴 **Para una plataforma que se va a customizar, «Apache» sin versión no permite firmar nada.**

### 📌 La regla de la 97 y la 98, confirmada otra vez sobre el plano de ésta

Cuando una plataforma trae **datos o padrones** junto al código, hay que mirar si tienen fichero propio. Esta
pasada lo vuelve a tocar por el lado de la grafía: **[unseen1980/awesome-travel](https://github.com/unseen1980/awesome-travel)**
(421★, índice de APIs de viaje) **declara MIT en `LICENCE` —grafía británica— y en ninguna de las otras 18
grafías probadas.** 🔴 **Suponer ausencia tras 3 sondas habría descartado un índice de proveedores usable.**
"""

if __name__ == "__main__":
    ok = True
    ok &= apendar("agents/top.md", "## 🥇🥇🥇 Pasada 99 (2026-12-29)", TOP)
    ok &= apendar("repos/foundations.md", "## 🔍 Pasada 99 (2026-12-29)", FOUND)
    ok &= apendar("verticals/solutions.md", "## 🏭 Pasada 99 (2026-12-29)", SOL)
    sys.exit(0 if ok else 1)
