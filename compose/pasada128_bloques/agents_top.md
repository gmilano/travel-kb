
## Pasada 128 (2026-12-30) — el lector de producción declaraba SIN CONCESIÓN la familia que esta KB más publica, y el corpus que lo validaba no tenía ni una fila de esa familia

### 🥇🥇🥇 `128-P1b`: el control positivo que faltaba era el único que importaba

El censo de estilos (`128-M1`) se corrió **antes de sellar el bar**, como ordenaba la nominación 1,
sobre las 34 filas de `pasada125_cardinalidad.tsv`, **leyendo los 34 cuerpos, 0 fallos de red**:

| Estilo sintáctico de otorgamiento | Filas del corpus | Estado |
|---|---|---|
| **E1** permiso impersonal (MIT/ISC/BSD) | 9 | ✅ representado |
| **E2** concesión del licenciante (Apache/OSL/CC/MPL/EUPL) | 7 | ✅ representado |
| **E3** articulado numerado (GPL/AGPL/LGPL) | 18 | ✅ representado |
| **E4** dedicación al dominio público (Unlicense/CC0) | **0** | 🔴 **AUSENTE** |

Con un control positivo por estilo tomado de **`spdx/license-list-data`** —la publicación canónica
de los textos, no un repo cualquiera— sobre **10 licencias**, `lector_concesion_v3.py` falla en
**exactamente una**, y es la del estilo ausente:

| Control (texto canónico SPDX) | v3 | v4 | Verbo que lo resuelve |
|---|---|---|---|
| MIT · ISC · BSD-3-Clause | ✅ | ✅ | permiso impersonal |
| Apache-2.0 · MPL-2.0 | ✅ | ✅ | concesión del licenciante |
| GPL-3.0 · AGPL-3.0 · LGPL-3.0 | ✅ | ✅ | articulado operativo |
| **Unlicense** | ✅ | ✅ | *«free and unencumbered…»* |
| 🔴 **CC0-1.0 (7.048 B)** | **NO CONCEDE** | ✅ | *«…overtly, fully, permanently, irrevocably and unconditionally **waives**»* |

🔑 **El CC0 no dice «grants» en ninguna parte: su verbo operativo es una RENUNCIA.** Un lector que
busca concesiones no puede ver una dedicación, y durante seis pasadas nadie lo notó **porque el
corpus de validación no contenía una sola fila CC0**.

### 🥇🥇🥇 Y el corpus de validación y las tablas publicadas son POBLACIONES DISTINTAS

Las 34 filas tienen **cero** CC0. Las tablas que esta KB publica tienen **33 repositorios con celda
CC0**. Barridos los 33 con 6 grafías × 2 ramas, leyendo el fichero:

| Resultado del barrido | Repos |
|---|---|
| 🥇 **Veredicto CORREGIDO por `v4`** (v3 decía SIN CONCESIÓN) | **21** |
| Ya concedían con v3 (no son CC0: Apache-2.0 y AGPL-3.0) | 2 |
| Residuo correcto — **no conceden de verdad** | 3 |
| Sin fichero en 6 grafías × 2 ramas | 7 |

🔴 **21 de 33 repositorios publicados estaban mal leídos por el instrumento de producción**, entre
ellos `usdot-jpo-ode/wzdx`, `WSDOT/wzdx.models`, `vradarserver/standing-data`,
`public-transport`/`Traewelling/transitous-licenses`, `optgeo/mmx-gtfs`, `itsleeds/openraildata`,
`MobilityData/awesome-transit` y `mak4lab/aphis-pet-travel-data` — **el núcleo de datos abiertos de
transporte y aviación de este vertical.** ⇒ `Patrón 249`, `Receta P128-1`.

### 🔴 Tres formas de UNA familia, y las tres salieron del residuo del arreglo anterior

| Forma | Ejemplo medido | Bytes | v3 | v4 |
|---|---|---|---|---|
| **Largo** — texto íntegro del CC0 | `usdot-jpo-ode/wzdx` | 7.048 | NO | ✅ |
| **Corto** — aviso oficial de una línea | `y8y-hq/llms-txt-for-hotels` | 181 | NO | ✅ |
| **Primera persona** — *«we waive … through the CC0»* | `CMSgov/hpt-validator` | 1.369 | NO | ✅ |

🔑 **Cada arreglo encontró la forma siguiente: 0 → 18 → 19 → 21.** **Una FAMILIA de licencia no es
UN texto**, y validar sobre una forma valida una forma. ⇒ `Patrón 250`.

🔴 **Y la discriminación se mantiene donde debe:** `HL7/davinci-pas` y `HL7/fhir-ips` (167 B) nombran
*«Creative Commons "No Rights Reserved" (CC0)»* y **remiten** a `hl7.org/fhir/license.html`:
**siguen SIN CONCEDER, y es correcto.** Un puntero con el nombre de la familia no es una dedicación.

### 🥇🥇 `legalize-dev/legalize-eu` — la celda dice MIT y el MIT está en OTRO repositorio

768 B, celda publicada **MIT**, y `v4` dice **NO CONCEDE**. Leído el fichero:

> *«SOFTWARE / PIPELINE — The software that generates and maintains this repository is open source
> under the MIT License: `https://github.com/legalize-dev/legalize-pipeline`»*
> *«LEGISLATIVE CONTENT (DATA) — EUR-Lex consolidated texts: CC BY 4.0; EUR-Lex metadata: CC0 1.0»*

🔑 **El MIT existe, es real, y gobierna un repositorio DISTINTO del que lleva la celda.** El
contenido de *éste* es CC BY 4.0 y CC0 de EUR-Lex. **`Receta P127-1` pedía dos inventarios para un
repositorio; aquí los dos inventarios ni siquiera viven en el mismo repositorio.** ⇒ `Receta P128-1`.

### ⬜ `128-P7` — agentes nuevos: 3 filas verificadas LEYENDO el fichero

| Agente | Repo | Licencia (LEÍDA) | Stars | Último push | Nota |
|---|---|---|---|---|---|
| Embabel Agent | [`embabel/embabel-agent`](https://github.com/embabel/embabel-agent) | **Apache-2.0** (11.357 B, §2 otorga) | 4.594 | 2026-12-30 | 🥇 **El framework JVM que sostiene `embabel/tripper`**, publicado por la 127 sin su base. Empujado HOY |
| Wander Agent | [`virajmishra1/wander-agent`](https://github.com/virajmishra1/wander-agent) | **MIT** (1.069 B, verbo presente) | 11 | 2026-10-04 | Servidor MCP de viaje, **75 herramientas, sin API keys** |
| Yuntu | [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** (1.066 B, verbo presente) | 54 | 2026-11-23 | Motor de planificación con **ruteo determinista y POIs verificados** — separa el cálculo del LLM |

🔴 **`yealexchen/flyai` NO se escribe como fila, y el motivo es el hallazgo `128-D4`.** Fue el
**primer resultado de la consulta obligada** y su README declara MIT **dos veces** (*«FlyAI is fully
open source under the MIT license»* y un `## License / MIT`), pero **no hay fichero de concesión en
5 grafías sobre `main`**, y `search/repositories` devuelve **HTTP 422**  mientras `git ls-remote` y
`raw` responden. **Una declaración en prosa del README no es una concesión**, y un *roundup* que
dice «MIT» no ha leído nada. 🔴 **`pydevcasts/travelai`, listado por `awesome.ecosyste.ms`: `raw`
404 y `search` 422 ⇒ NO EXISTE.**

> **Serie de ruido #68** — ver `agents/trending.md`, publicación canónica.
