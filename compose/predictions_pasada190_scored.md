# Cuaderno de puntuación — pasada 190 (`travel`) — 2027-01-02

> Sobre sellado en **`d23b833`**, antes de la primera `WebSearch`. **No anotado**: verificado con
> `git diff d23b833 -- compose/predictions_pasada190.md` = **vacío (0 líneas)**.
> Contenido en **`dd25783`**. Este cuaderno va en **su propio commit**, después de la medición.

## Resultado: **3 ACIERTO / 3 REFUTADA**

| Cota | Veredicto | Cifra |
|---|---|---|
| `190-P1` — ¿es la NEGACIÓN la forma dominante del error del censo de celdas? (**oro**) | 🔴 **REFUTADA** | denominador **1.177 ≥ 1.100** ✅ (1.ª pierna), pero **6 adjudicados a mano** contra un suelo de **8**. El instrumento crudo dio **17** |
| `190-P2` — familias que la KB publica y su cosechador no ve | ✅ **ACIERTO** ⚠️ **en el borde exacto** | **15**, con intervalo `[3,15]`. (**14** si se exige ≥ 1 celda afirmativa) |
| `190-P3` — la prueba de NOMBRE sobre el canal B (comparativa) | ✅ **ACIERTO** | **3 de 3** bajan ≥ 5 pp: **−26,8 / −9,1 / −10,5**. Pedía 2 de 3 |
| `190-P4` — canal mandado global como umbral | 🔴 **REFUTADA** | **2 nuevos de 26**, pedía ≤ 1 |
| `190-P5` — canal mandado regional | ✅ **ACIERTO** | **0 slugs `github.com`** de las 4 regionales. **36.ª saturación** |
| `190-P6` — `COPYING*` como grafía de primer nivel | 🔴 **REFUTADA** | **0 de 76**, pedía `[1,10]` |

🔑 **3 de 6, y el valor está repartido al revés de lo que parece: las tres REFUTADAS son las que
cierran algo con un número, y el acierto más vistoso es el que menos enseña.**

- **`190-P1` es el mejor resultado de la pasada PRECISAMENTE porque se refutó.** El instrumento marcó
  **17** —dentro de `[8,120]`— y la cota se habría cantado ACIERTO sin abrir un solo caso. **Abiertos los
  17 a mano (`182-D2`), sólo 6 son negaciones reales**, y **la clase dominante resultó ser otra**: 6
  celdas que dicen *«no hay fichero»* y nombran la familia de otro canal (⇒ `Patrón 485`). **Puntuar el
  crudo habría publicado 17 como si fueran 17 negaciones.**
- **`190-P4` se refuta por la letra y la letra es la que faltaba:** los 2 «nuevos» son
  **`geekan/MetaGPT`** (alias renombrado de un miembro del censo, `foundationagents/metagpt`, línea 741)
  y **`anyopensource/awesome-llm-apps`** (fork homónimo, HEAD distinto). **Con la prueba de renombrado o
  la de nombre en el numerador, la cota habría salido ACIERTO en 0.** **No se mueve el poste: se puntúa
  como se selló y se nomina la métrica corregida para la 191.**
- **`190-P6` en `0` es un cierre limpio:** con **8 grafías** (4 selladas + 4 de extensión declarada) y
  controles sostenidos, **el barrido ancho ya estaba aplicado donde importaba**. `89-D9` queda pagado
  **para el conjunto publicado como sin concesión** — no para todo.
- **`190-P2` acertó, y acertó en el extremo exacto de su intervalo por cuarta pasada consecutiva de esta
  KB.** Se declara y **el intervalo se mueve en la 191**; no se celebra.

## Defectos de esta pasada

**Seis, y cinco se cazaron ANTES de publicar una cifra.**

- **`190-D1`** — `grep -oE 'pasada [0-9]{2,3}'` devolvió **«pasada 202» once veces** y casi sella la
  **202** como unidad de trabajo. Lo que casaba era **`pasada 2026-11-23`**: el **AÑO**. **Un patrón de
  número de pasada sin frontera derecha lee la fecha.** Comando correcto:
  `grep -rhoE 'pasada [0-9]{1,3}([^0-9-]|$)'`.
- **`190-D2`** — `grep -oE 'Patr[oó]n [0-9]+'` dio **481 como máximo** cuando el real era **483**. En
  este locale **`[oó]` no es una clase de caracteres, es una clase de BYTES** (`ó` son 2 bytes en UTF-8),
  así que **`Patrón` no casó nunca** y sólo entraron los `Patron` sin tilde. **Misma familia que el
  `[^\n]` de `retail` (`89-D6`).** Comando correcto: `grep -rhoE 'Patr.{1,2}n [0-9]+'`.
- **`190-D3`** — una fila de «control» comparó **`facebook/react` consigo mismo** y, naturalmente,
  imprimió `ALIAS (mismo HEAD) => RENOMBRADO`. **Una auto-comparación siempre pasa: no es un control, es
  una tautología con formato de veredicto.** Se detectó al leer la fila, no al correrla.
- **`190-D4`** — 🔑 **el más caro, y es de razonamiento, no de código.** Se llegó a redactar el titular
  *«el `422` NO es firma de renombrado, porque `facebook/react` existe y lo devuelve»*. **`facebook/react`
  está renombrado a `react/react`** (mismo HEAD `599f5cd016e1`; el sucesor aparece en la búsqueda global
  por nombre con 251.836★). **Lo que entró como dato era una creencia de fondo: *«todo el mundo sabe
  dónde está React»*.** Lo paró `184-D3` (auditar el extremo antes del titular) y nada más.
  ⇒ `Patrón 486`.
- **`190-D5`** — la ventana de negación de mi instrumento (**40 caracteres hacia atrás, sin respetar la
  cláusula**) produjo **4 falsos positivos de 17 (23,5 %)**: en `digital-druid/hoteldruid` el negador era
  el *«no»* de *«**no** trae booking engine»*, y la celda **afirmaba** AGPL-3.0. Igual en
  `Kamra-PMS/kamra-pms` (*«sin campo»*), `opentraveldata/opentraveldata` (*«SIN FICHERO»*) y
  `michaelpersonal/trip-optimizer` (*«sin licencia ⇒ NO IMPORTAR»* … *«FALSO: MIT»*). **Una ventana que
  cruza cláusulas lee la negación de OTRA proposición.**
- **`190-D6`** — el control positivo **`bminor/glibc` + `COPYING`** devolvió **404** y por un momento
  pareció que la sonda no leía nada. **No era la sonda: era el recuerdo.** glibc sirve **`COPYING.LIB`**,
  no `COPYING`. Control correcto añadido: **`git/git`** (`COPYING` = 200). ⇒ `Patrón 488`, **y de paso
  apareció una QUINTA grafía de la familia `COPYING`** que la cota sellada no cubría.

## Huecos

- **`190-G1`** — el censo tiene **76 nombres con ≥ 2 dueños = 89 entradas en exceso (4,1 % de 2.157)**, y
  **guarda predecesor y sucesor del mismo repositorio a la vez**: `all-hands-ai/openhands` (línea 107) y
  `openhands/openhands` (línea 1466). **La prueba de membresía literal no puede verlo.** Nominado (4).
- **`190-G2`** — **la rotación, 14 pasadas parada**, y esta vez **con la causa nombrada**: la sesión sólo
  puede empujar a `claude/<rama>`, nunca a `main`. **No resoluble desde dentro de una pasada.**

## Límites de fuente, re-medidos

- ✅ **FUNCIONAN:** `raw.githubusercontent.com` (200/404 limpios), `gh api search/repositories`
  (`pushed_at`, `stargazers_count`, `license.spdx_id`), **`git ls-remote` (identidad de HEAD)**, las 8
  `WebSearch` mandadas.
- 🔴 **`gh api repos/{slug}` = HTTP 403** (*«not enabled for this session»*), **17.ª pasada**.
- 🔴 **`https://github.com/<slug>` = HTTP 403**: **el canal de redirección HTML NO existe en este
  entorno**, así que **un renombrado no se confirma por `Location:`** — se confirma por HEAD.
- 🔴 **`search/repositories` con `repo:` tiene TRES estados y no son sinónimos:** `total_count: 1`
  (normal), **HTTP 422** (renombrado: el nombre viejo no está indexado, **el sucesor sí**, 4 de 4
  comprobados) y **`total_count: 0`** (existe, no renombrado — fork divergente). **Contar ceros aquí mide
  el propio error** (`188-D4`).
- 🔴 **La insignia de licencia y el campo `license` de la API son ASERCIONES DE TERCERO.** Esta pasada:
  la fila de OpenHands decía *«MIT (insignia)»* y **acertaba** — y seguía sin ser una medición hasta que
  se leyó el fichero (1.095 B, sha `c227344622bf`).

## Tokens inutilizables que añade la pasada 190

Una auto-comparación como control; una creencia de fondo (*«eso no puede estar renombrado»*) como
evidencia; un control positivo recordado en vez de verificado; una ventana de negación que cruza
cláusulas; `[oó]` como clase de caracteres; un patrón de número de pasada sin frontera derecha; el
recuento CRUDO de un instrumento como si fuera el adjudicado; `make gate` / `make accuse` en un
repositorio que **sigue sin tener `Makefile`** (`ls Makefile` = *No such file*).
