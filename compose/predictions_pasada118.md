# Sobre de predicciones — pasada 118 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a `search/repositories`,
ANTES del primer `git ls-remote`, ANTES del primer `git clone` de un repositorio de TERCEROS y ANTES
del primer byte de `raw.githubusercontent.com`.**

🔴 **ORDEN REAL DE ESTA PASADA, DECLARADO:** `add_repo(access:push)` sobre `gmilano/travel-kb`
**primero**, `git clone` del propio `gmilano/travel-kb` **después** — **el mismo orden que la 117**,
y se dice que es el mismo en vez de volver a presentarlo como novedad. **Ni el clon ni el `add_repo`
leen un byte de dominio:** uno acuña credencial de empuje, el otro copia el repositorio de esta misma
KB. **Ninguno es sonda.** Cero búsquedas, cero `search/repositories`, cero `ls-remote`, cero `raw`
antes de esta línea.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `head`, `tail`, `sed -n`, `grep -n`,
`find`, `wc`) el marcador de la 117, el sobre de la 117, `pasada117_p1_corregido.json`,
`pasada114_ruido_resultado.json`, `pasada107_serie_ruido.py`, `pasada117_medida_local.py`, las
cabeceras y colas de los ocho ficheros de contenido y el `rotation.json` de la flota. Se escribió y se
corrió **un** instrumento propio con `python3 -I`: `compose/pasada118_medida_local.py`
(**108-D2**: instrumento PROPIO; el de la 117 se leyó, no se ejecutó). **Leer un artefacto no es
ejecutar una sonda. Cero red antes de este sello.**

---

## 🥇 LO QUE YA ESTÁ MEDIDO AL SELLAR, Y POR ESO NO SE SELLA COMO COTA

La nominación 3 de la 117 pedía re-escribir en sus tablas de origen las ocho filas que `117-P1`
corrigió. **Medirlo no necesita red, así que se midió aquí**, y lo medido **no se convierte en
predicción**: una cota sobre un número que ya está en mi pantalla no es una cota.

> **`118-M1` (medido al sellar, `pasada118_medida_local.py`): el operador de ausencia de la 117
> contaba UNA SOLA GRAFÍA, y la deuda es el DOBLE de la que la 117 publicó.**
> La 117 escribió que `michaelpersonal/trip-optimizer` está declarado *«SIN LICENCIA ⇒ NO IMPORTAR»*
> en **4 filas**. Con el operador ampliado a **siete grafías de ausencia**
> (`sin concesión`, `SIN concesión`, `no resuelve a familia`, `NO IMPORTAR`, `sin licencia`,
> `SIN LICENCIA`, `ninguna concesión`) salen **8 filas** suyas, y **24 coincidencias** sobre los ocho
> slugs, repartidas por **6 de los 8 ficheros de contenido**.
> 🔑 **El operador que DESCUBRE una deuda y el operador que la MIDE tienen que ser el mismo, y en la
> 117 no lo fueron.**

🔴 **Y el control del operador (obligación 140) ya dice que las 24 NO son 24 filas a corregir:** el
tercer sentido del control —una fila cuya celda de **descripción** nombra la ausencia mientras su
celda de **licencia** dice otra cosa— **CASA**. Es `117-D3` reproducido sobre mi propio operador,
antes de tocar un byte. ⇒ **la clasificación de las 24 se publica fila por fila, con fichero y línea,
y la re-escritura es SELECTIVA. Un `sed` sobre las 24 habría estropeado filas correctas.**

---

## Denominadores conocidos AL SELLAR (obligación 133), RE-DERIVADOS aquí (obligación 116)

| Denominador | Valor al sellar | Fuente | ¿respaldo? |
|---|---|---|---|
| Slugs distintos en los 8 ficheros | **1977** (la 117 selló 1974 ⇒ **+3**) | `pasada118_medida_local.py`, `github\.com/<owner>/<repo>` | CORPUS |
| Los mismos en minúsculas | **1972** ⇒ **5 difieren sólo en la caja** (`114-D4`, **quinta** reproducción exacta) | ídem | CORPUS |
| Filas de tabla que citan un slug | **4187** (la 117 selló 4159 ⇒ **+28**) | ídem | CORPUS |
| 🥇 **Filas que citan uno de los 8 slugs de `117-P1` y nombran ausencia** | **24**, en **6 ficheros**; `trip-optimizer` **8** · `gbfs` 3 · `indian-railway-mcp` 3 · `haji-umroh` 2 · `ArduinoIBIS` 2 · `Dive_Service_Management` 2 · `Traveler` 1 · `GIFTs` 1 | ídem — **es el conjunto de `118-P2a`** | CORPUS |
| Serie de patrones | máximo **212**, **197 distintos** ⇒ el siguiente es **`Patrón 213`** | ídem, `Patr.{0,4}n\s+(\d+)`, control **+** (`['212','143']`) y **−** (vacío) | CORPUS |
| Serie de obligaciones | máximo **143** ⇒ la siguiente sería la **144** | ídem | CORPUS |
| Puntero regional en `git show HEAD:intel/market.md` | **562 · 4482 · 9336 · 13692 · 18517** | ídem — **es la cota de `118-P5`** | CORPUS |
| Racha honesta de desfase cero del puntero | **17** | marcador 117 | ARTEFACTO |
| Recuperación de concesión sobre el censo cerrado de ausencias | **8 de 65 = 12,3 %** | marcador 117 (`117-P1`) | ARTEFACTO |
| Repos sin NINGÚN fichero de concesión en 62 rutas | **56 de 65** | marcador 117 | ARTEFACTO |
| Consultas **regionales** con repo nuevo verificado | **0**, **diecisiete pasadas consecutivas** | marcadores 101–117 | ARTEFACTO |
| Consultas **globales** con repo nuevo verificado | **≥ 1** dos pasadas seguidas (116: 3+1; 117: 5+2) | marcadores 116/117 | ARTEFACTO |
| Repositorios abiertos que leen `SSM` | **2**, MIT los dos, mismo autor | marcador 117 (`117-P4`) | ARTEFACTO |
| Repositorios abiertos que leen `ASM` | **0 en 5 agujas** | marcador 117 — **es la tasa base de `118-P6`** | ARTEFACTO |
| Autodeclaraciones de `TelivityAI/otaip` sin auditar | **77 agentes · 27 adaptadores · 3643 tests** | marcador 117 — **es el objeto de `118-P1`** | ARTEFACTO |
| Menciones de `otaip` ya escritas en los 8 ficheros | **71** (19 en `agents/top.md`) | `pasada118_medida_local.py` | CORPUS |

### La serie de ruido, bajo la obligación 143

**Operador anclado en la ETIQUETA SEMÁNTICA** (`Serie de ruido\s+#(\d+)`), **con los dos controles
corridos ANTES de usar el valor** (obligación 140): el positivo devuelve `57` sobre
*«**Serie de ruido #57**. 🔴 El id NO se lee del campo»*; el negativo devuelve **vacío** sobre
*«issue #1758, NAIC #632 y la numeración #238 abandonada»*.

- **43 lecturas etiquetadas, máximo `#57`**, serie `#10 → #57`, huecos antiguos `#25–#28` y `#31`,
  **monótona desde `#32`**.
- 🔴 **Excedente que la MARCA admite de más, declarado como obliga la 143: 195 lecturas**
  (238 de marca contra 43 de etiqueta), **máximo de marca `#1902`**. **Igual que en la 117, al id.**
- ⇒ **EL ID DE ESTA PASADA ES `#58`**, de `max(campo_flota 23, máximo etiquetado 57) + 1`.
  **Verificado: `Serie de ruido #58` aparece 0 veces en los ocho ficheros.**
- 🔴 **El campo de flota dice `travel: 23` y miente por TRIGÉSIMA pasada, siempre POR DEBAJO (34 ids).**

---

## LAS COTAS SELLADAS

### `118-P1` — nominación 1 de la 117: auditar `TelivityAI/otaip` CONTRA SU PROPIA AUTODECLARACIÓN

**El repositorio más consecuente que esta KB ha hallado, y lo único verificado de él es su licencia.**
Su README declara **77 agentes**, **27 adaptadores de distribución** y **3643 tests**.

- **Cota sellada: de los 27 adaptadores declarados, `≥ 20` existen en el árbol de la rama por defecto
  como DIRECTORIO O FICHERO FUENTE con código** (no un `README`, no una entrada de tabla).
  🔴 **Dirección declarada: la cota ACREDITA al repositorio.** La única evidencia previa de esta KB
  sobre alcance autodeclarado es `117-D6` —`wander-agent` dice 66 en GitHub y 75 en su README— es
  decir, **la mayoritaria conocida es «el repositorio se contradice»**; sellar `≥ 20 de 27` es por
  tanto sellar **en contra** de la mayoritaria, y su refutación sería el hallazgo (obligación 142).
- **`118-P1a`:** de los **77 agentes** declarados, se publicará **cuántos existen como fichero fuente**
  y **cuántos de ésos tienen un fichero de test que los nombre**. **Cota: `≥ 50 %` de los agentes que
  existan tienen test que los nombre.** 📌 **Es la mitad que convierte «3643 tests» en un dato o en
  una cifra.**
- **`118-P1b` — canales, en orden, declarados antes de probarlos:** (1) `git clone --depth 1` del
  repositorio de terceros; (2) `gh api repos/{slug}/git/trees/...` —**se espera HTTP 403**, el ámbito
  de esta sesión está atado a sus repositorios (`retail` 89 lo midió)—; (3) `raw` sobre rutas que el
  propio README nombre. 🔴 **Si NINGUNO enumera el árbol entero, `118-P1` se declara NO PUNTUABLE y se
  publica el bloqueo con su código de error, no una impresión.**
- **`118-P1c`:** se leerá `PRODUCTION_DOD.md` si existe y se publicará **qué criterios de aptitud
  declara sin cumplir**. 🔑 **Un repositorio que publica sus propios criterios de no-aptitud es más
  honesto que esta KB con sus propias tablas, y conviene decirlo con la cita delante.**

### `118-P2` — las DOS filas contradictorias sobre `bgyuds72/haji-umroh`, y cuál tiene razón

`repos/foundations.md:3557` dice *«Badge MIT **falso**: la licencia es la de CodeIgniter/BCIT. Sin
concesión del autor»*. `117-P1` lo recuperó como **MIT en `main/license.txt` · 1114 B**.
🔑 **Las dos pueden ser ciertas a la vez, y entonces la pregunta que importa no es QUÉ FAMILIA es,
sino QUIÉN CONCEDE.**

- **Cota sellada: la línea de copyright de `main/license.txt` NO nombra a `bgyuds72`** —es decir,
  **el fichero es un MIT de un TERCERO y la fila vieja tiene razón en lo que importa.**
  **Tasa base:** `117-P1` lo archivó como recuperación permisiva lisa, sin mirar el titular ⇒ **la
  mayoritaria del artefacto más reciente es «MIT y ya está»; se sella en contra de ella.**
- **`118-P2a` — el entregable, no la cota:** las **24** coincidencias se clasifican **fila por fila,
  con fichero y número de línea**, en (a) **obsoleta**, (b) **correcta**, (c) **la ausencia es de OTRO
  repositorio o de OTRA celda** (`117-D3`), y **sólo las (a) se re-escriben**. **Se publicará el
  recuento de las tres clases, incluida la PRECISIÓN de mi propio operador.**
  🔴 **Esto es higiene, no descubrimiento: su tasa base es alta y por obligación 139/142 NO se cobra
  como acierto.** Se mide igual porque *«el lector que llega por búsqueda ve el error»*.
- **`118-P2b`:** tras la re-escritura, **cero filas de tabla de los ocho ficheros declaran ausencia de
  concesión sobre los 8 slugs** salvo las que se publiquen **marcadas como clase (b) o (c) con su
  motivo al lado**. Se comprobará **releyendo el fichero**, con la misma regex, no de palabra
  (`115-D8`).

### `118-P3` — el canal obligado, DECIMOCTAVA pasada

**Cota sellada: las 4 consultas REGIONALES devuelven `0` repositorios nuevos verificados**
(decimoctava consecutiva). **Tasa base 17 de 17 ⇒ margen CERO sobre la mayoritaria ⇒ se declara, por
obligación 139/142, NO PUNTUABLE COMO ACIERTO.** **Se mide igual, y las cuatro regiones se escriben
con lo que devuelvan, porque un hueco declarado es información y el silencio se parece demasiado a la
cobertura.**

- **`118-P3a` — la mitad puntuable:** las consultas **GLOBALES** devuelven **`≥ 1`** repositorio nuevo
  verificado **DEL VERTICAL**. **Mayoritaria: «sí devuelve» (116 y 117) ⇒ se cobra sólo si se cumple;
  un 0 la REFUTA.**
- 🔴 **Un repositorio que llegue por una consulta de viaje pero NO sea de viaje NO cuenta y NO se
  escribe en las tablas: padding con concesión verificada sigue siendo padding** (`retail` 89-P5,
  aplicado por la 116 y por la 117; se vuelve a aplicar aquí).
- **`118-P3b`:** de todo repositorio nuevo se lee la concesión **DEL FICHERO** y se publica **ruta y
  bytes** (`Patrón 173`). 🔴 **El campo `license` de la API se contrasta siempre** (`Patrón 204`).

### `118-P4` — nominación 4 de la 117: la DESCUBRIBILIDAD, convertida en medida

La tendencia nueva de la 117 es que **la descubribilidad está aguas arriba de la integración y de la
licencia**, y hoy es **sólo prensa**. *Pregunta: ¿existe repositorio abierto que genere o valide el
`feed` estructurado que hace citable a un alojamiento pequeño —`schema.org/Hotel`,
`schema.org/LodgingBusiness`, JSON-LD de reserva, `llms.txt`— y bajo qué concesión?*

- **Cota sellada: `≥ 1` repositorio DEL VERTICAL** —que nombre alojamiento, hotel, hostelería o viaje
  **en su propia descripción**— **que genere o valide ese `feed`, con la concesión LEÍDA DEL FICHERO.**
- 🔴 **Lo que NO cuenta, declarado antes de buscar para que la cota no se cumpla sola:** un generador
  de `llms.txt` **genérico**, un validador de `schema.org` **genérico**, una librería de JSON-LD de
  propósito general. **Son abundantes y harían trivial la cota.** 🔑 **La cota pregunta por el
  VERTICAL, y por eso puede salir 0.**

### `118-P5` — el puntero regional y la higiene de `intel/market.md`

**Cota sellada: desfase CERO** contra **`git show HEAD:intel/market.md`** —el fichero ANTES de
tocarlo, no mi propio fichero a medio escribir (`115-D7`)—. **Esperado: `562 · 4482 · 9336 · 13692 ·
18517`. Racha honesta en juego: 17 ⇒ 18.** 📌 **Medido ya al sellar y sale exacto; se vuelve a
verificar en el instrumento, porque medirlo dos veces es el único modo de que la racha signifique
algo.**

- **`118-P5a`:** tras el append, `intel/market.md` tendrá **exactamente UNA** `## Opportunities by
  region`, **cuatro** `###` (North America, EMEA, APAC, LATAM), **cero** `### Global` y **cuatro**
  bloques `#### Añadido pasada 118`, **cada uno bajo su propia región**. **Se LOCALIZARÁ y se
  COMPROBARÁ con la MISMA regex anclada a línea** (`116-D9`). 🔴 **Control ya reproducido al sellar:
  la subcadena `### EMEA` casa `19` veces en este fichero y la cabecera real anclada a línea es `1` —
  la 117 midió 17 sobre el mismo fichero, así que el falso positivo CRECE con cada pasada que escribe
  prosa, exactamente como la 117 predijo.**

### `118-P6` — nominación 6 de la 117: `ASM`, por separado y acotado a un repositorio

`117-P4` halló `SSM` y `MVT` en `felixsastre/typeb-reader`; **`ASM` (el mensaje ad-hoc) no apareció en
ninguna de las cinco agujas.** *Pregunta acotada a UN repositorio y UN directorio: ¿hay gramática de
`ASM` en el árbol de `felixsastre/typeb-reader`?*

- **Cota sellada: NO la hay** —el árbol no contiene fichero de gramática ni analizador de `ASM`.
  **Tasa base: 0 de 5 agujas en la 117 ⇒ la mayoritaria es «no está»**, y se sella CON ella porque
  **la salida interesante es la refutación**: si está, el hueco que esta KB lleva seis pasadas
  nombrando **ya estaba cerrado** y lo estaba en MIT.
- **`118-P6a`:** se publicará **la lista literal de tipos de mensaje que el árbol sí implementa**, con
  ruta. 🔑 **Un hueco con la lista de lo que hay al lado es un presupuesto; sin ella es un adjetivo.**

---

## Lo que esta pasada NO promete (declarado, no prometido)

- **Nominación 2 de la 117 (el canal `package.json` sobre los 1977 slugs, agrupado por lenguaje):
  NO se intenta.** Son ~4000 rutas y una llamada de metadatos por slug; **no cabe en una pasada que
  además audita un repositorio entero.** 🔑 **Decir «no cabe» es más barato que publicar un barrido a
  medias y llamarlo censo.**
- **Nominación 5 de la 117 (estrato `wallet`, 0 de 17): SÉPTIMA pasada sin medir.** Sigue siendo la
  mejor nominación sin tocar. **Declarada, no prometida.**
- **Nominación 7 (ceguera de la API sobre los 236 de `99-M3`): VIGESIMOSEGUNDA pasada sin medir.**
- **No se estrena obligación 144.** La 143 cubre el anclaje de todo operador de recuento y `118-M1`
  es **una aplicación suya a una GRAFÍA**, no una regla nueva. 🔑 **Numerar una obligación por
  ceremonia infla la serie que da autoridad a las demás.**
- 🔴 **`*.europa.eu` (DECIMOQUINTA pasada), `camara.leg.br`, `senado.leg.br` y
  `www.phocuswright.com`: bloqueo de ENTORNO, no de código. Decisión del dueño.**
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA SEXTA pasada sin concesión.** Decenas
  de miles de filas bajo ninguna concesión. **Bloqueo nombrado, decisión del dueño.**

**Este sello NO será anotado.** `git diff` sobre `compose/predictions_pasada118.md` entre su commit y
el commit de contenido debe salir **vacío**, y se verificará con `pasada118_puerta.py` antes del
marcador.
