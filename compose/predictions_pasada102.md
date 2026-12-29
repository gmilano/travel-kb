# Sobre de predicciones — pasada 102 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub, ANTES del primer
`git ls-remote` y ANTES del primer byte de `raw.githubusercontent.com`.** Se hereda literal la precisión de la
93–101: el clon de `gmilano/travel-kb` precede necesariamente a todo, porque sin él no se conocen ni las
convenciones ni el fichero donde se escribe el sello. Lo que de verdad se sella antes es **el canal de medida**:
al escribir este byte **no se ha tocado ninguna URL de repositorio, ninguna consulta y ninguna API**. Todo lo que
la sección 0 declara MEDIDO se midió con `open()`, `os.walk`, `importlib` sobre los instrumentos de la 99/100 y
expresiones regulares **sobre el clon local**, que es lectura local. **Sellar después de leer sería sellar
sabiendo.**

Plano nominado por la pasada 101, **nominación 1, literal**: ***«ARREGLAR `valor_declarado()` Y RE-MEDIR TODO LO
QUE DEPENDE DE ÉL… ¿cuántas celdas de familia desnuda quedan, y cuántas de las 509 "valores distintos" del censo
se fusionan? Declárese `n_min` y la UNIDAD. Cero red.»*** Y **nominación 2**: ***«REPETIR EL BARRIDO DE API EN
CASTELLANO Y PORTUGUÉS… ¿cuántos repositorios de LATAM aparecen que 18 pasadas no vieron?»*** Y se acata la
**nominación 3**: ***«ningún bar se sella sobre un denominador que no haya pasado una fixtura con control
positivo y negativo en la misma pasada.»***

🔑 **La nominación 1 es de CERO RED y por eso está RESUELTA EN LA SECCIÓN 0, no sellada como predicción.**
**Sellar una pregunta que ya se puede contestar con lectura local sería sellar sabiendo.** Lo que esta pasada
sella son las cuatro cosas que **no se pueden saber sin red**: el barrido en castellano y portugués, las ocho
consultas obligadas, el cierre de las 10 celdas que quedan, y la concesión anclada a un tag.

Reglas de sellado vigentes, heredadas: **(53, reconfirmada 79–101) SE SELLAN FORMAS, NO CIFRAS** — donde se
sella una cifra se declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`)
Séllense predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU
AFIRMACIÓN.** **(obligación 76) UN FALSADOR SE REDACTA TAN ANCHO COMO SU AFIRMACIÓN.** **(obligación 82) TODO
«NO EXISTE» SE ESCRIBE «NO EXISTE O ES PRIVADO»**, y **VACÍO es estado propio, distinto de MUERTO.**
**(obligación 92) ROJOS POR OTRO MECANISMO QUE EL NOMBRADO SE PUNTÚAN COMO FALLO.** **(obligación 110) UN
FALSADOR SOBRE UNA RESTRICCIÓN DEBE DISTINGUIR SU DIRECCIÓN.** **(obligación 113) TODA EDICIÓN DE TEXTO SE ANCLA
CON UN CONTEO DE COINCIDENCIAS.** **(obligación 114) EL CANAL QUE PRODUCE ES EL NOMBRE ACUÑADO DE UN ARTEFACTO
QUE YA SE TIENE** ⇒ **la sonda de ruido `#42` se corre ANTES que las ocho consultas.** **(obligación 115) UN
IDENTIFICADOR SE COMPRUEBA CONTRA COLISIÓN POR SUBCADENA.** **(obligación 116) UNA CIFRA HEREDADA SE RE-DERIVA
DE LOS BYTES ANTES DE USARSE COMO DENOMINADOR.** **(obligación 117) UNA HUELLA SE PUBLICA CON LA RUTA Y LA RAMA
QUE LA PRODUJERON.** **(obligación 118) UN DESGLOSE SE PUBLICA CON SU SUMA.** **(obligación 119) UNA COTA SE
SELLA CON SU UNIDAD DE CONTEO.** **(obligación 120) UN NÚMERO DE LÍNEA PUBLICADO EN UN CORPUS CON PREPEND CADUCA:
UNA FILA SE LOCALIZA POR CONTENIDO.** **(obligación 121) UNA COINCIDENCIA EXACTA CON LA MEDICIÓN ANTERIOR ES
FIRMA DE DEFECTO DETERMINISTA, NO DE REPRODUCIBILIDAD.** **(`retail` `89-P1`) NO SE SELLA UNA COTA DE
CONCENTRACIÓN SOBRE UNA TAXONOMÍA CON CLASE RESIDUAL.** **(obligación 111) UNA AFIRMACIÓN HEREDADA ES UNA
HIPÓTESIS Y SE AUDITA ANTES DE SELLAR SOBRE ELLA.**

## 🔴 Obligación nueva que esta pasada propone y aplica a sí misma

**(obligación 122) UNA MÉTRICA DOMINADA POR UNA CLASE QUE NO PUEDE TOMAR EL VALOR MEDIDO NO MIDE NADA.**
Medido en §0.4 **antes de sellar**: de las **1.264** celdas que el lector arreglado sigue clasificando como
«familia desnuda», **1.215 (96,1 %) son `MIT`** — y **`MIT` no tiene versión que declarar**. No es un error del
lector ni del corpus: es que *«familia sin token de versión»* aplicado a `MIT`, `ISC`, `Unlicense` o `WTFPL`
**pregunta por una propiedad que esas familias no pueden tener**. 🔑 **Es `retail` `89-P1` en una forma más
afilada:** allí una clase RESIDUAL absorbía la concentración y hacía la cota invencible; **aquí la clase
dominante es DEFINICIONALMENTE incapaz de la propiedad medida**, que es peor, porque no hay catch-all al que
señalar y la cifra parece un hallazgo. ⇒ **toda cifra de «familia desnuda» de esta KB se publica desde hoy
partida en VERSIONABLES / NO VERSIONABLES, y la cota se pone sólo sobre las versionables.**

---

## 0. Lo MEDIDO antes de sellar (lectura local: `open` + `os.walk` + `importlib` + regex sobre el clon)

Instrumento: `compose/pasada102_lector_arreglado.py`. Reutiliza `celdas_de_columna_licencia()` y `desmarca()` de
`pasada99_familias_publicadas.py` y `desnuda()` de `pasada100_desnudas.py` **sin modificarlos** —
que es la forma de no cambiar la regla al heredarla— y **reimplementa** `valor_declarado()`, porque la
obligación 121 prohíbe re-derivar una cifra con el instrumento que la produjo.

### 0.1 — Tamaño del corpus, HOY (al sellar, es decir DESPUÉS de las escrituras de la 101)

| magnitud | valor | la 101 midió al sellar | delta |
|---|---|---|---|
| los 8 ficheros de contenido | **7.297.973 B** | 7.225.334 B | **+72.639 B** |
| el repositorio entero sin `.git` | **10.392.347 B** | 10.200.636 B | **+191.711 B** |
| `102-M0` slugs distintos, **sin plegar caja** | **1.725** | 1.714 | **+11** |
| `102-M0′` los mismos, **plegando a minúsculas** | **1.720** | 1.709 | **+11** |

📌 Se publican **las dos normalizaciones con su regla** (`100-D3`): un denominador sin su regla de normalización
no es re-derivable. 📌 **Y se declara la fase:** la 101 midió su §0 antes de escribir; estas cifras se miden en
el mismo punto del ciclo, de modo que el delta es exactamente lo que la 101 publicó (`101-D6`: un censo se mide
antes de escribir, un puntero después).

### 0.2 — 🥇🥇🥇 `102-M1`: EL ARREGLO QUE LA NOMINACIÓN 1 PROPONÍA NO FUNCIONA, Y SE DICE POR QUÉ

La nominación 1 proponía dos arreglos. **Los dos se implementaron y los dos se midieron contra 15 fixturas
(10 controles POSITIVOS + 5 NEGATIVOS). Los dos se quedan cortos:**

| lector | arreglo | fixturas rojas | efecto sobre el corpus |
|---|---|---|---|
| **heredado** (99) | — | **5 de 15** | el defecto |
| **variante A** | lookbehind `(?<![\w.\-])`, el que la nominación pedía | **2 de 15** | arregla `Apache-2.0`; **NO** arregla `CC BY 4.0` ni `PolyForm Noncommercial 1.0.0` |
| **variante B** | separador `[,;]` OBLIGATORIO, el otro que pedía | **2 de 15** | 🔴 **fragmenta 141 celdas** (`MIT 1.089 B`) y SUBE los valores distintos de 510 a **554** |
| **variante C** ✅ | **la COMA sale de la clase del número** | **0 de 15** | **0 celdas conservan métrica** |

🔑 **El mecanismo que las dos propuestas no veían:** en `CC BY 4.0` y `PolyForm Noncommercial 1.0.0` **la versión
va separada del nombre por un ESPACIO, no por un guion**, así que ningún lookbehind sobre `[\w.\-]` la protege.
🥇 **Lo que sí la protege es una propiedad del corpus, no de la tipografía de SPDX:** en este corpus el separador
de millares de una cifra de bytes es **`.` o un espacio** (`11.357 B`, `11 351 B`), **nunca una coma**; la coma
es **siempre** el separador entre el valor y su métrica. **Sacando la coma de la clase del número, el número deja
de poder cruzar el separador y la versión sobrevive sola, con separador o sin él.**
📌 **Las tres variantes quedan en el fichero** (`RE_VAR_A`, `RE_VAR_B`, `RE_METRICA_102`) **para que el descarte
sea auditable en vez de silencioso.**

### 0.3 — `102-M2`…`102-M5`: EL RE-MEDIDO, LAS DOS LECTURAS LADO A LADO (obligación 121)

Denominador, auditado y publicado: **625 tablas** con columna de licencia (cabecera + fila separadora) y
**`102-M2` = 3.637 celdas** bajo esa columna.

| magnitud | HEREDADO | ARREGLADO | delta |
|---|---|---|---|
| `102-M3` valores declarados distintos | **510** | **504** | **−6 se fusionan** |
| `102-M4` celdas de familia desnuda, TODAS las familias | **1.348** | **1.264** | **−84** |
| `102-M5` celdas de familia desnuda, **sólo las 8 VERSIONABLES** | **93** | **10** | **−83 (−89,2 %)** |
| celdas cuya lectura CAMBIA | — | **95** | — |
| celdas que aún conservan una métrica | — | **0** | — |

✅ **La nominación 1 queda contestada con número y unidad: quedan `102-M5` = 10 CELDAS, y se fusionan 6 de los
510 valores distintos.**
🔴 **Y queda contestada la parte que la nominación avisaba y nadie había medido:** *«el defecto es de 1.998
celdas arriba, no de 95»*. **Es de 95 celdas exactamente** — 95 cambian de lectura, de 3.637. **La nominación
sobreestimó su propio alcance**, y eso también es un dato: `93 → 10` es el 89,2 % de la clase que la 101
perseguía, pero sobre el corpus entero el lector roto tocaba el **2,6 %** de las celdas.

### 0.4 — 🥇🥇 `102-M6`: LAS QUE QUEDAN NO SON LO QUE EL NOMBRE DE LA CLASE DICE (obligación 122)

Desglose de las **1.264** restantes, con su suma (obligación 118):

| familia | celdas | ¿puede tener versión? |
|---|---|---|
| **MIT** | **1.215** | 🔴 **NO** |
| Unlicense | 18 | 🔴 **NO** |
| ISC | 18 | 🔴 **NO** |
| EUPL | 5 | ✅ sí |
| BSD | 2 | ✅ sí |
| Apache · CC BY · GPL | 1 + 1 + 1 | ✅ sí |
| WTFPL · CC · Creative Commons | 1 + 1 + 1 | 🔴 NO · ⚠️ ambigua · ⚠️ ambigua |
| **SUMA** | **1.264** | — |

🔑 **1.215 de 1.264 (96,1 %) son `MIT`, que no tiene versión que declarar.** ⇒ **obligación 122**, arriba.

### 0.5 — Las 10 celdas que quedan, localizadas por CONTENIDO (obligación 120)

| fichero | familia | texto de la celda |
|---|---|---|
| `agents/top.md` | EUPL | `**EUPL**` |
| `agents/trending.md` | EUPL | `EUPL` |
| `repos/foundations.md` | Apache | `Apache (gemspec, cadena no-SPDX)` |
| `repos/trending.md` | BSD | `BSD` |
| `verticals/solutions.md` | CC BY | `**CC-BY**` |
| `verticals/solutions.md` | EUPL | `**EUPL**, 13.827 B / \`6fc9e709ccbf\`` |
| `intel/trends.md` | GPL | `⛔ **\`GPL (>= 2)\`**` |
| `intel/trends.md` | EUPL | `**\`EUPL\`**` |
| `compose/patterns.md` | BSD | `BSD` |
| `compose/patterns.md` | EUPL | `**EUPL** (vía \`DESCRIPTION\`)` |

🔴 **Se publican los números de línea en el JSON y NO en esta tabla** (obligación 120): dos de los ocho ficheros
crecen POR ARRIBA y la línea caduca en cuanto esta pasada escriba.
🔑 **Y nótese lo que ya se ve sin red: al menos tres de las diez no son filas de repositorio.** `GPL (>= 2)` es
una declaración de `DESCRIPTION` de R y **su versión está DENTRO del paréntesis que `RE_PAREN` borra**;
`Apache (gemspec, cadena no-SPDX)` y `EUPL (vía DESCRIPTION)` nombran **el canal**, no una concesión leída.
**Eso acota lo que `102-P3` puede prometer, y por eso el bar se sella bajo de 10.**

---

## 1. Predicciones

### `102-P1` — 🥇🥇 NOMINACIÓN 2: EL BARRIDO EN CASTELLANO Y PORTUGUÉS. **UNIDAD: REPOSITORIOS (slugs distintos)**

**`102-P1a`** — Un barrido de `gh api search/repositories` con `q=` en **`reservas`, `agencia de viajes`,
`facturacion`, `turismo`, `passagens`, `hospedagem`** (+ filtro temporal) devuelve **≥ `n_min` = 3 REPOSITORIOS
de la industria** cuyo slug **no aparece ya** en los 8 ficheros.
🔴 **FALSADOR:** devuelve **≤ 2**.
📌 **Dirección del fallo esperado** (obligación 110): **colisión de dominio en castellano, no ausencia de
inventario.** `reservas` y `turismo` son palabras comunes; se espera mucho item y poca industria — el simétrico
exacto de `travel` ⊂ `time travel` (`Patrón 136`) en el otro idioma. **Si falla, debe fallar por ruido, no por
vacío.**

**`102-P1b`** — 🥇 **La que de verdad importa:** **≥ 1** de esos repositorios es **atribuible a LATAM por su
propio ARTEFACTO** (README o descripción en castellano/portugués con marca de país o región, o integración de un
servicio LATAM), **nunca por antropónimo**.
🔴 **FALSADOR:** **0** — y entonces **el cero de LATAM sobrevive a un TERCER canal independiente**, que es un
resultado más fuerte que el de la 101 y hay que escribirlo como tal.
📌 **Estado declarado de partida** (obligación 82): 18 pasadas de consulta obligada y 1 barrido en inglés dan
**0**. **Esto no es «no existe»: es «no existe o no es alcanzable por los canales probados».**

**`102-P1c`** — **≥ 1** de los repositorios de `102-P1a` tiene un slug que **no contiene ninguna palabra de la
lista `DOMINIO`** de esta KB, es decir **habría sido invisible para `pertenece()`** (`100-D5`).
🔴 **FALSADOR:** **0** — todos traen palabra de dominio en el slug y el punto ciego de `100-D5` no se
materializa en este canal.

### `102-P2` — LAS OCHO CONSULTAS OBLIGADAS, CON LAS DOS MITADES SEPARADAS. **UNIDAD: REPOSITORIOS**

**`102-P2a`** — Las **4 consultas REGIONALES** devuelven **0** repositorios de travel no publicados ya aquí
(**decimonovena pasada consecutiva de saturación regional**).
🔴 **FALSADOR:** **≥ 1** repositorio nuevo, verificado y de la industria, sale de una consulta regional.

**`102-P2b`** — Las **4 consultas GLOBALES** devuelven **≥ 1** repositorio nuevo de travel, verificado y con la
concesión **leída del fichero**, no del badge ni del campo de la API.
🔴 **FALSADOR:** **0**.
📌 **Se sella sabiendo que la dirección está en disputa:** la 100 acertó con exactamente **1**; **la 101 lo
selló igual y salió REFUTADA a 0**. **Se repite la misma dirección a propósito**, porque dos pasadas seguidas
con el mismo bar y veredictos opuestos es lo único que distingue *canal agotado* de *varianza*.

### `102-P3` — CERRAR LAS 10 CELDAS QUE QUEDAN DE VERDAD. **UNIDAD: CELDAS**

**`102-P3a`** — De las **`102-M5` = 10** celdas, las que quedan **resueltas** —versión escrita tras **leer los
bytes** de la concesión, o **reclasificadas con razón documentada** por no ser fila de repositorio— son
**≥ `n_min` = 6 CELDAS**.
🔴 **FALSADOR:** quedan resueltas **≤ 5**.
📌 **Acatamiento de la nominación 3, con la cuenta hecha:** el denominador **10** salió de un instrumento con
**15 fixturas, 10 positivas y 5 negativas, 0 rojas** (§0.2). **Es la primera vez que esta KB sella una cota
sobre un denominador auditado en la misma pasada.**
📌 **Dirección del fallo esperado:** **no «no se encuentra el fichero» sino «la celda no tiene repositorio que
leer»** — §0.5 ya ve 3 de 10 que nombran un canal (`gemspec`, `DESCRIPTION`) y no un repositorio. **Por eso el
bar es 6 y no 9: 10 celdas no son 10 lecturas posibles.**

### `102-P4` — NOMINACIÓN 4: LA CONCESIÓN ANCLADA A UN TAG, NO A `HEAD`. **UNIDAD: REPOSITORIOS**

**`102-P4a`** — De los **2** repositorios de `sepehr071` (`snapptrip-mcp`, `iran-insurance-mcp`), **≥ 1** publica
**al menos un tag o release**.
🔴 **FALSADOR:** **0 tags en los dos** ⇒ se escribe **VACÍO, no MUERTO ni «no existe»** (obligación 82), y
entonces **la receta de la 101 —«anclar a un tag anterior al cambio»— NO ES EJECUTABLE y hay que decirlo**,
porque esta KB la publicó como accionable en `Patrón 140`.

**`102-P4b`** — **Condicionada a que `102-P4a` acierte:** la concesión **leída en el tag más antiguo
disponible** difiere de la leída en `HEAD` en **≥ 1** de los repositorios con tag.
🔴 **FALSADOR:** coincide en todos ⇒ el eje temporal `(ruta, MOMENTO) → EXPRESIÓN` **existe en la prosa del
`LICENSE` pero no en los artefactos publicados**, que es una conclusión distinta y más débil que la de la 101.
📌 **Si `102-P4a` falla, `102-P4b` se declara IMPUNTUABLE, no refutada** (no hay sobre que puntuar sin tags).

### 🚫 Lo que esta pasada NO predice, y por qué

- **La nominación 1 NO se sella: está RESUELTA en §0.2–§0.5.** Es de cero red y se podía contestar con lectura
  local. **Sellar una pregunta ya contestable es sellar sabiendo**, y esta KB ya tiene una fila de aciertos
  vacuos (`101-P2b`, `retail` `89-P1`) que no quiere ampliar.
- **La sonda de ruido `#42` NO se predice: se EJECUTA** (regla heredada, obligación 114, **antes** de las ocho
  consultas). El id **se deriva en código**: `rotation.json` dice `travel: 23`, el máximo LEÍDO EN LOS FICHEROS
  es **#41**, y se publica desde **max(23, 41) + 1 = #42**. **Decimocuarta pasada de flota en que el campo
  miente, y siempre POR DEBAJO.**
- **El locus 7** (el mapa que apunta fuera del repositorio) **no se instrumenta, SEXTA pasada, y se dice por qué
  en vez de prometerlo:** requiere catálogos de terceros que este entorno no alcanza — `intel/market.md` ya
  declara inalcanzables los dominios oficiales de la UE. 🔴 **Séptima vez que se nombra sin instrumento.**
- **La nominación 5** (ceguera de la API sobre los 236 de `99-M3`) **se deja fuera del sello por tercera vez, y
  ahora con una razón nueva en vez de la de presupuesto:** la nominación 1 avisaba de que `99-M3` *«es una de las
  cifras que el lector roto pudo contaminar»*. **Medido en §0.3: el lector roto tocaba 95 celdas de 3.637.
  Antes de volver a sellar sobre `99-M3` hay que saber si alguna de esas 95 está dentro de sus 236**, y eso es
  una pasada de trazabilidad, no un barrido. **Se nomina mejor planteada para la 103.**
- **Atribución regional del plano principal:** una versión de licencia **no trae código de país** (excepción ya
  cerrada: la EUPL, `Patrón 137`). **SEXTA pasada consecutiva sin corte regional del plano principal, sellado
  ANTES de medir.** 🔑 **Pero esta vez el corte regional lo intenta OTRO plano:** `102-P1b` es exactamente una
  pregunta regional falsable, y es la primera de esta KB que puede falsar el cero de LATAM.

---

## 2. Cómo se puntúa

**Puntuable:** `102-P1a`, `102-P1b`, `102-P1c`, `102-P2a`, `102-P2b`, `102-P3a`, `102-P4a`, `102-P4b` =
**8 mitades** (la última, condicionada: IMPUNTUABLE si `102-P4a` falla).
Un rojo **por un mecanismo distinto del nombrado** se puntúa como **FALLO** (obligación 92).
**Toda cota lleva su unidad de conteo escrita** (obligación 119).
🔴 **Y una regla que esta pasada se aplica por la nominación 3:** un acierto cuyo `n` sea tan pequeño que la cota
se clarea sola se marca **⚠️ VACÍO en su propia fila**, como la 101 hizo con `101-P2b`.

## 3. Chequeo de colisión por subcadena de los identificadores (obligación 115)

`102-M0`…`102-M6` y `102-P1`…`102-P4` con sus mitades (**20 identificadores**): comprobado con `in` sobre los
8 ficheros de contenido **antes** de sellar — **0 colisiones**.
