# Marcador — pasada 128 (`travel`)

**Sobre sellado en `71e06d1`, antes de la primera búsqueda. No anotado** (se verifica con
`git diff 71e06d1 -- compose/predictions_pasada128.md` = vacío).

## Marcador: 7 ACIERTO / 0 REFUTADA — y eso NO es un buen marcador

| Cota | Bar sellado | Medido | Veredicto |
|---|---|---|---|
| `128-P1` | exactamente **0 y 0** | **0 y 0** | ✅ **ACIERTO, y vacío** (`128-D7`) |
| `128-P1b` | **≥ 1 de 4** controles falla | **1 de 10**, y es el **`CC0-1.0`** | ✅ **ACIERTO nominativo** |
| `128-P2` | **≥ 5** nombran extracto **y ≤ 2** su licencia | **7** y **1** | ✅ ACIERTO |
| `128-P3` | **≥ 4 de 6** por falso positivo | **6 de 6** | ✅ **ACIERTO por la causa nombrada** |
| `128-P4` | **≥ 2 de 4** huecos cerrados | **4 de 4** | ✅ ACIERTO (bar generoso) |
| `128-P5` | **0** repos nuevos (CONTROL) | **0** | ✅ ACIERTO — **no cuenta** |
| `128-P6` | alcanzar el primario **o** declararlo con código | **403 `connect_rejected` ×3 + `ENOTFOUND`** | ✅ ACIERTO |
| `128-P7` | **≥ 2** filas nuevas | **3** | ✅ ACIERTO |

🔑 **Siete de siete no mide el mundo: mide los bares.** `128-P1` **no podía fallar** —*«un control
positivo no muta al instrumento»* es casi una tautología—, `128-P4` pedía 2 y dio 4, `128-P7` pedía 2
y dio 3. **El único bar que podía caer de cualquier lado fue `128-P1b`**, y de él salió todo.

🔴 **Y lo que más valió no estaba en ningún bar.** El sobre preguntó *«¿falla algún control
positivo?»*. **Nunca preguntó «¿a cuántas filas PUBLICADAS les afecta?» — y la respuesta era 21 de
33.** El censo que precedió al sello nombró la condición (`E4` ausente, patrón jamás disparado) y el
bar siguiente la midió **sólo sobre 4 textos canónicos**, no sobre la KB. ⇒ `Patrón 249`.
**Misma forma que `retail/89-P1`: el valor salió del cubo que el bar permitía ignorar.**

## Lo que esta pasada deja medido

- **`128-M1` (precondición, antes del sello):** 34 cuerpos leídos, **0 fallos de red**. Estilos
  representados **3 de 4**; **E4 ausente**; **6 filas multiverbo**. Declarado, no predicho.
- **Controles positivos:** **10 textos canónicos de `spdx/license-list-data`** (MIT, ISC, BSD-3,
  Apache-2.0, MPL-2.0, GPL-3.0, AGPL-3.0, LGPL-3.0, Unlicense, CC0-1.0). **v3 falla 1 · v4 falla 0.**
- **Diferencial v3→v4 sobre el corpus de 34: 0 cambios de veredicto, 6 listas de verbos corregidas.**
  **Es un arreglo de la EXPLICACIÓN, no del veredicto** — y el *por qué* es lo que va en la celda.
- **Barrido de los 33 repos con celda CC0** (6 grafías × 2 ramas): **21 corregidos**, 2 ya correctos,
  **3 de residuo legítimo**, 7 sin fichero. **0 fallos de red.**
- **`128-P2`:** 7 de 8 nombran el extracto, **1** (`valhalla`) nombra la ODbL.
- **Regulación:** 4 de 4 huecos cerrados; **`Reglamento (UE) 2026/1744` confirmado por 9 fuentes**
  (DOUE 24 jul 2026, vigor 27 jul 2026, 36 artículos, anexo XIV nuevo, **y modifica el `2018/1139` de
  aviación civil**). **Corea en vigor 22 ene 2026**, **India 20 feb 2026**, **FTC 6(b) 28 oct 2026**,
  **México con candado constitucional**.

## Siete defectos, y tres son de mi propio instrumental de esta pasada

**`128-D1`** `TERMS AND CONDITIONS\s*$` dispara sobre la **cabecera de sección de la Apache-2.0
canónica** ⇒ **6 de 6** multiverbo. 🔑 **Reencuadra `127-D2`: el verbo sobrante era INEXISTENTE, no de
un tercero; la nominación 3 pedía ORDENAR lo que había que DEPURAR.** ⇒ `Patrón 251`.
**`128-D2`/`b`/`c`** **tres formas del `CC0`**, cada una en el residuo del arreglo anterior:
**0 → 18 → 19 → 21**. 🔑 **Mío y repetido tres veces en una hora: parcheé, y el residuo traía la forma
siguiente.** ⇒ `Patrón 250`.
**`128-D3`** **las anclas que la 127 publicó eran falsas al publicarlas**: dijo
`562/4732/9898/14546` con *«desfase 0, decimotercera pasada consecutiva»*, y `grep` daba
`562/4784/10006/14715` — **la propia 127 insertó y corrió sus tres anclas posteriores.**
🔑 **Un control cuyas coordenadas caducan al ejecutarlo se publicó como reproducible.** Corregido en
`pasada128_insercion.py` **insertando DE ABAJO ARRIBA**.
**`128-D4`** **prosa de README como concesión** (`yealexchen/flyai`, MIT declarado dos veces, sin
fichero en 5 grafías, **primer resultado de la consulta obligada**).
**`128-D5`** **`git ls-remote` pidiendo credenciales no es un 403 ni un problema de permisos** — es
como falla aquí un repo inexistente (`pydevcasts/travelai`: `raw` 404 + `search` 422).
**`128-D6`** `7.047 B` (19 veces) y `7.048 B` (38 veces) **para el mismo cuerpo canónico** en celdas
ya publicadas; discriminante: **el salto de línea final**. **Familia de `127-D8`, sin resolver.**
**`128-D7`** 🔑 **el defecto del SOBRE, y es mío: un bar que no podía perder.** `128-P1` midió **0 y
0** y **no enseñó nada**. **Gastó una cota e infló el marcador.**

🔑 **`D1`, `D2x` y `D7` son la misma ley que `Patrón 244` dejó escrita en la 126 y que la 127 cometió
tres veces: la unidad —de patrón, de forma, de bar— decide el número. Cuarta pasada seguida.**

## `127-D8`, RESUELTO de paso y con el discriminante en la mano

Los dos controles de higiene volvieron a discrepar: `git diff --numstat` dijo **1 borrado** en
`intel/market.md` y el test de multiplicidad de líneas dijo **0**. **Los dos tienen razón y el
discriminante es el mismo que la 127 identificó: el fichero no terminaba en salto de línea.**
`git diff` lo muestra literalmente (`\ No newline at end of file`) y cuenta `-1/+1` **sobre una línea
cuyo contenido es idéntico**. ✅ **Cero contenido perdido en los ocho ficheros (+825 líneas).**
🔑 **El test correcto es el de multiplicidad, no `--numstat`, y menos aún «el fichero creció».**

## Límites de fuente medidos esta pasada

- ✅ **FUNCIONA:** `git ls-remote --heads` (existencia y ramas) · `raw.githubusercontent.com`
  (**único canal para LEER la concesión** — **0 fallos en 5 barridos, 80+ cuerpos**) ·
  🥇 **`spdx/license-list-data` (NUEVO: la publicación canónica de los textos de licencia. 10 de 10
  servidos. Un control positivo tomado de un repo cualquiera mide el repo; tomado de SPDX mide la
  LICENCIA)** · `WebSearch` (las 8 obligadas **+ 5 calibradas país por país**).
- 🔴 **`gh api search/repositories` devuelve HTTP 422** (*«the listed users and repositories cannot be
  searched»*) **en repos que `ls-remote` y `raw` SÍ sirven** (`yealexchen/flyai`). **Un 422 del índice
  de búsqueda no es inexistencia** — pariente de la firma de renombrado que `retail` midió.
- 🔴 `curl` contra `github.com`: **403 en HEAD y en GET — decimoctava pasada.**
- 🔴 **`eur-lex.europa.eu`, `data.europa.eu`, `digital-strategy.ec.europa.eu`: `403
  connect_rejected` en el proxy de agente; `WebFetch`: `ENOTFOUND`.** 🔑 **El bloqueo es de la
  política de red de ESTA SESIÓN, no una propiedad de la UE** — corrección a 34 pasadas de
  «inalcanzable» sin código.
- **El campo `license` de la API acertó 3 de 3** y **sigue sin ser instrumento**: las pasadas 125 y
  126 lo midieron devolviendo `NOASSERTION` sobre una LGPL. **Se lee el fichero.**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)`** — **sexta pasada consecutiva**; hacerlo al
  principio sigue siendo lo correcto.

## Higiene

**Cero borrados de contenido en los ocho ficheros (+825 líneas)**, probado con el test de
multiplicidad de líneas (0 perdidas de 27.560 en `intel/market.md`) y **no** con `--numstat`
(ver arriba). **Anclas MEDIDAS inmediatamente antes de escribir y no heredadas** (`128-D3`):
trending en **17** y **16**; market en **562 / 4784 / 10006 / 14715**, `## Opportunities by region`
en **560**, `## Posicionamiento Globant` en **19927**; **`### Global` sigue sin existir**
(`grep -c = 0`). **Inserción de market DE ABAJO ARRIBA**, para que ninguna corra el ancla siguiente.
Serie de ruido **#68** desde `max(campo 23, máximo local LEÍDO 67) + 1` — **el campo va 44 ids por
debajo, decimocuarta pasada.** Patrones **249, 250, 251**; recetas **P128-1..3**.
Ids: **`128-Pn` / `128-Dn` / `128-Mn`**. **`travel` no tiene `Makefile`.**

## Tokens inutilizables que esta pasada añade

Un corpus de validación como prueba sobre una familia que **no contiene** · un patrón por familia como
patrón por **forma** · un verbo de más como prueba de **agregación** · *«ordenar por autoridad»* una
lista que había que **depurar** · las **anclas de la pasada anterior** como anclas de ésta · una
coordenada **pre-inserción** publicada como control reproducible · **prosa de README** como concesión ·
`git ls-remote` pidiendo credenciales como **403** · un **422** del índice de búsqueda como
inexistencia · `--numstat` como test de integridad en una edición que **inserta en medio** ·
**un bar que no puede perder, contado como acierto** · *«los dominios de la UE son inalcanzables»*
**sin un código al lado**.
