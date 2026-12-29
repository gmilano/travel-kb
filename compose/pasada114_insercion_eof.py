#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""APPEND al EOF de `agents/top.md`, `repos/foundations.md` y `verticals/solutions.md`.
Convencion MEDIDA en travel: estos tres ficheros APPENDEAN al final, no prependean.
🔴 Cero lineas borradas: se comprueba que el texto previo sigue entero, byte a byte."""
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TOP = """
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
"""

FOUND = """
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
| [OPENER-next/osm2vdv462](https://github.com/OPENER-next/osm2vdv462) | **MIT** | 5 | VDV 462 | Padrón de paradas desde OpenStreetMap |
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
"""

SOL = """
## Pasada 114 (2026-12-29) — la plataforma de este estrato no es una plataforma: es un servidor REST de siete líneas

Esta capa busca **sistemas que ya operan** y que admitan una capa agentic encima. El estrato
HAFAS/VDV de esta pasada **no aporta ninguna plataforma vertical nueva** — y eso es el dato, no un
hueco, porque explica cómo se entra a un operador de transporte público europeo.

**Lo que sí aporta, y es mejor que una plataforma para este caso:**

| Pieza | Repo | Licencia (LEÍDA) | Stars | Qué es, y por qué sustituye a una plataforma |
|---|---|---|---|---|
| **hafas-rest-api** | [public-transport/hafas-rest-api](https://github.com/public-transport/hafas-rest-api) | **ISC** | 26 | Expone cualquier cliente HAFAS como **API HTTP REST**. El operador no da una plataforma: da una API HAFAS. Esto la convierte en un servicio tipado en una tarde, y de ahí a un servidor MCP hay un paso. |
| **TOMP-API** | [TOMP-WG/TOMP-API](https://github.com/TOMP-WG/TOMP-API) | **Apache-2.0** | 113 | El contrato **Transport Operator ↔ MaaS Provider**: planificación, reserva, viaje, pago y soporte entre un operador y un agregador. **Es el equivalente funcional del "channel manager" del hotel, para movilidad.** |
| **OneBusAway** | [OneBusAway/onebusaway-vdv-modules](https://github.com/OneBusAway/onebusaway-vdv-modules) | **Apache-2.0** | 15 | Módulos VDV del único sistema de información al pasajero open source con despliegues reales (Nueva York, Washington, Puget Sound). **La plataforma existe; esto es su puerta alemana.** |

🔑 **La lectura, y contradice la receta por defecto de esta KB.** Para hotel y agencia la respuesta
es *«se parte de QloApps u Odoo»* — un sistema entero que ya opera. **Para transporte público
europeo no hay QloApps y no hace falta: el operador ya expone una API normalizada (HAFAS, VDV
453/454, TOMP) y lo que falta es la capa tipada encima.** 📌 **Un encargo de movilidad no empieza
eligiendo plataforma; empieza preguntando qué interfaz expone el operador.**

🔴 **Y la trampa de búsqueda de esta capa, medida y no supuesta:** de las diez agujas sondeadas,
**ocho no devuelven ni una plataforma ni una pieza de infraestructura de viaje.** `IFOPT` devuelve
**solvers de programación no lineal** (`ethz-adrl/ifopt`, 872★, BSD-3), `ATPCO` devuelve **ATP
Cookie, ATP Comic y ATPConstructions**, `HTNG` devuelve **apellidos vietnamitas**, `MDS` devuelve
**preprocesadores de Markdown y reducción de dimensionalidad**, `TOMP` devuelve el **algoritmo
Pan-Tompkins de detección de QRS** (electrocardiograma) y `AIDX` devuelve **«AI-DX», transformación
digital con AI en japonés y coreano**. ⇒ `Patrón 190`, y confirma `Patrón 177` y `Patrón 185`: **la
sigla de cuatro letras pertenece a otra industria salvo que el vertical la haya ganado.**
📌 **`HTNG` es el caso más caro de los ocho: es una sigla REAL del vertical hotelero —Hospitality
Technology Next Generation— y aun así su aguja devuelve 4 positivos en 30 fichas.** Ser auténtico
del dominio no basta; hay que ser mayoritario en el índice.
"""

for ruta, bloque in (("agents/top.md", TOP), ("repos/foundations.md", FOUND),
                     ("verticals/solutions.md", SOL)):
    antes = open(ruta, encoding="utf-8").read()
    n_antes = len(antes.splitlines())
    open(ruta, "a", encoding="utf-8").write(bloque)
    despues = open(ruta, encoding="utf-8").read()
    assert despues.startswith(antes), f"ABORTA: {ruta} no conserva su texto previo byte a byte"
    print(f"  {ruta}: APPEND al EOF, {n_antes} -> {len(despues.splitlines())} lineas "
          f"(+{len(despues.splitlines())-n_antes}), 0 borradas")
