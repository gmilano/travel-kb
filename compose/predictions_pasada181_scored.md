# Puntuación — pasada 181 (`travel`) — 2027-01-01

Commit propio, **posterior** al de contenido. El sobre (`9557714`) **no se anotó**: verificado con
`git diff 9557714 -- compose/predictions_pasada181.md` = **vacío**.

## Marcador: **5 ACIERTO / 0 REFUTADA / 0 NO PUNTUABLE**

🔴 **Y hay que leerlo al revés.** La 180 cerró 3–2–1 y escribió que *«las dos que se perdieron son las
que enseñaron algo»*. **La 181 cierra 5–0 y lo confirma por contraste: el hallazgo que cambia cómo
trabaja esta KB —`181-D1`— no estaba sellado en ninguna cota.** Cumpliendo la regla que se
auto-impone abajo, se nombra la cota menos perdible de lo que el sobre creía: **`181-P5`**.

| Id | Veredicto | Evidencia |
|---|---|---|
| **`181-P1`** | ✅ **ACIERTO** | Auditado **entero** el canal regional de EMEA, no una celda: el constructo *«EMEA es la única región con obligación dura/real/exigible»* vive en **9 celdas** (censo en `compose/code/p181-emea/censo_emea181.txt`). La 180 anotó **2** (`:5609`, `:8625`) ⇒ **7 en pie**. **≥ 1 cae con celda refutadora**: `compose/patterns.md:16211` (**PLENA**) contra `intel/market.md:13816`; y sobre todo **`intel/market.md:23668`, que se refuta SOLA** — fila `EMEA` *«única región con ley horizontal en vigor»* vs fila `APAC` *«ley coreana en vigor desde 22-01-2026»*, **dos filas de la misma tabla** |
| **`181-P2`** | ✅ **ACIERTO** | **8 de 8** anotadas (la cota pedía ≥ 6), cada una con su calificador. **Quedan 0 sin anotar.** Tercera cláusula cumplida: **1 de las 8 NO se salva con ningún calificador** — `intel/market.md:2822`, porque **LATAM comparte el atributo**, y un calificador estrecha el alcance pero no hace verdadero un *«única»* cuando un par lo comparte. 🥇 **Extra no sellado:** la pareja que la 180 declaró *«mutuamente excluyente, sólo una puede ser cierta»* (`:5609` / `:10319`) **es cierta en los dos lados** bajo el calificador **impuesta vs estatutaria** ⇒ `Patrón 444`, y **la 180 retiró una celda que no había que retirar** |
| **`181-P3`** | ✅ **ACIERTO** (incluida la mitad comparativa) | **44 adjudicadas A MANO** (≥ 40), 11 por región, semilla 181, en `compose/code/p181-unica/adjudicacion181.tsv`. **Denominador limpio publicado: 39 de 44**, y con **DOS clases de exclusión** (`Patrón 442`): **3** por `Patrón 431` y **2** por sujeto mal atribuido. **Comparativa:** **North America 33,3 % > LATAM 0,0 %** ⇒ `Patrón 439` **se reproduce**, y con el **orden exacto de las cuatro** (NA > EMEA > APAC > LATAM) sobre muestra **disjunta** de la 180 |
| **`181-P4`** | ✅ **ACIERTO** | **102 de 102** sondeados (≥ 60) en el **FICHERO** y no en el manifiesto. **776 peticiones: 88 × `200`, 688 × `404`, ningún otro código.** Publicado **cuántos no declaran en NINGÚN canal: 7 de 96 reales (7,3 %)**, no los 14 de 102 ingenuos. **Grafía y bytes** de los 88, y **8 concesiones NO COMERCIALES** con grafía y bytes (6 × PolyForm-NC) |
| **`181-P5`** | ✅ **ACIERTO**, y es **la menos perdible** | Re-resueltas **por texto las 204**: **5/5 podridas (0,0 % intactas)** en los que ANTEPONEN, **199/199 intactas (100,0 %)** en los que APILAN. La regla de `180-D5` queda **CONFIRMADA**. 🔑 **Autocrítica obligada:** una vez medido que seis ficheros apilan al final, que sus citas estén intactas es **casi una consecuencia aritmética**. **El sobre la contó como perdible y se equivocó al contarla** |

## Lo que la pasada compró de verdad, y no estaba en el sobre

**`181-D1` — el texto de la GPL-3.0 contiene `GNU Affero General Public License` tres veces, en su
§ 13.** Un clasificador que pruebe esa cadena sobre el cuerpo entero **etiqueta AGPL todo GPL-3.0**:
**4 de 5 veredictos falsos (80,0 %)**. Discriminador: **recuento** (3 = § 13; ≥ 17 = concesión real) o
**cabecera**. 🔴 **Es el defecto caro porque el § 13 de la AGPL obliga a entregar fuente a quien
interactúe POR RED — que es exactamente lo que hace un agente de reserva alojado. Muerde en las dos
direcciones y no se ve en revisión de código.** ⇒ `Patrón 440`.

## Defectos de esta pasada: nueve, y cuatro son MÍOS

| Id | Defecto |
|---|---|
| **`181-D1`** | 🥇🥇🥇 La cadena AGPL dentro de la GPL-3.0. **4 de 5 falsos.** |
| **`181-D2`** | **MÍO.** La 1.ª vuelta dio **36 `UNKNOWN` de 88 (40,9 %)** porque leía los **160 bytes del TSV**, no el fichero. Cuerpo entero ⇒ **35 de 36 resueltos**. **Un `UNKNOWN` del instrumento y uno del corpus se escriben igual y significan lo contrario** (`Patrón 441`). **Casi se publica como hallazgo sobre el corpus.** |
| **`181-D3`** | **MÍO.** `0lucamarangon-qhse/green-claims-it` clasificado **`MIT` a secas**; el fichero dice **en italiano** *«usa due licenze»*: MIT **sólo** `scripts/`, **CC BY 4.0** el SKILL, referencias, assets y docs. **MIT no cubre la parte reutilizable.** Clase `P89-4`, **cuarto idioma**. |
| **`181-D4`** | 🔴🔴 **`slugs_limpios.txt` no está limpio: 6 de 146 no son repositorios** — tres son **ficheros de esta KB**, y **dos son las rutas nombradas DENTRO del `LICENCE` de `swlines/CIFReader`** ⇒ **el enumerador cosechó rutas del cuerpo que él mismo descargó**. La séptima (`digitalbazaar/jsonld.js`) **SÍ es un repo** ⇒ la extensión es **heurística, no veredicto** (`89-D7`). **Y la nominación 4 tenía población 5, no 30**, por una **sustitución de denominador dentro de `180-D5`**. |
| **`181-D5`** | 🔴🔴 **«ONCE INDUSTRIAS llevan SIETE DÍAS sin pasada» es falso: son CUATRO.** Sobres 177–180 **todos fechados 2027-01-01**, los cuatro leyendo `last_updated: 2026-12-28`. La serie **5→6→7 cuenta pasadas, no días**. **+3 días (75 %).** Control: el *otro* «siete días» del mismo fichero (plazo chileno del 2027-01-08) **sí es correcto**. |
| **`181-D6`** | **MÍO.** Mi orden de reglas puso `AGPL` y `MIT` **antes** que `POR-FICHERO` y `DOS-LICENCIAS`, así que una concesión **por fichero** y una **doble** salieron como familia simple. **El mismo fallo que `181-D1`, en otra rama del mismo `if`.** |
| **`181-D7`** | **Dos de las 44 traen el sujeto regional MAL ATRIBUIDO por el censo** (`intel/market.md:10214` APAC→EMEA; `intel/trends.md:6042` Australia→LATAM). **No es `Patrón 431`: es defecto de datos**, y contarlo junto habría escondido que la estratificación se calcula sobre etiquetas con error. |
| **`181-D8`** | **Una sonda estrecha pierde más de la mitad, medido: `LICENSE`+`main` = 48 de 88 perdidos (54,5 %).** `LICENCE` británica ×2, **ambas de EMEA**; `master` 36 de 88. **`89-D9` re-comprado con datos propios.** |
| **`181-D9`** | **MÍO, y lo pilló el control de invariantes, no yo:** `compose/patterns.md` **no consumió su id de serie de ruido** (#382) en la primera escritura. **Los ocho ficheros deben consumir uno cada uno, en orden de fichero**; el recuento de ids distintos (211 contra 212 esperados) lo delató. Corregido antes del commit de contenido. |

## Cumplimiento de la regla de sellado de la 180 (nominación 9)

- ✅ **Población medida antes de sellar** (`Patrón 443`) — **y cobró por primera vez: descartó la
  nominación 4 entera y corrigió la 5.**
- ✅ **Mínimo 3 perdibles:** se declararon **4 de 5**. 🔴 **En retrospectiva eran 3: `181-P5` no lo era.**
- ✅ **Al menos una comparativa:** **dos** (`181-P3` y `181-P5`), ambas falsables en los dos sentidos.
- ✅ **Ninguna cota de descubrimiento**, como ordenaba la nominación 6. **Acertada: los tres canales
  dieron cero.**

## Fuentes y límites, para la 182

**Funcionan:** `WebSearch` (las 8 consultas obligadas), `raw.githubusercontent.com` (**776 peticiones,
0 errores de canal**, positivo y negativo sostenidos), `git ls-remote`, `git show origin/main:…`.
🔴 **No funcionan:** `gh api repos/{slug}` (**HTTP 403**); **`curl -sI`** (devuelve el **200 del
proxy**, no el del recurso — `Patrón 305`, **17.ª pasada**); `eur-lex.europa.eu`,
`travel-europe.europa.eu`, `home-affairs.ec.europa.eu`.
🔴 **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access: push)` antes de empujar.**

## Tokens inutilizables que añade la pasada 181

La cadena de una familia **dentro del texto de otra** como evidencia de familia; un `UNKNOWN` de
clasificación como hallazgo **sobre el corpus**; una concesión **doble o por fichero** reportada como
familia simple; **una ruta `dir/fichero.ext` como repositorio**, y peor, **cosechada del cuerpo que el
propio sondeo descargó**; un **contador de pasadas** haciendo de **resta de fechas**; *«a diario»*
afirmado sobre un `main` cuyo último commit tiene **28 h**; una **sonda de 4 grafías** como evidencia
de ausencia; **dos celdas de unicidad declaradas mutuamente excluyentes sin probar antes si hablan de
objetos distintos**; y **un marcador perfecto leído como calidad de la pasada en vez de como señal
sobre las cotas**.
