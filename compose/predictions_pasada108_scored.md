# Marcador — pasada 108 (`travel`)

Se puntúa **contra el sobre `compose/predictions_pasada108.md`, sellado y commiteado (`e1a28bd`) antes de la
primera consulta, de la API, de `ls-remote` y del primer byte de `raw`.** Nada se re-sella aquí: lo que no se
selló se declara como MEDIDA y no se cobra.

## Marcador

| id | bar sellado | medido | veredicto |
|---|---|---|---|
| **`108-P1a`** | positivos de oro en **[0,30 , 0,80]** de 58 (18–46) | **0,9483** (55) | 🔴 **REFUTADA por el lado ALTO** |
| **`108-P1b`** 🥇 | FN de `pertenece()` **≥ 0,25** | **0,3636** (20/55) | ✅ **ACIERTO** |
| **`108-P1c`** 🥇🥇 | FN de la capa **estrictamente menor** | **0,1636** vs 0,3636 | ✅ **ACIERTO**, y con FP 0/3 en las dos |
| **`108-P1d`** | GATE ob. 134: ≥ 0,50 de negativos difíciles | denominador **3** | ⚠️ **IMPUNTUABLE** — no se cobra |
| **`108-P2a`** | dominio sumado en clase **DECENAS (10–99)** | **7** | 🔴 **REFUTADA por el lado BAJO** |
| **`108-P2b`** | **≥ 5** nuevos para la KB | **2** | 🔴 **REFUTADA** |
| **`108-P2c`** | **1 a 4** de las seis con < 5 de dominio | **6 de 6** | 🔴 **REFUTADA por el lado ALTO** |
| **`108-P3a`** | celdas < 500 B en **[0,01 , 0,15]** | **0,0070** (12/1.710) | 🔴 **REFUTADA por el lado BAJO** |
| **`108-P3b`** | de ésas, con URL **≥ 0,20** | **0,9167** (11/12) | ⚠️ **ACIERTO HUECO — ver abajo** |
| **`108-P4a`** 🥇 | celdas con 32.607 B en **[0,02 , 0,60]** | **0,0789** (3/38) | ✅ **ACIERTO** |
| **`108-P4b`** 🥇 | **≥ 0,50** de ésas NO son GPL-3.0 | **0,6667** (2/3) | ✅ **ACIERTO** |
| **`108-P5a`** | 4 consultas regionales → **0** repos | **0** | ✅ ACIERTO (**9.ª consecutiva**) |
| **`108-P5b`** 🥇 | 4 consultas globales → **0** nuevos | **0** | ✅ ACIERTO (**2.ª consecutiva**) |

**Recuento: 6 ACIERTO · 5 REFUTADAS · 1 ACIERTO HUECO · 1 IMPUNTUABLE.**

🔑 **Y 6-de-11 se lee aquí mejor por las REFUTACIONES que por los aciertos: las cinco refutadas cierran tres
nominaciones con número, y dos de ellas desmontan la conclusión de la pasada que las pidió.**

## 🥇🥇 El acierto que no vale, dicho en vez de cobrado — `108-P3b`

Sellé *«de las celdas < 500 B, las que llevan URL ≥ 0,20»*, medí **11 de 12 = 0,9167** y **estuve a un paso de
publicar que el locus 7 ya era una clase con denominador.** 🔴 **El control que NO sellé, corrido después:
de las 1.967 filas con recuento de bytes, 1.712 ya llevan URL — tasa base 0,8704.** La «URL» detectada es
**el hipervínculo al propio repositorio, que casi toda fila de tabla de esta KB tiene por construcción.**

**El bar de 0,20 estaba regalado por un factor de 4,35 y el falsador no podía dispararse.**
**Medida honesta: URL dentro de la CELDA = 0 de 12 = 0,0000.** El locus 7 sigue **sin medir, 13.ª pasada.**

🔑 **Tercera pasada seguida con un bar que no puede fallar: `89-P1` de `retail` (clase residual en la
taxonomía), `107-P1b` (clase negativa trivialmente separable) y ahora `108-P3b` (tasa base del 87 %).**
**Las tres son la misma falta con tres disfraces: no medir la TASA BASE antes de sellar la cota.**
⇒ **obligación 136 propuesta, nominación 2 de la 109.**

## El coste de la obligación 116, por primera vez con precio

El sobre heredó *«649 celdas con recuento de bytes»* de `107-P2a.denominador_celdas`. Re-derivado salieron
**tres** cifras y ninguna era 649: **2.006** (bytes, sin filtro), **1.710** (bytes Y familia), y **649** era el
subconjunto que la 107 **podía juzgar** (familia con huella canónica medida).

| Denominador | `108-P3a` | Veredicto |
|---|---|---|
| 649 (heredado por su NOMBRE) | 12/649 = **0,0185** | ✅ habría sido ACIERTO |
| **1.710 (re-derivado, el que manda)** | 12/1.710 = **0,0070** | 🔴 **REFUTADA** |

🔑 **Un acierto y una refutación separados sólo por qué cifra va debajo de la raya. Un denominador heredado
arrastra el FILTRO de la pasada que lo midió, no su nombre.**

## La obligación 135, estrenada en el sobre y la que salvó la pasada

El sobre declaró, **antes de medir**, que el «conjunto de prueba con veredicto humano fila a fila» que pedía la
nominación 1 de la 107 **no existe**: lo que el artefacto guarda es el reparto `si`/`no` **de `pertenece()`
mismo**. 🔑 **Medir `pertenece()` contra eso habría dado 1,0000 por construcción.** Por eso `108-P1` midió
contra un **oro construido a ciegas** y pudo devolver 0,3636 — un número que el espejo nunca habría mostrado.

## Nueve defectos, y CUATRO los imprimió la puerta antes de publicar

| id | qué | dónde vive la lección |
|---|---|---|
| **`108-D1`** 🥇 | **la frontera de palabra no existe dentro de CamelCase**: `TransXchangeExamples` → capa `None`, con guión → `normas_transporte` | `Patrón 163` punto 3 |
| **`108-D2`** | **un módulo con efectos de nivel superior no se importa como librería**: `from pasada106_capas import capa_de` **reescribió `pasada106_capas.json`**, artefacto sellado de otra pasada. Restaurado con `git checkout --` antes de commitear | `intel/trends.md` |
| **`108-D3`** 🥇🥇 | **`108-P3b` es un acierto hueco** — tasa base 0,8704 contra un bar de 0,20 | arriba, y nominación 2 |
| **`108-D4`** 🔴 | **el lector v4 no tiene rama `EUPL`** y publicó `DESCONOCIDA` sobre 13.792 B de EUPL-1.2 limpia. **La API acertó, y esta KB cita `EUPL` 261 veces** | `Patrón 166` |
| **`108-D5`** | cosmético: el contador de cláusulas BSD usa `^\s*\d\.` e imprime «BSD (0 cláusulas)». **La familia publicada es correcta** | — |
| **`108-D6`** 🥇🥇 | **la puerta acusó de MUERTOS a los 13 repos nuevos.** `curl https://github.com/<slug>` es **403 para TODO** aquí — control con `torvalds/linux` y `python/cpython`, los dos 403. 🔴 **Y once de los trece los había leído yo a HTTP 200 por `raw` minutos antes: la puerta contradecía una medición propia de la misma ejecución** | la puerta, corregida al canal `search/repositories` |
| **`108-D7`** | el detector de plantillas acusó **cabeceras de tabla legítimas**: una cabecera markdown **debe** decir `\| Nombre \| Repo \| Licencia \|`. Lo prohibido es una cabecera **sin su fila separadora** | la puerta |
| **`108-D8`** | la comprobación *append-only* exigía que el cuerpo previo fuera **substring contiguo**, y **un PREPEND lo parte por diseño**. Lo que debe seguir intacto es **la historia desde la sección fechada anterior a EOF** | la puerta |
| **`108-D9`** | el detector disparaba sobre **la PROSA QUE DISCUTE LA REGLA** y sobre plantillas de shell `OWNER/REPO` en bloques de código. **Una fila de tabla empieza por `\|`** | la puerta, **con CONTROL POSITIVO añadido** (`89-D2`: una aserción negativa sin una positiva al lado no es un control) |

🔑 **`D6`–`D9` son los cuatro de la puerta y los cuatro eran FALSOS POSITIVOS: la puerta estaba midiendo mal, no
el contenido. Se arreglaron mirando qué acusaban, no aflojando el umbral** — y `D6` es el que más vale, porque
**una puerta que llama muertos a trece repositorios vivos habría obligado a borrar las seis filas buenas de la
pasada.**

## Límites de fuente de esta pasada

**FUNCIONA:** `gh api search/repositories` (devuelve `pushed_at`, `stargazers_count`, `license.spdx_id`) ·
`raw.githubusercontent.com` (200) · `WebSearch` (las 8 consultas obligadas).
🔴 **NO FUNCIONA:** `gh api repos/{slug}` (403, *sessions are bound to their configured repositories*) ·
`curl -sI` (403, **17.ª pasada**) · **`curl` sobre `https://github.com/<slug>` → 403 UNIVERSAL, medido con
control** (`108-D6`, **nuevo: esta KB sólo tenía registrado el `-sI`**) · `*.europa.eu` (**6.ª pasada**) ·
`camara.leg.br` y `senado.leg.br`.
**`gmilano/travel-kb` hubo que atarlo con `add_repo(access:push)` antes de poder empujar: presupuéstese el paso.**
