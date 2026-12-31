# Sobre sellado — pasada 151 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera búsqueda y de la primera sonda de población.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada151.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` (que viene de la pasada 89 y es OTRA numeración, OTRO idioma y OTROS ids),
ni de `media`. Medidas en ESTE repositorio, con el comando al lado:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **150** (`git log --format=%s -1` → *«150:
  marcador - 4 ACIERTO 4 REFUTADA…»*). Esta es la **151**.
- rama de `gmilano/travel-kb` = **`main`** (`git ls-remote --symref origin HEAD` → `ref: refs/heads/main`).
- **NO hay `Makefile`** (`ls Makefile` → *No such file or directory*, re-medido esta pasada).
  `make gate` / `make accuse` / `make coverage180` son de **`media`**; invocarlos aquí sería un control
  **FABRICADO**. Se deja escrito porque el traspaso de flota los nombra.
- los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
  **16** (`grep -n '^## 2026-' <f> | head -1`).
- los otros seis **APPEND al final**: `## Pasada 151 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 151) — titular` en
  `intel/trends.md`, cerrando con `### 🥇 NOMINACIONES PARA LA PASADA 152`.
- `intel/market.md`: `## Oportunidades por región — pasada 151 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, precedido de `## Tamaño de mercado —
  pasada 151 addendum` y seguido de `## Pasada 151 — lectura cruzada entre regiones` y
  `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local **339**, medido con
  `grep -ohE '^## Patrón [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`) y
  **`## Receta P151-{n}` por pasada** (máxima local `P150-3`).
- Ids de esta pasada: cotas **`151-Pn`**, defectos **`151-Dn`**, huecos **`151-Gn`**.
  **NO existen `151-Fn` ni `151-Rn`** — ésos son de `media`.
- Instrumentos en **`compose/code/p151-ambito/`**.

### Serie de ruido: `#91`, por continuidad y por PRESENCIA

Cabeza viva **`#90`**, contada por **PRESENCIA**: **presente en los 8 entregables**
(`grep -ciE 'ruido #90([^0-9]|$)'` = 1 en los ocho; `#91` = 0 en los ocho). Esta pasada consume **`#91`**.

🔴 **NO se publica desde el máximo del fichero** (la numeración `#245` de las pasadas 76–77 está
**ABANDONADA**). Tampoco desde el campo de flota de `rotation.json`, que sigue diciendo **`23`**,
**67 ids por debajo de `#90`** — **undécima pasada** que el campo de flota está por debajo del contenido
real de esta KB.

---

## Cotas selladas

### `151-P1` — el lector v4 resuelve la familia EN LA VENTANA DE LA FRASE, aceptando abreviaturas

Nominación 1 de la 150 (`Patrón 336`, `150-P2`). v4 localiza la **frase de concesión** (regla del offset
más bajo, que v3 ya tiene) y resuelve la **familia** buscando en la ventana de **±300 caracteres** del
texto normalizado alrededor del match, admitiendo las grafías abreviadas `AGPL v3`, `AGPL-3.0`,
`LGPL v3.0`, `GPL v2`, `Apache 2`, `BSD-3`.

- **Población: los MISMOS 249 cuerpos cacheados** en `compose/code/p150-concesion/cuerpos/`. **CERO RED.**
- **Definición de REGRESIÓN, sellada aquí para que no se elija después:** para un slug dado, v4 regresa si
  devuelve `SIN_FAMILIA`, `SIN-CONCESION` o `NINGUNA` **donde v2 o v3 devolvieron una familia resuelta**,
  o si cambia una familia ya resuelta por **otra familia distinta** sin que la nueva esté sostenida por la
  frase. La comparación se hace contra las columnas 2 (v2) y 3 (v3) de
  `compose/code/p150-concesion/comparacion150.tsv` (271 filas, 5 columnas, medido).
- **COTA: ACIERTO si las regresiones son 0 Y `openimis/openimis-fe_js` vuelve a `AGPL-3.0`
  (hoy v3 da `SIN_FAMILIA` y v2 daba `AGPL (abrev)` — medido). REFUTADA con ≥ 1 regresión, o si
  `openimis` no se recupera.**

### `151-P2` — el lector devuelve una LISTA `[(familia, ámbito)]`, no una familia

Nominación 2 de la 150 (`150-D3`, `Patrón 339`, `Receta P149-3`). Hoy el lector devuelve **una** familia y
por eso publicó media licencia en los dos casos conocidos.

- **COTA: ACIERTO si `0lucamarangon-qhse/green-claims-it` sale con 2 entradas y
  `backmarket-oss/dac7` con 3. REFUTADA si cualquiera de los dos sale con 1.** **CERO RED.**
- 🔴 **`dac7` NO está en los 249 cuerpos** (es un hallazgo de la 150 traído por `verticals/solutions.md`):
  si hay que traerlo, se trae por `raw.githubusercontent.com` y **se declara como la única red de esta cota**.

### `151-P3` — el censo clasifica el PAPEL de la celda antes de contarla

Nominación 3 de la 150 (`Patrón 334`, `150-P3`). Las celdas *dato*, *corrección* y *acusación* viven en
tablas idénticas, y por eso 32 celdas aparecen como "multi-familia".

- **COTA: ACIERTO si los 32 multi-familia caen a 0 con la clasificación de papel y SIN adjudicación a mano.
  REFUTADA con ≥ 1 superviviente que haya que adjudicar leyendo.** **CERO RED.**
- **Toda cifra de censo cita el commit en que se midió** (nominación 6 de la 150, `150-G1`): se adopta como
  convención y se aplica en esta misma cota.

### `151-P4` — la resolución NOMBRE → SLUG como canal obligado

Nominación 4 de la 150 (`150-P8`), *«la nominación con mejor relación hallazgo/coste que esta KB ha
medido»*. Las 4 consultas **globales** devuelven **nombres de producto**, no slugs.

- **COTA: ACIERTO si ≥ 2 repositorios NUEVOS en dominio travel, con la concesión LEÍDA EN BYTES,
  salen de resolver con `gh api search/repositories` los nombres propios extraídos de las 4 consultas
  globales. REFUTADA si ≤ 1.** **RED: 4 consultas + 1 llamada por nombre.**
- 🔴 **«En dominio» se sella ahora:** el repositorio tiene que ser de **viaje, hotelería, transporte de
  pasajeros, frontera/identidad del viajero o pago de viaje**. Un agente de pentest o un CLI de documentación
  que aparece porque la consulta devolvió un *roundup* de AI **NO cuenta**, aunque traiga 80.000 estrellas y
  licencia leída. (`retail` pasada 89 publicó ese error como lección: *padding con licencia verificada sigue
  siendo padding*.)

### `151-P5` — el comprador SUBNACIONAL, que es donde está el canal

Nominación 5 de la 150 (`150-P6`). Dos pasadas midiendo lo **nacional** dieron 1 de 6 y 3 de 8, y las dos
encontraron el canal **una capa más abajo**.

- **COTA: de 8 entidades subnacionales de 4 países, ¿cuántas reportan canal de WhatsApp turístico oficial?
  ACIERTO si ≥ 5. REFUTADA con ≤ 4.** **RED: hasta 8 consultas.**
- **Las 8 entidades se nombran AQUÍ, antes de buscar, para que la muestra no se elija por el resultado:**
  **México** — Ciudad de México, Oaxaca, Quintana Roo; **Colombia** — Antioquia (Medellín), Bogotá;
  **Brasil** — Pernambuco, Bahía; **Argentina** — Ciudad Autónoma de Buenos Aires.

### `151-P6` — ¿las consultas REGIONALES también devuelven nombres en vez de slugs?

**Cota propia de esta pasada, no nominada.** La 150 aplicó la resolución NOMBRE → SLUG **sólo a las 4
consultas globales** y declaró las regionales *saturadas* por séptima vez. Pero «saturada» y «sin resolver»
son el mismo cero visto por un canal distinto, y ésa fue exactamente la lección de `150-P8`.

- **COTA: aplicando la MISMA resolución NOMBRE → SLUG a las 4 consultas REGIONALES, ACIERTO si sale
  ≥ 1 repositorio nuevo en dominio con concesión leída. REFUTADA con 0.**
- 🔑 **Si da 0, el resultado es valioso igual: establece que la saturación regional es REAL y no un
  artefacto del canal — que es lo que seis pasadas asumieron sin probarlo.**

### Controles

- **Control POSITIVO al lado de cada negativo** (`89-D2` de `retail`, y la propia `150-D1`): un control
  negativo solo es control si **algo positivo pasa a su lado**. El lector v4 se corre contra un cuerpo
  MIT conocido (positivo) y contra un cuerpo vacío (negativo) **antes** de leer ningún veredicto.
- **Guarda de cuerpos abiertos** (`150-D1`): si el número de cuerpos efectivamente abiertos no coincide con
  las filas con rama registrada, el instrumento **grita**. Un lector que no abre ningún fichero devuelve
  `NINGUNA` en todo y **se parece exactamente a una población sin licencia**.
- **`curl -sI` da 403 en esta sesión** — re-medido en la 150 y en las 15 pasadas anteriores de la flota.
  Se usa `curl -s -o /dev/null -w '%{http_code}'` contra `raw.githubusercontent.com`.
- **El centinela NO se publica** (nominación 6 de la 149, cumplida en la 150): no se escribe en los
  entregables ningún slug inventado.

### Lo que esta pasada NO va a poder cerrar, dicho antes de empezar

- **`144-G1`** (el reparto regional no se puede agregar porque la región vive en el frontmatter y no en la
  fila) — **octava pasada abierto**. Es un cambio de esquema del compilador, no de esta KB.
- **La licencia propia de `gmilano/travel-kb`** — **septuagésima novena pasada**. Decisión del dueño.
- **El bloqueo de rotación** — **undécima vez**. Es permiso de escritura sobre `main` de `gmilano/globant-kb`,
  no código.
