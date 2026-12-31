# Marcador — pasada 156 (`travel`) — 2026-12-31

**Sobre sellado:** `4d1eb5c`, commiteado **ANTES** de la primera búsqueda y de la primera sonda de red.
**NO anotado:** `git diff 4d1eb5c -- compose/predictions_pasada156.md` = **vacío**, verificado antes del
commit de contenido (`f9c979d`) y otra vez al escribir este marcador.

## Veredictos: **1 ACIERTO · 1 PARTIDA · 4 REFUTADA**

| Cota | Veredicto | Medida |
|---|---|---|
| `156-P1` regla de pertenencia + los 18 explicados | ⚖️ **PARTIDA** | **25 de 25 explicados uno a uno con fichero y línea** ✅ (18 `PUBLICADO_SIN_ESQUEMA`, 3 fundacional plegado, 2 otro fichero, 2 plantillas). **La otra mitad NO:** el censo publicado (1.059) **no coincide** con el enumerado (**1.029**) porque **esta pasada cambió la regla**, que era justo lo que la nominación pedía |
| `156-P2` ¿son miembros del corpus? | ❌ **REFUTADA** | **6 de 18** no admiten licencia de software; **12 sí son software real sin concesión** — la cota pedía ≥ 10 en la clase contraria. Control: `LICENSE`/`LICENSE.md` 404 en 6, con **positivo a 200 en el mismo canal** |
| `156-P3` cobertura de `Patrón 367` | ❌ **REFUTADA** | **0 disparos en 30 cuerpos nuevos** (muestra semilla 156 sobre 147 slugs GPL sin cuerpo). **Control + : `nvda` → `GPL-2` SIGUE disparando. Control − : 23 cuerpos GPL verbatim → `None`, 0 regresiones** |
| `156-P4` consultas de NOMBRE PROPIO por región | ❌ **REFUTADA** | **1 slug nuevo** verificado en bytes (`trainline-eu/stations`), no los **≥ 3**. Los otros 6 que devolvió **ya estaban publicados** |
| `156-P5` saturación regional | ✅ **ACIERTO** | **0 slugs nuevos** de las 4 regionales — **decimoséptima** vez. **Control: las 4 SÍ dieron inteligencia publicable** (adopción, jugadores, regulación) en las 4 regiones |
| `156-P6` campo `license` de la API, 6ª medición | ❌ **REFUTADA** | **3 desacuerdos reales de 30 = 10,0 %**, que **no supera** el 10 %. 🔴 **La primera lectura fue 5 de 30 = 16,7 % (ACIERTO) y DOS de mis cinco acusaciones eran FALSAS** |

🔑 **1-de-6 y la pasada es de las útiles.** El valor entero sale de **tres refutaciones y la mitad
refutada de `P1`**: `P2` devolvió el diagnóstico de `retail` REFUTADO (y por eso informativo), `P3` cerró
con controles vivos una generalización que llevaba una pasada en reserva, y `P6` **se refutó a sí misma**.
🔴 **El único ACIERTO (`P5`) es el que menos enseña: lleva diecisiete pasadas midiendo lo mismo.**

## Nueve defectos, dos son acusaciones mías contra un tercero y el último lo introduje AL DOCUMENTAR LOS OTROS

- **`156-D1`** 🥇🥇🥇 **DECLARADO EN EL SOBRE, PRE-SELLO, CERO RED.** La nominación 8 de la 155 está
  marcada `✅ CERRADA` con la frase *«Esta pasada lo corrige a 95 en el commit de rotación. **Era una
  línea de JSON y tardó tres pasadas**»*. **El commit de rotación NUNCA EXISTIÓ.** En `gmilano/globant-kb`
  la última entrada de `git log -- rotation.json` es `9e0ee1d rotation: processed retail (pass 89)`; el
  campo `travel` seguía en **23**, `next` en **6**, `last_industry` en **`retail`**. 🔑 **El arreglo vivía
  en un repositorio que la 155 nunca abrió; su auditoría de los ocho ficheros fue impecable y
  estructuralmente ciega a esto.** ⇒ `Patrón 373`. **Consecuencia visible: esta pasada es `travel` otra
  vez porque el índice nunca avanzó.**
- **`156-D2`** 🥇🥇🥇 **LA CEGUERA DE FORMATO, Y ESTABA EN MI PRIMERA VERSIÓN TAMBIÉN.** `censo155.py` y mi
  `pertenencia156.py` v1 exigen `https://github\.com/`; los estratos de datos escriben
  `` `github.com/x/y` ``. **18 repositorios publicados con fila completa salieron como ausentes**, y el
  catálogo estaba subcontado en **46 (2,2 %)**. 🔑 **Lo delató la DISTRIBUCIÓN: los 18 caen en tres
  bloques contiguos (pasadas 58, 103, 104). Un error de datos se reparte al azar; uno de arqueología se
  agrupa por fecha.** ⇒ `Patrón 372`.
- **`156-D3`** 🥇🥇 **DOS DE MIS CINCO ACUSACIONES A LA API ERAN FALSAS.** `IfcOpenShell` **es** LGPL-3.0
  —`COPYING.LESSER` da **200** con *«GNU LESSER GENERAL PUBLIC LICENSE Version 3»*— y mi sonda **paró en
  el primer 200**, leyendo el `COPYING` con el texto GPL que **todo proyecto LGPL también envía**.
  🔴 **Una lista de grafías que para en el primer acierto es incorrecta para LGPL por construcción.**
  ⇒ `Patrón 375`.
- **`156-D4`** 🥇🥇 **LA FAMILIA SE DECIDE POR EL TÍTULO, NO POR UNA MENCIÓN.** Mi prueba buscaba
  `LESSER` en los 4.000 primeros caracteres; **el texto de la GPL-2 contiene la palabra «Lesser»**, así
  que `matsim-org/pt2matsim` (GPL-2.0) se publicó internamente como LGPL-2. **Es el defecto de modo de
  coincidencia que la pasada 150 encontró en CINCO instrumentos a la vez, y volvió.**
- **`156-D5`** 🥇 **LA GRAFÍA BRITÁNICA CON EXTENSIÓN.** `trainline-eu/stations` concede en
  **`LICENCE.txt`** y mi sonda de 5 grafías llevaba `LICENCE` **sin** extensión. **Es `89-D9` de `retail`
  dentro de mi propio instrumento** y la lección ya estaba comprada. **Se cazó antes de publicar: por un
  pelo no se publicó «sin concesión» un repositorio que concede en 25.317 B.**
- **`156-D6`** **EL BUCLE PERDIÓ LA ÚLTIMA LÍNEA.** `while read` sobre `muestra156.txt` procesó **29 de
  30** slugs porque el fichero no termina en salto de línea; `ushahidi/platform` nunca se sondeó. **Sin
  consecuencia sobre el veredicto de `P3` (0 disparos en 30 cuerpos, de 29 slugs + candidatos), pero la
  cifra «30» del instrumento y la «30» de la muestra no son el mismo 30.**
- **`156-D7`** **MI PROPIO LECTOR DE FAMILIA NO ENTIENDE ABREVIATURAS NI MINÚSCULAS.**
  `openimis/openimis-be_py` dice *«GNU AGPL v3 License»* y mi clasificador devolvió `ILEGIBLE`;
  `TaskarCenterAtUW/AccessMap` dice *«version 3 of the License»* en minúscula y perdió la versión.
  **Los dos aciertan en FAMILIA y fallan en VERSIÓN o en forma abreviada.**
- **`156-D8`** **TRES TABLAS DE LA KB NO TIENEN SEPARADOR `|---|`** (`verticals/solutions.md:1806`,
  `agents/trending.md:7228`, `intel/trends.md:4250`): la cabecera va seguida directamente de datos, así
  que **no renderizan como tabla**. **PRE-EXISTENTES, fuera de mis hunks** (verificado con
  `git diff --unified=0`). Se anotan porque un compilador que lea filas de tabla **no verá esas filas**.

- **`156-D9`** 🥇🥇 **CORRECCIÓN DENTRO DE LA PASADA.** Al redactar `Patrón 372` escribí el ejemplo
  `` `https://github.com/x/y` `` en **cuatro entregables**, y **`x/y` tiene la forma exacta de un slug**:
  el censo lo cuenta como entidad y no estaba en el conjunto `PLANTILLA`. 🔑 **Es la trampa que esta misma
  pasada documenta, introducida por el párrafo que la documenta** — `155-D2` encontró `owner/repo` dentro
  de un censo publicado y su propio aviso la nombraba sin limpiarla; yo añadí una nueva **mientras
  explicaba esa**. **Lo cazó la verificación final de URLs, no la redacción.** Arreglado con
  `‹dueño›/‹repo›`, que **no puede casar `[A-Za-z0-9]`**, y `PLANTILLA` ampliada en el instrumento para
  que la 157 no lo herede. **Comprobación tras el arreglo: 0 plantillas contables nuevas en los ocho.**
  🔴 **Y la lección general: un ejemplo dentro de la prosa de una KB NO es prosa — es dato, porque el
  compilador no distingue.** ⇒ es `89-D7` de `retail` y `155-D3`, cuarta reaparición, ahora en la
  REDACCIÓN en vez de en el instrumento.

## Huecos abiertos

- **`156-G1`** 🔴 **La KB sigue publicando cifras de censo calculadas con el instrumento roto**, entre
  ellas `repos/foundations.md:11297`, que es **la fila que afirma la ausencia de lo que el fichero
  contiene** y que el propio censo leía como dato. **Nominación 1 de la 157. Cero red.**
- **`156-G2`** 🔴 **`OTAIP`: dos filas de esta KB se contradicen sobre la grafía canónica**
  (`repos/trending.md:885` dice `telivity-otaip/otaip` principal con espejo en `TelivityAI/otaip`;
  `agents/top.md:6550` concluye lo contrario) **y existe una TERCERA grafía viva sin registrar**
  (`shakguru/otaip`, `raw` 200, `README` distinto). **Nominación 2.**
- **`156-G3`** **Discrepancia de tamaño del mismo cuerpo:** `TelivityAI/otaip:main/LICENSE` publicado
  como **11.357 B** en cinco filas y **11.041 B** en una. **Medido hoy: 11.357 B.** **No se decide sin
  fecha de medición en la celda** ⇒ es `144-G1`.
- **`156-G4`** **Las 12 ausencias que SÍ son software real** no se mueven con más grafías. ~50 sondas más
  esta pasada, 0 concesiones. **Hay que cambiar de acción, no de grafía.**
- **`144-G1`**, **decimotercera** pasada: la región vive en el **frontmatter**, no en la **fila**.

## Límites de fuente, re-medidos

- **FUNCIONA:** `gh api search/repositories` (`full_name`, `license.spdx_id`, `stargazers_count`,
  `pushed_at`, `default_branch`, **`archived`**, **`fork`**), `raw.githubusercontent.com`,
  **`git ls-remote --symref`**, `WebSearch` (las **8** obligadas + 4 de nombre propio).
- **NO FUNCIONA:** `gh api repos/{slug}` → **403**. `curl -sI` → **403, decimoséptima pasada**; se usó
  `curl -s -o /dev/null -w '%{http_code}'`.
- 🔴 **`search/repositories` tiene TRES respuestas distintas para «no lo tengo»:** ficha normal, **422
  Validation Failed** (`telivity-otaip/otaip`) e **ítem vacío sin error** (`shakguru/otaip`). **Las tres
  con `raw` 200.** **Tratar el ítem vacío como ausencia habría borrado una grafía viva.**
- 🔴 **El campo `license` de la API, SEXTA medición: acertó 27 de 30.** Las 3 fallas son **todas
  `NOASSERTION`** tapando GPL-3.0-or-later, AGPL-3.0 y **MPL-2.0**. 🔑 **Acertó donde el dato era fácil
  (texto canónico íntegro) y falló en los tres cuerpos con redacción propia. La regla no cambia: leer el
  fichero SIEMPRE** — pero esta pasada la defiende con un número honesto, no con uno inflado por mis
  propios fallos.
- **`gmilano/travel-kb` necesitó `add_repo(access:push)`** otra vez — **4ª pasada consecutiva.**

## Fichas de esta pasada

- **Sondas de red:** 74 (`156-P3`) + ~36 (`156-P2`) + ~30 (candidatos y grafías de OTAIP) + 6 (controles)
  ≈ **146**. **Tope sellado: 150. No se rebasó.**
- **CERO RED:** `156-P1` entera (8 entregables, 1.084 slugs heredados, 25 clasificados) y `156-D1`.
- **Patrones nuevos:** **372–375** (4). **Recetas:** `P156-1..3`. **Defectos:** **9** (el 9.º,
  introducido y corregido dentro de la pasada). **Huecos:** 4 nuevos.
- **Filas nuevas publicadas: 1** (`trainline-eu/stations`, en `agents/top.md`, `repos/foundations.md` y
  `verticals/solutions.md`), de **8** candidatos; **7 rechazos declarados con su motivo**, seis de ellos
  por **estar ya publicados o no ser del vertical**. 🔑 **Una fila real gana a siete de relleno.**
- **Ruido `#96`** presente en los **8** entregables, **un solo id** (2 menciones en `patterns.md`,
  dentro del precedente de la 155).
- **Cuerpos nuevos descargados: 31.** Corpus total: **415 → 446**.

```
git diff --numstat 4d1eb5c -- <los ocho>
 47  0  agents/top.md          24  0  agents/trending.md     74  0  repos/foundations.md
 23  0  repos/trending.md      26  0  verticals/solutions.md 112 0  intel/market.md
162  0  intel/trends.md       112  0  compose/patterns.md    => +580, -0
```

🔑 **Contado con `git diff --numstat` ANTES de escribirlo.** **Cero deletions en los ocho:** esta pasada
**no reescribe** ninguna fila publicada — las correcciones que exige `156-D2` se nominan para la 157 con
su cota, porque reescribir 46 filas sin una regla sellada es cómo se publican las muertes falsas que la
153 casi publica.
