# Marcador — pasada 145 (`travel`) — 2026-12-31

**Sobre sellado:** `dac88d2`, committeado **antes de la primera sonda y de la primera búsqueda**.
**No anotado:** `git diff dac88d2 -- compose/predictions_pasada145.md` = **vacío**, verificado antes y
después del commit de contenido (`b7c65c3`).

## SCORECARD: 3 ACIERTO – 3 REFUTADA

| cota | sellado | medido | zona | veredicto |
|---|---|---|---|---|
| `145-P1` | par `(160, 206)` | **`(160, 205)`** | ACIERTO sólo ese par | 🔴 **REFUTADA** |
| `145-P2` | `2` celdas caen | **`0`** | ACIERTO `[0,5]` | ✅ **ACIERTO** |
| `145-P3` | `9` líneas | **`26`** | ACIERTO `[4,18]` | 🔴 **REFUTADA** |
| `145-P4` | `5` de `5` | **`4`** | ACIERTO `[4,5]` | ✅ **ACIERTO** |
| `145-P5` | `103` de `103` | **`103`** | ACIERTO `[95,103]` | ✅ **ACIERTO** |
| `145-P6` | regional `0` **y** global `≥1` | regional **`0`** ✅ · global **`0`** 🔴 | ACIERTO = ambas | 🔴 **REFUTADA** |

🔑 **Y como en la 144, el 3–3 es un resultado mejor de lo que parece, porque el valor está entero en
las refutaciones.** Los tres ACIERTO eran trabajo de entregable con el resultado casi dado
(`P4` y `P5`) o un bar tan ancho que no podía fallar (`P2`). **Las tres REFUTADA son las que cambian lo
que esta KB puede afirmar.**

---

## `145-P1` — REFUTADA, y el modo de fallo es el hallazgo

Sellado: el re-run de `pertenencia144.py` **verbatim** imprime `(160 slugs, 206 celdas)`, confirmando el
artefacto y refutando la prosa. **Medido: `(160, 205)`.**

| origen | slugs | celdas |
|---|---|---|
| prosa de la 144, en 4 sitios (`agents/top.md:9886`, `:9944`, `:9949`, `repos/foundations.md:10511`) | **161** | **200** |
| artefacto `pertenencia144.json` | **160** | **206** |
| re-run verbatim contra `HEAD` | **160** | **205** |

**REFUTADA por una celda**, y la celda está explicada: la 144 retiró una celda de
`verticals/solutions.md` **después** de escribir su artefacto. 🔑 **Lo que la cota buscaba lo encontró
igualmente, y es más grande que su propio bar: el instrumento es reproducible —160 slugs las dos
veces— y la prosa no lo es. El `161` y el `200` no los imprimió nada.** La nominación 1 de la 144,
con tres medallas, mandaba **re-dividir toda la KB por ese par**.

**Obligación sellada, cumplida (no se puntúa):** apariciones en contexto de ausencia en los ocho
ficheros — `238`: **23** · `300`: **13** · `161`: **7** · `200`: **26** · **`160`: 0 · `205`: 0 ·
`206`: 0**. 🔑 **Los tres números que sí midió un instrumento aparecen cero veces en los entregables.**
Par canónico que esta pasada deja: **ninguno de los siete** — ver `145-P1`/`Receta P145-1`, el
denominador pasa a ser **`286`** por `Patrón 311`.

## `145-P2` — ACIERTO en 0, y confirma que la nominación no tocaba nada

Sellado `2`, ACIERTO `[0,5]`, **medido `0`**. Añadir `(?!\s+(de\s+patente|de\s+marca))` al lookahead de
`AUS` **no hace caer ninguna de las celdas de la población**, y la figura `sin licencia de patente|marca`
aparece **0 veces en los ocho ficheros**.

🔴 **Era el prerrequisito declarado de la nominación 1** —*«re-dividir con una regex rota sólo mueve el
error de sitio»*— **y la regex no estaba rota por ahí.** Estaba rota **por el otro lado**: por
`sin ARCHIVO de licencia`, que `SIN LICENCIA\b` no ve, y que la 144 no miró (`145-D2`).
🔑 **Un ACIERTO que confirma que el trabajo pedido era innecesario es un resultado útil y no es un buen
resultado: el bar se cumplió sin explicar nada.** Es exactamente `89-P1` de `retail`, y la lección es la
misma — **la obligación de publicar el residuo desglosado valía más que la cota.**

## `145-P3` — REFUTADA en 26

Sellado `9`, ACIERTO `[4,18]`, **medido `26`** líneas en **6 ficheros**. **Hay más cifras publicadas
sobre el denominador inflado de las que el sobre previó**, por un factor de casi tres.
🔴 **Obligación sellada, respetada: NO se re-escribieron.** La lista está en
`compose/code/p145-denominador/denominador145.json` → `lineas_145_P3`, y la re-división se publica al
lado, en `intel/trends.md`. **Re-escribir una cifra histórica borra la prueba de que estuvo mal**, que
es el hallazgo estrella de la 144 (`144-P2`: de 19 celdas que la 143 mandó retirar, **18 eran el acta de
una corrección ya hecha**).

## `145-P4` — ACIERTO en 4 de 5

Sellado `5 de 5`, ACIERTO `[4,5]`, **medido `4`**, en el borde de la zona.
🔴 **`agents/top.md:8090` no se partió y es un hallazgo contra `Receta P144-1`:** su segundo slug es una
**referencia cruzada**, no un componente. **Partirla habría inventado una fila** (`145-D7`,
`Receta P145-2`).

**Controles mecánicos, impresos antes de escribir:** `|` del separador de cada tabla comprobado contra
la fila vieja y las dos nuevas (4/4, 6/6, 5/5, 4/4); líneas después:
`repos/foundations.md` **10.544 → 10.545 (+1)** y `verticals/solutions.md` **6.367 → 6.370 (+3)** —
**exactamente los repositorios separados**.

**Obligación sellada, cumplida:** `jvde-github/AIS-Catcher-PLUGINS` sondeado **por primera vez en 145
pasadas** — **vivo, rama `main`, 0 de 32 rutas**. ✅ La afirmación que esta KB publicaba sin prueba
resulta **cierta**. 🔑 **La celda no estaba mal, estaba SIN RESPALDO — y una afirmación correcta sin
medición se parece exactamente a una incorrecta sin medición hasta que alguien mide.**

## `145-P5` — ACIERTO en 103 de 103

Sellado `103 de 103`, ACIERTO `[95,103]`, **medido `103`**, **0 fallidas**, columnas comprobadas fila a
fila y **el número de líneas de los tres ficheros idéntico antes y después**.

🔴 **Y la corrección que hizo falta en el camino, `145-D4`, que es un defecto PROPIO:** la lista `OBLIG`
sellada por la 144 mete **`OpenStreetMap` entre las familias de licencia**. No lo es — **es una fuente
de datos**. **La primera corrida escribió «esta licencia obliga en el producto» en 103 filas antes de
que nadie leyera la salida**; el contador decía `103 de 103, 0 fallidas` **y era cierto**. Deshechas y
re-escritas las 103 con control `deshacer(anotar(x)) == x` impreso antes de tocar nada:
**97 `⚖️ Obligación de producto` + 6 `⚖️ Obligación sobre el DATO (no sobre esta licencia)`**.
⇒ `Patrón 312`. 🔑 **El contador no detecta un texto falso. Sólo lo detecta leer el texto.**

## `145-P6` — REFUTADA, y es la primera vez que pasa

Sellado: regional `0` **y** global `≥ 1`. **Medido: regional `0` ✅, global `0` 🔴.**
Los cinco candidatos de las consultas globales —`Trunks820/Yuntu`, `Danceiny/gotry`,
`RajveerSingh-24/ai_travel_agent`, `pydevcasts/travelai`, `tourgeek/tourgeek`— **ya estaban publicados
en esta KB**; el resto eran agentes generalistas (OpenClaw, Hermes, OpenHands, browser-use, LangChain,
CrewAI) que **no son de travel** y que la obligación sellada excluye explícitamente.

🔑 **Primera pasada en que las dos mitades del canal obligado salen a cero a la vez.** Y lo que sí
devolvió repositorios fue **el censo de ruido en portugués: cuatro, verificados leyendo su fichero**
(uno promovido, tres publicados con sus 4–12★ delante y sin promover). ⇒ **el canal obligado no mide el
mercado, mide el inglés** — `Receta P145-3`, que es la pasada 103 repetida en otro idioma.

---

## Defectos de esta pasada

| id | qué | consecuencia |
|---|---|---|
| **`145-D1`** | la **puerta**: `144-P1` aplica R2∧R3 dentro de `AUS_142` | `Patrón 310`. La población era una intersección |
| **`145-D2`** | los dos vocabularios **no se contienen**: 291 / 227, ∩ 205, ∪ 313 | las 86 «no afirman ausencia» **la afirman las 86** |
| **`145-D3`** | las refs `fichero:línea` de la 144 **corridas por las inserciones de esta pasada** | las 103 filas se re-derivaron contra `HEAD` |
| **`145-D4`** | 🔑 **propio**: `OpenStreetMap` como familia de licencia, en 103 filas | `Patrón 312`. Atrapado leyendo la salida, no el contador |
| **`145-D5`** | 🔑 **el más valioso para la flota**: re-correr un instrumento **sobrescribió su artefacto** | `Patrón 313`. La verificación destruía su propia prueba |
| **`145-D6`** | `no leído` dentro de un vocabulario de «ausencia»: **32 celdas** | `Patrón 311`. Trabajo propio contado como defecto ajeno |
| **`145-D7`** | `Receta P144-1` mandó partir una fila **que no era un par** | `Receta P145-2`: marcar el sujeto, no partir |
| **`145-D8`** | el barrido no miró la **rama por defecto real** (`develop`) | un cero sin rama es indistinguible de una ausencia |
| **`145-D9`** | **dos contadores independientes** de «saturación regional» | no se re-numera ninguno; queda dicho |

## Huecos

- **`145-G1`** — la población iberoamericana **no se puede construir con una aguja de palabra clave**
  (`turismo` = 30/30 Gran Turismo; `viagem` = techo 26★). **Hay que construirla por idioma del `owner`
  y de la descripción sobre lo ya publicado.** Nominación 2 de la 146.
- **`144-G1` SIGUE ABIERTO**, segunda pasada: el reparto regional de la obligación de producto **no se
  puede medir** porque 99 de las 103 filas no traen columna de región y el `region:` vive en el
  frontmatter. **El vocabulario cerrado de cinco valores se respetó: no se inventó un `region:` por
  sección.**

## Patrones y recetas numerados

**Antes de numerar se midió si el canal ya estaba publicado** (`Patrón 300`, heredado de la 143):
`grep -hoE '^## Patrón [0-9]+'` sobre `compose/patterns.md` daba **máximo 309**; `## Receta` daba
máximo **`P144-3`**.

`Patrón 310` (no filtrar una re-enumeración con el vocabulario que reemplaza) ·
`Patrón 311` (`AUSENCIA` ≠ `SIN MEDIR`) ·
`Patrón 312` (una fuente de datos no es una familia de licencia) ·
`Patrón 313` (un instrumento que escribe su artefacto no se re-corre para verificarlo) ·
`Receta P145-1` (el denominador es `286`) ·
`Receta P145-2` (la fila ambigua se marca, no se parte) ·
`Receta P145-3` (el canal obligado mide el inglés).

## Instrumentos de esta pasada

Todos en `compose/code/p145-denominador/`, con sus `.json`:
`denominador145.py` (6/6 controles) · `puerta145.py` (3/4 — **el control que falló es el que encontró
`145-D2`**) · `vocabulario145.py` (8/8) · `parte145.py` · `obligacion145.py` (5/5) ·
`obligacion145b.py` (5/5, la corrección de `145-D4`) · `sonda145.sh` (11 repos × 16 grafías × 2 ramas) ·
`ruido145.sh` (censo #84–#85) · `insercion145.py` · `bloques/` (los ocho bloques publicados).

🔑 **El control que falla es más barato que el hallazgo que no se busca.** `puerta145.py` imprimió
**3/4** y ese 1 que faltaba —*«se esperaba que las dos regex vieran `sin archivo de licencia`»*— es el
hilo del que cuelga el hallazgo estrella de la pasada.

## Unidad y continuidad

**Unidad cerrada en `pasada 145`.** Serie de ruido: **`#84–#85`**, publicada desde la **continuidad con
la 144 (`#83`)**. 🔴 **No desde el máximo del fichero, que es `#245` y es la numeración abandonada de
las pasadas 76–77 publicada en la misma forma tipográfica (`obligación 124`), ni desde el campo de
flota, que sigue diciendo `23`. Tres fuentes, tres respuestas; la correcta es la cuarta.**
**Nueva cabeza: `#85`.**
