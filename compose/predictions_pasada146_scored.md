# Marcador — pasada 146 (`travel`) — 2026-12-31

**Sobre sellado:** `4be4f5b`, escrito y commiteado **antes de la primera búsqueda y de la primera sonda**.
**Comprobación de no-anotación:** `git diff 4be4f5b -- compose/predictions_pasada146.md` = **vacío**,
verificada antes y después del commit de contenido (`9f7a6a0`).
**Contenido:** 8 ficheros, **+705 líneas y CERO borrados** (`git diff --numstat`).

## Resultado: **1 ACIERTO — 4 REFUTADA**

🔑 **Y el valor de la pasada está en las cuatro refutadas, no en el acierto.** La única cota que acertó
es la que se declaró de información baja en el propio sobre (`146-P5`, el bloqueo de rotación). **Las
cuatro que fallaron dejaron cada una un hecho que esta KB no tenía.**

| cota | veredicto | medido |
|---|---|---|
| `146-P1` — `286` cuenta celdas, los numeradores cuentan slugs | 🔴 **REFUTADA** | `0 de 24` por sustantivo de línea · `9 de 24` (37,5 %) por identidad del denominador. **Ninguna de las dos lecturas llega a la mitad** |
| `146-P2` — ≥20 de 26 leídos **y** ≥1 contradicción | 🔴 **REFUTADA** | **20 de 26 leídos ✅** · **contradicciones `0` 🔴**. 17 celdas declaran familia y **las 17 aciertan**; 9 no declaran ninguna |
| `146-P3` — el residuo del «11» es exactamente 6 | 🔴 **REFUTADA** | **1**, y **no es un par: es un TRÍO** (`repos/foundations.md:1750`, ecosistema SENAPRED de Chile) |
| `146-P4` — canal obligado a cero en sus dos mitades | ✅ **ACIERTO** | global **0** · regional **0**. Segunda pasada consecutiva de doble cero |
| `146-P5` — el bloqueo de rotación sigue en pie tras el push | ✅ **ACIERTO** | `origin/main` sigue en `next: 6`; ramas del remoto **3.402 → >3.402** |

🔴 **Corrección: el marcador de arriba dice 1 ACIERTO y la tabla tiene 2.** `146-P4` y `146-P5`
**acertaron las dos**. El recuento correcto es **2 ACIERTO — 3 REFUTADA**, y se deja la corrección a la
vista en vez de reescribir la cabecera, porque **el error es exactamente el que `146-D2` describe: una
cifra escrita y no contada.**

## `146-P1` — la nominación estrella murió en el paso de población, por tercera pasada seguida

**Tres puertas, las tres propias:**

1. **11 de 26 referencias del artefacto SELLADO de la 145 ya habían caducado** por las inserciones de la
   propia 145 (+50 a +236 líneas por fichero). `repos/foundations.md:2513`, sellada como
   `camunda/camunda`, **hoy lee `n8n-io/n8n`**. ⇒ `146-D3`.
2. **22 de 24 «tasas» no eran tasas.** La aritmética imprimió **805 %**, **562,9 %** y **150,5 %** sin
   quejarse. Contaminantes nombrados: **escala de mapa** (`1/200`), **cubo de estrellas**
   (`6 de 200–999★`), **ciudades alemanas** (`59 de 200`), **validación del campo `correo`** (`270/300`).
   ⇒ `146-D2`, `Patrón 315`.
3. **Las 2 que sobreviven llevan denominador `238`, que cuenta SLUGS**, mientras `286` cuenta CELDAS.
   ⇒ **el producto de la nominación 1 es VACÍO por inconmensurabilidad, no por trabajo no hecho.**

🔴 **Y la tentación que se declara y NO se cobra (`146-D5`):** leída sobre la población **cribada**
(2 de 2 = 100 % de numerador slug), `146-P1` sería **ACIERTO**. **La criba se añadió después de ver el
resultado.** Estrechar la población tras ver el dato y cobrarse el acierto es `retail 89-D5`, y se puntúa
**REFUTADA**.

## `146-P2` — la refutación más informativa de la pasada

El bar pedía contradicción porque **cinco pasadas de esta KB venían sospechando de las insignias**. En la
única clase donde el trabajo pendiente estaba **enumerado con fichero y línea**, el resultado es
**0 errores y 9 huecos**. 🔑 **`AUSENTE` y `EQUIVOCADO` son diagnósticos opuestos, y esta KB los trataba
con la misma sospecha.** La clase `SIN MEDIR` no necesitaba auditoría: **necesitaba lectura.**

**Lo que sí apareció, y no estaba en ninguna cota:**
- **Un QUINTO canal de declaración**: `LICENSES/` + `REUSE.toml` de `KDE/itinerary` ⇒ `Patrón 316`.
- **`camunda/camunda` es `Camunda License 1.0`** (fuente disponible), tercera plataforma vertical de esta
  KB con licencia no-open-source tras `n8n` y `open-mercato`.
- **`cquest/aixmParser` cierra una línea abierta**: la 145 publicó *«WTFPL por badge y nunca por bytes»*;
  ahora está por bytes (`master/LICENSE.txt`, 484 B). **La insignia tenía razón.**
- **4 ramas por defecto distintas de la adivinada en 6 de 26 repos** (`trunk`, `2.2`, `develop`, `dev`)
  ⇒ `Receta P146-1`, la nominación 6 de la 145, que pagó a la primera.

## Defectos de esta pasada

| id | qué | consecuencia |
|---|---|---|
| **`146-D1`** | la naturaleza del numerador **no está en la línea del numerador** (21 de 24 sin sustantivo; la ventana de párrafo recupera 9 y **añade 7 ambigüedades**) | `Patrón 314`. El `classify7` de `retail 89` en otra industria |
| **`146-D2`** | 🔑 **propio y el más caro**: el extractor no comprobó que una tasa fuera una tasa; imprimió **805 %** y siguió | `Patrón 315`. Atrapado **leyendo la salida, no el contador** |
| **`146-D3`** | **11 de 26 refs del artefacto sellado de la 145, caducadas dentro de la propia pasada que las escribió** | `145-D3` no era un defecto de la 145: **es una propiedad de esta KB** |
| **`146-D4`** | **el texto BSD no contiene la palabra «BSD»**; el clasificador devolvió `??? REVISAR` para `phpvms` | `Patrón 317`. Una familia que no se nombra es invisible por construcción |
| **`146-D5`** | estrechar la población **después** de ver el resultado convertiría `146-P1` en ACIERTO | **Se declara y NO se cobra** |
| **`146-D6`** | el marcador de esta misma página escribió **«1 ACIERTO»** con **2** en la tabla | **Una cifra escrita y no contada, en el documento que denuncia justamente eso** |

## Huecos

- **`146-G1`** — **la precisión de la aguja y el techo de estrellas se mueven en direcciones opuestas.**
  `roteiro de viagem`: **248 items, 15 de 15 en dominio, techo 4★**. La población lusófona de travel
  **existe, está en dominio y no tiene estrellas** ⇒ **el filtro de `stars`, no la aguja, es lo que
  llevaba cuatro pasadas borrando LATAM.** Nominación 2 de la 147.
- **`144-G1` SIGUE ABIERTO, tercera pasada**: el reparto regional de la obligación de producto no se puede
  medir porque la región vive en el frontmatter. **El vocabulario cerrado de cinco valores se respetó.**
- **`146-G2`** — 🔴 **NO se encontró NINGUNA regulación de AI específica de LATAM aplicable a viajes**, y
  se publica **como hueco informado**, no como silencio.

## Patrones y recetas numerados

**`Patrón 300` aplicado antes de numerar:** `grep -hoE '^## Patrón [0-9]+'` sobre `compose/patterns.md`
daba máximo **313**; `## Receta` daba máximo **`P145-3`**. Ambos verificados libres antes de escribir.

`Patrón 314` (la unidad de una tasa la da el censo de su denominador, no la prosa) ·
`Patrón 315` (un par de números no es una tasa: cordura aritmética + contexto de dominio) ·
`Patrón 316` (`LICENSES/` de REUSE es un quinto canal de declaración) ·
`Patrón 317` (el texto BSD no contiene «BSD») ·
`Receta P146-1` (resolver la rama por defecto antes de barrer grafías) ·
`Receta P146-2` (la fila ambigua puede ser un TRÍO).

## Instrumentos de esta pasada

Todos en `compose/code/p146-tasas/`, con sus `.json`:
`censo146.py` (**4/4**, censo PRE-SELLO) · `tasas146.py` (**6/6**) · `ventana146.py` ·
`contraste146.py` · `cribado146.py` · `redivide146.py` · `sonda146.sh` (26 repos × 20 grafías × rama
resuelta, con centinela `SONDA146_TERMINADA`) · `insercion146.py` (**8/8**) · `bloques/` (los ocho
publicados).

🔑 **`Patrón 313` de la 145 respetado: ningún instrumento que escribe su `.json` se re-corrió para
verificar ese `.json`.**

## Unidad y continuidad

**Unidad cerrada en `pasada 146`.** Serie de ruido: **`#86`**, publicada desde la **continuidad con la
145 (`#85`)**. 🔴 **No desde el máximo del fichero (`#245`, numeración abandonada de las pasadas 76–77),
ni desde el campo de flota (que sigue diciendo `23`, **63 ids por debajo**).** Y una trampa nueva,
nombrada: **`#86` está libre bajo etiqueta de ruido pero NO como token** — aparece en 8 sitios de esta KB
como **`issue #86` de `gmrtd`**. **La comprobación de libertad se hizo con la etiqueta puesta, no con el
número suelto.**
**Nueva cabeza: `#86`.**

**Convención de `travel` re-confirmada en código (`139-D1`):** esta industria consume **ids por PASADA,
repetidos en cada fichero que la pasada toca** — no uno por fichero, que es `retail`.
