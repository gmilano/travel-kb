# Sobre sellado — pasada 144 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera sonda y de la primera búsqueda.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada144.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

Convenciones medidas en código antes de escribir nada (no copiadas de `retail`, cuyo marcador
en `rotation.json` avisa literalmente *«NEXT IS travel (index 6) AND IT HAS ITS OWN CONVENTIONS:
MEASURE THEM IN CODE, DO NOT COPY THESE»*):
idioma **español**; unidad **`pasada NN`**, cerrada en la **143**; rama de `gmilano/travel-kb` =
**`main`** (`git branch -a`); **NO hay `Makefile`** (`make gate` / `make accuse` son de `media`);
`compose/patterns.md` lleva **`## Patrón NNN` en secuencia GLOBAL (máximo local leído: 306)** y
además **`## Receta P{NN}-{n}` por pasada** (máximo local: `P143-3`); los dos `trending.md`
**PREPEND**, `agents/trending.md` en la línea **17** y `repos/trending.md` en la **16**
(medidas con `grep -n '^## 2026-'`, y **son distintas: una línea de intro de diferencia**);
los otros seis ficheros **APPEND al final** como `## Pasada NNN (fecha) — titular`;
`intel/market.md` lleva `## Tamaño de mercado — addendum`, luego `## Oportunidades por región`
con **cuatro `###` (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, luego
`## Pasada NN — lectura cruzada entre regiones` y `### 🔧 Higiene de esta pasada`;
`intel/trends.md` appendea `## Añadido FECHA (pasada NN) — titular` con `###` numeradas y cierra
con `### 🥇 NOMINACIONES PARA LA PASADA NN+1`.
Ids: cotas `144-Pn`, defectos `144-Dn`, huecos `144-Gn`.

**Regla heredada de la 142 (de `141-D1`), aplicada a las siete cotas: las zonas de ACIERTO y de
REFUTADA cubren la RECTA ENTERA. Ningún resultado puede caer en un hueco.** Comprobado cota a cota.

**Regla heredada de la 143 (`Patrón 300`): antes de numerar un patrón se mide si el canal ya está
publicado** (`grep` sobre `compose/patterns.md` + los siete ficheros de contenido).

🔴 **Lección de `retail` 89, adoptada explícitamente en este sobre porque aplica a `144-P1`:
no se sella una cota de CONCENTRACIÓN sobre una taxonomía con clase residual.** `144-P1` es una
cota de PERTENENCIA (cuántos entran), no de concentración, y su residuo se publica desglosado.

🔴 **Corrección de método que esta pasada adopta desde el minuto cero (`Patrón 305`, nominación 7
de la 143): `curl -sI` detrás de este proxy devuelve la respuesta CONNECT del túnel, no el estado
del recurso. Toda sonda de red de esta pasada usa `curl -s -o /dev/null -w '%{http_code}'`.**
El prompt de ingesta sigue pidiendo `curl -sI`; se desobedece a propósito y se deja dicho.

---

## `144-P1` — nominación 1 de la 143 (`143-D8`): RE-ENUMERAR LA POBLACIÓN DE AUSENCIA CON UNA REGLA DE PERTENENCIA EXPLÍCITA. **CERO RED**

`143-D8` midió que **al menos 7 de los 17** slugs sondeados **no tienen ninguna celda que afirme
ausencia**: los metió el vocabulario. Por tanto **el «238 slugs / 300 celdas» de `censo142.json`
no es el denominador de nada**, y toda tasa que esta KB ha publicado sobre ausencias —incluida la
de la 143— está calculada sobre una población inflada.

**Regla de pertenencia, escrita ANTES de correr y con sus tres conjuntos:**

- **R1 — es celda:** la línea, con `lstrip()`, empieza por `|`.
- **R2 — el slug es el SUJETO de la línea (`143-D6`):** la línea contiene **exactamente UN** slug
  de `github.com/`. Una línea con dos o más slugs es **AMBIGUA** y **sale de la población**, no se
  reparte: `agents/top.md:8090` afirma la ausencia de `yealexchen/flyai` y la 143 se la atribuyó a
  `alibaba-flyai/flyai-skill`, que vive en la misma línea.
- **R3 — afirma ausencia con FRONTERA POR LA DERECHA (`143-D5`):** casa el vocabulario `AUS` de
  `compose/code/p143-caducidad/clase143.py` **copiado literal** (el que ya lleva
  `SIN LICENCIA\b(?!\s+comercial)`), **no** el de `censo142.py`, que es el que infló.

- **Población y control de reproducción:** las **3.134 filas entregables con slug** de
  `censo142.json` sobre `agents/top.md`, `repos/foundations.md` y `verticals/solutions.md`.
  Antes del veredicto se reproduce el **300** de la 142 con **su** regex; si no sale 300, se dice
  y no se puntúa.
- **Cota sellada: de las 300 celdas de `censo142.json`, `258` sobreviven R1∧R2∧R3.**
- **ACIERTO `[240,276]` · REFUTADA `[0,239]` ∪ `[277,300]`.** Cobertura de `0` a `300`, sin hueco.
- **Obligación sellada (se publica al lado y NO se puntúa):** el residuo se desglosa por CAUSA
  (ambigua por R2 / no afirma ausencia por R3 / las dos), **cada causa con su cuenta y con un
  ejemplo citado por fichero y línea**, y se publica el nuevo número de **slugs distintos**.
  🔴 **Ninguna causa es una clase residual «OTRA»: si una celda cae fuera sin causa nombrada, se
  cuenta aparte y se dice que el instrumento no la explica.**
- **Controles por la MISMA ruta de código, impresos ANTES del veredicto** (`Patrón 304`):
  2 positivos — una celda de ausencia de un solo slug (`verticals/solutions.md:3481`,
  `jvde-github/AIS-catcher`) **debe ENTRAR**; y la fila de `michaelpersonal/trip-optimizer`
  publicada como *«404 en las 15 grafías»* **debe ENTRAR**. 2 negativos — `agents/top.md:8090`
  **debe SALIR por R2**; y una fila sintética `| x | **AGPL-3.0** | No sin licencia comercial |`
  **debe SALIR por R3**. **Si los 4 no pasan, no se publica número.**

## `144-P2` — nominación 2 de la 143 (`Patrón 294`): RETIRAR LAS CELDAS DE CLASE B EN SU SITIO, NO POR APÉNDICE. **CERO RED**

Cuatro pasadas han descrito `Patrón 294` (*la ausencia se corrigió por apéndice y la celda vieja
sigue en pie*) y **ninguna ha retirado una sola celda**. La 143 es la primera que entrega la lista
con fichero y línea: la tabla *«Los 9 de clase B»* de `agents/trending.md`.

**Población, contada de la tabla publicada y no re-medida:** 9 slugs → **19 celdas**
(`mgoberfield/GIFTs` 4 · `MobilityData/gbfs` 8 · los otros siete 1 cada uno).
🔴 **`alibaba-flyai/flyai-skill` queda EXCLUIDO de antemano por `143-D6`** (su celda es de otro
slug): **su celda NO es retirable y se cuenta como no retirada**, no como error.

**Definición de «retirada en su sitio», sellada para que el número sea comprobable:**
la celda se edita **en su línea**, el veredicto de ausencia se sustituye por la familia que esta KB
**ya publica** para ese slug, y se marca `[144]`. **Comprobación mecánica: la fila editada conserva
EXACTAMENTE el mismo número de caracteres `|` que antes, y el fichero conserva el mismo número de
líneas.** Si una edición cambia el número de columnas, esa celda **no** cuenta como retirada.

- **Cota sellada: `15` de las 19 celdas se retiran en su sitio.**
- **ACIERTO `[12,18]` · REFUTADA `[0,11]` ∪ `[19,19]`.** Cobertura de `0` a `19`, sin hueco.
  **El `19` es REFUTADA a propósito: `143-D6` dice que una de las 19 no es retirable, así que
  retirar las 19 significaría que el instrumento ignoró su propio defecto.**
- **Obligación sellada:** se publica **qué celda no se pudo retirar y por qué**, una por una.

## `144-P3` — nominación 3 de la 143 (`Patrón 302` / `Receta P143-2`): LA CAPA DE DATOS EN EL VOCABULARIO. **CERO RED**

La 143 midió **449 apariciones en celda** de familias que el vocabulario heredado `V_141` no ve
(`CC0-1.0` 89, `EUPL-1.2` 69, `CC-BY-4.0` 55, `GPL-2.0` 48, …). Lo que **no** midió es cuántas de
esas apariciones están en una celda que **hoy se lee «no nombra familia»** — que es donde el sesgo
hace daño de verdad.

- **Instrumento:** el `EXTRA` de `compose/code/p143-caducidad/vocab143.py` **copiado literal** (para
  reproducir el 449 como control) y `V_141` de `fam143.py` **copiado literal**. Para cada aparición
  se evalúa `FAM(V_141)` sobre SU línea.
- **Cota sellada: `162` de las 449 apariciones caen en una celda cuyo conjunto `FAM(V_141)` es VACÍO.**
- **ACIERTO `[120,205]` · REFUTADA `[0,119]` ∪ `[206,449]`.** Cobertura de `0` a `449`, sin hueco.
- **Control de reproducción impreso antes del veredicto: el total de apariciones debe dar 449.**
  Si da otro número, se publica el número nuevo, se dice que el 449 no reproduce, y **la cota se
  puntúa igualmente contra el denominador reproducido**, no contra uno ajustado a posteriori.
- **Obligación sellada (no puntuada):** las 10 celdas vacías de mayor interés, citadas por fichero
  y línea, con la familia que el vocabulario ancho sí ve.

## `144-P4` — nominación 4 de la 143: LA OBLIGACIÓN DE PRODUCTO AL LADO DEL REPO, NO SÓLO LA LICENCIA

`CC-BY` obliga a **atribuir en la interfaz del producto**; `ODbL` obliga a **compartir la base de
datos derivada**. **Ninguna celda de esta KB lo dice**, y es el hueco de ENTREGABLE más grande que
la 143 encontró.

- **Familias con obligación de PRODUCTO, listadas aquí y no ampliadas después:**
  `CC-BY` (suelta y 3.0/4.0, con y sin espacio), `CC-BY-SA`, `CC-BY-NC`, `ODbL-1.0`, `ODC-BY`,
  `GFDL`, y `OpenStreetMap` **por referencia** (el 11 que la 143 contó como ODbL por referencia).
  🔴 **`CC0` y `PDDL` NO entran: no imponen obligación.** 🔴 **`MIT-0` tampoco, y es el contraste
  que esta KB ya publica (`tsegers/opendeco`).**
- **Cota sellada: `114` filas entregables citan hoy un repo cuya familia impone obligación de producto.**
- **ACIERTO `[80,150]` · REFUTADA `[0,79]` ∪ `[151,∞)`.** Cobertura de `0` a `∞`, sin hueco.
- **Obligación sellada (se publica al lado, NO se puntúa, y se declara AHORA para que no parezca
  hallazgo después): de esas filas, cuántas NOMBRAN la obligación en su texto. Se espera `0`.**
- **La nominación dice *«es de las cuatro regiones menos APAC»*: se publica el reparto por región
  leído de la columna de región cuando el fichero la tiene, y se dice cuando no la tiene.**

## `144-P5` — nominación 5 de la 143: ¿`SIN CONCESIÓN` Y `PROPIETARIO` SON SINÓNIMOS U OPUESTOS? **CERO RED**

`travel` 143 los lee como **la misma respuesta operativa** (`prhost/fnrh-sdk`); `retail` 89 escribió
que son **opuestas** (*«`UNKNOWN` vs PROPRIETARY son respuestas OPUESTAS para un estudio»*).
**Dos industrias, dos lecturas, ninguna medición.**

- **Cota sellada: el par aparece junto en la MISMA fila `23` veces** en los tres entregables.
- **ACIERTO `[8,45]` · REFUTADA `[0,7]` ∪ `[46,∞)`.** Cobertura de `0` a `∞`, sin hueco.
  🔴 **Bar ancho y se declara ancho: es la primera medición de este canal y no hay base previa.**
  **Un ACIERTO aquí no es un hallazgo; el hallazgo, si lo hay, está en la lectura cualitativa.**
- **Obligación sellada:** la pregunta operativa se responde **con celdas citadas**, no con doctrina:
  ¿cambia alguna vez la decisión del estudio? Y si la respuesta es que no cambia, **se dice que no
  cambia**, que es el resultado que haría sinónimos a los dos términos en esta industria.

## `144-P6` — el canal REGIONAL del prompt (North America · EMEA · APAC · LATAM)

Siete pasadas consecutivas de saturación regional (la 143 lo midió por séptima vez).

- **Cota sellada: las 4 consultas regionales devuelven `0` repositorios de travel, verificados
  leyendo el fichero de licencia, que no estén ya en esta KB.**
- **ACIERTO `[0,1]` · REFUTADA `[2,∞)`.** Cobertura de `0` a `∞`, sin hueco.
- 🔴 **Si una región no devuelve nada relevante, SE ESCRIBE QUE NO DEVOLVIÓ NADA.** Un hueco
  declarado es información; el silencio parece cobertura. **Las cuatro regiones se escriben, las
  cuatro, aunque tres estén vacías.**

## `144-P7` — el canal GLOBAL del prompt, puntuado APARTE de `144-P6`

`retail` 89 midió que regional y global **son dos canales y seis pasadas los demotaron juntos**.
Aquí se separan desde el sobre.

- **Cota sellada: las 4 consultas globales devuelven `1` repositorio de travel nuevo, verificado
  leyendo el fichero de licencia, publicable en un entregable.**
- **ACIERTO `[0,3]` · REFUTADA `[4,∞)`.** Cobertura de `0` a `∞`, sin hueco.
- 🔴 **Trampa declarada, de `89-P5` (`retail`): una consulta de travel devuelve roundups de AI
  general. Un repositorio con licencia verificada que NO es de travel ES PADDING y no se escribe
  en el entregable, por mucho que suba la cuenta.** Si aparece, se nombra en `trending` y se dice
  por qué no entró.

---

## Lo que esta pasada NO va a correr, dicho antes de empezar

- **Nominación 6 (cabecera SPDX por fichero como canal propio):** exige adivinar la ruta del
  fichero de entrada de cientos de repositorios y **la ausencia de una ruta adivinada no es la
  ausencia de una cabecera**. No se corre. Sigue ABIERTA.
- **Nominación 3 de la 142 (ancla con alcance de encabezado):** sigue ABIERTA, tercera pasada sin
  correrse. Esta pasada elige profundidad en pertenencia y reparación.
- **Nominación 1 de la 140 (canal de negación sobre toda la flota):** INEJECUTABLE desde esta
  sesión, `gh api repos/{slug}` → **403**, sexta pasada.
- **Nominación 8 (español y portugués en `FAM`): se corre como HIGIENE, no como cota**, porque no
  tiene bar numérico sellable sin antes definir población. Se añade el vocabulario y se dice qué
  mueve.
- **Nominación 9 (la licencia propia de `gmilano/travel-kb`):** decisión del dueño. **Septuagésima
  segunda pasada nombrándolo.**
