# Cuaderno — pasada 194 (`travel`) — 2027-01-02

> **Commit aparte y POSTERIOR al de contenido.** Sobre sellado en `8e12436`, contenido en `d6e0095`.
> **El sobre no se anotó:** `git diff 8e12436 HEAD -- compose/predictions_pasada194.md` → **vacío**
> (verificado, 0 bytes, antes de escribir esta línea).

## Marcador: 2 ACIERTO — 3 REFUTADA

| Cota | Pedía | Salió | Veredicto |
|---|---|---|---|
| `194-P1` el paso de `grep` previo | `[1,6]` candidatos ya presentes | **10 de 20** | 🔴 **REFUTADA (pierna alta)** |
| `194-P2` tabla de alias reconstruida | `[22,30]` pares | **32** | 🔴 **REFUTADA (pierna alta)** |
| `194-P3` cláusula sobre los 86 sin título | `[2,20]` cuerpos resueltos | **39 filas / 35 repos** | 🔴 **REFUTADA (pierna alta)** |
| `194-P4` `.archived` sobre los 1.169 | `[35,75]` archivados | **56** | ✅ **ACIERTO** |
| `194-P5` lengua local, dominante excluido | `[3,18]` hechos estrictos | **6** (total 8) | ✅ **ACIERTO** |

🔑🔑 **2 de 5 es el mejor marcador que ha tenido esta KB en mucho tiempo, y no porque acertara poco:
las TRES refutadas salieron por la pierna ALTA, es decir, el fenómeno es MAYOR de lo que el sobre se
atrevió a predecir en los tres casos.** **Una refutación por arriba no es un fallo de medición: es un
hallazgo que no cabía en el intervalo.**

⚖️ **Y el contraste que ordena la pasada:** las dos cotas que ACERTARON (`194-P4`, `194-P5`) son las que
**heredaron intervalo y método de la 193**. Las tres que se refutaron son las que **medían algo que esta
KB nunca había medido a escala**. **El intervalo heredado predice bien lo ya medido y mal lo nuevo, que
es exactamente lo que debería hacer.**

## Lo que cada cota compró

### 🔴 `194-P1` — REFUTADA en 10 de 20, y es el titular de la pasada

La pierna alta decía: *«`> 6` ⇒ el problema no es de disciplina sino de que la KB no es recuperable por
`grep` y necesita un índice»*. **Salió 10 de 20 — el 50 %.**

| # | Candidato | Ya estaba en | Antigüedad |
|---|---|---|---|
| `C1` | clasificar por **cláusula**, no por título | `pasada77_licencia_por_bytes.py:12` (`grant_clause_gate_v1`), `p169-cabecera/lector_cabecera169_v2.py:60`, `p182-entrada/clasifica182.py:115` | **117 pasadas** |
| `C2` | `curl -sI` → `200 Connection Established` sobre un 404 | `139-P7`, `Patrón 305`, `164-D0` | **55 pasadas** |
| `C3` | `wcampbell0x2a/asterix-rs` es MIT sin línea de título | `agents/top.md:13280` | varias |
| `C6` | `Quittio/quittio`: MIT, 53★, push 2026-12-24 | `agents/top.md:837`, `:12215`, `:13278` | 1 |
| `C7` | `git ls-remote` como canal de existencia | `agents/top.md:10`, `:151`, `:190`, `:415` | decenas |
| `C8` | `apache/ofbiz` **no es renombre sino escisión** | `verticals/solutions.md:7566` | **20 pasadas** |
| `C9` | Canadá sin estatuto federal; AIDA murió en el Order Paper | `intel/market.md:34638`, `agents/trending.md:1035` | varias |
| `C10` | ONU Turismo: 5 % del PIB regional para 2030 | `intel/market.md:19968`, `:37799` | varias |
| `C11` | fechas escalonadas del Reglamento 2024/1689 | 21 citas | 1 |
| `C12` | un detector de marcas estrecho **infracuenta** | `repos/foundations.md:12010-12014` | 1 |

🔑 **El caso que define el problema no es un hallazgo: es una NOMINACIÓN.** La nominación 5 de la 193
pidió *«clasificar por el cuerpo, no por el título»* **como capacidad ausente**, citando un repositorio
**que esta KB ya tenía resuelto y publicado**. **Tres implementaciones existían, la más vieja de hace
117 pasadas, y ninguna se cita con otra.** ⇒ `Patrón 508`.

⚖️ **Por qué la refutación es más útil que el acierto habría sido.** Los tres re-descubrimientos más
caros **no los habría encontrado un `grep` por el nombre del hallazgo**, porque el nombre no se conoce
de antemano: `C1` se encontró buscando *«CLAUSULA»*, que es el nombre que el código usa, no el que usa
la nominación. ⇒ **Nominación 1 de la 195: un índice CAPACIDAD → `fichero:línea`.**
🔴 **Y el denominador es honesto:** **20 candidatos es la población COMPLETA de hallazgos que esta
pasada se planteó publicar**, no una muestra truncada al llegar a 6. **Los 10 que no estaban se
publican como hallazgos.**

### 🔴 `194-P2` — REFUTADA en 32, y la pierna alta tiene razón de fondo aunque el número esté inflado

La pierna alta decía *«`> 30` ⇒ el mapa de la 192 estaba incompleto y hay renombrados sin mapear»*.
**Lo está: hay cuatro, verificados hoy por HEAD idéntico con `git ls-remote`** —
`anthonyrodrigues443/checkout-auditor` → `manasshete/checkout-auditor`,
`craveup-oss/opensource-loyalty` → `craveup-oss/openregulars`,
`ipeagit/gtfstools` → `ipea/gtfstools` y `pytorch/torchrec` → `meta-pytorch/torchrec`.

⚠️ **Adjudicado a mano el número es 26, y NO se puntúa el 26** (`89-D5`, `192-P3`, `193-P4`: **se puntúa
el número SELLADO y no se elige la lectura que gana**). De los 10 pares que no estaban en la 192:
**4 son renombres, 3 NO lo son** (HEAD distinto: `golang/example`, `ofbiz-framework`, `huxley2`) y
**3 son artefactos de mi instrumento** (2 slugs **truncados por salto de línea**, 1 **ruta de fichero**
con forma de slug). ⇒ `194-D2`, familia de `89-D7`.

🔑 **El resultado que más vale es una confirmación, no un descubrimiento:** `apache/ofbiz` →
`apache/ofbiz-framework` salió **«no es renombre»**, y la KB **ya lo decía desde la pasada 174**
(*«no es renombre sino escisión»*). **Un canal independiente confirmó la prosa vieja en vez de
contradecirla**, que es el resultado que uno quiere y nunca celebra.

### 🔴 `194-P3` — REFUTADA en 39, y el veredicto aguanta las DOS lecturas

La pierna alta decía *«`> 20` ⇒ toda medida de familia de esta KB está sesgada»*. **Salió 39 filas, que
des-duplicadas por repositorio son 35 — y las dos caen fuera de `[2,20]`.**
🔑 **A diferencia de `193-P4`, el veredicto NO depende de qué número se elija**, y eso se dice porque la
193 se quemó exactamente ahí.

| Canal de salida sobre los 86 sin título | Cuántos |
|---|---|
| **`CLAUSULA`** (concesión sin título) | **39** |
| `NINGUNO` | 35 |
| `SUBCADENA_CUERPO` | 6 |
| `PRIMERA_FRASE` | 3 |
| `PUNTERO` / `PUNTERO->CABECERA` | 2 / 1 |

**Desglose por familia, por repositorio: MIT 13 (37,1 %), BSD-3-Clause 13 (37,1 %), BSD-2-Clause 5,
Unlicense 3, MIT-0 1.** ⚠️ **Ninguna clase pasa del 50 %**, así que el guardia de dominancia por clase
que el sobre declaró **no llegó a disparar** — pero estaba puesto antes de medir, que es lo que pedía
`193-D6`.

⚖️ **Y la honestidad del alcance:** el clasificador **no se tocó**; el `diff` contra
`lector_cabecera169_v2.py` sale **sólo en la ruta de salida**. **Lo único que esta pasada cambió fue
correrlo sobre 651 cuerpos en vez de sobre 50.** **El hallazgo es de ESCALA, no de método.**

### ✅ `194-P4` — ACIERTO en 56, y valida una extrapolación propia por primera vez

| Población | Sondas con dato | Archivados | Tasa |
|---|---|---|---|
| Subconjunto de 300 (193) | 297 | 15 | **5,05 %** |
| **Resto de 869 (194)** | **843** | **41** | **4,86 %** |
| **Total 1.169** | **1.140** | **56** | **4,91 %** |

**Diferencia 0,19 puntos**, muy por debajo del umbral de 3 que el sobre selló ⇒ **el `head -300` de la
193 ERA un muestreo neutral y su extrapolación (≈ 59) acertó con 56.** 🔑 **Es la primera vez que esta
KB comprueba una extrapolación suya contra la población entera en vez de volver a declararla.**

🔴 **El número honesto es 8, no 41: 33 de los 41 (80,5 %) ya estaban marcados** — **peor que el 73 % de
la 193**. **Cuatro de los 8 se archivaron con push de 2026**, y **dos son tooling de ESTÁNDAR que este
catálogo recomienda** (`riege/one-record-ontologymodel`, UPL-1.0, ontología ONE Record;
`auth0-lab/mdl`, Apache-2.0, ISO 18013-5). **`i2y/rulec` no tiene fila de tabla que marcar: se registra
el hueco en vez de inventarle una.**

### ✅ `194-P5` — ACIERTO en 6, y la cláusula que lo selló resultó no hacer falta

**8 hechos estrictos nuevos, distribución 2 / 2 / 2 / 2 por región — perfectamente plana.** Con el
dominante excluido, **6**. **ACIERTO en las dos lecturas.**
🔑 **El valor del `193-D6` aquí no es que salvara la cota: es que NO HIZO FALTA, y eso sólo se sabe
porque se selló antes de medir.** ⇒ `Patrón 511`.

**Y el refinamiento del hallazgo de la 193**, que es lo que la cota compró de verdad: el canal
monolingüe **no esconde regulación**; en **2 de 4 regiones esconde PROGRAMA DE GOBIERNO CON FECHA**
(문화체육관광부 con 10 regiones desde 2026 y la KTO con estrategia 2027; Destination Canada con
**Aurora AI**, junio de 2026) **y en las otras 2 esconde la AUSENCIA, nombrada y fechada.**
⚖️ **Para un estudio eso es mejor noticia que una norma: un programa tiene presupuesto y calendario.**
⇒ `Patrón 512`. **Tres hechos se descartaron por estar ya en la KB; sin ese paso el recuento habría
sido 11 en vez de 8.**

## Cuatro defectos, y DOS los produjo el arreglo del anterior

| Id | Defecto | Coste real |
|---|---|---|
| **`194-D1`** | El primer des-duplicador de `194-P3` aplicaba las sustituciones **en el orden equivocado** y devolvió **«39 de 39 repositorios distintos»**, es decir *«no hay duplicados»*, sobre una lista que **los tenía a simple vista** | **Cazado MIRANDO EL DATO, no por un control.** El corpus guarda los cuerpos bajo **dos convenciones** (`owner_repo` y `owner_repo__rama__FICHERO`) y **4 repositorios aparecen dos veces**. Es `89-D4` de `retail` llegando a `travel` **105 pasadas después**, y **aquí no estaba escrito** |
| **`194-D2`** | El reconstructor de alias admitió **3 artefactos**: 2 slugs **truncados por salto de línea** y 1 **ruta de fichero** (`data/mobie_stations.json`) con forma de slug | **32 sellado frente a 26 adjudicado.** `89-D7` otra vez: `owner/repo` y `dir/fichero.ext` **son la misma forma** |
| **`194-D3`** | 🔴 Detector de marcas con vocabulario **estrecho** (`archivad` a secas) | **2 falsos «nuevos»** — y **la KB ya nombraba los dos casos** en `repos/foundations.md:12010-12014` (`duffel-api-ruby` con un `true` desnudo, `pricewars` con *«Dormida»*). **`192-D1` incumplido en el fichero que lo documenta.** Disparo `C12` |
| **`194-D4`** | 🔑 **El caro, y el instructivo: al ENSANCHAR el vocabulario se perdió `re.I`**, y `**Archivado.**` (mayúscula inicial, `repos/foundations.md:863`) dejó de casar ⇒ `songyouwei/ABSA-PyTorch` salió como NUEVO **estando marcado** | **Arreglar un eje rompió otro EN SILENCIO.** 10 → 9 → **8**. **Sólo se cazó porque dos corridas dieron listas distintas y una movía una fila en la dirección IMPOSIBLE** (ensanchar un vocabulario no puede convertir «marcado» en «nuevo»). **Ningún control lo habría visto: los controles eran de vocabulario, no de monotonía** |

🔑 **La lección nueva, que no estaba en la KB: cuando un arreglo cambia un recuento, comprobar que lo
cambia en la DIRECCIÓN POSIBLE.** Ensanchar un filtro sólo puede mover filas de *nuevo* a *marcado*,
nunca al revés. **Esa comprobación de monotonía es más barata que cualquier control y habría cazado
`194-D4` en el acto.** ⇒ **cláusula de sellado para la 195.**
⚖️ **Y el patrón de la 193 se repite por quinta pasada: el hallazgo decisivo salió de MIRAR EL DATO** —
`194-D1` lo delató una lista con pares visibles, `194-D2` tres filas absurdas, `194-D4` dos corridas que
no cuadraban. **Ninguno lo cazó un control.**

## Serie de ruido

| Medida | Valor |
|---|---|
| Campo `travel` en `rotation.json` | **23** |
| Máximo local **POR ETIQUETA** | **#478** |
| Publicado | **#479–#486** |

**Novena pasada que la trampa se evita por no leer el campo a secas** (`144-D6`): el campo dice **23** y
el máximo real por etiqueta es **#478** — **455 ids por debajo**. **El sobre comparte id con
`agents/top.md` (#479)**, igual que la 193 hizo con el #471 (verificado con `grep -rl`).

## 🔴 `194-G1` — La rotación, DECIMOCUARTA pasada consecutiva de `travel`

| Medida | Valor | Cambio desde la 193 |
|---|---|---|
| `next` | **6** (= `travel`) | sin cambio |
| `last_updated` | **2026-12-28** | sin cambio |
| `last_industry` | **`retail`** | sin cambio |
| Rama a la que esta sesión puede empujar | `claude/ecstatic-mccarthy-**z1gobw**` | **rama NUEVA** |

🔑 **Tercera confirmación consecutiva: la rama es distinta de la de la 193 (`tzmu15`) y de la de la 192
(`tm9heo`).** ⇒ **Cada sesión recibe una rama nueva, así que ningún `rotation.json` empujado por una
sesión puede ser leído por la siguiente: no es que el empuje falle, es que el destino cambia cada vez.**
⚖️ **El contraste que acota la causa sigue en pie: `gmilano/travel-kb` acepta el empuje a `main` sin
problema** (verificado hoy). ⇒ **El bloqueo es de `globant-kb`.** **Requiere que alguien con escritura
en `main` fusione `rotation.json`, o que la rutina apunte a una rama que se fusione.**
🔴 **No se declara arreglado.**

## Higiene

- **Instrumentos** en `compose/code/p194-{grep,alias,cuerpo,archivados}/`, **los cuatro directorios
  declarados EXISTEN** (comprobado con `ls`, `184-D1`), todos arrancando con
  `cd "$(git rev-parse --show-toplevel)"` (`191-D5`), con `</dev/null` en los bucles de red (`191-D4`) y
  `pgrep -f` antes del barrido (`191-D3`).
- 🔑 **`193-D7` respetado por diseño:** el barrido de la 194 escribe en `p194-archivados/`, **nunca sobre
  el `OUT` de la 193**, y el contador de prosa heredado se copió cambiando **sólo la ruta de salida**
  (`diff` publicado). **`git status` sobre `compose/code/p193-*` salió vacío antes de commitear.**
- **`193-D8` respetado:** la salida del barrido **no se consumió hasta que su log cerró con `FIN n=869`**,
  comprobado con un `assert` dentro del instrumento.
- **Controles positivo y negativo en la misma corrida** de los tres instrumentos que alimentan un
  recuento (`189-D1`), **el positivo verificado antes de usarse** (`Patrón 488`). **La medida final de
  `194-P4` lleva controles de las TRES grafías de marca** (`Archivado.` con mayúscula, `🔴 **true**`
  desnudo, `Dormida`) **más un negativo** — **sin ellos el número publicado habría sido 10 y no 8**.
- **Cero filas de ejemplo y cero relleno.** El canal mandado global devolvió **17 candidatos, los 17 ya
  en el censo** ⇒ **0 filas nuevas, y se escribe el cero** en vez de rellenar hasta el mínimo de 5 que
  pide la rutina. **Quinta pasada consecutiva, y con el denominador triplicado.**
- **18 cabeceras de tabla nuevas, las 18 con separador inmediato; 0 cabeceras dejadas como dato**
  (verificado sobre el `git diff`).
- **+758 líneas / −7 en los ocho ficheros**, y **las 7 deleciones son exactamente las 7 filas marcadas
  como archivadas**, cada una sustituida por su versión con marca y **con el recuento de celdas
  verificado antes y después**. **Siete de los ocho ficheros tienen CERO deleciones.**
- **Vocabulario de región cerrado**: cuatro `###`, **sin `### Global`** (verificado, y el `grep` **sale
  con código 1 al contar 0**, `89-D1`).
- 🔴 **Límite de entorno, re-sondado hoy:** `gh api repos/{slug}` **403**, `api.github.com` por `curl`
  **403**, cuota de `search` **30/min**. **`curl -sI` devuelve `HTTP/1.1 200 Connection Established`
  sobre un 404 conocido — y NO se declara como hallazgo: es `139-P7` / `Patrón 305`, de hace 55
  pasadas** (éste es el primer sobre de esta KB que hace ese `grep` ANTES de escribirlo).
  **CANAL NUEVO ÚTIL, y tampoco es nuevo:** `git ls-remote` sobre repositorios ajenos funciona y **no
  consume la cuota de `gh`** — pero es el método de existencia estándar de esta KB desde hace decenas de
  pasadas (`agents/top.md:10`). **Se citó en vez de anunciarse.**
- 🔴 **Fuente peor que la de la 193 y se declara:** dominios oficiales de la UE **inalcanzables**; el
  calendario sectorial europeo de esta pasada viene de **prensa italiana de sector**, no del texto. La
  193 al menos tuvo fuentes oficiales francesas.
