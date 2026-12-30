# Sobre sellado — pasada 142 (`travel`) — 2026-12-30

**Sellado ANTES de la primera consulta de búsqueda y antes de correr un solo instrumento de medición
de esta pasada.** Se commitea en **su propio commit**. **El sobre no se anota**: se comprobará con
`git diff <commit-del-sello> -- compose/predictions_pasada142.md` = vacío.

## Convenciones MEDIDAS EN CÓDIGO para `travel`, no copiadas de `retail`

El `last_status` de la rotación trae las convenciones de `retail` (pase 89) y avisa, con razón, de
que `travel` tiene las suyas. Re-medidas hoy, antes de escribir nada:

| convención | valor medido | cómo se midió |
|---|---|---|
| idioma | **español** | `head` de los 8 ficheros de contenido |
| unidad | **`pasada NN`**, cerrada en la **141** | `git log`, `ls compose/predictions_*` |
| instrumentos | **`compose/code/pNN-slug/`** | `ls compose/code/` → `p139-recorte`, `p140-formas`, `p141-contradiccion` |
| sobre / marcador | **`compose/predictions_pasadaNN.md`** y `…_scored.md` | `ls compose/predictions_*` |
| `trending.md` | **PREPEND**: `agents` en la **línea 17**, `repos` en la **16** | `head -24` + `grep -n '^## '` |
| los otros 6 | **APPEND al final** | `tail` de cada uno |
| patrones | **`## Patrón NNN`, SECUENCIA GLOBAL** (no por pasada) — último **296** | `grep -ohE 'Patrón [0-9]+' \| sort -n \| tail` |
| recetas | **`Receta PNNN-n`**, por pasada — última `Receta P141-2` | `grep -ohE 'Receta P[0-9]+-[0-9]+'` |
| ids | **`NN-Pn`** (cotas), **`NN-Dn`** (defectos), **`NN-Mn`** (reparaciones) | `grep -ohE '14[0-9]-[A-Z][0-9]+'` |
| `Makefile` | **NO EXISTE** — `make gate`/`make accuse` son de `media` y aquí serían un control fabricado | `ls Makefile` |
| `intel/market.md` | **cuatro `###` regionales, ningún `### Global`** | `tail` del fichero |

🔴 **SERIE DE RUIDO: esta pasada publica `#82`**, desde `max(campo de flota 23, máximo local LEÍDO EN
LOS FICHEROS 81) + 1`. **NO desde `noise_series_next` (515)**, que es el contador que dejó `retail`:
`noise_series_semantics` prohíbe leerlo como global. Publicación canónica en `agents/trending.md`,
un solo id por pasada, estampado en cada fichero tocado (medido: así lo hizo la 141 con `#81`).

## Regla de redacción de bar, nueva y obligatoria desde esta pasada (`141-D1`)

**Las zonas de ACIERTO y de REFUTADA deben cubrir la recta entera de los enteros.** La 141 selló
`[25,75]` ACIERTO con REFUTADA `≤10` y `≥120` y dejó **un agujero** en el que cayó el resultado (19),
que no era ni una cosa ni la otra. 🔑 **Lo grave del agujero no es el agujero: es que invita a leerlo
como «cerca del bar» y apuntarse medio acierto.** **Los seis bares de abajo se comprueban uno a uno:
no queda ni un entero sin veredicto.**

---

## Censo PREVIO, corrido antes de sellar (`139-D3`: un bar sobre una población que nadie contó mide
la población)

`compose/code/p142-reuse/censo142.py`, **cero red**, sobre los 3 ficheros entregables:

- **3.134 filas** de tabla traen al menos un slug de `github.com/`.
- **292 de ellas AFIRMAN AUSENCIA DE CONCESIÓN y traen slug** → **300 celdas** sobre
  **238 slugs distintos** (171 filas en `agents/top.md`, 93 en `repos/foundations.md`, 28 en
  `verticals/solutions.md`). **31 de los 238 aparecen en más de una celda de ausencia.**
  Más citados: `michaelpersonal/trip-optimizer` (10), `MobilityData/gbfs` (8), `yealexchen/flyai` (7),
  `prhost/fnrh-sdk` (6), **`public-transport/transitous` (4)**.
- **De los 238, 236 ya tienen rama por defecto resuelta** en
  `compose/code/p139-recorte/ramas_1742.tsv` (158 `main`, 71 `master`, **2 `NOEXISTE`**, y 5 con rama
  rara: `turkish`, `dev`, `develop`, `v2.4`, `developMain`); **2 no están en ese fichero**
  (`howl-anderson/ATIS_dataset`, `qandos-git/AFRD-arabic-fake-reviews-dataset`) y se les resolverá
  la rama con `git ls-remote --symref` **sin tubería**.

🔴 **DEFECTO DE LA PROPIA NOMINACIÓN, impreso por el censo antes de sellar — `142-D1`.** La
nominación 1 de la 141 habla de *«cientos de celdas **SIN CONCESIÓN**»*. Esa grafía aparece
**3 veces en toda la KB**. El vocabulario que esta KB usa de verdad es **«sin licencia» (580),
«SIN LICENCIA» (104), «no tiene licencia» (89), «sin fichero de licencia» (73)…** 🔑 **Una
nominación que nombra una cadena que el corpus no usa habría devuelto 3 y habría parecido que no hay
población.** El censo de arriba es con el vocabulario medido, no con el citado.

## Controles de entorno, impresos ANTES de sellar

| control | resultado |
|---|---|
| `curl -sI` sobre una URL **404** | `HTTP/1.1 200 Connection Established` — 🔴 **CUARTA pasada consecutiva que lo mide: el comando que manda el prompt de ingesta sigue roto para las doce industrias** |
| `curl -s -o /dev/null -w '%{http_code}'` sobre **la misma** URL | **`404`** |
| el mismo comando sobre `odoo/odoo@master/LICENSE` | **`200`** (control positivo) |
| `git ls-remote --symref … HEAD` sobre `odoo/odoo` | **funciona** → `refs/heads/20.0` |
| `git ls-remote --exit-code` sobre repo inexistente, **sin tubería** | **`rc=128`** |
| `gh api repos/{slug}` | **HTTP 403** — la sesión está atada a sus repositorios configurados |
| `gh api search/repositories` | **funciona** (`pushed_at`, `stargazers_count`, `license.spdx_id`) |
| `license.spdx_id` de `odoo/odoo` en esa misma llamada | **`NOASSERTION`** 🔴 — el cuerpo del fichero dice **LGPL-3.0** y la 141 lo verificó en 4 refs. **El campo `license` de la API vuelve a ser inservible, y se declara aquí para no volver a usarlo.** |

---

## `142-P1` — nominación 1 de la 141: el EJE, no la longitud de la lista (`Patrón 296`)

La 141 midió que un barrido de **40 grafías de NOMBRE DE FICHERO** dijo «sin concesión» de
`public-transport/transitous`, que **sí declara licencia**: `REUSE.toml` **200**, `LICENSES/MIT.txt`
**200**, `LICENSE` **404**. **La concesión vive en un DIRECTORIO.** 🔑 **Esta KB ha barrido 12, 15,
17, 20, 26, 40, 41 y 45 grafías: el eje estaba equivocado, no la longitud de la lista.**

**Población sellada: los 238 slugs del censo**, cada uno **en la rama que le resuelve
`ramas_1742.tsv`** (no en `main` por defecto). **Sondas selladas, 10 por repo:**
`REUSE.toml`, `.reuse/dep5`, y `LICENSES/<ID>.txt` para
`MIT`, `Apache-2.0`, `GPL-3.0-or-later`, `AGPL-3.0-or-later`, `BSD-3-Clause`, `CC0-1.0`,
`CC-BY-4.0`, `EUPL-1.2`. **= 2.380 sondas.**

**Predicción numérica: 6 de los 238 devuelven `200` en al menos una de las 10 sondas.**

- **Bar que cubre la recta entera: `[3, 15]` ⇒ ACIERTO. `0, 1, 2` ⇒ REFUTADA. `≥ 16` ⇒ REFUTADA**
  (un `≥16` diría que la ausencia publicada por esta KB es masivamente falsa y habría que re-auditar
  las 300 celdas antes de creérselo).
- **CONTROLES OBLIGATORIOS, por la MISMA ruta de código `sonda()`, impresos ANTES del veredicto:**
  **2 POSITIVOS** — `public-transport/transitous` debe dar `200` en `REUSE.toml` **y** en
  `LICENSES/MIT.txt` (es el caso que la 141 ya midió: si no reaparece, el barrido está roto, no
  vacío); **2 NEGATIVOS NUEVOS** — una grafía inventada sobre un repo vivo y un repo inventado deben
  dar `404`. 🔴 **Una ausencia sin control positivo por la misma función es indistinguible de un
  fetch roto** (`141-P3`).
- **OBLIGACIÓN:** para cada `200`, publicar **qué concede** leyendo el cuerpo, no el nombre del
  fichero, y la columna **«¿de quién es esa familia?»** (`Patrón 290`).
- 🔴 **TRAMPA DECLARADA: un `REUSE.toml` que exista pero NO contenga ninguna cláusula de licencia
  (p. ej. sólo `version = 1` y anotaciones de copyright) NO es una concesión** y no cuenta como
  celda rescatada. Hay que decirlo en vez de sumarlo.
- 🔴 **SEGUNDA TRAMPA: el rescate no es «la celda estaba mal».** Una celda que dice «sin licencia»
  escrita cuando el repo no tenía `LICENSES/` **era cierta entonces**. Se publicará el `pushed_at`
  del repo para no acusar de error lo que puede ser antigüedad.

## `142-P2` — nominación 2 de la 141: cuerpos REALES dentro del conjunto de controles (`141-D3`)

`141-D3` es el defecto que más enseñó de la 141: el arreglo de H4 **pasó los 16 controles sintéticos
y rompió un cuerpo real** (`repull-channel-manager`, cuya ancla de licencia está en el TL;DR, fuera
de la ventana de ±160 caracteres). 🔑 **Un conjunto de controles sin cuerpos reales no puede ver el
intercambio precisión/recall.**

🔴 **El 4 de la 141 NO es la línea base de este bar** (`obligación 145`): es un resultado **ya
puntuado**, y partir de él sería puntuar dos veces lo mismo. **El bar se sella contra la asignación a
mano de la 139, igual que la 140 y la 141.**

**Cambio sellado: H4 se re-escribe con ancla de FRASE** — el número y su unidad deben estar en la
**misma frase** (cortada por `.`, `;`, `:`, salto de línea o fin de celda de tabla) que una palabra
de licencia, **en vez de dentro de una ventana de ±160 caracteres**. **Los 10 cuerpos de
`compose/pasada140_recortes/` entran en el conjunto de controles.**

**Predicción numérica: el clasificador coincide con la asignación a mano de la 139 en 6 de los 8.**

- **Bar que cubre la recta entera: `[6, 8]` ⇒ ACIERTO. `[0, 5]` ⇒ REFUTADA.**
- **Controles obligatorios, impresos ANTES de puntuar:** los **16** de la 141 **sin tocarlos**, más
  **el cuerpo real de `repull-channel-manager` como control POSITIVO de H4** (debe dar
  `5_UMBRAL_DE_USO`) y **el articulado íntegro de la MIT como control NEGATIVO** (no debe disparar
  ninguna forma).
- 🔴 Si un control negativo dispara, **se arregla antes de puntuar y se dice cuál**.
- **CERO RED.**

## `142-P3` — nominación 3 de la 141: el canal de TABLA, bilingüe (`141-D4`)

`141-D4`: el canal de tabla **asume que el tipo de artefacto está en inglés y al principio de la
celda**; `MRJonam91/OpenBureaucracy` escribe **`Codice / Code`**. La 140 ya había medido que ese mismo
fichero es bilingüe (`140-D3`) **y el canal nuevo volvió a asumir inglés**. Lección comprada y no
aplicada, dos pasadas seguidas.

**Predicción numérica: de las celdas de tipo-de-artefacto de los 10 cuerpos, 9 casan con un ancla que
acepte `<idioma> / <inglés>` en cualquier orden, contra las 6 que casan hoy.**

- **Bar que cubre la recta entera, sobre la GANANCIA (casadas con ancla bilingüe − casadas hoy):**
  **`≥ 2` ⇒ ACIERTO. `[0, 1]` ⇒ REFUTADA. Una ganancia NEGATIVA ⇒ REFUTADA y además defecto**
  (un ancla más laxa que casa menos significa que está rota).
- **El denominador se publica**: cuántas celdas de tipo-de-artefacto hay en total en los 10 cuerpos.
- **CERO RED.**

## `142-P4` — el canal regional, decimotercera medición consecutiva

Las ocho consultas obligadas del prompt (4 globales + 4 regionales × North America / EMEA / APAC /
LATAM) se corren **enteras**, con el año **calculado**, no fijado.

**Predicción: las consultas REGIONALES devuelven 0 repositorios verificados nuevos** (que no estén ya
en una fila de esta KB), medido con `grep -F` contra los 8 ficheros.

- **Bar que cubre la recta entera: `0` ⇒ ACIERTO (decimotercera saturación). `≥ 1` ⇒ REFUTADA.**
- **Controles obligatorios, impresos ANTES del veredicto:** 2 positivos (un slug que SÍ está en la KB
  debe dar «ya presente») y 2 negativos **NUEVOS** (un slug inventado debe dar «no presente»).

## `142-P5` — el canal global, tercera medición de la saturación

`140-P7` predijo `≥1` y salió REFUTADA en 0. `141-P5` predijo `0` y salió **REFUTADA en 1**
(`FoundationAgents/MetaGPT`, MIT leído del cuerpo, 71.893★) **y cero de travel**.

🔴 **`141-D5` fue un defecto de SOBRE: la cláusula «un repo que no sea de travel cuenta para el bar»
se heredó de un bar que apuntaba al revés y ablandaba o endurecía la medición según cómo se leyera.
Esta pasada la escribe UNA sola vez y sin ambigüedad:**

**Predicción: las consultas GLOBALES devuelven 0 repositorios verificados nuevos QUE SEAN DE TRAVEL.**

- **Bar que cubre la recta entera: `0` ⇒ ACIERTO. `≥ 1` ⇒ REFUTADA.** **El bar cuenta SÓLO repos de
  travel.** Un repositorio verificado que no sea de travel **NO cuenta para el bar**, **se nombra en
  el marcador** y **no entra en ninguna tabla entregable**: padding con licencia verificada sigue
  siendo padding.
- La existencia se resuelve con `git ls-remote --symref` **sin tubería**, y la licencia **leyendo el
  cuerpo del fichero de concesión en esa rama** — nunca el campo `license` de la API (equivocado
  **5 veces en esta flota contando el `NOASSERTION` de `odoo/odoo` de hoy**) ni una insignia del
  README (`Patrón 279`).

## `142-P6` — ¿caduca una tabla de ramas? El riesgo propio de `142-P1`

`142-P1` sonda cada repo **en la rama que le resolvió la 139**. Si esa tabla ha caducado, un `404`
de esta pasada no dice «no hay REUSE»: dice «esa rama ya no existe». **El riesgo se mide, no se
supone.**

**Predicción numérica: de los 236 slugs del censo con rama en `ramas_1742.tsv`, 5 resuelven hoy una
rama por defecto DISTINTA de la que ese fichero registró** (incluyendo pasar a `NOEXISTE` o salir de
él).

- **Bar que cubre la recta entera: `[1, 20]` ⇒ ACIERTO. `0` ⇒ REFUTADA** (y un 0 sería un resultado
  útil: diría que la tabla de ramas es reutilizable sin re-resolver). **`≥ 21` ⇒ REFUTADA**, y
  significaría que `142-P1` se corrió sobre refs caducadas y su número no vale.
- **Se resuelve con `git ls-remote --symref … HEAD` SIN TUBERÍA** (`141`: una tubería descarta el
  código de salida de `git`), y se publica la lista completa de los que cambien.

---

## Reglas de higiene que esta pasada se impone y contra las que se puede medir

1. **`curl -sI` NO se usa.** Re-medido hoy antes de sellar: devuelve `200 Connection Established`
   para una URL 404. **Cuarta pasada consecutiva que lo mide y es el mismo prompt para las doce
   industrias.**
2. **La licencia se lee del CUERPO del fichero de concesión, en la rama que devuelve
   `git ls-remote --symref`.** Nunca del campo `license` de la API ni de una insignia.
3. **Ninguna fila de cabecera ni de ejemplo se publica como dato.** Si hay tres hallazgos reales se
   escriben tres filas **y se dice que son tres.** Menos filas reales siempre ganan al relleno.
4. **Las cifras de mercado de fuente patrocinada o de proveedor se citan como FUENTE SECUNDARIA**, no
   se promedian y no se convierten en base de cálculo.
5. **El sobre no se anota.**
6. **Las ausencias se escriben.** Si una región no devuelve nada relevante, se dice con esas palabras:
   una ausencia declarada es información y el silencio parece cobertura.
7. **`OTRA` se puntúa aparte y se excluye de todo recuento de aciertos** (`138-D5`).
8. **NUEVA, de `141-D1`: ACIERTO y REFUTADA cubren la recta entera.** Comprobado arriba cota a cota.
9. **NUEVA, de `141-D3`: ningún clasificador se puntúa sólo contra fixtures sintéticos.** Los 10
   cuerpos reales entran en el conjunto de controles de `142-P2`.
