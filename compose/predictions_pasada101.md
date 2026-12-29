# Sobre de predicciones — pasada 101 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub, ANTES del primer
`git ls-remote` de un repositorio MEDIDO y ANTES del primer byte de `raw.githubusercontent.com`.** Se hereda
literal la precisión de la 93–100: el clon de `gmilano/travel-kb` precede necesariamente a todo, porque sin él
no se conocen ni las convenciones ni el fichero donde se escribe el sello. Lo que de verdad se sella antes es
**el canal de medida**: al escribir este byte **no se ha tocado ninguna URL de repositorio, ninguna consulta y
ninguna API**. Todo lo que la sección 0 declara MEDIDO se midió con `os.walk`, `importlib` sobre los
instrumentos de la 99/100 y expresiones regulares **sobre el clon local**, que es lectura local.
**Sellar después de leer sería sellar sabiendo.**

Plano nominado por la pasada 100, **nominación 1, literal**: ***«ESCRIBIR LAS 83 FILAS… ¿cuántas de las 83
quedan escritas con su versión, con conteo de coincidencias por edición (obligación 113), sin tocar una sola
fila que no esté en la lista? Declárese `n_min`. Cero red.»*** Y **nominación 2**: ***«EL VOCABULARIO DE
AUSENCIA ES AMBIGUO ENTRE DOS DOMINIOS… de las ~106 declaraciones reales, ¿cuántas hablan de permisos de VIAJE
y no de software, y qué vocabulario las separa?»*** Y se acata **la nominación 3**: ***«PONER LOS BARES DONDE
DUELAN: ningún bar de la 101 se sella por debajo del 80 % de lo que la 100 ya midió para esa magnitud.»***

Reglas de sellado vigentes, heredadas: **(53, reconfirmada 79–100) SE SELLAN FORMAS, NO CIFRAS** — donde se
sella una cifra se declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`)
Séllense predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU
AFIRMACIÓN.** **(obligación 76) UN FALSADOR SE REDACTA TAN ANCHO COMO SU AFIRMACIÓN.** **(obligación 82) TODO
«NO EXISTE» SE ESCRIBE «NO EXISTE O ES PRIVADO»**, y **VACÍO es estado propio, distinto de MUERTO.**
**(obligación 92) ROJOS POR OTRO MECANISMO QUE EL NOMBRADO SE PUNTÚAN COMO FALLO.** **(obligación 110) UN
FALSADOR SOBRE UNA RESTRICCIÓN DEBE DISTINGUIR SU DIRECCIÓN.** **(obligación 113) TODA EDICIÓN DE TEXTO SE
ANCLA CON UN CONTEO DE COINCIDENCIAS.** **(obligación 114) EL CANAL QUE PRODUCE ES EL NOMBRE ACUÑADO DE UN
ARTEFACTO QUE YA SE TIENE** ⇒ **la sonda de ruido `#41` se corre ANTES que las ocho consultas.**
**(obligación 115) UN IDENTIFICADOR DE DENOMINADOR SE COMPRUEBA CONTRA COLISIÓN POR SUBCADENA.**
**(obligación 116) UNA CIFRA HEREDADA DE UNA NOMINACIÓN SE RE-DERIVA DE LOS BYTES ANTES DE USARSE COMO
DENOMINADOR.** **(obligación 117) UNA HUELLA SE PUBLICA CON LA RUTA Y LA RAMA QUE LA PRODUJERON.**
**(obligación 118) UN DESGLOSE SE PUBLICA CON SU SUMA.** **(obligación 119) UNA COTA SE SELLA CON SU UNIDAD DE
CONTEO.** **(`retail` `89-P1`) NO SE SELLA UNA COTA DE CONCENTRACIÓN SOBRE UNA TAXONOMÍA CON CLASE RESIDUAL.**
**(obligación 111) UNA AFIRMACIÓN HEREDADA ES UNA HIPÓTESIS Y SE AUDITA ANTES DE SELLAR SOBRE ELLA.**

## 🔴 Obligación nueva que esta pasada propone y aplica a sí misma

**(obligación 120) UN NÚMERO DE LÍNEA PUBLICADO EN UN CORPUS CON PREPEND CADUCA EN CUANTO SE ESCRIBE: UNA FILA
SE LOCALIZA POR CONTENIDO, NUNCA POR LÍNEA HEREDADA.** Medido en §0.2 **antes de sellar**: de los **83** pares
`(fichero, línea, familia, repo)` que la nominación 1 entrega, **sólo 11 apuntan hoy a una fila que sostenga la
afirmación**, y el mecanismo **no es azar**: hay un desfase **CONSTANTE de +38 en `agents/trending.md` y de +28
en `repos/trending.md`**, que es exactamente el tamaño del bloque que **la propia pasada 100 antepuso a esos
dos ficheros después de medirlos**. 🔑 **Es la obligación 85 (`88-D4`) en una forma que no se había visto: la
85 obliga a medir la frontera de un bloque DENTRO del insertador, y esto dice que el problema no es sólo de
fronteras, sino de TODA coordenada de línea publicada hacia el futuro en un fichero que crece POR ARRIBA.**
🔴 **Y la trampa está en que el fallo no se parece a un fallo:** en 50 de los 83 casos la línea heredada apunta
a una fila **que nombra el repo correcto y ya trae la versión**, de modo que un corrector apresurado la daría
por «ya hecha» y cerraría la nominación sin escribir nada.

---

## 0. Lo MEDIDO antes de sellar (lectura local: `os.walk` + `importlib` + regex sobre el clon)

Instrumentos: `compose/pasada101_auditoria_filas.py`, `compose/pasada101_desnudas_vivas.py`.
Reutilizan `pasada99_familias_publicadas.py` (`celdas_de_columna_licencia`, `valor_declarado`) y
`pasada100_desnudas.py` (`desnuda`) **sin modificarlos**, que es la forma de no cambiar la regla al heredarla.

### 0.1 — Tamaño del corpus, HOY

| magnitud | valor | la 100 cerró en | delta |
|---|---|---|---|
| los 8 ficheros de contenido | **7.225.334 B** | 7.165.993 B | **+59.341 B** |
| el repositorio entero sin `.git` | **10.200.636 B** | 9.945.977 B | **+254.659 B** |
| `101-M1` slugs distintos, **sin plegar caja** | **1.714** | 1.713 | **+1** |
| `101-M1′` los mismos, **plegando a minúsculas** | **1.709** | 1.708 | **+1** |

📌 Se publican **las dos normalizaciones con su regla** (`100-D3`): un denominador sin su regla de normalización
no es re-derivable.

### 0.2 — 🥇🥇 `101-M2`: LA LISTA HEREDADA DE 83 FILAS NO LOCALIZA HOY LO QUE DICE LOCALIZAR

Pregunta aplicada, literal de `retail` `89-G2`: ***¿está el valor registrado EN la fila del slug, en el fichero
que la tabla CITA?*** Clases declaradas antes de contar:

| veredicto | definición | filas |
|---|---|---|
| `ANCLA_OK` | la línea citada nombra el repo **y** publica la familia desnuda | **11** |
| `DESPLAZADA` | el par repo+familia existe en el fichero, pero en **otra** línea | **3** |
| `YA_CORREGIDA` | la línea nombra el repo y **ya trae versión** | **50** |
| `AUSENTE` | ni la línea ni el fichero sostienen la afirmación en esa coordenada | **19** |
| **suma** | — | **83** ✅ *(obligación 118: el desglose suma su total)* |

**El mecanismo, nombrado:** `agents/trending.md` **+38** · `repos/trending.md` **+28** — **el tamaño del
prepend de la 100**. ⇒ **obligación 120.**

### 0.3 — `101-M3`: LAS CELDAS DE FAMILIA DESNUDA, RE-DERIVADAS VIVAS (obligación 116)

Regla heredada **sin tocar** de `pasada100_desnudas.py`: valor declarado que es **exactamente** el nombre de una
familia **con versiones incompatibles entre sí**, **sin ningún dígito**. (`MIT`, `ISC`, `Unlicense`, `WTFPL`,
`ODbL` **quedan fuera**: no tienen versión que omitir — `100-D2`.)

| identificador | definición | valor |
|---|---|---|
| **`101-M3`** | celdas de familia desnuda **versionada**, hoy | **95** ✅ **reproduce `100-M3` exacto** |
| **`101-M4`** | de ésas, **EDITABLES** = ancla viva **+** versión leída por la 100 **+** misma familia | **78** |
| — | celdas **sin slug** en su propia fila | 8 |
| — | celdas cuyo repo **no tiene versión leída** | 9 (8 repos distintos) |
| **suma** | — | **95** ✅ *(obligación 118)* |

Desglose de las **78** por familia y versión destino, **con su suma** (obligación 118):
**`Apache`→`Apache-2.0` 41 · `GPL`→`GPL-3.0` 16 · `EUPL`→`EUPL-1.2` 11 · `AGPL`→`AGPL-3.0` 5 ·
`MPL`→`MPL-2.0` 3 · `BSD`→`BSD-3-Clause` 2 = 78.**
Reparto por fichero: `repos/foundations.md` 28 · `agents/top.md` 15 · `agents/trending.md` 14 ·
`compose/patterns.md` 6 · `repos/trending.md` 6 · `verticals/solutions.md` 5 · `intel/market.md` 2 ·
`intel/trends.md` 2 = **78** ✅

🔴 **Nótese contra la narrativa de la 100:** la 100 escribió *«cinco filas corregidas nombrándolas»* para la
EUPL, y **hoy quedan 15 celdas `EUPL` desnudas, 11 de ellas editables.** **Corregir la prosa que CITA una fila
no corrige la CELDA**, y la nominación 1 heredó esa confusión.

### 0.4 — ✅ El puntero regional de la 100, VERIFICADO (segunda vez que el método se cierra)

La 100 dejó medido **después** de escribir: **562 · 4015 · 8293 · 12132 · 16313**. **Medido vivo hoy:
562 · 4015 · 8293 · 12132 · 16313 ⇒ desfase `0 · 0 · 0 · 0 · 0` en las cinco.** 🔑 **Segunda pasada
independiente que lo confirma** (la 100 ya verificó el de la 99). **La regla «medir después de escribir»
(`99-D8`) queda cerrada por repetición, no por autoridad.**
🔴 **Aun así la 101 lo vuelve a medir DENTRO de su insertador** (obligación 85): el puntero **comprueba el
desfase, no sustituye la medida.**

### 0.5 — 🔴 Lo que esta pasada AUDITA de la nominación 2 antes de sellar sobre ella

La nominación 2 habla de ***«las ~106 declaraciones reales»***. **Auditado: `~106` es una ESTIMACIÓN por
muestra con IC [42, 169]**, no un censo — la propia 100 lo escribe. 🔴 **Por eso `101-P2` NO se sella sobre
106: se sella sobre el censo de 704 líneas de prosa, que sí es un conteo.** **Sellar un bar sobre el punto
central de un intervalo de confianza es tratar una estimación como un denominador** (obligación 116 en su
forma estadística, y es nueva).

---

## 1. Predicciones

### `101-P1` — 🥇🥇🥇 ESCRIBIR LAS CELDAS (nominación 1), PARTIDA EN TRES. **UNIDAD: CELDAS** (obligación 119)

**`101-P1a`** — De las **`101-M4` = 78** celdas editables, las que quedan **escritas con su versión** son
**≥ `n_min` = 70 CELDAS**.
🔴 **FALSADOR:** quedan escritas **≤ 69 celdas**.
📌 **Unidad declarada: CELDAS, no filas y no repositorios** (`100-D4`: el mismo dato dio dos veredictos
opuestos por no declarar la unidad).
📌 **Acatamiento de la nominación 3, con la cuenta hecha:** la 100 midió **83** para esta magnitud; **el 80 %
es 66,4 ⇒ cualquier bar < 67 estaría prohibido. 70 es el 84,3 % de 83 y el 89,7 % de 78.**
📌 **Dirección del fallo esperado** (obligación 110): **colisión de anclaje**, no falta de dato — una celda cuyo
texto aparece más de una vez en el fichero no se puede editar con conteo de coincidencias **1** y **se dejará
sin tocar antes que arriesgar una edición ciega**.

**`101-P1b`** — **Cross-check con instrumento distinto:** re-medido `101-M3` **después** de escribir, el censo
de celdas de familia desnuda versionada **baja a ≤ 25**.
🔴 **FALSADOR:** queda **≥ 26**.
🔑 **No es independiente de `P1a` y se declara así:** existe para cazar el fallo que `P1a` no puede ver — que la
cadena se escriba y la celda **siga parseando como desnuda**. **Un `sed` que corre sin error no es una medida.**

**`101-P1c`** — **Ni una sola celda que NO esté en la lista de 78 cambia de valor declarado.** Comprobado
re-corriendo `pasada99_familias_publicadas.py` sobre los 8 ficheros y **difiendo el censo completo de valores**.
🔴 **FALSADOR:** cambia **≥ 1** celda fuera de la lista.
🔑 **Es la mitad que la nominación pide literalmente** (*«sin tocar una sola fila que no esté en la lista»*) **y
la que de verdad puede salir mal**, porque `Apache` a secas aparece también en prosa.

### `101-P2` — 🥇🥇 EL VOCABULARIO DE AUSENCIA ES AMBIGUO ENTRE DOS DOMINIOS (nominación 2)

**`101-P2a`** — Sobre el censo de **704** líneas de prosa con vocabulario de ausencia (**el conteo, no la
estimación de 106**), las que se refieren a un **permiso de PERSONA / VIAJE** (autorización de menor, visado,
licencia de conducir, permiso de embarque) y **no** a una concesión de software son **≥ 3**.
🔴 **FALSADOR:** son **≤ 2**, es decir el caso que la 100 encontró es único o casi.
📌 **Dirección declarada:** la 100 halló **1 en una muestra de 60 (1,7 %)**; si esa tasa fuera el censo, serían
**~12 en 704**. **Sellar ≥ 3 es ponerse por debajo de la proyección a propósito**, porque la clase es rara y el
extractor puede no tener vocabulario para ella. **Unidad: LÍNEAS de prosa.**

**`101-P2b`** — Esas líneas se **concentran en ≤ 2 de los 8 ficheros**.
🔴 **FALSADOR:** aparecen en **≥ 3 ficheros**.
📌 **Razón declarada antes de medir:** las recetas de documento de viaje viven en `compose/patterns.md` y los
regímenes de frontera en `intel/market.md`; **si salen repartidas por seis ficheros, la ambigüedad es del
corpus entero y no de dos capítulos**, que es una conclusión distinta y más cara.

### `101-P3` — LAS OCHO CONSULTAS OBLIGADAS, CON LAS DOS MITADES SEPARADAS

**`101-P3a`** — Las **4 consultas REGIONALES** devuelven **0** repositorios de travel no publicados ya aquí
(**decimoctava pasada consecutiva de saturación regional**).
🔴 **FALSADOR:** **≥1** repositorio nuevo, verificado y de la industria, sale de una consulta regional.

**`101-P3b`** — Las **4 consultas GLOBALES** devuelven **≥1** repositorio nuevo de travel, verificado y con la
concesión **leída del fichero**, no del badge ni del campo de la API.
🔴 **FALSADOR:** **0**.
📌 Se comprueba con `grep` sobre los 8 ficheros **antes** de escribir una sola fila.
🔑 **La 100 acertó esto con exactamente 1 repositorio, y ese 1 llegó por un slug SIN palabra de dominio**
(`100-D5`). **Se sella la misma dirección sabiendo que el margen es de uno.**

### 🚫 Lo que esta pasada NO predice, y por qué

- **La sonda de ruido `#41` NO se predice: se EJECUTA** (regla heredada). El id **se deriva en código**:
  `rotation.json` dice `travel: 23`, el máximo LEÍDO EN LOS FICHEROS por la forma de publicación del rótulo
  vivo es **#40**, y se publica desde **max(23, 40) + 1 = #41**. **Decimotercera pasada en que el campo de
  flota miente, y el sentido del error es el documentado: el campo va POR DEBAJO.**
- **El locus 7** (el mapa que apunta fuera del repositorio) **no se instrumenta, QUINTA pasada, y se dice por
  qué en vez de prometerlo otra vez:** el plano de esta pasada es **edición de celdas dentro del repositorio**;
  el locus 7 es por definición **fuera**, y requiere catálogos de terceros que este entorno no alcanza
  (`intel/market.md` ya declara los dominios de la UE inalcanzables). 🔴 **Sexta vez que se nombra sin
  instrumento.**
- **La nominación 4** (ceguera de la API sobre los 236 de `99-M3`) **se deja fuera del sello por segunda vez, y
  se declara como la 100 pidió**: el presupuesto de esta pasada se va en **78 ediciones ancladas + un censo de
  704 líneas**, y **sellar dos barridos y cumplir uno es cómo se fabrica un «impuntuable» a posteriori.**
- **Atribución regional del plano principal:** una versión de licencia **no trae código de país** — con la
  excepción ya medida y cerrada de la **EUPL** (`Patrón 137`). **QUINTA pasada consecutiva sin corte regional
  del plano principal, sellado ANTES de medir.** Se contesta región por región con lo que haya y **el hueco se
  escribe**.

---

## 2. Cómo se puntúa

**Puntuable:** `101-P1a`, `101-P1b`, `101-P1c`, `101-P2a`, `101-P2b`, `101-P3a`, `101-P3b` = **7 mitades**.
Un rojo **por un mecanismo distinto del nombrado** se puntúa como **FALLO** (obligación 92).
**Toda cota lleva su unidad de conteo escrita** (obligación 119).

## 3. Chequeo de colisión por subcadena de los identificadores (obligación 115)

`101-M1`…`101-M4` y `101-P1`…`101-P3`: comprobado sobre los 8 ficheros **antes** de sellar — **0 colisiones**.
