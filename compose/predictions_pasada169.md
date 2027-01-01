# Sobre sellado — pasada 169 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** **sólo el `git clone`
de este repositorio**. **Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`,
cero `git ls-remote`, cero `curl`, cero `gh api`.** Todo lo que sigue se midió **en local**, sobre
ese clon: los ocho ficheros de contenido, el sobre y el marcador de la 168, y los instrumentos
`compose/code/p164-…/p168-…`.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, no se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS en código esta pasada y no heredadas de `retail`:**
   idioma **español**; unidad **`pasada NN`**, cerrada en **168** ⇒ ésta es la **169**. Los dos
   `trending.md` **ANTEPONEN** `## YYYY-MM-DD — pasada NN: ...` (línea **17** en `agents`, **16** en
   `repos`, medidas de nuevo). Los otros seis **APILAN AL FINAL**: `agents/top.md`,
   `repos/foundations.md` y `verticals/solutions.md` como `## Añadido YYYY-MM-DD (pasada NN) — ...`;
   `compose/patterns.md` como `## Receta P169-n` (**numeración por pasada, no global**);
   `intel/trends.md` como `## Añadido ... (pasada NN)` y cierra con
   `## Nominaciones para la pasada NN+1`; `intel/market.md` con
   `## Tamaño de mercado — pasada NN addendum: ...` y `## Oportunidades por región — pasada NN
   (fecha): ...` con **cuatro `###` regionales y SIN `### Global`**, seguido de
   `### 🔧 Higiene de esta pasada`. Ids **`NN-Gn`, `NN-Dn`, `NN-Pn`** — **no existen `NN-Fn` ni
   `NN-Rn`** (son de `media`).
   🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` / `make accuse` aquí sería un
   **control fabricado**.

2. **🥇 LA SERIE DE RUIDO: LA CABEZA REAL ES `#278` Y EL CAMPO DE `rotation.json` DICE `23`.**
   Medido con el marcador literal (`serie de ruido #NNN`), no con un barrido de `#NNN` a secas
   —que devuelve números de *issue*, bytes y estrellas—: la 168 consumió **`#271`–`#278`**.
   El campo `noise_series_by_industry.travel` lee **`23`** ⇒ **255 ids POR DEBAJO**: **sexta caída
   en la misma trampa** tras `gaming`, `enterprise`, `media`, `retail` y la propia 168.
   ⇒ **Esta pasada publica `#279`–`#286`**, uno por fichero de contenido.
   **Controles corridos antes de sellar:** colisión `#279`…`#286` → **0 apariciones cada uno**;
   positivos `#278` → 1, `#271` → 1, `#268` → 1, `#253` → 3; negativo **nuevo** `#49021` → **0**
   (el de la 168, `#58317`, ya está escrito: **un negativo publicado deja de ser negativo**, 4.ª vez
   que esta KB lo anota). `#632`–`#646` sigue siendo la excursión repudiada y por eso el máximo
   bruto del barrido (`#638`) **no** es la cabeza de la serie.

3. **Conjuntos de entrada ya en disco, leídos antes de sellar:** las **primeras 50 filas** de
   `repos/foundations.md` por orden de aparición del primer `github.com/owner/repo`
   (`compose/code/p169-cabecera/filas50.txt`, de `graphhopper/graphhopper` a
   `UnionInternationalCheminsdeFer/OSDM`); el recuento de filas que citan una familia **inducible
   por apéndice** en ese fichero (**AGPL 43 · GPL 117 · LGPL 40 · MPL 14 · EPL 2 · EUPL 29 ·
   OSL 5 · AFL 0**); y las líneas **62** y **64–73** de `repos/foundations.md` (el par de pasaportes
   de `168-G4`).

4. **Límites del entorno, heredados y NO re-medidos antes de sellar:** `curl -sI` → **403**
   (usar `-o /dev/null -w '%{http_code}'`); `gh api repos/{slug}` → **403**;
   `gh api search/repositories` → funciona; `raw.githubusercontent.com` → 200;
   **cualquier host ajeno a GitHub → 403 por política de red** (`168-G2`, 17 de 17, **CERRADO: no
   se re-mide ni se re-nomina**). El código HTTP de `github.com/{slug}` es **403 constante** y no
   separa nada (`167-D4`).

## Cotas selladas

### `169-P1` — 🥇🥇🥇 Reordenar el lector: LA CABECERA ANTES QUE LA SUBCADENA (nominación 1, `168-D1`)
La 168 publicó **AGPL** donde `LICENCE.txt` dice **EUROPEAN UNION PUBLIC LICENCE v1.2**: el
apéndice de compatibilidad de la EUPL **enumera** GPL/AGPL/LGPL/MPL/EPL y el lector casaba por
subcadena. `pybada` ya prueba que la clase existe, así que **esta cota mide ALCANCE, no existencia.**
**ACIERTO si**: releyendo la concesión de las **50 filas** de `filas50.txt` con **resolución por
familia NOMBRADA EN LA CABECERA** (primeros ~400 B del fichero de licencia) **≥ 1** fila devuelve
una familia **distinta de la publicada** en `repos/foundations.md`.
**REFUTADA si**: **0** filas cambian.
Se reporta además, sin puntuar, cuántas de esas 50 citan una familia inducible por apéndice.

### `169-P2` — El TERCER canal del piso de salud: el SUJETO (nominación 2, `168-D3`)
La 168 midió **1 verdadero / 1 falso = 50 % de precisión**, que no es desplegable.
**ACIERTO si**: re-barriendo **las mismas 50 filas** con la regla de sujeto de la `Receta P168-4`
(lista de sujetos que NO son el proyecto: gestores de dependencias, versiones de lenguaje/SO, APIs
internas, ramas, y cualquier sujeto seguido de `see ... below`) la precisión sube a **≥ 80 %**
**sin perder el verdadero positivo** `ilyankou/passport-index-dataset`, que queda como **FIXTURE**.
**REFUTADA si**: la precisión queda < 80 %, **o** el fixture deja de dispararse.
🔴 **Prohibido ampliar el vocabulario antes de arreglar el sujeto** (más términos sobre un matcher
sin sujeto sólo multiplica los falsos positivos). Términos cortos con `\b` obligatorio (`168-D5`).

### `169-P3` — La nominación 3 contra el fichero: ¿están las DOS como FILAS? (`168-G4`)
`168-G4` afirma que `repos/foundations.md` lista el dataset **muerto** y su **sucesor** como filas
**adyacentes** («filas 21 y 22»). **Antes de arreglar un defecto hay que comprobar que existe.**
**ACIERTO si**: la tabla de cabecera contiene **UNA SOLA** de las dos —y la muerta aparece
**sólo en prosa y YA marcada** como archivada— ⇒ **la nominación 3 descansa en una mala lectura y
el arreglo que pedía habría escrito una marca redundante.**
**REFUTADA si**: ambas aparecen como **filas de tabla** adyacentes y sin marca.
Se reporta además, sin puntuar, **cuál de los dos slugs del sucesor existe**: la KB escribe
`imorte/passport-index-data` y el README del predecesor, citado por la 168, remite a
`imorte/passport-index-dataset` (**con `set`**). **No pueden ser los dos.**

### `169-P4` — El inglés también está envenenado, y cuánto (nominación 4, `168-D7`)
Esta KB dio el inglés por limpio porque la 167 sólo midió es/fr; `airline` devuelve una *tabline*
de Vim de **17.952★** y **un videojuego**.
**ACIERTO si**: midiendo con el método de la **`Receta P168-3`** (co-términos por **número de
repositorios**, homónimo **DECLARADO**, sin meter el término en el vocabulario de dominio ni
retirárselo a los resultados) los seis términos ingleses de UNA palabra del barrido global
—`airline`, `travel`, `booking`, `trip`, `transit`, `hospitality`— **≥ 2** dan contaminación
**≥ 20 %**.
**REFUTADA si**: ≤ 1 llega al 20 %.

### `169-P5` — Cerrar el par 12/12 de renombres (nominación 6, `168-G6`)
`manasshete/checkout-auditor` fue el único destino con `ESTADO_CERO_BIEN_FORMADO`.
**ACIERTO si**: recibe veredicto (`EXISTE` / `NO_EXISTE`) por **los dos canales de `168-P2`**
(`raw` sobre ≥ 2 ramas **y** `search/repositories` por nombre con el owner suelto), **sin** usar
`ls-remote` ni el código HTTP de `github.com`, y el par queda **12/12**.
**REFUTADA si**: sigue sin veredicto, o el único canal que decide es `ls-remote`.

### `169-P6` — Canal de descubrimiento con las cuatro condiciones en la misma frase
La 168 se cumplió **justo en la cota** (2) y **ambas altas salieron del canal GLOBAL**; el regional
quedó medido como **envenenado Y saturado**.
**ACIERTO si**: las consultas obligatorias (4 globales + 4 regionales) dan **≥ 2 repositorios** que
cumplan **las cuatro cosas**: (a) **del dominio de travel** —probado **leyendo la descripción**,
`168-D7`—, (b) **ausentes del censo**, (c) **concesión LEÍDA DEL FICHERO** (no del badge ni del
campo `license` de la API), (d) **piso de salud** (≥ 50★, push ≤ 12 meses, `archived:false`) **más
la cabecera del README limpia por los tres canales de `169-P2`**.
**REFUTADA si**: ≤ 1.
🔴 **Padding con licencia verificada sigue siendo padding: un repo fuera de plano no cuenta.**
🔴 **`MIT` ≠ `MIT-0` (`167-D1`)**: lo que distingue a MIT-0 es una **AUSENCIA** ⇒ comprobar la
cláusula de atribución, y **normalizar con `tr '\n' ' '` antes de buscar cualquier frase**
(`168-D4`: un `grep` ciego al salto de línea por poco publica `tara-bot` como MIT-0).

---
*Sellado antes de la primera consulta. Marcador en `compose/predictions_pasada169_scored.md`.*
