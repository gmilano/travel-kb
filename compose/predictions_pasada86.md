# Sobre de predicciones — pasada 86 (`travel`)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
Plano nominado por la pasada 85 (§648, literal): **ROMPER LA CONFUSIÓN ENTRE «PADRÓN CON API» Y «REGIÓN».**

Pregunta falsable heredada, literal: ***¿existe un padrón de población obligada del viaje CON API pública
y CERO repositorios, o uno SIN API con ecosistema abierto?*** **Basta UNO de los dos para separar las
variables.**

Por qué importa, en palabras de la propia 85: el `Patrón 100` **tiene `n=5` con cuatro celdas en EMEA/NA y
la única celda con API en LATAM**. Mientras no se separen, *«el padrón legible fabrica ecosistema»* y
*«Brasil publica datos abiertos y Europa no»* son **la misma frase con dos lecturas opuestas**, y sólo una
es accionable para un encargo.

Candidatos que la 85 dejó **medidos y nombrados, no supuestos**: **(a)** registros nórdicos y neerlandeses
(`rejsegarantifonden`, `SGR reisgarantie`), **ya a 0 de código por la pasada 15** — falta saber si tienen
API; **(b)** el padrón de Cadastur de **OTRA categoría obligada** (guías, **47.819**), que **mantiene
constantes API y región mientras cambia el OFICIO**; **(c)** los registros de agencia de viaje de **México
y Colombia**, la celda LATAM que `G85-1` dejó sin medir.

Reglas de sellado vigentes: **(53, reconfirmada 79–85) SE SELLAN FORMAS, NO CIFRAS** — donde se sella una
cifra se declara la **CLASE DE POBLACIÓN**. **Prohibido predecir sondas heredadas: se EJECUTAN.**
**(`3049-R8`) Séllense predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN
LÓGICA DE SU AFIRMACIÓN.** **(obligación 59) NO SE SELLA UN ORDEN REGIONAL SOBRE UN PLANO SIN ATRIBUCIÓN
REGIONAL: esta pasada sella PRESENCIA DE API por región, no orden de masa.** 🔴 **(obligación 65, nueva de
la 85) SÉLLESE EL MECANISMO, NO EL INSTRUMENTO.**

## 0. Lo que YA está medido antes de sellar (estado de partida, NO predicción)

### 0.1 Virginidad de la nominación — `compose/pasada86_sonda_virginidad.py`

Contra `git show HEAD:` (obligación 25 / `62-L3`), **38 términos en tres idiomas + 3 controles inventados
+ 4 controles POSITIVOS**, anclaje a palabra en los dos extremos y plegado de tildes, corpus
**6.145.396 B** en 8 ficheros, **3.186 cabeceras indexadas**. **CONTROLES INVENTADOS: VERDE 3 · ROJO 0.
CONTROLES POSITIVOS VIVOS: 4 de 4.**

🔧 **La obligación 62 de la 85 («un control negativo cuya salida coincide con la de los datos no es un
control») se implementó DENTRO del instrumento, no en la prosa:** la sonda **sale con código 1 y se
declara NO CONCLUYENTE** si ningún término `MED` da prosa > 0. Es el defecto `89-D2` de `retail` —tres
aserciones negativas pasaron mientras el instrumento no leía fichero alguno— **convertido en guarda
ejecutable**. Los cuatro positivos (`cadastur` **89**, `población obligada` **86**, `atol` **39**,
`padrón` **266**) **confirman que los ceros de abajo son ceros del CORPUS y no del lector.**

| término | prosa | cabecera | veredicto |
|---|---:|---:|---|
| `resegarantilagen`, `kammarkollegiet`, `reisegarantifondet`, `pakkereiser` | **0** | 0 | ✅ **virgen — el eje NÓRDICO entero por su nombre propio** |
| `confecamaras`, `fontur`, `mincit`, `registro nacional de turistas` | **0** | 0 | ✅ **virgen — el aparato institucional de la celda (c)** |
| `guia turistico`, `tourist guide`, `guia de turismo registrado`, `guiamento` | **0** | 0 | ✅ **virgen** |
| `public api`, `machine readable` | **0** | 0 | ✅ virgen *(y ver el reparto de idioma: NO significa que el concepto lo esté)* |
| `registro nacional de turismo` / `rnt` / `prestadores de servicios turisticos` | 1 / 1 / 1 | 0 | 🟡 **una sola mención cada uno — la celda (c) está prácticamente sin tocar** |
| `rejsegarantifonden` / `sgr reisgarantie` / `reisgarantie` / `garantiefonds` | 5 / 6 / 6 / 3 | 0 | 🟡 citados por la 15 **como ceros de código**, nunca titulados |
| `guia de turismo` / `tour guide` | 16 / 6 | 0 | 🟡 **citado, NUNCA titulado — el oficio de la celda (b) está libre** |
| `sectur` | 11 | 0 | 🟡 citado, nunca titulado |
| `api publica` / `datos abiertos` / `open data` | 27 / 13 / 5 | 0 / 1 / 0 | 🟡 el eje que esta pasada viene a separar, **citado 45 veces y titulado una** |
| `legible por maquina` | **45** | **9** | 🔴 **OCUPADÍSIMO — es el `Patrón 100` y las cabeceras regionales de la 85** |
| `padron legible` | 8 | **2** | 🔴 es el **`Patrón 100`** y la cabecera LATAM de la 85 |

**Reparto de idioma (obligación 10, QUINTA vez que se paga, y esta vez el sesgo es EXTREMO):**

| concepto | castellano | inglés | lectura |
|---|---:|---:|---|
| `api publica` / `public api` | **27** | **0** | 🔴 **27 a 0** |
| `legible por maquina` / `machine readable` | **45** | **0** | 🔴 **45 a 0** |
| `datos abiertos` / `open data` | 13 | 5 | 2,6× |
| `guia de turismo` / `tour guide` | 16 | 6 | 2,7× |
| `padron` / `registry` | 266 | 87 | 3,1× |

🔑 **Y confirma la forma que la 85 selló: el sesgo NO es por término, es por CONCEPTO PROPIO.** `api
pública` y `legible por máquina` son **el vocabulario que esta KB se inventó para su propio hallazgo** y
viven **sólo en castellano**: una sonda corrida en inglés los habría declarado **vírgenes los dos**, con
**72 menciones dentro**. En cambio `open data` (5) y `tour guide` (6) **sí existen en inglés**, porque son
vocabulario IMPORTADO. ⇒ **La regla operativa: cuanto más PROPIO de esta KB es un concepto, más
monolingüe es su huella, y más peligrosa es una sonda en un solo idioma.**

### 0.2 La serie de ruido de `travel` — rótulo resuelto, no heredado

`compose/pasada84_auditoria_ruido.py` re-ejecutado contra `HEAD` (no se reescribe un instrumento que
sirve): **la unión de rótulos da MÁXIMO #646**, pero la **línea viva** del rótulo `Serie de ruido` es
**#20 (p79) … #24 (p84), #25 (p85)** — **uno por pasada**. Se aplica la acotación sellada por la 84:
**primero el RÓTULO, después el máximo DENTRO de la línea.** ⇒ **esta pasada emite `#26`**, comprobado
**sin colisión** contra la unión de los 175 ids. ✅ Control de falso máximo: el mayor `#N` del corpus es
**#1901** y es un **recuento de estrellas**; leerlo a ciegas daría un id que no es de ruido.
🔴 **El campo de flota vuelve a mentir, y más que la vez anterior:** `rotation.json` trae **`travel: 23`**
mientras la 85 ya emitió **#25** ⇒ **`travel` −2 respecto del fichero** (la 85 midió −1 y **tampoco avanzó
el campo**). Series medidas por la flota: gaming **−322**, enterprise **+30**, media **−568**, retail
**−281**, travel 84 (campo correcto), travel 85 **−1**, **travel 86 −2**. 📌 **Seis pasadas, seis veces que
el campo solo habría re-emitido ids ya usados.**

## 1. Predicciones selladas

**`86-P1` 🥇 (la heredada; el hueco principal. PARTIBLE en «qué separador» y en «dónde»).**
- **(a) QUÉ SEPARADOR APARECE.** **Se hallará el PRIMER tipo** —un padrón de población obligada del viaje
  **CON acceso legible por máquina y CERO repositorios**— **y NO el segundo** (sin API con ecosistema).
  **Mecanismo sellado:** lo que Cadastur aportó **no fue sólo la API: fue la API SOBRE UNA POBLACIÓN DE
  CLASE 10⁴–10⁵** (50.494 agencias). ⇒ **API es NECESARIA Y NO SUFICIENTE, igual que la especificación
  gratis de la obligación 58**, y el `Patrón 100` necesita el eje de población que el `Patrón 98` ya tiene.
- **(b) DÓNDE.** Ese separador estará **en LATAM o en EMEA**, no en APAC — **en LATAM si México o Colombia
  publican padrón y no producen código** (y entonces **región constante, API variable: separación LIMPIA**),
  **en EMEA si algún esquema nórdico/neerlandés resulta publicar dataset**.
- **Falsador (negación lógica literal):** *no se halla ninguno de los dos separadores y las variables
  siguen confundidas* (y esta pasada lo dice), **o** *el separador hallado es el SEGUNDO tipo* (un padrón
  sin API con ecosistema abierto encima).

**`86-P2` (candidato (b): el MISMO padrón, OTRO oficio obligado — las dos variables confundidas quedan
constantes y sólo cambia el oficio).**
**Sello de la FORMA, no de la cifra: el código que existe sobre Cadastur está dirigido al PADRÓN COMO
TODO y a ninguna categoría obligada en particular.** Es decir: **una búsqueda por el nombre del oficio
(`guia de turismo`, `tour guide`, `guia turismo cadastur`) devolverá CERO código**, mientras **`cadastur`
sigue devolviendo ≥1**, y **los extractores ya censados raspan el padrón entero**, no la categoría.
⇒ **El OFICIO no es la variable: la unidad de producción de código es el PADRÓN.**
- **Falsador:** *aparece un repositorio dirigido específicamente a la categoría de guías*, **o** *la
  búsqueda por oficio devuelve código mientras `cadastur` no*.

**`86-P3` 🥇 (candidato (c): LATAM más allá de Brasil — la celda que `G85-1` dejó sin medir SIETE pasadas).**
- **Sello:** **al menos uno de México o Colombia tiene registro turístico OBLIGATORIO con número de
  inscritos PUBLICADO por el emisor**, y **su clase de población será ≥10⁴** (el oficio es el mismo que en
  Brasil y los países son grandes). **Y su código abierto medido será CERO o CASI CERO.**
- 🔑 **Si además ese padrón resulta tener acceso por dato abierto, `86-P1` queda demostrada con REGIÓN
  CONSTANTE**, que es la demostración fuerte: misma región que Cadastur, mismo oficio, API presente, código
  ausente ⇒ **la variable no es la región ni la API: es la población o algo aún no nombrado.**
- **Falsador:** *ni México ni Colombia tienen registro obligatorio con cifra publicada por el emisor*
  (⚠️ **y entonces se declara como HUECO DE BÚSQUEDA, no como prueba de inexistencia** — la lección de
  `G84-1`), **o** *lo tienen y SÍ hay código abierto encima*.

**`86-P4` (regional — PRESENCIA DE API, no orden de masa; obligación 59 en su segunda aplicación).**
- **EMEA**: **padrones SÍ, acceso legible por máquina NO** para los esquemas de insolvencia del viaje
  (ATOL, SGR, Rejsegarantifonden). **Mecanismo sellado: son esquemas de GARANTÍA cuyo registro existe para
  que un CONSUMIDOR compruebe UN operador, no para que una máquina lea los 1.624.** ⇒ **página de búsqueda,
  no dataset.**
- **North America**: **fragmentado por provincia/estado** (TICO, *seller of travel*) ⇒ **presencia SÍ, API
  NO, y además NINGUNA CIFRA NACIONAL** (ya medido por la 85).
- **APAC**: **presencia SÍ, cifra del emisor NO** (hueco `G85-3` heredado) ⇒ **se declarará el hueco otra
  vez antes que inventar la celda.**
- **LATAM**: **presencia SÍ y API SÍ en Brasil** (ya medido, no se repredice); **lo que esta pasada mide es
  México y Colombia** (ver `86-P3`).
- **Falsador:** *una región sellada «sin API» publica su padrón como dataset o API*, **o** *una región
  sellada con presencia resulta no tener padrón alguno*.

**`86-P5` (serie de ruido `#26`; PARTIBLE; pone a prueba las obligaciones 61 y 10 a la vez, y ACOTA la
acotación que selló la 85).** Oficio nuevo, **no medido por la 15, la 84 ni la 85**: el **guía de turismo
registrado**.
- **(a) INFLACIÓN POR GUION (obligación 61).** `tour-guide` **sin comillas** inflará **≥10×** respecto de
  `"tour guide"`, **y el mecanismo será que el guion se lee como CONJUNCIÓN**. 📌 **Esto es un TEST de la
  acotación de `85-P5`, no una repetición:** la 85 midió **44× en `ground-handling` y sólo 1,04× en
  `travel-agency`**, y concluyó que **la inflación aparece cuando los dos términos tienen VIDA
  INDEPENDIENTE**. `tour` y `guide` la tienen **de sobra** ⇒ **si la acotación es correcta, aquí infla; si
  no infla, la acotación de la 85 es falsa** y se dirá así.
- **(b) IDIOMA.** `"guia de turismo"` tendrá **precisión de página SUPERIOR** a `"tour guide"`, **pero la
  ventaja será MENOR que la de un NOMBRE PROPIO como `cadastur`** y **del orden de la de `agencia de
  viajes`**, porque `guía de turismo` es una **TRADUCCIÓN LITERAL**. ⇒ **Tercer punto de la forma sellada
  por la 85: la ventaja del castellano escala con cuán PROPIO es el término, no con que sea castellano.**
- **Se publica con PRECISIÓN DE PÁGINA, nunca con el ratio** (obligación 8).
- **Falsador:** *la inflación por guion es <10×*, **o** *el castellano no supera al inglés en precisión*,
  **o** *la ventaja del castellano iguala o supera a la de un nombre propio*.

**`86-P6` (incumbente, EXISTENCIA no masa).** **Ningún ministerio de turismo ni operador de padrón**
—MinTur/Cadastur de Brasil, SECTUR de México, MinCIT/Confecámaras de Colombia, CAA británico, SGR, TICO—
**publicará artefacto permisivo que CONSUMA O IMPLEMENTE SU PROPIO PADRÓN** en los últimos 90 días.
**Fundamento ya medido:** la pasada 15 halló **un solo repo de viaje publicado por un Estado en todo el
censo** (`alphagov/travel-advice-publisher`, MIT, 8★) **y es de AVISO DE VIAJE, no de padrón**; la 85
midió que **los 7 repos de código del censo `cadastur` son todos de TERCEROS que raspan**.
- **Falsador:** *aparece tal artefacto.*

**`86-P7` (arnés, decimotercero de flota).** La puerta de higiene dará **al menos un ROJO que será culpa
del INSTRUMENTO y no de los datos**, y **el mecanismo será uno de estos dos, sellados por nombre**:
**(i) el HOMÓGRAFO DE SIGLA `RNT`** —que es *Registro Nacional de Turismo* en Colombia **y** una sigla
usada para otra cosa en el corpus— **o (ii) el PLEGADO DE TILDE en `guía`**, donde `guia` sin tilde y
`guía` con tilde **se cuentan como términos distintos** por cualquier instrumento que no pliegue.
- **Falsador:** *no hay rojo de instrumento*, **o** *el rojo que haya no viene de un homógrafo de sigla ni
  de un plegado de tilde*.

**`86-P8` (deuda de fuente primaria, DECIMOTERCERA pasada; declarada perdible).** **Se intentará antes de
declarar la deuda** (obligación 8). Sello: **el dominio de un PORTAL DE DATO ABIERTO será alcanzable desde
este entorno mientras el de un REGULADOR DE GARANTÍA no lo será** —`www.caa.co.uk` ya dio `ENOTFOUND` por
política de red en la 85— **porque un portal de dato existe para ser descargado por una máquina y una
página de búsqueda de consumidor no.** ⇒ **`83-L2` queda acotada no por el CANAL ni por el EMISOR sino por
la NATURALEZA DEL ARTEFACTO.**
- **Falsador:** *ningún portal de dato abierto de los tres países es alcanzable*, **o** *el regulador de
  garantía sí lo es*.

**`86-P9` (las ocho consultas mandadas por el arnés de flota; PARTIBLE).** **(a)** las **CUATRO consultas
REGIONALES volverán a saturar** — 0 repositorios nuevos verificables de `travel`; **(b)** las **CUATRO
globales NO están agotadas** y devolverán **al menos 1 repositorio nuevo verificable**, pero **lo que
devuelvan será de ADYACENCIA (AI genérica) y no del plano nominado**, de modo que **no entrará en
`agents/top.md` salvo que sea realmente de viaje** — *padding con licencia verificada sigue siendo
padding* (`retail` `89-P5`, `travel` `85-P9`).
- **Falsador:** *una consulta regional devuelve un repositorio nuevo verificable de travel*, **o** *las
  cuatro globales devuelven cero*.

🔴 **Orden de ejecución obligado (heredado, defecto de protocolo de `healthcare` c49):** las predicciones
baratas de comprobar (**`86-P5`, `86-P7`**) **se resuelven AL FINAL**, no en el minuto uno, para que el
resto de la pasada no trabaje sabiendo ya la respuesta.

🎯 **Predicción que esta pasada MÁS quiere ver caer: `86-P1`.** Al caer, **API y región siguen confundidas
y el `Patrón 100` se queda sin separar** —que es el estado actual y el peor resultado posible—; al
acertar, **el `Patrón 100` gana el eje de población y deja de ser intercambiable con «Brasil publica datos
y Europa no»**. 📌 **Y por `65-R8` de `retail` se deja constancia de que esta expectativa NO es una
predicción y NO se puntúa.**
