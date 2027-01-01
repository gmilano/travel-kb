# Sobre sellado — pasada 168 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** **sólo el `git clone
--depth 1` de este repositorio** (`583e9fa`). **Cero `WebSearch`, cero `search/repositories`, cero
`raw.githubusercontent`, cero `git ls-remote`, cero `curl`.** Todo lo que sigue se midió **en
local**, sobre ese clon: los ocho ficheros de contenido, el sobre y el marcador de la 167, y los
instrumentos `compose/code/p164-renombre/*`, `p165-canal/*`, `p166-*/*` y `p167-*/*`.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, no se puntúa como ciego)

1. **Convenciones de `travel`, medidas en código y no heredadas de `retail`:** idioma **español**;
   unidad **`pasada NN`**, cerrada en **167** ⇒ ésta es la **168**. Los dos `trending.md`
   **ANTEPONEN** `## YYYY-MM-DD — pasada NN: ...` en la línea **17** (`agents`) y **16** (`repos`).
   Los otros seis **APILAN AL FINAL**: `agents/top.md`, `repos/foundations.md` y
   `verticals/solutions.md` como `## Añadido YYYY-MM-DD (pasada NN) — ...`; `compose/patterns.md`
   como `## Receta P168-n` (**numeración por pasada, no global**); `intel/trends.md` como
   `## Añadido ... (pasada NN)` y cierra con `## Nominaciones para la pasada NN+1`;
   `intel/market.md` con `## Tamaño de mercado — pasada NN addendum: ...` y
   `## Oportunidades por región — pasada NN (fecha): ...` con **cuatro `###` regionales y
   SIN `### Global`**, seguido de `### 🔧 Higiene de esta pasada`. Ids **`NN-Gn`, `NN-Dn`,
   `NN-Pn`** — **no existen `NN-Fn` ni `NN-Rn`** (son de `media`).
   🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` / `make accuse` aquí sería un
   **control fabricado** (deuda importada de `media` vía el `last_status` de `retail`).

2. **🥇 LA SERIE DE RUIDO: LA CABEZA REAL ES `#268` Y EL CAMPO DE `rotation.json` DICE `23`.**
   La 167 consumió **`#261`–`#268`** (verificado: `#264`…`#268` presentes, y
   `compose/patterns.md:22029` lleva `#268`). El campo `noise_series_by_industry.travel` de
   `gmilano/globant-kb` lee **`23`** ⇒ **245 ids POR DEBAJO de lo ya emitido**. Leerlo solo habría
   re-emitido 245 ids en uso: **quinta industria que cae en la misma trampa** tras `gaming` (322
   debajo), `enterprise` (30 encima), `media` (568 debajo) y `retail` (281 debajo).
   ⇒ **Esta pasada publica `#271`–`#278`**, uno por fichero de contenido.
   **Controles corridos antes de sellar:** colisión `#271`…`#278` → **0 apariciones cada uno**;
   positivos `#268` → 3, `#253` → 14, `#132` → 9, `#120` → 7; negativo **nuevo** `#58317` → **0**
   (el negativo de la 167, `#77412`, ya está escrito en los ficheros: **un negativo publicado deja
   de ser negativo**, y es la tercera vez que esta KB lo anota).
   🔧 **Se saltan `#269`–`#270` a propósito:** `#270` aparece **una vez** y es un **número de
   *issue* de GitHub** (`agents/top.md:3961`), no un id de ruido. **No es colisión literal**, pero
   el bloque elegido no contiene **ningún** token `#NNN` de ninguna clase, para que el barrido
   barato siga siendo inequívoco en la 169. `#632`–`#646` sigue siendo la excursión repudiada.

3. **Conjuntos de entrada ya en disco, leídos antes de sellar:** los **4 `NO_RESUELVE`** de
   `compose/code/p167-sinfila/sonda185.tsv` (`aiconec/garp-hotel`, `beans69584/around-nippon`,
   `blip456/openskimap-planner`, `gribadan/renttools`); los **27 pares** de
   `p164-renombre/pares27.tsv`; las **12 coincidencias** de `p167-sinfila/coinc_renombre167.txt`;
   y las **primeras 50 filas** de `repos/foundations.md` (extraídas por orden de aparición del
   primer `github.com/owner/repo`, de `graphhopper/graphhopper` a
   `UnionInternationalCheminsdeFer/OSDM`).

4. **Límites del entorno, heredados y NO re-medidos antes de sellar:** `curl -sI` → **403**
   (usar `-o /dev/null -w '%{http_code}'`); `gh api repos/{slug}` → **403**;
   `gh api search/repositories` → funciona; `raw.githubusercontent.com` → 200.
   🔴 **Y el código HTTP de `github.com/{slug}` es 403 CONSTANTE (`167-D4`): no separa nada.**
   Por eso la cota 2 prohíbe explícitamente ese canal.

## Cotas selladas

### `168-P1` — 🥇🥇🥇 La cabecera del README como SEGUNDO canal del piso de salud (nominación 1, `167-D2`)
Literal de la nominación 1. `findtrip` pasa el piso de salud (`497★`, push 2026-02-23,
`archived:false`) y su autor lo declara muerto en la línea 1 (`作者声明：此项目不在维护`).
**ACIERTO si**: barriendo los **primeros 400 B del README** de las **primeras 50 filas** de
`repos/foundations.md`, **≥ 2** llevan un aviso de abandono **en prosa** con `pushed_at` fresco.
**REFUTADA si**: ≤ 1.
Vocabulario mínimo, **multilingüe desde el principio**: `不在维护`, `no longer maintained`,
`unmaintained`, `deprecated`, `archived`, `sin mantenimiento`, `não é mais mantido`, `EOL`,
`not maintained`, `no longer actively`, `abandoned`.

### `168-P2` — Un SEGUNDO canal para los 4 `NO_RESUELVE` (nominación 2, `167-D4`)
Para escribir «no existe» hacen falta dos canales y hoy sólo hay uno (`ls-remote`).
**ACIERTO si**: **los 4** reciben veredicto (`EXISTE` / `NO_EXISTE`) por un canal que **NO** sea
`ls-remote` **ni** el código HTTP de `github.com` — es decir `raw` sobre ≥ 2 ramas **y**
`search/repositories` por nombre con el owner suelto.
**REFUTADA si**: ≤ 3 quedan clasificados, o el único canal que decide vuelve a ser `ls-remote`.

### `168-P3` — Pre-traducir con el mapa de renombres ANTES de barrer (nominación 3, `167-P2`)
12 de 27 pares están entre los «sin fila» y **un 422 tumba un lote de 10**.
**ACIERTO si**: consultando `search/repositories` por el **DESTINO** en vez del nombre viejo,
**≥ 10 de las 12** ausencias de `coinc_renombre167.txt` **desaparecen** (devuelven fila bien
formada con `stargazers_count` y `pushed_at`).
**REFUTADA si**: ≤ 9.

### `168-P4` — Elegir los términos del barrido regional por LIMPIEZA MEDIDA (nominación 4, tend. 15)
`turismo` → 70,4 % Gran Turismo; `voyage` → 76,7 % Voyager. La 167 midió la contaminación y
**no midió el reemplazo**.
**ACIERTO si**: para **es, pt y fr** se encuentran **≥ 2 términos por idioma (6 en total)** con
**< 20 % de contaminación** medida sobre los resultados devueltos, **y se re-barre con ellos**.
**REFUTADA si**: algún idioma se queda con ≤ 1 término limpio.
Candidatos declarados: `hotelaria`, `reserva de hotel`, `pasajes`, `itinerário`,
`réservation hôtel`, `compagnie aérienne`, `agencia de viajes`, `bilhete de avião`.

### `168-P5` — El guardia de TRES ESTADOS de `search/repositories` (nominación 6, `167-G1`)
**422** (no indexado / renombrado, **y tumba el lote**) ≠ **`total_count: 0` bien formado** ≠ **fila**.
**ACIERTO si**: el instrumento aborta/etiqueta ante una respuesta que no sea uno de los tres **y**
se exhibe **un control positivo REAL de cada uno de los tres estados** en la misma tabla.
**REFUTADA si**: falta el control de cualquiera de los tres, o un `total_count:0` bien formado
vuelve a guardarse como `null` (`89-D8` de `retail`, a un paso de repetirse en la 167).

### `168-P6` — Canal de descubrimiento, con la regla de la nominación 5 aplicada
`167-P5` se cumplió con un repo **sin licencia** y `167-P6` quedó **REFUTADA a 1**.
**ACIERTO si**: las consultas (globales + regionales, incluidos los términos limpios de `168-P4`)
dan **≥ 2 repositorios** que cumplan **las cuatro cosas en la misma frase**: (a) **del dominio de
travel**, (b) **ausentes del censo** de esta KB, (c) **concesión LEÍDA DEL FICHERO** (no del badge
ni del campo `license` de la API), (d) **piso de salud** (≥ 50★ y push ≤ 12 meses) **más la
cabecera del README limpia** (`168-P1`).
**REFUTADA si**: ≤ 1.
🔴 **Padding con licencia verificada sigue siendo padding: un repo fuera de plano no cuenta.**
🔴 **Y `MIT` ≠ `MIT-0` (`167-D1`): lo que distingue a MIT-0 es una AUSENCIA, así que el lector
debe comprobar la cláusula de atribución, no sólo la presencia de *«permission is hereby granted»*.**

---
*Sellado antes de la primera consulta. Marcador en `compose/predictions_pasada168_scored.md`.*
