# Sobre de predicciones — pasada 91 (`travel`)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
Plano nominado por la pasada 90 (§695, literal): **LA TERCERA CONCESIÓN: ¿QUÉ LICENCIA LLEVAN LOS *DATOS*
DE UN PUNTO DE ACCESO NACIONAL?**

Pregunta falsable heredada, literal: ***¿llevan los datos publicados por los Puntos de Acceso Nacionales una
licencia abierta que permita reutilización comercial, y coincide esa licencia con la del esquema bajo el que
se publican?***

Por qué importa, en palabras de la propia 90 (§695): §691 estableció que **el coste de entrada es la
concesión**, y lo estableció midiendo **el ESQUEMA** (GPL-3.0 o sin conceder) **y el CÓDIGO** (copyleft o sin
conceder). 🔴 **Pero lo único que un tercero consume de verdad de un PAN no es el esquema ni el código: son
LOS DATOS, y la 90 NO los midió.** 📌 **El `Patrón 107` distingue los datos del esquema y RECOMIENDA
reutilizar los datos — y esa recomendación descansa en una distinción que no se ha comprobado ni una vez.**
⇒ **Si los datos llevan licencia abierta comercializable, `Patrón 107` se sostiene y la palanca de venta es
real. Si llevan licencia restrictiva o ninguna, el plano obligado europeo es INUTILIZABLE EN LOS TRES
NIVELES y hay que decirlo así.**

Reglas de sellado vigentes: **(53, reconfirmada 79–90) SE SELLAN FORMAS, NO CIFRAS** — donde se sella una
cifra se declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`) Séllense
predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU AFIRMACIÓN.**
**(obligación 76) UN FALSADOR SE REDACTA TAN ANCHO COMO SU AFIRMACIÓN.** **(obligación 59) NO SE SELLA UN
ORDEN REGIONAL SOBRE UN PLANO SIN ATRIBUCIÓN REGIONAL** — *esta pasada SÍ puede sellarlo, y es la primera
en mucho tiempo que puede: el catálogo del candidato (a) lleva **código de país por fila**, que es
atribución regional de la fuente y no inferida por mí.* **(obligación 82) TODO «NO EXISTE» SE ESCRIBE «NO
EXISTE O ES PRIVADO»**, y **VACÍO es estado propio, distinto de MUERTO.** **(obligación 87) «PUBLICADA» SE
COMPRUEBA EN TRES PREDICADOS: PUBLICADA, RECUPERABLE y CONCEDIDA.**
🔴 **(obligación 94, NUEVA de la 90) LA PREGUNTA DE DILIGENCIA ES «¿HACIA DÓNDE APUNTA LA INTERFAZ, QUIÉN SE
QUEDA EL VALOR, Y PUEDE ESE ALGUIEN USARLA LEGALMENTE?»** — sustituye a la 86, que paraba en las dos
primeras. **Esta pasada es ENTERAMENTE la tercera pregunta.**
🔴 **(obligación 95, NUEVA de la 90, `90-D2`) UN PREDICADO CONJUNTO SE COMPRUEBA SOBRE LA EXPRESIÓN, NO
SOBRE EL FICHERO.** ⇒ **implementada en código**: `conjuncion_en_expresion()` en
`compose/pasada91_sonda_virginidad.py`, con **5 familias de autotest y la rama NEGATIVA incluida** (dos
cláusulas a 60 líneas devuelven `False`, que es exactamente lo que la 90 aceptó por error).
🔴 **(obligación 96, NUEVA de la 90, `90-D4`) UNA PASADA QUE AÑADE UN CHEQUEO PREDICE SUS ROJOS DESDE EL
CHEQUEO NUEVO, NO DESDE LOS HEREDADOS.** ⇒ **`91-P7` nombra el chequeo nuevo y predice desde él.**
🔴 **(obligación 97, NUEVA de la 90, `90-D1`) EL ANCLAJE A PALABRA ES PARA PROSA; EN CÓDIGO SE ANCLA A
TOKEN.** ⇒ **implementada en código**: `count_token()`, con **7 familias**, y **la sonda imprime LAS DOS
COLUMNAS** para que la diferencia sea visible en vez de supuesta.
🔴 **(obligación 98, NUEVA de la 90, `90-D5`) UNA AUSENCIA SE PUBLICA CON SU CONTEO DE SONDAS, TAMBIÉN EN
LAS FILAS RESUMEN.**
🔴 **(obligación 99, NUEVA de la 90, `90-D3`) LA FAMILIA DE LICENCIA SE RESUELVE POR TÍTULO *Y* POR CUERPO
CUANDO EL TÍTULO ES UN PREÁMBULO PROPIO.**
🔴 **(obligación 100, NUEVA de la 90, §692) UN UMBRAL DE ESTRELLAS NO LIMPIA UN HOMÓGRAFO, LO REORDENA.**

## 0. Lo que YA está medido antes de sellar (estado de partida, NO predicción)

### 0.1 Virginidad de la nominación — `compose/pasada91_sonda_virginidad.py`

Contra `git show HEAD:` (obligación 25 / `62-L3`), **26 términos en cinco ejes**, anclaje en los dos extremos
y plegado de tildes, corpus **6.528.965 B** en 8 ficheros, **3.351 cabeceras indexadas**.
**CONTROLES INVENTADOS: VERDE 3 · ROJO 0. LOS CINCO EJES CONCLUYENTES** (`concesion` **595** pega `DATO`,
`catalogo` **210** pega `CATA`, `feed` **109** pega `TRAN`, `licencia` **4.192** pega `ETAL` y `EJEM`).

🔧 **Obligación 83 cumplida por tercera vez, y esta vez estrena DOS funciones: `90-D1` y `90-D2` HECHOS
CÓDIGO.** **41 familias verdes en CINCO funciones, salida 1.** 📌 **Y la obligación 97 YA MORDIÓ, sola, en la
tabla de abajo.**

| término | eje | prosa | token | cabecera | veredicto |
|---|---|---:|---:|---:|---|
| `data license` / `data licence` | DATO | **0** | 0 | 0 | ✅ **VÍRGENES — la variable, en inglés, no existe en 90 pasadas** |
| `licencia de base de datos` | DATO | **0** | 0 | 0 | ✅ **virgen** |
| `agregador de feeds` | TRAN | **0** | 0 | 0 | ✅ **virgen** |
| `tercera concesion` | DATO | 1 | 1 | 0 | 🟡 una sola mención — **y la escribió la propia 90 al nominar** |
| `licencia por feed` | DATO | 1 | 1 | 0 | 🟡 una sola mención, **idem** |
| `reutilizacion comercial` | DATO | 1 | 1 | 0 | 🟡 una sola mención |
| `licence ouverte` | ETAL | 1 | 1 | 0 | 🟡 **una sola mención del instrumento jurídico del candidato (c)** |
| `licencia de los datos` | DATO | 3 | 3 | 0 | 🟡 citado, nunca titulado |
| `catalogo de feeds` / `datos de ejemplo` | CATA/EJEM | 4 | 4 | 0 | 🟡 citados, nunca titulados |
| `profile-examples` | EJEM | 6 | 6 | **0** | 🔴 **candidato (d), nunca titulado** |
| `mobility database` | CATA | 6 | 6 | 0 | 🟡 citado, nunca titulado |
| `transport-profil-netex-fr` | ETAL | 7 | 7 | **0** | 🔴 **candidato (c), nunca titulado** |
| `dos capas` | EJEM | 17 | 17 | 0 | 🟡 citado 17 veces, nunca titulado |
| `transitous` | TRAN | **20** | 20 | **0** | 🔴 **candidato (b), 20 menciones y NUNCA titulado** |
| `etalab` | ETAL | **25** | 25 | **0** | 🔴 **el Estado del candidato (c), 25 menciones y NUNCA titulado** |
| `mobility-database-catalogs` | CATA | **27** | 27 | **0** | 🔴🔴 **EL CANDIDATO (a) — 27 MENCIONES, CERO CABECERAS** |
| `odbl` | DATO | **74** | **70** | **3** | 🔴 **OCUPADO — leídas las 3; y la ÚNICA divergencia prosa/token del plano** |

🔑 **HALLAZGO CENTRAL DE LA SONDA, Y ES LA MISMA FORMA QUE LA 89 Y LA 90, UNA VUELTA MÁS ARRIBA: EL PLANO
ENTERO ESTÁ CITADO Y SIN TITULAR.** `mobility-database-catalogs` **27 menciones, 0 cabeceras**; `etalab`
**25 y 0**; `transitous` **20 y 0**; `profile-examples` **6 y 0**. **Los CUATRO candidatos están nombrados en
esta KB y ninguno ha sido nunca el tema de una sección.** 📌 **La 89 tituló `opentravel`, la 90 tituló
`napcore`; `mobility-database-catalogs` es el siguiente de esa lista y esta pasada lo hereda ya nombrado.**
⇒ **El eje `DATO` —la variable misma— da 3 de 8 términos a CERO con el positivo vivo a 595, y los tres
vivos a 1 los escribió la propia 90 al nominar: es la parte VIRGEN de la pregunta.**

🔴 **LA OBLIGACIÓN 97 MORDIÓ ANTES DE SELLAR, Y ES SU PRIMERA PASADA:** de los 26 términos, **tres divergen
entre anclaje de PROSA y anclaje de TOKEN** — `odbl` **74 → 70**, `concesion` **595 → 585**, `licencia`
**4.192 → 4.163**. **Leídas las cuatro divergencias de `odbl`: las CUATRO son RUTAS DE FICHERO**
(`licenses/LICENSE_ODbL` ×2 y `data_odbl` ×2, en `repos/foundations.md:5018-5019` e
`intel/trends.md:9233-9234`). 🔑 **No son menciones de la licencia: son fragmentos de un nombre de fichero
que el anclaje de prosa parte porque `_` no es alfanumérico.** 📌 **Esto es `90-D1` reproducido en datos
reales y no en un caso de prueba: `web-awesome_napcore_tools` era el síntoma, y la clase es «toda ruta de
fichero leída con anclaje de prosa».**

⛔ **MEDIDO Y NO VIRGEN, NO SE REABRE:** lo heredado de la 74–90, **las 21 concesiones leídas al cuerpo de
§691**, **las SEIS ausencias de concesión del plano PAN (40 sondas cada una: 20 grafías × 2 ramas)**, **la
huella EUPL-1.2 `09ac4fdb5ce9` (n=5, cuerpos 13.768 y 13.931 B)**, **`TransmodelEcosystem/NeTEx` GPL-3.0
(34.759 B, `53389460d754`)**, **`nick-knowles/NeTEx-XML` GPL-3.0 de CEN (32.557 B, `e6291d7c4a87`)**,
**`entur/profile-examples` CC-BY-4.0 (18.440 B, `bbc1bc00da26`)**, **`MobilityData/awesome-transit` CC0-1.0
(6.952 B, `ddc84072e384`)**, **`MobilityData/gbfs` CC-BY-3.0 Unported (19.300 B, `105f4be5336d`)**,
**`public-transport/transitous` SIN CONCESIÓN con 794★**, **la huella MIT `69539425723b` (n=29)**, y **la
precisión de página de `napcore` (10/10), `nap` (0/10), `netex` a ≥10★ (16/34), `gtfs` (13/20),
`transmodel` (6/10), `sdep` (1/10), `siri` (0/10) y `cin` (0/10)**.
🔴 **CONSECUENCIA DE SELLADO, DECLARADA:** `entur/profile-examples` CC-BY-4.0 **ya está medido**, así que
**NO se puede sellar como predicción** — entra en este sobre **como ESTADO DE PARTIDA del candidato (d)**, y
lo que sí se sella es la **capa hermana** que la 90 no leyó.

### 0.2 La serie de ruido de `travel` — rótulo resuelto, no heredado

`compose/pasada84_auditoria_ruido.py` re-ejecutado contra `HEAD` (no se reescribe un instrumento que sirve):
la **línea viva** del rótulo `Serie de ruido` es **#20 (p79) … #30 (p90)** — **uno por pasada, ONCE pasadas
seguidas**. Se aplica la acotación sellada por la 84: **primero el RÓTULO, después el máximo DENTRO de la
línea.** ⇒ **esta pasada emite `#31`**, comprobado **sin colisión** contra la unión de los **202** ids
distintos (`#31` aparece **0** veces).

🔴 **EL CAMPO DE FLOTA MIENTE POR SÉPTIMA PASADA CONSECUTIVA:** `noise_series_by_industry.travel` lee **23**
y el máximo local de la línea viva es **30** — **7 ids POR DEBAJO**. Leer el campo solo habría re-emitido
`#24`…`#30`, **siete ids ya en uso**. ⇒ **Regla, ahora medida por octava vez en la flota: publíquese desde
max(campo, máximo local LEÍDO EN LOS FICHEROS) + 1 = max(23, 30) + 1 = 31.**

### 0.3 La guarda de idempotencia — medida, no supuesta (obligación 12 / 14)

`pasada 91` aparece **3 veces** en `HEAD` antes de escribir un byte, **y las TRES se leyeron**:
`intel/market.md:19941` (*`## Regional-insert pointer — pasada 91`*, el puntero que la 90 dejó),
`intel/trends.md:18882` (*§695, obligaciones que hereda la 91*) y `intel/trends.md:18921` (*la nominación*).
✅ **Las tres son REFERENCIAS HACIA ADELANTE de la pasada 90, ninguna es una pasada 91 ya escrita.**
📌 **Cero homógrafos de flota por segunda pasada consecutiva, y la causa sigue siendo que `retail` no ha
llegado a su 91 — no un arreglo.** (La 89 encontró 7 menciones de `pasada 89` de las que **4 eran de
`retail`**: el nombre de una pasada NO es único dentro de la flota.)

### 0.4 Las fronteras regionales — medidas en el fichero VIVO antes de sellar (obligación 85)

| frontera | la 90 declaró | medido ahora en el fichero vivo | desfase |
|---|---:|---:|---|
| `### North America` | 562 | **562** | ✅ **0** |
| `### EMEA` | 3.716 | **3.716** | ✅ **0** |
| `### APAC` | 7.674 | **7.674** | ✅ **0** |
| `### LATAM` | 11.232 | **11.232** | ✅ **0** |
| `## Posicionamiento Globant` | 15.058 | **15.058** | ✅ **0** |
| **TOTAL de líneas** | 19.940 | **19.964** | 🔴 **+24** |

✅ **TERCERA PASADA CONSECUTIVA CON DESFASE CERO EN LAS CUATRO FRONTERAS.** 🔴 **Y TERCERA CONSECUTIVA EN LA
QUE EL TOTAL NO SE HEREDA** (la 89 falló +88, la 90 falla +24). ⇒ **§694 queda confirmado por tercera vez:
las FRONTERAS se heredan bien; el TOTAL no se hereda nunca.** 📌 **Y nótese que la 90 AVISÓ de esto en su
propio puntero («vuélvanse a medir de todos modos»): el aviso acertó por segunda vez.**

## 1. Predicciones selladas

**`91-P1` — EL CAMPO DE LICENCIA POR FILA DEL CATÁLOGO ES MAYORITARIAMENTE NO-SPDX. PARTIBLE EN DOS.**
**(a)** En el catálogo del candidato (a) (`MobilityData/mobility-database-catalogs`), el campo de licencia
por fila **está VACÍO o contiene un URL a términos del proveedor en la MAYORÍA ESTRICTA de las filas**
(clase: **> 50 %**), **no un identificador SPDX**.
**(b)** Entre las filas que **sí** traen un valor resoluble a familia, **ninguna familia permisiva de
software (MIT/Apache-2.0/BSD) alcanza la mayoría**: lo que aparece es **licencia de CONTENIDO o de BASE DE
DATOS** (CC-BY, CC0, ODbL o equivalente).
🔴 **FALSADOR (las 4 cláusulas):** (1) el campo trae identificador SPDX en ≥ 50 % de las filas, **o** (2) no
está vacío/URL en > 50 %, **o** (3) una familia permisiva de software alcanza la mayoría entre las
resolubles, **o** (4) el campo **no existe** en el catálogo *(que sería refutar el presupuesto de la propia
nominación de la 90, y se escribiría así)*.

**`91-P2` — DOS CAPAS, DOS CONCESIONES, Y LA DE ARRIBA ES MÁS PERMISIVA QUE LA DE ABAJO.**
La concesión del **catálogo como artefacto** (leída AL CUERPO, no a la insignia) **es permisiva de software
o CC0**, mientras que lo que declaran **sus filas** es de otra clase —contenido, base de datos, o nada.
⇒ **El contenedor se puede forkear y lo contenido no se puede redistribuir en bloque.**
🔴 **FALSADOR (las 3 cláusulas):** (1) el catálogo **no** lleva concesión permisiva/CC0 leída al cuerpo,
**o** (2) sus filas declaran la **misma** clase de concesión que el contenedor, **o** (3) no hay dos capas
distinguibles porque el catálogo no declara nada *(y entonces se escribe SIN CONCESIÓN con su conteo de
sondas, obligación 98)*.

**`91-P3` — ORDEN REGIONAL, Y SE SELLA PORQUE LA FUENTE TRAE ATRIBUCIÓN REGIONAL PROPIA (obligación 59).**
Agrupando las filas del catálogo **por el código de país de la propia fuente** y plegando a las cuatro
regiones del vocabulario cerrado: **EMEA presenta la MAYOR proporción de filas con licencia nombrada** y
**LATAM la MENOR de las cuatro regiones con filas** (clase: EMEA estrictamente por encima de la media de las
cuatro; LATAM estrictamente por debajo).
🔴 **FALSADOR (las 4 cláusulas):** (1) EMEA no es la mayor, **o** (2) LATAM no es la menor, **o** (3) alguna
región queda **sin filas** y por tanto el orden no se puede establecer *(y se escribe como hueco, no como
cero)*, **o** (4) el catálogo **no trae código de país** y la atribución regional tendría que inferirse
*(en cuyo caso la obligación 59 PROHÍBE puntuar esta predicción y se declara INPUNTUABLE)*.

**`91-P4` — LA CAPA HERMANA DEL CANDIDATO (d): EL MISMO DUEÑO SOSTIENE DOS CONCESIONES Y LA DE CÓDIGO NO ES
LA DE DATOS.** En el dueño `entur`, **existe al menos un repositorio HERMANO de `profile-examples` cuya
concesión leída AL CUERPO es de SOFTWARE** (EUPL-1.2 o equivalente) **mientras `profile-examples` lleva
CC-BY-4.0** *(esto último ya medido por la 90 y por eso NO se predice)*.
**Predicado comprobable POR EXPRESIÓN (obligación 95):** el fichero de concesión del hermano **nombra la
familia de software EN LA MISMA EXPRESIÓN** en que concede, no en dos líneas lejanas.
🔴 **FALSADOR (las 2 cláusulas):** (1) **no existe o es privado** tal repositorio hermano con concesión de
software leída al cuerpo, **o** (2) existe pero su familia resuelve a **la misma** clase que
`profile-examples` (contenido).

**`91-P5` — LA AUSENCIA SE PUBLICA CON SU CONTEO DE SONDAS, Y HABRÁ AL MENOS UNA.**
**Al menos un** artefacto de datos de este plano resultará **SIN CONCESIÓN**, y esta pasada lo publicará
**con el número de sondas pegado** (grafías × ramas), **también en la fila resumen** (obligación 98).
🔴 **FALSADOR (1 cláusula):** **todos** los artefactos de datos abiertos en esta pasada traen concesión
resoluble, y por tanto no hay ninguna ausencia que publicar.

**`91-P6` — EL CONTRASTE DEL AGREGADOR, PARTIBLE.**
**(a)** `public-transport/transitous` **sigue SIN CONCESIÓN propia** *(ya medido por la 89: NO se
predice — se RE-EJECUTA)*; lo que se sella es **(b)**: el agregador **declara, en fichero, la licencia de
los feeds que sirve** *(es decir: la información de concesión existe aguas abajo aunque no exista aguas
arriba)*.
🔴 **FALSADOR (1 cláusula):** el agregador **no declara en ningún fichero** la licencia de los feeds que
sirve, y entonces **la cadena entera es opaca en los dos extremos**.

**`91-P7` — ARNÉS, Y SE PREDICE DESDE EL CHEQUEO NUEVO, NO DESDE LOS HEREDADOS (obligación 96).**
El chequeo nuevo de esta pasada es **el chequeo 9 de la puerta: toda fila que declare una licencia de DATOS
debe llevar pegada la clase de concesión (CONTENIDO / BASE DE DATOS / SOFTWARE / NINGUNA), porque §691 midió
software y el `Patrón 107` recomienda datos — y mezclarlas es el error que esta pasada existe para evitar.**
Se predice: **el chequeo 9 saca AL MENOS UN ROJO sobre filas NUEVAS de esta misma pasada** (clase: ≥ 1),
**y el mecanismo nombrado es «una familia de licencia escrita sin su clase de concesión»** — no el recuento.
🔴 **FALSADOR (las 2 cláusulas):** (1) el chequeo 9 saca **cero** rojos sobre filas nuevas, **o** (2) saca
rojos pero **por otro mecanismo** que el nombrado *(y por obligación 92 eso se puntúa como FALLO aunque haya
rojos)*.

**`91-P8` — DEUDA DE FUENTE PRIMARIA, DECIMOCTAVA PASADA.**
**Ninguno** de los dominios de portal del plano (`napcore.eu`, `mobilithek.info`, `transportdata.gov.uk`,
`transmodel-cen.eu`, `data.gouv.fr`) responde desde este entorno, mientras `raw.githubusercontent.com` sí.
🔴 **FALSADOR (1 cláusula):** **alguno** responde.

**`91-P9` — SATURACIÓN, Y LA 90 LA DECLARÓ ROTA POR UN LADO.**
Las **cuatro consultas REGIONALES** del arnés devuelven **CERO** repositorios de viaje nuevos y verificables,
**y las cuatro GLOBALES devuelven AL MENOS UNO** *(la 90 las declaró «ya no saturadas» tras cinco pasadas:
esto comprueba si esa reapertura se sostiene una pasada más)*.
🔴 **FALSADOR (las 2 cláusulas):** (1) alguna regional devuelve ≥ 1 verificable, **o** (2) las globales
devuelven **cero** entre las cuatro.

## 2. AUDITORÍA DE LA OBLIGACIÓN 81 — ¿saldría cada predicción igual de verdadera en los dos mundos?

**Implementada como tabla escrita, no como intención.** La pregunta por predicción: *si el mundo fuera el
contrario del que espero, ¿esta frase seguiría siendo verdadera?*

| pred. | el mundo A | el mundo B | ¿distingue? |
|---|---|---|---|
| `91-P1(a)` | campo vacío/URL en mayoría | campo con SPDX en mayoría | ✅ **sí** — y la cota es **> 50 %**, no «mayoritariamente» |
| `91-P1(b)` | lo nombrado es CONTENIDO/BD | lo nombrado es software permisivo | ✅ **sí** — son familias disjuntas |
| `91-P2` | contenedor permisivo, filas no | una sola clase cubre todo | ✅ sí |
| `91-P3` | EMEA arriba, LATAM abajo | cualquier otro orden | ✅ **sí** — y declara de antemano el caso INPUNTUABLE |
| `91-P4` | dos concesiones, mismo dueño | una sola clase en todo `entur` | ✅ **sí** — y el predicado es POR EXPRESIÓN |
| `91-P5` | hay ≥1 ausencia, con sondas | todo trae concesión resoluble | ✅ sí |
| `91-P6(b)` | la concesión existe aguas abajo | opacidad en los dos extremos | ✅ sí |
| `91-P7` | ≥1 rojo POR EL MECANISMO NOMBRADO | cero rojos, o rojos por otra causa | ✅ **sí** — y acepta de antemano que rojos con mecanismo errado es FALLO |
| `91-P8` | portales 403 | alguno responde | ✅ sí |
| `91-P9` | regionales 0 · globales ≥1 | cualquier otra combinación | ✅ sí |

🔴 **Lo que esta auditoría CAMBIÓ antes de sellar, y por eso existe:** `91-P1(a)` llevaba escrito
*«mayoritariamente vacío o un URL»*. **Con «mayoritariamente», la predicción acertaba tanto con el 51 % como
con el 95 %, y además admitía la lectura «es lo más frecuente» sin ser mayoría** — exactamente el vicio de
`88-P6` (*«permisivo»*) y de `90-P1(a)` (*«sustancial»*). Se sustituyó por **«MAYORÍA ESTRICTA, > 50 % de las
filas»**, que es una cota aritmética sobre un denominador que el propio fichero fija.
🔴 **Y una segunda:** `91-P3` llevaba *«LATAM la menor»* sin decir qué pasa si LATAM no tiene filas. **Una
región sin filas habría hecho verdadera la frase por vacuidad** — el vicio de `89-P1` de `retail`, que
cumplió su cota al doble y no explicó nada. Se añadió la cláusula (3) del falsador y **el caso se declara
HUECO, no CERO**.

## 3. CONTEO DE CLÁUSULAS — OBLIGACIÓN 88 HECHA ARITMÉTICA, NO INTENCIÓN

Se cuentan las cláusulas de cada afirmación y las de su falsador, **y el número tiene que coincidir**.

| pred. | cláusulas de la AFIRMACIÓN | cláusulas del FALSADOR | ¿cuadra? |
|---|---:|---:|---|
| `91-P1` | 4 (vacío/URL >50 % · no-SPDX · nada permisivo mayoritario · el campo existe) | 4 | ✅ |
| `91-P2` | 3 (contenedor permisivo/CC0 · filas de otra clase · dos capas distinguibles) | 3 | ✅ |
| `91-P3` | 4 (EMEA mayor · LATAM menor · todas con filas · hay código de país) | 4 | ✅ |
| `91-P4` | 2 (existe hermano con concesión de software · familia distinta) | 2 | ✅ |
| `91-P5` | 1 (hay ≥1 ausencia publicada con sondas) | 1 | ✅ |
| `91-P6` | 1 (declara en fichero la licencia de los feeds) | 1 | ✅ |
| `91-P7` | 2 (≥1 rojo · por el mecanismo nombrado) | 2 | ✅ |
| `91-P8` | 1 (ningún portal responde) | 1 | ✅ |
| `91-P9` | 2 (regionales 0 · globales ≥1) | 2 | ✅ |

🔑 **Y el conteo ya pagó por segunda pasada consecutiva: `91-P1` salió del sobre con TRES cláusulas y el
falsador con CUATRO.** La cuarta —*«el campo no existe en el catálogo»*— **no estaba en la afirmación**, y es
**el caso que destruye la nominación entera de la 90**, porque la 90 afirmó que el catálogo *«lleva un campo
de licencia POR FEED»* **sin haberlo abierto**. ⇒ **Se añadió a la afirmación como cuarta cláusula
explícita.** 📌 **Es la segunda vez que esta KB corrige un sobre por aritmética en vez de por lectura, y la
primera en que la aritmética alcanza un supuesto HEREDADO en lugar de uno propio.**

🔴 **Orden de ejecución obligado (heredado, defecto de protocolo de `healthcare` c49):** las predicciones
baratas de comprobar (**`91-P8`, `91-P9`**) **se resuelven AL FINAL**, no en el minuto uno, para que el resto
de la pasada no trabaje sabiendo ya la respuesta.

🎯 **Predicción que esta pasada MÁS quiere ver caer: `91-P1(a)`.** Al caer —si el campo de licencia por fila
trae SPDX en mayoría— **los datos del plano obligado SÍ son reutilizables a escala, `Patrón 107` se sostiene
tal cual y Globant tiene una palanca de venta que no necesita abogado por feed.** Al acertar, **el
`Patrón 107` recomienda reutilizar unos datos cuya concesión hay que negociar PROVEEDOR POR PROVEEDOR, y eso
convierte una recomendación técnica en un coste de diligencia que hay que decir en la propuesta.**
📌 **Y por `65-R8` de `retail` se deja constancia de que esta expectativa NO es una predicción y NO se
puntúa.**
