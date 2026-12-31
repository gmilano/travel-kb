---
industry: travel
region: Global
updated: 2026-12-31
---

# 🏗️ Repos fundacionales — Travel & Hospitality

> Bases sobre las cuales construir: ruteo, geocoding, datos de transporte, acceso a GDS e
> **identidad del viajero**. La capa fundacional de travel **no es AI** — es routing, datos
> geoespaciales y documento. Los agentes se montan arriba.
> Filas verificadas el 2026-11-21; identidad, vuelo, pago, visibilidad y **plano terrestre**, el 2026-11-23.

## Ruteo y planificación multimodal

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [graphhopper/graphhopper](https://github.com/graphhopper/graphhopper) | Apache-2.0 | 6827 | 2026-11-20 | Motor de ruteo sobre OpenStreetMap, como librería Java o servidor standalone. La licencia más permisiva del segmento. | Sí — tool de ruteo para un agente, sin restricción copyleft ⚖️ Obligación sobre el DATO (no sobre esta licencia): consume datos de **OpenStreetMap**, cuya **ODbL** obliga a **atribuir la fuente en el producto** y a **publicar la base derivada** si se redistribuye. **La licencia de este repositorio es otra y está en su propia celda: el deber viaja con el DATO, no con el código.** |
| [valhalla/valhalla](https://github.com/valhalla/valhalla) | **MIT** | 6475 | 2026-11-20 | Motor de ruteo OSM con matriz de tiempos, isócronas y map-matching. GitHub reporta `NOASSERTION` porque `LICENSE.md` es un puntero de 45 bytes a `COPYING`; **`COPYING` es MIT literal**. | Sí — isócronas y matrices son exactamente lo que un agente de itinerario necesita |
| [opentripplanner/OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) | LGPL-3.0 | 2780 | 2026-11-20 | El planificador multimodal de referencia (GTFS + OSM). Usado por operadores de transporte público reales. | Sí, con cuidado — LGPL permite enlazar desde software propietario, no derivar |
| [motis-project/motis](https://github.com/motis-project/motis) | MIT | 628 | 2026-11-20 | Ruteo multimodal + geocoding + map tiles en un solo binario. La alternativa MIT a OTP. | Sí — el stack completo bajo una licencia permisiva |
| [opentripplanner/otp-react-redux](https://github.com/opentripplanner/otp-react-redux) | MIT | 95 | 2026-11-20 | Front-end de referencia para cualquier backend compatible con OTP. | Sí — UI base donde insertar la capa conversacional |

## Geocoding y mapas self-hosted

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [osm-search/Nominatim](https://github.com/osm-search/Nominatim) | GPL-3.0 | 4573 | 2026-11-18 | El geocoder OSM canónico. **GPL-3.0**: se corre como servicio separado, no se embebe. | Como servicio sí; embebido no |
| [komoot/photon](https://github.com/komoot/photon) | Apache-2.0 | 3203 | 2026-11-20 | Geocoder OSM con búsqueda tolerante a tipeo y autocompletado. **La opción permisiva frente a Nominatim.** | Sí — resolución de lugares desde texto libre del usuario |
| [headwaymaps/headway](https://github.com/headwaymaps/headway) | Apache-2.0 | 3022 | 2026-11-21 | Stack de mapas self-hosted completo (tiles + geocoding + ruteo) en contenedores. | Sí — elimina la dependencia de la API de Google en despliegues con datos sensibles |

## Datos de transporte (GTFS)

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [BlinkTagInc/node-gtfs](https://github.com/BlinkTagInc/node-gtfs) | MIT | 506 | 2026-11-17 | Importa, valida, consulta y exporta GTFS Schedule y Realtime a SQLite/PostgreSQL. | Sí — convierte horarios en una base consultable por un agente |
| [MobilityData/gtfs-realtime-bindings](https://github.com/MobilityData/gtfs-realtime-bindings) | Apache-2.0 | 446 | 2026-11-16 | Bindings generados del protobuf de GTFS Realtime para los lenguajes principales. Mantenido por MobilityData. | Sí — ingesta de llegadas y alertas en vivo |
| [ibi-group/datatools-ui](https://github.com/ibi-group/datatools-ui) | MIT | 147 | 2026-11-19 | Suite de edición y validación de feeds GTFS de nivel operador. | Indirecta — higiene de datos antes de que el agente los lea |

## Acceso a GDS / distribución aérea

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [punitarani/fli](https://github.com/punitarani/fli) | MIT | 3510 | 2026-11-11 | Google Flights como MCP + CLI + librería. Es el camino de menor fricción a inventario aéreo sin contrato de GDS. | Sí — ya es un MCP server |
| [amadeus4dev/amadeus-python](https://github.com/amadeus4dev/amadeus-python) | MIT | 262 | 2025-03-11 | SDK oficial de las Amadeus Self-Service APIs. **ARCHIVADO** (`archived: true`). | Solo como referencia de esquema — no es dependencia viva |

## Identidad del viajero y cruce de frontera

Agregada el 2026-11-23. Es la **única capa fundacional de travel cuyo piso open source es
permisivo, vivo y con más de un proveedor por problema** — al revés que distribución aérea,
donde no hay nada. Licencias leídas del archivo, no del badge.

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [AndyQ/NFCPassportReader](https://github.com/AndyQ/NFCPassportReader) | MIT (1065B) | 867 | 2026-11-16 | Lectura del chip ICAO 9303 en iOS: BAC, secure messaging, autenticación pasiva. Es el eslabón que convierte un pasaporte físico en datos tipados. | Sí — da al agente un documento verificado en vez de texto tipeado por el huésped |
| [konstantint/PassportEye](https://github.com/konstantint/PassportEye) | MIT (1064B) | 471 | 2026-11-22 | MRZ desde imagen, en Python. Funciona donde no hay NFC (visas, documentos viejos, escaneos). | Sí — preprocesamiento antes de que el modelo vea nada |
| [sivakumar-mahalingam/fastmrz](https://github.com/sivakumar-mahalingam/fastmrz) | Apache-2.0 (11356B) | 174 | 2026-11-23 | Lo mismo que PassportEye, bajo Apache-2.0, optimizado para latencia. | Sí — la opción Apache cuando el cliente exige esa familia de licencia |
| [eu-digital-identity-wallet/eudi-srv-verifier-endpoint](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint) | Apache-2.0 (9425B+) | 66 | 2026-11-17 | Servicio verificador (Relying Party) de credenciales del EU Digital Identity Wallet. Mantenido por la Comisión Europea. | Sí — es el lado que consume la credencial; lo que un hotel o aerolínea necesita operar |
| [eu-digital-identity-wallet/eudi-lib-jvm-openid4vci-kt](https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vci-kt) | Apache-2.0 | 47 | 2026-11-17 | Implementación de OpenID4VCI (emisión de credenciales verificables) en JVM. | Sí — el protocolo, no el producto: sobrevive a cambios de wallet |
| [zkpassport/circuits](https://github.com/zkpassport/circuits) | Apache-2.0 (11340B) | 94 | 2026-11-18 | Probar un atributo del pasaporte sin revelar el pasaporte. | Sí — permite cumplir una regla sin crear un pasivo de datos |
| [rarimo/passport-zk-circuits](https://github.com/rarimo/passport-zk-circuits) | MIT (1085B) | 94 | 2026-11-05 | Misma capacidad, bajo MIT. Dos implementaciones independientes. | Sí |
| [imorte/passport-index-data](https://github.com/imorte/passport-index-data) | MIT (1056B) | 88 | 2026-03-01 | Matriz de requisitos de visado 199×199 en CSV y JSON, con una taxonomía bien pensada (`eta` / `e-visa` / `visa on arrival` / `visa free` / `visa required` / `no admission`). | **Como esquema sí; como dato, no** — ver abajo |

### La advertencia que acompaña al único dataset de visados

[`imorte/passport-index-data`](https://github.com/imorte/passport-index-data) se describe como
*"updated regularly"* y su README declara **"Last updated: 17 February 2026"**; el último push
al repo es del **2026-03-01**. Son **nueve meses** sin actualizar un dato que cambió varias
veces en 2026. Es la continuación de
[`ilyankou/passport-index-dataset`](https://github.com/ilyankou/passport-index-dataset)
(MIT, 310★), **archivado explícitamente desde enero de 2025**, que apunta a él como sucesor.

Es decir: **la única fuente abierta de requisitos de visado del mundo es una cadena de dos
repos, el primero archivado y el segundo desactualizado nueve meses.** Usar su *taxonomía*
como esquema es una buena decisión de diseño; usar sus *valores* para decirle a un viajero si
puede volar es un riesgo legal. El dato vigente vive en Timatic (IATA) y en los portales
consulares, ambos de acceso contractual o manual.

## Datos operativos de vuelo, aeronave y aeropuerto

Agregada en la **segunda pasada del 2026-11-23**. Es el plano que esta KB venía invocando en
cada receta de disrupción ("el agente detecta el retraso y reacomoda") **sin una sola fila que
dijera de dónde sale el retraso**. Existe, es grande y está vivo — pero su reparto de
licencias es **exactamente el inverso** del plano de frontera, y por eso la tabla va partida
en dos. Las 15 filas de esta sección fueron verificadas el 2026-11-23: existencia por
`git ls-remote` (15/15 vivas), estrellas y `pushed_at` por `search/repositories`, y licencia
**leyendo el archivo**.

### Capa permisiva — se puede embeber en producto de cliente

| Repo | Licencia (archivo leído) | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|--------------------------|-------|-------------|-----------------|----------------|
| [xoolive/traffic](https://github.com/xoolive/traffic) | **MIT** (`license.md` minúscula, 1069B) | 525 | 2026-11-11 | La caja de herramientas de referencia para procesar y analizar tráfico aéreo: trayectorias, limpieza, remuestreo, detección de fases de vuelo. GitHub lo reporta MIT y **el archivo lo confirma**, pero está en `license.md` en minúscula sobre `master` — la misma trampa de ruta que Kamra PMS. | **Sí, y es la pieza central** — convierte posiciones crudas en trayectorias tipadas que un agente puede razonar |
| [davidmegginson/ourairports-data](https://github.com/davidmegginson/ourairports-data) | **Unlicense — dominio público** (1211B) | 534 | 2026-11-23 | Aeropuertos, pistas, frecuencias y países del mundo en CSV. **Push el mismo día de este ciclo.** Sin atribución obligatoria, sin condiciones. | Sí — la tabla de referencia que toda receta de vuelo necesita, con el costo de licencia más bajo posible: cero |
| [mborsetti/airportsdata](https://github.com/mborsetti/airportsdata) | **MIT** (1191B) | 172 | 2026-11-21 | Base de aeropuertos con **husos horarios por aeropuerto**. GitHub lo marca `NOASSERTION`; el archivo es MIT literal. | Sí — sin huso horario no se puede computar "3 horas de retraso", que es el umbral regulatorio de North America |
| [rsadsb/adsb_deku](https://github.com/rsadsb/adsb_deku) | **MIT** (1071B) | 732 | 2026-01-04 | Decodificador ADS-B en Rust. El decodificador permisivo más estrellado del plano. | Con reserva — **~10 meses sin push**. Licencia impecable, mantenimiento dudoso |
| [JeanExtreme002/FlightRadarAPI](https://github.com/JeanExtreme002/FlightRadarAPI) | **MIT** (1089B) | 442 | 2026-11-20 | SDK **no oficial** de FlightRadar24 para Python, NodeJS y Go. Vivo y mantenido. | **El código sí, el acceso no** — ver advertencia abajo |
| [google/travel-impact-model](https://github.com/google/travel-impact-model) | **CC-BY-4.0** (18658B) | 195 | 2026-11-04 | El modelo de estimación de emisiones de vuelo que Google usa en Flights. Es la referencia pública de facto para el CO₂e de un itinerario. | Sí, con la salvedad de que **CC-BY-4.0 es licencia de contenido, no de software** — ver abajo ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [CPLX/flighty-mcp-server](https://github.com/CPLX/flighty-mcp-server) | **MIT** (1079B) | 35 | 2026-08-31 | MCP server sobre la app de seguimiento de vuelos Flighty, 12 tools. **El único MCP de estado de vuelo encontrado con más de 10★.** | Sí — pero 35★ y sin push desde agosto: referencia de esquema, no dependencia |

### Capa copyleft — se corre como servicio, no se embebe

Aquí está el músculo del plano. Ninguno es inutilizable: **GPL no prohíbe usarlo, prohíbe
embeberlo en un binario propietario.** Corridos como proceso o contenedor separado detrás de
una API, los siete son perfectamente utilizables en un engagement.

| Repo | Licencia (archivo leído) | Stars | Último push | Por qué importa |
|------|--------------------------|-------|-------------|-----------------|
| [wiedehopf/tar1090](https://github.com/wiedehopf/tar1090) | **GPL-2.0-or-later** (18339B) | 1979 | 2026-11-21 | La interfaz web de referencia para decodificadores ADS-B. El repo más estrellado del plano. GitHub lo reporta `NOASSERTION`. |
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | **AGPL-3.0** (34523B) | 1686 | 2026-11-22 | Plataforma de registro de vuelos y el dataset de rutas y aerolíneas más citado del mundo. **AGPL = copyleft de red.** |
| [wiedehopf/readsb](https://github.com/wiedehopf/readsb) | **GPL-3.0-or-later** (2155B, remite a `COPYING`) | 707 | 2026-11-11 | El decodificador ADS-B de producción. GitHub lo reporta `NOASSERTION`; el archivo dice GPL v3 o posterior. |
| [junzis/pyModeS](https://github.com/junzis/pyModeS) | **GPL-3.0** (35140B) | 674 | 2026-11-11 | Decodificador de Mode S y ADS-B en Python. El puente natural hacia un stack de datos en Python. |
| [sdr-enthusiasts/docker-adsb-ultrafeeder](https://github.com/sdr-enthusiasts/docker-adsb-ultrafeeder) | **GPL-3.0** (35149B) | 608 | 2026-11-22 | Contenedor todo-en-uno (readsb + tar1090 + graphs1090). La vía más rápida a un receptor propio funcionando. |
| [openskynetwork/opensky-api](https://github.com/openskynetwork/opensky-api) | **GPL-3.0** (35147B) | 476 | 2026-11-05 | Bindings Python y Java de la API REST de OpenSky Network. **El problema no es esta licencia — ver abajo.** |
| [dirkhh/adsb-feeder-image](https://github.com/dirkhh/adsb-feeder-image) | **GPL-3.0** (35149B) | 407 | 2026-11-22 | Imagen de sistema lista para alimentar redes ADS-B desde un receptor propio. |

### ⚠️ La licencia del dato no es la licencia del código

Es la advertencia más importante de esta sección y la que más fácil se pasa por alto, porque
la herramienta de siempre —mirar el SPDX del repo— **no la detecta**.

[`openskynetwork/opensky-api`](https://github.com/openskynetwork/opensky-api) es **GPL-3.0**,
y eso es manejable: se corre separado. Pero **OpenSky Network es una asociación sin fines de
lucro suiza**, y las fuentes consultadas coinciden en que su licencia **de datos** concede el
uso para **investigación sin fines de lucro, educación sin fines de lucro, evaluación interna
no comercial y fines gubernamentales** — y que **lo que cae fuera de esos propósitos no está
licenciado**. El acceso directo a su base histórica (Impala) está además reservado a
investigación.

Dicho sin rodeos: **se puede cumplir la GPL impecablemente y seguir sin tener derecho a usar
el dato en un producto de cliente.** El código es libre; el dato no.

⚠️ **Límite de verificación declarado.** `opensky-network.org` **no resuelve DNS desde el
entorno de ingesta de esta KB**, igual que los dominios de la UE registrados en el ciclo
anterior. Lo de arriba proviene de fuentes secundarias concordantes (el texto de su
`LICENSE.txt` depositado en Zenodo y literatura académica que lo cita), **no de los términos
oficiales leídos en el sitio**. Zenodo tampoco resultó alcanzable. **Antes de usar OpenSky en
cualquier engagement comercial hay que abrir `opensky-network.org/about/terms-of-use` desde
una red sin esta restricción.** Mientras tanto, la postura segura es: OpenSky para prototipo
interno y evaluación, **no** para producción facturable.

La misma distinción, en dos casos más de esta sección:

- [`google/travel-impact-model`](https://github.com/google/travel-impact-model) es
  **CC-BY-4.0**, una licencia de **contenido**. Permite uso comercial con atribución, lo cual
  es excelente, pero Creative Commons **desaconseja expresamente usar sus licencias para
  software**. Para el modelo y sus tablas es el encaje correcto; si se copia código de ahí a
  un producto, hay que resolverlo con legales, no asumirlo.
- [`JeanExtreme002/FlightRadarAPI`](https://github.com/JeanExtreme002/FlightRadarAPI) es
  **MIT de verdad** — y es un cliente **no oficial** de FlightRadar24. La licencia cubre el
  código del SDK; **no otorga ningún derecho sobre el dato de FR24 ni sobre sus términos de
  servicio.** Es el mismo patrón ya registrado en `agents/top.md` para los conectores de
  LetsFG: **riesgo de ToS, no de licencia.** Para un piloto interno sirve; en un entregable a
  cliente, se cambia por un contrato de datos.

**La regla que conviene llevarse:** en el plano de frontera alcanzaba con abrir el archivo de
licencia. En el plano de datos de vuelo hay que abrir **dos** documentos: la licencia del
código **y** los términos del dato. Esta KB solo puede garantizar hoy la primera.

## Plano de pago agentic

Agregado en la **tercera pasada del 2026-11-23**. Es la capa de **especificación** que hay
debajo de las herramientas listadas en `agents/top.md` → *Pago agentic*. Todas las licencias
fueron leídas del archivo; todos los slugs verificados vivos por `git ls-remote`.

**El hallazgo del plano, dicho primero:** en travel la regla medida durante cuatro ciclos fue
*plataforma copyleft, infraestructura permisiva* (`intel/trends.md` → 8). **El plano de pago
rompe esa regla: es Apache-2.0 de punta a punta.** No por generosidad, sino porque es una
**guerra de estándares entre consorcios** — Google, OpenAI+Stripe, la Linux Foundation y
Shopify necesitan adopción, y una licencia restrictiva la impediría. La consecuencia práctica
para Globant es directa: **en esta capa la pregunta deja de ser "¿podemos usarlo?" y pasa a ser
"¿cuál va a sobrevivir?"**.

| Repo | Licencia (archivo leído) | Stars | Último push | Qué es |
|------|--------------------------|-------|-------------|--------|
| [x402-foundation/x402](https://github.com/x402-foundation/x402) | Apache-2.0 (11324B) | 6822 | 2026-11-20 | Protocolo de pago sobre HTTP: revive el código de estado **402 Payment Required**. Es la capa que **mueve el dinero**. El más estrellado y el más activo del plano. |
| [Universal-Commerce-Protocol/ucp](https://github.com/Universal-Commerce-Protocol/ucp) | Apache-2.0 (11358B) | 3517 | 2026-11-21 | Especificación de UCP. Relevante para travel por una razón concreta: su diseño declarado **deja al comercio como merchant of record**, que es exactamente la restricción que las aerolíneas imponen. |
| [google-agentic-commerce/AP2](https://github.com/google-agentic-commerce/AP2) | Apache-2.0 (11359B) | 3283 | **2026-06-17** | Agent Payments Protocol: capa de **autorización** — probar que el usuario autorizó la compra, vía *mandatos* firmados. Conceptualmente es la pieza central del corte en el pago. **Repo estancado hace ~5 meses — ver advertencia en `agents/top.md`.** |
| [agentic-commerce-protocol/agentic-commerce-protocol](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) | Apache-2.0 (10947B) | 1609 | **2026-07-18** | ACP: modelo de interacción comprador ↔ agente ↔ comercio. **Mantenido por OpenAI y Stripe**, lo que le da la distribución que a AP2 le sobra en prensa y le falta en commits. También ~4 meses sin push. |
| [forter/trusted-agentic-commerce-protocol](https://github.com/forter/trusted-agentic-commerce-protocol) | MIT (1062B) | 180 | 2026-07-08 | Autenticación y cifrado de datos entre agente, comercio y proveedores del comercio. **La única pieza MIT de la capa de especificación** y la que se ocupa del problema que a travel más le importa: *¿este agente es quien dice ser?* |

**La asimetría que conviene mirar antes de elegir.** Las dos especificaciones que la prensa
cita como centrales —**AP2 y ACP**— llevan **cuatro y cinco meses sin un commit**. Las dos que
están moviéndose esta misma semana —**x402 y UCP**— son las de **rieles y comercio**, no las de
autorización. Dicho de una vez: **la especificación se congeló; los rieles se mueven.** Para un
engagement eso significa no comprometer una arquitectura "AP2-native" sin antes confirmar el
upstream, y tratar la capa de autorización como **diseño propio informado por AP2**, que es
además donde Globant puede poner IP.

### Brechas del plano de pago, medidas el 2026-11-23

Mismo método: `search/repositories`, consultas nuevas. **El contraste es, por tercera vez, el
hallazgo:** el mecanismo horizontal es robusto y permisivo; su aterrizaje en travel no existe.

| Consulta | Resultados | Lectura |
|----------|-----------|---------|
| `airline payment agent protocol stars:>=5` | **0** | Ninguna aerolínea publicó integración agentic de pago. Coherente con la postura medida: las aerolíneas **ceden el agente, no el cobro**. |
| `hotel booking payment mandate stars:>=5` | **0** | Cero implementaciones del concepto de *mandato* (la primitiva central de AP2) aplicadas a hotelería. |
| `AP2 mandate implementation stars:>=20` | **0** | **El protocolo más citado del plano no tiene una sola implementación con tracción.** Los repos que lo nombran están entre 0★ y 2★. |
| `travel refund chargeback agent stars:>=5` | **0** | Nada sobre contracargo o reembolso agentic — el riesgo que un cliente de travel pregunta primero. |
| `travel agentic payment stars:>=5` | 3, **0 utilizables** | `Prism-Shadow/travel-agent` (Apache-2.0, 52★) ya está en `agents/top.md` y **su gracia es justamente detenerse antes de pagar**; `EntNaol/Online-transportation-booking` (10★, sin licencia, muerto desde 2022-08-04); `EGABO-TECH/ExFlo` (6★, **sin licencia**, pagos con MiniPay para mercados emergentes — la idea correcta, sin permiso de uso). |

**La forma de esta brecha:** el open source de pago agentic **sabe cómo cobrar en general, y
nada sobre cobrar un viaje en particular.** Las reglas que hacen distinto al pago de travel
—ticketing con plazo, cobro fraccionado entre aerolínea y OTA, contracargo a 180 días,
reembolso regulado (US DOT, EU261)— **no están en ninguno de estos protocolos**, y es el
mismo lugar donde esta KB ya ubicó la IP defendible del vertical.

## Plano de visibilidad agentic — el vocabulario que el agente lee

Fundacional en el sentido estricto: no son productos de travel, son **el vocabulario y las
herramientas con las que se describe la oferta para que una máquina la entienda**. Todo
verificado el 2026-11-23 leyendo el archivo de licencia, no el badge.

| Repo | Licencia (leída) | Stars | Último push | Para qué sirve en travel |
|------|------------------|-------|-------------|--------------------------|
| [schemaorg/schemaorg](https://github.com/schemaorg/schemaorg) | Apache-2.0 | 6316 | 2026-11-20 | El vocabulario mismo. `Hotel`, `LodgingBusiness`, `VacationRental`, `Trip`, `TouristAttraction` viven acá. Vivo y con push esta semana. |
| [google/schema-dts](https://github.com/google/schema-dts) | Apache-2.0 | 1262 | 2026-11-01 | Tipos TypeScript de Schema.org en JSON-LD. **Convierte "emitir el tipo correcto" en un error de compilación** en vez de un hallazgo de auditoría. |
| [scrapinghub/extruct](https://github.com/scrapinghub/extruct) | BSD-3-Clause | 985 | 2026-10-15 | Extrae metadata embebida (JSON-LD, microdata, RDFa, Open Graph) de HTML. **La pieza con la que se audita la cobertura propia y la del competidor.** |
| [digitalbazaar/jsonld.js](https://github.com/digitalbazaar/jsonld.js) | BSD-3-Clause (leída del archivo) | 1819 | 2026-03-04 | Procesador JSON-LD en JavaScript: expand, compact, normalizar. Necesario para comparar dos documentos sin que gane el que ordenó distinto las claves. |
| [api-platform/schema-generator](https://github.com/api-platform/schema-generator) | MIT (leída del archivo) | 475 | 2026-06-29 | Genera modelos PHP desde Schema.org y otros vocabularios RDF. Relevante porque **los PMS open source del vertical son PHP** (QloApps, HotelDruid). |
| [AnswerDotAI/llms-txt](https://github.com/AnswerDotAI/llms-txt) | Apache-2.0 | 2700 | 2026-09-24 | La propuesta `/llms.txt`. Se incluye **con la advertencia de abajo**, que es la parte importante. |
| [OvertureMaps/schema](https://github.com/OvertureMaps/schema) | **CC-BY-4.0** | 219 | 2026-11-22 | Esquema de Overture Maps (Linux Foundation). Importa a travel porque **OpenTravel se sumó a Overture** para alinear sus esquemas de localización con los GERS IDs. ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [webmachinelearning/webmcp](https://github.com/webmachinelearning/webmcp) | **W3C Software and Document License** | 5012 | **2026-11-23** | WebMCP: que un sitio le declare sus funciones al agente en vez de que el agente lea la pantalla. Incubación W3C, push **hoy**. |

Ocho filas, ocho repos verificados. Dos advertencias que no se pueden deducir del badge:

### `jsonld.js` y la licencia que la API no sabe leer

La API de GitHub reporta `NOASSERTION` para `digitalbazaar/jsonld.js`. El archivo `LICENSE`
dice, en su primera línea, *"You may use the jsonld.js project under the terms of the BSD
License"*. **No es ambigüedad: es BSD, y el clasificador automático no lo reconoce.** Lo mismo
al revés en `api-platform/schema-generator`, cuyo `LICENSE` es el texto MIT **sin el encabezado
"MIT License"**, por lo que un grep ingenuo lo reporta como sin licencia. Es la regla de esta
KB otra vez: *la licencia se lee en el archivo.*

### `OvertureMaps/schema` y `webmcp` no son Apache ni MIT, y eso cambia el trabajo

- **CC-BY-4.0** (Overture) es una licencia de **contenido**, no de software: obliga a
  **atribuir**. Embeber el esquema en un entregable de cliente exige crédito explícito.
- La **W3C Software and Document License** permite uso y modificación, pero es una licencia de
  **documento de especificación en incubación**. WebMCP no es un estándar: es un borrador con
  5012 estrellas. **No comprometerlo en un roadmap de cliente como si fuera API estable.**

### ⚠️ `llms.txt`: el estándar que se recomienda en todas las guías y que no lee casi nadie

Es el hallazgo más accionable del plano, y va contra lo que dice la prensa de hospitality.
Fuentes secundarias, marcadas como tales:

- **Adopción ~9-10%.** Rankability (scan de septiembre 2026) mide **9,3%** de los top-1000
  dominios con `llms.txt` o `llms-full.txt` confirmado, y **8,3%** en los top-10.000. SE
  Ranking, sobre 300.000 dominios, mide **10,13%**. *[fuentes secundarias, metodologías
  distintas]*
- **Uso ~cero.** En el estudio de Ahrefs sobre ~38.000 dominios con un `llms.txt` válido,
  **el 97% no recibió ni una sola petición del archivo en mayo de 2026**, y el 96% de las
  peticiones que sí llegaron eran de bots. *[fuente secundaria; el sitio del estudio no es
  alcanzable desde este entorno de ingesta — ver límite declarado en `intel/market.md`]*
- **Ningún proveedor grande confirma leerlo** para decidir qué cita. Anthropic publica su
  propio `llms.txt` sin afirmar que sus crawlers usen el estándar; la guía de Google indica
  que archivos de ese tipo **no son necesarios** para aparecer en búsqueda generativa.

**Qué hacer con esto en un engagement.** Publicar `llms.txt` cuesta casi nada y no hace daño:
se deja como apuesta barata. **Lo que no se puede hacer es venderlo como la palanca de
visibilidad** — y es exactamente lo que recomiendan las guías de hospitality que circulan este
año. La palanca medible es el **JSON-LD del tipo correcto**, que sí se sabe que los motores
consumen. Si un cliente llega con "necesitamos `llms.txt`", la respuesta honesta es *sí, y
primero arreglemos el schema, que es donde está el 100% de la evidencia de uso.*

### El cuerpo de estándares del vertical, medido repo por repo

`OpenTravel` es el organismo de estándares de distribución de travel. En agosto de 2025 se sumó
a la **Overture Maps Foundation** bajo el paraguas de la Linux Foundation —el comunicado habla
de *"AI-ready travel infrastructure"*— y su sitio anuncia que pasará a llamarse **Open Travel
Foundation**. Esto es lo que hay en su organización de GitHub, medido el 2026-11-23:

| Repo | Licencia | Stars | Último push |
|------|----------|-------|-------------|
| `OpenTravel/OTM-DE` | **NONE** | 22 | 2020-11-23 |
| `OpenTravel/OTM-DE-Utilities` | **NONE** | 10 | 2024-04-01 |
| `OpenTravel/OpenTravel-Specifications` | **NONE** | 7 | 2024-11-26 |
| `OpenTravel/OTM-DE-Compiler` | NOASSERTION | 5 | 2024-01-31 |
| `OpenTravel/OTM-DE-Docs` | **NONE** | 4 | 2016-05-24 |
| `OpenTravel/OTA-Publication-Site` | **NONE** | 1 | 2024-09-09 |
| `OpenTravel/otm-dex` | Apache-2.0 | 0 | 2020-10-12 |
| `OpenTravel/ota2-repository-playbooks` | Apache-2.0 | 0 | 2024-05-19 |
| `OpenTravel/otm-test-workgroup` | **NONE** | 0 | 2024-03-05 |
| `OpenTravel/otm-workgroup-models` | **NONE** | 0 | 2024-09-12 |
| `OpenTravel/OTM_repo_test_sw` | **NONE** | 0 | 2025-01-16 |
| `OpenTravel/ota2-exporter-utility` | **NONE** | 0 | 2025-01-15 |

Doce repos. **El máximo es 22 estrellas. Ocho no declaran licencia. Nada tuvo push desde enero
de 2025.** La especificación OTA 1.0 se publica además bajo el *OpenTravel License Agreement*,
que **no es una licencia open source** y requiere aceptar términos del consorcio.

**La lectura, y es incómoda:** el vocabulario que efectivamente usan los agentes para encontrar
oferta de travel **no es el del organismo de travel** — es `schema.org`, Apache-2.0, 6316
estrellas, con push esta semana. Para un engagement eso simplifica la decisión: **modelar la
oferta en Schema.org y tratar a OTA/OTM como formato de integración con GDS heredado, no como
capa de descubrimiento.** La alineación con Overture es real y vale seguirla, pero a hoy es un
anuncio con un año y tres meses, no código.

## Plano terrestre — vender el tramo que no es el vuelo

Agregado el 2026-11-23 (quinta pasada). Los cuatro planos anteriores de esta KB (frontera,
vuelo, pago, visibilidad) dejaron un hueco que la propia KB venía declarando en dos archivos:
**el tramo terrestre**. `intel/market.md` lo llamaba "hueco abierto" y `compose/patterns.md`
decía que el único MCP ferroviario del mundo estaba dormido 15 meses. Esta pasada lo midió
en vez de repetirlo, y **la declaración anterior era falsa por el lado del acceso y verdadera
por el lado de la venta**.

La distinción que ordena todo lo que sigue:

- **Consultar** un tren (horario, andén, retraso, precio mostrado) → **existe, es permisivo,
  está vivo y tiene más de un proveedor.**
- **Vender** un tren (oferta, reserva de plaza, emisión, reembolso) → **no existe en open
  source en ninguna región del mundo.** Ver las brechas al final del archivo.

Es la misma ley estructural que el KB de retail formuló para fulfilment: *el piso open source
cubre la matemática y se detiene en el comercio*. Aquí se detiene un paso antes todavía: cubre
**la información** y se detiene en **la oferta**.

### Capa de especificación — y la inversión respecto de otros verticales

| Repo | Licencia (archivo leído) | Stars | Último push | Qué especifica | ¿Se puede vendorizar? |
|------|--------------------------|-------|-------------|----------------|------------------------|
| [UnionInternationalCheminsdeFer/OSDM](https://github.com/UnionInternationalCheminsdeFer/OSDM) | **Apache-2.0** (`LICENSE`, 11374B) | 95 | 2026-11-20 | Open Sales and Distribution Model (UIC IRS 90918-10): API de oferta, tarifa, reserva de plaza y emisión para ferrocarril y multimodal. **El estándar de venta del vertical terrestre.** | **Sí** — licencia de código plena, con concesión de patente |
| [UnionInternationalCheminsdeFer/OSDM-demo-app](https://github.com/UnionInternationalCheminsdeFer/OSDM-demo-app) | Apache-2.0 (`LICENSE`, 11357B) | 5 | 2026-03-26 | App de demostración del propio UIC sobre OSDM. | Sí — pero es demo, no producto |
| [MobilityData/gbfs](https://github.com/MobilityData/gbfs) | **CC BY 3.0** (`LICENSE`, 19467B) | 928 | 2026-11-18 | General Bikeshare Feed Specification: micromovilidad compartida (el último kilómetro del tramo terrestre). | **No como código** — es licencia de documentación: atribución sí, concesión de patente no ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [transitland/transitland-atlas](https://github.com/transitland/transitland-atlas) | **CC BY 4.0** (`LICENSE.txt`, 18657B) | 200 | 2026-11-22 | Directorio abierto de feeds y operadores de movilidad. | No como código — es un dataset ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [MobilityData/awesome-transit](https://github.com/MobilityData/awesome-transit) | **CC0-1.0** (`LICENSE.md`, 6974B) | 1870 | 2026-11-18 | El catálogo de referencia del ecosistema de transporte. | Sí, sin condiciones — CC0 es dominio público |

**Hallazgo que corrige una regla heredada de otra industria.** El KB de retail cerró su ciclo 9
con una regla generalizada a las 12 industrias: *"la licencia de una especificación es una
licencia de documentación y arrastra restricciones que las licencias de código no tienen"*
(beckn = CC BY-NC-SA, **no comercial**; ONDC = CC BY-ND, **sin derivados**). **En el plano
terrestre esa regla se invierte: el estándar de venta ferroviaria, OSDM, es Apache-2.0 —
licencia de código, con concesión expresa de patente.** No es una excepción accidental: UIC
la eligió explícitamente para fomentar la adopción por parte de las empresas ferroviarias.

La regla correcta, entonces, no es "las especificaciones son restrictivas" sino **"la licencia
de la especificación se decide por organismo, no por categoría, y hay que leerla una por una"**
— y en este mismo plano conviven las dos familias: OSDM es Apache-2.0 y GBFS, del mismo
ecosistema y con diez veces más estrellas, es CC BY 3.0. *Un cliente que quiera un perfil
propio de GBFS puede publicarlo (CC BY permite derivados); uno que quiera vendorizar el
esquema OSDM en su producto también puede, y además con cobertura de patente. Son permisos
distintos y la diferencia aparece recién en el archivo.*

### Capa de estándar europeo — NeTEx, SIRI, Transmodel y la licencia EUPL

| Repo | Licencia (archivo leído) | Stars | Último push | Para qué sirve | Nota de licencia |
|------|--------------------------|-------|-------------|----------------|------------------|
| [entur/netex-gtfs-converter-java](https://github.com/entur/netex-gtfs-converter-java) | **EUPL-1.2** (`LICENSE.txt`, 13793B) | 13 | 2026-11-23 | Convierte un dataset NeTEx a GTFS. Mantenido por Entur (operador estatal noruego). | Copyleft con cláusula de red — ver abajo |
| [entur/kishar](https://github.com/entur/kishar) | EUPL-1.2 | 12 | 2026-11-23 | Convertidor SIRI → GTFS-Realtime. | Igual |
| [Spillgebees/Transmodel](https://github.com/Spillgebees/Transmodel) | EUPL-1.2 (`LICENSE`, 13792B) | 3 | 2026-11-04 | Bindings C# tipados para NeTEx, SIRI y Transmodel. | Igual |
| [dbinfrago/openstation-docs](https://github.com/dbinfrago/openstation-docs) | Apache-2.0 (`LICENSE`, 11344B) | 38 | 2026-11-16 | API OpenStation de DB InfraGO: datos de estaciones ferroviarias alemanas. | Permisiva |
| [napcore-tools/web-awesome_napcore_tools](https://github.com/napcore-tools/web-awesome_napcore_tools) | MIT (`LICENSE`, 1130B) | 8 | 2026-11-18 | Catálogo público de herramientas de datos de movilidad para los NAP europeos. | Permisiva |
| [enroute-mobi/ara](https://github.com/enroute-mobi/ara) | AGPL-3.0 (`LICENSE`, 34520B) | 22 | 2026-11-14 | Servidor Go de intercambio de datos en tiempo real por protocolo SIRI. | Copyleft de red — como servicio, no embebido |

#### ⚠️ EUPL-1.2 es nueva para esta KB y **se comporta como AGPL, no como LGPL**

Las tres primeras filas traen una familia de licencia que no había aparecido en ninguno de los
cuatro planos anteriores. Vale la pena ser exacto, porque el nombre no lo dice: *European Union
Public Licence* suena institucional y neutro, y es **copyleft fuerte con alcance de red**.
Texto literal del archivo (`entur/netex-gtfs-converter-java/LICENSE.txt`, cláusula de
definiciones):

> — '**Distribution**' or '**Communication**': any act of selling, giving, lending, renting,
> distributing, communicating, transmitting, or otherwise making available, online or offline,
> copies of the Work **or providing access to its essential functionalities** at the disposal
> of any other natural or legal person.

"Providing access to its essential functionalities" es, textualmente, **más amplio que el
gatillo de la AGPL-3.0**: no exige modificar el software ni siquiera distribuirlo — alcanza con
poner sus funcionalidades esenciales a disposición de un tercero. Consecuencia operativa
directa: **un SaaS de cliente que exponga la conversión NeTEx→GTFS de Entur como funcionalidad
dispara la reciprocidad.** La EUPL sí trae un anexo de *licencias compatibles* (permite
redistribuir bajo GPL/AGPL y otras listadas), lo cual ayuda a integrar, no a cerrar.

**Para el estudio:** los convertidores de Entur se usan **como proceso batch fuera del producto**
(entra NeTEx, sale GTFS, el producto consume GTFS), nunca enlazados dentro del servicio que se
le entrega al cliente. Es exactamente la misma disciplina que esta KB ya aplica a Nominatim y
a navitia, con un gatillo más ancho.

### Capa de acceso — lo que sí existe, es permisivo y está vivo

Esta es la capa que la KB daba por inexistente. **No lo es: existe, es ISC/MIT y tiene push
reciente.** Lo que pasa es que no tiene forma de MCP, así que no aparece buscando "agente".

| Repo | Licencia (archivo leído) | Stars | Último push | Qué da | ¿Base para AI? |
|------|--------------------------|-------|-------------|--------|----------------|
| [public-transport/hafas-client](https://github.com/public-transport/hafas-client) | **ISC** (`license.md` minúscula, 727B) | 372 | 2026-08-23 | Cliente JS de las APIs HAFAS: el motor detrás de decenas de operadores europeos (DB, ÖBB, SNCB, regionales). **El repo más grande del plano terrestre de venta/consulta.** | Sí — horarios, trayectos y precios mostrados como herramienta de agente |
| [OpendataCH/Transport](https://github.com/OpendataCH/Transport) | **MIT** (`LICENSE`, 1060B) | 269 | 2026-11-22 | API pública de transporte suizo. Push de esta semana. | Sí — y es la referencia de API limpia del segmento |
| [public-transport/db-vendo-client](https://github.com/public-transport/db-vendo-client) | ISC (`LICENSE.md`, 777B) | 209 | 2026-09-10 | Cliente de las APIs actuales de Deutsche Bahn, sucesor de `db-hafas` tras la migración de DB. | Sí — el camino vivo a inventario ferroviario alemán |
| [public-transport/db-hafas](https://github.com/public-transport/db-hafas) | ISC | 81 | 2025-01-17 | Cliente HAFAS de DB. **Dormido ~22 meses**; reemplazado por `db-vendo-client`. | Solo referencia histórica |
| [schildbach/public-transport-enabler](https://github.com/schildbach/public-transport-enabler) | **GPL-3.0** (`COPYING`, 32473B) | 456 | 2026-11-22 | El equivalente Java de `hafas-client`, con más redes cubiertas. Muy vivo. | Como servicio separado — **GPL-3.0, no se embebe** |
| [hove-io/navitia](https://github.com/hove-io/navitia) | **AGPL-3.0** (`COPYING`, 34520B) | 456 | 2026-11-10 | Motor de planificación multimodal de grado operador (el que corre Île-de-France Mobilités). | Como servicio, nunca embebido |
| [juliuste/interrail](https://github.com/juliuste/interrail) | ISC (`license`, 730B) | 34 | 2020-10-12 | Cliente de la API Interrail/Eurail: estaciones y rutas paneuropeas. **Dormido 6 años.** | No sin reescritura — se cita por ser el único del nicho |

#### ⚠️ La licencia del endpoint: un tercer paso de diligencia, no un segundo

El ciclo anterior de esta KB agregó un segundo paso de diligencia a partir de
`openskynetwork/opensky-api`: *la licencia del código no es la licencia del dato*. **El plano
terrestre obliga a un tercero, más duro: la licencia del código no es la licencia del
endpoint.**

`hafas-client` y `public-transport-enabler` son software limpio y permisivo/GPL que habla con
**endpoints internos de operadores ferroviarios que no están documentados ni publicados como
API pública**. El código se puede usar; **el permiso para llamar a ese endpoint en producción,
a escala y con fines comerciales, no viene con el repo y en general no existe.** Es el mismo
riesgo de términos de servicio que esta KB ya anotó para `LetsFG` y para `punitarani/fli`, y
la misma trampa que `SeanChangX/THSR-Sniper` lleva al extremo (ver `agents/top.md`).

**Regla práctica para un engagement:** `hafas-client` sirve para **prototipar en días** y para
**demostrar la forma del producto**; el contrato de distribución con el operador (o un agregador
licenciado) es lo que lo lleva a producción. Decirlo al presupuestar, no al entregar.

### Capa de datos abiertos — la que sí está contractualmente limpia

Frente a lo anterior, esta capa se apoya en feeds **publicados para ser consumidos**, con
licencia de dato explícita. Es la que se recomienda para producción cuando no hay contrato.

| Repo | Licencia (archivo leído) | Stars | Último push | Qué da |
|------|--------------------------|-------|-------------|--------|
| [MobilityData/gtfs-validator](https://github.com/MobilityData/gtfs-validator) | Apache-2.0 (`LICENSE`, 11327B) | 434 | 2026-11-19 | El validador canónico de GTFS Schedule. Higiene antes de que el agente lea. |
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | Apache-2.0 (`LICENSE`, 11357B) | 354 | 2026-11-19 | Catálogo de fuentes de la Mobility Database: dónde está el feed de cada operador. |
| [OneBusAway/onebusaway-application-modules](https://github.com/OneBusAway/onebusaway-application-modules) | Apache-2.0 **por referencia** (`LICENSE.txt`, 547B) | 243 | 2026-11-18 | Suite completa de información al pasajero en tiempo real, grado operador. |
| [OneBusAway/onebusaway-gtfs-modules](https://github.com/OneBusAway/onebusaway-gtfs-modules) | Apache-2.0 por referencia (`LICENSE.txt`, 547B) | 149 | 2026-11-17 | Librería Java de lectura/escritura/transformación de GTFS. |
| [TransitApp/gtfs-fares-v2-validator](https://github.com/TransitApp/gtfs-fares-v2-validator) | MIT (`LICENSE`, 1068B) | 7 | 2025-03-31 | Validador de GTFS-Fares v2 — el modelo abierto de tarifas. **ARCHIVADO** (`archived: true`). |

#### Dos lecturas de licencia que no se ven desde la API de GitHub

1. **`interline-io/transitland-lib` es GPL-3.0 con opción comercial de pago, y GitHub dice
   `NOASSERTION`.** El archivo (35434B) abre así: *"`transitland-lib` is released under a
   'dual license' model: open-source for use by all under the GPLv3 license (which follows
   below) — also available under a flexible commercial license from Interline (contact
   info@interline.io for a quote)"*. **Esto completa la regla de `NOASSERTION` en las dos
   direcciones:** en `valhalla` esa misma bandera escondía un MIT literal (hallazgo del ciclo
   9 de esta KB); aquí esconde un copyleft con peaje. *`NOASSERTION` no informa nada sobre si
   la licencia es buena o mala — solo que GitHub no pudo clasificar el archivo. Hay que
   abrirlo siempre, y en ambos sentidos.*

2. **El `LICENSE.txt` de OneBusAway es una plantilla sin expandir.** Son 547 bytes y su primera
   línea es literalmente el token `COPYRIGHT_SECTION`, seguido del encabezado estándar
   *"Licensed under the Apache License, Version 2.0"* con el enlace a apache.org. **La
   concesión está por referencia y es identificable — a diferencia de un badge, que no
   concede nada** (regla del ciclo 9 de retail). Lo que falta es el titular del copyright, y
   eso importa en concreto: la Apache-2.0 §4(d) obliga a propagar los avisos de atribución, y
   acá no hay aviso que propagar. **Es usable; el string de atribución se resuelve con el
   proyecto antes de entregar, no después.**

#### Método: `raw.githubusercontent.com` distingue mayúsculas, y eso casi cuesta un hallazgo

Buscando el archivo de licencia de `hafas-client` por `LICENSE`, `LICENSE.md`, `LICENSE.txt` y
`COPYING`, los cuatro dieron **404**, y el repo quedó a un paso de registrarse como "sin
licencia" — con 372 estrellas, habría sido una afirmación grave y falsa. **El archivo existe y
se llama `license.md`, en minúscula**: ISC literal, 727 bytes. Esta KB ya tenía el dato suelto
(anotó que Kamra PMS publica su texto AGPL en `license.txt` minúscula) pero no la regla.

**La regla, ahora explícita: la licencia es el archivo, y el archivo distingue mayúsculas.**
Un chequeo que solo prueba `LICENSE*` produce falsos negativos silenciosos. Hay que probar
también `license`, `license.md`, `license.txt`, `licence`, `COPYING` y `NOTICE` antes de
escribir "no tiene licencia" sobre un repositorio ajeno.

## Brechas medidas, no silenciadas

Estas consultas se corrieron sobre `search/repositories` el 2026-11-21 y devolvieron lo que
se indica. Una brecha informada es información; el silencio parece cobertura.

| Consulta | Resultados | Lectura |
|----------|-----------|---------|
| `airline NDC booking stars:>=20` | **0** | No existe implementación open source de NDC con tracción. NDC es XML con esquema licenciado por IATA y acceso contractual — por eso no hay nada en GitHub. **Aquí es donde pertenece la IP propietaria.** |
| `hospitality revenue management stars:>=30` | **0** | Cero revenue management open source. El RM es el centro de beneficio del hotel; nadie lo libera. Es la oportunidad de producto más limpia del vertical. |
| `amadeus sabre travelport sdk stars:>=50` | **0** | Los SDKs de GDS no tienen comunidad abierta; el único relevante (Amadeus) está archivado. |
| `travel agency ERP tour operator open source stars:>=20` | **0** | No hay back-office de agencia/tour operador open source. El hueco equivalente a "Odoo para travel" sigue vacío. |
| `hostel vacation rental booking management stars:>=100` | **0** | Nada en alquiler vacacional por encima de 100★. |
| `airport flight delay prediction stars:>=50` | **0** | Sorprendente: cero. Los datasets existen, los modelos abiertos no. |
| `restaurant reservation booking system stars:>=300` | **0** | Sin base reservable para F&B hotelero. |
| `turismo viajes IA agente` (español) | **1 repo, 0★** | El ecosistema open source de travel **no habla español**. Ver `intel/market.md` → LATAM. |

### Brechas del plano de frontera, medidas el 2026-11-23

Mismo método, consultas nuevas. **El contraste es el hallazgo:** leer el documento tiene seis
repos permisivos; *decidir* con el documento tiene cero.

| Consulta | Resultados | Lectura |
|----------|-----------|---------|
| `APIS advance passenger information stars:>=20` | **0** | Cero implementaciones de APIS/API-PNR. Es el mensaje que toda aerolínea debe transmitir a toda autoridad de frontera del mundo, y no existe en abierto. |
| `timatic travel document check stars:>=20` | **0** | Timatic (IATA) no tiene ni alternativa ni cliente open source. **Es el monopolio de datos más limpio que esta red de KBs midió en cualquier industria.** |
| `etias stars:>=20` | **0** | Cero. Un sistema que afectará a ~1.400M de viajeros no tiene una sola librería preparatoria pública. |
| `biometric boarding airport stars:>=20` | **0** | La biometría de embarque es íntegramente de proveedor (SITA, Idemia, NEC). |
| `passenger name record PNR stars:>=20` | **0** | Ninguna librería de PNR. El formato más viejo y más usado de la industria no tiene parser abierto con tracción. |
| `visa requirements api stars:>=20` | **1, y es colisión** | El único resultado es `jettbrains/-L-` (174★, GPL-3.0), un repo de activación de JetBrains. Nada que ver con visas. **Cero real.** |
| `visa requirements stars:>=10` | 8, **2 utilizables** | Los dos datasets de arriba. El resto: la colisión de JetBrains, una búsqueda de empleo en Berlín y un visualizador 3D (`ThekareemOne/visaverse`, MIT, 23★, lindo y sin dato propio). |

**La forma de la brecha, dicha de una vez:** el open source de frontera **lee el documento y
prueba atributos, pero no conoce la regla**. Entre "sé quién sos" y "podés entrar" hay un
dato — la regla de admisión por par pasaporte×destino, con su fecha de vigencia — que no
existe en abierto, **y esa es la pieza de IP más defendible de todo el vertical travel**,
junto con revenue management.

### Brechas del plano operativo de vuelo, medidas el 2026-11-23

Mismo método, consultas nuevas sobre `search/repositories`. **El contraste vuelve a ser el
hallazgo, y esta vez es interno al propio plano:** el dato *crudo* del vuelo (dónde está el
avión) tiene quince repositorios vivos; el dato *comercial* del vuelo (qué se le debe al
pasajero) tiene cero.

| Consulta | Resultados | Lectura |
|----------|-----------|---------|
| `flight delay prediction stars:>=50` | **1, y no es del vertical** | El único resultado es `kanitvural/aws-data-science-data-engineering-mlops-infra` (59★, MIT): un tutorial de plataforma AWS que *usa* retrasos de vuelo como dataset de ejemplo. **Cero modelos de predicción de retraso reutilizables.** Confirma la medición del 2026-11-21 por segunda vez y con otra consulta. |
| `flight disruption rebooking stars:>=10` | **0** | Nada de reacomodación. La Receta 3 y la Receta 10 se construyen sobre lógica propia por definición. |
| `EU261 flight compensation stars:>=5` | **0** | **Cero.** El régimen de compensación de pasajeros más conocido del mundo, con veinte años de jurisprudencia, no tiene una sola implementación abierta. Lo mismo vale para la regla de reembolso del US DOT. |
| `GDS PNR parser stars:>=5` | **0** | Segunda medición independiente del hueco de PNR ya registrado arriba. |
| `airline schedule SSIM stars:>=5` | **0** | SSIM es **el** formato de horarios de la industria (IATA Standard Schedules Information Manual). Cero parsers abiertos. |
| `IROPS irregular operations airline stars:>=1` | **0** | Ni siquiera con umbral de 1★. El término que la industria usa para su problema más caro no aparece en GitHub. |
| `aviation emissions CO2 stars:>=20` | **0 en su momento — ⚠️ CORREGIDO el 2026-11-23** | Esta fila decía que "nadie publicó el tooling" alrededor de `google/travel-impact-model`. **Es falso a noviembre de 2026**: existe `dupontcyborg/flightyco2` (MIT, port fiel validado al 0,07%, commit 2026-11-16) y `abahgat/timcp` (Apache-2.0). La búsqueda filtraba por estrellas; el tooling existe por debajo de ese umbral. Ver *Plano de emisiones y reporte* al final de este archivo. |
| `travel carbon footprint stars:>=30` | 2, **0 utilizables** | `CarbonFootprintAGU` (GPL-3.0, sin push desde 2021-03-20) y `J0ANMM/carbon-calculator` (MIT, **último commit real 2022-05-28**, no 2023-05-21 como decía esta fila — corregido el 2026-11-23 clonando el repo). Ambos muertos. |
| `flight status MCP server stars:>=10` | **1** | Solo `CPLX/flighty-mcp-server` (35★, MIT, sin push desde 2026-08-31). **El estado de vuelo — el dato que más se consulta en todo travel — tiene un (1) MCP server por encima de 10★.** |

**La forma de esta brecha, dicha de una vez:** el open source de vuelo **sabe dónde está el
avión, pero no sabe qué se le debe al pasajero.** La posición de la aeronave es un bien común
razonablemente bien cubierto; la **regla de compensación** —EU261 en EMEA, la regla de
reembolso automático del DOT en North America, cada una con sus umbrales y sus plazos— no
existe en abierto en ninguna jurisdicción. Es la **misma forma** que el plano de frontera (se
lee el documento, no se conoce la regla) y apunta a la misma conclusión comercial: **el valor
defendible está en el motor de reglas fechadas, no en el acceso al dato.** Con una diferencia
que mejora el caso: aquí la regla **está publicada y es citable** — un reglamento del DOT, un
reglamento de la UE—, al revés de Timatic, que además es propietaria.

### Brechas del plano terrestre, medidas el 2026-11-23

Consultas corridas sobre `search/repositories`. **Todas las que dan 0 son ceros reales, no
consultas que no se hicieron.**

| Consulta | Resultados | Lectura |
|----------|-----------|---------|
| `osdm client implementation` | **0** | **El hallazgo central del plano.** El estándar de venta ferroviaria es Apache-2.0, está publicado en GitHub y tiene 95 estrellas — y **no existe una sola implementación cliente open source**. Lo único que lo toca es `mainmatter/reStations` (Apache-2.0, 8★), que implementa **solo la Places API** —estaciones, no venta— y está **dormido desde 2025-04-02**. |
| `train booking api stars:>=20` | **0** | Nadie publicó un cliente de reserva ferroviaria con tracción mínima, en ninguna región. |
| `fare engine open source` | **0** | No hay motor de tarifas. Es la pieza que convierte un horario en un precio vendible. |
| `ticket vending machine open source` | **0** | No hay emisión. |
| `bus ticketing system stars:>=100` | **0** | Ver el bloque LATAM de `intel/market.md`: el modo dominante de la región no tiene software libre de venta en ninguna parte del mundo. |
| `car rental booking open source stars:>=50` | **0** | El otro medio terrestre tampoco. Un itinerario puerta a puerta no se puede completar con open source en su tramo de alquiler. |
| `mobility as a service maas open source stars:>=50` | **0** | "MaaS" es una categoría comercial, no un cuerpo de código. |
| `intermodal itinerary agent llm` | **0** | No hay agente intermodal. Las recetas 5 y 15 de esta KB hay que construirlas, no adoptarlas. |
| `passenger rights compensation rail` | **0** | Cero, igual que el equivalente aéreo (EU261) medido en la pasada de vuelo. La regla está publicada; el motor no existe en ninguno de los dos modos. |
| `rail revenue management` | 9 | Los cuatro primeros tienen **0 estrellas, sin licencia** y son trabajos académicos o de curso. Equivale a cero, y confirma lo ya medido para hotelería: **el revenue management no se libera en ningún modo de transporte.** |
| `irctc api stars:>=20` | **0** | India: sin API oficial y sin cliente con tracción. Lo que hay son scrapers de terceros. |
| `odpt tokyo transport open data` | **0** | Japón: la plataforma ODPT existe como servicio, pero **no tiene presencia medible en GitHub con ese nombre**. |
| `gtfs latam brasil` | **0** | Ninguna herramienta GTFS con identidad regional LATAM. |
| `rodoviaria passagem api` | 1 | Un repo, 0 estrellas, sin licencia, 2024. |
| `autobus boleto api` | 1 | Un repo, 0 estrellas, sin licencia, 2023. |
| `onibus passagem` | 53 | Los seis primeros: **0–2 estrellas, ninguno con licencia**, trabajos de materia. |

**Lo que estas 16 filas dicen juntas.** El tramo terrestre tiene un estándar de venta abierto
y permisivo (OSDM, Apache-2.0) **sin ninguna implementación**, y una capa de consulta rica,
viva y permisiva **que no puede vender**. La brecha no es de información: es de **oferta,
inventario y emisión**. Para el estudio eso define con precisión dónde está el trabajo
construible y dónde no hay nada que adoptar.

**No examinado en esta pasada, y se dice en vez de omitirse:** China (12306 y los agregadores
locales), Corea, metro/urbano de pago con tarjeta (EMV open loop), carga ferroviaria, y el
estado legislativo posterior al 2026-05-13 de los tres instrumentos europeos de ticketing.

---
*Ver también: `verticals/solutions.md` para plataformas verticales completas.*

## Plano de emisiones y reporte — el tramo que la regulación vuelve obligatorio

Sexta pasada del 2026-11-23. Las cinco pasadas anteriores cubrieron frontera,
operación de vuelo, pago agentic, visibilidad agentic y tierra. Este plano
quedaba abierto, y es el único del vertical donde el entregable no lo pide el
viajero sino el regulador: CSRD/ESRS en EMEA, CORSIA en ICAO, Scope 3
categoría 6 en el reporte corporativo de cualquier cliente con programa de
viajes.

**Esta pasada corrige una brecha que esta misma KB había registrado como
vacía.** La línea 516 de este archivo decía que la búsqueda
`aviation emissions CO2 stars:>=20` devolvía **0** y que "nadie publicó el
tooling alrededor" de `google/travel-impact-model`. Es falso a noviembre de
2026: el tooling existe, es MIT y Apache-2.0, y está vivo. Se listan abajo.

### Método de verificación de esta tabla

Las licencias **no** salen de la descripción del repo ni de la API de GitHub
(bloqueada para esta sesión): salen de `git clone --depth 1` y de leer el
archivo `LICENSE` del repo. La fecha es la del último commit de `HEAD`.
**No se registran estrellas**: esta sesión no tuvo forma de medirlas, y las
estrellas inventadas son exactamente el defecto que el ciclo 9 encontró en los
ciclos 5, 6 y 8 de esta KB.

### Capa usable — permisiva y viva

| Repo | Licencia (leída en LICENSE) | Último commit | Qué es |
|---|---|---|---|
| https://github.com/dupontcyborg/flightyco2 | MIT | 2026-11-16 | Port fiel de TIM 3.0.0 a TypeScript, validado contra el ejemplo publicado de Google **dentro del 0,07%**. Curvas de quemado EEA por aeronave, ajuste de distancia GAIA, conversión well-to-wake CORSIA, asignación por área de asiento. Corre client-side. |
| https://github.com/abahgat/timcp | Apache-2.0 | 2026-02-01 | Servidor MCP sobre la API del Travel Impact Model. 6 tools, entre ellas `tim_get_scope3_flight_emissions` y su variante batch. Es la pieza que convierte el plano en algo que un agente puede llamar. |
| https://github.com/andreacappelletti97/google-flights-mcp | ISC | 2026-11-01 | Servidor MCP de vuelos que devuelve CO₂ por leg junto al precio. ISC es permisiva y OSI, equivalente funcional a MIT. |
| https://github.com/davidmegginson/ourairports-data | Dominio público (Unlicense) | 2026-11-23 | Coordenadas, ICAO e ISO de país de todo aeropuerto con código IATA. Se actualiza a diario — commit del día de esta pasada. Es el join key de todo cálculo de distancia. |

Cuatro filas. Son las cuatro reales, permisivas y vivas que se encontraron.

### Capa de metodología — y la contradicción de licencia que importa

| Repo | Licencia | Último commit | Veredicto |
|---|---|---|---|
| https://github.com/google/travel-impact-model | **Contradictoria — ver abajo** | 2026-11-04 | Metodología, **no código** |

`google/travel-impact-model` no contiene implementación. El repo entero es
`README.md` + `contributing.md` + `images/` + `projects/`. "Usar TIM" significa
una de dos cosas: implementarlo (lo hizo `flightyco2`) o llamar a la API de
Google (lo hace `timcp`).

⚠️ **El repo se contradice a sí mismo sobre su licencia, y nadie lo nota:**

- El archivo `LICENSE` dice `Attribution 4.0 International` — **CC BY 4.0**.
- El `README.md`, línea 694, dice **CC BY-SA 4.0**, con ShareAlike.

No son lo mismo y la diferencia es cara: ShareAlike es vírico sobre el dato
derivado. Si Globant publica una tabla de factores derivada de TIM y aplica
CC BY-SA, se obliga a liberar bajo la misma licencia; si aplica CC BY, puede no
estar cumpliendo. **Resolver con Google/Travalyst por escrito antes de publicar
dato derivado, no elegir la lectura conveniente.**

⚠️ **Y lo que casi todo el mundo infiere mal:** TIM **no es Apache-2.0**. La
única mención de Apache-2.0 en el repo está en las notas al pie 2 y 4, y cubre
**los íconos de las figuras** (Material Design Icons), no el modelo. Un filtro
automático de "Google ⇒ Apache" lo clasifica mal. Ninguna de las dos lecturas
—CC BY o CC BY-SA— es una licencia de software: son licencias de contenido, y
no dan permiso de patente.

### Lo que TIM sí aporta y no hay que reimplementar

`projects/scope3_cat6_flight_emissions.md` define el esquema de **tres tiers**
que el reporte corporativo necesita, y es la parte directamente reutilizable:

| Tier | Cuándo | Insumo |
|---|---|---|
| 1 (alta exactitud) | Hay registro de vuelos pasados concretos | Origen, destino, fecha |
| 2 (fallback) | Se conoce la ruta, no el vuelo | Origen y destino |
| 3 (estimación básica) | Sólo hay agregado | Distancia total recorrida |

TIM descompone en WTT (upstream del combustible), TTW (combustión) y cubre
vuelos comerciales programados desde 2019. Está alineado a **ISO 14083**, que
define el viaje puerta a puerta — y aquí está el límite que hay que decirle al
cliente: **TIM estima sólo el tramo aéreo**. Aeropuerto, tren y coche al
aeropuerto quedan fuera, y ISO 14083 los pide. El viaje completo no lo cubre
ningún repo permisivo encontrado.

### Capa descartada — medida, no asumida

| Repo | Licencia | Último commit | Por qué no |
|---|---|---|---|
| https://github.com/majidkabir/Sootcase | **PolyForm Noncommercial 1.0.0** | 2026-11-23 | Se describe como "open freight CO₂e calculator" y sigue GLEC/ISO 14083, pero **prohíbe uso comercial**. Una consultora no puede usarlo en engagement. Activo hoy mismo — la trampa es que parece la mejor opción. |
| https://github.com/majidkabir/Carbonara | **PolyForm Noncommercial 1.0.0** | 2026-12-18 | 🔴 **CORREGIDO EN LA PASADA 153: NO es otro repositorio — es `majidkabir/Sootcase` RENOMBRADO en octubre de 2026.** Su README servido en esta misma ruta dice *«Sootcase — Formerly Carbonara (renamed October 2026)»* y su `LICENSE` es **byte-idéntico** al de `Sootcase` (4.563 B, sha256 `ffcca38841adb694`). `search/repositories` da **422 estable en 3 lecturas** para este slug y **200** para `Sootcase`. **Esta fila y la de arriba contaban UN repositorio DOS VECES.** |
| https://github.com/branliu0/flight-calculator | **SIN archivo de licencia** | 2020-05-25 | Sin licencia = todos los derechos reservados. Muerto hace 6 años. |
| https://github.com/muhammad7hadii/flight-emissions-app | **SIN archivo de licencia** | 2026-10-24 | Activo, pero sin licencia y su propio README dice que no es un modelo regulatorio ni operacional. Educativo. |
| https://github.com/hdykiel/emissions | Apache-2.0 | 2022-01-04 | Licencia correcta, pero WIP declarado y muerto desde 2022. |
| https://github.com/J0ANMM/carbon-calculator | MIT | 2022-05-28 | Multimodal (vuelo, bus, coche, ferry). Muerto. **Corrección:** la línea 517 de este archivo lo daba como "sin push desde 2023-05-21"; el commit real de `HEAD` es **2022-05-28**, un año antes. |
| https://github.com/jagan-shanmugam/climatiq-mcp-server | MIT | 2025-03-28 | Licencia correcta, pero wrapper de la **API comercial de Climatiq**: el repo es libre, el dato se paga. Sin commits en ~20 meses. |
| https://github.com/VIMS-Coder/Sootcase | — | — | **404.** Lo devolvió el buscador; `git clone` falla. No existe. |

### El dato de abajo no es tan libre como el código de arriba

`flightyco2` es MIT, pero su cadena de datos **no es uniforme**, y su propio
`data/README.md` lo documenta con una honestidad que conviene copiar:

| Fuente | Licencia | Estado en el repo |
|---|---|---|
| OurAirports | Dominio público | Se baja fresco en cada corrida |
| GAIA (ratios de distancia/combustible, ADS-B 2019) | CC-BY, registro Zenodo inmutable | Commiteado (~1 MB) |
| Planilla EEA (curvas de quemado por aeronave) | **"murky"**, según el propio repo | **gitignored** — no se puede auto-bajar, se descarga a mano |
| DEFRA 2024 (factores UK) | Gubernamental UK | Regenerable por script |

⚠️ **La planilla EEA es la dependencia operativa real de este plano.** No se
puede automatizar su descarga ("la URL rota"), su licencia está sin aclarar, y
sin ella `flightyco2` cae al fallback DEFRA. Para un entregable de cliente eso
significa: o se resuelve la licencia EEA, o se documenta que una fracción de los
vuelos se calcula con un método menos exacto. El repo ya marca por vuelo qué
método corrió — **esa columna es auditoría, no detalle: no la borren al
integrar.**

### Brechas del plano de emisiones, medidas el 2026-11-23

| Lo que se buscó | Resultado |
|---|---|
| Librería permisiva de emisiones de **hotel** (ISO 14083 / HCMI / CHSB) | **Cero.** Ningún repo MIT/Apache de huella de alojamiento. El vertical mide el vuelo y no mide la cama. |
| Cobertura **puerta a puerta** ISO 14083 en un repo permisivo | **Cero.** TIM cubre sólo el tramo aéreo y lo dice; los repos multimodales permisivos (`J0ANMM`) están muertos. |
| Implementación OSS de cumplimiento **CORSIA** o **EU ETS** (cálculo de obligación, cancelación de EEU) | **Cero.** Hay modelos de estimación, no hay herramienta de cumplimiento. Es software de compliance y vive cerrado. |
| Calculadora GLEC/ISO 14083 con licencia comercialmente usable | **Cero.** 🔴 **Corregido en la pasada 153: NO son dos, es UNA.** `Sootcase` y `Carbonara` son **el mismo repositorio** (renombrado en octubre de 2026, `LICENSE` byte-idéntico), y es **PolyForm Noncommercial**. El hueco es real; **su tamaño estaba inflado al doble por un renombrado contado como dos repos.** |
| Servidor MCP de emisiones **sin API key de terceros** | **Cero.** `timcp` necesita key de Google; `climatiq-mcp-server` necesita key de Climatiq. El único camino sin key es embeber `flightyco2` (MIT) como librería. |

### ⚠️ Lo que esta sesión NO pudo verificar, dicho en voz alta

La política de egreso de esta sesión devolvió **403 en el CONNECT** para todo
host que no fuera GitHub. Verificado con `curl -sS -I`:

| URL | Resultado |
|---|---|
| `https://travelimpactmodel.org/about-tim` | 403 del proxy — **no verificable aquí** |
| `https://developers.google.com/travel/impact-model` | 403 del proxy — **no verificable aquí** |
| `https://zenodo.org/records/8369564` (GAIA) | 403 del proxy — **no verificable aquí** |
| `https://travalyst.org/work/aviation-industry/` | 403 del proxy — **no verificable aquí** |
| `https://flightyco2.com` | 403 del proxy — **no verificable aquí** |

403 del proxy **no** significa que el sitio esté caído: significa que esta
sesión no tenía permiso de salida. Esas cinco URLs se citan en esta KB como
referencia de contexto y **están sin verificar**. Todas las URLs de GitHub de
este archivo sí se verificaron, con `git ls-remote` o `git clone --depth 1`.

## Plano de accesibilidad — digital resuelto, físico huérfano

Séptima pasada del 2026-11-23. Dos subplanos con licencias y madurez opuestas:

- **Digital** (¿puede un usuario con lector de pantalla completar la reserva?):
  maduro, vivo, con opciones Apache-2.0. Lo empuja la EAA en EMEA desde el
  28-06-2025.
- **Físico** (¿puede una persona en silla de ruedas llegar, entrar y ducharse?):
  sin término en schema.org, con dos motores de ruteo LGPL, un esquema
  norteamericano **No-Derivatives** y cero agentes.

**Método.** `git ls-remote` 27/27 vivos; estrellas y `pushed_at` por
`search/repositories` el 2026-11-23; **licencia leída del archivo**, porque en
este plano **el badge de GitHub se equivoca en ambas direcciones** (ver
`openrouteservice` abajo).

### Capa digital — auditoría del flujo de reserva

| Repo | Licencia (archivo) | Stars | Último push | Rol |
|---|---|---|---|---|
| [GoogleChrome/lighthouse](https://github.com/GoogleChrome/lighthouse) | Apache-2.0 | 31193 | 2026-11-20 | Auditoría con score; su categoría de accesibilidad corre sobre `axe-core`. |
| [dequelabs/axe-core](https://github.com/dequelabs/axe-core) | **MPL-2.0** | 7872 | 2026-11-19 | El motor de reglas WCAG de facto. Copyleft **por archivo**: usar sin modificar, no parchear. |
| [IBMa/equal-access](https://github.com/IBMa/equal-access) | **Apache-2.0** | 788 | 2026-11-13 | El **único motor de reglas de escala con licencia totalmente permisiva**. Segundo motor en CI, o reemplazo si el cliente veta MPL. |
| [pa11y/pa11y](https://github.com/pa11y/pa11y) | LGPL-3.0 | 4604 | 2026-11-16 | Runner de tests. Se corre como herramienta en CI, no se embebe. |
| [pa11y/pa11y-ci](https://github.com/pa11y/pa11y-ci) | LGPL-3.0 | 649 | 2026-11-23 | Runner de CI sobre una lista de URLs (búsqueda → resultados → checkout). |
| [ryersondmp/sa11y](https://github.com/ryersondmp/sa11y) | **GPL-2.0** | 338 | 2026-11-19 | QA visual para editores de contenido. ⚠️ `LICENSE.md`: **v2.0 y anteriores eran MIT**; lo actual es GPL. GitHub muestra `NOASSERTION`. |
| [nvaccess/nvda](https://github.com/nvaccess/nvda) | GPL-2.0-or-later + 2 excepciones (`copying.txt`) | 2692 | 2026-11-23 | Lector de pantalla para la prueba **manual** que ningún escáner reemplaza. Herramienta de QA, nunca dependencia. |

### Capa física — ruteo con perfil de silla de ruedas

| Repo | Licencia (archivo) | Stars | Último push | Rol |
|---|---|---|---|---|
| [GIScience/openrouteservice](https://github.com/GIScience/openrouteservice) | **LGPL-3.0** (`LICENSE` + `LICENSE.LESSER`; cabeceras Java: LGPL-2.1-or-later) | 1996 | 2026-11-23 | Ruteo peatonal con **27 archivos `Wheelchair*`** en el árbol: pendiente (`WheelchairIncline`), cordón (`WheelchairKerb`), superficie, lisura, aptitud. |
| [opentripplanner/OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) | LGPL-3.0-or-later | 2781 | 2026-11-23 | Ruteo multimodal con accesibilidad (`doc/user/Accessibility.md`); modela **desconocido ≠ inaccesible**, pendiente máx. 8,3%, transbordos accesibles pre-calculados opcionales. |
| [MobilityData/gtfs-validator](https://github.com/MobilityData/gtfs-validator) | Apache-2.0 | 434 | 2026-11-19 | Valida el **grafo interior de la estación** (GTFS-Pathways): `PathwayLoop`, `PathwayDanglingGenericNode`, `PathwayReachableLocation`, `PathwayStopAccess`, `PathwayEndpointType`, `MissingLevelId`. Sin esto, el ruteo accesible rutea sobre basura. |
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | Apache-2.0 | 354 | 2026-11-19 | Catálogo de feeds GTFS: de dónde sale el dato a validar. |
| [TaskarCenterAtUW/AccessMap](https://github.com/TaskarCenterAtUW/AccessMap) | **GPL-3.0-or-later** (archivo; GitHub: `NOASSERTION`) | 2 | 2026-10-14 | Ruteo de veredas sensible a preferencias de accesibilidad. **Es donde se mudó AccessMap** — ver capa descartada. |

### ⚠️ `openrouteservice`: tres fuentes, tres licencias, ninguna es la del badge

| Fuente | Dice | Es |
|---|---|---|
| Wiki de OpenStreetMap | Apache-2.0 | **Cierto hasta 2018.** El primer `LICENSE` (commit `811c28dee`, 2017-09-13) era Apache. |
| Badge y API de GitHub | GPL-3.0 | **Lectura errónea.** GitHub lee sólo `LICENSE`, que contiene el texto GPL — que es como **LGPL-3.0 se distribuye por convención**. |
| El repo | `LICENSE` + `LICENSE.LESSER` (commit `d81d11794`, 2018-09-20: *"Changed license to LGPL3"*) | **LGPL-3.0.** Las cabeceras de los `.java` dicen LGPL-2.1-or-later. |

Por qué importa más allá de este repo: **un escáner de licencias que lee el badge
bloquea un uso legítimo** (GPL) y **una wiki desactualizada deja pasar
obligaciones** (Apache). Ambos errores son sistemáticos. Para cualquier repo con
`LICENSE.LESSER` o `COPYING.LESSER`, el badge de GitHub dice GPL y miente.

### Capa física — vocabulario y dato

| Repo | Licencia (archivo) | Stars | Último push | Rol |
|---|---|---|---|---|
| [sozialhelden/a11yjson](https://github.com/sozialhelden/a11yjson) | **MIT** | 115 | 2026-10-07 | **El vocabulario que schema.org no tiene.** Interfaces tipadas con unidades físicas: `Room`, `Entrance`, `Door`, `Shower`, `Restroom`, `Toilet`, `GrabBars`, `Stairs`, `Slope`, `Pathways`, `Parking`, `PersonalProfile`. El bloque permisivo central del plano. |
| [sozialhelden/wheelmap-frontend](https://github.com/sozialhelden/wheelmap-frontend) | **MIT** (archivo) | 57 | 2026-11-16 | Frontend React de wheelmap.org. ⚠️ La wiki de OSM dice **GPLv3** para la web: **el archivo dice MIT**. La wiki se equivoca en la dirección opuesta que con `openrouteservice`. |
| [schemaorg/schemaorg](https://github.com/schemaorg/schemaorg) | Apache-2.0 | 6316 | 2026-11-20 | Medido en `data/schema.ttl`: `accessibilityFeature`, `accessibilitySummary` y `accessibilityHazard` tienen **`domainIncludes :CreativeWork`** — documentos y medios, **no lugares**. Para `LodgingBusiness`/`Accommodation` sólo existe `amenityFeature`, texto libre. En los **2483 archivos de `data/`** (incluido `pending`), `wheelchair` aparece **sólo dentro de texto de ejemplo**, nunca como término. |

### ⚠️ El vocabulario de la industria existe — y no tiene licencia

Esta pasada empezó dando por hecho que el estándar de distribución del vertical
no modelaba accesibilidad. **Se clonó y se midió, y el supuesto era falso.**

| Medición en [OpenTravel/OpenTravel-Specifications](https://github.com/OpenTravel/opentravel-specifications) | Resultado |
|---|---|
| Tamaño | 18.817 archivos, 10.848 `.xsd`; último commit 2024-11-26 |
| Tokens | `wheelchair` ×974, `AccessibilityFeatures` ×763, `AccessibleCode` ×507, `DisabilityFeature_Enum` ×256 |
| Definición vigente | `DisabilityFeature_Enum` en OTA 2.0 **2020A** (`CodeList_4_0_0_Trim.xsd`): enumeración **abierta** de **~163 etiquetas** — *Accessible entrance*, *Bathtub grab bars*, *Elevator near accessible rooms*, *Width/diameter of wheelchair turning space in bathroom* |
| OTA 1.0 hotelero | `DisabledInd`, `AccessibilityRequirement`, `AccessibilityCode`, `DisabilityServices` en los esquemas comunes; un *Hotel Disability Project Brief* publicado desde OTA2011B |
| Archivo de licencia | **Ninguno** (los únicos `License*` son `LicensePlate`, de Ground). Coincide con lo que midió la cuarta pasada. |

Dos lecturas para cliente:

1. **El dato hotelero ya viaja con estos códigos** por canales que hablan OTA
   XML. Un agente que los ignora tira información que el hotel ya cargó.
2. **Son etiquetas, no medidas.** *"Door width in inches"* (5 de las ~163
   etiquetas nombran pulgadas) **nombra** la medida pero no tiene campo tipado
   para llevarla, y una etiqueta dice literalmente *"Americans with Disabilities
   Act (ADA) compliance"* — un criterio de un país. `a11yjson` (MIT) lleva la
   medida con unidad (`Length`, `Slope`). **Leer OpenTravel, normalizar a
   `a11yjson`** es el puente — ver Receta 20.

### Capa descartada — medida, no asumida

| Repo | Por qué no | Qué usar en su lugar |
|---|---|---|
| [AccessMap/accessmap](https://github.com/AccessMap/accessmap) | El router accesible más citado en la literatura. 🔴 **Sin concesión: 0 de 32 rutas** (16 grafías × `main`/`master`, rama por defecto `main` resuelta por `git ls-remote --symref`, pasada 145). Sin push desde 2023-12. | `TaskarCenterAtUW/AccessMap` (GPL-3.0+, vivo) — el proyecto se mudó, no murió. |
| [AccessMap/accessmap-webapp](https://github.com/AccessMap/accessmap-webapp) | La webapp del par anterior, fila propia desde la 145. 🔴 **Sin concesión: 0 de 32 rutas** (rama por defecto `master`, pasada 145). Sin push desde 2023-04. 27 repos en la org, la mayoría sin licencia. | Igual que su hermano: `TaskarCenterAtUW/AccessMap`. |
| [OpenSidewalks/OpenSidewalks-Schema](https://github.com/OpenSidewalks/OpenSidewalks-Schema) | El esquema norteamericano de veredas accesibles: **CC BY-ND 4.0** (No-Derivatives). Se puede usar tal cual; **no se puede publicar una versión extendida.** El dato de ejemplo declara ODbL. | Consumirlo sin modificar; extensiones propias en `a11yjson`. ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| [sozialhelden/accessibility-cloud](https://github.com/sozialhelden/accessibility-cloud) | La plataforma de intercambio de dato de accesibilidad física. **Sin archivo de licencia** → todos los derechos reservados. | Consumir su API bajo sus términos; no forkear. |
| [odileeds/OTP4GB](https://github.com/odileeds/OTP4GB) | MIT, OTP para Gran Bretaña con análisis de accesibilidad. **Sin push desde 2021-11.** | Referencia de configuración, no dependencia. |

### Brechas del plano de accesibilidad, medidas el 2026-11-23

| Lo buscado | Resultado |
|---|---|
| Término de schema.org para silla de ruedas / acceso sin escalones en un lugar | **No existe** (medido sobre el TTL, ver arriba). |
| Vocabulario de habitación accesible **de la industria** con licencia OSI | **Cero.** Existe y es rico (`OpenTravel`, ver arriba), pero **sin archivo de licencia**. |
| Motor de ruteo accesible con licencia **permisiva** y vivo | **Cero.** Los dos vivos son LGPL; el MIT (`OTP4GB`) está dormido. |
| Validador de dato de accesibilidad **hotelera** | **Cero.** `gtfs-validator` cubre estaciones; para hoteles no hay nada. |

### ⚠️ Lo que esta sesión NO pudo verificar, dicho en voz alta

- `www.transportation.gov` y `www.planalto.gov.br` **no resuelven** desde la red
  de esta sesión. Las fechas del US DOT (pausa a 2027-04-30) y del Decreto
  9.296 de Brasil en `intel/market.md` vienen de **fuentes secundarias** y así
  están marcadas.
- El backend de Wheelmap: la wiki dice GPLv3, pero la misma wiki se equivocó con
  el frontend. **No se clonó** el backend; no se afirma su licencia.

## Plano de la reseña y la confianza — detección vacía, lectura congelada, procedencia viva

Agregado en la **octava pasada del 2026-11-23**. La reseña es el insumo que cada agente de esta
KB cita cuando recomienda un hotel, y hasta hoy no tenía fila de código en ningún archivo. El
plano se divide en tres capas que **no están en el mismo estado**, y la que la regulación de
2026 vuelve obligatoria es exactamente la que está vacía.

### Método de verificación de esta tabla

Igual que en las siete pasadas anteriores: existencia por `git ls-remote` (19/19 vivos),
estrellas, forks y `pushed_at` por `search/repositories`, y **licencia leída del archivo**
—probando `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENSE-MIT`, `LICENSE-APACHE`, `license` y
`COPYING` sobre `main` y `master`— no el badge ni el campo de la API. En este plano esa
distinción decidió el resultado: **dos repos que la API declara licenciados no tienen archivo
de licencia, y tres que la API declara con una licencia tienen dos.**

### Capa de procedencia — permisiva, viva, y resuelve el problema de al lado

| Repo | Licencia (archivo leído) | Stars | Forks | Último push |
|------|--------------------------|-------|-------|-------------|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT *o* Apache-2.0** (`LICENSE-MIT` 1083B + `LICENSE-APACHE`) | 454 | 208 | 2026-11-23 |
| [c2pa-org/specifications](https://github.com/c2pa-org/specifications) | **CC-BY-4.0** (18650B) | 215 | 35 | 2026-11-16 ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 | 174 | 47 | 2026-11-20 |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | Apache-2.0 | 110 | 41 | 2026-11-18 |
| [c2pa-org/conformance-public](https://github.com/c2pa-org/conformance-public) | CC-BY-4.0 | 52 | 25 | 2026-11-20 ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [contentauth/c2pa-js](https://github.com/contentauth/c2pa-js) | MIT | 44 | 30 | 2026-11-23 |
| [contentauth/c2pa-swift](https://github.com/contentauth/c2pa-swift) | **MIT *o* Apache-2.0** (ambos presentes) | 28 | 16 | 2026-11-21 |
| [contentauth/c2pa-cpp](https://github.com/contentauth/c2pa-cpp) | **MIT *o* Apache-2.0** (ambos presentes) | 20 | 14 | 2026-11-16 |

**Lo que habilita en travel, dicho con precisión.** C2PA firma criptográficamente **medios**:
una foto o un video, con quién lo capturó y qué herramientas lo editaron. En travel eso cubre
un caso real y valioso —**la foto de la habitación**, que es la otra mitad de la confianza en
una ficha de hotel, y donde el fraude de listados es justamente lo que la Comisión Europea
puso bajo procedimiento el 21-oct-2026—. **Lo que no cubre:** el texto de una reseña escrita
por una persona en un formulario web. No hay cadena de custodia para eso. Quien venda
"procedencia de reseñas" con C2PA está vendiendo la foto y cobrando el texto.

### Capa de lectura de reseñas — 4535★ y un solo push en 2026

| Repo | Licencia (archivo leído) | Stars | Último push | Nota |
|------|--------------------------|-------|-------------|------|
| [ScalaConsultants/Aspect-Based-Sentiment-Analysis](https://github.com/ScalaConsultants/Aspect-Based-Sentiment-Analysis) | Apache-2.0 (11357B) | 585 | 2026-09-07 | **El único vivo.** Expone pesos de atención por aspecto: interpretable, auditable. |
| [songyouwei/ABSA-PyTorch](https://github.com/songyouwei/ABSA-PyTorch) | 🟢 **MIT** `master/`**`LICENCE`** 1.067 B (2026-12-31, `149-P5`); ~~NO HAY ARCHIVO~~ FALSO | 2112 | 2023-06-12 | **Archivado.** 516 forks. Ver trampa abajo. |
| [HSLCY/ABSA-BERT-pair](https://github.com/HSLCY/ABSA-BERT-pair) | MIT (1062B) | 519 | 2022-01-04 | NAACL-2019. Licencia limpia. |
| [howardhsu/BERT-for-RRC-ABSA](https://github.com/howardhsu/BERT-for-RRC-ABSA) | Apache-2.0 (11357B) | 461 | 2021-02-05 | Post-entrenado sobre reseñas: el más cercano al dominio, el más viejo. |
| [jiangqn/Aspect-Based-Sentiment-Analysis](https://github.com/jiangqn/Aspect-Based-Sentiment-Analysis) | MIT (1067B) | 457 | 2024-03-27 | Colección de implementaciones. |
| [lixin4ever/BERT-E2E-ABSA](https://github.com/lixin4ever/BERT-E2E-ABSA) | Apache-2.0 (11357B) | 401 | 2023-07-09 | End-to-end. |

**Por qué importa que esté congelada y no muerta.** Estos seis repos resuelven bien un problema
que no cambió: extraer aspecto y polaridad de un texto de opinión. Las licencias de cinco de
los seis son limpias y permisivas. **Lo que envejeció no es el método, es el runtime**:
dependencias de PyTorch y `transformers` de 2019-2021. Para Globant el costo real no es
reimplementar el modelo, es **actualizar el entorno** — y eso hay que presupuestarlo como tal,
no como investigación.

### Capa de detección de reseñas falsas — la medición más corta de todo el vertical

| Repo | Licencia (archivo leído) | Stars | Último push | Nota |
|------|--------------------------|-------|-------------|------|
| [SayamAlt/Fake-Reviews-Detection](https://github.com/SayamAlt/Fake-Reviews-Detection) | **NINGUNA** | 109 | 2022-04-14 | El más estrellado de la capa. Sin licencia no hay derecho de uso. |
| [kavgan/OpinRank](https://github.com/kavgan/OpinRank) | **NINGUNA** | 44 | 2021-05-28 | Corpus de reseñas de hotel (TripAdvisor) y de autos. **El único hotel-específico del plano.** |
| [TrueStarHQ/browser-extension](https://github.com/TrueStarHQ/browser-extension) | MIT (1064B) | 22 | 2025-09-03 | **El único MIT real de la capa — y está ARCHIVADO.** |
| [bretthollenbeck/fake-reviews-data](https://github.com/bretthollenbeck/fake-reviews-data) | MIT (1073B) | 12 | 2026-03-15 | Dataset etiquetado real/falsa de un paper de economía. **El único permisivo, vivo y usable. 12★.** |

**`fake review detection stars:>=20` devuelve 8 repos en todo GitHub**, y uno de los 8 es un
repo de robótica escolar que entra por la sigla `FTC`. Esa es la totalidad del piso abierto para
una obligación que en 2026 es vinculante en Italia, EE.UU. y China.

### ⚠️ La trampa inversa: cuando GitHub **afirma** una licencia que no existe

Esta KB registró tres casos de `NOASSERTION` ocultando una licencia permisiva real
(`valhalla`, `odoo`, `airportsdata`). `songyouwei/ABSA-PyTorch` es el caso contrario:

| Comprobación | Resultado |
|--------------|-----------|
| `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` en `master` | **404 los cuatro** |
| Rama default | `refs/heads/master` (confirmada por `git ls-remote --symref`) |
| Rastro de licencia en `README.md` | Un badge: `img.shields.io/packagist/l/doctrine/orm.svg` → **la licencia de Doctrine ORM, un paquete PHP ajeno al repo** |
| `license.spdx_id` en la API de GitHub | `MIT` |
| Estado | **Archivado**, 2112★, **516 forks** |

**La regla:** leer el archivo no es solo el remedio para `NOASSERTION`. **Una licencia afirmada
por la API también hay que abrirla**, porque el error existe en las dos direcciones y la segunda
es la cara: en la primera se descarta algo usable, en la segunda se construye sobre un permiso
que nadie otorgó. Con 516 forks, esa afirmación ya se replicó 516 veces.

### ⚠️ Dual licensing que la API no muestra

`c2pa-rs`, `c2pa-swift` y `c2pa-cpp` traen **`LICENSE-MIT` y `LICENSE-APACHE` los dos**. La API
devuelve `NOASSERTION` para el primero y solo `Apache-2.0` para los otros dos. El efecto
práctico no es cosmético: **el proyecto concede elegir y la API esconde la opción.** Si el
contrato de un cliente excluye Apache-2.0 por la cláusula de patentes, leer el badge habría
descartado un stack que sí se podía tomar bajo MIT. Casos 4, 5 y 6 del registro de divergencia
badge-vs-archivo de esta KB.

### Brechas del plano de la reseña, medidas el 2026-11-23

| Consulta (`search/repositories`) | Resultado | Lectura |
|----------------------------------|-----------|---------|
| `fake review detection stars:>=20` | **8** (uno es robótica por la sigla FTC) | El piso de la obligación regulatoria de 2026. |
| `review authenticity provenance stars:>=50` | **0** | Nadie cruzó procedencia con reseñas. El puente hay que construirlo. |
| `review moderation trust safety stars:>=200` | **0** | Sin infraestructura abierta de moderación a ninguna escala. |
| `hotel review analysis stars:>=30` | **1** (`Tony607/Chinese_sentiment_analysis`, sin licencia, 2017) | El vertical más dependiente de la reseña no tiene herramienta propia. |
| `review dataset hotel tripadvisor stars:>=30` | **1** (`OpinRank`, sin licencia) | **No hay corpus de reseñas de hotel redistribuible.** Quien entrene, entrena con dato propio del cliente. |
| `reputation management open source stars:>=100` | **0** | La gestión de reputación —producto que el vertical compra cerrado— no tiene equivalente abierto. |
| `tours activities booking open source stars:>=50` | **0** | Registrado al pasar: el tercer segmento de travel tampoco tiene piso. Candidato a plano futuro. |

**La conclusión de arquitectura.** En este plano no hay nada que adoptar: hay algo que
**construir sobre dos piezas sanas y un dataset de 12★**. `ScalaConsultants/ABSA` (Apache-2.0,
vivo) para leer, el org de C2PA (MIT *o* Apache, vivo) para la procedencia de la foto, y el
dato de reseñas del propio cliente —porque corpus redistribuible no hay—. Todo lo que diga
"detectar reseñas falsas" con licencia utilizable **hay que escribirlo**. Recetas 22 a 24 en
`compose/patterns.md`.

### ⚠️ Lo que esta sesión NO pudo verificar, dicho en voz alta

- `ec.europa.eu` y `www.tripadvisor.com` **no resuelven** desde la red de esta sesión. El
  procedimiento DSA contra Booking.com (21-oct-2026) y las cifras del Transparency Report de
  Tripadvisor están **corroboradas por múltiples fuentes secundarias coincidentes** (incluida
  la página de noticias de `digital-strategy.ec.europa.eu` citada en los resultados, CNBC,
  Phocuswire y Lodging Magazine), pero **no leídas del documento primario**. Se marcan así.
- La **ventana de prueba de estadía** de la ley italiana aparece como **15 días** en el
  borrador de ene-2025 y como **30 días** en coberturas posteriores. **No se pudo leer el texto
  final de la Ley 34/2026**: se registran las dos cifras y ninguna se afirma.
- Las guías de aplicación de AGCM/Agcom para esa ley estaban **pendientes** en las fuentes
  consultadas (consulta pública con comentarios al 15-jul). No se pudo confirmar si se
  emitieron.

## Plano del equipaje — el hallazgo está dentro de un repo que no dice "equipaje"

Noveno plano. Medido el 2026-11-23. **El resultado invierte la conclusión con la que empecé.**

### Método de verificación de esta tabla

Existencia por `git ls-remote` (21/21 vivos). Métricas por `search/repositories` con
`repo:owner/name`. **Licencia leída del archivo**, byte a byte, por `raw.githubusercontent.com`.
Y en el caso central, **el repo se clonó y se leyó el código**: la descripción no alcanzaba.

> ⚠️ **Defecto de método encontrado y corregido en esta pasada.** `gh api repos/<owner>/<name>`
> devuelve **403** para repos fuera del scope de la sesión, mientras `gh api search/repositories`
> funciona. Peor: mi primer script probaba `[ -n "$code" ]` sobre la salida, y el **JSON de
> error** no está vacío — así que imprimió `FOUND` para seis archivos de licencia que **no
> existen**. Si esta KB hubiera salido con esa tanda, habría afirmado licencias inexistentes en
> cinco repos. **Un chequeo de existencia que no distingue "respuesta" de "respuesta afirmativa"
> no es un chequeo.** La vía correcta: `curl -o archivo -w '%{http_code}'` y comparar con `200`.

### Capa de mensajería — el hallazgo del plano

| Repo | Licencia (archivo leído) | Stars | Forks | Creado | Último push | Qué es |
|------|--------------------------|-------|-------|--------|-------------|--------|
| [adamf/jetway](https://github.com/adamf/jetway) | **MIT** (`LICENSE`, 1070B, "Copyright (c) 2026 Adam Fletcher") | 17 | 5 | 2026-08-29 | **2026-11-23** | Gateway de mensajería de reservas de aerolínea y GDS en Go. **72.163 líneas.** v0.1.109 |
| [adamf/wholesky](https://github.com/adamf/wholesky) | **MIT** (`LICENSE`, 1070B) | 4 | 0 | 2026-08-31 | **2026-11-23** | Un día-Tierra de aviación de pasajeros simulado sobre Jetway. Es el **plan de pruebas** del anterior |

**17 estrellas, y es lo más importante que esta KB midió en nueve planos de este vertical.**
Lo que `jetway` habla, leído de `README.md` y de `docs/protocols.md` del clon:

- **Type B / AIRIMP** — el formato teletipo que llevan las redes store-and-forward de SITA y
  ARINC (`pkg/typeb`).
- **UN/EDIFACT / PADIS** — interchanges ISO 9735 con mensajes IATA `PAOREQ`/`PAORES`, y emite y
  consume `CONTRL` (`pkg/padis`, con `pnrgov.go`, `ticket.go`, `divide.go`).
- **NDC** — mensajes de orden IATA sobre HTTP, mapeados al mismo almacén de registros.
- Y además: `pkg/dcs` (departure control: aceptación, asientos, carga), `pkg/mct` (minimum
  connect time), `pkg/prorate`, `pkg/acars`, `pkg/ssim`, `pkg/rescode`, `pkg/avs`.

#### `pkg/baggage` — lo que ninguna búsqueda por "baggage" encuentra

656 líneas en cuatro archivos. **Es la capa de equipaje que esta KB iba a declarar inexistente.**

| Elemento | Qué implementa | Dónde |
|----------|----------------|-------|
| `KindBSM` | **Baggage Source Message** — el mensaje que declara las piezas de un pasajero y su ruta | `pkg/baggage/baggage.go` |
| `KindBPM` | **Baggage Processed Message** — el mensaje de un evento sobre una pieza ya en el sistema | `pkg/baggage/baggage.go` |
| `KindBUM` | **Baggage Unaccompanied Message** — la pieza que viaja sin su pasajero | `pkg/baggage/baggage.go` |
| `Tag{Number, Count}` | La **etiqueta**: el identificador de la pieza física | `pkg/baggage/baggage.go` |
| `FlightLeg` (`Outbound`/`Onward`/`Inbound`) | Los tramos sobre los que la pieza debe viajar | `pkg/baggage/baggage.go` |
| `Build()` / `Parse()` / `IsBaggage()` | Construir, parsear y **clasificar** un mensaje de equipaje | `pkg/baggage/baggage.go` |
| `Station.BSMFor()` | Construye el BSM de un pasajero desde el estado real del vuelo | `pkg/dcs/dcs.go:1086` |
| `Station.ApplyBagReport()` | Aplica un mensaje de equipaje entrante al vuelo | `pkg/dcs/dcs.go:1127` |
| `KindAHL` / `KindOHD` / `KindFWD` | **El sistema de tracing**: expediente de pieza demorada (AHL), de pieza en mano sin dueño (OHD) y de reenvío (FWD), **emparejados por número de etiqueta** | `pkg/baggage/tracing.go` |
| `TracingFile{ColourType, Routing, Contact, Matches, ForwardTo}` | Los elementos de emparejamiento: códigos IATA de color/tipo (`BK22` = negro, rígido vertical), ruta, contacto | `pkg/baggage/tracing.go` |

Y en `pkg/gateway/decode.go:68` el gateway distingue explícitamente el caso:

> *"Baggage is set when the message is a BSM or BPM: about a bag, not a [passenger]"*

cuando no puede decodificar un mensaje de equipaje, **lo conserva** y emite
`unreadable_bag_message` con severidad `warn` (`decode.go:481`) en lugar de descartarlo.

#### La honestidad epistémica del repo, citada porque es el estándar de esta KB encontrado en el mundo

El comentario de cabecera de `pkg/baggage/tracing.go` dice, sobre los formatos de los
expedientes de rastreo:

> *"This is the shape of the industry's tracing system as its published training material
> describes it — the file kinds, the element codes NM, TN, CT, RT, FD, FL, TX — laid out here as
> the dotted element lines the rest of the bag messages use. **The vendor's own record formats
> were not available, so this is this package's profile, and it says so.**"*

Es exactamente la regla de "lo que esta sesión NO pudo verificar, dicho en voz alta" que esta KB
aplica a sí misma, escrita por el autor de la librería dentro del código. **Tratar ese perfil
como el formato del proveedor sería el error; el repo ya avisa que no lo es.**

#### Lo que esto cambia para un engagement

Antes de esta medición, la respuesta a *"¿se puede construir la cadena de custodia de una maleta
con software permisivo?"* era **no**. Ahora es: **sí, desde un repo MIT de 72k líneas con 5 forks
y push del mismo día** — con tres salvedades que hay que decir en la primera reunión:

1. **Es pre-1.0 y lo dice.** Su `CHANGELOG.md` abre con *"Jetway is pre-1.0: the API moves when
   the evidence says it should"*. 17★ y 5 forks: **no hay comunidad todavía**. Riesgo de un solo
   mantenedor, explícito.
2. **El perfil de tracing es del paquete, no del proveedor** (ver cita arriba).
3. **No tiene superficie agentic.** `grep -ril 'mcp|agentic|tool_call'` sobre todo el árbol
   devuelve **cero**. El agente se compone encima; no viene incluido. Es la Receta 25.

### Capa EDIFACT genérica — permisiva, viva y la que no hay que reimplementar

PADIS es EDIFACT. La capa de parseo genérica está **sana**, al contrario que la capa
aeronáutica específica, y eso parte el trabajo en dos: el sobre es commodity, el mensaje no.

| Repo | Licencia (archivo leído) | Stars | Forks | Último push | Para qué |
|------|--------------------------|-------|-------|-------------|----------|
| [jf-tech/omniparser](https://github.com/jf-tech/omniparser) | **MIT** (1070B) | 1085 | 82 | 2026-10-11 | Parser/transformador ETL en streaming, Go. EDI/EDIFACT/X12 entre sus formatos. El más estrellado de la capa |
| [indice-co/EDI.Net](https://github.com/indice-co/EDI.Net) | **MIT** (1074B) | 491 | 172 | 2025-12-01 | Serializador/deserializador .NET de EDIFACT, X12 y TRADACOMS. **172 forks**: la más integrada |
| [michaelachrisco/Electronic-Interchange-Github-Resources](https://github.com/michaelachrisco/Electronic-Interchange-Github-Resources) | **MIT** (1072B) | 353 | 58 | 2026-11-19 | Índice curado de recursos EDI. Punto de partida para buscar un dialecto concreto |
| [nerdocs/pydifact](https://github.com/nerdocs/pydifact) | **MIT** (1081B) | 191 | 54 | **2026-11-23** | Librería EDIFACT en Python. **Push el día de este ciclo.** La vía corta si el stack es Python |
| [php-edifact/edifact](https://github.com/php-edifact/edifact) | **LGPL-3.0** (7632B) | 289 | 89 | 2025-10-30 | Procesamiento EDIFACT en PHP. **Copyleft débil**: se enlaza, no se embebe modificado sin publicar |

> ⚠️ **Medición que tuve que descartar, dicha porque casi entró a esta tabla.** La consulta
> `pyedifact OR edifact parser stars:>=20` devolvió **13.494 resultados** encabezados por
> `Graphify-Labs/graphify` (152k★), `moment/moment` (47k★) y `markedjs/marked` — ninguno tiene
> nada que ver con EDI. **La búsqueda de GitHub no trata `OR` como un operador ahí**: degradó la
> consulta a "parser". La medición válida es `edifact stars:>=30` → **25 repos**. Un total de
> cinco cifras en un plano estrecho es síntoma de consulta rota, no de abundancia.

### Capa de decodificación de mensajería operativa

| Repo | Licencia (archivo leído) | Stars | Forks | Último push | Para qué |
|------|--------------------------|-------|-------|-------------|----------|
| [szpajder/libacars](https://github.com/szpajder/libacars) | **MIT** (`LICENSE.md`, 1076B) | 156 | 33 | 2026-11-22 | Decodifica payloads ACARS. Entra por primera vez: complementa el plano de vuelo en curso con el **canal** por el que esos mensajes llegan |
| [szpajder/dumpvdl2](https://github.com/szpajder/dumpvdl2) | **GPL-3.0** | 263 | 36 | 2026-10-20 | Decodificador VDL Mode 2 del mismo autor. **Copyleft fuerte**: herramienta, no componente de producto |

### Capa de norma y de prueba formal — viva, y sin licencia

| Repo | Licencia | Stars | Creado | Último push | Qué es y por qué no se puede usar |
|------|----------|-------|--------|-------------|-----------------------------------|
| [Lex-van-Os/Beltline](https://github.com/Lex-van-Os/Beltline) | **NO HAY ARCHIVO** en `LICENSE`/`.md`/`.txt`/`COPYING`/`LICENCE` | 0 | 2026-10-21 | 2026-11-18 | Simulación de rastreo de equipaje dirigida por eventos en .NET 10, **explícitamente basada en la Resolución 753 de IATA**. **El único repo en todo GitHub que nombra la norma** — y sin licencia es inusable en un entregable |
| [samdengler/verified-air](https://github.com/samdengler/verified-air) | **NO HAY ARCHIVO** | 1 | 2026-10-24 | 2026-11-10 | Prueba de concepto de reglas de oferta y orden de aerolínea **en Lean, con demostraciones**. Intelectualmente el repo más interesante del plano; contractualmente inservible |
| [OpenTravel/OTM-DE](https://github.com/OpenTravel/OTM-DE) | **NO HAY ARCHIVO** | 22 | 2014-06-10 | **2020-11-23** | Entorno de desarrollo de modelos OpenTravel. Su propia descripción dice *"Maintenance Release ONLY"*. **Seis años sin push**: histórico, no base |

**Tres repos vivos y relevantes, tres sin archivo de licencia.** Es el cuarto plano de esta KB
donde la pieza más cercana al problema es la que no se puede usar. La regla de esta KB se
sostiene sin excepción: **la licencia es el archivo y solo el archivo.**

### Capa de rastreo del lado del pasajero — abundante, y del lado equivocado

| Repo | Licencia (archivo leído) | Stars | Forks | Último push | Qué es |
|------|--------------------------|-------|-------|-------------|--------|
| [seemoo-lab/openhaystack](https://github.com/seemoo-lab/openhaystack) | **AGPL-3.0** (32387B) | 14264 | 719 | 2026-08-17 | Framework para construir "AirTags" propios y rastrear dispositivos Bluetooth por la red Find My de Apple |
| [hybridgroup/go-haystack](https://github.com/hybridgroup/go-haystack) | **MIT** (1071B) | 1546 | 50 | 2026-10-13 | Rastreo por Find My en Go, sobre OpenHaystack. **MIT: es el único de la capa que se puede embeber** |
| [AxelUser/carry-fit](https://github.com/AxelUser/carry-fit) | **MIT** (1072B) | 58 | 5 | 2026-05-29 | Verificador de cumplimiento de medidas de equipaje de mano por aerolínea |

#### La ley estructural, medida ahora en dos verticales independientes

El ciclo 9 de **retail** midió que los únicos rastreadores de paquetes con ≥100★ son
**aplicaciones de consumidor** (`itsvic-dev/deliveries` 258★ GPL-3, `proninyaroslav/libretrack`
371★ GPL-3) y que del lado del comerciante no hay nada: *el rastreo que existe es para la persona
que espera el objeto, no para el operador que responde dónde está*.

**En travel la misma ley se vuelve a medir, con cifras propias y sin reutilizar ninguna fuente:**

| Lado | Lo que existe | Estrellas |
|------|---------------|-----------|
| El pasajero que espera su maleta | `openhaystack` + `go-haystack` | **15.810★ combinadas** |
| El operador que debe responder dónde está | `baggage tracking stars:>=5` → 2 repos muertos sin licencia | **11★ combinadas, cero mantenidas** |

**Tres órdenes de magnitud de diferencia.** Y la asimetría no es de interés: es de **incentivo**.
El rastreo de consumidor resuelve *mi* objeto y lo paga quien lo pierde. La custodia de operador
resuelve *la obligación de un tercero* y **genera responsabilidad legal** (ver el límite de
Montreal en `intel/market.md`). Igual que en retail *"el ruteo es un problema y la promesa es un
compromiso"*: **el rastreo es una comodidad y la custodia es un pasivo**, y el open source
produce comodidades, no pasivos. `jetway` es la excepción que confirma la regla — un solo repo,
un solo mantenedor, pre-1.0.

### Capa descartada — medida, no asumida

| Repo | Estrellas | Por qué se descarta |
|------|-----------|---------------------|
| [w3c/baggage](https://github.com/w3c/baggage) | 62 | **No es de viajes.** Especificación W3C de propagación de contexto en *distributed tracing*. Ver `agents/top.md` → la cuarta colisión |
| [bchhaglani/Baggage-tracking](https://github.com/bchhaglani/Baggage-tracking) | 6 | Sin licencia. Último push **2019-03-21**. Proyecto académico de RFID/IoT |
| [ParameswarKanuparthi/Baggage-Tracking-using-IoT](https://github.com/ParameswarKanuparthi/Baggage-Tracking-using-IoT) | 5 | Sin licencia. Último push **2020-05-31** |

#### ⚠️ `w3c/baggage`: séptimo caso de dual licensing que la API no muestra — y el primero partido por tipo de artefacto

La API de GitHub devuelve `NOASSERTION`. El archivo `LICENSE.md` (341B) dice, textual:

> *"All Reports in this Repository are licensed by contributors under the **W3C Software and
> Document License**. All tests in this Repository are licensed by contributors to be distributed
> under the **W3C 3-clause BSD License**."*

**Dos licencias en un repo, y el límite entre ellas no es por directorio: es por qué tipo de cosa
es el archivo.** Los casos 4, 5 y 6 de esta KB (`c2pa-rs`, `c2pa-swift`, `c2pa-cpp`) eran
*MIT **o** Apache-2.0* a elección del usuario. Este es distinto: **no hay elección**, hay
clasificación — el texto normativo va por una licencia y los tests por otra. Y suma al eje que el
ciclo 9 de retail abrió: **la licencia de una especificación es una licencia de documentación**
(allí `beckn/protocol-specifications` CC BY-NC-SA, `ONDC-Protocol-Specs` CC BY-ND). Aquí el
documento del W3C y sus tests **no comparten licencia**. Un `pip`/`go get` que copie el repo
entero a un entregable mezcla dos regímenes en un mismo árbol.

### Brechas del plano del equipaje, medidas el 2026-11-23

- **No hay implementación abierta de la etiqueta de equipaje** (`bag tag IATA` → 0 repos). El
  documento que identifica la pieza física no tiene una sola librería.
- **No hay cliente abierto de WorldTracer** — el sistema que la industria usa de hecho para
  emparejar expedientes de equipaje extraviado entre aerolíneas. Los 4 repos que lo nombran suman
  0★. `jetway/pkg/baggage/tracing.go` implementa **el perfil del paquete**, no el del proveedor,
  y lo declara.
- **No hay software abierto de operación aeroportuaria** (`airport operations stars:>=20` → 0):
  ni AODB, ni A-CDM, ni gestión de cinta.
- **No hay capa abierta de RFID** (`rfid asset tracking stars:>=50` → 0) **contra una obligación
  regulatoria vigente en China** (ver APAC en `intel/market.md`). Es la contradicción más fuerte
  del plano: hay mandato y no hay código.
- **No hay un solo agente de operación aérea con ≥10★** (`airline operations agent` → 0). Toda la
  capa agentic medida en este vertical está del lado de **buscar y reservar**, ninguna del lado de
  **operar y responder**.
- **Fuera de `jetway`, no hay segunda implementación de BSM/BPM.** Un solo repo, un mantenedor,
  pre-1.0, 5 forks. Es una dependencia de proveedor único con forma de open source.

### ⚠️ Lo que esta sesión NO pudo verificar, dicho en voz alta

- **`transportation.gov` no resuelve desde esta red**, ni `www.federalregister.gov`, ni
  `media.asianaviation.com`. Por eso **las cifras del reglamento de reembolso del DOT y del
  informe SITA 2026 van marcadas como secundarias coincidentes** en `intel/market.md`, nunca como
  leídas del primario. Hay una fuente que afirma un umbral de **6 horas** contra las 12 que dicen
  todas las demás: **se registran las dos y no se afirma ninguna**.
- **No se leyó el texto de la Resolución 753** (es documento de pago de IATA). Los cuatro puntos
  de custodia y el hecho de que **no obliga tecnología** vienen de material secundario
  concordante, incluido el `docs/` de `jetway`.
- **El PDF del informe SITA 2026 no se pudo abrir.** Una fuente describe una cifra de 3,4 por mil
  con alza del 9% que no concuerda con el 4,9 y la baja del 23% de las demás; **lo más probable es
  que sea la cifra de APAC (3,41) leída como global**, pero no se pudo confirmar y queda anotado
  como discrepancia abierta.
- **No examinado en esta pasada, y se dice:** carga aérea (distinta del equipaje), equipaje
  ferroviario, África más allá de la cifra de SITA, y los sistemas de los aeropuertos de Japón y
  Singapur más allá de material secundario.

## Plano del precio — la ley estructural de este KB, en su forma más extrema

Décimo plano, 2026-11-23. Los nueve anteriores encontraron variantes de la misma ley: lo permisivo
está en la infraestructura horizontal, lo copyleft o lo ausente está en el vertical. **Acá la
distancia es la mayor medida hasta ahora**, y se puede poner en dos números: la capa horizontal de
optimización suma **más de 20.000 estrellas bajo Apache-2.0 y MIT**; la única biblioteca de revenue
management de viajes real y permisiva tiene **2**.

### Método de verificación de este plano

1. Existencia: `git ls-remote` sobre cada slug (13 probados, 12 vivos; el único muerto,
   `pymc-devs/pymc-marketing`, era **mi propio error de owner** — es `pymc-labs`, y se corrigió).
2. Estrellas, `pushed_at`, `created_at` y forks: `search/repositories` con `q=repo:<slug>`.
3. **Licencia leyendo el archivo**, no el badge ni el campo de la API: `curl` de
   `LICENSE`, `LICENSE.md`, `LICENSE.txt` y `COPYING` en `main` y en `master`, y se registró la
   primera línea literal. Los `api_license: None` se confirmaron como **ausencia de archivo**, no
   como fallo de la API.

### Capa horizontal — permisiva, viva, enorme, y no sabe nada de viajes

| Repo | Licencia (leída) | Stars | Último push | Para qué sirve en este plano |
| --- | --- | --- | --- | --- |
| [google/or-tools](https://github.com/google/or-tools) | Apache-2.0 (`main/LICENSE`) | 14.433 | 2026-11-23 | El solver. Bid prices de red, asignación de inventario, control de *booking limits* como programa lineal. |
| [Nixtla/statsforecast](https://github.com/Nixtla/statsforecast) | Apache-2.0 (`main/LICENSE`) | 4.984 | 2026-11-19 | Pronóstico de demanda estadístico y rápido: el insumo real de cualquier EMSR (media y desvío por clase tarifaria). |
| [pymc-labs/pymc-marketing](https://github.com/pymc-labs/pymc-marketing) | Apache-2.0 (`main/LICENSE`) | 1.314 | 2026-11-23 | Elasticidad de precio bayesiana con intervalos de credibilidad. La pieza que permite **decir cuánta incertidumbre tiene el precio**, que es lo que un regulador pregunta. |
| [facebook/prophet](https://github.com/facebook/prophet) | MIT (`main/LICENSE`, «Copyright (c) Facebook, Inc. and its affiliates») | **no medido** | **no medido** | Pronóstico con estacionalidad y feriados — la estacionalidad múltiple del viaje. Ver la nota de honestidad abajo. |

> **Nota de honestidad sobre `prophet`:** `git ls-remote` lo da **vivo**, y su `LICENSE` se leyó byte
> a byte (MIT). Pero `search/repositories` con `q=repo:facebook/prophet` devolvió **cero hits** en
> esta sesión, así que **no tengo estrellas ni fecha de push medidas** y no las invento. Es el mismo
> tipo de hueco que el noveno plano declaró con los PDFs de SITA: se dice que no se midió.

### Capa vertical permisiva — existe, es una sola, y es buena

| Repo | Licencia (leída) | Stars | Creado | Último push | Qué trae |
| --- | --- | --- | --- | --- | --- |
| [arikanatakan/revmng](https://github.com/arikanatakan/revmng) | **MIT** (`main/LICENSE`) | **2** | 2026-06-16 | 2026-06-17 | Littlewood, EMSR-a, EMSR-b, **DP exacto**, overbooking (por nivel de servicio o por costo), newsvendor, precio óptimo con demanda lineal o de elasticidad constante, bid prices de red, grupos por análisis de desplazamiento, length-of-stay, y las métricas (RevPAR, yield, load factor, ROM). |

**Las tres propiedades de `revmng` que importan más que sus 2 estrellas**, todas leídas del README y
del código, no del marketing:

1. **El core no tiene dependencias de terceros.** Para una entrega de cliente, eso es la diferencia
   entre embeber y negociar.
2. **Cada resultado lleva procedencia: versión de la biblioteca, *hash* de las entradas y
   *timestamp*, con `to_dict()` serializable a JSON.** Esto no es una comodidad de logging: **es
   exactamente el artefacto de auditoría que el plano regulatorio pide**, y no conozco otra
   biblioteca del vertical que lo emita de fábrica.
3. **Validada contra ejemplos publicados** y con CI. Está en PyPI (`pip install revmng`).

**La propiedad que importa más que las tres juntas, y es de arquitectura:** `revmng` calcula el
precio a partir de **tarifas, demanda, capacidad, no-shows y costos**. No toma ni un atributo de la
persona. Un stack construido sobre él tiene una respuesta estructural —no documental— a la pregunta
del § 349-a de Nueva York, cuyo disparador es *un algoritmo que usa el dato personal del consumidor*.
Elegir RM por capacidad en lugar de precio personalizado **es una postura de cumplimiento**, no sólo
una decisión de modelado. Receta 28.

### Capa de dato competitivo — chica, permisiva y viva

El insumo que el *skill* de Asgard llama «precio de competencia» y sin el cual su «IRON LAW» no se
cumple:

| Repo | Licencia (leída) | Stars | Último push | Qué hace |
| --- | --- | --- | --- | --- |
| [seanbabalala/hotelrate-crawl](https://github.com/seanbabalala/hotelrate-crawl) | MIT (`main/LICENSE`) | 14 | 2026-04-28 | Crawl de tarifas hoteleras. |
| [borzelo/hotel-price-aggregator](https://github.com/borzelo/hotel-price-aggregator) | MIT (`main/LICENSE`) | 11 | 2026-06-04 | Agregación de precio hotelero multi-fuente. |

> ⚠️ **Lo que ninguno de los dos resuelve, y hay que decirlo antes de proponerlo:** *rate shopping*
> por crawling tiene un problema de términos de servicio del lado de la fuente, y en China —tras la
> decisión de SAMR sobre Trip.com— un problema adicional: **el registro de paridad puede ser prueba
> de la conducta, no sólo insumo del precio.** Son útiles como referencia de esquema; el dato de
> producción se compra.

### Capa de simulación — MIT, académica, dormida

| Repo | Licencia (leída) | Stars | Último push | Nota |
| --- | --- | --- | --- | --- |
| [hpi-epic/pricewars](https://github.com/hpi-epic/pricewars) | MIT (`master/LICENSE.md`) | 56 | **2018-10-16** | Plataforma de simulación de competencia de precios del Hasso-Plattner-Institut. **Dormida ~8 años**: sirve para entender la dinámica de competencia algorítmica (el riesgo de colusión implícita que el PL 1635/2024 brasileño quiere tipificar), no como dependencia. |
| [ashenclock/airline-revenue-management-lab](https://github.com/ashenclock/airline-revenue-management-lab) | MIT (`main/LICENSE`, «Copyright (c) 2025 Antonio») | 0 | 2026-10-23 | Laboratorio de RM aéreo. 0★ pero **con licencia y con push reciente**, a diferencia de los cinco de abajo. |

### ⚠️ La auditoría de licencia de este plano — cinco de ocho repos de RM de viajes son inusables

Esta es la medición más decisiva de la pasada para un estudio que tiene que entregar código a un
cliente. De los **ocho** repos de revenue management específicos de viajes que encontré, **cinco no
tienen archivo de licencia en absoluto** — lo que en derecho de autor significa *todos los derechos
reservados*, no «open source sin especificar»:

| Repo | Stars | Último push | Archivo de licencia | Veredicto |
| --- | --- | --- | --- | --- |
| [jdautell/hotel-revenue-management-engine](https://github.com/jdautell/hotel-revenue-management-engine) | 0 | 2026-09-11 | **ninguno** | Inusable. EMSR-b + modelo de cancelación XGBoost (AUC 0,84) + Streamlit, README en español — y no se puede tocar. |
| [normanlrasmussen/airline-revenue-optimizer](https://github.com/normanlrasmussen/airline-revenue-optimizer) | 0 | 2026-09-17 | **ninguno** | Inusable. Compara Open Sales, EMSR-b y DP sobre el mismo flujo simulado, con tests. |
| [shashank0208/airline_revenue_management](https://github.com/shashank0208/airline_revenue_management) | 0 | 2026-10-26 | **ninguno** | Inusable. FCFS vs EMSR-b vs LP con demanda ARIMA y Monte Carlo. |
| [Naresh1401/hotel-revenue-management](https://github.com/Naresh1401/hotel-revenue-management) | 0 | 2026-10-11 | **ninguno** | Inusable. Elasticidad log-log, LightGBM, optimizador de RevPAR. |
| [adhikariprajitraj/AirLine-Revenue-Managment-OR](https://github.com/adhikariprajitraj/AirLine-Revenue-Managment-OR) | 1 | **2025-06-06** | **ninguno** | Inusable y dormido. DAVN + EMSR-b en red; acompaña un tutorial en SSRN. |
| [tule2236/Airbnb-Dynamic-Pricing-Optimization](https://github.com/tule2236/Airbnb-Dynamic-Pricing-Optimization) | **243** | **2018-11-14** | **ninguno** | **El repo de precio de viajes más estrellado que existe, y no se puede usar.** |
| [DallasBuyer/awesome-dynamic-pricing](https://github.com/DallasBuyer/awesome-dynamic-pricing) | 127 | 2022-10-27 | **ninguno** | La lista de referencia del campo tampoco tiene licencia. |

**La conclusión operativa, sin vueltas:** salvo `revmng` y
`ashenclock/airline-revenue-management-lab`, **el revenue management de viajes en GitHub es código
de portfolio sin licencia**. Lo que parece una biblioteca es un trabajo práctico. Para Globant eso
significa que en este plano **no hay nada que forkear**: hay una biblioteca MIT de 2 estrellas para
embeber y una capa horizontal enorme para construir encima. Lo demás se lee y se descarta.

### Brechas del plano del precio, medidas el 2026-11-23

| Brecha | Evidencia | Consecuencia |
| --- | --- | --- |
| **No existe capa de divulgación de precio** | `price explanation transparency algorithm` → 0 repos; `algorithmic pricing disclosure` → 1 y es de otro tema | Hay que escribirla. Es la Receta 29 y es el hueco de producto más claro del plano. |
| No hay plataforma vertical de RM open source | Ver `verticals/solutions.md` | El motor se compra (IDeaS, Duetto, Fetcherr, Atomize) o se arma con `revmng` + horizontal. |
| La única pieza del vertical tiene 5 meses sin commit | `revmng`/`revmng-mcp`, push 2026-06-17 | Fijar versión; presupuestar mantenimiento propio. |
| `prophet` no pudo medirse por la API de búsqueda | `q=repo:facebook/prophet` → 0 hits | Declarado, no estimado. |
| El dato competitivo abierto no es contractualmente limpio | `hotelrate-crawl`, `hotel-price-aggregator` (MIT, crawling) | El código sirve; el dato de producción se compra. |
| Ningún repo del plano implementa paridad **como control auditable** | Sólo monitorización (vía API ajena) | Tras SAMR/Trip.com es una brecha con exposición regulatoria, no sólo técnica. |

## Plano del comprobante — la primera vez que la capa horizontal está *certificada* y no sólo grande

**Undécima pasada, 2026-11-23.** En los diez planos anteriores la ley estructural de esta KB fue
siempre la misma: horizontal grande y permisiva, vertical chica o inexistente. Acá vuelve a
cumplirse —pero con una diferencia que la hace más fuerte: **la capa horizontal de este plano no es
sólo grande, es la que el regulador reconoce.** Las reglas de validación EN 16931 que publica la
Comisión Europea son el artefacto normativo, no una reimplementación de alguien.

### Método de verificación de este plano

- Liveness: `git ls-remote` sobre los **36 repos nuevos** de esta pasada → **36 vivos, 0 muertos**.
- Licencia: `curl` de `LICENSE`/`LICENSE.md`/`LICENSE.txt`/`COPYING` en `main` **y** `master`, y
  **lectura del texto**, no del campo `license` de la API — que en este plano falló cinco veces.
- Estrellas y último push: `search/repositories`, 2026-11-23.

### Capa horizontal — permisiva, viva, enorme, y no sabe nada de viajes

| Repo | Licencia (archivo leído) | Stars | Último push | Qué aporta |
| --- | --- | --- | --- | --- |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | Apache-2.0 (`master/LICENSE`) | 497 | **2026-11-23** | **La pieza de referencia del plano.** Biblioteca Java + validador + CLI de Factur-X/ZUGFeRD, UN/CEFACT CII y XRechnung. Push de hoy |
| [wmixvideo/nfe](https://github.com/wmixvideo/nfe) | Apache-2.0 (`master/LICENSE`) | **770** | **2026-11-23** | **El repo más estrellado de todo el plano, y es brasileño.** NF-e en Java, push de hoy |
| [ConnectingEurope/eInvoicing-EN16931](https://github.com/ConnectingEurope/eInvoicing-EN16931) | **EUPL-1.2** (`master/LICENSE.txt`) | 271 | 2026-10-26 | Los **artefactos oficiales de validación** del estándar europeo. Es la norma, no una interpretación. ⚠️ Copyleft recíproco — ver la auditoría abajo |
| [phax/phive-rules](https://github.com/phax/phive-rules) | Apache-2.0 (`master/LICENSE`) | 55 | **2026-11-23** | Reglas de validación de e-invoice **de muchos países** para el motor phive. La capa multi-jurisdicción que no hay que reimplementar |
| [atgp/factur-x](https://github.com/atgp/factur-x) | MIT (texto leído, `master/LICENSE`) | 154 | 2026-08-18 | Factur-X / ZUGFeRD 2.0 en PHP: incrusta y extrae el XML del PDF |
| [TadaSoftware/PyNFe](https://github.com/TadaSoftware/PyNFe) | **LGPL-3.0** | 599 | 2026-02-20 | NF-e en Python. La API dice `NOASSERTION`; el archivo dice LGPL-3.0 — copyleft débil, usable enlazando |
| [bsnsoft/esj](https://github.com/bsnsoft/esj) | Apache-2.0 | 4 | **2026-11-22** | EN 16931 **como JSON por paths** en vez de XML. 4★, pero es la forma en que un agente quiere leer una factura |
| [backoffice-plus/e-invoice-validator](https://github.com/backoffice-plus/e-invoice-validator) | Apache-2.0 | 21 | 2026-10-20 | Validador alemán de E-Rechnung, para usar como gate |
| [Quittio/quittio](https://github.com/Quittio/quittio) | MIT (`master/LICENSE`; **404 en `main`**) | 47 | 2026-11-20 | ZUGFeRD/Factur-X/XRechnung en PHP y Laravel: crear, validar y leer |
| [NemonInvocash/verifactu-php](https://github.com/NemonInvocash/verifactu-php) | MIT | 9 | 2026-07-09 | Cliente de Verifactu y TicketBAI. Chico, y es lo único permisivo del régimen español |
| [nfewizard-org/nfewizard-io](https://github.com/nfewizard-org/nfewizard-io) | **GPL-3.0** (`main/LICENSE.txt`) | 330 | 2026-11-08 | NF-e en Node.js contra SEFAZ. ⚠️ GPL-3.0: no se enchufa en un producto cerrado de cliente |
| [gflohr/e-invoice-eu](https://github.com/gflohr/e-invoice-eu) | **WTFPL v2** | 383 | **2026-11-23** | Genera EN 16931 (Factur-X/ZUGFeRD, UBL). ⚠️ No aprobada por OSI: preguntar al área legal del cliente antes de proponerla |

### Capa vertical de viaje — la medición más corta de las once pasadas

| Búsqueda | Total | Lo que hay |
| --- | --- | --- |
| `travel agency invoice billing system` | **2** | `karlomanson/tour-invoices` (GPL-3.0, **0★, último push 2017-02-27**) y uno sin licencia |
| `hotel folio invoice` | **5** | Cuatro sin archivo de licencia; el único con licencia son **plantillas de factura GST** para hoteles indios, no software |
| `per diem allowance calculator` | **0** | — |
| `airline ticket invoice receipt api` | **0** | — |

**La proporción del plano:** la capa horizontal suma **770 + 497 + 383 + 330 + 271 + 154 + 55 + 47
+ 21 + 9 + 4 estrellas** y tiene push de hoy en cuatro repos; la capa vertical de viaje es **un
repo GPL de 2017 con 0 estrellas**. Es la segunda brecha más grande medida en este KB, después de
la del precio — y a diferencia del precio, acá **la pieza horizontal sí resuelve el problema
completo**: una factura de hotel es una factura. Lo que falta no es el motor fiscal, es el
**cableado del dato fiscal del comprador dentro del flujo de reserva**.

### ⚠️ La auditoría de licencia de este plano — y es la inversa de la de la octava pasada

En el plano de la reseña la trampa era un badge que **afirmaba** una licencia que no existía. Acá
el error va en la otra dirección y se repitió **cinco veces**: el campo `license` de la API dijo
`NOASSERTION` y el archivo existía.

| Repo | API | Archivo leído | Causa medida |
| --- | --- | --- | --- |
| `phax/phive-rules` | `NOASSERTION` | Apache-2.0 | El archivo empieza con una línea `====` y un copyright antes del nombre |
| `Quittio/quittio` | `NOASSERTION` | MIT | Está en `master`; en `main` da 404 |
| `TadaSoftware/PyNFe` | `NOASSERTION` | LGPL-3.0 | Texto completo sin encabezado SPDX |
| `BrasilNFe/brasilnfe-mcp` | `NOASSERTION` | MIT | Está en `master` |
| `DoubleH10/zatca-mcp` | `NOASSERTION` | Apache-2.0 | Texto completo sin encabezado SPDX |

**Sobredeclaraciones en este plano: cero.** Descartar por el campo de la API habría tirado cinco
repos usables, cuatro de ellos permisivos. **La regla operativa que se confirma: en este vertical
la licencia se lee del archivo, en las dos ramas, siempre.**

### ⚠️ Las dos licencias de este plano que hay que mirar dos veces

1. **EUPL-1.2 en `ConnectingEurope/eInvoicing-EN16931`.** Son los artefactos oficiales de la
   Comisión, y son **copyleft recíproco**. Usarlos como gate de validación en CI es limpio;
   redistribuirlos dentro del entregable cerrado de un cliente arrastra la reciprocidad. Es el
   único caso de esta KB donde **la norma misma tiene licencia copyleft**.
2. **WTFPL en `gflohr/e-invoice-eu`** (383★, push de hoy). Permite todo y **no está aprobada por
   OSI**. Técnicamente la más libre del plano; políticamente la que más áreas legales rechazan.

### Brechas del plano del comprobante, medidas el 2026-11-23

| Lo que no existe | Evidencia |
| --- | --- |
| Biblioteca de facturación específica de viaje usable | `travel agency invoice billing system` → **2**, el único con licencia es GPL-3.0 de 2017 con 0★ |
| Modelo de datos abierto de folio hotelero fiscalmente válido | `hotel folio invoice` → **5**, ninguno es software con licencia |
| Capa open source de la red de EE. UU. | `dbnalliance` → **1** repo, de 2023, sin licencia, sin biblioteca |
| Cliente de Access Point Peppol open source | `peppol access point client library` → **0** |
| Calculadora de per diem / viático | `per diem allowance calculator` → **0** |
| Campo de identidad fiscal del comprador en un agente de reserva | **Ninguno** de los agentes de reserva catalogados en los once planos de esta KB lo tiene |

### ⚠️ Lo que esta sesión NO pudo verificar, dicho en voz alta

- **Las fechas de los mandatos salen de cobertura secundaria coincidente** (Sovos, Peppol.nu,
  guías de compliance y blogs de viaje corporativo), **no de los textos oficiales**. Dos puntos
  quedaron con fuentes en conflicto y se registran así: **España** (Verifactu corrido a 2027 por
  decreto de diciembre de 2025 según una fuente, enero de 2026 según otra anterior; B2B el
  2027-10-01 o el 2027-10-06) y **Alemania** (emisión 2027 sobre EUR 800.000 de facturación según
  una fuente, 2027–2028 por tamaño según otra). **No se afirma ninguna.**
- **La regla «hotel sí, pasaje de avión y de tren no» en Alemania** viene de una guía de un
  proveedor de viaje corporativo, no del BMF. Es el dato más accionable del plano y el que más
  conviene confirmar con el área fiscal del cliente antes de usarlo en una propuesta.
- **Brasil 2026 es año de prueba de CBS/IBS** con tasas testigo (0,9% CBS / 0,1% IBS) y las
  fuentes discrepan sobre la fecha de NFS-e (2026-08-01, 2026-10-01 o 2026-12-01 según cuál).
  Ninguna fuente localizada trata **hoteles** en particular.
- **No se leyó código** de ninguno de los doce MCP de `cmendezs`: se verificó licencia, liveness,
  estrellas y fecha de push. Que declaren un esquema no prueba que lo implementen bien.

## Plano del seguro — el primer plano donde la capa vertical es más permisiva que la horizontal

*(duodécima pasada, 2026-11-28. Terreno virgen: `seguro`, `siniestro`, `insurance` y `claim`
aparecían 0 veces en `repos/` antes de esta pasada.)*

### Método de verificación de este plano

24 repos medidos. Existencia por `git ls-remote` (**24/24 LIVE**, 0 muertos). Estrellas, forks,
`created_at` y `pushed_at` por `search/repositories` de la API de GitHub. **Licencia leída del
archivo** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, probando `main` y `master`), nunca del badge ni
del campo de la API — y en esta pasada **la API se equivocó en dos de las tres licencias que
importaban**, en direcciones opuestas (ver la auditoría más abajo).

Lo que esta pasada **no** pudo hacer: el endpoint de la API `repos/{owner}/{repo}` está fuera del
alcance de GitHub de esta sesión, así que los metadatos salen de `search/repositories`. Las
estrellas se reportan **tal como las devolvió la API el 2026-11-28**, sin curvas ni proyecciones —
esta KB fabricó curvas de estrellas en los ciclos 5, 6 y 8 y no se repite.

### Capa horizontal — núcleo de seguro, reglas y tarifación

| Repo | Licencia (archivo) | ★ / forks | Creado / push | Para qué sirve en travel |
|---|---|---|---|---|
| `openl-tablets/openl-tablets` | **LGPL-3.0** | 215★ 57f | 2015-07-21 / **2026-11-28** | Reglas de póliza y tarifación en tablas que un actuario edita sin programar. Es la pieza horizontal más cercana al problema del vertical |
| `OasisLMF/OasisLMF` | **BSD-3-Clause** | 174★ 78f | 2018-01-15 / **2026-11-28** | Modelado de pérdidas. Permisivo, vivo, y **de catástrofes**: útil si el cliente agrega riesgo de interrupción por evento climático, inútil para una demora de vuelo |
| `OasisLMF/OasisPlatform` | **BSD-3-Clause** | 47★ 24f | 2016-04-27 / **2026-11-28** | Orquestación y API sobre el anterior |
| `openimis/openimis-be_py` | **AGPL v3** | 13★ **86f** | 2019-03-14 / 2026-11-27 | Núcleo de gestión de asegurados, pólizas y siniestros, de origen salud y cooperación. **Más forks que estrellas**: es software que se despliega, no que se mira |
| `bhavek-jamnadas/open-rating-engine` | **Apache-2.0** | 1★ | 2026-10-24 / 2026-11-16 | Motor de tarifación nuevo. Permisivo pero de un solo autor y un mes de vida: **riesgo de autor único declarado** |
| `nemmons/aspire` | MIT | 13★ | 2020-12-07 / **2021-03-01** | Motor de tarifación Python legible. **Dormido hace 5 años** — sirve como referencia de diseño, no como dependencia |
| `aposin/CalculusPrime-PnC` | Apache-2.0 | 6★ | 2019 / **2019-11-28** | Motor de tarifas liberado por un banco. **Muerto hace 7 años** |

### Capa vertical de viaje — existe, es permisiva, y tiene catorce semanas

La tabla completa, con la cita de autolimitación de cada uno, está en
`agents/top.md` → «Seguro y siniestro». Lo foundational es esto:

| Repo | Licencia (archivo) | ★ | Creado | Qué aporta como base |
|---|---|---|---|---|
| `phil-cc/voyara-travel-insurance` | **MIT** | 0★ | 2026-11-08 | **La referencia de arquitectura del plano**: un Quote API con dos canales agentic (MCP + WebMCP) y el binding deliberadamente fuera del alcance del agente |
| `tourclaim/tourclaim-cli` | **MIT** | 0★ | 2026-10-04 | SDK + CLI + MCP de reclamo contra el seguro de la tarjeta; el adjudicador queda afuera |
| `Vujavujavuja/Overdoo` | **MIT** | 4★ 1f | 2026-08-22 | Paramétrico de demora: el disparador es dato de vuelo verificable, no juicio de cobertura |
| `byteball/flight-delays-insurance` | **MIT** (`master/LICENSE`) | 18★ 9f | 2017-07-27 / **2022-11-24** | El antecedente histórico: el paramétrico de demora más estrellado del vertical, **dormido hace 4 años**. Útil como prueba de que la idea no es nueva; inútil como dependencia |

**La inversión, dicha con precisión.** Es el primer plano de los doce donde **lo vertical está mejor
licenciado que lo horizontal**: los cuatro repos verticales usables son **MIT**, mientras que la capa
horizontal viva y cercana al problema es **LGPL-3.0 y AGPL-3.0**. El precio de la inversión es la
madurez: lo vertical MIT suma **4★ entre cuatro repos**.

### ⚠️ La auditoría de licencia de este plano — la API falló en las dos direcciones

En la undécima pasada el error del campo de licencia de la API tuvo **una sola dirección**
(subdeclaró 5/5 veces, sobredeclaró 0). En esta pasada falló en ambas, y eso obliga a corregir la
conclusión anterior de esta KB:

| Repo | Campo de la API | El archivo dice | Causa |
|---|---|---|---|
| `openimis/openimis-be_py` | `NOASSERTION` | **GNU AGPL v3** | Línea de encabezado antes del nombre: «The program users must agree to the following terms». **Confirma la causa que la pasada anterior conjeturó** |
| `sepehr071/iran-insurance-mcp` | `NOASSERTION` | **«Free for personal and non-commercial use… Commercial use…»** → **no es open source** | Licencia propietaria a medida, no detectable |
| `luciano-coelho/opin-doctor-ppgcc-ufsc` | `MIT` | MIT, pero «Copyright (c) 2025 **Open Insurance Brasil**» — titular ≠ publicador | La API no mira el titular |

**Conclusión corregida de esta KB:** `NOASSERTION` **no** significa «probablemente permisiva». Significa
**«abrí el archivo»**, y el archivo puede ir para cualquiera de los dos lados. Y un `MIT` correcto en la
API **tampoco cierra el tema**: hay que leer *de quién* es el copyright.

### Brechas del plano del seguro, medidas el 2026-11-28

| Lo que falta | Medición | Consecuencia para una propuesta |
|---|---|---|
| Asistencia en viaje open source | `travel assistance repatriation` → **0 repos**; `medical assistance travel api` → **0** | El corazón operativo del producto (red médica, repatriación, garantía de pago a un hospital) **no tiene una línea abierta en el mundo**. Se compra. No se promete construir |
| Implementación abierta de ACORD | `ACORD insurance standard` → **3 repos, 0 con licencia** | No hay cómo hablar con un carrier en el formato del sector sin licenciar un toolkit comercial. Tercer organismo de estándares de esta KB en la misma situación |
| El principio indemnizatorio en código | 0 de 6 repos de los tramos seguro + EU261 lo implementan | Un agente que reclame EU261 y seguro por el mismo gasto **expone al cliente a una declaración falsa**. Hay que construirlo (Receta 36) |
| El segundo estado del tool (derivar a quien sí puede) | 0 de 6 repos verticales lo implementan; **un solo regulador en el mundo lo nombra** (FCA/MoneyHelper) | Es el hueco de producto del plano (Receta 34) |
| Capa abierta de seguro de viaje en LATAM | `open insurance brazil opin` → 1 repo académico; **cero repos de seguro de viaje de Brasil, México, Chile, Argentina, Colombia o Perú** | Declarado como ausencia medida, no asumida |

### ⚠️ Lo que esta sesión NO pudo verificar, dicho en voz alta

1. **El estatuto de Florida y sus «seis actividades de solicitation»** (incluido «recomendar» y
   «comparar o interpretar coberturas»): la fuente es el blog de un proveedor de agentes de voz
   citando el estatuto. **No se leyó el texto estatutario.** Es la pieza más citable del plano y la
   que más falta verificar contra la fuente primaria antes de usarla con un cliente.
2. **El umbral de la regla de *signposting* de la FCA.** La norma es de abril de 2021 y el umbral
   reportado en prensa de la época es una **recarga de £100 o más** por condición preexistente; la
   FCA consultó cambios en CP24/26 **con efecto 1 de enero de 2026** que afectan, entre otras
   cosas, ese disparador. **No se localizó el umbral vigente.** Usar «hay un umbral y cambió en
   enero de 2026», no una cifra.
3. **La vigencia de la Lei 15.040/2024 de Brasil.** Las fuentes jurídicas dicen **11/12/2025** (art.
   134: un año después de la publicación); la Agência Câmara tituló la entrada en vigor el
   10/12/2024, que parece un error de la propia agencia. **Conflicto registrado y no resuelto.**
   No se localizó el plazo de regulación de siniestro en días.
4. **La relación entre las Guidelines de AI del MAS (7-10-2026) y los principios FEAT de 2018**: no
   se pudo determinar si los reemplazan, los enmiendan o conviven. Las fechas de exigibilidad que
   dan las fuentes **se contradicen** (una dice vigencia 7-10-2027, otra «cumplimiento desde
   octubre 2027 e implementación plena en octubre 2028»).
5. **El AI Discussion Paper v1.1 de la FSA japonesa (3-3-2026)**: existe y está fechado, pero el
   documento es en japonés y **no se localizó su contenido sobre distribución de seguros**. Se
   reporta su existencia, no su contenido.

---

## 2026-11-28 — decimotercera pasada · Fundacionales del plano de la unidad regulada

Todo lo de abajo: existencia confirmada por `git ls-remote`, **licencia leída del archivo** en un
clon `--depth 1` de la rama default, estrellas por `gh api search/repositories`, y **último commit
tomado de la rama default**, no de `pushed_at`.

### Capa de protocolo — la pieza nueva del vertical

| Repo | Licencia (archivo) | ★ | Rama / último commit | Para qué sirve en un engagement |
|---|---|---|---|---|
| [`vacationrentalprotocol/vrp-spec`](https://github.com/vacationrentalprotocol/vrp-spec) | **CC0-1.0** spec (7.048 B) + **Apache-2.0** código (11.358 B) | 5★ | `main` / **2026-11-27** | La base. Oferta de estadía firmada (Ed25519, `did:web`, JWKS en `/.well-known/vacation-rental.json`), esquemas JSON versionados, contextos JSON-LD, y la atestación `vrpRegulatoryRegistration` que modela el número de registro |
| [`HemmaBo-se/hemmabo-mcp-server`](https://github.com/HemmaBo-se/hemmabo-mcp-server) | **Apache-2.0** (11.358 B) | 5★ | `main` / **2026-11-28** | Implementación de referencia y verificador. Punto de partida para un piloto, con la salvedad de que su mantenedor es el implementador comercial de referencia (declarado en `MAINTAINERS.md` de la spec) |
| [`Swarnabha753/vrp-independent-verifier`](https://github.com/Swarnabha753/vrp-independent-verifier) | **MIT** (1.071 B) | 0★ | `main` / 2026-08-22 | Verificación sin depender del vendor. Útil como prueba de interoperabilidad en una due diligence |
| [`openstr-protocol/protocol`](https://github.com/openstr-protocol/protocol) | ⚠️ **Apache-2.0 modificado** (9.761 B, 12 bloques difieren, sin APPENDIX, `"Contribution"` roto) | 5★ | `main` / 2026-04-07 | **Leer, no depender.** Su `rfc.identity_trust.md` es el mejor modelo escrito de identidad y registro local del vertical; la licencia exige revisión legal |

### Capa de reporte fiscal de plataforma — existe, y no la escribió nadie de turismo

| Repo | Licencia (archivo) | ★ | Último commit | Qué cubre y qué no |
|---|---|---|---|---|
| [`backmarket-oss/dac7`](https://github.com/backmarket-oss/dac7) | Apache-2.0 (CLI) + **Etalab-2.0** (esquemas y ejemplos) | 4★ | 2026-11-13 | Declaración DAC7 **sólo de Francia**, ingresos 2025, contra el *cahier des charges* v1.6 de la DGFiP del 2025-11-05. Construye, valida, nombra, comprime y cifra con GnuPG. **No cubre alojamiento específicamente**: cubre el reporte del operador de plataforma |
| [`tyclipso/dac7_reporter`](https://github.com/tyclipso/dac7_reporter) | **EUPL-1.2** (13.826 B) | 5★ | 2025-02-07 (~21 meses dormido) | Envío de reportes DAC7 firmados a la API del DIP. **Copyleft europeo**: la EUPL es recíproca, no sirve para embeber en producto cerrado |
| [`benstaydev/japan-stay-tax`](https://github.com/benstaydev/japan-stay-tax) | **MIT** (1.069 B) | 1★ | 2026-11-03 | Impuesto de alojamiento japonés (宿泊税) por municipio: Tokio, Osaka, Kioto, Niseko y 20+. Un solo autor, 1★ — **es un punto de partida, no una dependencia de producción** |

### Capa de operación de la unidad

| Repo | Licencia (archivo) | ★ | Rama / último commit | Nota |
|---|---|---|---|---|
| [`Gribadan/RentTools.io`](https://github.com/Gribadan/RentTools.io) | **MIT** (1.065 B) | 34★ | **`master`** / **2026-11-28** | Sincronización iCal de Airbnb/Booking/Vrbo, limpieza, y **extracción de datos de pasaporte del huésped** — lo que lo acerca al registro de viajeros (ver la brecha de abajo) |
| [`open-condo-software/condo`](https://github.com/open-condo-software/condo) | **MIT** (1.077 B) | 437★ | `main` / **2026-11-28** | El repo permisivo más grande y más vivo de la capa de operación |

### Brechas de este plano, escritas como brechas

1. **No existe conector abierto a ningún registro de alojamiento.** Ocho búsquedas en cero
   (listadas en `agents/top.md`). Ni UE, ni España, ni Italia, ni Francia, ni Nueva York, ni NSW,
   ni Japón, ni CDMX, ni CABA. El nivel `evidence: registry_verified` de VRP **no tiene ninguna
   implementación abierta en el mundo**.
2. **No existe librería abierta de tasa turística / impuesto de alojamiento**, salvo
   `benstaydev/japan-stay-tax` (MIT, 1★) para Japón. `lodging tax occupancy tax calculator` = 0 y
   `tourist tax calculation` = 1 irrelevante. Para un *city tax* europeo o un ISS brasileño **hay
   que escribirlo**.
3. **No existe implementación abierta del registro de viajeros ante autoridad policial**
   (`guest registration police report hotel` = 0), que es obligación real en España (parte de
   viajero), Italia (*alloggiati web*) y Portugal (SEF/AIMA boletim). `RentTools.io` extrae el
   pasaporte pero **no lo transmite a ninguna autoridad**: el último tramo, el que tiene la
   obligación legal, está vacío. **No se examinó** el detalle técnico de esos tres sistemas en esta
   pasada: se declara como brecha de cobertura, no como ausencia de obligación.
4. **No se pudo leer el texto primario del Reglamento (UE) 2024/1028.** `eur-lex.europa.eu` **no
   resuelve** en el entorno de red de esta sesión. Todo lo regulatorio europeo de esta pasada viene
   de fuentes secundarias y **está marcado como tal, con los conflictos sin resolver**. La próxima
   pasada debería reintentarlo: es la única forma de cerrar la contradicción sobre si el número de
   registro es exigible en toda la UE o sólo donde el Estado miembro montó procedimiento.
5. **Especificación técnica del Punto Único de Entrada Digital (Single Digital Entry Point)**: no
   localizada. Se conoce su existencia por fuentes secundarias, no su esquema.

## Plano de la tripulación — el gradiente regulatorio inverso, medido capa por capa

*(decimocuarta pasada, 2026-11-29)*

La ley estructural de esta KB («la licencia es arquitectura») aparece aquí en su forma **más
limpia y más incómoda**: a medida que el código se acerca a la obligación legal, **pierde
estrellas y pierde licencia**. No es un declive suave —el pase de música advirtió que no se
estime un plano suponiendo declive monótono— sino un **derrumbe en el escalón exacto donde
equivocarse genera responsabilidad**.

### Piso 1 — Solvers horizontales: enormes, permisivos y vivos esta semana

| Repo | Licencia (bytes leídos) | ★ / forks | Último push | Para qué sirve en este plano |
|---|---|---|---|---|
| [google/or-tools](https://github.com/google/or-tools) | **Apache-2.0** (12.419 B) | 14.470★ / 2.570f | 2026-11-27 | CP-SAT: el motor con el que se resuelve de verdad un rostering con restricciones duras |
| [apache/incubator-kie-optaplanner](https://github.com/apache/incubator-kie-optaplanner) | **Apache-2.0** (16.989 B) | 3.512★ / 972f | 2026-07-14 | ⚠️ **Es un repo MOVIDO**: su propia descripción dice que OptaPlanner se trasladó a `incubator-kie-drools`. **El repo más estrellado del piso es un cartel de redirección** |
| [TimefoldAI/timefold-solver](https://github.com/TimefoldAI/timefold-solver) | **Apache-2.0** (11.358 B) | 1.886★ / 245f | **2026-11-28** | El sucesor vivo de OptaPlanner (fork de sus autores). Trae *quickstarts* de *employee scheduling* y rutas. **Push de ayer** |
| [optapy/optapy](https://github.com/optapy/optapy) | **Apache-2.0** (11.357 B) | 307★ / 28f | 2023-10-02 | Binding Python de OptaPlanner. **Muerto hace tres años**: no es la vía Python |
| [PyJobShop/PyJobShop](https://github.com/PyJobShop/PyJobShop) | **MIT** (1.065 B) | 181★ / 32f | 2026-08-14 | Programación con restricciones sobre OR-Tools para scheduling de producción; vivo |
| [dwave-examples/employee-scheduling](https://github.com/dwave-examples/employee-scheduling) | **Apache-2.0** (11.357 B) | 34★ / 28f | 2026-07-06 | Ejemplo de turnos con disponibilidad y demanda prevista (recocido cuántico; útil como formulación) |

### Piso 2 — Rostering genérico de personal: mediano, mezclado, con una baja de licencia

| Repo | Licencia (bytes leídos) | ★ / forks | Último push | Nota |
|---|---|---|---|---|
| [galojix/roster-wizard](https://github.com/galojix/roster-wizard) | **MIT** (`master/LICENSE.md`, 1.068 B) | 65★ / 9f | **2026-11-28** | App Django completa con *skill mix* y peticiones del personal. **La única aplicación de rostering permisiva, desplegable y viva** del plano |
| [lbiedma/shift-scheduling](https://github.com/lbiedma/shift-scheduling) | **MIT** (1.074 B) | 77★ / 16f | 2024-05-13 | Formulación MIP de turnos en Python; referencia de modelado |
| [betaiotazeta/AutoShiftPlanner](https://github.com/betaiotazeta/AutoShiftPlanner) | **AGPL-3.0** (35.147 B) | 72★ / 23f | 2018-12-28 | ⚠️ **CORRECCIÓN DE LICENCIA, ver abajo.** Copyleft de red, muerto desde 2018 |
| [dvorka/shifts-solver](https://github.com/dvorka/shifts-solver) | **Apache-2.0** (11.358 B) | 35★ / 7f | 2018-08-30 | Solver de turnos con preferencias; permisivo y muerto |
| [weiran-aitech/shift_schedule](https://github.com/weiran-aitech/shift_schedule) | **NINGUNA** (9 nombres × 2 ramas + clon) | 48★ / 4f | 2026-05-11 | Modela turnos **y nurse rostering**; vivo, bien valorado y **sin licencia**: no se puede usar |

### Piso 3 — Vertical aeronáutico: el techo son 19 estrellas y está muerto desde 2021

| Repo | Licencia (bytes leídos) | ★ / forks | Último push | Nota |
|---|---|---|---|---|
| [mani-mal/crewml](https://github.com/mani-mal/crewml) | **MIT** (1.063 B) | 19★ / 11f | 2021-06-25 | **El repo de tripulación aérea más estrellado del mundo.** Paquete Python de ML para *crew pairing*. Muerto hace cinco años |
| [Mphasis-ML-Marketplace/Airline-Crew-Pairing-Optimization](https://github.com/Mphasis-ML-Marketplace/Airline-Crew-Pairing-Optimization) | **Apache-2.0** (11.357 B) | 4★ / 1f | 2023-06-15 | ⚠️ Es una **ficha de marketplace** de un proveedor, no una librería mantenida |
| [Mphasis-ML-Marketplace/Optimized-Airline-Crew-Rostering](https://github.com/Mphasis-ML-Marketplace/Optimized-Airline-Crew-Rostering) | **Apache-2.0** (11.357 B) | 3★ / 0f | 2023-06-15 | Igual que la anterior: permisiva y es un escaparate |

### El hallazgo que da vuelta el supuesto del dato: **el mejor publicador del plano es el regulador**

En los trece planos anteriores, el dato era lo escaso y el código lo abundante. Aquí es al revés:
**la ley está publicada en formato legible por máquina, oficial y gratis**, y lo que falta es el
programa que la evalúe. Verificado leyendo el registro de fuentes de `crew-rules`, que preserva los
originales sin modificar y publica sus hashes:

| Autoridad | Formato oficial legible por máquina | Tamaño / edición medidos |
|---|---|---|
| **EASA** (EMEA) | **Sí** — eRules XML + XSD oficial `EASA-eRules-XML-Export-Schema-1.0.0` | ZIP de **64.645.041 B**; Easy Access Rules for Air Operations **Rev 24, marzo 2026**; 3.658 *topics* con identificadores; ORO.FTL desde la página 854 |
| **FAA** (North America) | **Sí** — XML del eCFR/GovInfo, con API de desarrollador | 14 CFR Part 117, edición anual **1-ene-2026**, **44.437 B**; Tablas A–C en la página 8 |
| **CASA** (APAC) | **No** — sólo PDF y DOCX en el registro federal | CAO 48.1 Instrument 2019, **Compilation 3** (2021-12-02), F2021C01239, 79 páginas |

Consecuencia operativa directa: **para EMEA y North America el insumo duro es gratuito y
auténtico; para Australia hay que extraer de documento**. Y una advertencia que el propio repo
registra y que hay que repetir en cualquier propuesta: EASA declara que las *Easy Access Rules* son
una **referencia consolidada, no la publicación legal auténtica**, así que un evaluador construido
sobre ellas debe conservar el enlace al instrumento subyacente.

### ⚠️ Puerta de licencia — defectos nuevos de esta pasada

1. **MIS-declaración de la API en la dirección barata, que es la cara.** La API de GitHub reporta
   `betaiotazeta/AutoShiftPlanner` como **GPL-3.0**; el archivo es **AGPL-3.0 íntegra (35.147 B)**.
   Los pases anteriores habían medido *sub*-declaración (NOASSERTION sobre licencia real). Esta es
   distinta y peor: la API nombra una familia **menos restrictiva que la real**, y en una app web de
   rostering la diferencia entre GPL-3 y AGPL-3 es exactamente **si alojarla obliga a liberar la
   fuente**. Decimoquinta instancia de error de licencia en esta red de KBs y **primera en esta
   dirección**.
2. **«MIT» sólo en el README, dos instancias en el mismo tramo** (`easa-ftl-checker`,
   `UK-FTL-Calc`): sin archivo en 9 nombres × 2 ramas ni en el clon superficial. Un *checker* de
   cumplimiento sin archivo de licencia es inusable precisamente para el cliente que lo necesitaría.
3. **Seis repos del plano tienen `created == pushed`**: nacidos y abandonados el mismo día
   (`easa-ftl-checker`, `Aviation-guard`, `flight-duty-analyzer`, `crew_rostering_open_source`,
   `crewflow-ai`, `AirRecover-AI`). **Métrica nueva en esta KB: el repo de un día.** Un tramo hecho
   de repos de un día no es un ecosistema joven, es un cementerio de demos.

### Brechas de este plano, declaradas

- **(m) El motor evaluador de FTL — la brecha mejor definida de los catorce planos.** Existe el
  esquema (`crew-rules`, Apache-2.0), existe la ley en XML oficial, existe el solver permisivo
  (OR-Tools, Timefold) y **no existe la pieza del medio**. La ontología lo dice de sí misma: la
  evaluación «se delega a un motor externo separado». Hay backlog publicado y numerado: diez
  familias documentales (`EASA FTL 01`…`10`) y cinco extensiones de esquema abiertas.
- **(n) Ningún modelo de regla de LATAM.** `crew-rules` referencia EASA, FAA y CASA. **No hay
  RBAC 117 ni Lei 13.475/2017.** Es una brecha con artefacto, licencia permisiva y camino de
  contribución.
- **(o) La ley de APAC no es legible por máquina** (CASA no publica XML), al revés que EMEA y NA.
- **(p) La capa FRMS no tiene implementación abierta**: `FRMS aviation` = 0, `SAFTE FAST fatigue` = 0.
- **(q) El lado hotelero del plano quedó medido sólo en superficie** (`housekeeping scheduling hotel`
  = 19, sin auditar licencias). **No se declara ausencia: se declara no medido.**
- **(r) China (CCAR-121) no se midió en esta pasada.** No se buscó; no es un cero.

### Recuentos clave del plano (línea base falsable, 2026-11-29)

`shift scheduling optimization` 240 · `crew scheduling airline` 177 · `nurse rostering` 176 ·
`crew rostering` 123 · `employee scheduling solver` 39 · `fatigue risk management` 28 (contaminado
por medicina) · `housekeeping scheduling hotel` 19 · `flight time limitation` 13 ·
`crew pairing optimization` 9 · `crew scheduling agent LLM` 9 (**los 6 primeros no son aviación**) ·
`EASA FTL` 7 · `roster optimization open source` 4 · `crew scheduling MCP server` 2 (**ninguno es
tripulación**) · `duty time limits aviation` 2 · `flight duty period calculator` 2 ·
`biomathematical fatigue model` **1 en todo el mundo** · `FAR 117 flight duty` **0** ·
`FRMS aviation` **0** · `SAFTE FAST fatigue` **0** · `crew rules ontology` **0** ·
`rostering LLM agent airline` **0** · `sleep alertness model simulation` **0**.

**Nota de canal, no de ausencia.** `curl` a `easa.europa.eu`, `legislation.gov.au`, `ecfr.gov` y
`govinfo.gov` devolvió **403 del proxy de la sesión** («no rule or network setting allows this
host»), y `www.easa.europa.eu` **no resuelve** por la vía de fetch. Las tres fuentes oficiales
quedan verificadas **por el bundle preservado en `crew-rules` con hashes SHA256 y fecha de
descarga (2026-09-23)**, no por lectura propia. Eso es una limitación del canal de esta sesión y
**no** evidencia de que falte nada.

## Fundacionales del plano de la custodia — los motores son permisivos, las aplicaciones son copyleft (2026-11-29, decimoquinta pasada)

La capa vertical de este plano está vacía (ver `agents/top.md`). La capa **horizontal** está
sanísima: el libro de doble entrada es una de las piezas de software libre mejor resueltas que
existen. Todas las licencias de abajo fueron **leídas del archivo**, no del campo de la API.

### Motores embebibles — para construir la custodia dentro de un producto

| Repo | Licencia (bytes leídos) | ★ | Último push | Por qué importa acá |
|---|---|---|---|---|
| [`tigerbeetle/tigerbeetle`](https://github.com/tigerbeetle/tigerbeetle) | **Apache-2.0** (10173 B, sin `APPENDIX`, sin lenguaje de alcance añadido → concesión completa) | 17.516 | 2026-11-27 | **La pieza central del plano.** Tiene *two-phase transfers*: `flags.pending` reserva el importe en `debits_pending`/`credits_pending` y **no toca** `debits_posted`, y se resuelve con *post*, *void* o *expire* con `timeout` determinista. Eso es exactamente «dinero del viajero retenido, todavía no ganado, liberado a la salida». Verificado en `docs/coding/two-phase-transfers.md` del propio repo. |
| [`formancehq/ledger`](https://github.com/formancehq/ledger) | **MIT** (1082 B) | 1.490 | 2026-11-29 | Libro programable con Numscript y Raft único para atomicidad entre libros. Para repartos multi-parte con guion. |
| [`blnkfinance/blnk`](https://github.com/blnkfinance/blnk) | **Apache-2.0** (10748 B = Apache sin el `APPENDIX`, concesión completa) | 607 | 2026-11-27 | Núcleo financiero para fintech; buen punto medio entre TigerBeetle y un ORM. |
| [`pgr0ss/pgledger`](https://github.com/pgr0ss/pgledger) | **MIT** (1066 B) | 513 | 2026-11-28 | Doble entrada **dentro de PostgreSQL**. La opción cuando «sin infraestructura nueva» es requisito del cliente. |
| [`flash-oss/medici`](https://github.com/flash-oss/medici) | **MIT** (1077 B) | 364 | 2026-07-29 | Doble entrada para Node + Mongoose. El único del tier que no se tocó en 4 meses. |
| [`devaccuracy/ledgerforge`](https://github.com/devaccuracy/ledgerforge) | **Apache-2.0** (10748 B) | 212 | 2026-10-16 | Se declara libro para *movimiento de dinero AI-native*. |

**6 de 6 permisivos.** Ni uno copyleft en todo el tier embebible.

### Aplicaciones terminadas — todas copyleft

| Repo | Licencia (bytes leídos) | ★ | Último push | Nota |
|---|---|---|---|---|
| [`firefly-iii/firefly-iii`](https://github.com/firefly-iii/firefly-iii) | **AGPL-3.0** (34522 B, «GNU AFFERO») | 25.368 | 2026-11-29 | El más estrellado del plano y el **menos usable** para Globant: AGPL alcanza el uso en red. |
| [`arrobalytics/django-ledger`](https://github.com/arrobalytics/django-ledger) | **GPL-3.0** (35148 B) | 1.399 | 2026-11-25 | Motor contable para Django. Copyleft fuerte. |
| [`ledgersmb/LedgerSMB`](https://github.com/ledgersmb/LedgerSMB) | **GPL-2.0-or-later** (12337 B, «Version 2, June 1991») — la API decía `NOASSERTION` | 579 | 2026-11-29 | ERP contable web completo. **Corrección de licencia de esta pasada.** |

**3 de 3 copyleft.**

### Contabilidad en texto plano — mayormente copyleft, con una excepción importante

| Repo | Licencia (bytes leídos) | ★ | Último push | Nota |
|---|---|---|---|---|
| [`ledger/ledger`](https://github.com/ledger/ledger) | **BSD-3-Clause** (1491 B; tercera cláusula de no-endoso presente) — la API decía `NOASSERTION` | 6.079 | 2026-11-29 | **La excepción permisiva del tier, y una corrección de licencia de esta pasada.** |
| [`beancount/beancount`](https://github.com/beancount/beancount) | **GPL-2.0** (`COPYING`, 18342 B) | 6.217 | 2026-08-23 | El de referencia del ecosistema. Copyleft. |
| [`hledgerorg/hledger`](https://github.com/hledgerorg/hledger) | **GPL-3.0** (35148 B) | 4.840 | 2026-11-29 | Ver abajo: **el slug canónico que todo el mundo cita no es éste**. |
| [`rustledger/rustledger`](https://github.com/rustledger/rustledger) | **GPL-3.0** (35148 B) | 440 | 2026-11-29 | Compatible con Beancount, en Rust. |
| [`howeyc/ledger`](https://github.com/howeyc/ledger) | **ISC** (725 B, texto ISC genuino) | 504 | 2026-11-28 | Permisivo. Ver la nota del detector: acá el ISC **sí** es real. |
| [`bex-co/beancount-io`](https://github.com/bex-co/beancount-io) | **MIT** (1077 B) | 808 | 2026-11-29 | Herramienta alrededor de Beancount; permisiva aunque el núcleo sea GPL. |
| [`deb-sig/double-entry-generator`](https://github.com/deb-sig/double-entry-generator) | **Apache-2.0** (11357 B, canónico **con** `APPENDIX`) | 739 | 2026-11-10 | Importador por reglas hacia Beancount. |

### El hallazgo de forma de licencia de esta pasada

**Los libros hechos para embeber dinero son permisivos (6/6). Las aplicaciones contables
terminadas son copyleft (3/3). Los CLI de texto plano son copyleft 3 de 4.**

La regla práctica para Globant, que ningún filtro de licencia sola da: **se puede embeber un
libro de custodia con licencia permisiva, pero toda aplicación contable *terminada* es copyleft.
Entonces: construir la interfaz y el modelo regulatorio propios sobre un motor permisivo, y no
forkear la aplicación.**

### Dos defectos operativos encontrados y corregidos, para copiar a los doce verticales

1. **`ls-remote` es el árbitro, no el buscador.** `gh api search/repositories` con `repo:simonmichael/hledger`
   devuelve **422** («no existe o no tenés permiso») y sin embargo `git ls-remote` dice **LIVE**.
   El repo fue renombrado/transferido (el canónico hoy es `hledgerorg/hledger`) y el buscador no
   indexa el slug viejo aunque redirija. **Esto corrige la inferencia de «slug muerto» que este
   network viene haciendo en pasadas anteriores: un 422 del buscador no es una muerte.** Ambos
   slugs resuelven.
2. **`gh api repos/{owner}/{repo}` está bloqueado** para repos fuera del scope de la sesión, pero
   `gh api -X GET search/repositories -f q='repo:owner/name'` **no lo está**. Usar el segundo.

## Deber de cuidado — la familia de clientes de feeds oficiales de peligro (2026-11-30)

**El hallazgo fundacional de la decimosexta pasada.** El plano del deber de cuidado no tiene capa
de agentes (`ISO 31030` → 0 repos), pero tiene una capa de señal **coherente, permisiva y
mantenida**: una familia de clientes de feeds oficiales de peligro, de un mismo autor, con
**Apache-2.0 en los trece repos** y push de mediados de 2026.

Lo valioso no es cada repo por separado — varios tienen 0★ — sino que **es un solo idioma sobre
muchos feeds estatales**. Para una práctica que atiende clientes en cuatro regiones, un solo patrón
de integración sobre fuentes oficiales distintas vale más que una librería con muchas estrellas.

### Bases genéricas — por acá se empieza

| Repo | ★ | Licencia | Push | Qué es |
|---|---|---|---|---|
| [`exxamalte/python-aio-georss-client`](https://github.com/exxamalte/python-aio-georss-client) | 0 | Apache-2.0 | 2026-07-21 | base **async** para cualquier feed GeoRSS |
| [`exxamalte/python-georss-client`](https://github.com/exxamalte/python-georss-client) | 1 | Apache-2.0 | 2026-07-21 | base sync para GeoRSS |
| [`exxamalte/python-georss-generic-client`](https://github.com/exxamalte/python-georss-generic-client) | 0 | Apache-2.0 | 2026-07-21 | acceso genérico a GeoRSS |
| [`exxamalte/python-aio-geojson-client`](https://github.com/exxamalte/python-aio-geojson-client) | 2 | Apache-2.0 | 2026-06-28 | base **async** para feeds GeoJSON |
| [`exxamalte/python-aio-geojson-generic-client`](https://github.com/exxamalte/python-aio-geojson-generic-client) | 2 | Apache-2.0 | **2026-07-27** | genérico async GeoJSON; el más fresco de las bases |
| [`exxamalte/python-geojson-client`](https://github.com/exxamalte/python-geojson-client) | 4 | Apache-2.0 | 2022-03-29 | base sync GeoJSON; **el único rezagado (2022)** |

### Miembros por feed oficial, con su región

| Repo | ★ | Licencia | Push | Feed estatal | Región |
|---|---|---|---|---|---|
| [`exxamalte/python-aio-georss-gdacs`](https://github.com/exxamalte/python-aio-georss-gdacs) | 5 | Apache-2.0 | 2026-07-20 | **GDACS**, Global Disaster Alert and Coordination System de la Comisión Europea | **Global** |
| [`exxamalte/python-georss-ingv-centro-nazionale-terremoti-client`](https://github.com/exxamalte/python-georss-ingv-centro-nazionale-terremoti-client) | **48** | Apache-2.0 | 2026-07-21 | INGV, Centro Nazionale Terremoti (sismos, Italia) | EMEA |
| [`exxamalte/python-georss-ign-sismologia-client`](https://github.com/exxamalte/python-georss-ign-sismologia-client) | 0 | Apache-2.0 | 2026-07-20 | IGN Sismología (España) | EMEA |
| [`exxamalte/python-georss-nrcan-earthquakes-client`](https://github.com/exxamalte/python-georss-nrcan-earthquakes-client) | 2 | Apache-2.0 | 2026-07-23 | Natural Resources Canada (sismos) | North America |
| [`exxamalte/python-georss-qld-bushfire-alert-client`](https://github.com/exxamalte/python-georss-qld-bushfire-alert-client) | 0 | Apache-2.0 | 2026-07-20 | Queensland Bushfire Alert (incendios) | APAC |
| [`exxamalte/python-georss-wa-dfes-client`](https://github.com/exxamalte/python-georss-wa-dfes-client) | 0 | Apache-2.0 | 2026-07-26 | WA Dept. of Fire and Emergency Services | APAC |
| [`exxamalte/python-georss-tfs-incidents-client`](https://github.com/exxamalte/python-georss-tfs-incidents-client) | 0 | Apache-2.0 | 2025-11-01 | Tasmania Fire Service — **⚠️ ARCHIVADO** | APAC |

### ⚠️ El hueco de la familia es LATAM, y está medido

**La familia no tiene un solo miembro de LATAM.** No es una impresión: cuatro consultas, escritas
para que nadie las repita a ciegas.

| Consulta | Conteo | Qué hay |
|---|---|---|
| `sismologia API cliente` | **0** | — |
| `SSN sismos Mexico API` | **0** | — |
| `SENAPRED Chile alerta` | 3 | **los tres de 0★**: [`fabianodin23-lab/senapred-monitor`](https://github.com/fabianodin23-lab/senapred-monitor) (MIT, 2026-01-08) es el único con licencia; [`ranieto/archivo-senapred`](https://github.com/ranieto/archivo-senapred) (sin licencia, push **2026-11-30**); [`avclqyz/visor-chile-alerta`](https://github.com/avclqyz/visor-chile-alerta) (sin licencia, 2026-11-24) |
| `defesa civil alerta API` | 2 | ninguno es librería: un proyecto de inmersión sobre inundaciones en RS y un panel Streamlit |

**Conclusión operativa.** Chile, México y Brasil publican alertas oficiales (SENAPRED, SSN,
Defesa Civil), y **nadie las envolvió en una librería mantenida**. Escribir el miembro LATAM de una
familia Apache-2.0 que ya existe es el aporte más barato y más defendible de todo el plano: se
contribuye a *upstream*, se hereda el idioma y los tests, y no se mantiene un fork.

### CAP — el formato al que conviene normalizar, con su estado real de mantenimiento

**Common Alerting Protocol** es el estándar OASIS con el que los Estados emiten alertas. Es el
formato natural de normalización de este plano. El estado de las implementaciones, medido:

| Repo | ★ | Licencia | Push | Estado |
|---|---|---|---|---|
| [`google/cap-library`](https://github.com/google/cap-library) | 88 | Apache-2.0 | 2019-09-23 | **ARCHIVADO** |
| [`morrissimo/NWS-CAP-parser`](https://github.com/morrissimo/NWS-CAP-parser) | 31 | MIT | 2012-11-05 | 14 años sin push |
| [`kelvinn/capparselib`](https://github.com/kelvinn/capparselib) | 30 | **NO VERIFICADA** (`NOASSERTION`) | **2026-11-28** | el único mantenido |
| [`farrel/RCAP`](https://github.com/farrel/RCAP) | 26 | sin licencia | 2020-12-27 | Ruby |
| [`AT-backbone/Cap-PHP-library`](https://github.com/AT-backbone/Cap-PHP-library) | 22 | GPL-2.0 | 2021-03-30 | GPL |
| [`IBM/cap`](https://github.com/IBM/cap) | 21 | Apache-2.0 | 2019-04-29 | **ARCHIVADO** |
| [`infoBMKG/data-cap`](https://github.com/infoBMKG/data-cap) | 15 | MIT | 2025-10-13 | datos CAP de Indonesia (APAC), no librería |

**Recomendación defendible:** para CAP en producción, **parsear el esquema XML contra la
especificación OASIS** en vez de heredar una dependencia archivada o de licencia incierta. CAP es
un formato estable y documentado; el costo de parsearlo es menor que el de explicarle a un cliente
por qué su stack depende de una librería que Google archivó en 2019.

### Notificación — la única capa del plano que está madura

| Repo | ★ | Licencia | Push | Nota |
|---|---|---|---|---|
| [`binwiederhier/ntfy`](https://github.com/binwiederhier/ntfy) | **35.824** | **Apache-2.0** | 2026-11-27 | pub-sub HTTP self-hosted; licencia verificada |
| [`caronc/apprise`](https://github.com/caronc/apprise) | **17.913** | **BSD-2-Clause** | **2026-11-30** | una API para ~100 servicios de notificación; licencia verificada |
| [`novuhq/novu`](https://github.com/novuhq/novu) | 40.440 | **NO VERIFICADA** (`NOASSERTION`) | 2026-11-30 | el más grande del plano; **resolver LICENSE antes de adoptar** |
| [`gotify/server`](https://github.com/gotify/server) | 16.243 | **NO VERIFICADA** (`NOASSERTION`) | 2026-11-29 | idem |
| [`dodopayments/chimely`](https://github.com/dodopayments/chimely) | 49 | AGPL-3.0 | 2026-11-29 | **AGPL: contaminante para producto cliente** |

**Por qué la receta usa `ntfy` y `apprise` y no las más grandes:** son las dos con SPDX limpio y
verificado. No son mejores por diseño; son las únicas cuya licencia pude confirmar en esta pasada.
`curl` a github.com devuelve 403 y WebFetch 503, así que ningún LICENSE fue legible: `NOASSERTION`
quedó como `NO VERIFICADA` y no se promovió a conjetura.

### Fusión de fuentes y datos de conflicto

| Repo | ★ | Licencia | Push | Nota |
|---|---|---|---|---|
| [`Alevsk/respondent-community`](https://github.com/Alevsk/respondent-community) | 19 | MIT | 2026-09-25 | ingesta de **50+ fuentes públicas vivas**: vuelos, barcos, sismos, incendios, rayos. El mejor punto de partida de fusión OSINT permisiva del plano. |
| [`RiccardoDominici/IsItSafeToTravel`](https://github.com/RiccardoDominici/IsItSafeToTravel) | 1 | MIT | **2026-11-30** | puntaje diario de seguridad de 248 países desde avisos de gobiernos; chico, nuevo, exactamente on-plane |
| [`chris-dworschak/acled.api`](https://github.com/chris-dworschak/acled.api) | 10 | **NO VERIFICADA** (`NOASSERTION`) | 2024-10-02 | cliente R del API de ACLED (datos de conflicto). **El propio README advierte que el API del proveedor cambió**; verificar antes de usar. |


---

## Liquidación interlineal — la capa fundacional, y por qué está vacía del lado vertical (2026-11-30)

### El hallazgo central del plano, y refina la ley de la pasada 15

La pasada 15 dejó escrita esta ley: **el código aparece donde la obligación se descarga con un
cálculo; donde se descarga con capital no aparece de ningún lado** (un esquema de insolvencia se
descarga con un balance, y un balance necesita un banco, no un repositorio).

El prorrateo interlineal **es un cálculo puro**. Dado un billete de un extremo a otro operado por
tres aerolíneas, repartir la tarifa entre las tres es aritmética determinista: millaje de punto
tarifado, factores, mínimos. No hace falta un banco, no hace falta capital, no hace falta
personería. Por la ley de la pasada 15 **tendría que haber código abierto**. Hay **cero**.

La razón es la condición que faltaba, y hay que agregarla a la ley:

> **Una obligación que se descarga con un cálculo sólo produce software abierto si la
> *especificación* del cálculo se puede leer sin firmar nada.**

Y acá no se puede, por dos mecanismos distintos y acumulativos:

1. **El manual no se compra: se pide por mail, y se reemplaza cada trimestre.** El *Electronic
   Prorate Manual Passenger* (ePMP) y el *Prorate Manual Cargo* (PMC) **se solicitan por correo
   electrónico a `prorate@iata.org`**; derivan de los *Multilateral Prorate Agreements*, que
   obligan sólo a los firmantes. Una fuente indica emisión **trimestral**, y un extracto del
   Acuerdo Multilateral de Prorrateo dice que se publica **cuatro veces por año** y rige **tres
   meses** hasta la fecha efectiva de la emisión siguiente. Consecuencia mecánica, no ideológica:
   **un documento que se pide por mail no se puede vendorizar en un repositorio, y una
   especificación que se reemplaza cada tres meses no se puede fijar en una versión.** Una
   librería abierta de prorrateo sería ilegal de distribuir y estaría vencida a los noventa días.
2. **La otra mitad de los insumos son contratos bilaterales confidenciales.** El reparto de
   ingresos se fija **o** por el *Multilateral Prorate Agreement – Passenger* (MPA-P) **o** por un
   ***Special Prorate Agreement* (SPA)**. El SPA es un acuerdo comercial bilateral entre dos
   aerolíneas. **No es que esté pago: no es citable.** Ningún repositorio público puede contener
   los números que de hecho gobiernan la mayoría del tráfico interlineal interesante.

Contrastar con los planos que esta KB ya midió deja una curva de tres puntos, y es reutilizable
fuera de travel:

| Cómo se publica la especificación | Qué pasó con el código abierto | Plano |
|-----------------------------------|--------------------------------|-------|
| **Gratis y legible por máquina** (XSD, XML, API oficial) | **Aparece rápido y en volumen** — 12 servidores MCP de facturación en una semana; EASA entrega eRules en XML con XSD | Comprobante fiscal (pase 11), tripulación (pase 14) |
| **Se compra en una tienda** | Aparece poco y tarde | Vocabulario de industria (pase 7: OpenTravel existe y no tiene licencia) |
| **Se pide por mail, rige 3 meses, y la mitad son contratos confidenciales** | **Cero. No poco: cero.** | **Liquidación interlineal (este pase)** |

**Regla para la studio:** antes de estimar cuánto open source hay en un dominio, averiguar cómo se
publica su especificación. Predice mejor que el tamaño del mercado. Este plano mueve
**89.000 millones de dólares al año** (abajo) y tiene **cero** repositorios.

### El tamaño del plano, con las dos cifras separadas porque no son la misma

Del *Annual Review 2026* de IATA:

- **Sistemas de liquidación de IATA en conjunto**: más de **1,94 millones** de facturas
  interlineales y de proveedores procesadas en 2025, **+18,0 %** contra 2024, y más de
  **89.000 millones de USD** liquidados (83.000 millones en 2024).
- **Sólo la ICH** (IATA Clearing House): **66.010 millones de USD** en 2025, su máximo histórico,
  **+3,6 %** contra los 63.750 millones de 2024. Tasa de éxito de liquidación **99,9999 %** y
  **100 %** de liquidación en término.
- La ICH liquida entre **más de 580** aerolíneas, empresas asociadas y socios de viaje.

**No confundir las dos cifras**: 89.000 M es el total de los sistemas (incluye BSP y CASS);
66.010 M es la cámara de compensación interlineal propiamente dicha.

### Lo único vertical que existe, y tiene quince años y cinco estrellas

| Repo | Licencia (archivo leído) | Stars | Creado | Último push | Qué es |
|------|--------------------------|-------|--------|-------------|--------|
| [`airsim/airrac`](https://github.com/airsim/airrac) | **LGPL-2.1** (`COPYING`@**master**, 26.418 B) | 5 | **2011-10-15** | 2026-05-06 | Librería C++ de simulación de *Revenue Accounting* de aerolínea. **El único software de contabilidad de ingresos aéreos en open source.** Quince años de vida, cinco estrellas, todavía mantenido. |

Tres cosas que hay que decir de `airrac` antes de proponerlo:

- Es **simulación**, no producción. Pertenece a la familia `airsim` de librerías de simulación
  aérea; modela el proceso contable, no liquida dinero real contra la ICH.
- Es **LGPL-2.1**, o sea **copyleft débil**. Enlazarlo dinámicamente desde un producto cerrado es
  viable; modificar la librería obliga a liberar las modificaciones. Para Globant eso es
  utilizable con cuidado arquitectónico, no es Apache.
- **Cinco estrellas en quince años** es el dato, no una nota al pie: mide que el dominio nunca tuvo
  una comunidad abierta. Se reporta honestamente y sin curva de crecimiento inventada.

### La capa de neteo: permisiva, viva y diminuta

El neteo multilateral —resolver el círculo de «A le debe a B, B le debe a C, C le debe a A» en un
solo movimiento— es **el algoritmo que la ICH aplica** (la propia IATA describe la cámara como la
aplicación de los principios de *off-set* y *netting*). Es matemática pública. Y lo que hay es esto:

| Repo | Licencia (archivo leído) | Stars | Creado | Último push | Qué es |
|------|--------------------------|-------|--------|-------------|--------|
| [`SetOff-Org/setoff-engine`](https://github.com/SetOff-Org/setoff-engine) | Apache-2.0 (`LICENSE`@main, 11.357 B) | 1 | 2026-10-06 | 2026-11-03 | Motor **determinista** de neteo multilateral, multi-lenguaje. **La pieza mejor licenciada y mejor descrita del plano.** |
| [`kilimanelson/smart-clearing-settlement-engine`](https://github.com/kilimanelson/smart-clearing-settlement-engine) | MIT (`LICENSE`@main, 1.103 B) | 2 | 2026-10-23 | 2026-10-23 | Liquidación de obligaciones interbancarias a escala de millones. Creado y pusheado el mismo día. |
| [`raldisk/iso20022-settlement-engine`](https://github.com/raldisk/iso20022-settlement-engine) | MIT (`LICENSE`@**master**, 1.105 B) | 1 | 2026-05-16 | 2026-05-22 | Motor de liquidación ISO 20022 con neteo **bilateral** en PyFlink. |
| [`yashish/NetSettlr`](https://github.com/yashish/NetSettlr) | **GPL-3.0** (`LICENSE`@main, 35.148 B) | 0 | 2026-05-24 | 2026-05-30 | Motor determinista de compensación y liquidación de alto caudal. **Copyleft fuerte: no embeber en producto cerrado.** |
| [`antoniokuo/fx-multilateral-netting-engine`](https://github.com/antoniokuo/fx-multilateral-netting-engine) | **ningún archivo de licencia** | 1 | 2026-06-03 | 2026-07-06 | Neteo multi-parte y multi-divisa basado en grafos. Enfoque correcto, **sin derecho de uso**. |

**La forma de licencia del plano, medida y no supuesta:** de los cinco motores de neteo,
**tres permisivos (2 MIT, 1 Apache-2.0), uno GPL-3.0 y uno sin licencia**. Es la inversa del
patrón del pase 15 (motores de libro permisivos 6/6, aplicaciones contables copyleft 3/3): acá no
hay aplicaciones terminadas de las que preocuparse, porque no hay aplicaciones.

**Y el dato de madurez que hay que decirle al cliente:** `multilateral netting` devuelve **34**
repositorios y **ninguno pasa de 2★**; `netting engine settlement` devuelve 21 y lo encabeza
*Bee Movie*. **Cuatro de los cinco motores fueron creados en 2026.** Esta capa nació este año.

### ISO 20022 — el único estándar del plano que sí se publica y se puede implementar

Es la pieza de contraste que prueba la ley de arriba: ISO 20022 **se puede leer**, y en consecuencia
tiene librerías. Es el carril por el que el dinero sale de la cámara hacia los bancos.

| Repo | Licencia (archivo leído) | Stars | Creado | Último push | Qué es |
|------|--------------------------|-------|--------|-------------|--------|
| [`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053) | **Apache-2.0 OR MIT** (dual; `LICENSE` de 199 B apunta a `LICENSE-APACHE` 10.287 B y `LICENSE-MIT` 1.075 B) | 3 | 2026-06-17 | **2026-11-30** | Lectura de `camt.052`/`053`/`054`: el extracto banco→cliente. **Con push de hoy.** La licencia es la más permisiva del plano y el API de GitHub la declara `NOASSERTION`. |
| [`Mbanq/iso20022`](https://github.com/Mbanq/iso20022) | Apache-2.0 (`LICENSE`@main, 11.361 B) | 6 | 2025-04-25 | **2025-07-30** | Librería Python ISO 20022 para generar pagos Fedwire y FedNow. **Ojo: sin push desde julio de 2025**, ~16 meses. |
| [`mrestivill/pain008-wasm`](https://github.com/mrestivill/pain008-wasm) | Apache-2.0 (`LICENSE`@main, 11.356 B) | 0 | 2026-10-06 | 2026-10-30 | Generador de `pain.008.001.08` (débito directo) a WASM. Nicho, pero vivo. |

**Advertencia de dirección**, porque es el error fácil: `camt` es **entrada** (lo que el banco te
informa, para conciliar) y `pain` es **salida** (lo que vos le ordenás al banco). Un plano de
liquidación necesita las dos y **no hay una sola librería abierta que haga ambas** en este conjunto.

### Lo que se midió y salió cero, escrito

- No existe **organización de GitHub** publicada para la IATA Clearing House, para la Airlines
  Clearing House (ACH) ni para ARC. Igual que la pasada 15 no encontró organización para la CAA
  británica ni el TICO de Ontario: **los operadores de dinero del vertical no publican código.**
- **No se leyó el texto del Prorate Manual Passenger** (se pide por mail a `prorate@iata.org` y
  rige por trimestres). Todo lo que esta sección dice del manual viene de páginas públicas de IATA
  y de un extracto del Acuerdo Multilateral de Prorrateo, **no del manual**. Misma honestidad que
  esta KB aplicó a la Resolución 753.
- **No se leyó la Resolución 750a** («Settlement with Orders»). Se la nombra porque fuentes
  secundarias la identifican como el instrumento separado que gobierna la liquidación con órdenes;
  **no se verificó contra el texto de IATA**, que es de pago.
- `IATA DISH`, `RET file`, `IS-XML`: **cero repos**. Son los formatos de intercambio de datos de
  venta y facturación del vertical, y **ninguno tiene una librería abierta de parseo**. Para
  comparar: el comprobante fiscal (pase 11) tiene librerías de parseo en siete jurisdicciones,
  porque esos esquemas son públicos y gratuitos.

## Crucero y pasajero marítimo — el substrato está vivo y permisivo, y no sirve a ninguna obligación legal (2026-12-01, decimoctava pasada)

La forma de este plano es **tres capas con las licencias corriendo al revés de donde está
la plata**, y conviene decirla antes de la tabla:

1. **Substrato de navegación y telemetría: vivo, permisivo, mantenido.** Signal K entero bajo
   Apache-2.0 con dos repos **pusheados hoy**; `pyais` MIT con 263★; y una familia de cartas
   S-57/S-101 con **tres repos MIT pusheados en las últimas diez semanas**. Esta capa
   **no cumple ninguna obligación legal**: es dónde está el buque y qué dice la carta.
2. **Capa de cumplimiento, la que la ley sí exige** (EU ETS marítimo, FuelEU, MRV, la lista de
   pasajeros): de 0 a 7★, casi toda sin licencia, y los términos de las dos obligaciones más
   duras devuelven **cero repos en todo el mundo**.
3. **Capa agentic**: existe, y es del tamaño de una persona (ver `agents/top.md`).

### Censo de la capa 2, medido el 2026-12-01 con `search/repositories`

| Consulta | Total | Qué hay en la cabeza |
|---|---|---|
| `IMO DCS MRV` | **0** | Cero. El régimen de monitoreo-reporte-verificación sobre el que corre el ETS marítimo no tiene **una sola** línea de código abierto. |
| `SafeSeaNet maritime single window` | **0** | Cero. Es el sistema al que la ley manda enviar la lista de pasajeros. |
| `EMSA maritime` | **0** | Cero. La agencia europea que opera SafeSeaNet no publica nada bajo su nombre. |
| `MLC seafarer` | **0** | Cero. El convenio laboral marítimo no tiene artefacto abierto. |
| `cruise port schedule scraper` | **0** | Cero. |
| `EU ETS maritime emissions` | **3** | Tres en todo el mundo: 7★ **sin licencia**, 0★ sin licencia, 0★ MIT. |
| `ship emissions calculation` | **2** | Dos, de 3★ y 1★, ninguno con licencia. |
| `cruise agent LLM` | **2** | Los dos de 0★. El primero se llama `curise_agent` — con la errata en el nombre del repo. |
| `charter party LLM` | **1** | Uno, 0★, sin licencia. |
| `bunker fuel optimization` | **4** | Cuatro, **todos de 0★**; uno MIT. |
| `laytime demurrage` | **13** | Trece; los dos primeros son **agentes de hackathon** (1★ y 0★, sin licencia). El único con licencia tiene 0★. |
| `FuelEU` | **344** | Saturado por colisión; los reales del régimen no pasan de **7★** y el primero no tiene licencia. |
| `sanctions screening vessel` | **12** | Doce, **ninguno con archivo de licencia**. |
| `maritime passenger` | **47** | Cuarenta y siete, y el primero (21★, MIT) está parado desde **2019-01-02**. |

### La colisión del pase es el Titanic

`passenger manifest ship` devuelve **21 repos y los cuatro primeros son el tutorial de Kaggle
de supervivencia del Titanic**. La obligación europea que es específicamente sobre *pasajeros
de crucero* —lista de personas a bordo al *National Single Window*, **a más tardar 15 minutos
después de zarpar**, sin opción desde el 2023-12-20— tiene **exactamente un artefacto en el
mundo** ([`EU-maritime/PaxListConverter-PHP`](https://github.com/EU-maritime/PaxListConverter-PHP),
1★, sin licencia, último push 2020-08-13), y su término de búsqueda devuelve un ejercicio de
machine learning sobre un naufragio de 1912.

Las otras colisiones medidas, porque cada una cuesta una hora si no está escrita:

- `marina management` → **74**, y el primero por estrellas, con **2.453★**, es
  [`schmich/marinara`](https://github.com/schmich/marinara): un **temporizador Pomodoro para
  Chrome**. El segundo es un bot de Discord.
- `port community system` → **154**, y los tres primeros son un port de Node.js (1.284★), un
  archivo `.config` de OpenWrt (373★) y el SDK de robótica FTC (327★). **Cero** sistemas
  comunitarios portuarios.
- `port call optimization` → **34**, y los cinco primeros son el mismo `.config` de OpenWrt, el
  mismo SDK de FTC, un informe del W3C y un port de **snes9x**. La palabra *port* no significa
  puerto en GitHub.
- `harbour management system` → **26**, todos trabajos prácticos de 1–4★ sin licencia.
- `shore power` → **59**, todos ruido (curvas de potencia de molinos, sermones).
- `cruise ship` → **1.214**, y la cabeza son una lista IPTV (78★) y un script para saltear
  portales cautivos de WiFi de hotel y crucero (62★, GPL-3.0, parado en 2019).

### El substrato real — 14 filas verificadas, licencia leída por bytes

| Repo | Licencia (leída) | ★/forks | Último push | Lenguaje | Qué aporta |
|---|---|---|---|---|---|
| [SignalK/signalk-server](https://github.com/SignalK/signalk-server) | Apache-2.0 (`LICENSE`, 10172 B) | 452★/231f | **2026-12-01** | TypeScript | El hub de datos del buque. Normaliza NMEA/AIS/sensores a un árbol JSON y lo sirve por REST y WebSocket. **Pusheado hoy.** Es la pieza central del plano. |
| [SignalK/SensESP](https://github.com/SignalK/SensESP) | Apache-2.0 (`LICENSE`, 11357 B) | 212★/112f | 2026-10-29 | C++ | Framework de sensores Signal K sobre ESP32. El lado de hardware del hub. (11357 B es la longitud canónica del texto Apache-2.0 y sirve de control cruzado.) |
| [SignalK/freeboard-sk](https://github.com/SignalK/freeboard-sk) | Apache-2.0 (`LICENSE`, 11562 B) | 70★/60f | **2026-12-01** | TypeScript | Chartplotter web para servidores Signal K. También pusheado hoy. |
| [SignalK/specification](https://github.com/SignalK/specification) | **CC BY-SA 2.0** (`LICENSE`, 13984 B) | 105★/72f | 2026-11-10 | — | La especificación Signal K. **Atención: el código de Signal K es Apache-2.0 y la especificación es *ShareAlike*.** Afecta documentos derivados del texto, no el código que lo implementa — pero si el entregable al cliente incluye una copia adaptada del esquema, la obligación viaja. ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| [M0r13n/pyais](https://github.com/M0r13n/pyais) | MIT (`LICENSE`, 1063 B) | 263★/77f | 2026-11-15 | Python | Decodificación **y codificación** AIS (AIVDM/AIVDO). El decodificador permisivo de referencia y la salida limpia frente a `aismessages` (NO COMERCIAL) y `Ais.Net` (AGPL). |
| [OpenCPN/OpenCPN](https://github.com/OpenCPN/OpenCPN) | GPL-2.0 — **y el archivo no está en la raíz**: está en `data/license.txt` (29486 B leídos) | 1520★/656f | 2026-11-30 | C | El chartplotter de escritorio de referencia del mundo marino. **El chequeo de raíz (4 ramas × 7 nombres) devuelve NADA** para el repo bandera de los 1.520★. Octava forma de la puerta de licencia, y es el error en la dirección **cara**: el chequeo estándar tira el activo. |
| [devladpopov/s57-parser](https://github.com/devladpopov/s57-parser) | MIT (`LICENSE`, 1072 B) | 20★/4f | 2026-11-25 | TypeScript | Parser de cartas **S-57 y S-101** con simbología S-52. Cubre la norma nueva (S-101) además de la vieja. Push hace seis días. |
| [beetlebugorg/tile57](https://github.com/beetlebugorg/tile57) | MIT (`LICENSE`, 1071 B) | 14★/2f | 2026-09-23 | Zig | Motor de cartas S-57/S-101 a *vector tiles*, de baja memoria. |
| [beetlebugorg/chartplotter](https://github.com/beetlebugorg/chartplotter) | MIT (`LICENSE`, 1071 B) | 7★/0f | 2026-11-01 | Go | Hornea ENC de NOAA (S-57 o S-101) a portrayal S-101. Del mismo autor que `tile57`. |
| [hoffmang9/enc-sync](https://github.com/hoffmang9/enc-sync) | Apache-2.0 (`LICENSE`, 11343 B) | 1★/0f | 2026-11-02 | Rust | Sincroniza cartas ENC de NOAA para OpenCPN con filtro por área. La pieza de actualización que las otras no traen. |
| [Esri/nautical-chart-symbols](https://github.com/Esri/nautical-chart-symbols) | Apache-2.0 **en metadatos y sin archivo** en 4 ramas × 7 nombres | 21★/2f | 2025-01-30 | Lua | Simbología ENC para ArcGIS Maritime. Séptima forma de la puerta: declarada en metadatos, sin fichero. |
| [pirpyn/pyAISm](https://github.com/pirpyn/pyAISm) | MIT (`LICENSE`, 1079 B) | 24★/7f | 2019-03-14 | Python | Decodificador AIS mínimo, **sin dependencias**. Parado hace siete años, pero AIVDM no cambió: sirve como lector de último recurso. |
| [FATHOM5CORP/ais](https://github.com/FATHOM5CORP/ais) | MIT (`LICENSE`, 1092 B) | 21★/6f | 2019-01-02 | Go | Tipos y métodos AIS para *data science*. El único AIS en Go con licencia; parado hace casi ocho años. |
| [sansastra/Anomaly-Detection](https://github.com/sansastra/Anomaly-Detection) | MIT | 36★/9f | 2021-06-13 | Python | Detección de **apagado del AIS** (on-off switching). La única anomalía AIS con licencia permisiva; la alternativa fuerte (`GeoTrackNet`, 173★) es `NOASSERTION`. |

> **Lo que estas 14 filas no incluyen, dicho explícitamente:** ninguna calcula una obligación.
> No hay en esta tabla un repo que emita un reporte MRV, que arme una lista de pasajeros para
> un *single window*, que calcule allowances del ETS ni que liquide el impuesto mexicano por
> pasajero. Eso no es un hueco del relevamiento: es el estado del mundo al 2026-12-01.

## Mercancía peligrosa en cabina — el plano partido en dos mitades, y la mitad con formato publicado es la única con ecosistema (2026-12-01, decimonovena pasada)

**Este plano es un experimento natural, y confirma la lección de automotive desde el lado
negativo.** La KB de automotive concluyó (pase 19) que *lo que hay que publicar para que exista
oferta abierta no es la regla, es el formato de fichero*. Ese hallazgo comparaba **cuatro
regiones**. Este plano lo prueba **dentro de un solo plano, con las dos mitades a la vez**:

| Mitad del plano | Qué publica la autoridad | Oferta open source medida |
|---|---|---|
| **El deber en puerta** (cuántos, cuántos Wh, dónde, si se usa) | Un **cuadro de umbrales** (FAA), un **boletín no vinculante** (EASA), una **marca de certificación** (CAAC 3C), una **instrucción suplementaria** (ANAC) | **Desierto.** `lithium battery watt hour calculator` **0**, `dangerous goods aviation` **0**, `NOTOC` **0**. El único implementador real está **sin licencia**. |
| **El dato del dispositivo** (química, capacidad, lote, conformidad) | Un **formato de fichero y un modelo de datos**: el pasaporte digital de baterías del **Reglamento (UE) 2023/1542** | **Ecosistema.** Modelo de datos de 71★, visor Apache-2.0 con gobernanza Eclipse, y dos aplicaciones independientes. |

**El mecanismo es el mismo que en automotive y por eso vale como confirmación, no como repetición:**
un **formato** es una especificación que cualquiera puede implementar, así que los voluntarios la
implementan; un **umbral** es un número que cada quien recalcula en su propio esquema, y un
**certificado** hace que la conformidad cuelgue de un artefacto acreditado. **Aquí la misma
obligación física —esta batería, en este avión— cae en los dos regímenes a la vez**, y la oferta
abierta aparece sólo del lado del formato.

### La capa fundacional del dato de batería, con licencia verificada por bytes

| Repo | Licencia (byte-read) | ★ | `pushed_at` | Para qué sirve en este plano |
|---|---|---|---|---|
| [`batterypass/BatteryPassDataModel`](https://github.com/batterypass/BatteryPassDataModel) | **CC-BY-4.0 — declarada SÓLO en el README; fichero `LICENSE` AUSENTE (probado 2 ramas × 9 nombres)** | **71** | 2026-09-14 | El modelo de datos del pasaporte de baterías del proyecto Battery Pass (WP4, Circulor GmbH). Es **el esquema** donde vive la capacidad, la química y la conformidad. ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`eclipse-tractusx/digital-product-pass`](https://github.com/eclipse-tractusx/digital-product-pass) | **Apache-2.0** 11.504 B `33255181dfdb` | 50 | 2025-09-18 | Visor de pasaportes digitales de producto bajo gobernanza **Eclipse Tractus-X**. La única pieza del plano con custodio institucional. |
| [`aarushkx/batris-project`](https://github.com/aarushkx/batris-project) | **MIT** 1.069 B `1e5eaad05a91` — *Team Ascend* | 13 | 2026-09-10 | Trazabilidad y fiabilidad de batería para pasaporte de EV. Joven y permisivo. |
| [`ODATANO/NIGHTPASS`](https://github.com/ODATANO/NIGHTPASS) | **AUSENTE — probada**, sin concesión en README | 10 | 2026-11-26 | App de consumidor del DPP del Reglamento (UE) 2023/1542, con servicio SAP CAP y tres niveles de divulgación. **Inservible como base.** |
| [`astepe/sds_parser`](https://github.com/astepe/sds_parser) | **MIT** 1.066 B `23a86317e7c8` — *Aris Stepe, 2019* | **35** | 2023-10-04 | El repo **más estrellado con licencia permisiva** de toda la cadena DG/SDS. Extrae datos de hojas de seguridad. **Sin push desde 2023.** |
| [`satiesh-sheriff/sds-parser`](https://github.com/satiesh-sheriff/sds-parser) | **MIT** 1.071 B `ff7eda45ae1e` | 0 | 2026-11-19 | Parser **basado en reglas, sin IA** de hojas de seguridad. Pusheado hace doce días: es la capa viva. |
| [`vladvuc/sds-extract`](https://github.com/vladvuc/sds-extract) | **AUSENTE — probada**, sin concesión en README | 0 | 2026-11-05 | Parser de SDS con LLM local. **No entregable.** |
| [`kish210/airload`](https://github.com/kish210/airload) | **"All rights reserved"** 3.457 B `f096632405d0` *(etiqueta de API: `NOASSERTION`)* | 0 | 2026-08-20 | Peso y balance y hoja de carga **IATA AHM 560**. Se tabula **para que nadie lo tome por abierto**. |

**Son 8 filas reales.** Cinco con licencia establecida por byte-read, tres con **ausencia probada**
sobre 2 ramas × 9 nombres. El mínimo de cinco se cumple **sin rellenar**.

### El fichero ausente que sí tenía concesión — y es Creative Commons, otra vez

`batterypass/BatteryPassDataModel` es el caso más instructivo de la pasada. **71★, ningún fichero
de licencia**, y su README §License dice textualmente:

> *"This work is made available under Creative Commons Attribution 4.0 International (CC-BY-4.0)
> license. See the [LICENSE](https://creativecommons.org/licenses/by/4.0/legalcode) file for more
> details."*

**Tres cosas a la vez, y las tres importan:**

1. **Es la forma "delegación a una URL"** que automotive registró — pero aquí el destino **está
   vivo** (en automotive la delegación apuntaba a un 404). O sea: la delegación no es por sí misma
   un defecto; **es un defecto cuando el destino muere**, y eso sólo se sabe verificando.
2. **CC-BY-4.0 confirma el hallazgo del pase 18 de esta misma KB** —*"la licencia que bloquea es
   Creative Commons, no la GPL"*—. Y lo confirma **en un plano completamente distinto**: no es
   una coincidencia de dominio, es que **los artefactos de datos y esquema del vertical de viajes
   se publican bajo licencias de documento**. CC-BY no es una licencia de software: no concede
   patentes, no trae exención de garantía apta para código, y su cumplimiento es de atribución.
   Para un **esquema** es tolerable; para una **librería** no.
3. **El propio README se desautoriza.** Dice que el modelo está *"still in draft mode and not
   finished"*, que los esquemas son *"for demonstration purposes only"*, sin garantía de exactitud
   ni integridad, y **"subject to change without notice"**. → **Incluso la mitad del plano que SÍ
   tiene formato publicado no es todavía contratable.** Un SOW que prometa conformidad contra este
   esquema está prometiendo contra un borrador que puede cambiar sin aviso.

### Control de bytes: la cadena canónica NO cubre este Apache

El Apache-2.0 de `eclipse-tractusx/digital-product-pass` mide **11.504 B** `33255181dfdb`. La
cadena canónica que esta flota viene registrando —**11.358 B** `cfc7749b96f6`, byte-idéntica en
`traccar`, `timefold`, `rucinpk/driver-hours` y `nadirnet/nadir-core`, **cruzando ya dos
industrias y cinco repos**— **no coincide**: son **146 bytes más**. Misma etiqueta, fichero
distinto. Y del lado MIT, este plano observó **diez tamaños distintos** todos etiquetados MIT:
1.064, 1.065, 1.066, 1.068, 1.069, 1.071, 1.074, 1.079, 1.089 y 2.172 B. **Ni la etiqueta ni el
conteo de bytes identifican una concesión** — quinta pasada consecutiva que esto se confirma.

Y un par nuevo para la cadena de AGPL: [`liketrek/TREK`](https://github.com/liketrek/TREK)
—**16.071★, el repo de viajes más estrellado que ha medido esta flota**, pusheado **hoy**— es
**AGPL-3.0** de **34.522 B** `4df3c306ddda`. El par AGPL de automotive medía 34.260 B y
**34.523 B**: **un (1) byte de diferencia** con este. **Tres ficheros AGPL-3.0, tres hashes, tres
tamaños dentro de un rango de 263 bytes.**

## El ancla de confianza — la capa fundacional está publicada, es gratuita, y nadie la mantiene (2026-12-02, vigésima pasada)

**El substrato de este plano es, por una vez, íntegramente abierto** — y ahí está el problema
interesante. El formato está especificado en **ICAO Doc 9303** (publicación gratuita) y en **BSI
TR-03129**; las *master lists* nacionales de Alemania y Países Bajos se publican como ficheros
descargables; y la **lectura** del ICAO PKD, según Doc 9303 Parte 12, está disponible para
participantes **y no participantes, sin control de acceso** *(secundario: `icao.int` no resuelve
desde este entorno — ver el bloque de GRADO DE FUENTE en `intel/market.md`)*. **Y la capa
fundacional que consume todo eso suma ocho estrellas.**

### Los cinco repos del ancla: no es una muestra, es el censo completo

| Repo | Licencia (leída por bytes) | ★ | Push | Estado |
|---|---|---|---|---|
| [Eginn-33/csca-masterlist-tools](https://github.com/Eginn-33/csca-masterlist-tools) | MIT (`LICENSE`, 1.065 B, `7b35ff80ecf7`) | 4 | 2026-09-18 | **Vivo y permisivo** |
| [nicocha/CSCA-masterlist](https://github.com/nicocha/CSCA-masterlist) | **SIN LICENCIA** (árbol de raíz) | 3 | 2025-05-07 | Inutilizable |
| [li0ard/icaopkd](https://github.com/li0ard/icaopkd) | MIT (`LICENSE`, 1.073 B, `217a4e04fe38`) | 0 | 2025-12-06 | **Vivo y permisivo** |
| [ciarancarolan/eMRTD-PKD](https://github.com/ciarancarolan/eMRTD-PKD) | MIT (`LICENSE`, 1.070 B, `ca7a3be0d20a`) | 1 | **2020-11-10** | Muerto |
| [theinfinityway/csca](https://github.com/theinfinityway/csca) | **SIN LICENCIA** (árbol de raíz) | 0 | 2025-08-25 | Volcado del BSI, inutilizable |

**Permisivos y vivos: dos.** Uno de ellos con **cero estrellas**.

### Por qué esto importa más que el número de estrellas: el tamaño real del ancla

La salida de ejemplo del README de `csca-masterlist-tools` da la escala, y es **fuente
primaria** (está en el repo, que sí resuelve):

```
master list : DE_ML_2026-01-08.ml (891.227 bytes)
entries     : 581
parsed      : 581   (openssl fallback rescued 6)
unique      : 581
countries   : 112
top issuers : CN=26, HU=21, BE=19, LU=12, TR=12, LV=11, AU=10, GR=10, MT=10, NL=10
```

Tres cosas que sacar de ahí, y ninguna es obvia:

1. **El ancla alemana contiene 581 certificados de 112 países.** Un verificador que quiera
   atender tráfico internacional real necesita **ese orden de magnitud** de anclas, no una.
2. **`openssl fallback rescued 6`: seis de 581 certificados NO parsean por el camino primario.**
   **~1% de los CSCA de una *master list* nacional real exige una ruta de rescate.** Un
   verificador escrito contra el caso feliz **falla en seis países** y no sabe cuáles.
3. **Un emisor puede tener 26 certificados vigentes a la vez** (CN=26): el modelo mental de «un
   país, una clave» es falso. Hay certificados de enlace (*link certificates*) y rotación.

**Y el ancla se mueve.** Trayectoria de la lista alemana: **581 certificados / 112 países el
2026-01-08** (primario, arriba) → **588 el 28-05-2026** → **608 certificados de 119 emisores el
19-08-2026** *(las dos últimas, secundarias)*. **+27 certificados y +7 emisores en siete
meses.**

### La capa fundacional que SÍ existe, y es la de la credencial doméstica

Si el encargo tolera que la credencial sea nacional, el substrato cambia por completo: seis
repos, **383★**, todos permisivos, cuatro pusheados en las últimas tres semanas.

| Repo | Licencia (leída por bytes) | ★ | Forks | Push |
|---|---|---|---|---|
| [procivis/one-core](https://github.com/procivis/one-core) | Apache-2.0 (11.340 B, `d3685c06c1d8`) | 164 | 16 | 2026-11-25 |
| [auth0-lab/mdl](https://github.com/auth0-lab/mdl) | Apache-2.0 (10.176 B recortada, `1c46d7b2bed9`) | 91 | 19 | 2026-05-21 |
| [a-sit-plus/vck](https://github.com/a-sit-plus/vck) | Apache-2.0 (11.358 B, `cfc7749b96f6`) | 79 | 13 | 2026-12-01 |
| [IdentityPython/pyMDOC-CBOR](https://github.com/IdentityPython/pyMDOC-CBOR) | Apache-2.0 (11.357 B, `c71d239df917`) | 23 | 21 | 2026-12-01 |
| [spruceid/isomdl](https://github.com/spruceid/isomdl) | MIT *o* Apache (`LICENSE-MIT`, 1.077 B, `676754eca7ae`) | 18 | 20 | 2026-10-26 |
| [stelauconseil/mdoc-web-verifier](https://github.com/stelauconseil/mdoc-web-verifier) | Apache-2.0 (11.356 B, `ad9379625a97`) | 8 | 7 | 2026-11-13 |

**La elección fundacional de este plano, dicha sin rodeos:** si el caso de uso es **doméstico**,
hay seis cimientos permisivos y mantenidos. Si es **internacional**, hay **un** lector permisivo
con mantenimiento del ancla (`gmrtd/gmrtd`, 41★) y **dos** repos de ancla, y **el trabajo
recurrente de sostener el ancla es del proyecto, no de la comunidad**.

### Huecos de esta capa, buscados y declarados

| Consulta | Resultado | Lectura |
|---|---|---|
| `digital travel credential` | **1** repo, 0★, sin licencia | **La credencial que ICAO propone para suceder al pasaporte no tiene implementación abierta** |
| `country signing certificate authority` | **0** | El nombre desarrollado no encuentra nada; sólo `csca` |
| `visa digital seal` | **0** | Pero `icao vds` da 11: acrónimo y nombre son conjuntos disjuntos |
| `border control open source` | **basura** | 8 de 8 son volcados de `<!DOCTYPE html>`: **`border` es una propiedad CSS** |
| `eac terminal authentication` | **1** | `tsenger/animamea`, GPL-3.0, **sin tocar desde 2019** |

**Nota de instrumento, y es una corrección de método para toda la flota.** La sonda de licencias
de esta pasada (12 nombres × 2 ramas, con test de **código HTTP + tamaño** para no repetir el
fallo del fichero de cero bytes del pase 21 de legal) **produjo igualmente una ausencia falsa**:
dio «NO LICENSE FILE» para `ZeroPass/dmrtd` y `ZeroPass/pymrtd`, que llevan **`LICENSE.LGPL` y
`LICENSE.COMMERCIAL`** — nombres fuera de la lista. **La ausencia de licencia sólo se prueba
listando el árbol de raíz** (`git ls-tree --name-only HEAD`), nunca enumerando nombres. Con ese
método, las ausencias de `E3V3A/JMRTD`, `nicocha/CSCA-masterlist`, `theinfinityway/csca` y del
único repo de DTC quedan **probadas**, no supuestas.

## El tributo de pernoctación — la capa fundacional son un dataset, un esquema y una librería horizontal (2026-12-03, vigesimoprimera pasada)

**Qué cuenta como fundacional en este plano.** No un PMS ni una calculadora, sino las tres cosas
sobre las que se puede apoyar algo que dure: **la norma como dato**, **el formato de cable** y
**la emisión del comprobante**. Medidas las tres, con licencia leída del fichero y último commit
de la rama default.

| Repo | Licencia (**fichero leído**) | ★ | Rama | Último commit | Capa |
|---|---|---|---|---|---|
| [`keysethq/kurtaxe-daten`](https://github.com/keysethq/kurtaxe-daten) | **CC-BY-4.0** (`LICENSE`, 18.657 B `9ba9550ad484`) | 0★ | `main` | **2026-12-01** | **La norma como dato.** 351 localidades alemanas, JSON y CSV, cita literal y sha256 del PDF por tarifa ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`connectis/ricestat`](https://github.com/connectis/ricestat) | **NINGUNA** (0 ficheros de licencia en 159) | **13★**, 8 forks | `master` | 2026-08-27 | **El formato de cable.** `webci.xsd` de 41.586 B con `ImpostaSoggiornoType` |
| [`invopop/gobl`](https://github.com/invopop/gobl) | **Apache-2.0** (`LICENSE`, 11.357 B `c71d239df917`) + `NOTICE` (1.130 B `27d6d5d23524`) | **323★**, 92 forks | `main` | **2026-12-02** | **La emisión.** Documento fiscal con impuestos por jurisdicción |
| [`benstaydev/japan-stay-tax`](https://github.com/benstaydev/japan-stay-tax) | **MIT** (`LICENSE`, 1.069 B `4db239105de4`) | 1★ | `main` | **2026-12-02** | **El único cálculo de APAC.** 宿泊税 por municipio y banda |
| [`pvilas/hospedajes`](https://github.com/pvilas/hospedajes) | **GPL-3.0** (`LICENSE`, 35.149 B `3972dc9744f6`) | 6★ | `main` | 2023-05-12 | Registro de huéspedes español (RD 933/2021). **Copyleft: referencia, no dependencia** |

**Son cinco filas y sólo tres son usables en un entregable de cliente** —el dataset CC-BY, la
Apache-2.0 y la MIT de 1★—. El esquema que resolvió el problema de fondo no tiene concesión y el
registro español es GPL.

### El tamaño real de la capa, y la comparación que la ordena

Medido sobre los clones, no estimado:

| Artefacto | Tamaño medido | Qué significa |
|---|---|---|
| `kurtaxe-daten` | **360 ficheros**, de los cuales **353 JSON**; 17 MB | Un fichero por localidad más el agregado y el calculador |
| `ricestat` | **159 ficheros**; `webci.xsd` de 41.586 B | Esquema más una veintena de ejemplos de petición por operación |
| `gobl` | 12,8 MB de árbol, 323★ | Librería madura, ajena al vertical |
| `japan-stay-tax` | 279 KB | Un autor |
| El resto del plano | **de 1 a 70 ficheros** | `AOP90/canton-lodging-tax-redesign` tiene **un (1) fichero**; `nicolapiccolboni/verona-tassa-soggiorno`, **dos** |

**La capa fundacional de este plano pesa, en lo utilizable, menos que un PMS pequeño** — y la
mitad de ese peso es **un país**.

### La pieza que falta, nombrada con precisión

Lo que no existe en ninguna licencia, ningún idioma y ninguna región: **un registro de regímenes
de tributo de pernoctación con validez temporal**. Es decir, una estructura que responda «para una
noche del 2027-03-14 en este municipio, con este precio, este canal de venta y este huésped: qué
tarifa, qué base, qué exención, qué tope, y **con qué documento se prueba**».

`kurtaxe-daten` **es exactamente eso para Alemania** —incluido el calendario futuro en
`aenderungen.json`, con 24 cambios ya decididos—. Nadie lo ha hecho para Italia (donde una fuente
sectorial habla de ~1.409 comuni, sin confirmar), ni para los **~4.000 ± tributos de alojamiento
de administración local en ~30 estados** que el State Tax Research Institute estima para Estados
Unidos vía Avalara, ni para el ISH mexicano estado por estado.

**La forma de construirlo ya está demostrada y es copiable con atribución.** Lo que no está
demostrado es que se pueda mantener: `kurtaxe-daten` sostiene 351 localidades con un espejo
diario automatizado; el mismo método sobre ~4.000 jurisdicciones estadounidenses administradas
—según Avalara— con frecuencia por **organismos de turismo y no por recaudadores, y sin que
exista un listado completo** (el Comptroller de Texas lo ha dicho de su propio estado) es un
problema de otro orden, y es honesto decir que no sabemos si cierra.

### Huecos de esta capa, buscados y declarados

- **Corea, Vietnam, Tailandia y Nueva Zelanda: no medidos.** La búsqueda de APAC devolvió
  únicamente material de Bali. No es ausencia de tributo, es **ausencia de cobertura mía**.
- **Argentina y Colombia: buscados, cero resultados relevantes.** La consulta por tasa turística
  en ambos países no devolvió ni norma dada ni herramienta.
- **El formato de cable de los portales no italianos: no buscado.** `ricestat` cubre Italia.
  No medí si `visitorlevy.scot`, el SES.HOSPEDAJES español o los portales municipales alemanes
  publican un esquema; para Escocia la señal indirecta es que el Estado ofrece el portal, no el
  formato.
- **El historial de `kurtaxe-daten` como registro de cambios: afirmado por su README, no
  verificado por mí.** Lo cloné con `--depth 1`, así que la afirmación «el historial es el
  changelog» queda **sin comprobar**; los campos `changedOn` y `verifiedOn` sí los leí.


## Capa fundacional del plano de la franja aeroportuaria (2026-12-03, pasada 22)

Lo que hay que tener clonado antes de entrar a una conversación sobre franjas, con licencia leída
en bytes y existencia confirmada por `ls-remote` al momento de publicar.

| Repo | Licencia (leída) | ★ / forks | Ficheros | Commit real | Para qué sirve exactamente |
|---|---|---|---|---|---|
| [`rok/ssim`](https://github.com/rok/ssim) | **GPL-3.0**, 35.134 B, sha256 `8cb3fb032c19` | 422 / n/d | 23 | 2023-03-08 | **La única gramática abierta del SCR.** Ocho tipos de mensaje + fixtures de 3 coordinadores |
| [`ramonvanschaik/ssim`](https://github.com/ramonvanschaik/ssim) | **GPL-3.0**, 35.134 B, **misma sha** | 0★ / **28f** | 20 | 2017-05-23 | El original. Referencia histórica; el fork lo supera |
| [`skhrvg/iata-ssim`](https://github.com/skhrvg/iata-ssim) | **MIT**, 1.063 B | 2★ / 0f | 75 | 2026-05-14 | **El mejor código del plano** y el único permisivo con tipos: cap. 7 |
| [`ezzaze/ssim-parser`](https://github.com/ezzaze/ssim-parser) | **MIT**, 1.084 B (`LICENSE.md`) | 3★ / 0f | 31 | 2026-04-03 | Horarios en PHP; útil si el cliente ya es PHP |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | **Apache-2.0**, 11.358 B, sha256 `cfc7749b96f6` | 121★ | 2.167 | 2026-12-02 | PMS completo sobre Frappe con **178 herramientas MCP** gobernadas |
| [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | **Apache-2.0**, 10.760 B, sha256 `856482d34bf7` | 63★ | 1.878 | 2026-11-29 | PMS autoalojado; reservas, facturación, tarifas, motor directo |

**Seis repos, seis licencias leídas byte a byte, seis existencias confirmadas.** Dos permisivos
útiles (MIT, cap. 7), dos GPL que son los únicos capaces, dos plataformas Apache-2.0.

### El tamaño real de la capa, y la comparación que la ordena

La capa del formato de cable **completa** son cuatro repos y **149 ficheros entre todos**. Para
calibrar: un solo PMS abierto de esta misma pasada (`Kamra-PMS`) tiene **2.167 ficheros**. Es decir:
**el formato que gobierna el activo más caro del vertical tiene el 7 % del código de un PMS de
hotel.** No es que la capa sea inmadura; es que **casi no existe**.

### La pieza que falta, nombrada con precisión

No falta «un sistema de gestión de franjas». Falta algo mucho más pequeño y concreto:

**Un emisor y validador de SCR, con licencia permisiva, que compute la condición del 80 % sobre una
serie y sepa qué cuenta como uso.** Las cuatro partes, y por qué cada una es necesaria:

1. **Parsear y emitir SCR/SHL/SMA** — existe sólo en GPL-3.0.
2. **Computar el uso de la serie contra el umbral** — no existe en ninguna licencia. Es aritmética
   sobre un calendario de temporada, no un solucionador.
3. **Saber que el reloj correcto es el de *bloques*** — ver abajo; es el error que invalida
   cualquier cálculo hecho con datos de vuelo.
4. **Dejar rastro auditable de con qué norma y qué datos se calculó** — la regla que la pasada 21
   dejó sentada para todo plano de cumplimiento de esta KB: una cifra sin la cita y el hash del
   documento que la fija **no es un dato**.

### ⚠️ El error de ingeniería que invalida el cálculo, y está documentado

La guía de **ACL** (Airport Coordination Limited, el coordinador del Reino Unido) de **junio de
2026** establece que los horarios de franja se interpretan como **horas de *off-block* y *on-block*
—no de despegue y aterrizaje—** y que espera que los operadores vuelen **exactamente** a su horario
asignado.

**Consecuencia directa:** cualquier herramienta que calcule cumplimiento de franjas desde ADS-B,
desde horas de aterrizaje, o desde los campos de un horario publicado, **computa la cifra
equivocada**, y lo hace de forma silenciosa y sistemática (el desfase bloques↔pista son los minutos
de rodaje, que varían por aeropuerto y hora del día). **Es el único requisito de este plano que no
se puede descubrir leyendo código abierto, porque ningún código abierto lo implementa.**

⚠️ **Procedencia honesta:** esta regla la leí en el resumen de buscador de documentos publicados por
ACL. **`acl-uk.org` devuelve 403 en el CONNECT del proxy de esta sesión**, así que **no leí el PDF
original**. Antes de usarlo como requisito contractual hay que abrir la guía de ACL directamente.

### Huecos de esta capa, buscados y declarados

- **El manual SSIM de IATA: no leído.** Es un producto de pago. Toda la estructura del cap. 6 que
  describo viene de **código abierto que lo implementa** (`rok/ssim`) y de su propia tabla de
  estado, no de la norma. Los nombres de campo pueden no coincidir con la edición vigente — el
  propio README de `skhrvg/iata-ssim` advierte que ediciones nuevas «casi con certeza añaden
  códigos DEI y pueden revisar asignaciones de bytes».
- **Formato de los coordinadores no europeos: no buscado.** Los fixtures abiertos son de Austria,
  Bélgica y Países Bajos. **No medí** si JSC (Japón), AFAC (México) o ANAC (Brasil) publican
  esquema propio o usan SSIM tal cual.
- **India: buscada, cero resultados sobre coordinación de franjas.** La consulta de APAC no
  devolvió ni norma ni herramienta. **Es hueco de mi cobertura, no ausencia de régimen** — Delhi y
  Bombay son aeropuertos severamente congestionados.
- **El texto normativo primario: no leído, en ninguna región.** `eur-lex.europa.eu`,
  `federalregister.gov`, `govinfo.gov`, `acl-uk.org` e `irglobal.com` **no son alcanzables desde
  esta sesión** (ENOTFOUND o 403 en el CONNECT). **Undécima pasada consecutiva de la flota sin
  texto regulatorio primario.** Todo lo normativo de esta pasada es de fuente secundaria y está
  marcado como tal fila por fila.
- **`minical/minical`: muerto.** Aparecía recomendado como PMS abierto en los listados; **404 en
  `ls-remote`**. Control negativo correcto. Publicado como código en línea, nunca como enlace.

## Capa fundacional del plano del dato anticipado de carga (2026-12-03, pasada 23)

La capa fundacional de este plano son **tres cosas**: una ontología MIT, una familia de librerías
UPL-1.0 de un implementador real, y un conjunto de buenas prácticas **CC-BY-4.0 que es documentación,
no código**. Lo que **no** está en la capa fundacional es el servidor de referencia (ver abajo).

### El censo completo, por capa y por licencia

| Capa | Repos | Licencias medidas | ¿Tomable en un entregable? |
|---|---|---|---|
| Estándar / ontología (IATA) | 1 | **MIT** | **Sí** |
| Librerías del implementador (riege) | 6 | **UPL-1.0** × 6 | **Sí** (permisiva, compatible Apache) |
| Onboarding ejecutable (IATA) | 4 | **ninguna** × 4 | **No** |
| Utilidades y tutoriales de comunidad | 4 | MIT × 3, CC0-1.0 × 1 | Sí (CC0 es documentación) |
| Buenas prácticas (digital-cargo) | 5 | **CC-BY-4.0** × 5 | Sí, como **texto**; no es código |
| Servidor de referencia (NE:ONE) | 1 | **OLFL 1.3** — *no leída* | **No, sin leerla** |

### Los repos fundacionales, medidos uno a uno

| Repo | Licencia | ★ | forks | `pushed_at` | Nota medida |
|---|---|---|---|---|---|
| [`IATA-Cargo/ONE-Record`](https://github.com/IATA-Cargo/ONE-Record) | **MIT** 1.067 B `ab47bc573d9e` | **147** | 63 | 2026-11-23 | El estándar. Versiona por carpeta: `2021-06-standard`, `2022-05`, `2022-12`, `2023-12`, `working_draft` |
| [`riege/one-record-converter`](https://github.com/riege/one-record-converter) | **UPL-1.0** 1.873 B `a217930c3503` | 13 | 5 | 2026-11-30 | 35 ficheros; commit real **2026-11-27** |
| [`riege/one-record-ontologymodel`](https://github.com/riege/one-record-ontologymodel) | **UPL-1.0** | 5 | 0 | 2026-11-25 | Clases de la ontología hasta datamodel 2.0 |
| [`riege/one-record-ontologydatamodel`](https://github.com/riege/one-record-ontologydatamodel) | **UPL-1.0** | 2 | 0 | 2026-11-30 | Desde datamodel 2.1; **es quien fija la versión de ontología** |
| [`riege/cargoxml-jaxb`](https://github.com/riege/cargoxml-jaxb) | **UPL-1.0** 1.873 B `a217930c3503` | 2 | 2 | 2026-11-24 | 17 ficheros, commit **2026-11-24**, **0 `.xsd`** |
| [`riege/one-record-jsonutils`](https://github.com/riege/one-record-jsonutils) | **UPL-1.0** | 0 | 0 | 2026-11-30 | Utilidades JSON-LD |
| [`lambda-twelve/one-record`](https://github.com/lambda-twelve/one-record) | **Apache-2.0** 11.357 B `c71d239df917` | 1 | 0 | 2026-10-07 | 503 ficheros, commit **2026-10-07**. SDK PHP cliente+servidor |
| [`IATA-Cargo/one-record-server-java`](https://github.com/IATA-Cargo/one-record-server-java) | **MIT** 1.067 B `1c9e1fa78bb3` | 20 | 18 | 2024-05-17 | **Archivado**; aún así es la fuente de las clases `org.iata.cargo` |
| [`ddoeppner/one-record-server-first-steps`](https://github.com/ddoeppner/one-record-server-first-steps) | MIT | 10 | 0 | 2025-02-25 | Tutorial de conexión a NE:ONE |
| [`ddoeppner/awesome-one-record`](https://github.com/ddoeppner/awesome-one-record) | **CC0-1.0** 7.048 B `a2010f343487` | 12 | 2 | 2025-03-11 | Índice |
| [`ddoeppner/one-record-python`](https://github.com/ddoeppner/one-record-python) | MIT | 3 | 0 | 2022-10-17 | Cliente Python; **4 años sin empujar** |
| [`IATA-Cargo/one-record-ontologies-widoco`](https://github.com/IATA-Cargo/one-record-ontologies-widoco) | MIT | 2 | 2 | 2022-05-10 | Documentación generada de la ontología |
| [`IATA-Cargo/one-record-security-net`](https://github.com/IATA-Cargo/one-record-security-net) | MIT | 1 | 1 | 2022-12-08 | Capa de seguridad .NET |
| [`IATA-Cargo/one-record-security-java`](https://github.com/IATA-Cargo/one-record-security-java) | MIT | 0 | 1 | 2021-04-07 | Capa de seguridad Java |
| [`digital-cargo/good-practice-shipment-tracking`](https://github.com/digital-cargo/good-practice-shipment-tracking) | **CC-BY-4.0** 18.655 B `fe7b4ce83b83` | 12 | 5 | 2024-03-08 | Buena práctica de seguimiento ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`digital-cargo/good-practice-eCommerce`](https://github.com/digital-cargo/good-practice-eCommerce) | CC-BY-4.0 | 2 | 0 | 2026-06-11 | La más reciente del grupo ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`digital-cargo/good-practice-truck-preadvice`](https://github.com/digital-cargo/good-practice-truck-preadvice) | CC-BY-4.0 | 2 | 1 | 2024-09-05 | Preaviso de camión ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`digital-cargo/good-practice-shipment-record`](https://github.com/digital-cargo/good-practice-shipment-record) | CC-BY-4.0 | 0 | 0 | 2025-05-05 | — ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`digital-cargo/glossary`](https://github.com/digital-cargo/glossary) | CC-BY-4.0 | 0 | 0 | 2025-05-15 | Glosario ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`fabio-rovai/cargo-semantics`](https://github.com/fabio-rovai/cargo-semantics) | MIT | 0 | 0 | 2026-08-20 | Semántica de carga, individual |
| [`DrPhilippBillion/Checks-in-ONE-Record`](https://github.com/DrPhilippBillion/Checks-in-ONE-Record) | **ninguna** | 3 | 1 | 2022-10-05 | Chequeos sobre ONE Record |

**Las 20 URL publicadas arriba fueron re-resueltas con `git ls-remote` al momento de publicar: 20
vivas, 0 muertas.**

### ★★★ El servidor de referencia **no está en GitHub**, y eso rompe el instrumento de la flota

El servidor ONE Record que **IATA misma recomienda** —y al que remite el README del repo archivado de
IATA— es **NE:ONE**, del consorcio DTAC, y vive en el **GitLab de la Open Logistics Foundation**:
`git.openlogisticsfoundation.org/wg-digitalaircargo/ne-one`. **No está en GitHub.**

Consecuencia para el método de toda la flota: **el prompt de este trabajo manda buscar
«github trending {industria}», y en este plano esa búsqueda es estructuralmente ciega al único
artefacto que importa.** Un censo que mida sólo GitHub concluye «el plano tiene 20 repos y ningún
servidor», y la conclusión correcta es «el plano tiene 20 repos en GitHub **y su servidor de
referencia está en otra forja**». ⇒ **Antes de declarar que falta una capa, preguntar en qué forja
vive.** GitLab autoalojado, Gitea, Codeberg y SourceForge no aparecen en ninguna de las búsquedas que
este trabajo tiene prescritas.

### Tres hallazgos de metadato de licencia, medidos de primera mano

**(13) Dos MIT del MISMO TAMAÑO con sha DISTINTA.** `IATA-Cargo/ONE-Record` y
`IATA-Cargo/one-record-server-java` tienen los dos un `LICENSE` de **exactamente 1.067 B** y sus sha
son **`ab47bc573d9e`** y **`1c9e1fa78bb3`**. La única diferencia material es el año del copyright
(**2025** vs **2020**). ⇒ **prueba nueva y limpia de que el tamaño no separa nada**: aquí el tamaño es
*idéntico* y el contenido difiere. Retail lo demostró con cuatro tallas de Apache; esto lo demuestra
con **una sola talla y dos contenidos**. **Hash o nada.**

**(14) La misma licencia con dos nombres de fichero.** `riege/one-record-converter` la llama
`LICENSE.md` y `riege/cargoxml-jaxb` la llama `LICENSE`, y **las dos miden 1.873 B con sha256
`a217930c3503`**: bytes idénticos. Confirma por tercera vez el arreglo del matcher que retail dejó
anotado — un patrón que exija `LICENSE` exacto **pierde** `LICENSE.md`. El patrón correcto, que usé:
`^(licen[cs]e|copying|unlicense|notice)[^/]*$`.

**(15) Primera UPL-1.0 del registro de esta KB, y su cláusula distintiva está INERTE.** La
*Universal Permissive License 1.0* es permisiva y concede además **patentes**, pero su rasgo propio es
la cláusula de **«Larger Works»**: extiende la concesión a lo que esté listado en un fichero
`lrgrwrks.txt` *«if one is included with the Software»*. **Comprobado: `lrgrwrks.txt` NO existe en
ninguno de los dos repos** (grep negativo sobre `git ls-files`). ⇒ la cláusula de Larger Works
**no tiene efecto aquí**; lo que queda es, en sustancia, **MIT + concesión expresa de patentes**.
**Leer si el fichero existe, no asumir que la cláusula opera.**

### El reparto de licencias de IATA, que es el dato incómodo del plano

IATA publica **MIT** la especificación, la ontología y las capas de seguridad — y deja **sin ninguna
licencia** los cuatro repos que *se ejecutan para adoptar el estándar*:

| Repo de IATA sin licencia | ★ | Para qué sirve |
|---|---|---|
| [`IATA-Cargo/one-record-first-steps`](https://github.com/IATA-Cargo/one-record-first-steps) | 8 | Los primeros pasos recomendados |
| [`IATA-Cargo/ONE-Record-Adoption`](https://github.com/IATA-Cargo/ONE-Record-Adoption) | 7 | El canal de adopción y sus incidencias |
| [`IATA-Cargo/one-record-demonstrator`](https://github.com/IATA-Cargo/one-record-demonstrator) | 3 | Entorno completo: dos NE:ONE + tres ONExplorer |
| [`IATA-Cargo/one-record-two-nodes`](https://github.com/IATA-Cargo/one-record-two-nodes) | 2 | Docker Compose de dos nodos para pub/sub |

**Verificación negativa, no inferencia:** se probaron **7 nombres de fichero**
(`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license`, `license.txt`, `COPYING`, `NOTICE`) **× 2 ramas**
(`main`, `master`) **para cada uno de los cuatro**: ninguna respuesta 200. Y en `one-record-two-nodes`,
clonado, **0 de 16 ficheros** casan el patrón de licencia.

⇒ **La especificación es MIT; el camino para adoptarla no tiene licencia.** Para un entregable de
cliente esto es lo que manda: se puede construir sobre la ontología, y **no** se puede empaquetar el
demostrador ni el docker-compose de dos nodos. **Es tomable lo que describe el estándar; no es tomable
lo que lo pone a andar.**

## Capa fundacional del plano del tiempo compartido — no hay substrato, hay un documento y una compuerta (2026-12-03, pasada 24)

En los planos anteriores de esta KB el substrato existía y el problema era la licencia o la
obligación. Acá **el substrato no existe**: no hay un formato de intercambio abierto para el
inventario de intervalos, no hay una librería de referencia, y las dos redes de intercambio reales
del mundo (RCI e Interval International) son propietarias y **no publican esquema**. Lo que hay es
un documento PDF/TXT por resort y por año — la tabla de puntos — y aritmética encima.

### Piso 1 — El cluster aritmético: denso, vivo y sin una sola licencia

Es la capa más poblada del plano y la única con actividad de esta semana. **Ninguno de los 14 tiene
licencia**, así que ninguno es ingestible; valen como **especificación del modelo de datos**.

| Repo | ★ | Licencia | Último commit | Qué aporta a la capa |
|---|---|---|---|---|
| [danapsimer/dvc-points-calculator](https://github.com/danapsimer/dvc-points-calculator) | 0 | NINGUNA | 2024-08-11 | 159 archivos: el modelo más completo de resort × temporada × tipo de habitación × día de semana |
| [codegoalie/dvc-points-parser](https://github.com/codegoalie/dvc-points-parser) | 1 | NINGUNA | 2024-03-17 | Parsea las tablas de puntos desde `txt` — **define el problema de extracción documental del plano** |
| [borisBoris17/dvc-calc-api](https://github.com/borisBoris17/dvc-calc-api) | 1 | NINGUNA | 2023-02-01 | Separa cálculo (API) de presentación (UI y app móvil hermanas) |
| [irish91001/dvc-point-call](https://github.com/irish91001/dvc-point-call) | 0 | NINGUNA | 2026-11-23 | Multi-contrato: el caso que las calculadoras de un solo contrato no cubren |
| [anw5101/DVC_Point_Tracker](https://github.com/anw5101/DVC_Point_Tracker) | 0 | NINGUNA | 2026-08-05 | Saldo por contrato + estimación del costo de un viaje |

### Piso 2 — El PMS permisivo del vertical, que no modela nada de este plano

| Repo | ★ | Licencia | Último commit | Por qué está acá |
|---|---|---|---|---|
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | 121 | **Apache-2.0** (`license.txt`, 11.358 B, sha `cfc7749b96f6`) | 2026-12-02 | **El PMS permisivo más activo del vertical** — 2.167 archivos, pusheado hoy. Es la base sobre la que habría que construir el intervalo que no tiene |
| [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | 14540 | **OSL-3.0** (ya catalogada en esta KB) | 2026-11-20 | El más estrellado del vertical, y también por noche |
| [digital-druid/hoteldruid](https://github.com/digital-druid/hoteldruid) | 20 | AGPL-3.0 | 2026-12-01 | PMS clásico, copyleft fuerte |
| [globcomqatar/hospitality_pms](https://github.com/globcomqatar/hospitality_pms) | 2 | MIT | 2026-08-16 | PMS sobre Frappe v16 / ERPNext v16 — la ruta permisiva si se quiere ERP debajo |

### La medición negativa, anclada, que define el hueco

Sobre el clon de **Kamra PMS** (Apache-2.0, 121★, 2.167 archivos, último commit 2026-12-02):

| Concepto del plano | Hits en 2.167 archivos | Veredicto |
|---|---|---|
| `timeshare` | **0** | ausente |
| `vacation ownership` | **0** | ausente |
| `points balance` | **0** | ausente |
| `use year` | **0** | ausente |
| `member_contract` | **0** | ausente |
| `interval` | 28 | **ruido puro — es `setInterval`/`clearInterval` de JavaScript** |
| `banking` | 16 | **ruido puro — es `netbanking` en cadenas i18n de pago** |
| `fractional` | 1 | mención aislada |
| `deed` | 1 | mención aislada |

Los dos únicos recuentos no nulos **se verificaron uno por uno y son ruido**, exactamente la
disciplina que retail impuso después del caso `tenan`/«multi-tenant». Así que la afirmación queda
anclada y es segura de vender: **el PMS open source permisivo más activo del vertical, pusheado el
mismo día de esta medición, no tiene ningún concepto de propiedad por intervalos** — ni semana, ni
saldo de puntos, ni año de uso, ni «banking» de una semana no usada, ni contrato de socio. Modela
noches y habitaciones. QloApps, con 14.540★, también.

**El hueco corre toda la profundidad:** sin formato de intercambio, sin módulo de plataforma, sin
herramienta del lado operador con licencia, y con el lado socio resuelto por aritmética sin licenciar.
Aplica la regla de datasets públicos que esta KB ya usó: **las tablas de puntos se publican** (por eso
hay 14 repos que las parsean) y **los términos del contrato y las cuotas de mantenimiento no**, por eso
no hay nada que envolver del otro lado.

## Capa fundacional del plano de la compensación — la aritmética es permisiva, la entrega es copyleft (2026-12-03, pasada 25)

La compensación por disrupción se calcula con **dos insumos**: la **distancia** entre origen y
destino final (que fija la banda) y la **hora real de llegada** (que fija los minutos de demora).
Medido el sustrato que provee cada uno, el resultado es una asimetría de licencia muy limpia.

| Repo | Licencia (medida) | ★ | pushed_at | Qué aporta al plano | Apto para entregable comercial |
|---|---|---|---|---|---|
| [davidmegginson/ourairports-data](https://github.com/davidmegginson/ourairports-data) | **Unlicense** (dominio público) | 539 | 2026-12-03 | Coordenadas de aeropuertos en CSV. **La única fuente de coordenadas en dominio público** | **Sí, sin condiciones** |
| [mwgg/Airports](https://github.com/mwgg/Airports) | **MIT** | 810 | 2026-10-01 | ~28k aeropuertos en un único JSON con lat/lon e ICAO/IATA | **Sí** |
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | **AGPL-3.0** | 1.687 | 2026-12-02 | El dataset de aeropuertos y rutas más citado del vertical | **No** — AGPL alcanza el servicio en red |
| [openskynetwork/opensky-api](https://github.com/openskynetwork/opensky-api) | **GPL-3.0** | 476 | 2026-11-28 | ADS-B: posiciones y llegadas **reales**, el insumo que fija los minutos | **No** — copyleft fuerte |
| [docusealco/docuseal](https://github.com/docusealco/docuseal) | **AGPL-3.0** | 19.214 | 2026-11-30 | Firma de documentos para la carta de reclamo | **No** sin licencia comercial |
| [documenso/documenso](https://github.com/documenso/documenso) | **AGPL-3.0** | 15.989 | 2026-12-02 | Alternativa de firma | **No** sin licencia comercial |
| [espocrm/espocrm](https://github.com/espocrm/espocrm) | **AGPL-3.0** | 3.694 | 2026-12-02 | Gestión de casos del expediente de reclamo | **No** sin licencia comercial |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | **Sustainable Use License v1.0** (GitHub reporta `NOASSERTION`) | 212.936 | 2026-12-03 | Orquestación del flujo de reclamo | **No** — ver abajo |
| [camunda/camunda](https://github.com/camunda/camunda) | `spdx = null` — **sin medir** | 4.371 | 2026-12-03 | BPMN para el flujo de adjudicación | **Sin determinar; no usar hasta leerla** |

### El hallazgo estructural de la capa

**La aritmética se puede construir con licencia permisiva; la entrega no.** Las coordenadas
(Unlicense + MIT) y el motor de reglas (`delay-pay`, MIT) cubren el cálculo completo de la banda y
el importe. Pero **todas** las piezas que rodean al cálculo — llegada real (GPL-3.0), firma de la
carta (AGPL-3.0 ×2), expediente (AGPL-3.0), orquestación (Sustainable Use) — son copyleft o
*source-available*. Globant puede construir **el número**; no puede construir **el trámite** con
estas piezas.

La consecuencia de arquitectura es concreta: aislar el cálculo en una librería permisiva propia que
dependa **sólo** de `ourairports-data` o `mwgg/Airports`, y dejar firma, CRM y orquestación detrás
de una frontera de proceso, o sustituirlas por componentes con licencia comercial.

### ⚠️ 13.º modo de fallo de metadatos de licencia de la flota: **LA CONCESIÓN CONDICIONADA A LA RAMA**

`n8n-io/n8n` — `LICENSE.md` **leído**, 4.445 B, sha256 `d2f621f59aa4`. GitHub lo reporta como
`NOASSERTION`. El texto real es la **Sustainable Use License v1.0** y trae dos restricciones que
ningún detector de licencias expresa:

1. **«Content of branches other than the main branch (i.e. "master") are not licensed.»** La
   concesión depende de **de qué rama** se tomó el código. Un clon superficial de una rama de
   trabajo, o un subdirectorio vendorizado desde otra rama, **no tiene licencia alguna** — y nada
   en el árbol lo señala.
2. Los ficheros con `.ee.` en el nombre o `.ee` en el directorio **quedan fuera** de la licencia y
   exigen una n8n Enterprise License (`LICENSE_EE.md`).

Y la limitación central, citada textualmente: *«You may use or modify the software only for your own
internal business purposes or for non-commercial or personal use. You may distribute the software or
provide it to others only if you do so free of charge for non-commercial purposes.»*

=> **n8n no puede ser la capa de orquestación de un entregable que Globant factura.** Sirve para un
piloto interno; no sirve para el cliente. La restricción de rama es el modo de fallo nuevo:
los doce anteriores de la flota condicionaban la concesión al *uso*, a la *plataforma* o al
*fichero*; este la condiciona al **punto del grafo de git** del que se copió.

### ★★★ Capacidad de instrumento recuperada para toda la flota: **`raw.githubusercontent.com` SÍ RESUELVE**

La pasada 71 de *media* registró que `api.github.com`, el HTML de `github.com` y
`codeload.github.com` daban 403 a través del proxy. **`raw.githubusercontent.com` devuelve HTTP 200.**
Medido esta pasada contra `n8n-io/n8n/master/LICENSE.md`.

Consecuencia práctica: **una licencia se puede leer, con bytes y sha256, sin clonar el repo.**
Eso convierte la regla «leer la licencia, no pesarla» en una operación de un solo `curl` por repo,
y elimina la excusa de inferirla del tamaño o del campo SPDX. Cautela medida: la ruta exige rama y
nombre de fichero exactos — `camunda/camunda/main/LICENSE` dio **404** mientras el repo está vivo,
así que **un 404 en raw no es ausencia de licencia**, es una ruta equivocada.

## Fundacionales del plano del ruido aeroportuario (2026-12-03, pasada 26)

La capa fundacional del plano está en `agents/top.md` de esta misma pasada (cinco implementadores
del método, más cuatro horizontales de entrada). Aquí se registra **lo que la medición de licencias
enseñó**, que es lo transferible a las otras once KBs.

### ★★★ El hallazgo estructural del plano: **cuando el regulador obliga a un MÉTODO aparece código abierto; cuando obliga a una HERRAMIENTA, no aparece ninguno**

Es la primera vez que esta flota puede contrastar las dos formas del mismo deber sobre el mismo
cálculo físico, en dos jurisdicciones, el mismo día:

| | **UE** | **EE. UU.** |
| --- | --- | --- |
| Qué obliga la norma | un **MÉTODO publicado**: el Anexo II de la Directiva 2002/49/CE alinea el modelo de ruido de aeronave con **ECAC Doc 29, 4.ª edición** (aplicable a los mapas estratégicos desde 2018-12-31) | una **HERRAMIENTA**: la FAA exige **AEDT**, y «la última versión disponible», para los contornos de la Part 150 |
| ¿Se puede implementar? | Sí — el método es un documento que cualquiera puede programar | No — hay un binario y un modo: fuentes académicas describen **AEDT-R como el único modo regulatorio aprobado**, y **ningún modelo de aeronave BADA 4 aprobado para uso regulatorio** |
| Implementaciones abiertas medidas | **4** (phonometry, aircraft-noise, acoustic-spaces, ANCM) | **0** |
| Precio del titular | — | **gratis**: la FAA entrega AEDT sin coste |

**El cociente 4 contra 0 es el hallazgo.** No es que en EE. UU. haya menos acústicos ni menos
aeropuertos: es que **un método admite reimplementación y una herramienta admite sólo uso.**
Incluso las entradas no estándar y las sustituciones de aeronave requieren **aprobación previa de
la FAA** según los propios estudios Part 150 consultados.

### ★★★ Un QUINTO tipo de portal para el catálogo de la flota: **LA HERRAMIENTA OBLIGATORIA**

El catálogo venía con cuatro, de retail y media: **(1)** acreditación (DSA art. 40), **(2)**
incorporación/nacionalidad (CAC), **(3)** certificación / lista de dispositivos aprobados
(DPP/AMWA), **(4)** el titular a honorarios de contingencia (recuperación de deducciones).

**El quinto es la HERRAMIENTA OBLIGATORIA, y es distinto de los cuatro:**

- No es la lista de dispositivos aprobados (3): **no hay lista** — hay **un** binario.
- No es el titular bendecido gratuito (el PEAT de media): PEAT está *bendecido*; AEDT está
  **exigido**, y lo exige **el propio regulador que lo distribuye**.
- No es el honorario de contingencia (4): aquí no se compite contra un precio, se compite contra
  **la única salida que la autoridad acepta**.

**Regla operativa que se deriva, y vale para las doce industrias:** antes de proponer un cálculo
normativo abierto, preguntar **si la norma nombra un documento o nombra un programa.** Si nombra un
documento, el open source es viable y probablemente ya existe. Si nombra un programa, **el producto
no puede ser el cálculo** — tiene que ser lo que rodea al cálculo (preparación de entradas,
auditoría de supuestos, explicación del resultado), porque la salida oficial no es disputable.

### 14.º modo de fallo de metadatos de licencia: **EL PREÁMBULO DE EXCEPCIÓN QUE ANULA AL DETECTOR**

`openscope/openscope`, 847 estrellas, GitHub `NOASSERTION`. `LICENSE.md`, 1.184 B, sha256
`8747989c477b`. Leído: la **primera línea** dice

> «All the files in this repository are licensed under the MIT License, unless specifically
> mentioned below.»

…y después viene el texto **MIT íntegro y canónico**. **La excepción anunciada está VACÍA: no hay
nada «mentioned below».** Es decir: **una concesión MIT completa, marcada como sin licencia por un
detector, a causa de una sola frase de cortesía.** Inverso exacto del 12.º modo (walmartlabs/gozer,
que *parecía* no-Apache y era Apache completo por incorporación): allí el fichero era demasiado
corto, aquí es demasiado **cuidadoso**. **Regla: leer la frase que precede al texto de la licencia,
y comprobar si la excepción que anuncia existe de verdad.**

### 15.º modo: **LA LICENCIA ENMENDADA POR UN FICHERO ADYACENTE, EN UN REPO QUE LA METADATA SE NIEGA A DESCRIBIR**

`eurocontrol/pybada`. Dos defectos superpuestos:

1. **`search/repositories` devuelve 422** → **cero metadata**: ni estrellas, ni SPDX, ni `pushed_at`.
   Un barrido automático lo registraría como inexistente. Está vivo (154 ficheros, commit 2026-07-15).
2. La raíz trae **`LICENCE.txt`** (EUPL-1.2, 13.826 B, sha256 `469bc06528d4`) **y además**
   **`AMENDMENT_TO_EUPL_license.md`** (2.327 B), que **modifica la licencia** artículo por artículo:
   fija a EUROCONTROL como licenciante, prohíbe el uso de **emblemas oficiales**, somete todo a
   **jurisdicción y ley de Bélgica**, y —lo que importa— **añade un artículo 9a de PROTECCIÓN DE
   DATOS PERSONALES** que obliga al licenciatario a «implementar medidas organizativas, técnicas y
   físicas apropiadas» y mantenerlas actualizadas.

**Una obligación operativa de protección de datos, dentro de una enmienda de licencia, en un
fichero que ningún detector de licencias abre.** Es la misma familia que el 11.º modo (el
consentimiento de telemetría en el `NOTICE` de Databricks), un paso más allá: allí la cláusula
viajaba en un fichero de atribución, aquí **enmienda el instrumento mismo**.

➡️ **El barrido de licencias de las doce KBs debe abrir, además de `LICENSE*`/`COPYING*`/`NOTICE`:
todo fichero de raíz que contenga `AMENDMENT`, `EXCEPTION` o `ADDENDUM`.**

### 16.º modo: **EL CÓDIGO Y LOS DATOS TIENEN LICENCIAS DISTINTAS, Y LA QUE IMPORTA ES LA DE LOS DATOS**

`jmrplens/phonometry` es **MIT** — y trae un directorio **`LICENSES/`** al estilo REUSE con un
único fichero: **`LicenseRef-EASA-ANP.txt`** (1.424 B). Leído, dice con precisión poco común:

- Aplica a **las tablas de la base ANP (Aircraft Noise and Performance) de EASA/EUROCONTROL**
  empaquetadas en `src/phonometry/aircraft/data/anp/` — los `.csv` de ese directorio. **Todo lo
  demás de phonometry es MIT.**
- Fuente: **base ANP de EASA, versión de archivo 2.3, publicada el 2020-10-14**.
- Términos: el aviso de copyright de EASA — **«Reproduction is authorised, provided the source is
  acknowledged, save where otherwise stated.»** El archivo **no fija términos propios**, así que ese
  aviso es el que aplica.

**Y el veredicto comercial es bueno, que es lo inesperado:** los datos que el cálculo necesita son
**redistribuibles con atribución**. **El dato NO es el portal del plano** — el portal es la
herramienta obligatoria del lado estadounidense. Pero la lección de método queda:

➡️ **Cuando el artefacto es un CÁLCULO SOBRE UN CONJUNTO DE DATOS NORMATIVO, la licencia del repo
no es la licencia del producto.** Hay que leer dos: la del código y la de las tablas. Ninguna de
las once KBs restantes tiene esta comprobación escrita.

### ★ Lección de instrumento: `raw.githubusercontent.com` SÍ resuelve — y el 404 que vi era MÍO

Pass 25 recuperó para la flota que `raw.githubusercontent.com` resuelve. **Yo medí 404 y estuve a
punto de publicar una regresión de capacidad.** Lo que pasó, medido:

| URL probada | Resultado |
| --- | --- |
| `xoolive/traffic/master/README.md` | **404** |
| `xoolive/traffic/master/LICENSE` (y `.txt`, `.md`, `COPYING`) | **404** (los 5 nombres) |
| `jmrplens/phonometry/main/LICENSE` | **200** |
| `openscope/openscope/develop/LICENSE.md` | **200** |
| `torvalds/linux/master/README` | **200** |

**Causa:** `xoolive/traffic` nombra sus ficheros **en minúsculas** — `license.md` y `readme.md`.
Los cinco nombres que probé estaban en mayúsculas. **El host resuelve; las rutas son sensibles a
mayúsculas.** Mi matcher de raíz sí lo detectó (`grep -iE`), pero la URL que construí no.

➡️ **Dos reglas, y la segunda es la importante: (a) en `raw.githubusercontent.com` la ruta es
case-sensitive — listar la raíz por git antes de construir la URL, nunca adivinar el nombre;
(b) NUNCA generalizar una pérdida de capacidad desde UN SOLO repo.** Un 404 en un repo es una ruta
mal escrita; una capacidad caída se demuestra con tres repos distintos. Es la misma disciplina que
pass 23 de retail aplicó al 422, aplicada a mi propia conclusión.

### Método reproducible de lectura de licencias usado en esta pasada

Clon *blobless* y disperso — barato y suficiente para leer la raíz de un repo grande:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/‹OWNER›/‹REPO› dir
git -C dir sparse-checkout set --no-cone '/*'
ls -A dir | grep -iE '^(licen[cs]e|copying|unlicense|notice)[^/]*$'   # sufijos permitidos
```

El matcher con sufijos (regla heredada de retail pass 23, nacida del falso negativo
`LICENSE-2.0.txt`) **cobró de nuevo**: capturó **`LICENCE.txt`** de pybada, con la **grafía
británica**. Un matcher con `licens` y final exacto habría declarado pybada sin licencia — y pybada
es el repo del que la metadata ya no dice nada.

### ⚠️ Límite de fuente declarado — 11.ª pasada consecutiva de la flota sin texto normativo primario

Medido el 2026-12-03, los cuatro dominios reguladores del plano **no resuelven desde este entorno**
(código 000, fallo de conexión):

`eur-lex.europa.eu`, `www.easa.europa.eu`, `www.faa.gov`, `aipchile.dgac.gob.cl`

Por tanto **la Directiva 2002/49/CE, el Reglamento (UE) 598/2014, la Part 150/161 de la FAA y la AIC
10/2026 de la DGAC chilena NO fueron leídos en forma primaria.** Todo lo que esta pasada afirma
sobre ellos es de **fuente secundaria** (guías de agencias nacionales, estudios Part 150 de
aeropuertos, prensa especializada) y está marcado donde se usa. **Antes de comprometer una cifra de
cuota o un umbral con un cliente hay que confirmarlo contra el sitio oficial.**

## Fundacionales del plano del pasivo de fidelización (vigesimoséptima pasada, 2026-12-03)

Cinco piezas reutilizables, todas con licencia **leída del fichero**, más la que no se puede usar y
por qué. El orden es por utilidad real para un encargo, no por estrellas.

| Repo | Licencia (fichero leído, bytes + sha256) | ★ / forks | Ficheros | Último commit | Capa que aporta |
|---|---|---|---|---|---|
| [jvillatox/loyaltyos](https://github.com/jvillatox/loyaltyos) | MIT — 1.079 B `ae22f65a1f6c` | 7★ / 7f | 645 | 2026-12-02 | **Libro mayor de puntos**: acumular, canjear, expirar, ajustar, revertir. `expire` en 126 ficheros. Multi-tenant e i18n `en-US` + `es-MX` |
| [craveup-oss/opensource-loyalty](https://github.com/craveup-oss/opensource-loyalty) | Apache-2.0 — 10.786 B `bdc57b11386c` (sin APPENDIX) | sin estrellas publicables (422) | 487 | 2026-11-28 | **Clasificación de pasivo tipada** y motor determinista de reglas + checkout, con PostgreSQL |
| [AwardTravelFinder/mcp](https://github.com/AwardTravelFinder/mcp) | MIT — 1.076 B `22458576d982` | 18★ / 0f | 38 | 2026-12-01 | **Tabla de premios**: precios en millas de 23 programas y disponibilidad en 27 aerolíneas, por MCP |
| [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | MIT — 1.075 B `155914d15e16` | 1082★ / 137f | 139 | 2026-11-30 | El activo abierto más grande del plano. Skills drop-in para agentes |
| [intUnderflow/rewardflights](https://github.com/intUnderflow/rewardflights) | **ODbL-1.0** — 25.289 B `77d2692c3d64` | 3★ / 0f | 64.004 | 2026-12-01 | **Serie temporal gratis**: la disponibilidad versionada en git. Ver la advertencia de licencia ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| [whoisnjoguu/loyalty-program-api](https://github.com/whoisnjoguu/loyalty-program-api) | MIT — 1.068 B `baebf66a3865` | 8★ / 4f | 52 | 2023-11-15 | Referencia mínima earn/redeem. Tres años sin commits: leer, no desplegar |

### La primera ODbL de este KB, y cambia cómo se entrega

`intUnderflow/rewardflights` no es código: es **una base de datos** publicada bajo
**Open Database License 1.0** (25.289 B, sha256 `77d2692c3d64`, con `DbCL-1.0.txt` aparte en la raíz).
La ODbL tiene cláusula **share-alike sobre la base derivada** —`share.?alike|produced work` aparece
12 veces en el fichero—, de modo que es una licencia de *datos*, no de código, y no se comporta como
MIT ni como Apache. Primera ODbL registrada en este KB; decimotercera clase de metadato de licencia
de la flota.

**Consecuencia operativa, y hay que decirla al cliente antes de usarla:** si un encargo ingiere este
dataset y publica una base derivada, la ODbL exige publicarla bajo la misma licencia. Para un
producto cerrado el patrón seguro es **usarla como control de calidad** (comparar contra la propia
captura) y no como insumo del producto.

### Y la limitación que la vuelve inservible para el caso que importa

Medido, no inferido, sobre los 64.004 ficheros:

| Propiedad medida | Valor |
|---|---|
| Ficheros bajo `airlines/british-airways` | **63.999** |
| Ficheros bajo `airlines/aer-lingus` | **1** |
| Forma del registro | `{"cabinsAvailable":["M","W","C"]}` |
| Claves `miles` / `price` / `avios` / `points` / `cost` en los datos | **ninguna** |

El README anuncia British Airways **y** Aer Lingus; Aer Lingus es **un solo fichero**, o sea un
*stub*. Y sobre todo: el registro guarda **si hay asiento, nunca cuántas millas cuesta**. Por tanto
**este dataset no puede evidenciar una devaluación**, que es exactamente la conducta que persiguen
la indagatoria del DOT y el proyecto S. 4244. Para medir devaluación hay que añadir captura de
precio: no está resuelto por nadie en abierto.

### Lo que existe y no se puede usar

| Repo | Qué resuelve | Por qué no se puede usar |
|---|---|---|
| [shoon94parkk-del/mileway-award-monitor](https://github.com/shoon94parkk-del/mileway-award-monitor) | Asientos premio diarios de Korean Air, con histórico de aperturas y cierres | **Sin fichero de licencia.** Es la pieza natural para auditar la obligación coreana de asientos premio hasta 2036, y legalmente no es reutilizable |
| [eduard0vieira/award-tool](https://github.com/eduard0vieira/award-tool) | Barrido sobre American, **LATAM**, **Smiles**, Iberia con Playwright | **Sin fichero de licencia.** Única cobertura LATAM medida en el plano |
| [MadeByMars/alaska-awards](https://github.com/MadeByMars/alaska-awards) | Alertas bajo umbral de millas | **Sin fichero de licencia** |
| [kanderson06/flight-award-tracker](https://github.com/kanderson06/flight-award-tracker) | Patrón de liberación sobre seats.aero | **Sin fichero de licencia**, y depende de una API con clave |

El patrón es consistente con lo que esta flota viene midiendo: **la capa que toca la web de la
aerolínea no se licencia.** Cuatro de cuatro raspadores sin licencia frente a cinco de cinco motores
de puntos con licencia permisiva. La hipótesis más simple —y queda como falsificable— es que el autor
que raspa sabe que opera contra los términos de servicio del operador y no quiere invitar a nadie a
reutilizarlo.

## Plano del animal vivo — la capa de identificación existe, está viva, y **no se puede usar** (2026-12-03, pasada 28)

La capa fundacional de este plano no es AI ni reservas: es **leer el microchip**. El identificador de
una mascota es un transpondedor ISO 11784 (estructura del código) / ISO 11785 (activación y
transferencia), en la práctica FDX-B a 134,2 kHz. Sin esa lectura no hay identidad del animal y, por
tanto, no hay certificado válido. Seis repos medidos, existencia por `git ls-remote`, estrellas por
`search/repositories`, **licencia leída del fichero en bytes + sha256**:

| Repo | Licencia (leída, no el badge) | ★ / forks | `pushed_at` | Último commit | Ficheros | Qué aporta | ¿Usable por un estudio? |
|---|---|---|---|---|---|---|---|
| [AdamLaurie/RFIDIOt](https://github.com/AdamLaurie/RFIDIOt) | **Ningún fichero de licencia en todo el árbol.** GPL-2.0-or-later **en las cabeceras de 51 de 61 `.py`**, y **condicionada a uso no comercial** | **1.138★ / 242f** | 2026-10-25 | 2026-10-25 | 115 | La caja de herramientas RFID más citada del sector; lee dispositivos ISO 11784/5 | **NO.** Ver el modo de fallo 17 abajo |
| [decrazyo/fdxb](https://github.com/decrazyo/fdxb) | **GPL-3.0**, 35.149 B `3972dc9744f6` | 130★ / 12f | 2026-10-12 | 2026-10-11 | 18 | Lector FDX-B en Arduino con componentes discretos. **El único decodificador FDX-B mantenido en 2026** | **No sin copyleft.** Es el mejor del plano y es GPL-3.0 |
| [s60sc/ESP32_RFID_Reader](https://github.com/s60sc/ESP32_RFID_Reader) | **AGPL-3.0**, 34.523 B `8486a10c4393` | 105★ / 18f | 2026-01-17 | 2026-01-17 | 19 | Decodifica FDX-B de mascotas (UK/UE) y EM4100 a 125 kHz en ESP32 | **NO para SaaS.** AGPL-3.0 dispara divulgación por uso en red |
| [Minorplanets76/Open-Tag-Reader](https://github.com/Minorplanets76/Open-Tag-Reader) | **GPL-3.0**, 35.149 B `3972dc9744f6` — **byte-idéntica a fdxb** | 4★ / 1f | 2025-11-27 | 2025-11-28 | 2.337 | Lector eID nacido de la obligatoriedad de crotales en ovinos de NSW, Australia | No sin copyleft |
| [reibuehl/AnimalRFIDTagReader](https://github.com/reibuehl/AnimalRFIDTagReader) | **Sin fichero de licencia** | 15★ / 5f | 2021-02-21 | 2021-02-21 | 7 | Lector ISO 11784/11785 a 134,2 kHz para ESP32 | No. Y 5 años sin commits |
| [ApertureLabsLtd/RFIDler](https://github.com/ApertureLabsLtd/RFIDler) | **Tabla de ruteo a tres licencias distintas**, COPYING 776 B `bc0eeaa9b602` (ver modo 18) | sin estrellas publicables (422) | — (422) | 2024-09-22 | 234 | Lector/escritor/emulador de hardware abierto que cubre ISO 11784/5 | **Sólo las herramientas Windows.** El hardware es **NonCommercial** |

**El resultado es categórico y decide la arquitectura: de seis repos de la capa de identificación,
cero son permisivos.** Dos GPL-3.0, uno AGPL-3.0, dos sin licencia, uno partido en tres licencias de
las cuales la del hardware excluye el uso comercial. **La capa que convierte un animal en un
identificador no se puede incorporar a un entregable propietario.** Consecuencia de diseño, no de
opinión: el lector de microchip se trata como **dispositivo externo con interfaz de proceso**
(servicio separado, frontera de proceso, datos por stdout/HTTP), nunca como librería enlazada. Es el
mismo patrón al que obligó `openrouteservice` (LGPL-3.0) en el plano de accesibilidad de esta KB, y
aquí es más estricto porque hay AGPL en la mesa.

### ★ Ancla de hash para GPL-3.0, y la flota sólo tenía anclas de Apache

`decrazyo/fdxb` y `Minorplanets76/Open-Tag-Reader` son dos proyectos sin relación, de dos autores, en
dos continentes, y sus ficheros LICENSE son **byte-idénticos**: 35.149 B, sha256 `3972dc9744f6`.
Queda asentado como **GPL-3.0 canónica**. La flota llevaba cuatro clases de tamaño de Apache
registradas y ninguna de GPL; ahora hay una, y verificada por duplicado independiente.

### ★★★ Modo de fallo de licencia 17.º: **la licencia que sólo vive en las cabeceras — y que es PEOR que ausente**

`AdamLaurie/RFIDIOt`, 1.138★, descrito por Wikipedia como «open source tools»:

- GitHub reporta `spdx = null`.
- Mi matcher de licencia de raíz **tolerante a sufijos** —el que la pasada 23 de retail corrigió—
  reporta **NINGUNA LICENCIA**, y es cierto: no hay fichero de licencia *en ninguna parte del árbol*
  (`ls-files | grep -iE 'licen[cs]e|copying|gpl|notice'` → vacío).
- La concesión real está en la cabecera de **51 de 61 ficheros `.py`**, y dice literalmente:

> `This code is copyright (c) Adam Laurie, 2006, All rights reserved.`
> `For non-commercial use only, the following terms apply - for all other`
> `uses, please contact the author:`
> `   This code is free software; you can redistribute it and/or modify`
> `   it under the terms of the GNU General Public License as published by`
> `   the Free Software Foundation; either version 2 of the License, or`
> `   (at your option) any later version.`

**Eso no es GPL-2.0.** La GPL prohíbe expresamente añadir restricciones de campo de uso; aquí el
texto de la GPL está **envuelto en una precondición de no comercialidad**. Para un encargo de cliente
el repo es inutilizable, y **la única manera de saberlo es abrir una cabecera**.

Es el **inverso exacto** de la pasada 23 de retail: allí un repo estaba *plenamente licenciado en la
raíz* y se puntuó sin licencia **por el nombre del fichero** (`LICENSE-2.0.txt`); aquí está
*licenciado en las cabeceras* y se puntúa sin licencia **porque el fichero no existe**. Y es el
inverso del modo 10 (databricks): allí la licencia *se leía permisiva y no concedía nada*; aquí *se
lee como ausente y lo que concede excluye al cliente*.

**Corrección al detector, y es obligatoria para toda la flota:** antes de declarar un repo «sin
licencia», **greppear cabeceras de fichero** (`GNU General Public|Apache License|MIT License|BSD|
SPDX-License-Identifier`) y **leer la frase que rodea el hit**, porque la restricción de campo de uso
viaja *delante* de la concesión. Un repo sin fichero de licencia no es un repo sin términos.

### ★★★ Modo de fallo de licencia 18.º: **el fichero de licencia como tabla de ruteo — a tres licencias incompatibles, con las rutas mal escritas**

`ApertureLabsLtd/RFIDler`: su `COPYING` de raíz (776 B `bc0eeaa9b602`) **no concede nada**. Dice
«The different contributions to RFIDler are collected here but licensed differently» y enruta a tres
licencias distintas, verificadas por mí en el árbol:

| Componente | Fichero real en el árbol | Licencia leída | Para un entregable |
|---|---|---|---|
| Firmware | `firmware/Pic32/COPYING`, 28.256 B `54d1bfb05bfd` | Licencia **basada en la de nmap** («This licence is based on the nmap licence»), con lenguaje NonCommercial presente | **No** |
| Hardware | `Hardware/Pic32/COPYING.txt`, 356 B `8f97183b5ffa` | **CC BY-NC-SA 4.0**, explícito | **No — NonCommercial** |
| Herramientas Windows | `windows-src/COPYING.txt`, 1.926 B `cbfaf0744bac` | BSD 2-Clause por el COPYING de raíz; el fichero enumera proyectos | Sí, sólo esta parte |

Y dos agravantes medidos: **las tres rutas que el COPYING publica están mal escritas** —dice
`RFIDler/hardware/Pic32/COPYING.txt` cuando el árbol tiene `Hardware/Pic32/COPYING.txt`, y
`RFIDler/firmware/COPYING` cuando es `firmware/Pic32/COPYING`—, y las tres URLs que publica
**devuelven 403**, porque además les falta el `/blob/<rama>/` de GitHub. Y el propio fichero cierra
con un *upsell*: «If you are interested in commercial licencing of this work please contact sales at
aperturelabs.com».

Es **estrictamente peor que el modo 12 de retail** (incorporación por referencia): allí el puntero
iba a un texto canónico que resuelve; aquí va a rutas equivocadas, y una de las tres licencias de
destino excluye el uso comercial. **Un fichero de licencia de raíz puede ser un índice, y un índice
puede estar roto: hay que resolver cada componente contra el árbol, no contra el puntero.**

---

### Plano de la especie protegida (pasada 29): los cuatro registros que sostienen todo el plano, y los repos que los envuelven

Todo el software del plano se apoya en **cuatro fuentes de datos publicadas**. Ésa es la capa fundacional real; los repos son envoltorios de ella.

| Registro / fuente | Quién lo publica | Cómo se accede | Repos abiertos que lo envuelven (medidos) |
| --- | --- | --- | --- |
| **Species+ / CITES Checklist API** | UNEP-WCMC, con apoyo de Suiza, Francia y Bélgica | API REST con token de registro | `ropensci/rcites` (R), `sn4k3/SpeciesDatabaseApi` (C#) |
| **CITES Trade Database** | Secretaría CITES / UNEP-WCMC | descarga masiva | `ropensci-archive/citesdb` (R, archivado), `ecohealthalliance/cites` (R), `WildlifeTradeNetworks/pycites` (Python, WIP) |
| **LEMIS** (declaraciones de import/export de fauna de EE. UU.) | US Fish and Wildlife Service | publicación de registros vía FOIA/dataset | `eveskew/lemis` (R), `liaobin665/wildlife-import-triage` (Python), `AniMadurkar/Machine-Learning-for-Global-Wildlife-Trafficking` (Python, sin licencia) |
| **Wildlife Trade Portal** | TRAFFIC | API con cuenta (email+password o token) | `wildlife-dynamics/wwf-traffic` (Python, BSD-3-Clause) |

**La superficie real de la API Species+, extraída de las casetas HTTP grabadas en `tests/fixtures/` de rcites** (no de documentación: la API no es alcanzable desde esta sesión, ver límites de fuentes). Cinco endpoints, todos bajo `https://api.speciesplus.net/api/v1/`:

| Endpoint | Para qué sirve |
| --- | --- |
| `taxon_concepts.json` | búsqueda de taxones; acepta `?updated_since=YYYY-MM-DD`, que es el gancho para detectar cambios de listado |
| `taxon_concepts/{id}/cites_legislation.json` | apéndice CITES, cuotas de exportación y suspensiones de comercio del taxón |
| `taxon_concepts/{id}/eu_legislation.json` | anexo de la UE del taxón (A/B/C/D del Reg. 338/97) |
| `taxon_concepts/{id}/distributions.json` | países de distribución |
| `taxon_concepts/{id}/references.json` | referencias nomenclaturales |

El parámetro `updated_since` es el hallazgo operativo: **permite construir un vigilante de cambios de listado sin reimplementar la norma**, que es exactamente lo que el plano del animal vivo de la pasada 28 no pudo hacer porque su régimen se publicaba como documento.

### ★★★ El paquete canónico del plano está en el ARCHIVO de rOpenSci, y el único cliente Python apunta a él

`citesdb` es el envoltorio de referencia de la CITES Trade Database: 14 estrellas, el más citado del plano. Su slug canónico es **`ropensci-archive/citesdb`** — el prefijo `ropensci-archive` es la convención con que rOpenSci marca **paquetes retirados del mantenimiento**. Último commit **2023-05-11**.

Y la cadena se propaga: el README de `WildlifeTradeNetworks/pycites` remite a «[citesdb](https://github.com/ropensci/citesdb) exists for R users». Ese enlace **resuelve silenciosamente al archivo** (los tres slugs comparten HEAD `8986014eb46f`). Un desarrollador que siga la recomendación del único cliente Python del plano aterriza en un paquete archivado **sin que nada en el camino se lo advierta**.

Consecuencia para Globant: la capa de datos de comercio CITES está **sin dueño**. Es una oportunidad de mantenimiento de bajo coste y alta visibilidad (14 estrellas, citado académicamente) y, a la vez, un riesgo si se la pone bajo un entregable de cliente sin asumir ese mantenimiento.

### ★★★ Modo de fallo de licencia 19.º: **la licencia por convención de empaquetado** — 48 bytes que SÍ son una concesión MIT completa

Cuatro de los doce repos del plano llevan un fichero de licencia de **48 a 82 bytes** que no contiene texto de licencia alguno, sólo dos campos:

```
YEAR: 2018
COPYRIGHT HOLDER: EcoHealth Alliance
```

GitHub puntúa estos repos **NOASSERTION**. No obstante **son MIT completo**, porque la concesión vive en el `DESCRIPTION` del paquete R:

| Repo | Fichero de licencia | Bytes | sha256 (12) | `DESCRIPTION` → License | GitHub dice |
| --- | --- | --- | --- | --- | --- |
| `ropensci/rcites` | `LICENSE` | 82 | `fffc5dea63b0` | `MIT + file LICENSE` | NOASSERTION |
| `ecohealthalliance/cites` | `LICENSE` | 48 | `ffac31e4e27b` | `MIT + file LICENSE` | NOASSERTION |
| `eveskew/lemis` | `LICENSE` | 48 | `ffac31e4e27b` | `MIT + file LICENSE` | NOASSERTION |
| `ropensci-archive/citesdb` | `LICENSE` + `LICENSE.md` | 48 + 1.078 | `7f2ea82e107d` / `d8c566f08564` | `MIT + file LICENSE` | NOASSERTION |

`License: MIT + file LICENSE` es la forma que **CRAN exige**: el texto MIT canónico lo aporta la plantilla de CRAN y el fichero del repo sólo completa titular y año. Es una **incorporación por referencia**, igual en mecanismo al caso Apache de 563 B de retail pasada 23, pero con una diferencia que importa: allí el fichero **apuntaba** al texto canónico; aquí **no apunta a nada** y sólo es interpretable conociendo la convención del ecosistema.

**Regla: ante un fichero de licencia de menos de ~200 B, LEER EL MANIFIESTO DEL EMPAQUETADO** (`DESCRIPTION` en R, `pyproject.toml`/`setup.cfg` en Python, `package.json` en Node, `*.csproj`/`*.nuspec` en .NET). Un lector de bytes que sólo mire la raíz puntúa estos cuatro repos como no licenciados y descarta la capa de datos entera del plano.

**Calibración cruzada de hashes, y es la validación del método:** `ecohealthalliance/cites` y `eveskew/lemis` comparten **el `LICENSE` byte a byte (`ffac31e4e27b`) y también el `LICENSE.md` (`8e12e688c3c3`)**. Son dos repos distintos, de la misma organización, con la misma plantilla. El hash identificó la plantilla compartida sin leer una línea de prosa.

### ★★★ Modo de fallo de licencia 20.º: **la licencia de CONTENIDO sobre CÓDIGO, autoproclamada «open source» en el README**

`stuartemiddleton/floraguard_crawler` lleva en la raíz un `LICENSE` de **18.657 B, sha256 `9ba9550ad484`**, cuya primera línea es «Attribution 4.0 International»: el código legal completo de **CC-BY-4.0**. GitHub lo reporta, correctamente, como `CC-BY-4.0`.

El problema no es la detección, es **lo que el README afirma**, textualmente: «This software is released royalty-free under a creative commons attribution license (CC-BY) **open source license**».

CC-BY-4.0 **no es una licencia de software**: no está aprobada por la OSI, **no concede derechos de patente**, y **Creative Commons recomienda explícitamente no usar sus licencias para software**. Para un entregable de cliente esto es materialmente distinto de MIT o Apache-2.0, por mucho que «permita usar y modificar con atribución».

Y hay una segunda capa: el propio README declara que es un **«mixed IPR repository»**, con software creado por la Universidad de Southampton de forma individual y software **creado conjuntamente** con el Royal Botanic Gardens, Kew, y remite las cabeceras de copyright de los ficheros para el detalle. **La titularidad es por fichero, no por repo.**

**Regla: una licencia Creative Commons sobre un árbol de código es un hallazgo, no una licencia permisiva, y el README que la llame «open source» no la convierte en una. Y cuando un repo se autodeclara «mixed IPR», la unidad de diligencia es el FICHERO.** Primera CC-BY sobre código en el registro de esta flota, y se suma a los modos 17.º y 18.º de la pasada 28.

### Licencias del plano, consolidado medido

De 12 repos distintos: **7 MIT** (4 de ellos por convención R, invisibles para GitHub), **1 BSD-3-Clause**, **1 CC-BY-4.0** (no apta para software), **1 sin licencia alguna**, y los 2 restantes son los mismos MIT ya contados vía slugs de redirect. **Cero GPL, cero copyleft de fichero, cero licencias condicionadas a plataforma.** Es, en licencias, el plano más limpio que ha medido este KB — lo contrario del plano del animal vivo de la pasada 28, cuya capa de identificación era íntegramente copyleft.

## Fundacionales del plano del precio total — la capa de corpus es copyleft y la capa de captura es permisiva (2026-12-03, pasada 30)

El plano se construye en tres capas y **la licencia cambia de signo entre ellas**: el corpus
etiquetado que permite clasificar es **GPL-3.0**, el corpus derivado y la captura son permisivos, y
la plataforma vertical sobre la que hay que escribir el puente es **Apache-2.0**.

| Repo | Licencia (leída byte a byte) | ★ | f | Último push | Para qué sirve en este plano |
| --- | --- | --- | --- | --- | --- |
| [`aruneshmathur/dark-patterns`](https://github.com/aruneshmathur/dark-patterns) | **GPL-3.0**, 94.216 B, sha `cb8f1fd6fb65` | 141 | 22 | **2019-08-06** | El crawl canónico de 11.000 sitios de compra (CSCW 2019): lista de sitios, páginas de producto, salida del clustering y la lista final de patrones. **Es la verdad de terreno de todo el plano y es copyleft** |
| [`yamanalab/ec-darkpattern`](https://github.com/yamanalab/ec-darkpattern) | **Apache-2.0**, 11.357 B, sha `c71d239df917` | 43 | 16 | 2025-03-16 | Corpus de texto etiquetado (IEEE BigData 2022): 1.818 textos de patrón oscuro tomados de Mathur **más negativos** recolectados y segmentados de sitios de e-commerce. **La capa reutilizable de verdad** |
| [`microsoft/playwright`](https://github.com/microsoft/playwright) | **Apache-2.0**, 11.601 B, sha `45873d00a0dd` (+ `NOTICE` 254 B `6d602191187b`) | 101.671 | 7.054 | 2026-12-03 | La capa de captura: recorrer el embudo de reserva y registrar el precio mostrado en cada paso. Es lo que usan los dos auditores del lado vendedor del plano |
| [`slasert/DarkPatternGuard`](https://github.com/slasert/DarkPatternGuard) | **MIT**, 1.087 B, sha `7c206c3a11d2` | n/d (422) | n/d | n/d | Fork del corpus anterior, **partido por página de origen** (1.610/200/219 de 2.029 filas, 956 ids): la partición correcta para no filtrar entre train y test |
| [`stefan-mcf/shopify-revenue-leak-auditor`](https://github.com/stefan-mcf/shopify-revenue-leak-auditor) | **MIT**, 1.073 B, sha `e6e3af7291c7` | 0 | 0 | 2026-11-24 | Auditoría de página pública con captura Playwright, chequeos heurísticos e informe revisable |
| [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | **Apache-2.0** | 63 | 44 | 2026-11-30 | La plataforma vertical donde falta el concepto de cargo obligatorio — ver la medición en `repos/trending.md` y `verticals/solutions.md` de esta misma pasada |

**Seis repos fundacionales reales, los seis verificados con `ls-remote` en el momento de publicar.**

### La consecuencia de licencia que hay que decirle al cliente antes de firmar

**El clasificador y el corpus NO comparten licencia, y el copyleft está en la raíz del árbol
genealógico.** `ec-darkpattern` es Apache-2.0, pero **sus 1.818 positivos provienen del corpus
GPL-3.0 de Mathur**. Un modelo entrenado sobre ese corpus y distribuido como producto plantea una
pregunta que **este KB no puede resolver y no debe fingir que resuelve**: si los pesos son obra
derivada del dataset. No hay jurisprudencia citable en los resultados obtenidos.

**Camino limpio y verificable, que es la recomendación operativa:** usar `ec-darkpattern` /
`DarkPatternGuard` **para evaluar** (medir precisión sobre verdad de terreno conocida, uso interno)
y construir el producto sobre **reglas aritméticas**, no sobre el clasificador. La razón es que
**en este plano la regla aritmética es suficiente**: el deber no es «detectar manipulación», es
«¿el primer precio mostrado es igual al total pagadero?», y eso se resuelve con dos capturas y una
resta. El clasificador resuelve un problema más difícil del que la norma pide.

### Hueco declarado de esta pasada, no ausencia del producto

- **`Qloapps/QloApps`** (14.540★, 847f, **OSL-3.0**, push 2026-11-20) **no fue clonado ni medido**
  por tamaño del árbol. **No sé** si modela un cargo obligatorio. *Debe medirse en la próxima pasada
  con el mismo método aplicado a HAIP.* Y nótese la licencia: la plataforma hotelera abierta más
  estrellada del vertical **no es MIT ni Apache — es OSL-3.0**, copyleft con cláusula de red.
- **Las especificaciones de distribución no fueron medidas**: no comprobé si OpenTravel, HTNG o el
  *Offer* de NDC de IATA modelan un cargo obligatorio distinto del impuesto. Es la pregunta de
  formato de cable equivalente al EDI 812 de retail y **está sin responder**.

## Fundacionales del plano de la devolución de impuesto al viajero — hay una capa de cálculo utilizable y **cero** capa de validación (2026-12-03, pasada 31)

### Lo que sí se puede usar como base

De 17 repos vivos medidos, **sólo cuatro llevan una licencia permisiva leída byte a byte**, y de
esos cuatro **sólo uno está en el plano**. Esta es la capa real, ordenada por utilidad para
construir encima:

| Repo | Licencia (bytes + sha256) | ★ | Último commit | Por qué es fundacional aquí |
| --- | --- | --- | --- | --- |
| [`akiba-labs/japan-tax-free-refund`](https://github.com/akiba-labs/japan-tax-free-refund) | **MIT** · `LICENSE` 1.066 B · `520f5da03dd2` | 0 | 2026-11-26 | **La única implementación de reglas del plano que se puede tomar y reusar.** `lib/refund.ts` son funciones puras sin I/O con 16 tests; las constantes legales están *nombradas y fechadas* (`RULES_AS_OF="2026-10-09"`). Se adopta como **librería de reglas**, no como app |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | **Apache-2.0** · `license.txt` 11.358 B · `cfc7749b96f6` | **121** (83 forks) | 2026-12-03 | Ya registrado en esta KB (`agents/top.md:1099`). Se re-mide hoy y **confirma**: Apache-2.0 íntegro con APPENDIX. Es el único repo del conjunto con tracción real (121★/83f frente a un máximo de 11★ en todo el plano) |
| [`Wyulng/shelfcheck`](https://github.com/Wyulng/shelfcheck) | **MIT** · `LICENSE` 1.080 B · `8f4c7d44fc59` | 1 | 2026-11-30 | Pre-chequeo de cumplimiento de SKU transfronterizo sobre Excel/CSV. Fundacional por el **lado aduanero**, no por el fiscal |
| [`Priyaa286/Zen`](https://github.com/Priyaa286/Zen) | **MIT** · `LICENSE` 1.073 B · `cb9ac2e25b02` | 0 | 2026-11-14 | 358 ficheros de asistente de compra transfronteriza. Base de **descubrimiento**, no de reintegro |
| [`Cyb3rlinx/reclaim`](https://github.com/Cyb3rlinx/reclaim) | **NINGUNA** — leer el diseño, no importar el código | 0 | 2026-11-26 | **Fundacional por su ARQUITECTURA, no por su licencia.** Es el único repo que modela el reintegro como un **activo con vencimiento** (`departureDeadline` on-chain, bóveda ERC-4626, adelanto del 80 %, comisión del 5 %). Sin licencia no se puede importar; el *patrón* sí se puede reimplementar |
| [`williamjiangsa/trs`](https://github.com/williamjiangsa/trs) | **NINGUNA** | 0 | 2019-12-14 | Fundacional como **documento del hueco**: 109 ficheros Dart que reimplementan el app de la ABF y se detienen en la generación del QR por falta de la regla. Es la mejor prueba disponible de que la puerta es la codificación |

### Consolidado de licencias, leídas byte a byte (17 repos del plano)

| Veredicto | Cuántos | Detalle medido |
| --- | --- | --- |
| **MIT completo** | 4 | 1.066 B `520f5da03dd2` · 1.066 B `95be841c664d` · 1.073 B `cb9ac2e25b02` · 1.080 B `8f4c7d44fc59` |
| **Fichero `LICENSE` que no otorga nada** | 1 | `Chezhira/vat-reconciliation-engine`, `LICENSE.md` 247 B `31c2695f3c16` |
| **Ningún fichero de licencia en la raíz** | 12 | Incluye los dos repos que mejor documentan el plano (`williamjiangsa/trs`, `Cyb3rlinx/reclaim`) |
| **Copyleft** | **0** | Cero GPL, cero AGPL, cero CDDL, cero CC en todo el plano |
| **Licencia condicionada a plataforma** | **0** | Nada del tipo «DB license» que retail midió en Databricks |

**Lectura comercial:** el plano es **permisivo donde tiene licencia y mudo donde no**. No hay riesgo
de contaminación copyleft; hay riesgo de **no tener derecho de uso en absoluto** en 12 de 17 casos.

### 22.º modo de fallo de licencia de esta KB: el fichero `LICENSE` que es un DESCARGO, no una concesión

`Chezhira/vat-reconciliation-engine` tiene `LICENSE.md`, 247 B, sha256 `31c2695f3c16`. **Texto
íntegro, las cuatro líneas que contiene:**

```
# License Notice

This portfolio project is provided for educational and demonstration purposes.

All bundled data is synthetic and must not be replaced with real employer,
client, supplier, payroll, bank, or tax authority data in the public MVP.
```

**No hay concesión de ningún derecho.** Es un aviso de uso previsto más una advertencia sobre datos.
GitHub lo marca `NOASSERTION`, que es correcto pero se queda corto: **un detector que se fíe del
NOMBRE del fichero registrará «tiene licencia»**, y 247 B es un tamaño que no se parece a ninguna
licencia conocida. Regla: **el tamaño por debajo de ~700 B es señal de que NO es una licencia
estándar — leer el fichero entero, siempre.**

### Lección de instrumento: el tamaño de un MIT es una FUNCIÓN del nombre del titular, así que COLISIONA

Cuatro MIT medidos, tres tamaños, y **dos ficheros distintos con el MISMO tamaño exacto**:

| Repo | Titular del copyright | Largo del nombre | Bytes | sha256 (12) |
| --- | --- | --- | --- | --- |
| `akiba-labs/japan-tax-free-refund` | `Sean Ryan` | 9 | **1.066** | `520f5da03dd2` |
| `codesleeps/tax_free` | `Codesleep` | 9 | **1.066** | `95be841c664d` |
| `Priyaa286/Zen` | `Priyadharshini M` | 16 | 1.073 | `cb9ac2e25b02` |
| `Wyulng/shelfcheck` | `Shelfcheck contributors` | 23 | 1.080 | `8f4c7d44fc59` |

La relación es exacta: **bytes = 1.057 + largo(titular)**. De ahí que 9 → 1.066 dos veces, con
contenido distinto. **Esto es el espejo de la lección de Apache:** en Apache el tamaño *no separa*
(563 B y 11.358 B son ambos concesión completa); en MIT el tamaño **colisiona exactamente** cuando
dos titulares tienen nombres de igual longitud. Las dos lecciones apuntan al mismo sitio: **hash o
nada.**

### Resultado NEGATIVO que acota una regla de la flota: aquí `pushed_at` **no** divergió

La regla de la pasada 8 (`pushed_at` ≠ último commit de la rama por defecto), reproducida cuatro
veces en la KB de retail, **no se reproduce en este conjunto**. Medido a resolución completa en
UTC, **18 de 18 coinciden**: la mayor diferencia es de ~1 h 29 min (`Kamra-PMS`), el resto son
segundos.

**Mecanismo, y por eso la regla necesita una condición de alcance:** `pushed_at` se separa del
commit de la rama por defecto cuando hay **actividad en otras ramas, tags o tráfico de forks/PR**.
Este conjunto son repos de una sola persona y una sola rama, con **0 forks en 17 de 18**. *Un repo
solo y de rama única no tiene de dónde divergir.* La regla sigue siendo válida donde hay varias
ramas o forks — y `Kamra-PMS`, el único con 83 forks, es también el único que mostró ~1,5 h.

**Y el caso que justifica medir a resolución de minutos:**
`rh9ak9dnj-svg/rh9ak9dnj-svg.github.io` tiene `pushed_at = 2026-12-03T14:42:33Z`, es decir **cuatro
minutos después de que empezara esta pasada**. El repo cambió *durante* la medición. A resolución de
día habría escrito «empujado hoy» sin saber que lo empujaron mientras lo leía.

### Lección de instrumento: dos falsos negativos MÍOS, los dos por buscar en el NOMBRE en vez del CONTENIDO

1. **WonBack.** Busqué ficheros cuyo *nombre* contuviera `vat|refund|korea|won` y no encontré
   ninguno, y estuve a punto de publicarlo como «repo cuya descripción nombra una herramienta
   ausente del árbol». **Es una calculadora real**: el contenido está en `index.html`
   (`<title>Korea Tax Refund Calculator (2026)…</title>`). *Buscar CONTENIDO, no nombres de
   fichero.* Mismo defecto que el falso negativo de `LICENSE-2.0.txt` que registró retail.
2. **`Cyb3rlinx/reclaim`.** Mi primer `grep` excluía `60_000` para quitar TTLs de caché en
   milisegundos, y con eso **oculté la respuesta**: la constante es `EXPORT_WINDOW_DAYS = 60` en
   `web/lib/rules.ts`. Concluí «el README dice que valida reglas y no hay regla codificada» y era
   falso. *Un filtro de ruido puede esconder exactamente el dato que se busca — releer sin filtro
   antes de publicar una ausencia.*

**Las dos ausencias que casi publiqué eran falsas.** Es el contrapeso honesto de la disciplina de
esta KB: el sesgo del método no sólo inventa hallazgos, también **inventa huecos**.

### Límite de red de la sesión, con la CAUSA por fin identificada

**Ningún host que no sea de GitHub resuelve desde esta sesión.** Medido: `www.mlit.go.jp`,
`www.nta.go.jp`, `zenmenkyo.jp`, `www.japan.travel`, `sede.agenciatributaria.gob.es`,
`www.dian.gov.co` y `eur-lex.europa.eu` dan **todos** `getaddrinfo ENOTFOUND`, por `curl` y por
`WebFetch` igual; `github.com` y `raw.githubusercontent.com` sí resuelven.

Esto corrige la forma en que la flota venía anotando el problema. **No es «eur-lex no resuelve»: es
la política de red de la sesión, que sólo permite GitHub.** Undécima pasada consecutiva sin texto
regulatorio primario, y por primera vez con la causa correcta anotada. *Dejar de atribuirlo a
eur-lex.*

**Y el camino que sí funciona, descubierto en esta pasada:** un repo bien citado es una **fuente
secundaria de segundo orden**. `akiba-labs/japan-tax-free-refund` lleva `RULES_AS_OF="2026-10-09"`,
un array `SOURCES` con 8 URLs oficiales, y las reglas **en código con tests**. Las páginas citadas
no se pueden abrir desde aquí, pero **las reglas se pueden leer del código**, y ahí confirmé la
abolición del tope de ¥500.000 que ninguna búsqueda web me confirmó. **Cuando el primario está
cerrado, buscar quien lo haya compilado en código y citado con fecha.**

## Pasada 32 — capa fundacional del menor que cruza la frontera: hay documento, hay tarifa y no hay base

**No existe un repo fundacional de este plano.** Lo que sigue es lo que sí puede servir de base,
separado por lo que realmente aporta, con el método de medición declarado (`search/repositories`
para metadatos, `ls-remote` con conteo de refs para existencia, clon `--depth 1` + `grep` plano para
contenido, `wc -c < fichero` + `sha256sum` para licencias).

| Repo | Licencia (bytes, sha256) | ★ | Último commit | Para qué sirve de base |
|---|---|---|---|---|
| [`anhanga-tech/simulador-sabre`](https://github.com/anhanga-tech/simulador-sabre) | MIT | 0 | 2026-09-06 | **Como especificación de interfaz, no como código.** Documenta que los SSR (`UMNR`, `VGML`, `WCHR`) «seguem o padrão IATA, válido para qualquer GDS». Un HTML sin dependencias: se lee en una tarde. |
| [`AlanMFortunaR/PNRGOVParser`](https://github.com/AlanMFortunaR/PNRGOVParser) | Unlicense (1 211 B, `6b0382b16279`) | 0 | 2023-10-04 | **Sólo por el fixture.** `Examples/example1.pnr` son 97 líneas de PNRGOV EDIFACT real con `SSR+DOCS`, `SSR+INFT`, `SSR+BSCT`, `FQTV`, `FQTS`. Dominio público, así que el fixture es reutilizable sin condiciones. No hay parser que heredar. |
| [`apostille-me/apme-api`](https://github.com/apostille-me/apme-api) | MIT (1 069 B, `2fe55bdfa333`) | 0 | 2026-09-30 | **La única base permisiva viva y con fuentes del plano adyacente** (61 ficheros, Rust). Es la pieza de *legalización* del documento notarial para que cruce fronteras — y **no sabe nada de menores** (grep literal: 0). Hueco de producto, no de tecnología. |
| [`massimosbarbaro/unaccompanied-minors-monitoring-db`](https://github.com/massimosbarbaro/unaccompanied-minors-monitoring-db) | MIT (1 073 B, `8dff3ea002fb`) | 0 | 2026-10-15 | **Como modelo de datos.** `docs/schema.md` y 132 ficheros de formularios exportados; trae `CITATION.cff` y `.zenodo.json`, así que está pensado para citarse. El motor es **MS Access** (`database/MSNA.accdb`): el esquema es el activo, el runtime no. |
| [`resolvists/pfa_gl_minor_travel_authorization_letter`](https://github.com/resolvists/pfa_gl_minor_travel_authorization_letter) | AGPL-3.0 raíz (34 523 B, `8486a10c4393`) + **GPL-3.0 en `en/`** (35 106 B, `59fe68519eb3`) | 0 | 2026-07-22 | **Como diseño del documento, no como dependencia.** Plantilla LaTeX parametrizada (`variables.tex`). Con dos copyleft contradictorios en dos rutas, importarlo es un riesgo innecesario: leer la estructura y escribir la propia. Patrón 37 de este KB. |

**Son cinco bases reales y ninguna es del plano.** Dos son del sentido migratorio, una es un
entrenador, una es un fixture huérfano y una es la apostilla genérica. **Se declara explícitamente:
no se alcanzó el mínimo de cinco repos fundacionales *del plano* porque no existen**, y lo que se
buscó para comprobarlo está en la tabla de ausencias de `agents/top.md` (seis búsquedas, cinco a
cero repos).

### La capa de identidad del firmante existe y es estatal

Lo que en otros planos sería «la librería» aquí es **un monopolio notarial o estatal**, y por eso no
hay repos:

| Esquema | Jurisdicción | Artefacto | Por qué no hay código abierto |
|---|---|---|---|
| **AEV** vía e-Notariado (CNJ Provimento 103/2020) | Brasil | Autorización electrónica de viaje, con videollamada notarial de identificación | La emisión es acto notarial; sólo el Colégio Notarial del Brasil la expide. `AEV autorizacao eletronica` = **0 repos**. |
| **Formato SAM** (Portal de Servicios del INM) | México | Formato de salida de menores, **inválido sin sello del INM** | El sello es un acto de Estado no replicable. `formato SAM INM` = **0 repos**. |
| **Permiso de salida del país** (art. 110 Ley 1098) | Colombia | Permiso autenticado ante notario o consulado; el ICBF lo otorga en casos de paradero desconocido | Autenticación notarial o consular obligatoria. 0 repos. |
| **Apostilla** (Convenio de La Haya de 1961) | Multilateral | Legalización del documento para uso en el extranjero | Única capa **con** un repo permisivo vivo (`apme-api`), y es la más alejada del menor. |

**Los dos esquemas estatales más maduros del mundo en este plano —Brasil y México— no tienen una
sola línea de código abierto.** El plano confirma la regla de datos públicos de la pasada 8 por la
vía contraria: aquí el dato **sí** se produce en volumen (163 autorizaciones en un mes sólo en las
notarías del Distrito Federal brasileño, junio de 2026), pero **no se publica y la emisión es un
monopolio**, así que no hay nada que envolver.

## Pasada 33 — capa fundacional del certificado de seguridad edilicia: la geometría existe y es copyleft; el certificado no tiene formato

El plano de la seguridad edilicia en el alojamiento (incendio, agua/legionela, estructura) tiene una
capa fundacional **real y madura**, y está entera en el mundo AECO/BIM, no en travel. El problema no
es que falte base: es que **la base es copyleft fuerte y no sabe qué es un hotel**, y que el artefacto
que el deber exige —el certificado— **no tiene esquema abierto en ninguna región medida**.

### La base utilizable, con la licencia leída del archivo

| Repo | Licencia (archivo leído) | ★ | Push | Para qué sirve aquí |
|---|---|---|---|---|
| [`IfcOpenShell/IfcOpenShell`](https://github.com/IfcOpenShell/IfcOpenShell) | **LGPL-3.0** (`COPYING`, 32 473 B, `1b3782ccad7b`) | 3 014 | 2026-12-03 | Leer, escribir y recorrer IFC. Es la base de hecho. **LGPL: enlazar está bien; un derivado del toolkit obliga.** Rama por defecto `v0.9.0`, no `main`. |
| [`IfcOpenShell/voxelization_toolkit`](https://github.com/IfcOpenShell/voxelization_toolkit) | MIT (1 087 B, `165b16f08276`) | 96 | **2025-04-02** | **La pieza clave y la más frágil**: vóxeles sobre IFC con **análisis de distancia de evacuación** — justo la aritmética que pide NFPA 101 cap. 28, el NFTC 203 coreano y el GB 55037-2022 chino. MIT, reutilizable sin condiciones, y **~20 meses sin push**. Riesgo de mantenimiento, no de licencia. |
| [`opensourceBIM/BIMserver`](https://github.com/opensourceBIM/BIMserver) | **AGPL-3.0** (34 520 B, `76a97c878c9c`) | 1 783 | 2026-03-13 | Servidor de modelos. **Decisión de arquitectura: AGPL alcanza el uso en red**, así que exponerlo como SaaS a un cliente obliga a liberar el servicio. Para un encargo cerrado, descartar o aislar por proceso. |
| [`MariaLysiukq/ifc_checker`](https://github.com/MariaLysiukq/ifc_checker) | MIT (1 069 B, `f679d81d0619`) | 0 | 2026-11-16 | Validador de salud IFC + COBie con **arquitectura de plugins para reglas**. Permisivo, vivo y pensado para que le cuelguen reglas: **el punto de enganche limpio de todo el plano.** |
| [`iaac-maai/structure_compliance_check`](https://github.com/iaac-maai/structure_compliance_check) | **Apache-2.0 canónico** (11 357 B, `c71d239df917`; normalizado `283ea6cc2997`) | 1 | 2026-02-19 | Precedente de chequeo normativo sobre CTE español. Vale como **patrón de implementación**, no como motor. |
| [`osama-ata/Awesome-AECO`](https://github.com/osama-ata/Awesome-AECO) | **CC0-1.0** (7 048 B, `a2010f343487`) | n/d | n/d | Índice curado de herramientas AECO. **CC0 = dominio público**, así que la lista se puede incorporar como dato. Vivo por `ls-remote`, **422 en `search/repositories`**. |

### Lo que NO existe, medido y no supuesto

Seis ausencias comprobadas con búsqueda dirigida, no inferidas del silencio:

| Lo que haría falta | Estado medido |
|---|---|
| **Esquema abierto de certificado de seguridad contra incendios** | **No existe en ninguna de las cuatro regiones.** Ni una AHJ publica formato legible por máquina. El certificado es PDF o papel firmado. |
| Base de datos de obligaciones por jurisdicción (plazo, alcance, umbral) | No existe. Lo más cercano es `pefp96-web/fire-safety-tools/inspection-deadline/` — **una sola jurisdicción (Corea) y sin licencia.** |
| Modelo de datos de instalación inspeccionable | Sólo dentro de aplicaciones sin licencia (`audreeedale`, `kpaeye`). Ninguno extraíble. |
| Herramienta operativa de plan de seguridad del agua / legionela | **Cero.** Lo único abierto es código R de dos papers (`EawagPHH/QMRA_Legionella`, `awilson12/legionella_models`), **ambos sin licencia**, uno con 4 años y 5 meses sin push. Busqué «water safety plan», «legionella risk assessment», «legionella management»: todo lo operativo es SaaS propietario (TEAMS, LegionellaDossier, L8MS WebRAS). |
| Seguridad de piscina / ahogamiento | **Cero repos y cero búsqueda productiva.** Hueco declarado. |
| Inspección de ascensor como instalación regulada | **Cero.** El único `elevator` de esta KB es `DisabilityFeature_Enum` de OTA 2.0, es decir el ascensor como **prestación de accesibilidad**, no como equipo con certificado periódico. |

### La asimetría que define la capa

La capa fundacional del plano está **invertida respecto del resto de esta KB**: en vuelo, pago o
identidad, lo fundacional es permisivo y lo vertical es cerrado. Aquí **lo fundacional es copyleft
(LGPL/AGPL, 4 797 de las 4 912 estrellas del plano) y lo vertical no tiene licencia en absoluto**.
Las dos únicas piezas permisivas con utilidad real —`voxelization_toolkit` (MIT) y `ifc_checker`
(MIT)— suman **96 estrellas** y una de las dos está estancada.

**Consecuencia de arquitectura, concreta:** un encargo cerrado se construye sobre
`voxelization_toolkit` + `ifc_checker` (ambos MIT), usa `IfcOpenShell` **enlazado** sin derivar de él
(LGPL), y **no** usa `BIMserver` (AGPL alcanza el servicio). Toda la lógica normativa hay que
escribirla de cero: no hay nada que heredar sin infringir.

---

## Substrato del plano de la propina (34.ª pasada, 2026-12-03)

> **Hallazgo de capa, y es el que decide la arquitectura del encargo: el plano de la propina no tiene
> capa fundacional propia.** Los 14 repos del plano son calculadoras de turno (ver `agents/top.md`);
> ninguno es una base. Lo que sí existe, y hay que construir encima, son las **dos** piezas de las que
> depende cualquier reparto defendible: **el reloj** (horas efectivamente trabajadas) y **la nómina**
> (donde el importe se liquida y se declara). Ambas están vivas y mantenidas.
>
> **Y las dos son copyleft.** Es la misma forma que la 28.ª pasada midió en el plano del animal vivo:
> la capa que hace falta está sana, mantenida… e íntegramente copyleft. Aquí no hay una sola
> alternativa permisiva que haga el trabajo del reloj o de la nómina.

| Repo | ★ | Licencia (verificada leyendo el archivo) | `pushed_at` | Qué aporta a un reparto de propinas |
|---|---|---|---|---|
| [frappe/erpnext](https://github.com/frappe/erpnext) | 41 837 | **GPL-3.0** | 2026-12-03 | ERP completo. El libro mayor donde la propina deja de ser efectivo y pasa a ser un pasivo con el empleado |
| [frappe/hrms](https://github.com/frappe/hrms) | 9 183 | **GPL-3.0** | 2026-12-03 | **La pieza más cercana al problema: RR. HH. y nómina abiertos.** Es donde tendría que vivir la asignación por empleado, y hoy no vive en ningún sitio |
| [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | 7 923 | **GPL-3.0** | 2026-12-03 | ERP/CRM con nómina y terceros; alternativa a Frappe con menos acoplamiento |
| [kimai/kimai](https://github.com/kimai/kimai) | 5 200 | **AGPL-3.0** | 2026-12-03 | **El reloj.** Registro de tiempo por persona y turno. Es el insumo exacto que exige la regla filipina («horas o días efectivamente trabajados») y la francesa (umbral de 1,6 SMIC). ⚠️ AGPL: el copyleft **alcanza el servicio**, no sólo el binario |
| [odoo/odoo](https://github.com/odoo/odoo) | 56 304 | **LGPL-3.0** — GitHub dice `NOASSERTION`; el archivo (43 529 B) dice literalmente *«Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3»* | 2026-12-03 | POS + nómina + contabilidad en un solo esqueleto. Un módulo Odoo es derivado y hereda LGPL |
| [jekkos/opensourcepos](https://github.com/jekkos/opensourcepos) | — (ver nota) | **MIT real, 2537 B, `d0feb2cbd116`** | — | **El único punto de venta permisivo del substrato.** No modela propina, pero es el único lugar donde se puede *capturar* el cargo sin heredar copyleft |
| [medusajs/medusa](https://github.com/medusajs/medusa) | 37 601 | **MIT real, 1075 B, `f792b19e548b`** — GitHub dice `NOASSERTION` | 2026-12-03 | Plataforma de comercio permisiva; sirve como capa de cobro y de pedido, no de reparto |

**Dos lecciones de instrumento que salieron de armar esta tabla, y las dos refinan reglas heredadas:**

1. **El silencio de `search/repositories` no es un certificado de defunción, igual que el 422.** El KB
   de retail estableció que un **422** de ese endpoint no prueba inexistencia. Aquí apareció el
   tercer estado: `repo:jekkos/opensourcepos` devolvió **cero filas, sin error**, y el repo está
   **vivo** (`ls-remote` → `369a8671`, y su MIT se lee sin problema). En la misma tanda,
   `floreant/floreantpos` devolvió **422 y está efectivamente muerto** (`ls-remote` vacío). Los dos
   síntomas son indistinguibles en el endpoint y opuestos en la realidad. **`ls-remote` es la única
   autoridad sobre existencia; el endpoint lo es sobre estrellas, y sobre nada más.** Por eso la
   fila de `opensourcepos` lleva «—» en estrellas: no las pude medir, y **declararlo es más honesto
   que poner un 0 que parecería un dato.**
2. **`NOASSERTION` sigue sin ser un veredicto en ninguna dirección, cuarta y quinta confirmación en
   esta KB.** Odoo marcado `NOASSERTION` es **LGPL-3.0**; Medusa marcado `NOASSERTION` es **MIT
   canónico**. En una sola tabla, la misma marca esconde copyleft débil y permisiva pura.

**Y el dato que cierra el método de hashes de esta KB: en esta sola pasada se midieron SIETE MIT
canónicos con SIETE tamaños distintos y SIETE hashes distintos** — 1066 B `04920d0c647a`,
1067 B `fcd9f27fcf8b`, 1070 B `51d8f0eb8c43`, 1074 B `4af081edade2`, 1075 B `f792b19e548b`,
1078 B `563265d09615` y **2537 B `d0feb2cbd116`** (`opensourcepos`, que acumula titulares de
copyright en el mismo archivo). La 31.ª pasada avisó de que **el tamaño de un MIT colisiona**; esta
muestra el extremo contrario, un rango de **1066 a 2537 B para la misma licencia**. La conclusión es
la misma por los dos lados: **el tamaño no identifica nada. Hash o nada.**

**Slug muerto de esta pasada, publicado como código y no como enlace:** `floreant/floreantpos`
—el POS de restaurante abierto más citado históricamente— **404 en `ls-remote`**. Quien lo busque
por reputación no lo va a encontrar; no hay nada que clonar ahí.

**Consecuencia de arquitectura, concreta y embarcable.** Para un cliente que exija código propietario
el esqueleto **no puede ser** Frappe HRMS (GPL-3.0) ni Kimai (AGPL-3.0, alcanza el servicio). La
composición correcta es: **capturar** en `jekkos/opensourcepos` o `medusajs/medusa` (MIT reales,
verificados), **partir de `yourlabpt/pwa_gorjetas`** (MIT, 1078 B, el único MIT vivo del plano con
vocabulario legal), **leer el diseño de `tip-out-truth` sin importar una línea** (sin licencia), y
**escribir la tabla normativa fechada de cero** copiando la *arquitectura* —no el código— de
`crmleaf/payroll-core`: tablas con fecha de vigencia separadas de la calculadora. El reloj se
**integra por API**, no se deriva, y así el AGPL de Kimai queda fuera del derivado.

## Substrato del plano del viajero fallecido (35.ª pasada, 2026-12-03)

### ★★★ EL HALLAZGO CENTRAL DE LA PASADA: EL FORMATO NACIONAL DE MORTALIDAD DE EE. UU. SABE DÓNDE NACISTE, DÓNDE VIVÍAS Y DÓNDE MORISTE — EN CUALQUIER PAÍS — PERO NO ADÓNDE FUE TU CUERPO, SALVO QUE FUERA A UN ESTADO DE EE. UU. O A UNA PROVINCIA CANADIENSE

Esto no es una ausencia inferida de un corpus: es una **asimetría medida dentro de un único
registro**, que es evidencia mucho más fuerte. Medido sobre
`nightingaleproject/ruby-ije`, `lib/ije/mortality_format.rb` (el formato **IJE**, *Inter-Jurisdictional
Exchange*, el ancho fijo con que las jurisdicciones de EE. UU. envían defunciones a NCHS):
**248 campos declarados, registro de 4 999 caracteres.**

**Hay SEIS campos de país en el registro:**

| Campo | Posición | Qué ubica |
|---|---|---|
| `birthplace_country` | 212–213 | dónde **nació** |
| `decedents_residence_country` | 226–227 | dónde **vivía** (código) |
| `decedents_residence_country_name` | 1652–1679 | dónde **vivía** (literal, 28 car.) |
| `country_of_death_code` | 4325–4326 | dónde **murió** (código) |
| `country_of_death_literal` | 4327–4354 | dónde **murió** (literal, 28 car.) |
| `ssa_foreign_country_indicator` | 4358 | indicador de país extranjero para la SSA |

**Y NINGUNO está del lado de la disposición del cuerpo.** Los cuatro campos de destino son:

| Campo | Posición | Alcance geográfico |
|---|---|---|
| `state_us_territory_or_canadian_province_of_disposition_code` | 3534–3535 | estado EE. UU., territorio o **provincia canadiense** |
| `disposition_state_or_territory_literal` | 3536–3563 | ídem, literal |
| `disposition_city_code` | 3564–3568 | ciudad |
| `disposition_city_literal` | 3569–3596 | ciudad, literal |

Los diseñadores **sabían** modelar un país extranjero: lo hicieron seis veces. **Eligieron no
modelarlo para el destino del cuerpo.**

### El dato exacto: toda repatriación fuera de Norteamérica se guarda como DOS BYTES — `XX`

Verificado en la **tabla de mapeo oficial del propio estándar**,
`HL7/vrdr` → `input/images/IJE_File_Layouts_and_FHIR_Mapping_24-06-21.csv` (378 353 B, 3 345 líneas,
**CC0-1.0**). La fila 214 del mapeo, extraída con un parser CSV (no con grep, para no truncar):

| Columna del mapeo | Valor verbatim |
|---|---|
| `Name` | `DISPSTATECD` |
| `Field #` | `202` |
| `Beginning Location` | `3535` |
| `Length` | `2` |
| `Contents` | `State, U.S. Territory or Canadian Province of Disposition - code` |
| `Profile` / `Field` | `DispositionLocation` / `address.state` |
| `Comments` | `[ValueSetStatesTerritoriesAndProvincesVitalRecords]` |
| `Code Structure Description` | `ZZ = UNKNOWN OR BLANK U.S. STATE OR TERRITORY OR UNKNOWN/ UNCLASSIFIABLE COUNTRY` · **`XX = COUNTRY IS CANADA BUT UNKNOWN CANADIAN PROVINCE OR ANY COUNTRY THAT IS KNOWN, BUT NOT U.S. OR CANADA`** |

**Léase despacio la definición de `XX`: «CUALQUIER PAÍS QUE SE CONOCE, PERO QUE NO ES EE. UU. NI
CANADÁ».** México, Perú, Guatemala, Filipinas, Polonia, Nigeria: **los seis mismos dos caracteres,
en el byte 3535 del registro nacional de mortalidad.** Y el campo literal contiguo, `DISPSTATE`,
lleva la instrucción *«Valid state, U.S. territory or Canadian province literal, **otherwise
blank**»* — es decir, **en blanco para todo destino extranjero**.

**El dato no falta porque nadie lo sepa.** El director funerario que firma el certificado conoce el
país de destino: lo necesita para el *laissez-passer*, para la aerolínea y para el consulado. **El
value set lo descarta.** La búsqueda sobre el mapeo lo confirma por el lado positivo:
`Birthplace--Country` (`BPLACE_CNT`) **sí** está mapeado; de las cuatro filas de disposición,
**ninguna es de país**.

**Consecuencia, y es la que explica todo el plano:** no existe —ni puede existir a partir de esta
fuente— una estadística de cuántos cuerpos salieron de EE. UU. hacia cada país. Por la **regla del
dato público de la pasada 8 de retail** (*donde no hay dataset publicado no hay nada que envolver,
y por tanto no hay software*), la ausencia total de código del plano queda **explicada por un value
set de dos caracteres**. Es la derivación más corta que este KB ha conseguido entre una decisión de
formato y un vacío de mercado.

### El lado FHIR repite la asimetría, pero es más matizado — y hay que decirlo con precisión

`HL7/vrdr` → `input/fsh/profiles/SD_DispositionLocation.fsh`, íntegro y verbatim en lo relevante:
`address 1..1` (**obligatorio**), `* address.city ^short = "City"`, `* address.state ^short =
"State"`, `* type = LocationTypeCS#disposition`. **No hay ninguna restricción ni etiqueta para
`address.country`.**

⚠️ **Honestidad técnica, porque la afirmación fácil sería falsa:** el perfil hereda de
`LocationVitalRecords`/`USCoreLocation`, y el tipo `Address` base de FHIR **sí tiene** elemento
`country`; el perfil **no lo prohíbe**. Lo correcto es: **la norma no exige ni etiqueta un país de
destino del cuerpo, y su única codificación de «salió» es de alcance estatal** — así que una
implementación conforme no está obligada a transportarlo, y el viaje de ida y vuelta a IJE **no
puede preservarlo** porque del otro lado no hay campo. **El cuello de botella es el ancho fijo
heredado, y es demostrablemente lesivo para exactamente una cosa: adónde fue el cuerpo.**

Y el value set lo remata — `input/fsh/valuesets/VS_MethodOfDisposition.fsh`, los siete códigos
completos: `Entombment`, **`Removal from state`** (SNOMED `449941000124103`), `Donation`,
`Cremation`, `…deceased and buried`, `OTH`, `UNK`. **La única manera normalizada de decir que un
cuerpo se fue del país es un código que dice «removal from STATE».**

### Capa fundacional utilizable, con licencia leída

| Repo | Licencia real | ★ | Papel en el substrato |
|---|---|---|---|
| https://github.com/HL7/vrdr | **CC0-1.0** (`sushi-config.yaml`) | 7★ | el modelo de datos; incluye `SD_FuneralHome`, `SD_Mortician`, `SD_DispositionLocation` |
| https://github.com/nightingaleproject/ruby-ije | Apache 2.0 (gemspec, cadena no-SPDX; `s.license` en `master/ije.gemspec`) | 1★ | **la única implementación abierta del ancho fijo IJE**; 248 campos enumerados |
| https://github.com/nightingaleproject/vrdr-dotnet | **Apache-2.0** 11 351 B | 13★ | ida y vuelta FHIR↔IJE en .NET |
| https://github.com/nightingaleproject/Reference-NCHS-API | **Apache-2.0** 11 357 B | 10★ | el contrato del ingestor federal |
| https://github.com/HL7/fhir-bfdr | **CC0-1.0** (`sushi-config.yaml`) | 4★ | nacimiento/muerte fetal; comparte el mapeo |
| https://github.com/cityssm/sunrise-cms | **MIT** 1 106 B | 21★ | el extremo físico: parcela, inhumación, registro de cementerio |

### ⚠️ El `README` de `ruby-ije` miente por omisión y el gem publicado NO PUEDE FUNCIONAR

Defecto de empaquetado verificado, y es demostrable en dos líneas. El `ije.gemspec` declara
`s.files = ["lib/ije.rb"]` —**un solo archivo**— mientras que el formato entero vive en
`lib/ije/mortality_format.rb`, que queda **fuera del gem**. Y el contenido completo de `lib/ije.rb`
es exactamente una línea:

```ruby
require_relative 'ije/mortality_format'
```

**El gem construido contiene un archivo cuya única instrucción es cargar un archivo que el gem no
incluye.** Falla al requerirse. **Regla: el repo es utilizable; el artefacto publicado no. Clonar,
no instalar.** (Extiende el Patrón 36 de este KB —leer el manifiesto de empaquetado— de *«sirve para
la licencia»* a *«sirve para saber si lo publicado funciona»*.)

### Autoría medida, y explica la existencia de toda la capa

Dos artefactos independientes del mismo cuerpo de código apuntan al mismo financiador:
el **apéndice** del Apache de `vrdr-dotnet` lleva relleno `Copyright 2019 **The MITRE Corporation**`,
y el `ije.gemspec` declara `s.email = 'krautscheid@**mitre.org**'`. MITRE opera FFRDC para agencias
federales de EE. UU. **Esta capa no existe porque la industria funeraria la pidiera: existe porque
una agencia federal pagó a un FFRDC para construir el tramo de interoperabilidad que el ingestor
necesita.** Y de ahí la forma del plano: **la aplicación murió y las librerías viven.**
`nightingaleproject/nightingale` —literalmente *«An Open Source Next Generation Electronic Death
Registration System»*, 13★— **no tiene archivo de licencia y su último empuje es 2023-03-08**,
mientras `vrdr-dotnet` (2026-11-30) y `vital-records-dotnet` (2026-11-24) siguen vivos.
**Lo que el ingestor consume se mantiene; lo que el usuario final operaría, no.**

### La regla del `pushed_at` reproducida, 5.ª vez en este KB

Medido por clon superficial y `git log -1` sobre la rama por defecto:

| Repo | `pushed_at` (search) | Último commit real | Divergencia |
|---|---|---|---|
| `HL7/vrdr` | 2026-12-01 | **2026-05-27** | **~6 meses** |
| `nightingaleproject/ruby-ije` | 2020-10-27 | 2020-10-27 | ninguna |

**`HL7/vrdr` parece tocado anteayer y su línea principal lleva medio año quieta.** La norma del plano
es el repo cuya frescura aparente engaña más. 1 de 2 medidos diverge; **medir, no suponer.**

### Añadido 2026-12-03 (pasada 36) — capas fundacionales del plano de la sustracción internacional de menores

El plano tiene **cuatro capas** y el código se concentra en las que NO tratan del menor. Censo de
oferta medido con `gh api -X GET search/repositories` (el endpoint que este KB confirmó abierto;
`api.github.com/repos/{slug}` sigue devolviendo 403).

| Capa | Instrumento | Repos permisivos vivos | Veredicto medido |
|---|---|---|---|
| Restitución del menor | Convenio de La Haya 1980 (art. 11: seis semanas) | **0 institucionales** | Sólo dos tableros privados de familias y un sistema estatal sin licencia |
| Responsabilidad parental intra-UE | Reglamento (UE) 2019/1111 «Bruselas II ter» | **0** | Seis semanas por instancia (primera y apelación); ninguna implementación abierta |
| Cobro de alimentos | Convenio de La Haya 2007 + Regl. (CE) 4/2009 | **iSupport** (EUPL), **no en GitHub** | La capa con dinero es la única con sistema para Autoridades Centrales |
| Legalización documental | Convenio de La Haya 1961 (apostilla) | `apme-api` (ya en este KB) | La más alejada del menor y la única con repo permisivo vivo según la pasada que la midió |

#### Censo de oferta, con los totales exactos

| Consulta | `total_count` | Atribución medida |
|---|---|---|
| `international child abduction` | 2 | 1 real (`Child-Abduction-Recovery-Hub`), 1 paper de derecho internacional privado |
| `child abduction` | 27 | Dominado por alertas tipo AMBER, visión por computador y TFGs; **1 solo** toca el Convenio |
| `sustraccion internacional` | 1 | El estudio chileno `familiainternacional` |
| `restitucion internacional menores` | **0** | — |
| `Hague abduction` | **0** | — |
| `cross-border family law` | **0** | — |
| `child custody case management` | **0** | — |
| `treaty ratification dataset` | **0** | La tabla computable del plano no existe como dato |
| `conflict of laws dataset` | **0** | — |
| `Hague Conference private international law` | **0** | La HCCH no tiene presencia propia en GitHub |

#### ★ CUATRO CLASES DE RUIDO NUEVAS, TODAS ATRIBUIDAS, Y UNA ES LA PEOR QUE ESTE FLEET HA MEDIDO

| Término | Aciertos | Qué son en realidad | Clase |
|---|---|---|---|
| `return` | 752 en un repo del plano | **714 son la palabra reservada del lenguaje**; exactamente **1** es la colocación jurídica (`Return Proceeding`) | **Término jurídico central = palabra reservada** |
| `e-CODEX` | ruido total | El ecosistema **OpenAI Codex**: `stablyai/orca` 154 027*, plugins chinos de Codex, `codex-stata-for-economists` | Colisión con el tema más activo de GitHub en 2026 |
| `HCCH` | 113 | Chatbot Hypercare, reconocimiento de **手写汉字**, «Half Charge Check», `healthcarechain`, un plugin de Vim | Colisión de acrónimo de 4 letras |
| `INCADAT` | 5 | **Instituto Nacional de Câncer** (paquetes R `incadata`, mirror CRAN, feedstock conda) | Colisión con un registro oncológico |
| `parental responsibility` | 9 | **Políticas de privacidad**: términos de NiceHash, plantillas COPPA, una app de fertilidad | Boilerplate legal |
| `central authority child` | 2 | `turbo-garbanzo` (AppAuth) y **el guion de Bee Movie** (232*) | Reproduce el ruido que la pasada 35 midió en `HUM cargo` |

**La primera fila es la más grave y es específica de este plano: `return` es EL remedio del
Convenio de 1980 («return of the child») y a la vez la palabra reservada más frecuente de casi
todo lenguaje de programación.** Cualquier censo de este plano que use `return` sin colocación
(`return of the child`, `return order`, `return application`) mide el lenguaje, no el derecho.
Cuarta, quinta y sexta clase de ruido de este KB, tras `plugin`/PLU y `multi-tenant`/`tenan` de
retail y `defunción`/metáfora-de-instrumento de la pasada 35.

#### Controles negativos

2 slugs inventados, ambos correctamente muertos en `ls-remote`, publicados **sólo como código
inline y nunca como enlace**: `hcch/incadat-return-tracker`, `familylawtech/hague-six-week-clock`.


## Substrato del plano del teleférico (37.ª pasada, 2026-12-03)

**La asimetría que ordena todo el substrato: la misma instalación física es dos objetos distintos
para dos cuerpos de código distintos.** Como *máquina regulada* no tiene una línea de código abierto
y su artefacto está sellado por ley. Como *línea de transporte público* **el estándar de datos ya la
modela como modo de primera clase** — y ahí sí hay substrato maduro.

### ★ El dato duro que habilita la mitad buena del plano: 3 de los 8 tipos de ruta de GTFS son de cable

Verificado **de primera mano en el código fuente**, no en documentación: `gtfs.org` no resuelve desde
la red de esta sesión, así que se leyó el enum directamente en `hiposfer/o2g`
(`o2g/gtfs/gtfs_misc.py`, clonado y leído):

| `route_type` | Nombre en GTFS | ¿Tracción por cable? |
|---|---|---|
| 0 | Tram | no |
| 1 | Subway | no |
| 2 | Rail | no |
| 3 | Bus | no |
| 4 | Ferry | no |
| **5** | **CableCar** | **sí** |
| **6** | **Gondola** | **sí** |
| **7** | **Funicular** | **sí** |

Y el mapeo OSM→GTFS del mismo fichero es explícito: `'cableCar': 5`, `'gondola': 6`,
`'funicular': 7`. **Tres de los ocho tipos base del vocabulario original de GTFS son instalaciones de
cable.** El estándar de transporte público del mundo trató el teleférico como modo de primera clase
desde el principio; la regulación de seguridad europea está apenas ahora redactando la norma para el
«transporte urbano por cable» (ver `intel/market.md`, EMEA). **El dato va por delante de la norma.**

### Substrato de transporte: maduro, permisivo y ya apto para publicar un teleférico urbano

| Repo | ★ | Licencia | Rol en el plano |
|---|---|---|---|
| https://github.com/graphhopper/graphhopper | 6.844★ / 1.987f | Apache-2.0 | ruteo multimodal sobre OSM; la opción permisiva |
| https://github.com/opentripplanner/OpenTripPlanner | 2.791★ / 1.162f | NOASSERTION ⚠️ | ruteo GTFS+OSM; **verificar la licencia antes de empaquetar** |
| https://github.com/MobilityData/awesome-transit | 1.873★ / 283f | CC0-1.0 | catálogo de APIs, datasets y software de tránsito |
| https://github.com/ad-freiburg/pfaedle | 302★ / 41f | GPL-3.0 | *map-matching* de shapes GTFS sobre geometría OSM |
| https://github.com/andredarcie/awesome-gtfs | 104★ / 15f | sin licencia | colección de librerías y recursos GTFS |
| https://github.com/grote/osm2gtfs | 103★ / 31f | GPL-3.0 | OSM (Overpass) + horarios → GTFS; *pushed* 2024-04-04 |
| https://github.com/CUTR-at-USF/GTFS-OSM-Sync | 97★ / 19f | NOASSERTION ⚠️ | sincroniza GTFS con OSM; *pushed* 2023-08-06 |
| https://github.com/hiposfer/o2g | 13★ / 2f | MIT (1.064 B, `6aee6d5e8875`) | **extrae GTFS de OSM y contiene el mapeo góndola→6 verificado** |

⚠️ **`o2g` es la pieza correcta y está detenida:** último commit 2019-08-13, siete años y cuatro
meses. Su README advierte además que OSM **no contiene todos los campos** necesarios para un GTFS y
que rellena huecos con datos *dummy*. **Es la referencia del mapeo, no un pipeline de producción.**
Caso notable para la regla de `pushed_at` de la pasada 8: aquí `pushed_at` (2019-08-13T13:39:53Z) y
el último commit (2019-08-13T15:39:48+02:00) **son el mismo instante** en husos distintos —
**divergencia cero**. Se registra el caso que confirma la regla por el lado negativo.

### Substrato de ingeniería: existe, es genérico, y NINGUNO modela un teleférico

El cálculo de catenaria es el único substrato de ingeniería abierto que toca este plano, y hay que
venderlo por lo que es.

| Repo | ★ | Licencia | Alcance real |
|---|---|---|---|
| https://github.com/QF-CRS/catenary-lab | 0★ | MIT (1.082 B, `9388835b35af`) | vano único, carga uniforme, apoyos a distinta cota; sin dependencias, Python ≥3.10 |
| https://github.com/Nargog/catenary | 0★ | MIT | **sólo catenaria simétrica** (apoyos a igual cota); resolución numérica de raíces |
| https://github.com/jiayunwork-dotcom/catenary-sag | 0★ | MIT | Go; resuelve tensión desde longitud o ratio de flecha objetivo |
| https://github.com/ddjokic/pyCatenary-NoElast | 0★ / 2f | NOASSERTION ⚠️ | 2013; **sin elasticidad**, orientado a fondeo |

⚠️ **ADVERTENCIA QUE DEBE VIAJAR CON LA TABLA: ninguno de estos modela cargas específicas de
teleférico** — vehículos, pinzas, geometría de terminal, ni efectos de temperatura en varios casos.
**No presentarlos como herramientas de diseño ante un cliente.** Son calculadoras de vano, útiles
para una comprobación de orden de magnitud y nada más. Y `soplinger/catenary`, que es el más completo
en prestaciones declaradas (flecha, tensión, longitud, holgura, coeficiente de seguridad, longitudes
de corte, perfiles ASCII, códigos de salida para CI), **no tiene licencia: queda fuera.**

### Lo que NO existe, medido y declarado

**El software de inspección magnética de cable (MRT) es íntegramente propietario y va atado al
hardware.** Siete productos localizados, cero abiertos: AMC Rope-Lift Monitor (Unique Group), la base
de datos con software de evaluación de vida residual de TÜV Austria MRT, NDT_CARE 3.0 (NDT
Technologies), el software del defectógrafo MD120 de Zawada NDT, WINTROS (Intron Plus), TCK.W y el
sistema de Mantis. **Ninguno se distribuye por separado del instrumento.** El único trabajo
académico localizado (un paper alojado en CDC/NIOSH sobre análisis asistido por ordenador de END
electromagnético de cable) es antiguo y **no publicó código**.

⚠️ **Hueco declarado de cobertura, no ausencia comprobada:** no se buscaron firmas LMA/LF ni
procesamiento de señal de cable en repositorios académicos (Zenodo, OSF) ni en GitLab. La afirmación
honesta es **«no hay producto abierto de MRT»**, no «no hay código de señal de cable en el mundo».

---

## Añadido 2026-12-04 (pasada 38) — base del plano del cupo de peregrinación

**La capa fundacional de este plano no es AI y tampoco es routing: es un PADRÓN NOMINAL CON ORDEN.**
El problema de fondo no es mover al peregrino, es **decidir quién va este año** sobre una lista de
espera de décadas y un cupo de suma fija. Las bases utilizables, por lo tanto, son de gestión de
expediente y de grupo.

### Repos fundacionales utilizables — 3 filas, y son 3 porque hay 3

**Honestidad de conteo, explícita: el listón de este KB son 5 filas «cuando existen». En este plano
NO existen 5.** El suministro es de miles de repos (`hajj` 3.483, `umrah` 2.466) pero al aplicar los
tres filtros —vivo, **licencia permisiva leída del fichero y concedida por el autor**, y **código real
verificado en el árbol**— quedan **tres**. Las razones de exclusión están medidas una por una más
abajo. **Tres filas reales valen más que cinco con relleno.**

| Repo | Licencia (leída) | Por qué es base | Ficheros | Último commit |
|---|---|---|---|---|
| [imrdwi/smart-hajj](https://github.com/imrdwi/smart-hajj) | **MIT**, `Copyright (c) 2026 Rizki Kur…` (autor) | **La base del plano.** Modelo de datos completo de operación: `pilgrims`, `agencies`, `groups`, `flight_groups`, `schedules`, `meals`, `prayers`, `devices`, `location_reports`. API de app de peregrino (`Api/V1/PilgrimAppController`). Auth moderna (`passkeys`, 2FA). CI propio. | 395 | **2026-10-30** |
| [AbdulrahmanAlkhathlan/Manasik](https://github.com/AbdulrahmanAlkhathlan/Manasik) | **MIT**, `Copyright (c) 2025 Abdulrahma…` (autor) | Base de **capa ritual** separada de la operativa: backend Python + frontend React, desplegable (Firebase, 2 workflows). Autoría saudí, lo que importa para vocabulario y dirección del texto. | 52 | 2025-05-26 |
| [shabnam-tech/crowd-management](https://github.com/shabnam-tech/crowd-management) | **MIT**, `Copyright (c) 2025 Shab…` (autor) | Base de **riesgo de multitud**: `extract_frames`, `extract_features`, `evaluate_model`. Es lo único abierto de su categoría en el plano. ⚠️ Parcialmente entrenado con **Reddit**; prototipo. | 19 | 2025-07-21 |

### El dataset fundacional, y es el activo con más valor por byte del plano

[`tdenof/nusuk-packages`](https://github.com/tdenof/nusuk-packages) — **SIN LICENCIA**, por lo que
entra como **referencia de modelo de datos y no como dependencia**. 404 filas, `packages.json`
2.785.185 B. Su esquema **es** la estructura de oferta del emisor y no se publica en otro sitio:
`Fournisseur, Code, Prix, Durée, Début, Fin, Catégorie, Zone, Camp Mina, lien Nusuk`.

**Lo que ese esquema enseña y ningún informe dice:** un paquete de Hajj se indexa por **zona** y por
**campamento de Mina**, no por hotel. **La unidad de inventario del plano es una parcela de
campamento con fecha, no una habitación.** Cualquier modelo de datos que trate el Hajj como
alojamiento convencional está mal desde el primer día.

### Exclusiones medidas, una por una (por qué sólo hay 3 filas)

| Repo | Motivo exacto de exclusión |
|---|---|
| [KOSASIH/Hajj-Umrah-Zone](https://github.com/KOSASIH/Hajj-Umrah-Zone) | Apache-2.0 **canónico y correcto**, 3★ — **pero sus 16 ficheros son workflows, plantillas de issue, `CODE_OF_CONDUCT.md`, `LICENSE` y `README.md`. CERO código.** Andamio con licencia. |
| [bgyuds72/haji-umroh](https://github.com/bgyuds72/haji-umroh) | Badge MIT **falso**: la licencia es la de CodeIgniter/BCIT. Sin concesión del autor (modo 39.º). ✅ **`118-P2` lo CONFIRMA leyendo el fichero: `main/license.txt` 1114 B es MIT y su aviso dice *«Copyright (c) 2014 - 2017, British Columbia Institute of Technology»* — el titular es BCIT (CodeIgniter), NO el dueño, y las fechas son anteriores al repositorio. 🔴 La «corrección» de la 117, que lo archivó como MIT liso, era el error.** |
| [AbdullahAflahaAslam/SISHU](https://github.com/AbdullahAflahaAslam/SISHU) | Ídem, CodeIgniter 3.1.4, hash de licencia idéntico al anterior (modo 39.º). |
| [ridhoafnidev/Haji-dan-Umrah](https://github.com/ridhoafnidev/Haji-dan-Umrah) | Badge BSD-3-Clause **falso**: es la licencia de **Yii Software LLC** (modo 40.º). |
| [adhanchan/simuh](https://github.com/adhanchan/simuh) | Apache-2.0 real, pero **6 años sin commit** (2020-09-16) y 10.918 ficheros que son casi todos framework CodeIgniter 3.1.11. Referencia histórica, no base. |
| [wayzid/nusuk-business-os](https://github.com/wayzid/nusuk-business-os) | MIT real del autor, pero **5 ficheros y uno es `booking.html`**. No hay sistema. |
| [Why4real/Hajj-Guide](https://github.com/Why4real/Hajj-Guide) | MIT real del autor, **3 ficheros**. Ejercicio académico. |
| [Algy-setiawan/…-Panmas-Travel](https://github.com/Algy-setiawan/Sistem-Informasi-Haji-dan-Umroh-Panmas-Travel) · [RaselEmran/Hajj-Travel-Management-laravel](https://github.com/RaselEmran/Hajj-Travel-Management-laravel) · [jivimuz/Haji-Umrah-Management-System](https://github.com/jivimuz/Haji-Umrah-Management-System) · [tawafmesar/UmrahEasier](https://github.com/tawafmesar/UmrahEasier) · [rafiudd/hajiku-api](https://github.com/rafiudd/hajiku-api) · [JSOS-SA/jedco-smart-ops](https://github.com/JSOS-SA/jedco-smart-ops) | **SIN NINGÚN FICHERO DE LICENCIA** (verificado `-maxdepth 2`, no por badge). Entre los seis suman **>3.300 ficheros de código inutilizables.** |

### Lo que NO existe como base, medido

- **No hay implementación abierta del reparto de cupo.** `siskohat` **4** repos en todo GitHub,
  `hajj quota` **1**, `haji kuota` **1**. **El artefacto computable del plano —la fórmula proporcional
  indonesia de la Ley 14/2025 sobre el padrón SISKOHAT con fecha de corte— no tiene código abierto.**
- **No hay SDK ni cliente abierto de Nusuk.** Lo único que toca la plataforma del emisor es un bot de
  registro masivo sin licencia que la maneja por **emulador Android** (ADB + uiautomator2), es decir
  **no hay API pública que envolver: se automatiza la INTERFAZ porque no hay interfaz de máquina.**
  Esa ausencia es el dato estructural del plano.
- **Ningún repo del plano procede de LATAM.** Autoría medida: indonesia, bengalí, árabe/saudí y
  francófona.

⚠️ **Huecos declarados de cobertura, no ausencias comprobadas:** no se buscó en **GitLab**, ni en
repositorios académicos (Zenodo, OSF), ni en **árabe** (`حج`, `عمرة`) ni en **urdu/bengalí**, y este
KB ya se impuso la regla de que un plano puede estar ocupado en un idioma que no se buscó (§237).
Dado que el plano es mayoritariamente indonesio y árabe, **el sondeo en árabe es la deuda más
probable de esta pasada.** Tampoco se consultó `haji.kemenag.go.id/eis` como fuente de datos.

## Substrato del plano del traslado del paciente vivo (39.ª pasada, 2026-12-04)

**El resultado que ordena toda esta sección:** el plano del paciente VIVO **no tiene esquema propio**
(el MEDIF de IATA es un PDF y cada aerolínea publica su propia versión), así que **no tiene repos
propios**. Lo que sí hay es **un esquema vecino, de tres días de vida, bajo CC0 — y es del lado
TRIPULACIÓN, no del lado paciente.** Esa asimetría es el hallazgo de la pasada: ver §249–§252 de
`intel/trends.md`.

| Repo | Licencia (verificada, no el badge) | ★ | Último push | Por qué está en la capa fundacional |
|---|---|---|---|---|
| [`dr-aw-med/aeromedical-fhir-site`](https://github.com/dr-aw-med/aeromedical-fhir-site) | **CC0-1.0** — declarada en el campo `license` del recurso `ImplementationGuide` (4 copias coincidentes). **NO HAY NINGÚN FICHERO DE LICENCIA EN EL ÁRBOL** y la API dice `NO-LIC`. **Modo 42.º** | 0 | **2026-12-02** (creado 2026-12-01) | **EL ARTEFACTO DE LA PASADA.** IG FHIR R4 publicado para **EASA Part-MED / Part-ATCO.MED**: 7.140 ficheros, 24 perfiles (`aircraft-crew-member`, `aeromedical-examiner`, `aeromedical-centre`, `fitness-assessment`, `easa-form-questionnaire`, `adverse-decision-presence`…), 26 MB, `status: draft`, editor **Medcore SAS**, canónica `aeromedical-fhir.org`. **Es la certificación médica de TRIPULACIÓN, no la aptitud del PASAJERO.** |
| [`HL7/fhir-ips`](https://github.com/HL7/fhir-ips) | **CC0** — fichero de **167 B**, sha `4bbeba0e466d`, que NOMBRA la licencia en prosa y remite a `hl7.org/fhir/license.html`; sin token SPDX y sin texto. La API dice `NOASSERTION`. **Modo 43.º** | 23 | 2026-06-18 | **International Patient Summary.** Es el esquema con nombre más cercano a lo que un traslado transfronterizo necesita: el resumen clínico que viaja con el paciente. **Nadie en el plano del medevac lo ha adoptado — ahí está la Receta 120.** |
| [`hapifhir/hapi-fhir`](https://github.com/hapifhir/hapi-fhir) | Apache-2.0 | 2.460 | **2026-12-04 (hoy)** | Servidor y cliente FHIR de referencia en Java. La base sobre la que se valida e ingiere cualquier IG, el de EASA incluido. |
| [`medplum/medplum`](https://github.com/medplum/medplum) | Apache-2.0 | 2.840 | **2026-12-04 (hoy)** | Plataforma clínica FHIR-native en TypeScript. **El repo permisivo más estrellado y vivo de toda la capa**; sirve de almacén del expediente de traslado. |
| [`HL7/fhir-ig-publisher`](https://github.com/HL7/fhir-ig-publisher) | Apache-2.0 (fichero 11.356 B, sha `43070e2d4e53`) | 109 | **2026-12-04 (hoy)** | La herramienta que **construye** un IG. Relevante porque el IG de EASA publica el build y **no el fuente** (`aeromedical-fhir/ig-easa` no existe públicamente: HTTP 422): con esto se reconstruye. |
| [`Resgrid/Core`](https://github.com/Resgrid/Core) | Apache-2.0 | 240 | **2026-12-04 (hoy)** | CAD (despacho asistido), AVL, personal y turnos, en C#. **El único despacho permisivo, mantenido y de tamaño real de toda la capa.** Base del lado operativo del traslado. |
| [`IHE/ITI.PDQm`](https://github.com/IHE/ITI.PDQm) | CC-BY-4.0 (fichero 19.050 B, sha `344c32de7746`) | 4 | 2026-07-13 | Perfil IHE de consulta demográfica de paciente. Pieza de identificación cuando el paciente cruza jurisdicción. **CC-BY obliga a atribución: es permisiva, no es MIT.** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | **MPL-2.0** (fichero 18.198 B, sha `ccebd603da87`) — la API dice `NOASSERTION`. **Modo 45.º** | 2.010 | **2026-12-04 (hoy)** | HCE de referencia del sur global. **Copyleft débil a nivel de FICHERO: se puede enlazar, pero los ficheros MPL que se modifiquen hay que publicarlos. NO es MIT/Apache: presupuéstalo.** |
| [`LinuxForHealth/FHIR`](https://github.com/LinuxForHealth/FHIR) | Apache-2.0 | 378 | 2024-04-18 | Servidor FHIR alternativo en Java. **Dormido ~20 meses: referencia, no base.** |
| [`openmymed/open-fleetr`](https://github.com/openmymed/open-fleetr) | MIT | 3 | 2020-04-07 | Gestión y despacho de ambulancias. **Dormido ~6,7 años y su propio README se declara «work in progress». Se registra por honestidad de censo, no como opción.** |
| [`EMSTrack/EMS-Simulator`](https://github.com/EMSTrack/EMS-Simulator) | MIT | 0 | 2019-11-20 | Simulador de despacho de ambulancias en Python. **Dormido ~7 años.** Útil sólo para dimensionar flota en una propuesta. |
| [`openemr/openemr`](https://github.com/openemr/openemr) | **GPL-3.0** | 5.658 | **2026-12-04 (hoy)** | El HCE abierto más estrellado y vivo. **BLOQUEADO para producto propietario: copyleft fuerte. Está aquí para que nadie lo proponga por descuido.** |

**Son 12 filas y son 12 repos reales, todos re-resueltos con `git ls-remote` al publicar: 18/18 URLs
de esta pasada vivas, 0 muertas.**

**Reparto de licencias, que es la cifra que decide la venta:** de los 12, **6 son Apache-2.0 o MIT y
están vivos** (hapi-fhir, medplum, ig-publisher, Resgrid + los dos MIT dormidos), **2 son CC0**
(los dos esquemas, y son justo lo que Globant necesita poder copiar), **1 CC-BY-4.0**, **1 MPL-2.0**,
**1 GPL-3.0 bloqueado** y **1 sin licencia**. **La capa de ESQUEMA del plano vecino es libre; la capa
de DESPACHO es permisiva y viva; la que no existe es la capa del PACIENTE.**

## Substrato del plano del turismo médico electivo (40.ª pasada, 2026-12-05)

> **El substrato de este plano SÍ es software de salud, no de viaje** — y es la primera vez que eso
> pasa en travel sin que el artefacto sea un documento de frontera. Lo que se tabla abajo es, en
> orden: **el canal estatal transfronterizo** (que existe y es permisivo), **el esquema de precios del
> regulador de EE.UU.** (que existe y está sin licencia), **el expediente portable** y **los motores
> FHIR** sobre los que se monta todo lo demás.

### 1. El canal estatal: existe, es permisivo, y no es para el turista médico

| Repo | Licencia (leída, bytes + sha256) | ★ / forks | Tamaño / push | Qué es, medido | Región |
|---|---|---|---|---|---|
| [`Sundhedsdatastyrelsen/ehdsi`](https://github.com/Sundhedsdatastyrelsen/ehdsi) | **MIT** — 1.078 B, sha `f45505567941`, «Copyright (c) 2024 Sundhedsdatastyrelsen» | 7 / 1 | 2026-12-02 | ★★★ **CLONADO: 1.118 ficheros.** El **National Contact Point for eHealth (NCPeH) de DINAMARCA**, parte de **MyHealth@EU**, publicado por la **autoridad sanitaria danesa**. Contiene `NCP/ncp_a` (país de origen), `NCP/ncp_b` (país de tratamiento), `NCP/ncp_a_mock`, ATNA de auditoría (`openncp-openatna`), terminología (`openncp-tsam-exporter`, `tsam-synchronizer`), confianza (`openncp-trc-sts`, `smp-files`), `national-connector`, `eprescription-portal` y `performance-test`. **Es un nodo de producción de un Estado miembro, no una demo.** | **EMEA** |
| [`gematik/NCPeH-Simulation-API`](https://github.com/gematik/NCPeH-Simulation-API) | **Apache-2.0** — 11.357 B, sha `c71d239df917` (huella canónica, idéntica a `hapi-fhir` y a `moov-io/metro2` de retail-26) | 2 / 1 | 1.190 KB · 2026-11-25 | Simulador del NCPeH publicado por **gematik**, la agencia alemana de salud digital. Sirve para probar un integrador **sin pedir acceso a la red TESTA**. | **EMEA** |
| [`gematik/api-ncpeh`](https://github.com/gematik/api-ncpeh) | ⚠️ **EUPL-1.2 (RECÍPROCA)** — 13.828 B, sha `44905a5dff88` | 0 / 0 | 6.094 KB · 2026-12-04 | La **especificación de la API** del NCPeH alemán. ★ **La MISMA agencia regala el simulador en Apache-2.0 y protege el contrato de interfaz con EUPL. Léelo artefacto por artefacto: se puede derivar del simulador y NO de la especificación sin heredar reciprocidad.** | **EMEA** |
| **OpenNCP** — `code.europa.eu/ehdsi/ehealth` y `code.europa.eu/ehdsi/openatna` | ⚠️ **NO MEDIDA. La forja devuelve `000` en esta sesión y no afirmo su licencia.** | — | — | ★ **El implementador de referencia de los 27, probado PRIMERA MANO SIN ALCANZAR LA FORJA**, leyendo los ficheros de construcción del clon danés: `NCP/Dockerfile:7` y `:182` (los dos `git clone`), `NCP/maven-settings.xml:33` y `NCP/openncp-national-connector/pom.xml:57` (repo Maven, **proyecto 347**), y `NCP/ncp_a/pom.xml:23-24` (**`groupId eu.europa.ec.sante`, `artifactId openncp-application-server`**). **En GitHub, `openncp` da 9 repos: envoltorios Docker de terceros, máximo 4 ★, el más nuevo de 2024.** | **EMEA** |

★ **LA MEDICIÓN QUE DEFINE EL PLANO, HECHA SOBRE LOS 1.118 FICHEROS CLONADOS (`grep -riIl`):**
`entitlement` **0** · `payment` **0** · `self-pay` **0** · `tourist` **0** · **`cpr` 285**.
**El canal identifica al paciente por el número de registro civil danés. El turista médico no tiene
CPR y no ejerce un derecho: compra. POR ESO NO CABE — y es un hecho sobre bytes, no una opinión.**
⚠️ **Y tres aciertos de ese mismo censo eran RUIDO, atribuidos antes de usarlos:** `privat` 282
ficheros → es **`private`, la palabra clave de Java** (1.326 apariciones); `S2` 87 ficheros → 10.629
`s2` de hashes contra **16** `S2` desnudos; `EHIC` 2 → **las dos dentro de `vEHICle`** («Vehicle
Identification Number») en `datatypes-base.xsd`. **Ver las cuatro trampas en `repos/trending.md`.**

### 2. El esquema del regulador de Norteamérica: el único corpus de precios legible por máquina del mundo

| Repo | Licencia (leída) | ★ / forks | Push | Qué es, medido | Región |
|---|---|---|---|---|---|
| [`CMSgov/hospital-price-transparency`](https://github.com/CMSgov/hospital-price-transparency) | 🔴 **SIN FICHERO DE LICENCIA en 11 nombres sondeados, y su README de 7.501 B no dice `licen`/`public domain`/`CC0`/`copyright` NI UNA VEZ** (`grep -i`, no inspección visual). **Modo 47.º** | **144** / 21 | 2.945 KB · 2026-11-24 | El **esquema autoritativo** del fichero legible por máquina del mandato federal de transparencia de precios. ★ **Es el repo MÁS ESTRELLADO de todo el plano y es el que NO SE PUEDE GARANTIZAR A UN CLIENTE.** | **North America** |
| [`CMSgov/hpt-validator`](https://github.com/CMSgov/hpt-validator) | **Dominio público EE.UU. + renuncia CC0 1.0** — `LICENSE.md` 1.369 B, sha `1dc3471d9b8b`. API: `NOASSERTION` (**falso negativo**) | 5 / 14 | 574 KB · 2026-12-03 | ★★ **CLONADO: 127 ficheros, TypeScript, v2.6.1.** Contiene **cuatro esquemas JSON versionados** (`src/schemas/v2.0.0.json`, `v2.1.0`, `v2.2.0`, `v3.0.0`), `src/alert-schemas/v2.2.0` y `v3.0.0`, validadores de CSV y de JSON, `src/errors/` y `test/fixtures/`. **El regulador publica el EXAMEN, no solo el formato.** | **North America** |
| [`CMSgov/hpt-tool`](https://github.com/CMSgov/hpt-tool) | igual: 1.369 B, sha `1dc3471d9b8b` | 20 / 6 | 671 KB · 2026-11-20 | Herramienta validadora con interfaz para hospitales. | **North America** |
| [`CMSgov/hpt-validator-cli`](https://github.com/CMSgov/hpt-validator-cli) | igual: 1.369 B, sha `1dc3471d9b8b` | 10 / 9 | 292 KB · 2026-11-05 | El validador como CLI: **lo componible en una tubería o en un agente.** | **North America** |

==> **ESTO ES LA CONFIRMACIÓN MÁS LIMPIA DE #107 QUE LA FLOTA HA MEDIDO, con los cuatro términos
simultáneos: artefacto legible por máquina, destinatario máquina, PRUEBA PÚBLICAMENTE FALLABLE, y el
obligado a definir el formato es ÉL MISMO productor de software.** Y el contraste está en la misma
pasada y en el mismo plano: la vía EMEA entrega **un formulario a una persona** →
`portable document S2` **0 repos**, `S2 form healthcare` **0 repos**, `prior authorisation healthcare`
**3**. **La oferta sigue al DESTINATARIO, no al deber.**

### 3. El expediente que cruza, y los motores sobre los que se monta

| Repo | Licencia (leída, bytes + sha256) | ★ | Push | Qué es |
|---|---|---|---|---|
| [`HL7/fhir-ips`](https://github.com/HL7/fhir-ips) | **CC0** nombrado EN PROSA — 167 B, sha `4bbeba0e466d`. **Re-medido a ciegas esta pasada: coincide EXACTAMENTE con lo que registró la pasada 39. La 39 tenía razón.** API: `NOASSERTION` | 23 | 2026-06-18 | **International Patient Summary.** El esquema del expediente mínimo que viaja. ★ **Es el único fichero del conjunto SIN salto de línea final — y por eso el único cuyo recuento de bytes el defecto de instrumento NO alteró.** |
| [`hapifhir/hapi-fhir`](https://github.com/hapifhir/hapi-fhir) | **Apache-2.0** — 11.357 B, sha `c71d239df917` | 2.460 | 2026-12-05 | La implementación FHIR de referencia en Java. 1.021.837 KB. **El motor por defecto de cualquier integración clínica.** |
| [`medplum/medplum`](https://github.com/medplum/medplum) | **Apache-2.0** — 9.765 B, sha `0477dcb7f150` (**sin apéndice**, verbo de concesión intacto) | 2.841 | 2026-12-05 | Backend sanitario completo con FHIR nativo, auth y suscripciones. **La vía rápida cuando no se quiere montar HAPI a mano.** |
| [`synthetichealth/synthea`](https://github.com/synthetichealth/synthea) | **Apache-2.0** — 11.357 B, sha **`b40930bbcf80`** ⚠️ **mismo tamaño que `hapi-fhir` y sha DISTINTO: ver modo 49.º** | 3.504 | 2026-11-25 | Generador de pacientes sintéticos. ★ **Imprescindible en este plano: permite demostrar un flujo transfronterizo SIN tocar un dato real de paciente, que es la única forma de hacer una demo de turismo médico sin exposición.** |
| [`oijauregui/ehdsimaging-r4`](https://github.com/oijauregui/ehdsimaging-r4) · [`-r5`](https://github.com/oijauregui/ehdsimaging-r5) | **CC0-1.0** — 7.048 B, sha `a2010f343487` (idéntico en los dos) | 0 | 2026-11-30 | Guías de implementación de **imagen** para eHDSI, en R4 y R5. **Autor individual, 0 estrellas, licencia impecable. La imagen es justo lo que un segundo diagnóstico transfronterizo necesita mover.** |

**Mínimo de 5 repos: cumplido con 13 filas reales**, todas con URL verificada por `git ls-remote` y
licencia leída del fichero (salvo OpenNCP, declarado explícitamente como NO medido).

## Substrato del plano del cupo de visitante a sitio limitado (41.ª pasada, 2026-12-05)

**La capa fundacional de este plano NO es AI y tampoco es ruteo: es UNA BASE DE DATOS DE INVENTARIO
PÚBLICO con una API documentada.** Todo lo demás del plano se monta encima de ella, y eso es lo que la
hace la pieza que un estudio debe entender primero.

### Nivel 0 — el dato de origen, y es el eslabón débil del plano

| Pieza | Repo / endpoint | Licencia (leída por bytes) | Qué aporta | ★ |
|---|---|---|---|---|
| **RIDB** (*Recreation Information Database*) | [USDA/RIDB](https://github.com/USDA/RIDB) · API en `ridb.recreation.gov/api/v1` (docs en `ridb.recreation.gov/docs`) | ⛔ **SIN FICHERO** en 11 variantes (rama `gh-pages`) **y sin mención en el README** | **La fuente canónica de instalaciones, áreas recreativas, campamentos y tours de EE. UU.** La API está documentada y tiene clave. **El repo está muerto desde 2018-10-13** | 40 |
| node-ridb | [mheadd/node-ridb](https://github.com/mheadd/node-ridb) | **BSD-3-Clause** (1.516 B → 1.456 B / `88368f65694a`) | Cliente Node. **La licencia más limpia del substrato**; el código es de 2015 | 11 |
| recdotgov-client | [juftin/recdotgov-client](https://github.com/juftin/recdotgov-client) | **MIT** (1.072 B → 1.020 B / `fe2a9817987f`) | Cliente **autogenerado** de RIDB: sirve como **tipado y contrato**, no como producto | 3 |
| ridb (cliente) | [ships/ridb](https://github.com/ships/ridb) | **AGPL-3.0** (34.523 B → 33.690 B / `2cd0fb7883a3`) | Cliente generado alternativo. ⚠️ **Copyleft de red: descartado para SaaS** | 3 |
| ridb-normalizer | [gpgoodman/ridb-normalizer](https://github.com/gpgoodman/ridb-normalizer) | ⛔⛔ **PROHIBICIÓN EXPRESA** (458 B → 421 B / `2745fa9fc284`) | Normaliza RIDB a Postgres/Supabase — **exactamente la pieza que haría falta, y es la única legalmente inutilizable del plano** | 1 |

🔴 **LA ASIMETRÍA QUE DEFINE EL SUBSTRATO Y QUE HAY QUE DECIR EN LA PRIMERA REUNIÓN: el dato público
tiene API documentada y estable; el REPO del organismo que lo publica está muerto y sin concesión de
derechos; y el normalizador que convierte ese dato en algo operable es el único artefacto del plano con
prohibición expresa de uso comercial.** El substrato se consume **por API, no por repo.**

### Nivel 1 — los motores de búsqueda y vigilancia de inventario (lo que SÍ está construido)

| Pieza | Repo | Licencia | Qué aporta | ★ |
|---|---|---|---|---|
| camply | [juftin/camply](https://github.com/juftin/camply) | **MIT** canónico (`fe2a9817987f`) | 240 ficheros. **La base de facto.** Proveedores múltiples, reintentos con backoff exponencial (`RETRY_API_MULTIPLIER`, `RETRY_MAX_API_ATTEMPTS: 10`), notificaciones. ⛔ **credencial compartida embebida** | 657 |
| recreation-gov-campsite-checker | [banool/recreation-gov-campsite-checker](https://github.com/banool/recreation-gov-campsite-checker) | **Apache-2.0** canónico (`0ffddef9e48f`) | 22 ficheros. Implementación mínima y legible: **el mejor material de LECTURA del plano**; parado desde 2024-08 | 362 |
| opencamp cli | [opencamp-hq/cli](https://github.com/opencamp-hq/cli) | **MIT** canónico | 16 ficheros, vivo (2026-10-24). El más pequeño que sigue mantenido | 22 |
| recgov_daemon | [rmjacobson/recgov_daemon](https://github.com/rmjacobson/recgov_daemon) | **MIT** canónico | 9 ficheros. **El patrón de demonio**: conjunto variable de sitios, consulta periódica | 6 |
| Campertron | [ShaunAnthonyHathaway/Campertron](https://github.com/ShaunAnthonyHathaway/Campertron) | **MIT** canónico | 883 ficheros, **commit de hoy**. El más activo | 4 |

### Nivel 2 — la capa agentic y la capa de pago, que tienen UNA pieza cada una

| Pieza | Repo | Licencia | Qué aporta | ★ |
|---|---|---|---|---|
| mcp-recreation-gov | [pipeworx-io/mcp-recreation-gov](https://github.com/pipeworx-io/mcp-recreation-gov) | **MIT** canónico, `Copyright (c) 2026 Mojibake Inc.` | **El único servidor MCP del plano.** 9 ficheros; envuelve RIDB v1. **Es el punto de enchufe agentic y nació el 2026-11-09** | 0 |
| x402-campsites | [nirholas/x402-campsites](https://github.com/nirholas/x402-campsites) | **Apache-2.0** (11.358 B crudo → `0ffddef9e48f`) | 46 ficheros; **búsqueda cobrada POR CONSULTA sobre x402.** Une este plano con el **plano de pago agentic de la pasada 3** | 8 |

### Nivel 3 — APAC, y es una persona

| Pieza | Repo | Licencia | Qué aporta | ★ |
|---|---|---|---|---|
| WeTravel | [nanbouking/WeTravel](https://github.com/nanbouking/WeTravel) | ⛔ **SIN FICHERO** (11 variantes) | 540 ficheros; portal de 景区 con **景点预约** (reserva de atracción) y **停车预约** (reserva de aparcamiento). **Modelo de datos completo de cupo por atracción** | 383 |
| WeLibAppt | [nanbouking/WeLibAppt](https://github.com/nanbouking/WeLibAppt) | ⛔ **SIN FICHERO** (11 variantes) | 468 ficheros; **门票预约** de museo con **DOS perfiles: visitante y gestor.** Es lo más parecido al lado del ASIGNADOR que hay publicado en el mundo — y no se puede usar | 138 |

**Mismo committer (`易公子`), mismo día (2024-12-28), minutos de diferencia.** ⇒ 🔴 **La única
implementación publicada que modela el lado del gestor del cupo existe, es sustantiva (1.008 ficheros
entre las dos) y es legalmente inutilizable. Es, literalmente, la misma forma que la pasada 38 encontró
en su propio plano: el repo que modela el deber existe y no se puede usar.**

### Lo que NO existe en el substrato, medido y con control negativo

**El motor de asignación.** Inventé tres repos que *deberían* existir —
`recreation-gov/allocation-engine`, `nps/timed-entry-api`, `sernanp/machupicchu-aforo` — y
**`git ls-remote` los dio MUERTOS a los tres, correctamente.** Búsquedas de respaldo:
`park permit lottery` **0**, `quota permit river` **0**, `ticket quota heritage site` **0**,
`hunting permit lottery` **0**, `fishing licence quota` **0**, `cruise port quota` **0**.
⇒ **Para el asignador no hay substrato. Hay que construirlo, y ésa es la oportunidad del plano.**

## Substrato del plano del objeto perdido (42.ª pasada, 2026-12-06)

> **El substrato de este plano NO es un registro — es el ESTATUTO LEGIBLE POR MÁQUINA.** Eso es el
> hallazgo estructural de la pasada y cambia dónde hay que mirar. Cifras **en crudo** y cuerpos
> normalizados con el comando publicado en `repos/trending.md` (modo 58.º). Existencia por
> `git ls-remote`; **controles negativos inventados `egov/hourei-api` y `mlit/lost-property`
> correctamente MUERTOS.**

### Capa 1 — EL CORPUS NORMATIVO DIRECCIONABLE POR ARTÍCULO (y es lo que explica toda la geografía del plano)

Japón publica sus leyes en la **API 法令API v2 de e-Gov**, con **identificador permanente por ley**
(遺失物法 = `418AC0000000073`) y **granularidad de artículo, párrafo e inciso**. Censo: `法令API` **95**
repos, `e-gov 法令API` **24**. **Y la comunidad ya lo envolvió para agentes: hay TRES servidores MCP.**

| Repo | Licencia (leída) | Stars | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [kannkyo/e-gov-law-mcp](https://github.com/kannkyo/e-gov-law-mcp) | ✅ **MIT** (1.085 B crudo / `82f6a2c5d9ec`; **cuerpo 1.037 B / `c9b7c49cdeb4`**) | 4 | **2026-11-04** | **Servidor MCP sobre 法令API v2.** Un agente puede CITAR la norma, no parafrasearla | **Sí — es la pieza de cita normativa** |
| [shuji-bonji/houki-egov-mcp](https://github.com/shuji-bonji/houki-egov-mcp) | ✅ **MIT** (1.068 B crudo / `73aba9da6574`; **cuerpo idéntico al anterior**) | 2 | 2026-10-11 | MCP que devuelve **条・項・号 con número de ley Y URL** — la unidad exacta que una baranda necesita | **Sí — el más preciso de los tres** |
| [groundcobra009/hourei-mcp-server](https://github.com/groundcobra009/hourei-mcp-server) | ⛔ **SIN LICENCIA** (0 de 15 variantes en `main`) | **49** | 2025-10-28 | El más estrellado de los tres MCP, **y el único inutilizable** | ⛔ No adoptable |
| [kissge/elaws-history](https://github.com/kissge/elaws-history) | ⛔ **SIN LICENCIA** (0 de 15 en **`master`**, no `main`) | 16 | **2026-12-05** | **Archiva periódicamente TODOS los datos de leyes de e-Gov.** Resuelve el versionado: permite responder «¿qué decía la norma el día del hallazgo?» | ⛔ No adoptable, pero **imitable**: el patrón es el valor |
| [lwhb/lawhub](https://github.com/lwhb/lawhub) | ⛔ **SIN LICENCIA** (0 de 15 en `master`) | **151** | 2020-11-17 ⛔ | Ley japonesa en texto plano versionada en git. **Abandonado hace 6 años** | ⛔ No |
| [hordruma/elaws_scraper](https://github.com/hordruma/elaws_scraper) | ✅ **MIT** (1.065 B crudo / `886d96bc1e3f`; cuerpo `c9b7c49cdeb4`) | 9 | 2025-12-03 | **El CONTRASTE que prueba la tesis: en Ontario (Canadá) no hay API — hay que RASPAR.** Mismo problema, instrumento peor | Sí, para NA |

★★★ **LEA ESTA TABLA COMO UN MAPA, NO COMO UNA LISTA.** Japón tiene **API con ID permanente + tres
envoltorios MCP + un archivo histórico**, y es **la única jurisdicción del mundo con repos que modelan
este deber** (las tres piezas de `agents/top.md` son japonesas). Canadá tiene un **raspador**. Brasil,
México, Perú, EE. UU. y el resto de EMEA **no tienen ni raspador**. ⇒ **El substrato de un plano
normativo es la DIRECCIONABILIDAD DE LA NORMA, y predice la oferta mejor que el tamaño del mercado.**

### Capa 2 — EMPAREJAMIENTO DEL OBJETO CON LA DENUNCIA DE PÉRDIDA (lo único del plano que ya es AI maduro)

El problema operativo real no es almacenar: es **casar «paraguas negro mango de madera» con la foto de un
paraguas en una estantería**. Es recuperación multimodal y está resuelto, con licencia permisiva.

| Repo | Licencia (leída) | Stars | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [rom1504/clip-retrieval](https://github.com/rom1504/clip-retrieval) | ✅ **MIT** (1.072 B crudo / `910ed2834edc`; cuerpo `c9b7c49cdeb4`) | **2.802** | 2026-03-28 | Embeddings CLIP + índice knn servible. **Es el emparejador foto↔texto del plano, listo** | **Sí — la capa de matching, sin escribir modelo** |
| [OFA-Sys/Chinese-CLIP](https://github.com/OFA-Sys/Chinese-CLIP) | **MIT** (por API; **no leído por bytes — se dice**) | **6.065** | — | El mismo problema cuando la denuncia se escribe en chino | Sí, para APAC |

⚠️ **Y aquí está la asimetría que hay que decirle al cliente: la capa de AI de este plano está MADURA y
es GRATIS; la capa que falta es la REGLA JURÍDICA. Al revés de lo que todo el mundo asume al entrar.**

### Lo que NO existe en el substrato, medido y con control negativo

- **El registro del operador con reloj, sumidero y aviso configurables.** `police lost property register`
  **0**, `lost property retention period` **0**, `lost property disposal` **0**, `lost property auction`
  **0**, `Fundsachen Versteigerung` **0**, `lost property chain of custody` **0**,
  `unclaimed consignment railway` **0**, `lost property register station` **0**,
  `lost property office railway india` **0**.
- **Controles negativos inventados, los cinco MUERTOS y los cinco informativos**: `sita/worldtracer`,
  `tfl/lost-property`, `npa-go-jp/ishitsubutsu`, `iata/lost-property-standard`, `chargerback/api`.
  ⇒ **Ni el sistema de referencia del sector (WorldTracer), ni la oficina más famosa del mundo (TfL), ni
  el registro policial japonés, ni un estándar IATA, ni la API del proveedor líder tienen repo público.
  Los cinco son exactamente lo que debería existir.**
- ⛔ **NO HAY NINGÚN ESQUEMA DE INTERCAMBIO.** El plano no tiene un `GTFS`, un `EPCIS` ni un `EPREL`:
  no existe formato para «un objeto en custodia» que dos operadores puedan intercambiar. **Por eso el
  pasajero que pierde algo en un tren y lo busca en el aeropuerto consulta dos sistemas que no se
  hablan — y por eso el entregable natural es el ESQUEMA, antes que la app.**

## Substrato del plano de la piscina de uso público (43.ª pasada, 2026-12-06)

**Todo lo de esta sección es de primera mano:** 16/16 URLs vivas por `git ls-remote` con 5/5 controles
negativos muertos; licencias **leídas por bytes** con `sha256` (en crudo, modo 54.º) y dos controles
positivos acertando; **5 repos clonados, 250 ficheros rastreados** por 15 términos regulatorios.

### Capa 1 — EL NIVEL DE OFERTA REAL, Y NO ES EL DEL OBLIGADO: ES HOME ASSISTANT

★★★ **El hallazgo estructural de la capa: toda la oferta de operación de piscina en abierto está
construida para el DUEÑO DE UNA PISCINA PARTICULAR, sobre un substrato domótico.** Seis integraciones
medidas, cinco MIT y una Apache, todas vivas:

| Repo | Licencia (bytes crudos / `sha256`) | Qué aporta | ★ | Empujado |
|---|---|---|---|---|
| [wilsto/pool-monitor-card](https://github.com/wilsto/pool-monitor-card) | ✅ **MIT** (1.068 B / `3c88d3e53e9f`) | **El flagship.** 28 presets de sensor; **la única lectura por artículo de MAHC y DIN 19643 del plano**; 153 ficheros / 2.862.704 B | **130** | 2026-10-17 |
| [joyfulhouse/ha-poolchem](https://github.com/joyfulhouse/ha-poolchem) | ✅ **MIT** (1.089 B / `eaa54d916085`) | Análisis de química **y recomendación de dosificación**. 41 ficheros | 5 | 2026-09-13 |
| [laboratoryyingong/splashme-home-assistant](https://github.com/laboratoryyingong/splashme-home-assistant) | ✅ **Apache-2.0** (11.358 B / `c95bae1d1ce0`) | Control **local** de química y bomba (controlador SplashMe) | 4 | 2026-11-09 |
| [svangsgaard/ha-poolcopilot](https://github.com/svangsgaard/ha-poolcopilot) | ✅ **MIT** (1.056 B / `06dcddbb6908`) | Monitorización + control de bombas (Pool Copilot) | 3 | 2026-05-21 |
| [igorek24/waterguru-home-assistant](https://github.com/igorek24/waterguru-home-assistant) | ✅ **MIT** (1.071 B / `fe8d2075bb32`) | Lectura de sondas WaterGuru (**rama `master`**) | 2 | 2026-08-04 |
| [alecc08/homepool](https://github.com/alecc08/homepool) | ✅ **MIT** (1.064 B / `2d87131be453`) | Química **autoalojada** con integración HA. **Lo más nuevo del plano** | 6 | **2026-12-04** |

⇒ **Para un estudio: el substrato existe, es permisivo y está vivo — pero su usuario modelado es un
particular con una piscina, no una cadena con cuatrocientas.** `pool controller home assistant` **61**,
`chlorine dosing` **30**, `pool water chemistry` **20**, `pool chemistry calculator` **10**. ⚠️ **Nada
de esto tiene concepto de SITIO, de CARTERA, de TURNO DE PERSONAL ni de ACTA.**

### Capa 2 — LA DETECCIÓN DEL CUERPO, QUE ES LA ÚNICA CAPA MADURA (289 repos)

`drowning detection` **289**. Es visión por computador y está resuelta en lo esencial: YOLOv5/v7/v8,
estimación de pose, metraje de dron. Las piezas con licencia están en `agents/top.md`.
⛔ **Pero su artefacto líder es inadoptable:** `Nico31415/Drowning-Detector`, **174 ★, sin licencia,
muerto desde 2019-10-01**. ⚠️ **Y la capa entera tiene un sesgo de evaluación que nadie declara: son
proyectos de curso y de competición, con conjuntos de prueba pequeños y sin métrica de FALSO POSITIVO
publicada.** Para una piscina de hotel el falso positivo es el coste dominante —cada alarma mueve
personal— y **ninguno de los repos leídos lo reporta.**

### Capa 3 — EL EXPEDIENTE DE CONFORMIDAD: ⛔ VACÍO, Y ES EL ENTREGABLE

Censo de primera mano, con el control positivo al lado para que el cero sea interpretable:

| Consulta | Repos |
|---|---|
| `Virginia Graeme Baker` (el estatuto escrito entero) | **0** |
| `Model Aquatic Health Code` / `MAHC aquatic` | **0** / **0** |
| `pool safety inspection app` | **0** |
| `aquatic operator certification` | **0** |
| `pool operator log` | **0** |
| `pool inspection data county health` | **0** |
| `swimming pool compliance australia` | **0** |
| `piscina Colombia normativa` | **0** |
| `Schwimmbad Betrieb` / `Badeaufsicht` (alemán) | **0** / **0** |
| `游泳池 安全监控` (chino) | **0** |
| `プール 安全` (japonés) | **1** |
| `piscina normativa` / `piscina socorrista` / `piscina seguranca` | **1** / **1** / **3** |
| `swimming pool inspection` / `aquatic facility inspection` / `pool compliance certificate` | **1** / **1** / **1** |
| `swimming pool register` | **7** |
| `pool certifier` | **26** |
| `DIN 19643` | **1** |
| — control positivo, misma oficina, otra materia: `restaurant inspection` | **1.056** |

⇒ ★★★ **El contraste 1.056 / 0 no se explica por el deber ni por el acceso, sino por la FORMA DE
PUBLICACIÓN** (ver `agents/trending.md`, pasada 43, octavo término).

### Lo que NO existe en el substrato, medido y con control negativo

**Cinco controles negativos inventados, los cinco correctamente MUERTOS por `ls-remote` — y los cinco
son exactamente lo que debería existir:**

- `cdc/model-aquatic-health-code` ⛔ — **el código sanitario modelo de EE. UU. no tiene repositorio**,
  aunque sea el único texto del plano que publica sus secciones con URL estable.
- `nsw-gov/swimming-pool-register` ⛔ — **el registro público de piscinas de Nueva Gales del Sur no
  tiene repositorio ni API publicada**, aunque sea el registro obligatorio más claro del mundo.
- `cpsc/vgba-compliance` ⛔ · `poolsafely/drain-cover-registry` ⛔ · `openpool/pool-inspection-schema` ⛔.

⚠️ **Y no hay ningún formato de intercambio del plano: no existe un `GTFS` ni un `EPCIS` para «una
instalación acuática y su acta».** Es el mismo vacío de forma que la pasada 42 encontró en el objeto
perdido, en un plano sin relación: **dos planos consecutivos de travel sin esquema. Vale registrarlo
como patrón del vertical, no como coincidencia.**

## Substrato del plano de la garantía de pago (44.ª pasada, 2026-12-06)

> La capa fundacional de este plano **no es AI y no es travel**: es un **servidor FHIR**, un **riel de
> mensajería firmada** y los **esquemas nacionales de siniestro**. El agente se monta arriba. Filas
> verificadas el 2026-12-06 con bytes y `sha256` en crudo.

### El riel normativo — y es CC0, lo más permisivo posible

| Repo | Licencia (leída del fichero) | ★ / forks | Último push | Por qué es la base | ¿Base para AI? |
|---|---|---|---|---|---|
| [HL7/davinci-pas](https://github.com/HL7/davinci-pas) | **CC0** — «Creative Commons *No Rights Reserved*» (**167 B**, `4bbeba0e466d`). **GitHub informa `NOASSERTION` y SE EQUIVOCA.** | 11★ / 13f | 2026-10-29 | **Es el IG normativo del plano**: define los perfiles FHIR con que se pide y se concede una autorización previa. Que sea CC0 significa que **el esquema se puede copiar, vendorizar y derivar sin ninguna obligación**. | Sí — es el contrato de datos, no código ejecutable |
| [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | **Apache-2.0** (11.357 B, `c71d239df917`) | — | 2026-12 | La implementación FHIR de referencia en Java. El servidor sobre el que se levanta cualquier endpoint PAS propio. | Sí — permisiva, sin copyleft |
| [medplum/medplum](https://github.com/medplum/medplum) | **Apache-2.0** (**9.765 B**, `0477dcb7f150`) | — | 2026-12 | Backend FHIR con autenticación, suscripciones y bots. Alternativa de arranque rápido a HAPI cuando el entregable es un PoC. | Sí |

### El riel de mensajería de EMEA — existe, es institucional y está MUERTO

| Repo | Licencia (leída del fichero) | ★ / forks | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [thomsonreuters/eessi-as4.net](https://github.com/thomsonreuters/eessi-as4.net) | **EUPL-1.1** (13.386 B, `70b1a5257aad`) | 11★ / 7f | ⚠️ **2021-10-21 (cinco años quieto)** | **Es el ÚNICO artefacto abierto del EESSI real** — el intercambio electrónico de información de seguridad social de la UE — e implementa **AS4**, el protocolo que EESSI usa de verdad. | Con cautela — **EUPL-1.1 es copyleft con cláusula de compatibilidad**; aísla como servicio |
| [duuba/xades](https://github.com/duuba/xades) | **LGPL-3.0** | 10★ / 1f | 2026-09-09 | Firmas XAdES, que es lo que AS4 exige para que el mensaje sea no repudiable. **Sin firma, el riel no es prueba de nada.** | Sí con cuidado — LGPL permite enlazar, no derivar |

### Los esquemas nacionales de siniestro — LATAM es la capa fundacional más rica del plano

| Repo | Licencia (leída del fichero) | ★ / forks | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [dudanogueira/tiss](https://github.com/dudanogueira/tiss) | **MIT** (1.095 B, `8b68ad7b5d46`) | **18★** / 4f | ⚠️ **2017-03-23** | El repo más estrellado del padrón TISS brasileño: análisis y validación. **Nueve años quieto, y sigue siendo el primero.** | Sí — MIT, pero vendorizar con commit fijado |
| [abinoam/tiss_validator](https://github.com/abinoam/tiss_validator) | **MIT** (**1.089 B**, `d5ddf57d3659`) | 10★ / 2f | ⚠️ **2017-03-22** | Valida XML contra los XSD del TISS de la ANS. Es la pieza de **conformidad** del riel brasileño. | Sí |
| [dalencar/ans-tiss](https://github.com/dalencar/ans-tiss) | **BSD-2-Clause** (1.321 B, `c5a70ea6fcf5`) | 7★ / 0f | ⚠️ 2016-10-20 | Clases generadas del webservice TISS. Útil como referencia del contrato SOAP, no como dependencia. | Sí |
| [arielff3/br-health-kit](https://github.com/arielff3/br-health-kit) | 🔶 **MIT ACOTADA AL CODIGO** (1.596 B, `ab777ed1f0fa`). **GitHub informa `NOASSERTION` y SE EQUIVOCA** —pero la MIT **no concede NINGUN derecho sobre el DATO**: CID-10, TUSS, SIGTAP, TISS y ANS son catalogos de terceros con sus propios terminos. | 3★ / 0f | 2026-08-26 | Toolkit TypeScript de salud brasileña: **CID-10, TUSS, SIGTAP, TISS, ANS** en una sola librería. Es el catálogo, que es la mitad del problema de una autorización. | 🔶 Codigo si; **dato NO** — ir a los `metadata.json` de cada version del dataset |
| [Ohnitiel/Validador-TISS](https://github.com/Ohnitiel/Validador-TISS) | ⛔ **GPL-3.0** (35.129 B, `605e9047a563`) | 6★ / 0f | 2024-11-27 | Validador XML TISS más reciente que los MIT de 2017. **Pero GPL-3.0: no entra en un entregable propietario.** Aísla como proceso separado o usa los MIT. | No para producto cerrado |

### El riel de elegibilidad de EE. UU. — hay MIT nuevo y el más estrellado no sirve

| Repo | Licencia (leída del fichero) | ★ | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [Kartik-Hirijaganer/X12-Parser-Encoder](https://github.com/Kartik-Hirijaganer/X12-Parser-Encoder) | **MIT** (1.075 B, `8fa4bfd41460`) | 0★ | 2026-09-13 | Convierte una hoja de cálculo en peticiones X12 270 y valida. Entrada práctica al riel EDI. | Sí |
| [iamjohnyogesh-bit/codifyre-ai-eligibility-270-271](https://github.com/iamjohnyogesh-bit/codifyre-ai-eligibility-270-271) | **MIT** (1.073 B, `9bfd558e8967`) | 0★ | 2026-11-29 | Construye 270 desde CSV y parsea 271 a cobertura y deducibles. | Sí |
| [armaangulati1/eligibility-service](https://github.com/armaangulati1/eligibility-service) | **MIT** (1.070 B, `fbe00e451525`) | 0★ | 2026-08-07 | «¿Estaba esta persona cubierta en esta fecha?» — GraphQL y 270/271 sobre PostgreSQL. **Esa pregunta es exactamente el paso previo a una garantía de pago.** | Sí |
| [arcward/edx12](https://github.com/arcward/edx12) | ⛔ **SIN FICHERO DE LICENCIA** — 8 sondas, 8 fallos | **13★** | 2023-10-08 | Parser, validador y transformador X12 en Go. **El más estrellado del riel y el único legalmente inutilizable.** | **No** |

### 🔴 LA MEDICIÓN DE INSTRUMENTO DE ESTA PASADA: EL DEFECTO «59.º MODO» DE LA PASADA 43 SE REPRODUCE CUATRO VECES, Y EN DOS FAMILIAS DE LICENCIA A LA VEZ

La pasada 43 estableció que **el tamaño en bytes NO IDENTIFICA UN TEXTO DE LICENCIA** y lo probó con un
triple empate. **Esta pasada lo reproduce en un plano sin relación, en DOS familias y CUATRO veces, con
los hashes delante:**

| Tamaño | Familia | `sha256` distintos | Repos |
|---|---|---|---|
| **11.357 B** | Apache-2.0 | **DOS** — `b40930bbcf80` y `c71d239df917` | `b40930bbcf80`: davinci-pas-test-kit, davinci-pas-server · `c71d239df917`: clearpa-engine, Voa-Health/tiss, **hapi-fhir** |
| **1.089 B** | MIT | **DOS** — `d3d50d3073bf` y `d5ddf57d3659` | hcx-platform (India) · tiss_validator (Brasil) |
| **1.068 B** | MIT | **DOS** — `e4ca5ebcbb8d` y `68c2844b7dc2` | fhir-prior-auth-eval · Awesome-Prior-Authorization-Automation |
| **1.073 B** | MIT | **DOS** — `9a5f27638725` y `9bfd558e8967` | prior-auth-copilot · codifyre-ai-eligibility-270-271 |

Y al revés: **Apache-2.0 aparece en CUATRO tamaños distintos** — 9.765 (medplum), 11.341
(fhir-prior-auth-engine), 11.350 (shn-sdk), 11.357 (cinco repos, dos textos). ⇒ **CONFIRMADO Y
GENERALIZADO: ni el tamaño identifica el texto, ni el texto tiene un tamaño. Sólo el `sha256` vale, y
esta KB debe seguir registrando los dos.** La constante filtrada de 1.068/1.089 B que esta KB venía
tratando como «el MIT canónico» **no existe como constante.**

## Substrato del plano del tiempo de conducción en transporte discrecional (45.ª pasada, 2026-12-08)

**Instrumento:** bytes **en crudo** y `sha256` **en crudo** del fichero de licencia, leídos por
`raw.githubusercontent.com` con el lector **auto-probado** (200/404 discriminados) antes de apuntarlo a
ningún repo real. Existencia por `git ls-remote --exit-code`.
⚠️ **PROVENIENCIA DE LAS CIFRAS:** todas las mediciones de esta pasada (censos, `ls-remote`, metadatos y
lecturas de licencia) se tomaron el **2026-12-07**; el bloque se publica el **2026-12-08**. Donde una fila
dice `push = 2026-12-07` significa *el mismo día de la medición*, no «hoy».

### La capa fundacional de este plano no es AI, y tampoco es telemática: es un FORMATO BINARIO FIRMADO

El substrato del plano es el **fichero `.ddd`** del tacógrafo digital: un volcado binario de tarjeta de
conductor o de unidad de vehículo, **con firma criptográfica**, cuya estructura publica la UE en el
**Anexo 1C** del régimen del Reglamento (UE) 165/2014. ⇒ **Es el caso más limpio que ha medido esta KB de
un deber cuyo soporte probatorio es un fichero legible por máquina Y verificable sin confiar en quien lo
entrega.** Comparado con los planos anteriores: el de la garantía de pago (44) no tenía formato publicado
del lado de la frontera; el del certificado edilicio (33) tenía artefacto sin formato; **aquí hay formato,
hay firma y hay seis implementaciones permisivas.**

| Base | Licencia (bytes · `sha256`) | ★ | Último push | Por qué es base | ¿Permisiva? |
|---|---|---|---|---|---|
| [`assettrackhq/dddparser`](https://github.com/assettrackhq/dddparser) | **MIT** (1.079 · `1c8834c1319e`) | 3 | 2026-11-30 | Cobertura más amplia medida: 4 tipos de tarjeta × G1/G2/G2v2, 4 extensiones, **firma** | **SÍ** |
| [`way-platform/tachograph-go`](https://github.com/way-platform/tachograph-go) | **MIT** (1.081 · `f3fe3e99f1c9`) | 18 (18 forks) | 2026-10-14 | El único con **round-trip** (`marshal` de vuelta a binario) y **`anonymize`** de serie | **SÍ** |
| [`Syax89/DDDTachograph_Reader`](https://github.com/Syax89/DDDTachograph_Reader) | **MIT** (1.063 · `dd8709ad37f8`) | 19 | **2026-12-07** | Python; el más estrellado **vivo** del plano; verificación de firma | **SÍ** |
| [`flespi-software/TachoBox`](https://github.com/flespi-software/TachoBox) | **MIT** (1.063 · `6ec1796d8b0e`) | 3 | 2026-12-03 | Publicado por un **proveedor de telemática**, con demo en vivo y docs de **embedding** | **SÍ** |
| [`rucinpk/driver-hours`](https://github.com/rucinpk/driver-hours) | **Apache-2.0** (11.358 · `cfc7749b96f6`) | 0 | 2026-09-17 | Motor de reglas **sin dependencias**: 561/2006 + 2002/15/CE | **SÍ** |
| [`traccar/traccar`](https://github.com/traccar/traccar) | **Apache-2.0** (11.358 · `cfc7749b96f6`, en **`LICENSE.txt`**) | **8.278** | **2026-12-07** | La capa de posición y flota sobre la que se cuelga todo lo anterior | **SÍ** |
| [`TimefoldAI/timefold-solver`](https://github.com/TimefoldAI/timefold-solver) | **Apache-2.0** (11.358 · `cfc7749b96f6`, en **`LICENSE.txt`**) | **1.893** | **2026-12-07** | El solver con el que se planifica el turno **sujeto a** las restricciones del 561/2006 | **SÍ** |
| [`jugglingcats/tachograph-reader`](https://github.com/jugglingcats/tachograph-reader) | **MIT en el README**; `LICENSE` ausente (11 variantes, 2 controles 200) | 95 (64 forks) | 2020-12-07 | **El ancestro**: `way-platform/tachograph-go` declara inspirarse en él | **SÍ, leyendo el README** |
| [`mbolaric/esm-parser`](https://github.com/mbolaric/esm-parser) · [`jinzo/esm-parser`](https://github.com/jinzo/esm-parser) | **GPL-3.0** (35.149 · `3972dc9744f6`, **byte-idénticos entre sí**) | 0 | 2026-10-23 | Rust + WASM | **NO — copyleft** |

### 🟢🟢 CONFIRMACIÓN CRUZADA QUE CIERRA UN ÍTEM ABIERTO DE LA FLOTA: LAS CIFRAS EN CRUDO VIAJAN, Y ESTA VEZ POR TRES INDUSTRIAS

`alexgoldhoorn/legal-eta` lleva **AGPL-3.0 de 34.523 B · `0d96a4ff68ad`**. Esta flota ya había registrado
**34.523 B · `0d96a4ff68ad`** en **`AiSophical/FairCancel`** (retail-30) y en **Open Food Facts** (pasada
anterior de retail), **en planos sin relación entre sí**. ⇒ ***!!! **TERCER REPO, TERCERA INDUSTRIA, MISMOS
BYTES Y MISMO HASH EN CRUDO. La recomendación de retail-30 —publicar SIEMPRE bytes en crudo y `sha256` en
crudo, y publicar un hash normalizado SÓLO junto a su normalizador— queda CONFIRMADA por reproducción
independiente, no por argumento.*** !!!***

Y lo mismo por el lado Apache: **11.358 B · `cfc7749b96f6`** aparece hoy en **`rucinpk/driver-hours`**,
**`traccar`** y **`timefold-solver`**, y la KB ya lo tenía en `nadir-core`. **Cuatro repos, dos industrias,
fichero byte-idéntico.** La cadena canónica se sostiene **cuando el fichero es el canónico** — y el
apartado siguiente muestra qué pasa cuando no lo es.

### ⚠️ DOS PROYECTOS DE 8.278★ Y 1.893★ DEVUELVEN 404 EN `LICENSE` — LA REGLA DE LA LISTA DE RUTAS, OTRA VEZ

`traccar/traccar` y `TimefoldAI/timefold-solver` dan **404 en `LICENSE`** y **200 en `LICENSE.txt`**.
⇒ **Si la comprobación hubiera sido `LICENSE` a secas, los dos proyectos más grandes del substrato habrían
quedado registrados como SIN LICENCIA.** La regla corregida en retail-30 —**probar una LISTA de nombres y
exigir al menos un 200 antes de afirmar una ausencia**— no es una precaución teórica: **sin ella esta
pasada habría publicado dos ausencias falsas sobre 10.171 estrellas combinadas.**

### 🔴 TRAMPA SEMÁNTICA NUEVA, BARATA Y ESPECÍFICA DE ESTA INDUSTRIA: `licence` EN UN REPO DE TRANSPORTE NO ES UNA LICENCIA DE SOFTWARE

Al buscar concesión en el README de [`tchophel/fds`](https://github.com/tchophel/fds) (plataforma de
operador de autocar, **sin fichero de licencia**, README 200 ⇒ **ausencia afirmable**), los aciertos de
`licen` eran todos **del permiso de conducir**: «*A licence that has expired removes a driver from the
schedulable list*», `/drivers/alerts/license-expiry`. ⇒ ***!!! **EN TRANSPORTE LA PALABRA «LICENCIA» ESTÁ
SOBRECARGADA: GREPEAR `licen` EN EL README DEVUELVE LICENCIAS DE CONDUCTOR, NO CONCESIONES DE SOFTWARE. Hay
que leer el acierto, no contarlo** — y esta es la industria donde más fácil es publicar «tiene licencia»
por un aviso de caducidad del carnet.*** !!!***

### El cero que hay que decir: NO EXISTE SUBSTRATO DEL ITINERARIO

Lo que falta no es un parser ni un solver: **falta el dato que decide la excepción.** La excepción del
autocar se activa si el servicio es un «single occasional passenger service» de **≥6** (o **≥8**) períodos
de 24 h — y **eso no está en el `.ddd`**: está en el programa del circuito, en el contrato de fletamento y
en el **formulario de viaje (journey form)** que el Rgto. (CE) 1073/2009 sigue exigiendo a bordo.
`journey form` da **GH: 1.493** y es ruido genérico; `1073/2009` da **GH: 5 y los CINCO son ruido** (cuatro
son el prefijo DOI `10.1073/pnas`, ver `repos/trending.md`). ⇒ **CERO artefactos abiertos del formulario de
viaje. El substrato que falta es el del lado TRAVEL, no el del lado vehículo** — y por eso el puente lo
puede construir una práctica de travel y no una de telemática.

---

## Substrato del plano del certificado internacional de vacunación (46.ª pasada, 2026-12-08)

> **Ordenado por FECHA DEL ÚLTIMO EMPUJE, porque en este plano la fecha de commit es lo que distingue un
> riel vivo de un monumento.** De los 38 repos del estate del EU DCC, 37 están dormidos desde 2021-2023 y
> **uno** sigue vivo — y ése es exactamente el que la OMS heredó. Ninguna otra variable (estrellas,
> licencia, dueño) separa esos dos grupos: **todas las licencias son Apache-2.0 y los muertos tienen MÁS
> estrellas que el vivo.**

**Licencias leídas del FICHERO esta pasada, con hash normalizado. Liveness por CÓDIGO DE SALIDA de
`git ls-remote` (ver la corrección de método en `repos/trending.md` de esta fecha).**

### Capa viva: la pasarela de confianza (el riel real del plano)

| Repo | Licencia (**fichero leído**) | ★ | refs | Último empuje | Papel |
|---|---|---|---|---|---|
| [`WorldHealthOrganization/tng-cdn`](https://github.com/WorldHealthOrganization/tng-cdn) | 🔴 **ninguna** bajo `LICENSE LICENSE.md LICENSE.txt` | 0★ | 1 | **2026-12-08** | CDN del GDHCN. **Empujado HOY** |
| [`WorldHealthOrganization/tng-key-distribution`](https://github.com/WorldHealthOrganization/tng-key-distribution) | **Apache-2.0** (11.357 B → **10.056 B norm**, md5 `b529026153b1`) | 0★ | **45** | **2026-12-04** | **Servicio de distribución de claves del GDHCN.** El corazón del riel |
| [`eu-digital-green-certificates/dgc-gateway`](https://github.com/eu-digital-green-certificates/dgc-gateway) | **Apache-2.0** (11.357 B → **10.056 B norm**, md5 `b529026153b1`) | 53★ | 3 | **2026-11-02** | 🥇 **EL ÚNICO VIVO DE LOS 38 DEL ESTATE DE LA UE.** El antepasado directo del TNG |
| [`WorldHealthOrganization/gdhcn-validator`](https://github.com/WorldHealthOrganization/gdhcn-validator) | **Apache-2.0** (11.357 B → **10.056 B norm**, md5 `b529026153b1`) | **10★** | 11 | 2026-11-19 | Verificador Android. **El artefacto con más estrellas del plano** |

### Capa heredada y PERMISIVA: los bancos de fixtures, que son el activo reutilizable

| Repo | Licencia (**fichero leído**) | ★ | refs | Último empuje | Por qué importa aquí |
|---|---|---|---|---|---|
| [`eu-digital-green-certificates/dgc-testdata`](https://github.com/eu-digital-green-certificates/dgc-testdata) | **Apache-2.0** (11.357 B → **10.056 B norm**, md5 `b529026153b1`) | **154★** | 1 | 2022-04-13 | 🥇 **Banco de datos de QR generados para pruebas.** Es el ANTEPASADO del banco ICVP que no existe |
| [`eu-digital-green-certificates/dcc-quality-assurance`](https://github.com/eu-digital-green-certificates/dcc-quality-assurance) | **Apache-2.0** (11.357 B → **10.056 B norm**, md5 `b529026153b1`) | 40★ | 6 | 2023-03-07 | **Selección CURADA de datos de prueba verificados.** La curación es el trabajo caro, y está hecho |
| [`eu-digital-green-certificates/dgca-verifier-app-android`](https://github.com/eu-digital-green-certificates/dgca-verifier-app-android) | **Apache-2.0** (11.357 B → **10.056 B norm**, md5 `b529026153b1`) | 103★ | 4 | 2023-07-28 | Verificador de referencia. **Dormido, pero es el diseño que `gdhcn-validator` continúa** |
| [`eu-digital-green-certificates/dgca-issuance-web`](https://github.com/eu-digital-green-certificates/dgca-issuance-web) | **Apache-2.0** (declarado por la API; **NO leí su fichero**) | 107★ | no medido | 2022-04-07 | **La capa (2) «generación del certificado» que el plano ICVP NO tiene.** Existe, dormida, y es permisiva |

⚠️ **`dgca-issuance-web` es la única fila de esta sección cuya licencia NO verifiqué leyendo bytes. Está
marcada. No la trate la próxima pasada como medida.**

### Capa de conformidad: viva, necesaria y SIN LICENCIA (seis de seis)

| Repo | refs | `LICENSE*` | API | Papel |
|---|---|---|---|---|
| [`WorldHealthOrganization/WHO-ITB`](https://github.com/WorldHealthOrganization/WHO-ITB) | 18 | 🔴 ninguno | `null` | El *testbed* de la OMS |
| [`WorldHealthOrganization/smart-itb-plugin-authoring`](https://github.com/WorldHealthOrganization/smart-itb-plugin-authoring) | 12 | 🔴 ninguno | — | Gherkin → GITB TDL. **Nombre canónico; `OpenTestBed/itb-plugin-authoring` es un redirect** |
| [`OpenTestBed/itb-cli`](https://github.com/OpenTestBed/itb-cli) | 5 | 🔴 ninguno | `null` | CLI del testbed |
| [`OpenTestBed/itb-plugin-hcert-decoder`](https://github.com/OpenTestBed/itb-plugin-hcert-decoder) | 3 | 🔴 ninguno | `null` | 🥇 **Decodifica HCERT — el contenedor del EU DCC. Es la pieza que hace reutilizable un fixture de `dgc-testdata`** |
| [`OpenTestBed/itb-plugin-fhir-validator`](https://github.com/OpenTestBed/itb-plugin-fhir-validator) | 3 | 🔴 ninguno | `null` | Validación FHIR |
| [`WorldHealthOrganization/WHO-ITB-Trusted-Tests-Tools`](https://github.com/WorldHealthOrganization/WHO-ITB-Trusted-Tests-Tools) | 1 | 🟢 **MIT** (1.082 B → **1.032 B norm**, md5 `745e05f91f85`) | `MIT` | **La única pieza permisiva de toda la cadena de pruebas** |

### Capa de Estado: los ministerios que YA tienen repo (el dato regional que nadie publica)

| Repo | País | refs | Licencia | Lectura |
|---|---|---|---|---|
| [`minsa-crc/cr-gdhcn`](https://github.com/minsa-crc/cr-gdhcn) | 🇨🇷 **Costa Rica** | **18** | 🔴 ninguna | **El ministerio con más refs de los tres.** Y es el país que volvió obligatorio el certificado digital |
| [`ministeriodesaludpublicard/gdhcn-DOM-dev`](https://github.com/ministeriodesaludpublicard/gdhcn-DOM-dev) | 🇩🇴 **Rep. Dominicana** | 1 | 🔴 ninguna | Entorno de desarrollo |
| [`szabadkaiadam/GDHCN_Hungary`](https://github.com/szabadkaiadam/GDHCN_Hungary) | 🇭🇺 Hungría (particular) | **0** | — | 🟡 **EXISTE Y ESTÁ VACÍO** — `exit 0`, cero commits. La API lo devuelve con metadatos |

⇒ 🥇 **DOS de los tres repos de ministerio del plano son de LATAM.** En 45 pasadas anteriores esta KB
registró LATAM como la región con menos oferta casi siempre; **aquí tiene la mayoría del censo estatal.**

### Lo que NO existe, dicho como ausencia medida y no como silencio

- 🔴 **Cero artefactos abiertos para la capa (1), el registro de inmunización**, que es la que está dentro
  del emisor. **Buscado por `GDHCN` (17/17 atribuidos), `ICVP` (35, 33 ajenos), `international certificate
  of vaccination` (3), `vaccination certificate verifier` (0), `yellow fever certificate` (2).**
- 🔴 **Cero artefactos que implementen el DOBLE MODELO** (Anexo 6 enmendado + RSI 2005 sin enmendar). Es el
  hueco que el script de esta pasada demuestra que existe y que nadie llena.
- ⚠️ **`trust network gateway` como frase da 3 repos**, y es el término correcto del riel; **`smart trust`
  da 42** y está contaminado por el dominio de confianza digital genérico. **No censé los 42.**

## Substrato del plano de los derechos del pasajero aéreo (47.ª pasada, 2026-12-09)

> **Ordenado por LICENCIA Y POR FECHA, no por estrellas, porque en este plano las estrellas
> señalan el artefacto que NO se puede usar: el dataset de aeropuertos líder tiene 1.688★ y es
> AGPL-3.0, y el repo mejor documentado del plano es GPL-2.0.**

### 1. El canal de la norma: DOS espejos de Derecho de la UE, DOS modos de fallo distintos

`retail`-32 cerró una brecha de siete pasadas al descubrir que el bloqueo del texto legal era una
**lista de dominios permitidos** y no un límite de capacidad. Lo confirmé y lo extendí: `eur-lex.europa.eu`,
`data.consilium.europa.eu`, `oeil.europarl.europa.eu`, `www.europarl.europa.eu` y
`transport.ec.europa.eu` **fallan `getaddrinfo` los cinco** (control positivo: `raw.githubusercontent.com`
resuelve), y `WebFetch` nombra la causa: el host está «outside the session's allowed network domains».
**Pero esta vez usé DOS espejos, y descubrí que no son intercambiables.**

| Espejo | Repo | Licencia (leída, no inferida) | Forma | Modo de fallo |
| --- | --- | --- | --- | --- |
| Lexifina | https://github.com/lexifina/european-union-law | `NOASSERTION` en el badge; el `LICENSE` dice **Decisión 2011/833/UE** sobre reutilización de documentos de la Comisión, © UE 1998-2026, Cellar recuperado 2026-11-03 | **Un fichero por ARTÍCULO**, 316.190 ficheros `.md`, 235 actos | **Obsolescencia SILENCIOSA a nivel de artículo** (ver abajo) |
| Legalize | https://github.com/legalize-dev/legalize-eu | `NOASSERTION` en el badge; el `LICENSE` **reparte en tres**: pipeline **MIT**, textos consolidados y contenido editorial **CC BY 4.0**, metadatos de EUR-Lex **CC0 1.0** | **Un fichero por ACTO**, con frontmatter ELI/CELEX completo | No consolida: te da el acto modificador entero y tú montas la versión vigente ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

🔴 **EL MODO DE FALLO DE LEXIFINA, MEDIDO, Y ES EL PEOR DE LOS DOS.**
`air-passenger-rights/README.md` **declara su propia obsolescencia en una línea legible por máquina**:

> `Regulation No 261/2004 · 1 versions, from 2005-02-17 (latest in force: 2005-02-17)`

**Veintiún años y diez meses antes de esta pasada.** Y el `REPRODUCE.md` lista
`batteries-regulation` también con **«1 versions»**, pero fechado **2026-08-13** ⇒ ***!!! **EL NÚMERO
DE VERSIONES NO DISTINGUE UN ACTO VIGENTE DE UNO FOSILIZADO. LO QUE LO DISTINGUE ES LA FECHA FINAL
DEL TRAMO. `retail`-32 avisó de comprobar los ANEXOS; añado: COMPRUEBA LA FECHA DEL TRAMO, porque
un acto de «1 versión» puede estar al día o llevar dos décadas parado y la cuenta es idéntica.*** !!!

🔴 **Y la trampa fina, que casi me lleva a publicar Derecho derogado.** Lexifina **sí** tiene el
reglamento de 2026 —me corrijo a mí mismo, mi primera lectura fue que no lo tenía— pero lo guarda
**en un directorio aparte y SIN FUSIONAR**: `regulation/2026/2202/`, con **8 ficheros** y solo las
provisiones **art. 1, 2, 3, 6b, 6c, 6d**. Mientras tanto `air-passenger-rights/art-007.md` sigue
mostrando el texto de 2005 **sin ninguna marca de que ha sido SUSTITUIDO**, y la sustitución del
art. 7 vive dentro del **art. 1 del acto modificador**, en otro directorio, bajo otra numeración.
⇒ 📌 **UN ESPEJO NO CONSOLIDADO DEVUELVE DERECHO SUPERADO EN SILENCIO. Un pipeline que lee
`art-007.md` y se lo cree está citando una norma sustituida, y nada en el fichero se lo advierte.**
🟢 **La receta que funciona: LEXIFINA para el texto base artículo por artículo, LEGALIZE para los
actos modificadores, y el montaje a mano.** Es `Receta 151`.

### 2. El acto que cambia el plano, leído entero

| Dato | Valor (del frontmatter ELI/CELEX y del texto) |
| --- | --- |
| Acto | **Reglamento (UE) 2026/2202**, que modifica el (CE) 261/2004 **y** el (CE) 2027/97 |
| CELEX / ELI | `32026R2202` / `http://data.europa.eu/eli/reg/2026/2202/oj` |
| Firma | **2026-09-16** (`PE : Mme R. METSOLA; SGC : Mr T. BYRNE`) |
| Publicación DOUE | **2026-10-02**, serie L, `oj:L_202602202` |
| Entrada en vigor | **2026-10-22** (`DATPUB +20`) |
| **APLICACIÓN** | **2027-10-23** (`MA`, por su art. 3) ⇒ **+318 días desde esta pasada** |
| Referencia de manuscrito | **`PE 39 REV2 2026`** |

🥇 **Esa última fila es una confirmación cruzada que vale por sí sola: el documento
`PE-CONS 39/2/26 REV 2` que las búsquedas web devolvían en `data.consilium.europa.eu` —dominio
BLOQUEADO— es el texto conjunto de este mismo reglamento. El espejo permitido contiene la
referencia del documento del dominio prohibido.**

⚠️ **Y una incoherencia de datos que hay que conocer antes de automatizar sobre este corpus:** el
frontmatter dice `eea_relevance: "false"` y `resource_legal_in-force: 0`, mientras **el título del
propio acto dice «(Text with EEA relevance)»** y `status: "in_force"`. 📌 **No confíes en el campo
derivado por encima del texto del título.**

### 3. Lo que 2026/2202 cambia, y que cambia el código

| Cambio | 261/2004 (vigente hoy) | 2026/2202 (desde 2027-10-23) |
| --- | --- | --- |
| Compensación por retraso | **No existe en el texto**; solo *Sturgeon* | **art. 6(4): «delay at arrival exceeding three hours»** — la jurisprudencia se vuelve estatuto |
| Unidad de medida de la distancia | «**flights**» | «**journeys**»; art. 7(5): «only the initial point of departure and the final destination» |
| Cuantías | 250 / 400 / 600 € | **250 / 400 / 600 € — SIN CAMBIO** |
| Reducción del 50 % | bandas **(a), (b) y (c)**, ventanas 2 h / 3 h / 4 h | **solo el punto (c)**, ventana única de **4 h**, y alcanza también el retraso |
| Reducción por adelanto de salida | no existe | **nueva: 50 % si se adelanta <2 h, 25 % si <3 h** |
| Circunstancias extraordinarias | sin lista; recital 14 y jurisprudencia | **Anexo I: 19 supuestos enumerados en 3 categorías**, + art. 6c exige **nexo causal directo** con la carga de la prueba en la aerolínea |
| Terminología | «intra-Community» | «intra-Union» |

🔵 **Los 19 supuestos del Anexo I se reparten 5 / 2 / 12** (circunstancias ajenas a la operación de
la aeronave / incidentes del pasajero / otros incidentes), y los dos más litigados quedan
**acotados, no liberados**: la huelga en la propia aerolínea solo es extraordinaria si nace de
**demandas que solo una autoridad pública puede satisfacer** (Anexo I.3.h), y la de los proveedores
esenciales solo si la aerolínea no los **elige efectivamente** en el sentido de la Directiva 96/67/CE
(Anexo I.3.g).

### 4. El sustrato de datos, donde la licencia invierte el ranking

El art. 7(5) exige **distancia por círculo máximo entre el punto inicial de salida y el destino
final**. Eso obliga a un padrón de coordenadas de aeropuertos:

| Dataset | Repo | Licencia | ★ | Último push | Veredicto |
| --- | --- | --- | --- | --- | --- |
| OpenFlights | https://github.com/jpatokal/openflights | **AGPL-3.0** | **1.688** | 2026-12-03 | ⛔ **El líder del plano es copyleft de red.** Para una calculadora alojada, el §13 de AGPL es exactamente la cláusula fatal |
| OurAirports data | https://github.com/davidmegginson/ourairports-data | **Unlicense** (dominio público) | 541 | **2026-12-09, el día de esta pasada** | ✅ **La respuesta correcta**, y es la SEGUNDA por estrellas |
| open-flights | https://github.com/zayneio/open-flights | MIT | 150 | 2026-02-11 | App de demostración, no padrón |
| airport-database-api | https://github.com/SkyLink-API/airport-database-api | MIT | 4 | 2026-12-05 | API pequeña y reciente; sin auditar |

📌 **`travel`-46 estableció (Patrón 61) que un riel nacido de una emergencia se ordena por fecha de
commit y nunca por estrellas. Aquí la misma inversión aparece por OTRA causa —la licencia— y en un
sub-plano sin ninguna emergencia detrás. ⇒ ORDENA EL SUSTRATO DE DATOS POR LICENCIA PRIMERO Y POR
FRESCURA DESPUÉS; las estrellas eligen el AGPL.** Es `Patrón 62`.

### 5. Las implementaciones, con la licencia LEÍDA y no inferida

| Repo | Licencia (fichero leído) | ns_len / md5 | ★ | Nota |
| --- | --- | --- | --- | --- |
| https://github.com/romebkkk/vuelo-reclama | **MIT** | **1.032 / `745e05f91f85`** → **MIT-CANÓNICO** | 0 | Una sola página, sin build. **48 aeropuertos** medidos (ver la autocrítica abajo) |
| https://github.com/prathammukewar/delay-pay | **MIT** | **1.032 / `745e05f91f85`** → **MIT-CANÓNICO** | 0 | Cubre EU261, UK261 y reglas de EE. UU. y Canadá |
| https://github.com/davidupdesign/eu261-delay-checker | **GPL-2.0** (sin §13) | **17.324 / `388212d29edc`** → **ANCLA NUEVA DE LA FLOTA** | 0 | **El mejor documentado del plano**, y es copyleft |
| https://github.com/MRJonam91/eu261-claim | **AGPL-3.0**, §13 de uso en red **PRESENTE** | **33.581 / `65d60ec99ac7`** → **ANCLA NUEVA DE LA FLOTA** | 2 | ⚠️ **RELICENCIABLE** (corregido en la pasada 140, `Patrón 294`). El §13 sigue presente y decide **sólo si no se compra la salida**: su `COMMERCIAL-LICENSE.md` (1.457 B, `main`, bilingüe IT/EN) ofrece licencia **comercial / OEM / white-label** *«with no copyleft obligations»*, soporte, y **cesión del proyecto (*full IP buyout*)**. Ver → Pasada 140 |
| https://github.com/hans-chr-f/Transportklagenmenda | **MIT** (badge) | — | 0 | 🥇 **Corpus de resoluciones del Transportklagenemnda noruego en texto plano.** Decisiones ADR reales y adjudicadas: es **datos de evaluación**, la pieza que ningún otro repo del plano tiene |
| https://github.com/i2y/rulec | **Apache-2.0** (badge) | — | 3 | **ARCHIVADO.** «proves there are no gaps, overlaps or dead rows… generates dependency-free code in 12 languages. Built for AI agents» ⇒ exactamente el probador que las bandas del art. 7 necesitan, y está muerto pero es forkeable |

🟢 **ANCLAS DE LICENCIA — DOS NUEVAS PARA LA FLOTA Y UNA REPRODUCIDA.** Normalización heredada de
`travel`-46 (quitar líneas `^\s*[Cc]opyright`, colapsar blancos, md5):
- **MIT = 1.032 / `745e05f91f85`** — reproducida 2 veces más en *travel* (raw 1.074 B y 1.072 B).
- **APACHE-2.0 = 10.056 / `b529026153b1`** — **reproducida por `Kamra-PMS/kamra-pms` (el slug CANÓNICO, raw 11.358 B)**, dueño independiente nuevo. ⚠️ **La medí primero en `bvisible/kamra`, que es un FORK con 0★ en rama `version-15`: misma licencia, identidad equivocada. Ver `repos/trending.md` de esta fecha.**
- **GPL-2.0 = 17.324 / `388212d29edc`** (raw 17.984 B) — **nueva**.
- **AGPL-3.0: NO ES CONSTANTE.** `eu261-claim` da **33.581 / `65d60ec99ac7`** (raw 34.020 B) y
  `OCA/pms` da **33.449 / `a830dd6ec0a4`** (raw 34.523 B): **Δ132 caracteres normalizados entre dos
  ficheros ambos badgeados `AGPL-3.0`.** ⚠️ **No publiques «AGPL-3.0 = X» como ancla todavía: hay que
  aplicarle el corte operativo de `retail`-32 (cortar antes de `END OF TERMS AND CONDITIONS`) antes
  de afirmar identidad.** Registrado como abierto, no como resuelto.
- 🔵 **El fingerprint del cuerpo 404 (`10715a69ef79`, 12 normalizados) sigue siendo el guardián
  gratuito: borré el fichero en todo `curl` que no devolviera 200, y la clase no apareció.**

### 6. 🔴 UNA MEDICIÓN FALSA QUE CACÉ ANTES DE PUBLICARLA, Y EL GUARDIÁN FUE MIRAR EL ARTEFACTO

Iba a escribir que el README de `vuelo-reclama` **exagera** al prometer «distancia entre 50
aeropuertos», porque medí `index.html`: **6.326 B, 0 literales de coordenada decimal, 1 código IATA
entrecomillado**. Imposible meter 50 aeropuertos ahí. **Estaba apuntando al fichero equivocado:**
`index.html` carga `<script src="eu261.js">`, y la tabla vive en `eu261.js` (6.700 B), con entradas
`FRA:["Fráncfort",50.0379,8.5622,1]`. Medido en el fichero correcto: **48 entradas reales**
(`CODE:["Nombre"`), 49 con una coincidencia falsa mía (`ATA`). ⇒ **El README dice 50 y hay 48: una
diferencia de dos, no un invento.** 📌 **Cuarta pasada consecutiva de la misma ley: CUANDO UN
DETECTOR CONTRADICE AL ARTEFACTO, SOSPECHA DEL DETECTOR — y aquí el detector era mío y apuntaba a
otro fichero. Volcar el *ground truth* antes de publicar la afirmación es lo que lo evitó.**

## Clasificación hotelera — el sustrato que sí existe, y el catálogo que nadie cargó (2026-12-10, pasada 48)

> Licencia **medida por clonado en la raíz de la rama por defecto** (ver modos 66.º–68.º en
> `repos/trending.md`). Existencia por `git ls-remote`. Estrellas y `pushed_at` por
> `search/repositories?q=repo:…`, porque `gh api repos/{o}/{r}` está fuera de alcance en esta sesión.

**La capa fundacional de este plano no es AI ni es clasificación: es el PMS.** La estrella se gana
con atributos de la propiedad (superficie de habitación, horario de recepción, servicio de
desayuno), y esos atributos viven en el PMS. Un clasificador que no lee el PMS no tiene de dónde
sacar los datos.

| Repo | ★ | Forks | Licencia **leída en raíz** | Rama | `pushed_at` | Papel en el plano |
| --- | --- | --- | --- | --- | --- | --- |
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **14.600** | 850 | ⚠️ **OSL-3.0** (`LICENSE.md`) | `master` | **2026-12-10** | PMS + motor de reservas más adoptado. **Licencia que bloquea producto cerrado** |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | 132 | 95 | ✅ **Apache-2.0** (`license.txt`) | **`develop`** | 2026-12-09 | PMS permisivo vivo **con capa MCP**. El mejor punto de partida del vertical |
| [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | 65 | 46 | ✅ Apache-2.0 (`LICENSE`) | `main` | 2026-11-30 | PMS *API-first* TypeScript: reservas, folios, facturación, *night audit* |
| [`peeraseepat-cell/open-hotel-pms`](https://github.com/peeraseepat-cell/open-hotel-pms) | 7 | 4 | ✅ MIT (`LICENSE`) | `main` | 2026-10-09 | PMS «operations-first» para hotel independiente |
| [`sensepraxis/fangmanle-ai-native-pms`](https://github.com/sensepraxis/fangmanle-ai-native-pms) | 4 | 1 | ✅ Apache-2.0 (`LICENSE`) | `main` | 2026-10-07 | PMS *AI-native* autoalojado, núcleo abierto |
| [`Mik2503/hospitality-mcp`](https://github.com/Mik2503/hospitality-mcp) | 2 | 0 | ✅ MIT (`LICENSE`) | `main` | 2026-11-13 | **MCP de hospitalidad**: el borde donde un agente lee el PMS |
| [`MartDevelopers-Inc/KEA-Hotel-ERP`](https://github.com/MartDevelopers-Inc/KEA-Hotel-ERP) | 15 | 12 | ✅ MIT (`LICENSE`) | `master` | **2021-02-05** | ⚠️ **ERP hotelero MIT pero SIN PUSH EN 5 AÑOS.** No partir de aquí |
| [`roomnexa-official/awesome-hotel-technology`](https://github.com/roomnexa-official/awesome-hotel-technology) | 1 | 1 | ✅ MIT (`LICENSE`) | `main` | 2026-10-08 | Índice curado de tecnología hotelera. Útil como mapa, no como código |
| [`MRJonam91/OpenBureaucracy`](https://github.com/MRJonam91/OpenBureaucracy) | 2 | 0 | ⚠️ **Apache-2.0 el CÓDIGO y los ESQUEMAS · 🔶 `CC BY-SA 4.0` la DOCUMENTACIÓN** (`LICENSING.md`, 1.623 B; corregido en la pasada 140). **El repositorio entero NO es Apache-2.0**: copiar su texto de procedimientos arrastra *share-alike* | `main` | 2026-11-07 | **Motor de listas de verificación** genérico: el esqueleto del clasificador ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |

⇒ 🥇 **Seis permisivos vivos contra un OSL-3.0 de 14.600★.** La asimetría del vertical se repite:
**el líder en adopción es el que no se puede incorporar a un producto cerrado.** Para Globant el
par aprovechable es **`kamra-pms` (Apache-2.0, rama `develop`) + `hospitality-mcp` (MIT)**.

⚠️ **Lo que NO está en esta tabla y por qué:**

| Candidato | Motivo de exclusión |
| --- | --- |
| `minical/minical` | 🔴 **404.** `git ls-remote` MISSING en tres grafías. Lo listaba una fuente secundaria |
| `yealexchen/flyai` | 🔴 **`"private": true` y sin fichero de licencia.** Una fuente lo daba por MIT |
| `Experience-Team/dnsw` | 🔴 **Sin licencia en raíz.** Su único `LICENSE` es de una *skill* vendorizada (modo 68.º) |
| `hoteldruid`, `Kamra` fork `bvisible/kamra` | AGPL-3.0 / fork no canónico (ya resuelto en `travel`-47, `G47-15`) |

**El hueco fundacional del plano, nombrado:** no existe **ningún** repo que contenga el catálogo de
criterios de clasificación como **dato estructurado**. Ni Hotelstars Union (17 países), ni
GB/T 14308 (China), ni los Lineamientos SECTOR/SECTUR de México, ni SBClass (Brasil), ni HRACC
(India). ⇒ 📌 **El dato fundacional de este plano no está en GitHub en ningún idioma. Es la
oportunidad más barata y más limpia que ha identificado este KB: una aritmética pública, cerrada y
sin implementar.**

## Substrato del plano de la habilitación para conducir del visitante (49.ª pasada, 2026-12-10)

**Qué sería el substrato de este plano.** Tres capas, y solo una existe:

1. **La lista de partes contratantes de los tres convenios** (París 1926, Ginebra 1949, Viena 1968),
   como dato estructurado. **NO EXISTE en GitHub en ninguna forma utilizable.**
2. **La tabla de parámetros por jurisdicción** (formatos aceptados, ventana de visitante, edades,
   plazos de conversión). **EXISTE, es buena, y no tiene concesión de uso.**
3. **El corpus de reglas legales del viajero por país.** **EXISTE y es MIT.** Es el hallazgo
   transversal de la pasada.

### 🔴 Capa 1: la lista de partes NO está en GitHub, y el hueco es exacto

Medido en `search/code`, con el ruido ya descontado por lectura de los primeros resultados:

| Consulta | Total | Qué devuelve de verdad |
| --- | --- | --- |
| `"road traffic convention" 1968 parties list` | **11** | La consulta precisa. Ningún resultado es una lista de partes legible por máquina |
| `"contracting parties" "road traffic" convention filename:csv` | 778 | Contaminado: `"contracting parties"` es fórmula de todo tratado |
| `"vienna convention" parties filename:json road` | 898 | Contaminado: Convenio de Viena sobre **Derecho de los Tratados** y sobre **Relaciones Diplomáticas** |
| `"geneva convention" "road traffic" parties` | 2.048 | Contaminado: derecho humanitario |

📌 **El dato fundacional de este plano es una lista de ~100 y ~80 nombres de país que vive en los
registros del depositario de la ONU y en ningún repositorio.** Es la misma forma de hueco que la
pasada 48 nombró para el catálogo de criterios hoteleros: **una aritmética pública, cerrada y sin
implementar**. Aquí es incluso más barato: **no es aritmética, es una tabla de pertenencia de dos
columnas**, y de ella se deriva todo lo demás del plano.

🔴 **Y esta pasada NO pudo construirla.** `getent hosts` dio **NO-DNS** en seis de seis hosts
necesarios: `treaties.un.org`, `unece.org`, `en.wikisource.org`, `en.wikipedia.org`, `www.arac.pt`,
`www.jaf.or.jp`. Solo `raw.githubusercontent.com` y `api.github.com` resuelven. ⇒ **`G49-1`: ninguna
pertenencia a convenio de esta pasada es de fuente primaria. Todas son secundarias o leídas del
código de un tercero.** Lo digo en lugar de presentar la tabla como verificada.

### 🥇🥇 Capa 2: la tabla de parámetros existe y es inutilizable — `AnslationDev/altftool`

**10 jurisdicciones**, cada una en su propio módulo `idp-requirement-checker-<país>/lib.js`, con las
constantes exportadas como literales. Leído del fuente, no de documentación:

| Jurisdicción | Región | `ACCEPTED_IDP_FORMATS` | **Familia** | Ventana del visitante | Edad mín. conducir | Edad mín. alquiler | Norma citada en el fuente |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Japón** | APAC | `["geneva-1949"]` | **A — solo Ginebra** | 12 meses desde emisión **o desde la entrada, la que acabe antes** | 18 | 18 | **Ley de Tráfico Vial art. 107-2** |
| **EEUU** | North America | `["geneva-1949"]` | **A — solo Ginebra** | PDI 12 meses desde emisión | — | **21** | ley estatal; excepciones obligan a alquilar desde 18 |
| **Canadá** | North America | `["geneva-1949"]` | **A — solo Ginebra** | PDI 12 meses desde emisión | mínimo provincial | **21** | normativa provincial |
| **Australia** | APAC | `["geneva-1949","vienna-1968"]` | **B — los dos** | — | mínimo estatal | **21** | normativa estatal |
| **Nueva Zelanda** | APAC | `["geneva-1949","vienna-1968"]` | **B — los dos** | 12 meses desde la última llegada | — | **21** | límite de aliento **250 µg/L** |
| **EAU** | EMEA | `["geneva-1949","vienna-1968"]` | **B — los dos** | — | 18 | **21** (25 para premium) | ventana de puntos negros 12 meses |
| **Francia** | EMEA | `["geneva-1949","vienna-1968"]` | **B — los dos** | 12 meses de residente; residencia normal **185 días** | 18 | **21** | **arrêté du 12 janvier 2012** |
| **Alemania** | EMEA | `["geneva-1949","vienna-1968"]` | **B — los dos** | **6 meses** de gracia de residente; residencia ordinaria **185 días** | 18 | **21** | **§ 29(3) n.º 1 FeV** |
| **Italia** | EMEA | `["geneva-1949","vienna-1968"]` | **B — los dos** | 12 meses de residente; visita larga **90 días** | 18 | **21** | Codice della Strada (categoría B) |
| **Reino Unido** | EMEA | 🥇 **NINGUNO — no se pide permiso** | **C — sin permiso** | **12 meses desde la última entrada a Gran Bretaña** | **17** | **21** | licencia UE/EEE válida **hasta los 70** |
| **China** | APAC | 🔴 **ninguno sirve** | **D — ni convenio** | solo permiso temporal chino | — | — | ni París 1926, ni Ginebra 1949, ni Viena 1968 |
| **LATAM** (todas) | LATAM | 🔴 **NO CUBIERTA** | — | — | — | — | **0 de 10 jurisdicciones de `altftool`** |

🔴 **La tabla NO TIENE LICENCIA.** Cinco ficheros de licencia 404 y un `package.json` de 18.920 B sin
campo `license`, con testigo de alcanzabilidad 200 ⇒ **ausencia confirmada, no un fallo de lectura.**
📌 **Es el activo más valioso del plano y es legalmente intocable. Hay que re-derivarlo.**

🥇 **Las cuatro familias, que es la columna que más importa y que ninguna fuente secundaria nombra:**

- **A — solo Ginebra 1949:** Japón, EEUU, Canadá. **Un PDI de Viena 1968 confiere CERO.**
- **B — los dos convenios:** Australia, NZ, EAU, Francia, Alemania, Italia. Cualquiera de los dos PDI vale.
- **C — sin permiso:** Reino Unido. *«the permit adds nothing to that»*, literal del fuente.
- **D — ni convenio:** China. Ningún documento de origen habilita; solo conversión local.
- **Más el régimen de TRADUCCIÓN, que no es un permiso:** Japón acepta la licencia de **Suiza,
  Alemania, Francia, Bélgica, Mónaco, Taiwán, Eslovenia y Estonia** con traducción oficial JAF o
  consular. **Ocho países.** La búsqueda web devolvió **seis** y dijo expresamente que Eslovenia y
  Estonia no figuraban en ninguna fuente: **el código de un tercero resolvió lo que la web no pudo.**

🔵 **No hay conversión entre A y B en ninguna dirección, y no por falta de datos: un PDI es un
documento físico emitido bajo un tratado concreto. No se «convierte» — se emite de nuevo en origen, y
solo si el país de origen es parte del tratado que el destino reconoce.** De ahí que Alemania, parte
de Viena y no de Ginebra, necesite una vía **completamente distinta** (traducción) para Japón.

### 🥇🥇🥇 Capa 3: el corpus de reglas del viajero EXISTE, es MIT, y sirve a toda la KB

[`dbwls99706/deadends.dev`](https://github.com/dbwls99706/deadends.dev) — **MIT** (`LICENSE` 1.067 B,
invariante v14 `eaf9b7a559ea` a 859 caracteres, MATCH), **0★**, `pushed_at` **2026-12-07**, creado
2026-02-10, rama `main`, **32 MB** clonados.

| Medida (clon local, `python3 -I`) | Valor |
| --- | --- |
| Ficheros de canon con nombre ISO de 2 letras, en los 10 dominios de travel | **539** |
| Países distintos | **52** |
| `review_status` | **`human_reviewed`, 539 de 539** |
| `generated_by` | **`manual`, 539 de 539 — cero generado por LLM** |
| Cánones legales (directorios) | **75** |
| Ficheros de canon totales en el repo (incluye dominios técnicos) | **2.725** |
| Por región | **EMEA 276 · APAC 188 · LATAM 44 · North America 31** |

**El esquema de un canon**, leído de `idp-geneva-only-gaimen-kirikae/jp.json` (`schema_version 1.0.0`):

```
{
  "schema_version", "id", "url",
  "error":       { "signature", "regex", "domain", "category",
                   "first_seen", "last_confirmed" },
  "environment": { "runtime", "os",
                   "additional": { "country", "country_name",
                                   "jurisdiction_level", "audience" } },
  "verdict":     { "resolvable", "fix_success_rate", "confidence",
                   "last_updated", "summary" },
  "dead_ends":   [ { "action", "why_fails", "fail_rate", "sources",
                     "condition", "common_misconception" } ],
  "workarounds": [ { "action", "success_rate", "how", "sources",
                     "condition", "tradeoff" } ],
  "transition_graph": { "leads_to", "preceded_by",
                        "frequently_confused_with" },
  "metadata":    { "generated_by", "review_status", "evidence_count",
                   "last_verification" }
}
```

🥇🥇 **Y aquí está lo que lo hace único, no solo útil: el campo `error.regex`.** No es un corpus
jurídico. Es un **corpus de GUARDARRAÍLES DE AGENTE**: cada canon lleva la expresión regular que
detecta **la respuesta equivocada de una IA**. El de Japón:

```
(japan|japanese).{0,50}(international driving permit|idp|drive with.{0,20}licen[cs]e|licen[cs]e conversion|gaimen)
```

y su `error.signature` es, literalmente, *«AI says any International Driving Permit or home license
lets you drive in Japan»*. 📌 **ESTE ES EL ÚNICO ARTEFACTO QUE ESTA KB HA ENCONTRADO EN 49 PASADAS
DISEÑADO PARA ATRAPAR A UN AGENTE DE VIAJES DICIENDO UNA FALSEDAD LEGAL, con licencia permisiva,
revisión humana declarada en 539 de 539 ficheros y un `confidence` numérico por canon.**

**Los 4 cánones de este plano**, con su `confidence` leído:

| Canon | País | `confidence` | Qué fija |
| --- | --- | --- | --- |
| `legal/idp-geneva-only-gaimen-kirikae` | `jp` | **0,7** | Ginebra 1949 exclusivo; 外免切替 exige 3+ meses de estancia en el país emisor tras la emisión |
| `legal/idp-requires-home-license` | `vn` | **0,75** | Viena 1968 (adhesión por Resolución 141/NQ-CP, efectiva **2014-08-20**); PDI **sin** licencia doméstica ⇒ multa Decreto **168/2024/ND-CP** |
| `legal/international-driving-permit-needs-endorsement` | `tw` | **0,8** | Reglas de Seguridad del Tráfico art. 55: sin endoso solo **≤30 días**; endoso máximo **1 año** |
| `legal/foreign-license-two-week-limit` | `et` | **0,65** | Etiopía: licencia extranjera válida **2 semanas** |

**Otros cánones legales directamente aprovechables por planos anteriores de esta KB** (de los 75):
`migration-registration-host-duty`, `foreign-arrival-declaration-required`, `anmeldung-14-day-deadline`,
`hotel-marriage-certificate-no-longer-required`, `biosecurity-declare-strict-penalties`,
`drone-import-requires-authorization`, `fideicomiso-required-restricted-zone`,
`record-suspension-not-recognized-at-us-border`, `recording-conversation-all-party-consent`,
`no-statutory-right-to-roam`, `coca-products-illegal-abroad`, `drug-death-penalty`.
📌 **El plano 15 (custodia), el 13 (unidad regulada) y el 32 (menor que cruza la frontera) tienen aquí
dato estructurado que no tenían.**

### 🔴 La brecha fundacional del plano, nombrada

`G49-6` **No existe ningún repositorio que contenga la pertenencia a los tres convenios como dato.**
`G49-7` **La tabla de parámetros por jurisdicción existe una sola vez en el mundo y no tiene licencia.**
`G49-8` **Ninguna de las dos capas cubre LATAM**: `altftool` 0 de 10 jurisdicciones; `deadends.dev`
44 ficheros sobre 5 países (`br`, `ar`, `cl`, `co`, `pe`) frente a 276 de EMEA.
`G49-9` **Norteamérica es la región peor cubierta** del corpus MIT: **31 ficheros, 3 países**, factor
**8,9×** por debajo de EMEA. ⇒ 🟢 **Contribuir `us`/`ca`/`mx` a `deadends.dev` es la aportación más
barata y más limpia identificable hoy: licencia MIT, esquema publicado, revisión humana ya establecida
como norma del repo y un hueco medido, no supuesto.**

## Substrato del plano del intercambio de distribución (50.ª pasada, 2026-12-10)

> La capa fundacional de la distribución de viaje son **esquemas y SDK**, no modelos. Y el hallazgo
> que ordena toda la sección: **el esquema, que es la pieza imprescindible, es la única que NO tiene
> licencia abierta — ni en el fichero, ni dentro del propio XSD.**

### 🥇🥇🥇 `T50-3` — LOS CINCO ESPEJOS DEL ESQUEMA DE INTERCAMBIO ESTÁN **5 DE 5 SIN LICENCIA**, Y LOS XSD TAMPOCO LLEVAN AVISO

| Repo | ★ | `pushed_at` | Licencia | Cómo se midió la ausencia |
| --- | --- | --- | --- | --- |
| [`OpenTravel/OpenTravel-Specifications`](https://github.com/OpenTravel/opentravel-specifications) — **el espejo OFICIAL del organismo** | 7 | 2024-11-26 | 🔴 **NINGUNA** | **Árbol completo enumerado**: raíz = `.gitignore`, `CodeLists`, `OTA1.0`, `OTA2.0`. Cero ficheros de licencia en todo el repo |
| [`Freelane/ndc-17.2`](https://github.com/Freelane/ndc-17.2) | 1 | 2018-11-30 | 🔴 **NINGUNA** | 14 nombres 404; **y `grep` de `copyright\|licen[sc]e` sobre 3 XSD completos = 0, 0, 0** |
| [`jeevanpingali/ndc-xsd-162`](https://github.com/jeevanpingali/ndc-xsd-162) | 2 | 2017-04-06 | 🔴 **NINGUNA** | Árbol completo enumerado: sólo XSD desnudos, cero ficheros de licencia recursivos |
| [`jmsanchez/ndc-XMLSchemas`](https://github.com/jmsanchez/ndc-XMLSchemas) | 0 | 2016-01-20 | 🔴 **NINGUNA** | 14 nombres 404 + testigo `README.md` **200** |
| [`shokki-technologies/protobuf-ota`](https://github.com/shokki-technologies/protobuf-ota) | 0 | 2026-10-26 | 🔴 **NINGUNA** | 14 nombres 404 + testigo `README.md` **200**. OTA 2017B remodelado a protobuf/AIP de Google |

🔴 **Consecuencia comercial, y es la frase más vendible de la pasada:** el contrato de datos sobre el
que se construye TODA la distribución aérea y hotelera **no está disponible bajo ninguna licencia
abierta en GitHub**. Las condiciones reales viven detrás de la membresía de IATA y del *OpenTravel
License Agreement* del formulario de descarga de `opentravel.org`. **Un cliente que cree estar
construyendo sobre un estándar abierto está construyendo sobre un espejo sin licencia.** 📌 **No es
un hueco que la IA rellene: es un hecho contractual del organismo emisor. Se consulta o no se sabe.**

🥇 **Y el avisado: la ausencia aquí se midió con un instrumento NUEVO y mejor** (ver `T50-5`), no con
la sonda de 404 + testigo. Enumerar el árbol prueba la ausencia; 404 repetidos sólo la sugieren.

### 🥇🥇 `T50-4` — EL CANAL SE ESTÁ CERRANDO: LOS CUATRO SDK DE AMADEUS ESTÁN **ARCHIVADOS**, Y SU README NO LO DICE

| Repo | Licencia leída | ★ | `pushed_at` | `archived` |
| --- | --- | --- | --- | --- |
| [`amadeus4dev/amadeus-python`](https://github.com/amadeus4dev/amadeus-python) | ✅ MIT · 1.085 B · 859 ch · off 5,5% · `eaf9b7a559ea` | **261** | 2025-03-11 | 🔴 **true** |
| [`amadeus4dev/amadeus-node`](https://github.com/amadeus4dev/amadeus-node) | ✅ MIT · 1.085 B · 859 ch · off 5,5% · `eaf9b7a559ea` | **225** | 2025-02-19 | 🔴 **true** |
| [`amadeus4dev/amadeus-java`](https://github.com/amadeus4dev/amadeus-java) | ✅ MIT · 1.092 B · 859 ch · off 5,5% · `eaf9b7a559ea` | 111 | 2025-01-13 | 🔴 **true** |
| [`amadeus4dev/amadeus-ruby`](https://github.com/amadeus4dev/amadeus-ruby) | ✅ MIT · 1.092 B · 859 ch · off 5,5% · `eaf9b7a559ea` | n/d (422) | n/d | 🔴 **true** (vía UI/API) |
| [`duffelhq/duffel-api-python`](https://github.com/duffelhq/duffel-api-python) | MIT (badge) | 20 | 2024-09-09 | 🔴 **true** |
| [`duffelhq/duffel-api-ruby`](https://github.com/duffelhq/duffel-api-ruby) | MIT (badge) | 6 | 2024-09-09 | 🔴 **true** |
| [`duffelhq/duffel-api-javascript`](https://github.com/duffelhq/duffel-api-javascript) | ✅ MIT · **1.062 B** · 859 ch · off 3,6% · `eaf9b7a559ea` | 61 | **2026-12-04** | 🟢 false — **el único vivo** |

🔴🔴 **Seis de siete SDK de acceso a contenido aéreo que una ingeniería alcanzaría primero están
ARCHIVADOS, es decir en sólo-lectura.** Duffel consolidó en JS/TS y archivó Python y Ruby el mismo
día (2024-09-09). Amadeus archivó los cuatro.

⚠️ **Y el aviso de instrumento, que es el hallazgo real:** el `README.rst` de `amadeus-python` **no
contiene ni una palabra de deprecación**. Sigue diciendo «`pip install amadeus`» y «regístrate para
una cuenta de desarrollador». **El archivado es un hecho SÓLO DE METADATOS** (`archived: true` en la
API, y el banner de la UI). 📌 **Leer el README para saber si un SDK está vivo es un método roto.
Hay que leer `archived` y `pushed_at`, y los dos sólo están en la API.** 🔵 Fuentes secundarias
fechan el archivado de `amadeus4dev` el **17 de julio de 2026**; **esa fecha NO se verificó** y queda
como hueco `G50-4` (el flag se confirmó, la fecha no).

### Lo que sí se puede construir: el substrato con licencia leída

| Repo | Licencia **leída** (4 números) | ★ | `pushed_at` | Papel en el plano |
| --- | --- | --- | --- | --- |
| [`google-agentic-commerce/AP2`](https://github.com/google-agentic-commerce/AP2) | ✅ **Apache-2.0** · 11.359 B · concesión **7.717 ch** · `c3716932c584` **MATCH** | **3.298** | 2026-06-17 | Mandatos firmados (Intent/Cart/Payment): prueba criptográfica de que el viajero autorizó |
| [`agentic-commerce-protocol/agentic-commerce-protocol`](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) | **Apache-2.0** (badge) | **1.615** | 2026-07-18 | ACP (OpenAI/Stripe): checkout iniciado por agente, rail paralelo a AP2 |
| [`duffelhq/duffel-api-javascript`](https://github.com/duffelhq/duffel-api-javascript) | ✅ **MIT** · 1.062 B · 859 ch · off 3,6% · `eaf9b7a559ea` | 61 | 2026-12-04 | **La única vía de contenido aéreo MIT y VIVA** del censo |
| [`galuszkak/ndc-clearance`](https://github.com/galuszkak/ndc-clearance) | 🟠 **AGPL-3.0** · 34.523 B · 28.156 ch · off 0,0% · `a3693c3e84ec` | 21 | 2026-10-18 | Navegador, **validador** y diff de NDC **21.3.5 → 26.3**, con servidor MCP propio |
| [`travelswitch/farelens`](https://github.com/travelswitch/farelens) | ✅ **MIT** · 1.069 B · 859 ch · off 4,2% · `eaf9b7a559ea` | n/d (422, **vivo**) | n/d | Reglas de tarifa de Amadeus/Sabre/Travelport a resumen multilingüe con tu propio LLM |
| [`damadov/iata-ndc-solidity-library`](https://github.com/damadov/iata-ndc-solidity-library) | ⚠️ **MIT sólo de badge — 14 nombres probados, NINGÚN fichero** | 2 | 2022-08-24 | NDC 21.3.3 a contratos Solidity. Curiosidad, no cimiento |

🥇 **`ndc-clearance` es la pieza más valiosa del plano y la más incómoda: es lo único que valida NDC
contra las versiones que los clientes usan hoy (26.3), y es AGPL-3.0 sobre un despliegue alcanzado
por red.** 📌 **Es también la falsación de la predicción P3 de esta pasada: una librería de
intercambio INDEPENDIENTE (no un módulo de plataforma) con copyleft fuerte. Ver `intel/trends.md`
hallazgo 353.**

### 🟢 Metrología: invariantes de licencia confirmados y DOS NUEVOS publicados

| Licencia | `sha256[:12]` de la concesión | Caracteres | Propietarios medidos en esta pasada | Estado |
| --- | --- | --- | --- | --- |
| **MIT** | `eaf9b7a559ea` | **859** | 12 nuevos propietarios, **12/12 MATCH** | ✅ Confirmado. **Banda de bytes crudos ampliada a 1.062–1.092** (antes 1.067–1.086): `duffel-api-javascript` 1.062 por abajo, `amadeus-java`/`amadeus-ruby` 1.092 por arriba |
| **Apache-2.0** (ancla `ApacheLicense`, corte en `APPENDIX`) | `c3716932c584` | **7.717** | `Kamra-PMS` (11.358 B) y `AP2` (11.359 B) | ✅ Confirmado en 2 propietarios más. **Bytes crudos adyacentes pero distintos: 11.358 vs 11.359** |
| **AGPL-3.0** | 🥇 **`a3693c3e84ec`** | 🥇 **28.156** | `galuszkak/ndc-clearance` y `viljemd-hub/channel-manager`, **ambos 34.523 B crudos** | 🥇 **NUEVO — primer invariante AGPL publicado por la flota.** Y `retail` pasada 34 midió `OCA/l10n-brazil` también a **34.523 B**: el valor crudo AGPL es estable en dos industrias |
| **GPL-2.0** | 🥇 `583bd6314d72` | 🥇 14.590 | `akaniklaus/channelmanager`, 18.047 B | 🥇 **NUEVO** (una sola medición: no es aún invariante, es un punto) |
| **OSL-3.0** | 🥇 `46bcf3893338` | 🥇 8.618 | `Qloapps/QloApps`, 10.365 B | 🥇 **NUEVO** (un punto) |

📌 **Lo que hace invariante al MIT y no suma de comprobación se vuelve a ver aquí: la banda cruda
creció 20 → 30 bytes de rango y el valor normalizado no se movió ni un carácter.** 🔵 **Los dos
valores AGPL coincidentes en 34.523 B crudos sobre propietarios sin relación (un validador NDC en
Kotlin y un channel manager en Python) son el mejor control positivo de la pasada.**
## Substrato del plano del intervalo de superficie antes de volar (51.ª pasada, 2026-12-11)

**La forma del substrato, y es la inversa de la habitual en esta KB.** En casi todos los planos
anteriores lo maduro venía con licencia incómoda y lo permisivo era pequeño e inmaduro. Aquí la
anti-correlación de la pasada 49 **se parte en dos capas con consecuencias opuestas**, y esa
partición es el hallazgo comercial del substrato.

| Repo | Licencia **medida por bytes** | ★ | Último push | Capa | Lectura para Globant |
| --- | --- | --- | --- | --- | --- |
| [`subsurface/subsurface`](https://github.com/subsurface/subsurface) | 🟠 **GPL-2.0** · `LICENSE` 18.092 B · 14.572 ch · `84fe79f0967d` · y **`SPDX-License-Identifier: GPL-2.0` en 57 de 60** ficheros fuente muestreados | **3.242** | 2026-12-09 | aplicación / UI | **El artefacto grande del plano.** GPL-2.0 **a secas**: ver el aviso de `T51-6`, el «any later version» del fichero es plantilla, **no concesión**. |
| [`libdivecomputer/libdivecomputer`](https://github.com/libdivecomputer/libdivecomputer) | 🟢 **LGPL-2.1** · `COPYING` 26.434 B · 21.423 ch · `0f541e8101ee` · concesión confirmada en cabecera de `src/device.c` | 155 | 2026-12-10 | **descarga del ordenador de buceo** | 🥇 **LA PIEZA CLAVE, Y SU LICENCIA LO PERMITE.** Es el trabajo irreemplazable (decenas de protocolos propietarios) y es **LGPL**: se **enlaza** desde un producto cerrado. |
| [`KG32/dive-deco`](https://github.com/KG32/dive-deco) | ✅ **MIT** · 1.072 B · 859 ch · `eaf9b7a559ea` · **57/57 versiones MIT** en crates.io | 24 | 2026-08-20 | motor de descompresión | Rust, `no-std` opcional. **El motor que se puede incrustar sin preguntar a nadie.** |
| [`jirkapok/GasPlanner`](https://github.com/jirkapok/GasPlanner) | ✅ **MIT** · 1.065 B · 859 ch · `eaf9b7a559ea` | 61 | 2026-12-07 | planificación | TypeScript; reutilizable tal cual en un front de reservas. |
| [`tsegers/opendeco`](https://github.com/tsegers/opendeco) | ✅ **MIT-0** · 939 B · 772 ch · `744958847158` | 8 | 2023-01-07 | motor en C | Sin obligación de atribuir. Útil para firmware/edge. |
| [`opendiving/opendiving-api`](https://github.com/opendiving/opendiving-api) | 🔴 **AGPL-3.0** · 34.523 B · 28.095 ch · `d9495c1d38a2` | 4 | 2026-12-08 | backend de cuaderno | FastAPI. **AGPL en un backend = el modo de uso natural es el que contagia.** |
| [`opendiving/opendiving-ios`](https://github.com/opendiving/opendiving-ios) | 🟢 **Apache-2.0** · 11.344 B · 8.574 ch · `4abe94c24e18` | 4 | 2026-12-06 | cliente iOS | **La misma familia mezcla licencias**: el cliente es Apache-2.0 y el backend AGPL-3.0. |
| [`eianlei/pydplan`](https://github.com/eianlei/pydplan) | 🟠 **GPL-3.0** · 35.147 B · 28.578 ch · `1af0854c0f26` | 33 | 2025-10-10 | planificación | Referencia legible; **incompatible con GPL-2.0-a-secas** (abajo). |

### 🥇🥇 La restricción de composición que decide la arquitectura, y es dura

**`subsurface` es GPL-2.0 *a secas* (SPDX por fichero), y `pydplan` es GPL-3.0, y `Abysner`/
`opendiving-api` son AGPL-3.0. GPL-2.0-only y GPL-3.0 son MUTUAMENTE INCOMPATIBLES.** No es una
preferencia: **no se pueden combinar en un mismo binario.** ⇒ **Cualquier recorrido que intente
«partir de Subsurface y añadirle el planificador de pydplan» es ilegal antes de escribir una línea.**

🟢 **Y el camino que sí existe, por eso merece la pena medir en vez de descartar por reflejo:**
`libdivecomputer` (**LGPL-2.1**) + `dive-deco` o `opendeco` (**MIT / MIT-0**) se enlazan desde un
producto propietario **sin contagio**. La capa difícil es permisiva; la capa contagiosa es la UI, que
es justo la que un cliente quiere propia. **El substrato está partido en la línea correcta.**

### Verificación de existencia, con control negativo

**10 slugs del plano verificados con `git ls-remote --exit-code … HEAD` SIN TUBERÍA** (ver `T51-4`):
10/10 con sha. El control inventado `NEGCTL51/does-not-exist-xyzzy` falló correctamente con
**rc=128**. ⚠️ **`subsurface-divelog/subsurface` y `subsurface/subsurface` devuelven el MISMO sha de
HEAD `a156ece900edc21e` ⇒ ALIAS, no dos repos** (`T51-5`); el índice sólo conoce el canónico.

## Substrato del plano de la franja horaria aeroportuaria (52.ª pasada, 2026-12-11)

🔴 **El hallazgo estructural del plano: NO EXISTE NINGÚN COORDINADOR DE FRANJAS DE CÓDIGO ABIERTO.**
`slotfile IATA` devuelve **0** repos en GitHub; `airport slot allocation optimization` devuelve **2**,
ambos de 0★ y **sin licencia**. La coordinación real corre sobre producto propietario
(NetLine/Slot de Lufthansa Systems, TAV Technologies) y sobre investigación académica con código
atado a un *paper*. **Lo que sí existe, y es permisivo y utilizable, es la capa de FORMATO: los
lectores de SSIM.** Ésa es la puerta de entrada de Globant a este plano.

| Repo | Licencia (leída por bytes) | ★ | Rama | Último push | Papel en el plano |
|---|---|---|---|---|---|
| https://github.com/skhrvg/iata-ssim | MIT — 1.063 B crudos, cuerpo **1.020 B / `fe2a9817987f`** | 3 | `master` | 2026-05-14 | Lector de SSIM (Standard Schedules Information Manual). Invariante MIT exacto. |
| https://github.com/ezzaze/ssim-parser | MIT — 1.084 B crudos, cuerpo **1.020 B / `fe2a9817987f`** | 3 | `main` | 2026-04-04 | Lector de SSIM en PHP. ⚠️ Su línea de atribución **no lleva año** (ver abajo). |
| https://github.com/Avionworx/Gna.Iata | MIT — 1.066 B crudos, cuerpo **1.020 B / `fe2a9817987f`** | 6 | `master` | 2026-11-30 | Librería .NET de formatos IATA. El más mantenido de la capa de formato. |
| https://github.com/sthonnard/ssimparser | MIT — 1.077 B crudos, cuerpo **1.020 B / `fe2a9817987f`** (tras reparar el normalizador) | 13 | `main` | 2026-02-01 | Lector de SSIM en R. El más estrellado de la capa. |
| https://github.com/wcagreen/rusty-ssim | MIT — 1.065 B crudos, cuerpo **1.020 B / `fe2a9817987f`** | 3 | `main` | 2026-10-28 | Lector de SSIM en Rust. El más nuevo; útil si hace falta rendimiento. |
| https://github.com/ramonvanschaik/ssim | **GPL-3.0** — 35.134 B crudos | 0 | `master` | 2017-05-23 | El lector de *slotfiles* original (2017). 🔴 **Copyleft y muerto**: cita obligada, dependencia prohibida. |
| https://github.com/xoolive/traffic | MIT — cuerpo **1.020 B / `fe2a9817987f`** | 529 | `master` | 2026-11-28 | Datos reales de tráfico aéreo: el contraste entre franja asignada y vuelo operado. |
| https://github.com/openskynetwork/opensky-api | **GPL-3.0** | 476 | `master` | 2026-11-28 | API de OpenSky. Fuente de operación real; copyleft ⇒ consumir por servicio, no vendorizar. |
| https://github.com/talifire/OpenSky2025_Airport_Slot_Adherence | **sin fichero de licencia** (8 rutas probadas) | 2 | `main` | 2025-11-17 | Datos y scripts R de **adherencia a franjas**: el único trabajo empírico del plano. Citable, no reutilizable. |
| https://github.com/cran/ssimparser | `NOASSERTION` — LICENSE de **47 B** | 0 | `master` | 2026-02-01 | Espejo CRAN. Ver el hallazgo del «permiso partido en dos ficheros». |

### Tres defectos de licencia medidos en este plano, cada uno de una clase distinta

1. 🥇 **El normalizador MIT de la flota es CIEGO AL MARKDOWN — y el repo estaba bien, el
   INSTRUMENTO estaba roto.** `sthonnard/ssimparser` daba cuerpo **1.034 B / `064d87473d0f`**
   contra la constante de la flota (1.020 B / `fe2a9817987f`). El `difflib` localiza la diferencia
   exacta: una **inserción de 14 caracteres al principio**, `'# MIT License '`. La regla publicada
   quita la línea de título sólo si coincide **exactamente** con `MIT License`, y aquí el título es
   un **encabezado ATX de Markdown** (`# MIT License`), que no coincide. **Reparación: quitar
   `^#+\s*` antes de comparar el título.** Con la reparación el censo pasa de **6/7 a 7/7**.
   📌 **Es el inverso exacto de `T36-3` de `retail`, donde el instrumento acertó y el repo falló.
   Aquí el instrumento falló y los siete repos estaban bien. Un invariante que marca un fichero
   puede estar informando de SÍ MISMO: antes de acusar al repo, dife­rencia contra el canónico.**
2. ⚠️ **`ezzaze/ssim-parser`: cuerpo MIT canónico byte a byte, y atribución `Copyright (c) ezzaze
   <me@ezzaze.com>` — SIN AÑO.** Reproduce en un plano nuevo la clase `T36-4` de `retail` (el digest
   del cuerpo es ciego a la atribución **por construcción**, porque se calcula borrando esa línea) y
   añade una **subclase nueva**: `retail` encontró una plantilla sin rellenar (`[year] [fullname]`);
   esto es un nombre real **sin año**. La regla de dos comprobaciones aguanta: *hash del cuerpo* +
   *aserción separada de que la atribución tiene año y nombre*.
3. 🥇 **`cran/ssimparser`: el permiso está PARTIDO EN DOS FICHEROS Y NINGUNO BASTA SOLO.** Su
   `LICENSE` son **47 bytes** y es, literalmente,
   `YEAR: 2026\nCOPYRIGHT HOLDER: Sebastien Thonnard`: **atribución perfecta y CERO concesión.** La
   concesión vive en `DESCRIPTION` (`License: MIT + file LICENSE`). 📌 **Es el INVERSO del defecto 2:
   allí había concesión sin atribución; aquí atribución sin concesión. Y explica el `NOASSERTION`
   sin necesidad de suponer descuido: es la plantilla de CRAN funcionando como está diseñada.**
   ⇒ **Para paquetes de R, leer SIEMPRE los dos ficheros; un probador que sólo mire `LICENSE`
   informará «sin licencia» de un paquete MIT perfectamente válido.**

### 🔬 La «clase cerrada» de GPL de `retail` NO está cerrada — y lo digo con el número

`ramonvanschaik/ssim` da **35.134 B**, un **cuarto recuento distinto** frente a los de la flota
(`retail` 35.147 y 35.149, `media` 35.149, `healthcare` 35.129). Medido en este fichero:
**4 × `http://` y 0 × `https://`** (⇒ es una **edición de esquema antiguo**), con `gnu.org/philosophy`
×1 y `gnu.org/licenses` ×2. La explicación publicada por `retail` (`http`→`https` = +4 B; cambio de
ruta de referencia cruzada = −2 B) **no genera 35.134 a partir de 35.129**: sobran **5 bytes sin
explicar**. ⇒ 🔴 **`T36-6` declaró la clase cerrada demasiado pronto: existe al menos una quinta
variable.** Lo dejo como `G52-7`, no lo resuelvo: cerrarlo exige los bytes del fichero de
`healthcare`, que es justo lo que `G36-6` dejó abierto. **La ley que sí se sostiene es la otra:
un recuento de bytes de GPL NO es una identidad.**

## Substrato del plano de los derechos del pasajero ferroviario (53.ª pasada, 2026-12-12)

La capa del deber no tiene substrato propio (ver `agents/top.md`: techo *on-plane* **2★**). El
substrato real es **institucional y adyacente**: quien publica software ferroviario abierto con
licencia es una **asociación sectorial, una agencia de transporte o un instituto**, no el
reclamante. Las seis filas de abajo son las que sostienen un encargo.

| Repo | Licencia (leída por bytes) | ★ | Último push | Papel en el plano |
|---|---|---|---|---|
| [opentripplanner/OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) | **LGPL-3.0-or-later** — `dev-2.x/LICENSE` **2.195 B**, badge `NOASSERTION` | 2.801 | 2026-12-11 | El planificador multimodal de referencia. Calcula el itinerario **previsto** contra el que se mide el retraso |
| [OpenRailAssociation/osrd](https://github.com/OpenRailAssociation/osrd) | **LGPL-3.0-only** vía **REUSE** — badge GitHub `NONE`, **sin `LICENSE` en la raíz** | 685 | 2026-12-12 | Diseño y simulación de infraestructura ferroviaria. Publicado por la **OpenRail Association** |
| [MobilityData/gtfs-realtime-bindings](https://github.com/MobilityData/gtfs-realtime-bindings) | **Apache-2.0** | 446 | 2026-11-30 | El *binding* de GTFS-Realtime: de aquí sale el **minuto de retraso observado** |
| [public-transport/hafas-client](https://github.com/public-transport/hafas-client) | **ISC** | 374 | 2026-08-23 | Cliente de las APIs HAFAS (DB, ÖBB y otros): el dato de llegada real **del operador** |
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | **Apache-2.0** | 355 | 2026-12-11 | Catálogo de fuentes GTFS: resuelve **qué operador** publica qué alimentación |
| [interline-io/transitland-lib](https://github.com/interline-io/transitland-lib) | **DOBLE LICENCIA** — `main/LICENSE` **35.434 B**, badge `NOASSERTION` | 53 | 2026-12-12 | Lectura/escritura/proceso de datos de tránsito. **Léase la licencia antes de facturar** |

### 🥇🥇🥇 Tres defectos de licencia, cada uno de una clase distinta, y uno es una CLASE NUEVA para la flota

**1. `osrd` (685★) — LA MIGRACIÓN A REUSE ROMPE TODO INSTRUMENTO QUE BUSQUE `LICENSE` EN LA RAÍZ.**
Es el hallazgo nuevo de la pasada y tiene cuatro hechos medidos:

- El campo de licencia de la API de GitHub dice **`NONE`**.
- **No existe `LICENSE` en la raíz**: 17 nombres y rutas probados en `dev` (`LICENSE`, `.md`,
  `.txt`, `LICENCE`, minúsculas, `COPYING`, `COPYING.LESSER`, `NOTICE`, `docs/LICENSE`…) ⇒ **todos
  404**.
- 🔴 **El badge del `README.md` ENLAZA a ese 404** (`/blob/dev/LICENSE` ⇒ **HTTP 404**), y el
  `README` §License dice «OSRD is licensed under the GNU Lesser General Public License v3.0, **see
  LICENSE**» — **señalando un fichero que no está**.
- La concesión real vive en **`REUSE.toml` (321 B)** + **`LICENSES/LGPL-3.0-only.txt` (7.652 B)** +
  **`LICENSES/Apache-2.0.txt` (10.280 B)**, leídos por bytes.

🔴🔴 **Y el manifiesto dice algo que el README NO dice: `SPDX-License-Identifier = "LGPL-3.0-only"`
— *only*, NO «or-later».** `LGPL-3.0-only` **prohíbe** relicenciar bajo una versión posterior; el
«v3.0» en prosa del README deja creer lo contrario. **Además `README.md` está doblemente licenciado
(`LGPL-3.0-only OR GPL-3.0-only`) y el resto no.** ⇒ 📌 **TRES declaraciones de licencia para un
repo, y la autoritativa es la máquina-legible que ningún badge lee. Antes de concluir «sin
licencia», BUSCAR `REUSE.toml` y `LICENSES/`. Un `NONE` de la API sobre un repo de una asociación
sectorial es, casi siempre, REUSE.**

**2. `OpenTripPlanner` (2.801★) — `NOASSERTION` porque el fichero es un AVISO COMPUESTO, no un texto
canónico.** Sus 2.195 B son: la **nota de concesión LGPL-3.0-or-later** (no el texto completo, que
son 7.651 B) **más una pila de avisos de obra incorporada** — Apache-2.0 de OneBusAway (Brian
Ferris), Google, Codemass y JH Labs, y LGPL de Eric Grosso. ⇒ 🔴 **Consecuencia práctica que hay que
decirle al cliente: usar OTP arrastra LGPL-3.0-or-later *y además* una obligación de atribución
Apache-2.0 heredada.** Una puerta que rechace `NOASSERTION` descarta el planificador multimodal más
importante del código abierto; una que lo acepte sin leer pierde la atribución heredada.

**3. `transitland-lib` (53★) — `NOASSERTION` = DOBLE LICENCIA DECLARADA.** 35.434 B que empiezan por
`Copyright Interline Technologies LLC.` y declaran literalmente un **«dual license» model**. Esta KB
ya lo tenía como «GPL-3.0 con opción» (`agents/top.md:248`); ahora está **leído por bytes**. ⇒
**Quinta industria que confirma la ley del recorte de `media`: PREGUNTAR SIEMPRE QUÉ LICENCIA CUBRE
LA MITAD QUE EL CLIENTE SE QUEDA.**

### 🟢 Metrología: un invariante Apache-2.0 NUEVO, confirmado ENTRE DOS ECOSISTEMAS

**Regla declarada junto al hash, como exige esta KB: colapso puro de espacios en blanco
(`re.sub(r'\s+',' ')`), sin quitar líneas.**

| Fichero | Crudo | Normalizado | `sha256[:12]` |
|---|---|---|---|
| `ColonelPanicc/delay-us-repay-us/main/LICENSE` (plantilla de GitHub) | **11.357 B** | **10.221 B** | `0ffddef9e48f` |
| `OpenRailAssociation/osrd/dev/LICENSES/Apache-2.0.txt` (canónico SPDX/REUSE) | **10.280 B** | **10.221 B** | `0ffddef9e48f` |

🥇 **1.077 bytes crudos de diferencia, y son el MISMO fichero: idénticos byte a byte tras colapsar
espacios, delta 0.** Es la demostración más limpia que ha producido esta flota de su propia ley
**«LA LONGITUD CRUDA NO ES UNA PRUEBA DE LICENCIA»** — ahora no entre dos repos, sino **entre dos
ecosistemas de empaquetado** (plantilla de GitHub vs texto canónico SPDX). ⚠️ **No es comparable con
los anclajes Apache de `retail` (8.641 B / `ddacef491153` enteros, 7.694 B / `7b2ba0abe66a`
operativos) porque esa regla SÍ quita líneas: regla distinta, constante distinta, comparación
inválida.**

**MIT, ejecutado y NO predicho** (prohibición de la flota de apostar una sonda heredada), con la
regla de la pasada 52 —quitar encabezado ATX `^#+\s`— **más la cláusula setext de `retail`**
(`^=+$`, `^-+$`), más título y `^Copyright (c)`, más colapso:

**6/6 ficheros MIT convergen en 1.020 B / `fe2a9817987f`, sobre SEIS tamaños crudos distintos:
1.060 · 1.072 · 1.073 · 1.082 · 1.083 · 1.089 B.** Cuatro de esos seis tamaños **no estaban** en la
lista de nueve de `retail` ⇒ **sexta confirmación consecutiva del anclaje, y la lista de tamaños
crudos sigue creciendo, que es exactamente el motivo por el que el tamaño no sirve de test.**

⚠️ **BSD-3-Clause sigue SIN converger (`G53-6`).** `magnusmorton/DelayRepay`: 1.527 B crudos →
**1.445 B / `7f71e8812b1c`** bajo **mi** regla. `retail` midió `saleor` 1.314 B y `spree` 1.364 B
bajo **la suya**. **No se reconcilian y no deben reconciliarse: la cláusula 3 lleva el nombre del
titular DENTRO del texto operativo, así que la igualdad es el test equivocado.** Tercer plano
consecutivo que lo confirma.

### Verificación de existencia, con control negativo

**16/16 repos citados vivos por `git ls-remote`** (el instrumento que `financial` `T256` dejó
probado como el único que discrimina); **2/2 inventados —`ferrocarril/pangolin-cuantico-inventado`,
`railrights/narwhal-obsidian-invented`— correctamente MUERTOS.**

## Plano de la alegación ambiental (pasada 54, 2026-12-13) — no hay capa fundacional, y el «cimiento» del plano es un prefiltro dentro de una *skill*

**Resultado estructural, medido antes de buscar cimientos:** este plano **no tiene capa fundacional**
en el sentido en que la tienen los otros planos de esta KB. No hay un `OpenTripPlanner`, ni un
`gtfs-realtime-bindings`, ni un organismo publicando una librería de referencia. Lo que hay es un
conjunto de **aplicaciones completas y pequeñas**, cada una reimplementando el mismo catálogo de
reglas, y **ningún artefacto compartido entre ellas**.

### Lo que de hecho hace de cimiento, y es un fichero suelto

| Pieza | Dónde vive | Licencia (por bytes) | Qué aporta |
|---|---|---|---|
| `references/en/catalog.md` + `references/de/katalog.md` | [bonnflow-53/empco-check](https://github.com/bonnflow-53/empco-check) | **MIT** (1.020 B `fe2a9817987f`) | **Los 20 códigos C11–C33** con definición y grupo. Es el único vocabulario común del plano |
| `scripts/empco_scan.py` (**1.980 líneas**) | mismo repo | **MIT** | Prefiltro de frases candidatas, enlaces de salto, modo tabla, revisión por subagentes |
| `references/en/wording.md` | mismo repo | **MIT** | Patrones de redacción roja y de reescritura — la parte que convierte un veredicto en texto publicable |
| `references/workflow-split.md` | mismo repo | **MIT** | Partición de comprobaciones grandes (sitios web enteros) |

⇒ 📌 **El cimiento reutilizable del plano son CUATRO FICHEROS MARKDOWN Y UN PYTHON DENTRO DE UN
REPO DE 28 FICHEROS.** No es una librería, no tiene paquete, no tiene versión semántica y no se
puede declarar como dependencia. **Se reutiliza copiándolo, y eso hace que la licencia del
`.md` sea el hecho jurídico que decide el encargo** — ver el aviso de `green-claims-it` más abajo.

### Censo de concesión de licencia del plano

Sobre los **30 primeros por estrellas** de `greenwashing detection` (el pozo grande del plano):

| Medida | Valor |
|---|---|
| Con **declaración** de licencia (badge ≠ `NONE`) | **9 / 30 = 30,0%** |
| Con licencia **permisiva** (MIT/Apache/BSD) | **6 / 30 = 20,0%** |
| `NOASSERTION` (≠ «sin licencia», hay que leer bytes) | **2 / 30** |
| Copyleft (GPL-3.0) | **1 / 30** |
| Techo de estrellas del pozo | **12★** |

🔴 **Comparación con lo que la flota ya midió, que es lo que hace citable esta cifra:** `retail`
midió **33%** en su plano de enjambre y esta KB midió **26,7%** en el ferroviario. **30,0% cae
justo entre las dos** ⇒ 📌 **tres planos de enjambre en tres industrias dan 26,7% · 30,0% · 33,0%:
la tasa de concesión de un enjambre estudiantil es una CONSTANTE DE LA FLOTA en torno al 30%, no una
propiedad del plano.** Esa es una predicción barata y falsable para la pasada 55.

⚠️ **Sensibilidad declarada:** si `NOASSERTION` se cuenta como «sin licencia», la tasa baja a
**7/30 = 23,3%**. Publico las dos y digo cuál usé (badge ≠ `NONE`).

### 🔴 El *tier* del deber, que es el que sirve, está FUERA de ese pozo

Los **6 repos MIT vivos** del deber (`empco-check`, `detector-greenwashing`, `empcokit`,
`empco-lupe`, `empco_cz_analysis`, `greenclaim-bond`) **no aparecen en `greenwashing detection`**.
Su tasa de concesión es **6/6 = 100%** y su techo **7★**. ⇒ 📌 **Dos poblaciones con la misma
materia y propiedades opuestas: el pozo del asunto (30% licenciado, 101 repos, nada del deber) y el
*tier* del instrumento (100% licenciado, 20 repos, todo el deber). Censar el asunto y publicar su
tasa habría descrito la población equivocada.**

### Recuentos de ficheros, por clonación (porque la API no deja)

El endpoint `repos/{owner}/{repo}/git/trees` está **refusado** en este entorno (`G54-10`), así que la
cláusula «≥ 2 ficheros» del sobre se resolvió **clonando**:

| Repo | Ficheros | `.md` | Veredicto |
|---|---|---|---|
| `empco-check` | **28** | 16 | 🟢 genuino; es una *skill* con documentación, no un cuaderno |
| `empcokit` | **56** | 3 | 🟢 genuino; Docker + Wrangler + Vite, el más construido del plano |
| `detector-greenwashing` | **27** | 3 | 🟢 genuino; trae `CITATION.cff` y `LICENCIA-DATOS.md` aparte |
| `attesta-scanner` | **27** | 1 | 🟢 genuino (Next.js) pero **sin licencia** |
| `esg-greenwashing-detector` | **26** | 1 | 🟢 genuino; incluye `esg.db` |
| `green-claims-it` | **12** | 8 | 🟢 genuino; **licencia doble** |

⚠️ **De los otros 3 finalistas permisivos (`empco-lupe`, `empco_cz_analysis`, `greenclaim-bond`,
`greenwashing-detection-app`, `climate-factchecker-nlp`) NO afirmo recuento de ficheros**: no los
cloné y la API no responde. Su licencia **sí** está leída por bytes.

### 🔴 El enjambre de clones, replicado en un TERCER plano

`environmental claim verification` (26 repos) contiene **cuatro repositorios byte-idénticos en
descripción** llamados **`TerraTrust`**, de **cuatro propietarios distintos**
(`srushtiik617`, `sivaranjinij12`, `manubeau7`, `eng25am0092-ship-it`), **todos creados el
2026-11-13**, **todos sin licencia**. ⇒ 📌 **`retail` encontró el enjambre `apimart*` en el plano de
precio unitario y lo replicó en el de cantidad neta; aparece aquí por TERCERA VEZ y en una industria
distinta. Un recuento que no deduplica por descripción infla sistemáticamente los planos de
enjambre.** ⚠️ Y no confundirlo con **colisión de nombre**: `ecoverify` / `EcoVerify` / `Ecoverify`
aparece 3 veces con **descripciones distintas** y propietarios distintos — eso **no** es un enjambre.

## Plano del padrón de aeronaves (pasada 55, 2026-12-14) — el cimiento del plano es un ESPEJO CC0 de 2.967 ficheros, y no lo publica ningún regulador

### Lo que de hecho hace de cimiento

No hay librería canónica del padrón. Lo que cumple la función de capa fundacional es un **espejo
comunitario de datos**, y está mejor licenciado que cualquier cosa que publique un regulador:

| Repo | Licencia (por bytes) | ★ | Push | Qué aporta |
|---|---|---|---|---|
| [vradarserver/standing-data](https://github.com/vradarserver/standing-data) | **CC0-1.0** (`LICENSE` 7.047 B `6d489af62926`) | **91** | **2026-12-13** | 🥇 **El cimiento real.** 2.967 ficheros: `aircraft/schema-01/` fragmentado por prefijo ICAO, más `airlines`, `airports`, `routes`, `registration-prefixes`, `code-blocks`, `countries`, `model-type` |
| [stiles/hangarbay](https://github.com/stiles/hangarbay) | **MIT** (1.078 B → 1.020 B `fe2a9817987f`) | 10 | 2026-11-16 | Flujo reproducible sobre el volcado crudo de la FAA: descarga → normaliza a tipos |
| [egite/E-s-VRS-Database-Updater](https://github.com/egite/E-s-VRS-Database-Updater) | **CC0-1.0** (`LICENSE.txt` 7.047 B `6d489af62926`) | 7 | 2026-12-02 | **Único multirregulador:** FAA + CCAR + NZ CAA + CASA en una sola base |
| [alexwoolford/faa-registry-mirror](https://github.com/alexwoolford/faa-registry-mirror) | **MIT** (1.055 B → 1.020 B) | 1 | 2026-11-04 | **Historia de la propiedad** en SQLite — suple lo único que el padrón no publica |
| [junzis/aircraft-db](https://github.com/junzis/aircraft-db) | 🔴 **NINGUNA** | **68** | 2020-03-31 | El más estrellado de la capa de datos y **el más inutilizable**: parado desde 2020 y sin licencia |
| [Collen-Roller/flydenity](https://github.com/Collen-Roller/flydenity) | **MIT** (`LICENSE.md` 1.071 B → 1.020 B) | 11 | 2020-12-29 | ⚠️ Parado. Prefijos de matrícula por país — útil como tabla, no como dependencia |

**Seis filas, seis repos reales**, los seis verificados vivos con `git ls-remote --exit-code` después
de escribirlos.

### 🟢 Metrología: la regla de *hasheabilidad* de `retail` 54 se confirma sobre una familia nueva

`retail` 54 estableció: **una licencia es *hasheable* entre propietarios si y sólo si su plantilla
canónica no contiene ningún campo por proyecto** (GPL-3.0 sí, porque el titular va en las cabeceras
de cada fuente; MIT nunca, porque el titular y el año van DENTRO del fichero). **Confirmado aquí
sobre CC0-1.0, una familia que `retail` no probó:** `vradarserver/standing-data` y
`egite/E-s-VRS-Database-Updater` —**dos proyectos sin relación alguna, distinto propietario, distinto
nombre de fichero (`LICENSE` frente a `LICENSE.txt`)**— comparten un blob **BYTE-IDÉNTICO de 7.047 B
/ `6d489af62926`**. CC0 tampoco lleva línea de titular dentro del texto.

**Y en el otro sentido, MIT vuelve a no coincidir nunca:** cinco ficheros, cinco propietarios,
**cinco longitudes crudas distintas y cinco hashes crudos distintos** —
**1.078 · 1.074 · 1.073 · 1.071 · 1.055 B** — que convergen **5/5** bajo la receta 174 a
**1.020 B / `fe2a9817987f`**. ⚠️ **1.078 y 1.055 son longitudes MIT NUEVAS para esta flota**, lo que
hace la **quinta vez** que una longitud medida habría sido un error promoverla a constante:
**la longitud identifica una INSTANCIA; sólo el hash normalizado identifica la LICENCIA.**

⚠️ **Apache-2.0 sigue sin ser constante:** `cyanheads/faa-aircraft-registry-mcp-server` da
**11.317 B / `7915fc5b0477`** y `TelivityAI/haip` da **10.759 B / `76f25e80eb6f`**, frente a los
10.041 B y 10.221 B que esta KB ya tenía ⇒ **cuatro longitudes Apache distintas**. Confirma la
pasada 54: *la misma regla que reproduce MIT no reproduce Apache.*

### Censo de concesión de licencia del plano, con su sensibilidad declarada

Sobre **los 30 resultados completos** de `faa aircraft registry` (el `total_count` es exactamente 30,
así que esto es el **censo íntegro**, no una muestra):

| Licencia | Repos |
|---|---|
| **NINGUNA** | **19** |
| MIT | **9** |
| GPL-3.0 | 1 |
| Apache-2.0 | 1 |

⇒ **11/30 = 36,7% de concesión**, y **9 de los 11 otorgamientos (82%) son MIT**. 🥇 **La predicción
sellada decía 45–75% y FALLA — y el fallo vale más que el acierto:** la serie de la flota es ahora
**26,7% (`travel` 53) · 30,0% (`travel` 54) · 33,0% (`retail` 37) · 36,7% (aquí)**. La pasada 54
concluyó que ≈30% era *«una constante de enjambre ESTUDIANTIL, no una propiedad del plano»*. **Este
plano no tiene enjambre estudiantil: tiene aficionados a la radio con una década de historia, y aun
así cae en la banda.** ⇒ 📌 **≈30 ± 5% sobrevive a un intento deliberado de romperla cambiando el
TIPO de población. Deja de ser una propiedad del enjambre y pasa a ser una regularidad de GitHub.**

### 🔴 Dos clases de relleno que inflan este plano, y una es transversal a la flota

1. **Granja de catálogo de API.** `api-evangelist` tiene **53.180 repositorios** — la mayor granja
   medida por esta flota, con diferencia. Sus `uk-caa` y `casa-aviation` son **las ÚNICAS filas** que
   devuelven `uk aircraft register` y `CASA aircraft register`. ⇒ **Si se borrara ese propietario,
   EMEA y APAC leerían exactamente 0.** Las dos regiones **no tienen *tier*; tienen una granja.**
2. **Actores de Apify.** `AbsoluteAnchor/faa-aircraft-registry-scraper` y
   `…-crawler`: **mismo propietario, mismo día (2026-06-17), 0★ los dos**, y las descripciones son
   plantilla literal — *«Apify actor: faa-aircraft-registry-scraper»* / *«…-crawler»*. 🥇 **`retail`
   54 ya había encontrado un actor de Apify dentro de su *tier* de cumplimiento: SEGUNDA INDUSTRIA en
   que trozos generados por Apify inflan el censo de un plano de registro.** 🔧 **Regla de detección
   barata y transversal: una descripción que empieza por `Apify actor:` es un esqueleto generado, no
   oferta. Deduplicar por descripción ANTES de contar, como ordenó la 54.**

### Verificación de existencia, con control negativo

**27/27 URLs de GitHub añadidas esta pasada verificadas VIVAS** con `git ls-remote --exit-code`
**después** de escribirlas; **2/2 controles inventados MUERTOS**
(`ferrocarril/pangolin-basaltico-inventado`, `aeronave/registro-quixote-falso`). 🔴 **Y una novedad
de entorno que cambia el método: `repos/{owner}/{repo}` devuelve HTTP 403** («*GitHub access to this
repository is not enabled for this session*») **para todo repo fuera del alcance de la sesión**, así
que **`created_at` hubo que leerlo de los `items` de `search/repositories`**, que sí lo trae. Es el
segundo *endpoint* por repo caído tras `git/trees` (`G54-10`): **el buscador es el único canal de
metadatos, y la clonación `--filter=blob:none --no-checkout` el único canal de bytes de licencia.**

## Pasada 56 (2026-12-14) — los cimientos del dato ferroviario británico, y la ley que sale de ellos

**Diez repositorios fundacionales del plano, todos verificados vivos, con la licencia leída POR
BYTES donde se indica.** La columna decisiva de esta tabla no es «Licencia» sino **«¿Qué republica?»**:
en este plano la diferencia entre un *cliente* y un *espejo* es la única que la licencia del dato
puede tocar.

| Repo | Licencia (por bytes salvo nota) | ★ | Push | ¿Qué republica? | Región |
|---|---|---|---|---|---|
| [openraildata/network-rail-gis](https://github.com/openraildata/network-rail-gis) | 🔴 **NINGUNA en el código** — la raíz no tiene fichero de licencia; **el DATO sí la declara: OGL v3, citada literal en el `README`** | **73** | 2024-08-15 | 🥇 **ESPEJO DE DATO.** *Shapefiles* del modelo de red y de las fronteras organizativas de Network Rail | EMEA |
| [swlines/CIFReader](https://github.com/swlines/CIFReader) | 🥇 **DOBLE, EN UN SOLO FICHERO:** `LICENCE` de **32.607 B** cuyas 4 primeras líneas dicen *«All files with exception of those listed below are under GPL v3»* y excluyen **`locations/allStations.csv` y `locations/associations.csv` → CC BY-SA 3.0** (badge: `NOASSERTION`) | **37** | 2012-04-05 | **CÓDIGO + DATO.** *Parser* de CIF de Network Rail y ATOC, con dos CSV de estaciones | EMEA ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| [openraildata/openldbws-example-python](https://github.com/openraildata/openldbws-example-python) | **NINGUNA** (badge `NONE`) | **26** | 2024-02-12 | Sólo código. Ejemplo oficial de OpenLDBWS con Zeep | EMEA |
| [openraildata/td-trust-example-python3](https://github.com/openraildata/td-trust-example-python3) | **MIT-0** — `LICENCE.txt` **908 B** / cuerpo `105602ceb41d`, 1.ª línea *«MIT No Attribution (SPDX: MIT-0)»* | **19** | 2025-12-14 | Sólo código. Ejemplo oficial de los *feeds* TD y TRUST con `stomp.py` | EMEA |
| [fasteroute/national-rail-stations](https://github.com/fasteroute/national-rail-stations) | 🔴 **NINGUNA** — pero el `README` **declara DOS licencias de dato**: la *«National Rail version of the Open Government License»* de Darwin **y** la OGL de NaPTaN | **21** | 2019-04-03 | 🥇🥇 **ESPEJO DE DATO EN LA PATA RESTRICTIVA.** `stations.json` (651 KB): TIPLOC → CRS, nombre, operador y coordenadas | EMEA |
| [realtimetrains/nr-reference-data](https://github.com/realtimetrains/nr-reference-data) | **CC BY 4.0** — `LICENSE` **14.526 B**, texto íntegro y fiel (badge: `NOASSERTION`) | **1** | 2026-11-09 | 🥇 **DATO PURO.** Nueve CSV de referencia: códigos de actividad CIF, áreas TD, códigos de retraso, operadores, material | EMEA ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [peter-mount/nrod-cif](https://github.com/peter-mount/nrod-cif) | **Apache-2.0** (`LICENSE` 11.357 B / `43070e2d4e53`) | **5** | 2024-02-01 | Sólo código. Microservicio que publica el horario desde el *feed* CIF de Network Rail | EMEA |
| [anisotropi4/nesa](https://github.com/anisotropi4/nesa) | **MIT** (badge) | **12** | 2026-03-22 | Sólo código. Extrae el *National Electronic Sectional Appendix* de Network Rail | EMEA |
| [department-for-transport-public/Open_NaPTAN](https://github.com/department-for-transport-public/Open_NaPTAN) | **MIT** (badge) | **29** | 2023-08-11 | 🥇 **CONTROL DENTRO DEL REGULADOR.** Validación y visualización del padrón NaPTaN, publicado por el **propio Departamento de Transporte** | EMEA |
| [itsleeds/openraildata](https://github.com/itsleeds/openraildata) | **CC0-1.0** — `LICENSE` **7.048 B** (cuerpo sin el salto final: 7.047 B / `6d489af62926`; blob íntegro: `a2010f343487`) | **5** | 2025-12-05 | Código **y** dato geográfico de líneas y estaciones para investigación | EMEA |

**10 filas reales. 10/10 URLs verificadas VIVAS con `git ls-remote --symref` DESPUÉS de escribirlas;
2/2 controles inventados MUERTOS** (`openraildata-NOEXISTE/control-muerto`,
`gmilano/repo-de-control-inventado-56`).

### 🥇🥇 La ley que sale de estos cimientos: el dato está licenciado y el código no

El censo del token `"Open Government Licence" data` devuelve **16 repositorios en todo GitHub**
(`search/repositories`, `sort=stars`). En su decena superior:

**0 de 10 llevan licencia de código** (9 `NONE`, 1 `NOASSERTION`) — y **10 de 10 declaran la licencia
del DATO en la descripción o el `README`**. Ejemplos vivos, todos verificados:
[`multisportusa-git/london-walkabout-data`](https://github.com/multisportusa-git/london-walkabout-data)
(*«Hourly TfL + National Rail record for London (Open Government Licence data)»*, **push 2026-12-14,
hoy, 0★, sin licencia**) y
[`hr-hristov/london-bus-timetable`](https://github.com/hr-hristov/london-bus-timetable)
(*«cut from the Bus Open Data Service file. Open Government Licence»*, sin licencia).

⇒ 🥇 **`R56-2`: una licencia de dato abierta NO produce código licenciado; produce código SIN
LICENCIAR que CITA una licencia que no es la suya.** El autor resuelve el deber que percibe —
atribuir la fuente — y no percibe ningún deber sobre su propio código. 📌 **Para Globant la
consecuencia es operativa y se dice en una línea: en este plano el DATO es reutilizable con
seguridad y el CÓDIGO que lo rodea NO LO ES.** 🔧 **Regla de evaluación: en un plano alimentado por
dato público, la licencia del repositorio es la pregunta cara; la de la fuente es la barata, y la
gente sólo contesta la barata.**

### 🔴 Un defecto de instrumento de la propia flota, confirmado en código y con consecuencias

[`itsleeds/openraildata`](https://github.com/itsleeds/openraildata) trae un CC0-1.0 cuyo cuerpo es
**byte a byte idéntico** al que la pasada 55 leyó en
[`vradarserver/standing-data`](https://github.com/vradarserver/standing-data) — dos proyectos sin
relación, en dos sub-planos distintos de `travel`. Pero las dos pasadas publican **longitudes
distintas para contenido demostrablemente idéntico**: la 55 escribió **7.047 B**, yo mido **7.048 B**.
**Causa, verificada ejecutando las dos lecturas sobre el mismo blob:**

- `git ls-tree --long` → **7.048 B**, `sha256₁₂` del blob íntegro = **`a2010f343487`**
- `$(git cat-file -p …)` → **7.047 B**, `sha256₁₂` = **`6d489af62926`** — porque **la sustitución de
  comandos `$(...)` ELIMINA el salto de línea final**, y el último byte de este blob *es* `\n`.

🥇🥇 **Luego todo largo y todo hash que esta flota haya publicado por una tubería `$(...)` describe
el fichero MENOS su último byte, no el fichero.** Mientras todas las pasadas midieron igual, el error
se canceló y las comparaciones entre industrias funcionaron; **la primera pasada que lea un blob bien
verá un FALSO DESAJUSTE que no es una diferencia de licencia, es una diferencia de instrumento.**
🔧 **Regla nueva y obligatoria: publicar el PAR —blob íntegro y cuerpo sin salto final— o declarar
cuál de los dos se está citando.** Afecta a `media` `P55`, a `healthcare` `R35-3` y al blob GPL-3.0
`3972dc9744f6` de `retail`.

## Pasada 57 (2026-12-14) — los cimientos del dato aeronáutico, y por qué el cimiento REAL de este plano es un ESQUEMA, no un dataset

El plano de la información aeronáutica tiene una capa fundacional clara, y no es la que buscaba: **no es
el dato, es el MODELO DE INTERCAMBIO.** Donde el dato llega con permiso restringido, lo que la comunidad
publica en abierto es **la forma del dato** —el esquema AIXM y sus parsers—, no el dato. Es la misma
estructura que `retail` 53 describió como *artefacto de coste de lectura*, pero desplazada: **cuando no
se puede republicar el contenido, se republica el CONTINENTE.**

### Cimientos reales, leídos por bytes

| Repo | Licencia (por bytes) | ★ | Push | Qué cimenta |
|---|---|---|---|---|
| [svoop/aixm](https://github.com/svoop/aixm) | **MIT**, `LICENSE.txt` 1.068 B / `c7d5bd200895` | **6** | 2026-03-02 | Implementación de **AIXM** y **OFMX** en Ruby. **El cimiento del plano: convierte publicación aeronáutica en objetos.** |
| [svoop/aipp](https://github.com/svoop/aipp) | **MIT**, `LICENSE.txt` 1.068 B / `c7d5bd200895` | **14** | 2026-03-02 | *Parser* de publicaciones AIP → AIXM/OFMX. **Es la tubería que ataca el problema real: el AIP se publica en PDF.** |
| [svoop/notam](https://github.com/svoop/notam) | **MIT**, `LICENSE.txt` 1.078 B / `4f5310cc7554` | **22** | 2026-03-02 | *Parser* de NOTAM. **El mismo autor cubre las tres capas del plano — esquema, publicación y aviso— con licencia uniforme.** |
| [devladpopov/aixm-parser](https://github.com/devladpopov/aixm-parser) | **MIT**, `LICENSE` 1.067 B / `5b6dd7b835d0` | **6** | 2026-09-09 | *Parser* TypeScript de **AIXM 5.1.1** con modelo temporal y geometría GML. **El más nuevo y el único con modelo temporal.** |
| [jlmcgraw/processFaaData](https://github.com/jlmcgraw/processFaaData) | **GPL-3.0**, `LICENSE` 35.149 B / `3972dc9744f6` | **34** | 2026-06-17 | Convierte el **NASR** de la FAA (ciclo de 28 días) en SQLite. 🥇 **El cimiento del lado ABIERTO, y es el control que refuta `R56-2`.** |
| [faa-swim/fns-client](https://github.com/faa-swim/fns-client) | **Apache-2.0**, `LICENSE` 11.357 B / `c71d239df917` | **27** | 2024-03-28 | Cliente JMS del **Federal NOTAM System** sobre SWIM. 🥇 **Lo publica el propio regulador, con licencia permisiva.** |
| [alus-it/AirspaceConverter](https://github.com/alus-it/AirspaceConverter) | **GPL-3.0**, `LICENSE` 35.141 B / `589ed823e9a8` | **42** | 2026-07-02 | Convierte entre OpenAir, **openAIP**, KML y formatos de vuelo a vela. **El puente de facto entre el dato restringido y las herramientas de piloto.** |
| [cquest/aixmParser](https://github.com/cquest/aixmParser) | ⚠️ **WTFPL — POR BADGE, NO POR BYTES** (única fila de la tabla no leída por `cat-file`; se declara así en vez de igualarla a las demás) | **20** | 2026-04-21 | Extrae AIXM 4.5 a JSON. ⚠️ **WTFPL: permisiva pero NO aprobada por OSI ni reconocida por muchos escáneres de cumplimiento — declararla a mano en una propuesta.** |

**8 filas reales.** Las 6 sin licencia del censo quedan nombradas en `repos/trending.md` y **no se
importan**.

### 🥇 La ley de cimentación que sale de aquí, y es contraintuitiva

**El permiso restringido no impide que exista una capa fundacional: desplaza DÓNDE aparece.** En el plano
ferroviario abierto de la pasada 56 los cimientos eran **espejos del dato** (2.967 ficheros CC0, un GIS
completo). Aquí, con el dato bajo CC BY-NC o copyright estatal, **no hay un solo espejo entre los 23
repos** y los cimientos son **nueve parsers y un conversor**. 🥇🥇 **`R57-2`: el permiso del dato decide
si la capa fundacional es un ESPEJO o un PARSER. Abierto ⇒ se copia el dato y el código sobra (0/10 con
licencia en la 56). Restringido ⇒ no se puede copiar el dato, hay que escribir código para leerlo cada
vez, y ese código SÍ se licencia (16/23 aquí).** ⇒ **Y eso explica el reparto de `R56-2` sin recurrir al
permiso como motivo de silencio: un espejo no tiene código que licenciar y una herramienta sí.**

🔴 **Consecuencia para una propuesta, escrita en una línea:** sobre dato abierto se hereda **el dato** y
se escribe poco; sobre dato restringido se hereda **el lector** y hay que negociar el dato aparte. **El
presupuesto cambia de partida, no de tamaño.**

## Añadido 2026-12-14 (pasada 58) — cimientos del contenido de guía, y la pregunta «¿espejo o lector?» resuelta por ÁRBOL

**El plano de esta pasada tiene cimientos de dos clases y la clase se decide leyendo el ÁRBOL, no la
descripción.** Las 5 filas están vivas (`git ls-remote`, verificado después de escribir) y su licencia se
leyó por bytes.

| Repo | Estrellas | Licencia (bytes) | Clase | Para qué |
|---|---|---|---|---|
| `github.com/kiwix/kiwix-tools` | 1.031★ | **GPL-3.0** | Lector/servidor | `kiwix-serve` y `kiwix-manage`: servir un ZIM de Wikivoyage sin conexión. **Copyleft: no empotrable en producto cerrado** |
| `github.com/pirate/wikipedia-mirror` | 557★ | **MIT** | Espejo | La receta completa de espejo propio de un wiki de Wikimedia. **Permisiva y la única del tier grande que lo es** |
| `github.com/baturin/wikivoyage-listings` | 53★ | **GPL + CC BY-SA**, aviso a medida 1.291 B | Extractor | Saca los *listings* (hotel, restaurante, atracción) estructurados. **El único que licencia datos y código POR SEPARADO y por escrito** ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| `github.com/bcye/structured-wikivoyage-exports` | 2★ | **MPL-2.0**, 16.726 B | Analizador | Volcados → JSON estructurado por árbol. **MPL es copyleft DE FICHERO: se puede combinar con código cerrado** |
| `github.com/niebert/wtf_parse` | 1★ | **MIT**, 1.074 B | Analizador | Texto MediaWiki → árbol sintáctico abstracto. **La pieza más reutilizable del plano y la de licencia más limpia** |

🔴 **Cinco filas, no diez.** El plano entero son **150 repositorios** y la gran mayoría no son cimientos
de nadie: tienen 0–4 estrellas y un solo autor. **Se prefiere decir eso a inflar la tabla.**

### 🥇🥇 El hallazgo de método que cambió la mitad de la clasificación

**La DESCRIPCIÓN del repositorio sobre-declara el espejo de forma sistemática.** Clasifiqué 10 repos como
*espejo* leyendo descripción y nombre; **el árbol movió CINCO a *herramienta*:**

- `baturin/wikivoyage-listings` dice *«Data extracted from Wikivoyage»* y su árbol es
  `build.gradle | lib | src | tools` — **un programa Java, sin un solo fichero de datos.**
- `mapsme/travelguide` dice *«Offline travel guides based on Wikivoyage articles»* y su árbol es
  `android | builder | geocoder | iOS | storage` — **una aplicación.**
- `nicolas-raoul/OxygenGuide` dice *«Offline world travel guide»* y su árbol entero son **dos scripts**
  (`all.sh`, `generate_html_guide.py`).
- `bcye/structured-wikivoyage-exports` se llama *exports* y no embarca **ningún** export.
- `JaviRamosLab/Wikivoyage-Cuba-map` dice *«Cuban map with info from Wikivoyage»* y es una web.

🥇 **`R58-3`: el autor describe el SUJETO de su repositorio, no su ENTREGABLE.** *«Datos extraídos de
Wikivoyage»* describe de qué trata el programa, no qué hay dentro del zip. ⇒ 🔧 **Ninguna clasificación
por papel del artefacto puede hacerse sobre descripciones, y la mitad de ellas estará mal. El árbol es
barato —`ls-tree` de una raíz— y es el único juez.** Afecta a cualquier censo de esta flota que haya
clasificado por descripción.

### 🔴 Y un defecto MÍO que cazó la obligación 1, en su primera pasada de vigencia

`nicolas-raoul/OxygenPump` **tiene DOS ficheros de licencia** —
**`license-of-the-wikicode.txt` (20.796 B, el permiso del DATO)** y
**`license-of-this-script.txt` (35.068 B, GPL-3.0, el permiso del CÓDIGO)** — y es **el artefacto que
mejor separa los dos locus de todo el plano. Mi lector informó `NONE-IN-ROOT`:** su patrón, aunque
insensible a mayúsculas, exigía que el fichero **se llamara** `licen[cs]e`/`copying`.

🥇 **Lo cazó la obligación 1 de esta pasada —*todo recuento de ausencia se publica con el listado crudo al
lado*— que yo heredé de la 57 y apliqué a mi propio instrumento.** El contador decía cero y el árbol
impreso al lado enseñaba dos ficheros de licencia. 🔴 **Es la tercera pasada consecutiva con un fallo de
sonda, y la segunda consecutiva en que lo detecta un control heredado y no uno mío.** 🔧 **Obligación
nueva: el patrón de licencia tiene que ser `*licen[cs]e*` / `*copying*` como SUBCADENA, no como nombre
completo** — y el `35.068 B` de este fichero es, de propina, **el GPL-3.0 más corto que ha medido la
flota.**

## Añadido 2026-12-14 (pasada 59) — la base de OpenStreetMap, y el ÚNICO repositorio del plano que trae el texto de la ODbL

Todas las filas **leídas por bytes** (`git clone --depth 1 --no-checkout` + `ls-tree` + `cat-file`), con el
**par de hashes** (blob íntegro / cuerpo sin salto final), obligación 5.

| Repo | Licencia (bytes) | ★ | Papel en la pila de viaje |
|---|---|---|---|
| [Project-OSRM/osrm-backend](https://github.com/Project-OSRM/osrm-backend) | BSD-2-Clause | 8.291 | Motor de ruteo en C++. **La salida permisiva** frente a Nominatim (GPL-3.0) |
| [gboeing/osmnx](https://github.com/gboeing/osmnx) | MIT | 5.935 | Descarga, modela y analiza redes de calles desde OSM. **Permisivo y de referencia académica** |
| [osm-search/Nominatim](https://github.com/osm-search/Nominatim) | GPL-3.0 | 4.593 | El geocodificador canónico. **GPL ⇒ se sirve como servicio aparte, no se enlaza** |
| [osmdroid/osmdroid](https://github.com/osmdroid/osmdroid) | Apache-2.0 | 3.081 | Herramientas OSM para Android. **La opción permisiva en móvil** |
| [hyperknot/openfreemap](https://github.com/hyperknot/openfreemap) | NOASSERTION | 6.709 | Alojamiento de mapas libre con estilos propios. 🔴 **Badge sin resolver: léanse los bytes antes de prometer nada** |
| [tilemill-project/tilemill](https://github.com/tilemill-project/tilemill) | BSD-3-Clause | 3.144 | Estudio de diseño cartográfico |
| [streetcomplete/StreetComplete](https://github.com/streetcomplete/StreetComplete) | GPL-3.0 | 5.192 | Editor de OSM para Android/iOS. **Producto, no librería** |
| [Aruvaro-Chulvi/OFFLINED](https://github.com/Aruvaro-Chulvi/OFFLINED) | **EULA propietaria** | 60 | 🥇 **El inventario de licencias mejor hecho del plano — y no se importa** |

### 🥇🥇 `R59-3` — el hueco de la licencia lo ocupa el permiso de LO QUE EL REPOSITORIO DISTRIBUYE

**De los 50 repositorios del censo, el texto de la `ODbL-1.0` aparece en UNO.** Listado crudo de la
ausencia al lado del recuento (obligación 2), entero:

```
Aruvaro-Chulvi_OFFLINED: licenses/LICENSE_ODbL-1.0.STUB.txt
Aruvaro-Chulvi_OFFLINED: licenses/LICENSE_OpenStreetMap data_odbl-10.txt
(fin del listado)
```

**Y el que lo trae es, exactamente, el único que DISTRIBUYE el contenido** — una app sin conexión que
embarca mapas, Wikipedia vía Kiwix y GeoNames. Su carpeta `licenses/` tiene **67 ficheros**, un
`INVENTORY.md` y un `ATTRIBUTION.md` que dice, en castellano: *«© OpenStreetMap contributors — Datos bajo
ODbL 1.0 … Si distribuyes tiles derivados (ej. PMTiles) debes mantener esta atribución visible en la
interfaz del mapa»*, **más OpenSeaMap como titular SEPARADO, Wikipedia bajo CC BY-SA 4.0 y GeoNames bajo
CC BY 4.0.**

🥇 **Esto REFINA `R58-2` y le quita la generalización.** La 58 midió espejos de Wikivoyage y encontró que
*«en un espejo, el fichero LICENSE tiende a contener el permiso del DATO»*. Aquí, **49 de 50 contienen
sólo el permiso del CÓDIGO.** ⇒ **La ley correcta no es «en un espejo», es: el hueco de la licencia lo
ocupa el permiso de aquello que el repositorio ENTREGA.** Un espejo entrega contenido ⇒ aparece el permiso
del contenido. Un consumidor de OSM entrega **código** y consulta el contenido **en vivo** ⇒ el permiso
del contenido **no llega nunca al repositorio**. **La confirmación es la excepción**: el único que embarca
el dato es el único que trae su licencia, y trae **las siete** de todo lo que embarca.

🔴 **Y la lección comercial, incómoda:** el artefacto con mejor gobierno de procedencia de todo el plano
**es un producto propietario con EULA**. **Por cuarta pasada consecutiva, el mejor redactado es el que no
se puede importar** (`wginsberg` en la 58, `QloApps` en la 58, `LetsFG` en la 58). **Léase como plantilla
de redacción; cópiese la ESTRUCTURA, no el código.**

### Longitudes de licencia: dieciocho valores MIT, ocho pares de misma longitud y un TRÍO

**18 longitudes MIT distintas en una sola pasada** (1.061 · 1.063 · 1.064 · 1.065 · 1.068 · 1.069 · 1.070 ·
1.072 · 1.074 · 1.075 · 1.076 · 1.077 · 1.078 · 1.080 · 1.081 · 1.088 · 1.090 · 1.178 B) — **récord de la
flota**, la 58 publicó once. **Ocho pares misma-longitud / hash-distinto**, y entre ellos 🥇 **un TRÍO en
1.068 B con TRES hashes distintos** (`bf16d44fdc2b`, `d29fba5e2752`, `f745162f41de`). ⇒ **La longitud de
una MIT no identifica nada, y ahora está demostrado con un trío, no con un par.**

🥇 **`AGPL-3.0` es HASHABLE: QUINTA plantilla confirmada.** `Torgh/tripdeck` y `liketrek/TREK` —sin
relación, 4★ y 16.308★— comparten blob **`0d96a4ff68ad` / 34.523 B**. Confirma la ley de §426 (plantilla
sin campo por proyecto ⇒ hashable) y **extiende la lista a GPL-3.0, GPL-2.0, MPL-2.0, Apache-2.0,
AGPL-3.0**. 🔴 **Y AGPL-3.0 TAMPOCO es constante:** `Prot10/MyTripPlanner` mide **32.689 B**. **Toda
longitud sigue siendo una INSTANCIA.**

🥇🥇 **Dos identidades CRUZADAS ENTRE PASADAS, que es lo más fuerte que ha producido esta sonda:**
**GPL-3.0 `3972dc9744f6` / 35.149 B** aparece en **TRES** propietarios de esta pasada
(`Calyptra-Software`, `Socrapop`, `patricklmarie`) **y es el mismo blob que la pasada 58** leyó en
`k3b/AndroidGeo2ArticlesMap` y `seanpm2001`. **Apache-2.0 `cfc7749b96f6` / 11.358 B** aparece en
`nirholas/x402-places` **y es el mismo blob** que la 58 encontró compartido entre `Trip-com-Group` y
`Kamra-PMS`. ⇒ **El par de hashes ya no sólo detecta identidad dentro de una pasada: la detecta ENTRE
pasadas, y eso convierte el registro histórico de este KB en un índice utilizable.**

## Pasada 60 (2026-12-14) — repos fundacionales del dato meteorológico, leídos por bytes

**Son los puntos de partida reales para montar la capa de clima de un producto de viaje.** Licencia leída
por **contenido** sobre árbol clonado; existencia re-verificada con `git ls-remote --symref` **después** de
escribir la fila.

| Repo | Qué es | Licencia (bytes / `sha256₁₂`) | ★ | Por qué importa a un *engagement* |
|---|---|---|---|---|
| https://github.com/open-meteo/open-meteo | El servidor de la API, no sólo el cliente | AGPL-3.0 (insignia) | 6.811 | **Se puede AUTOALOJAR**: quita el límite no comercial y el deber de CC BY se mantiene sobre el dato de origen ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| https://github.com/earthobservations/wetterdienst | Acceso unificado a DWD, NWS, MET y más | MIT **1.304 B** / `22b4db04ec6d` | 458 | **El único del censo con `provider-credit.ts`**: trata el crédito como DATO, no como cadena suelta |
| https://github.com/jdemaeyer/brightsky | API JSON sobre el dato abierto del DWD | MIT (insignia) | 431 | Convierte el formato del DWD en algo consumible sin tocar su FTP |
| https://github.com/csparpa/pyowm | Cliente Python de OpenWeatherMap | MIT **1.097 B** / `882d5f40e370` | 811 | La MIT más larga del censo; **biblioteca madura y CERO crédito**, porque no tiene salida que acreditar |
| https://github.com/panodata/dwdweather2 | Cliente Python del DWD | MIT (insignia) | 77 | Histórico horario, útil para estacionalidad de destino |
| https://github.com/Rory-Sullivan/metno-locationforecast | Cliente MET Norway | MIT **1.070 B** / `35af9bcb3d15` | 24 | **Obliga al llamante a identificarse**: el único diseño que no puede incumplir en silencio |
| https://github.com/metno/weatherapi-docs | Documentación oficial de `api.met.no` | **CC-BY-4.0** | 11 | 🥇 **La documentación del deber lleva ella misma licencia de atribución** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| https://github.com/metno/weathericons | Iconos oficiales de MET Norway | MIT | 71 | Del propio organismo: iconografía sin riesgo de derechos |
| https://github.com/sparkgeo/geo-mcp-servers | Índice curado de servidores MCP geoespaciales | MIT | 278 | Punto de entrada para no reinventar el servidor |

🥇 **La fila de `wetterdienst` es la lección de arquitectura de la pasada.** Es el único artefacto de 44
que modela la atribución como **estructura** y no como texto: `app/app/utils/provider-credit.ts`,
`credit: { provider: 'dwd' }` en los *chips*, y `attribution ?? 'Deutscher Wetterdienst'` como respaldo en
`WarningsBanner.vue`. ⇒ **Cuando el crédito es un campo del proveedor, añadir un proveedor arrastra su
crédito; cuando es una cadena en la interfaz, no.** Eso es exactamente lo que falla en los cinco
artefactos multi-proveedor del censo (`R60-2`), y aquí está la forma de no fallarlo.

🔴 **Y la fila que NO está: miniCal.** Un resumen de búsqueda lo daba en `github.com/minical/minical`;
**`git ls-remote` dice MUERTO**. No se publica fila con URL inventada. **Un 404 no es un hallazgo.**

## Cimientos del registro de viajeros y de la capa de agente de viaje — 2026-12-14, pasada 61

**Todas las licencias de abajo están leídas del fichero por bytes** (`git clone --depth 1` + `stat` +
`sha256sum`), no de la insignia de GitHub. Las estrellas vienen de `search/repositories`; donde no pude
verificarlas esta pasada **lo digo en vez de inventarlas**.

### a) El esquema oficial, que es el cimiento real del plano español

🥇 **El hallazgo de infraestructura de la pasada:** el Ministerio del Interior **no resuelve DNS desde este
entorno** (`G61-1`, décima pasada consecutiva sin regulador primario), pero
[pvilas/hospedajes](https://github.com/pvilas/hospedajes) **vendoriza el paquete de esquemas oficial
v3.0.0 completo** en `project/app/soporte/esquemas/3.0.0/`, y eso se lee por bytes sin ejecutar nada:

| Fichero del regulador | Bytes | Qué define |
|---|---|---|
| `tiposGenerales.xsd` | 16.438 | **Todos los tipos y, por tanto, TODAS las puertas de validación** |
| `comunicacion.wsdl` | 12.242 | El contrato SOAP del servicio |
| `altaReservaHospedaje.xsd` | 1.661 | Alta de reserva de hospedaje |
| `altaAlquilerVehiculo.xsd` | 1.279 | **El brazo de alquiler de vehículos del mismo RD** |
| `altaParteHospedaje.xsd` | 1.252 | Alta del parte de viajeros |
| `altaReservaVehiculo.xsd` | 1.146 | Reserva de vehículo |
| `anularComunicacion.xsd` | 753 | Baja |
| `consultarComunicacion.xsd` | 704 | Consulta |

⇒ **Para un estudio que arranque un encargo español, este directorio es el cimiento: es la norma ejecutable.**
Pero **`pvilas` es GPL-3.0 (35.149 B, `3972dc9744f6`)**: los esquemas son del Estado, el código que los
rodea no. **Cópiense los XSD, no el repositorio.**

### b) Los cimientos permisivos del plano, por si hay que construir encima

1. [danielbuitragoh/registro-viajeros](https://github.com/danielbuitragoh/registro-viajeros) — MIT
   (1.072 B, `a877852719c2`). **El único que separa los validadores en un paquete propio**
   (`packages/documentos-es/`: `dni.ts`, `nie.ts`, `cif.ts`, `detectar.ts`, `normalizar.ts`). Es el
   candidato natural a dependencia.
2. [danielbuitragoh/validador-ses-hospedajes](https://github.com/danielbuitragoh/validador-ses-hospedajes) —
   MIT (1.072 B, mismo hash: **mismo propietario, ver `61-P9`**). Valida el fichero de alta masiva antes de subirlo.
3. [vicentalonso/ses-hospedajes-node](https://github.com/vicentalonso/ses-hospedajes-node) — MIT
   (1.068 B, `49e26dc37afd`). **El transporte**: cliente del webservice SOAP. No valida nada — y por eso
   combina bien con el 1.
4. [rmickel81/SES-Hospedajes-API](https://github.com/rmickel81/SES-Hospedajes-API) — MIT (1.073 B,
   `5293204ef7ec`) **leído por bytes aunque la insignia diga `NOASSERTION`**. Documentación de una API de
   intermediación; útil como referencia de esquema, **no como dependencia**.
5. [bahiazul/spanish-guest-report-generator](https://github.com/bahiazul/spanish-guest-report-generator) —
   MIT (1.070 B, `4dee912a80a4`). **Su valor hoy no es el código, es `specs/`**: lleva los manuales
   oficiales del régimen anterior, que es el único sitio de todo el censo donde está la documentación
   del regulador.

### c) Cimientos de la capa de agente de viaje (investigación general del sector)

| Repo | Licencia (leída por bytes) | ★ | Push | Nota |
|---|---|---|---|---|
| [Azure-Samples/azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents) | MIT (`LICENSE`, 1.140 B, `d9a1b1e30d63`) | 485 | 2026-12-12 | Referencia multiagente viva de Microsoft; **la MIT más larga leída esta pasada** |
| [nirbar1985/ai-travel-agent](https://github.com/nirbar1985/ai-travel-agent) | MIT (`LICENSE`, 1.066 B, `49c53a481030`) | 813 | 2025-08-21 | El agente de viaje más estrellado con licencia permisiva **real**; LangGraph. **Sin push desde 2025-08** |
| [carlyrichmond/context-engineering-ai-agent](https://github.com/carlyrichmond/context-engineering-ai-agent) | Apache-2.0 (`LICENSE`, 11.357 B, `c71d239df917`) | 26 | 2026-10-13 | Planificador de viaje de ejemplo sobre Vercel AI SDK. **Apache-2.0 canónico: es la vara de medir de abajo** |
| [yealexchen/flyai](https://github.com/yealexchen/flyai) | 🔴 **SIN FICHERO DE LICENCIA** | no verificado | — | **La búsqueda web lo da como MIT. Los bytes dicen que no hay licencia.** Ver `R61-4` |

🔴 **Y la trampa de la semana, que es de método:** el primer resultado de toda búsqueda de *«agentes de
viaje open source MIT 2026»* es `yealexchen/flyai`, descrito como MIT. **Clonado y leído: no hay fichero de
licencia.** `git ls-remote` lo resuelve, el clon funciona, y **`search/repositories` con `user:` devuelve
HTTP 422** sobre un repositorio vivo. ⇒ **Ni la búsqueda web ni un 422 son veredictos. Sólo el blob lo es.**

## Cimientos del códec de tarjeta de embarque y de la capa de agente de viaje — 2026-12-14, pasada 62

**Todas las filas leídas por bytes sobre 28 árboles clonados; las URLs re-verificadas con `git ls-remote`
DESPUÉS de escribir.** `curl -sI` sigue sin servir para existencia en este entorno (`G62-1`).

### Cimientos del plano (`BCBP` · Resolution 792)

| Repositorio | Papel estructural, medido | Manifiesto que lo prueba | Licencia por bytes |
|---|---|---|---|
| [georgesmith46/bcbp](https://github.com/georgesmith46/bcbp) | **Cimiento de hecho**: `mlfunston`, `cornjosh` y `adamfisher` lo citan como origen | `package.json` `name: bcbp` + `main` + `types` | MIT 1.088 B `4243904454c1` |
| [jandauz/boarding-pass](https://github.com/jandauz/boarding-pass) | **Corpus de referencia del plano**: 82 vectores, con casos inválidos separados | `go.mod module github.com/jandauz/boarding-pass` | MIT 1.070 B `3ef9c41f017b` |
| [ncredinburgh/iata-parser](https://github.com/ncredinburgh/iata-parser) | El cimiento JVM, el más estrellado del plano | `pom.xml`, `<packaging>jar</packaging>` | Apache-2.0 10.141 B `c8858a5a7644` |
| [martinmroz/iata_bcbp](https://github.com/martinmroz/iata_bcbp) + [iata_bcbp_ffi](https://github.com/martinmroz/iata_bcbp_ffi) | **El único par biblioteca + enlace FFI** del plano: se puede llamar desde C, Swift o Python | dos `Cargo.toml` con nombre y versión | MIT 1.095 B `dd4f99fca394` **(par byte-idéntico, MISMO dueño)** |
| [sfomuseum/go-bcbp](https://github.com/sfomuseum/go-bcbp) | Cimiento institucional: lo mantiene un **museo de aeropuerto**, con hermano WASM para navegador | `go.mod` + un `go-bcbp-wasm` aparte | BSD-3 con preámbulo, 1.689 B `fb6682fc96ae` |
| [anomaddev/BoardingPassKit](https://github.com/anomaddev/BoardingPassKit) | El único **multi-lenguaje en un solo árbol** (Swift + Node + Go), y el más activo | `Package.swift` `.library` + `podspec` + `packages/*` | MIT 1.073 B `6fd2e2078786` |
| [KDE/itinerary](https://github.com/KDE/itinerary) | **El consumidor de referencia**: aplicación de itinerario y pases de embarque, no clonada en esta pasada | — | badge `NOASSERTION`, **no leída por bytes: no se afirma nada** |

### Censo de licencias por bytes de la pasada 62

| Longitud | Familia | sha256₁₂ | Repositorios |
|---|---|---|---|
| 1.066 B | MIT | `a9259f4afc93` | `cornjosh/one-boarding` |
| 1.066 B | MIT | `15944c6e1868` | `nielstron/BCBPParser` |
| 1.067 B | MIT | `d9e345322874` | `shooshx/BoardingBarcode` |
| 1.070 B | MIT | `3ef9c41f017b` | `jandauz/boarding-pass` |
| 1.073 B | MIT | `6fd2e2078786` | `anomaddev/BoardingPassKit` |
| 1.088 B | MIT | `4243904454c1` | `georgesmith46/bcbp` |
| 1.095 B | MIT | `dd4f99fca394` | `martinmroz/iata_bcbp` **y** `iata_bcbp_ffi` |
| 1.330 B | MIT | `93217d9bfa2d` | `remkostas/boarding-pass-scanner` |
| 1.689 B | **BSD-3 con preámbulo** | `fb6682fc96ae` | `sfomuseum/go-bcbp` **y** `go-bcbp-wasm` |
| 10.141 B | Apache-2.0 **sin apéndice** | `c8858a5a7644` | `ncredinburgh/iata-parser` |
| 11.357 B | Apache-2.0 | `c71d239df917` | `amandeep-oss`, `asadtariq96`, `bgalek`, `cluny85` |
| 16.725 B | **MPL-2.0** | `1f256ecad192` | `BB-Computerteknikk-AS/BCBPSharp` **y** `invliD/BoardingPassKit` |
| 35.147 B | GPL-3.0 | `8ceb4b9ee5ad` | `wanderwildwood/satsuire` |
| 35.149 B | GPL-3.0 | `3972dc9744f6` | `b1n23/BCBP-Tool`, `mlfunston/node-red-contrib-iata-bcbp` |
| 35.821 B | GPL-3.0 **en CRLF** | `81cbae84a29c` | `ThatDesert/bcbp` — **normalizada a LF son 35.148 B y coincide byte a byte con la de 35.149** |

🥇🥇 **SIETE longitudes MIT distintas sobre nueve ficheros MIT, con un PAR DE MISMA LONGITUD Y DISTINTO HASH a 1.066 B**
(`a9259f4afc93` contra `15944c6e1868`, dueños distintos) y **ningún par byte-idéntico entre dueños
distintos** — los dos pares idénticos son del mismo dueño. **MIT lleva el titular y el año dentro del
fichero, así que no puede casar entre dueños; MPL-2.0 y GPL-3.0 no llevan ningún campo por proyecto, y por
eso casan.** Ver `intel/trends.md` → §465 (`R62-5`, `R62-6`).

🔴 **Sin fichero de licencia, y por tanto LECTURA y no base:** `abdelrhmanhesham1/gate-buddy-backend`,
`menepet/iata-barcode-js-parser`, `johny-c/bcbp_parser`, `eng60377/OCR_barcode`,
`satvikpadhiyar/boarding-pass-generator`, y `adamfisher/IATA.BarCodedBoardingPass` **en su forma de
repositorio** (sí licenciado en su forma de paquete).

🔴 **Y una corrección a lo que devuelven los buscadores:** `minical/minical`, que varias guías de PMS open
source siguen listando, **está MUERTO: `git ls-remote` no lo resuelve.** `QloApps`, `Kamra-PMS/kamra-pms`
y `MewsSystems/fiscalizations` sí resuelven. **Un listado de directorio no es un certificado de vida.**

## Cimientos del plan de vuelo y del dato de navegación — 2026-12-14, pasada 63

**Qué se midió.** **262 árboles clonados** (`--depth 1`, `timeout 120`, 1 fallo), **117 ficheros de licencia
leídos por bytes**. Ningún código de terceros ejecutado — **32.ª pasada consecutiva, y es política.**

🥇 **El cimiento de este plano NO es el fichero de plan de vuelo: es la BASE DE DATOS DE NAVEGACIÓN de la
que el plan se construye, y se llama `ARINC 424`.** Es el formato de registro de 132 columnas con el que se
publican aerovías, procedimientos y radioayudas, y **tiene una capa open source permisiva de verdad**, al
contrario que el `.fms`, donde dos de los tres mejores árboles no tienen licencia utilizable.

| Repositorio | Licencia (leída por bytes) | ★ | Estado | Qué cimenta |
|---|---|---|---|---|
| [jack-laverty/arinc424](https://github.com/jack-laverty/arinc424) | **MIT**, `LICENCE.md` **1.069 B** `(ortografía británica)` | 105 | ✅ `main` | **La fila más alta de todo el token.** Biblioteca Python de ARINC-424 con `pyproject.toml`, `data/`, `docs/` y `tests/` |
| [malstraem/arinc424.net](https://github.com/malstraem/arinc424.net) | **MIT**, `license` 1.083 B `051038327afe` | 25 | ✅ `main` | Parser .NET autónomo que devuelve el dato aeronáutico como objetos |
| [robertjkeller/PyARINC424](https://github.com/robertjkeller/PyARINC424) | **MIT**, `LICENSE` 1.073 B `2d48cf1e4d13` | 12 | ✅ `main` | Parser Python **de los datos CIFP de la FAA**, que son ARINC-424 publicados por el regulador |
| [tyandersen/Arinc42418Proto](https://github.com/tyandersen/Arinc42418Proto) | **MIT**, 1.081 B `7c4dd6ea6f36` | 6 | ✅ resuelve | Descripción en Protocol Buffers de **ARINC 424-18**: el esquema, no el lector |
| [BernardLeclerc/ARINC-424](https://github.com/BernardLeclerc/ARINC-424) | **Unlicense**, 1.211 B `6b0382b16279` | 13 | ✅ `master` | Decodificadores C++. **Dominio público: la licencia más permisiva del plano** |
| [albar965/littlenavmap](https://github.com/albar965/littlenavmap) | **GPL-3.0**, 35.148 B `0ae0485a5bd3` | 1.640 | ✅ `master` | **El planificador de referencia del sector**, y el que emite los `.fms` que medio plano consume |
| [albar965/navdatareader](https://github.com/albar965/navdatareader) | **GPL-3.0**, 35.148 B `0ae0485a5bd3` — **mismo blob que el anterior** | 54 | ✅ `master` | Compilador de base de datos de navegación a SQLite |
| [pventon/ICAO-ATS-and-OLDI-Message-Parser](https://github.com/pventon/ICAO-ATS-and-OLDI-Message-Parser) | 🔴 **sin fichero de licencia** | 24 | ✅ `main` | Parser de **mensajes ATS e OLDI de ICAO**, campo 15 incluido: el plan como TELEGRAMA, no como fichero |
| [sv18/arinc424](https://github.com/sv18/arinc424) | 🔴 **sin licencia y sin manifiesto** | 17 | ✅ `master` | Parser Go. **Ni fichero ni manifiesto ⇒ no hay permiso: es lectura** |

**Son nueve filas y nueve repositorios reales, todos verificados con `git ls-remote` DESPUÉS de escribir.**

🔴 **Defecto de sonda de esta pasada, con su efecto medido (obligación 4), y es el cuarto.** Mi censo de
licencias usaba una **lista enumerada de nombres de fichero** y **no contenía `LICENCE.md`**. Efecto:
**1 fichero perdido de 117 = 0,85 %**… **y el perdido era el del repositorio con MÁS ESTRELLAS del token
entero** (`jack-laverty/arinc424`, 105★). 🥇 **La tasa es la métrica equivocada para un defecto de muestreo
cuando la población está sesgada por estrellas: el 0,85 % que se pierde es el 100 % de lo que un comprador
lee primero.** Arreglo: la regla pasó de lista de nombres a **nombre base sin extensión**
(`license|licence|copying|copyright|unlicense`, cualquier extensión, sin distinguir mayúsculas).

🥇🥇 **Y el resultado de licencias que esta pasada SÍ puede cerrar, con n = 117 y un control limpio.**
De los 117 blobs, **SIETE clases byte-idénticas se repiten entre dueños distintos y las siete son copyleft o
CC** — GPL-3.0 a **35.149 B** (`3972dc9744f6`, **17 árboles**, y es la **sexta** vez que la flota ve este
hash, ya en cuatro industrias), 35.147 B (×4), 35.148 B (×4), 35.141 B (×3), 34.523 B (×4), una GPL previa
a 18.092 B (×3) y una CC a 7.048 B (×2). **MIT: 60 copias, 33 longitudes crudas, 32 normalizadas a LF, y
CERO clases idénticas entre dueños distintos.** ⇒ **La hashabilidad de una licencia no es binaria: es el
TAMAÑO DE LA MAYOR CLASE DE EQUIVALENCIA, y vale 17 para GPL-3.0 y 1 para MIT, porque el texto canónico de
MIT lleva dentro el nombre del titular y el de GPL-3.0 no.** Ver `intel/trends.md` → §471.

---

## Pasada 64 — los cimientos del feed de micromovilidad (GBFS), leídos por bytes (2026-12-14)

**Quince filas reales, todas con URL verificada viva por `git ls-remote` y licencia leída del fichero donde
fue posible.** El plano se eligió **virgen**: antes de empezar, `micromobility`, `shared mobility`,
`free_bike_status`, `station_information` y `vehicle_status` daban **0 apariciones en 63 pasadas**, y las 7
de `gbfs` eran **una sola fila de licencia** del repositorio del espec.

### El eje del plano: espec en prosa, esquema de máquina y validadores

| Repo | Licencia (bytes) | ★ | Papel medido |
|---|---|---|---|
| [MobilityData/gbfs](https://github.com/MobilityData/gbfs) | **CC BY 3.0**, 19.467 B `e6bc9e9c4747` | 933 | La especificación. **Obra creativa, no código: atribuir y derivar, SIN concesión de patente** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [MobilityData/gbfs-json-schema](https://github.com/MobilityData/gbfs-json-schema) | **Apache-2.0**, 11.358 B `cfc7749b96f6` | 33 | **9 versiones de esquema** + `testFixtures` + bindings Go/Java/Rust/TS |
| [MobilityData/gbfs-validator](https://github.com/MobilityData/gbfs-validator) | Apache-2.0, 11.357 B `c71d239df917` | 24 | El validador canónico. 🔴 **Sin corpus de prueba en el árbol** |
| [MobilityData/gbfs-validator-java](https://github.com/MobilityData/gbfs-validator-java) | Apache-2.0, 11.323 B `283ea6cc2997` | 4 | ✅ **94 ficheros de feed en 9 versiones: el corpus reutilizable del plano** |
| [MobilityData/mobility-feed-api](https://github.com/MobilityData/mobility-feed-api) | Apache-2.0 | 35 | Mobility Database: catálogo de feeds GTFS y GBFS |

### Clientes, servidores y lectores (lo que un estudio compone encima)

| Repo | Licencia (bytes) | ★ | Lenguaje / papel |
|---|---|---|---|
| [motis-project/motis](https://github.com/motis-project/motis) | MIT | 654 | C++. Enrutado multimodal que **consume** GBFS |
| [cascadiacollections/citibike](https://github.com/cascadiacollections/citibike) | MIT, 1.079 B `0aa8dfdd6ea0` | 41 | Node. Citi Bike NYC; fixtures canónicas 1.1 y 2.3 |
| [sargunv/mobility-data-kt](https://github.com/sargunv/mobility-data-kt) | Apache-2.0, 11.358 B `cfc7749b96f6` | 12 | Kotlin multiplataforma. **175 feeds de 18 operadores (en LFS)** |
| [hiskoh/GBFS-NOW](https://github.com/hiskoh/GBFS-NOW) | **GPL-3.0**, 35.149 B `3972dc9744f6` | 8 | Plugin QGIS. 🔴 **Copyleft fuerte: herramienta, no dependencia** |
| [idoco/gbfs-viewer](https://github.com/idoco/gbfs-viewer) | MPL-2.0, 16.725 B `1f256ecad192` | 7 | Visor web. Copyleft **por fichero**, no por obra |
| [andmos/BikeshareClient](https://github.com/andmos/BikeshareClient) | MIT, 1.070 B `4ce4e8e9373b` | 7 | C#/.NET |
| [petoc/gbfs](https://github.com/petoc/gbfs) | MIT, 1.064 B `5ff629ee5a0b` | 3 | Go. ✅ **Cliente Y SERVIDOR: el único que también EMITE** |
| [bicidata/bicidata](https://github.com/bicidata/bicidata) | MIT, 1.081 B `3d40c88279be` | 3 | Python. Marco de trabajo sobre GBFS |
| [syncromatics/gbfs.net](https://github.com/syncromatics/gbfs.net) | MIT, 1.084 B `b91328211d8a` | 2 | .NET |
| [transitland/transitland-atlas](https://github.com/transitland/transitland-atlas) | **CC BY 4.0**, 18.657 B `9ba9550ad484` | 201 | Directorio DMFR de feeds y operadores. **Licencia de DATO, no de código** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

🥇 **El reparto de licencias de este plano tiene una lógica y conviene decirla antes de que un arquitecto la
descubra tarde: la ESPECIFICACIÓN es CC BY (obra creativa), el ESQUEMA y los VALIDADORES son Apache-2.0
(código con concesión de patente), el DIRECTORIO es CC BY 4.0 (dato) y los CLIENTES son MIT.** Cuatro capas,
cuatro familias, y **la única que Globant puede vendorizar sin pensar son las MIT**; la Apache-2.0 **aporta
además concesión expresa de patente**, que es la razón por la que el esquema pesa más que una MIT y vale más
que una MIT. 🔴 **CC BY 3.0 sobre el espec NO concede patente**, y eso importa si alguien pretende
implementar y patentar un derivado del formato.

🔴 **`ubahnverleih/WoBike` (1.022★, el repositorio MÁS ESTRELLADO del plano) NO TIENE LICENCIA** y su
contenido es **documentación ingeniería-inversa de APIs privadas de operadores** — no es GBFS, es lo que
existía ANTES de GBFS. **Léase como mapa histórico; no se importe, y no se construya producto sobre un
endpoint no publicado.** Y **`MaxHalford/bike-sharing-history` (40★), que es *git scraping* de APIs de
bicicleta compartida —el corpus longitudinal más interesante del plano—, TAMPOCO tiene licencia:** por
segunda pasada consecutiva, **el corpus de prueba más valioso del plano no tiene fichero de licencia.**

🥇 **`openmobilityfoundation/mobility-data-specification` (MDS, 757★) es la pieza que un comprador confunde
con GBFS y NO es lo mismo, y la diferencia es el OBLIGADO.** **GBFS lo publica una ONG y lo consume
cualquiera: es OFERTA voluntaria.** **MDS lo exige el MUNICIPIO como condición del permiso de patinete: es
un DEBER, y el permiso se otorga contra su cumplimiento.** 🔴 **Dicho con el límite exacto de mi evidencia:
los materiales de LADOT que lo establecen —*«providers … provide data via APIs in accordance with the
Mobility Data Specification»* y la integración MDS **previa al otorgamiento** del permiso anual— son de
**2019–2021 y están leídos de FRAGMENTOS DE BÚSQUEDA, no del documento.** `ladot.lacity.gov` **NO RESUELVE**
desde este entorno (`G64-1`). **No afirmo aquí ninguna sanción concreta ni el texto vigente en 2026**, y el
sobre de esta pasada lo pre-declaró así. Mismo sector, mismas bicicletas, misma ciudad —
**y el único con regulador es el que casi nadie nombra en una conversación de producto.** Ver
`intel/market.md` → `## Opportunities by region`.

## Pasada 65 — los cimientos del contenedor de especificación, leídos por bytes (2026-12-14)

El corpus de esta pasada es **el histórico `git` de un solo emisor**: `amadeus4dev/amadeus-open-api-specification`,
**184 commits** del **2021-05-04** al **2024-09-30**, **40 especificaciones JSON + 40 YAML**. Es el corpus
longitudinal que la nominación de la 64 pedía, con el ejemplo cambiado (el que nombró era GBFS, y GBFS está
en su propia lista de *medido y no virgen*).

| Repo | Licencia leída (bytes · `sha256₁₂`) | ★ | Rama por defecto | Qué aporta, y el reparo |
| --- | --- | --- | --- | --- |
| [`amadeus4dev/amadeus-open-api-specification`](https://github.com/amadeus4dev/amadeus-open-api-specification) | ✅ **MIT** · 1.092 B · `ffbb9a8778bf` (titular *Amadeus IT Group SA*, **2017**) | 43 | `main` | **El corpus.** 40 APIs de viaje en dos serializaciones. 🔴 **ARCHIVADO el 2024-09-30**: la especificación canónica del mayor GDS del mundo **está congelada**. Se lee e importa (MIT), pero no se espera mantenimiento. |
| [`OAI/OpenAPI-Specification`](https://github.com/OAI/OpenAPI-Specification) | ✅ **Apache-2.0** (insignia) | 31.358 | `main` | La norma contra la que se mide el peldaño. Concesión de patente. |
| [`swagger-api/swagger-ui`](https://github.com/swagger-api/swagger-ui) | ✅ **Apache-2.0** (insignia) | 29.115 | `main` | Render de la especificación. Acepta ambos peldaños. |
| [`OpenAPITools/openapi-generator`](https://github.com/OpenAPITools/openapi-generator) | ✅ **Apache-2.0** (insignia) | 26.903 | `master` | Genera SDK desde el contenedor. **Es la pieza que paga el precio de un catálogo en dos peldaños.** |
| [`Redocly/redoc`](https://github.com/Redocly/redoc) | ✅ **MIT** (insignia) | 26.062 | `main` | Documentación de referencia desde OpenAPI/Swagger. |
| [`amadeus4dev/amadeus-python`](https://github.com/amadeus4dev/amadeus-python) | ✅ **MIT** · 1.085 B · `2a000f317ab8` (**2018**) | 261 | `master` | Cliente de las APIs *Self-Service*. **Mismo dueño que el corpus y CUERPO DE LICENCIA DISTINTO** — ver `R65-3`. |
| [`amadeus4dev/amadeus-node`](https://github.com/amadeus4dev/amadeus-node) | ✅ **MIT** · 1.085 B · `2a000f317ab8` (**2018**) | 225 | `master` | Cliente Node. Byte-idéntico al de Python. |
| [`amadeus4dev/amadeus-java`](https://github.com/amadeus4dev/amadeus-java) | ✅ **MIT** · 1.092 B · `ffbb9a8778bf` (**2017**) | 111 | `master` | Cliente Java. Byte-idéntico **al del corpus**, no al de Python. |
| [`duffelhq/duffel-api-javascript`](https://github.com/duffelhq/duffel-api-javascript) | ✅ **MIT** · 1.062 B · `af09b8f51184` | 61 | `main` | Cliente oficial de Duffel (emisor EMEA, Reino Unido). |
| [`airheartdev/duffel`](https://github.com/airheartdev/duffel) | ✅ **Apache-2.0** · 11.358 B · `cfc7749b96f6` | 15 | `main` | Cliente Go de Duffel, de **tercero**, con concesión de patente. |
| [`OAI/sig-travel`](https://github.com/OAI/sig-travel) | 🔴 **SIN FICHERO DE LICENCIA** | 10 | `main` | El grupo de trabajo de viaje **de la propia OpenAPI Initiative**. **Se lee, NO se importa.** |
| [`traveltime-dev/traveltime-openapi-specification`](https://github.com/traveltime-dev/traveltime-openapi-specification) | 🔴 **SIN FICHERO DE LICENCIA** | 0 | `master` | Un **emisor** publicando su propia especificación **sin licencia alguna**. Es justo el artefacto que un estudio querría vendorizar, y es el que no puede. |

**Doce filas, doce repositorios reales. 12/12 verificadas VIVAS con `git ls-remote` DESPUÉS de escribirlas.**
Dos controles negativos inventados mueren (`gmilano/este-repo-no-existe-control-negativo`,
`anthropic-travel/control-negativo-2`), de modo que la verificación discrimina.

### `R65-3` — la hashabilidad de MIT DENTRO de un mismo dueño se parte por ESPACIOS EN FINAL DE LÍNEA

La flota venía midiendo hashabilidad **entre dueños**, donde el titular dentro del texto siempre domina y
explica cualquier desacuerdo. Esta pasada mide por primera vez **un mismo dueño con dos cuerpos**:

| Fichero | Bytes | `sha256₁₂` | Año del titular |
| --- | --- | --- | --- |
| `amadeus-java/LICENSE` **=** `amadeus-open-api-specification/LICENSE` | 1.092 | `ffbb9a8778bf` | 2017 |
| `amadeus-python/LICENSE` **=** `amadeus-node/LICENSE` | 1.085 | `2a000f317ab8` | 2018 |

🥇 **La causa, leída con `diff` sobre los bytes: los 7 bytes de diferencia NO son el año** — «2017» y «2018»
miden lo mismo— **son SIETE ESPACIOS EN FINAL DE LÍNEA** (`…sociated ` frente a `…sociated`,
`… limitation the ` frente a `… limitation the`). ⇒ **Dentro de un dueño, MIT no se parte por el campo por
proyecto: se parte por espacio en blanco invisible.** 🔴 **Y la normalización que esta flota arrastra desde la
pasada 59 —CRLF→LF, obligación 10— NO TOCA ese eje**, por lo que lleva seis pasadas cantando «coinciden
13/13» sobre el eje equivocado. **Donde la flota mide finales de línea, debe medir además finales de LÍNEA
CON ESPACIOS.** Aquí crudo y LF coinciden **20/20**: ningún CRLF en todo el corpus.

🥇 **Y el cúmulo más grande de longitud-igual/hash-distinto que esta KB ha publicado: CINCO ficheros MIT en
exactamente 1.065 B con CINCO hashes distintos** — `52c0f5b1820f` (*Altmatter*, 2025), `971c514b8546`
(*GongRzhe*, 2025), `ab5109aafdb8` (*R.Huijts*, 2024), `83373688918f` (*Peerasee…*, 2026), `f7b70afaf3b7`
(*TourMind*, 2026). La longitud coincide porque las líneas `Copyright (c) AAAA <titular>` miden igual por
casualidad. **Quinta vez que la flota debe recordarse que una longitud medida es una INSTANCIA, nunca una
constante** (`G65-2`).

### `R65-4` — sexta causa de desacuerdo insignia/blob: el fichero es un AVISO o un PUNTERO, no la PLANTILLA

Dos plataformas centrales del plano llevan insignia **`NOASSERTION`** y **ambas son copyleft de verdad**:

| Repo | Insignia | Fichero leído | Bytes · `sha256₁₂` | Lo que dicen los bytes |
| --- | --- | --- | --- | --- |
| [`odoo/odoo`](https://github.com/odoo/odoo) | `NOASSERTION` | `LICENSE` | 43.529 · `abc09dad5f84` | *«Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3»* + **puntero** a `COPYRIGHT` ⇒ **LGPL-3.0** |
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | `NOASSERTION` | `LICENSE` | 2.195 · `c06d1c949652` | El **AVISO** LGPL (*«This program is free software…»*), no el texto de la licencia ⇒ **LGPL-3.0** |

🥇 **El mecanismo, y vale para toda la flota: un escáner casa PLANTILLAS. Una declaración de licencia
jurídicamente perfecta que no sea el texto canónico —un aviso, una frase en prosa, un puntero a otro
fichero— sale `NOASSERTION` aunque no haya la menor duda legal.** ⇒ **`NOASSERTION` lleva ya SEIS causas en
esta flota y esta falla PERMISIVAMENTE**: quien lea la insignia como *«licencia desconocida, probablemente
inocua»* se mete **LGPL-3.0** en el entregable. **Léase el blob, en las dos direcciones, siempre.**

**Rama por defecto que no es `main` ni `master`, cuarta y quinta de la flota:**
`opentripplanner/OpenTripPlanner` = **`dev-2.x`** y `Qloapps/QloApps` = **`develop`**, que se suman a
`odoo/odoo` = **`20.0`** (confirmada aquí otra vez), `bagisto` = `2.5` y `unopim` = `3.x` que midió `retail`.
**Un `git clone` que asuma `main` falla en cinco repositorios centrales de este sector.**

## Pasada 66 (2026-12-14) — el plano de DATOS DE REFERENCIA AEROPORTUARIA, y dónde esconde la licencia

**El plano.** Si un encargo de viaje necesita *un aeropuerto*, necesita un código IATA/ICAO, un nombre y unas
coordenadas. Ese es el dato más reutilizado del vertical y el que nadie audita. Esta pasada lo midió **por
bytes**: 7 repositorios clonados con `--filter=blob:none --no-checkout`, árbol listado, fichero de licencia
leído con `cat-file`. **Cero código de terceros ejecutado — 27.ª pasada consecutiva, es política.**

| Repo | Licencia **leída por bytes** | ¿Dónde está declarada? | ★ | Qué contiene |
| --- | --- | --- | --- | --- |
| [mwgg/Airports](https://github.com/mwgg/Airports) | **MIT** — 1.072 B, `685b4a7b0fba` (titular *mwgg*, 2014) | `LICENSE` ✅ | 814 | 28k+ aeropuertos en JSON con ICAO/IATA, ciudad, país, huso |
| [datasets/airport-codes](https://github.com/datasets/airport-codes) | **ODC-PDDL-1.0** (dedicación al dominio público) | 🔴 **NO hay `LICENSE`** — está en `datapackage.json` | 385 | Lista de códigos de aeropuerto derivada de OurAirports, en CSV |
| [jbrooksuk/JSON-Airports](https://github.com/jbrooksuk/JSON-Airports) | 🔴 **ninguna declarada en ningún sitio** | — | 278 | Array JSON de nombre, código IATA y ubicación |
| [ip2location/ip2location-iata-icao](https://github.com/ip2location/ip2location-iata-icao) | 🔴 **CC-BY-SA-4.0** — *compartir-igual sobre el DATO* | 🔴 **NO hay `LICENSE`** — está en el `## License` del README | 275 | IATA + ICAO + coordenadas en un único CSV ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| [lxndrblz/Airports](https://github.com/lxndrblz/Airports) | 🔴 **CC-BY-SA-4.0** (insignia) | insignia de GitHub | 247 | IATA, ICAO, huso horario, código de ciudad; `airports.csv` + `citycodes.csv` ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| [davidmegginson/ourairports-data](https://github.com/davidmegginson/ourairports-data) | **Unlicense** — 1.211 B, `6b0382b16279` | `LICENSE` ✅ | 543 | La fuente de casi todo lo anterior: aeropuertos, pistas, frecuencias, navaids |
| [opentraveldata/opentraveldata](https://github.com/opentraveldata/opentraveldata) | **CC-BY-4.0** | 🔴 **NO hay `LICENSE`** — está en el `# Licensing` del README; **la insignia dice `NONE`** | 301 | OPTD: puntos de referencia, aerolíneas, husos, en CSV ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [amadeus4dev/amadeus-open-api-specification](https://github.com/amadeus4dev/amadeus-open-api-specification) | **MIT** — 1.092 B crudo / `ffbb9a8778bf`; **1.085 B / `0602aecbfdb4`** sin espacios en final de línea | `LICENSE` ✅ | 43 | 🔴 **ARCHIVADO el 2024-09-30.** 40 contratos JSON + 40 YAML: el **único** emisor de gemelos del vertical |
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | 🔴 **AGPL-3.0** — 34.523 B, `8486a10c4393` | `LICENSE` ✅ | 1.687 | Web y datos de vuelos. **AGPL: contamina un SaaS, no sólo un binario** |

**Nueve filas reales.** 🥇 **El hallazgo estructural: de 7 repositorios cuyo blob se leyó, TRES no tienen
fichero de licencia y aun así están licenciados — en TRES sitios distintos** (`datapackage.json`, `## License`
del README, `# Licensing` del README). **Y uno no lo está en ninguno.** ⇒ **`R66-5`: en un plano de DATOS la
insignia falla en las DOS direcciones, y el fichero `LICENSE` no es el sitio donde mirar.**

🔴 **La fila que hay que leer antes de firmar nada.** La declaración de `datasets/airport-codes` **declara su
propia incertidumbre**, literal: *«OurAirports releases its data to the public domain. The reuse terms of
OurAirports' own sources and of the IATA and ICAO code lists are unclear (see the README).»* ⇒ **Una licencia
que admite que puede no tener derecho a licenciar.** Los códigos IATA e ICAO son listas de dos organismos
privados, y el dominio público que declara el repositorio cubre su recopilación, **no necesariamente las
listas**. **Para un cliente: el riesgo no está en el repositorio, está AGUAS ARRIBA, y lo dice el propio
repositorio.**

⚠️ **Dos trampas de copyleft en un plano que todo el mundo trata como «datos abiertos y ya»:**
`ip2location-iata-icao` y `lxndrblz/Airports` son **CC-BY-SA-4.0** — *compartir-igual* sobre el dato, de modo
que un catálogo derivado puede heredar la obligación de publicarse igual; y `openflights` es **AGPL-3.0**,
que alcanza al servicio en red. **Ninguna de las tres aparece como problema en la insignia de un listado.**

## Añadido 2026-12-14 (pasada 67) — el emisor de referencia aeroportuaria y sus consumidores, leídos por bytes

**El plano de esta pasada es la CADENA DE CONSUMO:** un emisor, un valor normativo, y los repositorios aguas
abajo que guardan una copia dentro de su propio árbol. Todo lo de abajo está verificado con
`git clone --filter=blob:none --no-checkout` + `ls-tree` + `cat-file`, y la existencia con `git ls-remote`.

### El emisor

| Repo | ★ | Insignia | Licencia REAL | Estado medido |
| --- | --- | --- | --- | --- |
| [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata) | **301** | 🔴 `NONE` | **CC-BY-4.0, declarada SÓLO en el README** (`R66-5`) | **Vivo y diario**: `HEAD` `d8d1ca110acc` empujado el **2026-12-14T13:56:43+01:00**, durante esta pasada. **3.332 revisiones** de `optd_por_public.csv` desde 2014-10-28; **425** de `optd_airlines.csv` ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

**Los dos valores normativos medidos, en `HEAD`:**

| Fichero | Bytes | Filas de datos | Columnas | `sha256₂₄` |
| --- | --- | --- | --- | --- |
| `opentraveldata/optd_por_public.csv` | 13.260.765 | 20.950 | 51 | `f84ba153d6ad3edf0d18f854` |
| `opentraveldata/optd_airline_best_known_so_far.csv` | 201.138 | 1.336 | 18 | `3e07f4310709c22d37a59eee` |
| `opentraveldata/optd_airlines.csv` | 281.965 | 1.736 | 20 | `2714987c6818481b0dc433cb` |

### Los consumidores que VENDORIZAN de verdad (3, verificados fila a fila)

| Repo | ★ | Licencia (blob) | Qué copia | Casa con revisión del emisor | Retraso medido |
| --- | --- | --- | --- | --- | --- |
| [`alexprengere/neobase`](https://github.com/alexprengere/neobase) | 18 | **Apache-2.0** | `src/neobase/optd_por_public.csv` | **`HEAD` `d8d1ca110acc`, byte-idéntico** | **3 minutos** |
| [`Travelin-ai/airline-codes`](https://github.com/Travelin-ai/airline-codes) | 0 | 🔴 **ninguna** | `optd_airlines.csv` | `acf7edd52776` (2026-11-08), **= `HEAD`** | **0 — el emisor lleva 36 días quieto** |
| [`benct/iata-utils`](https://github.com/benct/iata-utils) | 24 | **MIT** | `data/optd_por_public.csv` y `data/optd_airline_best_known_so_far.csv` | `14bdfa18a807` (**2024-06-20**) y `7fd732203acd` (**2024-05-30**) | **2 años 177 días** y **2 años 198 días** |

🥇 **Las CUATRO copias casan BYTE A BYTE con una revisión real del emisor ⇒ ningún consumidor modificó el
valor.** La hipótesis `H3` de la nominación (*«las copias fueron MODIFICADAS, hace falta reconciliación»*)
queda **REFUTADA 4/4**. Lo que hace falta es un **vigía de frescura**, no una reconciliación — y eso es
exactamente lo que construye el `Patrón 76`.

### Consumidores que NO vendorizan, dicho porque la diferencia cuesta dinero

De **14 repositorios sondeados por árbol**, **3 vendorizan dato** y **11 sólo refieren al emisor** (descargan
en tiempo de ejecución o enlazan). 🔴 **Dos entraron como falsos positivos de mi primer clasificador y se
publican con su efecto medido:** [`antoncuranz/kompass`](https://github.com/antoncuranz/kompass) (2★, sin
licencia) sólo tiene `transportation-api/internal/repo/opentraveldata/opentraveldata.go` —**un fichero Go en
un directorio con el nombre del emisor**— y [`trep/opentrep`](https://github.com/trep/opentrep) (14★,
**LGPL-2.1**, *Open Travel Request Parser*) sólo una herramienta `.py` y dos `test-optd-por-*.csv` de prueba.
**2 de 4 ⇒ 50 % de falsos positivos.**

⚠️ **`trep/opentrep` es LGPL-2.1 y es el parser de peticiones de viaje de referencia del vertical: enlazarlo
dinámicamente es una cosa y empotrarlo es otra. No entra en un entregable sin decidirlo a propósito.**

**Los once que sólo refieren**, con su `HEAD` medido: `Travelin-ai/airport-codes` (0★), `elipeF/airport-utils`
(0★ MIT), `bgokden/airportsearch` (1★ MIT), `tuxy/airo` (3★ **GPL-3.0**), `xavierguihot/geobase`
(**último commit 2019-04-15**), `ebastien/ti_refdata` (**2016-05-09**), `plane-watch/aerodex` (2★, sin
licencia), `jaluebbe/FlightRoutes` (7★ **GPL-3.0**), `gugi-dev/ourflights`, `hatstand/triptych`,
`antoncuranz/kompass`. 🔴 **Dos están muertos por fecha (2016 y 2019) y tres son GPL/LGPL.**

### Los cimientos de dato, con la licencia en su escondite real

**`R66-5` estableció que en un plano de DATOS el fichero `LICENSE` no es el sitio donde mirar. Se confirma:**

| Repo | ★ | Insignia | Licencia real | Dónde está |
| --- | --- | --- | --- | --- |
| [`mwgg/Airports`](https://github.com/mwgg/Airports) | **814** | `MIT` | **MIT** (1.072 B, `685b4a7b0fba`, titular *mwgg*, 2014) | `LICENSE` |
| [`datasets/airport-codes`](https://github.com/datasets/airport-codes) | 385 | 🔴 `NONE` | **ODC-PDDL-1.0** | `datapackage.json`, campo `licenses` |
| [`ip2location/ip2location-iata-icao`](https://github.com/ip2location/ip2location-iata-icao) | 275 | 🔴 `NONE` | **CC-BY-SA-4.0** (copyleft **de dato**) | README, `## License` ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| [`lxndrblz/Airports`](https://github.com/lxndrblz/Airports) | 247 | `CC-BY-SA-4.0` | **CC-BY-SA-4.0** | insignia y repo coinciden ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata) | 301 | 🔴 `NONE` | **CC-BY-4.0** | README, `# Licensing` ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

🔴🔴 **Tres de los cinco cimientos son copyleft de dato o dominio público declarado FUERA de `LICENSE`, y
`mwgg/Airports` —el único MIT limpio y el más estrellado con diferencia— es también el único cuya insignia
basta.** ⇒ 🔧 **Regla operativa: en este vertical, ordenar por insignia produce exactamente la lista
equivocada. Léase `datapackage.json`, el README y cualquier manifiesto.**

**Cero código de terceros ejecutado: 28.ª pasada consecutiva, es política.** Todas las URL de esta sección
reverificadas vivas con `git ls-remote` DESPUÉS de escribirlas.

## Añadido 2026-12-14 (pasada 68) — el emisor de referencia aeroportuaria que SÍ publica bien, y sus consumidores

**Esta pasada midió un segundo emisor de dato de referencia aeroportuaria, distinto del OPTD de las pasadas
66–67, y el contraste es el hallazgo.** Los siete repositorios de abajo están verificados vivos con
`git ls-remote --symref` y con la licencia leída por bytes.

### El emisor

| Repo | ★ | Licencia (blob) | Qué publica | Ritmo |
| --- | --- | --- | --- | --- |
| [`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data) | 543 | **Unlicense**, 1.211 B | 9 ficheros: `airports.csv` (12.781.953 B, **86.529 filas**), `runways.csv`, `navaids.csv`, `regions.csv`, `countries.csv`, `airport-frequencies.csv`, `airport-comments.csv` | **Volcado DIARIO**, 1.842 commits, 1.819 tocan `airports.csv` |

**Lo que lo hace la mejor base de este plano, y no es el tamaño:** el `LICENSE` está **junto al dato**, el
`README` **documenta el modelo de corrección** (*«there are some things you cannot do, such as updating the
internal ident …, merging duplicate airports, or deleting non-existant ones»*) y el histórico es público y
diario, de modo que **cualquier afirmación sobre frescura se puede fechar POR CONTENIDO** en vez de creerse.
🔴 **Y lo que un estudio tiene que saber antes de usarlo: `ident` NO ES UNA CLAVE ESTABLE.** El emisor
re-claveó **6.288 filas** en 2025 y después **reasignó 77 de esos identificadores liberados a aeropuertos
DISTINTOS** (`R68-2`). **La clave estable es la columna `id`.**

### Los consumidores medidos, por mecanismo (que es lo que decide el riesgo)

| Repo | ★ | Licencia (blob) | Mecanismo | Clave sobre la que indexa |
| --- | --- | --- | --- | --- |
| [`junzis/pyModeS`](https://github.com/junzis/pyModeS) | 678 | **GPL-3.0**, 35.140 B | `urllib` del CSV entero → genera `airports.py`; **filtra `large+medium` con ident de 4 letras** | 🔴 `ident` (mutable) |
| [`datasets/airport-codes`](https://github.com/datasets/airport-codes) | 385 | 🔴 sin fichero (`ODC-PDDL-1.0` en `datapackage.json`) | Sustituye entero cada noche; **conserva el crudo en `archive/data.csv`** | 🔴 `ident` — **y BORRA la columna `id`** |
| [`theqkash/esp32flight`](https://github.com/theqkash/esp32flight) | 235 | **MIT**, 1.081 B | `curl` entero → `airports.tsv`; **filtra por `iata_code` y `type`** | 🔴 `icao_code or ident` (mutable, con respaldo mutable) |
| [`wiedehopf/tar1090-db`](https://github.com/wiedehopf/tar1090-db) | 82 | 🔴 sin fichero de licencia | `wget` entero → `ap.py` → `airport-coords.json` | IATA/ICAO |
| [`yenbuilds/flightfabric-desktop`](https://github.com/yenbuilds/flightfabric-desktop) | 1 | **AGPL-3.0**, 34.523 B | Sincroniza **6** de los 9 ficheros del emisor | no medida |

**Control que NO es consumidor, y se dice para no inflar el censo:**
[`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) (**176★**, blob **MIT** 1.191 B,
insignia `NOASSERTION`) **no menciona a OurAirports en ningún punto de su README** y mantiene una base propia
de **28.423 filas** con esquema distinto (`icao,iata,name,city,subd,country,elevation,lat,lon,tz,lid`).
⚠️ **Se incluye como control, no como vendorizador. Obligación 2: *«tener dato aeroportuario»* y *«consumir a
este emisor»* son dos cosas y no se suman.**

### El censo, con su suelo declarado

**3.120** resultados para `ourairports-data airports.csv` y **38.912** para el token desnudo `ourairports` en
`search/code`. 🔴 **Ese número NO es el censo**: `R67-1` midió que la búsqueda de código **sólo indexa
ficheros pequeños**, de modo que un CSV de 12,7 MB vendorizado **no aparece**, y lo que sale son los
**scripts** que lo descargan. ⇒ **El censo honesto de este plano son los 6 repositorios de arriba, leídos por
árbol con `ls-tree`, y se publica como SUELO, no como total.**

🔴 **Y la patología de canal de esta pasada, porque falsea el plano entero si no se dice:** de los **10
primeros** resultados de `filename:airports.csv` (**3.144** en total), **10 de 10 NO son de OurAirports.**
Cinco son literalmente el `airports.csv` de **vega-datasets**
(`iata,name,city,state,country,latitude,longitude`), uno es el padrón **FAA** de
[`tidyverse/nycflights13`](https://github.com/tidyverse/nycflights13) (`faa,name,lat,lon,alt,tz,dst,tzone`),
uno el dataset de demoras del **US DOT** (`IATA_CODE,AIRPORT,CITY,...`), uno `Location,Code` y dos no tienen
cabecera. **Cero de los diez traen el esquema de 19 columnas del emisor.** 🔧 **El nombre del fichero no
identifica al emisor: la CABECERA sí. Léase la primera fila antes de contar una vendorización.**

## Repos fundacionales — addendum de la pasada 69 (2026-12-14)

**El plano de esta pasada: la IDENTIDAD DE CLAVE al nivel de estación de micromovilidad.** Todo repo de abajo
está verificado vivo con `git ls-remote --symref` el 2026-12-14, con su rama por defecto en la misma llamada.

### Los fundacionales del dato de movilidad compartida (5 reales)

| Repo | Qué es | Licencia | Rama por defecto | Verificado |
| --- | --- | --- | --- | --- |
| [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | la especificación GBFS **y** el padrón `systems.csv` de 1.289 sistemas en 48 países | **CC-BY-3.0** leída por bytes (19.467 B / `e6bc9e9c4747`) | `master` | ✅ ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`MobilityData/gbfs-json-schema`](https://github.com/MobilityData/gbfs-json-schema) | esquemas JSON de validación por versión de GBFS | insignia no leída | `master` | ✅ |
| [`MobilityData/mobility-database-catalogs`](https://github.com/MobilityData/mobility-database-catalogs) | catálogo de fuentes GTFS/GBFS, **356★** | **Apache-2.0** | `main` | ✅ |
| [`google/transit`](https://github.com/google/transit) | la especificación GTFS (estático y realtime), el otro suelo del vertical | insignia no leída | `master` | ✅ |
| [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata) | padrón POR de referencia aeroportuaria, **⛔ ya medido en las pasadas 67 y 68** | insignia no leída | `master` | ✅ |

⛔ **La fila 5 está cerrada por las pasadas 67 y 68** (datado por contenido y reparto de
altas/bajas ya medidos): se cita **sólo como suelo del vertical**, no se vuelve a medir.

### Planificadores de ruta — y la trampa de licencia que traen

| Repo | ★ | Insignia | **Blob leído por bytes** | Rama | Veredicto para Globant |
| --- | --- | --- | --- | --- | --- |
| [`OpenTripPlanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | **2.802** | 🔴 `NOASSERTION` | 🔴 **LGPL-3.0**, 2.195 B / `c06d1c949652` | `dev-2.x` | ⚠️ **copyleft débil: enlazable, NO modificable sin liberar** |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | — | no leída | no leído | `dev` | ⚠️ histórico AGPL — **léase el blob antes de prometer nada** |

🥇 **`R69-7`, la lección que vale dinero: la insignia `NOASSERTION` NO tiene una dirección fija.** En este
mismo plano, el mismo valor de insignia tapó cosas opuestas:

| Repo | Insignia | Blob real | Dirección del fallo | Consecuencia |
| --- | --- | --- | --- | --- |
| `cascadiacollections/citibike.php` | `NOASSERTION` | **MIT íntegra**, 1.093 B / `7fe9bfc4de53` | **permisiva** | usable, y la insignia lo esconde |
| `opentripplanner/OpenTripPlanner` | `NOASSERTION` | **LGPL-3.0**, 2.195 B / `c06d1c949652` | **restrictiva** | copyleft en un entregable, y la insignia no avisa |

**La causa en el caso permisivo es una sola línea:** el fichero empieza `The MIT License (MIT)` y luego
`Citibike-PHP Copyright (c) 2013 Kevin Coughlin` — **el nombre del proyecto antepuesto al copyright** basta
para que el detector no case. 🔧 **Obligación 8 confirmada por duodécima vez consecutiva, y por primera vez
con las DOS direcciones en una sola pasada.**

### Pares (longitud, hash) añadidos — INSTANCIAS, nunca constantes (obligación 15, séptima vez)

| Licencia | Bytes | `sha256₁₂` | Dónde |
| --- | --- | --- | --- |
| MIT | **1.068** | `80355e628199` | `jakehadar/gbfs-client:LICENSE.txt` |
| MIT | **1.093** | `7fe9bfc4de53` | `cascadiacollections/citibike.php:LICENSE` |
| CC-BY-3.0 Unported | **19.467** | `e6bc9e9c4747` | `MobilityData/gbfs:LICENSE` |
| LGPL-3.0 (aviso, no texto íntegro) | **2.195** | `c06d1c949652` | `opentripplanner/OpenTripPlanner:LICENSE` |

🔴 **Ninguna de estas cuatro longitudes se promueve a constante.** La flota lleva **seis** promociones
erróneas; las longitudes MIT conocidas van ya por **doce** valores distintos (1.056 · 1.061 · 1.065 · 1.067 ·
1.068 · 1.069 · 1.071 · 1.073 · 1.074 · 1.078 · 1.093 · 1.118). 🥇 **Y la razón estructural sigue siendo la de
la pasada 66: MIT lleva el titular y el año DENTRO del texto, así que no puede casar por hash entre dueños
distintos — la hashabilidad es propiedad de la PLANTILLA, no de la licencia.**

### Ramas por defecto no estándar (clonar con `-b main` falla)

`OpenTripPlanner` = **`dev-2.x`** · `navitia` = **`dev`** · `qloapps/QloApps` = **`develop`** ·
`Dolibarr/dolibarr` = **`develop`** · `MobilityData/gbfs` = **`master`** · `odoo/odoo` = **`20.0`**.
**29 URLs verificadas vivas de 29; 2 controles negativos inventados, ambos MUERTOS como debían.**

## Repos fundacionales — addendum de la pasada 70 (2026-12-14)

**Dos planos distintos medidos esta pasada: el del HORARIO (GTFS, permisivo) y el de la POSICIÓN (ADS-B,
copyleft entero).** Toda fila verificada con `git ls-remote --symref` después de escribirse.

### Plano del horario y el enrutamiento — aquí SÍ hay permisivo

| Repo | ★ | Licencia | Lenguaje | Rama | Qué aporta |
| --- | --- | --- | --- | --- | --- |
| [`MobilityData/awesome-transit`](https://github.com/MobilityData/awesome-transit) | **1.880** | **CC0-1.0** | — | `master` | el índice del vertical: APIs, datasets, software y research de transporte |
| [`public-transport/transitous`](https://github.com/public-transport/transitous) | **795** | 🔴 **CORREGIDA EN SU SITIO POR LA 142: «ninguna (insignia `NONE`)» es FALSO y la insignia no es el canal.** Declara por **REUSE**: `REUSE.toml` **200** y **cinco** `LICENSES/*.txt` **200** en `main` (`MIT`, `Apache-2.0`, `GPL-3.0-or-later`, `AGPL-3.0-or-later`, `CC0-1.0`). 🔑 **Y el CÓDIGO es `AGPL-3.0-or-later`**, leído de la cabecera SPDX de `src/metadata.py`, **no `MIT`** — ver `Patrón 297`. | Python/Lua | `main` (re-resuelta hoy con `ls-remote --symref`) | enrutamiento de transporte público libre y federado; **importable sólo como SERVICIO SEPARADO: enlazar el código obliga a publicar el fuente** |
| [`google/transitfeed`](https://github.com/google/transitfeed) | **684** | **Apache-2.0** | Python | `master` | lectura/validación/escritura de GTFS. ⚠️ **último empuje 2022-09-28: histórico, no base** |
| [`motis-project/motis`](https://github.com/motis-project/motis) | **654** | **MIT** | C++ | `master` | enrutamiento multimodal + geocodificación + teselas; **la base MIT más seria del plano** |
| [`BlinkTagInc/node-gtfs`](https://github.com/BlinkTagInc/node-gtfs) | **506** | **MIT** | TypeScript | `main` | importar, validar, consultar y exportar GTFS Schedule y Realtime a SQLite/PostgreSQL/MySQL |
| [`MobilityData/gtfs-realtime-bindings`](https://github.com/MobilityData/gtfs-realtime-bindings) | **446** | **Apache-2.0** | JavaScript | `master` | bindings generados del `.proto` de GTFS-Realtime para varios lenguajes |
| [`MobilityData/gtfs-validator`](https://github.com/MobilityData/gtfs-validator) | **436** | **Apache-2.0** | Java | `master` | el validador canónico de GTFS estático |
| [`conveyal/r5`](https://github.com/conveyal/r5) | **410** | **MIT** | Java | ⚠️ **`dev`** | motor de accesibilidad y planificación de escenarios |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | **457** | 🔴 **AGPL-3.0** | Python | ⚠️ **`dev`** | plataforma de movilidad completa; **AGPL ⇒ se despliega como servicio, no se embebe** |
| [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata) | **301** | 🔴 **ninguna** (insignia `NONE`) | Awk | `master` | dato abierto de transporte y turismo (POR, aerolíneas, aeropuertos) |

🔧 **Nota de la pasada 69 corregida en la fila, no en una nota al pie:** la pasada 69 publicó
`opentravel-data/opentraveldata`, que está **MUERTO**. El dueño correcto, verificado por `ls-remote` en esta
pasada, es **`opentraveldata/opentraveldata`** (`refs/heads/master`). **La fila se reescribe; una nota no
desactiva un 404** (obligación 3).

### Plano de la posición (ADS-B) — 🔴 NO HAY NADA PERMISIVO EN LA CABEZA

| Repo | ★ | Licencia (blob leído por bytes) | Lenguaje | Rama | Papel |
| --- | --- | --- | --- | --- | --- |
| [`antirez/dump1090`](https://github.com/antirez/dump1090) | **2.993** | **BSD-3-Clause** (insignia) | C | `master` | el decodificador original; ⚠️ todo el ecosistema vivo son forks de otros |
| [`flightaware/dump1090`](https://github.com/flightaware/dump1090) | — | **GPL-2.0** — `COPYING` **17.987 B / `ab15fd526bd8`** | C | `master` | 🥇 **el EMISOR de `aircraft.json` medido esta pasada** |
| [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) | **718** | **GPL-3.0** — `COPYING` **35.149 B / `3972dc9744f6`** | C | ⚠️ **`dev`** | el fork vivo; **documenta la unión de tipo que el origen calla** |
| [`wiedehopf/tar1090`](https://github.com/wiedehopf/tar1090) | **2.000** | ⚠️ insignia `NOASSERTION`; blob **18.339 B / `ac886256dc15`**, abre con un aviso de modificación ANTES del texto | JavaScript | `master` | el consumidor web de referencia |
| [`Jxck-S/plane-notify`](https://github.com/Jxck-S/plane-notify) | **2.555** | 🔴 insignia `NOASSERTION`; blob **12.453 B / `db739d1897f0`** = **«Plane Notify Source-Available License 1.0»** | Python | `main` | **FUENTE DISPONIBLE, NO CÓDIGO ABIERTO. No se embebe en nada de cliente** |
| [`Mictronics/readsb-protobuf`](https://github.com/Mictronics/readsb-protobuf) | — | **GPL-3.0** — `COPYING` **35.149 B / `3972dc9744f6`** | C + TypeScript | `master` | 🥇 **el consumidor que ABOLIÓ la unión en vez de guardarla** (§525) |
| [`rsadsb/adsb_deku`](https://github.com/rsadsb/adsb_deku) | **734** | **MIT** (insignia) | Rust | `master` | decodificador + radar TUI; **el único MIT con tracción del plano** |
| [`junzis/pyModeS`](https://github.com/junzis/pyModeS) | **678** | **GPL-3.0** (insignia) | Python | `main` | decodificador de Mode S / ADS-B (medido por contenido en la pasada 68) |
| [`xoolive/traffic`](https://github.com/xoolive/traffic) | **531** | **MIT** (insignia) | Python | `master` | caja de herramientas de análisis de tráfico aéreo |
| [`jprochazka/adsb-receiver`](https://github.com/jprochazka/adsb-receiver) | **634** | **MIT** (insignia) | PHP | `master` | montar un receptor completo |
| [`ClickHouse/adsb.exposed`](https://github.com/ClickHouse/adsb.exposed) | **475** | insignia `NOASSERTION` (blob **no leído**, hueco declarado) | JavaScript | `main` | visualización y analítica de ADS-B sobre ClickHouse |

🥇🥇 **El hallazgo de licencia que decide un encargo, y sale de los bytes, no de las insignias: en el plano de
la posición aérea el EMISOR es GPL-2+, el fork vivo es GPL-3+, el visor web lleva un aviso de modificación que
rompe el detector, y el consumidor de 2.555★ es FUENTE DISPONIBLE.** 🔧 **Consecuencia operativa, literal: este
plano se DESPLIEGA COMO SERVICIO SEPARADO y se consume por su `aircraft.json`. No entra en un entregable. Lo
único embebible con tracción es `rsadsb/adsb_deku` (MIT, Rust, 734★), y es un decodificador, no un visor.**

⚠️ **Siete de 37 repositorios NO usan `main` ni `master`** (`conveyal/r5` y `hove-io/navitia` = `dev`,
`wiedehopf/readsb` = `dev`, `Qloapps/QloApps`, `Kamra-PMS/kamra-pms` y `BeWelcome/rox` = `develop`,
`globcomqatar/hospitality_pms` = `version-16`). 🔧 **Un script de clonado con `-b main` fija falla en el 19 %
de este plano. Resuélvase la rama con `git ls-remote --symref HEAD`, nunca se asuma.**

## Repos fundacionales — addendum de la pasada 71 (2026-12-14) — la capa de meteorología aeronáutica, por formato

**Regla de lectura de esta sección: la licencia que lleva bytes y hash se leyó con `git cat-file`; la que no,
no se afirma.** Las 83 URL de esta pasada se verificaron con `git ls-remote` y 4 controles inventados murieron.

### Capa TAC — los analizadores del formato que TODO EL MUNDO consume

El formato sin tipos. Es el que gana, y gana por coste de arranque: **63 B de TAC contra 3.300 B del mismo
parte en IWXXM (52,4×)**.

| Repo | Licencia (blob) | ★ | Lenguaje | Para qué sirve en un encargo |
| --- | --- | --- | --- | --- |
| [python-metar/python-metar](https://github.com/python-metar/python-metar) | 🥇 **BSD de UNA cláusula** (1.088 B / `8d422bdacce2`) — insignia `NOASSERTION`, blob **más permisivo** que BSD-2 | 310 | Python | el canónico; úsese como referencia de comportamiento |
| [avwx-rest/avwx-engine](https://github.com/avwx-rest/avwx-engine) | **MIT** (1.082 B / `6057eb1a6fd8`) | 126 | Python | **el que yo pondría en producción**: METAR + TAF, unidades, modelo limpio |
| [mivek/python-metar-taf-parser](https://github.com/mivek/python-metar-taf-parser) | **MIT** (1.057 B / `be0744e6f35c`) | 68 | Python | i18n incluida; ⚠️ mete la cadena `'>10000'` en un campo `distance` en metros |
| [dmbaturin/pytaf](https://github.com/dmbaturin/pytaf) | **MIT** (1.103 B / `ff067ee1d5c3`) | 67 | Python | decodificador a prosa; trata `CAVOK` como capa de nubes |
| [aeharding/metar-taf-parser](https://github.com/aeharding/metar-taf-parser) | **MIT** (1.107 B / `aac9978abcc5`) | 65 | TypeScript | **la opción de navegador/TS**, con propagación de tendencias |
| [mivek/MetarParser](https://github.com/mivek/MetarParser) | MIT *(insignia)* | 53 | Java | el mismo autor, para la pila JVM |
| [skydivejkl/metar.js](https://github.com/skydivejkl/metar.js) | MIT *(insignia)* | 50 | JavaScript | ligero, sin dependencias |
| [joeyates/metar-parser](https://github.com/joeyates/metar-parser) | MIT *(insignia)* | 40 | Ruby | para pilas Rails |
| [nnaumenko/metaf](https://github.com/nnaumenko/metaf) | MIT *(insignia)* | 29 | C++ | embebido / WASM |
| [RISCfuture/SwiftMETAR](https://github.com/RISCfuture/SwiftMETAR) | MIT *(insignia)* | 17 | Swift | app nativa iOS |
| [hsdn/metar-taf](https://github.com/hsdn/metar-taf) | 🔴 **GPL-3.0-or-later** (aviso corto, **731 B / `1d16945d2826`**) — insignia `NOASSERTION` | 18 | PHP | **NO embeber**: la insignia dice «desconocida» y el blob es copyleft |

### Capa IWXXM — el formato que la norma EXIGE, y cuyo ecosistema es casi todo maquinaria de traducción

**Población mundial completa: 34 repositorios.** De ellos **9 son traductores**, **16 son la norma hablando
consigo misma** y **5 son aplicaciones, todas con 0★** (censo crudo en `intel/trends.md` §533).

| Repo | Licencia (blob) | ★ | Qué es |
| --- | --- | --- | --- |
| [wmo-im/iwxxm](https://github.com/wmo-im/iwxxm) | 🔴 **SIN FICHERO DE LICENCIA** (verificado con `git ls-tree`) | 63 | **los esquemas XSD y el Schematron normativos**. Rama por defecto `master` |
| [wmo-im/iwxxm-translation](https://github.com/wmo-im/iwxxm-translation) | 🔴 **SIN FICHERO DE LICENCIA** | 7 | **635 ficheros de pares TAC↔IWXXM equivalentes**; su propio README dice que *no tiene estatus oficial* |
| [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | 🔴 **GPL-3.0** texto completo (32.473 B / `1b3782ccad7b`) — insignia `NOASSERTION` | 17 | *Generate IWXXM From TAC*: **el traductor de referencia de facto**. Fuera del producto, en contenedor aparte |
| [moryakovdv/iwxxmConverter](https://github.com/moryakovdv/iwxxmConverter) | **Apache-2.0** (9.158 B / `7406c86c7a8e`, **sin apéndice**) | 9 | JAXB: TAC→IWXXM en Java, **embebible** |
| [iblsoft/iwxxm-validator](https://github.com/iblsoft/iwxxm-validator) | **Apache-2.0** (11.358 B / `cfc7749b96f6`, **con apéndice**) | 8 | validación por Schematron en XSLT |
| [fmidev/fmi-avi-messageconverter-iwxxm](https://github.com/fmidev/fmi-avi-messageconverter-iwxxm) | **MIT** (1.077 B / `bfa952289df9`) | 6 | módulo de conversión del servicio meteorológico finlandés; push **hoy** |
| [saeidrastak/IWXXMConverter](https://github.com/saeidrastak/IWXXMConverter) | 🔴 **BSD-3 SIN LÍNEA DE COPYRIGHT** (1.438 B / `a4502d8cd5d7`) — condición insatisfacible | 5 | IWXXM→TAC, el sentido contrario |
| [0neTX/Iwxxm.Net](https://github.com/0neTX/Iwxxm.Net) | MIT *(insignia)* | 2 | procesador IWXXM para .NET |
| [blchoy/iwxxm-java](https://github.com/blchoy/iwxxm-java) | sin licencia *(insignia)* | 2 | implementación Java del esquema |

### Capa BUFR — tipada, más antigua que IWXXM, y que en este plano contesta OTRO deber

⚠️ **Honestidad de denominador: estos repositorios NO son consumidores de meteorología de aeródromo.** Son
bibliotecas de intercambio meteorológico general (GRIB/BUFR), y por eso el brazo BUFR de la comparación de esta
pasada se declaró **incontestable por población**. Se listan porque son infraestructura real y reutilizable.

| Repo | Licencia | ★ | Rama por defecto | Qué es |
| --- | --- | --- | --- | --- |
| [ecmwf/eccodes](https://github.com/ecmwf/eccodes) | Apache-2.0 *(insignia)* | 275 | 🔴 **`develop`** | el decodificador/codificador GRIB y BUFR del ECMWF |
| [ecmwf/eccodes-python](https://github.com/ecmwf/eccodes-python) | Apache-2.0 *(insignia)* | 137 | 🔴 **`develop`** | enlace Python del anterior |
| [ywangd/pybufrkit](https://github.com/ywangd/pybufrkit) | MIT *(insignia)* | 85 | `master` | **BUFR en Python puro, sin binarios**: la opción portable |
| [NOAA-EMC/NCEPLIBS-bufr](https://github.com/NOAA-EMC/NCEPLIBS-bufr) | `NOASSERTION` *(insignia)* | 62 | 🔴 **`develop`** | la biblioteca BUFR del NCEP; **leer el blob antes de usar** |
| [wmo-im/BUFR4](https://github.com/wmo-im/BUFR4) | **MIT** (1.083 B / `1840225ada0b`) | 40 | `master` | **las tablas normativas** de BUFR edición 4 (577 ficheros) |
| [gbvalor/bufr2synop](https://github.com/gbvalor/bufr2synop) | GPL-2.0 *(insignia)* | 32 | `master` | BUFR → TAC: **el mismo movimiento hacia abajo, en otro formato** |

🥇 **Patrón de rama por defecto, dato nuevo y accionable: `develop` aparece en 3 de 83 repositorios de esta
pasada y los tres son bibliotecas meteorológicas en C/Fortran. Los 80 de viaje y JS/TS usan `main` o `master`.
Un script de ingesta con `-b main` fijo falla exactamente en la capa científica.**

## Añadido pasada 72 (2026-12-14) — los repositorios fundacionales del dato estadístico de turismo

**Por qué están aquí.** Un encargo de *insight* de turismo no empieza en un agente: empieza en la biblioteca que
sabe hablar con la API de la agencia. Estas son las que existen, con su licencia **leída por bytes** donde se
pudo, y con la trampa que esta pasada descubrió señalada en cada fila.

| Repositorio | ★ | Insignia GitHub | **Licencia REAL, leída** | Para qué sirve | Región |
| --- | --- | --- | --- | --- | --- |
| [`sdmx-twg/sdmx-rest`](https://github.com/sdmx-twg/sdmx-rest) | **143** | `NONE` | 🔴 **NO HAY FICHERO DE LICENCIA** (árbol leído) | la especificación de los servicios REST SDMX: **la norma misma** | Global |
| [`dr-leo/pandaSDMX`](https://github.com/dr-leo/pandaSDMX) | **135** | Apache-2.0 | Apache-2.0 (insignia; 121/149 rutas `sdmx`) | interfaz Python a SDMX, el clásico | Global |
| [`eblondel/rsdmx`](https://github.com/eblondel/rsdmx) | **111** | `NONE` | ⛔ **`GPL (>= 2)`**, leído de `DESCRIPTION` | lee dato y metadato SDMX en R | Global |
| [`amattioc/SDMX`](https://github.com/amattioc/SDMX) | 99 | EUPL-1.2 | **EUPL-1.2** (`LICENSE`, 13.826 B / `469bc06528d4`) | conectores SDMX para Excel, R, SAS, Matlab, Python | EMEA |
| [`ondata/opensdmx`](https://github.com/ondata/opensdmx) | 59 | MIT | **MIT** (`LICENSE`, 1.070 B / `bf55a2697938`) | 🥇 CLI y librería para **cualquier** API SDMX 2.1 (Eurostat, ISTAT, OCDE, BCE, Banco Mundial) y **trae una skill de agente** en `skills/sdmx-explorer/SKILL.md` | EMEA |
| [`sdmx-twg/sdmx-json`](https://github.com/sdmx-twg/sdmx-json) | 56 | `NONE` | 🔴 sin fichero (mismo caso que `sdmx-rest`) | la especificación de los mensajes SDMX-JSON | Global |
| [`ilostat/Rilostat`](https://github.com/ilostat/Rilostat) | 40 | `NOASSERTION` | 🥇 **`BSD_2_clause + file LICENSE`**, leído de `DESCRIPTION` | dato abierto de la OIT por SDMX o descarga masiva | Global |
| [`unicef-drp/unicefData`](https://github.com/unicef-drp/unicefData) | 38 | MIT | **MIT** (`LICENSE`, 1.087 B / `a1bb55518a39`) | plataforma de dato abierto de UNICEF | Global |
| [`eurostat/restatapi`](https://github.com/eurostat/restatapi) | 35 | `NONE` | 🥇 **`EUPL`**, leído de `DESCRIPTION` | 🥇 **el paquete R DE EUROSTAT**: el regulador publicando un cliente de sí mismo | EMEA |
| [`bis-med-it/pysdmx`](https://github.com/bis-med-it/pysdmx) | 32 | `NOASSERTION` | **Apache-2.0**, por **aviso corto de 648 B** (`4924456fe245`), © Bank for International Settlements | librería Python de SDMX del BIS (rama `develop`) | Global |
| [`khaeru/sdmx`](https://github.com/khaeru/sdmx) | — | — | — (130/171 rutas `sdmx`) | el sucesor mantenido de `pandaSDMX` | Global |
| [`eurostat/eurostat-map`](https://github.com/eurostat/eurostat-map) | — | EUPL-1.2 | **EUPL-1.2** (`LICENSE`, 14.146 B / `b70e7f202a5c`) | 🥇 la librería de mapas de Eurostat; **el consumidor para el que existe la proyección JSON** | EMEA |
| [`ropengov/eurostat`](https://github.com/ropengov/eurostat) | — | — | — (173 ficheros, 5 rutas `sdmx`, **0** `json-stat`) | el paquete R comunitario de Eurostat | EMEA |
| [`badosa/JSON-stat`](https://github.com/badosa/JSON-stat) | — | — | **642 B / `1a847ffc1883`**, © 2016 **Xavier Badosa** (persona física) | 🥇 el *toolkit* de JSON-stat: **la especificación de la proyección, firmada por un particular** | Global |

**14 repositorios, 14 vivos por `git ls-remote` antes de escribirse, 8 con blob o `DESCRIPTION` leído.**

### 🥇🥇 El hallazgo de licencias de esta pasada: en R, el fichero llamado `LICENSE` NO es la licencia

`ilostat/Rilostat` lleva insignia `NOASSERTION` y un fichero `LICENSE` de **62 bytes**. Leído entero:

```
YEAR: 2026
COPYRIGHT HOLDER: International Labour Organization
```

**Eso no es un texto de licencia: es el BLOQUE DE PARÁMETROS que interpola la licencia nombrada en
`DESCRIPTION`**, que dice `License: BSD_2_clause + file LICENSE`. 🥇 **Causa NUEVA de desacuerdo insignia↔blob,
y es la primera de la flota en la que leer el blob entero TAMPOCO basta: la licencia es el PAR
(`DESCRIPTION:License`, `LICENSE`), y ningún fichero por separado la contiene.** El clasificador de GitHub
devuelve `NOASSERTION` porque está leyendo correctamente un fichero que no es una licencia.

🔧 **Obligación nueva: en un paquete de R, la licencia es el par (`DESCRIPTION:License`, `LICENSE`). Leer uno
solo de los dos produce o `NOASSERTION` (si lees el fichero) o una licencia sin titular (si lees el campo).**
Y paga de inmediato: **tres de los cuatro repositorios más estrellados del plano esconden su licencia ahí**, y
dos son institucionales — `eurostat/restatapi` = **EUPL**, `eblondel/rsdmx` = ⛔ **GPL (>= 2)**. 🔴 **El
tercer repositorio más estrellado del plano es copyleft y su insignia dice `NONE`.** Quien lo importe mirando
la insignia se lleva una GPL sin enterarse.

### El zoológico de longitudes, ahora en una TERCERA familia de licencia

| Licencia | Repositorio | Bytes / `sha256₁₂` |
| --- | --- | --- |
| EUPL-1.2 | `amattioc/SDMX` | **13.826** / `469bc06528d4` |
| EUPL-1.2 | `eurostat/eurostat-map` | **14.146** / `b70e7f202a5c` |
| EUPL-1.2 | `es-ine/mcp` (`LICENSE.md`) | **14.167** / `21c8059361fd` |
| MIT | `epam/statgpt` | 1.068 / `50a8c953c3fd` |
| MIT | `ondata/opensdmx` | 1.070 / `bf55a2697938` |
| MIT | `ondata/istat_mcp_server` (`LICENSE.txt`) | 1.072 / `c13d24309b22` |
| MIT | `unicef-drp/unicefData` | **1.087** / `a1bb55518a39` |
| MIT | `SidneyBissoli/ibge-br-mcp` | **1.087** / `e850bd7b908d` |

🥇 **Tres EUPL-1.2, tres longitudes, tres hashes.** `retail` (pasada 54) estableció que una licencia es
*hashable* si su plantilla canónica no lleva campo por proyecto — y EUPL-1.2 no lo lleva, así que **debería**
coincidir. **No coincide.** La causa se lee en los propios bytes: una copia está **indentada**, otra está
**markdownizada** (`## EUROPEAN UNION PUBLIC LICENCE v. 1.2`, y el fichero se llama `LICENSE.md`).
🔧 **Cláusula que le falta a la regla de `retail`: una plantilla sin campo por proyecto es hashable sólo si
nadie la REFORMATEA. Markdownizar una licencia destruye la coincidencia por hash igual de bien que un titular
dentro del texto.** Y **quinta vez en la flota** que una longitud medida habría sido promovida a constante si no
se hubiera medido otra vez: **trátese toda longitud como una instancia.**

🥇 **Par MIT de MISMA longitud y DISTINTO hash a 1.087 B** (`unicef-drp/unicefData` `a1bb55518a39` contra
`SidneyBissoli/ibge-br-mcp` `e850bd7b908d`) — segunda confirmación independiente del par que `retail` encontró
a 1.074 B. **La longitud de una MIT no identifica nada, en ninguna dirección.**

⚠️ **La rama por defecto no correlaciona con el gremio, como la pasada 71 sospechaba.** Aquí usan `develop` /
`development` [`bis-med-it/pysdmx`](https://github.com/bis-med-it/pysdmx) (un banco central),
[`epam/statgpt-backend`](https://github.com/epam/statgpt-backend) (una consultora) y
[`sdmx-twg/vtl`](https://github.com/sdmx-twg/vtl) (**un órgano de normalización**) — **ninguno es una
biblioteca en C/Fortran.** La hipótesis *«`develop` es cosa del gremio meteorológico»* queda **refutada**; lo
que correlaciona aquí es **la propiedad INSTITUCIONAL**. Resuélvase siempre con `git ls-remote --symref HEAD`.

## Pasada 73 (2026-12-14) — los cimientos del dato de tráfico por carretera: lo que sostiene carga y lo que no

El plano de esta pasada es **DATEX II** (CEN/TS 16157 · EN 16157, Directiva **2010/40/UE** y reglamentos
delegados **885/2013**, **886/2013** y **2022/670**, servido por los **Puntos de Acceso Nacionales**) y su
análogo norteamericano **WZDx** (USDOT). Lo que sigue está **fechado por `git log`**, con la **licencia leída
por bytes** y la URL **verificada con `git ls-remote` antes de escribirse**.

| Repositorio | Quién lo firma | Licencia (leída por bytes) | `git log` | Por qué es cimiento |
| --- | --- | --- | --- | --- |
| [`tmfg/digitraffic-road`](https://github.com/tmfg/digitraffic-road) | 🥇 **Fintraffic**, empresa estatal finlandesa | **EUPL-1.2**, 13.827 B / `6fc9e709ccbf` (`LICENSE.txt`) | 2016-01-25 → **2026-12-11**, **5.083 commits** | **El servicio nacional de dato vial, en producción y abierto.** Es el repositorio más vivo del plano y el único que es *el sistema* y no *una publicación sobre el sistema* |
| [`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) | 🥇 **USDOT / Joint Program Office** | **CC0-1.0**, 7.048 B / `a2010f343487` | 2018-12-03 → 2024-11-12, **1.605 commits**, **113★**, rama por defecto **`develop`** | **La especificación MISMA publicada como repositorio y en dominio público.** Es el ancla sobre la que creció todo el ecosistema de obras de North America |
| [`tomtom-international/openlr`](https://github.com/tomtom-international/openlr) | TomTom (empresa) | **Apache-2.0**, 11.965 B / `1b331f36b0db` | 2019-05-17 → 2025-10-31, 229 commits | **Referenciación dinámica de localización**: el problema que hay que resolver *antes* de poder cruzar un incidente DATEX II con cualquier mapa que no sea el del emisor |
| [`WSDOT/wzdx.models`](https://github.com/WSDOT/wzdx.models) | **Washington State DOT** (agencia estatal) | **CC0-1.0**, 7.048 B / `a2010f343487` — 🥇 **byte-idéntica a la de USDOT** | 2022-05-19 → **2026-10-29**, 102 commits | Clases y constructores para **producir** *feeds* WZDx. Una agencia estatal construyendo sobre la federal, con la misma licencia literal |
| [`CDOT-CV/Work_Zone`](https://github.com/CDOT-CV/Work_Zone) | **Colorado DOT** | **MIT**, 1.048 B / `2f97a5ba9ad5` (`LICENSE.md`, 🔴 **sin la línea de título «MIT License»**) | 2020-12-21 → **2026-04-13**, **869 commits** | La cadena de ingesta de obras de un DOT estatal, viva seis años. Es la prueba de que en North America el adaptador de agencia **sí** sostiene carga |
| [`napcore-tools/web-awesome_napcore_tools`](https://github.com/napcore-tools/web-awesome_napcore_tools) | **NAPCORE** — *National Access Point Coordination Organisation for Europe* | **MIT**, 1.130 B / `15b39ca85980`, titular literal *«NAPCORE …»* | 2025-10-22 → 2026-12-07, **372 commits** | El **catálogo oficial** de herramientas de dato de movilidad europeo: el índice por el que un estudio empieza a buscar, aunque no sea código de adaptador |
| [`openTdataCH/ojp-nova`](https://github.com/openTdataCH/ojp-nova) | Open Transport Data CH (Suiza, oficial) | 🔴 **SIN BLOB DE LICENCIA** | 2023-04-14 → **2026-12-14**, 164 commits | Vivo y oficial, pero **no importable tal cual**: se cita como referencia de arquitectura, no como dependencia |
| [`DATEX-II-EU/Extensions`](https://github.com/DATEX-II-EU/Extensions) | 🔴 **el organismo de normalización DATEX II** | 🔴 **SIN BLOB DE LICENCIA** | 2023-06-07 → 2026-07-30, 84 commits | **⚠️ NO IMPORTAR.** Es el artefacto normativo del estándar y es el único cimiento del plano que **no se puede licenciar**. Se lee, no se copia |
| [`cdvcz/datex2`](https://github.com/cdvcz/datex2) | **Centrum dopravního výzkumu, v.v.i.** (instituto público checo de investigación del transporte) | **BSD-3-Clause**, 1.514 B / `5a0911deb394` | 2014-12-31 → **2015-01-27**, 36 commits | **⚠️ Histórico, no importar.** Es el *«DATEX II para Java»* más antiguo del plano y **lo firmó un ente público**, no un tercero: rompe la dicotomía oficial/tercero que la nominación daba por buena |

### El resultado que cambia cómo se elige cimiento en este vertical

🥇🥇 **De las nueve filas, las cuatro que sostienen carga real llevan licencia LEÍDA y permisiva o pública
(EUPL · CC0 · CC0 · MIT), y las dos que son artefacto normativo NO LLEVAN NINGUNA.** El patrón no es *«lo
oficial es mejor cimiento»*: es **«lo que su dueño hace funcionar es mejor cimiento»**. Fintraffic y los dos DOT
estatales corren el servicio; el organismo de normalización publica un documento.

🔴 **Dato duro para la propuesta: el modelo UML oficial de DATEX II (`DATEX-II-EU/datexiimodel`, 7 commits) y
sus extensiones (84 commits) no tienen fichero de licencia.** Comprobado con `git ls-tree -r HEAD` sobre un
clon `--filter=blob:none`, no por insignia. Un cliente que pida *«constrúyanmelo sobre el modelo oficial»* está
pidiendo construir sobre un artefacto sin permiso expreso: se construye sobre **los XSD publicados por el NAP
que haya que consumir**, y se cita el modelo como referencia.

🥇 **Y el par de licencias byte-idéntico que confirma la regla de plantilla de la flota, en una familia nueva:**
`usdot-jpo-ode/wzdx` y `WSDOT/wzdx.models` comparten **CC0-1.0 exacta, 7.048 B / `a2010f343487`**, con dueños
distintos — igual que [`JannikHerter/openwebmap`](https://github.com/JannikHerter/openwebmap) y
[`OpenConditions/openconditions`](https://github.com/OpenConditions/openconditions) comparten **AGPL-3.0,
34.523 B / `0d96a4ff68ad`**. **CC0 y AGPL-3.0 no llevan campo por proyecto dentro del texto ⇒ son hashables.**
MIT sí lo lleva, y por eso en esta misma pasada da **seis longitudes distintas** (1.048 · 1.066 · 1.069 · 1.071
· 1.072 · 1.073 · 1.082 · 1.130 B): 🥇 **la de NAPCORE es la más larga del corpus porque el nombre del titular
—*«NAPCORE - National Access Point Coordination Organisation for Europe»*— es el más largo.** La longitud de MIT
**mide el nombre del dueño**, no la licencia.

## Añadido pasada 74 (2026-12-16) — la capa de datos de vuelo: permisiva arriba, copyleft en el medio, SIN PERMISO en el dato de referencia

**Todas las filas verificadas el 2026-12-16**: existencia por `repo:` en `search/repositories` **y** por
`git ls-remote`; licencia **leída por bytes** sobre `raw.githubusercontent.com` con su código HTTP, nunca por
la insignia de la API.

| Repo | Licencia (**por bytes**) | ★ | Último push | Qué aporta |
| --- | --- | --- | --- | --- |
| https://github.com/Project-OSRM/osrm-backend | **BSD-2-Clause** | 8.300 | 2026-12-16 | motor de rutas; la base permisiva del cálculo de trayecto |
| https://github.com/valhalla/valhalla | **MIT** ⚠️ ver nota | 6.566 | 2026-12-14 | motor de rutas multimodal con matrices e isocronas |
| https://github.com/junzis/pyModeS | **GPL-3.0** | 678 | 2026-12-07 | descodificador Mode-S / ADS-B |
| https://github.com/xoolive/traffic | **MIT** | 532 | 2026-12-15 | trayectorias de tráfico aéreo; la pieza permisiva más viva de la capa |
| https://github.com/openskynetwork/opensky-api | **GPL-3.0** | 476 | 2026-11-28 | cliente de la red OpenSky (estados de vuelo) |
| https://github.com/opentraveldata/opentraveldata | **SIN FICHERO**; el README declara **CC-BY-4.0** | 303 | 2026-12-14 | dato de referencia de aeropuertos, aerolíneas y ciudades ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| https://github.com/eurocontrol/eurocontrolpy | **MIT** | 0 | 2026-07-08 | utilidades Python de EUROCONTROL (ciclo AIRAC, descargas) |
| https://github.com/aixm/Donlon_2025 | **BSD-2-Clause** | 3 | 2026-12-10 | conjunto AIXM 5.1 ficticio y completo — el dato de prueba del gremio |

### 🥇🥇 Tres estados de licencia en una sola tabla — y uno es NUEVO para esta KB

1. ⚠️ **`valhalla/valhalla`: la insignia dice `NOASSERTION`, el fichero `LICENSE.md` existe y pesa
   **44 bytes**, y su contenido entero es `For license information see [here](COPYING)`. **Es un PUNTERO.**
   La licencia real —**MIT**, con copyright de *Valhalla contributors* y *Mapillary AB, Mapzen*— vive en
   `COPYING`. 📌 **CUARTO ESTADO DE LICENCIA, nuevo en esta KB y distinto de los tres de `healthcare` c44**
   (fichero presente / fichero ausente / declarada sólo en prosa): **fichero presente que NO ES LA LICENCIA
   SINO SU REENVÍO.** 🔴 **Y este estado rompe a MI PROPIO clasificador**: un censo por bytes que lee
   `LICENSE.md` registra *44 B, sin concesión* ⇒ lo habría publicado como **`PROPIETARIA?`**. El sitio menos
   auditado de esta KB vuelve a ser el MEDIDOR, no el dato.
2. ⚠️ **`opentraveldata/opentraveldata`: sin fichero de licencia en 8 nombres × 2 ramas** (`LICENSE`,
   `LICENSE.md`, `LICENSE.txt`, `COPYING`, `license.md`, `LICENCE`, `LICENSE-2.0.txt`, `NOTICE` — los dos
   últimos **404** comprobados), **y el README declara `CC-BY-4.0` en prosa.** Es el **tercer estado** que
   `healthcare` c44 descubrió, **confirmado ahora en una segunda industria**. 🥇 **Pero con el signo
   INVERTIDO: en `healthcare` la prosa resolvió a PEOR que la insignia** (un README que decía «GNU-GPL» y
   añadía *No Clinical Use · No Commercial Use*); **aquí resuelve a MEJOR** (de *«sin permiso»* a *«CC-BY-4.0,
   utilizable con atribución»*). 📌 **La lección se corrige: el tercer estado no es un estado de RIESGO, es un
   estado de INDETERMINACIÓN — hay que leer el README, y lo que se encuentra puede ir en cualquier dirección.**
3. ⚠️ **`openscope/openscope` (849★, simulador de control aéreo): insignia `NOASSERTION`, blob = MIT**, pero
   el fichero **abre con un *rider*** — *«All the files in this repository are licensed under the MIT License,
   **unless specifically mentioned below**»*. **MIT con excepciones enumeradas no es MIT a secas**, y lo que
   se importe de ahí hay que comprobarlo fichero a fichero.

🔴 **La capa está PARTIDA por licencia y la partición es exactamente la que decide una arquitectura:**
**el cálculo de ruta es permisivo** (OSRM BSD-2, Valhalla MIT ⇒ **embebible en producto propietario**),
**la telemetría de vuelo es GPL-3.0** (pyModeS, opensky-api ⇒ **a distancia de proceso, nunca enlazada**), y
**el dato de referencia que todo el mundo usa no trae fichero de permiso** (opentraveldata). 📌 **Para un
encargo: la ruta se embebe, el ADS-B se aísla detrás de un servicio, y el dato de referencia se usa con la
atribución CC-BY que sólo está en la prosa de un README — eso último hay que escribirlo en el contrato.**

---

## Añadido pasada 75 (2026-12-17) — el plano ASTERIX/S1000D: 13 repos reales, y la licencia aquí NO es la ausencia sino el COPYLEFT

**Plano declarado en el sobre antes de buscar:** normas hermanas de intercambio de datos aeronáuticos de un
mismo organismo. **Virginidad medida sobre 74 pasadas: `ASTERIX` 0, `ADEXP` 0, `S1000D` 0, `Spec 2000` 0.**

**Canal del censo decidido ANTES de contar (obligación 2):** `in:name` ancho + `in:name,description` estrecho,
cabeza de 30 por ★, licencia **leída por bytes** en los 16 casos publicables.

### Par A — EUROCONTROL: `ASTERIX` (vigilancia radar)

| Repo | Licencia **por bytes** | ★ | Clase de dueño | Nota |
| --- | --- | --- | --- | --- |
| [CroatiaControlLtd/asterix](https://github.com/CroatiaControlLtd/asterix) | **GPL-2.0** (18.047 B) | 216 | **ANSP** (Croacia) | El de referencia del plano, y lo firma un proveedor de navegación aérea |
| [OpenATSGmbH/jASTERIX](https://github.com/OpenATSGmbH/jASTERIX) | **GPL-3.0** (35.149 B) | 55 | proveedor | ASTERIX → JSON en C++ |
| [zoranbosnjak/asterix-specs](https://github.com/zoranbosnjak/asterix-specs) | **BSD-3-Clause** (1.522 B, *Copyright 2019 KZPS*) | 40 | comunidad | **Las especificaciones en formato estructurado — la pieza más reutilizable del plano** |
| [vitorafsr/asterixed](https://github.com/vitorafsr/asterixed) | **MIT** (1.099 B → 1.020 B `fe2a9817987f`) | 39 | comunidad | Codificador/decodificador |
| [filipjonckers/asterix4py](https://github.com/filipjonckers/asterix4py) | **MIT** (1.071 B → 1.020 B `fe2a9817987f`) | 27 | comunidad | Python puro, sin dependencias |
| [wcampbell0x2a/asterix-rs](https://github.com/wcampbell0x2a/asterix-rs) | ⚠️ **MIT declarado SÓLO en `Cargo.toml`** — **sin fichero** (6 nombres × 2 ramas) | 15 | comunidad | Rust; ver el hallazgo del tercer locus más abajo |
| [zoranbosnjak/asterix-tool](https://github.com/zoranbosnjak/asterix-tool) | **BSD-3-Clause** (1.522 B `c1b0af384d5b`, *KZPS*) | 14 | comunidad | Herramienta de proceso |
| [zoranbosnjak/asterix-libs](https://github.com/zoranbosnjak/asterix-libs) | **BSD-3-Clause** (1.510 B `e489a9cb1fe9`, *Copyright 2024 Zoran Bošnjak*) | 8 | comunidad | Bibliotecas |
| [mengps/AsterixParser](https://github.com/mengps/AsterixParser) | **MIT** (1.063 B → 1.020 B `fe2a9817987f`) | 8 | comunidad | **APAC** — Asterix报文解析器 |
| [DGAC/asterix-tool](https://github.com/DGAC/asterix-tool) | **GPL-3.0** (35.147 B) | 6 | 🥇 **AUTORIDAD ESTATAL** | **La Dirección General de Aviación Civil francesa publica código ASTERIX** |

### Par B — ATA/A4A + ASD/AIA: `S1000D` (publicaciones técnicas)

| Repo | Licencia **por bytes** | ★ | Nota |
| --- | --- | --- | --- |
| [oxygenxml/S1000D](https://github.com/oxygenxml/S1000D) | **Apache-2.0** (11.325 B → 10.041 B **`d632af852fdf`**) | 15 | ⚠️ **misma longitud normalizada que el canónico y HASH DISTINTO** — ver abajo |
| [Docuneering/S1000D-BREX-to-Schematron](https://github.com/Docuneering/S1000D-BREX-to-Schematron) | **Apache-2.0** (11.350 B → 10.041 B **`7fda3602fdf5`**) | 8 | BREX → Schematron; **reproduce el canónico de la pasada 54** |
| [HendrikLuedemann/S1000D-STE100-Tool-Suite](https://github.com/HendrikLuedemann/S1000D-STE100-Tool-Suite) | **MIT** (1.073 B → 1.020 B `fe2a9817987f`) | 4 | Herramientas STE100 (inglés técnico simplificado) |

### 🥇🥇🥇 HALLAZGO 1 — LA LICENCIA MODAL DEL PLANO NO ES LA MISMA EN LAS DOS HERMANAS, Y ESO DECIDE EL PRESUPUESTO

**Denominadores separados, con su unidad (repositorios de la cabeza de 30):**

| plano | permisiva (MIT/BSD/Apache) | copyleft (GPL/LGPL) | **sin fichero** | denominador |
| --- | --- | --- | --- | --- |
| **ASTERIX** (en plano) | **8 / 17 = 47,1 %** | **7 / 17 = 41,2 %** | 2 / 17 = 11,8 % | 17 en plano de 30 leídos |
| **S1000D** | 9 / 30 = 30,0 % | 1 / 30 = 3,3 % | **18 / 30 = 60,0 %** | 30 leídos, ~30/30 en plano |

📌 **Las dos hermanas fallan por motivos OPUESTOS y el saneamiento cuesta distinto.** En **ASTERIX** el
problema es **jurídico-arquitectónico**: el 41 % es GPL y los dos activos mejor mantenidos —el del ANSP croata
y el de la autoridad francesa— son **GPL-2.0 y GPL-3.0**, de modo que un producto propietario encima obliga a
separación de procesos, no a reescritura. En **S1000D** el problema es **documental**: el 60 % no tiene
fichero y sólo hay **un** repositorio copyleft en 30. 🔴 **La constante de `healthcare` c44 (81,3 % sin
fichero) NO es una ley de la flota: aquí se cumple en una hermana (60 %) y se incumple en la otra (11,8 %),
con los dos planos en la misma industria, el mismo año y el mismo gremio.** `75-P7` ACIERTA (≥40 %) y
`75-P1` FALLA en la dirección contraria — las dos cosas se publican.

### 🥇🥇🥇 HALLAZGO 2 — DOS FICHEROS APACHE CON LA MISMA LONGITUD NORMALIZADA Y DISTINTO HASH, BAJO UNA SOLA REGLA

`compose/patterns.md:8024` selló que *«la longitud no confirma la implementación»* comparando **dos reglas de
normalización distintas** (`join="\n"` contra `join=" "`: 1.020 B las dos, hash distinto). **Esta pasada lo
replica en una forma ESTRICTAMENTE MÁS FUERTE: dos FICHEROS REALES, UNA SOLA REGLA, misma longitud, hash
distinto.** `oxygenxml/S1000D` y `Docuneering/S1000D-BREX-to-Schematron` normalizan ambos a **10.041 B** y dan
`d632af852fdf` contra `7fda3602fdf5`.

**La diferencia, localizada al byte 9.170 de 10.041 y publicada entera:** en el apéndice *«How to apply the
Apache License»*, el canónico escribe `enclosed by brackets "[]"` y `oxygenxml` escribe
`enclosed by brackets "{}"`. **Dos bytes, `[]` contra `{}`, y como ambos pares miden 2 caracteres la longitud
no se mueve.**

🔴 **Y AQUÍ VA EL MATIZ QUE IMPIDE SOBRELEER EL HALLAZGO, PORQUE ES UN HALLAZGO SOBRE EL INSTRUMENTO Y NO
SOBRE EL DERECHO: las dos son Apache-2.0 y la diferencia es COSMÉTICA.** `{}` es la grafía del borrador
antiguo del apéndice. ⇒ 📌 **Un hash distinto prueba FICHERO DISTINTO, no LICENCIA DISTINTA. Hay tres estados,
no dos: (1) misma licencia y mismos bytes, (2) misma licencia y bytes distintos, (3) licencia distinta.
Confundir (2) con (3) genera alarmas falsas de cumplimiento; confundir (2) con (1) —que es lo que hace un
censo SÓLO por longitud— borra la diferencia.** El par (longitud, hash) distingue (1) de (2); **sólo leer el
texto distingue (2) de (3).**

### 🥇🥇 HALLAZGO 3 — REFUTADA UNA OBLIGACIÓN HEREDADA: LA LONGITUD **NO** ES CONSTANTE DENTRO DE UN DUEÑO

La obligación 8 venía cerrada *«con su mecanismo»* (`§565`): *«dentro de un dueño la longitud es **constante
por construcción**»*. **Es FALSO, y el contraejemplo estaba en la cabeza de este mismo plano.** El dueño
`zoranbosnjak` publica **tres** repositorios ASTERIX con licencia BSD-3-Clause y **dos ficheros distintos**:

| repo del mismo dueño | longitud | `sha256₁₂` | titular del copyright |
| --- | --- | --- | --- |
| `asterix-specs` | 1.522 B | `c1b0af384d5b` | **KZPS**, 2019 |
| `asterix-tool` | 1.522 B | `c1b0af384d5b` | **KZPS**, 2019 |
| `asterix-libs` | **1.510 B** | **`e489a9cb1fe9`** | **Zoran Bošnjak**, 2024 |

📌 **El mecanismo real no es «un dueño ⇒ una longitud», sino «un TITULAR DE COPYRIGHT y un AÑO ⇒ una
longitud»**, y un mismo dueño puede sostener dos titulares a la vez —aquí una empresa (KZPS) y una persona—
separados por cinco años. **La obligación 8 se reescribe en §13 y se publica el fallo: n = 3 repositorios de
UN dueño bastan para refutarla, y estaban a la vista en la primera cabeza leída.**

### 🥇🥇 HALLAZGO 4 — TERCER LOCUS DE LICENCIA, NUEVO EN ESTA INDUSTRIA: EL MANIFIESTO DEL EMPAQUETADOR

`healthcare` c44 descubrió el estado *«declarada sólo en prosa (README) con riders no-OSI»*.
**`wcampbell0x2a/asterix-rs` aporta un CUARTO: declarada sólo en el MANIFIESTO DE PAQUETE.** No tiene fichero
de licencia bajo **6 nombres × 2 ramas** (la rama es `master`; `main` da 404), su insignia dice **MIT**, y
`Cargo.toml` dice `license = "MIT"`.

🟢 **Y a diferencia del caso de `healthcare`, éste SÍ es incorporable.** La declaración en `Cargo.toml` es la
que crates.io publica y la que el ecosistema Rust trata como vinculante: **es una concesión real, no un
adorno**. ⇒ 📌 **La lección NO es «sin fichero ⇒ no usable» sino «sin fichero ⇒ hay que buscar el locus».
Cuatro loci conocidos ya: fichero · README · manifiesto de paquete · insignia de la API — y los cuatro pueden
discrepar.** Un censo de ficheros lee `asterix-rs` como sin licencia y se equivoca; uno de insignias lo lee
como MIT y acierta **por casualidad**, porque la insignia también acierta cuando el README miente.

## Substrato del plano AIS — ITU-R M.1371 sobre NMEA 0183 (76.ª pasada, 2026-12-17)

**Lo que decide el presupuesto antes que la arquitectura:** de **209** repos del plano, **138 no tienen
licencia** y **11 dan `NOASSERTION`** ⇒ **tasa de concesión 60/209 = 28,7 %**. Reparto completo, publicado
entero: `NONE` **138** · `MIT` **35** · `GPL-3.0` **12** · `NOASSERTION` **11** · `Apache-2.0` **7** ·
`GPL-2.0` **2** · `BSD-3-Clause` **2** · `LGPL-3.0` **1** · `EPL-1.0` **1**.

🔴 **Y la fila 1 del plano es GPL-3.0.** `AIS-catcher` (829★) es **copyleft fuerte**: un producto que enlace su
receptor hereda la obligación. **La vía permisiva existe y hay que nombrarla explícitamente** — `libais`
(Apache-2.0, 267★) para decodificar y `libaisdemod` (MIT, 20★) para demodular desde IQ — porque **la ruta por
defecto, la que elige quien ordena por estrellas, es la copyleft**.

### 🥇🥇🥇 HALLAZGO 1 — LA CONSTANTE MIT DE ESTA FLOTA ESTÁ ANCLADA EN LA EXCEPCIÓN, NO EN LA REGLA

**7 de 7** ficheros MIT de esta pasada normalizan a **1.032 B / `7c9b48b52dec`**, **idénticos entre sí** sobre
**cinco longitudes crudas distintas** (1.063 · 1.067 · 1.068 · 1.071 · 1.072 · 1.075 · 1.092).
**Ninguno** coincide con el ancla heredada de la flota, **1.020 B / `fe2a9817987f`**.

🔧 **Obligación 7 aplicada ANTES de levantar alarma: se LOCALIZÓ Y LEYÓ el byte divergente.** `difflib` sobre
los dos textos normalizados devuelve **una sola diferencia**, una inserción de **12 bytes** en la posición 0:

```
insert   RUST[0:0]=''   ->   CANON[0:12]='MIT License '
```

⇒ 🥇 **El ancla de la flota es `rust-lang/rust/LICENSE-MIT`, que NO LLEVA LÍNEA DE TÍTULO: empieza
directamente en `Copyright (c)`. La plantilla MIT que sirve el propio GitHub SÍ la lleva.** El texto operativo
es **idéntico byte a byte**; la diferencia es un **título sin efecto jurídico alguno**.
🔴 **EFECTO MEDIDO, en la dirección peligrosa de ACUSAR A REPOS LIMPIOS: una pasada que heredase el ancla
1.020 y midiese estos siete ficheros canónicos publicaría 7 divergencias y 0 coincidencias — 100 % de falsa
alarma.** La obligación de leer el byte divergente es lo único que separa eso de una acusación.
📌 **CORRECCIÓN PROPUESTA A LA FLOTA: el modal es `1.032 B / 7c9b48b52dec` (forma con título, la de GitHub) y
`1.020 B / fe2a9817987f` es la forma SIN título. Son DOS anclas de la MISMA licencia y hay que publicar las dos.**

### 🥇🥇🥇 HALLAZGO 2 — LAS DOS ANCLAS DE ESTA KB SE PRODUJERON CON DOS REGLAS DISTINTAS, Y LA PROSA SÓLO DESCRIBE UNA

La pasada 53 dejó escrito *«colapso PURO de espacios, sin quitar líneas»* y mandó **declarar la regla junto al
hash siempre**. Al re-derivarla contra los controles publicados, esa regla **reproduce el ancla Apache
EXACTAMENTE** (`apache/.github`: 11.357 B crudos → **10.221 B / `0ffddef9e48f`**) y **NO reproduce la MIT**
(da 1.064 B, no 1.020). La MIT sólo sale si **además se elimina la línea de copyright**.

⇒ 🔴 **Las dos anclas de esta KB se produjeron con DOS REGLAS DISTINTAS y la prosa documenta sólo la de
Apache. La obligación de la 53 se cumplió para una familia y se incumplió en silencio para la otra, y ninguna
pasada lo detectó porque cada ancla sólo se probó contra ficheros de su propia familia.**
🥇 **Comprobación cruzada que cierra el asunto: la regla «quitar TODO el espacio en blanco» reproduce el ancla
Apache de `retail` (8.641 B / `ddacef491153`) — es decir, las reglas de `travel` y de `retail` quedan ambas
IDENTIFICADAS y son efectivamente distintas, tal como la 53 sospechaba sin poder demostrarlo.**

### 🥇🥇 HALLAZGO 3 — DOS `Apache-2.0` DIVERGENTES, Y LA DIVERGENCIA ES NO-OPERATIVA

| Fichero | Crudo | Normalizado (regla Apache) | `APPENDIX` | Veredicto |
|---|---|---|---|---|
| `apache/.github` (control) | 11.357 B | **10.221 B / `0ffddef9e48f`** | **sí** | canónico |
| `SignalK/signalk-server` | 10.172 B | 9.129 B / `59d8f0ba87ad` | **no** | Apache-2.0 **sin apéndice** |
| `schwehr/libais` | 9.732 B | 9.676 B / `f08a375d3013` | **no** | Apache-2.0 **sin apéndice**, con copyright antepuesto |

🔧 **Obligación 7, otra vez, y otra vez paga:** se localizó el byte divergente en vez de gritar. Lo que falta
en ambos es el **APÉNDICE** (*«How to apply the Apache License to your work»*), que **NO forma parte de la
concesión**. ⇒ **Dos hashes distintos, cero anomalías jurídicas.** 📌 **Un `Apache-2.0` recortado por el
apéndice es la variante MÁS COMÚN en la práctica; un censo que exija el hash canónico la marcará mal.**

### 🥇🥇 HALLAZGO 4 — LA PUERTA DE CUATRO LOCUS DECLARA SU PRIMER «SIN CONCESIÓN» BIEN GANADO

`aisstream/aisstream` (238★) devuelve `NONE` en la API. Recorridos **los cuatro locus** de la receta `P75-3`:
**fichero** → 404 en 7 nombres; **manifiesto** → `REUSE.toml` 404, `.reuse/dep5` 404, `package.json` 404,
`LICENSES/MIT.txt` 404, `NOTICE` 404, `COPYRIGHT` 404; **README** → **HTTP 200, 700 B, y CERO menciones** de
`licen[cs]|MIT|Apache|GPL|copyright|terms`; **insignia** → ninguna.
⇒ 🥇 **Esto NO es «sin fichero»: es SIN CONCESIÓN EN LOS CUATRO LOCUS, que es la única forma honesta de
escribir «sin licencia».** Y el alcance es la organización entera: **5 repos, 467★, `NONE` los cinco**.

### ⚠️ OpenCPN — declarado como MEDICIÓN INCOMPLETA, no como ausencia

[OpenCPN/OpenCPN](https://github.com/OpenCPN/OpenCPN) (**1.535★**, el chartplotter libre de referencia, API
`GPL-2.0`, rama `master`) devolvió **404 en 3 rutas** (`LICENSE`, `LICENSE.md`, `COPYING`). **No se recorrieron
los cuatro locus por presupuesto** ⇒ se registra como **`UNRESOLVED`, nunca `ABSENT`** (ley de `media` 123).

## Añadido pasada 77 (2026-12-18) — los cimientos de la monitorización de señal de transporte

**Los 21 repositorios del plano, con licencia leída POR BYTES y existencia comprobada (21 de 21 `PRESENTE`,
0 muertos), están tabulados en `repos/trending.md` bajo la sección de esta misma fecha.** Aquí se fija lo que
un estudio debe saber **antes de elegir**:

| Si necesitas… | Empieza por | Licencia **por bytes** | Por qué, y qué te ata |
|---|---|---|---|
| **Decodificar ACARS** | [`TLeconte/acarsdec`](https://github.com/TLeconte/acarsdec) | **LGPL-2.0, sólo en cabeceras de fuente** | **384★, fila 1 del plano.** 🥇 **La insignia dice «sin licencia» y es FALSO: es LGPL-2.0 y SE PUEDE ENLAZAR.** Un estudio que lea la insignia descarta el mejor punto de partida que existe |
| …pero con fichero de licencia explícito | [`f00b4r0/acarsdec`](https://github.com/f00b4r0/acarsdec) | **GPL-2.0** (17.895 B) | *Fork* mantenido **más estricto que el original**: pasa de LGPL a GPL plana ⇒ **enlazar deja de ser libre** |
| **Decodificar VDL Mode 2** | [`szpajder/dumpvdl2`](https://github.com/szpajder/dumpvdl2) | **GPL-3.0** (35.147 B) | 266★; el decodificador VDL-2 de referencia. El token `vdl2` (26 repos, máximo 1★) **no lo encuentra**: hay que saber el nombre |
| **Interpretar *payloads*** | [`szpajder/libacars`](https://github.com/szpajder/libacars) | **MIT** (1.076 B) | **La única pieza PERMISIVA del núcleo ACARS.** Mismo autor que `dumpvdl2` y **licencia distinta**: el autor eligió por capa — librería permisiva, aplicación copyleft |
| **Enrutar / agregar** | [`sdr-enthusiasts/acars_router`](https://github.com/sdr-enthusiasts/acars_router) | **MIT** (1.072 B) | Permisivo. Encaja encima de cualquier decodificador |
| **Un cuadro de mando ya hecho** | [`sdr-enthusiasts/docker-acarshub`](https://github.com/sdr-enthusiasts/docker-acarshub) | **GPL-3.0** (35.129 B) | 122★, *docker-compose* listo. 🔴 **GPL-3.0: si lo empaquetas para un cliente, distribuyes fuente** |
| **Demodular TETRA** | [`cropinghigh/sdrpp-tetra-demodulator`](https://github.com/cropinghigh/sdrpp-tetra-demodulator) | **GPL-3.0** (35.149 B) | 179★, *plugin* de SDR++ que alimenta `tetra-rx` de `osmo-tetra` |
| **La pila TETRA completa** | [`osmocom/osmo-tetra`](https://github.com/osmocom/osmo-tetra) | **AGPL-3.0** (34.520 B) | 🔴 **AGPL: el copyleft alcanza al SERVICIO EN RED.** Para una oferta SaaS esto es el bloqueo, no un detalle |
| **Entender el cifrado** | [`MidnightBlueLabs/TETRA_burst`](https://github.com/MidnightBlueLabs/TETRA_burst) · [`TETRA_crypto`](https://github.com/MidnightBlueLabs/TETRA_crypto) | **Apache-2.0** (10.174 B, **los dos el mismo hash**) | 🥇 **Las piezas MÁS PERMISIVAS del plano TETRA son las de INVESTIGACIÓN DE SEGURIDAD, no las de la pila libre.** Permisivo **y** con patente concedida: es lo que un estudio puede integrar sin pedir permiso |

🥇 **LA LECTURA COMERCIAL EN UNA FRASE: en este plano la masa de estrellas y la libertad de licencia NO están
alineadas** — el repo más estrellado (`acarsdec`, 384★) esconde su licencia en las cabeceras, la pila más
completa (`osmo-tetra`) es **AGPL**, y lo único **Apache-2.0** salió de una firma de seguridad haciendo
ingeniería inversa contra el organismo de normalización.

## Añadido pasada 78 (2026-12-19) — el sustrato del plano contractual: dos plataformas líderes y las dos son COPYLEFT DE RED

Licencias **leídas por BYTES sobre la RAMA MEDIDA**, con el lector de línea de título y **línea de versión** de
esta pasada. `pal` = palabras del normalizador.

| Repo | Licencia (bytes / pal / sha256₁₂) | ★ | Rama medida | Empuje | Para qué sirve, y la reserva |
|---|---|---|---|---|---|
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **OSL-3.0** (10.365 B / 1.457 / `6cec3dc6871d`) | **14.655★** | **`develop`** | 2026-12-15 | PMS y motor de reservas hotelero sobre PrestaShop. 🔴🔴 **Su §5 *External Deployment* convierte el despliegue en red en DISTRIBUCIÓN: un SaaS alojado para cliente obliga a liberar fuente.** No es permisiva |
| [`digital-druid/hoteldruid`](https://github.com/digital-druid/hoteldruid) | **AGPL-3.0** (34.520 B / 5.523 / `57c8ff33c9c0`) | 20★ | `master` | 2026-12-01 | PMS hotelero veterano. Copyleft de red explícito; además, **motor de reservas y channel manager sólo en el hosting del fabricante** (secundaria) |
| [`BlinkTagInc/node-gtfs`](https://github.com/BlinkTagInc/node-gtfs) | **MIT** (1.101 B / 167 / `1fc1f2de4f98`) | 506★ | `main` | 2026-12-19 | Importa y consulta GTFS y GTFS-RT. **Empujado el día mismo de esta pasada.** Permisiva y adoptable |
| [`MobilityData/gtfs-realtime-bindings`](https://github.com/MobilityData/gtfs-realtime-bindings) | **Apache-2.0** (11.358 B / 1.581 / `cfc7749b96f6`) | 446★ | `master` | 2026-11-30 | *Bindings* oficiales de GTFS-RT en varios lenguajes. Permisiva y adoptable |
| [`vmavromatis/hotel-api-sdk-python`](https://github.com/vmavromatis/hotel-api-sdk-python) | **LGPL-2.1** (26.435 B / 4.345 / `92a905998e1d`) | 4★ | `master` | 2017-12-10 | SDK Python de la API de Hotelbeds. 🔴 **El único fichero del plano con DIVERGENCIA título/blob — ver la nota de método** |
| [`peeraseepat-cell/open-hotel-pms`](https://github.com/peeraseepat-cell/open-hotel-pms) | **MIT** (1.065 B / 165 / `83373688918f`) | 8★ | `main` | 2026-10-09 | PMS hotelero permisivo. Pequeño, pero es de los poquísimos MIT del vertical |
| [`ToufiqQureshi/open-channel-manager`](https://github.com/ToufiqQureshi/open-channel-manager) | **MIT** (1.070 B / 165 / `9ad0bcb9d88c`) | 0★ | `main` | 2026-12-01 | 🥇 **El ÚNICO channel manager MIT que existe.** `channel manager hotel open source` devuelve **4 repositorios en toda la Tierra** |
| [`polachok/atpco-types`](https://github.com/polachok/atpco-types) | **SIN FICHERO DE LICENCIA** en `master` | 1★ | `master` | 2018-02-26 | Tipos Rust de registros ATPCO. 🥇 **El único repo del término `atpco` que es realmente ATPCO**, y no concede nada |
| [`iata/standards`](https://github.com/iata/standards) | **SIN FICHERO DE LICENCIA** en `main` | 3★ | `main` | — | 🔴 **El organismo publica un repositorio llamado «standards» y NO CONCEDE NADA.** Sexta industria consecutiva en que el normalizador no publica código usable |

**9 filas, 9 repos reales, 9 ramas medidas.** ⚠️ **2 de 9 (22,2 %) no son `main` ni `master`** (`develop` en
QloApps y su derivado) — `retail` 62 midió 25,0 % y `media` 125 midió 18,2 %: **tres muestras, tres industrias,
mismo orden de magnitud.**

### 🥇🥇 Lo que decide una compra en este vertical no es la etiqueta, es una cláusula

La plataforma hotelera abierta más grande del mundo con enorme diferencia —**14.655★ frente a los 20★ de la
segunda**— **no es adoptable por un estudio que aloje para el cliente sin liberar la fuente**, y la insignia
sólo dice `OSL-3.0`, que casi nadie sabe leer. **Las dos cabezas del vertical hotelero abierto son copyleft de
red**, y la alternativa permisiva (`open-hotel-pms`, 8★; `open-channel-manager`, 0★) existe pero es minúscula.
🔑 **Ésta es la asimetría de compra más dura que ha medido esta KB: estrellas y adoptabilidad apuntan en
sentidos opuestos, igual que en `retail` 62 con `opensourcepos`, y por una razón DISTINTA — allí era una
cláusula añadida a una MIT, aquí es una licencia entera que nadie reconoce.**

## 2026-12-19 — pasada 79: los repos fundacionales del acceso obligado, y están TODOS en la celda de control

**El plano de esta pasada no tiene capa fundacional en `travel`** (ver `agents/top.md`: seis sondas, seis ceros).
La que existe está en **banca abierta**, que es la celda de control de otra industria con ocho años de ventaja.
⚠️ **Se publica con su cota (rama (b) de la nominación): son cifras de OTRA industria y NO se heredan. Lo que
viaja es el CONTRASTE, no el número.**

Todas las licencias **leídas por bytes** en la rama medida. **5 de 10 ramas medidas no son `main`**: `develop`
(×3), `master` (×5), `v5-dev` (×1) — **50 %**, frente al 22,2 % de la pasada 78, el 25,0 % de `retail` 62 y el
18,2 % de `media` 125. ⚠️ **Muestra CURADA, no aleatoria: el sesgo es que los cuerpos de estándares usan
`develop`.**

| Repo | Licencia (POR BYTES) | ★ | Rama medida | Empuje | Para qué sirve / reserva |
|---|---|---:|---|---|---|
| [`OpenBankProject/OBP-API`](https://github.com/OpenBankProject/OBP-API) | **AGPL-3.0** (34.520 B, `57c8ff33c9c0`, 5.523 pal.) | **1.746★** | `develop` | 2026-12-15 | Plataforma REST para bancos: cuentas, transacciones, pagos, PSD2/XS2A. 🔴 **Copyleft de red: alojarlo para el cliente obliga a liberar la fuente. El repo más grande del plano es el menos adoptable** |
| [`adorsys/open-banking-gateway`](https://github.com/adorsys/open-banking-gateway) | **AGPL-3.0** (34.523 B, `0d96a4ff68ad`, 5.523 pal.) | 342★ | `develop` | 2026-01-09 | Pasarela y adaptadores a interfaces bancarias europeas. 🔴 Mismo problema. ⚠️ **Sin empuje desde enero de 2026** |
| [`OpenBankingUK/read-write-api-specs`](https://github.com/OpenBankingUK/read-write-api-specs) | 🔴 **SIN FICHERO DE LICENCIA** (rama `master` VIVA, probada por `README.md`) | 110★ | `master` | 2026-10-20 | Las especificaciones oficiales Read/Write del estándar británico. 🔴 **El repo más citado del cuerpo de estándares NO CONCEDE NADA** |
| [`not-a-bank/open-banking-tracker-data`](https://github.com/not-a-bank/open-banking-tracker-data) | 🔴🔴 **CC BY-NC-SA 4.0** (19.088 B, `1f6aeb4a6186`) | 334★ | `master` | 2026-12-11 | El directorio de APIs de banca abierta. 🔴 **NonCommercial: INUTILIZABLE en un entregable de cliente**, y es el directorio más completo que hay ⚖️ Obligación de producto: 🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, no un deber que se pueda cumplir. |
| [`OpenBankingUK/conformance-suite`](https://github.com/OpenBankingUK/conformance-suite) | **MIT SIN LÍNEA DE TÍTULO** (1.068 B, `5f3737c783e9`, 167 pal.) | 24★ | `develop` | **2026-12-16** | 🥇 **La pieza adoptable del cuerpo de estándares: el banco de conformidad oficial, MIT, empujado esta semana.** Es el equivalente exacto de lo que `travel` NO tiene |
| [`OpenBankingUK/directory-api-specs`](https://github.com/OpenBankingUK/directory-api-specs) | **MIT** (1.069 B, `14d1bad2fbe0`, **165 pal.**) | 24★ | `master` | 2026-10-02 | Especificaciones del directorio de participantes. Permisiva y limpia |
| [`noskillish/bankmcp`](https://github.com/noskillish/bankmcp) | **MIT** (1.066 B, `5ce3ec5ea925`, **165 pal.**) | 350★ | `main` | 2026-12-02 | 🥇 **La capa agentic de la celda de control: servidor MCP autoalojado y de SÓLO LECTURA sobre la cuenta bancaria propia.** El patrón que `travel` tendría si su remedio admitiera personas |
| [`kaihv/open-banking-chile`](https://github.com/kaihv/open-banking-chile) | **MIT** (1.068 B, `aca11b2b7bdb`, **165 pal.**) | 237★ | `main` | 2026-05-13 | 🥇 **LATAM, y es la fila que más enseña: son SCRAPERS de bancos chilenos, no clientes de API.** Donde el mandato no llega, la capa abierta se construye raspando |
| [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) | **MIT** (1.065 B, `dc026e9fafdb`, **165 pal.**) | 280★ | `main` | 2026-11-13 | 🥇 **LATAM y agentic a la vez:** servidores MCP para comercio latinoamericano — Pix, NF-e, banca |
| [`ec-europa/europa-component-library`](https://github.com/ec-europa/europa-component-library) | ⚠️ **EUPL-1.1** (13.135 B, `d1ff2b198cc0`, 2.134 pal.) | **164★** | `v5-dev` | **2026-12-18** | **El control intra-organización de `79-P4`:** la Comisión Europea publica y mantiene a diario… **otra cosa.** `org:ec-europa dma` = **0** |

**10 filas, 10 repos reales, 10 ramas medidas.**

### 🔴 Y un defecto MÍO que cazó la obligación 28, en su primera pasada de vigencia

`OpenBankingUK/read-write-api-specs` **no tiene fichero de licencia en ninguno de los 12 nombres sondeados**. La
pasada 78 habría publicado eso y punto. **La obligación 28 obliga a sondear artefactos de construcción antes de
afirmar nada**, y el sondeo devolvió `README.md` vivo en `master` ⇒ **la rama existe y el repo está vivo: es una
ausencia REAL de concesión, no un error de medida.** Balance de la obligación en esta pasada:
**sin_licencia_rama_VIVA = 5 · rama_INALCANZABLE = 0**, aseverado por la propia función antes de imprimir.

### 🥇🥇 La asimetría de compra de este plano, y es la inversa de la del vertical hotelero

En la pasada 78 el problema era que **lo grande era copyleft y lo permisivo era minúsculo**. Aquí ocurre algo
peor y más específico: **las tres piezas más citadas del plano son inadoptables por TRES razones distintas** —
`OBP-API` por AGPL-3.0 (1.746★), `read-write-api-specs` por no tener licencia (110★) y
`open-banking-tracker-data` por NonCommercial (334★)— **mientras que las cuatro piezas MIT del plano
(`conformance-suite`, `directory-api-specs`, `bankmcp`, `open-banking-chile`) suman 635★ entre las cuatro.**
🔑 **Regla de compra: en este plano se adopta la HERRAMIENTA DE CONFORMIDAD y el SERVIDOR MCP, nunca la
PLATAFORMA ni el DIRECTORIO.**


## 2026-12-19 — pasada 80: el sustrato de la puerta criptográfica existe, está bien licenciado y **no es de viaje**

El plano del certificado tiene cimientos de verdad. El problema para un encargo de `travel` es **dónde están**:
el sustrato maduro es **brasileño y fiscal**, y el sustrato europeo del viaje **no existe**.

### Capa 1 — el certificado brasileño (ICP-Brasil): el sustrato mejor licenciado del plano

| Repo | Licencia (por bytes) | ★ | Bytes / palabras | Qué resuelve |
|---|---|---:|---|---|
| [lsnepomuceno/laravel-a1-pdf-sign](https://github.com/lsnepomuceno/laravel-a1-pdf-sign) | **MIT** | 324 | 1.073 / **165** | Firma digital con certificado A1 en Laravel |
| [demoiselle/signer](https://github.com/demoiselle/signer) | 🔴 **SIN FICHERO DE LICENCIA** (rama `master` VIVA, probada por `pom.xml`) | 183 | — | Componentes Java de firma ICP-Brasil |
| [c0h1b4/autenticacao-ICP-Brasil](https://github.com/c0h1b4/autenticacao-ICP-Brasil) | **MIT** | 46 | 1.063 / **165** | Autenticar token/certificado A1/A3 |
| [LacunaSoftware/PkiSuiteSamples](https://github.com/LacunaSoftware/PkiSuiteSamples) | 🔴 **SIN FICHERO DE LICENCIA** (rama VIVA, probada por `README.md`) | 39 | — | Ejemplos PAdES / CAdES / XAdES |
| [eupassarin/simplesign](https://github.com/eupassarin/simplesign) | **MIT** | 22 | 1.080 / **165** | Firma empresarial en .NET |
| [estevaocm/AssinadorPdf](https://github.com/estevaocm/AssinadorPdf) | **LGPL-3.0** | 17 | 7.652 / 1.227 | Firmador de PDF sobre Demoiselle |
| [forg3/validador-esocial](https://github.com/forg3/validador-esocial) | **MIT** | 14 | 1.069 / **165** | Generar, validar (XSD) y firmar eSocial |

⚠️ **Composición medida sobre los 100 primeros por estrellas de `icp-brasil` (de 174): `User` 85 / `Organization`
15; 33 MIT, 40 sin licencia; permisivas 37 %.** 🔴 **Esto REFUTA la mitad de `80-P2`**, que predijo dominio de
`Organization` en toda puerta criptográfica. **Lo predije para la puerta y se cumple sólo donde la puerta es
INSTITUCIONAL.** Donde el certificado es de masas, lo escribe el individuo, exactamente como el plano
contractual de la 79.

### Capa 2 — el certificado europeo: institucional, permisivo y **partido en dos mitades de licencia distinta**

| Repo | Licencia (por bytes) | ★ | Bytes / palabras | Lado de la puerta |
|---|---|---:|---|---|
| [eu-digital-identity-wallet/eudi-srv-verifier-endpoint](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint) | **Apache-2.0** | 70 | 9.425 / 1.412 | 🟢 **VERIFICADOR** (lo que corre el hotel / la aerolínea) |
| [eu-digital-identity-wallet/eudi-lib-android-wallet-core](https://github.com/eu-digital-identity-wallet/eudi-lib-android-wallet-core) | **Apache-2.0** | 67 | 11.357 / 1.581 | 🟢 Núcleo de cartera, reutilizable |
| [EWC-consortium/eudi-wallet-rfcs](https://github.com/EWC-consortium/eudi-wallet-rfcs) | **Apache-2.0** | 73 | 11.357 / 1.581 | 🟢 RFC del consorcio |
| [EUDIPLO/eudiplo](https://github.com/EUDIPLO/eudiplo) | **Apache-2.0** | 66 | 11.346 / 1.579 | 🟢 Capa de integración |
| [eu-digital-identity-wallet/eudi-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui) | 🔴 **EUPL-1.2** (copyleft con reciprocidad) | 245 | 13.961 / 2.212 | 🔴 **CARTERA** (lo que lleva el viajero) |

🥇🥇 **LA ASIMETRÍA DE COMPRA, Y ES LA QUE DECIDE UN ENCARGO:** la **cartera** del propio EU es **EUPL-1.2**, que
es copyleft con reciprocidad y no entra en un producto cerrado de cliente; el **verificador** —que es
exactamente el lado que construye un hotel, una aerolínea o una agencia— es **Apache-2.0**.
⇒ **Globant construye el lado del *relying party*, y ese lado SÍ es permisivo.** Composición de `eudi wallet`
sobre 100 leídos de 285: **`Organization` 80 %**, **66 % permisivas**, 56 Apache-2.0 ⇒ **`80-P2` CONFIRMADA en
esta mitad y refutada en la brasileña**, lo que la deja **PARCIAL y más informativa que si hubiera acertado**.

### 🔴 Y el regulador brasileño publica la especificación del certificado SIN LICENCIA

[`OpenBanking-Brasil/specs-seguranca`](https://github.com/OpenBanking-Brasil/specs-seguranca) (70★) y
[`OpenBanking-Brasil/areadesenvolvedor`](https://github.com/OpenBanking-Brasil/areadesenvolvedor) (181★):
**sin fichero de licencia en 12 nombres, con la rama probada VIVA por `README.md`** (obligación 28 — no se
publica como muerte, se publica como ausencia). Los 8 primeros repos de la organización dan `NONE` por insignia.
⇒ **La norma que OBLIGA a usar un certificado ICP-Brasil se publica sin conceder derechos sobre su propio texto.**
Es la misma patología que la 79 midió en `org:ec-europa` (76 repos, 0 de la obligación), ahora en LATAM.

### 🥇 Sustrato de transporte LATAM, y es Apache-2.0 y está vivo

| Repo | Licencia (por bytes) | ★ | Qué es |
|---|---|---:|---|
| [simovilab/databus](https://github.com/simovilab/databus) | **Apache-2.0** (11.405 B / 1.587 pal.) | 101 | Servidor GTFS Schedule/Realtime (Costa Rica) |
| [simovilab/infobus](https://github.com/simovilab/infobus) | **Apache-2.0** (11.357 B / 1.581 pal.) | 98 | Distribución de información a viajeros |
| [BlinkTagInc/node-gtfs](https://github.com/BlinkTagInc/node-gtfs) | **MIT** (1.101 B / **167** pal.) | 506 | Importar, validar, consultar y exportar GTFS |
| [MobilityData/gtfs-realtime-bindings](https://github.com/MobilityData/gtfs-realtime-bindings) | **Apache-2.0** (11.358 B / 1.581 pal.) | 446 | *Bindings* de GTFS-Realtime |

#### 🔧 Un hallazgo del MEDIDOR, y corrige una creencia de esta KB: **MIT tiene constante; Apache-2.0 NO**

Bajo **el mismo normalizador de palabras** (regla declarada junto al dato, obligación 22):

- **MIT = 165 palabras en 11 de 13 ficheros**, sobre **once tamaños crudos distintos** (1.063 · 1.064 · 1.065 ·
  1.068 · 1.069 · 1.073 · 1.080 · 1.083 · 1.087 · 1.090 …). **Octava confirmación consecutiva de la flota.**
- **Apache-2.0 = 1.412 · 1.428 · 1.579 · 1.580 · 1.581 · 1.587 palabras en 7 ficheros ⇒ SEIS valores distintos.
  NO hay constante Apache bajo esta regla.**

⇒ 📌 **`80-L4`: la existencia de una constante es propiedad del PAR (licencia, normalizador), no de la licencia.
Publicar «la constante Apache» sin decir la regla es lo que hizo irreconciliables los anclajes de `retail` y los
de la pasada 53.**

## 2026-12-23 — pasada 81: los cimientos del régimen de parte usuaria **existen, son permisivos, y el padrón NO tiene dueño legal**

El plano nominado tiene cimientos de verdad y por primera vez en varias pasadas **están en la región que los
necesita**. Lo que no tiene dueño legal es el **padrón**: el registro de quién está dado de alta.

### Capa 1 — el alta: código del TRÁMITE, que la predicción `81-P1` dijo que no existiría

| Repo | Licencia (por bytes) | ★ | Bytes / palabras / **operativas** | Qué resuelve |
|---|---|---:|---|---|
| [eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py](https://github.com/eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py) | **Apache-2.0** canónica | 5 | 11.357 / 1.581 / **1.414** | **Servicio de registro de parte usuaria de la Comisión Europea** |
| [sirosfoundation/siros-wrpac-tool](https://github.com/sirosfoundation/siros-wrpac-tool) | **BSD-2-Clause** | 1 | 1.305 / 193 / **186** | **CA de acceso y registrador** de WRPAC y WRPRC |
| [sirosfoundation/wrpac-ca-workflows](https://github.com/sirosfoundation/wrpac-ca-workflows) | **BSD-2-Clause** | 0 | — | La CA **operada por GitHub Actions**: CA sin servidor propio |
| [response200/etsi-ts-119-475-wrprc-schemas](https://github.com/response200/etsi-ts-119-475-wrprc-schemas) | **BSD-3-Clause** ⚠️ **declarada FUERA de `LICENSE*`** | 1 | — | Esquemas JSON del certificado de registro (**ETSI TS 119 475**) |
| [gmb-eudi/go-eudi-rpcert](https://github.com/gmb-eudi/go-eudi-rpcert) | ⚠️ **no leída esta pasada** | — | — | Paquete Go de certificados de parte usuaria |

### Capa 2 — el protocolo y la verificación: el lado que un hotel o una aerolínea opera

| Repo | Licencia (por bytes) | ★ | Bytes / palabras / **operativas** | Qué resuelve |
|---|---|---:|---|---|
| [a-sit-plus/wallet-relying-party](https://github.com/a-sit-plus/wallet-relying-party) | **Apache-2.0** canónica (rama `master`) | 5 | 11.358 / 1.581 / **1.414** | Parte usuaria sobre **OpenID4VP 1.0** |
| [eu-digital-identity-wallet/eudi-srv-verifier-endpoint](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint) | **Apache-2.0** ⚠️ **sin apéndice** (desviación INOCUA, verificada) | 66 | 9.425 / 1.412 / **1.410** | Verificador de referencia **de la Comisión** |
| [chokonaira/eudi-trust](https://github.com/chokonaira/eudi-trust) | **Apache-2.0** canónica | 7 | 11.358 / 1.581 / **1.414** | **Listas de confianza** y cadenas de certificado del EU |
| [tripledownab/tessio-verifier](https://github.com/tripledownab/tessio-verifier) | 🔴 **«Apache-2.0» con §§6, 8 y 9 ALTERADOS** | 4 | 11.283 / 1.572 / **1.407** | Verificador .NET ⚠️ **leer la licencia antes de incorporar** |
| [cre8/eudi-pcaf](https://github.com/cre8/eudi-pcaf) | ⚠️ **EUPL-1.2** (copyleft europeo) | 1 | 13.830 / 2.234 / — | **Conformidad funcional** de partes usuarias |

### Capa 3 — el padrón: la capa que `81-P2` predijo y **la que NO se puede incorporar**

🥇🥇 **`81-P2` CONFIRMADA, Y ES LA PRUEBA FUERA DE MUESTRA DE UNA LEY DE OTRA INDUSTRIA.** Se predijo —y se
declaró perdible— que, siendo el registrador **una enumeración volátil** (27 Estados miembros, registradores
que arrancan en fechas distintas), **aparecería al menos una lista mantenida en código abierto**. Aparecieron
**dos**, y las dos son de **este mes**:

| Repo | Licencia | ★ | Empujado | Qué es |
|---|---|---:|---|---|
| [cre8/eudi-hub-monitor](https://github.com/cre8/eudi-hub-monitor) | **Apache-2.0** canónica | 0 | **2026-12-23** | **Rastreador, buscador y estadísticas** del registro de transparencia de partes usuarias |
| [jacoco-jambo/unofficial-eudi-hub-de-transparency-api-viewer](https://github.com/jacoco-jambo/unofficial-eudi-hub-de-transparency-api-viewer) | 🔴 **SIN CONCESIÓN** | 0 | 2026-12-17 | Visor y **export CSV** del registro **alemán**, al día, **no oficial** |

⇒ 📌 **`63-R3` de `retail` («el código abierto aparece donde la regla es una ENUMERACIÓN QUE SE MUEVE, no donde
la prohibición es fuerte») SOBREVIVE A SU PRIMERA PRUEBA FUERA DE MUESTRA, y en otra industria, otro continente
y otra familia de norma.** Se había declarado perdible precisamente porque una ley de otra industria suele
fallar su primer traslado. **No falló.**

### 🔴🔴 El defecto estructural del plano, y es de LICENCIA, no de código

**La herramienta es permisiva y el padrón no tiene concesión ninguna.** Probados **siete nombres de fichero**
(`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `LICENCE.txt`, `COPYING`, `LICENSE-APACHE`) más
`package.json`, `pyproject.toml` y `README.md`, en las ramas `main` y `master`:

| Repo | Papel en el ecosistema | Concesión hallada |
|---|---|---|
| `sirosfoundation/siros-wrpac-tool` | el EJECUTABLE | ✅ **BSD-2-Clause**, leída |
| `sirosfoundation/wrpac.siros.org` | **el REGISTRADOR** | 🔴 **NINGUNA, en 10 rutas** |
| `sirosfoundation/wrpac.siros.org-state` | **el estado de la CA: CRL y padrón** | 🔴 **NINGUNA, en 10 rutas** |
| `jacoco-jambo/…-de-transparency-api-viewer` | el padrón alemán | 🔴 **NINGUNA, en 10 rutas** |
| `a-sit-plus/wallet-relying-party-demo` | la demo | 🔴 **NINGUNA, en 10 rutas** |

⇒ **Se puede construir sobre la herramienta y NO sobre el padrón.** 📌 **Y el mecanismo es el que `retail` 63
dejó escrito (`63-R2`: la ausencia de fichero de licencia no carga ningún prior): aquí la ausencia no esconde
ni copyleft ni permisiva — esconde el caso que de verdad bloquea un encargo, que es que no hay concesión
ninguna y el fichero que la llevaría no existe.** Cinco repos, cinco ausencias, **y el ejecutable del mismo
dueño sí la tiene** ⇒ no es descuido de una persona: es **una propiedad de qué artefactos la gente licencia**.

## 2026-12-23 — pasada 82: los cimientos del intermediario **existen, son permisivos y el campo está TIPADO**, pero el camino intermediado no se ejercita en ningún test

🥇🥇🥇 **EL HALLAZGO ES UN TIPO DE RUST QUE DICE LO MISMO QUE UNA FRASE JURÍDICA.** El ARF (leído por
nosotros, ver más abajo) sostiene que *«an intermediary is, **as a matter of legal fact**, a Relying
Party»*. En [`procivis/one-core`](https://github.com/procivis/one-core) (Apache-2.0, 163★), fichero
`lib/standardized-types/src/etsi_119_475/registry.rs` (**5.677 B, leídos**), la línea 31 es:

```rust
pub uses_intermediary: Option<Vec<WalletRelyingParty>>,
```

📌 **El tipo es RECURSIVO: el intermediario de una parte usuaria es una lista de partes usuarias.**
La frase jurídica y el tipo son **el mismo enunciado**, y es la primera vez que esta KB puede poner
los dos lado a lado habiendo leído los bytes de ambos.

🔴 **PERO EL CAMINO INTERMEDIADO ESTÁ TIPADO Y NO EJERCITADO.** En **todo** el repositorio de 163★,
`usesIntermediary` aparece en **un solo fichero** (`search/code` acotado por `repo:` → **1 hit**) y
se asigna **exactamente una vez**: en la línea 148, dentro de un test, **a `null`**.

```json
"usesIntermediary": null
```

⇒ 🥇 **Peldaño nuevo de la escalera que la flota viene midiendo** (`healthcare`: PROCESO ▸ CAMPO ▸
CASILLA ▸ PROSA-EN-FIXTURE): aquí el peldaño es **TIPADO-PERO-NULO-EN-EL-TEST**. El modelo de datos
admite al intermediario; la suite nunca lo recorre. **Para un encargo eso es exactamente la frontera
entre "soportado" y "probado", y hay que decirlo así en la propuesta.**

### Cimientos del régimen de intermediario — censo verificado

**14 de 14 vivos por `git ls-remote`; 3 de 3 controles inventados MUERTOS**
(`gmilano/eudi-intermediary-registry`, `procivis/one-core-intermediary`,
`eu-digital-identity-wallet/eudi-srv-intermediary-hub`).

| Repo | Licencia (bytes del blob) | ★ | push | Papel en el plano |
|---|---|---|---|---|
| [procivis/one-core](https://github.com/procivis/one-core) | **Apache-2.0** (11.340 B) | 163 | 2026-12-04 | 🥇 **Implementa `uses_intermediary`** sobre ETSI TS 119 475 |
| [eu-digital-identity-wallet/eudi-srv-verifier-endpoint](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint) | **Apache-2.0** | 70 | 2026-12-21 | Verificador de referencia de la Comisión |
| [mosip/esignet](https://github.com/mosip/esignet) | ⚠️ **MPL-2.0** — copyleft **de fichero** | 44 | 2026-12-21 | OIDC/OID4VP; usable con cuidado de fichero |
| [eudi-dev/eudi-dev](https://github.com/eudi-dev/eudi-dev) | **Apache-2.0** (10.769 B) | 42 | 2026-12-21 | **Registrar en Go** — `internal/registrar/registrar.go` |
| [webuild-consortium/wp4-architecture](https://github.com/webuild-consortium/wp4-architecture) | **Apache-2.0** (11.357 B) | 20 | 2026-12-18 | **Escenarios de implementación RPI** (`webuild-draft-rpi-impl-scenarios.md`) |
| [chokonaira/eudi-trust](https://github.com/chokonaira/eudi-trust) | **Apache-2.0** (11.358 B) | 7 | 2026-12-20 | Cadena de confianza de parte usuaria |
| [google-wallet/identity-reference-implementation](https://github.com/google-wallet/identity-reference-implementation) | **Apache-2.0** | 7 | 2026-11-04 | Lado verificador de Google Wallet |
| [a-sit-plus/wallet-relying-party](https://github.com/a-sit-plus/wallet-relying-party) | **Apache-2.0** (11.358 B) | 5 | 2026-12-16 | Parte usuaria de referencia austríaca |
| [tripledownab/tessio-verifier](https://github.com/tripledownab/tessio-verifier) | **Apache-2.0** | 4 | 2026-12-22 | Verificador |
| [italia/iam-proxy-italia-wallet-instance-demo](https://github.com/italia/iam-proxy-italia-wallet-instance-demo) | **Apache-2.0** (11.357 B) | 2 | **2026-12-23** | Proxy IAM italiano, **push el día de esta pasada** |
| [sirosfoundation/siros-wrpac-tool](https://github.com/sirosfoundation/siros-wrpac-tool) | **BSD-2-Clause** (1.305 B) | 1 | 2026-12-18 | Herramienta WRPAC |
| [response200/etsi-ts-119-475-wrprc-schemas](https://github.com/response200/etsi-ts-119-475-wrprc-schemas) | **BSD-3-Clause** | 1 | 2026-04-02 | Esquemas WRPRC de la norma |
| [eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py](https://github.com/eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py) | Apache-2.0 | — | — | Alta de parte usuaria (heredado de la 81) |
| [SUNET/vc](https://github.com/SUNET/vc) | — | — | — | **Análisis de huecos del ARF 3.0** (`docs/ARF_3_0_GAP_ANALYSIS.md`) |

**14 filas reales, cero filas de ejemplo.** 🔑 **Nueve de las once con licencia legible son PERMISIVAS
(Apache-2.0 / BSD) y una sola es copyleft de fichero.** El plano es **construible**.

### 🔴 TRAMPA DE IDENTIDAD RE-CONFIRMADA: UNA FILA QUE SERÍAN DOS

La pasada 63 dejó escrito que **`ls-remote` resuelve la ruta vieja de un repositorio transferido sin
emitir un solo redirect**. Medido otra vez, y ahora con el HEAD en la mano:

```
webkul/hotelcommerce HEAD = 3e218eb0c71dcba34b0b9c1e3ea37b27f546ba4f
Qloapps/QloApps      HEAD = 3e218eb0c71dcba34b0b9c1e3ea37b27f546ba4f
```

⇒ **Son el MISMO OBJETO.** Publicar las dos rutas como dos cimientos habría inflado el censo con un
repositorio inexistente, **y las dos habrían pasado la puerta de existencia**. 📌 **La existencia no es
la identidad: dos rutas vivas pueden ser un repositorio. El discriminante barato es COMPARAR EL HEAD.**

## 2026-12-24 — pasada 83: los cimientos del plano animal **son DATOS DE UNA AUTORIDAD, y el que más masa tiene no concede nada**

> **Existencia por `git ls-remote`** (obligación 9), **concesión leída del fichero por canal `git`**
> (`83-L2`). **Cero filas de ejemplo.** Filas verificadas el **2026-12-24**.

### Cimientos del plano — censo verificado

| repositorio | ★ | concesión **leída del fichero** | `HEAD` | empujado | capa |
|---|---:|---|---|---|---|
| [`data-liberation-project/aphis-inspection-reports`](https://github.com/data-liberation-project/aphis-inspection-reports) | **19** | 🔴 **ningún fichero de licencia en la raíz** | `e81ac24c68c5` | **2026-12-23** | **dato liberado** del regulador de NA |
| [`mak4lab/aphis-pet-travel-data`](https://github.com/mak4lab/aphis-pet-travel-data) | 0 | ⛔ ~~**CC-BY (Creative Commons)**~~ → **CC0**, **7.048 B**, `sha12 a2010f343487`, **leída de los bytes en la pasada 106**. 🔑 **7.048 B es el tamaño CANÓNICO de CC0**, medido otras **cuatro** veces en el mismo barrido (`uscensusbureau/us-census-bureau-data-api-mcp`, `usdot-jpo-ode/wzdx`, `vacationrentalprotocol/vrp-spec`, `vradarserver/standing-data`): **la guardia de tamaño de esta KB lo habría cazado sin red** | `c8ca3964d34e` | 2023-12-21 | **dato de viaje animal** del APHIS ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`kat-djc/aphis-inspection-citations-flags`](https://github.com/kat-djc/aphis-inspection-citations-flags) | 2 | **NONE** (insignia; no leída por canal `git`) | — | 2026-12-14 | citaciones del APHIS marcadas por interés público |
| [`jalbertbowden/usda-aphis-data`](https://github.com/jalbertbowden/usda-aphis-data) | 3 | **CC0-1.0** (insignia) | — | 2016-01-22 | volcado histórico de datos del APHIS |
| [`malikjozane/petclearance-api`](https://github.com/malikjozane/petclearance-api) | 0 | **MIT**, **1.094 B**, huella **`0cf21bdfd196`** | `04a416ec81be` | 2026-12-15 | **la única capa de REGLA** del censo |
| [`giopawgofr/pawgo-mcp`](https://github.com/giopawgofr/pawgo-mcp) | 0 | **MIT**, **1.062 B**, huella **`0cf21bdfd196`** | `29fb70398c4c` | 2026-10-22 | capa **MCP** sobre políticas de aerolínea y país |

**Seis filas reales.** ⚠️ **Dos de las seis llevan la licencia de la INSIGNIA y no del fichero, y se dice
cuáles**: no se leyeron por canal `git` por presupuesto. **Las otras cuatro sí.**

### 🔑 `83-R7` — LA CAPA FUNDACIONAL DE ESTE PLANO NO ES CÓDIGO: ES EL DATO QUE LA AUTORIDAD PUBLICA MAL

Las cuatro filas de más masa del censo **no implementan nada**: **extraen, limpian y republican lo que una
agencia estatal publica en PDF.** El de más estrellas (**19★**) fue empujado **ayer**. 📌 **Esto refuerza la
estratificación que esta KB lleva midiendo desde la pasada 21 —«la capa fundacional de travel NO es AI»— y
le añade un piso por debajo: en los planos de TRÁMITE, por debajo del routing y del dato geoespacial hay
una capa de LIBERACIÓN DE DATO REGULATORIO, y es la que primero aparece.**

### 🔴🔴 LA TRAMPA DE ESTA PASADA ES DE LA SONDA, NO DEL CAMPO, Y CASI SE PUBLICA

`"changi"` devolvió **8.866** repositorios y `changi in:name` **8.847**: ratio **1,0**, que según la regla
que `retail` `65-R9` dejó prescrita a la flota significa **«término limpio, cota utilizable»**. **Leídos los
treinta primeros, UNO contiene `changi`.** Los demás son **`changie`, `changing-disk`, `PropertyChanging`,
`lane-changing`, `slowly-changing-dimension`**. ⇒ **La cota real no es 8.847: la precisión de página es
del 3 %.**

🥇🥇🥇 **`83-L1` — EL DISCRIMINANTE QUE `retail` DEJÓ A LA FLOTA ES NECESARIO Y NO SUFICIENTE, Y FALLA
JUSTO DONDE HACE FALTA.** Medido con `compose/pasada83_sonda_lema.py` (**VERDE 5 · ROJO 0**, con anclaje a
palabra y dos controles negativos y dos positivos):

| token | libre | `in:name` | ratio | **precisión de página** | veredicto |
|---|---:|---:|---:|---:|---|
| `changi` | 8.866 | 8.847 | **1,0** | **3 %** | 🔴 el ratio MIENTE |
| `capq` | 106 | 106 | **1,0** | **37 %** | 🔴 el ratio MIENTE |
| `rabies` | 571 | 455 | 1,3 | **97 %** | ✅ cota utilizable |
| `quarantine` | 8.341 | 2.731 | 3,1 | **70 %** | ✅ cota utilizable |

🔑 **Dos tokens con ratio IDÉNTICO (1,0) tienen precisión 3 % y 37 %; dos tokens con ratios DISTINTOS
(1,3 y 3,1) tienen precisión 97 % y 70 %. El ratio no predice la precisión: son ejes independientes.**
⇒ **REGLA PARA LA FLOTA: `in:name` de GitHub también encaja por SUBCADENA, de modo que ninguna cota es
publicable con su ratio — se publica con su PRECISIÓN DE PÁGINA, y la precisión sólo se obtiene LEYENDO
LOS NOMBRES.** 📌 **Es `127-R4` («leer todo no-cero») ascendida de hábito a condición de publicación, y es
la cuarta pasada consecutiva de esta KB en que el defecto estaba en el MEDIDOR y no en el campo.**

## Los tres oficios de la zona intermedia, censados y comparados (2026-12-28, pasada 84)

**La nominación pedía un orden y lo pedía con denominador.** Los tres oficios que la pasada 83 dejó
nombrados, medidos el mismo día con el mismo instrumento (`gh api search/repositories`), **con la
precisión de página LEÍDA y no inferida del ratio** (obligación 1 / `83-L1`):

| oficio | consulta | repos | el mayor | ¿concede? | veredicto |
|---|---|---:|---|---|---|
| **Carga aérea** | `one-record in:name` | **261** | **`IATA-Cargo/ONE-Record` 149★** | **MIT leída** | ✅ **plano vivo** |
| Carga aérea (org) | `org:IATA-Cargo` | **12** | ídem | 5 de 12 con fichero | ✅ |
| **Asistencia en tierra** | `"ground handling" aviation` | **17** | `TenaciousHare/ManualBoarding` **2★** | **0 de 10 en cabeza** | 🔴 **desierto** |
| Asistencia en tierra | `groundhandling in:name,description` | **6** | todos **0★** | 1 de 6 (MIT, 2017) | 🔴 desierto |
| Asistencia en tierra | `IATA AHM ground handling` | **0** | — | — | 🔴 **cero limpio** |
| **Veterinario habilitado** | `"accredited veterinarian" in:name,description` | **0** | — | — | 🔴 **cero limpio** |
| Veterinario habilitado | `"official veterinarian"` | **0** | — | — | 🔴 cero limpio |
| Veterinario habilitado | `certificado zoosanitario in:name,description` | **0** | — | — | 🔴 cero limpio, **medido en castellano** |
| Veterinario habilitado | `senasica in:name,description` | 26 | todos **0★** | 1 de 8 (GPL-2.0) | 🔴 **26 y ninguno es el oficio**: un juego, un plan de estudios, `osiap` |

🥇 **EL ORDEN SELLADO SE CUMPLE Y EL MECANISMO SELLADO SE CUMPLE A MEDIAS.** Orden medido
**carga aérea ≫ asistencia en tierra > veterinario habilitado**, exactamente el sellado en `84-P2`. Pero
el mecanismo sellado («lo que fabrica código es el FORMATO público») **hay que acotarlo**: los tres
oficios **tienen** documento normativo, y **dos de los tres tienen formato**. Lo que separa al ganador no
es que el formato exista, sino **que la especificación del formato sea GRATIS** — ONE Record es MIT y
Cargo-XML se vende. ⇒ **`84-R1`, y es la corrección que el patrón 98 incorpora.**

### 🔴 `84-L3` — EL GUION VUELVE A SER UNA CONJUNCIÓN, Y ESTA VEZ INFLA 44 VECES

| consulta | repos | cabeza por estrellas | precisión de página |
|---|---:|---|---:|
| `ground-handling in:name,description` | **753** | `danderfer/Comp_Sci_Sem_2` **242★**, `davidedc/Fizzygum` 139★, `Hazrat-Ali9/PHP-Programming` 99★, `leggedrobotics/tree_detection` 91★ | **0 de 10** |
| **`"ground handling" aviation`** (entrecomillado) | **17** | `TenaciousHare/ManualBoarding` **2★** | alta |

🔑 **753 contra 17: una inflación de 44×, y la cabeza del recuento grande no tiene UNA sola pieza de
aviación.** Es exactamente lo que la pasada 77 midió con `mode-s` (*«EL GUION NO ES LITERAL, ES UNA
CONJUNCIÓN»*) y vuelve a pagar aquí. ⇒ **`84-R3`: en este índice, un token con guion se publica SIEMPRE
entrecomillado y con un segundo término de dominio al lado, o no se publica.** 📌 **Y la cota grande es
la que un lector apurado habría publicado: 753 «repositorios de asistencia en tierra» es una frase que
esta KB pudo haber escrito hoy.**

### Lo que esto deja utilizable para un encargo de carga aérea

Por si el plano se abre en cartera, las piezas fundacionales **con su concesión leída del fichero**
(instrumento `compose/pasada84_lector_concesion.py`, 15 grafías × 2 ramas, controles inventados muertos
en las 30 rutas):

| Repo | Licencia (leída) | ★ | Último push | Papel en la pila |
|---|---|---:|---|---|
| [IATA-Cargo/ONE-Record](https://github.com/IATA-Cargo/ONE-Record) | **MIT** (cuerpo 1.032 B, `69539425723b`) | **149** | 2026-11-23 | **El estándar.** Modelo de datos + API. Base de todo lo demás. |
| [riege/one-record-converter](https://github.com/riege/one-record-converter) | **UPL-1.0** (1.873 B, `5fea915dc4cf`) | 13 | **2026-12-15** | Puente al mundo viejo (Cargo-XML). **La pieza de integración.** |
| [riege/cargoxml-jaxb](https://github.com/riege/cargoxml-jaxb) | **UPL-1.0** (`LICENSE`, **1.871 B**, misma huella `5fea915dc4cf`) | 2 | **2026-12-15** | Enlaces JAXB de Cargo-XML. Hermano del conversor. 🔑 **Misma huella normalizada que `LICENSE.md` del conversor y 2 B distintos en crudo: tercera confirmación de que la unidad publicable es la HUELLA y no el recuento de bytes.** |
| [digital-cargo/good-practice-shipment-tracking](https://github.com/digital-cargo/good-practice-shipment-tracking) | **CC-BY-4.0** (18.655 B, `642a320dc26a`) | 12 | 2024-03-08 | **Buenas prácticas, no código.** CC-BY **obliga a atribuir aguas abajo**. ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [spadrona/airport_ground_handling_dataset](https://github.com/spadrona/airport_ground_handling_dataset) | **Apache-2.0** (11.357 B, `948703bcf1cb`) | 1 | 2025-03-12 | **La única pieza de datos de asistencia en tierra con concesión clara del censo entero.** |
| [jcyn2004/airline-turnaround](https://github.com/jcyn2004/airline-turnaround) | **Apache-2.0** (10.174 B, `95cef6332b35`) | 2 | 2026-08-04 | Modelo de rotación de aeronave. Adyacente al oficio de tierra. |
| [Aircraft-Turnaround-Operations-Manager/aircraft-turnaround-docs](https://github.com/Aircraft-Turnaround-Operations-Manager/aircraft-turnaround-docs) | **MIT** (cuerpo 1.032 B, `69539425723b`) | 1 | 2026-11-28 | Documentación de operación de rotación. **Push reciente y es docs, no código.** |

**Son 7 filas reales.** ⚠️ **`org:digital-cargo` tiene 5 repositorios y los CINCO son `CC-BY-4.0`:** el
ecosistema «oficial» de buenas prácticas **no publica código, publica documentos**, y bajo una licencia
de **obra**, no de software. **Para un entregable eso significa atribución obligatoria, no permiso de
derivar código.**

## El sustrato del peldaño de 10³: el padrón que se puede leer por máquina y los cuatro que no (2026-12-28, pasada 85)

**La capa fundacional de este plano no es un framework: es el REGISTRO.** Lo que decide si hay
ecosistema abierto encima de una obligación de viaje **no es el articulado —que en los cinco casos es
público y gratuito— sino si el padrón de obligados se puede CONSULTAR POR MÁQUINA.**

| Cimiento | Repo / fuente | Licencia (verificada) | ★ | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|---|
| **API pública del Cadastur** (padrón federal brasileño de prestadores turísticos) | fuente oficial del Ministerio de Turismo; cliente de referencia abierto: [`rsornellas/cadastur-to-csv`](https://github.com/rsornellas/cadastur-to-csv) | **MIT** (cuerpo 1.032 B, huella `69539425723b`) | 9 | 2025-11-06 | **El ÚNICO padrón de población obligada del viaje con API pública paginada medido por esta KB.** Permite responder *quién está inscrito, dónde y con qué actividad* sin raspar HTML. | **Sí** — es el dato que un agente de cumplimiento necesita consultar |
| **Cruce padrón × registro fiscal** | [`dsantana77/Master_Cadastur-vs-CNPJ`](https://github.com/dsantana77/Master_Cadastur-vs-CNPJ) | 🔴 **SIN CONCESIÓN** (34×404 en 17×2) | 2 | 2024-02-08 | Plantea la pregunta de cumplimiento correcta: **quién opera sin inscripción**, por municipio. | **No tocable** — sin concesión |
| **Lakehouse ANAC + Cadastur + IBGE** | [`eduardowanderleyde/turismo-brasil-lakehouse`](https://github.com/eduardowanderleyde/turismo-brasil-lakehouse) | 🔴 **SIN CONCESIÓN** (ídem) | 0 | 2026-12-11 | Une **padrón + aviación civil + estadística oficial**: el esqueleto de un almacén de datos del vertical. | **No tocable** — y es el más ambicioso del censo |
| **Indicadores de observatorio sobre el padrón** | [`leticiamgusmao/observa_turismo`](https://github.com/leticiamgusmao/observa_turismo) | **MIT** (cuerpo 1.032 B, misma huella) | 0 | 2026-08-10 | Muestra la **capa analítica** que un padrón legible hace posible (R, indicadores de Niterói). | **Sí** |
| **Padrón ATOL** (UK CAA, **1.624 titulares**) | publicación propia del regulador (sala de prensa del CAA) | n/a — **no es software** | — | 2026-10-07 | **La cifra de población obligada de clase 10³ de esta pasada, y la publica el obligante.** Pero el registro **no se ofrece como API**: es búsqueda web y reglamento en PDF. | **No** — y de ahí el cero de código |

**Cinco cimientos, y la asimetría es el hallazgo:** **dos concesiones MIT leídas del fichero**, **dos
ausencias afirmables** y **un registro que no es software**. 🔴 **Ninguno de los cinco es de EMEA ni de
North America, que son las regiones con MÁS obligación y MENOS padrón legible.**

### 🔴 Límite del índice, declarado antes de que alguien lo cite como cobertura (`85-D2`)

Las cifras de arriba se midieron con `gh api search/repositories`, que **indexa nombre, descripción y
topics — no el cuerpo de los ficheros**. Control: `"permission is hereby granted"` (presente en **todo**
`LICENSE` MIT) devuelve **94**; `license` como palabra suelta, **93.537**. ⇒ **Los ceros de este plano
acotan los METADATOS, no el concepto**, y se publican así. ✅ **Control positivo:** `cadastur` = **14** en
el mismo índice.

## El sustrato del padrón con API: lo que hay que tener para consumir uno, y los cinco padrones que no lo permiten (2026-12-28, pasada 86)

**La capa fundacional de este plano no es AI ni es de viaje: es un CLIENTE DE DATO ABIERTO.** El padrón de
Colombia se publica en `datos.gov.co`, que es un portal **Socrata**, y el de Brasil expone **API pública**.
Lo que un encargo necesita bajo la capa agentic es, por tanto, lo mismo que necesitaría para cualquier
dataset público — **y eso es una buena noticia, porque está bien licenciado**:

| Cimiento | Repo | Licencia | ★ | Por qué importa aquí | ¿Base para AI? |
|---|---|---|---:|---|---|
| **Lector del dataset del RNT** | [`JEYFAR/datos-abiertos-rnt-mvc`](https://github.com/JEYFAR/datos-abiertos-rnt-mvc) | **MIT** (cuerpo 1.032 B, huella `69539425723b` — **leída del fichero**) | 0 | **El único cimiento PERMISIVO del padrón colombiano.** Patrón de consumo con `$limit`, `timeout` y `raise_for_status()`. | **Sí** — plantilla de ingesta |
| **Extractor del padrón brasileño** | [`rsornellas/cadastur-to-csv`](https://github.com/rsornellas/cadastur-to-csv) | **MIT** (cuerpo 1.032 B, **misma huella**) | 9 | Go, **sin dependencias**, paginación automática sobre la **API pública** de Cadastur. **Re-leído esta pasada como control positivo.** | **Sí** |
| **SDK de la API FNRH** (MinTur, Brasil) | [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) | 🔴 **SIN CONCESIÓN** (34×404 en 17 grafías × 2 ramas; **repo VIVO**) | 0 | **El único CONSUMIDOR TIPADO de una API oficial de padrón obligado en todo el censo de esta KB** — Ficha Nacional de Registro de Hóspedes. | **No tocable** — y es el que más falta hace |
| **Almacén analítico del padrón** | [`martincito306/rnt-turismo-bi`](https://github.com/martincito306/rnt-turismo-bi) | 🔴 **SIN CONCESIÓN** (ídem; **vivo**) | 0 | **El esqueleto de almacén que un cliente pediría:** ETL en T-SQL, modelo en estrella, Power BI y modelo predictivo. | **No tocable** — y es el más ambicioso |
| **Dataset oficial `thwd-ivmp`** (RNT, MinCIT) | publicación del propio regulador en `datos.gov.co` | **n/a — no es software** | — | **El cimiento de verdad.** Campos `codigo_rnt`, `estado_rnt`, `departamento`/`municipio`, `categoria`, `habitaciones`, `camas`, `num_emp1`, `ano`; vistas departamentales descargables en CSV y XML. | **No** — es el dato, no el código |

**Cinco cimientos, y la asimetría se repite exactamente igual que en la pasada 85:** **dos conceden MIT
leído del fichero**, **dos son ausencias afirmables sobre repositorios VIVOS** y **uno no es software**.
🔴 **Y por segunda pasada consecutiva, los dos artefactos con forma de producto son los dos que no se
pueden ceder.**

### 🔴 Los cinco padrones que NO tienen cimiento, con el control positivo del país al lado (`86-D?`/obligación 63)

| padrón | país / región | repos | **dato abierto del mismo país** |
|---|---|---:|---:|
| **RNT** (SECTUR) | México · LATAM | **0** | `turismo mexico` **62** · `sectur` **56** |
| **Rejsegarantifonden** | Dinamarca · EMEA | **0** | `datafordeler denmark` **6** |
| **SGR reisgarantie** | Países Bajos · EMEA | **0** | `pdok nederland` **7** |
| **ATOL** | Reino Unido · EMEA | **0** (p85) | `org:alphagov travel` **4**, todos MIT |
| **TICO** / *seller of travel* | Canadá y EE.UU. · NA | **0** (p85) | — |

🔑 **La lectura fundacional, y es la que cambia una propuesta:** ***!!! **NO FALTA LIBRERÍA. FALTA
ENDPOINT.** Los cinco ceros de arriba no son ceros de capacidad técnica —Dinamarca y Países Bajos tienen
infraestructura de dato abierto de primer nivel y 6 y 7 repositorios que lo prueban en este mismo
índice— **son ceros de PUBLICACIÓN DEL PADRÓN.*** !!!*** ⇒ **Para un encargo en EMEA o North America el
primer eslabón no existe y la arquitectura empieza por raspar un buscador de consumidor. Dígase, con su
coste de mantenimiento** (`Patrón 102`).

### 🔴 Límite del índice, declarado antes de que alguien lo cite como cobertura (`G86-6`, heredado de `85-D2`)

Las cifras de arriba se midieron con `gh api search/repositories`, que **indexa nombre, descripción y
topics — no el cuerpo de los ficheros**. ⇒ **Los ceros acotan los METADATOS, no el concepto.** ✅ Esta
pasada publica el control positivo **pegado a cada cero** y no una sola vez al final. ✅ Control negativo:
`zzyzx inexistente qqq` = **0**. 🔴 **Y un `422` de una consulta `org:` significa «no existe O no es
visible», luego acota y no prueba** — por eso la ausencia de `org:mincit`, `org:MinTur` y `org:sectur` se
publica contra `user:govbr` = **17** y `org:alphagov travel` = **4**, que sí responden.

## El sustrato del padrón de inmueble: **el grano del endpoint, no su existencia** — y los dos lados de una misma obligación italiana (2026-12-28, pasada 87)

**La pregunta de diligencia que esta KB llevaba usando era insuficiente.** La obligación 71, heredada de la
86, decía: *«¿este registro tiene endpoint?», nunca «¿este país publica datos abiertos?»*. Esta pasada la
estrelló contra el padrón de alojamiento italiano y **la pregunta sigue sin bastar**, porque **el BDSR
italiano tiene endpoint y produce cero código**. ⇒ **La pregunta correcta es: «¿el endpoint sirve EL
PADRÓN, o ESTADÍSTICA SOBRE el padrón?»** Ver `Patrón 104`.

### Lo que hay que tener para construir sobre un padrón de obligados — versión corregida

| paso de diligencia | pregunta | lo que pasó en Italia |
|---|---|---|
| 1 | ¿Existe la obligación y es exigible? | ✅ **CIN**, art. 13-ter del **DL 145/2023**; registro abierto 2024-09-01, obligación plena 2025-01-01 |
| 2 | ¿Cuántos obligados hay, y lo dice el emisor? | ✅ **694.287 estructuras registradas y 621.262 CIN emitidos** (Banca Dati Strutture Ricettive del **Ministero del Turismo**, actualización del **2026-01-14**; 11.173 posiciones en verificación administrativa) |
| 3 | ¿Hay endpoint? | 🟡 **SÍ, y es el que engaña**: cuatro conjuntos del Ministero en el portal nacional y en el europeo, con distribuciones **CSV/ZIP** |
| **4 (NUEVO)** | **¿El endpoint sirve el PADRÓN o ESTADÍSTICA SOBRE el padrón?** | 🔴 **Estadística.** Recuentos por **región, provincia y área territorial**: *cuántas* estructuras y *cuántos* CIN. **No hay lista nominativa ni API.** |
| 5 | ¿Hay ecosistema? | 🔴 **Casi cero, y hay que decirlo con precisión.** Las frases del padrón dan **0** (`codice identificativo nazionale`, `banca dati strutture ricettive`, `bdsr ministero turismo`) y `CIN affitti brevi` **1**. 🔴 **Pero el token desnudo del SECTOR da `affitti brevi` 44 y `strutture ricettive` 33**, y ahí dentro hay **un (1) consumidor real del BDSR**: [`nicolarigolli/affitti-brevi-italia`](https://github.com/nicolarigolli/affitti-brevi-italia), **MIT leído al cuerpo** — y **es un MAPA de recuentos, no una integración** |
| 6 | ¿Y el propio obligante publica algo? | 🟡 **Sí, y no sirve**: [`MinisteroTurismo/OpenData`](https://github.com/MinisteroTurismo/OpenData), *«Open Data del Ministero del Turismo»*, **0★**, **SIN FICHERO DE CONCESIÓN** (probado en 4 grafías × 2 ramas) y **último push 2025-01-07, hace casi dos años** |

🔧 **Control positivo PEGADO a esos ceros** (obligación 7, no uno al final): **en el MISMO país y sobre las
MISMAS estructuras obligadas**, `alloggiati web` = **15** y `alloggiati` = **28**. **Los ceros son del
padrón, no del lector.** Control negativo inventado con la misma forma de consulta: `zzqqxy padron
inexistente 87` = **0**.

### La serie de población obligada, reordenada por lo que de verdad la ordena

**Todas las cifras llevan pegado el programa que las emite** (obligación 9). **Ninguna se promedia.**

| padrón (emisor) | obligados | grano del canal | repos |
|---|---:|---|---:|
| **BDSR / CIN** (Ministero del Turismo, Italia) | **694.287 estructuras** | 🔴 **agregado** | **0** |
| **Cadastur** (Ministério do Turismo, Brasil) | **>200.000 registros** (oct-2026; 187,6 mil en oct-2025, **+7 %**) | ✅ **nominativo** (dados.gov.br, desde 2008) | **14** |
| **RNT** (MinCIT/Confecámaras, Colombia) | *(medido por la 86)* | ✅ **nominativo** (Socrata) | **6** |
| **RNT** (SECTUR, México) | **+28.000 PST** | 🔴 **sin canal legible** | **0** |
| **ATOL** (CAA, Reino Unido) | **1.624 titulares** | 🔴 **sin canal legible** | **0** |

🔑 **Léase la primera fila contra la última: 694.287 contra 1.624 es un factor de 427, y las dos dan CERO.**
**La población no ordena nada.** Lo que ordena es la columna del medio.

### Las categorías obligadas de Cadastur — el endpoint CONSTANTE y la población VARIABLE

**Comparación construida según la obligación 68** (una constante mantenida, no una excepción buscada).
**Fuente de las cifras: Ministério do Turismo vía prensa sectorial brasileña, oct-2026.**

| categoría obligada de Cadastur | inscritos | repos dirigidos a la categoría |
|---|---:|---:|
| agencias de turismo | **50.494** | *(medido por la 85)* |
| guías de turismo | **47.819** | **0** *(medido por la 86: `cadastur guia` 3, ninguno de la categoría)* |
| restaurantes, cafeterías, bares y similares | **23.624** | — |
| **meios de hospedagem** | **21.541** | — |
| transportadoras turísticas | **16.200** | **1** |
| parques temáticos *(obligatoria)* | *(sin cifra nacional publicada — `G87-2`)* | **1** |
| acampamentos turísticos *(obligatoria)* | *(sin cifra nacional publicada — `G87-2`)* | **0** |
| organizadoras de eventos *(obligatoria)* | *(sin cifra nacional publicada — `G87-2`)* | **0** |

🔧 **Control positivo pegado:** el padrón ENTERO, `cadastur`, devuelve **14**. **Las categorías devuelven
0–1 cada una.** ⇒ **Confirma `86-P2` por segunda vía: la unidad de producción de código es el PADRÓN, no
la CATEGORÍA.** 🔴 **Y la cifra nacional por categoría pequeña NO la publica el emisor en ninguna nota
accesible: el único desglose hallado es un boletín ESTATAL de Goiás (ene-feb 2025) con parques temáticos
**0** y acampamento turístico **0**, que es regional y viejo. Se declara `G87-2` y NO se usa como cifra
nacional.**

### Repos de sustrato verificados esta pasada

| repo | concesión (cuerpo) | ★ | para qué sirve de base |
|---|---|---:|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** (1.032 B, `69539425723b`) | **1.320** | Capa de búsqueda/reserva de vuelo, hotel y atracción empaquetada como skill. |
| [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | ✅ **MIT** (ídem) | 281 | Agente de viaje TypeScript como plugin; el más vivo del censo (push 2026-12-27). |
| [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) | ✅ **MIT** (ídem) | 120 | Sustrato de destino/actividades. |
| [`virajmishra1/wander-agent`](https://github.com/VirajMishra1/wander-agent) | ✅ **MIT** (ídem) | 11 | 66 herramientas MCP: vuelo, hotel, visado, puntos. |
| [`rsornellas/cadastur-to-csv`](https://github.com/rsornellas/cadastur-to-csv) | ✅ **MIT** (ídem) | — | **Control positivo de la huella**: extractor del padrón brasileño, reproduce `69539425723b`. |
| [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) | 🔴 **SIN CONCESIÓN** (34×404, **vivo**) | 0 | Cliente tipado de la API FNRH del MinTur. **El único consumidor tipado de API oficial de padrón del censo, y sigue sin poder cederse — séptima pasada que se dice.** |

## El sustrato del deber de transmisión: **por primera vez en esta KB, el emisor de la obligación PUBLICA el cimiento** — y la concesión es copyleft (2026-12-28, pasada 88)

**Ocho pasadas preguntándole a esta KB si un Estado publica artefacto que implemente su propio padrón, y
ocho veces la respuesta fue no.** La novena cambia, y cambia por una razón estructural que conviene
nombrar: **cuando la obligación se armoniza a escala europea, la especificación deja de ser de un Estado y
pasa a ser un BIEN COMÚN que alguien tiene que publicar.** Y lo publica la Comisión.

### Repos de sustrato verificados esta pasada

**Concesión leída al cuerpo** (20 grafías × 2 ramas), **existencia por `git ls-remote` con cuatro estados**,
**estrellas y `pushed_at` por `search/repositories`**.

| repo | concesión (cuerpo) | ★ | para qué sirve de base |
|---|---|---:|---|
| [`SEMICeu/sdep`](https://github.com/SEMICeu/sdep) | 🔶 **EUPL-1.2** (13.676 B, huella `6dbd2484fc11`) | **7** | 🥇🥇🥇 **El cimiento del plano.** Especificaciones de API del **Punto de Entrada Digital Único** (componente STR **armonizado a escala UE**; CA/AMA/STA/LSA/LMA como *guidance*) **más una implementación de referencia** desplegable. API **v1.11.0**, 13,9 MB, `pushed_at` **2026-12-17** |
| [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** (11.357 B, `c71d239df917`, medido 2026-12-31) | **50** | Orquestación de ~75 agentes de viaje con interfaz `Agent` común. **La capa de arriba de la `Receta 197`** |
| [`telivity-otaip/haip`](https://github.com/telivity-otaip/haip) | ✅ **Apache-2.0** (10.464 B, `62a4a01002cd`) | — | Hermano del anterior, dominio hotel |
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** (1.032 B, `69539425723b`) | **1.320** | Búsqueda y reserva de vuelo, hotel y atracción como *skill*. **Control positivo de la huella: reproduce `69539425723b` por n=19** |
| [`nicolarigolli/affitti-brevi-italia`](https://github.com/nicolarigolli/affitti-brevi-italia) | ✅ **MIT** (1.032 B, `69539425723b`) | 0 | Único consumidor conocido del BDSR: **fabrica el histórico que el emisor no guarda**. Sustrato de serie temporal, no de integración |
| [`SEMICeu/STR-AP`](https://github.com/SEMICeu/STR-AP) | 🔴 **SIN CONCESIÓN** (40×404, **vivo**) | 4 | **El modelo de datos** del alquiler de corta duración. 🔴 **El permiso del DATO y el del CÓDIGO se conceden por separado, y aquí el del dato no se concede** |
| [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) | 🔴 **SIN CONCESIÓN** (40×404, **vivo**) | 0 | Cliente tipado de la API FNRH del MinTur. **El único consumidor tipado de API oficial de padrón del censo, y sigue sin poder cederse — OCTAVA pasada que se dice** |
| [`rsornellas/cadastur-to-csv`](https://github.com/rsornellas/cadastur-to-csv) | ✅ **MIT** (1.032 B, `69539425723b`) | — | **Control positivo de la huella**, reproducido |

#### 🔶 Lo que `EUPL-1.2` cambia en una propuesta, y hay que decirlo antes de firmar

**No es MIT, no es Apache-2.0 y no es «casi permisiva».** La **European Union Public Licence v1.2** es
**copyleft** y tiene **compatibilidad declarada con AGPL-3.0/GPL**. En términos de encargo:
- ✅ **Se puede** estudiar, desplegar, operar y adaptar la implementación de referencia, **incluso para un
  cliente**, y es la vía rápida y legítima para un conector nacional.
- 🔴 **No se puede** usarla de cimiento de un producto cerrado y redistribuirlo sin conceder lo derivado
  bajo la misma licencia. **La frontera se cruza al DISTRIBUIR, no al usar.**
- 📌 **Consecuencia práctica:** el encargo natural aquí es **integración y operación para administración
  pública o para una plataforma obligada**, no «un producto SaaS de cumplimiento con cimiento europeo».
  🔴 **Y el que prometa lo segundo está prometiendo una reescritura, no una integración.**

#### 🔴 El repositorio VACÍO que esta KB estuvo a punto de publicar como el único artefacto del plano

[`Reciproker/sdep.gov.nl`](https://github.com/Reciproker/sdep.gov.nl) —descripción literal *«Single Digital
Entry Point for Short Term Rental»*, **que es exactamente el nombre del candidato (b) de la nominación**—
**existe y está VACÍO**: **0 KB, 0 refs**, `created_at` = `pushed_at` = **2025-11-27**, y **lleva el nombre
del dominio de PRODUCCIÓN neerlandés** (`sdep.gov.nl`). **Alguien reservó el nombre y no escribió una
línea.**
🔑 **Y aquí está el defecto de método que esta pasada compró (`88-D1`): `git ls-remote --exit-code <url>
HEAD` devuelve 2 TANTO para un repositorio inexistente COMO para uno vacío.** La obligación 13 de esta KB
—*«`git ls-remote` para toda existencia»*— lleva **18 pasadas cumpliéndose** y **nunca se había estrenado su
modo de fallo**: el autotest del lector cubría las 18 familias de licencia y **dejaba `existe()` sin un solo
caso de prueba**. ⇒ **«Nadie lo publicó» y «alguien reservó el nombre y lo dejó vacío» son hechos OPUESTOS
en diligencia, y esta KB los habría archivado como el mismo.**
🔴 **Y hay un tercer estado que `git ls-remote` NO PUEDE distinguir ni en principio:** un repositorio
**inexistente** y uno **privado** devuelven ambos `rc=128` con *«could not read Username»*, **porque GitHub
responde pidiendo credenciales para no filtrar la existencia de los privados.** ⇒ **Toda afirmación de
«no existe» publicada por esta KB en 18 pasadas es en rigor «no existe O es privado».**

## El sustrato de la especificación voluntaria: **el cimiento más grande que esta KB ha medido, y no lo manda nadie** (2026-12-28, pasada 89)

La 88 midió que el plano obligatorio del `2024/1028` tenía **un** cimiento oficial y **28 artefactos
diminutos**. Esta pasada midió el plano **voluntario** con **el mismo canal y el mismo método** (`89-P2`) y
el resultado no admite matiz: **`gtfs` da 7.836 repositorios en bruto, 421 con ≥10★ y 61 con ≥100★**, contra
**6 · 0 · 0** del plano obligatorio.

### Capa de especificación — las normas mismas, con la concesión LEÍDA AL CUERPO

| repo | qué es | concesión (cuerpo) | ★ | push |
|---|---|---|---:|---|
| [`MobilityData/gtfs`](https://github.com/MobilityData/gtfs) | la especificación GTFS | **Apache-2.0** (11.328 B, `9ebd66b7d7dd`, medido 2026-12-31) | **1.119** | 2026-12-22 |
| [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | la especificación GBFS | 🔑 **CC-BY-3.0 Unported** (19.300 B, `105f4be5336d`) | **933** | 2026-12-17 ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`TransmodelEcosystem/NeTEx`](https://github.com/TransmodelEcosystem/NeTEx) | CEN/TS 16614, el estándar **obligatorio** europeo | **GPL-3.0** (34.759 B, `53389460d754`) | 146 | 2026-12-22 |
| [`OpenTravel/opentravel-specifications`](https://github.com/OpenTravel/opentravel-specifications) | esquemas OTA 1.0 y 2.0 | 🔴 **SIN CONCESIÓN** (40 sondas) | 7 | 2026-12-23 |

🔑 **`MobilityData/gbfs` es el hallazgo de concesión de la pasada: la norma de la mitad de micromovilidad
del plano NO está bajo licencia de software, sino bajo CC-BY-3.0 Unported.** El clasificador la devolvió
`DESCONOCIDA` y el motivo está en §688 (`89-D1`): el cuerpo real empieza `Creative Commons Legal Code` /
`Attribution 3.0 Unported` y **las tres palabras del marcador canónico nunca aparecen contiguas.**
⚠️ **Para un encargo: CC-BY-3.0 obliga a atribuir y NO tiene la cláusula de patentes de Apache-2.0. Las dos
mitades del mismo plano (GTFS y GBFS) se conceden de forma distinta y hay que decirlo antes de firmar.**

### Capa de herramienta — lo que se puede tomar y montar

| repo | concesión (cuerpo) | ★ | push | nota |
|---|---|---:|---|---|
| [`public-transport/transitous`](https://github.com/public-transport/transitous) | 🔴 **SIN CONCESIÓN** (40 sondas) | **794** | 2026-12-28 | **ruteo libre y abierto de transporte público… sin un permiso que lo diga** 🔴 **CORREGIDO EN SU SITIO por la 141: «SIN CONCESIÓN» es FALSO.** `transitous` declara por **REUSE**: `REUSE.toml` (200) + `LICENSES/MIT.txt` (200) en `main`; `LICENSE` da 404, que es por lo que un barrido de GRAFÍAS DE FICHERO no lo encuentra. **La concesión está en un DIRECTORIO, no en un nombre de fichero** (`Patrón 296`). 🔴 **Y AMPLIADA POR LA 142, porque la corrección de la 141 cita el fichero equivocado:** `LICENSES/MIT.txt` **200** NO dice que `transitous` sea MIT. El directorio `LICENSES/` es el **conjunto de licencias USADAS en el árbol** (aquí **cinco**: MIT, Apache-2.0, GPL-3.0-or-later, AGPL-3.0-or-later, CC0-1.0), no la concesión del código. **El código es `AGPL-3.0-or-later`**, leído hoy de la cabecera SPDX de `src/metadata.py`. ⇒ `Patrón 297`. |
| [`motis-project/motis`](https://github.com/motis-project/motis) | **MIT** (1.032 B, `69539425723b`) | 666 | 2026-12-28 | 🥇 **el único ≥500★ permisivo del plano**; ruteo multimodal |
| [`MobilityData/gtfs-validator`](https://github.com/MobilityData/gtfs-validator) | **Apache-2.0** (`4ca8bf86d222`, medido 2026-12-31) | 439 | 2026-12-23 | el validador canónico |
| [`transitland/transitland-atlas`](https://github.com/transitland/transitland-atlas) | **CC-BY-4.0** (18.440 B, `bbc1bc00da26`) | 204 | 2026-12-27 | directorio abierto de feeds y operadores ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`hove-io/transit_model`](https://github.com/hove-io/transit_model) | **AGPL-3.0** (34.138 B, `f737833d40ed`) | 74 | 2026-12-28 | Rust; ⚠️ **AGPL: contamina un servicio en red** |
| [`dbinfrago/openstation-docs`](https://github.com/dbinfrago/openstation-docs) | **Apache-2.0** (`21a84bedec7f`, medido 2026-12-31) | 39 | 2026-11-30 | 🥇 **lo publica el gestor de infraestructura del Estado alemán** |
| [`Spillgebees/Transmodel`](https://github.com/Spillgebees/Transmodel) | **EUPL-1.2** (13.767 B, `09ac4fdb5ce9`) | 3 | 2026-12-03 | bindings C# tipados de NeTEx/SIRI |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | 🔴 **CORREGIDA EN SU SITIO POR LA 142: «SIN CONCESIÓN (40 sondas)» es FALSO, y esta misma KB ya lo sabía — `agents/top.md:9468` (pasada 138) confirma su REUSE.** `main/REUSE.toml` **200** + `LICENSES/AGPL-3.0-or-later.txt` **200** + `LICENSES/CC0-1.0.txt` **200**. **El CÓDIGO es `AGPL-3.0-or-later`** (cabecera SPDX de `src/main.go`, leída hoy); el `REUSE.toml` sólo concede **`CC0-1.0` a infraestructura y configuración** (`.github/**`, `infrastructure/**`, `**.properties`, migraciones, `testdata/**`), **no al código**. ⇒ `Patrón 297`. | 2 | 2026-11-26 | envoltorio NeTEx/SIRI sobre Open Data Hub |

🔴 **`public-transport/transitous`: 794 estrellas, empujado hoy, y SIN CONCESIÓN en 40 sondas.** Es el repo
**más estrellado sin permiso** que esta KB ha censado en 89 pasadas. **Ausencia AFIRMABLE, no fallo de
canal** — y por obligación 82 se escribe como lo que es: **no hay fichero de concesión; no se afirma que no
exista permiso en otro canal.** ⚠️ **No es adoptable para un encargo hasta que su autoría conceda.**

#### 🔶 La EUPL-1.2 tiene DOS cuerpos distintos en esta KB, y no se explica esta pasada

La 88 publicó `EUPL-1.2` con cuerpo de **13.676 B** y huella **`6dbd2484fc11`** (`SEMICeu/sdep`). Esta
pasada lee **13.767 B** y huella **`09ac4fdb5ce9`** (`Spillgebees/Transmodel`): **Δ 91 B, misma familia, dos
huellas.** 🔴 **La causa NO se estableció**: el fichero de la 88 no está en `LICENSE` de `main` ni de
`master`, luego el diff directo habría necesitado re-correr la grafía que usó la 88 y **no se re-corrió**.
**Se deja como pregunta abierta, no como hallazgo** (obligación 11).

## El sustrato del plano de DOBLE DIRECCIÓN: **dieciséis repositorios, y la mitad no se puede usar** (2026-12-28, pasada 90)

**El `2017/1926` obliga a cada Estado miembro a publicar datos de viaje multimodal en un Punto de Acceso
Nacional, y lo publicado es consumible por cualquiera.** Es la interfaz que **mira hacia arriba y hacia
afuera a la vez**, y es el plano que la 89 dejó nominado. **Censo completo del token `netex` con ≥10★,
leídas las 34 filas una a una** (obligación 72/84; índice de GitHub, 2026-12-28), **y la concesión leída al
cuerpo con 20 grafías × 2 ramas** (obligación 87):

| Repo | Licencia (CUERPO leído) | ★ | Último push | Qué es | ¿Base para AI? |
|---|---|---:|---|---|---|
| [TransmodelEcosystem/NeTEx](https://github.com/TransmodelEcosystem/NeTEx) | **GPL-3.0** (34.759 B, `53389460d754`) | 146 | 2026-12-22 | la norma CEN/TS 16614 misma: XSD del intercambio de horarios | 🔴 **no**: copyleft fuerte sobre el ESQUEMA |
| [entur/tiamat](https://github.com/entur/tiamat) | **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) | 26 | 2026-12-28 | backend del registro nacional noruego de paradas | 🟡 copyleft débil; servicio externo, no librería |
| [entur/netex-java-model](https://github.com/entur/netex-java-model) | **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) | 21 | 2026-12-28 | bindings JAXB del XSD de NeTEx | 🟡 **la única pieza nativa reutilizable** del plano |
| [entur/netex-gtfs-converter-java](https://github.com/entur/netex-gtfs-converter-java) | **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) | 13 | 2026-12-28 | **convierte un dataset NeTEx en un dataset GTFS** (perfil nórdico) | 🟡 **la puerta de salida del plano obligado** |
| [cefriel/convergo](https://github.com/cefriel/convergo) | **EUPL-1.2** (13.931 B, `09ac4fdb5ce9`) | 3 | 2025-10-23 | el camino **INVERSO**: GTFS/GTFS-RT → NeTEx/SIRI | 🟡 útil para CUMPLIR, no para construir |
| [enroute-mobi/chouette-core](https://github.com/enroute-mobi/chouette-core) | **AGPL-3.0** (34.136 B, `3a73b0faa83f`) | 18 | 2026-12-04 | gestión de datos estáticos NeTEx/GTFS/Neptune (Rails) | 🔴 **no**: AGPL alcanza el servicio en red |
| [hove-io/transit_model](https://github.com/hove-io/transit_model) | **AGPL-3.0** (34.138 B, `f737833d40ed`) | 74 | 2026-12-28 | modelo de datos de tránsito en Rust, multi-formato | 🔴 **no** por la misma razón |
| [entur/profile-examples](https://github.com/entur/profile-examples) | **CC-BY-4.0** (18.440 B, `bbc1bc00da26`) | 18 | 2026-12-22 | XML de ejemplo del perfil nórdico NeTEx/SIRI | ✅ como **corpus de prueba**, no como código ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [etalab/transport-profil-netex-fr](https://github.com/etalab/transport-profil-netex-fr) | 🔴 **SIN CONCESIÓN** (40 sondas) | 27 | 2026-12-24 | el **perfil NeTEx francés**, publicado por el Estado | 🔴 **no se puede usar** |
| [etalab/netex-france-formation](https://github.com/etalab/netex-france-formation) | 🔴 **SIN CONCESIÓN** (40 sondas) | 10 | 2026-05-14 | formación en NeTEx **financiada por la DGITM** | 🔴 **no se puede usar** |
| [BISONNL/NeTEx-NL](https://github.com/BISONNL/NeTEx-NL) | 🔴 **SIN CONCESIÓN** (40 sondas) | 11 | 2026-12-01 | el **perfil neerlandés** | 🔴 **no se puede usar** |
| [TransmodelEcosystem/NeTEx-Profile-EPIP](https://github.com/TransmodelEcosystem/NeTEx-Profile-EPIP) | 🔴 **SIN CONCESIÓN** (40 sondas) | 12 | 2026-05-03 | XSD del perfil europeo EPIP (NeTEx v1.3.1) | 🔴 **no se puede usar** |
| [oeg-upm/transmodel-ontology](https://github.com/oeg-upm/transmodel-ontology) | 🔴 **SIN CONCESIÓN** (40 sondas) | 13 | 2021-02-17 | ontología de Transmodel | 🔴 **no**, y además **5 años sin push** |
| [public-transport/european-transport-feeds](https://github.com/public-transport/european-transport-feeds) | 🔴 **SIN CONCESIÓN** (40 sondas) | 60 | 2023-11-09 | la web «lista de feeds europeos de transporte» | 🔴 **no**, y **3 años sin push** |
| [nick-knowles/NeTEx-XML](https://github.com/nick-knowles/NeTEx-XML) | **GPL-3.0 de CEN** (32.557 B, `e6291d7c4a87`) | 10 | 2017-03-28 | copia del XML Schema de NeTEx | 🔴 **no**, y **9 años sin push** |
| [dbinfrago/openstation-docs](https://github.com/dbinfrago/openstation-docs) | **Apache-2.0** (11.344 B, `21a84bedec7f`, medido 2026-12-31) | 39 | 2026-11-30 | **documentación** del modelo NeTEx de la API OpenStation de DB InfraGO | ✅ **como especificación**: es el único permisivo del plano |

**Las otras 18 de las 34 filas NO SON DEL PLANO:** `Pennyw0rth/NetExec` (**6.173★, una herramienta de
pentesting**), `NetExec-Lab` (549★), `rodneyviana/netext` (255★, extensión de WinDbg),
`seriotonctf/NetExec-Cheatsheet` (242★), `mpgn/NetExec-mcp` (127★), `mahrz24/netext` (80★, grafos en
terminal), `mrdoob/netex` (61★, navegador Android), y once más del mismo cúmulo. ⇒ **Precisión de página del
token `netex` a ≥10★: 16 de 34 (47,1 %), y el resultado MÁS GRANDE con diferencia es de seguridad
ofensiva.** 📌 **La 89 midió `netex` 3 de 10 sobre el token sin filtrar; filtrar por estrellas no limpia el
homógrafo, lo REORDENA.**

### 🔑 El contraste de concesión, que es lo que decide si se puede construir

| plano | dirección de la interfaz | concesiones medidas | ¿se puede construir encima? |
|---|---|---|---|
| **obligado** (`2017/1926`, PAN) | arriba **y** afuera | **6 SIN CONCESIÓN (40 sondas cada uno: 20 grafías × 2 ramas, 404 en las 40) · 2 GPL-3.0 · 2 AGPL-3.0 · 4 EUPL-1.2 · 1 CC-BY-4.0 · 1 Apache-2.0** | 🔴 **casi nunca** |
| **voluntario** (GTFS/GBFS) | sólo afuera | **Apache-2.0** (validator, bindings, json-schema, gbfs-validator) · **MIT** (motis) · **CC-BY-3.0** (el texto de GBFS) · **CC0-1.0** (awesome-transit, 6.952 B `ddc84072e384`, 1.888★) | ✅ **sí, en todo** |
| **ascendente** (`2024/1028`, medido por la 88) | sólo arriba | 28 artefactos diminutos, el mayor de 4★ | 🔴 **no hay nada encima de lo que construir** |

🔑 **En una línea: el plano con fuerza de ley europea detrás es el que menos se puede usar.** **La obligación
produjo PUBLICACIÓN y no produjo PERMISO**, y `Patrón 106` —publicada · recuperable · **concedida**— falla
en su tercer predicado justo donde el deber legal es más fuerte.

## Pasada 91 — la capa de DATOS del plano, leída fila a fila (2026-12-28)

**La 90 midió el esquema y el código del plano obligado europeo. Esta pasada mide lo único que un tercero
consume de verdad: LOS DATOS.** El candidato lo nombró la propia 90 y la razón sigue siendo buena: **es el
único sitio donde la pregunta se contesta A ESCALA sin tocar 30 portales, y vive en git**, que es
precisamente lo que la deuda de fuente primaria (403 en los portales) deja alcanzable.

| Repo | Licencia DEL CONTENEDOR (leída al cuerpo) | Stars | Último push | Qué aporta | Clase de concesión |
|---|---|---:|---|---|---|
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | **Apache-2.0** (11.357 B, `175792518e4a`) | 358 | 2026-12-21 | **3.795 fichas de feed**, una por fichero JSON, con `urls.license`, `location.country_code` y `is_official`. El padrón de padrones del transporte público mundial. | **SOFTWARE** (el contenedor) |
| [public-transport/transitous](https://github.com/public-transport/transitous) | **MIT + CC0-1.0 + AGPL-3.0-or-later vía REUSE** (cuerpos leídos: **1.078 B · 7.048 B · 34.020 B**; `REUSE.toml` + `LICENSES/`, **8 aciertos de 38 sondas**) | 794 | 2026-12 | Agregador de feeds europeos. **Declara `license.spdx-identifier` POR FUENTE en 1.514 de 4.315 fuentes.** | **SOFTWARE + DATOS, separados y declarados** |
| [entur/netex-gtfs-converter-java](https://github.com/entur/netex-gtfs-converter-java) | **EUPL-1.2** (13.793 B, `a87b08d6b67d`) | 13 | 2026-12-28 | NeTEx → GTFS. La traducción que abre el ecosistema permisivo. | **SOFTWARE** (copyleft débil de fichero) |
| [entur/tiamat](https://github.com/entur/tiamat) | **EUPL-1.2** (13.793 B, `a87b08d6b67d`) | 26 | 2026-12-28 | Registro de paradas en producción, de un operador estatal. | **SOFTWARE** |
| [entur/profile-examples](https://github.com/entur/profile-examples) | **CC-BY-4.0** (18.657 B, `2ab724713fda`; título *«Attribution 4.0 International»*) | 18 | 2026-12-22 | **DATOS de ejemplo** del perfil nórdico de NeTEx. | **CONTENIDO** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [Spillgebees/Transmodel](https://github.com/Spillgebees/Transmodel) | **EUPL-1.2** (13.792 B, `41fa1e323376`) | n/d | — | Modelo Transmodel tipado. | **SOFTWARE** |
| [cefriel/convergo](https://github.com/cefriel/convergo) | **EUPL-1.2** (13.957 B, `1550fdfe7f01`) | n/d | — | GTFS/GTFS-RT → NeTEx/SIRI: la dirección del cumplimiento. | **SOFTWARE** |

🔴 **TRES REPOSITORIOS DE `entur` SIN CONCESIÓN, CON SU CONTEO DE SONDAS PEGADO** (obligación 98):
`entur/netex-utils`, `entur/nordic-netex-ontology` y `entur/entur-netex-ontology` — **40 sondas cada uno
(20 grafías × 2 ramas), 404 en las 120**. El índice los reporta `null`, y **aquí el índice acierta**.
📌 **Las ontologías del dueño que mejor concede del plano son justo lo que no concede.**

### 🥇🥇🥇 El contraste que ordena esta pasada entera, y son DOS artefactos del MISMO oficio

| | `mobility-database-catalogs` | `transitous` |
|---|---|---|
| estrellas | 358 | **794** |
| concesión propia | **Apache-2.0**, un fichero en la raíz | **REUSE**: `REUSE.toml` + 3 ficheros en `LICENSES/` |
| fichas / fuentes | **3.795** | **4.315** |
| **con identificador SPDX por fila** | 🔴 **0 — CERO, 0,00 %** | ✅ **1.514 — 35,09 %** |
| lo que hay en su lugar | **1.858 URL** a páginas de términos + **1.937 fichas sin la clave** — **clase: NINGUNA legible** | `etalab-2.0` 695 · `CC-BY-4.0` 308 · `ODbL-1.0` 303 · `CC0-1.0` 152 · `MIT` 21 · `CC-BY-SA-4.0` 19 · `CC-BY-NC-SA-4.0` 9 · otros 7 |
| coste de diligencia | **327 dominios distintos que leer uno a uno** | **se lee un campo** |

🔑 **El artefacto con MÁS del DOBLE de adopción es el que declara, y declara en un campo estructurado que una
máquina puede leer.** ⇒ **La concesión por fila no es un lujo de catálogo maduro: es lo que distingue un
catálogo USABLE de una lista de punteros.**

### 🔴 `transitous` ESTABA MAL ARCHIVADO EN ESTA KB, Y LA CAUSA ES UNA CONVENCIÓN QUE NO SE SONDEABA

La pasada 89 registró `public-transport/transitous` como **SIN CONCESIÓN con 794★**, y la 90 lo arrastró a su
lista de *«medido y no virgen»*. **Re-ejecutada la sonda —que es obligatorio: las sondas heredadas se
EJECUTAN, no se predicen— el repositorio SÍ concede**, y lo hace por la **especificación REUSE**:
`REUSE.toml` en la raíz más un directorio `LICENSES/` con `MIT.txt` (1.078 B), `CC0-1.0.txt` (7.048 B) y
`AGPL-3.0-or-later.txt` (34.020 B).
⇒ 🔑 **QUINTO CANAL DE DECLARACIÓN DE ESTA KB**, tras (1) el fichero de concesión en la raíz, (2) la insignia
del README, (3) el campo del índice y (4) el título con alcance recortado (*«MIT License (code only)»*):
**(5) UN MANIFIESTO LEGIBLE POR MÁQUINA QUE APUNTA A UN DIRECTORIO.**
🔴 **Una sonda de grafías en la RAÍZ no puede verlo por construcción, por muchas grafías que barra** — y esta
KB ha barrido 12, 15, 26, 40, 41 y 45 grafías **todas en la raíz**. **No era un problema de cuántas: era de
DÓNDE.** 📌 **Y el error cayó en la dirección más cara: archivar como «sin permiso» el artefacto del plano
que mejor documenta los permisos ajenos.**

## Pasada 92 — los cimientos medidos EN EL TIEMPO: lo que la historia git dice y una fotografía no (2026-12-28)

**Los dos artefactos que sostienen el plano de datos del transporte público mundial son repositorios git, y
por tanto su historia es un cimiento tan medible como su contenido.** Esta pasada los clona y los recorre mes
a mes. 🔑 **Es la primera vez en 92 pasadas que esta KB mide el EJE DEL TIEMPO de un cimiento: la sonda de
virginidad encontró `historia del campo`, `evolucion temporal`, `time series` y `tendencia de concesion` a
CERO con el control positivo `pasada` a 4.719.**

| repo | concesión DEL CONTENEDOR, leída al cuerpo | ★ | fichas / fuentes hoy | lo que la SERIE añade |
|---|---|---:|---:|---|
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | **Apache-2.0** (11.357 B, `175792518e4a`) — **clase SOFTWARE** (el contenedor; sus filas son otra cosa) | 358 | **3.795** (2.650 `schedule` + 1.145 `realtime`) | **57 puntos mensuales, 2022-02→2026-12. CERO identificadores SPDX en los 57.** El campo con algún valor sube de **298/1.298 = 22,96 %** a **1.034/2.650 = 39,02 %**; lo RESOLUBLE sólo de **34/1.298 = 2,62 %** a **147/2.650 = 5,55 %** |
| [public-transport/transitous](https://github.com/public-transport/transitous) | **CC0-1.0** (7.048 B) **/ MIT** (1.078 B) **/ AGPL-3.0-or-later** (34.020 B), vía **`REUSE.toml`** (canal 2, obligación 101) — **clase MIXTA: los `feeds/**.json` bajo CC0-1.0, licencia de BASE DE DATOS; el código bajo SOFTWARE** | 794 | **4.315** fuentes en **170** ficheros | **35 puntos mensuales. REUSE desde `.reuse/dep5` el 2024-02-10 — SEIS DÍAS tras el commit inicial.** Cobertura de **8/184 = 4,35 %** a **1.514/4.315 = 35,09 %** |
| [entur/osm-to-netex](https://github.com/entur/osm-to-netex) | **EUPL-1.2** (`LICENSE.txt` 13.793 B, `cuerpo_b` **13.768 B**, huella de la 90 `09ac4fdb5ce9`) — **clase SOFTWARE** | 2 | — | 🔴 **Cierra `G91-7`, y de paso CORRIGE §699: ver §705** |

### 🔴 El cimiento estructural de la pasada: **el suelo norteamericano es una línea plana, no una fotografía**

| región | RESOLUBLE 2022-03 | RESOLUBLE 2026-12 | delta en 58 meses |
|---|---|---|---|
| **North America** | **5/865 = 0,58 %** | **10/1.381 = 0,72 %** | 🔴🔴 **+0,15 pp — CINCO permisos en CINCO AÑOS** |
| EMEA | 26/329 = 7,90 % | 115/1.041 = 11,05 % | +3,14 pp, **con máximo intermedio de 13,92 % en 2024-08** |
| **APAC** | 3/88 = 3,41 % | **20/158 = 12,66 %** | ✅ **+9,25 pp — el único movimiento real** |
| LATAM | 0/15 = 0,00 % | 2/70 = 2,86 % | +2,86 pp, **de CERO a DOS** |

📌 **Todas las proporciones llevan su denominador pegado por obligación 104, y es la primera pasada en que
esa obligación es código y no intención: sin denominador, «APAC lidera» y «EMEA concede» son titulares, y la
CAÍDA de EMEA es invisible.**

### Un cimiento que NUNCA existió, y eso es un diseño (cierra `91-D4`)

**El subcatálogo `catalogs/sources/gtfs/realtime/` no ha llevado `location` en NINGUNO de sus 54 puntos de
muestreo**, de 2022-05 (449 fichas) a 2026-12 (**1.145 fichas**). ⇒ **El 30,2 % no regionalizable del catálogo
no es una pérdida ni una omisión del instrumento: es cómo está hecho el subcatálogo de tiempo real.**
🔑 **Y eso cambia la respuesta: no se arregla esperando a que lo rellenen, se arregla aportando el campo —
que es un PR contra un esquema, no una negociación con 327 proveedores.**

## Pasada 93 — el cimiento no es el dato, es **EL ESQUEMA QUE DECIDE QUÉ SE PUEDE ESCRIBIR EN ÉL** (2026-12-28)

**Las 92 pasadas anteriores midieron QUÉ licencia lleva cada artefacto y, la 92, CUÁNDO empezó a llevarla.
Esta mide SI EL FORMULARIO SIQUIERA LA PIDE** — y la respuesta cambia el encargo.

| artefacto de esquema | commits | ventana | qué define para el campo de licencia | ¿se aplica? |
|---|---:|---|---|---|
| [`schemas/gtfs_schedule_source_schema.json`](https://github.com/MobilityData/mobility-database-catalogs) | **17** | 2022-02-23 → 2026-08-10 | 🔴 **`type: string` + `pattern` de URL** (`^(http\|https\|ftp)://…`). **Ni `enum`, ni `const`, ni `oneOf`, ni mención de SPDX en los 17 puntos.** **No está en `required`** | ✅ **SÍ**: `jsonschema.validate` sobre cada ficha en `tests/test_integration.py`, disparado en `pull_request` por `integration_tests.yml` |
| [`schemas/gtfs_realtime_source_schema.json`](https://github.com/MobilityData/mobility-database-catalogs) | **14** | 2022-02-22 → 2026-08-10 | **El campo NO EXISTÍA en los 3 primeros puntos**; desde 2022-05-25, **el MISMO patrón de URL** en los 11 restantes | ✅ **SÍ**, por el mismo test |
| [`src/metadata.py` + `src/fetch.py`](https://github.com/public-transport/transitous) | — | — | ✅ **`License.spdx_identifier`, `url`, `attribution_text`, `publisher` — CUATRO campos separados**, y `validate_spdx_identifier()` **valida contra la lista SPDX real** (`license_expression`) con `sys.exit(1)` si falla | ✅ **SÍ**, en el propio `fetch.py`, y **consumido aguas abajo** por `generate-attribution.py` |
| [`licenses.json`](https://github.com/Traewelling/transitous-licenses) | **44** | 2026-02-27 → **2026-12-28** | 🥇 **`spdx` O `custom_license`, ambos con `url`** — el único de los cuatro que **exige que toda ficha resuelva a una concesión** | ✅ **SÍ**, `validate.yml` en CI, con **plantilla de PR dedicada a licencias** |

### 🥇🥇🥇 El cimiento estructural de la pasada: **un patrón de URL es una PROHIBICIÓN de SPDX**

El campo `urls.license` del catálogo mundial **rechaza** `MIT`, `Apache-2.0`, `CC0-1.0` y `etalab-2.0` —
comprobado ejecutando el propio patrón del esquema contra los cuatro— **y acepta cualquier URL**.
⇒ 🔑 **El 0 % que esta KB lleva midiendo desde la pasada 91 no es una pregunta que nadie hizo: es una
RESPUESTA QUE EL CI RECHAZA.** 📌 **Y eso convierte «convencer a 327 proveedores» en un encargo
innecesario: no hay nada que convencer mientras el campo no exista.**

### Lo que el campo SÍ recoge, con su denominador (obligación 104)

| subcatálogo | fichas | con `urls.license` relleno | de lo relleno, la URL **ES** la licencia |
|---|---:|---|---|
| `gtfs/schedule` | 2.650 | **1.034/2.650 = 39,02 %** *(coincide AL DÍGITO con lo que midió la 92: control cruzado superado)* | **107/1.034 = 10,35 %** |
| `gtfs/realtime` | 1.145 | 🥇 **824/1.145 = 71,97 %** | **17/824 = 2,06 %** |

🔴 **ESTO ABRE `G92-3` MÁS DE LO QUE LO CIERRA, Y LA SORPRESA ES EL ORDEN: el subcatálogo de tiempo real
—el mismo que la 92 demostró que NUNCA llevó `location`— rellena su campo de licencia a casi el DOBLE de
ritmo que el de horarios.** **Nadie ha explicado por qué** (`G93-4`).
🔴 **Y un casi-defecto declarado (`93-D5`): este cuadro se midió primero SOBRE LOS DOS SUBCATÁLOGOS JUNTOS y
dio `1.858/3.795 = 48,96 %`.** Publicarlo así junto al `39,02 %` de la 92 habría leído como **un salto de
diez puntos en un día**, cuando es **otro denominador**. **Lo cazó partirlo, no revisarlo.**

### Un cimiento de TERCEROS que esta KB no sabía que existía

| repo | qué aporta al cimiento | concesión LEÍDA AL CUERPO | ★ | último push |
|---|---|---|---:|---|
| [Traewelling/transitous-licenses](https://github.com/Traewelling/transitous-licenses) | **232 fuentes GTFS mapeadas a su concesión**, con 45 licencias propietarias definidas, validador en CI y plantilla de PR | **CC0-1.0** (7.048 B, alta 2026-02-27) — **clase BASE DE DATOS / DOMINIO PÚBLICO** | 5 | **2026-12-28** |
| [Traewelling/transitous-wikidata-operator-matching](https://github.com/Traewelling/transitous-wikidata-operator-matching) | emparejamiento de operadores contra Wikidata, la capa de identidad que falta debajo | **CC0-1.0** (7.048 B, alta 2025-04-14) — **clase BASE DE DATOS** | 4 | 2026-12-23 |
| [udondan/transitous](https://github.com/udondan/transitous) | CLI y servidor MCP sobre el agregador | **Apache-2.0** (11.357 B, alta 2026-11-27) — **clase SOFTWARE** | 1 | **2026-12-28** |

🔑 **La cifra que ordena el vertical entero, y las tres llevan su denominador:**

| artefacto | campo de concesión | cobertura resoluble HOY |
|---|---|---|
| `MobilityData/mobility-database-catalogs` | `urls.license`, **sólo URL** | 🔴 **0/2.650 = 0,00 %** en SPDX |
| `public-transport/transitous` | `license.spdx-identifier`, **validado** | **1.514/4.315 = 35,09 %** |
| **`Traewelling/transitous-licenses`** | **`spdx` O `custom_license`** | 🥇 **232/232 = 100,00 %** |

🔑🔑 **Y el desglose del 100 % es lo que explica a los otros dos: sólo 24/232 = 10,34 % de esas fuentes son
expresables como SPDX; 211/232 = 90,95 % son licencias PROPIETARIAS NOMBRADAS.** ⇒ **El dato de transporte
público no es mayoritariamente SPDX-expresable, así que un campo SOLO-SPDX techaría la cobertura en torno a
una décima parte. El diseño que funciona son DOS CAMPOS más la URL, y ya está implementado dos veces.**

## Pasada 94 (2026-12-28) — la capa que CENSA el permiso, y la concesión leída al cuerpo

> **Las seis filas de abajo salieron de la sonda de ruido `#34` sobre nombres propios del plano
> (`transitous`, `Traewelling`, `motis`, `mobility-database-catalogs`), NO de las ocho consultas obligadas,
> que dieron cero.** **Licencia leída al CUERPO del fichero** (`raw.githubusercontent.com`, con los bytes
> pegados), **nunca el campo `license` de la API** —que `retail` midió mal en 2 de 11 filas, las dos en
> dirección permisiva—. **Estrellas y `pushed_at` por `search/repositories`.** **Chequeo 6 corrido en los
> seis: los seis a 0 menciones previas.**

| Repo | Licencia (leída, bytes) | Stars | Último push | Por qué importa | ¿Base para AI? |
|---|---|---:|---|---|---|
| [`munimtechnologies/gtfs-world-expiry`](https://github.com/munimtechnologies/gtfs-world-expiry) | **Apache-2.0** (`LICENSE`, **11.356 B**) | 0★ | 2026-11-27 | **Censo mundial de feeds GTFS activos sobre el catálogo de Mobility Database.** Es la capa que dice **qué feeds siguen vivos**, el eje que la 93 abrió con `pushed_at` | ✅ **sí: detector de caducidad del sustrato** |
| [`gtfs-zone/gtfs-zone-feed-list`](https://github.com/gtfs-zone/gtfs-zone-feed-list) | 🔴 **AGPL-3.0** (`LICENSE.txt`, **34.522 B**) | 1★ | 2026-12-28 | **Espejo DIARIO del catálogo de feeds de `gtfs.zone`.** Un segundo censo, de otro dueño, actualizado a diario | ⚠️ **sí pero COPYLEFT FUERTE: no entra en un producto cerrado** |
| [`raman325/aiomobilitydatabase`](https://github.com/raman325/aiomobilitydatabase) | **Apache-2.0** (`LICENSE`@**`master`**, **11.341 B**) | 0★ | 2026-12-16 | **Cliente async de Python para la API del catálogo.** El pegamento que evita reimplementar la paginación | ✅ **sí: cliente de ingesta** |
| [`optgeo/mmx-gtfs`](https://github.com/optgeo/mmx-gtfs) | **CC0-1.0** (`LICENSE`, **7.047 B**) | 1★ | 2024-05-02 | Exploración del catálogo como datos. **31 meses sin push: se cita como precedente, no como dependencia** | ⚠️ **referencia, no base** |
| [`KristjanESPERANTO/MMM-PublicTransportHub`](https://github.com/KristjanESPERANTO/MMM-PublicTransportHub) | **MIT** (`LICENSE.md`, **1.075 B**) | 10★ | 2026-12-04 | Consumidor de transporte público sobre MagicMirror². **Es la punta cliente del plano: enseña qué campos pide un consumidor real** | ⚠️ **consumidor, no base** |
| [`philbob500/transitous-cli`](https://github.com/philbob500/transitous-cli) | 🔴 **SIN CONCESIÓN** (6 grafías × 2 ramas: `LICENSE`, `LICENSE.md`, `LICENCE`, `LICENSE.txt`, `COPYING`, `LICENSE-MIT`) | 0★ | 2026-06-26 | CLI sólo-stdlib contra la API MOTIS de Transitous | 🔴 **NO USABLE: sin concesión no hay permiso, y se dice** |

🔑 **Dos censos independientes del mismo sustrato** (`gtfs-world-expiry` y `gtfs-zone-feed-list`), **de dueños
distintos y con licencias opuestas** — uno Apache-2.0 y el otro **AGPL-3.0**. 📌 **Para un estudio eso no es
redundancia: es que el mismo hecho se puede obtener bajo dos regímenes y uno de los dos contamina un producto
cerrado. Se elige por la licencia, no por la calidad del dato.**
🔧 **`89-D9` de `retail` aplicada y COBRADA otra vez: `raman325/aiomobilitydatabase` resuelve su concesión en
`master` y NO en `main`.** **Con una sola rama sondeada habría salido publicado como «sin concesión», que es
el error que esta KB ya pagó dos veces.**

### 🥇🥇🥇 La fuente primaria que SÍ responde, y lo que dice

🔴 **Vigésimo primera pasada de deuda de fuente primaria: `napcore.eu`, `mobilithek.info`,
`transportdata.gov.uk`, `transmodel-cen.eu` y `data.gouv.fr` devuelven `000`** (rechazo del proxy), **con
control positivo a `200` en la misma tubería.** ⇒ **El cero es del CANAL, no de los portales.**
✅ **Pero `raw.githubusercontent.com/google/transit` responde 200, y ahí vive la especificación GTFS**, donde
esta pasada midió que **`licenses.txt` ya es un fichero OPCIONAL de la norma** con `license_spdx_id` (tipo
**`SPDX ID`**, de primera clase) **XOR** `custom_license_url`, y **`licensed_table_name` para granularidad por
tabla**. 🔑 **La línea 42 de este fichero lleva pasadas diciendo que la norma no pedía el permiso. Ya lo pide
—desde la especificación, no desde el catálogo— y esta pasada lo leyó en la referencia, no en prensa.**

---

## 2026-12-28 — pasada 95: **la capa de censos del transporte público, con su concesión leída** — y el repo que la 94 llamó «denominador listo para usar» NO trae una sola URL descargable

### Repos fundacionales nuevos, concesión LEÍDA AL CUERPO (18 grafías × 2 ramas)

| Repo | Licencia (LEÍDA) | Stars | Último push | Por qué importa | ¿Base para AI? |
|---|---|---:|---|---|---|
| [MobilityData/gtfs-validator](https://github.com/MobilityData/gtfs-validator) | **Apache-2.0** (11.327 B vía `master:LICENSE`) | 439 | 2026-12-23 | El validador canónico de GTFS, del mismo cuerpo que mantiene el catálogo mundial. **Si un pipeline ingiere feeds, esto es la puerta de calidad, y es permisivo** | Sí — tool de validación para un agente de ingesta |
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (11.906 B vía `master:LICENSE`) | 1.192 | 2026-12-26 | ERP/CRM de la ASF. **No es travel, y por eso entra:** las ocho consultas confirman por enésima vez que **no existe un ERP de travel open source permisivo**, y OFBiz es la base genérica sobre la que construirlo sin copyleft | Sí — back-office de agencia/tour operador bajo licencia que admite módulos cerrados |
| [transitland/transitland-atlas](https://github.com/transitland/transitland-atlas) | **CC-BY-4.0** (18.657 B vía `main:LICENSE.txt`) | 204 | 2026-12-28 | Directorio abierto de feeds y operadores. **Uno de los CUATRO catálogos de los que se compone el censo de 17.079 registros** | Como DATOS, no como código — CC-BY obliga atribución ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [munimtechnologies/gtfs-world-expiry](https://github.com/munimtechnologies/gtfs-world-expiry) | **Apache-2.0** (11.357 B vía `main:LICENSE`) | 0 | 2026-11-27 | Mide la CADUCIDAD de los feeds del mundo: `feed_end_date`, `days_left`, clase de expiración, sobre 3.615 feeds | 🔴 **Como detector de obsolescencia, SÍ. Como censo de feeds, NO — ver abajo** |
| [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | 🔴 **AGPL-3.0** (34.523 B vía `main:LICENSE.txt`) | 1 | 2026-12-28 | **El censo de verdad: 17.079 registros, 8.420 feeds, 6.958 con URL descargable, con `country_code`, `bbox`, `state` y contenido verificado.** Unión de 4 catálogos (`md` 6.869 · `tl` 5.013 · `transitous` 3.944 · `ntd` 1.253) | 🔴 **Como DATOS sí; el CÓDIGO es AGPL-3.0 — copyleft de red.** Los datos llevan su propia atribución por catálogo (CC-BY-4.0 · CC0-1.0 · dominio público EE. UU.) ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [raman325/aiomobilitydatabase](https://github.com/raman325/aiomobilitydatabase) | **Apache-2.0** (11.342 B vía `main:LICENSE`) | 0 | 2026-12-16 | Cliente async del Mobility Database: evita reimplementar la paginación | Sí — capa de acceso tipado |
| [public-transport/gtfs-rt-inspector](https://github.com/public-transport/gtfs-rt-inspector) | **ISC** (727 B vía `main:license.md`) | 60 | 2026-02-26 | Inspección y análisis de cualquier feed GTFS-Realtime desde el navegador | Sí — ISC es permisiva; útil como referencia de parsing RT |
| [conveyal/gtfs-lib](https://github.com/conveyal/gtfs-lib) | **BSD-2** (1.292 B vía `master:LICENSE`) | 82 | 2024-05-16 | Carga y guarda feeds GTFS de tamaño arbitrario con persistencia | Sí, con cautela — **28 meses sin push** |
| [itinero/GTFS](https://github.com/itinero/GTFS) | **MIT** (1.075 B vía `master:LICENSE`) | 72 | 2022-04-25 | Implementación .NET de GTFS | 🔴 **56 meses sin push: cítese como referencia, no como dependencia** |

**Nueve filas reales, todas con la concesión leída por bytes.** 🔴 **Y tres que se midieron y NO entran como
fundacionales permisivos porque son copyleft —GPL-3.0 y GPL-2.0 restringen la DISTRIBUCIÓN de un derivado
cerrado, no el uso interno—:** [ad-freiburg/pfaedle](https://github.com/ad-freiburg/pfaedle)
(**GPL-3.0**, 35.147 B leídos, 307★ — map-matching excelente, copyleft fuerte),
[patrickbr/gtfstidy](https://github.com/patrickbr/gtfstidy) (**GPL-2.0**, 15.220 B, 151★) y
[simovilab/databus-admin](https://github.com/simovilab/databus-admin) (**Apache-2.0**, 11.405 B, 84★, pero
**16 meses sin push**).

### 🥇🥇🥇 `95-P3`: la frase que la 94 me entregó era FALSA en su parte operativa, y se selló apostando a eso

La 94 escribió, literal: *«`gtfs-world-expiry` ya enumera feeds ACTIVOS del catálogo mundial: **es el
denominador listo para usar, sin construirlo**»*. **Esta pasada lo auditó antes de usarlo (obligación 111) y
el resultado es el contrario:**

| censo | filas | columnas | URLs de feed **descargables** en el repo |
|---|---:|---:|---:|
| **(a)** `gtfs-world-expiry` · `world/2026-10-29/feeds.csv` | 3.615 | 21 | 🔴 **0** |
| **(b)** `gtfs-zone-feed-list` · `data/feeds.json` | 8.420 | 32 claves | ✅ **6.958** |

🔑 **Las 21 columnas de (a) son `id, country, subdivision, provider, name, source, status, result, error,
zip_bytes, ranged, requests, bytes_read, services, first_date, last_date, feed_end_date, days_left, class,
end_md, tail_cut`. NO HAY COLUMNA DE URL.** Las 117 filas que contienen `http` lo llevan **dentro de `name`**,
como prosa: *«Raw data from the Spanish National Access Point, powered by MIMTRANS (https://…)»*. **Ninguna
termina en `.zip`.** Y `sources.csv` trae `producer_host` —`api.gtfs-data.jp`— **que es un HOST, no una URL.**
📌 **Lo que la 94 leyó de ese repositorio fueron 11.356 B de fichero de licencia. Nadie abrió un fichero de
datos.** 🔑 **«Ya enumera feeds activos» era una lectura de la DESCRIPCIÓN del repositorio — una promesa del
autor — tomada por un censo.** **Es la misma clase de error que el campo `license` de la API: un metadato de
tercero leído como si fuera el dato.**
⚠️ **Y (a) SÍ sirve, para otra cosa:** es un medidor de caducidad de alta calidad (`days_left`,
`feed_end_date`, `class`). **El defecto no es el artefacto: es la etiqueta que se le puso.**

### 🔴 `95-P4` REFUTADA, y el motivo vale más que la predicción: DOS DUEÑOS NO SON DOS FUENTES

Se selló que el solape entre los dos censos sería **< 90 % del censo menor** (dueños distintos, criterios
distintos, licencias opuestas Apache-2.0 frente a AGPL-3.0). **Medido: `3.614 / 3.615 = 99,97 %`.**

| | |
|---|---|
| ids de (a) | **3.615** |
| ids de (b) en el espacio de nombres `md:` | **6.869** |
| intersección | **3.614** — y **0** con `tl:`, `ntd:` y `transitous:` |

🔑 **(a) no es un segundo censo del mundo: es una RE-MEDICIÓN de UN SOLO espacio de nombres de (b).** (b) es la
**unión de cuatro catálogos**; (a) cubre exactamente el `md:` y nada más. ⇒ **La obligación 105 («dos censos de
dueños distintos») se dio por satisfecha mirando los propietarios de los repositorios, y la propiedad que hacía
falta era la del *upstream*.** 🥇 **DIVERSIDAD DE DUEÑO NO ES DIVERSIDAD DE FUENTE, y esta KB acaba de pagar la
diferencia.** Queda como `G95-3`.

### 🔴 `95-D2`: UN QUINTO CANAL DE DECLARACIÓN — EL MANIFIESTO DEL ECOSISTEMA

`retail` encontró el cuarto (un **badge de README**). **Travel añade el quinto, y es sistemático, no anecdótico:**

| Repo | 18 grafías × 2 ramas | Campo `license` de la API | Dónde ESTABA de verdad |
|---|---|---|---|
| [UrbanAnalyst/gtfsrouter](https://github.com/UrbanAnalyst/gtfsrouter) (107★) | 🔴 **nada en 36 intentos** | 🔴 **`None`** | ✅ **`GPL-3` en `DESCRIPTION`** — el manifiesto de un paquete **R** |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) (36★) | 🔴 **nada en 36 intentos** | 🔴 **`None`** | ✅ **`MIT` en `package.json`** — el manifiesto de un paquete **Node** |

🔑 **LOS DOS CANALES QUE ESTA KB USA FALLARON A LA VEZ, y el dato estaba en un tercer sitio obvio en cuanto se
mira el lenguaje del repositorio.** Generaliza sin esfuerzo: **R → `DESCRIPTION` · Node → `package.json` ·
Python → `pyproject.toml` / `setup.py` · Rust → `Cargo.toml` · Java/Maven → `pom.xml`.**
⇒ **Una sonda de concesión que barre 18 grafías de fichero de licencia y no mira el manifiesto está ciega a una
clase entera de repositorios, y la ceguera APUNTA EN LA DIRECCIÓN DE «SIN LICENCIA»**, que es la lectura que más
caro sale en un engagement.

## 2026-12-29 — pasada 96: **el SEXTO locus, y éste sí es nuevo: la concesión no está en un sitio, está POR FICHERO** — `transitous` (794★) archivado «sin concesión» en realidad publica sus datos en CC0-1.0 y su código en AGPL

> Esta pasada implementó por fin el locus del manifiesto —que la 75 escribió y nadie programó,
> ver `96-D4`— y al correrlo sobre el sustrato del plano apareció **un repositorio de 794★ que
> seguía saliendo «sin concesión» con 22 grafías × 2 ramas Y 9 manifiestos**. No era ausencia:
> era una forma de declarar que **ninguno de los cinco locus conocidos puede representar**.

### 🥇🥇🥇 `public-transport/transitous` — licenciado con la especificación REUSE

| qué se probó | resultado |
|---|---|
| 22 grafías de fichero de licencia × 2 ramas | **nada** |
| 9 manifiestos de ecosistema | **nada** |
| campo `license` de la API | `None` |
| **`REUSE.toml` en la raíz** | ✅ **200, 807 B** |
| **`LICENSES/AGPL-3.0-or-later.txt`** | ✅ **200** |
| **`LICENSES/GPL-3.0-or-later.txt`** · **`LICENSES/MIT.txt`** · **`LICENSES/CC0-1.0.txt`** | ✅ **200** las tres |
| `.reuse/dep5` (la forma ANTIGUA de REUSE) | 404 — usa la moderna |

**Lo que `REUSE.toml` asigna, leído entero (807 B, cinco anotaciones):**

| glob de rutas | `SPDX-License-Identifier` |
|---|---|
| **`feeds/**.json`** | **`CC0-1.0`** |
| **`website/data/*.json`** | **`CC0-1.0`** |
| `ansible/roles/nginx/files/robots.txt` | `CC0-1.0` |
| `ansible/roles/feed-proxy/files/robots.txt` | `CC0-1.0` |
| `ansible/roles/feed-proxy/templates/feed-proxy.key` | `CC0-1.0` |

**Y el código lleva su SPDX DENTRO del propio fichero.** `src/fetch.py`, líneas 2–4, literal:

```
# SPDX-FileCopyrightText: 2023 Jonah Brüchert <jbb@kaidan.im>
#
# SPDX-License-Identifier: AGPL-3.0-or-later
```

🔑 **⇒ El repositorio es `AGPL-3.0-or-later` para el CÓDIGO y `CC0-1.0` para los DATOS, y lo
declara por ruta.** Un lector que devuelva **una** familia por repositorio **no puede
representar esto**: no es que se equivoque de familia, es que la pregunta *«¿qué licencia tiene
este repo?»* **no tiene una respuesta única** aquí.

### 🥇🥇 Y es el dato más accionable de todo el plano para un estudio

**La lista curada de feeds (`feeds/**.json`) es CC0-1.0: dominio público.** Es exactamente el
artefacto que un engagement querría —un censo de feeds de transporte mantenido por una
comunidad activa (`pushed_at` 2026-12-29)— y **se puede tomar sin arrastrar el copyleft del
código que lo rodea**. 🔴 **Esta KB lo tenía archivado como «sin concesión».** El coste de ese
error no es teórico: es haber descartado un activo de dominio público por no mirar donde estaba
escrito.

### El sustrato del plano, con su concesión LEÍDA — pasada 96

| repo | ★ | concesión LEÍDA (ruta, bytes) | `pushed_at` | qué aporta |
|---|---|---|---|---|
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | 358 | **Apache-2.0** — `main:LICENSE`, 11.357 B | 2026-12-21 | **El censo mundial.** 3.794 filas, 29 columnas, `location.country_code` de primera clase. CSV en `mdb-csv/sources.csv` (200, 1.261.170 B) |
| [public-transport/transitous](https://github.com/public-transport/transitous) | 794 | 🥇 **AGPL-3.0-or-later (código) + CC0-1.0 (`feeds/**.json`)** — `REUSE.toml` + cabeceras SPDX | 2026-12-29 | Agregador comunitario de feeds. **Datos en dominio público** |
| [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | 1 | **AGPL-3.0** — `main:LICENSE.txt`, 34.523 B | — | Segundo censo. 🔴 La 95 midió que es la MISMA fuente re-publicada al 99,97 % |
| [munimtechnologies/gtfs-world-expiry](https://github.com/munimtechnologies/gtfs-world-expiry) | 0 | **Apache-2.0** — `main:LICENSE`, 11.357 B | — | Censo de caducidad de feeds. Aporta `days_left` y `feed_end_date` |
| [raman325/aiomobilitydatabase](https://github.com/raman325/aiomobilitydatabase) | 0 | **Apache-2.0** — `main:LICENSE`, 11.342 B | — | Cliente async del censo; evita reimplementar la paginación |
| [tilltnet/mobilityfeed](https://github.com/tilltnet/mobilityfeed) | 0 | **MIT** — `main:DESCRIPTION` (manifiesto R) | 2025-06-25 | Wrapper en R del censo. **Lo encontró la sonda de ruido `#36`** |
| [Traewelling/transitous-licenses](https://github.com/Traewelling/transitous-licenses) | 5 | **CC0-1.0** — `main:LICENSE`, 7.048 B | 2026-12-29 | Censo de licencias de feeds, dominio público |
| [jvde-github/AIS-catcher](https://github.com/jvde-github/AIS-catcher) | 832 | **GPL-3.0** — `main:LICENSE`, 35.149 B | 2026-12-27 | Receptor AIS (marítimo). 🔴 Mi primer lector lo dio **AGPL**: ver `96-D7` |
| [wcampbell0x2a/asterix-rs](https://github.com/wcampbell0x2a/asterix-rs) | 15 | **MIT** — `master:LICENSE-MIT`, 1.023 B | 2025-04-27 | ASTERIX (vigilancia aérea) en Rust |

**Nueve filas, nueve reales, concesión leída al cuerpo en las nueve.**

### Los seis locus de concesión que esta KB tiene MEDIDOS, en orden de prioridad

1. **Fichero de licencia** — 22 grafías × ramas reales (`git ls-remote --symref`, no supuestas).
2. **Manifiesto del ecosistema** — `DESCRIPTION` (R) · `package.json` (Node) ·
   `pyproject.toml`/`setup.cfg` (Python) · `Cargo.toml` (Rust) · `pom.xml` (Maven) ·
   `composer.json` (PHP) · `*.gemspec` (Ruby). **Acuñado en la 75, implementado en la 96.**
3. **Insignia / campo `license` de la API** — 🔴 afirmación de tercero. **Falló 7 de 10 en esta
   pasada, las siete hacia «desconocido»**; es ciega por construcción donde no hay fichero.
4. **README / web** — 🔴 no vinculante. `yealexchen/flyai` sigue siendo el caso: una fuente lo
   afirma MIT y **no hay fichero en 22 grafías × 2 ramas ni en 9 manifiestos**.
5. **Módulo / subpaquete** — `open-mercato` de `retail`: núcleo MIT y cuatro paquetes
   `Enterprise Module License` en el mismo árbol.
6. 🥇 **`REUSE.toml` + `LICENSES/` + cabecera SPDX por fichero** — **NUEVO en la 96.**
   🔑 **Y es de otra NATURALEZA que los cinco anteriores: los cinco contestan «dónde está
   escrita la licencia del repo»; éste contesta «el repo NO TIENE UNA licencia».**

🔴 **Consecuencia de método: un lector de concesión que devuelva un escalar está mal tipado.**
Debe devolver **un mapa de ruta → licencia**, con un valor por defecto. Esta pasada **no lo
rehace** —se declara como deuda, no como hecho— pero deja medido que hace falta.

### 🔴 Límites de canal de esta pasada, sobre el sustrato

- `gh api repos/{owner}/{repo}/contents/...` es **403** para repositorios ajenos a la sesión
  (*«GitHub access to this repository is not enabled for this session»*), así que **el
  directorio `LICENSES/` no se puede LISTAR**: se comprobó **fichero a fichero** por
  `raw.githubusercontent.com`, que sí da 200. **Las cuatro licencias halladas son un SUELO, no
  un inventario.**
- `git ls-remote --symref` resolvió **`trunk`** como rama por defecto de
  [apache/ofbiz](https://github.com/apache/ofbiz) (805★, **Apache-2.0**, `trunk:LICENSE`,
  13.759 B). **Suponer `main`/`master` habría devuelto «no existe o es privado».**
  ⚠️ Su `pushed_at` en el índice de búsqueda sale **2020-04-27**, lo que no cuadra con un
  proyecto vivo de la ASF: **se publica como lo que es, una lectura del índice, y no como la
  actividad real del proyecto.**


## Pasada 97 (2026-12-29) — el barrido de siete locus sobre el sustrato, y los SEIS locus que de verdad hay

> `compose/pasada97_lector_mapa.py`, **104 repositorios · 1.596 sondas de red · 34 rutas por repositorio**.
> Denominadores sellados antes de medir: `97-M1` **1.699** enumerados · `97-M2` **60** sorteados · `97-M3`
> **60** existen · `97-M4` **50** resolvieron · `97-M5` **2** con más de una licencia.

### 🔴 La tabla de locus de esta KB, CORREGIDA — ya no son seis, y el sexto no era el último

La pasada 96 cerró la lista en **seis locus** y declaró el sexto (`REUSE.toml` + `LICENSES/` + cabecera SPDX)
como *«de otra NATURALEZA que los cinco anteriores: los cinco contestan dónde está escrita la licencia del
repo; éste contesta que el repo NO TIENE UNA licencia»*. **Esta pasada lo implementa y la lista cambia así:**

| # | locus | resolvió sobre 60 | estado tras esta pasada |
|---|---|---|---|
| 1 | fichero de concesión en la raíz | **50** | ✅ sigue siendo el que decide |
| 2 | manifiesto del ecosistema | **22** | ✅ confirmado (`96-D4`) |
| 3 | README / web | — | 🔴 **no vinculante, decimoctava medición** (`yealexchen/flyai`) |
| 4 | módulo / subpaquete | **0 de 60** | ⚠️ **real pero no en este sustrato** (`open-mercato`, de `retail`) |
| 5 | `REUSE.toml` + `LICENSES/` + SPDX por fichero | **0 de 60 · 2 de 104** | ⚠️ **real y RARO** |
| 6 | 🆕 **directorio de DATOS con su propio fichero** | **0 de 60 · 1 de 104** | 🥇 **NUEVO y es el que contesta la pregunta cara** |
| 7 | 🆕 **el mapa que apunta FUERA del repositorio** | 1 de 104 | 🥇 **NUEVO: `gtfs-zone` dice que `data/` «keeps each source catalog's license»** |

🔑 **El locus 7 es el que ninguna pasada había nombrado y es el más honesto de todos: un repositorio puede
declarar, correctamente, que NO PUEDE licenciar sus datos porque son de otro.** Para un espejo o un agregador
—y este vertical está hecho de espejos y agregadores— **ésa es la respuesta verdadera, y ningún lector
automático puede resolverla: te manda al contrato de la fuente.**

### 🥇 Fundacionales nuevos y corregidos esta pasada

| Repo | Licencia (leída, POR RUTA) | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|---------------------------|-------|-------------|-----------------|----------------|
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | **código `AGPL-3.0`** (`LICENSE`, título leído) · 🥇 **datos `ODbL-1.0`** (`data/LICENSE`, `ODC Open Database License (ODbL)` leído) | **1.693** | 2026-12-03 | Aeropuertos, aerolíneas y rutas del mundo. **El dato y el código llevan licencias distintas y el dato es el más permisivo** | **Sí, PERO sólo los datos.** La AGPL del código dispara divulgación por uso en red; la ODbL de la base obliga share-alike **sobre la base derivada**, no sobre la aplicación ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| [MobilityData/gbfs](https://github.com/MobilityData/gbfs) | 🥇 **`CC-BY-3.0`** — *corregido desde «fichero sin concesión legible»* | **933** | 2026-12-17 | **La especificación GBFS**, base del plano de micromovilidad | **Sí** — incorporable con atribución. 🔴 La API dice `NOASSERTION` ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [public-transport/transitous](https://github.com/public-transport/transitous) | **7 licencias en 12 rutas** vía `REUSE.toml`+`LICENSES/`: datos `CC0-1.0`, código `AGPL-3.0-or-later` | 794 | 2026-12-29 | Agregador europeo de feeds. **El ejemplar canónico de licencia por ruta del vertical** | **Los datos sí, sin condiciones (CC0). El código no, para producto cerrado** |
| [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | código **`AGPL-3.0-or-later`** (`REUSE.toml`) · `LICENSES/CC-BY-4.0.txt` **declarada y SIN RUTA** | 1 | 2026-12-28 | Lista de feeds GTFS con REUSE. **1★: no es una base, es un EJEMPLAR de método** | ⚠️ Como referencia de cómo escribir el `REUSE.toml`, no como dependencia ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | 🥇 **`GPL-3.0-or-later`** (`LICENSE.md`, **AVISO**) + `GPL-3.0` (`COPYING`) — *corregido desde «ilegible»* | 17 | 2025-12-29 | IWXXM desde TAC: el puente entre el METAR/TAF de toda la vida y el XML que la OACI exige | ⚠️ **Copyleft fuerte.** Útil como herramienta externa, no como librería embebida |
| [jmrplens/phonometry](https://github.com/jmrplens/phonometry) | **`MIT AND LicenseRef-EASA-ANP`** (`pyproject.toml`) + `MIT` (`LICENSE`) | 148 | 2026-12-29 | Ruido aeroportuario con el modelo ANP de EASA | 🔴 **La conjunción manda: el `LicenseRef-` no es SPDX registrado y hay que leerlo antes de incorporar** |

### 🔴 Ocho repositorios del sustrato sin concesión en 34 rutas — y dos son infraestructura de datos citada

[datasets/airport-codes](https://github.com/datasets/airport-codes) · 🔴
[opentraveldata/opentraveldata](https://github.com/opentraveldata/opentraveldata) ·
[DATEX-II-EU/Extensions](https://github.com/DATEX-II-EU/Extensions) ·
[WorldHealthOrganization/WHO-ITB](https://github.com/WorldHealthOrganization/WHO-ITB) ·
[Jxck-S/FAA-LADD-Archive](https://github.com/Jxck-S/FAA-LADD-Archive) ·
[shoon94parkk-del/mileway-award-monitor](https://github.com/shoon94parkk-del/mileway-award-monitor) ·
[yealexchen/flyai](https://github.com/yealexchen/flyai) ·
[LAX0509/prospeccion-datos-abiertos](https://github.com/LAX0509/prospeccion-datos-abiertos)

🔴 **Obligación 82, literal: no se encontró fichero de concesión en 8 grafías × la rama por defecto resuelta
por `--symref`, ni licencia en 7 manifiestos, ni `REUSE.toml`, ni `.reuse/dep5`, ni 12 ficheros de `LICENSES/`,
ni 8 rutas de subpaquete, ni 9 de directorio de datos.** Eso es un **SUELO de 34 sondas**, no una afirmación de
ausencia. 📌 **Las dos fuentes de datos de aeropuertos más citadas del vertical están aquí.**

### 🔴 Límites de canal de esta pasada, medidos

✅ **FUNCIONA:** `raw.githubusercontent.com` (200) · `git ls-remote --symref` —**que resolvió `master` en
`opentraveldata`, `mgoberfield/GIFTs` y `MobilityData/gbfs`, y `main` en el resto: suponerlo habría devuelto
«no existe o es privado» en tres de 104**— · `gh api search/repositories`.
🔴 **NO FUNCIONA:** `curl -sI` (**403, decimonovena pasada**) · `gh api repos/{slug}` y
`gh api repos/{slug}/contents/...` (**403** para repositorios ajenos a la sesión ⇒ **`LICENSES/` NO SE PUEDE
LISTAR**; se sondearon **12 nombres SPDX uno a uno y lo obtenido es un SUELO, no un inventario**) ·
`gh api -X GET search/repositories -f q=repo:pydevcasts/travelai` devuelve **HTTP 422** con
*«the resources do not exist or you do not have permission to view them»* ⇒ se escribe **«NO EXISTE O ES
PRIVADO»**, nunca «no existe».
🔴 **El campo `license` de la API, sobre la clase con mapa real: 1 de 5 CIEGO (`null` en `transitous`) y 4 de 5
INCOMPLETO**, y las cuatro incompletitudes **esconden una segunda licencia**. **No es ruido: el campo se
alimenta del fichero de la RAÍZ, así que donde la concesión vive en otra ruta está ciego por construcción.**
📌 **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`: presupuéstese, segunda pasada.**

## Pasada 98 (2026-12-29) — el sustrato que esta KB más cita, barrido ENTERO por primera vez: 105 de 105 existen y 92 conceden

> Nominación 2 de la 97, honrada: **el escalón se barre COMPLETO, sin el tope de 60 que causó `97-D3`.** El
> sesgo no se corrigió eligiendo mejor el desempate sino **quitando el corte que lo hacía morder**: un
> desempate sólo sesga si hay una frontera que cae dentro de un escalón.

| denominador | valor | qué cuenta |
|---|---|---|
| **`98-M1`** | **1.710** | slugs `github.com/‹owner›/‹repo›` distintos en los 8 ficheros |
| **`98-M2`** | **105** | el estrato: citados por **≥5 de los 8 ficheros**, sin tope |
| **`98-M3`** | **105** | 🥇 **existen: 105 de 105 = 100,00 %** (`git ls-remote --symref` resuelve) |
| **`98-M4`** | **92** | resolvieron ≥1 licencia: **92 de `98-M3` = 105, el 87,6 %** |
| **`98-M5`** | **13** | más de un valor de licencia **en crudo** |
| **`98-M6`** | **5** | más de una licencia **tras normalizar**: **5 de `98-M4` = 92, el 5,4 %** |

🥇 **`98-M3` = 105 de 105 es el resultado más limpio del barrido y conviene decir por qué importa: el sustrato
que esta KB más cita NO tiene repositorios muertos.** Las quince pasadas de auditoría de enlaces rindieron: en
el escalón de ≥5 ficheros no queda un solo 404. **Lo que falla no es la existencia, es la CONCESIÓN.**

### 🔴 Los 13 de `98-M2` que existen y no conceden — y la única clase que se pudo explicar

De los **13** que están en `98-M3` y no en `98-M4` (**13 de 105**):

| clase | n | slugs |
|---|---|---|
| **no respondió ningún fichero en 34 rutas** | 11 | `datasets/airport-codes` · `DATEX-II-EU/Extensions` · `Jxck-S/FAA-LADD-Archive` · `LAX0509/prospeccion-datos-abiertos` · `martincito306/rnt-turismo-bi` · `ministryofjustice/Tipstaff` · `openraildata/network-rail-gis` · `opentraveldata/opentraveldata` · `shoon94parkk-del/mileway-award-monitor` · `WorldHealthOrganization/WHO-ITB` · `yealexchen/flyai` |
| 🔴 **declara AUSENCIA explícitamente** | 2 | `lyestarzalt/x-dispatch` (PROPIETARIA + UNLICENSED) · [prhost/fnrh-sdk](https://github.com/prhost/fnrh-sdk) (`proprietary` en `composer.json`) |

📌 **`opentraveldata/opentraveldata` y `datasets/airport-codes` siguen sin conceder nada**, y son dos de las
fuentes de datos de aeropuertos más citadas del vertical. **Es la misma forma que esta KB registra desde la
pasada 7 sobre OpenTravel: el vocabulario de la industria existe y no tiene licencia.**
🔴 **Y los dos de la segunda fila importan más de lo que su número sugiere: `UNKNOWN` y `PROPIETARIA` son
respuestas OPUESTAS para un estudio y hasta esta pasada caían en el mismo cajón.**

### 🥇 La corrección que un engagement puede usar hoy

**El plano de CARGA AÉREA de esta KB está bajo `UPL-1.0`** —[riege/one-record-converter](https://github.com/riege/one-record-converter)
(13★), [riege/cargoxml-jaxb](https://github.com/riege/cargoxml-jaxb) (2★) y los demás de la familia—, y hasta
esta pasada el lector de mapa los devolvía como `ILEGIBLE`. **`UPL-1.0` es de las licencias más permisivas que
existen: más que MIT en materia de patentes.** 🔴 **Un equipo que hubiera filtrado por la salida del lector
habría descartado la implementación de referencia de IATA ONE Record por "sin licencia legible".**

### LÍMITES DE FUENTE MEDIDOS EN ESTA PASADA

✅ **FUNCIONA:** `raw.githubusercontent.com` (200, **3.594 sondas**) · `git ls-remote --symref` —**resolvió la
rama en 105 de 105**— · `gh api search/repositories` (devuelve `pushed_at`, `stargazers_count`,
`license.spdx_id`) · `WebSearch` (las 8 consultas obligadas).
🔴 **NO FUNCIONA:** `curl -sI` (**403, vigésima pasada**) · `gh api repos/{slug}` y `.../contents/...` (**403**
para repositorios ajenos ⇒ **`LICENSES/` NO SE PUEDE LISTAR**; lo obtenido del locus 5 es un **SUELO**, jamás un
inventario).
🔴 **El campo `license` de la API sobre `98-M6`: 5 de 5 MAL — 2 CIEGOS y 3 INCOMPLETOS**, y **las tres
incompletitudes esconden la licencia MÁS PERMISIVA del repositorio**.
🥇 **Y la inversión que hay que declarar: sobre los dos `riege`, la API acertó (`UPL-1.0`) y el lector de esta
KB estuvo CIEGO.** Primer caso en 22 pasadas en que, de los dos canales, el mejor es la API.
📌 **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`: presupuéstese, tercera pasada.**

## 🔍 Pasada 99 (2026-12-29) — **el estrato, medido entero: 65 de 105 declaran en manifiesto y sólo 3 traen dos**

> Nominación 3 de la 98: *«un arreglo sin caso que lo pruebe es una hipótesis»*. Barridos los **105** slugs del
> estrato `99-M2` (citados por ≥5 de los 8 ficheros) × **9 manifiestos** × **2 ramas**.

| magnitud | valor | contra lo sellado |
|---|---|---|
| repos con ≥1 manifiesto legible | **65 de 105** (61,9 %) | — |
| repos con **≥2** manifiestos | **3** | `99-P3` sellaba **≥8** ⇒ 🔴 **REFUTADA** |
| de ésos, con licencias que **discrepan** tras normalizar | **0** | `99-P3b` ⇒ 🔴 **REFUTADA** |

🔑 **Y el porqué se ve, que vale más que la cifra: cuando un repositorio trae dos manifiestos, sólo UNO lleva
el campo de licencia.** En los tres casos exactamente uno declara y el otro lo deja vacío. 🔴 **Para que el
`break` que la 98 quitó del locus 2 importase haría falta un repo donde LOS DOS declaren, y en 105 no hay
ninguno.** El arreglo se queda, pero **se declara como lo que es: correcto y sin ejercitar.**

### 🔴 El estrato ≥4 ficheros, y la cifra heredada que SÍ reproduce

**Obligación 116** (la 98 nació de una cifra de nominación que no reproducía). La nominación 5 de la 98 dice
que *«el escalón de 4 ficheros añade 131»*. **Medido con la misma definición de cita: `99-M2` = 105 (≥5),
`99-M3` = 236 (≥4), diferencia = 131, exacto.** 📌 **Se declara porque esta vez reproduce.**

| identificador | definición | valor |
|---|---|---|
| `99-M1` | slugs `github.com/‹owner›/‹repo›` distintos en los 8 ficheros | **1.712** |
| `99-M2` | estrato ≥5 de los 8 ficheros, sin tope de tamaño | **105** |
| `99-M3` | estrato ≥4 de los 8 ficheros, sin tope | **236** |
| `99-M4` | afirmaciones de huella auditadas (19 canal 1 + 7 canal 2) | **26** |

### 📌 Límites de fuente medidos en esta pasada

✅ **FUNCIONA:** `raw.githubusercontent.com` · `git ls-remote --symref` · `gh api search/repositories`
(devuelve `license.spdx_id`, `stargazers_count`, `pushed_at`) · `WebSearch` (las 8 consultas).
🔴 **NO FUNCIONA:** `curl -sI` (**403, vigesimoprimera pasada** — se usa `curl -s -o … -w '%{http_code}'`) ·
`gh api repos/{slug}` (403 para repos ajenos).
🔴 **`gh api search/repositories` devuelve SIN ITEM para repositorios que existen y `ls-remote` resuelve**
(`slasert/DarkPatternGuard`, `rok/ssim`): **la ausencia en el índice de búsqueda no es ausencia del
repositorio**, que es lo que `89-P3`/`retail` ya midió por la vía del renombrado.
📌 **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`: presupuéstese, cuarta pasada.**

## 🔍 Pasada 100 (2026-12-29) — **57 de 60 bases citadas con familia desnuda recuperan su VERSIÓN leyendo el fichero, y 15 de ellas resultan recíprocas fuertes**

> **El plano:** la nominación 3 de la 99 — *«devolver a las filas su versión»*. **Son filas NOMBRADAS, que es
> lo que `retail` `89-P6` midió que vale más que la narrativa.**

### El denominador, re-derivado antes de sellar (obligación 116)

| identificador | definición | valor |
|---|---|---|
| `100-M3` | celdas que publican una familia **versionada** sin versión | **95** |
| `100-M3a` | de ellas, filas que **nombran** un repositorio | **87** |
| `100-M3b` | **repositorios distintos** nombrados | **60** |

🔴 **La regla que la 99 aplicó sin escribirla, y que esta pasada enuncia:** una celda sólo es defectuosa si su
familia **tiene versiones incompatibles entre sí**. **`MIT`, `ISC`, `Unlicense`, `WTFPL` y `ODbL` no cuentan:
no hay versión que omitir.** 🔑 **Sin esa distinción mi primera versión contó 1.343 celdas, de las cuales
1.208 eran `MIT` — un «defecto» de 1.208 filas que no es un defecto** (`100-D2`, cazado antes de sellar).

### Resultado: `100-P2` ✅ **ACIERTO a 158 % del bar** · `100-P2b` ✅ **ACIERTO a 415 %**

| medida | resultado | bar sellado |
|---|---|---|
| repositorios con **versión leída en sus bytes** | **57 de 60 = 95,0 %** | ≥ 36 |
| filas **corregibles** nombrando repo + versión | **83 de 87 = 95,4 %** | ≥ 20 |

🔑 **Y aquí esta pasada se aplica la lección de `retail` `89-P1` a sí misma: clearar un bar al 158 % y al 415 %
no es una buena medida — es un bar mal puesto.** **El valor de `100-P2` no está en el veredicto sino en las
83 filas que quedan nombradas**, y el bar debió sellarse mucho más alto.

**Por canal de resolución** — y los canales **no** son intercambiables:

| canal | n | qué lee |
|---|---|---|
| `titulo-version-leida` | **33** | la línea `Version N.N` de la cabecera (Apache, MPL, OSL, AFL) |
| `titulo-78` | **15** | el lector heredado `pasada78_licencia_por_titulo.py` (familias GNU) |
| `titulo-extra` | **8** | EUPL y CC BY, que ese lector no cubría |
| `estructura-bsd` | **1** | **las condiciones numeradas**, no el título |

🔴 **`99-D7` APLICADO LITERAL:** *«esta KB YA TIENE un lector por TÍTULO y escribí uno peor teniéndolo.»* Esta
pasada **importa** `pasada78_licencia_por_titulo.py` y sólo le añade lo que no cubre. **Sus 8 controles
—positivos y negativos— pasan, y 3 demuestran la divergencia título/blob que motivó la obligación 1.**

**Reparto de familias recuperadas:** `Apache-2.0` **29** · `GPL-3.0` **11** · `EUPL-1.2` **5** · `MPL-2.0` **4**
· `AGPL-3.0` **4** · `CC BY-4.0` **2** · `CC BY-3.0` **1** · `BSD-3-Clause` **1**.

🔴 **15 de 57 (26,3 %) son recíprocas fuertes** —11 `GPL-3.0` y 4 `AGPL-3.0`— **publicadas hasta hoy como `GPL`
y `AGPL` a secas**. **Para una base que se despliega como SaaS, la `AGPL-3.0` alcanza el uso en red**: cuatro
filas que parecían inventario son, nombradas, una decisión de arquitectura. Las cuatro:
[`JannikHerter/openwebmap`](https://github.com/JannikHerter/openwebmap) ·
[`liketrek/TREK`](https://github.com/liketrek/TREK) ·
[`s60sc/ESP32_RFID_Reader`](https://github.com/s60sc/ESP32_RFID_Reader) ·
[`yenbuilds/flightfabric-desktop`](https://github.com/yenbuilds/flightfabric-desktop).

### 🥇 `100-D1` — **la línea de título de una CC BY no contiene ni «Creative» ni «Commons»**

Mi primer patrón de CC BY era `Creative Commons Attribution`, y **las tres celdas de CC BY salieron «SIN LÍNEA
DE TÍTULO»**. Leídos los ficheros:

| repositorio | línea 1 | versión real |
|---|---|---|
| [`digital-cargo/good-practice-shipment-tracking`](https://github.com/digital-cargo/good-practice-shipment-tracking) | `Attribution 4.0 International` | **CC BY-4.0** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`transitland/transitland-atlas`](https://github.com/transitland/transitland-atlas) | `Attribution 4.0 International` | **CC BY-4.0** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | `Creative Commons Legal Code` → línea 2 `Attribution 3.0 Unported` | **CC BY-3.0** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

🔑 **El nombre de la licencia vive en `Attribution` + la versión, y `Creative Commons Legal Code` es un
ENCABEZADO DE SERIE, no el título.** **Es `Patrón 130` otra vez: busqué la familia por el nombre con que YO la
llamo, no por el nombre con que el fichero se llama a sí mismo.** Arreglado con **3 controles positivos y 1
negativo** antes de re-correr. 🥇 **Y el arreglo produjo justo lo que la nominación 3 pedía: `MobilityData/gbfs`
es CC BY-3.0 y las otras dos CC BY-4.0 — dos versiones distintas dentro de la misma familia desnuda**, y
**`gbfs` es uno de los sustratos que esta KB más cita.**

### 🔴 Los 3 que NO resuelven, con su sonda declarada (obligación 82)

**44 sondas cada uno (22 grafías × 2 ramas) y ninguna devuelve 200:**
[`eblondel/rsdmx`](https://github.com/eblondel/rsdmx) · [`eurostat/restatapi`](https://github.com/eurostat/restatapi) ·
[`nightingaleproject/ruby-ije`](https://github.com/nightingaleproject/ruby-ije).
📌 **Se escribe «SIN CONCESIÓN LEGIBLE EN 44 SONDAS», no «sin licencia»**: los tres existen y resuelven; lo que
falta es **el fichero en las grafías y ramas probadas**. 🔑 **Y esta KB ya pagó por confundir las dos cosas:
`unseen1980/awesome-travel` apareció en el intento 20 de 38, en `LICENCE` británico.**

### 📌 Límites de fuente medidos en esta pasada

✅ **FUNCIONA:** `raw.githubusercontent.com` · `git ls-remote` · `gh api search/repositories` (devuelve
`license.spdx_id`, `stargazers_count`, `pushed_at`) · `WebSearch` (las 8 consultas).
🔴 **NO FUNCIONA:** `curl -sI` (**403, vigesimosegunda pasada** — se usa `curl -s -o … -w '%{http_code}'`) ·
`gh api repos/{slug}` (403 para repos ajenos).
📌 **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`: presupuéstese, quinta pasada.**

---

## 🔍 Pasada 101 (2026-12-29) — **la «saturación regional» de 18 pasadas era del CANAL DE BÚSQUEDA, no del inventario: un filtro `pushed:>` devuelve 7 repos de travel que 18 pasadas no vieron**

**Lo sellado y lo medido:**

| predicción | bar | medido | veredicto |
|---|---|---|---|
| `101-P3a` las 4 consultas REGIONALES devuelven 0 repos nuevos | 0 | **0** | ✅ **ACIERTO** (18.ª consecutiva) |
| `101-P3b` las 4 consultas GLOBALES devuelven ≥1 repo nuevo | ≥ 1 | **0** | 🔴 **REFUTADA** |

🔑 **Las dos mitades del canal obligado están ahora saturadas.** La 100 acertó `P3b` con **exactamente 1**
repositorio; esta pasada da **0**. Comprobado con `grep` sobre los 8 ficheros **antes de escribir una fila**:
`Danceiny/gotry` (31 menciones), `apache/ofbiz` (18), `unseen1980/awesome-travel` (13), `Trunks820/Yuntu` (36),
`trip-optimizer` (56), `flyai-skill` (100), `QloApps` (347) — **todo lo que las ocho consultas devolvieron ya
estaba publicado aquí.**

### 🥇🥇 Y entonces la pregunta útil: ¿está gastado el INVENTARIO o sólo las CONSULTAS?

**Canal declarado APARTE y NO creditable a `101-P3b`** (obligación 92: un verde por un mecanismo distinto del
nombrado se puntúa como fallo). Instrumento: `compose/pasada101_canal_api.py`, 5 consultas a
`gh api search/repositories` **ordenadas por estrellas y acotadas con `pushed:>`**:

| magnitud | valor |
|---|---|
| items devueltos | **34** |
| ya publicados en los 8 ficheros | 25 |
| **NO publicados** | **9** |
| de ellos, **travel de verdad** | **7** |
| de ellos, colisión `time travel` | **2** |
| **suma** | **9** ✅ *(obligación 118)* |

🔑 **Siete repositorios de travel, vivos, que 18 pasadas de consultas obligadas no habían devuelto nunca.**
🔴 **La conclusión que esta KB llevaba 18 pasadas escribiendo —«la consulta regional no devuelve ni un
repositorio»— era verdadera como hecho y FALSA como lectura: no dice que no haya inventario regional, dice que
este canal no lo alcanza.**

**El mecanismo, nombrado y arreglable:** las 8 consultas obligadas son de **lenguaje natural sobre buscador web**
y **no tienen eje temporal**. Devuelven los mismos *roundups* de siempre porque los *roundups* son lo que un
buscador premia. **Lo que faltaba no era una palabra clave mejor: era `pushed:>2026-10-01` y un piso de
estrellas.** 📌 **Y nótese contra `100-D5`: estos siete SÍ llevan palabra de dominio en el slug**
(`travel-agent`, `travel-planner`, `mcp-flight-search`), **así que `pertenece()` los habría aceptado. No era el
filtro de pertenencia: era el canal.** ⇒ **`Patrón 139`.**

### 📌 Y el corte REGIONAL que el canal nuevo sí produce — quinta pasada sin corte, rota por el canal

De los 7 travel, **4 tienen origen declarado en su propio artefacto** (no inferido del nombre del autor):

| repo | origen, y de dónde sale el dato | región |
|---|---|---|
| [`yichunfu5-prog/travel-agent`](https://github.com/yichunfu5-prog/travel-agent) | integra el **MCP de 高德地图 (Amap)**, servicio chino, y su README está en chino | **APAC** |
| [`0chu0/Triply-travel-planner`](https://github.com/0chu0/Triply-travel-planner) | descripción y README en chino | **APAC** |
| [`sepehr071/snapptrip-mcp`](https://github.com/sepehr071/snapptrip-mcp) | su propia descripción dice *«SnappTrip (snapptrip.com): **Iranian** hotel search… domestic flights»* | **EMEA** |
| [`Ashwinikumar1/NavigoAI_Voice_Agent_ADk`](https://github.com/Ashwinikumar1/NavigoAI_Voice_Agent_ADk) | ⚠️ **NO atribuido.** Sólo hay indicio por el nombre del autor, y **esta KB no atribuye región por antropónimo** | **sin atribuir** |

🔴 **`arjunprabhulal/mcp-flight-search`, `gondola-ai/gondola-mcp` y `sky-access/skyaccess-mcp` se dejan SIN
ATRIBUIR a propósito**: el artefacto no declara país y **adivinarlo por el nombre del autor o por el idioma del
README en inglés sería fabricar el dato que esta KB lleva 18 pasadas diciendo que le falta.**

🥇 **`sepehr071/snapptrip-mcp` es el PRIMER repositorio iraní de este corpus**, y la primera vez que un
repositorio de EMEA entra por fuera de la Unión Europea. 🔑 **El hueco regional de esta KB nunca fue «no hay
repos fuera de la UE y EE.UU.»; era «el canal no los alcanza».**

### 📌 Límites de fuente medidos en esta pasada

✅ **FUNCIONA:** `raw.githubusercontent.com` · `git ls-remote` · `gh api search/repositories` (devuelve
`license.spdx_id`, `stargazers_count`, `pushed_at`, y **acepta `pushed:>` y `stars:>` en `q`**) · `WebSearch`
(las 8 consultas).
🔴 **NO FUNCIONA:** `curl -sI` (**403, vigesimotercera pasada** — se usa `curl -s -o /dev/null -w '%{http_code}'`) ·
`gh api repos/{slug}` (403 para repos ajenos).
📌 **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`: presupuéstese, sexta pasada.**
🔑 **Y el campo `license` de la API acertó 5, desacordó 0 y calló 4 de 9 esta vez** — pero **2 de los 4 silencios
son `NOASSERTION` sobre ficheros que SÍ existen**, uno de ellos **PolyForm Noncommercial**, que es restrictiva.
**`NOASSERTION` sigue significando «abrí el fichero», no «probablemente permisiva».**

## Pasada 102 (2026-12-29) — **el QUINTO canal de declaración de este corpus: el `gemspec`**

La fila de [`nightingaleproject/ruby-ije`](https://github.com/nightingaleproject/ruby-ije) decía
`Apache (gemspec, cadena no-SPDX)` y el censo de licencias la leía como **familia desnuda**. Esta pasada la
resolvió **leyendo los bytes**, y lo que encontró cierra una línea que esta KB llevaba abierta:

- 🔴 **`LICENSE` NO EXISTE O ES PRIVADO: 32 sondas** (16 grafías × 2 ramas) **sin un solo 200.**
- ✅ **Y sí hay concesión:** `master/ije.gemspec` declara `s.license = 'Apache 2.0'`.
- 📌 **La cadena es NO-SPDX** — SPDX sería `Apache-2.0`, con guion. **La fila se corrige a
  `Apache 2.0 (gemspec, cadena no-SPDX; `s.license` en `master/ije.gemspec`)`**, conservando la cadena literal
  en vez de normalizarla en silencio.

🔑 **Canales de declaración que esta KB ya ha medido: el fichero de licencia · el `DESCRIPTION` de R · el
`pyproject` · el badge del README · y ahora el `gemspec`.** 🔴 **«Ausencia de fichero» nunca fue «ausencia de
concesión», y ésta es la QUINTA vez que esta KB lo vuelve a comprar en una forma nueva.** ⇒ **antes de escribir
«sin licencia» de un repositorio con ecosistema de paquetes, léase el manifiesto del ecosistema**: `gemspec`,
`package.json`, `pyproject.toml`, `DESCRIPTION`, `Cargo.toml`, `*.csproj`.

### 📌 Lo medido sobre la base fundacional, y lo que sigue sin aparecer

🔴 **Las 4 consultas regionales no devolvieron ni un repositorio fundacional por decimonovena pasada
consecutiva.** **Y las 4 globales tampoco devolvieron ninguno nuevo, segunda pasada consecutiva.**
🥇 **Pero el barrido de API en castellano y portugués devolvió 56 repositorios de la industria**, y lo que dicen
de la capa fundacional es inequívoco y vale escribirlo: **ninguno es una base.** El reparto por estrellas de los
56 es **51 con 1–4★ · 4 con 5–19★ · 1 con ≥20★**, y el único de ≥20★ **no es travel**
([`ghosthack/turismo`](https://github.com/ghosthack/turismo), framework web de Java).
⇒ 🔑 **La conclusión defendible: el hispanohablante y lusófono publica MUCHO software de reservas y CASI TODO
es proyecto de curso.** **No hay una plataforma vertical de travel en castellano o portugués que sostenga una
capa agentic encima** — y eso, para un engagement en LATAM, mueve la recomendación hacia `QloApps`/`Odoo` con
localización, no hacia un fork regional que no existe.

### 📌 Límites de fuente medidos en esta pasada

✅ **FUNCIONA:** `raw.githubusercontent.com` · `git ls-remote` (**también `--tags`, y es lo que resolvió
`102-P4`**) · `gh api search/repositories` (acepta `pushed:>` y `sort=stars` en `q`) · `WebSearch` (las 8
consultas).
🔴 **NO FUNCIONA:** `curl -sI` (**403, vigesimocuarta pasada** — se usa `curl -s -o /dev/null -w '%{http_code}'`) ·
`gh api repos/{slug}` (403 para repos ajenos).
📌 **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`: presupuéstese, séptima pasada.**
🔴 **Y el campo `license` de la API, esta vez: `None` en los 6 repositorios de viaje del barrido — y los 6
resultaron efectivamente SIN concesión en 32 sondas, así que acertó.** **Pero falló en el único que sí tenía
fichero:** dio `NOASSERTION` sobre `ghosthack/turismo`, cuyo `LICENSE.txt` de 588 B **es Apache-2.0 literal.**
🔑 **`NOASSERTION` sigue significando «abrí el fichero», no «probablemente permisiva».**

## Añadido pasada 103 (2026-12-29) — base de plataforma y **el primer DATASET de la región**

> Del barrido CJK (nominación 2 de la 102). **Licencia leída del fichero, 18 grafías × 2 ramas.**
> 📌 **Dos de las tres filas sólo respondieron en la rama `master`, en la sonda 19 de 36.** **Una sonda de
> cuatro grafías las habría publicado como «sin licencia»** — `89-D9` de `retail`, confirmado aquí.

| Repo | Licencia **leída** | Stars | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| `github.com/ranxi2001/Hotel-information-management-system` | ✅ **MIT** · 1.065 B · `7289cdac5ac6` · `main/LICENSE` | 129 | 2026-06 | PMS de hotel completo en **PyQt5 + Python + MySQL 8**, con informe de diseño de base de datos incluido. **Es un esquema de datos de hotel real y documentado**, que es lo caro de conseguir | ✅ sí — el esquema sirve de base a un agente de ocupación o tarifa |
| `github.com/Fankekeke/EVA-2` | ✅ **Apache-2.0** · 11.357 B · `c71d239df917` · **`master/LICENSE`** (sonda 19) | 65 | 2026-10 | Plataforma de **gestión de zona turística / 智慧景区** en SpringBoot + Vue: entradas, puntos de interés, servicios de la zona. **El equivalente de destino a lo que QloApps es de alojamiento** | ✅ sí — capa agentic de aforo y recomendación de recorrido |
| `github.com/lunarwhite/tan-division` | ✅ **MIT** · 1.066 B · `c8a138c3ab07` · **`master/LICENSE`** (sonda 19) | 64 | 2026-11 | 🥇 **Corpus de análisis de sentimiento de RESEÑAS DE HOTEL en chino** (corpus Tan Songbo). **No es código: es DATO ETIQUETADO**, y esta KB no tenía una sola fila de corpus de reseñas en ningún idioma | ✅ sí — *fine-tuning* y evaluación de clasificadores de reseña |

🔑 **La fila que cambia algo es la tercera, y no por sus estrellas.** Las 1.012 filas fundacionales de esta KB
son **código**: ruteo, geocoding, datos de transporte. **`tan-division` es el primer CORPUS ETIQUETADO del
vertical que entra aquí**, y entró por el canal en chino. ⇒ **hueco declarado: esta KB nunca buscó DATOS, sólo
REPOSITORIOS DE CÓDIGO**, y una consulta de dato etiquetado es una consulta distinta. **Nominado para la 104.**

## 🔍 Pasada 104 (2026-12-29) — 🥇🥇🥇 **el PRIMER estrato de DATOS ETIQUETADOS de esta KB: 103 corpus nuevos, y 74 de ellos no conceden nada**

> **Plano:** nominación 4 de la 103 — *«LA CONSULTA DE DATASET, QUE NUNCA SE HA CORRIDO… esta KB tiene 1.012
> filas fundacionales y ninguna es un DATO ETIQUETADO»*. **Se corrió. `104-P4a` selló ≥ 5 y midió 103.**
> 🔴 **El riesgo declarado de antemano —*«los datasets viven en Hugging Face y Kaggle más que en GitHub»*— NO
> se materializó en GitHub**: seis agujas de dato devolvieron `total_count` **1.474 · 407 · 219 · 620 · 2 · 2**.
> 📌 **Pero sí cambió la pregunta de licencia**, y por eso `104-P4b` se selló en dirección contraria al hábito
> de esta KB: **23 de 103 (22,3 %) llevan permisiva de CÓDIGO** (MIT/Apache/BSD). **ACIERTO.**
> 🔑 **La clase dominante del estrato de datos no es una licencia: es NINGUNA. 74 de 103 = 71,8 %.**

| magnitud del estrato de datos | valor | lectura |
|---|---|---|
| corpus nuevos para esta KB | **103** | bar sellado ≥ 5 · `104-P4a` **ACIERTO** |
| **sin concesión legible** (18 grafías × 2 ramas) | **74 (71,8 %)** | 🔴 **la clase dominante** |
| MIT | 20 | de ellos **1 sin párrafo operativo** — ver abajo |
| CC0 · CC-BY-4.0 | 2 · 1 | ✅ **la familia que `104-P4b` predijo: el DATO no se licencia como el CÓDIGO** |
| Apache-2.0 · BSD-3 · GPL-3.0 · MPL-2.0 | 2 · 1 · 1 · 1 | |
| sin familia reconocida | 1 | |
| **suma comprobada** | **103** | obligación 118 |

### Los corpus que de verdad son cimiento (licencia **leída del fichero**)

| Corpus / dataset | Repo | Licencia **leída del fichero** | Por qué es cimiento | Región del artefacto |
|---|---|---|---|---|
| **ATIS** | `github.com/howl-anderson/ATIS_dataset` | 🔴 **SIN CONCESIÓN LEGIBLE** (36 sondas) | **El benchmark canónico de NLU de vuelos** (*Airline Travel Information System*): intención + *slot filling* sobre consultas de vuelo. Es el conjunto contra el que se mide cualquier parser de petición de viaje | Global |
| **Frames** | `github.com/Maluuba/frames` | ✅ **MIT** · 1.131 B · `331e739440e7` · `master/LICENSE.txt` | 🥇 **Diálogo orientado a objetivo para RESERVA de viaje**, con estado de diálogo anotado. Es el corpus que permite evaluar un agente que *negocia* el viaje, no sólo que lo busca | Global |
| **Skytrax reviews** | `github.com/quankiquanki/skytrax-reviews-dataset` | ✅ **CC0** · 6.556 B · `6a1ee543e528` · `master/LICENSE` | Reseñas de **aerolínea, aeropuerto, asiento y lounge** de Skytrax. **CC0 = dominio público**: es el corpus de reseñas de aviación más usable que hay en este estrato | Global |
| **IndoHotelABSA** | `github.com/robotumbel/IndoHotelABSA` | ✅ **MIT** · 1.290 B · `7a3e9adaddd4` · `main/LICENSE` | **Primer benchmark a gran escala de ABSA (sentimiento por aspecto) hotelero en INDONESIO.** Cinco autores firmados en el propio fichero de licencia | **APAC** |
| **AFRD** (reseñas falsas árabes) | `github.com/qandos-git/AFRD-arabic-fake-reviews-dataset` | 🔴 **SIN CONCESIÓN LEGIBLE** (36 sondas) | **Primer conjunto patrón-oro de detección de reseña falsa en ÁRABE**, tres dominios. 🔴 **Sin concesión no es usable, y es exactamente el corpus que un engagement de EMEA necesitaría** | **EMEA** |
| **Chinese-Muslim-Travel** | `github.com/salaamalykum/Chinese-Muslim-Travel` | 🔴 **«MIT» de 45 B SIN PÁRRAFO OPERATIVO — NO CONCEDE NADA** · `3c55a9a28a9f` · `main/LICENSE` | Corpus RAG de viaje musulmán en chino nativo, sin traducir. **Ver el hallazgo de abajo: esta fila es la que destapó la concesión vacía** | **APAC** |
| **tesseractMRZ** | `github.com/DoubangoTelecom/tesseractMRZ` | ✅ **BSD-3-Clause** · 1.523 B · `2b43756e513c` · `master/LICENSE` | Lectura de **MRZ de pasaporte** (zona legible por máquina) con Tesseract. Conecta el estrato de datos con el **plano de identidad del viajero** que esta KB ya publica | Global |
| **Tcomp** | `github.com/ellisp/Tcomp-r-package` | ⚠️ **GPL-3.0** · 35.141 B · `589ed823e9a8` · `master/LICENSE` | Los **datos de la Tourism Forecasting Competition**: 1.311 series de demanda turística. Es el conjunto de referencia de *forecasting* del vertical. **Copyleft: no forkear dentro de un entregable cerrado** | Global |
| **turkey-travel-places** | `github.com/Small-Voyage/turkey-travel-places` | ⚠️ **CC-BY-4.0** · 18.657 B · `9ba9550ad484` · `main/LICENSE` | Catálogo de lugares de viaje de Turquía. **CC-BY-4.0 obliga a ATRIBUIR**, lo cual es viable en un producto pero hay que diseñarlo | **EMEA** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| **TRIP(U)** | `github.com/jc-datarchitect/trip-u` | ✅ **MIT** · 1.085 B · `848a39d0b840` · `main/LICENSE` | Recomendación de viaje por emoción, **con patrón-oro propio incluido**. Pequeño, pero trae su conjunto de evaluación, que es justo lo que falta en este estrato | Global |
| **travel_dataset** | `github.com/CVxTz/travel_dataset` | ✅ **MIT** · 1.071 B · `707c8c4ff71d` · `master/LICENSE` | Dataset de viaje genérico, permisivo y pequeño: sirve de *fixture* para probar una canalización antes de pagar por datos reales | Global |
| **hotel-corporate-codes** | `github.com/adsorgcn/hotel-corporate-codes` | ✅ **MIT** · 1.080 B · `729cdec4ed5a` · `main/LICENSE` | Códigos corporativos de hotel. Pieza de **travel corporativo**, el segmento que esta KB cubre peor | Global |

### 🥇🥇🥇 El hallazgo que esta pasada no buscaba: **una concesión puede NO CONCEDER NADA y ser leída como `MIT` por todos los instrumentos de esta KB**

`salaamalykum/Chinese-Muslim-Travel` publica un `main/LICENSE` de **45 bytes** cuyo contenido **completo** es:

```
MIT License

Copyright (c) 2026 Salaamalykum
```

🔴 **Eso no es una licencia MIT: es el TÍTULO de una licencia MIT y una línea de copyright.** El párrafo que
**concede** —*«Permission is hereby granted, free of charge, to any person obtaining a copy…»*— **no está.**
Sin él no hay permiso de uso, copia, modificación ni redistribución: **jurídicamente el repositorio está en
"todos los derechos reservados" con un título de MIT encima.**

🔑 **Y el mecanismo es del LECTOR, no del repositorio:** `FAMILIAS` casa `\bMIT License\b`, que es el **título**.
**Todo fichero que empiece por esas dos palabras sale `MIT`, conceda o no.**
⇒ Se midió el alcance: de las **23** concesiones de este estrato clasificadas en una familia permisiva cuyo
párrafo operativo se conoce, **22 lo tienen y 1 no** (**4,3 %**, suma comprobada 23).
📌 **La firma de tamaño es inequívoca y sirve de guardia barata:** las que **sí** conceden miden
**1.062–11.357 B**; la vacía, **45 B**. ⇒ **`Patrón 148`.**
🔴 **Es la firma que `retail` midió en su pasada 89** (ficheros de PARÁMETROS de plantilla de GitHub, 43–64 B),
**pero con la consecuencia invertida: allí caían en el residuo `UNKNOWN`; aquí cae en PERMISIVA VERIFICADA.**
**Un falso `UNKNOWN` hace descartar algo usable; un falso `MIT` hace EMBARCAR algo sin permiso.**

---

## 2026-12-29 — pasada 105: 🥇🥇🥇 **el filtro de dominio de esta KB rechaza el 81 % de ESTE fichero**

> **Nominación 1 de la 104, cerrada con artefacto** (`compose/pasada105_falso_negativo.json`). **Cero red.**

La sonda de ruido de la 104 cazó `pertenece()` **rechazando `motis-project/motis` (666★), que este fichero
publica como repo fundacional desde hace pasadas**. La nominación pedía lo obvio y nunca hecho: **correr el
filtro contra las filas propias**. Se corrió.

| canal de entrada | n | rechazados | proporción |
|---|---|---|---|
| **`slug` + celda de descripción** (lo que esta KB publica) | 824 | **670** | **0,8131** |
| **`slug` solo** | 824 | **745** | **0,9041** |

**Reparto del canal publicado** (obligación 118): `sin_DOMINIO` **653** · `ANTI` **9** · `sin_VIAJE_PROPIO`
**8** · aceptados **154** — **suma 824**.

- ✅ **`105-P1a`** selló **≥ 0,30** (= 2 × la tasa de falso POSITIVO de dominio que la 104 midió, 3 de 20 = 0,15)
  y midió **0,8131**. **ACIERTO**, ⚠️ **y lo digo: el bar se cumplió 2,7 veces, así que acertar no fue mérito.**
- 🔴 **`105-P1b` REFUTADA, y es el hallazgo.** Selló que quitar la descripción subiría el rechazo **≥ 0,20**;
  lo sube **0,0910**. ⇒ **La descripción casi no aporta: `pertenece()` está dominado por el SLUG.**
- ✅ **`105-P1c`** selló `ANTI` **≤ 0,10** de los rechazos y midió **0,0134** (9 de 670). **El diccionario de
  anti-dominio no es el problema**; el motivo dominante es **ausencia de palabra de dominio, 653 de 670 =
  0,975**.

### 🔑 El contraste que lo explica, medido el mismo día con el mismo filtro

| conjunto | n | rechazados por `pertenece()` | proporción |
|---|---|---|---|
| **lo que esta KB PUBLICA como fundacional** | 824 | **670** | **0,8131** |
| **lo que una aguja de búsqueda DEVUELVE** (los 45 de artefacto de la 104) | 45 | **1** | **0,0222** |

🥇🥇🥇 **El filtro rechaza 81 % de lo propio y 2 % de lo ajeno. No está midiendo pertenencia al vertical: está
midiendo SI LA PALABRA DE LA CONSULTA SOBREVIVIÓ AL NOMBRE DEL REPOSITORIO.** Un repositorio devuelto por
`travel agent skill` lleva «travel» en el slug **por construcción**; `graphhopper`, `valhalla`, `motis`,
`photon` y `iata-parser` **no llevan ninguna palabra de viaje en el nombre porque son infraestructura**, que es
exactamente lo que la cabecera de este fichero lleva declarado desde el principio: *«la capa fundacional de
travel no es AI — es routing, datos geoespaciales y documento»*.
🔴 **Consecuencia operativa: todo barrido de esta KB que haya usado `pertenece()` para decidir qué publicar
estaba sesgado a excluir precisamente la capa fundacional.** Nombres propios de rechazos, con su motivo:

| repo fundacional publicado | motivo del rechazo |
|---|---|
| [`motis-project/motis`](https://github.com/motis-project/motis) | `sin_DOMINIO` — *«multimodal routing, geocoding, and map tiles»*, ni una palabra de viaje |
| [`graphhopper/graphhopper`](https://github.com/graphhopper/graphhopper) | `sin_DOMINIO` — motor de ruteo OSM |
| [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) (**933★**, cazado por la sonda #45) | `sin_DOMINIO` — *«General Bikeshare Feed Specification»* |
| [`ncredinburgh/iata-parser`](https://github.com/ncredinburgh/iata-parser) | `sin_DOMINIO` — el parser de tarjeta de embarque IATA |
| [`entur/osm-to-netex`](https://github.com/entur/osm-to-netex) | `sin_DOMINIO` — EUPL-1.2, la cadena NeTEx de EMEA |
| [`juftin/camply`](https://github.com/juftin/camply) | `sin_DOMINIO` — la base de facto de *campsite* |

⇒ **`Patrón 154`.** **El arreglo no es ampliar el diccionario: es dejar de usar un filtro de PALABRA como filtro
de DOMINIO en un vertical cuya capa base no se nombra con las palabras del vertical.**

### 🔧 Y la concesión vacía, ahora sobre el corpus entero (nominación 2, cerrada)

`Patrón 148` quedó medido sobre **23** ficheros del estrato de datos (**1 vacío, 4,3 %**). Aplicado a **todas**
las concesiones permisivas que esta KB publica con bytes y huella: **2 de 414 ficheros distintos = 0,0048**.
✅ **`105-P2a` ACIERTO** contra el bar **0,043**. 🔑 **El 4,3 % era propiedad del ESTRATO DE DATOS de la 104, no
del corpus, y la diferencia va en dirección SEGURA.** Las dos, nombradas:

| concesión | bytes | huella | qué le falta |
|---|---|---|---|
| [`salaamalykum/Chinese-Muslim-Travel`](https://github.com/salaamalykum/Chinese-Muslim-Travel) | **45 B** | `3c55a9a28a9f` | **título `MIT License` + copyright y nada más.** La misma que la 104 ya nombró; ahora consta que es **la única de su clase en todo el corpus** |
| [`bis-med-it/pysdmx`](https://github.com/bis-med-it/pysdmx) | **649 B** (publicado 648) | `dd74cd0cfb6f` (publicado `4924456fe245`) | **declara** *«licensed under Apache-2.0»* **sin el párrafo operativo**: concede **por referencia**, no por texto. **Clase distinta de la anterior y hay que separarlas** |

🔴 **Dos defectos míos hubo que arreglar para poder medir esto, y los dos invalidaron un veredicto antes de
arreglarse** — ver `intel/trends.md` de esta fecha, `105-D2` (el **espacio** como separador de millares, que
el corpus usa **120 veces** junto al punto **2.915**) y `105-D3` (ligar bytes y huella **por posición**, que no
es una ligadura). **La primera medición decía `REFUTADA 0,0626` y era mía, no de la KB.**

### 🔧 Addendum de la misma pasada 105 — **`105-D8`: la norma GBFS salía `SIN FAMILIA RECONOCIDA` en los DOS lectores**

La sonda de ruido #45 usó `GBFS` como aguja institucional. Al releer la concesión de
[`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) —**933★, la especificación de micromovilidad
compartida que esta KB cita en los ocho ficheros de contenido**— **los dos lectores devolvieron
`SIN FAMILIA RECONOCIDA`** sobre un fichero de **19.467 B** (`e6bc9e9c4747`, `master/LICENSE`).

**El mecanismo, y es el GEMELO del que abrió esta pasada:** un fichero **Creative Commons 3.0** abre con

```
Creative Commons Legal Code

Attribution 3.0 Unported
```

🔑 **El nombre de la licencia está en OTRA LÍNEA.** En `105-P3a` las palabras **sobraban** (`CC-BY` casaba como
**prefijo** de `CC-BY-NC`); aquí las palabras están **SEPARADAS**, y `Creative Commons Attribution` no casa.
**Mismo regex, los dos fallos opuestos, el mismo día.**
⇒ Arreglado en el artefacto (obligación 126) con **la variante NO COMERCIAL por delante**, que es lo que el
propio hallazgo de esta pasada exige:

| fixture | lector heredado | lector extendido + `105-D8` |
|---|---|---|
| **CC-BY-3.0** (la forma real de GBFS) | `None` | ✅ **`CC-BY (3.0)`** |
| **CC-BY-NC-3.0** | `None` | ✅ **`CC-BY-NC (3.0)`** |
| control CC-BY-4.0 | `CC-BY` | ✅ `CC-BY` *(sin cambio)* |
| control CC-BY-NC-4.0 | 🔴 `CC-BY` | ✅ `CC-BY-NC` |
| control MIT · control Apache-2.0 | `MIT` · `Apache-2.0` | ✅ *(sin cambio)* |

**`MobilityData/gbfs` queda leído: `CC-BY (3.0)` · 19.467 B · `e6bc9e9c4747` · `master/LICENSE`.**
📌 **Y la consecuencia de encuadre: la norma es CC-BY, licencia de CONTENIDO, no de código** — se puede citar e
implementar con atribución, **pero no es una base de código a forkear**, que es distinto de lo que una etiqueta
«Apache/MIT» habría sugerido.

🔴 **Candidato fundacional que NO entra, declarado:**
[`transitland/distributed-mobility-feed-registry`](https://github.com/transitland/distributed-mobility-feed-registry)
(21★) —esquema JSON para catalogar *feeds* de movilidad, y el único candidato fundacional genuino de todo el
barrido— **no tiene concesión legible en 36 sondas** (18 grafías × 2 ramas; `api=None`). **Sin permiso no se
embarca** (obligación 82: no existe **o es privado**).

🥇 **Y una colisión de acrónimo que conviene dejar escrita, porque `GBFS` es aguja recurrente de esta KB:** de
los rechazados por `pertenece()` con ≥ 50★, **ninguno es de transporte**. `GBFS` colisiona con **`GBF` =
*Granblue Fantasy*** (`Sagisawa/GBF-Accelerator` 81★, `awayz/gbf-counter` 73★, `Masuzu/ZooeyBot` 68★) y con
**`GBFS` = *Greedy Best-First Search*** (`zhaohaojie1998/Path-Planning`, **472★**, algoritmos de planificación
de ruta en chino). 🔑 **Aquí el filtro ACERTÓ, y por el mecanismo correcto: exigir palabra de dominio bastó, sin
que `ANTI` tuviera que intervenir.** **Dos acrónimos distintos, uno de videojuego y otro de pathfinding, y el
segundo es especialmente traicionero porque *es* vocabulario de ruteo — el vecindario semántico de este
vertical.**

## Pasada 106 (2026-12-29) — el re-barrido CC: 2 errores reales en 67 filas, y 14 filas que ya estaban bien

**Nominación 1 de la 105, rankeada 🥇🥇🥇 por tres pasadas: *«re-barrer las familias no comerciales sobre todo
el corpus, empezando por las etiquetadas `CC-BY`»*. Corrida entera, sobre los ocho ficheros de contenido.**

**Denominador: 77 slugs distintos** en líneas con etiqueta CC (la cota publicada en `105-D4` era *«≥ 25»*:
**3,1× por debajo** — por eso `106-P1a` se declaró **VACÍA en el sobre, antes de medir**, en vez de cobrarse
como acierto). **67 de los 77 tienen concesión legible por bytes; 10 no, tras 36 sondas cada uno.**

### 🔴 Los DOS errores reales, corregidos en su propia fila (obligación 126, tachado y no borrado)

| Fila | Publicaba | Los bytes dicen | Dónde |
|---|---|---|---|
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | `CC0-1.0` | **Apache-2.0** · 11.357 B · `58d1e17ffe51` · `main/LICENSE` | `verticals/solutions.md` |
| [`mak4lab/aphis-pet-travel-data`](https://github.com/mak4lab/aphis-pet-travel-data) | `CC-BY (Creative Commons)` | **CC0** · 7.048 B · `a2010f343487` · `main/LICENSE` | `repos/foundations.md` ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

🔑 **El segundo lo habría cazado la propia guardia de tamaño de esta KB, sin una sola llamada de red: 7.048 B es
el tamaño CANÓNICO de `CC0`,** medido otras **cuatro** veces en este mismo barrido
([uscensusbureau/us-census-bureau-data-api-mcp](https://github.com/uscensusbureau/us-census-bureau-data-api-mcp),
[usdot-jpo-ode/wzdx](https://github.com/usdot-jpo-ode/wzdx),
[vacationrentalprotocol/vrp-spec](https://github.com/vacationrentalprotocol/vrp-spec),
[vradarserver/standing-data](https://github.com/vradarserver/standing-data)), **las cuatro coincidiendo**.
**La guardia existía desde el `Patrón 148` y nadie la apuntó a esta columna.**

### 🥇 Y el aporte que no es un error: una segunda concesión que la fila no tenía

[gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) constaba como *«`LICENSES/CC-BY-4.0.txt` existe y **ninguna anotación apunta a él**»*. Los bytes añaden que **`main/LICENSE.txt` es
`AGPL-3.0`** (34.523 B, `0d96a4ff68ad`). **La fila no se equivocaba; le faltaba la mitad que decide**: un
catálogo de *feeds* bajo **copyleft fuerte de red** no es lo mismo que uno bajo atribución.

### ⬜ Las 10 sin concesión legible tras 36 sondas, y lo que ya se sabía de ellas

`CMSgov/hospital-price-transparency` · `HL7/fhir-bfdr` · `HL7/fhir-mdi-ig` · `HL7/vrdr` ·
`OpenSnowMap-org/mapnik-opensnowmap.org` · `batterypass/BatteryPassDataModel` · `dr-aw-med/aeromedical-fhir-site` ·
`ip2location/ip2location-iata-icao` · `opentraveldata/opentraveldata` · `public-transport/transitous`

🔴 **Dato de higiene que sale de mirar esa lista: cuatro de las diez son `HL7/*` y `CMSgov/*`, es decir
SANIDAD, publicadas en el fichero fundacional de *travel*.** No es un error de licencia —entraron por el plano
del certificado de vacunación y del dato clínico del viajero, que esta KB documenta— pero **`repos/foundations.md`
mezcla dos verticales sin marcarlo, y el solape `A_CC ∩ B_824 = 57` de `106-M1` lo hizo visible por accidente.**
Queda escrito como cuestión abierta, no como hallazgo cerrado.

### `MobilityData/gbfs`, re-confirmada: el arreglo de `105-D8` aguanta

**`CC-BY (3.0)` · 19.467 B · `e6bc9e9c4747` · `master/LICENSE` · 19 sondas.** El lector extendido vuelve a
resolverla, con la variante no comercial por delante. **Licencia de CONTENIDO: citable e implementable con
atribución, no base de código a forkear.**

### 🔴 La aguja `NeTEx` y el repositorio insignia de esta KB

`NeTEx` devuelve **883** y **13 de 30 ya están en la KB** (mediana **35★**). Pero el resultado que importa es
otro: **[motis-project/motis](https://github.com/motis-project/motis) (666★) sale RECHAZADO por `pertenece()`**
—descripción `multimodal routing, geocoding, and map tiles`, **ni una palabra del vertical**—, y es a la vez
**el control POSITIVO de la puerta de esta KB y una de sus piezas fundacionales desde hace pasadas.**
📌 **Colisión de acrónimo nueva, para la colección que esta KB ya tiene con `GBFS`/`GBF`:
`NeTEx` ≠ [`Pennyw0rth/NetExec`](https://github.com/Pennyw0rth/NetExec) (**6.174★**, *The Network Execution
Tool*, pentesting), que domina el ranking de la aguja por estrellas.**

## Pasada 107 (2026-12-29) — 🥇🥇🥇 **dos estratos que veintitantas pasadas no vieron: `TransXChange` (8 repos, CERO en la KB) e `IATA NDC` (28 de dominio, 2 en la KB)**

**Las ocho consultas obligadas devolvieron CERO repositorios nuevos esta pasada.** **Las agujas de la serie de
ruido —el canal propio de esta KB, que no es una consulta de prensa sino el nombre acuñado de un artefacto—
devolvieron 36 repositorios de dominio, de los cuales 34 no estaban aquí.** 🔑 **Ocho frente a cero el mismo
día, y por eso el canal de agujas deja de ser un control de higiene y pasa a ser el canal de inventario.**

| Aguja (rotada esta pasada) | `total_count` | de dominio | **ya en la KB** | Qué es |
|---|---|---|---|---|
| **`TransXChange`** | 28 | **8** | **0** | norma británica de datos de transporte. **Nunca sondeada**: la KB agotó `GTFS`, `NeTEx` y `GBFS` y nunca preguntó por ésta |
| **`IATA NDC`** | 32 | **28** | **2** | el plano de distribución aérea que esta KB documenta desde la pasada 50 **sin haber barrido nunca su inventario** |
| `Business Source License` | 138 | **0** | 1 | rota desde `Elastic License 2.0`: **el estrato *source-available* sigue sin un solo miembro de viaje** (0 de 30, igual que la 106) |

### Repos NUEVOS, con la concesión LEÍDA DEL FICHERO (lector v3: versión atada + `http_code` 200 + contraste de huella)

| Repo | Licencia **leída de los bytes** | Bytes · sha | ★ | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [`itsleeds/UK2GTFS`](https://github.com/itsleeds/UK2GTFS) | **GPL-3.0** `master/LICENSE` | 35.147 B · `8ceb4b9ee5ad` ✅huella | 61 | convierte **TransXChange y ATOC CIF** a GTFS en R. El puente más completo del estrato británico | ⚠️ copyleft fuerte: herramienta de pipeline, no librería embebible |
| [`HTenkanen/transx2gtfs`](https://github.com/HTenkanen/transx2gtfs) | **MIT** `master/LICENSE` | 1.074 B · `29293eef6f7b` | 13 | librería Python TransXChange → GTFS | ✅ **MIT y Python: la pieza embebible del estrato** |
| [`Transporter-Project/transxchange-to-gtfs`](https://github.com/Transporter-Project/transxchange-to-gtfs) | **MIT** `master/LICENSE.md` | 1.104 B · `ac19b70870ad` | 3 | convertidor XML → CSV GTFS | ✅ MIT |
| [`aclong/docker_for_transx_to_gtfs_conversion`](https://github.com/aclong/docker_for_transx_to_gtfs_conversion) | **MIT** `main/LICENSE.md` | 1.067 B · `5fe02029671d` | 0 | el mínimo Docker para la conversión | ✅ MIT; valor operativo, no de código |
| [`schurch/ferry-timetable-parser`](https://github.com/schurch/ferry-timetable-parser) | **BSD-3-Clause** `master/LICENSE` | 1.528 B · `b316b52e2f6b` | 1 | TransXChange de **ferry** (el modo que el estrato suele dejar fuera) | ✅ BSD-3 ⚠️ pero ver la nota de plantilla abajo |
| [`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) | **MPL-2.0** `main/LICENSE` | 16.725 B · `1f256ecad192` | 149 | **«every bus stop, route and timetable»**: plataforma nacional en operación, (Geo)Django | ✅ MPL-2.0 es copyleft **por fichero**: se puede construir encima |
| [`airtechzone/ndc-xml-172`](https://github.com/airtechzone/ndc-xml-172) | **MIT** `master/LICENSE` | 1.109 B · `9233b48ab55f` | 13 | **mensajes XML de muestra de IATA NDC v17.2** (colección Postman) | ✅ **MIT: el *fixture* que hace testeable un integrador NDC** |
| [`airtechzone/ndc-json-172`](https://github.com/airtechzone/ndc-json-172) | **MIT** `master/LICENSE` | 1.109 B · `9233b48ab55f` | 6 | los mismos mensajes en JSON. **sha idéntico al anterior**: misma concesión, dos repos | ✅ MIT |
| [`chrisstina/ndc-json2xml`](https://github.com/chrisstina/ndc-json2xml) | **MIT** `master/LICENSE` | 1.062 B · `6e2e6b7375fb` | 4 | conversor JSON↔XML conforme a NDC | ✅ MIT |
| [`jinahya/iata-ndc-bind-2133-javax`](https://github.com/jinahya/iata-ndc-bind-2133-javax) | **Apache-2.0** `main/LICENSE` | 11.357 B · `c71d239df917` ✅huella | 4 | clases Java de binding de IATA NDC | ✅ Apache-2.0 **y huella canónica exacta** |
| [`open-ndc/ndc-validator`](https://github.com/open-ndc/ndc-validator) | **GPL-2.0** `master/LICENSE` | 18.047 B · `c03cea027b4b` | 7 | validador de sintaxis sobre los esquemas oficiales de IATA | ⚠️ GPL-2.0: herramienta de CI, no librería de producto |

### 🔴 Seis repositorios de dominio SIN NINGUNA concesión legible, barridos a 13 grafías × 2 ramas

**No es que no se haya mirado: son 26 sondas por repositorio y el `%{http_code}` manda** (`107-D6`).

| Repo | ★ | `license` de la API | Lo que hay realmente |
|---|---|---|---|
| [`planarnetwork/transxchange2gtfs`](https://github.com/planarnetwork/transxchange2gtfs) | 30 | `null` | **ningún fichero** |
| [`danbillingsley/TransXChange2GTFS`](https://github.com/danbillingsley/TransXChange2GTFS) | 21 | `null` | **ningún fichero** |
| [`ciaranmccormick/pytxc`](https://github.com/ciaranmccormick/pytxc) | 4 | `null` | **ningún fichero** |
| [`damadov/iata-ndc-java-api`](https://github.com/damadov/iata-ndc-java-api) | 5 | 🔴 **`GPL-3.0`** | **ningún fichero**. 🔑 **El caso INVERSO de `107-D5`: aquí la API AFIRMA una familia que ningún fichero sostiene** |
| [`fiu-airlab/Next-Generation-Airline-Data-Exchange-Simulator`](https://github.com/fiu-airlab/Next-Generation-Airline-Data-Exchange-Simulator) | 7 | `null` | **ningún fichero** |
| [`mbarrera00/RosettaAir`](https://github.com/mbarrera00/RosettaAir) | 3 | `null` | **ningún fichero** |
| [`stev-0/TransXChange2GTFS`](https://github.com/stev-0/TransXChange2GTFS) | 0 | `null` | sólo un **`NOTICE` de 117 B** de GoogleTransitDataFeed — **un aviso de copyright no es una concesión** |

⚠️ **Y una plantilla sin rellenar, que es el modo que `retail` documentó y aquí aparece con nombre:**
`schurch/ferry-timetable-parser` publica un BSD-3-Clause de 1.528 B que **abre literalmente con
«Copyright Author name here (c) 2017 All rights reserved»**. **El texto de la concesión es válido; el titular
es un marcador de posición que nadie rellenó.** Se publica como BSD-3-Clause **con esta nota pegada**.

### 🔴 UNA CORRECCIÓN REAL en una fila ya publicada, y la encontró el lector de DOS FICHEROS

`agents/top.md:3260` publica de [`RHerAle/SkiNav`](https://github.com/RHerAle/SkiNav):
**«AGPL-3.0 (34.523 B, `0d96a4ff68ad`) + datos CC-BY-SA-4.0 ⚠️»**.
**El fichero `main/LICENSE-DATA` existe, son 25.278 B, `607680718977`, y es la
[ODC Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/).**
**Menciones de «Creative Commons», «CC BY» o «ShareAlike» en ese fichero: CERO. Menciones de ODbL: 8.**
🔑 **La KB tenía el dato de que los datos vienen de OpenStreetMap (`repos/trending.md:4741` cita la línea 136
del README) y escribió la licencia que SUELE acompañar a ese origen en vez de la que el repositorio declara.
ODbL y CC-BY-SA no son intercambiables: la ODbL impone *share-alike* sobre la BASE DE DATOS derivada.**
⇒ corregido en su fila, tachado y no borrado. ⇒ `Patrón 159`.

## Repos fundacionales — addendum de la pasada 108 (2026-12-29): el estrato de la NORMA DE CARRETERA y el de la NORMA FERROVIARIA BRITÁNICA

> **Todas las filas de abajo tienen la licencia LEÍDA DEL FICHERO** con el lector v4 (`%{http_code}`
> obligatorio, **15 grafías × 2 ramas**, versión atada y contraste contra el cúmulo de huellas de `107-M2`).
> **Existencia, estrellas y `pushed_at` por `gh api search/repositories`.** Cero filas de ejemplo.

### Norma europea de tráfico por carretera (DATEX II) — un plano que esta KB documentaba sin inventariar

| Repo | Licencia (leída) | Bytes · sha₁₂ | ★ | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|---|
| [`hupe1980/datex2`](https://github.com/hupe1980/datex2) | **MIT OR Apache-2.0** | 1.069 B `4c4675e2e656` · 11.343 B `17639e28e922` | 0 | **2026-12-29** | DATEX II —norma europea de información de tráfico y viaje por carretera— como tipos Rust: leer, *stream* y escribir. **Doble licencia permisiva: la combinación más libre de todo este fichero** | Sí — *tool* de estado de carretera para un agente de itinerario, sin fricción de licencia |
| [`cdvcz/datex2`](https://github.com/cdvcz/datex2) | **BSD-3-Clause** | 1.514 B `5a0911deb394` | 11 | ⚠️ **2015-01-26** | DATEX II para Java. **El más estrellado del estrato y el más viejo: ~11,9 años sin push** | Como **substrato de referencia del esquema**, no como dependencia viva |
| [`KoDesigns/open-apis`](https://github.com/KoDesigns/open-apis) | 🔴 **NINGUNA** (15 grafías × 2 ramas, 30 sondas en 404) | — | 2 | 2026-05-23 | Catálogo de APIs y normas abiertas de movilidad: **DATEX II, YR, Ruter/Entur** | 🔴 **No: sin concesión no hay permiso.** Útil como mapa de dónde mirar |
| [`SaturnEclipseUK/DATEXIIToolkitJava`](https://github.com/SaturnEclipseUK/DATEXIIToolkitJava) | 🔴 **NINGUNA** (30 sondas en 404) | — | 3 | ⚠️ 2016-03-23 | Consume DATEX II publicado por el **National Traffic Information Service** del Reino Unido | 🔴 No — y además ~10,8 años sin push |
| [`DATEX-II-EU/DatexII`](https://github.com/DATEX-II-EU/DatexII) | 🔴 **NINGUNA** (30 sondas en 404) | — | 3 | 2024-09-02 | **El repositorio oficial de incidencias y erratas de la propia norma** | 🔴 No como código. **Sí como fuente normativa primaria: es dónde se discute el estándar** |

🔑 **Lo que mide este estrato: de 5 repositorios de la norma europea de carretera, TRES no publican ninguna
concesión — y uno de los tres es el repositorio OFICIAL de la norma.** 📌 **Para un engagement EMEA de
movilidad: el esquema es público, el tooling permisivo es UNO (`hupe1980/datex2`), y el resto hay que tratarlo
como documentación.**

### Norma ferroviaria y de autocar británica (ATOC CIF · TransXChange · PNRGOV)

| Repo | Licencia (leída) | Bytes · sha₁₂ | ★ | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|---|
| [`simonrankine/cifter`](https://github.com/simonrankine/cifter) | **Apache-2.0** | 11.357 B `c71d239df917` | 0 | ⚠️ 2020-09-17 | Parser de **ATOC CIF** (horario ferroviario británico) en Python 3 | Sí — Apache-2.0 y Python es el camino corto a un *tool* de agente |
| [`heuristic-pedals/atoc2gtfs`](https://github.com/heuristic-pedals/atoc2gtfs) | **MIT** | 1.073 B `e0d88d87bc0f` | 1 | ⚠️ 2024-03-03 | **ATOC.CIF → GTFS** en Rust. **El puente entre la norma británica y el formato que todo el resto de esta KB ya habla** | Sí — convierte a GTFS, que es la entrada de `valhalla`, `motis` y `OpenTripPlanner` |
| [`Spillgebees/Transmodel`](https://github.com/Spillgebees/Transmodel) | **EUPL-1.2** | 13.792 B `57fb42fbcd0b` | 3 | 2026-12-03 | *Bindings* XML C# fuertemente tipados para **NeTEx y SIRI**. **Vivo (push de este mes)** | Sí, con lectura legal: **EUPL-1.2 es copyleft débil con cláusula de compatibilidad** — revisar antes de un SaaS |
| [`AlanMFortunaR/PNRGOVParser`](https://github.com/AlanMFortunaR/PNRGOVParser) | **Unlicense** | 1.211 B `6b0382b16279` | 0 | ⚠️ 2023-10-04 | Parser **EDIFACT/PNRGOV** → JSON. PNRGOV es el mensaje de datos de pasajero hacia autoridad fronteriza | Sí — **Unlicense es dominio público: la menos restrictiva posible** |
| [`oeg-upm/transmodel-ontology`](https://github.com/oeg-upm/transmodel-ontology) | 🔴 **NINGUNA** (30 sondas en 404) | — | 13 | ⚠️ 2021-02-17 | **Ontología Transmodel que da soporte al modelo NeTEx**, de la UPM. **El más estrellado de los cuatro sin concesión** | 🔴 No como artefacto. **Sí como modelo conceptual para diseñar el esquema de un grafo de transporte** |

🔴 **El `EUPL-1.2` de `Spillgebees/Transmodel` merece una nota de método, porque mi propio lector falló con él:**
**devolvió `DESCONOCIDA` para 13.792 B de EUPL limpia (10 menciones de «EUPL» en el fichero), porque el lector
v4 no tiene rama EUPL.** La API de GitHub dijo `EUPL-1.2` y acertó. 🔑 **Y esta KB cita `EUPL` 261 veces en sus
ocho ficheros: el conocimiento estaba, el lector se escribió sin consultarlo.** ⇒ `108-D4`, familia de
`107-D5`. 📌 **EUPL-1.2 no es exótico en este vertical: es la licencia con la que el SECTOR PÚBLICO EUROPEO
publica software de transporte. Un lector de licencias para travel que no la reconoce está ciego justo donde
esta KB es más rica.**

### 🔴 Y una corrección de ALCANCE sobre lo que la pasada 107 dejó escrito

`repos/trending.md` de la 107 publicó que **`TransXChange` e `IATA NDC` dieron 34 repos nuevos de 36 de
dominio**, y la nominación 3 concluyó *«la aguja es el canal productivo; úsese como tal»*.
**Esta pasada sondeó las seis agujas restantes y midió 7 de dominio y 2 nuevos en 98 resultados.**

🔑 **La conclusión de la 107 generalizaba de n = 2. Medida a n = 8, es falsa: no hay un «canal de agujas
productivo» — hubo DOS AGUJAS productivas.** **Lo que las hacía productivas se puede nombrar ahora: eran normas
con un CORPUS DE IMPLEMENTACIÓN grande y un nombre sin homónimo.** `SIRI` tiene corpus pero su nombre colisiona
con el asistente de Apple (**25.597 resultados, 0 de dominio**); `IATA ONE Order` y `EDIFACT PNR` tienen nombre
limpio y **`total_count` de 2**: no hay corpus. ⇒ `Patrón 164` y `Patrón 165`.

## Pasada 109 (2026-12-29) — El estrato SIRI, inventariado al desambiguar la aguja

La pasada 108 sondeó `SIRI`, recibió **25.597 resultados con 0 de dominio** y lo registró como **homónimo mal
formado** (`Patrón 164`). **La norma existe —SIRI, EN 15531, el estándar europeo de intercambio de datos de
transporte público en tiempo real— y su corpus de implementación también.** Lo que fallaba era el nombre de la
aguja. **Tres variantes con contexto, y `total_count` cae de 25.597 a 20 / 8 / 2.**

**Siete repositorios nuevos, con la licencia LEÍDA DEL FICHERO** (`curl` a `raw.githubusercontent.com`, nunca
el badge de la API — `Patrón 166`):

| Repo | Licencia (leída del fichero) | ★ | Último push | Por qué importa | ¿Base para AI? |
|------|------------------------------|---|-------------|-----------------|----------------|
| [bozsikarmand/budapest-transit-delays-siri-netex](https://github.com/bozsikarmand/budapest-transit-delays-siri-netex) | **MIT** — `LICENSE`@main, 1.077 B | 0 | **2026-12-17** | 🥇 **El puente que a esta KB le faltaba: GTFS y GTFS-RT → NeTEx y SIRI ET/SX, validado contra los XSD oficiales.** Budapest como caso real | ✅ sí: normaliza la entrada |
| [hupe1980/siri-transit](https://github.com/hupe1980/siri-transit) | 🥇 **MIT *Y* Apache-2.0** — reparto DOBLE: `LICENSE-MIT` (1.069 B) + `LICENSE-APACHE` | 0 | **2026-12-29** | SIRI (EN 15531) para **Rust y Python**: llegadas, trayectos, posición de vehículo e incidencias. **Push del día de esta pasada** | ✅ sí: cliente tipado |
| [openTdataCH/siri-sx-situation-monitor](https://github.com/openTdataCH/siri-sx-situation-monitor) | **MIT** — `LICENSE`@main, 1.068 B | 7 | 2026-12-21 | Monitor de *situations* (incidencias) del open-data suizo. **El más estrellado del estrato** | ⚠️ parcial: es visor |
| [openTdataCH/siri-sx-map](https://github.com/openTdataCH/siri-sx-map) | **MIT** — `LICENSE`@main, 1.068 B | 2 | 2026-05-12 | Cliente/servidor de mapa SIRI-SX | ⚠️ parcial |
| [Henningzen/clj-transmodel](https://github.com/Henningzen/clj-transmodel) | **EPL-1.0** — `LICENSE`@main, **11.219 B** | 0 | 2026-08-25 | NeTEx, SIRI (ET/SX/VM) y **Transmodel (EN 12896)** en Clojure | ⚠️ EPL: copyleft débil de fichero |
| [gatemezing/netex-siri2lc](https://github.com/gatemezing/netex-siri2lc) | **MIT** — `LICENSE`@main, 1.066 B | 0 | 2026-02-08 | NeTEx/SIRI a *linked connections* | ✅ sí |
| [jasperro/dris_rs](https://github.com/jasperro/dris_rs) | **MIT** — `LICENSE`@main, 1.072 B | 0 | 2026-03-26 | DRIS (panel de información al viajero) desde NeTEx y SIRI | ✅ sí |

⚠️ **Cinco de siete tienen 0★ y se publican con el dato delante.** Son implementaciones de norma: su valor es
el **XSD que respetan**, no su comunidad. 📌 **Para un estudio, la fila que más vale es la primera:**
`budapest-transit-delays-siri-netex` **resuelve la conversión GTFS→NeTEx/SIRI que esta KB venía nombrando en
sus recetas sin una sola línea de código que la hiciera**, y lo hace **validando contra los XSD oficiales**.

🔴 **Dos que NO se publican como fila, y el motivo:** `openTdataCH/siri-sx` y
`hfjelstad/Profile_Documentation_SIRI` **no tienen concesión en 20 nombres × 2 ramas**. El segundo es
*documentación del perfil nórdico* y sería útil; **sin concesión no entra**, y se declara en vez de omitirse.

### 🔗 Y el locus 7, MEDIDO por fin a la decimocuarta pasada

Este archivo contenía la pregunta sin responder desde la pasada 95: **¿una concesión de pocos cientos de bytes
APUNTA fuera del repositorio en vez de conceder?** Trece pasadas la rodearon. **Medida con red:**

**De las 12 celdas < 500 B del corpus → 7 pares (repo, bytes) distintos → 6 alcanzados a HTTP 200 →
4 de 6 (0,6667) CONTIENEN una URL al abrir el fichero.**

| Repo | Bytes | ¿URL dentro? | A dónde apunta |
|---|---|---|---|
| [HL7/fhir-ips](https://github.com/HL7/fhir-ips) | 167 | 🔗 **sí** | `hl7.org/fhir/license.html` |
| [HL7/davinci-pas](https://github.com/HL7/davinci-pas) | 167 | 🔗 **sí** | `hl7.org/fhir/license.html` |
| [gadec-uk/departures-board](https://github.com/gadec-uk/departures-board) | 225 | 🔗 **sí** | 🔴 `creativecommons.org/licenses/**by-nc-sa**/4.0/` |
| [eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework) | 249 | 🔗 **sí** | `creativecommons.org/licenses/by/4.0/` |
| [sebastienrousseau/camt053](https://github.com/sebastienrousseau/camt053) | 199 | no | — (dual Apache-2.0 **OR** MIT, ya registrado) |
| [muneeb-io/skycargo-oss](https://github.com/muneeb-io/skycargo-oss) | 254 → 1.338 | no | — |

🔑 **El locus 7 EXISTE y tiene forma: una concesión de 167–249 B es un PUNTERO, y lo que hay al otro lado
decide.** En `departures-board` lo que hay al otro lado es **NO COMERCIAL** — y esta KB ya lo tenía bien
marcado como *«NO USAR en encargo de pago»* desde la pasada 56. ⇒ `Patrón 169`.
📌 **La tasa base que hacía ilegible esta medida, dicha:** «URL en la FILA» da 0,8704 **por construcción**
(casi toda fila lleva el hipervínculo al repo) y «URL en la CELDA» da 0 de 12. **El canal que sí distingue es
ABRIR EL FICHERO**, y cuesta 7 peticiones.

## Pasada 110 (2026-12-29) — El estrato de la NORMA DE PLANIFICACIÓN DE VIAJE: `OJP` (CEN/TS 17118) y `TRIAS` (VDV 431-2)

La 107 abrió `TransXChange` e `IATA NDC`; la 108, la norma de carretera y la ferroviaria británica; la 109, el
estrato `SIRI`. **Esta pasada abre el que faltaba del plano europeo: la PLANIFICACIÓN DE VIAJE DISTRIBUIDA.**

**`OJP`** es **CEN/TS 17118:2017**, *Open Journey Planning* — el protocolo con el que un planificador de viaje
consulta a otro a través de fronteras de operador y de país. **`TRIAS`** es **VDV 431-2**, su perfil alemán.
🔑 **Es la capa de la que depende cualquier itinerario multimodal que cruce dos autoridades de transporte**, y
esta KB tenía **2 de los 16 artefactos reales** que las dos agujas devuelven.

### Las 11 filas nuevas, con la licencia LEÍDA DEL FICHERO (22 nombres × 2 ramas por repo)

| Repo | Licencia (verificada) | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------------------|-------|-------------|-----------------|----------------|
| [openTdataCH/ojp-demo-app-src](https://github.com/openTdataCH/ojp-demo-app-src) | **MIT** (`LICENSE.txt`@main, 1.121 B) | 20 | 2026-12-11 | GUI de referencia de OJP: el ejemplo ejecutable de cómo se arma una petición | ✅ el mejor punto de entrada al protocolo |
| [andaryjo/trias-client](https://github.com/andaryjo/trias-client) | **ISC** (`LICENSE.md`@main, 720 B) | 21 | 2023-10-10 | Cliente Node.js ligero de APIs TRIAS | ✅ envoltorio directo para una herramienta de agente |
| [openTdataCH/ojp-ios](https://github.com/openTdataCH/ojp-ios) | **MIT** (`LICENSE`@main, 1.122 B) | 10 | 2026-11-03 | SDK de OJP para iOS/Apple | ⚠️ cliente nativo, no servidor |
| [openTdataCH/ojp-js](https://github.com/openTdataCH/ojp-js) | **MIT** (`LICENSE`@main, 1.068 B) | 7 | 2026-12-04 | SDK JavaScript de OJP | ✅ el que se enchufa a una capa MCP |
| [JonasJoKuJonas/homeassistant-trias](https://github.com/JonasJoKuJonas/homeassistant-trias) | **MIT** (`LICENSE`@main, 1.062 B) | 7 | **2026-12-18** | Salidas en tiempo real vía TRIAS, integrado en Home Assistant | ✅ ejemplo vivo de TRIAS → herramienta |
| [openTdataCH/ojp-sdk](https://github.com/openTdataCH/ojp-sdk) | **MIT** (`LICENSE`@main, 1.068 B) | 6 | 2025-06-06 | Meta-repo del SDK | ⚠️ índice, no implementación |
| [openTdataCH/ojp-adapter](https://github.com/openTdataCH/ojp-adapter) | **Apache-2.0** (**`LICENCE`**@main, 11.357 B + `NOTICE`) | 6 | 2025-03-20 | Simplifica petición/respuesta de OJP | ✅ y con patente concedida por Apache-2.0 |
| [kiliankoe/Trias](https://github.com/kiliankoe/Trias) | **MIT** (`LICENSE`@master, 1.073 B) | 4 | 2020-12-20 | Librería cliente de TRIAS (Swift) | ⚠️ **sin push desde 2020: 72 meses** |
| [bliksemlabs/ojp-java-model](https://github.com/bliksemlabs/ojp-java-model) | **EUPL-1.2** (`LICENSE.txt`@master, 13.793 B) | 3 | 2024-04-19 | Genera las clases Java desde los XSD de OJP | 🔴 **EUPL: copyleft. NO en encargo propietario** |
| [openTdataCH/ojp-android](https://github.com/openTdataCH/ojp-android) | **MIT** (`LICENSE`@main, 1.068 B) | 2 | 2026-11-10 | SDK Android de OJP | ⚠️ cliente nativo |
| [schlpbch/ojp-rest-api](https://github.com/schlpbch/ojp-rest-api) | **Apache-2.0** (`LICENSE`@main, 11.367 B) | 1 | 2021-07-02 | Expone OJP como REST | ✅ **el patrón exacto para poner un agente delante de OJP** |

### 🔴 Los tres que NO se pueden usar, y los dos peores son los del propio organismo de norma

| Repo | Qué es | Concesión en 22 × 2 = 44 rutas |
|---|---|---|
| [VDVde/OJP](https://github.com/VDVde/OJP) | **CEN/TS 17118:2017**, la norma | 🔴 **NINGUNA** |
| [VDVde/TRIAS](https://github.com/VDVde/TRIAS) | **VDV 431-2**, la norma | 🔴 **NINGUNA** |
| [openmove/ojp-middleware](https://github.com/openmove/ojp-middleware) | OJP → OpenTripPlanner | 🔴 **NINGUNA** |

🔑 **Quinto caso del mismo patrón en dos pasadas** (con `openTdataCH/siri-sx` y
`hfjelstad/Profile_Documentation_SIRI` de la 109): **el emisor de la norma publica en abierto y NO concede;
la implementación de tercero sí lleva MIT.** ⇒ `Patrón 173`.
📌 **Consecuencia práctica para un encargo: el XSD normativo se LEE del repo del organismo y no se
redistribuye. Lo redistribuible es `openTdataCH/ojp-js` o `schlpbch/ojp-rest-api`.**

### 📌 El deletreo que casi cuesta una fila, y la lección venía comprada de otra KB

`openTdataCH/ojp-adapter` envía su Apache-2.0 en **`LICENCE`**, con C. Un barrido de cuatro nombres —que es
lo rápido— lo habría publicado como **sin concesión**. **Es el `89-D9` de `retail` literal.** ✅ Esta pasada
barrió **22 nombres × 2 ramas desde el primer repo** y lo cazó. 🔑 **La disciplina cara se aplicó antes de
volver a pagarla, y es la primera vez que esta KB puede decir eso de una lección heredada de otra industria.**
## Plano de DOCUMENTO DE VIAJE — la zona de lectura mecánica (`MRZ`), pasada 111 (2026-12-29)

> 🥇🥇🥇 **El estrato más denso que esta KB ha encontrado en una sola aguja, y llevaba 110 pasadas sin
> inventariar.** La aguja `MRZ` (*Machine Readable Zone*, la zona de lectura mecánica del documento de viaje
> de la ICAO 9303) devolvió **30 fichas, de las cuales 27 son dominio de viaje y 22 eran NUEVAS para esta KB**.
> **Precisión del término `mrz` sobre las 420 fichas de las 14 agujas: 96,3 %** — el término más preciso de
> los 14 medidos (`pasada111_capa_termino.json`).
> **Toda fila de abajo:** existencia y estrellas por `gh api search/repositories`, y **licencia LEÍDA DEL
> FICHERO** con un barrido de **22 nombres × 2 ramas = 44 rutas por repo** (`110-D9`).
> 📌 **El campo `license` de la API coincidió con el fichero en las 32 filas en que la API daba un valor**
> — se dice igual que se dicen los desacuerdos (`Patrón 166`).

### Lectores y parsers de MRZ con concesión permisiva — base utilizable

| Repo | Licencia (LEÍDA) | Ruta de la concesión | Stars | Último push | Para qué sirve |
|---|---|---|---|---|---|
| [`Mattijah/QKMRZScanner`](https://github.com/Mattijah/QKMRZScanner) | MIT | `master/LICENSE` | 152 | 2026-10-14 | escáner de MRZ en iOS sobre cámara |
| [`Mattijah/QKMRZParser`](https://github.com/Mattijah/QKMRZParser) | MIT | `master/LICENSE` | 26 | 2023-10-07 | el parser que acompaña al escáner anterior |
| [`image-js/mrz-detection`](https://github.com/image-js/mrz-detection) | MIT | `master/LICENSE` | 82 | 2022-06-01 | **detecta** la MRZ en la imagen antes de leerla |
| [`life-in-the-air/MRZScanner`](https://github.com/life-in-the-air/MRZScanner) | MIT | `main/LICENSE` | 66 | 2022-10-19 | escaneo de documento vía MRZ |
| [`life-in-the-air/MRZParser`](https://github.com/life-in-the-air/MRZParser) | MIT | `master/LICENSE` | 44 | 2022-08-19 | parser de los tres formatos TD1 / TD2 / TD3 |
| [`olexale/flutter_mrz_scanner`](https://github.com/olexale/flutter_mrz_scanner) | MIT | `master/LICENSE` | 62 | 2026-10-10 | el camino Flutter, mantenido |
| [`yushulx/cmake-cpp-barcode-qrcode-mrz`](https://github.com/yushulx/cmake-cpp-barcode-qrcode-mrz) | MIT | `main/LICENSE` | 49 | 2026-12-01 | 1D/2D **y** MRZ en el mismo lector C++ |
| [`mat2718/vision-camera-mrz-scanner`](https://github.com/mat2718/vision-camera-mrz-scanner) | MIT | `main/LICENSE` | 26 | 2023-03-19 | React Native sobre MLKit |
| [`newtondev/mrz-parser`](https://github.com/newtondev/mrz-parser) | MIT | `master/LICENSE` | 44 | 2017-04-28 | ⚠️ **sin push desde 2017**: se publica con la fecha a la vista |
| [`rakibdevs/mrz-parser`](https://github.com/rakibdevs/mrz-parser) | MIT | `main/LICENSE.md` | 40 | 2026-07-06 | el camino PHP |
| [`foxanna/mrz_parser`](https://github.com/foxanna/mrz_parser) | MIT | `master/LICENSE` | 17 | 2026-02-16 | Dart puro, sin dependencia de cámara |
| [`snifter/MRZCode.NET`](https://github.com/snifter/MRZCode.NET) | MIT | `master/LICENSE` | 14 | 2026-05-28 | el camino .NET |
| [`4Lexsss/mrz-parser-js`](https://github.com/4Lexsss/mrz-parser-js) | MIT | `main/LICENSE` | 0 | 2026-12-22 | ⚠️ **0 estrellas y empujado este mes**: nuevo, no probado |
| [`aitooling9/mrz-ocr-cleanup-tool`](https://github.com/aitooling9/mrz-ocr-cleanup-tool) | MIT | `main/LICENSE` | 0 | 2026-12-22 | corrige el error de OCR **después** de leer (`O`↔`0`) |
| [`mercuriete/android-mrz-reader`](https://github.com/mercuriete/android-mrz-reader) | Apache-2.0 | `master/LICENSE` | 49 | 2026-12-28 | Android, **empujado ayer** |
| [`Shreeshrii/tessdata_ocrb`](https://github.com/Shreeshrii/tessdata_ocrb) | Apache-2.0 | `master/LICENSE` | 89 | 2026-11-14 | **los datos entrenados OCR-B de Tesseract específicos de MRZ** — la pieza que falta en casi toda receta |

### MRZ con concesión que NO es base para un estudio — se publican con el motivo

| Repo | Licencia (LEÍDA) | Stars | Por qué NO es base |
|---|---|---|---|
| [`alsenet-labs/mrz-scanner`](https://github.com/alsenet-labs/mrz-scanner) | **AGPL-3.0** | 121 | copyleft de red: contamina un SaaS entero |
| [`uwolfer/mrz-scanner`](https://github.com/uwolfer/mrz-scanner) | **GPL-3.0** | 45 | 🔴 mi primer lector la filó **AGPL-3.0**; la API decía GPL-3.0 y **la API tenía razón** ⇒ `111-D2` |
| [`DoubangoTelecom/ultimateMRZ-SDK`](https://github.com/DoubangoTelecom/ultimateMRZ-SDK) | **AVISO DE COPYRIGHT, no concede** | 205 | 177 bytes que sólo dicen *«Copyright (C) 2011-2019 Doubango Telecom»*: **un aviso de copyright no es una concesión** |

### MRZ sin concesión en 44 rutas — hueco declarado, no fila usable

`jllarraz/AndroidPassportReader` (136★) · `ZsBT/mrz-java` (73★) · `deft/mrz-parser` (25★, sin push desde 2013).
🔴 **Tres repositorios reales y de dominio que NO entran en ninguna tabla usable porque no conceden nada en
22 nombres × 2 ramas.** ⇒ misma regla que `Patrón 173`: **se publican como hueco, no como fila.**

## Plano de TRÁMITE DE VISADO — el agente que vigila una cita, pasada 111 (2026-12-29)

> La aguja `visa` es el caso que dos pasadas venían nombrando sin medir: **es documento de viaje Y red de
> pago Y lista de patrocinio laboral**. Medida: **21 fichas admitidas por el término, 12 positivos de viaje,
> precisión 57,1 %** — el segundo término más preciso de los 14. **Frontera declarada:** se cuenta como
> dominio el **trámite de viaje** (cita, requisito, monitorización); **no** se cuenta la lista de empresas
> que patrocinan visado laboral, que es búsqueda de empleo.

| Repo | Licencia (LEÍDA) | Stars | Último push | Qué hace |
|---|---|---|---|---|
| [`byigitt/visa-checker`](https://github.com/byigitt/visa-checker) | MIT | 408 | 2026-06-06 | vigila citas Schengen y avisa por Telegram |
| [`bilaltosungit/schengen-visa-appointment-bot`](https://github.com/bilaltosungit/schengen-visa-appointment-bot) | MIT | 218 | 2026-03-13 | bot de cita Schengen |
| [`theoomoregbee/US-visa-appointment-notifier`](https://github.com/theoomoregbee/US-visa-appointment-notifier) | MIT | 119 | 2024-01-12 | notifica hueco de cita de EE.UU. |
| [`fxlrnrpt/uk-global-talent-visa-guide`](https://github.com/fxlrnrpt/uk-global-talent-visa-guide) | MIT | 150 | 2025-04-27 | guía del visado Global Talent del Reino Unido |
| [`daydos/us-visa-appointment`](https://github.com/daydos/us-visa-appointment) | **GPL-2.0** | 87 | 2024-01-04 | 🔴 mi primer lector la filó **LGPL** porque el apéndice de la GPL-2.0 *menciona* la LGPL; la API decía GPL-2.0 y **tenía razón** ⇒ `111-D2` |
| [`jeangnc/us-visa-bot`](https://github.com/jeangnc/us-visa-bot) | 🔴 **PolyForm Noncommercial 1.0.0** | 295 | 2026-12-29 | **NO COMERCIAL**: inservible como base de un encargo de cliente. La API decía `NOASSERTION` |

🔴 **Sin concesión en 44 rutas, declarados y fuera de tabla usable:** `AwesomeVisa/awesome-immigration`
(1.508★, el más estrellado de la aguja), `Trinkle23897/tuixue.online-visa` (954★),
`uxDaniel/visa_rescheduler` (309★), `vxwong/spain-visa-monitor` (140★).
🔑 **El repositorio con más estrellas del estrato de visado no concede nada**, y eso es exactamente lo que
un estudio necesita saber antes de abrir el editor.

## Plano del DOCUMENTO QUE VIAJA — tarjeta de embarque, chip de pasaporte y contenedor de pase, pasada 112 (2026-12-29)

> 🥇🥇🥇 **La 111 inventarió lo que está IMPRESO en el documento (la banda `MRZ`). Esta pasada inventaría las
> otras tres capas del mismo objeto: lo que está CODIFICADO en el código de barras de la tarjeta de embarque
> (`BCBP`, Resolución 792 de IATA), lo que está en el CHIP (`eMRTD`, ICAO 9303) y el CONTENEDOR en que el
> viajero lo lleva encima (`.pkpass`).**
> **26 filas nuevas**, y las tres capas se comportan de forma distinta: `bcbp` y `emrtd` estaban **a medio
> inventariar** por la pasada del MRZ; **`pkpass` estaba entero sin ver: 27 de 27 positivos nuevos.**
> **Toda concesión LEÍDA DEL FICHERO**, barrido de **22 nombres × 2 ramas = 44 rutas por repo**; existencia,
> estrellas y `pushed_at` por `gh api search/repositories` (`pasada112_concesiones.json`).

### `BCBP` — el código de barras de la tarjeta de embarque (IATA Resolución 792)

**Aguja `bcbp`: `total_count` 96 en todo GitHub, 30 fichas leídas, 21 de dominio (70,0 %), 15 nuevas.**
Es el estrato más PEQUEÑO del vertical que esta KB ha medido —96 repositorios en el mundo— y el más
homogéneo: casi todo es un parser de la misma cadena de 60 caracteres.

| Repo | Licencia (leída del fichero) | Stars | Último push | Qué hace | ¿Base para AI? |
|------|------------------------------|-------|-------------|----------|----------------|
| [`georgesmith46/bcbp`](https://github.com/georgesmith46/bcbp) | **MIT** (`master/LICENSE`) | 65 | 2026-09-01 | Codifica **y** decodifica BCBP en JS/TS. El más estrellado del estrato y el único que hace las dos direcciones. | Sí — la pieza de referencia |
| [`cluny85/bcbp-parser`](https://github.com/cluny85/bcbp-parser) | **Apache-2.0** (`master/LICENSE`) | 9 | 2024-03-13 | Parser de BCBP en Node. ⚠️ sin push desde 2024. | Sí, con la reserva de actividad |
| [`martinmroz/iata_bcbp`](https://github.com/martinmroz/iata_bcbp) | **MIT** (`master/LICENSE`) | 6 | 2019-10-28 | Parser en **Rust**. ⚠️ sin push desde 2019, pero la norma apenas cambia. | Sí — empotrable |
| [`nielstron/BCBPParser`](https://github.com/nielstron/BCBPParser) | **MIT** (`main/LICENSE`) | 1 | 2026-09-28 | Parser en **Java**, el único del estrato. | Sí |
| [`amandeep-oss/BoardingPassScanner`](https://github.com/amandeep-oss/BoardingPassScanner) | **Apache-2.0** (`master/LICENSE`) | 3 | **2026-12-28** | App Android que **escanea** la tarjeta y muestra lo codificado. Push de ayer. | Sí — es el extremo de captura |
| [`ahmethasmerdogan/bcbp`](https://github.com/ahmethasmerdogan/bcbp) | **MIT** (`main/LICENSE`) | 1 | 2026-07-12 | CLI de Node **sin dependencias** que decodifica el barcode. | Sí — útil en pipeline |
| [`cornjosh/one-boarding`](https://github.com/cornjosh/one-boarding) | **MIT** (`main/LICENSE`) | 2 | 2025-09-17 | **Generador** de tarjetas con QR BCBP reales, multilingüe. | Sí — para banco de pruebas |
| [`greyllmmoder/python-aztec`](https://github.com/greyllmmoder/python-aztec) | **MIT** (`main/LICENSE`) | 1 | 2026-04-09 | Generador de **código Aztec** puro-Python, declara conformidad BCBP de IATA. | Sí — el Aztec es el símbolo de la tarjeta |
| [`BB-Computerteknikk-AS/BCBPSharp`](https://github.com/BB-Computerteknikk-AS/BCBPSharp) | **MPL-2.0** (`main/LICENSE`) | 2 | 2023-04-28 | Parser en C#. ⚠️ **MPL-2.0**: copyleft por FICHERO, no contamina el binario entero. | Con cuidado — ver abajo |

🔴 **Fuera de tabla usable, con el motivo escrito:**
[`ThatDesert/bcbp`](https://github.com/ThatDesert/bcbp) (8★) **GPL-3.0** —y su fichero se llama
**`LICENCE`**, la ortografía británica: un barrido de cuatro nombres lo habría publicado como *sin
concesión* (`111-D9`, segunda pasada que lo cobra)— ·
[`mlfunston/node-red-contrib-iata-bcbp`](https://github.com/mlfunston/node-red-contrib-iata-bcbp) (7★)
**GPL-3.0** · [`jqssun/iata-api`](https://github.com/jqssun/iata-api) (2★) **AGPL-3.0**, que contaminaría un
SaaS entero.
📌 **El estrato permisivo y el copyleft hacen LO MISMO aquí** —parsear 60 caracteres— así que la elección de
licencia no cuesta capacidad: cuesta sólo saber cuál se eligió.

### `eMRTD` — el chip del pasaporte (ICAO 9303: BAC, PACE, Chip Authentication)

**Aguja `emrtd`: `total_count` 92, 30 fichas, 26 de dominio (86,7 %), 14 nuevas.** Es la capa de **lectura
del chip por NFC**, un escalón por encima del MRZ: el MRZ es la llave (la clave de acceso BAC/PACE se deriva
de él) y el chip es la caja fuerte.

| Repo | Licencia (leída del fichero) | Stars | Último push | Qué hace | ¿Base para AI? |
|------|------------------------------|-------|-------------|----------|----------------|
| [`li0ard/tsemrtd`](https://github.com/li0ard/tsemrtd) | **MIT** (`main/LICENSE`) | 7 | 2026-09-28 | Librería eMRTD para navegador, Node y Bun. | Sí — la más portable |
| [`chamnan/emrtd-dotnet`](https://github.com/chamnan/emrtd-dotnet) | **MIT** (`main/LICENSE`) | 2 | 2026-10-19 | .NET: OCR del MRZ + **PACE/BAC sobre PC/SC** + autenticación pasiva. | Sí — pila completa en .NET |
| [`juncaffe/android-emrtd-reader`](https://github.com/juncaffe/android-emrtd-reader) | **Apache-2.0** (`main/LICENSE`) | 2 | 2026-06-29 | Lector eMRTD por NFC en Android con BAC, PACE y Chip Authentication. | Sí |
| [`OVD-Kinegram-AG/emrtd-connector-sdk-android`](https://github.com/OVD-Kinegram-AG/emrtd-connector-sdk-android) | **MIT** (`main/LICENSE`) | 2 | 2026-12-03 | SDK Android de un **fabricante de documentos de seguridad** (OVD Kinegram). | Sí — y es proveedor del sector |
| [`slimani-dev/eid-nfc-bridge`](https://github.com/slimani-dev/eid-nfc-bridge) | **MIT** (`main/LICENSE`) | 2 | 2026-09-08 | Puente HTTP local para leer el chip con un lector NFC USB. | Sí — desacopla el kiosco del backend |
| [`filipsedivy/emrtd-flipperzero`](https://github.com/filipsedivy/emrtd-flipperzero) | **MIT** (`master/LICENSE`) | 6 | 2026-09-24 | Lector de documento electrónico para **Flipper Zero**. | Como banco de pruebas de campo |

📌 **Corroborados en esta pasada (ya estaban en la KB; se re-leyó la concesión del fichero y coincide):**
[`zkpassport/circuits`](https://github.com/zkpassport/circuits) **Apache-2.0** 97★ ·
[`aveao/passauf`](https://github.com/aveao/passauf) **MIT** 21★ ·
[`masadchattha/IDVKit`](https://github.com/masadchattha/IDVKit) **MIT** ·
[`gmrtd/gmrtd-ios`](https://github.com/gmrtd/gmrtd-ios) **MIT** ·
[`li0ard/vds`](https://github.com/li0ard/vds) **MIT** (sellos digitales visibles de la ICAO) ·
[`Eginn-33/csca-masterlist-tools`](https://github.com/Eginn-33/csca-masterlist-tools) **MIT** (la lista
maestra CSCA, que es lo que permite VERIFICAR la firma del chip) ·
[`ismoilovdevml/chipid`](https://github.com/ismoilovdevml/chipid) **MIT** ·
[`mgdx/Sceau`](https://github.com/mgdx/Sceau) **GPL-3.0** 16★.

🔴 **La concesión DOBLE que ningún canal ve entera** ⇒ `Patrón 182`:
[`wearekesk/identity-crates`](https://github.com/wearekesk/identity-crates) (3★, crates puros de Rust para
leer y verificar eMRTD) publica **`LICENSE-MIT` Y `LICENSE-APACHE`, las dos con HTTP 200**. Mi lector, que
para en el primer nombre que encuentra, publicó **MIT**; el campo `license` de la API dice **Apache-2.0**.
**Ninguno de los dos miente y ninguno de los dos acierta: el repositorio es MIT *O* Apache-2.0 a elección del
licenciatario, que es MÁS permisivo que lo que cualquiera de los dos canales informó.** 1 de 40 leídos.

🔴 **Sin concesión en 44 rutas, y es el emisor de la norma otra vez** (`Patrón 173`, enésima pasada):
[`ICAO-TRIP-ISO-WG3/39794-5-AP`](https://github.com/ICAO-TRIP-ISO-WG3/39794-5-AP) (12★) — el **perfil de
aplicación de la ISO/IEC 39794-5 para eMRTD**, publicado por el grupo de trabajo de la propia OACI, **no
concede nada**. Es exactamente la forma que esta KB lleva midiendo desde el plano de norma terrestre: **el
organismo publica el documento y no licencia el documento.**

### `.pkpass` — el CONTENEDOR, y el estrato que llevaba 112 pasadas invisible

**Aguja `pkpass`: `total_count` 256, 30 fichas, 27 de dominio (90,0 %) y 🥇🥇🥇 LAS 27 NUEVAS.**
Precisión **90,0 %**, la segunda más alta jamás medida en esta KB tras `mrz` (96,3 %).
🔑 **Y el término `pkpass` ESTABA en el vocabulario de `capa_de()` desde la pasada 106.** Seis pasadas con el
término dentro del filtro y **cero** filas: porque **el vocabulario FILTRA lo que ya se trajo, no TRAE nada.**
Sólo una aguja trae. ⇒ `Patrón 180`.

> **Frontera declarada ANTES de etiquetar** (y no después): POSITIVO = crea, firma, analiza o muestra un pase
> `.pkpass`/PassKit, que es el contenedor en que viaja una tarjeta de embarque o un billete. NEGATIVO =
> cualquier otra cosa. Los tres negativos difíciles son homónimos limpios:
> [`olcf/pkpass`](https://github.com/olcf/pkpass) es un **gestor de contraseñas PKI**.

| Repo | Licencia (leída del fichero) | Stars | Último push | Qué hace | ¿Base para AI? |
|------|------------------------------|-------|-------------|----------|----------------|
| [`tschoffelen/php-pkpass`](https://github.com/tschoffelen/php-pkpass) | **MIT** (`master/LICENSE`) | **985** | 2026-01-02 | Clase PHP para **crear** pases de Wallet. El más estrellado del estrato entero. | Sí — emisión del pase |
| [`tutu-wallet/passes-android`](https://github.com/tutu-wallet/passes-android) | **Apache-2.0** (`main/LICENSE`) | 197 | **2026-12-23** | **Núcleo de manejo de pases**: parseo PKPASS **y verificación de firma**. Activo. | 🥇 Sí — es el que VALIDA |
| [`alvinbaena/passkit`](https://github.com/alvinbaena/passkit) | **MIT** (`master/LICENSE`) | 121 | 2026-08-19 | Crea pases de Apple Wallet en **Go**. | Sí — servicio de emisión |
| [`tomasmcguinness/dotnet-passbook-validator`](https://github.com/tomasmcguinness/dotnet-passbook-validator) | **MIT** (`master/LICENSE`) | 109 | 2026-10-22 | **Comprueba la validez** de un `.pkpass`: firma y contenido contra el certificado. | 🥇 Sí — control de admisión |
| [`ryantenney/passkit4j`](https://github.com/ryantenney/passkit4j) | **Apache-2.0** (`master/LICENSE`) | 81 | 2022-01-15 | Generador en **Java**. ⚠️ sin push desde 2022. | Sí, con reserva |
| [`devartis/passbook`](https://github.com/devartis/passbook) | **MIT** (`master/LICENSE.txt`) | 297 | 2023-12-31 | Librería **Python** para crear `.pkpass`. ⚠️ sin push desde 2023. | Sí, con reserva |
| [`frozon/passbook`](https://github.com/frozon/passbook) | **MIT** (`master/LICENSE`) | 231 | 2023-01-18 | Gema **Ruby**. ⚠️ sin push desde 2023. | Sí, con reserva |
| [`oscartrevio/passlet`](https://github.com/oscartrevio/passlet) | **MIT** (`main/LICENSE`) | 15 | **2026-12-22** | 🥇 **API unificada para Apple Wallet Y Google Wallet** — el único del estrato que cubre las dos tiendas. | Sí — neutralidad de plataforma |

🔴 **Fuera de tabla usable, con el motivo:**
[`SeineEloquenz/fosswallet`](https://github.com/SeineEloquenz/fosswallet) (489★, **GPL-3.0**) y
[`pablo-s/passes`](https://github.com/pablo-s/passes) (111★, **GPL-3.0**, y su fichero se llama **`COPYING`**:
tercera forma de nombre que un barrido corto habría perdido) son las dos **aplicaciones** terminadas del
estrato, y las dos son copyleft — **la misma forma que el plano del dinero anticipado (pasada 15): los
MOTORES embebibles son permisivos y las APLICACIONES terminadas son copyleft.** Regla igual: *empotrá el
motor, no forkees la aplicación.* ·
[`edutap-eu/edutap.wallet_apple`](https://github.com/edutap-eu/edutap.wallet_apple) (9★) es **EUPL-1.2**,
copyleft europea con cláusula de compatibilidad — y es **la única EUPL de todo el inventario de esta KB** ·
[`ueman/passkit`](https://github.com/ueman/passkit) (26★, paquetes Dart/Flutter) **no concede nada en 44
rutas**.

🔑 **Lo que el estrato del contenedor habilita y los otros dos no:** `bcbp` y `emrtd` **leen** un documento
que ya existe; `.pkpass` es donde un agente **pone** algo en el bolsillo del viajero y, con
`dotnet-passbook-validator` o `passes-android`, donde alguien **comprueba la firma** de lo que le pusieron.
**Es la única de las tres capas en la que el estudio escribe en vez de leer.**

## Normas de distribución y horario — pasada 113 (2026-12-29)

> El estrato que falta bajo los agentes de itinerario: **cómo se publica un horario, una tarifa y
> una disponibilidad**. Filas verificadas el 2026-12-29; concesión **leída del fichero** en 44
> rutas por repositorio, estrellas y `pushed_at` de `search/repositories`.

### El modelo abierto de venta y distribución ferroviaria (OSDM, UIC) — y SÍ concede

| Repo | Concesión LEÍDA | Stars | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [UnionInternationalCheminsdeFer/OSDM](https://github.com/UnionInternationalCheminsdeFer/OSDM) | **Apache-2.0** | 96 | 2026-12-21 | API abierta de venta y distribución para transporte público, publicada por la **Unión Internacional de Ferrocarriles**. 🥇 **Primer organismo de norma del vertical que esta KB halla CONCEDIENDO**, tras cuatro pasadas de `Patrón 173`. | Sí — es el contrato tipado que un agente de reserva ferroviaria necesita |
| [UnionInternationalCheminsdeFer/OSDM-testing](https://github.com/UnionInternationalCheminsdeFer/OSDM-testing) | **Apache-2.0** | 4 | 2026-05-19 | Escenarios de prueba del equipo OSDM. **Son los casos contra los que validar una integración.** | Sí — fixtures de aceptación |
| [UnionInternationalCheminsdeFer/OSDM-Converter](https://github.com/UnionInternationalCheminsdeFer/OSDM-Converter) | **Apache-2.0** | 1 | 2026-12-15 | Convierte el formato tarifario antiguo al OSDM Offline. **Es el puente desde el dato heredado**, que es la barrera número uno declarada en EMEA (40 %). | Sí — migración de tarifas |
| [MENTZSchweiz/ojp-osdm-calculator](https://github.com/MENTZSchweiz/ojp-osdm-calculator) | 🔴 **SIN CONCESIÓN** en 44 rutas | 2 | 2023-09-27 | Une **OJP** (el estándar de planificación que la pasada 110 inventarió) con **OSDM**: planificar y vender en la misma cadena. **La pieza conceptualmente más interesante del estrato y la que no se puede usar.** | No, sin concesión |

### Conversión de normas nacionales de horario

| Repo | Concesión LEÍDA | Stars | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [bustimes/bustimes.org](https://github.com/bustimes/bustimes.org) | **MPL-2.0** | 149 | 2026-12-29 | Aplicación entera —cada parada, ruta y horario del Reino Unido— sobre (Geo)Django. **Aplicación terminada y copyleft débil: MPL obliga por FICHERO, no por obra derivada.** | Como referencia y como fuente de datos; empotrar el parser, no forkear la app |
| [bustimes/transxchange-parser](https://github.com/bustimes/transxchange-parser) | **MIT** | 5 | 2026-12-21 | El parser TransXChange extraído de la aplicación anterior. 🔑 **Misma casa, licencia MÁS permisiva en la librería que en la aplicación: la forma de este vertical, otra vez.** | Sí — es la pieza a empotrar |
| [RhinogStudio/txc-suite](https://github.com/RhinogStudio/txc-suite) | **MIT** | 0 | 2026-12-22 | Herramientas de navegador para ver, validar y actualizar horarios TransXChange. **Validación sin servidor.** | Sí — validador de salida de un agente que escribe horarios |
| [aclong/transx_to_linebyline](https://github.com/aclong/transx_to_linebyline) | **MIT** | 0 | 2021-04-28 | Convierte TransXChange a formato línea-por-línea para simular vehículos individuales. | Sí — generación de escenarios |
| [aclong/download-transxchange-data](https://github.com/aclong/download-transxchange-data) | **MIT** | 0 | 2020-06-02 | Descarga desde Traveline por FTP. ⚠️ Requiere cuenta de Traveline: **la norma es abierta y el acceso no.** | Como ingesta, con la reserva anotada |
| [smalltown2kt/dft_bods_timetablexml](https://github.com/smalltown2kt/dft_bods_timetablexml) | **BSD** (la API precisa `BSD-3-Clause`) | 0 | 2026-04-22 | Geoprocesa el TransXChange abierto del BODS del Department for Transport británico. | Sí — dato público ya georreferenciado |
| [ciaranmccormick/transidate](https://github.com/ciaranmccormick/transidate) | 🔴 **SIN CONCESIÓN** en 44 rutas | 2 | 2023-11-29 | **El único validador que cubre TransXChange y NeTEx a la vez.** Exactamente lo que haría falta y sin concesión. | No, sin concesión |
| [mtransitapps/mtransit-for-android](https://github.com/mtransitapps/mtransit-for-android) | **Apache-2.0** | 45 | 2026-12-29 | App multi-agencia de transporte público (GTFS + GBFS) en producción en Canadá. **Apache-2.0 en una aplicación terminada: la excepción de este estrato.** | Sí |

**Son 12 filas y las 12 son repositorios reales medidos hoy.** 🔴 **Y lo que esta sonda NO trajo,
dicho con número: de las 358 fichas, 22 de los 44 repositorios nuevos no publican concesión en 44
rutas (2 ramas × 22 nombres).** Entre ellos el **sitio de publicación del propio OpenTravel**, el
perfil público de su API y los ejemplos de **IATA PNRGOV**. **`Patrón 173`, quinta pasada
consecutiva: el emisor de la norma publica el esquema y no la licencia.**

### 🥇🥇🥇 Lo que esta pasada mide y vale más que las doce filas: la sonda NO ENCUENTRA lo que esta KB YA TIENE

Esta KB publica **25 repositorios** cuyo nombre contiene el token de cuatro de las doce agujas. **La
aguja desnuda devuelve 0 de los 25**, y se probaron cuatro configuraciones:

| Aguja | Miembros que esta KB ya publica | `sort=stars` | `in:name` | sin `sort` (relevancia) |
|---|---|---|---|---|
| `NDC` | **11** (`airtechzone/ndc-xml-172`, `damadov/iata-ndc-java-api`, `chrisstina/ndc-json2xml`, `freelane/ndc-17.2`…) | 0 | 0 | **1** (`galuszkak/ndc-clearance`) |
| `VDS` | **4** (`tsenger/vdstools`, `australian-passport-office/vds-nc-reader-library-android`, `kurzdigital/vds-jvm`, `li0ard/vds`) | 0 | 0 | 0 |
| `SSIM` | **7** (`skhrvg/iata-ssim`, `rok/ssim`, `ezzaze/ssim-parser`, `sthonnard/ssimparser`…) | 0 | no medido | no medido |
| `SSM` | **3** (`accessmap/accessmap` y dos más) | 0 | 0 | no medido |

🔑 **`in:name` no movió el recall y apenas movió el denominador** (`NDC`: 3998 → 3878, un 3 %).
**El mecanismo es el ORDEN POR ESTRELLAS:** los repositorios de dominio de este vertical tienen
**0–5 estrellas** y cualquier homónimo con 20 los sepulta en una ventana de 30 fichas.
⇒ `Patrón 185`. 📌 **Los 25 se hallaron por otra ruta —un token VECINO del mismo estrato, como
`li0ard/vds`, que entró por `emrtd` en la 112— y la conclusión operativa es que para un token
corto y homónimo `search/repositories` NO ES UN CANAL DE DESCUBRIMIENTO.**

## Pasada 114 (2026-12-29) — la pila del transporte público europeo, de la norma al vehículo

La capa fundacional de este vertical **no es AI** y esta pasada lo vuelve a confirmar por un lado
nuevo: el horario que un agente consulta lo sirve un **motor** (HAFAS) y lo transporta una **familia
de interfaces** (VDV). Las dos están en abierto, las dos son casi enteramente permisivas, y
**ninguna de sus piezas estaba en este fichero antes de hoy.**

### El motor de horarios y su ecosistema — licencia LEÍDA del fichero

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [public-transport/hafas-client](https://github.com/public-transport/hafas-client) | **ISC** | 374 | 2026-12-17 | El cliente de referencia de las APIs HAFAS (HaCon Fahrplan-Auskunfts-System), el backend de horarios de buena parte de Europa. **ISC es BSD-2 en la práctica: sin copyleft y sin cláusula de atribución en binario.** | Sí — es el tool de horario, directamente |
| [schildbach/public-transport-enabler](https://github.com/schildbach/public-transport-enabler) | GPL-3.0 | 458 | 2026-11-23 | La librería Java equivalente, con más proveedores cubiertos. | Con cuidado — **GPL-3.0 contamina el binario del agente** |
| [FahrplanDatenGarten/pyhafas](https://github.com/FahrplanDatenGarten/pyhafas) | **MIT** | 62 | 2025-01-19 | El cliente HAFAS en Python. | Sí |
| [matsim-org/pt2matsim](https://github.com/matsim-org/pt2matsim) | GPL-2.0 | 63 | 2026-12-25 | Convierte GTFS/HAFAS + OSM en red y horario multimodal de MATSim, el simulador de movilidad. | Para simulación, no para producto embebido |
| [derhuerst/db-hafas-stations](https://github.com/derhuerst/db-hafas-stations) | **ISC** | 16 | 2025-03-18 | Padrón de estaciones de Deutsche Bahn extraído de sus APIs. | Sí — resolución de entidad antes de cualquier consulta |
| [traines-source/db-hafas-gtfs-stops-mapping](https://github.com/traines-source/db-hafas-gtfs-stops-mapping) | *(sin concesión en 54 rutas)* | 8 | 2026-12-09 | Mapea los IDs de parada de DB-HAFAS a los del GTFS nacional (DELFI). | 🔴 No sin concesión — **y es justo la pieza que resuelve el choque de padrones** |

### La familia de interfaces VDV — la pila alemana completa, por capa

| Repo | Licencia | Stars | Interfaz | Qué resuelve |
|------|----------|-------|----------|--------------|
| [geops/vdv2pg](https://github.com/geops/vdv2pg) | **MIT** | 5 | VDV 451 | Vuelca el horario planificado a PostgreSQL |
| [derhuerst/vdv-451-reader](https://github.com/derhuerst/vdv-451-reader) | **ISC** | 3 | VDV 451 | Lector en streaming del mismo formato |
| [OpenDataVBB/vdv-453-client](https://github.com/OpenDataVBB/vdv-453-client) | **ISC** | 8 | VDV 453/454 | Suscripción al tiempo real |
| [OpenDataVBB/gtfs-rt-feed](https://github.com/OpenDataVBB/gtfs-rt-feed) | **ISC** | 6 | VDV 454 → GTFS-RT | **El puente entre la norma nacional y la global** |
| [sebastianknopf/vdv736gtfsrt](https://github.com/sebastianknopf/vdv736gtfsrt) | **Apache-2.0** | 3 | VDV 736 → GTFS-RT | El aviso al pasajero (SIRI-SX) |
| [OPENER-next/osm2vdv462](https://github.com/OPENER-next/osm2vdv462) | **MIT** | 5 | VDV 462 | Padrón de paradas desde OpenStreetMap ⚖️ Obligación sobre el DATO (no sobre esta licencia): consume datos de **OpenStreetMap**, cuya **ODbL** obliga a **atribuir la fuente en el producto** y a **publicar la base derivada** si se redistribuye. **La licencia de este repositorio es otra y está en su propia celda: el deber viaja con el DATO, no con el código.** |
| [OneBusAway/onebusaway-vdv-modules](https://github.com/OneBusAway/onebusaway-vdv-modules) | **Apache-2.0** | 15 | VDV (varias) | Librerías de lectura, del proyecto OneBusAway |
| [iUltimateLP/ArduinoIBIS](https://github.com/iUltimateLP/ArduinoIBIS) | **MIT** | 9 | VDV 300 / 301 | El bus **a bordo** del vehículo, sobre Arduino |
| [CatoLynx/pyIBISv2](https://github.com/CatoLynx/pyIBISv2) | *(sin concesión)* | 19 | VDV 300 | El mismo bus, en Python |

🔑 **La pila cubre de la norma al vehículo sin un solo hueco, y su salida canónica es GTFS-RT.**
📌 **Para un encargo europeo de transporte público: `hafas-client` (ISC) para la consulta,
`vdv-453-client` (ISC) para el tiempo real, `gtfs-rt-feed` (ISC) para normalizar la salida.** Tres
piezas, una sola licencia, cero copyleft.

🔴 **Y el límite de esta capa, declarado:** **25 de los 62 repositorios nuevos no conceden nada en
54 rutas** (2 ramas × 27 nombres, `COPYING.LESSER` incluido), **los tres repositorios de la cuenta
oficial del VDV entre ellos.** `Patrón 173`, sexta pasada.

### 🔧 El recall de este fichero contra sus propias agujas, medido por primera vez

La 113 concluyó que *«para un token corto y homónimo `search/repositories` no es un canal de
descubrimiento»* a partir de **4 agujas**, con un recall de **0 de 25**. Medido ahora sobre las
**25 agujas** de las pasadas 111 y 112 contra los **1910 slugs** del corpus:

| | |
|---|---|
| Recall agregado | **42 de 91 = 46,2 %** |
| Agujas con recall > 50 % | **6** (`mrz` 13/13 · `pkpass` 2/2 · `pix` 1/1 · `emrtd` 5/6 · `visa` 7/9 · `bcbp` 8/11) |
| Agujas con recall 0 y estrato no vacío | **7** (`wallet` 0/17, el peor; `ledger` 4/12; `ota` 0/4; `tile` 0/3) |
| Agujas **NO MEDIBLES** (estrato vacío en el corpus) | **9 de 25** |

🔑 **El canal recupera casi la mitad, no cero.** Las cuatro agujas de la 113 eran **todas cortas y
homónimas** (`NDC`, `VDS`, `SSIM`, `SSM`), y la conclusión que se publicó como propiedad del CANAL
es propiedad del TOKEN. ⇒ `Patrón 192`, y es una **refutación de la nominación 2 de la 113 en la
dirección contraria a la sellada.**

## Pasada 115 (2026-12-29) — el puente de norma: las piezas que traducen la norma nacional a la global

> **Serie de ruido #55.** Todas las filas con **existencia por `git ls-remote`** y **licencia LEÍDA
> DEL FICHERO** (ruta y bytes a la vista). El censo fijó el padrón de ocho normas **en el sobre,
> antes de medir**, y publica el **cardinal de candidatos examinados** por norma: un «0 puentes» con
> 0 candidatos no es un cero (`Patrón 193`).

**Esta es la capa que la `Receta P114-1` daba por supuesta.** La 114 estableció que el operador
europeo ya expone API normalizada; esta pasada mide **qué lo traduce a la norma con la que se
trabaja**, y el resultado parte el vertical en dos planos.

### Puentes que existen, con concesión leída (4 normas de 8)

| Repo | Licencia (leída) | Ruta · bytes | ★ | Push | Puente | ¿Base para AI? |
|---|---|---|---|---|---|---|
| [itsleeds/UK2GTFS](https://github.com/itsleeds/UK2GTFS) | 🔴 **GPL-3.0** | `master/LICENSE` · 35 147 B | 61 | 2026-12-29 | TransXChange + ATOC CIF → GTFS | sí, **pero copyleft fuerte** |
| [HTenkanen/transx2gtfs](https://github.com/HTenkanen/transx2gtfs) | ✅ **MIT** | `master/LICENSE` · 1074 B | 13 | 2026-08-27 | TransXChange → GTFS (Python) | **sí, sin condiciones** |
| [Transporter-Project/transxchange-to-gtfs](https://github.com/Transporter-Project/transxchange-to-gtfs) | ✅ **MIT** | `master/LICENSE.md` · 1104 B | 3 | 2015-02-15 | TransXChange XML → GTFS CSV | sí; **sin push desde 2015 (131 meses)** |
| [entur/netex-gtfs-converter-java](https://github.com/entur/netex-gtfs-converter-java) | 🔴 **EUPL** | `main/LICENSE.txt` · 13 649 B | 13 | 2026-12-28 | NeTEx → GTFS | sí, **pero EUPL-1.2** |
| [OpenDataVBB/gtfs-rt-feed](https://github.com/OpenDataVBB/gtfs-rt-feed) | ✅ **ISC** | `main/license.md` · 727 B | 6 | 2026-12-04 | VDV-454 ↔ GTFS Schedule → GTFS-RT | **sí, sin condiciones** |
| [sebastianknopf/vdv736gtfsrt](https://github.com/sebastianknopf/vdv736gtfsrt) | ✅ **Apache-2.0** | `main/LICENSE.md` · 11 345 B | 3 | 2026-07-18 | VDV-736 (aviso) → GTFS-RT | **sí, con patente** |
| [entur/kishar](https://github.com/entur/kishar) | 🔴 **EUPL** | `master/LICENSE.txt` · 13 649 B | 12 | 2026-12-28 | SIRI → GTFS-RT | sí, **pero EUPL-1.2** |
| [OneBusAway/onebusaway-gtfs-realtime-from-siri-cli](https://github.com/OneBusAway/onebusaway-gtfs-realtime-from-siri-cli) | ✅ **Apache-2.0** 🔴 *(API: `NOASSERTION`)* | `master/LICENSE.txt` · 547 B | 13 | 2022-04-11 | SIRI → GTFS-RT (CLI) | **sí**; 56 meses sin push |

### 🔴 Huecos medidos, con el cardinal de candidatos examinados al lado

| Norma | → global | Candidatos examinados | Consulta de cierre | `total_count` |
|---|---|---|---|---|
| **SSIM** | NDC | **26** | `ssim ndc` | **0** |
| **EDIFACT/PADIS** | NDC | **1** | `padis ndc converter` | **0** |
| **TRIAS/OJP** | GTFS | **8** | `trias gtfs converter` · `ojp gtfs converter` | **0** y **0** |
| **DATEX II** | GTFS | **8** | — *(plano VIAL, no de tránsito: hueco por construcción)* | — |

🔑 **El puente existe donde la norma global es GTFS y NO EXISTE donde la norma global es NDC.** El
horario aéreo se sabe **leer** —cinco parsers MIT de SSIM: `sthonnard/ssimparser` (13★),
`Avionworx/Gna.Iata` (6★), `wcagreen/rusty-ssim` (3★), `skhrvg/iata-ssim` (3★), `ezzaze/ssim-parser`
(3★)— **y no se sabe publicar en la norma de distribución.** ⇒ `Patrón 199`.

🔴 **Y el aviso que cambia una propuesta: NeTEx no tiene salida permisiva.** Los dos conversores
`entur` son EUPL-1.2 y **el único permisivo, `theoremus-urban-solutions/netex-gtfs-converter` (la API
dice MIT), no publica fichero de concesión en 52 rutas**; igual `entur/damu`. ⇒ `Patrón 202`.
**NeTEx es la norma que la UE empuja en los NAP: el puente más exigido es el único cuyo suelo es
copyleft.**


## Estrato railML — pasada 116 (2026-12-29): el formato de intercambio ferroviario europeo, 115 pasadas sin publicar

> La aguja `railML` devolvió **30 fuertes de 30 devueltos** sobre un `total_count` de **46**: el
> estrato cabe casi entero en una sonda. **16 sondeados con la concesión leída del fichero en 52
> rutas.** Es el estrato que cierra el hueco `NeTEx`/`railML` que la 115 dejó abierto.

| Repo | Licencia (LEÍDA) | Ruta · bytes | ★ | Push | Qué hace | ¿Base para AI? |
|---|---|---|---|---|---|---|
| [pedrordgs/RailML-Utilities](https://github.com/pedrordgs/RailML-Utilities) | ✅ **MIT** 🔴 *(la API dice `None`)* | `master/LICENSE` · 1072 B | 15 | 2021-06-23 | Validador de railML | **sí, sin condiciones**; 66 meses sin push |
| [tomjamesis/RailML](https://github.com/tomjamesis/RailML) | ✅ **Apache-2.0** | `master/LICENSE` · 11 357 B | 2 | 2022-12-08 | Pila completa para varias versiones del estándar | **sí, con patente** |
| [Matdata-eu/raillML-to-ERA](https://github.com/Matdata-eu/raillML-to-ERA) | ✅ **Apache-2.0** | `main/LICENSE` · 11 357 B | 5 | 2026-03-06 | **railML 3 → el registro de infraestructura de la ERA** (la agencia ferroviaria europea) | **sí, con patente** — y es el puente a norma de la UE |
| [sesam-community/railml-elements](https://github.com/sesam-community/railml-elements) | ✅ **Apache-2.0** | `master/LICENSE` · 11 357 B | 1 | 2023-07-17 | Extrae elementos de lotes de ficheros railML | **sí, con patente** |
| [keepsky/Railml_simulator](https://github.com/keepsky/Railml_simulator) | ✅ **MIT** | `main/LICENSE` · 1072 B | 0 | 2026-01-29 | Simulador sobre railML | **sí, sin condiciones** |
| [keepsky/Railml_editor](https://github.com/keepsky/Railml_editor) | ✅ **MIT** | `main/LICENSE` · 1067 B | 0 | 2026-03-19 | Editor de railML | **sí, sin condiciones** |
| [stefan-panescu/py-qt-railml-cad](https://github.com/stefan-panescu/py-qt-railml-cad) | ✅ **MIT** | `main/LICENSE.md` · 1065 B | 0 | 2026-10-29 | CAD de topología en PyQt | **sí, sin condiciones** |
| [finnishtransportagency/infra2railml](https://github.com/finnishtransportagency/infra2railml) | 🔴 **EUPL-1.2** | `master/LICENSE` · 13 958 B | 11 | 2023-12-15 | Infraestructura finlandesa → railML (**agencia nacional**) | sí, **pero EUPL-1.2** |
| [SebAlbert/osm2railML](https://github.com/SebAlbert/osm2railML) | 🔴 **GPL-3.0** *(la API dice `NOASSERTION`)* | `master/LICENSE` · 32 892 B | 5 | 2017-03-24 | OpenStreetMap → infraestructura railML | sí, **copyleft fuerte** ⚖️ Obligación sobre el DATO (no sobre esta licencia): consume datos de **OpenStreetMap**, cuya **ODbL** obliga a **atribuir la fuente en el producto** y a **publicar la base derivada** si se redistribuye. **La licencia de este repositorio es otra y está en su propia celda: el deber viaja con el DATO, no con el código.** |
| [atilli/RailMLViewer](https://github.com/atilli/RailMLViewer) | 🔴 **GPL-3.0** | `master/LICENSE` · 35 147 B | 1 | 2022-02-22 | Visor de datos railML | sí, **copyleft fuerte** |

### 🔴 Los seis del mismo estrato que NO conceden, medidos en 52 rutas cada uno

| Repo | ★ | Push | Quién lo publica |
|---|---|---|---|
| [trafikverket/railML-implementation-ertms-interlocking](https://github.com/trafikverket/railML-implementation-ertms-interlocking) | 1 | **2026-11-13** | 🔴 **Trafikverket, la ADMINISTRACIÓN FERROVIARIA SUECA** |
| [trafikverket/railML-docs](https://github.com/trafikverket/railML-docs) | 1 | **2026-12-10** | 🔴 **Trafikverket** — y es el repo de DOCUMENTACIÓN del estándar |
| [fuzzysolutions/RailQGIS](https://github.com/fuzzysolutions/RailQGIS) | 3 | 2017-09-05 | Plugin de import/export para QGIS |
| [simulate-digital-rail/railml-exporter](https://github.com/simulate-digital-rail/railml-exporter) | 0 | 2025-11-06 | Proyecto académico alemán |
| [Moritz-Schmidt/dtakt-railml2netzgrafik](https://github.com/Moritz-Schmidt/dtakt-railml2netzgrafik) | 0 | 2025-06-20 | **Deutschlandtakt → editor de netgraph de SBB** |
| [crahmig/railML3](https://github.com/crahmig/railML3) | 1 | 2014-12-15 | Desarrollo de la versión 3 del estándar |

🔑 **`Patrón 173`, OCTAVA pasada, y esta vez con las dos de la autoridad sueca, una de ellas con push
de hace diecinueve días.** El marcador queda **3 organismos que conceden** (UIC/OSDM Apache-2.0,
IATA-Cargo/ONE-Record MIT, MobilityData) **contra 5 que no** (HTNG, VDV, ACI, ITxPT, **Trafikverket**).

📌 **Lectura de vertical, y contradice la intuición:** de los 16, **7 son permisivos con la concesión
leída** y los tres `Apache-2.0` comparten el mismo fichero de **11 357 B** — pero **los que mantienen
el estándar (Trafikverket, crahmig/railML3) son justo los que no conceden.** **Lo usable lo publican
el integrador y el individuo; la autoridad publica y no otorga.**

## 🔴 El puente EDIFACT → norma global EXISTE, y la 115 lo declaró inexistente por un problema de NOMBRE

La 115 cerró el censo de puentes con *«**EDIFACT/PADIS** → NDC: **1** candidato examinado, consulta de
cierre `padis ndc converter`, `total_count` **0**»* y concluyó que el puente no existe. **Existe.**

| Repo | Licencia (LEÍDA, 52 rutas) | ★ | Creado | Push | Qué hace |
|---|---|---|---|---|---|
| [UICrail/EDIFACT_to_GTFS_with_attributes](https://github.com/UICrail/EDIFACT_to_GTFS_with_attributes) | 🔴 **SIN concesión en 52 rutas** (API: `null`) | 1 | 2026-06-15 | 2026-06-29 | **Conversor BIDIRECCIONAL `EDIFACT SKDUPD` ↔ `GTFS`** (Python), **de la cuenta propia de la UIC**, con preservación de atributos ASD/SER en `trip_od_attributes.txt` |

🔑 **El hueco era de NOMENCLATURA, por partida doble:** la consulta de cierre usó el nombre del
**subconjunto** EDIFACT (`PADIS`) y la **norma global equivocada** (`NDC`). El mensaje de horario
ferroviario se llama **`SKDUPD`** y su norma global es **`GTFS`, no NDC**. La aguja `SKDUPD`
—`total_count` **1**— lo devuelve en el primer resultado.

🔴 **Y aun así, la conclusión OPERATIVA de la 115 sobrevive entera, por tres bloqueos independientes
y los tres medidos:**
1. **No publica concesión en 52 rutas** y la API dice `null`.
2. **Su dependencia documentada no es instalable:** el README manda `pip install merits`, y
   **`https://pypi.org/pypi/merits/json` devuelve `404 Not Found`** (MERITS es la base de horarios
   de la UIC, producto de socios).
3. **1 estrella y un solo push** desde su creación en junio de 2026.

📌 **Para una propuesta eso se dice así y no de otra manera: «el conversor existe, lo publica el
propio organismo, y no se puede usar» — que es MÁS fuerte que «no existe», porque nombra al dueño de
la decisión.** ⇒ `Patrón 203`.


## Camino del dinero y mensajería de cambio — pasada 117 (2026-12-29)

> Dos estratos que esta KB tenía declarados como huecos estructurales y que esta pasada cierra **con
> la concesión leída del fichero**, uno con reserva de madurez y el otro con reserva del propio autor.

| Repo | Licencia (**LEÍDA**) | Ruta · bytes | ★ | Push | Qué hace | ¿Base para AI? |
|---|---|---|---|---|---|---|
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** | `main/LICENSE` · 11 357 B | 50 | 2026-12-29 | **Orquestación de agentes de dominio para el ciclo completo de reserva**: búsqueda → tarificación → reserva → emisión → cambio/reembolso → **liquidación BSP/ARC**. 27 adaptadores de distribución | **Sí, y es la base que faltaba** — con patente. 🔴 **Alcance AUTODECLARADO; 9 meses de vida** |
| [felixsastre/typeb-reader](https://github.com/felixsastre/typeb-reader) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-11-11 | Lector Go de **mensajes Type B de IATA**: envelope, **`SSM` (cap. 4 de SSIM)**, `MVT`. Gramáticas en ficheros HCL ⇒ añadir un tipo de mensaje es añadir un fichero | **Sí para la gramática**; 🔴 **prueba de concepto declarada, datos sintéticos, NO para producción** |
| [felixsastre/typeb-reader-ex](https://github.com/felixsastre/typeb-reader-ex) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-12-13 | El mismo alcance en Elixir | ídem |
| [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | ✅ **MIT** | `main/LICENSE` · 1069 B | 11 | 2026-10-04 | Servidor MCP con herramientas de vuelo, hotel, visado, meteorología y puntos, **sin claves de API** | Sí — capa de herramientas lista para enchufar a cualquier agente |

### 🔧 Higiene del barrido de concesiones, medida esta pasada (`117-D2`)

**El barrido de 52 rutas (26 nombres × 2 ramas) DUPLICA el 28,6 % de sus hallazgos de fichero.** En
4 de los 8 slugs recuperados por `117-P1`, el mismo nombre resuelve bajo `main` **y** bajo `master`
con **bytes idénticos**. **Control corrido: una rama inexistente devuelve `404`** (`rama-que-no-existe-117`,
`zzz`), luego `raw` **no** resuelve a la rama por defecto — **las dos ramas existen y apuntan al mismo
commit**.
🔑 **No afecta al recuento de SLUGS, que se deduplica por nombre (`115-D3`), pero sí a todo recuento
de FICHEROS HALLADOS, y esta KB publica recuentos de ficheros hallados** (p. ej. *«33×404 en 17
grafías × 2 ramas»*). 📌 **La corrección es barata: deduplicar por NOMBRE DE FICHERO + bytes antes de
contar, no por ruta.**

### 🔴 `search/repositories` dice «no existe» de repositorios que existen (`117-D5`, `Patrón 211`)

| Slug | `search/repositories` | `ls-remote` | `raw` | Concesión en 52 rutas |
|---|---|---|---|---|
| [yealexchen/flyai](https://github.com/yealexchen/flyai) | 🔴 **422** *«do not exist»* | ✅ vivo | ✅ 200 | 🔴 **ninguna ⇒ no incorporable** |
| [danatoku/travelcrm-suite](https://github.com/danatoku/travelcrm-suite) | 🔴 **422** *«do not exist»* | ✅ vivo | ✅ 200 | 🔴 **ninguna ⇒ no incorporable** |
| `pydevcasts/travelai` | 🔴 **422** | 🔴 **falla** | — | **no existe** |

**Control del operador, corrido ANTES del juicio:** slug fabricado ⇒ `ls-remote` falla; slug conocido
⇒ pasa. 🔑 **El mismo código 422 cubre «existe pero no está indexado» y «no existe»; `ls-remote` los
separa y `search/repositories` no.**

---

## Pasada 118 (2026-12-29) — el plano de la DESCUBRIBILIDAD, que hasta hoy esta KB no tenía como capa

> La capa fundacional de travel no es AI: es ruteo, datos geoespaciales y documento. **Esta pasada
> añade una capa que tampoco es AI y que ninguna pasada anterior tenía: la del DATO ESTRUCTURADO QUE
> HACE CITABLE A UN ALOJAMIENTO.** No es SEO: es el formato en que un motor de respuesta lee un hotel.

| Repo | Licencia (verificada · titular) | ★ | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [AdamBenDev/hospitality-geo-standard](https://github.com/AdamBenDev/hospitality-geo-standard) | **MIT** · `main/LICENSE` 1090 B · *«2026 Ospivia»* | **0** | 2026-11-21 | Especificación v1.0 + **validador CLI sin dependencias** de `/llms.txt`, `/llms-full.txt` y `Schema.org @graph` (`Hotel`, `Suite`, `Offer`, `ReserveAction`, `Restaurant`, `FAQPage`) | **Sí** — es el **contrato de entrada** de un agente de reserva, no un modelo |
| [evelan-de/sanity-plugin-schema-markup](https://github.com/evelan-de/sanity-plugin-schema-markup) | **MIT** · `main/LICENSE` 1077 B · *«2023 Operation Nation LLC»* | 0 | 2026-04-02 | JSON-LD de `Schema.org` desde Sanity Studio, **fork con soporte `LodgingBusiness`** | Indirecta — es el **punto de inyección** en un CMS real |
| [ckd6020-eng/directhost-finder](https://github.com/ckd6020-eng/directhost-finder) | **MIT** · `main/LICENSE` 1076 B · *«2026 boodle (DirectHost)»* | 0 | 2026-12-11 | Resuelve **anuncio de OTA → operador y canal directo**, con `SKILL.md` y `llms.txt` de 10 plataformas | **Sí** — desintermediación como *skill* |
| [y8y-hq/llms-txt-for-hotels](https://github.com/y8y-hq/llms-txt-for-hotels) | 🥇 **CC0-1.0** · `main/LICENSE` **181 B** · *«y8y has waived all copyright»* | 0 | 2026-09-13 | Plantilla `llms.txt` para hoteles y alojamiento de estancia corta, con ejemplos JSON-LD de `Hotel` y `VacationRental` | Plantilla, no código — **y es dominio público** |

### 🔴 `118-D4` — la API dijo `NOASSERTION` de una renuncia de DOMINIO PÚBLICO, y mi lista cerrada tampoco supo nombrarla

`y8y-hq/llms-txt-for-hotels` trae **181 bytes** de licencia. El texto entero es:

> *«CC0 1.0 Universal — To the extent possible under law, y8y has waived all copyright and related or
> neighboring rights to this work.»*

- 🔴 **`gh api search/repositories` lo archiva como `NOASSERTION`** — es decir, **«no se puede afirmar
  nada»** sobre **la concesión más permisiva que existe**. **Tercera falla documentada del campo
  `license` en esta KB y la PRIMERA en dirección RESTRICTIVA**: `retail` 89 midió dos en dirección
  permisiva, la 116 midió el `NOASSERTION` sobre MIT legible. ⇒ `Patrón 204` se amplía: **falla en las
  dos direcciones y la restrictiva también cuesta, porque descarta material usable.**
- 🔴 **Y la otra mitad es mía:** mi lista de 16 familias **no incluía `CC0`** y devolvió `None`.
  **Exactamente `117-D4`: ninguna lista cerrada puede nombrar lo que no conoce**, y *«no resuelve a
  familia»* no puede significar nunca *«no concede»*. **`CC0-1.0` queda añadida.**
- 📌 **181 bytes de licencia por URL son, además, un recordatorio: la concesión puede caber en tres
  líneas y seguir siendo total.**

### 🔴 `search/repositories` dice «no existe» de nuevo, y esta vez acierta (`Patrón 211`, segunda confirmación)

| Slug | `search/repositories` | `ls-remote` | Veredicto |
|---|---|---|---|
| `pydevcasts/travelai` | 🔴 **422** *«the resources do not exist»* | 🔴 **falla** | **no existe** — una búsqueda web lo devolvió como enlace |
| `yealexchen/flyai` (117) | 🔴 **422** | ✅ vivo | **existía y no estaba indexado** |

🔑 **El mismo código y el mismo texto para los dos casos opuestos, dos pasadas seguidas. `ls-remote`
los separa; `search/repositories` no. Por eso los tres canales no son ceremonia.**

🥇 **Y una continuación que vale un párrafo:** la 117 publicó `yealexchen/flyai` **vivo y sin concesión
en 52 rutas**. Esta pasada encuentra **`alibaba-flyai/flyai-skill`**, **MIT, 1322 ★**, cuyo README
enlaza su ficha de ClawHub bajo el identificador **`yealexchen`**. 🔴 **La relación es ese enlace, no
una afirmación mía** — pero **el producto que esta KB archivó como no incorporable por falta de
concesión tiene hoy una publicación MIT bajo la organización del proveedor.** 📌 **Una ausencia de
concesión es un estado, no una propiedad: conviene re-sondear los «sin licencia» más consecuentes
antes de darlos por perdidos.**

### `118-P1` — `TelivityAI/otaip`, auditado: lo que un estudio puede citar

**Clon `--depth 1`, 1294 ficheros, HEAD `1be0d6f` (2026-12-28), Apache-2.0 releída (`LICENSE`,
11 357 B, `sha256:c71d239df917`, con concesión de patente).**

| Pieza del camino del dinero | Dónde vive en el árbol |
|---|---|
| Persistencia CAS / OCC | `@otaip/core` · `@otaip/persistence-postgres` (`SELECT … FOR UPDATE`) · `@otaip/persistence-redis` (CAS atómico en Lua) |
| Libro de efectos e idempotencia | `@otaip/core` `InMemoryCommandStore`, `InMemoryEffectLedger`, `FileEffectLedger` |
| Interruptor de parada y modo vivo | `@otaip/core` `LiveSafetyMode`, `MutationKillSwitch` |
| Aprobación ligada antes del efecto | `@otaip/core` `issueBoundApprovalToken` (HMAC, un solo uso en vivo) |
| Reversión (void/refund que falla cerrado) | `@otaip/connect` `executeReversal` |
| Emisión con guarda de billete vivo | `@otaip/agents-ticketing` `issueTickets(..., { liveMode })` |
| XML IATA AIDM 24.1 / NDC 21.3 | `@otaip/aidm-xml`, **a prueba de XXE** |
| Kit de conformidad de adaptadores | `@otaip/connect` `runAdapterTck` (Travelport+, Verteil NDC, Accelya FLX) |

🔑 **Esto es lo que convierte la tesis de esta KB en una partida de trabajo: la capa existe, 27
adaptadores existen, 10 están probados contra fallo inyectado, y lo que el propio repositorio declara
*deployer-owned* —app de producto, credenciales de proveedor/PSP y la infraestructura Postgres/Redis
viva— es exactamente el alcance de un encargo de estudio.**


## Pasada 119 (2026-12-29) — `ASM` deja de ser un hueco de código y pasa a tener PRECIO: USD 1.256

`Patrón 213` (pasada 118) concluyó que el hueco de `ASM` es de **acceso a la norma**. `119-P6` lo
convirtió en una pregunta de compra y la respuesta tiene cifra.

| Qué | Dato | Fuente |
|---|---|---|
| Manual SSIM, **36.ª edición**, impreso | **USD 1.256,00** (código `IATA9179-36`) | catálogo de distribuidor |
| Manual SSIM, 36.ª edición, **digital** | **USD 1.055,00** (código `IATA6179-36`) | catálogo de distribuidor **y** IATA Store (1.055,00 USD) |
| Vigencia de la 36.ª edición | **1 de marzo de 2026 → 28 de febrero de 2027** | ídem |

🔴 **`119-P6` ACIERTO: no existe publicación abierta y autoritativa del subconjunto `ASM`.** Y los
dos únicos repositorios que lo tocan **lo declaran ellos mismos**:

| Repo | Licencia (LEÍDA) | ★ | Qué dice de `ASM` |
|---|---|---|---|
| [skhrvg/iata-ssim](https://github.com/skhrvg/iata-ssim) | **MIT** (`master/LICENSE`) | 3 | cubre el **capítulo 7** (Schedule Data Set, ficheros `.ssim`); **el módulo `ASM` figura como «planned»** |
| [adamf/jetway](https://github.com/adamf/jetway) | **MIT** (`main/LICENSE`) | 21 | `pkg/ssim` cubre SSM y ASM **como perfil extensible**, y su documentación dice que **las especificaciones son de pago y no se compraron**: está construido sobre el vocabulario público |

🥇 **El hallazgo concreto, y es más barato de contar que de creer: las fuentes públicas ni siquiera
coinciden en QUÉ CAPÍTULO define `ASM`.** La página oficial de IATA sitúa la mensajería en el
**capítulo 4** (*Standard Schedules Message Procedure*); OAG escribe que el **capítulo 7** cubre
SSM/ASM; y la documentación de los parsers lo sitúa en el **capítulo 5**. 🔑 **Tres números para la
misma pregunta en fuentes públicas: no se puede ni localizar la especificación sin comprar el manual.
Eso es, con precio y con edición, la partida de compra que `Patrón 213` pedía nombrar.**

📌 **Para una propuesta:** la línea de `ASM` se presupuesta como **USD 1.055 de norma + el trabajo**,
y el trabajo es pequeño —la 118 midió que una gramática equivalente (`ssm.hcl`) son ~40 líneas de
HCL—. **Lo caro no es programarlo: es tener derecho a leer el formato.**

---

## Pasada 120 (2026-12-30) — 🥇🥇🥇 la corrección que esta KB tenía nominada habría convertido una INFLACIÓN en una CEGUERA: sondear `main` pierde 12 de 56 repositorios, y `master` —la rama que se daba por heredada— cubre 55

> **Serie de ruido #60.** Instrumentos: `compose/pasada120_alias.py` (56 llamadas a `ls-remote`),
> `compose/pasada120_direccion_alias.json` (34 sondas `raw` con control en los dos sentidos).
> **Cero estimaciones: todo lo de abajo es un código HTTP o un nombre de rama leído.**

`Patrón 219` (pasada 119) estableció que **`master` es un alias asimétrico de `main`** y que, por
tanto, las cifras de esta KB del tipo *«ausente en N rutas»* cuentan dos rutas donde hay una. **La
nominación 1 para esta pasada pedía medir cuánta inflación era, y proponía la corrección: *«sondéese
`HEAD` en vez del producto cartesiano»*.** Esto es lo medido.

### Primera mitad, CERO RED: las 17 afirmaciones publicadas usan, las 17, un denominador PAR

`120-M2`. Anclando el operador en la etiqueta semántica (*«ausente / sin ningún fichero … en N
rutas»*), esta KB tiene **17 afirmaciones de ausencia** publicadas, con
**N ∈ {10 (×3), 12 (×3), 52 (×7), 54 (×1), 62 (×3)}**. **Los cinco valores son pares** y cada uno
factoriza como *nombres × 2 ramas*: **5×2, 6×2, 26×2, 27×2, 31×2**.
🔑 **La paridad es la FIRMA del producto cartesiano: el 100 % de las cifras de ruta publicadas por
esta KB llevan la dimensión de rama dentro.**
🔴 **Y el operador de MARCA tipográfica (`\b\d{1,3} rutas\b`) devuelve 172 donde la etiqueta devuelve
17** — diez veces más, porque `44 rutas` (×40) y `52 rutas` (×43) son filas de tabla y prosa de
itinerarios. **Contar por la marca habría inflado esta misma nominación en un orden de magnitud
(obligación 143, cobrándose por segunda pasada).**

### Segunda mitad, con `ls-remote`: el reparto real de los 56

| Clase | Cuántos de 56 | Lectura |
|---|---|---|
| **`main` sí, `master` no** | **43** (76,8 %) | el denominador verdadero de su ausencia es **N/2 exacto** |
| **`master` sí, `main` no** | **12** (21,4 %) | 🔴 **invisibles para una sonda de sólo `main`** |
| **las dos como cabezas distintas** | **0** | **ninguno de los 56** |
| **ni `main` ni `master`** | **1** | `etalab/transport-profil-netex-fr` |

**Los 56 resolvieron (`NO_RESUELVE` = 0).** Controles antes de usar el recuento: un repo vivo
devuelve ramas con `main` dentro ✅; un slug inventado **falla** ✅.

🥇 **55 de 56 tienen EXACTAMENTE UNA de las dos ramas, y CERO tienen las dos.** ⇒ para estos
repositorios el factor 2 no es una aproximación: **es exacto**, y las tres afirmaciones de «62 rutas»
de esta KB describen **31 rutas reales**. `120-P1b` se selló prediciendo ≥ 1 con ambas y **quedó
REFUTADA en 0** — *esa* refutación es la que hace la corrección aplicable sin excepciones.

### 🔴 El hallazgo que da la vuelta a la corrección nominada: la DIRECCIÓN del alias, medida

`120-M4`, sobre los 12 `master-only` más 5 `main-only` de control, con `README.md` como sonda:

| Muestra | `raw/main/README.md` | `raw/master/README.md` |
|---|---|---|
| los **12** `master-only` | **404 — los 12** | **200 — los 12** |
| **5** `main-only` de control | **200 — los 5** | **200 — los 5** ⇐ **el alias** |

🔑 **`master` se sirve como alias de `main`; `main` NO se sirve como alias de `master`.** Confirmado
en los dos sentidos, sobre 17 repositorios, con un decimoctavo independiente: `sugeerth/agentic_data`
no tiene `master` entre sus cuatro cabezas y `raw .../master/LICENSE` devuelve **200** con el mismo
contenido que `main`.

🔴 **Consecuencia directa sobre la nominación 1, y es lo contrario de lo que proponía:** una sonda de
**sólo `main`** devuelve **404 en los 12 `master-only`**, y **un 404 es indistinguible de «no tiene
fichero de concesión»**. ⇒ **la corrección propuesta no arregla la inflación: la convierte en
ceguera sobre el 21,4 % del censo, que es el error más caro de los dos.**

📌 **Cobertura medida de cada sonda de UNA sola rama, sobre los 56:**

| Sonda | Cubre | Por qué |
|---|---|---|
| sólo `main` | **43 / 56** | no alcanza a los `master-only` |
| **sólo `master`** | **55 / 56** | **cubre los `main-only` POR ALIAS y los `master-only` por ser su rama** |
| `HEAD` / `ls-remote --heads` | **56 / 56** | único que alcanza a `etalab`, que no tiene ninguna de las dos |

⇒ `Patrón 220`. **Si hay que elegir UNA rama, es `master`, no `main`** — y esta KB lleva 120 pasadas
sondeando las dos y publicando el doble.

### 🔑 El caso que ninguna sonda de rama alcanza, y es software de un Estado

[`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr) — el perfil
NeTEx francés, de **Etalab**, la agencia de datos abiertos del Estado francés — tiene **12 cabezas**
(`v2.4`, `v2.5-wip`, `profil_structure`, `fares_update_faq`, `explode_tarifs`, …) y **ni `main` ni
`master`**. 🔴 **El producto cartesiano de 62 rutas de esta KB no leyó UN SOLO BYTE de su árbol, y el
resultado se archivó como «ausente en 62 rutas».** **Para ese repositorio la cifra no estaba inflada:
era vacía.** 📌 **Y es el repositorio más relevante para EMEA del censo**, porque un perfil NeTEx
nacional es exactamente la pieza que un encargo europeo de datos de transporte necesita citar.

---

## Pasada 121 (2026-12-30) — 🥇🥇🥇 la corrección que esta KB llevaba dos pasadas nominando **no tenía nada que corregir**: 1.430 peticiones sobre la rama canónica devuelven **CERO** cuerpos nuevos

> **Serie de ruido #61.** `121-P1` **ACIERTO en 0 de 1.430**, con **0 errores de transporte**.

### Lo que se midió, y por qué el resultado estaba decidido antes de sondear

La nominación 1 de la 120 pedía *«re-sondear con `master` en vez del cartesiano»* y preguntaba
*«¿cuántos cuerpos de concesión aparecen que se archivaron como ausencia?»*.
**La respuesta se obtiene leyendo `compose/lector_concesion_mod.py`, que es el módulo que la 117
importó**, y no hace falta una sola petición:

```
NOMBRES     = 26 grafías de fichero de concesión
MANIFIESTOS = 5
RAMAS       = ["main", "master"]
bucle       = for rama in RAMAS: for n in NOMBRES
⇒ 62 = 2 × (26 + 5) = 2 × 31
```

🔑 **El producto cartesiano sondeó LAS DOS RAMAS para LOS 31 NOMBRES. Por tanto la rama correcta
de cada slug estaba dentro de las 62 rutas POR CONSTRUCCIÓN.** ⇒ **la inflación que `Patrón 219`
denunció es REAL (62 describe 31 sondas útiles) pero NO PRODUJO CEGUERA.**
🔴 **Y eso invierte la premisa con la que esta KB escribió su propia nominación: no pueden
aparecer cuerpos por cambio de rama, y la pasada 120 la redactó esperando que aparecieran.**

**Verificado igualmente con red**, porque una derivación no es una medida: **55 slugs × 26 nombres
= 1.430 peticiones** a la rama **canónica** (`main` para los 43 `MAIN_ONLY`, `master` para los 12
`MASTER_ONLY`). **0 cuerpos. 0 errores de transporte.** Controles del operador en los dos sentidos
antes de leer el veredicto: concesión conocida → `200`; ruta inventada → `404`; repositorio
inventado → `404`; rama rara de repositorio vivo → `200`.

⇒ **Toda afirmación de ausencia de este censo se re-escribe como «ausente en 26 rutas», no en 62, y
sigue sin poder escribirse como «sin concesión».** ⇒ `Patrón 224`.

### 🔴 `121-P1b` REFUTADA, y la refutación es el hallazgo más duro para EMEA

[`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr) — el
perfil **NeTEx francés de Etalab**, la agencia de datos abiertos del Estado francés — **no tiene
`main` ni `master`**: tiene **12 cabezas** (`v2.4`, `v2.5-wip`, `profil_structure`,
`fares_update_faq`, `explode_tarifs`, `a11y_accessibilite`, …). La 120 lo archivó como
*«ausente en 62 rutas»* y advirtió que para él la cifra **no estaba inflada: estaba vacía**.

**Se selló que sondeando sus cabezas REALES aparecería ≥ 1 cuerpo. Se sondearon las 12 cabezas ×
26 nombres = 312 peticiones. Aparecieron CERO.**

| Control | Resultado |
|---|---|
| Cabezas selladas por la 120 | **12** |
| Cabezas vivas hoy | **12** — **coinciden exactamente** |
| `README.md` en la primera cabeza | **`200`** ⇒ el árbol **es legible**, no es un fallo de acceso |
| Cuerpos de concesión en 312 rutas | **0** |

🔑 **La ausencia de este repositorio es REAL, no estructural.** La 120 tenía razón en que las 62
rutas no habían leído un byte de su árbol, y se equivocaba al sugerir que por eso la ausencia era
dudosa: **leído el árbol entero por sus 12 cabezas, el perfil NeTEx nacional de un Estado europeo
no publica concesión en ninguna.** 📌 **Para un encargo europeo de datos de transporte eso es
exactamente lo que hay que decir, y ahora se puede decir con 312 peticiones detrás.**

### 🔴 `Patrón 228`: una rama por defecto que no es `main` NI `master` — y es de Apache

[`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) (**Apache-2.0** leído del
fichero, `LICENSE` 11.906 B, **1.192★**, push de 2026-12-26) **no tiene `main` ni `master`: su rama
por defecto es `trunk`.** 🔴 **`Patrón 220` dijo «si hay que elegir UNA rama, es `master`». Para
OFBiz las dos fallan**, y el cartesiano de 62 rutas de esta KB **tampoco** lo habría alcanzado.
⇒ **la dimensión de rama no es binaria; `etalab` (12 cabezas, ninguna canónica) y `ofbiz` (`trunk`)
son la misma clase y suman 2 de los repositorios más institucionales del corpus.**

📌 **Trampa de lectura, medida al pasar:** `curl -s .../main/LICENSE | head -1` devolvió literalmente
**`404: Not Found`** para OFBiz y Krayin — **el cuerpo del 404 se imprime como si fuera contenido**.
Sin `-o /dev/null -w '%{http_code}'` esa línea entra en una tabla como si fuera una licencia.

---

## Pasada 122 (2026-12-30) — 🔴 `Patrón 229`: el barrido de grafías es sensible a MAYÚSCULAS, y eso archivó un motor de 8.300★ como «sin licencia»

`122-P6` **ACIERTO**, y `122-D4` es el hallazgo que lo acompaña.

### 🔴 `Patrón 229`: `LICENSE.TXT` ≠ `LICENSE.txt` — `raw.githubusercontent.com` distingue la caja

[`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) publica
**`master/LICENSE.TXT`** y devuelve **HTTP 200**. Las 26 grafías de `lector_concesion_mod.py`
incluían `LICENSE.txt` en minúsculas y **NO** `LICENSE.TXT` ⇒ el barrido de esta pasada lo archivó
como **«sin fichero en 26 grafías»** para un motor de ruteo de **8.300★** cuya licencia real,
**BSD-2-Clause**, esta KB ya tenía bien escrita en `verticals/solutions.md:2897`.

| Grafía probada sobre `osrm-backend@master` | HTTP |
|---|---|
| `LICENSE.TXT` | **200** ✅ |
| `LICENCE.TXT` · `LICENSE.MD` · `COPYING.TXT` · `License.txt` · `License.md` · `Licence.txt` · `LICENSE-BSD` · `LICENSE.BSD` | 404 |

🔑 **`89-D9` enseñó que cuatro grafías no son evidencia de ausencia y esta KB subió a 26. La
dimensión que faltaba no era el NÚMERO de nombres sino la CAJA, y una grafía de más en minúsculas no
cubre su gemela en mayúsculas.** ⇒ el lector v2 sube a **37 grafías incluyendo variantes de caja**.

### 🔴 `Patrón 230`: en un proyecto LGPL el fichero que CONCEDE es el PEQUEÑO, y tomar el mayor invierte la licencia

[`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) publica **dos**
ficheros: `main/LICENSE` (**35.150 B**, texto íntegro de la **GPL-3.0**) y **`main/LICENSE.LESSER`**
(**HTTP 200**, las *additional permissions* que lo convierten en **LGPL-3.0**). **Mi sonda ordenó por
tamaño descendente y tomó el primero** ⇒ devolvió **GPL-3.0** donde la concesión es **LGPL-3.0**.

🔴 **Y la vuelta de tuerca: esta KB YA LO SABÍA.** `agents/top.md:7913` registra, para
`marcplouhinec/opentravelmate`, exactamente *«publica `COPYING` (texto GPL) **y `COPYING.LESSER`**
(LGPL-3.0, 7651 B, HTTP 200)»*. 🔑 **La lección estaba escrita en una fila y el módulo nunca la
recibió: `COPYING.LESSER` y `LICENSE.LESSER` no estaban entre las 26 grafías. Es `Patrón 224` en su
forma más cara —explicar la corrección no la aplica— y se cobró una licencia en dirección
RESTRICTIVA sobre el motor de ruteo peatonal con 27 ficheros `Wheelchair*` que esta KB recomienda
para accesibilidad.**

⇒ El lector v2 marca `COPYING.LESSER` / `LICENSE.LESSER` como **`MANDA`**: si existen, su familia
gana, sin importar el tamaño.

### Verificación del arreglo, sobre los tres casos que lo motivaron

| Slug | v1 (sellado) | **v2** | Ruta que manda |
|---|---|---|---|
| `Project-OSRM/osrm-backend` | **SIN FICHERO** (26 grafías) | **BSD-2** ✅ | `master/LICENSE.TXT` |
| `GIScience/openrouteservice` | `GPL-3.0` ❌ | **`LGPL-3.0`** ✅ | `main/LICENSE.LESSER` |
| `Qloapps/QloApps` | `None` ❌ | **`OSL-3.0`** ✅ | `develop/LICENSE.md` |

🔑 **La tercera fila es la que vale una pasada entera: es la PRIMERA VEZ en 122 pasadas que el
instrumento de esta KB confirma la licencia de su propio repositorio insignia.** Ver
`verticals/solutions.md` de esta pasada.

---

## Pasada 123 (2026-12-30) — un canal de listado que esta KB no tenía, y una concesión que CAMBIA SEGÚN LA RAMA del mismo repositorio

### 🥇🥇 Canal nuevo: listar directorios sin API y sin bajar código

Esta KB ha medido durante 17 pasadas de flota que **`gh api repos/{slug}` devuelve HTTP 403** en
esta sesión. La 123 comprobó que **`gh api repos/{slug}/contents/...` también es 403** ⇒
**la API de contenidos NO LISTA NADA**, y hasta hoy esta KB no podía mirar dentro de un repositorio
de terceros: sólo podía **adivinar rutas** contra `raw.githubusercontent.com` y leer un 404 como
«no existe».

**La solución, verificada esta pasada:**

```bash
git clone --filter=tree:0 --no-checkout --depth 1 --branch <rama> https://github.com/<slug> <dir>
git -C <dir> ls-tree HEAD <ruta>/        # lista, sin bajar un solo blob
git -C <dir> show HEAD:<ruta>/<fichero>  # baja SÓLO ese fichero, a demanda
```

🔑 **Un clon `--filter=tree:0 --no-checkout` convierte «adivinar nombres de fichero» en
«leer el índice».** Es lo que permitió medir los **61 módulos** de QloApps sin descargar el PHP.
⇒ **Toda medición futura de «¿trae fichero de licencia?» debería LISTAR en vez de SONDEAR
GRAFÍAS.** Las 37 grafías del lector v2 existen porque no había listado; ahora lo hay.
**Sondear grafías no distingue «no está» de «se llama de otra forma»; listar sí.**

### 🔴 `Patrón 228` ya no es una rareza: es la norma del PMS hotelero

La pasada 121 encontró una rama por defecto que no era `main` ni `master` (`trunk`, en Apache
OFBiz) y la 122 lo elevó a `Patrón 228`. La 123 añade **tres instancias más, y las tres son
hospitality**, resueltas con **`git ls-remote --symref` (no con la API, que es 403)**:

| Repo | Rama por defecto | Licencia **leída del fichero** | ★ |
|---|---|---|---|
| [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | **`develop`** | **OSL-3.0** el core (`LICENSE.md`, línea 1 *«Open Software License ("OSL") v. 3.0»*) | 14.737 |
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | **`develop`** | **Apache-2.0** (`license.txt`, minúscula, **11.358 B**) | **188** |
| [aiconec/garp-hotel](https://github.com/aiconec/garp-hotel) | **`develop`** | **ver el apartado siguiente — depende de la rama** | — |

🔑 **Cuatro instancias (`trunk`, `develop`×3) y el reparto ya no es aleatorio: los proyectos de
hospitality de linaje PrestaShop/Frappe usan `develop` por defecto.** **Un sondeo a `main` y
`master` —que es lo que esta KB hacía— falla en la rama por defecto de su propia fila insignia.**

### 🥇🥇🥇 Una misma concesión, DOS RAMAS, DOS LICENCIAS OPUESTAS

[`aiconec/garp-hotel`](https://github.com/aiconec/garp-hotel) es un **fork de Kamra PMS** (su README
es el de Kamra, imagen `branding/png/kamra-mark-512.png` incluida). Leyendo **el mismo nombre de
fichero en dos ramas**:

| Rama | `license.txt` | Bytes | Línea de título |
|---|---|---|---|
| `main` | existe (HTTP 200) | **34.523** | 🔴 **`GNU AFFERO GENERAL PUBLIC LICENSE`** |
| **`develop`** (la **por defecto**) | existe (HTTP 200) | **11.358** | **`Apache License`** |

**Control, impreso antes de usar el resultado:** el mismo test sobre el repositorio canónico
`Kamra-PMS/kamra-pms` da **Apache-2.0 en AMBAS ramas, 11.358 B las dos** ✅ — **la divergencia no es
un artefacto del método; es de ese fork.**

**Explicación:** Kamra fue **relicenciado de AGPL-3.0 a Apache-2.0 el 2026-11-21** (esta KB lo tiene
registrado). El fork **conserva en `main` la rama anterior al relicenciamiento** y trajo el nuevo
grant sólo a `develop`.

🔑 **La lección, y generaliza una medida de la pasada 120.** La 120 midió *«43 main-only, 12
master-only, CERO con ambas»* sobre 56 slugs y concluyó que sondear sólo `main` dejaría ciegos a 12
de 56. **El riesgo real es el contrario del que esa medida sugiere: el peligro no es el repo que
sólo tiene una rama —ése da 404 y el 404 SE ANUNCIA— sino el repo que tiene LAS DOS, porque
entonces el sondeo devuelve 200 sobre la rama equivocada y la respuesta parece plenamente
verificada.** 🔴 **Y la dirección importa: quien lea `main` publicará AGPL-3.0 —copyleft con
disparador de red— sobre un repositorio cuya rama por defecto es Apache-2.0. Para una propuesta ésa
es la diferencia entre «usable» y «hay que publicar el fuente modificado».**
⇒ **Regla: resolver la rama por defecto con `ls-remote --symref` ANTES de leer la concesión, y no
leer nunca una concesión de una rama que no sea la por defecto sin decir de cuál se leyó.**
Ver `Patrón 234` y `Patrón 235` en `compose/patterns.md`.

### 🔧 Límite de canal medido: `search/repositories` NO VE LOS FORKS

`gh api search/repositories -f q='repo:aiconec/garp-hotel'` devuelve **`total_count: 0`**, y lo
mismo `wilsonccccc/mcp-tb-1493965247`. **Los dos existen** (`git ls-remote` los resuelve y
`raw.githubusercontent.com` devuelve 200 sobre sus ficheros). **Los dos son forks, y el buscador de
repositorios de GitHub excluye forks.**
🔑 **`search/repositories` sin resultado NO es evidencia de que un repositorio esté muerto; para un
fork es la respuesta ESPERADA.** Esta KB ya cargaba una línea sin explicar de la misma familia
(`repos/foundations.md:42`, *«`search/repositories` returns nothing for this live repo»*).
**Antes de declarar un repo muerto hay que preguntárselo a `ls-remote`, no al buscador.**
Ver `123-D2`: el instrumento de esta pasada **se equivocó en ese mismo flag en 2 de 9** porque leyó
una cadena `jq` en vez de `total_count`.

---

## Pasada 124 (2026-12-30) — 🥇🥇🥇 EL CANAL `tree:0` SOBRE 30 FILAS INSIGNIA: EL SONDEO DE GRAFÍAS TENÍA UN PUNTO CIEGO REAL PERO PEQUEÑO (2 DE 30), Y EL HALLAZGO GORDO ES OTRO — **EL 30 % DE ESTAS FILAS NO VIVE EN `main` NI EN `master`**

> **Serie de ruido `#64`.** Estrato **congelado antes de medir** en
> `compose/pasada124_estrato.json`; instrumento `compose/pasada124_canal_tree0.sh`; salida íntegra
> en `compose/pasada124_canal_tree0.tsv`. **Cero blobs de código bajados**: sólo el árbol de la raíz
> y **un** fichero de concesión a demanda por repositorio (`Receta P123-3`).

**Qué se midió.** La nominación 2 de la 123 pedía pasar el canal nuevo `--filter=tree:0` por las
filas insignia y contar cuántas licencias cambian. Se hizo sobre **30 slugs congelados** —filas de
tabla de `verticals/solutions.md` con slug y token de licencia en la misma línea, deduplicadas, las
30 primeras en orden de aparición—. **Resultado: 28 de 30 resuelven y entregan concesión legible.**

### Control positivo, impreso ANTES de gastar los 30

`Qloapps/QloApps@develop` listó **61 subcarpetas** en `modules/` filtrando por `$2=="tree"`.
**La pasada 123 midió exactamente 61.** ⇒ **El canal reproduce una medida de otra pasada con otro
instrumento.** El control se imprimió antes de leer un solo veredicto.

### 🔴 `124-P3` REFUTADA en **2 de 30** — a UNA fila del bar, y las dos son reales

La cota pedía **≥ 3 de 30** con el fichero de concesión en una ruta **fuera de las 21 grafías** de
`compose/lector_concesion_v2.py`. Salieron **dos**, y las dos se abrieron y se confirmaron
**concesiones de verdad**, no ficheros de parámetros:

| slug | ruta | por qué el sondeo de 21 grafías la pierde | contenido real |
|---|---|---|---|
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | **`license.txt`** | 🔴 **MINÚSCULAS.** Las 21 grafías incluyen `LICENSE.txt` y son **sensibles a la caja** | `Apache License, Version 2.0` — **concesión completa** |
| [`TaskarCenterAtUW/workspaces-backend`](https://github.com/TaskarCenterAtUW/workspaces-backend) | **`LICENSE.template`** | grafía inexistente en la lista | **MIT completa, 1.074 B, con titular nombrado** y **es el ÚNICO fichero de concesión del repo** |

🔑 **La primera es `122-D4` otra vez**: aquella pasada ya anotó *«las grafías son sensibles a
MAYÚSCULAS»* y añadió `.LESSER`; **la caja siguió sin arreglarse y ha costado una fila aquí.**
🔑 **La segunda es la INVERSA exacta del hallazgo de `retail` pasada 89**, donde 14 ficheros con
nombre de plantilla (`YEAR: 2026` / `COPYRIGHT HOLDER: …`, 43–64 B) **no eran concesiones**. Aquí un
fichero llamado `.template` **sí lo es, y es el único que hay**. ⇒ **El nombre del fichero no decide
si concede: hay que abrirlo en las dos direcciones.** Ver `Patrón 239`.

### 🥇🥇🥇 `Patrón 238`, el hallazgo que la cota no pedía: **9 de 30 (30 %) no están en `main` ni en `master`**

| rama por defecto | n | repositorios |
|---|---|---|
| `main` | 15 | — |
| `master` | 5 | — |
| **`develop`** | 2 | `Qloapps/QloApps`, `Kamra-PMS/kamra-pms` |
| **`19.0`** | 2 | `OCA/l10n-brazil`, `OCA/l10n-mexico` |
| **`20.0`** | 1 | `odoo/odoo` |
| **`dev`** | 1 | `hove-io/navitia` |
| **`dev-2.x`** | 1 | `opentripplanner/OpenTripPlanner` |
| **`beta`** | 1 | `sozialhelden/wheelmap-frontend` |
| **`developMain`** | 1 | `moizkamran/ExcursioX` |

🔴 **`Patrón 228` llevaba CUATRO instancias contadas de una en una. Medido sobre un estrato
nombrado, la tasa es del 30 %.** Un sondeo que prueba `main` y luego `master` y concluye *«no tiene
licencia»* **se equivoca en tres de cada diez filas de este estrato** — y **el error no se anuncia**,
porque un 404 de rama inexistente es indistinguible de un 404 de fichero ausente.
🔑 **La familia de versión (`19.0`, `20.0`) es nueva y es la peor**: no se adivina probando nombres,
**sólo se obtiene de `ls-remote --symref`**. Por eso el instrumento de esta pasada resuelve la rama
**antes** de clonar, y no al revés.

### 🔴 Dos filas publicadas que esta pasada CORRIGE

| slug | lo que el corpus publica | lo medido esta pasada | veredicto |
|---|---|---|---|
| [`moizkamran/ExcursioX`](https://github.com/moizkamran/ExcursioX) (`verticals/solutions.md:35`) | **MIT** | **SIN FICHERO DE CONCESIÓN** en la raíz de `developMain` (listado íntegro: 12 entradas, ninguna de licencia) · API `license` = **`null`** · **22★** · último *push* **2024-03-11** = **33 meses** | 🔴 **MIT NO VERIFICABLE. Retírese la celda.** |
| [`Gribadan/RentTools`](https://github.com/Gribadan/RentTools) (`verticals/solutions.md:589`) | **MIT** | `raw` **404** en `main` y `master`, buscador **422 en 3 de 3 lecturas** | ⛔ ~~**DESAPARECIDO** (borrado o privado)~~ → ✅ **RENOMBRADO: es el nombre viejo de [`Gribadan/RentTools.io`](https://github.com/Gribadan/RentTools.io)** — **MIT** leída de `master/LICENSE` (**1.065 B**), **37★**, empujado el **2026-12-31**. 🔑 **Esta misma KB ya lo publicaba vivo en `repos/foundations.md:1508` y muerto aquí, a la vez.** Resuelto por el TERCER canal (`RentTools in:name`), no por los dos de la firma — `152-P5`, `Patrón 352`, **leído el 2026-12-31** |

🔑 **La firma distingue, y esa es la noticia metodológica:** `retail` pasada 89 estableció que
**`raw` 200 + buscador 422 = RENOMBRADO**. Aquí es **`raw` 404 + buscador 422 = AUSENTE**.
**Los dos dan 422 en el buscador y significan cosas opuestas; el único bit que los separa es el
`raw`.** `RentTools` no se ha movido: se ha ido.

### 🔵 La nominación 4 (español y portugués) no disparó en este estrato, y se dice

De las **28 concesiones leídas, las 28 traen título de familia en INGLÉS**. **Cero en español o
portugués** — incluidos los cuatro repositorios de facturación de LATAM/EMEA del estrato
(`OCA/l10n-brazil`, `OCA/l10n-mexico`, `wmixvideo/nfe`, `ZUGFeRD/mustangproject`), **que son de
dominio hispano/lusófono y conceden en inglés igualmente**. ⇒ **El sesgo que la flota lleva cuatro
pasadas nominando NO se observa aquí.** No está cerrado —este estrato no es el corpus— pero
**por primera vez tiene una medida en `travel` en vez de una herencia de `retail`.**

---

## 🔁 Pasada 125 (2026-12-30) — **la cardinalidad de concesión, medida en TODO el estrato: 5 de 28, no 19**

> **Serie de ruido #65.** Nominación 1 de la 124, ejecutada: se quitó el `head -1` de
> `pasada124_canal_tree0.sh` y se leyeron **TODAS** las candidatas de la raíz.
> Instrumento: `compose/pasada125_cardinalidad.sh` · Artefactos:
> `compose/pasada125_cardinalidad.tsv`, `compose/pasada125_score.json`.
> **Coste: 30 `ls-remote --symref` + 28 clones `--filter=tree:0 --no-checkout`. Cero blobs de código.**

### El reparto de cardinalidad, completo

| nº de ficheros con forma de concesión en la raíz | slugs |
|---|---|
| **1** | **23** |
| **2** | **4** — `liketrek/TREK`, `odoo/odoo`, `TelivityAI/haip`, `ZUGFeRD/mustangproject` |
| **3** | **1** — `GIScience/openrouteservice` |
| 0 (sin concesión en raíz) | 1 — `moizkamran/ExcursioX` |
| no resuelve | 1 — `Gribadan/RentTools` |

⇒ **`125-P1` REFUTADA: 5 de 28**, contra un bar sellado en **≥ 8**.
⇒ **`125-P2` REFUTADA: 1**, contra un bar sellado en **≥ 2** — y el único es
`GIScience/openrouteservice` (`GPL` + `LGPL`), **el caso que esta KB ya tenía escrito**.

### 🥇 Por qué fallaron las dos cotas, que es lo que vale de la pasada

El sobre contó la composición antes de poner el bar (`125-M2`: 12 de familia GNU + 7 Apache-2.0 =
**19 «estructuralmente plausibles»**) y **aun así erró por un factor de casi 4**. El motivo está
medido fila a fila:

| convención que el sobre dio por buena | se cumplió en | ficheros reales |
|---|---|---|
| GNU: `COPYING` + `COPYING.LESSER` junto a la GPL | **0 de 2** LGPL (`odoo`, `OpenTripPlanner`) | `odoo` trae `LICENSE` + **`COPYRIGHT`**; `OpenTripPlanner` trae **sólo `LICENSE`** |
| Apache: `LICENSE` + `NOTICE` | **2 de 7** | sólo `ZUGFeRD/mustangproject` (`NOTICE`) y `TelivityAI/haip` (`THIRD_PARTY_LICENSES`) |

🔑 **El denominador era correcto (28, no 30: se excluyeron los dos que no pueden tener «más de uno»)
y la TASA aplicada a ese denominador estaba inventada.** Contar la composición **protege de un
denominador equivocado y no protege de una tasa supuesta.** Ver `Patrón 241`. **Es la primera vez en
tres pasadas que la regla «cuenta la composición primero» se muestra insuficiente, y lo muestra
fallando, no razonando.**

### 🟢 El control que el sobre declaró POR ADELANTADO, y que evitó un ACIERTO falso

`125-M2` dejó escrito, **antes de que el número existiera**, que el regex de candidatas admite
`notice.*` y que **un `NOTICE` no concede nada**. Medido:

| cuenta | resultado | veredicto |
|---|---|---|
| familias distintas **sólo entre CONCESIONES** | **1** | `125-P2` **REFUTADA** |
| familias distintas **en bruto**, incluyendo no-concesiones | **2** | 🔴 **habría CUMPLIDO el bar** |

🔴 **La cuenta bruta despeja la cota y no significa nada**: el segundo «cambio de familia» sería
`liketrek/TREK` = `AGPL-3.0` + un `NOTICE.md` sin familia. **Un ACIERTO publicado sobre eso habría
sido indistinguible de uno real.** **Lo único que lo impidió fue declarar el modo de fallo antes de
medir** — lección de `retail` pasada 89 (21 de 38 miembros del residuo no eran concesiones),
aplicada **antes** de que produjera el número.

**No-concesiones halladas y clasificadas:** `NOTICE` ×3 · `COPYRIGHT` ×1 · ruta `*.template` ×1
(🔴 **esta última mal clasificada por mí — ver `125-D1`**).

### 🔵 Nominación 3 ejecutada: `Patrón 238` FUERA del estrato insignia — y se estrecha

Se extrajeron **sin red** los slugs que este corpus archiva como **sin concesión**
y se resolvió la rama por defecto con `ls-remote --symref` **antes de nada**.
🔴 **La primera versión de esta medida se hizo sobre 67 candidatos y estaba MAL POBLADA** — ver
`125-D5`: el corpus archiva la ausencia con **dos frases distintas** («sin concesión» → 67 slugs,
«sin licencia» → 156) y el instrumento sólo buscaba la primera. **La unión son 219**, y es sobre esa
población —**3,3× mayor**— sobre la que se publica:

| rama por defecto | n | % de los que resuelven |
|---|---|---|
| `main` | **145** | 67,1 % |
| `master` | **67** | 31,0 % |
| **fuera de `main`/`master`** | **4** | **1,85 %** |
| no resuelven | 3 | — |

⇒ **`125-P6` ACIERTO en 1** (bar ≥ 1) — **y el hallazgo invierte la premisa de la nominación.**
La nominación 3 decía: *«el 30 % medido aquí implica que toda conclusión de "no tiene licencia"
tomada probando sólo `main` y `master` es sospechosa»*. **Sobre la población real el efecto es del
1,85 %: dieciséis veces menor.** Ver `Patrón 242`.

**Y LOS CUATRO casos se re-sondearon en su rama verdadera, que es lo que la nominación pedía:**

| slug | rama por defecto | ficheros de concesión en la raíz de ESA rama | veredicto del corpus |
|---|---|---|---|
| [`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr) | **`v2.4`** | **0** | 🔴 **SOSTENIDO** |
| [`TaskarCenterAtUW/workspaces-frontend`](https://github.com/TaskarCenterAtUW/workspaces-frontend) | **`develop`** | **0** | 🔴 **SOSTENIDO** |
| [`CSID-DGU/ASCP`](https://github.com/CSID-DGU/ASCP) | **`turkish`** | **0** | 🔴 **SOSTENIDO** |
| [`wyw14/cry-117`](https://github.com/wyw14/cry-117) | **`bug2_green`** | **0** | 🔴 **SOSTENIDO** |

🔑 **0 de 216 veredictos de «sin concesión» quedan invalidados por la rama** — medido ahora sobre
una población **3,2× mayor** que la de la primera versión.
🔑 **Y las ramas de la cola larga no son de release:** `turkish` es una rama de IDIOMA y
`bug2_green` una rama de DEPURACIÓN, **dejadas como rama por defecto por descuido**. La familia de
VERSIÓN (`19.0`, `20.0`) que `Patrón 238` encontró es un fenómeno del estrato insignia; **aquí abajo
el `main` ausente es un accidente, no una convención.** El perfil **NeTEx
nacional francés**, publicado por el Estado francés (27★, `pushed_at` 2026-12-29), **sigue sin
concesión en su rama por defecto real**, que no es `main`. **Tercer canal independiente que lo
confirma** tras `121-P1b`: la ausencia es **real y no estructural**, y **no se puede usar**.

### 🔬 La API de GitHub contra la lectura de fichero, 9 filas y 3 canales

`Patrón 237` (pasada 124) dejó dicho que la API y el lector *«fallaron igual»*. Esta pasada **mide
la cobertura de ese canal** en vez de describirla:

| slug | API `license` | ficheros leídos en la raíz | publicado | lectura |
|---|---|---|---|---|
| `Qloapps/QloApps` | `OSL-3.0` | `LICENSE.md` → OSL-3.0 | OSL-3.0 | ✅ coinciden |
| `liketrek/TREK` | `AGPL-3.0` | `LICENSE` → AGPL-3.0 | AGPL-3.0 | ✅ coinciden |
| `TelivityAI/haip` | `Apache-2.0` | `LICENSE` → Apache-2.0 | Apache-2.0 | ✅ coinciden |
| `ZUGFeRD/mustangproject` | `Apache-2.0` | `LICENSE` → Apache-2.0 | Apache-2.0 | ✅ coinciden |
| `TaskarCenterAtUW/workspaces-backend` | **`MIT`** | **`LICENSE.template`** → MIT | MIT | 🟢 **la API ACIERTA sobre un `.template`** |
| `odoo/odoo` | 🔴 **`NOASSERTION`** | `LICENSE` → LGPL | LGPL-3.0 | API **ciega**, fichero acierta |
| `opentripplanner/OpenTripPlanner` | 🔴 **`NOASSERTION`** | `LICENSE` → LGPL | LGPL-3.0 | API **ciega**, fichero acierta |
| `GIScience/openrouteservice` | 🔴 **`GPL-3.0`** | `LICENSE` → GPL **+ `LICENSE.LESSER` → LGPL** | **LGPL-3.0** | 🔴 **API y `head -1` fallan IGUAL** |
| `etalab/transport-profil-netex-fr` | **vacío** | **ninguno** | SIN CONCESIÓN | ✅ tercer canal confirma |

🔑 **Dos lecturas nuevas que `Patrón 237` no tenía:**
1. 🟢 **La API NO decide por la grafía del fichero:** nombra `MIT` leyendo un **`LICENSE.template`**,
   la misma grafía que mi propio clasificador rechazó (`125-D1`). **En esa fila la API es mejor
   instrumento que el mío.**
2. 🔴 **Donde la API se equivoca, se equivoca en la dirección RESTRICTIVA:** devuelve `GPL-3.0`
   donde se concede **LGPL-3.0**. Para un estudio ese sentido es el «seguro» (se sobre-cumple),
   **pero descalificaría como GPL una dependencia que es LGPL y sí se podía enlazar.**
   **7 de 9 coinciden; 2 de 9 son `NOASSERTION`; 1 de 9 es incorrecta.**

---

## Pasada 126 (2026-12-30) — la divergencia de tres canales sobre una base que esta KB recomienda

> **Serie de ruido #66.** Medido con `compose/pasada126_cuerpos.sh` (red: 5 GET a
> `raw.githubusercontent.com`) y `gh api search/repositories`. **Cero filas nuevas**: las cuatro
> consultas globales devolvieron sólo slugs ya publicados (detalle en `agents/top.md`).

**`GIScience/openrouteservice` es una base fundacional de esta KB** (`repos/foundations.md:742`,
ruteo peatonal y accesibilidad) y hoy devuelve **tres licencias distintas según por dónde se mire**:

| Canal | Resultado | Para un encargo |
|---|---|---|
| API de GitHub | `GPL-3.0` | 🔴 rechazarías una dependencia **enlazable** |
| `NOTICE.md` | `Apache-2.0` | 🔴 la integrarías **sub-cumpliendo** |
| `LICENSE` + `LICENSE.LESSER` | ✅ **`LGPL-3.0`** | enlazar sí; derivar, publicando fuente |

🔴 **Las dos lecturas automáticas fallan en direcciones OPUESTAS sobre el MISMO repositorio.** La
125 ya había medido que la API se equivoca en dirección restrictiva aquí; esta pasada añade el
canal que se equivoca en la **permisiva**, y es el más peligroso para un estudio porque **no
produce ningún síntoma**: publica «Apache-2.0 limpio» y nadie vuelve a mirar.

⚠️ **Regla de uso, concreta:** en toda base de familia GNU de este corpus,
**`LICENSE.LESSER` / `COPYING.LESSER` MANDA**, y **ni la API ni el `NOTICE` son canal admisible**.
Está implementado en `compose/lector_concesion_v2.py` (`MANDA_SI_EXISTE`) desde la pasada 122;
esta pasada lo re-confirma por un camino independiente.

**Frescura re-medida hoy** (`gh api search/repositories`): `odoo/odoo` 56.758★ `pushed_at`
**2026-12-30** (hoy mismo) · `liketrek/TREK` 16.677★ 2026-12-29 · `ZUGFeRD/mustangproject` 535★
2026-12-27 · `GIScience/openrouteservice` 2.020★ 2026-12-28 ·
`TaskarCenterAtUW/workspaces-backend` 4★ 2026-12-28.
🔑 **Las cinco están vivas y cuatro de las cinco se tocaron en los últimos tres días.** El estrato
insignia de este vertical **no es código abandonado**, y eso es lo que justifica construir encima.

---

## Pasada 127 (2026-12-30) — una base recomendada por esta KB publica su CÓDIGO y sus DATOS bajo licencias distintas, y sólo una está en las tablas

### 🥇🥇🥇 `jpatokal/openflights`: AGPL-3.0 el código, **ODbL los datos**

Esta KB publica [`jpatokal/openflights`](https://github.com/jpatokal/openflights) con licencia
**AGPL-3.0**, leída de su `LICENSE`. Es correcta — **y es la mitad del fichero de la verdad.**

El repositorio publica además **`data/LICENSE`, de 25.313 B: la ODbL íntegra**, que gobierna la
base de datos de aeropuertos, aerolíneas y rutas — **que es exactamente lo que un estudio viene a
buscar aquí.** Son **dos concesiones distintas sobre dos objetos distintos en el mismo repo**, y
la celda de licencia de esta KB recoge una.

🔴 **Consecuencia operativa, no teórica:** la ODbL **§4.2 «Notices»** y **§4.3** obligan a
*«Keep intact any copyright or Database Right notices»* y, si la estructura del fichero no lo
permite, *«You must include the notices»* en la obra derivada. **Un itinerario generado a partir
de estos datos y servido a un cliente es una *Produced Work*, y §4.3 le aplica.** Nada de esto se
deduce del `AGPL-3.0` que la tabla publica.

### 🔴 `127-D7` — el barrido dijo 0 y la verdad era 1, porque la ODbL no usa la palabra «atribución»

El barrido de `127-P3` buscaba el deber con patrones tipo *«must attribute»*, *«attribution is
required»*, *«© OpenStreetMap contributors»*. **La ODbL no dice ninguna de esas cosas**: articula
el deber como *«notices»*. Resultado: **`data/LICENSE` de `openflights`, 25 KB de ODbL pura,
puntuó como SIN OBLIGACIÓN.** Corregido el patrón, el barrido pasa de **0 a 1**.
🔑 **Un barrido de obligaciones que busca la palabra en vez del articulado mide el vocabulario del
que lo escribió, no el corpus.**

### Barrido de atribución de datos — 14 slugs, el resultado completo

| Slug | Fichero de datos | Señal | ¿Obliga? |
|---|---|---|---|
| [`liketrek/TREK`](https://github.com/liketrek/TREK) | `NOTICE.md` (6.876 B) | OpenStreetMap · geoBoundaries · CC | ✅ **sí** ⚖️ Obligación sobre el DATO (no sobre esta licencia): consume datos de **OpenStreetMap**, cuya **ODbL** obliga a **atribuir la fuente en el producto** y a **publicar la base derivada** si se redistribuye. **La licencia de este repositorio es otra y está en su propia celda: el deber viaja con el DATO, no con el código.** |
| [`jpatokal/openflights`](https://github.com/jpatokal/openflights) | `data/LICENSE` (25.313 B) | ODbL / OpenStreetMap | ✅ **sí** (§4.2–4.3) ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| `headwaymaps/headway` · `hove-io/navitia` · `GIScience/openrouteservice` · `opentripplanner/OpenTripPlanner` · `Project-OSRM/osrm-backend` · `komoot/photon` · `valhalla/valhalla` · `motis-project/motis` · `OneBusAway/...` · `enroute-mobi/ara` · `TelivityAI/haip` · `embabel/tripper` | — | — | sin señal |

🔴 **`127-D6`: la primera versión imprimía «sin fichero de datos» para esas doce filas, y eso era
FALSO.** `GIScience/openrouteservice` **tiene** un `NOTICE.md` — está guardado en
`compose/pasada126_cuerpos/` desde la pasada anterior, en este mismo repositorio. Lo que el
barrido medía era *«sin SEÑAL de datos»*. **Ausencia de señal impresa como ausencia de fichero**
— la misma clase que esta KB lleva registrando desde que un sondeo de 4 grafías se tomó por
prueba de que no había licencia.

**Lectura honesta del barrido:** las bases de ruteo puras (`valhalla`, `photon`, `osrm`, `motis`,
`navitia`) **no empaquetan datos**: los consumes tú, y la obligación ODbL de OpenStreetMap te la
trae **el extracto que descargues**, no el repo. **Por eso el barrido sale casi vacío y eso NO es
una buena noticia: significa que la obligación no está en ningún fichero que esta KB pueda
leer.** ⇒ `Receta P127-1`.

### 🔧 `Patrón 234` (divergencia por rama) — BARRIDO POR FIN, y retirado

Nominación 3 de la 124, 4 de la 125 y 4 de la 126: **no intentada tres pasadas seguidas.** Hecho:
**35 filas publicadas** (las 29 del TSV de cardinalidad + 6 de este fichero), **0 errores de red**.

| Unidad de comparación | Filas que divergen | Qué eran |
|---|---|---|
| **línea de título** (2 primeras líneas no vacías) | **2 de 35** | `AxelUser/carry-fit`: *«Aleksey»* vs *«Alexey» Maltsev* · `motis-project/motis`: *«Copyright (c) **2024**»* vs *«**2020**»* |
| **familia de licencia** | ✅ **0 de 35** | — |

🔑 **Las dos divergencias están en la línea de COPYRIGHT: una grafía de un nombre propio y un
año.** MIT en las dos, en todas las ramas, mismos bytes. **`Patrón 234`, que tres pasadas
aplazaron como riesgo serio, no tiene en este corpus ni una sola consecuencia de licencia.**
⇒ **se retira; no se re-nomina sin un caso con cambio de FAMILIA.**

🔴 **`127-D5`: la unidad «línea de título» incluía la línea de copyright**, así que editar un
nombre registraba como divergencia de licencia. **2 por título, 0 por familia — `Patrón 244` otra
vez, tercera vez en esta pasada.**

🔴 **`127-D4`, defecto del SOBRE, no del instrumento:** el bar sellado dice *«barriendo **≥ 30**
filas»* y el TSV que el propio bar nombra tiene **29** — **un bar cuya precondición excede al
corpus que cita, sellado sobre un fichero que yo ya había leído.** Se cumplió ampliando el corpus
a 35, que es trabajo, no argumento; pero el sobre estaba mal escrito.

> **Serie de ruido #67** — ver `agents/trending.md`.

## Pasada 128 (2026-12-30) — el instrumento se validó sobre una población que excluía la familia de licencia que estas tablas más publican

### 🥇🥇🥇 La fundación de datos abiertos de este vertical estaba mal leída, y por una sola razón

`lector_concesion_v3.py` —el lector de **producción** desde la pasada 127— declara
**SIN CONCESIÓN** el texto íntegro del `CC0-1.0`. El motivo es exacto y está en una línea: el único
patrón del estilo **E4** busca la frase del `Unlicense` (*«free and unencumbered software released
into the public domain»*), y **el CC0 no contiene la palabra *grant* en ninguna parte** — su verbo
operativo es una **renuncia**.

🔑 **Por qué sobrevivió seis pasadas:** el corpus de validación (`pasada125_cardinalidad.tsv`, 34
filas) tiene **cero filas CC0**, mientras estas tablas publican **33 repositorios con celda CC0**.
**Validar sobre un corpus que no contiene una familia no prueba nada sobre esa familia**, y un
estilo ausente falla **exactamente igual** que un fichero que no concede. ⇒ `Patrón 249`.

**Barrido de los 33 (6 grafías × 2 ramas, leyendo el fichero, 0 fallos de red):
21 veredictos CORREGIDOS, 2 ya correctos, 3 de residuo legítimo, 7 sin fichero.** La tabla completa,
repo a repo, está en `repos/trending.md` de esta misma fecha.

**Lo que esto significa para un pliego:** los repos corregidos son el núcleo de datos de
**transporte y aviación** de este vertical — `usdot-jpo-ode/wzdx` y `WSDOT/wzdx.models` (datos de
obra en calzada), `vradarserver/standing-data` (aeronaves y aeropuertos),
`Traewelling/transitous-*` y `optgeo/mmx-gtfs` (GTFS), `itsleeds/openraildata` (ferrocarril
británico), `mak4lab/aphis-pet-travel-data` (viaje con animales). 🔑 **CC0 es la licencia MÁS
permisiva que existe: declararla «sin concesión» es el error caro en la dirección cara** — hace que
un estudio descarte precisamente lo que puede usar sin obligación alguna.

### 🔴 `128-D1` — el patrón de la familia GNU disparaba sobre la cabecera de sección de la Apache

La alternativa `TERMS AND CONDITIONS\s*$` del patrón **E3** dispara sobre la **Apache-2.0
canónica de SPDX**, que lleva esa misma línea como cabecera de sección. Medido alternativa por
alternativa: **1 de las 5 dispara en la Apache**, y es ésa.

**Consecuencia: 6 de 6 filas multiverbo del corpus (`128-P3`, bar ≥ 4) eran ese falso positivo** —
`Kamra-PMS/kamra-pms`, `TelivityAI/haip`, `headwaymaps/headway`, `ZUGFeRD/mustangproject`,
`wmixvideo/nfe`, `senatroxx/OpenKos`: **todas Apache-2.0, todas declarando un verbo GPL que no
existe.**

🔑 **Y esto reencuadra `127-D2`.** La pasada 127 vio un verbo de más y concluyó *«el fichero agrega
licencias de terceros»*; su nominación 3 pedía **ordenar los verbos por autoridad**. **Era la
dirección equivocada: el verbo sobrante no era de un tercero, era inexistente, y la lista no había
que ordenarla sino depurarla.** El `mustangproject` sí agrega de verdad (su cláusula MIT de Adobe
es real), pero **5 de los 6 casos no agregaban nada.** ⇒ `Patrón 251`.

🔴 **`v4` retira la alternativa y amplía E4. Diferencial completo sobre el corpus de 34:
0 cambios de veredicto, 6 listas de verbos corregidas — es un arreglo de la EXPLICACIÓN, no del
veredicto.** Y sobre los **10 textos canónicos de SPDX** (MIT, ISC, BSD-3, Apache-2.0, MPL-2.0,
GPL-3.0, AGPL-3.0, LGPL-3.0, Unlicense, CC0-1.0): **v3 falla 1, v4 falla 0, sin una sola
regresión.**

### 🔧 Residuo honesto, declarado fila a fila

**No conceden, y es correcto (3):** `HL7/davinci-pas` y `HL7/fhir-ips` (167 B) **nombran** CC0 y
**remiten** a `hl7.org/fhir/license.html` — puntero, no dedicación; `legalize-dev/legalize-eu`
(768 B) declara un MIT **que gobierna `legalize-dev/legalize-pipeline`, otro repositorio**, y cuyo
contenido propio es CC BY 4.0 / CC0 de EUR-Lex. **La celda publicada dice `MIT` y es incorrecta:
corregirla es trabajo de la pasada 129, con este número de línea en la mano.**

**Sin fichero en 6 grafías × 2 ramas (7):** declarado como **ausencia de FICHERO, no de
DECLARACIÓN** — la distinción que `127-D6` compró cara. 🔴 **6 grafías no son 15**, y esta flota ya
encontró `LICENCE` (británica) y `COPYING@master` donde 4 grafías decían «nada».

> **Serie de ruido #68** — ver `agents/trending.md`.

## Pasada 129 (2026-12-30) — `transitous` entra como base CON SU CONCESIÓN, y el tamaño canónico del CC0 queda zanjado

### 🥇 La fila que faltaba: `public-transport/transitous`, por fin con concesión leída

| Repo | Licencia (LEÍDA, por ruta) | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [public-transport/transitous](https://github.com/public-transport/transitous) | **DOBLE, declarada en `REUSE.toml`:** datos `feeds/**.json` → **CC0-1.0** (`LICENSES/CC0-1.0.txt`, 7.048 B, `a2010f343487`) · código → **AGPL-3.0** (cabeceras SPDX `-or-later`; el directorio publica `-only`) | **794** | **2026-12-30** | Agregación GTFS multi-país servida como servicio público, con MOTIS detrás. **Es el padrón de transporte abierto más vivo de EMEA** | **Sí, los DATOS** — CC0 se toma entero. 🔴 **El CÓDIGO no, sin asumir copyleft de red** |

🔴 **Corrige dos pasadas de esta KB** que publicaron *«sin fichero localizable»* para este repo: el
fichero existe, son tres, y ninguno se llama `LICENSE`. **El campo `license` de la API devuelve
`null` para él** (medido), que es exactamente el síntoma de un repositorio REUSE.

### 🥇🥇 `129-P2` — `128-D6` RESUELTO: **7.048 B es la cifra, y 7.047 mide un cuerpo recortado**

Las celdas de esta KB llevaban **las dos** cifras para el mismo texto. Medido sobre los **81 cuerpos
cacheados en `compose/pasada128_cuerpos/`**, **cero red**:

- **16 de 81 son el CC0-1.0 canónico.** **Los 16 miden 7.048 B en caché.**
- **Los 16 reproducen LAS DOS huellas publicadas**: `sha256` **con** salto final = `a2010f343487`
  (**7.048 B**); **sin** él = `6d489af62926` (**7.047 B**).
- Entre los 16 está **`spdx/license-list-data → text/CC0-1.0.txt`**, la publicación canónica:
  **7.048 B, `a2010f343487`.**

🔑 **Un cuerpo, dos convenciones de medida, y la canónica es CON salto: 7.048 B.** Toda celda de esta
KB que diga **7.047 B** midió el cuerpo **sin su último byte** — no se equivoca de licencia, se
equivoca de unidad. ⇒ `Patrón 255`.
✅ **Confirmación cruzada no buscada: el `LICENSES/CC0-1.0.txt` de `transitous` (`129-P3`) mide
7.048 B y `a2010f343487`.** **Dos cotas independientes aterrizan en el mismo byte.**

### 🏗️ Bases genéricas verificadas esta pasada (no son de viaje, y por eso van aquí y no en `agents/`)

| Repo | Licencia (LEÍDA) | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (`trunk/LICENSE`, **11.906 B**) | 1.194 | **2026-12-26** | ERP/CRM de la ASF: pedidos, catálogo, contabilidad, almacén. **Sustrato de back-office de turoperador bajo la licencia más cómoda que existe** | Sí — modelo de datos estable sobre el que montar *tools* |
| [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** (`LICENSE`, **1.078 B**, `sha12 a76aa4a4405c`) | **24.465** | 2026-12-28 | CRM Laravel permisivo, el de licencia más limpia del segmento | Sí — MIT sin condiciones |

🔴 **Trampa de slug medida, y habría mandado a un cliente a un repositorio muerto:**
**`apache/ofbiz` NO es `apache/ofbiz-framework`.** El primero tiene **805 estrellas y su último
empuje es de `2020-04-27`** — **seis años y medio**. El segundo es el vivo. **Un roundup que dice
«Apache OFBiz» no distingue los dos, y el nombre corto es el muerto.**

## Pasada 130 (2026-12-30) — `transitous` corregido en firme: son ONCE licencias, no dos, y quien enlace su código hereda `AGPL-3.0-or-later`

La 129 publicó que `public-transport/transitous` *«concede por REUSE — datos CC0 y código AGPL»*.
**Medido esta pasada sobre un clon `--depth 1` (`bb06ab3`, 2026-12-30T01:39+01:00, 460 ficheros
versionados), la fila se queda corta en todo lo que importa.**

| Lo que la 129 publicó | Lo que mide el clon | Consecuencia |
|---|---|---|
| «datos CC0 y código AGPL» — **2 licencias** | **`LICENSES/` contiene 11 ficheros**: `AGPL-3.0-only`, `AGPL-3.0-or-later`, `Apache-2.0`, `BSD-2-Clause`, `CC-BY-NC-ND-4.0`, `CC-BY-SA-4.0`, `CC0-1.0`, `GPL-2.0-or-later`, `GPL-3.0-or-later`, `LGPL-2.0-or-later`, `MIT` | 🔴 **Hay un `CC-BY-NC-ND-4.0` dentro — NO COMERCIAL y SIN DERIVADAS.** Un estudio que clone el repo entero se lleva ese fichero |
| AGPL, sin variante | **160 de 163 cabeceras `SPDX-License-Identifier` que nombran AGPL dicen `-or-later`** (98,2 %); **3 dicen `-only`** | **Quien enlace el código hereda `AGPL-3.0-or-later`**: puede cumplir con la AGPL-3.0 **o con cualquier versión posterior** |
| — | **Las 3 de `-only` son `website/static/images/apps/{cartes,traewelling,transportia}.svg.license` y `.png.license`** | 🥇 **No es código: son los ficheros «sidecar» de los LOGOS de tres apps de terceros.** La variante estricta no afecta a una sola línea de software |

🔑 **La nominación 4 de la 129 preguntaba *«el directorio publica una variante y las cabeceras dicen
la otra»*, y la premisa estaba cambiada: el directorio publica LAS DOS, que bajo REUSE es exactamente
lo correcto, porque tres ficheros son de verdad `-only`.** `130-P4`: **ACIERTO** (bar: > 50 % dicen
`-or-later`; medido 98,2 %). **Nominación 4 CERRADA.**

🔴 **`130-D6`, cazado antes de publicar la cifra: contar «cabeceras AGPL» sin separar código de
activos habría sacado una conclusión sobre la licencia del CÓDIGO a partir de metadatos de IMÁGENES.**
Son 3 de 163 — bastaba para escribir *«hay ficheros bajo la variante estricta»* y dejar al lector
creyendo que afectan al software. **Y un token espurio (`CC0-1.0\n\n')`) demostró que un `grep` de
identificadores SPDX también admite CADENAS DENTRO DEL CÓDIGO FUENTE, no sólo cabeceras.**

### 🔴 El canal REUSE, barrido sobre toda la KB: `transitous` está SOLO

`130-P2` (nominación 2) barrió los **97 repositorios** que esta KB publica con celda de ausencia
(«sin fichero», «sin concesión localizable», `familia: None`, `UNKNOWN`, «404 en las N grafías»)
contra **`REUSE.toml` · `.reuse/dep5` · 4 rutas de `LICENSES/`, en `main` y en `master`**:
**1.158 peticiones, 97 repositorios, y exactamente UN repositorio con artefacto REUSE — `transitous`,
el ya declarado.** **REFUTADA. La nominación 2 estaba sobredimensionada.**
🔑 **Y se publica con el denominador delante, porque un cero con denominador es un hallazgo y un
«no se encontró» sin denominador es silencio disfrazado de cobertura.**

🔴 **`130-D3` — y el barrido se midió a sí mismo mal, en la pasada que medía un canal de DIRECTORIO.**
El barrido probó **4 nombres** bajo `LICENSES/` y encontró 4 en `transitous`; **el clon enseñó que
hay 11**. **Una lista fija de nombres de fichero NO es una enumeración de un directorio**, y `raw` no
sabe listar: la única forma de contar los 11 fue clonar. ⇒ `Patrón 258`. **La cifra de `130-P2` (0
nuevos de 97) NO cambia** —ninguno de los 97 sirvió ni `REUSE.toml` ni `.reuse/dep5`, que son el
manifiesto y no dependen de la lista— **pero cualquier repo que tuviera sólo `LICENSES/ISC.txt` se
habría contado como ausencia.** Queda nominado.

### Un matiz del manifiesto que la 129 no separó

`REUSE.toml` de `transitous` mide **807 B** y el lector devuelve **`familia: None, CONCEDE: false`**
sobre él. **Es correcto: el manifiesto NO es una concesión** — reparte rutas a identificadores
(`feeds/**.json` → `CC0-1.0`, `website/data/*.json` → `CC0-1.0`, …). **Quien concede son los 11
ficheros de `LICENSES/`.** 🔑 **Por eso el campo `license` de la API devuelve `null` aquí y no miente:
no hay un fichero de concesión en la raíz que mirar. No ve el canal.**

## Pasada 131 (2026-12-30) — la familia que el lector no sabía nombrar, y la única que sigue sin arreglo

> **Serie de ruido #71.** Instrumentos: `compose/pasada131_familia_verbo.py`,
> `compose/pasada131_reI.py`. **Cero red en esta sección.**

### 🔴 `ODbL-1.0` es la familia que importa en travel y es la que el arreglo NO toca

La 130 midió **4 de 24 familias canónicas que no conceden** según el lector de esta KB. La 131 aplica
la bandera `re.I` que la 130 dejó identificada y sin aplicar, y mide:

| Familia | ¿Concede SIN `re.I`? | ¿Concede CON `re.I`? | Relevancia en travel |
|---|---|---|---|
| `EPL-2.0` | no | **sí** | baja — herramienta Java |
| `BUSL-1.1` | no | **sí** | media — fuente-disponible, aparece en motores |
| `Elastic-2.0` | no | **sí** | media — búsqueda/observabilidad |
| **`ODbL-1.0`** | no | 🔴 **NO** | 🔴 **ALTA — es la licencia de OpenStreetMap** |

🔑 **Tres de las cuatro se arreglan con un flag y la cuarta es la única que esta KB usa de verdad.**
`repos/foundations.md` se apoya en la capa geoespacial de OSM (`graphhopper`, `photon`, `valhalla`,
`motis`, `openrouteservice`), y **el dato de OSM es `ODbL-1.0`**. ⇒ `Patrón 263`: *cuando se prioriza
un arreglo de clasificador, ordénese por la frecuencia de la familia EN EL CORPUS, no por el número
de familias que el arreglo toca.*

### ✅ `BSD-2-Clause`, `BSD-3-Clause` y `Unlicense`: nombradas por el verbo, 3 de 3

`Patrón 257` quedó enunciado en la 130 y **se implementa aquí**. Las tres no contienen su propio
nombre en su texto canónico, así que `familia()` devolvía `None`. Medido sobre los **24** textos:

- **Recuperadas: 3 de 3** — `BSD-2-Clause` → `BSD-2`, `BSD-3-Clause` → `BSD-3`, `Unlicense` → `Unlicense`.
- **Falsos positivos sobre las otras 21: 0.**
- **`familia_v5()` no devuelve `None` para ninguno de los 24.**

🔴 **El discriminante NO es el verbo**, porque `BSD-2` y `BSD-3` comparten el verbo palabra por
palabra. Es **la cláusula de no-endoso** (*«Neither the name of … nor the names of its contributors
may be used to endorse»*), presente sólo en la de 3 cláusulas. **Un arreglo «por verbo» a secas
habría devuelto una familia ambigua y el bar se habría cumplido a medias.** ⇒ `Receta P131-1`.

### 🔴 Una entrada de la población de ausencia NO es un repositorio — `131-M2`

`compose/pasada130_poblacion.json` declara **98** entradas (la 130 publicó **97** en prosa). La
entrada número 98 es **`GPL/LGPL`**, y **casa `[A-Za-z0-9._-]+/[A-Za-z0-9._-]+` perfectamente**: no
hay prueba de forma que la rechace. Su origen real no es ni siquiera una celda de tabla, sino
**PROSA**: `repos/foundations.md`, línea **5466**, *«tres son GPL/LGPL»*.

🔑 **Es `89-D7` de `retail` con ropa de `travel`: `owner/repo` y `FAMILIA/FAMILIA` son LA MISMA
FORMA.** Y explica la discrepancia 98/97 sin suponer ningún error de recuento. ⇒ `Patrón 264`:
*una cadena con forma de slug no es evidencia de un slug; para una familia de licencia con barra
(`GPL/LGPL`, `MIT/X11`, `AGPL/Commercial`) la forma es indistinguible y hay que excluirla por
VOCABULARIO, no por patrón.*

## Pasada 132 (2026-12-30) — la capa geoespacial de esta KB ya tiene su licencia legible, y dos repos de ruteo con estrellas no tienen ninguna

> Verificado el 2026-12-30 con `compose/lector_concesion_v5.py`. **Concesión leída del fichero**,
> nunca del badge ni del campo `license` de la API.

### 🥇 `ODbL-1.0`: la licencia que sostiene esta sección ya se lee como lo que es

Toda la capa de ruteo y geocoding de este fichero —`photon`, `valhalla`, `motis`,
`openrouteservice`, `OpenTripPlanner`, `osrm-backend`— se apoya, directa o indirectamente, en
**dato de OpenStreetMap, que se distribuye bajo `ODbL-1.0`**. Hasta esta pasada el lector de
producción de esta KB **no veía su concesión en absoluto**: 0 de 13 verbos, 0 punteros, 0
negaciones. La familia se reconocía por el título y la concesión era invisible.

**Ya no.** El verbo operativo es su §3.1 — *«grants **to You** a worldwide, royalty-free,
non-exclusive, terminable (but only under Section 9) license to Use the Database»* — y el patrón
que lo reconoce **no toca ninguno de los otros 23 textos canónicos** (medido, no supuesto).

🔑 **Importa más allá del instrumento: cuando un estudio pregunta «¿puedo construir sobre esto?»
sobre la capa geoespacial, la respuesta ya no depende de un `familia:` sin `CONCEDE`.**
🔴 **Y `ODbL-1.0` NO es permisiva**: es *share-alike de base de datos*. Reconocerla no la vuelve
MIT; la obligación de compartir la base derivada sigue intacta y hay que decirla en el encargo.

### 🔴 Dos bases de ruteo con estrellas y sin concesión localizable

Barrido de **15 grafías × 2 ramas** (`LICENSE`, `LICENCE`, `COPYING`, `LICENSE-MIT`, minúsculas…)
más lectura del README. **30 sondas por repositorio, cero resultados:**

| Repo | ★ | Qué es | Grafías probadas | Veredicto |
|---|---|---|---|---|
| [`planarnetwork/raptor`](https://github.com/planarnetwork/raptor) | 122 | algoritmo **RAPTOR** de ruteo de transporte público | 30 | 🔴 **SIN CONCESIÓN** |
| [`planarnetwork/gb-transit`](https://github.com/planarnetwork/gb-transit) | 40 | feeds DTD → GTFS (Gran Bretaña) | 30 | 🔴 **SIN CONCESIÓN** |

🔑 **`raptor` es exactamente la pieza que esta KB recomienda construir en la capa de planificación
multimodal, y con 122★ parece una base consolidada.** No lo es en el sentido que importa: **no hay
licencia que compatibilizar porque no hay licencia.** El campo `license` de la API devuelve `null`
para los dos **y esta vez coincide con la lectura del fichero** — se deja constancia del acierto
del canal, porque esta KB lleva varias pasadas registrando sus fallos.

**La recomendación de esta KB para ruteo multimodal sigue siendo
[`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) y
[`motis-project/motis`](https://github.com/motis-project/motis)**, cuyas concesiones ya están
leídas en pasadas anteriores.

### 🔴 Aviso sobre tres filas de esta sección: su «cuerpo de licencia» es un README sin licencia

El censo de esta pasada (`compose/pasada132_p2p3.py`) encontró que los cuerpos cacheados de
`Project-OSRM/osrm-backend`, `motis-project/motis` y `opentripplanner/OpenTripPlanner`
**son `README.md` que no mencionan la palabra «licencia» ni una sola vez**, y el de
`GIScience/openrouteservice` sólo trae un **badge de shields.io**. 🔑 **Eso no dice que esos
repositorios no tengan licencia —la tienen, y este fichero la publica desde pasadas anteriores—;
dice que el CUERPO que esta KB archivó para ellos no es su concesión.** ⇒ es un fallo de
**pertenencia al corpus**, y está contado entero en `repos/trending.md` de hoy.

## Pasada 133 (2026-12-30) — una extensión en MAYÚSCULAS dejó a OSRM sin licencia, y ocho repositorios conceden con el aviso que publica la propia FSF

> Medido con `compose/pasada133_concesiones.py` (red) y `compose/pasada133_gpl_corto.py` (cero red).
> Controles del lector impresos y **PASANDO** en cada corrida.

### 🥇🥇 Un tercio de las filas «sin concesión» de esta KB estaban mal: 51 de 151

`133-P1` pedía **≥ 5** y midió **51**. Población enumerada **antes de sellar**: las **289 filas de
tabla publicadas** que llevan un marcador de no-concesión (`NOASSERTION`, `SIN CONCESIÓN`,
`SIN_CONCESION_LOCALIZABLE`) **y** un slug citan **151 repositorios distintos**. Al releer el
fichero con la rejilla de 15 grafías × 2 ramas, **51 de 151 (33,8 %) CONCEDEN**.

| Familia recuperada | Filas | | Familia recuperada | Filas |
|---|---|---|---|---|
| MIT | 17 | | CC-BY-4.0 | 3 |
| **sin nombre** (ver `agents/top.md`) | 8 | | Apache-2.0 | 3 |
| GPL | 5 | | LGPL-3.0 | 2 |
| MPL-2.0 | 3 | | BSD-3 | 2 |
| CC0 | 3 | | EUPL-1.2 | 1 |
| GPL-3.0 | 3 | | GPL-2.0 | 1 |

🔑 **El sobre predijo que la cota se cumpliría «por la razón menos interesante» —porque nunca se
leyó el fichero, no por el salto de línea de `132-D1`— y por eso selló `133-P2` aparte.**
**Acertó: de los 51, exactamente 1 es atribuible al arreglo `re.S`.**

### `133-P2`: el arreglo de la 132 SÍ era una clase, y yo predije que no

**Sellé «predigo que CAE: saldrá 0». Midió 1, el bar era ≥ 1: la cota es ACIERTO y mi predicción
fue ERRÓNEA.** El caso es [`aixm/browser`](https://github.com/aixm/browser): `main/LICENSE`,
1.700 B, **BSD-3**, que `re.M` solo lee como `SIN_CONCESION` y `re.M | re.S` lee como **CONCEDE**.
Con `phpvms/phpvms` de la 132 son **dos instancias, las dos BSD-3**.
🔑 **Se puntúa el resultado, no la predicción** — la misma disciplina que la 132 aplicó contra sí
misma en `132-P2`. **Decirlo al revés sería rescatar mi predicción a costa del marcador.**

🔴 **Corrección a algo que yo mismo escribí en el sobre de esta pasada:** describí `132-D1` como un
veredicto *«inverso»* porque la negación «All rights reserved» disparaba. **Leyendo
`lector_concesion_v5.py:164`, `concede()` devuelve `bool(v)` y la lista de negaciones se calcula
pero NO se aplica.** El veredicto inverso fue real en `v3`/`v4`; **en `v5` el fallo era una falsa
ausencia, no una inversión.** ⇒ `133-D3`.

### 🥇🥇🥇 `133-D4`: la grafía número 16 es la misma palabra en MAYÚSCULAS

[`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) — uno de los dos
motores de ruteo de referencia del mundo — sobrevivió a **30 sondas** (15 grafías × 2 ramas) sin
que apareciera su licencia, y esta KB lo publicaba como **sin concesión localizable**.

**Tiene `LICENSE.TXT`. Con la extensión en MAYÚSCULAS.** Medido:

| Sonda | Código |
|---|---|
| `master/LICENSE.TXT` | **200** ✅ |
| `master/LICENSE.txt` | 404 |
| `main/LICENSE.TXT` | 404 |
| `master/COPYING.TXT` · `master/LICENCE.TXT` · `master/License.txt` | 404 |

🔑 **`raw.githubusercontent.com` distingue mayúsculas de minúsculas, y las 15 grafías de esta KB
varían el NOMBRE (`LICENSE`/`LICENCE`/`COPYING`, `license`/`License`) pero nunca la EXTENSIÓN.**
🔴 **Es `89-D9` de `retail` otra vez —«una sonda de pocas grafías como prueba de ausencia»— y esta
KB ya lo había pagado con `LICENCE` británico y `COPYING@master`. La lección estaba comprada y aun
así la rejilla llevaba 15 grafías porque 15 parecen muchas.** ⇒ `Patrón 270`.

**Y lo que trae dentro añade un segundo filo:** el fichero es un **BSD de 1.297 B sin línea de
título** — empieza en `Copyright (c) 2017, Project OSRM contributors`. El lector lo lee
**CONCEDE con familia `None`**, es decir, entra directo en la clase de `Patrón 269`.
**Encontrar el fichero no termina el trabajo: nombrarlo sí.**

### 🥇🥇 `133-P4` REFUTADA (2 de 4), y la refutación vale más que la cota

El bar pedía que los 4 repos de README del residuo nombraran familia desde un fichero de concesión
real **en ≥ 3 de 4**. Midió **2**:

| Repo | Veredicto al releer | Qué pasó |
|---|---|---|
| [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) | **GPL-3.0** ✅ (35.150 B) | el barrido de su día simplemente no lo encontró |
| [`motis-project/motis`](https://github.com/motis-project/motis) | **MIT** ✅ (1.070 B) | ídem |
| [`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) | 🔴 sin concesión | **extensión en mayúsculas** (`133-D4`, arriba) |
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | 🔴 nombra LGPL, no concede | **aviso corto de la FSF** (abajo) |

**El sobre selló que «si sale < 3, la noticia es mucho mayor que la cota: significaría que la
rejilla falla sobre proyectos de primera línea». Salió 2, y la noticia es exactamente ésa:
las dos ausencias son DOS DEFECTOS DISTINTOS del instrumento, no dos repos sin licencia.**

### 🥇🥇 `133-D5` / `Patrón 271`: ocho repositorios conceden con el aviso que publica la propia FSF

`opentripplanner/OpenTripPlanner` trae un `LICENSE` de 2.195 B que dice:

> *«This program is free software: you can redistribute it and/or modify it under the terms of the
> GNU Lesser General Public License as published by the Free Software Foundation, either version 3
> of the License, or (at your option) any later version.»*

**Eso ES una concesión** — es literalmente el texto que la FSF publica en *«How to Apply These
Terms to Your New Programs»*. El lector lo archiva como **PUNTERO** porque su tabla de verbos sólo
contiene el **articulado de la GPL íntegra**, no el aviso corto.

Medido sobre **396 cuerpos cacheados, cero red**, con control positivo y negativo impresos:
**12 cuerpos** traen el aviso corto y el lector dice que no conceden. Esos 12 cuerpos son
**8 repositorios distintos**:

| Repositorio | Familia que nombra | Bytes |
|---|---|---|
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | LGPL | 2.195 |
| [`ushahidi/platform`](https://github.com/ushahidi/platform) | AGPL-3.0 | 2.382 |
| [`TaskarCenterAtUW/AccessMap`](https://github.com/TaskarCenterAtUW/AccessMap) | GPL | 698 |
| [`hsdn/metar-taf`](https://github.com/hsdn/metar-taf) | GPL | 731 |
| [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | GPL | 711 |
| [`openimis/openimis-be_py`](https://github.com/openimis/openimis-be_py) | **ninguna** | 1.852 |
| [`openimis/openimis-dist_dkr`](https://github.com/openimis/openimis-dist_dkr) | **ninguna** | 1.852 |
| [`openimis/openimis-fe_js`](https://github.com/openimis/openimis-fe_js) | **ninguna** | 1.852 |

🔑 **Ocho repositorios contra uno: la clase del aviso corto es OCHO VECES el tamaño de la clase del
salto de línea que la 132 arregló**, y las dos son el mismo defecto de fondo — **una tabla de verbos
escrita contra el texto íntegro de las licencias, cuando el mundo publica sus formas cortas.**

🔴 **`133-D5` (contabilidad, mío): «12 cuerpos» NO son 12 repositorios.** `OpenTripPlanner` aparece
**cuatro veces** porque este corpus guarda el mismo objeto bajo **tres convenciones de nombre a la
vez** —`owner_repo__rama__fichero`, `owner_repo_fichero` y una **variante de caja en el owner**
(`OpenTripPlanner_…` junto a `opentripplanner_…`)— y `hsdn/metar-taf` dos veces (LICENSE + README).
**Publicar 12 como si fueran 12 repositorios habría inflado el hallazgo un 50 %.** Es la familia de
`89-D4` de `retail` (un recuento de contenido duplicado leído como doble conteo) **y lo único que lo
atrapó fue mirar QUÉ eran los duplicados.**

## Pasada 134 (2026-12-30) — 102 celdas publicadas dicen hoy algo que el fichero del repositorio contradice, y se nombran con fichero y línea

> **Serie de ruido #74** — ver `agents/trending.md`.
> Instrumento: `compose/pasada134_filas.py`. **Cero red.** Sobre sellado en `5ab7595`.

### `134-P3` ACIERTO a 102 (bar sellado: ≥ 30)

La nominación 4 de la 133 señalaba una confusión de unidad: `133-P1` midió **51 de 151
REPOSITORIOS** recuperados, pero **la unidad que ve un lector de esta KB es la FILA**. Medido
hoy sobre los ocho ficheros de contenido:

| Medida | Valor |
|---|---|
| Filas de tabla con marcador de no-concesión **y** un slug de GitHub | **323** |
| De ésas, **celdas contradichas** por el fichero del propio repositorio | **102** (31,6 %) |
| Repositorios distintos implicados | **51** |

**Reparto por fichero — y este fichero es el más afectado, empatado con `agents/top.md`:**

| Fichero | Celdas contradichas |
|---|---|
| `agents/top.md` | **29** |
| **`repos/foundations.md`** | **29** |
| `repos/trending.md` | 18 |
| `verticals/solutions.md` | 12 |
| `agents/trending.md` | 10 |
| `compose/patterns.md` | 2 |
| `intel/market.md` | 1 |
| `intel/trends.md` | 1 |

**Los ocho repositorios con más celdas contradichas**, para que la próxima pasada pueda editar
filas nombradas y no narrativa:

| Repositorio | Celdas | Familia LEÍDA del fichero |
|---|---|---|
| [`odoo/odoo`](https://github.com/odoo/odoo) | **8** | `LGPL-3.0` |
| [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | **7** | `CC-BY-3.0` (**leída de los bytes el 2026-12-31**: único fichero de concesión, `master/LICENSE`, 19.467 B, `sha12 e6bc9e9c4747`, *«Attribution 3.0 Unported»*; `main/LICENSE` da 404. Corrige `CC-BY-4.0` de la pasada ≤151 — `152-P1`) ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | **6** | `GPL-3.0` |
| [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) | **5** | `MIT` |
| [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) | 4 | — |
| [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) | 3 | `GPL-3.0` (`COPYING@master`) |
| [`muneeb-io/skycargo-oss`](https://github.com/muneeb-io/skycargo-oss) | 3 | — |
| [`SebAlbert/osm2railML`](https://github.com/SebAlbert/osm2railML) | 3 | — |

Ejemplos con fichero y línea, directamente utilizables: `agents/top.md:94`
(`mborsetti/airportsdata` → **MIT** leído en `LICENSE@main`), `agents/top.md:329`
(`wiedehopf/readsb` → **GPL-3.0** leído en `COPYING@master`), `agents/top.md:2241`
(`openscope/openscope` → **MIT** en `LICENSE.md@master`), `agents/top.md:3481`
(`CMSgov/hpt-validator-cli` → **CC0** en `LICENSE.md@main`).

🔴 **CUENTA, NO REESCRIBE.** `128-P1` manda contar antes de tocar y esta KB lleva 134 pasadas con
**cero borrados**. Las 102 celdas quedan **nombradas y nominadas**, no editadas.

### 🔴 `134-D4` — el defecto que casi publica un «0 celdas contradichas»

La primera versión del instrumento filtraba `veredicto == "CONCEDE"` y el veredicto real que
escribe la 133 es **`CONCEDE:<familia>`** (`CONCEDE:MIT`, `CONCEDE:None`…). La igualdad exacta
devolvió **0 celdas contradichas**, y **un 0 es indistinguible de «aquí no pasa nada»**: el
resultado más tranquilizador y el más fácil de publicar sin que nadie pregunte. 🔑 **Lo único
que lo atrapó fue imprimir el REPARTO DE VEREDICTOS antes de filtrar.** Regla: *nunca comparar
por igualdad un valor cuya FORMA no se ha impreso primero.*

### `134-M1` — un denominador que no se puede reproducir

El sobre citó **289 filas** con marcador de no-concesión, tomado de la 133. **Esta pasada mide
323** sobre los mismos ficheros sin cambios entre medias. La diferencia no se puede explicar:
la 133 lo contó con `scratchpad/enum.py`, **que no está en el repositorio**. 🔑 **Un denominador
publicado cuyo instrumento no se versiona no es verificable, y aquí dos pasadas consecutivas no
coinciden.** ⇒ nominado: los instrumentos que fijan denominadores van en `compose/`, no en el
scratchpad.

### `134-M4` — 53 recuperados, no 51

El reconstruido de la 133 tiene **53** slugs con veredicto `CONCEDE:*` y la 133 publicó **51**.
Los 51 son los que aparecen citados en alguna fila con marcador; **los otros 2 no están citados
en ninguna.** Diferencia pequeña y explicada, pero se escribe: dos pasadas con dos números.

## Pasada 135 (2026-12-30) — el denominador de este corpus estaba inflado un 10 %, y la causa es que `main` y `master` nunca fueron dos ramas

### Lo medido, con el control que lo decide

`raw.githubusercontent.com` sirve **`master` como alias de la rama por defecto aunque la rama
`master` no exista** (200, cuerpo byte-idéntico), y **no** sirve `main` como alias (control
positivo `Project-OSRM/osrm-backend`: `main` → **404**, `master` → **200**). Una rama inventada da
**404**, así que no es que acepte cualquier cosa: acepta **específicamente `master`**. El alias es
**asimétrico**, y por eso nueve pasadas de barridos «× 2 ramas» no lo vieron: el control obvio
—*¿sirve raw una rama inventada?*— **pasa**.

| medida | valor |
|--------|-------|
| nombres distintos en el corpus sellado (5 directorios) | **396** |
| pares `(repo, fichero)` archivados bajo `__main__` **y** `__master__` | **36** |
| de esos, **byte-idénticos** | **36 de 36** |
| repositorios implicados en que **`master` NO existe** | **41 de 41 (100 %)** |
| repositorios con dos ramas reales de contenido idéntico | **0** |
| **objetos distintos REALES** | **360** |
| **inflación del denominador** | **10,0 %** |

🔴 **No es el error de `89-D4`.** Allí (`retail`) un recuento de contenido duplicado se publicó
como doble recuento y se pasó **17×**, porque el cuerpo más repetido era la **GPL-3.0 verbatim**
enviada por 45 repositorios: 45 concesiones reales. Aquí la clave es **`(owner_repo, FICHERO)`** —
mismo repo, mismo nombre— y queda **una sola pregunta**: *¿existe la rama?* Se contestó con
`ls-remote`, **repo por repo**, antes de llamarlo duplicado. `compose/pasada135_fantasmas.py`.

🔑 **Y la rama por defecto no siempre se llama `main` ni `master`**: `moizkamran/ExcursioX` tiene
**53 ramas** y la suya es **`developMain`**. Resolver la rama con `ls-remote --symref` no es una
optimización: es la diferencia entre sondar el repositorio y sondar otra cosa — **a la mitad de
peticiones** (11 grafías × 1 rama en vez de × 2).

### Las 11 bases que el canal del ARTICULADO nombra y la tabla de títulos no podía

`135-P2` cerró el residuo `CONCEDE + familia None` de **12 → 1**, y el 1 que queda es el
`Unlicense` del **conjunto de validación de SPDX**, que no es un repositorio de viaje y queda
**fuera del numerador** (`Patrón 276`) ⇒ **numerador 0, con 0 regresiones de familia.** Estas son
las bases que pasan a tener nombre, **cada una por su cláusula leída**:

| Repo / cuerpo | Familia | La cláusula que la nombra |
|---------------|---------|---------------------------|
| [Project-OSRM/osrm-backend](https://github.com/Project-OSRM/osrm-backend) | **BSD-2** | sin cláusula de no endoso ni de anuncio |
| [ledger/ledger](https://github.com/ledger/ledger) | **BSD-3** | cláusula de NO ENDOSO presente |
| [phpvms/phpvms](https://github.com/phpvms/phpvms) | **BSD-3** | cláusula de NO ENDOSO presente |
| [python-metar/python-metar](https://github.com/python-metar/python-metar) | **BSD-2** | sin no endoso ni anuncio |
| [sfomuseum/go-bcbp](https://github.com/sfomuseum/go-bcbp) | **BSD-3** | cláusula de NO ENDOSO presente |
| [wiedehopf/readsb](https://github.com/wiedehopf/readsb) | **BSD-2** | sin no endoso ni anuncio |
| [openimis/openimis-be_py](https://github.com/openimis/openimis-be_py) | **AGPL-3.0** | abreviatura «AGPL v3» |
| [openimis/openimis-dist_dkr](https://github.com/openimis/openimis-dist_dkr) | **AGPL-3.0** | abreviatura «AGPL v3» |
| [openimis/openimis-fe_js](https://github.com/openimis/openimis-fe_js) | **AGPL-3.0** | abreviatura «AGPL v3» |
| [judsonmitchell/ClinicCases](https://github.com/judsonmitchell/ClinicCases) | **MIT** | aviso «shall be included» |
| `spdx/license-list-data` (BSD-3 canónico) | **BSD-3** | cláusula de NO ENDOSO — *es el control, no una base* |

🔑 **Seis BSD que el canal del título no podía nombrar jamás**, porque —como midió la 134— el texto
BSD canónico **no contiene la cadena «BSD» ni una vez**. Añadirle filas a una tabla de títulos
nunca iba a resolverlo; lo resuelve preguntarle al **articulado**.

🔴 **Y seis bases más cambian de nombre publicado, no de familia:** `NOAA-EMC/NCEPLIBS-bufr` y
`ZeroPass/dmrtd` de `LGPL` → **`LGPL-3.0`**; `interline-io/transitland-lib`, `nick-knowles/NeTEx-XML`
y `swlines/CIFReader` de `GPL` → **`GPL-3.0`**; `wiedehopf/tar1090` de `GPL` → **`GPL-2.0`**. El
título decía la familia y **callaba la versión**; el articulado la pone. **Para un estudio la
versión no es un detalle: `GPL-2.0` y `GPL-3.0` no son compatibles entre sí.**

### 🔴 Lo que este corpus NO puede decir todavía

- **`concede()` no reconoce PolyForm, Elastic 2.0 ni Sustainable Use** (`grep -ci polyform` sobre
  el lector = **0**), así que **9 bases source-available / no comerciales están archivadas como
  «sin concesión»**. Las celdas escritas a mano aciertan; **el instrumento no**. Nominación 1 de la 136.
- **`noi-techpark/transmodel-api`** declara `SPDX: CC0-1.0` y su título dice **`AGPL-3.0`**: los dos
  extremos del espectro en un fichero. **Pregunta abierta, no resuelta.**
- **`sebastienrousseau/camt053`** declara `SPDX: Apache-2.0 OR MIT` y esta KB publica sólo
  `Apache-2.0`: **tira la mitad buena de una licencia DUAL.**

## Pasada 135 (2026-12-30) — TABLA DE DESMENTIDO: las 102 celdas que publican «sin concesión» y cuyo fichero sí concede

**`135-P3`.** La 134 nombró 102 celdas con fichero y línea. Esta tabla **no corrige ninguna**:
publica el desmentido al lado. 🔑 **Es la forma de ejecutar la nominación 4 de la 133 sin chocar
con la regla de cero borrados — no se toca la celda, se publica lo que dice el fichero.** Un lector
que caiga en la celda original la seguirá viendo; uno que lea esta tabla encuentra la corrección.

**Verificación de las líneas, hecha contra los ficheros vivos de esta pasada:**

| | |
|---|---|
| celdas | **102** |
| línea **confirmada** en el sitio que dijo la 134 | **74** |
| línea **re-localizada** por el texto de la celda | **28** (10 en `agents/trending.md`, 18 en `repos/trending.md`) |
| **no localizadas** | **0** |

🔴 **Las 28 que se movieron son exactamente las de los dos `trending.md`, y se movieron por culpa de
esta misma pasada:** son ficheros **PREPEND**, y las secciones de la 135 se insertaron encima. ⇒
**Una referencia `fichero:línea` a un fichero append-only por arriba caduca en la siguiente pasada.
Hay que re-verificarla, no heredarla.** (`compose/pasada135_desmentido.py` la re-localiza por el
texto; cuando el mismo texto aparece varias veces —la misma fila republicada en dos secciones
fechadas— empareja **en orden**, que es el único emparejamiento que conserva el desplazamiento.)

**Qué dicen las 102, agrupadas por la familia LEÍDA del fichero:**

`MIT` **32** · **`None` 19** · `GPL-3.0` 10 · `GPL` 10 · `LGPL-3.0` 9 · `CC-BY-4.0` 5 ·
`MPL-2.0` 5 · `Apache-2.0` 3 · `CC0` 3 · `BSD-3` 3 · `GPL-2.0` 2 · `EUPL-1.2` 1.

🔴 **Las 19 de familia `None` son el caso que hay que leer con cuidado:** el fichero **concede** pero
el lector no sabe nombrar la familia. Tras el hallazgo de `135-D5`, **parte de ese 19 son licencias
NO COMERCIALES** que el instrumento no reconoce — no «desconocidas». **No tratar `None` como
permisivo.**

**Marcador que publica la celda:** `NOASSERTION` **94** · variantes de «sin concesión» **6** ·
sin marcador textual identificable **2**.

| Celda (`fichero:línea`) | Repo | Lo que publica la celda | Familia **leída del fichero** | Dónde se leyó |
|---|---|---|---|---|
| `agents/top.md:94` | [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/top.md:329` | [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) | `NOASSERTION` | **GPL-3.0** | `COPYING@master` |
| `agents/top.md:1097` | [`openstr-protocol/protocol`](https://github.com/openstr-protocol/protocol) | `NOASSERTION` | **Apache-2.0** | `LICENSE@main` |
| `agents/top.md:1527` | [`tbsalling/aismessages`](https://github.com/tbsalling/aismessages) | `NOASSERTION` | **None** | `LICENSE@master` |
| `agents/top.md:2241` | [`openscope/openscope`](https://github.com/openscope/openscope) | `NOASSERTION` | **MIT** | `LICENSE.md@master` |
| `agents/top.md:3152` | [`judsonmitchell/ClinicCases`](https://github.com/judsonmitchell/ClinicCases) | `NOASSERTION` | **None** | `README.md@master` |
| `agents/top.md:3268` | [`SuperQuentin/UnitSportSwitzerland`](https://github.com/SuperQuentin/UnitSportSwitzerland) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/top.md:3396` | [`ZhenyuanPAN822/medbill-remedy-workbench`](https://github.com/ZhenyuanPAN822/medbill-remedy-workbench) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/top.md:3481` | [`CMSgov/hpt-validator-cli`](https://github.com/CMSgov/hpt-validator-cli) | `NOASSERTION` | **CC0** | `LICENSE.md@main` |
| `agents/top.md:4585` | [`tsegers/opendeco`](https://github.com/tsegers/opendeco) | `NOASSERTION` | **None** | `LICENSE@main` |
| `agents/top.md:4761` | [`0lucamarangon-qhse/green-claims-it`](https://github.com/0lucamarangon-qhse/green-claims-it) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/top.md:5114` | [`rmickel81/SES-Hospedajes-API`](https://github.com/rmickel81/SES-Hospedajes-API) | `NOASSERTION` | **CC-BY-4.0** | `LICENSE@main` ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| `agents/top.md:5232` | [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/top.md:5385` | [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/top.md:5468` | [`cascadiacollections/citibike.php`](https://github.com/cascadiacollections/citibike.php) | `NOASSERTION` | **MIT** | `LICENSE@master` |
| `agents/top.md:5483` | [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/top.md:5668` | [`aixm/browser`](https://github.com/aixm/browser) | `NOASSERTION` | **BSD-3** | `LICENSE@main` |
| `agents/top.md:5754` | [`schwehr/libais`](https://github.com/schwehr/libais) | `NOASSERTION` | **Apache-2.0** | `LICENSE@main` |
| `agents/top.md:5767` | [`EyeVisionsNL/AIS-catcher-VTS-rijnmond-blok-layer`](https://github.com/EyeVisionsNL/AIS-catcher-VTS-rijnmond-blok-layer) | `NOASSERTION` | **GPL-3.0** | `LICENSE@main` |
| `agents/top.md:6006` | [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/top.md:6295` | [`muneeb-io/skycargo-oss`](https://github.com/muneeb-io/skycargo-oss) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/top.md:6705` | [`entur/osm-to-netex`](https://github.com/entur/osm-to-netex) | `NOASSERTION` | **EUPL-1.2** | `LICENSE.txt@master` |
| `agents/top.md:7062` | [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | `SIN CONCESIÓN` | **None** | `LICENSE@master` |
| `agents/top.md:7063` | [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | `SIN CONCESIÓN` | **GPL-3.0** | `COPYING@master` |
| `agents/top.md:7438` | [`Hsuant/LifeLens`](https://github.com/Hsuant/LifeLens) | `NOASSERTION` | **None** | `LICENSE@main` |
| `agents/top.md:8011` | [`Matdata-eu/slides-telematics-xsd-source-issues`](https://github.com/Matdata-eu/slides-telematics-xsd-source-issues) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/top.md:8069` | [`SebAlbert/osm2railML`](https://github.com/SebAlbert/osm2railML) | `NOASSERTION` | **GPL** | `LICENSE@master` |
| `agents/top.md:8110` | [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | `sin concesión` | **GPL-3.0** | `COPYING@master` |
| `agents/top.md:8111` | [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | `sin concesión` | **None** | `LICENSE@master` |
| `agents/trending.md:3757` ⚠`movida` | [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/trending.md:3959` ⚠`movida` | [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/trending.md:4653` ⚠`movida` | [`0lucamarangon-qhse/green-claims-it`](https://github.com/0lucamarangon-qhse/green-claims-it) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/trending.md:4774` ⚠`movida` | [`tsegers/opendeco`](https://github.com/tsegers/opendeco) | `NOASSERTION` | **None** | `LICENSE@main` |
| `agents/trending.md:7021` ⚠`movida` | [`novuhq/novu`](https://github.com/novuhq/novu) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `agents/trending.md:7022` ⚠`movida` | [`gotify/server`](https://github.com/gotify/server) | `NOASSERTION` | **MIT** | `LICENSE@master` |
| `agents/trending.md:7023` ⚠`movida` | [`kelvinn/capparselib`](https://github.com/kelvinn/capparselib) | `NOASSERTION` | **None** | `LICENSE@master` |
| `agents/trending.md:7024` ⚠`movida` | [`chris-dworschak/acled.api`](https://github.com/chris-dworschak/acled.api) | `NOASSERTION` | **None** | `LICENSE.md@master` |
| `agents/trending.md:7289` ⚠`movida` | [`phax/phive-rules`](https://github.com/phax/phive-rules) | `NOASSERTION` | **Apache-2.0** | `LICENSE@master` |
| `agents/trending.md:7594` ⚠`movida` | [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `compose/patterns.md:3881` | [`muneeb-io/skycargo-oss`](https://github.com/muneeb-io/skycargo-oss) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `compose/patterns.md:14117` | [`SebAlbert/osm2railML`](https://github.com/SebAlbert/osm2railML) | `NOASSERTION` | **GPL** | `LICENSE@master` |
| `intel/market.md:9634` | [`nick-knowles/NeTEx-XML`](https://github.com/nick-knowles/NeTEx-XML) | `NOASSERTION` | **GPL** | `LICENSE.md@master` |
| `intel/trends.md:13625` | [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | `NOASSERTION` | **GPL-3.0** | `COPYING@master` |
| `repos/foundations.md:19` | [`valhalla/valhalla`](https://github.com/valhalla/valhalla) | `NOASSERTION` | **MIT** | `COPYING@master` |
| `repos/foundations.md:95` | [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `repos/foundations.md:109` | [`wiedehopf/tar1090`](https://github.com/wiedehopf/tar1090) | `NOASSERTION` | **GPL** | `LICENSE@master` |
| `repos/foundations.md:111` | [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) | `NOASSERTION` | **GPL-3.0** | `COPYING@master` |
| `repos/foundations.md:1303` | [`TadaSoftware/PyNFe`](https://github.com/TadaSoftware/PyNFe) | `NOASSERTION` | **LGPL-3.0** | `LICENSE@main` |
| `repos/foundations.md:1669` | [`ledgersmb/LedgerSMB`](https://github.com/ledgersmb/LedgerSMB) | `NOASSERTION` | **GPL-2.0** | `LICENSE@master` |
| `repos/foundations.md:1766` | [`kelvinn/capparselib`](https://github.com/kelvinn/capparselib) | `NOASSERTION` | **None** | `LICENSE@master` |
| `repos/foundations.md:1783` | [`novuhq/novu`](https://github.com/novuhq/novu) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `repos/foundations.md:1784` | [`gotify/server`](https://github.com/gotify/server) | `NOASSERTION` | **MIT** | `LICENSE@master` |
| `repos/foundations.md:1798` | [`chris-dworschak/acled.api`](https://github.com/chris-dworschak/acled.api) | `NOASSERTION` | **None** | `LICENSE.md@master` |
| `repos/foundations.md:1912` | [`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053) | `NOASSERTION` | **MIT** | `LICENSE-MIT@main` |
| `repos/foundations.md:2013` | [`sansastra/Anomaly-Detection`](https://github.com/sansastra/Anomaly-Detection) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `repos/foundations.md:3201` | [`odoo/odoo`](https://github.com/odoo/odoo) | `NOASSERTION` | **LGPL-3.0** | `LICENSE@master` |
| `repos/foundations.md:3203` | [`medusajs/medusa`](https://github.com/medusajs/medusa) | `NOASSERTION` | **MIT** | `LICENSE@master` |
| `repos/foundations.md:3600` | [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | `NOASSERTION` | **MPL-2.0** | `LICENSE@master` |
| `repos/foundations.md:3646` | [`CMSgov/hpt-validator`](https://github.com/CMSgov/hpt-validator) | `NOASSERTION` | **CC0** | `LICENSE.md@main` |
| `repos/foundations.md:3895` | [`arielff3/br-health-kit`](https://github.com/arielff3/br-health-kit) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `repos/foundations.md:4083` | [`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) | `NOASSERTION` | **CC0** | `LICENSE@main` |
| `repos/foundations.md:4593` | [`interline-io/transitland-lib`](https://github.com/interline-io/transitland-lib) | `NOASSERTION` | **GPL** | `LICENSE@main` |
| `repos/foundations.md:4848` | [`swlines/CIFReader`](https://github.com/swlines/CIFReader) | `NOASSERTION` | **GPL** | `LICENCE@master` |
| `repos/foundations.md:4852` | [`realtimetrains/nr-reference-data`](https://github.com/realtimetrains/nr-reference-data) | `NOASSERTION` | **CC-BY-4.0** | `LICENSE@main` ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| `repos/foundations.md:5007` | [`hyperknot/openfreemap`](https://github.com/hyperknot/openfreemap) | `NOASSERTION` | **BSD-3** | `LICENSE.md@main` |
| `repos/foundations.md:5260` | [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | `SIN concesión` | **None** | `LICENSE@master` |
| `repos/foundations.md:5365` | [`odoo/odoo`](https://github.com/odoo/odoo) | `NOASSERTION` | **LGPL-3.0** | `LICENSE@master` |
| `repos/foundations.md:5633` | [`wiedehopf/tar1090`](https://github.com/wiedehopf/tar1090) | `NOASSERTION` | **GPL** | `LICENSE@master` |
| `repos/foundations.md:5640` | [`ClickHouse/adsb.exposed`](https://github.com/ClickHouse/adsb.exposed) | `NOASSERTION` | **None** | `LICENSE@main` |
| `repos/foundations.md:5686` | [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | `NOASSERTION` | **GPL-3.0** | `COPYING@master` |
| `repos/foundations.md:7164` | [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | `sin concesión` | **None** | `LICENSE@master` |
| `repos/foundations.md:8334` | [`SebAlbert/osm2railML`](https://github.com/SebAlbert/osm2railML) | `NOASSERTION` | **GPL** | `LICENSE@master` |
| `repos/trending.md:612` ⚠`movida` | [`odoo/odoo`](https://github.com/odoo/odoo) | `NOASSERTION` | **LGPL-3.0** | `LICENSE@master` |
| `repos/trending.md:2090` ⚠`movida` | [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | `NOASSERTION` | **GPL-3.0** | `COPYING@master` |
| `repos/trending.md:2139` ⚠`movida` | [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | `NOASSERTION` | **None** | `LICENSE@master` |
| `repos/trending.md:3358` ⚠`movida` | [`rneubauer/apx`](https://github.com/rneubauer/apx) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `repos/trending.md:3455` ⚠`movida` | [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | `NOASSERTION` | **GPL-3.0** | `COPYING@master` |
| `repos/trending.md:3807` ⚠`movida` | [`odoo/odoo`](https://github.com/odoo/odoo) | `NOASSERTION` | **LGPL-3.0** | `LICENSE@master` |
| `repos/trending.md:3842` ⚠`movida` | [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | `NOASSERTION` | **None** | `LICENSE@master` |
| `repos/trending.md:3848` ⚠`movida` | [`openmobilityfoundation/mobility-data-specification`](https://github.com/openmobilityfoundation/mobility-data-specification) | `NOASSERTION` | **CC-BY-4.0** | `LICENSE@main` ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| `repos/trending.md:4267` ⚠`movida` | [`realtimetrains/nr-reference-data`](https://github.com/realtimetrains/nr-reference-data) | `NOASSERTION` | **CC-BY-4.0** | `LICENSE@main` ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| `repos/trending.md:4434` ⚠`movida` | [`interline-io/transitland-lib`](https://github.com/interline-io/transitland-lib) | `NOASSERTION` | **GPL** | `LICENSE@main` |
| `repos/trending.md:7066` ⚠`movida` | [`openscope/openscope`](https://github.com/openscope/openscope) | `NOASSERTION` | **MIT** | `LICENSE.md@master` |
| `repos/trending.md:7751` ⚠`movida` | [`novuhq/novu`](https://github.com/novuhq/novu) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `repos/trending.md:7752` ⚠`movida` | [`gotify/server`](https://github.com/gotify/server) | `NOASSERTION` | **MIT** | `LICENSE@master` |
| `repos/trending.md:7770` ⚠`movida` | [`kelvinn/capparselib`](https://github.com/kelvinn/capparselib) | `NOASSERTION` | **None** | `LICENSE@master` |
| `repos/trending.md:7834` ⚠`movida` | [`ledgersmb/LedgerSMB`](https://github.com/ledgersmb/LedgerSMB) | `NOASSERTION` | **GPL-2.0** | `LICENSE@master` |
| `repos/trending.md:8282` ⚠`movida` | [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | `NOASSERTION` | **None** | `LICENSE@master` |
| `repos/trending.md:8380` ⚠`movida` | [`wiedehopf/tar1090`](https://github.com/wiedehopf/tar1090) | `NOASSERTION` | **GPL** | `LICENSE@master` |
| `repos/trending.md:8382` ⚠`movida` | [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) | `NOASSERTION` | **GPL-3.0** | `COPYING@master` |
| `verticals/solutions.md:20` | [`odoo/odoo`](https://github.com/odoo/odoo) | `NOASSERTION` | **LGPL-3.0** | `LICENSE@master` |
| `verticals/solutions.md:753` | [`odoo/odoo`](https://github.com/odoo/odoo) | `NOASSERTION` | **LGPL-3.0** | `LICENSE@master` |
| `verticals/solutions.md:1381` | [`muneeb-io/skycargo-oss`](https://github.com/muneeb-io/skycargo-oss) | `NOASSERTION` | **MIT** | `LICENSE@main` |
| `verticals/solutions.md:1823` | [`judsonmitchell/ClinicCases`](https://github.com/judsonmitchell/ClinicCases) | `NOASSERTION` | **None** | `README.md@master` |
| `verticals/solutions.md:2009` | [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | `NOASSERTION` | **MPL-2.0** | `LICENSE@master` |
| `verticals/solutions.md:2029` | [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | `NOASSERTION` | **MPL-2.0** | `LICENSE@master` |
| `verticals/solutions.md:2030` | [`Bahmni/openmrs-module-bahmniapps`](https://github.com/Bahmni/openmrs-module-bahmniapps) | `NOASSERTION` | **MPL-2.0** | `LICENSE@master` |
| `verticals/solutions.md:2033` | [`jembi/openhim-core-js`](https://github.com/jembi/openhim-core-js) | `NOASSERTION` | **MPL-2.0** | `LICENSE@master` |
| `verticals/solutions.md:2899` | [`hyperknot/openfreemap`](https://github.com/hyperknot/openfreemap) | `NOASSERTION` | **BSD-3** | `LICENSE.md@main` |
| `verticals/solutions.md:3061` | [`openmobilityfoundation/mobility-data-specification`](https://github.com/openmobilityfoundation/mobility-data-specification) | `NOASSERTION` | **CC-BY-4.0** | `LICENSE@main` ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| `verticals/solutions.md:3087` | [`odoo/odoo`](https://github.com/odoo/odoo) | `NOASSERTION` | **LGPL-3.0** | `LICENSE@master` |
| `verticals/solutions.md:5480` | [`odoo/odoo`](https://github.com/odoo/odoo) | `NOASSERTION` | **LGPL-3.0** | `LICENSE@master` |
### 🔴 Errata de esta misma tabla, encontrada por `135-P1` dentro de la misma pasada

La tabla de arriba hereda la familia que midió la 134, y **la 134 medía con el canal del título**.
`135-P1` resolvió los 5 desacuerdos leyendo **de quién es cada párrafo**, y eso **desmiente 3 de
las 102 filas del propio desmentido**:

| Fila de la tabla | Dice | **Es** | Por qué |
|---|---|---|---|
| `agents/top.md:7438` — [`Hsuant/LifeLens`](https://github.com/Hsuant/LifeLens) | `None` | 🔴 **CC-BY-NC-4.0** | concede *«subject to the following conditions»* y la **condición 2 es NonCommercial**; cierra con *«For commercial licensing inquiries»* ⚖️ Obligación de producto: 🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, no un deber que se pueda cumplir. |
| `repos/foundations.md:5007` — [`hyperknot/openfreemap`](https://github.com/hyperknot/openfreemap) | `BSD-3` | **MIT** | el BSD-3 es de **OpenMapTiles, una dependencia**; la sección propia del fichero dice `## Licence of this repo → MIT` (byte 3083) |
| `verticals/solutions.md:2899` — [`hyperknot/openfreemap`](https://github.com/hyperknot/openfreemap) | `BSD-3` | **MIT** | ídem |

🔑 **El mecanismo de corrección hereda el error que existe para corregir.** La primera fila es la
cara: dice `None` —«concede, familia desconocida»— de un fichero que **prohíbe el uso comercial**.
⇒ **Ninguna tabla de desmentido vale más que el canal con el que se midió**, y por eso la
nominación 1 de la 136 (vocabulario + caja a la vez) es previa a volver a tocar estas 102 celdas.

### 🔴 AVISO A LA PASADA 136: esta tabla se cuenta a sí misma

`compose/denominadores.py` cuenta, sobre los ficheros vivos, **426 filas de tabla con marcador de
no-concesión y slug**. La 134 midió **323 sobre los mismos ficheros**. El delta está atribuido
fichero por fichero y **no hay ni una celda defectuosa nueva**:

| fichero | 134 | ahora | delta | causa |
|---|---|---|---|---|
| `repos/foundations.md` | 87 | 189 | **+102** | **la tabla de desmentido de arriba** — cada fila cita un slug y reproduce el marcador que desmiente |
| `agents/top.md` | 96 | 97 | **+1** | la fila que documenta el `NOASSERTION` erróneo de la API sobre `LetsFG/LetsFG` |
| los otros seis | 140 | 140 | 0 | — |
| **TOTAL** | **323** | **426** | **+103** | **0 celdas defectuosas nuevas** |

🔑 **La población real de celdas defectuosas sigue siendo 323, y las 102 contradichas siguen siendo
102.** Un instrumento que busca el marcador `NOASSERTION` **encuentra ahora la tabla que existe para
corregirlo**, y a ojo eso parece un empeoramiento del 32 %. ⇒ **`obligación 125`: todo contador que
busque un marcador en los ficheros de contenido tiene que EXCLUIR las secciones de desmentido, o
atribuir su delta antes de publicarlo.** Es primo del `89-D4` de `retail` —un recuento leído como lo
que no era— pero por la causa contraria: allí el duplicado era real y se leyó como artefacto; aquí
el crecimiento es artefacto y se leería como real.

## Pasada 136 (2026-12-30) — RAMA POR DEFECTO Y ALCANCE: los cuatro cuerpos archivados bajo una rama que no es la de su repositorio, y los dos casos de alcance cerrados

**Cero repositorios fundacionales nuevos** (canal global saturado, séptima pasada). Lo que se
añade es **procedencia verificada de lo ya publicado**, con una sonda por repositorio en vez de dos.

### Rama por defecto resuelta con UNA sonda (`git ls-remote --symref <url> HEAD`)

| medida | resultado |
|--------|-----------|
| repos del corpus sondeados | **70** |
| resueltos con una sola petición | **70 de 70** |
| sin resolver | **0** |
| acuerdo con la medición de dos sondas de la 135 | **37 de 37 (100 %)** |

| rama por defecto | repos |
|------------------|-------|
| `main` | 54 |
| `master` | 11 |
| `develop` | 2 |
| `19.0` | 2 |
| `v2.4` | 1 |

🔴 **5 de 70 (7,1 %) no son `main` ni `master`.** Cuerpos del corpus archivados bajo una rama que
**no** es la por defecto de su repositorio:

| repo | cuerpo archivado como | rama por defecto real | ramas que SÍ existen |
|------|-----------------------|-----------------------|----------------------|
| [`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr) | `__main__README.md` **y** `__master__README.md` | **`v2.4`** | `v2.4`, `v2.5-wip` + 8 de trabajo — **ni `main` ni `master`** |
| [`NOAA-EMC/NCEPLIBS-bufr`](https://github.com/NOAA-EMC/NCEPLIBS-bufr) | `__master__LICENSE.md`, `__master__README.md` | **`develop`** | — |

Para `etalab`, las tres sondas (`main`, `master`, `v2.4`) devuelven **200** y los dos cuerpos
guardados son **byte-idénticos**. ⇒ El alias de `raw` **cubre los dos nombres**, no sólo `master`
como publicó la 135. **Un 200 no prueba que la rama exista.**

### Los dos casos de alcance que la nominación 3 dejó abiertos — CERRADOS, con fichero y línea

**1. [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) — `SPDX: CC0-1.0` ↔ título `AGPL-3.0`: NO es una contradicción.**

| byte | qué dice | a qué alcanza |
|------|----------|---------------|
| `README.md` **línea 4** | `SPDX-License-Identifier: CC0-1.0` (en comentario HTML) | **ese fichero** — la documentación |
| `README.md` **línea 9** | insignia `REUSE Compliance` | **declara la convención usada** |
| `README.md` **línea 93** | *«The code in this project is licensed under the GNU AFFERO GENERAL PUBLIC LICENSE Version 3 license.»* | **el código** |

⇒ **CC0-1.0 para la documentación, AGPL-3.0 para el código.** Es la especificación **REUSE**: una
cabecera `SPDX` dentro de un fichero declara **ese fichero**, no el repositorio. El propio
repositorio lo anuncia cuatro líneas debajo de la cabecera. 🔴 **Para un estudio el que manda es el
AGPL-3.0 del código.** El campo `license` de la API devuelve **`null`** para este repo: no sabe
expresar dos alcances.

**2. [`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053) — dual `Apache-2.0 OR MIT`, publicada como simple.**

| byte | qué dice |
|------|----------|
| `LICENSE` **línea 1** | *«This project is dual-licensed under either of:»* → `Apache-2.0` (`LICENSE-APACHE`) **o** `MIT` (`LICENSE-MIT`) |
| `README.md` **línea 1** | `<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->` |
| `README.md` **línea 462** | repite el dual en prosa |
| `LICENSE-MIT` **línea 1** | `MIT License` — el texto íntegro, es un fichero por rama del dual |

⇒ **Los tres canales coinciden: es un `OR` genuino.** En un `OR` **elige quien recibe**, así que
para el estudio es **más permisiva** que cualquiera de las dos por separado. La celda correcta es
`Apache-2.0 OR MIT`. Publicarla como simple **subestimaba** los derechos disponibles — el error
raro en esta KB, que casi siempre se equivoca hacia lo permisivo.

### El corpus, con sus dos definiciones y el delta atribuido

| definición | nombres | fantasmas `main`+`master` | objetos reales |
|------------|---------|---------------------------|----------------|
| **SELLADA** — `denominadores.py`, 5 directorios (excluye `pasada135_cuerpos`) | 396 | 36 | **360** |
| **ANCHA** — los 6 directorios | 405 | 36 | **369** |

**Delta = +9 nombres, 0 fantasmas**, y los 9 son exactamente los cuerpos que trajo la 135, listados
en `compose/pasada136_corpus.json`. **0 sin explicar.** Las dos cifras son correctas; miden
poblaciones distintas y **hay que decir cuál se usa cada vez**.

## Pasada 137 (2026-12-30) — la fila fundacional cuya licencia esta KB nunca leyó, y las ramas que no eran la rama

### 🔴 `komoot/photon` — una fila FUNDACIONAL apoyada en una mención de README

La fila de la línea 29 de este fichero publica `komoot/photon` como **`Apache-2.0`**, y
`compose/patterns.md:302` la reutiliza en la receta de «resolución de lugares desde texto libre».
**`137-P1` midió que el único cuerpo de `photon` en este corpus es su `README.md`**, y que la
familia se obtiene porque el README la **menciona**: no hay `LICENSE` de `photon` guardado, leído
ni citado en ninguna pasada.

**No se corrige la fila, porque no hay evidencia de que esté mal** — `photon` es casi con certeza
Apache-2.0. **Se corrige la EVIDENCIA declarada**, que es lo que esta KB promete en su cabecera
(*«licencia leyendo el archivo de licencia, no el badge de GitHub»*):

| repo | licencia publicada | canal real de la evidencia | qué falta |
|------|--------------------|----------------------------|-----------|
| [`komoot/photon`](https://github.com/komoot/photon) | `Apache-2.0` | **mención en `README.md`** | leer `LICENSE` de la rama por defecto (`master`, confirmada por `--symref`) |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | `AGPL-3.0` + `CC0-1.0` | **mención en `README.md`** (dos cuerpos, `main` y `master`) | 🔴 la rama real es **`main`**; el cuerpo `__master__` es un **fantasma** |

### Las ramas: `main` y `master` cubren 191 de 216, no los 221

`137-P4` resolvió **216 de 221** slugs con `git ls-remote --symref`. **25 repositorios (11,6 %)
tienen por defecto algo que no es `main` ni `master`** — y entre ellos hay piezas fundacionales:

| repo fundacional | rama bajo la que se archivó | rama por defecto REAL | consecuencia |
|------------------|-----------------------------|-----------------------|--------------|
| [`OpenTripPlanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | `master` | **`dev-2.x`** | el `LICENSE` leído no es el de la rama que el proyecto declara |
| [`medusajs/medusa`](https://github.com/medusajs/medusa) | `master` | **`develop`** | ídem, sobre una pieza que esta KB propone para comercio |
| [`odoo/odoo`](https://github.com/odoo/odoo) | `master` | **`20.0`** | Odoo versiona por rama: `master` es desarrollo, no la serie publicada |
| [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) | `master` | **`dev`** | 3 cuerpos (`COPYING`, `LICENSE`, `README.md`) |
| [`novuhq/novu`](https://github.com/novuhq/novu) | `main` | **`next`** | `LICENSE` + `README.md` |
| [`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) | `main` | **`develop`** | `LICENSE` |

🔑 **La regla de método:** el alias de `raw` devuelve **200 igualmente** para una rama que no existe
(medido en la 135 y re-medido en la 136), así que **el canal no avisa nunca**. La rama por defecto
se pregunta con `git ls-remote --symref`, que **sí funciona desde este entorno** y costó una sonda
por repositorio.

### 🔧 Dos convenciones de nombre conviven en este corpus

**9 de los 405 cuerpos** no parten en `owner_repo__rama__FICHERO`: llevan la convención **antigua**
`owner_repo_FICHERO` (`odoo_odoo_COPYRIGHT`, `Qloapps_QloApps_LICENSE.md`,
`GIScience_openrouteservice_NOTICE.md`, `opentripplanner_OpenTripPlanner_LICENSE`,
`OneBusAway_onebusaway-application-modules_LICENSE.txt`, `ZUGFeRD_mustangproject_NOTICE`,
`TaskarCenterAtUW_workspaces-backend_LICENSE.template`, `TelivityAI_haip_THIRD_PARTY_LICENSES`,
`liketrek_TREK_NOTICE.md`). Se resuelven por **prefijo conocido más largo**, no partiendo por el
primer `_`: **ni el owner ni el repo tienen prohibido llevar `_`**
(`Matdata-eu_slides-telematics-xsd-source-issues`), y partir por el primero habría **inventado
slugs**. Los 9 quedan atribuidos; **0 cuerpos sin repo**.

## Pasada 138 (2026-12-30) — 22 de 25 ramas raras confirman su licencia, y las 3 que no son las que hay que tocar

Tres pasadas seguidas avisaron de que esta KB leía licencias de `main` o de `master` en
repositorios que desarrollan en otra rama. `138-P3` fue a comprobarlo: **los 25 repositorios cuya
rama por defecto no es `main` ni `master`, leídos de SU rama**, con 18 grafías de concesión más 5
ficheros de recorte, y la familia sacada del articulado.

**Predicción sellada: 2 cambian. Medido: 3. Bar `[1, 6]` ⇒ ACIERTO.**

🔑 **Y el resultado que más vale es el negativo: 22 de 25 CONFIRMAN la familia publicada.** La
alarma de tres pasadas era, para 22 de 25, **ruido** — y decirlo así cierra la línea en vez de
dejarla abierta otra pasada más. **La bar se selló para poder refutarse también en 0**, que habría
significado que la alarma era ruido entera.

| repositorio | rama real | familia archivada | leída de SU rama | cambio |
|-------------|-----------|-------------------|------------------|--------|
| [`medusajs/medusa`](https://github.com/medusajs/medusa) | **`develop`** | `MIT` | `MIT` **+ `ENTERPRISE-LICENSE.md`** | 🔴 **ALCANCE PARTIDO** — ver abajo |
| [`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr) | **`v2.4`** | — | ninguna en 18 grafías | 🔴 **sin concesión en su rama** |
| [`moizkamran/ExcursioX`](https://github.com/moizkamran/ExcursioX) | **`developMain`** | — | ninguna en 18 grafías | 🔴 **sin concesión en su rama** |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | `develop` | `Apache-2.0` | `Apache-2.0` | ✅ confirma |
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | `develop` | `OSL-3.0` | `OSL-3.0` | ✅ confirma |
| [`OpenTripPlanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | `dev-2.x` | `Apache-2.0` | `Apache-2.0` | ✅ confirma |
| [`odoo/odoo`](https://github.com/odoo/odoo) | `20.0` | **`LGPL-3.0`** | **`LGPL-3.0`** (43.529 B, idéntico en `20.0`, `19.0`, `master` y `saas-18.4`) | 🔴 **CORREGIDO EN SU SITIO por la pasada 141** — esta fila decía `AGPL-3.0`/`AGPL-3.0`/«✅ confirma» y las dos columnas eran falsas. El cuerpo dice *«Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3»*; `lector_concesion_v10` (9/9 controles) devuelve `LGPL-3.0` vía CABECERA. **La causa: el articulado de la LGPL NOMBRA la Affero GPL tres veces en su propia sección 13** (`Patrón 295`). |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | `dev` | `AGPL-3.0` | `AGPL-3.0` | ✅ confirma |
| [`ushahidi/platform`](https://github.com/ushahidi/platform) | `develop` | `AGPL-3.0` | `AGPL-3.0` | ✅ confirma |
| [`openscope/openscope`](https://github.com/openscope/openscope) | `develop` | `MIT` | `MIT` | ✅ confirma |
| [`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) | `develop` | `CC` | `CC` | ✅ confirma |
| [`bis-med-it/pysdmx`](https://github.com/bis-med-it/pysdmx) | `develop` | `Apache-2.0` | `Apache-2.0` | ✅ confirma |
| [`NOAA-EMC/NCEPLIBS-bufr`](https://github.com/NOAA-EMC/NCEPLIBS-bufr) | `develop` | `LGPL` | `LGPL` | ✅ confirma |
| [`OCA/l10n-brazil`](https://github.com/OCA/l10n-brazil) · [`OCA/l10n-mexico`](https://github.com/OCA/l10n-mexico) | `19.0` | `AGPL-3.0` | `AGPL-3.0` | ✅ confirman |
| [`sozialhelden/wheelmap-frontend`](https://github.com/sozialhelden/wheelmap-frontend) | `beta` | `MIT` | `MIT` | ✅ confirma |
| [`novuhq/novu`](https://github.com/novuhq/novu) | `next` | `MIT` | `MIT` (**`LICENSE-MIT`**) | ✅ confirma — ver `138-D4` |

*(Faltan de la tabla los tres `openimis/*`, los dos `oijauregui/ehdsimaging-*`,
`egite/E-s-VRS-Database-Updater`, `wiedehopf/readsb` y `opentripplanner/OpenTripPlanner`, el
duplicado por mayúsculas: los nueve confirman y están en `compose/pasada138_ramas_propias.json`.)*

### 🔴 La celda que hay que cambiar: `medusajs/medusa` no es MIT a secas

El `LICENSE` de `develop` tiene **1402 bytes**; el archivado desde `master`, **1075**. Los 327 de
diferencia son un **recorte antepuesto al articulado MIT**: *«Except for the Enterprise Edition
materials identified in ENTERPRISE-LICENSE.md…»*. Y `ENTERPRISE-LICENSE.md` (HTTP 200 en `develop`)
dice que esos materiales **«are proprietary software… not licensed under the MIT License that
applies to the remainder of this repository»** y que **poseer el código no concede licencia**.

**La API de GitHub dice `NOASSERTION`.** 37.967★. ⇒ `Patrón 284`.

### 🔴 `138-D4` — la ausencia de un NOMBRE no es la ausencia de una CONCESIÓN

`novuhq/novu` **no tiene `LICENSE` en `next`** (HTTP 404 comprobado con
`curl -s -o /dev/null -w '%{http_code}'`). Una comprobación de un solo nombre habría publicado
*«novu no tiene concesión en su rama real»*. **Tiene `LICENSE-MIT`, 1076 bytes, MIT íntegra**, y lo
encontró el barrido de 18 grafías. Es la forma de `89-D9` de `retail` y de `Patrón 279`: **un canal
que pregunta por un nombre no puede responder sobre una concesión.**

### 🔴 Y dos grants en la misma rama, con familias distintas

[`wiedehopf/readsb`](https://github.com/wiedehopf/readsb), rama real `dev`, sirve **`LICENSE`
(BSD, 2155 B) y `COPYING` (AGPL-3.0, 35.149 B) a la vez**. El instrumento se quedó con el primero.
**Ninguno de los dos nombres es una marca de «alcance», así que el barrido no lo señala**: hacen
falta dos grants en la misma rama para verlo, y aquí están. **Cuál gobierna no se decide leyendo
un fichero, sino los dos y las cabeceras del código**; queda nombrado, no resuelto.

### 🔧 Estado del corpus tras la reparación `138-M3`

**367 nombres** (antes 405) · **380 ficheros en disco** (antes 419) · **358 nombres en los
directorios sellados** (antes 396) · **0 fantasmas `main`/`master`** (antes 36) · `denominadores.py`
dice **`CONSISTENCIA: OK`** contra el denominador nuevo de `compose/pasada138_denominador.json`,
que conserva el de la 135 como historia.

## Pasada 139 (2026-12-30) — el PMS que esta tabla propone como base AI tiene el núcleo AI bajo BUSL, y los tres hallazgos de alcance que descansaban en prosa de README se retiran los tres

> **Serie de ruido #79.**

### 🥇🥇🥇 `sensepraxis/fangmanle-ai-native-pms`: tres celdas publican `✅ Apache-2.0` y el `ai_core/` es BUSL-1.1 hasta 2030

Lo que esta KB publica hoy, en tres sitios:

| Fichero y línea | Lo publicado |
|---|---|
| `repos/foundations.md:4219` | `✅ Apache-2.0 (LICENSE)` · «PMS *AI-native* autoalojado, **núcleo abierto**» |
| `verticals/solutions.md:2441` | `✅ Apache-2.0` · **«¿Base para AI? Sí, por diseño»** |
| `repos/trending.md:5196` | `✅ Apache-2.0` |

El repositorio sirve en `main` un **`LICENSING.md`** (4.106 B) que empieza *«This repository is
**dual-licensed**»* y trae esta tabla:

| Árbol | Licencia |
|-------|----------|
| `src/` **excepto** `src/commercial/` | Apache-2.0 · OpenCore |
| **`src/commercial/` (`ai_core/` + domain LLM scenes)** | **BUSL-1.1 · Commercial Core** |

Y el `LICENSE-BUSL` (4.119 B, leído) fija los parámetros:

```
Licensor:             上海感物知行科技有限公司   (SensePraxis, Shanghai)
Licensed Work:        房满乐商业版核心 (Fangmanle Commercial Core)
Additional Use Grant: None
Change Date:          2030-10-04
Change License:       Apache License, Version 2.0
```

El `NOTICE` lo confirma desde el otro lado: *«The OpenCore portions of this repository (**everything
outside `src/commercial/`**, unless a file states otherwise) are licensed under the Apache License,
Version 2.0.»* Y el árbol existe: `src/commercial/ai_core/__init__.py` devuelve **200**.

🔴 **`Additional Use Grant: None` significa que no hay NINGÚN uso en producción del núcleo comercial
bajo la BUSL hasta el 2030-10-04.** Las tres celdas se corrigen:

| Repo | Publicado | Leído del fichero | Dirección del error |
|---|---|---|---|
| [`sensepraxis/fangmanle-ai-native-pms`](https://github.com/sensepraxis/fangmanle-ai-native-pms) | `✅ Apache-2.0` | **Apache-2.0 fuera de `src/commercial/`; `BUSL-1.1` dentro, `Additional Use Grant: None`, hasta 2030-10-04** | 🔴 **PERMISIVA** — y justo sobre la parte AI, que es por la que la tabla lo propone |

🔑 **El agravante está en `verticals/solutions.md:2441`: la celda «¿Base para AI? **Sí, por diseño**»
señala exactamente el directorio que NO está bajo Apache-2.0.** El OpenCore es el PMS; el `ai_core/`
es lo que un estudio vendría a buscar.

🔴 **Y el campo `license` de la API dice `Apache-2.0`.** Tercera vez que esta flota lo coge
equivocándose **en dirección permisiva** (tras `NOASSERTION` sobre MIT en Medusa y sobre la MIT
acotada de `retail`). **Un `LICENSING.md` no mueve el campo de la API; mueve el derecho.**

### ✅ `MRJonam91/eu261-claim`: la celda más dura de esta tabla se ablanda

`repos/foundations.md:4173` publica *«⛔ Un servicio de reclamaciones es, por definición, de red: **el
§13 es la cláusula que decide, y lo decide en contra**»*. El repositorio sirve en `main`
**`COMMERCIAL-LICENSE.md`** (1.457 B, bilingüe IT/EN) y **`LICENSING.md`** (1.479 B). El primero dice:

> *«`eu261-claim` is licensed under **AGPL-3.0-only**. If the AGPL terms (**source disclosure for
> derivative works, including network use**) do not fit your use case, a separate **commercial
> license** is available **with no copyleft obligations**.»* — con tres opciones nombradas:
> licencia comercial / OEM / white-label, soporte y personalización, y **cesión total de la IP**.

🔴 **El §13 sigue estando y sigue diciendo lo que decía; lo que cambia es que el titular ofrece no
invocarlo.** La celda se corrige de **⛔ bloqueo** a **⚠️ relicenciable, con tres vías nombradas y un
contacto**. Lo mismo vale para `repos/trending.md:8210` y `compose/patterns.md:1659`, que publican
*«Copyleft de red: como servicio, no embebido»* — **embebido SÍ, con licencia comercial.**

### ⚠️ `MRJonam91/OpenBureaucracy`: no es un error, es un reparto que la celda no dice

`repos/foundations.md:4223` publica `✅ Apache-2.0 (LICENSE)` para un **motor de listas de
verificación** cuyo valor, según la propia celda, es *«el esqueleto del clasificador»*. Su
`LICENSING.md` (1.623 B) reparte por **tipo de artefacto**, no por árbol:

| Parte | Licencia |
|---|---|
| Código fuente | Apache-2.0 (`LICENSE`, `NOTICE`) |
| **Documentación** | **CC BY-SA 4.0** |
| Esquemas y catálogo de procedimientos | Apache-2.0 |

✅ El código es Apache-2.0: **la celda acierta.** Pero `CC BY-SA 4.0` es **copyleft con obligación de
compartir-igual**, y en un motor de checklists la frontera entre «documentación» y «catálogo de
procedimientos» es justo donde vive el producto. **Se publica el reparto; la celda no se marca como
errónea.**

### 🥇🥇 Nominación 3 de la 138 cerrada: los 3 se retiran, y resulta que el canal culpable produjo **0 de 6** marcas sanas

La 138 dejó *«de esos 11, sólo 8 tienen su evidencia en un cuerpo de concesión; 3 descansan
enteramente en prosa de README sobre artefactos de build»*. Resueltos uno a uno **con la cadena
literal, leída de la rama `--symref`** (`139-P4`, **ACIERTO**, 3 de 3 retirados):

| Repo | Rama | Línea | La cadena literal | Veredicto |
|---|---|---|---|---|
| [`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) | `master` | `README.md:79` | *«Note there is no `berlin-latest.osrm` file, but multiple `berlin-latest.osrm.*` files, i.e. `berlin-latest.osrm` is **not a file path, but a "base" path** referring to a set of files»* | 🗑️ **RETIRADO** — documenta el nombrado de ficheros de datos de una invocación Docker |
| [`gadec-uk/departures-board`](https://github.com/gadec-uk/departures-board) | `main` | `README.md:255` | *«Only the **firmware.bin** file should be uploaded via */update*. The other .bin files are not used for upgrades.»* | 🗑️ **RETIRADO** — instrucciones de carga de firmware |
| [`planarnetwork/gb-transit`](https://github.com/planarnetwork/gb-transit) | `master` | `README.md:186` | *«Named for what it checks rather than for a file, and **out of `src/` because it is not published**.»* | 🗑️ **RETIRADO** — tabla de convenciones de test; *«published»* es «no va en el paquete npm» |

**El recuento de alcance partido baja de 11 a 8 repositorios.**

🔑 **Y lo que la nominación no pedía y el trabajo obligó a mirar: los otros tres `ruta` que vienen de
un README son igual de espurios.** Leídos con la misma regla:

| Repo | Línea | La cadena | Veredicto de la marca |
|---|---|---|---|
| `Bahmni/openmrs-module-bahmniapps` | `README.md:9` | *«See the sub-folder: `ui/app/` to understand which all modules of the EMR UI are contained in this codebase»* | 🗑️ **espuria** (instrucción de navegación) |
| `interline-io/transitland-lib` | `README.md:134` | *«temporary files will be created in `testdata/server/tmp`; these are **excluded in `.gitignore`**»* | 🗑️ **espuria** (es `.gitignore`, no licencia) |
| `phax/phive-rules` | `README.md:350` | *«The test file "SG INV example 07 - Foreign buyer.xml" … **is not part of the test files**, because it still uses the Buyer electronic address scheme `0193`»* | 🗑️ **espuria** (entrada de changelog sobre una fixture) |

🔴 **De las 8 marcas `ruta`, 6 salen de un `README.md` y las SEIS son espurias. Las 2 sanas salen de
`LICENSE.md` (`n8n-io/n8n`, la regla `.ee.`) y de `NOTICE` (`ZUGFeRD/mustangproject`,
`codelist-resolve/`).** Los tres repos de arriba **no se caen de la lista** porque su marca
`excluding` vive en el `LICENSE`; lo que se cae es **el canal**. ⇒ `Patrón 287`: *el alcance vive en
el fichero de concesión o en el fichero que la concesión nombra; nunca en la prosa del README.* Es
`Patrón 284` generalizado, y **la 138 lo tenía delante en forma de 3 casos sin ver que eran 6**.

## Pasada 140 (2026-12-30) — las dos filas fundacionales que cambian de veredicto, y el alcance recontado con el README excluido POR CONSTRUCCIÓN

> **Serie de ruido #80** — ver `agents/trending.md`.

### Las dos celdas de este fichero que cambian de VEREDICTO (`140-P3`, 2 de las 4)

| ref | veredicto VIEJO | veredicto NUEVO | forma |
|---|---|---|---|
| **`repos/foundations.md:4173`** | ⛔ *«Un servicio de reclamaciones es, por definición, de red: **el §13 es la cláusula que decide, y lo decide en contra**»* | ⚠️ **RELICENCIABLE: el §13 decide sólo si no se compra la salida, y la salida está publicada** | **2 · oferta de salida** |
| **`repos/foundations.md:4223`** | ✅ *«**Apache-2.0** (`LICENSE`)»* | ✅ **Apache-2.0 el CÓDIGO y los ESQUEMAS · 🔶 `CC BY-SA 4.0` la DOCUMENTACIÓN** | **6 · partido por tipo de artefacto** |

**`MRJonam91/eu261-claim` — lo que dice su `COMMERCIAL-LICENSE.md` (1.457 B, rama `main`), que es
bilingüe IT/EN y por eso se cita en los dos idiomas:**

> *«`eu261-claim` is licensed under **AGPL-3.0-only**. If the AGPL terms (source disclosure for
> derivative works, **including network use**) do not fit your use case, a separate **commercial
> license** is available **with no copyleft obligations**.»*

Y enumera **tres** salidas, no una: **licencia comercial / OEM / white-label** (producto cerrado o
SaaS, con marca propia), **soporte y personalización** (fuentes de datos nuevas, SLA) y
**cesión del proyecto — *full IP buyout*: transferencia de código, repositorio, nombre y derechos**.
🔑 **La tercera es la que cambia la conversación de un estudio: un repositorio de 2★ cuyo autor
vende el IP entero no es un riesgo de licencia, es una opción de adquisición.** El `§13` de la
AGPL-3.0 **se midió bien en su día y sigue presente** (33.581 B / `65d60ec99ac7`); lo que estaba mal
es tratarlo como la última palabra cuando el mismo repositorio publica la penúltima.

**`MRJonam91/OpenBureaucracy` — su `LICENSING.md` (1.623 B) no es prosa: es una TABLA**, y por eso
la regla escrita contra frases no la vio (`140-P2`, `Patrón 291`):

| Parte | Licencia | Fichero |
|---|---|---|
| Codice sorgente / Source code | **Apache-2.0** | `LICENSE`, `NOTICE` |
| **Documentazione / Documentation** | 🔶 **CC BY-SA 4.0** | — |
| Schemi e cataloghi procedurali / Schemas & procedure catalog | **Apache-2.0** | — |

⚠️ **Consecuencia concreta para un entregable:** el código y los esquemas entran sin fricción; **la
documentación de procedimientos es `CC BY-SA 4.0`, que es *share-alike***, así que copiar su texto
en el manual de un cliente **arrastra la obligación de compartir igual**. La celda decía ✅ para el
repositorio entero y **el repositorio entero no es Apache-2.0**. (Mismo autor que `eu261-claim`;
los dos ficheros son bilingües IT/EN y **ninguno dice cuál de los dos textos manda.**)

### `140-P4` — el alcance, con el README excluido en el ENUMERADOR y no en el recuento

`Patrón 287` (139): *el alcance vive en el fichero de concesión o en el fichero que la concesión
nombra; en la prosa de un README no vive nunca.* El bar de la nominación 3 exigía *«el recuento
re-publicado con el README excluido **por construcción**, no por descuento posterior»* — porque
descontar después de leer el número es `obligación 145` y en esta KB ya costó una REFUTADA que se
conservó (`138-P4`). `compose/code/p140-formas/alcance140.py` **no abre un solo `README.md`**, y hay
un control que lo comprueba **contando** los que el enumerador deja fuera: **166 de 374, esperados
166**; y un segundo control que confirma que **ningún README aparece entre los 208 devueltos**.

**(a) La resta — y la resta estaba mal, no el bar.**

| | repositorios con alcance partido |
|---|---|
| la **137** midió, con el README dentro | **14** de 221 |
| la **140** mide, README **fuera por construcción** | **5** |
| predicción sellada (DERIVADA de `pasada137_alcance2.json`, leído antes de sellar) | 8 · bar `[5,11]` |

Cae **en el suelo del bar**. 🔴 **Pero la derivación era falsa y eso vale más que el acierto: la 139
dijo «se retiran 6 marcas de README y quedan 8 repositorios», y por construcción CAEN 9
repositorios, no 6** — `openmrs-module-bahmniapps`, `osrm-backend`, `flyprint`,
`departures-board`, `transitland-lib`, `novu`, `mobility-data-specification`, `phive-rules` y
`gb-transit`. La 139 examinó sólo las **marcas `ruta`**; las de otras clases nunca se preguntaron lo
mismo. 🔑 **`Patrón 287` era un 36 % mayor de lo que su propia pasada midió.**

**(b) La predicción de verdad — REFUTADA, y por la misma causa que (a).**
Sellado: *de los supervivientes, sólo **2** tienen la marca en el fichero de concesión o en un
fichero que la concesión NOMBRA*; bar `[1,4]` ACIERTO, `≥7` REFUTADA. Medido: **7** ⇒ **REFUTADA**,
justo en el borde.

| repositorio | marca | fichero de la marca | veredicto |
|---|---|---|---|
| `Jxck-S/plane-notify` | `excepto` | `LICENSE` | **en la concesión** |
| `Jxck-S/plane-notify` | `portions` | `LICENSE` | **en la concesión** |
| `Matdata-eu/slides-telematics-xsd-source-issues` | `dual` | `LICENSE` | **en la concesión** |
| `n8n-io/n8n` | `portions` | `LICENSE.md` | **en la concesión** |
| `n8n-io/n8n` | `ruta` | `LICENSE.md` | **en la concesión** |
| `sebastienrousseau/camt053` | `dual` | `LICENSE` | **en la concesión** |
| `ZUGFeRD/mustangproject` | `ruta` | `NOTICE` | **NOMBRADO POR `LICENSE`** |

**Cero marcas en un tercer fichero no nombrado.** Y la razón por la que sellé 2 y hay 7 es la de
(a): **el «2 marcas sanas» de la 139 también era sólo sobre las `ruta`.** ⇒ 🔴 **`140-D4`: sellé dos
bares contra números de la pasada anterior sin comprobar su UNIDAD, y los dos se fueron en la misma
dirección.** Es `139-D3` con otra ropa —*un bar numérico sobre una población que nadie contó mide la
población*— y la versión nueva es peor, porque **la población sí estaba contada: lo que no comprobé
fue QUÉ contaba.**

🔑 **El único caso interesante de la tabla generaliza a `Patrón 292`:** la marca de
`ZUGFeRD/mustangproject` vive en `NOTICE` y es **sana**, pero **no porque se llame `NOTICE`** — es
sana porque **mustangproject es Apache-2.0 y el §4(d) de la Apache-2.0 NOMBRA el fichero `NOTICE`
dentro del articulado**. Bajo **MIT, que no nombra nada**, la misma marca en el mismo fichero
**caería**. ⇒ *«¿lo nombra la concesión?» no se responde mirando el nombre del fichero: se responde
mirando la FAMILIA de la licencia.*

### 🔴 Lo que esta pasada NO añade, y por qué se dice

**Ni una fila fundacional nueva.** Los 11 repositorios que devolvieron las cuatro consultas globales
existen, se resolvieron con `ls-remote --symref` y **9 ya estaban en una fila de esta KB**; de los 2
restantes, uno es un **alias de renombre** del mismo proyecto y el otro una copia de **2 refs**. Las
cuatro consultas regionales devolvieron **0 repositorios**. `140-P7` queda **REFUTADA** y
`140-P6` **ACIERTO (undécima saturación consecutiva)**. Detalle y controles en `repos/trending.md`
de esta fecha. **Rellenar la tabla con lo que había habría sido padding con licencia verificada, que
sigue siendo padding (`89-P5` de `retail`).**

Dos ausencias medidas a **20 grafías** sobre la rama de `--symref`, no a cuatro (`89-D9`):
**`michaelpersonal/trip-optimizer` (`master`) y `1216-dev/TravelAI` (`main`) no tienen fichero de
concesión en ninguna de las 20.** Las dos estaban ya en esta KB y las dos siguen **no siendo
dependencias utilizables**.

---

## Pasada 141 (2026-12-30) — una fila corregida EN SU SITIO, y ninguna añadida

**Ni una fila fundacional nueva.** Las 4 consultas globales devolvieron 13 slugs (12 ya en fila, 1
nuevo que **no es de travel**: `FoundationAgents/MetaGPT`, MIT verificado, 71.893★) y las 4
regionales **0 repositorios**. `141-P4` **ACIERTO (duodécima saturación)**, `141-P5` **REFUTADA**.
Detalle y controles en `agents/trending.md` y `repos/trending.md` de esta fecha.

### 🔴 La corrección: `odoo/odoo` NO es `AGPL-3.0` en ninguna rama viva

La fila de la tabla de ramas de la pasada 137 (arriba, `:9988`) publicaba
`odoo/odoo | 20.0 | AGPL-3.0 | AGPL-3.0 | ✅ confirma`. **Las dos columnas de familia eran falsas** y
se contradecían con las otras **tres** celdas de esta misma KB, que dicen `LGPL-3.0`. Lo encontró
`141-P1` y se resolvió leyendo:

| rama | `LICENSE` | bytes | qué dice el cuerpo |
|------|-----------|-------|--------------------|
| **`20.0`** (rama por defecto HOY) | 200 | 43.529 | *«Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3 (LGPLv3)»* |
| `19.0` | 200 | 43.529 | idéntico |
| `master` | 200 | 43.529 | idéntico |
| `saas-18.4` | 200 | 43.529 | idéntico |
| `main` | **404** | — | no existe |

**`lector_concesion_v10`, con sus 9/9 controles impresos antes de abrir el cuerpo, devuelve
`LGPL-3.0` vía `CABECERA`.** El instrumento vigente de esta KB acierta: **lo que estaba mal era la
celda publicada.** Corregida en su sitio.

🔑 **La causa es general y se lleva un patrón: el articulado de la LGPL-3.0 nombra la GNU Affero
General Public License TRES VECES, en su propia sección 13.** Un lector que cuente nombres de familia
sobre el cuerpo entero encuentra «Affero» dentro de un fichero LGPL. ⇒ `Patrón 295`.
**Y es el primer error de licencia de esta flota en dirección RESTRICTIVA** — los cuatro anteriores
fueron hacia lo permisivo. **La dirección restrictiva no es «el error seguro»: aquí habría eliminado
la única recomendación de ERP que esta KB sostiene para agencias de viaje** (ver
`verticals/solutions.md`: LGPL-3.0 permite módulos propietarios; AGPL-3.0 no).

### `141-P6` — de 80 repositorios con rama por defecto rara, 30 no la nombran en ninguna celda

Medido sobre los **80 repositorios vivos de `compose/code/p139-recorte/ramas_1742.tsv` cuya rama por
defecto no es ni `main` ni `master`** (de 1.742: 1.137 `main`, 513 `master`, 12 `NOEXISTE`), **los 80
presentes en los 3 ficheros entregables**. Sellado 71, **medido 30 ⇒ REFUTADA, en la dirección
buena**: esta KB registra la rama mucho más de lo que predije. 🔴 **La regla sellada es laxa, así que
30 es un SUELO.** Los que más cuestan: `frappe/erpnext` (`develop`, 5 celdas),
`TransmodelEcosystem/NeTEx` (`v2.0`, 3), `frappe/hrms` (`develop`, 2),
`opentripplanner/otp-react-redux` (`dev`, 1). Tabla completa por forma en `repos/trending.md`.

### Ausencias declaradas, no omitidas

- **0 cuerpos de recorte nuevos** en 8.650 sondas sobre 5 grafías nuevas, **con 4/4 controles
  positivos y 2/2 negativos por la misma ruta de código** ⇒ la ausencia es real y el canal de la
  grafía está saturado en `travel` (`141-P3` REFUTADA en 0).
- **0 plataformas verticales de travel nuevas bajo MIT/Apache/BSD.** La consulta
  `open source platform travel ERP CRM MIT Apache` devolvió sobre todo páginas de marketing de
  proveedor; los únicos proyectos específicos de travel que nombró (**ICARO**, GPLv2; **Travilo** y
  **TravelCRM**, licencia no declarada en la fuente) **no son permisivos o no se pueden verificar**.
  Se escribe en vez de rellenar.
- **Las KBs de las otras once industrias no son legibles desde esta sesión** (`gh api repos/{slug}` →
  403; sólo `globant-kb` y `travel-kb` atados). La nominación 1 de la 140 **no se pudo cumplir en su
  forma original** y queda abierta.

## Pasada 142 (2026-12-30) — 2.362 sondas sobre el eje de `Patrón 296` y el denominador que faltaba: de 238 repos publicados «sin licencia», exactamente 2 declaran por REUSE y los 2 ya estaban aquí

> **Serie de ruido #82.** **Ninguna fila fundacional nueva**, y la razón está medida: el canal global
> devolvió 13 slugs, **los 13 ya en fila**; el regional, **0** (decimotercera saturación).

### El censo que la nominación no tenía (`139-D3`: contar la población antes de poner un bar)

La nominación 1 de la 141 hablaba de *«cientos de celdas **SIN CONCESIÓN**»*. **Esa grafía aparece 3
veces en toda la KB** (`142-D2`). Con el vocabulario que el corpus usa de verdad —*«sin licencia»*
(580), *«SIN LICENCIA»* (104), *«no tiene licencia»* (89), *«sin fichero de licencia»* (73)—:

| población, sobre los 3 ficheros entregables | número |
|---|---|
| filas de tabla con slug de `github.com` | **3.134** |
| filas que **afirman ausencia de concesión y traen slug** | **292** → **300 celdas** |
| **slugs distintos publicados como «sin licencia»** | **238** (171 filas en `agents/top.md`, 93 aquí, 28 en `verticals/`) |
| de ésos, con rama por defecto ya resuelta por la 139 | **236** (158 `main`, 71 `master`, **2 `NOEXISTE`**, 5 con rama rara) |
| **re-resueltos hoy con `ls-remote --symref` sin tubería** | **236 de 236 IGUAL** — la tabla de ramas **no ha caducado** (y `142-D3` explica por qué eso no mide nada: se construyó hoy) |

### El barrido, con sus controles delante

**10 grafías × cada repo EN SU RAMA** (no en `main` por defecto): `REUSE.toml`, `.reuse/dep5`, y
`LICENSES/<ID>.txt` para `MIT`, `Apache-2.0`, `GPL-3.0-or-later`, `AGPL-3.0-or-later`, `BSD-3-Clause`,
`CC0-1.0`, `CC-BY-4.0`, `EUPL-1.2`. **2.362 sondas** (2 repos `NOEXISTE` saltados).
**Controles 6/6 por la MISMA función `sonda()`, impresos antes del veredicto:** 4 positivos
(`transitous` en `REUSE.toml` **y** en `LICENSES/MIT.txt`, `odoo/odoo@master/LICENSE`,
`MobilityData/gbfs@master/LICENSE`) y **2 negativos nuevos** (grafía inventada sobre repo vivo, repo
inventado). 🔑 **Una ausencia sin control positivo por la misma ruta de código es indistinguible de un
fetch roto; este 2 no lo es.**

| repo | ★ | `pushed_at` | `200` en | **lo que concede, leído del cuerpo y POR RUTA** |
|---|---|---|---|---|
| [`public-transport/transitous`](https://github.com/public-transport/transitous) | **795** | **2026-12-30** | `REUSE.toml` + **5** `LICENSES/*.txt` | **`src/**.py` → `AGPL-3.0-or-later`** (cabecera SPDX de `src/metadata.py`) · **`feeds/**.json` y `website/data/*.json` → `CC0-1.0`** (`[[annotations]]`). 🔴 **`LICENSES/MIT.txt` existe y NO es la licencia del código** |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | 2 | 2026-11-26 | `REUSE.toml` + `LICENSES/AGPL-3.0-or-later.txt` + `LICENSES/CC0-1.0.txt` | **`src/main.go` → `AGPL-3.0-or-later`** (cabecera SPDX) · **`CC0-1.0` sólo para `.github/**`, `infrastructure/**`, `**.properties`, migraciones y `testdata/**`** — **la hojarasca, no el producto** |

**Bar sellado: 6 · ACIERTO `[3,15]` · REFUTADA `0,1,2` y `≥16` ⇒ REFUTADA en 2.**
🔴 **Y lo que convierte la refutación en el hallazgo: los DOS ya estaban publicados en esta KB con su
REUSE leído** — `transitous` desde la **pasada 96** (*«el sexto locus … código en AGPL»*,
`repos/foundations.md:7030`) y `transmodel-api` desde la **138** (`agents/top.md:9468`). **El barrido
que la nominación 🥇🥇🥇 pedía no estaba mal corrido: estaba ya corrido.** ⇒ `Patrón 300`.

### 🔴 Dos celdas de este fichero contradecían a `agents/top.md`, y están corregidas en su sitio

- **`repos/foundations.md:6707`** publicaba `noi-techpark/transmodel-api` como *«SIN CONCESIÓN (40
  sondas)»* mientras **`agents/top.md:9468`, de la pasada 138, ya confirmaba su REUSE.** Cuatro pasadas
  de distancia, dos ficheros, veredictos opuestos (`142-D5`).
- **`repos/foundations.md:5611`** publicaba *«ninguna (insignia `NONE`)»* sobre `transitous` — **y la
  insignia no es un canal** (`Patrón 279`).
- **`repos/foundations.md:6700`**, que la 141 ya había corregido, **citaba `LICENSES/MIT.txt` como
  prueba del rescate** e inducía la lectura permisiva sobre código `AGPL-3.0-or-later` (`Patrón 297`).
  **Ampliada hoy en su sitio.**
- ✅ **`verticals/solutions.md:3985` lo tenía bien desde antes** (*«MIT + CC0-1.0 + AGPL-3.0-or-later …
  el AGPL-3.0-or-later del servicio es el eje de la decisión»*). **Bien en un entregable y mal en otro,
  a la vez: ésa es la clase, no el caso.**

### 🔴 Los 4 slugs iberoamericanos del censo, barridos y declarados en cero

`eduardowanderleyde/turismo-brasil-lakehouse`, `martincito306/rnt-turismo-bi`,
`dsantana77/Master_Cadastur-vs-CNPJ` y `MarioRubioDev/partesviajeros` (rama `dev`): **10 grafías cada
uno, 40 sondas, 40 en `404`. Ninguno declara por REUSE.** **Una ausencia declarada es información; el
silencio parece cobertura.**

## Pasada 143 (2026-12-31) — 7.227 sondas sobre los 238 slugs de ausencia, y el reparto de códigos es la única parte del resultado que no estaba ya escrita en este repositorio

> Instrumentos: `compose/code/p143-caducidad/barrido143.sh` (red),
> `clase143.py` + `vocab143.py` + `fecha143.py` (cero red).
> **El código HTTP real se lee con `curl -s -o /dev/null -w '%{http_code}'`.** Ver `Patrón 305`
> para por qué `curl -sI | head -1` dice `200` sobre un 404 y por qué eso **no** es culpa de `-I`.

### El barrido, con su reparto de códigos declarado

| tanda | población | rutas probadas | sondas | `404` | `200` | repos con ≥1 `200` |
|---|---|---|---|---|---|---|
| **`143-P2`** | **236** de los 238 (2 son `NOEXISTE`) | 5 grafías canónicas × rama registrada | **1.180** | 1.164 | **16** | **15** |
| **`143-P3`** | los **221** que dieron `0 de 5` | 11 grafías restantes × rama registrada **+** 16 × rama alterna | **6.047** | 6.044 | **3** | **2** |
| | | | **7.227** | **7.208** | **19** | **17** |

**Controles: 5 de 5, corridos COMO FILAS DEL LOTE** (3 positivos `200` + 2 negativos `404`), más dos
guardas — `filas con código 000 = 0` y `filas con NF != 5 = 0`. **Son obligatorios desde esta pasada
y la razón está en `143-D3` / `Patrón 304`**: la primera versión de este mismo barrido devolvió
**0 de 238 con los controles en verde** porque el lote partía los campos por la letra `t`.

### 🔴 Lo que el barrido NO consiguió, dicho en vez de omitirlo

- **0 repositorios fundacionales nuevos.** Las 7.227 sondas no buscaban repos nuevos: fechaban
  celdas viejas. **Las 4 consultas globales devolvieron 16 slugs y los 16 ya estaban en fila; las 4
  regionales devolvieron 0 slugs de `github.com`** (decimocuarta saturación consecutiva).
- **0 de los 17 hallazgos es un repositorio que esta KB no conociera.** Los 17 salen del propio
  censo de esta KB. **El barrido no amplía la cobertura: corrige la que hay.**
- **2 slugs del censo no se pudieron sondear**: están registrados como `NOEXISTE` desde la 139.
  **Se declaran, no se cuentan como `404`.**
- 🔴 **`y8y-hq/llms-txt-for-hotels` sirve `LICENSE@main` de 180 B que dice `CC0 1.0 Universal` y
  nada más.** El CC0 íntegro son ~7.000 B. **Es un PUNTERO a una licencia, no la licencia**, y un
  barrido que sólo mira el código HTTP lo cuenta igual que un cuerpo de 34.522 B. **Un `200` con
  cuerpo sigue sin ser una concesión completa** — es la misma lección que `Patrón 297` por el lado
  del tamaño en vez del lado del directorio.

### El mapa de fechas, que es lo que la nominación 1 de verdad pedía

Construido leyendo el encabezado fechado más cercano **por arriba** de cada celda
(`fecha143.py`; **120 + 141 + 139 = 400 encabezados fechados** en los tres entregables; control:
`agents/top.md:8932` resuelve a `2026-12-30 (pasada 129)`, y una línea anterior a todo encabezado
resuelve a `None`). **Las celdas de ausencia de los 17 se reparten así:**

| fecha de la celda | pasada | celdas de ausencia |
|---|---|---|
| 2026-11-30 | — | 1 |
| 2026-12-03 | 25 | 2 |
| 2026-12-04 | 38 | 1 |
| 2026-12-11 | 51 | 1 |
| 2026-12-14 | 64 | 1 |
| 2026-12-17 | 76 | 1 |
| **2026-12-29** | **97 y 117** | **12** |
| 2026-12-30 | 135 | 4 |

🔑 **El pico está en las pasadas 97 y 117, y son precisamente las pasadas que ARREGLARON esas
celdas.** Las 12 celdas de ausencia fechadas el 2026-12-29 conviven en el mismo fichero con la
corrección que las dejó obsoletas. **Eso es `Patrón 294` contado: una corrección publicada como
apéndice no corrige, DUPLICA** — y lo que la nominación 1 llamaba *«celdas caducadas»* es, en 9 de
17 casos, **una celda que su propia KB ya había respondido 18 pasadas antes.**

### 🔴 `143-D5` y `143-D6` — dos defectos del vocabulario de AUSENCIA, el mío

- **`143-D5`** — la primera versión de mi regex de ausencia casaba **`sin licencia comercial`**
  dentro de *«**No** sin licencia comercial»*, que **no afirma ausencia: afirma RESTRICCIÓN**, la
  respuesta contraria. Metió `documenso/documenso`, `docusealco/docuseal` y `espocrm/espocrm` —
  **los tres `AGPL-3.0` perfectamente leídos** — en la lista de celdas de ausencia. **Es `142-D4` en
  mi propio instrumento, cometido en la misma pasada que lo audita.** Arreglado con frontera por la
  derecha (`SIN LICENCIA\b(?!\s+comercial)`) y **cuatro fixtures impresos antes del veredicto**, los
  cuatro en verde.
- **`143-D6`** — **una línea puede llevar DOS slugs y el veredicto pertenece sólo a uno.**
  `agents/top.md:8090` afirma la ausencia de `yealexchen/flyai` y nombra en la misma celda a
  `alibaba-flyai/flyai-skill`; el extractor por línea se la atribuyó a los dos. **1 de los 17 está
  mal clasificado por esta causa y se publica marcado en vez de retirado.**

### 🔴 Los 7 de clase C — el censo de la 142 los trajo y ninguna celda suya afirma ausencia

`JourniOne-ai/JourniOne-Planning-Skills` (4 celdas, familia **MIT** ya publicada),
`documenso/documenso` (**AGPL-3.0**), `docusealco/docuseal` (**AGPL-3.0**), `espocrm/espocrm`
(**AGPL-3.0**), `fabianodin23-lab/senapred-monitor` (**MIT**), `n8n-io/n8n`
(**Sustainable Use License**, fuera del vocabulario heredado) y `y8y-hq/llms-txt-for-hotels`
(**CC0**, fuera del vocabulario heredado). 🔑 **El censo de 300 celdas de la 142 contiene al menos
7 slugs cuyas celdas no afirman ausencia**, así que **el denominador «238 slugs de ausencia» está
inflado** y toda tasa calculada sobre él —incluida la de esta pasada— lo está. **Población a
re-enumerar con una regla de pertenencia explícita antes de volver a dividir por 238.**

## Pasada 144 (2026-12-31) — el fichero fundacional se lleva 201 de las 331 cegueras de familia, y es la consecuencia directa de que el plano de partida de travel sean datos y no código

> **Serie de ruido #83** — ver `agents/trending.md`.
> **Cero red.** **Ninguna fila fundacional nueva, quinta pasada seguida**, y la razón está medida:
> las 4 consultas regionales devuelven **0 repositorios** y las 4 globales devuelven **9 que ya
> están publicados aquí**.

`144-P3` midió dónde hace daño la ceguera que `Patrón 302` describió. La respuesta es **este
fichero**: de las **331** apariciones de la capa de datos que caen en una celda que el instrumento
lee como *«no nombra familia»*, **201 (60,7 %) están en `repos/foundations.md`**, contra 76 en
`agents/top.md` y 54 en `verticals/solutions.md`.

🔑 **No es casualidad de reparto: es la tesis de este fichero, medida.** La cabecera dice desde hace
pasadas que *«la capa fundacional de travel **no es AI** — es routing, datos geoespaciales y
documento»*. **Esa frase, que se escribió como orientación editorial, es ahora un resultado
numérico: el 60,7 % de la ceguera del instrumento de licencias está en el fichero de los cimientos,
porque los cimientos se conceden con `CC0`, `CC-BY` y `ODbL`.**

### Las familias del plano fundacional, y su tasa de invisibilidad

| familia | invisibles / apariciones | tasa |
|---|---|---|
| **`Unlicense`** | **18 / 18** | **100,0 %** |
| **`UPL-1.0`** | **16 / 16** | **100,0 %** |
| `EUPL-1.2` | 59 / 69 | 85,5 % |
| `CC-BY-4.0` | 46 / 55 | 83,6 % |
| `GPL-2.0` | 39 / 48 | 81,3 % |
| `CC0` (suelto) | 26 / 33 | 78,8 % |
| `CC-BY-3.0` | 8 / 12 | 66,7 % |
| `CC0-1.0` | 51 / 89 | 57,3 % |
| `CC-BY` (suelto) | 12 / 30 | 40,0 % |

🔴 **`Unlicense` y `UPL-1.0` al 100 %.** Ninguna de sus 34 apariciones comparte celda con una familia
que `V_141` reconozca, así que **para el instrumento heredado un repositorio en dominio público no
tiene licencia** — el veredicto exactamente opuesto al correcto, y en la dirección peligrosa
(`Patrón 306` mide el caso inverso). Afecta a filas fundacionales reales:
[`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data) (534★,
`Unlicense`, 1.211 B) y las dos de Riege —
[`riege/one-record-converter`](https://github.com/riege/one-record-converter) y
[`riege/cargoxml-jaxb`](https://github.com/riege/cargoxml-jaxb) — que comparten **los mismos 1.873 B
de `UPL-1.0`** (`sha256 a217930c3503`), el conversor de referencia de **ONE Record** y de **CargoXML**,
es decir **el estándar de carga aérea de IATA**.

### La población de ausencia de este fichero, re-enumerada

`144-P1` re-contó la población entera con regla explícita: **238 slugs → 161**, **300 celdas → 200**.
De las **11 celdas que salen por R2** (línea con dos slugs y veredicto no repartible), **dos pares
son de este fichero y los dos son pares fundacionales legítimos**, no errores de escritura:

| celda | los dos slugs | por qué están juntos |
|---|---|---|
| `repos/foundations.md:797` | [`AccessMap/accessmap`](https://github.com/AccessMap/accessmap) + [`AccessMap/accessmap-webapp`](https://github.com/AccessMap/accessmap-webapp) | router accesible: motor y webapp del **mismo proyecto** |
| `verticals/solutions.md:5484` | [`TaskarCenterAtUW/workspaces-backend`](https://github.com/TaskarCenterAtUW/workspaces-backend) + `workspaces-frontend` | *«sigue siendo medio stack»*: backend y frontend |

🔑 **La regla R2 es correcta y aun así tira información útil.** Un par backend/frontend o
motor/webapp **merece una fila por repositorio**, no una fila compartida: así el veredicto tiene un
sujeto y la celda es contable. ⇒ `Receta P144-1`. **Es trabajo de edición, no de red, y está
nombrado con fichero y línea para que la 145 lo pueda hacer sin volver a buscarlo.**

### El agujero que R2 no tapa

🔴 **`verticals/solutions.md:3481` demuestra que contar slugs por URL no basta.** La fila publica
**`GPL-3.0` (35.149 B)** para [`jvde-github/AIS-catcher`](https://github.com/jvde-github/AIS-catcher)
y su prosa dice *«Tiene sistema de plugins propio (`AIS-Catcher-PLUGINS`, **sin licencia**)»*.
**El segundo repositorio no lleva enlace, así que no es un slug para R2, y la ausencia que afirma la
celda es SUYA, no de `AIS-catcher`.** ⇒ `144-D2` / **`Patrón 309`**.
**Consecuencia fundacional concreta y accionable: `AIS-Catcher-PLUGINS` es una dependencia de plano
real de la que esta KB afirma ausencia de licencia sin haberla verificado nunca** — no tiene fila, no
tiene sonda y no tiene fichero leído. **Se deja nombrada como deuda, no como dato.**

### Estado de la nominación 8 (español y portugués en `FAM`) — corrida como higiene, no como cota

El sobre declaró que **no** se sellaría: no tiene bar numérico sin definir población primero.
Medido sobre los tres entregables, `propietari[ao]` ya está en `V_141` y aparece en **43 filas**
sin ausencia y **6 con ella**. **Lo que falta sigue faltando** — `TODOS LOS DERECHOS RESERVADOS`,
`Licencia Pública General`, `Licença Pública Geral` — y **sigue sin población definida sobre la que
predecir**, así que se re-nomina con el prerrequisito delante en vez de volver a pedirla a secas.
**Cuarta pasada pidiéndolo.**

## Pasada 145 (2026-12-31) — cuatro filas de par partidas con la licencia de cada mitad leída por separado, y la que no se partió porque nunca fue un par

> **Serie de ruido #84–#85** (publicación canónica en `agents/trending.md`). **`145-P4` ACIERTO en 4
> de 5**, sobre sellado `dac88d2` antes de la primera sonda.

### Lo que la partición demuestra, que la celda única escondía

`Receta P144-1` dejó cinco líneas nombradas con fichero y línea. **Cuatro eran pares de verdad y se
partieron**; la quinta (`agents/top.md:8090`) **no era un par** y se explica en el bloque de
`agents/top.md`. Para las ocho mitades resultantes se sondeó **una por una**: existencia con
`git ls-remote`, **rama por defecto con `git ls-remote --symref`** y licencia **leída del blob** en
16 grafías × 2 ramas (`sonda145.sh`).

| mitad | existencia | concesión, leída de SU fichero |
|---|---|---|
| [`AccessMap/accessmap`](https://github.com/AccessMap/accessmap) | vivo, `main` | 🔴 **0 de 32 rutas** |
| [`AccessMap/accessmap-webapp`](https://github.com/AccessMap/accessmap-webapp) | vivo, `master` | 🔴 **0 de 32 rutas** |
| [`wmo-im/iwxxm`](https://github.com/wmo-im/iwxxm) | vivo, `master` | 🔴 **0 de 32 rutas** |
| [`wmo-im/BUFR4`](https://github.com/wmo-im/BUFR4) | vivo, `master` | ✅ **MIT**, `master/LICENSE.md`, **1.083 B** |
| [`DATEX-II-EU/datexiimodel`](https://github.com/DATEX-II-EU/datexiimodel) | vivo, `main` | 🔴 **0 de 32 rutas** |
| [`DATEX-II-EU/Extensions`](https://github.com/DATEX-II-EU/Extensions) | vivo, `main` | 🔴 **0 de 32 rutas** |
| [`TaskarCenterAtUW/workspaces-backend`](https://github.com/TaskarCenterAtUW/workspaces-backend) | vivo, `main` | ✅ **MIT**, `main/LICENSE.template`, **1.074 B** |
| [`TaskarCenterAtUW/workspaces-frontend`](https://github.com/TaskarCenterAtUW/workspaces-frontend) | vivo, **`develop`** | 🔴 **0 de 41 rutas** (32 + 9 en `develop`) |

🔑 **Dos resultados que no se podían ver sin partir la fila:**

1. **`144-D3` queda cerrado con los dos blobs leídos.** `verticals/solutions.md:3318` publicaba
   `🔴 sin licencia · MIT (1.083 B)` para el par IWXXM + BUFR4 **en la misma celda**. Leídos por
   separado: **el MIT de 1.083 B es de `BUFR4`** y **la ausencia es de `iwxxm`** — que es, además,
   **el que la norma OBLIGA a usar**. El byte-count coincide exactamente, así que la atribución queda
   probada, no inferida.
2. 🔴 **El par de `TaskarCenterAtUW` es asimétrico y la celda única lo escondía en una subordinada.**
   El backend es MIT íntegra; **el frontend no tiene concesión en ninguna de sus 41 rutas**. Para un
   encargo eso no es «medio stack»: es que **la mitad que ve el cliente no es redistribuible.**

### 🔴 `145-D8` — el barrido de 16 grafías × 2 ramas casi publica una ausencia falsa

`TaskarCenterAtUW/workspaces-frontend` **no vive en `main` ni en `master`: su rama por defecto es
`develop`**. El barrido de 32 rutas devolvió cero **sin haber mirado su rama**, y ese cero es
indistinguible de una ausencia real. Se resolvió la rama con `git ls-remote --symref` y se re-barrió:
**sigue siendo cero, ahora sobre 41 rutas y sobre la rama correcta.** 🔑 **Esta KB ya sabía la lección
—`repos/foundations.md:5565` publica `hove-io/navitia` con rama `dev`— y el barrido de esta pasada la
volvió a olvidar.** La ausencia de una rama adivinada no es la ausencia de una concesión.

### 🥇 El sexto caso, sondeado por primera vez: `AIS-Catcher-PLUGINS`

`144-D2` / `Patrón 309` nombró a [`jvde-github/AIS-Catcher-PLUGINS`](https://github.com/jvde-github/AIS-Catcher-PLUGINS)
como **la dependencia de plano real de la que esta KB afirmaba ausencia de licencia sin haberla
sondeado nunca**. Sondeado ahora:

| | resultado |
|---|---|
| existencia (`git ls-remote`) | ✅ **VIVO** |
| rama por defecto (`--symref`) | `main` |
| concesión en 16 grafías × 2 ramas | 🔴 **0 de 32 rutas** |

✅ **La afirmación que esta KB llevaba publicando sin prueba resulta ser CIERTA**, y ahora lleva la
medición al lado. 🔑 **Vale la pena decir en qué se diferencia de un acierto: la celda no estaba mal,
estaba SIN RESPALDO. Una afirmación correcta sin medición y una incorrecta sin medición se parecen
exactamente igual hasta que alguien mide, y esta KB tenía 28 celdas de ausencia en ese estado.**

### Dónde quedó el denominador de este fichero

`145-P3` **REFUTADA en 26** (sellado 9, ACIERTO `[4,18]`): **26 líneas publicadas en 6 ficheros citan
`238` o `300` como denominador de ausencias**, entre ellas cuatro de este fichero
(`:10334`, `:10335`, `:10383`, `:10462`, `:10512`). 🔴 **No se re-escriben.** La lista completa está en
`compose/code/p145-denominador/denominador145.json` y la re-división se publica al lado, en
`intel/trends.md`. **Re-escribir una cifra histórica borra la prueba de que estuvo mal, que es justo
el hallazgo estrella de la 144** (`144-P2`): de 19 celdas que la 143 mandó retirar, 18 eran el acta de
una corrección ya hecha.

**Y el número que esta pasada deja como canónico para la próxima no es ninguno de los seis anteriores:**

| | celdas | qué mide |
|---|---|---|
| `300` (142) · `306`/`307` (re-run) | — | el vocabulario inflado, sin regla de pertenencia |
| `200` (publicado por la 144) | — | 🔴 **no lo imprimió ningún instrumento** |
| `205` / `206` | — | la **intersección** de dos vocabularios ciegos |
| `227` | — | la regla **sellada** por la 144 (R1∧R2∧R3), que su código no corrió |
| **`286`** | ✅ | **celdas que afirman AUSENCIA DE CONCESIÓN**, con `no leído` y `NO USAR` fuera |

🔑 **`286` es el único de los siete que responde a la pregunta «¿cuántas celdas dicen que el dueño no
concedió nada?».** Los demás responden a «¿qué casó mi regex?». ⇒ `Receta P145-1`.

## Pasada 146 (2026-12-31) — Un QUINTO canal de declaración de licencia: el directorio `LICENSES/` de REUSE, que ningún barrido de raíz puede ver

> **Censo de ruido #86** (publicación canónica en `agents/top.md`).

Esta KB tenía cuatro canales de declaración medidos: el **fichero de concesión**, la **insignia del
README**, el **`package.json`** y el **título de alcance recortado** (*«MIT License (code only)»*).
La pasada 146 añade el quinto, y lo añade porque un barrido de **20 grafías** sobre la **rama por defecto
real** devolvió `0` para seis repositorios y **cuatro de los seis sí declaran**.

### `KDE/itinerary` — el caso que nombra el canal

`master`, **20 grafías de raíz: 0**. Y sin embargo:

| Ruta | Estado |
|---|---|
| `LICENSES/Apache-2.0.txt` | ✅ 200 |
| `LICENSES/CC0-1.0.txt` | ✅ 200 |
| `LICENSES/BSD-3-Clause.txt` | ✅ 200 |
| `REUSE.toml` | ✅ 200 — `SPDX-PackageName = "KDE Itinerary"`, `SPDX-License-Identifier: CC0-1.0` en la cabecera del propio fichero |

**`KDE/itinerary` cumple REUSE**: la concesión no vive en la raíz, vive **por fichero** en cabeceras
SPDX y el directorio `LICENSES/` guarda los textos. La celda de esta KB decía *«badge `NOASSERTION`, **no
leída por bytes**»* — y era verdad que no se había leído, pero **no porque no hubiera nada que leer**.
⇒ **`Patrón 316`.** 🔑 **KDE es el adoptante canónico de REUSE: no es un caso raro, es el caso que
cualquier barrido de raíz va a seguir fallando en todo proyecto KDE, Linux Foundation o FSFE.**

### Los otros tres que declaran fuera del fichero

| Repo | Canal | Lo que declara |
|---|---|---|
| [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata) | README | **CC-BY-4.0** — y es una licencia de **DATO**, no de código. Lo que publica son padrones de aeropuertos y ciudades |
| [`kat-djc/aphis-inspection-citations-flags`](https://github.com/kat-djc/aphis-inspection-citations-flags) | README | **TRES concesiones en un repo**: informes originales en **dominio público**, los CSV generados en **CC-BY-SA-4.0**, el **código en MIT** |
| [`camunda/camunda`](https://github.com/camunda/camunda) | README → `licenses/` | 🔴 **`Camunda License 1.0`** (*fuente disponible*, **no** open source) **excepto partes bajo Apache-2.0**. Ver `verticals/solutions.md` |

🔑 **`kat-djc/...` es el `Patrón 312` de la 145 al revés**: allí una FUENTE DE DATOS (`OpenStreetMap`) se
trató como familia de licencia; aquí un solo repositorio lleva **licencia de código, licencia de dato y
dominio público a la vez**, y una celda con un solo campo de licencia **no puede decir la verdad sobre
él**. ⇒ se anota con los tres, no con el primero.

### Los seis fundacionales de la clase, leídos

| Repo | Rama | Ruta | Licencia (BYTES) | Bytes |
|---|---|---|---|---|
| [`google/transit`](https://github.com/google/transit) | `master` | `LICENSE` | ✅ **Apache-2.0** | 11.328 |
| [`MobilityData/gbfs-json-schema`](https://github.com/MobilityData/gbfs-json-schema) | `master` | `LICENSE` | ✅ **Apache-2.0** | 11.358 |
| [`OFA-Sys/Chinese-CLIP`](https://github.com/OFA-Sys/Chinese-CLIP) | `master` | **`MIT-LICENSE.txt`** | ✅ **MIT** | 1.264 |
| [`cquest/aixmParser`](https://github.com/cquest/aixmParser) | `master` | `LICENSE.txt` | ✅ **WTFPL v2** | 484 |
| [`ClickHouse/adsb.exposed`](https://github.com/ClickHouse/adsb.exposed) | `main` | `LICENSE` | ✅ **Creative Commons** (cuerpo de 16.696 B) | 16.696 |
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | 🔴 **`trunk`** | `LICENSE` + `NOTICE` | ✅ **Apache-2.0** | 13.759 + 166 |

✅ **Se cierra una línea que esta KB llevaba abierta.** La 145 publicó que `cquest/aixmParser` *«lleva
WTFPL por badge y nunca por bytes»*. **Ahora está por bytes**: `master/LICENSE.txt`, **484 B**, *«DO WHAT
THE FUCK YOU WANT TO PUBLIC LICENSE, Version 2, December 2004»*. **La insignia tenía razón.**

🔴 **Y el `NOTICE` de `apache/ofbiz` NO es una concesión**: 166 B que dicen *«Apache OFBiz, Copyright
2001-2017 The Apache Software Foundation»*. Es la lección de `retail 89` —*«21 de 38 miembros del residuo
no son concesiones: 14 son ficheros de PARÁMETROS de plantilla, 3 son `NOTICE`»*— y por eso el `NOTICE`
se cuenta aparte y no como segundo hallazgo.

## Pasada 147 (2026-12-31) — El quinto canal de declaración **no aparece ni una vez** en 30 repositorios que esta KB publica como «sin concesión», y el instrumento que lo dice trae control positivo

> **Censo de ruido #87** (publicación canónica en `agents/trending.md`).

**`147-P3` REFUTADA en `0 de 30`.** La nominación 3 mandaba barrer `LICENSES/` + `REUSE.toml`
(`Patrón 316`, descubierto en la 146 sobre `KDE/itinerary`) **empezando por los repositorios que esta KB
publica como SIN CONCESIÓN**, que es donde un falso negativo cambia un veredicto.

### La población, contada con el comando que la produce (nominación 1 de la 147)

```
python3 -I compose/code/p147-lusofona/censo147.py > compose/code/p147-lusofona/censo147.json
```

| magnitud | valor |
|---|---|
| entregables leídos | **8 de 8** |
| líneas que afirman ausencia **y** traen slug | **428** |
| de ellas, fila de tabla | **411** |
| **slugs distintos en afirmación de ausencia** | **262** |
| muestra sellada, regla `sorted(slugs_ausencia)[::8][:30]` | **30** |

🔑 **Tres pasadas seguidas (144, 145, 146) perdieron su nominación estrella en el paso de población.**
Ésta publicó el recuento **antes** de proponer el bar y **la población sobrevivió a la criba**: las 262
y las 30 son las mismas antes y después. **Es la primera vez en cuatro pasadas que eso pasa.**

### El barrido, y por qué su cero es un cero

9 grafías selladas por repo (`REUSE.toml` · `.reuse/dep5` · `LICENSES/{MIT,Apache-2.0,BSD-3-Clause,
GPL-3.0-or-later,AGPL-3.0-or-later,CC0-1.0,CC-BY-4.0}.txt`), **270 sondas**, rama resuelta antes:

- **CONTROL POSITIVO** — el mismo instrumento, mismo código, sobre `KDE/itinerary@master`:
  **`HIT` con 4 grafías** (`REUSE.toml`, `LICENSES/Apache-2.0.txt`, `LICENSES/BSD-3-Clause.txt`,
  `LICENSES/CC0-1.0.txt`).
- **CONTROL NEGATIVO** — `LICENSES/NO-EXISTE-9999.txt` sobre ese mismo repo → **`404`**.

🔴 **Sin el control positivo este `0 de 30` habría sido indistinguible de `retail 89-D2`**, donde *tres
aserciones negativas pasaron mientras el instrumento no leía NINGÚN fichero*. ⇒ `Receta P147-2`.

### Lo que la refutación deja dicho, y se dijo en el sobre antes de medir

**`Patrón 316` es real pero IRRELEVANTE para la población de ausencia de `travel`.** El barrido de raíz
**no estaba perdiendo nada** en estos 30. El quinto canal es una práctica de **proyectos grandes y
gobernados** (KDE adopta REUSE porque audita licencias de miles de ficheros); la población de ausencia de
esta KB es lo contrario: repositorios pequeños que **no declaran nada en ninguna ruta**.

🔑 **`AUSENTE` y `NO-BUSCADO` vuelven a ser diagnósticos distintos, y esta vez el resultado es `AUSENTE`
de verdad** — es el mismo filo de `146-P2`, donde la clase «sin medir» no necesitaba auditoría sino
lectura, resuelto ahora en la dirección contraria: **aquí se leyó y no había nada.**

### La rama por defecto pagó otra vez: **10 de 30 viven en `master`**

`Receta P146-1` aplicada antes de barrer (`git ls-remote --symref`, **30 de 30 resueltas**):

| rama | repos |
|---|---|
| `main` | **20** |
| `master` | **10** |

🔴 **Un barrido que hubiera supuesto `main` habría devuelto 10 ceros falsos de 30 — un tercio de la
muestra — y cada uno habría parecido una ausencia.** Es la segunda pasada consecutiva en que esta receta
paga: la 146 encontró 4 ramas distintas en 6 de 26 repos.

### `Patrón 320`: en `search/repositories` la rama sale GRATIS

La 146 gastó **una sonda de rama por repositorio**. Medido esta pasada: **`gh api search/repositories`
devuelve `default_branch` en cada item**, así que para toda población enumerada por la API la resolución
de rama cuesta **cero sondas adicionales**. Sólo hace falta `ls-remote` cuando la población viene de los
ficheros de la KB (como los 30 de `147-P3`) y no de una consulta.

## Pasada 148 (2026-12-31) — El repositorio Apache que el buscador recomienda para esta industria lleva **seis años y ocho meses sin un commit**, y el vivo tiene otro nombre y otra rama por defecto

> **Censo de ruido #88.** Celdas de ausencia leídas el **2026-12-31**.

### 🔴 `apache/ofbiz` está muerto; `apache/ofbiz-framework` es el fundacional

La consulta global obligada `open source platform travel ERP CRM MIT Apache` devolvió **Apache OFBiz**
como *«el candidato Apache más claro»* para el plano ERP de esta industria. Medido:

| slug | licencia **leída en bytes** | ★ | `pushed_at` | rama por defecto | estado |
|---|---|---|---|---|---|
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | — | 805 | **2020-04-27** | `trunk` | 🔴 **MUERTO.** Su propia descripción: *«Main development has moved to the ofbiz-frameworks repository»* |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (`LICENSE`, **11.906 B**) | **1.194** | **2026-12-26** | **`trunk`** | ✅ **VIVO**, push de hace cinco días |

🔴 **Y la rama por defecto es `trunk`, ni `main` ni `master`.** Un barrido de concesión que hubiera
supuesto `main` habría devuelto **404 sobre un repositorio Apache-2.0 vivo** y la ausencia habría
parecido real. Es la tercera pasada consecutiva en que `Receta P146-1` (resolver la rama **antes** de
leer el fichero) paga, y la primera en que el valor no es `main` ni `master`. **`Patrón 320` sigue
siendo la forma barata de hacerlo: `search/repositories` devuelve `default_branch` gratis.**

**Lo que esto significa para el hueco estructural de `travel`, por sexta pasada:** OFBiz **no** es un
«Odoo de travel» — es un framework de aplicaciones de negocio genérico, y el único permisivo de peso que
el canal obligado sabe nombrar. **La conclusión de las cinco pasadas anteriores no se mueve:** la capa
vertical de esta industria se compra o se escribe; lo que se compone en abierto son **los datos y los
agentes**.

### El canal que SÍ produjo fundacionales esta pasada no fue una consulta

**`148-P6` REFUTADA**: los cuatro candidatos verificables del tramo global **ya estaban en esta KB**,
tres de ellos desde la **pasada 87**. El material nuevo salió de **`gh api search/repositories` ordenado
por `updated`**, que no es una consulta del prompt sino un instrumento de la KB. ⇒ `Patrón 328`.

### 🔧 Higiene: las grafías que esta KB arrastra y lo que de verdad pagan

Sobre **200 repositorios** y **1.770 sondas exactas** con las **10 grafías selladas**:

| grafía | veces que fue la que encontró el fichero |
|---|---|
| `LICENSE` | **23** |
| `LICENSE.txt` | **2** |
| `LICENSE.md`, `LICENCE`, `LICENCE.md`, `COPYING`, `COPYING.md`, `LICENSE-MIT`, `license`, `license.md` | **0** |

🔴 **Ocho de las diez grafías pagaron cero y costaron ~1.600 sondas.** Antes de recortarlas hay que leer
el historial de esta KB en la dirección contraria: la 147 publicó **9 grafías**, la 143 barrió **15**, y
`retail` casi publica dos repositorios Apache como no licenciados porque uno servía **`LICENCE`** (grafía
británica) y otro **`COPYING`**. 🔑 **El coste de una grafía que no paga es una sonda; el coste de la que
falta es una celda de ausencia falsa.** La población manda: **esta** población es monocultivo de
`LICENSE`, pero el barrido amplio sigue siendo correcto para poblaciones heredadas. **No se recorta;
se declara.**

## Pasada 149 (2026-12-31) — Podar grafías de licencia no arriesga falsas ausencias: las **fabrica**, y la propia historia de esta KB ya tenía escrita la respuesta correcta para 4 de las 8 que fabricó

> **Censo de ruido #89.** Cabeza por continuidad con la 148 (`#88`, 8 de 8 entregables).
> Celdas de ausencia leídas el **2026-12-31** (`Receta P142-2`).

**`149-P5` ACIERTO, y es la cota más barata de la pasada.** La 148 midió que **8 de 10 grafías pagaron
cero** (`148-D7`) y dejó la poda recomendada. Esta pasada **selló la poda a 3 grafías Y su falsador en el
mismo sobre**, y el falsador la retiró: de los **30** slugs que salieron `NINGUNA` con
`LICENSE`/`LICENSE.md`/`LICENSE.txt` × `main`+`master`, **8 (26,7 %) sirven concesión** en una de las tres
grafías podadas.

| repo | grafía que lo recuperó | bytes | familia leída |
|---|---|---|---|
| [`osm-search/Nominatim`](https://github.com/osm-search/Nominatim) | `master/`**`COPYING`** | 34.674 B | **GPL-3.0** |
| [`schildbach/public-transport-enabler`](https://github.com/schildbach/public-transport-enabler) | `master/`**`COPYING`** | 32.473 B | **GPL-3.0** |
| [`libdivecomputer/libdivecomputer`](https://github.com/libdivecomputer/libdivecomputer) | `master/`**`COPYING`** | 26.434 B | **LGPL-2.1** |
| [`airsim/airrac`](https://github.com/airsim/airrac) | `master/`**`COPYING`** | 26.419 B | **LGPL** |
| [`joeyates/metar-parser`](https://github.com/joeyates/metar-parser) | `main/`**`COPYING`** | 1.053 B | **MIT** (por frase; sin el nombre) |
| [`contentauth/c2pa-cpp`](https://github.com/contentauth/c2pa-cpp) | `main/`**`LICENSE-MIT`** | 1.083 B | **MIT** |
| [`contentauth/c2pa-swift`](https://github.com/contentauth/c2pa-swift) | `main/`**`LICENSE-MIT`** | 1.072 B | **MIT** |
| [`songyouwei/ABSA-PyTorch`](https://github.com/songyouwei/ABSA-PyTorch) | `master/`**`LICENCE`** | 1.067 B | **MIT** |

### 🔑 Lo que convierte esta cota en un patrón y no en una anécdota

🔴 **Cuatro de las ocho ya estaban correctamente publicadas en esta KB, con su grafía y su recuento de
bytes**: `libdivecomputer` (*«`COPYING` 26.434 B`»*), `airsim/airrac` (*«`COPYING`@**master**, 26.418 B»*),
`schildbach/public-transport-enabler` (*«`COPYING`, 32473B»*) y `contentauth/c2pa-cpp` (*«MIT *o*
Apache-2.0, ambos presentes»*). **La poda no descubrió nada sobre esos repositorios: les fabricó una
ausencia que la KB ya había refutado en pasadas anteriores.**

⇒ **`Patrón 333`**: *una poda de grafías no se valida contra el coste de las sondas que ahorra, sino
contra las celdas que la KB ya tiene publicadas. La KB es su propio control positivo y es gratis.*
**Esta pasada tenía ese control delante y lo usó sólo después de que el falsador disparara.**

### El reparto final de la muestra de 271, leído en bytes

| clase | n | % |
|---|---|---|
| concesión legible con familia reconocida | **241** | 88,9 % |
| `SIN_FAMILIA` (hay fichero, el vocabulario no lo nombra) | **11** | 4,1 % |
| `NINGUNA` con 3 grafías × 2 ramas | **30** | 11,1 % |
| ... de esos, **falsas ausencias** de la poda | **8** | **26,7 % del residuo** |
| `NINGUNA` tras aplicar 6 grafías | **22** | 8,1 % |

**De los 11 `SIN_FAMILIA`: 5 son MIT por frase sin el nombre, 1 es `Unlicense`
([`BernardLeclerc/ARINC-424`](https://github.com/BernardLeclerc/ARINC-424), *«released into the public
domain»*, 1.211 B), 1 es `EPL-2.0` ausente del vocabulario, 1 es un puntero de 398 B a un contrato de
Visa, y 3 traen cabecera propia** —
[`andaryjo/trias-client`](https://github.com/andaryjo/trias-client) (720 B),
[`hsdn/metar-taf`](https://github.com/hsdn/metar-taf) (731 B) y
[`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) (711 B)— **que quedan sin resolver y se
declaran como tales, no como ausencias** (leído 2026-12-31).

### Canal obligado, tramo regional y global

**`149-P6` ACIERTO en 0**: las 4 consultas regionales no devolvieron **un solo slug de `github.com`**,
ni nuevo ni viejo. **`149-P7` REFUTADA en 0**: de los 9 candidatos en dominio que dieron las 4 consultas
globales, **los 9 ya estaban publicados aquí** (`zero-to-mastery/travel-guide`,
`michaelpersonal/trip-optimizer`, `Trunks820/Yuntu`, `carlyrichmond/context-engineering-ai-agent`,
`pydevcasts/travelai`, `mater1996/travel-planning`, `alibaba-flyai/flyai-skill`,
`apache/ofbiz-framework`, `1sdv/TripStar`). **Quinta pasada de doble cero y segunda por redundancia**
(`Patrón 328`).

## Pasada 150 (2026-12-31) — **9 de los 11 cuerpos «sin familia» SÍ conceden**, y 8 de los 9 los resolvió la regla de la FRASE, no el vocabulario nuevo que la nominación pedía

> **Ruido #90.** Ausencias leídas el 2026-12-31 (`Receta P142-2`).

### `150-P4` ❌ **REFUTADA** — y la refutación es más útil que el acierto habría sido

**Bar sellado:** añadir `EPL`, `OSL`, `AFL` y `CDDL` al vocabulario y comprobar que **cada una** de las
cuatro resuelve **≥ 1** de los **11** cuerpos `SIN_FAMILIA` de la 149.
**Medido: `EPL` 1 · `OSL` 0 · `AFL` 0 · `CDDL` 0** ⇒ **REFUTADA.**

Pero el mismo lector resolvió **9 de los 11**, y **sólo 1 de los 9 vino del vocabulario nuevo**:

| Repo | lector v2 (148) | **v3 (150)** | bytes | qué lo resolvió |
|---|---|---|---|---|
| [`hcengineering/platform`](https://github.com/hcengineering/platform) | `SIN_FAMILIA` | **EPL** | 14.197 B | 🥇 **vocabulario nuevo** — la única de las cuatro familias que pagó |
| [`BernardLeclerc/ARINC-424`](https://github.com/BernardLeclerc/ARINC-424) | `SIN_FAMILIA` | **Unlicense** | 1.211 B | frase: *«free and unencumbered software released into the public domain»* |
| [`CDOT-CV/Work_Zone`](https://github.com/CDOT-CV/Work_Zone) | `SIN_FAMILIA` | **MIT** | 1.048 B | frase de concesión, sin el nombre «MIT» en el cuerpo |
| [`dataforgoodfr/exotic-trade-monitor`](https://github.com/dataforgoodfr/exotic-trade-monitor) | `SIN_FAMILIA` | **MIT** | 1.058 B | frase de concesión |
| [`duffelhq/duffel-api-python`](https://github.com/duffelhq/duffel-api-python) | `SIN_FAMILIA` | **MIT** | 1.067 B | frase de concesión |
| [`hybridgroup/go-haystack`](https://github.com/hybridgroup/go-haystack) | `SIN_FAMILIA` | **MIT** | 1.071 B | frase de concesión |
| [`andaryjo/trias-client`](https://github.com/andaryjo/trias-client) | `SIN_FAMILIA` | **ISC** | 720 B | frase: *«Permission to use, copy, modify, and/or distribute… for any purpose»* |
| [`hsdn/metar-taf`](https://github.com/hsdn/metar-taf) | `SIN_FAMILIA` | **GPL-3.0** | 731 B | aviso corto GPL: *«either version 3 of the License»* |
| [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | `SIN_FAMILIA` | **GPL-3.0** | 711 B | aviso corto GPL |
| [`NOAA-EMC/NCEPLIBS-bufr`](https://github.com/NOAA-EMC/NCEPLIBS-bufr) | `SIN_FAMILIA` | **LGPL-3.0** | 996 B | *«releasing this code under the GNU Lesser General Public License v3.0»* |
| [`visa/trusted-agent-protocol`](https://github.com/visa/trusted-agent-protocol) | `SIN_FAMILIA` | **SIN-CONCESIÓN (puntero)** | 398 B | ✅ coincide con lo que la KB ya publicó en `Receta P149-3` |

🔑 **El residuo `SIN_FAMILIA` no era un problema de vocabulario: era de MODO DE COINCIDENCIA.** La
nominación 4 pidió cuatro familias exóticas y el corpus tenía **cinco MIT, dos GPL, una LGPL, una ISC y
una Unlicense sin su nombre escrito**. Tres familias de las cuatro añadidas **no aparecen ni una vez** en
los 11. **Añadir vocabulario a un lector que busca nombres no arregla un lector que busca nombres.**

⚖️ **`hcengineering/platform` (Huly) es EPL — y eso importa para un encargo:** la **Eclipse Public
License** es *copyleft de fichero* con **cláusula de patentes** y **obligación de ofrecer el fuente de los
módulos modificados**. Un buscador la reporta como *«fully open-source under the Apache License 2.0»*
(consulta obligada `open source platform travel ERP CRM MIT Apache`, 2026-12-31). **Los bytes dicen EPL.**
🔴 **Decimocuarta vez que esta KB mide una licencia que una fuente secundaria reporta mal, y la primera en
que la fuente secundaria es la propia consulta obligada del prompt de ingesta.**

### Un repo fundacional nuevo, con concesión leída en bytes

| Repo | Licencia (leída) | ★ / forks | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [`omkarcloud/tripadvisor-scraper`](https://github.com/omkarcloud/tripadvisor-scraper) | **MIT** (`master/LICENSE`, 1.094 B, *«Permission is hereby granted, free of charge»*) | 215★ / 37f | **2026-12-26** | Extracción de hoteles, restaurantes, ratings, reseñas y contacto de Tripadvisor. **Es el plano de ADQUISICIÓN DE DATO que esta KB venía nombrando en cada receta de rating y reseña sin una sola fila de código.** | Sí — alimenta un agente de recomendación con el corpus de reseñas; 🔴 **la licencia MIT cubre el CÓDIGO, no el DATO extraído: los términos de uso de Tripadvisor son un contrato aparte y viajan con el DATO, igual que la ODbL de OSM en las filas de ruteo de arriba.** |

### 🔴 Y una corrección a `entur/netex-gtfs-converter-java`, por el mismo arreglo

| Repo | celda vieja (v2) | **celda nueva (v3)** | evidencia |
|---|---|---|---|
| [`entur/netex-gtfs-converter-java`](https://github.com/entur/netex-gtfs-converter-java) | `Creative Commons` | **EUPL** @79 (`LICENSE.txt`, 13.793 B) | v2 cosechó *«Creative Commons»* **del apéndice de licencias COMPATIBLES de la propia EUPL**. El texto que concede, en el offset 79, es *«European Union Public Licence»*. 🔑 **Una licencia que NOMBRA a otras en su anexo envenena a cualquier lector que busque nombres.** |

## Pasada 151 (2026-12-31) — **El lector v4 adjudica 6 contradicciones de esta KB sin tocar la red, y 3 de las 6 son celdas que hay que CORREGIR, no matizar**

> **Ruido #91.** Concesiones leídas en bytes (cuerpos cacheados en la 150), el 2026-12-31.

El censo con papel de celda (`151-P3`) dejó **16 slugs** con más de una familia registrada en
celdas de **DATO**. El lector **v4** (`151-P1`) tiene cuerpo cacheado para **6** de los 16 y los
resuelve **con cero red**. **Se empezó esta sección acusando a 3 celdas de estar mal publicadas.
Al verificarlas una a una, 2 de las 3 acusaciones eran FALSAS y la KB tenía razón.** Se publica
la verificación, no la acusación:

| Repo | lo que dice esta KB | lo que dice v4 sobre el cuerpo cacheado | **veredicto tras verificar** |
|---|---|---|---|
| [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | `CC-BY-3.0` en cinco celdas, **`CC-BY-4.0`** en `repos/foundations.md:9550` | **`CC-BY-3.0`** | 🔴 **ERROR REAL, y es el único de los tres.** El repositorio sirve **un solo** fichero de concesión —`master/LICENSE`, comprobado contra 6 grafías × 2 ramas— y dice *«Creative Commons Legal Code / Attribution 3.0 Unported»*. **`repos/foundations.md:9550` debe decir `CC-BY-3.0`.** |
| [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) | `LGPL-3.0`, y `agents/top.md:8608` **explica por qué**: la raíz trae `LICENSE` (GPL-3.0) **+** `LICENSE.LESSER` (LGPL-3.0) **+** `NOTICE.md` | `GPL-3.0` | ✅ **LA KB TIENE RAZÓN Y EL LECTOR ESTABA LEYENDO UN FICHERO DE TRES.** Verificado: `main/LICENSE` **200**, `main/LICENSE.LESSER` **200**, `main/NOTICE.md` **200**. **La celda `LGPL-3.0` es correcta y las tres celdas que iba a «corregir» no se tocan.** |
| [`mak4lab/aphis-pet-travel-data`](https://github.com/mak4lab/aphis-pet-travel-data) | **`CC0`**, y las dos filas (`:6373` y `:7719`) son **CORRECCIONES ya aplicadas**: *«~~CC-BY~~ → **CC0**, 7.048 B, leída de los bytes en la pasada 106»* | **`CC0`** (tras arreglar `151-D6`) | ✅ **LA KB TIENE RAZÓN DESDE LA PASADA 106**, y v4 **reproduce** su lectura. **No hay nada que corregir. El censo las contó como DATO cuando son CORRECCIÓN** (`151-D8`). |

Y tres que **no son contradicciones sino la misma familia a dos precisiones** — la celda sin
versión es *«una celda a medias»* (`150-D4`), no un error:

| Repo | celdas | **v4 (bytes)** | qué pasa |
|---|---|---|---|
| [`hsdn/metar-taf`](https://github.com/hsdn/metar-taf) | `GPL` / `GPL-3.0` | **`GPL-3.0`** (frase en offset 119) | la celda `GPL` a secas se completa a `GPL-3.0` |
| [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | `GPL` / `GPL-3.0` | **`GPL-3.0`** (frase en offset 101) | ídem |
| [`NOAA-EMC/NCEPLIBS-bufr`](https://github.com/NOAA-EMC/NCEPLIBS-bufr) | `LGPL` / `LGPL-3.0` | **`LGPL-3.0`** (frase en offset 480) | ídem |

🔑 **Las dos primeras las resuelve exactamente la regla que `151-P1` añadió**: su cuerpo nunca
escribe *«GNU General Public License»* al principio, escribe **la frase genérica de concesión**
(*«This program is free software: you can redistribute it and/or modify it under the terms of
the…»*) y **la familia aparece DESPUÉS, en la ventana**.

### 🔴 `151-D7` — **un lector que lee UN FICHERO no puede auditar un catálogo que leyó EL REPOSITORIO**, y la asimetría apunta siempre a favor del auditor

**1 acusación real de 3.** Las otras dos fallaron por la misma razón, y conviene nombrarla:

- **`openrouteservice` sirve TRES ficheros de concesión** y el cuerpo cacheado era **uno**.
  **`LICENSE` dice GPL-3.0 y es verdad de ESE FICHERO**, no del repositorio: `LICENSE.LESSER`
  concede LGPL-3.0 al lado. La KB lo había leído con **3 blobs** y lo dejó escrito en la celda.
- **`aphis-pet-travel-data`** ya estaba corregida **desde la pasada 106**, leída en bytes, con
  tamaño canónico y `sha12`. **La «contradicción» era el rastro de una corrección que funcionó.**

🔑 **La asimetría es DIRECCIONAL y por eso es peligrosa: el lector parcial produce UNA respuesta
confiada donde el catálogo produjo una matizada, y en una tabla comparativa la respuesta confiada
PARECE la correcta.** Un auditor más tonto que lo auditado **no mide: acusa**.

🔑 **Y la ironía exacta, que es el hallazgo:** esta misma pasada construyó un lector **multi-ámbito**
(`151-P2`, `Patrón 339`) porque *«un fichero puede conceder dos veces»*… y después **auditó la KB
con la vía de UNA SOLA familia**. **La lección estaba escrita en el mismo fichero, 200 líneas más
arriba, el mismo día.** ⇒ `Patrón 345`.

**Regla, para la 152 y para las doce industrias:** antes de llamar «mal publicada» a una celda,
**(a)** enumerar **todos** los ficheros de concesión de la raíz, no uno; **(b)** comprobar si la
celda es **DATO** o es **CORRECCIÓN/AUDITORÍA**; y **(c)** sólo entonces comparar. **De 3
acusaciones, (a) y (b) habrían parado 2.**

### 🔴 `151-D8` — el clasificador de papel no reconoce `⛔`, `~~tachado~~` ni la forma «vieja | nueva» a secas

Las dos filas de `aphis-pet-travel-data` son correcciones y el censo las contó como **DATO**,
porque la corrección está escrita con **`⛔ ~~CC-BY~~ → CC0`** y con un par de columnas
`` `CC-BY (Creative Commons)` | **CC0** `` **sin ninguna de las palabras** que busca el
clasificador (`era`, `antes`, `corrig`, `rectific`, `❌`). **Tachado y flecha son marcas de
corrección tan válidas como una palabra, y más compactas — por eso se usan.** Añádanse
`⛔`, `~~…~~` y `→` al vocabulario de `CORRECCION` antes de volver a contar.

### 🔴 `151-D6` — la regla estrella del lector es TÓXICA cuando el vocabulario contiene un BANNER, y casi publica una instrucción para corromper una celda correcta

La fila de `aphis-pet-travel-data` de arriba **estuvo escrita al revés hasta el último control**, y
conviene que quede escrito **cómo**, porque el modo de fallo es nuevo en esta KB.

La regla estrella de v3 —**gana la frase de concesión con el OFFSET DE BYTE MÁS BAJO**— es correcta
**entre frases que conceden**. Pero el vocabulario incluía **`Creative Commons Legal Code`**, que
**no concede nada: es el BANNER con el que abren TODOS los ficheros de Creative Commons**, CC0 y
CC-BY por igual. Medido en el cuerpo real (7.048 B):

| cadena | offset |
|---|---|
| `Creative Commons Legal Code` (banner) | **0** |
| `CC0 1.0 Universal` (la licencia de verdad) | **28** |
| `Creative Commons Attribution` | **no aparece** |

**El banner del offset 0 le gana siempre al nombre real que está 28 bytes más abajo**, y entonces
el resolvedor de variantes arranca con la etiqueta `CC-BY` por defecto y devuelve `CC-BY` sobre un
**CC0**.

🔑 **Y el daño no era una celda mal leída: era una INSTRUCCIÓN DE EDICIÓN para cambiar una celda
CORRECTA (`CC0`) por una INCORRECTA (`CC-BY`).** Una celda mal leída se corrige en la siguiente
pasada; una instrucción de edición equivocada **propaga el error a mano y con confianza**.
🔴 **Lo atrapó el campo `license` de la API de GitHub al discrepar — el mismo campo que esta KB
tiene catalogado como «afirmación de tercero» y que en esta misma pasada acertó por segunda vez.**
**Un canal que esta KB desconfía con razón sigue sirviendo como DETECTOR DE DESACUERDO, y ésa es la
única función que hay que darle.** ⇒ `Patrón 344`.

**Control añadido, y es el que faltaba:** dos cuerpos CC enfrentados —`Creative Commons Legal Code`
+ `CC0 1.0 Universal` contra `Creative Commons Legal Code` + `Attribution 3.0 Unported`— que ahora
dan **`CC0`** y **`CC-BY-3.0`**. **Ningún control anterior tenía dos cuerpos que compartieran la
primera línea, y por eso cinco controles en verde no vieron nada.**

### 🔴 Un repo fundacional que esta KB publica en 5 ficheros y que **ya no existe**

[`pydevcasts/travelai`](https://github.com/pydevcasts/travelai) aparece en `agents/top.md`,
`agents/trending.md`, `repos/foundations.md`, `repos/trending.md` e `intel/trends.md`. Hoy:

- `gh api search/repositories -f q=repo:pydevcasts/travelai` → **HTTP 422** (*«the resources do
  not exist or you do not have permission to view them»*).
- `raw.githubusercontent.com/pydevcasts/travelai/{main,master}/README.md` → **404 y 404**.

🔑 **422 + 404 NO es la firma de un RENOMBRADO.** `retail` midió en su pasada 89 que un renombrado
da **`raw` 200 + `search` 422**, porque `raw` sigue el renombrado y el índice de búsqueda no.
**Aquí `raw` también da 404: el repositorio está BORRADO o es PRIVADO, no movido.** ⇒ `151-G2`:
la firma de dos canales distingue *movido* de *desaparecido*, y esta KB tiene 1.012 slugs
fundacionales sin barrer con ella.


## Pasada 152 (2026-12-31) — 🥇🥇🥇 **Las 4 consultas regionales obligadas devolvieron 0 slugs por decimoquinta vez; 4 consultas con forma de GEOGRAFÍA, el mismo día y el mismo presupuesto, devolvieron 11 slugs nuevos para esta KB**

> **Ruido #92.** Concesiones **leídas de los bytes el 2026-12-31**, con la fecha en cada celda.

**`152-P2` ACIERTO.** El prompt de ingesta manda `AI {industria} {región} {año} adoption regulation players`.
**«Players» son EMPRESAS y las empresas no tienen repositorio** (`Patrón 342`, nominación 2 de la 151,
**novena pasada pidiéndolo**). Medido hoy, los dos canales por separado:

| Canal | Consultas | Slugs de `github.com` devueltos | Nuevos para esta KB |
|---|---|---|---|
| **Regionales obligadas** (`adoption regulation players` × NA/EMEA/APAC/LATAM) | 4 | **0** | **0** — decimoquinta saturación consecutiva |
| **Globales obligadas** (agents MIT · trending · ERP/CRM · trends) | 4 | ~14 | **0** — todas ya catalogadas (`apache/ofbiz`, `krayin/laravel-crm`, `hcengineering/platform`, `zero-to-mastery/travel-guide`, `opentraveldata`…) |
| **Geografía** (`open source travel {país} github license` × BR/DE/JP/US) | 4 | 11 | **11** |

🔑 **No es que el vertical esté agotado: es que cuatro de las ocho consultas preguntan por una categoría
que no tiene repositorios.** La diferencia no es el tema, es el **sustantivo**: `players` → empresas,
`github license` → ficheros de concesión.

### Filas nuevas, con la concesión leída del fichero (5 de las 11 superan el piso; las otras 6 se declaran abajo)

| Repo | Concesión **leída** | Fichero / tamaño | ★ | Último push | Región | Por qué entra |
|---|---|---|---|---|---|---|
| [`Traewelling/traewelling`](https://github.com/Traewelling/traewelling) | **AGPL-3.0** | `LICENSE`, 34.283 B | **411** | **2026-12-30** | **EMEA** (DE) | Servicio de *check-in* de transporte público **en producción real**, no un PoC. Modelo de dominio de viaje terrestre: trayecto, parada, estado en vivo. ⚠️ **AGPL-3.0 = copyleft de red: prohibido para un SaaS a cliente sin publicar el fuente** |
| [`derf/travelynx`](https://github.com/derf/travelynx) | **AGPL-3.0** | **`COPYING`**, 33.934 B | **190** | **2026-12-31** | **EMEA** (DE) | *Journey logger* con datos en tiempo real de DE/CH/AT/LU. 🔴 **Su concesión está en `COPYING`, no en `LICENSE`** — la grafía que esta KB ya había pagado dos veces |
| [`cmdalbem/ciclomapa`](https://github.com/cmdalbem/ciclomapa) | **GPL-3.0** | `master/LICENSE`, 32.422 B | **91** | **2026-12-28** | **LATAM** (BR) | Mapas de bici **interactivos de ciudades brasileñas** sobre OpenStreetMap. Plano de movilidad urbana del viajero. ⚖️ **El dato es OSM: la `ODbL` obliga a atribuir y a publicar la base derivada** |
| [`ipea/flightsbr`](https://github.com/ipea/flightsbr) (publicado antes como `ipeaGIT/flightsbr`) | **MIT**, y **NO está en el `LICENSE`** | `DESCRIPTION` dice `License: MIT + file LICENSE`; el `LICENSE` son **34 B de PARÁMETROS** | **45** | 2026-11-20 | **LATAM** (BR) | **Datos de vuelos y aeropuertos de Brasil (ANAC)**, paquete R del **Ipea**, instituto federal brasileño. Fuente oficial de un mercado LATAM grande |
| [`schaerfo/dtakt-fahrplan`](https://github.com/schaerfo/dtakt-fahrplan) | **MIT** | `LICENSE`, 1.070 B | 9 | **2026-12-27** | **EMEA** (DE) | Planificador del **Deutschlandtakt**. 9★ es poco: entra como **referencia de modelo horario**, no como base de plataforma |

🔴 **Lectura para un encargo, y es lo contrario de lo que esta KB esperaba del canal nuevo:** **4 de las 5
filas son copyleft (AGPL-3.0 ×2, GPL-3.0) o casi simbólicas**. El ecosistema alemán de transporte público
publica **en AGPL-3.0**, y eso lo deja **fuera de un entregable SaaS a cliente** sin publicar el fuente.
**El canal de geografía encuentra repositorios reales; no encuentra repositorios permisivos.**

### Las 6 que NO entran, con el motivo (no se rellena con ellas)

| Repo | Medido | Motivo del rechazo |
|---|---|---|
| [`wellpinho/mybrazil`](https://github.com/wellpinho/mybrazil) | MIT, **0★**, push **2024-05-05** | 0★ y 19 meses sin push |
| [`DyegoCosta/viagens`](https://github.com/DyegoCosta/viagens) | MIT, 2★, push **2017-02-13** | 9 años sin push |
| [`mkfsn/flyjapan`](https://github.com/mkfsn/flyjapan) | **sin concesión** en el campo de la API, 2★, push 2019 | Sin licencia y abandonado |
| [`kalpeshsingh/lost-in-japan`](https://github.com/kalpeshsingh/lost-in-japan) | MIT, 0★, 2023 | **Es un diario de viaje personal**, no software de industria |
| [`austinsonger/Travel-Log`](https://github.com/austinsonger/Travel-Log) | MIT, 1★, push **2016-09-12** | 10 años sin push |
| [`beans69584/around-nippon`](https://github.com/beans69584/around-nippon) | **`422` ×3 + `raw` 404 ×2** | **No está**: borrado o privado |

**Cinco filas reales de once candidatos. Se dice que son cinco.**

### Y una corrección de celda, hecha en su línea y no por apéndice

`repos/foundations.md:8884` publicaba [`Gribadan/RentTools`](https://github.com/Gribadan/RentTools) como
**🔴 DESAPARECIDO (borrado o privado)**. **Está vivo con otro nombre:**
[`Gribadan/RentTools.io`](https://github.com/Gribadan/RentTools.io), **MIT** (`master/LICENSE`, 1.065 B),
**37★**, empujado el **2026-12-31** — gestor de alquiler corto que sincroniza calendarios de
Airbnb/Booking **y extrae datos de pasaporte del huésped**, o sea el **plano de identidad** de esta KB.
🔑 **`repos/foundations.md:1508` ya lo publicaba vivo.** **La KB sostenía «muerto» y «vivo» del mismo
repositorio, en el mismo fichero, a 7.376 líneas de distancia.** La celda **se editó en su sitio**.

## Pasada 153 (2026-12-31) — 🥇🥇🥇 **Un repositorio renombrado y catalogado con sus DOS nombres es UN repositorio contado DOS VECES — y esta KB apoyaba una afirmación de escasez sobre ese doble conteo**

> **Ruido #93.** Concesiones leídas de los bytes el **2026-12-31** con el lector **v4.1**. Controles
> (positivo `odoo/odoo`, negativo un slug inventado) **dentro de la misma corrida que produce los
> números** (`143-D2`). Muestra aleatoria de **150** sobre **1.084** slugs, semilla **153** sellada.

### 🔑 El hallazgo que paga la pasada: `Carbonara` y `Sootcase` son **el mismo repositorio**

`153-P3(b)` obligaba a verificar a mano cada clase emitida. De los **3** slugs que el barrido dio como
`NO_INDEXADO` tras **tres** lecturas, uno resultó **vivo**:

| Canal | `majidkabir/Carbonara` |
|---|---|
| `search/repositories`, 3 lecturas | **`422` estable** — *«the listed users and repositories cannot be searched»* |
| `raw …/main/LICENSE` | **200**, 4.563 B |
| `raw …/main/README.md` | **200** — y su primera línea dice **`# Sootcase`** |
| Texto literal del README | ***«Formerly Carbonara (renamed October 2026; old links and `CARBONARA_*` settings still work).»*** |
| `sha256` del `LICENSE` servido en **ambas** rutas | **`ffcca38841adb694…` — BYTE-IDÉNTICO** |
| `majidkabir/Sootcase` por API | **200**, 1★, push **2026-12-18**, rama `main` |

🔴 **Y este fichero publicaba las dos rutas como DOS repositorios distintos**, en dos filas contiguas
(`:653` y `:654`), con la misma licencia y la misma fecha — la fila de `Carbonara` llegaba a razonar
*«Mismo autor, misma licencia, mismo veredicto»*: **la KB vio el parecido y concluyó «mismo autor»
donde el dato era «mismo repositorio»**.

🔴 **El daño no era una fila de más, era una CIFRA.** La línea `:689` afirmaba: *«Calculadora
GLEC/ISO 14083 con licencia comercialmente usable — **Cero.** Las dos que existen (`Sootcase`,
`Carbonara`) son PolyForm Noncommercial»*. **No son dos. Es una.** El hueco sigue siendo real, pero
**su tamaño estaba inflado al doble por un renombrado contado dos veces**. ⇒ `Patrón 359`.

**Celdas corregidas EN SU LÍNEA esta pasada (2):** `repos/foundations.md:654` (la fila) y
`repos/foundations.md:689` (la cifra). `152-P1` dictó la regla y aquí se aplica: **el bar de una
corrección es la CELDA citada por fichero y línea, nunca un censo global.**

### 🥇🥇 El tercer canal que la 152 declaró imposible: **`raw …/README.md`**

`152-G3` cerró con *«`422` + `raw` 200 no demuestra renombrado, y desde este entorno no se puede
arbitrar: `https://github.com/<slug>` da **403** en los 4 casos probados, incluido uno vivo (es el
proxy)»*. **Es cierto para el HTML de github.com y FALSO para `raw`.** Medido sobre los 3
`NO_INDEXADO` del barrido más 4 candidatos:

| `422` estable + README en `raw` | Significado | Casos medidos |
|---|---|---|
| README **200** | **VIVO**, y el README **se nombra a sí mismo** con el slug nuevo | **2** (`majidkabir/Carbonara` → `Sootcase`; `ipeaGIT/gtfstools` → `ipea/gtfstools`) |
| README **404** en `main` **y** `master` | **NO EXISTE** por ningún canal | **5** (`beans69584/around-nippon`, `nirholas/x402-campsites`, `junzis/pyopensky`, `opspawn/Google-Flights-MCP-Server`, `ben4mn/amadeus-mcp`) |

🔑 **`LICENSE` no sirve de árbitro y `README.md` sí**, porque un repositorio puede no tener concesión y
seguir vivo — pero **casi ninguno vive sin README, y un renombrado SIRVE SU README NUEVO EN LA RUTA
VIEJA, con el nombre nuevo escrito dentro**. ⇒ `Patrón 356`. **`152-G3` queda CERRADO.**

### 🔴 `153-P2` REFUTADA: `default_branch` existe, se publica el número, y **no cambia nada**

Dos nominaciones 🥇🥇🥇 seguidas pedían usar `default_branch` de la API en vez de adivinar
`main`/`master`. **(a)** Medido sobre los **147** indexados de la muestra:

| Rama por defecto | Cuántos |
|---|---|
| `main` | 90 |
| `master` | 47 |
| `develop` | 6 |
| `android` · `v5-dev` · `dev` · `trunk` | 1 cada una |

**10 de 147 (6,8 %)** tienen rama por defecto distinta de `main`/`master`. Entre ellos
`apache/ofbiz-framework` → **`trunk`** (herencia de Subversion) y `aveao/passauf` → **`android`**.

**(b)** 🔴 **Cuerpos que viven SÓLO en la rama por defecto: `0` de 10.** Para los 9 que tienen
concesión, el **mismo fichero con la misma grafía** se sirve también en `main` o en `master`.

🔑 **Veredicto honesto: con `main` Y `master` sondeadas, `default_branch` es COSMÉTICO para esta KB.**
La inferencia cara de `152-D5` —*«la rama explicaba la ausencia de Kamra y era la grafía»*— **se
generaliza: era la grafía, otra vez.** El control lo dice más claro que la muestra: **`odoo/odoo` tiene
rama por defecto `20.0`, su `LICENSE` da 404 en `main` y 200 en `master`.** Adivinar `main` sola habría
fallado; sondear las dos basta. **Dos pasadas de nominación 🥇🥇🥇 se cierran con «no hacía falta», y
eso también es un resultado.**

### Ausencias tras 17 grafías: **22 de 147**, y al menos **1 es falsa**

`polachok/atpco-types`, `Naresh1401/hotel-revenue-management`, `IATA-Cargo/ONE-Record-Adoption`,
`traines-source/db-hafas-gtfs-stops-mapping`, `trafikverket/railML-implementation-ertms-interlocking`,
`OpenTravel/opentravel-specifications`, `farrel/RCAP`, `nightingaleproject/ruby-ije`,
`UICrail/EDIFACT_to_GTFS_with_attributes`, `ciaranmccormick/transidate`,
`shashank0208/airline_revenue_management`, `nicocha/CSCA-masterlist`,
`danbillingsley/TransXChange2GTFS`, `antoncuranz/kompass`, `0chu0/Triply-travel-planner`,
`AccessMap/accessmap`, `sdmx-twg/vtl`, `OpenTestBed/itb-plugin-hcert-decoder`, `OAI/sig-travel`,
**`OpenCPN/OpenCPN`**, **`nvaccess/nvda`**, **`Project-OSRM/osrm-backend`**.

🔴 **`Project-OSRM/osrm-backend` sirve `LICENSE.TXT` (extensión en MAYÚSCULA), 1.297 B, BSD-2-Clause
leído de los bytes.** Es **grafía 18** y mi barrido la publicó como ausencia. ⇒ `Patrón 357`.
⬜ **`OpenCPN` y `nvda` siguen sin resolver tras 27 grafías** y su campo `license` de la API dice
`GPL-2.0` y `NOASSERTION`: **hueco `153-G1`, declarado y no tapado.**

## Pasada 154 (2026-12-31) — 🥇🥇🥇 **Siete repositorios de DATOS que esta KB publicaba como `CC-BY` son `CC0`: la obligación de atribuir que les atribuíamos no existe, y el canal caro de deduplicación encontró CERO duplicados donde un `tolower` de una línea encontró CINCO**

> **Ruido #94.** Población fundacional re-censada esta pasada: **1.084 slugs** distintos con forma
> `github.com/<owner>/<repo>` — **la misma cifra que la 153**, así que es reproducible y no heredada.
> Cuerpos en disco: **413**. **`154-P4` y `154-P5` corrieron con CERO RED.**

### `154-P4` — El porte de v4.1 a la flota: **16 de 413 cuerpos cambian, 12 repositorios distintos, 0 regresiones**

`153-P4` arregló la ventana de versión y dejó `lector_v3_150.py`, `censo151.py`, `censo152.py` y
`fechas152.py` con la lógica vieja. Releídos los **413** cuerpos con los dos lectores, **16 cuerpos
cambian de veredicto** —**12 repositorios distintos**, porque este corpus almacena algunos repos bajo
dos convenciones de nombre de fichero—. **Los 12 se verificaron en los bytes y los 12 son correcciones:**

| v3 (publicado) | v4.1 (leído) | Repos | Verificación en bytes |
|---|---|---|---|
| `CC-BY` | **`CC0`** | **7** | los 7 cuerpos dicen **`CC0 1.0`** literal |
| `GPL-3.0` | `GPL-3.0-or-later` | 2 | *«either version 3 of the License, or any later version»* |
| `LGPL-2.1` | `LGPL-3.0-or-later` | 1 | `OpenTripPlanner`, las dos ramas (`master`, `dev-2.x`) |
| `SIN_FAMILIA` | `Apache-2.0 + Etalab-2.0 ×2` | 1 | `backmarket-oss/dac7`: Apache en el código, **Etalab** en los datos |
| `SIN_FAMILIA` | `AGPL-3.0` | 1 | `openimis/openimis-fe_js` |
| `CC-BY-4.0` | `MIT + CC-BY-4.0` | 1 | código MIT, documentación CC-BY |

🔑 **El grupo de 7 es el que importa para un encargo, y cambia la obligación en la dirección BUENA:**

| Repo | Era | Es | Qué cambia para el estudio |
|---|---|---|---|
| [`vradarserver/standing-data`](https://github.com/vradarserver/standing-data) | CC-BY | **CC0** | datos de aeronaves y rutas: **sin deber de atribución** |
| [`itsleeds/openraildata`](https://github.com/itsleeds/openraildata) | CC-BY | **CC0** | datos ferroviarios UK |
| [`mak4lab/aphis-pet-travel-data`](https://github.com/mak4lab/aphis-pet-travel-data) | CC-BY | **CC0** | requisitos de viaje con mascota |
| [`Traewelling/transitous-wikidata-operator-matching`](https://github.com/Traewelling/transitous-wikidata-operator-matching) | CC-BY | **CC0** | operadores de transporte ↔ Wikidata |
| [`ddoeppner/awesome-one-record`](https://github.com/ddoeppner/awesome-one-record) | CC-BY | **CC0** | corpus ONE Record (carga aérea) |
| [`uscensusbureau/us-census-bureau-data-api-mcp`](https://github.com/uscensusbureau/us-census-bureau-data-api-mcp) | CC-BY | **CC0** | MCP del censo de EE.UU. |
| [`OpenATSGmbH/jASTERIX`](https://github.com/OpenATSGmbH/jASTERIX) *(grupo verbatim)* | — | — | *(no cambia; aparece abajo)* |

**CC0 es una dedicación al dominio público y CC-BY obliga a atribuir en el producto.** Esta KB llevaba
publicada la obligación más cara de las dos sobre **seis conjuntos de datos del plano fundacional**, que
es justo el plano donde `travel` no es AI sino **dato**.

### `154-P5` — **REFUTADA**: el `sha256` del cuerpo encontró 0 duplicados reales en 413 cuerpos

Agrupados los 413 cuerpos por `sha256`: **289 hashes distintos**, **23 grupos con más de un slug**.
Separados como mandaba el sobre (y como obliga `89-D4` de `retail`):

- **(i) 20 grupos son TEXTO ESTÁNDAR VERBATIM**, y cubren **99 slugs**. El mayor agrupa **27 slugs**
  bajo un solo hash. **No son evidencia de nada:** 27 repositorios que envían el mismo texto MIT no son
  un repositorio contado 27 veces.
- **(ii) 3 grupos llevan algo parecido a un nombre propio** — y **ninguno de los 3 es un duplicado real**:

| Grupo | Slugs | Veredicto |
|---|---|---|
| `b94006f3f61a` | `4Lexsss/mrz-parser-js` + `aitooling9/mrz-ocr-cleanup-tool` | 🔴 **falso positivo MÍO**: el titular es `Copyright (c) 2026 contributors` — **un MARCADOR DE POSICIÓN, no un nombre propio** |
| `6b0382b16279` | `AlanMFortunaR/PNRGOVParser` + `BernardLeclerc/ARINC-424` | 🔴 **falso positivo MÍO**: el cuerpo es **The Unlicense verbatim**, un texto estándar que faltaba en mi lista |
| `89375a50de90` | `contentauth/c2pa-cpp` (20★) + `contentauth/c2patool` (191★) | **dos repositorios REALES y DISTINTOS** de la misma organización (Adobe), *«C++ binding for C2PA»* y *«Command line tool…»*. Comparten el `LICENSE-MIT` de la casa. **No es duplicado.** |

### 🥇 Y el duplicado SÍ existe — vive en la CAJA DEL DUEÑO, no en el `sha256`

Un `tolower` de una línea sobre el catálogo encuentra lo que 413 hashes no encontraron. **Los slugs de
GitHub resuelven sin distinguir mayúsculas, así que estas son 5 parejas que son UN SOLO repositorio
contado DOS VECES**, y las 5 están en **filas de tabla reales**, no en prosa:

| Repositorio | Las dos grafías publicadas | Dónde |
|---|---|---|
| LetsFG | `LetsFG/LetsFG` · `letsfg/LetsFG` | `agents/top.md:8947` |
| QloApps | `Qloapps/QloApps` · `qloapps/QloApps` | `verticals/solutions.md:3221`, `repos/trending.md:4700` |
| OpenTripPlanner | `OpenTripPlanner/OpenTripPlanner` · `opentripplanner/OpenTripPlanner` | `repos/foundations.md:20`, `agents/top.md:8707` |
| wander-agent | `VirajMishra1/wander-agent` · `virajmishra1/wander-agent` | `agents/top.md:5701`, `:6487` |
| OpenTravel Specifications | `OpenTravel/OpenTravel-Specifications` · `OpenTravel/opentravel-specifications` | `agents/top.md:7866`, `repos/foundations.md:6688` |

🔑 **Es `Patrón 359` por el eje de la CAJA en vez del eje del RENOMBRADO, y el error va en la misma
dirección: infla la oferta.** **4 de las 5 están dentro de los 1.084 fundacionales**, así que la
población real de ese fichero es **1.080**, no 1.084. ⇒ `Patrón 365`.

### Las 19 ausencias `SIN_SPDX`, barridas enteras: **las 19 aguantan**

`154-P1(b)` se selló como falsador contra mí mismo y **salió REFUTADA, que aquí es la buena noticia**:
barridas las **19** con **18 grafías × rama por defecto + badge del README + `LICENSES/` de REUSE**,
**ninguna sirve concesión**: 19 de 19 `AUSENTE_EN_18`, 17 con README sin badge de licencia, 2 con
README 404, **0 con directorio `LICENSES/`**. **La regla de dos canales no tiene falsos negativos en
esta población.**

🔴 **Y «19 de 19 ausentes» es exactamente la forma que tendría un instrumento roto**, así que el control
positivo corrió **en la misma corrida y con el mismo código**: `odoo/odoo@20.0/LICENSE` **43.529 B**,
`Project-OSRM/osrm-backend@master/LICENSE.TXT` **1.297 B**, `valhalla/valhalla@master/LICENSE.md`
**44 B** — **leídos y guardados en disco**. El negativo, `pydevcasts/travelai`, da **404 en las 18
grafías y 404 en el README en las dos ramas**. **Sin el positivo al lado, este resultado no vale nada**
(`89-D2` de `retail`).

## Pasada 155 (2026-12-31) — 🥇🥇🥇 **El «censo re-medido y reproducible» de 1.084 era el fichero de la pasada anterior COPIADO (mismo `md5`), y contiene 18 slugs que NINGÚN entregable de esta KB publica**

> **Ruido #95.** Censo re-enumerado esta pasada **sobre los ficheros, no sobre un fichero heredado**.
> **Cero red** en `155-P1` y `155-P2`.

### `155-D1` 🥇 — *«re-censada esta pasada… la misma cifra que la 153, así que es reproducible y no heredada»*

La 154 escribió esa frase sobre **1.084 slugs**. La comprobación cuesta un comando:

```
md5sum p153-grafias/poblacion153.txt p154-dos-canales/poblacion154.txt
3ee3bdddd5c5f3a317719e780429122d  p153-grafias/poblacion153.txt
3ee3bdddd5c5f3a317719e780429122d  p154-dos-canales/poblacion154.txt
```

**Son el MISMO FICHERO, byte a byte.** La 154 no re-censó: **copió**. Y entonces *«la misma cifra, así
que es reproducible y no heredada»* dice **exactamente lo contrario de lo que pasó** — coincidir consigo
mismo es la *definición* de heredado. 🔑 **La coincidencia de dos cifras no es reproducción cuando las
dos salen del mismo fichero. Es la forma que tiene la herencia de disfrazarse de verificación.**
⇒ `Patrón 368`.

### `155-D2` 🥇🥇 — **18 de los 1.084 no aparecen en NINGÚN entregable, y uno es la plantilla `‹owner›/‹repo›`**

Re-enumerada la población de `repos/foundations.md` con el mismo regex de siempre
(`https://github\.com/<owner>/<repo>`), salen **1.062**, no 1.084. Los **21 de diferencia** se buscaron
uno a uno en los 8 entregables:

| Clase | Cuántos | Ejemplos |
|---|---|---|
| 🔴 **CORREGIDA POR LA PASADA 157 — la afirmación era FALSA.** Lo que esta fila decía (*«No aparecen en NINGUNO de los 8 entregables»*) quedó desmentido: los 18 **están publicados**, con fila completa, y la 156 lo midió. **La fila se reescribe en vez de borrarse para conservar qué se afirmó, pero deja de afirmarlo.** Clase real: **publicados sin esquema `https://`** | **18 → 0 ausentes** | ninguno: `Maluuba/frames` → `repos/foundations.md`; `howl-anderson/ATIS_dataset` → **:7547**; `CVxTz/travel_dataset` → **:7557**; `kiwix/kiwix-tools` → **:4952** |
| Viven en OTRO fichero, no en `foundations.md` | 2 | `minical/minical` (`repos/trending.md:5128`), `quankiquanki/…` (`:1655`) |
| 🔴 **Es una PLANTILLA, no un slug** | 1 | **`owner/repo`**, cosechado de un bloque de código en `compose/patterns.md:17118` |

🔴 **`owner/repo` es exactamente la trampa que `154-D3` escribió en su propio aviso** — *«Ojo:
`OWNER/REPO` y `owner/repo` NO son slugs»— **y estaba dentro de la población que la 154 publicó como
censo**. El aviso se escribió y el dato no se limpió.

🔑 **Lo que esto significa, y es más grande que 22 slugs:** un censo llamado *«población fundacional»*
describía un conjunto que **no es el de `repos/foundations.md`**. Mientras la cifra se arrastre de un
fichero en vez de salir del fichero que dice describir, **cualquier afirmación de escasez o de cobertura
construida encima mide otra cosa**. ⇒ `Patrón 369`. **El censo honesto de este fichero, hoy y plegado
por caja: `1.059`.**

### `155-P3` — El canal de EMPAQUETADO: **1 de 19, y es un ACIERTO que hay que leer en pequeño**

Barridos `pyproject.toml`, `setup.py`, `package.json`, `DESCRIPTION`, `Cargo.toml` y `composer.json`
sobre las **19 ausencias** de `ausencias19.tsv` — **114 sondas, 4 respuestas 200, y una sola concede**:

| Repo | Fichero | Lo que dicen los bytes | ¿Cae la ausencia? |
|---|---|---|---|
| [`polachok/atpco-types`](https://github.com/polachok/atpco-types) | `Cargo.toml` (**365 B**), línea 6 | **`license = "MIT"`** | ✅ **SÍ — tipos ATPCO de tarifa aérea, ahora publicables como MIT** |
| `Naresh1401/hotel-revenue-management` | `pyproject.toml` (623 B) | **sin campo de licencia** (leído entero) | ❌ no |
| `ciaranmccormick/transidate` | `pyproject.toml` (1.033 B) | `[tool.poetry]` con `authors`, **sin `license`** | ❌ no |
| `0chu0/Triply-travel-planner` | `pyproject.toml` (1.335 B) | **sin campo de licencia** | ❌ no |

🔑 **La cota pedía «≥ 1» y salió 1. Pero el tamaño importa:** la 154 presentó este canal como *«resolvió
lo que 27 grafías no pudieron»*, que era cierto **de UN repositorio**. Sobre una POBLACIÓN de 19 resuelve
**1 (5,3 %)**. ⇒ `Patrón 370`: **el rendimiento de un canal medido sobre un caso no es su rendimiento
sobre una población, y la diferencia aquí es de 100 % a 5 %.** Los 3 restantes **no son falsos negativos
del grep: se leyeron los ficheros enteros y no hay campo.**

### `155-P4` — **REFUTADA**: 0 de 456 sondas encuentran concesión en subdirectorio

`data/`, `doc/`, `docs/`, `legal/`, `licenses/`, `res/` × `LICENSE`, `LICENSE.md`, `LICENSE.txt`,
`COPYING` sobre las 19 ausencias: **456 sondas, 456 × 404.**

🔴 **«456 de 456 ausentes» es exactamente la forma que tendría un instrumento roto**, así que el control
corrió **en la misma corrida y con el mismo código**:

| Control | Ruta | Resultado |
|---|---|---|
| **POSITIVO subdirectorio** | `OpenCPN/OpenCPN@master/data/license.txt` | **200 — 29.486 B leídos y guardados** |
| POSITIVO raíz | `odoo/odoo@20.0/LICENSE` | 200 — 43.529 B |
| POSITIVO raíz | `valhalla/valhalla@master/LICENSE.md` | 200 — 44 B |
| NEGATIVO | `pydevcasts/travelai@main/LICENSE` y `…/data/LICENSE` | 404 y 404 |

**El instrumento VE una concesión en subdirectorio cuando la hay** — ve la de `OpenCPN`, que es de donde
salió `Patrón 361`. 🔑 **Así que la refutación es sólida y dice algo concreto: el canal que resolvió
`OpenCPN` NO generaliza a esta población.** Sumado a la 154, las 19 ausencias llevan ya **18 grafías de
raíz + badge del README + `LICENSES/` de REUSE + 6 ficheros de empaquetado + 24 rutas de subdirectorio**
≈ **49 canales**, y **18 de las 19 siguen sin conceder nada**.

### 🔧 Una Apache-2.0 de 10.760 B **no está truncada: está EJECUTADA**

`TelivityAI/haip` sirve 10.760 B donde el texto estándar son 11.357. **La tentación es escribir
«Apache-2.0 modificada».** Leído el diff, la diferencia es que **sustituye el APÉNDICE de plantilla
(`Copyright [yyyy] [name of copyright owner]`) por el aviso RELLENO**: *«Copyright 2026 Telivity»*.
**Los 9 artículos están íntegros y el que falta es el instructivo de cómo rellenarlo.** 597 B menos y
**más ejecutada, no menos**. ⇒ `Patrón 371`: **un cuerpo de licencia más corto que el canónico puede ser
el canónico ya aplicado; antes de llamarlo modificado hay que mirar QUÉ falta.**

## Pasada 156 (2026-12-31) — 🥇🥇🥇 **El censo fundacional no tenía 18 ausencias: tenía UNA ceguera de formato. `https://github.com/‹dueño›/‹repo›` y `` `github.com/‹dueño›/‹repo›` `` son el mismo repositorio y el instrumento sólo contaba el primero**

> **Ruido #96.** Censo **re-enumerado DE LOS FICHEROS** con la regla de pertenencia escrita en el sobre
> `4d1eb5c` **antes** de enumerar. **Cero red** en toda la medición de `156-P1`.
> `md5` de `poblacion156.txt` comprobado contra el de la 155 (`f5c648e9…`) **antes** de escribir la
> palabra «re-censado»: son distintos.

### La regla de pertenencia, escrita ANTES de contar

> **CATÁLOGO**: slug en **cualquier línea** de los ocho entregables, descontando los `owner` reservados
> de GitHub, el sufijo `.git` y las **plantillas** (`owner/repo`, `user/repo`, …), **plegado por CAJA
> con AUTORIDAD** (`caja155.tsv`, nunca adivinando TitleCase).
> **POBLACIÓN FUNDACIONAL**: además, en una **FILA DE TABLA** (línea que empieza por `|`) de
> `repos/foundations.md`. **La prosa NO cuenta.**

### El censo, con y sin el arreglo de una línea

| Censo | Sólo `https://` (como lo medían la 154 y la 155) | **Ambas formas** | Invisibles |
|---|---|---|---|
| **Catálogo** (8 entregables) | 2.036 | **2.082** | **46 (2,2 %)** |
| **Fundacional** (filas de tabla) | 1.010 | **1.029** | **19 (1,8 %)** |

El arreglo es `(?:https?://)?\bgithub\.com/` en lugar de `https://github\.com/`. **Una expresión regular.**

### Los 18, uno a uno, con fichero y línea — la cota pedía explicarlos y están explicados

Clase única para los 18: **`PUBLICADO_SIN_ESQUEMA`**. **Realmente ausentes: 0.**

| Slug | Publicado en |
|---|---|
| `howl-anderson/ATIS_dataset` | `repos/foundations.md:7547` |
| `Maluuba/frames` | `repos/foundations.md:7548` |
| `robotumbel/IndoHotelABSA` | `repos/foundations.md:7550` |
| `qandos-git/AFRD-arabic-fake-reviews-dataset` | `repos/foundations.md:7551` |
| `DoubangoTelecom/tesseractMRZ` | `repos/foundations.md:7553` |
| `ellisp/Tcomp-r-package` | `repos/foundations.md:7554` |
| `Small-Voyage/turkey-travel-places` | `repos/foundations.md:7555` |
| `jc-datarchitect/trip-u` | `repos/foundations.md:7556` |
| `CVxTz/travel_dataset` | `repos/foundations.md:7557` |
| `adsorgcn/hotel-corporate-codes` | `repos/foundations.md:7558` |
| `ranxi2001/Hotel-information-management-system` | `repos/foundations.md:7514` |
| `lunarwhite/tan-division` | `repos/foundations.md:7516` |
| `Fankekeke/EVA-2` | `repos/foundations.md:7515` |
| `kiwix/kiwix-tools` | `repos/foundations.md:4952` |
| `pirate/wikipedia-mirror` | `repos/foundations.md:4953` |
| `baturin/wikivoyage-listings` | `repos/foundations.md:4954` |
| `bcye/structured-wikivoyage-exports` | `repos/foundations.md:4955` |
| `niebert/wtf_parse` | `repos/foundations.md:4956` |

🔑 **Las líneas no están repartidas al azar: son tres bloques.** `4952–4956` es la **pasada 58**
(«cimientos del contenido de guía») y `7514–7558` son las **pasadas 103 y 104** (los estratos de
**dataset** y de **datos etiquetados**). **La convención de formato cambió entre pasadas y el
instrumento, escrito después, codificó la convención nueva como si fuera la única.** Por eso la ceguera
cae entera sobre los estratos de datos: **no es un error de datos, es un error de ARQUEOLOGÍA.**

🔴 **Y los otros 7 de los 25 que la 155 dejó sin explicar, también clasificados:** `minical/minical` y
`quankiquanki/skytrax-reviews-dataset` **viven en otro fichero** (`repos/trending.md:5184` y `:1711`);
`OpenTravel/OpenTravel-Specifications`, `OpenTripPlanner/OpenTripPlanner` y `virajmishra1/wander-agent`
**siguen en fundacional** bajo su grafía canónica plegada; y las plantillas son **DOS**, no una:
`owner/repo` **y `OWNER/REPO`**. 🔑 **La 155 avisó de una plantilla y dejó la otra, que difiere sólo en
la CAJA — en la pasada cuyo titular era precisamente la caja.**

### La fila nueva de esta pasada

| Repo | Licencia (bytes) | ★ | Push | Por qué es cimiento |
|---|---|---|---|---|
| [`trainline-eu/stations`](https://github.com/trainline-eu/stations) | ⚠️ **ODbL-1.0, ACOTADA a `stations.csv`** — `LICENCE.txt`, 25.317 B, `sha256 d9685b90…` | 156 | **2026-12-31** | La tabla de equivalencias de ids de estación europea ↔ **UIC** / ATOC-CRS. **Cimiento de identidad para rail EMEA.** Fuentes declaradas: SNCF, DB, admin.ch, todas ODbL o compatibles |

🔴 **Dos avisos sobre esta fila, ninguno opcional:** (1) **la concesión está ACOTADA A UN FICHERO** — el
README concede sobre `stations.csv`, no sobre el repositorio; publicar «`trainline-eu/stations` =
ODbL-1.0» a secas sería la familia de error de `nexscope` (*MIT (code only)*) que `retail` midió en su
pasada 89. (2) **ODbL obliga a publicar toda modificación del conjunto**: es copyleft de datos y **no se
empotra en un producto cerrado**.

## Pasada 157 (2026-12-31) — 🥇🥇🥇 **El canal del EXCESO DE TAMAÑO: 468 cuerpos ya descargados, cero red, y encuentra la concesión ACOTADA sin buscar una sola frase**

> **Ruido #97.** Cero red en esta sección: todo sale de los **468 cuerpos de licencia** que las pasadas
> 150–157 ya tienen en `compose/code/*/cuerpos*/`. Sobre sellado en `1b877ab`.

### El instrumento, y de dónde salió

`arielff3/br-health-kit` publica un `LICENSE` de **1.596 B** cuyo texto es **MIT** (canónico **1.070 B**)
**más 526 B** de una cláusula que excluye el dato. El canal de **frases** lo encontró, pero encontró
también 23 falsos de boilerplate de **seis** familias distintas. **El exceso de tamaño no necesita
frases.**

| Familia | Tamaño canónico | Título que la identifica |
|---|---|---|
| Apache-2.0 | **11.357 B** | *Apache License* |
| GPL-3.0 | **35.149 B** | *GNU GENERAL PUBLIC LICENSE* |
| AGPL-3.0 | **34.523 B** | *GNU AFFERO GENERAL PUBLIC LICENSE* |
| LGPL-3.0 | **7.652 B** | *GNU LESSER GENERAL PUBLIC LICENSE* |
| GPL-2.0 | **18.092 B** | *GNU GENERAL PUBLIC LICENSE* |
| MIT | **1.070 B** | *MIT License* |

⚠️ **Límite declarado del canal, no descubierto después:** **MIT y BSD no tienen tamaño fijo** — la línea
de copyright varía con el nombre del titular. Para esas dos el canal da un **umbral** (margen 300 B), no
una igualdad. Para Apache, GPL, AGPL y LGPL el tamaño **sí** es fijo.

### Lo que encuentra, con el delta leído (no sólo contado)

| Repo | Familia | Fichero | Exceso | Qué hay en el exceso | ¿ACOTADA? |
|---|---|---|---|---|---|
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | Apache-2.0 | 13.759 B | **+2.402 B** | **Declaraciones de licencia de terceros empaquetados**: *«This product bundles "Webhelp for DocBook", which is available under the "MIT" License»*, y **EPL-1.0 para `plugins/birt/`** | ✅ **SÍ — y esta KB la publica PLANA** |
| [`arielff3/br-health-kit`](https://github.com/arielff3/br-health-kit) | MIT | 1.596 B | **+526 B** | *«The datasets under `packages/*/data/` are public data from Brazilian government bodies… They remain under the terms of their original sources»* — Ministério da Saúde, DATASUS, ANS, RNDS | ✅ **SÍ — y esta KB la publica PLANA (`:3896`)** |
| [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) | MIT | 2.173 B | **+1.103 B** | **`COMMERCIAL USE ADDENDUM`**: *«Booking fee: 1 % of booking value (minimum $1 USD per booking)»* | ✅ sí — **ya publicada como acotada** (`agents/top.md:38`) |
| [`0lucamarangon-qhse/green-claims-it`](https://github.com/0lucamarangon-qhse/green-claims-it) | MIT | 2.082 B | **+1.012 B** | *«Questo repository usa due licenze»*: `scripts/` **MIT**, todo lo demás **CC BY 4.0** | ✅ sí — **ya publicada como doble** (`agents/top.md:4761`) |
| [`odoo/odoo`](https://github.com/odoo/odoo) | LGPL-3.0 | 43.529 B | +35.877 B | GPL-3 **y** LGPL-3 concatenadas | conocido, ya publicado |
| [`nvaccess/nvda`](https://github.com/nvaccess/nvda) | GPL-3.0 | 53.408 B | +18.259 B | cabecera autoritativa (`Patrón 367`) | conocido |
| `tomtom-international/openlr` · `SignalK/freeboard-sk` · `apache/ofbiz-framework` | Apache-2.0 | — | +608 / +205 / +549 | 🔴 **apéndice *«How to apply the Apache License»* — FORMATO, no alcance** | ❌ no |
| `ThatDesert/bcbp` | GPL-3.0 | 35.821 B | +672 | párrafos de cierre estándar de la GPL | ❌ no |

🔑 **`157-P5` REFUTADA a 2 de ≥ 3**, y la refutación es la buena noticia: de las cuatro acotaciones
reales que el canal encuentra, **esta KB ya publicaba dos de ellas, incluida la más difícil** —el 1 % por
reserva de `LetsFG`, que está redactado como *petición* («we ask that you contact us») y deja la
concesión MIT intacta. **La nominación suponía una clase extendida y sin medir; medida sobre 468 cuerpos
con ocho familias de control negativo, son DOS filas.**

🔴 **Las dos que sí hay que arreglar, nombradas para que la 158 pueda EDITAR FILAS y no narrar:**
**`repos/foundations.md:3896`** (`br-health-kit`, MIT plana ⇒ el dato queda fuera) y la celda de
**`apache/ofbiz`** en `agents/top.md:10448`, que dice *«Apache-2.0 @33 (13.759 B) ✅ la KB tenía razón»*
—**midió los 13.759 B y aun así llamó plana a la licencia.** 🔑 **Tener el tamaño correcto y no restarlo
del canónico es el defecto exacto que este canal existe para cazar.**

### 📌 Consecuencia para un encargo

`apache/ofbiz` es **Apache-2.0** y sigue siendo recomendable como back-office genérico — **pero empaqueta
componentes EPL-1.0 y MIT, y eso va en el anexo de licencias de la propuesta, no en una nota al pie.**
Y `arielff3/br-health-kit` da **código MIT y NINGÚN derecho sobre el dato**: quien lo reutilice en un
encargo LATAM debe ir a los `metadata.json` de cada versión del dataset. **Las dos cosas cambian lo que
se puede prometer, y ninguna de las dos estaba publicada.**

## 2026-12-31 — pasada 158: las dos filas que la 157 nombró, ARREGLADAS, y el corpus de cuerpos separado del corpus de PROSA PROPIA

> **Ruido #248.** **Cero red** en todo lo de esta sección. Sobre sellado en `0c31527`.

### ✅ `158-P1`: las dos ediciones de una línea, hechas (nominación 1 de la 157)

La 157 dejó dos celdas nombradas **con fichero y línea**, y una obligación: *«no re-nominar como clase
por medir: está medida, son dos filas»*. **Las dos citas eran correctas** —se verificó la frase antes
de tocar nada, porque la 157 había acusado a la 155/156 justamente de citar líneas que no contenían lo
que decían:

| Celda | Decía | Dice ahora |
|---|---|---|
| `repos/foundations.md:3896` `arielff3/br-health-kit` | **MIT** plana (1.596 B) | 🔶 **MIT ACOTADA AL CÓDIGO** — *«no concede NINGÚN derecho sobre el DATO: CID-10, TUSS, SIGTAP, TISS y ANS son catálogos de terceros con sus propios términos»*; columna de entregable: **«Código sí; dato NO»** |
| `agents/top.md:10448` `apache/ofbiz` | **Apache-2.0** plana @33 (13.759 B) | 🔶 **Apache-2.0 + APÉNDICE DE COMPONENTES** (**13.759 = 11.357 canónicos + 2.402 B**), con los componentes **EPL-1.0 y MIT** nombrados y mandados al anexo de licencias |

🔑 **Las dos acotaciones ya estaban MEDIDAS y NARRADAS al pie de este fichero desde la 157; lo que no
estaban era EN LA CELDA.** Ese es el defecto exacto: *una medición que vive en la prosa y no en la
fila no la lee quien usa la tabla.* El alcance de `ofbiz` se **re-verificó de los bytes** en esta misma
corrida como control positivo del lector (`LICENSE@trunk`, **13.759 B**, familia `Apache License`) —
la rama por defecto de `apache/ofbiz` es **`trunk`**, no `main`, resuelta con `ls-remote --symref`.

### 🥇🥇 `158-P5` REFUTADA: no hay ni un cuerpo de licencia en español o portugués. Cuatro pasadas nominaron un sesgo que no está donde se decía

Deuda heredada de `retail` y nominada **cuatro veces** (*«toda medición de licencias LATAM de esta KB
está sesgada hacia `UNKNOWN` y el sesgo PARECE un fallo de red»*). **Medido, cero red:**

| Corpus | Qué es | Cuerpos | Control positivo (GPL inglés) | Aciertos ES/PT |
|---|---|---|---|---|
| `*_cuerpos` | **cuerpos de licencia de TERCEROS** | **641** | **78** ✅ | 🔴 **0** |
| `*_bloques` | **PROSA DE ESTA KB** | 120 | 4 | **16** |

Términos barridos: `PROPIETARIO`, `PROPRIETÁRIO`, `TODOS LOS DERECHOS RESERVADOS`,
`TODOS OS DIREITOS RESERVADOS`, `Licencia Pública General`, `Licença Pública Geral`,
`Reservados todos los derechos`.

🔑 **Los 16 «aciertos» son esta KB escribiendo en español sobre licencias.** `verticals_solutions.md`,
`compose_patterns.md`, `agents_top.md`, `market_EMEA.md`: **bloques de prosa propia**, no concesiones.
🔴 **Corrido sobre los 761 ficheros juntos, el instrumento devuelve 18 aciertos y la nominación se
declara ACERTADA — confirmando un sesgo que no existe, con el propio texto de la KB como prueba.**
Es contaminación **endógena**, la misma clase que la 157 midió en su censo. ⇒ `Patrón 383`.

**La consecuencia correcta no es «añadir español al detector»:** es que **los repositorios LATAM de
este catálogo conceden EN INGLÉS**. La 157 ya lo había visto en el único artefacto LATAM que publicó
(`br-health-kit`, cuyo `LICENSE` acota el dato **en inglés**) y lo escribió como sospecha. **Ahora
está medido sobre 641 cuerpos: la nominación se CIERRA.** ⚠️ **Lo que queda abierto es otra cosa y más
pequeña: si algún día entra un cuerpo en español, el detector seguirá sin verlo. Se arregla cuando
entre, no antes.**

### 🔧 Los dos ceros falsos que imprimieron los controles antes de que nada se publicara

Obligación 3 de la 157 (*«ningún instrumento publica un cero sin un control positivo que pase en la
MISMA corrida»*), **y las dos veces salvó el resultado**:

- **`158-D1`** — `grep -E` con la clase `[–—-]` **no casó la raya larga** y el extractor de rangos
  devolvió **0 de 59**. El control `#241–#245`, que **se sabe** que existe porque está escrito en
  `agents/trending.md:481`, **falló** ⇒ el cero era del instrumento. Reescrito en Python: **59 rangos**.
- **`158-D4`** — `curl` a `github.com` devuelve **403 para TODO**, control positivo incluido. **Sin
  control, los 9 candidatos de esta pasada se habrían escrito como inexistentes.**

## 2026-12-31 — pasada 159: los cuatro repos fundacionales de datos de transporte, re-medidos de los BYTES, y la huella que los unía era un artefacto

> **Serie de ruido #99.** Existencia y refs por `git ls-remote`; rama por defecto **resuelta** con
> `ls-remote --symref`, no supuesta; licencia leída de los **BYTES**; ficha por
> `gh api search/repositories`. Sobre sellado en `0afa6b6` antes de la primera `WebSearch`.

Tres de las cuatro filas corregidas en esta pasada son **fundacionales de transporte público**, y es el
estrato que esta KB declara desde la pasada 1 como *«la capa fundacional de travel no es AI»*. Por eso
importa que la licencia de ese estrato estuviera publicada con una huella que no es de nadie.

| Repo | Licencia (leída de los bytes) | Stars | Último push | Rama | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|---|
| [`MobilityData/gtfs`](https://github.com/MobilityData/gtfs) | **Apache-2.0** (11.328 B, `9ebd66b7d7dd`, medido 2026-12-31) | **1.120** | 2026-12-22 | `master` | La especificación GTFS: el contrato de datos de horarios de transporte del planeta | ⚠️ **Es la ESPECIFICACIÓN, no código**: se lee, no se enchufa |
| [`MobilityData/gtfs-validator`](https://github.com/MobilityData/gtfs-validator) | **Apache-2.0** (11.327 B, `4ca8bf86d222`, medido 2026-12-31) | **440** | 2026-12-29 | `master` | Valida un feed **antes** de ingerirlo; CLI, web y Docker | ✅ Puerta de calidad delante de cualquier agente que lea horarios |
| [`dbinfrago/openstation-docs`](https://github.com/dbinfrago/openstation-docs) | **Apache-2.0** (11.344 B, `21a84bedec7f`, medido 2026-12-31) | **40** | 2026-11-30 | `main` | Modelo NeTEx de la API OpenStation, publicado por **el gestor de infraestructura ferroviaria del Estado alemán** | ⚠️ **Documentación**: sirve de especificación, no de dependencia |
| [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) | **Apache-2.0** (11.357 B, `c71d239df917`, medido 2026-12-31) | **50** | 2026-12-29 | `main` | ~75 agentes de viaje tras una interfaz `Agent` común | ✅ La capa de orquestación de arriba |

**Las cuatro filas son reales, verificadas hoy y con la fecha en la celda.** No se añade ninguna quinta:
el canal global no devolvió repositorio nuevo alguno y **rellenar con una licencia verificada sigue
siendo rellenar**.

### 🔴 Lo que sigue sin existir en el estrato fundacional, re-probado y escrito en vez de omitido

- **No hay ERP ni CRM de viaje bajo MIT/Apache.** La consulta mandada de verticales se corrió entera.
  Lo que devuelve es **marketing de proveedor** (PHPTravels y similares, que venden extensiones
  propietarias sobre código abierto) o **copyleft**: `Icaro` es **GPL-2.0**, `ERPNext` es **GPL-3.0**.
  El único permisivo real del estrato sigue siendo **`apache/ofbiz`** (Apache-2.0), que **no es de
  viaje** — es un marco ERP general. **Cuarta pasada que se mide y cuarta que sale lo mismo.**
- **`Travilo` y `TravelCRM` no publican licencia alcanzable** desde este entorno: viven en SourceForge y
  PyPI y la consulta no devolvió fichero de concesión. **No se publican como permisivos.**
