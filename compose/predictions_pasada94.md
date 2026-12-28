# Sobre de predicciones — pasada 94 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y ANTES del primer
`git clone` del ARTEFACTO MEDIDO** (`Traewelling/transitous-licenses`, y `MobilityData/mobility-database-catalogs`
para `94-P5`). Se hereda literal la precisión que la 93 declaró en vez de una frase cómoda: el clon de
`gmilano/travel-kb` precede necesariamente a todo, porque sin él no se conocen ni las convenciones ni el
fichero donde se escribe el sello. Lo que de verdad se sella antes es **el clon de los artefactos que son el
CANAL DE MEDIDA**: ésos **no se han clonado todavía** al escribir este byte. **Sellar después de clonarlos
sería sellar sabiendo.**

Plano nominado por la pasada 93 (§714, literal): **¿CUÁNTAS DE LAS 211 LICENCIAS PROPIETARIAS DEL MUNDO
PERMITEN UN PRODUCTO CERRADO? EL 90,95 % DEL PERMISO REAL ESTÁ SIN CLASIFICAR.**

Pregunta falsable heredada, literal: ***de las 45 licencias propietarias definidas en `licenses.json`,
¿cuántas permiten uso comercial y redistribución en un producto cerrado — y es esa proporción distinta por
región?***

Por qué importa, en palabras de la propia 93 (§711 y §714): **211/232 = 90,95 %** del permiso resoluble del
transporte público **no es SPDX sino licencia administrativa NOMBRADA**, con **45 `proprietary_licenses`
definidas**. 🔴 **La 93 midió CUÁNTAS SON y NO QUÉ PERMITEN**, y de eso depende la única pregunta que un
cliente hace: **mundo A** (permisivas de hecho: atribución y poco más) ⇒ **el dato entra en el producto,
coste días**; **mundo B** (restrictivas de hecho: prohíben uso comercial, redistribución o derivados) ⇒ **se
aísla como servicio externo o se descarta la fuente, coste rediseño por fuente.**

Reglas de sellado vigentes: **(53, reconfirmada 79–93) SE SELLAN FORMAS, NO CIFRAS** — donde se sella una
cifra se declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`) Séllense
predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU AFIRMACIÓN.**
**(obligación 76) UN FALSADOR SE REDACTA TAN ANCHO COMO SU AFIRMACIÓN.** **(obligación 59) NO SE SELLA UN
ORDEN REGIONAL SOBRE UN PLANO SIN ATRIBUCIÓN REGIONAL.** **(obligación 82) TODO «NO EXISTE» SE ESCRIBE «NO
EXISTE O ES PRIVADO»**, y **VACÍO es estado propio, distinto de MUERTO.** **(obligación 87) «PUBLICADA» SE
COMPRUEBA EN TRES PREDICADOS.** **(obligación 94) LA PREGUNTA DE DILIGENCIA ES «¿HACIA DÓNDE APUNTA LA
INTERFAZ, QUIÉN SE QUEDA EL VALOR, Y PUEDE ESE ALGUIEN USARLA LEGALMENTE?»** **(obligación 92) ROJOS POR OTRO
MECANISMO QUE EL NOMBRADO SE PUNTÚAN COMO FALLO.** **(`retail` `89-P1`) NO SE SELLA UNA COTA DE CONCENTRACIÓN
SOBRE UNA TAXONOMÍA CON CLASE RESIDUAL.**

🔴 **(obligación 110, NUEVA de la 93, `93-D2`) UN FALSADOR SOBRE UNA RESTRICCIÓN DEBE DISTINGUIR SU
DIRECCIÓN** ⇒ **`94-P2` sella la CLASE de la restricción del README —restringe HACIA la atribución, no EN
CONTRA del uso comercial— y su falsador nombra las dos direcciones por separado.** Ésta es la obligación que
gobierna la pasada entera: *«permite»* y *«exige»* no son el mismo enunciado.
🔴 **(obligación 111, NUEVA de la 93, `93-D3`) UNA DICOTOMÍA HEREDADA ES UNA HIPÓTESIS Y SE AUDITA ANTES DE
SELLAR SOBRE ELLA** ⇒ **la tabla «mundo A / mundo B» de §714 se copia aquí COMO HIPÓTESIS, y la §2 lleva la
pregunta «¿falta un tercer mundo?» pegada a la auditoría 81.** 🔑 **Y se declara de antemano el tercer mundo
más probable: `SILENCIO` — la entrada que no dice nada en ninguna dirección, que no es ni permisiva ni
restrictiva sino NO RESUELTA, y que la 93 habría contado como «propietaria» sin distinguirla.**
🔴 **(obligación 112, NUEVA de la 93, `93-D5`/`93-D6`) UNA PROPORCIÓN SE VALIDA CONTRA SU PROPIA MAGNITUD** ⇒
**se declara AQUÍ que `45` y `211` son denominadores de COSAS DISTINTAS: 45 licencias DEFINIDAS frente a 211
fuentes que las REFERENCIAN. Ninguna cifra de esta pasada mezclará los dos sin decir cuál es cuál.**
🔴 **(obligación 113, NUEVA de la 93, `93-D7`) UNA EDICIÓN DE TEXTO SE ANCLA CON UN CONTEO DE COINCIDENCIAS**
⇒ **`assert count == 1` antes de cada `replace`; ya ejercida al ensamblar la sonda de esta pasada.**
🔴 **(obligación 114, NUEVA de la 93, `93-D4`) EL CANAL QUE PRODUCE ES EL NOMBRE ACUÑADO DE UN ARTEFACTO QUE
YA SE TIENE** ⇒ **la sonda de ruido #34 se corre ANTES que las ocho consultas, y el orden se declara aquí.**
🔴 **(obligación 106) `n_min` SELLADO** ⇒ **`n_min = 100` se mantiene PARA EXTREMOS DE SERIE.** 🔑 **Y se
declara una distinción que esta pasada necesita y la 93 no tuvo: las 45 entradas son un CENSO, no una
muestra —son la población entera—, así que la cota de `94-P3` NO necesita `n_min`: necesita que el censo esté
COMPLETO. Lo que se sella en su lugar es `n_min_clase = 20` como mínimo de entradas RESUELTAS para que la
proporción por clase se publique; por debajo, `INPUNTUABLE`.**

## 0. Lo que YA está medido antes de sellar (estado de partida, NO predicción)

### 0.1 Virginidad de la nominación — `compose/pasada94_sonda_virginidad.py`

Contra `git show HEAD:` (obligación 25 / `62-L3`), **25 términos en cuatro ejes**, corpus **6.743.047 B** en 8
ficheros, **3.458 cabeceras indexadas**. **CONTROLES INVENTADOS: VERDE 3 · ROJO 0. LOS CUATRO EJES
CONCLUYENTES** (`licencia` **4.281** pega `PERM`, `readme` **563** pega `CRIT`, `region` **1.917** pega `REG`,
`feed` **120** pega `EXP`).

🔧 **Obligación 83 cumplida por SEXTA vez: 53 familias verdes en SIETE funciones, salida 1. Y las siete se
heredan COMO CÓDIGO, sin reescribirlas (obligación 114 aplicada al instrumental, no sólo al descubrimiento).**

| término | eje | prosa | token | cabecera | veredicto |
|---|---|---:|---:|---:|---|
| `permisiva de hecho` | PERM | **0** | 0 | 0 | ✅ **VIRGEN — el mundo A, nunca nombrado en 93 pasadas** |
| `restrictiva de hecho` | PERM | **0** | 0 | 0 | ✅ **VIRGEN — el mundo B, nunca nombrado** |
| `clase de la licencia` | PERM | **0** | 0 | 0 | ✅ **VIRGEN — LA PREGUNTA MISMA** |
| `criterio de admision` | CRIT | **0** | 0 | 0 | ✅ **VIRGEN — el candidato (a) del README** |
| `corte regional` | REG | 1 | 1 | **0** | 🔴 **candidato (b): UNA mención, cero cabeceras** |
| `requisitos legales` | CRIT | 2 | 2 | **0** | 🔴 **el criterio declarado: citado dos veces, nunca abierto** |
| `sin derivados` | PERM | 2 | 2 | **0** | 🔴 **una de las tres prohibiciones: 2 menciones, cero cabeceras** |
| `proprietary_licenses` | CRIT | 5 | 5 | **0** | 🔴 **EL CAMPO MISMO: 5 menciones, CERO cabeceras** |
| `attribution_text` | CRIT | 6 | 6 | **0** | 🔴 **el campo que puede CONTENER la respuesta, nunca titulado** |
| `codigo de pais` | REG | 6 | 6 | **0** | 🔴 **el mecanismo del corte regional, citado y nunca titulado** |
| `experimento natural` | EXP | 13 | 13 | **1** | 🟡 **titulado UNA vez (89, EMEA) — otro plano** |
| `redistribucion` | PERM | 23 | 23 | **0** | 🔴 **23 menciones y CERO cabeceras** |
| `producto cerrado` | PERM | 45 | 45 | **0** | 🔴🔴 **45 menciones, CERO cabeceras: esta KB lleva 93 pasadas diciendo «producto cerrado» sin medirlo una sola vez** |
| `no comercial` | PERM | 47 | 47 | 2 | 🟡 **ocupado (57 EMEA aeronáutico; §27 cálculo de emisiones) — LEÍDAS las dos, otro plano** |
| `uso comercial` | PERM | 54 | 54 | 1 | 🟡 **ocupado (91, agents/trending) — LEÍDA, es el plano de concesión de feeds, no la CLASE** |
| `schedule` / `realtime` | EXP | 48 / 73 | 41 / 67 | 0 / 0 | 🔴 **`G93-4` citado 121 veces entre los dos y NUNCA titulado** |

🔑 **Lectura de la sonda: el plano es VIRGEN donde decide y OCUPADO donde no.** Las tres cabeceras no-cero se
leyeron (obligación 6 / `127-R4`) y **ninguna es la clase del permiso**: una es el plano de concesión de
feeds de la 91, otra el dato aeronáutico de la 57, la tercera el cálculo de emisiones de §27. 📌 **`producto
cerrado` con 45 menciones y CERO cabeceras es el hallazgo de la sonda: la KB usa la frase como premisa en sus
recetas y nunca la ha medido.**
🔧 **Obligación 97: cuatro divergencias prosa/token (`realtime` 73/67, `schedule` 48/41, `licencia`
4.281/4.250, `readme` 563/557) — el `_` decide, y se declara en vez de omitirse.**

### 0.2 La serie de ruido de `travel` — rótulo resuelto, no heredado

**Línea viva medida EN LOS FICHEROS: `#10 … #33`, uno por pasada** (`#33` = pasada 93, `repos/trending.md:107`
e `intel/trends.md:19654`). ⇒ **la pasada 94 emite `#34`.**
🔴 **El campo `travel` de `rotation.json` dice `23`: DIEZ POR DEBAJO del máximo real. Leerlo solo habría
re-emitido once ids ya en uso** — **`travel` es la QUINTA industria que pisa esta trampa** tras `gaming` (322
por debajo), `enterprise` (30 por encima), `media` (568 por debajo) y `retail` (281 por debajo). **Regla
aplicada: publicar desde max(campo, máximo local LEÍDO EN LOS FICHEROS) + 1.**
📌 **Y una distinción que `retail` no tiene: `travel` emite UN id por PASADA, no uno por fichero de
contenido.** **Además existe una numeración ANTIGUA y ABANDONADA (`#238` en la 77); no se reanuda.**

### 0.3 La guarda de idempotencia — medida, no supuesta (obligación 12 / 14)

Cabeceras `^#{2,4} .*pasada 94` en los ocho ficheros: **0 · 0 · 0 · 0 · 0 · 1 · 0 · 0**.
🔴 **La única es `intel/market.md:20590 ## Regional-insert pointer — pasada 94`: el puntero que la 93 dejó
PARA esta pasada, no contenido de la 94.**
🔑 **Y un falso positivo que se declara porque habría abortado la pasada: la cadena `pasada 94` sin anclar a
cabecera aparece 3 veces, y DOS DE ELLAS SON DE OTRAS INDUSTRIAS** — `repos/trending.md:2428` («copiado de
`media` pasada 94») y `compose/patterns.md:7342` («frente a 5 de 7 mal en `media` pasada 94»). ⇒ **La guarda
se ancla a CABECERA y al nombre propio de la sección, nunca a la cadena `pasada 94` suelta. Obligación 113
en su forma de guarda.**

### 0.4 Las fronteras regionales — medidas en el fichero VIVO antes de sellar (obligación 85)

`## Opportunities by region` **== 1 ancla**, línea **560**. Regiones `###` en **562 (NA) · 3821 (EMEA) ·
7888 (APAC) · 11541 (LATAM)**, `## Posicionamiento Globant` en **15474**, total **20.610 líneas**.
✅ **LAS CINCO COINCIDEN EXACTAMENTE con lo declarado por el puntero de la 93** ⇒ **desfase CERO heredado por
SÉPTIMA pasada consecutiva.** 🔴 **Se re-medirán DENTRO del insertador justo antes de escribir de todos
modos (obligación 85): coincidir aquí no exime de medir allí.**

## 1. Predicciones selladas

**`94-P1` — LA ENTRADA NO DICE QUÉ PERMITE. PARTIBLE EN DOS.**
**(a)** En `licenses.json` de `Traewelling/transitous-licenses`, las entradas de `proprietary_licenses`
**no llevan ningún campo legible por máquina que exprese el PERMISO** —ni uso comercial, ni redistribución,
ni derivados— en `HEAD` (clase: **cero campos de permiso**, no «pocos»; los campos que sí existen según la 93
son `identifier`, `name`, `attribution_text` y `url`, y ninguno de los cuatro es un permiso).
**(b)** Y por tanto **la clasificación NO se puede hacer desde la entrada: exige salir al texto de la
licencia** por `url` o por su `attribution_text` (clase: **la respuesta NO está en el fichero**).
⇒ 🔑 **Si acierta, el 90,95 % del permiso real del transporte público es ILEGIBLE POR MÁQUINA POR DISEÑO, y
el `Patrón 113` —«dos campos y una URL»— resulta INCOMPLETO en el eje que un cliente pregunta: resuelve
QUIÉN concede y no QUÉ concede.** **Eso corrige la propia recomendación estrella de la 93.**
🔴 **FALSADOR (las 2 cláusulas):** (1) **alguna** entrada lleva un campo de permiso legible por máquina
(booleano, enumeración o equivalente), **o** (2) `licenses.json` o el bloque `proprietary_licenses` **no
existe o es privado** en `HEAD` *(y entonces HUECO, no acierto — obligación 82)*.

**`94-P2` — 🥇 LA DIRECCIÓN DE LA RESTRICCIÓN (obligación 110, su primera aplicación).**
El criterio declarado en el README de `transitous-licenses` para que una licencia sea admitida **restringe
HACIA el permiso de redistribución, no EN CONTRA del uso comercial**: exige que la licencia **permita
redistribuir el dato**, y **no exige** que permita uso comercial (clase de la restricción: **HACIA la
redistribución**, y **silencio** sobre lo comercial).
⇒ 🔑 **Si acierta, el artefacto filtra por lo que el PROYECTO necesita (poder republicar el feed) y NO por lo
que un CLIENTE necesita (poder venderlo dentro de un producto). Son dos puertas distintas y la KB llevaba 93
pasadas tratándolas como una.**
🔴 **FALSADOR (las 3 cláusulas):** (1) el criterio **sí** exige permitir uso comercial *(restringe también EN
CONTRA de lo restrictivo, y entonces las 45 son permisivas POR CONSTRUCCIÓN y la pregunta de la nominación se
contesta sola)*, **o** (2) el criterio **no exige** permitir redistribución *(no restringe HACIA nada y el
conjunto no está filtrado en absoluto)*, **o** (3) el README **no existe, es privado o no enuncia requisito
legal alguno** *(HUECO)*.

**`94-P3` — LA COTA DE CLASE, SOBRE UN CENSO Y SIN CLASE RESIDUAL EN LA COTA.**
Clasificadas las 45 entradas en **`PERMISIVA_DE_HECHO`** (permite uso comercial **y** redistribución),
**`RESTRICTIVA_DE_HECHO`** (prohíbe alguna de las dos, o derivados) y **`SILENCIO`** (no se resuelve desde el
artefacto: el tercer mundo declarado en la cabecera), **la clase `SILENCIO` se cuenta APARTE y NO entra en la
cota** (`retail` `89-P1` importada y aplicada por segunda vez en esta KB). Sobre las **resueltas**:
**`RESTRICTIVA_DE_HECHO` NO alcanza la mayoría** (clase: **< la mitad de las resueltas**).
⇒ **Si acierta, el titular honesto no es «el 90,95 % del mundo está cerrado» sino «el 90,95 % está SIN
EXPRESAR, y lo que se resuelve se resuelve mayoritariamente a favor».** **Si cae, el presupuesto de cualquier
encargo que toque este dato lleva una línea de rediseño por fuente.**
🔴 **FALSADOR (las 3 cláusulas):** (1) `RESTRICTIVA_DE_HECHO` **alcanza o supera** la mitad de las resueltas,
**o** (2) **menos de `n_min_clase = 20`** entradas quedan resueltas *(INPUNTUABLE, y se publica como
INPUNTUABLE con el umbral pegado — no como cota cumplida)*, **o** (3) **el censo no está completo**: el número
de entradas leídas **no** es 45 *(y entonces se publica el número real y se declara que la cota es sobre OTRA
población — obligación 112)*.

**`94-P4` — EL CORTE REGIONAL SE PUEDE ATRIBUIR, Y LATAM SIGUE EN HUECO LITERAL.**
**(a)** **La mayoría** de las fuentes que referencian una licencia propietaria son **regionalmente
atribuibles por el código de país del nombre de fichero**, sin inferir ninguna (clase: **mayoría
atribuible**; `G93-3` midió 16/232 no atribuibles y esta cláusula lo afirma por el lado contrario).
**(b)** **LATAM sigue en HUECO literal: cero fuentes** en esta capa (clase: **0**, estado HUECO y no 0 %).
⇒ **Obligación 59 satisfecha de antemano: el orden regional se sella SOBRE atribución real del nombre de
fichero, nunca sobre impresión.**
🔴 **FALSADOR (las 3 cláusulas):** (1) **menos de la mitad** son atribuibles *(y entonces NO se publica orden
regional alguno: se declara el hueco)*, **o** (2) LATAM aparece con **≥ 1** fuente *(y es una BUENA noticia
que esta KB llevaba tres pasadas sin poder dar)*, **o** (3) **el nombre de fichero no porta código de país**
de forma recuperable *(HUECO)*.

**`94-P5` — `G93-4`: EL EXPERIMENTO NATURAL NO LO EXPLICA EL ESQUEMA.**
En `MobilityData/mobility-database-catalogs`, el esquema que gobierna `gtfs/realtime` y el que gobierna
`gtfs/schedule` **imponen la MISMA restricción al campo de licencia** (clase: **restricción idéntica en los
dos**, medida sobre el mismo predicado con que la 93 midió `PROHIBE_SPDX`).
⇒ 🔑 **Si acierta, la diferencia 71,97 % vs 39,02 % NO puede ser del formato y queda señalando al APORTANTE,
que es exactamente lo que `93-P3` empezó a mostrar. Si cae, hay una asimetría de esquema que nadie había
mirado y el PR aguas arriba tiene un segundo destinatario.**
🔴 **FALSADOR (las 3 cláusulas):** (1) los dos esquemas imponen restricciones **distintas** al campo de
licencia, **o** (2) **uno de los dos subcatálogos no tiene esquema localizable** *(HUECO)*, **o** (3) **los
dos comparten literalmente el mismo fichero de esquema** *(y entonces la predicción es TRIVIAL y se puntúa
como tal, no como acierto: obligación 81 aplicada a mi propia predicción)*.

**`94-P6` — ARNÉS, Y SE PREDICE DESDE EL CHEQUEO NUEVO (obligación 96, quinta vez consecutiva).**
El chequeo nuevo de esta pasada es **el chequeo 12 de la puerta: la obligación 110 hecha código — toda fila
NUEVA que publique una CLASE DE PERMISO debe nombrar, en la misma expresión, el IDENTIFICADOR de la licencia
del que se leyó y la DIRECCIÓN de la restricción**. Se predice: **el chequeo 12 saca AL MENOS UN ROJO sobre
filas NUEVAS de esta misma pasada** (clase: **≥ 1**), **y el mecanismo nombrado es «una clase de permiso
publicada sin el identificador del que se leyó pegado en la misma expresión»**.
🔴 **FALSADOR (las 2 cláusulas):** (1) el chequeo 12 saca **cero** rojos sobre filas nuevas, **o** (2) saca
rojos **por otro mecanismo** que el nombrado *(obligación 92: se puntúa FALLO aunque haya rojos)*.

**`94-P7` — DEUDA DE FUENTE PRIMARIA, VIGÉSIMO PRIMERA PASADA.**
**Ninguno** de los dominios de portal del plano (`napcore.eu`, `mobilithek.info`, `transportdata.gov.uk`,
`transmodel-cen.eu`, `data.gouv.fr`) responde desde este entorno, mientras un control positivo sí.
🔴 **FALSADOR (1 cláusula):** **alguno** responde.

**`94-P8` — SATURACIÓN, UNDÉCIMA PASADA, Y EL ORDEN INVERTIDO POR OBLIGACIÓN 114.**
Las **ocho** consultas del arnés —las cuatro REGIONALES **y las cuatro GLOBALES**— devuelven **CERO**
repositorios de viaje nuevos y verificables que no estuvieran ya en esta KB (clase: **0 nuevos entre las
ocho**), **mientras la sonda de ruido `#34` sobre el nombre propio de un artefacto que ya se tiene devuelve
AL MENOS UNO** (clase: **≥ 1**). **Las dos cláusulas van juntas a propósito: la 93 midió 8 consultas → 1
repositorio sin concesión frente a 1 sonda → 6 repositorios con 5 concesiones leídas, y esta pasada sella que
el contraste SE REPITE.**
🔴 **FALSADOR (las 2 cláusulas):** (1) **alguna** de las ocho devuelve **≥ 1** repositorio verificable que
**no** esté ya en esta KB, **o** (2) la sonda `#34` devuelve **cero** *(y entonces el canal que la 93 estrenó
no es un canal, fue una casualidad, y eso importa más que la saturación)*.
📌 **Por `92-D6` se declara de antemano el método: antes de escribir «nuevo» sobre cualquier repositorio se
corre el CHEQUEO 6 de la puerta, que imprime LOS DOS recuentos. La sonda de virginidad NO protege de esto.**
📌 **Y por obligación 114 el ORDEN se sella: la sonda `#34` se corre ANTES que las ocho consultas.**

**`94-P9` — `G93-1` SIGUE BLOQUEADO, Y SE INTENTA OTRA RUTA ANTES DE DECIRLO.**
El **cuerpo** de los issues `#896` y `#1758` de `mobility-database-catalogs` **sigue sin ser recuperable**
desde este entorno por ninguna de las rutas disponibles (clase: **cero rutas que devuelvan el cuerpo**).
⇒ **Mientras siga bloqueado, el `Patrón 113` NO promete el PR: lo condiciona. Se escribe así.**
🔴 **FALSADOR (las 2 cláusulas):** (1) **alguna** ruta devuelve el cuerpo *(y entonces se LEE y se dice por
qué se cerró `#896`, que es lo que bloquea la recomendación)*, **o** (2) los issues **no existen o son
privados** *(y entonces el hueco cambia de naturaleza: no es de canal sino de objeto)*.

## 2. AUDITORÍA DE LA OBLIGACIÓN 81 — ¿saldría cada predicción igual de verdadera en los dos mundos? ¿Y falta un tercer mundo? (obligación 111)

| pred. | el mundo A (permisivas de hecho) | el mundo B (restrictivas de hecho) | ¿distingue? | ¿tercer mundo? |
|---|---|---|---|---|
| `94-P1(a)` | la entrada no expresa permiso | la entrada no expresa permiso | 🔴 **NO distingue A de B — y SE SELLA IGUAL, porque lo que distingue es el EJE: legible/ilegible por máquina** | ✅ **sí: `SILENCIO`, y `94-P1` es justamente quien lo hace esperable** |
| `94-P1(b)` | hay que salir al texto | hay que salir al texto | 🔴 **tampoco**, y es el mismo eje | ✅ |
| `94-P2` | el criterio exige redistribuir y calla sobre comercial | el criterio exigiría también comercial ⇒ no habría mundo B | ✅ **sí, y es la predicción que MÁS distingue** | ⚠️ **sí: que no exija NADA (cláusula 2)** |
| `94-P3` | restrictivas < mitad de las resueltas | restrictivas ≥ mitad | ✅ **sí, por construcción** | ✅ **`SILENCIO` EXCLUIDA de la cota y contada aparte** |
| `94-P4` | atribuible / LATAM 0 | atribuible / LATAM 0 | 🔴 **NO distingue A de B: es de OTRO eje (geografía, no permiso)** y se declara | ⚠️ **sí: fuentes sin código de país (`G93-3`)** |
| `94-P5` | esquemas iguales | esquemas iguales | 🔴 **NO distingue**: es del eje ESQUEMA, heredado de la 93 | ✅ **sí: que compartan fichero (cláusula 3, puntuada TRIVIAL)** |
| `94-P6` | ≥ 1 rojo | ≥ 1 rojo | 🔴 **no, es de arnés** — y por eso se predice desde el chequeo NUEVO | n/a |
| `94-P7` | nadie responde | nadie responde | 🔴 **no, es de canal** | n/a |
| `94-P8` | 0 nuevos / sonda ≥ 1 | 0 nuevos / sonda ≥ 1 | 🔴 **no, es de canal** — y la cláusula 2 es la que de verdad arriesga | n/a |
| `94-P9` | bloqueado | bloqueado | 🔴 **no, es de canal** | ✅ **sí: que no existan (cláusula 2)** |

🔑 **Lectura honesta de esta tabla, y se escribe en vez de callarse: SÓLO `94-P2` y `94-P3` distinguen el
mundo A del mundo B.** Las demás son de otros ejes —máquina/texto, geografía, esquema, arnés, canal— **y se
declaran como tales en lugar de venderse como si contestaran la nominación.** 📌 **La nominación la contestan
DOS predicciones, y las dos están redactadas para poder caer.**
⚠️ **El tercer mundo `SILENCIO` NO es una salida cómoda: está declarado ANTES de medir, tiene nombre, se
cuenta aparte y, si resulta ser la clase mayoritaria, ÉSE es el titular de la pasada y no un residuo.**
🔴 **Y la trampa que `retail` `89-P1` compró cara queda neutralizada por construcción: la cota de `94-P3` NO
incluye la clase residual, así que no se puede cumplir sola por el peso del catch-all.**

## 3. CONTEO DE CLÁUSULAS — OBLIGACIÓN 88 HECHA ARITMÉTICA, NO INTENCIÓN

| pred. | cláusulas afirmadas | cláusulas del falsador | ¿negación lógica? | comprobación |
|---|---:|---:|---|---|
| `94-P1` | 2 (a, b) | 2 | ✅ | cada una por separado, impresa |
| `94-P2` | 2 (exige redistribución · calla comercial) | 3 | ✅ **el falsador es MÁS ancho que la afirmación (obligación 76)** | las dos direcciones, por separado |
| `94-P3` | 1 cota + 1 censo completo | 3 | ✅ | cota, `n_min_clase`, tamaño del censo |
| `94-P4` | 2 (a, b) | 3 | ✅ | atribución y LATAM, por separado |
| `94-P5` | 1 (restricción idéntica) | 3 | ✅ | incluye cláusula de TRIVIALIDAD contra mí mismo |
| `94-P6` | 2 (≥1 rojo · mecanismo) | 2 | ✅ | recuento **y** mecanismo |
| `94-P7` | 1 | 1 | ✅ | con control positivo pegado |
| `94-P8` | 2 (ocho a cero · sonda ≥ 1) | 2 | ✅ | los dos canales, por separado |
| `94-P9` | 1 | 2 | ✅ | rutas intentadas, enumeradas |
| **total** | **16** | **21** | **9 de 9** | — |

🔧 **Obligación 107 (de la 93): la condición de éxito corresponde a la afirmación CLÁUSULA POR CLÁUSULA, y
ninguna predicción se dará por buena mirando menos cláusulas de las que afirma. 16 afirmadas, 21 falsadoras,
y las 21 se imprimen.**
