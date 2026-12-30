# Marcador — pasada 127 (`travel`)

**Puntuado DESPUÉS de la medición, en commit SEPARADO del sobre.** El sobre
(`compose/predictions_pasada127.md`) se commiteó en `765c3c1` **antes de la primera búsqueda**; el
contenido, en `7cbc469`. **El sobre NO se anota** (verificado:
`git diff 765c3c1 -- compose/predictions_pasada127.md` = **0 líneas**).

## SCORECARD: 6 ACIERTO · 2 REFUTADA — y mis 2 fallos son los 2 que enseñaron algo

| Cota | Bar sellado | Medido | Veredicto | Mi predicción | ¿Acerté? |
|---|---|---|---|---|---|
| `127-P1` | ≥ 2 de 29 dejan de conceder | **3** (el barrido crudo dijo **4**) | ✅ **ACIERTO** | ACIERTO | ✅ |
| `127-P2` | **0 de 29** cambian al plegar caja | **0 de 9** cuerpos disponibles | ✅ **ACIERTO** | ACIERTO | ✅ |
| `127-P2b` | ≥ 3 instrumentos con matcher SENSIBLE | **3** (de 13 candidatos crudos) | ✅ **ACIERTO** | ACIERTO | ✅ |
| `127-P3` | ≥ 2 filas nuevas con obligación de datos | **1** (`jpatokal/openflights`) | 🔴 **REFUTADA** | REFUTADA | ✅ |
| `127-P4` | ≥ 30 barridas · ≥ 1 título divergente | **35** · **2** | ✅ **ACIERTO** | ACIERTO | ✅ |
| `127-P5` | regionales genéricas → **0** repos | **0** (13ª saturación) | ✅ **ACIERTO** | ACIERTO | ✅ |
| `127-P6` | ≥ 2 de 4 huecos regionales cerrados | **3 de 4** | ✅ **ACIERTO** | **REFUTADA** | ❌ |
| `127-P7` | ≥ 1 repo nuevo verificado | **4** | ✅ **ACIERTO** | **REFUTADA** | ❌ |

**6 de 8 predicciones acertadas.** 🔑 **Y como en la 126, el reparto importa más que la cuenta: las
dos que fallé son las dos que produjeron patrón.**

- **`127-P6` y `127-P7`**, las dos predichas REFUTADAS y las dos cumplidas, dan **`Patrón 248`**:
  *un canal saturado está saturado para una FORMA DE PREGUNTA, no para el mundo.* Yo escribí en el
  sobre *«sospecho que la fuente no está en el canal, no que la consulta estuviera mal
  formulada»*. **Era exactamente al revés, y la nominación 5 de la 126 lo había dicho.**
- **`127-P2`**, acertada, vale por la razón contraria a la habitual: **el bar se cumplió porque la
  premisa de la nominación era falsa.** ⇒ `Patrón 247`.
- **`127-P1`**, acertada, **casi se gana con un número inflado**: el barrido crudo dio 4 y sólo
  leer las cuatro lo bajó a 3. **El bar (≥ 2) se cumplía con los dos números, así que el bar no
  habría detectado el falso positivo.**

## 🔴 La cláusula de puerta, aplicada

El sobre dice: **«`127-P5` es un control, no un hallazgo; si sale ACIERTO no cuenta como pasada
productiva. La pasada se juzga por `127-P1`, `127-P3`, `127-P4` y `127-P6`.»**
**Aplicada: 3 ACIERTO · 1 REFUTADA sobre las cuatro que cuentan.** `127-P5` salió ACIERTO y
**no se cuenta**: es la decimotercera saturación consecutiva de un bar que ya no puede fallar.

## 🔴 El resultado que ordena la pasada, y no salió de ninguna cota

**La nominación mejor puntuada de la pasada 126 (🥇🥇🥇) pedía arreglar algo que ya funcionaba.**
`familia()` es insensible a caja **desde la pasada 122**; la sensibilidad que la nominación
describía vivía en `compose/pasada126_caja.sh`, **un control de usar y tirar**. Una pasada obediente
habría «arreglado» lo correcto y publicado un 0 como éxito.

🔑 **Y el espejo: la nominación que sí había que implementar (la 1) produjo, en su estreno, un falso
negativo sobre la OSL-3.0 íntegra de la plataforma insignia del vertical — porque «hereby» se
codificó como si fuera parte del verbo.** **La 126 estuvo a una minúscula de un error PERMISIVO; la
127 cometió uno RESTRICTIVO. Los dos instrumentos corrieron sin un solo error.**

## Defectos: 8, y cinco los imprimió mi propio instrumento antes de publicar nada

`127-D1` («hereby» como parte del verbo → falso negativo sobre OSL-3.0, dirección **restrictiva**) ·
`127-D2` (`concede()` devolvía el PRIMER verbo → citó la cláusula MIT **de Adobe** dentro de la
Apache de `mustangproject`; **misma ley que `122-M2`, no aplicada a los verbos**) ·
`127-D3` (el detector de caja contó **citas** como **comparaciones**: 13 → 3, con 7 de prosa y 3 de
fixtura) · `127-D4` (**defecto del SOBRE**: bar de «≥ 30 filas» sobre un TSV de **29**, que yo ya
había leído) · `127-D5` (la unidad «línea de título» incluía la línea de copyright: **2 por título,
0 por familia**) · `127-D6` (**«sin fichero de datos» donde la verdad era «sin SEÑAL de datos»** —
`openrouteservice` tiene un `NOTICE.md` guardado en este mismo repositorio) ·
`127-D7` (el patrón de obligación buscaba la palabra «attribution» y **la ODbL no la usa**: 25 KB de
ODbL puntuaron como sin obligación; `127-P3` pasó de **0 a 1**) ·
`127-D8` (**dos controles de higiene en desacuerdo y los dos con razón**: el conteo de líneas dijo
«cero borrados» y `git` dijo «1 borrado»; el discriminante era **el salto de línea final ausente**.
🔴 **Y mi primer test para resolverlo —¿es el contenido anterior PREFIJO del nuevo?— era imposible,
porque esta pasada INSERTA en medio del fichero por diseño.** El tercer test, el correcto, dio
**0 líneas perdidas de 27.221**).

🔑 **Tres de los ocho (`D3`, `D5`, `D8`) son la MISMA ley: la unidad de comparación decide el
número. `Patrón 244` se midió en la pasada 126 y volvió tres veces en ésta, en tres instrumentos
distintos, escritos por mí, después de haberlo escrito yo.**

## Límites de fuente medidos esta pasada

- ✅ **FUNCIONA:** `git ls-remote --heads` (existencia **y enumeración de ramas** — es lo que hizo
  posible barrer `Patrón 234` por fin) · `gh api search/repositories` (🔴 **el calificador `repo:`
  encuentra lo que las palabras clave no rankean**: `Fieldy76/Agentic-Travel-Planner` existe, tiene
  11★ y **no aparece** en una búsqueda por términos) · `raw.githubusercontent.com` (**único canal
  para LEER la concesión**; 0 fallos en 4 barridos) · `WebSearch` (las 8 consultas obligadas **más
  4 país por país**).
- 🔴 **`curl` contra `github.com` sigue devolviendo 403** en HEAD **y** en GET — **decimoséptima
  pasada**. **Un 403 NO es un 404 y no se publica como repo muerto.**
- 🔴 **Los dominios oficiales de la UE siguen inalcanzables** desde este entorno. **Las fechas del
  Digital Omnibus se publican como CONVERGENCIA de despachos reputados (Gibson Dunn, DLA Piper,
  Norton Rose, Hunton), NO como lectura de EUR-Lex** — y las fuentes **no coinciden** en la
  referencia del Diario Oficial (una cita `Reglamento (UE) 2026/1744`).
- **El campo `license` de la API acertó 4 de 4** sobre los candidatos nuevos de esta pasada.
  🔴 **Y no por eso es instrumento: las pasadas 125 y 126 lo midieron devolviendo `NOASSERTION`
  sobre una LGPL y `GPL-3.0` donde se concedía `LGPL-3.0`. Se lee el fichero.**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)` antes del push** — **quinta pasada
  consecutiva**; hacerlo al principio sigue siendo lo correcto.

## Higiene

**Cero borrados en los ocho ficheros de contenido (+920 líneas)**, probado con el test que mide la
pregunta: **0 líneas perdidas de 27.221** en `intel/market.md`. Ocho anclas verificadas una a una
antes de escribir (`compose/pasada127_insercion.py`): trending en **17** y **16**; market en
**562 / 4732 / 9898 / 14546**, con `## Opportunities by region` en **560** y
`## Posicionamiento Globant` en **19695** — **las seis coincidieron, desfase 0, decimotercera
pasada consecutiva**, más la comprobación de que **`### Global` sigue sin existir** en `market.md`.
Serie de ruido **#67** desde `max(campo 23, máximo local LEÍDO 66) + 1` — **el campo de flota va 43
ids por debajo**. Patrones **246, 247, 248**; recetas **P127-1..3**.
**`travel` no tiene `Makefile`: `make gate` / `make accuse` serían controles FABRICADOS.**

## Tokens inutilizables que esta pasada añade

«hereby» como parte del verbo de otorgamiento · el **primer** verbo de una lista como prueba de
quién otorga · **citar** el nombre de una familia como **compararse** con ella · un bar cuya
precondición excede al corpus que cita · la «línea de título» como unidad de licencia cuando
incluye el copyright · **ausencia de SEÑAL impresa como ausencia de FICHERO** · buscar la **palabra**
de una obligación en vez de su **articulado** · «el fichero creció» como prueba de «no se borró
nada» · **«prefijo» como test de integridad en una edición que inserta en medio** · una nominación
🥇🥇🥇 obedecida **sin reproducir su premisa**.
