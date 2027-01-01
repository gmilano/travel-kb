# Cuaderno de puntuación — pasada 174 (`travel`) — 2027-01-01

Commit propio, **posterior** al de contenido. El sobre (`predictions_pasada174.md`) **no se tocó**:
verificado con `git diff HEAD -- compose/predictions_pasada174.md` = **vacío**.

## Resultado: **4 ACIERTO / 2 REFUTADA**

| Id | Cota sellada | Medido | Veredicto |
|---|---|---|---|
| `174-P1` | ≥ 2 huecos declarados que la KB contradice en otra línea | **2**, con fichero y línea en los dos lados | ✅ **ACIERTO** |
| `174-P2` | ≥ 81,1 % de las líneas enfermas repuntadas con marca | **2 de 96 (2,1 %)** — el resto **no debía tocarse** | 🔴 **REFUTADA** |
| `174-P3` | ≥ 1 recuento publicado inflado por sus propias anotaciones | el **148** no es reproducible por el método que lo cita | ✅ **ACIERTO** |
| `174-P4` | ≥ 1 «renombre» que el hash del cuerpo refute | **1 de 5** (`Huxley → Huxley2`) | ✅ **ACIERTO** ⚠️ con reparo |
| `174-P5` | Wilson 95 % que **no** contenga el 26,9 % | **[20,9 %, 47,0 %]** — lo contiene | 🔴 **REFUTADA** |
| `174-P6` | 0 repositorios nuevos publicables | **0 de 16** | ✅ **ACIERTO** |

🔑 **4 de 6 no es lo que paga esta pasada.** Lo que paga es **`174-P2`**, la refutada: la cota venía de
una nominación de la 173, estaba bien formada, y **cumplirla habría reescrito 77 líneas de hallazgo y
15 líneas sobre un repositorio vivo para arreglar dos filas.** Una cota numérica sobre una población
sin clasificar es una orden de ejecución sin destinatario.

## Reparos de puntuación, dichos en vez de callados

- **`174-P4` se puntúa ACIERTO con el sustantivo corregido.** La cota decía «resulta ser un **FORK**
  con cuerpo distinto». `Huxley2` **no es un fork**: es un **sucesor**. Lo que la cota mide de verdad
  —**cuerpo distinto**— sí se cumple, y el hallazgo es real. **Pero el sustantivo de la cota estaba
  mal elegido y se deja escrito**, para que nadie lea la casilla como si el vocabulario hubiera estado
  bien. Quien discrepe y lo puntúe REFUTADA tiene la medida entera aquí para hacerlo.
- **`174-P5` REFUTADA significa «no se pudo distinguir», no «no había sesgo».** Se declaró en el sobre,
  **antes de mirar**, que con n = 60 la semiamplitud sería ≈ ±11 pp y que la cota sólo podía acertar si
  la proporción real estaba lejos del 26,9 %. Salió **32,6 %**. **No se re-interpreta a posteriori.**
- **`174-P2` no se rescata convirtiéndola en «2 de 2 recomendaciones».** La cota sellada hablaba de
  líneas enfermas, y de ésas se tocó el 2,1 %. **Cambiar el denominador después de ver el resultado es
  exactamente lo que el sobre existe para impedir.** REFUTADA, y el valor está en el porqué.

## Cuatro defectos propios — tres los imprimió un control antes de tocar el dato

| Id | Defecto | Daño real | Qué lo cazó |
|---|---|---|---|
| **`174-D1`** | El regex `apache/ofbiz([^-]\|-[^f]\|$)` excluía `-framework` pero **admitía `-plugins`** | **15 líneas** sobre un repositorio **VIVO** (199★, push 2026-12-29) contadas como enfermas | Inspeccionar las 26 filas **una a una** en vez de confiar en el recuento |
| **`174-D2`** | `grep -v 'ARCHIVAD'` (sensible) donde el bucle usaba `-vi` | **7 líneas** con `archivad` en minúscula mal clasificadas; el desglose no cuadraba (147−27 ≠ 113) | **Que la aritmética no cerrara.** La misma clase que la 172 |
| **`174-D3`** | El extractor de población admitió **valores con FORMA de slug**: `0/10`, `103/2020`, `lib/refund.ts`, `master/DESCRIPTION`, `BR/DE`, `Node/Express` | **10 de 60 (16,7 %)** de la muestra no son repositorios, **tras DOS endurecimientos del regex** | Leer la muestra antes de medirla |
| **`174-D4`** | 🔑 **El sondeo de pertenencia contó sus propios HTTP 422 como aciertos** (`[ -n "$j" ]` es verdadero para un cuerpo de error) | Imprimió **«60 de 60 encontrados, 0 no encontrados»** donde la verdad es **46** | Un **control de FORMA** sobre `pushed_at` (`^\d{4}-\d{2}-\d{2}T…Z$`). **Nada más lo habría visto** |

🔴 **`174-D4` es `89-D8` de `retail` en otro fichero, y `174-D1` es `89-D7`.** Dos defectos que otra
industria de esta flota ya había comprado, repetidos aquí. **La lección estaba escrita en
`rotation.json` y no se aplicó hasta que el daño se imprimió.**

## Límites de fuente, re-medidos esta pasada

- ✅ **FUNCIONA:** `WebSearch` (las 8 consultas obligadas), `gh api search/repositories`
  (`pushed_at`, `stargazers_count`, `license.spdx_id`, `archived`), `raw.githubusercontent.com` (200),
  `git ls-remote` sobre repos de terceros.
- 🔴 **`curl -sI` sigue devolviendo 403 — 17.ª pasada.** Usar `curl -s -o /dev/null -w '%{http_code}'`.
- 🔴 **`gh api search/repositories` NIEGA repositorios que existen:** 3 de 14 (`all-hands-ai/openhands`,
  `anthonyrodrigues443/checkout-auditor`, `maicen/bim-guard`) viven según `ls-remote`. **Un solo canal
  no basta para declarar ausencia** (lo midió la 169; se reconfirma).
- 🔴 **El campo `license` de la API es una AFIRMACIÓN DE TERCERO:** devolvió `null` para
  `pakagronglb/ai-travel-agent` — correcto aquí — pero **la concesión se sigue leyendo del fichero**.
- **`gmilano/travel-kb` necesitó `add_repo(access:push)` antes del empuje.** Presupuestar ese paso.
- **Dominios oficiales de la UE: siguen sin resolver.** Toda fecha del Reglamento de IA de la UE en
  esta pasada es **de fuente secundaria** y está marcada como tal.

## Tokens inusables que esta pasada añade a la flota

- Una **cota de «arreglar N citas»** sobre una población **sin clasificar**.
- **Frontera de palabra** (`\b`) como forma de excluir un **sufijo con guion**.
- `[ -n "$salida" ]` como prueba de que una llamada de API **tuvo éxito**.
- Un valor con **forma** de `owner/repo` como prueba de que **es** un `owner/repo`.
- La flecha **`→`** como si significara una sola relación (mezcla renombre, escisión y sucesión).
- **«No existe»** sin `grep` previo al propio fichero — y, sobre todo, **cuantificadores absolutos**
  («en todo GitHub», «en ninguna región del mundo») escritos a partir de una sola búsqueda.
