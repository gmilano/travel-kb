# Sobre de predicciones — pasada 99 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub, ANTES del primer
`git ls-remote` de un repositorio MEDIDO y ANTES del primer byte de `raw.githubusercontent.com`.** Se hereda
literal la precisión que acuñó la 93 y repitieron la 94–98: el clon de `gmilano/travel-kb` precede
necesariamente a todo, porque sin él no se conocen ni las convenciones ni el fichero donde se escribe el sello.
Lo que de verdad se sella antes es **el canal de medida**: al escribir este byte **no se ha tocado ninguna URL
de repositorio, ninguna consulta y ninguna API**. Todo lo que la sección 0 declara MEDIDO se midió con
`os.walk` y expresiones regulares **sobre el clon local**, que es lectura local. **Sellar después de leer sería
sellar sabiendo.**

Plano nominado por la pasada 98, **nominación 2, literal**: ***«RE-COMPROBAR LAS HUELLAS PUBLICADAS. `98-D7` es
la primera re-comprobación de una huella en esta KB y FALLÓ. Pregunta: de las huellas sha256 publicadas en
`agents/top.md` y `repos/foundations.md`, ¿cuántas reproducen hoy? Declárese `n_min` antes.»*** Y
**nominación 1**: ***«QUE LA PUERTA COMPRUEBE `Patrón 130` EN CADA PASADA… Bar: 0. Y hágase con un extractor
que NO detecte por forma (`98-D6`): la lista de candidatos se audita o no se publica.»***

Reglas de sellado vigentes, heredadas: **(53, reconfirmada 79–98) SE SELLAN FORMAS, NO CIFRAS** — donde se
sella una cifra se declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`)
Séllense predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU
AFIRMACIÓN.** **(obligación 76) UN FALSADOR SE REDACTA TAN ANCHO COMO SU AFIRMACIÓN.** **(obligación 82) TODO
«NO EXISTE» SE ESCRIBE «NO EXISTE O ES PRIVADO»**, y **VACÍO es estado propio, distinto de MUERTO.**
**(obligación 92) ROJOS POR OTRO MECANISMO QUE EL NOMBRADO SE PUNTÚAN COMO FALLO.** **(obligación 110) UN
FALSADOR SOBRE UNA RESTRICCIÓN DEBE DISTINGUIR SU DIRECCIÓN.** **(obligación 113) TODA EDICIÓN DE TEXTO SE
ANCLA CON UN CONTEO DE COINCIDENCIAS.** **(obligación 114) EL CANAL QUE PRODUCE ES EL NOMBRE ACUÑADO DE UN
ARTEFACTO QUE YA SE TIENE** ⇒ **la sonda de ruido `#39` se corre ANTES que las ocho consultas.**
**(obligación 115) UN IDENTIFICADOR DE DENOMINADOR SE COMPRUEBA CONTRA COLISIÓN POR SUBCADENA EN EL CORPUS
ENTERO ANTES DE SELLARSE.** **(obligación 116, de la 98) UNA CIFRA HEREDADA DE UNA NOMINACIÓN SE RE-DERIVA DE
LOS BYTES ANTES DE USARSE COMO DENOMINADOR.** **(`retail` `89-P1`) NO SE SELLA UNA COTA DE CONCENTRACIÓN SOBRE
UNA TAXONOMÍA CON CLASE RESIDUAL.** **(obligación 111) UNA AFIRMACIÓN HEREDADA ES UNA HIPÓTESIS Y SE AUDITA
ANTES DE SELLAR SOBRE ELLA.**

## 🔴 Obligación nueva que esta pasada propone y aplica a sí misma

**(obligación 117) UNA HUELLA SE PUBLICA CON LA RUTA Y LA RAMA QUE LA PRODUJERON, O NO ES RE-COMPROBABLE.**
Medido en 0.3 **antes de sellar**: de las afirmaciones de huella auditadas, **sólo una parte publica la ruta**
y **ninguna publica la rama**. Una huella sin ruta obliga al que la re-comprueba a **adivinar el fichero**, y
entonces un fallo no distingue «el fichero cambió» de «miré el fichero equivocado». 🔑 **`98-D7` pudo
re-comprobarse sólo porque esas dos filas SÍ traían `main/LICENSE.md` y `main/LICENSE`.** La obligación nace de
que **12 de 19** del canal 1 traen ruta, y el resto deja la re-comprobación a merced de un barrido de grafías.

---

## 0. Lo MEDIDO antes de sellar (lectura local, `os.walk` + regex sobre el clon)

### 0.1 — Tamaño del corpus, HOY

| magnitud | valor |
|---|---|
| los 8 ficheros de contenido | **7.105.994 B** (la 98 cerró en 7.044.268 B: **+61.726 B**) |
| el repositorio entero sin `.git` | **9.705.117 B** |
| slugs `github.com/owner/repo` distintos en los 8 ficheros | **1.712** (la 98: 1.710) |

### 0.2 — El estrato, y la cifra de la nominación 5 que SÍ reproduce

| identificador | definición | valor medido |
|---|---|---|
| **`99-M1`** | slugs distintos `github.com/owner/repo` en los 8 ficheros | **1.712** |
| **`99-M2`** | estrato **≥5** de los 8 ficheros de contenido, sin tope de tamaño | **105** |
| **`99-M3`** | estrato **≥4** de los 8 ficheros, sin tope | **236** |

📌 **Obligación 116 aplicada y la cifra heredada REPRODUCE por una vez:** la nominación 5 de la 98 dice que
*«el escalón de 4 ficheros añade 131»*. Medido: **236 − 105 = 131, exacto.** Se declara porque la 98 nació de
que la cifra de su nominación **no** reproducía; ésta sí, con la misma definición de «cita» que la 98 fijó.

### 0.3 — 🥇 EL DENOMINADOR DE LA NOMINACIÓN 2, CONSTRUIDO SIN DETECTAR POR FORMA

**Definición sellada de AFIRMACIÓN DE HUELLA** (para que el denominador no sea «un número»): una línea de los
8 ficheros que contenga **(a)** el rótulo literal `sha256` y un hex de 12–64 entre comillas invertidas **en la
misma línea**, y **(b)** un slug `owner/repo`. 🔴 **No se coge «cualquier hex de 12»** — eso es `98-D6` otra
vez, y esta KB publica md5, JWT y shas de commit en los mismos ficheros.

| canal | cómo nombra el repositorio | afirmaciones |
|---|---|---|
| canal 1 | enlace `github.com/owner/repo` en la línea | **19** |
| canal 2 | slug en prosa, `` `owner/repo` `` con backticks | **7** |
| **`99-M4`** | **total de candidatos ANTES de auditar** | **26** |

**Líneas con rótulo `sha256` + hex en total: 47.** Las **28** sin slug en la línea se declaran **FUERA del
denominador y la razón se declara con ellas**: entre ellas están `repos/trending.md:99-100`, que son el
**relato de `98-D7`** —citan la huella vieja y la nueva— y **no son afirmaciones, son comentario sobre una
afirmación.** 🔑 **Meter el comentario en el denominador habría contado dos veces el único fallo conocido, y en
la dirección que infla el fracaso.**

🔴 **LA AUDITORÍA MANUAL YA MORDIÓ, ANTES DE SELLAR** ⇒ `99-D1`: el extractor de rutas devolvió
**`license-files`** como ruta de fichero en `agents/top.md:2596` — y `license-files` **no es un fichero: es el
nombre de un campo de `pyproject.toml`.** `LICEN[CS]E[\w.-]*` admite todo lo que empieza por «licens».
**Es `98-D6` reproducido por mí una pasada después, y lo cazó la auditoría, no el código.**

---

## 1. Predicciones

### `99-P1` — 🥇🥇 LA RE-COMPROBACIÓN DE LAS HUELLAS (nominación 2), PARTIDA EN DOS

**`99-P1a`** — Sobre las afirmaciones de huella **auditadas** de `99-M4`, las que **reproducen hoy**
(tamaño en bytes **Y** los 12 primeros hex del sha256, leyendo el fichero por `raw.githubusercontent.com`)
son **≥ `n_min` = 18**.
🔴 **FALSADOR:** reproducen **≤ 17**.
📌 `n_min` se declara **antes de leer un solo byte de red**, como pide la nominación. Razón del 18: los textos
canónicos (GPL-3.0 35.148 B, Apache-2.0 11.357 B, MIT ~1.07 KB) **no cambian**, y el corpus está dominado por
ellos; el fallo esperado vive en las MIT con año de copyright y en repos que reorganizaron el árbol.

**`99-P1b`** — **Al menos una** afirmación falla **por un repositorio distinto del par `riege` ya conocido**.
🔴 **FALSADOR:** los únicos fallos son los dos `riege` de `98-D7`, o no falla ninguno.
🔑 **Separado de `P1a` a propósito:** una tasa alta de reproducción y la existencia de un fallo nuevo **son
compatibles**, y una predicción que las junte no se puede puntuar.

**`99-P1c`** — De las afirmaciones **SIN ruta publicada** (obligación 117), la fracción que reproduce es
**MENOR** que la de las que sí la publican.
🔴 **FALSADOR:** es **igual o mayor**. ⚠️ **Puede quedar INPUNTUABLE** si el barrido de grafías resuelve la
ruta en todas; se declara la condición de impuntuabilidad **antes**, no después.

### `99-P2` — 🥇 LA BRECHA DE `Patrón 130` (nominación 1), CON BAR 0

Tras **sembrar el lector desde las tablas**, el número de **familias de licencia publicadas en los 8 ficheros
que el lector NO resuelve** es **0**.
🔴 **FALSADOR:** queda **≥1** familia publicada sin resolver.
🔴 **Y la lista de candidatos a «familia» se AUDITA a mano antes de contarse**, porque `98-D6` demostró que
detectar identificadores por su forma admite `NOM-012-TUR-2016`, `NR-28` y `CVE-2025-52940`. **El número que
vale es el que sobrevive a la auditoría.** **Cero red.**

### `99-P3` — LOS MANIFIESTOS EN CONFLICTO (nominación 3): UN ARREGLO SIN CASO ES UNA HIPÓTESIS

`98-D3` quitó el `break` del locus 2 **sin un solo repositorio que ejercitara el arreglo**. Sobre el estrato
`99-M2` = 105: los repositorios con **≥2 manifiestos legibles** son **≥ 8**.
🔴 **FALSADOR:** son **≤ 7**.
Y **partido**: **`99-P3b`** — en **≥1** de ellos los manifiestos **declaran licencias distintas tras
normalizar**. 🔴 **FALSADOR:** en ninguno discrepan tras normalizar (es decir, el arreglo de `98-D3` sigue sin
caso que lo pruebe, y se declarará así).

### `99-P4` — LAS OCHO CONSULTAS OBLIGADAS, CON LAS DOS MITADES SEPARADAS

**`99-P4a`** — Las **4 consultas REGIONALES** devuelven **0** repositorios de travel no publicados ya aquí
(**decimosexta pasada consecutiva de saturación regional**).
🔴 **FALSADOR:** **≥1** repositorio nuevo, verificado y de la industria, sale de una consulta regional.
**`99-P4b`** — Las **4 consultas GLOBALES** devuelven **0** repositorios nuevos de travel.
🔴 **FALSADOR:** **≥1**. 📌 Se comprueba con `grep` sobre los 8 ficheros **antes** de escribir una sola fila,
como hizo la 98 con `TelivityAI/otaip` y `Trunks820/Yuntu`.
🔑 **Separadas porque la 98 las encontró saturadas a la vez y `retail` midió que son DOS CANALES:** allí lo
regional estaba saturado y lo global **no**.

### `99-P5` — LA API DE GITHUB SOBRE LAS HUELLAS

Donde la API de GitHub reporta `license.spdx_id` para un repositorio cuya huella se re-comprueba en `99-P1`, el
identificador de la API **discrepa de la familia leída de los bytes** en **≥1** caso.
🔴 **FALSADOR:** coincide en todos.
📌 Dirección declarada (obligación 110): la discrepancia esperada es **la API más PERMISIVA o más CIEGA**
(`NOASSERTION` donde hay concesión clara), que es el sentido medido en `retail` `89` y en `travel` `98`.
🥇 **Pero la 98 midió la inversión** —sobre los dos `riege` la API acertó y el lector propio estuvo CIEGO—
así que **el falsador NO exige dirección**: cualquier discrepancia cuenta, y la dirección se declara aparte.

### 🚫 Lo que esta pasada NO predice, y por qué

- **La sonda de ruido `#39` NO se predice: se EJECUTA** (regla heredada, «prohibido predecir sondas
  heredadas»). El id **se deriva en código**: `rotation.json` dice `travel: 23`, el máximo LEÍDO EN LOS
  FICHEROS es **#38**, y se publica desde **max(23, 38) + 1 = #39**. **Undécima pasada en que el campo de
  flota miente, y el sentido del error es el documentado: el campo va POR DEBAJO.**
- **El contenido de las 12 entradas de licencia múltiple ya leídas** (§736, `agents/top.md`): está publicado,
  predecirlo sería predecir lo que ya se sabe.
- **El locus 7** (nominación 4, el mapa que apunta fuera del repositorio) **no se instrumenta esta pasada y se
  declara en vez de prometerse**: lleva **dos** pasadas nominado y ésta lo deja **tres**. 🔴 Declararlo es más
  honesto que sellar una predicción que el plano de esta pasada no alcanza.
- **Atribución regional del plano principal:** una huella sha256 **no trae código de país**, igual que un
  identificador SPDX en la 98 y un `REUSE.toml` en la 97. **TERCERA pasada consecutiva sin corte regional del
  plano principal, sellado ANTES de medir.** Se contesta región por región con lo que haya, y **el hueco se
  escribe**.

---

## 2. Cómo se puntúa

**Puntuable:** `99-P1a`, `99-P1b`, `99-P2`, `99-P3`, `99-P3b`, `99-P4a`, `99-P4b`, `99-P5` = **8 mitades**.
**Condicionalmente impuntuable y declarado antes:** `99-P1c`.
Un rojo **por un mecanismo distinto del nombrado** se puntúa como **FALLO** (obligación 92).

## 3. Chequeo de colisión por subcadena de los identificadores (obligación 115)

`99-M1`…`99-M4` y `99-P1`…`99-P5`: comprobado sobre los 8 ficheros **antes** de sellar — **0 colisiones**.
