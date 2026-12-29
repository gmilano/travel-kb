# Sobre de predicciones — pasada 113 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a `search/repositories`, ANTES del
primer `git ls-remote`, ANTES del primer byte de `raw.githubusercontent.com` y ANTES del
`add_repo(access:push)`.** Se hereda literal la precisión de la 93–112: el clon de `gmilano/travel-kb`
precede necesariamente a todo, porque sin él no se conocen ni las convenciones ni el fichero donde se
escribe el sello.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR, Y SE DECLARA EN VEZ DE QUE LO DESCUBRA EL MARCADOR:** se **LEYERON**
(`cat`, `sed -n`, `grep`, `wc`, `python3 -I`) el marcador de la 112 con sus once nominaciones, el sobre de la
112, `compose/pasada112_ruido_resultado.json`, `compose/pasada112_insercion_regional.py`,
`compose/pasada112_agujas8.py`, `compose/pasada112_etiquetas.py`, `compose/pasada112_serie_ruido.py`,
`compose/pasada112_puerta.py`, más las cabeceras y colas de los ocho ficheros de contenido, la serie de
patrones (`grep '^## Patrón'`), el puntero regional (`grep -nE '^### (North America|EMEA|APAC|LATAM)'`) y el
máximo local de la serie de ruido. Se corrió **un solo** recuento propio, `python3 -I` sobre los ocho
ficheros, para los denominadores de corpus de la tabla de abajo. **Leer un artefacto no es ejecutar una
sonda.** No se ejecutó ningún instrumento heredado — en particular **NO** se ejecutaron `pasada106_capas.py`,
`pasada109_capas_lib.py`, `pasada111_admision_v3.py` ni `pasada112_admision_v4.py`.
**Cero red y cero sondas de dominio antes de este sello.**

## 🥇🥇🥇 LA OBLIGACIÓN QUE ESTA PASADA ESTRENA, Y SE LA APLICA A SÍ MISMA EN LAS CINCO COTAS

⇒ **OBLIGACIÓN 140, estrenada aquí (nominación 1 de la 112): toda cota se sella junto a un CONTROL NEGATIVO
DEL OPERADOR — un caso construido o ya etiquetado donde el operador DEBE devolver el valor que falsa la
cota — ejecutado e impreso ANTES de leer el dato nuevo. Si el control negativo no fira, la predicción se
declara NO MEDIBLE y no se cobra, aunque su margen sea enorme.**

Razón, y son dos casos y no una intuición: `112-D5` selló `112-P4a` con margen enorme y la midió **373 de 373
(100 %)** — porque `git log -S` sobre un numeral desnudo devuelve algo en casi cualquier fichero: **el
operador era incapaz de devolver el valor que falsaba.** Y `112-D4` mostró que una validación puede estar
contaminada aunque la aguja sea *otra*, porque el nombre de la aguja estaba en el vocabulario de la receta.
🔑 **La 136 pide la tasa base, la 137 la de la otra dirección, la 139 el margen; ninguna de las tres exige que
el operador PUEDA FALLAR.** La 140 es esa exigencia. ⇒ se propondrá como `Patrón 183`.

🔴 **Y su mitad barata, también obligatoria desde aquí:** antes de sellar, comprobar **en código** que el
nombre de la aguja de validación no aparece en el vocabulario de la receta que se juzga (`112-D4`).

---

## Denominadores conocidos AL SELLAR (obligación 133), todos a RE-DERIVAR (obligación 116)

| Denominador | Valor al sellar | Fuente (artefacto o corpus, leído) | ¿respaldo? |
|---|---|---|---|
| Slugs distintos en los 8 ficheros de contenido | **1885** | recuento propio `python3 -I`, regex `github\.com/<owner>/<repo>` | CORPUS |
| Filas de tabla que citan un slug | **3999** | ídem | CORPUS |
| Fichas etiquetadas por la 112 (8 palabra + 3 objeto) | **330** = 240 + 90 | `pasada112_etiquetas.py` (cabecera) | ARTEFACTO |
| Agujas-PALABRA de la 112 con precisión > 50 % | **0 de 8** (0,0 %) | ídem, `P3_POS` vacío a propósito | ARTEFACTO |
| Agujas-OBJETO de la 112 con precisión > 50 % | **3 de 3** (`bcbp`, `emrtd`, `pkpass`) | marcador 112 + `Patrón 180` | ARTEFACTO |
| Positivos de dominio de esas 3 agujas | **74 de 90** (82,2 %) | marcador 112, titular de `repos/trending.md` | ARTEFACTO |
| **TASA BASE de «aguja supera el 50 %» sobre las 11 de la 112** | **3 de 11 = 27,3 %** | derivado de las dos filas anteriores | ARTEFACTO |
| Filas que casan SÓLO en plural | **13 de 420** y **6 de 897** | `pasada112_plural.json` / marcador 112 (`112-D2`) | ARTEFACTO |
| Términos de `CAPAS` tras la poda | **120** (eran 128; 8 podados) | `pasada112_poda.json` / marcador 112 | ARTEFACTO |
| Repositorios con concesión leída por la 112 | **40**, de los cuales **1** con disyunción | `pasada112_concesiones.json` / `Patrón 182` | ARTEFACTO |
| Denominadores de corpus con origen INEQUÍVOCO | **49 de 373** (13,1 %) | `pasada112_fechado.json` / `112-D5` | ARTEFACTO |
| Serie de ruido de la 112 | **52** (y máximo LOCAL leído en los ficheros HOY = **52**) | `pasada112_ruido_resultado.json: serie` ⇒ **la 113 publica #53** | ARTEFACTO |
| Último `## Patrón N` publicado | **182** (167 cabeceras numeradas; faltan 1–15, nunca existieron con esa forma) ⇒ la 113 abre en **183** | `grep '^## Patrón' compose/patterns.md` | CORPUS |
| Puntero regional de las 5 fronteras | **562 · 4319 · 8981 · 13164 · 17780** | `pasada112_insercion_regional.json: puntero_113` | **CORPUS, CADUCABLE** |

Reglas de sellado vigentes: **(53, reconfirmada 79–112) SE SELLAN FORMAS, NO CIFRAS**; **(133)** cota como
**FRACCIÓN** si el denominador se conoce al sellar, **clase de DOS LADOS** si no. **(114)** prohibido predecir
sondas heredadas: se EJECUTAN. **(`3049-R8`)** séllense predicciones PARTIBLES. **(`retail` `65-R8`)** un
falsador debe ser la NEGACIÓN LÓGICA de su predicción. **(110)** toda comparación de filtros exige las DOS
direcciones. **(82)** lo que no se alcanza no existe o es privado, y se dice. **(124)** el id de ruido sale del
ARTEFACTO anterior y del máximo local **MEDIDO ANTES DE ESCRIBIR** (`112-D6`), nunca del campo de
`rotation.json` (**`travel: 23`, TREINTA ids por debajo de 52**). **(116)** el denominador se RE-DERIVA, con su
FILTRO y no con su NOMBRE. **(132)** clase negativa independiente del instrumento, **(134)** y DIFÍCIL,
**(135)** y con etiquetas que no escribió el instrumento juzgado. **(136)** toda cota de fila, con su TASA BASE
al lado. **(137)** y con la tasa base de LA OTRA DIRECCIÓN, sobre denominador ≥ 10. **(138)** y la validación
en una clase que NO sea la de afinado. **(139)** y con el MARGEN sobre la tasa base declarado; margen ≤ 0 ⇒ NO
PUNTUABLE. **(140, NUEVA)** y con un CONTROL NEGATIVO DEL OPERADOR ejecutado antes de leer el dato.
🔴 **(`108-D2`)** los instrumentos de pasadas anteriores son artefactos SELLADOS: se leen, no se reescriben ni
un byte.

---

## `113-P1` — LA SONDA DE ARTEFACTOS CON NOMBRE PROPIO (nominación 2, 🥇🥇🥇)

`Patrón 180` dejó la receta medida: **el nombre del OBJETO capta (82,2 %), el nombre de la FUNCIÓN no
(0,0 %)**. Esta pasada la pone a trabajar sobre **doce artefactos y programas con nombre propio del vertical**,
sondeados uno a uno como aguja desnuda, **30 fichas cada uno = 360 fichas**.

**Las doce agujas, selladas aquí y clasificadas A PRIORI** (la clasificación se escribe en el instrumento
**antes** de descargar nada, y no se toca después):

| Aguja | Clase a priori | Largo | Qué es |
|---|---|---|---|
| `NeTEx` | **FORMATO** | 5 | XML del CEN para intercambio de redes y horarios |
| `TransXChange` | **FORMATO** | 12 | XML del Reino Unido para horarios de autobús |
| `EDIFACT` | **FORMATO** | 7 | mensaje UN/EDIFACT (el canal histórico del GDS) |
| `GBFS` | **FORMATO** | 4 | JSON de bicicleta/scooter compartido |
| `OSDM` | **FORMATO** | 4 | modelo de venta y distribución de la UIC (ferroviario) |
| `SSIM` | **FORMATO** | 4 | fichero de horarios de IATA |
| `VDS` | **FORMATO** | 3 | Visible Digital Seal de la OACI (código de barras firmado) |
| `SSM` | **FORMATO** | 3 | Standard Schedules Message de IATA |
| `NDC` | **PROGRAMA** | 3 | New Distribution Capability de IATA |
| `PADIS` | **PROGRAMA** | 5 | Passenger and Airport Data Interchange Standards |
| `OpenTravel` | **PROGRAMA** | 10 | OpenTravel Alliance |
| `CIN` | **PROGRAMA** | 3 | Customer Identity Number / Card Issuer Number |

**`113-P1a` — cuántas captan.** *Cota: **≥ 6 de las 12** agujas superan el **50 % de precisión de dominio**
sobre sus 30 fichas.*
**TASA BASE (136): 3 de 11 = 27,3 %** sobre las agujas de la 112 ⇒ esperado **3,3 de 12**.
**TASA BASE DE LA OTRA DIRECCIÓN (137): 8 de 11 (72,7 %) NO superaron el 50 %**, denominador 11 ≥ 10. ✅
**MARGEN (139): +2,7 agujas** sobre la tasa base. ✅ **PUNTUABLE.**
**FALSADOR (negación lógica): ≤ 5 de 12 superan el 50 %.**

**`113-P1b` — la hipótesis que explica cuáles, escrita antes (nominación 2).** *Cota: la clase **FORMATO**
supera el 50 % en **estrictamente más** de la mitad de sus 8 agujas, y la clase **PROGRAMA** lo supera en
**estrictamente menos** de la mitad de sus 4.*
**TASA BASE:** ninguna, el reparto FORMATO/PROGRAMA **nunca se midió en esta KB** ⇒ se sella como **clase de
DOS LADOS** (133): cualquiera de las dos mitades puede caer sola.
**FALSADOR:** que PROGRAMA llegue a ≥ 2 de 4, **o** que FORMATO se quede en ≤ 4 de 8. Cada mitad se puntúa
por separado (`3049-R8`).

**`113-P1c` — el confundido, declarado antes de que lo encuentre el marcador.** 🔴 **Las dos clases
correlacionan con el LARGO del token, y `Patrón 177` ya demostró que un token de 2–4 letras pertenece a otra
industria.** De las 12, **5 tienen ≥ 5 caracteres** (`NeTEx`, `TransXChange`, `EDIFACT`, `PADIS`,
`OpenTravel`) y **7 tienen ≤ 4**. Los dos criterios **discrepan en 7 de 12** (`OSDM`, `GBFS`, `SSIM`, `VDS`,
`SSM` son FORMATO y cortos; `PADIS` y `OpenTravel` son PROGRAMA y largos), así que el experimento **sí**
los separa.
*Cota: el criterio FORMATO/PROGRAMA clasifica **estrictamente más** agujas correctamente que el criterio
`largo ≥ 5`.* **FALSADOR: el largo acierta igual o más.** **TASA BASE: empate (6/6), es decir el azar.**
**MARGEN: ≥ +1 aguja.** ✅ **PUNTUABLE.**

**`113-P1d` — qué trae en filas.** *Clase de DOS LADOS (133: el denominador de repositorios de dominio
nuevos no se conoce al sellar): la sonda aporta **≥ 10 filas NUEVAS** publicables con la concesión **LEÍDA DEL
FICHERO**, slugs que no están hoy entre los **1885** del corpus.* **FALSADOR: ≤ 9 filas nuevas.**
**TASA BASE: la 112 publicó 26 filas nuevas con 3 agujas; la 111, 22 con 1.** ⇒ margen declarado **negativo
en apariencia y no lo es**, porque aquellas tres agujas eran del MISMO estrato y éstas son doce estratos
distintos. 🔴 **Se sella igualmente y se avisa: si sale ≥ 10, es acierto FLOJO.**

### 🔴 CONTROL NEGATIVO DEL OPERADOR de `113-P1` (obligación 140), a ejecutar e imprimir ANTES de leer nada

El operador es *«contar agujas con precisión de dominio > 0,50 sobre 30 fichas»*. Se le pasan, **antes** de
descargar las 360 fichas nuevas, **las fichas YA ETIQUETADAS de la 112**:
- **CONTROL NEGATIVO:** las **8 agujas-PALABRA** (240 fichas). El operador **DEBE devolver 0 de 8**. Si
  devolviera cualquier otra cosa, el operador no puede producir el valor que falsa `113-P1a` y la predicción
  se declara **NO MEDIBLE**.
- **CONTROL POSITIVO (`89-D2` de `retail`: un control negativo sólo es control si algo positivo pasa a su
  lado):** las **3 agujas-OBJETO** (90 fichas). El operador **DEBE devolver 3 de 3**.
- 🔴 **LA MITAD BARATA DE LA 140 (`112-D4`):** se comprueba **en código** que **ninguno de los doce nombres**
  aparece en los **120 términos** de `CAPAS` tras la poda. Si alguno apareciera, esa aguja queda **fuera del
  denominador** antes de medir, no después.

---

## `113-P2` — EL PLURAL, ARREGLADO Y MEDIDO EN LAS DOS DIRECCIONES (nominación 3). CERO RED

`112-D2`: la frontera de palabra que `102-D1` introdujo para matar la subcadena **también mata el plural**
(`passport` no casa `passports`), y **todos los controles del clasificador son en singular**, así que el
agujero es invisible por construcción.

**`113-P2a`** *Cota: añadiendo `s?` a la frontera se recuperan **≥ 10 de las 13** filas de 420 y **≥ 4 de las
6** de 897.* **TASA BASE: 0 y 0** (hoy no se recupera ninguna). **MARGEN: +10 y +4.** ✅ **PUNTUABLE.**
**FALSADOR: ≤ 9 de 13, o ≤ 3 de 6.**

**`113-P2b` — la otra dirección, obligatoria (110).** *Cota: el FP sobre los negativos DIFÍCILES ya
etiquetados por la 112 (clase independiente, 132/134/135) **no sube en más de 2 fichas**.*
**FALSADOR: sube en ≥ 3.** 🔴 **Y se nombra el riesgo concreto antes de medirlo: `otas` puede recuperar
firmware y `vds` ya es un token de tres letras.**

### 🔴 CONTROL NEGATIVO DEL OPERADOR de `113-P2` (obligación 140)

El operador es el patrón con `s?`. **DEBE existir y mostrarse al menos un caso construido donde `s?` produzca
un FALSO POSITIVO** (una cadena que el patrón singular rechaza y el plural admite sin ser de viaje). Si el
instrumento no consigue fabricar ni uno, el patrón no puede fallar y `113-P2b` se declara **NO MEDIBLE**.

---

## `113-P3` — LA CONCESIÓN DOBLE, BARRIDA SIN PARAR EN EL PRIMER ACIERTO (nominación 6). `Patrón 182`

La 112 halló **1 disyunción en 40 repositorios** parando en el primer fichero con HTTP 200. Esta pasada barre
**la lista completa de nombres** sobre los repositorios que lea, sin parar.

**`113-P3a`** *Clase de DOS LADOS (133): entre los repositorios cuya concesión lea esta pasada, **al menos
1** publica **dos familias de licencia distintas** con HTTP 200 en ambas.* **TASA BASE: 1 de 40 = 2,5 %.**
🔴 **MARGEN sobre una tasa base de 2,5 % con un denominador que al sellar no se conoce: se declara NO
PUNTUABLE si el denominador final es < 40** (con menos repositorios que la 112, «al menos 1» está por debajo
de lo esperado y el acierto no significaría nada). **FALSADOR: cero disyunciones sobre ≥ 40 repositorios.**

**`113-P3b` — la dirección que importa legalmente.** *Cota: de las disyunciones halladas, **≥ 1** es **más
permisiva** que lo que informa el campo `license` de la API.* **TASA BASE: 1 de 1 en la 112.**
⇒ **margen 0** ⇒ **DECLARADA NO PUNTUABLE (139)**: se ejecuta y se publica como comprobación; sólo una
refutación sería noticia.

### 🔴 CONTROL NEGATIVO DEL OPERADOR de `113-P3` (obligación 140)

El operador es *«barrer los 44 nombres y agrupar por familia»*. **CONTROL NEGATIVO:** un slug del corpus que
publique **exactamente un** fichero de concesión **DEBE** devolver **una sola familia** — si el operador
devolviera dos para un repositorio de concesión única, estaría fabricando disyunciones y `113-P3a` sería
incobrable. **CONTROL POSITIVO:** `wearekesk/identity-crates`, la disyunción ya conocida, **DEBE** devolver
**dos** (`MIT` y `Apache-2.0`).

---

## `113-P4` — EL CANAL OBLIGADO (las ocho búsquedas). DECLARADO NO PUNTUABLE (139)

**`113-P4a`** *Las cuatro búsquedas REGIONALES no aportan ningún repositorio nuevo verificado.*
**TASA BASE: saturación regional en 7 pasadas consecutivas de `retail` y en todas las de `travel`.**
⇒ **margen 0** ⇒ **NO PUNTUABLE.** Se ejecuta y se publica. **Sólo una refutación sería noticia.**

**`113-P4b`** *Las cuatro búsquedas GLOBALES aportan al menos un dato de mercado nuevo y citable.*
**TASA BASE: todas las pasadas recientes.** ⇒ **margen 0** ⇒ **NO PUNTUABLE.**

🔴 **Y la lección de `112-M1` aplicada al puntero regional, que esta pasada NO vuelve a sellar como
predicción:** el puntero se publica **por construcción** — marcador de una línea → medir → sustituir sin
cambiar el recuento → volver a medir — y **no se cobra**. La racha honesta de desfase cero es **12**, no 13.

---

## `113-P5` — LOS 324 DENOMINADORES AMBIGUOS (nominación 5). CERO RED

`112-D5`: de 373 denominadores de corpus, sólo **49 (13,1 %)** tienen origen inequívoco con `git log -S`
sobre el numeral desnudo.

**`113-P5a`** *Cota: buscando la cifra **con su unidad** (`«242 fichas»`, no `242`) en vez del numeral
desnudo, **≥ 60 de los 324** ambiguos pasan a inequívocos (≤ 3 commits).* **TASA BASE: 0 de 324 con el
criterio de hoy** (los 49 inequívocos salen del numeral desnudo y ya están contados aparte).
**MARGEN: +60.** ✅ **PUNTUABLE.** **FALSADOR: ≤ 59.**

### 🔴 CONTROL NEGATIVO DEL OPERADOR de `113-P5` (obligación 140)

`112-D5` es exactamente el caso en que un operador no podía fallar. **CONTROL NEGATIVO:** se construye una
cadena con unidad que **NO existe en el repositorio** (`«999999 fichas»`) y el operador **DEBE devolver 0
commits**. Si devolviera algo, vuelve a ser `git log -S` diciendo que sí a todo y `113-P5a` se declara **NO
MEDIBLE.** **CONTROL POSITIVO:** una cadena con unidad que sí existe **DEBE** devolver ≥ 1.

---

## Lo que esta pasada NO promete

- **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA PRIMERA pasada sin concesión.** Decenas de miles
  de filas publicadas bajo ninguna. **Bloqueo nombrado, decisión del dueño. No se promete arreglarlo.**
- **`*.europa.eu` (décima pasada), `camara.leg.br`, `senado.leg.br` y `www.phocuswright.com`**: si siguen
  inalcanzables se **declara** (obligación 82) y no se omite.
- **La nominación 5 de la 101** (ceguera de la API sobre los 236 de `99-M3`): **decimosexta pasada sin
  medir. Declarado, no prometido.**
- **La nominación 4 de la 112** (alcance por USO del vocabulario, `Patrón 181`): **no entra en este sobre.**
  Declarado, no prometido.
- 🔴 **Un defecto heredado que esta pasada SÍ arregla sin sellarlo como predicción:** `pasada112_puerta.py`
  escribe su resultado en **`compose/pasada111_puerta.json`** — pisa el artefacto de la pasada anterior. La
  puerta de la 113 escribirá en `pasada113_puerta.json`. **No se cobra: es un arreglo, no un hallazgo.**
