# Sobre de predicciones — pasada 117 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a `search/repositories`,
ANTES del primer `git ls-remote` y ANTES del primer byte de `raw.githubusercontent.com`.**

🔴 **ORDEN REAL DE ESTA PASADA, DECLARADO Y NO MAQUILLADO:** el `add_repo(access:push)` se ejecutó
**primero** y el `git clone` de `gmilano/travel-kb` **después** — **invertido respecto de las pasadas
114, 115 y 116**, que declararon el orden contrario. Se declara el cambio en vez de heredar la frase.
Lo que se mantiene: **ni el clon ni el `add_repo` leen un byte de dominio** — uno acuña credencial de
empuje, el otro copia el repositorio de la propia KB. **Ninguno es sonda.** Cero búsquedas, cero
`search/repositories`, cero `ls-remote`, cero `raw` antes de esta línea.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `head`, `tail`, `sed -n`, `find`,
`wc`) el marcador de la 116, el sobre de la 116, `pasada116_medida_local.json`,
`pasada116_insercion_regional.{py,json}`, `pasada116_insercion_market_eof.json`,
`pasada116_insercion_trending.py`, `pasada116_insercion_eof.py`, `pasada116_insercion_patrones.py`,
`pasada116_insercion_trends.py`, `pasada116_p2b_corregido.py`, `lector_concesion_mod.py`,
`pasada115_puerta.py`, las cabeceras y colas de los ocho ficheros de contenido y el `rotation.json`
de la flota. Se corrió **un** recuento propio con `python3 -I`:
`compose/pasada117_medida_local.py`. **Leer un artefacto no es ejecutar una sonda.** No se ejecutó
ningún instrumento heredado (`108-D2`). **Cero red antes de este sello.**

---

## 🥇🥇🥇 LA NOMINACIÓN 2 DE LA 116 SE CUMPLE AQUÍ Y NO MÁS ABAJO: LA REGLA DE SELECCIÓN, DECLARADA ANTES DE ELEGIR

`Patrón 207` (116): **la tasa base de captura es propiedad de la CESTA, no del canal**, y tres
pasadas concluyeron «el descubrimiento por token no tiene predictor» midiendo su propia cesta.
La nominación 2 pedía **declarar la regla de selección en el sobre, antes de elegir las agujas**.

✅ **Se cumple, y de la forma más fuerte posible: esta pasada NO ELIGE la muestra de `117-P1`.** El
conjunto es **el cierre de una propiedad ya escrita en los ficheros**, enumerado por un instrumento
nombrado antes de mirarlo:

> **REGLA DE SELECCIÓN DE `117-P1`, SELLADA:** *todo slug citado en una **fila de tabla** de los ocho
> ficheros de contenido cuya **misma fila** declara ausencia de concesión* — es decir, la fila casa
> `[Ss]in (?:ninguna )?concesi[oó]n en (?:las )?52 rutas`, `no resuelve a familia` o `SIN concesión`.
> **No hay muestreo, no hay abanico, no hay criterio de interés: es el conjunto ENTERO.**

**Medido al sellar, con `pasada117_medida_local.py`: 132 filas de tabla ⇒ 65 slugs distintos.**
📌 **Un conjunto que es un cierre no tiene tasa base de cesta, porque no hay cesta: hay censo.**
🔑 **Y por eso `117-P1` es la primera cota de esta KB que `Patrón 207` no puede invalidar a posteriori.**

---

## Denominadores conocidos AL SELLAR (obligación 133), todos RE-DERIVADOS aquí (obligación 116)

| Denominador | Valor al sellar | Fuente (artefacto o corpus, leído) | ¿respaldo? |
|---|---|---|---|
| Slugs distintos en los 8 ficheros de contenido | **1974** (la 116 selló 1954 ⇒ **+20**) | `pasada117_medida_local.py`, regex `github\.com/<owner>/<repo>` | CORPUS |
| Los mismos en minúsculas | **1969** ⇒ **5 difieren sólo en la caja** (`114-D4`, reproducido exacto por **cuarta** vez) | ídem | CORPUS |
| Filas de tabla que citan un slug | **4159** (la 116 selló 4122 ⇒ **+37**) | ídem | CORPUS |
| 🥇 **Filas que declaran AUSENCIA de concesión y citan slug** | **132 filas ⇒ 65 slugs distintos** | ídem — **es el conjunto de `117-P1`** | CORPUS |
| Serie de patrones | máximo **208**, **193 distintos** ⇒ el siguiente es **`Patrón 209`** | ídem, `Patr.{0,4}n\s+(\d+)` con control **+** y **−** (`116-D4`) | CORPUS |
| Serie de obligaciones | máximo **143** ⇒ la siguiente sería la **144** | ídem | CORPUS |
| **Menciones de `PolyForm`** en los ocho ficheros | **116** | ídem — **es el denominador de `117-P2`** | CORPUS |
| Menciones de las demás familias no comerciales | `Elastic License` **20** · `Prosperity` **9** · `Commons Clause` **8** · `BUSL` **5** · `SSPL` **5** · `Business Source` **4** · `Fair Source` **0** · `Functional Source` **0** | ídem | CORPUS |
| Recuperación del canal 5 (`DESCRIPTION`) sobre filas con fichero y sin familia | **3 de 18 = 16,7 %** | marcador 116 (`116-D3`) | ARTEFACTO |
| Salto de la cota `116-P2` al arreglar el lector | **35,3 % → 52,9 % = 17,6 puntos** | marcador 116 | ARTEFACTO |
| Sin concesión en 52 rutas, medido sobre 150 | **28,7 %** (y `115-D3`: contar por RUTA infla 51×) | marcador 115 | ARTEFACTO |
| Consultas **regionales** que devuelven repo nuevo verificado | **0**, **dieciséis pasadas consecutivas** | marcador 116, `verticals/solutions.md` | ARTEFACTO |
| Consultas **globales** que devuelven repo nuevo verificado | **≥ 1** (la 116 midió 3 + 1 con ausencia publicada) | marcador 116 (`116-P3a`) | ARTEFACTO |
| Parsers abiertos de SSIM que implementan **cap. 4/5 (`SSM`/`ASM`)** | **0 de 5** | marcador 116 (`116-P4`, `Patrón 208`) | ARTEFACTO |
| Conversores `EDIFACT → NDC` hallados por la 115 | **0 en 26 candidatos** — y `Patrón 203` demostró que era **consulta vacía, no hueco** | marcadores 115/116 | ARTEFACTO |
| Puntero regional de `intel/market.md` publicado por la 116 | **562 · 4447 · 9268 · 13590 · 18368** | `pasada116_insercion_market_eof.json` | ARTEFACTO |
| Racha honesta de desfase cero del puntero | **16** | marcador 116 | ARTEFACTO |

### La serie de ruido, bajo la obligación 143 que la 116 estrenó

**Operador anclado en la ETIQUETA SEMÁNTICA, no en la marca tipográfica**
(`Serie de ruido\s+#(\d+)`), **con los dos controles corridos ANTES de usar el valor**
(obligación 140): el positivo devuelve `56` sobre *«**Serie de ruido #56**. Diez agujas»*; el
negativo devuelve **vacío** sobre *«issue #1758 y NAIC #632 y #238 abandonada»*.

- **42 lecturas etiquetadas, máximo `#56`**, serie `#10 → #56` con cinco huecos antiguos
  (`#25–#28`, `#31`) y **monótona desde `#32`**.
- 🔴 **El cardinal de lo que la MARCA admite de más, declarado como obliga la 143: 195 lecturas**
  (237 de marca contra 42 de etiqueta), **máximo de marca `#1902`** — que es el id que la 116 dijo
  que se habría publicado de aplicar la regla de flota sobre un operador de marca. **La 116 lo
  predijo y esta pasada lo reproduce exacto.**
- ⇒ **EL ID DE ESTA PASADA ES `#57`**, derivado de `max(campo_flota 23, máximo etiquetado 56) + 1`.
  **Verificado: `Serie de ruido #57` aparece 0 veces en los ocho ficheros.**
- 🔴 **El campo de flota dice `travel: 23` y miente por VIGESIMONOVENA pasada, siempre POR DEBAJO
  (34 ids).**

---

## LAS COTAS SELLADAS

### `117-P1` — nominación 1 (+4) de la 116: ¿cuánto del «sin concesión» de esta KB era mi lector?

**Conjunto:** los **65 slugs** del censo declarado arriba. **No se elige: se cierra.**
**Lector:** el corregido (`116-D2`, forma CORTA de Apache-2.0) **más los canales de empaquetado de
la nominación 4**, lista **CERRADA y declarada aquí**: `DESCRIPTION` (R, canal 5 de la 116),
`pyproject.toml`, `package.json`, `pom.xml`, `Cargo.toml`.

- **Cota sellada: `≥ 20 %` de los slugs sondeados recupera una concesión declarada.**
  🔴 **Margen, por obligación 142:** la cota se sella **POR ENCIMA de las dos medidas previas** —los
  **17,6 puntos** de salto de `116-P2` y el **16,7 %** (3 de 18) del canal 5— **tal como la
  nominación 1 exigía**. La clase mayoritaria sellada es **«no recupera»**.
- **`117-P1a` (obligación 140 — CONTROL DEL OPERADOR, se corre ANTES de leer el dato, en los DOS
  sentidos):** un slug **conocido por declarar en manifiesto** debe devolver la concesión, y un slug
  **conocido por no conceder en ningún canal** debe devolver vacío. **Si el operador no puede
  devolver «recupera», la cota es NO PUNTUABLE y así se declarará.**
- **`117-P1b` (`Patrón 193`, declarado por anticipado):** se publicará **ruta, bytes y la cadena
  declarada** de cada recuperación. 🔴 **Y si las recuperaciones se concentran en un solo dueño o un
  solo lenguaje, se declarará: una «recuperación del corpus» que es en realidad la convención de
  empaquetado de un dueño NO es una recuperación del corpus**, y así se dirá aunque el número salga.
- **`117-P1c` (de `116-D3`, y es la mitad que importa para un entregable):** de lo que **no**
  recupere, se declarará cuántos traen **fichero de PARÁMETROS de plantilla** (`YEAR:` /
  `COPYRIGHT HOLDER:`) — que **no es una concesión y no se clasifica** — separado de los que **no
  traen fichero alguno**. **`null` no es un valor, es una pregunta sin responder** (regla de la 116).
- 🔴 **Si el denominador efectivamente sondeado queda por debajo de 30, la cota se declara NO
  PUNTUABLE** y se publica como censo parcial con el cardinal a la vista.

### `117-P2` — nominación 6 de la 116: ¿116 menciones de `PolyForm` son 116 filas, o son prosa?

**Pregunta falsable, CERO RED:** las **116 menciones** de `PolyForm` en los ocho ficheros,
¿a cuántos **slugs distintos** corresponden?

- **Cota sellada: las 116 menciones resuelven a `≤ 3` slugs distintos.** Es decir: **la mayor parte
  del recuento es repetición en prosa, no corpus.**
- **Tasa base y margen (obligaciones 136/139):** `116-D6` halló **un** repositorio PolyForm y la 114
  halló **uno** Prosperity ⇒ **de frente, la única evidencia es de cardinal 1 ó 2**. **La cota `≤ 3`
  es por tanto la hipótesis CONSERVADORA**; lo que la falsaría —y sería el hallazgo— es que **haya
  un estrato no comercial real de 4 o más repositorios que esta KB nombra sin haber contado.**
  🔑 **Las dos salidas informan: con `≤ 3` queda medido que un recuento de término NO es un recuento
  de corpus (obligación 143 aplicada a un TÉRMINO y no a una marca); con `> 3` aparece un estrato.**
- **`117-P2a`:** de los slugs que salgan, se declarará **cuántos están hoy escritos como permisivos o
  como desconocidos**. 🔴 **Es la dirección del error que cuesta un entregable: «no comercial» es la
  respuesta OPUESTA a «permisiva» y la 116 las encontró en el mismo cubo.**
- **`117-P2b`:** se añadirá `PolyForm` a `FAMILIAS` en el lector y **se verificará en los dos
  sentidos** sobre texto, no de palabra.

### `117-P3` — el canal obligado, DECIMOSÉPTIMA pasada

**Cota sellada: las 4 consultas REGIONALES devuelven `0` repositorios nuevos verificados**
(decimoséptima consecutiva). **Tasa base: 16 de 16 ⇒ margen CERO sobre la mayoritaria ⇒ se declara,
por obligación 139/142, NO PUNTUABLE COMO ACIERTO.** **Se mide igual, porque un hueco declarado es
información y el silencio se parece demasiado a la cobertura.**

- **`117-P3a` — la mitad que SÍ es puntuable:** las consultas **GLOBALES** devuelven **≥ 1**
  repositorio nuevo verificado **del vertical**. **La 116 midió 3 + 1 ⇒ la mayoritaria aquí es
  «sí devuelve», y por eso esta mitad se cobra sólo si se cumple; un 0 la REFUTA.**
- 🔴 **Un repo que llegue por una consulta de viaje pero NO sea de viaje NO cuenta y no se escribirá
  en las tablas: padding con concesión verificada sigue siendo padding** (`retail` 89-P5, aplicado
  por la 116 contra OpenHands / browser-use / CrewAI / Agno, y se vuelve a aplicar aquí).

### `117-P4` — nominación 3 de la 116: el capítulo 4/5 de SSIM (`SSM`/`ASM`) como entregable

**`Patrón 203` aplicado y no citado: mínimo DOS nombres, y el nombre del MENSAJE antes que el de la
familia.** Agujas declaradas aquí, antes de buscar: **`SSM`**, **`ASM`**,
**`Standard Schedules Message`**, **`Ad Hoc Schedules Message`**, **`IATA SSIM chapter 4`**.

- **Cota sellada: con esas agujas se halla `≥ 1` repositorio que lea o escriba registros `SSM` o
  `ASM`, bajo CUALQUIER licencia.** **Tasa base: 0 —la 116 midió 0 de 5 parsers y la 115, 0
  conversores en 26 candidatos— pero NINGUNA de las dos buscó estos nombres**, y `Patrón 203`
  demuestra que un `total_count` 0 sobre una consulta mal nombrada **es una consulta vacía, no un
  hueco.** ⇒ **margen POSITIVO sobre la mayoritaria, la cota es puntuable.**
- **`117-P4a`:** si se halla, **se lee su concesión DEL FICHERO** y se publica ruta y bytes; si no se
  halla, se publican **las cinco agujas con su `total_count`**, de modo que el hueco quede con
  número y no con adjetivo. **En los dos casos queda con ruta y línea.**

### `117-P5` — el puntero regional y la higiene de `intel/market.md`

**Cota sellada: desfase CERO** contra **`git show HEAD:intel/market.md`** —el fichero ANTES de
tocarlo, no mi propio fichero a medio escribir (`115-D7`)—. **Esperado: `562 · 4447 · 9268 · 13590 ·
18368`. Racha honesta en juego: 16 ⇒ 17.**
📌 **Medido ya al sellar y sale exacto; se vuelve a verificar en el instrumento porque medirlo dos
veces es el único modo de que la racha signifique algo.**

- **`117-P5a` (de `115-D8` y `116-D9`):** tras el append, `intel/market.md` tendrá **exactamente UNA**
  `## Opportunities by region`, **cuatro** `###` (North America, EMEA, APAC, LATAM), **cero**
  `### Global` y **cuatro** bloques `#### Añadido pasada 117`, **cada uno bajo su propia región**.
  **Medido al sellar: 1 cabecera, 4 regiones una cada una, 0 `### Global`.** 🔴 **Se LOCALIZARÁ y se
  COMPROBARÁ con la MISMA regex anclada a línea** — `116-D9` localizaba con regex y comprobaba con
  subcadena, y la subcadena casa con 13 menciones en prosa: **habría contado 14 donde hay 1.**

---

## Lo que esta pasada NO promete (declarado, no prometido)

- **Nominación 5 de la 116 (estrato `wallet`, 0 de 17): QUINTA pasada sin medir.** Sigue siendo la
  mejor nominación sin tocar. **Declarada, no prometida.**
- **Nominación 7 (ceguera de la API sobre los 236 de `99-M3`): VIGESIMOPRIMERA pasada sin medir.**
- **No se estrena obligación 144.** La 143 ya cubre el anclaje de todo operador de recuento, y
  `117-P2` es **una aplicación suya a un TÉRMINO**, no una regla nueva. 🔑 **Numerar una obligación
  por ceremonia es inflar la serie que da autoridad a las demás.**
- 🔴 **`*.europa.eu` (DECIMOCUARTA pasada), `camara.leg.br`, `senado.leg.br` y
  `www.phocuswright.com`: bloqueo de ENTORNO, no de código. Decisión del dueño.**
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA QUINTA pasada sin concesión.**

**Este sello NO será anotado.** `git diff` sobre `compose/predictions_pasada117.md` entre su commit
y `HEAD` debe salir **vacío**.
