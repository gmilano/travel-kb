# Sobre sellado — pasada 170 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** **sólo el `git clone`
de este repositorio** (y el `add_repo` que lo habilitó). **Cero `WebSearch`, cero
`search/repositories`, cero `raw.githubusercontent`, cero `git ls-remote`, cero `curl`, cero
`gh api`.** Todo lo que sigue se midió **en local**, sobre ese clon: los ocho ficheros de contenido,
el sobre y el marcador de la 169, y los instrumentos `compose/code/p169-…`.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, no se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada y no heredadas de `retail`:**
   idioma **español**; unidad **`pasada NN`**, cerrada en **169** ⇒ ésta es la **170**.
   Los dos `trending.md` **ANTEPONEN** `## YYYY-MM-DD — pasada NN: ...` — medido de nuevo:
   **línea 17** en `agents/trending.md`, **línea 16** en `repos/trending.md`. Los otros seis
   **APILAN AL FINAL**: `agents/top.md`, `repos/foundations.md` y `verticals/solutions.md` como
   `## Añadido YYYY-MM-DD (pasada NN) — ...`; `compose/patterns.md` como `## Receta P170-n`
   (**numeración por pasada, no global** — verificado: la 169 cerró en `P169-4`);
   `intel/trends.md` como `## Añadido ... (pasada NN)` y **cierra con**
   `## Nominaciones para la pasada NN+1`; `intel/market.md` con
   `## Tamaño de mercado — pasada NN addendum: ...` y `## Oportunidades por región — pasada NN
   (fecha): ...` con **cuatro `###` regionales (North America, EMEA, APAC, LATAM) y SIN
   `### Global`**, seguido de `### 🔧 Higiene de esta pasada`. Ids **`NN-Gn`, `NN-Dn`, `NN-Pn`** —
   **no existen `NN-Fn` ni `NN-Rn`** (son de `media`).
   🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` / `make accuse` aquí sería un
   **control fabricado**.

2. **🥇 LA SERIE DE RUIDO: LA CABEZA REAL ES `#286` Y EL CAMPO DE `rotation.json` DICE `23`.**
   Medido con el marcador literal y **sin distinción de mayúsculas** — el error de medición de esta
   pasada, corregido antes de sellar: un `grep` en minúscula devolvió **máximo `#28`** porque la
   KB escribe **`**Serie de ruido #NNN.**` con S mayúscula**; con `-i` salen **334 apariciones** y
   la cabeza es **`#286`** (la 169 consumió `#279`–`#286`). El campo
   `noise_series_by_industry.travel` lee **`23`** ⇒ **263 ids POR DEBAJO**: **séptima caída en la
   misma trampa** tras `gaming`, `enterprise`, `media`, `retail`, la 168 y la 169.
   ⇒ **Esta pasada publica `#287`–`#294`**, uno por fichero de contenido, en orden de fichero.
   🔑 **Y la lección nueva no es la trampa del campo, que ya estaba medida seis veces: es que
   UN BARRIDO INSENSIBLE A MAYÚSCULAS NO ES EL MISMO BARRIDO. La medición en minúscula no falló
   ruidosamente — devolvió un número plausible (`#28`) que habría reiniciado la serie 258 ids por
   debajo.** Familia de `168-D5` (`eol` → `Seoul`) y de `169-D5` (`license.txt` en minúsculas):
   **la grafía del patrón es parte del instrumento.**
   **Controles que se corren antes de escribir:** colisión de `#287`…`#294` (se exige **0
   apariciones** de cada uno), positivos `#286`, `#279`, `#271`, y un negativo **nuevo**
   (`#49021` ya se publicó en la 169: **un negativo publicado deja de ser negativo**, 5.ª vez que
   esta KB lo anota). `#632`–`#646` sigue siendo la excursión repudiada.

3. **Conjuntos de entrada ya en disco, leídos y ABIERTOS antes de sellar:**
   - **`compose/code/p170-inexistencia/sujetos.tsv`** — los veredictos de inexistencia de los ocho
     ficheros reducidos a **los que tienen SUJETO**: un primer barrido devolvió **74 tokens con
     forma `owner/repo`** y **abrirlos lo deshizo** (incluía `odoo/odoo`, `apache/ofbiz` y los
     cuatro controles negativos deliberados de la propia KB). Con la regla de sujeto quedan
     **12 líneas / 7 slugs reales**: `microsoft/ai-travel-agents`,
     `imorte/passport-index-dataset`, `anthonyrodrigues443/checkout-auditor`,
     `aiconec/garp-hotel`, `beans69584/around-nippon`, `blip456/openskimap-planner`,
     `gribadan/renttools`. 🔑 **Declarado aquí porque es `169-D2` evitado, no descubierto: el
     recuento de 74 se abrió ANTES de sellar, no después.**
   - **`compose/code/p170-cabecera/filas_all.txt`** — **1.090 slugs distintos** en
     `repos/foundations.md` por orden de aparición; `filas200.txt` son los **200 primeros**
     (superconjunto del `filas50.txt` de la 169, con el que es comparable).
   - **67 slugs distintos** declarados **«sin concesión»** en los ocho ficheros, y los anchos de
     sonda que esta KB ha declarado históricamente (**4, 5, 6, 10, 14, 15, 16, 17, 18, 20, 21, 27
     grafías** — la de **15** aparece 113 veces).
   - Dos tokens con **forma de slug que NO son repositorios**, ya identificados y excluidos:
     `medusajs/medusa@develop/NO_EXISTE_P141_XYZ.md` (un **control negativo de FICHERO**) y
     `schemas/gtfs_realtime_source_schema.json` (**una ruta de fichero**, cuyo `NO_EXISTE_EL_CAMPO`
     habla de un **campo**, no de un repositorio). Familia `89-D7` / `169-D7`.

4. **Límites del entorno, heredados y NO re-medidos antes de sellar:** `curl -sI` → **403**
   (usar `-o /dev/null -w '%{http_code}'`); `gh api repos/{slug}` → **403**;
   `gh api search/repositories` → funciona; `raw.githubusercontent.com` → 200;
   **cualquier host ajeno a GitHub → 403 por política de red** (`168-G2`, **CERRADO: no se re-mide
   ni se re-nomina**). El código HTTP de `github.com/{slug}` es **403 constante** (`167-D4`).
   `column` no está instalado.

## Cotas selladas

### `170-P1` — 🥇🥇🥇 Re-auditar los «NO EXISTE» escritos con UN SOLO CANAL (nominación 1, `169-P5`)
La 169 midió que `ESTADO_CERO_BIEN_FORMADO` **no es prueba de ausencia**: `manasshete/checkout-auditor`
responde 4 de 12 en `raw` y **cero** en el índice. La población ya está acotada a **7 slugs** (arriba).
**ACIERTO si**: corriendo **los dos canales de `168-P2`** (`raw` sobre **≥ 2 ramas × ≥ 6 grafías** y
`search/repositories` **por nombre con el owner suelto**), **≥ 1** de los 7 pasa de **«no existe»** a
**«no indexado»** — es decir, `raw` lo encuentra, o el índice lo encuentra bajo el mismo slug.
**REFUTADA si**: los **7** quedan confirmados como ausentes por los dos canales **de acuerdo**.
**FIXTURE obligatorio:** `manasshete/checkout-auditor` debe volver a dar **EXISTE** por `raw`; si el
fixture deja de dispararse, la cota **no se puntúa** (es el instrumento el que falló).
🔴 **Prohibido usar `ls-remote` o el código HTTP de `github.com` como canal de existencia** (`167-D4`).
Se reporta además, sin puntuar, los **dos tokens con forma de slug que no son repositorios**.

### `170-P2` — 🥇🥇 Re-sondar con 24 grafías lo declarado «sin concesión» con ≤ 16 (nominación 2, `169-D5`)
`itskovacs/trip` guardaba su MIT en **`license.txt` en minúsculas** y una sonda de 13 grafías lo dio
por no licenciado. Esta KB ha barrido 4, 5, 6, 10, 14, 15, 16, 17, 18, 20, 21 y 27 grafías, y **la de
15 aparece 113 veces**.
**ACIERTO si**: re-sondando con **≥ 24 grafías (minúsculas incluidas) sobre `main` Y `master`** los
slugs marcados «sin concesión», **≥ 1** recupera una **concesión legible leída del fichero**.
**REFUTADA si**: **0** recuperan.
🔴 **Excluidos por pared ya medida, no se gastan sondas en ellos:** `Jonty/airline-route-data` y
`benaus187/TRAIVEL` (32 sondas), `yealexchen/flyai` (24 grafías) y `Esri/public-transit-tools`
(24 grafías sobre `master`, `169-G2`).
🔴 **Sondar sólo `main` pierde el 38,8 %** (19 de 49 concesiones viven en `master`, `169-D5`).

### `170-P3` — Toda afirmación de frescura ajena caduca ella misma (nominación 3, `169-D3`)
La advertencia de visados era cierta al escribirse y **falsa nueve días después**, y nada en el fichero
obligaba a volver a mirarla.
**ACIERTO si**: localizadas las afirmaciones del tipo *«lleva N meses/años sin push»* / *«archivado»*
sobre repositorios del censo y re-medido su `pushed_at`, **≥ 1** resulta **caducada** (el repositorio
tiene push posterior al que la frase implica).
**REFUTADA si**: **0** han caducado.
🔴 **Marcar, no borrar** (`166-G1` / `167-P4`). Y la marca nueva **lleva fecha de re-medición**, o
reproduce el defecto que esta cota existe para cerrar.

### `170-P4` — `archived` de la API contra el README (nominación 4, `169-D6`)
`ilyankou/passport-index-dataset` responde **`archived: false`** mientras su README dice *«this repo …
is now archived»*. **El campo es el ajuste administrativo de GitHub; el README es la intención del autor.**
**ACIERTO si**: sobre las **50 primeras filas** del catálogo de cabecera (`filas200.txt`, las mismas 50
que midió la 169 ⇒ comparable), **≥ 2** repositorios discrepan: API `archived:false` **y** README con
lengua de archivo (*archived*, *no longer maintained*, *unmaintained*, *deprecated*, *read-only*,
*sin mantenimiento*).
**REFUTADA si**: ≤ 1 discrepa.
🔴 **Normalizar con `tr '\n' ' '` antes de buscar cualquier frase** (`168-D4`), y **`\b` obligatorio en
términos cortos** (`168-D5`). El `ilyankou` conocido **cuenta como fixture, no como hallazgo**: para
ACERTAR hacen falta **≥ 2 contando sólo los NO conocidos**, es decir ≥ 2 además de él.

### `170-P5` — 🔧 El canal del SUJETO necesita un denominador (nominación 5, `169-G3`)
`169-P2` salió **1 de 1**: el falso positivo rechazado y el fixture conservado. **Una precisión del
100 % sobre un solo disparo no es una estimación de precisión**, y así queda dicho para que no se cite
como tal.
**ACIERTO si**: barriendo **200 filas** en vez de 50 y exigiendo **≥ 3 coincidencias de vocabulario**
por repositorio, el canal del sujeto de la `Receta P168-4` da **≥ 3 disparos** y precisión **≥ 80 %**,
**sin perder el fixture** `ilyankou/passport-index-dataset`.
**REFUTADA si**: hay **< 3 disparos** (el denominador sigue sin existir) **o** la precisión queda < 80 %
**o** el fixture deja de dispararse.
🔴 **Sigue prohibido ampliar el vocabulario antes de tener el denominador** (`169-P2`).

### `170-P6` — Canal de descubrimiento con las cuatro condiciones en la misma frase
La 169 se cumplió **al triple** (7 altas) y **todas del canal GLOBAL**; el regional quedó medido como
**envenenado Y saturado** en la 168 y confirmado en la 169 (**no se re-nomina**, pero las 8 consultas
obligatorias se corren igual y se declara lo que devuelven).
**ACIERTO si**: las consultas obligatorias (4 globales + 4 regionales) dan **≥ 2 repositorios** que
cumplan **las cuatro cosas**: (a) **del dominio de travel** —probado **leyendo la descripción**, y
**`full_name` + `description`**, no el slug solo (`169-D4`)—, (b) **ausentes del censo de 1.090 slugs**,
(c) **concesión LEÍDA DEL FICHERO** (no del badge ni del campo `license` de la API), (d) **piso de
salud** (≥ 50★, push ≤ 12 meses, `archived:false`) **más la cabecera del README limpia**.
**REFUTADA si**: ≤ 1.
🔴 **Padding con licencia verificada sigue siendo padding: un repo fuera de plano no cuenta.**
🔴 **`MIT` ≠ `MIT-0` (`167-D1`)**: lo distingue una **AUSENCIA** ⇒ comprobar la cláusula de atribución.
🔴 **El orden de lectura de la concesión es `Receta P169-1`: puntero → cabecera → cláusula →
normalizar → 24 grafías.** Cabecera-primero es **necesario pero no suficiente**: 8 de 48 (16,7 %) no se
resuelven por cabecera.

---
*Sellado antes de la primera consulta. Marcador en `compose/predictions_pasada170_scored.md`.*
