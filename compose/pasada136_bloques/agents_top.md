
## Pasada 136 (2026-12-30) — RE-CLASIFICACIÓN: las nueve filas que esta KB publicaba como «sin concesión localizable» y que en realidad PROHÍBEN FACTURAR

**Cero agentes nuevos**: las 4 consultas globales mandadas (`top open source AI agents travel 2026
github MIT`, `github trending travel AI 2026`, `open source platform travel ERP CRM MIT Apache`,
`AI travel industry trends 2026`) devolvieron **0 repositorios de viaje nuevos para esta KB**
— los 15 candidatos verificados (`yealexchen/flyai`, `Trunks820/Yuntu`,
`michaelpersonal/trip-optimizer`, `zero-to-mastery/travel-guide`, `Danceiny/gotry`,
`pydevcasts/travelai`, `virajmishra1/wander-agent`, OTAIP, `Shubhamsaboo/awesome-llm-apps`,
OpenHands, browser-use, MetaGPT, Krayin, OFBiz, Huly) **ya estaban todos publicados**.
**Séptima pasada consecutiva de saturación del canal global.**

Lo que esta pasada añade no es descubrimiento, es **corrección de lo ya publicado**. Las nueve
filas de abajo estaban archivadas con `CONCEDE=False` — el cajón de «no encontramos nada» — y las
nueve conceden, con condiciones que **le cuestan dinero a un estudio**.

| agente / repo | estrellas | familia LEÍDA del fichero | ¿facturable? | canal que la nombra |
|---------------|-----------|---------------------------|--------------|---------------------|
| [`n8n-io/n8n`](https://github.com/n8n-io/n8n) | 216.049 | **`Sustainable Use License`** | 🔴 **NO** sin licencia comercial | cabecera |
| [`Jxck-S/plane-notify`](https://github.com/Jxck-S/plane-notify) | 2.556 | **propia, source-available** (`Plane Notify Source-Available License 1.0`) | 🔴 **NO** | **línea 1** — y **no** es Elastic, ver `136-D2` |
| [`mater1996/travel-planning`](https://github.com/mater1996/travel-planning) | 354 | **`PolyForm-Noncommercial-1.0.0`** | 🔴 **NO** | título |
| [`jeangnc/us-visa-bot`](https://github.com/jeangnc/us-visa-bot) | 295 | **`PolyForm-Noncommercial-1.0.0`** | 🔴 **NO** | título |
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | 107 | **`PolyForm-Noncommercial-1.0.0`** | 🔴 **NO** | título |
| [`abenassi/argentina-data-mcp`](https://github.com/abenassi/argentina-data-mcp) | 9 | **`PolyForm-Noncommercial-1.0.0`** | 🔴 **NO** | título |
| [`cotletdev/omio-api-mcp-server`](https://github.com/cotletdev/omio-api-mcp-server) | 5 | **`Elastic License 2.0`** | 🔴 **NO** | título |
| [`CarregaErvilhas/nap-dashboard`](https://github.com/CarregaErvilhas/nap-dashboard) | 1 | **`PolyForm-Noncommercial-1.0.0`** | 🔴 **NO** | **`SPDX-License-Identifier:`** |
| [`SauloCruz/TipPool`](https://github.com/SauloCruz/TipPool) | 0 | **`Elastic License 2.0`** | 🔴 **NO** | cabecera |

**Nueve filas, nueve repositorios reales, nueve licencias leídas de su propio fichero**
(`curl` a `raw.githubusercontent.com`, cuerpo en `compose/pasada133_cuerpos/`). Ninguna fila es un
ejemplo ni una cabecera de plantilla.

🔴 **Las nueve devuelven `NOASSERTION` (o `null`) en el campo `license` de
`gh api search/repositories`.** Para un estudio, `NOASSERTION` se lee «desconocido» y lo que hay
detrás es **«prohibido facturar»**: respuestas opuestas, mismo hueco. **El campo no sirve para esta
clase y la clase es justo la cara.**

### Lo que esto cambia en una propuesta

- **`n8n-io/n8n` con 216.049 estrellas es el caso que más duele**: es la pieza de orquestación que
  cualquier estudio pondría en el centro de una automatización de viaje, y su
  `Sustainable Use License` **no permite ofrecerla como servicio a un cliente** sin acuerdo con
  n8n. Su `LICENSE.md` además **excluye por nombre de fichero**: los que llevan `.ee.` en el
  nombre o `.ee` en el directorio **no están bajo la SUL en absoluto**, y el contenido de ramas
  distintas de la principal **no está licenciado**. ⇒ el alcance no es «el repositorio»: es **un
  subconjunto de rutas de una rama**.
- **Las 5 `PolyForm-Noncommercial` y las 2 `Elastic-2.0` sirven para prototipo y evaluación**, y
  **no** para entregar. Si el patrón las necesita, la conversación es de licencia comercial, no de
  ingeniería.
- **`Jxck-S/plane-notify` es el único con licencia propia redactada**: adapta texto de PolyForm
  Shield y de Elastic 2.0, y abre con *«All rights reserved **except as granted below**»*. Es una
  **reserva cualificada**, que concede; leerla como «todos los derechos reservados» a secas la
  invierte (ver `136-P2` en `intel/trends.md`).
