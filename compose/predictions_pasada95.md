# Sobre de predicciones — pasada 95 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y ANTES del primer
`git clone` de los ARTEFACTOS MEDIDOS** (`munimtechnologies/gtfs-world-expiry`, `gtfs-zone/gtfs-zone-feed-list`,
`raman325/aiomobilitydatabase` y `MobilityData/mobility-database-catalogs`). Se hereda literal la precisión que
la 93 acuñó y la 94 repitió: el clon de `gmilano/travel-kb` precede necesariamente a todo, porque sin él no se
conocen ni las convenciones ni el fichero donde se escribe el sello. Lo que de verdad se sella antes es **el clon
de los artefactos que son el CANAL DE MEDIDA**: ésos **no se han clonado todavía** al escribir este byte, y
**ninguna URL de feed se ha tocado**. **Sellar después de descargar sería sellar sabiendo.**

Plano nominado por la pasada 94 (`G94-6`, literal): **NO SE HA MEDIDO CUÁNTOS FEEDS DEL MUNDO REALMENTE PUBLICAN
`licenses.txt`.** *«Sin eso, "el estándar existe" es una verdad de documento. Requiere abrir ficheros GTFS, que es
otro canal.»*

Pregunta falsable heredada, literal: ***de los feeds GTFS enumerados en un censo público, ¿cuántos publican
`licenses.txt` DENTRO del zip — y es esa proporción distinta por región?***

Por qué importa, en palabras de la propia 94 (§719 y `Patrón 115`): `licenses.txt` **ya es fichero OPCIONAL de la
NORMA GTFS**, con `license_spdx_id` (tipo **`SPDX ID`**, de primera clase) **XOR** `custom_license_url` y
`licensed_table_name` para granularidad por tabla. Eso cambia la pregunta de diligencia de un engagement: ya no es
*«¿qué dice el catálogo del permiso?»* sino *«¿trae el feed su propio permiso?»*. 🔴 **Pero la 94 declaró
EXPLÍCITAMENTE que no midió la adopción, y sin adopción la norma es papel:** si la publican ~0 de N feeds, la
recomendación al cliente sigue siendo ir al catálogo y comerse `G94-1` (coste: un acuerdo por fuente); si la
publican muchos, el permiso se resuelve **en el mismo fetch que los datos** y desaparece un paso entero del
pipeline.

Reglas de sellado vigentes: **(53, reconfirmada 79–94) SE SELLAN FORMAS, NO CIFRAS** — donde se sella una cifra se
declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`) Séllense predicciones
PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU AFIRMACIÓN.** **(obligación 76) UN
FALSADOR SE REDACTA TAN ANCHO COMO SU AFIRMACIÓN.** **(obligación 59) NO SE SELLA UN ORDEN REGIONAL SOBRE UN PLANO
SIN ATRIBUCIÓN REGIONAL.** **(obligación 82) TODO «NO EXISTE» SE ESCRIBE «NO EXISTE O ES PRIVADO»**, y **VACÍO es
estado propio, distinto de MUERTO.** **(obligación 92) ROJOS POR OTRO MECANISMO QUE EL NOMBRADO SE PUNTÚAN COMO
FALLO.** **(obligación 110) UN FALSADOR SOBRE UNA RESTRICCIÓN DEBE DISTINGUIR SU DIRECCIÓN.** **(obligación 113)
TODA EDICIÓN DE TEXTO SE ANCLA CON UN CONTEO DE COINCIDENCIAS.** **(obligación 114) EL CANAL QUE PRODUCE ES EL
NOMBRE ACUÑADO DE UN ARTEFACTO QUE YA SE TIENE** ⇒ **la sonda de ruido `#35` se corre ANTES que las ocho consultas,
y el orden se declara aquí.** **(`retail` `89-P1`) NO SE SELLA UNA COTA DE CONCENTRACIÓN SOBRE UNA TAXONOMÍA CON
CLASE RESIDUAL.**

🔴 **(obligación 111, de la 93) UNA AFIRMACIÓN HEREDADA ES UNA HIPÓTESIS Y SE AUDITA ANTES DE SELLAR SOBRE ELLA.**
Ésta gobierna la pasada entera. La 94 me entrega una frase literal: *«`gtfs-world-expiry` ya enumera feeds ACTIVOS
del catálogo mundial: **es el denominador listo para usar, sin construirlo**»*. 🔑 **Esa frase es una HIPÓTESIS, no
un hecho heredado, y lo que la 94 leyó de ese repositorio fueron 11.356 B de README — no un fichero de datos.**
`95-P3` la pone a prueba en la dirección incómoda: **que el denominador NO esté listo.**

🔴 **(obligación 112, de la 93) UNA PROPORCIÓN SE VALIDA CONTRA SU PROPIA MAGNITUD.** Se declara **AQUÍ**, antes de
medir, que esta pasada tiene **TRES DENOMINADORES ANIDADOS Y DISTINTOS**, y que ninguna cifra los mezclará:

| id | denominador | qué cuenta |
|---|---|---|
| **D1** | feeds **ENUMERADOS** en el censo | lo que un fichero del repo lista |
| **D2** | feeds **DESCARGADOS** con éxito (HTTP 200 + cuerpo zip) | lo que el canal de este entorno deja pasar |
| **D3** | feeds **ABIERTOS** y con su tabla de contenidos leída | sobre lo que se puede afirmar `licenses.txt` sí/no |

**`D3 ⊆ D2 ⊆ D1`.** 🔴 **La tasa de adopción SÓLO es publicable sobre `D3`.** Escribir *«el X % de los feeds del
mundo publica `licenses.txt`»* usando `D1` como denominador sería el `93-D5` de esta pasada a una escala mayor,
y la puerta lo persigue con un chequeo nuevo (ver `95-P6`).

🔴 **(obligación 106) `n_min` SELLADO.** Se mantiene **`n_min = 100` para EXTREMOS DE SERIE**. Y se sella aparte,
porque esta pasada lo necesita: **`n_min_adopcion = 30`** como mínimo de feeds en **`D3`** para publicar una tasa
de adopción; por debajo, **`INPUNTUABLE`** con el denominador pegado. **Se fija ahora y no después de ver `D3`.**

## 0. Lo que YA está medido antes de sellar (estado de partida, NO predicción)

### 0.1 Virginidad de la nominación — `compose/pasada95_sonda_virginidad.py`

Contra `git show HEAD:` (obligación 25 / `62-L3`), **26 términos en cuatro ejes**, corpus **6.804.101 B** en 8
ficheros, **3.490 cabeceras indexadas**. **CONTROLES INVENTADOS: VERDE 3 · ROJO 0. LOS CUATRO EJES CONCLUYENTES**
(`licencia` **4.319** pega `ADOP`, `catalogo` **301** pega `CENS`, `proxy` **86** pega `CANA`, `region` **1.937**
pega `REG`).

🔧 **Obligación 114 cumplida por TERCERA vez y verificada con `assert`: las SIETE funciones (`fold`, `count_word`,
`count_token`, `es_cabecera`, `idiomas_independientes`, `conjuncion_en_expresion`, `proporcion`,
`extremo_de_serie`) se heredan POR SPLICE LITERAL de `pasada94_sonda_virginidad.py`, sin reescribir una línea.
`94-D5` cumplido: la sonda se EJECUTÓ, no sólo se parseó — **53 familias verdes, salida 0.**

| eje | términos a cero | lectura |
|---|---:|---|
| **`ADOP`** (la variable) | **5 de 7** | `tasa de adopcion`, `feeds que lo publican`, `adopcion del estandar`, `abrir el feed`, `zip descargado` **VÍRGENES**. Vivos y sin título: `dentro del zip` (3), `verdad de documento` (4) — **las dos son frases de la 94 describiendo el hueco, no midiéndolo** |
| **`CANA`** (el canal) | **3 de 4** | `descarga del zip`, `dominio de operador`, `content-type` **VÍRGENES**; `cabecera http` citado 1 vez |
| **`CENS`** (los censos) | **0 de 6** | 🔑 **NINGUNO virgen y NINGUNO titulado: los seis están CITADOS** (`aiomobilitydatabase` 8, `gtfs-world-expiry` 6, `gtfs-zone-feed-list` 6, `denominador listo` 1). **Exactamente el estado que la nominación describe: los artefactos están NOMBRADOS y la medición NO está hecha** |
| **`REG`** (el corte) | **2 de 2** | `corte regional del censo` y `region del feed` **VÍRGENES** |

📌 **Obligación 97 medida donde de verdad muerde, y el resultado es un dato:** los tres identificadores de la norma
(`licenses.txt` 32, `license_spdx_id` 15, `custom_license_url` 12, `licensed_table_name` 7) dan **prosa == token
exactamente**; divergen `licenses` (148 vs 136, Δ12) y `spdx` (305 vs 258, Δ47). ⇒ **La forma larga con punto o con
guion bajo NO vive dentro de otros identificadores; la forma corta SÍ.** **Se mide el nombre completo, nunca
`licenses` suelto.**

### 0.2 Lo que la 94 dejó cerrado y NO se reabre

**`licenses.txt` ES norma** (leído en la referencia GTFS de `google/transit`, no en prensa) · **el censo 45/232 y
sus cinco clases documentales** · **las cinco entradas que no son concesión y sus 34 fuentes** · **el reparto
regional NA 78 · EMEA 136 · APAC 3 · LATAM 0 · 15 no atribuibles** · **`G94-5`: ninguna de las dos implementaciones
menciona el fichero**. 🔴 **Y `G94-1` (`RECUPERABLE 0/45`) NO se re-nomina: esta pasada NO mide QUÉ PERMITE una
licencia, mide SI EL FEED LA DECLARA.** Son preguntas distintas y la segunda no necesita la primera.

---

## 1. `95-P1` — EL CANAL, sellado como CLASE antes de tocarlo

**Afirmación.** El canal de descarga de zips GTFS desde **dominios de operador** se comporta como la clase de
dominio que `G94-1` ya midió (`RECUPERABLE 0/45`, 44 × `000` + 1 × `403`): **la proporción de feeds RECUPERABLES
(`D2/D1`) sobre una muestra del censo caerá en la clase BAJA, por debajo del 50 %**, con **control positivo a `200`
en la misma tubería** y **control negativo a un dominio inventado** antes de leer el veredicto.

**Mecanismo nombrado (obligación 92).** No es una propiedad de los feeds: es la **política de red de este entorno**.
Los feeds viven en dominios de agencia de transporte, la misma clase que `napcore.eu` o `mobilithek.info`, que
llevan **21 pasadas** devolviendo `000`. Lo que SÍ responde es `raw.githubusercontent.com` y `gh api`.

**Falsador (negación lógica, obligación 76).** **`D2/D1 ≥ 50 %`** sobre la muestra ⇒ **REFUTADA**, y entonces la
adopción es medible de verdad y ésta es la mejor noticia que la pasada puede dar.
🔴 **Si el control positivo NO da 200, la predicción queda INPUNTUABLE, no acertada** (`89-D2` de `retail`: un
control negativo sólo es control si algo positivo pasa a su lado).

## 2. `95-P2` — LA TASA DE ADOPCIÓN, sellada como CLASE y PARTIBLE

**Afirmación (a).** De los feeds **efectivamente abiertos** (`D3`), los que publican `licenses.txt` caen en la
clase **0–1 %**, y el resultado más probable dentro de esa clase es **exactamente 0**.

**Afirmación (b), partible e independiente.** **Ningún** feed abierto publicará `license_spdx_id` **relleno** (el
campo, no el fichero).

**Mecanismo nombrado.** `G94-5`, medido por la 94 con `grep -rl` sobre los dos clones: **ni
`mobility-database-catalogs` ni `transitous-licenses` mencionan `licenses.txt` ni `license_spdx_id` en ningún
fichero.** 🔑 **Si los dos CONSUMIDORES más motivados del permiso —los que existen precisamente para resolverlo—
no conocen el fichero, los PRODUCTORES no lo están escribiendo.** El estándar es reciente y la cadena de
herramientas aguas abajo no lo lee todavía, así que publicarlo no reporta nada a quien lo escriba.

**Falsador.** **≥ 5 % de los feeds de `D3`** publican `licenses.txt` ⇒ **(a) REFUTADA**. **≥ 1 feed** con
`license_spdx_id` relleno ⇒ **(b) REFUTADA**.
🔴 **Si `D3 < n_min_adopcion = 30`, las dos quedan INPUNTUABLES** — y eso **no** se puntúa como acierto de `95-P1`
ni como fallo de `95-P2`: se escribe que el canal impidió la medida. **El umbral está sellado ANTES de conocer
`D3`, que es la única forma de que signifique algo.**

## 3. `95-P3` — EL DENOMINADOR HEREDADO NO ESTÁ LISTO (obligación 111 en acción)

**Afirmación.** La frase de la 94 *«es el denominador listo para usar, sin construirlo»* es **FALSA en su parte
operativa**: `munimtechnologies/gtfs-world-expiry` **no contiene, en el propio repositorio, una enumeración de
≥ 100 URLs de feed del mundo**. O bien es una HERRAMIENTA que las obtiene por red, o bien enumera un subconjunto
pequeño, o bien enumera identificadores del catálogo sin URL descargable.

**Mecanismo nombrado.** Lo que la 94 leyó de ese repositorio fueron **11.356 B de un fichero de licencia y
README**. **Nadie abrió un fichero de datos.** *«Ya enumera feeds activos»* es una lectura de la DESCRIPCIÓN del
repositorio, y una descripción es una promesa del autor, no un censo. Es la misma clase de error que
`agents/top.md` cometió con el campo `license` de la API: **un metadato de tercero leído como si fuera el dato.**

**Falsador.** El repositorio contiene un fichero versionado con **≥ 100 URLs de feed descargables** ⇒ **REFUTADA**,
y la 94 tenía razón literal.
📌 **Partible:** `95-P3(b)` — **el segundo censo `gtfs-zone/gtfs-zone-feed-list` SÍ enumera en repo ≥ 100 feeds.**
**Se sellan en direcciones OPUESTAS a propósito**: si las dos aciertan, el hallazgo es que *«censo»* nombra dos
cosas distintas en dos repositorios del mismo plano, y eso es más útil que cualquiera de las dos por separado.

## 4. `95-P4` — DOS CENSOS DEL MISMO MUNDO NO COINCIDEN (obligación 105)

**Afirmación.** El solape entre los dos censos, medido sobre el identificador que compartan, será **< 90 % del
censo MENOR**. **Clase: desacuerdo sustantivo, no ruido de formato.**

**Mecanismo nombrado.** Dueños distintos, criterios de inclusión distintos y **licencias opuestas** (Apache-2.0
frente a AGPL-3.0 — la 94 ya anotó que la licencia opuesta *«es un hallazgo en sí»*). Un censo mantenido bajo
AGPL por una herramienta de visualización incluye lo que esa herramienta sabe dibujar; uno bajo Apache por una
herramienta de caducidad incluye lo que sabe fechar.

**Falsador.** Solape **≥ 90 %** del censo menor ⇒ **REFUTADA**.
🔴 **Si no comparten NINGÚN identificador comparable, la predicción es INPUNTUABLE y el hueco se declara** — no se
fabrica una comparación por nombre aproximado (`89-D7` de `retail`: una forma parecida no es una clave).

## 5. `95-P5` — SERIE DE RUIDO `#35`: LA COMPOSICIÓN, NO LA LONGITUD DEL ACRÓNIMO

**Id emitido.** **`#35`**, desde **`max(campo rotation.json = 23, máximo local LEÍDO EN LOS FICHEROS = 34) + 1`**.
🔴 **El campo dice `23`: ONCE por debajo del máximo real `#34`.** Leerlo solo habría re-emitido once ids en uso.
**`travel` ya pisó esta trampa en la 94 y el campo NO se ha corregido desde entonces** — se corrige al cerrar.

**Afirmación.** La ley medida cinco veces en esta KB (*la longitud del acrónimo predice su limpieza*) **no es la
variable correcta para un token que es una PALABRA INGLESA COMÚN**. Para `feed`: la **COMPOSICIÓN** domina sobre la
longitud. Sellado: **`gtfs feed` da ≥ 7 de 10 filas pertenecientes al dominio del transporte, y `feed` solo da
≤ 2 de 10**, ambas medidas por **PRECISIÓN DE PÁGINA sobre las 10 primeras ordenadas por estrellas** (obligación
10: nunca el ratio de `total_count`; obligación 72: se leen las 10 filas antes de usar el total).

**Falsador.** `feed` solo **≥ 3 de 10** pertenecientes, **o** `gtfs feed` **≤ 6 de 10** ⇒ **REFUTADA**. **Las dos
mitades se puntúan por separado** (`85-P5` cayó entera por llevarlas pegadas).

**Orden declarado (obligación 114).** **La sonda de ruido se corre ANTES que las ocho consultas obligadas.**

## 6. `95-P6` — LA PUERTA: CHEQUEO 13, NUEVO, Y SUS ROJOS PREDICHOS (obligación 96)

**Chequeo nuevo.** **Toda expresión que publique una tasa de adopción o una proporción de feeds debe nombrar, en
LA MISMA EXPRESIÓN, cuál de los tres denominadores (`D1` enumerados / `D2` descargados / `D3` abiertos) es el
suyo.** Implementa la obligación 112 sobre el riesgo específico de esta pasada.

**Afirmación.** El chequeo 13 produce **≥ 1 rojo** durante el ensamblado, **por el mecanismo nombrado**: una
expresión heredada o recién escrita que diga *«los feeds del mundo»* arrastrando `D1` cuando la cifra es de `D3`.

**Falsador.** **0 rojos del chequeo 13** ⇒ **REFUTADA** (y el chequeo se declara barato, no inútil).
🔴 **Obligación 92: un rojo del chequeo 13 por OTRO mecanismo que el nombrado se puntúa como FALLO, no como
acierto.**

## 7. `95-P7` — EL CORTE REGIONAL NO SALDRÁ DE LOS CENSOS (obligación 59)

**Afirmación (a).** **Ninguno de los dos censos trae un campo de REGIÓN propio.** La atribución regional tendrá
que venir, otra vez, del **código de país en el nombre de fichero del catálogo** — el mismo canal que la 94.

**Afirmación (b), partible.** **LATAM vuelve a ser HUECO o INPUNTUABLE por QUINTA pasada consecutiva** en este
plano.

**Mecanismo nombrado.** Un censo de caducidad y uno de visualización se organizan por **operador**, no por
geografía; y la 94 midió **LATAM = 0 fuentes** en el catálogo del que ambos derivan.

**Falsador.** **(a)** cualquiera de los dos censos trae campo de región explícito ⇒ **REFUTADA**. **(b)** LATAM
alcanza `n_min` con atribución propia ⇒ **REFUTADA**, y sería la mejor noticia regional en cinco pasadas.
🔴 **Obligación 59 ejercida: NO se reparte a ojo. Un feed sin código de país se cuenta como NO ATRIBUIBLE, que es
una clase, no un reparto.**

---

## 8. Lo que esta pasada NO va a afirmar (declarado antes, para no descubrirlo después)

1. 🔴 **Qué PERMITE una licencia.** `G94-1` cerró ese canal (`RECUPERABLE 0/45`). Esta pasada mide **declaración**,
   no **permiso**. Son ejes distintos y confundirlos es la obligación 110 al revés.
2. 🔴 **«El mundo».** Cualquier cifra de esta pasada es del **censo que se midió**, no del universo de feeds GTFS.
   El universo no es enumerable desde aquí y decirlo es parte del resultado.
3. 🔴 **Que un feed sin `licenses.txt` «no tiene licencia».** Obligación 82 y el `89-D9` de `retail`: **ausencia de
   un FICHERO no es ausencia de una DECLARACIÓN** — el permiso puede estar en `feed_info.txt`, en la web del
   operador o en el catálogo. **Se escribirá «no publica `licenses.txt`», nunca «no tiene licencia».**
4. 🔴 **Por qué se cerró el issue `#896`.** `G94-4` sigue abierto: `search/issues` no devuelve comentarios.

## 9. Marcador del sobre

**Este fichero se cierra y se commitea SOLO, en su PROPIO commit, antes de la primera búsqueda, de la primera
llamada a la API y del primer clon de artefacto medido.** Ese commit es la **BASE** de
`compose/pasada95_puerta.py`. **El sello NO se anota después**: si una predicción resulta ambigua al puntuarla, la
ambigüedad se publica en `intel/trends.md` y el sello se queda como está.
