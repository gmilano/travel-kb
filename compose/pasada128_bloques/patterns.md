
## Pasada 128 (2026-12-30) — tres patrones y tres recetas; el primero sale de que el bar no cubría la población que importaba

## Patrón 249 — un instrumento validado sobre un corpus que no contiene una familia no está validado para esa familia, y el fallo es INDISTINGUIBLE de un «no concede»

**Medido:** `lector_concesion_v3.py` declara **SIN CONCESIÓN** el `CC0-1.0` íntegro (7.048 B,
canónico de SPDX). Sobrevivió seis pasadas porque el corpus de validación
(`pasada125_cardinalidad.tsv`, 34 filas) tiene **0 filas CC0** — mientras las tablas publicadas
tienen **33 repositorios con celda CC0**. **Corpus de validación y población publicada eran
conjuntos distintos y nadie lo comprobó.**

**La regla:** antes de confiar en un clasificador, **cuéntese la distribución de clases del corpus de
validación CONTRA la distribución de la población a la que se va a aplicar.** Una clase con
**cero** ejemplos en validación no está medida, y su fallo **se presenta como un negativo legítimo**,
que es la forma en que menos se audita.

🔑 **El corolario, y es el que duele:** `128-P1b` preguntaba *«¿falla algún control?»* y acertó.
**Ningún bar de esta pasada preguntaba «¿a cuántas filas publicadas les afecta?» — y la respuesta
era 21.** **El valor salió de la población que el sobre no cubría**, igual que en `retail/pasada 89`.
**Un marcador de 7 aciertos sobre 7 describe los bares, no el mundo.**

## Patrón 250 — una FAMILIA de licencia no es UN texto, y cada arreglo encuentra la forma siguiente

**Medido en una sola pasada, tres formas del mismo `CC0-1.0`, cada una hallada en el residuo del
arreglo anterior:**

| # | Forma | Verbo operativo | Ejemplo | Repos arreglados |
|---|---|---|---|---|
| 1 | **Largo** (texto íntegro, 7.048 B) | *«…irrevocably and unconditionally **waives**»* | `usdot-jpo-ode/wzdx` | 0 → **18** |
| 2 | **Corto** (aviso oficial, 181 B) | *«has **waived** all copyright and related or neighboring rights»* | `y8y-hq/llms-txt-for-hotels` | → **19** |
| 3 | **Primera persona** (1.369 B) | *«we **waive** copyright and related rights … through the CC0»* | `CMSgov/hpt-validator` | → **21** |

**La regla:** **un patrón por familia es un patrón por FORMA.** Al añadir una familia a un lector,
enumérense sus formas canónicas publicadas (íntegra, aviso corto, declaración en primera persona) y
**pruébese cada una**; y cuando un arreglo deje residuo, **ábrase el residuo** — ahí está la forma
siguiente, no el caso raro.

🔴 **Y la discriminación tiene que sobrevivir a la ampliación:** `HL7/davinci-pas` (167 B) **nombra**
CC0 y **remite** a `hl7.org/fhir/license.html`. Tras las tres ampliaciones **sigue SIN CONCEDER, y es
correcto.** El verbo exigido lleva su objeto (*«waived all copyright»*, no un `CC0` suelto):
**si ampliar una familia hace pasar a sus punteros, se ha roto `Patrón 243` para arreglar éste.**

## Patrón 251 — un verbo de más puede no ser de un tercero sino INEXISTENTE, y entonces la lista no se ordena: se depura

**Medido:** la alternativa `TERMS AND CONDITIONS\s*$` del patrón de la familia GNU dispara sobre la
**Apache-2.0 canónica**, que lleva esa línea como **cabecera de sección**. De las 5 alternativas del
patrón, **1 dispara en la Apache**, y por ella **6 de 6 filas multiverbo del corpus declaraban un
verbo GPL inexistente** (`128-P3`, bar ≥ 4).

**La regla:** ante un fichero con más de un verbo de otorgamiento, **antes de preguntar *cuál manda*,
pregúntese *cuál existe*.** Pruébese cada alternativa del patrón contra el texto **canónico de la
otra familia**: si dispara ahí, es un falso positivo del patrón, no una agregación del fichero.

🔑 **Esto reencuadra `127-D2` y su nominación 3.** La 127 vio el verbo de más y pidió **ordenar por
autoridad**; **era la dirección equivocada en 5 de los 6 casos.** Sólo `ZUGFeRD/mustangproject` agrega
de verdad (su cláusula MIT de Adobe es real). **Obedecer la nominación habría instalado un criterio
de desempate sobre una lista que no había que desempatar sino limpiar.** **Segunda pasada seguida en
que la nominación mejor puntuada pedía arreglar lo que no estaba roto** (`Patrón 247`).
🔴 **El arreglo es de la EXPLICACIÓN, no del veredicto: 0 cambios de veredicto en el corpus de 34,
6 listas de verbos corregidas.** Un lector puede acertar el *sí/no* y mentir en el *por qué* — y el
*por qué* es lo que se publica en una celda.

### 🧪 Receta P128-1 — leer una concesión preguntando **sobre QUÉ OBRA** concede

**Problema:** una celda `MIT` cuyo fichero concede sobre **otro repositorio**.
**Caso medido:** `legalize-dev/legalize-eu` (768 B) dice *«the software that generates and maintains
this repository is open source under the MIT License: github.com/legalize-dev/legalize-pipeline»*, y
su contenido propio es **CC BY 4.0 / CC0 de EUR-Lex**. **El MIT es real y no cubre este repo.**

**Montaje:**
1. `compose/lector_concesion_v4.py` sobre el fichero → **familia** + **CONCEDE** + **verbos**.
2. Si `CONCEDE` es falso **pero** `familia` no es nula ⇒ **candidato a concesión desplazada**.
   Dos salidas posibles, y hay que distinguirlas: **puntero** (remite a una URL de la misma obra:
   `HL7/davinci-pas`) o **concesión de OTRA obra** (nombra un repositorio distinto: `legalize-eu`).
3. Discriminante operativo: **¿el fichero nombra un `owner/repo` distinto del propio?**
   `grep -oE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+'` y compárese con el slug.
4. En el inventario del pliego, la celda no es `MIT`: es **`MIT@otro-repo` + `CC-BY-4.0`(datos)**.

🔑 **La pregunta que esta KB no hacía: no *«¿qué licencia nombra el fichero?»* sino *«¿sobre qué obra
la nombra?»*.** Un `LICENSE` en la raíz **no garantiza** que su objeto sea ese repositorio.

### 🧪 Receta P128-2 — construir el inventario B sobre el EXTRACTO, no sobre el repositorio

**Problema:** `Receta P127-1` salía vacía por construcción. `valhalla`, `photon`, `osrm-backend`,
`motis` y `navitia` **no empaquetan datos**, así que la obligación ODbL no estaba en ningún fichero.
**Medido (`128-P2`): de 8 repos de ruteo, 7 nombran el extracto y 1 nombra su licencia.**

**Montaje:**
1. **Repo → extracto.** `grep -iE 'OpenStreetMap|OSM|Geofabrik|planet\.osm|GTFS|Nominatim'` sobre
   `README.md` y `docs/`. **7 de 7 lo dicen.** Es el eslabón que sí está documentado.
2. **Extracto → concesión.** Aquí se rompe la cadena: sólo `valhalla/valhalla` nombra **ODbL** y
   `openstreetmap.org/copyright`. **Para los otros 6, la concesión se resuelve por el extracto, no
   por el repo:** OSM planet y Geofabrik ⇒ **ODbL-1.0**; cada *feed* GTFS ⇒ **su propia licencia**
   (y para eso existe `Traewelling/transitous-licenses`, **CC0**, que es el inventario ya hecho).
3. **Entregable.** Dos tablas en el pliego: `repo → licencia de CÓDIGO` (inventario A) y
   `repo → extracto → licencia de DATOS + obligaciones §4.2/§4.3` (inventario B).
4. **Puente concreto y verificado:** `MobilityData/mobility-database-catalogs` (**Apache-2.0**) da el
   catálogo de *feeds*; `Traewelling/transitous-licenses` (**CC0**) da la licencia de cada uno.
   **Los dos permisivos, los dos leídos.**

🔑 **La obligación no está ausente del ecosistema: está ausente del repositorio que la hereda.** Un
itinerario servido a un cliente es una *Produced Work* de la ODbL aunque ningún README lo diga.

### 🧪 Receta P128-3 — montar el etiquetado de procedencia para APAC primero, y reutilizarlo en la UE

**Problema:** todo plan de cumplimiento sectorial empieza por el AI Act europeo. **Medido: lo que
obliga hoy en APAC es TÉCNICO y ya está vencido en tres países; lo europeo vencido es REDACCIONAL.**

**Montaje, por orden de vencimiento:**
1. **Metadato embebido en el artefacto** (China CAC, desde 1 sep 2025 — **la más antigua y la más
   exigente**): C2PA/XMP en toda imagen, audio o vídeo generado de una ficha de hotel o destino.
   **Es trabajo de *pipeline* de medios, no de modelo.**
2. **Etiqueta visible** (China; **Corea desde 22 ene 2026**; **India desde 20 feb 2026**): marca en
   superficie, y en Corea **divulgación explícita** cuando el medio sea difícil de distinguir del
   real. 🔴 **Las tres jurisdicciones piden la etiqueta en el ARTEFACTO: un banner de página no
   cumple.**
3. **Frase de divulgación conversacional** (UE art. 50, desde 2 ago 2026): declarar al viajero que
   habla con una IA. **Redacción + un *flag* en el orquestador.**
4. **Trazabilidad de precio** (North America, órdenes 6(b) de la FTC, 45 días): registro de **qué
   señales entraron en qué precio**, retenido y reconstruible. **No es etiquetado: es *logging* y
   retención**, y es el único entregable de los cuatro que hay que diseñar en el motor de precios.
5. **Lo ORGANIZATIVO (rol, expediente, supervisión) se aplaza:** anexo III al **2 dic 2027**,
   anexo I al **2 ago 2028**, *sandboxes* al **2 ago 2027** (**`Reglamento (UE) 2026/1744`**).

🔑 **Orden correcto: ingeniería de medios (APAC) → redacción (UE) → *logging* de precio (NA) →
gobierno (UE 2027-28).** **Empezar por el final es lo que hace la prensa sectorial.**
🔴 **El `Reglamento (UE) 2026/1744` también modifica el `2018/1139` de aviación civil** — ningún
análisis de viaje lo señaló y es lo que más pesa en un pliego aéreo.
