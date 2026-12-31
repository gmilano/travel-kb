# Marcador — pasada 152 (`travel`) — 2026-12-31

**El sobre `compose/predictions_pasada152.md` se commiteó en `87ad8ae`, ANTES de la primera búsqueda.**
`git diff 87ad8ae -- compose/predictions_pasada152.md` = **vacío**, verificado antes y después del commit
de contenido (`062b2b0`). **El sobre no se anotó.**

## Marcador: 4 ACIERTO — 1 REFUTADA — 1 ACIERTO VACÍO

🔴 **Y no es un buen pase por el número.** `152-P5` **cumplió su bar y sus clases están mal en 3 de 5**;
`152-P1` salió **REFUTADA por el instrumento y la celda estaba bien corregida**. **Las dos cosas que esta
pasada aprendió salieron de la única refutación y del único control que se molestó en releer.**

| Cota | Veredicto | Medido |
|---|---|---|
| `152-P1` | 🔴 **REFUTADA** (por instrumento) | Cuerpo = *«Attribution 3.0 Unported»* ✅, 5 celdas protegidas **byte-idénticas** ✅, **censo 16 → 16** ❌ |
| `152-P2` | ✅ **ACIERTO** | Regionales **0** slugs · globales **0** nuevos · geografía **11** nuevos → **5** publicados |
| `152-P3` | ✅ **ACIERTO** | `kamra-pms` fechado por los dos lados; **50 de 72 celdas (69,4 %) sin fecha** |
| `152-P4` | ✅ **ACIERTO** | **9 de 10** adjudicados (bar ≥ 7) |
| `152-P5` | ⚠️ **ACIERTO EN LA LETRA, VACÍO EN EL FONDO** | Nombró ≥ 1 de cada clase ✅ — **3 de 5 clasificaciones FALSAS** |
| `152-P6` | ✅ **ACIERTO** (control) | Positivo `odoo/odoo` **1 de 30 en 200 → `LGPL-3.0`**; negativo **30 de 30 en 404** |

### `152-P1` — REFUTADA, y la celda estaba bien corregida

La cota pedía tres cosas y cumplió dos. **(a)** `MobilityData/gbfs` sirve **un solo** fichero de concesión
(`master/LICENSE` **200**, `main/LICENSE` **404**), **19.467 B**, `sha12 e6bc9e9c4747`, y dice literalmente
**«Attribution 3.0 Unported»** ⇒ `CC-BY-3.0`. La acusación de la 151 era **cierta**. **(c)** Las cinco
celdas protegidas quedaron **byte-idénticas** (sha de línea antes y después). **(b)** El censo **no bajó**.

🔑 **La causa es estructural y vale más que el veredicto:** el `CC-BY-4.0` que quedaba está en
`repos/foundations.md:10934`, **una fila que DESCRIBE el error recién corregido**, bajo la cabecera
`| Repo | lo que dice esta KB | … | veredicto tras verificar |`. `Patrón 340` (de la 151) dice que el papel
es de la TABLA — **y el clasificador de la 151 no reconoce la cabecera que la propia 151 inventó**.
Cerrando ese hueco (`censo152.py`) el censo da **15** y `gbfs` desaparece. ⇒ `Patrón 346`, `152-D1`.
**Regla: el bar de una corrección es la CELDA citada por fichero y línea, nunca un censo global.**

### `152-P5` — el acierto que no mide nada

Bar sellado: *«que el barrido separe las dos clases y nombre ≥ 1 de cada una»*. Lo hizo: **95 `INDEXADO`,
4 `MOVIDO`, 1 `NO_ESTA`** sobre los 100 sellados, con los 3 controles correctos en la misma corrida.
**Y al verificar las 5:**

- `HTenkanen/transx2gtfs` y `HemmaBo-se/hemmabo-mcp-server` → **`422` TRANSITORIO**: releídos resuelven su
  propio slug. **Dos `MOVIDO` falsos.**
- `Gribadan/RentTools` → clasificado **`NO_ESTA`** (muerto) **y está vivo**: es el nombre viejo de
  `Gribadan/RentTools.io`, **MIT**, **37★**, empujado **el mismo día**. **Un muerto falso, en la peor
  dirección.**
- `ApertureLabsLtd/RFIDler` e `IBM/cap` → `422` estable + `raw` 200: **no resueltos, se dejan abiertos.**

🔑 **El bar pedía SEPARACIÓN, no ACIERTO** — el mismo defecto de diseño que `89-P1` de `retail` (bar de
concentración sobre taxonomía con clase residual). ⇒ `Patrón 353`: **todo bar de clasificación lleva al
lado un bar de verificación de al menos N clases emitidas.**

## Nueve defectos, y cinco los imprimió un control antes de tocar un dato

- **`152-D1`** El clasificador de tablas de auditoría de la 151 **no reconoce la cabecera que la 151
  escribió**, así que la fila que documenta un error se cuenta como dato y **corregir el error no puede
  bajar el censo**. Coste: `152-P1` puntuada REFUTADA sobre un artefacto.
- **`152-D2`** 🔑 **Un `sed` que sustituyó sólo la PRIMERA línea de un docstring multilínea dejó una cadena
  sin cerrar; el censo devolvió `0` y `grep -c '🔴'` lo imprimió sin error.** **Un instrumento roto
  devolvió el número más halagador posible: «cero contradicciones».** **Nada lo detectó salvo mirar el
  `stderr` que el `grep` se comía.**
- **`152-D3`** 🔑 **`gh api --jq` imprime el JSON de error 422 por STDOUT**, así que `[ -n "$api" ]` contó
  **todos los errores como éxitos**: el primer barrido reportó **100 de 100 `INDEXADO`**, o sea *«catálogo
  perfecto»*. Validando por **FORMA de slug** aparecen 5 no indexados en la misma población.
  **Es `89-D8` de `retail` con otro disfraz.**
- **`152-D4`** Mi propia sonda de 15 grafías publicó **`0 de 30`** para `Kamra-PMS/kamra-pms`, que es una
  **ausencia falsa**: el fichero es **`license.txt`**, y **esta KB ya tenía el caso anotado en
  `repos/foundations.md:457` sin subirlo a regla**. ⇒ `Patrón 347`.
- **`152-D5`** 🔴 **Inferí que la rama explicaba la ausencia de Kamra y era la GRAFÍA.** `license.txt`
  sirve **200 en `main`, `master` y `develop`**. La rama por defecto sí es `develop` (y la de
  `OpenTripPlanner` es `dev-2.x`), pero **para OTP el fichero es byte-idéntico en `master` y `dev-2.x`**:
  **la hipótesis cara era la correcta y la barata era la mía.**
- **`152-D6`** **v4 devuelve `LGPL-2.1` para `OpenTripPlanner`** cuyo texto dice *«version 3 … or any later
  version»* ⇒ `LGPL-3.0-or-later`. La ventana de ±300 caracteres **cruza a una SEGUNDA concesión** (obra
  Apache-2.0 incorporada) y toma la versión de la equivocada. ⇒ `Patrón 349`.
- **`152-D7`** **La población que sellé para `152-P5` era el primer centenar ALFABÉTICO**
  (`0chu0/…` → `JSOS-SA/…`), que **por construcción no puede contener `pydevcasts/travelai`**, el único
  slug que esta KB sabía muerto. **Un tramo no es una muestra.** ⇒ `Patrón 351`.
- **`152-D8`** Heredé de `retail` que *«`raw` sigue un renombrado»* y lo usé como firma. **Medidos dos
  renombrados el mismo día: `raw` siguió el cambio de DUEÑO (`ipeaGIT` → `ipea`) y NO siguió el de NOMBRE
  (`RentTools` → `RentTools.io`).** ⇒ `Patrón 352`.
- **`152-D9`** `grep -c` **imprime `0` y sale con código 1**, así que cortó una cadena `&&` y el control
  del censo no llegó a correr en su primera invocación. **Es `89-D1` de `retail`, otra vez, en esta misma
  pasada.**

## Huecos abiertos

- **`152-G1`** Las grafías deben ser **16+** (`license.txt`, y probablemente `licence.txt`), y el barrido
  debe usar **`default_branch` que la API devuelve gratis** en vez de adivinar `main`/`master`.
- **`152-G2`** **Quinto canal de declaración: el metadato del gestor de paquetes.** `ipea/flightsbr` sirve
  un `LICENSE` de **34 B** que es un **fichero de PARÁMETROS** (`YEAR: 2022` / `COPYRIGHT HOLDER: Ipea`) y
  su concesión real está en `DESCRIPTION`: **`License: MIT + file LICENSE`**. **v4 dice `SIN_FAMILIA` y la
  API `NOASSERTION`: los dos en dirección RESTRICTIVA**, que para el estudio significa descartar un
  repositorio MIT utilizable. ⇒ `Patrón 348`.
- **`152-G3`** **`422` + `raw 200` no demuestra renombrado**, y desde este entorno **no se puede arbitrar**:
  `curl https://github.com/<slug>` da **403 en los 4 casos probados, incluido uno vivo** (es el proxy).
- **`144-G1`**, novena pasada: la región vive en el **frontmatter** y no en la **fila**. Cambio de esquema
  del compilador.

## Límites de fuente, re-medidos

- **FUNCIONA:** `gh api search/repositories` (da `stargazers_count`, `pushed_at`, `license.spdx_id` **y
  `default_branch`**), `raw.githubusercontent.com`, `WebSearch` (las 8 obligadas + 4 de geografía).
- **NO FUNCIONA:** `gh api repos/{slug}` → **403**; `https://github.com/{slug}` por HTML → **403**.
- **`curl -sI` no está roto** (`Patrón 305`), pero se usa `-o /dev/null -w '%{http_code}'`.
- 🔴 **El campo `license` de la API volvió a fallar, y esta vez en dirección RESTRICTIVA**:
  `NOASSERTION` para el **MIT** de `ipea/flightsbr`. **`retail` midió el fallo permisivo; travel mide el
  restrictivo. La autoridad no es ningún canal: son los bytes.**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)`** antes de poder publicar. **Presupuestar el paso.**

## Fichas de esta pasada

- **Sondas de red:** 360 (15 grafías × 2 ramas × 12 repos) + 34 (grafías 16 y ramas por defecto) +
  ~120 (barrido de dos canales, dos corridas) + ~25 (relecturas y cuerpos nuevos).
- **Patrones nuevos:** 346–353 (8). **Recetas:** `P152-1..3`. **Defectos:** 9. **Huecos:** 3 nuevos.
- **Filas nuevas publicadas: 5**, de **11** candidatos; **6 rechazos declarados con su motivo**.
- **Celdas corregidas EN SU LÍNEA: 2** (`repos/foundations.md:9550` y `:8884`).
- **Ruido `#92`** presente en los **8** entregables, **0 deletions** en ellos salvo las 2 correcciones.
