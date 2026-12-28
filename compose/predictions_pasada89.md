# Sobre de predicciones — pasada 89 (`travel`)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
Plano nominado por la pasada 88 (§683, literal): **¿ES LA OBLIGACIÓN NECESARIA, O BASTA CON QUE LA
INTERFAZ ESTÉ PUBLICADA? LA PREGUNTA QUE 88 PASADAS HAN DADO POR SUPUESTA.**

Pregunta falsable heredada, literal: ***¿produce una especificación de viaje ARMONIZADA Y PUBLICADA PERO
VOLUNTARIA el mismo tipo y volumen de código abierto que una respaldada por un deber legal de
transmisión?***

Por qué importa, en palabras de la propia 88 (§683): el `Patrón 105` dice que lo que fabrica ecosistema es
**la interfaz publicada**. **Pero las dos confirmaciones de la 88 son obligaciones legales**, luego el
patrón sigue confundido con una variable que esta KB **nunca ha puesto a prueba: que haga falta una
OBLIGACIÓN en absoluto.** La comparación mantiene constantes **ARMONIZACIÓN** y **PUBLICACIÓN** y varía
únicamente la **OBLIGATORIEDAD**.

Reglas de sellado vigentes: **(53, reconfirmada 79–88) SE SELLAN FORMAS, NO CIFRAS** — donde se sella una
cifra se declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`) Séllense
predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU AFIRMACIÓN.**
**(obligación 76) UN FALSADOR SE REDACTA TAN ANCHO COMO SU AFIRMACIÓN.** **(obligación 59) NO SE SELLA UN
ORDEN REGIONAL SOBRE UN PLANO SIN ATRIBUCIÓN REGIONAL.** **(obligación 65) SÉLLESE EL MECANISMO, NO EL
INSTRUMENTO.** **(obligación 75/80) NO SE DIMENSIONA LA OPORTUNIDAD POR EL NÚMERO DE OBLIGADOS, SINO POR EL
NÚMERO DE INTERFACES.**
🔴 **(obligación 81, NUEVA de la 88, `88-D3`) UN CALIFICADOR EN LA AFIRMACIÓN ES TAN PELIGROSO COMO UN
FALSADOR ESTRECHO.** Antes de sellar: *¿esta predicción saldría igual de verdadera en los dos mundos que
quiero distinguir?* **Si sí, no mide nada.** ⇒ **Esta pasada la implementa como AUDITORÍA ESCRITA (§2), no
como buena intención, y por ella se RE-REDACTA `89-P6` quitándole la palabra que hundió a `88-P6`.**
🔴 **(obligación 82) TODA AFIRMACIÓN DE «NO EXISTE» SE ESCRIBE «NO EXISTE O ES PRIVADO»**, y **VACÍO es un
estado propio, distinto de MUERTO.**

## 0. Lo que YA está medido antes de sellar (estado de partida, NO predicción)

### 0.1 Virginidad de la nominación — `compose/pasada89_sonda_virginidad.py`

Contra `git show HEAD:` (obligación 25 / `62-L3`), **38 términos en CUATRO idiomas**, anclaje a palabra en
los dos extremos y plegado de tildes, corpus **6.384.629 B** en 8 ficheros, **3.291 cabeceras indexadas**.
**CONTROLES INVENTADOS: VERDE 3 · ROJO 0. LOS CINCO EJES CONCLUYENTES** (`obligacion` **1.098** pega el eje
`VOLU`, `especificacion` **310** pega `OTAL` y `SEMI`, `ruteo` **42** pega `GTFS`, `licencia` **4.160** pega
`EUPL`).

🔧 **Obligación 83 implementada, que es la nueva de la 88: EL AUTOTEST VA EN LA FUNCIÓN QUE SOSTIENE LAS
CONCLUSIONES, NO SÓLO EN LA MÁS VISIBLE.** La 88 autotesteó `count_word` durante 18 pasadas mientras
`existe()` seguía sin estrenar. Aquí el veredicto que más se lee en la tabla —**«citado, nunca titulado»**—
**no lo sostiene `count_word`: lo sostiene `es_cabecera`**, que la 88 escribía como `l.startswith("#")`.
⇒ **`es_cabecera` lleva SU PROPIA familia de 9 casos y `fold` otra de 4: 23 familias verdes en TRES
funciones, salida 1.**

🔑 **Y EL CONTROL DEL PROPIO ARREGLO SALIÓ NEGATIVO, LO QUE SE DICE EN VEZ DE CALLARSE.** Se midió cuántos
**FALSOS TÍTULOS** admitía el índice de la 88 frente al de la 89: `startswith('#')` = **3.291 líneas**,
`#{1,6}` + espacio = **3.291 líneas**, **diferencia CERO**. ⇒ **El defecto que este arreglo venía a cazar NO
EXISTÍA en este corpus**: no hay en los 8 ficheros ni un `#29` ni un `#!` a principio de línea. 📌 **Se
registra como lo que es —un control que PASA, no un defecto cazado— porque la alternativa es que la próxima
pasada lea el endurecimiento y suponga que arregló algo.** **El autotest de `es_cabecera` sí vale: fija la
semántica para cuando el corpus tenga esa línea.**

| término | eje | prosa | cabecera | veredicto |
|---|---|---:|---:|---|
| `especificación voluntaria`, `voluntary specification`, `adopción voluntaria`, `voluntary adoption`, `de iure` | VOLU | **0** | 0 | ✅ **VÍRGENES — 5 de 8 del eje de la variable** |
| `general transit feed specification` | GTFS | **0** | 0 | ✅ virgen *(el nombre largo; el acrónimo no)* |
| `core vocabularies`, `interoperable europe` | SEMI | **0** | 0 | ✅ virgen |
| `sin obligación legal` | VOLU | 1 | 0 | 🟡 **una sola mención en 89 pasadas** |
| `dcat-ap` | SEMI | 1 | 0 | 🟡 una sola mención |
| `obligatoriedad` | VOLU | **7** | **0** | 🔴 **la variable de esta pasada, citada 7 veces y NUNCA titulada** |
| `copyleft europeo` | EUPL | 8 | 0 | 🟡 citado, nunca titulado |
| `overture` / `overture maps` / `overture maps foundation` | OTAL | 10 / 5 / 2 | 0 | 🟡 citado, nunca titulado |
| `code.europa.eu` | SEMI | 17 | 0 | 🟡 **el canal nuevo que la 88 mandó comprobar, citado y nunca titulado** |
| `semiceu` | SEMI | 41 | 0 | 🟡 citado, nunca titulado |
| **`opentravel`** | OTAL | **79** | **0** | 🔴🔴 **EL TOKEN MÁS CITADO Y NUNCA TITULADO DE ESTA KB** |
| `micromobility` (inglés) | GTFS | 6 | 0 | 🟡 citado, nunca titulado |
| `gtfs-realtime` | GTFS | 34 | 0 | 🟡 citado, nunca titulado |
| `transmodel` / `siri` / `netex` | GTFS | 4 / 11 / 29 | **1** *(la misma)* | 🔴 **OCUPADO — leído: `repos/foundations.md:348`, una ÚNICA cabecera para los tres** |
| `de facto` | VOLU | 23 | **2** | 🔴 **OCUPADO — leídos: `intel/market.md:3124` y `intel/trends.md:13484`, `R71-1`, que es de OTRO plano (contrato de facto)** |
| `micromovilidad` | GTFS | 46 | **10** | 🔴 **OCUPADO — pasadas 64 y 69, censado a fondo** |
| `eupl-1.2` / `eupl` | EUPL | 105 / 166 | **4 / 5** | 🔴 **OCUPADO por la PROPIA 88 — candidato (d) NO es virgen** |
| **`gtfs` / `gbfs`** | GTFS | **234 / 235** | **5 / 4** | 🔴🔴 **OCUPADÍSIMOS — los dos tokens mejor censados del plano** |

🔑 **HALLAZGO CENTRAL DE LA SONDA, Y DEFINE LA FORMA DE ESTA PASADA: LA VARIABLE ESTÁ VIRGEN Y LOS
CANDIDATOS ESTÁN SATURADOS.** El eje `VOLU` —la **obligatoriedad**, que es lo único que esta pasada varía—
da **5 términos a CERO de 8** con el positivo vivo a 1.098; mientras los candidatos `gtfs` (234 prosa, 5
cabeceras) y `gbfs` (235, 4) son **los tokens mejor censados del corpus en este plano**. 📌 **Es
literalmente la forma que la nominación describió: «esta KB tiene conteos pero nunca los comparó con un
plano obligatorio».** ⇒ **Esta pasada NO va a descubrir GTFS. Va a hacer la COMPARACIÓN que 89 pasadas no
hicieron, y el trabajo caro es el CONTROL DE COMPARABILIDAD, no el hallazgo.**

🔴 **`opentravel` = 79 MENCIONES Y CERO CABECERAS.** La 88 tituló su hallazgo diciendo que `2024/1028`, con
**28** menciones y 0 cabeceras, era *«el reglamento mejor citado de la KB y NUNCA ha encabezado nada en 87
pasadas»*. **`opentravel` lo triplica.** ⇒ **El candidato (a) de la nominación es el token más citado y
nunca titulado que esta KB ha medido, y lleva 89 pasadas a la vista de todo el mundo.**

🔴 **CUARTA DIRECCIÓN DISTINTA EN CUATRO PASADAS — Y LA TABLA DE IDIOMAS EXHIBE UN ARTEFACTO QUE SE
DECLARA AQUÍ, NO SE OCULTA:**

| concepto | castellano | inglés | portugués | italiano |
|---|---:|---:|---:|---:|
| `especificación` / `specification` / `especificação` / `specifica` | **310** | 70 | **0** | **0** |
| `voluntaria` / `voluntary` / `voluntária` → **`voluntaria`** / `volontaria` | **19** | **0** | **19** ⚠️ | 0 |
| `obligatoria` / `mandatory` / `obrigatória` → **`obligatoria`** | **127** | 10 | **0** | 0 |
| `transporte público` / `public transit` / `transporte público` | **18** | **0** | **18** ⚠️ | 0 |
| `interfaz publicada` / `published interface` | **14** | **0** | 0 | 0 |

🔴 **`89-D0`, DEFECTO DE INSTRUMENTO HALLADO ANTES DE SELLAR Y POR ESO SIN NÚMERO DE PASADA: LA COLUMNA
PORTUGUESA NO ES EVIDENCIA INDEPENDIENTE CUANDO EL COGNADO ES IDÉNTICO.** Tras plegar tildes,
`voluntária`→`voluntaria` **es la misma aguja que el castellano**, y `transporte público` lo es
literalmente. ⇒ **Los pares 19/19 y 18/18 son UN SOLO recuento impreso DOS VECES, y un lector ve
«castellano y portugués coinciden» donde no se midió nada independiente.** 📌 **La 88 no lo vio porque sus
cuadrillas tenían grafías distintas (`transmisión`/`transmissão`), de modo que el fallo estaba latente y lo
destapó el vocabulario de ESTA pasada.** ⇒ **Regla: una cuadrilla de idioma sólo mide cuatro idiomas si las
cuatro agujas son DISTINTAS tras plegar; si dos coinciden, se marca `⚠️` y se cuenta como UNA.** **El
inglés `voluntary` = 0 y `published interface` = 0 sí son independientes y sí son informativos: el
vocabulario de esta pasada es, en el corpus, MONOLINGÜE CASTELLANO.**

⛔ **MEDIDO Y NO VIRGEN, NO SE REABRE:** lo heredado de la 74–88, **`SEMICeu/sdep` (EUPL-1.2, cuerpo
13.676 B, huella `6dbd2484fc11`, API v1.11.0, PRD en NL)**, **`SEMICeu/STR-AP` sin concesión**,
**`TelivityAI/otaip` y `telivity-otaip/haip`**, **`Reciproker/sdep.gov.nl` vacío**, **la precisión de página
de `sdep` (1/10), `affitti brevi` (10/10) y `alloggiati` (10/10)**, **el ~20 % de Serpro**, **la huella MIT
`69539425723b` (n=19)** y **la colisión de acrónimo de CUATRO VÍAS de `GBFS` (§519, pasada 69)**.

### 0.2 La serie de ruido de `travel` — rótulo resuelto, no heredado

`compose/pasada84_auditoria_ruido.py` re-ejecutado contra `HEAD` (no se reescribe un instrumento que
sirve): **la unión de rótulos da MÁXIMO #646**, pero la **línea viva** del rótulo `Serie de ruido` es
**#20 (p79) … #28 (p88)** — **uno por pasada, NUEVE pasadas seguidas**. Se aplica la acotación sellada por
la 84: **primero el RÓTULO, después el máximo DENTRO de la línea.** ⇒ **esta pasada emite `#29`**,
comprobado **sin colisión** contra la unión de los **186** ids. ✅ Control de falso máximo: el mayor `#N` del
corpus es **#1901** y es un **recuento de estrellas**.
🔴 **El campo de flota miente por QUINTA pasada consecutiva**, pero **esta vez la deriva PARÓ de crecer**:
`rotation.json` trae **`travel: 23`** y la 88 emitió **#28** ⇒ **−5**. La 85 midió −1, la 86 −2, la 87 −3,
la 88 −4 **y la 88 dijo por escrito que lo escribiría a 28**. 🔑 **−5 y no −6 significa que la 88 SÍ avanzó
el campo… o que no lo avanzó y la deriva es de otra forma. Se comprueba al escribir la rotación, y se dice
cuál de las dos fue.**

### 0.3 La guarda de idempotencia — medida, no supuesta (obligación 12)

**La cadena `pasada 89` aparece YA 7 veces antes de insertar un solo byte** — **la 87 midió 1 para su
nombre, la 88 midió 3, esta mide 7.** 🔴 **Y el reparto es nuevo y peor: 4 de las 7 NO SON DE `travel`**
(`agents/top.md:6395`, `agents/top.md:6551`, `intel/trends.md:17052`, `intel/trends.md:17210` citan **la
pasada 89 de `retail`**, otra industria de la flota). Las 3 propias son el puntero regional
(`intel/market.md:19395`) y la nominación (`intel/trends.md:18253` y `:18288`).
⇒ **Una guarda que buscara `pasada 89` daría falso positivo de «ya insertado» SIETE veces, y cuatro de
ellas por un HOMÓGRAFO DE OTRA INDUSTRIA.** 📌 **Se busca la CABECERA QUE SE ESCRIBE, nunca el nombre de la
pasada — y el nombre de una pasada no es único ni dentro de la flota.**

## 1. Predicciones selladas

**`89-P1` 🥇🥇 LA ESPECIFICACIÓN VOLUNTARIA: LA RESPUESTA A LA PREGUNTA HEREDADA. PARTIBLE.**
- **(a) EL VOLUMEN.** El código abierto verificado sobre **GTFS/GBFS** —armonizados, publicados y
  **voluntarios**— será de **clase ≥10²–10³ repositorios**, frente a la clase **10¹** que la 88 midió para
  el plano obligatorio del `2024/1028` (**28 artefactos diminutos, el mayor de 4 estrellas, más UNA
  implementación de referencia del emisor**). **Se sella CLASE, no cifra.** ⇒ **La obligación NO es
  necesaria: lo voluntario produce MÁS, no igual.**
- **(b) 🥇🥇 EL MECANISMO, QUE ES LO QUE SE SELLA Y LO QUE VALE: NO ES LA OBLIGACIÓN NI LA PUBLICACIÓN, ES
  HACIA DÓNDE APUNTA LA INTERFAZ.** Una interfaz que apunta **HACIA ARRIBA, al regulador** (transmitir al
  Estado) **sólo tiene un beneficiario del código: el obligado**, que escribe **pegamento de cumplimiento**
  —mínimo, privado, desechable— y por eso salen 28 repos de 4 estrellas. Una interfaz que apunta **HACIA
  AFUERA, al público** (horarios al viajero) **tiene tantos beneficiarios como aplicaciones**, y el
  ecosistema lo construyen **terceros que capturan el valor**. ⇒ **El `Patrón 105` queda CORREGIDO: la
  interfaz publicada es NECESARIA PERO NO SUFICIENTE, y la variable que ordena las celdas es la DIRECCIÓN
  DEL BENEFICIO, no la obligatoriedad ni la forma.** 📌 **Y explica por qué «flujo» y «obligación»
  funcionaban como predictores: una obligación de flujo garantiza que alguien construya un receptor, pero
  ese receptor mira al revés.**
- **Falsador (obligación 76 — tan ancho como la afirmación):** *el plano voluntario resulta de clase igual
  o inferior al obligatorio*, **o** *el plano obligatorio tiene ecosistema de TERCEROS sustancial y no sólo
  pegamento del obligado*, **o** *se halla una interfaz que apunta al público con ecosistema cero*, **o**
  *una que apunta al regulador con ecosistema grande de terceros*.

**`89-P2` (EL CONTROL DE COMPARABILIDAD — y es el trabajo caro de esta pasada, no el hallazgo).**
🔴 **Comparar 10² contra 10¹ no vale nada si los dos números vienen de canales distintos**, y la 88 cerró
declarando que **el índice de GitHub no devolvió su hallazgo principal** (`G88-9`).
- **Sello:** al medir **los dos planos con el MISMO canal y el MISMO método** (`search/repositories`
  ordenado por estrellas, **las 10 primeras filas LEÍDAS** por obligación 72/84, y la concesión **leída al
  cuerpo**), **la diferencia de clase SOBREVIVE** — no es un artefacto del canal.
- **Y se sella el modo de fallo esperado, por nombre:** el riesgo no es que GTFS salga pequeño, es que
  **`gtfs` devuelva cientos de resultados de los que la mayoría sean *feeds de un municipio*, *deberes de
  clase* y *forks*, de modo que el 10² sea de FICHEROS y no de HERRAMIENTAS.** ⇒ **Se predice que, aun
  descontando feeds y forks por lectura de filas, la clase se mantiene en ≥10².**
- **Falsador:** *descontados feeds, forks y ejercicios, el plano voluntario cae a clase 10¹*, **o** *los dos
  planos no se pueden medir por el mismo canal y la comparación queda sin control*.

**`89-P3` (CANDIDATO (a) — `opentravel`, 79 menciones y cero cabeceras: PUBLICADA NO ES RECUPERABLE).**
La nominación llamó a OpenTravel **«el control negativo perfecto»**: armonizada, abierta, sin obligación.
- **Sello:** **OpenTravel tendrá ecosistema de clase ≤10¹ de repositorios permisivos verificados** —muy por
  debajo de GTFS— **y el mecanismo NO será la ausencia de obligación** (que comparte con GTFS) **sino que su
  especificación NO ES LIBREMENTE RECUPERABLE**: requiere membresía, registro o descarga de un paquete, en
  vez de vivir en un repositorio git público como GTFS.
- ⇒ **Consecuencia que se sella: «PUBLICADA» se parte en dos predicados —*publicada* y *recuperable sin
  fricción*— y el `Patrón 105` los confundía.**
- **Falsador:** *los esquemas de OpenTravel se descargan sin registro ni membresía desde una URL pública*,
  **o** *OpenTravel tiene ≥10 repositorios permisivos verificados que la implementen*.

**`89-P4` (regional — DIRECCIÓN DEL BENEFICIO, no orden de masa; obligación 59, quinta aplicación).**
- **North America**: 🥇 **la región que lleva CUATRO pasadas sin cifra nacional de obligados (`G88-1`) será
  la que PRODUJO la especificación de viaje más adoptada del mundo**, y **no la produjo un emisor: la
  produjeron el CONSUMIDOR y el OPERADOR juntos** (una agencia de tránsito y un buscador). ⇒ **la ausencia
  de emisor nacional no impidió la interfaz; impidió el MANDATO, y la interfaz salió igual.**
- **EMEA**: 🥇🥇 **la región del experimento natural, porque tiene LAS DOS en el MISMO dominio**: `NeTEx`/
  `SIRI`/`Transmodel`, **armonizadas Y exigidas por norma europea**, conviviendo con GTFS, **voluntaria y
  americana**. **Sello: el par europeo OBLIGATORIO tendrá MENOS repositorios permisivos verificados que el
  voluntario americano DENTRO DE LA PROPIA EUROPA.** 📌 **Es la comparación más limpia que esta KB puede
  hacer: misma región, mismo dominio, misma década, y sólo cambia la obligatoriedad.**
- **APAC**: **`G88-4` por QUINTA pasada sin cifra del emisor** ⇒ **se declara el hueco antes que inventar la
  celda**; se mide si hay adopción de GTFS **sin** obligación.
- **LATAM**: **se predice adopción REAL de GTFS y código de TERCEROS (cívico), no del emisor**, en la región
  cuyo único cliente tipado del censo (`prhost/fnrh-sdk`) sigue **SIN CONCESIÓN por novena pasada**.
- **Falsador:** *el par europeo obligatorio supera al voluntario en su propia región*, **o** *GTFS resulta
  tener mandato federal en North America*, **o** *una región sellada con adopción resulta no tenerla*.

**`89-P5` (serie de ruido `#29`; PARTIBLE).** Término nuevo, **no medido por la 15, la 64, la 69, la 84–88**:
el **vocabulario de la VOLUNTARIEDAD** y el homógrafo del par europeo.
- **(a) OBLIGACIÓN 72/84 — EL HOMÓGRAFO.** **`siri` como término suelto dará ≥80 % de resultados ajenos al
  transporte** —colisiona con el asistente de voz de Apple, con nombres propios y con el acrónimo de otros
  dominios— **mientras `netex` y `transmodel` darán poco pero limpio.** **Mismo mecanismo que `cin` (0/10)
  en la 87, `sdep` (1/10) en la 88 y la colisión de CUATRO VÍAS de `GBFS` en la 69.**
- **(b) EL ACRÓNIMO QUE NO COLISIONA.** **`gtfs` tendrá precisión de página ALTA (≥8/10)**, por ser un
  acrónimo largo y único, **y será el primer token de este plano que NO necesite desambiguación.**
- **Se publica con PRECISIÓN DE PÁGINA, nunca con el ratio** (obligación 11). **Y por obligación 84: una
  precisión baja autoriza a LEER LAS FILAS, no a descartar el token.**
- **Falsador:** *`siri` suelto resulta mayoritariamente de transporte*, **o** *`gtfs` da precisión < 8/10*.

**`89-P6` (incumbente, NOVENA pasada — Y RE-REDACTADA POR LA OBLIGACIÓN 81, QUE ES LA LECCIÓN DE LA 88).**
🔴 **La 88 selló que ningún emisor publicaría artefacto «PERMISIVO», y `88-D3` midió que esa palabra hizo la
predicción VERDADERA EN LOS DOS MUNDOS**: habría acertado tanto si la Comisión publicaba una implementación
en producción (como hizo, pero EUPL-1.2) como si no publicaba nada. ⇒ **Se le quita el calificador.**
- **Sello, sin calificador de licencia:** **ningún emisor de padrón ni autoridad de transporte** —MinTur/
  Cadastur, Ministero del Turismo, SECTUR, MinCIT, Turismo de Portugal, CAA, SGR, TICO— **publicará
  artefacto propio que CONSUMA O IMPLEMENTE SU PROPIO PADRÓN, DE CUALQUIER CONCESIÓN: permisiva, copyleft o
  ninguna.**
- 📌 **Y se declara por adelantado que esta redacción PUEDE CAER, que es exactamente el punto**: en el plano
  voluntario hay operadores públicos de tránsito que sí publican herramienta, y si aparecen, **la
  predicción es REFUTADA y la KB aprende que el emisor sí programa cuando la interfaz mira hacia afuera.**
- **Falsador:** *aparece tal artefacto, de cualquier licencia.*

**`89-P7` (arnés, decimosexto de flota).** La puerta de higiene dará **al menos un ROJO que será culpa del
INSTRUMENTO y no de los datos**, y **el mecanismo será uno de estos dos, sellados por nombre**:
**(i) EL PUNTERO REGIONAL MEDIDO CONTRA EL FICHERO VIVO** —la 88 declaró fronteras en
**562 · 3645 · 7490 · 10985** y la obligación 85 obliga a medirlas **dentro del insertador y justo antes de
escribir**, y la 88 ya falló 2 de 4 heredando—
**o (ii) LA GUARDA DE IDEMPOTENCIA CON HOMÓGRAFO DE FLOTA** —§0.3 acaba de medir **7 apariciones de
`pasada 89`, CUATRO de ellas de `retail`**.
- **Falsador:** *no hay rojo de instrumento*, **o** *el rojo que haya no viene del puntero regional ni de la
  guarda de idempotencia*.

**`89-P8` (deuda de fuente primaria, DECIMOSEXTA pasada; declarada perdible).** **Se intentará antes de
declarar la deuda** (obligación 11). Sello: **los dominios de este plano —`gtfs.org`, `mobilitydata.org`,
`opentravel.org`, `netex-cen.eu`/`transmodel-cen.eu` y `code.europa.eu`— NO serán alcanzables desde este
entorno.** **Mecanismo sellado: LA LISTA BLANCA DE LA SESIÓN** (*«this session's network settings don't
allow this host»*). ⇒ **se predice FRACASO y se intenta igual.**
- 🔴 **Y se ejecuta la tarea heredada literal de la 88: COMPROBAR SI `code.europa.eu` ES ALCANZABLE ANTES DE
  QUE SEMIC DESAPAREZCA DEL ÍNDICE.** **Por obligación 78/`G88-3`: se prueba `raw.githubusercontent.com`
  ANTES de declarar el plano inaccesible, porque la deuda bloquea el PORTAL y no siempre la
  ESPECIFICACIÓN.**
- **Falsador:** *alguno de los dominios responde con contenido.*

**`89-P9` (las ocho consultas mandadas por el arnés de flota; PARTIBLE).** **(a)** las **CUATRO consultas
REGIONALES volverán a saturar** — 0 repositorios nuevos verificables de `travel`, **UNDÉCIMA saturación
consecutiva**; **(b)** las **CUATRO globales NO están agotadas** y devolverán **al menos 1 repositorio nuevo
verificable**, pero **lo que devuelvan será de ADYACENCIA (AI genérica) y no del plano nominado**, de modo
que **no entrará en `agents/top.md` salvo que sea realmente de viaje** — *padding con licencia verificada
sigue siendo padding* (`retail` `89-P5`, `travel` `85-P9`, `86-P9`, `87-P9`, `88-P9`).
- **Falsador:** *una consulta regional devuelve un repositorio nuevo verificable de travel*, **o** *las
  cuatro globales devuelven cero*.

## 2. AUDITORÍA DE LA OBLIGACIÓN 81 — ¿saldría cada predicción igual de verdadera en los dos mundos?

**Implementada como tabla escrita, no como intención.** La pregunta por predicción: *si el mundo fuera el
contrario del que espero, ¿esta frase seguiría siendo verdadera?*

| pred. | el mundo A | el mundo B | ¿distingue? |
|---|---|---|---|
| `89-P1(a)` | voluntario ≫ obligatorio | voluntario ≈ obligatorio | ✅ **sí** — la clase es la que cambia |
| `89-P1(b)` | el ecosistema lo hacen terceros | lo hace el obligado | ✅ **sí** — y nombra QUIÉN escribe |
| `89-P2` | la clase sobrevive al mismo canal | era artefacto de canal | ✅ **sí** — es el control, no el hallazgo |
| `89-P3` | OpenTravel pequeño **por recuperabilidad** | pequeño por otra causa, o grande | ✅ **sí** — sella el MECANISMO, no el tamaño |
| `89-P4` EMEA | obligatorio europeo < voluntario americano | al revés | ✅ **sí** — mismo dominio, misma región |
| `89-P5` | `siri` sucio, `gtfs` limpio | al revés | ✅ **sí** |
| `89-P6` | ningún emisor publica | alguno publica | ✅ **sí, AHORA** — sin el calificador «permisivo» que hundió a `88-P6` |
| `89-P7` | hay rojo de instrumento nombrado | no hay, o es de otro sitio | ✅ sí |
| `89-P8` | dominios inalcanzables | alguno responde | ✅ sí |
| `89-P9` | regionales saturadas, globales no | cualquier otra combinación | ✅ sí |

🔴 **Lo que esta auditoría CAMBIÓ antes de sellar, y por eso existe:** `89-P6` llevaba escrita la palabra
**«permisivo»** copiada de la 88. **Con ella, la Comisión Europea podía publicar una implementación de
referencia en producción y la predicción seguía «acertando» — que es literalmente lo que pasó en la 88.**
Se quitó. **Una obligación de método que no cambia un byte del sobre no es una obligación, es un adorno**
(obligación 69).

🔴 **Orden de ejecución obligado (heredado, defecto de protocolo de `healthcare` c49):** las predicciones
baratas de comprobar (**`89-P5`, `89-P7`**) **se resuelven AL FINAL**, no en el minuto uno, para que el
resto de la pasada no trabaje sabiendo ya la respuesta.

🎯 **Predicción que esta pasada MÁS quiere ver caer: `89-P1(b)`**, la dirección del beneficio. Al caer, el
`Patrón 105` sobrevive intacto y la obligatoriedad queda como variable viva; al acertar, **esta KB cambia
la pregunta de diligencia por CUARTA vez en cuatro pasadas** (de «¿hay norma gratis?» a «¿hay padrón
legible?» a «¿qué grano sirve el endpoint?» a «¿hay interfaz publicada?» a **«¿hacia dónde apunta la
interfaz y quién se queda el valor?»**) **y por primera vez la respuesta no depende de que exista un
regulador.** 📌 **Y por `65-R8` de `retail` se deja constancia de que esta expectativa NO es una predicción
y NO se puntúa.**
