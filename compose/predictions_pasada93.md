# Sobre de predicciones — pasada 93 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y ANTES del primer
`git clone` de un ARTEFACTO MEDIDO.** 🔴 **Y una precisión que esta pasada declara en vez de heredar una
frase cómoda: la 92 escribió «antes del primer `git clone`» a secas, y eso no puede ser literal —el clon de
`gmilano/travel-kb` precede necesariamente a todo, porque sin él no se conocen ni las convenciones ni el
fichero donde se escribe el sello.** Lo que de verdad se sella antes es **el clon de los artefactos que son
el CANAL DE MEDIDA** (`MobilityData/mobility-database-catalogs` y `public-transport/transitous`): esos dos
**no se han clonado todavía** al escribir este byte. **Sellar después de clonarlos sería sellar sabiendo.**

Plano nominado por la pasada 92 (§706, literal): **¿ES UN FALLO DE DISEÑO O UN FALLO DE RELLENO? EL ESQUEMA
DECIDE QUÉ SE PUEDE ARREGLAR CON UN PR.**

Pregunta falsable heredada, literal: ***¿define el esquema del catálogo (`schemas/*.json`) algún formato,
validación o enumeración para el campo de licencia — y si no lo define, lo definió ALGUNA VEZ en los 57
puntos de la serie?***

Por qué importa, en palabras de la propia 92 (§706): §701 mide **0 identificadores SPDX en 57 puntos
mensuales** y §702 mide **el suelo norteamericano plano durante cinco años**. 🔴 **Pero la 92 midió EL DATO y
no miró EL ESQUEMA, y de eso dependen dos encargos completamente distintos:** si el esquema **no valida ni
pide** SPDX, el 0 % es un **fallo de DISEÑO** y se arregla con **un PR al esquema y a la guía de
contribución** (coste: **días**); si el esquema **sí** admite o valida SPDX y nadie lo usa, es un **fallo de
RELLENO** y hay que **convencer a 327 proveedores uno a uno** (coste: **años, o nunca**).

Reglas de sellado vigentes: **(53, reconfirmada 79–92) SE SELLAN FORMAS, NO CIFRAS** — donde se sella una
cifra se declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`) Séllense
predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU AFIRMACIÓN.**
**(obligación 76) UN FALSADOR SE REDACTA TAN ANCHO COMO SU AFIRMACIÓN.** **(obligación 59) NO SE SELLA UN
ORDEN REGIONAL SOBRE UN PLANO SIN ATRIBUCIÓN REGIONAL.** **(obligación 82) TODO «NO EXISTE» SE ESCRIBE «NO
EXISTE O ES PRIVADO»**, y **VACÍO es estado propio, distinto de MUERTO.** **(obligación 87) «PUBLICADA» SE
COMPRUEBA EN TRES PREDICADOS: PUBLICADA, RECUPERABLE y CONCEDIDA.** **(obligación 94) LA PREGUNTA DE
DILIGENCIA ES «¿HACIA DÓNDE APUNTA LA INTERFAZ, QUIÉN SE QUEDA EL VALOR, Y PUEDE ESE ALGUIEN USARLA
LEGALMENTE?»** **(obligación 92) ROJOS POR OTRO MECANISMO QUE EL NOMBRADO SE PUNTÚAN COMO FALLO.**

🔴 **(obligación 106, NUEVA de la 92, `92-D3`) UN EXTREMO DE SERIE EXIGE DENOMINADOR MÍNIMO DECLARADO EN EL
SOBRE** ⇒ **`n_min = 100`, SELLADO AQUÍ Y AHORA**, no elegido después de ver los datos. **Implementado en
código**: `extremo_de_serie()` en `compose/pasada93_sonda_virginidad.py` **no devuelve una proporción por
debajo del umbral — devuelve `INPUNTUABLE` con el umbral dentro de la cadena**, y **`HUECO` (denominador 0)
es un estado DISTINTO de `INPUNTUABLE`**. **6 familias de autotest, la frontera inclusiva incluida.**
🔴 **(obligación 107, NUEVA de la 92, `92-D2`) LA CONDICIÓN DE ÉXITO DEBE CORRESPONDER A LA AFIRMACIÓN,
CLÁUSULA POR CLÁUSULA** ⇒ **cada predicción de esta pasada lleva su conteo de cláusulas en la §3 y ninguna
comprobación se da por buena mirando menos cláusulas de las que afirma.**
🔴 **(obligación 108, NUEVA de la 92, `92-D1`) UN CAMPO SE INDEXA POR NOMBRE, NUNCA POR REBANADA** ⇒ **ni una
rebanada posicional sobre una tupla de medida en todo el instrumental de esta pasada.**
🔴 **(obligación 109, NUEVA de la 92, §704) UNA SONDA DE CONCESIÓN SONDEA TAMBIÉN LA *HISTORIA* DEL CANAL**
⇒ **si esta pasada abre algún cuerpo nuevo, se feche el canal, no sólo se lea.**
🔴 **(obligación 104) UNA PROPORCIÓN SE PUBLICA CON SU DENOMINADOR PEGADO** ⇒ heredada como código, sin
reescribirla. **(obligación 105) UNA CONCLUSIÓN REGIONAL SE CONFIRMA EN UN SEGUNDO ARTEFACTO DE OTRO DUEÑO**
⇒ **`93-P3` ES literalmente eso: el plano se mide en el catálogo y se contrasta en `transitous`.**
🔴 **(obligación 96) UNA PASADA QUE AÑADE UN CHEQUEO PREDICE SUS ROJOS DESDE EL CHEQUEO NUEVO** ⇒ **`93-P5`
nombra el chequeo 11 y predice desde él.**
🔴 **(`retail` `89-P1`, importada explícitamente) NO SE SELLA UNA COTA DE CONCENTRACIÓN SOBRE UNA TAXONOMÍA
CON CLASE RESIDUAL** ⇒ **`93-P4` EXCLUYE de su cota la clase «cero declaraciones» y la cuenta aparte.**

## 0. Lo que YA está medido antes de sellar (estado de partida, NO predicción)

### 0.1 Virginidad de la nominación — `compose/pasada93_sonda_virginidad.py`

Contra `git show HEAD:` (obligación 25 / `62-L3`), **25 términos en cuatro ejes**, anclaje en los dos
extremos y plegado de tildes, corpus **6.660.112 B** en 8 ficheros, **3.416 cabeceras indexadas**.
**CONTROLES INVENTADOS: VERDE 3 · ROJO 0. LOS CUATRO EJES CONCLUYENTES** (`esquema` **483** pega `ESQU`,
`licencia` **4.249** pega `CONT`, `feed` **119** pega `COMP` y `australia` **131** pega `PROC`).

🔧 **Obligación 83 cumplida por quinta vez, y esta vez estrena `extremo_de_serie()`: la obligación 106 HECHA
CÓDIGO. 53 familias verdes en SIETE funciones, salida 1.**

| término | eje | prosa | token | cabecera | veredicto |
|---|---|---:|---:|---:|---|
| `validacion del campo` | ESQU | **0** | 0 | 0 | ✅ **VIRGEN** |
| `enumeracion spdx` | ESQU | **0** | 0 | 0 | ✅ **VIRGEN — la pregunta misma, y no existe en 92 pasadas** |
| `pull request al esquema` | CONT | **0** | 0 | 0 | ✅ **VIRGEN — la PALANCA del mundo A, nunca escrita** |
| `contraste de esquemas` | COMP | **0** | 0 | 0 | ✅ **VIRGEN** |
| `esquema del catalogo` | ESQU | 1 | 1 | **0** | 🔴 **candidato (a): UNA mención, cero cabeceras** |
| `guia de contribucion` | CONT | 1 | 1 | **0** | 🔴 **candidato (b): UNA mención, cero cabeceras** |
| `proceso de aportacion` | PROC | 1 | 1 | **0** | 🔴 **candidato (d): UNA mención, cero cabeceras** |
| `json schema` | ESQU | 3 | 3 | **0** | 🔴 **citado 3 veces, nunca titulado** |
| `fallo de relleno` | ESQU | 3 | 3 | **0** | 🟡 lo escribió la propia 92 al nominar |
| `contributing.md` | CONT | 3 | 3 | **0** | 🔴 **el fichero del candidato (b), citado y nunca abierto** |
| `fallo de diseno` | ESQU | 4 | 4 | **0** | 🟡 lo escribió la propia 92 al nominar |
| `schemas/` | ESQU | 5 | 5 | **0** | 🔴 **LA RUTA MISMA: 5 menciones, CERO cabeceras** |
| `au-nsw` | PROC | 6 | 6 | **0** | 🔴 **candidato (d), nunca titulado** |
| `spdx-identifier` | COMP | 12 | 12 | **0** | 🟡 citado 12 veces, nunca titulado |
| `texto libre` | ESQU | 25 | 25 | 0 | 🟡 citado, nunca titulado |
| `transitous` | COMP | 69 | **67** | **2** | 🔴 **OCUPADO — leídas las 2; divergencia LEÍDA (ver abajo)** |
| `japon` | PROC | **269** | 269 | **5** | 🔴 **OCUPADO — leídas las 5, ninguna es sobre el esquema** |

🔑 **HALLAZGO CENTRAL DE LA SONDA, Y ES LA CUARTA VUELTA DE LA MISMA FORMA (89, 90, 91, 92): EL EJE DEL
ESQUEMA ESTÁ VACÍO DE CABECERAS.** Los **ocho** términos de `ESQU` suman **41 menciones y CERO cabeceras**,
con el positivo vivo a **483 menciones y 22 cabeceras**. 📌 **Esta KB ha medido 92 veces QUÉ licencia lleva un
artefacto, una vez CUÁNDO empezó a llevarla (la 92), y ni una sola vez SI EL FORMULARIO SIQUIERA LA PIDE.**
⇒ **La variable de esta pasada no es un hueco de cobertura: es la CAUSA del hueco que las 92 anteriores
midieron.**
📌 **Y `schemas/` sigue en 5 menciones y cero cabeceras después de que la 92 lo nombrara como candidato (a):
se hereda ya nombrado, igual que la 92 heredó `mobility-database-catalogs` de la 91 y la 91 `napcore` de la
90.**

🔴 **LA OBLIGACIÓN 97 MUERDE POR TERCERA PASADA, Y LAS 32 DIVERGENCIAS ESTÁN LEÍDAS:** de los 25 términos,
**dos divergen entre anclaje de PROSA y de TOKEN** — `transitous` **69 → 67** y `licencia` **4.249 → 4.219**.
**Leídas las 32: las TREINTA Y DOS son identificadores de código en `snake_case`** — las 2 de `transitous`
son **`pasada92_serie_transitous`** (el instrumento de la 92, citado en dos ficheros) y las 30 de `licencia`
son nombres de función y de fichero (`invariante_licencia` ×7, `locus_licencia` ×6,
`pasada79_licencia_por_titulo` ×3, `normalizar_licencia` ×2, `familia_licencia` ×2, `licencia_del_dato` ×2,
y 8 más con una ocurrencia).
🔑 **Ninguna de las 32 es una mención en prosa de lo que el término nombra.** ⇒ **El anclaje de prosa habría
contado el instrumental de esta KB como si fuera su objeto de estudio.** 📌 **La 91 cazó esta clase con 4
rutas de fichero, la 92 con 13 nombres de columna, y la 93 con 32 nombres de función: la clase no se agota,
y por eso la obligación es permanente y no un arreglo.**

⛔ **MEDIDO Y NO VIRGEN, NO SE REABRE:** lo heredado de la 74–92, **la serie entera del catálogo (57 puntos,
0 SPDX, ALGO 22,96 %→39,02 %, RESOLUBLE 2,62 %→5,55 %)**, **las cuatro series regionales (NA +0,15 pp ·
EMEA +3,14 con máximo 13,92 % en 2024-08 · APAC +9,25 · LATAM +2,86)**, **la serie de `transitous` (35
puntos, 4,35 %→35,09 %)**, **el commit `c490a518` (+591/1.514 = 39,0 %)**, **`feeds/fr.json` 985/1.080 =
91,2 % y 65,1 % del total**, **`feeds/jp.json` 3/670**, **`au-nsw` 131/131**, **la adopción de REUSE el
2024-02-10 por `.reuse/dep5`**, **`entur/osm-to-netex` EUPL-1.2 (13.793 B)**, **las 54 ausencias de
`location` en `gtfs/realtime`** y **los tres MIT re-verificados al byte (1.070 · 1.072 · 1.069 B)**.
🔴 **CONSECUENCIA DE SELLADO, DECLARADA:** **la concentración de `fr.json` está medida y por eso NO se puede
sellar.** Lo único sellable del candidato (d) es **la FORMA DE LA DISTRIBUCIÓN sobre los ficheros que
superan `n_min`**, y por eso `93-P4` habla de modos y no de Francia.

### 0.2 La serie de ruido de `travel` — rótulo resuelto, no heredado

`compose/pasada84_auditoria_ruido.py` re-ejecutado contra `HEAD`: la **línea viva** del rótulo
`Serie de ruido` es **#10 … #32 (p92)** — **23 ids**. Se aplica la acotación sellada por la 84: **primero el
RÓTULO, después el máximo DENTRO de la línea.** ⇒ **esta pasada emite `#33`**, comprobado **sin colisión**
(`#33` aparece **0** veces en los 8 ficheros).

🔴 **EL CAMPO DE FLOTA MIENTE POR NOVENA PASADA CONSECUTIVA:** `noise_series_by_industry.travel` lee **23** y
el máximo local de la línea viva es **32** — **9 ids POR DEBAJO**. Leer el campo solo habría re-emitido
`#24`…`#32`, **nueve ids ya en uso**. ⇒ **Regla, ahora medida por décima vez en la flota: publíquese desde
max(campo, máximo local LEÍDO EN LOS FICHEROS) + 1 = max(23, 32) + 1 = 33.**

### 0.3 La guarda de idempotencia — medida, no supuesta (obligación 12 / 14)

`pasada 93` aparece **1 vez** en `HEAD` antes de escribir un byte, **y se leyó**:
`intel/market.md:20370` (*`## Regional-insert pointer — pasada 93`*, el puntero que dejó la 92).
✅ **Es una REFERENCIA HACIA ADELANTE de la pasada 92, no una pasada 93 ya escrita.**
📌 **Cero homógrafos de flota por cuarta pasada consecutiva, y la causa sigue siendo que `retail` no ha
llegado a su 93 — no un arreglo. `retail` cerró su pasada 89 hace tres turnos de rotación.**

### 0.4 Las fronteras regionales — medidas en el fichero VIVO antes de sellar (obligación 85)

| frontera | el puntero de la 92 declaró | medido ahora en el fichero vivo | desfase |
|---|---:|---:|---|
| `### North America` | 562 | **562** | ✅ **0** |
| `### EMEA` | 3.787 | **3.787** | ✅ **0** |
| `### APAC` | 7.817 | **7.817** | ✅ **0** |
| `### LATAM` | 11.436 | **11.436** | ✅ **0** |
| `## Posicionamiento Globant` | 15.333 | **15.333** | ✅ **0** |
| **TOTAL de líneas** | *(no declarado: la 92 lo declaró no heredable)* | **20.395** | — |

✅ **SEXTA PASADA CONSECUTIVA CON DESFASE CERO EN LAS CUATRO FRONTERAS, y la SEGUNDA en que también acierta
`## Posicionamiento Globant`: CINCO de CINCO por segunda vez.** 🔑 **Y nótese que la corrección de `92-D5`
funcionó: la 92 midió sus nueve cifras de SALIDA en vez de estimarlas, y por eso las cinco se heredan
exactas.** ⇒ **§694 confirmado por quinta vez: se heredan las FRONTERAS, se re-mide el TOTAL.**

## 1. Predicciones selladas

**`93-P1` — EL ESQUEMA NO LO PIDE, Y NUNCA LO PIDIÓ. PARTIBLE EN DOS.**
**(a)** En `MobilityData/mobility-database-catalogs`, el artefacto de esquema que gobierna una ficha de
fuente **no define para el campo de licencia ninguna enumeración, ningún patrón de formato y ninguna
validación de tipo SPDX** en `HEAD` (clase: **cero restricciones de clase SPDX**, no «pocas»).
**(b)** Y **nunca lo definió**: recorriendo la historia git de ese o esos ficheros de esquema, **en ningún
punto** aparece una enumeración o patrón SPDX para el campo de licencia (clase: **0 en todos los puntos**).
⇒ **El mundo que esto describe es el mundo A: el formulario nunca pidió el permiso, y por eso 57 puntos
mensuales de cero no son desidia de 327 proveedores sino un campo que nadie les obligó a rellenar.**
🔴 **FALSADOR (las 3 cláusulas):** (1) `HEAD` **sí** define enumeración, patrón o formato para el campo de
licencia, **o** (2) **algún** punto histórico lo definió *(y entonces el mundo es una REGRESIÓN: el catálogo
SUPO pedirlo y dejó de hacerlo, que es peor y es una historia que contar aguas arriba)*, **o** (3) **el
artefacto de esquema no se puede localizar o su historia no se puede recuperar** *(y entonces se declara
HUECO y se escribe como hueco, nunca como cero — obligación 59)*.

**`93-P2` — LA GUÍA DE CONTRIBUCIÓN TAMPOCO LO PIDE (candidato (b)).**
El documento de contribución del mismo repositorio (`CONTRIBUTING.md` o el que haga sus veces, **localizado
por sondeo y no supuesto**) **no pide al aportante un identificador de licencia** como campo requerido
(clase: **cero menciones de SPDX o de identificador de licencia en calidad de requisito**; una mención
puramente descriptiva NO cuenta como pedirlo, y se dirá cuál es cuál).
⇒ **Junto con `93-P1` cierra el mundo A en los DOS sitios donde un aportante mira: el esquema que valida y
el texto que instruye. Si los dos callan, el PR tiene que tocar los dos.**
🔴 **FALSADOR (las 2 cláusulas):** (1) la guía **sí** lo pide como requisito, **o** (2) **no existe o es
privado** un documento de contribución en el repositorio *(y entonces esta predicción es HUECO, no acierto:
la ausencia del documento apoyaría el mundo A pero NO es lo que esta cláusula afirma — obligación 107)*.

**`93-P3` — 🥇 EL CONTRASTE LIMPIO, Y PUEDE TUMBAR LA PROPIA DICOTOMÍA QUE HEREDO.**
En `public-transport/transitous` —el artefacto que **sí** llega a **1.514/4.315 = 35,09 %**— el esquema o
mecanismo de validación que gobierna `feeds/*.json` **TAMPOCO impone un identificador SPDX** (clase: **cero
imposición**, en el mismo predicado con que se mide el catálogo en `93-P1(a)`).
⇒ 🔑 **Si acierta, la dicotomía de la nominación es FALSA: dos esquemas que no validan nada producen 0 % y
35 %, y entonces el 35 % no lo explica el formato sino QUIÉN RELLENA. El entregable deja de ser «un PR al
esquema» y pasa a ser «copiar el proceso de aportación del que funciona».** **Si cae, el esquema ES la
palanca y el PR es la respuesta, que es lo que la 92 esperaba.**
**Obligación 105 declarada de antemano:** esta es la confirmación en **un segundo artefacto de OTRO DUEÑO y
OTRO MÉTODO** que la obligación exige, y se sella como predicción propia en vez de como comprobación
accesoria.
🔴 **FALSADOR (las 2 cláusulas):** (1) el esquema o validación de `transitous` **sí** impone o valida SPDX,
**o** (2) **no existe o es privado** un artefacto de esquema o validación recuperable en `transitous` *(y
entonces HUECO: la comparación no se puede hacer y se dice, no se sustituye por una impresión)*.

**`93-P4` — `G92-1`: LA DECLARACIÓN ES TODO-O-NADA POR FICHERO, Y ESO SEÑALA AL APORTANTE, NO AL FORMATO.**
Entre los `feeds/*.json` de `transitous` **con al menos `n_min = 100` fuentes Y al menos un
`spdx-identifier`** —es decir, **EXCLUYENDO ENTERA la clase residual «cero declaraciones», que se cuenta
aparte y NO entra en la cota**— **al menos la mitad superan el 80 % de cobertura** (clase: **mayoría en el
modo alto**, no «muchos»).
⇒ **Australia (131/131) y Japón (3/670) viven bajo EL MISMO esquema. Si la cobertura por fichero es
bimodal y no continua, la variable que la explica es el aportante y su proceso, y eso es replicable; si es
continua, hay un gradiente de fricción y entonces sí hay algo que arreglar en el formato.**
🔴 **FALSADOR (las 2 cláusulas):** (1) **menos de la mitad** de esos ficheros superan el 80 % *(hay banda
intermedia poblada: gradiente, no bimodalidad)*, **o** (2) **menos de 3 ficheros** cumplen «≥ 100 fuentes y
≥ 1 `spdx-identifier`» *(y entonces la forma de la distribución no es medible: HUECO, no acierto)*.
📌 **`retail` `89-P1` importada y aplicada: la clase residual se cuenta APARTE y se publica, precisamente
para que la cota no se cumpla sola por el peso del catch-all.**

**`93-P5` — ARNÉS, Y SE PREDICE DESDE EL CHEQUEO NUEVO (obligación 96).**
El chequeo nuevo de esta pasada es **el chequeo 11 de la puerta: la obligación 106 hecha código — toda fila
NUEVA que publique una COMPARACIÓN ENTRE DOS PUNTOS DE UNA SERIE (una flecha entre dos valores, o un delta
en puntos porcentuales) debe llevar LOS DOS DENOMINADORES en la misma expresión**. Se predice: **el chequeo
11 saca AL MENOS UN ROJO sobre filas NUEVAS de esta misma pasada** (clase: **≥ 1**), **y el mecanismo
nombrado es «un extremo de serie publicado sin el denominador de ESE extremo pegado»** — no el recuento.
🔴 **FALSADOR (las 2 cláusulas):** (1) el chequeo 11 saca **cero** rojos sobre filas nuevas, **o** (2) saca
rojos pero **por otro mecanismo** que el nombrado *(y por obligación 92 eso se puntúa como FALLO aunque haya
rojos)*.

**`93-P6` — EL CANAL DE CLONADO SE SOSTIENE, Y LA API SIGUE CERRADA.**
`git clone` de un repositorio **NO adjunto a esta sesión** vuelve a funcionar para los dos artefactos del
plano, **mientras `gh api repos/{slug}` sigue devolviendo 403**.
⇒ **Es la predicción de la que depende la puntuabilidad de `93-P1` a `93-P4`, y por eso se sella explícita
en vez de darse por supuesta.**
🔴 **FALSADOR (las 2 cláusulas):** (1) **alguno** de los dos clones es rechazado, **o** (2)
`gh api repos/{slug}` responde **200**.

**`93-P7` — DEUDA DE FUENTE PRIMARIA, VIGÉSIMA PASADA.**
**Ninguno** de los dominios de portal del plano (`napcore.eu`, `mobilithek.info`, `transportdata.gov.uk`,
`transmodel-cen.eu`, `data.gouv.fr`) responde desde este entorno, mientras un control positivo sí.
🔴 **FALSADOR (1 cláusula):** **alguno** responde.

**`93-P8` — SATURACIÓN, DÉCIMA PASADA, Y AHORA EN LOS DOS CANALES A LA VEZ.**
Las **ocho** consultas del arnés —las cuatro REGIONALES **y las cuatro GLOBALES**— devuelven **CERO**
repositorios de viaje nuevos y verificables que no estuvieran ya en esta KB (clase: **0 nuevos entre las
ocho**). **La 92 cerró la «reapertura global» que la 90 declaró; esta pasada sella que el cierre se
sostiene.**
🔴 **FALSADOR (1 cláusula):** **alguna** de las ocho devuelve **≥ 1** repositorio verificable que **no** esté
ya en esta KB.
📌 **Y por `92-D6` se declara de antemano el método: antes de escribir «nuevo» sobre cualquier repositorio se
corre el CHEQUEO 6 de la puerta, que imprime LOS DOS recuentos. La sonda de virginidad NO protege de esto,
porque mide el plano y no los nombres.**

## 2. AUDITORÍA DE LA OBLIGACIÓN 81 — ¿saldría cada predicción igual de verdadera en los dos mundos?

| pred. | el mundo A | el mundo B | ¿distingue? |
|---|---|---|---|
| `93-P1(a)` | el esquema no pide licencia | el esquema la pide y la valida | ✅ **sí** — y la cota es **cero restricciones**, no «pocas» |
| `93-P1(b)` | nunca la pidió | la pidió y dejó de pedirla (REGRESIÓN) | ✅ **sí** — y el mundo B es **peor**, no el neutro |
| `93-P2` | la guía tampoco la pide | la guía la pide y nadie obedece | ✅ **sí** — y separa «menciona» de «exige» de antemano |
| `93-P3` | dos esquemas mudos, 0 % y 35 % ⇒ **la dicotomía heredada es falsa** | el esquema de `transitous` sí valida ⇒ el PR es la palanca | ✅ **sí** — **y puede tumbar la propia nominación que ejecuta** |
| `93-P4` | bimodal ⇒ la variable es el APORTANTE | continuo ⇒ hay fricción de formato que arreglar | ✅ **sí** — y excluye el catch-all para que la cota pueda fallar |
| `93-P5` | ≥1 rojo POR EL MECANISMO NOMBRADO | cero rojos, o rojos por otra causa | ✅ **sí** — y acepta de antemano que rojos con mecanismo errado es FALLO |
| `93-P6` | el clon funciona, la API no | el clon falla, o la API responde | ✅ sí |
| `93-P7` | portales 403 | alguno responde | ✅ sí |
| `93-P8` | las ocho a cero | alguna devuelve algo nuevo | ✅ sí |

🔴 **Lo que esta auditoría CAMBIÓ antes de sellar, y por eso existe:** `93-P2` llevaba escrito *«no menciona
SPDX»*. **Una guía puede mencionarlo descriptivamente («si la fuente tiene licencia, se indica aquí») sin
pedirlo nunca, y las dos lecturas son el mismo mundo para el aportante pero mundos distintos para el
veredicto.** Se sustituyó por **«no lo pide COMO REQUISITO, y una mención descriptiva NO cuenta»**, con la
obligación explícita de decir cuál es cuál. **Es la familia de `88-P6` (*«permisivo»*) y de `92-P1(b)`
(*«ha crecido»*): un adjetivo que se satisface solo.**
🔴 **Y una segunda, que es la que importa:** `93-P4` llevaba *«la cobertura por fichero está concentrada en
los extremos»*. **Con la clase «cero declaraciones» dentro de la cota, eso lo cumple cualquier catálogo
disperso, porque el residual la satisface solo** — que es **exactamente `89-P1` de `retail`, una cota
cumplida al doble que no midió nada porque su taxonomía tenía catch-all.** Se reescribió **excluyendo entera
la clase cero y contándola aparte**. 📌 **Es la segunda vez que esta KB corrige un sobre citando un defecto
de OTRA industria de la flota en lugar de uno propio.**

## 3. CONTEO DE CLÁUSULAS — OBLIGACIÓN 88 HECHA ARITMÉTICA, NO INTENCIÓN

| pred. | cláusulas de la AFIRMACIÓN | cláusulas del FALSADOR | ¿cuadra? |
|---|---:|---:|---|
| `93-P1` | 3 (cero restricciones en `HEAD` · cero en todos los puntos · esquema localizable con historia) | 3 | ✅ |
| `93-P2` | 2 (no lo pide como requisito · existe un documento de contribución) | 2 | ✅ |
| `93-P3` | 2 (`transitous` tampoco impone SPDX · su esquema es recuperable) | 2 | ✅ |
| `93-P4` | 2 (≥ ½ de los no-cero por encima del 80 % · ≥ 3 ficheros cumplen el filtro) | 2 | ✅ |
| `93-P5` | 2 (≥1 rojo · por el mecanismo nombrado) | 2 | ✅ |
| `93-P6` | 2 (los dos clones funcionan · la API sigue 403) | 2 | ✅ |
| `93-P7` | 1 (ningún portal responde) | 1 | ✅ |
| `93-P8` | 1 (cero nuevos entre las ocho) | 1 | ✅ |

🔑 **Y el conteo ya pagó por cuarta pasada consecutiva: `93-P1` y `93-P2` salieron del sobre con DOS y UNA
cláusula respectivamente, y los falsadores con TRES y DOS.** Las añadidas son **«el esquema se puede
localizar»** y **«existe un documento de contribución»** — y **ninguna estaba en la afirmación**, pese a ser
**los dos supuestos de los que cuelga todo el plano**: la nominación de la 92 escribió `schemas/*.json` con
un comodín, **y un comodín no es la prueba de que el fichero exista**. ⇒ **Se añadieron como cláusulas
explícitas y el caso HUECO se declaró de antemano en las dos.**
🔴 **Y una tercera que `92-D3` obliga a escribir: `n_min = 100` queda SELLADO AQUÍ, antes de ver un solo
fichero de `feeds/`.** **La 92 cayó dos predicciones contra un denominador de dos por no haberlo hecho.**

🔴 **Orden de ejecución obligado (heredado, defecto de protocolo de `healthcare` c49):** las predicciones
baratas de comprobar (**`93-P7`, `93-P8`**) **se resuelven AL FINAL**, no en el minuto uno.
⚠️ **Excepción declarada y razonada: `93-P6` se resuelve PRIMERO**, porque es un **canal**, no un hallazgo:
si el clon no funciona, `93-P1`–`93-P4` son INPUNTUABLES y la pasada tiene que decirlo en vez de improvisar
otro plano. **Resolver un canal antes no es saber la respuesta antes: es saber si habrá respuesta.**

🎯 **Predicción que esta pasada MÁS quiere ver caer: `93-P3`.** Al caer —si el esquema de `transitous` SÍ
valida SPDX— **el mundo sería uno donde el formato explica la diferencia entre 0 % y 35 %, y entonces existe
un PR concreto, corto y copiable que mueve el sustrato de datos del transporte público mundial.** Al
acertar, **la dicotomía que esta pasada heredó se cae: dos esquemas igual de mudos con resultados opuestos
significan que la palanca no está en el formulario sino en quién lo rellena, y el entregable de Globant deja
de ser técnico y pasa a ser de PROCESO.**
📌 **Y por `65-R8` de `retail` se deja constancia de que esta expectativa NO es una predicción y NO se
puntúa.**
