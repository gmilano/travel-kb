# Sobre de predicciones — pasada 100 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub, ANTES del primer
`git ls-remote` de un repositorio MEDIDO y ANTES del primer byte de `raw.githubusercontent.com`.** Se hereda
literal la precisión de la 93–99: el clon de `gmilano/travel-kb` precede necesariamente a todo, porque sin él
no se conocen ni las convenciones ni el fichero donde se escribe el sello. Lo que de verdad se sella antes es
**el canal de medida**: al escribir este byte **no se ha tocado ninguna URL de repositorio, ninguna consulta y
ninguna API**. Todo lo que la sección 0 declara MEDIDO se midió con `os.walk` y expresiones regulares **sobre
el clon local**, que es lectura local. **Sellar después de leer sería sellar sabiendo.**

Plano nominado por la pasada 99, **nominación 1, literal**: ***«RE-COMPROBAR LAS HUELLAS DE LA 98 CON EL MISMO
MÉTODO QUE LA 98… ¿cuántas de las 26 huellas dan un valor distinto al publicado si se hashea con `rstrip()`, y
cuántas de ésas tienen blancos finales? Declárese `n_min`. Cero red: los bytes ya están descargados.»*** Y
**nominación 3**: ***«DEVOLVER A LAS FILAS SU VERSIÓN: las 95 celdas `INFRAESPECIFICADA`… ¿a cuántos se les
puede leer la versión en los bytes y cuántas filas se pueden corregir nombrándolas?»***

Reglas de sellado vigentes, heredadas: **(53, reconfirmada 79–99) SE SELLAN FORMAS, NO CIFRAS** — donde se
sella una cifra se declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`)
Séllense predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU
AFIRMACIÓN.** **(obligación 76) UN FALSADOR SE REDACTA TAN ANCHO COMO SU AFIRMACIÓN.** **(obligación 82) TODO
«NO EXISTE» SE ESCRIBE «NO EXISTE O ES PRIVADO»**, y **VACÍO es estado propio, distinto de MUERTO.**
**(obligación 92) ROJOS POR OTRO MECANISMO QUE EL NOMBRADO SE PUNTÚAN COMO FALLO.** **(obligación 110) UN
FALSADOR SOBRE UNA RESTRICCIÓN DEBE DISTINGUIR SU DIRECCIÓN.** **(obligación 113) TODA EDICIÓN DE TEXTO SE
ANCLA CON UN CONTEO DE COINCIDENCIAS.** **(obligación 114) EL CANAL QUE PRODUCE ES EL NOMBRE ACUÑADO DE UN
ARTEFACTO QUE YA SE TIENE** ⇒ **la sonda de ruido `#40` se corre ANTES que las ocho consultas.**
**(obligación 115) UN IDENTIFICADOR DE DENOMINADOR SE COMPRUEBA CONTRA COLISIÓN POR SUBCADENA.**
**(obligación 116) UNA CIFRA HEREDADA DE UNA NOMINACIÓN SE RE-DERIVA DE LOS BYTES ANTES DE USARSE COMO
DENOMINADOR.** **(obligación 117) UNA HUELLA SE PUBLICA CON LA RUTA Y LA RAMA QUE LA PRODUJERON.**
**(`retail` `89-P1`) NO SE SELLA UNA COTA DE CONCENTRACIÓN SOBRE UNA TAXONOMÍA CON CLASE RESIDUAL.**
**(obligación 111) UNA AFIRMACIÓN HEREDADA ES UNA HIPÓTESIS Y SE AUDITA ANTES DE SELLAR SOBRE ELLA.**

## 🔴 Obligación nueva que esta pasada propone y aplica a sí misma

**(obligación 118) UN DESGLOSE SE PUBLICA CON SU SUMA, Y SI LA SUMA NO DA EL TOTAL, EL DEFECTO SE BUSCA EN EL
DESGLOSE ANTES QUE EN EL TOTAL.** Medido en 0.4 **antes de sellar**: el desglose de 7 familias de
`verticals/solutions.md:4338` **suma 91** contra una cabecera de **95**, y **el total es el que está bien**.
🔑 **La intuición por defecto es la contraria** —si un desglose no cuadra se sospecha del total— y aquí habría
llevado a «corregir» una cifra correcta. La obligación nace de que el mecanismo del hueco **no es aritmético:
son GRAFÍAS que el desglose no contó** (§0.4).

---

## 0. Lo MEDIDO antes de sellar (lectura local, `os.walk` + regex sobre el clon)

Instrumentos: `compose/pasada100_medida_local.py`, `compose/pasada100_desnudas.py`.

### 0.1 — Tamaño del corpus, HOY

| magnitud | valor | la 99 cerró en | delta |
|---|---|---|---|
| los 8 ficheros de contenido | **7.165.993 B** | 7.105.994 B | **+59.999 B** |
| el repositorio entero sin `.git` | **9.945.977 B** | 9.705.117 B | **+240.860 B** |

### 0.2 — 🔴 `100-M1`: EL CONTEO DE SLUGS ES SENSIBLE A UNA NORMALIZACIÓN QUE LA 99 NO PUBLICÓ

| identificador | definición | valor medido |
|---|---|---|
| **`100-M1`** | slugs `github.com/owner/repo` distintos en los 8 ficheros, **tal cual (sin plegar caja)** | **1.713** |
| `100-M1′` | los mismos, **plegando a minúsculas** | **1.708** |

🔴 **La 99 publica 1.712 y no publica con qué normalización.** Ninguno de mis dos valores es 1.712, y
**no se puede saber cuál de los tres mide lo mismo**. 🔑 **Un denominador sin su regla de normalización no es
re-derivable, que es exactamente lo que la obligación 116 pide y lo que la 117 ya exigió para las huellas.**
📌 Se publican **los dos** y se declara la regla de cada uno. **Un corpus append-only no puede PERDER slugs:
el 1.713 es el que crece (+1 contra 1.712) y el 1.708 es un artefacto del plegado de caja.**

### 0.3 — `100-M2`: LAS AFIRMACIONES DE HUELLA, RE-DERIVADAS (obligación 116)

Definición heredada literal de la 99: una línea de los 8 ficheros con **(a)** el rótulo literal `sha256` y un
hex de 12–64 entre comillas invertidas **en la misma línea**, y **(b)** un slug `owner/repo`.

| canal | cómo nombra el repositorio | la 99 | **hoy** |
|---|---|---|---|
| canal 1 | enlace `github.com/owner/repo` en la línea | 19 | **21** |
| canal 2 | slug en prosa con comillas invertidas | 7 | **9** |
| **`100-M2`** | **total de candidatos** | **26** (`99-M4`) | **30** |
| — | líneas con rótulo `sha256` + hex en total | 47 | **53** |

🔑 **La nominación 1 dice «las 26 huellas». Hoy son 30, porque la 99 publicó 4 afirmaciones nuevas al contar
las suyas.** **Heredar el 26 habría medido el 86,7 % del denominador y llamado «26 de 26» a un resultado
parcial.** Obligación 116, tercera pasada en que muerde.

### 0.4 — 🥇 `100-M3`: LAS 95 CELDAS DE FAMILIA DESNUDA, Y LA REGLA QUE LA 99 APLICÓ SIN ESCRIBIRLA

**Regla explícita de esta pasada** (la 99 la usó de hecho y no la enunció): una celda es **FAMILIA DESNUDA
DEFECTUOSA** si su valor declarado es **exactamente** el nombre de una familia **que tiene versiones
incompatibles entre sí**, sin ningún dígito. 🔑 **`MIT`, `ISC`, `Unlicense`, `WTFPL` y `ODbL` NO entran: no
tienen versión que omitir, y «MIT» a secas es una concesión completa y firmable.** Sin esa distinción mi
primera versión contó **1.343 celdas**, de las cuales **1.208 son `MIT`** — un «defecto» de 1.208 celdas que
no es un defecto. 🔴 **Es la lección de tipo de la 99 (`Patrón 133`): ensanchar crea el falso positivo
simétrico.**

| identificador | definición | valor |
|---|---|---|
| **`100-M3`** | celdas de familia desnuda **versionada** (las 7 familias que la 99 nombra) | **95** ✅ *reproduce exacto* |
| `100-M3′` | valores distintos bajo esa regla | **10** *(la 99 publica 11)* |
| **`100-M3a`** | de esas 95, filas que **NOMBRAN un repositorio** | **87** |
| **`100-M3b`** | **repositorios DISTINTOS** nombrados en ellas | **60** |

**🥇 EL DESGLOSE PUBLICADO NO SUMA SU PROPIO TOTAL, Y EL TOTAL ES EL QUE ESTÁ BIEN:**

| familia | desglose publicado | medido hoy | delta | mecanismo del hueco |
|---|---|---|---|---|
| `Apache` | 44 | **44** | ✅ 0 | — |
| `GPL` | 16 | **17** | 🔴 +1 | la grafía **`⛔ GPL`** |
| `EUPL` | 14 | **15** | 🔴 +1 | la grafía **`⚠️ EUPL`** |
| `CC BY` | 4 | **6** | 🔴 +2 | la grafía **`CC-BY`** (×2) |
| `AGPL` · `MPL` · `BSD` | 5 · 4 · 4 | **5 · 4 · 4** | ✅ 0 | — |
| **suma** | **91** | **95** | **+4** | **4 celdas en 3 grafías alternativas** |

🔑 **La cabecera (95) se computó sobre TODAS las grafías y el desglose (91) sólo sobre la grafía desnuda.**
🔴 **El hueco de 4 no es aritmético: es el mismo problema de grafía que esta KB ya pagó con `LICENCE`
británico, con `CC-BY` y con `⛔`/`⚠️` como prefijo de celda.** ⇒ **obligación 118.**

### 0.5 — `100-M4`: LAS DECLARACIONES DE AUSENCIA EN PROSA (nominación 2 de la 99)

Con **distinción USO / MENCIÓN aplicada** (`99-D9`): los tramos entre comillas invertidas se **quitan antes de
buscar**, y el vocabulario se busca **con frontera de palabra**, nunca por subcadena.

| identificador | definición | valor |
|---|---|---|
| **`100-M4`** | líneas de **prosa** (fuera de filas de tabla) con vocabulario de ausencia | **704** |
| `100-M4′` | las mismas, **dentro** de filas de tabla | **522** |

Vocabulario, por frecuencia en prosa: `sin licencia` **376** · `sin concesión` **98** · `ausente` **94** ·
`no concede` **49** · `sin fichero de licencia` **39** · `no declara` **16** · `sin conceder` **11** ·
`no existe o es privado` **10** · `ninguna concesión` **9** · `sin declaración` **2**.

### 0.6 — 🔴 `100-M5`: LA PREMISA «CERO RED» DE LA NOMINACIÓN 1 ES FALSA (obligación 111)

La nominación 1 afirma literalmente ***«Cero red: los bytes ya están descargados.»*** **Auditado antes de
sellar: en el clon hay `0` artefactos de bytes de licencia.** El JSON de la 99
(`pasada99_huellas_resultado.json`) guarda **sólo metadatos** —`bytes_pub`, `bytes_real`, `sha_pub`,
`sha_real`, `ruta_real`…— y **ningún cuerpo**. Los bytes vivían en `/tmp` de un contenedor que ya no existe.

🔑 **Una nominación puede heredar mal no sólo una cifra, sino el COSTE de contestarla.** `100-P1` **requiere
red** y se sella diciéndolo. 🔴 **Y el `bytes_real` guardado NO sustituye al cuerpo: con la longitud se puede
re-comprobar el tamaño, pero `rstrip()` es una pregunta sobre los ÚLTIMOS BYTES, y ésos no están.**

---

## 1. Predicciones

### `100-P1` — 🥇🥇 EL `rstrip()` SOBRE LAS HUELLAS (nominación 1), PARTIDA EN TRES

**`100-P1a`** — De las **`100-M2` = 30** afirmaciones, las que **cambian de sha256 al hashear con `rstrip()`**
(contra el hash de los bytes TAL COMO SE SIRVEN) son **≥ `n_min` = 27**, es decir **la inmensa mayoría**.
🔴 **FALSADOR:** cambian **≤ 26**.
📌 **Razón declarada antes de leer un byte:** `rstrip()` **borra el salto de línea final**, y un fichero de
texto bien formado termina en `\n`. Si eso es así, `rstrip()` no es un riesgo ocasional sino una
**normalización que rompe casi todas** las huellas. 🔑 **La nominación pregunta «¿tuvo suerte la 98 de
denunciar sólo una?». La forma de esta predicción contesta algo más fuerte: que no fue suerte, sino que la 98
sólo re-comprobó UN fichero.**

**`100-P1b`** — De las que cambian, las que tienen **más de un carácter de blanco final** (el rasgo que la 99
señala en el par `riege`) son **≤ 5**.
🔴 **FALSADOR:** son **≥ 6**.
🔑 **Partida de `P1a` a propósito:** «casi todas cambian» y «casi ninguna tiene blancos de sobra» son
**compatibles**, y juntas dicen que el mecanismo es **el `\n` final**, no una rareza del `riege`.

**`100-P1c`** — Las afirmaciones cuyo **sha256 publicado reproduce** hoy sin `rstrip()` (re-comprobación de la
99 sobre el denominador CORREGIDO de 30, no de 26) son **≥ 27**.
🔴 **FALSADOR:** reproducen **≤ 26**. 📌 La 99 midió 26 de 26; esto lo extiende a las 4 nuevas.

### `100-P2` — 🥇 DEVOLVER LA VERSIÓN A LAS FILAS NOMBRADAS (nominación 3)

Sobre los **`100-M3b` = 60 repositorios distintos** nombrados en las 95 celdas de familia desnuda, aquéllos a
los que **se les puede leer la versión en sus bytes** (título canónico en el fichero de concesión) son
**≥ 36 (60 %)**.
🔴 **FALSADOR:** son **≤ 35**.
📌 Dirección declarada (obligación 110): el fallo esperado es **ausencia de fichero legible**, no una versión
ambigua. **`100-P2b`** — de las **87** filas de `100-M3a`, las que quedan **corregidas nombrando el
repositorio y la versión** son **≥ 20**.
🔴 **FALSADOR:** **≤ 19**. 🔑 **Es editar filas NOMBRADAS, que es lo que `retail` `89-P6` midió que vale más
que la narrativa.**

### `100-P3` — LAS OCHO CONSULTAS OBLIGADAS, CON LAS DOS MITADES SEPARADAS

**`100-P3a`** — Las **4 consultas REGIONALES** devuelven **0** repositorios de travel no publicados ya aquí
(**decimoséptima pasada consecutiva de saturación regional**).
🔴 **FALSADOR:** **≥1** repositorio nuevo, verificado y de la industria, sale de una consulta regional.

**`100-P3b`** — Las **4 consultas GLOBALES** devuelven **≥1** repositorio nuevo de travel, verificado y con la
concesión **leída del fichero**.
🔴 **FALSADOR:** **0**. 📌 Se comprueba con `grep` sobre los 8 ficheros **antes** de escribir una sola fila.
🔑 **Dirección invertida respecto de la 99 a propósito:** la 99 selló `0` para el canal global y fue
**REFUTADA** por `unseen1980/awesome-travel`; `retail` `89` midió que los dos canales se saturan por separado.
**Se sella la lectura que los datos de la 99 sostienen, no la que la 99 escribió.**

### `100-P4` — EL VOCABULARIO DE AUSENCIA EN PROSA ESTÁ INFLADO POR EL COMENTARIO (nominación 2)

De las **`100-M4` = 704** líneas de prosa, las que al auditarse resultan ser una **declaración de ausencia
SOBRE UN REPOSITORIO CONCRETO** (y no comentario metodológico, narración de un defecto o enunciado de una
regla) son **< 50 % = ≤ 351**.
🔴 **FALSADOR:** son **≥ 352**.
🔑 **Es la hipótesis `96-D10`/`99-D9` llevada al contenido: un chequeo de vocabulario no distingue COMETER de
DENUNCIAR, y este corpus narra sus propios defectos en el mismo idioma en que declara sus ausencias.**
📌 La auditoría se hace **por muestra aleatoria con semilla declarada**, porque 704 líneas no se auditan a mano
en una pasada: **n = 60, semilla `100`**, y el intervalo se publica con el punto.

### 🚫 Lo que esta pasada NO predice, y por qué

- **La sonda de ruido `#40` NO se predice: se EJECUTA** (regla heredada). El id **se deriva en código**:
  `rotation.json` dice `travel: 23`, el máximo LEÍDO EN LOS FICHEROS por la forma de publicación del rótulo
  vivo es **#39**, y se publica desde **max(23, 39) + 1 = #40**. **Duodécima pasada en que el campo de flota
  miente, y el sentido del error es el documentado: el campo va POR DEBAJO.**
- **El locus 7** (nominación 4, el mapa que apunta fuera del repositorio) **no se instrumenta, CUARTA pasada, y
  se dice por qué en vez de prometerlo otra vez:** el plano de esta pasada son las huellas y las versiones de
  filas nombradas, las dos **dentro** del repositorio; el locus 7 es por definición **fuera**, y requiere
  resolver catálogos de terceros que este entorno no alcanza (`intel/market.md` ya declara los dominios de la
  UE inalcanzables). 🔴 **Nominarlo una quinta vez sin instrumento sería prometer; declararlo es lo honesto.**
- **La nominación 5** (ceguera de la API sobre los 236 de `99-M3`) **se deja fuera del sello**: el plano de
  `100-P2` ya consume el presupuesto de red de la pasada sobre 60 repositorios, y **sellar dos barridos de red
  y cumplir uno es cómo se fabrica un «impuntuable» a posteriori.**
- **Atribución regional del plano principal:** un `rstrip()` y un título de licencia **no traen código de
  país**, igual que una huella en la 99 y un identificador SPDX en la 98. **CUARTA pasada consecutiva sin
  corte regional del plano principal, sellado ANTES de medir.** Se contesta región por región con lo que haya
  y **el hueco se escribe**.

---

## 2. Cómo se puntúa

**Puntuable:** `100-P1a`, `100-P1b`, `100-P1c`, `100-P2`, `100-P2b`, `100-P3a`, `100-P3b`, `100-P4` =
**8 mitades**.
Un rojo **por un mecanismo distinto del nombrado** se puntúa como **FALLO** (obligación 92).

## 3. Chequeo de colisión por subcadena de los identificadores (obligación 115)

`100-M1`…`100-M5` y `100-P1`…`100-P4`: comprobado sobre los 8 ficheros **antes** de sellar — **0 colisiones**.
