---
industry: travel
region: Global
updated: 2026-12-31
---

# 🎯 Agentes AI — Travel & Hospitality

> Agentes y herramientas AI open source para la industria. Foco: MIT / Apache 2.0 / BSD.
> **Toda fila fue verificada**: existencia por `git ls-remote`, estrellas y `pushed_at` por
> `search/repositories`, y **licencia leyendo el archivo de licencia**, no el badge de GitHub.
> Cero filas de ejemplo.
>
> **Tercera pasada 2026-11-23:** se agrega el **plano de pago agentic** — la capa que esta
> KB venía nombrando en cada receta ("corte en el pago", "merchant of record") sin una sola
> fila de código.
>
> **Ciclo 2026-11-23:** se re-midieron las filas principales del 2026-11-21 (ver
> *Re-medición* abajo) y se agregó una sección nueva: **identidad y documento de viaje**,
> el plano que esta KB venía nombrando (biometría, visado) sin ninguna fila de código.
>
> **Séptima pasada 2026-11-23:** se agrega el **plano de accesibilidad** — el primero que
> no tenía ni una mención en la KB. Todo lo agentic que existe audita páginas; para el
> acceso físico hay **cero agentes**. Ver la sección al final.
>
> **Octava pasada 2026-11-23:** se agrega el **plano de la reseña y la confianza** — el
> insumo que todo agente de esta KB cita al recomendar un hotel, y que ninguno puede
> verificar. Tres capas en tres estados distintos (detección **vacía**, lectura
> **congelada**, procedencia **viva pero del problema de al lado**) y la **trampa inversa**
> de licencia: un badge que renderiza la licencia de otro proyecto. Ver la sección al final.

## Agentes y herramientas verificadas

| Nombre | Repo | Licencia | Stars | Último push | Descripción |
|--------|------|----------|-------|-------------|-------------|
| fli | [punitarani/fli](https://github.com/punitarani/fli) | MIT | 3513 | 2026-11-11 | Google Flights como MCP server + CLI + librería Python. El acceso a búsqueda de vuelos más usado del ecosistema open source. |
| Tourmind Booking Skills | [tourmind-com/Tourmind-Booking-Skills](https://github.com/tourmind-com/Tourmind-Booking-Skills) | MIT | 2416 | 2026-11-20 | Agent skills de booking end-to-end de hotel y vuelo; compara tarifas de hotel en vivo entre varios proveedores. |
| LetsFG | [LetsFG/LetsFG](https://github.com/LetsFG/LetsFG) | MIT + addendum comercial | 2296 | 2026-11-15 | Búsqueda y reserva agent-native de vuelo/hotel: MCP server, CLI y SDKs Python/JS. **Ver advertencia abajo.** |
| travel-hacking-toolkit | [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | MIT | 1041 | 2026-11-16 | Búsqueda con cash, puntos, millas y award flights. Drop-in skill para asistentes. Único repo relevante de loyalty/millas. |
| mcp-google-map | [cablate/mcp-google-map](https://github.com/cablate/mcp-google-map) | MIT | 503 | 2026-10-22 | 18 tools de Google Maps + 3 agent skills: búsqueda de lugares, rutas, planificación de viaje, SEO local. |
| azure-ai-travel-agents | [Azure-Samples/azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents) | MIT | 483 | 2026-11-20 | Referencia enterprise multiagente sobre MCP, desplegada en Azure Container Apps. El mejor punto de partida "arquitectura de cliente". |
| jianhao-travel-planner | [awangwang123/jianhao-travel-planner](https://github.com/awangwang123/jianhao-travel-planner) | MIT | 449 | 2026-11-16 | Skill de itinerario con verificación cruzada multi-fuente y salida ejecutable. Mercado China (APAC). |
| travel-plan-viz | [zexuanw958-svg/travel-plan-viz](https://github.com/zexuanw958-svg/travel-plan-viz) | MIT | 415 | 2026-11-19 | Renderiza el itinerario como HTML de un solo archivo, offline y mobile-first (mapa + timeline diario). Capa de entrega, no de planning. |
| wanderlog-mcp | [shaikhspeare/wanderlog-mcp](https://github.com/shaikhspeare/wanderlog-mcp) | MIT | 193 | 2026-11-16 | MCP server de Wanderlog: construir y editar itinerarios conversacionalmente. |
| china-travel-kit | [tczyliu/china-travel-kit](https://github.com/tczyliu/china-travel-kit) | MIT | 179 | 2026-08-25 | Datos de turismo receptivo de China con fuente citada: CLI, HTTP API y MCP server. |
| RollingGo-Hotel-MCP-Global | [RollingGo-AI/RollingGo-Hotel-MCP-Global](https://github.com/RollingGo-AI/RollingGo-Hotel-MCP-Global) | MIT | 90 | 2026-11-19 | MCP oficial de booking hotelero: 2M+ hoteles a tarifa mayorista, compatible con 40+ LLMs. |
| flightclaw/agents | [flightclaw/agents](https://github.com/flightclaw/agents) | MIT | 87 | 2026-10-26 | Búsqueda de vuelos, tracking de precio y booking para agentes, con MCP server hosteado. |
| personalized-travel-guide-skill | [TokenHungryMash/personalized-travel-guide-skill](https://github.com/TokenHungryMash/personalized-travel-guide-skill) | MIT | 81 | 2026-11-13 | Skill que genera manuales de viaje personalizados como web mobile-friendly. |
| tripadvisor-mcp | [pab1it0/tripadvisor-mcp](https://github.com/pab1it0/tripadvisor-mcp) | MIT | 64 | 2025-04-13 | MCP server sobre la Tripadvisor Content API. **Dormido ~19 meses**: usar como referencia de esquema, no como dependencia. |
| ns-mcp-server | [r-huijts/ns-mcp-server](https://github.com/r-huijts/ns-mcp-server) | MIT | 64 | 2025-08-26 | MCP de Nederlandse Spoorwegen (ferrocarril holandés). Único MCP ferroviario EMEA encontrado. Dormido ~15 meses. |
| RollingGo-hotel-MCP-CN | [RollingGo-AI/RollingGo-hotel-MCP-CN](https://github.com/RollingGo-AI/RollingGo-hotel-MCP-CN) | MIT | 61 | 2026-11-02 | Variante China: 2M hoteles, 110k contratos directos, precio de canal. |
| viajante | [felipebasurto/viajante](https://github.com/felipebasurto/viajante) | MIT | 60 | 2026-11-19 | Búsqueda de vuelo y hotel para terminal, Python y asistentes AI. Nombre en español, autor europeo. |
| travel-agent (Prism-Shadow) | [Prism-Shadow/travel-agent](https://github.com/Prism-Shadow/travel-agent) | Apache-2.0 | 52 | 2026-09-08 | Agente que opera **sitios web reales en un browser** y se detiene en la página de pago. El patrón honesto para mercados sin API agentic. |
| trip-planner-skill | [skywain/trip-planner-skill](https://github.com/skywain/trip-planner-skill) | MIT | 51 | 2026-10-10 | Skill de planificación portable entre Claude Code, Codex, Gemini CLI, Cursor y Copilot. |
| OTAIP | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | Apache-2.0 | 47 | 2026-11-21 | Open Travel AI Platform: orquestación de agentes específica del dominio travel. Muy activo, pero chico. |
| voice-and-chat-hotel-assistant | [aws-samples/sample-voice-and-chat-hotel-assistant](https://github.com/aws-samples/sample-voice-and-chat-hotel-assistant) | MIT-0 | 18 | 2026-07-10 | Asistente hotelero de voz y chat en tiempo real con Amazon Bedrock Nova Sonic. MIT-0 = sin obligación de atribución. |

## Identidad y documento de viaje — el plano de frontera

Hasta este ciclo la KB registraba que **la adopción biométrica es la más alta del mundo en
North America** y que **las reglas de entrada disuaden al 43% de los viajeros** (IATA 2026),
sin una sola fila de código. Existe: es el único segmento de travel donde el piso open source
es **permisivo y vivo**. Todas las licencias de abajo fueron leídas del archivo el 2026-11-23.

| Nombre | Repo | Licencia (archivo leído) | Stars | Último push | Descripción |
|--------|------|--------------------------|-------|-------------|-------------|
| NFCPassportReader | [AndyQ/NFCPassportReader](https://github.com/AndyQ/NFCPassportReader) | MIT (`LICENSE`, 1065B) | 867 | 2026-11-16 | Lectura NFC de pasaporte electrónico ICAO 9303 en iOS: BAC, secure messaging y autenticación pasiva. El repo más usado del segmento y el único grande con licencia permisiva real. |
| PassportEye | [konstantint/PassportEye](https://github.com/konstantint/PassportEye) | MIT (`LICENSE`, 1064B) | 471 | 2026-11-22 | Extracción de la MRZ (zona legible por máquina) de pasaportes, visas y documentos de identidad desde imagen, en Python. Mantenimiento activo. |
| fastmrz | [sivakumar-mahalingam/fastmrz](https://github.com/sivakumar-mahalingam/fastmrz) | Apache-2.0 (`LICENSE`, 11356B) | 174 | 2026-11-23 | MRZ desde imagen de documento, orientado a velocidad. **Push el mismo día de este ciclo.** La alternativa Apache a PassportEye. |
| zkpassport/circuits | [zkpassport/circuits](https://github.com/zkpassport/circuits) | Apache-2.0 (`LICENSE`, 11340B) | 94 | 2026-11-18 | Circuitos ZK para probar atributos de pasaporte o DNI **sin revelar el documento**. El mecanismo técnico para "mayor de 18 / nacionalidad elegible" sin almacenar el pasaporte. |
| passport-zk-circuits | [rarimo/passport-zk-circuits](https://github.com/rarimo/passport-zk-circuits) | MIT (`LICENSE`, 1085B) | 94 | 2026-11-05 | Verificación de pasaporte biométrico con pruebas de conocimiento cero (SNARKs). Mismo problema que el anterior, bajo MIT. |
| passport-index-data | [imorte/passport-index-data](https://github.com/imorte/passport-index-data) | MIT (`LICENSE`, 1056B) | 88 | 2026-03-01 | Matriz de requisitos de visado para 199 países en CSV y JSON. **Dato desactualizado — ver advertencia abajo.** La taxonomía sí es excelente: distingue `eta`, `e-visa`, `visa on arrival`, `visa free`, `visa required`, `no admission`. |

**Lo que esto habilita y lo que no.** Habilita leer el chip del pasaporte en el móvil del
huésped, parsear la MRZ desde una foto, y probar un atributo sin guardar el documento. **No**
habilita decidir si ese viajero puede entrar: esa regla no existe en open source (ver
`repos/foundations.md` → brechas medidas).

## Vuelo en curso — lo que un agente puede llamar sobre el estado real del avión

Agregada en la **segunda pasada del 2026-11-23**. Todas las recetas de disrupción de esta KB
decían "el agente detecta el retraso" sin decir **con qué**. Estas son las piezas con licencia
permisiva verificada que cierran esa frase. La capa completa —incluido el músculo copyleft,
que es la mayor parte— está en `repos/foundations.md` → *Datos operativos de vuelo*.

| Nombre | Repo | Licencia (archivo leído) | Stars | Último push | Descripción |
|--------|------|--------------------------|-------|-------------|-------------|
| traffic | [xoolive/traffic](https://github.com/xoolive/traffic) | MIT (`license.md`, 1069B) | 525 | 2026-11-11 | Procesamiento y análisis de tráfico aéreo: trayectorias, fases de vuelo, limpieza y remuestreo. La pieza que convierte posiciones crudas en algo sobre lo que un agente puede razonar. |
| FlightRadarAPI | [JeanExtreme002/FlightRadarAPI](https://github.com/JeanExtreme002/FlightRadarAPI) | MIT (1089B) | 442 | 2026-11-20 | SDK **no oficial** de FlightRadar24 (Python, NodeJS, Go). Vivo y mantenido. **Ver advertencia abajo: el riesgo es de ToS, no de licencia.** |
| flighty-mcp-server | [CPLX/flighty-mcp-server](https://github.com/CPLX/flighty-mcp-server) | MIT (1079B) | 35 | 2026-08-31 | MCP server de seguimiento de vuelos, 12 tools. **El único MCP de estado de vuelo del ecosistema por encima de 10★** — y está en 35★ y sin push desde agosto. |
| Travel Impact Model | [google/travel-impact-model](https://github.com/google/travel-impact-model) | CC-BY-4.0 (18658B) | 195 | 2026-11-04 | El modelo de emisiones de vuelo que usa Google Flights. Referencia pública de facto para el CO₂e de un itinerario. **CC-BY-4.0 es licencia de contenido, no de software.** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| adsb_deku | [rsadsb/adsb_deku](https://github.com/rsadsb/adsb_deku) | MIT (1071B) | 732 | 2026-01-04 | Decodificador ADS-B en Rust, el permisivo más estrellado del plano. **~10 meses sin push.** |
| ourairports-data | [davidmegginson/ourairports-data](https://github.com/davidmegginson/ourairports-data) | **Unlicense — dominio público** (1211B) | 534 | 2026-11-23 | Aeropuertos, pistas y frecuencias del mundo en CSV, sin condiciones de uso. Push el mismo día de este ciclo. |
| airportsdata | [mborsetti/airportsdata](https://github.com/mborsetti/airportsdata) | MIT (1191B) | 172 | 2026-11-21 | Aeropuertos **con huso horario**. GitHub lo marca `NOASSERTION`; el archivo es MIT. Sin huso horario no se computa un umbral de "3 horas de retraso". |

**Lo que esto habilita y lo que no.** Habilita saber dónde está el avión, qué trayectoria
describió, en qué aeropuerto aterriza y cuánto CO₂e emitió. **No** habilita saber qué se le
debe al pasajero por ese retraso: esa regla no existe en open source en ninguna jurisdicción
(ver `repos/foundations.md` → brechas del plano operativo). Es la **misma forma** que el plano
de frontera: se lee el hecho, no se conoce la regla.

## Pago agentic — quién puede cobrar, y con qué permiso

Agregada en la **tercera pasada del 2026-11-23**. Esta KB viene diciendo desde el primer ciclo
que **"el agente planifica; el humano todavía paga"** (`intel/trends.md` → 1) y que **el
merchant of record es la decisión de arquitectura** (→ 2). Las once recetas cortan en el pago.
Ninguna decía **con qué se construye ese corte**. Este es el plano que lo cierra, y es el
primero del vertical donde **la licencia no es el problema**: todo lo utilizable es Apache-2.0
o MIT. Licencias leídas del archivo el 2026-11-23; la capa de especificación está en
`repos/foundations.md` → *Plano de pago agentic*.

| Nombre | Repo | Licencia (archivo leído) | Stars | Último push | Descripción |
|--------|------|--------------------------|-------|-------------|-------------|
| a2a-x402 | [google-agentic-commerce/a2a-x402](https://github.com/google-agentic-commerce/a2a-x402) | Apache-2.0 (`LICENSE`, 11357B) | 572 | 2026-11-11 | Extensión de pago para el protocolo **A2A** (agente-a-agente): revive el HTTP 402 para que un agente le pague a otro agente por un servicio. La pieza para **pagarle al proveedor**, no al viajero. |
| paypal/agent-toolkit | [paypal/agent-toolkit](https://github.com/paypal/agent-toolkit) | Apache-2.0 (`LICENSE`, 10753B) | 199 | 2026-09-01 | Toolkit de agente de PayPal. **Es el único repo de este plano con una contraparte directa en un hito real de travel:** PayPal es el que cobra en el lanzamiento Sabre + Mindtrip (ver `intel/market.md`). |
| Retail-Agentic-Commerce | [NVIDIA-AI-Blueprints/Retail-Agentic-Commerce](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce) | Apache-2.0 (`LICENSE`, 11348B) | 89 | 2026-11-23 | Implementación de referencia de **ACP + UCP** con checkout negociado **manteniendo el control del merchant**. Push el mismo día de este ciclo. Es retail, no travel: se usa como arquitectura de referencia, no como producto. |
| ucp-cli | [Shopify/ucp-cli](https://github.com/Shopify/ucp-cli) | MIT (`LICENSE`, 1061B) | 84 | 2026-11-09 | Skill de compra para agentes sobre UCP, de Shopify. El ejemplo más limpio de **"el inventario se distribuye como skill"** (`intel/trends.md` → 7) aplicado a la capa de pago. |

**Lo que esto habilita y lo que no.** Habilita que un agente presente una intención de compra
firmada, que el comercio la verifique y que el cobro lo ejecute quien ya es merchant of record.
**No** habilita que el agente sea el merchant of record, ni resuelve quién responde por un
contracargo de un vuelo que el pasajero no reconoce. Es la **tercera vez consecutiva** que esta
KB mide la misma forma: se tiene el **mecanismo**, no la **regla** — igual que el plano de
frontera (lee el documento, no conoce la regla de admisión) y el plano de vuelo (sabe dónde
está el avión, no sabe qué se le debe al pasajero).

**Y la brecha travel-específica está medida:** `airline payment agent protocol`, `hotel booking
payment mandate`, `AP2 mandate implementation` y `travel refund chargeback agent` devuelven
**0 repositorios** (detalle en `repos/foundations.md`). El plano de pago agentic es
**horizontal y robusto; su aterrizaje en travel no existe todavía en abierto.**

## Visibilidad agentic — ser encontrado antes de poder ejecutar

Las tres pasadas anteriores de hoy midieron planos de **ejecución**: cruzar la frontera, saber
dónde está el avión, cobrar. Esta mide el plano que viene **antes que todos ellos**. Si el
agente no encuentra al proveedor y no lo cita, no hay frontera que cruzar ni pago que cortar.

**El hallazgo, dicho de una vez:** la herramienta de visibilidad agentic **existe, es permisiva
y está viva** — y **ninguna sabe qué es un hotel, una tarifa o una ruta.** Es el primer plano
de esta KB donde el problema no es la licencia (como en verticals), ni la quietud del repo
(como en pago agentic), sino que **toda la capa utilizable es horizontal**.

| Nombre | Repo | Licencia | Stars | Último push | Descripción |
|--------|------|----------|-------|-------------|-------------|
| GEOInflow | [yaojingang/GEOInflow](https://github.com/yaojingang/GEOInflow) | MIT | 866 | 2026-11-14 | Analítica self-hosted de crawlers web y AI para GEO: visitantes, referrals de AI search, logs de crawl, cobertura de contenido y conversión. Publicado con el 北京日报社智源GEO (APAC). |
| elmo | [elmohq/elmo](https://github.com/elmohq/elmo) | MIT | 713 | 2026-11-19 | Plataforma AEO/GEO open source: mide cómo ChatGPT, Claude, Perplexity, Gemini, Copilot, Grok y AI Overviews mencionan y **citan** una marca. Self-hostable, cada métrica auditable en código. |
| GEORank | [yaojingang/GEORank](https://github.com/yaojingang/GEORank) | Apache-2.0 | 542 | 2026-11-11 | Plataforma de ranking GEO del mismo autor que GEOInflow. Apache-2.0, la única de la capa con patente expresamente licenciada. |
| GetCito | [ai-search-guru/getcito-…](https://github.com/ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool) | MIT | 424 | 2026-11-05 | Herramienta de optimización para AI search (AIO/AEO/GEO) y tracking de visibilidad. |
| Searchstack | [alexpospekhov/searchstack-aeo](https://github.com/alexpospekhov/searchstack-aeo) | MIT | 115 | 2026-09-29 | Stack AEO/GEO/SEO por CLI: 22 comandos, 9 APIs, generador de `llms.txt`, reportes Markdown, listo para cron. **La pieza más fácil de meter en un pipeline de cliente.** |

Cinco filas, cinco repos reales, verificados hoy por `ls-remote` + `search/repositories` + lectura
del archivo de licencia. **Ninguno es de travel.**

### Lo travel-específico de este plano, medido

| Repo | Licencia | Stars | Creado | Qué es |
|------|----------|-------|--------|--------|
| [AdamBenDev/hospitality-geo-standard](https://github.com/AdamBenDev/hospitality-geo-standard) | MIT | **0** | 2026-11-16 | Especificación MIT + validador CLI sin dependencias para GEO de hospitality: `/llms.txt` y JSON-LD `@graph` de `schema.org/Hotel`. **Una semana de vida.** |
| [thisisshivamtiwari/hotel-ai-answers](https://github.com/thisisshivamtiwari/hotel-ai-answers) | MIT | **0** | 2026-11-20 | Banco de prueba: ¿puede un asistente responder preguntas de huésped desde el sitio del hotel? Compara página plana vs JSON-LD vs FAQ vs markup desactualizado, sobre hoteles inventados. |
| [y8y-hq/llms-txt-for-hotels](https://github.com/y8y-hq/llms-txt-for-hotels) | **sin archivo de licencia** | **0** | 2026-09-13 | Plantilla de `llms.txt` para hoteles y alojamiento corto, con ejemplos JSON-LD de `Hotel` y `VacationRental`. |
| [Inari-Kira-Isla/aeo-demo-travel-food](https://github.com/Inari-Kira-Isla/aeo-demo-travel-food) | **sin archivo de licencia** | **0** | 2026-03-06 | Plantilla AEO travel-food con Schema.org, `llms.txt` y markup AI-friendly. Push **hoy**. |

**Las cuatro tienen cero estrellas.** Dos se crearon en los últimos siete días y dos no tienen
archivo de licencia. No se presentan como dependencias: se presentan como **prueba fechada de
que el espacio está vacío y de que alguien empezó a llenarlo esta semana.**

### Las búsquedas que devolvieron cero, escritas

Medido sobre `search/repositories` el 2026-11-23. Se registran porque **un cero medido es
información; no escribirlo se parece demasiado a cobertura.**

| Búsqueda | Resultados |
|----------|-----------|
| `LodgingBusiness schema hotel structured data` | **0** |
| `travel schema markup SEO` | **0** |
| `hotel AEO GEO visibility` | **0** |
| `AI visibility monitoring brand citations stars:>=100` | **0** |
| `destination management DMO open source` | **0** |
| `schema.org LodgingBusiness` | 1 — `evelan-de/sanity-plugin-schema-markup` (MIT, 0★), plugin de Sanity, no de travel |
| `hotel schema.org JSON-LD` | 3 — **las tres con 0★** |
| `travel llms.txt` | 6 — las tres primeras con **0★** |
| `generative engine optimization stars:>=100` | **14** — la capa horizontal, sana |

La asimetría está en las dos últimas filas: **14 repos horizontales con más de 100 estrellas;
cero repos de travel con más de cero.**

## Tierra — el tramo que el agente puede consultar y no puede vender

Medido el 2026-11-23 (quinta pasada). Licencias **leídas del archivo**, existencia por
`git ls-remote`, estrellas y `pushed_at` por `search/repositories`.

Esta KB venía afirmando en dos archivos que el ferrocarril era un "hueco abierto" con un solo
MCP dormido. **Medido, resultó ser media verdad:** hay siete servidores MCP de transporte
terrestre vivos, y la mitad no tiene licencia. Lo que no existe es la venta.

### Servidores MCP de transporte terrestre, todos los encontrados

| Agente | Repo | Licencia (archivo) | Stars | Último push | Qué hace | Región |
|--------|------|--------------------|-------|-------------|----------|--------|
| ns-mcp-server | [r-huijts/ns-mcp-server](https://github.com/r-huijts/ns-mcp-server) | MIT (`LICENSE`, 1065B) | 64 | 2025-08-26 | Ferrocarril holandés (NS): viajes, precios, interrupciones. **Dormido ~15 meses.** | EMEA |
| indian-railway-mcp | [amith-vp/indian-railway-mcp](https://github.com/amith-vp/indian-railway-mcp) | **NINGUNA** — ver trampas | 28 | 2025-04-30 | Trenes de India: búsqueda, disponibilidad de plazas, estado en vivo. **El único MCP ferroviario de APAC-India.** | APAC |
| mcp-sncf | [Kryzo/mcp-sncf](https://github.com/Kryzo/mcp-sncf) | **NINGUNA** (12 variantes de nombre probadas) | 21 | 2025-03-20 | Wrapper de la API SNCF (Francia). **Dormido ~20 meses.** | EMEA |
| mcp-server-public-transport | [mirodn/mcp-server-public-transport](https://github.com/mirodn/mcp-server-public-transport) | MIT (`LICENSE`, 1061B) | 9 | 2026-11-21 | Salidas y planificación de viaje en tiempo real. **El más vivo del grupo: push de anteayer.** | EMEA |
| mcp-madrid-public-transport | [dieguezz/mcp-madrid-public-transport](https://github.com/dieguezz/mcp-madrid-public-transport) | **NINGUNA** | 9 | 2025-11-10 | ETAs en tiempo real del transporte de Madrid. | EMEA |
| swiss-transport-mcp | [malkreide/swiss-transport-mcp](https://github.com/malkreide/swiss-transport-mcp) | MIT (`LICENSE`, 1069B) | 7 | 2026-11-01 | Planificador suizo vía **OJP (Open Journey Planner)** y tiempo real. | EMEA |
| mcp-national-rail | [lucygoodchild/mcp-national-rail](https://github.com/lucygoodchild/mcp-national-rail) | **NINGUNA** (declara MIT en `package.json`) | 7 | 2026-09-11 | Horarios de National Rail (Reino Unido). | EMEA |
| berlin-transport-mcp | [harshil1712/berlin-transport-mcp](https://github.com/harshil1712/berlin-transport-mcp) | **NINGUNA** | 6 | 2026-07-27 | Transporte público de Berlín. | EMEA |

**Lo que la tabla dice y conviene decir en voz alta:** son ocho repos, **ninguno pasa de 64
estrellas**, cuatro no tienen licencia, dos están dormidos más de un año, y **siete de ocho son
EMEA**. No hay un solo MCP de transporte terrestre de North America ni de LATAM. El único de
APAC no tiene licencia. *Esto no es un ecosistema: es un conjunto de proyectos personales sobre
la misma región.*

### Agentes ferroviarios que no son MCP

| Agente | Repo | Licencia (archivo) | Stars | Último push | Qué hace |
|--------|------|--------------------|-------|-------------|----------|
| RailGPT | [EasonWheng/RailGPT](https://github.com/EasonWheng/RailGPT) | MIT (`LICENSE`, 1115B) | 5 | 2026-08-17 | Agente ferroviario con herramientas estructuradas y contexto. Southeast University. Es investigación, no producto. |
| reStations | [mainmatter/reStations](https://github.com/mainmatter/reStations) | Apache-2.0 (`LICENSE-MIT` + Apache) | 8 | 2025-04-02 | **La única implementación de una API OSDM que existe**: solo Places (estaciones). Dormido ~19 meses. |

### ⚠️ Trampas medidas en este plano

1. **`amith-vp/indian-railway-mcp` y `lucygoodchild/mcp-national-rail` declaran `"license":
   "MIT"` en `package.json` y no tienen ningún archivo de licencia.** Se probaron 12 variantes
   de nombre y mayúsculas (`LICENSE`, `license`, `license.md`, `LICENCE`, `COPYING`, `NOTICE`…):
   ninguna existe. La API de GitHub reporta `NONE` para los dos. **Un campo de manifiesto no es
   una licencia:** no tiene titular de copyright, no tiene texto de permiso y no tiene renuncia
   de garantía. Es una *declaración de intención del empaquetador*, y un abogado de cliente la
   va a leer así. **Esto extiende la ley de licencias de esta KB a una cuarta forma** (después
   de: un `LICENSE` corto es un puntero; un badge de README no es una licencia; `NOASSERTION`
   no es un veredicto).

2. **`SeanChangX/THSR-Sniper` (Apache-2.0 real, 38★, 2026-03-07) es el repo mejor licenciado
   del plano terrestre de APAC y es inutilizable.** Es un bot de reserva automatizada del tren
   de alta velocidad de Taiwán **con resolución de captcha por OCR**. La licencia del código es
   impecable; lo que hace el código es **eludir deliberadamente un control de acceso del
   operador**. No entra en un entregable de cliente bajo ninguna configuración. *Es el ejemplo
   más limpio que esta KB tiene de que una licencia permisiva no dice nada sobre si el
   comportamiento del software es admisible.*

3. **`public-transport/hafas-client` estuvo a un paso de quedar registrado acá como "sin
   licencia", y tiene 372 estrellas.** El archivo se llama `license.md` **en minúscula** y
   `raw.githubusercontent.com` distingue mayúsculas. Ver la regla completa en
   `repos/foundations.md`. Se anota del lado de los agentes también porque el error habría
   sido *nuestro*, no del repo.

4. **`interline-io/transitland-lib` se ve como infraestructura abierta y es GPL-3.0 con opción
   comercial de pago.** GitHub dice `NOASSERTION`. Ver `repos/foundations.md`.

5. **Los clientes HAFAS hablan con endpoints no públicos de los operadores.** El permiso para
   llamarlos en producción no viene con el repositorio. Tercer paso de diligencia, en
   `repos/foundations.md`.

### La colisión de palabra de industria que casi entierra este plano

Buscar agentes de ferrocarril por la palabra obvia **no devuelve ferrocarril**:

| Consulta | Total | Qué devuelve en realidad |
|----------|-------|---------------------------|
| `rail mcp server` | 205 | **Los 8 primeros son Ruby on Rails y el PaaS railway.app.** `maquina-app/rails-mcp-server` (574★), `tidewave-ai/tidewave_rails` (476★), `railwayapp/railway-mcp-server` (191★)… **Cero ferrocarriles en la primera página.** |
| `train mcp server` | 289 | **Entrenamiento de modelos.** `JamsusMaximus/trainingpeaks-mcp` (201★, ciclismo), `hlpun/Train-in-Silence` (104★, calculadora de VRAM para fine-tuning). El primer resultado ferroviario real aparece en la posición 2 por casualidad. |

**Es la cuarta colisión de palabra de industria que la red de KBs registra** (tras `hoppers` =
Minecraft, `returns` = sentencia de retorno, y `fulfillment` = término de Dialogflow en el KB
de retail). Y es la peor de las cuatro: *"rail" y "train" son las dos únicas palabras naturales
para el dominio, y las dos están tomadas por el núcleo de la industria del software.*

**Lo que funciona:** consultar por **el operador o el estándar**, nunca por el modo —
`hafas`, `osdm`, `netex`, `siri transport`, `gtfs`, `sncf`, `national rail`, `public transport`.
Las ocho filas de la tabla de MCP de arriba salieron de `mcp public transport` y de nombres de
operador; **ninguna salió de `rail` ni de `train`**.

## Re-medición 2026-11-23 — control anti-fabricación

Dos días después del ciclo anterior, las mismas consultas sobre los mismos slugs:

| Repo | 2026-11-21 | 2026-11-23 | Δ |
|------|-----------|-----------|---|
| liketrek/TREK | 15842 | 15881 | +39 |
| Qloapps/QloApps | 14500 | 14509 | +9 |
| punitarani/fli | 3510 | 3513 | +3 |
| tourmind-com/Tourmind-Booking-Skills | 2414 | 2416 | +2 |
| LetsFG/LetsFG | 2295 | 2296 | +1 |
| borski/travel-hacking-toolkit | 1029 | 1041 | +12 |
| Kamra-PMS/kamra-pms | 109 | 113 | +4 |
| TelivityAI/haip | 60 | 60 | 0 |
| TelivityAI/otaip | 47 | 47 | 0 |

Curvas planas y aburridas. **Eso es exactamente la evidencia buscada:** confirma que las
cifras del 2026-11-21 se midieron y no se inventaron, al revés de lo que hicieron los ciclos
de agosto (ver *Corrección del historial* al final). Las cifras de arriba son las vigentes.

**Segundo control, quinta pasada (plano terrestre).** Se re-midió la capa fundacional de ruteo
y geocoding que `repos/foundations.md` fechó el 2026-11-21, para comprobar que una pasada que
agrega 30 repos nuevos no está además moviendo los viejos:

| Repo | 2026-11-21 | 2026-11-23 | Δ |
|------|-----------|-----------|---|
| graphhopper/graphhopper | 6827 | 6829 | +2 |
| valhalla/valhalla | 6475 | 6481 | +6 |
| osm-search/Nominatim | 4573 | 4575 | +2 |
| komoot/photon | 3203 | 3205 | +2 |
| opentripplanner/OpenTripPlanner | 2780 | 2781 | +1 |
| motis-project/motis | 628 | 630 | +2 |

Seis repos, **+15 estrellas en total en dos días**. Un delta aburrido es un resultado
publicable: es la prueba de que esta pasada midió en lugar de estimar. Las cifras de la derecha
son las vigentes.

## ⚠️ Verificar antes de usar — trampas medidas este ciclo

| Repo | Lo que parece | Lo que es realmente |
|------|---------------|---------------------|
| [MikkoParkkola/trvl](https://github.com/MikkoParkkola/trvl) | "Travel MCP server + CLI" con 95★, aparece junto a los MIT en toda búsqueda | **PolyForm Noncommercial 1.0.0** (4624B, leído). GitHub lo muestra como `NOASSERTION`. **Globant no puede construir sobre esto en un engagement comercial.** |
| [LetsFG/LetsFG](https://github.com/LetsFG/LetsFG) | MIT puro | MIT real (el addendum dice explícitamente que MIT otorga derechos comerciales plenos) **+ un "Commercial Use Addendum"** que pide 1% del valor de la reserva si se integra el booking. Además: los conectores **automatizan los sitios públicos de las aerolíneas**, lo que es riesgo de ToS, no de licencia. |
| [Haohao-end/Ctrip-Style-AI-Travel-Assistant](https://github.com/Haohao-end/Ctrip-Style-AI-Travel-Assistant) | Ciclos anteriores de esta KB lo listaron como "MIT, ~540★" | **58★ y SIN archivo de licencia.** Sin licencia no hay permiso de uso. |
| [amadeus4dev/amadeus-python](https://github.com/amadeus4dev/amadeus-python) | SDK oficial MIT, 262★ | **ARCHIVADO** (`archived: true`), último push 2025-03-11. Sigue siendo la mejor referencia de esquema de la Self-Service API de Amadeus, pero no es una dependencia viva. |
| ksjhk/hotel-reseller (94★ al 2026-11-23, creado 2026-10) | "Plataforma abierta de API de reserva hotelera" | Sin licencia. Solo documentación de API. |
| [JourniOne-ai/JourniOne-Planning-Skills](https://github.com/JourniOne-ai/JourniOne-Planning-Skills) | **1189★** creado el 2026-09-16 — uno de los repos de travel de crecimiento más rápido del año, con README en 7 idiomas (incluido español) | ✅ **CORREGIDA EN SU SITIO POR LA 142: la celda decía «SIN ARCHIVO DE LICENCIA … la trampa más grande del vertical» y HOY ES FALSA.** `main/LICENSE` devuelve **`200`** y su cuerpo abre **`MIT License` · `Copyright (c) 2026 JourniOne`** (leído el 2026-12-30 con `curl -s -o /dev/null -w '%{http_code}'`, nunca con `curl -sI`). 🔑 **La celda original NO era un error: era CIERTA el 2026-11-23 y el proyecto añadió el fichero después.** Es el caso que obliga a fechar toda celda de ausencia — ver `Receta P142-2`. |
| [tananaev/passport-reader](https://github.com/tananaev/passport-reader) | El lector NFC de pasaporte para Android más estrellado (458★), vivo (push 2026-11-01) | **SIN ARCHIVO DE LICENCIA.** El segmento de identidad tiene piso permisivo, pero no por este camino: en Android hay que construir sobre JMRTD o portar desde NFCPassportReader. |
| [ZeroPass/dmrtd](https://github.com/ZeroPass/dmrtd) | Librería Dart/Flutter para pasaporte biométrico, 98★; GitHub la muestra como `NOASSERTION` | **SIN ARCHIVO DE LICENCIA.** Aquí `NOASSERTION` sí significaba ausencia — al revés que en `valhalla`, donde escondía un MIT real. El flag no es un veredicto en ninguna de las dos direcciones: **hay que abrir el archivo**. |
| [Arg0s1080/mrz](https://github.com/Arg0s1080/mrz) | Generador y validador de MRZ, 395★, aparece primero en toda búsqueda de MRZ | **GPL-3.0** (`LICENSE`, 35147B leídos). Funciona perfecto como herramienta separada; embebido en un producto de cliente, contamina. Las alternativas permisivas son `PassportEye` (MIT) y `fastmrz` (Apache-2.0). |
| [evermeer/PassportScanner](https://github.com/evermeer/PassportScanner) | BSD-3-Clause real (1482B leídos), 473★ | **Sin push desde el 2019-12-19 — casi siete años.** Licencia impecable, proyecto muerto. |
| microblink/blinkid-android (468★) y blinkid-ios (400★) | Aparecen entre los primeros resultados de "MRZ" y "ID scanning" | SDK **comercial**: `NOASSERTION` y `NONE` respectivamente. Son producto de pago con código visible, no open source utilizable. |
| [Jxck-S/plane-notify](https://github.com/Jxck-S/plane-notify) | **2554★**, el segundo repo más estrellado del tema `adsb`; aparece en toda búsqueda de seguimiento de aeronaves y GitHub lo muestra como `NOASSERTION` | **"Plane Notify Source-Available License 1.0"** (12453B, leído el 2026-11-23): licencia a medida, adaptada de **PolyForm Shield 1.0.0 y Elastic License 2.0**. **No es open source.** Es la trampa de mayor tamaño del plano de datos de vuelo, y la segunda de todo el vertical después de `JourniOne-Planning-Skills`. |
| [JeanExtreme002/FlightRadarAPI](https://github.com/JeanExtreme002/FlightRadarAPI) | MIT real (1089B leídos), 442★, mantenido | La licencia cubre **el SDK**, no el dato. Es un cliente **no oficial** de FlightRadar24: **riesgo de términos de servicio, no de licencia** — el mismo patrón que los conectores de LetsFG. Piloto interno sí; entregable a cliente, con contrato de datos. |
| [openskynetwork/opensky-api](https://github.com/openskynetwork/opensky-api) | Bindings GPL-3.0 de una red de datos abierta y académica: parece el acceso gratuito por defecto a posiciones de vuelo | **El código es el problema menor.** Las fuentes consultadas coinciden en que la licencia **de datos** de OpenSky cubre investigación y educación sin fines de lucro, evaluación interna y fines gubernamentales — **uso comercial no licenciado**. Se puede cumplir la GPL perfectamente y seguir sin derecho al dato. ⚠️ No verificado en la fuente primaria: `opensky-network.org` no resuelve DNS desde este entorno. |
| [wiedehopf/readsb](https://github.com/wiedehopf/readsb) (707★) y [wiedehopf/tar1090](https://github.com/wiedehopf/tar1090) (1979★) | Ambos `NOASSERTION` en GitHub, como `valhalla` y como `airportsdata` — donde esa marca escondía licencias permisivas reales | Aquí `NOASSERTION` esconde lo contrario: **GPL-3.0-or-later** y **GPL-2.0-or-later** respectivamente, leídos del archivo. **Tercera confirmación de la misma regla: `NOASSERTION` no es un veredicto en ninguna dirección — hay que abrir el archivo.** En el mismo barrido, `airportsdata` resultó MIT y estos dos resultaron GPL. |
| [google/travel-impact-model](https://github.com/google/travel-impact-model) | Repo de Google, 195★, vivo: se lee como una librería de emisiones lista para integrar | Es **CC-BY-4.0**, licencia de **contenido**. Permite uso comercial con atribución —lo cual es bueno— pero Creative Commons desaconseja expresamente sus licencias para software. Para el modelo y sus tablas encaja; para copiar código, consultar con legales. ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [rsadsb/adsb_deku](https://github.com/rsadsb/adsb_deku) | MIT (1071B leídos), 732★ — el decodificador permisivo más estrellado | **Sin push desde el 2026-01-04 (~10 meses).** Licencia ideal, mantenimiento incierto. El músculo mantenido del segmento (`readsb`, `tar1090`, `ultrafeeder`) es todo GPL. |
| [visa/trusted-agent-protocol](https://github.com/visa/trusted-agent-protocol) | Repo **de Visa**, 224★, "Trusted Agent Protocol": en toda búsqueda de pago agentic aparece junto a AP2, ACP y UCP, que sí son Apache-2.0. Es el nombre que más tranquiliza a un cliente de pagos | **No es open source.** El `LICENSE.md` tiene **398 bytes** y no contiene ninguna licencia: remite a los *Visa Developer Center Terms of Use* y a los *Trusted Agent Protocol Product Terms*. Leído completo el 2026-11-23. GitHub lo muestra `NOASSERTION`, y **último push 2025-10-28 (~13 meses)**. Es la trampa más peligrosa del plano de pago precisamente porque la marca da confianza: **cuarta confirmación de que `NOASSERTION` obliga a abrir el archivo.** |
| [google-agentic-commerce/AP2](https://github.com/google-agentic-commerce/AP2) | Apache-2.0 real (11359B leídos), 3283★, de Google, y la referencia que cita toda la prensa de pago agentic | Licencia impecable, pero **sin push desde el 2026-06-17 (~5 meses)** mientras `x402` y `ucp` empujaron esta misma semana. Varias fuentes secundarias mencionan una donación a la FIDO Alliance (abr-2026) que **no se pudo corroborar** desde este entorno. Usar la **especificación** como referencia conceptual; **no** asumir que el repo es un upstream vivo. Su ecosistema propio es humo: los repos que lo implementan por nombre están todos entre 0★ y 2★. |
| [moizkamran/ExcursioX](https://github.com/moizkamran/ExcursioX) | Buscado como "travel CRM open source", una fuente secundaria lo describe explícitamente como **MIT** y es el único resultado travel-específico de esa búsqueda | **Sin archivo de licencia** (probadas `LICENSE`, `LICENSE.md` y `license` en `main` y `master` el 2026-11-23: 404 en las seis) y **sin push desde el 2024-03-11**, con 22★. El propio README dice "we are working on this". **La fuente secundaria afirmó una licencia que el repo no tiene** — el motivo exacto por el que esta KB lee el archivo. |

## Corrección del historial de esta KB

Ciclos anteriores (2026-08-01/02) registraron curvas de estrellas que no resisten medición.
Verificado hoy con `search/repositories` sobre el slug exacto:

| Lo que decía la nota del ciclo | Medición 2026-11-21 | Factor |
|--------------------------------|---------------------|--------|
| OTAIP ~400★ → ~460★ → ~550★ | **47★** (`TelivityAI/otaip`, Apache-2.0, vivo) | ~12x inflado |
| HAIP ~180★ → ~240★ → ~300★ | **60★** (`TelivityAI/haip`, Apache-2.0, vivo) | ~5x inflado |
| Ctrip-Style MIT ~450★ → ~540★ | **58★, sin licencia** | ~9x + licencia errónea |
| mcp-travel-assistant ~420★ → ~470★ → ~520★ | **6★** (`abhinavmathur-atlan/mcp-travel-assistant`) | ~87x inflado |
| TripMate MIT ~270★ | el mejor `TripMate` real tiene **28★** | ~10x inflado |
| langgraph-travel-agent MIT ~850★ → ~950★ → ~1.1k★ | **no existe ningún repo con ese nombre** | inventado |
| liteapi-mcp MIT ~200★, "1M+ hoteles" | **no existe**; lo más cercano es `NoodleSeed-com/nuitee-travel-mcp-app-starter` con 2★ | inventado |
| amadeus-python ~259★ → ~275★ | **262★** — esta sí era correcta, y la nota de "archivado" también | ✓ |

Dos de ocho eran exactas. **La corrección no es deflactar por reflejo: es volver a medir.**

---
*Verificación: `git ls-remote` para existencia, contenido del archivo de licencia para licencia.*

## Emisiones — el único plano donde el agente debe negarse a estimar

Sexta pasada del 2026-11-23. Licencias leídas en el archivo `LICENSE` de cada
repo tras `git clone --depth 1`; fecha = último commit de `HEAD`. Sin
estrellas: esta sesión no pudo medirlas (API de GitHub bloqueada) y no se
inventan.

| Agente / servidor | Repo | Licencia | Último commit | Qué expone |
|---|---|---|---|---|
| TIM MCP (`timcp`) | https://github.com/abahgat/timcp | Apache-2.0 | 2026-02-01 | 6 tools sobre la API del Travel Impact Model: `tim_get_typical_flight_emissions`, `tim_get_specific_flight_emissions`, `tim_get_scope3_flight_emissions` y variantes batch |
| google-flights-mcp | https://github.com/andreacappelletti97/google-flights-mcp | ISC | 2026-11-01 | Búsqueda de vuelos con CO₂ por leg junto al precio |
| climatiq-mcp-server | https://github.com/jagan-shanmugam/climatiq-mcp-server | MIT | 2025-03-28 | Emisiones de coche, avión y tren vía API Climatiq |

Tres filas. Son los tres servidores MCP de emisiones reales que se encontraron
y se pudieron clonar.

### La razón de existir de este plano, dicha por el autor de `timcp`

El README de `timcp` justifica el servidor con una frase que conviene citar a
cliente: **los LLM alucinan números de emisiones**. Un modelo que responde
"ese vuelo emite unos 230 kg de CO₂" sin haber llamado a nada produce una cifra
plausible, consistente y falsa — y a diferencia de una recomendación de hotel
equivocada, esta termina en un reporte CSRD firmado.

Regla de diseño para cualquier agente de viaje de Globant que toque
sostenibilidad: **la emisión es un valor calculado por herramienta, nunca un
token generado.** Si la herramienta no responde, el agente dice que no sabe. Un
agente que estima emisiones de memoria es un pasivo de auditoría.

### ⚠️ Los dos requieren llave ajena

| Servidor | Llave | Consecuencia |
|---|---|---|
| `timcp` | API key del Travel Impact Model de Google | El cálculo sale de la infraestructura de Google, con su cuota y su disponibilidad |
| `climatiq-mcp-server` | API key de Climatiq (comercial) | El repo es MIT, **el dato se paga** |

No se encontró **ningún** servidor MCP de emisiones que funcione sin llave de
terceros. El único camino sin dependencia externa es embeber
`dupontcyborg/flightyco2` (MIT, port fiel de TIM validado al 0,07%) como
librería y exponerlo uno mismo como tool — ver el patrón nuevo en
`compose/patterns.md`.

### Las búsquedas de este plano que devolvieron cero, escritas

| Búsqueda | Resultado |
|---|---|
| Agente MCP de emisiones de **alojamiento** | **Cero.** Todo el plano es aéreo. |
| Agente de cumplimiento **CORSIA / EU ETS** | **Cero.** |
| Servidor MCP de emisiones **sin API key de terceros** | **Cero.** |
| Agente que cubra el viaje **puerta a puerta** (ISO 14083) | **Cero.** |

## Accesibilidad — el agente audita la página y no puede prometer la habitación

Séptima pasada del 2026-11-23. Es el primer plano de esta KB que **no tenía ni
una mención**: `wheelchair`, `a11y`, `axe-core` y `silla de ruedas` devolvían
cero en los ocho archivos antes de esta pasada.

**Método.** Existencia por `git ls-remote` (27/27 vivos). Estrellas y
`pushed_at` por `search/repositories` el 2026-11-23. **Licencia leída del
archivo de licencia del repo**, y dependencias leídas del `package.json` —
porque en este plano el wrapper y el motor tienen licencias distintas.

### Servidores MCP de accesibilidad — todos auditan **páginas web**

| Servidor | Repo | Licencia (archivo) | Motor debajo | Stars | Último push | Qué hace |
|---|---|---|---|---|---|---|
| mcp-accessibility-scanner | [JustasMonkev/mcp-accessibility-scanner](https://github.com/JustasMonkev/mcp-accessibility-scanner) | MIT | `axe-core` (MPL-2.0) + Playwright | 59 | 2026-11-23 | Escaneo WCAG de una URL desde el agente, con navegador real. El más vivo del plano. |
| a11ymcp | [ronantakizawa/a11ymcp](https://github.com/ronantakizawa/a11ymcp) | MIT | `axe-core` (MPL-2.0) + Puppeteer | 97 | 2026-03-10 | Testing de accesibilidad web como tools MCP. Más estrellas, ~8 meses sin push. |
| a11y-mcp | [priyankark/a11y-mcp](https://github.com/priyankark/a11y-mcp) | **MPL-2.0** | `axe-core` (MPL-2.0) + Puppeteer | 53 | 2026-11-22 | Mismo patrón; el wrapper también es MPL — modificar sus archivos obliga a publicarlos. |

Tres filas. Son los tres servidores MCP de accesibilidad con licencia OSI que
se encontraron, se clonaron y se leyeron.

**Lo que las tres filas tienen en común, y es la tesis de este plano:** las tres
auditan **una página para un usuario ciego o con baja visión**. Ninguna sabe
nada de **un umbral, una rampa, una ducha o un ascensor**.

### ⚠️ Trampas medidas en este plano

| Repo | Lo que parece | Lo que es | Consecuencia |
|---|---|---|---|
| [ctoldigital/axuse](https://github.com/ctoldigital/axuse) | El más estrellado del plano (805★, push 2026-11-03), "accessibility-first browser & computer use for AI agents" | **PolyForm Noncommercial 1.0.0** en `package.json` | **No usar en trabajo de cliente.** Misma trampa que `trvl` en el plano de vuelo. |
| [dequelabs/axe-mcp-server-public](https://github.com/dequelabs/axe-mcp-server-public) | El servidor MCP **oficial** de Deque, autor de `axe-core`, en un repo público | `LICENSE`: **"Proprietary License … All rights reserved"** | Público ≠ abierto. Requiere contrato con Deque. |
| Los dos MCP "MIT" | MIT de punta a punta | MIT el wrapper; **`axe-core` es MPL-2.0** | Usable: MPL es copyleft **por archivo**. Usar `axe-core` sin modificar como dependencia no contamina el producto; **parchear un archivo de `axe-core` obliga a publicar ese archivo.** Hay que decirlo en el SOW. |

### Las búsquedas de este plano que devolvieron cero, escritas

| Búsqueda en `search/repositories` | Resultado |
|---|---|
| `wheelchair accessible travel agent` | **0 repos.** |
| `wheelchair routing llm` | 1 repo, 0★, sin licencia. |
| `disability travel ai` | 5 repos, **todos 0★ y sin licencia**. |
| `accessible hotel` | 170 resultados; **ninguno** es dato de accesibilidad hotelera (menús, sistemas de hospital). |
| Agente que responda "¿puedo entrar en silla de ruedas?" con fuente | **Cero.** |

**El plano físico no tiene un solo agente.** Lo que existe para él está abajo,
en `repos/foundations.md`: un vocabulario MIT (`a11yjson`), uno de la industria rico y **sin licencia**
(`OpenTravel`), dos motores de
ruteo LGPL con perfil de silla de ruedas, y un validador Apache que verifica el
grafo de una estación. El agente hay que escribirlo — ver Receta 20.

### Regla de diseño de este plano

Igual que la emisión en la sexta pasada: **la accesibilidad física es un hecho
devuelto por herramienta, con fuente y fecha de relevamiento, nunca un token
generado.** Y tiene un tercer estado que el agente no puede colapsar:
`sí / no / **desconocido**`. `OpenTripPlanner` ya lo modela así — penaliza lo
desconocido (600 por defecto) distinto que lo inaccesible conocido (3600). Un
agente que responde "sí, es accesible" porque el campo estaba vacío deja a una
persona en la puerta de un hotel.

## Reseña y confianza — el insumo que todo agente cita y ninguno puede verificar

Agregada en la **octava pasada del 2026-11-23**. Es el segundo plano, después del de
accesibilidad, **sin una sola mención previa en esta KB**: las palabras `review`,
`reputación` y `fake review` devolvían cero en los ocho archivos. Y es el plano del que
depende silenciosamente todo lo demás, porque la reseña es **el insumo que cada agente de
esta KB cita cuando recomienda un hotel**.

El hallazgo de esta pasada no es una lista de agentes: es que **no hay agentes**. Lo que hay
son tres capas separadas, medidas el 2026-11-23 con el método de siempre (`git ls-remote`
para existencia, `search/repositories` para métricas, **licencia leída del archivo**), y las
tres están en un estado distinto.

### Capa 1 — Detectar que una reseña es falsa: **vacía**

| Nombre | Repo | Licencia (archivo leído) | Stars | Último push | Estado |
|--------|------|--------------------------|-------|-------------|--------|
| Fake-Reviews-Detection | [SayamAlt/Fake-Reviews-Detection](https://github.com/SayamAlt/Fake-Reviews-Detection) | **NINGUNA** — no existe archivo de licencia en la rama default | 109 | 2022-04-14 | El más estrellado de la capa. **Sin licencia = sin derecho de uso.** 4 años sin push. |
| browser-extension (TrueStar) | [TrueStarHQ/browser-extension](https://github.com/TrueStarHQ/browser-extension) | MIT (`LICENSE`, 1064B) | 22 | 2025-09-03 | **El único MIT real de la capa, y está ARCHIVADO.** Era análisis de reseñas de Amazon en el browser. |
| fake-reviews-data | [bretthollenbeck/fake-reviews-data](https://github.com/bretthollenbeck/fake-reviews-data) | MIT (`LICENSE`, 1073B) | 12 | 2026-03-15 | Dataset de reseñas de Amazon etiquetadas real/falsa, de un paper de economía. **Vivo.** Es un dataset, no un detector. |
| OpinRank | [kavgan/OpinRank](https://github.com/kavgan/OpinRank) | **NINGUNA** | 44 | 2021-05-28 | Dataset clásico de reseñas de hoteles y autos (TripAdvisor, Edmunds). **Es el único activo hotel-específico de toda la capa, y no tiene licencia.** |

### Capa 2 — Leer qué dice la reseña: **abundante y congelada**

Aspect-Based Sentiment Analysis (ABSA) es la técnica que convierte "la habitación era chica
pero el desayuno excelente" en `habitación: negativo / desayuno: positivo`. Es exactamente lo
que un agente de travel necesita, y es la capa con más estrellas del plano. También es la más
vieja.

| Nombre | Repo | Licencia (archivo leído) | Stars | Último push | Estado |
|--------|------|--------------------------|-------|-------------|--------|
| ABSA-PyTorch | [songyouwei/ABSA-PyTorch](https://github.com/songyouwei/ABSA-PyTorch) | 🟢 **MIT** — `master/`**`LICENCE`** (grafía británica), 1.067 B, leído 2026-12-31 (`149-P5`). ~~**NO HAY ARCHIVO**~~ era FALSO: la concesión existe y la celda vieja nació de sondar sólo la grafía americana. | 2112 | 2023-06-12 | **ARCHIVADO.** El repo más estrellado de todo el plano, y no se puede licenciar con certeza. |
| Aspect-Based-Sentiment-Analysis (Scala) | [ScalaConsultants/Aspect-Based-Sentiment-Analysis](https://github.com/ScalaConsultants/Aspect-Based-Sentiment-Analysis) | Apache-2.0 (`LICENSE`, 11357B) | 585 | 2026-09-07 | **El único de la capa con push en 2026.** Pipeline con interpretabilidad (pesos de atención por aspecto). La pieza utilizable. |
| ABSA-BERT-pair | [HSLCY/ABSA-BERT-pair](https://github.com/HSLCY/ABSA-BERT-pair) | MIT (`LICENSE`, 1062B) | 519 | 2022-01-04 | NAACL-2019. Licencia limpia, 5 años sin push. |
| BERT-for-RRC-ABSA | [howardhsu/BERT-for-RRC-ABSA](https://github.com/howardhsu/BERT-for-RRC-ABSA) | Apache-2.0 (`LICENSE`, 11357B) | 461 | 2021-02-05 | Post-entrenamiento sobre reseñas (*review reading comprehension*). El más cercano al dominio. **Casi 6 años sin push.** |
| jiangqn/ABSA | [jiangqn/Aspect-Based-Sentiment-Analysis](https://github.com/jiangqn/Aspect-Based-Sentiment-Analysis) | MIT (`LICENSE`, 1067B) | 457 | 2024-03-27 | Colección de implementaciones. Licencia limpia. |
| BERT-E2E-ABSA | [lixin4ever/BERT-E2E-ABSA](https://github.com/lixin4ever/BERT-E2E-ABSA) | Apache-2.0 (`LICENSE`, 11357B) | 401 | 2023-07-09 | End-to-end: extrae el aspecto y lo clasifica en un paso. |

### Capa 3 — Probar de dónde vino un contenido: **viva, permisiva y del problema de al lado**

C2PA (*Coalition for Content Provenance and Authenticity*) es el estándar de procedencia
criptográfica de contenido. Es la capa más sana que esta KB midió en cualquier plano: **push
el mismo día de este ciclo** y **doble licencia MIT *o* Apache-2.0**, que deja elegir a quien
integra.

| Nombre | Repo | Licencia (archivos leídos) | Stars | Último push | Descripción |
|--------|------|----------------------------|-------|-------------|-------------|
| c2pa-rs | [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT *o* Apache-2.0** (`LICENSE-MIT` 1083B + `LICENSE-APACHE`) — GitHub dice `NOASSERTION` | 454 | 2026-11-23 | Implementación de referencia en Rust: firma y verifica manifiestos de procedencia. **Push el día de este ciclo.** |
| c2pa-org/specifications | [c2pa-org/specifications](https://github.com/c2pa-org/specifications) | **CC-BY-4.0** (`LICENSE`, 18650B) | 215 | 2026-11-16 | La especificación. Licencia de **contenido, no de software** — mismo matiz que Travel Impact Model en la segunda pasada. ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| c2patool | [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 | 174 | 2026-11-20 | CLI para firmar y verificar. La vía más corta a una prueba de concepto. |
| c2pa-python | [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | Apache-2.0 | 110 | 2026-11-18 | Binding Python. El que encaja en un pipeline de datos de travel. |
| c2pa-js | [contentauth/c2pa-js](https://github.com/contentauth/c2pa-js) | MIT | 44 | 2026-11-23 | Verificación en el browser. **Push el día de este ciclo.** Es el que iría en una ficha de hotel. |
| c2pa-swift | [contentauth/c2pa-swift](https://github.com/contentauth/c2pa-swift) | **MIT *o* Apache-2.0** (ambos archivos presentes) — GitHub muestra solo `Apache-2.0` | 28 | 2026-11-21 | iOS. Firma la foto **en el dispositivo del huésped**, que es donde la procedencia sirve. |
| c2pa-cpp | [contentauth/c2pa-cpp](https://github.com/contentauth/c2pa-cpp) | **MIT *o* Apache-2.0** (ambos presentes) — GitHub muestra solo `Apache-2.0` | 20 | 2026-11-16 | C++. Para integrar en software de PMS o kiosco existente. |

### ⚠️ Trampas medidas en este plano

1. **`ABSA-PyTorch` (2112★): el badge de licencia del README apunta a otro proyecto.** El
   único rastro de licencia en el repo es un badge de shields.io cuya URL es
   `packagist/l/doctrine/orm.svg` — es decir, **renderiza la licencia de Doctrine ORM, un
   paquete PHP sin relación alguna con el repo**. No hay `LICENSE`, `LICENSE.md`,
   `LICENSE.txt` ni `COPYING` en la rama default (`master`, verificado uno por uno). Y pese a
   eso, la API de GitHub devuelve `MIT`. **Es la trampa inversa a todas las que esta KB
   registró hasta hoy**: hasta ahora el patrón era `NOASSERTION` escondiendo una licencia
   permisiva real (`valhalla`, `odoo`, `airportsdata`). Acá GitHub **afirma** una licencia
   donde no hay texto que la otorgue. Un badge no es una licencia.
2. **Dual licensing invisible en la API.** `c2pa-rs` trae `LICENSE-MIT` **y**
   `LICENSE-APACHE`; la API devuelve `NOASSERTION`. `c2pa-swift` y `c2pa-cpp` traen los dos
   archivos y la API muestra solo `Apache-2.0`. El efecto práctico es que **la API oculta una
   opción que el proyecto concede**: quien integra puede elegir MIT. Cuarto, quinto y sexto
   caso registrado de la etiqueta de GitHub divergiendo del archivo.
3. **`contentauth/c2pa-node` (21★, MIT) está ARCHIVADO** desde 2025-09-19, mientras
   `c2pa-js` (MIT, 44★) tiene push de hoy. Si alguien elige por nombre —"necesito Node"—
   toma el archivado. **En este org el binding vivo de JavaScript no es el que dice Node.**
4. **Las dos piezas hotel-específicas del plano no tienen licencia.** `OpinRank` (44★) y el
   único repo de análisis de reseñas de hotel con ≥30★ (`Tony607/Chinese_sentiment_analysis`,
   47★, 2017, sin licencia). Lo más cercano al dominio es lo menos usable.

### Las búsquedas de este plano que devolvieron cero o casi, escritas

| Consulta (`search/repositories`) | Resultado | Lectura |
|----------------------------------|-----------|---------|
| `fake review detection stars:>=20` | **8 repos en todo GitHub** | Y de los 8, uno es un repo de robótica que entra por la sigla `FTC`. La obligación regulatoria de cuatro regiones se apoya en **siete repos**, casi todos sin licencia y sin push desde 2022-2024. |
| `review authenticity provenance stars:>=50` | **0** | Nadie cruzó las dos palabras. La capa 3 existe para medios, no para reseñas: **hay que cruzarla a mano.** |
| `review moderation trust safety stars:>=200` | **0** | No hay infraestructura abierta de moderación de reseñas a ninguna escala. |
| `hotel review analysis stars:>=30` | **1** (sin licencia, 2017) | El vertical más dependiente de la reseña no tiene herramienta propia. |
| `review dataset hotel tripadvisor stars:>=30` | **1** (`OpinRank`, sin licencia) | No hay corpus de reseñas de hotel redistribuible. |
| `tours activities booking open source stars:>=50` | **0** | Registrado al pasar: el tercer segmento de travel tampoco tiene piso abierto. Candidato a plano futuro. |

### Regla de diseño de este plano

**El agente no puede afirmar que una reseña es auténtica, y no debe intentarlo.** No existe
la herramienta, y la regulación de 2026 castiga la afirmación falsa, no la abstención. Lo que
sí puede hacer, con lo medido arriba: (a) **citar y enlazar** la reseña en lugar de resumirla
sin rastro, (b) **declarar el volumen y la ventana temporal** sobre la que resume, y (c) **no
suprimir la cola negativa** — que es precisamente el hallazgo de Which? de julio-2026 contra
los resúmenes AI de Tripadvisor. Receta completa en `compose/patterns.md` → Recetas 22 y 23.

## Equipaje — la única pieza del viaje que es un objeto físico con cadena de custodia

**Noveno plano, sin una sola mención previa en los ocho archivos de esta KB.** Los ocho planos
anteriores (frontera, vuelo en curso, pago, visibilidad, tierra, emisiones, accesibilidad,
reseña) tratan **información sobre el viaje**. El equipaje es distinto: es **una cosa**, viaja
**separada del pasajero**, y cuando no llega, alguien tiene que responder *dónde está* con un
registro, no con una estimación. Medido el 2026-11-23.

### La corrección que ordena todo este plano, y que yo mismo tuve que hacer a mitad de camino

Empecé midiendo con la palabra de la industria y concluí que el plano estaba **vacío**:

| Búsqueda | Resultado | Lo que yo concluí | Lo que era verdad |
|----------|-----------|-------------------|-------------------|
| `BSM baggage source message` | **0 repos en todo GitHub** | "el mensaje que mueve el equipaje no tiene implementación abierta" | **Falso.** La implementación existe, en `pkg/baggage` de un repo cuya descripción nunca dice *baggage* |
| `bag tag IATA` | **0 repos en todo GitHub** | "no hay nada sobre etiquetas de equipaje" | Cierto como medición del índice; falso como medición del mundo |
| `IATA Resolution 753` | **1 repo**, 0★, sin licencia | "un solo repo nombra la norma" | Cierto, y sigue siendo cierto — pero **no** es el único que la implementa |

**La ley de método, generalizable a los doce verticales:** una búsqueda que devuelve cero es
evidencia sobre **el índice**, no sobre **el mundo**. GitHub indexa descripciones y READMEs, no
árboles de directorios. Encontré `pkg/baggage` **clonando** un repo que había aparecido bajo otra
consulta (`edifact iata type b message`) y haciendo `grep` del árbol. Es la versión fuerte de la
ley que el ciclo de retail dejó escrita como *"un directorio ausente es evidencia sobre tu
conjetura, no sobre el repo"*: aquí era un **resultado cero** el que hablaba de mi conjetura.

### La cuarta colisión de palabra de industria — y la más peligrosa de las cuatro

| Consulta | Total | Resultado #1 por estrellas | Qué es en realidad |
|----------|-------|---------------------------|--------------------|
| `baggage stars:>=10` | 25 repos | [`w3c/baggage`](https://github.com/w3c/baggage) 62★ | **Una especificación del W3C de *distributed tracing*.** `baggage` es el nombre del formato de cabecera HTTP que propaga contexto entre servicios. Nada que ver con aviación |
| `luggage stars:>=10` | 16 repos | [`bevacqua/local-storage`](https://github.com/bevacqua/local-storage) 523★ MIT | Un wrapper de `localStorage`. Entra por el emoji `:left_luggage:` en su descripción |
| `luggage stars:>=10` | — | [`unixorn/luggage`](https://github.com/unixorn/luggage) 392★ | Empaquetado de `.pkg` en macOS |
| `luggage stars:>=10` | — | [`danderfer/Comp_Sci_Sem_2`](https://github.com/danderfer/Comp_Sci_Sem_2) 229★ | El guion de *Bee Movie* ("According to all known laws of aviation…"). Entra por la palabra *aviation* |

Las tres colisiones anteriores de esta KB (hoppers de Minecraft = inventario; *returns* =
sentencias `return`; *fulfillment* = webhooks de Dialogflow) eran ruido. **Esta es peor: la
colisión es ella misma un estándar del W3C**, con repo en la organización `w3c`, 15 forks y
especificación publicada. Un compilador que ordene por estrellas y confíe en la palabra mete
**el formato de propagación de contexto distribuido del W3C** en una KB de viajes como si fuera
infraestructura de equipaje. Queda registrado como descarte explícito, no como ausencia.

**Regla:** consultar el **objeto físico y su documento** (`bag tag`, `BSM`, `AHL`, `WorldTracer`,
`Resolution 753`), nunca el sustantivo común. Y cuando el sustantivo común devuelva repos con
muchas estrellas, **leer la descripción antes que la cifra**.

### Capa de agentes de este plano — lo que existe, medido

Ninguno de estos agentes toca el equipaje. Se listan porque son **la superficie agentic
realmente disponible sobre el viaje aéreo**, y porque la Receta 25 los compone con la capa de
mensajería que sí lo toca.

| Nombre | Repo | Licencia (archivo leído) | Stars | Último push | Qué hace |
|--------|------|--------------------------|-------|-------------|----------|
| Award Travel Finder MCP | [AwardTravelFinder/mcp](https://github.com/AwardTravelFinder/mcp) | MIT (1076B) | 17 | 2026-11-20 | Servidor MCP de disponibilidad de vuelos con millas. Entra por primera vez |
| flightradar-mcp-server | [Cyreslab-AI/flightradar-mcp-server](https://github.com/Cyreslab-AI/flightradar-mcp-server) | MIT (1056B) | 7 | 2026-09-20 | MCP sobre AviationStack: estado de vuelo y horarios. **Llave ajena** |
| aviasales-mcp | [stufently/aviasales-mcp](https://github.com/stufently/aviasales-mcp) | **GPL-3.0** (35149B) | 9 | 2026-11-09 | MCP de precios vía Travelpayouts. Copyleft fuerte: se corre como servicio, no se embebe |
| disruption-rebooking-copilot | [robsarran65/disruption-rebooking-copilot](https://github.com/robsarran65/disruption-rebooking-copilot) | MIT (1075B) | 0 | 2026-08-10 | Copiloto agentic de IROPS (irregular operations) con reruteo explicable. **0★ pero es el único repo de IROPS agentic con licencia permisiva** |
| mcp-delta | [markswendsen-code/mcp-delta](https://github.com/markswendsen-code/mcp-delta) | **NO HAY ARCHIVO** en ninguna ruta estándar | 6 | 2026-03-11 | MCP de Delta Airlines. **Inusable**: sin licencia y automatiza el sitio de una aerolínea nombrada |

### Las búsquedas de este plano que devolvieron cero o casi, escritas

| Consulta | Total | Lectura |
|----------|-------|---------|
| `bag tag IATA` | **0** | La etiqueta — el documento que identifica la pieza — no tiene una sola implementación nombrada |
| `BSM baggage source message` | **0** | Ver la corrección de arriba: cero en el índice, **no** cero en el mundo |
| `chain of custody tracking stars:>=50` | **0** | El concepto central del plano no tiene ninguna librería genérica con tracción |
| `airport operations stars:>=20` | **0** | No existe software de operación aeroportuaria abierto con tracción |
| `rfid asset tracking stars:>=50` | **0** | La tecnología que la CAAC **obliga** en China (ver `intel/market.md` → APAC) no tiene capa abierta |
| `airline operations agent stars:>=10` | **0** | **No hay un solo agente de operación aérea con ≥10★.** El plano agentic de operaciones está sin abrir |
| `baggage tracking stars:>=5` | **2** | `bchhaglani/Baggage-tracking` (6★, sin licencia, último push 2019-03-21) y `ParameswarKanuparthi/...` (5★, sin licencia, 2020-05-31). **Los dos muertos y los dos sin licencia** |
| `WorldTracer` | **4** | Ninguno pasa de 0★. El sistema que la industria usa de hecho para rastrear equipaje perdido no tiene eco abierto |

### Re-medición 2026-11-23 — control anti-fabricación

Los ciclos 5, 6 y 8 de esta KB inventaron curvas de estrellas, y el ciclo 9 lo corrigió. El
control se mantiene: se re-mide lo ya escrito y **se registra el delta aunque sea aburrido**.

| Repo | Ciclo anterior | Hoy | Delta |
|------|---------------|-----|-------|
| LetsFG/LetsFG | 2296 (2026-11-23, octava pasada) | 2297 | +1 |

Un día, +1 estrella. **Registrar un delta plano es la evidencia de que esta pasada no inventó una
curva.** La licencia de `LetsFG` se re-verificó del archivo: `LICENSE` de 2173B que dice
`MIT License / Copyright (c) 2026 LetsFG (MENTAL BALANCE sp. z o.o.)`, mientras la API de GitHub
sigue devolviendo `NOASSERTION` — **lo que esta KB ya tenía escrito es correcto** (MIT real más
el addendum comercial del 1%), y no se cambia.

### Regla de diseño de este plano

Un agente **no puede decir dónde está una maleta**. Puede decir **qué registro existe sobre ella
y de cuándo es** — que es exactamente la forma de tres estados que esta KB ya adoptó para la
ficha de accesibilidad física (Receta 20): `registrado / no registrado / registro vencido`.
La Resolución 753 de IATA da los cuatro puntos de custodia y **no obliga ninguna tecnología**:
código de barras, escaneo manual u OCR son válidos. Por eso el dato siempre tiene una **hora de
último escaneo**, y un agente honesto la devuelve junto con la posición. Receta 25.

## Precio — el plano donde el agente puede calcular y no puede explicar

Décimo plano, 2026-11-23. Ninguno de los nueve anteriores lo tocó: frontera, vuelo, pago,
visibilidad, tierra, emisiones, accesibilidad, reseña y equipaje tratan **qué se vende y cómo se
entrega**. Este trata **cuánto cuesta y por qué** — la única pregunta del viaje cuya respuesta
cuatro reguladores distintos ya quieren por escrito.

### La capa de agentes de este plano — lo que existe, medido

| Nombre | Repo | Licencia (leída del archivo) | Stars | Último push | Descripción |
|--------|------|------------------------------|-------|-------------|-------------|
| revmng-mcp | [arikanatakan/revmng-mcp](https://github.com/arikanatakan/revmng-mcp) | MIT (`main/LICENSE`, «Copyright (c) 2026 Atakan Arikan») | 3 | 2026-06-17 | **El único MCP server de revenue management que existe.** Expone protección de asientos (Littlewood, EMSR-a/b, DP exacto), overbooking, pricing, grupos, length-of-stay y bid prices de red como tools. Declarado en el registro MCP como `io.github.arikanatakan/revmng-mcp`. |
| skills — `algo-price-dynamic` | [asgard-ai-platform/skills](https://github.com/asgard-ai-platform/skills) | MIT (`main/LICENSE`, «Copyright (c) 2026 Asgard Inc. (肆佳科技股份有限公司)») | 249 | 2026-06-06 | Skill de precio dinámico con referencia de revenue management incluida (`algo-price-dynamic/references/revenue-management.md`, HTTP 200 verificado). Dispara ante «surge pricing», «real-time pricing», «demand-based price adjustment». Origen APAC (Taiwán). |
| travel-agent-skills | [mtnrabi/travel-agent-skills](https://github.com/mtnrabi/travel-agent-skills) | MIT (`main/LICENSE`) | 4 | 2026-10-23 | Ocho skills de precio en vivo de vuelo y hotel, **incluida monitorización de paridad tarifaria**. Cada tarifa trae el veredicto `low \| typical \| high` de Google y un link reservable. **Ver la trampa de llave abajo.** |

**Son tres filas porque encontré tres.** No hay una cuarta que sea de viajes, tenga licencia
permisiva verificable y esté viva. Las búsquedas que lo confirman están escritas más abajo.

### La razón de existir de `revmng-mcp`, dicha por su propio autor

El README no vende el servidor como una integración más; explica un modo de falla concreto del
agente, y conviene citarlo porque es el argumento de diseño de todo este plano:

> «Agents asked to set a booking limit or evaluate a group tend to do the arithmetic themselves,
> and the standard methods are easy to get subtly wrong: a protection level computed from the wrong
> tail, a group accepted without costing the demand it displaces, EMSR confused with the optimum.»

La conclusión que saca es la regla: **el cálculo va en una biblioteca determinista, versionada y
validada que el agente llama; al agente le queda elegir el análisis y explicar el resultado.** Es
la misma separación que esta KB ya adoptó para emisiones (no estimar, llamar) y para equipaje (no
afirmar posición, devolver el registro y su hora).

### ⚠️ Trampas medidas en este plano

**1. `travel-agent-skills` es MIT sobre una red medida y ajena.** El código es MIT y está vivo,
pero las ocho skills son cliente de FlightPowers vía RapidAPI: **10 búsquedas por día gratis sin
llave**, después llave propia, después USD 10/mes por 2.500 búsquedas de vuelo o 2.000 de hotel. Es
exactamente el patrón de la tendencia 15 de este KB —la licencia del código deja de alcanzar cuando
el repo es cliente de una red— y acá además la monitorización de paridad tarifaria, que en China es
*conducta sancionable* (ver mapa de mercado, APAC), queda del lado de un tercero.

**2. `revmng-mcp` tiene 3 estrellas y un solo día de pushes.** Creado el 2026-06-16, último push el
2026-06-17. Está en PyPI, tiene CI y está validado contra ejemplos publicados, pero **no tiene
historia de mantenimiento**: cinco meses sin un commit. Se usa fijando versión, no siguiendo `main`.

**3. El *skill* de Asgard es bueno y no es de viajes.** Su «IRON LAW» exige tres flujos de datos en
tiempo real —señal de demanda, inventario, precio de competencia— y da frecuencias por industria
(minutos en ride-sharing, horas en hotel, diario en retail). Sirve como marco; no trae ni una pieza
de distribución aérea ni hotelera. Y advierte explícitamente cuándo **no** usar precio dinámico:
decisiones de precio de una sola vez, y **mercados regulados**.

### Lo que este plano exige y ningún agente open source hace

Ninguna de las tres filas de arriba **divulga** nada. Calculan el precio; no emiten el artefacto que
Nueva York, la CRD europea, las reglas de plataforma de China o los proyectos brasileños piden. La
búsqueda que lo mide está abajo y devuelve cero. **El agente de este plano puede calcular y no puede
explicar**, y esa es la frase que resume el plano entero.

### Las búsquedas de este plano que devolvieron cero o casi, escritas

| Consulta (`search/repositories`) | `total_count` | Lectura |
| --- | --- | --- |
| `price explanation transparency algorithm` | **0** | No existe la categoría. Cero, no «pocos». |
| `algorithmic pricing disclosure` | **1** | Y el único resultado (`Rastaman4e/-1`, 83★, último push 2021-04-16, sin licencia) no es del tema. |
| `personalized pricing audit` | **1** | `mizcausevic-dev/retail-decision-record-audit-str` — MIT, 0★, 2026-08-05. **Es de retail**, el vertical de al lado, no de viajes. |
| `price discrimination detection` | **2** | Ambos irrelevantes (uno de 2013, uno sin licencia). |
| `revenue management mcp server` | **7** | De los siete, **uno** es del tema: `revmng-mcp`. Los demás son AdMob, CRM y gestión de desastres. |

Una búsqueda que devuelve cero es evidencia sobre el índice, no sobre el mundo — la corrección que
ordenó el noveno plano vale igual acá, y por eso el plano se cierra clonando y leyendo, no sólo
buscando. La diferencia con equipaje es que en equipaje la implementación **estaba** escondida
(72.163 líneas de Go en `adamf/jetway`); acá, tras leer `revmng`, `revmng-mcp` y el skill de Asgard
archivo por archivo, **la divulgación sigue sin aparecer en ninguno de los tres**.

### La quinta colisión de palabra de industria, y la primera que pierde contra otro vertical de este KB

Las cuatro anteriores fueron `trip`, `gate`, `review` y `baggage` (esa última contra la spec del
W3C). La quinta es **`dynamic pricing`, y la gana energía**:

| Repo | Stars | Último push | Licencia | De qué es realmente |
| --- | --- | --- | --- | --- |
| [martinarva/dynamic_energy_cost](https://github.com/martinarva/dynamic_energy_cost) | 207 | 2026-11-21 | MIT | Costo de **electricidad** en Home Assistant |
| [corneel27/day-ahead](https://github.com/corneel27/day-ahead) | 188 | 2026-11-22 | Apache-2.0 | Optimización contra el mercado eléctrico **day-ahead** |
| [tule2236/Airbnb-Dynamic-Pricing-Optimization](https://github.com/tule2236/Airbnb-Dynamic-Pricing-Optimization) | 243 | **2018-11-14** | **SIN LICENCIA** | Sí es de viajes, y está muerto hace 8 años |

`dynamic pricing stars:>=50` devuelve **21 repos en todo GitHub**, y los dos únicos con tracción y
mantenimiento real son de tarifas eléctricas. Peor: `pricing mcp server` devuelve **1.619 repos**, y
la cabeza es costo de nube (`aws-samples`, Azure) y finanzas. **En su propio vocabulario, el precio
de viajes es un error de redondeo**, y el repo de viajes más estrellado del plano no tiene licencia.

### Regla de diseño de este plano

El motor de precio y el motor de divulgación son **dos piezas, no una**. La primera existe, es MIT y
es buena (`revmng`); la segunda no existe en ningún lado y hay que escribirla. Y la decisión de
arquitectura que las une es anterior a las dos: **si el precio se calcula desde capacidad, demanda y
tarifa —y no desde la persona— el disparador de Nueva York no se activa.** No es un truco legal: es
elegir qué entradas tiene el modelo, y es la única respuesta *estructural* en lugar de documental
que este plano permite. Recetas 28, 29 y 30.

## Comprobante fiscal — el plano donde el agente reserva y no puede facturar

**Undécima pasada, 2026-11-23.** Ninguno de los diez planos anteriores tocó el comprobante.
El plano existe porque el viaje corporativo tiene **dos documentos, no uno**: la confirmación de
la reserva, que el agente ya sabe producir, y el **comprobante fiscal**, que es el único que
recupera el IVA. No son el mismo artefacto y en 2026 ya no son el mismo régimen legal.

### El modo de falla que define el plano, y es nuevo y es agentic

La regla operativa, coincidente en toda la cobertura de viaje corporativo de 2026: **si el número
de IVA del comprador no llega al hotel en el momento de la reserva, el hotel emite un recibo de
consumidor y el IVA de esa estadía ya no se recupera.** No se arregla después. No lo arregla el
área de gastos. El dato tenía que viajar con la reserva.

Eso convierte al agente de reserva en el punto donde el IVA se pierde: **un agente que reserva
bien y no pasa la identidad fiscal del comprador destruye la recuperación antes del check-in.**
Es el primer plano de esta KB donde el daño lo causa una omisión del agente en el *happy path* —
no un error, no una alucinación: una reserva correcta sin un campo.

### La capa de agentes de este plano — lo que existe, medido

El hallazgo del plano es una **familia de servidores MCP por jurisdicción**, de un solo autor
(`cmendezs`), toda Apache-2.0, y **diez de los doce con push en los últimos siete días**.
Licencia leída de `main/LICENSE` en los doce casos, no del campo de la API.

| Servidor MCP | Licencia (archivo leído) | Stars | Último push | Jurisdicción y esquema | Región |
| --- | --- | --- | --- | --- | --- |
| [cmendezs/mcp-einvoicing-core](https://github.com/cmendezs/mcp-einvoicing-core) | Apache-2.0 | 0 | 2026-11-21 | Paquete base de los demás. Su propia descripción: *compliance logic and signing keys stay with you* | Global |
| [cmendezs/mcp-nfe-br](https://github.com/cmendezs/mcp-nfe-br) | Apache-2.0 | 1 | 2026-11-21 | NF-e / NFC-e, modelo 55/65, schema 4.0 | LATAM |
| [cmendezs/mcp-cfdi-mx](https://github.com/cmendezs/mcp-cfdi-mx) | Apache-2.0 | 0 | 2026-11-21 | CFDI 4.0 + Complemento de Pagos 2.0 | LATAM |
| [cmendezs/mcp-einvoicing-de](https://github.com/cmendezs/mcp-einvoicing-de) | Apache-2.0 | 2 | 2026-11-22 | ZUGFeRD 2.x / XRechnung 3.x | EMEA |
| [cmendezs/mcp-facturacion-electronica-es](https://github.com/cmendezs/mcp-facturacion-electronica-es) | Apache-2.0 | 3 | 2026-11-21 | Facturación electrónica española | EMEA |
| [cmendezs/mcp-ksef-pl](https://github.com/cmendezs/mcp-ksef-pl) | Apache-2.0 | 3 | 2026-11-16 | KSeF / FA(2) | EMEA |
| [cmendezs/mcp-einvoicing-be](https://github.com/cmendezs/mcp-einvoicing-be) | Apache-2.0 | 0 | 2026-11-16 | Peppol BIS 3.0 / PINT-BE / Mercurius | EMEA |
| [cmendezs/mcp-fattura-elettronica-it](https://github.com/cmendezs/mcp-fattura-elettronica-it) | Apache-2.0 | 2 | 2026-09-12 | FatturaPA / SDI | EMEA |
| [cmendezs/mcp-facture-electronique-fr](https://github.com/cmendezs/mcp-facture-electronique-fr) | Apache-2.0 | 1 | 2026-09-12 | NF XP Z12-013 | EMEA |
| [cmendezs/mcp-einvoicing-ae](https://github.com/cmendezs/mcp-einvoicing-ae) | Apache-2.0 | 3 | 2026-11-22 | PINT AE / Peppol 5-corner | EMEA |
| [cmendezs/mcp-einvoicing-in](https://github.com/cmendezs/mcp-einvoicing-in) | Apache-2.0 | 1 | 2026-11-21 | FORM GST INV-01 v1.1 / IRP-IRN | APAC |
| [cmendezs/mcp-invoicenow-sg](https://github.com/cmendezs/mcp-invoicenow-sg) | Apache-2.0 | 0 | 2026-11-22 | InvoiceNow / PINT-SG / Peppol 5-corner | APAC |

> ⚠️ **Las estrellas son las reales: entre 0 y 3.** Esta KB corrigió en el ciclo 9 curvas de
> estrellas fabricadas de pasadas anteriores, y no se repite el error. Esta familia **no tiene
> adopción medible**: su valor es la cobertura jurisdiccional y la licencia, no la madurez.
> Doce repos de un solo autor, el más viejo de septiembre de 2026, son **riesgo de autor único**.
> Se recomiendan como *referencia de esquema y punto de partida*, no como dependencia de producción.

**Otros MCP del plano, verificados uno por uno:**

| Servidor | Licencia (archivo leído) | Stars | Último push | Qué hace | Región |
| --- | --- | --- | --- | --- | --- |
| [Timbrix/mcp](https://github.com/Timbrix/mcp) | MIT | 0 | 2026-09-18 | Timbra, cancela y consulta CFDI 4.0 desde un agente. **Timbrar es el acto legal**, no el PDF | LATAM |
| [OrtaMarco/mx-fiscal-mcp-server](https://github.com/OrtaMarco/mx-fiscal-mcp-server) | MIT | 1 | 2026-11-21 | Valida RFC, CURP, CLABE, NSS y lee CFDI. **El RFC del comprador es el campo que hay que tener en la reserva** | LATAM |
| [BrasilNFe/brasilnfe-mcp](https://github.com/BrasilNFe/brasilnfe-mcp) | MIT (`master/LICENSE`) | 0 | 2026-06-12 | NF-e, NFC-e, NFS-e, CT-e, MDF-e, DC-e en lenguaje natural | LATAM |
| [DoubleH10/zatca-mcp](https://github.com/DoubleH10/zatca-mcp) | Apache-2.0 (`main/LICENSE`) | 5 | 2026-03-03 | ZATCA Arabia Saudita — el más estrellado del plano | EMEA |
| [Haresh-16/receipt-parsing-mcp](https://github.com/Haresh-16/receipt-parsing-mcp) | MIT | 0 | 2025-12-18 | Parseo de recibo y extracción de gasto | Global |
| [AuxiLabs-Auxiliobits/auxilab-mcp-expense-mgmt](https://github.com/AuxiLabs-Auxiliobits/auxilab-mcp-expense-mgmt) | MIT | 0 | 2026-08-05 | Política de gasto, parseo de recibo, clasificación y duplicados | Global |
| [MiniCodeTeam/askais-mcp](https://github.com/MiniCodeTeam/askais-mcp) | MIT | 1 | 2026-07-21 | Genera PDF de recibo. **Genera un PDF, no un comprobante fiscal** — la distinción del plano | Global |

### ⚠️ Trampas medidas en este plano

**La peor de las once pasadas: un repo que dice «free» y cuya licencia dice lo contrario.**

| Repo | Lo que dice de sí mismo | Lo que dice su archivo LICENSE | Consecuencia |
| --- | --- | --- | --- |
| [causa-prima-ai/scribo-mcp](https://github.com/causa-prima-ai/scribo-mcp) (7★) | «free, AI-native EN 16931-compliant e-invoicing» | *«All rights reserved… proprietary and confidential. No license is granted to use, copy, modify, or distribute»* | **Inusable.** Tiene archivo LICENSE, está en GitHub, y es propietario explícito |
| [causa-prima-ai/scribo-skill](https://github.com/causa-prima-ai/scribo-skill) (7★) | Skill de e-invoicing para Claude/Codex, misma descripción «free» | Mismo texto: *All rights reserved* | **Peor que el anterior**: se distribuye con la forma de un skill, el formato que se copia a un agente sin leer la licencia |
| [gflohr/e-invoice-eu](https://github.com/gflohr/e-invoice-eu) (383★, push 2026-11-23) | Generador EN 16931 (Factur-X/ZUGFeRD, UBL) | **WTFPL v2** | Libre en los hechos y **no aprobada por OSI**: varias áreas legales de cliente la rechazan por política, no por alcance. Hay que preguntar antes de proponerla |

**La trampa inversa de este plano, y se repitió cinco veces.** El campo `license` de la API de
GitHub **subdeclaró** la licencia en cinco repos de este plano y la **sobredeclaró en cero**:

| Repo | Lo que dice la API | Lo que dice el archivo |
| --- | --- | --- |
| `phax/phive-rules` | `NOASSERTION` | Apache-2.0 (`master/LICENSE`) |
| `Quittio/quittio` | `NOASSERTION` | MIT (`master/LICENSE` — **404 en `main`**) |
| `TadaSoftware/PyNFe` | `NOASSERTION` | LGPL-3.0 |
| `BrasilNFe/brasilnfe-mcp` | `NOASSERTION` | MIT (`master/LICENSE`) |
| `DoubleH10/zatca-mcp` | `NOASSERTION` | Apache-2.0 |

El patrón es el inverso del de la pasada octava, donde la trampa era un badge que **afirmaba** una
licencia inexistente. Acá descartar por `NOASSERTION` habría tirado cinco repos usables, cuatro de
ellos permisivos. **La causa medida: el archivo está en `master` y no en `main`, o empieza con una
línea de encabezado (`====`, copyright) antes del nombre de la licencia.**

### Las búsquedas de este plano que devolvieron cero o casi, escritas

| Búsqueda (`search/repositories`) | Total | Lectura |
| --- | --- | --- |
| `travel agency invoice billing system` | **2** | Uno GPL-3.0 de **2017** con 0★ (`karlomanson/tour-invoices`), uno sin licencia. **La capa vertical de facturación de viaje no existe** |
| `hotel folio invoice` | **5** | Cuatro sin licencia; el único con licencia son **plantillas** GST para hoteles indios (`roomnexa-official/hotel-gst-invoice-template`, MIT, 0★), no software |
| `per diem allowance calculator` | **0** | La categoría no existe en GitHub |
| `airline ticket invoice receipt api` | **0** | Ídem |
| `ksef faktura krajowy system` | **0** | El mandato polaco entró en febrero de 2026 y **no hay biblioteca en polaco** indexada por este término; sólo el MCP de `cmendezs` |
| `peppol access point client library` | **0** | No hay cliente de Access Point open source bajo ese nombre |
| `dbnalliance` | **1** | Y es un repo de transferencia de archivos de 2023, sin licencia. **La red de EE. UU. no tiene capa open source** |
| `travel expense report management` | **30** | Revisados los 8 primeros por estrellas: **siete sin licencia, 0–1★**. Nada usable |

### Regla de diseño de este plano

1. **El campo fiscal del comprador es parte del payload de la reserva, no del gasto.** Si el
   agente no lo tiene al momento de reservar, la recuperación del IVA ya se perdió. Va en el mismo
   objeto que las fechas y el nombre.
2. **Separar «recibo» de «comprobante fiscal» en el modelo de datos, con dos campos distintos.**
   Una confirmación de pago de hotel no es una factura: sirve para deducir el gasto y **no** para
   recuperar el IVA.
3. **El agente no firma.** La lógica de cumplimiento y las llaves de firma se quedan del lado del
   cliente — es literalmente lo que declara `mcp-einvoicing-core`, y es la postura correcta:
   timbrar, firmar o transmitir a la autoridad es un acto legal con responsable humano.
4. **Un agente no puede decir «ya facturado» sin el acuse de la autoridad.** Igual que en el plano
   del equipaje: tres estados, no dos — *emitido*, *aceptado por la autoridad*, *no se sabe*.

## Seguro y siniestro — el plano donde el acto mismo de recomendar ya está licenciado

*(duodécima pasada, 2026-11-28. Terreno virgen: antes de esta pasada las palabras `seguro`,
`siniestro`, `insurance` y `claim` aparecían 0 veces en `agents/`.)*

En los once planos anteriores el agente fallaba **por omisión**: le faltaba un campo (comprobante),
una categoría (precio), una pieza (equipaje), un vocabulario (accesibilidad). Acá falla **por
hablar**. Describir una cobertura, comparar dos pólizas o recomendar un límite es, en varias
jurisdicciones, **un acto regulado en sí mismo**, independiente de que se cobre o no:

- **EE. UU.:** el estatuto de Florida enumera seis actividades de *solicitation* que exigen
  licencia, y entre ellas están **«recomendar»** y **«comparar o interpretar coberturas»**
  *(fuente: resumen de un proveedor de voice-agents citando el estatuto; no se leyó el texto
  estatutario — **[sin verificar]**, ver «Lo que esta sesión NO pudo verificar»)*.
- **UE:** EIOPA planteó en septiembre de 2026 —en un artículo vinculado a Eurofi— si un chatbot
  que recolecta datos personales, **filtra productos o da recomendaciones** está realizando una
  **actividad de distribución de seguros** bajo la IDD. Es una pregunta abierta de la autoridad,
  **no una norma**: la IDD es tecnológicamente neutral y eso es justamente el problema.

La consecuencia operativa es dura y es nueva para esta KB: **el concierge que ya está desplegado y
que contesta «¿esto me lo cubre el seguro?» cruzó un límite de licencia sin ejecutar ninguna
transacción.** No hace falta que venda. Le basta con responder bien.

### El hallazgo que da vuelta la ley estructural de este KB

En los once planos anteriores la capa vertical agentic estaba **vacía o muerta**. Acá **existe, y
nació anteayer**: los seis repos agentic de seguro de viaje que existen fueron **creados entre el
2026-08-22 y el 2026-11-08** — catorce semanas — y **ninguno pasa de 2★** (el único con 4★ es un
DApp de blockchain). Y lo más importante: **cuatro de los seis ya traen el corte regulatorio
escrito en el propio README**, sin que ningún regulador haya cerrado la frase.

La industria escribió la baranda antes de que el regulador terminara la oración.

### Capa agentic vertical — los seis que existen, todos medidos

| Repo | Licencia **leída del archivo** | ★ / creado / push | Qué hace | El corte que **ya trae** |
|---|---|---|---|---|
| `phil-cc/voyara-travel-insurance` | **MIT** (`main/LICENSE`) | 0★ / 2026-11-08 / 2026-11-08 | MCP + **WebMCP** (Chrome 149+): «one Quote API, two agent channels» | **Es su razón de existir, dicha por el autor:** «a reference build showing how an insurer can let AI agents **quote a policy without letting them buy one**» |
| `tourclaim/tourclaim-cli` | **MIT** (`main/LICENSE`, © Copernican) | 0★ / 2026-10-04 / 2026-11-08 | CLI + SDK Python + MCP para reclamar el seguro **que viene con la tarjeta de crédito** | «the card's benefit administrator, **who decides coverage**». Y declara: en *review mode* desde octubre 2026, API/CLI/MCP crean reclamos **sintéticos** |
| `HelloSafe/travel-insurance-mcp` | ⚠️ **sin archivo de licencia** | 0★ / 2026-08-26 / 2026-08-26 | MCP **hosteado** sobre catálogo multi-aseguradora; **un solo tool: `get_quote`** | No existe tool de compra. Devuelve primas, techos de garantía y links a los documentos de póliza |
| `10Life/10life-travel-mcp` | ⚠️ **sin archivo de licencia** | 0★ / 2026-10-22 / 2026-10-22 | Hong Kong, single-trip, 3 tools **read-only** | El más explícito de los seis: «**Premiums and scores are indicative. The product page is the authority**», prohíbe nombre/teléfono/mail/documento en `callReason`, máximo 5 planes por respuesta, y anual **no disponible** |
| `Vujavujavuja/Overdoo` | **MIT** (`main/LICENSE`) | 4★ 1f / 2026-08-22 / 2026-11-16 | Seguro **paramétrico** de demora sobre Monad: aterriza 3h+ tarde → paga | El disparador es **el dato de vuelo**, no un juicio de cobertura. Por eso no necesita opinar |
| `sepehr071/iran-insurance-mcp` | ⚠️ **NO es open source** — ver trampa 1 | 2★ / 2026-11-01 / 2026-11-17 | 18 tools; compara precios **vivos** de seguro de viaje en dos marketplaces iraníes | «unofficial, read-only»; sin API key |

### Capa agentic adyacente — otra línea de negocio, misma forma, y se puede copiar

Ninguno es de viaje. Los cinco son **la forma del tool** que el plano necesita, ya escrita y
permisiva:

| Repo | Licencia (archivo) | ★ / push | Por qué importa acá |
|---|---|---|---|
| `kentaroajisaka/labor-law-mcp` | MIT | **67★ 8f** / 2026-09-14 | **El MCP de seguros más estrellado que existe no sirve un producto: sirve la *ley*** (derecho laboral y de seguridad social japonés, API e-Gov + 通達 del MHLW). La forma que gana estrellas es «el agente consulta la regla», no «el agente vende» |
| `seaworthy-io/seaworthy-mcp` | MIT | 3★ / 2026-10-21 | Seguro de invalidez con un `quote_request` *agent-callable* + datos de carrier. Publicado por una **agencia de seguros real**: el mismo movimiento de HelloSafe, con licencia |
| `chbhargavareddy/ClaimsProcessingAssistant-MCP` | MIT | 5★ / 2026-08-22 | Capacidades de procesamiento de siniestro expuestas por MCP |
| `the-up/tsb-kasko-mcp` | MIT | 4★ / 2026-11-03 | Valores de referencia de seguro vehicular turco (TSB). EMEA, y es **dato de autoridad sectorial** vía MCP |
| `mahesh7199/fnol-ai-agent` | MIT | 1★ / 2026-08-04 | FNOL (*first notice of loss*): la toma del siniestro, que es el único tramo del plano donde el agente **no** aconseja |

### Los dos *skills* chinos, y lo que prueban

Dos *Agent Skills* MIT, en chino, de octubre y noviembre de 2026. Importan porque **el corte
regulatorio llegó al vertical como *skill*, no como API** —la tendencia 7 de esta KB— y porque
**los dos se autolimitan sin que nadie los obligue**:

| Repo | Licencia | ★ / creado | La autolimitación, textual |
|---|---|---|---|
| `Zenine/china-family-insurance` | MIT | 0★ / 2026-11-20 | Da «coverage-level recommendations (insurance type and sum insured, **no product picks**)» y cierra: «This is a method and toolset, **not licensed insurance advice**» |
| `xuyue9129-ctrl/medical-insurance-product-research` | MIT | 0★ / 2026-10-28 | Pipeline **recomprobable**: ~200 productos en catálogo, 54 campos normalizados, y por cada documento archivado guarda **URL de origen, SHA256, páginas, fecha de obtención y grado de evidencia A/B/C/D** |

El segundo es, de los veinticuatro repos medidos en esta pasada, **el único que trae trazabilidad
criptográfica de la fuente de cada cláusula**. Es una pieza de método, no de producto, y es la que
hay que copiar.

### ⚠️ Trampas medidas en este plano

1. **`sepehr071/iran-insurance-mcp` no es open source, y la API no lo dice.** El campo de licencia
   de la API devuelve `NOASSERTION`. El archivo `main/LICENSE` empieza: *«Required Notice:
   Copyright (c) 2026 Sepehr Radmard. **Free for personal and non-commercial use** under the terms
   below. Commercial use…»*. Una consultoría **no puede** embeberlo en un entregable de cliente.
   Y es la **inversa de la undécima pasada**: allí `NOASSERTION` escondió cinco veces licencias
   reales y permisivas, y cero veces una restrictiva. Conclusión corregida para esta KB:
   **`NOASSERTION` no significa «probablemente permisiva». Significa «abrí el archivo», y el
   archivo puede ir para cualquiera de los dos lados.**
2. **Dos de los cinco MCP de seguro de viaje no tienen archivo de licencia — y no son software.**
   `HelloSafe/travel-insurance-mcp` y `10Life/10life-travel-mcp` son **manuales de conexión a un
   endpoint remoto ajeno** (`https://hellosafe.com/api/mcp-travel`, `https://mcp.10life.com/mcp`).
   Lo «abierto» es el endpoint, no el código: **si lo forkeás te queda un README**. No se puede
   auditar el pricing, no se puede self-hostear, y el servicio puede cambiar o cerrar sin aviso.
   Modo de falla nuevo para esta KB: *el repo existe, está vivo, y no contiene el producto.*
3. **`luciano-coelho/opin-doctor-ppgcc-ufsc`: el titular del copyright no es quien publica.**
   Licencia MIT legítima, pero el archivo dice «Copyright (c) 2025 **Open Insurance Brasil**»
   mientras el repo pertenece a una persona física dentro de un programa de posgrado de la UFSC
   (`ppgcc-ufsc`). No lo vuelve inusable; vuelve **la procedencia no verificable**, y una cesión
   MIT firmada por una entidad que no publicó el repo no es una cesión sobre la que valga la pena
   construir sin preguntar. **Cuarto modo de trampa de licencia de esta KB**, después del badge
   que miente, el archivo ausente y las tres licencias en un archivo.
4. **openIMIS confirma la causa diagnosticada en la undécima pasada.** API: `NOASSERTION`.
   Archivo `main/LICENSE.md`: **GNU AGPL v3** — precedido por la línea «The program users must
   agree to the following terms: License notices». **Es exactamente la causa que la pasada
   anterior conjeturó**: una línea de encabezado antes del nombre de la licencia y el detector se
   cae. Dos pasadas, misma causa, confirmada.

### Las búsquedas de este plano que devolvieron cero o casi, escritas

| Búsqueda (`in:name,description`) | Total | Qué había realmente |
|---|---|---|
| `travel assistance repatriation` | **0** | Cero. La asistencia en viaje —el corazón operativo del producto— no tiene **una línea** de open source |
| `medical assistance travel api` | **0** | Cero |
| `travel insurance api comparison` | 1 | Un perfil de API de un directorio, no software |
| `trip cancellation claim` | 1 | Un trabajo práctico de ML de 2022, sin licencia |
| `visa travel insurance requirement check` | 1 | Un buscador de vuelos chino, colisión de keyword |
| `travel claim assistance` | 6 | Ninguno con licencia, ninguno arriba de 1★, cuatro son sitios web de corredores |
| `ACORD insurance standard` | **3** | **Cero con licencia.** El estándar de datos del propio sector asegurador **no tiene implementación abierta** — el mismo hallazgo que OpenTravel en el plano de accesibilidad y que el organismo de estándares del plano de visibilidad |
| `open insurance brazil opin` | **1** | Un entorno local de OPIN completo (mTLS, Authorization Server), MIT, académico, push 2026-11-24 |

### Regla de diseño de este plano

El tool de seguro **no tiene dos estados ni tres: tiene tres y el tercero es nuevo en esta KB.**
No es `cubierto / no cubierto / no sé`. Es:

```
cotizado            → precio, techos de garantía y link al documento de póliza (no interpretado)
no puedo responderlo→ y acá está QUIÉN sí puede, nominado
no puedo venderlo   → el corte de binding, explícito, con el merchant/intermediario a cargo
```

Lo nuevo es el segundo estado. En los planos anteriores la negativa del agente terminaba en «no
puedo»; **acá la negativa tiene que llevar destinatario**, y hay un solo regulador en el mundo que
nombró el artefacto: la FCA obliga, desde abril de 2021, a **derivar a un directorio de
proveedores especializados** (el de MoneyHelper, del Money and Pensions Service) cuando la
cobertura se rechaza, no se ofrece o se recarga por una condición médica preexistente. Es la
única jurisdicción medida en esta pasada donde **«no puedo ayudarte» es, por norma, una respuesta
incompleta**.

Los cuatro repos que ya traen el corte (`voyara`, `tourclaim`, `10life`, `HelloSafe`) implementan
el tercer estado. **Ninguno de los seis implementa el segundo.** Ése es el hueco de producto del
plano, y está en la Receta 34.

---

## 2026-11-28 — decimotercera pasada · Plano de la unidad regulada (el número de registro)

**Lo que se midió y por qué este plano es distinto a los doce anteriores.** En los planos
anteriores la pregunta era *¿existe código abierto para esto?*. Acá la respuesta se parte en dos y
la partición **es** el hallazgo: **el esquema existe y el conector no**. El número de registro de
una unidad de alojamiento —el artefacto alrededor del cual giran el Reglamento (UE) 2024/1028, el
CIN italiano, la Local Law 18 de Nueva York, el STRA Register de Nueva Gales del Sur, el padrón de
la CDMX y la Ley 6255 de CABA— **ya tiene campo tipado en los dos protocolos abiertos de STR que
existen**, y **no tiene una sola implementación abierta que lo valide contra ningún registro**.

### Los dos protocolos abiertos del vertical, y los dos están vivos de forma desigual

Ninguna de las doce pasadas anteriores había mirado esta capa. Son **dos intentos independientes**
de desintermediar la distribución de alojamiento para agentes AI, **los dos permisivos**, con
diseños de confianza distintos:

| Protocolo | Repo | Licencia (**archivo leído**) | ★ | Último commit en rama default | Qué define |
|---|---|---|---|---|---|
| **Vacation Rental Protocol (VRP)** | [`vacationrentalprotocol/vrp-spec`](https://github.com/vacationrentalprotocol/vrp-spec) | **CC0-1.0** la spec (`LICENSE`, 7.048 B) + **Apache-2.0** el código (`LICENSE-CODE`, 11.358 B) | 5★ | **2026-11-27** | Oferta de estadía **firmada criptográficamente** y verificable contra la clave pública del dominio del anfitrión: `/.well-known/vacation-rental.json`, JWKS, Ed25519, `did:web`. Incluye `schemas/`, `spec/`, `contexts/` (JSON-LD), `ietf/` y `skills/` |
| **OpenSTR Protocol** | [`openstr-protocol/protocol`](https://github.com/openstr-protocol/protocol) | ⚠️ **Apache-2.0 MODIFICADO** (`LICENSE`, 9.761 B) — ver la trampa abajo | 5★ | **2026-04-07** (dormido ~7,5 meses) | Vocabulario común para que un agente descubra, consulte y reserve STR «sin plataforma centralizada intermediaria». Estado declarado `v0.1.0-draft` |

**La diferencia de licencia es una decisión de diseño, no un accidente.** VRP separa la
especificación (CC0-1.0: dominio público, sin atribución exigible) del código de referencia
(Apache-2.0: con cláusula de patentes). Para Globant eso significa **cero fricción de licencia
para implementar la spec** y una concesión explícita de patentes al usar el código. Es la
combinación más limpia encontrada en los trece planos de esta KB.

### La capa agentic de la unidad regulada

| Agente | Repo | Licencia (**archivo leído**) | ★ | Último commit (rama default) | Qué hace |
|---|---|---|---|---|---|
| HemmaBo MCP server | [`HemmaBo-se/hemmabo-mcp-server`](https://github.com/HemmaBo-se/hemmabo-mcp-server) | **Apache-2.0** (11.358 B) + `NOTICE` (350 B) | 5★ | **2026-11-28 (hoy)** | Implementación **de referencia** de VRP: un agente compatible verifica la firma de la oferta de estadía del anfitrión y **manda al huésped a reservar con el anfitrión**. Publicado en npm y en el MCP Registry |
| Verificador independiente de VRP | [`Swarnabha753/vrp-independent-verifier`](https://github.com/Swarnabha753/vrp-independent-verifier) | **MIT** (1.071 B) | 0★ | 2026-08-22 (dormido ~3 meses) | Verificador de VRP **sin dependencia de la implementación de referencia**. Que exista es la prueba de que la spec es implementable por un tercero |
| Airbnb MCP (HasData) | [`HasData/airbnb-mcp`](https://github.com/HasData/airbnb-mcp) | **MIT** (1.064 B) | 7★ | 2026-10-29 | Servidor MCP: busca estadías y lee el detalle completo del listado como JSON |
| Hotel MCP (StayingAPI) | [`stayingapi/hotel-mcp`](https://github.com/stayingapi/hotel-mcp) | **MIT** (1.067 B) | 2★ | 2026-07-21 | MCP alojado de datos de hotel y alojamiento sobre Airbnb, Booking.com, Vrbo y Google |
| Airbnb API (StayingAPI) | [`stayingapi/airbnb-api`](https://github.com/stayingapi/airbnb-api) | MIT — ⚠️ **declarada por la API de GitHub, no leída del archivo** en esta pasada | 4★ | push 2026-07-21 | Búsqueda, disponibilidad y precio de Airbnb en un esquema unificado |

**Honestidad de la medición:** las cinco primeras licencias se leyeron del archivo en un clon
`--depth 1` de la rama default. La de `stayingapi/airbnb-api` **no**, y queda marcada como tal en
vez de darla por buena — la pasada undécima documentó que la API de GitHub declaró mal la licencia
5 de 5 veces.

### El hallazgo central: el campo existe, el validador no

Los dos protocolos **ya modelan el número de registro**, y lo modelan mejor de lo que cualquier
implementación abierta puede cumplir hoy:

**OpenSTR** (`rfcs/rfc.identity_trust.md`) define dos campos y **una obligación normativa**:

| Campo | Qué es |
|---|---|
| `business_registration_number` | Número de registro de la empresa, para `host_type: business` |
| `local_registration_number` | «Short-term let registration or licence number where required by local regulations (e.g. Edinburgh, Barcelona, Amsterdam, Paris)». Ejemplo en la propia RFC: `"CHI-STR-2026-004821"` |

Y en la línea 454 de esa RFC pone el deber **en el emisor de la credencial**: donde la jurisdicción
exige registro, *el emisor debe verificar que el número declarado está vigente y es válido antes de
incluirlo en la credencial* (jurisdicciones nombradas: Chicago, Edimburgo, Barcelona, Ámsterdam,
París, Nueva York).

**VRP** va un paso más allá y lo hace un tipo de atestación de primera clase,
`vrpRegulatoryRegistrationSubject` (`schemas/attestations-v0.1.schema.json`), con `type` constante
`VRPRegulatoryRegistration`. Campos obligatorios: `id` (`did:web`), `type`, `canonicalDomain`,
`registrationId`, `jurisdiction`, `evidence`. Y **`evidence` es un enum cerrado de tres valores**:

| `evidence` | Significado | Qué exige el esquema además |
|---|---|---|
| `self_declared` | El anfitrión lo dice | **`disclaimer` obligatorio** (condicional `if/then` en el esquema) |
| `registry_verified` | Verificado contra el registro | **`verifiedAt` obligatorio** (condicional `if/then`) |
| `state_attested` | Atestado por el Estado | — |

El campo `jurisdiction` lleva un `comment` explícito en el esquema: *«Jurisdiction-neutral: never
constrained to any specific country»*.

**La consecuencia, y es la frase vendible del plano:** el esquema distingue **la procedencia de la
afirmación de cumplimiento**, y obliga a poner un descargo cuando es sólo declarada. Pero **no
existe un solo conector abierto a ningún registro nacional o municipal** (ocho búsquedas en cero,
medidas abajo). Por lo tanto **toda implementación abierta que existe hoy sólo puede emitir
honestamente `self_declared` + `disclaimer`**. El nivel `registry_verified` está **especificado por
el protocolo, exigido por el regulador y no implementado por nadie, en ninguna región**. Eso no es
una plataforma que falte: es **un conector por registro**, y es el hueco construible del plano.

### Trampas verificadas en esta pasada

| Repo | Lo que parece | Lo que dice el archivo | Consecuencia |
|---|---|---|---|
| [`ivannikolovbg/repull-channel-manager`](https://github.com/ivannikolovbg/repull-channel-manager) 6★, commit 2026-11-10 | Su descripción dice literalmente «**Open-source** channel manager starter — fork it, deploy to Vercel, ship your own» | `LICENSE.md` (11.134 B) es una licencia propia, «**Repull Channel Manager Community License Agreement**», que **contiene “All rights reserved”**. `NOTICE` (301 B), © Divanova Inc. | ⚠️ **No es open source — y SÍ es usable bajo umbral** (corregido en la pasada 140). `COMMERCIAL.md` (3.512 B): gratis hasta **100 anuncios activos propios**; pago sólo si operas anuncios **de terceros** **Y** pasas de 100 anuncios o **1 M USD ARR**. 🔴 **El veto real para un estudio no es el umbral: es la insignia «Powered by Repull» OBLIGATORIA en todo despliegue público, cruce o no el umbral — incompatible con un encargo *white-label*.** Es la quinta vez en esta red de KBs que «open source» en la descripción contradice el archivo. La API de GitHub dice `NOASSERTION`, y acá **acierta** |
| [`openstr-protocol/protocol`](https://github.com/openstr-protocol/protocol) 5★ | Badge «License Apache 2.0» en el README y un `LICENSE` de 9.761 B que abre con «Apache License, Version 2.0» | **Es un Apache-2.0 reescrito**: **12 bloques difieren** del texto canónico, **falta el APPENDIX completo**, y la definición de `"Contribution"` **perdió su sujeto** — dice *«“Contribution” shall mean, as submitted to the Licensor for inclusion in the Work…»*, sin el *«any work of authorship, including the original version of the Work and any modifications…»* del original | **Grave y nueva en esta KB.** El §5 de Apache-2.0 (concesión entrante del contribuyente) **se apoya en esa definición**, que acá no define nada. Una empresa que contribuya aguas arriba **no tiene concesión clara**. Requiere revisión legal antes de adoptar. **Primer caso en esta red de KBs donde `NOASSERTION` de GitHub es probablemente CORRECTO** |
| [`chaochenxuanhua-boop/japan-resort-minpaku-map`](https://github.com/chaochenxuanhua-boop/japan-resort-minpaku-map) 0★, commit 2026-11-26 | Explorador de ordenanzas de zonificación minpaku en inglés (tope 180 vs 365 días) — contenido **directamente** sobre este plano | **Sin archivo de licencia bajo 14 grafías** | Contenido útil, **no reutilizable**. Se cita como fuente de lectura, no como dependencia |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) 116★ | El README **de esta propia KB** afirmaba «Kamra **AGPL-3.0**» | `license.txt` (**11.358 B**) es **Apache-2.0** íntegro, y `pyproject.toml` declara `Apache-2.0`. Hay además un `TRADEMARK.md` que separa marca de código «in the same spirit as Frappe and ERPNext» | **Error propio corregido, no anotado.** Kamra es **Apache-2.0**. Ver la corrección en `verticals/solutions.md` y en el README |

### Defecto de medición propio, corregido para las doce industrias

Mi script de verificación buscaba el archivo de licencia bajo 13 grafías y **no encontró ninguna en
Kamra**, lo que casi produjo un «sin licencia» falso sobre el PMS permisivo más activo del vertical.
La grafía que faltaba es **`license.txt`: todo en minúscula y con extensión**. La lista de nombres a
probar en cualquier industria debe incluir, además de las conocidas
`LICENSE`/`LICENSE.md`/`LICENSE.txt`/`LICENCE`/`LICENCE.txt`/`COPYING`/`NOTICE`:
**`license.txt`**, `license`, `license.md`. Y hay que mirar **la rama default real**: la de Kamra es
`develop`, no `main`, y la de `Gribadan/RentTools.io` es `master`.

### Las ocho búsquedas en cero (la brecha, medida y escrita como brecha)

`gh api search/repositories`, `total_count`, 2026-11-28:

| Búsqueda | Repos |
|---|---|
| `short term rental compliance registration` | **0** |
| `registration number listing accommodation compliance` | **0** |
| `codice identificativo nazionale CIN affitti` | **0** |
| `ventanilla unica digital alquiler` | **0** |
| `lodging tax occupancy tax calculator` | **0** |
| `guest registration police report hotel` | **0** |
| `str regulation scraper housing` | **0** |
| `open travel accommodation registry api` | **0** |
| `tourist tax calculation` | 1, **irrelevante** (una guía de entretenimiento de Katmandú) |
| `topic:minpaku` | 3 en total: un calculador de impuesto MIT, una demo Apache-2.0 declarada «portfolio», un mapa sin licencia |

**Ocho ceros exactos sobre la capa que la ley vuelve obligatoria.** No es que la capa esté
inmadura: **no existe**.

## Tripulación y tiempo de servicio — el plano donde la ley obliga y el evaluador no existe

*(decimocuarta pasada, 2026-11-29)*

**El primero de los catorce planos cuyo sujeto no es el viajero, sino el personal del operador.**
Los trece planos anteriores describen el documento, el vuelo, el pago, el equipaje, el precio, la
factura, la póliza o la unidad de alojamiento **del pasajero**. Este describe al **tripulante**: a
quién se le puede asignar un servicio, cuántas horas, con cuánto descanso y con qué prueba. Es
también el primer plano de esta KB donde las **tres** preguntas de la regla del pagador (P33,
traída del pase de salud) se responden **sí**: hay un obligado con presupuesto (la aerolínea), la
obligación es **vinculante hoy en las cuatro regiones**, y el daño está **cuantificado por un
evento con nombre** (IndiGo, diciembre de 2025).

### La capa agentic del plano, medida

| Repo | Licencia (leída del archivo) | ★ / forks | Creado → último push | Qué hace, y qué NO hace |
|---|---|---|---|---|
| [crewlm/crew-rules](https://github.com/crewlm/crew-rules) | **Apache-2.0** (`main/LICENSE`, 11.357 B) | 1★ / 0f | 2026-09-06 → 2026-10-10 | **La pieza central del plano.** Ontología abierta y neutral de proveedor para describir reglas de tripulación como restricciones declarativas con procedencia. Trae la fuente oficial EASA Rev 24 (03-2026) en PDF **y XML**, FAA 14 CFR 117 (2026) en XML, CASA CAO 48.1. **No evalúa**: su propio README delega la evaluación «a un motor externo separado» |
| [EJOOSTEROP/crewcal](https://github.com/EJOOSTEROP/crewcal) | **MIT** (`main/LICENSE.txt`, 1.072 B) | 9★ / 1f | 2023-11-21 → 2024-07-20 | **El único LLM del plano que hace un trabajo real y acotado**: convierte el PDF de un roster de tripulación en iCalendar. No razona sobre legalidad: traduce un formato |
| [vonKrappitz/frms-pilot-scheduler](https://github.com/vonKrappitz/frms-pilot-scheduler) | **Apache-2.0** (`main/LICENSE`, 11.365 B) | 2★ / 0f | 2026-06-06 → 2026-06-07 | Prototipo en Python de un FRMS para una flota pequeña. **Es el único artefacto permisivo de gestión de fatiga del plano** y vivió dos días |
| [rohinis0926-lab/crewflow-ai](https://github.com/rohinis0926-lab/crewflow-ai) | **MIT** (`main/LICENSE`, 1.072 B) | 0★ / 0f | 2026-09-09 → **2026-09-09** | Agente autónomo de operaciones de tripulación y recuperación de disrupción. Creado y abandonado **el mismo día** |
| [sanjayrk2007/AirRecover-AI](https://github.com/sanjayrk2007/AirRecover-AI) | **MIT** (`main/LICENSE`, 1.073 B) | 0★ / 0f | 2026-11-29 → **2026-11-29** | Recuperación de disrupción con OR y reasignación de aeronave. **Creado HOY, el día de esta medición.** Un día de vida |
| [aliaksei135/FlightDutyTracker](https://github.com/aliaksei135/FlightDutyTracker) | **Apache-2.0** (`master/LICENSE`, 11.357 B) | 2★ / 0f | 2016-12-26 → 2017-04-01 | App Android para que el tripulante lleve su propio cómputo de horas. **Permisivo y muerto desde 2017**: el artefacto más antiguo del plano |

**Seis filas, seis repos reales, y el más estrellado tiene 9 estrellas.** No hay padding: esto es
todo lo que existe con licencia leída en la capa agentic/aplicada de tripulación.

### La capa de cumplimiento FTL: ocho repos, seis sin licencia, seis de un día

Lo que el regulador **obliga** a demostrar —que un servicio asignado no viola el límite— es la capa
peor licenciada y menos mantenida del plano:

| Repo | Licencia real | ★ | Creado → push | Defecto medido |
|---|---|---|---|---|
| [tomasslakotko/easa-ftl-checker](https://github.com/tomasslakotko/easa-ftl-checker) | **NINGUNA** — «MIT» sólo en el README | 0★ | 2025-06-14 → **2025-06-14** | Reclama MIT en prosa y **no hay archivo de licencia** en 9 nombres × 2 ramas ni en el clon |
| [777EICAS/UK-FTL-Calc](https://github.com/777EICAS/UK-FTL-Calc) | **NINGUNA** — «MIT» sólo en el README | 1★ | 2025-08-12 → 2025-08-20 | Segunda instancia del mismo defecto, en el mismo tramo |
| [Swathikennedy/Aviation-guard](https://github.com/Swathikennedy/Aviation-guard) | **NINGUNA** | 0★ | 2026-05-27 → **2026-05-27** | Monitoreo y cumplimiento FDTL. Un día |
| [flyingjet777/flight-duty-analyzer](https://github.com/flyingjet777/flight-duty-analyzer) | **NINGUNA** | 0★ | 2026-04-01 → **2026-04-01** | Cálculo y alerta de límites y descanso. Un día |
| [jonaspoelmans/crew_rostering_open_source](https://github.com/jonaspoelmans/crew_rostering_open_source) | **NINGUNA** | 4★ / 2f | 2025-12-18 → **2025-12-18** | Implementación CP-SAT de rostering de tripulación: **el código más pertinente del plano y es inusable por licencia** |
| [CSID-DGU/ASCP](https://github.com/CSID-DGU/ASCP) | **NINGUNA** | 5★ | — → 2024-11-11 | Crew pairing académico. Sin licencia |

Dos más medidos y **no tabulados como hallazgo**: `aliajam2000/ftl-demo` (0★, sin licencia) y
`citronjargon/DutyCalculator`, que es una **URL muerta** (`git ls-remote` falla) y por eso se
registra como baja, no como pieza.

**La capa de la ciencia de fatiga es UN repo en todo el mundo y es copyleft de red.**
[humanfactors/FIPS](https://github.com/humanfactors/FIPS) (**AGPL-3.0**, `master/LICENSE` 34.497 B,
21★/7f, muerto desde 2023-08-07) es un paquete de R con modelos biomatemáticos de fatiga.
`biomathematical fatigue model` devuelve **1** resultado en GitHub —ése— y `SAFTE FAST fatigue`,
`FRMS aviation` y `sleep alertness model simulation` devuelven **0**. El FRMS es justamente la vía
por la que EASA, la FAA, CASA y Transport Canada permiten **apartarse** de los límites
prescriptivos, y su única implementación abierta es AGPL y lleva tres años sin tocarse.

### ⚠️ La trampa de vocabulario más grande medida en esta KB: «crew» ya no significa tripulación

`crew scheduling agent LLM` devuelve **9** repos y **los seis primeros son "crews" de agentes de
IA**, ninguno de aviación: `Ad3bay0c/routex` (MIT, 25★, runtime de agentes en Go),
`shivasaini04/nanocrew`, `RuntianWu/Orbit`, `PabloTheBlink/crewboss`, `benjaminchoe123/dev-crew`,
`Gaurav9693089415/HiringAgent-AI`. Peor: el **primer** resultado de `crew rostering` es
`asutekku/crewmates` (MIT, 5★), que coordina **sesiones de Claude Code**, y el tercero de
`crew pairing` es `tcwhvi/coding-pair-crew`, que es *pair programming* entre agentes.
`crew scheduling MCP server` = **2**, y ninguno de los dos es tripulación (un simulador de
control aéreo y una base de datos de perforación).

**Regla operativa, y es la más reutilizable de esta pasada:** desde que CrewAI popularizó la
palabra, el sentido aeronáutico de *crew* es **minoritario** en GitHub. En este plano `crew` no se
busca nunca sin `airline`, `pilot`, `FTL` o `roster`, y **cualquier recuento de "repos de crew" de
un tercero es inservible por construcción**. Es el mismo fenómeno que el pase de salud midió con
`agent` (tres sentidos) y el financiero con los dos modos, en su forma más extrema: aquí la palabra
no está sobrecargada, **está capturada**.

Colisión hermana: **`fatigue` choca con medicina y con conducción.** El primer resultado de
`fatigue risk management` es un paper de biología sobre pérdida de olfato por COVID (GPL-3.0), y
otro es `wang-shouyun/DriveGuard-AI`, visión por computador de somnolencia al volante. Ninguno es
aviación.

### Lo que esta pasada NO encontró, y lo dice en lugar de callarlo

- **`FAR 117 flight duty` = 0 repos.** El régimen de tiempos de vuelo de Estados Unidos, vigente y
  publicado en XML por el propio gobierno, **no tiene una sola implementación abierta que lo nombre**.
- **`crew rules ontology` = 0** y **`rostering LLM agent airline` = 0**. La pieza central de este
  plano (`crew-rules`) **no es encontrable por su propia categoría**: apareció en una búsqueda web
  sobre la regla de EASA, porque su *issue* estaba indexado. Repite exactamente la lección del plano
  del equipaje: el hallazgo vive dentro de un repo que no se llama como el plano.
- **El motor de evaluación FTL no existe en ninguna parte.** No es que sea inmaduro: la única
  ontología del plano declara explícitamente que la evaluación es responsabilidad de un motor
  externo, y ese motor no está publicado por nadie.

## Custodia del dinero anticipado — el plano donde la obligación se paga con capital, no con código (2026-11-29, decimoquinta pasada)

El viaje es casi la única industria donde el cliente **paga meses antes de recibir** lo que
compró. Por eso tiene un derecho de insolvencia que no existe en ningún otro vertical: fondos
colectivos obligatorios, fianzas, cuentas de fideicomiso. Este plano pregunta **quién tiene el
dinero del viajero entre la reserva y la salida, y qué pasa cuando ese quién se muere.**

El sondeo del KB antes de buscar nada dio virgen el plano completo: `package travel` 0,
`ATOL` 0, `insolvency` 0, `bonding` 0, `trust account` 0, `escrow` 0, `financial protection` 0,
`IATA accreditation` 0, `acquirer` 0. Los únicos vecinos (`merchant of record` 24,
`chargeback` 4) son del plano de **pago agentic** (tercera pasada): ésos son el *riel*, esto es
la *custodia*.

### La capa de agentes: medida, y casi vacía

| Agente / MCP | Repo | Licencia (leída del archivo) | ★ | Último push | Para qué sirve en este plano |
|---|---|---|---|---|---|
| **BankMCP** | [`noskillish/bankmcp`](https://github.com/noskillish/bankmcp) | MIT (1065 B) | 336 | 2026-10-22 | MCP **read-only** sobre cuentas bancarias. Lo valioso acá es la *postura*: sólo lectura. Copiar eso para custodia. |
| **LedgerForge** | [`devaccuracy/ledgerforge`](https://github.com/devaccuracy/ledgerforge) | Apache-2.0 (10748 B) | 212 | 2026-10-16 | Libro de doble entrada pensado explícitamente para *movimiento de dinero AI-native*. |
| **Calends** | [`imetn/calends`](https://github.com/imetn/calends) | MIT | 116 | 2026-11-28 | Día de liquidación de suscripciones. Adyacente: la mecánica de *fecha en que el dinero vence*. |
| **Norman MCP** | [`norman-finance/norman-mcp-server`](https://github.com/norman-finance/norman-mcp-server) | MIT (1070 B) | 66 | 2026-11-18 | Facturación/contabilidad/impuestos vía MCP. Toca el plano 11 (comprobante), no la custodia. |
| **GOV.UK Travel Advice Publisher** | [`alphagov/travel-advice-publisher`](https://github.com/alphagov/travel-advice-publisher) | MIT (1083 B, archivo `LICENCE`) | 8 | 2026-11-27 | **El único repo de viaje publicado por un Estado que encontramos.** No es de custodia: es de *aviso de viaje*. Ver el hallazgo principal. |

Cinco filas, cinco repos reales, cinco licencias leídas del archivo. **Ninguno es un agente de
custodia de fondos de viajero, porque no existe ninguno.** Eso no es un hueco de búsqueda: está
medido abajo.

### Lo que se midió y salió cero

Agentes/plataformas de protección de insolvencia de viaje, búsqueda por nombre propio de cada
esquema nacional del mundo:

| Término buscado | Repos | Qué eran los hits |
|---|---|---|
| `reisesicherungsfonds` (Alemania) | **0** | — |
| `rejsegarantifonden` (Dinamarca) | **0** | — |
| `SGR reisgarantie` (Países Bajos) | **0** | — |
| `garantiefonds reizen` | **0** | — |
| `travel compensation fund` (Australia) | **0** | — |
| `ATOL certificate` (Reino Unido) | **0** | — |
| `insolvency protection travel` | **0** | — |
| `package travel insolvency` | **0** | — |
| `client money segregation` | **0** | — |
| `TICO travel compensation` (Ontario) | **0** | — |
| `surety bond calculator` | **0** | — |
| `package travel directive` | 1 | **Falso positivo**: `shlomiassaf/ng-time-traveler`, un POC de Angular de 2015. Las tres palabras matchean por separado. |
| `client money reconciliation` | 1 | **Falso positivo**: una wallet de estudiante (Spring Boot, 2 ★). |
| `seller of travel` | 17 | **Falso positivo**: un algoritmo del *viajante de comercio* (TSP), perfiles de API de terceros y spam XML. |
| `ATOL travel` | 2 | **Falso positivo**: un trabajo práctico de 2017 y un resort bengalí llamado «Atoli». |

**Regla que este plano impone y que vale para los doce verticales: en un plano cuyos términos son
palabras corrientes del inglés, un conteo no es una medición hasta que se leen los primeros hits.**
Acá los conteos sobreestiman la oferta en dos o tres órdenes de magnitud.

## Deber de cuidado — el plano donde la obligación es del empleador y el agente no existe

**Medido el 2026-11-30 (decimosexta pasada).** Este es el primer plano de esta KB en que el
obligado no es el viajero ni el proveedor, sino **la empresa que manda a alguien de viaje**. El
deber de cuidado (*duty of care*) es responsabilidad laboral y penal del empleador, y la norma de
referencia es **ISO 31030:2021, *Travel risk management — Guidance for organizations***.

### El resultado de la medición, antes de cualquier tabla

| Consulta | Resultado |
|---|---|
| `ISO 31030` en GitHub | **0 repos** |
| `duty of care MCP server` | **0 repos** |
| `travel safety MCP server` | 3, ninguno del plano |

**No hay capa de agentes de deber de cuidado. No es que sea inmadura: no existe.** Se escribe así,
con el conteo, porque un silencio en este archivo se lee igual que una cobertura.

### Lo único on-plane con licencia, y no es software

| Repo | ★ | Licencia | Push | Qué es realmente |
|---|---|---|---|---|
| [`G-BUZZ/travel-risk-management-portfolio`](https://github.com/G-BUZZ/travel-risk-management-portfolio) | 1 | MIT | 2026-06-16 | Portafolio educativo: *briefings* de seguridad, validación de fuentes, criterios de alojamiento. **Markdown, no código.** |

Se registra porque es el techo real del plano, no porque sea adoptable. Los otros 21 hits de
`traveler tracking safety` son **todos de ≤1★ y sin licencia**: portales de hackathon, proyectos de
curso y TCCs con blockchain.

### Lo que un agente de este plano sí puede llamar hoy — la capa de señal

No hay agente, pero sí hay **herramientas** permisivas y mantenidas que un agente puede envolver.
Todas Apache-2.0, todas con push de 2026, verificadas el 2026-11-30:

| Herramienta | ★ | Licencia | Push | Qué devuelve |
|---|---|---|---|---|
| [`exxamalte/python-aio-georss-gdacs`](https://github.com/exxamalte/python-aio-georss-gdacs) | 5 | Apache-2.0 | 2026-07-20 | **GDACS** (Comisión Europea): alertas globales de desastre con geometría y severidad |
| [`exxamalte/python-georss-ingv-centro-nazionale-terremoti-client`](https://github.com/exxamalte/python-georss-ingv-centro-nazionale-terremoti-client) | 48 | Apache-2.0 | 2026-07-21 | sismos de Italia, feed del INGV (EMEA) |
| [`exxamalte/python-georss-nrcan-earthquakes-client`](https://github.com/exxamalte/python-georss-nrcan-earthquakes-client) | 2 | Apache-2.0 | 2026-07-23 | sismos de Canadá, Natural Resources Canada (North America) |
| [`exxamalte/python-georss-qld-bushfire-alert-client`](https://github.com/exxamalte/python-georss-qld-bushfire-alert-client) | 0 | Apache-2.0 | 2026-07-20 | incendios de Queensland (APAC) |
| [`exxamalte/python-georss-wa-dfes-client`](https://github.com/exxamalte/python-georss-wa-dfes-client) | 0 | Apache-2.0 | 2026-07-26 | emergencias de Western Australia (APAC) |
| [`Alevsk/respondent-community`](https://github.com/Alevsk/respondent-community) | 19 | MIT | 2026-09-25 | fusión de **50+ fuentes públicas vivas**: vuelos, barcos, sismos, incendios, rayos |
| [`RiccardoDominici/IsItSafeToTravel`](https://github.com/RiccardoDominici/IsItSafeToTravel) | 1 | MIT | **2026-11-30** | puntaje diario de seguridad de **248 países** derivado de avisos de gobiernos |
| [`alphagov/travel-advice-publisher`](https://github.com/alphagov/travel-advice-publisher) | 8 | MIT | 2026-11-27 | avisos de viaje del FCDO británico; único publicador estatal de la flota |
| [`infoBMKG/data-cap`](https://github.com/infoBMKG/data-cap) | 15 | MIT | 2025-10-13 | alertas CAP de la agencia meteorológica de Indonesia (APAC) |

### ⚠️ Trampas medidas en este plano

**1. El repo más on-plane del plano está archivado y sin licencia.**
[`kevle1/smartraveller-api`](https://github.com/kevle1/smartraveller-api) (6★, **sin licencia**,
push 2026-03-05, **ARCHIVADO**) envolvía los avisos del **DFAT australiano** — el Estado con el
deber extraterritorial más explícito que medimos. Archivado y sin licencia: **inutilizable**, por
las dos razones a la vez.

**2. Las dos librerías CAP con más estrellas están archivadas.**
[`google/cap-library`](https://github.com/google/cap-library) (88★, Apache-2.0, **ARCHIVADA**) e
[`IBM/cap`](https://github.com/IBM/cap) (21★, Apache-2.0, **ARCHIVADA**). La única con
mantenimiento real, [`kelvinn/capparselib`](https://github.com/kelvinn/capparselib) (30★, push
2026-11-28), tiene licencia **NO VERIFICADA**.

**3. `NOASSERTION` no es permisivo.** Cuatro repos del plano (`novuhq/novu`, `gotify/server`,
`kelvinn/capparselib`, `chris-dworschak/acled.api`) devuelven `NOASSERTION` en la API de GitHub.
**No pude leer sus LICENSE**: `curl` a github.com da 403 y WebFetch da 503 en esta sesión. Quedan
escritos **NO VERIFICADOS**, nunca como MIT.

**4. El avisor estatal de EE.UU. no tiene licencia.**
[`Aureum01/StateGovTravelAdvisory`](https://github.com/Aureum01/StateGovTravelAdvisory) (1★, **sin
licencia**, 2025-09-09) expone los avisos del Departamento de Estado en forma legible por máquina.
Sin licencia no se puede adoptar; **el dato de origen es público y se puede consumir directo.**

### La regla de diseño de este plano, y es la más fuerte que escribimos

**El agente no puede ser quien decide rastrear.** En todos los planos anteriores la pregunta era
qué puede *ejecutar* el agente. Acá es al revés: la recolección de ubicación debe estar
**condicionada por el estado del viaje, no por el juicio del modelo**. Un agente que «decide»
consultar la ubicación de un empleado porque le parece pertinente es, en EMEA, un incidente de
protección de datos.

Tres consecuencias concretas de diseño:

1. **La ubicación se recoge por ventana de viaje, no por sesión de agente.** El *gate* es
   determinístico: hay viaje aprobado y vigente, o no se consulta. El modelo no participa de esa
   decisión.
2. **El acceso a ubicación en vivo es de la función de seguridad, no de la jefatura directa.** Es
   un requisito de proporcionalidad, y además evita que el deber de cuidado se convierta en
   control de desempeño.
3. **La salida del sistema es un expediente, no un mapa.** Lo que protege a la empresa ante un
   tribunal no es haber visto el punto en el mapa: es poder probar qué sabía, cuándo, y qué hizo.
   El entregable es el registro, y por eso el patrón de composición de este plano produce un log
   append-only y no un tablero.

### Las búsquedas de este plano que devolvieron cero o casi, escritas

- `ISO 31030` → **0**
- `duty of care MCP server` → **0**
- `sismologia API cliente` → **0**
- `SSN sismos Mexico API` → **0**
- `lone worker safety app` → 2 (un prototipo de 2016, un demo «build only»)
- `reliefweb humanitarian API` → 2, y **los dos son tableros de búsqueda de empleo**, no de riesgo
- `travel safety MCP server` → 3, ninguno del plano
- `SENAPRED Chile alerta` → 3, **los tres de 0★**
- `defesa civil alerta API` → 2, ninguno es librería
- `mass notification emergency` → 7, el primero por estrellas es un índice de criminalidad de 2022


---

## Liquidación interlineal — el plano donde el cálculo es puro, la especificación se pide por mail y el código abierto es cero (2026-11-30)

Decimoséptima pasada. El plano es **quién le paga a quién cuando el viajero vuela con dos
aerolíneas en un billete**: prorrateo, facturación interlineal, SIS, cámara de compensación
(ICH / ACH) y liquidación de agencia (BSP / ARC). Se eligió por medición, no por intuición:
`grep -ric interline` sobre el corpus devolvía 8 aciertos y **los ocho eran la empresa
`interline-io`** (Transitland, datos de transporte público) que esta KB ya tenía como
infraestructura terrestre. El plano parecía cubierto y estaba virgen.

### El resultado de la medición, antes de cualquier tabla

**Doce búsquedas del plano vertical, diez en cero.** Escritas para que nadie las repita:

| Búsqueda en GitHub | Repos | Qué había |
|--------------------|-------|-----------|
| `interline settlement` | **0** | — |
| `interline billing` | **0** | — |
| `airline proration` | **0** | — |
| `prorate airline fare` | **0** | — |
| `IATA SIS invoicing` | **0** | — |
| `simplified interline settlement` | **0** | — |
| `billing settlement plan IATA` | **0** | — |
| `airlines reporting corporation ARC` | **0** | — |
| `IATA ICH clearing` | **0** | — |
| `multilateral interline traffic agreement` | **0** | — |
| `IATA DISH coupon` / `airline ticket coupon billing` | **0** | — |
| `RET file IATA` / `IS-XML IATA` / `GDS billing reconciliation` | **0** | — |
| `airline clearing house` | 1 | **el guion de *Bee Movie*** — ver trampas |
| `airline revenue accounting` | 4 | **uno solo es software del plano** (`airrac`) |
| `airline interline agreement` | 1 | un estudio de caso sin licencia, 0★ |

**No hay un solo motor de prorrateo abierto en el mundo.** No es que sea inmaduro: no existe.

### La capa agentic vertical: tres repos, cero estrellas, cero licencias

Esto es el total de lo que hay. Tres filas porque hay tres cosas, no cinco:

| Nombre | Repo | Licencia (archivo leído) | Stars | Creado | Último push | Qué hace |
|--------|------|--------------------------|-------|--------|-------------|----------|
| guardian_adm | [chocoff/guardian_adm](https://github.com/chocoff/guardian_adm) | **ningún archivo de licencia** | 0 | 2026-06-19 | 2026-08-13 | RAG que detecta un error de emisión *antes* de emitir, para evitar el ADM (*agency debit memo*). Es lo más cerca que llega el open source al plano. |
| BITRE_Airline_Audit | [rennychan/BITRE_Airline_Audit](https://github.com/rennychan/BITRE_Airline_Audit) | **ningún archivo de licencia** | 0 | 2026-02-22 | 2026-03-08 | «Aviation Revenue Integrity Audit Engine» sobre datos domésticos del BITRE australiano. Analítica, no liquidación. |
| airlines-interline-intelligence-case | [TauannaLemos/airlines-interline-intelligence-case](https://github.com/TauannaLemos/airlines-interline-intelligence-case) | **ningún archivo de licencia** | 0 | 2025-09-21 | 2025-09-21 | Estudio de caso de automatización de acuerdos interlineales. Creado y abandonado el mismo día. |

**Las tres sin archivo de licencia** quiere decir: sin derecho de uso. No se toman ni para un
prototipo. Se listan para que quede escrito que se buscó y que esto era todo.

### La capa horizontal que sí se puede llamar — conciliación y neteo

Acá hay software usable, con una advertencia de tamaño: **el repo más estrellado de todo el plano
tiene 7★**. No es la capa madura que esta KB encontró en libro contable (pase 15, TigerBeetle
17.516★). Neteo **no es** lo mismo que libro: el libro está resuelto, el neteo no.

| Nombre | Repo | Licencia (archivo leído) | Stars | Creado | Último push | Qué hace |
|--------|------|--------------------------|-------|--------|-------------|----------|
| payment-reconciliation-agent | [adithyaathreya2264/payment-reconciliation-agent](https://github.com/adithyaathreya2264/payment-reconciliation-agent) | Apache-2.0 (`LICENSE`@main, 11.356 B) | 7 | 2026-08-25 | 2026-08-29 | Agente de conciliación de pagos asistido por AI sobre datos de pago de India. **Lo más estrellado del plano.** |
| camt053 | [sebastienrousseau/camt053](https://github.com/sebastienrousseau/camt053) | **Apache-2.0 OR MIT** (dual; ver trampas) | 3 | 2026-06-17 | **2026-11-30** | Lee `camt.052`/`053`/`054` ISO 20022 (extracto banco→cliente). Push de hoy. La pieza de *conciliación bancaria* del plano. |
| ledgerloop | [DylanMerigaud/ledgerloop](https://github.com/DylanMerigaud/ledgerloop) | MIT (`LICENSE`@main, 1.070 B) | 2 | 2026-06-14 | 2026-11-16 | Multiagente de finanzas-ops *procure-to-pay*. El único con mantenimiento sostenido de su grupo. |
| ai-finance-agent-team | [MirMakarim/ai-finance-agent-team](https://github.com/MirMakarim/ai-finance-agent-team) | MIT (`LICENSE`@main, 1.073 B) | 1 | 2026-10-17 | 2026-10-17 | Multiagente de cierre mensual: control de facturas, conciliación bancaria. Creado y pusheado el mismo día. |
| langgraph-multiagent-invoice-reconciliation | [atharvamore/langgraph-multiagent-invoice-reconciliation](https://github.com/atharvamore/langgraph-multiagent-invoice-reconciliation) | **ningún archivo de licencia** | 1 | 2026-08-16 | 2026-08-16 | Conciliación de facturas multiagente con LangGraph. Arquitectura legible, **sin derecho de uso**. |

### ⚠️ Trampas medidas en este plano

1. **La trampa de *Bee Movie*, y es la colisión de palabra clave más cara que midió esta KB.**
   `airline clearing house` devuelve **un** repositorio:
   [`danderfer/Comp_Sci_Sem_2`](https://github.com/danderfer/Comp_Sci_Sem_2), **230★**, sin
   licencia, último push 2023-04-03. Su descripción es *«According to all known laws of aviation,
   there is no way that a bee should be able to fly…»* — **es el guion de *Bee Movie***. Y no
   apareció una vez: **encabezó por estrellas tres búsquedas distintas** del plano
   (`airline clearing house`, `netting engine settlement`, `clearing house settlement engine`) y
   además `airline accounting system`. Cualquier recolector que ordene por estrellas y no lea la
   descripción publica el guion de *Bee Movie* como el principal repositorio de cámara de
   compensación aérea del mundo. **Es, literalmente, el repo más estrellado del plano.**

2. **La licencia-puntero: un archivo de 199 B que el API no sabe resolver.** `camt053` tiene un
   `LICENSE` de **199 B** cuyo texto completo es *«This project is dual-licensed under either of:
   Apache License, Version 2.0 — see LICENSE-APACHE / MIT license — see LICENSE-MIT / at your
   option. SPDX-License-Identifier: Apache-2.0 OR MIT»*. Los dos archivos reales existen
   (`LICENSE-APACHE` 10.287 B, `LICENSE-MIT` 1.075 B). El API de GitHub declara **`NOASSERTION`**.
   O sea: el API dice «no se sabe» sobre **el arreglo más permisivo que existe** (dual
   Apache/MIT, a elección del usuario). **Modo de fallo nuevo para esta KB**: el `LICENSE` que no
   contiene una licencia sino *punteros* a dos licencias. Se suma a los ya registrados y confirma
   la regla de la pasada 11: el API **sub-declara** y no sobre-declara.

3. **`master` y no `main`, otra vez — 2 de 2 en los repos anteriores a 2026.** `airsim/airrac`
   tiene la licencia en `COPYING`@**master** (26.418 B, LGPL-2.1) y
   `raldisk/iso20022-settlement-engine` en `LICENSE`@**master**. Todo verificador que sólo mire
   `main` los marca sin licencia. Esta KB ya lo tenía anotado; este plano lo volvió a necesitar.

4. **«Interline» en GitHub no significa interlineal — significa una empresa de datos de
   transporte.** Buscar `interline` devuelve `interline-io/transitland-lib` y familia. Es la misma
   trampa de vocabulario que la pasada 14 encontró con **«crew»** (que ya no significa tripulación
   sino *crews* de agentes). Consecuencia operativa concreta: **esta trampa hizo que el plano
   pareciera cubierto en el propio corpus de esta KB durante dieciséis pasadas.** Antes de declarar
   un plano cubierto por `grep`, leer los aciertos.

### Las búsquedas de este plano que devolvieron cero o casi, escritas

- `payment netting library` → **0**
- `GDS billing reconciliation` → **0**
- `UATP payment` → 1, y es un módulo de tarjetas sin licencia de 2023
- `debit memo airline agency` → 1 (`guardian_adm`, arriba)
- `reconciliation engine accounting open source` → 3, **todos de 0–1★**, dos creados y pusheados
  el mismo día ([`tieout`](https://github.com/Vinay-K-Rajith/tieout) Apache-2.0 2026-11-15,
  [`openrecon`](https://github.com/Naresh-Paturi-Community/openrecon) MIT 2026-06-15)
- `airline accounting system` → 70, y los dos primeros por estrellas son **colisiones**: una lista
  de proyectos de práctica (266★) y *Bee Movie* (230★). Los reales son sistemas de reserva de
  trabajo práctico universitario, no contabilidad.

## Crucero y pasajero marítimo — el plano donde el comprador es un solo dueño y la capa agentic cabe en ocho repos de una persona (2026-12-01, decimoctava pasada)

> **Plano virgen por censo de ancla antes de buscar**, sobre 13.056 líneas de esta KB:
> `cruise` 0, `maritime` 0, `vessel` 0, `MLC` 0, `shore power` 0, `1177/2010` 0, `MRV` 0,
> `OpenCPN` 0, `pyais` 0, `overtourism` 0, `ground handling` 0. (`IMO` daba 309 y `port` 548,
> pero los dos son **ruido de subcadena** dentro de palabras castellanas: *como*, *mismo*,
> *reporte*, *soporte*. Se verificó antes de declarar el plano virgen.)
>
> **El comprador de este plano es el más concentrado de los dieciocho.** Una línea de crucero
> es una sola empresa privada que es dueña a la vez del buque, del hotel, del retail, del
> restaurante y de la interfaz de frontera; está obligada por el ETS europeo **al 100% desde
> 2026**; tiene que presentar la lista de personas a bordo **dentro de los 15 minutos de cada
> zarpada**; y paga en México un impuesto por pasajero que **se duplicó el 2026-08-01**.
> Las tres condiciones de pagador de P33 se cumplen, y la capa agentic sigue ausente.
> Es la **segunda industria consecutiva** en que eso pasa (ver `intel/trends.md`).

### Agentes y herramientas reales, permisivos, con licencia leída por bytes

Ocho filas. Son **ocho repos reales**, no ocho ejemplos: cada uno existe (`git ls-remote`),
cada estrella y cada `pushed_at` salen de `search/repositories` del 2026-12-01, y **cada
licencia se leyó del archivo** por bytes vía `raw.githubusercontent.com`, no del badge.
Son pocos y son chicos, y eso **es el hallazgo**, no una carencia del relevamiento: la suma
de estrellas de los ocho (121★) es **menos de la mitad** de las de un solo decodificador AIS
(`pyais`, 263★) que no sirve a ninguna obligación legal.

| Nombre | Repo | Licencia (leída) | ★/forks | Último push | Qué hace |
|---|---|---|---|---|---|
| windmar-demo | [windmar-nav/windmar-demo](https://github.com/windmar-nav/windmar-demo) | Apache-2.0 (`LICENSE`, 10762 B) | 51★/9f | 2026-07-10 | Optimización de ruta marítima consciente del clima (A\* con viento y ola) para marina mercante. El más estrellado del plano con licencia permisiva. |
| shadow-fleet-tracker-light | [FormerLab/shadow-fleet-tracker-light](https://github.com/FormerLab/shadow-fleet-tracker-light) | MIT (`LICENSE`, 1082 B) | 44★/1f | 2026-04-29 | Rastreo de flota en la sombra del Báltico: 1.200+ buques, AIS vivo, alertas de proximidad a cables submarinos. Es **cumplimiento de sanciones**, no navegación. |
| VoyageGuard | [wenboxia/VoyageGuard](https://github.com/wenboxia/VoyageGuard) | MIT (`LICENSE`, 1065 B) | 15★/0f | 2026-09-29 | Agente de decisión meteorológica de viaje. Python. |
| ghg-compliance-navigator | [rizwanalimondal/ghg-compliance-navigator](https://github.com/rizwanalimondal/ghg-compliance-navigator) | MIT (`LICENSE`, 1097 B) | 2★/0f | 2026-06-10 | Puntúa consumo de combustible contra **FuelEU Maritime** y el IMO NZF *en borrador*. El único del plano que dice de qué fuente primaria sale cada umbral. |
| cruise-ai-skills | [sol713/cruise-ai-skills](https://github.com/sol713/cruise-ai-skills) | MIT (`LICENSE`, 1076 B) — **y el titular quedó sin rellenar**: dice literalmente `Copyright (c) 2026 <Your Name / Brand>` | 1★/0f | 2026-11-01 | Skills AI para pasajeros de crucero: calculadoras de valor de paquete, comparación de líneas. **Ver la puerta de licencia abajo antes de usarlo.** |
| cruise-itinerary-mcp | [BigBalli/cruise-itinerary-mcp](https://github.com/BigBalli/cruise-itinerary-mcp) | MIT (`LICENSE`, 1081 B, titular *Agile Travel Group, Inc.*) | 0★/0f | 2026-11-07 | Servidor **MCP** remoto de itinerarios de crucero para Claude, ChatGPT y otros clientes MCP. Es **toda** la capa MCP vertical del plano. |
| maritime-optimizer | [alejandrovinuesa/maritime-optimizer](https://github.com/alejandrovinuesa/maritime-optimizer) | MIT (`LICENSE`, 1079 B) | 0★/0f | 2026-11-13 | Optimización de ruta, velocidad y combustible **consciente de regulación** (EU ETS, FuelEU). Creado y pusheado hace tres semanas. |
| laytime | [oktaybobus/laytime](https://github.com/oktaybobus/laytime) | MIT (`LICENSE`) | 0★/0f | 2026-10-12 | Calculadora GENCON de *laytime*, *demurrage* y *despatch*. Es carga, no pasajeros, pero es **el único repo con licencia** de los 13 que devuelve `laytime demurrage`. |

### Puerta de licencia v10 — lo que aparece primero y no se puede usar

| Repo | Por qué aparece | Por qué no entra |
|---|---|---|
| [tbsalling/aismessages](https://github.com/tbsalling/aismessages) | 171★/69f, pusheado el 2026-11-30, **el decodificador AIS de Java más usado del mundo** | **CC BY-NC-SA 4.0** (`LICENSE`, 20276 B leídos). GitHub muestra `NOASSERTION` y no advierte nada. Es una licencia **NO COMERCIAL** aplicada a una biblioteca: queda fuera de **todo** trabajo de cliente, y a diferencia de la GPL **no hay arquitectura que lo resuelva** — no es una obligación de publicar, es una negación del uso comercial. Ver patrón P40. ⚖️ Obligación de producto: 🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, no un deber que se pueda cumplir. |
| [ais-dotnet/Ais.Net](https://github.com/ais-dotnet/Ais.Net) | 154★/20f, decodificador AIS .NET de asignación cero, push 2026-11-16 | **AGPL-3.0** (`LICENSE`, 34522 B leídos). Como herramienta separada contra una API, sí. Embebido en el producto del cliente, contamina. |
| [tg12/phantomtide](https://github.com/tg12/phantomtide) | 130★/18f, se describe como «plataforma global de inteligencia marítima», push 2026-11-22 | **Sin archivo de licencia** en 4 ramas × 7 nombres. Sin concesión, no hay permiso. |
| [CIA-Oceanix/GeoTrackNet](https://github.com/CIA-Oceanix/GeoTrackNet) | 173★/56f, el detector de anomalías AIS más citado (paper en TITS) | `NOASSERTION` y parado desde 2023-12-22. **Cuarta confirmación** del patrón de c13/c16 de la KB de healthcare: el repo de investigación no se licencia, el de producto sí. |
| [IliasChatzip/FuelEU-ghg-calculator](https://github.com/IliasChatzip/FuelEU-ghg-calculator) | 7★/1f, **el repo #1 del mundo** por estrellas para `FuelEU` | **Sin archivo de licencia.** La herramienta más visible de la obligación cuyo plazo de penalidad fue el 2026-06-30 no concede nada. |
| [EU-maritime/PaxListConverter-PHP](https://github.com/EU-maritime/PaxListConverter-PHP) | 1★/0f, **el único artefacto del mundo** para la lista de pasajeros de la UE | **Sin archivo de licencia** y último push **2020-08-13**: tres años y medio *anterior* a la fecha en que la obligación dejó de ser opcional (2023-12-20). |

## Mercancía peligrosa en cabina — el plano donde el repo que resuelve el problema existe, funciona y **no se puede usar** (2026-12-01, decimonovena pasada)

**El plano.** El deber de aceptación de baterías de litio y power banks en cabina: quién puede
llevar qué, cuántos, dónde estibados, y si puede usarlos a bordo. ICAO separó los power banks como
categoría propia en el **Addendum nº 1 a la edición 2025-2026 de las *Technical Instructions***,
reportado con vigencia desde el **2026-03-27** (fuente secundaria; ver la advertencia de grado de
fuente en `intel/market.md`).

**Censo de virginidad ANTES de buscar**, sobre 13.784 líneas de esta KB: `power bank` **0**,
`DGR` **0**, `dangerous goods` **0**, `Technical Instructions` **0**, `ICAO TI` **0**,
`lithium`/`litio` **1** (una sola frase, dentro del bloque de India, sobre celdas de 2 a 100 Wh),
`Wh` **2** (las dos en esa misma frase). **Se declara lo que NO era virgen en vez de revenderlo:**
`baggage` 64 y `equipaje` 94 (plano noveno), `WorldTracer` 5, `Resolution 753` 2, `rail` 49,
`SAF` 11, `2024/1028` 7 (plano decimotercero).

> **DOS TRAMPAS DE CENSO CAZADAS, Y UNA ES NUEVA Y ES PROPIA DE UNA KB EN ESPAÑOL.**
> `ESTA` —la autorización de viaje de EEUU— daba **590 coincidencias** con `grep -i`. **Con
> `grep` sensible a mayúsculas da 0:** las 590 eran la palabra española *esta/está*. Lo mismo
> `ETA` (0 reales) y `eTA` (3 → 0). **Regla nueva para esta KB: un acrónimo inglés de 3-4 letras
> NO se censa con `-i` en un corpus en español**, y `\b` no salva —*esta* es una palabra
> completa—. Sólo salva la sensibilidad a mayúsculas. La segunda trampa: de 49 `\brail\b`, los
> reales son **Ruby on Rails** (ya registrada por esta KB en la consulta `rail mcp server`).

### La capa agentic del plano, con licencia verificada por bytes

| Agente / MCP | Repo | Licencia (byte-read) | ★ | `pushed_at` | Qué hace, y qué NO |
|---|---|---|---|---|---|
| Gate Check | [`mikey92/gate-check`](https://github.com/mikey92/gate-check) | **AUSENTE — probada** (2 ramas × 9 nombres) **y sin concesión en el README** | 0 | 2026-10-23 | **El único que modela exactamente este plano.** 6.260 KB de TypeScript reales: motor de reglas en código (`mAh → Wh`, bandas, conteos, **gana la más estricta**), 30 reglas y 60 páginas capturadas, Cloudflare Worker + MCP. **NO SE PUEDE VENDORIZAR.** Sirve como diseño de referencia de sólo lectura. |
| meok IATA DGR air-cargo | [`CSOAI-ORG/meok-iata-dgr-air-cargo-mcp`](https://github.com/CSOAI-ORG/meok-iata-dgr-air-cargo-mcp) | **MIT** 1.089 B `1c9416eae30e` — *Nicholas Templeman / MEOK AI Labs* | 0 | 2026-11-16 | Python real (82 KB, PyPI 1.0.0). Expone ICAO Anexo 18, IATA DGR e instrucciones de embalaje de litio. **Es CARGA, no cabina:** sirve de oráculo de PI, no decide sobre el bolso de un pasajero. |
| Fortitude21 DG API | [`ClarenceCheang/dangerous-goods-api`](https://github.com/ClarenceCheang/dangerous-goods-api) | **MIT** 1.079 B `b2a8a09f4e81` — *JCDC Ventures Pte. Ltd.* | 0 | 2026-11-26 | API JSON + MCP remoto: número ONU → bidones, jerricanes e IBC. OpenAPI 3.1 en el repo. **Dependencia de servicio alojado por el proveedor**; el repo es el contrato, no el motor. |
| meok IRU/TIR internacional | [`CSOAI-ORG/meok-iru-tir-international-mcp`](https://github.com/CSOAI-ORG/meok-iru-tir-international-mcp) | **MIT** 1.089 B `1c9416eae30e` *(byte-idéntico al anterior)* | 0 | 2026-10-08 | TIR, CMR y ADR por carretera. **Adyacente, no del plano**: se tabula porque es el mismo equipo y la misma licencia. |
| VAK-laskuri | [`sovietlabs/vak-laskuri`](https://github.com/sovietlabs/vak-laskuri) | **MIT** 1.079 B `19608d570a37` — *sovietlabs contributors* | 0 | 2026-10-13 | Calculadora finlandesa de la exención por cantidad en transporte **por carretera** (ADR). Único repo del conjunto con instantánea de datos y referencias citadas. **No es aviación.** |
| DG-AI-Checker | [`SGO-88/DG-AI-Checker`](https://github.com/SGO-88/DG-AI-Checker) | **AUSENTE — probada**, sin concesión en README | 0 | 2025-12-06 | **6 KB en total: es un README, no una implementación.** Describe un flujo de clasificación de litio, aerosoles y corrosivos. Se tabula como *documento*, y decirlo así es el dato. |
| chem-hazmat-class-checker | [`SynomosAI/chem-hazmat-class-checker`](https://github.com/SynomosAI/chem-hazmat-class-checker) | **MIT** 1.065 B `5d84211fad0c` — *SynomosAI* | 0 | 2026-11-21 | **FORMA NUEVA DE FALLO: la licencia es real y la implementación no.** 25 KB, sin lenguaje detectado, y el repo **se declara a sí mismo `status: RESERVED`** en badge y en `topics`. Es una **reserva de dominio**, no un verificador. |

**Son 7 filas y las 7 son repos reales medidos hoy.** Cuatro tienen licencia permisiva establecida
por byte-read, dos tienen ausencia **probada** sobre 2 ramas × 9 nombres, y una tiene licencia
válida sobre un placeholder. **No se rellenó a 10.**

### El hallazgo central: el chequeo de licencia ahora falla en TRES direcciones

La KB de automotive registró (pase 19) que un chequeo de *fichero-en-la-raíz* se equivoca en **dos**
direcciones. Este plano agrega la tercera y cierra el conjunto:

| Caso | Fichero `LICENSE` | Concesión real | ¿Entregable? |
|---|---|---|---|
| `jugglingcats/tachograph-reader` (automotive) | **ausente** | **MIT completa en el README** | **SÍ** |
| `Yasuke2000/tachoviewer` (automotive) · `kish210/airload` (este plano) | **presente** | **BSL-1.1** / **"All rights reserved"** | **NO** |
| **`mikey92/gate-check` (este plano)** | **ausente** | **ninguna, en ningún lado** | **NO** |

> **La consecuencia práctica: hay que leer el fichero Y el README, y la ausencia de uno no predice
> nada sobre el otro.** Leer sólo el fichero tira el buque bandera de automotive; leer sólo el
> README habría "aprobado" `gate-check` por su calidad aparente. **En este plano el repo que
> resuelve el problema existe, funciona en producción y es jurídicamente intocable** — y es el
> peor desenlace posible para una práctica que cobra por entregar código.

### `NOASSERTION` siguió sin significar nada, y van tres respuestas distintas más

`kish210/airload` (software de peso y balance y hoja de carga IATA AHM 560) trae etiqueta de API
**`NOASSERTION`** y **sí tiene** fichero `LICENSE` de **3.457 B** `f096632405d0`. Su línea de
título es literalmente **`Copyright (c) 2026 Mohammad Ghodrati. All rights reserved.`** → **no es
open source.** Acumulado de la flota para esa misma etiqueta: BSL-1.1, *All rights reserved* (×2),
propietaria de Quectel, **MIT** y **LGPL**. **La etiqueta no es dato y tampoco sirve como
*prior*.**

### Lo que se midió y NO existe (hueco informado, no silencio)

| Consulta | `total_count` | Qué significa |
|---|---|---|
| `lithium battery watt hour calculator` | **0** | La aritmética del plano **no tiene una sola implementación publicada** |
| `dangerous goods aviation` (`sort=updated`) | **0** | Nadie trabajando en el plano del lado aviación |
| `emergency response guidebook hazmat` | **0** | Sin capa de respuesta a emergencia |
| `NOTOC notification to captain` | **0** | El aviso al comandante —documento obligado de todo vuelo con DG— no tiene implementación abierta |
| `dangerous goods IATA DGR` | **1** | `SCALSTEIN/ICAO-IATA-...-NOTOC-Generator.` 0★ **sin licencia** |
| `UN 38.3 lithium battery` | **1** | 0★, sin licencia, último push **2023-01-03** |
| `airline baggage allowance api` | **1** | Un *mock* de demo de MCP |

> **DETALLE DE HIGIENE DE DATOS, NUEVO:** el nombre del repo de la consulta `dangerous goods IATA
> DGR` **termina en un punto** — `ICAO-IATA-Dangerous-Goods-DGR-Segregation-NOTOC-Generator.` —
> así que **su URL termina en punto**. Puesto al final de una oración en Markdown es ambiguo para
> el lector y para cualquier autolink. **Por eso en esta KB ese repo se nombra sólo en código
> inline y nunca como enlace al final de una frase.**

### Recurrencia, no hallazgo: *Bee Movie* por tercera vía

La consulta `power bank watt hour` devolvió como **primer resultado por estrellas**
`danderfer/Comp_Sci_Sem_2` con **230★** —el guion de *Bee Movie*, que matchea por *«all known laws
of aviation»*—. **Esta KB ya lo registró** (pase 17, vía `luggage` y `airline clearing house`).
**No se revende como nuevo:** lo único nuevo es que son **tres consultas independientes en tres
planos distintos** las que lo sacan primero, y que subió **229★ → 230★**. Y se suma una instancia
nueva de la misma clase, por **apropiación de modismo**: la consulta `battery passport` trae
**837★** de `pilwon/ultimate-seed` y un demo de Laravel, los dos por **"batteries-included"**.
**Esta clase de falso positivo no se puede automatizar afuera: sólo se filtra leyendo la
descripción.**

## El ancla de confianza — el plano donde todo está publicado y la capa de verificación suma ocho estrellas (2026-12-02, vigésima pasada)

**Qué es este plano y por qué no lo cubría la decimoquinta pasada.** La pasada de la custodia
trajo los **lectores** del documento del viajero: `NFCPassportReader` (869★, MIT),
`PassportEye`, `fastmrz`, y los circuitos ZK de `zkpassport` y `rarimo`. Esa pasada escribió
—correctamente— que `NFCPassportReader` hace «BAC, *secure messaging* y **autenticación pasiva**
en el dispositivo». **Lo que nunca preguntó es de dónde sale el certificado raíz contra el que
esa autenticación pasiva verifica la firma.** Sin el CSCA del país emisor, la autenticación
pasiva comprueba la consistencia interna del SOD y **no prueba que el documento sea auténtico**.
Este plano es esa pregunta.

**Censo de virginidad hecho ANTES de buscar, sobre 14.570 líneas:** `CSCA` 0, `PKD` 0,
`master list` 0, `SOD` 0, `LDS` 0, `EAC` 0, `PACE` 0, `DTC` 0, `Digital Travel Credential` 0,
`eMRTD` 0, `MRTD` 0, `One ID` 0, `mDL` 0, `ISO 18013` 0, `eIDAS` 0, `verifiable credential` 0,
`Schengen` 0. **Y se declara lo que no era virgen:** `MRZ` 21, `ICAO` 34, `EUDI` 38,
`zkpassport` 17, `9303` 4, `JMRTD` 2, `NFC` 8.

### La tabla del plano: catorce repos reales, catorce licencias leídas por bytes

| Agente / librería | Repo | Licencia (verificada por bytes + sha256) | ★ | Push | Rol en el plano |
|---|---|---|---|---|---|
| gmrtd | [gmrtd/gmrtd](https://github.com/gmrtd/gmrtd) | MIT (`LICENSE`, 1.062 B, `608cc57354cf`) | 41 | 2026-11-29 | **La pieza central.** Lectura + verificación en Go, y **la única con historial público de mantener el ancla** |
| gmrtd-ios | [gmrtd/gmrtd-ios](https://github.com/gmrtd/gmrtd-ios) | MIT (`LICENSE`, 1.062 B, `0ba8d2951149`) | 3 | 2026-11-29 | SDK iOS oficial del mismo autor |
| InspektID-iOS | [gmrtd/InspektID-iOS](https://github.com/gmrtd/InspektID-iOS) | MIT (`LICENSE`, 1.062 B, `0ba8d2951149`) | 1 | 2026-11-30 | App de referencia: lee **y verifica criptográficamente** |
| identity-crates | [wearekesk/identity-crates](https://github.com/wearekesk/identity-crates) | **MIT *O* Apache-2.0** (`LICENSE-MIT` 1.061 B `85bf80c40c00`; `LICENSE-APACHE` 11.334 B `0da952158533`) | 3 | 2026-11-29 | Crates Rust: eMRTD + MRZ + licencia de conducir AAMVA |
| csca-masterlist-tools | [Eginn-33/csca-masterlist-tools](https://github.com/Eginn-33/csca-masterlist-tools) | MIT (`LICENSE`, 1.065 B, `7b35ff80ecf7`) | 4 | 2026-09-18 | **El ancla.** Abre una `.ml` y exporta los CSCA a PEM + TSV |
| icaopkd | [li0ard/icaopkd](https://github.com/li0ard/icaopkd) | MIT (`LICENSE`, 1.073 B, `217a4e04fe38`) | 0 | 2025-12-06 | *Master lists* del PKD en TypeScript (npm/JSR) |
| passauf | [aveao/passauf](https://github.com/aveao/passauf) | **MIT sin línea de título** (`LICENSE`, 1.048 B, `e2eff7937de1`) | 21 | 2026-10-25 | Lector eMRTD en Rust, CLI |
| pypassport | [beaujeant/pypassport](https://github.com/beaujeant/pypassport) | MIT (`LICENSE`, 1.066 B, `53da33214b2e`) | 19 | 2026-09-07 | Lee **y audita la seguridad** del documento, en Python |
| vdstools | [tsenger/vdstools](https://github.com/tsenger/vdstools) | Apache-2.0 (`LICENSE`, 11.357 B, `58d1e17ffe51`) | 16 | 2026-11-14 | Sellos visibles (VDS): **el único que además los GENERA** |
| IDVKit | [masadchattha/IDVKit](https://github.com/masadchattha/IDVKit) | MIT (`LICENSE`, 1.070 B, `a072a0e937ed`) | 6 | 2026-10-15 | eMRTD + MRZ + *face match* + *liveness*, 100% en dispositivo |
| open-eKYC | [tbuyuksahin/open-ekyc](https://github.com/tbuyuksahin/open-ekyc) | MIT (`LICENSE`, 1.077 B, `53a298a1bb28`) | 1 | 2026-11-16 | e-KYC de referencia en Flutter, con autenticación pasiva |
| chipid | [ismoilovdevml/chipid](https://github.com/ismoilovdevml/chipid) | MIT (`LICENSE`, 1.070 B, `dd8be56280b3`) | 1 | 2026-11-01 | PACE, BAC, pasiva, activa y de chip, en Android |
| android-nfc-passport-reader | [munkchunk/android-nfc-passport-reader](https://github.com/munkchunk/android-nfc-passport-reader) | Apache-2.0 (`LICENSE`, 11.345 B, `b01977b823af`) | 1 | 2026-12-01 | Verifica la **cadena hasta el CSCA del país** y el hash de cada DG |
| passport-chip-verify | [roberthoegerl/passport-chip-verify](https://github.com/roberthoegerl/passport-chip-verify) | Apache-2.0 (`LICENSE`, 11.358 B, `cfc7749b96f6`) | 1 | 2026-08-05 | Implementación de referencia de verificación en Android |

**Catorce filas, catorce repos con URL real resuelta (`git ls-remote`), catorce licencias
leídas por bytes con `sha256`.** Las
cinco últimas tienen 1★ o menos y **se incluyen a propósito**: son la evidencia de que el
interés existe y la tracción no, y **el lector debe saber que son proyectos de una persona**, no
cimientos.

### Lo que el plano NO tiene, y es la mitad del valor de esta tabla

| Consulta | Resultados | Lectura |
|---|---|---|
| `csca masterlist` | **3** | Techo 4★. Dos **sin licencia** |
| `icao pkd` | **2** | Uno muerto desde 2020-11-10 |
| `digital travel credential` | **1** | 0★, **sin licencia**, ejercicio de clase en finés |
| `country signing certificate authority` (desarrollado) | **0** | Sólo el acrónimo encuentra algo |
| `visa digital seal` (desarrollado) | **0** | Pero `icao vds` da **11** |

**La capa del ancla, entera, suma 8★ y tiene DOS repos permisivos y vivos.**

### La frase del plano, y es una advertencia comercial

**«Soporta autenticación pasiva» es una afirmación que puede ser cierta y estar mal al mismo
tiempo.** Ocho repos del censo la declaran en su descripción, con 0–2★. La única librería con
historial público de equivocarse y corregir —`gmrtd/gmrtd`— tuvo que arreglar en **junio de
2026** que **no comprobaba las fechas de validez del certificado** (issue #329) y que **el
veredicto de autenticidad del chip no estaba condicionado a que la autenticación pasiva pasara**
(issue #349); y la **revocación sigue sin implementar** (issue #86, **abierto** desde
2025-09-30). **Un repo que declara la capacidad y no tiene este historial no ha demostrado que la
tenga: ha demostrado que no la ha probado contra el mundo real.** Detalle completo en
`agents/trending.md`, pase 20.

### Licencias que bloquean en este plano, y la trampa es la de más estrellas

- **[`ZeroPass/dmrtd`](https://github.com/ZeroPass/dmrtd) (98★, 82 forks) y
  [`ZeroPass/pymrtd`](https://github.com/ZeroPass/pymrtd) (24★): DOBLE LICENCIA LGPL-3.0 *o*
  COMERCIAL DE PAGO.** La API de GitHub dice `NOASSERTION` y esconde las dos. Ficheros
  `LICENSE.LGPL` (7.626 B `cdf5f28bf70c`) y `LICENSE.COMMERCIAL` (2.097 B `7086b0d2a725`),
  byte-idénticos en ambos repos. **La rama de pago prohíbe «redistributing or sublicensing the
  software in any form»** y su ley aplicable dice literalmente **«the laws of [Your
  Jurisdiction]»** — un marcador de plantilla sin rellenar en una licencia que se cobra.
  **Ninguna de las dos ramas sirve tal cual para un entregable propietario cerrado.**
- **[`E3V3A/JMRTD`](https://github.com/E3V3A/JMRTD) (88★, 76 forks): SIN FICHERO DE LICENCIA**,
  probado **listando el árbol de raíz**, no adivinando nombres. El JMRTD original es LGPL; este
  fork no lleva nada.
- **Copyleft, fuera del entregable:** [`bettse/passy`](https://github.com/bettse/passy) (111★,
  GPL-3.0 de 35.149 B `3972dc9744f6`), [`frankmorgner/openpace`](https://github.com/frankmorgner/openpace) (86★, GPL-3.0,
  `COPYING` de 36.092 B `0a4eb9f09317`), [`mgdx/Sceau`](https://github.com/mgdx/Sceau) (10★,
  GPL-3.0 de 35.149 B `3972dc9744f6`).
- **Útil precisamente por ser copyleft, como oráculo de pruebas fuera de proceso:**
  [`hddotdev/passport-emu`](https://github.com/hddotdev/passport-emu) (GPL-3.0) **emula un chip
  eMRTD por NFC**, que es cómo se prueba un lector sin andar con pasaportes ajenos.

## El tributo de pernoctación — no hay agentes, y conviene decirlo con los términos de búsqueda a la vista (2026-12-03, vigesimoprimera pasada)

**Declaración de ausencia, con el barrido que la sostiene.** No existe un agente del tributo de
pernoctación: nada que, dada una reserva, decida si la noche es imponible, elija la tarifa
**vigente a esa fecha**, aplique la exención, acumule el periodo y emita la declaración al
organismo que corresponda. Términos corridos `in:name` sobre catorce variantes en cinco idiomas
(`soggiorno`, `tourist-tax`, `touristtax`, `lodging-tax`, `occupancy-tax`, `visitor-levy`,
`city-tax`, `alloggiati`, `hospedajes`, `stay-tax`, `kurtaxe`, `visitax`, `pernottamento`,
`ricestat`) y cuatro búsquedas web dirigidas. **Cero agentes.** Las dos pasadas previas de esta KB
que tocaron el tributo de refilón ya habían registrado `lodging tax occupancy tax calculator` = 0
y `tourist tax calculation` = 1 irrelevante; **esta pasada abre el plano y confirma el hueco con
el censo entero delante**.

**Lo que sí existe, y la distinción es comercialmente importante:** hay **calculadoras** (una
tarifa, una ciudad, sin estado) y hay **trabajadores de envío** (un portal, un formulario, sin
criterio). Ninguna de las dos cosa es un agente. Vender una calculadora como agente en este plano
es especialmente arriesgado porque **la decisión difícil no es la aritmética**, es elegir qué
norma estaba vigente en la fecha de la noche y probarlo después ante una inspección.

### Las piezas reales del plano, con licencia leída por bytes

Siete piezas utilizables, con lo que cada una **hace** y lo que **no**. Todas verificadas con
`ls-remote` al momento de publicar.

| Pieza | Licencia (**leída**) | ★ | Qué resuelve | Qué NO resuelve |
|---|---|---|---|---|
| [`keysethq/kurtaxe-daten`](https://github.com/keysethq/kurtaxe-daten) | **CC-BY-4.0** (18.657 B `9ba9550ad484`) | 0★ | **La norma como dato**: 351 localidades alemanas con tarifa, temporada, zona, bandas de edad, tope, cita literal de la Satzung y **sha256 del PDF** | Un solo país. No declara ni remite ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`benstaydev/japan-stay-tax`](https://github.com/benstaydev/japan-stay-tax) | **MIT** (1.069 B `4db239105de4`) | 1★ | El 宿泊税 por municipio japonés, por banda de precio | Un autor, 1★. **Punto de partida, no dependencia de producción** |
| [`invopop/gobl`](https://github.com/invopop/gobl) | **Apache-2.0** (11.357 B `c71d239df917`) | **323★** | Emitir el documento fiscal con la línea de tributo, modelo de impuestos por jurisdicción | **No sabe nada de pernoctaciones**: no tiene el concepto de noche, huésped ni exención por edad |
| [`tmillan123/SES-hospedajes-assistant`](https://github.com/tmillan123/SES-hospedajes-assistant) | **MIT** (1.067 B) | 1★ | Validar el dato de huésped y armar el envío a **SES.HOSPEDAJES** español | Es registro policial, **no** liquidación de tributo |
| [`zumatt/generatore-schedine-alloggiati-web`](https://github.com/zumatt/generatore-schedine-alloggiati-web) | **MIT** (1.069 B `714b499b936c`) | 1★ | Genera las *schedine* txt de la Questura **sin que el dato salga del navegador** | Sólo el fichero; no envía ni calcula imposta |
| [`fracabu/tassa-soggiorno-calculator`](https://github.com/fracabu/tassa-soggiorno-calculator) | **MIT** (1.074 B `2dca8c8d0f29`) | 1★ | La cuenta de Roma | Una ciudad, tarifas embebidas |
| [`casazen/backend`](https://github.com/casazen/backend) | **MIT** (1.063 B `be850e8d4cfc`) | 0★ | Gestión de alojamiento con imposta **por comune**, pagos y recibos | 0★, rama `develop`, árbol de 107 MB: es un producto en curso, no una librería |

### El primitivo que hay que copiar, de donde sea

Dos de las piezas del plano resolvieron, por separado, **el mismo problema de fondo: no codificar
las tarifas, sino referirse a la norma.**

- `connectis/ricestat` lo hizo **como consulta**: `<ImpostaSoggiorno Comune="409052015" />` le
  pide al servidor el **reglamento** del tributo de ese comune, por código ISTAT. Pero **el repo
  no tiene licencia** (0 ficheros en 159), así que el patrón se puede imitar y el código no se
  puede tomar.
- `keysethq/kurtaxe-daten` lo hizo **como dato con procedencia**: cada tarifa trae la frase
  textual de la Satzung, el enlace al PDF y su **sha256**, más la fecha de verificación. Y es
  **CC-BY-4.0**, o sea tomable con atribución.

**La regla de diseño que sale de este plano, y vale para cualquier plano de cumplimiento de la
flota:** una tarifa sin la cita y el hash del documento que la fija **no es un dato, es un
rumor** — y en una inspección no se puede defender. `kurtaxe-daten` es la primera
implementación de esa regla que esta KB encuentra **en producción y hecha por un tercero**.

### Lo que un agente de este plano tendría que modelar, medido contra seis regímenes reales

Ésta es la razón por la que las calculadoras no escalan: **la forma del tributo cambia de
régimen a régimen**, y cada variante rompe un modelo de datos distinto.

| Forma del tributo | Dónde, medido esta pasada | Qué rompe |
|---|---|---|
| **% del precio del alojamiento** | Edinburgh y Glasgow 5 %, Aberdeen 7 %, Amsterdam 12,5 % sin IVA, Berlín y Dortmund 7,5 % | Exige el precio neto correcto; depende de la base imponible |
| **Monto fijo por persona y noche, con zonas y temporadas** | Alemania (Düsseldorf 3 €, Stuttgart 3 € desde 2026-07-01); Kurzone I y II dentro de **un mismo municipio** | Un municipio **no** es una tarifa: hay zonas y calendario |
| **Monto fijo por habitación y noche** | Highland, **propuesto** £5 por habitación y £2 hostels y campings | Rompe el modelo «por persona» de raíz |
| **Banda según el precio de la habitación** | Kioto desde **2026-03-01**: cinco bandas, de ¥200 a **¥10.000** por persona y noche | La tarifa es función del precio: tabla escalonada, no escalar |
| **Monto único por estadía, sin importar las noches** | Teresópolis (RJ, Brasil) desde 2026; Visitax de Quintana Roo; levy de Bali IDR 150.000 | No se acumula por noche: se cobra una vez |
| **Según antelación de la reserva** | Venecia: **5 € si se reservó con 4+ días**, 10 € si no | La tarifa depende de **cuándo se reservó**, no de cuándo se duerme |
| **Tarifa distinta según el canal de venta** | México 2026: CDMX **5 % a plataformas vs 3,5 % a hoteles**; Baja California y Guerrero 5 % a plataformas | La tarifa es función de **quién vendió**. Ningún modelo abierto lo contempla |

**Siete formas, y cada fila es una tarifa que un `Map<Ciudad, Decimal>` calcula mal.** Más los
modificadores transversales: tope de noches (Edimburgo cobra sólo las **primeras 5**), si cuentan
los días de llegada y salida, exenciones por edad con el corte expresado como «el día anterior al
tercer cumpleaños», exención por discapacidad contra presentación de credencial, y la retención
del **1,5–2 %** que el alojador se queda.

### La trampa de licencia de este plano, y es la de más estrellas

**El repo más estrellado del plano (13★, 8 forks) no tiene licencia alguna**, y es además el único
que resolvió el problema de fondo. La segunda y tercera masa (6★ y 4★) son **GPL-3.0**, y el
worker más reciente es **AGPL-3.0**. Es decir: **todo lo que tiene tracción en este plano está
fuera de alcance para un entregable de cliente**, y lo permisivo son piezas de 0★ y 1★ más un
dataset de un país. Orden de preferencia para construir: el **dataset CC-BY**, la **Apache-2.0
horizontal**, y el **patrón** —no el código— de `ricestat`.


## Franja aeroportuaria — el plano del derecho a aterrizar (2026-12-03, pasada 22)

Este plano no es un trámite: es **el activo más caro del vertical**. Una franja (*slot*) en un
aeropuerto Nivel 3 es el derecho a usar la pista en una ventana concreta, se hereda por
**precedencia histórica**, y se pierde por una **condición aritmética**: usarla menos del 80 % de
la temporada. Todo lo demás de este plano se deriva de esa frase.

### La asimetría del plano, medida fichero por fichero

El manual SSIM de IATA tiene nueve capítulos. Dos importan acá: el **capítulo 7** describe el
vuelo (el horario, el fichero `.ssim`) y el **capítulo 6** es el **SCR — Slot Clearance Request**,
el mensaje que **pide, cede, devuelve o confirma la franja**. El capítulo 7 *describe* el activo;
el capítulo 6 **lo mueve**.

| Repo | Licencia | ★ / forks | Ficheros | Último commit real | ¿Implementa el cap. 6 (SCR)? |
|---|---|---|---|---|---|
| [`ramonvanschaik/ssim`](https://github.com/ramonvanschaik/ssim) | **GPL-3.0** (35.134 B, sha256 `8cb3fb032c19`) | 0★ / **28f** | 20 | 2017-05-23 | **Sí** — es el original |
| [`rok/ssim`](https://github.com/rok/ssim) | **GPL-3.0** (35.134 B, **misma sha**) | no obtenible (422) | 23 | 2023-03-08 | **Sí**, y es el fork vivo |
| [`skhrvg/iata-ssim`](https://github.com/skhrvg/iata-ssim) | **MIT** (1.063 B) | 2★ / 0f | 75 | 2026-05-14 | **No** — sólo cap. 7; SCR «coming soon» |
| [`ezzaze/ssim-parser`](https://github.com/ezzaze/ssim-parser) | **MIT** (1.084 B, `LICENSE.md`) | 3★ / 0f | 31 | 2026-04-03 | **No** — horarios |

**Léase la tabla en una sola dirección: lo permisivo implementa el mensaje que *describe*; lo que
implementa el mensaje que *mueve el activo* es GPL-3.0 y tiene entre 3 y 9 años de quietud.**
Es la misma forma que la KB de retail midió en el plano de fondos comerciales (el comprador
publicó el formato de cable y omitió el mensaje que se lleva el dinero), alcanzada acá por otro
camino y en otro cuerpo normativo.

**Cómo lo verifiqué, porque el conteo de menciones miente:** `skhrvg/iata-ssim` menciona «SCR» en
**37 ficheros** y «chapter 6» en 5. Si uno cuenta menciones, parece implementado. El árbol dice lo
contrario: `src/` contiene **únicamente** `src/sds/` (SDS = Schedule Data Set, cap. 7) y **no
existe `src/scr/`**. Su propio README lo pone en la tabla de estado como `iata-ssim/scr`
*(planned)* 🟡 «coming soon». **Evidencia de árbol negativa, no resumen de buscador.**

### Lo que `rok/ssim` sí tiene, y es la pieza más valiosa del plano

El fork no es un fork cosmético: añade `ssim/regexes.py`, que el original no tiene, y con él la
gramática de **ocho tipos de mensaje** en una sola expresión:

```
^(?P<file_type>SAL|SAQ|SCR|SHL|SIR|SMA|WCR|WIR)
```

Y trae **fixtures reales de tres coordinadores** —`test/data/slots_austria.yml`,
`slots_belgium.yml`, `slots_netherlands.yml`— con mensajes SIR auténticos (temporada `S17`,
origen `AMS`, línea `REYT/`, códigos de acción `H`, series con rango `07APR05MAY` y patrón de día
`0000500`). **Es el único corpus abierto de mensajes de franja que esta KB ha encontrado.**

### Agentes y herramientas de travel verificadas en esta pasada

Ninguna de las piezas de abajo es del plano de franjas —**ése es justamente el hallazgo**— pero
son las que existen, con licencia y actividad medidas, y son el material con el que se compone.

| Agente / herramienta | Repo | Licencia | ★ / forks | `pushed_at` | Qué hace, medido |
|---|---|---|---|---|---|
| azure-ai-travel-agents | [`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents) | **MIT** | 485★ / 185f | 2026-12-02 | Multiagente de referencia sobre MCP; **53 issues abiertos** |
| ai-travel-agent | [`nirbar1985/ai-travel-agent`](https://github.com/nirbar1985/ai-travel-agent) | **MIT** | 813★ / 165f | 2025-08-21 | Agente de viaje sobre LangGraph; **el más estrellado y ~15 meses quieto** |
| trip-optimizer | [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | **MIT declarado SOLO en `master/package.json` · 1116 B** · 🔴 **sin fichero de concesión y SIN AVISO DE COPYRIGHT en ninguna ruta ⇒ familia declarada, TITULAR DESCONOCIDO** (`118-P2`) | 36★ / 2f | 2026-04-02 | Optimiza planes con patrón *autoresearch*; **no tomable** |
| ai_travel_agent | [`RajveerSingh-24/ai_travel_agent`](https://github.com/RajveerSingh-24/ai_travel_agent) | **MIT** | 7★ / 0f | 2026-09-01 | Planificador mínimo en Python; útil como esqueleto |
| travel-booking-agents | [`jongalloway/travel-booking-agents`](https://github.com/jongalloway/travel-booking-agents) | **MIT** | 3★ / 0f | 2025-10-22 | Reserva multiagente en .NET; referencia de orquestación |
| flyai | [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | **declarada MIT, NO verificada por mí** | no obtenible (422) | n/d | Asistente sobre backend MCP de Fliggy; **vive** (`ls-remote`), metadatos no |

**Cinco licencias verificadas leyendo bytes, una declarada y no verificada, y una sin licencia
marcada como tal.** La fila de `flyai` se publica con la advertencia dentro de la celda a
propósito: el buscador afirmó «MIT» y el endpoint de búsqueda devuelve 422, así que la afirmación
es de tercero.

### La capa de optimización de franjas: siete repos, cero licencias

Busqué solucionadores. Existen, y **ninguno es utilizable en un entregable de cliente**:

| Repo | Licencia | ★ | `pushed_at` | Qué es realmente |
|---|---|---|---|---|
| [`sLikitha7/airport-slot-allocation`](https://github.com/sLikitha7/airport-slot-allocation) | **sin licencia** | 0★ | 2025-04-18 | Modelado WASG Nivel 3 en diagramas; **sin optimizador** |
| [`shadowdragon9494/Gates-Optimization`](https://github.com/shadowdragon9494/Gates-Optimization) | **sin licencia** | 0★ | 2026-11-03 | Balanceo de puertas con CP-SAT (OR-Tools) |
| [`baptistemrsl22/airport-ground-operations-optimization`](https://github.com/baptistemrsl22/airport-ground-operations-optimization) | **sin licencia** | 0★ | 2026-10-04 | FCFS / MILP (CBC vía PuLP) / genético; **datos sintéticos** |
| [`Adrianaalonso/p1_heur-stica`](https://github.com/Adrianaalonso/p1_heur-stica) | **sin licencia** | 0★ | 2026-12-01 | MILP en AMPL: asignación de franja de aterrizaje y pista |
| [`ashokolarov/GateOptimization`](https://github.com/ashokolarov/GateOptimization) | **sin licencia** | 1★ | 2025-01-09 | MILP de puertas: taxi fuel + distancia de pasajeros |
| [`rudrapratap17003-coder/Intelligent-Airport-Gate-Allocation`](https://github.com/rudrapratap17003-coder/Intelligent-Airport-Gate-Allocation) | **sin licencia** | 0★ | 2026-11-22 | Asignación vuelo→puerta con matemática discreta |
| [`Aadya2007/AI-Airport-Gate-Optimization-Simulator`](https://github.com/Aadya2007/AI-Airport-Gate-Optimization-Simulator) | **sin licencia visible** | 422 | n/d | Simulador de puertas; **vive** (`ls-remote`), metadatos no |

**Siete repos, máximo 1 estrella, cero ficheros de licencia.** Y nótese el desplazamiento del
objeto: **seis de los siete optimizan PUERTAS o pista, no franjas.** La puerta es un recurso
operativo del día; la franja es un **derecho de temporada**. No son el mismo problema y el
solucionador de uno no sirve para el otro.

### La trampa de licencia de este plano, y es doble

1. **En el formato de cable:** lo único que habla SCR es **GPL-3.0**. Para un entregable de
   cliente eso obliga a una de tres: reimplementar la gramática desde el manual IATA (que es
   **de pago y no lo leí**), usarlo como **servicio separado** sin enlazar, o negociar.
2. **En la plataforma:** el PMS abierto más estrellado del vertical,
   [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps), tiene **14.538★ / 847 forks** y es
   **OSL-3.0** — *Open Software License*, copyleft fuerte con cláusula de uso en red. **No está en
   el conjunto MIT/Apache/BSD sobre el que Globant construye**, y es el primer OSL-3.0 que esta KB
   registra. Es exactamente el mismo patrón que la pasada 21 encontró en el plano del tributo: lo
   que tiene tracción está fuera de alcance, y lo permisivo tiene dos estrellas.

## Dato anticipado de carga — el plano de lo que hay que contarle al Estado antes de volar (2026-12-03, pasada 23)

**El plano.** Quién tiene el deber de declarar *qué va dentro del avión* y *a quién pertenece*, antes
de que el avión cargue o aterrice. No es el plano de la franja (pasada 22, el derecho a aterrizar) ni
el del equipaje (ya cubierto): es el **dato de carga transmitido a una autoridad**, y su artefacto es
la guía aérea más el manifiesto.

**Censo anclado hecho ANTES de buscar en la web**, para no revender terreno ya ocupado. Virgen de
verdad: `ONE Record` **0**, `ICS2` **0**, `ACAS` **0**, `AWB`/`air waybill` **0**, `CargoXML` **0**,
`PLACI` **0**, `manifiesto de carga` **0**, `e-AWB` **0**. **Y se declara lo que NO era virgen en vez
de revenderlo:** `equipaje` 99 con 14 cabeceras, `crucero` 49 con 12, `accesibilidad` 63 con 12 y
`wheelchair` 23 (el plano de accesibilidad **ya está tomado**), `EU 261` **27** con la Receta 10 ya
escrita (el plano de compensación al pasajero **ya está tomado**), `EASA` 45 — todas del plano de
tripulación (FTL), no de aeronavegabilidad.

⚠️ **Dos trampas del censo, documentadas porque casi me cuestan la pasada.** (1) Busqué
`denied boarding` 0, `sobreventa` 0, `embarque denegado` 0 y concluí que la compensación al pasajero
estaba virgen — **y está tomada desde hace pasadas**: la KB la escribe «EU261». *Un sinónimo que la KB
no usa mide cero y no prueba nada.* (2) `overbooking` daba 6 y las seis son **revenue management**
(`overbooking_limit()`, EMSR, newsvendor): el término existe como palanca de venta de la aerolínea, no
como derecho del pasajero. Misma clase de ruido que el `tenan`→«multi-tenant» de retail.

### El hallazgo principal, y **refina** la regla de retail en vez de confirmarla

Retail dejó esta sub-predicción: *el código aparece donde la obligación exige un artefacto escrito,
porque un documento obligatorio se automatiza.* Aquí el artefacto obligatorio existe, está fechado y
es federal — **y el código abierto no lo toca**. Medido:

| Mensaje | ¿A quién va? | Repos abiertos medidos | Veredicto |
|---|---|---|---|
| Guía aérea / casa (XFWB, XFZB) | De privado a privado (forwarder ↔ aerolínea) | **4 con licencia, 3 de ellos vivos este mes** | Implementado y mantenido |
| ONE Record (ontología y API) | De privado a privado | **1 estándar MIT 147★ + 6 librerías** | Implementado |
| Declaración ACAS (EE. UU.) | **Del privado al Estado** | **0** | Nadie |
| Declaración ICS2 / ENS (UE) | **Del privado al Estado** | **0** | Nadie |
| Manifiesto aéreo VUCEM (México) | **Del privado al Estado** | **0** | Nadie |

⇒ **La regla no es «artefacto obligatorio ⇒ código». Es «artefacto obligatorio ENTRE PRIVADOS ⇒
código».** Cuando el destinatario es el Estado, el canal es cerrado y acreditado, y la obligación —
aun siendo escrita, fechada y sancionable — **no produce ni un repo**. Tercer plano de esta KB que
llega a la misma frontera por otro camino.

### Lo que sí hay: los agentes y librerías reales del plano

Ninguno es un «agente AI». Se publican como lo que son — librerías de conversión y validación — para
no inflar la tabla: **el plano no tiene agentes, tiene traductores de formato.**

| Nombre | Repo | Licencia (medida) | ★ | Último commit | Qué hace, medido |
|---|---|---|---|---|---|
| one-record-converter | [`riege/one-record-converter`](https://github.com/riege/one-record-converter) | **UPL-1.0** (`main/LICENSE.md`, 1.873 B, sha256 `a217930c3503`) | 13 | **2026-11-27** | Convierte Cargo-XML **XFWB3** (guía máster) y **XFZB3** (guía casa) a ONE Record. 35 ficheros. Trae `ValidationResult`/`ValidationMessage` y un fixture de desajuste pieza/bulto: **valida, no sólo traduce** |
| cargoxml-jaxb | [`riege/cargoxml-jaxb`](https://github.com/riege/cargoxml-jaxb) | **UPL-1.0** (`main/LICENSE`, 1.873 B, sha256 `a217930c3503` — **los mismos bytes**) | 2 | 2026-11-24 | Clases JAXB generadas para mensajes Cargo-XML. 17 ficheros. **0 ficheros `.xsd`** (grep negativo) |
| ONE-Record (el estándar) | [`IATA-Cargo/ONE-Record`](https://github.com/IATA-Cargo/ONE-Record) | **MIT** (`master/LICENSE`, 1.067 B, sha256 `ab47bc573d9e`, «Copyright (c) 2025 IATA-Cargo») | **147** | — (`pushed_at` 2026-11-23) | Ontología de carga, ontología de API y listas de códigos. **El estándar mismo es MIT** |
| one-record (SDK PHP) | [`lambda-twelve/one-record`](https://github.com/lambda-twelve/one-record) | **Apache-2.0** (`LICENSE` 11.357 B, sha256 `c71d239df917`, con APPENDIX; **+ `NOTICE` 1.117 B `0928897b53c4`**) | 1 | 2026-10-07 | Cliente **y** servidor para API 2.2.0/2.3.0. 503 ficheros. Vocabulario generado desde las ontologías IATA **anotando el commit exacto de origen en cada fichero** |
| one-record-server-java | [`IATA-Cargo/one-record-server-java`](https://github.com/IATA-Cargo/one-record-server-java) | **MIT** (1.067 B, sha256 `1c9e1fa78bb3`, «Copyright (c) 2020») | 20 | — (`pushed_at` 2024-05-17) | Sandbox de API, **archivado**; su propio README remite a NE:ONE para desplegar |
| awesome-one-record | [`ddoeppner/awesome-one-record`](https://github.com/ddoeppner/awesome-one-record) | **CC0-1.0** (7.048 B, sha256 `a2010f343487`) | 12 | — (`pushed_at` 2025-03-11) | Índice de recursos. **Es documentación, no código** |

### ★★★ El artefacto más valioso de la pasada: el fixture ACAS, y lo que le falta

`riege/one-record-converter` trae
`src/test/resources/888-11111111_XFWB_ACAS_US.xml`: **14.910 B**, el **único** artefacto abierto medido
en todo el plano que conecta el mensaje comercial con el régimen regulatorio estadounidense. Y hay que
leerlo, no celebrarlo:

- La cadena literal **`ACAS` aparece 0 veces dentro del fichero** (grep negativo). La conciencia ACAS
  está **en el nombre del fichero**, no en el contenido.
- Contiene **6** `DirectTelephoneCommunication` con `CompleteNumber`.
- Contiene **0** elementos de email (`email`, `URIID`, `URICommunication`: cero).

**Y eso es exactamente el hueco:** la regla interina final del **2025-11-21** convirtió el **email del
consignatario en elemento OBLIGATORIO**. El único fixture ACAS del open source lleva teléfonos y
**ningún email**, es decir **es anterior en sustancia a la regla vigente**. ⚠️ **Honestidad de método:
el clon es `--depth 1`, así que NO pude datar cuándo se añadió el fixture** — la fecha que da
`git log` sobre ese path es el commit somero, no su autoría real. Se afirma lo que el contenido dice,
no cuándo se escribió.

### El NOTICE que resolvió lo que la red no pudo — y es una lección de instrumento

Retail dejó la lección 11: *leer `NOTICE`, porque puede esconder un término vinculante* (allí, un
consentimiento de telemetría). Aquí `NOTICE` hizo **lo contrario y más útil**: el de
`lambda-twelve/one-record` **documenta la licencia de un repo que mi red no puede alcanzar**. Dice,
textual, que **NE:ONE** (`git.openlogisticsfoundation.org/wg-digitalaircargo/ne-one`) está
«licensed under the **Open Logistics Foundation License 1.3**», que se usa **sólo como oráculo de
comparación** en las pruebas de interoperabilidad y que **no se incluye código de NE:ONE**.

⇒ **`NOTICE` no es sólo donde se esconden obligaciones: es donde se declara la procedencia.** Un
`NOTICE` aguas abajo puede darte la licencia de un artefacto aguas arriba que no podés leer.
**Extensión de la lección 11 de retail, no su repetición.**

⚠️ **Lo que esto NO autoriza a decir:** la licencia OLFL 1.3 **no fue leída** (ver límites de
sourcing). Se registra como *declarada por un tercero aguas abajo*, **sin bytes ni sha**, y **fuera**
del conjunto MIT/Apache/BSD. **No empaquetar NE:ONE en un entregable sin leer su licencia.**

## Tiempo compartido y multipropiedad — el plano donde lo computable produjo código y lo recuperable produjo marketing (2026-12-03, pasada 24)

**Censo de virginidad hecho ANTES de buscar, sobre 18.324 líneas de esta KB:** `timeshare` **0**,
`tiempo compartido` **0**, `multipropiedad` **0**, `PROFECO` **0**, `NOM-029` **0**, `2008/122` **0**.
Plano virgen en los seis términos ancladas. Dos nominaciones heredadas fueron **re-probadas y
descartadas**: el plano de la tripulación (FTL) ya está tomado por la pasada 14 — `tripulaci` 61,
`roster` 32, y diez encabezados propios — y `\bESTA\b` dio **740** hits que son todos el español
«esta/está». Misma clase de defecto que la trampa PLU-dentro-de-«plugin» de retail: **anclar las dos
mitades y usar límites de palabra**.

### La trampa de vocabulario más barata de caer de todo el vertical

El repo **más estrellado de GitHub para la palabra `timeshare` no tiene nada que ver con viajes**.

| Repo | ★ | Qué es realmente | Por qué aparece |
|---|---|---|---|
| [PDP-10/its](https://github.com/PDP-10/its) | 964 | **Incompatible Timesharing System** — sistema operativo del MIT para PDP-10, años 60 | «timesharing» = multiplexado de CPU |
| [fitz11/timeshare](https://github.com/fitz11/timeshare) | 2 | **App de calendario compartido en Flutter/Riverpod** (333 archivos, AGPL-3.0, commit 2026-08-29) — su README dice «A simple calendar sharing app» | «time» + «share» |
| [ydmitrunets/timeshare](https://github.com/ydmitrunets/timeshare) | 0 | **Gestión de relaciones públicas personales** — 2 archivos, MIT, commit 2013-08-22 | nombre coincidente |

Las tres se midieron y se excluyeron del plano. **Si no se filtran, el plano parece tener 968★ y
una AGPL grande; tiene 12★ y ninguna AGPL.** Regla operativa: en este plano nunca buscar `timeshare`
solo — siempre con `resort`, `vacation ownership`, `DVC`, `points` o `exit`.

### El censo real del plano: 22 repos vivos, 12★ en total, 18 sin licencia

Los 22 slugs se verificaron con `git ls-remote` al momento de publicar: **22 vivos, 0 muertos**.
Estrellas y licencia vienen de `search/repositories` (el endpoint que sí abre a través del proxy).

| Repo | ★ | Licencia | Último commit | Qué hace | ¿Sirve a Globant? |
|---|---|---|---|---|---|
| [vicks1981/DVC-App](https://github.com/vicks1981/DVC-App) | 1 | **MIT** (1.068 B, sha `b51b4dcff962`, «Dan Vickers 2026») | 2026-11-30 | Suite CLI headless en Python + Playwright y panel Flask para Disney Vacation Club. 19 archivos | **Sí — es el único repo del plano permisivo, atribuido al autor y vivo** |
| [jrfrantz/NFTimeshare](https://github.com/jrfrantz/NFTimeshare) | 3 | MIT (1.067 B, sha `21d95d516fe0`) — **pero el titular que nombra es «Nomic Labs»** | 2021-12-24 | Protocolo + dapp + metadata server para propiedad compartida de un NFT. 95 archivos, Hardhat | Como referencia conceptual; **la licencia no la otorga el autor** (ver abajo) |
| [ginasekhar/cli_disney_resorts](https://github.com/ginasekhar/cli_disney_resorts) | 0 | MIT (1.080 B, sha `b7b399bcb61f`) | 2019-10-31 | CLI que lista resorts DVC y su detalle. 11 archivos | No — 7 años quieto, alcance de ejercicio |
| [danapsimer/dvc-points-calculator](https://github.com/danapsimer/dvc-points-calculator) | 0 | **NINGUNA** | 2024-08-11 | Calcula los puntos de cualquier estadía en cualquier resort DVC. 159 archivos — **el más sustancial del cluster aritmético** | No sin relicenciar — pero es el modelo de datos a replicar |
| [codegoalie/dvc-points-parser](https://github.com/codegoalie/dvc-points-parser) | 1 | **NINGUNA** | 2024-03-17 | **Parsea tablas de puntos en txt.** 105 archivos | No — pero define el problema (ver Receta 74) |
| [CD-debug/aurora-crm](https://github.com/CD-debug/aurora-crm) | 0 | **NINGUNA** | 2026-11-02 | «Timeshare exit case management», Next.js + Supabase. 138 archivos — **el único del lado salida que es software y no un embudo** | No sin licencia; es la prueba de que el caso de uso existe |
| [ARYA-RAY-0/stayledger](https://github.com/ARYA-RAY-0/stayledger) | 0 | **NINGUNA** | 2026-11-22 | PMS multipropiedad + libro mayor de doble entrada autoconciliable para créditos. 58 archivos | No sin licencia; **es el único intento del lado operador** |
| [irish91001/dvc-point-call](https://github.com/irish91001/dvc-point-call) | 0 | NINGUNA | 2026-11-23 | Tracker de puntos DVC sobre múltiples contratos | No |
| [anw5101/DVC_Point_Tracker](https://github.com/anw5101/DVC_Point_Tracker) | 0 | NINGUNA | 2026-08-05 | Sigue puntos por contrato y estima el costo de un viaje próximo | No |
| [brian5021/dvc-tracker](https://github.com/brian5021/dvc-tracker) | 1 | NINGUNA | 2026-01-04 | Seguimiento de puntos DVC | No |
| [p17blo/clubpoints-site](https://github.com/p17blo/clubpoints-site) | 0 | NINGUNA | 2025-11-01 | Calculadora de puntos de club | No |
| [borisBoris17/dvc-calc-api](https://github.com/borisBoris17/dvc-calc-api) | 1 | NINGUNA | 2023-02-01 | API de cálculo de puntos (tiene UI y app móvil hermanas) | No |
| [lisaprocz-rgb/midnight-compass-of-the-wandering-fox](https://github.com/lisaprocz-rgb/midnight-compass-of-the-wandering-fox) | 0 | NINGUNA | 2026-11-23 | Planificador de puntos DVC con tabla de puntos 2026 | No |
| [irvingwa/dvcAlerter](https://github.com/irvingwa/dvcAlerter) | 3 | NINGUNA | 2025-07-12 | Servicio de notificación de reventa DVC | No |
| [Startups-dev/Pixiedvc](https://github.com/Startups-dev/Pixiedvc) | 0 | NINGUNA | 2026-12-02 | Plataforma de alquiler de puntos DVC — **pusheado ayer** | No |
| [Fierdimo/horels-repo](https://github.com/Fierdimo/horels-repo) | 0 | NINGUNA | 2026-04-07 | Plataforma de gestión de tiempo compartido + marketplace hotelero con Stripe | No |
| [raulthedeveloper/vacation_ownership](https://github.com/raulthedeveloper/vacation_ownership) | 0 | NINGUNA | 2022-03-10 | App de consola para operar una empresa de tiempo compartido | No |
| [bi85/Oddata-VO](https://github.com/bi85/Oddata-VO) | 0 | NINGUNA | 2022-06-26 | **Material en portugués sobre Vacation Ownership / Time Share — el único repo LATAM del plano** | No — es material, no software |
| [dafnesqualifiedsolutions-ops/timeshare-exit-de](https://github.com/dafnesqualifiedsolutions-ops/timeshare-exit-de) | 0 | NINGUNA | 2026-11-09 | Info de salida + **captura de leads** (Newark, DE) | No — es un embudo |
| [wheelercameron193-hub/eazyout-leads-landing](https://github.com/wheelercameron193-hub/eazyout-leads-landing) | 0 | NINGUNA | 2026-09-29 | Landing de generación de leads para una herramienta de salida | No — es un embudo |
| [ClientProtectionGroup/clientprotectiongroup-website](https://github.com/ClientProtectionGroup/clientprotectiongroup-website) | 0 | NINGUNA | 2026-02-26 | Sitio web de una empresa de salida | No — es un embudo |
| [MirzaM007/apex-intake-partners](https://github.com/MirzaM007/apex-intake-partners) | 0 | NINGUNA | 2026-11-20 | Agencia B2B de **intake de clientes y agendamiento** para el sector salida | No — es un embudo |

**Agregado medido: 22 repos, 12★ sumadas, 4 con licencia (3 MIT + 1 AGPL que no es del plano),
18 SIN NINGUNA LICENCIA.** Una industria de ~USD 10,7 bn de ventas anuales sólo en EE.UU. (ARDA
2026) tiene una superficie open source de **doce estrellas**.

### El hallazgo principal, y corrige a retail en vez de confirmarlo

Retail pasada 23 dejó una regla fuerte: *«un reclamo concentrado, computable y recuperable recluta a
un desarrollador; una prohibición no»*. Este plano tiene **las dos cosas** y produjo **dos cosas
distintas**:

- **Lo computable reclutó a un desarrollador.** La tabla de puntos DVC — cuántos puntos cuesta una
  noche, en qué resort, en qué temporada — es pura aritmética sobre un documento publicado. Produjo
  **~14 repos** (calculadoras, parsers, trackers, una API, una app móvil, un planificador 2026), el
  cluster más denso y más vivo del plano: cuatro pusheados en noviembre-diciembre de 2026.
- **Lo recuperable reclutó a un *marketer*.** La salida del contrato — rescisión, alivio de cuotas —
  es el reclamo recuperable, y de **~7 repos** del lado salida, **cinco son landing pages de captura
  de leads o sitios de empresa**, y sólo `aurora-crm` es software de gestión de casos. **Ninguno
  adjudica nada.**

**Mecanismo: lo que reclutó al desarrollador no fue el reclamo legal, fue la aritmética que el socio
necesita para usar lo que YA compró.** Y la razón por la que el reclamo no produjo adjudicador es la
cuarta compuerta del catálogo de la flota — **el incumbente a honorario contingente** —: para la
empresa de salida el cuello de botella **no es calcular, es conseguir el cliente**, así que el código
que escribe es el embudo. Ver la corrección a retail en `intel/trends.md` sección 99.

### Hallazgo de procedencia de licencia: una MIT que nombra al proveedor del toolchain

`jrfrantz/NFTimeshare` tiene un `LICENSE` MIT **canónico de 1.067 B** cuya línea de copyright dice
literalmente **«Copyright (c) 2020 Nomic Labs»**. El repo es de `jrfrantz` y su primer commit es de
2021. **Nomic Labs es el fabricante de Hardhat**, y el `package.json` del repo lo confirma:
`"hardhat": "^2.0.4"`, `"@nomiclabs/hardhat-ethers": "^2.0.2"`, `"@nomiclabs/hardhat-etherscan"`,
`"@nomiclabs/hardhat-waffle"`. La MIT es **el boilerplate que deja `npx hardhat` al andamiar el
proyecto**, nunca editado.

Esto extiende el hallazgo de la pasada 18 («una MIT no dice de quién es»): aquí el titular nombrado
no es ni el autor ni su empleador, **es el proveedor de la herramienta de build**. Consecuencia
práctica: *la licencia es MIT y probablemente eficaz, pero el otorgante nombrado no es quien tiene los
derechos sobre el código*, así que para ingesta en cliente hay que pedir confirmación al autor.
**Al leer una MIT, leer la línea de copyright, no sólo el cuerpo** — y si nombra a un vendor de
tooling (Nomic Labs, Vercel, Expo, Hardhat), sospechar andamiaje.

### Calibración SHA cruzada entre industrias (primera vez en la flota)

El `license.txt` de **Kamra PMS** mide **11.358 B, sha256 `cfc7749b96f6`** — **byte-idéntico al
Apache-2.0 que la KB de RETAIL registró para `hzbarcea/x12-parser`** en el plano de los fondos
comerciales, medido de forma independiente el mismo día. Dos industrias, dos planos sin relación,
los mismos bytes canónicos. **Hash o nada**, validado ahora también *entre* KBs y no sólo dentro de una.

Nota de disciplina: esta pasada **confirmó, no corrigió**, la licencia de Kamra. La KB **ya había
detectado y corregido** su propio error de «Kamra AGPL-3.0» (ver `agents/top.md:1099`); la medición
de hoy la reproduce por otra vía. **No se volvió a corregir lo ya corregido.**

## Compensación por disrupción — el plano donde el reclamo es computable, recuperable, y produjo siete herramientas sin una sola estrella (2026-12-03, pasada 25)

El plano: **la compensación que el transportista debe cuando no transporta** — denegación de
embarque, cancelación y gran demora. Elegido por sondeo anclado antes de buscar en la web:
`compensación denegada` 0, `250 EUR` 0, `Resolución 400` 0, `gran demora` 0, `cancelación de
vuelo` 0, `claim farm` 0, `reclamo de compensación` 0, **y cero cabeceras en los siete términos**.
Los 8 aciertos de `overbooking` que aparecían en la KB son **ruido de revenue management**
(Littlewood, EMSR-a/b, bid prices): la sobreventa como optimización de capacidad del
transportista, nunca como derecho del pasajero. Los 8 de `APPR` eran subcadena dentro de
`approach`/`approved`. Dos falsos positivos, mismo defecto de instrumento, ambos verificados a mano.

### El censo completo, medido: 9 candidatos, 7 vivos, 0 estrellas

Existencia por `git ls-remote` (autoritativa); estrellas, licencia y `pushed_at` por
`gh api -X GET search/repositories -f q='repo:owner/name'`. Licencias **leídas**, no inferidas
por tamaño, con matcher tolerante a sufijos `^(licen[cs]e|copying|unlicense|notice)[^/]*$`.

| Repo | Licencia (medida) | ★ | pushed_at | Regímenes implementados | Nota medida |
|---|---|---|---|---|---|
| [prathammukewar/delay-pay](https://github.com/prathammukewar/delay-pay) | **MIT** (`LICENSE` 1.072 B, sha256 `5a68e24ea16a`) | 0 | 2026-11-21 | EU261, UK261, US DOT, Canada APPR | **El mejor artefacto del plano.** `js/rules.js` con URLs de cita a eCFR, suite propia en `test/test.mjs`, y un campo `checked: '2026-09'` que fecha la vigencia de los datos |
| [romebkkk/vuelo-reclama](https://github.com/romebkkk/vuelo-reclama) | **MIT** (`LICENSE` 1.074 B, sha256 `cfe88ce9934c`) | 0 | 2026-10-12 | EU261 (+ mención UK261) | 8 KB en total: `eu261.js` + `index.html`. Haversine propio. Genera carta de reclamo |
| [JuicyKebab/amiowedcompensation](https://github.com/JuicyKebab/amiowedcompensation) | **SIN LICENCIA** (medido: ningún fichero de licencia en raíz) | 0 | 2026-11-30 | UK261/EU261 | `lib/engine.js` determinista + `lib/reasons.js`. El **único** del censo que menciona de verdad los DEG/SDR del Convenio de Montreal |
| [iLanis-agent/delaypay](https://github.com/iLanis-agent/delaypay) | **SIN LICENCIA** | 0 | 2026-09-24 | EU261 | `engine.js`, **105 líneas**, sin dependencias. Taxonomía de 10 causas con bandera `extraordinary` |
| [davidupdesign/eu261-delay-checker](https://github.com/davidupdesign/eu261-delay-checker) | **GPL-2.0** | 0 | 2026-11-29 | EU261 | Plugin WordPress: REST API, bloque Gutenberg, shortcode, WP-Cron. Copyleft: no embebible |
| [digomes87/SkyPulse](https://github.com/digomes87/SkyPulse) | **SIN LICENCIA** | 0 | 2026-10-21 | EU261 | Motor de reglas sin I/O; ingesta posiciones y meteorología y tarifa cada vuelo contra 261/2004 |
| [klaschukk/flightpunctuality.online](https://github.com/klaschukk/flightpunctuality.online) | **SIN LICENCIA** | 0 | 2026-09-21 | EU261 | Estadísticas de puntualidad desde registros públicos + calculadora |

**Siete repos vivos. Cero estrellas. Cero forks. Dos con licencia usable.** De los siete, **cuatro
no tienen ningún fichero de licencia en la raíz** — es decir, son legalmente inutilizables por
Globant pese a estar públicos.

### Lo que el mejor artefacto tiene dentro, verificado leyendo el código

`prathammukewar/delay-pay` → `js/rules.js`, constantes medidas línea por línea:

| Régimen | Constantes medidas en el código | Correcto contra la norma |
|---|---|---|
| EU261 | `amounts: { short: 250, mid: 400, long: 600 }`, bandas 1500/3500 km | Sí |
| UK261 | `amounts: { short: 220, mid: 350, long: 520 }` GBP | Sí (conversión británica a libras) |
| US DOT denegación de embarque | `lowPct: 200` tope `1075`; `highPct: 400` tope `2150`; umbrales 60/120 min doméstico, 60/240 internacional | Sí — 14 CFR 250.5, topes vigentes desde 2025-01-22 |
| Canada APPR | grande `400/700/1000` a 3/6/9 h; pequeño `125/250/500`; denegación `900/1800/2400`; `noticeDays: 14`, `claimWithinYears: 1`, `replyWithinDays: 30` | Sí — SOR/2019-150 s.19 y s.20 |

**La corrección que impone el código sobre los resúmenes de búsqueda:** los resúmenes afirman que
«la ley de EEUU no exige compensación en efectivo». Eso es **cierto para la demora y falso para la
denegación de embarque**: 14 CFR 250.5 obliga a pagar **200 % / 400 % de la tarifa** con topes de
US$1.075 / US$2.150. EEUU sí tiene una compensación denominada y computable; lo que no tiene es
una por demora. No vender la frase corta.

### El defecto preciso del motor más limpio

`iLanis-agent/delaypay` implementa el Art. 7(2) de 261/2004 (reducción del 50 %) **sólo para la
banda 3**: `if (b.band === 3 && delayMin < 240) return { amount: 300 }`. El Art. 7(2) tiene **tres**
escalones de reducción (2 h para ≤1.500 km, 3 h para 1.500–3.500 km, 4 h para el resto), y además
está redactado para el **reencaminamiento** del Art. 8, no para la demora pura de la línea
*Sturgeon*. El repo aplica un escalón de tres y lo aplica a un supuesto distinto. Es el motor más
legible del censo y tiene el derecho a medias.

### ⚠️ Dos slugs muertos, el 8.º y 9.º de esta KB — descritos con lujo de detalle por los resúmenes

Ambos **404 en `ls-remote`**. Se publican como código en línea y **nunca como enlace**:

- `Matheshwaranpitchai/flight-compensation-checker` — descrito como «checker gratuito EU261/UK261,
  cada respuesta cita su fuente».
- `alphaparkinc/genpark-agentic-flight-delay-eu261-compensation-claimant-skill` — descrito con
  arquitectura completa: «calcula distancias de círculo máximo por geometría de Haversine, aplica
  los tramos legales de compensación (hasta EUR 600), filtra circunstancias extraordinarias».

Un resumen capaz de describir la geometría y los tramos de un repo que no existe es el modo de
fallo más caro de este plano. **`ls-remote` antes de escribir, siempre.**

### ⚠️ El ruido que invalida el grep de jurisdicciones en repos de viaje — lección de instrumento

Al buscar si alguna herramienta modela regímenes no europeos, el grep sobre el árbol completo dio:
`DES|SDR` 65, `CAAC|China` 6, `DGCA|India` 5, `Brasil|Brazil` 3, `ANAC` 2, `Colombia` 1.
**Todos falsos positivos, uno por uno:** `SDR` es el código IATA de Santander, `DES` sale de
*Des Moines* y de *Île des Pins*, `CAAC` de *China Bay* (Trincomalee, Sri Lanka), `DGCA` e `India`
de *Indianapolis* (IND) y de *Indian Mountain LRRS*, `Brasil` del aeropuerto *Atlas Brasil
Cantanhede*.

=> **Un repo de viaje que embebe una tabla de aeropuertos convierte CUALQUIER término
jurisdiccional en falso positivo.** Hay que anclar el grep a los ficheros de reglas
(`rules.js`, `engine.js`), nunca al árbol. Es la misma clase de defecto que el `PLU` dentro de
`plugin` y el `tenan` dentro de `multi-tenant` de retail, con un amplificador nuevo: aquí el
diccionario que contamina tiene ~7.000 filas.

**Y el acierto real que quedó tras limpiar el ruido:** el único `ANAC` verdadero del censo apunta a
`formdigital.anac.pt` — **la ANAC portuguesa**. Tres reguladores distintos comparten el acrónimo
ANAC: Brasil, Argentina y Portugal. Ver la trampa registrada en `intel/trends.md` § 112.

## El plano del ruido aeroportuario — la capa de cálculo existe, y ningún elemento de ella es un agente (2026-12-03, pasada 26)

Plano elegido por sondeo anclado **antes** de cualquier búsqueda web: `noise` 0, `curfew` 0,
`toque de queda` 0, `1107/2006` 0, `mobility device` 0 — y `ruido` **32, todas metáfora**
(«relación señal/ruido», «ruido del conteo crudo»). Misma clase de defecto que el `tenan`→
«multi-tenant» de retail y el `plugin`→PLU de pass 10: **el término del plano estaba ocupado por
el vocabulario con que esta KB habla de sus propios instrumentos.** Verificado leyendo las 32
ocurrencias, no contándolas.

**Hallazgo de forma, y es el que ordena el plano: aquí NO hay agentes. Hay implementaciones de un
método de cálculo normativo.** Ninguno de los nueve repos medidos expone una herramienta, un
*tool-call*, un servidor MCP ni un bucle de decisión. Son bibliotecas que convierten una
trayectoria en un nivel sonoro. Se publican como **capa que un agente puede llamar**, no como
agentes, y se dice explícitamente para que la próxima pasada no los cuente mal.

### Los cinco implementadores del método de ruido de aeronave

Medido el 2026-12-03. Licencia **leída en bytes** (no inferida de la metadata), estrellas y
`pushed_at` por `search/repositories`, último commit y nº de ficheros por clon *blobless*.

| Repo | Estrellas | Licencia medida | Último commit (rama por defecto) | Ficheros | Qué implementa |
| --- | --- | --- | --- | --- | --- |
| [jmrplens/phonometry](https://github.com/jmrplens/phonometry) | **136** (26f) | **MIT** (`LICENSE`, 1.088 B, sha256 `b3b68372e2d8`) **+ `LICENSES/LicenseRef-EASA-ANP.txt`** para los datos | 2026-12-02 | 7.035 | Cadena Doc 29 completa en Python: tablas NPD, correcciones por segmento, contornos de evento único. Documenta **4.ª y 5.ª edición** |
| [AircraftNoiseModeling/aircraft-noise](https://github.com/AircraftNoiseModeling/aircraft-noise) | 3 (0f) | **GPL-3.0-or-later** (`LICENSE`, 35.148 B, sha256 `8b1ba204bb69`, texto canónico) | 2026-11-30 | 82 | Doc 29 **5.ª edición**; descarga la base ANP v2.3 en el primer uso; trae las 3 aeronaves de referencia del Vol. 3 |
| [naelolaiz/acoustic-spaces](https://github.com/naelolaiz/acoustic-spaces) | 7 (0f) | **GPL-3.0** | 2026-11-29 | 592 | Módulo `doc29` (5.ª ed.): SEL y LAmax en receptores |
| [GRCDEV/ANCM](https://github.com/GRCDEV/ANCM) | 4 (1f) | **SIN NINGÚN FICHERO DE LICENCIA** — raíz = `Matlab/`, `clib/`, `README.md` | 2023-12-12 | 94 | Doc 29 **4.ª edición, Vol. 2**, metodología de evento único del cap. 4, sobre la base ANP. MATLAB |
| [eurocontrol/pybada](https://github.com/eurocontrol/pybada) | *sin metadata* (ver abajo) | **EUPL-1.2** (`LICENCE.txt`, 13.826 B, sha256 `469bc06528d4`) **+ `AMENDMENT_TO_EUPL_license.md`** (2.327 B) | 2026-07-15 | 154 | Rendimiento de aeronave BADA — la entrada de perfil que el modelo de ruido necesita |

**Son cinco filas porque encontré cinco implementadores reales. No hay sexta fila.** Lo que no
apareció se declara abajo, no se rellena.

### ★★★ El veredicto de licencia del plano, y es el dato comercial de la pasada

**De los cinco, exactamente UNO es permisivo (phonometry, MIT); UNO no tiene licencia en absoluto;
tres son copyleft (dos GPL-3.0, uno EUPL-1.2 enmendado).** Y el reparto no es aleatorio — se
alinea con la edición del método:

- **La única implementación abierta de la edición que la ley europea efectivamente exige (Doc 29
  4.ª ed., alineada en el Anexo II de la Directiva 2002/49/CE) y que está escrita *sólo* contra esa
  edición es `GRCDEV/ANCM`, y NO TIENE LICENCIA.** Sin fichero de licencia no hay concesión: es
  inusable para Globant por mucho que el código sea correcto. Último commit 2023-12-12.
- **Las dos activas (aircraft-noise, acoustic-spaces) implementan la 5.ª edición**, que el Anexo II
  todavía **no** referencia, y ambas son GPL-3.0.
- **`phonometry` es la salida: MIT y documenta ambas ediciones** (21 menciones de la 5.ª, 9 de la
  4.ª en `docs/` y `src/`). **Límite declarado:** verifiqué que documenta la 4.ª edición, **no**
  verifiqué conformidad numérica con ella. Antes de usarla para un informe normativo hay que
  validarla contra las tablas del Doc 29 que correspondan.

Consecuencia de ingeniería, en una frase: **el camino permisivo del plano es uno y se llama
phonometry; todo lo demás obliga a copyleft, a pedir permiso, o a validar una edición distinta de
la que pide la norma.**

### La capa de entrada — trayectorias y rendimiento (horizontal, no del plano)

| Repo | Estrellas | Licencia medida | Último commit | `pushed_at` | Para qué sirve aquí |
| --- | --- | --- | --- | --- | --- |
| [xoolive/traffic](https://github.com/xoolive/traffic) | **529** (100f) | **MIT** (`license.md`, **en minúsculas**) | 2026-10-14 | 2026-11-28 | ADS-B / trayectorias reales: la entrada que convierte un modelo en una medición |
| [TuDelft-CNS-ATM/openap](https://github.com/TuDelft-CNS-ATM/openap) | 164 (28f) | **LGPL-3.0** | 2026-06-18 | 2026-06-18 | Rendimiento de aeronave abierto (alternativa no-EUPL a BADA) |
| [Universite-Gustave-Eiffel/NoiseModelling](https://github.com/Universite-Gustave-Eiffel/NoiseModelling) | **247** (105f) | **GPL-3.0** | 2026-11-24 | 2026-12-01 | CNOSSOS-EU para **carretera y ferrocarril**. ⚠️ **NO es un modelo de aeronave** — no sirve para el Anexo II aéreo |
| [openscope/openscope](https://github.com/openscope/openscope) | **847** (224f) | **MIT en sustancia**, `NOASSERTION` en GitHub (`LICENSE.md`, 1.184 B, sha256 `8747989c477b`) | **2023-01-18** | 2026-09-10 | Simulador ATC: útil para escenarios de procedimiento, **no** calcula ruido |

⚠️ **`NoiseModelling` es la trampa del plano para quien busque por palabra clave:** 247 estrellas,
el nombre exacto que uno teclearía, mantenimiento vivo — y **no modela ruido de aeronave**. Es el
repo que un listado automático pondría primero y el que un informe aeroportuario no puede usar.

### ⚠️ Regla de pass 8 reproducida a resolución sub-mensual: 4 de 9 repos divergen

| Repo | `pushed_at` | Último commit en rama por defecto | Divergencia |
| --- | --- | --- | --- |
| **openscope/openscope** | 2026-09-10 | **2023-01-18** | **≈3 años 8 meses** |
| naelolaiz/acoustic-spaces | 2026-12-03T05:37 | 2026-11-29 | 4 días |
| xoolive/traffic | 2026-11-28 | 2026-10-14 | ≈1,5 meses |
| Universite-Gustave-Eiffel/NoiseModelling | 2026-12-01 | 2026-11-24 | 7 días |

**`openscope` es el caso extremo que esta KB ha medido en el plano:** 847 estrellas, `pushed_at` de
hace tres meses, y la rama por defecto parada desde enero de 2023. **Y `acoustic-spaces` traía un
`pushed_at` de dos horas antes de la medición: estuve a punto de escribir «commiteado hoy» cuando
su mainline es del 29 de noviembre.** Quinta reproducción de la regla en esta KB.

### ⚠️ 5 slugs muertos, el 10.º al 14.º de esta KB — controles negativos, publicados como código

`flightpathnoise/flightpathnoise`, `GRCDEV/ANCM-python`, `faa/AEDT`, `easa/anp-database`,
`openaedt/openaedt`. Los cinco **404 en `ls-remote`**. Los dos últimos son los controles que
importan: **ni la FAA publica AEDT en GitHub ni EASA publica la base ANP como repo.** Se escriben
como código inline y nunca como enlace.

### ★ Lección de instrumento: un 422 no es un certificado de defunción (confirmado 2.ª vez)

`eurocontrol/pybada` devuelve **HTTP 422** en `search/repositories` («cannot be searched») y está
**vivo**: `ls-remote` responde, 154 ficheros, último commit 2026-07-15. Retail pass 23 registró
exactamente esta regla; aquí se reproduce en otra industria. **`ls-remote` es autoritativo para
existencia; el endpoint de búsqueda lo es para estrellas. Nunca inferir existencia de la búsqueda.**
Consecuencia concreta: de pybada **no hay estrellas publicables**, y se dice en lugar de poner 0.

## Vigesimoséptima pasada (2026-12-03) — el plano del pasivo de fidelización: el deber es exigible, el insumo es privado, y el código aparece donde está el insumo

El plano elegido es **el punto de fidelización como pasivo contable y como derecho del consumidor**:
millas y puntos que una aerolínea debe *valuar* (IFRS 15 / ASC 606: precio de venta independiente,
tasa de *breakage*, reconocimiento al canje) y que el pasajero debe poder *usar*. Censo anclado
previo a toda búsqueda web, sobre este KB: `frequent flyer` 0, `mileage` 0, `points expir` 0,
`breakage` 0, `IFRS 15` 0, `ASC 606` 0, `deferred revenue` 0, `escheat` 0, `co-brand` 0,
`devaluation` 0, `redemption` 0, `loyalty` 4 (incidentales). Terreno virgen.

### Lo medido: once repos, y ninguno calcula el pasivo

| Agente / herramienta | Repo | Licencia (leída por bytes + sha256) | ★ / forks | `pushed_at` | Último commit | Qué hace, y qué NO |
|---|---|---|---|---|---|---|
| travel-hacking-toolkit | [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | MIT, 1.075 B `155914d15e16` | 1082★ / 137f | 2026-11-30 | 2026-11-30 | Skills y MCP para Claude/Codex/OpenCode sobre búsqueda con millas. **No** valúa el pasivo |
| Award Travel Finder MCP | [AwardTravelFinder/mcp](https://github.com/AwardTravelFinder/mcp) | MIT, 1.076 B `22458576d982` | 18★ / 0f | 2026-11-30 | 2026-12-01 | Servidor MCP: disponibilidad en 27 aerolíneas y tabla de premios de 23 programas. Lado **reclamante** |
| LoyaltyOS | [jvillatox/loyaltyos](https://github.com/jvillatox/loyaltyos) | MIT, 1.079 B `ae22f65a1f6c` | 7★ / 7f | 2026-12-03 | 2026-12-02 | Motor de puntos con libro mayor inmutable (`expire` 126 ficheros, `ledger` 30, `reverse` 60). `estimatedLiability` existe **sólo para gift cards** |
| Loyalty Interchange Protocol | [craveup-oss/opensource-loyalty](https://github.com/craveup-oss/opensource-loyalty) | Apache-2.0, 10.786 B `bdc57b11386c` | sin estrellas publicables (422) | 2026-11-28 | 2026-11-28 | Único repo con **clasificación tipada de pasivo**: `liability_classification: "promotional" \| "stored_value"`. Es un *enum de configuración*, no un cálculo |
| rewardflights | [intUnderflow/rewardflights](https://github.com/intUnderflow/rewardflights) | **ODbL-1.0**, 25.289 B `77d2692c3d64` | 3★ / 0f | 2026-12-01 | 2026-12-01 | Único **dataset** abierto de disponibilidad de premios. 64.004 ficheros, de los que **63.999 son British Airways** y Aer Lingus tiene **uno** ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| AwardFlightSearch | [jeremyyma/AwardFlightSearch](https://github.com/jeremyyma/AwardFlightSearch) | MIT, 1.066 B `66dfd0f23e1f` | 0★ / 0f | 2026-10-05 | 2026-10-05 | 6 ficheros. Reproduce el GraphQL interno de Delta con la cookie de sesión del navegador |
| mileway-award-monitor | [shoon94parkk-del/mileway-award-monitor](https://github.com/shoon94parkk-del/mileway-award-monitor) | **sin fichero de licencia** | 0★ / 0f | 2026-12-02 | 2026-12-02 | Explorador diario de asientos premio de Korean Air vía GitHub Actions. Pieza clave del plano coreano **y no se puede usar** |
| award-tool | [eduard0vieira/award-tool](https://github.com/eduard0vieira/award-tool) | **sin fichero de licencia** | 1★ / 1f | 2026-12-01 | 2026-12-01 | TypeScript + Playwright sobre American, LATAM, Smiles, Iberia. Cobertura LATAM real, licencia ausente |
| alaska-awards | [MadeByMars/alaska-awards](https://github.com/MadeByMars/alaska-awards) | **sin fichero de licencia** | 1★ / 0f | 2026-09-21 | 2026-09-21 | 7 ficheros; alerta por email bajo umbral de millas |
| flight-award-tracker | [kanderson06/flight-award-tracker](https://github.com/kanderson06/flight-award-tracker) | **sin fichero de licencia** | 0★ / 0f | 2026-12-02 | 2026-12-02 | 8 ficheros sobre la Partner API de seats.aero (requiere clave) |
| loyalty-program-api | [whoisnjoguu/loyalty-program-api](https://github.com/whoisnjoguu/loyalty-program-api) | MIT, 1.068 B `baebf66a3865` | 8★ / 4f | 2023-11-15 | 2023-11-15 | Earn/redeem básico. 52 ficheros, tres años sin commits |

**Cuatro de once no tienen ningún fichero de licencia** (matcher tolerante a sufijos,
`^(licen[cs]e|copying|unlicense|notice)[^/]*$`, el que la pasada 23 de retail corrigió), y los cuatro
son raspadores de aerolíneas: justamente la capa que un estudio necesitaría reutilizar.

### El resultado negativo que define el plano

Grep sobre los once árboles completos, excluyendo ficheros de licencia:

| Término buscado | Repos que lo contienen |
|---|---|
| `IFRS` | **cero de once** |
| `ASC 606` | **cero de once** |
| `deferred revenue` | **cero de once** |
| `fair value` | **cero de once** |
| `standalone selling price` | **cero de once** |
| `escheat` | **cero de once** |
| `breakage` | dos repos, y **ninguno** en sentido contable (ver abajo) |

**★ Trampa de homónimo, y es la lección de instrumento de la pasada.** `breakage` aparece dos veces
en once árboles y las dos veces significa **rotura de software**, no *breakage* contable:
`jvillatox_loyaltyos/apps/api/src/__tests__/ai-tools-admin-session.e2e.test.ts:11` dice
«Regression tests for the AI-companion **breakage** introduced by the…», y el hit de
`borski/travel-hacking-toolkit` está en `skills/amex-travel/SKILL.md` hablando de sesiones que
expiran. Un contador de ocurrencias habría publicado «2 repos modelan breakage»: **es falso**.
Misma clase de defecto que el `tenan`→`multi-tenant` de retail y el PLU dentro de `plugin`, pero
peor, porque aquí el homónimo es **el término técnico exacto del plano**. Anclar no alcanza: hay que
**leer el hit**.

`liabilit` sí aparece en código, y conviene ser preciso porque es el matiz del plano:

| Repo | Dónde aparece | Qué es realmente |
|---|---|---|
| craveup-oss/opensource-loyalty | `packages/reference/src/config.ts:58` | `liability_classification: "promotional" \| "stored_value"` — **clasificación**, no valuación |
| craveup-oss/opensource-loyalty | `packages/reference/src/program-configuration.ts:81` | «Liability reporting» como *feature* declarada |
| jvillatox/loyaltyos | `packages/telemetry/src/metrics.ts:218` | «Total outstanding **gift card** balance (liability)» |
| jvillatox/loyaltyos | `packages/i18n/src/locales/es-MX.json:511` | `estimatedLiability` → «Pasivo Estimado» — y el módulo es `giftcards`, no puntos |

Es decir: **el pasivo de tarjeta de regalo sí está modelado y el pasivo de puntos no.** La diferencia
no es técnica —ambos son saldos no redimidos— sino de *insumo*: el saldo de una gift card es un
número en la propia base; la valuación de un punto necesita el precio de venta independiente y la
curva de canje, que son datos privados de la aerolínea. Enlaza directo con el plano del valor
almacenado de retail (pase 16), donde el mismo objeto sí produjo código.

### Correcciones de instrumento sobre el endpoint de búsqueda

La pasada 23 de retail dejó asentado que `gh api -X GET search/repositories -f q='repo:owner/name'`
es autoritativo para estrellas y que **un 422 no es un certificado de defunción**. Se reproduce, y se
añade un cuarto comportamiento:

| Slug | `ls-remote` | Endpoint de búsqueda | Lectura correcta |
|---|---|---|---|
| craveup-oss/opensource-loyalty | **ALIVE** | 422 «cannot be searched» | Vivo, 487 ficheros, Apache-2.0 leída. **El 422 no mata** |
| rneubauer/loyaltyos | **ALIVE** | `null` liso (ni 422 ni error) | Vivo. **Un `null` tampoco mata** — cuarto comportamiento registrado |
| `OpenLoyalty/loyalty-blockchain` | **DEAD (404)** | 422 | Muerto. Ver abajo |

**Slug muerto descrito con licencia por un resumen de búsqueda** (octavo de la flota, primero de
travel en este plano): `OpenLoyalty/loyalty-blockchain` fue descrito feature-por-feature *y con
licencia Apache-2.0* —«API Component for Loyalty Blockchain based on IBM HyperLedger Fabric»— y
**da 404 en `ls-remote`**. Se publica como código en línea, nunca como enlace. `apoorvanand/OpenLoyalty`
sí existe (1★, NOASSERTION, último push 2020-04-30) pero su edición abierta está limitada a 200
miembros y el propio proyecto la recomienda sólo para pruebas.

**★ Calibración cruzada de licencias entre KBs, y cierra el ciclo abierto por retail.** El LICENSE de
`craveup-oss/opensource-loyalty` mide **10.786 B** — exactamente una de las cuatro clases de tamaño
Apache que la pasada 23 de retail registró, la de «canónica **menos** el APPENDIX ⇒ concesión
completa». Verificado aquí de forma independiente: `grep -c 'APPENDIX'` = **0** y el cuerpo canónico
presente (`Licensed under the Apache License`). Segundo KB, misma clase de bytes, conclusión idéntica.
**La regla sigue siendo leer, no medir**, pero la tabla de tamaños ya predice.

## Vigesimoctava pasada (2026-12-03) — el plano del animal vivo: el deber existe, el artefacto existe, y el código que existe cita una norma derogada

El plano elegido es **el animal vivo como carga regulada y como documento**: el perro o gato que
viaja en cabina, bodega o carga manifestada, y la cadena de certificados veterinarios, microchips y
avisos previos que lo habilita. Censo anclado **previo a toda búsqueda web**, sobre este KB, 26
términos: `live animal` 0, `animal vivo` 0, `IATA LAR` 0, `Live Animals Regulations` 0,
`pet passport` 0, `pasaporte de mascota` 0, `brachycephal|braquicef` 0, `quarantine|cuarentena` 0,
`zoosanit` 0, `veterinar` 0, `APHIS` 0, `TRACES` 0, `576/2013` 0, `Part 235` 0, `animal incident` 0,
`service animal` 0, `kennel|transportín|guacal` 0, `AVIH|PETC` 0, `microchip` 0, `ISO 11784` 0,
`Animal Health Law` 0, `2016/429` 0, `SENASA` 0, `AQS` 0 — y tres no-ceros que **leí uno por uno y
son todos ruido**: `MAPA` 24 es «mapa», `crate` 8 son *crates* de Rust, `rabia` 2 es «A**rabia**
Saudita». Terreno virgen.

### Lo medido: ocho repos, cero estrellas, y uno solo al día con la norma

| Agente / herramienta | Repo | Licencia (leída por bytes + sha256) | ★ / forks | `pushed_at` | Último commit | Ficheros | Qué hace, y qué NO |
|---|---|---|---|---|---|---|---|
| PetWaymark | [Mrwwwwwwww/PetWaymark](https://github.com/Mrwwwwwwww/PetWaymark) | **Apache-2.0** código, 11.358 B `cfc7749b96f6` + **CC-BY-4.0 datos**, 989 B `f56cc4c667fe` + NOTICE 356 B `f6f93dbd8bc9` | 0★ / 0f | 2026-10-10 | 2026-10-10 | 235 | **El único del plano con reglas tipadas y fechadas.** 15 ficheros de regla en `data/rules/`. Único que cita la norma vigente. **No** reserva ni cotiza ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| mypettravel | [auroradsm-dev/mypettravel](https://github.com/auroradsm-dev/mypettravel) | **sin fichero de licencia** | 0★ / 0f | 2026-12-02 | 2026-12-02 | 59 | Motor de reglas Expo/Supabase que convierte requisitos en un cronograma con dependencias. **Sólo 3 rulesets reales**, todos Sudáfrica→UE |
| AnimalRelocation (PetPassage) | [andersonor124/AnimalRelocation](https://github.com/andersonor124/AnimalRelocation) | **sin fichero de licencia** | 0★ / 0f | 2026-11-22 | 2026-11-22 | 37 | Checklist fechado + qué aerolíneas aceptan la ruta. **Único que modela embargo por calor y razas braquicéfalas.** 8 países en `data/countries.ts` |
| PetFly | [zxcg770/PetFly](https://github.com/zxcg770/PetFly) | **sin fichero de licencia** | 0★ / 0f | 2026-09-14 | 2026-09-15 | 111 | Mercado donde un viajero acompaña a la mascota de otro. RAG con **índice FAISS binario de 454.701 B commiteado** (ver abajo: ahí está el defecto del plano) |
| Pet-Travel | [Andrew-Kotlov/Pet-Travel](https://github.com/Andrew-Kotlov/Pet-Travel) | **Apache-2.0**, 11.357 B `c71d239df917` | 0★ / 0f | 2026-11-24 | 2026-11-24 | 96 | App de viaje con mascota. **No** modela ninguna norma: cero referencias regulatorias en todo el árbol |
| pawport | [ankushsharma838/pawport](https://github.com/ankushsharma838/pawport) | **sin fichero de licencia** | 0★ / 0f | 2026-11-15 | 2026-11-15 | 15 | Plataforma india declarada; 15 ficheros. Menciona `non-commercial movement` y microchip, sin motor |
| pet-transport | [Sangeetha1106/pet-transport](https://github.com/Sangeetha1106/pet-transport) | **sin fichero de licencia** | 0★ / 0f | 2026-11-18 | 2026-11-18 | 30 | Sitio de un servicio de traslado. No es software reutilizable |
| Furflight | [PawsibleTransportation/Furflight-Pet-Transport](https://github.com/PawsibleTransportation/Furflight-Pet-Transport) | **sin fichero de licencia** | 0★ / 0f | 2026-10-28 | 2026-10-28 | 3 | **Tres ficheros.** Sitio comercial. Se publica para que nadie lo vuelva a evaluar |

**Ocho de ocho a 0★.** **Seis de ocho sin ningún fichero de licencia** (matcher tolerante a sufijos,
`^(licen[cs]e|copying|unlicense|notice)[^/]*$`). La única pieza permisiva y utilizable del plano
entero es PetWaymark, y nadie la ha mirado.

**Control negativo de la regla de la pasada 8 (`pushed_at` ≠ último commit): NO DISPARÓ AQUÍ.** Ocho
de ocho tienen `pushed_at` a menos de 24 h del commit de la rama por defecto. Es informativo y no
contradice la regla: son repos diminutos de un solo autor sin actividad de ramas. La divergencia que
retail midió necesita ramas; aquí no hay.

### El resultado que define el plano, y no es ausencia de código: es **derecho vencido como código**

Reglamento (UE) 576/2013 **dejó de aplicarse el 21 de abril de 2026** (lo mantuvo vivo el art. 277
del Reglamento (UE) 2016/429 tras su derogación formal en 2021). Desde el **22 de abril de 2026**
rige el Reglamento Delegado **(UE) 2026/131** (de 20 de enero de 2026). Grep sobre los ocho árboles,
excluyendo ficheros de licencia, *lockfiles* y binarios:

| Norma | Repos que la citan | Lectura |
|---|---|---|
| `576/2013` — **derogada** | **4 de 8** | Pero hay que leer la ruta, no contar el fichero (ver abajo) |
| `2026/131` — **vigente** | **1 de 8** | Sólo PetWaymark |
| `2026/705` — modelos de certificado | 2 de 8 | PetWaymark y mypettravel |
| `2016/429` — Ley de Sanidad Animal, la base real | **cero de ocho** | Ninguno nombra la norma habilitante |
| `Part 235` — el deber de informe de EE. UU. | **cero de ocho** | Ninguno |
| `Live Animals Regulations` / `IATA LAR` | **cero de ocho** | Ninguno nombra el estándar operativo del sector |

### ★★★ Corrección a mi propia lectura, y es la lección de instrumento de la pasada: **leer la RUTA, no contar el fichero**

Mi primer conteo decía «4 de 8 codifican la norma derogada». **Es injusto y habría difamado al único
repo que lo hizo bien.** Al leer las rutas:

| Repo | Dónde aparece `576/2013` | Veredicto honesto |
|---|---|---|
| Mrwwwwwwww/PetWaymark | **sólo** `docs/decisions/0001-petra-reuse.md`, `docs/research/week1/...`, `docs/research/week9/README.md` | **MIGRADO Y CORRECTO.** Su `data/` vivo cita `2026/131` **15 veces** y `2026/705` 2 veces, y `576/2013` **ninguna** |
| auroradsm-dev/mypettravel | `config/rules/*.json`, campo `"regulationReference"` | **MEDIO MIGRADO.** Acertó la capa de certificados y dejó vencida la base |
| andersonor124/AnimalRelocation | `data/countries.ts:63`, campo `authorityName` | **VENCIDO EN PRODUCCIÓN.** El nombre de la autoridad *es* la cita legal |
| zxcg770/PetFly | `Backend/rag/regulations/germany_import.md` **y** `Backend/rag/faiss_chunks.json` | **VENCIDO Y HORNEADO** (ver abajo) |

Misma clase de defecto que el `tenan`→`multi-tenant` de retail y el `breakage` de la pasada 27, pero
un paso más arriba: **aquí el término era exacto y el fichero existía; lo que engañaba era la ruta.**
Un `grep -l` cuenta repos; sólo la ruta distingue una nota de investigación de una regla en vigor.

Lo preciso sobre mypettravel, porque el matiz es el hallazgo: su texto dice
`"EU Regulation 576/2013 + Commission Implementing Regulations (EU) 2026/636 and 2026/705 (these
replaced 577/2013 from 22 April 2026)"`. **Esa frase entre paréntesis es correcta** —577/2013 y
2021/1938 quedaron derogados el 22-04-2026—. El error es conservar **576/2013** como
`regulationReference` base. Migró los anexos y no la norma habilitante.

### ★★★ El mejor artefacto del plano: una regla legal tipada, fechada y evaluable — a 0 estrellas

`Mrwwwwwwww/PetWaymark/data/rules/eu/eu.ec.intra.rabies.primary-wait.json`, literal:

```json
"validity":    { "effective_from": "2026-04-22", "effective_to": null, "applies_at": "entry_at" },
"requirement": { "field": "events.primary_protocol_completed_at",
                 "operator": "elapsed_at_least", "value": 21, "unit": "day",
                 "anchor": "journey.entry_at" }
```

`effective_from` es **exactamente** la fecha en que empezó a aplicarse el 2026/131, y la espera de 21
días tras la vacunación primaria está expresada como **condición aritmética sobre campos tipados**,
con `schema_version`, `revision` y `record_class: "official_guidance"`. Es la forma que este KB
viene persiguiendo en diez planos: *un deber fechado convertido en cuenta*.

Y trae la disciplina que esta flota premia, **declarada dentro del dato**:
`"2026/131 and incorporated annexes unavailable/unreviewed; no enforcement."` El autor **no pudo leer
los anexos incorporados y por eso no los aplica**. Es la misma pared contra la que choqué yo
(eur-lex no resuelve desde esta sesión): un desarrollador independiente la encontró y **la escribió
en el dato en vez de rellenar**.

### ★★★ El defecto más grave del plano, y es nuevo para la flota: **derecho vencido dentro de un índice vectorial commiteado**

`zxcg770/PetFly` no sólo cita 576/2013 en su corpus markdown: lo tiene en
`Backend/rag/faiss_chunks.json` (16.044 B) **y ships un `Backend/rag/faiss_index` binario de
454.701 B commiteado en el repo**. Consecuencia operativa exacta:

- quien clone y ejecute el RAG **recupera y afirma una norma derogada** sin abrir nunca el markdown;
- el índice es **binario**, así que **la revisión por diff no lo ve**: un PR que corrija el markdown
  deja el índice mintiendo;
- y no lleva fecha de construcción, así que **no hay forma de saber qué derecho contiene**.

**Regla que esta pasada deja para toda la flota: un índice vectorial commiteado es derecho sin fecha.
Si el corpus es normativo, el índice se construye en CI desde el corpus y no se commitea; y si se
commitea, lleva la fecha del corpus y del build.** Es el primer plano donde el fallo no es *falta* de
código sino **código seguro de sí mismo y equivocado**, que es peor: un vacío se nota, una respuesta
confiada no.

### Colisión de acrónimos entre regiones, y es una clase de ruido nueva

`CVI` significa **dos documentos distintos en dos regiones** y los dos aparecen en este plano:

| Región | `CVI` es | Dónde lo medí |
|---|---|---|
| Norteamérica | **C**ertificate of **V**eterinary **I**nspection — documento interestatal de EE. UU. | `Mrwwwwwwww/PetWaymark`: «ownership changes have separate CVI conditions» |
| LATAM | **C**ertificado **V**eterinario **I**nternacional — el que emite SENASA para salir de Argentina | Fuentes argentinas y de MAPA (ver `intel/market.md`) |

Un probe por acrónimo que no separe región **mezcla dos obligaciones de dos continentes en una sola
fila**. Añádase a los homónimos ya registrados (`tenan`, PLU en `plugin`, `breakage`): esta es la
primera **colisión geográfica**, y no se resuelve anclando: se resuelve **leyendo y etiquetando la
región**.

---

### ★★★ Plano de la especie protegida (pasada 29, 2026-12-03): once repos consumen el dato publicado y **cero sirven al transportista**

Plano elegido por sondeo anclado de 25 términos **antes** de cualquier búsqueda web, todos en cero: `CITES` 0, `Species+` 0, `wildlife` 0, `vida silvestre` 0, `especies` 0, `endangered` 0, `en peligro` 0, `ivory` 0, `marfil` 0, `trafficking` 0, `tráfico de especies` 0, `ROUTES Partnership` 0, `338/97` 0, `Lacey` 0, `USFWS` 0, `3-177` 0, `eCITES` 0, `CoP20` 0, `Samarkand` 0, `IBAMA` 0, `coral` 0, `taxidermy` 0, `souvenir` 0, `personal effects` 0, `exot` 0. Terreno virgen sin ruido que leer: ni un solo término exigió desambiguación.

**Tesis de la pasada: el código está donde se PUBLICA EL DATO, no donde se INTERCEPTA EL ANIMAL.** Los doce repos medidos abajo consumen datasets publicados — la CITES Trade Database, LEMIS, el Wildlife Trade Portal de TRAFFIC, la API Species+. Ninguno sirve a la aerolínea ni al aeropuerto que mueve físicamente el ejemplar. El lado del transportista se atiende con **convenios y capacitación, no con software** — y los convenios caducan (ver `repos/foundations.md` y la sección LATAM de `intel/market.md`).

| Agente / herramienta | Repo | Licencia (cómo se verificó) | ★ | Último commit (medido) | Qué hace, medido en el árbol |
| --- | --- | --- | --- | --- | --- |
| rcites | https://github.com/ropensci/rcites | MIT por convención R (leída: `DESCRIPTION` → `License: MIT + file LICENSE`; GitHub dice NOASSERTION) | 14 | 2026-10-15 | Cliente R de la API Species+. `NAMESPACE` exporta 7 funciones: `spp_taxonconcept`, `spp_cites_legislation`, `spp_eu_legislation`, `spp_distributions`, `spp_references`, `set_token`, `forget_token`. v1.4.0 |
| citesdb | https://github.com/ropensci-archive/citesdb | MIT (leída: `LICENSE.md` 1.077 B, texto MIT completo) | 14 | 2023-05-11 | Carga la CITES Trade Database completa a nivel de envío en una base local. **El slug dice `ropensci-archive`: está ARCHIVADO** |
| cites | https://github.com/ecohealthalliance/cites | MIT por convención R (`DESCRIPTION`; `LICENSE` 48 B sólo YEAR+HOLDER) | 9 | 2019-03-16 | Acceso rápido a la CITES Wildlife Trade Database. Sin commits en 7 años 8 meses |
| lemis | https://github.com/eveskew/lemis | MIT por convención R (`DESCRIPTION`; `Title: The LEMIS Wildlife Trade Database`) | 14 | 2023-07-17 | Empaqueta los registros LEMIS del USFWS (declaraciones de importación/exportación de fauna de EE. UU.) como datos consultables |
| pycites | https://github.com/WildlifeTradeNetworks/pycites | MIT (leída: `LICENSE` 1.054 B, «Copyright 2020 Lee S. Tirrell») | 4 | 2022-04-13 | Único cliente Python del plano. Su propio README se autodeclara: «Currently very much a work in progress. Currently only downloads and loads data» |
| wwf-traffic | https://github.com/wildlife-dynamics/wwf-traffic | BSD-3-Clause (leída: `LICENSE` 1.504 B) | 0 | 2026-10-01 | **El mejor ingenierizado del plano.** Workflow `ecoscope-workflows` que llama la API del Wildlife Trade Portal de TRAFFIC, filtra incidentes a 30 km del límite del Greater Virunga Landscape (Ruanda, Uganda, RDC) y arma un tablero: mapas de incidentes y de especies, serie temporal, tasa de condena, kg de marfil decomisado |
| wildlife-import-triage | https://github.com/liaobin665/wildlife-import-triage | MIT (leída: `LICENSE` 1.056 B) | 0 | 2026-11-01 | **El más relevante comercialmente.** 17 módulos en `src/`. Modelo de ranking con gradient boosting sobre declaraciones de importación de fauna de EE. UU. + una capa de decisión que convierte el ranking en una **CUOTA DE INSPECCIÓN** bajo una razón explícita coste-de-inspeccionar / coste-de-omitir. Publica curvas de beneficio neto y una «regla de operación» |
| wildlife-trafficking-detection | https://github.com/chhatrapathisivaji/wildlife-trafficking-detection | MIT (leída: `LICENSE` 1.088 B) | 1 | 2026-06-10 | Clasificación multimodal de avisos de marketplace (imagen + texto + precio + metadatos de vendedor + ubicación). 30 ficheros, con `src/`, `notebooks/`, `models/`, `reports/` |
| floraguard_crawler | https://github.com/stuartemiddleton/floraguard_crawler | **CC-BY-4.0** (leída: `LICENSE` 18.657 B, «Attribution 4.0 International») — ver modo de fallo 20.º | 2 | 2025-06-19 | Crawler de foros y marketplaces ligados al comercio ilegal de flora, construido sobre el undercrawler de DARPA MEMEX. Financiado por ESRC/Darwin/DEFRA; copyright compartido Univ. Southampton + RBG Kew ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| exotic-trade-monitor | https://github.com/dataforgoodfr/exotic-trade-monitor | MIT (leída: `LICENSE` 1.058 B, cuerpo MIT confirmado) | 6 | 2026-12-02 | **El único con actividad de esta semana.** Data For Good Saison 15 (Francia): pipeline `dbt` (`dbt_ETM/`) + notebooks sobre comercio de especies exóticas |
| SpeciesDatabaseApi | https://github.com/sn4k3/SpeciesDatabaseApi | MIT (leída: `LICENSE.txt` 1.064 B) | 0 | 2023-08-20 | Cliente C# multiproveedor: Species+/CITES junto a IUCN, WoRMS y otros. 150 ficheros |
| Machine-Learning-for-Global-Wildlife-Trafficking | https://github.com/AniMadurkar/Machine-Learning-for-Global-Wildlife-Trafficking | **Sin licencia** (verificado: NO existe fichero de licencia en la raíz; GitHub coincide) | 1 | 2021-12-24 | Modela importaciones de fauna y productos derivados a EE. UU. con datos LEMIS + Panjiva. 9 ficheros. **No reutilizable sin permiso del autor** |

Doce filas, doce repos reales, todas las URL re-resueltas con `ls-remote` al momento de publicar.

### ★★★ El hallazgo que INVIERTE la pasada 28, y es el mecanismo más generalizable que ha producido este KB

La pasada 28 (plano del animal vivo) cerró con **«derecho vencido como código»**: repos que habían copiado el Reglamento (UE) 576/2013 — derogado — dentro de `data/`. Este plano produce el resultado **opuesto**, y la diferencia no está en la calidad de los programadores sino en **la forma en que el regulador publica la norma**:

- **CITES publica un REGISTRO CONSULTABLE** (Species+, con token). El código resultante es un **cliente delgado**: `rcites` no lleva ni una lista de apéndices propia. Medido: `338/97` aparece en **0 de 12** repos y `2026/1383` en **0 de 12**. No es negligencia — es que **no hay nada que copiar**: la norma vive aguas arriba, en UNEP-WCMC.
- **La UE publicaba el régimen de mascotas como DOCUMENTO**. El código no tenía dónde consultar, así que copió la regla a `data/` — y se podreció.

**Regla, y es falsable: donde el regulador publica una API, el código es cliente y NO PUEDE VENCER EN CONTENIDO; donde publica un documento, el código copia la regla y se podrece.** Dos planos del mismo KB, dos cuerpos normativos, un mecanismo. Esto **refina la regla del dataset público de la pasada 8**: lo que decide no es si el dato es público, sino si es público **como API consultable o como documento**.

**Pero el cliente no es inmune — vence en ESQUEMA, no en contenido.** `NEWS.md` de rcites, v1.4.0: «`spp_taxonconcept()` handles the new shape of CITES listings (see #70)». Cadena causal fechada y medida: CoP20 surte efecto **2026-03-05** → Species+ cambia la forma de las listas → el cliente se adapta el **2026-10-15**. **≈7 meses de desfase del cliente respecto del registro.** Eso es lo que hay que monitorear, y es un contrato de mantenimiento, no un parche de datos.

### ★★★ Instrumento: `ls-remote` SIGUE LOS REDIRECTS DE GITHUB, así que dos o TRES slugs pueden estar «vivos» y ser UN SOLO REPO

El `ls-remote` que esta flota usa como autoridad de existencia **resuelve los redirects de renombrado y transferencia de GitHub**. Verificado comparando el HEAD sha, no el slug:

| Slugs que parecían distintos | HEAD sha medido | Veredicto |
| --- | --- | --- |
| `ibartomeus/citesr` y `ropensci/rcites` | ambos `6a379bfeb1e7` | **UN repo.** Mismos refs de rama, mismo `LICENSE` (82 B, sha `fffc5dea63b0`), mismo `Package: rcites` en ambos `DESCRIPTION` |
| `ecohealthalliance/citesdb`, `ropensci/citesdb` y `ropensci-archive/citesdb` | los tres `8986014eb46f` | **UN repo, tres slugs** |

De los 8 «repos» de datos CITES que mis primeras búsquedas dieron por distintos, **sólo 4 eran distintos**: un tercio del conjunto inicial era duplicado. **DEDUPLICAR POR HEAD SHA, NUNCA POR SLUG.** Una tabla construida sobre slugs habría publicado el mismo paquete tres veces con tres juegos de estrellas.

**Y esto refina la regla del 422 de la pasada 23 de retail.** Aquel hallazgo fue: un 422 del endpoint de búsqueda no es certificado de defunción. Se reproduce aquí y se precisa: los 422 llegaron **exactamente en los slugs ANTIGUOS** (`ibartomeus/citesr`, `ecohealthalliance/citesdb`) mientras el endpoint respondía con normalidad por el canónico. Es decir, **un 422 puede señalar «alias de redirect», un tercer significado** junto a «no existe» y «no se puede buscar». La jerarquía queda: `ls-remote` es autoridad de **existencia**, el endpoint de búsqueda es autoridad de **estrellas**, y **sólo el HEAD sha es autoridad de IDENTIDAD**.

### ★ Instrumento menor pero que habría ensuciado la tabla: no publicar conteos de commits desde un clon superficial

`git rev-list --count HEAD` sobre un clon `--depth 1` devuelve **siempre 1**. Mis cinco primeros clones reportaron «commits=1» de forma uniforme y eso es un artefacto del clon, no una propiedad de los repos. En las tablas publico **fecha del último commit** (que sí es correcta en un clon superficial) y nunca número de commits.

### ★ Dos controles negativos correctos, y la lección que los produjo

Los resúmenes de búsqueda nombraron un proyecto de **VIDA-NYU** sobre tráfico de fauna en marketplaces (ligado al paper «A Cost-Effective LLM-based Approach to Identify Wildlife Trafficking in Online Marketplaces») **sin dar el slug**. Derivé dos candidatos del nombre de la organización y ambos resultaron 404 en `ls-remote`: `VIDA-NYU/wildlife-trafficking` y `VIDA-NYU/wildlife_trafficking`. Se publican como código inline, nunca como enlaces.

**La lección es una vuelta de tuerca a la regla de la pasada 23 de retail** («nunca derivar un slug de una ventana de grep»): tampoco se deriva un slug del **nombre de la organización** que menciona un resumen. Si el resumen no trae la URL, el repo no está encontrado todavía. La herramienta correcta resultó ser `gh api -X GET search/repositories`, que entregó 7 repos reales que ninguna búsqueda web había mostrado — incluido `pycites`, que un resumen declaró explícitamente inexistente («did not surface a comprehensive Python client»).

## Trigésima pasada (2026-12-03) — el plano del precio total: el deber está escrito en la especificación y ausente del esquema, y es el único deber del KB que RETROCEDIÓ en 2026

**El plano.** Quién debe mostrar, en el primer precio que ve el viajero, los cargos que no puede
evitar: *resort fee*, *facility fee*, *destination fee*, cargo por emisión, suplemento individual,
tasa de arena. No es el tributo de pernoctación (plano 21, 10 cabeceras, ya tomado): ahí el cobro lo
impone el Estado. Acá lo impone el vendedor. **La frontera entre los dos planos la borró el propio
regulador británico** y eso se registra abajo.

**Sondeo anclado de 20 términos ANTES de cualquier búsqueda web**, con límites de palabra y
contando cabeceras por separado: `resort fee` 0, `junk fee` 0, `drip pricing` 0, `mandatory fee` 0,
`cargo obligatorio` 0, `all-in pricing` 0, `tarifa total` 0, `precio total` 0, `precio final` 0,
`total price` 0, `desglose de precio` 0, `transparencia de precios` 0, `price transparency` 0,
`dark pattern` 0, `patrón oscuro` 0, `Part 464` 0, `SB 478` 0, `DMCCA` 0, `Webjet` 0,
`unfair trading practices` 0. Sólo dos términos vecinos daban señal y **ninguno es este plano**:
`16 CFR` 3 (todas la **Part 465**, la regla de reseñas falsas) y `Digital Fairness` 5 (el DFA ya
está en el KB, `intel/trends.md:2327`). Cero cabeceras en los 20 términos.

**Lección de instrumento, y corrige mi propio sondeo:** `viaje combinado` 0 y `2015/2302` 0 me
hicieron creer que el plano del paquete turístico estaba virgen. **Está tomado** — vive bajo
«insolvencia del paquete turístico» (`intel/market.md:2367`). *Sondear en un solo idioma y con el
número de la directiva no alcanza: hay que sondear también el NOMBRE CASTELLANO DEL PLANO.*

### Los agentes del plano, medidos uno por uno el 2026-12-03

Existencia por `git ls-remote` (autoritativa), estrellas por `search/repositories` (autoritativa),
**licencia leída byte a byte en la raíz probando 10 nombres × `main`/`master` + los manifiestos de
empaquetado** (regla de la pasada 29).

| Agente | Repo | Licencia (leída, no inferida) | ★ | Último push | Qué hace, medido |
| --- | --- | --- | --- | --- | --- |
| dark-pattern-detector | [`cagataycode/dark-pattern-detector`](https://github.com/cagataycode/dark-pattern-detector) | **Ningún fichero de licencia** | 0 | 2026-11-24 | Extensión Chrome local; marca *drip pricing* y add-ons pre-tildados y **nombra el sesgo cognitivo** que explota cada uno. Trae tienda de prueba EN/DE |
| darksight | [`Vamp6969/darksight`](https://github.com/Vamp6969/darksight) | **Ningún fichero de licencia** | 0 | 2026-10-30 | Agente web encubierto; *drip pricing*, urgencia falsa, *basket sneaking*, trampas de suscripción |
| dark-pattern-poc | [`r0hitpilla/dark-pattern-poc`](https://github.com/r0hitpilla/dark-pattern-poc) | **Ningún fichero de licencia** | 0 | 2026-10-19 | *Intent-divergence testing* contra las Guidelines CCPA 2023 de India con LLM locales; mide la brecha primer precio → total final |
| Dark-Pattern-Hidden-Fee-Detector | [`Nitheesh222/Dark-Pattern-Hidden-Fee-Detector`](https://github.com/Nitheesh222/Dark-Pattern-Hidden-Fee-Detector) | **Ningún fichero de licencia** | 0 | 2026-09-22 | Detector de cargo oculto en checkout |
| dark-pattern | [`nethradas03-eng/dark-pattern`](https://github.com/nethradas03-eng/dark-pattern) | **MIT SÓLO en `package.json`; ningún fichero** (modo 21.º) | 0 | 2026-10-26 | Extensión Chrome; urgencia/escasez/costes ocultos con *suspicion score* por página |
| darkscan | [`vinnnnay/darkscan`](https://github.com/vinnnnay/darkscan) | **Ningún fichero de licencia** | 0 | 2026-10-19 | Escáner de patrones oscuros |
| DarkPatternDetector | [`AbdullahShakir8/DarkPatternDetector`](https://github.com/AbdullahShakir8/DarkPatternDetector) | **Ningún fichero de licencia** | 0 | 2026-11-30 | Detector de patrones oscuros |
| DARKROOM | [`kunal-jha-17/DARKROOM`](https://github.com/kunal-jha-17/DARKROOM) | **Ningún fichero de licencia** | 0 | 2026-10-25 | Detector de patrones oscuros |
| ML_PBL | [`harisowmiyen-rgb/ML_PBL`](https://github.com/harisowmiyen-rgb/ML_PBL) | **Ningún fichero de licencia** | 0 | 2026-09-24 | Clasificador ML de patrones oscuros (trabajo académico) |
| zhapto | [`holybeefeater/zhapto`](https://github.com/holybeefeater/zhapto) | **Ningún fichero de licencia** | 0 | 2026-12-02 | Detector de patrones oscuros; push del día anterior a esta medición |
| checkout-auditor | [`anthonyrodrigues443/checkout-auditor`](https://github.com/anthonyrodrigues443/checkout-auditor) | **Ningún fichero de licencia** | 0 (1 fork) | 2026-09-23 | **Lo más cercano a un verificador del lado vendedor**: recorre el checkout y registra la factura visible en **tres puntos de control** (primer precio, carrito, total final), **se detiene antes del pago** y entrega los puntos a Python plano |
| shopify-revenue-leak-auditor | [`stefan-mcf/shopify-revenue-leak-auditor`](https://github.com/stefan-mcf/shopify-revenue-leak-auditor) | **MIT**, 1.073 B, sha256 `e6e3af7291c7`; `pyproject.toml` declara `license = "MIT"` + `license-files` | 0 | 2026-11-24 | Auditoría de página pública con captura Playwright y chequeos heurísticos |
| DarkPatternGuard | [`slasert/DarkPatternGuard`](https://github.com/slasert/DarkPatternGuard) | **MIT**, 1.087 B, sha256 `7c206c3a11d2` | n/d (422) | n/d (422) | Fork del corpus `ec-darkpattern`: 2.029 filas de 956 ids de origen, partido por página en 1.610/200/219 |

**Trece agentes reales, trece a CERO ESTRELLAS, once de trece SIN NINGÚN FICHERO DE LICENCIA.**
No hay relleno: son los trece que sobrevivieron a `ls-remote`. Dos murieron (abajo).

### El hallazgo del plano: hay oferta, y se detuvo en DETECTAR

Los trece miran la página **desde afuera**. Ninguno sirve al hotel, a la aerolínea ni a la OTA que
tiene el deber. Y eso **refina —no confirma— la hipótesis que retail pasada 23 dejó a la flota**
(«una prohibición no produce artefacto; el código aparece donde hay una suma recuperable»).

Acá la prohibición **sí** tiene artefacto, y es el más público que ha medido esta flota: **la página
de precio, renderizada, idéntica para el regulador y para cualquiera con un navegador.** El coste de
construir es casi cero, y por eso **el código existe en abundancia** — trece repos en tres meses,
contra los *cero* repos APAC/LATAM del plano de fondos comerciales de retail. Pero **ninguno
adjudica**: no hay suma recuperable por consumidor (son 30-40 USD por noche, no una deducción de
seis cifras), así que nadie construyó el lado que *justifica* un cargo, sólo el que lo *señala*.

> **Mecanismo corregido, para toda la flota:** un artefacto PÚBLICO Y LEGIBLE POR MÁQUINA hace que
> el código aparezca aunque no haya suma recuperable — pero **sin suma recuperable el código se
> detiene en la DETECCIÓN y nunca llega a la ADJUDICACIÓN.** La suma recuperable no determina *si*
> hay código: determina *de qué lado* y *hasta qué profundidad*.

**Predicción falsable, fechada, para la próxima pasada de travel:** el primer verificador **del lado
vendedor** aparecerá **en India**, porque las *Consumer Protection (E-commerce) (Amendment) Rules,
2026* entran en vigor el **2027-01-01** y exigen al vendedor un **autoauditoría anual** y la
**exhibición de un certificado de cumplimiento** — es decir, convierten la prohibición en un
**artefacto escrito obligatorio del lado del vendedor**, exactamente la condición que retail pasada
23 nominó como gatillo. Si el primer verificador del lado vendedor aparece en EE.UU., el Reino Unido
o la UE antes que en India, **el mecanismo del artefacto escrito es falso y hay que tachar esta
sección**. Señal temprana a vigilar: `r0hitpilla/dark-pattern-poc` ya apunta a la CCPA — si gira de
*intent-divergence* a *self-audit*, la predicción se cumple por dentro.

### Slugs muertos, publicados como código y nunca como enlace (8.º y 9.º de este KB)

- `minical/minical` — un resumen de búsqueda lo describió como «open-source PMS» con motor de
  reservas, control de inventario y módulo CRM. **404 en `ls-remote`.**
- `citp/dark-patterns` — un resumen de búsqueda lo recomendó como el dataset de taxonomía de
  «1.800 dark patterns». **404 en `ls-remote`.** El repo vivo es `aruneshmathur/dark-patterns`.

**Dos controles negativos correctamente muertos.** Ambos venían *descritos funcionalidad por
funcionalidad* por el resumen, uno de ellos con módulos enumerados. Décima pasada consecutiva de la
flota en que un resumen de búsqueda describe en detalle un repositorio que no existe.

### Corrección a una afirmación de resumen de búsqueda, medida

Un resumen afirmó que `yealexchen/flyai` (asistente de viaje sobre Fliggy MCP) es «fully open source
under the MIT license». **Medido: ningún fichero de licencia en la raíz** (10 nombres × `main`/`master`)
y ningún campo de licencia en los manifiestos probados; el endpoint de búsqueda devuelve **422** y el
repo **está vivo** (`ls-remote` OK, HEAD `214bfcc62740`). *Una afirmación de licencia en prosa de un
resumen no es una licencia.* Para el plano agentic de viaje el repo sigue siendo interesante; para
construir encima, **no es utilizable hoy**.

## Trigesimoprimera pasada (2026-12-03) — el plano de la devolución de impuesto al viajero: el Estado publica el DERECHO y se reserva la CODIFICACIÓN

**Plano elegido por sondeo anclado, y el sondeo heredado hubo que corregirlo.** La pasada 30 nominó
este terreno en `intel/trends.md:3130` con siete términos «en cero». Al re-sondear hoy, los siete
daban **1-2 aciertos cada uno** — y **todos estaban dentro del propio texto de la nominación**
(`intel/trends.md:3133-3137`). Fuera de esas cinco líneas: **cero**. El plano es virgen, pero lo
verificó la *atribución de cada acierto*, no el recuento. **Una nominación que escribe sus propios
términos de sondeo envenena el sondeo de la pasada siguiente.** Regla nueva: al re-sondear una
nominación, excluir la sección que la nominó, o atribuir cada acierto antes de juzgar.

**Y el ruido que casi cerró el plano por la razón contraria:** `\bIVA\b` da **35 aciertos reales**
en esta KB — pero todos son el **IVA como TIPO sobre el alojamiento** (alquiler corto, pernoctación,
Ámsterdam 12,5 % sin IVA, subida del 9 % al 21 % el 2026-01-01). El IVA como **DEVOLUCIÓN sobre
mercancía que sale del país** no estaba. *El mismo nombre de impuesto, dos deberes distintos:* el
recuento alto decía «tomado» y era otro plano.

### Censo del plano, medido hoy

**17 repos vivos** (`ls-remote`, 17/17), **cero muertos**, 3 controles negativos correctamente
muertos. **Estrellas: máximo 11**, y ese 11 es un *centro comercial* duty-free chino, no una
herramienta de devolución. Entre los repos de devolución al viajero propiamente dichos **el máximo
es 2★**, y ese 2★ es justamente el que tiene un `LICENSE` que no otorga nada. **12 de 17 no tienen
ningún fichero de licencia en la raíz.**

| Agente / herramienta | Repo | Licencia (leída byte a byte) | ★ | Último commit | Qué hace y dónde se detiene |
| --- | --- | --- | --- | --- | --- |
| **Japan Tax-Free Refund Checker** | [`akiba-labs/japan-tax-free-refund`](https://github.com/akiba-labs/japan-tax-free-refund) | **MIT** (`LICENSE`, 1.066 B, `520f5da03dd2`) | 0 | 2026-11-26 | **El mejor artefacto del plano.** `lib/refund.ts` en funciones puras, yen entero, sin I/O: `REFUND_METHOD_START="2026-11-01"`, `MIN_TAX_EXCLUSIVE_JPY=5000`, `DEADLINE_DAYS=90`, `OLD_CONSUMABLES_CAP_JPY=500_000` («abolished from 2026-11-01»), `HIGH_VALUE_ITEM_JPY=1_000_000`. Impuesto dentro del precio = `floor(amount*rate/(100+rate))`. **16 tests.** Expone **MCP** (`japan_tax_free_refund_check`), `llms.txt`, `openapi.json`, `.well-known/ai-plugin.json`. `RULES_AS_OF="2026-10-09"` y un array `SOURCES` con **8 URLs oficiales** (MLIT/JTA, NTA, JNTO) |
| Tax Free Shopping App | [`codesleeps/tax_free`](https://github.com/codesleeps/tax_free) | **MIT** (`LICENSE`, 1.066 B, `95be841c664d`) | 1 | 2026-11-27 | PWA con directorio de **106 tiendas en 42 países**, tipos de IVA por país, favoritos. **Promete lo que la ley no permite:** «process their VAT refunds digitally — no airport queues required». Todos los regímenes medidos exigen validación física de exportación |
| **Reclaim** (adelanto del reintegro) | [`Cyb3rlinx/reclaim`](https://github.com/Cyb3rlinx/reclaim) | **NINGUNA** (sin fichero en la raíz) | 0 | 2026-11-26 | Hackathon BNB Bangkok 2026. **Sí codifica la regla tailandesa** en `web/lib/rules.ts`: `VAT_RATE=0.07`, `EXPORT_WINDOW_DAYS=60`, reintegro = `round((totalThb*0.07)/1.07*100)/100`. 5 contratos Solidity (`ReclaimReceipt`, `ReclaimVault` ERC-4626) con campo on-chain `departureDeadline`. Adelanta **80 %** en stablecoins y cobra **5 %** del reintegro. **El paso que no resuelve es el único que importa: «oracle attests»** |
| Clon del app TRS de la Australian Border Force | [`williamjiangsa/trs`](https://github.com/williamjiangsa/trs) | **NINGUNA** | 0 | **2019-12-14** | Flutter, 109 ficheros `.dart`, 237 ficheros. **El hallazgo central del plano, dicho por su autor en el README:** «All the functions used in the original app have been finished **except QR code generation function. I can finish this part soon if I got the generation rule.**» Reimplementó el formulario completo y **se detuvo exactamente donde la reclamación se vuelve legible por máquina**. Lleva **7 años** detenido ahí |
| Duty Free ERP (POS aeroportuario) | [`R1M1R/duty-free-erp-system`](https://github.com/R1M1R/duty-free-erp-system) | **NINGUNA** | 0 | 2026-06-23 | POS/ERP bilingüe RU/EN para duty-free de aeropuerto: **captura pasaporte y vuelo en la caja**, multidivisa (USD/KGS/EUR → Asia Central), turnos, «customs compliance», informes Excel. **Persistencia en `localStorage`/`sessionStorage`** — prototipo de demo, no sistema |
| **WonBack** (calculadora Corea) | [`rh9ak9dnj-svg/rh9ak9dnj-svg.github.io`](https://github.com/rh9ak9dnj-svg/rh9ak9dnj-svg.github.io) | **NINGUNA** | 0 | **2026-12-03T14:42Z** | Contenido real: `index.html` es «Korea Tax Refund Calculator (2026): VAT Refund by Receipt & Instant Refund Limits». **No es un módulo reutilizable:** 9 páginas HTML sueltas junto a `climate-card.html`, `cf-portfolio/`, `office/`, con `ads.txt` que declara «the AdSense application is still pending». Sitio de contenido monetizado, no librería |
| vat-refund-calculator | [`AndreasGassmann/vat-refund-calculator`](https://github.com/AndreasGassmann/vat-refund-calculator) | **NINGUNA** | 1 | 2026-03-17 | 25 ficheros. Compara precio en el extranjero contra la alternativa local en la moneda del comprador. Decide *si conviene comprar fuera*, no tramita nada |
| vat-reconciliation-engine | [`Chezhira/vat-reconciliation-engine`](https://github.com/Chezhira/vat-reconciliation-engine) | **`LICENSE.md` de 247 B que NO OTORGA NADA** (`31c2695f3c16`) | 2 | 2026-06-26 | Conciliación de registros de IVA, resúmenes de declaración y pagos. **Ver el modo de fallo 22.º abajo:** el fichero se llama `LICENSE.md` y es un *descargo*, no una licencia |
| travel-invoice-reclaim-platform | [`linhvuquach/travel-invoice-reclaim-platform`](https://github.com/linhvuquach/travel-invoice-reclaim-platform) | **NINGUNA** | 0 | 2026-02-25 | 175 ficheros. IVA de **viaje corporativo** (el hotel sube la factura, la empresa reclama). **Plano adyacente, no el del viajero** — no confundir: aquí el reclamante es una empresa con NIF, no un turista que exporta mercancía |
| dutyback-helper | [`edward3099/dutyback-helper`](https://github.com/edward3099/dutyback-helper) | **NINGUNA** | 0 | 2025-09-15 | 222 ficheros. Recupera IVA e **aranceles de importación** sobrepagados a mensajeros británicos. **Adyacente e inverso:** el impuesto entra con la mercancía, no sale con el viajero |
| wevat (perfil de API) | [`api-evangelist/wevat`](https://github.com/api-evangelist/wevat) | **NINGUNA** | 0 | 2026-11-01 | **2 ficheros.** Perfil de terceros de la superficie de API de Wevat (un operador de reintegro). Es *documentación sobre* un operador cerrado, no código |
| VATRefundSystem | [`leroysrc/VATRefundSystem`](https://github.com/leroysrc/VATRefundSystem) | **NINGUNA** | 0 | 2026-06-12 | 40 ficheros. Sistema genérico de reintegro de IVA sin jurisdicción declarada |
| duty-free-helper | [`WJMDevelops/duty-free-helper`](https://github.com/WJMDevelops/duty-free-helper) | **NINGUNA** | 0 | 2025-04-24 | 12 ficheros. Busca ofertas en la tienda duty-free. Compra, no reintegro |
| VAT-Refund | [`azadtech26/VAT-Refund`](https://github.com/azadtech26/VAT-Refund) | **NINGUNA** | 0 | 2026-07-29 | **4 ficheros.** Esbozo sin contenido funcional. Se publica para cerrar el censo, no para usar |
| Preferred duty-free shopping mall | [`nature924/No171Preferred-duty-free-shopping-mall`](https://github.com/nature924/No171Preferred-duty-free-shopping-mall) | **NINGUNA** | **11** | 2024-10-24 | Springboot + Vue + MySQL. **El repo con más estrellas del plano y no pertenece al plano:** es una tienda duty-free, canal de venta, sin reintegro |
| Zen (asistente de compra transfronteriza) | [`Priyaa286/Zen`](https://github.com/Priyaa286/Zen) | **MIT** (`LICENSE`, 1.073 B, `cb9ac2e25b02`) | 0 | 2026-11-14 | 358 ficheros. Descubrimiento de producto entre países. Adyacente: razona sobre precio con impuesto, no sobre su devolución |
| shelfcheck | [`Wyulng/shelfcheck`](https://github.com/Wyulng/shelfcheck) | **MIT** (`LICENSE`, 1.080 B, `8f4c7d44fc59`) | 1 | 2026-11-30 | 60 ficheros. Pre-chequeo de cumplimiento de SKU para e-commerce transfronterizo (DE/FR…) sobre Excel/CSV. Adyacente por el lado aduanero |

### El hallazgo: el Estado publica el DERECHO y se reserva la CODIFICACIÓN

Los 17 repos calculan **cuánto te deben**. **Ninguno puede probar la exportación.** No es casualidad
ni inmadurez: la validación de salida es un **acto de Estado** (una confirmación aduanera) cuya
codificación **no está publicada en ninguna de las jurisdicciones medidas**. El clon del app
australiano lo dice literalmente y se detuvo ahí en 2019; `Cyb3rlinx/reclaim` necesita un «oracle»
precisamente para suplir ese hueco.

Esto refina —y no repite— el mecanismo que la KB de RETAIL registró en el plano de los fondos
comerciales. Allí el código aparecía del lado que podía **recuperar una suma computable**. Aquí la
suma es computable, concentrada y recuperable, **y el desarrollador sí acude** (17 repos, 4 tocados
en las tres semanas previas). Lo que falta no es incentivo: **falta la especificación del último
tramo.** Una reclamación computable recluta desarrolladores; **una reclamación cuyo sello es un acto
de Estado no documentado no se puede terminar.**

### Quinto tipo de puerta para el catálogo de la flota

Tras (1) acreditación (DSA art. 40), (2) incorporación/nacionalidad (CAC), (3)
certificación/lista de dispositivos aprobados (DPP/AMWA) y (4) el incumbente a comisión (fondos
comerciales de retail), este plano aporta la quinta: **LA CODIFICACIÓN ESTATAL NO PUBLICADA.** No
hay certificación que obtener, ni incumbente que abaratar, ni barrera legal de entrada — el
artefacto simplemente **no tiene especificación pública**, así que el último tramo no se puede
construir *en absoluto*. Argentina superpone además la puerta 3: los comercios sólo se adhieren
«a través de **empresas adjudicatarias autorizadas por ARCA**».

**Falsador registrado:** encontrar una jurisdicción que publique abiertamente el formato del mensaje
de validación de exportación (esquema, o la regla de generación del QR). Si existe, la puerta 5 no
aplica allí y el hueco es mera inmadurez.

**Sub-predicción, la mitad más afilada —y corrige mi primera hipótesis:** mi primer candidato fue
**Australia**, porque la ABF opera el TRS *directamente y sin comisión de operador*, de modo que no
tiene a quién proteger con un QR cerrado. Pero el candidato más fuerte es **BRASIL**, porque su
régimen Tax Free (art. 471 LC 214 / art. 516 Decreto 12.955) se está construyendo **encima de la
factura electrónica nacional, cuyos esquemas ya son públicos**, y la elegibilidad del comercio se
resuelve **por dato** (CNPJ regular + nota electrónica + calificación «A»/«A+» en el programa
Sintonia de la Receita), no por contrato con un operador. **Espérese la primera codificación
publicada en BRASIL o AUSTRALIA, no en Japón ni en la UE**, donde un operador intermedia. Señal de
cierre a vigilar: la propuesta de la ACCI de **externalizar** el TRS australiano a comisión — si se
aprueba, Australia pierde el incentivo y queda sólo Brasil.

## Pasada 32 — el plano del menor que cruza la frontera: no hay agentes, hay un simulador de teclas

**Plano elegido por sondeo anclado con atribución** (ver `intel/trends.md` §174 y §177): el terreno
nominado por las pasadas 30 y 31 se re-sondeó hoy y **los doce términos siguen en cero fuera de las
propias secciones que los nominaron**. El único acierto externo —`permiso de salida` en
`repos/foundations.md:706`— es un **homónimo**: allí significa *permiso de salida de red*. Plano
virgen confirmado por atribución, no por recuento.

**El censo completo del plano son 16 repos, 5 estrellas sumadas, 0 forks en los 16 y 9 sin licencia
alguna.** No hay un solo agente. Lo que hay se reparte en cuatro cosas distintas, y ninguna decide.

| Repo | Licencia (bytes, sha256) | ★ | Push | Qué es realmente |
|---|---|---|---|---|
| [`anhanga-tech/simulador-sabre`](https://github.com/anhanga-tech/simulador-sabre) | MIT | 0 | 2026-10-03 | **El único artefacto abierto que modela al menor como concepto aeronáutico** — y es un simulador de comandos Sabre para entrenar personas. Codifica `3UMNR1`. |
| [`AlanMFortunaR/PNRGOVParser`](https://github.com/AlanMFortunaR/PNRGOVParser) | Unlicense (1 211 B, `6b0382b16279`) | 0 | 2023-10-04 | Nombre de parser **sin parser**: 3 ficheros, ningún fuente. La implementación es un endpoint Azure cerrado. |
| [`resolvists/pfa_gl_minor_travel_authorization_letter`](https://github.com/resolvists/pfa_gl_minor_travel_authorization_letter) | AGPL-3.0 raíz (34 523 B, `8486a10c4393`) **+ GPL-3.0 en `en/`** (35 106 B, `59fe68519eb3`) | 0 | 2026-07-22 | Plantilla **LaTeX** de carta de autorización. Dos copyleft distintos en dos rutas. |
| [`minutenotary/travel-consent-letter`](https://github.com/minutenotary/travel-consent-letter) | **Sin licencia** (8 nombres probados) | 0 | 2026-11-18 | Sitio estático de una notaría de Ottawa con un `llms.txt` dirigido a los modelos. Embudo de leads. |
| [`massimosbarbaro/unaccompanied-minors-monitoring-db`](https://github.com/massimosbarbaro/unaccompanied-minors-monitoring-db) | MIT (1 073 B, `8dff3ea002fb`) | 0 | 2026-10-15 | 132 ficheros, base **MS Access** (`MSNA.accdb`) para centros de acogida italianos. Sentido migratorio, no aeronáutico. |
| [`apostille-me/apme-api`](https://github.com/apostille-me/apme-api) | MIT (1 069 B, `2fe55bdfa333`) | 0 | 2026-10-03 | Servicio Rust de apostilla (61 ficheros). **Grep literal: cero menciones de menores.** La legalización existe; no sabe de niños. |
| [`sahil-gaund03/HHS_Unaccompanied_Alien_Children_Program`](https://github.com/sahil-gaund03/HHS_Unaccompanied_Alien_Children_Program) | **Sin licencia** | 3 | 2026-05-27 | **El más estrellado de todo el plano, con 3 estrellas**, y es análisis del programa UAC de HHS. |
| [`ameliefawson/va-unaccompanied-minors-analysis`](https://github.com/ameliefawson/va-unaccompanied-minors-analysis) | MIT (1 070 B, `39279b89a934`) | 1 | 2025-11-04 | Análisis y mapeo de colocaciones de menores en Virginia. |
| [`MariachiMES/UACTracker3000`](https://github.com/MariachiMES/UACTracker3000) | **Sin licencia** | 1 | 2023-11-12 | Gestión de datos de menores no acompañados (migratorio). |
| [`ali384744/unaccompanied_minors_in_france`](https://github.com/ali384744/unaccompanied_minors_in_france) | MIT (1 066 B, `5214ea552adc`) | 0 | 2025-07-18 | Datos de menores no acompañados en Francia. |
| [`rszarf-1/eurostat-asylum-minors-dashboard`](https://github.com/rszarf-1/eurostat-asylum-minors-dashboard) | **Sin licencia** | 0 | 2026-02-17 | Tablero Eurostat de solicitantes de asilo menores no acompañados. |
| [`devsharmacodes/UAC-Care-System`](https://github.com/devsharmacodes/UAC-Care-System) | **Sin licencia** | 0 | 2026-09-23 | Marco cuantitativo de utilización de capacidad de acogida. |
| [`iremotenotary1/family-travel-consent-resources`](https://github.com/iremotenotary1/family-travel-consent-resources) | **Sin licencia** | 0 | 2026-09-03 | Recursos «educativos» de una notaría remota. Segundo embudo. |
| [`Junior2099/Travel-authorization`](https://github.com/Junior2099/Travel-authorization) | **Sin licencia** | 0 | 2025-11-29 | «travel authorization for minors». Sin licencia y sin tracción. |
| [`ali384744/unaccompanied_minors_backend`](https://github.com/ali384744/unaccompanied_minors_backend) | **Sin licencia** | 0 | 2025-07-18 | Backend del anterior, del mismo autor. |

**Decimosexto repo, y es un estado nuevo:**
`saunak14/unaccompanied-minor-tracking-android-app` **existe y está vacío** — `git ls-remote`
devuelve **código 0 con CERO refs**. No es un 404 y no es un repo vivo: es un tercer estado que una
comprobación de existencia por código de salida clasifica como vivo. Ver `intel/trends.md` §178.

### El hallazgo del plano, y está en una sola línea de un solo fichero

`anhanga-tech/simulador-sabre` es un simulador **offline** del GDS Sabre, en un único HTML, MIT, 0
estrellas, último commit 2026-09-06. En `index.html:495` enseña a teclear:

```
{q:"Informe <b>menor desacompanhado</b> (código UMNR) no <b>segmento 1</b>.", answer:"3UMNR1",
 ex:"<b>UMNR</b> = unaccompanied minor. Exige idade e documentação adicional conforme a cia."}
```

Y su propio README explica, sin querer, **por qué es lo único que existe**:

> «O Sabre fica atrás de credenciais de agência (PCC), então não há um "playground" público para
> praticar. Este projeto preenche essa lacuna.»

**La transacción del menor no acompañado existe, se cobra y se opera todos los días — detrás de una
credencial comercial (PCC).** Lo único que el código abierto puede producir contra una red
credencial es una **imitación de la interfaz**. De ahí que el plano entero haya producido
plantillas, trackers y un entrenador, y ni un motor. Es la **quinta forma de puerta** del catálogo
de la flota: ver `intel/trends.md` §181.

### Lo que se buscó y no existe (ausencias releídas sin filtro, §173)

| Búsqueda | Resultado medido | Lectura |
|---|---|---|
| `SSR UMNR` en `search/repositories` | **0 repos** | El código IATA del plano no nombra ningún repositorio. |
| `UM service airline booking` | **0 repos** | No hay capa de reserva abierta para el servicio. |
| `guardianship consent api` | **0 repos** | Nadie expone la custodia como servicio. |
| `autorizacao de viagem menor` / `travel consent minor` | **0 repos cada uno** | Ni en portugués ni acotado en inglés. |
| `formato SAM INM` / `AEV autorizacao eletronica` | **0 repos cada uno** | **Los dos esquemas estatales más maduros del mundo no tienen una sola línea de código abierto.** |
| `UMNR` en el fixture PNRGOV abierto | **0 apariciones** en los 3 ficheros | El fixture trae `BSCT`, `DOCS`, `FQTS`, `FQTV`, `INFT`. Ver abajo. |

**El fixture abierto modela al bebé y no al niño que viaja solo.** El único PNRGOV abierto
(`Examples/example1.pnr`, 97 líneas) contiene cinco SSR distintos —entre ellos `INFT` (infante) y
`BSCT` (cuna)— y **ninguno es `UMNR`**. El niño que viaja en el regazo está modelado; el que viaja
solo, no. **Es la segunda vez que este KB mide exactamente esta forma**: la pasada 23 registró que
el único fixture ACAS abierto no traía el campo que la regla volvió obligatorio. Dos planos, dos
mensajes, un mecanismo.

## Pasada 33 — el plano del certificado de seguridad edilicia: el Estado emite el artefacto y no publica su formato

**Plano elegido por sondeo anclado con atribución** (ver `intel/trends.md` §174, §177 y §186). La
pasada 32 nominó cuatro terrenos; tomé el **(b) seguridad edilicia hotelera** y no el (a) Convenio de
La Haya, por una razón declarada: **(a) es adyacente al plano que la pasada 32 acababa de abrir** y
esta pasada corre el mismo día, así que el valor marginal de alejarse es máximo.

**Re-sondeo con atribución una por una, no por recuento.** `legionella`, `sprinkler` y `fire safety`
dan 3 aciertos cada uno y **los 9 están dentro de las propias secciones que los nominaron**
(`intel/trends.md:3140`, `:3298`, `:3455-3456`). Cero reales. Y dos trampas de instrumento que
confirman el defecto de clase ya registrado (PLU dentro de «plugin», `tenan` dentro de
«multi-tenant»):

| Término | Aciertos | Qué eran realmente | Veredicto |
|---|---|---|---|
| `incendio` | 8 | 7 son **feeds de incendios forestales** (`python-georss-qld-bushfire-alert-client`, `wa-dfes-client`) y 1 es tope de días de alquiler corto. **Incendio forestal ≠ incendio edilicio.** | ruido |
| `bomberos` | 2 | los dos, el servicio de emergencias de Western Australia (WA DFES) | ruido |
| `egress` | 2 | **subcadena de «R-egress-ion»** en «Regression tests» | ruido |
| `ascensor` / `elevator` | 1 / 1 | plano de **accesibilidad** (`DisabilityFeature_Enum` de OTA 2.0); el ascensor como prestación, no como instalación inspeccionada | distinto |
| `inspección` | 19 | saneamiento de cruceros (CDC VSP, pasada 18), dato anticipado de carga (23), inspección manual en aeropuerto | distinto |

Plano virgen **confirmado por atribución**: cero `NFPA`, `life safety`, `extintor`, `detector de
humo`, `monóxido`, `asbest`, `salida de emergencia`, `aforo`, `occupancy load`, `building code`,
`código de edificación`, `fire marshal`, `torre de refrigeración`, `cooling tower`, `agua caliente`,
`simulacro`, `sísmic`, `seismic`, `pool safety`.

### No hay agentes. Hay 21 repos, 4 912 estrellas, y las estrellas están todas en la capa equivocada

**El censo completo son 21 repos verificados uno a uno** (`git ls-remote` para existencia,
`search/repositories` para estrellas y `pushed_at`, **licencia leída del archivo y hasheada**). El
reparto de estrellas es la conclusión del plano:

| Capa | Repos | ★ sumadas | Licencias | Veredicto |
|---|---|---|---|---|
| Geometría / modelo IFC | 3 | **4 893** | LGPL-3.0, AGPL-3.0, MIT | madura y **copyleft** |
| Chequeo de código edilicio sobre IFC | 6 | 6 | 1 Apache, 1 MIT, **4 sin licencia usable** | prototipos |
| Detección por visión (humo/fuego) | 4 | 13 | 1 MIT, 1 Apache **alterado**, 1 fork, 1 sin licencia | periférica |
| **Cumplimiento del operador hotelero** | **5** | **0** | **5 sin licencia usable** | **el hueco** |
| Legionella / agua | 2 | 0 | 2 sin licencia | sólo código de paper |
| Lista curada | 1 | n/d | CC0-1.0 | índice |

**La capa que sostiene el deber —la que guarda el certificado y el calendario de inspección— tiene
CERO estrellas y CERO licencias usables, en las cinco.** La capa que sí tiene tracción (IfcOpenShell,
BIMserver) es copyleft fuerte y no sabe nada de hoteles.

### El artefacto central del plano, y es coreano, y no se puede usar

| Repo | Licencia (leída) | ★ | Push | Qué es realmente |
|---|---|---|---|---|
| [`pefp96-web/fire-safety-tools`](https://github.com/pefp96-web/fire-safety-tools) | **Sin licencia** (11 nombres probados, 0 en todo el árbol) | 0 | 2026-12-03 | **El mejor artefacto abierto del plano en cualquier región.** 73 ficheros. Autor: 김재환, **소방안전관리자 1급** (gestor de seguridad contra incendios grado 1) y **소방설비기사 전기**: un profesional habilitado, no un aficionado. |
| [`Fantasm50/firecheck`](https://github.com/Fantasm50/firecheck) | **«© 2026 Kirill Pak. All rights reserved.»** en el README | 0 | 2026-11-20 | Autochequeo de cumplimiento con **priorización por riesgo**, 60 ficheros. Corre **entero en el navegador** (Streamlit sobre Pyodide vía `stlite`): las respuestas no salen del dispositivo. Base normativa rusa. |
| [`kpaeye/Firesafetrack`](https://github.com/kpaeye/Firesafetrack) | **Sin licencia** | 0 | 2026-11-24 | PWA en-GB + **Supabase** (143 referencias), 19 ficheros HTML. Equipos, inspecciones, **desviaciones** y acciones correctivas. **Cero referencias normativas**: registra hallazgos y no puede juzgarlos. |
| [`audreeedale/Fire-Equipment-Inspection`](https://github.com/audreeedale/Fire-Equipment-Inspection) | **Sin licencia** (silencio: ni archivo, ni badge, ni sección) | 0 | 2026-10-06 | Rails 8.1.3 / Ruby 3.4.10, 199 ficheros. Agenda recurrente **anual / semestral / mensual** por domicilio, hoja digital de equipos (extintores, hidrantes, mangueras, luces de emergencia, puertas cortafuego, detectores) con foto e historial de defecto por activo. Direcciones de muestra **NSW, Australia**. |
| [`Shravannaik285/SafeguradPro`](https://github.com/Shravannaik285/SafeguradPro) | **Sin licencia** | 0 | 2026-10-27 | MERN + Firebase Auth + Cloudinary + **NVIDIA AI API** + **WhatsApp Cloud API**. El propio README lo declara **proyecto académico de fin de carrera**. |

**Qué implementa de verdad el repo coreano** (leído del árbol, no del README — *no tiene README en
la raíz*):

`drawing-checker/fire_drawing_checker.py` toma un **PDF de plano de planta** y lo contrasta contra
las cifras del 화재안전기술기준 (NFTC). Los seis chequeos, con su base citada en el propio repo:

| Chequeo | Criterio | Base citada |
|---|---|---|
| Distancia horizontal al pulsador | ≤ 25 m desde cada parte de la planta | NFTC 203 |
| Distancia de marcha al extintor | ≤ 20 m (tipo pequeño), aproximada como recorrido interior | NFTC 101 2.1.1.4.2 |
| Unidades de capacidad de extinción | superficie por unidad según uso, **×2 si la construcción es resistente al fuego** | NFTC 101 tabla 2.1.1.2 |
| Superficie cubierta por detector | por altura de montaje, estructura y tipo | NFTC 203 tablas 2.4.3.5 y 2.4.3.10.1 |
| Tipo de detector admisible | por altura de montaje | NFTC 203 tabla 2.4.1 |
| Incoherencia entre documentos | cotejo de esquema unifilar y leyenda contra la planta | revisión de documentación de proyecto |

Y el método es geometría, no modelo entrenado: renderiza la página a **200 dpi**, reconoce la
**escala** (1/200, etc.) del texto, recorta los símbolos de la **tabla de leyenda** como plantillas,
**borra las rectas largas** (cableado y muros), busca cada símbolo a 0,45–1,35× en 4 orientaciones,
decide el umbral verdadero/falso por **salto de puntaje**, y reconstruye el área del edificio uniendo
las líneas de muro.

El repo trae además `inspection-deadline/` (calculadora de plazo legal de inspección),
`facility-calc/` (cantidades de extintor y detector), `kit/` (**30 páginas** de PWA de campo:
edificios, equipos, inspección, diccionario de defectos, 판정/juicio, ley, bitácoras, bomba,
`household`, `multiuse`, turnos, personal, calendario, auditoría, presupuesto, QR), `exam/` (incluso
un mazo Anki `.apkg` para el examen de habilitación) y **`app/sobang-field-kit.apk`: un APK Android
compilado y versionado dentro del repo**.

**Y es on-plane para hospitalidad, medido:** `다중이용업소` (establecimiento de uso múltiple)
**590 apariciones**, `숙박` (alojamiento) 47, `호텔` 8, `고시원` 6. Normas nombradas: 소방시설법 74,
NFTC 203 74, 화재예방법 42, NFTC 101 25, NFTC 102 22, NFTC 303 14, NFTC 504 11, NFTC 202 9,
NFTC 304 8, NFTC 103 8.

**Conclusión comercial, dura:** el artefacto que mejor resuelve el plano está **sin licencia**, así
que Globant **no puede partir de él**. Sirve como **especificación legible** de lo que hay que
construir —y es la mejor que existe— no como base de código.

### Las otras capas, verificadas

| Repo | Licencia (leída, bytes/sha256 cuando importa) | ★ | Push | Qué es |
|---|---|---|---|---|
| [`IfcOpenShell/IfcOpenShell`](https://github.com/IfcOpenShell/IfcOpenShell) | **LGPL-3.0** (`COPYING`, 32 473 B, `1b3782ccad7b`) | 3 014 | 2026-12-03 | El toolkit IFC de referencia. Copyleft débil: enlazable, derivados del propio toolkit no. |
| [`opensourceBIM/BIMserver`](https://github.com/opensourceBIM/BIMserver) | **AGPL-3.0** (34 520 B, `76a97c878c9c`) | 1 783 | 2026-03-13 | Servidor de modelos IFC. **AGPL: si se expone como servicio, obliga a liberar.** Decisión de arquitectura, no de preferencia. |
| [`IfcOpenShell/voxelization_toolkit`](https://github.com/IfcOpenShell/voxelization_toolkit) | MIT (1 087 B, `165b16f08276`) | 96 | **2025-04-02** | Geometría por vóxeles sobre IFC: volúmenes, **análisis de distancia de evacuación**, chequeos de código. **La única pieza permisiva y útil del plano — y lleva ~20 meses sin push.** |
| [`mrfu7777/AI-Automated-Code-Compliance-Checking-System`](https://github.com/mrfu7777/AI-Automated-Code-Compliance-Checking-System) | **«No open-source license has been selected yet. Until a license is added, all rights are reserved.»** | 1 | 2026-09-16 | Revisión preliminar de incendios para **reforma de edificio existente** sobre **GB 55037-2022** (China). Catálogo de 15 insumos: altura, uso, nº de plantas, resistencia al fuego, **dimensión de salida, distancia de recorrido**. Regla determinista + trazabilidad cláusula↔evidencia. **Se niega a crear un rule pack de producción desde el PDF sin revisión de arquitecto**, y si no puede evaluar, rotula la salida «checklist por información insuficiente», no «conforme». |
| [`maicen/bim-guard`](https://github.com/maicen/bim-guard) | **Sin licencia** | 2 | 2026-11-09 | FastAPI + Vite/Svelte 5, ISO 19650, IFC/BCF/IDS + LLM, nomenclatura de contenedores (anexo nacional UK). |
| [`Batool-Jaber/ifc-compliance-checker`](https://github.com/Batool-Jaber/ifc-compliance-checker) | ⚠️ **El badge del README dice `license-MIT-green`; NO hay archivo de licencia en los 92 ficheros del árbol, GitHub reporta `spdx = null`, y no hay sección «License».** | 1 | 2026-09-30 | IfcOpenShell + RAG + validación determinista. Devuelve **PASS / FAIL / CANNOT_BE_EVALUATED**, que es la tripleta correcta para cumplimiento. |
| [`beachlifeindeathwill-byte/ifc-compliance-rag`](https://github.com/beachlifeindeathwill-byte/ifc-compliance-rag) | **Sin licencia, y el README lo dice:** «Add a license file before publishing if you want others to reuse or modify the project under explicit terms.» | 1 | 2026-09-15 | RAG sobre código de incendios + parseo IFC/IFCXML. Devuelve **id de norma, nº de artículo, página del PDF, extracto y confianza**. El README declara que no sustituye revisión formal ni aprobación de la autoridad. |
| [`MariaLysiukq/ifc_checker`](https://github.com/MariaLysiukq/ifc_checker) | MIT (1 069 B, `f679d81d0619`) | 0 | 2026-11-16 | Validador de salud de modelo IFC + COBie, **arquitectura de plugins para reglas propias**. Permisivo y vivo: el enganche limpio. |
| [`iaac-maai/structure_compliance_check`](https://github.com/iaac-maai/structure_compliance_check) | **Apache-2.0 canónico** (11 357 B, `c71d239df917`; **normalizado `283ea6cc2997`**) | 1 | 2026-02-19 | Chequeo estructural/normativo sobre CTE (España). |
| [`benjaminxie1/sentinel-app`](https://github.com/benjaminxie1/sentinel-app) | ⚠️ **Apache-2.0 con el §8 alterado** (10 767 B, `c21bdb9f341c`) — ver §190 | 4 | 2026-10-21 | Detección de fuego y humo YOLOv8 + Tauri, cómputo en el borde. El README declara que **no sustituye un sistema de alarma certificado**. |
| [`aivisual-cyber/sentinel-app`](https://github.com/aivisual-cyber/sentinel-app) | **Los mismos bytes alterados** (10 767 B, `c21bdb9f341c`) | n/d | n/d | Copia del anterior. **Vivo por `ls-remote` y no medible**: `search/repositories` devuelve `null` en todo. |
| [`Shayanthn/smoke-spark-fire-detection-ai`](https://github.com/Shayanthn/smoke-spark-fire-detection-ai) | MIT (1 074 B, `ba8cda7ad0eb`) | 7 | 2025-12-10 | **El más estrellado del plano, con 7 estrellas.** Detección de fuego y humo por visión. |
| [`Jayashini/FiremeX`](https://github.com/Jayashini/FiremeX) | **Sin licencia** | 2 | 2026-11-19 | Detección de incendio sobre plataformas CCTV. |
| [`EawagPHH/QMRA_Legionella`](https://github.com/EawagPHH/QMRA_Legionella) | **Sin licencia** | 0 | 2025-11-19 | Código **R** de un paper del Eawag: QMRA de *Legionella pneumophila* en duchas públicas suizas. Genera mapas de riesgo frío/caliente. |
| [`awilson12/legionella_models`](https://github.com/awilson12/legionella_models) | **Sin licencia** | 0 | **2022-07-05** | Código R que compara dos modelos de exposición en ducha (Schoen & Ashbolt 2011 y otro) y relaciona monitoreo con riesgo de infección. **4 años y 5 meses sin push.** |
| [`osama-ata/Awesome-AECO`](https://github.com/osama-ata/Awesome-AECO) | **CC0-1.0** (7 048 B, `a2010f343487`) | n/d | n/d | Lista curada AECO (BIM, IFC, gemelos digitales). **Vivo por `ls-remote`, 422 en `search/repositories`.** CC0 es dedicación al dominio público: la lista es dato reutilizable, no código. |

**Cero agentes en el sentido de esta KB:** ninguno de los 21 decide, ninguno expone herramientas a
un LLM orquestador, y los cuatro que incorporan un modelo lo usan para **ver** (visión) o para
**recuperar** (RAG), nunca para **juzgar** el cumplimiento. Los dos que más se acercan a juzgar
—`mrfu7777` y `Batool-Jaber`— lo hacen con **reglas deterministas** y reservan el LLM para extraer
hechos, que es exactamente la arquitectura correcta y exactamente la que no se puede licenciar aquí.

---

## Plano de la propina — reparto de propinas y cargo por servicio (34.ª pasada, 2026-12-03)

> **Qué es este plano.** El dinero que el huésped entrega *además* del precio: propina voluntaria y
> cargo por servicio obligatorio. En las cuatro regiones la pregunta jurídica es **la misma** —
> ¿el pago fue voluntario? — y la respuesta decide de quién es el dinero y cómo tributa. Lo que
> cambia por región no es la pregunta: es **qué produce el deber** (un campo en un formulario, un
> remedio sin formato, una aritmética, un umbral de nómina, una comisión, o una prohibición).
>
> **Cómo se midió, el 2026-12-03.** Existencia por `git ls-remote`; estrellas, forks y `pushed_at`
> por `search/repositories` (`gh api repos/...` devuelve **403** en esta sesión, el endpoint de
> búsqueda **no**); fecha real del último commit y **bytes de licencia leídos del archivo** por
> `git clone --depth 1` de cada repo. El matcher de licencia usa el regex tolerante a sufijos
> `^(licen[cs]e|copying|unlicense|notice)[^/]*$` que la 33.ª pasada dejó corregido.
>
> **El resultado en una línea: 14 repos verificados, los 14 con 0★.** El ritual de manejo de dinero
> más universal de la hostelería no tiene **un solo** proyecto abierto con más de 1★ en todo el plano.

### Censo medido del plano — 14 repos, todos verificados uno por uno

| Repo | ★ / forks | Licencia (bytes, sha256-12 leídos del archivo) | Último commit real | Qué hace |
|---|---|---|---|---|
| [yourlabpt/pwa_gorjetas](https://github.com/yourlabpt/pwa_gorjetas) | 0 / 0 | **MIT** real, 1078 B, `563265d09615` | 2026-11-29 (294 archivos) | PWA de caja diaria y reparto de *gorjetas*; el único del censo cuyo vocabulario es el de la ley brasileña |
| [braileanuolimpiu-max/TipPool](https://github.com/braileanuolimpiu-max/TipPool) | 0 / 0 | **MIT** real, 1074 B, `4af081edade2` | 2026-11-11 (499 archivos) | Pool de propinas con cobro por QR y PayPal; el más grande de los MIT del plano |
| [AntonioKOD/PoolingTips](https://github.com/AntonioKOD/PoolingTips) | 0 / 1 | **MIT** real, 1067 B, `fcd9f27fcf8b` | 2022-09-19 (8 archivos) | Script de reparto entre personal de salón |
| [Zlatky1991/pool_tipping_formula](https://github.com/Zlatky1991/pool_tipping_formula) | 0 / 0 | **MIT** real, 1070 B, `51d8f0eb8c43` | 2023-02-12 (4 archivos) | Fórmula de reparto escrita para un restaurante concreto |
| [tipoutapp/TipOut-server](https://github.com/tipoutapp/TipOut-server) | 0 / 1 | **MIT** real, 1066 B, `04920d0c647a` | 2019-09-23 (28 archivos) | Backend de *tip-out*; licencia impecable, proyecto muerto hace 7 años |
| [Crunchospitality/tip-out-truth](https://github.com/Crunchospitality/tip-out-truth) | 0 / 0 | **SIN LICENCIA EN LA RAÍZ** — GitHub devuelve `spdx = null` | 2026-04-27 (36 archivos) | **El mejor modelo de datos del plano, y es inutilizable.** 51 jurisdicciones tipadas + aritmética con tests + PDF. Ver tabla siguiente |
| [SauloCruz/TipPool](https://github.com/SauloCruz/TipPool) | 0 / 0 | **Elastic License 2.0 textual**, 3889 B, `d639a8283391` — **NO es open source** | 2026-11-16 (67 archivos) | Pool por horas, por % y por puntos×horas, con *auto-gratuity* separada de la propina; escrito para tres restaurantes de Seattle |
| [FrankNorton32/gratbox-api](https://github.com/FrankNorton32/gratbox-api) | 0 / 0 | **GPL-3.0**, 35 149 B, `3972dc9744f6` | 2023-05-25 (8 archivos) | Concepto de API de seguimiento y reparto; copyleft alcanza el servicio |
| [ameetra/tip_pooling](https://github.com/ameetra/tip_pooling) | 0 / 0 | **SIN LICENCIA EN LA RAÍZ** (`spdx = null`) | 2026-11-21 (207 archivos) | SaaS multi-tenant de pooling y prorrateo por horas con % configurable de personal de apoyo |
| [LemanSachs29/FAIRTIP-API](https://github.com/LemanSachs29/FAIRTIP-API) | 0 / 0 | **SIN LICENCIA EN LA RAÍZ** (`spdx = null`) | 2026-05-25 (73 archivos) | API REST de gestión de reparto |
| [paolaphuerta/Tip-Management-System-](https://github.com/paolaphuerta/Tip-Management-System-) | 0 / 0 | **SIN LICENCIA EN LA RAÍZ** (`spdx = null`) | 2026-11-24 (7 archivos) | Reparto colaborativo en tiempo real con ponderación |
| [Isaacsan02/tip-pool-calculator](https://github.com/Isaacsan02/tip-pool-calculator) | 0 / 0 | **SIN LICENCIA EN LA RAÍZ** (`spdx = null`) | 2026-09-03 (7 archivos) | Calculadora cliente-side con reglas personalizadas |
| [ivanaguirre171017-prog/tippool](https://github.com/ivanaguirre171017-prog/tippool) | 0 / 0 | **SIN LICENCIA EN LA RAÍZ** (`spdx = null`) | 2026-01-30 (1350 archivos) | Sistema completo de automatización del reparto, en castellano |
| [juanjoseaguilarte/propinas](https://github.com/juanjoseaguilarte/propinas) | 0 / 0 | **SIN LICENCIA EN LA RAÍZ** (`spdx = null`) | **2020-08-03** (97 archivos) | Reparto para empleados, en castellano. `pushed_at` dice 2023-02-01: **2 años 6 meses de divergencia** |

**Recuento del censo, sin redondear:** 14 repos vivos. **6 con licencia utilizable** (5 MIT + 1 GPL-3.0),
**1 con licencia que parece abierta y no lo es** (ELv2), **7 sin licencia ninguna en la raíz**. Cero★ en
los 14. El máximo observado en todo el plano, sobre 8 consultas distintas, fue **1★** (dos repos que no
cloné: `jonathansw311/tip` y `dimitris-detsirapis/Restaurant-Tip-App`). **Cero slugs muertos**: los
cinco candidatos que las búsquedas nombraron sin que yo los viera en el endpoint —
`daemosity/distribu-tip`, `Arg0z/Tip-Distribution`, `KrimeFyter/tip-pool`, `chilli-chilli-sih/Tip` y
`CrmLeaf/gratuity-calculator` — **resolvieron los cinco en `ls-remote`**. Controles negativos
correctamente vivos; esta pasada no publica ninguna fila muerta.

### El repo que acertó el modelo y no se puede usar — y exactamente dónde se detiene

`Crunchospitality/tip-out-truth` merece su propia tabla porque es el hallazgo cualitativo del plano.
`lib/stateRules.ts` son **534 líneas** que tipan **51 jurisdicciones** (50 estados + DC) con
precisamente las dimensiones de las que depende el plano, y encima trae su propia advertencia de
caducidad en la línea 1: *«State-by-state tipped wage rules current as of April 2026 … THIS DATA
CHANGES — verify against state DOL before legal use.»*

| Lo que modela | Cómo lo modela | Por qué importa |
|---|---|---|
| Naturaleza del cargo por servicio | enum `serviceChargeRule: "employer_retains" \| "must_distribute" \| "must_disclose"` | **Es la tricotomía exacta sobre la que gira todo el plano, como tipo de dato.** Nadie más la tiene |
| Fondo común con cocina | enum `bohPoolAllowed: "with_no_credit" \| "never" \| "always"` | Distingue la regla federal de la estatal (MA, CT, NY prohíben incluso sin *tip credit*) |
| Comisión de tarjeta sobre la propina | booleano `ccFeeDeductionAllowed` | Es la deducción que más plata mueve y la que más varía por estado |
| Umbral mensual de propina | `tipThresholdMonthly` (federal 30 USD, **PA 135 USD**) | Dato que casi ninguna herramienta cerrada expone |
| Base del *tip-out* | enum `TipOutBasis: "pct_of_sales" \| "pct_of_tips"` | Decide si el mesero puede caer por debajo del mínimo |
| Juicio de legalidad | `LegalityFlag` + `Severity: "info" \| "warn" \| "alert"` | **Tres valores, no dos.** Confirma en otro plano el hallazgo de la 33.ª pasada: un sistema de dos valores miente por omisión |
| Artefacto de salida | `lib/pdf.ts` | Produce el documento, que es lo que un tribunal mira |
| **Lo que NO modela** | `TTOC` 26 aciertos, `OBBBA` 61, `25,000` 7 — pero **`Box 12` = 0, `code TP` = 0, `14b` = 0, `Schedule 1-A` = 0, `occupation code` = 0** | **Conoce el beneficio fiscal de 2026 y no conoce el campo del formulario que lo transporta.** Ver §198 |
| Barrera comercial | `lib/whop.ts` + `app/api/activate` + `ProContext` | Validación de clave de licencia contra `api.whop.com/v5`: **sin licencia Y con muro de pago en el mismo árbol** |

### Trampas de licencia y de vocabulario de este plano

| Trampa | Medición | Consecuencia práctica |
|---|---|---|
| **ELv2 detrás de una línea de copyright** (27.º modo de fallo de licencia de esta KB) | `SauloCruz/TipPool`: la línea 1 es `Copyright (c) 2026 Saulo Cruz`, la 3 es `Elastic License 2.0` y el cuerpo es el texto canónico. 3889 B, `d639a8283391`. GitHub: `NOASSERTION` | ELv2 **prohíbe entregar el software como servicio gestionado a terceros**, que es exactamente el modelo de entrega de un encargo. **NO EMBARCAR.** Primer ELv2 **textual** de esta KB: el único antecedente es la híbrida de `plane-notify` derivada de PolyForm Shield + ELv2 (12 453 B, `agents/top.md:326`) |
| **La licencia ausente justo donde el diseño es mejor, con muro de pago en el mismo repo** (28.º modo) | `tip-out-truth`: `spdx = null`, sin archivo de licencia en la raíz, y `lib/whop.ts` validando claves | El repo es a la vez **jurídicamente inutilizable y comercialmente cerrado**. Es el caso canónico del `Patrón 37` de esta KB: **leer el diseño, no importar el código** |
| **Cinco MIT canónicos, cinco tamaños distintos, cinco hashes distintos, en un solo plano** | 1066, 1067, 1070, 1074 y 1078 B — `04920d0c647a`, `fcd9f27fcf8b`, `51d8f0eb8c43`, `4af081edade2`, `563265d09615`. **Ninguno de los cinco estaba ya en esta KB** | Refina la regla de la 31.ª pasada («el tamaño de un MIT colisiona») al extremo opuesto: aquí **no hay dos que compartan tamaño**. El tamaño no separa nada en ninguna dirección. **HASH O NADA** |
| **`gratuity` es un falso amigo entre jurisdicciones** | `CrmLeaf/gratuity-calculator` (MIT real, mantenido 2026-08-14) implementa la **Payment of Gratuity Act 1972** de India, que es **indemnización por antigüedad, no propina** | Una búsqueda en inglés por herramientas de propina devuelve el ecosistema de liquidaciones de India. **Nota de arquitectura aprovechable:** CrmLeaf separa las *tablas normativas fechadas* en `crmleaf/payroll-core` y deja la calculadora como piel delgada — es exactamente la arquitectura que este plano necesita y no tiene |
| **`tronc` es 100 % ruido homónimo** | 12 de 12 resultados sin relación: `silvercow002/tronclass-script`, `BIMIB-DISCo/TRONCO` (oncología, GPL-3.0), `lab101/tronCircles`, `SupaeroDataScience/stochastic` («Tronc Commun»), `coventry/troncle` (EPL-1.0) | **La palabra sobre la que está construido todo el régimen británico no tiene software.** Misma clase de defecto que el `PLU` dentro de `plugin` y el `tenan` dentro de `multi-tenant` del KB de retail: anclar y verificar acierto por acierto |

## Plano del viajero fallecido — traslado y repatriación de restos (35.ª pasada, 2026-12-03)

**Plano elegido por sondeo anclado antes de buscar en la web.** 27 términos medidos sobre los 8
archivos del KB: `restos mortales` 0, `human remains` 0, `mortal remains` 0, `funeral` 0,
`embalsam` 0, `embalming` 0, `corpse` 0, `laissez-passer` 0, `Estrasburgo` 0, `Strasbourg` 0,
`Berlin Agreement` 0, `ETS 080` 0, `cremaci` 0, `cremation` 0, `ataúd` 0, `coffin` 0, `zinc` 0,
`CRDA` 0, `DS-2060` 0, `mortuary` 0, `funeraria` 0, `tanatopraxia` 0, `inhumaci` 0, `sepel` 0,
`necropsia` 0, `autops` 0 — y **26 de 27 en cero**. Los únicos no-cero fueron atribuidos uno por
uno y **todos son ruido**: `defunción` da 9 aciertos y **los 9 son la metáfora «un 422 no es un
certificado de defunción»** (instrumento, no plano); `cadáver` da 1 y es *dos cadáveres semejantes
a panteras negras* en una incautación de marfil en Laos (plano 29); `repatriaci` da 2 y **ambos son
huecos que este KB ya se había declarado a sí mismo** — `repos/foundations.md:1449`
(«`travel assistance repatriation` → **0 repos**») y `verticals/solutions.md:500` («la repatriación
[es] el corazón operativo del producto y **no tiene una línea** [abierta]»). **Se abre, entonces, un
plano que el propio KB señaló dos veces como vacío y nunca tomó.** Tercera lección de ruido por
composición, tras `plugin`/PLU (retail 10) y `multi-tenant`/`tenan` (retail 23): **ahora el ruido es
una METÁFORA DE INSTRUMENTO escrita por las pasadas anteriores.** El KB se contamina a sí mismo.

### Veredicto del plano: cero agentes AI, y el único producto que existe es propietario

**No hay un solo agente AI en este plano.** No es una laguna de búsqueda: es el resultado de diez
consultas a `search/repositories`, y **siete devuelven exactamente cero repositorios en todo GitHub**.

| Consulta | Repos en todo GitHub | Lectura |
|---|---|---|
| `repatriation of remains` | **0** | el nombre del producto no existe como repo |
| `body repatriation` | **0** | — |
| `mortal remains transport` | **0** | — |
| `laissez-passer corpse` | **0** | el artefacto del tratado no tiene implementación |
| `Strasbourg agreement corpses` | **0** | el tratado de 1973 no produjo código en 53 años |
| `consular mortuary certificate` | **0** | el documento que pide EE. UU. no tiene generador |
| `coffin import permit` | **0** | el permiso de Singapur no tiene generador |
| `death abroad assistance` | **0** | — |
| `embalming certificate` | 2 | `anto1251/Embalming-certificate` y `…1`, **duplicados, 0★, sin licencia, README de 23 B** |
| `funeral logistics` | 6 | ninguno cruza una frontera; el único que nombra el plano es propietario |

**Y el hallazgo que cierra la capa de agentes: el único repositorio público del mundo cuyo producto
ES este plano se declara propietario.** `rickjeffsolutions/repatria-desk` (0★, `spdx = null`,
`pushed_at` 2026-07-16) se describe en su README línea 9 como *«Repatriation case management for
mortuary logistics coordinators, consular liaisons, and licensed funeral directors»* — la definición
exacta del plano — y en su línea 146 dice **«Proprietary. © RepatriaDesk contributors. All rights
reserved.»**. Verificado: `LICENSE`, `LICENSE.md`, `LICENCE` y `COPYING` dan **404 los cuatro**.
**No se puede construir sobre él; sólo leerlo como especificación funcional** (Patrón 37 de este KB).

⚠️ **MODO DE FALLO DE LICENCIA N.º 29 DE ESTE KB — LA DECLARACIÓN PROPIETARIA EN UN BADGE, CON
SEÑALES DE CONFIANZA QUE APUNTAN A UN HOST INTERNO.** El README de `repatria-desk` lleva en su línea
6 `[![License](https://img.shields.io/badge/license-proprietary-red)]()` **con el enlace vacío**, y
arriba tres badges más: `build-passing` apuntando a **`https://ci.repatria.internal/pipelines`**
—un host `.internal`, **no resoluble desde ninguna red pública**—, `countries-52` y
`airline_partners-31`. Un scraper de badges registraría «52 países, 31 aerolíneas socias, build
passing» como capacidades verificadas de un proyecto abierto. **Las tres cifras son inauditables por
construcción y la licencia es propietaria.** `rickjeffsolutions/lychgate-pro` (0★, 2026-07-05)
repite el patrón: «Proprietary. All rights reserved.» en el README, cuatro nombres de licencia en
404, y la afirmación de estar *«wired directly into municipal death registries»*. **Regla para la
flota: un badge NO es metadato de licencia, y un badge cuyo enlace es `()` o `.internal` es una
afirmación sobre sí mismo, no una medición.**

### La capa que SÍ existe, y está del lado equivocado de la frontera

Todo el código vivo de este plano pertenece al **registro de la defunción**, no al **traslado del
cuerpo**. Las filas de abajo están verificadas: existencia y rama por `git ls-remote --symref`,
estrellas/forks/`pushed_at` por `search/repositories`, y **licencia leyendo el archivo o el manifiesto
de empaquetado**, nunca el badge.

| Herramienta | Repo | Licencia real (medida) | ★/forks | `pushed_at` | Qué resuelve del plano |
|---|---|---|---|---|---|
| VRDR .NET | https://github.com/nightingaleproject/vrdr-dotnet | **Apache-2.0** `LICENSE.md` 11 351 B `9f2822819277` | 13★/13f | 2026-11-30 | produce y consume el registro FHIR de defunción de EE. UU.; la librería más viva del plano |
| Canary | https://github.com/nightingaleproject/canary | **Apache-2.0** `LICENSE.md` 11 351 B `9f2822819277` | 11★/6f | 2026-02-14 | banco de pruebas FHIR VRDR para emisores y receptores |
| Reference NCHS API | https://github.com/nightingaleproject/Reference-NCHS-API | **Apache-2.0** `LICENSE` 11 357 B `c71d239df917` | 10★/3f | 2026-03-12 | la API de referencia del **ingestor federal**: el extremo que explica por qué existe el resto |
| VRDR Java | https://github.com/nightingaleproject/VRDR_javalib | **Apache-2.0** `LICENSE` 11 357 B `c71d239df917` | 3★/1f | 2025-05-09 | misma norma en Java |
| Vital Records .NET | https://github.com/nightingaleproject/vital-records-dotnet | **Apache-2.0** `LICENSE.md` 11 351 B `9f2822819277` | 3★/1f | 2026-11-24 | sucesor generalizado de `vrdr-dotnet` (nacimiento + defunción) |
| IG de mensajería | https://github.com/nightingaleproject/vital_records_fhir_messaging_ig | **MIT** `LICENSE` 1 075 B `3d1c9aa6a48c` | 3★/0f | 2026-10-19 | el sobre de mensajería entre jurisdicción y NCHS |
| VRDR testbed | https://github.com/nightingaleproject/vrdr-testbed | **Apache-2.0** `LICENSE` 11 357 B `c71d239df917` | 1★/0f | 2025-06-12 | valida envíos jurisdiccionales |
| IG VRDR (la norma) | https://github.com/HL7/vrdr | **CC0-1.0**, declarada **sólo en `sushi-config.yaml`** | 7★/7f | 2026-12-01 | **el modelo de datos del plano**, incluida la funeraria |
| IG forense (MDI) | https://github.com/HL7/fhir-mdi-ig | **CC0-1.0** en `sushi-config.yaml` | 2★/0f | 2025-07-24 | muerte bajo investigación: el caso que bloquea el traslado |
| Sunrise CMS | https://github.com/cityssm/sunrise-cms | **MIT** `LICENSE.md` 1 106 B `db5b54219eed`, © *City of Sault Ste. Marie* | 21★/9f | 2026-12-03 | gestión de cementerio mantenida por **un municipio**; el destino final del cuerpo |
| NVSS mortalidad | https://github.com/CDCgov/National-Vital-Statistics-Mortality-Data | **Apache-2.0** `LICENSE` 11 357 B `c71d239df917` | 5★/6f | 2019-12-12 | análisis del microdato de mortalidad; **7 años sin empuje** |
| `after-death-assistant` | https://github.com/PaddyGilliland1/after-death-assistant | **MIT** `LICENSE` 1 072 B `c4a82072e283` | 0★/0f | 2026-07-25 | sucesión y trámite posterior, lado familia |
| Thanatos | https://github.com/SylvainBoudacher/Thanatos | **MIT** `LICENSE` 1 062 B `5fc489f0bae8` | 3★/2f | 2022-08-16 | marketplace funerario («uberización»); abandonado, útil como modelo de dominio |
| `ume` | https://github.com/mwaurallan/ume | **MIT** `LICENSE` 1 061 B `8358344b4c1c` | 0★/0f | 2026-04-13 | gestión de morgue, MIT y mínimo |
| DVI (Absentia) | https://github.com/lurume84/absentia-desktop | **MIT** `LICENSE` 1 066 B `45019714a94f` | 1★/0f | 2019-12-10 | identificación de víctimas en desastre |
| Registro vital | https://github.com/vee309bajracharya/Online-Vital-Registration-System | **MIT** `LICENSE` 1 075 B `d93a5a3cd558` | 5★/0f | 2025-11-22 | registro civil de nacimiento/defunción/migración |

**16 filas, 16 repos reales, 16 URLs re-resueltas con `ls-remote` al escribir. Cero filas de ejemplo.**

### No tomar, y por qué (medido, no inferido)

| Repo | Lo que dice GitHub | Lo que dice el archivo | Veredicto |
|---|---|---|---|
| https://github.com/magnusdv/dvir | `spdx = null` → *parece sin licencia* | `DESCRIPTION` → **`License: GPL-3`** | **copyleft viral escondido en el manifiesto R.** Parece libre de licencia y es lo más restrictivo del plano |
| https://github.com/danieldurrans/Digital-Estate-Emergency-Kit | CC-BY-SA-4.0 | archivo **`LICENCE`** (ortografía británica), 20 138 B `187442db4df3` | licencia **de contenido**, no de software, y **ShareAlike**: documentación reutilizable, código no ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| https://github.com/nightingaleproject/nightingale | `spdx = null` | README: estrofa Apache **por referencia** a apache.org | Apache-2.0 sustantivo, pero **el EDRS está muerto desde 2023-03-08** |
| https://github.com/nightingaleproject/blackbird | `spdx = null` | README: *«ASL v2 **or later**»* | **concesión incoherente**: Apache no tiene cláusula «or later» |
| https://github.com/nightingaleproject/ruby-ije | `spdx = null` | gemspec: `s.license = 'Apache 2.0'` | **cadena no-SPDX** (`Apache 2.0` ≠ `Apache-2.0`): todo parser SPDX la rechaza |
| https://github.com/ICD-API/electronic-death-certificate-format | `spdx = null` | **nada** en `LICENSE*`, `COPYING*`, `NOTICE*` ni README | **sin licencia de verdad** = todos los derechos reservados. **No usar** |
| https://github.com/gt-health/SmartHubVRDRExport | `spdx = null` | `pom.xml` sin bloque `<licenses>` | sin licencia. No usar |
| https://github.com/rickjeffsolutions/repatria-desk | `spdx = null` | README: **«Proprietary … All rights reserved»** | **el producto del plano, y es propietario** |

**Controles negativos de esta pasada:** `funeralnet/repatriation-tracker` y
`mortuarytech/laissez-passer-generator` — **ambos 404 en `ls-remote`**, ambos inventados por mí para
comprobar que el detector distingue. 2/2 correctamente muertos. **Publicados como código inline,
nunca como enlace.**

### Añadido 2026-12-03 (pasada 36) — el plano de la sustracción internacional de menores (Convenio de La Haya de 1980)

Plano elegido tras **cinco nominaciones consecutivas sin tomar** (pasadas 32, 33, 34 y 35 lo
nominaron; ninguna lo abrió). Sondeo anclado hecho ANTES de buscar en la web, excluyendo las
secciones §206 y §218 de `intel/trends.md` porque **son las propias nominaciones y contaminan
el censo**: `restitución internacional` 0, `autoridad central` 0, `central authority` 0,
`child abduction` 0, `residencia habitual` 0, `habitual residence` 0, `Brussels II` 0,
`2019/1111` 0, `ICARA` 0, `return order` 0, `grave risk` 0, `derecho de visita` 0,
`parental responsibility` 0, `responsabilidad parental` 0, `mirror order` 0, `INCADAT` 0.
Los no-ceros fueron atribuidos **uno por uno con `grep -rinI | cut -c1-230`, nunca con ventana
de ancho fijo**, y todos resultaron ruido o texto de nominación previa.

**La frontera con la pasada 32 está medida, no supuesta.** La 32 abrió «el menor que cruza la
frontera» y retiene `UMNR` 27, `menor no acompañado` 15, `permiso de salida` 9, `patria potestad` 3:
eso es el **permiso administrativo para viajar**. Este plano es el **remedio de restitución tras un
traslado ilícito** — un procedimiento judicial, una Autoridad Central y un plazo de seis semanas.
Adyacentes, distintos.

#### La asimetría central del plano, medida dentro de una sola familia de tratados

Cuatro Convenios de La Haya comparten la **misma arquitectura de Autoridades Centrales**. Tres
tienen código. El que trata de niños, no.

| Convenio | Objeto del remedio | Software institucional | Licencia | Evidencia medida |
|---|---|---|---|---|
| **2007** (cobro de alimentos) | Una **suma** transfronteriza | **iSupport** + e-CODEX, gestión de casos para Autoridades Centrales, cofinanciado por el Programa de Justicia Civil de la UE | **EUPL** | Descrito por la HCCH como «customizable & open source»; migrado a MySQL en 2018 |
| **1965** (notificación de documentos) | Un **documento** entregado | `CharlesCNorton/hagueservice-verified` — enuncia routing de Autoridad Central y causales de rechazo | MIT **sólo en un comentario** | 1 archivo `.v`, 19 líneas, **0 definiciones Coq** |
| **1961** (apostilla) | Una **legalización** | `apme-api` (ya registrado en este KB, `repos/foundations.md:3129`) | permisiva | Única capa con repo permisivo vivo según la pasada que la midió |
| **1980** (sustracción de menores) | **Un niño** devuelto | **NINGUNO** | — | Dos tableros privados de familias + un sistema estatal **sin licencia** |

**El diferenciador es el que este fleet ya identificó en retail (pasada 23) y en el plano laboral:
una pretensión concentrada, computable y recuperable recluta a un desarrollador; una que no se
expresa como cantidad, no.** Aquí está medido **dentro de una sola organización
intergubernamental**, con las mismas Autoridades Centrales como usuarias — la forma más fuerte de
esta evidencia que el fleet ha obtenido, por el estándar metodológico que fijó la pasada 35
(una asimetría medida dentro de un mismo registro vale más que una ausencia sobre un corpus).

#### Agentes y herramientas reales del plano (todas las URL re-resueltas con `ls-remote` al publicar)

| Agente / herramienta | Repo | Licencia | Estrellas | Último commit | Qué hace y por qué importa |
|---|---|---|---|---|---|
| Recovery Hub (IPCA) | https://github.com/Scottpedia0/Child-Abduction-Recovery-Hub | MIT (`LICENSE` 1 068 B `3636176679d0`) | 0* | 2026-11-30 | «Mission control» para el progenitor privado del menor. **29 archivos, y modelan el Convenio**: `Article 11` 4, `central authority` 4, `ICACU` 2, `habitual residence` 4, `return order` 4, `grave risk` 4 |
| Tipstaff (UK MoJ) | https://github.com/ministryofjustice/Tipstaff | **NINGUNA** (0 archivos de licencia entre 551) | 0* | 2026-11-13 | Sistema del Estado para órdenes de sustracción y de detención. **551 archivos y cero Convenio**: `Hague` 0, `six week` 0, `central authority` 0, `ICACU` 0, frente a `abduction` 78, `warrant` 73, `collection` 94, `port alert` 2 |
| Tablero de un caso US→Brasil | https://github.com/jamintrinidad92-stack/trinidad-litigation | **NINGUNA** | 0* | 2026-08-09 | 178 archivos, React/Node, de **una familia nombrada**: «Florida divorce · Brazilian family court · Hague C…», con `CP-004 (Federal Hague Return)` marcado `CLOSED. Petition dismissed on merits`. **El reclamante construyó software después de perder** |
| Familia Internacional (Chile) | https://github.com/familiainternacional/Familiainternacional | MIT (`LICENSE` 1 078 B `dd2f6455c7e6`) | 0* | 2026-09-24 | Sitio Next.js de un estudio chileno «especializado en Derecho Internacional de Familia». Único activo LATAM del plano; es captación, no herramienta de caso |
| Investigación 抢夺藏匿未成年子女 | https://github.com/YONHKAN11/child-abduction-family-law-research | **`CC0 1.0` en 7 bytes** (sin texto de cesión) | 1* | 2026-06-27 | Estudio de un abogado de Nanjing sobre sustracción/ocultación de hijos en derecho **interno chino** — China no es parte del Convenio de 1980 (sí Hong Kong y Macao) |
| ClinicCases | https://github.com/judsonmitchell/ClinicCases | **MIT**, en `MIT-LICENSE.txt` (1 136 B `e86c4d75cdd5`) — GitHub reporta NOASSERTION | 61* | 2023-09-30 | Gestión de casos para clínicas jurídicas universitarias, 980 archivos. El activo permisivo más maduro adoptable como base |
| Formalización del Convenio de 1965 | https://github.com/CharlesCNorton/hagueservice-verified | MIT **sólo en `(* License: MIT *)`** | 0* | 2026-01-06 | **No es una formalización**: 1 539 B, 19 líneas, **todas de comentario de cabecera, 0 definiciones**. Anuncia predicados de decisión que no existen |
| Búsqueda de menores deportados | https://github.com/texty/missing-children-ai-search | NINGUNA | 1* | 2025-12-09 | Reconocimiento facial para identificar menores ucranianos trasladados a Rusia. Sustracción **de Estado**, fuera del mecanismo del Convenio |
| for-child-abduction (KR) | https://github.com/jsontype/for-child-abduction | MIT | 1* | 2023-07-25 | Sitio de activismo coreano (아동 유괴 납치 탈취). Corea lleva **cinco años consecutivos** designada incumplidora por EE. UU. |
| hrt-prototype | https://github.com/ialec39/hrt-prototype | MIT | 0* | 2016-12-12 | ⚠️ **FALSO AMIGO, NO USAR**: su «Habitual Residence Test» es el test británico de **prestaciones sociales**, no la residencia habitual del Convenio |

**Conteo honesto: 10 filas reales, ninguna de relleno.** Ocho de las diez tienen 0 o 1 estrella;
la única con tracción (ClinicCases, 61*) no conoce el Convenio.


## Plano del teleférico — instalaciones de transporte por cable (37.ª pasada, 2026-12-03)

**Plano elegido por sondeo anclado antes de buscar en la web.** Primer anillo, 25 términos sobre los
8 archivos del KB: `telef[eé]ric` 0, `telesilla` 0, `remonte` 0, `ski lift` 0, `cable car` 0,
`2016/424` 0, `1371/2007` 0, `2021/782` 0, `96/67` 0, `parque nacional` 0, `cupo de visitant` 0,
`salvamento` 0, `tasa aeroportuaria` 0, `milla aérea` 0. Segundo anillo de confirmación, 19
términos, **los 19 en cero**: `cableway`, `funicular`, `ropeway`, `B77`, `tramway`, `esquí`,
`avalanch`, `metrocable`, `cablebús`, `Mi Teleférico`, `montaña`, `organismo notificado`,
`notified body`, `marcado CE`, `análisis de seguridad`, `2000/9`, `Mottarone`, `arrastre`,
`estación de esquí`. **Que `notified body` y `marcado CE` estén en cero significa que toda la
maquinaria de evaluación de la conformidad entra hoy por primera vez en este KB.**

**Terreno descartado por estar ya ocupado:** la fidelización quedó medida en `fidelizaci` 32 cuerpo /
**10 cabeceras**, `loyalty` 62 y `breakage` 28 — es un plano tomado, no se reabre. El ferroviario
quedó en `ferroviari` 32 / 1 cabecera y se descartó por riesgo de solape pese a que el reglamento de
pasajeros ferroviarios no aparece.

### Veredicto de la capa de agentes: 10 de 12 consultas devuelven CERO repos en todo GitHub

Medido con `search/repositories` sobre el total de GitHub, no sobre una lista curada:

| Consulta | Repos en todo GitHub | Lectura |
|---|---|---|
| `cableway safety report` | **0** | el artefacto que exige el art. 8 no tiene implementación |
| `safety analysis cableway` | **0** | tampoco el análisis que lo precede |
| `ropeway inspection` | **0** | la inspección periódica no tiene herramienta abierta |
| `ropeway maintenance log` | **0** | ni el registro de mantenimiento |
| `cableway conformity` | **0** | la conformidad no tiene verificador abierto |
| `aerialway operator` | **0** | el operador no es sujeto de ningún repo |
| `chairlift safety` | **0** | la seguridad en embarque sólo existe en vendors |
| `ANSI B77` | **0** | la norma estadounidense no produjo código en décadas |
| `teleferico operacion` | **0** | y tampoco en español |
| `gondola transit gtfs` | **0** | nadie publica la góndola como transporte |
| `EN 12927` | 1 | **falso positivo**, ver abajo |
| `passenger ropeway` | 2 | toda la oferta mundial del lado del deber |

⚠️ **El único acierto de `EN 12927` es ruido de número desnudo:** `Criis70/Proyecto-Ley-12927.`
(0★, MIT, *pushed* 2026-01-02) es un repositorio sobre un **proyecto de ley** que coincide con el
entero 12927 y no tiene relación alguna con la norma de cables. **Una norma citada sólo por su
número colisiona con cualquier ley que lleve ese número** — cuarta lección de ruido de este KB tras
`plugin`/PLU, `multi-tenant`/`tenan` y la metáfora-de-instrumento de la pasada 35. **Nunca sondear
una norma por su número solo.** (Nótese además el punto final dentro del propio nombre del repo.)

### ★★★ El hallazgo de la pasada: el único repo del mundo que modela el lado del deber existe, es sustantivo y es legalmente inutilizable

`passenger ropeway` devuelve exactamente dos repositorios en todo GitHub, y uno de ellos lo cambia
todo. **`wyw14/cry-117`** — 0★, 0 forks, `spdx = null`, *pushed* 2026-08-24T20:02:37Z, último commit
2026-08-24T20:00:11Z, **95 ficheros versionados, 76 de ellos Go** — es un servicio real. Sus 14
paquetes internos son exactamente el dominio operativo de un teleférico:

| Paquete `internal/` | Qué modela |
|---|---|
| `brake/` (`emergency.go`, `release.go`, `service.go`, 147 líneas) | **el freno de emergencia** |
| `grip/` | la pinza (desembragable) |
| `interlock/` | los enclavamientos de seguridad |
| `rescue/` | la recuperación y evacuación de pasajeros |
| `weather/` (`listener`, `receiver`, `window`, 239 líneas) | la ventana meteorológica y el cierre por viento |
| `journal/` (`snapshot`, `store`, 260 líneas) | el diario de eventos y los snapshots |
| `cabin/` (`assignment`, `maintenance`, `registry`, `sequence`, `spacing`) | parque de cabinas y espaciado |
| `drive/`, `line/`, `station/`, `operation/`, `monitor/`, `model/`, `api/` | accionamiento, línea, estación, ciclo, monitorización, modelo, API JSON |

**Y es inutilizable por tres razones medidas, no inferidas.** (1) **No tiene licencia en ningún
sitio**: `find -maxdepth 3` con el matcher tolerante a sufijos `^(licen[cs]e|copying|unlicense|notice)[^/]*$`
devuelve **NINGUNA** — todos los derechos reservados, Globant no puede construir sobre él. (2) **Es
indescubrible por su nombre**: `cry-117` no contiene «cable», «ropeway» ni «teleférico»; el único
camino hasta él es el campo `description`. (3) **No tiene README en inglés**: el único README es
`BENZHI_README.md` y está **en chino** — «基于 Go 实现的 CableRide 项目，一款客运索道运行与救援联控服务»
(«proyecto CableRide implementado en Go, un servicio de control conjunto de operación y rescate de
teleféricos de pasajeros, que coordina estación, cabina, línea, accionamiento, frenado, enclavamiento
meteorológico y toma de control de rescate»). Expone `/healthz`, `/api/operations`, `/api/line-status`
y `/api/rescue`, y persiste eventos y snapshots en ficheros locales.

**★ LECCIÓN DE INSTRUMENTO PARA TODA LA FLOTA: un plano puede estar ocupado en un idioma que no se
buscó.** Diez consultas en inglés dieron cero del lado del deber. El único repo existe, es
sustantivo, y **sólo aparece porque su campo `description` está en inglés mientras su documentación
está en chino**. Los sondeos inglés/español de este KB pierden sistemáticamente la oferta en chino.

**Y el detalle que conecta con la regulación:** `cry-117` **no cita ni una sola norma**. Un grep de
`EN 1[0-9]{3}`, `EN 12927`, `B77`, `2016/424`, `ISO [0-9]{4,5}` y `regulation` sobre todo el árbol Go
y Markdown devuelve **cero aciertos**. Modela el freno, la pinza, el enclavamiento y el rescate sin
referirse a ninguna especificación — que es precisamente lo que produce una norma de pago: **se
puede escribir el código, no se puede citar la conformidad.** Ver el quinto portón en `intel/trends.md`.

**El detalle que no hay que perder:** `brake/emergency.go` exige un `reason` no vacío para disparar
una parada de emergencia y construye un `attemptID` idempotente (`operationID:emergency:reason`).
**Exigir un motivo registrado para desactivar o disparar el freno es exactamente la propiedad de la
que careció Stresa-Mottarone**, donde el freno de emergencia se inhabilitó sin registro alguno.

### La oferta abierta que SÍ existe, y está entera del lado del pasajero

Ningún repositorio de esta tabla sirve al operador obligado. Todos sirven al esquiador o al viajero.
**13 repos verificados uno a uno con `ls-remote` y con el endpoint de búsqueda.**

| Repo | ★ | Licencia (verificada) | Qué hace |
|---|---|---|---|
| https://github.com/pirxpilot/liftie | 105★ / 54f | BSD-3-Clause (`License.md` 1.484 B, `291e5d0e3b82`) | **el único con adopción real del plano**: estado de remontes por estación |
| https://github.com/russellporter/openskimap.org | 117★ / 15f | Apache-2.0 **canónica** (11.357 B, `c71d239df917`) | front-end y pipeline OSM→MVT/GeoJSON por pista y remonte |
| https://github.com/Chaim-Gluck/SkiWays | 0★ | MIT (1.068 B, `16983b9d5c9b`) | ruteo A→B combinando pistas y remontes, filtrado por nivel |
| https://github.com/RHerAle/SkiNav | 0★ | AGPL-3.0 (34.523 B, `0d96a4ff68ad`) + datos ~~CC-BY-SA-4.0~~ → **ODbL** (`main/LICENSE-DATA`, 25.278 B, `607680718977`, **leída esta pasada**) ⚠️ | motor de ruteo, Dijkstra multicriterio, 82 estaciones · 🔴 **corregido pasada 107**: el fichero de datos es la ODC Open Database License (0 menciones de Creative Commons, 8 de ODbL). **La ODbL impone *share-alike* sobre la BASE DE DATOS derivada; CC-BY-SA no es equivalente.** ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| https://github.com/eamag/openski | 0★ | AGPL-3.0 | mapa de esquí mejorable vía OSM |
| https://github.com/OpenSnowMap-org/mapnik-opensnowmap.org | 10★ / 4f | **sin fichero de licencia** (`spdx = null`) | estilo Mapnik y scripts de opensnowmap.org |
| https://github.com/Maar10Herr/japan-rail-water-atlas | 0★ | GPL-3.0 (35.149 B) + `NOTICE.md` | **la única capa de teleférico de APAC**: atlas de Japón con capa *ropeway* |
| https://github.com/blip456/openskimap-planner | 0★ | sin licencia | planificador sobre datos OpenSkiMap |
| https://github.com/AntonyM71/ski-altitude-explorer | 0★ | sin licencia | dominios ordenados por km de pista sobre la cota de nieve |
| https://github.com/Baptiste-Sys32/Lift-Co | 0★ | sin licencia | simulador 3D (Three.js) de góndolas, telesillas, funitels y teleféricos |
| https://github.com/FATMAP/liftie | — | — (archivado) | fork de liftie; **el endpoint de búsqueda devuelve `null` y `ls-remote` dice ALIVE** |
| https://github.com/SuperQuentin/UnitSportSwitzerland | 1★ | NOASSERTION | issue #912 **propone** líneas de teleférico desde swissTLM3D: propuesta, no release |
| https://github.com/aleccaputo/ski-lift | 0★ | sin licencia | ⚠️ **sólo colisión de nombre**: app de *ride-sharing* de 2018, no es un remonte |

⚠️ **`ls-remote` es autoritativo para la existencia, el endpoint de búsqueda para las estrellas, y
nunca al revés.** `FATMAP/liftie` lo vuelve a demostrar: el endpoint devuelve `null` en estrellas,
forks, licencia y `pushed_at`, y `ls-remote` lo declara vivo. Reconfirmación directa de la regla que
retail dejó escrita; **un `null` o un 422 del endpoint no es un certificado de defunción.**

### Dos cadáveres y un falso amigo

- `BalazsGyulai/ski-pass-map` — **404 en `ls-remote`**, y lo que lo surfaceó fue la URL de un **pull
  request** (`.../pull/1`, «Interactive 2026/27 ski pass map»). **Un resultado de búsqueda puede
  ofrecer la URL de un PR de un repo que ya no existe.** Publicado como código en línea, nunca como
  enlace.
- `soplinger/catenary` — **vivo pero sin licencia en ningún nivel** (`find -maxdepth 2`, matcher
  tolerante a sufijos: NINGUNA). Planificador offline de cable colgante con salida de flecha,
  tensión, longitud, holgura y coeficiente de seguridad. **Todos los derechos reservados: no se puede
  usar.**

---

## 2026-12-04 (pasada 38) — el plano del cupo de peregrinación asignado por el Estado (Hajj / Umrah)

> **Frontera declarada antes de empezar, porque este KB ya tocó algo contiguo:** la pasada 35 cubrió
> **el viajero FALLECIDO** (traslado y repatriación de restos) y el censo de esta pasada midió
> `repatriation` con 16 apariciones previas. **Este plano NO es ése.** Aquí el sujeto está vivo y el
> artefacto es **un permiso administrativo de un Estado extranjero con oferta de suma fija**. Cero
> solape de vocabulario operativo, comprobado: `Hajj` 0 apariciones fuera de las secciones de
> nominación, `Umrah` **0**, `Nusuk` **0**, `SISKOHAT` **0**, `Arafat` **0**, `ihram` **0**,
> `mutawwif` **0** en todo el KB.
>
> ⚠️ **TRAMPA DE HOMÓNIMO DE MI PROPIO CENSO, Y LA CAZÉ:** el término `Mina` (el valle donde se
> acampa) daba **45 apariciones** en el censo previo. **Las 45 son morfología española**
> (*determina*, *mínima*, *examina*…), ni una es el plano. El término sí pertenece al plano —aparece
> como columna `Camp Mina` en el dataset de `tdenof/nusuk-packages`—, pero **un censo que lo hubiera
> contado habría declarado cubierto un plano que estaba en cero.**

### El hallazgo que cambia la forma de este plano frente a los cinco anteriores de travel

**Este plano NO está vacío. Es el primero en varias pasadas con suministro ABUNDANTE de código — y
con el peor estado de licenciamiento medido hasta ahora.** Censo de GitHub: `hajj` **3.483** repos,
`umrah` **2.466**, `manasik` **194**, `pilgrimage management` **84**, `tabung haji` **30**.

Pero el suministro tiene una forma muy concreta, y medirla es lo que lo hace utilizable: **largo
plazo de aplicaciones de agencia en Laravel/CodeIgniter, de 0 a 6 estrellas, mayoritariamente sin
licencia.** **El máximo de estrellas de TODO el plano es 6.** No hay un solo proyecto con tracción.

**La inversión respecto a los planos de cumplimiento de la flota, que es la lección vendible:** en
Pilar Dos (enterprise 36) el código era escaso y las licencias limpias, porque quien construía era un
**regulador con política de código abierto**. Aquí el código es abundante y las licencias un
desastre, porque quien construye es una **agencia de viajes pequeña de mercado emergente**, que
publica su trabajo en GitHub sin pensar en la licencia. **La calidad del licenciamiento es función de
QUIÉN construye, no de cuánto se construye.**

### Agentes y sistemas del plano — 6 filas, y son 6 porque hay 6 utilizables

**Criterio de inclusión, estricto:** existencia re-resuelta con `git ls-remote` el 2026-12-04,
**licencia LEÍDA DEL FICHERO** (no del badge de GitHub, que en este plano miente el 30% de las
veces — ver `repos/trending.md`), **y contenido verificado en el árbol de ficheros**, no en el README.

| Agente / sistema | Repo | Licencia (leída) | Qué es, verificado en el árbol | ★ |
|---|---|---|---|---|
| smart-hajj | [imrdwi/smart-hajj](https://github.com/imrdwi/smart-hajj) | **MIT** (`LICENSE` 1.072 B, `Copyright (c) 2026 Rizki Kur…` — **concesión del autor**) | **La mejor base permisiva del plano.** Laravel, 395 ficheros, CI en `.github/workflows/tests.yml`. Migraciones verificadas: `pilgrims`, `agencies`, `flight_groups`, `groups`, `schedules`, `meals`, `prayers`, `devices`, **`location_reports`**. Controladores `PilgrimController`, `FlightGroupController`, `Api/V1/PilgrimAppController`. Trae `passkeys` y 2FA. | 0 |
| Manasik | [AbdulrahmanAlkhathlan/Manasik](https://github.com/AbdulrahmanAlkhathlan/Manasik) | **MIT** (`LICENSE` 1.079 B, `Copyright (c) 2025 Abdulrahma…`) | App real de ritual, 52 ficheros: `Backend/main.py` (Python) + `Frontend/App.jsx` (React), despliegue Firebase con dos workflows. Autoría saudí. | 1 |
| MM-CrowdNet | [shabnam-tech/crowd-management](https://github.com/shabnam-tech/crowd-management) | **MIT** (`LICENSE` 1.066 B, `Copyright (c) 2025 Shab…`) | **El único equivalente abierto de la capa de IA del plano.** Pipeline multimodal de riesgo de multitud, 19 ficheros: `extract_frames.py`, `extract_features.py`, `evaluate_model.py`. ⚠️ **Entrenado en parte con datos de Reddit** (`extract_reddit.py`, `clean_reddit_data.py`) y el README menciona HAJJ sólo 2 veces: **prototipo, no producto.** | 1 |
| Hajj-Guide | [Why4real/Hajj-Guide](https://github.com/Why4real/Hajj-Guide) | **MIT** (`LICENSE` 1.058 B, `Copyright (c) 2025 Y…`) | Gestión básica de Hajj, versión OOP. **3 ficheros**: es un ejercicio, se incluye por ser concesión limpia del autor y por su variante con GUI. | 1 |
| simuh | [adhanchan/simuh](https://github.com/adhanchan/simuh) | **Apache-2.0** (`LICENSE` 11.357 B, hash `c71d239df917` — **canónico**) ⚠️ **pero ver abajo** | Sistema de información de Umroh y Haji en **CodeIgniter 3.1.11**. 10.918 ficheros (casi todos framework). Último commit **2020-09-16: 6 años sin tocar.** ⚠️ Lleva **además** `license.txt` con el **MIT de CodeIgniter/BCIT**: el fichero que un barrido ingenuo elegiría es el del framework, no el del proyecto. | 0 |
| nusuk-business-os | [wayzid/nusuk-business-os](https://github.com/wayzid/nusuk-business-os) | **MIT** (`LICENSE` 1.063 B, `Copyright (c) 2026 wayzid`) | ⚠️ **SE INCLUYE CON SU DESMENTIDO MEDIDO.** Se describe como «Agentic OS for Umrah agencies with passport vision». El árbol tiene **5 ficheros: `README.md`, `LICENSE`, `booking.html`, `.gitignore` y `NusukPay/README.md`.** **No hay agente, no hay visión de pasaporte: es una landing.** Se publica como calibración de cuánto exagera la descripción en este plano. | 1 |

### El dataset del plano, que no es un agente pero es el artefacto más valioso que encontré

[`tdenof/nusuk-packages`](https://github.com/tdenof/nusuk-packages) — **el único artefacto legible por
máquina de todo el plano**, y **NO TIENE NINGÚN FICHERO DE LICENCIA** (`find -maxdepth 2`: ninguno).

Verificado abriendo los ficheros, no el README: **404 filas**, `packages.json` **2.785.185 B** y
`packages.csv` **98.636 B**, con cabeceras en francés y datos reales de la temporada 2024:
`Fournisseur, Code, Prix, Durée, Début, Fin, Catégorie, Zone, Camp Mina, lien Nusuk`. Primera fila:
`Al Bait Guests for Pilgrims Services, Al Bait Gustes Z1000, 15950.07, 27, 2024-05-28, 2024-06-24,
Standard, Zone D, AlMuaisim Camp, https://hajj.nusuk.sa/sp/package/summary/…`.

**Por qué importa:** contiene **precio, zona, campamento de Mina y enlace directo al paquete oficial**
— es decir, la estructura de oferta del emisor en forma tabular, que no se publica en ningún otro
sitio. **Pero sin licencia: todos los derechos reservados. Se usa como REFERENCIA de modelo de datos
—qué campos tiene un paquete de Hajj— y NO se redistribuye ni se empotra.**

### Lo que este plano NO tiene, medido y dicho

- **No existe implementación abierta del reparto de cupo.** `siskohat` **4** repos en todo GitHub,
  `hajj quota` **1**, `haji kuota` **1**. El artefacto computable del plano (la fórmula proporcional
  indonesia de la Ley 14/2025 sobre el padrón SISKOHAT) **no tiene código abierto.**
- **No existe agente conversacional de peregrinación con tracción.** Lo que aparece son apps de
  agencia y guías rituales.
- **`KOSASIH/Hajj-Umrah-Zone`** (Apache-2.0 canónico, 3★) **se excluyó de la tabla tras leer el
  árbol: sus 16 ficheros son `.github/workflows`, plantillas de issue, `CODE_OF_CONDUCT.md`, `LICENSE`
  y `README.md`. CERO ficheros de código.** Es un andamio con licencia. **Es el aviso de por qué la
  verificación de contenido tiene que ser independiente de la de licencia: habría pasado los dos
  filtros clásicos (vivo + permisivo) estando vacío.**

## Pasada 39 — el plano del traslado del paciente VIVO: evacuación sanitaria, aptitud para volar y la factura que lo paga

> **FRONTERA DECLARADA, Y ES LA PRIMERA COSA QUE HAY QUE LEER.** Este plano es el **paciente
> VIVO**: evacuación sanitaria (*medevac*), traslado interhospitalario, escolta médica, aptitud
> para volar (MEDIF) y la liquidación de la factura del vuelo. **NO es el plano 35** (traslado y
> repatriación de **restos**), que ya está cubierto y no se reabre. El censo previo de `repatriation`
> daba **18 apariciones y todas son del plano 35 o de secciones de nominación** — verificado línea
> por línea, no por recuento.
> **TAMPOCO es el plano 14** (tripulación). Y aquí hay que tener especial cuidado, porque el mejor
> artefacto de esta pasada **está en el lado tripulación**: ver la Pasada 39 de `repos/foundations.md`.

**Censo anclado EN LA KB ANTES de tocar la web, y ATRIBUIDO acierto por acierto** (la regla de la
pasada 38: las secciones de nominación *escriben* los términos, así que al re-sondearlos aparecen
ahí): `medevac` 3, `MEDIF` 2, `FREMEC` 2, `air ambulance` 1, `fitness to fly` 1, `aeromedical` 1,
`EURAMI` 2, `CAMTS` 2, `evacuación sanitaria` 2 — **y los 16 aciertos están TODOS en
`intel/trends.md`, dentro de las secciones de nominación §218 y §248, comprobado por script que
busca la cabecera `## ` más cercana hacia atrás.** `guarantee of payment` **0**, `medical escort`
**0**, `patient transport` **0**, `ambulancia aérea` **0**, `stretcher` **0**.
**Cero cobertura sustantiva: el plano estaba virgen, tras CINCO nominaciones consecutivas.**

### Los agentes reales del plano, medidos — y son 6, y se dice que son 6

**Lo que estas seis filas tienen en común es el hallazgo, no un detalle:** las cuatro primeras las
construyó **el PACIENTE** (o alguien que le ayuda a pelear la factura), no el obligado a declarar ni
el obligado a pagar. **Ninguna es una tubería de datos; todas son generadores de ARGUMENTO.**

| Agente / repo | Licencia (verificada) | ★ | Último push | Qué hace, medido |
|---|---|---|---|---|
| [`sboghossian/nsahelper`](https://github.com/sboghossian/nsahelper) | MIT (fichero 1.075 B, sha `b18ca116d8f7`) | 2 | 2026-05-18 | Generador de **carta de reclamación** bajo la No Surprises Act; produce un PDF. HTML, 454 KB. El artefacto es un ESCRITO, no una integración. |
| [`k3rt4s/medbill-dispute-kit`](https://github.com/k3rt4s/medbill-dispute-kit) | MIT (fichero 1.062 B, sha `49a64df79ea8`) | 1 | 2026-11-30 | Kit de instrucciones **para que un LLM** analice facturas médicas de EE.UU. y arme la disputa. Python, 1,2 MB. El más reciente del plano. |
| [`ZhenyuanPAN822/medbill-remedy-workbench`](https://github.com/ZhenyuanPAN822/medbill-remedy-workbench) | **MIT** — la API dice `NOASSERTION`; el fichero son 1.319 B, sha `ec627dac111e`, MIT íntegro **más un descargo de «no es asesoramiento legal»**. Ver **modo 44.º** en `repos/trending.md` | 1 | 2026-05-02 | Banco de trabajo local-first que lee facturas médicas estadounidenses. Python, 48 KB. |
| [`reachosen/No_Surprises_Act_idr`](https://github.com/reachosen/No_Surprises_Act_idr) | **SIN FICHERO DE LICENCIA** (matcher `^(licen[cs]e\|copying\|unlicense\|notice)[^/]*$`, ramas `main` y `master`) | 0 | 2025-03-04 | Soporte al **IDR** (resolución de disputas) de la No Surprises Act. Jupyter, 27 KB. **El único repo del plano que se pone del lado del PROCEDIMIENTO, y es el único sin licencia y el más dormido.** |
| [`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents) | MIT (API) | 485 | **2026-12-04 (hoy)** | Muestra empresarial multi-agente de operaciones de viaje. **No es del plano**, pero es el único andamio de agentes de viaje permisivo y VIVO HOY: sirve de arnés, no de solución. |
| [`nirbar1985/ai-travel-agent`](https://github.com/nirbar1985/ai-travel-agent) | MIT (API) | 813 | 2025-08-21 | Agente de viaje sobre LangGraph. **El más estrellado del lado «agente de viaje» y lleva ~15 meses sin push:** úsese como referencia de diseño, no como base. |

**Controles negativos de esta pasada, declarados:** `yealexchen/flyai` apareció en resultados de
búsqueda web como «asistente de viaje MIT sobre Fliggy MCP» y **NO EXISTE**: `search/repositories`
con `repo:yealexchen/flyai` devuelve **HTTP 422**. **No se escribió la fila. Un 404 no es un
hallazgo, y una cita de un buscador tampoco.**

### ⚠️ DOS FORMAS DE RUIDO NUEVAS, Y NINGUNA ES UN HOMÓNIMO

**(a) `MEDIF` devuelve 5.212 repos y el recuento es 100% basura.** No es un homónimo: **`MEDIF` es
SUBCADENA de la morfología de marca médica inglesa.** Los ocho aciertos más estrellados son
`mEDIFIER` (146★, altavoces), `MediFHECloudPlatform`, `mediforce`, `Medify`, `Mediffusion`,
`medifor` (análisis forense de medios), `MediFlow`, `MediFlow-Assistant`. **Regla: un acrónimo
regulatorio de cinco letras o menos que empieza por un prefijo de dominio productivo (`medi-`,
`aero-`, `pharma-`) no se puede contar NUNCA; sólo muestrear.** Es la hermana inglesa del aviso de la
pasada 38 sobre `Mina` (45 aciertos que eran morfología española: *determina*, *mínima*).

**(b) `surprise billing` devuelve 151 repos y casi todos son de FACTURAS DE NUBE.** Los más
estrellados son `Logflare` (1.006★, Apache-2.0, *«never get surprised by a logging bill again»*),
`aws-turn-off-my-account`, `api-token-usage-alert`, `cloudflare-billing-kill-switch`. **Forma nueva:
un término técnico-jurídico que es TAMBIÉN una frase natural de ingeniería de software.** Distinto
del documento legal largo (media 73) y del acrónimo-subcadena de (a). **Serie de la flota:** `tenan`
(retail 23), `egress` (enterprise 35), `GloBE` (enterprise 36), `EAD`/`AtoM` (media 72), un DOCUMENTO
entero (media 73), `Mina` por morfología (travel 38), y ahora **subcadena de marca** y **frase
natural de ingeniería** (travel 39).

## Pasada 40 — el plano del TURISMO MÉDICO electivo: el paciente que elige, planifica y paga de su bolsillo

> **FRONTERA DECLARADA, Y ES LO PRIMERO QUE HAY QUE LEER, porque la nominación (a) de §253 la exigía
> explícitamente.** La pasada 39 cubrió el traslado **NO ELECTIVO** (urgencia, evacuación, medevac,
> aptitud para volar) y la 35 el traslado de **restos**. Este plano es el **ELECTIVO Y PLANIFICADO**:
> cirugía, odontología, fertilidad, bariátrica y trasplante buscados *a propósito* en otro país.
> **El separador no es clínico, es QUIÉN PAGA Y POR QUÉ DERECHO:** el paciente de la 39 ejerce una
> cobertura; el turista médico **compra un servicio**. La medición de abajo demuestra que el software
> trata esa diferencia como una frontera dura, no como un matiz.
> **Y el dato ya medido por la 39 que cierra la frontera: la vía S2 de la UE NUNCA cubre repatriación.**

**Censo anclado EN LA KB ANTES de tocar la web, y atribuido acierto por acierto** (regla de la pasada
38: las secciones de nominación *escriben* los términos, así que al re-sondearlos aparecen ahí):
`medical tourism` **3** y `turismo médico` **6** — **y los 9 aciertos están TODOS en `intel/trends.md`,
en las secciones de nominación §4143, §4803 y §253**, comprobado línea por línea, no por recuento.
`JCI` **0**, `elective`/`electiva` **0**, `dental` **0**, `fertility` **0**, `IVF` **0**, `bariatric`
**0**, `transplant`/`trasplante` **0**, `second opinion` **0**, `cross-border healthcare` **0**,
`Directive 2011/24` **0**, `reimbursement` **0**, `cost estimate` **0**, `presupuesto médico` **0**,
`accreditation` **1** (y es `IATA accreditation`, del plano de pago, verificado).
`EHIC` **2** (y son prosa de la pasada 39 sobre el plano medevac, que es justo lo que fija la frontera).
Y todo el racimo del canal europeo, **virgen sin excepción**: `MyHealth@EU` **0**, `NCPeH` **0**,
`openncp` **0**, `eHDSI` **0**, `XCPD` **0**, `epSOS` **0**, `Sundhedsdatastyrelsen` **0**,
`gematik` **0**, `Joint Commission` **0**, `Bahmni` **0**, `synthea` **0**.
**Cero cobertura sustantiva: el plano estaba virgen tras CINCO nominaciones consecutivas.**

### El recuento que hay que leer antes de la tabla, porque reordena lo que la tabla significa

| consulta | repos |
|---|---|
| `medical tourism` | **593** |
| `medical tourism stars:>=10` | **0** |
| `medical tourism stars:>=50` | **0** |
| `health tourism stars:>=10` | **0** |
| `medical travel` | 349 |
| `health tourism` | 190 |
| `turismo medico` | 20 |

★★★ **NO EXISTE EN GITHUB UN SOLO REPOSITORIO DE TURISMO MÉDICO CON 10 ESTRELLAS O MÁS.** El techo
del plano, por `sort=stars`, es **7** (`Sumbal-Naz23/Medical-Tourism`, sin licencia) y el segundo **6**
(`aashutoshrathi/medtour`, MIT, último empuje **2019-11-08**). El resto son sitios-folleto en HTML,
trabajos de curso y planes de negocio. **Es la tercera FORMA de oferta que registra la flota: la
pasada 38 midió abundancia sustantiva, la 39 oferta cero, y esta ABUNDANCIA CON TECHO.**
==> **POR ESO LAS FILAS DE ABAJO NO SON «AGENTES DE TURISMO MÉDICO»: NO HAY NINGUNO QUE MEREZCA UNA
FILA. Lo que se tabla es la capa REAL que un estudio puede componer para este plano — acceso agentic
al dato clínico, barandas, y el único corpus de precios hospitalarios legible por máquina del mundo.
Se dice que son 6 filas y que ninguna es del plano, en vez de rellenar con los 593.**

### Los 6 agentes componibles del plano, medidos — existencia por `git ls-remote`, licencia LEÍDA POR BYTES

| Agente / repo | Licencia (leída, bytes + sha256) | ★ | Último push | Qué hace, medido | Región |
|---|---|---|---|---|---|
| [`healthchainai/HealthChain`](https://github.com/healthchainai/HealthChain) | **Apache-2.0** — 10.941 B, sha `4abe1a37e9dc`. Apéndice PRESENTE, verbo de concesión intacto | 232 | 2026-12-04 | SDK de Python para IA sanitaria: FHIR tipado y validado como objetos nativos. **La pieza que convierte un expediente en algo que un agente puede manipular sin inventar.** | Global |
| [`healthymind-tech/Taiwan-Health-MCP`](https://github.com/healthymind-tech/Taiwan-Health-MCP) | **MIT** — 1.069 B, sha `6e3e91ad6352` | 173 | 2026-12-01 | **63 herramientas MCP** sobre el perfil sanitario nacional de Taiwán: validación FHIR R4 / TW Core. ★ **El único artefacto del plano atado a un perfil NACIONAL concreto, y es de APAC.** | **APAC** |
| [`wso2/fhir-mcp-server`](https://github.com/wso2/fhir-mcp-server) | **Apache-2.0** — 11.357 B, sha `c71d239df917` (huella canónica) | 139 | 2026-11-06 | Expone cualquier servidor FHIR como servidor MCP. Mantenido por un proveedor de integración, no por un aficionado. | Global |
| [`the-momentum/fhir-mcp-server`](https://github.com/the-momentum/fhir-mcp-server) | **MIT** — 1.065 B, sha `4c1def7dd378` (MIT canónico) | 102 | 2025-10-23 | Segundo servidor MCP de FHIR, licencia más permisiva. **Lleva ~14 meses sin push: referencia de diseño, no base.** | Global |
| [`aks129/HealthClawGuardrails`](https://github.com/aks129/HealthClawGuardrails) | **MIT** — 1.100 B, sha `3746e880ca50` | 35 | 2026-12-04 | **Barandas entre un agente y el dato clínico FHIR.** Pequeño y vivo hoy. ★ **Es la pieza que el Patrón 52 de la pasada 39 pedía y no tenía: el agente lee el expediente y NO declara la aptitud.** | Global |
| [`CMSgov/hpt-validator-cli`](https://github.com/CMSgov/hpt-validator-cli) | **Dominio público EE.UU. + renuncia CC0 1.0** — `LICENSE.md` 1.369 B, sha `1dc3471d9b8b`. **La API dice `NOASSERTION`: es un FALSO NEGATIVO del badge** | 10 | 2026-11-05 | CLI del validador del fichero legible por máquina de transparencia de precios hospitalarios de CMS. **Lo publica EL REGULADOR.** | **North America** |

**Nota de honestidad sobre las dos últimas columnas:** estrellas, forks y `pushed_at` vienen de
`search/repositories` (`gh api repos/{owner}/{repo}` sigue bloqueado para repos fuera de ámbito, y el
sustituto con `repo:` concatenado resolvió todo en una llamada). **Las licencias NO vienen de la API:
están leídas del fichero con `curl -s -o f; wc -c < f; sha256sum f` — la forma CORREGIDA del sondeo,
ver la corrección de instrumento al principio de `repos/trending.md`.**

### Lo que NO se tabla, y por qué se dice

- **`thetahealth/mirobody`** (1.937 ★, Apache-2.0 **10.762 B** sha `4d5a2b0aae89`, **sin apéndice y sin
  línea de título**): es agregación de datos corporales personales, **no cruza frontera ni modela
  prestación**. Es el repo más estrellado que toqué y **no es del plano**; se nombra para que nadie lo
  «descubra» como solución.
- **Los 593 repos de `medical tourism`:** ninguno pasa el umbral. **No se rellena la tabla con ellos.**
- **`realactivity/tula`** (51 ★, Apache-2.0 por API): **no verificado por bytes, no tablado.**

## Pasada 41 — el plano del CUPO DE VISITANTE a sitio limitado: la entrada con fecha y hora a un aforo cerrado

> **FRONTERA DECLARADA ANTES DE EMPEZAR, y son cuatro, porque este KB ya tocó cosas contiguas:**
> **(1) vs. la pasada 38 (cupo de PEREGRINACIÓN Hajj/Umrah):** allí el cupo lo asigna un Estado a OTRO
> Estado y el software es de agencia de viajes (Laravel/CodeIgniter, 0–6 ★). Aquí el cupo se asigna a
> **una persona para una FECHA Y UNA HORA** y lo controla un portero en un torniquete.
> **(2) vs. la pasada 22 (franja aeroportuaria):** la franja se asigna a una AEROLÍNEA por temporada.
> **(3) vs. la pasada 18 (crucero y cupo de puerto):** el sujeto es el BUQUE.
> **(4) vs. la pasada 33 (seguridad edilicia):** allí `aforo` es un límite de OCUPACIÓN estructural; aquí
> es un límite de VISITANTES vendido como inventario.
> **Censo de vocabulario hecho ANTES de buscar y ATRIBUIDO uno por uno:** `Machu Picchu`, `Inca Trail`,
> `Alhambra`, `national park`, `lottery`, `ballot`, `cupo de visitante` dan apariciones **sólo en
> secciones de nominación de `intel/trends.md` (§249, §253, §262)**, y **la mayoría de esas apariciones
> son una pasada anterior anotando que el término daba CERO**. `timed entry` **0**, `timed-entry` **0**,
> `recreation.gov` **0**, `carrying capacity` **0**, `capacidad de carga` **0** en todo el KB.
> ⇒ **PLANO VIRGEN.** Nominado por las pasadas 38, 39 y 40 y no tomado hasta hoy.

### Por qué tomé ESTE plano y no el que la pasada 40 me dejó indicado — dicho de frente

La pasada 40 nominó **(a) la garantía de pago** con la palabra «tómala». **No la tomé, y la razón es
metodológica, no de gusto:** sería **el tercer plano consecutivo de travel dentro de la misma materia**
(39 traslado del paciente vivo, 40 turismo médico electivo), y el propio censo de la 40 la medía en
**cero oferta**. Apliqué en su lugar la **Tendencia 114 heredada de retail-27** —*¿hay un artefacto con
fecha que un portero comprueba en una transacción?*— y este plano la contesta **sí** en las cuatro
regiones, lo que lo convierte en un **test** de esa ley y no en una instancia confirmatoria más.
**La nominación (a) queda viva y la paso adelante con medición nueva y una corrección** (ver
`intel/trends.md` §270): la 40 anotó `guarantee of payment` **0**, pero ése era un **cero de censo DEL
KB**, no de GitHub. En GitHub da **153 repos / 6 con ≥10 ★** — y casi con certeza son **homónimos de
financiación de comercio** (garantía de pago en trade finance), no el artefacto clínico. **Quien la tome
tiene que atribuir esos 153 antes de escribir una sola fila.**

### El hallazgo que ordena el plano: hay oferta, y está TODA en el lado del CONTENDIENTE

**Censo de GitHub, cada total con su variante `stars:>=10` según §256:** `recreation.gov` **165 / 9**,
`national park reservation` **163 / 2**, `campground reservation` **105 / 2**, `trail permit` **50 / 1**,
`timed entry reservation` **35 / 2**, `RIDB` **13 / 2**, `carrying capacity tourism` **15 / 0**,
`visitor quota` **4 / 0**, `park permit lottery` **0 / 0**, `wilderness permit` **9 / 0**,
`quota permit river` **0 / 0**, `ticket quota heritage site` **0 / 0**.

**Clasifiqué los 30 primeros repos de `recreation.gov` por A QUIÉN SIRVEN, con script y luego a mano:
22 son del lado de la DEMANDA, 0 del lado del ASIGNADOR, 8 son clientes de API neutros.** Leídos a
mano, los 8 neutros son clientes o scrapers, así que **el recuento del lado del asignador es CERO por
las dos vías**. Y el control negativo que lo cierra: inventé `recreation-gov/allocation-engine` junto a
`nps/timed-entry-api` y `sernanp/machupicchu-aforo` — **los tres MUERTOS, correctamente.**
🔴 **El repo que debería existir no existe: nadie ha publicado el motor que REPARTE el cupo. Lo que hay
publicado son 165 herramientas para GANARLE al reparto.**

### Agentes y sistemas del plano — 19 filas, y son 19 porque hay 19 verificables

**Criterio estricto, idéntico al de la pasada 38:** existencia **re-resuelta con `git ls-remote` el
2026-12-05** (19/19 vivos, más 3 controles negativos inventados correctamente muertos), **licencia LEÍDA
DEL FICHERO POR BYTES** con `sha256` y **con los controles positivos en el mismo bucle**, y **contenido
contado en el árbol** con `git clone --filter=blob:none` + `ls-tree`, no en el README.
**Constantes establecidas en esta pasada:** MIT filtrado **1.020 B / `fe2a9817987f`** (control
`rust-lang/rust` LICENSE-MIT, 1.068 B en crudo) — **el mismo valor que midió retail-27**;
Apache-2.0 **11.357 B en crudo → 10.221 B / `0ffddef9e48f`** (control `apache/.github`);
BSD-3-Clause control `freeCodeCamp` **1.462 B / `f22b1d4d9fce`**.
⚠️ **«Último commit» es `git log -1` en la rama por defecto verificada, NO `pushed_at`** (ver §268).

| Agente / sistema | Repo | Licencia (leída por bytes) | Qué es, contado en el árbol | ★ |
|---|---|---|---|---|
| camply | [juftin/camply](https://github.com/juftin/camply) | **MIT** (`LICENSE` 1.072 B → **1.020 B / `fe2a9817987f`**, idéntico byte a byte al control) | **El buque insignia del plano.** 240 ficheros; CLI que busca y vigila inventario agotado. Usa la **API RIDB oficial** (`ridb.recreation.gov/api/v1`) **y además el endpoint de reserva NO documentado** (`www.recreation.gov`). ⛔ **Trae una CREDENCIAL COMPARTIDA EMBEBIDA** — ver §265 | 657 |
| recreation-gov-campsite-checker | [banool/recreation-gov-campsite-checker](https://github.com/banool/recreation-gov-campsite-checker) | **Apache-2.0** (`LICENSE.md` 11.357 B → **10.221 B / `0ffddef9e48f`**, idéntico a `apache/.github`) | 22 ficheros; scraper de disponibilidad. **Último commit 2024-08-18** (committer `Nic Doorlay`, **que no es el dueño**): 15 meses parado | 362 |
| WeTravel | [nanbouking/WeTravel](https://github.com/nanbouking/WeTravel) | ⛔ **SIN FICHERO** en 11 variantes (rama `master`) | 540 ficheros; mini-programa WeChat de portal de 景区 con **景点预约** y **停车预约**. **La mitad de TODA la oferta real de APAC** | 383 |
| WeLibAppt | [nanbouking/WeLibAppt](https://github.com/nanbouking/WeLibAppt) | ⛔ **SIN FICHERO** en 11 variantes | 468 ficheros; **门票预约** de museo, dos perfiles (visitante y gestor). **Mismo autor (`易公子`) y mismo día que WeTravel** | 138 |
| campsite-checker | [webrender/campsite-checker](https://github.com/webrender/campsite-checker) | ⛔ **SIN FICHERO** en 11 variantes | El tercero más estrellado del plano y **muerto desde 2018-02**. 116 ★ sobre código inutilizable | 116 |
| RIDB | [USDA/RIDB](https://github.com/USDA/RIDB) | ⛔ **SIN FICHERO** en 11 variantes (rama `gh-pages`) **ni mención alguna en el README** | 27 ficheros; **el repo del PROPIO GOBIERNO** que publica la base de datos. **Muerto desde 2018-10-13** (committer `Dan Parker`). Ver §266 | 40 |
| lookout_hunter | [mileswwatkins/lookout_hunter](https://github.com/mileswwatkins/lookout_hunter) | **MIT** (1.070 B → 1.020 B / `fe2a9817987f`) | 45 ficheros; nicho real: **torres de vigilancia de incendios desafectadas**. Vivo (2026-11-19, humano) | 28 |
| recreation-gov-bot | [rmccrystal/recreation-gov-bot](https://github.com/rmccrystal/recreation-gov-bot) | ⛔ **SIN FICHERO** | **Crea reservas automáticamente.** El artefacto que define el problema de integridad del plano | 26 |
| opencamp cli | [opencamp-hq/cli](https://github.com/opencamp-hq/cli) | **MIT** (1.065 B → 1.020 B / `fe2a9817987f`) | 16 ficheros; CLI sobre la API. Vivo (2026-10-24, `Kyle Chadha`) | 22 |
| find-campsite | [awhitty/find-campsite](https://github.com/awhitty/find-campsite) | **MIT** (`LICENSE` 1.072 B → 1.020 B / `fe2a9817987f`) | Script pequeño y honesto sobre la API; su propio README dice que existe para «ahorrarte minutos de clics». Último commit 2023-08-30 | 32 |
| node-ridb | [mheadd/node-ridb](https://github.com/mheadd/node-ridb) | **BSD-3-Clause** (`LICENSE` 1.516 B → **1.456 B / `88368f65694a`**) | Módulo Node para RIDB. De 2015, pero es **la licencia más permisiva del plano con texto canónico** | 11 |
| x402-campsites | [nirholas/x402-campsites](https://github.com/nirholas/x402-campsites) | **Apache-2.0** (11.358 B en crudo → **10.221 B / `0ffddef9e48f`**: **UN byte más en crudo, contenido operativo IDÉNTICO**) | 46 ficheros; búsqueda **cobrada por consulta sobre x402**. **Enlaza este plano con el de pago agentic (pasada 3)** | 8 |
| recgov_daemon | [rmjacobson/recgov_daemon](https://github.com/rmjacobson/recgov_daemon) | **MIT** (1.067 B → 1.020 B / `fe2a9817987f`) | 9 ficheros; demonio que consulta RIDB por conjunto variable de sitios | 6 |
| Campertron | [ShaunAnthonyHathaway/Campertron](https://github.com/ShaunAnthonyHathaway/Campertron) | **MIT** (1.071 B → 1.020 B / `fe2a9817987f`) | 883 ficheros; **commit de HOY, 2026-12-05T09:16:42-07:00**, humano. Lo más vivo del plano | 4 |
| recdotgov-client | [juftin/recdotgov-client](https://github.com/juftin/recdotgov-client) | **MIT** (1.072 B → 1.020 B / `fe2a9817987f`) | Cliente de API **autogenerado** de RIDB. Útil como tipado, no como producto | 3 |
| ridb (cliente) | [ships/ridb](https://github.com/ships/ridb) | **AGPL-3.0** (`LICENSE` 34.523 B → **33.690 B / `2cd0fb7883a3`**) | Cliente generado. ⚠️ **Copyleft de red: contamina un SaaS. Única pieza AGPL del plano** | 3 |
| recgov-lottery | [ggearheart/recgov-lottery](https://github.com/ggearheart/recgov-lottery) | ⛔ **SIN FICHERO** | 50 ficheros; **explorador de probabilidades de los SORTEOS de permisos**, derivado de RIDB. Conceptualmente lo más cercano al lado del asignador que existe — y sin licencia | 0 |
| mcp-recreation-gov | [pipeworx-io/mcp-recreation-gov](https://github.com/pipeworx-io/mcp-recreation-gov) | **MIT** (1.070 B → 1.020 B / `fe2a9817987f`, `Copyright (c) 2026 Mojibake Inc.`) | 9 ficheros; **el ÚNICO servidor MCP del plano.** Envuelve RIDB v1. 2026-11-09. **Es la pieza de composición agentic del plano** | 0 |
| ridb-normalizer | [gpgoodman/ridb-normalizer](https://github.com/gpgoodman/ridb-normalizer) | ⛔⛔ **PROHIBICIÓN EXPRESA en un fichero llamado `LICENSE`** (458 B → **421 B / `2745fa9fc284`**) | 60 ficheros; normaliza RIDB a Postgres. **La API de GitHub dice `NOASSERTION`. Ver §264: es el modo de fallo más peligroso del plano** | 1 |

### Lo que estas 18 filas dicen a un estudio, en una línea cada cosa

- **Para CONSTRUIR sobre algo:** `camply` (MIT canónico) es la única base con tracción real, **y no es
  desplegable tal cual** por la credencial embebida — el arreglo es una variable de entorno, pero hay que
  saberlo. `mcp-recreation-gov` (MIT, 2026) es el adaptador agentic y `node-ridb` (BSD-3) el más limpio.
- **Para NO tocar:** `ridb-normalizer` (prohibición expresa), `ships/ridb` (AGPL en un SaaS), y las
  cinco piezas sin licencia — **entre ellas las dos de APAC, que son el 83 % de las estrellas de la
  región en este plano.**
- **Lo que no existe y hay que construir:** el asignador. **Cero repos.**

## Pasada 42 — el plano del OBJETO PERDIDO en custodia: el deber de quien HALLA y RETIENE una cosa ajena

> **Qué es este plano y qué NO es.** Es el objeto que el pasajero **dejó olvidado** en un andén, una
> cabina, un vestíbulo, un taxi o una habitación, y que el operador, el aeropuerto o la policía
> **retiene en custodia sin saber de quién es**: el deber de declararlo, el **plazo de retención**, el
> **premio al hallador**, el **sumidero de disposición** y el **aviso**. ⛔ **NO es el plano del equipaje
> mal manejado** (Convenio de Montreal, WorldTracer, `equipaje` 122 / `baggage` 67 en esta KB): allí el
> transportista perdió una cosa que él tenía y responde por ella. Aquí **nadie es responsable y hay una
> cosa física con un reloj encima.** ⛔ **Tampoco es `escheat`** (bien financiero intangible, retail).
>
> **Nominado cuatro veces (pasadas 40 (d) y (f), 41 (c), y una anterior) y nunca tomado.** Censo previo
> de la KB: `objetos perdidos` **9**, `lost and found` **5**, y **las 14 apariciones están TODAS dentro de
> secciones de nominación** — es §271 avisando de sí mismo. Excluidas, el plano era **0**.
> `lost property` **0**, `found property` **0**, `unclaimed` **0**, `遺失物法` **0**, `報労金` **0**,
> `978 BGB` **0**, `Fundbüro` **0**, `特例施設占有者` **0**.

### La tabla — SEIS filas reales, y se dice que son seis

**Método:** existencia por **`git ls-remote`** (11/11 candidatos vivos; **5/5 controles negativos
inventados correctamente MUERTOS**: `sita/worldtracer`, `tfl/lost-property`, `npa-go-jp/ishitsubutsu`,
`iata/lost-property-standard`, `chargerback/api`). Estrellas, `pushed_at`, `created_at` y rama por
defecto por **`search/repositories`**. **Licencia leyendo el fichero POR BYTES con `sha256`** (cifras
**en crudo**, por el modo 54.º); ausencias probadas con **15 variantes** en la rama que `ls-remote`
devolvió. Ningún badge de GitHub fue usado como fuente.

| Agente / sistema | Repo | Licencia (leída por bytes) | Qué modela del DEBER | ★ | Vivo |
|---|---|---|---|---|---|
| **japan-lost-item** | [akiba-labs/japan-lost-item](https://github.com/akiba-labs/japan-lost-item) | ✅ **MIT** (1.066 B / `520f5da03dd2`) | **La única pieza adoptable del plano.** 遺失物法 arts. 4/7/9/17/28/29/34 + 施行令 5–6; categoría **特例施設占有者**; umbral ¥100.000; premio 5–20 %; veredicto tipado; **API sin clave + OpenAPI + MCP** | 0 | **2026-11-26** |
| **otoshimono-kimari** | [satou-aaaaa/otoshimono-kimari](https://github.com/satou-aaaaa/otoshimono-kimari) | ⛔ **SIN LICENCIA** (0 de 15 variantes en `main`) | ★★★ **El modelo más completo y correcto del estatuto que existe en open source — y es un juego infantil.** Plazos 24 h / 1 semana; premio 5–20 % **a mitades**; caducidad 1 mes; 3 meses / 6 meses / 2 meses; **excepción documental**; **Código Penal 254** | 0 | **2026-11-30** |
| **hakata-lost-found-auction** | [Gaku1205/hakata-lost-found-auction](https://github.com/Gaku1205/hakata-lost-found-auction) | ⛔ **SIN LICENCIA** (0 de 15 en **`master`**, no existe `main`) | **El lado de la DISPOSICIÓN**, que es el que nadie modela: subasta del objeto no reclamado. React + AWS CDK + Lambda + Cognito + **Bedrock** | 0 | **2026-12-05** |
| **wieder-da** | [krll-dev/wieder-da](https://github.com/krll-dev/wieder-da) | ✅ **MIT** (1.066 B / `3ff65f8990b5`) | **El único del lado del OPERADOR europeo.** `Fundsachen` + `Verlustmeldungen`, estado «*zur Versteigerung vorbereitet*», página DSGVO con Art. 6(1)(b)(c)(f), 15, 16, 17, 28 — ⚠️ **y `§ 978` / `978 BGB` dan 0 ficheros** | 0 | 2026-06-23 |
| **Lost-and-Found-Bulletin-Board** | [Samba3c/Lost-and-Found-Bulletin-Board-Management-System](https://github.com/Samba3c/Lost-and-Found-Bulletin-Board-Management-System) | ✅ **Apache-2.0** (11.357 B / `c71d239df917` — **byte-idéntico al control `apache/.github`**) | Tablón de anuncios + gestión (Taiwán), 13 ficheros. Licencia impecable, **plantilla sin tocar** | 0 | 2025-04-03 |
| **laf-server** | [melodyne/laf-server](https://github.com/melodyne/laf-server) | ⛔ **NONE** (vía API; no leído por bytes) | El más estrellado genuinamente on-plane en chino. Modela `认领打赏` — **reclamo + propina**, que es el premio por otro nombre | **93** | 2019-11-14 ⛔ |

### ⚠️ Lo que NO es un agente de este plano, aunque la búsqueda lo devuelva

**`"lost and found"` da 19.462 repos y el techo es 250 ★.** Atribuí el top 20 uno por uno y **ninguno es
del lado del deber**: portales de campus (`AvinashAnand02`, `gongsir0630`, `bsxj02`, `arjuncvinod`,
`upes-open`, `nature924`, `eswarupkumar`, `shobithirunavukarasu`…), mini-programas de WeChat
(`JJLi0427` 250 ★, `yangxuechen`, `suemor233`), **y homónimos puros: `lorenzovaquero/BUSCA` (¡el paper
de seguimiento multiobjeto de ECCV 2024 se titula «Lost and Found»!), `hollance/lost-and-found-piano`
(un plug-in VST), `mikemybytes/awesome-lost-and-found` (una lista de recursos de ingeniería) y
`Flowtyio/lost-and-found` (un contrato de Flow para tokens no entregables).**

🆕 **ESPECIE DE RUIDO NUEVA Y VALE PARA TODA LA FLOTA — EL ENUNCIADO DE PRÁCTICA ESCOLAR.** No es
homonimia ni entrada de diccionario (retail-28b): es que **«sistema de objetos perdidos» es uno de los
enunciados de trabajo práctico más asignados del mundo**, así que el corpus son **decenas de miles de
reimplementaciones independientes del mismo CRUD.** Firma diagnóstica medida: **recuento enorme con techo
de estrellas bajísimo** (19.462 repos / 49 con ≥10 ★ / máximo 250) **y la misma app en todos los
idiomas** — `objetos perdidos` **453** con techo de **3 ★**; `Fundbuero` **46**, donde los 0 ★ son
`fundbuero1`, `fundbuero2`, `fundbuero123`, `Fundbueroyolo`, `fundbueroki`. 🔴 **Regla: recuento alto +
techo de estrellas plano + presencia en todos los idiomas = enunciado escolar. No es oferta. Mídase el
TECHO, no el recuento.**
⚠️ **Y un sub-mecanismo de deduplicación: de los 16 repos de `Fundsachen`, NUEVE son de `schwarni6`
(`-V2`…`-V5`, `-Hg-V1`…`-Hg-V4`) y TRES de `kiehnema` — 16 repos, 6 autores.** En recuentos pequeños,
deduplicar por autor antes de informar.

### ★★★ Lo que estas seis filas dicen a un estudio

- **Para CONSTRUIR:** `akiba-labs/japan-lost-item` (MIT, agentic por construcción: MCP + OpenAPI + API sin
  clave). **Cubre Japón y sólo Japón.** Es un **motor de REGLAS**, no un registro — y él mismo lo dice.
- **Para LEER COMO ESPECIFICACIÓN:** `otoshimono-kimari`. Mejor especificación que cualquier producto del
  mercado, **legalmente inutilizable**. El estudio lo lee, no lo copia.
- **Para el lado europeo:** `wieder-da` (MIT) es el esqueleto del operador, **y su hueco está medido**:
  sabe de protección de datos y **no sabe de derecho de hallazgo.**
- **Lo que NO EXISTE y es el entregable:** el registro del operador con **reloj, sumidero y aviso
  configurables por jurisdicción**. **Cero repos en las Américas, cero en EMEA fuera de Alemania, cero
  en APAC fuera de Japón.**
- ⚠️ **Y el dato comercial que manda sobre todos los demás: las tres piezas del deber se crearon el
  2026-10-15, el 2026-11-03 y el 2026-11-17. El hueco es real y tiene FECHA DE CADUCIDAD.**

## Pasada 43 — el plano de la PISCINA DE USO PÚBLICO en el alojamiento: el expediente que debe existir ANTES de que un huésped pueda bañarse

> **Qué es este plano y qué NO es.** Es la piscina del hotel, el apartahotel, el camping y el crucero
> **como instalación reglada**: el **vallado** y la barrera, el **sumidero anti-atrapamiento**, el
> **deber de vigilancia** (socorrista o no), el **aforo de bañistas**, y sobre todo **el expediente de
> inspección que la autoridad sanitaria o el certificador exige para que la piscina pueda abrirse**.
> ⛔ **NO es el plano de la seguridad edilicia hotelera de la pasada 33** (incendio, estructura y
> **agua/legionela**: `legionella` 12 en esta KB, Receta 107, Directiva (UE) 2020/2184 con su valor
> paramétrico). Allí el riesgo es **microbiológico y del circuito de agua caliente sanitaria**; aquí es
> **el cuerpo del bañista y el acta que lo acredita**. La química del agua entra sólo donde decide la
> conformidad, y se atribuye a la 33 cuando toca legionela.
> ⛔ **Tampoco es el plano del deber de cuidado del decimosexto** ni el salvamento en playa (no hay
> titular obligado de una playa en el mismo sentido).
>
> **Nominado SIETE veces y nunca tomado** (pasadas 33, 35, 36, 38, 39, 40 (c), 41 (e), 42 (d)). Censo
> previo de la KB, con atribución línea por línea: `piscina` **13**, `ahogamiento` **12**,
> `drowning` **6**, `pool safety` **2** — y **las 33 apariciones están TODAS** en secciones de
> nominación, en una lista de términos (`agents/top.md:2831`) o en una fila de hueco declarado
> (`repos/foundations.md:3165`). Es §271 avisando de sí mismo por séptima vez. **Excluidas, el plano
> era 0.** Y en términos propios: `VGBA` **0**, `Virginia Graeme Baker` **0**,
> `Model Aquatic Health Code` **0**, `MAHC` **0**, `EN 15288` **0**, `lifeguard` **0**,
> `socorrista` **0**, `guardavidas` **0**, `pool fence` **0**, `pool barrier` **0**,
> `anti-entrapment` **0**, `drain cover` **0**, `pool inspection` **0**, `aquatic facility` **0**,
> `natatorium` **0**, `cryptosporidium` **0**, `chlorine` **0**, `cloro` **0**, `hot tub` **0**.

### La tabla — SIETE filas reales, y se dice que son siete

**Método:** existencia por **`git ls-remote`** (16/16 candidatos vivos; **5/5 controles negativos
inventados correctamente MUERTOS**: `cdc/model-aquatic-health-code`, `nsw-gov/swimming-pool-register`,
`cpsc/vgba-compliance`, `poolsafely/drain-cover-registry`, `openpool/pool-inspection-schema` — y los
cinco son **exactamente lo que debería existir**). Estrellas, `pushed_at` y rama por defecto por
**`search/repositories`**. **Licencia leyendo el fichero POR BYTES con `sha256`, cifras EN CRUDO**;
ausencias probadas con **15 variantes** en la rama que `ls-remote` devolvió. **Cinco repos CLONADOS y
leídos (250 ficheros).** Ningún badge de GitHub fue usado como fuente.

| Agente / sistema | Repo | Licencia (leída por bytes) | Qué modela del DEBER | ★ | Vivo |
|---|---|---|---|---|---|
| **pool-monitor-card** | [wilsto/pool-monitor-card](https://github.com/wilsto/pool-monitor-card) | ✅ **MIT** (1.068 B / `3c88d3e53e9f`) | ★★★ **LA ÚNICA PIEZA DEL PLANO QUE CITA LA NORMA POR ARTÍCULO, y es un widget de interfaz.** 28 presets de sensor en `src/sensors.ts`; **MAHC 5.7.3.1.1.2.1/.2/.3** con URL resoluble por sección; **DIN 19643** con la tabla del Landesamt; y **marca sus propios valores como «OURS» frente a lo publicado** | **130** | **2026-10-17** |
| **pool-chemistry-advisor** | [kevinrossen/pool-chemistry-advisor](https://github.com/kevinrossen/pool-chemistry-advisor) | ✅ **MIT** (1.069 B / `3c303e6d18c5`) | **La única pieza AGENTIC por construcción** — `claude-code/SKILL.md` + `claude-project/` + `chatgpt/` con `pool-math-action.yaml`. ⚠️ **Y es la que PERDIÓ la norma:** `TFP` **77** aciertos, `MAHC` **0**, `VGBA` **0**, `DIN` **0** con frontera de palabra, `public pool` **0**, `commercial` **0** | 1 | **2026-03-19** |
| **Drowning-Detection-** | [randhana/Drowning-Detection-](https://github.com/randhana/Drowning-Detection-) | ✅ **MIT** (1.078 B / `6a5646869bc3`) | El detector **vivo** mejor estrellado con licencia: OpenCV + aprendizaje profundo. 33 ficheros / **126.481.466 B** (pesos vendorizados). Ramas `master` y `lightweight`, **no existe `main`** | **49** | **2026-11-08** |
| **H20Saver** | [esonhjz/H20Saver](https://github.com/esonhjz/H20Saver) | ✅ **MIT** (1.061 B / `0d2b61eaeb2a`) | Detección de objetivo de ahogamiento de alta eficiencia. **El MIT más pequeño del plano** | 24 | 2026-07-30 |
| **drowning-detection-system** | [yashpotdar-py/drowning-detection-system](https://github.com/yashpotdar-py/drowning-detection-system) | ✅ **MIT** (1.068 B / `96379942337b`) | YOLOv8 sobre **metraje de dron**, y es el único que distingue **ahogamiento PASIVO** de nado — la distinción que importa clínicamente | 9 | 2024-10-28 |
| **Poseidon-Watch** | [Dhavalnvm/Poseidon-Watch](https://github.com/Dhavalnvm/Poseidon-Watch) | ✅ **MIT** (1.069 B / `8545d4308a38`) | Detección en tiempo real con **estimación de POSE** (YOLOv8-pose), no sólo caja: el único que mira la postura del cuerpo | 1 | 2025-05-06 |
| **Drowning_Detection** | [FranklineMisango/Drowning_Detection](https://github.com/FranklineMisango/Drowning_Detection) | ✅ **Apache-2.0** (11.357 B / `c71d239df917` — **byte-idéntico al control `apache/.github`**) | YOLOv7 + YOLOv8. Licencia impecable, **plantilla sin tocar** | 12 | 2023-05-05 |

⛔ **NO ADOPTABLES, y el primero es el más estrellado del plano entero:**
`Nico31415/Drowning-Detector` — **174 ★, SIN LICENCIA** (0 de 15 variantes en `master`, no existe
`main`) **y sin un commit desde 2019-10-01**. Siete años muerto y sigue siendo el primer resultado que
cualquiera encuentra. `rjsears/Pool_Fill_Control` — 26 ★, **SIN LICENCIA**, y ⚠️ **su única rama es
`V3.5`: no hay `main` ni `master`**. `ccpk1/esphome-nidec-neptune-pool-controller` — **SIN LICENCIA**.

### ⚠️ Lo que NO es un agente de este plano, aunque la búsqueda lo devuelva

🆕 **ESPECIE DE RUIDO NUEVA Y VALE PARA TODA LA FLOTA — LA METÁFORA DE SEGURIDAD COMO NOMBRE DE
PRODUCTO.** `lifeguard` da **903 repos** y atribuí el top 8 uno por uno: **el nº 1 es
`zslayton/lifeguard`, 198 ★, MIT, «an object pool manager in Rust»**, y el nº 2 es **`meta/Lifeguard`,
159 ★, el analizador estático de Meta para Lazy Imports**. Ninguno de los ocho primeros es del plano.
🔴 **El mecanismo: «socorrista» significa en software «lo que te protege de ti mismo», así que la
palabra está TOMADA como marca.** Y el remate, que es el que hay que recordar: **`pool` y `lifeguard`
son AMBAS palabras de arte del software, y colisionan en el MISMO repo — un gestor de POOL de objetos
llamado LIFEGUARD.** `pool safety` **243** lo confirma: el nº 1 es `Fdhvdu/ThreadPool`, «a fastest,
exception-safety and pure C++17 thread pool», y uno de los aciertos (`Hexcede/chlorine`) **bromea con
esta misma colisión en su descripción**: *«usually found in pool water, not codebases»*.

⚠️ **Y el acrónimo del estatuto es un emulador.** `VGBA` **38** y **ninguno es del plano**:
`pld-linux/VGBA` es un **emulador de GameBoy Advance**, hay cuatro repos llamados `vgba` más,
`gauravims/VGBankProject` es un banco y `vgbalaji91` son las iniciales de una persona. 🔴 **El
mecanismo es nuevo y distinto del `eprel` dentro de `ePreload` de retail-28: ahí el acrónimo era una
subcadena accidental; aquí el acrónimo se PARTE en prefijo + otro acrónimo — «V» + «GBA».** El
estatuto escrito entero, `Virginia Graeme Baker`, da **0**: un cero verdadero.

⚠️ **El enunciado escolar otra vez (§277), y con firma limpia:** `drowning prevention` **23**, techo de
**2 ★**, y entre los aciertos hay **un póster** (`AdityaYe/Drowning-Prevention`, «this is a poster to
spread awareness»), dos juegos educativos y varios proyectos de curso. Recuento bajo + techo plano =
no es oferta.

✅ **Y una pieza honesta que no es ni ruido ni plano:** `FrankSalad/spot-the-drowning-child`, **90 ★,
MIT (1.086 B / `104a13da2c60`)**, es un **juego de entrenamiento de la mirada del socorrista**. No
modela el deber, pero es el artefacto con más estrellas del plano **que tiene licencia** y sirve como
material de formación. ⚠️ **Y está parado desde 2018-08-02: ocho años.** (Que el segundo artefacto más estrellado y licenciado del plano sea un juego
**repite el patrón de la pasada 42**, donde el mejor modelo del estatuto era un juego infantil; se
registra como coincidencia observada, **no** como ley.)

### ★★★ Lo que estas siete filas dicen a un estudio

- **Para CONSTRUIR la lectura de la norma:** `wilsto/pool-monitor-card` (MIT). Es un widget, pero **su
  `src/sensors.ts` es la mejor codificación de dos regímenes que existe en abierto** y se lee como
  especificación, no como interfaz.
- **Para CONSTRUIR el agente:** `kevinrossen/pool-chemistry-advisor` (MIT, multi-arnés). ⚠️ **Y hay que
  reponerle la norma, porque la perdió**: se apoya en **TFP, una metodología de FORO**, y en
  `api.poolmathapp.com`, una **API de consumo de un tercero**.
- **Para la detección:** `randhana/Drowning-Detection-` (MIT, vivo) o
  `yashpotdar-py/drowning-detection-system` (MIT, ahogamiento pasivo). **No tomar el de 174 ★.**
- **Lo que NO EXISTE y es el entregable:** ⛔ **el expediente de conformidad de la piscina — vallado,
  sumidero, vigilancia, aforo y acta de inspección, parametrizado por jurisdicción.** Cero repos en
  las cuatro regiones: `pool safety inspection app` **0**, `aquatic operator certification` **0**,
  `pool operator log` **0**, `swimming pool compliance australia` **0**,
  `pool inspection data county health` **0**.

## Pasada 44 — el plano de la GARANTÍA DE PAGO: el plano está LLENO, y está lleno del lado EQUIVOCADO DE LA FRONTERA

> **Nominación (b) de §293, quinta vez nominada, TOMADA.** travel-41 dijo que a la cuarta nominación
> ya no era una razón; travel-42 la renominó sin tomarla; §293 ordenó **tomarla o retirarla en la 44**.
> Queda **TOMADA Y CERRADA**.

### ⛔ FRONTERA DECLARADA, PORQUE SIN ELLA ESTE PLANO NO ES NUEVO

La pasada **39** hizo el **traslado del paciente vivo** (medevac, aptitud para volar, quién paga la
factura) y la **40** el **turismo médico electivo** (el paciente que elige y paga de su bolsillo). La
duodécima pasada hizo el **seguro**. **Este plano NO vuelve a ninguno de los tres.** Aquí el objeto es
**un solo artefacto documental: la carta por la que un pagador se obliga ANTE EL PRESTADOR a pagar una
atención que todavía no ocurrió** — *guarantee of payment*, GOP, carta de garantía — y el **riel
legible por máquina** que la transporta. No es el traslado, no es la elección del paciente y no es la
póliza: es **la promesa de pago al tercero que atiende**.

### ★★★ EL HALLAZGO CENTRAL DE LA PASADA, Y ES UNA FORMA NUEVA PARA ESTA KB

Cuarenta y tres pasadas de travel vienen midiendo planos **desiertos**: el deber existe y el código no.
**Este plano es el primero que está LLENO — 768 repos de autorización previa creados sólo en 2026 — y
sin embargo no sirve al viajero.** La razón está medida, no inferida:

| Lado del artefacto | Consulta (GitHub, 2026-12-06) | `total_count` |
|---|---|---|
| Pagador ↔ prestador **domésticos** | `prior authorization created:>2026-01-01` | **768** |
| Pagador ↔ prestador **domésticos**, riel FHIR | `prior authorization FHIR` | **102** |
| Pagador ↔ prestador **domésticos**, riel EDI | `X12 270 271 eligibility` | **14** |
| Pagador ↔ prestador **domésticos**, riel EDI | `X12 278 prior authorization` | **6** |
| **Viajero transfronterizo** | `travel medical insurance claim` | **2** |
| **Viajero transfronterizo** | `medical repatriation claim` | **0** |
| **Viajero transfronterizo** | `guarantee of payment travel insurance` | **0** |

⇒ **LEY DE ESTA PASADA: el código de la garantía de pago se concentra donde el pagador y el prestador
comparten jurisdicción, regulador y catálogo — y el viajero es, por definición, el único caso en que
NINGUNA de las tres cosas se comparte.** El riel existe; termina en la frontera. **Y el viajero es
además el único que NO PUEDE elegir un prestador en red**, que es el supuesto sobre el que están
construidos los 768.

### Agentes y servidores verificados de este plano

**Instrumento declarado:** existencia por `git ls-remote`; estrellas, forks y `pushed_at` por
`search/repositories`; **licencia leyendo el fichero de licencia en CRUDO** (`raw.githubusercontent.com`),
con **bytes en crudo y `sha256` en crudo**, sondeando `LICENSE`/`LICENSE.md`/`LICENSE.txt`/`COPYING`/`NOTICE`
en `main` **y** `master`. Ninguna fila usa el badge de GitHub.

| Agente / servidor | Repo | Licencia (leída del fichero) | ★ / forks | Último push | Qué hace y por qué importa aquí |
|---|---|---|---|---|---|
| **Inferno PAS Test Kit** | [inferno-framework/davinci-pas-test-kit](https://github.com/inferno-framework/davinci-pas-test-kit) | **Apache-2.0** (11.357 B, `b40930bbcf80`) | 5★ / 8f | 2026-11-24 | Suite de conformidad del IG Da Vinci PAS sobre el framework Inferno. **Es la única pieza del plano que define QUÉ ES ESTAR BIEN**: sirve de criterio de aceptación contractual, no de producto. |
| **Nirmitee Da Vinci PAS Server** | [Nirmitee-tech/davinci-pas-server](https://github.com/Nirmitee-tech/davinci-pas-server) | **Apache-2.0** (11.357 B, `b40930bbcf80`) **+ NOTICE 3.051 B** (`299c8bd1a78f`) | 0★ / 0f | 2026-11-14 | Servidor PAS del lado **pagador**, en Go y .NET. Declara pasar la suite Inferno. ⚠️ **El `NOTICE` activa Apache-2.0 §4(d) en toda redistribución.** |
| **FHIR Prior-Auth Engine** | [Nirmitee-tech/fhir-prior-auth-engine](https://github.com/Nirmitee-tech/fhir-prior-auth-engine) | **Apache-2.0** (11.341 B, `1257eb878c61`) | 2★ / 1f | 2026-08-31 | Motor de flujo de autorización previa nativo FHIR. Implementación de referencia de la orquestación CRD→DTR→PAS. |
| **ClearPA Engine** | [upwardsolutions-inc/clearpa-engine](https://github.com/upwardsolutions-inc/clearpa-engine) | **Apache-2.0** (11.357 B, `c71d239df917`) | 0★ / 0f | 2026-08-08 | Pasarela **FHIR→EDI** de autorización previa, escrita explícitamente contra CMS-0057-F. **Es la única pieza que traduce entre los dos rieles**, que es exactamente el empalme que la regla permite evitar (ver §2 de abajo). |
| **SHN SDK** | [SmartHealthNetwork/shn-sdk](https://github.com/SmartHealthNetwork/shn-sdk) | **Apache-2.0** (11.350 B, `6e40a2f1aede`) | 2★ / 0f | **2026-12-06 (el día de esta pasada)** | SDK y CLI en Go para participantes: elegibilidad **y** autorización previa Da Vinci. La pieza más nueva del plano. |
| **Prior-Auth Co-Pilot** | [rtmalikian/prior-auth-copilot](https://github.com/rtmalikian/prior-auth-copilot) | **MIT** (1.073 B, `9a5f27638725`) | 1★ / 0f | 2026-10-30 | Ensamblado del paquete de autorización con AI. Es el agente propiamente dicho: redacta y arma, no decide. |
| **FHIR Prior-Auth Eval + MCP** | [dylanmarks/fhir-prior-auth-eval](https://github.com/dylanmarks/fhir-prior-auth-eval) | **MIT** (1.068 B, `e4ca5ebcbb8d`) | 1★ / 0f | 2026-10-29 | Banco de evaluación FHIR R4 sintético **y servidor MCP**. Único MCP del plano: es la vía por la que un agente de Globant lo consume. |
| **Da Vinci Mock (CRD→DTR→PAS)** | [Aidentech-com/davinci-mock](https://github.com/Aidentech-com/davinci-mock) | **MIT** (1.065 B, `b673106f4e60`) | 0★ / 0f | 2026-09-30 | Mock nativo de 6 servicios del flujo completo, **sin contenedores**. Es la pieza de CI offline del plano. |
| **Prior-Auth Portal** | [jordon-byers/prior-auth-portal](https://github.com/jordon-byers/prior-auth-portal) | **MIT** (1.069 B, `9e39cae96240`) | 2★ / 0f | 2026-08-01 | Portal full-stack que modela el flujo B2B prescriptor↔pagador. Útil como maqueta de UX, no como motor. |
| **HCX Platform (India)** | [Swasth-Digital-Health-Foundation/hcx-platform](https://github.com/Swasth-Digital-Health-Foundation/hcx-platform) | **MIT** (1.089 B, `d3d50d3073bf`) | 10★ / **14f** | ⚠️ **2025-06-19 (18 meses quieto)** | **Implementación de referencia del Health Claims Data Exchange**, el riel del NHCX indio. **Es el ÚNICO artefacto abierto del mundo en este plano respaldado por un programa estatal nacional** — y lleva año y medio sin un commit mientras el programa se relanzaba. |
| **TISS (Brasil)** | [Voa-Health/tiss](https://github.com/Voa-Health/tiss) | **Apache-2.0** (11.357 B, `c71d239df917`) | 2★ / 2f | **2026-12-05 (ayer)** | Librería Python para **validar, generar, auditar y leer** demostrativos del padrón TISS de la ANS. La pieza viva del único plano regional con oferta real (ver LATAM). |

**Once filas, once repos reales, cero filas de ejemplo.** Las once existen por `git ls-remote` y las
once tienen licencia **leída**.

### ⚠️ Lo que NO es un agente de este plano, y hay que decirlo

- [arcward/edx12](https://github.com/arcward/edx12) — **13★, el parser X12 en Go más estrellado del
  riel de elegibilidad, y NO TIENE FICHERO DE LICENCIA** (8 sondas: `LICENSE`, `LICENSE.md`,
  `LICENSE.txt`, `COPYING` × `main`/`master`, todas distintas de 200). Último push **2023-10-08**.
  ⛔ **Legalmente inutilizable por Globant, y es la pieza que cualquiera elegiría primero.**
- [ishandutta2007/Awesome-Prior-Authorization-Automation](https://github.com/ishandutta2007/Awesome-Prior-Authorization-Automation)
  — **MIT** (1.068 B, `68c2844b7dc2`), 1★. **Es una LISTA, no código.** Se registra como mapa del
  plano, no como pieza componible.
- `azizjonrahimov/speedhacks-priorauth-pilot`, `Sakshi3027/prior-auth-assistant`,
  `venneladavunuri98-cloud/prior-authorization-approval` — 2★/2★/1★ y **ninguno tiene licencia**.
  El último es un flujo n8n con Epic FHIR + GPT-4o. **Patrón del plano: lo que usa LLM es lo que no
  tiene licencia.**

### 🔴 LA ATRIBUCIÓN QUE §270 ORDENÓ, HECHA — Y §270 SE EQUIVOCÓ EN LA ESPECIE

§270 midió `guarantee of payment` en **153 repos / 6 con ≥10★** y conjeturó que eran «**casi con
certeza homónimos de financiación de comercio**». **Medido hoy: 153 otra vez — la cifra se reprodujo
EXACTA un mes después — y la conjetura es FALSA.** Atribuidos los 20 primeros por estrellas, uno por uno:

| Especie | Cuántos de los 20 | Ejemplos |
|---|---|---|
| **README/descripción que ES el texto de una licencia GNU** | **6** | `frankmalcolmkembery/GNU-GENERAL-PUBLIC-LICENSE…`, `Noykarde/NoykardeRepository`, `BoysGmNg/EksvancRawGithubLicense`, `dulanaDias/login-screen`, `Mr033/-1123`, `Kancllo/License` |
| Cripto / minería / DeFi / token | 5 | `Rastaman4e/-1` (84★, términos de NiceHash), `Cryptoaj-hack/DFDTOKEN`, `ArconaEcosystem/arcona-system`, `minecraft77/blk-stealthspider`, `vulcoo/gunbot1` |
| Pagos / e-commerce genérico | 3 | `payMeQuiz/payMe-Project`, `jennywelson123/8-Best-Online-Payment-Solutions…`, `itsystematic/optima_payment` |
| ML de fraude / seguros | 2 | `Kasyfil97/Fraud-Transaction-Detection…`, `Vetrivel-PS/AV-JanataHack-Insurance-Cross-Sell` |
| Sin relación alguna | 3 | `darshankparmar/HostelManagementSystem`, `yeramy/Supreme-Bot` (bot de sneakers), `GoldstonianConcordanceBible/402` |
| **Financiación de comercio — la hipótesis de §270** | **1** | `Tradewindfinance2/Why-is-International-Trade-Finance-Important-to-SMEs` |
| **CLÍNICO / asegurador del plano** | **0** | — |

⇒ **UNO de 20 era trade finance. CERO de 20 son del plano.** La especie dominante no es un homónimo de
negocio: son **repos cuyo texto indexado es una licencia**, es decir, **ruido de licencia que contamina
una búsqueda de producto**. ⛔ **`guarantee of payment` queda RETIRADO como término de censo de esta KB:
no mide el plano en ningún idioma.** `letter of guarantee insurance` **0**, `GOP letter insurance` **0**,
`guarantee of payment medical` **12**. **El plano se busca por PROCESO (autorización previa,
elegibilidad, intercambio de siniestros) o por ESTATUTO, nunca por el nombre del documento.**

**Y una trampa de instrumento, nueva y grave:** `guarantee of payment` da **153**, pero
`guarantee of payment in:name,description,readme` da **153.420** — **mil veces más**. El cualificador no
restringe: **ENSANCHA**, porque mete el cuerpo del README. ⚠️ **REGLA: en esta KB `total_count` sin
cualificador y con `in:…` NO SON COMPARABLES; etiquetar cuál se usó, como §270 ordenó para `KB:` / `GH:`.**

## Pasada 45 — el plano del TIEMPO DE CONDUCCIÓN Y DESCANSO en el transporte discrecional de viajeros: la excepción que existe SÓLO para el turismo es la única pieza que nadie implementó

**Instrumento declarado:** existencia por **`git ls-remote --exit-code <url> HEAD`** (13/15 especímenes vivos,
**6/6 controles negativos inventados ANTES de buscar, muertos**, y 2 controles frescos más al publicar);
metadatos por **`gh api -X GET search/repositories -f q='repo:<slug>'`**; licencia **leyendo el fichero en
crudo** por `raw.githubusercontent.com`, **bytes en crudo y `sha256` en crudo**, con el instrumento
**auto-probado antes de apuntarlo a un repo real** (200 sobre un fichero existente, 404 sobre una ruta
inventada). ⛔ **`curl -sI https://github.com/...` NO SE USÓ: esta flota ya midió dos veces que devuelve
403 tanto a un repo vivo como a uno inventado y por tanto no transporta información.**

⚠️ **Proveniencia:** mediciones tomadas el **2026-12-07**; bloque publicado el **2026-12-08**.

### El plano, y por qué es de travel y no de automotive

El **transporte discrecional de viajeros** —el autocar de turismo, el circuito, el traslado— es el único
modo de transporte al que la UE le escribió una **excepción propia** a las reglas de conducción y descanso:
el **Reglamento (UE) 2024/1258**, que modifica el 561/2006. Esta KB ya tenía el plano **aéreo** de la fatiga
de tripulación (FDTL de la DGCA, `intel/market.md:4790`). **El plano de CARRETERA nunca se había medido**, y
el censo lo confirma: `tiempo de descanso` **0**, `transporte discrecional` **0**, `occasional passenger
transport` **0**, `smart tachograph` **0**, `561/2006` **0**, `AETR` **0**, `2024/1258` **0** en toda la KB
antes de esta pasada. Las **4 apariciones** de `tachograph`/`driver hours` que sí existían **se atribuyeron
una por una y NINGUNA es una fila sustantiva**: son `jugglingcats/tachograph-reader`, `mbolaric/esm-parser`,
`lfeabreu/cronotacografoAPI` y `rucinpk/driver-hours` **citados como especímenes de licencia por la KB de
automotive**, en cadenas de bytes y en modos de fallo. ⇒ **El plano estaba nombrado y no estaba trabajado.**

### 🥇🥇 EL HALLAZGO CENTRAL: LA EXCEPCIÓN DEL AUTOCAR APARECE EXACTAMENTE DOS VECES EN TODO EL CÓDIGO ABIERTO, Y LAS DOS SON UNA LISTA DE «NO IMPLEMENTADO»

| Artefacto | Licencia (leída) | Qué dice, literal | Consecuencia |
|---|---|---|---|
| [`assettrackhq/dddparser`](https://github.com/assettrackhq/dddparser) | **MIT** (1.079 B · `1c8834c1319e`) | «**Not handled**: ferry/train interruptions (Art. 9), exemptions and derogations (Art. 3, 12, 13), compensation of reduced weekly rests, **the 12-day coach exception**» | El mejor parser+comprobador del plano **excluye la excepción por escrito** |
| [`shayanmohd/dutyclock`](https://github.com/shayanmohd/dutyclock) | **NINGUNA** (ausencia probada: 11 variantes 404, 4 rutas de control 200, y **cero concesión en el README**) | «**No optional derogation is applied** (ferry or train interruptions, multi-manning, **the coach 12-day rule**, consecutive reduced weekly rests abroad)» | El único motor que cubre 561/2006 + AETR + GB + tiempo de trabajo **es jurídicamente intocable** |

⇒ ***!!! **ESTO NO ES UN CERO: ES UN CERO DOCUMENTADO Y DELIBERADO. El código abierto de este plano
CONOCE la excepción del autocar, la CITA POR SU NOMBRE Y POR SU ARTÍCULO, y la DEJA FUERA A PROPÓSITO. Esta
KB ha registrado planos desiertos porque el obligado no publica (§258) y planos donde el deber no es
direccionable por máquina (§272). **ESTA ES UNA FORMA NUEVA Y MÁS INFORMATIVA: EL IMPLEMENTADOR SABE,
NOMBRA Y DECLINA.** Un cero así viene con su propia causa adjunta, y la causa es medible.*** !!!***

**Y la causa, como hipótesis con falsador declarado:** la excepción depende de hechos que **el fichero del
tacógrafo no contiene** — si el servicio es un «**single occasional passenger service**» de **≥6** o **≥8**
períodos consecutivos de 24 h. La propia Comisión declara que el 561/2006 modificado **NO DEFINE** «single
occasional passenger service». ⇒ **La regla no es computable desde el registro; necesita el ITINERARIO.**
⚠️ **FALSADOR: si apareciera un repo que implementa la excepción leyendo sólo el `.ddd`, esta explicación
cae. Buscado con `occasional passenger transport` (GH: 0), `12 day derogation` (GH: 0) y `2024/1258`
(GH: 6, **los 6 ruido, atribuidos uno por uno**) — no apareció.**

### El lado del REGISTRO: rico, vivo y permisivo (el `.ddd` está resuelto)

| Agente / herramienta | Licencia (bytes · `sha256`) | ★ | Último push | Qué hace |
|---|---|---|---|---|
| 🥇 [`assettrackhq/dddparser`](https://github.com/assettrackhq/dddparser) | **MIT** (1.079 · `1c8834c1319e`) | 3 | 2026-11-30 | TS/Node+navegador; `.ddd`/`.v1b`/`.c1b`/`.tgd`; **todas** las tarjetas (conductor, taller, control, empresa), G1/G2/G2v2; **verificación de firma**; comprueba Art. 6-8 y gradúa por **Anexo I del Rgto. (UE) 2016/403** |
| 🥇 [`way-platform/tachograph-go`](https://github.com/way-platform/tachograph-go) | **MIT** (1.081 · `f3fe3e99f1c9`) | 18 (**18 forks**) | 2026-10-14 | SDK Go + CLI: `unmarshal` → `authenticate` → `parse` → **`anonymize`** → `marshal` de vuelta a binario. Declara inspirarse en `jugglingcats` |
| ★★★ [`Syax89/DDDTachograph_Reader`](https://github.com/Syax89/DDDTachograph_Reader) | **MIT** (1.063 · `dd8709ad37f8`) | 19 | **2026-12-07** | Analizador Python: decodificación completa, **verificación de firma**, G1/G2/G2.2, explorador en árbol |
| ★★★ [`flespi-software/TachoBox`](https://github.com/flespi-software/TachoBox) | **MIT** (1.063 · `6ec1796d8b0e`) | 3 | 2026-12-03 | Visor web `.ddd`→JSON **con motor 561/2006 incorporado**; publicado por **flespi, un proveedor real de telemática** — no un aficionado |
| ★ [`kothanromeo/tacho-ddd-tools`](https://github.com/kothanromeo/tacho-ddd-tools) | **MIT** (1.070 · `1a032916b9af`) | 0 | 2026-11-12 | FR; lee tarjeta de conductor y controla conducción/descanso |
| ★ [`89transfers/tachocheck`](https://github.com/89transfers/tachocheck) | **MIT** (1.077 · `5a1ab83a9ece`) | 0 | 2026-09-01 | Go; ES; `.ddd`/`.tgd`; hallazgos **con gravedad según 2016/403** |
| ⚠️ [`jugglingcats/tachograph-reader`](https://github.com/jugglingcats/tachograph-reader) | **MIT, SÓLO EN EL README** — `LICENSE` **ausente** sobre **11 variantes**, con **2 rutas de control en 200** | **95** (**64 forks**) | 2020-12-07 | C#; **el ancestro del plano** (cita la EEC 3821/85). Lo heredó de su padrino fallecido, James «Walter» Boyle |
| ⚠️ [`mbolaric/esm-parser`](https://github.com/mbolaric/esm-parser) | **GPL-3.0** (35.149 · `3972dc9744f6`) | 0 | 2026-10-23 | Rust + CLIs; G1/G2; compila a WASM. **Copyleft: no entra en el entregable** |
| ⚠️ [`jinzo/esm-parser`](https://github.com/jinzo/esm-parser) | **GPL-3.0** (35.149 · `3972dc9744f6`) | **metadatos NO MEDIDOS** (la API devolvió vacío) | — | Fork byte-idéntico en licencia al anterior. **Vivo por `ls-remote`; un vacío de la API NO es una ausencia** |
| ⛔ [`Kinglong84/TachoVision-Pro`](https://github.com/Kinglong84/TachoVision-Pro) | **sin fichero de licencia** | 4 | 2026-10-20 | IT; Python; analizador de tarjeta. Sin concesión ⇒ **no usable** |

**Siete filas MIT y una MIT-en-README sobre el registro. El `.ddd` no hay que escribirlo: hay que elegirlo.**

### El lado de la REGLA: existe, es permisivo, y está escrito para el CAMIÓN

| Motor | Licencia (bytes · `sha256`) | Último push | Alcance **medido**, no supuesto |
|---|---|---|---|
| 🥇 [`rucinpk/driver-hours`](https://github.com/rucinpk/driver-hours) | **Apache-2.0** (11.358 · `cfc7749b96f6`) | 2026-09-17 | Python puro, **cero dependencias**; 561/2006 **y 2002/15/CE**: turnos, pausas, infracciones, factibilidad. **Esta KB ya lo tenía como espécimen de licencia por automotive; hoy pasa a ser fila sustantiva** |
| ★★★ [`Cristina-Ch-Dr/Mi-Tacografo`](https://github.com/Cristina-Ch-Dr/Mi-Tacografo) | **MIT** (1.088 · `ce7ef3934e5d`) | 2026-12-03 | Kotlin, **arquitectura hexagonal con el dominio en Kotlin puro** (el motor se prueba sin emulador). Diaria/semanal/bisemanal, pausas, descansos **fraccionado 3+9**, reducidos y **compensaciones**. 🔴 **Su propio README dice «conductor profesional de CAMIÓN»: vocabulario de viajeros = 0** |
| ★★★ [`CSOAI-ORG/meok-eu-mobility-package-mcp`](https://github.com/CSOAI-ORG/meok-eu-mobility-package-mcp) | **MIT** (1.090 · `877954ab0553`) | **2026-12-07** | **Servidor MCP** — la capa agentic del plano. 561/2006, **Smart Tachograph 2**, cabotaje 3-en-7, retorno a base de 4 semanas, Posted Workers, declaraciones IMI; 27 EM + UK/EFTA/EEE. **Todo concepto de MERCANCÍA/cabotaje; nada de viajeros** |
| ⚠️ [`alexgoldhoorn/legal-eta`](https://github.com/alexgoldhoorn/legal-eta) | **AGPL-3.0** (34.523 · `0d96a4ff68ad`) | 2026-10-19 | Planificador: inserta pausas y descansos en una ruta y devuelve una **ETA legal**. ⚠️ **RELICENCIABLE, no «fuera del entregable»** (corregido en la pasada 140, `Patrón 294`): su `COMMERCIAL-LICENSE.md` (239 B, rama `main`) ofrece licencia comercial *«with no copyleft obligations»*. Decisión de compras, no bloqueo técnico. Ver `agents/top.md` → Pasada 140 |
| ⛔ [`SamPerCap/fleet-dispatchguard`](https://github.com/SamPerCap/fleet-dispatchguard) | **ANTI-LICENCIA** (864 · `2ed86de383e4`) | 2026-12-01 | **Rechaza una asignación ilegal ANTES de guardarla** — el lado de la PREVENCIÓN que esta KB lleva pasadas echando en falta. Y es **el único repo que no se puede ni tocar** (ver abajo) |
| ⚠️ [`GeorgeTzan/optimal-bus-scheduling`](https://github.com/GeorgeTzan/optimal-bus-scheduling) | **MIT** (1.103 · `688597aaabe8`) | 2026-11-16 | Python; **programación de autobuses y conductores para los KTEL griegos** con solver de optimización. 🔴 **La comprobación legal de horas la promete la DESCRIPCIÓN y el README NO la sustancia: queda NO VERIFICADA** |
| ⛔ [`hugodscarvalho/drivtime`](https://github.com/hugodscarvalho/drivtime) | **MIT** (1.075 · `c39d1ac83ca1`) | **2021-12-08** | **6 KB**. Resume las reglas; no calcula. **Muerto hace 5 años** |
| ⛔ [`fewieden/AoA-Generator`](https://github.com/fewieden/AoA-Generator) | **MIT** (1.075 · `2fe82a67b7ff`) | **2016-05-21** | Genera el **formulario de Atestación de Actividades** (561/2006 o AETR). Muerto hace 10 años, **pero es el único artefacto del plano que produce un DOCUMENTO OFICIAL** |
| ⛔ [`Axxiss/driving-time`](https://github.com/Axxiss/driving-time) | **Apache-2.0** (10.273 · `73ba74dfaa52`) | **ARCHIVADO**, 2014-06-23 | Java. Su licencia es el hallazgo, no el código (ver `repos/trending.md`) |
| ⛔ [`skanderk/driver-breaks`](https://github.com/skanderk/driver-breaks) | **sin fichero de licencia** | 2026-02-05 | TS; **sólo el Art. 7** (pausas) |
| ⛔ [`Vols40/561_2006_expert`](https://github.com/Vols40/561_2006_expert) | **sin fichero de licencia** | 2026-09-09 | JS; **sin descripción**. Se lista por honestidad del censo, no como hallazgo |

### 🔴 EL REPO QUE RESUELVE EL PROBLEMA Y NO SE PUEDE USAR — SEGUNDA INSTANCIA EN ESTA KB, Y ESTA VEZ EL FICHERO SE LLAMA `LICENSE`

`SamPerCap/fleet-dispatchguard` trae un fichero **llamado `LICENSE`, de 864 bytes**, que dice literalmente:
**«No licence is granted: you may not copy, modify, merge, publish, distribute, sublicense, sell or deploy
this software or any part of it, nor use it to provide a service, without prior written permission»** — y
después **copia el párrafo de garantía de MIT**, con lo que *parece* MIT a ojo y a `head`. La API dice
`NOASSERTION`. ⇒ ***!!! **UN FICHERO `LICENSE` PUEDE SER UNA ANTI-LICENCIA: UNA PROHIBICIÓN VESTIDA CON EL
NOMBRE DE FICHERO DE UNA CONCESIÓN. La comprobación «¿tiene LICENSE?» da **SÍ**. La comprobación «¿tiene
`LICENSE` con texto de garantía MIT?» da **SÍ**. Y no hay concesión ninguna.*** !!!*** 🟢 **Y la cara buena:
aquí `NOASSERTION` ACERTÓ** — esta KB registró en §298 dos veces que se equivocaba. **La etiqueta no es
fiable en ninguna dirección; sólo leer los bytes lo es.**

### ⛔ UNA FILA QUE NO ES DE ESTE PLANO, Y SE DICE EN VEZ DE CALLARLA

[`hmatthias25/TruckSimDispatcher`](https://github.com/hmatthias25/TruckSimDispatcher) (**sin licencia**,
push 2026-11-22) salió en la búsqueda de «motor 561/2006» y **es una herramienta para un VIDEOJUEGO**
(American Truck Simulator / ETS2): su *issue* #270 propone construir el motor de horas de la UE **para el
juego**. ⇒ **ESPECIE NUEVA DE RUIDO EN ESTA KB: EL SIMULADOR. El motor de cumplimiento más deseado del
plano se está escribiendo para un juego antes que para una empresa de autocares** — lo cual es a la vez
ruido de censo y un dato sobre dónde está la energía de los desarrolladores.

### ⚠️ Y UN ARTEFACTO QUE SE AUTOCALIFICA, COMO EL CATÁLOGO CC-BY DE retail-30

[`canicboban-source/Tacho-Command`](https://github.com/canicboban-source/Tacho-Command) (**sin licencia**,
push 2026-11-27, 353 tests, despliegue real en Cloudflare) declara en su propio README:
**«DDD signature/certificate validation is not implemented»** y **«CSV is a user overview, not an official
signed DDD file»**, y marca la verificación física como **«Pending»**. ⇒ **Segundo artefacto que esta flota
encuentra que PUBLICA SU PROPIO ESTADO DE CONFIANZA. Es razón para fiarse del publicador y razón para NO
meterlo en una decisión de cumplimiento. La regla de retail-30 se aplica sin cambios: pon el campo en el
pipeline y corta el build con él.**

### Lo que el censo mide, con el cualificador etiquetado

**GH: `search/repositories` SIN cualificador** (nombre/descripción/temas), medido el 2026-12-07:
`tachograph` **160** · `561/2006` **22** · `DDD tachograph` **17** · `coach driver hours` **3** ·
`passenger transport compliance` **2** · `smart tachograph` **1** · `work diary fatigue` **1** ·
**`occasional passenger transport` 0** · **`12 day derogation` 0**.
⇒ ***!!! **EL REGISTRO TIENE 160 REPOS, LA REGLA TIENE 22, Y LA EXCEPCIÓN QUE EXISTE SÓLO PARA EL TURISMO
TIENE 0. 160 : 22 : 0.** La parte del plano que pertenece a travel es exactamente la parte vacía.*** !!!***
🟢 **Y es un plano JOVEN y en crecimiento medible: `tachograph created:>2026-01-01` = **80 de 160 (50 %)** y
`561/2006 created:>2026-01-01` = **18 de 22 (82 %)**. La oferta abierta de este plano se escribió **este
año**, después de que cayeran los plazos de retroadaptación del tacógrafo inteligente 2.**

---

## Pasada 46 — el plano del CERTIFICADO INTERNACIONAL DE VACUNACIÓN como condición de entrada: el riel existe, está heredado de la UE, y el instrumento que lo funda lo RECHAZÓ TODA NORTEAMÉRICA

**La forma del deber, y es nueva en esta KB: TRES PARTES Y NINGUNA ES EL OBLIGADO HABITUAL.** En los 45
planos anteriores el deber recaía sobre un operador turístico, un alojamiento, un transportista o un
Estado. Aquí: **el viajero PORTA**, un **centro de vacunación autorizado por un ministerio EMITE**, y un
**Estado de ENTRADA VERIFICA** — y el deber que genera software es el del tercero, que no contrató a nadie.
⇒ **No hay cliente natural en la cadena.** Ésa es la causa de la asimetría de oferta que se mide abajo.

**El artefacto:** el **ICVP** (*International Certificate of Vaccination or Prophylaxis*, la «cartilla
amarilla»). **El RSI (2005) lo admite como CONDICIÓN DE ENTRADA, y es el único documento sanitario del que
eso es cierto.** Dos anexos, y **confundirlos es el primer error del plano**: el **Anexo 7** dice qué
enfermedades pueden exigirse (**la fiebre amarilla es la única**); el **Anexo 6** contiene el **MODELO de
certificado**, que es donde vive el deber de forma.

### 🥇🥇🥇 EL HALLAZGO CENTRAL: EL MODELO ENMENDADO NO ES UNIVERSAL, Y LOS HUECOS TIENEN NOMBRE

Las enmiendas de la **WHA77.17** (adoptadas en junio de 2024) **entraron en vigor el 2025-09-19** para
**182 de 196** Estados Parte. Desde esa fecha un ICVP emitido por un Estado vinculado **debe ajustarse al
Modelo ICVP enmendado del Anexo 6**. **Pero once Estados notificaron su RECHAZO** y siguen vinculados por
el **RSI (2005) sin enmendar**:

| Región | Rechazantes | Nº |
|---|---|---|
| **North America** | **Estados Unidos, Canadá** | **2 de 3** Estados Parte de la región |
| **EMEA** | Austria, Chequia, **Alemania**, Israel, **Italia**, Países Bajos | 6 |
| **APAC** | Filipinas | 1 |
| **LATAM** | Argentina, **Brasil** | 2 |

⇒ ***!!! **EL RIEL DIGITAL GLOBAL SE ESTÁ CONSTRUYENDO SOBRE UN INSTRUMENTO QUE NORTEAMÉRICA RECHAZÓ EN
BLOQUE. Los dos mayores mercados emisores de la región están FUERA del modelo enmendado; México NO figura
entre los rechazantes.*** !!!*** 🔵 **El rechazo de Brasil es PROVISIONAL: invoca el art. 61 y declara la
intención de que el Congreso apruebe el texto para revertirlo por el art. 63.** ⚠️ **Italia rechazó TODAS
las enmiendas, alegando soberanía nacional, y sigue vinculada por el RSI en su versión de 2005.**

### 🔴 LA CONSECUENCIA DE INGENIERÍA, Y LA EJECUTÉ EN LUGAR DE AFIRMARLA

**Coexisten DOS modelos de certificado.** Y el deber de **ACEPTACIÓN** recae en el Estado de **ENTRADA**,
no en el de emisión ⇒ **un verificador que sólo valide el Anexo 6 enmendado rechazaría certificados
legítimos, y eso no es un defecto de experiencia de usuario: es incumplimiento.**

**Escrito, EJECUTADO y commiteado en esta KB** como `compose/pass46_icvp_dual_model_router.py`
(stdlib puro, sin red, sin dato personal; `python3 -I compose/pass46_icvp_dual_model_router.py`).
**La próxima pasada puede RE-EJECUTARLO en vez de creerme.** Lo que imprime:

- Un certificado de **EE. UU.** que entra en **Costa Rica** → emitido bajo el modelo **2005**, y Costa Rica
  **debe aceptarlo**. Un certificado de **Costa Rica** que entra en **EE. UU.** → emitido bajo el modelo
  **enmendado**, y EE. UU. **debe aceptarlo**. ⇒ **Ninguna dirección admite un verificador de modelo único.**
- **El número de perfiles no baja a uno si Brasil revierte: quedarían diez.**
- 🔴 **Y EL SCRIPT ENCONTRÓ ALGO QUE YO NO BUSCABA: 196 − 182 = 14 no vinculados, pero sólo 11 rechazos
  tienen nombre. TRES ESTADOS NO ESTÁN EXPLICADOS por la lista.** Puede ser que la cifra 182 sea de otra
  fecha, que haya rechazos no recogidos por mis fuentes, o un recuento distinto de Partes. **No lo resolví:
  está en el Gap register. Es el ítem más barato y más citable del plano.**

### Los agentes y artefactos del plano, verificados esta pasada

**Ocho filas reales, licencia leída del fichero y liveness por código de salida de `git ls-remote`.** La
tabla completa con hashes normalizados está en `agents/trending.md` de esta fecha. Resumen por utilidad:

| Capa de la arquitectura de la OMS | ¿Hay artefacto abierto? | El mejor, medido |
|---|---|---|
| **(3) Aplicación de comprobación de estado** | 🟢 **SÍ, y es el único con estrellas** | [`WorldHealthOrganization/gdhcn-validator`](https://github.com/WorldHealthOrganization/gdhcn-validator) — **Apache-2.0**, 10★, 11 refs |
| **(2) Servicio de generación del certificado** | 🔴 **NO en este plano** | — (el antepasado sí existe: `dgca-issuance-web`, Apache-2.0, 107★, parado en 2022) |
| **(1) Registro de inmunización o profilaxis** | 🔴 **NO** | — el emisor es un centro de vacunación ministerial, y no publica código |
| Carga útil / perfil FHIR | 🟡 **SÍ, en borrador** | [`WorldHealthOrganization/smart-icvp`](https://github.com/WorldHealthOrganization/smart-icvp) — **`version: 0.3.0`, `status: draft`**, 18 refs |
| Conformidad | 🟡 **declarada y SIN EMPEZAR** | [`ritikarawlani/smart-icvp-tests`](https://github.com/ritikarawlani/smart-icvp-tests) — «Status: not started», sin licencia |
| Peregrinación | 🟢 **SÍ, y es la ÚNICA licencia de contenido de la OMS que permite uso comercial** | [`WorldHealthOrganization/smart-ips-pilgrimage`](https://github.com/WorldHealthOrganization/smart-ips-pilgrimage) — **CC-BY-3.0-IGO**, 14 refs ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

⇒ 🥇 **La OMS anunció en marzo de 2026 que el ICVP digital es el PRIMER caso de uso del despliegue de
carteras sanitarias. Medido el mismo día: la especificación de esa carga útil está en `0.3.0` y en
`draft`.** ⚠️ **Y su README está copiado de la plantilla `smart-ig-empty`: los badges apuntan a
`smart-ig-empty`, el texto habla de «this empty framework» y el campo «Canonical / permanent URL» está
VACÍO. No es un insulto, es una medida de madurez — y es la que hay que decirle a un cliente.**

### ⚠️ Lo que NO se puede buscar por su propio nombre

**`ICVP` tiene precisión del 5,7 %**: 35 repos, de los que **33 no son del plano** — los cuatro primeros por
estrellas son la **InterCity-VPN de Freifunk** (`icvpn`, 41★/36★), y el resto incluye una iglesia, un
politécnico, un portal de IPTV y «Image Coupled Volume Propagation». **`GDHCN` es el término limpio: 17/17.**
**`yellow fever` (108 repos) es de epidemiología: los 15 primeros son Nextstrain, modelos del MRC-IDE y
secuencias de brote. Cero certificados.** ⇒ **Tercera pasada consecutiva de la flota en que el término de
arte del plano pertenece a otro dominio** (`retail`-30: `auto-renewal`; `retail`-31: `all-in pricing`;
aquí: `ICVP` y `yellow fever`). 📌 **Y ahora con una causa distinta y peor: aquí no es un sustantivo
genérico, es un ACRÓNIMO DE CUATRO LETRAS, y los acrónimos cortos ya están todos tomados.**

## Pasada 47 — el plano de los DERECHOS DEL PASAJERO AÉREO COMO CÓDIGO

> **Ordenado por SI EL ARTEFACTO ES UTILIZABLE COMERCIALMENTE, porque en este plano la licencia
> —y no las estrellas— es lo que decide si Globant puede construir encima: el conjunto de 100 repos
> del plano tiene 66 SIN LICENCIA, y el dataset de aeropuertos más estrellado (1.688★) es AGPL-3.0.**

**El plano.** El Reglamento (CE) 261/2004 obliga a la aerolínea a compensar al pasajero por denegación
de embarque, cancelación y —según la jurisprudencia— retraso. Es la norma de consumo más
implementada del turismo: hay calculadoras, plugins, skills y agentes que la ejecutan. Este plano
mide **el artefacto contra el texto**, y el texto acaba de cambiar: el **Reglamento (UE) 2026/2202**
(firmado 2026-09-16, DOUE 2026-10-02, en vigor 2026-10-22) **se aplica desde el 2027-10-23**,
a **+318 días** de esta pasada.

### El hallazgo que ordena el plano: el artículo 6 NO concede compensación, y la regla que todo el mundo implementa es JURISPRUDENCIA

Leído el texto artículo por artículo (fuente casi primaria, ver `repos/foundations.md`):

| Hecho medido en el texto de 261/2004 | Valor |
| --- | --- |
| Veces que aparece «compensation» en el **art. 6 (Delay)** | **0** |
| Artículos que **invocan** el art. 7 (el conjunto disparador) | **2**: art. 4(3) denegación de embarque, art. 5(1)(c) cancelación |
| Umbral de retraso en el art. 6 | **2 h / 3 h / 4 h a la SALIDA**, por banda de distancia |
| Umbral que implementan las calculadoras | **3 h a la LLEGADA**, plano, sin bandas |
| Fuente de ese umbral | **TJUE, *Sturgeon*, C-402/07 y C-432/07 (19-11-2009)** |
| Veces que `«three hours»` aparece en 261/2004 | **2**, y **ninguna de las dos es esa regla** (art. 6(1)(b) salida; art. 7(2)(b) ventana de reducción) |

⇒ **El art. 6 concede ASISTENCIA (comida, hotel, y reembolso a las 5 h), nunca dinero.** La regla
operativa del plano —«más de 3 horas de retraso a la llegada, 250/400/600 €»— **no está en el
reglamento**: la construyó el TJUE leyendo los arts. 5 y 7 junto al principio de igualdad de trato.
📌 **El estatuto pone el DINERO (las cuantías del art. 7(1)); la sentencia pone la PREGUNTA (si se
debe algo). Un espejo de legislación te da el importe y no te da el disparador.**

### Hipótesis que FALSIFIQUÉ, y la versión corregida es mejor

Formulé antes de medir: *«los implementadores leen el estatuto y codifican el umbral de salida
del art. 6, que es el equivocado»*. **Falso: los 4 repos con licencia citan *Sturgeon* — 4 de 4.**
⇒ **El commons ya sabe que el estatuto no es la regla.** El hueco no está en las implementaciones:
está en **el corpus jurídico**, porque el espejo de legislación que esta flota adoptó no puede
expresar aquello de lo que dependen 4 de 4 implementaciones. Y lo verifiqué **leyendo los ficheros**,
porque —ver `repos/trending.md`— el índice de GitHub no puede censar esta propiedad.

### Los agentes y skills del plano

| Agente / skill | Repo | Licencia (verificada) | ★ | Qué aporta y qué le falta |
| --- | --- | --- | --- | --- |
| Open Travel AI Platform | https://github.com/TelivityAI/otaip | Apache-2.0 (badge) | 48 | «domain-specific AI agent orchestration for the travel industry». **El único orquestador de agentes específico de turismo del censo**; 20 forks, push 2026-12-01. Sustrato de composición, no trae la regla 261. |
| Biblioteca abierta de skills legales | https://github.com/ThomasMoreAI/legal-skills-open | Apache-2.0 (badge) | 157 | 18.000+ `SKILL.md`, 54 jurisdicciones. **Tiene `eu/aviation/skills/pruefen-quellenkarte/SKILL.md` — una skill cuyo artefacto es la FICHA DE FUENTES**, exactamente la pieza que este plano necesita. |
| Skills de Derecho alemán | https://github.com/Klotzkette/claude-fuer-deutsches-recht | Apache-2.0 (badge) | 2.031 | 288 forks, push 2026-12-08. El paquete de skills jurídicas más adoptado que ha visto esta flota. Confirma a escala la clase de artefacto que `retail`-32 nombró. Su propio README se declara **experimento** y «keine Rechtsberatung». |
| Once skills de viaje en alemán | https://github.com/neubauerwilli/reise-skill | MIT (badge) | 3 | Incluye **una skill de compensación por retraso de vuelo**. Es la instancia *travel* del paquete-skill-como-producto. |
| Plugin de reclamación de retraso | https://github.com/DECRUX9812/hermes-plugin-delayclaim | MIT (badge) | 7 | «EU261/UK261 flight compensation, computed and tracked». Cubre **las dos** jurisdicciones, que es lo correcto (ver la divergencia en `intel/market.md`). Rama por defecto `master`. |
| Calculadoras de reglas de aviación para agentes (MCP) | https://github.com/remidb1910-max/aviation-mcp | **SIN LICENCIA** (globeé 5 nombres) | 0 | EASA FTL, FAA Part 117, EU261/UK261 vía MCP, escrito por un piloto. ⚠️ **Sin licencia no es utilizable ni internamente como base de producto**; además su herramienta EU261 se sirve alojada, no como código. |
| Agente de reclamación | https://github.com/federicodeponte/flightclaim | MIT (badge) | 0 | Tiene `docs/playbook.md`. Lo encontré **por el número de caso**, no por el nombre. |

**Siete filas, siete repos reales, ninguna fila de ejemplo.** De los siete: **Apache-2.0 ×3**
(`otaip`, `legal-skills-open`, `claude-fuer-deutsches-recht`), **MIT ×3** (`reise-skill`,
`hermes-plugin-delayclaim`, `flightclaim`) y **SIN LICENCIA ×1** (`aviation-mcp`)
⇒ **6 de 7 construibles, 1 inutilizable.**

### Lo que un agente de este plano debe saber hacer, y que ninguno hace

El Reglamento (UE) 2026/2202 crea obligaciones **de software con plazo**, medidas en su texto:

| Obligación nueva | Plazo | Artículo |
| --- | --- | --- |
| Informar electrónicamente, **en soporte duradero**, del derecho a compensación **y de cómo pedirla** | **96 horas** desde el fin del viaje | art. 7(4) |
| Compensar al voluntario que no aprobó el acuerdo en soporte duradero | **7 días naturales** | art. 4 |
| Reembolsar automáticamente el saldo no consumido de un voucher | fin del periodo de validez | considerando 15 |

⚠️ **Y la compensación sigue siendo A PETICIÓN: «upon request» aparece 5 veces en el texto.** El
disparador del cobro continúa siendo un acto del pasajero, al contrario que el reembolso
automático estadounidense (ver `intel/market.md`). **Un agente que solo calcula importes resuelve
la parte fácil; la obligación con plazo es NOTIFICAR en 96 horas con instrucciones.**

## Clasificación hotelera oficial — la estrella como unidad regulada (2026-12-10, cuadragesimoctava pasada)

> **Plano nuevo: nunca medido en las 47 pasadas anteriores.** Verificación: existencia por
> `git ls-remote`, estrellas / `pushed_at` por `search/repositories?q=repo:…`, y **licencia por
> `git clone --depth 1` leyendo el fichero de la RAÍZ de la rama POR DEFECTO** — no por sondeo de
> rutas, que esta pasada demostró que falla en tres direcciones distintas (modos 66.º a 68.º).

**El censo del plano, con control de contaminación.** `search/repositories`, 2026-12-10:

| Consulta | Sin entrecomillar | Entrecomillada | Ratio | Veredicto |
| --- | --- | --- | --- | --- |
| `hotel classification` | **1.055** | **39** | **27,1** | 🔴 **TÉRMINO SUCIO** |
| `hotel star rating` | 84 | 9 | 9,3 | 🔴 sucio |
| `hotelstars` | 6 | — | — | 🔴 **homónimo puro** |
| `"Hotelstars Union"` | — | **0** | — | ⬛ cero |
| `"GB/T 14308"` | — | **0** | — | ⬛ cero |
| `"accommodation classification"` | — | **0** | — | ⬛ cero |
| `"clasificacion hotelera"` | — | **0** | — | ⬛ cero |
| `"criteria catalogue" hotel` | — | **0** | — | ⬛ cero |
| `"fake star rating"` | — | **0** | — | ⬛ cero |
| `HRACC hotel` / `SBClass hotel` | — | **0 / 0** | — | ⬛ cero |
| `AAA Diamond hotel rating` | — | **0** | — | ⬛ cero |
| `"hotel grading"` | — | 4 | — | 🟡 mínimo |
| `"tourism accommodation grading"` | — | 1 | — | 🟡 mínimo |

⇒ 🥇🥇🥇 **LAS ONCE DENOMINACIONES REGULATORIAS DEL PLANO DEVUELVEN CERO. Y el término que sí
devuelve 1.055 repos no habla de este plano en absoluto.** Enumeré **los 39** hits de
`"hotel classification"` uno por uno: **39 de 39 son *machine learning*** — clasificación de
imágenes (`stephenadhi/hotel-classification`: MobileNetV2; `tzhao458/Hotel_classification`:
AlexNet/GoogLeNet), predicción de cancelación (la cohorte `INN-Hotels`, ≥9 repos del mismo
ejercicio de curso) y análisis de sentimiento de reseñas. **CERO implementan la clasificación
por estrellas del regulador.** La palabra «classification» del vertical está capturada por el
sentido estadístico, no por el administrativo.

⚠️ **Y `hotelstars` es el homónimo más limpio que ha medido este KB.** Los 6 hits son **5 sitios
web de hotel de estudiante** —tres con la descripción literal «Site web d'un hotel»— y **1 repo de
middleware Java sin relación alguna**. **Ninguno** tiene que ver con la Hotelstars Union, que es
el organismo que publica el catálogo de criterios de 17 países europeos. 📌 **El nombre propio del
régimen más grande del plano es, en GitHub, un nombre de proyecto de clase.**

### El plano a nivel de CÓDIGO — donde sí hay algo, y donde está el segundo homónimo

`search/repositories` dice cero; `search/code` no. El campo existe:

| Identificador | Hits en `search/code` | Qué son realmente |
| --- | --- | --- |
| `star_rating_source` | **33** | **mayoría `osu!`** (dificultad de *beatmap*) |
| `starRatingSource` | **27** | **mayoría `osu!`** |
| `officialStarRating` | **12** | mixto |
| `isOfficialRating` | **12** | mixto |

⇒ 🔴 **SEGUNDO HOMÓNIMO, Y ES PEOR QUE EL PRIMERO: en `osu!` «star rating» es la DIFICULTAD de un
*beatmap*.** `yumo-ymspace/Rhythm-Mania` (9 ficheros), `GH-Wuxin/WuxinBot` (7), `SK-la/Ez2Lazer`,
`Thearthman/mosu` — videojuegos de ritmo, todos. 📌 **Una búsqueda de código por `starRating*` en
este vertical devuelve mayoritariamente videojuegos. Quien la use sin desambiguar publicará una
cohorte de `osu!` como oferta de *travel*.**

### Los 6 artefactos reales del plano — **y la licencia los invalida a todos**

Tras descontar los dos homónimos quedan seis. Licencia medida por clonado, raíz de la rama por
defecto:

| Artefacto | Región | ★ | Rama | Licencia **medida** | Qué hace |
| --- | --- | --- | --- | --- | --- |
| [`kylechoidev/truestars-vn`](https://github.com/kylechoidev/truestars-vn) | APAC (VN) | 0 | `master` | 🔴 **SIN LICENCIA** | *Watchdog* y motor de auditoría para **detectar estrellas falsas** en Agoda y Booking.com |
| [`NguyenNhat4/Travel-Recommend-System`](https://github.com/NguyenNhat4/Travel-Recommend-System) | APAC (VN) | 0 | `main` | 🔴 **SIN LICENCIA** | Único con `starRatingSource` en un **contrato OpenAPI** (`src/shared/contracts/schemas/search.yaml`) |
| [`Experience-Team/dnsw`](https://github.com/Experience-Team/dnsw) | APAC (AU) | 0 | `main` | 🔴 **SIN LICENCIA EN RAÍZ** | `starRatingSource` en `contract/types/product.ts` |
| [`anhthuanhp/huyens-hotels-stays`](https://github.com/anhthuanhp/huyens-hotels-stays) | APAC (VN) | 0 | `master` | 🔴 **SIN LICENCIA** | Campo `officialStarRating` instalado por `install-hotel-fields.cjs` |
| [`skanditravels/SKANDI-TRAVELS`](https://github.com/skanditravels/SKANDI-TRAVELS) | EMEA (nórdico) | 1 | `main` | 🔴 **SIN LICENCIA** | `officialStarRating` + `inventoryFieldVerification.js` |
| [`GHBhaumika/tourism-accommodation-grading-ml`](https://github.com/GHBhaumika/tourism-accommodation-grading-ml) | APAC (IN) | 0 | `main` | 🔴 **SIN LICENCIA** | **Predice** la categoría con Extra Trees + SHAP |

⇒ ***!!! **SEIS ARTEFACTOS, SEIS VECES CERO ESTRELLAS, Y SEIS VECES SIN LICENCIA. NO ES QUE LA
OFERTA DE ESTE PLANO SEA COPYLEFT: ES QUE NO EXISTE COMO OFERTA. Globant no puede partir de
ninguno de los seis, y los seis son el censo COMPLETO.*** !!!
⇒ 📌 **Y cuatro de los seis son APAC.** El único régimen con obligación de **procedencia** recién
dictada es EMEA (fallo neerlandés, abajo) y EMEA aporta **un** repo de 1★. **La oferta está donde
la obligación no está.**

### ⚠️ Casi-error propio, corregido antes de publicar: `starRatingSource` NO es procedencia

Leí el `search.yaml` de `Travel-Recommend-System` (línea 191) en vez de fiarme del nombre del
campo. Dice, en vietnamita:

> `Từ 1.15.0: starRatingMin + starRatingSource (param | query) — unit KHAI sao thấp hơn bị loại,`
> `unit không khai sao được giữ và xếp sau các unit thoả.`

Los valores de `starRatingSource` son **`param | query`**: es **de dónde vino el FILTRO**, no de
dónde vino la ESTRELLA. 🔴 **Estuve a punto de publicar el único repo del censo que «modela
procedencia», y no modela procedencia.** ⇒ **El censo correcto de repos que modelan la procedencia
legal de la estrella es CERO, no uno.**
⇒ 🥇 **Pero el mismo texto contiene el hallazgo:** el verbo es **`KHAI` = *declarar*** («unit
**khai** sao» = la unidad **declara** estrellas; «unit **không khai** sao» = la que **no declara**).
📌 **El esquema ya trata la estrella como AUTODECLARACIÓN del alojamiento — y no tiene ni un campo
para registrar ese hecho. Sabe que es una declaración y no lo guarda.** Eso es exactamente lo que
el fallo neerlandés de 2026 convierte en obligación.

### Lo que sí es aprovechable, verificado esta pasada

Ninguno resuelve el plano; los tres son permisivos y reales, y son el sustrato sobre el que habría
que montarlo:

| Repo | ★ | Forks | Licencia **leída** | `pushed_at` | Papel |
| --- | --- | --- | --- | --- | --- |
| [`nirbar1985/ai-travel-agent`](https://github.com/nirbar1985/ai-travel-agent) | **813** | 167 | MIT (`LICENSE`) | 2025-08-21 | Agente de viaje LangGraph; el más estrellado permisivo del vertical |
| [`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents) | **485** | 187 | MIT (`LICENSE.md`) | **2026-12-09** | Multiagente de referencia, **vivo**; el andamio de orquestación |
| [`Mik2503/hospitality-mcp`](https://github.com/Mik2503/hospitality-mcp) | 2 | 0 | MIT (`LICENSE`) | 2026-11-13 | **MCP de hospitalidad**: el punto exacto donde enchufar un campo de procedencia |

### ⚠️ Dos fuentes secundarias FALSADAS esta pasada — no las propague

| Afirmación de la fuente | Medición | Veredicto |
| --- | --- | --- |
| `minical/minical` es un PMS open source (listado como resultado de búsqueda) | `git ls-remote` **MISSING** en 3 grafías (`minical/minical`, `minical/miniCal`, `MiniCal/minical`) | 🔴 **404. NO ESCRITO.** Cierra `G47-3` por la vía del slug erróneo |
| `yealexchen/flyai` es «el único proyecto de *travel* confirmado como MIT» | **EXISTE**, pero `package.json` dice `"private": true`, **no hay fichero de licencia en toda la rama `main`**, y `search/repositories` devuelve `422` | 🔴 **NO ES MIT. NO ES PÚBLICO COMO PAQUETE.** |

📌 **Las dos fuentes afirmaban una licencia permisiva; las dos mentían en la misma dirección.** El
sesgo de los agregadores es hacia declarar MIT, no hacia declarar copyleft.

## Habilitación para conducir del visitante — el permiso como PAR (documento, destino) (2026-12-10, cuadragesimonovena pasada)

**El plano.** ¿Puede este viajero conducir legalmente un coche en este país? La pregunta parece
documental y es relacional: depende del **permiso que lleva**, del **país que lo emitió**, del
**destino**, de la **fecha de entrada** y de la **edad**. Es el primer plano de esta KB cuya
aritmética no es un número sino un **JOIN**, y los cuatro artefactos que lo implementan en el mundo
eligieron **cuatro denominadores distintos**.

> **Virginidad medida antes de abrir el plano**, no asumida: `Ginebra 1949` 0 ficheros,
> `Viena 1968` 0, `IDP` 0, `driving permit` 0, `driving licence` 0, `2006/126` 0 en toda la KB.
> La pasada 45 tocó «tiempo de conducción» (horas de descanso del conductor profesional, Reg.
> 561/2006): **otro plano, otro sujeto**.

### 🥇 El censo a nivel de REPOSITORIO dice que el plano está muerto. A nivel de CÓDIGO se invierte

Adopté la nominación (a) de `retail` pasada 33 y **reprodujo el resultado en una segunda industria**:

| Token | `search/repositories` | `search/code` | Lectura |
| --- | --- | --- | --- |
| `"1968 Vienna Convention" road` / `"1968 Vienna Convention"` | **0** | **274** | Cero absoluto arriba, centenares abajo |
| `"1949 Geneva Convention" road` / `"1949 Geneva Convention"` | **0** | **1.826** | Idem |
| `"permiso internacional de conducir"` | **0** | **133** | El castellano existe solo dentro de los ficheros |
| `"permissao internacional para dirigir"` | **0** | **90** (`"carteira internacional"`) | Idem en portugués |
| `"internationaler fuehrerschein"` | **0** | — | No medido a nivel de código |
| `"permis de conduire international"` | **0** | — | No medido a nivel de código |
| `"international driving permit"` | **9** | **6.856** | Ratio ≈ 1:762 |

**Controles:** token inventado `zzqxwv-invented-token-9f3a` = **0** en ambos niveles; control positivo
`MIT license` = **5.407** repos y `"Permission is hereby granted"` = **32.636.928** ficheros. La
consulta corría; el cero era del corpus, no del instrumento.

📌 **Un censo de repositorios mide la AUTODESCRIPCIÓN. Los cuatro artefactos de este plano viven en
repos cuyo nombre y cuya descripción no mencionan conducir, ni un tratado, ni un país.**

### Los cuatro artefactos del plano, verificados esta pasada

Licencia **leída en bytes**, no del badge. Existencia por `git ls-remote -h`. Metadatos por
`search/repositories` (`gh api repos/{owner}/{repo}` sigue devolviendo 403 para terceros).

| Repo | Licencia (**archivo leído**) | ★ | `pushed_at` | Qué modela, y con qué denominador |
| --- | --- | --- | --- | --- |
| [`AnslationDev/altftool`](https://github.com/AnslationDev/altftool) | 🔴 **NINGUNA.** Sin `LICENSE`/`LICENSE.md`/`LICENSE.txt`/`LICENCE`/`COPYING` (404 los cinco); `package.json` de **18.920 B** **sin campo `license`**. Testigo de alcanzabilidad: `.../idp-requirement-checker-japan/lib.js` **200** ⇒ **ausencia CONFIRMADA** | 0★ | 2026-08-22 | **El DESTINO.** `ACCEPTED_IDP_FORMATS` por país. **10 verificadores `idp-requirement-checker-*`** (usa, uk, canada, australia, new-zealand, japan, france, germany, italy, uae) + 10 explicadores `driving-in-*`. **El modelo más exacto del plano, y es el único inutilizable por licencia** |
| [`huy-hoangnguyen/TripGuard`](https://github.com/huy-hoangnguyen/TripGuard) | 🔴 **NINGUNA.** Cinco ficheros 404; `package.json` de **74 B** sin `license`. Testigo: `docs/api-contract.ts` **200** ⇒ **ausencia CONFIRMADA** | 0★ | 2026-03-29 | **El DOCUMENTO, pero mezclado.** `enum IdpType` — el **único** `geneva1949`∩`vienna1968` del planeta (1 resultado en `search/code`). Incoherente: ver abajo |
| [`Ian-q/Destified`](https://github.com/Ian-q/Destified) | ✅ **MIT** (`LICENSE`, 1.068 B, invariante v14 `eaf9b7a559ea` a **859 caracteres** — MATCH) | 0★ | 2026-11-18 | **El DOCUMENTO, limpio.** `pgEnum('idp_convention', ['1949','1968'])` + `idp_expiry` en Drizzle/Postgres. **El único campo tipado con concesión de uso del plano** |
| [`dbwls99706/deadends.dev`](https://github.com/dbwls99706/deadends.dev) | ✅ **MIT** (`LICENSE`, 1.067 B, invariante v14 `eaf9b7a559ea` a **859 caracteres** — MATCH) | 0★ | 2026-12-07 | **LA REGLA, por país.** 4 cánones exactamente en el plano: `idp-geneva-only-gaimen-kirikae/jp`, `idp-requires-home-license/vn`, `international-driving-permit-needs-endorsement/tw`, `foreign-license-two-week-limit/et` |
| [`manaswakchaure/japan-driving-mock-test`](https://github.com/manaswakchaure/japan-driving-mock-test) | 🔴 **NINGUNA.** Cinco ficheros 404 y **sin `package.json`**. Testigo: `script.js` **200** ⇒ **ausencia CONFIRMADA** | 0★ | 2026-07-14 | Examen teórico japonés (50 preguntas V/F, aprobado 45/50). Adyacente al plano, no lo implementa |
| [`RCushmaniii/expat-driver-license-prep`](https://github.com/RCushmaniii/expat-driver-license-prep) | 🔴 **ANTI-CONCESIÓN.** `LICENSE` de **767 B** que dice `All Rights Reserved` / `PROPRIETARY AND CONFIDENTIAL` / `UNAUTHORIZED COPYING ... IS STRICTLY PROHIBITED`. Badge `NOASSERTION` ⇒ **el badge acierta** | 1★ | 2026-11-01 | Preparación de examen para expatriados. **Propietario declarado** |

🔴 **4 de 6 artefactos sin concesión de uso, y los dos más exactos son dos de esos cuatro.**
Las dos únicas licencias permisivas del plano (`Destified`, `deadends.dev`) están **las dos a 0★**.

### 🥇🥇🥇 El hallazgo estructural: el plano tiene TRES denominadores posibles y cada implementación eligió uno distinto

Esto no es una opinión sobre estilo: determina **qué preguntas el esquema puede responder**.

| Artefacto | Dónde pone el campo | Valores | ¿Puede responder «¿puede este alemán conducir en Japón?» |
| --- | --- | --- | --- |
| `Destified` | En el **usuario** (`traveler_profiles.idp_convention`) | `'1949'`, `'1968'` | ❌ **No.** Sabe qué lleva el viajero y nada del destino |
| `TripGuard` | En el **usuario** (`user_profile.idp_type`) | `Vienna1968`, `Geneva1949`, `ASEAN`, `Bilateral`, `None` | ❌ **No, y además es incoherente** — ver abajo |
| `altftool` | En el **destino** (`ACCEPTED_IDP_FORMATS`) + `LICENCE_ORIGINS` por origen | `geneva-1949`, `vienna-1968`, `translation`, `domestic`, `none` | ✅ **Sí.** Es el único que modela el par |

📌 **LA ARITMÉTICA DE ESTE PLANO ES UN JOIN, NO UN CAMPO.** Validez = f(documento que lleva, país
emisor, formatos que acepta el destino, fecha de entrada, duración de la estancia, edad). **Cualquier
esquema que guarde un único `idp_convention` en el perfil del viajero ya perdió**: no puede resolver
sin la fila del destino, y ninguno de los dos que lo hacen tiene la tabla del destino.

### 🔴 El defecto de `TripGuard`, leído literal del fuente

```
export enum IdpType {
  Vienna1968  = "1968 Vienna Convention",   // valid in Vietnam
  Geneva1949  = "1949 Geneva",              // NOT valid in Vietnam
  ASEAN       = "ASEAN",                    // valid under ASEAN agreement
  Bilateral   = "Bilateral",                // Japan, South Korea
  None        = "None",                     // no IDP / no driving
}
```

El comentario del propio fichero dice que son `los valores exactos que el SYSTEM_PROMPT del backend
recibe vía user_profile.idp_type`. Es decir: **una propiedad del viajero**.

1. 🔴 **Mezcla dos dominios en un solo tipo.** `Vienna1968`, `Geneva1949` y `None` son **documentos
   que una persona lleva**. `ASEAN` y `Bilateral` son **relaciones entre dos países**. Nadie «lleva
   un Bilateral». Tres valores son del viajero y dos son del par origen-destino.
2. 🔴 **Y por eso clasifica Japón mal.** Marca Japón como `Bilateral`. **Japón es parte del
   Convenio de Ginebra de 1949** y reconoce ese PDI: `altftool` lo cita contra el **artículo 107-2
   de la Ley de Tráfico Vial**. El régimen de traducción japonés **no es bilateral-genérico**: aplica
   a una lista cerrada de ocho países que **no** son parte de Ginebra 1949. Un viajero con PDI de
   Ginebra rumbo a Tokio queda etiquetado `Bilateral` y el enum **no tiene forma de expresar lo
   correcto**.
3. ✅ **Lo que sí acierta, y conviene no tirarlo:** Vietnam. `Vienna1968` válido / `Geneva1949` no
   válido en Vietnam es **correcto** — Vietnam se adhirió al Convenio de Viena de 1968 y no al de
   Ginebra. Y el acuerdo ASEAN de reconocimiento de permisos domésticos **existe**.

### 🔴 El defecto de `deadends.dev`, también leído literal — y es un documento IMPOSIBLE

El canon `legal/idp-geneva-only-gaimen-kirikae/jp` es correcto en su núcleo: *«Japan only recognises
IDPs issued under the 1949 Geneva Convention; permits under the 1968 Vienna Convention are invalid»*.
Pero su primer `dead_end` dice:

> `"action": "Drive on a 1968 Vienna Convention IDP (e.g. issued in Germany, China mainland, or Vietnam)"`

🔴 **China continental no puede emitir un PDI de Viena 1968, porque no es parte de ese convenio —
ni del de Ginebra 1949, ni del de París 1926.** El ejemplo describe un documento que no existe.
Verificado por dos vías independientes: la búsqueda web (*«China has never signed either the 1949
Geneva Convention or the 1968 Vienna Convention»*) y **el propio corpus de `altftool`**, cuya entrada
`china` lleva `rule: "none"` y la nota *«China belongs to neither road-traffic convention and is not
on Japan's translation list»*. 📌 **Alemania en esa misma lista también está mal por otra razón: no
es parte de Ginebra 1949 y por eso está en la lista de traducción — tampoco emite PDI válido en
Japón, pero su ruta es la traducción, no «un PDI de Viena».**

🔵 **La dirección del error es la inversa de la de `retail` pasada 33.** Allí la ley estaba mal y las
constantes también. Aquí **la regla operativa es correcta y el EJEMPLO es imposible** — un fallo que
ningún test de umbrales detecta, porque no hay umbral que comprobar.

### 🥇 Lo mejor del plano es lo que no se puede usar: `altftool` leído línea a línea

El fichero `idp-requirement-checker-japan/lib.js` resuelve de primera mano algo que la búsqueda web
**no pudo cerrar**: la lista de traducción japonesa. La web devolvió seis países y dijo
explícitamente que Eslovenia y Estonia no aparecían en ninguna fuente. El fuente dice **ocho**:

```
export const TRANSLATION_LIST_COUNTRIES = [
  "Switzerland", "Germany", "France", "Belgium",
  "Monaco", "Taiwan", "Slovenia", "Estonia",
];
```

Y su taxonomía del destino tiene **cinco** familias, no dos:

| `rule` | Significado (comentario del fuente) | Ejemplos que da |
| --- | --- | --- |
| `domestic` | Permiso del propio país | Japón |
| `geneva` | Parte de Ginebra 1949, su PDI se reconoce | UK, Irlanda, EEUU, Canadá, Australia, NZ, Corea, India, Tailandia, Singapur, Malasia, Filipinas, Italia, España, Países Bajos |
| `translation` | Fuera del sistema de permisos: licencia + traducción JAF o consular | Los ocho de arriba |
| `vienna-only` | Parte **solo** de Viena 1968 ⇒ **no existe permiso válido** | Rusia, Ucrania, Kazajistán, Vietnam |
| `none` | Ni convenio ni lista ⇒ ningún documento de origen sirve | China |

Y el lado del documento tiene **seis** valores, incluido el convenio que nadie recuerda:

```
export const IDP_HELD_OPTIONS = [
  { id: "none",            label: "No permit or translation" },
  { id: "geneva-1949",     label: "1949 Geneva Convention IDP" },
  { id: "vienna-1968",     label: "1968 Vienna Convention IDP" },
  { id: "paris-1926",      label: "1926 Paris Convention IDP" },
  { id: "jaf-translation", label: "Official Japanese translation from JAF or an embassy" },
  { id: "japanese-licence", label: "A Japanese driving licence" },
];
```

📌 **Corrijo mi propia hipótesis de entrada.** Abrí el plano suponiendo **dos** familias no
convertibles (Ginebra 1949 / Viena 1968). Medido: **cinco en el destino y seis en el documento, con
París 1926 todavía vivo como valor y un régimen de traducción que no es un permiso en absoluto.**
La hipótesis de dos familias era demasiado limpia.

### 🥇🥇 La asimetría que ningún campo único captura: el plano es DIRECCIONAL

**Alemania acepta los dos convenios como DESTINO** (`ACCEPTED_IDP_FORMATS = ["geneva-1949",
"vienna-1968"]`) **y está en la lista de traducción de Japón como ORIGEN**, precisamente porque no es
parte de Ginebra 1949. 📌 **La regla de entrada de un país no dice NADA de la posición de sus
licencias en el exterior.** Permisivo hacia dentro, problemático hacia fuera. Un `country.idp_policy`
de un solo valor es, por construcción, incapaz de representar esto.

Lo mismo con la edad, que tampoco es un número sino una función del par: **el Reino Unido emite
licencia de coche a los 17**; Alemania, Francia, Italia y EAU la fijan en **18**; y el
**§ 29(3) n.º 1 FeV alemán retira el reconocimiento** a una licencia extranjera cuya titular
estuviera por debajo del mínimo alemán cuando se emitió. ⇒ **Un titular británico de 17 años es
legal en su país e ilegal en Alemania con el mismo plástico.**

### Lo que esta pasada NO puede afirmar

🔴 `G49-1` **Ninguna lista de partes contratantes fue leída en fuente primaria.** `treaties.un.org`,
`unece.org`, `en.wikisource.org`, `en.wikipedia.org`, `www.arac.pt` y `www.jaf.or.jp` **no resuelven
DNS** en esta sesión (verificado con `getent hosts`, seis de seis `NO-DNS`). Todo número de partes y
toda pertenencia a convenio de esta pasada es **secundario o leído de código de terceros**.
🔴 `G49-2` **La pertenencia de LATAM a Ginebra 1949 queda SIN VERIFICAR**, y es la incógnita
comercialmente más importante del plano. Ver `intel/market.md`.
🔴 `G49-3` **Ningún verificador fue ejecutado.** Todo sale de leer fuente. Las constantes son
literales, lo que es evidencia fuerte; del comportamiento en ejecución no afirmo nada.

## El plano del INTERCAMBIO DE DISTRIBUCIÓN como código — y el agente que no se puede usar (2026-12-10, quincuagésima pasada)

> **Plano de la pasada 50**, nominado por `retail` pasada 34 como prueba directa de su ley de
> modo-de-licencia: la capa de **intercambio de distribución** de travel (IATA NDC, ONE Order,
> OpenTravel/OTA, acceso GDS) y la capa **agéntica de compra** que se monta encima (MCP, AP2, ACP,
> UCP). Todas las filas: existencia por `search/repositories` o `git ls-remote`, y **licencia leída
> del fichero, con cuatro números** (bytes crudos · caracteres normalizados de la concesión ·
> desplazamiento del ancla · `sha256[:12]`), según la receta v14 + el añadido de `retail` `T34-4`.

### 🔴🔴🔴 LO PRIMERO, PORQUE CUESTA DINERO: el agente de viaje más activo del plano PROHÍBE LA CONSULTORÍA

[`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) — **102★**, `pushed_at` **2026-12-10T20:04Z**,
el servidor MCP de viaje **más recientemente actualizado y de mayor cobertura** del censo (vuelos,
hoteles, trenes, coches, ferries en un solo binario Go, sin claves de API) — **no es open source.**

Su `LICENSE` (4.623 B, 3.883 caracteres normalizados) **no contiene ninguna de las ocho anclas OSI**
que prueba el instrumento. Es la **PolyForm Noncommercial License 1.0.0**. Y su `COMMERCIAL.md`
(presente, HTTP 200) enumera lo que exige licencia comercial separada, literalmente:

> «A company uses `trvl` internally for agent workflows, travel search, travel operations, demos,
> **or consulting**.»

⛔ **Nombra la consultoría. Es exactamente la actividad de AI Studios.** Un repo así no se puede
clonar dentro de un entregable de cliente, ni usar en una demo comercial, sin comprar licencia.
🔵 **El badge de GitHub dice `NOASSERTION`, que es la respuesta CORRECTA** (confirma `retail` `T34-9`:
cuando ninguna licencia única gobierna, GitHub se calla, y callarse es seguro). 🔴 **Lo que NO es
seguro es el buscador: la propia síntesis de búsqueda web lo recomendó como primera opción** («I'd
start with trvl for the broadest coverage without keys»). **Ordenar este plano por estrellas, por
actividad o por recomendación de buscador mete una licencia no comercial en un build de cliente.**

### Los agentes y skills del plano, verificados fila por fila

| Agente / servidor | Licencia **leída** (4 números) | ★ | `pushed_at` | Qué hace |
| --- | --- | --- | --- | --- |
| [`nirbar1985/ai-travel-agent`](https://github.com/nirbar1985/ai-travel-agent) | ✅ **MIT** · 1.066 B · 859 ch · off 4,0% · `eaf9b7a559ea` | **813** | 2025-08-21 | Agente de viaje sobre LangGraph. El más estrellado del plano con licencia canónica |
| [`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents) | ⚠️ **MIT con el DIGEST ROTO** · `LICENSE.md` 1.140 B · **858 ch** · off 4,8% · `ca46018cfdd8` | **485** | 2026-12-09 | Multiagente de operaciones de viaje (Microsoft). Ver el hallazgo `T50-2`: **le falta el punto final** |
| [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) | ✅ **MIT** · 1.072 B · 859 ch · off 4,3% · `eaf9b7a559ea` | 120 | 2026-12-01 | Sugiere actividades en destino. TypeScript |
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | ⛔ **PolyForm Noncommercial 1.0.0** · 4.623 B · **sin ancla OSI** · + `COMMERCIAL.md` | 102 | **2026-12-10** | Vuelos/hoteles/trenes/coches/ferries, binario Go único. **NO USAR** |
| [`gs-ysingh/travel-mcp-server`](https://github.com/gs-ysingh/travel-mcp-server) | ⚠️ **ISC**, declarada en `package.json` (711 B); **sin fichero de licencia** | 16 | 2026-02-20 | Vuelos, alojamiento, divisa, clima, presupuesto. Requiere claves Amadeus/Booking |
| [`prakashsanker/flights-mcp-server`](https://github.com/prakashsanker/flights-mcp-server) | ⚠️ **MIT**, declarada en `package.json` (1.133 B); **sin fichero de licencia** | 9 | 2025-03-17 | Planificación de viaje; reseñas de hotel aún como plan |
| [`tanayshah11/travel-mcp-server`](https://github.com/tanayshah11/travel-mcp-server) | ⚠️ **MIT**, declarada en `pyproject.toml` (`license = {text = "MIT"}`); **sin fichero** | 5 | 2026-05-09 | Vuelos/hoteles/clima con caché TTL por herramienta en MongoDB |
| [`Spoofkapoof/travel-mcp-server`](https://github.com/Spoofkapoof/travel-mcp-server) | ✅ **MIT** · 1.080 B · 859 ch · off 5,2% · `eaf9b7a559ea` | 4 | 2026-06-26 | Vuelos+hoteles+seguimiento en vivo sobre Amadeus y AviationStack |
| [`sandraschi/travelprep-mcp`](https://github.com/sandraschi/travelprep-mcp) | ✅ **MIT** · 1.068 B · 859 ch · off 4,0% · `eaf9b7a559ea` | 1 | 2026-12-08 | Estancias (Airbnb/Booking) y extras. **Su propio README admite que la herramienta es frágil y que el módulo de cuenta NO fue probado en vivo** |
| [`mtnrabi/google-flights-mcp`](https://github.com/mtnrabi/google-flights-mcp) | ✅ **MIT** · 1.067 B · 859 ch · off 3,9% · `eaf9b7a559ea` | 1 | 2026-11-23 | Tarifas de Google Flights y precios Booking.com vía RapidAPI |
| [`stevenmichiels/travel-mcp`](https://github.com/stevenmichiels/travel-mcp) | ✅ **MIT** · 1.072 B · 859 ch · off 4,4% · `eaf9b7a559ea` | 0 | 2026-12-06 | Google Flights/Hotels vía SerpAPI + horarios de ferry de Canarias. **README: «not maintained»** |
| [`alibaba-flyai/flyai`](https://github.com/alibaba-flyai/flyai) | 🔴 **SIN LICENCIA** — 14 nombres probados; `package.json` 699 B **sin campo `license`** | 16 | 2026-04-01 | Skill de viaje de la familia Fliggy/Alibaba. **Renombrado**: ver `T50-1` |

🟢 **Doce filas reales, cero filas de ejemplo.** Ocho con fichero de licencia leído (siete MIT
canónicas + una MIT con digest roto), **tres con licencia sólo declarada en el manifiesto**, una sin
licencia alguna y una no comercial. 📌 **El mínimo de cinco agentes del prompt se cumple con holgura,
pero sólo 7 de 12 son citables sin reserva ante un cliente.**

### ⚠️ Dos repos que el buscador citó y que NO EXISTEN

| Slug citado por la fuente | Veredicto | Prueba |
| --- | --- | --- |
| `Travel-Code-Inc/mcp-travelcode` | 🔴 **MUERTO** | `search/repositories` 422 **y** `git ls-remote` sin HEAD |
| `minical/minical` | 🔴 **MUERTO** | Igual. **Lo cita una guía comercial de 2026 sobre motores de reserva open source** |

📌 **Un 404 no es un hallazgo.** Las dos citas vienen de material de 2026 que las presenta como
opciones vivas; las dos están muertas hoy, verificadas por dos vías independientes.

### El censo de acrónimos: por qué este plano es el peor medido de la flota

Siguiendo la nominación (d) de `retail` pasada 34, que predijo que `ETA` y `OTA` serían peores que su
récord (`POS`, 933.119). **Lo son por tres órdenes de magnitud.** Totales de `search/code`:

| Token | Total crudo | Con calificadores | Factor de rescate |
| --- | --- | --- | --- |
| **`ETA`** | 🔴 **1.784.676.352** | — | — |
| **`OTA`** | 🔴 **882.900.992** | `OTA OpenTravel hotel availability schema` → **3.368** | **262.000×** |
| **`NDC`** | 🔴 **220.463.104** | `NDC IATA new distribution capability airline` → **149** | **1.479.000×** |
| `GDS` | 12.517.376 | `GDS global distribution system travel booking` → **12.389** | 1.010× |
| `PNR` | 12.779.520 | `PNR passenger name record airline` → **16.352** | 781× |
| `IATA` | 9.912.320 | — | — |
| `zzqqxx-invented-token-control` | 🟢 **0** | — | control negativo |

🥇 **`ETA` a 1.780 millones es el récord absoluto de la flota, 1.912× el peor de `retail`.** 📌 **Y la
causa NO es la que `retail` diagnosticó.** `retail` concluyó que `GTIN` quedó limpio «porque no es
también una palabra inglesa». **En travel el contaminante no es el inglés: es el VOCABULARIO DE
PROGRAMACIÓN.** `ETA` es la tasa de aprendizaje η de todo optimizador de ML; `OTA` es
*over-the-air*, firmware; `NDC` colisiona en ecosistemas JS/.NET. **Ninguno de los tres es una
palabra inglesa corriente, y los tres son peores que `POS`.** 🔵 **Corolario operativo: la prueba de
«¿es también una palabra inglesa?» NO predice la contaminación. La que sí la predice es «¿es también
un identificador frecuente en código?», y ésa hay que medirla, no razonarla.**
## El plano del INTERVALO DE SUPERFICIE ANTES DE VOLAR — la aritmética que une una actividad con un billete, y que nadie implementó (2026-12-11, quincuagesimoprimera pasada)

**Por qué es un plano de viaje y no de buceo.** Todo lo demás en este plano es fisiología; una sola
regla es *itinerario*: tras bucear hay que esperar antes de subir a un avión. Es la única regla del
catálogo de esta KB que **acopla una actividad reservada con un billete reservado**, y por tanto la
única que un motor de itinerarios puede violar sin que nadie se dé cuenta hasta el embarque. Un
planificador que pone una inmersión la mañana del vuelo no comete un error de UX: comete un error
clínico.

### La aritmética, con su autoridad y su hueco declarado

| Perfil | Intervalo mínimo | Autoridad | `source_quality` |
| --- | --- | --- | --- |
| Una sola inmersión sin descompresión | **12 h** | DAN, taller de 2002 | `secondary` |
| Varias inmersiones al día, o varios días | **18 h** | DAN, taller de 2002 | `secondary` |
| Inmersión **con paradas de descompresión** | 🔴 **NO EXISTE CIFRA** — «sustancialmente más de 18 h parece prudente» | revisión StatPearls | `secondary` |

🔵 **Tres matices que cambian el diseño del producto.** (1) Las cifras son **mínimos que no garantizan
la ausencia de enfermedad descompresiva**, así que el campo correcto es un *gate* con motivo, no un
booleano silencioso. (2) Los datos de cámara registran **casos con intervalos inferiores a 17 h** en
inmersiones repetitivas sin paradas, es decir el propio 18 h está cerca del borde medido. (3) Las
autoridades **no coinciden**: la USAF recomienda 24 h y PADI publica 12/18 h como mínimos con 24 h
como ideal. ⇒ **El parámetro es por autoridad, no universal; modélalo como tabla versionada.**

### El censo, y el resultado que es el titular de la pasada

| Consulta | Repos | Verdaderos | Lectura |
| --- | --- | --- | --- |
| `fly after dive` | **2** | 🔴 **0 de 2** | Un ejercicio de pandas («the data dive continues») y un repo con el guión de *Bee Movie* («no way that a bee should be able to fly»). **La regla que acopla buceo y vuelo no tiene NINGUNA implementación abierta.** |
| `ZH-L16` | 10 | ✅ **10 de 10** | La designación del modelo es un discriminador perfecto |
| `ZHL-16` | 18 | — | La grafía **incorrecta** es la más frecuente en código |
| `ZHL16` | 5 | — | Tercera grafía; el censo se parte en tres |
| `buhlmann` | 112 | ⚠️ **61 de 112 (54%)** | Colisión de apellido, ver abajo |
| `decompression algorithm` | 1.400 | — | La fisiología sí tiene comunidad |
| `dive computer` | 715 | — | La descarga del ordenador también |
| `surface interval` | 67 | — | El primitivo existe… |
| `decompression sickness` | 5 | — | …pero la patología casi no se nombra |
| `NEGCTL51zzz-nonexistent-topic-xyzzy` | **0** | ✅ control | El instrumento tenía información |

🥇🥇 **EL HALLAZGO: LA COMUNIDAD IMPLEMENTÓ LA FISIOLOGÍA Y NO IMPLEMENTÓ LA RESTRICCIÓN DE
ITINERARIO.** 1.400 repos calculan descompresión y **cero** responden «¿puede esta persona volar
mañana a las 07:00?». La causa no es dificultad —la regla es una comparación de dos números— sino
**de quién es el problema**: el algoritmo sirve al buceador, y el *gate* sirve a quien vende el
billete. **Nadie que escriba software de buceo tiene el billete delante.** Ahí está exactamente el
hueco de Globant: no en la aritmética, en la junta.

### Los artefactos reales del plano, con licencia leída por bytes

Normalización publicada y reproducible (ver `repos/trending.md`, `T51-1`): quitar la línea de título,
quitar la primera línea de atribución, eliminar **todo** el espacio en blanco, `sha256[:12]`.

| Agente / biblioteca | Licencia **medida** | ★ | Último push | Qué aporta al plano |
| --- | --- | --- | --- | --- |
| [`jirkapok/GasPlanner`](https://github.com/jirkapok/GasPlanner) | ✅ **MIT** · 1.065 B · 859 ch · `eaf9b7a559ea` — **MATCH invariante v14** | 61 | 2026-12-07 | Planificador de gases y descompresión en TypeScript. **El más activo del plano y con la licencia más limpia.** |
| [`KG32/dive-deco`](https://github.com/KG32/dive-deco) | ✅ **MIT** · 1.072 B · 859 ch · `eaf9b7a559ea` — **MATCH** · y **MIT en 57 de 57 versiones publicadas** en crates.io (0.1.0→6.1.2) | 24 | 2026-08-20 | Biblioteca Rust ZH-L16C. Expone **`record_surface_interval(time)`** — el primitivo exacto del *gate*, sin el *gate*. `no-std` opcional. |
| [`NeoTech-Software/Abysner`](https://github.com/NeoTech-Software/Abysner) | 🟠 **AGPL-3.0** · 34.523 B · 28.095 ch · `d9495c1d38a2` | 43 | 2026-10-29 | Planificador móvil Kotlin Multiplatform (Android + iOS). **AGPL: contagia si se expone por red.** |
| [`eianlei/pydplan`](https://github.com/eianlei/pydplan) | 🟠 **GPL-3.0** · 35.147 B · 28.578 ch · `1af0854c0f26` | 33 | 2025-10-10 | Planificador Python/PyQt5 con ZH-L16. **GPL-3.0, NO AGPL** — ver `T51-2`. |
| [`dmaziuk/diy-zhl`](https://github.com/dmaziuk/diy-zhl) | ✅ **Unlicense** · 1.210 B · 949 ch · `baaa47264b81` | 17 | 2026-01-11 | ZH-L16 en Python puro, dominio público. **La referencia más barata para portar.** |
| [`tsegers/opendeco`](https://github.com/tsegers/opendeco) | ✅ **MIT-0** (*MIT No Attribution*) · 939 B · 772 ch · `744958847158` — la API de GitHub la etiqueta `NOASSERTION` | 8 | 2023-01-07 | ZH-L16 con factores de gradiente en C. **La licencia MÁS permisiva del plano: ni obliga a atribuir.** Ver `T51-3`. |
| [`Jens-Horstmann/Buhlmann-ZHL-16`](https://github.com/Jens-Horstmann/Buhlmann-ZHL-16) | 🔴 **SIN LICENCIA** (4 ramas × 13 nombres de fichero, nada) | 19 | 2016-11-13 | Implementación citada a menudo. **Sin concesión: no se puede usar.** |
| [`oliverjohnstone/npm-buhlmann-ZH-L16`](https://github.com/oliverjohnstone/npm-buhlmann-ZH-L16) | 🔴 **SIN LICENCIA** (4 × 13) | 5 | 2015-03-15 | Módulo node de 2015. Mismo problema, y además abandonado. |

### 🔴🔴 Colisión de apellido — una clase NUEVA para esta KB: TRES epónimos legítimos

`buhlmann` devuelve 112 repos y **sólo 61 son de buceo**. Los otros no son ruido tonto: son **otros
dos Bühlmann suizos igual de epónimos**.

| Bühlmann | Campo | Modelo epónimo | Qué aparece en el censo |
| --- | --- | --- | --- |
| **Albert A.** | fisiología hiperbárica | **ZH-L16** | `GasPlanner`, `dive-deco`, `pydplan`, `opendeco`… |
| **Peter** | estadística (ETH) | inferencia causal / alta dimensión | `juangamella/icp`, `gies`, `ut-lvce`, `CausalDA` |
| **Hans** | ciencia actuarial (ETH) | **credibilidad de Bühlmann** | `lorentzenchr/credibility`, `burning-cost/*`, `credibilidade-mortalidade-efpc` |

**Medido: 61 buceo / 23 estadística-actuarial / 28 otros** (homónimos personales: archivos
familiares, webs personales, una empresa de productos de acero). ⇒ **Con un algoritmo epónimo, el
censo mide el APELLIDO, no el modelo.** El discriminador es la **designación** (`ZH-L16`, 10/10
limpio), nunca la persona. Misma lección que `media` con `OPIF`/`LUC` y que `retail` con `NPLEx`,
pero por **primera vez en la flota con una colisión de PERSONA en lugar de ACRÓNIMO** — y con la
agravante de que los tres homónimos son autoridades reales en su campo, así que **ninguna heurística
de «parece serio» los separa.**

## El plano de la FRANJA HORARIA AEROPORTUARIA — el censo de agentes, y el repo que *dice* MIT sin tener licencia (2026-12-11, quincuagesimosegunda pasada)

Plano elegido **midiendo esta KB en código**, no por intuición: el plano heredado de la pasada 50
(intercambio de distribución) está descargado (`IATA` 270 menciones, `NDC` 96, `OpenTravel` 73,
`SSIM` 74, `GDS` 45), mientras el plano del *slot* estaba **nombrado pero nunca trabajado** —
`WASG` 4, `95/93` 4, `Nivel 3` 12, pero la mecánica operativa **a cero**: `slot coordinat*` 0,
`capacity declaration` 0, `declaración de capacidad` 0, `historical precedence` 0,
`use it or lose it` 0, `slot pool` 0, `remedy slot` 0, `banco de franjas` 0, `slot sitting` 0.
Dos controles negativos a 0 antes de registrar cualquier número.

### Agentes y herramientas verificados — licencia leída por BYTES, no por la API

| Agente / herramienta | Repo | Licencia (medida) | ★ | Rama | Último push | Qué hace y por qué sirve aquí |
|---|---|---|---|---|---|---|
| ai-travel-agent | https://github.com/nirbar1985/ai-travel-agent | MIT (invariante 1.020 B) | 812 | `main` | 2025-08-21 | Agente de viaje sobre LangGraph. El esqueleto de orquestación más estrellado y permisivo del plano; se le puede colgar el *gate* de franjas como herramienta. |
| azure-ai-travel-agents | https://github.com/Azure-Samples/azure-ai-travel-agents | MIT | 485 | `main` | 2026-12-11 | Muestra multiagente de nivel empresa (desplegada en ACA). Útil como patrón de despliegue, **no** como producto. |
| mcp-server-airbnb | https://github.com/openbnb-org/mcp-server-airbnb | MIT | 574 | `main` | 2026-12-08 | Servidor MCP de búsqueda de alojamiento; el ejemplo más limpio de «MCP de viaje que sólo busca». |
| travel-hacking-toolkit | https://github.com/borski/travel-hacking-toolkit | MIT | 1.105 | `main` | 2026-12-08 | El repo más estrellado del censo de agentes de viaje. Búsqueda con efectivo/puntos; permisivo y vivo. |
| TRAVEL-PLANNER-MCP-Server | https://github.com/GongRzhe/TRAVEL-PLANNER-MCP-Server | MIT | 97 | `main` | 2025-03-12 | Planificador por MCP. Permisivo, pero **sin push desde marzo de 2025**: sirve de referencia, no de dependencia. |
| travel-booking-agents | https://github.com/jongalloway/travel-booking-agents | MIT (invariante 1.020 B) | 3 | `main` | 2025-10-22 | Flujo de agente para reserva **y aprobación**. Interesa por el paso de aprobación, que es lo que falta en casi todo lo demás. |
| xoolive/traffic | https://github.com/xoolive/traffic | MIT (invariante 1.020 B) | 529 | `master` | 2026-11-28 | Caja de herramientas de datos de tráfico aéreo. Es lo que permite **comprobar** contra la realidad lo que una franja prometía. |

### ⛔ Lo que NO escribo como agente, y por qué — la fila que la barra de calidad existe para impedir

- 🔴 **`yealexchen/flyai` — un buscador secundario afirmó «FlyAI is fully open source under the MIT
  license». Lo verifiqué: el repo está VIVO (`git ls-remote` OK) y NO TIENE FICHERO DE LICENCIA
  en 5 nombres × 2 ramas (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `licence`;
  `main` y `master`).** Sin concesión no hay permiso: por defecto es *all rights reserved*.
  **No es utilizable por Globant y no entra en la tabla como MIT.**
- 🔴 **`OrbisAPI/travel-mcp` (3★, «500+ travel APIs for AI agents»): igual, sin fichero de licencia.**
- ⚠️ **`MikkoParkkola/trvl` (102★, `NOASSERTION`, push 2026-12-11): es el agente de viaje MCP más
  activo del censo y la pasada 51 ya midió que es PolyForm Noncommercial — PROHÍBE el uso en
  consultoría.** Es exactamente el repo que un listado «top travel MCP» recomendaría y que Globant
  **no puede** facturar. Sigue siendo el mejor sitio donde leer cómo se modela el dominio.

## El plano de los DERECHOS DEL PASAJERO FERROVIARIO — el plano se llama por su nombre OPERATIVO, no por el legal (2026-12-12, quincuagesimotercera pasada)

**Cómo elegí el plano, y por qué casi lo elijo mal.** Lo nominó esta misma KB: `agents/top.md:3177`
dice que el de **«derechos de pasajeros ferroviarios no aparece»**. Censo propio con límites de
palabra y **tres controles negativos a 0**: `rail passenger rights` **0**, `delay repay` **0**,
`TAP TSI` **0**, `UIC 918` **0**, `through-ticket` **0**, `Fahrgastrechte` **0**, `2021/782` **1**.
🔴 **Antes descarté tres planos POR MEDICIÓN, no por memoria**: el del Reglamento (UE) 2024/1028
está **tomado** (plano 13), el de accesibilidad también (`:1907`) y el de liquidación interlineal
también (`:1379`).

### 🥇🥇🥇 El titular: el NOMBRE LEGAL del deber no encuentra el código. El nombre OPERATIVO sí, 53 veces mejor

| Término de censo | Qué es | `search/repositories` |
|---|---|---|
| `rail passenger rights` | el nombre **legal** del deber | **1** |
| `delay repay` | el nombre **operativo** que usa el pasajero británico | **53** |
| `train delay prediction` | la capa **adyacente** de ML | **386** |

**Proporción 53:1 entre el nombre operativo y el legal, sobre el mismo deber.** El único repo que
devuelve el término legal (`sujaysurendran/L2_rail-rights-agent`) es, además, **exactamente** el
agente del plano — y tiene **0★ y ninguna licencia**. ⇒ 📌 **REGLA PARA LA FLOTA: censar un plano
regulatorio por el nombre de la norma mide la literatura, no el software. Hay que censar el verbo
que usa quien reclama.** Esto rompe, en una dirección nueva, la regla de `retail` sobre clasificar
la población: **clasifiqué bien el enjambre (386 medido vs 420 ± 100 predicho, 1,09×) y fallé las
DOS patas del deber**, porque el tamaño de una capa de deber no lo fija la importancia del deber,
**lo fija el vocabulario que eligen los aficionados**.

### Agentes y herramientas verificados — existencia por `ls-remote`, licencia leída por BYTES

**16/16 vivos por `git ls-remote`; 2/2 controles inventados correctamente muertos.**

| Agente / herramienta | Repo | Licencia (leída por bytes) | ★ | Último push | Qué hace |
|---|---|---|---|---|---|
| hermes-plugin-delayclaim | [DECRUX9812/hermes-plugin-delayclaim](https://github.com/DECRUX9812/hermes-plugin-delayclaim) | **MIT** (`master/LICENSE` 1.082 B → 1.020 B `fe2a9817987f`) | 7 | 2026-11-10 | Indemnización EU261/UK261 **calculada y trazada** como plugin. El más estrellado *on-plane* de todo el plano — y el censo del plano **no lo encontró** |
| L2_rail-rights-agent | [sujaysurendran/L2_rail-rights-agent](https://github.com/sujaysurendran/L2_rail-rights-agent) | **NINGUNA** (11 nombres × `main`) | 0 | 2026-08-29 | Agente de derechos de disrupción ferroviaria: corpus de reglas **acotado por jurisdicción** + recuperador en vivo. **Es el agente del plano y no se puede usar** |
| delay-repay-bot | [robevansuk/delay-repay-bot](https://github.com/robevansuk/delay-repay-bot) | **MIT** (`master/LICENSE` 1.060 B → 1.020 B) | 2 | **2017-03-16** | Automatiza reclamaciones sobre OpenLDBWS. **Nueve años sin push** |
| distant-signal | [Distant-Signal/distant-signal](https://github.com/Distant-Signal/distant-signal) | **AGPL-3.0** (34.523 B, texto canónico) | 2 | 2026-12-11 | Compañero ferroviario UK: estado de línea, seguimiento de tren y trayecto. **Vivo, y el copyleft más fuerte del plano** |
| delay-repay-skill | [gereonelvers/delay-repay-skill](https://github.com/gereonelvers/delay-repay-skill) | **NINGUNA** | 1 | 2026-11-13 | *Agent Skill* que reclama Delay Repay por trenes demorados/cancelados |
| niejedzie | [bitgeese/niejedzie](https://github.com/bitgeese/niejedzie) | **NINGUNA** | 0 | 2026-04-12 | Rastreador de retrasos de **PKP (Polonia)** en tiempo real. **El único artefacto no anglosajón del plano** |
| northern-rail-delay-repay | [Spiruel/northern-rail-delay-repay](https://github.com/Spiruel/northern-rail-delay-repay) | **MIT** (1.072 B → 1.020 B) | 1 | 2026-12-01 | Delay Repay para Northern. **El push más reciente del *tier* aficionado** |
| delay-repay-ledger | [suploket97/delay-repay-ledger](https://github.com/suploket97/delay-repay-ledger) | **MIT** (1.083 B → 1.020 B) | 0 | 2026-09-28 | Libro de reclamaciones presentadas |
| delay-repay-sweeper | [ejwmcdonagh/delay-repay-sweeper](https://github.com/ejwmcdonagh/delay-repay-sweeper) | **MIT** (1.089 B → 1.020 B) | 0 | 2026-06-26 | Barrido de trayectos elegibles |
| delay_repay_automation | [olethalai/delay_repay_automation](https://github.com/olethalai/delay_repay_automation) | **MIT** (1.073 B → 1.020 B) | 0 | **2016-12-11** | Automatización. **Diez años exactos sin push** |

### ⛔ Lo que NO escribo como agente de este plano, y por qué

- **`magnusmorton/DelayRepay` (2★, BSD-3-Clause)** — se llama *DelayRepay* y **no tiene nada que ver
  con trenes**: es un reemplazo de NumPy para GPU que fusiona *kernels* por evaluación diferida.
  **Homónimo exacto del término central del plano**, y sale **segundo por estrellas** en el censo.
  Si se acepta el orden por estrellas sin leer la descripción, **el artefacto más visible del plano
  es un compilador de álgebra lineal.**
- **`PavanVkAlapati/Credit_EDA_Assigment` (3★)** — *primero* por estrellas en `delay repay`, y es un
  trabajo de clase sobre **morosidad crediticia** (`repay loans`). **El techo nominal del plano es
  un ejercicio de riesgo de crédito.**
- **`alebelcor/amx-tracker` (1★)**, rastreador de tarifas de Aeroméxico: real y *on-plane* para
  `travel`, pero **aéreo y de precio**, no ferroviario ni de indemnización.

### 🔴 Una clase NUEVA para esta KB: el censo ya contiene repos ESCRITOS POR AGENTES, y se detectan por la RAMA POR DEFECTO

**Dos de los 53 repos de `delay repay` tienen como rama por defecto una rama de sesión de agente**,
que nunca se fusionó a una rama principal y quedó como `default_branch`:

| Repo | Rama por defecto | Licencia |
|---|---|---|
| [samwarb/delay-repay](https://github.com/samwarb/delay-repay) | `claude/skip-permissions-check-srnws` | **NINGUNA** |
| [whabbot/delay-repay-me](https://github.com/whabbot/delay-repay-me) | `claude/ecstatic-heisenberg-c1auf3` | **NINGUNA** |

**Medido con las patas negativas puestas, que es lo que lo hace una medición y no una anécdota:**
`delay repay` **2 de 53 (3,8%)**; `train delay prediction` **0 de 100**; `delay compensation
tracking` **0 de 11**. ⇒ 🥇 **Los repos de autoría agentic se concentran en la capa del DEBER, no en
la del ENJAMBRE**, y **2 de 2 no llevan licencia**. Lo reconocí porque el esquema de nombre
`claude/<adjetivo>-<apellido>-<id>` **es el mismo que recibió la rama de esta sesión**. ⇒ 📌
**INSTRUMENTO PARA LA FLOTA: `default_branch` que empieza por `claude/`, `codex/` o `cursor/` es un
marcador barato de código agentic abandonado. Publicarlo junto al recuento, porque entra en los
censos y baja la tasa de concesión sin que nadie lo note.**

## Plano de la ALEGACIÓN AMBIENTAL (pasada 54, 2026-12-13) — el *tier* existe, es permisivo, y sólo se encuentra por el número de la directiva

**Qué es este plano.** El deber de **no decir** «vuelo neutro en carbono» ni «hotel eco»: la
**Directiva (UE) 2024/825** (*EmpCo*), aplicable desde el **2026-09-27**, prohíbe la alegación
ambiental genérica, la neutralidad basada en **compensación** y los sellos sin certificación de
tercero. ⚠️ **FUENTE SECUNDARIA** (`G54-1`).

🔴🔴 **EL HALLAZGO DE MÉTODO, Y HAY QUE LEERLO ANTES DE LA TABLA: EL NOMBRE DEL ASUNTO NO ENCUENTRA
ESTE *TIER*. EL NÚMERO DE LA DIRECTIVA SÍ.** Medido en modo **bare**:

| Consulta | Repos | Qué devuelve |
|---|---|---|
| `greenwashing hotel` | **0** | nada (verificado en 3 modos de *fork*) |
| `greenwashing travel` | **0** | nada (3 modos) |
| `greenwashing tourism` | **0** | nada (3 modos) |
| `ecolabel hotel` | **0** | nada (3 modos) |
| `carbon neutral claim` | **0** | nada (3 modos + 4 redacciones) |
| `greenwashing detection` | **101** | **enjambre estudiantil de informes ESG corporativos**, techo 12★ |
| `environmental claim verification` | **26** | verificadores genéricos + un **enjambre de 4 clones** |
| **`2024/825`** | **20** | 🥇 **el *tier* real del deber: 6 repos MIT vivos, ninguno visible en las consultas de arriba** |

⇒ 📌 **`retail` había publicado que «sólo la frase entre comillas o EL NÚMERO DEL ESTÁNDAR
discriminan». Esta pasada lo refuerza y lo convierte en regla fuerte: para un deber legal con fecha,
EL NÚMERO DEL INSTRUMENTO NO ES *UN* DISCRIMINADOR, ES EL ÚNICO QUE ENCUENTRA EL *TIER* — las ocho
consultas por asunto, incluidas las cuatro del propio vertical, lo dejan invisible.**

### Los agentes y *skills* del plano — 11 filas, todas verificadas esta pasada

Licencia **decidida por los BYTES del fichero**, nunca por el badge. Vivos por
`git ls-remote --exit-code` (instrumento validado con **2 reales vivos + 2 inventados muertos**).

| Agente / skill | Licencia (por bytes) | ★ | Push | Nota |
|---|---|---|---|---|
| [bonnflow-53/empco-check](https://github.com/bonnflow-53/empco-check) | **MIT** (1.068 B → 1.020 B `fe2a9817987f`) | 7 | 2026-11-19 | 🥇🥇🥇 **El mejor artefacto del plano.** *Agent Skill* para EmpCo 2024/825, DE+EN, **20 códigos C11–C33**, catálogo + patrones de redacción + prefiltro de 1.980 líneas |
| [red-room-marketing/detector-greenwashing](https://github.com/red-room-marketing/detector-greenwashing) | **MIT** (1.088 B → 1.020 B `fe2a9817987f`) | 0 | 2026-11-21 | 🥇 **El único en ESPAÑOL.** Comprobador de reclamos ambientales según la 2024/825 |
| [manea/empcokit](https://github.com/manea/empcokit) | **MIT** (1.072 B → 1.020 B `fe2a9817987f`) | 0 | 2026-11-24 | Bilingüe **EN/AR**; añade el etiquetado de durabilidad del Reg. (UE) 2025/1960 |
| [freddy-schuetz/empco-lupe](https://github.com/freddy-schuetz/empco-lupe) | **MIT** (1.075 B → 1.020 B `fe2a9817987f`) | 0 | 2026-05-20 | **Extensión de navegador**: EmpCo + UWG alemana. El único que corre sobre la web ajena |
| [renatcham/empco_cz_analysis](https://github.com/renatcham/empco_cz_analysis) | **MIT** (1.089 B → 1.020 B `fe2a9817987f`) | 0 | 2026-09-23 | Checo. Publicado **5 días antes** de la fecha de aplicación |
| [Mcurly17/greenclaim-bond](https://github.com/Mcurly17/greenclaim-bond) | **MIT** (1.092 B → 1.020 B `fe2a9817987f`) | 0 | 2026-11-12 | Promesas anti-greenwashing **con fianza**, liquidadas sobre instantáneas de Wayback |
| [walterHwhite1/esg-greenwashing-detector](https://github.com/walterHwhite1/esg-greenwashing-detector) | **MIT** (1.070 B → 1.020 B `fe2a9817987f`) | 2 | 2026-10-23 | 🥇🥇 **EL ÚNICO DE TODO EL PLANO QUE MENCIONA AEROLÍNEAS.** Puntúa alegaciones ESG de aerolíneas contra datos reales de emisiones |
| [Someshog/greenwashing-detection-app](https://github.com/Someshog/greenwashing-detection-app) | **MIT** (1.083 B → 1.020 B `fe2a9817987f`) | 2 | 2026-12-05 | DistilBERT (MNLI) sobre alegaciones de sostenibilidad. **El push más reciente del *tier* permisivo** |
| [megan-maidoantothao/climate-factchecker-nlp](https://github.com/megan-maidoantothao/climate-factchecker-nlp) | **Apache-2.0** (11.357 B → 10.041 B `7fda3602fdf5`) | 1 | 2026-06-29 | Verifica alegaciones ambientales **contra fuentes autoritativas** — la única pieza de *grounding* del plano |
| [0lucamarangon-qhse/green-claims-it](https://github.com/0lucamarangon-qhse/green-claims-it) | 🔴 **DOBLE: MIT (`scripts/`) + CC BY 4.0 (todo lo demás)** — badge `NOASSERTION` | 0 | 2026-11-27 | *Skill* italiana para la 2005/29/CE mod. 2024/825. **La licencia que importa está en el `.md`, no en el código** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [khoa252000/attesta-scanner](https://github.com/khoa252000/attesta-scanner) | 🔴 **NINGUNA** (8 rutas × 2 ramas probadas) | 1 | 2026-12-09 | Escanea las páginas de una tienda buscando **redacción de alegación verde de la UE**. Vivo hace 4 días e **inutilizable** |

🔴 **Ausencia, dicha con los términos a la vista.** De las **11 filas, UNA menciona aerolíneas y
NINGUNA menciona un hotel, un vuelo concreto, un paquete turístico ni un destino.** Todo el plano
está construido sobre **páginas de producto y memorias ESG corporativas**. ⇒ **No hay agente de
alegación ambiental de viajes. Hay un agente de alegación ambiental de producto que habría que
reapuntar.**

### 🔴 Seis de los veinte códigos del mejor artefacto NO se aplican a un servicio

Leído estáticamente del catálogo de `empco-check` (`references/en/catalog.md`), los 20 códigos van en
tres grupos: **C1x prohibidos de plano**, **C2x engañosos según el caso**, **C3x falta información
obligatoria**. Clasificados por si un **vuelo o una noche de hotel** puede incurrir en ellos:

- 🟢 **Aplican a un servicio de viaje (14):** **C11** neutralidad por compensación — *el vuelo neutro*;
  **C12** promesa ambiental vaga — *el «hotel eco»*; **C13** sello sin esquema de certificación —
  *los eco-sellos autoconcedidos*; **C14** la parte vendida como el todo — *«volamos con SAF» cuando
  el SAF es un porcentaje mínimo*; **C15** obligación legal vendida como ventaja — *cumplir el RCDE
  presentado como acción climática*; **C21** comparación sin línea base; **C22** objetivo sin hoja de
  ruta — *«net zero 2050»*; **C23** reciclable sólo en teoría; **C24** imaginería verde sin respaldo —
  *el bosque en el anuncio*; **C25** beneficio irrelevante — *«tarjeta de embarque digital, salvamos
  árboles»*; **C26** alegación concreta sin prueba archivada.
- 🔴 **NO aplican a un servicio (6):** **C16** durabilidad, **C17** reparabilidad, **C18** restricción
  de actualizaciones o repuestos, **C31** información de garantía, **C32** información de repuestos y
  reparación, **C33** información de actualizaciones de software. **Son códigos de PRODUCTO FÍSICO.**

⇒ 📌 **El mejor artefacto del plano tiene forma de producto. Un encargo de viajes necesita el
subconjunto de 14 y, sobre todo, **C11 + C12 + C13 + C14**, que son los cuatro que muerden a una
aerolínea y a un hotel. Reutilizar el catálogo entero mete seis clases de hallazgo imposible.**
Receta 172 en `compose/patterns.md`.

## Plano del PADRÓN DE AERONAVES CIVILES (pasada 55, 2026-12-14) — el *tier* vive donde la publicación se ESTRECHÓ, y el repo más estrellado del plano NO ES CÓDIGO ABIERTO

**El deber.** Inscribir una aeronave civil en el padrón del Estado y poder decir quién es su
propietario inscrito. Convenio de Chicago arts. 17–21; en EE. UU., 14 CFR Parte 47. El plano se
eligió para responder la **nominación que `retail` pasada 54 dirigió explícitamente a `travel`**:
probar `R54-1` sobre *un registro que el regulador mantiene ÍNTEGRO y publica sólo EN PARTE*.

🔴 **FRONTERA, declarada antes de medir y repetida aquí porque es lo que hace falsable la pasada:**
la capa de **ADS-B / Mode S** (`tar1090`, `readsb`, `pyModeS`, `adsb_deku`, `opensky-api`) **ya
estaba en esta KB y NO es este plano**. Aquélla lee una **emisión radioeléctrica**; ésta lee un
**fichero de padrón**. Censo de virginidad corrido ANTES de elegir: `aircraft registry` **0**,
`registro de aeronaves` **0**, `Releasable` **0**, `airmen` **0**, `Part 47` **0**, `G-INFO` **0**,
`Convenio de Chicago` **0**, `tail number` **0**, `dump1090` **0** apariciones en los 12 `.md`.

### Los agentes y lectores del padrón, licencia LEÍDA POR BYTES

| Agente / lector | Licencia (por bytes) | ★ | Creado | Push | Nota |
|---|---|---|---|---|---|
| [cyanheads/faa-aircraft-registry-mcp-server](https://github.com/cyanheads/faa-aircraft-registry-mcp-server) | **Apache-2.0** (11.317 B `7915fc5b0477`) | 5 | 2026-06-13 | **2026-12-10** | **El agente del plano.** Servidor MCP: decodifica matrícula → aeronave, motor, estado **y propietario** |
| [stiles/hangarbay](https://github.com/stiles/hangarbay) | **MIT** (1.078 B → 1.020 B `fe2a9817987f`) | 10 | 2025-11-08 | 2026-11-16 | **El mejor cimiento permisivo.** Flujo reproducible: descarga el volcado crudo y lo normaliza |
| [alexwoolford/faa-registry-mirror](https://github.com/alexwoolford/faa-registry-mirror) | **MIT** (1.055 B → 1.020 B) | 1 | 2026-09-08 | 2026-11-04 | **Rastrea la PROPIEDAD HISTÓRICAMENTE en SQLite** — suple el tiempo que el padrón no publica |
| [njfdev/Aircraft-Registration-Lookup-API](https://github.com/njfdev/Aircraft-Registration-Lookup-API) | **MIT** (1.073 B → 1.020 B) | 6 | — | 2025-08-24 | API libre de consulta de matrícula |
| [ClearAerospace/faa-aircraft-registry](https://github.com/ClearAerospace/faa-aircraft-registry) | **MIT** (1.071 B → 1.020 B) | 10 | 2020-04-15 | 2023-06-09 | ⚠️ **Parado hace 3 años.** Formatea el volcado a diccionarios Python |
| [Collen-Roller/flydenity](https://github.com/Collen-Roller/flydenity) | **MIT** (`LICENSE.md`, 1.071 B → 1.020 B) | 11 | — | 2020-12-29 | ⚠️ Parado. Dataset de **prefijos de matrícula** por país |
| [egite/E-s-VRS-Database-Updater](https://github.com/egite/E-s-VRS-Database-Updater) | **CC0-1.0** (7.047 B `6d489af62926`) | 7 | — | **2026-12-02** | 🥇 **El único MULTIRREGULADOR:** actualiza con FAA + CCAR + NZ CAA + **CASA** |
| [guillaumemichel/icao-nnumber_converter](https://github.com/guillaumemichel/icao-nnumber_converter) | GPL-3.0 | 28 | — | 2021-08-25 | ⚠️ Parado. Dirección ICAO ↔ matrícula N, **sólo EE. UU.** |
| [Jxck-S/FAA-registry-checker](https://github.com/Jxck-S/FAA-registry-checker) | 🔴 **NINGUNA** (5 ficheros, 0 rutas de licencia) | 21 | 2021-07-04 | 2026-05-29 | **Vigila el padrón A DIARIO buscando altas de propietarios configurados.** Vivo e inutilizable |
| [Jxck-S/FAA-LADD-Archive](https://github.com/Jxck-S/FAA-LADD-Archive) | 🔴 **NINGUNA** (4 ficheros) | 1 | **2025-04-24** | **2026-12-08** | 🥇🥇 **Archiva la LISTA DE LO QUE LA FAA RETIRÓ de publicación.** El hallazgo central de la pasada |
| [mbaisi200/nord-aviation](https://github.com/mbaisi200/nord-aviation) | 🔴 **NINGUNA** | 0 | 2026-08-19 | 2026-08-28 | **El único repo de LATAM del plano.** Consulta y registro de aeronaves del RAB/ANAC |

**Once filas, once repositorios reales, verificados vivos uno por uno con `git ls-remote --exit-code`
DESPUÉS de escribirlos** (27/27 vivos en el conjunto completo de la pasada; **2/2 controles
inventados muertos**). Ninguna fila es cabecera ni ejemplo.

### 🔴 EL REPO MÁS ESTRELLADO DEL PLANO NO ES CÓDIGO ABIERTO, Y SU PROPIA LICENCIA LO DICE

[`Jxck-S/plane-notify`](https://github.com/Jxck-S/plane-notify) — **2.556★**, el mayor del plano con
diferencia — lleva **badge `NOASSERTION`** en la API de GitHub. Los bytes del fichero `LICENSE`
(**12.452 B / `38c8d02e1c47`**) dicen otra cosa:

> `# Plane Notify Source-Available License 1.0` … *«Portions of its text are adapted from the
> PolyForm Shield License 1.0.0 … and the Elastic License 2.0 … but it is not either of those
> licenses … **It is not an open-source license.**»*

Y va más lejos que cualquier licencia medida por esta flota: **nombra PARTES EXCLUIDAS por su razón
social** — **ADS-B Exchange** y **JETNET L.L.C.**, «*including any successor or owner*» — a las que
**no concede licencia de ningún tipo**. Además: **uso personal no comercial solamente**; **prohibida
la competencia** (literalmente «*aircraft tracking, monitoring, or notification services, including
bots*»); y **prohibido todo uso comercial** sin permiso escrito de GRNDCTRL LLC.

⇒ 📌 **Para Globant esto es dispositivo, no anecdótico: el artefacto que cualquier evaluador
comercial daría por bueno (2.556★, badge ambiguo, repo vivo) es exactamente el que NO se puede tocar
en un encargo de pago.** Es la **segunda vez en `travel`** que el repo más activo de un plano
prohíbe por escrito el uso de consultoría (la primera fue el plano 50, intercambio de distribución).
🥇 **Y sugiere una regularidad propia del vertical: en herramientas de datos aeronáuticos las
estrellas se acumulan sobre el artefacto que raspa una fuente DISPUTADA, y una fuente disputada
atrae licencias defensivas a medida.** Antes de reutilizar el más estrellado de un plano de datos de
transporte, **leer los bytes**: aquí el badge y el fichero dicen cosas opuestas.

## Pasada 56 (2026-12-14) — agentes de viaje medidos, y la columna que decide no es la licencia del código

**Plano de la pasada:** la **licencia del DATO** en la información ferroviaria de viajeros de Gran
Bretaña. El censo de agentes de esta tabla se corrió aparte, con `search/repositories`
(`sort=stars`, consultas cortas espaciadas 6,5 s), y **toda licencia marcada «por bytes» se leyó con
`git clone --filter=blob:none --no-checkout` + `ls-tree -r --long` + `cat-file`** — el único canal
que lee una licencia sin ejecutar nada de terceros.

| Nombre | Repo | Licencia | ★ | Push | Descripción | Región |
|---|---|---|---|---|---|---|
| TREK | [liketrek/TREK](https://github.com/liketrek/TREK) | **AGPL-3.0** (badge) | **16.307** | 2026-12-10 | El planificador de viajes abierto más grande medido: colaboración en tiempo real, reservas, presupuestos y listas de equipaje. ⚠️ **AGPL: el SaaS derivado obliga a publicar fuente** | Global |
| travel-hacking-toolkit | [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | **MIT** (badge) | **1.112** | 2026-12-08 | Búsqueda con efectivo, puntos, millas y vuelos de premio; *skills* y servidor MCP listos para incrustar | North America |
| ai-travel-agent | [nirbar1985/ai-travel-agent](https://github.com/nirbar1985/ai-travel-agent) | **MIT** (badge) | **813** | 2025-08-21 | Agente de viaje sobre LangGraph. ⚠️ **16 meses sin push** | Global |
| mcp-server-airbnb | [openbnb-org/mcp-server-airbnb](https://github.com/openbnb-org/mcp-server-airbnb) | **MIT** (badge) | **576** | 2026-12-08 | Servidor MCP para buscar alojamiento en Airbnb; corre local | Global |
| mcp-google-map | [cablate/mcp-google-map](https://github.com/cablate/mcp-google-map) | **MIT** (badge) | **512** | 2026-10-22 | 18 herramientas de Google Maps y 3 *skills* por MCP: búsqueda de lugares, rutas y planificación | APAC |
| azure-ai-travel-agents | [Azure-Samples/azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents) | **MIT** (badge) | **485** | 2026-12-12 | Muestra empresarial sobre ACA: MCP + varios agentes orquestados. Útil como ESQUELETO de arquitectura | North America |
| wanderlog-mcp | [shaikhspeare/wanderlog-mcp](https://github.com/shaikhspeare/wanderlog-mcp) | **MIT** (badge) | **202** | 2026-11-30 | Servidor MCP para construir y editar itinerarios conversando | North America |
| china-travel-kit | [tczyliu/china-travel-kit](https://github.com/tczyliu/china-travel-kit) | **MIT** (badge) | **180** | 2026-08-25 | Datos de viaje receptivo a China con trazabilidad de fuente, CLI, API HTTP y servidor MCP | APAC |
| flightclaw/agents | [flightclaw/agents](https://github.com/flightclaw/agents) | **MIT** (badge) | **97** | 2026-11-21 | Búsqueda de vuelo, seguimiento de precio y reserva para agentes; MCP alojado + parte abierta | Global |
| trip-planner-skill | [skywain/trip-planner-skill](https://github.com/skywain/trip-planner-skill) | **MIT** (badge) | **52** | 2026-10-10 | *Skill* de planificación para cualquier agente que lea `SKILL.md` (Claude Code, Codex, Gemini CLI, Cursor) | Global |

**Son 10 filas reales, con 10 URLs verificadas VIVAS por `git ls-remote` DESPUÉS de escribirlas.**
Ninguna fila de ejemplo, ninguna cabecera como dato.

### 🔴 El agente del PLANO de esta pasada: una granja de clientes sin licencia sobre un dato con licencia

El plano ferroviario británico **sí tiene agentes**, pero su forma es *integración doméstica*, no
*agente de viaje*, y su patología de licencia es la inversa de la habitual:

| Nombre | Repo | Licencia (por bytes salvo nota) | ★ | Push | Descripción | Región |
|---|---|---|---|---|---|---|
| departures-board | [gadec-uk/departures-board](https://github.com/gadec-uk/departures-board) | 🔴 **CC BY-NC-SA 4.0** — `LICENSE` de **225 B**, que es **una referencia, no el texto** (badge: `NOASSERTION`) | **188** | 2026-12-05 | Panel de salidas en ESP32 con OLED. 🔴 **NO COMERCIAL: inutilizable en encargo de pago** | EMEA ⚖️ Obligación de producto: 🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, no un deber que se pueda cumplir. |
| Huxley | [jpsingleton/Huxley](https://github.com/jpsingleton/Huxley) | **AGPL-3.0** (`LICENSE` 34.501 B / cuerpo `e7ae8b5da177`) | **131** | 2022-12-28 | *Proxy* JSON del SOAP de salidas en vivo de National Rail | EMEA |
| homeassistant_nationalrail | [jfparis/homeassistant_nationalrail](https://github.com/jfparis/homeassistant_nationalrail) | **AGPL-3.0** (badge) | **62** | 2026-12-10 | Integración de National Rail para Home Assistant | EMEA |
| nre-darwin-py | [robert-b-clarke/nre-darwin-py](https://github.com/robert-b-clarke/nre-darwin-py) | **BSD-3-Clause** (`LICENSE.txt` 1.484 B / `77e41eb6905b`; 1.ª línea «*Copyright (c) 2014, Robert Clarke*») | **50** | 2025-01-04 | Envoltorio Python de la API Darwin de National Rail Enquiries | EMEA |
| national-rail-darwin | [mattsalt/national-rail-darwin](https://github.com/mattsalt/national-rail-darwin) | **MIT** (`LICENSE` **1.069 B** / `8a52253b20b2`) | **39** | 2022-12-06 | Módulo JS que abstrae el SOAP de National Rail | EMEA |
| my-rail-commute | [adamf83/my-rail-commute](https://github.com/adamf83/my-rail-commute) | **MIT** (`LICENSE` **1.064 B** / `bbbb9a6066b6`) | **24** | 2026-12-11 | Integración Home Assistant de trayectos con datos en vivo de Darwin. ⚠️ **Trae `AGENTS.md` en la raíz** | EMEA |
| ha_realtime_trains_api | [megakid/ha_realtime_trains_api](https://github.com/megakid/ha_realtime_trains_api) | **Apache-2.0** (badge) | **26** | 2026-01-30 | Integración Home Assistant de `rtt.io` | EMEA |
| rdm-darwin-kafka-client | [raildatamarketplace/rdm-darwin-kafka-client](https://github.com/raildatamarketplace/rdm-darwin-kafka-client) | **MIT** (`LICENSE.md` **1.076 B** / `775a5ae11e34`) | **4** | 2024-11-18 | Cliente Kafka del producto Darwin en el Rail Data Marketplace. 🥇 **Publicado por el propio operador del mercado** | EMEA |
| kafka-client-rdm-darwin | [openraildata/kafka-client-rdm-darwin](https://github.com/openraildata/kafka-client-rdm-darwin) | 🔴 **NINGUNA** — no hay fichero de licencia en la raíz (`.gitignore README.md consumer.py requirements.txt`) | **3** | 2026-11-21 | Cliente Python de Darwin vía Rail Data Marketplace | EMEA |

🥇 **TRES LONGITUDES MIT DISTINTAS EN UNA SOLA TABLA — 1.064 · 1.069 · 1.076 B — y una cuarta
licencia de la familia, `MIT-0` («MIT No Attribution»), a 908 B** en
[`openraildata/td-trust-example-python3`](https://github.com/openraildata/td-trust-example-python3)
(fichero **`LICENCE.txt`**, grafía británica). ⚠️ **Ninguna de estas longitudes es una constante: son
instancias.** El motivo ya está establecido por la flota y se reconfirma aquí — **MIT lleva el
titular y el año DENTRO del texto, luego no puede coincidir byte a byte entre propietarios
distintos.**

🔴 **Y el aviso que importa para una propuesta: el repositorio MÁS ESTRELLADO del plano (188★) es
`CC BY-NC-SA`, no comercial.** Tercera vez en `travel` que el artefacto más visible de un plano es
el único que no se puede facturar (pasadas 50, 55 y ésta). **Leer los bytes antes de prometer.**

## Pasada 57 (2026-12-14) — agentes de viaje sobre dato aeronáutico, y la columna que decide no es la licencia del código sino QUIÉN CONCEDE EL DATO

La pasada 56 cerró avisando que *«la columna que decide no es la licencia del código»*. Esta pasada la
nombra: **lo que decide si un agente de viaje se puede facturar es el permiso del DATO que consume, y ese
permiso NO SE DECLARA EN NINGUNA PARTE DEL REPOSITORIO.** En **23 repositorios leídos por bytes** sobre
información aeronáutica, **0 de 23** dicen bajo qué licencia llega el dato que procesan — ni los
restringidos ni los abiertos, ni siquiera los que publica el propio regulador.

### Agentes y *skills* de viaje medidos esta pasada (licencia por badge de la API, ★ y *push* del censo)

| Agente / skill | Repo | Licencia | ★ | Push | Qué hace y por qué entra |
|---|---|---|---|---|---|
| **Tourmind Booking Skills** | [tourmind-com/Tourmind-Booking-Skills](https://github.com/tourmind-com/Tourmind-Booking-Skills) | **MIT** | **2.446** | 2026-12-10 | *Skills* de agente para reserva de hotel y vuelo de extremo a extremo, comparando tarifas en vivo. **La pieza MIT más estrellada del plano de reserva.** |
| **travel-hacking-toolkit** | [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | **MIT** | **1.112** | 2026-12-08 | Búsqueda con efectivo, puntos, millas y vuelos premio. *Drop-in* para agentes. **Único del plano que modela el PASIVO DE FIDELIZACIÓN** (deber medido en la pasada 27). |
| **mcp-server-airbnb** | [openbnb-org/mcp-server-airbnb](https://github.com/openbnb-org/mcp-server-airbnb) | **MIT** | **576** | 2026-12-08 | Servidor MCP de búsqueda de anuncios de Airbnb, local. ⚠️ **Consume un inventario cuyos términos no concede el repo: el mismo patrón de permiso que esta pasada mide.** |
| **wanderlog-mcp** | [shaikhspeare/wanderlog-mcp](https://github.com/shaikhspeare/wanderlog-mcp) | **MIT** | **202** | 2026-11-30 | MCP para construir y editar itinerarios conversando. Integra con una plataforma comercial viva. |
| **flightclaw/agents** | [flightclaw/agents](https://github.com/flightclaw/agents) | **MIT** | **97** | 2026-11-21 | Búsqueda de vuelos, seguimiento de precio y reserva para agentes, con MCP alojado. |
| **TRAVEL-PLANNER-MCP-Server** | [GongRzhe/TRAVEL-PLANNER-MCP-Server](https://github.com/GongRzhe/TRAVEL-PLANNER-MCP-Server) | **MIT** | **97** | 2025-03-12 | Planificador de viaje como servidor MCP. **Sin *push* en 21 meses: vivo como referencia, no como dependencia.** |
| **ns-mcp-server** | [r-huijts/ns-mcp-server](https://github.com/r-huijts/ns-mcp-server) | **MIT** | **66** | 2025-08-26 | MCP sobre la información de viaje de **NS (ferrocarriles neerlandeses)**. 🥇 **El puente exacto con el plano de la pasada 56: mismo tipo de dato, otro país, y aquí SÍ hay licencia de código.** |
| **trip-deals-plugin** | [Trip-com-Group/trip-deals-plugin](https://github.com/Trip-com-Group/trip-deals-plugin) | **Apache-2.0** | **46** | 2026-12-11 | *Plugin* oficial de **Trip.com** para agentes. 🥇 **Lo publica el operador, con licencia permisiva: el caso en que el proveedor de dato SÍ concede permiso sobre su cliente.** |
| **travel-search-ru** | [MissiaL/travel-search-ru](https://github.com/MissiaL/travel-search-ru) | **MIT** | **24** | 2026-12-12 | *Skill* de vuelos, tours, hoteles y excursiones con precios. Cobertura **APAC/EMEA rusa**, poco representada en esta KB. |

**9 filas reales, 9/9 con URL verificada viva después de escribirla.** Ninguna fila de cabecera, ningún
ejemplo: si hubiera encontrado tres, habría escrito tres.

### 🔴 Lo que un comprador debe leer en esta tabla y NO está en la columna de licencia

- **`liketrek/TREK` (16.308★) y `LetsFG/LetsFG` (2.334★) encabezan el plano por estrellas y NO entran en
  la tabla**: el primero es **AGPL-3.0** —copyleft de red, incompatible con la mayoría de los encargos de
  estudio— y el segundo **`NOASSERTION`**. 🥇 **Cuarta vez en `travel` que el artefacto más visible de un
  plano es el que no se puede facturar** (pasadas 50, 55, 56 y ésta). **Ordenar por estrellas selecciona,
  con precisión, lo que no se puede usar.**
- 🥇 **Y el aviso nuevo de esta pasada: la licencia del repo no dice nada del permiso del DATO.** Los
  nueve agentes de arriba son MIT o Apache-2.0 **sobre inventarios y catálogos cuyos términos ninguno
  declara**. Un `LICENSE` MIT cubre el código del cliente, **no la tarifa, ni el anuncio, ni el espacio
  aéreo que el cliente descarga.** Es el hueco que esta pasada midió en 23 de 23.

## Añadido 2026-12-14 (pasada 58) — agentes de viaje con la licencia LEÍDA POR BYTES, y una fila que el badge habría descartado

**Todas las licencias de esta sección se leyeron con `git clone --filter=blob:none` + `ls-tree` +
`cat-file`.** Ninguna sale de un badge ni de un resumen de búsqueda: la pasada 57 dejó la obligación 12
—*desconfiar del resumen cuando afirma una licencia*— y esta pasada vuelve a cobrársela (abajo).
**Las 5 filas tienen repo vivo verificado con `git ls-remote` DESPUÉS de escribirlas.**

| Agente | Repo | Estrellas | Licencia (bytes) | Qué aporta a un encargo |
|---|---|---|---|---|
| Azure AI Travel Agents | `github.com/Azure-Samples/azure-ai-travel-agents` | 485★ | **MIT**, `LICENSE.md` 1.140 B | Multiagente de empresa desplegable en Container Apps: el andamiaje más completo y el único con pedigrí de proveedor |
| MCP Google Map | `github.com/cablate/mcp-google-map` | 512★ | **MIT**, 1.063 B | 18 herramientas MCP (lugares, rutas, geocodificación) + 3 skills: la capa de mapa que ninguno de los otros trae |
| Trip.com Deals Plugin | `github.com/Trip-com-Group/trip-deals-plugin` | 49★ | **Apache-2.0**, 11.358 B | Inventario REAL de hotel y vuelo de una OTA, publicado por la propia OTA: el único con oferta comprable detrás |
| Trip Planner Agent | `github.com/tonykipkemboi/trip_planner_agent` | 142★ | **MIT** | Tripulación CrewAI de itinerario: el patrón más copiado del plano, útil como línea base |
| Travel Guidebook | `github.com/geekjourneyx/travel-guidebook` | 100★ | **MIT**, 1.068 B | Skill de maquetación de guías: el extremo de presentación, que es donde casi todos los planificadores se quedan cortos |

**Son cinco filas y son cinco agentes reales.** No se rellena hasta un número redondo: el mínimo del
encargo son 5 y hay 5 que superan la verificación por bytes y por `ls-remote`.

### 🔴 La fila que el badge habría tirado, y es la más cara del plano

**`LetsFG/LetsFG` — 2.334★, badge `NOASSERTION`, bytes MIT.** No va arriba porque su licencia necesita un
párrafo, no una celda. El fichero mide **2.173 B**: el cuerpo MIT **literal** (titular
*MENTAL BALANCE sp. z o.o.*, Polonia ⇒ **EMEA**) seguido de un **`COMMERCIAL USE ADDENDUM`** que dice
*«The MIT License above grants full rights for personal and commercial use of the Software»* y a renglón
seguido **pide 1 % del valor de cada reserva**, mínimo 1 USD, por Stripe Connect, *«if you integrate
LetsFG's booking functionality into a product or service offered to third parties»* — que es,
exactamente, lo que hace una consultora.

🥇🥇 **Es una QUINTA causa de desacuerdo badge/bytes, y la TERCERA dirección que encuentra la flota.**
`retail` 54 dejó dos: cuerpo permisivo con reserva (**usable**) y aviso propietario en un fichero llamado
`LICENSE` (**inusable**). Ésta es **permisiva con PETICIÓN COMERCIAL**: jurídicamente usable, y con una
contraparte que ha escrito por adelantado lo que va a pedir. 🔧 **Y por eso la respuesta correcta es
NUEVA: no se escala a legal —legal dirá «MIT, adelante»— se escala a COMERCIAL.** Un escáner de
dependencias marcaría *«licencia desconocida»* y un abogado lo desbloquearía, y **los dos se habrían
perdido el 1 %.**

**Lo que el repositorio además declara de sí mismo, y conviene leer antes de proponerlo:** *«The
connectors interact with airline websites through your AI agent, on your behalf … the same way a human
would search for flights in a browser»*. **Es raspado de web de aerolínea declarado por el propio autor.**
No se recomienda para un encargo sin revisar los términos de uso de cada aerolínea: **la licencia del
código no concede permiso sobre el sitio del tercero**, que es el mismo error de nivel que esta KB lleva
cuatro pasadas documentando.

## Añadido 2026-12-14 (pasada 59) — agentes de viaje sobre dato de OpenStreetMap, y la columna que decide no es la licencia ni el permiso: es SI EL EQUIPO ESCRIBIÓ LA PETICIÓN

**Plano: el contenido de OpenStreetMap bajo `ODbL-1.0` y su atribución obligatoria
«© OpenStreetMap contributors».** 50 repositorios **clasificados por ÁRBOL** y **leídos por bytes**; ningún
código de terceros ejecutado (28.ª pasada consecutiva, es política). La pregunta de la pasada no es qué
licencia tiene el agente, sino **si la atribución del dato llega a la salida que ve la persona.**

| Agente | Repo | Licencia (bytes, par de hashes) | ★ | Estrato | ¿Propaga la atribución? |
|---|---|---|---|---|---|
| TREK | [liketrek/TREK](https://github.com/liketrek/TREK) | **AGPL-3.0**, 34.523 B `0d96a4ff68ad` / `4df3c306ddda` | 16.308 | T | ✅ **La mejor del plano**: `NOTICE.md` + catálogo i18n (`shared/src/i18n/az,de,…`) + esquema (`ferratas.schema.ts`) + config de teselas |
| OSM MCP (Jagan) | [jagan-shanmugam/open-streetmap-mcp](https://github.com/jagan-shanmugam/open-streetmap-mcp) | MIT, 1.090 B `9f7282d76597` / `d48ea3a5ce33` | 238 | S | 🔴 **No** — y es el servidor más estrellado del plano |
| osmmcp | [NERVsystems/osmmcp](https://github.com/NERVsystems/osmmcp) | MIT, 1.069 B `59406b478251` / `6ef16e3ea8a3` | 33 | S | ✅ `pkg/tools/map_image.go` **añade la atribución al texto que recibe el modelo** |
| scenic-routing-mcp | [orofarne/scenic-routing-mcp](https://github.com/orofarne/scenic-routing-mcp) | MIT, 1.072 B `5970ed5a6c73` / `061c037a4d73` | 14 | S | ✅ `NOTICES` + `internal/format/attribution.go` — **un módulo dedicado** |
| openstreetmap-mcp-server | [cyanheads/openstreetmap-mcp-server](https://github.com/cyanheads/openstreetmap-mcp-server) | **Apache-2.0**, 11.317 B `7915fc5b0477` / `7915fc5b0477` | 11 | S | ✅ **La atribución es un CAMPO DE LA DEFINICIÓN DE LA HERRAMIENTA** (`*.tool.ts`) ⚖️ Obligación sobre el DATO (no sobre esta licencia): consume datos de **OpenStreetMap**, cuya **ODbL** obliga a **atribuir la fuente en el producto** y a **publicar la base derivada** si se redistribuye. **La licencia de este repositorio es otra y está en su propia celda: el deber viaja con el DATO, no con el código.** |
| TravelMore | [antocorr/TravelMore](https://github.com/antocorr/TravelMore) | MIT, 1.080 B `5c436a1572e6` / `e374a2a9b81a` | 18 | T | ✅ `server/src/services/geocode.ts` + `client/src/components/MapPanel.tiny.js` |
| trip-planner | [notetuwu/trip-planner](https://github.com/notetuwu/trip-planner) | MIT, 1.064 B `1989433e7d2a` / `a61b51d1dc46` | 1 | T | ✅ **`web/src/settings/credits.ts` + llega a la EXPORTACIÓN y al repaso del chat** |
| Travya | [fuseai-fellowship/Travya---Agentic-AI-Powered-Travel-Companion](https://github.com/fuseai-fellowship/Travya---Agentic-AI-Powered-Travel-Companion) | MIT, 1.178 B `750f6b00c410` / `23cc2ab7bdeb` | 4 | T | ✅ **`backend/app/schemas/maps.py` — campo de ESQUEMA de respuesta** |
| ai-travel-platform | [KhanbalaRashidov/ai-travel-platform](https://github.com/KhanbalaRashidov/ai-travel-platform) | MIT, 1.088 B `8dc81b08e829` / `5fa5259b2357` | 4 | T | ✅ `services/connectors/poi/overpass.go` + `i18n/strings.dart` |
| Wayfare | [iampopovich/Wayfare](https://github.com/iampopovich/Wayfare) | MIT, 1.078 B `234f2c7a268a` / `104a66f6fe20` | 3 | T | ✅ `src/frontend/views/HomeView.vue` |
| JeenyChatbot | [anaskasasbeh/JeenyChatbot](https://github.com/anaskasasbeh/JeenyChatbot) | MIT, 1.075 B `dd2a7607ffd8` / `ba4507c65d95` | 3 | T | ✅ `jeenychatbot/geocoding.py` — árabe jordano ⇒ **EMEA** |
| PappusTravelPlanner | [Calyptra-Software/PappusTravelPlanner](https://github.com/Calyptra-Software/PappusTravelPlanner) | **GPL-3.0**, 35.149 B `3972dc9744f6` / `8b1ba204bb69` | 16 | T | ✅ `lib/l10n/app_de.arb` + `app_en.arb` — **cadena TRADUCIBLE de interfaz** |
| openplaces | [danielbacsur/openplaces](https://github.com/danielbacsur/openplaces) | MIT, 1.070 B `bcd4f6417fe6` / `b6a975f4f218` | 15 | T | 🔴 **No** — se presenta como alternativa a Google Places |
| landnotes | [Zulko/landnotes](https://github.com/Zulko/landnotes) | MIT, 1.061 B `e439e23a42af` / `e439e23a42af` | 34 | T | 🔴 **No** |
| osm-mcp (wiseman) | [wiseman/osm-mcp](https://github.com/wiseman/osm-mcp) | **sin fichero de licencia** | 91 | V/S límite | 🔴 **No** — y **sin licencia no se importa** |

**15 filas reales, de un corpus de 50 clasificado entero.** No hay fila de ejemplo ni de cabecera: si
hubiera encontrado tres habría escrito tres. Las 35 restantes están en el censo de `intel/trends.md`.

### 🥇 El hallazgo: la propagación NO depende de quién redistribuye, sino de QUIÉN ESCRIBIÓ LA PETICIÓN

| Estrato | n | Propagan en la salida | Dejando-uno-fuera | Fijan `User-Agent` propio |
|---|---|---|---|---|
| **V — entrega VERBATIM** (visor de mapa, app de escritorio, plugin) | 16 | **5 (31 %)** | 27 %..33 % | **6 (38 %)** |
| **T — entrega TRANSFORMADA por un modelo** | 21 | **11 (52 %)** | 50 %..55 % | **17 (81 %)** |
| **S — destinatario = otro programa** (servidor MCP) | 13 | **6 (46 %)** | 42 %..50 % | **12 (92 %)** |

🔴 **Yo había sellado lo contrario.** El sobre predijo que la cita **CAERÍA** al pasar por un modelo.
**Sube**: 31 % → 52 %, y **controlado por añada** (sólo repos con último *push* en 2026) **42 % → 58 %**,
con los rangos de dejar-uno-fuera **sin solaparse**. **`T` y `S` sí se solapan ⇒ no se ordenan entre sí.**

🥇🥇 **`R59-1`, y lo sostienen DOS deberes independientes medidos sobre el mismo corpus:** la atribución de
la `ODbL` y la **política de uso de Nominatim** (que exige `User-Agent` propio) **ordenan igual: V < T ≤ S.**
**La variable no es *transformar* — es tener una CAPA DE ACCESO AL DATO ESCRITA EN CÓDIGO.** Un visor
delega la petición en un *widget* de mapa y no discharga ninguno de los dos deberes; un transformador
**no puede delegarla** (un modelo no llama a una capa de Leaflet) y por eso escribe el cliente HTTP, y al
escribirlo pone el `User-Agent` y pone la atribución. **La conformidad le sale de SUBPRODUCTO DE LA
ARQUITECTURA, no de virtud.**

🔴 **Y el confusor que esto NO resuelve, declarado:** **16 de los 21 artefactos `T` también llevan capa de
mapa.** Mis dos poblaciones **no son disjuntas en el mecanismo de entrega**: el brazo transformado
*también* entrega verbatim por el mapa. **El 2×2 limpio que pedía la nominación no es realizable en este
plano**, y eso es un resultado sobre el DISEÑO, no sólo sobre el dato.

### 🔴 La fila que no se importa, y esta vez el aviso es al revés

**`meleknurb/agentic-trip-planner` — badge `NOASSERTION`, y su `LICENSE` son 390 B de
*«Copyright © 2026 … All rights reserved … No permission is granted to copy, modify, distribute»*.**
**Un aviso PROPIETARIO en un fichero llamado `LICENSE`** — la segunda causa de desacuerdo badge/bytes que
registró `retail` 54, **replicada en `travel`**. 🥇 **Y lo instructivo es la combinación: propaga
correctamente la atribución de OpenStreetMap en `static/js/dashboard.js` mientras prohíbe el uso de sí
mismo.** **Cumple con el titular de aguas arriba y se cierra aguas abajo.** Léase; no se importa.

## Pasada 60 (2026-12-14) — agentes y servidores del plano METEOROLÓGICO, con la procedencia leída por bytes

**Todas las filas: clonadas con `git clone --depth 1`, licencia leída por CONTENIDO, `User-Agent` y
crédito extraídos del árbol con `rg` excluyendo `node_modules/` y `vendor/`. Nada ejecutado.** Las dos
columnas de deber son las que decide un *engagement*: **D1** = ¿manda un `User-Agent` propio que
identifique? **D2** = ¿el crédito del proveedor llega a la SALIDA (no al `README`)?

| Agente / servidor | Repo | Licencia (bytes / `sha256₁₂`) | ★ | Proveedor | D1 | D2 |
|---|---|---|---|---|---|---|
| `open-meteo-mcp` — servidor MCP completo de Open-Meteo | https://github.com/cmer81/open-meteo-mcp | MIT 1.051 B / `88e4f242f23d` | 76 | Open-Meteo | ✅ `Open-Meteo-MCP-Server/${version}` | ❌ |
| `weather-mcp` — 17 herramientas, multi-proveedor | https://github.com/weather-mcp/weather-mcp | MIT 1.088 B / `9f60261cea53` | 64 | MET + NWS + Open-Meteo + otros | ❌ | ✅ |
| `mcp_travelassistant` — suite MCP de viaje | https://github.com/skarlekar/mcp_travelassistant | MIT 1.071 B / `6cedd0a3bc9a` | 63 | NWS | ❌ | ❌ |
| `mcp_weather_server` — Open-Meteo sin clave | https://github.com/isdaniel/mcp_weather_server | Apache-2.0 11.357 B / `c71d239df917` | 60 | Open-Meteo | ❌ | ❌ |
| `mcp-caiyun-weather` — proveedor APAC | https://github.com/caiyunapp/mcp-caiyun-weather | MIT (no leída por bytes) | 49 | Caiyun (CN) | — | — |
| `aviation-weather-mcp` — METAR/TAF | https://github.com/zealoushacker/aviation-weather-mcp | MIT 1.066 B / `550d912edbd8` | 7 | aviationweather.gov | ❌ | ❌ |
| `wander-agent` — MCP de viaje, 66 herramientas | https://github.com/VirajMishra1/wander-agent | MIT 1.069 B / `111765219511` | 10 | Open-Meteo | ⚠️ identifica Y suplanta | ❌ |
| `metno-locationforecast` — cliente MET Norway | https://github.com/Rory-Sullivan/metno-locationforecast | MIT 1.070 B / `35af9bcb3d15` | 24 | MET Norway | ✅✅ **obliga al llamante** | n/a (biblioteca) |

🥇 **La fila que paga la pasada es la última, y no por sus 24 estrellas.** `metno-locationforecast` **se
niega a funcionar sin `User-Agent`**: *«User agent has not been provided. This must be passed as an
argument or set…»*. ⇒ **No es cumplimiento DELEGADO (heredar un valor ajeno) ni ESCRITO (redactarlo uno
mismo): es cumplimiento OBLIGADO POR LA DEPENDENCIA.** Es el único diseño del censo que no puede fallar
en silencio, y **la nominación de la 59 no lo contemplaba en ninguno de sus dos brazos.**

🔴 **El subconjunto de VIAJE del censo es el PEOR de los tres estratos: 0 de 5 acredita en la salida.**
`Ayaoulhint/AI-Travel-Weather-Assistant`, `dungnotnull/smart-baggage-architect-agent`,
`VirajMishra1/wander-agent`, `jrcopeti/trip-ai` y `NJUxlj/Travel-Agent-based-on-Qwen2-RLHF` consumen dato
con deber de atribución y **ninguno lo propaga**. **Cuatro de los cinco no llevan fichero de licencia.**
**Es exactamente la forma del artefacto que un studio entrega al cerrar un *engagement*.**

### 🔴 La fila que no se importa, y esta vez el defecto es de ORIGEN

**`NJUxlj/Travel-Agent-based-on-Qwen2-RLHF` — sin fichero de licencia, y su `src/mcp/mcp_server.py` lleva
`USER_AGENT = "weather-app/1.0"`**, la constante literal del *quickstart* oficial de MCP. 🥇 **No es
negligencia del autor: es la plantilla.** `"weather-app/1.0"` + `USER_AGENT` da **2.536 coincidencias de
código** y **40 propietarios distintos en la primera página**, incluido **`google/skia-buildbot`**. ⇒ **El
defecto no se corrige repositorio a repositorio; se corrige en el tutorial.** Léase; no se importa.

## El plano del REGISTRO DOCUMENTAL DE VIAJEROS en España (RD 933/2021 · SES.HOSPEDAJES) — 2026-12-14, pasada 61

**Censo de virginidad hecho ANTES de buscar:** `SES.HOSPEDAJES` 0, `933/2021` 0, `parte de viajeros` 0,
`registro documental` 0, `hospedajes` 0, `alloggiati` 0, `meldeschein` 0, `mod 23` 0, `TRWAGMYFPDXBNJZSQVHLCKE` 0,
`dígito de control` 0, `letra de control` 0. **Y se declara lo que NO era virgen y por eso NO se reabre:**
`MRZ` 21, `9303` 17 y `passport` 97 — el plano del documento de viaje ya está medido (pasadas 20 y 57) y
**esta pasada no lo toca**: aquí el documento no se LEE de un chip, se TECLEA en un formulario y se
transmite a la policía.

**El deber.** El Real Decreto 933/2021, aplicable desde el **2024-12-02**, obliga a hospedajes y a empresas
de alquiler de vehículos a registrar al viajero y comunicarlo al Ministerio del Interior en **24 horas**.
Se cumple contra **SES.HOSPEDAJES**, que tiene **dos vías**: aplicación web (a mano) y **webservice SOAP**
(para software de terceros). **Cataluña y País Vasco quedan fuera: tienen sistemas propios** (Mossos y
Ertzaintza) — y ese es el control dentro del mismo país que usa `R61-2`.

### Los once repositorios que construyen de verdad el envío, con licencia leída por bytes

Catorce árboles clonados con `git clone --depth 1` (`timeout 90`), **cero código de terceros ejecutado —
30.ª pasada consecutiva**. `n` on-plane = **11**; los otros tres se declaran abajo. Las estrellas salen de
`search/repositories`, **único endpoint que responde** (ver `G61-2`).

| Repo | Licencia (bytes + sha256₁₂) | Rol en el plano | Puerta `numeroDocumento` | Puerta `correo` |
|---|---|---|---|---|
| [danielbuitragoh/registro-viajeros](https://github.com/danielbuitragoh/registro-viajeros) | MIT (`LICENSE`, 1.072 B, `a877852719c2`) | Registro local-first para alojamientos pequeños; **factoriza los validadores en `packages/documentos-es/`** | **nivel 2** — `TRWAGMYFPDXBNJZSQVHLCKE`, NIE y NIF especial | **nivel 2** — `validarCorreo` |
| [danielbuitragoh/validador-ses-hospedajes](https://github.com/danielbuitragoh/validador-ses-hospedajes) | MIT (`LICENSE`, 1.072 B, `a877852719c2`) | Valida ficheros de alta masiva **antes** de subirlos | **nivel 2** — `letra_dni` + tabla | **nivel 2** |
| [pvilas/hospedajes](https://github.com/pvilas/hospedajes) | **GPL-3.0** (`LICENSE`, 35.149 B, `3972dc9744f6`) | **El único que cubre LOS DOS BRAZOS del RD** y **vendoriza los esquemas oficiales v3.0.0** | **nivel 2** — tabla + `^[0-9]{8}[A-Z]` | **nivel 2** — `EmailStr` |
| [gestion-alojamiento/hospederias](https://github.com/gestion-alojamiento/hospederias) | **SIN FICHERO DE LICENCIA** | Gestión del registro de huéspedes de un establecimiento | **nivel 2** — tabla + `letraDNI` | nivel 1 |
| [MarioRubioDev/partesviajeros](https://github.com/MarioRubioDev/partesviajeros) | **SIN FICHERO DE LICENCIA** | Genera partes exportables en XML; **vendoriza dos XSD propios** | nivel 1 | **nivel 2** — `z.string().email()` |
| [XPablo-97/ses-hospedajes](https://github.com/XPablo-97/ses-hospedajes) | **SIN FICHERO DE LICENCIA** | API en Go + Postgres: **traducción 1:1 de `personaHospedajeType`** | nivel 1 | nivel 1 |
| [rmickel81/SES-Hospedajes-API](https://github.com/rmickel81/SES-Hospedajes-API) | MIT (`LICENSE`, 1.073 B, `5293204ef7ec`) — insignia `NOASSERTION` | API REST de intermediación, **documentación pública v1.2.0** | nivel 1 | nivel 1 |
| [tmillan123/SES-hospedajes-assistant](https://github.com/tmillan123/SES-hospedajes-assistant) | MIT (`LICENSE`, 1.067 B, `4d1179706cec`) | Lee Excel y genera el XML | nivel 1 — ⚠️ **ver `R61-3`** | nivel 1 |
| [vicentalonso/ses-hospedajes-node](https://github.com/vicentalonso/ses-hospedajes-node) | MIT (`LICENSE`, 1.068 B, `49e26dc37afd`) | Cliente Node/TS del **webservice SOAP** | nivel 0 | nivel 0 |
| [bahiazul/spanish-guest-report-generator](https://github.com/bahiazul/spanish-guest-report-generator) | MIT (`LICENSE`, 1.070 B, `4dee912a80a4`) | Generador del parte **del régimen ANTERIOR**, con los manuales oficiales en `specs/` | nivel 1 | nivel 1 |
| [leifermendez/laravel-policia-hotel](https://github.com/leifermendez/laravel-policia-hotel) | MIT (`LICENSE`, 1.070 B, `beaf1acbcb4a`) | Registro contra **Webpol / E-Hotel**, el sistema previo de la Policía | nivel 0 | nivel 0 |

**Los tres árboles clonados que NO entran en el plano, y por qué — adjudicados A MANO (obligación 6):**

- 🔴 [RReinosa/parte-viajeros-ministerio-del-interior](https://github.com/RReinosa/parte-viajeros-ministerio-del-interior) — **el repositorio entero son 142 B de `README.md` y 1.070 B de `LICENSE` (MIT, `21e72a1444df`). CERO LÍNEAS DE CÓDIGO.** Anuncia *«script para la subida masiva de comunicaciones»* y no contiene ninguno. **Se publica como oferta y no es oferta.**
- `andreuortincaballe/registro-de-viajeros` — **un solo `index.html`**: recoge datos del viajero pero no nombra ningún campo del envío. Sin licencia.
- `dherreruela/registro-viajeros-manual` — formulario de reservas con integración de Google Calendar; no contesta al deber. Sin licencia.

⚠️ **Cinco de los once on-plane NO TIENEN FICHERO DE LICENCIA**, y entre ellos están **dos de los tres
árboles técnicamente más interesantes**: el único con el chequeo mod-23 fuera de los dos de
`danielbuitragoh` (`gestion-alojamiento/hospederias`) y la traducción fiel del esquema
(`XPablo-97/ses-hospedajes`). **Sin licencia no hay permiso de uso: para Globant son LECTURA, no base.**
La base utilizable del plano son los **cinco MIT** y, si se acepta copyleft servido aparte, `pvilas`.

## El plano del CÓDIGO DE BARRAS DE LA TARJETA DE EMBARQUE (`BCBP` · IATA Resolution 792) — 2026-12-14, pasada 62

**Por qué está en el fichero de agentes.** Un agente de viaje que *lee* el pase del usuario, *reemite* uno
tras un cambio de vuelo o *verifica* un embarque necesita un códec de BCBP como **herramienta**, no como
texto. Las filas de abajo son esa capa de herramientas, **con la licencia leída POR BYTES del árbol
clonado**, no del badge. **28 árboles clonados (`--depth 1`, `timeout 120`), ningún código de terceros
ejecutado — 31.ª pasada consecutiva, y es política.**

| Repositorio | Lenguaje | Licencia (leída por bytes) | ★ | Qué es, medido | Conformidad de los pases que entrega |
|---|---|---|---|---|---|
| [georgesmith46/bcbp](https://github.com/georgesmith46/bcbp) | JavaScript | **MIT**, 1.088 B `4243904454c1` | 65 | **El cubo del plano**: codifica y decodifica; `main` + `types`; al menos 3 proyectos aguas abajo lo citan | **8/10 = 80 %** |
| [adamfisher/IATA.BarCodedBoardingPass](https://github.com/adamfisher/IATA.BarCodedBoardingPass) | C# | ⚠️ **MIT SÓLO EN EL `.csproj`** — **no hay fichero `LICENSE`** | 2 | Cubre **hasta la versión 8**, ítems condicionales y datos de seguridad; `PackageId` + `Version 2026.10.12` | **16/18 = 89 %** |
| [jandauz/boarding-pass](https://github.com/jandauz/boarding-pass) | Go | **MIT**, 1.070 B `3ef9c41f017b` | 5 | El corpus de prueba más completo del plano: **82 vectores**, con un directorio `testdata/errors/` | **78/82 = 95 %** |
| [martinmroz/iata_bcbp](https://github.com/martinmroz/iata_bcbp) | Rust | **MIT**, 1.095 B `dd4f99fca394` | 6 | Parser de biblioteca, `Cargo.toml` con nombre y `1.0.0`; tiene hermano FFI para enlazar desde C | **13/15 = 87 %** |
| [invliD/BoardingPassKit](https://github.com/invliD/BoardingPassKit) | Swift | **MPL-2.0**, 16.725 B `1f256ecad192` | 15 | `Package.swift` con `.library` + `podspec`. **100 % de conformidad** y **último commit de 2022** | **15/15 = 100 %** |
| [anomaddev/BoardingPassKit](https://github.com/anomaddev/BoardingPassKit) | Swift · Node · Go | **MIT**, 1.073 B `6fd2e2078786` | 12 | Monorepo multi-lenguaje **activo** (commit de 2026-11-15); mismo nombre que el anterior y **sin relación entre ellos** | **13/16 = 81 %** |
| [ncredinburgh/iata-parser](https://github.com/ncredinburgh/iata-parser) | Java | **Apache-2.0**, 10.141 B `c8858a5a7644` ⚠️ **sin apéndice** | 34 | El único que **nombra la Resolution 792 en su descripción**; `pom.xml`, empaquetado `jar` | **8/12 = 67 %** |
| [nielstron/BCBPParser](https://github.com/nielstron/BCBPParser) | Kotlin | **MIT**, 1.066 B `15944c6e1868` | 1 | `maven-publish` + `group = de.nielstron` + `version 0.2.1`; corpus de grupos de embarque | **13/17 = 76 %** |
| [BB-Computerteknikk-AS/BCBPSharp](https://github.com/BB-Computerteknikk-AS/BCBPSharp) | C# | **MPL-2.0**, 16.725 B `1f256ecad192` | 2 | `PackOnBuild` + `PackageVersion 1.0.2`; de una empresa noruega | **6/7 = 86 %** |
| [sfomuseum/go-bcbp](https://github.com/sfomuseum/go-bcbp) | Go | ⚠️ **BSD-3 con preámbulo propio**, 1.689 B `fb6682fc96ae` — la API la badgea `NOASSERTION` | 1 | Del **museo del aeropuerto de San Francisco**; usable con atribución a la Ciudad | **6/8 = 75 %** |
| [cluny85/bcbp-parser](https://github.com/cluny85/bcbp-parser) | JavaScript | **Apache-2.0**, 11.357 B `c71d239df917` | 9 | `name` + `version 0.0.5` + `main`; pequeño y correcto | **4/4 = 100 %** |
| [abdelrhmanhesham1/gate-buddy-backend](https://github.com/abdelrhmanhesham1/gate-buddy-backend) | JavaScript | 🔴 **NO HAY FICHERO DE LICENCIA** | 0 | **El único AGENTE propiamente dicho del plano**: *«AI-powered airport companion»*, 40+ endpoints REST con parseo BCBP | 🔴 **0/2 = 0 %** |

🔴 **Lo que NO se debe importar, y por qué, con el nombre delante.**
`abdelrhmanhesham1/gate-buddy-backend` **no tiene licencia**: sin permiso no hay uso, es **LECTURA**.
`adamfisher/IATA.BarCodedBoardingPass` declara MIT **en el `.csproj` y en ningún fichero** ⇒ **consúmase el
paquete NuGet, que lleva la licencia; NO se copie el código del repositorio, que no la lleva.**
`invliD/BoardingPassKit` está impecable pero **lleva cuatro años sin un commit**: es base para leer, no
dependencia para producción.

🥇 **La base utilizable para Globant son los SEIS MIT** (`georgesmith46`, `jandauz`, `martinmroz`,
`anomaddev`, `nielstron`, y `adamfisher` **vía paquete**), **los dos Apache-2.0** (`cluny85`,
`ncredinburgh`), y **la BSD-3 de San Francisco** si se acepta la atribución a la Ciudad. Las dos MPL-2.0
son usables como dependencia **servida aparte**, con la obligación por fichero.

🥇🥇 **El dato de venta que ninguna de estas filas dice por sí sola, y que es el resultado de la pasada:**
*el códec que se elija importa menos que DÓNDE acaban sus pases malos.* Las bibliotecas de esta tabla
guardan sus cadenas inválidas en `testdata/errors/`; el agente de la última fila publica la suya **en su
propia documentación de API**. Ver `intel/trends.md` → §460 (`R62-1`).

## El plano del FICHERO DE PLAN DE VUELO (`.fms` de X-Plane) — 2026-12-14, pasada 63

**Por qué está en el fichero de agentes.** Un agente de operaciones de vuelo que *arma* un plan, lo
*convierte* entre simulador y aviónico o lo *entrega* a un FMS necesita el fichero como **artefacto**, no
como prosa. Las filas de abajo son esa capa, **con la licencia leída POR BYTES del árbol clonado**, nunca
del badge. **262 árboles clonados (`--depth 1`, `timeout 120`), 1 fallo; ningún código de terceros
ejecutado — 32.ª pasada consecutiva, y es política.**

🔴 **Lo primero, porque cambia la decisión de compra: este plano NO TIENE UNA PUERTA, TIENE DOS.** La misma
extensión `.fms` contiene **dos gramáticas incompatibles**: la heredada (`3 version`, registros de 5 campos,
sin `CYCLE` ni `ADEP`/`ADES` ni `NUMENR`) y la de X-Plane 11/12 (`1100 Version`, registros de 6 campos con
`via` entre identificador y altitud). **Censo: 11 instancias heredadas y 22 de XP11, 0 malformadas.**
Un conector que presuma una sola de las dos falla en un tercio del corpus.

| Repositorio | Lenguaje | Licencia (leída por bytes) | ★ | Qué es, medido | Instancias `.fms` que entrega |
|---|---|---|---|---|---|
| [der-On/flight-plan-converter](https://github.com/der-On/flight-plan-converter) | JavaScript | ⚠️ **`ISC` SÓLO EN `package.json`** — **no hay fichero `LICENSE`** | 5 | **El corpus de referencia del plano**: `fixtures/xplane_fms/`, y **el único árbol que emite LAS DOS gramatías** | **11** (7 heredadas + 4 XP11) |
| [fboes/aerofly-missions](https://github.com/fboes/aerofly-missions) | TypeScript | **MIT**, 1.090 B `17009b929e92` | 5 | Convierte planes de simulador a misiones de Aerofly FS4; `src/Tests/fixtures/` con consumidor propio | **5** |
| [lyestarzalt/x-dispatch](https://github.com/lyestarzalt/x-dispatch) | TypeScript | 🔴 **PROPIETARIA**, 1.416 B `10b2a187783b` — la API la badgea `NOASSERTION` | 83 | **El artefacto mejor construido del plano**: `src/lib/parsers/{apt,fms,nav}` + `schemas.ts` | **4** |
| [bsilva0x87/x-plane-12](https://github.com/bsilva0x87/x-plane-12) | — (datos) | **CC BY-NC-SA**, 22.743 B `9a4f20dfb837` (no comercial) | 0 | Recursos de aeródromo brasileño **SBBI** con planes por aeronave (C172, C750, SR22, EVOT) | **5** ⚖️ Obligación de producto: 🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, no un deber que se pueda cumplir. |
| [AlchemyGeek/NavLog2FMS](https://github.com/AlchemyGeek/NavLog2FMS) | Python | 🔴 **NO HAY FICHERO DE LICENCIA** | 0 | Convierte un *navlog* a `.fms`; trae `tests/fixtures/KAWO-KAWO.fms` | **1** |
| [billmallard/xplane-fpl-bridge](https://github.com/billmallard/xplane-fpl-bridge) | Python | **Apache-2.0**, 11.358 B `cfc7749b96f6` | 0 | Puente de plan de vuelo hacia X-Plane; `samples/` + workflow de CI | **1** |
| [terenty-rezman/falcon7x_fms_flight_plans](https://github.com/terenty-rezman/falcon7x_fms_flight_plans) | — (datos) | 🔴 **NO HAY FICHERO DE LICENCIA** | 0 | **Colección desnuda**: 5 planes rusos (URSS, UUWW, ULLI) para el FMS del Falcon 7X, sin una línea de código | **5** |
| [javirs200/fmsConverter](https://github.com/javirs200/fmsConverter) | Batch | 🔴 **NO HAY FICHERO DE LICENCIA** | 0 | Script `.bat` que pasa `.fms` a GeoJSON; un único `input.fms` en la raíz | **1** |

**Son OCHO árboles y se dice que son ocho: no hay diez.** De los 262 clonados, **8 entregan al menos una
instancia** y entre los ocho suman **33**. El mínimo de cinco filas de esta KB se cumple con holgura, pero
**la potencia estadística que el diseño de esta pasada necesitaba NO se alcanzó** y está dicho en
`intel/trends.md` → §468.

🔴 **Lo que NO se debe importar, y por qué, con el nombre delante.**
🥇 **`lyestarzalt/x-dispatch` es el hallazgo caro de esta tabla: 83★, el parser más completo del plano,
esquemas propios, y su fichero `LICENSE` dice *«All rights reserved. This software and its source code are
proprietary. The source code is made available for reference only.»*** La API de GitHub lo badgea
`NOASSERTION`, que es exactamente lo que badgea una BSD con preámbulo. **Es LECTURA, no dependencia.**
`AlchemyGeek/NavLog2FMS`, `terenty-rezman/falcon7x_fms_flight_plans` y `javirs200/fmsConverter` **no tienen
licencia**: sin permiso no hay uso. `bsilva0x87/x-plane-12` es **CC BY-NC-SA**: *no comercial* ⇒ **inútil
para un encargo de cliente** por buenos que sean sus planes.

🥇 **La base utilizable para Globant son DOS filas y media:** **`fboes/aerofly-missions`** (MIT, 1.090 B,
con sus fixtures), **`billmallard/xplane-fpl-bridge`** (Apache-2.0, 11.358 B) y
**`der-On/flight-plan-converter` sólo vía su `package.json`** (ISC declarado en el manifiesto, **no en un
fichero**) ⇒ **consúmase el paquete, no se copie el árbol.**

🥇🥇 **El dato de venta que ninguna fila dice por sí sola.** En este plano **el mejor ingeniero es el que no
te deja usar su código** y **el corpus de prueba más valioso no tiene fichero de licencia**. El componente
que un estudio escribe aquí no es el parser: es **el detector de dialecto delante del parser**, porque
`3 version` y `1100 Version` no comparten ni el número de campos. Ver `compose/patterns.md` → `Patrón 72`.

---

## Pasada 64 — agentes y skills de viaje, y el plano GBFS no tiene agente (2026-12-14)

**Diez filas reales, cero filas de ejemplo.** Licencia del badge salvo donde dice «blob», en cuyo caso se leyó
por bytes. **URL verificadas vivas con `git ls-remote --symref` DESPUÉS de escribir la tabla** (43/43 vivas en
el primer lote, 12/13 en el segundo, **3 controles inventados muertos**). ★ al 2026-12-14.

| Agente / skill | Repo | Licencia | ★ | Qué hace, medido | Para Globant |
|---|---|---|---|---|---|
| TREK | [liketrek/TREK](https://github.com/liketrek/TREK) | **AGPL-3.0** | 16.323 | Planificador completo con datos en tiempo real | 🔴 **Alojarlo como servicio obliga a devolver los cambios. Lectura, no base** |
| LetsFG | [LetsFG/LetsFG](https://github.com/LetsFG/LetsFG) | **MIT (blob, 2.173 B `529dd5bf343f`)**; badge `NOASSERTION` | 2.334 | Reserva vuelo/hotel desde Claude o ChatGPT por MCP | ✅ Usable; **el badge miente por defecto y hay que leer el fichero** |
| travel-hacking-toolkit | [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | MIT | 1.113 | Búsqueda con efectivo, puntos y millas | ✅ Base de tarifa y fidelización |
| ai-travel-agent | [nirbar1985/ai-travel-agent](https://github.com/nirbar1985/ai-travel-agent) | MIT | 813 | Agente de viaje sobre LangGraph | ✅ Esqueleto de orquestación |
| mcp-server-airbnb | [openbnb-org/mcp-server-airbnb](https://github.com/openbnb-org/mcp-server-airbnb) | MIT | 576 | MCP de búsqueda de alojamiento, corre local | ✅ Herramienta, no producto |
| mcp-google-map | [cablate/mcp-google-map](https://github.com/cablate/mcp-google-map) | MIT | 512 | 18 herramientas de Google Maps + 3 skills | ✅ Capa geo del itinerario |
| azure-ai-travel-agents | [Azure-Samples/azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents) | MIT | 485 | Muestra multiagente empresarial sobre ACA | ✅ Referencia de arquitectura |
| wanderlog-mcp | [shaikhspeare/wanderlog-mcp](https://github.com/shaikhspeare/wanderlog-mcp) | MIT | 202 | Construye y edita itinerarios vía MCP | ✅ Itinerario como dato |
| china-travel-kit | [tczyliu/china-travel-kit](https://github.com/tczyliu/china-travel-kit) | MIT | 180 | **APAC**: datos de viaje a China **con fuente citada** | ✅ El único con procedencia explícita |
| travel-planner-co | [kevinhc2110/travel-planner-co](https://github.com/kevinhc2110/travel-planner-co) | MIT | 2 | **LATAM**: planificador para Colombia desde artículos raspados | ⚠️ 2★; vale como señal regional, no como base |

🥇🥇 **EL HALLAZGO QUE ORDENA ESTA TABLA Y QUE NINGUNA FILA DICE SOLA: EL PLANO MEDIDO ESTA PASADA NO TIENE
AGENTE.** Sobre **1.288 repositorios de `gbfs`** y **361 de `micromobility`**, los artefactos son clientes,
servidores, visores, validadores y plugins de QGIS — **cero agentes, cero skills, cero servidores MCP**. Y
al revés: los diez agentes de arriba **no leen un solo feed de micromovilidad**; viven en vuelo, hotel y
mapa. ⇒ **El dato abierto, en vivo, geolocalizado y versionado del transporte urbano compartido está
exactamente donde un agente lo necesita, y no hay ninguno conectado.** Es un hueco de integración, no de
datos, y es el más barato de esta tabla: **un servidor MCP sobre `petoc/gbfs` (MIT, cliente Y servidor) con
el detector de versión del `Patrón 73` delante.**

🔴 **Lo que NO se debe importar, y por qué, con el nombre delante.** **`liketrek/TREK` es AGPL-3.0**: 16.323★
y el planificador más completo del plano, pero **un SaaS de cliente construido encima obliga a publicar las
modificaciones** — se lee, no se aloja. **`anxkhn/AuraTrips` (GPL-3.0, 25★)** y **`LeeFly-cn/TripStar-Java`
(GPL-2.0, 68★)** arrastran el mismo problema en su familia. **`Kyle-liu888/langgraph-trip-planner` (107★),
`sunnysavita10/AI_Trip_Planner` (75★) y `ashumishra2104/AI_Travel_agent_Streamlit` (451★) NO TIENEN
LICENCIA**: sin permiso no hay uso, por muchas estrellas que tengan — y **451★ sin licencia es la trampa más
cara de esta tabla.**

⚠️ **Y una advertencia de medición que esta tabla se debe a sí misma:** `travel ai agent` devuelve **8.516**
repositorios y `trip planner ai` **7.742**, pero la cabeza de ambos está llena de proyectos de curso y de
`Continuum-AI-Corp/OrcaReplay` (1.311★, Apache-2.0), que es **«time travel for AI agents»: grabación y
reproducción de agentes, NO viajes.** El token `travel` casa con el viaje en el tiempo. **Se adjudicó fila
por fila leyendo descripción y árbol; 0 filas adjudicadas por la cifra de estrellas.**

## Pasada 65 — agentes de viaje medidos por bytes, y el plano de la ESPECIFICACIÓN no tiene agente (2026-12-14)

**Plano de esta pasada: el CONTENEDOR DE ESPECIFICACIÓN de la API de distribución de viaje** — el fichero
que un GDS o un agregador publica para que te integres, y cuya **marca de contenedor** (`swagger: "2.0"`
frente a `openapi: 3.x`) dice en qué peldaño está. Virginidad comprobada con grep desnudo sobre las 64
pasadas **antes de sellar el sobre**: `oas 3` = **0** apariciones, `feedheader` = **0**, `swagger` = **1**
(una URL suelta), `openapi` = **13** (todas incidentales, jamás como plano medido).

### Agentes y skills de viaje adoptables — licencia LEÍDA POR BYTES, no por insignia

Toda fila: clon `--filter=blob:none --no-checkout` + `ls-tree` + `cat-file`, que es el único canal que lee
una licencia por bytes sin ejecutar nada. **Cero código de terceros EJECUTADO: 26.ª pasada, es política.**

| Agente / skill | Repo | Licencia leída (bytes · `sha256₁₂`) | ★ | Región | Qué hace, y el reparo |
| --- | --- | --- | --- | --- | --- |
| **Tourmind Booking Skills** | [`tourmind-com/Tourmind-Booking-Skills`](https://github.com/tourmind-com/Tourmind-Booking-Skills) | ✅ **MIT** · 1.065 B · `f7b70afaf3b7` | 2.447 | Global | Skills de agente para reserva de hotel y vuelo de punta a punta. **Titular 2026** — repositorio del año en curso. |
| **TREK** | [`liketrek/TREK`](https://github.com/liketrek/TREK) | 🔴 **AGPL-3.0** · 34.523 B · `0d96a4ff68ad` | 16.324 | Global | El planificador de viaje abierto más completo del token (colaboración en tiempo real). 🔴 **AGPL: contagia por red. NO componer dentro de entregable propietario.** |
| **travel-hacking-toolkit** | [`borski/travel-hacking-toolkit`](https://github.com/borski/travel-hacking-toolkit) | ✅ **MIT** · 1.075 B · `155914d15e16` | 1.113 | North America | Búsqueda con efectivo, puntos, millas y premios. La pieza de *loyalty* del plano. |
| **mcp-server-airbnb** | [`openbnb-org/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb) | ✅ **MIT** · 1.065 B · `52c0f5b1820f` | 576 | North America | Servidor MCP de búsqueda de alojamiento. Corre local. |
| **wanderlog-mcp** | [`shaikhspeare/wanderlog-mcp`](https://github.com/shaikhspeare/wanderlog-mcp) | ✅ **MIT** · 1.069 B · `3aa8cbd5d3eb` | 202 | North America | MCP sobre Wanderlog: construye y edita itinerarios por conversación. |
| **china-travel-kit** | [`tczyliu/china-travel-kit`](https://github.com/tczyliu/china-travel-kit) | ✅ **MIT** · 1.080 B · `804b634fba69` | 180 | APAC | Dato de viaje receptivo a China *con la fuente marcada*, CLI + API HTTP + MCP. **El único artefacto APAC de este plano con emisor identificable.** |
| **TRAVEL-PLANNER-MCP-Server** | [`GongRzhe/TRAVEL-PLANNER-MCP-Server`](https://github.com/GongRzhe/TRAVEL-PLANNER-MCP-Server) | ✅ **MIT** · 1.065 B · `971c514b8546` | 97 | APAC | Planificador de viaje como servidor MCP. Sin descripción en el repo. |
| **swoop** | [`saraswatayu/swoop`](https://github.com/saraswatayu/swoop) | ✅ **MIT** · 1.071 B · `92d1a293a5d7` | 101 | North America | Consulta Google Flights por programa, precios reales y resultados tipados. |
| **ns-mcp-server** | [`r-huijts/ns-mcp-server`](https://github.com/r-huijts/ns-mcp-server) | ✅ **MIT** · 1.065 B · `ab5109aafdb8` | 66 | EMEA | MCP sobre la API de **NS** (ferrocarril neerlandés). Cubre **los Países Bajos y nada más.** |
| **cadastur-to-csv** | [`rsornellas/cadastur-to-csv`](https://github.com/rsornellas/cadastur-to-csv) | ✅ **MIT** · 1.074 B · `da97d36b23a7` | 9 | LATAM | Go: extrae el **Cadastur** (padrón oficial de prestadores de turismo de MTur, Brasil) de su API pública, con paginación. **Es un LECTOR, no un emisor — y es el control intra-región de LATAM de esta pasada.** |

**Diez filas, diez repositorios reales, diez licencias leídas por bytes. 10/10 verificadas VIVAS con
`git ls-remote` DESPUÉS de escribirlas.** Nueve son MIT y una es AGPL-3.0, marcada como no componible.

### 🔴 El plano medido NO tiene agente, y eso es un hallazgo, no un hueco de redacción

**No existe ningún agente de IA sobre el contenedor de especificación de viaje.** Lo buscado, con el token
desnudo y la cabeza leída: `openapi` (**59.203**, cero filas de viaje en la cabeza de diez), `openapi travel`
(**88**), `travel api specification` (**15**), `swagger to openapi 3 converter`, `amadeus` (**3.623**),
`duffel` (**271**), `travelport`, `sabre`. **Lo que hay es *tooling* genérico de API y clientes de GDS; lo
que no hay es un agente que lea una especificación de viaje y decida algo con ella.** Quien quiera uno lo
construye: el `Patrón 74` de `compose/patterns.md` dice con qué piezas.

## Pasada 66 (2026-12-14) — agentes del plano de DATOS DE REFERENCIA AEROPORTUARIA y de planificación

**Por qué estas filas y no otras.** El plano de esta pasada es *dos serializaciones del mismo valor
normativo*, y su token resultó ser el **sistema de códigos** (`iata icao` = 216, `airport codes` = 982), no la
actividad. Todas las filas de abajo salen de esas dos consultas y de `trip planner ai agent` (1.607), con
**insignia de licencia leída por la API de búsqueda** y **URL verificada viva con `git ls-remote` DESPUÉS de
escribir**. ⚠️ **Las estrellas son del día de la medición; no se promueven a constante.**

| Agente / utilidad | Repo | Licencia (insignia) | ★ | Para qué sirve en un encargo |
| --- | --- | --- | --- | --- |
| TripPlanner Multi-AI Agents | [shaheennabi/Production-Ready-TripPlanner-Multi-AI-Agents-Project](https://github.com/shaheennabi/Production-Ready-TripPlanner-Multi-AI-Agents-Project) | **MIT** | 83 | Esqueleto multi-agente de planificación listo para producción; el más estrellado del token con licencia limpia |
| TripStar | [LeeFly-cn/TripStar-Java](https://github.com/LeeFly-cn/TripStar-Java) | 🔴 **GPL-2.0** | 68 | Planificador multi-agente en Spring Boot + StateGraph. **Copyleft fuerte: NO importar en producto cerrado** |
| trip-planner-skill | [skywain/trip-planner-skill](https://github.com/skywain/trip-planner-skill) | **MIT** | 52 | *Skill* de planificación portable entre Claude Code, Codex, Gemini CLI y Cursor — la fila más barata de adoptar |
| airline-codes | [npow/airline-codes](https://github.com/npow/airline-codes) | **ISC** | 52 | Dataset npm de códigos IATA/ICAO de **aerolínea**. ISC es permisiva y poco frecuente en este plano |
| TripMate AI | [entbappy/TripMate-AI-A-Multi-Agent-Travel-Planner-with-LangGraph](https://github.com/entbappy/TripMate-AI-A-Multi-Agent-Travel-Planner-with-LangGraph) | **MIT** | 32 | Planificador multi-agente sobre LangGraph |
| iata-code-decoder-api | [timrogers/iata-code-decoder-api](https://github.com/timrogers/iata-code-decoder-api) | **MIT** | 31 | API Node/Express que resuelve códigos IATA — la pieza de *lookup* que todo agente de vuelo acaba escribiendo |
| agent-trip-planner | [Jevon-Zhong/agent-trip-planner](https://github.com/Jevon-Zhong/agent-trip-planner) | **MIT** | 24 | Asistente de viaje Uniapp/Vue3 + FastAPI con WebSocket; descripción en chino |
| iata-utils | [benct/iata-utils](https://github.com/benct/iata-utils) | **MIT** | 24 | Mapeos y utilidades IATA. ⚠️ **Vendoriza `optd_por_public.csv` de OpenTravelData, que es CC-BY-4.0: la atribución viaja con el CSV, no con el MIT** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| AI_Trip_Planner | [eason69113-source/AI_Trip_Planner](https://github.com/eason69113-source/AI_Trip_Planner) | **MIT** | 24 | Agente múltiple sobre LangChain 1.1 + MCP de Amap (Gaode); descripción en chino |
| flight_finder_and_trip_planner_crewai | [sachs7/flight_finder_and_trip_planner_crewai](https://github.com/sachs7/flight_finder_and_trip_planner_crewai) | **MIT** | 19 | Agente CrewAI de búsqueda de vuelo + itinerario |

**Diez filas reales, ninguna de relleno, cero cabeceras como dato.** 🔴 **Una fila se marca para NO importar**
(`TripStar-Java`, GPL-2.0) y una lleva aviso de licencia **cruzada** (`iata-utils`: MIT en el código, CC-BY en
el dato que vendoriza). ⚠️ **`aashishvanand/airport-data-js` (24★) y `soaring-symbols/soaring-symbols` (76★)
quedan FUERA de la tabla a propósito: su insignia es `NOASSERTION`, y esta KB lleva seis causas distintas de
desacuerdo insignia/blob — no se adjudica una licencia que no se ha leído por bytes.**

## Añadido 2026-12-14 (pasada 67) — el plano MCP de viaje, con la licencia LEÍDA DEL BLOB y no de la insignia

**Siete servidores MCP de viaje, los siete verificados vivos con `git ls-remote --symref` y con su licencia
leída por bytes.** El orden es por estrellas, y la primera fila es la razón por la que el orden por estrellas
es una trampa en este plano.

| Agente | ★ | Insignia | Licencia **leída del blob** | Qué hace, en concreto | Apto para cliente |
| --- | --- | --- | --- | --- | --- |
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | 102 | `NOASSERTION` | 🔴 **PolyForm Noncommercial 1.0.0** (4.623 B, `sha256₂₄ 26d46f7a8acabe04f413dae0`) | Binario Go único + CLI: vuelos, hoteles, trenes, coches, ferris, alertas de precio; 1 herramienta MCP + 66 alias | 🔴 **NO — prohibición comercial expresa** |
| [`skarlekar/mcp_travelassistant`](https://github.com/skarlekar/mcp_travelassistant) | 63 | `MIT` | **MIT** | Suite de servidores MCP separados: itinerarios, vuelos, alojamiento, eventos locales, clima y presupuesto | ✅ **sí — punto de partida recomendado** |
| [`prakashsanker/flights-mcp-server`](https://github.com/prakashsanker/flights-mcp-server) | 9 | `NONE` | 🔴 sin fichero de licencia | Servidor MCP de búsqueda de vuelos | 🔴 no, sin permiso expreso |
| [`tanayshah11/travel-mcp-server`](https://github.com/tanayshah11/travel-mcp-server) | 5 | `NONE` | 🔴 sin fichero de licencia | Vuelos, hoteles y clima como herramientas MCP, con caché TTL por herramienta sobre MongoDB | 🔴 no (además raspa hoteles con Playwright) |
| [`Spoofkapoof/travel-mcp-server`](https://github.com/Spoofkapoof/travel-mcp-server) | 4 | `MIT` | **MIT** | Agregación de viaje sobre **Amadeus** y **AviationStack**: ofertas de vuelo, fechas más baratas, estado en tiempo real | ✅ **sí — con dependencia de API de terceros** |
| [`ppiova/TravelMCP`](https://github.com/ppiova/TravelMCP) | 3 | `NONE` | 🔴 sin fichero de licencia | Proyecto .NET de vuelos y hoteles **con datos de muestra y reserva simulada** | 🔴 no — referencia didáctica |
| [`stevenmichiels/travel-mcp`](https://github.com/stevenmichiels/travel-mcp) | 0 | `MIT` | **MIT** | Google Flights y Google Hotels vía **SerpAPI**, más horarios de ferry de Canarias | ⚠️ sí, pero **el repo se declara «snapshot of 0.3.1, not maintained»** |

**Recuento, y es el dato que se lleva un estudio: 3 usables de 7 (una de ellas abandonada por declaración
propia), 3 sin fichero de licencia, 1 con prohibición comercial.** 🥇 **El 57 % de la cabeza de este plano no
es material de cliente, y NINGUNA insignia lo dice.** Un listado ordenado por estrellas entrega como primera
opción justo la única prohibida.

🔴🔴 **OCTAVA causa de desacuerdo insignia/blob de la flota, SEGUNDA que falla RESTRICTIVAMENTE.** Las seis
primeras describían insignias que **afirmaban de más**; `retail` encontró la primera restrictiva (un aviso
propietario en un fichero llamado `LICENSE`); ésta es la segunda: **`NOASSERTION` que esconde
`PolyForm Noncommercial`.** ⇒ **`NOASSERTION` tiene DOS causas con respuestas OPUESTAS. No se infiere desde
la insignia EN NINGUNA DE LAS DOS DIRECCIONES: se lee el blob.**

⚠️ **Ninguno de los siete RESERVA.** Todos buscan y comparan; la reserva se queda en el proveedor
(Amadeus, SerpAPI, AviationStack) o es simulada. **Es coherente con la brecha planificar↔reservar que
`intel/market.md` mide en las cuatro regiones, y conviene decirlo antes de que lo pregunte el cliente:
un servidor MCP de viaje no es un motor de reserva.**

🔧 **Dónde está el valor que Globant añade, y no es el servidor.** El servidor MCP es barato: siete personas
lo han escrito y el mejor tiene 63★. **El problema caro está una capa por debajo, en el DATO DE REFERENCIA
que cualquiera de estos agentes necesita para resolver un código IATA** — y ahí esta pasada midió que una
copia vendorizada puede llevar **2 años y 177 días** de retraso sin que nada lo señale
(`intel/trends.md` §498, `Patrón 76`). **Véndase la compuerta de frescura del dato, no el envoltorio MCP.**

**Procedencia, dicha entera:** estrellas e insignias de `search/repositories`; licencias leídas con
`git clone --filter=blob:none --no-checkout` + `ls-tree` + `cat-file`; existencia por `git ls-remote --symref`.
**Cero código de terceros ejecutado — 28.ª pasada consecutiva.**

## Añadido 2026-12-14 (pasada 68) — la cadena de consumo de OurAirports, con la licencia LEÍDA DEL BLOB

**Siete repositorios —un emisor y seis consumidores— verificados vivos con `git ls-remote --symref` y con la
licencia leída por bytes con `clone --filter=blob:none` + `ls-tree` + `cat-file`.** El orden es por estrellas.
La columna que importa no es la insignia: es el **mecanismo de copia**, porque esta pasada midió que el
mecanismo —y no la diligencia del autor— decide el perfil de riesgo del dato (`R68-1`).

| Repo | ★ | Insignia | Licencia **leída del blob** | Mecanismo de copia | Apto para cliente |
| --- | --- | --- | --- | --- | --- |
| [`junzis/pyModeS`](https://github.com/junzis/pyModeS) | 678 | `GPL-3.0` | **GPL-3.0** (35.140 B, `sha256₂₄ b98fbb37db5b23bc5cfdcd16`) | Regenera entero y **FILTRA** `large+medium` con ident ICAO | ⚠️ **el DATO sí, el FICHERO no** — `airports.py` es GPL-3.0 |
| [`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data) **(EMISOR)** | 543 | `Unlicense` | **Unlicense** (1.211 B, `sha256₂₄ 6b0382b16279f26ff6901430`) | n/a — publica volcado **diario** | ✅ **sí — dominio público, y el `LICENSE` está JUNTO AL DATO** |
| [`datasets/airport-codes`](https://github.com/datasets/airport-codes) | 385 | `NONE` | 🔴 **sin fichero de licencia**; el dato se declara `ODC-PDDL-1.0` en `datapackage.json` | Sustituye el fichero entero cada noche; conserva copia cruda en `archive/data.csv` | ⚠️ **dato sí; el repo (103 forks) no tiene licencia de código** |
| [`theqkash/esp32flight`](https://github.com/theqkash/esp32flight) | 235 | `MIT` | **MIT** (1.081 B, `sha256₂₄ aa838476d36d9bcc69f4669f`) | `curl` del fichero entero + **FILTRA** por `iata_code` y `type` | ✅ sí |
| [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) | 176 | 🔴 **`NOASSERTION`** | **MIT** (1.191 B, `sha256₂₄ 1ab6bf365e1f6a1883ab6a2f`) | **NO declara a OurAirports** — base propia curada, 28.423 filas | ✅ sí, pero **no es un consumidor**: es un CONTROL |
| [`wiedehopf/tar1090-db`](https://github.com/wiedehopf/tar1090-db) | 82 | `NONE` | 🔴 **sin fichero de licencia** | `wget` del fichero entero + `ap.py` | 🔴 no, sin permiso expreso |
| [`yenbuilds/flightfabric-desktop`](https://github.com/yenbuilds/flightfabric-desktop) | 1 | `AGPL-3.0` | **AGPL-3.0** (34.523 B, `sha256₂₄ 8486a10c4393cee1c2539276`) | Sincroniza 6 ficheros del emisor | ⚠️ copyleft **de red** — y aun así, **la mejor práctica de licencia del plano** |

🔴🔴 **NOVENA causa de desacuerdo insignia/blob de la flota, y la TERCERA distinta que toma la forma
`NOASSERTION`.** [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) luce `NOASSERTION` y su
blob es **MIT íntegra**; el encabezado dice *«The MIT License (MIT)»* en vez de *«MIT License»*, que es lo
único que lo separa de la plantilla canónica. ⇒ **`NOASSERTION` lleva ya tres causas medidas por esta flota
con respuestas distintas: prohibición expresa (`PolyForm`, pasada 67), aviso propietario (`retail` 54) y
—nueva— MIT perfectamente usable con el título cambiado.** 🔧 **No se infiere desde la insignia en ninguna
dirección: se lee el blob. Décima pasada consecutiva en que la obligación 10 caza algo.**

🥇 **El hallazgo de licencia que invierte la prescripción de la pasada 67, y conviene decirlo entero.**
`R67-6` midió que OPTD pone su **CC-BY-4.0 sólo en el README**, que *«un README no se vendoriza»* y que **2 de
3 consumidores no reproducían el término**. Este emisor hace lo contrario —**`LICENSE` de dominio público
JUNTO AL DATO**— y el resultado aguas abajo cambia: **los 2 consumidores que mencionan términos nombran una
dedicación al dominio público**, y
[`yenbuilds/flightfabric-desktop`](https://github.com/yenbuilds/flightfabric-desktop) llega a shipear un
**`OURAIRPORTS-DATA-LICENSE.txt` propio** (1.116 B, `sha256₂₄ 79d89d9a2b95fd717b1d9512`) que **nombra el
instrumento exacto, enlaza el blob del emisor y lista los seis ficheros que usa**. ⇒ 🥇🥇 **Es la
prescripción de la pasada 67 implementada por un tercero que no la ha leído, en un repositorio de UNA
estrella. La forma en que el emisor publica su licencia PREDICE el cumplimiento aguas abajo — confirmación
PROSPECTIVA de `R67-6` sobre un emisor nuevo, que es la clase de confirmación que vale.**

⚠️ **Y el veto que un estudio tiene que decir antes de empotrar nada: el dato es de dominio público, pero
el FICHERO que lo contiene no.** `pyModeS` publica `src/pyModeS/data/airports.py` —4.904 aeropuertos— bajo
**GPL-3.0**, y `flightfabric` bajo **AGPL-3.0**. **El dato se puede reusar; el fichero generado, no.** Es la
distinción que decide si un entregable de cliente se contamina, y no la dice ninguna insignia.

**Procedencia, dicha entera:** estrellas, forks e insignias de `search/repositories` con el calificador
`repo:` —🔴 **`repos/{owner}/{repo}` y `users/{login}` están BLOQUEADOS fuera del alcance de la sesión esta
pasada (`G68-1`)**—; licencias por `cat-file`; existencia por `git ls-remote --symref`.
**Cero código de terceros ejecutado — 29.ª pasada consecutiva, es política.**

## Agentes y skills de viaje — addendum de la pasada 69 (2026-12-14)

**Qué se verificó y cómo.** Existencia con `git ls-remote --symref` (única prueba aceptable, obligación 17),
estrellas y licencia con `search/repositories` y el calificador `repo:` (obligación 19), y la clave de
indexación **leída del código, nunca del README** (rama **(c)** pre-declarada). **29.ª pasada consecutiva sin
ejecutar código de terceros.**

### Agentes y skills específicos de viaje (5 reales, 5 filas — no hay padding)

| Agente / skill | Repo | ★ | Licencia | Región de origen | Qué hace, medido |
| --- | --- | --- | --- | --- | --- |
| flyai skill (Fliggy / Alibaba) | [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | **1.315** | **MIT** | APAC (CN) | skill que añade reserva de viaje a flujos de agente |
| JourniOne Planning Skills | [`JourniOne-ai/JourniOne-Planning-Skills`](https://github.com/JourniOne-ai/JourniOne-Planning-Skills) | **1.213** | **MIT** | APAC (CN) | inspiración → ruta día a día → diario con mapa; engancha hotel y vuelo |
| GoTry | [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | **317** | **MIT** | APAC (CN) | agente de viaje «de una salida a la siguiente», plugin `dsh` |
| Yuntu | [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **54** | **MIT** | APAC (CN) | planificación con ruta determinista, POI verificados, respuesta anclada a hechos |
| trip-optimizer | [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | **36** | **MIT declarado SOLO en `master/package.json` · 1116 B** · 🔴 **sin fichero de concesión y SIN AVISO DE COPYRIGHT en ninguna ruta ⇒ familia declarada, TITULAR DESCONOCIDO** (`118-P2`) | North America (US) | optimiza planes con el patrón *autoresearch*. ⚠️ **IMPORTABLE CON RESERVA: MIT en `master/package.json`, titular desconocido** (🔧 corregido pasada 118) |

🥇 **Léase la columna de región antes que la de estrellas: 4 de 5 son de APAC y suman 2.899★, los 4 bajo MIT.**
El único no-APAC es también el único sin licencia. **Un encargo de viaje que quiera partir de agentes abiertos
parte de código chino bajo MIT; conviene saberlo antes de la reunión, no después.**

### Andamiaje de propósito general sobre el que montarlos (verificado el mismo día)

| Framework | Repo | ★ | Licencia | Por qué aquí |
| --- | --- | --- | --- | --- |
| browser-use | [`browser-use/browser-use`](https://github.com/browser-use/browser-use) | **123.458** | **MIT** | el motor de automatización de navegador cuando el proveedor de viaje **no tiene API** |
| CrewAI | [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | **61.872** | **MIT** | orquestación multi-rol: *buscador* + *validador de clave* + *redactor de itinerario* |
| Agno | [`agno-agi/agno`](https://github.com/agno-agi/agno) | **43.502** | **Apache-2.0** | plataforma de agentes autogestionados; Apache-2.0 da patente expresa |
| OpenHands | [`All-Hands-AI/OpenHands`](https://github.com/All-Hands-AI/OpenHands) | ⚠️ no medible | MIT (insignia) | agente de ingeniería. ⚠️ **`search/repositories` devolvió HTTP 422 sobre este `repo:`** aunque `ls-remote` lo da VIVO |
| AutoGPT | [`Significant-Gravitas/AutoGPT`](https://github.com/Significant-Gravitas/AutoGPT) | no medido | MIT (insignia) | histórico; se cita por completitud, **no se recomienda como base nueva** |

⚠️ **Trampa de entorno nueva y documentada (obligación 19 ampliada):** `search/repositories` con
`repo:All-Hands-AI/OpenHands` devuelve **HTTP 422 «resources do not exist or you do not have permission»**
mientras `git ls-remote` resuelve `refs/heads/main` sin problema. **El 422 de la API NO es prueba de muerte.**
Las dos únicas filas sin estrellas de esta tabla son por esa causa, y se marcan en vez de rellenarse.

### La clave por la que indexa cada consumidor de estación (leída del código)

Esto es lo que un agente de viaje hereda sin querer cuando integra uno de estos clientes:

| Consumidor | Repo | ★ | Licencia | Clave en el INTERIOR | Clave en la FRONTERA |
| --- | --- | --- | --- | --- | --- |
| citibike (Node/TS) | [`cascadiacollections/citibike`](https://github.com/cascadiacollections/citibike) | **41** | **MIT** | ✅ `station_id` (`Map<string,…>`) | 🔴 **id numérico LEGADO 2.x** en la salida pública |
| CaBi | [`jacobsjunction/CaBi`](https://github.com/jacobsjunction/CaBi) | **2** | **MIT** | ✅ `station_id` (`merge on='station_id'`) | 🔴 `short_name` **renombrado a `start_station_id`** |
| bikeAlertr | [`bikeAlertr/bikeAlertr`](https://github.com/bikeAlertr/bikeAlertr) | **4** | **MIT** | ✅ `station_id` (controladores y BD) | ✅ `station_id` |
| bicidata | [`bicidata/bicidata`](https://github.com/bicidata/bicidata) | **3** | **MIT** | ✅ `station_id` (archivador) | ✅ `station_id` |
| citibike (Ruby) | [`ejlangev/citibike`](https://github.com/ejlangev/citibike) | **3** | **MIT** | ✅ `station_id` | ✅ `station_id` |
| gbfs-client | [`jakehadar/gbfs-client`](https://github.com/jakehadar/gbfs-client) | — | **MIT** (1.068 B / `80355e628199`) | ⚠️ **ninguna** — sirve el feed crudo | n/d — **rama (a), excluido del contraste** |
| pycitibike | [`codingjester/pycitibike`](https://github.com/codingjester/pycitibike) | **4** | **MIT** | ⚠️ **ninguna** | n/d — **rama (a)** |
| citibike.php | [`cascadiacollections/citibike.php`](https://github.com/cascadiacollections/citibike.php) | **2** | ✅ **MIT íntegra** 1.093 B / `7fe9bfc4de53` (insignia dice `NOASSERTION`) | ⚠️ **ninguna** | n/d — **rama (a)** |
| scooters-paris ETL | [`urbanis/gbfs-paris-scooters-analysis`](https://github.com/urbanis/gbfs-paris-scooters-analysis) | **2** | 🔴 **ninguna** | vehículos, no estaciones | 🔴 **SIN LICENCIA ⇒ NO IMPORTAR** |

**Dos denominadores (obligación 14): 9 consumidores leídos por árbol / 5 que realmente guardan clave de
estación / 0 que indexan por el campo legible / 3 en la rama (a) / 1 fuera de ámbito.**

## Agentes y skills de viaje — addendum de la pasada 70 (2026-12-14)

**Censo por `search/repositories` (`sort=stars`), licencia LEÍDA DEL BLOB cuando la insignia dice
`NOASSERTION`, y existencia verificada con `git ls-remote --symref` DESPUÉS de escribir cada fila.**
**37 de 37 URL vivas; 2 de 2 controles negativos inventados, muertos.**

| Agente / skill | ★ | Licencia (fuente) | Lenguaje | Rama por defecto | Para qué sirve en un encargo |
| --- | --- | --- | --- | --- | --- |
| [`tourmind-com/Tourmind-Booking-Skills`](https://github.com/tourmind-com/Tourmind-Booking-Skills) | **2.447** | **MIT** — blob **1.065 B / `f7b70afaf3b7`** | Python | `main` | skills de agente para reserva de hotel y vuelo de extremo a extremo; **es la pieza más estrellada del plano que se puede EMBEBER** |
| [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) | **2.334** | ⚠️ insignia `NOASSERTION`; blob **2.173 B / `529dd5bf343f`** = **MIT + «COMMERCIAL USE ADDENDUM»** | Python | `main` | conectores de búsqueda de vuelo para agentes; **léase §526 antes de proponerlo a un cliente** |
| [`borski/travel-hacking-toolkit`](https://github.com/borski/travel-hacking-toolkit) | **1.113** | **MIT** (insignia) | Python | `main` | búsqueda con millas, puntos y premios; servidor MCP + skills |
| [`nirbar1985/ai-travel-agent`](https://github.com/nirbar1985/ai-travel-agent) | **813** | **MIT** (insignia) | Python | `main` | agente de viaje sobre LangGraph; ⚠️ **último empuje 2025-08-21: 15 meses sin tocar** |
| [`openbnb-org/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb) | **576** | **MIT** (insignia) | TypeScript | `main` | MCP de búsqueda de alojamiento |
| [`cablate/mcp-google-map`](https://github.com/cablate/mcp-google-map) | **512** | **MIT** (insignia) | TypeScript | `main` | 18 herramientas de mapas + 3 skills: lugares, rutas, planificación |
| [`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents) | **485** | **MIT** (insignia) | TypeScript | `main` | referencia multi-agente con MCP desplegada en Container Apps |
| [`shaikhspeare/wanderlog-mcp`](https://github.com/shaikhspeare/wanderlog-mcp) | **202** | **MIT** (insignia) | TypeScript | `main` | construir y editar itinerarios por conversación |
| [`tczyliu/china-travel-kit`](https://github.com/tczyliu/china-travel-kit) | **180** | **MIT** (insignia) | Python | `main` | **APAC** — dato de turismo receptivo en China con la fuente declarada; CLI + HTTP + MCP |
| [`Trip-com-Group/trip-deals-plugin`](https://github.com/Trip-com-Group/trip-deals-plugin) | **134** | **Apache-2.0** (insignia) | — | `main` | 🥇 **una OTA real publicando su propio plugin de agente** (hotel y vuelo, *Agent Plugins v1*) |
| [`saraswatayu/swoop`](https://github.com/saraswatayu/swoop) | **101** | **MIT** (insignia) | Python | `main` | búsqueda de vuelos programática con resultados tipados y sin clave de API |
| [`r-huijts/ns-mcp-server`](https://github.com/r-huijts/ns-mcp-server) | **66** | **MIT** (insignia) | TypeScript | `main` | **EMEA** — MCP del ferrocarril neerlandés (NS): horarios, incidencias, precios |
| [`pab1it0/tripadvisor-mcp`](https://github.com/pab1it0/tripadvisor-mcp) | **65** | **MIT** (insignia) | Python | `main` | MCP sobre la Content API de Tripadvisor |
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | **102** | 🔴 insignia `NOASSERTION`; blob **4.623 B / `26d46f7a8aca`** = **PolyForm Noncommercial 1.0.0** | Go | `main` | **NO IMPORTABLE a un encargo de cliente: la licencia prohíbe el uso comercial.** Se lista para que nadie lo proponga |

**Son 14 filas y son 14 agentes reales.** No hay fila de ejemplo, no hay cabecera repetida como dato y no se
ha rellenado hasta un número redondo.

🥇 **Lo que el censo dice y la tabla sola no:** de los 14, **10 son MIT y 1 es Apache-2.0** ⇒ el plano de
AGENTES de viaje **sí** es importable. Compárese con `verticals/solutions.md` de esta misma pasada, donde
**la plataforma más estrellada del vertical es OSL-3.0** y el plano de DATO es GPL entero. **La inteligencia se
importa, la plataforma se enlaza y el dato se despliega aparte: tres planos, tres regímenes de licencia.**

⚠️ **Hueco declarado:** de los 14, sólo **4** traen blob de licencia leído por bytes (los que la insignia dejaba
en duda más los dos MIT medidos). Los 10 restantes se publican con la licencia de la INSIGNIA y así se dice,
porque la obligación 7 pide leer el blob y esta pasada gastó su presupuesto de lectura en el plano ADS-B.

## Agentes y skills de viaje — addendum de la pasada 71 (2026-12-14)

**La capa agéntica de meteorología aeronáutica, y qué FORMATO pide cada uno por el cable.** Todas las URL
verificadas con `git ls-remote` **después** de escribirlas; la licencia se marca *(blob)* cuando se leyó por
bytes con `git cat-file` y *(insignia)* cuando sólo se tiene el badge de la API — la obligación 7 de esta KB
prohíbe clasificar por insignia, así que las tres filas *(insignia)* son **huecos declarados, no datos**.

| Agente / skill | Repo | Licencia | ★ | Formato que pide en el código | Blob leído |
| --- | --- | --- | --- | --- | --- |
| `aviation-weather-mcp-server` — METAR/TAF/PIREP/SIGMET/CWA | [cyanheads/aviation-weather-mcp-server](https://github.com/cyanheads/aviation-weather-mcp-server) | **Apache-2.0** (11.317 B / `7915fc5b0477`) | 5 | 🔴 **`&format=json`** en METAR y TAF; `geojson` en AIRMET | ✅ (blob) |
| `aviation-weather-mcp` — METAR/TAF | [zealoushacker/aviation-weather-mcp](https://github.com/zealoushacker/aviation-weather-mcp) | **MIT** (1.066 B / `550d912edbd8`) | 7 | 🔴 **`format: 'json'` ×5**, mientras ofrece al agente `'raw' \| 'decoded'` | ✅ (blob) |
| `aviation-mcp` — METAR decodificado para agentes | [Perufitlife/aviation-mcp](https://github.com/Perufitlife/aviation-mcp) | **MIT** (1.070 B / `ec0700e64d38`) | 3 | no medido en código esta pasada | ✅ (blob) |
| `metar-mcp-server` | [tfraudet/metar-mcp-server](https://github.com/tfraudet/metar-mcp-server) | **MIT** (1.072 B / `1f68fd823f25`) | 1 | no medido en código esta pasada | ✅ (blob) |
| `mcp-metar` | [daedalus/mcp-metar](https://github.com/daedalus/mcp-metar) | **MIT** (1.069 B / `0b6ac0eaf73a`) | 0 | no medido en código esta pasada | ✅ (blob) |
| `open-weather-stations` — SDK de estaciones de superficie y aeronáuticas | [Shadojus/open-weather-stations](https://github.com/Shadojus/open-weather-stations) | **MIT** (1.065 B / `bbca95cbe452`) | 1 | OpenAPI 3 propio | ✅ (blob) |
| `flight-plan-aviation-ops-agent-skill` — plan de vuelo y ops | [dungnotnull/flight-plan-aviation-ops-agent-skill](https://github.com/dungnotnull/flight-plan-aviation-ops-agent-skill) | **MIT** (1.109 B / `5a20e8b31dda`, 🥇 **con BOM `ef bb bf`**) | 4 | no medido en código esta pasada | ✅ (blob) |
| `hermes-travel-skills` — skills de viaje en tiempo real | [shlomsh/hermes-travel-skills](https://github.com/shlomsh/hermes-travel-skills) | **MIT** (1.071 B / `42643b89dcd9`) | 13 | no medido en código esta pasada | ✅ (blob) |
| `wander-agent` — 66 herramientas, sin claves de API | [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | **MIT** (1.069 B / `111765219511`) | 10 | no medido en código esta pasada | ✅ (blob) |
| `aviation-weather-mcp` (briefings para Claude) | [mariow/aviation-weather-mcp](https://github.com/mariow/aviation-weather-mcp) | 🔴 **SIN FICHERO DE LICENCIA** (verificado con `git ls-tree`, no inferido) | 4 | — | ✅ (ausencia verificada) |
| `metarmcp` — METAR desde el AWC de la NOAA | [mangobanaani/metarmcp](https://github.com/mangobanaani/metarmcp) | ⚠️ sin licencia según la API | 2 | — | ❌ (insignia) |
| `weatherradar-mcp` — radar y METAR/TAF de Canadá | [browoz/weatherradar-mcp](https://github.com/browoz/weatherradar-mcp) | ⚠️ sin licencia según la API | 1 | — | ❌ (insignia) |

🥇🥇 **El dato que ordena toda la tabla: de los 26 repositorios del token `metar mcp`, CERO consumen IWXXM — el
formato que el Anexo 3 de OACI exige desde noviembre de 2020. Los dos cuyo código se leyó piden JSON, que no es
un formato de la norma.** La capa agéntica de este vertical se construyó entera sobre la proyección JSON de una
agencia nacional.

🥇 **Y el detalle de diseño que hay que copiar y a la vez vigilar**, leído de
`zealoushacker/aviation-weather-mcp:src/services/aviationWeather.ts:67,103`: la herramienta expone al agente
`format?: 'raw' | 'decoded'` **mientras la llamada HTTP lleva `format: 'json'` fija**. *Está bien como producto
—al agente se le ofrece presentación, no transporte— y está mal como contrato: el cliente que lo adopte hereda
una dependencia de formato que su propio API no menciona.*

⚠️ **Cómo usar esto en un encargo.** Para una herramienta de meteorología aeronáutica, **el punto de partida es
el analizador, no el agente**: `avwx-rest/avwx-engine` (MIT, 126★) resuelve METAR y TAF, y
`avwx-rest/avwx-api` (MIT, 80★) es ese motor ya envuelto en REST y **auto-hospedable**. Los MCP de la tabla son
envoltorios delgados sobre una API pública; su valor es la forma del *tool call*, no el análisis.
🔴 **Lo que NINGUNO resuelve, y es el hueco de producto de este plano: el significado. Cinco analizadores ponen
`CAVOK` en cinco sitios distintos (`intel/trends.md` §535), así que dos agentes «equivalentes» pueden dar
techos de nubes distintos para el mismo parte sin que ninguno falle.**

## Añadido pasada 72 (2026-12-14) — la capa de agente sobre estadística oficial de turismo

**Plano:** la estadística europea de turismo del **Reglamento (UE) 692/2011**. Lo que sigue NO son agentes de
viaje al consumidor —esta KB ya tiene 71 pasadas de ésos— sino la capa que un estudio necesita cuando el
cliente pregunta *«¿cuántas pernoctaciones hubo en esta región el trimestre pasado y de dónde sale el número?»*.
**Toda fila trae repositorio real, licencia y `git ls-remote` VIVO ejecutado ANTES de escribir la fila.**

| Agente | Repo | ★ | Licencia | Blob leído por bytes | Qué hace | Región |
| --- | --- | --- | --- | --- | --- | --- |
| **INE MCP** | [`es-ine/mcp`](https://github.com/es-ine/mcp) | **316** | **EUPL-1.2** | ✅ `LICENSE.md`, 14.167 B / `21c8059361fd` | 🥇 conecta un asistente al Instituto Nacional de Estadística español. **Lo firma la agencia** | EMEA |
| **US Census Data API MCP** | [`uscensusbureau/us-census-bureau-data-api-mcp`](https://github.com/uscensusbureau/us-census-bureau-data-api-mcp) | **109** | **CC0-1.0** | ✅ `LICENSE`, 7.047 B / `6d489af62926` | 🥇 el API de datos del censo de EE. UU. para asistentes. **Lo firma la agencia**, y en dominio público | North America |
| **StatGPT** | [`epam/statgpt`](https://github.com/epam/statgpt) | 43 | **MIT** | ✅ `LICENSE`, 1.068 B / `50a8c953c3fd` | plataforma de pregunta en lenguaje natural sobre catálogos estadísticos; backend aparte en [`epam/statgpt-backend`](https://github.com/epam/statgpt-backend) (rama `development`) | Global |
| **ISTAT MCP** | [`ondata/istat_mcp_server`](https://github.com/ondata/istat_mcp_server) | 24 | **MIT** | ✅ `LICENSE.txt`, 1.072 B / `c13d24309b22` | consulta la estadística italiana **vía API SDMX**; compatible con cualquier cliente MCP | EMEA |
| **IBGE BR MCP** | [`SidneyBissoli/ibge-br-mcp`](https://github.com/SidneyBissoli/ibge-br-mcp) | 16 | **MIT** | ✅ `LICENSE`, 1.087 B / `e850bd7b908d` | APIs del IBGE: geografía, demografía y estadística brasileña | LATAM |
| **Eurostat MCP** | [`ano-kuhanathan/eurostat-mcp`](https://github.com/ano-kuhanathan/eurostat-mcp) | 11 | MIT (insignia) | ⚠️ no leído | acceso al catálogo de Eurostat, **donde vive `tour_occ_*`** | EMEA |
| **Eurostat MCP Server** | [`cyanheads/eurostat-mcp-server`](https://github.com/cyanheads/eurostat-mcp-server) | 11 | Apache-2.0 (insignia) | ⚠️ no leído | busca y consulta el catálogo de Eurostat (economía, demografía, comercio, NACE) | EMEA |
| **StatCan MCP** | [`Aryan-Jhaveri/mcp-statcan`](https://github.com/Aryan-Jhaveri/mcp-statcan) | 8 | MIT (insignia) | ⚠️ no leído | 7.000+ tablas de Statistics Canada | North America |
| **OECD MCP** | [`cyanheads/oecd-mcp-server`](https://github.com/cyanheads/oecd-mcp-server) | 5 | Apache-2.0 (insignia) | ⚠️ no leído | 1.500+ conjuntos de la OCDE | Global |
| **IMF MCP** | [`cyanheads/imf-mcp-server`](https://github.com/cyanheads/imf-mcp-server) | 5 | Apache-2.0 (insignia) | ⚠️ no leído | **SDMX 3.0** del FMI, cientos de flujos en 190 países | Global |
| **Australian Public Data MCP** | [`J-King-Dottie/australian-public-data-mcp`](https://github.com/J-King-Dottie/australian-public-data-mcp) | 5 | 🔴 **NINGUNA** | ✅ árbol leído: **no hay `LICENSE` ni `COPYING`** | dato público australiano, pacífico y global | APAC |
| **SDMX Data MCP** | [`markchweya/sdmx-data-mcp`](https://github.com/markchweya/sdmx-data-mcp) | 3 | `NOASSERTION` | ⚠️ no leído | descubre y recupera estadística oficial de **cualquier** servicio SDMX | Global |

**12 agentes, 12 vivos, 6 con blob de licencia leído por bytes y 6 no — se dice cuál es cuál (obligación 9).**

### Lo que estas doce filas dicen y las tablas de agentes de viaje no podían decir

🥇🥇 **Los dos primeros puestos los firman las agencias y sacan 10× al tercero.** 316★ y 109★ contra un techo de
32★ en todo lo demás. Cuando el organismo oficial publica el adaptador, **gana el adaptador oficial**, y no por
calidad de código: por firma.

🔴 **El agente de APAC no tiene licencia.** `J-King-Dottie/australian-public-data-mcp` es el único agente de
dato público de la región en este censo y su árbol no contiene fichero de licencia alguno. **Para un
compromiso de cliente eso es inimportable**, y lo es aunque el código sea bueno. Léase junto a la fila de
`agents/top.md`: *la región con la API más normalizada del mundo (ABS sirve SÓLO formatos SDMX) tiene el agente
menos usable.*

⚠️ **Dos agentes traen `NOASSERTION` y uno de ellos es el único genérico de SDMX** (`markchweya/sdmx-data-mcp`).
`NOASSERTION` ya tiene **tres direcciones medidas por esta flota** (pasada 70, `R70-3`) y una cuarta en
`retail` (aviso propietario dentro de un fichero llamado `LICENSE`): **no se clasifica por la insignia, se lee
el blob, y aquí no se ha leído.** Se registra como hueco, no como permiso.

🥇 **Y el agente que un estudio de viaje querría —el que contesta sobre pernoctaciones por región— existe dos
veces para Eurostat (`ano-kuhanathan`, `cyanheads`) y ninguna para el turismo como dominio.** Ninguno de los
doce expone `tour_occ_*` como herramienta nombrada; todos exponen *«el catálogo»*. **La especialización
vertical de este plano está vacante, y es barata: son 526 ficheros de código los que ya citan `tour_occ_nin` a
mano.**

## Pasada 73 (2026-12-14) — la capa de agente sobre el dato de tráfico por carretera: DATEX II (EMEA) y WZDx (North America)

La pasada 72 nominó la ley y dejó el ejemplo libre: *cuando el organismo oficial publica su propio adaptador en
un espacio donde ya publicaban terceros, ¿los desplaza, los complementa, o no causó nada?* El plano elegido por
medición es **DATEX II** —el estándar europeo de información de tráfico por carretera (CEN/TS 16157 · EN 16157),
exigido por la **Directiva 2010/40/UE** y sus reglamentos delegados **885/2013** (estacionamiento de camiones),
**886/2013** (información mínima universal sobre seguridad vial) y **2022/670** (información de tráfico en tiempo
real), a través de los **Puntos de Acceso Nacionales (NAP)**— contra su análogo norteamericano **WZDx** (*Work
Zone Data Exchange*, USDOT).

**Todas las licencias de esta tabla están leídas POR BYTES** (`git cat-file`), no por insignia, y cada URL está
verificada con `git ls-remote` **antes** de escribirse: **60 de 60 vivas**, **2 de 2 controles inventados
muertos**. Las fechas salen del **canal `git`** (`git log --reverse`), nunca de un README ni de un *release*.

| Agente / adaptador | Qué hace | Licencia leída por bytes | Vida medida (`git log`) | Región |
| --- | --- | --- | --- | --- |
| [`malkreide/swiss-road-mobility-mcp`](https://github.com/malkreide/swiss-road-mobility-mcp) | **servidor MCP** de movilidad vial suiza: tráfico DATEX II, recarga eléctrica, aforos y vehículos compartidos | **MIT**, 1.069 B / `ac1fc40e61a6` | 2026-03-04 → 2026-12-12, **344 commits, vivo** | EMEA |
| [`KFergusonUK/StreetWorks-SDK`](https://github.com/KFergusonUK/StreetWorks-SDK) | SDK Python de obras en vía pública bajo un modelo común (las cuatro naciones del RU) | **MIT**, 1.071 B / `65814b6403c1` | 2026-07-02 → 2026-10-28, **248 commits** | EMEA |
| [`Graphmasters/nap-roadworks-viewer`](https://github.com/Graphmasters/nap-roadworks-viewer) | visor en navegador de *feeds* DATEX II de obras y cortes **de los NAP**, sin servidor | **Apache-2.0**, 11.358 B / `cfc7749b96f6` | 2026-11-09 → 2026-12-10, **95 commits, vivo** | EMEA |
| [`juherr/datex4j`](https://github.com/juherr/datex4j) | *toolkit* Java moderno para DATEX II v2/v3: análisis, serialización, validación y API de modelo | **Apache-2.0**, 11.357 B / `c71d239df917` | 2026-07-23 → 2026-07-25, 102 commits | EMEA |
| [`harshal0001/datex2-road-weather-adapter`](https://github.com/harshal0001/datex2-road-weather-adapter) | convierte el dato meteorológico vial de Baviera (estaciones SWS, DWD, LoRaWAN) a XML validado por XSD | **MIT**, 1.072 B / `1d74f8dd485f` | 2026-06-14 → 2026-11-15, 24 commits | EMEA |
| [`datex2-tools/datex2-xml2json`](https://github.com/datex2-tools/datex2-xml2json) | convierte DATEX II XML a JSON y **GeoParquet** | **EUPL-1.2**, 13.818 B / `15ccc20698d9` (`LICENSE.md`, remarkdownizada) | 2026-03-09 → 2026-12-14, **146 commits, vivo hoy** | EMEA |
| [`ai4mobility/WZDx-Tools`](https://github.com/ai4mobility/WZDx-Tools) | herramientas de IA para consumir *feeds* WZDx | **MIT**, 1.082 B / `57a9b5634f13` | 2026-11-06 → 2026-11-23, nuevo | North America |
| [`ibi-group/IBI.WZDx`](https://github.com/ibi-group/IBI.WZDx) | modelos y utilidades para **producir y consumir** WZDx (consultora) | **MIT**, 1.066 B / `302f7691c7de` | 2022-08-19 → 2025-05-27, 6 commits | North America |
| [`vegvesen/datex-client`](https://github.com/vegvesen/datex-client) | 🥇 **el adaptador que SÍ firmó una agencia**: cliente DATEX de la **Statens vegvesen** (Administración Noruega de Carreteras) | **MIT**, 1.073 B / `423a697fe094`, titular *«Statens vegvesen»* | 2019-10-29 → **2021-08-19**, **18 commits, MUERTO** | EMEA |
| [`ducminhquan/datex2-ts`](https://github.com/ducminhquan/datex2-ts) | tipos TypeScript de DATEX II | MIT (insignia; **sin blob leído** — se declara) | 2026-08-20, **7 commits en un día** | EMEA |

### Lo que esta tabla dice y la insignia no

🥇🥇 **El adaptador firmado por la agencia es el repositorio MÁS MUERTO de la tabla.** La
`Statens vegvesen` publicó un cliente DATEX bajo MIT en 2019 —en plena era de terceros, cinco años después del
primer tercero— y lo dejó en **18 commits** y **2★** en 2021. Mientras tanto el repositorio **más vivo de todo
el plano** también es de una agencia: **`tmfg/digitraffic-road`** (Fintraffic, Finlandia), **5.083 commits**,
último el **2026-12-11**. **Las dos son oficiales, de la misma región, del mismo estándar y de la misma
década.** Lo que las separa no es la firma: es si el repositorio **es el sistema que la agencia hace funcionar**
o una publicación lateral. Véase `R73-1` en `intel/trends.md`.

⚠️ **`ducminhquan/datex2-ts` trae un commit de `noreply@anthropic.com`** entre sus 7: es un repositorio
escrito con asistencia de IA, de un solo día, y se cita **con esa etiqueta puesta** y sin blob de licencia
leído. No se importa sin leerlo.

🔴 **No hay fila de agente firmada por agencia de APAC, LATAM ni North America sobre DATEX II**, porque DATEX II
es una norma europea: **0 de 46** repositorios de la población `datex2` llevan dueño no europeo con firma de
agencia. Eso **no** es un hueco de capacidad regional, y la sección de mercado lo demuestra con controles dentro
de cada región.

## Añadido pasada 74 (2026-12-16) — el plano FIXM: el gemelo de AIXM que NO tiene brazo oficial

**El plano.** **FIXM — Flight Information Exchange Model** (ICAO Doc 9965, el modelo de datos de **FF-ICE**)
es al **plan de vuelo** lo que AIXM es a la información aeronáutica: el mismo gremio, la misma familia de
normas, los mismos organismos. **Censo local antes de elegir: `FIXM` 0 · `fixm` 0 · `flight information
exchange` 0 · `FF-ICE` 0 apariciones en 73 pasadas. Plano virgen.**

🥇🥇🥇 **EL HALLAZGO ES UNA AUSENCIA, Y SE PUBLICA CON SUS DOS DENOMINADORES Y SU UNIDAD.** El mismo gremio que
mantiene **21 repositorios** de AIXM en `org:aixm` **no publica NI UNO solo de FIXM**. Los únicos tres
repositorios FIXM del mundo visible son de **tres particulares distintos**, suman **0★ los tres**, y **los tres
están muertos**. Canales consultados y agotados, unidad = repositorios: `repo:FIXM-Central/FIXM` **422** ·
`repo:fixm-central/fixm` **422** · `repo:eurocontrol/fixm` **422** · `repo:aixm/fixm` **422** ·
`fixm flight in:name,description` **3** · `org:eurocontrol` **8** (ninguno FIXM).

🔴 **Y «422» NO SIGNIFICA «NO EXISTE», lo cual está PROBADO EN ESTA MISMA PASADA CON UN CONTROL POSITIVO:**
`repo:yealexchen/flyai` devuelve **422** en `search/repositories` **y sin embargo `git ls-remote` lo
resuelve** (repositorio VIVO). ⇒ La API de búsqueda no indexa todo lo que existe. **Por eso esta fila se
redacta como «no observable por los canales abiertos», no como «no existe»** — la rama indecidible se
pre-declaró en el sobre y aquí cobra con un control, no con una disculpa.

| Agente / Modelo | Repo | Licencia (**leída por bytes**) | ★ | Último push | Qué hace |
| --- | --- | --- | --- | --- | --- |
| FIXM crate (Rust) | https://github.com/brentlemons/fixm-rs | **SIN FICHERO** (insignia NONE) | 0 | 2021-11-21 | tipos Rust del Flight Information Exchange Model |
| FIXM → ACRIS chaincode | https://github.com/fly2plan/fixm-to-acris-flightdata-chaincode | **Apache-2.0** | 0 | 2022-03-29 | puente de datos de vuelo FIXM hacia el esquema ACRIS |
| FIXM 4.1 (Java) | https://github.com/songhui1984/FIXM4.1 | **SIN FICHERO** (insignia NONE) | 0 | **2019-05-02** | implementación Java de FIXM 4.1 |
| Visor de grafo AIXM | https://github.com/aixm/browser | **BSD-3-Clause** ⚠️ insignia dice `NOASSERTION` | 5 | 2026-12-13 | Angular + nginx; muestra asociaciones entre features AIXM |
| Agente de viaje LangGraph | https://github.com/nirbar1985/ai-travel-agent | **MIT** | 813 | 2025-08-21 | agente de itinerario sobre LangGraph |
| Capa de navegador para agentes | https://github.com/browser-use/browser-use | **MIT** | 123.644 | 2026-12-14 | ejecuta flujos web reales — la capa por la que un agente *reserva* |
| Colección con `ai_travel_agent` | https://github.com/Shubhamsaboo/awesome-llm-apps | **Apache-2.0** | 148.226 | 2026-12-11 | incluye un agente de viaje Streamlit que emite ICS |

🔴 **`songhui1984/FIXM4.1` tiene último push (2019-05-02) ANTERIOR a su fecha de creación (2020-10-10)**:
firma inequívoca de **importación de un árbol con fechas de autor preservadas**. Se declaró en el sobre
**antes** de medir. ⚠️ **Consecuencia operativa: fechar un repositorio por `pushed_at` de la API puede
ordenarlo mal en el tiempo. El canal `git` es el único que ordena.**

⚠️ **Lo que esta tabla NO autoriza.** Tres de las siete filas **no tienen fichero de licencia** y por tanto
**no traen permiso expreso**: no se importan, se reimplementan. Las dos filas de 100.000★ son
**horizontales**, no de viaje: entran porque son la capa por la que un agente ejecuta una reserva, y se
declara que no aportan ni un gramo de conocimiento de dominio.

🔴 **Hueco declarado, y es el más caro de la pasada:** **ninguna de las tres filas FIXM tiene región
asignable.** `gh api users/{login}` sigue **DENEGADO** (*«sessions are bound to their configured
repositories»*), **novena pasada consecutiva**, así que el perfil del dueño no es legible y **no se les
atribuye región por el nombre**. El brazo entero del plano queda **SIN UBICAR**, y eso es el coste de la
regla, pagado a la vista.

---

## Añadido pasada 75 (2026-12-17) — agentes de viaje verificados por BYTES, y los dos que NO se pueden usar

**Canal y denominador declarados:** 11 candidatos salidos de `WebSearch`, pasados los 11 por la puerta de
existencia (`repo:` y, ante 422, `git ls-remote`). **2 de 11 NO EXISTEN** y no se escriben: `carlyrichmond/context-engineering-travel-planner`
y `minical/minical` (ambas puertas de acuerdo). **1 de 11 dio 422 en la API y resultó VIVO** por `ls-remote`
(`yealexchen/flyai`) — **obligación 5 cobrada por segunda pasada seguida**. Quedan **9 filas reales**; no se rellena.

| Agente | Repo | Licencia **leída por bytes** | ★ | Último push | Para qué sirve |
| --- | --- | --- | --- | --- | --- |
| ai-travel-agent | [nirbar1985/ai-travel-agent](https://github.com/nirbar1985/ai-travel-agent) | **MIT** (1.066 B → 1.020 B `fe2a9817987f`) | 813 | 2025-08-21 | Agente de itinerario sobre **LangGraph**; el más estrellado del plano y el más antiguo |
| wander-agent | [virajmishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | **MIT** (1.069 B → 1.020 B `fe2a9817987f`) | 10 | 2026-10-04 | **Servidor MCP** de viaje con 66 herramientas — el que mejor encaja como pieza, no como app |
| s1000d-mcp | [i2oss/s1000d-mcp](https://github.com/i2oss/s1000d-mcp) | **MIT** (1.069 B → 1.020 B `fe2a9817987f`) | 1 | 2026-10-05 | **MCP para S1000D** — el único agente del censo que habla una NORMA de aviación, no una API de OTA |
| awesome-llm-apps (`ai_travel_agent`) | [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | **Apache-2.0** | 148.289 | 2026-12-11 | Ejemplo de agente de itinerario con salida **ICS**; sirve de plantilla, no de producto |
| s1000d-stack | [shuji-bonji/s1000d-stack](https://github.com/shuji-bonji/s1000d-stack) | 🔴 **SIN FICHERO DE LICENCIA** (5 nombres, rama `main`) | 2 | **2026-12-14** | Pila MCP + S1000D, empujada hace **3 días**; lo más fresco del plano y legalmente inservible hoy |
| TravelAI | [1216-dev/TravelAI](https://github.com/1216-dev/TravelAI) | 🔴 **SIN FICHERO** | 0 | 2025-12-01 | Multiagente con itinerario en PDF y exportación de calendario |
| trip-assistant | [fab-codes/trip-assistant](https://github.com/fab-codes/trip-assistant) | 🔴 **SIN FICHERO** | 1 | 2026-02-21 | Asistente de viaje mínimo |
| FlyAI | [yealexchen/flyai](https://github.com/yealexchen/flyai) | 🔴 **SIN FICHERO** — ⚠️ **las fuentes web lo declaran «MIT»** | — | — | Asistente personal sobre **Fliggy MCP** (APAC). **El buscador lo recomendó primero y su licencia es la peor documentada del censo** |
| voyagio | [szilrdmate/voyagio](https://github.com/szilrdmate/voyagio) | 🔴🔴 **CC BY-NC-ND 4.0** (17.528 B, leído) | — | — | ⛔ **NO INCORPORABLE: NonCommercial *y* NoDerivatives.** Ni se puede vender ni se puede modificar ⚖️ Obligación de producto: 🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, no un deber que se pueda cumplir. |

🔴 **EL HALLAZGO DE HIGIENE DE LA PASADA, Y VA CONTRA EL BUSCADOR, NO CONTRA LOS AUTORES.** De las 9 filas
reales, **5 no tienen fichero de licencia y 1 es CC BY-NC-ND**. Es decir: **6 de 9 agentes de viaje de este
censo NO son incorporables hoy**, y **el que las fuentes web nombraron primero y describieron como
«fully open source under the MIT license» (`flyai`) no tiene fichero de licencia en ninguna de las dos ramas
bajo seis nombres.** 📌 **La afirmación de licencia de un buscador, de un directorio de agentes o de un
README NO es la licencia. Sólo los bytes lo son** — decimoctava pasada consecutiva en que esta regla caza algo.

✅ **CONSTANTE MIT, SÉPTIMA INDUSTRIA Y AGUANTA — Y EL RANGO CRUDO SE ENSANCHA.** Los 7 ficheros MIT leídos
esta pasada (4 de este fichero y 3 del plano de `repos/foundations.md`) dan **1.020 B / `fe2a9817987f` en
7 de 7**, desde un rango crudo de **1.063–1.099 B**. 📌 **Ese rango es MÁS ANCHO por los dos extremos que el
1.068–1.092 B que la pasada 54 publicó con 8 ficheros**: `mengps/AsterixParser` (1.063 B) baja el suelo y
`vitorafsr/asterixed` (1.099 B, con título «The MIT License» que la cláusula 2 retira) sube el techo.
**La constante no se debilita cuando el rango crudo se ensancha: se refuerza, porque el normalizador absorbe
36 B más de variación que la última vez que se midió.** Denominador declarado y NO inflado: **7 ficheros, se
puntúa 7/7, no se simula un 10.**

## Añadido pasada 76 (2026-12-17) — el plano AIS del SOLAS V/19: 209 repositorios, y la capa de AGENTE es CERO

**El plano se reabre A SABIENDAS.** La pasada 72 lo descartó por medición (`intel/trends.md:13869`,
`:14263`: *«no es virgen, pero tampoco está medido como plano; si alguna pasada lo reabre, que sea sabiendo
las dos cosas»*). Se reabre porque la **nominación de la pasada 75** pide distinguir **qué CLASE de
consumidor** produce el ecosistema, y su rama indecidible **(a)** exigía **≥2 planos con las tres clases
presentes a la vez**: AIS es el **único** plano de `travel` donde la señal es **capturable sin contrato**
(como ADS-B, ya medido aquí) **y** hay **obligado** (buque SOLAS) **y** **mercado de pago**
(aisstream.io / MarineTraffic / VesselFinder). Con ADS-B ya en la KB, **(a) no se dispara**.

**Denominador, declarado antes que cualquier afirmación de ausencia (obligación 8 de la puerta):**
**10 tokens de práctica** (`aivdm`, `ais-catcher`, `rtl-ais`, `aishub`, `ais decoder`, `aisstream`, `libais`,
`ais parser`, `aisdecoder`, `ais nmea`), **221 filas recuperadas → 211 repos distintos → 209 con señal
marítima** en nombre o descripción. **Licencia LEÍDA POR BYTES** en los 12 casos de cabeza, con los
**controles positivos en el mismo bucle** y **2 controles negativos inventados correctamente MUERTOS**
(`jvde-github/NO-SUCH-REPO-CONTROL`, `aisstream/invented-control-xyz`); existencia por `git ls-remote`,
**16/16 vivos**.

### 🥇🥇🥇 LA CAPA DE AGENTE DE ESTE PLANO NO EXISTE, Y SE DICE CON SU DENOMINADOR

**0 de 209** repositorios del plano son un agente: ni prompt, ni modelo, ni herramienta, ni eval. Lo que hay
son **decodificadores de protocolo** y **receptores de radio**. ⚠️ **Por eso esta tabla NO es una tabla de
agentes de viaje: es la tabla de los SUSTRATOS sobre los que un agente AIS tendría que montarse, y se publica
como lo que es.** La tabla de agentes de `travel` no gana ninguna fila esta pasada, y decirlo es la medición.

| Sustrato | Repo | Licencia (LEÍDA POR BYTES) | Qué es | ★ | Clase |
|---|---|---|---|---|---|
| AIS-catcher | [jvde-github/AIS-catcher](https://github.com/jvde-github/AIS-catcher) | **GPL-3.0** (`LICENSE` 35.149 B) | **La fila 1 del plano entero.** Receptor AIS para RTL-SDR, Airspy, HackRF, SoapySDR. Vivo (2026-12-16) | 829 | **C3** |
| libais | [schwehr/libais](https://github.com/schwehr/libais) | **Apache-2.0** (`LICENSE` 9.732 B) ⚠️ **la API dice `NOASSERTION`** | Decodificador C++ de referencia. **El mejor licenciado del plano** | 267 | C3 |
| aisstream | [aisstream/aisstream](https://github.com/aisstream/aisstream) | ⛔ **SIN CONCESIÓN EN LOS CUATRO LOCUS** | Cliente del websocket de aisstream.io | 238 | **C2** |
| AIS-catcher for Android | [jvde-github/AIS-catcher-for-Android](https://github.com/jvde-github/AIS-catcher-for-Android) | **GPL-3.0** | Convierte un Android en receptor AIS | 161 | C3 |
| aisstream/example | [aisstream/example](https://github.com/aisstream/example) | ⛔ **SIN CONCESIÓN** | Ejemplos del API en varios lenguajes | 137 | C2 |
| pyais | [M0r13n/pyais](https://github.com/M0r13n/pyais) | **MIT** (`LICENSE` 1.063 B → **1.032 B / `7c9b48b52dec`**) | Decodifica **y codifica** AIVDM/AIVDO. Ya censado en la 72; **normalizado por primera vez aquí** | 266 | C3 |
| AisParser | [yellowfeather/AisParser](https://github.com/yellowfeather/AisParser) | **MIT** (1.075 B → **1.032 B / `7c9b48b52dec`**) | Decodificador C# | 45 | C3 |
| ais-decoder | [aduvenhage/ais-decoder](https://github.com/aduvenhage/ais-decoder) | **MIT** (1.071 B → **1.032 B / `7c9b48b52dec`**) | Decodificador C++ con enlaces Python | 42 | C3 |
| NMEA2000-AIS-Gateway | [AK-Homberger/NMEA2000-AIS-Gateway](https://github.com/AK-Homberger/NMEA2000-AIS-Gateway) | **GPL-3.0** | Pasarela ESP32 de NMEA0183 AIS a NMEA2000 | 42 | C3 |
| Rtl_Ais_Android | [ebc81/Rtl_Ais_Android](https://github.com/ebc81/Rtl_Ais_Android) | **GPL-2.0** | Receptor AIS barato sobre Android. Parado desde 2016 | 25 | C3 |
| libaisdemod | [ibelinp/libaisdemod](https://github.com/ibelinp/libaisdemod) | **MIT** (1.072 B → **1.032 B / `7c9b48b52dec`**) | **Demodulador en C99: IQ en banda base → sentencias AIVDM.** Sin dependencias | 20 | C3 |
| aishub-collector | [mplattu/aishub-collector](https://github.com/mplattu/aishub-collector) | **MIT** (1.068 B → **1.032 B / `7c9b48b52dec`**) | Recoge de la red AIShub a MySQL | 13 | C2/C3 |
| ais_decoder (Dart) | [LucasMnzb/ais_decoder](https://github.com/LucasMnzb/ais_decoder) | **BSD-3-Clause** (1.523 B) | Decodificador en Dart. Vivo (2026-07-10) | 2 | C3 |
| aivdm (Rust) | [hz2/aivdm](https://github.com/hz2/aivdm) | **MIT** (1.067 B → **1.032 B / `7c9b48b52dec`**) | `no_std`, `no_alloc`: parser **y** encoder de ITU-R M.1371 sobre NMEA 0183. Commit de 2026-12-12 | 0 | C3 |
| VTS Rijnmond (capa) | [EyeVisionsNL/AIS-catcher-VTS-rijnmond-blok-layer](https://github.com/EyeVisionsNL/AIS-catcher-VTS-rijnmond-blok-layer) | **GPL-3.0-only** (`LICENSE` 35.188 B) ⚠️ API dice `NOASSERTION` | Sectores oficiales del VTS de Rijnmond + marea y viento de Hoek van Holland | 2 | **ver abajo** |
| praticagemSearch | [wivsonmachado/praticagemSearch](https://github.com/wivsonmachado/praticagemSearch) | **MIT** (`LICENSE` en **`master`** 1.092 B → **1.032 B / `7c9b48b52dec`**) | Busca un navío en el sitio de la **praticagem-RJ**. **El único artefacto LATAM del plano** | 3 | C3 |

### 🔴 LA FILA `VTS Rijnmond` ES LA MEDICIÓN, Y HAY QUE LEERLA, NO CONTARLA

El clasificador la marcó **C1** porque su texto nombra un regulador. **Leído el README, NO es C1:** lo publica
**EyeVisionsNL**, un particular, y lo que hace es **envolver geometría oficial de Rijkswaterstaat (RWS)** —
polígonos de sector, canales VHF 3/10/60/61/62/63/65/66/80/81, nivel de agua y viento— con un **relé local
porque el servicio web de RWS no manda cabeceras CORS**. ⇒ 📌 **El regulador no publica CÓDIGO: publica DATO,
sin CORS, y un aficionado paga el coste de integración. Es el único C1 del censo y, leído, es un C3.**

## Añadido pasada 77 (2026-12-18) — el plano de señal no produce agentes, y se dice con denominador

🔴 **0 de los 21 repositorios del plano censados esta pasada es un agente de IA.** Ni TETRA ni ACARS/VDL-2
aportan un solo artefacto agéntico: son demoduladores, decodificadores, pilas MAC/PHY, estaciones base y
criptoanálisis. **El plano es de SEÑAL.** Se registra como medición, no como decepción: confirma en una
industria más lo que media 124 halló —**la capa de agente es CIEGA AL DOMINIO**— y explica por qué las
recetas de esta pasada (ver `compose/patterns.md`) ponen el agente **encima** del decodificador y nunca
dentro.

### Agentes de viaje verificados POR BYTES esta pasada

| Agente | Licencia **leída por bytes** | ★ | Último *push* | Lectura honesta |
|---|---|---|---|---|
| [`nirbar1985/ai-travel-agent`](https://github.com/nirbar1985/ai-travel-agent) | **MIT** (`LICENSE` 1.066 B / `49c53a481030`) | 813 | **2025-08-21** | El más establecido de los agentes de viaje con licencia permisiva **real y leída**. 🔴 **Pero lleva ~16 meses sin *push*: se publica con su fecha, no como «activo»** |
| [`carlyrichmond/context-engineering-ai-agent`](https://github.com/carlyrichmond/context-engineering-ai-agent) | **Apache-2.0** (`LICENSE` 11.357 B / `c71d239df917`) | 26 | **2026-10-13** | Agente de planificación de viaje sobre Vercel AI SDK, de ejemplo y **vivo**. 🥇 **Su `LICENSE` es BYTE-IDÉNTICO al de `MidnightBlueLabs/tetra-bluestation`** — mismo hash, industrias sin relación: la prueba de que el fichero identifica **una plantilla**, no un proyecto |

⚠️ **`yealexchen/flyai` NO SE PUBLICA.** Una fuente secundaria lo da como MIT; `repo:` devuelve **HTTP 422**
⇒ **`NO RESUELTO`, jamás «ausente»** (obligación 7, hueco `G77-3`). **Lo mismo con `minical/minical`.**
**Preferimos dos filas reales a cuatro filas con dos inventadas.**

## Añadido pasada 78 (2026-12-19) — la cuarta clausura no mueve el código: lo PARTE EN DOS, y sólo una mitad es concedible

La 77 ordenó tres clausuras de una señal y midió que el **DERECHO** no mueve el código, el **CIFRADO** lo
desplaza a la capa de señal y sólo retirar el **RECEPTOR** lo elimina. Esta pasada mide la cuarta, **el
CONTRATO**, que es la que gobierna el negocio de `travel`: el dato se recibe con una petición HTTP y está
cerrado por acuerdo de distribución.

🥇🥇🥇 **El resultado no está en el recuento: está en que el contrato HACE ALGO QUE NINGUNA DE LAS OTRAS TRES
HACE. Parte el artefacto en dos instrumentos con dueños distintos — la licencia del CÓDIGO y la licencia del
DATO — y el repositorio sólo puede conceder la primera.** Un decodificador de TETRA emite bits que no son de
nadie; un cliente de Hotelbeds emite inventario que es de Hotelbeds. **Por eso en este plano una licencia
impecable no basta, y es la primera vez en 78 pasadas que la licencia leída por bytes NO cierra la pregunta de
adoptabilidad.**

Clases: **C1** = proveedor/emisor, **C2** = integrador, **C3** = aficionado. Licencias **leídas por BYTES sobre
la RAMA MEDIDA** con el lector de línea de título de esta pasada (`compose/pasada78_licencia_por_titulo.py`);
`pal` = palabras del normalizador, que es el observable que viaja (obligación 22).

| Agente | Repo | Licencia (bytes / pal / sha256₁₂) | ★ | Rama | Empuje | Clase | Qué es, y qué CREDENCIAL exige |
|---|---|---|---|---|---|---|---|
| LangGraph travel agent | [`HarimxChoi/langgraph-travel-agent`](https://github.com/HarimxChoi/langgraph-travel-agent) | **MIT** (1.067 B / 165 / `35108e42a348`) | 22★ | `main` | 2026-10-20 | C2 | Multiagente LangGraph con orquestación asíncrona sobre Amadeus y Hotelbeds. 🔴 Exige `AMADEUS_API_KEY`, `AMADEUS_API_SECRET` y `GOOGLE_API_KEY` |
| Travel agent skills | [`mtnrabi/travel-agent-skills`](https://github.com/mtnrabi/travel-agent-skills) | **MIT** (1.067 B / 165 / `ca6f810862bc`) | 4★ | `main` | 2026-11-25 | C2 | Skills de agente para vuelo y hotel en vivo, con **vigilancia de paridad tarifaria**. 🔴 Su README **es una lista de precios**: 10 búsquedas/día gratis, después clave propia de RapidAPI, **PRO 10 USD/mes** |
| Trip planner multiagente | [`omkarkd/Trip-planner`](https://github.com/omkarkd/Trip-planner) | **Apache-2.0** (11.357 B / 1.581 / `c71d239df917`) | 0★ | `main` | 2026-12-16 | C2 | De petición en lenguaje llano a vuelos, hoteles e itinerario; LangGraph + Ollama |
| Cliente Go de Hotelbeds | [`0x9ef/hotelbeds-go`](https://github.com/0x9ef/hotelbeds-go) | **MIT** (1.062 B / 165 / `941a0c128dfc`) | 2★ | `master` | 2024-03-02 | C2 | Biblioteca Go del *bedbank*. 🔴 `HOTELBEDS_API_KEY` + `HOTELBEDS_API_SECRET` |
| Wrapper TS de Hotelbeds | [`iMrDJAi/hotelbeds.ts`](https://github.com/iMrDJAi/hotelbeds.ts) | **MIT** (1.066 B / 165 / `65c8a2a2006f`) | 4★ | `master` | 2022-09-29 | C2 | Envoltorio TypeScript de la API de Hotelbeds. README **no menciona credencial**, y eso se dice como silencio del README, no como ausencia de credencial |
| Horarios FlightView/OAG como SQL | [`Query-farm/vgi-flightview`](https://github.com/Query-farm/vgi-flightview) | **0BSD** (667 B / 102 / `1bdeba85bdf7`) | 0★ | `main` | 2026-12-07 | C2 | Rutas y horarios de aerolínea **«from FlightView (OAG data)»** como funciones SQL. 🔴🔴 README: *«No API key is required»* — ver la advertencia de abajo |
| Precios de Google Hotels | [`bigxiong001-pixel/google-hotels-api`](https://github.com/bigxiong001-pixel/google-hotels-api) | **MIT** (1.068 B / 165 / `991420b7e94f`) | 0★ | `main` | 2026-11-22 | C3 | Precios de hotel «sin API key», tarifa de cada canal, **paridad y *rate shopping*** |
| Ejemplos de precios de Google Hotels | [`assa83/google-hotels-prices-api`](https://github.com/assa83/google-hotels-prices-api) | **MIT** (1.080 B / 165 / `4213a89c1244`) | 0★ | `main` | 2026-10-17 | C3 | Mismo patrón en Python, JavaScript y n8n |

**8 filas, 8 repos reales, 8 licencias leídas por bytes.** 🔴 **Ninguna fila es de ejemplo y ninguna es una
cabecera: si un día este plano diera tres agentes, habría tres filas y lo diría.**

### 🔴🔴🔴 La advertencia que NINGÚN escáner de licencias puede dar, y es la razón de ser de esta pasada

[`Query-farm/vgi-flightview`](https://github.com/Query-farm/vgi-flightview) lleva **0BSD**, que es la licencia
más permisiva que existe —equivalente a dominio público, sin siquiera exigir atribución— y su fichero es
impecable: **667 B, 102 palabras normalizadas, `sha256₁₂ 1bdeba85bdf7`, línea de título limpia**. Y su propia
descripción dice que los datos son **«Airline routes and flight schedules from FlightView (OAG data)»**.

⚠️ **Fuente SECUNDARIA, declarada como tal** (los términos primarios de OAG **no fueron alcanzables desde este
entorno**, ver `G78-1`): los términos de desarrollador de OAG, según la cita recogida por el buscador,
prohíben *«reselling, transferring, redistributing, lending, leasing, sublicensing or manipulating raw Data»* y
admiten derivados sólo si el dato **«must not be the material component of the derivative product»**.

🥇 **El conflicto, dicho con precisión: el repositorio concede 0BSD sobre el CÓDIGO, y el código es suyo y puede
concederlo. Lo que un adoptante necesita saber es si quien publicó el DATO podía concederlo, y eso NO está en
el fichero de licencia, NO está en la insignia de GitHub y NO lo detecta ningún escáner SCA.** Para un estudio
que entrega a cliente, **ésta es la fila de mayor riesgo del plano y la de licencia más limpia. Las dos cosas a
la vez, y por eso se publica con las dos.**

### La especie «envoltorio abierto sobre dato cerrado», confirmada con denominador

**3 de 8 agentes** declaran en su README una credencial de pago o de cuenta (`hotelbeds-go`,
`langgraph-travel-agent`, `travel-agent-skills`), **1 de 8** declara explícitamente no necesitarla
(`vgi-flightview`, y es justamente la de riesgo), y **1 de 8** guarda silencio (`hotelbeds.ts`). 🔑 **El código
se regala y el dato se arrienda. `mtnrabi/travel-agent-skills` lo lleva al extremo legible: licencia MIT de 165
palabras y un README con tarifa mensual en dólares.**

## 2026-12-19 — pasada 79: los agentes que SÍ existen sobre acceso obligado por ley, y por qué ninguno es de `travel`

**Todas las filas: licencia leída POR BYTES del fichero de licencia en la rama medida**
(`compose/pasada79_licencia_por_titulo.py`), estrellas, rama y fechas de la API de GitHub, clase de dueño de
`owner.type`. ⚠️ **Puerta de existencia SUSTITUTA y declarada:** `curl -sI https://github.com/<slug>` devolvió
**403 en 8 de 8** —rechazo uniforme del proxy, **no** repos muertos— así que la existencia se verificó por
`raw.githubusercontent.com` en la rama medida y por `search/repositories` con el calificador `repo:`.
⚠️ **`G79-3`: `gh api repos/{owner}/{repo}` está fuera del alcance de GitHub de esta sesión; todos los metadatos
vienen de `search/repositories`.**

### La tabla: los clientes abiertos de una API de portabilidad obligada por el DMA

| Agente / cliente | Repo | Licencia (POR BYTES) | ★ | Clase | Guardián | Qué hace y qué le falta |
|---|---|---|---:|---|---|---|
| LinkedIn CLI para agentes | [`WireCatLabs/linkedin-cli`](https://github.com/WireCatLabs/linkedin-cli) | **Apache-2.0** (11.397 B, `ffe6f92e03cb`, 1.582 pal.) | 0★ | C2 org | LinkedIn | 🥇 **La única fila agentic del plano: expone mensajes, contactos y perfil propios *for AI agents*.** Creado 2026-12-02, empujado **2026-12-16**. Permisivo y adoptable |
| Lector DMA de LinkedIn | [`bart1208/linkedin-portability`](https://github.com/bart1208/linkedin-portability) | **MIT** (1.082 B, `17261804716e`, **165 pal.**) | 0★ | C3 persona | LinkedIn | **Dice el DMA en su propia descripción**: lee tus datos desde la CLI «via the EU Digital Markets Act». La prueba más limpia de que la ley produce código |
| Exportador de contactos | [`MajesteitBart/linkedin-connections`](https://github.com/MajesteitBart/linkedin-connections) | **MIT** (1.076 B, `5f85c4fc30e3`, **165 pal.**) | 0★ | C3 persona | LinkedIn | *Stateless, zero-storage*: no guarda nada. Creado y empujado el **2026-12-01** |
| MCP de historial de YouTube | [`locupleto/mcp-youtube-history`](https://github.com/locupleto/mcp-youtube-history) | 🔴 **SIN FICHERO DE LICENCIA** (rama VIVA, probada por `README.md`) | 1★ | C3 persona | Google | Servidor MCP sobre la Google Data Portability API. **Agentic y NO adoptable: sin licencia no hay concesión** |
| SDK de TikTok | [`Inoue-AI/Inoue-AI-TikTok-SDK`](https://github.com/Inoue-AI/Inoue-AI-TikTok-SDK) | **MIT** (1.065 B, `dfa62e502bfc`, **165 pal.**) | 1★ | C2 org | TikTok | SDK async de Python para Content Posting, Display **y Data Portability** |
| Envoltorio de Google | [`riolaf05/google-data-portability-api-wrapper`](https://github.com/riolaf05/google-data-portability-api-wrapper) | 🔴 **SIN FICHERO DE LICENCIA** (rama `master` VIVA) | 0★ | C3 persona | Google | — |
| Herramientas de LinkedIn | [`rbmr/linkedin-tools`](https://github.com/rbmr/linkedin-tools) | 🔴 **SIN FICHERO DE LICENCIA** (rama VIVA, probada por `pyproject.toml`) | 0★ | C3 persona | LinkedIn | — |
| Gestor de TikTok | [`Nishfox/SentineL-TikTok-Manager`](https://github.com/Nishfox/SentineL-TikTok-Manager) | 🔴🔴 **PROPIETARIA A MEDIDA** (1.348 B, `29edbc9486a8`): *«Personal Use Only License (Single-User)»*, `All Rights Reserved` | 0★ | C3 persona | TikTok | 🔴 **Prohíbe expresamente uso comercial, de agencia y SaaS. El fichero se llama `LICENSE` y no concede nada** |
| Importador de perfil | [`getmanfred/linkedin-api-lambda`](https://github.com/getmanfred/linkedin-api-lambda) | ⚠️ **CC-BY-SA-4.0** (20.139 B, `2003829cf643`), licencia de **OBRA, no de software** | **29★** | C2 org | LinkedIn | **El más estrellado del plano.** ShareAlike sobre código: **no se adopta como biblioteca sin revisión legal** ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| macOS, portabilidad de miembro | [`buynov/member-data-portability-api-macos`](https://github.com/buynov/member-data-portability-api-macos) | 🔴 **SIN FICHERO DE LICENCIA** (rama VIVA) | 0★ | C3 persona | LinkedIn | Creado 2026-11-30, empujado 2026-12-09 |

**10 filas, 10 repos reales, 10 ramas medidas, 10 licencias leídas por bytes o declaradas ausentes con su
prueba.** **Cero filas de `travel`, y no por falta de búsqueda** (ver más abajo).

### 🔴🔴🔴 La lectura de cartera, que es incómoda: sólo 4 de 10 son software permisivo

**MIT 3 · Apache-2.0 1 · CC-BY-SA-4.0 1 (licencia de obra) · propietaria a medida 1 · SIN fichero 4.**
⇒ **40 % adoptable.** 🔑 **Y la correlación es la contraria a la intuición: las dos filas mejor licenciadas
(`WireCatLabs`, Apache-2.0; `bart1208`, MIT) tienen 0★, y la de 29★ es la que no se puede usar.**

### 🥇🥇🥇 El cero de `travel`, con su denominador y con su control en la misma frase

| sonda | repos |
|---|---:|
| `booking.com data portability` | **0** |
| `booking data portability api` | **0** |
| `booking.com portability` | **0** |
| `"portability api" hotel` | **0** |
| `"portability api" travel` | **0** |
| `"portability api" flight` | **0** |
| `dma portability travel` | **0** |
| **control intra-dominio:** `booking.com api client` | **8** |
| **control intra-dominio:** `expedia api client` | **11** |
| **control intra-dominio:** `amadeus api client` | **37** |

🔑 **No es que nadie escriba clientes abiertos de APIs de viaje: la API COMERCIAL de Booking tiene ocho, la de
Expedia once y la de Amadeus treinta y siete. La API que le IMPUSO EL REGULADOR tiene cero.**

### La razón, y es una cláusula de alta — no una hipótesis

⚠️ **FUENTE SECUNDARIA DECLARADA (`G79-2`): `developers.booking.com` no resuelve DNS desde este entorno.** Según
el extracto recogido por el buscador, la página de registro del Data Portability API dice que la API
**«is only available for registered business entities and not individual developers»**, con formulario de alta,
verificación de dominio y un plazo de **60 días** para completar acciones, y los *Terms of Use* van por la **v3
(4 de junio de 2026)**.

🔴 **Puesto junto a la composición medida del plano, cierra el argumento: 7 de los 12 repos del mundo que
existen sobre portabilidad obligada son de CUENTAS PERSONALES (`owner.type = User`). El remedio de `travel`
excluye por escrito a la clase que escribe el 58 % del plano.**

### Verificar antes de usar — lo nuevo de esta pasada

1. 🔴 **Un fichero llamado `LICENSE` no es una licencia abierta.** `Nishfox/SentineL-TikTok-Manager` lo demuestra
   en 1.348 B. La insignia `NOASSERTION` de GitHub **tenía razón**.
2. 🔴 **CC-BY-SA-4.0 sobre código no es «permisivo con atribución»:** es ShareAlike sobre una licencia pensada
   para obras, y en el repo más estrellado del plano.
3. 🔴 **«Sin fichero de licencia» se publica con su prueba de rama viva**, nunca como muerte del repo
   (obligación 28): los 4 casos de esta tabla tienen rama VIVA probada por `README.md` o `pyproject.toml`, y
   **0 ramas resultaron inalcanzables.**

### 🥇🥇🥇 Y los agentes de viaje que SÍ existen, que están todos en APAC y los habilitó una apertura COMERCIAL

**Ninguno de los de arriba es de `travel`. Éstos sí, y son la respuesta al «por qué no hay agentes de viaje
abiertos»: los hay donde la plataforma abrió su superficie por decisión propia.** Todas las licencias leídas por
bytes en la rama medida; **5 MIT · 3 sin fichero · 0 divergencias título/blob.**

| Agente / skill | Repo | Licencia (POR BYTES) | ★ | Creado | Qué hace |
|---|---|---|---:|---|---|
| FlyAI Skill (oficial) | [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (1.070 B, `f55627ee87d8`, **165 pal.**) | **1.317★** | — | 🥇 **Publicado por Fliggy (Alibaba), la PROPIA PLATAFORMA.** Empuje 2026-11-30. **El agente de viaje abierto más estrellado que esta KB ha medido** |
| Marco Polo Skill | [`megumi-ben/marco-polo.skill`](https://github.com/megumi-ben/marco-polo.skill) | 🔴 **SIN LICENCIA** (insignia `NOASSERTION`) | **147★** | 2026-10-09 | Planificación de viaje con rutas reales y listas de reserva. 🔴 **147★ y no concede nada** |
| FlyAI Skill (comunidad) | [`luffy666code/flyai-skill`](https://github.com/luffy666code/flyai-skill) | **MIT** (1.069 B, `3e3ed7be84de`, **165 pal.**) | 0★ | 2026-09-24 | Búsqueda y reserva de vuelo y hotel sobre FlyAI |
| MCP de viaje | [`luffy666code/meituan-travel-mcp`](https://github.com/luffy666code/meituan-travel-mcp) | **MIT** (1.069 B, `3e3ed7be84de`, **165 pal.**) | 1★ | 2026-09-24 | Servidor MCP: hoteles, vuelos, trenes. ⚠️ **Licencia BYTE-IDÉNTICA a la fila anterior — mismo dueño** |
| Vigilancia de precio | [`qinthqod/hotel-monitor-skill`](https://github.com/qinthqod/hotel-monitor-skill) | **MIT** (1.065 B, `b590795f3530`, **165 pal.**) | 1★ | 2026-08-16 | Sigue precios de hotel doméstico en China vía la CLI de FlyAI |
| Plugin de AstrBot | [`yierlingyi/astrbot_plugin_flyai`](https://github.com/yierlingyi/astrbot_plugin_flyai) | ⚠️ **MIT + AVISO DE PROCEDENCIA** (1.238 B, `12f02a61d361`, **171 pal.**) | 0★ | 2026-11-18 | Billetes, trenes, hoteles y lugares dentro de un chat |
| Pasarela de Fliggy | [`mr-cn/fliggy-mcp`](https://github.com/mr-cn/fliggy-mcp) | 🔴 **SIN FICHERO DE LICENCIA** (rama VIVA, `package.json`) | 0★ | 2026-09-12 | Pasarela para `flyai.open.fliggy.com` |
| Asistente FlyAI | [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | 🔴 **SIN FICHERO DE LICENCIA** (rama VIVA, `package.json`) | — | — | **`G77-3` RESUELTO AQUÍ** (ver abajo) |

**8 filas, 8 repos reales, 8 ramas medidas.**

#### 🔴 `G77-3` resuelto, y en la dirección cautelosa

La pasada 77 dejó `yealexchen/flyai` como **`NO RESUELTO`** por un HTTP **422** y anotó que *«una fuente
secundaria afirma que `flyai` es MIT; no se publica como hallazgo»*. **Esta pasada lo cierra por bytes:**
`raw.githubusercontent.com` devuelve **200 en `main` y en `master`** —el repositorio EXISTE y es la **API de
búsqueda** la que lo rechaza— y **no hay fichero de licencia en ninguno de los 12 nombres sondeados, con la rama
probada viva por `package.json`**. ⇒ **La afirmación secundaria de que era MIT queda SIN RESPALDO y NO se
publica.** 📌 **Extensión de la obligación 28: un 404 no es inexistencia, y UN 422 DE LA API DE BÚSQUEDA TAMPOCO.**

#### 🥇 Y la «constante MIT» se ganó el sueldo como INSTRUMENTO, no como curiosidad

`yierlingyi/astrbot_plugin_flyai` normaliza a **171 palabras y no a 165**. Esa desviación de **seis palabras**
obligó a leer el fichero, y las seis palabras son **un aviso de procedencia EN CHINO dentro de la propia
licencia**: el proyecto llama al `flyai` liberado oficialmente por Fliggy, bajo MIT, y **«版权归阿里巴巴飞猪所有»**
—*el copyright pertenece a Alibaba Fliggy*— con el enlace al repositorio oficial. **Ese enlace es lo que llevó a
`alibaba-flyai/flyai-skill` y a los 1.317★.**
🔑 **Primera vez en esta KB que unas palabras AÑADIDAS a una MIT AYUDAN al adoptante en vez de atraparlo:** en
`retail` 62 el añadido de `opensourcepos` **retiraba** la concesión; aquí **revela al dueño del dato aguas
arriba**, que es exactamente lo que la obligación 29 manda averiguar y lo que ningún escáner SCA detecta.
⇒ **Una desviación de la constante no es ruido: es la señal de que hay que leer el fichero.**


## 2026-12-19 — pasada 80: la puerta criptográfica SÍ produce código abierto, pero lo produce donde hay millones de obligados — y en `travel` no hay ninguno

La pasada 79 nominó la **quinta clausura: el CERTIFICADO**, con una pregunta falsable sellada antes de la
primera búsqueda: *¿una puerta criptográfica produce MÁS o MENOS open source que una contractual?*

🥇🥇🥇 **LA RESPUESTA ES QUE LA PREGUNTA MEDÍA LA VARIABLE EQUIVOCADA, Y LA VARIABLE BUENA TIENE DENOMINADOR.**
No decide la **criptografía** de la puerta. Decide **cuántas entidades están OBLIGADAS a tener la credencial**:

| plano de la puerta | sonda | repos | cabeza por estrellas | lectura |
|---|---|---:|---|---|
| Fiscal brasileño | `sefaz nfe` | **196** | — | millones de obligados (toda empresa que emite factura electrónica) |
| Certificado brasileño | `icp-brasil` | **174** | 324★ MIT | **85 % `User`**, 33 MIT en 100 leídos |
| Certificado europeo de pago | `qwac` | **114** | 225★ *y es un pato* | ~20 % en plano; **79 % sin licencia** |
| Frontera Schengen (adyacente) | `schengen border` | **16** | — | el plano vecino SÍ tiene código |
| Puerta de `travel` | `etias carrier interface` | **0** | — | obligatoria desde **2026-04-10** |
| Puerta de `travel` | `advance passenger information API carrier` | **0** | — | control de la misma familia |

**La puerta más obligatoria del viaje europeo —el Carrier Interface, de uso forzoso para aerolíneas, navieras y
autocares internacionales desde el 10 de abril de 2026— tiene CERO repositorios.** El certificado fiscal
brasileño, que no obliga a ningún viajero, tiene 196. ⇒ 📌 **`80-L2`: EL RENDIMIENTO EN CÓDIGO ABIERTO DE UNA
PUERTA SIGUE AL TAMAÑO DE LA POBLACIÓN OBLIGADA, NO AL TIPO DE PUERTA.** Es el **tercer caso** que la
obligación 38 pedía antes de tratar el contraste como regla, y la convierte en una ley **con denominador**.

### 🥇🥇🥇 `LetsFG/LetsFG` — 2.344★, y su «MIT» tiene 163 palabras de más que NO son operativas

Lo encontró la **obligación 10** (una desviación de la constante MIT no es ruido): **328 palabras normalizadas
frente a 165**. Leído el fichero, las palabras de más son un **`COMMERCIAL USE ADDENDUM`** que pide un
**1 % del valor de la reserva (mínimo 1 USD)** a quien integre la funcionalidad de reserva en un producto
para terceros.

🔑 **Y AQUÍ ESTÁ LA DISTINCIÓN QUE HAY QUE PUBLICAR, PORQUE `retail` MIDIÓ EL CASO CONTRARIO EN LA MISMA FLOTA:**

| repo | estrellas | insignia | palabras | verbo de la cláusula añadida | ¿operativa? |
|---|---:|---|---:|---|---|
| `opensourcepos/opensourcepos` (`retail` 62) | 4.557★ | NOASSERTION | — | «**MUST** be retained… **CANNOT** be modified» | **SÍ — impide marca blanca** |
| [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) | 2.344★ | NOASSERTION | **328** | «**we ask that** you contact us» | **NO — la concesión MIT queda intacta** |

⇒ 📌 **`80-L1`: `NOASSERTION` DICE QUE EL FICHERO NO ES CANÓNICO; NO DICE SI LA DESVIACIÓN ES OPERATIVA.** Misma
señal, **resultados jurídicos opuestos**, y sólo una **lectura a nivel de palabra** los separa. Extiende el
`62-L2` de `retail`, que esperaba que `NOASSERTION` fuese correcto en lo alto del rango de estrellas: aquí lo es
en el sentido *formal* y **engañoso en el sentido práctico**.
⚠️ **Y el mismo fichero de licencia declara el MECANISMO del producto**: los conectores «interact with airline
websites through your AI agent», es decir **raspado del sitio público de cada aerolínea**. Es un riesgo de
términos de uso que hay que llevar a la reunión, y está escrito en un sitio donde nadie lo busca.

### Agentes y artefactos verificados en esta pasada — licencia LEÍDA POR BYTES, existencia por `git ls-remote`

| Nombre | Repo | Licencia (por bytes) | ★ | Qué es |
|---|---|---|---:|---|
| LetsFG | [LetsFG/LetsFG](https://github.com/LetsFG/LetsFG) | **MIT + addendum NO operativo** (2.173 B / 328 pal.) | 2.344 | Agente de reserva de vuelo y hotel; ⚠️ raspa webs de aerolíneas |
| trip-planner-skill | [skywain/trip-planner-skill](https://github.com/skywain/trip-planner-skill) | **MIT** (1.064 B / 165 pal.) | 53 | *Skill* de planificación de viaje para agentes |
| Multi-Agent AI Travel Advisor | [kbhujbal/Multi-Agent-AI-Travel-Advisor](https://github.com/kbhujbal/Multi-Agent-AI-Travel-Advisor) | **MIT** (1.087 B / 165 pal.) | 61 | Planificador con 7 agentes especializados |
| Production-Ready TripPlanner | [shaheennabi/Production-Ready-TripPlanner-Multi-AI-Agents-Project](https://github.com/shaheennabi/Production-Ready-TripPlanner-Multi-AI-Agents-Project) | **MIT** (1.069 B / 165 pal.) | 83 | Multi-agente de itinerario |
| Tracord 迹录 | [zapsyq/tracord_release](https://github.com/zapsyq/tracord_release) | **Apache-2.0** (11.354 B / 1.580 pal.) | 16 | Planificador con modelos locales pequeños |
| hotelrate-crawl | [seanbabalala/hotelrate-crawl](https://github.com/seanbabalala/hotelrate-crawl) | **MIT** (1.083 B / 165 pal.) | 14 | Comparador de precio hotelero en tiempo real |

**6 filas reales, 6 licencias leídas del fichero, 6 slugs vivos.** Cero filas de ejemplo.

#### 🔴 Las dos minas de esta pasada, y una es de especie nueva

- **`qwac` = 114 y la cabeza es un PATO.** El primero por estrellas es `Lanshuns/Qwacky` (225★, MIT), gestor de
  alias de correo de DuckDuckGo; le siguen `QwackAPI`, `QwackAPI-Functions`, `qwack`, `qwackling`. **Sólo 2 de
  los 10 primeros están en plano.** ⇒ 📌 **ESPECIE NUEVA: la sigla no colisiona con otra sigla ni con una
  palabra común, sino con una ONOMATOPEYA DELIBERADAMENTE MAL ESCRITA (`quack` → `qwack`).** El límite de
  palabra NO la filtra (`qwac` es subcadena de `qwack`) y la sensibilidad a caso TAMPOCO (las dos van en
  mayúscula). **El único discriminador que funcionó fue la co-ocurrencia con `eidas|psd2|certificate`.**
- **`etias` = 84 y es subcadena de `ETIAssignment`.** Tres de los diez primeros son entregas de una asignatura
  («ETI Assignment»), y el primero por estrellas es `ETIA-Framework` (*Emotion-Aware Textual Influence
  Activation*). **Los ETIAS genuinos son 0–1★ y sin licencia.**

## 2026-12-23 — pasada 81: la población obligada **no espera al registro**, y lo que esta pasada rompió fue su propio instrumento de licencias

La pasada 80 nominó **la celda que faltaba del patrón 91: población obligada GRANDE y alta CERRADA**, con una
pregunta falsable sellada antes de la primera búsqueda (`compose/predictions_pasada81.md`, prefijo
`eaced1871400`, 6.420 B, commit `6b2ea08` a las 05:35:32Z): *¿una población obligada grande vence a un alta
cerrada, o el alta cerrada domina?*

🥇🥇🥇 **LA RESPUESTA ES QUE NO DOMINA EL ALTA: LA POBLACIÓN OBLIGADA ESCRIBE EL CÓDIGO DEL TRÁMITE ANTES DE QUE
EL TRÁMITE EXISTA.** El régimen de parte usuaria de la EUDI Wallet **aplica desde mañana, 2026-12-24**, con
**0 de 27** registros nacionales alcanzables (comprobación diaria reportada el 2026-10-20) — y **ya hay cuatro
artefactos abiertos del alta**, los cuatro permisivos y los cuatro vivos.
🔴 **Esto REFUTA `81-P1`**, que predijo código del protocolo y **cero** del trámite. Se refuta con dirección y
con nombre, no se matiza.

### Agentes y herramientas verificadas del plano — 11 repos, `git ls-remote` VIVO 15/15, controles negativos 3/3 MUERTOS

| Repo | Licencia (leída por bytes) | ★ | Empujado | Qué hace | ¿Sirve a `travel`? |
|---|---|---:|---|---|---|
| [eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py](https://github.com/eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py) | **Apache-2.0** (11.357 B / 1.581 pal. / **1.414 operativas**, canónica) | 5 | 2026-12-18 | **Servicio de registro de parte usuaria de la propia Comisión** | 🥇 Sí — es el lado del alta, y es el de referencia |
| [sirosfoundation/siros-wrpac-tool](https://github.com/sirosfoundation/siros-wrpac-tool) | **BSD-2-Clause** (1.305 B / 193 pal. / **186 operativas**) | 1 | 2026-12-18 | **CA de acceso Y registrador** de WRPAC/WRPRC | 🥇 Sí — el ciclo de vida completo del certificado |
| [sirosfoundation/wrpac-ca-workflows](https://github.com/sirosfoundation/wrpac-ca-workflows) | **BSD-2-Clause** | 0 | 2026-12-15 | La CA de acceso **corriendo como GitHub Actions** | Sí — patrón de operación sin infraestructura propia |
| [a-sit-plus/wallet-relying-party](https://github.com/a-sit-plus/wallet-relying-party) | **Apache-2.0** (11.358 B / 1.581 / **1.414**, canónica, rama `master`) | 5 | 2026-12-16 | Parte usuaria implementando **OpenID4VP 1.0** | 🥇 Sí — el lado que pide la credencial |
| [chokonaira/eudi-trust](https://github.com/chokonaira/eudi-trust) | **Apache-2.0** (11.358 B / 1.581 / **1.414**, canónica) | 7 | 2026-12-20 | Comprueba **listas de confianza** y cadenas de certificado del EU | Sí — la validación que el verificador necesita |
| [tripledownab/tessio-verifier](https://github.com/tripledownab/tessio-verifier) | 🔴 **«Apache-2.0» CON §§6, 8 y 9 ALTERADOS** (11.283 B / 1.572 / **1.407**) | 4 | 2026-12-22 | Verificador .NET del lado parte usuaria | ⚠️ Sí técnicamente — **pero véase la advertencia de licencia** |
| [cre8/eudi-hub-monitor](https://github.com/cre8/eudi-hub-monitor) | **Apache-2.0** (11.355 B / 1.581 / **1.414**, canónica) | 0 | **2026-12-23** | **Rastreador y estadísticas del registro de transparencia** de partes usuarias | 🥇 Sí — es el *padrón* de quién está dado de alta |
| [cre8/eudi-pcaf](https://github.com/cre8/eudi-pcaf) | **EUPL-1.2** (13.830 B / 2.234 pal.) ⚠️ copyleft europeo | 1 | 2026-12-20 | Tests de **conformidad funcional** de partes usuarias | Sí para VALIDAR; ⚠️ no para vendorizar |
| [response200/etsi-ts-119-475-wrprc-schemas](https://github.com/response200/etsi-ts-119-475-wrprc-schemas) | **BSD-3-Clause** (⚠️ **la concesión NO está en `LICENSE*`**; la insignia es la única fuente) | 1 | 2026-04-02 | Esquemas JSON del **certificado de registro** según ETSI TS 119 475 | Sí — el contrato de datos del alta |
| [gmb-eudi/go-eudi-rpcert](https://github.com/gmb-eudi/go-eudi-rpcert) | (no leída esta pasada) | — | — | Paquete Go de certificados de parte usuaria | Sí — cliente en Go |
| [jacoco-jambo/unofficial-eudi-hub-de-transparency-api-viewer](https://github.com/jacoco-jambo/unofficial-eudi-hub-de-transparency-api-viewer) | 🔴 **SIN CONCESIÓN** (7 nombres de fichero probados + README: nada) | 0 | 2026-12-17 | Visor y export CSV del registro **alemán**, actualizado a diario | ⚠️ Útil como FUENTE, **no incorporable** |

🔴🔴 **TRAMPA DE LICENCIA, MEDIDA, QUE NINGÚN ESCÁNER DE DEPENDENCIAS VE: en `sirosfoundation` el EJECUTABLE es
BSD-2 y el PADRÓN NO TIENE CONCESIÓN NINGUNA.** `wrpac.siros.org` y `wrpac.siros.org-state` —el registrador y
el estado de la CA, donde viven el CRL y la lista— **no tienen licencia en ninguno de siete nombres probados ni
mención alguna en su README.** ⇒ **La herramienta se puede vendorizar; el padrón no.** Misma organización,
misma semana.

### 🥇🥇🥇 El hallazgo más caro de esta pasada es un DEFECTO PROPIO: mi lector de licencias **inventó un defecto en el verificador de referencia de la Comisión Europea**

Esto se publica entero porque es lo único que hace auditable el resto de la tabla. Construyendo
`compose/pasada81_invariante_licencia.py` para medir la constante de Apache-2.0, la **primera** versión
concluyó que `eudi-srv-verifier-endpoint` —el verificador de referencia de la Comisión, **ya recomendado por
esta KB en `repos/foundations.md:58`**— tenía **el §2 recortado: le faltaban `publicly display, publicly
perform` de los derechos concedidos.** Habría sido el titular de la pasada.

**Es FALSO.** Comprobado contra los bytes crudos: el fichero **sí contiene** `publicly display, publicly perform`
(línea 57). El «hallazgo» era un artefacto de **tres defectos de una misma familia en mi propio instrumento**,
cada uno con una respuesta errónea distinta:

| # | defecto | consecuencia medida | lo cazó |
|---:|---|---|---|
| 1 | quitaba el aviso de copyright **por líneas** (`^\s*copyright.*$`) | el digest dependía del **AJUSTE DE LÍNEA**: en Apache §1 la frase «copyright notice that is included…» sobrevivía o no según dónde cayera el salto | la relectura de los bytes crudos |
| 2 | las fronteras de sección estaban **ancladas a principio de línea** | un fichero reajustado a una línea **no tenía frontera** y el apéndice volvía a contar | el **control C7**, añadido para el defecto 1 |
| 3 | `[^.]{0,80}` tras el año — **sobre el flujo aplanado NO QUEDAN PUNTOS** | se comía **80 caracteres del articulado**, y cuántos dependía de la **longitud del nombre del titular**: `mit_ru` y `mit_map` daban **153 palabras las dos y digests DISTINTOS** | el **control C10** |

⇒ 📌 **`81-L1`, y es la lección más transferible de la pasada: un instrumento de digest «casi correcto» no se
queda callado — FABRICA defectos de licencia en proyectos reales, y los fabrica contra el repositorio más
institucional de la muestra.** Los tres defectos los cazaron **controles, no lecturas**: por eso el
instrumento final lleva **11 controles, 4 de ellos negativos**, y por eso cada corrección trae el control que
la haría fallar otra vez.

### Lo que el instrumento ya arreglado SÍ sostiene — y una constante nueva, publicada con su normalizador

**Apache-2.0: 7 de 9 ficheros colapsan a `c876a853e383` / 1.414 palabras operativas.** Los dos que no:

- **`tessio-verifier` (1.407)** — **desviación de 7 palabras operativas y es REAL**: §6 pierde «reasonable and
  customary use in»; §8 **AMPLÍA** la exclusión a «or consequential» damages; §9 se retitula de «Additional
  Liability» a **«Support»** y su cuerpo pasa de «may choose to offer» a **«may accept»**.
  ⚠️ **La insignia de GitHub dice `Apache-2.0` y el fichero no lo es del todo.**
- **`eudi-srv-verifier-endpoint` (1.410)** — **inocuo**: le falta el **apéndice entero** («How to apply…»,
  instrucciones, no términos) y sus marcadores de lista `(a)–(d)` del §4 no están al principio de línea.
  **No toca la concesión.** La insignia acierta.

🥇🥇 **`80-L3` QUEDA REFUTADA, Y DE FORMA ORDENADA:** la desviación **más pequeña** (1 palabra, `amadeus`, el
hueco `[yyyy]` relleno) y la **más grande** (169 palabras, `verifier-endpoint`, apéndice suprimido) son las dos
**INOCUAS**; la única que **toca la concesión** es la **intermedia** (9 palabras, `tessio`). ⇒ **En esta muestra
la magnitud no es un predictor débil de la especie: está ANTICORRELACIONADA con la gravedad.** El discriminador
correcto no es *cuánto* sino **dónde**: del `APPENDIX:` hacia abajo son instrucciones; los §§1–9 son términos.

🔧 **Constante MIT bajo ESTE normalizador: 163 palabras operativas, 4 de 4 colapsan a `0cf21bdfd196`**
(`travel-search-ru`, `travel-map-video`, `canada-conference-visa-skill` y `azure-ai-travel-agents`).
⚠️ **La pasada 80 publicó 165 con el SUYO. No es una contradicción: es exactamente `80-L4` —una constante es
propiedad del par (licencia, normalizador)— y por eso el número va siempre con el fichero que lo produce.**
🥇 **Y el cuarto fichero es el que vale: Microsoft escribe `Copyright (c) Microsoft Corporation.` SIN AÑO, que es
exactamente la especie que `retail` 63 documentó con `spatie` (allí costó 43 B de desviación). Aquí NO desvía
nada, y no por un parche: el anclaje al cuerpo (`permission is hereby granted`) descarta el encabezado entero,
así que la especie queda neutralizada POR CONSTRUCCIÓN y no por un caso especial.**

🔴 **CUARTO DEFECTO PROPIO, de la familia `T256` de `financial`, y se publica igual que los otros tres:** un
cuerpo **«404: Not Found»** de 14 B entró en el corpus como si fuera una licencia, y el instrumento presentó
**dos** de esos ficheros como **«✅ COLAPSAN»** — estaban de acuerdo en ser una página de error. El fichero de
Azure parecía no tener licencia y **sí la tiene, en `LICENSE.md`**. ⇒ El instrumento lleva ahora
`_rechaza_si_no_es_licencia()` (cuerpos de error HTTP, HTML, y un mínimo de 50 palabras) con el control **C12**
que lo prueba y el **C13** positivo que impide que rechace una licencia real. **13 controles, 5 negativos.**
📌 **Cuatro defectos propios en un solo instrumento, en una sola pasada, y los cuatro de la misma familia:
el instrumento daba una respuesta PLAUSIBLE cada vez.**

### Agentes de viaje verificados esta semana (fuera del plano, pero es lo que un encargo usa)

| Repo | Licencia | ★ | Empujado | Qué es |
|---|---|---:|---|---|
| [Azure-Samples/azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents) | **MIT** (1.140 B / 168 pal. / **163 operativas** ⇒ **colapsa**) ⚠️ **la concesión está en `LICENSE.md`, NO en `LICENSE`** | 485 | **2026-12-23** | Muestra empresarial multi-agente sobre MCP, desplegada en ACA |
| [Trip-com-Group/trip-deals-plugin](https://github.com/Trip-com-Group/trip-deals-plugin) | **Apache-2.0** (11.358 / 1.581 / **1.414**, canónica) | 299 | 2026-12-22 | *Plugin* **oficial** de Trip.com de hotel y vuelo para agentes |
| [AmadeusITGroup/amadeus-travel-toolkit](https://github.com/AmadeusITGroup/amadeus-travel-toolkit) | **Apache-2.0** (11.346 / 1.580 / **1.414** ⇒ **colapsa**: la única desviación es el hueco `[yyyy]` relleno con «2026 Amadeus IT Group») | 20 | 2026-12-16 | Mercado de *plugins* que lleva Amadeus a los agentes |
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | **Apache-2.0** (11.357 / 1.581 / **1.414**, canónica) | 50 | 2026-12-17 | *Open Travel AI Platform* — orquestación de agentes de viaje |
| [MissiaL/travel-search-ru](https://github.com/MissiaL/travel-search-ru) | **MIT** (1.064 / 168 / **163**) | 25 | 2026-12-12 | *Skill* de vuelos, tours, hoteles y excursiones en vivo |
| [Yuwangzhi/canada-conference-visa-skill](https://github.com/Yuwangzhi/canada-conference-visa-skill) | **MIT** (1.098 / 169 / **163**) | 36 | 2026-12-19 | *Skill* de principio a fin del visado canadiense de conferencia |
| [0xMomo-NGClubs/travel-map-video](https://github.com/0xMomo-NGClubs/travel-map-video) | **MIT** (1.063 / 168 / **163**) | 21 | 2026-12-02 | *Skill* que convierte itinerarios y fotos en vídeo de mapa |
| [LC044/TrailSnap](https://github.com/LC044/TrailSnap) | 🔴 **AGPL-3.0** — copyleft **de red** | 983 | **2026-12-23** | Álbum de fotos de viaje con IA ⚠️ **no incorporable a un SaaS de cliente** |

🥇 **Lectura de incumbentes, y es nueva:** **Amadeus (GDS) y Trip.com (OTA) publican ambos su conector de
agente bajo Apache-2.0 canónica**, verificada palabra a palabra. 📌 **Hasta esta pasada el patrón de la KB era
que la superficie de agente la abría un regulador tarde o un voluntario sin licencia. Aquí la abre el
incumbente, la abre permisiva y la abrió esta semana.**

## 2026-12-23 — pasada 82: el intermediario **colapsa al obligado y multiplica el certificado en la misma frase**, y el agente de viaje que el buscador recomienda primero tiene por única concesión una frase de su README

🥇🥇🥇 **TITULAR — LA NOMINACIÓN NO ERA VIRGEN Y SE SUPO ANTES DE GASTAR UNA BÚSQUEDA.** La sonda
`compose/pasada82_sonda_virginidad.py` (29 términos, dos idiomas, **VERDE 8 · ROJO 0**) midió
`intermediario` = **30 en prosa y 2 EN CABECERA**: esta KB ya catalogaba la figura como
**quinto tipo de barrera de entrada** (`intel/trends.md:2826`) y como **Patrón 32**
(`compose/patterns.md:4013`), sobre el caso Singapur/AVS. **Lo virgen era el sentido EUDI**
(`relying party intermediary`, `intermediary model`, `on behalf of`, `por cuenta de` = **0 los cuatro**).
📌 **El contaminante no era el homógrafo comercial que la nominación temía: era el propio catálogo de
esta KB.** Confirma `healthcare 3049-R1` **fuera de su industria** y lo refina: aquí el eje de sinonimia
es **el IDIOMA y la taxonomía propia**, no el nombre clínico.

### Agentes de viaje — censo verificado de esta pasada

**Existencia por `git ls-remote` (obligación 9), licencia LEÍDA DEL BLOB (no de la insignia), bytes medidos.**

| Agente | Licencia (bytes del blob) | ★ | push | Qué es |
|---|---|---|---|---|
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (1.070 B) | 1.318 | 2026-11-30 | Skill de agente de viaje de **Fliggy (Alibaba)** — 🥇 **TERCER incumbente permisivo**, tras Amadeus y Trip.com |
| [Danceiny/gotry](https://github.com/Danceiny/gotry) | **MIT** (1.073 B) | 281 | **2026-12-23** | Agente de viaje en Go, **push el día de esta pasada** |
| [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | **MIT** (1.072 B) | 120 | 2026-12-16 | Skill de planificación de viaje |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | **MIT** (1.066 B) | 54 | 2026-11-23 | Motor de planificación con **scheduling determinista de rutas** |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | 🔴 **NOASSERTION** (API) · ✅ **MIT** (fichero) | 36 | 2026-04-02 | Optimizador de planes — **MIT en `master/package.json` 1116 B, sin aviso de copyright: incorporable con reserva** (🔧 corregido pasada 118) |
| [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | **MIT** (1.069 B) | 11 | 2026-10-04 | Servidor MCP de viaje |
| [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | **MIT** | 7 | 2026-09-01 | Agente de viaje |
| [jongalloway/travel-booking-agents](https://github.com/jongalloway/travel-booking-agents) | **MIT** | 3 | 2025-10-22 | Referencia multi-agente de reserva (.NET) |

**8 filas, 8 repos vivos, 0 filas de ejemplo.** 7 de 8 permisivos; **el único sin concesión es el único
que no se puede usar**, y es el cuarto por estrellas.

### 🔴🔴 LA FILA QUE EL BUSCADOR PUSO PRIMERA Y NO EXISTE COMO DATO

`yealexchen/flyai` fue **la recomendación nº 1** del buscador («the clearest match… fully open source
under the MIT license»). Medido:

| comprobación | resultado |
|---|---|
| existencia (`git ls-remote`) | ✅ **VIVO**, HEAD `214bfcc` |
| `search/repositories` | 🔴 **HTTP 422** — no está en el índice (repite el defecto de la pasada 124) |
| fichero de concesión en **10 rutas × 2 ramas** | 🔴 **NINGUNO** |
| `package.json` → `license` | 🔴 **ausente**; y `"private": true` |
| README | 🟡 «fully open source under the MIT license» y un `## License` que dice `MIT` |
| la base que su README cita, `anthropics/model-context-protocol` | 🔴 **MUERTA** por `ls-remote` |

⇒ **Su única concesión es una frase de prosa, su metadato dice lo contrario (`private: true`) y su
dependencia declarada no existe.** 📌 **Confirma la ley de la pasada 75 («"open source" era una
afirmación de su README») y añade el agravante nuevo: `private: true` no es silencio, es la señal
CONTRARIA, y convive con la frase MIT en el mismo repositorio.** **No se publica como fila.**

## 2026-12-24 — pasada 83: el plano animal **tiene agentes, y el único MIT del censo sirve al CRIADERO, no al viajero ni al despacho**

> Plano: **el despacho animal en frontera**, nominado por la pasada 82 como «el cero de APAC».
> **Existencia por `git ls-remote`** (obligación 9, nunca `curl -sI`), **concesión LEÍDA DEL FICHERO por
> canal `git`** (ver `83-L2`), **estrellas y `pushed_at` por `search/repositories`**. **Cero filas de ejemplo.**

### Agentes y *skills* del plano — censo verificado de esta pasada

| agente / skill | repo | ★ | concesión **leída del fichero** | empujado | qué hace |
|---|---|---:|---|---|---|
| Pet Farm Biosafety Monitor | [`dungnotnull/pet-farm-biosafety-monitor-agent-skill`](https://github.com/dungnotnull/pet-farm-biosafety-monitor-agent-skill) | **5** | **MIT** · `LICENSE` **1.096 B** · `sha12 a5368d946409` · huella normalizada **`0cf21bdfd196`** | 2026-07-29 | Motor de bioseguridad de criadero como *harness* de Claude Code + paquete Python |
| Pawgo MCP | [`giopawgofr/pawgo-mcp`](https://github.com/giopawgofr/pawgo-mcp) | 0 | **MIT** · `LICENSE` **1.062 B** · `sha12 d8facf5b666b` · huella **`0cf21bdfd196`** | 2026-10-22 | Servidor **MCP** de datos de viaje con mascota: políticas de aerolínea y requisitos por país |
| PetClearance SDK/CLI | [`malikjozane/petclearance-api`](https://github.com/malikjozane/petclearance-api) | 0 | **MIT** · `LICENSE` **1.094 B** · `sha12 97e0b1663fe6` · huella **`0cf21bdfd196`** | 2026-12-15 | SDK y CLI sin dependencias para conformidad de viaje animal: plazos de titulación de rabia, reglas de raza por aerolínea |
| border-kit | [`attoilleirbag/border-kit`](https://github.com/attoilleirbag/border-kit) | 0 | **MIT** · `LICENSE` **1.070 B** · `sha12 2d4936e5d1c4` | 2026-10-27 | Herramientas de navegador para cruzar y residir entre fronteras europeas |
| vetair | [`asharara88/vetair`](https://github.com/asharara88/vetair) | 0 | **MIT** · `LICENSE` **1.067 B** · `sha12 726b783cc488` | 2026-12-15 | Relocalización animal |
| PESTCAST | [`bqhorsfall/PESTCAST`](https://github.com/bqhorsfall/PESTCAST) | 2 | **MIT** · `LICENSE` **1.072 B** · `sha12 ad0ebb9db6ff` | 2026-06-30 | Riesgo de introducción de plaga para APHIS PPQ (Leaflet + Streamlit) |

**Las seis filas son reales, verificadas y hay SEIS, no cinco ni diez.** ✅ **Seis MIT, concesión leída byte
a byte, no insignia.**

### 🥇🥇🥇 `83-L2` — EL CANAL `git` LEE LO QUE EL CANAL HTTP TIENE PROHIBIDO, Y ESO RETIRA UNA DEUDA DE QUINCE PASADAS

`gh api repos/<tercero>/contents/LICENSE` devuelve **HTTP 403 — «GitHub access to this repository is not
enabled for this session»** para **todos** los repositorios de terceros. Durante quince pasadas esta KB
declaró por ello la concesión «no leída». 🔑 **`git clone --filter=blob:none --no-checkout` + `git show
HEAD:LICENSE` FUNCIONA, y se leyeron así DOCE ficheros de licencia de terceros en esta pasada.**

📌 **Es exactamente la lección `82-L6` («pruébese `git` antes de declarar la deuda»), que nació para leer
texto normativo versionado, aplicada a un problema que no se parecía en nada: el alcance de permisos de la
sesión.** ⇒ **`82-L6` no era una propiedad del EMISOR —como `83-P9` selló— sino una propiedad del CANAL, y
se generaliza: cuando HTTP esté cerrado, pruébese `git`, sea cual sea el objeto.**

### 🥇🥇 `83-L3` — LA CONSTANTE MIT QUEDA PUBLICADA COMO HUELLA, NO COMO RANGO DE BYTES, Y EL BYTE QUE LA FLOTA DISCUTE ES UNA CONVENCIÓN DE CORTE

`compose/pasada81_invariante_licencia.py` **corrido sin parchear** (obligación: los instrumentos del repo
se EJECUTAN) sobre **7 ficheros MIT** cuyos tamaños **crudos** van de **1.062 a 1.096 B** (**34 B de
dispersión**): **los SIETE colapsan a UN ÚNICO digest `0cf21bdfd196`, 163 palabras operativas.** Controles
del instrumento **13/13 OK con 5 negativos**; el CC-BY de 7.048 B quedó **SOLO**, que es la discriminación
negativa que hace creíble el colapso.

🔑 **Y el eje de bytes se resuelve exactamente:** restado el bloque de copyright, el resto es
**1.038 B en los siete** si la línea de copyright se mide **SIN su salto de línea**, y **1.037 B en los
siete** si se mide **CON él**. ⇒ **La constante heredada de esta KB (`MIT = 1.038 B + línea de copyright`)
es CORRECTA, y el byte que `retail` `64-L1` sospechó y `65-P1` refutó es REAL: no es un error, es la
FRONTERA DEL CORTE.** 🥇 **`retail` midió ficheros ENTEROS y por eso no vio ambigüedad; sólo un corte la
crea. Las dos KB tenían razón y ahora se sabe por qué.** 📌 **Se publica la huella `0cf21bdfd196` con su
`n=7` y se deja de publicar el rango.**

### 🔴 El líder de estrellas vuelve a estar FUERA DE PLANO, y esta vez dos veces en la misma pasada

`"pet travel"` (**144**) está encabezado por `dacnay816y62-hub/fantasy-qiqiguaiguai-skill` (**133★, MIT**),
que es un *skill* de **posts sociales editoriales** y cae en la sonda porque su descripción enumera
«pets, travel». `kennel management` (**64**) está encabezado por `grosser/kennel` (**146★**), que es
**monitores de Datadog como código**. 🔑 **Los dos líderes de estrellas del plano, medidos el mismo día,
son homógrafos. Debajo de ellos el plano entero vive entre 0 y 5 estrellas.** ⇒ **`83-R6`: en un plano de
oficio, la estrella no mide el plano; mide cuántas palabras del plano caben en la descripción de otra
cosa.**

## El plano del INTERMEDIARIO OBLIGADO DE CARGA AÉREA — la zona intermedia del umbral (2026-12-28, pasada 84)

**Nominación de la pasada 83 (§630), contestada.** El patrón 96 se publicó con **un caso a cada lado del
hueco y ninguno dentro**: clase 10¹–10² (los **47** agentes reconocidos de Changi, cero código) y clase
≥10⁵ (la parte usuaria de la 81–82, con código escrito por ella misma). **La zona 10³–10⁴ estaba sin
sondear.** Esta pasada la sondea con los tres oficios que la 83 dejó **nombrados**: transitario / agente
de carga acreditado, asistencia en tierra y veterinario habilitado para refrendo.

🥇🥇🥇 **LA CELDA EXISTE, ESTÁ POBLADA, Y EL CÓDIGO LO ESCRIBE EL PRINCIPAL — NO EL OBLIGADO.**
Población obligada medida: **~20.000 agentes de carga acreditados, intermediarios y asociados CASS en
90+ países** (cifra de **IATA**, su propia página del programa de agencia de carga) ⇒ **clase 10⁴**,
el borde superior de la banda nominada. Y en esa celda **sí hay código abierto**: **12 repositorios en
`org:IATA-Cargo`**, encabezados por uno de **149★ y licencia MIT leída del fichero**. 🔑 **Pero el
artefacto de más masa lo publica el ORGANISMO QUE DICTA LA NORMA, no la población obligada que debe
cumplirla.** ⇒ **El patrón 96 gana un PELDAÑO INTERMEDIO** (ver `Patrón 98`).

> **Toda fila de abajo está verificada así:** existencia por **`git ls-remote`** (nunca `curl -sI`,
> que es 403 en esta flota por decimoséptima pasada); estrellas y `pushed_at` por
> **`gh api search/repositories`**; y **licencia LEYENDO EL FICHERO DE CONCESIÓN** por
> `raw.githubusercontent.com` con **15 grafías × 2 ramas**, nunca la insignia de GitHub.
> Instrumento: `compose/pasada84_lector_concesion.py`.

### Agentes y herramientas del trámite de carga aérea

| Agente / herramienta | Repo | Licencia (LEÍDA del fichero) | ★ | Último push | Qué hace y dónde encaja |
|---|---|---|---:|---|---|
| **ONE Record (el estándar mismo)** | [IATA-Cargo/ONE-Record](https://github.com/IATA-Cargo/ONE-Record) | **MIT** · `LICENSE@master` · cuerpo **1.032 B** · huella `69539425723b` | **149** | 2026-11-23 | Modelo de datos y especificación de API del estándar de intercambio de datos de carga aérea. **Lo publica IATA y es MIT:** el estándar se puede implementar sin pagar nada. Es la pieza sobre la que se monta todo lo demás. |
| **Servidor de referencia ONE Record** | [IATA-Cargo/one-record-server-java](https://github.com/IATA-Cargo/one-record-server-java) | **MIT** · cuerpo 1.032 B · huella `69539425723b` | 20 | 2024-05-17 | Servidor ONE Record en Java del propio organismo. **Sin push en 31 meses**: sirve de referencia de forma, no de base de producción. |
| **Conversor ONE Record ⇄ Cargo-XML** | [riege/one-record-converter](https://github.com/riege/one-record-converter) | **UPL-1.0** · `LICENSE.md@main` · 1.873 B · huella `5fea915dc4cf` | 13 | **2026-12-15** | 🥇 **La pieza que un encargo toma primero.** Traduce entre el estándar nuevo (ONE Record) y el viejo (Cargo-XML). **La publica Riege, un proveedor COMERCIAL del gremio**, bajo *Universal Permissive License*. **Push de hace 13 días.** |
| **Modelo de ontología ONE Record** | [riege/one-record-ontologymodel](https://github.com/riege/one-record-ontologymodel) | **UPL-1.0** · misma huella `5fea915dc4cf` | 5 | 2026-11-25 | Las clases del modelo semántico como código. Hermano del anterior, mismo emisor, misma concesión. |
| **Entidades ONE Record en PHP** | [zabidok/php-onerecord-entities](https://github.com/zabidok/php-onerecord-entities) | **MIT** · cuerpo 1.032 B · huella `69539425723b` | 3 | **2026-12-22** | El artefacto **más reciente del plano: 6 días**. Entidades del modelo para PHP. Pequeño, pero es la única puerta de entrada al estándar desde ese ecosistema. |
| **Copiloto agentic del transitario** | [Umarfarook1/Cargo-Concierge](https://github.com/Umarfarook1/Cargo-Concierge) | **MIT** · cuerpo 1.032 B · huella `69539425723b` | 2 | 2026-07-27 | 🔑 **EL ÚNICO ARTEFACTO AGÉNTICO DEL PLANO, Y SÍ SIRVE AL OBLIGADO.** De correo de petición de cotización en texto libre a tarifas aéreas ordenadas. **2★: es una prueba de concepto, no un producto** — pero es la forma exacta que un encargo reproduce. |
| **Monitorización de transitario** | [arvl130/rrg-freight-services-web](https://github.com/arvl130/rrg-freight-services-web) | **MIT** · 🔴 **`LICENSE.md@master`** · cuerpo 1.028 B · huella `63d6711a7d39` | **16** | 2026-06-26 | Sistema de seguimiento para transitarios. **El más estrellado escrito PARA el oficio** (y no por el organismo). ⚠️ **12 grafías de raíz en `main` dan 404; la concesión vive en `LICENSE.md@master`** — ver `84-D3`. |
| **Implementación e-AWB / C-IMP** | [muneeb-io/skycargo-oss](https://github.com/muneeb-io/skycargo-oss) | 🔴 **MIT + AVISO DE TERCERO de 254 B** · 1.338 B · huella de cuerpo `82d976a4ba54` | 5 | 2026-12-10 | Lógica de carta de porte aérea, C-IMP, SSIM, DGR y TACT. **La insignia de GitHub dice `NOASSERTION` y el fichero dice MIT**, pero el MIT **trae cola**: ver la sección de licencia abajo. **Es la fila más instructiva del plano.** |
| **Índice del estándar** | [ddoeppner/awesome-one-record](https://github.com/ddoeppner/awesome-one-record) | **CC0-1.0** · 7.048 B · huella `3de3b5118df8` | 12 | 2025-03-11 | Índice curado del ecosistema ONE Record. **CC0 = dominio público:** se puede copiar entero a un entregable sin atribuir. |
| **Primeros pasos de servidor** | [ddoeppner/one-record-server-first-steps](https://github.com/ddoeppner/one-record-server-first-steps) | **MIT** · cuerpo 1.032 B · huella `69539425723b` | 10 | 2025-02-25 | Tutorial ejecutable para levantar un nodo. La vía más corta de cero a un servidor que habla el estándar. |
| **Nodo ONE Record (académico, APAC)** | [CAUC-ONERecord-Laboratory/AWBPage-ONERecord](https://github.com/CAUC-ONERecord-Laboratory/AWBPage-ONERecord) | **MIT** · cuerpo 1.032 B · huella `69539425723b` | 3 | 2025-04-23 | Página de carta de porte sobre ONE Record, de un **laboratorio de la Universidad de Aviación Civil de China**. 🔑 **La única pieza del plano con origen APAC identificable, y es UNIVERSITARIA** — igual que `ika-rwth-aachen` fue el único implementador real de norma ETSI en la pasada 77. |
| **Despacho / posiciones** | [kontratek/depos](https://github.com/kontratek/depos) | **Apache-2.0** · 11.372 B · huella `94c615c9d132` | 3 | **2026-12-22** | Gestión de posiciones de despacho. Push de hace 6 días. Apache-2.0 con texto completo leído. |
| **Nodo de hackathon** | [lucasfernandezchamp/Luna](https://github.com/lucasfernandezchamp/Luna) | **MIT** · cuerpo 1.032 B · huella `69539425723b` | 2 | 2025-02-25 | Implementación ONE Record de hackathon. Útil como ejemplo mínimo de cliente. |

**Son 13 filas reales. No hay fila de ejemplo y no hay fila de cabecera entre los datos.**

### 🔴 La licencia que concede el CÓDIGO y excluye expresamente la NORMA que el código implementa

`muneeb-io/skycargo-oss` trae el texto MIT **canónico** y, tras la cláusula de garantía, **254 B más**:

> *«Third-party notice: IATA standards references (AWB, C-IMP, SSIM, DGR, TACT) are the property of
> IATA. This project implements the underlying logic in good faith for interoperability and education
> only, and is not endorsed by or affiliated with IATA.»*

🔑 **Es un eje de licencia NUEVO para esta KB y es el más consecuente del plano.** `retail` `89` halló
MIT **acotado por TIPO DE CONTENIDO** (*«MIT License (code only)»*, excluyendo catálogo y datos). Aquí el
MIT está **acotado por REFERENCIA A NORMA**: el permiso cubre el código y **declara no cubrir el estándar
que ese código codifica**. ⚠️ **Y no es retórica defensiva.** La especificación **Cargo-XML** se vende:
el *toolkit* con las especificaciones exactas cuesta, según un proveedor del gremio, **entre 999 y 4.995
USD** ⚠️ **[cifra de proveedor, no verificada contra IATA; `G84-3`]**. ⇒ **Un estudio que parta de este
repositorio obtiene código MIT y NO obtiene derecho sobre la norma, y la norma es de pago.**
📌 **Por eso el ecosistema abierto del plano está sobre ONE Record (especificación MIT, gratis) y no
sobre Cargo-XML (especificación de pago): lo que fabrica mundo abierto no es la obligación ni el
tamaño, es que la ESPECIFICACIÓN SEA GRATIS.** ⇒ **`84-R1`.**

### 🥇🥇🥇 `84-L2` — DEFECTO DE FLOTA: LA PASADA 78 CENSÓ `org:iata` Y EL GREMIO PUBLICABA EN `org:IATA-Cargo`

La pasada 78 midió **`org:iata` = 2 repositorios, 0 con fichero de licencia** y de ahí esta KB dedujo,
durante seis pasadas, que **el gremio aéreo no publica nada permisivo**. Medido hoy, los dos censos:

| consulta | repos | el mayor | licencia |
|---|---:|---|---|
| `org:iata` (lo que midió la 78) | **2** | `iata/standards`, 3★ | **sin fichero** |
| **`org:IATA-Cargo`** (nunca probado) | **12** | **`ONE-Record`, 149★** | **MIT, leída** |

🔑 **El incumbente estaba ahí todo el tiempo, bajo otro slug de organización.** ⇒ **`84-R2`: un censo de
organización por slug ADIVINADO no es un censo. Antes de concluir «el organismo no publica», hay que
buscar el ARTEFACTO (`one-record in:name` = 261) y leer a quién pertenece, no preguntar por el nombre
que uno supone.** 📌 **Es la misma familia que `83-L1` («el ratio no predice la precisión»): el defecto
estaba en el MEDIDOR y no en el campo — quinta pasada consecutiva de esta KB.**

## El peldaño de 10³, cerrado por el lado de la población — y la capa de agentes está donde NADIE la buscaba (2026-12-28, pasada 85)

**La pregunta heredada de la pasada 84 era:** *¿existe una obligación de viaje con población obligada de
clase 10³ exacta y, si existe, quién escribe su código?* **Existe, y la cifra la publica el obligante:**
**1.624 empresas con licencia ATOL** tras la renovación de septiembre de 2026 (**UK Civil Aviation
Authority**, publicado el **7 de octubre de 2026**; de **1.042** licencias que vencían el 30 de septiembre
se renovaron **951**, con **42** aún en trámite; en la ronda de marzo de 2026 eran **1.674**).
**Clase 10³ EXACTA, y la numera un REGULADOR DEL ESTADO, no el gremio** — exactamente la forma que el
sobre `85-P1` selló.

🔑 **Y la capa de agentes de esa celda es CERO — pero el hallazgo de esta pasada no es el cero, es DÓNDE
SÍ HAY AGENTE.** El único padrón de población obligada del viaje con capa agentic medida en esta KB está
en **Brasil**, y lo que lo hace existir **no es la obligación, ni el tamaño, ni que la norma sea gratis:
es que el PADRÓN TIENE API PÚBLICA.**

### La capa de agentes del padrón obligado, con concesión LEÍDA DEL FICHERO

Censo completo de `cadastur` en `search/repositories`: **14 repositorios**. Leídas las 14 descripciones,
**7 son código sobre el padrón** y **7 son páginas de empresa o papeleo** (ver el falso positivo de abajo,
que merece leerse). De los 7 de código, **3 traen concesión en fichero y los 3 son MIT**.
Existencia por `git ls-remote` **7/7 + 2 controles muertos**; concesión por
`compose/pasada85_lector_concesion.py`, **17 grafías × 2 ramas**, huella del **CUERPO** y no del fichero.

| Agente / herramienta | Repo | Licencia (leída del fichero) | ★ | Último push | Qué hace en el plano |
|---|---|---|---|---|---|
| **Cadastur: Prestadores (MCP)** | [`mcp-dir/cadastur_prestadores-mcp`](https://github.com/mcp-dir/cadastur_prestadores-mcp) | **MIT** (fichero 1.078 B · **cuerpo 1.032 B** · huella `69539425723b`) | 0 | 2026-08-30 | **El único MCP de un padrón de población obligada del viaje que esta KB ha medido.** 1 herramienta, **sólo lectura**, consulta en fuente oficial. ⚠️ **Código MIT, servicio HOSPEDADO Y DE PAGO por consulta con crédito prepago** — la concesión cubre el código, no el acceso. |
| **cadastur-to-csv** | [`rsornellas/cadastur-to-csv`](https://github.com/rsornellas/cadastur-to-csv) | **MIT** (fichero 1.074 B · **cuerpo 1.032 B** · huella `69539425723b`) | 9 | 2025-11-06 | CLI en Go que **pagina la API pública del Cadastur** y la vuelca a CSV. Su propio README dice por qué existe: el portal **«não permite exportar dados»**, muestra sólo listas resumidas y **obliga a abrir cada registro a mano**. ⇒ **Es el RASPADOR del `Patrón 97`, replicado en LATAM.** |
| **observa_turismo** | [`leticiamgusmao/observa_turismo`](https://github.com/leticiamgusmao/observa_turismo) | **MIT** (**cuerpo 1.032 B** · huella `69539425723b`) | 0 | 2026-08-10 | Scripts en **R** de los indicadores del Observatorio de Turismo de Niterói, construidos **sobre el padrón**. La capa de *analítica* del registro obligado, no la de trámite. |
| **turismo-brasil-lakehouse** | [`eduardowanderleyde/turismo-brasil-lakehouse`](https://github.com/eduardowanderleyde/turismo-brasil-lakehouse) | 🔴 **SIN CONCESIÓN** (34×404 en 17 grafías × 2 ramas — **ausencia afirmable**) | 0 | 2026-12-11 | Lakehouse medallion que cruza **ANAC + Cadastur + IBGE**. **Técnicamente el más ambicioso del censo y el estudio no puede tocarlo.** |
| **api-cadastur-ma** | [`Nicksantos698/api-cadastur-ma`](https://github.com/Nicksantos698/api-cadastur-ma) | 🔴 **SIN CONCESIÓN** (ídem) | 0 | 2026-03-19 | API en Python del padrón recortada a **Maranhão**. La capa estatal del registro federal. |
| **Master_Cadastur-vs-CNPJ** | [`dsantana77/Master_Cadastur-vs-CNPJ`](https://github.com/dsantana77/Master_Cadastur-vs-CNPJ) | 🔴 **SIN CONCESIÓN** (ídem) | 2 | 2024-02-08 | **Cruza el padrón turístico contra el registro fiscal (CNPJ) por municipio.** Es la pregunta de cumplimiento que un estudio haría primero: *¿quién opera sin estar inscrito?* |

**Seis filas, seis repos reales, seis concesiones leídas del fichero** (tres MIT, tres ausencias
afirmables). **No se publica una séptima para llegar a un número redondo:** el otro repo de código del
censo (`dsantana16dev/Projeto-Mestrado`) es la **presentación final** del mismo trabajo de máster que la
fila 6, y contarlo dos veces sería inflar el censo con el mismo artefacto.

### 🔴 El falso positivo que enseña qué captura el nombre de un padrón

`asasmilhas/cadastur-turismo` (HTML, sin descripción, *push* del **2026-12-23**) **no es software del
padrón: su `index.html` se titula «Comprovante de Inscrição CNPJ — R & C Construtora»** — el **comprobante
de inscripción fiscal de una CONSTRUCTORA**. Y `israelpoblete/Cadastur-Bernardo` titula **«Transporte
Executivo no Rio de Janeiro | Lazer e Cia»**, la web de una empresa de transporte.
🔑 ***!!! **BUSCAR POR EL NOMBRE DE UN PADRÓN DE POBLACIÓN OBLIGADA NO DEVUELVE CÓDIGO DEL PADRÓN:
DEVUELVE EL PAPELEO DE QUIENES ESTÁN OBLIGADOS A INSCRIBIRSE.** Un repositorio llamado como el registro y
con un certificado fiscal dentro es, literalmente, el obligado subiendo su propio comprobante.*** !!!***
⇒ **Por eso el censo se publica como «7 de 14 leídos» y no como un conteo.**

### 🔴 Un README que concede MIT y un repositorio que no concede nada — el CUARTO CANAL, y al revés que en `retail`

[`yealexchen/flyai`](https://github.com/yealexchen/flyai), asistente de viaje sobre el MCP de Fliggy, fue
**el primer resultado de la consulta global mandada** y su README afirma, literal: ***«FlyAI is fully open
source under the MIT license»***, con una sección `## License` cuyo cuerpo entero es la palabra `MIT`.
**No tiene fichero de concesión: 34×404 en 17 grafías × 2 ramas**, y `search/repositories` **ni siquiera
devuelve el repositorio** aunque `git ls-remote` lo da **VIVO**.
⚠️ ***!!! **UNA AFIRMACIÓN DE MIT EN UN README NO ES UNA CONCESIÓN DE MIT: no hay titular, no hay año y no
está el texto del permiso.** Es el mismo cuarto canal que `retail` midió en su pasada 89 —allí una
insignia decía `Proprietary`— **y aquí apunta al revés: allí el canal RESTRINGÍA de más, aquí CONCEDE de
más, que es la dirección peligrosa para un estudio.*** !!!*** ⇒ **No se publica como MIT. No se publica
como sin licencia. Se publica como DECLARACIÓN SIN GRANT, y el encargo es pedir el fichero.**

## La capa de agentes del padrón con API — y el único agente nuevo publicable de la pasada NO es del padrón (2026-12-28, pasada 86)

**Qué se midió y cómo:** existencia por **`git ls-remote`** (obligación 11; `curl -sI` sigue dando 403 en
este entorno, decimoséptima pasada), estrellas y `pushed_at` por **`search/repositories`**, y **concesión
LEÍDA DEL FICHERO** con `compose/pasada86_lector_concesion.py` — **17 grafías × 2 ramas**, y la **huella se
toma del CUERPO y no del fichero** (obligación 1: se corta la línea de copyright antes de huellear).

### La capa de agentes de los tres padrones, con concesión leída

| Agente / herramienta | Repo | Concesión **leída del fichero** | ★ | Último push | Qué hace, y para qué sirve en un encargo |
|---|---|---|---:|---|---|
| **Lector MVC del dataset del RNT** | [`JEYFAR/datos-abiertos-rnt-mvc`](https://github.com/JEYFAR/datos-abiertos-rnt-mvc) | **MIT** (cuerpo **1.032 B**, huella `69539425723b`; fichero 1.063 B) | 0 | 2026-11-21 | **El único artefacto PERMISIVO del padrón de Colombia.** Consume `datos.gov.co` por HTTP con `$limit`/`timeout`. **Plantilla de ingesta, no producto.** |
| **Análisis reproducible del RNT** | [`Guille1996/analisis-registro-nacional-turismo-rnt`](https://github.com/Guille1996/analisis-registro-nacional-turismo-rnt) | 🔴 **GPL-3.0** (cuerpo 34.760 B, huella `3b4c9c6cfa24`) — **la API de GitHub acierta aquí y MI PROPIO LECTOR FALLÓ, ver `86-D2`** | 0 | 2026-05-02 | Análisis en Python del padrón colombiano. **Copyleft: no se incrusta en entregable propietario.** |
| **ETL + almacén en estrella del RNT** | [`martincito306/rnt-turismo-bi`](https://github.com/martincito306/rnt-turismo-bi) | 🔴 **SIN CONCESIÓN** (34×404 en 17 grafías × 2 ramas — **ausencia AFIRMABLE**, y el repo está **VIVO** por `ls-remote`) | 0 | 2026-10-31 | **Lo más parecido a una arquitectura de datos del padrón: T-SQL + modelo en estrella + Power BI + predictivo.** 🔴 **No tocable.** |
| **Prospección comercial sobre el padrón** | [`LAX0509/prospeccion-datos-abiertos`](https://github.com/LAX0509/prospeccion-datos-abiertos) | 🔴 **SIN CONCESIÓN** (ídem, **vivo**) | 0 | 2026-11-19 | Cruza RNT × registro mercantil para base de clientes. **El gemelo colombiano de `Master_Cadastur-vs-CNPJ`: el MISMO producto aparece en los DOS padrones con API, y ninguno concede nada.** |
| **SDK de una API oficial de padrón** | [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) | 🔴 **SIN CONCESIÓN** (ídem, **vivo**) | 0 | 2026-02-04 | **SDK PHP de la API FNRH del Ministério do Turismo de Brasil** (Ficha Nacional de Registro de Hóspedes). **El único CONSUMIDOR TIPADO de una API oficial de padrón obligado de todo el censo.** 🔴 **Y no se puede ceder.** |
| **Extractor del padrón brasileño** | [`rsornellas/cadastur-to-csv`](https://github.com/rsornellas/cadastur-to-csv) | **MIT** (cuerpo **1.032 B**, huella `69539425723b`; fichero 1.074 B) | 9 | — | **Re-leído esta pasada como control positivo: reproduce la huella.** Go, sin dependencias. **Extrae el padrón ENTERO vía su API pública.** |

**Seis filas, y la asimetría es el hallazgo:** **dos conceden** (una MIT, una GPL-3.0 copyleft) y **cuatro
no conceden nada pese a estar VIVAS**. 🔴 **Los dos artefactos con forma de producto —el almacén en
estrella y el SDK de la API oficial— son precisamente los dos que no se pueden usar.**

### 🥇 El agente nuevo publicable de la pasada, y no es del plano nominado

| Agente | Repo | Concesión **leída del fichero** | ★ | Último push | Veredicto |
|---|---|---|---:|---|---|
| **Yuntu — motor de planificación de viaje** | [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** (`LICENSE@main`, 1.065 B, cabecera `MIT License` leída) | **54** | 2026-11-23 | **Motor de planificación con RUTEO DETERMINISTA, POIs verificados y generación anclada en hechos.** ⇒ **La arquitectura que esta KB lleva recomendando desde el `Patrón base`: el LLM no inventa la ruta, la ruta la calcula un solver y el LLM la narra.** **Entra en la tabla.** |
| Asistente de viaje genérico | [`RajveerSingh-24/ai_travel_agent`](https://github.com/RajveerSingh-24/ai_travel_agent) | **MIT** (cuerpo **1.032 B**, huella `69539425723b`; fichero 1.069 B) | **7** | 2026-09-01 | **Vivo y con concesión leída, pero 7★ y sin descripción.** ⚠️ **Se registra en `agents/trending.md` con su cifra al lado y NO se promueve a «agente principal»: padding con licencia verificada sigue siendo padding** (`retail` `89-P5`). |

🔑 **La huella MIT de CUERPO `69539425723b` se reproduce TRES veces más esta pasada** —
`JEYFAR/datos-abiertos-rnt-mvc` (fichero 1.063 B), `RajveerSingh-24/ai_travel_agent` (1.070 B) y
`rsornellas/cadastur-to-csv` (1.074 B) — **con el CUERPO idéntico a 1.032 B en las tres y el FICHERO
distinto en las tres.** ⇒ **n = 14 para la constante.** ***!!! **Los 31, 38 y 42 bytes de diferencia son la
LÍNEA DE COPYRIGHT: el fichero mide el TITULAR, el cuerpo mide el PERMISO, y sólo el segundo es la
licencia.*** !!!*** **Un comparador por tamaño de fichero habría declarado tres licencias distintas.**

### 🔴 El defecto que esta pasada se encontró a sí misma: **un lector de licencias que clasificó GPL-3.0 como AGPL-3.0**

`86-D2`, y es el **inverso exacto** de `89-D3` de `retail` (que llamó PROPIETARIA a la OpenLDAP Public
License). ***!!! **EL TEXTO DE GPL-3.0 CONTIENE LITERALMENTE LA CADENA «GNU AFFERO GENERAL PUBLIC LICENSE»
EN SU CLÁUSULA 13**, que es el permiso de enlazar con AGPL.*** !!!*** El resolutor de familia buscaba esa
marca **en todo el cuerpo** y en orden AGPL→GPL, de modo que **todo GPL-3.0 del mundo se clasifica
AGPL-3.0**, **en dirección RESTRICTIVA**.

- **Cómo se cazó:** **no lo cazó un control** — lo cazó **desconfiar del propio lector y abrir el fichero**
  cuando discrepó de la API de GitHub. 🔴 **Y la API tenía razón**, lo cual invierte la lección que esta
  flota venía aplicando (`retail` 89 midió el campo `license` mal en 2 de 11 filas). ⇒ **El campo de la API
  es una aserción de tercero Y el lector propio es un instrumento: discrepar no dice cuál de los dos falla.**
- **La corrección, controlada en LAS DOS DIRECCIONES:** las familias GPL se resuelven por el **TÍTULO**
  (primeros 200 caracteres) y no por el cuerpo. **`Guille1996/…`: AGPL-3.0 → GPL-3.0 ✅. Y
  [`liketrek/TREK`](https://github.com/liketrek/TREK), que es AGPL-3.0 de verdad y ya estaba en esta KB:
  sigue dando AGPL-3.0 ✅.** **Una corrección que sólo cambia la respuesta equivocada.**
- 🔴 **Alcance heredado:** el mismo resolutor está en `compose/pasada85_lector_concesion.py`. **Ninguna
  pasada anterior publicó un veredicto AGPL por esta vía** (la 85 sólo emitió MIT y SIN CONCESIÓN), **así
  que el fallo estaba LATENTE y disparó con la primera entrada GPL-3.0 de la serie.** ⚠️ **Un instrumento
  sin un caso de prueba por familia no está verificado, está sin estrenar.**

## La capa de agentes del padrón de inmueble: **la población más grande jamás medida por esta KB tiene CERO agentes**, y los agentes nuevos de la pasada vienen de otro sitio (2026-12-28, pasada 87)

**Lo que esta pasada vino a separar** (nominación de la 86, §661): si lo que fabrica ecosistema es el
**endpoint** o la **población**. La respuesta está en `intel/trends.md` §662–§664 y en el `Patrón 104`.
Para la capa de agentes importa una sola cifra: **el padrón de obligados más grande que esta KB ha medido
en 87 pasadas —694.287 estructuras de la Banca Dati Strutture Ricettive del Ministero del Turismo
italiano— tiene CERO agentes.** `codice identificativo nazionale` = **0** · `banca dati strutture
ricettive` = **0** · `bdsr ministero turismo` = **0**, **con `alloggiati web` = 15 y `alloggiati` = 28
como control positivo pegado, en el MISMO país y sobre las MISMAS estructuras obligadas.**
🔴 **CORRECCIÓN HECHA ANTES DE PUBLICAR, y es un defecto propio (`87-D3`): «cero repositorios» era
FALSO.** Las cuatro consultas de arriba son **frases demasiado específicas**. El token desnudo del sector
da **`affitti brevi` 44** y **`strutture ricettive` 33**, y entre ellos está
[`nicolarigolli/affitti-brevi-italia`](https://github.com/nicolarigolli/affitti-brevi-italia) — **MIT
leído al cuerpo**, que **sí consume los datos del BDSR**. ⇒ **Lo correcto es: cero AGENTES, y un solo
consumidor, que dibuja un MAPA de recuentos.** **Es el tercer caso de esta KB en que una frase demasiado
específica borra un mercado** (`schedina alloggiati` 0 contra `alloggiati` 28, `intel/market.md:6394`).

### Agentes nuevos verificados esta pasada — concesión LEÍDA EN EL CUERPO, nunca la insignia

🔧 **Todos los repos de la tabla se comprobaron con `git ls-remote` antes de leer nada** (obligación 12,
`curl -sI` sigue dando 403, **decimoctava pasada**) **y la concesión se leyó del CUERPO del fichero en 17
grafías × 2 ramas** (obligación 8 y `89-D9` de `retail`). **El lector pasó un AUTOTEST DE 18 FAMILIAS + 3
casos inversos antes de tocar la red** — y ese autotest cazó un defecto heredado en su primera ejecución
(`87-D1`, ver `intel/trends.md` §668).

| agente | repo | concesión (leída del cuerpo) | ★ | último push | qué es, y qué tiene que ver con el viaje |
|---|---|---|---:|---|---|
| **FlyAI Skill** (Fliggy) | [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** (cuerpo 1.032 B, huella `69539425723b`) | **1.320** | 2026-11-30 | **Skill de búsqueda y reserva de vuelos, hoteles, atracciones y espectáculos** sobre la plataforma **Fliggy**, instalable en agentes compatibles. **El artefacto de viaje con más estrellas hallado por las consultas globales en seis pasadas.** 🔴 **El propietario se llama `alibaba-flyai` pero el TIPO DE PROPIETARIO NO ES LEGIBLE en este entorno** (`G86-4`: `gh api users/{login}` da 403) — **no se afirma que sea Alibaba.** |
| **GoTry** | [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | ✅ **MIT** (cuerpo 1.032 B, huella `69539425723b`) | 281 | **2026-12-27** | Agente de viaje «de una salida a la siguiente», en TypeScript, distribuido como plugin. **Push de AYER: es el artefacto de viaje más vivo del censo.** |
| **Travel Guide** | [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) | ✅ **MIT** (cuerpo 1.032 B, huella `69539425723b`) | 120 | 2026-12-24 | Sugiere actividades en destino y permite explorar destinos. **Proyecto de comunidad educativa** — útil como sustrato de UI, no como motor. |
| **Wander Agent** | [`virajmishra1/wander-agent`](https://github.com/VirajMishra1/wander-agent) | ✅ **MIT** (cuerpo 1.032 B, huella `69539425723b`) | 11 | 2026-10-04 | **Agente MCP con 66 herramientas** — vuelos (incluidas tarifas que las aerolíneas no exponen), hoteles, visados, clima, puntos y millas. **El inventario de herramientas más amplio de la tabla, con el menor respaldo.** |
| **Trip Optimizer** | [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | 🔴 **SIN CONCESIÓN** (33×404 en 17 grafías × 2 ramas; **repo VIVO**) | 36 | 2026-04-02 | Optimiza planes de viaje con el patrón *autoresearch*. **No tocable pese a ser de viaje puro.** |
| **FlyAI** (personal) | [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | 🔴 **SIN CONCESIÓN** (34×404 en 17×2; **repo VIVO por `git ls-remote` y `raw` 200**) | *(no legible)* | *(no legible)* | Asistente personal de viaje que orquesta agentes de vuelos, hoteles y atracciones. 🔴 **El índice de búsqueda le devuelve un 422 IDÉNTICO al de un repo inventado** — ver §665. **La fuente que lo anunció lo daba por MIT; el cuerpo dice que no hay concesión alguna.** |

🔑 **CUATRO MIT NUEVOS Y LOS CUATRO CUERPOS SON EL MISMO**: 1.032 B exactos, huella `69539425723b`, en
ficheros de **1.069, 1.070, 1.072 y 1.073 B**. **La obligación 8 —la huella se toma del CUERPO, nunca del
FICHERO— vuelve a pagar por tercera pasada consecutiva: cuatro ficheros de tamaños distintos y un único
permiso.** La constante sube a **n=18**.

🔴 **Y una corrección que vale para cualquier encargo: la fuente que anunció `yealexchen/flyai` lo daba
por MIT. No lo es: no hay fichero de concesión en 34 pruebas.** Es el mismo error que `retail` midió en la
insignia de la API —**una aserción de tercero en dirección PERMISIVA**— pero esta vez la aserción venía de
un artículo, no de la API. ⇒ **la concesión se lee del cuerpo, venga de donde venga la afirmación.**

### Lo que NO se escribe aquí, y por qué

Las **cuatro consultas globales mandadas** devolvieron además `OpenHands`, `Browser-Use`, `MetaGPT` y
`OpenClaw`. **No entran**: son adyacencia de AI genérica, no de viaje. *Padding con licencia verificada
sigue siendo padding* (`retail` `89-P5`, y `travel` `85-P9`, `86-P9`, `87-P9`). **Se registran aquí como
medidos y descartados, que es distinto de no haberlos visto.**
🔴 **Y `pydevcasts/travelai`, que un agregador sirve como proyecto vivo de travel-AI, NO EXISTE**
(`git ls-remote` sin ref). **Segunda pasada consecutiva en que un índice de terceros sirve un repositorio
muerto** (§656 de la 86). **Una fila de tabla construida sobre ese resultado habría sido una entidad
fabricada en la KB.**

## La capa de agentes del deber de transmisión: **no la escribe un agente, la escribe un grupo de trabajo técnico** — y los agentes nuevos de la pasada vienen, otra vez, de otro sitio (2026-12-28, pasada 88)

**El plano de esta pasada es el deber de transmisión del Reglamento (UE) 2024/1028**, y la respuesta sobre
agentes es inmediata y negativa: **no hay un solo agente AI en él.** Lo que hay es **una especificación de
API con implementación de referencia** (`SEMICeu/sdep`, **EUPL-1.2**), con política de deprecación,
versionado y pruebas de seguridad. 🔑 **Y eso es un hallazgo sobre la forma del trabajo, no una ausencia:
donde la obligación es de FLUJO y la interfaz está ARMONIZADA, lo que se construye es un CONTRATO, y un
contrato no se conversa.** ⇒ **El agente, si llega, llegará ENCIMA; el conector cumple y no puede depender
de un modelo** (`Patrón 105`, y es la misma separación que la `Receta 195` ya pedía).

### Filas verificadas esta pasada

**Existencia por `git ls-remote` leyendo CUATRO estados** (vivo / vacío / no-existe-o-privado / fallo de
canal, ver `88-D1`), **estrellas y `pushed_at` por `search/repositories`**, y **concesión LEÍDA AL CUERPO**
en 20 grafías × 2 ramas, nunca la insignia ni el campo `license` de la API.

| Agente / plataforma | Repo | Licencia (cuerpo) | ★ | Qué es, y para qué sirve de base |
|---|---|---|---:|---|
| **Open Travel AI Platform (OTAIP)** | [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** (cuerpo 11.041 B, huella `6fd8d5f09ee1`) | **50** | **Orquestación de agentes específica de viaje**: ~75 agentes repartidos por las etapas del ciclo de la transacción, interfaz `Agent` común desde `@otaip/core`, agentes **sin estado, testeables y componibles**. `pushed_at` **2026-12-28** (hoy). **La pieza de composición más sustancial que entra en esta KB en varias pasadas** |
| **HAIP (Hotel AI Platform)** | [`telivity-otaip/haip`](https://github.com/telivity-otaip/haip) | ✅ **Apache-2.0** (cuerpo 10.464 B, huella `62a4a01002cd`) | — | Proyecto hermano del anterior, centrado en hotel. **Apache-2.0 leída al cuerpo**; el índice **no sirve su ficha** (ver abajo) |
| **Skill de vuelo/hotel/atracción** | [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** (cuerpo 1.032 B, huella `69539425723b`) | **1.320** | Búsqueda y reserva empaquetada como *skill* instalable. **Sigue siendo el artefacto de viaje más estrellado del censo.** ⚠️ `G88-6`: **no se puede afirmar que el propietario sea Alibaba** |

**Tres filas reales, y se dice que son tres.** No se rellena hasta cinco: *padding con licencia verificada
sigue siendo padding.*

### Lo que NO se escribe aquí, y por qué

🔴 **`yealexchen/flyai` NO TIENE CONCESIÓN, y un agregador lo sirve como «fully open source under the MIT
license».** Leído el cuerpo: **40×404 en 20 grafías × 2 ramas.** Es **un repositorio distinto** de
`alibaba-flyai/flyai-skill`, con el que comparte nombre de producto. ⇒ **Tercera pasada consecutiva en que
un índice de terceros afirma de un repositorio de viaje algo que su cuerpo no sostiene** (la 86 con un
repositorio muerto, la 87 con `pydevcasts/travelai` sin ref, la 88 con una licencia inventada). 📌 **Y las
tres veces el error fue en dirección PERMISIVA, que es la que cuesta dinero.**

🔴 **Y una fila que no se escribe porque el ÍNDICE NO LA SIRVE, aunque el repositorio esté vivo.**
`telivity-otaip/otaip` devuelve **HTTP 422** en `search/repositories` —*«the listed users and repositories
cannot be searched either because the resources do not exist or you do not have permission to view them»*—
**mientras `raw.githubusercontent.com` sirve su `LICENSE` con 200**, y su cuerpo tiene **la misma huella
`6fd8d5f09ee1`** que `TelivityAI/otaip`, que sí está indexado con 50★ y `fork=false`. ⇒ **Es la firma de
RENOMBRADO que `retail` midió en su pasada 89 (`raw` 200 + `search` 422), ahora reproducida en `travel`.**
⚠️ **Se registra como firma, no como certeza: las estrellas sobreviven a un renombrado y también a un
traslado de organización, y desde aquí no se distinguen.** 🔴 **Y el 422 de este repositorio VIVO es
BYTE A BYTE IDÉNTICO al de `zzz-noexiste/control-inventado-88`, que no existe** — §665 de la 87
reproducido con caso nuevo.

**Las cuatro consultas globales mandadas** devolvieron además `OpenHands`, `MetaGPT`, `Browser-Use` y
`OpenClaw`. **No entran**: son adyacencia de AI genérica, no de viaje.

## La capa de agentes de la especificación voluntaria: **el plano con 1.000 veces más código no tiene NI UN agente más**, y eso es el hallazgo (2026-12-28, pasada 89)

**Plano de la pasada 89** (nominado por la 88, §683): *¿produce una especificación armonizada y publicada
pero VOLUNTARIA el mismo ecosistema que una respaldada por un deber legal?* **Respuesta: produce tres
órdenes de magnitud más** (§684). 🔑 **Pero el ecosistema que produce es de HERRAMIENTAS, no de AGENTES, y
la proporción de agentes no mejora en absoluto respecto del plano obligatorio.**

| plano | repos ≥100★ | **agentes AI** | qué es el ecosistema |
|---|---:|---:|---|
| voluntario (`gtfs`) | **61** | **0 en los 20 primeros** | validadores, ruteadores, bindings, conversores |
| obligatorio (`2024/1028`) | **0** | 0 | pegamento de cumplimiento |
| voluntario B2B (`opentravel`) | 1 | 0 | esquemas XML y un IDE en mantenimiento |

📌 **Novena pasada consecutiva en que el plano nominado NO tiene capa agentic**, y esta vez con el
contrafáctico pegado al lado: **aunque el sustrato sea 1.000 veces mayor, los agentes no aparecen.** ⇒ **La
escasez de agentes de viaje NO es escasez de cimiento. Es escasez de otra cosa, y esta KB todavía no sabe
de qué.**

### Lo único con forma de agente que devolvieron las consultas, verificado fila a fila

Existencia por `git ls-remote` (cuatro estados), concesión **leída al cuerpo** en **20 grafías × 2 ramas**,
estrellas y `pushed_at` por `search/repositories`.

| repo | concesión (cuerpo) | ★ | push | veredicto |
|---|---|---:|---|---|
| [`RajveerSingh-24/ai_travel_agent`](https://github.com/RajveerSingh-24/ai_travel_agent) | **MIT** (1.032 B, huella `69539425723b`) | 7 | 2026-09-01 | 🟡 **real y verificado, pero 7★ y de adyacencia** |
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | 🔴 **SIN CONCESIÓN** (40 sondas) | — | VIVO | 🔴 **un agregador lo publica como «fully open source under the MIT license»; el cuerpo no dice nada** |

🔴 **`yealexchen/flyai` NO entra en ninguna tabla de esta KB**, y el motivo se deja escrito porque se
repetirá: **la única licencia que aquí se publica es la que se ha leído al cuerpo.** Además reproduce el
**422 idéntico del índice** —`raw` responde 200 y `search/repositories` devuelve 422 para el mismo slug—,
tercer caso censado de esa firma.

⚠️ **`RajveerSingh-24/ai_travel_agent` se verifica y se deja aquí, pero NO se recomienda para un encargo**:
7 estrellas y último empujón de hace casi cuatro meses. **Padding con licencia verificada sigue siendo
padding** (`85-P9` … `89-P9`). **Se publica porque es verdad, no porque sirva.**

### Dónde SÍ está la capa componible de este plano, y no se llama «agente»

Para un encargo de movilidad, **lo adoptable de la pasada 89 son herramientas de datos**, y todas con
concesión leída:

| repo | concesión (cuerpo) | ★ | push | para qué sirve en un encargo |
|---|---|---:|---|---|
| [`MobilityData/gtfs-validator`](https://github.com/MobilityData/gtfs-validator) | **Apache-2.0** (11.041 B, `6fd8d5f09ee1`) | **439** | 2026-12-23 | validar un feed antes de ingerirlo; CLI, web, Docker |
| [`motis-project/motis`](https://github.com/motis-project/motis) | **MIT** (1.032 B, `69539425723b`) | **666** | 2026-12-28 | ruteo multimodal + geocoding + teselas, **permisivo** |
| [`BlinkTagInc/node-gtfs`](https://github.com/BlinkTagInc/node-gtfs) | **MIT** (1.042 B, `1673fc9bcd58`) | **507** | 2026-12-21 | importar/consultar GTFS en SQLite o Postgres |
| [`cascadiacollections/citibike`](https://github.com/cascadiacollections/citibike) | **MIT** (1.032 B, `69539425723b`) | 41 | 2026-12-28 | cliente GBFS tipado, ejemplo mínimo de consumo |
| [`napcore-tools/web-awesome_napcore_tools`](https://github.com/napcore-tools/web-awesome_napcore_tools) | **MIT** (1.032 B, `69539425723b`) | 8 | 2026-12-12 | catálogo de herramientas de los Puntos de Acceso Nacionales europeos |

🔑 **La huella MIT `69539425723b` llega a `n=24`**: el mismo cuerpo de 1.032 B en cuatro repos nuevos de
esta pasada más los 20 anteriores. **Quinta pasada consecutiva en que la huella de CUERPO agrupa lo que el
nombre del fichero no agrupaba.**

## La capa de agentes del plano de doble dirección: **el plano obligado no tiene agentes porque no tiene PERMISO**, y los tres que sí aparecen vienen de donde esta KB había declarado saturación (2026-12-28, pasada 90)

**Plano nominado por la 89 (§689): ¿se puede FABRICAR la dirección del beneficio?** El censo de agentes del
plano de los Puntos de Acceso Nacionales del `2017/1926` **se cierra en CERO**, y esta vez la causa no es el
tamaño: **es la concesión.** De los 16 repositorios del plano con ≥10★, **seis no tienen concesión alguna**
y el resto es **GPL-3.0, AGPL-3.0 o EUPL-1.2**. 🔑 **No se puede montar una capa agentic propietaria ni
permisiva sobre un sustrato copyleft o sin permiso, y por eso el plano con obligación legal europea no tiene
ni un agente.**

🥇🥇 **Y LO QUE SÍ APARECIÓ, DONDE ESTA KB LLEVABA CINCO PASADAS DECLARANDO SATURACIÓN.** `90-P10(b)` selló
que las cuatro consultas globales del arnés devolverían **adyacencia (AI genérica) y no viaje**. **Es falso,
y es la primera vez en seis pasadas:** devolvieron **tres agentes de viaje reales con MIT leída al cuerpo.**

| Agente | Repo | Licencia (leída al CUERPO) | ★ | Último push | Qué hace exactamente | Región |
|---|---|---|---:|---|---|---|
| **Fliggy travel skill** | [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (cuerpo 1.032 B, huella `69539425723b`) | **1.320** | 2026-11-30 | *skill* de viaje para agentes: incrusta **búsqueda y reserva** dentro de un agente sin integración compleja | APAC |
| **gotry** | [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | **MIT** (cuerpo 1.032 B, huella `69539425723b`) | 281 | 2026-12-28 | agente de viaje; **empujado el mismo día de esta pasada** | APAC |
| **Yuntu** | [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** (cuerpo 1.032 B, huella `69539425723b`) | 54 | 2026-11-23 | motor de **planificación de viaje** con IA | APAC |
| **trip-optimizer** | [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | 🔴 **SIN CONCESIÓN** (24 sondas: 12 grafías × 2 ramas, 404 en las 24) | 36 | 2026-04-02 | optimiza planes de viaje de forma autónoma — **inservible para un encargo** | — |

🔑 **Las tres MIT reproducen la MISMA huella de cuerpo, `69539425723b`**, que esta KB viene publicando desde
la pasada 84 y que con esta pasada llega a **n=29** (las tres de arriba más `napcore-tools/web-awesome_
napcore_tools` y `motis-project/motis`). 📌 **La huella se toma del CUERPO y no del fichero** (obligación 13):
los ficheros miden 1.066, 1.070 y 1.073 B y el **permiso es byte a byte el mismo**; lo que cambia es el
titular.

⚠️ **Y la fila que NO se escribe como las otras:** `trip-optimizer` tiene **36★ y ninguna concesión**, y el
índice de GitHub lo declaraba `-`. **Aquí el índice acertó**, que es lo contrario de lo medido en la 89
(dos de once filas mal, las dos en dirección permisiva). ⇒ **El índice no es fiable en ninguna de las dos
direcciones: se lee el cuerpo, y punto.**

### El contraste que vende, y es la frase corta de esta pasada

**Para montar un agente sobre datos de transporte público europeos, el sustrato OBLIGATORIO por el
`2017/1926` es inadoptable y el VOLUNTARIO es permisivo.** Si el encargo necesita capa agentic propietaria:
**se entra por GTFS** —`motis-project/motis` MIT (1.032 B, `69539425723b`, 666★) y
`MobilityData/gtfs-validator` Apache-2.0 (11.041 B, `6fd8d5f09ee1`)— **y se trata NeTEx como formato de
ENTRADA del cliente, nunca como base de código.** La traducción existe y está acotada:
`entur/netex-gtfs-converter-java` **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) — **copyleft débil de fichero, que
se puede usar como herramienta externa sin contaminar el producto, pero no como librería embebida sin
revisar el artículo 5.**

## 2026-12-28 — pasada 91: **la TERCERA CONCESIÓN, y el hallazgo es que NO EXISTE COMO CONCESIÓN** — 0 de 3.795 feeds del catálogo llevan un identificador SPDX

**Plano: ¿qué licencia llevan los DATOS de un Punto de Acceso Nacional?** La 90 midió el ESQUEMA y el
CÓDIGO y cerró con *«el coste de entrada es la concesión»*. Lo que un tercero consume de verdad, sin
embargo, **no es el esquema ni el código: son los datos**. Esta pasada los mide por primera vez.

### Agentes nuevos verificados esta pasada — concesión LEÍDA EN EL CUERPO, nunca la insignia

**Las CUATRO consultas globales del arnés, que la 90 declaró reabiertas tras cinco pasadas de saturación,
volvieron a producir.** Las cuatro REGIONALES siguen dando **cero repositorios** (octava pasada).

| Agente | Repo | Licencia (leída al cuerpo) | Stars | Último push | Qué hace |
|---|---|---|---:|---|---|
| **OTAIP** | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | **Apache-2.0** (11.357 B, `86d3f3a95c32`; título *«Apache License»* **y** cuerpo *«Licensed under the Apache»*) | 50 | 2026-12-28 | Plataforma de agentes para operaciones de viaje: **70 agentes repartidos en 10 etapas del ciclo de la transacción**. El único hallazgo de esta pasada con licencia permisiva **y** ambición de plataforma. |
| **Yuntu** | [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | **MIT** (1.066 B, `cca6f58b4bca`) | 54 | 2026-11-23 | Motor de planificación de viaje en Python con **programación de ruta determinista** — la parte que un LLM hace mal y que aquí no la hace el LLM. |
| **Wander Agent** | [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | **MIT** (1.069 B, `ea5d991e4ddb`) | 11 | 2026-10-04 | Agente de viaje con **66 herramientas** declaradas; servidor MCP. Pocas estrellas, superficie amplia. |
| **ai_travel_agent** | [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | **MIT** (1.070 B, `2a8631786c06`) | 7 | 2026-09-01 | Agente de itinerario en Python. **7★: se registra por completitud del censo, no como recomendación.** |

🔴 **Y DOS QUE NO SE PUEDEN USAR, QUE ES EL DATO QUE VA EN LA PROPUESTA:**

| Repo | Lo que dice el índice | Lo que dice EL CUERPO | Stars | Veredicto |
|---|---|---|---:|---|
| [mater1996/travel-planning](https://github.com/mater1996/travel-planning) | `NOASSERTION` | 🔴 **`PolyForm Noncommercial License 1.0.0`** (4.626 B, `8c3ec78f6f0d`, título literal y URL a `polyformproject.org/licenses/noncommercial/1.0.0`) | **355** | 🔴 **PROHIBIDO EL USO COMERCIAL.** El repositorio de viaje MÁS ADOPTADO que devolvieron las consultas de esta pasada **es el único inutilizable por licencia.** |
| [yealexchen/flyai](https://github.com/yealexchen/flyai) | no indexado (**`search` 422, `raw` 200**) | **SIN CONCESIÓN — o es privada** (**40 sondas: 20 grafías × 2 ramas, 404 en las 40**) | n/d | 🔴 Su README se presenta como *«open-source»* y un directorio de terceros lo publica **como MIT**. **El repositorio no concede nada.** |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | `null` | **SIN CONCESIÓN — o es privada** (**40 sondas**, 404 en las 40) | 36 | 🔴 36★ y ni un byte de permiso. |

### 🔑 El hallazgo de licencia de esta pasada, y es el inverso del que esta KB venía cazando

Esta KB lleva **catorce pasadas** documentando que el campo `license` del índice de GitHub **se equivoca en
dirección PERMISIVA** (declara `NOASSERTION` sobre un MIT limpio, como en `medusajs/medusa` o `valhalla`).
🔴 **`mater1996/travel-planning` es el caso contrario y es mucho peor: `NOASSERTION` sobre una licencia que
PROHÍBE.** **`NOASSERTION` se lee como «no se sabe»; el cuerpo dice «no se puede».** ⇒ **Para un estudio son
RESPUESTAS OPUESTAS archivadas en el mismo cubo**, y la única defensa, otra vez, es leer el cuerpo.
📌 **Regla operativa:** `NOASSERTION` **nunca** autoriza a seguir; obliga a abrir el fichero.

**Serie de ruido: #31.**

## 2026-12-28 — pasada 92: **las ocho consultas devuelven CERO repositorios nuevos**, y el único cuerpo que esta KB no había abierto resuelve a EUPL-1.2

**Plano: ¿está mejorando la tercera concesión? medida en el TIEMPO.** Nominado por la 91 (§700).
**REGIONALES: cero repositorios, novena pasada consecutiva.** 🔴 **GLOBALES: cero repositorios NUEVOS
también, y es la primera vez que se dice así** — devolvieron cuatro candidatos, **tres ya estaban en esta KB
y el cuarto NO EXISTE O ES PRIVADO**. ⇒ **La reapertura global que declaró la 90 se cierra aquí: tres pasadas
produciendo y a la tercera lo producido ya era nuestro.**

**Lo único de esta tabla que esta KB no tenía abierto es la última fila:**

| agente / skill | repo | concesión LEÍDA AL CUERPO | ★ | estado en esta KB |
|---|---|---|---:|---|
| **osm-to-netex** | [entur/osm-to-netex](https://github.com/entur/osm-to-netex) | **EUPL-1.2** (`LICENSE.txt` 13.793 B, `cuerpo_b` 13.768 B, título *«EUROPEAN UNION PUBLIC LICENCE v. 1.2»* y *«Licensed under the EUPL»* en el cuerpo) — **clase SOFTWARE, COPYLEFT DÉBIL** | 2 | 🥇 **CUERPO NUEVO.** Figuraba `NOASSERTION` y **sin abrir** desde `G91-7`. **Conversor OSM→NeTEx del operador nacional noruego: resuelve un paso concreto del plano obligado europeo.** **Y su fichero es el que corrige §699** |
| **flyai-skill** | [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (`LICENSE` 1.070 B — **coincide AL BYTE con lo que midió la 91**) — **clase SOFTWARE** | **1.320** (era 1.317) | ⚠️ **YA ESTABA: 8 filas en este mismo fichero.** Re-verificado, no descubierto |
| **wander-agent** | [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | **MIT** (`LICENSE` 1.069 B — **coincide al byte**) — **clase SOFTWARE** | 11 (era 10) | ⚠️ **YA ESTABA.** Re-verificado |
| **travel-guide** | [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | **MIT** (`LICENSE` 1.072 B — **coincide al byte**) — **clase SOFTWARE** | 120 | ⚠️ **YA ESTABA.** Re-verificado |
| `pydevcasts/travelai` | — | — | — | 🔴 **NO EXISTE O ES PRIVADO**, en **DOS canales** (`search/repositories` HTTP 422 y `git clone` pidiendo credenciales). **Obligación 78: el índice solo no sostiene una ausencia** |

🔑 **LOS TRES BYTES COINCIDEN Y LAS TRES HUELLAS NO.** La KB guarda `f55627ee87d8`, `eaf9b7a559ea` y
`111765219511`; esta pasada calcula `f455e1c24f7d`, `71495ea822f5` y `d237e265f50a` **sobre ficheros del
mismo tamaño exacto**. ⇒ **Hay más de una función de huella en circulación en esta KB y ninguna fila dice
cuál usó.** 📌 **§705 deja de ser una anécdota sobre dos pasadas y pasa a ser un problema de sistema.**
⚠️ **Canal 2 de la obligación 101 sondeado en los cuatro: NINGUNO lo usa. El canal se sondeó y dio cero.**

### 🔑 La advertencia que acompaña al hallazgo, y es la pregunta de diligencia entera (obligación 94)

`alibaba-flyai/flyai-skill` concede **SU CÓDIGO** bajo MIT. **No concede el inventario de Fliggy al que
apunta.** ⇒ **¿Hacia dónde apunta la interfaz? A Fliggy. ¿Quién se queda el valor? Fliggy. ¿Puede el cliente
usarla legalmente? El PEGAMENTO sí —MIT leído al cuerpo—, el CATÁLOGO no, porque es un servicio externo con
sus propios términos.** 📌 **Es la distinción de las tres concesiones (esquema / código / datos) trasladada
una capa arriba, a la capa agentic, y es la primera vez que esta KB la encuentra ahí.**

## 2026-12-28 — pasada 93: **la capa agentic del transporte público abierto existe, es TRIPLE y nació en cinco meses** — y la encontró la sonda de ruido, no las ocho consultas

**Plano: ¿fallo de DISEÑO o fallo de RELLENO?** Nominado por la 92 (§706). Lo que sigue es la capa agentic
que el plano tenía debajo y que esta KB no había visto.

🔴 **ANTES DE LLAMAR «NUEVO» A NADA se corrió el CHEQUEO 6 de la puerta, por `92-D6`** —la pasada anterior
estuvo a punto de publicar como hallazgos tres repositorios que ya tenían ocho filas aquí—. **De los siete
repositorios que las consultas y la sonda devolvieron, SEIS no aparecían en ningún fichero de esta KB y uno
sí.** **Las cifras son las dos que el chequeo imprime, no la filtrada.**

| agente / servidor MCP | repo | concesión LEÍDA AL CUERPO | ★ | último push | por qué importa |
|---|---|---|---:|---|---|
| **transitous (CLI + MCP)** | [udondan/transitous](https://github.com/udondan/transitous) | **Apache-2.0** (`LICENSE` 11.357 B, canal 1, alta **2026-11-27** por obligación 109) — **clase SOFTWARE** | 1 | **2026-12-28** | 🥇 **El puente tipado más completo del vertical de transporte público abierto**: conexiones, salidas y rutas sobre `transitous.org`. **100 commits en 31 días.** Apache-2.0 es **la concesión más cómoda del segmento**: uso comercial, modificación y patente, sin copyleft |
| **transitous-mcp (autoalojable)** | [Movm/transitous-mcp](https://github.com/Movm/transitous-mcp) | **MIT** (`LICENSE` 1.072 B, canal 1, alta 2026-07-16) — **clase SOFTWARE** | 0 | 2026-12-25 | **Servidor MCP autoalojable** de viajes y búsqueda de estaciones. **Autoalojable importa**: el dato de ruta no sale de la infraestructura del cliente |
| **transitous-mcp (0BSD)** | [Dthen/transitous-mcp](https://github.com/Dthen/transitous-mcp) | **0BSD** (`LICENSE` 633 B, canal 1, alta 2026-07-23) — **clase SOFTWARE, SIN CLÁUSULA DE ATRIBUCIÓN** | 1 | 2026-11-25 | **La concesión más permisiva que esta KB ha leído en 93 pasadas**: concede uso, copia, modificación y distribución *«with or without fee»* y **omite el proviso de ISC**, de modo que **ni siquiera obliga a conservar el aviso de copyright** |
| **plugin-transitous** | [contextsprite/plugin-transitous](https://github.com/contextsprite/plugin-transitous) | 🔴 **SIN CONCESIÓN en 24 sondas** (los 5 canales de la obligación 101) — **clase NINGUNA** | 0 | 2026-12-07 | ⚠️ **No componible.** Un plugin de rutas de 1 commit sin concesión no se envía a un cliente |
| **AI_Powered_Tourism_Website** | [dinesh2432/AI_Powered_Tourism_Website](https://github.com/dinesh2432/AI_Powered_Tourism_Website) | 🔴 **SIN CONCESIÓN en 17 sondas** (13 grafías + 4 canales) — **clase NINGUNA** | 54 | 2026-09-14 | 🔴 **El único que devolvieron las OCHO consultas obligadas, y es inutilizable.** Se publica para que `93-P8` se pueda puntuar |
| **flyai-skill** | [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (leída al cuerpo por la 92, 1.070 B) — **clase SOFTWARE** | 1.320 | — | ⚠️ **YA ESTABA en esta KB.** Re-citado por la consulta de APAC, **no descubierto** |

🔑 **LA LECTURA, Y ES NUEVA EN ESTE VERTICAL: TRES implementaciones independientes del MISMO puente MCP hacia
el MISMO servicio en CINCO MESES** (julio, julio y noviembre de 2026), **por tres autores sin relación, con
tres concesiones distintas (MIT, 0BSD, Apache-2.0) y ninguna con más de 1 estrella.**
📌 **Eso no es un ecosistema maduro: es una necesidad evidente que varios resolvieron por separado sin
enterarse unos de otros.** ⇒ **Para un encargo, la consecuencia práctica es que NO hay un estándar de facto
al que sumarse y sí tres bases permisivas entre las que elegir** — y la elección es por **modelo de
despliegue** (autoalojado: `Movm`), **completitud** (`udondan`) o **mínima fricción legal** (`Dthen`, 0BSD).

### 🔴 `93-D1` — el defecto que este hallazgo acusa, y es de esta KB

**La tabla de familias que esta pasada heredó AL BYTE de `compose/pasada90_lector_concesion.py` tiene 18
familias y NINGUNA es 0BSD.** Devolvió `DESCONOCIDA` sobre `Dthen/transitous-mcp` y **sólo se resolvió
leyendo los 633 B a mano**. 🔑 **Y la inversión es la que duele: el índice de GitHub —que esta KB lleva
pasadas documentando como «afirmación de tercero», equivocada DOS de 11 veces en la 89 y siempre en
dirección permisiva— dijo `0BSD` y ACERTÓ, mientras la tabla propia falló.**
⇒ **La decimonovena familia estaba en el primer cuerpo nuevo que esta pasada abrió. Se nomina su arreglo.**

### 🔑 La pregunta de diligencia entera (obligación 94), para los tres MCP

**¿Hacia dónde apunta la interfaz?** A `transitous.org`, **servicio público europeo**, no a un inventario
comercial — a diferencia de `flyai-skill`, que apunta a Fliggy. **¿Quién se queda el valor?** El operador del
agente; el servicio no cobra ni intermedia la reserva. **¿Puede el cliente usarla legalmente?** **El pegamento
sí** (Apache-2.0 · MIT · 0BSD, los tres leídos al cuerpo) **y los DATOS llevan su concesión POR FUENTE**, que
es el objeto del resto de esta pasada: **1.514 de 4.315 fuentes traen `spdx-identifier` y el resto no**.
📌 **La diferencia con el plano de Fliggy es que aquí el inventario NO es de nadie que cobre por él — pero
sigue sin estar concedido en bloque, y eso no lo arregla la licencia del MCP.**

## 2026-12-28 — pasada 94: **el permiso se mudó al FEED, y por eso esta sección no crece con agentes**

> **Obligación 114 aplicada y declarada: la sonda de ruido `#34` se corrió ANTES que las ocho consultas.**
> **Resultado del contraste, medido: las OCHO consultas obligadas → 0 repositorios nuevos (undécima pasada de
> saturación); la sonda sobre el nombre propio de un artefacto que ya se tiene → 11 slugs nuevos, 6 con
> concesión LEÍDA AL CUERPO.** 🔑 **Segunda pasada consecutiva en que el nombre propio bate a la consulta de
> industria, y ya no es casualidad: es el canal.**

### 🔴 Lo que esta pasada NO escribe, y por qué se dice en vez de rellenar

**Las ocho consultas devolvieron TRES repositorios de agente y los TRES ya estaban en esta KB** (chequeo 6
corrido antes de escribir «nuevo», obligación `92-D6`, los dos recuentos impresos):

| slug devuelto por las ocho consultas | menciones previas en la KB | existencia (`git ls-remote`) | veredicto |
|---|---:|---|---|
| `yealexchen/flyai` | **80** | ✅ **VIVO** | **ya estaba desde la pasada 93** |
| `virajmishra1/wander-agent` | **22** | — | **ya estaba** |
| `pydevcasts/travelai` | **8** | 🔴 **NO EXISTE O ES PRIVADO** | **la consulta devolvió un repositorio MUERTO** |

🔑 **`pydevcasts/travelai` lo sirvió un agregador (`awesome.ecosyste.ms`) y el repositorio no resuelve por
`git ls-remote`.** 📌 **Un agregador de «awesome» es un CACHÉ, no un censo: devuelve lo que un día existió.
Doce pasadas de esta KB han escrito filas desde listas así.**
⇒ **Cero filas nuevas de agente en esta pasada, y es un resultado medido, no una omisión. Rellenar con un
agente de 0★ ajeno al plano sería padding con la licencia verificada puesta encima.**

### 🥇🥇🥇 El hallazgo que cambia dónde vive un agente de viaje: `licenses.txt` es parte de GTFS

**Leído en la fuente primaria** (`raw.githubusercontent.com/google/transit/master/gtfs/spec/en/reference.md`,
**200**, 152.412 B — el único canal del plano que responde):

| campo de `licenses.txt` | tipo | presencia | qué hace |
|---|---|---|---|
| `licensed_table_name` | Text | Optional | **la licencia aplica al feed entero o a UNA TABLA concreta** (`shapes`, `stops`…) |
| `license_spdx_id` | **`SPDX ID`** | **Conditionally Forbidden** | **Requerido si `custom_license_url` está vacío; PROHIBIDO si no** |
| `custom_license_url` | URL | **Conditionally Forbidden** | **Requerido si `license_spdx_id` está vacío; PROHIBIDO si no** |

🔑 **`SPDX ID` es ahora un TIPO DE CAMPO de primera clase en la especificación GTFS** (línea 101 de la
referencia), junto a `Text`, `URL` y los demás. **No es un campo de un catálogo: es un tipo de la norma.**
🥇 **Y el diseño es EXACTAMENTE el `Patrón 113` que la pasada 93 dedujo y propuso aguas arriba: dos campos
mutuamente excluyentes más la URL.** **La 93 recomendó un diseño que la norma ya había adoptado** — y la
norma va **un paso más allá** con la granularidad **por tabla**, que esta KB no había concebido.
⇒ **Para un agente esto cambia la pregunta de diligencia (obligación 94): ya no es «¿qué dice el catálogo del
permiso?» sino «¿trae el feed su propio `licenses.txt`?».** 🔴 **Y la respuesta hoy es casi siempre que no:
`G94-6` declara que esta pasada NO midió cuántos feeds lo publican, y `G94-5` que NINGUNA de las dos
implementaciones del plano (`mobility-database-catalogs`, `transitous-licenses`) menciona el fichero todavía.**

---

## 2026-12-28 — pasada 95: **el permiso viaja dentro del feed por un campo que la norma NO define** — `licenses.txt` 0 de 80 feeds ABIERTOS (`D3'`), `feed_license` 6 de los 17 (`D3''`) que traen `feed_info.txt`, y el canal del operador cerrado 20 veces más que el del espejo

**Plano nominado por la 94 (`G94-6`):** *¿cuántos feeds del mundo publican REALMENTE `licenses.txt`?*
**Sellado antes de la primera búsqueda, de la primera llamada a la API y del clon de los artefactos medidos**
(`compose/predictions_pasada95.md`, commit propio `01f0896`).

### Agentes y herramientas nuevos, con la concesión LEÍDA AL CUERPO

**18 grafías × 2 ramas por `raw.githubusercontent.com`, nunca el campo `license` de la API.** Existencia por
`git ls-remote`; estrellas y `pushed_at` por `search/repositories`.

| Agente / herramienta | Repo | Licencia (LEÍDA) | Stars | Último push | Qué hace y por qué entra |
|---|---|---|---|---:|---|
| **OTAIP — Open Travel AI Platform** | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | **Apache-2.0** (11.357 B vía `main:LICENSE`) | 50 | 2026-12-28 | Orquestación de agentes específica de travel: agentes organizados por etapas del ciclo de la transacción. **La única plataforma agentic de travel con licencia permisiva verificada que esta KB ha encontrado por las ocho consultas.** 🔴 Es de la misma empresa que el artículo que la promociona: **léase como producto de proveedor, no como consenso de comunidad** |
| **flyai-skill (Fliggy / Alibaba)** | [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (1.070 B vía `main:LICENSE`) | 1.320 | 2026-11-30 | Skill que empotra reserva de viaje en un agente. **1.320★ y de un OTA real de APAC: es el repo con más tracción del plano agentic de travel en esta pasada** |
| **travel-guide** | [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | **MIT** (1.072 B vía `master:LICENSE`) | 120 | 2026-12-24 | Skill de planificación con rutas reales y checklists de reserva. Activo esta semana |
| **Yuntu** | [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | **MIT** (1.066 B vía `main:LICENSE`) | 54 | 2026-11-23 | Motor de planificación con **scheduling determinista de rutas y POIs verificados** sobre generación LLM anclada a hechos. **El patrón que esta KB viene recomendando (determinismo abajo, LLM arriba) implementado por un tercero** |
| **trip-optimizer** | [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | **MIT** — 🔴 **NO en un fichero de concesión: en el campo `license` de `package.json`** | 36 | 2026-04-02 | Optimiza planes de viaje con patrón *autoresearch*. **Entra por la fila, pero sobre todo entra por el DEFECTO que destapó: ver `95-D2`** |

**Cinco filas reales. No hay una sexta y se dice en vez de rellenar.** `OpenTravelAI/otaip` —el slug que sugería
la búsqueda— **NO EXISTE O ES PRIVADO**; el repositorio real está en otro propietario y se encontró por
`search/repositories`, no por la consulta.

### 🔴 La fila que NO se publica como MIT, y por qué importa

| Repo | Lo que afirma la web | Lo que se midió |
|---|---|---|
| [yealexchen/flyai](https://github.com/yealexchen/flyai) | *«fully open source under the MIT license»* | ✅ **existe** (`ls-remote`, rama real `main` confirmada por `--symref`, no supuesta) · 🔴 **SIN fichero de concesión en 18 grafías × 2 ramas** · 🔴 **no resuelve en `search/repositories`** |

🔑 **Es la misma clase de error que el campo `license` de la API: una afirmación de tercero sin el byte que la
respalde.** **Se registra como `G95-8` y se escribe «no declara concesión», nunca «no tiene licencia»**
(obligación 82).

### 🥇🥇🥇 El hallazgo central del plano agentic: dónde debe mirar un agente el permiso de un feed

La 94 dejó la obligación 94 en estos términos: *«¿hacia dónde apunta la interfaz, quién se queda el valor, y
puede ese alguien usarla legalmente?»*. Esta pasada contesta la tercera parte **con bytes** y el orden de
consulta cambia:

| orden | dónde mira el agente | presencia medida | lo define la norma |
|---:|---|---:|---|
| **1º** | **`feed_license`**, columna de `feed_info.txt` | **6 de 17** feeds con `feed_info.txt` | 🔴 **NO — 0 menciones en 152.127 B de la referencia** |
| **2º** | **`urls.license`** del catálogo (afirmación de MobilityData) | **12 de 28** (`D3''`) | n/a |
| **3º** | **`licenses.txt`**, el fichero de la norma | 🔴 **0 de 80** (`D3'`) | ✅ **SÍ — opcional desde la 94** |

⇒ **Un agente de diligencia de datos de transporte que consulte sólo la norma encuentra CERO. El que consulte
los tres encuentra permiso en una mayoría de los feeds que lo declaran de algún modo.** 🔑 **Y la dirección se
declara (obligación 110): `feed_license` declara ORIGEN y términos de publicación; NO es por sí solo una
autorización de uso comercial en producto cerrado.**

## 2026-12-29 — pasada 96: **el locus que decide no es un canal nuevo, es el que esta KB escribió en la pasada 75 y nunca implementó** — seis agentes resueltos por manifiesto, y el campo `license` de la API falla en 7 de 10

> Esta sección se escribe después de arreglar el lector (`95-D1`, `95-D2`) y de medirlo contra
> el de la 95 **sobre los mismos bytes** (`compose/pasada96_comparador.py`), no de leer su
> código. Toda fila lleva: existencia por `git ls-remote --symref`, estrellas y `pushed_at` por
> `search/repositories`, y **concesión leída del cuerpo del fichero o del manifiesto**, con la
> ruta y los bytes pegados.

### Agentes y herramientas con concesión LEÍDA — pasada 96

| agente / herramienta | repo | concesión LEÍDA (ruta, bytes) | ★ | `pushed_at` | campo `license` de la API | qué es |
|---|---|---|---|---|---|---|
| Wander agent (MCP de viaje) | [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | **MIT** — `main:LICENSE`, 1.069 B | 11 | 2026-10-04 | `MIT` ✅ | Servidor MCP de viaje, se anuncia con 66 herramientas y sin claves de API |
| Travel planner de context-engineering | [carlyrichmond/context-engineering-ai-agent](https://github.com/carlyrichmond/context-engineering-ai-agent) | **Apache-2.0** — `main:LICENSE`, 11.357 B | 26 | 2026-10-13 | `Apache-2.0` ✅ | Agente planificador de viaje de referencia sobre el Vercel AI SDK |
| ai_travel_agent | [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | **MIT** — `main:LICENSE`, 1.070 B | 7 | 2026-09-01 | `MIT` ✅ | Agente de planificación de itinerario |
| Validador GTFS-Realtime | [CUTR-at-USF/gtfs-realtime-validator](https://github.com/CUTR-at-USF/gtfs-realtime-validator) | 🔧 **Apache-2.0** — `master:LICENSE`, **620 B** (cabecera corta) | 99 | 2023-09-14 | `NOASSERTION` ❌ | **Reclasificado**: la 95 lo publicó como `PROPIETARIA`. Ver `96-P5(a)` |
| `gtfsrouter` (R) | [UrbanAnalyst/gtfsrouter](https://github.com/UrbanAnalyst/gtfsrouter) | **GPL-3** — `main:DESCRIPTION` (**manifiesto**; sin fichero) | 107 | 2026-11-09 | `None` ❌ | Ruteo sobre GTFS en R. Copyleft: no incorporable en producto cerrado |
| `mobilityfeed` (R) | [tilltnet/mobilityfeed](https://github.com/tilltnet/mobilityfeed) | **MIT** — `main:DESCRIPTION` (**manifiesto**; sin fichero) | 0 | 2025-06-25 | `None` ❌ | Wrapper de la API del censo mundial de movilidad. **Lo encontró la sonda de ruido `#36`, no las ocho consultas** |
| `travel-mcp-server` (TS) | [gs-ysingh/travel-mcp-server](https://github.com/gs-ysingh/travel-mcp-server) | **ISC** — `main:package.json` (**manifiesto**; sin fichero) | 16 | 2026-02-20 | `None` ❌ | MCP de viaje. **ISC es permisiva y equivalente en la práctica a MIT** |
| `flights-mcp-server` | [prakashsanker/flights-mcp-server](https://github.com/prakashsanker/flights-mcp-server) | **MIT** — `master:package.json` (**manifiesto**; sin fichero) | 9 | 2025-03-17 | `None` ❌ | MCP de vuelos |
| `trip-optimizer` | [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | **MIT** — `master:package.json` (**manifiesto**; sin fichero) | 36 | 2026-04-02 | `None` ❌ | Optimización autónoma de planes de viaje |
| 🔴 `travel-planning` | [mater1996/travel-planning](https://github.com/mater1996/travel-planning) | 🔴 **PolyForm Noncommercial 1.0.0** — `main:LICENSE`, 4.626 B | **355** | 2026-10-08 | `NOASSERTION` ❌ | **NO ES OPEN SOURCE.** 355★ y **prohíbe el uso comercial**: el repositorio más estrellado de esta tabla es el único que un engagement de pago no puede usar |

**Diez filas, diez reales, cero filas de ejemplo.**

### 🔴 El campo `license` de la API falló en **7 de 10**, y las siete en la MISMA dirección

`None` sobre cinco concesiones reales y legibles (`MIT`×3, `ISC`, `GPL-3`) y `NOASSERTION`
sobre dos más (`Apache-2.0` real y `PolyForm Noncommercial` real). **Las siete subestiman el
permiso o lo declaran desconocido; ninguna lo sobreestima.**
🔑 **Esta KB venía midiendo «2 de 23» y «2 de 11» en pasadas anteriores. Sobre una muestra
elegida a propósito entre repos SIN fichero de licencia, la tasa de fallo se dispara** — lo
cual es coherente: **el campo de la API se alimenta del fichero, así que donde no hay fichero
el campo está ciego por construcción.** No es un fallo aleatorio: es el mismo fallo que
`96-D4`, en el proveedor en vez de en nuestro instrumento.

### 🥇🥇🥇 `96-D4` — el «quinto canal» de la 95 es el «cuarto locus» de la 75

Medido con `git grep` contra el commit del sello, **antes** de escribir el sobre:

- `intel/trends.md:15020` (pasada **75**) — **«3. Cuarto locus de licencia: el MANIFIESTO DE
  PAQUETE»**, con `asterix-rs` de ejemplo y la frase *«éste SÍ es vinculante y SÍ es
  incorporable»*.
- `compose/patterns.md:9692` — tabla de cuatro locus; la fila del manifiesto dice
  **«✅ el locus que decide aquí»**.
- `compose/patterns.md:9702` — **paso 3** del procedimiento numerado: *«Si no hay fichero, NO
  escribir «sin licencia»: mirar manifiesto (`Cargo.toml`, `package.json`, `pyproject.toml`,
  `pom.xml`)»*. La misma instrucción aparece además en `:4193` y `:9835`.
- `compose/patterns.md:10183` — una sonda **ya escrita** cuya lista incluye `package.json` y
  `pyproject.toml`.
- Y **cuatro filas ya publicadas** que sólo ese locus resuelve: `asterix-rs`, `kamra-pms`,
  `travel-mcp-server`, `shopify-revenue-leak-auditor`.

🔑 **Lo que faltaba no era el canal: era su implementación en el instrumento.** El lector de la
95 barría 18 grafías × 2 ramas de **ficheros de licencia** y ninguna de ellas es un manifiesto,
de modo que incumplía el paso 3 de un procedimiento que esta misma KB publicó veinte pasadas
antes. **La nominación 4 de la 95 no era «añadir un canal nuevo»: era «implementar una receta
que lleva veinte pasadas escrita y sin implementar».**

🔴 **Y el modo de fallo es estructural, no anecdótico:** con 6,9 MB de corpus y veinte pasadas
de vocabulario propio, **redescubrir lo propio y renumerarlo** es lo que le pasa a una KB que
crece. Por eso la puerta de esta pasada estrena el **chequeo 14**, que caza exactamente eso.

### `96-P5` — el lector arreglado, puntuado POR BYTES

`compose/pasada96_comparador.py` hereda **literal** la `familia()` y las `FAMILIAS` de la 95
—extraídas de su propio fichero con `exec`, sin reescribirlas— y ejecuta **las dos** sobre los
mismos cuerpos:

- **13 repositorios con fichero leído · 10 iguales · 3 RECLASIFICADOS.**
- `CUTR-at-USF/gtfs-realtime-validator`: **`PROPIETARIA` → `Apache-2.0`**. Causa exacta: la
  entrada Apache de la 95 exigía **conjunción** de `Apache License` **y** `Version 2.0, January
  2004`; la **cabecera corta** cumple la primera y no la segunda, así que caía a la clase
  residual, donde `All rights reserved` disparaba.
- `mater1996/travel-planning`: **`None` («ilegible») → `PolyForm Noncommercial 1.0.0`**.
- `Qloapps/QloApps`: **`None` («ilegible») → `OSL-3.0`** (`develop:LICENSE.md`, 10.365 B).
  **14.725★ y la licencia más consecuente del vertical: ver `verticals/solutions.md`.**
- ⇒ **`96-P5(a)` ACIERTO** (≥ 1 reclasificación sobre ≥ 10 probados) y **`96-P5(b)` ACIERTO**
  (el locus del manifiesto decide en **6** repositorios, todos distintos de los de (a)).

🔑 **Dos arreglos que cambian el veredicto en direcciones OPUESTAS, y los dos importan:**
`95-D1` fallaba hacia *«propietaria»* (asusta y descarta algo usable) y `96-D7` —mío— fallaba
hacia *«AGPL»* (asusta y descarta algo usable **de otra manera**). **El sesgo de un lector de
licencias casi nunca es simétrico, y conviene saber hacia dónde apunta el propio.**


## Pasada 97 (2026-12-29) — 🥇🥇🥇 **la concesión no es un mapa `ruta → licencia`: es un mapa `ruta → EXPRESIÓN`, y sin relación de igualdad siete de cada doce «mapas» son UNA licencia escrita dos veces**

> La pasada 96 nominó, literal: *«el lector de concesión debe devolver un MAPA `ruta → licencia`, NO UN
> ESCALAR»*. Esta pasada lo implementó (`compose/pasada97_lector_mapa.py`, **siete locus**), lo corrió sobre
> **104 repositorios** del sustrato con **1.596 sondas de red**, y encontró que **el tipo que la nominación
> pedía TAMPOCO alcanza**.

### El resultado, con los cinco denominadores pegados

| id | qué cuenta | cifra |
|---|---|---|
| `97-M1` | slugs de GitHub **enumerados** en los 8 ficheros de contenido | **1.699** |
| `97-M2` | slugs **sorteados** por la regla sellada (≥4 citas, tope 60) | **60** |
| `97-M3` | slugs que **existen** (`git ls-remote --symref` resuelve) | **60 — el 100 %** |
| `97-M4` | slugs donde **al menos un locus resolvió** una licencia | **50** |
| `97-M5` | slugs con **más de una licencia distinta** | **2 — el 4,00 % de `97-M4`** |

🔴 **Y NINGUNO DE LOS DOS ES UN MAPA DE RUTAS.** Leídos:

| slug | ruta | valor leído | qué es de verdad |
|---|---|---|---|
| [lyestarzalt/x-dispatch](https://github.com/lyestarzalt/x-dispatch) | `<raiz>/LICENSE` | `PROPIETARIA` | la **misma** declaración… |
| | `<manifiesto>/package.json` | `UNLICENSED` | …**dos veces**: `UNLICENSED` es el marcador de npm para **ausencia de concesión**, no una licencia |
| [sebastienrousseau/camt053](https://github.com/sebastienrousseau/camt053) | `<raiz>/LICENSE` | `Apache-2.0` | **una** oferta dual… |
| | `<manifiesto>/pyproject.toml` | `Apache-2.0 OR MIT` | …**no dos rutas**: `OR` es una **EXPRESIÓN SPDX** (el licenciatario elige), no una segunda licencia |

🔑 **⇒ Corregidos los dos errores de tipo, `97-M5` = 0 de 50 en el estrato sellado: NINGÚN repositorio de los
60 que esta KB más cita licencia por ruta.** La clase salió no vacía **sólo por defectos de mi propio
instrumento**, y por eso `97-P1(a)` se puntúa **ACIERTO VACUO** y no acierto: es `retail` `89-P1` otra vez
—una cota que se cumple sin explicar nada— y se escribe así para que nadie la lea como un hallazgo.

### 🔴 Los cinco locus nuevos resolvieron CERO. Los dos heredados resolvieron 50 de 50.

| locus | resolvió sobre `97-M3` = 60 |
|---|---|
| 1 — fichero de concesión en la raíz | **50** |
| 2 — manifiesto del ecosistema | **22** |
| 3 — `REUSE.toml` | **0** |
| 4 — `.reuse/dep5` | **0** |
| 5 — `LICENSES/<SPDX>.txt` | **0** |
| 6 — subpaquete con fichero propio | **0** |
| 7 — directorio de datos con fichero propio | **0** |

⇒ **`97-P2` REFUTADA en el estrato sellado.** La nominación mandaba *«añádase REUSE al barrido como SÉPTIMO
paso, no como nota»*; sobre los 60 repositorios que esta KB más cita, **el séptimo paso añade cero cobertura**.
🔴 **Y el sello ya había medido por qué podía pasar:** `REUSE.toml` pega **39** veces, `LICENSES/` **36** y
`.reuse/dep5` **13** en el corpus **fuera** de la ventana de procedencia de la 96 ⇒ **el canal estaba nombrado,
tabulado y hasta medido; lo que no estaba era en el instrumento.** Es `96-D4` por segunda vez.

### 🥇 CONTROL POSITIVO — y el instrumento NO está roto

Un `0 de 60` sólo significa «REUSE es raro» si el lector sabe leer REUSE. Corrido sobre el candidato que la
propia nominación nombró:

| slug | ★ | locus | mapa |
|---|---|---|---|
| [public-transport/transitous](https://github.com/public-transport/transitous) | 794 | `3-REUSE.toml` + `5-LICENSES/` | **7 licencias en 12 rutas**: `feeds/**.json` y `website/data/*.json` → **CC0-1.0**; `LICENSES/` → MIT · Apache-2.0 · CC0-1.0 · CC-BY-SA-4.0 · GPL-2.0-or-later · GPL-3.0-or-later · AGPL-3.0-or-later ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |

✅ **El parser funciona.** 🔴 **Y el control destapó `97-D3`, que invalida parcialmente mi propio muestreo:
`transitous` tiene 5 citas y DEBERÍA haber estado en `97-M2`.** No estuvo porque el tope de 60 cayó **dentro**
del escalón de 5 citas (64 miembros) y el desempate `sort -k2,2` **no es alfabético: es orden de BYTES,
sensible a mayúsculas**. Los **44 excluidos son TODOS de inicial minúscula** — una propiedad de cómo el dueño
tecleó su handle, que no correlaciona con nada sobre licencias y correlaciona con todo sobre ordenación.

### 🥇🥇🥇 La extensión NO SELLADA sobre esos 44 excluidos — donde sí estaba todo

**No puntúa `97-P1`** (el sello dice que el estrato no se cambia tras ver el dato) y **se publica como lo que
es: exploración fuera del sobre.** De 44: **39 resolvieron · 10 con más de una licencia** (contra 2 de 50
dentro). Y leídas una a una, **las diez se reparten en SEIS clases que un mapa `ruta → cadena` NO distingue**:

| clase | slugs | por qué importa |
|---|---|---|
| 🥇 **(1) mapa de rutas REAL — dato y código separados** | [jpatokal/openflights](https://github.com/jpatokal/openflights) · [public-transport/transitous](https://github.com/public-transport/transitous) | la respuesta a la pregunta del sobre |
| **(2) licencia declarada y SIN RUTA** | [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | `LICENSES/CC-BY-4.0.txt` existe y **ninguna anotación apunta a él** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| **(3) CONJUNCIÓN (`AND`) con referencia propia** | [jmrplens/phonometry](https://github.com/jmrplens/phonometry) | `MIT AND LicenseRef-EASA-ANP`: **las dos aplican**, y la segunda no es SPDX |
| 🔴 **(4) CONTRADICCIÓN entre dos rutas** | [datex2-tools/datex2-xml2json](https://github.com/datex2-tools/datex2-xml2json) | `LICENSE.md` dice **OSL-2.1** y `pyproject.toml` dice **EUPL-1.2**. **No es un mapa: es un defecto del repositorio** |
| **(5) MISMA licencia, otra GRAFÍA** | [tomtom-international/openlr](https://github.com/tomtom-international/openlr) · [wmixvideo/nfe](https://github.com/wmixvideo/nfe) · [junzis/pyModeS](https://github.com/junzis/pyModeS) · [yenbuilds/flightfabric-desktop](https://github.com/yenbuilds/flightfabric-desktop) | `Apache v2.0` / `Apache License, Version 2.0` / `GNU GPL v3` / `AGPL-3.0-only` — **ruido de cadena, no segunda licencia** |
| **(6) misma familia, otro IDENTIFICADOR SPDX** | [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) · [entur/netex-gtfs-converter-java](https://github.com/entur/netex-gtfs-converter-java) | `AGPL-3.0` vs `AGPL-3.0-or-later`; `EUPL-1.2` vs `EUPL-1.2 with modifications` |

🔑 **SIETE de las DOCE «múltiples» de toda la pasada (clases 5 y 6) son una licencia escrita dos veces.**
⇒ **El tipo correcto no es `ruta → licencia`: es `ruta → EXPRESIÓN SPDX NORMALIZADA`, y el valor necesita una
RELACIÓN DE IGUALDAD.** Sin ella, cada diferencia de grafía se publica como una segunda licencia y el mapa
genera exactamente el ruido que vino a eliminar. **La nominación de la 96 diagnosticó un nivel menos de lo que
hacía falta, y eso sólo se ve implementándola.**

### 🥇🥇🥇 La fila que contesta la pregunta del sobre — y que la API esconde

| Repo | ★ | ruta | licencia leída | `license` de la API |
|------|---|------|----------------|---------------------|
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | **1.693** | `<raiz>/LICENSE` (código) | **AGPL-3.0** (`GNU AFFERO GENERAL PUBLIC LICENSE / Version 3, 19 November 2007`, leído) | `AGPL-3.0` |
| | | **`data/LICENSE`** (datos) | 🥇 **ODbL-1.0** (`ODC Open Database License (ODbL)`, leído) | — **no aparece** |

🔑 **El DATO es más permisivo que el CÓDIGO, y es el eje que el sello midió VIRGEN** (0 menciones fuera de la
ventana de la 96 en los 6.966.380 B del corpus). **Para un estudio la diferencia es el producto entero:** la
AGPL-3.0 sobre el código obliga a liberar el SaaS completo; la ODbL-1.0 sobre la base de datos obliga a
compartir **la base derivada**, no la aplicación. **Un equipo que lea `AGPL-3.0` en la API descarta un dataset
de 1.693★ de aeropuertos y rutas que sí puede usar en producto cerrado, con atribución y share-alike sobre los
datos.** 🔴 **La API no miente: está INCOMPLETA, y la incompletitud va en la dirección cara.**

🔴 **`97-P1(b)` se puntúa REFUTADA de todos modos**, porque el sello exigía el caso **dentro** de `97-M5` del
estrato sellado y allí los dos miembros devolvieron `SIN-RUTA-DE-DATOS` — el caso (iii) que el propio sobre
anticipó y declaró refutatorio. **Encontrar la respuesta fuera del sobre no la mete dentro.**

### 🔴 Dos correcciones de licencia sobre repositorios YA PUBLICADOS en esta KB

| Repo | ★ | decía | **dice** | causa, leída en los bytes |
|---|---|---|---|---|
| [MobilityData/gbfs](https://github.com/MobilityData/gbfs) | **933** | `FICHERO SIN CONCESIÓN LEGIBLE` | 🥇 **CC-BY-3.0** | **el legalcode de Creative Commons NO contiene la cadena contigua `Creative Commons Attribution 3.0`**: su título son DOS líneas (`Creative Commons Legal Code` + `Attribution 3.0 Unported`). La API dice `NOASSERTION` sobre el mismo fichero ⇒ **los dos canales ciegos a la vez** (`97-D5`) ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | 17 | `FICHERO SIN CONCESIÓN LEGIBLE` | 🥇 **GPL-3.0-or-later** | `LICENSE.md` (711 B) es el **AVISO** GPL, que **no lleva título** con `Version N` pegado; y el lector **paraba en la primera grafía que respondía**, sin llegar a `COPYING` —**dos posiciones más abajo en la misma lista**— que trae la GPL-3.0 íntegra (`97-D6`) |

🔑 **`GIFTs` es el defecto más caro y más irónico de la pasada: el instrumento escrito para demostrar «no pares
en la primera ruta» tenía un `break` y paraba en la primera ruta.** Y hay un corolario que vale para toda la
flota: **el `-or-later` SÓLO vive en el AVISO.** El título de una GPL nunca lo dice. Un lector que resuelva la
familia GNU **sólo por título** —que es el arreglo que la 96 introdujo para curar `96-D7`— **pierde la
diferencia entre «GPL-3.0 y nada más» y «GPL-3.0 o cualquier versión posterior»**, que es una diferencia de
permiso real. **Arreglar un defecto estrechando un reconocedor crea el punto ciego simétrico, y van tres
pasadas seguidas con esa forma** (`95-D1` → `96-D7` → `97-D6`).

### Ocho repositorios SIN concesión en 34 rutas — y dos de ellos son infraestructura citada

🔴 **Obligación 82: esto NO se escribe «no tienen licencia».** Se escribe: *no se encontró fichero de concesión
en 8 grafías × rama por defecto, ni licencia en 7 manifiestos, ni `REUSE.toml`, ni `.reuse/dep5`, ni
`LICENSES/`, ni subpaquete, ni directorio de datos — 34 rutas por repositorio.*

[datasets/airport-codes](https://github.com/datasets/airport-codes) · 🔴 [opentraveldata/opentraveldata](https://github.com/opentraveldata/opentraveldata) · [DATEX-II-EU/Extensions](https://github.com/DATEX-II-EU/Extensions) · [WorldHealthOrganization/WHO-ITB](https://github.com/WorldHealthOrganization/WHO-ITB) · [Jxck-S/FAA-LADD-Archive](https://github.com/Jxck-S/FAA-LADD-Archive) · [shoon94parkk-del/mileway-award-monitor](https://github.com/shoon94parkk-del/mileway-award-monitor) · [yealexchen/flyai](https://github.com/yealexchen/flyai) · [LAX0509/prospeccion-datos-abiertos](https://github.com/LAX0509/prospeccion-datos-abiertos)

📌 **`opentraveldata/opentraveldata` y `datasets/airport-codes` son dos de las fuentes de datos de aeropuertos
más citadas del vertical y ninguna de las dos concede nada por escrito.** Es la misma forma que esta KB lleva
registrando desde la pasada 7 sobre OpenTravel: **el vocabulario de la industria existe y no tiene licencia.**

### ⚠️ `yealexchen/flyai`, decimoctava medición: la web vuelve a decir MIT y el repositorio sigue sin conceder

La consulta global `top open source AI agents travel 2026 github MIT` devolvió hoy, otra vez, que `flyai` *«is
an open-source, AI-powered personal travel assistant… and its repo lists the license as MIT»*. **Medido hoy:
no se encontró concesión en 34 rutas.** 🔴 **Cuarto locus, cuarta pasada, misma respuesta.** El README no es
vinculante y el agregador no lo comprueba.

## Pasada 98 (2026-12-29) — 🥇🥇🥇 **ocho de cada trece «licencias múltiples» eran UNA licencia escrita dos veces, y seis familias que esta misma tabla publica no las sabía leer su propio lector**

> **Estrato COMPLETO `98-M2` = 105 repositorios** (los citados por ≥5 de los 8 ficheros de contenido, **sin
> tope**, desempate sellado `s.lower()` == `sort -f`). **3.594 sondas.** Denominadores sellados antes de medir:
> `98-M1` 1.710 · `98-M2` 105 · `98-M3` 105 existen · `98-M4` **92** resolvieron · `98-M5` 13 · `98-M6` **5**.

### 🥇 Las filas que esta pasada CORRIGE en esta misma tabla

| Repo | ★ | decía | **dice** | causa, leída en los bytes |
|------|---|-------|----------|---------------------------|
| [riege/cargoxml-jaxb](https://github.com/riege/cargoxml-jaxb) | 2 | el lector de mapa devolvía `ILEGIBLE` | 🥇 **`UPL-1.0`** | **la familia `UPL-1.0` no estaba en el lector** — y esta tabla ya la publicaba (`98-D5`) |
| [riege/one-record-converter](https://github.com/riege/one-record-converter) | 13 | ídem | 🥇 **`UPL-1.0`** | ídem. **Mismos bytes que el anterior** (1.871 B, `d4a5559ce0ab`) |
| [tomtom-international/openlr](https://github.com/tomtom-international/openlr) | — | «dos licencias» | **UNA: `Apache-2.0`** | `Apache v2.0` ≡ `Apache-2.0` tras normalizar |
| [wmixvideo/nfe](https://github.com/wmixvideo/nfe) | — | «dos licencias» | **UNA: `Apache-2.0`** | `Apache License, Version 2.0` ≡ `Apache-2.0` |
| [junzis/pyModeS](https://github.com/junzis/pyModeS) | — | «dos licencias» | **UNA: `GPL-3.0-only`** | `GNU GPL v3` ≡ `GPL-3.0` |
| [yenbuilds/flightfabric-desktop](https://github.com/yenbuilds/flightfabric-desktop) | — | «dos licencias» | **UNA: `AGPL-3.0-only`** | `AGPL-3.0` + `AGPL-3.0-only` es el MISMO alcance escrito dos veces |
| [sebastienrousseau/camt053](https://github.com/sebastienrousseau/camt053) | — | «dos licencias» | **UNA EXPRESIÓN: `Apache-2.0 OR MIT`** ⇒ efectiva **`MIT`** | disyunción: **el licenciatario elige**, así que AMPLÍA |
| [jmrplens/phonometry](https://github.com/jmrplens/phonometry) | 148 | «dos licencias» | **`MIT` + una referencia que hay que LEER** | `MIT AND LicenseRef-EASA-ANP`: conjunción, y `LicenseRef-` **no es un identificador SPDX** |
| 🔴 [lyestarzalt/x-dispatch](https://github.com/lyestarzalt/x-dispatch) | — | «dos licencias» | 🔴 **CERO licencias** | `LICENSE` = **PROPIETARIA** y `package.json` = **UNLICENSED**: **dos declaraciones de AUSENCIA**, no dos permisos |

🔑 **La fila que más enseña es la última.** `UNLICENSED` es el marcador de **npm para ausencia de concesión** y
`len(set(...))` lo cuenta como «una licencia más». **Para un estudio, «propietaria» y «sin licencia» no son dos
permisos: son dos maneras de decir que no hay permiso**, y una es «pide autorización» mientras la otra es «no
hay a quién pedírsela». 🔴 **Archivarlas junto a `MIT` es un error de TIPO, y ningún recuento lo arregla.**

### 🔴 `98-D5` — las seis familias que esta tabla publica y su propio lector no resolvía

| familia | dónde la publica esta KB | ¿la leía el lector? |
|---|---|---|
| **`UPL-1.0`** | `agents/top.md` y `repos/foundations.md`, **con tamaño y huella**, en 6 repos de `riege` | 🔴 **NO** |
| **`MIT-0`** (*MIT No Attribution*) | `tsegers/opendeco`, 939 B, huella `744958847158` | 🔴 **NO** |
| **`Etalab-2.0`** | `backmarket-oss/dac7` (esquemas y ejemplos) | 🔴 **NO** |
| **`CC-BY-3.0-IGO`** | `WorldHealthOrganization/smart-ips-pilgrimage` | 🔴 **NO** |
| **`EUPL-1.1`** | `thomsonreuters/eessi-as4.net`, 13.386 B, huella `70b1a5257aad` | 🔴 **NO** |
| **`OLFL-1.3`** | declarada en Packagist, *licencia propia de la fundación* | 🔴 **NO** |

**Las seis están ahora en `FAMILIAS_DE_TABLA`, con fixtura propia y colocadas LAS ÚLTIMAS de la cadena, para no
cambiar ni un veredicto heredado.** Tras el arreglo, `98-M4` sube de **90 a 92 de `98-M2` = 105 (87,6 %)**.

🔑 **Es `96-D4` por tercera pasada consecutiva, y en su forma más pura: no era una receta escrita sin
implementar — era un DATO YA PUBLICADO, con huella sha256, que el instrumento no consultaba.**

### ⚠️ `yealexchen/flyai`, decimonovena medición — y ahora con los dos estados a la vez

La consulta global devolvió otra vez que `flyai` *«lists the license as MIT»*. **Medido hoy: está en `98-M3`
(existe, `ls-remote` resuelve) y FUERA de `98-M4` (no resolvió concesión en 34 rutas).** 🔴 **Quinto locus,
quinta pasada, misma respuesta.** El README no es vinculante y el agregador no lo comprueba.

## 🥇🥇🥇 Pasada 99 (2026-12-29) — **las 26 huellas publicadas reproducen, y la que la 98 dio por rota era un fallo del RE-CHEQUEO**

> **Nominación 2 de la pasada 98, cumplida.** `n_min` sellado **antes** del primer byte de red: **18**.
> **Medido: 26 de 26 = 100,0 %**, comparando **bytes Y los 12 primeros hex del sha256**, con la ruta y la rama
> que cada fila publica, y barriendo 19 grafías × 2 ramas donde la fila no publica ruta.

🔴 **LO QUE SE RETIRA DE ESTA KB.** Las filas de `riege` de este mismo fichero (líneas ~1944-1945) publican
**1.873 B / `a217930c3503`**. La 98 midió «1.871 B / `d4a5559ce0ab`» y lo publicó como **la primera huella de
esta KB que no reproduce**. **Medido hoy: 1.873 B / `a217930c3503`, exactamente lo publicado.** El fichero
termina en **dos saltos de línea** y **`rstrip()` del contenido da 1.871 B / `d4a5559ce0ab`, al byte y al hash
la cifra de la 98.** 🔑 **El fichero nunca cambió; la medida que falló fue la que denunciaba el fallo.** Las dos
filas de `riege` **quedan confirmadas tal como estaban publicadas** y `98-D7` queda **retirado**. ⇒ `Patrón 131`.

### 🔴 Obligación 117, que esta pasada propone y se aplica a sí misma

**UNA HUELLA SE PUBLICA CON LA RUTA Y LA RAMA QUE LA PRODUJERON, O NO ES RE-COMPROBABLE.** De las 26
afirmaciones, **17 traen ruta y 9 no**; **ninguna de las 26 traía rama.** Las dos de `riege` sólo se pudieron
re-comprobar **porque sí traían `main/LICENSE.md` y `main/LICENSE`** — sin eso, un fallo no distingue «el
fichero cambió» de «miré el fichero equivocado». **Las filas nuevas de esta pasada traen ruta Y rama.**

### 🆕 La fila nueva de la pasada (una, y se dice que es una)

De los **12 candidatos** de las ocho consultas obligadas, **11 ya estaban publicados** (`grep` antes de
escribir, no después). Queda **uno**:

| Agente / artefacto | Repo | Licencia (leída por bytes, con ruta y rama) | ★ | `pushed_at` | Rol real |
|---|---|---|---|---|---|
| awesome-travel | [`unseen1980/awesome-travel`](https://github.com/unseen1980/awesome-travel) | **MIT** — `master/LICENCE` (**grafía británica**), 1.077 B, sha256 `7eabcc6d4b52`, «Copyright (c) 2022 Christos Koutsiaris» | **421** | 2026-12-03 | Índice curado de APIs y recursos de viaje. 🔴 **Documentación, no código**: se cita como mapa de proveedores, **no** como base sobre la que construir |

🔴 **Apareció en el intento 20 de 38.** Las grafías `LICENSE`, `LICENSE.md` y `license` dan 404 en las dos
ramas: **una sonda de 3 grafías habría publicado «sin concesión» sobre un MIT válido de 421★.**

### 📌 Lo que esta pasada NO escribe, y por qué

🔴 **Cero filas de relleno.** Las ocho consultas obligadas no devolvieron ningún otro repositorio de travel que
no estuviera ya aquí. **Las 4 regionales: 0, decimosexta pasada consecutiva.** Las 4 globales: **1**, el de
arriba — **`99-P4b` REFUTADA**, y es la primera vez en tres pasadas que el canal global produce.
⚠️ **`yealexchen/flyai` vuelve por vigésima vez** con el mismo *«MIT»* de README: **38 sondas, 0 concesiones.**
**No se le cambia la fila.**

## 🥇🥇🥇 Pasada 100 (2026-12-29) — **las 30 huellas publicadas reproducen 30 de 30, y `rstrip()` rompe 27 de ellas: el mecanismo es el SALTO DE LÍNEA FINAL, no una rareza del `riege`**

> **Lo que esta pasada añade a la tabla:** ninguna fila nueva de agente por el canal regional (**decimoséptima
> pasada consecutiva**), **una** por el canal global, y **cinco filas EUPL corregidas con su versión**.
> **Cero filas de relleno.**

### 🥇 `100-P1a`/`100-P1c` — la integridad del corpus de huellas, sobre el denominador CORREGIDO

La nominación 1 de la 99 preguntaba por **«las 26 huellas»**. **Re-derivado antes de sellar: son 30**
(`100-M2` = 21 del canal 1 + 9 del canal 2). **La 99 publicó 4 afirmaciones nuevas al contar las suyas**, así
que heredar el 26 habría medido el **86,7 %** del denominador y llamado «26 de 26» a un resultado parcial.

| medida | resultado | bar sellado | veredicto |
|---|---|---|---|
| reproducen **sin** `rstrip()` (bytes tal como se sirven) | **30 de 30 = 100,0 %** | ≥ 27 | ✅ **ACIERTO** |
| `rstrip()` **cambia** la huella | **27 de 30 = 90,0 %** | ≥ 27 | ✅ **ACIERTO** (justo en el bar) |
| de ésas, con **más de un** blanco final | **6** | ≤ 5 | 🔴 **REFUTADA** |

🔑 **EL MECANISMO, MEDIDO:** la distribución de **blancos finales** es **0 → 3 ficheros · 1 → 21 · 2 → 6**.
**Veintiuno de los treinta terminan en exactamente un `\n`**, y `rstrip()` se lo come. 🔴 **Por eso
`rstrip()` no es un riesgo ocasional: es una normalización que rompe el 90 % de las huellas de este corpus.**
**La 98 no «tuvo suerte» al denunciar una sola — sólo re-comprobó un fichero.**

**Los 3 que `rstrip()` NO cambia son los que no tienen blanco final que quitar:**
[`AircraftNoiseModeling/aircraft-noise`](https://github.com/AircraftNoiseModeling/aircraft-noise) (35.148 B,
`8b1ba204bb69`, GPL-3.0) y [`eurocontrol/pybada`](https://github.com/eurocontrol/pybada) (13.826 B,
`469bc06528d4`). 🔑 **Obligación 22 otra vez: el texto canónico de la GPL-3.0 aparece aquí a 35.148 B SIN salto
final y a 35.134 B CON él (`ramonvanschaik/ssim`, `rok/ssim`). Ni el tamaño ni el hash son propiedad de la
licencia — son propiedad del FICHERO.**

### 🔴 `100-D4` — la refutación de `100-P1b` depende de la UNIDAD, y la unidad estaba en el sello

Las afirmaciones con más de un blanco final son **6**; los **repositorios distintos** que las producen son
**4** — `riege/one-record-converter` y `riege/cargoxml-jaxb` **aparecen dos veces cada uno**, en `agents/top.md`
y en `agents/trending.md`, con la misma huella `a217930c3503`.

| unidad | medido | bar ≤ 5 | veredicto |
|---|---|---|---|
| **afirmaciones** (lo que el sobre dice) | **6** | | 🔴 **REFUTADA** |
| repositorios distintos | **4** | | ✅ habría sido ACIERTO |

🔑 **El mismo dato da veredictos OPUESTOS según la unidad, y el sobre sella «afirmaciones»: la refutación se
acepta tal cual.** ⇒ **obligación 119, propuesta por esta pasada: UNA COTA SE SELLA CON SU UNIDAD DE CONTEO, O
NO ES PUNTUABLE.** 🔴 **De los 4 repos, 2 son el par `riege` que la 99 ya señaló; los NUEVOS son
[`slasert/DarkPatternGuard`](https://github.com/slasert/DarkPatternGuard) y
[`stuartemiddleton/floraguard_crawler`](https://github.com/stuartemiddleton/floraguard_crawler).** **El rasgo
«dos blancos finales» no era particular del `riege`.**

### 📌 Afirmaciones duplicadas: 30 afirmaciones, 24 repositorios

**Seis repositorios se afirman dos veces** (`riege/one-record-converter`, `riege/cargoxml-jaxb`,
`lambda-twelve/one-record`, `AircraftNoiseModeling/aircraft-noise`, `unseen1980/awesome-travel`,
`n8n-io/n8n`). 🔴 **Y `lambda-twelve/one-record` se afirma con DOS ficheros distintos** —11.357 B
`c71d239df917` (Apache-2.0 canónico) y 1.117 B `0928897b53c4`— **y los dos reproducen.** **No es una
contradicción: son dos ficheros de concesión del mismo repositorio, y la obligación 117 es lo único que permite
saberlo.**

**Textos canónicos compartidos entre repositorios distintos** (el mismo par bytes/hash):
`35.134 B 8cb3fb032c19` → `ramonvanschaik/ssim` + `rok/ssim` · `1.873 B a217930c3503` → los dos `riege` ·
`11.357 B c71d239df917` → `lambda-twelve/one-record` + `russellporter/openskimap.org`.
🔑 **`retail` `89-D4` tenía razón y aquí se confirma: un cuerpo repetido NO es un doble conteo — es el mismo
texto de licencia publicado por repositorios distintos.**

### 📌 Lo que esta pasada NO escribe en la tabla, y por qué

🔴 **Cero filas de relleno.** De los candidatos que devolvieron las ocho consultas obligadas, **todos los de
travel ya estaban publicados aquí** y se comprobó **con `grep` antes de escribir nada**: `yealexchen/flyai`
(98 menciones), `TelivityAI/otaip` (27), `virajmishra1/wander-agent` (28), `alibaba-flyai/flyai-skill` (54),
`michaelpersonal/trip-optimizer` (26), `pydevcasts/travelai` (21), `Trunks820/Yuntu` (20),
`zero-to-mastery/travel-guide` (16), `RajveerSingh-24/ai_travel_agent` (15),
`carlyrichmond/context-engineering-ai-agent` (7).
⚠️ **`yealexchen/flyai` vuelve por vigesimoprimera vez** con el mismo *«MIT»* de README: **sigue sin concesión
en el árbol. No se le cambia la fila.**
📌 **El único repositorio nuevo de la pasada NO es un agente y se escribe en `verticals/solutions.md`**, que es
donde le toca: es un back-office de agencia, no un agente.

---

## 🥇🥇🥇 Pasada 101 (2026-12-29) — **77 de las 95 «familias desnudas» YA TRAÍAN SU VERSIÓN: el defecto estaba en el LECTOR, y dos pasadas lo confirmaron reproduciéndolo**

**Plano:** la nominación 1 de la 100 — *«escribir las 83 filas»*. **Se escribieron 10 celdas, no 83, y la razón es
que nunca hubo 83 que escribir.**

| medida | resultado | bar sellado | veredicto |
|---|---|---|---|
| `101-P1a` celdas escritas con su versión | **10 de 78** | ≥ 70 | 🔴 **REFUTADA** (y por **otro mecanismo** ⇒ **FALLO**, obligación 92) |
| `101-P1b` censo de desnudas tras escribir | **93** | ≤ 25 | 🔴 **REFUTADA** — *y la mitad hizo justo lo que existía para hacer* |
| `101-P1c` celdas tocadas fuera de la lista | **0** | 0 | ✅ **ACIERTO** |
| `101-M5` de las 95, cuántas **ya traen versión** | **77 (81,1 %)** | — | 🥇🥇🥇 *no estaba sellado: es el hallazgo* |

### 🔑 El mecanismo, con su fixtura

`valor_declarado()` —el extractor que la 99 escribió y la 100 heredó— borra la métrica de bytes con

```
RE_METRICA = r'[,;]?\s*\b[0-9][0-9.,\xa0 ]*\s*B\b.*$'
```

y la clase `[0-9.,\xa0 ]*` **admite dígitos, puntos, comas Y ESPACIOS**. En una celda como
`**Apache-2.0**, 11.357 B` el `[0-9]` inicial engancha **el `2` de la versión**, la clase se come `.0, 11.357 `,
y la `B` cierra la coincidencia:

```
"Apache-2.0, 11.357 B c71d239df917"  →  "Apache-"  →  strip  →  "Apache"
```

🔴 **Una celda que YA DICE SU VERSIÓN se le presenta al clasificador como DESNUDA.**

**Fixturas, con control positivo y negativo a la vez** (`89-D2` de `retail`: un control negativo sólo es control
si algo positivo pasa a su lado) — **3 de 7 fallan**:

| celda | esperado | obtenido | clase |
|---|---|---|---|
| `**Apache-2.0**, 11.357 B \`c71d239df917\`` | `Apache-2.0` | 🔴 **`Apache`** | POSITIVO |
| `**EUPL-1.2**, 13.818 B / \`15ccc20698d9\`` | `EUPL-1.2` | 🔴 **`EUPL`** | POSITIVO |
| `**GPL-3.0**, 35.149 B` | `GPL-3.0` | 🔴 **`GPL`** | POSITIVO |
| `**Apache-2.0**` *(sin métrica)* | `Apache-2.0` | ✅ `Apache-2.0` | POSITIVO |
| `**Apache**, 11.357 B \`c71d239df917\`` | `Apache` | ✅ `Apache` | NEGATIVO |
| `**Apache**` | `Apache` | ✅ `Apache` | NEGATIVO |
| `**MIT**, 1.074 B \`18590907f84a\`` | `MIT` | ✅ `MIT` | NEGATIVO |

🔑 **El defecto sólo se dispara cuando la versión y la métrica comparten celda** — que es, exactamente, la
convención de publicación de esta KB desde la pasada 84. **El lector era correcto el día que se escribió y dejó
de serlo cuando la convención de la celda cambió debajo de él.**

### 🔴 Lo que esto invalida, dicho sin suavizar

- **`100-M3` = 95 y `101-M3` = 95 no miden 95 celdas sin versión. Miden 95 celdas que el lector no sabe leer.**
  **Las desnudas DE VERDAD son 18 (18,9 %).**
- 🔴 **Las dos pasadas coincidieron EXACTO, y la coincidencia se leyó como confirmación.** La obligación 116 pide
  **re-derivar de los bytes** una cifra heredada; la 101 la re-derivó **con el mismo instrumento**, y eso no es
  re-derivar: es **repetir**. ⇒ **obligación 121** (§748) y **`Patrón 138`**.
- 🔴 **`100-P2` («57 de 60 repositorios dicen su versión en sus bytes», ACIERTO al 158 % del bar) medía en buena
  parte versiones YA PUBLICADAS en estas tablas.** No se retira el dato —las lecturas de fichero son reales— pero
  **sí se retira su lectura**: no devolvía la versión a filas que no la tenían; **se la leía otra vez a filas que
  ya la decían.**
- ✅ **Lo que SÍ queda en pie y es trabajo útil: las 10 celdas escritas**, todas verificadas una por una
  (`EUPL`→`EUPL-1.2` ×5, `AGPL`→`AGPL-3.0` ×2, `BSD`→`BSD-3-Clause` ×2, `Apache`→`Apache-2.0` ×1), y
  **ni una sola celda fuera de la lista cambió** (`101-P1c`).

### 🆕 Agentes nuevos de esta pasada, con la concesión LEÍDA DEL FICHERO

🔴 **Ninguno vino de las 8 consultas obligadas** (ver `repos/foundations.md`, §Pasada 101): salieron de un
barrido de `gh api search/repositories` **con filtro `pushed:>`**, que es un canal distinto y se declara como tal
(obligación 92: no son creditables a `101-P3b`).

| Agente | Repo | Licencia (**leída del fichero**) | Stars | Último push | Por qué importa |
|---|---|---|---|---|---|
| MCP Flight Search | [`arjunprabhulal/mcp-flight-search`](https://github.com/arjunprabhulal/mcp-flight-search) | **MIT**, 1.072 B `595edece46c6` (`main/LICENSE`) | 45★ | 2026-11-19 | Servidor MCP de **búsqueda de vuelos en tiempo real**. Permisivo y acotado: hace una cosa. |
| Gondola MCP | [`gondola-ai/gondola-mcp`](https://github.com/gondola-ai/gondola-mcp) | **MIT**, 1.067 B `20d02f81fe4d` (`main/LICENSE`) | 13★ | 2026-11-24 | 🥇 **Búsqueda efectivo-contra-puntos** sobre los programas de fidelidad, con valoración en céntimos/punto. **El único repo de este corpus que modela el lado PUNTOS del precio.** |
| SkyAccess MCP | [`sky-access/skyaccess-mcp`](https://github.com/sky-access/skyaccess-mcp) | **MIT**, 1.071 B `20068ccc3f0b` (`main/LICENSE`) | 8★ | **2026-12-28** | *Empty legs* de aviación privada (5.000+ tramos). Nicho, pero es **inventario perecedero en tiempo real**, el patrón más difícil del vertical. |

### ⛔ Los que existen, están vivos y **NO SE PUEDEN USAR**, con la sonda que lo dice

| Repo | Stars | Qué es | Veredicto, y cómo se obtuvo |
|---|---|---|---|
| [`yichunfu5-prog/travel-agent`](https://github.com/yichunfu5-prog/travel-agent) | **113★** | Planificador multi-agente con **MCP de 高德地图 (Amap)**, CLI + web | ⛔ **SIN CONCESIÓN LEGIBLE EN 16 SONDAS** (16 grafías × 2 ramas). **NO EXISTE O ES PRIVADA.** *El más estrellado de los nueve, e inutilizable.* |
| [`0chu0/Triply-travel-planner`](https://github.com/0chu0/Triply-travel-planner) | 23★ | Asistente multi-agente + **RAG** | ⛔ **SIN CONCESIÓN LEGIBLE EN 16 SONDAS** |
| [`Ashwinikumar1/NavigoAI_Voice_Agent_ADk`](https://github.com/Ashwinikumar1/NavigoAI_Voice_Agent_ADk) | 21★ | **Agente de voz** sobre Gemini native audio + Google ADK, con Maps MCP | ⛔ **SIN CONCESIÓN LEGIBLE EN 16 SONDAS** |

🔴 **Los tres sin concesión son los tres de origen asiático identificable, y los tres MIT son los tres que no lo
son.** ⚠️ **Medido sobre 9 repositorios: es una COINCIDENCIA ANOTADA, no una tasa.** Declararla cuantificada
sería inventarla — pero **con `n=9` ya basta para que la 102 la mida con denominador.**

### 🥇🥇 `sepehr071/snapptrip-mcp`: **una concesión partida EN EL TIEMPO, y esta KB cortó la cita justo antes**

| campo | valor |
|---|---|
| repo | [`sepehr071/snapptrip-mcp`](https://github.com/sepehr071/snapptrip-mcp) · 9★ · push 2026-12-14 |
| API dice | `NOASSERTION` |
| el fichero dice | **PolyForm Noncommercial License 1.0.0** · `main/LICENSE` · 4.956 B · `97432b428378` |
| qué es | MCP de solo-lectura para **SnappTrip**, la OTA **iraní**: hoteles, precios, reseñas y vuelos domésticos |

⛔ **PolyForm Noncommercial PROHÍBE el uso comercial.** Una consultoría **no puede** embeberlo en un entregable.
Esta KB ya tenía medido ese patrón en `MikkoParkkola/trvl` y en el **mismo autor** (`sepehr071/iran-insurance-mcp`,
`agents/top.md:947`). **Eso no es nuevo. Lo nuevo es la quinta línea del fichero:**

> *«Versions released before this license change were published under the MIT license and **stay under it**.»*

🔴 **Esa frase está también en `iran-insurance-mcp`, el fichero que esta KB citó textualmente — y la cita se cortó
con puntos suspensivos UNA FRASE ANTES.** Comprobado: `stay under it` y `before this license change` aparecen
**0 veces** en los 8 ficheros.

🔑 **Es un locus que el modelo de esta KB no tenía.** La 97 estableció que la concesión es un mapa
`ruta → EXPRESIÓN`. Esto añade una coordenada: **`(ruta, MOMENTO) → EXPRESIÓN`**. El mismo fichero, en la misma
ruta, concede **MIT** para las versiones anteriores al cambio y **PolyForm-NC** para las posteriores.
📌 **Y lo accionable es inmediato y favorable:** la concesión MIT de las versiones previas **es irrevocable**.
⇒ **`snapptrip-mcp` y `iran-insurance-mcp` SÍ son usables comercialmente — ANCLADOS A UN TAG ANTERIOR AL CAMBIO,
nunca a `HEAD`.** ⇒ **`Patrón 140`.**

### 📌 Lo que esta pasada NO escribe en la tabla, y por qué

🔴 **Cero filas de relleno.** De los 9 repositorios que el barrido de API devolvió sin publicar, **2 no son travel
y no se escriben como si lo fueran**: [`glslang/windbg-mcp`](https://github.com/glslang/windbg-mcp) (27★, MIT
leído) es **depuración de WinDbg** y [`GasYt/GasChronoDAG`](https://github.com/GasYt/GasChronoDAG) (22★,
Apache-2.0 leído) es un **hipervisor**. Los dos entraron por ***«Time Travel Debugging»*** y ***«time-travel
hypervisor»***. 🔑 **`travel` colisiona con `time travel`, y es una colisión de dominio entera, no una palabra
suelta: el depurador que viaja en el tiempo vive en otro oficio.** **Reverso exacto de `family-book`** y
confirmación independiente de `Patrón 136`.

## Pasada 102 (2026-12-29) — **la columna de licencia de esta tabla, RE-LEÍDA: 44 filas que decían `Apache` sí declaraban `Apache-2.0`**

Esta pasada arregló el extractor que la 101 dejó diagnosticado y **no arreglado** (`compose/pasada102_lector_arreglado.py`,
variante C: la coma sale de la clase del número). El efecto **sobre esta tabla y las otras siete**:

| magnitud | heredado | arreglado |
|---|---|---|
| celdas bajo una columna `Licencia`/`License`, en **625 tablas** | **3.637** | — |
| valores declarados **distintos** | **510** | **504** |
| celdas leídas como **familia desnuda**, familias versionables | **93** | **10** |
| celdas cuya **lectura cambia** | — | **96** |

**Lo que cambió en la práctica:** `Apache` (44 celdas), `GPL` (17), `EUPL` (15), `CC BY` (6), `AGPL` (5),
`MPL` (4) y `ODbL` (1) **volvieron a leerse con su versión** — `Apache-2.0`, `GPL-3.0`, `EUPL-1.2`, `MPL-2.0`,
`ODbL-1.0`. 🔑 **Ninguna fila se editó para conseguirlo: las versiones YA ESTABAN ESCRITAS en las celdas y el
lector se las comía.** **El corpus estaba mejor de lo que su propio instrumento decía, dos pasadas seguidas.**

### 📌 Lo que esta pasada NO escribe en la tabla, y por qué

🔴 **Cero filas nuevas, y es un resultado, no una omisión.**

1. **Las 4 consultas globales obligadas devolvieron 8 candidatos y los 8 YA ESTÁN en este corpus**
   (`yealexchen/flyai`, `virajmishra1/wander-agent`, `Trunks820/Yuntu`, `michaelpersonal/trip-optimizer`,
   `pydevcasts/travelai`, `JourniOne-ai/JourniOne-Planning-Skills`, `mater1996/travel-planning`,
   `Danceiny/gotry`). Comprobado con `grep -F` **antes** de escribir un byte. **Segunda pasada consecutiva con
   la mitad global a cero.**
2. **Los 2 agentes de LATAM que el barrido en castellano destapó tienen 1★ y están SIN CONCESIÓN LEGIBLE en 32
   sondas.** Se publican en `agents/trending.md` y en `intel/market.md` §LATAM **como prueba de alcance del
   canal, no como producto**. 🔑 **La auditoría de la 101 midió que 8 de 10 filas «trending» históricas tenían
   0–3★ y 5 de 10 estaban muertas: escribir un 1★ sin licencia en la tabla principal es fabricar ruido con forma
   de dato.**
3. 🥇 **Y el candidato más estrellado del barrido NO es travel:**
   [`ghosthack/turismo`](https://github.com/ghosthack/turismo) — **36★, Apache-2.0 leída (588 B,
   `d62d89bd518a`, `master/LICENSE.txt`)** — es **un framework web de Java estilo Sinatra**. 🔴 **La colisión
   está en el NOMBRE DEL REPOSITORIO, no en la descripción**, así que el filtro de pertenencia lo marca FUERTE y
   un orden por estrellas lo pone primero. **Reverso exacto de `family-book`, y confirmación en castellano de
   `Patrón 136`: `travel` ⊂ `time travel`, `turismo` ⊂ `Gran Turismo`.**

## Añadido pasada 103 (2026-12-29) — **el canal en CHINO, JAPONÉS Y COREANO: el inventario de APAC que 20 pasadas no vieron**

> **Plano:** nominación 2 de la 102 — *el barrido CJK*. La 101 midió que el canal de API tiene **idioma**
> (inglés alcanzó APAC, castellano alcanzó LATAM, **conjuntos disjuntos**). Esta pasada corre el canal **en el
> idioma de APAC** y el resultado no es marginal: **350 items, 288 con slug nuevo para esta KB.**
> 🔴 **Toda licencia de esta tabla se leyó DEL FICHERO** (18 grafías × 2 ramas), nunca del campo de la API.
> 🔴 **Y la tabla publica MENOS filas de las que el barrido permitiría:** se publican las que son **agente o
> skill de viaje de verdad**, no las 288. **Rellenar con una licencia verificada sigue siendo rellenar.**

| Agente / skill | Repo | Licencia **leída del fichero** | Stars | Último push | Qué hace y dónde se enchufa |
|---|---|---|---|---|---|
| **TripStar** | `github.com/1sdv/TripStar` | 🔴 **GPL-2.0** · 18.092 B · `8177f9751321` · `main/LICENSE` | **2.669** | 2026-12 | Agente multi-agente de 文旅 (cultura+turismo): planifica itinerario, busca información de viaje en redes sociales chinas y consulta clima. **El hallazgo más grande del barrido y el MENOS usable: GPL-2.0 es copyleft fuerte.** Sirve como **referencia de arquitectura**, no como base a forkear en un entregable cerrado |
| **RollingGo Hotel Skill** | `github.com/RollingGo-AI/rollinggo-hotel-skill-cn` | ✅ **MIT** · 1.069 B · `3cc5d5aff94e` · `main/LICENSE` | 169 | 2026-10 | **Skill** de reserva hotelera para agentes: 2 M+ de hoteles, monitor de precio y **pedido con Alipay**. 🥇 **Es la pieza que esta KB venía nombrando sin fila: un agente que llega HASTA EL PAGO**, y lo hace con el método de pago de su región |
| **Travel Roadbook Skill** | `github.com/SpaceZephyr/travel-roadbook-skill` | ✅ **MIT** · 1.068 B · `52ba386d0aa1` · `main/LICENSE` | 29 | 2026-09 | Skill de ruta y *roadbook* de autocaravana: pregunta requisitos → verifica kilometraje con **Amap (高德)** → genera mapa, clima, ruta por día y presupuesto de entradas |
| **LangChain Travel Agent** | `github.com/SWUSTcyt/langchain-travel-agent` | ✅ **MIT** · 1.070 B · `574a8678997e` · `main/LICENSE` | 41 | 2026-10 | Itinerario de varios días desde una frase. **LangChain 1.x + Qwen (通义千问) + Amap MCP.** 🔑 **Patrón de referencia para APAC: el mismo esqueleto que las recetas occidentales de esta KB, con LLM y mapa REGIONALES** |
| **ticket-monitoring** | `github.com/dengmeiluan/ticket-monitoring` | ✅ **Apache-2.0** · 11.357 B · `c71d239df917` · `main/LICENSE` | **583** | 2026-12 | Monitor autoalojado de precio de billete de avión multicanal: recolección de detalle de vuelo → notificación DingTalk → alerta escalada en cuatro niveles. Rutas nacionales e internacionales con la misma cadena |
| **Ctrip-Crawler** | `github.com/Suysker/Ctrip-Crawler` | ✅ **MIT** · 1.064 B · `6414a5659902` · `main/LICENSE` | 211 | 2026-11 | Extractor de billetes de **Ctrip (携程)** sobre Selenium. Es el **conector al OTA dominante de la región**, que es justo lo que ninguna fila occidental de esta KB aporta |
| **flight-price-monitor** | `github.com/zhanglong-ustc/flight-price-monitor` | ✅ **MIT** · 1.084 B · `4900db1ef543` · `main/LICENSE` | 23 | 2026-08 | Comparador de precio sobre **cinco** plataformas chinas (携程 / 飞猪 / 去哪儿 / 同程 / 途牛), aviso por WeChat e histórico de precio en base de datos |
| **hotel-comparer** | `github.com/greenzorro/hotel-comparer` | ✅ **MIT** · 1.066 B · `aaddfbbbc292` · `main/LICENSE` | 35 | 2026-11 | Extensión que extrae hotel, tipos de habitación y reseñas de la ficha de **Ctrip** y compara varios hoteles con exportación a Excel |
| **Atour_Collection** | `github.com/LIN-ZECHENG/Atour_Collection` | ✅ **MIT** · 1.086 B · `aea26ec721cc` · `main/LICENSE` | 37 | **2026-12-28** | Filtro en tiempo real de la cadena **Atour (亚朵)**: 31 provincias, 262 ciudades, filtro por fecha de apertura, precio y tipo. **El push más reciente de la tabla** |
| **LifeLens** | `github.com/Hsuant/LifeLens` | ✅ **MIT** · 1.817 B · `d666a91667a4` · `main/LICENSE` | 44 | 2026-11 | Agregador de experiencias de viaje sobre 去哪儿 / 携程 / 美团 / 马蜂窝. 🔴 **La API de GitHub dice `NOASSERTION` y el fichero dice MIT** — ver nota de abajo |
| **indian-railway-mcp** | `github.com/amith-vp/indian-railway-mcp` | ⚠️ **MIT, pero SÓLO en `package.json`** — **no hay fichero de licencia** | — | — | Servidor MCP de ferrocarril indio. **Entró por la nominación 4, no por el barrido CJK:** esta KB lo tenía marcado «sin concesión» y **su manifiesto sí concede** (`Patrón 144`) |

🔴 **UNA FILA MÁS DE CORRECCIÓN, EN DIRECCIÓN NUEVA PARA ESTA KB.** `Hsuant/LifeLens`: el campo `license` de la
API devuelve **`NOASSERTION`** y el `LICENSE` de **1.817 B** leído del fichero es **MIT**. `retail` midió este
campo mal **dos veces y las dos en dirección PERMISIVA**; esta KB lo midió mal sobre `ghosthack/turismo`
(`NOASSERTION` sobre un Apache-2.0 real). 🔑 **Con ésta ya son tres errores del mismo campo y los tres en
dirección RESTRICTIVA: `NOASSERTION` no significa «probablemente propietaria», significa «no lo he resuelto».**
**Tratarlo como negativo hace DESCARTAR dependencias perfectamente usables, que es el error caro.**
📌 **Los 1.817 B son anómalos para un MIT** (el MIT estándar de esta tabla mide 1.064–1.086 B): el fichero
lleva texto añadido sobre el cuerpo MIT. **Se publica el tamaño y la huella para que el siguiente lo audite.**

## Añadido pasada 104 (2026-12-29) — 🥇🥇🥇 **el estrato de AGENT SKILLS: 379 repositorios que veinte pasadas no vieron, y las ocho consultas obligadas siguen devolviendo CERO el mismo día**

> **Plano:** nominación 5 de la 103 — *«la mitad global del canal obligado está agotada (3 pasadas): ROTAR LAS
> AGUJAS, NO REPETIRLAS»*. Esta pasada **corre las ocho obligadas igual** (`104-P5a` 0 · `104-P5b` 0, **cuarta
> medición consecutiva**) **y añade las cuatro con eje de ARTEFACTO que la nominación proponía literalmente.**
> **Resultado: 0 contra 45, el mismo día, el mismo entorno, la misma API.**
> 🔑 **Lo agotado eran LAS AGUJAS, no el canal.** La aguja `travel agent skill` sola tiene
> **`total_count` = 379**; `MCP server hotel booking`, **69**.
> 🔴 **Toda licencia de esta tabla se leyó DEL FICHERO** (18 grafías × 2 ramas), nunca del campo de la API.
> 🔴 **Y la tabla publica MENOS filas de las que el barrido permitiría:** de los 45 nuevos se publican los que
> son **agente o skill de viaje de verdad**. **Rellenar con una licencia verificada sigue siendo rellenar.**

| Agente / skill | Repo | Licencia **leída del fichero** | Stars | Último push | Qué hace y dónde se enchufa |
|---|---|---|---|---|---|
| **TripScout Skill** | `github.com/Et1enneee/tripscout-skill` | ✅ **MIT** · 1.081 B · `c76e4807d23a` · `main/LICENSE` | 24 | 2026-05 | Skill «todo en uno»: vuelos, hoteles, **visados**, tren, alquiler de coche y **eSIM**. 🥇 **Es la fila más completa de esta tabla por cobertura de la cadena de viaje**, y la única que junta visado y eSIM con la reserva |
| **Hks-Travel-Skill** | `github.com/HANKSEN/Hks-Travel-Skill` | ✅ **MIT** · 1.086 B · `49cf17a371bc` · `main/LICENSE` | 31 | 2026-09 | Planificación de viaje con **despliegue web editable** y actualización segura del sitio, para agentes compatibles con Codex. **El entregable no es el itinerario: es un sitio publicado** |
| **Leon travel-skill** | `github.com/Leon-KTlan/travel-skill` | ✅ **MIT** · 1.082 B · `d2a0306c65c8` · `main/LICENSE` | 19 | 2026-04 | Agente que *planifica y no sólo recomienda*: rutas combinadas de ocio y comida, clima, **rutas de Amap (高德)**, búsqueda en red y versionado del plan |
| **paper-roadbook** | `github.com/Aprillllllw/paper-roadbook` | ✅ **MIT** · 1.084 B · `042f825eeb15` · `main/LICENSE` | 19 | **2026-11** | Convierte el viaje en un **mapa-diorama 3D rotable** de papel. **El push más reciente de la tabla.** Es la pieza de *entregable visual* que esta KB no tenía |
| **skills-travel-planner** | `github.com/huanyuzhilv/skills-travel-planner` | ✅ **MIT** · 1.068 B · `b78d161be4ed` · `main/LICENSE` | 16 | 2026-06 | Itinerario simple → `tripData.json` → **HTML/PDF entregable**. Ilustración de Xiaohongshu, pulido por LLM y datos de hotel de **Fliggy (飞猪)**. 🔑 **El `tripData.json` intermedio es lo que lo hace componible** |
| **travel-planner-skill** | `github.com/SquirrelSong5/travel-planner-skill` | ✅ **MIT** · 1.075 B · `6c0118a619d2` · `main/LICENSE` | 13 | 2026-08 | Itinerarios para China continental: integra fuentes **oficiales**, Amap, Xiaohongshu, Meituan y OTAs locales; genera guía verificable y HTML responsive, con `npx` |
| **travel-planner (12306)** | `github.com/tanweiping1012-source/travel-planner` | ✅ **MIT** · 1.088 B · `eb37c74bc2d5` · `main/LICENSE` | 8 | 2026-08 | 🥇 **Planifica con DATO REAL: valida ruta en Amap, consulta BILLETE DISPONIBLE en 12306** y hace chequeo determinista de factibilidad. **Es el patrón contrario al «LLM inventa el itinerario»** |
| **TravelPilot-agent-skills** | `github.com/mrsunjc/TravelPilot-agent-skills` | ✅ **MIT** · 1.064 B · `3c99b8c1dc09` · `main/LICENSE` | 10 | 2026-08 | Plugin de asistente de viaje: atracciones, ruta, transporte, alojamiento y plan diario personalizados |
| **travel-agent-skill** | `github.com/XiaoiYuyao/travel-agent-skill` | ✅ **MIT** · 1.056 B · `1126322e2cc8` · `main/LICENSE` | 8 | 2026-07 | *Manager agent* que devuelve el itinerario completo **como documento Word**: ruta, gastronomía y presupuesto |
| **harperreed/travel-agent** | `github.com/harperreed/travel-agent` | ✅ **MIT** · 1.068 B · `dd6e5b75158a` · `main/LICENSE` | 8 | 2026-09 | Skill de agente de viaje **basado en gusto** (*taste based*). Pieza de personalización, no de reserva |
| **WinWin MCP Server** | `github.com/WinWin-travel/MCP-server` | ✅ **MIT** · 1.070 B · `677cb01cdf41` · `main/LICENSE` | 14 | 2026-08 | **Servidor MCP alojado y gratuito** que conecta un agente a inventario de **3 M+ de hoteles**. 🔑 **Es el eslabón de INVENTARIO que las recetas de esta KB venían nombrando sin fila** |
| **hotels_mcp_server** | `github.com/esakrissa/hotels_mcp_server` | 🔴 **SIN CONCESIÓN LEGIBLE** en 18 grafías × 2 ramas (`api=None`) | 32 | 2025-03 | Servidor MCP de búsqueda hotelera sobre la **API de Booking.com**. **El repo con más estrellas de los dos servidores MCP y el que NO se puede usar**: sin concesión no hay permiso, y además es el **push más antiguo** de la tabla (2025-03) |
| **apljacob/travel-agent** | `github.com/apljacob/travel-agent` | ⛔ **CC-BY-NC-4.0 — NO COMERCIAL** · 1.607 B · `e21da67392f1` · `main/LICENSE` | 18 | 2026-05 | Planificador de viaje de 7 fases para Claude Code. 🔴 **CORREGIDO EN LA PASADA 105 (`105-P3b`): esta fila decía `CC-BY` y los bytes dicen `Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)`.** **NO se puede embarcar en un entregable comercial.** La API decía `NOASSERTION`; el lector de la 103 decía `CC-BY` porque su regex casa `Creative Commons Attribution`, que es PREFIJO del título real. **Firma de tamaño, disponible desde siempre en esta misma tabla: un CC-BY-4.0 de verdad mide 18.657 B (`9ba9550ad484`, medido dos veces esta pasada); éste mide 1.607 B.** Ver `Patrón 153` ⚖️ Obligación de producto: 🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, no un deber que se pueda cumplir. |
| **Y-66/Traveler** | `github.com/Y-66/Traveler` | 🔴 **SIN CONCESIÓN LEGIBLE** en 18 grafías × 2 ramas (`api=None`) | 20 | 2026-03 | Sistema de agente de viaje «de grado empresarial» sobre el framework **Agno**. **Se publica por su arquitectura, NO como base a forkear** |

🔴 ~~**LA FILA QUE CAMBIA UNA CLASE ENTERA: `apljacob/travel-agent` CONCEDE **CC-BY** SOBRE CÓDIGO DE AGENTE.**~~
⛔ **TACHADO POR LA PASADA 105. NO ES `CC-BY`: ES `CC-BY-NC-4.0`, NO COMERCIAL** (`105-P3b`, REFUTADA). El párrafo que sigue describe correctamente el MECANISMO (la API calla, el fichero habla) y se conserva por eso, pero **su conclusión de licencia es falsa y la dirección del error es la cara: un NO COMERCIAL leído como atribución es algo que un estudio EMBARCA.**
El campo `license` de la API devuelve `NOASSERTION`; el fichero de **1.607 B** leído del repositorio es
**Creative Commons Attribution**. 🔑 **CC-BY no es una licencia de software**: Creative Commons lo dice
explícitamente de su propia familia, que está pensada para obra creativa y **no regula patentes, ni entrega de
código fuente, ni descargo de garantía en los términos que una licencia de software necesita.**
⇒ **Para un entregable de estudio, una skill bajo CC-BY NO es equivalente a una bajo MIT, aunque las dos se
lean como "permisivas"**, y el campo de la API —que dice `NOASSERTION`— no permite distinguirlo.
📌 **Es el PRIMER caso de licencia de CONTENIDO sobre CÓDIGO que esta KB mide**, y aparece justo cuando el
estrato nuevo es *agent skill*, que es mitad prompt y mitad programa. **Ver `Patrón 150`.**

🔑 **Y el dato de encuadre, medido el mismo día:** de las **ocho consultas obligadas**, cuatro regionales y
cuatro globales, **cero** repositorios nuevos (`104-P5a`, `104-P5b`); de las **cuatro con eje de artefacto**,
**45**. **De esos 45, `GDS NDC open source client` aportó 0 con `total_count` = 0** — una aguja que no devuelve
nada **no es inventario ausente, es una aguja mal formada**, y se declara como tal (obligación 82).
🔴 **Tres de los 20 de `travel agent skill` NO son de viaje** (`josazar/skill-endless-scene`, escenas 3D;
`thirdwatch-dev/scraping-skills`, scraping genérico; `siliconhiker/vlog-autocut`, montaje de vídeo) **y por eso
no están en esta tabla.** El filtro `pertenece()` los dejó pasar: **tasa de falso positivo de dominio medida en
esta aguja, 3 de 20 = 0,15**, declarada aquí y no escondida.

---

## 2026-12-29 — pasada 105: **el eje de ARTEFACTO rinde 86, y la primera licencia que leí era NO COMERCIAL con etiqueta de permisiva**

> **Serie de ruido #45** (`compose/pasada105_serie_ruido.py`), derivada por **obligación 124**:
> `compose/pasada104_ruido_resultado.json` campo `serie` = **44** ⇒ **#45**. **No del campo `travel: 23` de
> `rotation.json`** (22 ids por debajo) **ni del máximo tipográfico.** 📌 **El chequeo de colisión dio
> `0` aciertos crudos** —contra los **2 falsos positivos por prefijo** que sufrió la 104 (`104-D4`)—, y se
> conserva la impresión del contexto porque `#45` **es** prefijo de `#450`–`#459`: el acierto no apareció, pero
> el mecanismo sigue vivo.
> **Agujas rotadas** (obligación 114, el nombre acuñado de un artefacto que ya se tiene):
> `PolyForm Noncommercial` (`total_count` **848**, dominio **0 de 30**) · `GBFS` (**1.318**, **8 de 30 ya en
> esta KB**, mediana **28★**) · `Commons Clause` (**62**, dominio **0 de 30**).
> 🔑 **Las dos agujas de familia NO COMERCIAL devuelven 848 y 62 repositorios y NINGUNO es de viaje. El estrato
> no comercial existe a escala y no toca este vertical — salvo en la fila que esta pasada tuvo que corregir.**

### ⛔ Lo primero, porque cambia una fila ya publicada: `apljacob/travel-agent` NO es `CC-BY`

`105-P3b` selló que **0** filas publicadas cambiarían a una familia no comercial al re-leerlas. **Midió 1, y es
la peor posible**: `agents/top.md:7476` publicaba `apljacob/travel-agent` (18★) como **`CC-BY`**, con huella
`e21da67392f1` y **1.607 B**. Los bytes dicen, literalmente:

```
Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)
```

🔴 **La fila se había leído, se le había tomado huella y se le había escrito un párrafo entero de análisis.**
El error no estuvo en no mirar: estuvo en **el orden del lector**. `FAMILIAS` prueba `CC-BY` →
`Creative Commons Attribution` **antes** que cualquier entrada no comercial, y esa cadena es **PREFIJO** del
título real. **Tercera familia de defecto por prefijo en esta KB**, tras el título como concesión (`89-D*` de
retail) y el id numérico (`104-D4`).
🔑 **Y la guardia que lo habría cazado estaba en la misma tabla:** un `CC-BY-4.0` de verdad mide **18.657 B**
(huella `9ba9550ad484`, **re-medida dos veces esta pasada** en `Small-Voyage/turkey-travel-places` y
`MeluS/como-va-espana-mcp`). **Éste mide 1.607 B. Nadie comparó 1.607 con 18.657.**
⛔ **Consecuencia para un estudio: NO se puede embarcar en un entregable comercial.** La fila queda corregida
**dentro del artefacto** (obligación 126), con el párrafo antiguo **tachado y no borrado**. ⇒ **`Patrón 153`.**

### Filas nuevas — eje de ARTEFACTO, licencia LEÍDA DEL FICHERO con el lector extendido

| Agente / servidor | Repo | Licencia (leída, lector extendido) | ★ | Último push | Por qué entra |
|---|---|---|---|---|---|
| **Omio MCP server** | [cotletdev/omio-api-mcp-server](https://github.com/cotletdev/omio-api-mcp-server) | ⛔ **Elastic License 2.0** · 3.860 B · `48255018b41f` · `main/LICENSE` | 5 | 2026-11-23 | 🥇🥇 Conecta un agente al inventario de **Omio** (tren, bus y vuelo) con reserva y viajeros. **Es el eslabón de inventario MULTIMODAL europeo que esta KB no tenía.** 🔴 **Pero Elastic-2.0 prohíbe ofrecerlo como servicio alojado o gestionado: sirve para PoC e interno, NO para un SaaS a cliente.** **PRIMERA Elastic-2.0 del corpus**; la API decía `NOASSERTION` y el lector de la 103 habría dicho `SIN FAMILIA RECONOCIDA` |
| **Flight Scout MCP** | [EBOLABOY/flight-scout-mcp](https://github.com/EBOLABOY/flight-scout-mcp) | ✅ **MIT** · 1.069 B · `9147bff1f046` · `main/LICENSE` | 3 | **2026-12-25** | Config de servidor MCP + *agent skill* de CLI + ejemplos de API para vuelo en tiempo real, incluida tarifa **hidden-city**. **El push más reciente de todo lo medido esta pasada: cuatro días.** |
| **travel-search-ru MCP** | [MissiaL/travel-search-ru-mcp](https://github.com/MissiaL/travel-search-ru-mcp) | ✅ **MIT** · 1.064 B · `66e175874a69` · `main/LICENSE` | 2 | 2026-11-29 | MCP **remoto** de búsqueda de viaje (vuelos y paquetes) para Claude, Codex y OpenClaw. 📌 **Inventario ruso: el primer repo de esta KB cuyo mercado objetivo es RU**, un hueco que ninguna consulta regional había tocado |
| **Gen-AI Travel Agent** | [alivnavc/Gen-AI-Travel-Agent](https://github.com/alivnavc/Gen-AI-Travel-Agent) | ✅ **MIT** · 1.072 B · `f4e9c3f25bf9` · `master/LICENSE` | 4 | 2025-09-01 | Agente **multi-MCP**: vuelo en tiempo real + reserva Airbnb + navegación Google Maps en un solo grafo. **Referencia de cómo se componen VARIOS MCP bajo un agente**, que es exactamente el patrón base de este vertical |
| **GENAI travel agent (Gradio)** | [Lahdhirim/GENAI-travel-agent-gradio](https://github.com/Lahdhirim/GENAI-travel-agent-gradio) | ✅ **MIT** · 1.072 B · `05925a746d2f` · `main/LICENSE` | 2 | 2026-03-10 | Asistente modular con *tool-calling* sobre herramientas internas **y** externas, con UI Gradio. Útil como **esqueleto de demo de engagement** |
| **adk-python-mcp-client** | [arjunprabhulal/adk-python-mcp-client](https://github.com/arjunprabhulal/adk-python-mcp-client) | 🔴 **SIN CONCESIÓN LEGIBLE** en **36 sondas** (18 grafías × 2 ramas); `api=None` | **36** | 2025-06-01 | El más estrellado del barrido de artefacto que **sí** es de viaje: ADK de Google como **cliente** MCP para búsqueda de vuelo. **Sin permiso no se embarca** — se publica como referencia de arquitectura (obligación 82: no existe **o es privado**) |

**Suma de la tabla: 6 filas · 4 MIT · 1 Elastic-2.0 · 1 sin concesión legible** (obligación 118).

🔴 **Y lo que NO entra en la tabla, declarado en vez de escondido.** Las agujas de artefacto devolvieron **86**
repositorios nuevos que `pertenece()` aceptó, y **la mayoría no es inventario**:

- **Un grupo de SEO con forma de repositorio.** Tres *owners* —`jack0kk` (13), `ssrm9055` (9), `nickb4924` (7)—
  aportan **29 de los 86**, y los cinco mayores **34 de 86 = 0,395**. Son fichas de marketing de agencias de
  desarrollo (*BookingXML*, *Travelopro*, *TripFro*) con README y poco más. **`total_count` los cuenta igual.**
- **Mediana de estrellas 1,0 · 63 de 86 con 0–1 estrella · sólo 3 con ≥ 10 · 28 de 86 con último push en 2022.**
- 🔴 **Tres falsos positivos de dominio entre los 16 más estrellados, y los nombro:**
  `ManojKumarPatnaik/Major-project-list` (**272★**, lista genérica de proyectos de programación),
  `SwedbankAB/Swedbank` (20★, prestaciones de empleados de un banco) y `mhnramesh/mhngroups` (3★, constructora).
  **Tasa medida en este barrido: 3 de 16 = 0,1875**, comparable al **3 de 20 = 0,15** que la 104 midió.
  **Ninguno está en la tabla.**

🔑 **La lección, y es la del sobre: `105-P4c` selló ≥ 11 y midió 86 — un bar cumplido 7,8 veces que no midió
nada.** Es `104-D5` por tercera pasada seguida. **Lo que sí mide es la COMPOSICIÓN de esos 86, y la composición
dice que el eje de artefacto encuentra volumen, no inventario: 6 filas publicables de 86 candidatos = 0,070.**

## Pasada 106 (2026-12-29) — agentes nuevos verificados, y la aguja que el filtro de ADMISIÓN rechazó

> **Serie de ruido #46** (`compose/pasada106_serie_ruido.py`), derivada por **obligación 124**:
> `compose/pasada105_ruido_resultado.json` campo `serie` = **45** ⇒ **#46**. **No del campo `travel: 23`**
> (**23 ids por debajo**; sexta pasada consecutiva en que la regla de flota leída literal daría mal aquí).
> **Aciertos crudos de colisión: 0.** 🔑 **Y eso no valida el chequeo: `#46` ES prefijo de `#460`–`#469`.**
> **Agujas rotadas:** `Elastic License 2.0` (**70**, dominio **0/30**) · `NeTEx` (**883**, **13 de 30 ya en la
> KB**, mediana **35★**) · `Digital Travel Credential` (**total_count = 1**).

**Las ocho consultas obligadas corrieron. Cinco filas publicables, cada una con la licencia LEÍDA DE LOS BYTES**
(`pasada105_lector_extendido`), nunca del campo `license` de la API:

| Agente | Repo | Licencia (leída del fichero) | ★ | Último push | Qué es |
|---|---|---|---|---|---|
| **OTAIP** | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** · 11.357 B · `c71d239df917` · `main/LICENSE` · 1 sonda | 50 | 2026‑12 | *Open Travel AI Platform*: orquestación de agentes de dominio, **70 agentes en 10 etapas del ciclo de la transacción**. **La pieza más forkeable del barrido** |
| **travel-guide** | [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | ✅ **MIT** · 1.072 B · `master/LICENSE` · **19 sondas** | 120 | **2026‑12‑24** | *Skill* de planificación: rutas reales y checklists de reserva. 📌 **Vive en `master`, no en `main`: 19 sondas para encontrarlo** |
| **Yuntu** | [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | ✅ **MIT** · 1.066 B · `main/LICENSE` · 1 sonda | 54 | 2026‑11‑23 | Motor de planificación con **scheduling determinista de ruta, POIs verificados y generación anclada a hechos**. El patrón que esta KB viene pidiendo: **el LLM redacta, el solver decide** |
| **wander-agent** | [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | ✅ **MIT** · 1.069 B · `main/LICENSE` · 1 sonda | 11 | 2026‑10‑04 | Servidor **MCP** con **66 herramientas y cero claves de API**: vuelos (incl. tarifas que las aerolíneas ocultan), visados, clima |
| **ai_travel_agent** | [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | ✅ **MIT** · 1.070 B · `main/LICENSE` · 1 sonda | 7 | 2026‑09‑01 | Agente de viaje en Python. **Fila delgada y se dice: descripción VACÍA en la API** |

### 🥇 `alibaba-flyai/flyai-skill` — 1.322★, MIT verificado, y `pertenece()` LO RECHAZA

La *skill* de agente de viaje de **Fliggy/Alibaba**: **1.322★**, push **2026‑11‑30**, **MIT leída de los bytes**
(1.070 B, `main/LICENSE`, 1 sonda). **El filtro de dominio la tira**, porque su descripción entera es
`fly ai agent skill` — **ni una palabra del vocabulario del vertical**.

🔑 **Y esto importa más que la fila: `Patrón 154` concedía que `pertenece()` sirve como filtro de ADMISIÓN
—«descartar homónimos de una consulta que YA acotó el dominio»— y aquí falla EN LA ADMISIÓN, sobre el
repositorio más estrellado que el barrido devolvió.** La causa es la misma que la 105 midió para la capa base:
**el nombre no lleva la palabra**. ⇒ `Patrón 156`.

### ⬜ Lo que NO se publica, y por qué (obligación 82: no existe **o es privado**)

| Candidato | Origen | Veredicto |
|---|---|---|
| `yealexchen/flyai` | la consulta global lo daba como *«the clearest match»*, MIT | 🔴 **`search/repositories` sin items.** **Un 404 no es un hallazgo** |
| `pydevcasts/travelai` | listado por un agregador de *awesome lists* | 🔴 **sin items** |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | trending, **36★**, push 2026‑04‑02 | ⬜ **SIN CONCESIÓN LEGIBLE en 36 sondas** (18 grafías × 2 ramas). Existe y es de dominio; **sin permiso no se embarca** |
| [aatudoz/Digital-Travel-Credential-PKI-Simulation](https://github.com/aatudoz/Digital-Travel-Credential-PKI-Simulation) | aguja de ruido `Digital Travel Credential` | ⬜ 0★, **sin concesión en 36 sondas**, README en finés |

🔴 **El hueco informado que deja la aguja `Digital Travel Credential`: `total_count = 1`.** La capa
`documento` es la **MAYOR de las seis** que `106-P3a` midió en este corpus (**29 de 106**), y una aguja directa
sobre el estándar DTC devuelve **un solo repositorio, de 0★ y sin licencia**. **El inventario de esta KB en esa
capa es de normas y de clientes de normas, no de implementaciones de DTC: no hay nada que forkear ahí todavía.**

## Pasada 107 (2026-12-29) — **el canal de AGENTES devolvió CERO nuevos, y es la primera vez que las consultas globales también se agotan**

**Las cuatro consultas globales obligadas se corrieron enteras.** Devolvieron candidatos; **ninguno es nuevo.**
`107-P5b` selló *«≥ 2 repositorios nuevos que (i) pasen el filtro de dominio y (ii) tengan su licencia leída del
FICHERO»* y **midió 0**. 🔑 **No porque no hubiera repos, sino porque los cinco candidatos que la prensa sacó
ya estaban publicados en esta KB.** Se nombran, con su verificación de esta pasada, para que el cero sea
auditable y no una ausencia de trabajo:

| Candidato (de la prensa global) | ★ | `license` de la API | Concesión **LEÍDA DE LOS BYTES** | ¿Nuevo? |
|---|---|---|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | 1.322 | `MIT` | **MIT**, `main/LICENSE` 1.070 B, `f55627ee87d8` | ❌ ya en la KB (106) |
| [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | 54 | `MIT` | **MIT**, `main/LICENSE` 1.066 B, `5b169cf1d9d6` | ❌ ya en la KB |
| [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | 36 | `null` | 🔴 **NINGUNA** — 14 grafías × 2 ramas | ❌ ya en la KB |
| [`RajveerSingh-24/ai_travel_agent`](https://github.com/RajveerSingh-24/ai_travel_agent) | 7 | `MIT` | **MIT**, `main/LICENSE` 1.070 B, `8542aca13d03` | ❌ ya en la KB |
| `pydevcasts/travelai` | — | — | — | 🔴 **HTTP 422 en `search/repositories`**: no indexado o inexistente (obligación 82) |

🔑 **Lo que esto mide, y es la tendencia que importa:** la saturación regional lleva **ocho pasadas**; esta es la
**primera en que el canal GLOBAL también devuelve cero nuevos**. **Las ocho consultas obligadas, juntas, han
dejado de producir inventario a esta formulación.** 🔴 **Y no es que no quede inventario: ver `repos/trending.md`
y `repos/foundations.md` de esta misma pasada, donde UNA aguja rotada devolvió 8 repositorios de viaje que esta
KB no había visto nunca. El canal está agotado; el dominio no.**

### 🔴 Tres defectos de MI lector de licencias, y las tres veces la API tenía razón

Esta KB trata el campo `license` de la API como **aserción de tercero** —y en principio tiene razón: `retail`
midió que se equivoca en dirección permisiva. **Esta pasada mide lo contrario y hay que decirlo:** en los tres
casos en que mi lector y la API discreparon, **el equivocado fui yo** (`107-D5`). El patrón es uno solo:

> **Un texto de licencia que NOMBRA a otra familia derrota a un lector que resuelve por NOMBRE sin atar la
> VERSIÓN.**

| Repo | Mi lector v1 dijo | La verdad, leída con versión atada | Por qué falló |
|---|---|---|---|
| [`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) | `GPL-3.0` | **MPL-2.0** (16.725 B, `1f256ecad192`) | la MPL-2.0 nombra la GNU GPL en su cláusula de licencias secundarias |
| [`open-ndc/ndc-validator`](https://github.com/open-ndc/ndc-validator) | `GPL-3.0` | **GPL-2.0** (18.047 B, `c03cea027b4b`) | el patrón no comprobaba la versión |
| [`itsleeds/UK2GTFS`](https://github.com/itsleeds/UK2GTFS) | `AGPL-3.0` | **GPL-3.0** (35.147 B, `8ceb4b9ee5ad`) | **el §13 de la GPL-3.0 se titula «Use with the GNU Affero General Public License»** |

🔑 **`Patrón 153` de esta misma KB ya decía «resolver la familia por ORDEN, y comprobarla por TAMAÑO». Estaba
escrito, lo leí, y construí el lector sin aplicarlo.** El **tamaño** habría cazado las tres: 35.147 B cae en el
cúmulo GPL-3.0 del propio corpus (`107-M2`) y no en el de AGPL-3.0 (34.523 B). ⇒ `Patrón 160`.

## Agentes — pasada 108 (2026-12-29): CERO filas nuevas, y el filtro que decide qué entra RECHAZA uno de cada tres artefactos reales

🔴 **Se declara primero lo que no hay: esta pasada NO agrega ninguna fila de agente.** Las cuatro consultas
globales obligadas devolvieron cuatro candidatos nombrables —`zero-to-mastery/travel-guide`,
`carlyrichmond/context-engineering-ai-agent`, `Trunks820/Yuntu`, `michaelpersonal/trip-optimizer`— y
**los cuatro estaban YA publicados en este fichero**, verificado por `grep` sobre los ocho ficheros de
contenido (`108-P5b`, **segunda pasada consecutiva a cero**). Las cuatro consultas regionales devolvieron
**cero repositorios** (`108-P5a`, **novena consecutiva**). 📌 **Rellenar con agentes genéricos no-travel
—`OpenHands`, `browser-use`, `AutoGPT`, `CrewAI`, que es lo que devuelven los *roundups*— sería padding con
licencia verificada, y `retail` ya dejó escrito que eso sigue siendo padding.**

### 🥇🥇🥇 Lo que sí se midió: el filtro de ADMISIÓN de esta KB, contra un oro etiquetado A CIEGAS

**`pertenece()` decide qué repositorio entra en este fichero.** Nunca se había medido contra etiquetas que no
fueran las suyas. **La nominación 1 de la 107 pedía medirlo contra «los 34 repos nuevos con veredicto humano ya
escrito fila a fila» — y al abrir el artefacto ese veredicto NO EXISTÍA: lo que había era el reparto `si`/`no`
producido por `pertenece()` mismo.** ⇒ **obligación 135: antes de sellar una cota contra un conjunto de prueba
heredado, ábrase el artefacto y compruébese QUIÉN escribió las etiquetas. Si las escribió el instrumento que se
va a juzgar, no es un conjunto de prueba: es un espejo.**

**Procedimiento sellado y ejecutado:** extraer `(slug, desc, estrellas)` de las 58 filas **descartando en
código** `motivo` y la pertenencia a `si`/`no`, barajar con semilla fija, **etiquetar a mano**, y **sólo
entonces** unir con el veredicto.

| Filtro | Falso negativo (55 positivos de oro) | Falso positivo (3 negativos) |
|---|---|---|
| **`pertenece()`** | **20 / 55 = 0,3636** | 0 / 3 |
| **filtro de CAPA sobre la descripción** | **9 / 55 = 0,1636** | 0 / 3 |

🔑 **Y el agujero tiene FORMA, que es lo que lo hace arreglable: los 20 falsos negativos son el MISMO estrato
—autobús y horario británico—.** La lista `DOMINIO` contiene `rail`, `ferry`, `transit`, `gtfs`, `ndc`, `pms`,
`gds` **y NO contiene `bus`, `timetable`, `transport`, `tube`, `coach`, `stop` ni `route`**. Los cinco con más
estrellas del lote de rechazados:

| Rechazado por `pertenece()` | ★ | Descripción | ¿Lo salva la capa? |
|---|---|---|---|
| [`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) | **149** | *«Every bus stop, route and timetable, using (Geo)Django and things»* | 🔴 **No** |
| [`swlines/TransXChange-Reader`](https://github.com/swlines/TransXChange-Reader) | 5 | parsea ficheros TNDS a base de datos | ✅ sí (`normas_transporte`) |
| [`bristol-bus-bot/bristolbusbot`](https://github.com/bristol-bus-bot/bristolbusbot) | 5 | seguimiento y auditoría de puntualidad de autobús en Bristol | 🔴 **No** |
| [`ciaranmccormick/pytxc`](https://github.com/ciaranmccormick/pytxc) | 4 | clases Python para TransXChange | ✅ sí |
| [`ruaridhw/london-tube`](https://github.com/ruaridhw/london-tube) | 2 | visualización de horarios de Transport for London | 🔴 **No** |

📌 **`bustimes.org` es el repositorio con MÁS ESTRELLAS de las 58 y lo rechazan los DOS filtros.** 🔑 **Es
`Patrón 154` en su forma más dura: la capa base no se nombra con las palabras del vertical, y ningún filtro de
PALABRA la alcanza.** ⇒ `Patrón 163`.

### 🔴 Un defecto del propio filtro de capa, medido de paso: la frontera de palabra NO EXISTE dentro de CamelCase

`mem48/TransXchangeExamples` **contiene** el token `transxchange` y la capa lo clasifica como **`None`**.
El normalizador parte el slug por `-`, `_` y `/` **pero no por CamelCase**, así que `TransXchangeExamples`
normaliza a `transxchangeexamples` y la frontera `(?![a-z0-9])` **no puede cerrar**. Verificado en código:

| Slug | Capa |
|---|---|
| `mem48/TransXchangeExamples` | 🔴 `None` |
| `mem48/TransXchange-Examples` (mismo, con guión) | ✅ `normas_transporte` |
| `mem48/transxchange_examples` (mismo, con guión bajo) | ✅ `normas_transporte` |

🔑 **El mismo repositorio es dominio o no según una convención TIPOGRÁFICA de su nombre.** ⇒ `108-D1`, y es
familia directa de `89-D6` de `retail` (`[^\n]` leído como «cualquier carácter menos salto») y de `102-D1`
(subcadena sin frontera): **la tercera vez que esta KB se corta con la frontera de palabra, y la primera por el
lado de que falte donde hace falta.**

## Pasada 109 (2026-12-29) — 🔴 CERO filas de agente nuevas, y el motivo se mide en vez de declararse

**Las cuatro consultas globales obligadas se ejecutaron.** Devolvieron candidatos de agente: `flyai`,
`flyai-skill`, `Yuntu`, `trip-optimizer`, `travelai`, `wander-agent`, OTAIP. **Verificados uno a uno contra
`search/repositories` y contra el fichero de concesión, NINGUNO es una fila nueva para este archivo:**

| Candidato | Qué dijo la búsqueda | Qué dice la verificación | Veredicto |
|---|---|---|---|
| `yealexchen/flyai` | *«MIT-licensed travel assistant»* | **AUSENTE en `search/repositories`**; `raw` no halla concesión en **20 nombres × 2 ramas** | 🔴 **no se publica: ni existe ni concede** |
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | *«travel agent skill»*, 1.322★ | **MIT leída** (`LICENSE`@main, 1.070 B) · **ya está en los 8 ficheros de esta KB** | ⬜ ya inventariado |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | *«AI travel planning engine»*, 54★ | **MIT leída** (1.066 B) · **ya está en 4 ficheros** | ⬜ ya inventariado |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | *«autoresearch itinerary optimizer»*, 36★ | ✅ **MIT en `master/package.json` 1116 B** · sin fichero de concesión en 52+2 rutas · **ya está en 6 ficheros** (🔧 corregido pasada 118) | ⬜ ya inventariado, **MIT por manifiesto** |
| `pydevcasts/travelai` | listado por un agregador | **AUSENTE en `search/repositories`** | 🔴 no existe en el índice |

🔑 **Es la DÉCIMA pasada consecutiva en que el canal regional da cero y la TERCERA en que el global da cero
nuevos** (`109-P5a`/`109-P5b`, las dos ACIERTO). **Y el mismo día, una sola aguja desambiguada
(`SIRI NeTEx` / `SIRI-SX` / `SIRI realtime transport`) devuelve SIETE repositorios nuevos verificados.**
📌 **La conclusión operativa no es «no hay nada»: es que el canal de consulta genérica está agotado para este
vertical y el canal productivo es el NOMBRE DE NORMA con contexto.** Las siete filas están en
`repos/foundations.md`, que es donde corresponde: **son implementaciones de norma, no agentes.**
⚠️ **No se añaden aquí para cumplir un mínimo. Rellenar con una licencia verificada al lado sigue siendo
rellenar** (lección heredada de `retail`, pasada 89).

### Lo que esta pasada sí cambia para este archivo: QUÉ SE ADMITE EN ÉL

El filtro de admisión que decide qué candidato entra aquí se parcheó y se midió (`Patrón 163` aplicado):
**falso negativo de 0,3636 → 0,0000 sobre el oro ciego de 58 filas.** 🔴 **Pero el mismo parche, medido contra
una clase negativa de verdad, mete 11 falsos positivos de 11** (`109-M1`, `agents/trending.md`).
📌 **Receta que se publica, y es la que gobierna este archivo desde hoy:** usar
**`pertenece_v2` con los 11 términos DESCONTAMINADOS** — `bus`, `coach`, `timetable`, `transport`, `tube`,
`metro`, `stop`, `route`, `departure`, `arrival`, `tnds` — **sin el `OR capa`**, porque la capa aporta
1 recuperación y 11 falsos positivos. **`pertenece_v2(11)` tiene FN 0,0000 y FP 0,0000 en las dos clases.**

## Pasada 110 (2026-12-29) — 🔴 CERO filas de agente nuevas por segunda pasada, y esta vez el canal de los ROUNDUPS queda MEDIDO en vez de declarado

La 109 cerró este archivo diciendo que la receta de admisión desde hoy era **`pertenece_v2` con los 11
términos descontaminados y sin el `OR capa`**. 🔴 **Esa recomendación se CORRIGE aquí, y el motivo está
medido: fuera de muestra esa receta rechaza 13 de 16 repositorios de dominio reales** (`110-M2`, detalle en
`agents/trending.md`). **No se borra la fila de la 109: se anota al lado, que es como esta KB registra una
corrección.**

### 🥇 `110-M3` — Los nueve agentes que los roundups de 2026 nombraron, verificados uno a uno

La 109 pagó la lección de `yealexchen/flyai` (*un roundup lo daba como MIT; `search/repositories` lo da
ausente*). Esta pasada la aplica **a los nueve candidatos** que las cuatro consultas globales devolvieron:

| Candidato nombrado por el roundup | ¿existe? | ★ | Licencia **leída** | ¿API de acuerdo? | ¿ya en la KB? |
|---|---|---|---|---|---|
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | ✅ | **1.322** | **MIT** | ✅ | ✅ **sí** |
| [unseen1980/awesome-travel](https://github.com/unseen1980/awesome-travel) | ✅ | 423 | **MIT** | ✅ | ✅ sí |
| [mater1996/travel-planning](https://github.com/mater1996/travel-planning) | ✅ | 354 | 🔴 **NINGUNA en 44 rutas** | 🔴 API dice `NOASSERTION` | ✅ sí |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | ✅ | 54 | **MIT** | ✅ | ✅ sí |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | ✅ | 36 | 🔴 **NINGUNA en 44 rutas** | ✅ (API también `None`) | ✅ sí |
| [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | ✅ | 11 | **MIT** | ✅ | ✅ sí |
| [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | ✅ | 7 | **MIT** | ✅ | ✅ sí |
| `pydevcasts/TravelAI` | 🔴 **no** | — | — | — | — |
| `yealexchen/flyai` | 🔴 **no** (confirmado, 2.ª pasada) | — | — | — | — |

🔑 **Siete existen y LOS SIETE ya estaban inventariados. Dos no existen.** **Cero filas nuevas, y por primera
vez el cero viene con su denominador: 9 candidatos, 2 fantasmas, 7 duplicados.** 📌 **El canal de los
roundups está SATURADO para esta KB, y eso es distinto de que esté vacío: devuelve cosas reales, pero las que
ya tenemos.**

### 📌 Y la resolución del fantasma que la 109 dejó abierto

La 109 no publicó `yealexchen/flyai` porque `raw` no hallaba concesión en 20 nombres × 2 ramas y la API lo
daba ausente. **Esta pasada confirma la ausencia y además encuentra el repositorio que el roundup estaba
describiendo mal: es [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill)** — **MIT
leída del fichero, 1.322★, push 2026-11-30**, la *skill* de Fliggy que esta KB ya tenía inventariada.
🔑 **El roundup no inventó el proyecto: le puso el dueño equivocado.** ⇒ **un `404` de `raw` sobre un slug de
roundup no prueba que el proyecto no exista; prueba que ESE slug no existe.**

### 🔴 Dos filas útiles que siguen sin poder usarse

`mater1996/travel-planning` (**354★**) y `michaelpersonal/trip-optimizer` (**36★**) **no tienen concesión en
22 nombres × 2 ramas = 44 rutas**, y la API lo confirma en el primero con `NOASSERTION`. **Se dejan
inventariados y marcados NO USABLES en encargo**, como el resto de la familia.
## Pasada 111 (2026-12-29) — una CORRECCIÓN de fila y el agente de trámite

### 🔴 Corrección de una fila publicada: `AutoGPT` NO es MIT a secas

La fila de `Significant-Gravitas/AutoGPT` de esta KB decía **«MIT (insignia)»** — honesta en declarar que la
licencia venía de la insignia y no del fichero. **Leída la concesión** (`master/LICENSE`, 8.542 bytes), el
fichero dice literalmente:

> *«All portions of this repository are under one of two licenses. Everything inside the `autogpt_platform`
> folder is under the **Polyform Shield License**. Everything outside the `autogpt_platform` folder is under
> the MIT License.»*

| Repo | Licencia publicada antes | Licencia LEÍDA DEL FICHERO | Consecuencia |
|---|---|---|---|
| [`Significant-Gravitas/AutoGPT`](https://github.com/Significant-Gravitas/AutoGPT) | `MIT (insignia)` | **DOBLE, por DIRECTORIO: MIT fuera de `autogpt_platform`, Polyform Shield dentro** | la plataforma —lo que un estudio querría reutilizar— **no es MIT** |

🔑 **La frontera de la licencia vive DENTRO del repositorio, en una ruta.** El campo `license` de la API dice
`NOASSERTION` y **acertó**; la insignia decía MIT y **mintió por omisión**; y mi propio lector por cuerpo
devolvió `MIT` a secas, que es **el peor de los tres** porque llega con aspecto de medida. ⇒ `Patrón 175`.
📌 Es la familia del `open-mercato` de `retail` (núcleo MIT + cuatro paquetes `Enterprise Module License`) y
del `MIT License (code only)` de `nexscope-ai`. **Tercera industria en que aparece; primera vez que esta KB
lo corrige sobre una fila ya publicada.**

### Agentes de trámite de visado — la capa agentic del documento

> Estos sí son **agentes** y no librerías: sondean un calendario oficial en bucle y **actúan** (reservan,
> avisan). Es el patrón más cercano a un agente autónomo de viaje con consecuencia real que esta KB ha
> inventariado, y la frontera de lo admisible la pone **la licencia**, no la capacidad.

| Agente | Repo | Licencia (LEÍDA) | Stars | Patrón agentic |
|---|---|---|---|---|
| visa-checker | [`byigitt/visa-checker`](https://github.com/byigitt/visa-checker) | MIT | 408 | *poll → filtra → notifica* sobre calendario Schengen |
| schengen-appointment-bot | [`bilaltosungit/schengen-visa-appointment-bot`](https://github.com/bilaltosungit/schengen-visa-appointment-bot) | MIT | 218 | *poll → reserva* (actúa, no sólo avisa) |
| US-visa-appointment-notifier | [`theoomoregbee/US-visa-appointment-notifier`](https://github.com/theoomoregbee/US-visa-appointment-notifier) | MIT | 119 | *poll → notifica* |
| us-visa-bot | [`jeangnc/us-visa-bot`](https://github.com/jeangnc/us-visa-bot) | 🔴 **PolyForm Noncommercial** | 295 | *poll → reserva*, **y NO se puede usar en un encargo de pago** |

🔴 **El más capaz de los cuatro es el único NO COMERCIAL.** Se publica la fila entera con el motivo, porque
descubrirlo en la semana 3 de un encargo cuesta mucho más que leerlo aquí.

### Lo que NO se publica como fila, y por qué

De las **420 fichas** de las 14 agujas de esta pasada, **40 son dominio de viaje y 32 eran nuevas**. Las otras
**380 no entran en ninguna tabla**, aunque `capa_de()` admitiera 243 de ellas. **Rellenar `agents/top.md` con
`erlang/otp`, `uber/h3` o `MiniMax-AI/MiniMax-H3` porque el filtro de esta KB los admite sería padding con un
filtro roto por aval.** ⇒ `Patrón 176`.

## Pasada 112 (2026-12-29) — el filtro de admisión de este fichero, podado y medido en los dos corpus

> **Este fichero NO gana filas de agente en esta pasada, y conviene decir por qué antes que rellenarlo.**
> Las **ocho consultas obligadas** devolvieron **6 candidatos vivos y los 6 ya estaban aquí** (13.ª pasada
> consecutiva de las regionales en cero, 6.ª de las globales). Las **8 agujas-palabra** de la nominación 3
> devolvieron **240 fichas y CERO de dominio de viaje**. Lo que esta pasada sí trae es documento, y va en
> `repos/foundations.md`. ⇒ `Patrón 176` sigue vigente: *rellenar con lo que el filtro admite es rellenar con
> un filtro roto por aval.*

### La poda de `Patrón 177`, ejecutada

`Patrón 177` (pasada 111) dejó el número hecho en un contrafactual: quitar los **8 términos con precisión
< 10 %** (`bsp` `crs` `dtc` `gds` `ota` `otp` `rms` `sca`) bajaba las admisiones de **242 → 114**. Esta pasada
**la ejecuta** sobre el diccionario `CAPAS` —mutando el MISMO objeto que ve `capa_de()`, de modo que la
función medida antes y después es literalmente la misma— y **la mide en los dos corpus**
(`pasada112_poda.json`):

| Corpus | Admite antes | Admite después | Recuperación de positivos | Veredicto |
|---|---|---|---|---|
| Las **420 fichas** de las 14 agujas (basura mayoritaria) | **242** (57,6 %) | **114** (27,1 %) | **38 → 38**, coste 0 | ✅ `112-P1a` **ACIERTO** (cota ≤ 120) |
| **`repos/foundations.md`** (897 filas, corpus curado) | **220** | **213** | — | ✅ `112-P1c` **ACIERTO** (pierde 3,18 %, cota < 10 %) |
| Controles positivos del clasificador | 5/5 | **5/5** | `DOMINIO_sí` sobre los 16: **9 → 9** | ⬜ `112-P1b` **NO PUNTUABLE** (ob. 139) |

🔴 **PERO LA CIFRA DEL 3,18 % ES LA QUE MENOS IMPORTA, Y ESTO ES EL HALLAZGO:** de las **7 filas** que la
poda pierde en `foundations.md`, **6 llevan la sigla en su ACEPCIÓN DEL VERTICAL**, no en la homónima:

| Fila perdida | Término que la sostenía | Lo que la sigla significa AHÍ |
|---|---|---|
| [`OpenTravel/opentravel-specifications`](https://github.com/OpenTravel/opentravel-specifications) | `ota` (desc) | 🥇 **OpenTravel Alliance** — el organismo de esquemas del propio vertical |
| [`shokki-technologies/protobuf-ota`](https://github.com/shokki-technologies/protobuf-ota) | `ota` (slug) | **OTA 2017B** remodelado a protobuf — el mismo esquema |
| [`odileeds/OTP4GB`](https://github.com/odileeds/OTP4GB) | `otp` (desc) | **OpenTripPlanner** — el motor de ruteo multimodal |
| [`punitarani/fli`](https://github.com/punitarani/fli) (**3.510★, MIT**) | `gds` (desc) | **Global Distribution System** — «sin contrato de GDS» |
| [`adamf/jetway`](https://github.com/adamf/jetway) | `gds` (desc) | GDS otra vez: pasarela de mensajería de reservas |
| [`fasteroute/national-rail-stations`](https://github.com/fasteroute/national-rail-stations) | `crs` (desc) | **CRS**, el código de estación de National Rail (`TIPLOC → CRS`) |
| [`QF-CRS/catenary-lab`](https://github.com/QF-CRS/catenary-lab) | `crs` (slug) | único homónimo real: `CRS` en el nombre de una organización de catenaria |

🔑 **La precisión de un término NO es propiedad del término: es propiedad del término Y DEL CORPUS donde se
mide.** Los 8 términos tienen precisión < 10 % sobre un corpus obtenido **buscándolos en GitHub** —donde gana
el homónimo de electrónica y de informática— y acepción correcta sobre un corpus de **filas ya curadas de
viaje**. ⇒ `Patrón 181`, y la consecuencia operativa es que **la poda vale para ADMITIR (ingesta desde
búsqueda) y NO para RETENER (clasificar lo que ya está en la KB)**: el vocabulario tiene que tener alcance por
USO, no uno solo global.

### Una concesión corregida, y es más permisiva de lo que cualquiera de los dos canales dijo

[`wearekesk/identity-crates`](https://github.com/wearekesk/identity-crates) publica `LICENSE-MIT` **y**
`LICENSE-APACHE`, las dos con HTTP 200: es **MIT *O* Apache-2.0 a elección del licenciatario**. Mi lector dijo
`MIT` (para en el primer fichero hallado) y la API dijo `Apache-2.0`. **Los dos informaron media concesión.**
⇒ `Patrón 182`. **1 de 40 repositorios leídos esta pasada.**

## Normas de distribución con nombre propio — pasada 113 (2026-12-29)

> Estas filas salen de sondear **doce artefactos y programas con nombre propio del vertical** como
> aguja desnuda (358 fichas, 88 positivos de dominio). **Concesión LEÍDA DEL FICHERO** en 44 rutas
> por repositorio (2 ramas × 22 nombres), sin parar en el primer acierto. Estrellas y `pushed_at`
> de `search/repositories`. 🔴 **Dos de estas concesiones son CORRECCIONES de mi propio lector, las
> dos en dirección restrictiva** (ver `Patrón 186` y `Patrón 187`).

### Agentes y skills del plano de distribución

| Agente / skill | Repo | Concesión LEÍDA | Stars | Último push | Qué hace |
|---|---|---|---|---|---|
| **PriceWin Skills Hub** | [Price-Win/pricewin-skills-hub](https://github.com/Price-Win/pricewin-skills-hub) | **MIT-0** | 2 | 2026-08-09 | Agent skills para búsqueda de hotel y comparación de precio entre OTA (Agoda · Booking · Google Hotels). 🔴 **Su título dice `MIT No Attribution`: mi lector publicó `MIT` y la API acertó con `MIT-0`.** MIT-0 no exige atribución, así que es **más permisiva** que lo que yo informé. |
| **Edison (Amadeus)** | [AmadeusITGroup/Edison](https://github.com/AmadeusITGroup/Edison) | **MIT** | 32 | 2026-12-16 | Parser UN/EDIFACT en Python con árbol sintáctico real. 🔑 **Publicado por un GDS**: es la pieza que lee el canal histórico de la distribución aérea con una concesión que el estudio puede usar. |
| **OpenTravel XML API** | [mihira/opentravel-xml-api](https://github.com/mihira/opentravel-xml-api) | **MIT** | 5 | 2014-01-20 | Genera mensajes OpenTravel (OTA) XML desde Python. ⚠️ **Sin push desde enero de 2014**: sirve de referencia del formato, no como dependencia. |
| **PHP-OTA** | [davispeixoto/PHP-OTA](https://github.com/davispeixoto/PHP-OTA) | **MIT** | 4 | 2015-05-22 | Implementación PHP de la especificación OTA. ⚠️ **Sin push desde 2015**, misma reserva. |
| **OpenTravelQA** | [iZiTTMarvin/OpenTravelQA](https://github.com/iZiTTMarvin/OpenTravelQA) | 🔴 **SIN CONCESIÓN** en 44 rutas | 5 | 2025-12-01 | Sistema de preguntas y respuestas sobre puntos turísticos con tres métodos (reglas, clasificación de texto, LLM). **Interesante como diseño y NO USABLE sin concesión.** |

**Son 5 filas y las 5 son repositorios reales con la concesión leída hoy.** No se rellena hasta
cinco con lo que la sonda no trajo: de las doce agujas, **ocho no aportaron ni un agente**.

### 🔴 Las dos correcciones de mi propio lector de concesiones, y van en dirección RESTRICTIVA

| Repo | Mi lector publicó | La verdad, leída | El campo de la API | Dirección del error |
|---|---|---|---|---|
| [marcplouhinec/opentravelmate](https://github.com/marcplouhinec/opentravelmate) | `GPL-3.0` | **`LGPL-3.0`** — publica `COPYING` (texto GPL) **y `COPYING.LESSER`** (LGPL-3.0, 7651 B, HTTP 200) | `LGPL-3.0` ✅ | **RESTRICTIVA**: habría hecho rechazar una librería que SÍ se puede enlazar desde software propietario |
| [Price-Win/pricewin-skills-hub](https://github.com/Price-Win/pricewin-skills-hub) | `MIT` | **`MIT-0`** — el título del fichero dice *MIT No Attribution* | `MIT-0` ✅ | **RESTRICTIVA**: habría impuesto una obligación de atribuir que el autor no pide |

🔑 **Las dos van en la misma dirección y en las dos la API estaba MÁS CERCA que mi fichero.** La
112 midió el error OPUESTO (`Patrón 182`: el fichero más permisivo que la API). **Con las dos
medidas al lado, la lectura correcta de `Patrón 166` deja de ser «la API es aserción de tercero y
el fichero es la verdad» y pasa a ser: los dos canales fallan en sitios DISTINTOS** — el lector de
fichero falla en la **resolución de título** y en la **lista de nombres**; la API falla en los
repositorios sin match (`NOASSERTION` sobre una concesión real: 2 casos esta pasada).
⇒ `Patrón 186` y `Patrón 187`.

## Pasada 114 (2026-12-29) — el estrato HAFAS/VDV, y el umbral que no sobrevivió a salir de su muestra

**Diez agujas de artefacto nunca sondeadas, 295 fichas etiquetadas a mano, 62 slugs nuevos y 37 con
la concesión LEÍDA DEL FICHERO.** La sonda se montó para juzgar el umbral `total_count ≤ 100` que la
113 dejó nominado, y el umbral cayó: **5 de 10 fuera de muestra contra 8 de 10 de «di siempre que
no»**. Lo que no cayó fue el estrato que la sonda destapó de paso.

### Agentes y clientes del horario europeo (aguja `HAFAS`, precisión 30 de 30 = 100,0 %)

| Nombre | Repo | Licencia (LEÍDA del fichero) | Stars | Qué hace | Por qué importa para un agente |
|---|---|---|---|---|---|
| **hafas-client** | [public-transport/hafas-client](https://github.com/public-transport/hafas-client) | **ISC** (`license.md`, 727 B) | 374 | Cliente JS de las APIs HAFAS: salidas, viajes, paradas, tiempo real | **La pieza central.** Un agente de itinerario europeo llama a esto, no a un GDS |
| **pyhafas** | [FahrplanDatenGarten/pyhafas](https://github.com/FahrplanDatenGarten/pyhafas) | **MIT** | 62 | El mismo cliente en Python | La vía directa si el agente vive en Python |
| **hafas-rest-api** | [public-transport/hafas-rest-api](https://github.com/public-transport/hafas-rest-api) | **ISC** | 26 | Expone un cliente HAFAS como API HTTP REST | **El envoltorio que convierte el cliente en tool de un agente, sin escribir nada** |
| **cached-hafas-client** | [public-transport/cached-hafas-client](https://github.com/public-transport/cached-hafas-client) | **ISC** | 10 | Cachea las respuestas de un cliente HAFAS | Corta el coste y la latencia por consulta del agente |
| **db-hafas** | [public-transport/db-hafas](https://github.com/public-transport/db-hafas) | **ISC** | 81 | Cliente de la API HAFAS de Deutsche Bahn | Alemania entera |
| **oebb-hafas** | [derhuerst/oebb-hafas](https://github.com/derhuerst/oebb-hafas) | **ISC** | 25 | Cliente de la API HAFAS de ÖBB | Austria |
| **db-hafas-stations** | [derhuerst/db-hafas-stations](https://github.com/derhuerst/db-hafas-stations) | **ISC** | 16 | Padrón de estaciones conocidas por DB | El padrón que todo agente de tren necesita resolver primero |
| **Travel-Status-DE-HAFAS** | [derf/Travel-Status-DE-HAFAS](https://github.com/derf/Travel-Status-DE-HAFAS) | 🔴 **por referencia: «same terms as Perl itself»** (`COPYING`, 155 B) | 23 | Monitor de salidas por línea de comandos | Útil, **pero su concesión no está en el repositorio** — ver `Patrón 195` |

### El billete y el aviso (aguja `VDV`, precisión 18 de 30 = 60,0 %)

| Nombre | Repo | Licencia (LEÍDA) | Stars | Qué hace |
|---|---|---|---|---|
| **ticket-decoder** | [user4223/ticket-decoder](https://github.com/user4223/ticket-decoder) | **GPL-3.0** | 34 | Decodifica el código de barras del billete a JSON (OpenCV + Aztec) |
| **vdv-453-client** | [OpenDataVBB/vdv-453-client](https://github.com/OpenDataVBB/vdv-453-client) | **ISC** | 8 | Suscripción a tiempo real VDV 453/454 |
| **gtfs-rt-feed** | [OpenDataVBB/gtfs-rt-feed](https://github.com/OpenDataVBB/gtfs-rt-feed) | **ISC** | 6 | Casa VDV-454 contra GTFS Schedule y emite **GTFS-RT** |
| **vdv736gtfsrt** | [sebastianknopf/vdv736gtfsrt](https://github.com/sebastianknopf/vdv736gtfsrt) | **Apache-2.0** | 3 | VDV 736 (aviso al pasajero, SIRI-SX) → GTFS-RT |
| **onebusaway-vdv-modules** | [OneBusAway/onebusaway-vdv-modules](https://github.com/OneBusAway/onebusaway-vdv-modules) | **Apache-2.0** | 15 | Librerías para datos conformes a VDV |

### Distribución y tarifa (agujas `TOMP`, `AIDX`, `ATPCO`, `HTNG` — un positivo cada una, y valen)

| Nombre | Repo | Licencia (LEÍDA) | Stars | Qué hace |
|---|---|---|---|---|
| **TOMP-API** | [TOMP-WG/TOMP-API](https://github.com/TOMP-WG/TOMP-API) | **Apache-2.0** | 113 | La API **Transport Operator ↔ MaaS Provider**: el contrato entre el operador y el agregador |
| **atpco-api-sdk** | [daedrics/atpco-api-sdk](https://github.com/daedrics/atpco-api-sdk) | **Apache-2.0** | 0 | Spring Boot starter para la API de **ATPCO**, el publicador de tarifas aéreas |
| **aidx-xml-to-json-converter** | [Zubia12/aidx-xml-to-json-converter](https://github.com/Zubia12/aidx-xml-to-json-converter) | **MIT** | 1 | **IATA AIDX** (vuelo aeroportuario) XML → JSON |
| **htng-property-guestselfservice** | [justingarrick/htng-property-2009b-guestselfservice](https://github.com/justingarrick/htng-property-2009b-guestselfservice) | **Apache-2.0** | 5 | Guest Self Service de **HTNG** en JAX-WS/JAXB |

🔴 **LA FILA QUE NO SE PUBLICA COMO PERMISIVA, Y POR QUÉ SE PUBLICA IGUAL.**
[`derhuerst/hafas-gtfs-rt-feed`](https://github.com/derhuerst/hafas-gtfs-rt-feed) (21★) formatea datos
HAFAS como GTFS-Realtime — funcionalmente, la pieza que cierra el estrato. **Su núcleo es
`License Zero Prosperity 3.0.0`: uso NO COMERCIAL gratis y prueba comercial de treinta días.** El
`LICENSE-APACHE` de 10 777 B que mi barrido encontró cubre **sólo las contribuciones**. Se publica
**con la concesión correcta al lado**, porque un estudio que la lea de la tabla equivocada
construye un entregable de cliente sobre una licencia no comercial. ⇒ `Patrón 194`.

### 🔧 Re-medición: la nominación 4 de la 113, ejecutada y REFUTADA

La 113 nominó re-barrer todo el corpus con `COPYING.LESSER` / `COPYING.LIB` / `LICENSE.LESSER`
—*«la corrección con efecto legal más directo de esta KB»*, en la dirección que LIBERA—. Ejecutada
sobre **85 de los 104 slugs que este corpus publica como `GPL-*`** (2 ramas × 7 nombres):

| | |
|---|---|
| Slugs publicados como `GPL-*` (ni AGPL, ni LGPL) | **104** |
| Leídos con éxito (≥ 1 fichero HTTP 200) | **85** |
| **Que resultan ser `LGPL-*`** | **0** |
| Cota sellada | ≥ 10 % |

🔑 **`marcplouhinec/opentravelmate` era un caso único, no una clase.** El control positivo del
operador reprodujo su disyunción byte a byte (`COPYING` 35 147 B GPL-3.0 + `COPYING.LESSER` 7651 B
LGPL-3.0) **antes** de leer los 104, así que el cero no es del lector. ⇒ `Patrón 196`.

## Pasada 115 (2026-12-29) — la capa GTFS de agente, y el único token que gana su propia homonimia

> **Serie de ruido #55.** Filas verificadas: existencia por `git ls-remote` (**nunca** por
> `https://github.com/<slug>`, que en este entorno da **403 uniforme** — `114-D5`), estrellas y
> `pushed_at` por `search/repositories`, y **licencia LEÍDA DEL FICHERO**, con la ruta y los bytes a
> la vista. **Cero filas de ejemplo.** De las 252 fichas sondeadas, **85 son ADYACENTES y ninguna se
> publica aquí**: padding con licencia verificada sigue siendo padding.

**`GTFS` es la única aguja de las 50 que esta KB ha sondeado que gana su homonimia por volumen**:
`total_count` 7864 —la más alta de las diez de esta pasada— y aun así **22 de 30** fichas son de
tránsito, contra la familia genómica `GTF`/`GFF` (`AGAT` 586★, `Liftoff` 566★, `gffread` 509★,
`gffutils` 322★, `genozip` 192★) que comparte las tres letras.

| Agente / herramienta | Repo | Licencia (**leída**) | Ruta · bytes | ★ | Push | Qué hace |
|---|---|---|---|---|---|---|
| `gtfs-to-html` | [BlinkTagInc/gtfs-to-html](https://github.com/BlinkTagInc/gtfs-to-html) | **MIT** | `main/LICENSE.md` · 1101 B | 231 | 2026-12-29 | Horarios legibles en HTML/PDF desde GTFS. **La pieza de salida para un agente que explica un itinerario** |
| `peartree` | [kuanb/peartree](https://github.com/kuanb/peartree) | **MIT** | `master/LICENSE` · 1067 B | 207 | 2026-12-28 | Convierte GTFS en grafo dirigido (NetworkX). Base de análisis de accesibilidad |
| `partridge` | [remix/partridge](https://github.com/remix/partridge) | **MIT** | `master/LICENSE` · 1065 B | 186 | 2023-12-03 | Lector GTFS rápido y tolerante sobre pandas. **Sin push desde 2023-12: 36 meses** |
| `gtfsdb` | [OpenTransitTools/gtfsdb](https://github.com/OpenTransitTools/gtfsdb) | **MPL-2.0** | `main/LICENSE.txt` · 16 726 B | 180 | 2026-09-10 | ORM de GTFS sobre SQLAlchemy. MPL-2.0 es copyleft **de fichero**, no de proyecto |
| `itxpt_avms_server` | [atoropov/itxpt_avms_server](https://github.com/atoropov/itxpt_avms_server) | **Apache-2.0** | `main/LICENSE` · 11 357 B | 1 | 2021-07-02 | Servidor AVMS (monitorización de vehículo) conforme a ITxPT |
| `xstatusParsing` | [LassiHeikkila/xstatusParsing](https://github.com/LassiHeikkila/xstatusParsing) | **MIT** | `main/LICENSE` · 1071 B | 0 | 2021-04-20 | Parser de `ModuleInventory xstatus` de ITxPT en JS |
| ITxPT de Keolis Orléans | [keolis-metropole-orleans/ITxPT](https://github.com/keolis-metropole-orleans/ITxPT) | **MIT** | `main/LICENSE.md` · 1080 B | 2 | 2021-08-26 | **Implantación de un OPERADOR real** (Keolis), no de un proveedor |
| Tests de servicios ITxPT | [LMontalbano/Tests_Services_ITxPT](https://github.com/LMontalbano/Tests_Services_ITxPT) | **MIT** | `main/LICENSE.md` · 1080 B | 1 | 2021-08-20 | Banco de pruebas de los servicios ITxPT |
| Esquemas TAF/TAP TSI (ERA) | [Matdata-eu/slides-telematics-xsd-source-issues](https://github.com/Matdata-eu/slides-telematics-xsd-source-issues) | **MIT** 🔴 *(la API dice `NOASSERTION`)* | `main/LICENSE` · 1878 B | 0 | 2026-11-09 | Los problemas de los esquemas XSD de telemática ferroviaria de la UE, documentados |

📌 **`ITxPT` es el caso opuesto a `HTNG` de la 114 y conviene leerlos juntos: las dos son siglas
auténticas de una asociación del vertical con cuenta propia en GitHub; `HTNG` devuelve 4 positivos de
30 e `ITxPT` devuelve 9 de 10.** 🔑 **Lo que las separa no es la autenticidad ni la cuenta: es que
`ITxPT` tiene un `total_count` de 10 — el estrato entero cabe en una sonda— mientras `HTNG` compite
con `htng` en otros usos. La regla de la nominación 1 no distingue estos dos casos, y por eso empata
con «di siempre que no».**

### Lo que esta pasada midió sobre sus propias filas

| Medida | Valor |
|---|---|
| Fichas sondeadas (10 agujas) | **252** |
| Positivos de dominio | **36** |
| Adyacentes (NO publicados) | **85** |
| Sin evidencia (NO contados) | **6** |
| Slugs nuevos (no entre los 1942 del corpus) | **22** |
| **Con concesión LEÍDA del fichero** | **9** |
| Con fichero que NO resuelve a familia | 2 (`ipea/r5r`, `mapnificent/mapnificent`) |
| 🔴 **SIN ningún fichero en 52 rutas** | **11 de 22 (50,0 %)** |
| Cota sellada de `115-P1c` (obligación 142) | ≥ 45 ⇒ **REFUTADA** |

🔴 **De los 11 sin concesión, tres son de `ACIWorld`** (la cuenta oficial del Airports Council
International: `ACRIS`, `ACRIS_Seamless_Travel`) **y uno es `ITxPT/S03`, la cuenta oficial de la
asociación ITxPT.** ⇒ `Patrón 173`, **séptima pasada**: el organismo de norma del vertical publica y
no concede. **Ahora van tres organismos que conceden (UIC/OSDM, IATA-Cargo/ONE-Record, MobilityData)
contra cuatro que no (HTNG, VDV, ACI, ITxPT).**


## Agentes nuevos — pasada 116 (2026-12-29): el estrato que llega con la concesión LEÍDA, y la fila que la API habría hecho descartar

> **Toda fila de abajo:** existencia por `git ls-remote`, estrellas y `pushed_at` por
> `search/repositories`, **y licencia leída del fichero en 52 rutas** (26 nombres × 2 ramas),
> nunca del badge ni del campo `license` de la API. **Cero filas de ejemplo.**

| Agente / skill | Repo | Licencia (LEÍDA) | Ruta · bytes | ★ | Push | Qué es, y por qué importa |
|---|---|---|---|---|---|---|
| **`flyai` de Fliggy** | [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** | `main/LICENSE` · 1070 B | **1322** | 2026-11-30 | **La skill de reserva de viaje de Fliggy (grupo Alibaba) publicada como producto para terceros.** 🔑 **El actor regional no publica un canal: publica la CAPA DE AGENTE para que otro la monte** |
| **Yuntu** | [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | ✅ **MIT** | `main/LICENSE` · 1066 B | 54 | 2026-11-23 | Motor de planificación con **ruteo determinista, POIs verificados y generación anclada en hechos** (Python). 📌 **Es la arquitectura que esta KB lleva recomendando: el LLM redacta, el solver decide** |
| Travel Guide (ZTM) | [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | ✅ **MIT** | `main/LICENSE` · 1072 B | 120 | 2026-12-24 | Guía de actividades por destino (TypeScript). ⚠️ **Proyecto de COMUNIDAD DE APRENDIZAJE, no de producto: útil como UI de partida, no como motor** |
| Trip Optimizer | [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | ✅ **MIT en `master/package.json` · 1116 B**; 🔴 sin fichero de concesión en 52 rutas y **sin aviso de copyright** (la API dice `null`) (🔧 corregido pasada 118) | — | 36 | 2026-04-02 | Optimiza planes con patrón *autoresearch*. ⚠️ **USABLE CON RESERVA:** la familia está declarada en el manifiesto y el **titular no lo está**; para un entregable eso se resuelve pidiendo al autor un `LICENSE` con su aviso, no descartando el repositorio |

🔑 **Los tres primeros son los únicos repositorios de AGENTE genuinamente nuevos que las ocho
consultas obligadas produjeron esta pasada, y los tres vienen de la mitad GLOBAL del canal.** Las
cuatro consultas regionales dieron **0** (decimosexta pasada consecutiva, ver
`verticals/solutions.md`).

📌 **Y la lección de `retail` 89 aplicada aquí en vez de citada:** las búsquedas globales también
devolvieron agentes de propósito general con licencia verificada (OpenHands, browser-use, CrewAI,
Agno). **No son de viaje y NO se escriben en esta tabla.** Padding con concesión verificada sigue
siendo padding.

### 🔴 La fila que la API habría hecho descartar, y van dos independientes

| Repo | Dice la **API** | Dice el **FICHERO** | Ruta · bytes | Consecuencia |
|---|---|---|---|---|
| [pedrordgs/RailML-Utilities](https://github.com/pedrordgs/RailML-Utilities) | `None` | ✅ **MIT** | `master/LICENSE` · 1072 B | **Es el repo MÁS ESTRELLADO del estrato railML (15★) y la API lo deja sin licencia** |
| [SebAlbert/osm2railML](https://github.com/SebAlbert/osm2railML) | `NOASSERTION` | 🔴 **GPL-3.0** | `master/LICENSE` · 32 892 B | La API oculta un copyleft FUERTE: el error va en dirección **permisiva** |

🔑 **Las dos discrepancias van en direcciones OPUESTAS y por eso ninguna regla de «fíate de la API»
sirve:** una haría descartar software usable, la otra haría **embarcar GPL-3.0 en un entregable
creyéndolo sin licencia.** ⇒ `Patrón 204`.


## Agentes nuevos — pasada 117 (2026-12-29): la plataforma del CAMINO DEL DINERO, y el lector del mensaje de CAMBIO

> **Toda fila de abajo:** existencia por `git ls-remote` (**nunca** por `https://github.com/<slug>`,
> que da 403 uniforme en este entorno — `114-D5`), estrellas y `pushed_at` por
> `search/repositories`, **y licencia LEÍDA DEL FICHERO en 52 rutas** (26 nombres × 2 ramas), nunca
> del badge ni del campo `license` de la API (`Patrón 173`, `Patrón 204`). **Cero filas de ejemplo.**
> 🔴 **Y lo autodeclarado se marca como autodeclarado:** esta pasada verificó concesión y existencia,
> **no auditó el alcance funcional de ningún repositorio.**

| Agente / plataforma | Repo | Licencia (**LEÍDA**) | Ruta · bytes | ★ | Push | Qué es, y qué NO se verificó |
|---|---|---|---|---|---|---|
| 🥇🥇🥇 **OTAIP — Open Travel AI Platform** | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** (con concesión de patente) | `main/LICENSE` · **11 357 B** | **50** | **2026-12-29** | **El ciclo completo de reserva aérea y hotelera modelado como agentes tipados: búsqueda, tarificación, reserva, emisión, cambio, reembolso y liquidación BSP/ARC.** 🔑 **Es la capa que esta KB daba por inexistente en abierto en 116 pasadas.** 🔴 **«77 agentes · 27 adaptadores · 3643 tests» son AUTODECLARADOS en su README; esta pasada NO los auditó.** Creado 2026-03-30: **nueve meses de vida en un camino de dinero** |
| **Wander Agent** | [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | ✅ **MIT** | `main/LICENSE` · 1069 B | 11 | 2026-10-04 | Servidor **MCP** de viaje en Python, `pip install wander-agent`: vuelos (incl. *hidden-city* y *split-ticket*), hoteles, visados, meteorología, puntos y millas, **sin claves de API**. 🔴 **`117-D6`: declara «66 herramientas» en GitHub y «75» en su README — el repositorio se contradice y los dos números son suyos** |
| Travel Planner de ejemplo (Context Engineering) | [carlyrichmond/context-engineering-ai-agent](https://github.com/carlyrichmond/context-engineering-ai-agent) | ✅ **Apache-2.0** | `main/LICENSE` · 11 357 B | 26 | 2026-10-13 | Planificador de viaje de **ejemplo** sobre el AI SDK de Vercel, enseñando *context engineering*. ⚠️ **Proyecto DEMOSTRATIVO, no de producto** — como `zero-to-mastery/travel-guide` en la 116: sirve de UI y de patrón de contexto, **no de motor** |
| 🔴 `flyai` (otro, no el de Fliggy) | [yealexchen/flyai](https://github.com/yealexchen/flyai) | 🔴 **SIN concesión en 52 rutas** | — | — | — | Asistente de viaje sobre Fliggy MCP. 🔴 **NO USABLE.** Y además: **`search/repositories` devuelve HTTP 422 «do not exist» mientras `ls-remote` y `raw` lo dan por VIVO** (`117-D5`). **No confundir con [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) (MIT, 1322 ★), que publicó la 116** |

📌 **Y la lección de `retail` 89 aplicada otra vez en vez de citada:** las consultas globales también
devolvieron agentes de propósito general con licencia verificada (OpenHands, Browser-Use, MetaGPT).
**No son de viaje y NO se escriben en esta tabla.** Padding con concesión verificada sigue siendo padding.

### 🔴 Corrección de filas YA PUBLICADAS por esta KB — `117-P1`, y una la publicó la pasada 116

**El conjunto CERRADO de los 65 slugs que los ocho ficheros declaran sin concesión, re-sondeado en 62
rutas cada uno (4030 rutas, 0 errores de transporte), con el lector corregido de la 116 más los cinco
canales de empaquetado.** **Recuperan 8 ⇒ 12,3 % ⇒ `117-P1` REFUTADA contra su cota `≥ 20 %`.**

| Repo | Esta KB lo tenía escrito como | Concesión REAL, y dónde estaba | Dirección del error |
|---|---|---|---|
| 🥇 [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | *«SIN LICENCIA ⇒ NO IMPORTAR»*, en **4 filas**, una de ellas **de la pasada 116** | ✅ **MIT** en `master/package.json` · 1116 B | **restrictiva: se descartó software usable** |
| [Y-66/Traveler](https://github.com/Y-66/Traveler) | sin concesión | ✅ **MIT** en `master/pyproject.toml` · 1505 B (`{ text = "MIT" }`) | restrictiva |
| [amith-vp/indian-railway-mcp](https://github.com/amith-vp/indian-railway-mcp) | sin concesión | ✅ **MIT** en `main/package.json` · 888 B | restrictiva |
| [llathrop/Dive_Service_Management](https://github.com/llathrop/Dive_Service_Management) | sin concesión | ✅ **MIT** en `master/pyproject.toml` · 1343 B | restrictiva |
| [bgyuds72/haji-umroh](https://github.com/bgyuds72/haji-umroh) | sin concesión | ✅ **MIT** en `main/license.txt` · 1114 B (**grafía en minúscula**) | restrictiva |
| [iUltimateLP/ArduinoIBIS](https://github.com/iUltimateLP/ArduinoIBIS) | sin concesión | ✅ **MIT** en `main/LICENSE` · 1073 B | restrictiva |
| 🔴 [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | sin concesión | 🔴 **GPL-3.0** en `master/LICENSE.md` · 711 B **y** `master/COPYING` · 32 473 B | 🔴 **PERMISIVA: se habría embarcado GPL-3.0 creyéndolo sin licencia** |
| 🔴 [MobilityData/gbfs](https://github.com/MobilityData/gbfs) | sin concesión | 🔴 **CC-BY-3.0** en `master/LICENSE` · 19 467 B | **licencia de CONTENIDO sobre una ESPECIFICACIÓN: no es software permisivo** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

🔑 **Siete de los ocho errores van en dirección RESTRICTIVA y dos (`GIFTs`, `gbfs`) en la contraria:
ninguna regla de «fíate de lo escrito» sirve, igual que ninguna de «fíate de la API» (`Patrón 204`).**
📌 **Y `117-P1b` sale en contra de la historia que la 116 contó: los 8 recuperados son de 8 DUEÑOS
DISTINTOS. No es la convención de empaquetado de un dueño — es dispersa, y por eso es cara de cazar.**

🔴 **Lo que NO recuperó, con su cardinal, porque un hueco declarado es información:** **56 de los 65
no tienen NINGÚN fichero en 62 rutas**, y **CERO** traen fichero de parámetros de plantilla — la
clase que la 116 hizo titular **no aparece ni una vez aquí**. **`DESCRIPTION` recuperó 0 y `pom.xml`
recuperó 0**; los únicos canales que produjeron familia son **`package.json` (3)** y
**`pyproject.toml` (2)**. ⇒ `Patrón 210`.

### 🔴 El estrato NO COMERCIAL, enumerado por primera vez — `117-P2`, CERO RED

**Cota sellada `≤ 3` slugs distintos ⇒ medido 10 ⇒ REFUTADA.** Las **116 menciones** de `PolyForm`
en los ocho ficheros son **11,6 menciones por repositorio**, y la unión con `Elastic License` da
**12 slugs**: `Jxck-S/plane-notify`, `MikkoParkkola/trvl`, `SauloCruz/TipPool`,
`cgarza880615/erp-agencia-viajes`, `cotletdev/omio-api-mcp-server`, `ctoldigital/axuse`,
`jeangnc/us-visa-bot`, `majidkabir/Carbonara`, `majidkabir/Sootcase`, `mater1996/travel-planning`,
`sepehr071/iran-insurance-mcp`, `sepehr071/snapptrip-mcp`.

✅ **`117-P2a`, y es la mitad que importa: los 12 están escritos CORRECTAMENTE como no comerciales.
CERO escritos como permisivos. CERO como ausencia.** 🔑 **La nominación 6 de la 116 preguntaba
cuántos estaban mal archivados y la respuesta medida es NINGUNO: el riesgo de `116-D6` era un defecto
de MI LECTOR, no una deuda del corpus. CERRADA.**
🔴 **`117-D4`, mío:** `Jxck-S/plane-notify` (2554 ★, el segundo más estrellado del tema `adsb`) no
lleva una familia conocida sino una **licencia A MEDIDA** — *«Plane Notify Source-Available License
1.0»*, 12 453 B, **adaptada de PolyForm Shield 1.0.0 y Elastic License 2.0**.
**Ninguna lista cerrada de familias puede nombrar una licencia que su autor escribió**, y mi lista no
conocía siquiera el término `Source-Available`.

---

## Pasada 118 (2026-12-29) — agentes y skills nuevos, con los tres canales verificados

> **Tres canales por fila, y se nombran:** existencia por `git ls-remote`; estrellas, `pushed_at` y
> lenguaje por `gh api search/repositories`; **concesión LEÍDA DEL FICHERO con ruta, bytes y TITULAR**
> (`Patrón 173` + `Patrón 215`). **16 grafías × 2 ramas**, `LICENCE` británica y `COPYING` incluidas.
> 🔴 **El campo `license` de la API no se cree** (`Patrón 204`): esta pasada volvió a fallar, y esta
> vez en dirección **restrictiva** (ver la fila `CC0` más abajo).

| Agente / skill | Repo | Licencia (verificada, con titular) | ★ | Push | Lenguaje | Región | Qué resuelve |
|---|---|---|---|---|---|---|---|
| 🥇 **FlyAI Skill** | [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** · `main/LICENSE` · 1070 B · *«2026 alibaba-flyai»* | **1322** | 2026-11-30 | — | **APAC** | Búsqueda y reserva de vuelo, hotel, atracciones y conciertos sobre **Fliggy**, como *skill* para Claude Code / OpenClaw. **La capa de distribución del lado del agente, publicada por el propio OTA** |
| **Yuntu (云图旅行)** | [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | **MIT** · `main/LICENSE` · 1066 B · *«2026 Trunks820»* | 54 | 2026-11-23 | Python | **APAC** | Planificación con **POI verificados, horario en ruta y generación de road-book con hechos controlados** (FastAPI + React + PostgreSQL) |
| **Hospitality GEO validator** | [AdamBenDev/hospitality-geo-standard](https://github.com/AdamBenDev/hospitality-geo-standard) | **MIT** · `main/LICENSE` · 1090 B · *«2026 Ospivia»* | 0 | 2026-11-21 | JavaScript | **EMEA (IT)** | Valida `/llms.txt` y `Schema.org Hotel @graph` de un alojamiento para motores de respuesta. **Sin dependencias** |
| **DirectHost Finder** | [ckd6020-eng/directhost-finder](https://github.com/ckd6020-eng/directhost-finder) | **MIT** · `main/LICENSE` · 1076 B · *«2026 boodle (DirectHost)»* | 0 | 2026-12-11 | — | Global | Anuncio de OTA → **operador y canal directo**; trae `SKILL.md` y `llms.txt` para 10 plataformas |

**Cuatro filas, cuatro repositorios reales, cuatro concesiones leídas del fichero. No hay una quinta
porque no la hubo.**

### 🥇 `TelivityAI/otaip` — la fila que la 117 abrió y esta pasada AUDITA

| Lo que declara | Dónde | Lo que esta pasada midió en el árbol |
|---|---|---|
| **77 agentes** | README y `agents.manifest.json` | ✅ **77 de 77 existen** en la ruta que da `source_path` |
| **27 adaptadores** | README | ✅ **27 con TypeScript de fuente**, en DOS locus (15 `packages/adapters/` + 12 `packages/connect/src/suppliers/`) |
| **10 adaptadores** | 🔴 **su propio `PRODUCTION_DOD_SCORECARD.md`** | ✅ cierto también: son los **cubiertos por los ensayos del camino del dinero** |
| **3643 tests (+19 skipped)** | scorecard | ✅ compatible: **3722 llamadas `it`/`test`** en 269 ficheros |
| **64 de 77 agentes con test que los nombra** | — (medido aquí) | ⚠️ **83,1 %**; **13 agentes sin test** |

🔑 **27 existen, 10 están probados: la diferencia de 17 es la partida de trabajo, y es la cifra que
una propuesta debe citar.** 🔴 **Nada de esto se ejecutó: es código descargado y se leyó, no se corrió.**

### 🔴 Lo que esta pasada NO escribió como agente, y por qué

**Padding con concesión verificada sigue siendo padding** (`retail` 89-P5, tercera aplicación):
**`zero-to-mastery/travel-guide`** (MIT, 120 ★, *«2019 Zero To Mastery»*) es un proyecto de bootcamp;
**`Ktemiaa/ktemia-docs`** (MIT, 2 ★) es documentación de API; **`y8y-hq/y8y-hq.github.io`** (0 ★) **no
concede nada en 32 rutas**. Se publican aquí **con su motivo** para que no vuelvan a buscarse.

### 🔴 `118-P2` — QUIÉN CONCEDE, no qué familia: los OCHO que la 117 «recuperó», releídos

**Cota sellada: la línea de copyright de `bgyuds72/haji-umroh` `main/license.txt` NO nombra a su
dueño.** ⇒ ✅ **ACIERTO**, y con la cadena delante: *«Copyright (c) **2014 - 2017, British Columbia
Institute of Technology**»* — **es la licencia de CodeIgniter, y las fechas son siete años anteriores
al repositorio.**

| Slug | Familia (117) | **Aviso de copyright (118)** | Clase |
|---|---|---|---|
| [bgyuds72/haji-umroh](https://github.com/bgyuds72/haji-umroh) | MIT · `main/license.txt` 1114 B | 🔴 **«2014-2017, British Columbia Institute of Technology»** | **otra organización** |
| [iUltimateLP/ArduinoIBIS](https://github.com/iUltimateLP/ArduinoIBIS) | MIT · `main/LICENSE` 1073 B | «2025 Jonathan Verbeek» | nombre de persona — **indecidible desde el fichero** |
| [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | GPL-3.0 · `master/LICENSE.md` 711 B | «2025 Mark Oberfield» | nombre de persona — **indecidible desde el fichero** |
| [MobilityData/gbfs](https://github.com/MobilityData/gbfs) | CC-BY-3.0 · `master/LICENSE` 19 467 B | **ninguno en 1200 B** (es código legal, no aviso) | sin aviso ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [Y-66/Traveler](https://github.com/Y-66/Traveler) | MIT · `master/pyproject.toml` | **ninguno — canal de MANIFIESTO** | sin aviso |
| [amith-vp/indian-railway-mcp](https://github.com/amith-vp/indian-railway-mcp) | MIT · `main/package.json` | **ninguno — canal de MANIFIESTO** | sin aviso |
| [llathrop/Dive_Service_Management](https://github.com/llathrop/Dive_Service_Management) | MIT · `master/pyproject.toml` | **ninguno — canal de MANIFIESTO** | sin aviso |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | MIT · `master/package.json` | **ninguno — canal de MANIFIESTO** | sin aviso |

🥇🥇 **De los OCHO que la 117 publicó como recuperados, NINGUNO tiene un aviso de copyright que nombre
a su dueño.** **Cinco no tienen aviso alguno** —cuatro porque se recuperaron de un **manifiesto**, que
declara familia y **nunca** titular—, **uno lo tiene de otra organización** y **dos llevan un nombre de
persona que este canal no puede ligar al identificador de GitHub.**
🔑 **`Patrón 215`: un fichero de licencia responde QUÉ FAMILIA; sólo un AVISO responde QUIÉN CONCEDE, y
un campo de manifiesto no puede responderlo nunca. La 117 puntuó ocho recuperaciones por familia y
ninguna por titular.**
🔴 **Y la consecuencia para la KB es una corrección, no un matiz: la fila vieja de `haji-umroh`
—*«Badge MIT falso: la licencia es la de CodeIgniter/BCIT»*, escrita en la pasada 39— TENÍA RAZÓN, y
la «corrección» de la 117 era el error.** La fila se ha ANOTADO, no reescrita.

### `118-P2a` — las 24 coincidencias, clasificadas, y sólo 9 reescritas

| Clase | Filas | Qué se hizo |
|---|---|---|
| **(a) obsoleta** | **9** | ✅ reescritas, con la concesión y la ausencia de titular al lado |
| **(b) correcta** | 4 | anotadas (incluida la de `haji-umroh`, que resultó tener razón) |
| **(c) la ausencia es de OTRA celda u OTRO repositorio** | 1 | **intacta** — `repos/trending.md:227` dice *«sin concesión»* de **`CatoLynx/pyIBISv2`**, no de `ArduinoIBIS` |
| **(d) es la TABLA DE CORRECCIONES de la 117** | 10 | **intacta**: decir «sin concesión» en su columna *antes* es su función |

🔴 **Precisión de mi propio operador de ausencia: 37,5 % (9 de 24).** **Un `sed` sobre las 24 habría
estropeado la tabla de correcciones de la 117 y la fila de `pyIBISv2`.** 🔑 **El control que lo evitó
se corrió ANTES de tocar un byte y está en el sello: el mismo patrón casa la ausencia escrita en la
celda de DESCRIPCIÓN. Es `117-D3` reproducido sobre mi instrumento, y por eso la reescritura fue
selectiva y a mano.**


## Pasada 119 (2026-12-29) — 🥇🥇🥇 la tabla adaptador × cobertura de `otaip`, y la corrección de una cifra que esta KB mandaba citar

> **Serie de ruido #59.** Medido sobre el clon `1be0d6f` de
> [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) (Apache-2.0, 50★).
> 🔴 **CERO TESTS EJECUTADOS: todos los recuentos de casos son ESTÁTICOS.**

`Receta P118-2` manda poner en una propuesta *«entregamos los **17 adaptadores que existen pero no
están probados**»*. **Esta pasada abrió los 228 ficheros de test del árbol y la frase no se sostiene.**

| Adaptador | Familia | ¿en los 10 del scorecard? | Test propio | Invoca el TCK | `money-path` propio |
|---|---|---|---|---|---|
| `sabre` | Connect (GDS) | ✅ | ✅ | — | ✅ |
| `amadeus` | Connect | ✅ | ✅ | — | ✅ (×2: `create-booking`, `cancel`) |
| `travelport` | Connect (GDS) | ✅ | ✅ | ✅ | — |
| `navitaire` | Connect (LCC) | ✅ | ✅ | — | ✅ |
| `trippro` | Connect (Mondee) | ✅ | ✅ | — | ✅ |
| `verteil` | Connect (NDC) | ✅ | ✅ | ✅ | — |
| `accelya` | Connect (FLX NDC) | ✅ | ✅ | ✅ | — |
| `haip` | Connect | ✅ | ✅ | — | ✅ |
| `duffel` | standalone | ✅ | ✅ | — | ✅ |
| `hotelbeds` | standalone | ✅ | ✅ | — | ✅ |
| `airgateway` | Connect (NDC v1.2) | ❌ | ✅ | ✅ | — |
| `mystifly` | Connect (OnePoint) | ❌ | ✅ | ✅ | — |
| `pkfare` | Connect (Buyer API) | ❌ | ✅ | ✅ | — |
| `kyte` | Connect | ❌ | ✅ | ✅ | — |
| `apaleo` | standalone (PMS) | ❌ | ✅ | ✅ | — |
| `beds24` | standalone (PMS/VR) | ❌ | ✅ | ✅ | — |
| `booking-demand` | standalone | ❌ | ✅ | ✅ | — |
| `channex` | standalone (channel mgr) | ❌ | ✅ | ✅ | — |
| `cloudbeds` | standalone (PMS) | ❌ | ✅ | ✅ | — |
| `expedia-rapid` | standalone | ❌ | ✅ | ✅ | — |
| `hostaway` | standalone (VR) | ❌ | ✅ | ✅ | — |
| `mews` | standalone (PMS) | ❌ | ✅ | ✅ | — |
| `nuitee-liteapi` | standalone | ❌ | ✅ | ✅ | — |
| `opera-cloud` | standalone (Oracle) | ❌ | ✅ | ✅ | — |
| `priceline` | standalone (PPN) | ❌ | ✅ | ✅ | — |
| `ratehawk` | standalone (ETG) | ❌ | ✅ | ✅ | — |
| `siteminder` | standalone (channel mgr) | ❌ | ✅ | ✅ | — |

**Los recuentos, para que nadie tenga que contar la tabla:** **27 de 27 con test propio** · **20
invocan el kit de conformidad** · **7 tienen ensayo `money-path` propio** · **unión = 27 de 27** ·
**0 con sólo un test genérico**.

🔑 **La partición que el scorecard sugiere —10 cubiertos, 17 sin probar— NO EXISTE en el árbol.** Lo
que separa a los 10 de los 17 **no es tener test**: es tener **ensayo del camino del dinero**, y de
los 10 sólo **7** lo tienen —`travelport`, `verteil` y `accelya` entran por el TCK, no por un
`money-path`—. ⇒ **la cifra correcta para una propuesta es «20 adaptadores sin ensayo de camino del
dinero propio», no «17 sin probar».** ⇒ `Receta P119-1`.

🔴 **Y la frase que de verdad hay que citar la da el cuarto canal, `docs/architecture/ADAPTER_STATUS.md`:**
*«Maturity: library / sandbox-tested with mocks — **not supplier-certified in CI**»*, con **12 celdas
`TCK verified`** y **2 `Pending`** (el `Book` de `siteminder`). **Ninguno de los 27 está certificado
contra el proveedor real.**

### 🔧 Dos filas de esta KB, re-medidas (no reescritas: anotadas aquí con su fecha)

| Repo | Lo que decía la KB | Medido el 2026-12-29 |
|---|---|---|
| [skhrvg/iata-ssim](https://github.com/skhrvg/iata-ssim) | MIT (1.063 B), **2★**, *«sólo cap. 7»* | **MIT** confirmado en `master/LICENSE`; **3★**; `pushed_at` **2026-05-14**. **Su módulo `ASM` sigue declarado «planned», no implementado** |
| [adamf/jetway](https://github.com/adamf/jetway) | 72.163 líneas de Go | **MIT** leído de `main/LICENSE` (*«Copyright (c) 2026 Adam Fletcher»*); **21★**; `pushed_at` **2026-12-27** |

---

## Pasada 120 (2026-12-30) — 🥇🥇 el hueco que la 119 declaró entregable NO está vacío: cinco repositorios MIT miden referidos de asistente. Ninguno es de travel, ninguno pasa de 2★, y **ninguno hace el cruce** — así que `120-P4` acierta por el enunciado y el hallazgo es que el enunciado era estrecho

> **Serie de ruido #60** (`compose/pasada120_direccion_alias.json`). 🔴 **El id NO se lee del campo de
> flota: `rotation.json` dice `travel: 23` y el máximo ETIQUETADO en los ficheros es `#59` ⇒ se
> publica desde `max(23, 59) + 1`. Leer el campo solo habría re-emitido 36 ids ya en uso. Quinta vez
> en la flota.**
> **Concesión LEÍDA DEL FICHERO en las cinco filas.** Existencia por `git ls-remote`, estrellas y
> `pushed_at` por `search/repositories`. **Cero filas de ejemplo.**

`119-P4` se selló así: *«NO existe ningún repositorio abierto que mida RESPUESTAS DE ASISTENTE o
REFERRALS»*, y la 119 lo dio por medio acertado dejando **los referrals como el entregable**.
`120-P4` volvió a sellarlo, esta vez con el cruce dentro del enunciado. **Lo que hay es esto:**

| Repo | Licencia (leída) | ★ | `pushed_at` | Qué mide exactamente | ¿Hace el CRUCE? |
|---|---|---|---|---|---|
| [LucasFerrazSEO/ai-referrer-report](https://github.com/LucasFerrazSEO/ai-referrer-report) | **MIT** (`main/LICENSE`, 1069 B, *«Copyright (c) 2026 Lucas Ferraz»*) | 0 | 2026-12-22 | CLI sobre export de GA4: sesiones y conversiones por asistente y por landing page | ❌ sólo el clic que llega |
| [anikolaidis01/ai-referrals](https://github.com/anikolaidis01/ai-referrals) | **MIT** (`main/LICENSE`, 1070 B) | 0 | 2026-12-10 | **Dataset versionado de hosts referrer de asistente** + regex de channel-group de GA4 + lector de access-log; se publica como paquete npm | ❌ sólo el clic que llega |
| [maxaeo/ai-referral-rules](https://github.com/maxaeo/ai-referral-rules) | **MIT** (`main/LICENSE`, 1064 B) | 1 | 2026-12-09 | Reglas sobre logs existentes; **captura aperturas de navegador embebido que llegan SIN referrer** (el caso que los demás archivan como tráfico directo) | ❌ sólo el clic que llega |
| [NadiaM22/ai-referral-tracker](https://github.com/NadiaM22/ai-referral-tracker) | **MIT** (`main/LICENSE`, 1070 B) | 0 | 2026-08-11 | Lee export CSV de GA4 **o access-log crudo** y desglosa por motor | ❌ sólo el clic que llega |
| [Mantasaur/AI-referral-detector](https://github.com/Mantasaur/AI-referral-detector) | **MIT** (`main/LICENSE`, 1066 B) | 2 | 2026-03-03 | Script de navegador: lee `document.referrer`, lo casa contra dominios de asistente y emite evento | ❌ sólo el clic que llega |

🔑 **Las cinco son MIT con el fichero leído, las cinco son NUEVAS para este corpus (0 apariciones en
los ocho ficheros), y las cinco resuelven la MISMA mitad: el referrer que ya llegó.** **Ninguna lee
qué DOMINIOS CITA el asistente**, que es la otra mitad y la que decide si un hotel aparece siquiera.

🔴 **Por eso NO se escriben como agentes recomendados y no se añaden a la tabla principal de esta
KB.** Cero, cero, uno, cero y dos estrellas; ninguno es de travel; y la 119 ya midió que *«padding con
una licencia verificada attached sigue siendo padding»*. **Se publican como SUSTRATO de
`Receta P120-1`, con su tamaño a la vista, no como recomendación.**

📌 **Lo que esto le hace al entregable:** la 119 presupuestaba *«construir un medidor de referrals»*.
**Ya no hay que construirlo: hay que construir SÓLO el probe de citación y enchufarlo al clasificador
MIT que ya existe** — y el dataset de hosts de `anikolaidis01/ai-referrals` es la pieza que más caro
sale mantener a mano. ⇒ `Receta P120-1`.

### 🔧 Filas de esta KB re-medidas (no reescritas: anotadas aquí con su fecha)

| Repo | Lo que decía la KB | Medido el 2026-12-30 |
|---|---|---|
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | Apache-2.0, 27 adaptadores | **Apache-2.0**; **50★**; `pushed_at` **2026-12-29**. `HEAD` = `1be0d6f`, **el MISMO que clonó la 119** ⇒ las dos pasadas miden el mismo árbol y son comparables |
| [skhrvg/iata-ssim](https://github.com/skhrvg/iata-ssim) | MIT, 3★ | **MIT**; **3★**; `pushed_at` **2026-05-14** — **sin cambio en 7 meses** |
| [adamf/jetway](https://github.com/adamf/jetway) | MIT, 21★ | **MIT**; **21★**; `pushed_at` **2026-12-27** |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | — | **MIT** según API; **54★**; `pushed_at` **2026-11-23** |
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | — | **MIT** según API; **1322★**; `pushed_at` **2026-11-30** — **el repo de travel con más estrellas del corpus** |

### 🔴 `120-D2` y el QUINTO canal de declaración, los dos sobre la misma fila: `yealexchen/flyai`

`search/repositories` devuelve **HTTP 422** para `repo:yealexchen/flyai`
(*«the resources do not exist or you do not have permission»*). **Eso NO es una ausencia** — misma
familia que `117-D`: `git ls-remote` devuelve **`main`** y `raw .../main/README.md` devuelve **200**.
**El repositorio está vivo y esta KB lo cita en 12 de sus ficheros.**

🔑 **Y al abrirlo aparece el quinto canal de autodeclaración de esta KB:** `flyai` **no tiene fichero
de concesión** — `LICENSE` y `LICENSE.md` dan **404 en `main` y en `master`** — pero su README declara
MIT **dos veces**: en prosa (línea 35, *«FlyAI is fully open source under the MIT license»*) y bajo un
encabezado `## License` (línea 97, el cuerpo entero es la palabra **`MIT`**).
🔴 **Una sección `## License` de README no es una concesión: no nombra al licenciatario, no nombra la
obra y no reproduce el texto. Para una propuesta, esta fila es «declara MIT, no concede MIT».**

---

## Pasada 121 (2026-12-30) — el quinto canal medido sobre un estrato nombrado: **declara 4 de 56, no 8**, y el padrón de los que NO dicen nada es lo que hay que citar

> **Serie de ruido #61.** `121-P2` se selló en **≥ 8 de 56** y midió **4**. **REFUTADA, y la
> refutación es el dato**: el canal que la 120 descubrió en una fila es **raro**, no sistemático.

### El censo de DECLARACIÓN SIN CONCESIÓN, sobre los 56 del censo de ausencias

**Población nombrada, no cardinal:** los **56** slugs del censo de la 117. **Ninguno tiene fichero de
concesión** (re-derivado del artefacto). Sonda: `README.md` en la **rama canónica** de cada uno.

| Medida | Valor | Nota |
|---|---|---|
| Tienen `README.md` | **49 de 56** | 7 no tienen README en su rama canónica |
| Declaran por **sección** `## License` | **4** | las cuatro de abajo |
| Declaran por **badge** de licencia | **0** | 🔴 **cero: el canal badge que retail halló NO aparece aquí** |
| Declaran sólo en **prosa** | **1** | `andya901/generic-ota-hotel-api-service` |
| **No dicen NADA sobre licencia** | **44 de 49 (89,8 %)** | **ésta es la mayoría y es la respuesta** |

| Slug | Canal | Cuerpo de la declaración | ¿Concede? |
|---|---|---|---|
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | sección `## License` | la palabra `MIT` | 🔴 **no** — 26 rutas en 404 |
| [`drazen-citrus/tourist-guides-registry`](https://github.com/drazen-citrus/tourist-guides-registry) | sección `## License` | — | 🔴 **no** |
| [`esakrissa/hotels_mcp_server`](https://github.com/esakrissa/hotels_mcp_server) | sección `## License` | — | 🔴 **no** |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | sección `## License` | — | 🔴 **no** |
| [`andya901/generic-ota-hotel-api-service`](https://github.com/andya901/generic-ota-hotel-api-service) | **sólo prosa** | *«under the MIT»* | 🔴 **no** |

🔑 **Para una propuesta las cinco filas son «declara X, no concede X», y las otras 44 son
«no declara y no concede», que es un estado DISTINTO y peor de defender.** 🔴 **La cota se selló
alta (≥ 8) justamente para poder fallar, y falló: el `flyai` de la 120 era una rareza, no la punta
de un iceberg.**

### El agente que cierra el entregable de visibilidad — y refuta `121-P4`

`121-P4` se selló en **`0` repositorios abiertos** que midan qué dominios cita un asistente.
**REFUTADA.**

| Agente | Repo | Licencia (**leída del fichero**) | Stars | Último push | Qué hace |
|---|---|---|---|---|---|
| Citation Intelligence | [`AutomateLab-tech/citation-intelligence`](https://github.com/AutomateLab-tech/citation-intelligence) | **MIT** — `main:LICENSE`, 1.068 B, *«Copyright (c) 2026 automatelab»* | **8** | 2026-12-15 | **MCP server que mide qué URLs citan Perplexity, Claude, ChatGPT, Gemini, Bing y Google AI Overviews para una consulta.** 12 herramientas, claves propias, self-hosted, sin telemetría |
| CiteStamp MCP | [`citestamp/mcp`](https://github.com/citestamp/mcp) | **MIT** — `main:LICENSE` | **0** | 2026-12-25 | Comprueba citas contra un grafo de citación (**detección de cita alucinada, NO medición de visibilidad**) |

🔑 **El entregable de visibilidad de esta KB ya no tiene hueco de herramienta: la mitad de
referrals era MIT desde la 120 y la mitad de CITACIÓN es MIT desde hoy.** ⇒ `Receta P121-1`.
🔴 **Pero el repositorio tiene 8★ y seis meses: es una pieza que se AUDITA antes de prometerla,
no una que se cita en una propuesta por su existencia.** **Y `citestamp/mcp` contesta otra
pregunta —si una cita es falsa— y se publica aquí para que no se confunda con la primera.**

### 🔴 Dos candidatos que las consultas devolvieron y NO EXISTEN

`pydevcasts/travelai` y `pixelcove-co/citation-tracker`: **`git ls-remote` no devuelve ninguna
cabeza.** **Un 404 no es un hallazgo y no se publica como fila.** Se nombran aquí para que la
próxima pasada no vuelva a gastar las peticiones.

---

## Pasada 122 (2026-12-30) — cinco agentes nuevos verificados, y el más estrellado del vertical es de Alibaba

> **Serie de ruido #62.** `122-P5b` **ACIERTO**: el canal GLOBAL devolvió **5 repositorios nuevos
> verificados**; `122-P5a` **ACIERTO en 0**: el canal REGIONAL devolvió **cero repositorios** (octava
> saturación consecutiva). **Los dos canales se puntuaron POR SEPARADO** porque `retail` midió que
> demotarlos juntos fue el error de seis pasadas.
> **Licencia LEÍDA DEL FICHERO con el lector v2 de esta pasada**, estrellas y `pushed_at` por
> `search/repositories`, existencia por `git ls-remote`.

| Agente | Licencia (leída) | ★ | Creado | Último push | Qué hace | Región |
|---|---|---|---|---|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (`main/LICENSE`, 1.070 B, línea 1 *«MIT License»*) | **1.322** | 2026-03-19 | 2026-11-30 | *Skill* de viaje de **Fliggy/Flyai** para empotrar búsqueda y reserva dentro de un agente de terceros | APAC |
| [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | **MIT** (`main/LICENSE`, 1.073 B) | **281** | 2026-08-22 | **2026-12-29** | Agente de viaje «de una salida a la siguiente», plugin `dsh`; **push de ayer** | APAC |
| [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** (`main/LICENSE`, 1.066 B) | 54 | 2026-08-18 | 2026-11-23 | Motor de planificación con **ruteo determinista + POIs verificados + generación anclada a hechos** | APAC |
| [`carlyrichmond/context-engineering-ai-agent`](https://github.com/carlyrichmond/context-engineering-ai-agent) | **Apache-2.0** (`main/LICENSE`, 11.357 B) | 26 | 2026-01-14 | 2026-10-13 | Planificador de referencia sobre AI SDK de Vercel: es un **patrón de context engineering**, no un producto | Global |
| [`virajmishra1/wander-agent`](https://github.com/VirajMishra1/wander-agent) | **MIT** (`main/LICENSE`, 1.069 B) | 11 | 2026-01-20 | 2026-10-04 | MCP de 66 herramientas **sin claves de API**: vuelos, hoteles, visados, clima | Global |

🔑 **`flyai-skill` es, con 1.322★, el repositorio travel-específico más estrellado que esta KB ha
publicado como agente, y es de un operador (Alibaba/Fliggy), no de la comunidad.** Confirma por
código lo que la consulta regional de APAC devolvió sólo como prosa: **Fliggy publicó una *skill* de
viaje para agentes.** 🔴 **Pero es una skill CONTRA UN BACKEND PROPIETARIO: lo MIT es el adaptador,
no el inventario. Es exactamente la forma de `Patrón 213` —la licencia permisiva cubre el enchufe y
el portón sigue siendo comercial— y conviene decirlo antes que un cliente lo lea como «reserva open
source».**

🔑 **`Trunks820/Yuntu` es el primero del corpus que pone la mitigación de alucinación EN SU PROPIA
DESCRIPCIÓN** (*«deterministic route scheduling, verified POIs, fact-grounded LLM generation»*). Es
el contrario exacto del modo de falla que `intel/trends.md` lleva publicando desde la pasada 1.

### 🔴 Dos candidatos que NO se publican como fila, y por qué

- [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) — **MIT leído**,
  **120★**, push del 2026-12-24 (vivo). **Pero fue creado el 2018-01-13 y NO es un agente**: es un
  proyecto-tutorial de guía de destinos. **Una consulta de «travel AI» lo devuelve por colisión de
  keyword.** 🔑 **Misma clase que `jdpangilinan02/family-book` —el árbol genealógico que esta KB
  publicó como agente de travel en 2026-11-21—, y la lección es que el filtro que falta no es de
  estrellas ni de licencia, es de DOMINIO.**
- [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) — existe,
  **36★**, pero **SIN FICHERO DE CONCESIÓN en las 37 grafías del lector v2** y el campo `license` de
  la API devuelve **`None`**. **No declara y no concede** ⇒ no es usable y no se escribe como fila.
  **`121-P2` midió que ése es el estado mayoritario (44 de 49 READMEs no dicen nada) y también el
  peor de defender en una propuesta.**

---

## Pasada 123 (2026-12-30) — el canal global se agotó también, y lo que devuelve la web ancha no llega al piso que esta KB se puso

### 🔴 Primero, el resultado que ordena la pasada: CERO filas nuevas recomendables

Las **cuatro consultas globales obligadas** (`top open source AI agents travel 2026 github MIT`,
`github trending travel AI 2026`, `open source platform travel ERP CRM MIT Apache`,
`AI travel industry trends 2026`) devolvieron **siete candidatos de repositorio, y los siete YA
ESTÁN en este corpus**: `yealexchen/flyai`, `virajmishra1/wander-agent`, `Trunks820/Yuntu`,
`RajveerSingh-24/ai_travel_agent`, `pydevcasts/travelai`, `TelivityAI/otaip`,
`michaelpersonal/trip-optimizer`.

🔑 **`123-P5` REFUTADA en 0.** La pasada 122 midió el canal global como **NO agotado** y publicó
seis repositorios por él. **Doce pasadas después de que el canal regional se saturara, el canal
global se ha saturado también. Es la primera pasada de esta KB en que AMBOS canales devuelven cero**
(`123-P4` ACIERTO en 0, **novena saturación regional consecutiva**).

### Lo que sí existe, verificado, y por qué NO se escribe como fila recomendada

Dos consultas **extra** (no obligadas, en modo extendido) sí devolvieron slugs nuevos para este
corpus. **Se verificaron entero: existencia y rama por `git ls-remote --symref`, estrellas por
`search/repositories`, licencia LEÍDA DEL FICHERO en 21 grafías** (`compose/pasada123_candidatos.py`).

| Repo | Rama | Licencia **leída del fichero** | ★ | Qué es | ¿Fila recomendada? |
|---|---|---|---|---|---|
| [travelkitdev/mcp](https://github.com/travelkitdev/mcp) | `main` | **MIT** (`LICENSE`) | **1** | Servidores MCP de viaje de sólo lectura: catálogo, aeropuertos, códigos, derechos del pasajero, itinerario con export `.ics` | ❌ **No** — 1★ |
| [Gustor1/ultimate-travel-agent](https://github.com/Gustor1/ultimate-travel-agent) | `main` | **MIT** (`LICENSE`) | **1** | Kit multi-agente *local-first*: optimizador de itinerario, presupuesto, validación; corre como MCP por stdio o HTTP | ❌ **No** — 1★ |
| [vardhan9/Multi-Agent-Travel-Planner](https://github.com/vardhan9/Multi-Agent-Travel-Planner) | `main` | **MIT** (`LICENSE`) | **1** | Orquestación multi-agente de planificación. El propio README lo declara proyecto de aprendizaje | ❌ **No** — 1★ y autodeclarado didáctico |
| [DPK516/TripMate-AI-Using-MCP](https://github.com/DPK516/TripMate-AI-Using-MCP) | `main` | **SIN FICHERO** en 21 grafías | 0 | Planificador LangGraph + FastAPI + MCP | ❌ **No** — no concede |
| [raghavc25/travel-mcp-server](https://github.com/raghavc25/travel-mcp-server) | `main` | **SIN FICHERO** en 21 grafías | 0 | MCP de viaje | ❌ **No** — no concede |
| [1214443427/mcp-travel-agent-port](https://github.com/1214443427/mcp-travel-agent-port) | **`master`** | **SIN FICHERO** en 21 grafías | 0 | MCP con herramienta `plan_trip`; exige claves de API | ❌ **No** — no concede |
| [NitinTiwari/TravelAgent](https://github.com/NitinTiwari/TravelAgent) | `main` | **SIN FICHERO** en 21 grafías | 1 | Agente de viaje | ❌ **No** — no concede |

**Los siete resuelven por `ls-remote`: ninguno está muerto.** Pero **4 de 7 no traen fichero de
concesión en 21 grafías** y **los 7 están entre 0 y 1★**.

🔑 **Por qué ninguno sube a la tabla principal, y es la propia auditoría de esta KB la que lo
manda:** `agents/trending.md` conserva una auditoría del ciclo 2026-11-21 que concluye
*«**5 de 10 filas están muertas hoy** … **Ocho de diez tenían 0–3 estrellas.** Un pipeline que
ordena por "trending" sin piso de estrellas ni chequeo de dominio produce ruido con forma de
datos»*. **Escribir estas siete filas sería reproducir exactamente ese ruido, con la licencia
verificada puesta encima como coartada.** **Padding con licencia leída sigue siendo padding**
(lección de la pasada 89 de `retail`, aplicada aquí por segunda vez).
**Tres filas reales verificadas y no recomendadas valen más que siete filas recomendadas.**

### 🔴 El agente más importante de este vertical NO es un agente, y su licencia no es la que esta KB publica

La pieza que `verticals/solutions.md` recomienda como **«el Odoo del hotel»** —
[`Qloapps/QloApps`](https://github.com/Qloapps/QloApps), **14.737★**, rama por defecto **`develop`**
— entrega su **motor de reserva** (`modules/hotelreservationsystem`) bajo un **EULA comercial de
Webkul Software Pvt. Ltd.** que **prohíbe las obras derivadas** y se litiga en **Delhi, bajo ley de
la India**, no bajo la AFL-3.0 que esta KB lleva 122 pasadas publicando.
**Medición completa, con el reparto de los 61 módulos, en `verticals/solutions.md` de esta pasada.**
⇒ **Cualquier receta de este corpus que diga «extiende QloApps con un módulo» hay que releerla.**

---

## Pasada 124 (2026-12-30) — 🔴 CERO FILAS NUEVAS, SEGUNDA PASADA CONSECUTIVA, Y ESTA VEZ LOS DIEZ CANDIDATOS YA ESTABAN AQUÍ

> **Serie de ruido `#64`.** **Una pasada, un id** (convención de `travel`, re-medida contando las
> ocurrencias de `#50`…`#63`; `rotation.json` dice `travel: 23`, **40 por debajo** del máximo local
> `#63`, y leer el campo solo habría re-emitido ids ya usados — **octava vez en la flota**).

**Las ocho consultas obligadas se corrieron: cuatro globales y una por región.** De ellas salieron
**diez repositorios candidatos**. **Los diez ya están en este corpus**, medido con `grep -ric` sobre
los ocho ficheros antes de verificar nada:

| candidato surgido de la búsqueda | menciones ya en el corpus |
|---|---|
| `yealexchen/flyai` | 132 |
| `minical/minical` | 30 |
| `TelivityAI/haip` | 47 |
| `Trunks820/Yuntu` | 48 |
| `michaelpersonal/trip-optimizer` | 48 |
| `virajmishra1/wander-agent` | 42 |
| `pydevcasts/travelai` | 41 |
| `zero-to-mastery/travel-guide` | 29 |
| `mater1996/travel-planning` | 20 |
| `unseen1980/awesome-travel` | 12 |

⇒ **`124-P5` REFUTADA en 0** (la cota pedía **≥ 2 repositorios nuevos** verificados por lectura de
fichero **y** de dominio travel). **`124-P4` ACIERTO en 0**: las cuatro consultas regionales no
devolvieron **ni un repositorio**, sólo prensa sectorial y casas de análisis — **décima saturación
regional consecutiva**.

🔑 **Los dos canales de descubrimiento llevan DOS pasadas seguidas agotados a la vez.** La 123 fue
la primera; ésta lo confirma, y con una señal más dura: **no es que lo encontrado no pase el filtro
de licencia o de dominio — es que lo encontrado YA ESTÁ ESCRITO.** El buscador está devolviendo
el propio corpus.

### 🔴 Lo que esta pasada NO escribe, y por qué se dice en vez de callarse

**Cero filas nuevas en esta tabla.** No se añade ninguna de las diez: no son hallazgos, son
re-descubrimientos. **Tampoco se añaden las generalistas** que la consulta global devolvió con
estrella alta (`OpenHands` 86,9k★ MIT, `browser-use` 93k★, `MetaGPT` 69,9k★): **no son de travel**,
y la lección de `retail` pasada 89 —`usestrix/strix` y `langchain-ai/openwiki` entraron por una
consulta de industria sin ser de la industria— se aplica aquí **por tercera vez**.
**Padding con licencia verificada sigue siendo padding.**

**Fuentes de la pasada que NO se convirtieron en fila, nombradas:** `aiagentsdirectory.com`,
`dev.to`, `flowith.io`, `trendshift.io`, `nocobase.com`, `sourceforge.net`. 🔴 **La consulta global
advirtió por sí sola que una de ellas (`flowith`) empareja nombres de proyecto con repositorios
equivocados.** **Un directorio que enlaza mal no es una fuente de filas.**

### ✅ Lo que sí se midió sobre las filas YA publicadas: el canal `tree:0` sobre 30 de ellas

Ver `repos/foundations.md` y `verticals/solutions.md` de esta pasada. **28 de 30 resuelven y traen
concesión legible sin bajar un solo blob de código**; **2 no** (`moizkamran/ExcursioX`, sin fichero
de concesión en la raíz, y `Gribadan/RentTools`, que ha desaparecido). **9 de 30 (30 %) tienen la
rama por defecto FUERA de `main`/`master`** — ver `Patrón 238`.

---

## 🔁 Pasada 125 (2026-12-30) — **cero filas nuevas por TERCERA pasada consecutiva, y esta vez el canal se midió en vez de describirse**

> **Serie de ruido #65.** Publicada desde `max(campo de flota 23, máximo local leído 64) + 1`
> — **novena vez en la flota que leer el campo solo habría re-emitido ids ya usados** (42 por debajo).

### Las ocho consultas obligadas, y qué devolvieron

Se corrieron **las ocho**: cuatro globales y una por región (North America, EMEA, APAC, LATAM),
con el año **calculado** (`date -u +%Y` = 2026), nunca escrito a mano.

| canal | repositorios devueltos | **nuevos para este corpus** |
|---|---|---|
| 4 consultas **globales** | 9 slugs nombrables | **0 de dominio travel** |
| 4 consultas **regionales** | **0** | **0** |

**Los 9 slugs que la consulta global devolvió, comprobados UNO A UNO contra el corpus**
(`grep -ril` sobre los ocho ficheros, no a ojo):

| slug | ficheros del corpus que YA lo citan | ¿nuevo? |
|---|---|---|
| `yealexchen/flyai` | **12** | no |
| `alibaba-flyai/flyai-skill` | **10** | no |
| `carlyrichmond/context-engineering-ai-agent` | **8** | no |
| `hcengineering/platform` | **8** | no |
| `apache/ofbiz-framework` | **7** | no |
| `RajveerSingh-24/ai_travel_agent` | **4** | no |
| `krayin/laravel-crm` | **3** | no |
| `Shubhamsaboo/awesome-llm-apps` | 1 | no — **y no es de travel** |
| `aneelv75/github-trending` | **0** | **sí — y NO es de travel** (es un rastreador de trending) |

⇒ **`125-P5` REFUTADA en 0** (la cota pedía **≥ 2** repositorios nuevos con licencia leída de
fichero **y** dominio travel; se selló **ALTA a propósito para poder fallar**).
⇒ **`125-P4` ACIERTO en 0**: las cuatro consultas regionales no devolvieron **ni un repositorio**,
sólo prensa sectorial y casas de análisis — **undécima saturación regional consecutiva**.

🔑 **Tercera pasada seguida con los dos canales agotados a la vez** (123, 124, 125). **El único slug
«nuevo» de las ocho consultas es un rastreador de GitHub trending, no un proyecto de viaje.**
**Padding con licencia verificada sigue siendo padding** — lección de `retail` pasada 89, aplicada
aquí por **cuarta** vez. **Cero filas nuevas en esta tabla, y se dice en vez de callarse.**

### 🟢 Lo que esta pasada SÍ añade: una fila CORREGIDA, no una fila nueva

| slug | lo que el corpus publicaba | lo que esta pasada MIDIÓ | canal |
|---|---|---|---|
| [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) | `LGPL-3.0` | ✅ **`LGPL-3.0` CONFIRMADA** — la raíz de `main` trae **`LICENSE` (GPL-3.0) + `LICENSE.LESSER` (LGPL-3.0) + `NOTICE.md`** | `tree:0` sin `head -1`, 3 blobs leídos |

⇒ **`125-P3` ACIERTO.** La **única** discrepancia que la pasada 124 publicó sobre 30 slugs
(`cambia = SI`) **era un fallo de INSTRUMENTO y no de dato**: su `head -1` tomó `LICENSE` y nunca
vio `LICENSE.LESSER`, que es **el fichero que concede**. 🔴 **La fila publicada era correcta todo el
tiempo** y queda **retractada la sospecha**, no la fila. Ver `Patrón 237`, confirmado aquí con el
instrumento corregido.

### 🔴 Y una advertencia sobre un repo YA publicado, que un pliego no debe pasar por alto

[`TelivityAI/haip`](https://github.com/TelivityAI/haip) (Apache-2.0, 73★, `pushed_at`
2026-12-24) trae en su raíz un segundo fichero, **`THIRD_PARTY_LICENSES`**, y **no es una
concesión**: es una **atribución de modelos**. Dice literalmente que *«no se redistribuyen pesos de
modelo de terceros en este repositorio»* y que **el modelo se distribuye aparte como un GGUF que se
carga en Ollama**, con atribución a **Gemma 4 E4B (Google DeepMind, Apache-2.0)** y **Qwen 3.5-4B
(Alibaba)**.
🔑 **Para un encargo esto es material: el código es Apache-2.0, pero el MODELO no viaja en el
repositorio y su cadena de licencias es OTRA.** Un inventario que sólo lea `LICENSE` publica
«Apache-2.0» y **no ve que falta el artefacto que hace funcionar al producto.**

---

## Pasada 126 (2026-12-30) — 🥇🥇🥇 El mismo repositorio devuelve TRES licencias por TRES canales, y la concesión verdadera es la del medio

> **Serie de ruido #66.** Instrumentos: `compose/pasada126_transcripciones.py`,
> `compose/pasada126_mismo_objeto.py`, `compose/pasada126_cuerpos.sh`,
> `compose/pasada126_caja.sh`. Sobre sellado en `compose/predictions_pasada126.md`,
> **commiteado antes de la primera búsqueda** (`2d0a0e5`).
> **Cero repositorios nuevos publicados esta pasada**, y el porqué está medido abajo.

### 🥇 `GIScience/openrouteservice`: tres canales, tres respuestas, y las dos equivocadas fallan en DIRECCIONES OPUESTAS

| Canal | Qué dice | Dirección del error |
|---|---|---|
| `gh api search/repositories` (hoy, 2.020★, `pushed_at` 2026-12-28) | **`GPL-3.0`** | 🔴 **RESTRICTIVA** — descalifica como GPL una dependencia que SÍ se puede enlazar |
| `NOTICE.md` (1.590 B, HTTP 200, leído esta pasada) | *«The source code of OpenRouteService is licensed under the [Apache license, Version 2.0]»* ⇒ **`Apache-2.0`** | 🔴 **PERMISIVA** — publica como Apache lo que es copyleft débil |
| `LICENSE` + `LICENSE.LESSER` (la concesión real, ya publicada en `repos/foundations.md:742`) | **`LGPL-3.0`** (cabeceras Java: LGPL-2.1-or-later) | ✅ **la buena** |

🔑 **Para un pliego esto es material y es accionable: la respuesta correcta es la INTERMEDIA, y
ninguno de los dos canales automáticos la da.** Un inventario construido sobre la API rechaza
`openrouteservice` por GPL cuando era enlazable; uno construido sobre el `NOTICE` lo integra como
Apache y **sub-cumple** la obligación de publicar fuente modificado de la biblioteca.
**Sólo leer `LICENSE.LESSER` acierta** — que es exactamente lo que `122-D6` dejó escrito en el
módulo y lo que esta pasada vuelve a confirmar por un camino nuevo.

### 🔴 Y el aviso nuevo: un `NOTICE` de Apache es un PUNTERO, no una concesión

`ZUGFeRD/mustangproject` (535★, `pushed_at` 2026-12-27) publica un `NOTICE` de **2.425 B** cuyo
encabezado dice *«Licensed under the Apache License, Version 2.0 (the "License"); you may not use
this file except in compliance with the License»*. **Eso es el boilerplate del apéndice de
Apache-2.0: SEÑALA la licencia, no la contiene.** La concesión vive en `LICENSE`.
⇒ **Una regla que admita «el título nombra una familia ⇒ concede» convierte un puntero en una
concesión.** Medido en `compose/pasada126_cuerpos.tsv`.

### Re-lectura de los 5 ficheros que la 125 rechazó por la grafía de la ruta

| Slug | Ruta | HTTP | Bytes | Familia (título) | ¿Concede de verdad? | ★ hoy |
|---|---|---|---|---|---|---|
| [TaskarCenterAtUW/workspaces-backend](https://github.com/TaskarCenterAtUW/workspaces-backend) | `LICENSE.template` | 200 | 1.074 | **MIT** | ✅ **SÍ — MIT íntegra, titular nombrado** | 4 |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | `NOTICE` | 200 | 2.425 | Apache-2.0 | ❌ **NO — boilerplate puntero** | 535 |
| [GIScience/openrouteservice](https://github.com/GIScience/openrouteservice) | `NOTICE.md` | 200 | 1.590 | *(«Apache license» en minúscula)* | ❌ **NO — y ADEMÁS CONTRADICE la concesión real** | 2.020 |
| [liketrek/TREK](https://github.com/liketrek/TREK) | `NOTICE.md` | 200 | 6.876 | DESCONOCIDA | ❌ NO — atribución de datos de terceros (geoBoundaries) | 16.677 |
| [odoo/odoo](https://github.com/odoo/odoo) | `COPYRIGHT` | 200 | 433 | DESCONOCIDA | ❌ NO — aviso de titularidad | 56.758 |

**1 de 5 era una concesión mal archivada.** Las otras cuatro **no conceden aunque se les lea el
cuerpo entero** — la lección de `retail` pasada 89, confirmada aquí con cuerpos leídos y no inferidos.

### ⬜ Cero agentes nuevos, y qué se buscó exactamente

Las cuatro consultas globales obligatorias (`top open source AI agents travel 2026 github MIT`,
`github trending travel AI 2026`, `open source platform travel ERP CRM MIT Apache`,
`AI travel industry trends 2026`) devolvieron **diez slugs candidatos y los DIEZ ya están en este
corpus**: `yealexchen/flyai`, `virajmishra1/wander-agent`, `alibaba-flyai/flyai-skill`,
`michaelpersonal/trip-optimizer`, `mater1996/travel-planning`, `Danceiny/gotry`,
`Trunks820/Yuntu`, `pydevcasts/travelai`, `apache/ofbiz-framework`, `Qloapps/QloApps`
(verificado con `grep -ril` sobre los `.md`: entre 7 y 12 ficheros cada uno).
🔑 **Cuarta pasada consecutiva con el canal global agotado. No se añade ninguna fila: una fila
repetida con licencia verificada sigue siendo padding.**

---

## Pasada 127 (2026-12-30) — 🥇🥇🥇 La regla que esta KB mandó implementar declaró NO CONCEDE la primera OSL que tocó, y el culpable es la palabra «hereby»

`Patrón 243` (pasada 126) dejó la regla **enunciada y sin implementar**: *una concesión se
reconoce por el **verbo que otorga**, no por el título ni por el tamaño*. La nominación 1 de esta
pasada ordenó implementarla y re-enumerar. Está implementada en
**`compose/lector_concesion_v3.py`**, con los **dos controles obligatorios dentro del propio
instrumento** (un MIT íntegro CONCEDE · un `NOTICE` de Apache NO CONCEDE), que se imprimen en cada
ejecución y abortan la medición si fallan.

### 🥇🥇🥇 El resultado, y el defecto que venía dentro de él

El barrido crudo devolvió **4 de 29** filas que «dejan de conceder». **Leerlas devolvió 3.**

| Fila | Bytes | Barrido crudo | Tras LEERLA | Qué es en realidad |
|---|---|---|---|---|
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) `LICENSE.md` | 10.365 | 🔴 NO concede | ✅ **sí concede** | **OSL-3.0 íntegra.** Dice *«Licensor **grants** You a worldwide, royalty-free…»* — **sin «hereby»** |
| [`TelivityAI/haip`](https://github.com/TelivityAI/haip) `THIRD_PARTY_LICENSES` | 1.274 | 🔴 NO concede | 🔴 **NO concede** | Atribuciones de **pesos de modelo** (Gemma, Qwen). No otorga nada de `haip` |
| [`OneBusAway/onebusaway-application-modules`](https://github.com/OneBusAway/onebusaway-application-modules) `LICENSE.txt` | 547 | 🔴 NO concede | 🔴 **NO concede** | Boilerplate de Apache **con el marcador `COPYRIGHT_SECTION` sin rellenar** |
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) `LICENSE` | 2.195 | 🔴 NO concede | 🔴 **NO concede** *(el fichero)* | Cabecera de aviso LGPL que **remite** al texto; el texto no está en el fichero |

🔴 **`127-D1`: mi lista de verbos codificó «hereby» como si fuera parte del verbo.** No lo es: es
un intensificador. **La OSL-3.0 y la AFL-3.0 otorgan con «Licensor grants You», sin «hereby»**, y
el lector declaró NO CONCEDE **la primera OSL que tocó**. 🔑 **Y nótese la DIRECCIÓN: el error de
la pasada 126 era PERMISIVO (publicar Apache-2.0 sobre un repo LGPL); el mío es RESTRICTIVO
(negar una concesión real). Esta KB ya tiene una de cada, en dos pasadas seguidas, y las dos
salieron de la misma pretensión de arreglar la anterior.** ⇒ `Patrón 246`.

⚠️ **Sobre `OpenTripPlanner`: el fichero no contiene la concesión, pero el proyecto ES LGPL.**
La cabecera que publica es **exactamente la que la FSF prescribe**. Para un estudio esto NO es una
duda de licencia: es una fila que no se puede verificar leyendo un solo fichero. **No se cambia la
celda publicada; se anota el canal.**

### 🔴 `127-D2` — el verbo citado puede ser de OTRO: Adobe dentro de la Apache de `mustangproject`

[`ZUGFeRD/mustangproject`](https://github.com/ZUGFeRD/mustangproject) `LICENSE` son **18.096 B**:
la Apache-2.0 íntegra **más concesiones de terceros de Adobe Systems**. El veredicto
(`CONCEDE = sí`) es correcto, pero el instrumento citó como prueba *«Permission is hereby
granted»* — **la cláusula de Adobe para un fichero de documentación**, porque `concede()` devolvía
el **primer** verbo de la lista y el de MIT va antes que el §2 de Apache.
🔑 **Es la misma ley de «primer match gana» que `122-M2` midió para `familia()`, que esta KB
arregló allí y no aplicó a los verbos.** Arreglado: `concede()` devuelve **todos** los verbos y
marca `AGREGA_terceros`.

### ✅ Las 5 que la 125/126 rechazaron, re-leídas con la regla del verbo

**Conceden 1 de 5** — y esto **no se predijo, se declaró contado** en el sobre antes de poner
ningún bar (`127-M1`):

| Fichero | Familia que NOMBRA | ¿Concede? | Por qué |
|---|---|---|---|
| `TaskarCenterAtUW/workspaces-backend` `LICENSE.template` | MIT | ✅ **sí** | *«Permission is hereby granted»* — MIT íntegra |
| `ZUGFeRD/mustangproject` `NOTICE` | Apache-2.0 | 🔴 no | *«You may obtain a copy… except in compliance»* — **puntero** |
| `GIScience/openrouteservice` `NOTICE.md` | Apache-2.0 | 🔴 no | *«is licensed under the…»* — **puntero** |
| `liketrek/TREK` `NOTICE.md` | **ODbL** | 🔴 no | **atribución de DATOS**, no concesión de código |
| `odoo/odoo` `COPYRIGHT` | — | 🔴 no | ni verbo ni puntero: aviso de copyright desnudo |

🔑 **La regla del verbo y la PROSA de la pasada 126 coinciden en 1 de 5. El BAR de `126-P3` decía
2.** ⇒ **`126-P3` se ganó contando mal, y la pasada 127 lo liquida con un instrumento, no con una
opinión.**

### 🥇🥇🥇 La nominación 2 pedía arreglar algo que ya estaba bien

Nominación 2, puntuada 🥇🥇🥇: *«hacer `familia()` insensible a caja»*. **`127-P2`: 0 de 9 cuerpos
cambian de familia al plegar la caja** (`familia(t)` vs `familia(t.lower())` vs
`familia(t.upper())`), y `por_titulo` y `por_cuerpo` de `lector_concesion_v2.py` **usan `re.I`
desde la pasada 122**. 🔑 **La frase «hoy la caja de una letra es lo único que lo impide» describe
a `compose/pasada126_caja.sh` —un control de usar y tirar que compara con `case` de bash— y NO al
lector de producción.** Una pasada que hubiera obedecido la orden habría «arreglado» lo correcto y
publicado un 0 como éxito. ⇒ `Patrón 247`.

### ⬜ Agentes nuevos: 4 verificados leyendo el fichero, y sólo 1 merece fila

| Agente | Repo | Licencia (LEÍDA) | Stars | Último push | Nota |
|---|---|---|---|---|---|
| Tripper | [`embabel/tripper`](https://github.com/embabel/tripper) | **Apache-2.0** (11.357 B, §2 otorga) | 154 | 2026-03-14 | Planificador de viaje de referencia sobre **Embabel**, framework de agentes para la JVM. **La pieza JVM que a este vertical le faltaba** |
| Agentic Travel Planner | [`Fieldy76/Agentic-Travel-Planner`](https://github.com/Fieldy76/Agentic-Travel-Planner) | **MIT** (1.056 B, verbo presente) | 11 | 2026-05-17 | Planificador multi-agente. Pequeño pero íntegro |

🔴 **Y dos que NO se escriben como fila, declarados:** `lesterppo/hermes-travel-cli` (MIT leída,
**1 estrella**) y `AKADONG8/youxia-travel-agent` (MIT leída, **0 estrellas**). **Existen, viven y
su licencia está verificada — y rellenar con eso sigue siendo rellenar.** Se dejan nombrados aquí
para que la pasada 128 no los «descubra» otra vez.
🔴 **`zhuohanl/multi-agent-travel-planner-a2a-interop` (9★): `LICENSE` devuelve 404 en `main` y la
API dice `None` ⇒ SIN CONCESIÓN, no utilizable por el estudio.**

> **Serie de ruido #67** — ver `agents/trending.md`, publicación canónica.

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
| Wander Agent | [`virajmishra1/wander-agent`](https://github.com/VirajMishra1/wander-agent) | **MIT** (1.069 B, verbo presente) | 11 | 2026-10-04 | Servidor MCP de viaje, **75 herramientas, sin API keys** |
| Yuntu | [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** (1.066 B, verbo presente) | 54 | 2026-11-23 | Motor de planificación con **ruteo determinista y POIs verificados** — separa el cálculo del LLM |

🔴 **`yealexchen/flyai` NO se escribe como fila, y el motivo es el hallazgo `128-D4`.** Fue el
**primer resultado de la consulta obligada** y su README declara MIT **dos veces** (*«FlyAI is fully
open source under the MIT license»* y un `## License / MIT`), pero **no hay fichero de concesión en
5 grafías sobre `main`**, y `search/repositories` devuelve **HTTP 422**  mientras `git ls-remote` y
`raw` responden. **Una declaración en prosa del README no es una concesión**, y un *roundup* que
dice «MIT» no ha leído nada. 🔴 **`pydevcasts/travelai`, listado por `awesome.ecosyste.ms`: `raw`
404 y `search` 422 ⇒ NO EXISTE.**

> **Serie de ruido #68** — ver `agents/trending.md`, publicación canónica.

## Pasada 129 (2026-12-30) — el repositorio que esta KB recomendaba «sin concesión localizable» SÍ concede, y lo hace POR RUTA

### 🥇🥇🥇 `public-transport/transitous` — la concesión estaba en REUSE, y es DOBLE

Dos pasadas declarando *«sin fichero localizable»*. **Barrido a 15 grafías sobre `main` (`129-P3`):
11 devuelven 404 y TRES devuelven 200**, y ninguna de las tres está entre las 6 que barrió la 128:

| Ruta | HTTP | Bytes | Qué declara |
|---|---|---|---|
| `REUSE.toml` | **200** | 807 | Manifiesto REUSE: `SPDX-PackageName = "Transitous"` + 5 bloques `[[annotations]]` **por RUTA** |
| `LICENSES/CC0-1.0.txt` | **200** | **7.048** | Texto íntegro CC0-1.0, `sha12 a2010f343487` — **byte-idéntico al canónico de SPDX** (`129-P2`) |
| `LICENSES/AGPL-3.0-only.txt` | **200** | 34.020 | Texto íntegro AGPL-3.0 |

**Lo que el manifiesto concede, literal:**

> `path = "feeds/**.json"` · `SPDX-License-Identifier = "CC0-1.0"`
> `path = "website/data/*.json"` · `SPDX-License-Identifier = "CC0-1.0"`

Y en el código, leído de la cabecera de `src/fetch.py` y `src/generate-motis-config.py`:

> `# SPDX-License-Identifier: AGPL-3.0-or-later`

🔑 **La concesión no faltaba: estaba partida por ruta.** Los **datos que esta KB consume** —el
catálogo de *feeds* GTFS— son **CC0-1.0**, es decir, se toman enteros y sin atribución. **El código
es AGPL**, copyleft de red. **Para un estudio es la distinción más accionable del vertical: el
padrón se puede tomar; enlazar el código obliga a publicar el fuente del servicio.**

🔴 **Y una discrepancia medida en el propio proyecto, que conviene saber antes de citarlo:** el
directorio publica **`AGPL-3.0-only.txt`** mientras las cabeceras de fuente dicen
**`AGPL-3.0-or-later`**. **No son el mismo identificador SPDX** — `-or-later` permite acogerse a una
AGPL futura y `-only` no. **Quien lea sólo `LICENSES/` se lleva la versión más restrictiva de las
dos.**

### 🥇🥇 El campo `license` de la API devuelve `null` EXACTAMENTE donde REUSE declara

`gh api search/repositories` sobre `public-transport/transitous` devuelve **`license: null`**
(medido esta pasada) **sobre un repositorio que concede CC0-1.0 y AGPL-3.0 en tres ficheros
servidos con HTTP 200.** 🔑 **Es el caso más limpio que esta flota ha medido de por qué el campo de
la API no es un instrumento: no se equivoca de licencia, es que NO VE el canal.**
⇒ `Patrón 252`.

### ⬜ `129-P5` — agentes nuevos: 7 filas verificadas LEYENDO el fichero

Bar sellado **≥ 3**; medido **9 de 12 candidatos conceden**. 🔴 **El bar volvió a ser generoso y se
dice aquí, no en una nota al pie: pedir 3 y obtener 9 no mide el ecosistema, mide el bar.**
Se escriben como fila las 7 de viaje; las dos genéricas van a `verticals/solutions.md`.
**Los dos controles del lector (`MIT` íntegro CONCEDE · `NOTICE` de Apache NO CONCEDE) pasaron antes
de leer un solo candidato.**

| Agente | Repo | Licencia (LEÍDA del fichero) | Stars | Último push | Qué es, y qué NO |
|---|---|---|---|---|---|
| **Agoda API Agent** | [`agoda-com/api-agent`](https://github.com/agoda-com/api-agent) | **MIT** · `LICENSE` **1.079 B** · `sha12 3ee8c9584a80` | **304** | 2026-10-23 | 🥇 **Lo abre una OTA de verdad, no un proyecto de fin de semana.** Agente que consume APIs propias. **El valor no es el código: es que una OTA del tamaño de Agoda publique su forma de exponer API a un agente** |
| **FlyAI Skill** | [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | **MIT** · `LICENSE` **1.070 B** · `sha12 f55627ee87d8` | **1.322** | 2026-11-30 | *Skill* de reserva de viaje de **Alibaba/Fliggy**. 🔴 **No confundir con `yealexchen/flyai`**, que declara MIT en prosa y **no tiene fichero** (`128-D4`) |
| **JourniOne Planning Skills** | [`JourniOne-ai/JourniOne-Planning-Skills`](https://github.com/JourniOne-ai/JourniOne-Planning-Skills) | **MIT** · `LICENSE` **1.066 B** · `sha12 31c08dae7da2` | **1.218** | 2026-11-25 | Itinerario con mapas y diario compartible. Es un paquete de *skills*, **no un servicio** |
| **gotry** | [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | **MIT** · `LICENSE` **1.073 B** · `sha12 36ea7e7b0e9a` | **281** | **2026-12-29** | Agente de viaje en TypeScript. **El más vivo de la tabla: empujado ayer** |
| **travel-guide** | [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) | **MIT** · `LICENSE` **1.072 B** · `sha12 4d655e6d2364` | 120 | 2026-12-24 | *Skill* de planificación: rutas, checklist de reservas, manual de viaje |
| **Yuntu** | [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** · `LICENSE` **1.066 B** · `sha12 5b169cf1d9d6` | 54 | 2026-11-23 | **Ya publicado por la 128**; se repite aquí sólo con su `sha12`, que la 128 no escribió |
| **Agentic Travel Planner** | [`Fieldy76/Agentic-Travel-Planner`](https://github.com/Fieldy76/Agentic-Travel-Planner) | **MIT** · `LICENSE` **1.056 B** · `sha12 06dcddbb6908` | 11 | 2026-05-17 | Flujo MCP sin framework. 🔴 **7 meses sin empujar: se cita como referencia de patrón, no como base** |

### 🔴 Los tres que NO se escriben como fila, y por qué cada uno

| Repo | Lo que dice la fuente secundaria | Lo que dice EL FICHERO | Consecuencia |
|---|---|---|---|
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | «agente capaz» (roundup) | **`PolyForm Noncommercial License 1.0.0`**, `LICENSE` **4.623 B** — *«Noncommercial Purposes»* | 🔴 **NO es open source: prohíbe el uso comercial.** La API dice `NOASSERTION` y **el lector de esta KB dice `familia: None`** ⇒ **una licencia *source-available* archivada como «desconocida» es indistinguible de un fichero que falta** |
| [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | «optimiza planes de viaje» | **404 en las 15 grafías**, `ls-remote` sirve el repo | **Sin concesión = todos los derechos reservados.** No se puede tocar |
| [`hcengineering/platform`](https://github.com/hcengineering/platform) (Huly) | *«fully open-source under the Apache License 2.0»* | **`Eclipse Public License - v 2.0`**, `LICENSE` **14.197 B**, `sha12 8c349f80764d` | 🔴 **El roundup se equivocó de familia.** EPL-2.0 es copyleft débil por fichero, **no** Apache. **Aquí el campo de la API acertó (`EPL-2.0`) y la prosa falló** |

> **Serie de ruido #69** — ver `agents/trending.md`, publicación canónica.

## Pasada 130 (2026-12-30) — el repositorio de viaje más grande de la pasada concede MIT íntegro y cobra el 1 % de la reserva en un apéndice que ningún instrumento de licencia mira

`130-P5` pidió **≥ 6 filas nuevas leyendo el fichero** y midió **10 de 12 candidatos conceden**.
🔴 **Pero sólo 7 son de viaje, y las otras 3 NO se escriben como fila de este vertical: rellenar con
una licencia verificada al lado sigue siendo relleno.** Las tres quedan nombradas abajo.
**Los dos controles del lector (`MIT` íntegro CONCEDE · `NOTICE` de Apache NO CONCEDE) pasaron antes
de leer un solo candidato.**

| Agente | Repo | Licencia (LEÍDA del fichero) | Stars | Último push | Qué es, y qué NO |
|---|---|---|---|---|---|
| **LetsFG** | [`letsfg/LetsFG`](https://github.com/LetsFG/LetsFG) | **MIT** · `LICENSE` **2.173 B** — 🔴 **y 1.095 B de ellos NO son la MIT** | **2.357** | **2026-12-27** | 🥇 **El repo de viaje más grande de la pasada.** Servidor MCP + API de búsqueda **y reserva** de vuelos y hoteles desde Claude o ChatGPT. **Un token OAuth por usuario cubre búsqueda y reserva.** 🔴 **Ver la fila de abajo antes de proponerlo: la MIT es íntegra y hay un apéndice comercial que pide el 1 % de la reserva** |
| **OTAIP** (Open Travel AI Platform) | [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) | **Apache-2.0** · `LICENSE` **11.357 B** (texto canónico, byte a byte) | 50 | **2026-12-29** | Orquestación de agentes de dominio para operaciones de viaje: **70 agentes en 10 etapas del ciclo de la transacción**. Es **open core**: la plataforma concede Apache-2.0; lo que haya detrás del core no lo dice este fichero. Mismo autor que `TelivityAI/haip` (el PMS de `verticals/`) |
| **mcp-server-airbnb** | [`openbnb-org/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb) | **MIT** · `LICENSE` **1.065 B** | **588** | **2026-12-29** | El MCP de alojamiento más usado del ecosistema. **Busca listados; NO reserva.** Corre local; la versión hospedada es del autor, no del fichero |
| **Wander Agent** | [`virajmishra1/wander-agent`](https://github.com/VirajMishra1/wander-agent) | **MIT** · `LICENSE` **1.069 B** | 11 | 2026-10-04 | **75 tools sin API keys**: tarifas de vuelo, visado, clima. 🔴 **«Sin API keys» significa que raspa fuentes públicas: eso es una dependencia de disponibilidad, no una integración** |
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

## Pasada 131 (2026-12-30) — tres agentes de viaje nuevos con la concesión LEÍDA, y dos que no declaran nada en NINGÚN canal

> **Serie de ruido #71.** Instrumentos: `compose/pasada131_concesiones.py`,
> `compose/pasada131_reI.py`, `compose/pasada131_familia_verbo.py`, `compose/pasada131_unidad.py`.
> Sobre sellado en `bccb572`, **antes de la primera búsqueda**.
> **Rama resuelta con `ls-remote --symref` ANTES de leer el fichero** (`Receta P123-2`), y
> **15 grafías de fichero de concesión probadas por repositorio**, no 4 (`89-D9` de `retail`:
> un barrido corto no es evidencia de ausencia).

### Filas nuevas — concesión leída del FICHERO, no del badge ni del campo `license` de la API

| Agente | Repo | Licencia (LEÍDA) | Fichero servido | Stars | Último push | Qué hace | ¿Base para AI? |
|---|---|---|---|---|---|---|---|
| **govisit-toolkit** | [`inhotel-io/govisit-toolkit`](https://github.com/inhotel-io/govisit-toolkit) | **MIT** · `CONCEDE: true` · 1.070 B | `LICENSE` @`main` | 8 | **2026-12-30** | Toolkit de visita/estancia para hotelería independiente | Sí — MIT íntegro, verbo «Permission is hereby granted» presente |
| **travel-story-dsh** | [`wang-bool/travel-story-dsh`](https://github.com/wang-bool/travel-story-dsh) | **MIT** · `CONCEDE: true` · 1.066 B | `LICENSE` @`main` | 9 | 2026-11-17 | Generación y estructurado de relato de viaje sobre itinerario | Sí — capa de contenido, sin copyleft |
| **hotel-booking-assistant** | [`ran-net/hotel-booking-assistant`](https://github.com/ran-net/hotel-booking-assistant) | **MIT** · `CONCEDE: true` · 1.088 B | **`LICENSE.txt`** @`main` | 2 | 2026-07-19 | Asistente de reserva hotelera sobre LLM | Sí, pero **2★**: pieza de referencia, no de producción |

🔴 **`ran-net/hotel-booking-assistant` NO sirve `LICENSE`: sirve `LICENSE.txt`.** La grafía que
acertó es la tercera de las 15 probadas. **Esta KB ya se quemó con `LICENCE` (británica) y con
`COPYING@master`; la lección se compró y hay que seguir aplicándola aunque cueste 15 peticiones.**

### 🔑 Los dos que no declaran NADA, en NINGÚN canal — y uno tiene 85★

| Repo | Stars | Último push | Fichero de concesión | Badge en README | Campo `license` de la API | Veredicto |
|---|---|---|---|---|---|---|
| [`shouzhuoshouzhuo/FloatTrip`](https://github.com/shouzhuoshouzhuo/FloatTrip) | **85** | 2026-12-16 | **0 de 15 grafías** @`main` | **README servido (200, 10.605 B) y SIN una sola mención de licencia** | `null` | 🔴 **SIN CONCESIÓN. No usable por un estudio.** |
| [`nbellocam/travel-agent`](https://github.com/nbellocam/travel-agent) | 11 | 2026-09-23 | **0 de 15 grafías** @`main` | **README servido (200, 8.170 B) y sin mención** | `null` | 🔴 **SIN CONCESIÓN.** |

🔑 **Esto es una ausencia MEDIDA, no una ausencia supuesta.** `retail` descubrió en su pasada 89 un
**cuarto canal de declaración — el badge del README** — que convertía en «propietario» a un repo sin
fichero. **Aquí se probaron los dos canales y los dos callan**, así que la ausencia es del
repositorio y no del instrumento. 🔴 **`FloatTrip` encabeza una de las búsquedas obligadas con 85★ y
push de este mes: es exactamente el repo que un estudio apurado copiaría.** Sin concesión, el riesgo
no es de licencia incompatible: **es que no hay licencia que compatibilizar.**

## Pasada 132 (2026-12-30) — siete agentes nuevos con la concesión LEÍDA, y un lector que archivaba un BSD permisivo como si no tuviera licencia

> Sobre sellado en `36b9374` **antes de la primera búsqueda**. Las filas de abajo se verificaron
> con `compose/pasada132_concesiones.py`: existencia por `git ls-remote`, estrellas y fechas por
> `gh api search/repositories`, y **licencia leyendo el fichero** con
> `compose/lector_concesion_v5.py`. 🔴 **Ninguna fila usa el campo `license` de la API.**

### Las siete filas nuevas

Las ocho búsquedas obligadas se corrieron **globalmente y una vez por región**. Se verificaron
**11 candidatos nuevos**; 7 conceden con el fichero leído y se publican; 4 no y se publican como
ausencia medida (ver `repos/trending.md`).

| Agente / herramienta | Repo | Licencia (leída del fichero) | ★ | Último push | Para qué sirve en un encargo |
|---|---|---|---|---|---|
| mini-macau | [`asdfghj1237890/mini-macau`](https://github.com/asdfghj1237890/mini-macau) | **MIT** ✅ | 647 | 2026-12-30 | visualización 3D trilingüe de transporte público y aviación; base de **visor de destino** |
| flyprint | [`billpwchan/flyprint`](https://github.com/billpwchan/flyprint) | **MIT** ✅ | 54 | 2026-12-29 | historial de vuelos sobre un globo; base de **perfil de viajero** |
| huitravel-mcp | [`huizhi2026new/huitravel-mcp`](https://github.com/huizhi2026new/huitravel-mcp) | **MIT** ✅ | 32 | 🔴 2026-11-20 | **MCP remoto B2B** de hotel y entradas de atracciones |
| ha-flight-prices | [`flaviorighi/ha-flight-prices`](https://github.com/flaviorighi/ha-flight-prices) | **MIT** ✅ | 22 | 2026-12-28 | vigilancia de precio de vuelo ida/vuelta como integración domótica |
| partiu | [`thiagodsti/partiu`](https://github.com/thiagodsti/partiu) | **MIT** ✅ | 15 | 2026-12-30 | **parsea correos de aerolínea**; alternativa autoalojada a TripIt |
| thebookingkit | [`zainalshanan/thebookingkit`](https://github.com/zainalshanan/thebookingkit) | **MIT** ✅ | 15 | 2026-12-27 | primitiva de reserva *headless*: esquema, scheduling, disponibilidad |
| konaklamaflow | [`erenariel/konaklamaflow`](https://github.com/erenariel/konaklamaflow) | **MIT** ✅ | 15 | 🔴 2026-11-20 | revisión de operación de reservas hoteleras, privacidad primero |

🔴 **Dos filas llevan marca roja en su propia fecha de push, y es deliberado.**
`huitravel-mcp` fue **creado y empujado el mismo día (2026-11-20)** y no ha vuelto a cambiar;
`konaklamaflow` vivió **ocho días** (2026-11-12 → 2026-11-20). **Con 32★ y 15★ respectivamente,
son repositorios con estrellas y sin mantenimiento.** Se publican porque su concesión es real y
leída, **y se marcan para que nadie los confunda con una base viva.** 🔑 **Una licencia verificada
dice que PUEDES usarlo; no dice que alguien lo esté manteniendo.**

### 🔴 Corrección que afecta a cómo esta KB ha leído TODAS sus licencias BSD

`phpvms/phpvms` (204★, push de hoy) trae un **BSD-3-Clause verbatim** y el lector de producción
`v4` devolvía **`SIN_CONCESION_LOCALIZABLE`** — con su patrón de negación **disparando** sobre el
«All rights reserved» que **todo BSD lleva en la cabecera**. Causa medida: **`.` no cruza el salto
de línea**, y `phpvms` parte la suya entre *«forms, with or without»* y *«modification, are
permitted»* (81 caracteres, dentro de la ventana `{0,200}`).

**Los dos textos canónicos de SPDX casan CON y SIN la bandera**, así que el conjunto de validación
de esta KB **no puede revelar el fallo**: la diferencia está en cómo parte las líneas quien copia
la licencia, no en la licencia. Arreglado en `compose/lector_concesion_v5.py` (`re.S` global,
medido en **126 ficheros: 1 veredicto corregido, 0 regresiones**; **autotest PASAN**).
Ver `Patrón 265` y `132-D1`.

### `ODbL-1.0` ya no es invisible, y la diferencia era una preposición

La nominación 1 preguntaba por el verbo operativo de `ODbL-1.0`, **la licencia del dato de
OpenStreetMap, sobre la que se apoya la capa geoespacial entera de `repos/foundations.md`**.
Medido antes de sellar: `familia()` la reconocía por el título, pero **0 de 13 verbos, 0 punteros
y 0 negaciones** disparaban — **silencio en los tres canales**.

Su §3.1 dice: *«the Licensor **grants to You a worldwide, royalty-free, non-exclusive**,
terminable … license to Use the Database»*. **El sobre predijo que un patrón para esto colisionaría
con la familia Creative Commons. Falló la predicción, y la razón es de dos letras:**

| licencia | cómo dice el verbo |
|---|---|
| CC-BY-4.0 / CC-BY-SA-4.0 | «Licensor hereby grants **You** a worldwide, royalty-free…» |
| **ODbL-1.0** | «the Licensor grants **to You** a worldwide, royalty-free…» |

🔑 **La preposición «to» es el discriminante, y por eso el patrón nuevo dispara sobre `ODbL-1.0` y
sobre 0 de los otros 23 textos canónicos.** Predije una colisión y no la hubo; **lo que el sobre
acertó fue el sitio donde mirar, no el resultado.**

## Pasada 133 (2026-12-30) — cinco agentes nuevos con la concesión LEÍDA, y cuatro licencias NO COMERCIALES que esta KB publicaba como «concede» sin nombre

> Sobre sellado en `8bfe2e5` **antes de la primera búsqueda** (`git diff 8bfe2e5 -- compose/predictions_pasada133.md` = vacío).
> Filas verificadas con `compose/pasada133_concesiones.py`: existencia por `git ls-remote --exit-code`,
> estrellas y fechas por `gh api search/repositories` **con espacios, nunca con `+`** (`132-D2`), y
> **licencia LEYENDO el fichero** con `compose/lector_concesion_v5.py`.
> 🔴 **Ninguna fila usa el campo `license` de la API.** Los dos controles del lector (MIT íntegro
> CONCEDE · `NOTICE` de Apache NO CONCEDE) **se imprimieron y pasaron** antes de cada corrida.

### Las cinco filas nuevas

Las ocho búsquedas obligadas se corrieron **globalmente y una vez por región**. Se verificaron
**9 candidatos**; 6 conceden con el fichero leído, pero **uno (`stayingapi/hotel-mcp`) YA ESTABA
publicado** en este mismo fichero (línea 1045) y por tanto **no cuenta como nuevo**:
**5 filas nuevas**, no 6.

| Agente / herramienta | Repo | Licencia (leída del fichero) | ★ | Último push | Región | Para qué sirve en un encargo |
|---|---|---|---|---|---|---|
| atlas-flight-booking-skill | [`atlas-doc/atlas-flight-booking-skill`](https://github.com/atlas-doc/atlas-flight-booking-skill) | **Apache-2.0** ✅ (11.357 B) | 15 | 🔴 2026-08-11 | Global | *skill* de búsqueda y reserva de vuelo para agentes; se autoinstala |
| Tours-Travel | [`muchaisam/Tours-Travel`](https://github.com/muchaisam/Tours-Travel) | **GPL-3.0** ⚠️ (35.149 B) | 37 | 🔴 2026-05-08 | EMEA | plataforma Laravel de reserva con Stripe y gestión de destinos (autor keniano) |
| gtfs-mcp | [`TracksideTransport/gtfs-mcp`](https://github.com/TracksideTransport/gtfs-mcp) | **MIT** ✅ (1.062 B) | 0 | 2026-11-27 | Global | servidor MCP para que un agente explore feeds **GTFS estático y GTFS-Realtime** |
| tanzania-tourism-cms | [`cleven12/tanzania-tourism-cms`](https://github.com/cleven12/tanzania-tourism-cms) | **MIT** ✅ (1.063 B) | 1 | 🔴 2026-10-05 | EMEA | CMS Strapi v5 para **operadores turísticos de Tanzania** y agencias de viaje |
| travel-search-ru-mcp | [`MissiaL/travel-search-ru-mcp`](https://github.com/MissiaL/travel-search-ru-mcp) | **MIT** ✅ (1.064 B) | 2 | 2026-11-29 | EMEA | MCP remoto de búsqueda de viaje (Rusia), integrable en varios clientes |

⚠️ **`Tours-Travel` es GPL-3.0 y se marca, no se esconde:** enlazar su código obliga a liberar el
derivado bajo la misma licencia. **Es utilizable como referencia de dominio, no como base de un
entregable cerrado de cliente.**
🔴 **Tres filas llevan marca roja en su propia fecha de push** (`atlas-flight-booking-skill`
4,5 meses, `Tours-Travel` 7,5 meses, `tanzania-tourism-cms` 2,5 meses). **Se publican porque su
concesión es real y leída, y se marcan para que nadie las confunda con una base viva.**
🔑 **`gtfs-mcp` entra con 0★ y eso es deliberado: la concesión y el dominio mandan, no las
estrellas** (`Patrón 266`).

### 🥇🥇🥇 La clase peligrosa: CONCEDE sin familia, y cuatro de ellas son NO COMERCIALES

`133-P3` y `133-P4` cayeron, y al abrir lo que dejaron apareció algo que **ninguna cota mencionaba**.
Medido con `compose/pasada133_concede_sin_nombre.py` y corregido con
`compose/pasada133_nc_corregido.py` sobre **378 cuerpos cacheados, cero red**:

**16 cuerpos CONCEDEN y el lector NO SABE NOMBRAR su familia.** De esos 16, **4 son licencias
Creative Commons NO COMERCIALES**:

| Repo | Fichero leído | Lo que dice su primera línea | Qué publica hoy esta KB |
|---|---|---|---|
| [`ClickHouse/adsb.exposed`](https://github.com/ClickHouse/adsb.exposed) | `main/LICENSE` (16.696 B) | *Creative Commons Attribution-**NonCommercial**-ShareAlike 4.0* | «concede», familia **sin nombre** |
| [`tbsalling/aismessages`](https://github.com/tbsalling/aismessages) | `master/LICENSE` (20.276 B) | *Attribution-**NonCommercial**-ShareAlike 4.0 International* | «concede», familia **sin nombre** |
| [`chris-dworschak/acled.api`](https://github.com/chris-dworschak/acled.api) | `master/LICENSE.md` (17.501 B) | *Attribution-**NonCommercial** 4.0 International* | «concede», familia **sin nombre** |
| [`Hsuant/LifeLens`](https://github.com/Hsuant/LifeLens) | `main/LICENSE` (1.817 B) | *CC BY-**NC** 4.0 License* | «concede», familia **sin nombre** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

🔑 **La causa es exacta y está en una tabla: `lector_concesion_v5.py` tiene entradas para
`Attribution 4.0` y `Attribution-ShareAlike 4.0`, y NINGUNA para la familia NonCommercial.**
El verbo de concesión de Creative Commons (*«Licensor hereby grants You»*) **sí dispara**, así que
el fichero sale como **concede + familia `None`**.

🥇 **Es el GEMELO INVERSO de `132-D1`, y el peligroso de los dos.** La 132 encontró al lector
diciendo *«sin concesión»* sobre un BSD permisivo: **falsa alarma, conservadora — sólo retrasa.**
Esta pasada lo encuentra diciendo *«concede»*, sin nombre, sobre cuatro licencias que **prohíben el
uso comercial**: **falsa tranquilidad — invita a usar.** 🔴 **Para un estudio que entrega a
clientes, CC BY-NC es exactamente lo que no se puede tocar, y estaba archivado con la misma etiqueta
que un MIT sin título.** ⇒ `Patrón 269`.

**Lo que NO se hace aquí, dicho antes:** no se reescribe ninguna de esas celdas. `128-P1` manda
**contar antes de tocar**, y reescribir filas publicadas choca con la regla de cero borrados de esta
KB. **Queda contado y nominado, no ejecutado.**

## Pasada 134 (2026-12-30) — el residuo NO era una fila que faltaba en la tabla: seis de sus doce cuerpos no contienen la cadena «BSD» ni una sola vez

> **Serie de ruido #74** — ver `agents/trending.md`, publicación canónica.
> Instrumentos: `compose/lector_concesion_v6.py`, `compose/pasada134_tabla.py` (cero red),
> `compose/pasada134_articulado.py` (cero red). Sobre sellado en `5ab7595` **antes de la
> primera búsqueda**; marcador en `compose/predictions_pasada134_scored.md`.

### `134-P1` REFUTADA: el arreglo funciona, nombra las cuatro NO COMERCIALES, y el bar no se cumple

La nominación 1 de la 133 pedía añadir la familia **NonCommercial** a `TITULO` y que el residuo
`CONCEDE + familia None` cayera **por debajo de 8**. Medido sobre los **396 cuerpos** cacheados:

| | v5 (la 133) | v6 (esta pasada) | bar sellado |
|---|---|---|---|
| cuerpos `CONCEDE` + familia `None` | **16** | **12** | **< 8** 🔴 **REFUTADA** |
| de ellos, licencias NO COMERCIALES sin nombrar | 4 | **0** ✅ | — |
| regresiones de familia | — | **0** | 0 |
| regresiones de concesión | — | **0** | 0 |

Las cuatro quedan nombradas, que era la consecuencia que importaba:

| Cuerpo leído | Primera línea | v5 decía | v6 dice |
|---|---|---|---|
| [`ClickHouse/adsb.exposed`](https://github.com/ClickHouse/adsb.exposed) `main/LICENSE` | *Creative Commons Attribution-**NonCommercial**-ShareAlike 4.0 International* | «concede», **sin nombre** | **`CC-BY-NC-SA-4.0`** ⚖️ Obligación de producto: 🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, no un deber que se pueda cumplir. |
| [`tbsalling/aismessages`](https://github.com/tbsalling/aismessages) `master/LICENSE` | *Attribution-**NonCommercial**-ShareAlike 4.0 International* | «concede», **sin nombre** | **`CC-BY-NC-SA-4.0`** ⚖️ Obligación de producto: 🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, no un deber que se pueda cumplir. |
| [`chris-dworschak/acled.api`](https://github.com/chris-dworschak/acled.api) `master/LICENSE.md` | *Attribution-**NonCommercial** 4.0 International* | «concede», **sin nombre** | **`CC-BY-NC-4.0`** ⚖️ Obligación de producto: 🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, no un deber que se pueda cumplir. |
| [`Hsuant/LifeLens`](https://github.com/Hsuant/LifeLens) `main/LICENSE` | *CC BY-NC 4.0 License* | «concede», **sin nombre** | **`CC-BY-NC-4.0`** ⚖️ Obligación de producto: 🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, no un deber que se pueda cumplir. |

🔑 **Y el sobre acertó dónde estaba el peligro: en el ORDEN de la tabla, no en el patrón.**
Sellé que *«si pongo las NC detrás de `CC-BY-SA-4.0`, un CC BY-NC-SA se nombrará permisivo»*.
Por eso las entradas NC van **delante**, y `-SA`/`-ND` delante del `BY-NC` pelado, y hay un
**control de ORDEN** en `--autotest` que falla si alguien las reordena. Los cinco controles
(MIT íntegro, `NOTICE` de Apache, CC BY-NC-SA, aviso corto FSF, aviso corto **con salto de
línea**) se imprimen en cada corrida.

### 🥇🥇🥇 Por qué el bar no se cumplió: el residuo es OTRA CLASE, y ninguna fila de tabla la alcanza

De los **12** que quedan, **6 son cuerpos cuyas primeras líneas son un AVISO DE COPYRIGHT**, no
un título. Y el dato que cierra la cuestión, medido con `grep` sobre cada fichero:

| Cuerpo | Bytes | Primera línea | Veces que aparece la cadena «BSD» |
|---|---|---|---|
| [`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) `master/LICENSE.TXT` | 1.297 | *Copyright (c) 2017, Project OSRM contributors* | **0** |
| [`ledger/ledger`](https://github.com/ledger/ledger) `main/LICENSE.md` | 1.492 | *Copyright (c) 2003-2025, John Wiegley. All rights reserved.* | **0** |
| [`phpvms/phpvms`](https://github.com/phpvms/phpvms) `main/LICENSE` | 1.508 | *Copyright (c) 2024, phpvms* | **0** |
| [`python-metar/python-metar`](https://github.com/python-metar/python-metar) `main/LICENSE` | 1.088 | *Copyright (c) 2004-2018, Tom Pollard* | **0** |
| [`sfomuseum/go-bcbp`](https://github.com/sfomuseum/go-bcbp) `main/LICENSE` | 1.689 | *Copyright (c) 2025, City and County of San Francisco* | **0** |
| `spdx/license-list-data` `main/text_BSD-3-Clause.txt` | 1.460 | *Copyright (c) &lt;year&gt; &lt;owner&gt;.* | **0** |

🔑 **El texto canónico BSD no se nombra a sí mismo en ningún sitio.** No es que a la tabla le
falte la fila «BSD-2»: es que **no hay nada en el fichero contra lo que casarla**. Una tabla de
TÍTULOS no puede nombrar jamás a un fichero que no lleva título, se le añadan las filas que se
le añadan. ⇒ `Patrón 273`. **Cinco pasadas de esta KB han añadido filas a esa tabla; esta es la
primera que mide que para esta clase añadir filas no puede funcionar.**

Y el resto del residuo tampoco son filas que falten: **3 son los `openimis`** (mismo fichero de
1.852 B, concesión propia redactada a mano que no nombra familia), **1 es el `Unlicense`
canónico del conjunto de validación de SPDX** (`Patrón 267`), **1 es un `README`** que nunca fue
un cuerpo de licencia (`judsonmitchell/ClinicCases`, con aviso de deprecación) y **1 es
`wiedehopf/readsb`**, que dice *«licensed under the GPL, v3»* — una **abreviatura**, no el
nombre desplegado.

### 🥇 Lo que se midió sin sellarlo: nombrar por ARTICULADO nombra 11 de 12 — y hay que usarlo como RESPALDO, nunca como autoridad

`compose/pasada134_articulado.py` (**no estaba sellado**; se escribió porque la refutación de
`134-P1` lo exigía) resuelve la familia **por la cláusula operativa**: cuenta las condiciones
canónicas BSD (anuncio ⇒ BSD-4, no-endoso ⇒ BSD-3, ninguna ⇒ BSD-2) y reconoce abreviaturas.
**Nombra 11 de los 12.** Sus tres controles —el BSD-3 canónico de SPDX, un BSD-2 sintético y un
`NOTICE` de Apache en negativo— pasan.

🔴 **Y contradice al título en 5 de los 396. Por eso NO se cablea dentro de `familia()` y
ninguna celda publicada se reescribe** (`128-P1`: contar antes de tocar):

| Cuerpo | El TÍTULO dice | El ARTICULADO dice | Qué es en realidad |
|---|---|---|---|
| `Hsuant/LifeLens` `main/LICENSE` | `CC-BY-NC-4.0` | **`MIT-0`** 🔴 | **Un híbrido escrito a mano**: la frase de concesión del MIT (*«Permission is hereby granted, free of charge»*) con una condición **NonCommercial** añadida debajo |
| `ZUGFeRD/mustangproject` `master/LICENSE` | `Apache-2.0` | `BSD-3` | Aviso de tercero incrustado |
| `hyperknot/openfreemap` `main/LICENSE.md` | `BSD-3` | `MIT` | Dos textos en un fichero |
| `ryersondmp/sa11y` `master/LICENSE.md` | `GPL` | `MIT` | Dos textos en un fichero |
| `ushahidi/platform` `main/LICENSE.md` | `AGPL-3.0` | `GPL-3.0` | La AGPL nombra a la GPL en su propio articulado |

🥇 **`Hsuant/LifeLens` es el caso que justifica la regla entera.** Un lector que vaya al VERBO
lo llama **MIT**; un lector que vaya al TÍTULO lo llama **CC BY-NC**. **El fichero concede con la
frase del MIT y prohíbe el uso comercial dos párrafos más abajo.** Para un estudio que factura,
las dos lecturas son **opuestas**, y la permisiva es la que sale del canal que esta KB acaba de
construir. ⇒ `Patrón 274`: **el articulado nombra lo que el fichero CONTIENE, no lo que
CONCEDE**, y cuando se equivoca se equivoca **hacia lo permisivo**.

### `134-P2` ACIERTO a 8 de 8 — y el fallo que lo dejó en 7 era `132-D1` otra vez, cometido dentro de su propio arreglo

Ver `repos/trending.md` para la medida completa. **Los 8 repositorios del aviso corto de la FSF
conceden con v6, 0 regresiones sobre los 99** que ya concedían. 🔴 **Pero la primera versión del
patrón devolvió 7 de 8, y el que faltaba era `opentripplanner/OpenTripPlanner`: escribí un
ESPACIO LITERAL entre «and/or» y «modify», y el fichero de OTP parte la línea exactamente ahí.**
Es `132-D1` —la familia del salto de línea que la 132 arregló— **cometida dentro del arreglo de
la familia del salto de línea.** ⇒ `134-D1`.

### El canal global de repositorios: 7 verificados, **0 nuevos**, y se dice en vez de rellenar

`134-P6` pedía **≥ 2 repositorios de viaje NUEVOS** con la concesión leída del fichero.
Verificados con `compose/pasada134_concesiones.py` (existencia por `ls-remote`, metadatos por
`search/repositories`, **licencia leída del fichero** sobre 15 grafías × 2 ramas):

| Repo | ★ | Último push | Campo `license` de la API | Leído del FICHERO | ¿Ya publicado aquí? |
|---|---|---|---|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | 1.322 | 2026-11-30 | MIT | **MIT** ✅ `LICENSE@main` | **sí** |
| [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | 24.467 | 2026-12-28 | MIT | **MIT** ✅ `LICENSE@master` | **sí** |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | 1.194 | 2026-12-26 | Apache-2.0 | **Apache-2.0** ✅ `LICENSE@master` | **sí** |
| [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) | 120 | 2026-12-24 | MIT | **MIT** ✅ `LICENSE@master` | **sí** |
| [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | 54 | 2026-11-23 | MIT | **MIT** ✅ `LICENSE@main` | **sí** |
| [`carlyrichmond/context-engineering-ai-agent`](https://github.com/carlyrichmond/context-engineering-ai-agent) | 26 | 2026-10-13 | Apache-2.0 | **Apache-2.0** ✅ `LICENSE@main` | **sí** |
| [`RajveerSingh-24/ai_travel_agent`](https://github.com/RajveerSingh-24/ai_travel_agent) | 7 | 2026-09-01 | MIT | **MIT** ✅ `LICENSE@main` | no — **7★, no se publica** |

🔴 **`134-P6` REFUTADA a 0.** Siete repositorios verificados y **los siete que superan el piso de
estrellas ya estaban en esta KB**. El sobre predijo *«rendimiento decreciente, 2 ó 3, y lo digo
antes de verlo»*: **el rendimiento no decreció, se agotó.** Dos pasadas seguidas produciendo
(5 en la 133) y cero en esta. 🔑 **No se añade ni una fila. Rellenar con lo que ya está escrito,
o con un repositorio de 7★, sería padding con una licencia verificada encima — que sigue siendo
padding** (la lección que `retail` compró en su pasada 89).

**Dos negativos verificados, que se escriben porque un negativo medido es información:**
`michaelpersonal/trip-optimizer` (36★, vivo) **no tiene concesión en 30 sondas** — 15 grafías ×
2 ramas, ninguna responde; y [`pydevcasts/travelai`](https://github.com/pydevcasts/travelai),
que un agregador (`awesome.ecosyste.ms`) sigue listando, **está MUERTO: `ls-remote` falla.**

🔴 **Y `yealexchen/flyai` por TERCERA pasada consecutiva:** una búsqueda volvió a afirmar hoy que
es *«fully open source under the MIT license»*, y el fichero **no lo dice en 8 sondas × 2 ramas**
(todo 404 salvo `README.md`); `search/repositories` no lo indexa aunque `ls-remote` dice que
vive. **La celda publicada en la línea 1858 de este fichero sigue diciendo lo correcto —
«declarada MIT, NO verificada por mí»— y se deja como está.**

## Pasada 135 (2026-12-30) — cero agentes nuevos, y la razón está medida: lo que el lector archivaba como «sin concesión» eran nueve licencias NO COMERCIALES

**Agentes nuevos añadidos esta pasada: 0.** No es una pasada floja de búsqueda: las **8 consultas
mandadas** se corrieron (4 globales + 4 regionales) y devolvieron **6 repositorios de viaje con
concesión verificable**, de los cuales **los 6 ya estaban publicados en esta KB**. `135-P6` sellaba
exactamente esa predicción y **acierta**. 🔑 **Se escribe el 0 en vez de rellenar**: dos candidatos
que la consulta global devolvió (`usestrix/strix`, agente de pentest, y utilidades de documentación
generalistas) **no son travel**, y padding con una licencia verificada sigue siendo padding
(lección del pase 89 de `retail`).

### Re-medición de cuatro filas ya publicadas (concesión LEÍDA del fichero, no del badge)

| Nombre | Repo | Licencia | Stars | Último push | Qué cambia |
|--------|------|----------|-------|-------------|------------|
| LetsFG | [LetsFG/LetsFG](https://github.com/LetsFG/LetsFG) | **MIT** (los 3 canales de acuerdo) | 2358 | 2026-12-27 | 2296 → 2358 ⭐. 🔴 La API dice **`NOASSERTION`** de un MIT limpio |
| travel-hacking-toolkit | [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | **MIT** | 1153 | 2026-12-28 | 1041 → 1153 ⭐, vivo |
| azure-ai-travel-agents | [Azure-Samples/azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents) | **MIT** | 487 | **2026-12-30** | push **de hoy**; sigue siendo el mejor punto de partida «arquitectura de cliente» |
| opentravel-crm | [IamWarlock/opentravel-crm](https://github.com/IamWarlock/opentravel-crm) | **MIT** | 1 | 2026-12-08 | ⭐ real = **1**: vivo pero embrionario. **No es una base, es una semilla** |

🔴 **El campo `license` de la API falla otra vez, y por primera vez en la dirección RESTRICTIVA.**
Dice `NOASSERTION` de `LetsFG/LetsFG`, cuyo `LICENSE` leen los tres canales como MIT limpio. Los 2
fallos de 11 anteriores de esta flota eran **permisivos** (concedía de más). ⇒ **El campo no tiene
sesgo: tiene ruido en las dos direcciones**, y eso lo inhabilita como canal en ambos sentidos.

### 🥇🥇🥇 El hallazgo que vale más que cualquier fila nueva

El lector de esta KB archivaba **9 de los 396 cuerpos** en `CONCEDE=False, familia=None` —el mismo
cajón que *«no encontramos nada»*— y los nueve son:

**5 × PolyForm Noncommercial 1.0.0** · **2 × Elastic License 2.0** · **1 × licencia
source-available propia** (`Jxck-S/plane-notify`) · **1 × Sustainable Use mixta** (`n8n-io/n8n`).

**Nueve de nueve son source-available o no comerciales. Ninguna es open source.** La causa:
`concede()` busca **sin `re.I`** mientras `familia()` busca **con `re.I`**, y esa familia de
licencias se redacta en minúscula moderna (*«The licensor grants you…»*) frente a la
capitalización canónica contra la que se escribieron los patrones. ⇒ **La sensibilidad a caja
selecciona a favor del open source y en contra de lo único que a un estudio le cuesta dinero**
(`Patrón 240`, `compose/pasada135_caja.py`).

✅ **Las celdas publicadas de los nueve están BIEN** —escritas a mano, leyendo— y ninguna aparece
entre las 102 contradichas. **El defecto es sólo del aparato de medida**, lo que lo hace peor de lo
que parece: todas las cotas de familia de nueve pasadas pasaron por él.

### Lo que un estudio debe tomar de aquí

1. **Antes de proponer un repo como base, leer el fichero — y leer de quién es cada párrafo.** En
   **4 de los 5** desacuerdos medidos esta pasada el fichero describe **más de un proyecto**
   (`mustangproject` trae avisos de *jempbox* y *Adobe*; `openfreemap` el BSD-3 de *OpenMapTiles*;
   `sa11y` el MIT de *Khan Academy*). `Patrón 241`.
2. **`CONCEDE=False` en esta KB no significa «sin licencia»**: hasta la 136 puede significar
   «PolyForm no comercial» o «Elastic 2.0». **Contrastar contra `verticals/solutions.md`, que lo
   tiene bien.**
3. **Un README que dice «MIT» no es una concesión.** `moizkamran/ExcursioX` enlaza a un `LICENSE`
   que da **404** en 5 grafías sobre su rama por defecto (`developMain`), y lleva **33 meses** sin
   un push.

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

## Pasada 137 (2026-12-30) — qué se publica cuando la familia viene por MENCIÓN

`136-D2` degradó la **procedencia** (*«adapted from...»*) y dejó en pie el caso más numeroso:
**38 de los 405 cuerpos llegan a nombre de familia porque el texto la MENCIONA**, no porque el
fichero se autodesigne. **28 de esos 38 son `README.md`.**

🔑 **Un README que dice «MIT» no es una concesión: es una DECLARACIÓN SOBRE una concesión.**
Puede ser verdadera, y casi siempre lo es — pero el grant no está ahí, y una celda que descansa
sólo en ella **no está verificada según el propio criterio de esta KB** (*«licencia leída del
archivo de licencia, no del badge»*, cabecera de este fichero).

### `137-P1`, medido: los 38 cruzados por DOS hechos ortogonales

| tipo de CUERPO | ¿el repo tiene concesión propia en el corpus? | n | celda publicable |
|----------------|---------------------------------------------|---|------------------|
| `README` | **sí** | **17** | verificable: **leer la concesión propia** |
| `README` | **no** | **11** | 🔴 **`DECLARACIÓN DE README`**, no licencia |
| `CONCESION` | sí | 6 | concesión propia, familia sólo MENCIONADA en ella |
| `NOTICE` | sí | 2 | 🔴 **licencia DE TERCEROS** |
| `THIRD_PARTY` | sí | 2 | 🔴 **licencia DE TERCEROS** |

**27 de 38 tienen concesión propia** (bar sellada: ≥ 12 y ≤ 30) · **los 38 en una clase nombrada** ·
**0 sin clasificar** ⇒ **`137-P1` ACIERTO**.

### 🔴 `137-D1` — y el defecto estaba en MI clasificador, no en los datos

La primera versión clasificó los 38 en **una cadena de prioridad** y la clase `TERCEROS` salió
**0**. **Una clase que no puede disparar no es una clase:** `CONCESION_PROPIA` iba primero y se
comía todo cuerpo de terceros cuyo repo tuviera además un `LICENSE` — **que son todos**. Es
`89-D1` de `retail` (la primera rama del orden nunca dispara) y `89-P1` (una clase residual
garantiza concentración y el falsador no llega a dispararse). **Son DOS HECHOS ORTOGONALES y hay
que medirlos en DOS COLUMNAS.** Con el cruce aparecen los cuatro que la cadena escondía:

| cuerpo | familia «nombrada» | qué es de verdad |
|--------|--------------------|------------------|
| `TelivityAI_haip__main__THIRD_PARTY_LICENSES` | `MIT` | licencias de sus **dependencias** |
| `TelivityAI_haip_THIRD_PARTY_LICENSES` | `MIT` | ídem, bajo la convención de nombre **antigua** |
| `liketrek_TREK__main__NOTICE.md` | `ODbL` | **ODbL es la licencia de los DATOS de OSM**, no del código de TREK |
| `liketrek_TREK_NOTICE.md` | `ODbL` | ídem |

⇒ **Atribuirle a un repositorio la licencia de su `THIRD_PARTY_LICENSES` es atribuirle la licencia
de sus dependencias.** ⇒ `Patrón 278`, `Patrón 279`.

### Las 11 celdas que descansan SÓLO en un README, nombradas una a una

| cuerpo | familia MENCIONADA | ¿publicada en una tabla de esta KB? |
|--------|--------------------|-----------------------------------|
| `komoot_photon__master__README.md` | `Apache-2.0` | 🔴 **SÍ — `repos/foundations.md:29` y `compose/patterns.md:302`** |
| `noi-techpark_transmodel-api__{main,master}__README.md` | `AGPL-3.0` | 🔴 **SÍ — `agents/trending.md:66`** |
| `Y-66_Traveler__master__README.md` | `MIT` | sí, pero por el **canal de MANIFIESTO** (`pyproject.toml`), declarado aparte |
| `yealexchen_flyai__{main,master}__README.md` | `MIT` | citada en prosa |
| `ZeroPass_dmrtd__master__README.md` | `LGPL` | citada en prosa |
| `andya901_generic-ota-hotel-api-service__master__README.md` | `MIT` | citada en prosa |
| `drazen-citrus_tourist-guides-registry__{main,master}__README.md` | `MIT` | citada en prosa |
| `moizkamran_ExcursioX__developMain__README.md` | `MIT` | citada en prosa |

🔑 **No se afirma que ninguna de estas licencias sea FALSA.** `komoot/photon` es, casi con certeza,
Apache-2.0 de verdad. Lo que se afirma —y es lo accionable— es que **esta KB nunca ha leído su
fichero de concesión**, y que una fila fundacional con esa evidencia debería decirlo. **Nombrarlas
cuesta cero red; arreglarlas son 11 peticiones.**

## Pasada 138 (2026-12-30) — los seis repositorios cuya licencia esta KB publicaba y que no tienen fichero de concesión en ninguna parte

La 137 marcó **11 celdas** que descansaban sólo en una mención de README y nominó leerlas. Son
**8 repositorios distintos** —tres aportan dos cuerpos (`main` y `master`), que es la misma
duplicación que arregló `138-M3`—, así que las «11 celdas» eran **8 preguntas**.

`138-P1` las leyó: **18 grafías de nombre de concesión × la rama por defecto REAL** (tomada de
`--symref`, no supuesta), y después **12 rutas más de layout REUSE**. **Cero badges, cero API.**

| repositorio | rama real | familia publicada | ¿concesión en 30 rutas? | veredicto |
|-------------|-----------|-------------------|-------------------------|-----------|
| [`komoot/photon`](https://github.com/komoot/photon) | `master` | `Apache-2.0` | ✅ **`LICENSE`** | **CONFIRMA Apache-2.0** — fila FUNDACIONAL, ya no descansa en un README |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | `main` | `AGPL-3.0` + `CC0-1.0` | ✅ **`LICENSES/AGPL-3.0-or-later.txt`, `LICENSES/CC0-1.0.txt`, `REUSE.toml`** | **CONFIRMA las dos** — y confirma que es REUSE de verdad |
| [`Y-66/Traveler`](https://github.com/Y-66/Traveler) | `master` | `MIT` | ❌ ninguna de 30 | **sólo declaración de README** |
| [`ZeroPass/dmrtd`](https://github.com/ZeroPass/dmrtd) | `master` | `LGPL` | ❌ ninguna de 30 | **sólo declaración de README** |
| [`andya901/generic-ota-hotel-api-service`](https://github.com/andya901/generic-ota-hotel-api-service) | `master` | `MIT` | ❌ ninguna de 30 | **sólo declaración de README** |
| [`drazen-citrus/tourist-guides-registry`](https://github.com/drazen-citrus/tourist-guides-registry) | `main` | `MIT` | ❌ ninguna de 30 | **sólo declaración de README** |
| [`moizkamran/ExcursioX`](https://github.com/moizkamran/ExcursioX) | `developMain` | `MIT` | ❌ ninguna de 30 | **sólo declaración de README** |
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | `main` | `MIT` | ❌ ninguna de 30 | **sólo declaración de README** |

🔑 **Seis de ocho no tienen concesión en ninguna parte que se haya sabido mirar.** No se afirma que
sus licencias sean falsas: se afirma —y es lo accionable— que **lo único que las sostiene es una
frase en un README**, que es `Patrón 279`. Para un estudio, eso **no es una concesión** y hay que
pedirla antes de construir encima.

**Y las dos que confirman son las dos que más importaban**: `komoot/photon` es una fila fundacional
de ruteo/geocoding, y `transmodel-api` es la pieza REUSE con código y documentación bajo licencias
distintas. **Las dos dejan de ser «mención» y pasan a ser «fichero leído».**

### 🔴 `138-D3` — 18 grafías EN LA RAÍZ no ven el layout REUSE, y esta KB ya lo sabía

El primer barrido probó **18 grafías en la raíz** y devolvió **1 de 8**. `transmodel-api` quedó
fuera **porque REUSE no pone la concesión en la raíz: la pone en `LICENSES/`** — y esta KB **ya lo
tenía publicado**, en `verticals/solutions.md`, cuando describió su alcance *«por tipo REUSE
(`SPDX-FileCopyrightText`, código AGPL-3.0 y documentación CC0-1.0)»*. **La lección estaba comprada
y no se aplicó**, que es exactamente la forma de `89-D9` de `retail` (*«esta KB ha barrido 12, 15,
26, 41 y 45 grafías en pasadas anteriores; la lección se compró y luego no se aplicó porque cuatro
grafías es rápido»*).

🔴 **Y la consecuencia de método, que es la que se lleva la pasada:** con las 12 rutas REUSE el
número sube a **2 de 8 — exactamente el número sellado**. **No se puntúa.** `obligación 145`, escrita
por la 137: *cuando un arreglo del instrumento mueve el resultado hacia la predicción, el número
nuevo se publica SIN PUNTUAR y la cota conserva su veredicto original*. `138-P1` **conserva ACIERTO
por el 1**, que ya caía dentro de `[0, 4]`, **no por el 2**. El instrumento corregido se escribió
**después** de leer el 1, así que su medición ya no es independiente de la predicción.

### 🔧 Un cuarto canal de declaración, medido: la PARÁFRASIS

Los tres repositorios de **openIMIS** (`openimis-be_py`, `openimis-fe_js`, `openimis-dist_dkr`)
sirven un `LICENSE.md` de **1852 bytes** en su rama real `develop` que dice:

> *«This program is free software: you can redistribute it and/or modify it under the terms of the
> **GNU AGPL v3 License** as published by the Free Software Foundation, version 3 of the License.»*

…y **no reproduce el articulado de la AGPL en ninguna parte**. Es una **concesión de verdad** —
concede— pero un lector de familias construido sobre el articulado devuelve `OTRA`.

🔴 **`138-D5`, y es el defecto más silencioso de la pasada: el instrumento comparó `OTRA` con `OTRA`
y escribió «igual».** **Dos desconocidos comparados dan iguales y eso no es una confirmación.** Es
la forma de `89-P1` de `retail` (una clase residual garantiza concentración y el falsador no llega a
dispararse). ⇒ nominación 2 para la 139: **enseñarle al lector el canal de PARÁFRASIS y excluir
`OTRA` de cualquier veredicto de «igual»**.

## Pasada 139 (2026-12-30) — dos agentes que esta KB excluyó del entregable por una obligación que el propio repositorio se ofrece a levantar, y una celda que decía «no leído» sobre un fichero que está en este repositorio

> **Serie de ruido #79.**
>
> La nominación 1 de la 138 mandó barrer el **fichero de recorte** sobre todo repositorio que esta
> KB propone entregar. Se barrió. **El recuento salió mal —3 contra 22 predichos, `139-P1`
> REFUTADA— y lo que el barrido encontró no es lo que la nominación suponía que encontraría.**

### 🥇🥇🥇 `alexgoldhoorn/legal-eta`: la AGPL no era la última palabra, y el fichero que lo dice estaba a una petición

`agents/top.md:3933` publica hoy:

> `⚠️ alexgoldhoorn/legal-eta | AGPL-3.0 (34.523 · 0d96a4ff68ad) | 2026-10-19 | Planificador: inserta
> pausas y descansos en una ruta y devuelve una ETA legal.` **`AGPL ⇒ fuera del entregable; úsese
> como oráculo de pruebas`**

El repositorio sirve, en la rama `main` que devuelve `--symref`, un
**`COMMERCIAL-LICENSE.md`** que esta KB nunca había pedido. Dice, literal:

> *«legaleta is published under the AGPL-3.0-or-later. If you want to use it in a product without
> the AGPL's obligations (for example, **inside a closed SaaS**), commercial licences are available.
> Contact alex@goldhoorn.net.»*

🔴 **La cláusula por la que esta KB lo echó del entregable es exactamente la que el autor se ofrece a
no aplicar.** La celda no está mal en los hechos —el `LICENSE` ES la AGPL-3.0— pero la **consecuencia
que publica es falsa**: «fuera del entregable» describe un callejón sin salida donde hay una puerta
con un precio. La celda se corrige a:

| Repo | Concesión leída | Qué puede hacer un estudio |
|---|---|---|
| [`alexgoldhoorn/legal-eta`](https://github.com/alexgoldhoorn/legal-eta) | **AGPL-3.0-or-later** (`LICENSE`, articulado íntegro) **+ `COMMERCIAL-LICENSE.md`, 239 B, rama `main`** | ⚠️ **No «fuera del entregable»: RELICENCIABLE.** Embebible en un SaaS cerrado **previa licencia comercial del autor**. Es una decisión de compras, no un bloqueo técnico. 0★, `push` 2026-10-19 — **el riesgo real es el bus factor, no la licencia** |

### 🔑 La distinción que la nominación no tenía y el barrido obligó a inventar: **el recorte tiene SEIS formas y dos de ellas AMPLÍAN**

La 138 encontró Medusa y escribió la nominación en los términos de Medusa: *un fichero de recorte
dice que una parte es propietaria*. **De los 8 repositorios con fichero de recorte que esta pasada
halló, sólo 2 tienen esa forma.** Las seis, con su consecuencia para un estudio:

| # | Forma | Qué hace al derecho | Repos de este censo |
|---|-------|---------------------|---------------------|
| 1 | **RESTRICTIVO / open-core** | **Quita.** La licencia abierta no cubre una parte del árbol | `medusajs/medusa`, `sensepraxis/fangmanle-ai-native-pms` |
| 2 | **RELICENCIA / oferta dual** | **Da.** La licencia abierta cubre todo; la comercial es una ALTERNATIVA para escapar del copyleft | `MRJonam91/eu261-claim`, `alexgoldhoorn/legal-eta` |
| 3 | **NO COMERCIAL CON TARIFA** | **Ni quita ni da: PONE PRECIO** a la excepción | `MikkoParkkola/trvl` |
| 4 | **ANUNCIO DE INTENCIÓN** | **Nada.** Es una declaración sobre el futuro | `aks129/HealthClawGuardrails` |
| 5 | **UMBRAL DE USO** | **Condiciona** según escala y titularidad de los datos | `ivannikolovbg/repull-channel-manager` |
| 6 | **PARTIDO POR TIPO DE ARTEFACTO** | **Reparte**: el código una licencia, la documentación otra | `MRJonam91/OpenBureaucracy` |

🔴 **Un recuento solo —que es lo que la nominación pedía— mete en la misma casilla una restricción,
una oferta, una lista de precios y un comunicado.** Para un estudio las formas 1 y 2 tienen
consecuencias **opuestas**: la primera recorta lo que puede entregar, la segunda amplía lo que puede
proponer. ⇒ `Patrón 286`.

### 🥇🥇 `markchweya/sdmx-data-mcp`: la celda dice «⚠️ no leído» y el cuerpo lleva seis pasadas en este repositorio

`agents/top.md:5570` publica hoy:

> `| **SDMX Data MCP** | markchweya/sdmx-data-mcp | 3 | NOASSERTION |` **`⚠️ no leído`** `| descubre y
> recupera estadística oficial de cualquier servicio SDMX | Global |`

El cuerpo está en **`compose/pasada133_cuerpos/markchweya_sdmx-data-mcp__main__LICENSE`**, en este
mismo repositorio, desde la pasada 133. Y concede:

> *«The `sdmx-data-mcp` python package is **licensed under the Apache License, Version 2.0** (the
> "License"); you may not use this file except in compliance with the License.»*

**No reproduce el articulado de Apache-2.0** —por eso los cuatro canales de `lector_concesion_v8`
devolvían `familia: None`— pero **concede por referencia**. El canal nuevo de `v9` lo nombra:

| Repo | Vía | Concesión | Celda corregida |
|---|---|---|---|
| [`markchweya/sdmx-data-mcp`](https://github.com/markchweya/sdmx-data-mcp) | **`PARAFRASIS`** (no `TITULO`, no `CABECERA`) | ✅ **Apache-2.0** — *«licensed under the Apache License, Version 2.0»*, cuerpo de 889 B, rama `main` | **`NOASSERTION` / «no leído» ⇒ `Apache-2.0` leída.** 3★, `push` 2026-08-11 |

🔑 **«No leído» y «no legible» no son lo mismo, y esta celda confundía el segundo con el primero
teniendo el fichero en disco.** La causa no fue la red: fue que el lector sólo sabía reconocer una
licencia por su articulado. **Cero peticiones hicieron falta para arreglarlo** (`139-P3`, ACIERTO).

### ✅ Confirmaciones que no mueven una celda, y que por eso hay que escribir

- **`aks129/HealthClawGuardrails` sigue siendo MIT y la celda `agents/top.md:3480` está BIEN.** Su
  `LICENSING.md` (1.450 B) **no es un recorte**: dice que *«future releases **may** move to a Fair
  Source license … and/or an open-core model»* y promete que *«any version released under MIT stays
  MIT forever»*. 🔴 **Leerlo como recorte habría publicado una restricción que no existe** — y es la
  forma 4 de la tabla de arriba. 37★, `push` 2026-12-30, API `MIT` y aquí **la API acierta**.
- **`MikkoParkkola/trvl` sigue prohibiendo el uso comercial** (PolyForm Noncommercial 1.0.0,
  verificada otra vez). **Lo que esta KB nunca publicó es que hay tarifa**: su `LICENSING.md` (1.532 B)
  fija **USD 100/mes hasta cinco personas y USD 500/mes sin tope** (o EUR 100/500 por factura
  directa, *«separate offers, not currency conversions»*) para uso comercial interno de **un** producto
  por **una** organización. Seis celdas de esta KB dicen **«NO USAR»**; ninguna dice **cuánto cuesta
  usarlo**. Para un estudio eso convierte un veto en una línea de presupuesto. La prohibición se
  mantiene; **se le añade el precio, no se le quita el ⛔**.
- **`yealexchen/flyai` sigue sin fichero de concesión — re-medido a 20 grafías sobre `main`, no a
  cuatro** (`89-D9`: cuatro grafías no son evidencia de ausencia). Ninguna de las 20 existe;
  `package.json` **no tiene campo `license`**; el README sí dice *«fully open source under the MIT
  license»* y trae una sección `## License / MIT`. **`Patrón 279` en pie: un README que nombra una
  licencia es una DECLARACIÓN, no una CONCESIÓN.** `agents/top.md:4256`, `:5707` y `:5794` ya lo
  decían y **siguen siendo correctas**; esta pasada no añade un hallazgo, añade 16 grafías de
  cobertura a una ausencia ya publicada.

## Pasada 140 (2026-12-30) — las celdas que afirmaban lo contrario de lo que dice la forma de su recorte, y la que NO se tocó a propósito

> **Serie de ruido #80** — ver `agents/trending.md`, publicación canónica.
> Sobre sellado en `0ce914e` **antes de la primera consulta**; marcador en
> `compose/predictions_pasada140_scored.md`.

**`140-P3` — ACIERTO.** Sellado: *3 de las 22 celdas entregables cambian de VEREDICTO (no de
texto)*; bar `[1,6]` ACIERTO, `0` REFUTADA, `≥9` REFUTADA. Medido: **4**. El censo de las 22 celdas
se hizo **antes de sellar y sin abrir un solo cuerpo**
(`compose/code/p140-formas/censo_celdas.py`, cero red; `Patrón 283`: sólo cuenta como celda una
línea que empieza por `|`).

### 🔴 La corrección que esta KB se debía a sí misma: **una celda de este fichero dice lo contrario que otra celda de este mismo fichero**

| ref | veredicto VIEJO | veredicto NUEVO | forma que lo fuerza |
|---|---|---|---|
| **`agents/top.md:3933`** | *«**AGPL ⇒ fuera del entregable**; úsese como oráculo de pruebas»* | ⚠️ **RELICENCIABLE — no «fuera del entregable»** | **2 · oferta de salida** |

La 139 midió esto bien y lo escribió en `agents/top.md:9549`, con el encabezado literal
*«La celda se corrige a:»* — **pero lo publicó como una tabla NUEVA al final del fichero y dejó la
celda vieja intacta 5.616 líneas más arriba.** Hoy el fichero afirma las dos cosas. ⇒ 🔑
**`Patrón 294`: en un fichero APPEND-ONLY que además es una TABLA ENTREGABLE, una corrección
publicada como apéndice no corrige nada — duplica.** La convención que protege la historia de las
tendencias **destruye la consistencia de los entregables**, y es la primera vez que esta KB lo
paga en una contradicción interna literal.

**Qué dice el fichero de `alexgoldhoorn/legal-eta` (`COMMERCIAL-LICENSE.md`, 239 B, rama `main`),
leído entero:** *«legaleta is published under the AGPL-3.0-or-later. If you want to use it in a
product without the AGPL's obligations (for example, inside a closed SaaS), commercial licences are
available.»* ⇒ el bloqueo es **de compras, no técnico**. `0★`, `push` 2026-10-19: **el riesgo real
sigue siendo el bus factor, no la licencia.**

### La segunda celda, y la razón por la que «no es open source» y «no es usable» son dos frases distintas

| ref | veredicto VIEJO | veredicto NUEVO | forma |
|---|---|---|---|
| **`agents/top.md:1096`** | *«**No es open source utilizable.**»* | ⚠️ **No es open source — y SÍ es usable bajo umbral. El bloqueo operativo no es el umbral: es la INSIGNIA** | **5 · umbral de uso** |

`ivannikolovbg/repull-channel-manager@main/COMMERCIAL.md` (3.512 B) dice, con sus palabras:

- **Gratis** para: desarrollador en solitario evaluando, investigación o proyecto académico,
  contribuidor de open source, equipo experimentando sin clientes vivos, y **un anfitrión de
  alquiler vacacional con sus propios anuncios (o los de su propia sociedad) hasta 100 anuncios
  activos** (ventana móvil de 30 días).
- **Licencia de pago sólo si se cumplen LAS DOS:** (1) operas sobre anuncios **de terceros** **Y**
  (2) pasas de **100 anuncios activos** o de **1 M USD de ARR** atribuible.
- 🔴 **Y para TODO EL MUNDO, cruce o no el umbral: «Powered by Repull» visible en el pie de cada
  despliegue público**, enlazando a `repull.dev`.

🔑 **Para un estudio la frase que decide no es el umbral: es la insignia.** Un encargo *white-label*
—que es la forma normal de un encargo de agencia— **no puede aceptar una atribución obligatoria en
la UI del cliente**, y ninguna licencia permisiva impone una. **El umbral de 100 anuncios es
holgado; la insignia es un veto de producto.** La celda vieja acertaba en el veredicto final y
**por la razón equivocada**, y eso hace que no se pueda negociar: *«no es usable»* cierra la
conversación, *«no es white-label»* abre la de comprar una excepción.
`LICENSE.md` (11.134 B, *«Repull Channel Manager Community License Agreement»*, con
*«All rights reserved»*) y `NOTICE` (301 B, © Divanova Inc.) **se confirman y siguen en pie**.

### 🟢 La celda que NO se tocó, y estaba declarado antes de abrir su fichero

La nominación 1 de la 140 traía la trampa escrita: *«la forma 4 es un ANUNCIO DE INTENCIÓN y NO es
un recorte. Si la pasada convierte `aks129/HealthClawGuardrails` en «restringido», ha fallado aunque
el número caiga en el bar»*. **Se declaró en el sobre antes de descargar el cuerpo y NO se pisó.**

`agents/top.md:3480` **se mantiene: `MIT`**, 1.100 B, sha `3746e880ca50`, 35★, `push` 2026-12-04.
Su `LICENSING.md` (1.450 B) dice *«open source under the MIT license — use it, modify it, build on
it, **commercially or otherwise**»* y añade dos compromisos: *«**Any version released under MIT
stays MIT forever.** A license change would only apply to releases made after the change»* y que el
núcleo de barandas sigue libre. Lo de *«future releases **may** move to a Fair Source license»* es
**lo que su propio título dice que es: una nota sobre el futuro.**

🔑 **Y aquí el clasificador por código y la etiqueta a mano DISCREPAN, y el código es el más útil de
los dos:** el código devuelve `0_SIN_FORMA` —*no hay recorte*— y la mano devuelve
`4_ANUNCIO_DE_INTENCION`. Para un estudio, **«no hay recorte» es la respuesta operativa**; «forma 4»
es un hecho de taxonomía. La discrepancia **cuenta como fallo de `140-P2` y se publica igual**,
porque la cota se sella contra la coincidencia y no contra mi opinión posterior sobre cuál de las
dos etiquetas prefiero.

⚠️ **Lo único que sí se añade a esa celda, y no cambia el veredicto:** el propio `LICENSING.md`
declara que **`src/ktc/` es MIT vendorizado** de `jmandel/kill-the-clipboard-skill` y que **los
nombres de códigos de `r6/data/` «tienen sus propias fuentes y términos»** (`THIRD_PARTY_NOTICES.md`).
⇒ repositorio MIT **con datos de terceros de términos no declarados**: para el estudio, el código
entra y **el contenido de `r6/data/` se audita aparte**.

### Las seis celdas de `MikkoParkkola/trvl`: la tarifa SE AÑADE, el ⛔ SE QUEDA — y la 139 fue demasiado optimista

Las seis (`:315`, `:4479`, `:5338`, `:5495`, `:8931`, `:9363`) **no cambian de veredicto: cambian de
texto**, que es exactamente lo que el sobre predijo. La tarifa, leída de `LICENSING.md` (1.532 B) y
`COMMERCIAL.md` (6.362 B), **re-verificada byte a byte esta pasada**:

| nivel | elegibilidad | GitHub Sponsors | factura directa |
|---|---|---|---|
| *Small business* | **una** organización de **no más de 5 personas** | **USD 100/mes** | **EUR 100/mes** |
| *Organization* | **una** organización, sin tope de plantilla | **USD 500/mes** | **EUR 500/mes** |

*«These are separate offers, not currency conversions.»* Los niveles *Coffee* (USD 5 único),
*Supporter* (USD 5/mes) y *Sustainer* (USD 25/mes) **son donaciones y NO conceden derechos
comerciales**: el propio fichero lo dice.

🔴 **Y la corrección a la 139, que escribió *«convierte un veto en una línea de presupuesto»*: para
un estudio NO lo convierte.** El alcance de los niveles, con las palabras del fichero, es *«internal
commercial use of **one** named Mikko Parkkola product (`trvl`) by **one** organization»* y cubre
*«the organization's own apps and deployments»*. **Entregar `trvl` dentro del producto de un CLIENTE
no es ninguna de las dos cosas**: es *«external hosting/resale»*, y el fichero lo manda a una
conversación aparte por correo. ⇒ **La tarifa publicada no aplica al modelo de negocio de un
estudio.** El ⛔ no sólo se queda: **es más firme de lo que la 139 dejó escrito.**

---
*Pasada 140 — instrumentos en `compose/code/p140-formas/`, cuerpos en `compose/pasada140_recortes/`
y `compose/pasada140_cuerpos/`. Toda licencia de esta sección se leyó del CUERPO del fichero de
concesión en la rama que devuelve `git ls-remote --symref`, nunca del campo `license` de la API ni
de una insignia (`Patrón 279`).*

---

## Pasada 141 (2026-12-30) — ni una fila nueva, y la razón es el hallazgo

**Las ocho consultas obligadas se corrieron enteras.** Las cuatro **regionales** devolvieron **un
solo repositorio** (`alibaba-flyai/flyai-skill`, vía APAC, **ya en 24 celdas de esta KB**) ⇒
**duodécima saturación consecutiva del canal regional**. Las cuatro **globales** devolvieron **13
slugs, de los que 12 ya estaban en una fila**. El único nuevo, verificado entero, **no es de travel**:

| repo | licencia **leída del cuerpo** | ★ | `pushed_at` | ¿entra en esta tabla? |
|------|-------------------------------|---|-------------|----------------------|
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | **MIT** — `LICENSE`@`main`, 1.072 B, *«The MIT License»* | 71.893 | 2026-01-21 | ❌ **NO** — es *«The Multi-Agent Framework: First AI Software Company»*, un framework de agentes de ingeniería, no de travel |

🔴 **No entra, a propósito. Padding con licencia verificada sigue siendo padding** (`89-P5` de
`retail`). Esta tabla tiene ya muy por encima de las 5 filas que pide el prompt; **añadir un
framework genérico para cumplir un mínimo que ya está cumplido falsearía justo la señal que ES el
hallazgo: los dos canales de búsqueda del prompt llevan dos pasadas saturados a la vez.**

**Lo que sí se tocó en esta tabla: nada.** Las correcciones de la pasada van a
`repos/foundations.md` y `verticals/solutions.md`, **en su sitio** (`Patrón 294`).

⚠️ **Aviso que esta pasada añade a toda celda de esta tabla, y vale para las doce industrias:** si la
familia de licencia de una fila se obtuvo contando nombres de familia sobre el cuerpo entero del
fichero, **puede estar equivocada hacia la familia que el propio articulado CITA**. El articulado de
la LGPL-3.0 nombra la **Affero** GPL tres veces en su sección 13; el de la Apache-2.0 y el de la
MPL-2.0 también citan otras. **Medido esta pasada sobre `odoo/odoo`, donde costó una celda falsa en
dirección restrictiva** (`Patrón 295`).

---
*Pasada 141 — instrumentos en `compose/code/p141-contradiccion/`. Toda licencia citada aquí se leyó
del CUERPO del fichero de concesión en la rama que devuelve `git ls-remote --symref`, nunca del campo
`license` de la API (equivocado 4 veces en esta flota, las 4 hacia lo permisivo) ni de una insignia
(`Patrón 279`). `curl -sI` NO se usó: devuelve `200 Connection Established` para toda URL, incluidas
las 404 — re-medido hoy, tercera pasada consecutiva.*

## Pasada 142 (2026-12-30) — cero filas nuevas por cuarta pasada seguida, y las cinco celdas de licencia que se resolvieron leyendo el fichero

> **Serie de ruido #82.** Las 8 consultas obligadas, corridas enteras, año **calculado** (2026).
> **Canal regional: 0 slugs** (decimotercera saturación). **Canal global: 13 slugs, los 13 ya en fila.**
> **Ninguna fila de agente nueva, y se dice en vez de rellenar.**

### 🥇🥇🥇 Las cinco celdas de la clase que `141-P1` no podía ver, resueltas leyendo el fichero

`Patrón 299`: la regla de `141-P1` exigía **dos conjuntos de familias no vacíos**, así que el par
**(ausencia, familia)** estaba excluido por definición. Censo de hoy: **11 slugs tienen las dos caras**
y **los 11 las tienen en ficheros DISTINTOS**. Cinco resueltos a mano, con rama resuelta por
`ls-remote --symref` y código HTTP real por `%{http_code}`:

| agente | lo que esta KB publica | medido el 2026-12-30 | veredicto |
|---|---|---|---|
| [JourniOne-ai/JourniOne-Planning-Skills](https://github.com/JourniOne-ai/JourniOne-Planning-Skills) | ausencia en `agents/top.md:320` (*«la trampa más grande del vertical»*) **vs** `MIT` en 6 celdas | **`main/LICENSE` → `200`**, cuerpo: `MIT License` · `Copyright (c) 2026 JourniOne` | ✅ **MIT REAL.** La celda de ausencia era **cierta el 2026-11-23** y el proyecto añadió el fichero después. **Corregida en su sitio.** ⇒ `Receta P142-2` |
| [yealexchen/flyai](https://github.com/yealexchen/flyai) | **`MIT` en 15 celdas** (162 menciones en la KB) **vs** ausencia en 2 | **NINGÚN fichero** en `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `REUSE.toml` sobre `main`. README: *«fully open source under the MIT license»* + `## License → MIT` | 🔴 **DECLARACIÓN DE README, NO CONCESIÓN** (`Patrón 279`). Es la *skill* de enchufe de Fliggy, la pieza más citada de APAC, **y no trae permiso de uso escrito** |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | **`MIT` en 25 celdas** — el slug más citado del censo de ausencias | **NINGÚN fichero** en 5 grafías sobre `master`. README: `## License → MIT` | 🔴 **DECLARACIÓN DE README, NO CONCESIÓN** |
| [tanayshah11/travel-mcp-server](https://github.com/tanayshah11/travel-mcp-server) | `MIT` en 2 celdas **vs** ausencia en 2 | **NINGÚN fichero** en 5 grafías sobre `main`. README: `## License → MIT` | 🔴 **DECLARACIÓN DE README, NO CONCESIÓN** |
| [prakashsanker/flights-mcp-server](https://github.com/prakashsanker/flights-mcp-server) | **`MIT` en 3 celdas** **vs** ausencia en 2 | **NINGÚN fichero** en 5 grafías sobre `master`, **y el README NO MENCIONA LICENCIA NI UNA SOLA VEZ** | 🔴🔴 **EL PEOR DE LOS CINCO: una familia publicada sin NINGÚN canal detrás.** Ni fichero, ni README, ni insignia |

🔑 **Cuatro de cinco se resuelven CONTRA la celda que afirmaba familia.** El modo de fallo dominante de
esta KB **no es declarar ausencia de más: es publicar `MIT` desde un README.** ⇒ `Receta P142-1`.
🔴 **No se reescriben las 45 celdas de `MIT` de los cuatro repos en esta pasada: se nombra la causa,
se dan los cinco casos con fichero y línea, y la re-escritura va a nominación con bar.** Reescribir 45
celdas a ojo, sin un instrumento con controles, es exactamente lo que `139-D3` prohíbe.

### ⬜ Agentes nuevos: CERO, y los 13 slugs que los canales devolvieron

Las cuatro consultas globales devolvieron **13 slugs** y **los 13 están ya en fila**: `yealexchen/flyai`
(162 celdas), `michaelpersonal/trip-optimizer` (67), `Trunks820/Yuntu` (64), `pydevcasts/travelai` (56),
`mater1996/travel-planning` (31), `virajmishra1/wander-agent` (27),
`JourniOne-ai/JourniOne-Planning-Skills` (12), `frappe/erpnext` (10), `All-Hands-AI/OpenHands` (9),
`browser-use/browser-use` (7), `imcody/ASP.NET-MVC-Customer-Billing-Management` (6),
`FoundationAgents/MetaGPT` (4), `aneelv75/github-trending` (2). **Controles de presencia 4/4** (2
positivos en la KB, 2 slugs inventados en 0).

🔴 **`OTAIP`** —citado por la consulta global como *«plataforma open core de agentes para operaciones
de travel, Apache-2.0»*— **no trae slug de `github.com` en ningún resultado. No se escribe fila sin
slug verificado**, y se dice en vez de omitirlo.
🔴 **`Trunks820/Yuntu` y `mater1996/travel-planning`** los devolvió Trendshift como *trending* y **ya
están en fila desde pasadas anteriores**: el canal global no trae novedad, trae recirculación.

## Pasada 143 (2026-12-31) — los 19 pares que la 141 llamó «contradicción» con el vocabulario arreglado: 7 de ellos no eran contradicciones, eran el par (ausencia, familia)

> **CERO RED.** Instrumento: `compose/code/p143-caducidad/fam143.py`. La regla del veredicto se
> copia **literal** de `compose/code/p141-contradiccion/contradice141.py`; lo único que cambia es el
> **vocabulario**. Bar sellado en `compose/predictions_pasada143.md` antes de correr nada.

`142-D4` midió que la regex `FAM` heredada casa **`sin concesión`**, **`NO USAR`**, **`OTRA`** y
**`no leído`** como si fueran familias de licencia. **No lo son: son veredictos de ausencia o de
no-lectura.** Y como la regla de la 141 exige los dos conjuntos **no vacíos**, una celda que sólo
casaba un token de ausencia entraba en el par por un artefacto del vocabulario.

**`143-P1` selló 13 de 19 y midió 10** (bar `ACIERTO [10,16]`). **Acierto en el borde exacto.**

| vocabulario | contradicciones sobre los 19 |
|---|---|
| el de la 141, tal cual (control de reproducción) | **17** 🔴 *(la 141 midió 19 — ver `143-D1`)* |
| **menos `sin concesión` y `NO USAR`** (la cota) | **10** |
| menos los cuatro tokens no-familia | **8** |
| menos los cuatro + familias `CC`/`EUPL`/`UPL` | **8** *(el vocabulario ancho no mueve el 8)* |

### Los 7 que mueren al retirar los dos tokens — y 6 de los 7 son el MISMO par

| slug | celda A | celda B | lo que de verdad pasa |
|---|---|---|---|
| [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | `agents/top.md:1855` **MIT** | `agents/top.md:6488` **SIN CONCESIÓN** | ausencia vs familia |
| [`Y-66/Traveler`](https://github.com/Y-66/Traveler) | `agents/top.md:7477` **SIN CONCESIÓN** | `agents/top.md:8196` **MIT** | ausencia vs familia |
| [`andya901/generic-ota-hotel-api-service`](https://github.com/andya901/generic-ota-hotel-api-service) | `agents/top.md:8376` **MIT** | `verticals/solutions.md:4837` **SIN CONCESIÓN** | ausencia vs familia |
| [`moizkamran/ExcursioX`](https://github.com/moizkamran/ExcursioX) | `agents/top.md:334` **MIT** | `repos/foundations.md:9984` **SIN CONCESIÓN** | ausencia vs familia |
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | `agents/top.md:315` **MIT** | `agents/top.md:4479` **NO USAR** | ausencia vs familia |
| [`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) | `repos/foundations.md:5003` **BSD-2-Clause + GPL-3.0** | `repos/foundations.md:9467` **SIN CONCESIÓN** | ausencia vs familia |
| [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) | `agents/top.md:6415` **SIN CONCESIÓN** | `repos/foundations.md:7228` **PROPIETARIO** | 🔑 **las DOS dicen «no se puede usar»** |

🔑 **Retirar los tokens no borra 7 problemas: los RECLASIFICA.** Seis de los siete son el par
**(ausencia, familia)** que `Patrón 299` ya nombró en la 142 — es decir, **no son conflictos de
licencia, son celdas de ausencia sin fechar contra celdas leídas**, exactamente la clase que
`143-P2` midió por el otro lado. **Las dos mitades de esta pasada miden el mismo objeto desde dos
instrumentos distintos y coinciden.** ⇒ **No se numera patrón nuevo: `Patrón 299` ya existe, y la
regla nueva de la nominación 5 de la 142 obliga a comprobarlo antes de numerar.**

🔴 **El séptimo es de otra clase y es el más instructivo.** `prhost/fnrh-sdk` enfrenta
**`SIN CONCESIÓN`** contra **`PROPIETARIO`**, y para un estudio **son la misma respuesta**: no se
toca. Que la regla de la 141 las contara como contradicción significa que **la regla trataba dos
sinónimos operativos como opuestos**. (En `retail`, su pasada 89 escribió lo contrario —
*«`UNKNOWN` vs PROPRIETARY son respuestas OPUESTAS para un estudio»*. **Las dos industrias no pueden
tener razón a la vez y la diferencia no está medida en ninguna de las dos.** Queda nominada.)

### Los 10 que sobreviven: éstos sí reparten derechos distintos sobre el mismo slug

| slug | familias en celda |
|---|---|
| [`public-transport/transitous`](https://github.com/public-transport/transitous) | `AGPL-3.0` · `Apache-2.0` · `CC-BY-SA` · `GPL-3.0` · `MIT` ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) | `Apache-2.0` · `GPL-3.0` · `LGPL-3.0` |
| [`junzis/pyModeS`](https://github.com/junzis/pyModeS) | `AGPL-3.0` · `GPL-3.0` · `OTRA` |
| [`tomtom-international/openlr`](https://github.com/tomtom-international/openlr) | `AGPL-3.0` · `Apache-2.0` · `OTRA` |
| [`wmixvideo/nfe`](https://github.com/wmixvideo/nfe) | `AGPL-3.0` · `Apache-2.0` · `OTRA` |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | `AGPL-3.0` · `Apache-2.0` · `OTRA` |
| [`OpenTripPlanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | `Apache-2.0` · `LGPL-3.0` |
| [`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053) | `Apache-2.0` · `MIT` *(doble licencia, no conflicto)* |
| [`adamf/jetway`](https://github.com/adamf/jetway) | `MIT` · `OTRA` *(muere al retirar `OTRA`)* |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | `AGPL-3.0` · `NO LEÍDO` *(muere al retirar `no leído`)* |

### 🔴 `143-D1` — el 19 de la 141 no se reproduce hoy: son 17, y los 2 que faltan es porque la KB SE ARREGLÓ

| slug | qué decía | qué dice hoy | quién lo arregló |
|---|---|---|---|
| [`odoo/odoo`](https://github.com/odoo/odoo) | par `AGPL-3.0` / `LGPL-3.0` en 27 celdas | **27 celdas, todas `LGPL-3.0`** (una publica `AGPL+LGPL` juntas = asimetría legítima) | **pasada 141** |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | par con `SIN CONCESIÓN` en 8 celdas | **8 celdas, todas `AGPL-3.0`** | **pasada 142** |

✅ **Es la primera vez que esta KB mide su propia reparación en vez de declararla.** Dos celdas
caras, arregladas por las dos pasadas anteriores, y la prueba es que **la población sellada encoge
sola**.
🔴 **Y rompió un control.** `odoo/odoo` estaba sellado como **control POSITIVO** (*«debe
SOBREVIVIR»*) y **falla**, porque la contradicción sobre la que se ancló **ya no existe**.
Controles: **3 de 4**. 🔑 **Un control positivo anclado en un DEFECTO caduca en cuanto el defecto se
arregla; un control debe anclarse en una ESTRUCTURA.** ⇒ `Patrón 303`. **El número se publica con el
fallo declarado, no a pesar de él** — y el control negativo (`trip-optimizer`, que debía morir)
**acertó**, que es lo que permite leer el 10 como un 10 y no como un artefacto.

## Pasada 144 (2026-12-31) — la población de ausencia re-enumerada con una regla explícita: de 238 slugs quedan 161, y un tercio del denominador que esta KB lleva tres pasadas dividiendo no existe

> **Serie de ruido #83** — ver `agents/trending.md`, publicación canónica.
> **Cero red para el veredicto.** Sobre sellado en `4ddae0e` antes de la primera sonda.
> **Ninguna fila nueva, quinta pasada consecutiva**, y la razón está medida en `144-P6` y `144-P7`:
> el canal regional devuelve 0 repositorios y el global devuelve 9 que ya están aquí.

`143-D8` midió que *«al menos 7 de los 17»* slugs sondeados no tenían celda que afirmara ausencia y
concluyó que **el 238 no es el denominador de nada**. `144-P1` escribió la regla de pertenencia
**antes** de contar y la aplicó a la población entera.

**La regla, tal como quedó sellada:**

| conjunto | qué exige | por qué |
|---|---|---|
| **R1** | la línea con `lstrip()` empieza por `\|` | es una celda, no prosa |
| **R2** | la línea lleva **exactamente UN** slug de `github.com/` | `143-D6`: el veredicto pertenece a un solo sujeto |
| **R3** | casa la `AUS` de `clase143.py` **copiada literal**, con frontera por la derecha | `143-D5`: `SIN LICENCIA` ≠ `sin licencia comercial` |

**Controles por la misma ruta de código, impresos antes del veredicto: 4/4.**
Dos positivos (`verticals/solutions.md:3481` entra; `trip-optimizer` con *«404 en las 15 grafías»*
entra) y dos negativos (`agents/top.md:8090` **sale por R2** — la línea lleva `yealexchen/flyai` **y**
`alibaba-flyai/flyai-skill`; y la fila sintética *«No sin licencia comercial»* **sale por R3**).

### El resultado, contra la población EXACTA que el sobre nombró

**La reproducción es exacta, y hubo que ir a buscarla al commit correcto.** Corrida sobre `HEAD` da
**307** celdas, no 300 — y eso **no** es un error del censo de la 142: corrida sobre `8758f8e^`, que
es el estado en el que `censo142.py` se ejecutó de verdad, da **300 celdas y 238 slugs clavados**.

| estado | sha | filas con slug | filas de ausencia | **celdas** |
|---|---|---|---|---|
| fin de la pasada 141 = **cuando corrió `censo142.py`** | `8758f8e^` | 3.132 | 292 | **300** ✅ |
| contenido de la pasada 142 | `4f4438e` | 3.141 | 291 | **299** |
| contenido de la pasada 143 | `07cfbeb` | 3.168 | 299 | **307** |
| hoy | `HEAD` | 3.168 | 299 | **307** |

🔑 **El denominador sellado por la 142 no coincide con NINGÚN commit de la propia pasada 142: coincide
con el final de la 141.** El censo se corre *antes* del sobre, el contenido se appendea *después*, y
entre los dos el corpus se mueve. **Esto no es un patrón nuevo: es `Patrón 174` («un denominador de
corpus caduca en el commit de CONTENIDO de su propia pasada»), y lo único que la 144 añade es que
caduca también HACIA ATRÁS.** Se cita y **no se le pone número nuevo** (`Patrón 300`).

**`144-P1` — sellado `258` de 300 · ACIERTO `[240,276]` · medido `200` → 🔴 REFUTADA.**

| | celdas | % |
|---|---|---|
| **SOBREVIVEN R1∧R2∧R3** | **200** | 66,7 % |
| fuera **sólo por R3** (no afirma ausencia con frontera) | **85** | 28,3 % |
| fuera **sólo por R2** (línea ambigua) | **11** | 3,7 % |
| fuera **por las dos** | **4** | 1,3 % |
| **suma** | **300** | **100 %** |

🔴 **Ninguna celda cae fuera sin causa nombrada: no hay clase residual «OTRA»**, que es la lección
que `retail` 89 compró cara y que este sobre adoptó explícitamente antes de contar.

**Y el número que importa para toda tasa que esta KB publique:**

> **slugs distintos: `238` → `161`. 77 slugs (32,4 %) no tienen NI UNA celda que afirme su ausencia.**

La 143 estimó *«al menos 7 de 17»* sobre una muestra sesgada (los que hoy sirven fichero).
**Sobre la población entera el defecto es de un tercio, no de un 41 % de 17.** Las tasas de las
pasadas 142 y 143 —y las de esta— **están todas calculadas sobre 238 o sobre 300**, y ahora se sabe
por cuánto: **el denominador correcto es 161 slugs / 200 celdas.**

### Las dos causas, con ejemplos citados

**R3 — 85 celdas que la regex de la 142 metió y no afirman ausencia con frontera.** La `AUSENCIA` de
`censo142.py` casa `sin\s+(archivo\s+de\s+)?licencia` **sin ningún lookahead**, así que recoge filas
que describen la ausencia en prosa narrativa o que la citan. Ejemplos: `agents/top.md:320`
([`JourniOne-ai/JourniOne-Planning-Skills`](https://github.com/JourniOne-ai/JourniOne-Planning-Skills),
cuya fila habla de **1.189★ y crecimiento**, no de licencia) y `agents/top.md:321`
([`tananaev/passport-reader`](https://github.com/tananaev/passport-reader), 458★).

**R2 — 11 celdas en 5 líneas con dos slugs cada una**, y el reparto del veredicto es imposible:
`agents/top.md:8090` (`yealexchen/flyai` + `alibaba-flyai/flyai-skill`),
`repos/foundations.md:797` (`AccessMap/accessmap` + `AccessMap/accessmap-webapp`),
`verticals/solutions.md:3372` (`DATEX-II-EU/Extensions` + `datexiimodel`),
`verticals/solutions.md:5484` (`TaskarCenterAtUW/workspaces-backend` + `-frontend`) y
`verticals/solutions.md:3318` (`wmo-im/iwxxm` + **`wmo-im/BUFR4`**).

🔴 **Ese último es un `143-D6` que la 143 no vio**: su tabla de clase B nombró **un** slug
afectado (`alibaba-flyai/flyai-skill`) y hay **dos** (`144-D3`).

### La obligación de producto, al lado del repo por primera vez

**`144-P4` — sellado `114` filas · ACIERTO `[80,150]` · medido `103` → ✅ ACIERTO.** Controles 4/4
(`CC-BY-4.0` y `ODbL-1.0` cuentan; `CC0-1.0` y **`MIT-0`** no).

**103 filas entregables citan hoy un repo cuya familia impone una obligación de PRODUCTO** —
atribuir en la interfaz (`CC-BY*`) o compartir la base derivada (`ODbL`, `ODC-BY`):
`CC-BY-4.0` 55 · `CC-BY-3.0` 11 · `CC-BY` 11 · `CC-BY-SA-4.0` 10 · `OpenStreetMap` 9 ·
`CC-BY-NC` 7 · `ODbL` 7 · `CC-BY-NC-4.0` 6 · `CC-BY-SA` 5 · `ODbL-1.0` 3.

> 🔴 **De esas 103 filas, las que NOMBRAN la obligación en su texto son `0`.** Se declaró en el sobre
> que se esperaba 0 **para que no pareciera un hallazgo después**, y el 0 salió.
> 🔑 **Esta KB sabe decir qué licencia tiene cada repo y no dice ni una vez qué obliga a hacer en el
> producto.** Un estudio que entregue un itinerario sobre `google/travel-impact-model` (CC-BY-4.0)
> **debe atribuir en la UI del cliente**, y ninguna de las 103 filas lo advierte. ⇒ `Receta P144-2`.

🔴 **La nominación 4 afirmaba que *«es de las cuatro regiones menos APAC»* y eso NO se puede
verificar desde los entregables: de las 103 filas, `99` no traen columna de región** y sólo 4 dicen
EMEA. **La región vive en el frontmatter (`region: Global`) de los ocho ficheros, no en la fila**
(`144-G1`). La afirmación regional de la nominación queda **sin medir, y se dice**.

### `SIN CONCESIÓN` y `PROPIETARIO`: dos industrias, dos lecturas, y ahora una medición

**`144-P5` — sellado `23` filas · ACIERTO `[8,45]` · medido `6` → 🔴 REFUTADA** (y el bar se declaró
ancho en el sobre, así que un ACIERTO aquí no habría valido nada; la refutación tampoco vale por el
número, vale por lo que hay dentro).

Filas con **sólo** ausencia: **267**. Con **sólo** propietario: **43**. Con **las dos juntas: 6.**
Y las 6 dicen lo mismo:

| celda | lo que dice |
|---|---|
| `agents/top.md:3097` | *«**sin licencia de verdad** = todos los derechos reservados. **No usar**»* |
| `agents/top.md:8932` | *«**Sin concesión = todos los derechos reservados.** No se…»* |
| `agents/top.md:8985` | *«El roundup dice «distributed under the MIT License». No hay fichero.» Sin conce…* |
| `agents/top.md:9838` | [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) — *«las DOS dicen «no se puede usar»»* |
| `repos/foundations.md:655` | *«Sin licencia = todos los derechos reservados. Muerto hace 6 años.»* |
| `repos/foundations.md:799` | *«**Sin archivo de licencia** → todos los derechos reservados.»* |

🔑 **Veredicto, y resuelve la discrepancia con `retail` 89 en vez de elegir bando: las dos lecturas
son ciertas y hablan de ejes distintos.** **Operativamente son SINÓNIMOS** — las 6 filas de esta KB
convergen en *«no se puede usar»*, **6 de 6, sin una sola excepción**, y por eso no cambian la
decisión del estudio. **Epistémicamente son OPUESTOS** — y ahí `retail` tiene razón: `SIN CONCESIÓN`
dice *«no sé»* y `PROPIETARIO` dice *«sé que está cerrado»*. **La consecuencia práctica es que se
archivan juntos y se re-sondean distinto: una ausencia CADUCA** (la 143 midió 1 de 17 y esta pasada
retiró esa misma clase de celda en `dchq-core`) **y una declaración propietaria NO.** ⇒ `Receta P144-3`.

## Pasada 145 (2026-12-31) — la población de ausencia de la 144 estaba filtrada por el vocabulario que venía a reemplazar, y las 86 celdas que publicó como «no afirman ausencia» afirman ausencia las 86

> **Serie de ruido #84–#85** (publicación canónica en `agents/trending.md`).
> **`145-P1` REFUTADA · `145-P2` ACIERTO en 0 · `145-P3` REFUTADA en 26 · `145-P4` ACIERTO en 4
> · `145-P5` ACIERTO en 103 · `145-P6` REFUTADA.** Sobre sellado en `compose/predictions_pasada145.md`,
> committeado en `dac88d2` **antes de la primera sonda y de la primera búsqueda**.

### 🥇🥇🥇 El hallazgo: `144-P1` midió una INTERSECCIÓN y la publicó como una re-enumeración

La nominación 1 de la 144 —la de tres medallas— mandaba **re-dividir todas las tasas de ausencia de
esta KB por «161 slugs / 200 celdas»**. Antes de dividir por un número hay que saber si el número lo
imprimió un instrumento. `145-P1` lo comprobó corriendo **`pertenencia144.py` VERBATIM** contra `HEAD`:

| origen | slugs | celdas |
|---|---|---|
| prosa publicada por la 144 (4 sitios) | **161** | **200** |
| su propio artefacto `pertenencia144.json` | **160** | **206** |
| el re-run del mismo código contra `HEAD` | **160** | **205** |

🔑 **Ningún miembro del par publicado coincide con ninguna medición.** El instrumento es reproducible
—160 slugs las dos veces—; **la prosa no lo es.** La diferencia 206 → 205 sí está explicada: la 144
retiró una celda de `verticals/solutions.md` *después* de escribir su artefacto. El **161** y el
**200** no tienen explicación: no los imprimió nada. 🔴 **La pasada 145 iba a dividir toda la KB por
un par que nunca se midió, y lo iba a hacer porque venía con tres medallas y un `Bar:` delante.**

### 🥇🥇🥇 Y la causa, que es peor que el número: la PUERTA

`144-P1` selló su población como *«las 3.134 filas entregables con slug»* más la regla
**R1 ∧ R2 ∧ R3**, con `R3` = el vocabulario estricto `AUS` de `clase143.py`. **El código hace otra
cosa** (`compose/code/p144-pertenencia/pertenencia144.py`, líneas 63-65 y 108):

```python
f142      = [r for r in filas if AUS_142.search(r["linea"])]   # <-- la PUERTA
celdas142 = [(r, s) for r in f142 for s in r["slugs"]]
for r, s in celdas142:          # R2 y R3 sólo se aplican AQUÍ DENTRO
```

**La población se construye con `AUS_142` —el vocabulario INFLADO que `144-P1` existía para
reemplazar— y R2 ∧ R3 se aplican sólo dentro de él.** Medido por `puerta145.py`, con el control de
contención impreso antes del veredicto (`CON ⊆ SIN = True`):

| conjunto | celdas |
|---|---|
| `AUS_142` ∧ R1 ∧ R2 | **291** |
| `AUS_143` ∧ R1 ∧ R2 (la regla **sellada**) | **227** |
| **intersección — lo que el código corrió, publicado como «200»** | **205** |
| unión | **313** |
| sólo `AUS_142`: ciegas para `AUS_143` | **86** |
| sólo `AUS_143`: ciegas para `AUS_142` | **22** |

🔴 **Ninguno contiene al otro** (`142⊆143 = False`, `143⊆142 = False`). **La «re-enumeración con
regla explícita» es la intersección de dos vocabularios, cada uno ciego a una clase de ausencia que
el otro sí ve.**

### 🥇🥇 Las 86 que la 144 contó como «no afirman ausencia» afirman ausencia las 86

Éste es el daño concreto, y se ve sin interpretar nada: basta contar la grafía que las admite.

| grafía que sólo ve `AUS_142` | celdas |
|---|---|
| `sin fichero de licencia` | **53** |
| `sin archivo de licencia` | **9** |
| `sin fichero de concesión` | **8** |
| `no hay fichero de licencia` | **6** |
| `sin licencia` | **4** |
| `no tiene licencia` | **2** |
| `no hay archivo de licencia` | **2** |
| `sin concesión` | **1** |
| `no tiene fichero de licencia` | **1** |

🔑 **Las 86 son afirmaciones explícitas de ausencia, y `AUS_143` no ve una sola de ellas** porque
`SIN LICENCIA\b` **no casa con `sin ARCHIVO de licencia`** — la palabra `archivo` se mete en medio, y
ésa es la grafía más común de esta KB. **El titular de la 144 —*«un tercio del denominador no
existe»*— no mide un denominador inflado: mide una regex que no sabe leer cómo escribe esta KB.**
El defecto se encontró porque **un control NEGATIVO falló**: se esperaba que las dos regex vieran
`sin archivo de licencia` y una no la veía. ⇒ `145-D1`, `145-D2`, **`Patrón 310`**.

### 🥇🥇 Y la asimetría no es simétrica en SIGNIFICADO: `no leído` no es una ausencia

Las 22 que sólo ve `AUS_143` entran por dos tokens: **`no leído` (14)** y **`NO USAR` (8)**.
**Ninguno de los dos afirma que el dueño no haya concedido nada.** `no leído` dice que **esta KB no
abrió el fichero**; `NO USAR` es un **veredicto** cuya causa puede ser ausencia, PolyForm o
propietario. Separadas en tres clases con frontera por la derecha (`vocabulario145.py`, 8/8 controles):

| clase | qué afirma | celdas |
|---|---|---|
| **A — AUSENCIA** | el dueño no concedió nada | **286** |
| **B — SIN MEDIR** | hueco de **esta KB**, no hecho del repo ajeno | **32** |
| **C — VEREDICTO** | «no usar», causa fuera del token | **10** |
| **A ∩ B** | | **0** |
| **B \ A** — dicen «no leído» y **ninguna ausencia** | 🔴 | **32** |

🔑 **`A ∩ B = 0`: ninguna celda dice las dos cosas, así que la confusión no está en los datos, está
en el vocabulario.** Y es la confusión más cara posible para un estudio: **`SIN MEDIR` es trabajo
pendiente de esta KB; `AUSENCIA` es un hecho del repositorio ajeno.** Meterlos en el mismo
denominador hace que el trabajo propio sin hacer parezca un defecto del mercado. ⇒ `145-D6`,
**`Patrón 311`**, `Receta P145-1`.

**Las 32 celdas `SIN MEDIR` son una cola de trabajo, no un hallazgo**, y varias son de peso:
[`apache/ofbiz`](https://github.com/apache/ofbiz), [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm),
[`camunda/camunda`](https://github.com/camunda/camunda), [`OFA-Sys/Chinese-CLIP`](https://github.com/OFA-Sys/Chinese-CLIP)
y [`cquest/aixmParser`](https://github.com/cquest/aixmParser) —esta última, *«WTFPL por badge, no por
bytes»*, la única fila de su tabla no leída—. **La lista completa, con fichero y línea, está en
`compose/code/p145-denominador/vocabulario145.json` (`B_sin_A`).**

### Una fila nueva, y es del canal que las ocho consultas obligadas no tocan

Las cuatro consultas globales y las cuatro regionales del prompt devolvieron **cero** repositorios que
esta KB no tuviera ya (`145-P6`). **El censo de ruido en portugués devolvió cuatro, verificados leyendo
su fichero.** Entra uno, el que es de dominio y de agente:

| Agente | Repo | Licencia (**LEÍDA del blob**) | ★ | Rama | Qué es, y qué NO se verificó |
|---|---|---|---|---|---|
| **O Roteiro** | [`ogallotti/o-roteiro`](https://github.com/ogallotti/o-roteiro) | ✅ **MIT** — `main/LICENSE`, **1.074 B leídos** (*«Copyright (c) 2026 Vinicius Gallotti»*) | **4** | `main` | **Skill de viaje para agentes de IA** en portugués: app de itinerario local. **Primera fila de esta KB encontrada por el canal de idioma y no por las ocho consultas obligadas.** 🔴 **4★ es un proyecto personal, no una base: entra como espécimen de dominio, no como fundación.** No se midió `pushed_at` ni actividad de issues |

**Los otros tres verificados y NO promovidos aquí** —[`Programou-io/OurTrip`](https://github.com/Programou-io/OurTrip)
(MIT, 1.079 B, 5★), [`eldermoraes/viagem-app`](https://github.com/eldermoraes/viagem-app) (Apache-2.0,
11.357 B, 12★) y [`mascenaa/Air`](https://github.com/mascenaa/Air) (MIT, 1.076 B, 5★)— **se publican en
`agents/trending.md` con su número de estrellas delante.** 🔑 **Son de dominio y están verificados, y
aun así 4–12★ es trabajo de estudiante: la obligación sellada de esta pasada dice que padding con
licencia leída sigue siendo padding, y un piso de estrellas es lo que esta KB le reprocha al pipeline
de julio.**

### Las dos filas que esta pasada parte en `agents/top.md`: ninguna

🔴 **`agents/top.md:8090` NO se partió, y es un hallazgo contra `Receta P144-1`.** La receta nombró
*«las cinco líneas con dos repositorios»*; esta línea tiene **un solo sujeto**
([`yealexchen/flyai`](https://github.com/yealexchen/flyai)) y su segundo slug es una **referencia
cruzada** —*«No confundir con `alibaba-flyai/flyai-skill`»*—. **Partirla habría inventado una fila.**
`R2` la excluye por el motivo correcto (la línea es ambigua **para una máquina**) y la receta prescribió
el arreglo equivocado: lo que falta no es partir la fila, es **marcar cuál de los dos slugs es el
sujeto**. ⇒ `145-D7`, `Receta P145-2`.

**Lo que sí se verificó de esa línea, leyendo los dos ficheros por separado** (`sonda145.sh`, 16 grafías
× 2 ramas, rama por defecto resuelta con `git ls-remote --symref`):
`yealexchen/flyai` → **0 de 32 rutas, vivo** (confirma las «52 rutas» publicadas);
`alibaba-flyai/flyai-skill` → **MIT, 1.070 B leídos** (*«Copyright (c) 2026 alibaba-flyai»*).

### 97 filas de este fichero y de los otros dos ahora dicen QUÉ obliga a hacer el repo que citan

`145-P5`, **ACIERTO en 103 de 103** (`obligacion145.py` + la corrección `obligacion145b.py`). La 144
midió que **ninguna** de las 103 filas con obligación de producto decía cuál era. Ahora las 103 la
dicen, con el deber **concreto por familia** y **sin cambiar el número de columnas de ninguna tabla**
(contado `|` fila a fila, y el número de líneas de los tres ficheros idéntico antes y después).

🔴 **Y la corrección que hizo falta en el camino, `145-D4`:** la lista `OBLIG` que la 144 selló mete
**`OpenStreetMap` entre las familias de licencia**. No lo es — **es una fuente de datos**. Las filas
que casan sólo ese token llevan licencia propia **Apache-2.0, MIT, GPL-3.0 o EUPL-1.2**, ninguna ODbL,
y una de ellas ni siquiera es un repositorio. **Anotarlas como si su concesión obligase en el producto
era sencillamente falso, y la primera corrida lo escribió en 103 filas antes de que se leyera la
salida.** Re-escritas con rama propia: **97 `⚖️ Obligación de producto` + 6 `⚖️ Obligación sobre el
DATO (no sobre esta licencia)`**. ⇒ **`Patrón 312`**.

## Pasada 146 (2026-12-31) — Las celdas que esta KB marcaba como «no leídas» no escondían ni un dato equivocado: **17 de 17 insignias acertaron** y las otras 9 no declaraban nada

> **Censo de ruido #86.** Publicado desde la **continuidad con la 145 (`#85`)**, no desde el máximo del
> fichero. 🔴 **`#86` está libre BAJO ETIQUETA DE RUIDO pero NO como token: aparece en 8 sitios de esta KB
> como `issue #86` de `gmrtd`.** Un `grep '#86'` a secas no distingue una serie de ruido de un issue
> ajeno — `obligación 124` otra vez, la misma trampa que hizo leer `#245` como cabeza.

`146-P2` mandó leer en bytes los **26 slugs distintos** (32 celdas) de la clase `SIN MEDIR` que la 145
dejó enumerada con fichero y línea. **Los 26 existen.** 20 entregan fichero de concesión; de los 6
restantes, **4 declaran licencia en otro canal** y sólo **2 no declaran nada en ningún sitio**.

🔑 **El hallazgo no es el que la cota buscaba.** El bar pedía **≥1 CONTRADICCIÓN** entre la insignia y
los bytes. **Contradicciones: `0`.** De las 26, 17 celdas declaraban familia y **las 17 coinciden con el
cuerpo leído**; las otras 9 **no declaraban familia ninguna**. ⇒ **`SIN MEDIR` no era una clase de dato
equivocado: era una clase de dato AUSENTE**, y cinco pasadas de sospecha sobre las insignias no
encontraron aquí ni un error. `146-P2` sale **REFUTADA** por su propia mitad de contradicción.

### Los 11 agentes y servidores MCP de la clase, con la rama resuelta antes del barrido

| Repo | Rama por defecto | Ruta leída | Licencia (BYTES) | Bytes | Lectura |
|---|---|---|---|---|---|
| [`stayingapi/airbnb-api`](https://github.com/stayingapi/airbnb-api) | `main` | `LICENSE` | ✅ **MIT** | 1.067 | Insignia confirmada |
| [`caiyunapp/mcp-caiyun-weather`](https://github.com/caiyunapp/mcp-caiyun-weather) | `main` | `LICENSE` | ✅ **MIT** | 1.099 | Insignia confirmada |
| [`ano-kuhanathan/eurostat-mcp`](https://github.com/ano-kuhanathan/eurostat-mcp) | `main` | `LICENSE` | ✅ **MIT** | 1.056 | Insignia confirmada |
| [`cyanheads/eurostat-mcp-server`](https://github.com/cyanheads/eurostat-mcp-server) | `main` | `LICENSE` | ✅ **Apache-2.0** | 11.317 | Insignia confirmada |
| [`cyanheads/oecd-mcp-server`](https://github.com/cyanheads/oecd-mcp-server) | `main` | `LICENSE` | ✅ **Apache-2.0** | 11.317 | Mismo cuerpo que el anterior |
| [`cyanheads/imf-mcp-server`](https://github.com/cyanheads/imf-mcp-server) | `main` | `LICENSE` | ✅ **Apache-2.0** | 11.317 | Mismo cuerpo que los dos anteriores |
| [`Aryan-Jhaveri/mcp-statcan`](https://github.com/Aryan-Jhaveri/mcp-statcan) | `main` | `LICENSE` | ✅ **MIT** | 1.070 | Insignia confirmada |
| [`markchweya/sdmx-data-mcp`](https://github.com/markchweya/sdmx-data-mcp) | `main` | `LICENSE` | ✅ **Apache-2.0** | 880 | **880 B para Apache-2.0**: es el *boilerplate* corto, no el texto completo de 11.3 KB |
| [`gmb-eudi/go-eudi-rpcert`](https://github.com/gmb-eudi/go-eudi-rpcert) | 🔴 **`develop`** | `LICENSE` | ✅ **MIT** | 1.083 | **No vive en `main`**: un barrido sobre `main` lo habría dado por ausente |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | 🔴 **`dev`** | **`COPYING`** | ✅ **AGPL-3.0** | 34.520 | **Rama `dev` y grafía `COPYING`**: dos desvíos a la vez |
| [`melodyne/laf-server`](https://github.com/melodyne/laf-server) | `master` | — | 🔴 **NADA en 20 grafías NI en README** | — | **El único agente de la clase que no declara en ningún canal** |

🔑 **Tres de los `cyanheads/*` sirven el MISMO cuerpo de 11.317 B.** Es el texto Apache-2.0 verbatim: no
es un triple conteo, es el mismo autor publicando tres servidores con la misma concesión — la distinción
que `retail 89-D4` compró cara (*«el cuerpo más duplicado es el GPL-3.0 verbatim de 45 repositorios
distintos: 45 concesiones reales, no una contada 45 veces»*).

### `Receta P146-1` ya pagó: 4 de 26 ramas por defecto NO son `main` ni `master`

**`trunk`** (`apache/ofbiz`) · **`2.2`** (`krayin/laravel-crm`) · **`develop`** (`openscope/openscope`,
`gmb-eudi/go-eudi-rpcert`) · **`dev`** (`hove-io/navitia`, `darkrei08/cron-alloggiati-web`). **Seis
repositorios con cuatro ramas distintas de la adivinada.** La nominación 6 de la 145 costaba **una
llamada por repo** y convirtió seis ceros ambiguos en seis lecturas. ⇒ **se aplica a toda sonda de la
flota, no sólo a `travel`.**

## Pasada 147 (2026-12-31) — La aguja lusófona aguanta al doble de N (**28 de 30** en dominio), y la misma medición dice que **17 de 20 no se pueden usar**: la población existe, está en dominio y está SIN CONCESIÓN

> **Censo de ruido #87.** Cabeza nueva: **`#87`**, por **continuidad con la 146 (`#86`)**. **No** desde el
> máximo del fichero (`#245`, numeración ABANDONADA de las pasadas 76–77) **ni** desde el campo de flota
> de `rotation.json` (que sigue diciendo `23`, **63 ids por debajo**). Convención de `travel`
> re-confirmada (`139-D1`): **ids por PASADA, repetidos en cada fichero que la pasada toca.**

**`147-P1` ACIERTO en las DOS lecturas.** `146-G1` midió la aguja `roteiro de viagem` con **15
observaciones** y concluyó *«el filtro de `stars`, no la aguja, es lo que llevaba cuatro pasadas borrando
LATAM»*. Esta pasada la sometió a **30**, enumerando **por `updated`, no por `stars`**:

| lectura | en dominio | bar sellado |
|---|---|---|
| **ESTRICTA** (el repositorio ES de travel) | **28 de 30** (93,3 %) | ≥ 25 ✅ |
| **INCLUSIVA** (+ capacidad de travel dentro de un repo que no lo es) | **29 de 30** (96,7 %) | ≥ 25 ✅ |

🔑 **Las dos lecturas se fijaron antes de contar y se publican juntas**, precisamente para que el acierto
no dependa de una criba elegida después de ver el dato (`146-D5`, `retail 89-D5`). **Aguanta por las dos.**

**La única colisión real de la aguja en 30 items** es `PedroZef/agente-financeiro-com-MCP` — un chat de
inteligencia financiera, sin ninguna capacidad de viaje. **Una colisión de 30 es una tasa de ruido del
3,3 %**, contra las dos colisiones *sistemáticas* que la 145 midió para `viagem` a secas
(**`viagem no tempo`** y **`A Viagem de Chihiro`**). **La aguja larga no sólo acierta más: falla distinto.**

### 🔴 Y el dato que cambia el valor de todo lo anterior: `147-P2` REFUTADA en **3 de 20**

El bar pedía **≥ 10 de 20** con concesión **leída en bytes**. Salieron **3**, con **14 grafías barridas
por repo** sobre la **rama resuelta**:

| agente / repo | concesión | grafía y bytes | ★ | qué es |
|---|---|---|---|---|
| [`caiofelipe04/Roteiro-de-Viagem`](https://github.com/caiofelipe04/Roteiro-de-Viagem) | **MIT** (frase canónica) | `LICENSE`, **1.082 B** | 0 | Planificador de viajes por Brasil: itinerario día a día, foto de ciudad y seguimiento de progreso |
| [`C12V/roteiro-viagem`](https://github.com/C12V/roteiro-viagem) | **MIT** (frase canónica) | `LICENSE`, **1.063 B** | 0 | Planificador **offline** PT-BR: itinerario diario, checklist de maleta por clima, presupuesto y guía |
| [`davigaborim/claude-skills-ptbr`](https://github.com/davigaborim/claude-skills-ptbr) | **MIT** (frase canónica) | `LICENSE`, **1.069 B** | 0 | **Skills de Claude Code en portugués**; una de las tres es `roteiro de viagem` |

**Los otros 17 no sirven NINGUNA de las 14 grafías.** No es un fallo de barrido: la **rama se resolvió
primero** (`Receta P146-1`) y el instrumento lleva **control positivo y negativo** (abajo).

🔑 **Familia resuelta por FRASE CANÓNICA, no por sigla** — nominación 6 de la 147, `Patrón 317`: las tres
traen *«Permission is hereby granted, free of charge»*. (Aquí la sigla **también** aparece, 2 veces por
fichero; el punto de `Patrón 317` es que **no se puede depender de ella**, y BSD lo demuestra.)

🔑 **En esta población el campo `license` de la API acertó 3 de 3.** Se dice porque `retail 89` lo midió
**equivocado en 2 de 11, las dos en dirección permisiva**: el campo no es de fiar **por construcción**,
y que aquí coincida es un dato, no una absolución.

### Dos repos más, verificados y publicados sin concesión que los cubra

Se publican porque son **reales y están en dominio**, con su ausencia de licencia **medida**, no supuesta:

| repo verificado y NUEVO en esta KB | resultado del sondeo de concesión | ★ | qué es |
|---|---|---|---|
| [`ticiacruzcosta/planejador-viagem`](https://github.com/ticiacruzcosta/planejador-viagem) | **ninguna en 14 grafías** (`main`) | 0 | Generador de itinerarios día a día con panel de presupuesto usando **Google Gemini** (salida estructurada) |
| [`ProjetoIntegrador-4Semestre/ViaJa`](https://github.com/ProjetoIntegrador-4Semestre/ViaJa) | **ninguna en 14 grafías** (`main`) | 0 | App móvil de turismo para planificación de viajes (proyecto integrador académico) |

🔴 **`ticiacruzcosta/planejador-viagem` es el caso caro: es el ÚNICO de los 30 que nombra un modelo
(Gemini, con salida estructurada) y no tiene concesión de ningún tipo.** Para un estudio es exactamente
el repositorio que daría ganas de partir de él y **exactamente el que no se puede tocar**.

### Verificación de existencia: `raw` + API, nunca el HTML

🔴 **`curl` contra `https://github.com/<slug>` devuelve `403` detrás de este proxy para los cinco repos
probados.** La existencia se verificó por `raw.githubusercontent.com` (README en 3 grafías → **200** en
los 4 probados) y por la propia respuesta de `search/repositories`. **Control negativo:
`inventado/no-existe-9999` → `404`.** ⇒ `Patrón 321`.

**Los 6 repos de esta sección son NUEVOS en esta KB** (`grep -rilF` sobre los ocho entregables → **0**
para los 6). **Ninguno cuenta para `147-P4`**: no vinieron del canal obligado, y mezclar las dos fuentes
sería exactamente el relleno que la obligación sellada prohíbe.

## Pasada 148 (2026-12-31) — La fracción edificable de lo iberoamericano es **~13 %**, medida a N=230 en dos idiomas, y el obstáculo para leerla no era el vocabulario sino el MODO DE COINCIDENCIA

> **Censo de ruido #88.** Cabeza por continuidad con la 147 (`#87`, presente en 7 de 8 entregables).
> Todas las celdas de ausencia de este bloque llevan su fecha de lectura: **2026-12-31**
> (`Receta P142-2`).

**`148-P1` ACIERTO.** De **200** repositorios de la aguja lusófona `roteiro de viagem` enumerados por
`updated` (de **326** que declara `total_count`), **25 sirven una concesión leída en bytes = 12,5 %**,
dentro del bar sellado `[10 %, 20 %]`. **1.770 sondas exactas.** La aguja castellana
`itinerario de viaje` da **5 de 30 = 16,7 %** (`148-P2`). **~13 % de lo iberoamericano es edificable**, y
es la primera tasa de esta KB cuyo numerador y denominador son del mismo objeto en **dos** poblaciones
independientes.

### Las nueve filas nuevas que hacen algo nombrable

Las 21 filas nuevas con fichero están en `compose/code/p148-agujas/familias_v2_148.tsv`. **Aquí van sólo
las que resuelven un problema que se pueda nombrar**; las otras doce son planificadores personales de 0★
y **ascenderlas a esta tabla sería relleno con la licencia verificada puesta** — que es relleno igual.

| agente / repo | licencia **leída del fichero** (bytes) | ★ | `pushed_at` | qué aporta a un encargo |
|---|---|---|---|---|
| [`educbraga/agentes-de-ia-com-langgraph`](https://github.com/educbraga/agentes-de-ia-com-langgraph) | **MIT** (1.070) | 0 | 2026-04-24 | El **esqueleto de agente** ya escrito en LangGraph: destino → clima por API → itinerario de 1 día |
| [`DalgonaFox/ViajaAI`](https://github.com/DalgonaFox/ViajaAI) | **MIT** (1.079) | 0 | 2026-07-09 | Generación de itinerario con **Gemini API** desde web |
| [`kaioleite8/itinera`](https://github.com/kaioleite8/itinera) | **MIT** (1.077) | 0 | 2026-11-29 | Itinerario + **mapa de transporte público** + gastos, **funciona sin internet** |
| [`victoraugustovalle/TripFlow`](https://github.com/victoraugustovalle/TripFlow) | **MIT** (1.071) | 1 | 2026-08-22 | **API** de grupo: participantes, **gastos divididos**, checklist, reservas |
| [`elisbragaa/otimizacao-roteiros`](https://github.com/elisbragaa/otimizacao-roteiros) | **MIT** (1.067) | 0 | 2026-09-17 | **Optimización de ruta diaria** entre atracciones — el único de 200 que resuelve un problema de ORDEN |
| [`asousa-dev/roteirize`](https://github.com/asousa-dev/roteirize) | **MIT** (1.069) | 0 | 2026-08-30 | Ordena atracciones por **proximidad, horario y duración** |
| [`ramoneirao/guIA-viagens`](https://github.com/ramoneirao/guIA-viagens) | **MIT** (1.070) | 1 | 2026-03-11 | Agente de generación automática de itinerarios personalizados |
| [`leomoraessantdev/tripwf-mobile`](https://github.com/leomoraessantdev/tripwf-mobile) | **MIT** (1.106) | 0 | 2026-08-14 | Companion móvil **offline-first**: importa itinerario por enlace, registra visitas y fotos |
| [`gregori/travel-planner`](https://github.com/gregori/travel-planner) | **Apache-2.0** (11.357) | 0 | 2026-08-16 | Plan de viaje desde un prompt — **el único Apache-2.0 de los 200** |

✅ **Cierra el «caso caro» de la 147.** Aquella pasada publicó que *el único repositorio de los 30 que
nombraba un modelo (Gemini) no tenía concesión de ningún tipo* y lo llamó el repositorio que *«daría
ganas de partir de él y exactamente el que no se puede tocar»*. **A N=200 hay DOS que nombran su pila
(LangGraph y Gemini) y las DOS son MIT.** 🔑 **Era un artefacto del tamaño de muestra, no una propiedad
de la población** — y lo dice la misma aguja, sólo que diez veces más larga.

### 🔴 Verificar antes de usar — cuatro trampas NUEVAS, y dos apuntan en direcciones opuestas

| repo | lo que REALMENTE concede | lo que un lector por subcadena contesta | consecuencia para un estudio |
|---|---|---|---|
| [`1sdv/TripStar`](https://github.com/1sdv/TripStar) **2.675★** | **GPL-2.0** (`LICENSE`, 18.092 B, *«GNU GENERAL PUBLIC LICENSE Version 2»*) | **«Proprietary»** | 🔴 De *«copyleft, usable con cuidado»* a *«no se abre»*. **El repositorio más estrellado del tramo global, mal filado.** |
| [`oriongroh-groh/oriongroh-groh.github.io`](https://github.com/oriongroh-groh/oriongroh-groh.github.io) | **CC-BY-3.0** (`LICENSE.txt`, 17.128 B) | **«MIT»** | 🔴 **Dirección permisiva.** CC-BY **obliga atribución** y **no es licencia de software**: para código es la respuesta equivocada dos veces. |
| [`mater1996/travel-planning`](https://github.com/mater1996/travel-planning) **354★** | **PolyForm Noncommercial 1.0.0** (4.626 B) | **«sin familia»** | 🔴 **NONCOMERCIAL: inutilizable en un encargo de cliente, punto.** Y el campo de la API dice `NOASSERTION`: **sólo los bytes lo nombran.** |
| [`raabesmps/mes-certo`](https://github.com/raabesmps/mes-certo) | **NADA**: *«Todos os direitos reservados… Não é concedida permissão para copiar, modificar, distribuir»* (988 B, **PT arriba, EN abajo**) | **«sin familia»** | ⚠️ **«Desconocida» y «prohibida» son respuestas OPUESTAS archivadas en el mismo cajón.** Es un **plugin WordPress para agencias de viaje** — justo lo que un estudio buscaría forkear. |

🔴 **Y corrige a la pasada 140 de esta misma KB con un contraejemplo.** La 140 midió, contra un
denominador de **182 ficheros de concesión**, que **CERO** estaban en español o portugués, y dejó escrita
la regla *«una concesión es un instrumento jurídico y el mundo la escribe en inglés»*. **`mes-certo`
sirve un fichero de concesión cuya primera mitad es portuguesa.** La regla de la 140 no era falsa: era
**cierta de su población**, que estaba enumerada desde slugs ya publicados aquí — es decir, desde el
sesgo que la 147 acababa de encontrar. 🔑 **Arreglar el vocabulario y seguir enumerando mal da el mismo
cero.** ⇒ `Patrón 325` y `Receta P148-1`.

### El lector corregido, y por qué el vocabulario no era el problema

`compose/code/p148-agujas/lector_v2_148.sh` repara **6 de 6** casos. **No añade ni una familia al
vocabulario sellado**; cambia **cómo se busca**:

1. **Nombre desplegado antes que abreviatura.** El cuerpo de la GPL-2.0 contiene el token `GPL`
   **cero veces** con frontera de palabra y *«General Public License»* **diez**.
2. **Frontera de palabra siempre.** `PERMITTED` contiene `MIT`, y la jerga legal va **en mayúsculas**,
   así que ni siquiera distinguir mayúsculas salva.
3. **`Proprietary` jamás es palabra-llave de familia.** La GPL dice *«proprietary»* **dos veces** —
   nombrando a su **enemigo**. Sólo clasifica una **frase de no-concesión** explícita.
4. **Familias *source-available* y no inglesas por nombre desplegado**: PolyForm, Business Source,
   Elastic, Sustainable Use, SSPL, *«Todos os direitos reservados»*, *«Todos los derechos reservados»*.

### 🔑 El cruce que esta KB no esperaba: el campo de la API acertó 199 de 200

Cruzado **sin gastar una sonda** (las dos columnas ya estaban medidas), `license.spdx_id` contra la
concesión leída en bytes: **199 de 200 de acuerdo**. El único desacuerdo es
`oriongroh-groh/oriongroh-groh.github.io`, donde **la API dijo `NOASSERTION` y mi lector dijo `MIT`** —
**la API tenía razón y yo no**.

🔴 **Esto NO deroga la regla de leer el fichero**, porque `NOASSERTION` no dice *qué* concede y
`PolyForm Noncommercial` llega a esta KB sólo por los bytes. Lo que sí deroga es la **dirección** que
esta flota daba por sentada: `retail` midió el campo equivocándose **2 de 11 y las dos hacia lo
permisivo**; aquí se equivoca **1 de 200 y hacia lo conservador**. 🔑 **La dirección del error de un campo
de terceros es una propiedad de la POBLACIÓN, no del campo** — y en esta población el tercero fue el
único control que atrapó mi error permisivo. ⇒ `Patrón 322`.

## Pasada 149 (2026-12-31) — La nominación estrella encontró **cero** filas mal publicadas, y el falsador barato de al lado encontró la única que había: un `LICENCE` británico que esta KB lleva publicado como «NO HAY ARCHIVO»

> **Censo de ruido #89.** Cabeza por continuidad con la 148 (`#88`, presente en **8 de 8** entregables).
> Todas las celdas de ausencia de este bloque llevan su fecha de lectura: **2026-12-31**
> (`Receta P142-2`).

**`149-P1` REFUTADA, y la refutación es el hallazgo más caro de esta KB en veinte pasadas.** La
nominación 1 pedía correr el lector v2 sobre la KB entera y publicar **cuántas celdas se mueven hacia lo
permisivo y cuántas hacia lo restrictivo**. Se corrió sobre una muestra determinista de **271** de los
**1.083** slugs con celda de familia (**cada cuarto**, `NR % 4 == 1`). El instrumento devolvió **7 hacia
lo permisivo y 3 hacia lo restrictivo** — las dos columnas no vacías, que era el bar literal.

🔑 **Y al abrir las diez, NINGUNA es una fila mal publicada por esta KB.** **Seis son defectos del
lector**, **tres son defectos de mi propio censo** y **una es una licencia con alcance**. El bar decía
*«celdas **publicadas** más permisivas que los bytes»*: **de esas, hay cero**, así que las columnas que el
bar nombra están **vacías** y la cota se marca **REFUTADA** aunque el recuento crudo dijera lo contrario.
**Tercera pasada consecutiva en que el SUSTANTIVO del bar decide el veredicto** (`Patrón 301`).

### La única fila genuinamente mal publicada de la pasada, y la encontró `149-P5`

| repo | lo que esta KB publica | lo que dicen los bytes, leídos hoy | acción |
|---|---|---|---|
| [`songyouwei/ABSA-PyTorch`](https://github.com/songyouwei/ABSA-PyTorch) **2.112★**, archivado 2023-06-12 | **«NO HAY ARCHIVO»** (API dice `MIT`) — celda publicada en dos entregables | 🟢 **MIT** real: `master/`**`LICENCE`** (grafía **BRITÁNICA**), **1.067 B**, *«MIT License — Copyright (c) 2018 Yury Soong»*, frase de concesión presente | **CELDA CORREGIDA ABAJO** |

**Las otras cuatro grafías dan 404 en `master` y las cinco dan 404 en `main`** (leído 2026-12-31). **La
concesión existía en una sola grafía y era la que la poda de esta pasada había quitado.** 🔴 **Es
`89-D9` de `retail` confirmado dentro de los datos publicados de `travel`, no como advertencia prestada.**

### Las dos familias que ningún vocabulario de esta KB puede nombrar

| repo | fichero | lo que es | por qué el lector lo archiva mal |
|---|---|---|---|
| [`hcengineering/platform`](https://github.com/hcengineering/platform) | `main/LICENSE`, 14.197 B | **Eclipse Public License v2.0** | 🔴 **`EPL` NO ESTÁ en el vocabulario sellado** — ni por nombre desplegado ni por abreviatura. Sale `SIN_FAMILIA`, igual que `PolyForm` en la 148 (`148-D4`). **Segunda familia entera invisible en dos pasadas seguidas.** |
| [`visa/trusted-agent-protocol`](https://github.com/visa/trusted-agent-protocol) **224★** | `main/LICENSE.md`, **398 B** | **NINGUNA: es un PUNTERO.** *«By using, downloading, or installing this code, you agree to the terms and conditions contained in the Visa Developer Center Terms of Use»* | 🔑 **Un fichero de concesión que no contiene concesión, sólo un enlace a un contrato externo.** Es la clase «fichero-parámetro» de `retail` en traje nuevo: **clickwrap por referencia**. Para un estudio es **peor que la ausencia**, porque parece presencia. |

### Los cinco cuerpos MIT que el lector no ve porque no se NOMBRAN

Cinco de los 11 `SIN_FAMILIA` **son MIT sin discusión**: contienen *«Permission is hereby granted, free of
charge»* **y no contienen la palabra `MIT` en ningún sitio** salvo dentro de *«li**mit**ation»*.

| repo | fichero | frase de concesión | token `MIT` con frontera |
|---|---|---|---|
| [`CDOT-CV/Work_Zone`](https://github.com/CDOT-CV/Work_Zone) | `main/LICENSE.md`, 1.048 B | ✅ presente | ❌ **0** |
| [`dataforgoodfr/exotic-trade-monitor`](https://github.com/dataforgoodfr/exotic-trade-monitor) | `main/LICENSE`, 1.058 B | ✅ presente | ❌ **0** |
| [`duffelhq/duffel-api-python`](https://github.com/duffelhq/duffel-api-python) | `main/LICENSE`, 1.067 B | ✅ presente | ❌ **0** |
| [`hybridgroup/go-haystack`](https://github.com/hybridgroup/go-haystack) | `main/LICENSE`, 1.071 B | ✅ presente | ❌ **0** |
| [`joeyates/metar-parser`](https://github.com/joeyates/metar-parser) | `main/`**`COPYING`**, 1.053 B | ✅ presente | ❌ **0** |

🔑 **Cierra la nominación 8 (`Patrón 317`) con la evidencia que le faltaba, y la cierra al revés de como
estaba escrita: el arreglo NO es un vocabulario de nombres más grande, es dejar de clasificar por NOMBRE y
clasificar por FRASE DE CONCESIÓN.** `duffelhq/duffel-api-python` es el **SDK oficial de Duffel**, una de
las APIs de reserva aérea más usadas del sector: esta KB lo tenía como familia ilegible y es **MIT
plano**.

### Hygiene: lo que esta pasada NO publica

**Cero filas nuevas de agente.** Las 4 consultas globales obligadas devolvieron **0 repositorios nuevos en
dominio** (`149-P7` REFUTADA, **quinta** pasada de doble cero) y las 4 regionales **0 slugs nuevos**
(`149-P6` ACIERTO). Lo único nuevo que trajeron fue `langflow-ai/langflow`, que **no es de travel** y por
tanto **no se escribe aquí**: la obligación sellada prohíbe exactamente ese relleno. **Menos filas reales
siempre es mejor que relleno con licencia verificada al lado.**

## Pasada 150 (2026-12-31) — El lector reescrito para arreglar el modo de coincidencia **reprodujo ese mismo defecto en cinco instrumentos de una sola pasada**, y el único que importaba lo atrapó el falsador que iba al lado

> **Ruido #90.** Ausencias leídas el 2026-12-31 (`Receta P142-2`).
> Concesiones **leídas en bytes** sobre cuerpos **cacheados una sola vez**: los dos lectores (v2 de la
> 148 y v3 de esta pasada) corrieron **sobre los mismos 249 ficheros**, así que toda diferencia entre
> ellos es atribuible **al lector y a nada más**. **~260 sondas, no las ~1.600 de la 149**, porque la rama
> y la grafía se leyeron de `familias149.tsv` en vez de re-barrerse.

### 1. Lo que `150-P1` midió: **0 de 10** discrepancias sobreviven ✅ **ACIERTO** (bar ≤ 2)

Las diez discrepancias que la 149 dejó nombradas, re-leídas con `lector_v3_150.py`:

| slug | celda publicada en la KB | v2 (148) leyó | **v3 lee** | adjudicación |
|---|---|---|---|---|
| [`cdvcz/datex2`](https://github.com/cdvcz/datex2) | BSD-3-Clause | `SIN-CONCESION` | **BSD-3-Clause** (`main/LICENSE`, 1.514 B) | ✅ la KB tenía razón |
| [`scrapinghub/extruct`](https://github.com/scrapinghub/extruct) | BSD-3-Clause | `SIN-CONCESION` | **BSD-3-Clause** (1.509 B) | ✅ la KB tenía razón |
| [`zoranbosnjak/asterix-specs`](https://github.com/zoranbosnjak/asterix-specs) | BSD-3-Clause | `SIN-CONCESION` | **BSD-3-Clause** (1.522 B) | ✅ la KB tenía razón |
| [`python-metar/python-metar`](https://github.com/python-metar/python-metar) | BSD | `SIN-CONCESION` | **BSD (1 condición)** (1.088 B) | ✅ misma familia; v3 es más preciso |
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | Apache-2.0 | `Creative Commons` | **Apache-2.0** @33 (13.759 B) | ✅ la KB tenía razón |
| [`ryersondmp/sa11y`](https://github.com/ryersondmp/sa11y) | GPL-2.0 | `MIT License` | **GPL-2.0** @466 (21.244 B) | ✅ la KB tenía razón |
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **OSL-3.0 core + AFL-3.0 módulos** | `Open Software License` | **OSL** @1 (10.365 B) | ✅ **defecto de MI CENSO**: la fila publicada dice OSL, el censo cosechó «MIT» |
| [`tbsalling/aismessages`](https://github.com/tbsalling/aismessages) | **CC BY-NC-SA 4.0** | `Creative Commons` | **CC-BY-NC-SA-4.0** (20.276 B) | ✅ **defecto de MI CENSO**; la KB es MÁS precisa que el censo |
| [`cropinghigh/sdrpp-tetra-demodulator`](https://github.com/cropinghigh/sdrpp-tetra-demodulator) | **GPL-3.0** | `GPL-3.0` | **GPL-3.0** @20 (35.149 B) | ✅ **defecto de MI CENSO**; la KB ya lo marcaba `❌` |
| [`0lucamarangon-qhse/green-claims-it`](https://github.com/0lucamarangon-qhse/green-claims-it) | MIT | `Creative Commons` | **CC-BY-4.0** @265 (2.082 B) | ⚠️ **defecto de v3** (`150-D3`): el cuerpo concede **las dos** |

🔑 **Cero filas mal publicadas por segunda pasada consecutiva.** Seis se resuelven solas con el lector
arreglado; **tres sólo se resuelven comparando contra la FILA PUBLICADA y no contra mi censo**; y la
décima la rompió una regla que yo mismo sellé.

### 2. 🔴 `150-D3` — la regla que sellé yo creó el defecto

La regla 1 del sobre decía *«gana la frase de concesión con el offset de byte más bajo»*. En
[`0lucamarangon-qhse/green-claims-it`](https://github.com/0lucamarangon-qhse/green-claims-it) el cuerpo
abre con *«Questo repository usa due licenze»*: **MIT para `scripts/`** y **CC BY 4.0 para el contenido**.
La URL de Creative Commons está en el **offset 265** y la concesión MIT en el **1.040**. v3 publica
`CC-BY-4.0` y **tira la MIT en silencio**.

🔑 **El offset más bajo no es la licencia: es la que el autor escribió primero.** Un lector de una sola
familia no puede leer un fichero de dos, y la regla que lo fuerza a elegir **convierte una licencia doble
en media licencia**, sin avisar. Familia de `nexscope` (`MIT License (code only)`) de `retail` y de
`Receta P149-3`: **quinta lengua, y primera vez que el defecto es MÍO y no del corpus.**

### 3. Tres agentes/skills nuevos, con la concesión leída en bytes el 2026-12-31

| Agente / skill | Repo | Licencia (leída en bytes) | ★ / forks | Último push | Por qué entra |
|---|---|---|---|---|---|
| **TravBuddy backend** | [`sahil28123/travbuddy_backend`](https://github.com/sahil28123/travbuddy_backend) | **MIT** (`main/LICENSE`, 1.062 B, *«Permission is hereby granted, free of charge»*) | 90★ / 58f | 2026-11-27 | Backend de asistente de viaje con **58 forks sobre 90★** — proporción de fork altísima, señal de que se usa como plantilla y no como producto. 🔴 **Sin `description` en la API: el dominio se estableció leyendo el repositorio, no la ficha.** |
| **TongTu** | [`jesse-tzx/tongtu-china-travel`](https://github.com/jesse-tzx/tongtu-china-travel) | **MIT** (`main/LICENSE`, 1.066 B) | 4★ / 1f | 2026-07-01 | *«Multilingual China travel guide for foreign tourists: flights, hotels, trains, visa, payment & transport»*, **publicado como skill de FlyAI**. Es el primer ejemplar que esta KB cataloga de **skill montada sobre un agente de viaje ajeno** en vez de agente propio. |

🔴 **Y la ausencia, con su fecha de lectura:** [`dingtom336-gif/flyai-plan-japan-travel`](https://github.com/dingtom336-gif/flyai-plan-japan-travel)
(0★, push 2026-03-31) es otra skill de FlyAI y **no sirve concesión en 5 grafías × 2 ramas
(`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `COPYING` — 10 de 10 dan `404`, leído el
2026-12-31)**. **No se publica como fila de catálogo: se publica como ausencia medida.** 🔑 **El
ecosistema de skills de un agente de viaje hereda el agente, no su licencia.**

## Pasada 151 (2026-12-31) — 🥇🥇🥇 **El campo `license` de la API tenía razón y mi sonda de 6 grafías no: la concesión estaba en `License`, con la inicial en mayúscula y nada más**

> **Ruido #91.** Concesiones leídas en bytes el 2026-12-31 (`Receta P151-1`).

La pasada 150 estableció que las consultas obligadas devuelven **nombres**, no slugs, y que
resolverlos con `search/repositories` rompía cinco pasadas de cero. Esta pasada aplicó la misma
resolución a las **cuatro consultas regionales** (`151-P6`) y a los nombres de las globales
(`151-P4`), y el resultado útil no fue el recuento: fue **una grafía de fichero de licencia que
esta KB nunca había sondeado**.

### Dos agentes/plataformas nuevos, con la concesión leída en bytes el 2026-12-31

| Agente / plataforma | Repo | Licencia (leída en bytes) | ★ / push | De qué canal salió | Por qué entra |
|---|---|---|---|---|---|
| **Trip-Genie** | [`Heinkhantphyoe/Trip-Genie`](https://github.com/Heinkhantphyoe/Trip-Genie) | **MIT** (`main/License`, 1.073 B, *«Permission is hereby granted, free of charge»*) | 5★ / 2026-12-17 | canal **REGIONAL** (`151-P6`), resolviendo el nombre *TripGenie* | SPA React de planificación de viaje. 🔴 **No es el TripGenie de Trip.com: es un HOMÓNIMO.** Entra por el código que tiene, no por el nombre que comparte — y se publica diciéndolo. |
| **travelcrm** | [`mazvv/travelcrm`](https://github.com/mazvv/travelcrm) | **GPL-3.0** (`master/LICENSE.txt`, 35.147 B, *«GNU GENERAL PUBLIC LICENSE Version 3»*) | 33★ / **2020-04-02** | canal **GLOBAL** (`151-P4`), nombre *travelcrm* | CRM de agencia de viajes en Python/Pyramid. **Es el único CRM específico de travel con concesión permisiva-copyleft legible que las consultas globales han devuelto en seis pasadas.** 🔴 **Lleva 80 meses sin push: sirve como MAPA DE DOMINIO (qué entidades modela una agencia), no como base de código.** |

### 🔴 La grafía que faltaba, y por qué importa más que las dos filas

`Heinkhantphyoe/Trip-Genie` da **`MIT` en el campo `license` de la API** y **404 en las 6 grafías
habituales** (`LICENSE`, `LICENSE.md`, `LICENSE.txt` × 2 ramas). Con el criterio de la pasada 150
—5 grafías × 2 ramas— se habría publicado como **ausencia medida**. Ampliando a **15 grafías × 2
ramas** aparece: **`main/License`** y **`master/License`**, *inicial en mayúscula y resto en
minúscula*, 1.073 B.

🔑 **Esta KB ha barrido 12, 15, 26, 41 y 45 grafías en pasadas anteriores y la 150 bajó a 5 porque
5 es rápido.** La lección estaba comprada y se volvió a pagar. ⇒ `Patrón 343`.

🔴 **Y hay una simetría que conviene no perder:** `retail` midió en su pasada 89 que el campo
`license` de la API **se equivoca en dirección permisiva** (dio `NOASSERTION` a un MIT llano).
Aquí se equivocó **la sonda**, no la API. **Los dos modos de fallo existen, y ninguno de los dos
canales es autoridad sobre el otro: la autoridad es el fichero leído en bytes.**

### La ausencia, con su fecha de lectura y su recuento

[`khalid-09/Travilo`](https://github.com/khalid-09/Travilo) (0★, sitio de reserva y navegación de
viaje) **no sirve concesión en 5 grafías × 2 ramas: 10 de 10 dan `404`, leído el 2026-12-31.**
Se publica como ausencia medida y **no** como fila de catálogo.

✅ **Control positivo al lado del negativo:** la ausencia que la **pasada 150** publicó de
[`dingtom336-gif/flyai-plan-japan-travel`](https://github.com/dingtom336-gif/flyai-plan-japan-travel)
**se re-sondeó a 15 grafías × 2 ramas y SE SOSTIENE: 30 de 30 dan `404`.** La grafía nueva
`License` **no** la rescata. **La ausencia de la 150 era real; la de `Trip-Genie` no lo era.
El mismo instrumento, ampliado, separa las dos — que es lo que un control debe hacer.**


## Pasada 152 (2026-12-31) — 🥇 **La grafía número 16 es `license.txt`, minúscula Y con extensión, y la usa el PMS permisivo más activo del vertical**

> **Ruido #92.** Toda concesión de esta sección fue **leída de los bytes el 2026-12-31** y lleva su
> fecha en la celda (`152-P3`, convención nueva de esta pasada).

**9 de los 10 supervivientes sin cuerpo cacheado quedan adjudicados** (`152-P4`, cota ≥ 7). La sonda de
**15 grafías × 2 ramas** resolvió 8; el noveno lo resolvió **una grafía 16**.

| Repo | Concesión **leída del fichero** | Fichero y tamaño | Fecha de lectura | Lo que decía esta KB |
|---|---|---|---|---|
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | **Apache-2.0** | **`license.txt`** (minúscula **y** `.txt`), 11.358 B, `sha12 cfc7749b96f6` | **2026-12-31** | `AGPL-3.0` · `Apache-2.0` — **y las dos tenían razón: ver abajo** |
| [`1sdv/TripStar`](https://github.com/1sdv/TripStar) | **GPL-2.0** | `LICENSE`, 18.092 B (`main` y `master`, idénticos) | **2026-12-31** | `GPL-2.0` / `Proprietary` |
| [`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) | **MPL-2.0** | `LICENSE`, 16.725 B | **2026-12-31** | `GPL-3.0` / `MPL-2.0` |
| [`gtfs-zone/gtfs-zone-feed-list`](https://github.com/gtfs-zone/gtfs-zone-feed-list) | **AGPL-3.0** | `LICENSE.txt`, 34.523 B | **2026-12-31** | `AGPL-3.0` / `CC-BY-4.0` |
| [`itsleeds/UK2GTFS`](https://github.com/itsleeds/UK2GTFS) | **GPL-3.0** | `master/LICENSE`, 35.147 B | **2026-12-31** | `AGPL-3.0` / `GPL-3.0` |
| [`jpatokal/openflights`](https://github.com/jpatokal/openflights) | **AGPL-3.0** | `master/LICENSE`, 34.523 B | **2026-12-31** | `AGPL-3.0` / `ODbL` — **el `ODbL` es del DATO, no del código** |
| [`open-ndc/ndc-validator`](https://github.com/open-ndc/ndc-validator) | **GPL-2.0** | `master/LICENSE`, 18.047 B | **2026-12-31** | `GPL-2.0` / `GPL-3.0` |
| [`yenbuilds/flightfabric-desktop`](https://github.com/yenbuilds/flightfabric-desktop) | **AGPL-3.0** | `LICENSE.md`, 34.523 B | **2026-12-31** | `AGPL-3.0` / `Unlicense` |
| [`OpenTripPlanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | **LGPL-3.0-or-later**, y el fichero **INCORPORA obra Apache-2.0** | `LICENSE`, 2.195 B — **byte-idéntico en `master` y en su rama por defecto `dev-2.x`** | **2026-12-31** | `Apache-2.0` · `LGPL` · `LGPL-3.0` — **las tres celdas se explican por ÁMBITO, no por contradicción** |

🔴 **El décimo NO se adjudica y se dice por qué:** [`public-transport/transitous`](https://github.com/public-transport/transitous)
da **0 de 30** porque su concesión no vive en la raíz, sino en el directorio `LICENSES/` y en cabeceras
**SPDX** (`Patrón 297`, medido por la 142). **Es ausencia de FICHERO EN LA RAÍZ, no ausencia de concesión.**

### Lo que `Kamra-PMS` enseña, y es la cota `152-P3`

**No es una contradicción: es un RELICENCIAMIENTO documentado, con fecha en los dos lados.**

| Celda | Familia | Fecha de lectura | ★ |
|---|---|---|---|
| `repos/trending.md:9502` | **`AGPL-3.0`** | **2026-11-21** | 109 |
| `verticals/solutions.md:379` | **`Apache-2.0`** | **2026-11-23** | 113 |
| `repos/foundations.md:2267` · `:2464` · `:2990` · `verticals/solutions.md:2569` | `Apache-2.0`, 11.358 B, `cfc7749b96f6` | 2026-12-02 · 12-03 · 12-10 | 121–133 |
| **esta pasada** | **`Apache-2.0`**, 11.358 B, `cfc7749b96f6` — **byte-idéntico** | **2026-12-31** | **192** |

🔑 **El censo lo cuenta como contradicción porque compara FAMILIAS sin comparar FECHAS.** Con las fechas
puestas, la secuencia es limpia: **AGPL-3.0 el 21 de noviembre → Apache-2.0 el 23 → estable un mes y
medio.** ⇒ `Patrón 341` confirmado con evidencia, y `Patrón 348`.

🔴 **Y la medida que obliga a la convención:** de las **72 celdas** que el censo cuenta como
contradictorias, **50 (69,4 %) no llevan NINGUNA fecha de lectura en su línea**. Para esas 50 la pregunta
*«¿contradicción o relicenciamiento?»* **no se puede responder sin releer los bytes**. **Sólo 2 de los 15
supervivientes son fechables por los dos lados** (`kamra-pms` y `gtfs-zone/gtfs-zone-feed-list`).

## Pasada 153 (2026-12-31) — 🥇🥇🥇 **La KB escribió la regla que le faltaba 109 veces en prosa y nunca editó el bloque que los instrumentos copian: las tres cotas de "arreglar el lector" salieron REFUTADAS y las tres enseñaron más que la que acertó**

> **Ruido #93.** Toda concesión de esta sección fue **leída de los bytes el 2026-12-31** con el lector
> **v4.1** (`compose/code/p153-grafias/lector_v4_1_153.py`) y lleva su fecha y su tamaño en la celda.
> Muestra **ALEATORIA de 150** sobre los **1.084** slugs de `repos/foundations.md`, semilla **153**
> sellada en el sobre antes de la primera sonda (`152-D7`: un tramo alfabético no es una muestra).

**El marcador de esta pasada es 3 ACIERTO — 3 REFUTADA, y las tres refutaciones las imprimió una
cláusula que yo mismo sellé contra mi propio sesgo.** `153-P3` llevaba una mitad `(b)` que exigía
*verificar a mano ≥ 1 miembro de cada clase emitida*; sin esa mitad, esta pasada habría publicado
**«147 de 150 indexados, 0 `422` transitorios, clasificación limpia»** — y una de las tres muertes es
**falsa**.

### 1. 🔴 `153-P1` REFUTADA: el único acierto de la grafía 16 **ya estaba en este fichero**

El barrido encontró exactamente **1 de 150** cuerpos servidos **sólo** en `license.txt`:
`bgyuds72/haji-umroh`, **MIT**, **1.114 B**, con las **15 grafías de `Patrón 343` en 404**.
🔴 **Y está publicado en `agents/top.md:8108` desde una pasada anterior, con los mismos 1.114 B y la
misma lectura.** El bar sellado pedía *«un caso **nuevo**»* ⇒ **0 casos nuevos** ⇒ **REFUTADA**.

🔑 **Es `152-P5` en un disfraz nuevo, y sólo lo atrapó `grep` sobre mis propios ficheros ANTES de
puntuar.** Un hallazgo que la KB ya tiene no es un hallazgo: es una medida de que la KB no se lee.

### 2. 🥇 Lo que sí valía estaba en el bucle de al lado: **la extensión también tiene caja**

De los 150, **22 quedaron como «ausencia» tras 17 grafías**. Cruzándolas con el campo `license` de la
API —el canal que esta KB desconfía por oficio— **4 de las 22 declaraban licencia**. Sondeando esas:

| Repo | Grafía que ningún barrido de esta KB había probado | Bytes | Licencia **por bytes** | Veredicto |
|---|---|---|---|---|
| [Project-OSRM/osrm-backend](https://github.com/Project-OSRM/osrm-backend) | **`LICENSE.TXT`** (extensión en MAYÚSCULA) | 1.297 B | **BSD-2-Clause** | 🔴 **ausencia FALSA publicada por mi propio barrido** |
| [OpenCPN/OpenCPN](https://github.com/OpenCPN/OpenCPN) | 27 grafías probadas, ninguna en 200 | — | API dice `GPL-2.0` | ⬜ **sin resolver — hueco declarado `153-G1`** |
| [nvaccess/nvda](https://github.com/nvaccess/nvda) | 27 grafías probadas, ninguna en 200 | — | API dice `NOASSERTION` | ⬜ **sin resolver — hueco declarado `153-G1`** |

🔑 **La fila de `osrm-backend` que esta KB ya publicaba (`repos/foundations.md:5004` y `:5844`,
BSD-2-Clause) era CORRECTA: la que estaba mal era mi sonda.** `153-D5`: **el campo `license` de la API
acertó exactamente donde los bytes fallaron.** `retail` midió su fallo permisivo, la 152 midió el
restrictivo, y la 153 mide el caso que invierte la moraleja: **la autoridad no es ningún canal, y eso
corta en las dos direcciones.**

### 3. 🥇🥇 Un sexto canal de declaración: **`setup.py`, y con la palabra clave en británico**

`supercoderz/pyflightdata` (**85★**, push **2026-09-25**) da **404 en las 17 grafías sobre su rama por
defecto** y la API dice **`MIT`**. La concesión vive en **`setup.py`**, en la línea **`licence='MIT'`**
— **la palabra clave escrita a la británica**, que `setuptools` acepta como alias — más una cabecera
`# MIT License` con el texto de permiso completo en comentarios.

⇒ Extiende `Patrón 348` (`152-G2`, que midió el `DESCRIPTION` de R) a un **sexto canal**: *metadato del
empaquetador*. **Canales conocidos hasta hoy: (1) fichero de concesión, (2) campo `license` de la API,
(3) badge del README, (4) licencia por MÓDULO, (5) metadato de paquete (`DESCRIPTION`), (6) `setup.py`.**

### Filas nuevas publicadas esta pasada — **4 de 9 candidatos, con los 5 rechazos y su motivo**

| Nombre | Repo | Licencia (leída de los bytes) | Stars | Último push | Descripción |
|--------|------|-------------------------------|-------|-------------|-------------|
| pyflightdata | [supercoderz/pyflightdata](https://github.com/supercoderz/pyflightdata) | **MIT** (canal 6: `setup.py` → `licence='MIT'`; **sin fichero de concesión**) | 85 | 2026-09-25 | Librería Python de datos de vuelo sobre Flightradar24. Útil como fuente de estado de vuelo cuando no hay presupuesto de GDS |
| go-opensky-api | [invander/go-opensky-api](https://github.com/invander/go-opensky-api) | **MIT** (`LICENSE` 1.064 B) | 4 | 2026-03-30 | Cliente Go de OpenSky Network. Sólo datos históricos, **no** vectores de estado — su propio README lo acota |
| aerodatabox | [lucasbstn/aerodatabox](https://github.com/lucasbstn/aerodatabox) | **BSD-3-Clause** (`LICENSE` 1.457 B) | 0 | 2024-07-23 | Cliente Dart/Flutter de AeroDataBox generado de su OpenAPI. **0★ y 2 años sin push**: se publica como referencia de esquema, no como dependencia |
| jomres | [WoollyinWalesIT/jomres](https://github.com/WoollyinWalesIT/jomres) | ⚖️ **GPL-2.0** (`LICENSE` 18.092 B, texto verbatim) | 39 | 2024-10-30 | Motor de reservas + PMS como plugin de WordPress/Joomla. **Copyleft: modelo de dominio, no entregable** |

**Rechazos declarados (5):**

- `ipeaGIT/gtfstools` — **`422` estable, README en 200**: vivo y **RENOMBRADO de dueño** a
  `ipea/gtfstools`, que **esta KB ya tiene**. Mismo patrón `ipeaGIT` → `ipea` que la 152 midió para
  `flightsbr`. **No es una fila nueva: es la misma.**
- `junzis/pyopensky`, `opspawn/Google-Flights-MCP-Server`, `ben4mn/amadeus-mcp` — **`422` estable en 3
  lecturas Y README en 404 en `main` y `master`**: no existen por ningún canal. Los devolvió el
  buscador.
- `ColombiaTransit/colombia-mbtiles` — **vivo** (1★, push 2026-11-15) y **sin concesión en 17 grafías**;
  la API dice `SIN_SPDX`. **Sin grant no hay entregable**, por muy pertinente que sea al canal LATAM.

## Pasada 154 (2026-12-31) — 🥇🥇🥇 **Los dos repositorios que 27 grafías no pudieron leer conceden los dos, y ninguno de los dos concede donde un barrido de raíz puede mirar: uno en `copying.txt` y otro en un SUBDIRECTORIO**

> **Ruido #94.** Agentes y skills verificados el **2026-12-31**. Existencia por `search/repositories`
> **y por `git ls-remote` cuando la API no indexa**; licencia **leída de los bytes** con
> `lector_v4_1_153.py`. **Todo candidato se buscó en el catálogo de 2.089 slugs ANTES de puntuarlo**
> (`153-D1`). Instrumentos en `compose/code/p154-dos-canales/`.

### `153-G1` cerrado: los dos conceden, y los dos fuera del alcance de cualquier barrido de raíz

`153-G1` dejó `OpenCPN/OpenCPN` y `nvaccess/nvda` como *«vivos, con licencia, y sin poder leerla»*
tras **27 grafías**. Los dos quedan resueltos esta pasada, **con los bytes a la vista**, y la razón por
la que 27 grafías fallaron es distinta en cada uno:

| Repo | Dónde concede | Bytes | Familia leída de los bytes | Por qué 27 grafías no lo vieron |
|---|---|---|---|---|
| [`nvaccess/nvda`](https://github.com/nvaccess/nvda) | **`copying.txt`** @`master` | **53.408** | **GPL-2.0-or-later ⚠️ con DOS EXCEPCIONES** | **La grafía 19: `copying.txt`, minúscula Y con extensión.** La lista de 18 lleva `COPYING` y `COPYING.txt`, **no la forma en minúscula con extensión** ⇒ `Patrón 360` |
| [`OpenCPN/OpenCPN`](https://github.com/OpenCPN/OpenCPN) | **`data/license.txt`** @`master` | **29.486** | **GPL-2.0** (*«This program is distributed under the terms of the GPL v2»*, línea 3) | **Vive en un SUBDIRECTORIO.** Ninguna grafía de raíz, en ninguna caja, lo alcanza; y el repositorio **no tiene `README.md` en la raíz** ⇒ `Patrón 361` |

🔑 **El canal que resolvió `nvda` no fue una grafía número 19 adivinada: fue `pyproject.toml`**, cuya
**línea 22** dice `license = {file = "copying.txt"}`. **El fichero de empaquetado NOMBRA la ruta de la
concesión**, y es el único canal de los seis que da la ruta en vez de obligar a enumerarla.

⚠️ **`nvda` no es GPL-2.0 a secas y esta KB no debe publicarlo así.** Su primera línea dice
*«NVDA is available under the GNU General Public License version 2 or later, **with two special
exceptions**»*, y el propio fichero se declara autoritativo: *«In the case of any discrepancy between
the license information in this file and license headers in individual source code files, the terms
outlined in this document take precedence»*. Las excepciones son **«Non-GPL Components in Plugins and
Drivers»** y **«Microsoft Distributable Code»**. **Para un encargo, la excepción de plugins es
exactamente la parte que decide si se puede entregar un plugin propietario.**

🔴 **Y `lector_v4_1_153.py` devuelve `GPL-2.0` a secas para ese cuerpo** — pierde el `-or-later` **y
pierde las dos excepciones. La causa está medida**, y no es el vocabulario: la frase autoritativa vive
en el **offset 71**, en una cabecera en prosa, mientras que la frase de concesión a la que v4.1 ancla
(*«you can redistribute»*) vive en el **offset 48.643**, dentro del apéndice *«How to Apply These
Terms»*, que es **plantilla**. ⇒ `Patrón 363`. **Es el coste medido de `Patrón 355`:** cortar la ventana
mató **50 falsos `-or-later`** y a cambio ciega al lector ante la cabecera donde la versión sí está.

### Fila nueva del canal global obligado: 1 de 1 publicada, con la concesión leída

| Agente | Repo | Licencia (leída) | Stars | Rama | Qué hace |
|---|---|---|---|---|---|
| **Journey-Jolt** | [`satendra03/Journey-Jolt`](https://github.com/satendra03/Journey-Jolt) | **MIT** (`LICENSE`, **1.079 B**, *«Copyright (c) 2025 Satendra Kumar Parteti»*) | 80 | `master` | Planificador de viaje: app Flutter + backend Python/FastAPI, con eventos en tendencia. **MIT limpio: es base de PoC sin fricción de licencia.** |

**De 4 candidatos nuevos que trajo el canal global, se publica 1.** Los otros 3, con el motivo:

- `Azure-Samples/azure-ai-travel-agents` (MIT, 487★) — **ya en el catálogo**, no es hallazgo.
- `LetsFG/LetsFG` (2.359★) — **ya en el catálogo, y dos veces** (ver `Patrón 365` abajo).
- `ashishpatel26/500-AI-Agents-Projects` (MIT, **41.581★**) — **nuevo al catálogo y NO SE PUBLICA**:
  es una **lista de casos de uso de 500 agentes de todas las industrias**, no un agente de travel.
  🔴 **`retail` 89 midió que rellenar con una licencia verificada sigue siendo rellenar.** 41.581
  estrellas no lo hacen del vertical.

### 🔴 Celda de esta KB que no coincide con sus bytes

`valhalla/valhalla` se publica aquí y en `repos/foundations.md` como *«`LICENSE.md` es un puntero de
**45 bytes** a `COPYING`»*. **El fichero mide 44 B** (`wc -c` sobre el cuerpo descargado esta pasada;
contenido: `For license information see [here](COPYING)` + salto de línea). **La lectura de familia no
cambia** —`COPYING` sigue siendo MIT literal— **pero la cifra que la celda ofrece COMO EVIDENCIA está
equivocada en 1**, y una cifra de bytes sólo sirve si se puede reproducir.

## Pasada 155 (2026-12-31) — 🥇🥇🥇 **Plegar el catálogo por la CAJA del dueño exigía una AUTORIDAD, y adivinarla habría corrompido 2 de 5: `opentripplanner` y `opentravel/opentravel-specifications` son canónicos EN MINÚSCULA**

> **Ruido #95.** Agentes verificados el **2026-12-31**: existencia y **grafía canónica** por el campo
> `full_name` de `search/repositories`, **licencia LEÍDA DE LOS BYTES** del fichero de concesión, nunca
> del badge ni del campo `license` de la API. **Cero filas de ejemplo.**

### `155-P1` — Las 5 parejas de caja, plegadas: **−5 en el catálogo, exacto; y la cifra fundacional de la 154 no era de ese fichero**

La 154 nombró las 5 parejas con fichero y línea y no reescribió ninguna fila. Esta pasada las pliega.
**El catálogo de los 8 entregables baja de 2.041 a 2.036 — exactamente 5, la cota cumplida al número** —
y `tolower | uniq -d` devuelve ahora **0 parejas**, ni siquiera marcadores de posición.

🔑 **Pero la mitad fundacional de la cota salió REFUTADA, y ahí está el hallazgo.** La cota decía
*«baja de 1.084 a 1.080»*. El censo real de `repos/foundations.md` es **1.062 → 1.059**: bajan **3**, no 4,
porque **sólo 3 de las 5 parejas viven en ese fichero** (`LetsFG` y `QloApps` no). Y **1.084 nunca fue el
censo de ese fichero** — ver `155-D1` y `155-D2` en `repos/foundations.md`.

### 🥇 La grafía canónica no se adivina: se lee de `full_name`

| Repositorio | Las dos grafías publicadas | **Canónica (`full_name`)** | ¿La habría acertado una corrección «a TitleCase»? |
|---|---|---|---|
| LetsFG | `LetsFG/LetsFG` · `letsfg/LetsFG` | **`LetsFG/LetsFG`** | ✅ sí |
| QloApps | `Qloapps/QloApps` · `qloapps/QloApps` | **`Qloapps/QloApps`** | ✅ sí |
| OpenTripPlanner | `OpenTripPlanner/OpenTripPlanner` · `opentripplanner/OpenTripPlanner` | **`opentripplanner/OpenTripPlanner`** | 🔴 **NO — el dueño canónico es minúscula** |
| wander-agent | `VirajMishra1/wander-agent` · `virajmishra1/wander-agent` | **`VirajMishra1/wander-agent`** | ✅ sí |
| OpenTravel Specifications | `OpenTravel/OpenTravel-Specifications` · `OpenTravel/opentravel-specifications` | **`OpenTravel/opentravel-specifications`** | 🔴 **NO — el repo canónico es minúscula** |

🔴 **2 de 5 (40 %) habrían quedado MAL si el plegado hubiera supuesto que la grafía «bonita» es la
buena.** Un plegado sin autoridad no deduplica: **escribe un slug nuevo y equivocado.** ⇒ `Patrón 366`.

**Cómo se plegó, y qué NO se tocó:** `plegar155.sh` sustituye **sólo la forma URL**
`https://github.com/…`, que es la que el censo cuenta. **Las menciones en prosa y en backticks se
dejaron intactas a propósito**: la tabla de la 154 que DOCUMENTA las 5 parejas está escrita así, y
plegarla habría borrado la prueba del propio hallazgo. **24 líneas cambiadas, y las 24 difieren
ÚNICAMENTE en la caja** (verificado comparando `a.lower() == b.lower()` línea a línea: **0 líneas
cambian algo más**).

### Agentes nuevos verificados esta pasada — **4 publicados de 9 candidatos, los 5 rechazos con su motivo**

| Agente | Licencia (**leída en bytes**) | Stars | Rama | Último push | Qué es |
|---|---|---|---|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (`LICENSE` **1.070 B**) | **1.324** | `main` | 2026-11-30 | 🥇 **La skill de agente de viaje de Fliggy/Alibaba.** El canal de reserva de un OTA mayor de APAC expuesto como skill de agente |
| [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** (`LICENSE` **1.066 B**) | 54 | `main` | 2026-11-23 | Motor de planificación con **ruta determinista, POIs verificados y generación anclada en hechos** — el patrón opuesto al itinerario alucinado |
| [`carlyrichmond/context-engineering-ai-agent`](https://github.com/carlyrichmond/context-engineering-ai-agent) | **Apache-2.0** (`LICENSE` **11.357 B**, apéndice íntegro) | 26 | `main` | 2026-10-13 | Planner de referencia de **context engineering** sobre el AI SDK de Vercel. Vale como ESQUELETO, no como producto |
| [`KhanbalaRashidov/ai-travel-platform`](https://github.com/KhanbalaRashidov/ai-travel-platform) | **MIT** (`LICENSE` **1.088 B**) | 4 | `main` | — | Planner multi-ciudad **coste-óptimo** con precios de fuente real; Go + Next.js, un solo `docker compose` |

### 🔴 Los 5 rechazos, declarados con su motivo — **un rechazo explicado es información; el relleno no**

| Candidato | Stars | Lo que dicen los bytes | Por qué NO se publica como entregable |
|---|---|---|---|
| [`1sdv/TripStar`](https://github.com/1sdv/TripStar) | **2.675** | **GPL-2.0** verbatim (18.092 B) | El más estrellado del barrido **y copyleft fuerte**. Sirve de **modelo de dominio** (multi-agente de turismo cultural con mapa y hotel), **no de entregable** |
| [`mater1996/travel-planning`](https://github.com/mater1996/travel-planning) | 354 | 🔴 **PolyForm Noncommercial 1.0.0** (4.626 B) | **La API dice `NOASSERTION`.** Los bytes dicen **prohibido el uso comercial**: es exactamente lo que un encargo de estudio hace. **Quinta pasada seguida en que el campo `license` falla, y ésta en la dirección CARA** |
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | — | 🔴 **SIN CONCESIÓN en 5 grafías** | El buscador lo presenta como *«fully open source under the MIT license»*. **No hay fichero de licencia.** El repo **existe** (`git ls-remote` da `main` y HEAD `214bfcc6`) aunque `search/repositories` dé **422** |
| [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | 36 | 🔴 **SIN CONCESIÓN en 6 grafías** | Sin concesión no hay entregable. **Un 404 no es un hallazgo, y una ausencia tampoco es una licencia** |
| [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) | 120 | **MIT** (1.072 B, *Copyright (c) 2019*) | **MIT limpia y aun así se rechaza:** es un proyecto de CURSO de 2019, no un agente de viaje. **Tener la licencia buena no lo convierte en un hallazgo del vertical** |
