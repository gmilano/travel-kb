# Marcador — pasada 130 (`travel`)

**Sobre sellado en `3c6dc9d`, ANTES de la primera búsqueda. No anotado** (verificable con
`git diff 3c6dc9d -- compose/predictions_pasada130.md` = vacío).

## MARCADOR: 4 ACIERTO · 2 REFUTADA · 1 CONTROL excluido

| Cota | Bar sellado | Medido | Veredicto |
|---|---|---|---|
| **`130-P1`** | ≥ 4 de 24 familias NO conceden, EPL-2.0 dentro ⇒ ≥ 3 nuevas | **4 de 24**: `EPL-2.0` (declarada) + **`ODbL-1.0`, `BUSL-1.1`, `Elastic-2.0`** ⇒ **3 nuevas** | ✅ **ACIERTO, justo en el bar** |
| **`130-P2`** | ≥ 2 repos nuevos con artefacto REUSE | **0 de 97**, en **1.158 peticiones** | 🔴 **REFUTADA** |
| **`130-P3`** | ≥ 80 % de las celdas de `7.047` atadas al canónico menos el salto | **13 de 20 = 65 %**; las otras **7 no llevan huella** | 🔴 **REFUTADA** |
| **`130-P4`** | > 50 % de las cabeceras AGPL dicen `-or-later` | **160 de 163 = 98,2 %** | ✅ **ACIERTO** |
| **`130-P5`** | ≥ 6 filas nuevas con concesión LEÍDA del fichero | **10 de 12 conceden** (7 de viaje escritas, 3 genéricas excluidas) | ✅ **ACIERTO** |
| **`130-P6`** | ≥ 1 de los 6 países con instrumento de IA nombrado y fechado | **3**: Singapur, Japón, Australia | ✅ **ACIERTO** |
| **`130-P7`** | 0 repos nuevos por el canal REGIONAL | **0** — decimosexta saturación | ⬜ **CONTROL, excluido** |

🔑 **4 de 6 NO es un buen marcador aquí, y por la razón de siempre: las dos REFUTADAS enseñaron más
que dos de los cuatro aciertos.** `130-P2` gastó 1.158 peticiones para decir **un cero con
denominador**, que es una decisión de ingeniería publicable; `130-P3` cayó al descubrir que **7 de 20
celdas publican un tamaño en bytes sin huella**, y un tamaño sin huella no identifica un cuerpo.
🔴 **Y `130-P1` acertó justo en el bar (4, pedía 4): un acierto al límite no es una medición robusta
del ecosistema, es una medición robusta DEL BAR. Lo que de verdad cambió el plan de trabajo fue
`130-M3`, que no era una cota.**

## Dónde acerté el número y fallé la razón

🔴 **`130-P1` nombró a los que esperaba ver caer: `OSL-3.0`/`AFL-3.0`, `ODbL`, `BUSL` y `Elastic`.**
**`OSL-3.0` y `AFL-3.0` CONCEDEN** — su verbo (`Licensor grants You`) casa exactamente, que era
justo lo que yo predije que fallaría por *«exigir la grafía exacta»*. **De los cuatro nombrados,
acerté tres y fallé uno; y el que cayó sin estar nombrado fue `EPL-2.0`, que ya estaba declarado.**
**El bar se cumplió; la hipótesis causal que lo acompañaba era, en una cuarta parte, equivocada.**

🔴 **`130-P3` predijo *«el 19 son ocurrencias»*. Falso: son 45 ocurrencias y 20 celdas. El 19 no es
ninguna de las dos** (`130-D4`, `Patrón 260`).

## Lo que midió `130-M3`, que vale más que la cota que lo trajo

- **3 de las 4 familias sin verbo se recuperan añadiendo UN `re.I`.** `familia()` normaliza con `re.I`
  y `concede()` no. **El discriminante de BUSL y Elastic es la `y` minúscula de «you»** ⇒
  `Patrón 256`. **Medido y deliberadamente SIN APLICAR** (`128-P1`: arreglar antes de contar deja un
  bar vacío). Nominado con el número delante.
- **Segundo eje, nunca mirado: `BSD-2-Clause`, `BSD-3-Clause` y `Unlicense` no contienen su propio
  nombre** en su texto canónico ⇒ el lector devuelve `familia: None` **aunque los tres conceden**, y
  esta KB archiva `familia: None` como *«sin concesión localizable»* ⇒ `Patrón 257`.
- 🥇 **La intersección de los dos ejes es VACÍA.** **7 de 24 familias (29,2 %) mal leídas en al menos
  un eje**, y **mirando un eje no se ve el otro** — que es por qué cinco pasadas de arreglos dejaron
  el problema abierto: cada una arregló el eje que estaba mirando.

## El hallazgo que no venía en ninguna cota

**`letsfg/LetsFG` (2.357★, empujado 2026-12-27): `LICENSE` de 2.173 B = MIT literal (21 líneas) +
`COMMERCIAL USE ADDENDUM` que pide el 1 % del valor de cada reserva.** El campo de la API dice
`NOASSERTION`; el lector de esta KB dice `MIT · CONCEDE: true`; **sólo leer el fichero entero enseña
el 1 %.** 🔑 **Y ninguno de los dos instrumentos está roto: el apéndice dice «optional» y «we ask»,
así que NO es una restricción de licencia. La frontera comercial se mudó fuera de la concesión**
⇒ `Patrón 259`. **El paso que lo encontró (leer el fichero entero) es el único no automatizable de
la `Receta P130-1`.**

## Los seis defectos

**`130-D1`** las dos mitades del lector discrepan en `re.I` — **75 % del fallo de `130-P1`, un flag**.
**`130-D2`** 🔑 **el que más vale: MI instrumento dijo 6 familias sin nombre y son 3.** Busqué sobre
el texto **crudo**; `familia()` busca sobre la cabecera **plegada** con `" · "`, y `.{0,40}` no cruza
el `\n` que el título canónico de GNU lleva en medio. **`GPL-2.0`, `GPL-3.0` y `LGPL-2.1` eran un
artefacto mío.** **`130-D3`** **una lista de 4 nombres usada como enumeración de un directorio que
tiene 11** — en la pasada que medía un canal de directorio. **`130-D4`** el «19» heredado **no
corresponde a ninguna unidad** (45 ocurrencias / 20 celdas). **`130-D5`** `git ls-remote` contra un
repo inexistente devuelve **`could not read Username`**, un prompt de autenticación, **no un 404**:
inexistente y privado dan la misma señal. **`130-D6`** contar cabeceras AGPL **sin separar código de
activos** habría sacado una conclusión sobre el código a partir de metadatos de **tres logos**; y un
token `CC0-1.0\n\n')` probó que un `grep` de identificadores SPDX admite **cadenas dentro del código**.

🔑 **`D2`, `D3`, `D4` y `D6` son la misma ley (`Patrón 244`): la unidad —de carácter, de fichero, de
celda, de clase de artefacto— decide el número. Sexta pasada seguida. Tres de los cuatro se los hizo
esta pasada a sí misma y los cazó antes de publicar la cifra.**

## Límites de fuente medidos esta pasada

- ✅ **FUNCIONA:** `raw.githubusercontent.com` (**~1.400 peticiones, 0 fallos** — único canal que
  sirve la concesión) · `git ls-remote --heads` · `gh api search/repositories`
  (`stargazers_count`, `pushed_at`, `license.spdx_id`) · `WebSearch` (las 8 obligadas + 3 calibradas)
  · **`git clone --depth 1` de un repositorio público ajeno SÍ funciona** — nuevo este pase, y es la
  única forma de contar un directorio.
- 🔴 **`gh api repos/{slug}` y la API de árboles: 403** (*«sessions are bound to their configured
  repositories»*) ⇒ **no hay `ls` remoto; hay que clonar** (`Patrón 258`).
- 🔴 **El campo `license` de la API, medido otra vez y otra vez no-instrumento:** `NOASSERTION` sobre
  la **MIT íntegra** de `letsfg/LetsFG`, y `null` sobre `transitous`, que concede por REUSE.
- 🔴 **`git ls-remote` no distingue inexistente de privado** (`130-D5`).
- 🔴 **Dominios oficiales de la UE: sin tocar esta pasada; sigue vigente lo medido en la 129** (el
  bloqueo es la lista de permitidos de la sesión, no «la UE»).
- **`gmilano/travel-kb` necesitó `add_repo(access:push)`** — **octava pasada consecutiva**; hacerlo al
  principio sigue siendo lo correcto.
- **`spdx/license-list-data`: 24 de 24 textos servidos** (la 128 pidió 10, ésta 24).

## Higiene

**+7.380 líneas y CERO borrados en los ocho ficheros de contenido**, probado con el **test de
multiplicidad de líneas** (`pasada130_insercion.py`) y **no** con `--numstat` (`127-D8`, `128-D6`) —
aunque `--numstat` también imprime `N / 0` en los ocho. **Anclas MEDIDAS inmediatamente antes de
escribir** (`128-D3`): trending en **17** y **16**; `## Opportunities by region` en **560** y las
cuatro cabeceras `### <Región>` en **562 / 4847 / 10154 / 14938**; **`### Global` sigue sin existir**
(`grep -c` = 0). **`intel/market.md` se escribió al EOF sin tocar las cuatro cabeceras**, así que esas
coordenadas se publican como MEDICIÓN y no como control reproducible. Serie de ruido **#70** desde
`max(campo 23, máximo local LEÍDO 69) + 1` — **el campo va 46 ids por debajo, decimosexta pasada.**
Patrones **256-260**; recetas **P130-1..3**. Ids: **`130-Pn` / `130-Dn` / `130-Mn`**.
**`travel` no tiene `Makefile`.** **0 cabeceras de tabla huérfanas** (comprobado: toda cabecera va
seguida de su separador) y **0 filas de ejemplo**.

## Tokens inutilizables que esta pasada añade

Una **cifra heredada sin unidad** como dato · **`re.I` en una mitad del clasificador** como `re.I` en
la otra · el **título de una licencia** como presente en su texto canónico · una **lista de nombres de
fichero** como `ls` de un directorio · **`familia: None`** como ausencia de concesión · un **apéndice
dentro del `LICENSE`** como parte de la concesión · **`NOASSERTION`** como ausencia de licencia · un
**`grep` de `SPDX-License-Identifier`** como recuento de cabeceras (admite cadenas del código) ·
**cabeceras de licencia de un repo** sin separar código de activos · **`could not read Username`**
como 404 · **un acierto justo en el bar** como medición robusta del ecosistema.
