# Sobre de predicciones — pasada 92 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y ANTES del
primer `git clone`.** *(La 91 selló «antes de la búsqueda y de la API». Esta pasada añade el clon a la lista
porque **el clon ES su canal de medida**: sellar después de clonar sería sellar sabiendo.)*

Plano nominado por la pasada 91 (§700, literal): **¿ESTÁ MEJORANDO? LA TERCERA CONCESIÓN MEDIDA EN EL
TIEMPO, NO EN UNA FOTOGRAFÍA.**

Pregunta falsable heredada, literal: ***¿ha aumentado, entre el primer commit del campo y hoy, la proporción
de fichas del catálogo con licencia resoluble — y si ha aumentado, lo ha hecho por REGIÓN o de forma
uniforme?***

Por qué importa, en palabras de la propia 91 (§700): §696 mide **0 de 3.795 con SPDX hoy**. 🔴 **Pero un cero
en una fotografía no distingue dos mundos de consecuencias opuestas: un ecosistema que NO declara y nunca ha
declarado, de uno que ESTÁ EMPEZANDO a declarar y cuyo campo lleva dos años llenándose.** 📌 **La diferencia
decide si Globant debe presupuestar diligencia por proveedor (mundo A) o contribuir aguas arriba y
capitalizar la contribución (mundo B).**

Reglas de sellado vigentes: **(53, reconfirmada 79–91) SE SELLAN FORMAS, NO CIFRAS** — donde se sella una
cifra se declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`) Séllense
predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU AFIRMACIÓN.**
**(obligación 76) UN FALSADOR SE REDACTA TAN ANCHO COMO SU AFIRMACIÓN.** **(obligación 59) NO SE SELLA UN
ORDEN REGIONAL SOBRE UN PLANO SIN ATRIBUCIÓN REGIONAL** — *esta pasada SÍ puede sellarlo: el catálogo lleva
`location.country_code` POR FILA, medido por la 91, y es atribución de la fuente, no inferida por mí.*
**(obligación 82) TODO «NO EXISTE» SE ESCRIBE «NO EXISTE O ES PRIVADO»**, y **VACÍO es estado propio,
distinto de MUERTO.** **(obligación 87) «PUBLICADA» SE COMPRUEBA EN TRES PREDICADOS: PUBLICADA, RECUPERABLE
y CONCEDIDA.** **(obligación 94) LA PREGUNTA DE DILIGENCIA ES «¿HACIA DÓNDE APUNTA LA INTERFAZ, QUIÉN SE
QUEDA EL VALOR, Y PUEDE ESE ALGUIEN USARLA LEGALMENTE?»**
🔴 **(obligación 101, NUEVA de la 91) UNA SONDA DE GRAFÍAS EN LA RAÍZ NO PUEDE ENCONTRAR UNA DECLARACIÓN EN
UN DIRECTORIO** ⇒ toda sonda de concesión de esta pasada incluye **`REUSE.toml`, `.reuse/dep5` y
`LICENSES/<SPDX>.txt`**. **Aplicada en `92-P5`.**
🔴 **(obligación 102, NUEVA de la 91, `91-D2`) UNA HUELLA DE BYTES ES IDENTIDAD DE FICHERO, NO IDENTIDAD DE
LICENCIA** ⇒ **esta pasada no infiere ni una sola familia desde una huella.**
🔴 **(obligación 103, NUEVA de la 91) `NOASSERTION` DEL ÍNDICE OBLIGA A ABRIR EL CUERPO Y NUNCA AUTORIZA A
SEGUIR** ⇒ **es literalmente el contenido de `92-P5`.**
🔴 **(obligación 104, NUEVA de la 91) UNA PROPORCIÓN SE PUBLICA CON SU DENOMINADOR PEGADO** ⇒ **implementada
en código**: `proporcion()` en `compose/pasada92_sonda_virginidad.py` **no devuelve un número, devuelve la
cadena publicable con el denominador dentro**, con **6 familias de autotest** y **la rama DENOMINADOR CERO**,
que no es 0 % sino **HUECO**. **Y es el chequeo 10 de la puerta, desde el que se predice `92-P6`.**
🔴 **(obligación 105, NUEVA de la 91) UNA CONCLUSIÓN REGIONAL SE CONFIRMA EN UN SEGUNDO ARTEFACTO DE OTRO
DUEÑO ANTES DE PUBLICARSE** ⇒ **`92-P2` se medirá en el catálogo y se contrastará en `transitous`.**
🔴 **(obligación 96) UNA PASADA QUE AÑADE UN CHEQUEO PREDICE SUS ROJOS DESDE EL CHEQUEO NUEVO** ⇒ **`92-P6`
nombra el chequeo 10 y predice desde él.**

## 0. Lo que YA está medido antes de sellar (estado de partida, NO predicción)

### 0.1 Virginidad de la nominación — `compose/pasada92_sonda_virginidad.py`

Contra `git show HEAD:` (obligación 25 / `62-L3`), **27 términos en cinco ejes**, anclaje en los dos extremos
y plegado de tildes, corpus **6.588.235 B** en 8 ficheros, **3.381 cabeceras indexadas**.
**CONTROLES INVENTADOS: VERDE 3 · ROJO 0. LOS CINCO EJES CONCLUYENTES** (`pasada` **4.719** pega `TIEM`,
`catalogo` **231** pega `CATA`, `feed` **118** pega `REUS`, `gtfs` **359** pega `REAL` y `entur` **95** pega
`OSMN`).

🔧 **Obligación 83 cumplida por cuarta vez, y esta vez estrena `proporcion()`: la obligación 104 HECHA
CÓDIGO.** **45 familias verdes en SEIS funciones, salida 1.**

| término | eje | prosa | token | cabecera | veredicto |
|---|---|---:|---:|---:|---|
| `historia del campo` | TIEM | **0** | 0 | 0 | ✅ **VIRGEN** |
| `evolucion temporal` | TIEM | **0** | 0 | 0 | ✅ **VIRGEN** |
| `time series` | TIEM | **0** | 0 | 0 | ✅ **VIRGEN — la variable, en inglés, no existe en 91 pasadas** |
| `tendencia de concesion` | TIEM | **0** | 0 | 0 | ✅ **VIRGEN** |
| `adopcion de reuse` | REUS | **0** | 0 | 0 | ✅ **virgen** |
| `esta mejorando` | TIEM | 1 | 1 | 0 | 🟡 una sola mención — **y la escribió la propia 91 al nominar** |
| `catalogs/sources` | CATA | 2 | 2 | 0 | 🟡 citado, nunca titulado |
| `gtfs/realtime` | REAL | 2 | 2 | **0** | 🔴 **candidato (c), nunca titulado** |
| `subcatalogo` | REAL | 2 | 2 | 0 | 🟡 citado, nunca titulado |
| `osm-to-netex` | OSMN | 2 | 2 | **0** | 🔴 **candidato (d), nunca titulado** |
| `urls.license` | CATA | 4 | 4 | **0** | 🔴 **EL CAMPO MISMO: 4 menciones, CERO cabeceras** |
| `location` | REAL | **23** | **10** | 0 | 🔴 **la ÚNICA divergencia prosa/token del plano — leídas las 13** |
| `reuse.toml` | REUS | 23 | 23 | 0 | 🟡 citado 23 veces, nunca titulado |
| `serie temporal` | TIEM | 12 | 12 | 0 | 🟡 citado, nunca titulado |
| `git log` | TIEM | 32 | 32 | 0 | 🟡 citado 32 veces, **nunca titulado** |
| `mobility-database-catalogs` | CATA | **38** | 38 | **0** | 🔴🔴 **EL CANDIDATO (a) — 38 MENCIONES, CERO CABECERAS, y van DOS pasadas así** |
| `transitous` | REUS | 46 | 46 | **2** | 🔴 **OCUPADO — leídas las 2; las dos las escribió la 91** |
| `primer commit` | TIEM | 14 | 14 | **3** | 🔴 **OCUPADO — leídas las 3: las TRES son comentarios de código en `patterns.md`** |
| `noassertion` | OSMN | **552** | 552 | **20** | 🔴 **OCUPADO — el modo de falla más documentado de esta KB** |

🔑 **HALLAZGO CENTRAL DE LA SONDA, Y ES LA MISMA FORMA QUE LA 89, LA 90 Y LA 91, UNA VUELTA MÁS ARRIBA: EL
EJE DEL TIEMPO ESTÁ VACÍO.** Cuatro de los ocho términos de `TIEM` dan **CERO** con el positivo vivo a
**4.719**. 📌 **Esta KB ha medido 91 veces QUÉ licencia lleva un artefacto y ni una sola vez CUÁNDO empezó a
llevarla.** ⇒ **La variable de esta pasada no es un hueco de cobertura: es un EJE que el instrumental entero
nunca ha tenido.**
📌 **Y `mobility-database-catalogs` sigue en 38 menciones y CERO cabeceras, después de que la 91 lo midiera
entero: se citó en 38 sitios y no se tituló ni una vez. Esta pasada lo hereda ya nombrado, como la 91
heredó `napcore` de la 90 y la 90 heredó `opentravel` de la 89.**

🔴 **LA OBLIGACIÓN 97 MUERDE POR SEGUNDA PASADA, Y AQUÍ ES EL 56,5 % DEL CONTEO:** de los 27 términos,
**dos divergen entre anclaje de PROSA y de TOKEN** — `location` **23 → 10** y `gtfs` **359 → 356**.
**Leídas las 13 divergencias de `location`: las TRECE son NOMBRES DE COLUMNA EN `snake_case`** —
`location_reports` **×8** (el modelo de datos de `imrdwi/smart-hajj`), `location_type` **×3** (la clave
compuesta de OurAirports) y `stations_by_location` **×2** (el CSV de `CaBi`).
🔑 **Ninguna de las 13 es el campo `location` del catálogo, que es de lo que trata `91-D4`.** ⇒ **El anclaje
de prosa habría dicho «23 menciones del campo» cuando el campo se menciona 10 veces: un sobreconteo del
130 %.** 📌 **La 91 cazó esta clase con 4 rutas de fichero; aquí son 13 nombres de columna y la proporción
del error es mucho peor.**

⛔ **MEDIDO Y NO VIRGEN, NO SE REABRE:** lo heredado de la 74–91, **las 3.795 fichas del catálogo
clasificadas HOY (0 SPDX, 173 resolubles, 1.685 URL de proveedor, 327 dominios)**, **las 4.315 fuentes de
`transitous` HOY (1.514 con SPDX; `etalab-2.0` 695)**, **el reparto regional HOY (0,72 / 11,05 / 12,66 /
2,86 %)**, **`transitous` CONCEDE por REUSE (MIT 1.078 B · CC0-1.0 7.048 B · AGPL-3.0-or-later 34.020 B)**,
**los tres cuerpos EUPL-1.2 distintos**, **las dos Apache-2.0 de 11.357 B**, **`entur/profile-examples`
CC-BY-4.0 (18.657 B)** y **las cinco ausencias de 40 sondas**.
🔴 **CONSECUENCIA DE SELLADO, DECLARADA:** **la FOTOGRAFÍA de hoy está medida y por eso NO se puede sellar.**
Lo único sellable de este plano es **la SERIE**, y por eso las cuatro primeras predicciones hablan de
puntos de muestreo y no de valores de hoy.

### 0.2 La serie de ruido de `travel` — rótulo resuelto, no heredado

`compose/pasada84_auditoria_ruido.py` re-ejecutado contra `HEAD`: la **línea viva** del rótulo
`Serie de ruido` es **#10 (p…) … #31 (p91)** — **22 ids**. Se aplica la acotación sellada por la 84:
**primero el RÓTULO, después el máximo DENTRO de la línea.** ⇒ **esta pasada emite `#32`**, comprobado
**sin colisión** (`#32` aparece **0** veces en los 8 ficheros).

🔴 **EL CAMPO DE FLOTA MIENTE POR OCTAVA PASADA CONSECUTIVA:** `noise_series_by_industry.travel` lee **23**
y el máximo local de la línea viva es **31** — **8 ids POR DEBAJO**. Leer el campo solo habría re-emitido
`#24`…`#31`, **ocho ids ya en uso**. ⇒ **Regla, ahora medida por novena vez en la flota: publíquese desde
max(campo, máximo local LEÍDO EN LOS FICHEROS) + 1 = max(23, 31) + 1 = 32.**

### 0.3 La guarda de idempotencia — medida, no supuesta (obligación 12 / 14)

`pasada 92` aparece **3 veces** en `HEAD` antes de escribir un byte, **y las TRES se leyeron**:
`intel/market.md:20162` (*`## Regional-insert pointer — pasada 92`*, el puntero que la 91 dejó),
`intel/trends.md:19084` (*§700, obligaciones que hereda la 92*) y `intel/trends.md:19179` (*la nominación*).
✅ **Las tres son REFERENCIAS HACIA ADELANTE de la pasada 91, ninguna es una pasada 92 ya escrita.**
📌 **Cero homógrafos de flota por tercera pasada consecutiva, y la causa sigue siendo que `retail` no ha
llegado a su 92 — no un arreglo.**

### 0.4 Las fronteras regionales — medidas en el fichero VIVO antes de sellar (obligación 85)

| frontera | el puntero de la 91 declaró | medido ahora en el fichero vivo | desfase |
|---|---:|---:|---|
| `### North America` | 562 | **562** | ✅ **0** |
| `### EMEA` | 3.754 | **3.754** | ✅ **0** |
| `### APAC` | 7.747 | **7.747** | ✅ **0** |
| `### LATAM` | 11.336 | **11.336** | ✅ **0** |
| `## Posicionamiento Globant` | 15.195 | **15.195** | ✅ **0** |
| **TOTAL de líneas** | *(no declarado: la 91 lo declaró no heredable)* | **20.181** | — |

✅ **CUARTA PASADA CONSECUTIVA CON DESFASE CERO EN LAS CUATRO FRONTERAS, y la PRIMERA en que también acierta
`## Posicionamiento Globant`: CINCO de CINCO.** 🔑 **Y nótese lo que hizo la 91 y funcionó: dejó de declarar
el TOTAL como heredable y en su lugar declaró que no lo es.** ⇒ **§694 pasa de observación a práctica: se
heredan las FRONTERAS, se re-mide el TOTAL.**

## 1. Predicciones selladas

**`92-P1` — LA SERIE DEL CAMPO ES PLANA EN CERO PARA SPDX Y CRECIENTE PARA «ALGO». PARTIBLE EN DOS.**
**(a)** En `MobilityData/mobility-database-catalogs`, la proporción de fichas cuyo `urls.license` resuelve a
un **identificador SPDX** es **CERO EN TODOS LOS PUNTOS DE MUESTREO** de la serie, del primer punto a `HEAD`
(clase: **0 en todos**, no «baja»).
**(b)** En cambio, la proporción de fichas que traen **ALGÚN valor** en `urls.license` (SPDX **o** URL)
**ha crecido ESTRICTAMENTE** entre el primer punto de muestreo y `HEAD` (clase: **estrictamente mayor**).
⇒ **El mundo que esto describe no es «no declaran»: es «llenan el campo, y lo llenan con la URL de su
portal». Son dos mundos con presupuestos distintos.**
🔴 **FALSADOR (las 3 cláusulas):** (1) **algún** punto de muestreo trae ≥ 1 identificador SPDX, **o** (2) la
proporción con algún valor **no** crece estrictamente (es plana o baja), **o** (3) la serie **no se puede
recuperar con al menos 3 puntos de muestreo** *(y entonces se declara INPUNTUABLE y se escribe como HUECO,
no como cero — obligación 59 / `91-P3` cláusula 3)*.

**`92-P2` — SI HAY MEJORA, NO ES UNIFORME: SE CONCENTRA, Y EL SUELO NO SE MUEVE.**
Descomponiendo la serie de `92-P1(b)` por el **código de país de la propia fuente** (`location.country_code`,
atribución de la fuente, obligación 59) y plegando al vocabulario cerrado: **North America —el suelo mundial
medido por la 91 en 10 de 1.381— NO mejora** (clase: su proporción en `HEAD` menos su proporción en el
primer punto es **≤ 1 punto porcentual**), mientras **al menos una de las otras tres regiones mejora por
encima de ese umbral**.
**Obligación 105 declarada de antemano:** la conclusión regional **se contrastará en `transitous`**, que es
**otro dueño y otro método**, antes de publicarse.
🔴 **FALSADOR (las 3 cláusulas):** (1) North America mejora **más** de 1 punto porcentual, **o** (2)
**ninguna** de las otras tres supera ese umbral *(y entonces la mejora es uniforme o inexistente, que es el
mundo contrario)*, **o** (3) la atribución regional **no se puede recuperar en el primer punto** *(hueco, no
cero)*.

**`92-P3` — LA ADOPCIÓN DE REUSE ES UN ESCALÓN, NO UNA RAMPA.**
En `public-transport/transitous`, la cobertura de `spdx-identifier` por fuente **no se acumula gradualmente**:
**existe UN SOLO commit tras el cual la cobertura salta en más de la mitad de su valor actual** (clase:
**> 50 % de las 1.514 de hoy aparecen en un único commit**).
⇒ **Si es escalón, la palanca de Globant es UNA contribución bien colocada; si es rampa, es un trabajo
continuo de curación y se presupuesta distinto.**
🔴 **FALSADOR (las 2 cláusulas):** (1) **ningún** commit aporta más de la mitad *(es rampa)*, **o** (2) la
historia del fichero **no se puede recuperar** *(hueco)*.

**`92-P4` — EL SUBCATÁLOGO DE TIEMPO REAL NUNCA LLEVÓ REGIÓN (candidato (c), cierra `91-D4`).**
En `catalogs/sources/gtfs/realtime/`, la clave `location` **no ha existido NUNCA**: ni en el primer punto de
muestreo ni en ninguno (clase: **0 fichas con `location` en todos los puntos**).
⇒ **El 30,2 % no regionalizable es un DISEÑO del catálogo, no una pérdida — y entonces no se arregla
esperando, se arregla aportando el campo.**
🔴 **FALSADOR (las 2 cláusulas):** (1) en **algún** punto de muestreo ≥ 1 ficha de tiempo real trae
`location` *(hubo y se perdió, que es el mundo contrario y mucho peor)*, **o** (2) la historia del
subcatálogo **no se puede recuperar** *(hueco)*.

**`92-P5` — LA DEUDA BARATA SE CIERRA, Y RESUELVE A SOFTWARE (candidato (d), `G91-7`, obligación 103).**
`entur/osm-to-netex` figura `NOASSERTION` en el índice. Leído **AL CUERPO** con la sonda de **CINCO canales**
(obligación 101: raíz × grafías, **`REUSE.toml`**, **`.reuse/dep5`**, **`LICENSES/<SPDX>.txt`**, insignia del
README), resuelve a una familia de **CLASE SOFTWARE**.
🔴 **FALSADOR (las 2 cláusulas):** (1) **no resuelve a ninguna familia en los cinco canales** *(y entonces se
publica SIN CONCESIÓN con su conteo de sondas, obligación 98)*, **o** (2) resuelve pero su clase es
**CONTENIDO o BASE DE DATOS**, no software.

**`92-P6` — ARNÉS, Y SE PREDICE DESDE EL CHEQUEO NUEVO (obligación 96).**
El chequeo nuevo de esta pasada es **el chequeo 10 de la puerta: la obligación 104 hecha código — toda fila
NUEVA que publique un PORCENTAJE debe llevar su DENOMINADOR EN LA MISMA EXPRESIÓN** (obligación 95: por
expresión, no por fichero). Se predice: **el chequeo 10 saca AL MENOS UN ROJO sobre filas NUEVAS de esta
misma pasada** (clase: ≥ 1), **y el mecanismo nombrado es «un porcentaje escrito sin su denominador en la
misma expresión»** — no el recuento.
🔴 **FALSADOR (las 2 cláusulas):** (1) el chequeo 10 saca **cero** rojos sobre filas nuevas, **o** (2) saca
rojos pero **por otro mecanismo** que el nombrado *(y por obligación 92 eso se puntúa como FALLO aunque haya
rojos)*.

**`92-P7` — EL CANAL DE CLONADO, Y ES NUEVO: TODA ESTA PASADA CUELGA DE ÉL.**
`git clone` de un repositorio **NO adjunto a esta sesión** funciona desde este entorno para los dos
artefactos del plano (`MobilityData/mobility-database-catalogs` y `public-transport/transitous`), **mientras
`gh api repos/{slug}` sigue devolviendo 403**.
⇒ **Es la predicción de la que depende la puntuabilidad de `92-P1` a `92-P4`, y por eso se sella explícita en
vez de darse por supuesta.**
🔴 **FALSADOR (las 2 cláusulas):** (1) **alguno** de los dos clones es rechazado, **o** (2)
`gh api repos/{slug}` responde **200**.

**`92-P8` — DEUDA DE FUENTE PRIMARIA, DECIMONOVENA PASADA.**
**Ninguno** de los dominios de portal del plano (`napcore.eu`, `mobilithek.info`, `transportdata.gov.uk`,
`transmodel-cen.eu`, `data.gouv.fr`) responde desde este entorno, mientras `raw.githubusercontent.com` sí.
🔴 **FALSADOR (1 cláusula):** **alguno** responde.

**`92-P9` — SATURACIÓN, NOVENA PASADA DEL LADO REGIONAL.**
Las **cuatro consultas REGIONALES** del arnés devuelven **CERO** repositorios de viaje nuevos y verificables,
**y las cuatro GLOBALES devuelven AL MENOS UNO** *(tercera pasada consecutiva comprobando que la reapertura
global de la 90 se sostiene)*.
🔴 **FALSADOR (las 2 cláusulas):** (1) alguna regional devuelve ≥ 1 verificable, **o** (2) las globales
devuelven **cero** entre las cuatro.

## 2. AUDITORÍA DE LA OBLIGACIÓN 81 — ¿saldría cada predicción igual de verdadera en los dos mundos?

| pred. | el mundo A | el mundo B | ¿distingue? |
|---|---|---|---|
| `92-P1(a)` | SPDX 0 en todos los puntos | algún punto con SPDX > 0 | ✅ **sí** — y la cota es **0 en TODOS**, no «casi» |
| `92-P1(b)` | el campo se llena con URLs | el campo no se llena | ✅ **sí** — y «estrictamente» excluye la planicie |
| `92-P2` | mejora concentrada, suelo quieto | mejora uniforme, o ninguna | ✅ **sí** — y declara de antemano el caso HUECO |
| `92-P3` | escalón (un commit > 50 %) | rampa (acumulación gradual) | ✅ **sí** — son presupuestos distintos, no matices |
| `92-P4` | nunca tuvo `location` | lo tuvo y se perdió | ✅ **sí** — y el mundo B es el PEOR, no el neutro |
| `92-P5` | familia de clase SOFTWARE | contenido/BD, o ausencia con sondas | ✅ sí |
| `92-P6` | ≥1 rojo POR EL MECANISMO NOMBRADO | cero rojos, o rojos por otra causa | ✅ **sí** — y acepta de antemano que rojos con mecanismo errado es FALLO |
| `92-P7` | el clon funciona, la API no | el clon falla, o la API responde | ✅ sí |
| `92-P8` | portales 403 | alguno responde | ✅ sí |
| `92-P9` | regionales 0 · globales ≥1 | cualquier otra combinación | ✅ sí |

🔴 **Lo que esta auditoría CAMBIÓ antes de sellar, y por eso existe:** `92-P1(b)` llevaba escrito *«ha
crecido»*. **«Ha crecido» se satisface con una ficha más en dos años, y también con un salto del 90 %** —
el vicio de `91-P1(a)` antes de su corrección, de `90-P1(a)` (*«sustancial»*) y de `88-P6` (*«permisivo»*).
Se sustituyó por **«ESTRICTAMENTE mayor entre el PRIMER punto y `HEAD`»**, que es una comparación aritmética
entre dos valores que el propio repositorio fija.
🔴 **Y una segunda, que es la que importa:** `92-P2` llevaba *«la mejora se concentra en EMEA»*. **Eso
presupone el resultado de la 91 (EMEA concede más) y lo proyecta hacia atrás sin haberlo medido ni una vez
en el tiempo** — exactamente el error que `91-P3` cometió al sellar un orden regional por expectativa y
salió **REFUTADA, con APAC arriba y North America abajo**. Se reescribió en torno a **lo único que la 91 sí
midió con denominador grande (el suelo norteamericano, 1.381 fichas)** y se dejó **abierta cuál de las otras
tres mejora.** 📌 **Es la primera vez que esta KB corrige un sobre citando una predicción REFUTADA propia en
lugar de un defecto de redacción.**

## 3. CONTEO DE CLÁUSULAS — OBLIGACIÓN 88 HECHA ARITMÉTICA, NO INTENCIÓN

| pred. | cláusulas de la AFIRMACIÓN | cláusulas del FALSADOR | ¿cuadra? |
|---|---:|---:|---|
| `92-P1` | 3 (SPDX 0 en todos · «algo» crece estricto · serie con ≥3 puntos) | 3 | ✅ |
| `92-P2` | 3 (NA ≤ 1 pp · alguna otra > 1 pp · atribución recuperable en el primer punto) | 3 | ✅ |
| `92-P3` | 2 (un commit > 50 % · historia recuperable) | 2 | ✅ |
| `92-P4` | 2 (`location` 0 en todos los puntos · historia recuperable) | 2 | ✅ |
| `92-P5` | 2 (resuelve a familia · la clase es SOFTWARE) | 2 | ✅ |
| `92-P6` | 2 (≥1 rojo · por el mecanismo nombrado) | 2 | ✅ |
| `92-P7` | 2 (los dos clones funcionan · la API sigue 403) | 2 | ✅ |
| `92-P8` | 1 (ningún portal responde) | 1 | ✅ |
| `92-P9` | 2 (regionales 0 · globales ≥1) | 2 | ✅ |

🔑 **Y el conteo ya pagó por tercera pasada consecutiva: `92-P1` salió del sobre con DOS cláusulas y el
falsador con TRES.** La tercera —*«la serie no se puede recuperar con al menos 3 puntos»*— **no estaba en la
afirmación**, y es **el caso que esta pasada tiene más probabilidades de encontrar**, porque toda la
nominación de la 91 descansa en un `git clone` que **nunca se ha hecho desde este entorno**. ⇒ **Se añadió a
la afirmación como tercera cláusula explícita, y además se sacó a predicción propia en `92-P7`.**

🔴 **Orden de ejecución obligado (heredado, defecto de protocolo de `healthcare` c49):** las predicciones
baratas de comprobar (**`92-P8`, `92-P9`**) **se resuelven AL FINAL**, no en el minuto uno.
⚠️ **Excepción declarada y razonada: `92-P7` se resuelve PRIMERO**, porque es un **canal**, no un hallazgo:
si el clon no funciona, `92-P1`–`92-P4` son INPUNTUABLES y la pasada tiene que decirlo en vez de
improvisar otro plano. **Resolver un canal antes no es saber la respuesta antes: es saber si habrá
respuesta.**

🎯 **Predicción que esta pasada MÁS quiere ver caer: `92-P1(a)`.** Al caer —si en algún punto de la serie
hubo identificadores SPDX— **el mundo sería uno donde el catálogo SUPO declarar y DEJÓ de hacerlo, que es
una regresión y una historia que contar aguas arriba.** Al acertar, **el cero de §696 deja de ser una
fotografía y pasa a ser una CONSTANTE de dos años, y entonces la recomendación del `Patrón 107` necesita
decir explícitamente que nadie va a arreglar esto solo.**
📌 **Y por `65-R8` de `retail` se deja constancia de que esta expectativa NO es una predicción y NO se
puntúa.**
