# Sobre sellado — pasada 141 (`travel`) — 2026-12-30

**Sellado ANTES de la primera consulta de búsqueda y antes de correr un solo instrumento de esta
pasada.** Se commitea en **su propio commit**. **El sobre no se anota**: se comprobará con
`git diff <commit-del-sello> -- compose/predictions_pasada141.md` = vacío.

## Convenciones MEDIDAS EN CÓDIGO para `travel`, no copiadas de `retail`

El `last_status` de la rotación trae las convenciones de `retail` y avisa, con razón, de que
`travel` tiene las suyas. Medidas hoy, antes de escribir nada:

| convención | valor medido | cómo se midió |
|---|---|---|
| idioma | **español** | `head` de los 8 ficheros de contenido |
| unidad | **`pasada NN`**, cerrada en la **140** | `git log --oneline` (255 commits) |
| instrumentos | **`compose/code/pNN-slug/`** | `ls compose/code/` → `p139-recorte`, `p140-formas` |
| sobre / marcador | **`compose/predictions_pasadaNN.md`** y `…_scored.md` | `ls compose/predictions_*` |
| `trending.md` | **PREPEND**: `agents` en la **línea 17**, `repos` en la **16** | `grep -n '^## '` |
| los otros 6 | **APPEND al final** | `tail` de cada uno |
| patrones | **`## Patrón NNN`, SECUENCIA GLOBAL** (no por pasada) — último **294** | `grep -ohE 'Patrón [0-9]+'` |
| ids | **`NN-Pn`** (cotas), **`NN-Dn`** (defectos), **`NN-Mn`** (reparaciones) | `grep -ohE '14[0-9]-[A-Z][0-9]+'` |
| `Makefile` | **NO EXISTE** — `make gate`/`make accuse` son de `media` y aquí serían un control fabricado | `ls Makefile` |
| `intel/market.md` | **cuatro `###` regionales, ningún `### Global`** | `tail` del fichero |

🔴 **SERIE DE RUIDO: esta pasada publica `#81`**, desde `max(campo de flota 23, máximo local LEÍDO
EN LOS FICHEROS 80) + 1`. **NO desde `noise_series_next` (515)**, que es el contador que dejó
`retail`: `noise_series_semantics` prohíbe leerlo como global y la 140 ya midió que la regla literal
de `retail` daría `#516` e importaría a `travel` la serie de otra industria.

---

## Censo PREVIO, corrido antes de sellar (`139-D3`: un bar sobre una población que nadie contó mide
la población)

- Las **3 tablas entregables** (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`)
  contienen **3.173 celdas con slug** sobre **1.788 slugs distintos**; **577 slugs aparecen en más
  de una celda** (distribución: 1.211 con 1 celda, 348 con 2, 94 con 3, … y `Qloapps/QloApps` con 38).
- `compose/code/p139-recorte/ramas_1742.tsv` trae **1.742 repos con su rama por defecto resuelta**:
  **1.137 `main`, 513 `master`, 12 `NOEXISTE`** y **80 vivos cuya rama por defecto no es ni `main`
  ni `master`** (`develop` 35, `dev` 12, `19.0`, `20.0`, `trunk`, `next`, `dev-2.x`, `version-16`,
  `v5-dev`…). **Los 80 de 80 aparecen en los 3 ficheros entregables.**
- Corpus de **recorte** de `travel`: el barrido de la 139 fueron **5 grafías × 1.742 = 8.650 sondas
  → 3 cuerpos en `200`**, más un barrido W de 2 grafías → 7 más. **Total: 10 cuerpos sobre 8
  repositorios.** Las 7 grafías ya barridas son `COMMERCIAL-LICENSE.md`, `ENTERPRISE-LICENSE.md`,
  `LICENSE-ENTERPRISE.md`, `LICENSE.enterprise`, `ee/LICENSE`, `COMMERCIAL.md`, `LICENSING.md`.

## Controles de entorno, impresos ANTES de sellar

| control | resultado |
|---|---|
| `curl -sI` sobre una URL **404** | `HTTP/1.1 200 Connection Established` — **el comando que manda el prompt de ingesta sigue roto, TERCERA pasada que lo mide** |
| `curl -s -o /dev/null -w '%{http_code}'` sobre **la misma** URL | **`404`** |
| el mismo comando sobre `odoo/odoo@master/LICENSE` | **`200`** (control positivo) |
| `git ls-remote --symref … HEAD` | **funciona** — `odoo/odoo` → `refs/heads/20.0` |
| `git ls-remote` sobre repo inexistente, **sin pipe** | **`rc=128`** |
| el mismo comando **con `\| head`** | **`rc=0`** 🔴 — una tubería descarta el código de salida de `git` |
| `gh api search/repositories` | **funciona** (`pushed_at`, `stargazers_count`, `license.spdx_id`) |
| `gh api repos/{slug}` | **HTTP 403** — la sesión está atada a sus repositorios configurados |

🔴 **Sobre el `rc=0` de la tubería se declara AQUÍ lo que ya se comprobó, para no acusar a esta KB
de un defecto que no tiene:** los 4 scripts de `travel` que prueban existencia usan
**`git ls-remote --exit-code … >/dev/null 2>&1`** sin tubería (`p81-parte-usuaria/audit.sh:132,139`,
`p82-intermediario/audit.sh:163,171`) y los 3 que usan `| head -1` leen la **salida** del `--symref`,
no el código. **La trampa existe en el entorno y NO está pisada en este repositorio.** Se sella como
regla de higiene, no como hallazgo.

---

## `141-P1` — nominación 3: las celdas que se «corrigieron» por apéndice (`Patrón 294`)

La nominación pide contar los slugs que aparecen **en más de una fila con veredictos distintos**.
La 140 arregló **4** celdas y nadie contó cuántas más hay. **Población contada arriba: 577 slugs en
más de una celda entregable.**

**Regla del veredicto, escrita aquí y no tocada después:** el veredicto de una celda es el
**conjunto** de familias que casa la regex `FAM` de `compose/code/p140-formas/censo_celdas.py`,
copiada **literal** al instrumento de esta pasada. Dos celdas del mismo slug **SE CONTRADICEN** si y
sólo si **ambos conjuntos son no vacíos y su intersección es vacía**.

**Predicción numérica: 45 de los 577 tienen al menos un par de celdas que se contradicen.**

- **Bar: `[25, 75]` ⇒ ACIERTO. `≤ 10` ⇒ REFUTADA. `≥ 120` ⇒ REFUTADA** (y un `≥ 120` querría decir
  que la regla mide otra cosa, no que la KB esté 120 veces rota).
- 🔴 **OBLIGACIÓN que decide si la medición vale algo: separar la CONTRADICCIÓN del DOBLE LICENCIAMIENTO
  LEGÍTIMO.** `Qloapps/QloApps` publica *«OSL-3.0 el core + AFL-3.0 los módulos»* en 38 celdas: eso es
  una licencia asimétrica correcta, **no** una contradicción. La pasada debe publicar, de los que
  salgan, cuántos son asimetría legítima y cuántos son veredictos incompatibles, **y si la mayoría
  resulta ser asimetría, decir con esas palabras que la medición midió doble licenciamiento y no
  contradicción**, en vez de apuntarse el número.
- **TRAMPA DECLARADA: contar la asimetría OSL/AFL de QloApps como contradicción = FALLO de la pasada**,
  aunque el número caiga dentro del bar.
- Entregable obligado: **fichero + línea + los dos veredictos** de los 5 más citados que salgan.
- **CERO RED.**

## `141-P2` — nominación 2: el clasificador de forma con las cuatro causas del `Patrón 291` arregladas

`140-P2` cayó **REFUTADA en 3 de 8**, con cinco discrepancias y **cuatro causas, ninguna la
taxonomía**: (H1) el énfasis `**` de markdown parte la frase, (H2) el plural no casa el singular,
(H3) el reparto de licencia está en una **tabla** y no en una frase, (H4) un **adjetivo** se mete
entre el número y su unidad. La 140 llegó a **6 de 8** con H1+H2+H3 y lo publicó **SIN PUNTUAR**.

🔴 **El 6 de la 140 NO es la línea base de este bar.** Es un resultado sin puntuar y usarlo como
punto de partida sería puntuar dos veces lo mismo (`obligación 145`).

**Predicción numérica: con las CUATRO causas arregladas y el canal de TABLA como canal propio, el
clasificador coincide con la asignación a mano de la 139 en 7 de los 8 repositorios.**

- **Bar: `[6, 8]` ⇒ ACIERTO. `≤ 4` ⇒ REFUTADA.**
- **Controles obligatorios, impresos ANTES de abrir el primer cuerpo:** los **10 fixtures** de
  `formas140.py` deben seguir pasando **sin tocarlos** (`10/10`), **más 3 NEGATIVOS NUEVOS**: una
  **tabla que es prosa sobre licencias** no debe disparar H3; el **articulado íntegro de la MIT** no
  debe disparar H1 (`140-D1`/`137-D2` reencarnados); y un adjetivo intermedio en una frase que **no**
  reparte licencia no debe disparar H4.
- 🔴 Si un control negativo dispara, **se arregla la regla antes de leer un solo cuerpo** y se dice.
- **CERO RED.**

## `141-P3` — nominación 1: el canal de NEGACIÓN donde sí puede encontrar algo

La nominación pide correr `v10` sobre *«los ficheros de recorte de TODA la flota, no sólo los 10 de
`travel`»*, porque `140-D2` midió radio **0** sobre los 389 cuerpos de esta KB **por ser casi todos
grants**.

🔴 **LÍMITE DEL ENTORNO, DECLARADO EN VEZ DE OMITIDO:** esta sesión sólo tiene atados
`gmilano/globant-kb` y `gmilano/travel-kb`; **`gh api repos/{slug}` devuelve 403** y las KBs de las
otras once industrias **no son legibles desde aquí sin atar otro repositorio**. *«Toda la flota»* no
se puede leer esta pasada. **La nominación se ADAPTA y la adaptación se dice: en vez de más
industrias, más GRAFÍAS sobre la población propia de `travel`** — que es la lección cara de `89-D9`
(*«este corpus barrió 12, 15, 26, 41 y 45 grafías en pasadas anteriores y luego se conformó con
cuatro»*). **La nominación 1 queda ABIERTA para la 142 en su forma original.**

**Barrido sellado: 5 grafías NUEVAS** —ninguna de las 7 ya barridas— sobre los **1.742 repos de
`ramas_1742.tsv`, cada uno en la rama que ese fichero le resolvió** (no en `main` por defecto):
`LICENSE-COMMERCIAL.md`, `COMMERCIAL-LICENSE` (sin extensión), `ENTERPRISE.md`, `EULA.md`,
`LICENSE.commercial`.

**Predicción numérica: el barrido devuelve 2 cuerpos nuevos en `200`** (grafía × repo que no esté
ya entre los 10 del corpus de recorte).

- **Bar: `[1, 6]` ⇒ ACIERTO. `0` ⇒ REFUTADA** (y una refutación en 0 es un resultado útil: diría que
  el canal de la grafía está saturado en `travel`). **`≥ 12` ⇒ REFUTADA.**
- **OBLIGACIÓN:** cada `200` pasa por `lector_concesion_v10` con **sus 9 controles impresos antes**, y
  se publica para cada uno la columna **«¿de quién es esa familia?»** (`Patrón 290`), no sólo la
  familia.
- 🔴 **TRAMPA DECLARADA: un `200` cuyo cuerpo sea un grant corriente y no un recorte NO cuenta como
  cuerpo de recorte**, y hay que decirlo en vez de sumarlo. `EULA.md` es la grafía con más riesgo de
  esto.
- El código real se lee con `curl -s -o /dev/null -w '%{http_code}'`, **nunca con `curl -sI`**.

## `141-P4` — el canal regional, duodécima medición consecutiva

Las ocho consultas obligadas del prompt (4 globales + 4 regionales × North America / EMEA / APAC /
LATAM) se corren **enteras**, con el año **calculado**, no fijado.

**Predicción: las consultas REGIONALES devuelven 0 repositorios verificados nuevos** (que no estén
ya en una fila de esta KB), medido con `grep -F` contra los 8 ficheros.

- **Bar: `0` ⇒ ACIERTO (duodécima saturación). `≥ 1` ⇒ REFUTADA.**
- **Controles obligatorios, impresos ANTES del veredicto:** 2 positivos (un slug que SÍ está en la KB
  debe dar «ya presente») y 2 negativos **NUEVOS** (un slug inventado debe dar «no presente»).

## `141-P5` — el canal global TAMBIÉN está saturado

`140-P7` predijo `≥ 1` y salió **REFUTADA en 0**: los 11 slugs que devolvieron las globales eran 9 ya
en fila, 1 inexistente y 2 alias. **Esta pasada sella la predicción que la evidencia sostiene, no la
que quedaría bien.**

**Predicción: las consultas GLOBALES devuelven 0 repositorios verificados nuevos y de travel.**

- **Bar: `0` ⇒ ACIERTO (segunda saturación consecutiva del canal global). `≥ 1` ⇒ REFUTADA.**
- 🔴 **Un repositorio verificado que NO sea de travel cuenta para el bar y NO entra en ninguna tabla
  entregable, y se dirá cuál es** (`89-P5` de `retail`, `140-P7`). **Padding con licencia verificada
  sigue siendo padding.**
- La existencia se resuelve con `git ls-remote --symref` **sin tubería**, y la licencia **leyendo el
  cuerpo del fichero de concesión en esa rama** — nunca el campo `license` de la API (equivocado
  **4 veces en esta flota, las 4 hacia lo permisivo**) ni una insignia del README (`Patrón 279`).

## `141-P6` — la rama de la que se leyó la licencia no está escrita en la celda

**Población contada arriba: 80 repositorios vivos cuya rama por defecto no es ni `main` ni `master`,
y los 80 aparecen en los 3 ficheros entregables.** `137` midió que *«la licencia que el estudio
usaría se leyó de `main` o de `master`, que no es donde el proyecto vive»*; `odoo/odoo` —27 celdas en
esta KB— tiene hoy rama por defecto **`20.0`**.

**Predicción numérica: de esos 80, 71 no tienen NI UNA celda entregable que nombre una rama**, es
decir, su veredicto de licencia se publica sin decir de qué ref salió.

- **Bar: `[60, 78]` ⇒ ACIERTO. `≤ 45` ⇒ REFUTADA. `= 80` ⇒ REFUTADA** (un 80 redondo significaría que
  el instrumento no casó ni una mención de rama, no que falten las 80).
- **Regla de «nombra una rama», escrita antes de correr:** la celda contiene, en su propio texto,
  alguno de `@<rama>`, `` `<rama>` `` con `rama` ∈ {la rama por defecto del repo, `main`, `master`,
  `develop`}, o la palabra `rama`/`branch` seguida de un identificador. **Se publicará el recuento de
  cada forma por separado.**
- **CERO RED.**

---

## Reglas de higiene que esta pasada se impone y contra las que se puede medir

1. **`curl -sI` NO se usa.** Re-medido hoy antes de sellar (tabla de controles): devuelve
   `200 Connection Established` para una URL 404. **Tercera pasada consecutiva que lo mide y es el
   mismo prompt para las doce industrias.**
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
