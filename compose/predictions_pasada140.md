# Predicciones selladas — pasada 140 (travel) — 2026-12-30

> **Sellado ANTES de la primera consulta web y ANTES de abrir uno solo de los 10 cuerpos de
> recorte.** Este fichero **NO se anota después**. El marcador va en
> `predictions_pasada140_scored.md`, en su propio commit.

## Convenciones, MEDIDAS EN CÓDIGO para `travel` esta pasada (no copiadas de `retail`)

`139-D1` dejó escrito que el sello de la 139 copió la convención de `retail` **después de que la
rotación avisara de no hacerlo**. Medido otra vez, en los ficheros, antes de escribir nada:

| Qué | Medido | Cómo |
|---|---|---|
| Idioma | **español** | prosa de los 8 ficheros |
| Unidad | **`pasada NN`**, la **139 cerrada** ⇒ esta es la **140** | `grep -oE 'pasada [0-9]+'` → máx. 139 |
| `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md` | **APPEND al final**, `## Pasada NNN (fecha) — titular` | último `## ` de cada uno = `Pasada 139` |
| `agents/trending.md` | **PREPEND en la línea 17** | primer `## ` = línea 17 |
| `repos/trending.md` | **PREPEND en la línea 16** | primer `## ` = línea 16 |
| `intel/trends.md` | **APPEND**, `## Añadido YYYY-MM-DD (pasada NN) — …` + `###` numerados + `### 🥇 NOMINACIONES PARA LA PASADA NN+1` al final | último `## ` = `Añadido … (pasada 139)` |
| `intel/market.md` | **APPEND**: `## Market size — pasada NN addendum: …`, `## Opportunities by region — pasada NN (fecha): …` con **CUATRO** `###` (North America, EMEA, APAC, LATAM) y **ningún `### Global`**, `## Pasada NN (fecha) — lectura cruzada de regiones`, `### 🔧 Higiene de esta pasada` | líneas 29446/29467/29572/29598 |
| `compose/patterns.md` | **APPEND**, secuencia **GLOBAL** `## Patrón NNN` — la **289 cerrada** ⇒ esta pasada abre en **290**. Recetas `### 🧪 Receta P140-n`, **ámbito de pasada** | último `## Patrón ` = 289 |
| Instrumentos | `compose/code/p140-formas/` | `p139-recorte/`, `p86-padron-api/` … |
| Ids | `140-Pn` predicciones · `140-Dn` defectos · `140-Mn` mediciones sin predicción | 139 usó las tres |

🔴 **`travel` NO tiene `Makefile`.** `make gate`, `make accuse`, `make coverage180` son de `media`
e invocarlos aquí sería un control FABRICADO. Comprobado: `ls Makefile` → no existe.

🔴 **`compose/predictions_pasada139_scored.md` NO EXISTE.** Las 135–138 tienen las dos piezas; la
139 publicó el sobre y **nunca el marcador**, aunque sus veredictos sí están redactados en
`intel/trends.md:28077` y siguientes. Se registra como **`140-D0`** y se repara en esta pasada
**transcribiendo lo ya publicado**, sin volver a medir y diciéndolo en el propio fichero.

## Serie de ruido: la regla literal importa la serie de otra industria

| Fuente | Valor |
|---|---|
| `rotation.json` → `noise_series_by_industry.travel` | **23** |
| `rotation.json` → `noise_series_next` (lo escribió `retail` con SU serie) | **515** |
| **Máximo LEÍDO EN LOS FICHEROS de `travel`** | **#79** |
| Ids distintos de la serie publicados en `travel` | 65 |

La regla de `retail` —*publicar desde `max(noise_series_next, máximo local) + 1`*— daría **#516** e
**importaría a `travel` el contador de `retail`**, que es justo lo que `noise_series_semantics`
prohíbe (*«PER-INDUSTRY, no global»*). El daño que la regla evita es **re-emitir un id ya usado**, y
**#80 no re-emite nada en `travel`**. ⇒ **Esta pasada publica `Serie de ruido #80`** y corrige el
campo `travel` de **23 → 80**. **`140-M1`.**

---

## `140-P1` — nominación 2: leer los 10 cuerpos de recorte CON CÓDIGO, no a mano

La 139 localizó los ficheros (23 grafías × 1.730 repos = 39.790 sondas) y **los leyó a mano**. El
corpus exacto, tomado de `compose/code/p139-recorte/recorte5.tsv` y `recorteW.tsv` (los `200`):

| # | repo | rama | fichero | bytes |
|---|---|---|---|---|
| 1 | `MRJonam91/OpenBureaucracy` | `main` | `LICENSING.md` | 1.623 |
| 2 | `MRJonam91/eu261-claim` | `main` | `LICENSING.md` | 1.479 |
| 3 | `MRJonam91/eu261-claim` | `main` | `COMMERCIAL-LICENSE.md` | 1.457 |
| 4 | `MikkoParkkola/trvl` | `main` | `COMMERCIAL.md` | 6.362 |
| 5 | `MikkoParkkola/trvl` | `main` | `LICENSING.md` | 1.532 |
| 6 | `aks129/HealthClawGuardrails` | `main` | `LICENSING.md` | 1.450 |
| 7 | `alexgoldhoorn/legal-eta` | `main` | `COMMERCIAL-LICENSE.md` | 239 |
| 8 | `ivannikolovbg/repull-channel-manager` | `main` | `COMMERCIAL.md` | 3.512 |
| 9 | `medusajs/medusa` | `develop` | `ENTERPRISE-LICENSE.md` | 3.520 |
| 10 | `sensepraxis/fangmanle-ai-native-pms` | `main` | `LICENSING.md` | 4.106 |

**Predicción numérica: `lector_concesion_v9.analiza9()` devuelve `familia_EFECTIVA == "OTRA"` para
6 de los 10 cuerpos.**

*Razón sellada:* los cinco canales de `v9` (TÍTULO, CABECERA, PROCEDENCIA, MENCIONADA, PARÁFRASIS)
están todos escritos contra un documento que **concede**. Un `LICENSING.md` es un documento de
**ENRUTADO** (dice qué ruta lleva qué licencia) y un `COMMERCIAL.md` es una **lista de precios**.
Ninguno de los dos reproduce articulado; algunos tropezarán con `PARAFRASIS` por una frase del tipo
*«licensed under the Apache License, Version 2.0»* que **se refiere a otra parte del árbol**.

- **Bar: `[3, 8]` ⇒ ACIERTO. `0` ⇒ REFUTADA (todos leerían como concesión). `10` ⇒ REFUTADA
  (`v9` no vería nada en absoluto).**
- 🔴 **`OTRA` se puntúa POR SEPARADO y se EXCLUYE de cualquier recuento de aciertos** (`138-D5`,
  y `89-P1` de `retail`: *una cota de concentración sobre una taxonomía con clase residual se
  cumple siempre*). El número de arriba **ES** el recuento de la residual: por eso es la cota y no
  el acierto.
- 🔴 **OBLIGACIÓN, no opcional:** para **cada** cuerpo en el que `v9` devuelva familia NO residual,
  la tabla publicada debe traer una columna que diga si esa familia es la del **REPOSITORIO ENTERO**
  o sólo la de un **SUBÁRBOL**. **Un lector de concesión no puede distinguirlo, y si la pasada
  publica una familia sin esa columna ha fallado aunque el número caiga dentro del bar.**
- **Controles: los 12 de `v9.autotest()` se imprimen ANTES de leer el primer cuerpo** (`89-D2`: un
  control negativo sin uno positivo al lado no es un control). Ya verificados en pie: **12/12**.

## `140-P2` — nominación 2 (2.ª mitad): la FORMA, asignada por código

La 139 nombró **seis formas** del recorte y las asignó **a mano** a los 8 repositorios
(`compose/pasada139_recorte.json` → `FORMAS_DEL_RECORTE`). Esta pasada escribe un clasificador de
forma y lo corre sobre los 10 cuerpos.

**Predicción numérica: el clasificador coincide con la asignación a mano de la 139 en 7 de los 8
repositorios.**

- **Bar: `[6, 8]` ⇒ ACIERTO. `≤ 4` ⇒ REFUTADA.**
- 🔴 **La regla de cada forma se escribe en el fichero del instrumento ANTES de correrlo, y no se
  toca después de ver el resultado.** Si un arreglo del clasificador mueve el número hacia la
  predicción, el número nuevo se publica **SIN PUNTUAR** y la cota conserva su veredicto original
  (`obligación 145` / `Patrón 280`).
- **Forma 4 (ANUNCIO DE INTENCIÓN) no es un recorte.** El clasificador debe tener un control
  POSITIVO que la separe, y se imprime antes del veredicto.

## `140-P3` — nominación 1: celdas que cambian de VEREDICTO, no de texto

Censo hecho **antes de sellar y sin abrir un solo cuerpo** (`compose/code/p140-formas/censo_celdas.py`,
cero red; `Patrón 283`: sólo cuenta como celda una línea que empieza por `|`):

| repo | celdas en los 3 entregables | celdas en los otros 5 | menciones en prosa |
|---|---|---|---|
| `MikkoParkkola/trvl` | **6** | 3 | 10 |
| `medusajs/medusa` | **7** | 1 | 1 |
| `sensepraxis/fangmanle-ai-native-pms` | **3** | 1 | 1 |
| `alexgoldhoorn/legal-eta` | **2** | 0 | 1 |
| `MRJonam91/OpenBureaucracy` | **1** | 1 | 1 |
| `MRJonam91/eu261-claim` | **1** | 1 | 1 |
| `aks129/HealthClawGuardrails` | **1** | 0 | 1 |
| `ivannikolovbg/repull-channel-manager` | **1** | 0 | 1 |
| **TOTAL** | **22** | **7** | **17** |

**Predicción numérica: 3 de las 22 celdas entregables cambian de VEREDICTO.**

*Razón sellada:* las **6 de `trvl`** dicen ⛔ y la tarifa **se les añade sin quitarles el ⛔** — eso
es cambio de **TEXTO**, no de veredicto, y la 139 ya lo dejó escrito. Las de `medusa` y
`fangmanle` ya las corrigió la 139. Quedan como candidatas las que **afirman lo contrario de lo que
su forma dice**.

- **Bar: `[1, 6]` ⇒ ACIERTO. `0` ⇒ REFUTADA. `≥ 9` ⇒ REFUTADA.**
- 🔴 **OBLIGACIÓN:** cada celda que cambie se nombra con **fichero, línea, veredicto viejo, veredicto
  nuevo y la FORMA que lo fuerza**. Sin esas cinco cosas la cota **no se puntúa como acierto aunque
  el número caiga dentro del bar**.
- 🔴 **LA TRAMPA, copiada literal de la nominación: la forma 4 es un ANUNCIO DE INTENCIÓN y NO es un
  recorte. Si esta pasada convierte `aks129/HealthClawGuardrails` en «restringido», HA FALLADO
  aunque el número caiga en el bar.** Se declara aquí, antes de abrir su `LICENSING.md`.

## `140-P4` — nominación 3: el alcance, con el README excluido POR CONSTRUCCIÓN

`pasada137_alcance2.json` mide **14 repositorios de 221** con alcance partido. La 139 retiró **6
marcas `ruta`** por venir de un `README.md` y dejó **2 sanas** (`n8n-io/n8n` en `LICENSE.md`,
`ZUGFeRD/mustangproject` en `NOTICE`). `Patrón 287`: *el alcance vive en el fichero de concesión o
en el fichero que la concesión nombra; en la prosa de un README no vive nunca.*

**Dos números, y se puntúan DISTINTO:**

1. **COMPROBACIÓN ARITMÉTICA (no es hipótesis, y por eso se puntúa aparte):** con el README excluido
   **por construcción** —el instrumento no abre un solo `README.md`, no se descuenta después—
   quedan **8 repositorios**. 🔴 **El `pasada137_alcance2.json` se leyó ANTES de sellar, así que este
   número está DERIVADO, no predicho. Si cae en su bar confirma una resta, no una hipótesis, y así
   se publicará.** Bar aritmético: `[5, 11]`; `≥ 14` ⇒ el instrumento no excluyó nada.
2. 🎯 **LA PREDICCIÓN DE VERDAD, que nadie ha medido: de los repositorios que sobreviven, sólo
   **2** tienen su marca en el fichero de concesión **o en un fichero que la concesión NOMBRA.**
   Un `NOTICE` cuenta **sólo si el `LICENSE` lo nombra**; si no, es prosa de tercer fichero y cae
   por el mismo `Patrón 287`.
   - **Bar: `[1, 4]` ⇒ ACIERTO. `0` ⇒ REFUTADA. `≥ 7` ⇒ REFUTADA.**
- 🔴 **Descontar después de leer el número es `obligación 145` / `Patrón 280`, y en esta KB ya costó
  una REFUTADA que se conservó (`138-P4`). El filtro va en el enumerador, no en el recuento.**
- **CERO RED.** Los 380 cuerpos están en `compose/pasada1*_cuerpos/`.

## `140-P5` — nominación 4: español y portugués en `REFERENCIA`

`v9` metió `bajo los términos de` y `sob os termos d[ao]` en la frase **OPERATIVA**, pero
`REFERENCIA` sigue sin `Licencia Pública General`, `Licença Pública Geral`, `PROPIETARIO` y
`TODOS LOS DERECHOS RESERVADOS`. La nominación lleva abierta desde `retail` y desde la 138.

**Predicción numérica: añadidas las cuatro cadenas a `REFERENCIA`, 0 cuerpos del corpus cambian de
`familia_EFECTIVA`.**

- **Bar: `[0, 2]` ⇒ ACIERTO. `≥ 3` ⇒ REFUTADA** (y una refutación aquí es la **buena** noticia:
  significaría que había rescates reales esperando).
- 🔴 **OBLIGACIÓN que decide si la medición vale algo: la pasada debe publicar cuántos cuerpos del
  corpus están escritos en español o portugués EN ABSOLUTO. Si ese número es 0, añadir vocabulario y
  releer el corpus NO MIDE NADA sobre el sesgo LATAM, y la pasada tiene que decirlo con esas
  palabras en vez de apuntarse un acierto.** El sesgo seguiría siendo una **hipótesis**, no una
  medición — y `retail` lleva dos pasadas escribiendo que *el sesgo PARECE UN FALLO DE DESCARGA*.
- **CERO RED.**

## `140-P6` — el canal regional, undécima medición consecutiva

Las ocho consultas obligadas del prompt (4 globales + 4 regionales × North America / EMEA / APAC /
LATAM) se corren enteras. La 139 fue la **décima** saturación consecutiva del canal regional.

**Predicción: las consultas REGIONALES devuelven 0 repositorios verificados nuevos** (que no estén
ya en una fila de esta KB), medido con `grep -F` de límite de palabra contra los 8 ficheros.

- **Bar: `0` ⇒ ACIERTO (undécima saturación). `≥ 1` ⇒ REFUTADA.**
- **Controles obligatorios, impresos antes del veredicto:** 2 positivos (un slug que SÍ está en la
  KB debe dar «ya presente») y 2 negativos **nuevos** (un slug inventado debe dar «no presente»).

## `140-P7` — el canal global NO está saturado

**Predicción: las consultas GLOBALES devuelven ≥ 1 repositorio verificado nuevo** —existencia por
`ls-remote`, licencia **leída del cuerpo del fichero de concesión**, no del badge ni del campo
`license` de la API.

- **Bar: `≥ 1` ⇒ ACIERTO. `0` ⇒ REFUTADA.**
- 🔴 **`89-P5` de `retail` dejó la lección cara: dos repos verificados que NO eran del vertical
  hicieron el número y se decidió NO escribirlos en `agents/top.md`. Padding con licencia
  verificada sigue siendo padding.** Un repo que no sea de travel **cuenta para el bar y NO entra en
  una tabla entregable**, y se dirá cuál.

---

## Reglas de higiene que esta pasada se impone y contra las que se puede medir

1. **`curl -sI` NO se usa.** `139-P7` midió que su primera línea es `HTTP/1.1 200 Connection
   Established` —la respuesta del CONNECT del proxy— **para toda URL, incluidas las 404**.
   Re-verificado hoy, antes de sellar: `curl -sI .../NO_SUCH_FILE_XYZ | head -1` →
   `HTTP/1.1 200 Connection Established`, mientras `curl -s -o /dev/null -w '%{http_code}'` sobre la
   misma URL → `404`. **El prompt de ingesta manda el comando equivocado y es el mismo prompt para
   las doce industrias.**
2. **La licencia se lee del CUERPO del fichero de concesión, en la rama que devuelve
   `git ls-remote --symref`**, nunca del campo `license` de la API (equivocado **4 veces** en esta
   flota, **las 4 en dirección permisiva**) ni de una insignia del README (`Patrón 279`).
3. **Ninguna fila de cabecera ni de ejemplo se publica como dato.** Si hay tres hallazgos reales se
   escriben tres filas y se dice que son tres.
4. **Las cifras de mercado de fuente patrocinada o de proveedor se citan como FUENTE SECUNDARIA, no
   se promedian y no se convierten en base de cálculo** (la 139 cerró con esa regla).
5. **El sobre no se anota.** Se comprobará con `git diff <commit-del-sello> -- compose/predictions_pasada140.md` = vacío.
