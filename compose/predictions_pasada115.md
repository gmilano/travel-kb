# Sobre de predicciones — pasada 115 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a `search/repositories`, ANTES
del primer `git ls-remote` y ANTES del primer byte de `raw.githubusercontent.com`.**

🔴 **SE HEREDA LA RUPTURA QUE LA 114 DECLARÓ, Y SE DECLARA IGUAL EN VEZ DE CALLARLA:** en esta pasada el
`add_repo(access:push)` se ejecutó **ANTES** de este sello, como en la 114 y a diferencia de la 93–113.
**Lo que sí se mantiene: el `add_repo` no lee ni un byte de dominio** — adjunta el repositorio al alcance
de la sesión y acuña credencial de empuje; **no es sonda.** Cero búsquedas, cero `search/repositories`,
cero `ls-remote`, cero `raw` antes de esta línea. El clon de `gmilano/travel-kb` precede necesariamente a
todo, porque sin él no se conocen ni las convenciones ni el fichero donde se escribe el sello.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `head`, `tail`, `sed -n`, `grep`, `wc`) el
marcador de la 114 con sus diez nominaciones, el sobre de la 114, `pasada114_ruido_resultado.json`,
`pasada114_insercion_market_eof.json`, `pasada114_medida_local.json`, `pasada114_p1_resultado.json`, las
cabeceras y colas de los ocho ficheros de contenido, la serie de patrones (`grep '^## Patrón'`) y las
claves de nivel superior de los cuatro crudos de agujas (111, 112, 113, 114). Se corrió **un** recuento
propio con `python3 -I`: `compose/pasada115_medida_local.py`. **Leer un artefacto no es ejecutar una
sonda.** No se ejecutó ningún instrumento heredado (`108-D2`). **Cero red antes de este sello.**

---

## 🥇🥇🥇 LA OBLIGACIÓN QUE ESTA PASADA ESTRENA, Y SALE DEL ÚNICO ACIERTO FLOJO DE LA 114

⇒ **OBLIGACIÓN 142, estrenada aquí (de `114-P1d`): UNA COTA DE VOLUMEN SE SELLA POR ENCIMA DE LA TASA
BASE YA MEDIDA, O SE DECLARA NO PUNTUABLE. Sellar «≥ N» cuando las dos pasadas anteriores midieron 44 y
26 no es una predicción: es un ACIERTO COMPRADO. El margen de una cota de volumen es
`cota − max(volúmenes ya medidos)`, y si es negativo la cota no se cobra.**

Razón, y es un defecto medido y no una intuición: `114-P1d` selló *«≥ 8 filas nuevas»* y midió **37**. Se
puntuó ACIERTO y el propio marcador lo declaró **FLOJO**: la 113 había publicado **44** filas y la 112,
**26**. **La cota estaba 36 filas por debajo de la tasa base de la pasada inmediatamente anterior.** La
obligación 139 ya exigía declarar el margen; la 142 dice **de qué** se mide el margen cuando la cota es un
volumen, porque la 139 se cumplió al pie de la letra y aun así la cota no predecía nada.

🔑 **El corolario, que es el que vale: la obligación 136 («toda cota con su tasa base») se venía
cumpliendo para las cotas de EXACTITUD y saltándose para las de VOLUMEN, porque un volumen parece no
tener clase mayoritaria contra la que competir. La tiene: es «lo mismo que la vez pasada».**

⇒ se propondrá como `Patrón 197`.

---

## Denominadores conocidos AL SELLAR (obligación 133), todos RE-DERIVADOS aquí (obligación 116)

| Denominador | Valor al sellar | Fuente (artefacto o corpus, leído) | ¿respaldo? |
|---|---|---|---|
| Slugs distintos en los 8 ficheros de contenido | **1942** (la 114 selló 1910 ⇒ **+32**) | `pasada115_medida_local.py`, regex `github\.com/<owner>/<repo>` | CORPUS |
| Los mismos en minúsculas | **1937** ⇒ **5 difieren sólo en la caja** (`114-D4`, reproducido exacto) | ídem | CORPUS |
| Filas de tabla que citan un slug | **4082** (la 114 selló 4027 ⇒ **+55**) | ídem | CORPUS |
| Agujas sondeadas por la 111 / 112 / 113 / 114 | **14 / 11 / 12 / 10 = 47** | los cuatro `*_crudo.json`, claves de `por_termino` | ARTEFACTO |
| **TASA BASE de «una aguja capta», RE-DERIVADA** | 🔴 **7 de 33 = 21,2 %** — la 114 selló **5 de 23 = 21,7 %** y **sus propios 2 de 10 la movieron** | `pasada114_p1_resultado.json: captan` (2) + marcadores 112 (3 de 11) y 113 (2 de 12) | ARTEFACTO |
| Clase mayoritaria sobre 10 agujas nuevas | **«ninguna capta» ⇒ esperado 7,88 de 10** | derivado de la fila anterior | ARTEFACTO |
| Aciertos de `total_count ≤ 100` fuera de muestra | **5 de 10**, contra **8** de la mayoritaria ⇒ **CERRADO** | marcador 114, `114-P1c` | ARTEFACTO |
| Aciertos de `largo ≥ 5` fuera de muestra | **5 de 10** — **EMPATE con `total_count`, y discrepan en 4** | `pasada114_p1_resultado.json` | ARTEFACTO |
| Recall agregado del canal sobre 25 agujas | **42 de 91 = 46,2 %**, con **9 de 25 agujas de estrato VACÍO** | marcador 114, `114-P2a` | ARTEFACTO |
| Estrato `wallet` | **0 de 17** — el peor recall medido y el estrato grande sin recuperar | marcador 114, `Patrón 192` | ARTEFACTO |
| Slugs `GPL-*` re-barridos con 5 nombres nuevos | **0 de 85 resultaron `LGPL-*`** ⇒ **«ampliar la lista paga» tiene tasa base 0 %** | marcador 114, `Patrón 196` | ARTEFACTO |
| Repositorios con concesión leída por la 114 | **37 de 62**; la 113, **44**; la 112, **26** | marcadores 112/113/114 | ARTEFACTO |
| **Máximo volumen de filas ya medido** (denominador de la **obligación 142**) | **44** (pasada 113) | marcadores 112/113/114 | ARTEFACTO |
| Serie de ruido de la 114 | **54** (y máximo LOCAL leído HOY, operador ESTRICTO = **54**) ⇒ **la 115 publica #55** | `pasada114_ruido_resultado.json` + medida local | ARTEFACTO |
| Último `## Patrón N` publicado | **196** (181 cabeceras numeradas) ⇒ la 115 abre en **197** | `grep '^## Patrón' compose/patterns.md` | CORPUS |
| Puntero regional de las 5 fronteras | **562 · 4390 · 9136 · 13382 · 18076** | `pasada114_insercion_market_eof.json: puntero_115` | **CORPUS, CADUCABLE** |

Reglas de sellado vigentes: **(53, reconfirmada 79–114) SE SELLAN FORMAS, NO CIFRAS**; **(133)** cota como
**FRACCIÓN** si el denominador se conoce al sellar, **clase de DOS LADOS** si no — **y la regla y la cota
deben ser COMPATIBLES (`113-D2`)**. **(114)** prohibido predecir sondas heredadas: se EJECUTAN.
**(`3049-R8`)** séllense predicciones PARTIBLES. **(`retail` `65-R8`)** un falsador debe ser la NEGACIÓN
LÓGICA de su predicción. **(110)** toda comparación de filtros exige las DOS direcciones. **(82)** lo que no
se alcanza no existe o es privado, y se dice. **(124)** el id de ruido sale del ARTEFACTO anterior y del
máximo local **MEDIDO ANTES DE ESCRIBIR** (`112-D6`), nunca del campo de `rotation.json` (**`travel: 23`,
TREINTA Y UN ids por debajo de 54**). **(116)** el denominador se RE-DERIVA, con su FILTRO y no con su
NOMBRE. **(132/134/135)** clase negativa independiente, DIFÍCIL y con etiquetas ajenas. **(136)** toda cota
con su TASA BASE. **(137)** y con la de LA OTRA DIRECCIÓN, denominador ≥ 10. **(138)** y la validación en
una clase que NO sea la de afinado. **(139)** y con el MARGEN declarado; margen ≤ 0 ⇒ NO PUNTUABLE.
**(140)** y con un CONTROL NEGATIVO DEL OPERADOR ejecutado antes de leer el dato. **(141)** y con los
RECUENTOS INTERMEDIOS aseverados e impresos cuando la comprobación se apoye en una coincidencia.
**(142, NUEVA)** y si la cota es un VOLUMEN, por encima del máximo volumen YA MEDIDO (**44**) o NO PUNTUABLE.
🔴 **(`108-D2`)** los instrumentos de pasadas anteriores son artefactos SELLADOS: se leen, no se reescriben
ni un byte.

---

## `115-P1` — ¿QUÉ HACE QUE EL VERTICAL HAYA GANADO UN TOKEN? (nominación 1, 🥇🥇🥇)

La 114 **cerró** `total_count` (5 de 10 contra 8 de la mayoritaria) y **empató** con `largo` (5-5). La
nominación 1 propuso la regla que queda: **«el token es un acrónimo cuyo expansor es una ORGANIZACIÓN del
vertical CON CUENTA PROPIA en GitHub»** — `HAFAS` (232 fichas) y `VDV` (1012) captan, `IFOPT` (25) no, y
ninguna de las dos cosas la explica la rareza ni el largo.

🔴 **LA REGLA SE PARTE EN DOS MITADES Y SÓLO UNA ES A PRIORI, Y SE DECLARA AQUÍ EN VEZ DE QUE LO
DESCUBRA EL MARCADOR:** la mitad *«es un acrónimo cuyo expansor es una organización del vertical»* se
sella **sin red**, de conocimiento; la mitad *«esa organización tiene cuenta propia en GitHub»* **exige
una consulta**. Se sella el valor A PRIORI de las dos columnas y **se verifica la segunda en código con
`org:<cuenta>` ANTES de leer ninguna precisión de dominio**. Si la verificación contradice mi valor a
priori, **eso es un defecto mío y se publica como tal**, no se re-escribe la columna.

**Las diez agujas NUEVAS, selladas aquí con `largo` y las dos mitades de la regla:**

| Aguja | Qué es | `largo` | Expansor (organización) | ¿cuenta propia, A PRIORI? | **REGLA ⇒ ¿capta?** |
|---|---|---|---|---|---|
| `GTFS` | General Transit Feed Specification | 4 | MobilityData | **SÍ** (`MobilityData`) | **SÍ** |
| `AIXM` | Aeronautical Information Exchange Model | 4 | EUROCONTROL + FAA | **SÍ** (`aixm`) | **SÍ** |
| `FIXM` | Flight Information Exchange Model | 4 | OACI / EUROCONTROL / FAA | **SÍ** (`FIXM`) | **SÍ** |
| `OCPI` | Open Charge Point Interface (itinerancia de recarga) | 4 | EVRoaming Foundation | **SÍ** (`ocpi`) | **SÍ** |
| `ITxPT` | Information Technology for Public Transport | 5 | ITxPT (asociación, Bruselas) | **SÍ** (`ITxPT`) | **SÍ** |
| `SIRI` | Service Interface for Real Time Information | 4 | CEN TC278 | **no** | **no** |
| `ACRIS` | Airport Council Int'l Recommended Info Services | 5 | ACI World | **no** | **no** |
| `ARINC` | Aeronautical Radio Inc. (normas 424, 429, 620…) | 5 | Collins Aerospace | **no** | **no** |
| `OAG` | Official Aviation Guide (horarios y conectividad) | 3 | OAG Aviation Worldwide | **no** | **no** |
| `TAP TSI` | Telematics Applications for Passengers (ferrocarril UE) | 7 | ERA (Agencia Ferroviaria UE) | **no** | **no** |

🔴 **La disjunción con las 47 agujas ya sondeadas (111+112+113+114) se comprueba EN CÓDIGO y se imprime el
cardinal de la intersección ANTES de medir** (obligación 138 + mitad barata de la 140). **`GTFS` no es
`GBFS`** — la 113 sondeó `GBFS` (bicicleta compartida); `GTFS` es el horario. **`OCPI` no es `OJP`.** Si la
comprobación hallara cualquier solape, esa aguja sale del denominador **antes** de medir.

🔑 **La regla está sellada 5 SÍ / 5 NO a propósito: una regla que dijera «no» a las diez sería la clase
mayoritaria disfrazada y la obligación 139 la mataría de entrada.**

**`115-P1a` — LA ÚNICA COTA DE EXACTITUD QUE ESTA PASADA COBRA DE `115-P1`.** *Cota: la regla acierta
**ESTRICTAMENTE MÁS** que la clase mayoritaria «ninguna capta», medidas las dos sobre el MISMO conjunto de
10.* **TASA BASE (136): 21,2 % re-derivada ⇒ la mayoritaria espera 7,88 de 10.** **TASA BASE DE LA OTRA
DIRECCIÓN (137): la mayoritaria acierta `10 − (las que capten)` por construcción, denominador 33 ≥ 10.**
**MARGEN (139): ≥ +1 acierto sobre una mayoritaria que viene de ganar 8-5.** ✅ **PUNTUABLE.**
**FALSADOR (negación lógica): la clase mayoritaria acierta igual o más que la regla.**

**`115-P1b` — contra los dos criterios que la 114 dejó empatados.** *Cota: la regla acierta **estrictamente
más** que `largo ≥ 5` **y** estrictamente más que `total_count ≤ 100` sobre las mismas 10.*
**TASA BASE: los dos sacaron 5 de 10 en la 114.** **MARGEN: ≥ +1 sobre cada uno.** ✅ **PUNTUABLE.**
**FALSADOR: cualquiera de los dos acierta igual o más que la regla.**
🔴 **Obligación 141: si dos clasificadores empatan en el total se imprime EN QUÉ AGUJAS DISCREPAN** — es
literalmente lo que `114-P1b` necesitó para no leerse como acuerdo.

**`115-P1c` — qué trae en filas. COTA DE VOLUMEN, SELLADA BAJO LA OBLIGACIÓN 142 QUE ESTRENA ESTA PASADA.**
*Cota: la sonda aporta **≥ 45 filas NUEVAS** publicables con la concesión **LEÍDA DEL FICHERO**, slugs que
no están hoy entre los **1942** del corpus.*
🔴 **TASA BASE (142): el máximo volumen ya medido es 44 (pasada 113); la 114 midió 37 y la 112, 26.**
**MARGEN: +1 sobre el MÁXIMO ya medido, no sobre el mínimo.** ✅ **PUNTUABLE.**
**FALSADOR: ≤ 44 filas nuevas.** 🔑 **Así es como `114-P1d` tendría que haberse sellado.**

### 🔴 CONTROL NEGATIVO DEL OPERADOR de `115-P1` (obligación 140), ejecutado e impreso ANTES de leer nada

El operador es *«clasificar una aguja como captadora si la regla dice SÍ, y contar aciertos contra la
precisión de dominio sobre 30 fichas»*. Se le pasan, **antes** de descargar las 300 fichas nuevas, **las
fichas YA ETIQUETADAS de la 113 y la 114** (`pasada113_agujas12_crudo.json`,
`pasada114_agujas10_crudo.json`, etiquetas que **no escribió** este instrumento — obligación 135):
- **CONTROL NEGATIVO (la regla DEBE poder devolver el valor que la falsa):** debe exhibirse **al menos una
  aguja ya etiquetada que la regla clasifique MAL**. **El candidato está nombrado de antemano: `HTNG`
  tiene cuenta propia (`htng-express`, `Lightweight-Messaging`, `OpenAPI`, leídos por la 114) y NO capta
  (4 positivos de 30).** Si la regla acertara en las 22, el operador no puede errar y `115-P1a/b` se
  declaran **NO MEDIBLES**.
- **CONTROL POSITIVO (`89-D2` de `retail`):** el operador debe reproducir las etiquetas de la 114 —
  **`HAFAS` y `VDV` captan, las otras ocho no** — leyendo el crudo. Si no las reproduce, el operador no es
  el de la 114 y la comparación fuera de muestra no significa nada.
- 🔴 **OBLIGACIÓN 141:** se imprimen los **recuentos intermedios** por aguja — `total_count`, positivos de
  dominio sobre 30, y el veredicto de **cada uno de los cuatro** clasificadores (regla, `largo ≥ 5`,
  `total_count ≤ 100`, mayoritaria) — **y no sólo los cuatro totales.**

---

## `115-P2` — EL PUENTE NORMA NACIONAL → NORMA GLOBAL, CONVERTIDO EN CENSO (nominación 5, 🥇)

La 114 halló que **VDV 454 y VDV 736 emiten GTFS-RT** y que `TransXChange` convierte a GTFS: **la norma
nacional es formato de ENTRADA y la global es la de trabajo.** La nominación 5 lo llamó *«la pregunta que
un encargo europeo hace primero»*. Esta pasada la responde como censo.

**El padrón de normas nacionales se cierra AQUÍ, antes de medir** — son las que esta KB ya publica:
**NeTEx · TransXChange · VDV (451/452/454) · TRIAS/OJP · SIRI · DATEX II · SSIM · EDIFACT/PADIS**. Ocho.

**`115-P2a`** *Clase de DOS LADOS (133: el denominador de conversores existentes no se conoce al sellar):
**al menos 5 de las 8** normas nacionales del padrón tienen un conversor abierto hacia la norma global de
su plano (GTFS / GTFS-RT para transporte, NDC/ONE Record para aire) **con la concesión LEÍDA DEL FICHERO**,
no del campo `license` de la API.*
**TASA BASE: la 114 nombró 2 (TransXChange→GTFS, VDV→GTFS-RT) sin buscarlas, tropezándose.**
**MARGEN: +3 sobre lo ya tropezado.** ✅ **PUNTUABLE.** **FALSADOR: ≤ 4 de 8.**

**`115-P2b` — el hueco, que es lo accionable.** *Cota: **al menos una** de las 8 NO tiene conversor abierto
con concesión leída, y se nombra.* **FALSADOR (negación lógica): las 8 tienen conversor** — lo cual sería
la mejor noticia que esta KB podría dar a un encargo europeo y se escribiría como tal.
🔑 **Las dos mitades se puntúan por separado (`3049-R8`): «hay puente» y «falta un puente» son hallazgos
distintos y el segundo es el que entra en una propuesta.**

### 🔴 CONTROL NEGATIVO DEL OPERADOR de `115-P2` (obligación 140)

El operador es *«¿existe un repositorio que convierta de la norma X a la norma global, con concesión leída
del fichero?»*. **CONTROL NEGATIVO:** una norma **fabricada** (`XXTEX`, que no existe) **DEBE** devolver
cero conversores. Si devolviera alguno, el operador está contando cualquier repositorio como conversor.
**CONTROL POSITIVO:** `TransXChange`, cuyo conversor la 114 ya nombró, **DEBE** devolver ≥ 1.
- 🔴 **OBLIGACIÓN 141:** por norma se imprime el **cardinal de candidatos examinados** y el **cardinal de
  los que superaron la lectura de concesión**. Un «0 conversores» con 0 candidatos examinados **no es un
  cero**, es la firma de `114-P2`: nueve estratos vacíos contados como ceros.

---

## `115-P3` — LA CLASE `CONCESIÓN POR REFERENCIA` (nominación 3, 🥇🥇). `Patrón 195`

La 114 halló que `derf/Travel-Status-DE-HAFAS` concede *«the same terms as **Perl itself**»* y que
`Artens/datex2xml` publica **metadatos Adobe XMP** como `LICENSE`. **Las dos dan `DESCONOCIDA` y para un
estudio son OPUESTAS**: la primera es un dual permisivo usable, la segunda un bloqueo.

**`115-P3a`** *Cota como FRACCIÓN (133; el denominador —slugs cuyo fichero de concesión no resuelve a una
familia— se mide en esta misma pasada y se imprime): sobre una muestra de **≥ 30** slugs del corpus cuyo
fichero de concesión existe pero **no resuelve a familia**, **≥ 10 %** conceden POR REFERENCIA a otro
proyecto (`«same terms as X»`, `«see the LICENSE of X»`, `«under the X license»` sin texto).*
**TASA BASE: 1 de 44 hallada por la 114 al tropezarse (2,3 %)** — **MARGEN: +7,7 puntos.** ✅ **PUNTUABLE.**
**TASA BASE DE LA OTRA DIRECCIÓN (137): de los 44 que la 114 leyó enteros, 22 no conceden NADA (50,0 %),
denominador 44 ≥ 10** — es decir, la clase rival dentro del mismo cubo es grande y conocida.
**FALSADOR: < 10 % de la muestra.**

**`115-P3b` — los nombres que ocultan un núcleo no comercial (nominación 4), CON SU TASA BASE AL LADO COMO
LA NOMINACIÓN EXIGIÓ.** *Clase de DOS LADOS: entre los slugs de la muestra que tengan **MÁS DE UN** fichero
de concesión, **al menos uno** tiene el núcleo bajo licencia no comercial (`LICENSE-PROSPERITY*`,
`LICENSE-NC*`, `LICENSE-COMMERCIAL*`, `*-NONCOMMERCIAL*`).*
🔴 **TASA BASE DECLARADA, Y ES LA QUE LA PROPIA NOMINACIÓN 4 ORDENÓ PONER: `Patrón 196` midió que ampliar
la lista de NOMBRES rinde 0 de 85. Lo que la 114 halló no lo halló la lista: lo halló la DETECCIÓN DE
DISYUNCIÓN.** Por eso esta mitad se sella sobre *«tiene más de un fichero»* y **no** sobre *«añadí nombres
nuevos»*: son operadores distintos y el segundo ya está medido en cero.
**FALSADOR: ninguno de los multi-fichero esconde un núcleo no comercial.**

### 🔴 CONTROL NEGATIVO DEL OPERADOR de `115-P3` (obligación 140)

El operador es *«¿este fichero CONCEDE o REMITE?»*. **CONTROL NEGATIVO:** un `LICENSE` con el texto MIT
completo **DEBE** clasificarse como **CONCEDE**, nunca como REMITE — si un MIT entero se leyera como
referencia, el operador fabricaría la clase que busca. **CONTROL POSITIVO:** el `COPYING` de 155 B de
`derf/Travel-Status-DE-HAFAS`, la referencia ya conocida, **DEBE** clasificarse **REMITE**.
- 🔴 **OBLIGACIÓN 141:** cuando el lector y el campo `license` de la API coincidan en `DESCONOCIDA` se
  imprime **sobre qué coinciden** — nombre del fichero, bytes y el motivo de cada uno — porque `113-D4`
  mostró que la API puede acertar por una razón distinta de la del lector, y aquí las dos razones
  («no concede» y «concede en otro sitio») son **opuestas**.

---

## `115-P4` — EL CANAL OBLIGADO (las ocho búsquedas). DECLARADO NO PUNTUABLE (139)

**`115-P4a`** *Las cuatro búsquedas REGIONALES no aportan ningún repositorio nuevo verificado.*
**TASA BASE: decimocuarta pasada consecutiva de saturación regional en `travel`, más 7 de `retail`.**
⇒ **margen 0** ⇒ **NO PUNTUABLE.** Se ejecuta y se publica. **Sólo una refutación sería noticia.**

**`115-P4b`** *Las cuatro búsquedas GLOBALES aportan al menos un dato de mercado nuevo y citable.*
**TASA BASE: todas las pasadas recientes.** ⇒ **margen 0** ⇒ **NO PUNTUABLE.**

🔴 **El puntero regional NO se sella como predicción** (lección de `112-M1`): se publica **por
construcción** — marcador de una línea → append → medir sobre el fichero RELEÍDO (`103-D10`) → sustituir
sin cambiar el recuento → volver a medir, y el instrumento **aborta** si los dos números no coinciden.
**La racha honesta de desfase cero es 14, y sólo llegará a 15 cuando este instrumento la imprima.**

---

## `115-P5` — RE-DERIVAR LOS DENOMINADORES DE LAS NOMINACIONES CONTRA SUS HERMANAS. CERO RED

`Patrón 184` y `114-P5a`, que acertó: la nominación 4 de la 114 llegó con el denominador ya alterado por
`Patrón 196` **de su propia pasada**.

**`115-P5a`** *Clase de DOS LADOS: entre las nominaciones que esta pasada escriba para la **116**, **al
menos una** tiene su denominador alterado por otro hallazgo de ESTA MISMA pasada, y se declara en el acto.*
**TASA BASE: 1 de 10 nominaciones de la 114 (10,0 %); 1 de 11 en la 112 (9,1 %).** **FALSADOR: ninguna lo
tiene** — lo cual es información, no vacío, y se escribirá como tal.

---

## Lo que esta pasada NO promete

- **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA TERCERA pasada sin concesión.** Decenas de
  miles de filas publicadas bajo ninguna. **Bloqueo nombrado, decisión del dueño. No se promete arreglarlo.**
- **`*.europa.eu` (duodécima pasada), `camara.leg.br`, `senado.leg.br` y `www.phocuswright.com`** —fuente
  de cinco de las diez cifras de adopción de `intel/market.md`—: si siguen inalcanzables se **declara**
  (obligación 82) y no se omite.
- **La nominación 2 de la 114** (recuperar el estrato `wallet`, 0 de 17, con el token del OBJETO):
  **no entra en este sobre.** Es la mejor nominación que queda sin medir y se re-nomina, no se promete.
- **La nominación 5 de la 101** (ceguera de la API sobre los 236 de `99-M3`): **decimoctava pasada sin
  medir.** Declarado, no prometido.
- **La nominación 6 de la 114** (`traines-source/db-hafas-gtfs-stops-mapping` sin concesión): **no se
  promete**; falta que el autor conceda y eso no lo arregla una pasada.
- **El re-barrido completo de los 1942 slugs** con el lector de `115-P3`: **no se promete.** La muestra es
  de ≥ 30 y se dice que es una muestra.
