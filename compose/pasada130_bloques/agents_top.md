
## Pasada 130 (2026-12-30) — el repositorio de viaje más grande de la pasada concede MIT íntegro y cobra el 1 % de la reserva en un apéndice que ningún instrumento de licencia mira

`130-P5` pidió **≥ 6 filas nuevas leyendo el fichero** y midió **10 de 12 candidatos conceden**.
🔴 **Pero sólo 7 son de viaje, y las otras 3 NO se escriben como fila de este vertical: rellenar con
una licencia verificada al lado sigue siendo relleno.** Las tres quedan nombradas abajo.
**Los dos controles del lector (`MIT` íntegro CONCEDE · `NOTICE` de Apache NO CONCEDE) pasaron antes
de leer un solo candidato.**

| Agente | Repo | Licencia (LEÍDA del fichero) | Stars | Último push | Qué es, y qué NO |
|---|---|---|---|---|---|
| **LetsFG** | [`letsfg/LetsFG`](https://github.com/letsfg/LetsFG) | **MIT** · `LICENSE` **2.173 B** — 🔴 **y 1.095 B de ellos NO son la MIT** | **2.357** | **2026-12-27** | 🥇 **El repo de viaje más grande de la pasada.** Servidor MCP + API de búsqueda **y reserva** de vuelos y hoteles desde Claude o ChatGPT. **Un token OAuth por usuario cubre búsqueda y reserva.** 🔴 **Ver la fila de abajo antes de proponerlo: la MIT es íntegra y hay un apéndice comercial que pide el 1 % de la reserva** |
| **OTAIP** (Open Travel AI Platform) | [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) | **Apache-2.0** · `LICENSE` **11.357 B** (texto canónico, byte a byte) | 50 | **2026-12-29** | Orquestación de agentes de dominio para operaciones de viaje: **70 agentes en 10 etapas del ciclo de la transacción**. Es **open core**: la plataforma concede Apache-2.0; lo que haya detrás del core no lo dice este fichero. Mismo autor que `TelivityAI/haip` (el PMS de `verticals/`) |
| **mcp-server-airbnb** | [`openbnb-org/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb) | **MIT** · `LICENSE` **1.065 B** | **588** | **2026-12-29** | El MCP de alojamiento más usado del ecosistema. **Busca listados; NO reserva.** Corre local; la versión hospedada es del autor, no del fichero |
| **Wander Agent** | [`virajmishra1/wander-agent`](https://github.com/virajmishra1/wander-agent) | **MIT** · `LICENSE` **1.069 B** | 11 | 2026-10-04 | **75 tools sin API keys**: tarifas de vuelo, visado, clima. 🔴 **«Sin API keys» significa que raspa fuentes públicas: eso es una dependencia de disponibilidad, no una integración** |
| **travel-mcp-server** (Amadeus) | [`Spoofkapoof/travel-mcp-server`](https://github.com/Spoofkapoof/travel-mcp-server) | **MIT** · `LICENSE` **1.080 B** | 4 | 2026-06-26 | Agregación sobre **Amadeus Self-Service** + AviationStack: vuelos, hoteles, seguimiento en tiempo real, mejores fechas. **La única fila de la tabla sobre un GDS real.** 🔴 **6 meses sin empujar** |
| **Context-Engineering Travel Planner** | [`carlyrichmond/context-engineering-ai-agent`](https://github.com/carlyrichmond/context-engineering-ai-agent) | **Apache-2.0** · `LICENSE` **11.357 B** | 26 | 2026-10-13 | Planificador de viaje de **referencia didáctica** sobre el AI SDK de Vercel. Se cita como **patrón de context engineering**, no como base de producto |
| **ai_travel_agent** | [`RajveerSingh-24/ai_travel_agent`](https://github.com/RajveerSingh-24/ai_travel_agent) | **MIT** · `LICENSE` **1.070 B** | 7 | 2026-09-01 | Agente de planificación en Python. Fila de inventario: **existe y concede**, y eso es todo lo que esta KB afirma de él |

### 🥇 `letsfg/LetsFG`: la concesión es íntegra, y la frontera comercial está FUERA de ella

**Leído el fichero entero, 50 líneas.** Las 21 primeras son la **MIT literal**, con su única condición
real (*«The above copyright notice … shall be included»*). Después hay un separador `---` y esto:

> **COMMERCIAL USE ADDENDUM** — *«The MIT License above grants full rights for personal and commercial
> use of the Software. However, if you integrate LetsFG's booking functionality into a product or
> service offered to third parties, we ask that you contact us…»*
> *«Commercial terms (**optional**, for booking integration): Search is free… **Booking fee: 1 % of
> booking value (minimum $1 USD per booking)**. Payment is processed through Stripe Connect.»*

| Canal | Qué dice de este repo | Qué se pierde |
|---|---|---|
| Campo `license` de la API de GitHub | **`NOASSERTION`** | 🔴 Un estudio que filtre por SPDX lo descarta como «sin licencia» — **y la MIT está íntegra** |
| El lector de concesión de esta KB (`v4`) | `familia: MIT` · `CONCEDE: true` · 1 verbo | 🔴 Publicaría una celda **«MIT» a secas** |
| **El fichero leído entero** | MIT **+ apéndice comercial de 1.095 B** | **El 1 % de la reserva** |

🔑 **Y el matiz que decide el encargo: el apéndice dice «optional» y «we ask», y la MIT de arriba
condiciona SÓLO el aviso de copyright. Como está escrito, NO es una restricción de licencia — por eso
ningún instrumento de licencia puede verlo.** Es el caso opuesto al de `nexscope` (*MIT con alcance
recortado*): allí la licencia decía menos de lo que parecía; **aquí dice exactamente lo que parece, y
la expectativa comercial vive en un texto que no es licencia.**
🔴 **Consecuencia práctica para un piloto: es utilizable bajo MIT, y aun así se lleva a legales antes
de enchufar la reserva a un cliente —no por la licencia, sino porque un «we ask» dentro de un
`LICENSE` crea expectativa comercial documentada.**

### 🔴 Los que NO se escriben como fila de viaje, y por qué cada uno

| Repo | Licencia LEÍDA | Por qué no es una fila de este vertical |
|---|---|---|
| [`danatoku/travelcrm-suite`](https://github.com/danatoku/travelcrm-suite) | **NINGUNA: 404 en las 19 grafías**, `ls-remote` sirve el repo | 🔴 **El *roundup* dice *«distributed under the MIT License»*. No hay fichero.** Sin concesión = todos los derechos reservados. **Segundo caso idéntico a `yealexchen/flyai` (`128-D4`): la prosa no es la concesión** |
| [`browser-use/browser-use`](https://github.com/browser-use/browser-use) · [`All-Hands-AI/OpenHands`](https://github.com/All-Hands-AI/OpenHands) · [`Shubhamsaboo/awesome-llm-apps`](https://github.com/Shubhamsaboo/awesome-llm-apps) | **MIT** 1.069 B · **MIT** 1.096 B · **Apache-2.0** 11.357 B — las tres leídas y las tres CONCEDEN | **Son de propósito general.** Aparecen porque una consulta de viaje devuelve *roundups* de agentes genéricos. **Verificadas y deliberadamente NO escritas como agente de viaje** — la lección de `retail` pasada 89, aplicada: *rellenar con una licencia verificada al lado sigue siendo relleno* |
| `mcp-server-airbnb/mcp-server-airbnb` | **NO MEDIBLE** | 🔴 `git ls-remote` devuelve **`could not read Username for 'https://github.com'`** — **un prompt de autenticación, NO un 404** (`130-D5`). **Inexistente y privado dan la MISMA señal por este canal.** El repo bueno es `openbnb-org/...`, arriba |

> **Serie de ruido #70** — ver `agents/trending.md`, publicación canónica.
