# Cuaderno de puntuación — pasada 189 (`travel`) — 2027-01-02

> Sobre sellado en **`4372734`**, antes de la primera `WebSearch`. **No anotado**: verificado con
> `git diff 4372734 -- compose/predictions_pasada189.md` = **vacío (0 líneas)**.
> Contenido en **`7207d4e`**. Este cuaderno va en **su propio commit**, después de la medición.

## Resultado: **2 ACIERTO / 4 REFUTADA**

| Cota | Veredicto | Cifra |
|---|---|---|
| `189-P1` — re-barrido de los 320 de la 187 | 🔴 **REFUTADA (2.ª pierna)** | **8 disparos** persistentes, dentro de `[2,8]`, pero **0 sucesores nuevos** |
| `189-P2` — `422` vs `total_count: 0` | 🔴 **REFUTADA (1.ª pierna)** | estado `0` = **4 de 920**, pedía ≥ 5. (b) salió **57,1 puntos sobre n = 3** ⇒ **no medible** |
| `189-P3` — daño real de la caja del censo | 🔴 **REFUTADA** | **97 de 213** difieren (**45,5 %**), pedía ≤ 40 ⇒ **~982 de 2.157** |
| `189-P4` — canal B: la derivada | ✅ **ACIERTO** | **54,4 %** (31 de 57), incremento **−11,5 puntos**; pedía ≤ +3,0 |
| `189-P5` — detector de acotación | 🔴 **REFUTADA (2.ª pierna)** | **5 de 659** ✅ y **0 literales** ✅, pero **0 con celda permisiva publicada** |
| `189-P6` — canal mandado como umbral | ✅ **ACIERTO** | **0 nuevos de 24**, pedía ≤ 1. **35.ª saturación** |

🔑 **2 de 6, y es el mejor reparto que ha dado esta KB en cuatro pasadas, porque las CUATRO refutadas
cierran algo con un número:** `189-P1` cierra la nominación 1 en `0`; `189-P2` demuestra que su propia
primera pierna existía para impedir que la segunda se puntuara; `189-P3` dimensiona un proyecto
**antes** de que alguien lo empiece; `189-P5` prueba que la lectura a mano de esta KB ya había cazado
todo lo que el detector automático encuentra.
🔴 **Y por primera vez en cuatro pasadas el hallazgo más caro SÍ lo cubría una cota**: `189-P2` y su
pierna del denominador. Las tres anteriores lo tuvieron fuera del sobre.
⚠️ **Tercer borde consecutivo:** `189-P1` salió en **8**, el extremo superior exacto de su intervalo,
igual que `187-P6` y `188-P1` en los suyos. **Los intervalos se están poniendo donde ya se conoce la
respuesta.**

## Lo que se midió en cada una

### `189-P1` — REFUTADA, y el `0` es el entregable
`barre189.sh`, **EDICIÓN** de `barre188.sh` (sólo `SKIP=0`, `N=320`, ruta y nombre de salida; `diff`
de 4 líneas + comentario). Reparto de los 320: **`1` = 307, `422` = 11, `0` = 2, vacíos = 0**. Contra
`firma187.tsv`: **475 líneas para 320 slugs, 154 campos vacíos, 49 fragmentos `{`**. 🔑 **El fichero de
la 187 no tenía una medida mala: estaba roto, porque el cuerpo de error de `gh api` es JSON
multilínea.**

**8 disparos, los 8 PERSISTEN tras 3 intentos, 0 % transitorios, 0 `ERR`.** Sucesores por identidad de
HEAD: **4, y son exactamente los 4 de la 187** (`OpenHands/OpenHands`,
`amadeus4dev-examples/amadeus-ruby`, `AdamLaurie/RFIDler`, `oneglanse/oneglanse`) — **control positivo
del instrumento, reproducido uno a uno**. Los 4 disparos que la 187 no podía ver
(`aleccaputo/ski-lift`, `anthonyrodrigues443/checkout-auditor`,
`aadya2007/ai-airport-gate-optimization-simulator`, `aivisual-cyber/sentinel-app`) **NO son
renombrados**: sus homónimos tienen todos HEAD distinto. ⇒ **La 187 no perdió nada. Nominación 1
CERRADA.**

### `189-P2` — REFUTADA por la pierna que se puso para poder perder
Población declarada antes de sellar: sobre los 600 de la 188, **`422` = 14 y `0` = 2**; en disparos,
**8 contra 1**. Pierna **(a)**: sumando 920 slugs, el estado `0` llega a **4** ⇒ **REFUTADA** (pedía
≥ 5). Pierna **(b)**: **8/14 = 57,1 % contra 0/3 = 0,0 %**, diferencia **57,1 puntos** — holgadamente
por encima de los 20 pedidos, **y se declara NO MEDIBLE** como el sobre obligaba.

🔑 **Sin la pierna (a) esta pasada habría publicado «la firma distingue los dos estados en 57 puntos»
con un ACIERTO al lado, sostenido por tres observaciones.** ⇒ `Patrón 482`. **Conclusión operativa: el
estado `0` es 4 de 920 (0,43 %), ratio `422:0` de 6,2:1; la firma puede seguir sumándolos. Nominación
2 CERRADA.**

### `189-P3` — REFUTADA a 2,4× de su techo, y la cota cumplió su función al perderse
`caja189.sh` sobre muestra sistemática (`awk 'NR%10==1'`, **216 slugs**), resolviendo `full_name` por
`search/repositories`. **`IGUAL` 116 · `SOLO-CAJA` 97 · `E422` 3 · `OTRO-NOMBRE` 0.**
**97 de 213 = 45,5 % ⇒ ~982 de 2.157.** La nominación avisaba: *«si difieren más de 40, la
normalización es un PROYECTO y hay que decirlo antes de empezarla»*. **Dicho, con número, sin
empezarlo.**
🔑 **`OTRO-NOMBRE` = 0 lo hace barato:** el canal nunca devolvió otro nombre, **sólo otra caja**.
**Tres confirmaciones llegaron sin buscarlas**, de las filas nuevas: `bigbrainlabs/BoatOS`,
`michaelfranzl/SalorHospitality`, `City-of-Helsinki/vesiliikenne-maas`.

### `189-P4` — ACIERTO, y el canal CAE por primera vez
| Pasada | Consultas | Candidatos | Nuevos REALES | Rendimiento | Δ |
|---|---:|---:|---:|---:|---:|
| 186 | 4 | 21 | 9 | 42,9 % | — |
| 187 | 8 | 41 | 25 | 61,0 % | +18,1 |
| 188 | 12 | 44 | 29 | 65,9 % | +4,9 |
| **189** | **16** | **57** | **31** | **54,4 %** | **−11,5** |

Descuentos (`Receta P187-3`): 35 fuera del censo (61,4 % bruto) **−3 inexistentes**
(`snstac/AIS-catcher`, `wikman/RevPy`, `nikhilmahashabde/inspirations`, **los tres con las dos
condiciones**) **−1 par con HEAD idéntico** (`flix-tech/RevPy` ≡ `nmarwen/revpy`).
🔑 **Cuatro consultas más dieron 13 candidatos más y sólo 2 repositorios nuevos reales.**
⚖️ **Comparativa: 54,4 % contra el 0,0 % de `189-P6`, el mismo día y el mismo censo.**

### `189-P5` — REFUTADA en la pierna que era el entregable
**5 cuerpos marcados de 659** (en el borde superior exacto de `[1,5]`; **4 slugs distintos**, porque
`Qloapps/QloApps` sirve el mismo cuerpo por `LICENSE` y `LICENSE.md` con **el mismo sha** — `89-D4`:
un cuerpo duplicado no son dos concesiones). **0 de los 168 literales por sha** ✅. Control positivo
de acotación: `open-ndc/ndc-java-sdk` **marcado** ✅.
🔴 **Pierna del medio: ninguno de los 4 está publicado con celda permisiva.** Las 5 menciones de «MIT»
en filas de QloApps, **adjudicadas a mano** (`182-D2`), son **negaciones** (*«OSL-3.0 NO es MIT ni
Apache»*) o el registro de un defecto ya conocido.
🔑 **El detector no encontró nada que la lectura a mano no hubiera cazado. Se queda como control de
regresión, no como barrido.** 🔴 **Pista abierta: el CENSO cosechó «MIT» para QloApps donde la fila
dice OSL-3.0 ⇒ nominación 1 de la 190.**

### `189-P6` — ACIERTO con 0, y el umbral vuelve a ser lo correcto
**0 nuevos de 24**, los 24 auditados con `grep -ril`. **Las 4 consultas regionales: 0 slugs de
`github.com`, 35.ª saturación.** **Sellar `= 0` habría acertado por casualidad; el umbral es correcto
porque soporta las dos.**

## Ocho defectos, y cinco los imprimió un control antes de tocar dato

**`189-D1`** 🔑 **Una fila de CATORCE ceros se imprimió mientras el instrumento no leía NINGÚN
fichero.** La lista de cuerpos se escribió en el *scratchpad* y se leyó de `/tmp/bodies.txt`. **Sólo lo
delató que `cat` imprimiera su error**; con `2>/dev/null` habría publicado 14 términos «que no casan
nada». **Arreglado añadiendo un CONTROL POSITIVO a la misma corrida** (`permission` ⇒ 592 de 659).
Familia `89-D2` de `retail`: **un control negativo sólo es control si algo POSITIVO pasa a su lado.**
**`189-D2`** 🔴 **`find -path '*cuerpos*'` es SUBCADENA**: incluye `cuerpos153/154/155/157`. El glob
«equivalente» `*/cuerpos/*` devuelve **445** contra los **659** sellados — **32 % menos de corpus, y
445 es una cifra perfectamente verosímil**. **Lo cazó el `assert` que sólo pudo existir porque el sobre
llevaba el COMANDO al lado del número** (`183-D6`). ⇒ `Patrón 479`.
**`189-D3`** **una columna que cuenta MENCIONES EN FICHERO casi publica un titular falso**:
`pydevcasts/travelai` dio `en_censo_i = 6` **y no existe**. *«Esta KB recomienda un repositorio
muerto»* es **falso**: las 6 menciones son la KB registrando desde la pasada 87 que no existe. **El
control fue abrir las menciones** (`184-D3`). ⇒ `Patrón 483`.
**`189-D4`** **`heads_censo188.tsv` NO contiene «heads de miembros del censo»**: **5 de sus 13 filas no
están en el censo**. Usado como referencia, hizo que `vkrause/awesome-transit` saliera **alias DE SÍ
MISMO** e infló el descuento en silencio. `185-D1` otra vez: **comprobar que la columna significa lo
mismo.** Filtrado a los 9 miembros reales antes de puntuar.
**`189-D5`** **el parseador de métricas dentro de un heredoc con comillas escapadas = `SyntaxError` en
las 17 filas**, y se imprimieron **17 filas VACÍAS**. Arreglado poniendo el parseador en un **FICHERO**
y **controlándolo antes con un caso conocido** (`odoo/odoo` ⇒ 56.802★) y uno negativo (`SIN-ITEMS`).
Familia `188-D8`.
**`189-D6`** 🔴 **`grep -i MIT` casa `comMITted`, `transMITted`, `UnliMITed`, `proxiMITy`.** Sin `-w`,
2 de los 4 repositorios sin concesión parecían declarar licencia en el README (`osmlab/expedia` dice
*«Expedia Group is committed to…»*). **Con `-w`: 0 de 4.** ⇒ `Patrón 480`.
**`189-D7`** **`grep -c` imprime `0` y sale con código 1**, y partió la cadena de medición de
convenciones **en el primer comando de la pasada**. `185-D4` pagado otra vez; esta KB lo lleva escrito
y aun así se encadena con `&&`.
**`189-D8`** **un FORK DIVERGENTE pasa los tres descuentos del canal B** (`benct/opentraveldata` contra
`opentraveldata/opentraveldata`, que está en el censo y en 6 ficheros). **5 de 31 (16,1 %) de los
«nuevos reales» comparten el NOMBRE con un miembro del censo.** Con la cuarta prueba el rendimiento
sería 45,6 %, **y la cota seguiría acertando**. ⇒ `Patrón 481`.

## Serie de ruido

**Cabeza viva antes: `#438`** (`grep -rIohE 'Serie de ruido #[0-9]+' --include=*.md . | grep -oE '[0-9]+' | sort -n | tail -1`,
**484** apariciones). **Consumidos `#439`–`#446`**, uno por fichero **en el orden de fichero de la
rutina** (verificado contra el diff de la 188: `agents/top` 431 … `compose/patterns` 438).
**Cabeza viva ahora: `#446`**, **493** apariciones. ✅ **Los 8 escritos en forma LITERAL y verificados
con el mismo `grep`.**
🔴 **El campo `travel` de `rotation.json` sigue leyendo `23`, ahora 423 ids por debajo** ⇒ leerlo solo
habría re-emitido 423 ids en uso. **`noise_series_next` (515, escrito por `retail`) NO entra en el
`max`** (`176-D2`). **14.ª industria-pasada que encuentra la trampa**, y la **9.ª consecutiva en que no
se puede corregir el campo en `main`.**

## Higiene

- **8 ficheros de contenido + 4 directorios de instrumentos, +818 líneas en los ocho y CERO
  supresiones** (`git diff --numstat`).
- **Las 8 consultas mandadas corridas enteras** (4 globales + 4 regionales) **y escrito su resultado,
  los ceros incluidos**: **0 slugs de `github.com` en las regionales (35.ª saturación)** y **los tres
  ceros regulatorios de North America, APAC y LATAM**. ✅ **El de APAC pasa de hueco del MÉTODO a CERO
  PROBADO**: consultadas Japón, Singapur, Australia e India, **ninguna con regla de IA específica de
  turismo**. **Más 16 consultas del canal B, todas nuevas.** **Año CALCULADO con `date -u +%Y` = 2027.**
- **Las 23 URLs de repositorio escritas esta pasada verificadas con `git ls-remote`: 23 de 23
  resuelven**, una a una, con 3 intentos.
- **Concesiones leídas del CUERPO: 9 grafías × 3 ramas = 27 sondas por slug**; los que no devolvieron
  nada, **re-sondeados con 23 grafías × 4 ramas = 92 sondas**. De 17 sondeados, **13 tienen fichero y
  4 no tienen nada tras 92 sondas NI mención en el README con `-w`**.
- 🔴 **`COPYING` es la grafía que sirve a los cuatro `airsim` (LGPL-2.1): con las 4 grafías históricas
  los cuatro habrían salido «sin concesión».** Séptima vez que se paga `89-D9`.
- **Coincidencia de sha declarada y explicada** (`89-D4`): los cuatro `COPYING` de `airsim` comparten
  sha y 26.418 B **porque es el texto literal de LGPL-2.1 enviado por cuatro repositorios** — cuatro
  concesiones reales, se publican las cuatro. En cambio los dos ficheros de `Qloapps/QloApps`
  comparten sha **y son UN solo cuerpo**, así que cuentan como uno.
- **Control de cabeceras:** **18 cabeceras nuevas, 18 con fila separadora inmediata, 0 filas
  huérfanas** (verificado en el diff con un parser, no a ojo). **Ninguna compilaría como dato.**
- **Vocabulario de región:** `grep -c '^### Global' intel/market.md` = **0**; cuatro `###` bajo un solo
  `## Oportunidades por región`, **ninguna sección LATAM-only**.
- **Padding rechazado por escrito, 4.ª pasada consecutiva:** `hollali/hotel-management` (1★),
  `coder-acjhp/hotel-properties-management-system` (**archivado**, declarado),
  `awesomelistsio/awesome-flight-controller-software` (drones), `codenitros/boatbookingsystem`,
  `GalkaKG/Destinations_Catalogue`, `manmeetsinghjohal/rentwheels`, y **tres plataformas sin concesión
  alguna** (`michaelfranzl/SalorHospitality`, `bagisto/booking-product`, `osmlab/expedia`).
- **Límites de fuente, re-medidos:** `gh api repos/{slug}` **HTTP 403** (*«sessions are bound to their
  configured repositories»*) — **22.ª pasada**. **`curl -sI` inservible — 21.ª pasada**: devuelve el
  `200 Connection Established` del CONNECT. **`gh api rate_limit`: `search` = 30/min**, `core` =
  15.000/h. **FUNCIONAN:** `gh api search/repositories`, `raw.githubusercontent.com`, `git ls-remote`,
  `WebSearch` (las 25 consultas).
- 🔴 **El campo `license` de la API volvió a no ser una licencia donde importa:** `odoo/odoo` da
  `NOASSERTION` (control) y **`shreesh-webkul/hotelcommerce` y `benct/opentraveldata` dan `SIN-ITEMS`
  porque persisten FUERA del índice de búsqueda**, mientras `raw` 200 y `ls-remote` resuelven. **Se
  publica el cuerpo.**
