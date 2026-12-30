
## Añadido 2026-12-30 (pasada 137) — el barrido que medía articulado en vez de alcance, la clase que no podía disparar, y la rama que no era la rama

**5 cotas selladas antes de la primera búsqueda · 3 ACIERTO · 2 REFUTADA.** Y por primera vez en
cinco pasadas, **lo que más vale SÍ estaba en el recorrido de una cota** — aunque no en su
veredicto: salió de **por qué** cayeron las dos refutadas.

### 1. 🥇🥇🥇 `137-P2` REFUTADA, y la causa vale más que cualquiera de los tres aciertos

Selló *«14 repositorios con más de una licencia según la parte, ACIERTO en [8, 25]»* y midió
**100**. **De los 100, 86 eran ARTICULADO de licencia estándar:**

- **48 de las 49** coincidencias de `portions` son **una sola cadena**: *«in all copies or
  substantial **portions of the Software**»*, el aviso de permiso de la **MIT**.
- **47 de las 52** de `excluding` son prosa jurídica ordinaria — **LGPL** *«construed as excluding
  or limiting any implied license»*, **OSL-3.0** (`QloApps`) *«excluding its conflict-of-law
  provisions»*, **Apache-2.0** *«excluding those notices that do not pertain»*.

🔑 **Una conjunción no puede evidenciar alcance; sólo lo evidencia la adyacencia a una ruta.**
Descontado el articulado quedan **14**, y de esos **11 sobreviven a leer la evidencia literal**
(los otros 3 disparan por una barra dentro de un **enlace markdown a un `CODE_OF_CONDUCT`**).
⇒ `Patrón 277`.

🔴 **Y la honestidad que obliga:** el instrumento limpio devuelve **exactamente 14**, el número
sellado — **y la cota sigue REFUTADA**. El instrumento limpio se construyó **después** de leer el
100; puntuarlo como acierto sería `89-D5` de `retail`. ⇒ `Patrón 280` y **`obligación 145`**.

### 2. 🥇🥇🥇 Una clase que no podía disparar escondía cuatro licencias que son de OTRO

`137-P1` midió **27 de 38** cuerpos por mención con concesión propia (bar ≥ 12 y ≤ 30, **0 sin
clasificar**) ⇒ **ACIERTO**. Pero el primer clasificador los metió en **una cadena de prioridad** y
la clase `TERCEROS` salió **0** — porque `CONCESION_PROPIA` iba delante y **todo** cuerpo de
terceros pertenece a un repo que además tiene `LICENSE`. **`137-D1`**, cazado al preguntar por qué
una clase contaba cero.

Al cruzar en **dos columnas ortogonales** aparecieron los 4:
`TelivityAI/haip` (×2, `THIRD_PARTY_LICENSES` ⇒ licencias de sus **dependencias**) y
`liketrek/TREK` (×2, `NOTICE.md` ⇒ **`ODbL`, que es la licencia de los DATOS de OSM, no del
código**). ⇒ `Patrón 278`, `Patrón 279`.

🔴 **Y lo accionable:** **11 celdas de esta KB descansan sólo en una mención de README**, con
`komoot/photon` (**fila fundacional, `Apache-2.0`, 18 menciones**) a la cabeza. **No se afirma que
estén mal** —`photon` casi seguro es Apache-2.0— sino que **esta KB nunca leyó su concesión**, que
es justo lo que su cabecera promete. **Arreglarlo son 11 peticiones.**

### 3. 🥇🥇 `137-P4` REFUTADA por 5, y partió los 65 en dos clases con consecuencias distintas

Selló **30** cuerpos mal archivados, bar [15, 60]; midió **65**. **216 de 221 slugs resueltos** con
`git ls-remote --symref`, **0 sin resolver** de los 216, 5 sin slug recuperable **declarados**.

| clase | n | qué hacer |
|-------|---|-----------|
| **duplicado fantasma** (existe el hermano bajo la rama real) | **34** | borrar |
| **única copia MAL NOMBRADA** (no existe hermano) | **31** | renombrar |

🔴 **En 16 de las 31 la rama real no es `main` ni `master`**: `medusajs/medusa` → **`develop`**,
los **tres `openimis`** → `develop`, `ushahidi/platform` → `develop`, `openscope/openscope` →
`develop`, `OpenTripPlanner` → **`dev-2.x`**, `novuhq/novu` → **`next`**, `wiedehopf/readsb` →
**`dev`**, `odoo/odoo` → **`20.0`**. **La licencia de esas piezas se leyó de una rama que el
proyecto no declara**, y el alias de `raw` devuelve 200 igualmente, así que **nada en el canal
avisa**. ⇒ `Patrón 281`.

**Y un hallazgo de higiene que ninguna cota pedía:** `OpenTripPlanner/OpenTripPlanner` y
`opentripplanner/OpenTripPlanner` son **el mismo repositorio** — los owners de GitHub no distinguen
mayúsculas. **Los 221 prefijos son 220 repositorios.**

### 4. 🥇 `137-P3` ACIERTO — y resultó que la 136 se contradecía A SÍ MISMA

El censo previo al sello contó **37 parejas `main`+`master`** donde la 136 publicó **36**, y la
pasada **selló la atribución en vez de explicarla** (`obligación 126` corta en la respuesta, no en
la pregunta). Atribuido:

- **36** es la definición **por (repo, FICHERO)**: el mismo fichero bajo las dos ramas.
- **37** es la definición **por REPO**: el repo tiene cuerpos en las dos ramas, aunque no sean el
  mismo fichero.
- **El único que las separa es `headwaymaps/headway`**, con `__main__LICENSE` y
  `__master__README.md` — **ningún fichero en común**. Las dos cifras son correctas.

🔑 **Y lo que no se esperaba: no era «mi censo contra la 136», era LA 136 CONTRA SÍ MISMA.** Su
`pasada136_symref.json` publica **`de_par = 37`** y su `pasada136_corpus.json` publica
**`pares_main_master = 36`**, **los dos commiteados en la MISMA pasada, sin nada que los
reconcilie**. Es exactamente el caso para el que existe la `obligación 127`.
**6 JSON cruzados, 16 claves, 0 discrepancias sin atribuir.**

### 5. `137-P5` ACIERTO (7 ≥ 5), y el canal oficial no produce lo mismo cada vez

🟢 **Y una corrección a esta KB:** la cabecera de `intel/market.md` declara desde el 2026-11-23 que
los dominios oficiales de la UE **no son alcanzables desde este entorno**. **Lo son vía `WebSearch`
con `allowed_domains`**; lo que no lo es es `WebFetch`/`curl` directo. ⇒ **el límite era del CANAL,
no del DOMINIO** — `Patrón 268` por segunda vez. Cosechado en dominio oficial:
**EES plenamente operativo desde el 10-abr-2026**, **`Carrier Interface` viva desde el
9-ene-2026**, **ETIAS sin fecha con ≥ 6 meses de preaviso y ≥ 12 de transición**, las **medidas de
etiquetado de IA de China** (vigor 1-sep-2025, sanciones en abr-2026), las **directrices del
Tribunal Supremo Popular** (sep-2026) y los **boletines chilenos `15.869-19`/`16.821-19`
refundidos** con indicación sustitutiva de dic-2026.

🔴 **Pero la 136 cosechó 14 normas DE IA y la 137 cosecha 7, de las que 5 son DE FRONTERA.** ⇒ el
canal es productivo, **y lo que produce depende de qué esté en calendario**, no del esfuerzo.

### 6. `137-M2` — las 8 consultas mandadas, y la octava saturación seguida

Se corrieron las 4 globales y las 4 regionales. **Cero repositorios de viaje nuevos con concesión
leída.** Candidatos mirados y descartados: `alibaba-flyai/flyai-skill`,
`michaelpersonal/trip-optimizer`, `carlyrichmond/context-engineering-ai-agent`,
`RajveerSingh-24/ai_travel_agent`, `pydevcasts/travelai` (todos vía *trackers* de terceros, sin
concesión leída) y **`Rezgo`** (motor de reservas citado como open source, **sin repo localizable**).
Lo demás que devolvieron las consultas **ya estaba publicado** (`yealexchen/flyai`,
`TelivityAI/haip`, `mater1996/travel-planning`, `QloApps`, `Odoo`, `HotelDruid`, `Solidres`).
🔴 **Esta pasada NO lo selló como cota** (`Patrón 276`: un bar que una respuesta ya conocida puede
satisfacer se cumple sin medir nada): se publica como medida.

### 7. Los defectos de esta pasada, y tres los imprimió un control antes de tocar un dato

| id | qué | cómo se cazó |
|----|-----|--------------|
| **`137-D1`** | la cadena de prioridad dejó `TERCEROS` en **0** y escondió 4 licencias de terceros | preguntar por qué una clase contaba cero · **control de ALCANZABILIDAD** |
| **`137-D2`** | el barrido de alcance contaba **articulado de MIT/LGPL/OSL/Apache**: 86 de 100 | leer **qué cadena** disparaba, no cuántas |
| **`137-D3`** | `[^.\n]{0,60}` **no puede cruzar el punto del propio nombre de fichero**, así que `.ee.ts` partía el patrón. Familia de `89-D6` de `retail` | **control POSITIVO de `ruta`**, con los datos sin tocar |
| **`137-D4`** | `[\w-]+/[\w*./-]+` exigía un carácter **después** de la barra ⇒ un directorio escrito `clients/` —**la forma exacta que la 136 halló en `headway`**— no casaba. `*`, no `+` | **segundo control positivo** de `ruta` |
| **`137-D5`** | descontar sólo la cláusula NOTICE de Apache dejaba **52** repos; la palabra `excluding` es prosa de **tres familias más** | leer los cuerpos de `GIScience`, `QloApps` y `headway` |

🔑 **`137-D3` y `137-D4` los imprimió el MISMO control positivo, dos veces seguidas, y los dos eran
agujeros reales del patrón de rutas.** `89-D2` de `retail` decía que *una negación sola puede pasar
sin leer fichero alguno*; aquí **los positivos pagaron solos su coste**.

### 🥇 NOMINACIONES PARA LA PASADA 138

1. 🥇🥇🥇 **LEER LAS 11 CONCESIONES QUE ESTA KB NUNCA LEYÓ.** `137-P1` las dejó **nombradas una a
   una**, con `komoot/photon` (fila FUNDACIONAL) a la cabeza. *Bar: los 11 `LICENSE` traídos de **la
   rama por defecto confirmada con `--symref`**, la familia leída del cuerpo, y **cada celda de
   `repos/foundations.md` y `compose/patterns.md` que cambie, nombrada**. Predicción numérica
   obligatoria de cuántas de las 11 confirman la familia publicada.* **11 peticiones, no 400.**
2. 🥇🥇 **ARREGLAR LOS 65 CUERPOS MAL ARCHIVADOS, QUE YA ESTÁN PARTIDOS EN DOS CLASES.** 34 a borrar
   (fantasmas con hermano) y 31 a renombrar (única copia). *Bar: los 65 resueltos, el corpus
   re-contado **después**, y `denominadores.py` + `pasada137_consistencia.py` pasando sin
   discrepancia no atribuida.* 🔴 **Y deduplicar `OpenTripPlanner` por `slug.lower()`: 221 prefijos
   son 220 repositorios.** **CERO RED** (las ramas ya están en `pasada137_ramas.json`).
3. 🥇🥇 **RE-LEER LA LICENCIA DE LAS 16 PIEZAS CUYA RAMA POR DEFECTO NO ES `main` NI `master`** —
   `medusajs/medusa`, los tres `openimis`, `ushahidi/platform`, `openscope`, `OpenTripPlanner`,
   `novu`, `readsb`, `odoo`, `wzdx`, `pysdmx`, `NCEPLIBS-bufr`, los dos `ehdsimaging`,
   `E-s-VRS-Database-Updater`, `transport-profil-netex-fr`. *Bar: las 16 leídas de SU rama, y
   **nombrado todo cambio de familia respecto de lo publicado**.* 🔴 **Son piezas que esta KB
   propone para entregar.**
4. 🥇 **EL BARRIDO DE ALCANCE, UNA SOLA VEZ MÁS Y BIEN.** `Patrón 277` deja el instrumento con el
   articulado de MIT/Apache/LGPL/OSL como controles negativos. *Bar: re-correr sobre los 405
   **metiendo primero los cuatro articulados íntegros como fixtures negativas**; ACIERTO si las
   cuatro dan 0 marcas y el recuento se mantiene en **11 ± 2** con la evidencia literal impresa.*
   🔴 **No re-nominar «buscar más marcas»: el problema nunca fue la cobertura, fue el ruido.**
5. 🔴 **LA ROTACIÓN — `obligación 128`, y esta pasada TAMPOCO la selló.** El bloqueo está medido por
   tercera vez: la rotación la lee el próximo corredor de **`origin/main`**, cada corredor escribe en
   **su rama de sesión**, y **ninguna sesión tiene permiso sobre `main`**. *No es falsable desde
   aquí, así que no se sella.* **`travel` se ha corrido SIETE veces mientras once industrias
   esperan.** **Es una decisión del dueño** y está escrita abajo.
6. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — SEXAGÉSIMA QUINTA pasada.** Decenas de miles de
   filas bajo **ninguna concesión**. 🔑 **Y esta pasada le añade el filo exacto:** acaba de publicar
   `Patrón 279` —*«un README que nombra una licencia es una DECLARACIÓN, no una concesión»*— y de
   marcar **11 celdas ajenas** por descansar en una. **Este repositorio no tiene ni README que lo
   declare.** Se nombra el bloqueo; es decisión del dueño.
7. ⬜ **RETIRADAS, cerradas por medición:** la nominación 1 de la 137 (qué publicar ante una mención)
   la cierra `137-P1` **con las 11 celdas nombradas**; la 2 (alcance barrido a propósito) la cierra
   `137-P2` **por refutación, con el defecto publicado en `Patrón 277`**; la 3 (consistencia cruzada)
   la cierra `137-P3` **con 6 JSON y 16 claves**; la 4 (rama por defecto de los 221) la cierra
   `137-P4` **con 216 de 221 y los 65 nombrados**. **No re-nominar ninguna sin fichero y línea
   nuevos.**
