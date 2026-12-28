# Sobre de predicciones — pasada 87 (`travel`)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
Plano nominado por la pasada 86 (§661, literal): **SEPARAR EL ENDPOINT DE LA POBLACIÓN, QUE ES LA
CONFUSIÓN QUE QUEDA.**

Pregunta falsable heredada, literal: ***¿existe un padrón de obligados del viaje con ENDPOINT y población
de clase ≤10³, o uno SIN endpoint y población ≥10⁵?*** **Basta UNO de los dos para separar las variables.**

Por qué importa, en palabras de la propia 86 (§655): **las tres celdas con endpoint son TAMBIÉN las de
mayor población obligada.** Mientras no se separen, *«el endpoint fabrica ecosistema»* (`Patrón 102`) y
*«la población grande fabrica ecosistema»* (`Patrón 98`) **son la misma frase**, y el `Patrón 102` hereda
exactamente el defecto que el `Patrón 100` tenía antes de la 86.

Reglas de sellado vigentes: **(53, reconfirmada 79–86) SE SELLAN FORMAS, NO CIFRAS** — donde se sella una
cifra se declara la **CLASE DE POBLACIÓN**. **Prohibido predecir sondas heredadas: se EJECUTAN.**
**(`3049-R8`) Séllense predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN
LÓGICA DE SU AFIRMACIÓN.** **(obligación 59) NO SE SELLA UN ORDEN REGIONAL SOBRE UN PLANO SIN ATRIBUCIÓN
REGIONAL.** **(obligación 65) SÉLLESE EL MECANISMO, NO EL INSTRUMENTO.** 🔴 **(obligación 68, nueva de la
86) DOS VARIABLES CONFUNDIDAS SE SEPARAN CON UNA COMPARACIÓN QUE MANTENGA UNA CONSTANTE, NO BUSCANDO UNA
EXCEPCIÓN** — por eso abajo se sella **una comparación**, y la búsqueda de los dos tipos de excepción que
la pregunta heredada pide queda **subordinada** a ella.

## 0. Lo que YA está medido antes de sellar (estado de partida, NO predicción)

### 0.1 Virginidad de la nominación — `compose/pasada87_sonda_virginidad.py`

Contra `git show HEAD:` (obligación 25 / `62-L3`), **33 términos en tres idiomas**, anclaje a palabra en
los dos extremos y plegado de tildes, corpus **6.222.464 B** en 8 ficheros, **3.223 cabeceras indexadas**.
**CONTROLES INVENTADOS: VERDE 3 · ROJO 0.**

🔧 **La obligación 7 (63 de la 85, endurecida por la 86) se implementó DENTRO del instrumento y se
ENDURECIÓ otra vez:** la 86 tenía **los cuatro controles positivos en una sola bolsa**, de modo que un eje
entero podía estar muerto mientras otro lo tapaba. Esta pasada **declara el positivo PEGADO A CADA EJE** y
sale con código 1 **por eje**, no globalmente. Resultado: **los cuatro ejes CONCLUYENTES** (`cadastur`
**124** pega los ejes `HOSP` y `CATE`, `atol` **48** pega `IBER`, `población obligada` **96** pega `POBL`).
📌 **Esto es la obligación 69 —una obligación escrita en prosa no cambia un instrumento— aplicada a la
obligación 7 de la propia 86.**

| término | prosa | cabecera | veredicto |
|---|---:|---:|---|
| `registo nacional de agentes de viagens`, `turismo de portugal`, `agentes de viagens`, `turespaña`, `registro de agencias de viajes`, `código identificativo` | **0** | 0 | ✅ **virgen — el candidato (c) IBÉRICO entero, 6 de 7 términos** |
| `acampamento turístico`, `organizadora de eventos`, `transportadora turística`, `casa de espetáculos`, `prestador de infraestrutura` | **0** | 0 | ✅ **virgen — las categorías PEQUEÑAS del candidato (a)** |
| `banca dati strutture ricettive`, `bdsr`, `vivienda de uso turístico`, `vut`, `arrendamiento de temporada`, `short-term rental` | **0** | 0 | ✅ **virgen — el aparato del padrón de INMUEBLE** |
| `guest registry`, `meios de hospedagem`, `population class` | **0** | 0 | ✅ virgen |
| `rnavt` / `parque temático` / `categoría obligada` / `alojamiento turístico` | 1 cada uno | 0 | 🟡 **una sola mención — prácticamente sin tocar** |
| `hóspedes` / `ficha nacional de registro de hóspedes` / `short term rental` / `registro único de arrendamientos` | 2 cada uno | 0 | 🟡 citado, nunca titulado |
| `codice identificativo nazionale` / `alquiler de corta duración` / `ventanilla única digital` / `poblacion pequeña` | 3 / 5 / 5 / 4 | 0 | 🟡 **citado, NUNCA titulado** |
| `inmueble` / `profesional` | 7 / 7 | 0 | 🟡 **el eje de esta pasada, citado 14 veces y titulado NINGUNA** |
| `registro de huéspedes` / `prhost` / `cin` | 10 / 11 / 11 | 0 | 🟡 citado, nunca titulado |
| `fnrh` | **17** | 0 | 🟡 **el candidato (d) está CENSADO COMO REPO y nunca titulado como PADRÓN** |
| `2024/1028` | **23** | 0 | 🟡 **el Reglamento está en la KB desde la pasada 13 y NUNCA ha encabezado nada** |
| `huéspedes` / `airbnb` / `booking.com` / `padrón` | 34 / 63 / 157 / 378 | 0 / 0 / 0 / 0 | 🔴 **OCUPADÍSIMOS en prosa** |
| `endpoint` / `población obligada` | **173** / **96** | **5** / **10** | 🔴 **es el `Patrón 102` y la serie que esta pasada viene a separar** |

⛔ **MEDIDO Y NO VIRGEN, NO SE REABRE:** el CIN italiano **existe en `intel/market.md:4220` con su norma
(DL 145/2023), sus fechas (registro 2024-09-01, obligación plena 2025-01-01) y su cero de código**
(`codice identificativo nazionale CIN affitti` = 0 repositorios). **Lo que NO está medido en ninguna parte
de esta KB es su CIFRA DE POBLACIÓN OBLIGADA con el programa emisor pegado** (obligación 9) — y eso es lo
único que esta pasada le va a pedir. Igual con `prhost/fnrh-sdk`: **censado seis veces como repositorio**
(sin concesión, 0★, push 2026-02-04) **y ni una sola vez como PADRÓN con una población detrás.**

🔑 **HALLAZGO DE LA PROPIA SONDA, CONTRARIO A LO QUE LA 86 CONCLUYÓ (§653–654 y obligación 14).** La 86
cerró que *«cuanto más PROPIO de esta KB es un concepto, más monolingüe es su huella»* y lo midió con
`api pública` **27** contra `public api` **0** y `legible por máquina` **45** contra `machine readable`
**0** — **ambos monolingües en CASTELLANO**. Esta sonda mide el concepto **más central de la KB ahora
mismo**, el del `Patrón 102`:

| concepto | castellano | inglés | portugués |
|---|---:|---:|---:|
| `punto de acceso` / **`endpoint`** / `ponto de acesso` | **0** | **173** | **0** |
| `población obligada` / `obligated population` / `população obrigada` | **96** | 2 | **0** |
| `padrón` / `registry` / `cadastro` | 378 | 91 | 4 |
| `huéspedes` / `guest` / `hóspedes` | 34 | 18 | 2 |
| `alojamiento` / `lodging` / `hospedagem` | 142 | 17 | 2 |
| `agencia de viajes` / `travel agency` / `agentes de viagens` | 8 | 18 | **0** |

⇒ **La FORMA que selló la 86 se sostiene (la huella de un concepto propio es monolingüe: 173-a-0 es el
reparto más extremo medido en esta KB), pero su DIRECCIÓN es falsa: `endpoint` es monolingüe en INGLÉS.**
📌 **Consecuencia operativa, y es la razón de que esta sonda lleve TRES idiomas y no dos: no se puede
predecir EN QUÉ idioma vive la huella de un concepto propio, luego hay que sondar en todos los idiomas de
trabajo SIEMPRE.** 🔴 **Y el portugués está a 0 o 2 en seis conceptos de seis, con dos candidatos
brasileños sobre la mesa: la sonda de la 86, que no lo llevaba, habría declarado vírgenes `hóspedes` y
`cadastro` sin verlos.**

### 0.2 La serie de ruido de `travel` — rótulo resuelto, no heredado

`compose/pasada84_auditoria_ruido.py` re-ejecutado contra `HEAD` (no se reescribe un instrumento que
sirve): **la unión de rótulos da MÁXIMO #646**, pero la **línea viva** del rótulo `Serie de ruido` es
**#20 (p79) … #25 (p85), #26 (p86)** — **uno por pasada, seis pasadas seguidas**. Se aplica la acotación
sellada por la 84: **primero el RÓTULO, después el máximo DENTRO de la línea.** ⇒ **esta pasada emite
`#27`**, comprobado **sin colisión** contra la unión de los ids. ✅ Control de falso máximo: el mayor `#N`
del corpus es **#1901** y es un **recuento de estrellas**; leerlo a ciegas daría un id que no es de ruido.
🔴 **El campo de flota vuelve a mentir, y por tercera pasada consecutiva a más distancia:** `rotation.json`
trae **`travel: 23`** mientras la 86 ya emitió **#26** ⇒ **`travel` −3 respecto del fichero** (la 85 midió
−1, la 86 midió −2, **y ninguna de las dos avanzó el campo**). Series medidas por la flota: gaming
**−322**, enterprise **+30**, media **−568**, retail **−281**, travel 84 (campo correcto), travel 85 −1,
travel 86 −2, **travel 87 −3**. 📌 **Siete pasadas, siete veces que el campo solo habría re-emitido ids ya
usados.** 🔴 **Y la deriva de `travel` CRECE una unidad por pasada, lo que dice que el campo no se está
escribiendo en absoluto — esta pasada lo escribe a 27.**

## 1. Predicciones selladas

**`87-P1` 🥇🥇 LA COMPARACIÓN (obligación 68: constante mantenida, no excepción buscada). PARTIBLE.**
La constante que se mantiene es **el ENDPOINT**, y lo que varía es **la POBLACIÓN**: las **otras categorías
obligadas de Cadastur** comparten API, país, emisor y trámite con las agencias (50.494) y los guías
(47.819), y **sólo difieren en cuántos obligados tienen**.
- **(a) EXISTE LA CELDA PEQUEÑA.** **Al menos una categoría obligada de Cadastur tendrá población de clase
  ≤10³** (candidatas sin medir: `acampamento turístico`, `parque temático`, `casa de espetáculos`,
  `organizadora de eventos`), frente a las dos categorías de 10⁴ ya medidas. ⇒ **se obtiene «endpoint
  presente + población ≤10³», que es el PRIMER tipo que la pregunta heredada pide, pero obtenido por
  COMPARACIÓN y no por excepción.**
- **(b) Y NO PRODUCIRÁ DIFERENCIAL DE CÓDIGO.** **El código abierto medido sobre esa categoría pequeña será
  CERO — exactamente igual que sobre la categoría grande.** **Mecanismo sellado:** la 86 ya estableció
  (`86-P2`, acierto) que **la unidad de producción de código es el PADRÓN, no el OFICIO**; si eso es
  cierto, **la población de la CATEGORÍA no puede mover nada, porque ningún artefacto está dirigido a una
  categoría.** ⇒ **A ENDPOINT CONSTANTE, LA POBLACIÓN NO EXPLICA EL ECOSISTEMA, y el `Patrón 98` queda
  acotado: la población que importa es la del PADRÓN ENTERO, no la de la celda.**
- **Falsador (negación lógica literal):** *ninguna categoría de Cadastur baja de 10³* (y entonces la
  comparación no se puede hacer y se dice así), **o** *la categoría pequeña SÍ tiene código propio mientras
  la grande no, o al revés* — es decir, **aparece diferencial de código a endpoint constante**.

**`87-P2` 🥇🥇 EL OTRO EXTREMO, Y EL MECANISMO QUE LO EXPLICA: EL OBLIGADO ES UN INMUEBLE, NO UN
PROFESIONAL. PARTIBLE.**
- **(a) LA CLASE ≥10⁵ EXISTE Y NO ESTÁ DONDE LA KB LA BUSCABA.** **Se hallará un padrón de obligados del
  viaje con población ≥10⁵ y SIN endpoint**, y será un **padrón de ALOJAMIENTO / ALQUILER DE CORTA
  DURACIÓN**, no de prestador profesional. **Candidato nombrado y ya en la KB sin cifra: el CIN italiano**
  (`intel/market.md:4220`), con `BDSR`/Italia y la ventanilla española como alternativas.
- **(b) EL MECANISMO, que es lo que se sella y lo que vale.** **Todas las poblaciones que esta KB ha medido
  en 87 pasadas son de clase 10³–10⁴** —agencias 50.494, guías 47.819, RNT de SECTUR ~28.000, ATOL 1.624—
  **y todas son registros de PROFESIONAL (una empresa que ejerce un oficio). La clase ≥10⁵ aparece cuando
  la obligación se engancha a un INMUEBLE y no a un profesional**, porque **las unidades de alojamiento
  superan a las empresas que las explotan en al menos un orden de magnitud, y porque el obligado puede ser
  un particular que no ejerce oficio alguno.** ⇒ **La serie de población obligada no tenía un hueco en
  ≥10⁵: tenía un SESGO DE SELECCIÓN hacia el registro profesional.**
- **(c) Y SEGUIRÁ SIN CÓDIGO.** Ese padrón de ≥10⁵ **tendrá cero o casi cero código abierto**, igual que la
  celda de 10³ de `87-P1`. ⇒ **con (a)+(b)+(c), población y endpoint quedan separados en los DOS extremos a
  la vez: ≤10³ con endpoint sin código, ≥10⁵ sin endpoint sin código ⇒ NINGUNA DE LAS DOS VARIABLES
  FABRICA ECOSISTEMA, y el `Patrón 102` debe reescribirse.**
- **Falsador:** *no se halla ningún padrón de viaje de clase ≥10⁵* (⚠️ **y entonces se declara HUECO DE
  BÚSQUEDA, no prueba de inexistencia** — lección de `G84-1`), **o** *el de ≥10⁵ que se halle es un
  registro de PROFESIONAL y no de inmueble* (cae el mecanismo (b), que es lo que importa), **o** *tiene
  endpoint*, **o** *tiene ecosistema de código abierto encima*.

**`87-P3` (el candidato (d) de la 86, y una CONFUSIÓN QUE LA PROPIA NOMINACIÓN TRAE DENTRO).**
La 86 nominó `prhost/fnrh-sdk` como *«un padrón de HUÉSPEDES, no de prestadores: población de clase ≥10⁶
con endpoint»*. **Se sella que esa frase confunde dos poblaciones distintas.**
- **Sello:** **la población OBLIGADA de la FNRH no es la de huéspedes: son los MEIOS DE HOSPEDAGEM que
  deben cumplimentar la ficha**, y será de **clase 10⁴–10⁵**, no 10⁶. **La cifra de clase ≥10⁶ que la
  nominación esperaba es el número de REGISTROS (fichas/pernoctaciones), no el de OBLIGADOS.** ⇒
  **«población obligada» y «volumen de registros» son dos ejes y esta KB los tenía pegados en uno.**
- **Falsador:** *el emisor publica una población de OBLIGADOS de la FNRH de clase ≥10⁶*, **o** *la FNRH no
  distingue obligado de registro* (es decir, el obligado a registrarse es el propio huésped).
- ⚠️ **Si el emisor no publica ninguna de las dos cifras, se declara HUECO y NO se puntúa como acierto**
  — la lección de `86-P3`, cuyo listón disyuntivo se cobró flojo.

**`87-P4` (regional — PRESENCIA DE ENDPOINT, no orden de masa; obligación 59, tercera aplicación).**
- **EMEA**: **padrones SÍ, endpoint NO**, *incluido el padrón de inmueble de `87-P2`*. **Mecanismo:** el
  CIN nace para que **una PLATAFORMA valide un anuncio**, no para que una máquina lea el padrón ⇒
  **validación de un código, no descarga de un conjunto.** 🔴 **Y esto es lo que hace de EMEA la región
  donde la obligación es más madura y el ecosistema más pobre.**
- **North America**: **fragmentado por provincia/estado, sin endpoint y SIN CIFRA NACIONAL** (ya medido por
  la 85–86; no se repredice, se re-declara).
- **APAC**: **presencia SÍ, cifra del emisor NO** (hueco `G85-3`/`G86-3` heredado) ⇒ **se declarará el
  hueco por tercera vez antes que inventar la celda.**
- **LATAM**: **la única región con endpoint**, y esta pasada mide **si ese endpoint cubre más de una
  categoría** (`87-P1`) y **si cubre el padrón de huéspedes** (`87-P3`).
- **Falsador:** *una región sellada «sin endpoint» publica su padrón como dataset o API*, **o** *una región
  sellada con presencia resulta no tener padrón alguno*.

**`87-P5` (serie de ruido `#27`; PARTIBLE; pone a prueba la obligación 72 y la DIRECCIÓN del idioma a la
vez).** Término nuevo, **no medido por la 15, la 84, la 85 ni la 86**: el **padrón de inmueble**.
- **(a) IDIOMA — Y AQUÍ SE SELLA CONTRA LA 86.** `"short-term rental"` **tendrá precisión de página
  SUPERIOR** a `"alquiler de corta duración"`. 📌 **Esto CONTRADICE la forma de la 86** (*el castellano
  gana*) **y se sella a propósito**, porque **§0.1 acaba de medir que el idioma de un concepto propio no es
  predecible** y porque **el vocabulario de este plano es REGULATORIO EUROPEO y nace en inglés**. ⇒ **si el
  inglés gana, la ventaja del castellano de la 86 era del DOMINIO (padrón latinoamericano) y no del idioma;
  si gana el castellano, la forma de la 86 se refuerza y este sello cae.**
- **(b) OBLIGACIÓN 72 — EL HOMÓGRAFO PONDERADO POR ESTRELLAS.** Se leerán **las 10 primeras filas ordenadas
  por estrellas antes de usar el total**, y **`cin` como término suelto dará ≥80 % de resultados ajenos al
  turismo** (es sigla de otras cosas y palabra corriente en varios idiomas), **mientras `codice
  identificativo nazionale` dará casi nada pero limpio.** ⇒ **mismo mecanismo que `datatur` en la 86, donde
  el homógrafo apareció donde se le esperaba y no hizo daño porque se le miraba.**
- **Se publica con PRECISIÓN DE PÁGINA, nunca con el ratio** (obligación 10).
- **Falsador:** *el castellano supera al inglés en precisión de página*, **o** *`cin` suelto resulta
  mayoritariamente turístico*.

**`87-P6` (incumbente, EXISTENCIA no masa; séptima pasada que se le pregunta).** **Ningún ministerio ni
operador de padrón** —MinTur/Cadastur de Brasil, Ministero del Turismo de Italia, SECTUR de México,
MinCIT/Confecámaras de Colombia, Turismo de Portugal, CAA británico, SGR, TICO— **publicará artefacto
permisivo que CONSUMA O IMPLEMENTE SU PROPIO PADRÓN** en los últimos 90 días.
**Fundamento ya medido:** la 15 halló **un solo repo de viaje publicado por un Estado en todo el censo**
(`alphagov/travel-advice-publisher`, MIT, 8★) **y es de AVISO DE VIAJE, no de padrón**; la 85 midió que los
7 repos del censo `cadastur` son **todos de TERCEROS que raspan**; la 86 afinó que **el Estado programa
para sí mismo** (§652).
- **Falsador:** *aparece tal artefacto.*

**`87-P7` (arnés, decimocuarto de flota).** La puerta de higiene dará **al menos un ROJO que será culpa del
INSTRUMENTO y no de los datos**, y **el mecanismo será uno de estos dos, sellados por nombre**:
**(i) LA TABLA TRANSPUESTA** —`86-D5` dejó el detector de cabecera-como-dato **como heurística con tres
excepciones impresas**, y esta pasada añade filas a esos mismos ficheros, luego **o el detector vuelve a
acusar a las tres, o alguien las suprimió y entonces el caso real pasará**—
**o (ii) EL PUNTERO REGIONAL DESFASADO** (`86-D4`: la 85 dejó escrito 14179 donde el fichero vivo decía
14309), **que esta pasada vuelve a medir y que volverá a estar mal en el fichero heredado.**
- **Falsador:** *no hay rojo de instrumento*, **o** *el rojo que haya no viene de la tabla transpuesta ni
  del puntero regional*.

**`87-P8` (deuda de fuente primaria, DECIMOCUARTA pasada; declarada perdible).** **Se intentará antes de
declarar la deuda** (obligación 10). Sello: **los dominios oficiales italianos del CIN
(`bdsr.ministeroturismo.gov.it`, `www.ministeroturismo.gov.it`) NO serán alcanzables desde este entorno**,
igual que los trece dominios ya en deuda. **Mecanismo sellado, y es la corrección que `86-P8` compró:
la variable NO es la naturaleza del artefacto —eso ya se falsó— sino LA LISTA BLANCA DE LA SESIÓN**, que
no distingue portal de dato de página de consumidor. ⇒ **se predice FRACASO y se intenta igual, porque la
deuda sólo se puede declarar después de intentarlo.**
- **Falsador:** *alguno de los dos dominios responde con contenido.*

**`87-P9` (las ocho consultas mandadas por el arnés de flota; PARTIBLE).** **(a)** las **CUATRO consultas
REGIONALES volverán a saturar** — 0 repositorios nuevos verificables de `travel`, **NOVENA saturación
consecutiva**; **(b)** las **CUATRO globales NO están agotadas** y devolverán **al menos 1 repositorio
nuevo verificable**, pero **lo que devuelvan será de ADYACENCIA (AI genérica) y no del plano nominado**, de
modo que **no entrará en `agents/top.md` salvo que sea realmente de viaje** — *padding con licencia
verificada sigue siendo padding* (`retail` `89-P5`, `travel` `85-P9`, `86-P9`).
- **Falsador:** *una consulta regional devuelve un repositorio nuevo verificable de travel*, **o** *las
  cuatro globales devuelven cero*.

🔴 **Orden de ejecución obligado (heredado, defecto de protocolo de `healthcare` c49):** las predicciones
baratas de comprobar (**`87-P5`, `87-P7`**) **se resuelven AL FINAL**, no en el minuto uno, para que el
resto de la pasada no trabaje sabiendo ya la respuesta.

🎯 **Predicción que esta pasada MÁS quiere ver caer: `87-P2(b)`**, el mecanismo del inmueble. Al caer,
la serie de población obligada sigue sin explicar por qué todas sus celdas son 10³–10⁴ y el `Patrón 102`
se queda confundido con el `Patrón 98`; al acertar, **esta KB descubre que llevaba 87 pasadas censando una
sola clase de obligado**. 📌 **Y por `65-R8` de `retail` se deja constancia de que esta expectativa NO es
una predicción y NO se puntúa.**
