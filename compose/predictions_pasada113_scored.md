# Marcador — pasada 113 (`travel`)

**Sello:** `compose/predictions_pasada113.md`, commit **`d7a5b5a`**, hecho **antes** de la primera
búsqueda web, de la primera llamada a `search/repositories`, del primer `git ls-remote`, del primer
byte de `raw.githubusercontent.com` y del `add_repo(access:push)`.
**Contenido:** commit `015cd7d`. **Este marcador:** commit propio, posterior a la medición.

## Resultado: 3 ACIERTO · 1 ACIERTO FLOJO (declarado flojo EN EL SELLO) · 5 REFUTADAS · 2 comprobaciones NO PUNTUABLES · 1 vacía

🔑 **Es una pasada de refutaciones, y ahí está el valor: tres de las cinco cayeron en la dirección
CONTRARIA a lo sellado, y una de ellas —el confundido que el sobre declaró como confundido— resultó
ser el mecanismo.**

| Predicción | Cota sellada | Medido | Veredicto |
|---|---|---|---|
| `113-P1a` | ≥ 6 de 12 (convertida a ≥ 4 de 8 limpias, `113-D2`) | **1 de 8** limpias · **2 de 12** totales | 🔴 **REFUTADA** |
| `113-P1b` FORMATO | > la mitad de sus 8 (5 limpias ⇒ ≥ 3) | **0 de 5** | 🔴 **REFUTADA** |
| `113-P1b` PROGRAMA | < la mitad de sus 4 (3 limpias ⇒ ≤ 1) | **1 de 3** | ✅ **ACIERTO** |
| `113-P1c` | FORMATO clasifica estrictamente más que `largo ≥ 5` | **2 contra 6** (y 4 contra 9 sobre las 12) | 🔴 **REFUTADA, al revés** |
| `113-P1d` | ≥ 10 filas nuevas con concesión leída | **44 slugs nuevos** | ✅ **ACIERTO FLOJO** (el sello ya lo declaró flojo) |
| `113-P2a` | ≥ 10 de 13 y ≥ 4 de 6 | **9 de 13** (9 de 9 *recuperables*) y **6 de 6** | 🔴 **REFUTADA** |
| `113-P2b` | el FP no sube en más de 2 | **+2 exactos** (24 → 26 sobre 270) | ✅ **ACIERTO, al borde** |
| `113-P3a` | ≥ 1 disyunción sobre ≥ 40 repos | **0 de 44** | 🔴 **REFUTADA** |
| `113-P3b` | ≥ 1 disyunción más permisiva que la API | sin disyunciones | ⬜ **VACÍA** (sellada NO PUNTUABLE) |
| `113-P4a` | las 4 regionales no aportan repo nuevo | **0 repos nuevos**, 8.ª saturación | ⬜ **NO PUNTUABLE** (margen 0) |
| `113-P4b` | las 4 globales aportan dato citable | **7 datos nuevos con fuente** | ⬜ **NO PUNTUABLE** (margen 0) |
| `113-P5a` | ≥ 60 de 324 pasan a inequívocos | **251 de 324 (77,5 %)** | ✅ **ACIERTO** |

---

## 1. 🥇🥇🥇 La obligación 140 funcionó, y su mitad barata se pagó en la primera corrida

**Controles del operador, ejecutados e impresos ANTES de descargar una sola ficha nueva:**
- **NEGATIVO:** las 8 agujas-PALABRA ya etiquetadas por la 112 (240 fichas) ⇒ el operador devuelve
  **0 de 8**, como debía. **Puede devolver un valor por debajo de la cota.**
- **POSITIVO:** las 3 agujas-OBJETO (90 fichas) ⇒ **3 de 3**. **Y puede devolver uno por encima.**
- ⇒ `113-P1a` declarada **MEDIBLE**, y luego **REFUTADA**. **Esa secuencia es la que la 140 existe
  para permitir:** `112-P4a` no pudo tenerla.

**La mitad barata (`112-D4`) sacó 4 de las 12 agujas del denominador ANTES de medir:** `GBFS`,
`NDC`, `NeTEx` y `TransXChange` están en los **120** términos de `CAPAS` tras la poda. Se midieron
igual y se publican como **sombra, sin puntuar**.

**🥇 Y la pasada tiene un caso de cada clase, que es lo que demuestra que la 139 sola no bastaba:**

| | Margen | ¿El operador puede fallar? | Resultado |
|---|---|---|---|
| `112-P4a` | enorme (50 % → 100 %) | 🔴 **NO** (373/373) | acierto **vacío** |
| `113-P5a` | enorme (60 → 251) | ✅ **SÍ** (`999999 fichas` → 0 commits) | acierto **legítimo** |

## 2. 🥇🥇🥇 `113-P1c`: el confundido declarado ERA el mecanismo, y el criterio sellado quedó bajo el azar

El sobre predijo que un **FORMATO DE FICHERO** captaría y un **PROGRAMA DE NORMA** no, y **declaró
en el mismo sobre** que las dos clases correlacionan con el largo del token (`Patrón 177`),
nombrando las 7 de 12 agujas donde los dos criterios discrepan.

| Criterio | Aciertos sobre las 8 limpias | Sobre las 12 |
|---|---|---|
| FORMATO / PROGRAMA (**sellado**) | **2 de 8** | **4 de 12** |
| `largo ≥ 5` (**declarado confundido**) | **6 de 8** | **9 de 12** |
| azar (6/6) | 4 de 8 | 6 de 12 |

🔑 **El criterio sellado quedó por DEBAJO del azar y el confundido por encima de los dos.**
📌 **Declarar un confundido como confundido es lo único que permitió medirlo**: sin esa línea del
sobre, la refutación habría sido «la hipótesis falla» y no «falla porque el mecanismo es el otro».

**Post-hoc, DECLARADO post-hoc y NO COBRADO:** `total_count` —que llega en la misma llamada de la
API, antes de etiquetar una sola ficha— acierta **11 de 12** con umbral ≤ 100. 🔴 **El umbral se
eligió después de ver los datos: la 109 publicó `FN 0,0000` en muestra y la 110 midió `0,8125`
fuera. Va sellado para la 114 con prueba fuera de muestra, no cobrado aquí.**

## 3. 🥇🥇🥇 Lo que ninguna predicción de este sobre preguntaba: el RECALL

**El sobre midió precisión. El fallo caro es de recall y lo encontró un instrumento que no estaba
sellado (`113-M1`).** Esta KB publica **25 repositorios** cuyo nombre contiene el token de cuatro
agujas. **La aguja desnuda devuelve 0 de los 25.** Las cuatro configuraciones:

| Configuración | Recall |
|---|---|
| `q=<token>&sort=stars` | **0 de 25** |
| `q=<token> in:name&sort=stars` | **0 de 25** |
| `q=<token>` sin `sort` | **1 de 15** medidos |
| `q=<token> in:name` sin `sort` | **0 de 15** medidos |

🔑 **`in:name` no movió el recall y apenas el denominador** (`NDC` 3998 → 3878). El mecanismo es el
**orden por estrellas con ventana de 30**. ⇒ `Patrón 185`.
🔴 **Consecuencia sobre el propio historial de esta KB: toda conclusión anterior del tipo «la aguja
no capta» o «el estrato está saturado» mide la RECUPERACIÓN, no el estrato, mientras no se acompañe
del recall contra el corpus.** ⇒ **nominación 2 de la 114.**

## 4. 🔴 `113-P2a` REFUTADA por una interacción, no por el arreglo

De las 13 filas solo-plural, **2 dependían de términos que la poda de `112-P1` —de la misma
pasada— eliminó**. El universo recuperable era **11**, y el arreglo recupera **9 de 9 posibles
(100 %)**. 🔑 **El arreglo funcionó perfectamente y la predicción cayó porque la nominación heredó
un denominador de antes de la poda.** ⇒ `Patrón 184`.
✅ `113-P2b` **ACIERTO al borde exacto**: +2 sobre una cota de «no más de 2». **Un punto más y
cae.** Se registra como acierto estrecho, no como holgura.

## 5. 🔴 `113-P3a` REFUTADA, y el hallazgo está en el fallo del propio barrido

**0 disyunciones en 44 repositorios** barriendo 44 rutas cada uno sin parar nunca (la 112 halló 1
en 40 parando en el primer acierto). Denominador 44 ≥ 40 ⇒ **puntuable, y se cobra la refutación.**

🔑 **Pero el barrido completo publicó igual una concesión equivocada**, porque `COPYING.LESSER` no
estaba en la lista de 22 nombres. ⇒ `Patrón 187`: **necesario y no suficiente — el límite real es
la LISTA.**

## 6. 🔧 Cinco defectos, los cinco míos, y tres los imprimió un control antes de publicar nada

- **`113-D1`** 🥇 la primera corrida de la mitad barata de la 140 leyó un **scrape recursivo de 140
  cadenas** en vez de los **120** términos sellados. **Dio los mismos 4 choques por casualidad, y
  coincidir no valida el método.** Rehecha leyendo `CAPAS` por `ast` con aserción 128 − 8 = 120.
- **`113-D2`** 🔴 **el sobre violó su propia obligación 133**: selló la cota de `113-P1a` como
  **recuento absoluto** y, en el mismo sobre, **una regla que encoge el denominador**. Convertida y
  declarada (6/12 = 0,50 ⇒ ≥ 4 de 8); **se comprobó que la conversión no cambia el veredicto.**
- **`113-D3`** `COPYING.LESSER` fuera del barrido ⇒ `GPL-3.0` publicado donde es `LGPL-3.0`.
  **Dirección RESTRICTIVA.**
- **`113-D4`** `MIT No Attribution` clasificado `MIT` ⇒ es `MIT-0`. **Dirección RESTRICTIVA, y la
  API acertó: PRIMER caso en esta KB en que el campo `license` gana al lector de fichero.**
- **`113-D5`** el instrumento de recall marcó `opentravel-data/opentraveldata` como muerto —y lo
  está— **pero `intel/trends.md:12991` y `:13351` ya lo registraban.** Se anota como
  **confirmación independiente, no como descubrimiento**, y es la única validación que ese
  instrumento ha recibido.
- 🔴 **Heredado, arreglado sin cobrarlo:** `pasada112_puerta.py` escribía en
  `pasada111_puerta.json`, pisando el artefacto anterior. La puerta de la 113 escribe en el suyo.

## 7. ✅ El puntero regional, publicado POR CONSTRUCCIÓN (arreglo de `112-M1`)

El puntero heredado de la 112 (**562 · 4319 · 8981 · 13164 · 17780**) dio **desfase 0 en las
cinco**. La racha honesta vuelve a **13**, tras la refutación que la 112 se hizo a sí misma.
**Y esta pasada no lo afirma, lo construye:** marcador de una línea → append → medir sobre el
fichero releído → sustituir por una línea de **igual recuento** → **volver a medir**. Los dos
números impresos coinciden (**562 · 4361 · 9077 · 13297 · 17959**) **o el instrumento aborta**.

## 8. Fuentes y límites del entorno, declarados

**FUNCIONA:** `gh api search/repositories` (`total_count`, `stargazers_count`, `license.spdx_id`,
`pushed_at`), `raw.githubusercontent.com` (200), `git ls-remote`, `WebSearch` (las 8 obligadas).
🔴 **`curl -sI` sigue siendo 403: vigésima primera pasada** — se usa `-s -w '%{http_code}'`.
🔴 **`gmilano/travel-kb` necesitó `add_repo(access:push)` antes del push: presupuestar ese paso.**
🔴 **NO RESUELVEN:** `www.phocuswright.com` (**quinta** pasada, fuente de 5 de las 10 cifras de
adopción de `intel/market.md`), `*.europa.eu` (**décima**), `camara.leg.br`, `senado.leg.br`.

## 9. 🔴 Tokens inutilizables que esta pasada añade

- **Un recuento absoluto como cota junto a una regla que encoge el denominador** (`113-D2`).
- **Un scrape recursivo de un JSON como si fuera un vocabulario** (`113-D1`), y **coincidir con la
  versión correcta como prueba de que el método vale**.
- **`in:name` como arreglo del recall** — 0 de 25, medido.
- **Una lista de 22 nombres de concesión como barrido «completo»** (`113-D3`).
- **«El fichero es la verdad y la API es aserción de tercero»** como lectura de `Patrón 166`
  (`113-D4`): son dos canales con fallos **complementarios**.
- **Un umbral de `total_count` ajustado en muestra como si fuera un predictor** — declarado
  post-hoc y NO cobrado, precisamente para que la 114 no lo herede como hecho.
- **Precisión sin recall como medida de si un estrato existe** (`Patrón 185`).
