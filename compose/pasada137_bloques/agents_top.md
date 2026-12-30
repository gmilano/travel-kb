
## Pasada 137 (2026-12-30) — cinco agentes nuevos con la concesión LEÍDA, y la saturación que tres pasadas dieron por cerrada era del CANAL, no del campo

> **Serie de ruido #77** (publicación canónica en `agents/trending.md`).
> `137-P5` selló por cuarta vez la predicción de SATURACIÓN del canal de descubrimiento
> (**0** repositorios nuevos con concesión leída) y quedó **REFUTADA a 5**.
> 🔑 Las cinco filas **no salen de las cuatro consultas globales mandadas**: salen de
> **agregadores de tendencia** y **directorios de MCP**, canales que esas consultas no tocan.
> ⇒ `obligación 131`: *«el canal está saturado»* sólo es afirmable **del canal que se corrió**.

### Agentes y skills de viaje — alta de la pasada 137

Método de cada fila, sin saltarse ningún paso: existencia y **rama por defecto** con una sonda
`git ls-remote --symref`; **licencia LEÍDA del fichero** con `compose/lector_concesion_v9.py`
sobre **15 grafías** de la rama por defecto; estrellas y `pushed_at` por `gh api
search/repositories`, **declarados como dato de tercero**. 🔴 **El campo `license` de la API no
se usa como licencia**: la 136 lo midió `NOASSERTION` en **11 de 11** licencias no estándar.

| Agente | Repo | Licencia (LEÍDA) | ★ | Último push | Qué hace | Encaje de estudio |
|--------|------|------------------|---|-------------|----------|-------------------|
| **FlyAI Skill** | [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (`LICENSE` 1070B, familia por TÍTULO) | 1322 | 2026-11-30 | Skill de agente de viaje de Fliggy/Alibaba: embebe búsqueda y reserva en un agente sin construir la integración | 🥇 El único de la tabla con distribución real en APAC detrás. MIT limpia ⇒ se puede envolver y revender |
| **JourniOne Planning Skills** | [JourniOne-ai/JourniOne-Planning-Skills](https://github.com/JourniOne-ai/JourniOne-Planning-Skills) | **MIT** (`LICENSE` 1066B, familia por TÍTULO) | 1218 | 2026-11-25 | Inspiración → ruta día a día con mapa → *travel journal* compartible, enganchando hotel y vuelo bajo demanda | Es la **capa de itinerario** que las recetas de esta KB venían nombrando sin fila. MIT |
| **OTAIP** (Open Travel AI Platform) | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | **Apache-2.0** (`LICENSE` 11357B, familia por CABECERA) | 50 | 2026-12-29 | Orquestación de agentes por **etapas del ciclo de transacción de viaje**: búsqueda en lenguaje natural → disponibilidad NDC/GDS/directo → tarifa → reglas → reserva en vivo | 🥇🥇 El hueco que esta KB declaraba vacío: **orquestación de dominio aéreo, permisiva**. Hermano de `TelivityAI/haip`, el PMS que esta KB ya publica, y conectable por su Connect API |
| **Gondola MCP** | [gondola-ai/gondola-mcp](https://github.com/gondola-ai/gondola-mcp) | **MIT** (`LICENSE` 1067B, familia por TÍTULO) | 13 | 2026-11-24 | Búsqueda **efectivo vs millas** de hotel, vuelo y coche con valoración en céntimos por punto y seguimiento de programas de fidelidad | La única fila de **fidelización** del corpus. `PhocusWire` da «loyalty» como frente de 2027 y aquí hay primitiva MIT |
| **MAQAMI MCP** | [negm17111995/mcp-server](https://github.com/negm17111995/mcp-server) | **MIT** (`LICENSE` 1080B, familia por TÍTULO) | 2 | 2026-10-17 | MCP remoto de hotel y vuelo: tarifas en vivo, ficha de hotel y **enlace de checkout** al cliente, sin pedir medio de pago al agente | 🔑 **El corte en el pago, implementado**: el agente no cobra, entrega el enlace. Es el patrón que esta KB recomienda, con código MIT detrás |

### 🔴 Lo que el canal devolvió y esta pasada NO escribe como fila

**Padding con licencia verificada sigue siendo padding** (`retail`, pasada 89).

| candidato | qué se midió | por qué no entra |
|---|---|---|
| `zero-to-mastery/travel-guide` | **MIT leída**, 120★, push 2026-12-24 | El agregador lo lista como *«AI travel planning skill»*. **No lo es**: web de sugerencia de actividades, `Copyright (c) 2019`, sin capa de agente. **La descripción del agregador no casa con el repositorio** |
| `michaelpersonal/trip-optimizer` | existe, 36★, **0 de 15 grafías** devuelven 200 | sin concesión localizable ⇒ inusable para un estudio |
| `OrbisAPI/travel-mcp` | existe, 3★, **0 de 15 grafías** | ídem. 500+ APIs de viaje y ninguna concesión |
| `gs-ysingh/travel-mcp-server` | existe, 16★, **0 de 15 grafías** | ídem |
| `OAI/sig-travel` | existe, 10★, **0 de 15 grafías**, último push **2021-11-18** | grupo de trabajo de la OpenAPI Initiative, sin concesión y sin actividad en 5 años |
| `pydevcasts/travelai` | **no existe** | citado por una búsqueda; `ls-remote` lo niega |
| `ben4mn/amadeus-mcp` | **no existe** | ídem |

🔑 **Cuatro de los siete descartes existen, tienen estrellas y no declaran nada en ninguna de las
15 grafías.** No es un fallo de la sonda: 15 grafías es el barrido con el que esta KB encontró
`LICENCE` británica y `COPYING`, y aquí no hay nada que encontrar.

### 🔴 Corrección a una fila de esta tabla, encontrada VERIFICANDO y no buscando

`Qloapps/QloApps` se publicaba —correctamente— como **OSL-3.0 el core + AFL-3.0 los módulos**. Lo
que estaba roto no era la fila, era **el lector de producción**: desde la pasada 136 devolvía
`CONCEDE=False` sobre el articulado real de OSL-3.0 de este repositorio, porque el arreglo de
`136-P1` exigió la palabra `hereby` y **el texto de QloApps no la trae**. Ver `137-D4` en
`agents/trending.md`; arreglado en `compose/lector_concesion_v9.py` con **0 regresiones sobre los
419 cuerpos** y las 10 ganancias de v8 conservadas.
