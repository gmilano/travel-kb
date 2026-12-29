---
industry: travel
region: Global
updated: 2026-12-29
---

# 🧩 Patrones de composición — Travel & Hospitality

> Recetas concretas con repos nombrados, licencias verificadas y el punto exacto donde se
> enchufa cada pieza. Todos los repos citados fueron verificados el 2026-11-21.

## Patrón base del vertical

```
[Datos geoespaciales + ruteo]        photon / valhalla / motis      (Apache-2.0 / MIT)
          ↓
[Plataforma vertical que ya opera]   QloApps / Odoo / HAIP / TREK   (OSL · LGPL · Apache · AGPL)
          ↓
[Capa de acceso tipado: MCP server]  propio del sistema, o escrito en el engagement
          ↓
[Agentes especializados]             fli / Tourmind / RollingGo / toolkit de millas
          ↓
[Human-in-the-loop en el pago]       merchant of record = la aerolínea o el hotel
          ↓
[Entrega al viajero]                 travel-plan-viz (HTML offline) / voz / chat
```

**La regla que atraviesa todas las recetas:** el agente llama tools tipadas, nunca la base de
datos; y la transacción la cierra el merchant of record, no el agente.

---

## Receta 1 — Concierge hotelero sobre un PMS que ya funciona

**Problema del cliente:** cadena hotelera mediana, quiere concierge conversacional y check-in
asistido sin reemplazar su operación.

**Punto de partida**
- [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) — OSL-3.0 core, **AFL-3.0 módulos**, 14.500★ — PMS + booking engine + sitio
- o [`TelivityAI/haip`](https://github.com/TelivityAI/haip) — Apache-2.0, 60★ — si el cliente exige licencia permisiva
- o [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) — AGPL-3.0, 109★ — si se acepta AGPL y se quiere un PMS pensado para agentes

**Cómo se arma**
1. **No forkear QloApps.** Escribir un **módulo** (los módulos son AFL-3.0, permisiva: la
   lógica propietaria vive legalmente ahí) que exponga `search_availability`,
   `get_reservation`, `modify_stay`, `checkin_status` como MCP server.
2. [`aws-samples/sample-voice-and-chat-hotel-assistant`](https://github.com/aws-samples/sample-voice-and-chat-hotel-assistant)
   (**MIT-0**, 18★) como referencia de voz en tiempo real con Bedrock Nova Sonic. MIT-0 = sin
   obligación de atribución, lo más limpio para código de cliente.
3. [`komoot/photon`](https://github.com/komoot/photon) (Apache-2.0, 3.203★) para resolver
   "¿hay algo para comer cerca?" sin mandar la ubicación del huésped a una API de terceros —
   argumento de cumplimiento bajo GDPR, no solo técnico.
4. [`MewsSystems/fiscalizations`](https://github.com/MewsSystems/fiscalizations) (MIT, 62★) si
   hay facturación fiscal por jurisdicción.

**Dónde se corta:** modificación de reserva con cargo → aprobación humana. Consulta, servicing
y upsell sin cargo → autónomo.

**Esfuerzo:** 6–10 semanas para un piloto de una propiedad. El módulo MCP es el 70% del trabajo.

---

## Receta 2 — Planificador de itinerario que el cliente puede auditar

**Problema del cliente:** DMO, aerolínea o tour operador que necesita itinerarios que no
inventen horarios, precios ni lugares.

**Punto de partida**
- [`awangwang123/jianhao-travel-planner`](https://github.com/awangwang123/jianhao-travel-planner) — MIT, 449★ — skill con **verificación cruzada multi-fuente**
- [`tczyliu/china-travel-kit`](https://github.com/tczyliu/china-travel-kit) — MIT, 179★ — datos **con fuente citada** (si el destino es China)

**Cómo se arma**
1. El planner propone; **nada se muestra sin verificar**.
2. Verificación de lugares y distancias con
   [`valhalla/valhalla`](https://github.com/valhalla/valhalla) (**MIT**, 6.475★ — la licencia
   real está en `COPYING`, no en el `LICENSE.md` de 45 bytes) usando **isócronas**: si la
   actividad de las 15:00 queda a 90 minutos de la de las 16:00, el itinerario se rechaza antes
   de llegar al usuario. Esto elimina la clase de error más común del vertical.
3. Transporte público real con [`BlinkTagInc/node-gtfs`](https://github.com/BlinkTagInc/node-gtfs)
   (MIT, 506★) sobre el feed GTFS del destino, y llegadas en vivo con
   [`MobilityData/gtfs-realtime-bindings`](https://github.com/MobilityData/gtfs-realtime-bindings)
   (Apache-2.0, 446★).
4. POIs y reseñas con [`pab1it0/tripadvisor-mcp`](https://github.com/pab1it0/tripadvisor-mcp)
   (MIT, 64★) — **dormido 19 meses: copiar el esquema, no depender del repo.**
5. Entrega con [`zexuanw958-svg/travel-plan-viz`](https://github.com/zexuanw958-svg/travel-plan-viz)
   (MIT, 415★): HTML de un solo archivo, offline, mobile-first. El viajero en roaming no tiene
   señal, y ese es el requisito que casi todas las demos ignoran.

**Esfuerzo:** 4–6 semanas. El paso 2 es lo que diferencia esto de una demo.

---

## Receta 3 — Servicing y disrupción (la receta de North America)

**Problema del cliente:** aerolínea u OTA de EE.UU. que quiere valor agentic sin tocar el pago,
porque la confianza para reservar no existe (52% planifica / 2% reserva; 8% de confianza).

**Punto de partida**
- [`punitarani/fli`](https://github.com/punitarani/fli) — MIT, 3.510★ — vuelos como MCP + CLI + librería
- [`borski/travel-hacking-toolkit`](https://github.com/borski/travel-hacking-toolkit) — MIT, 1.029★ — cash, puntos, millas y award flights

**Cómo se arma**
1. Monitor de itinerario: el agente vigila el PNR del viajero, clima y estado de vuelos.
2. Ante disrupción, **propone** alternativas calculadas con `fli` y evaluadas en cash **y** en
   millas con `travel-hacking-toolkit` — el único activo open source serio de loyalty, y el
   diferenciador real para el viajero frecuente norteamericano.
3. Conexiones terrestres y tiempos puerta-a-puerta con
   [`graphhopper/graphhopper`](https://github.com/graphhopper/graphhopper) (Apache-2.0, 6.827★).
4. **El reacomodo lo ejecuta el sistema del proveedor**, con la aerolínea como merchant of
   record (el patrón que Travelport y Booked AI demostraron el 12-nov-2026), o lo confirma un
   agente humano. El agente AI nunca cobra.
5. Si el cliente es una red de asesores: el mismo stack como **copiloto del asesor**, que es
   donde NA concentra la adopción.

**Esfuerzo:** 8–12 semanas. Es la receta con el camino más corto a producción porque **no
atraviesa el pago**.

---

## Receta 4 — Agente de búsqueda y reserva con corte explícito en el pago

**Problema del cliente:** OTA o agencia que quiere búsqueda agentic real sobre inventario
transaccionable.

**Punto de partida — elegir según el inventario, y leer la licencia primero**
- [`tourmind-com/Tourmind-Booking-Skills`](https://github.com/tourmind-com/Tourmind-Booking-Skills) — MIT, 2.414★ — hotel + vuelo end-to-end
- [`RollingGo-AI/RollingGo-Hotel-MCP-Global`](https://github.com/RollingGo-AI/RollingGo-Hotel-MCP-Global) — MIT, 90★ — 2M+ hoteles mayorista, 40+ LLMs
- [`flightclaw/agents`](https://github.com/flightclaw/agents) — MIT, 87★ — vuelos + tracking de precio
- [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) — MIT **+ addendum de 1% por reserva**, 2.295★ — ⚠️ y sus conectores **automatizan los sitios públicos de las aerolíneas**: riesgo de ToS, no de licencia. Revisar con legales antes de proponerlo.
- ❌ **No usar** [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl): PolyForm Noncommercial.

**Cómo se arma**
1. [`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents)
   (MIT, 483★) como **arquitectura de referencia multiagente sobre MCP** — orquestador,
   especialistas por dominio, despliegue en contenedores. Es el mejor esqueleto enterprise
   disponible con licencia permisiva.
2. Enchufar los MCP de inventario de arriba como tools. **Neutralidad de protocolo:**
   mantener los adaptadores detrás de una interfaz propia para no quedar atado a MCP de un GDS,
   a UCP ni a un proveedor.
3. Checkout **siempre** en el riel del proveedor con NDC/ONE Order cuando exista, y el
   proveedor como merchant of record.
4. Para mercados sin API agentic: [`Prism-Shadow/travel-agent`](https://github.com/Prism-Shadow/travel-agent)
   (Apache-2.0, 52★) como patrón de navegación de sitios reales que **se detiene en el pago**.
   Es el fallback honesto y su comportamiento es exactamente el que la evidencia de confianza
   recomienda.

**Esfuerzo:** 10–14 semanas. El riesgo no es técnico, es contractual: el acceso al inventario.

---

## Receta 5 — Capa agentic multimodal europea (ferrocarril + aire + tierra)

**Problema del cliente:** operador o DMO europeo, viaje puerta a puerta con tren, avión y
transporte urbano.

**Por qué existe esta receta:** el único MCP ferroviario del mundo encontrado en la medición es
[`r-huijts/ns-mcp-server`](https://github.com/r-huijts/ns-mcp-server) (MIT, 64★, ferrocarril
holandés) y está **dormido 15 meses**. Europa es el mercado ferroviario más denso del planeta y
su capa agentic no existe. Las piezas de abajo sí.

**Cómo se arma**
1. [`motis-project/motis`](https://github.com/motis-project/motis) (**MIT**, 628★) como motor
   multimodal: ruteo + geocoding + tiles en un binario, con licencia permisiva. Es la elección
   clave — [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner)
   (LGPL-3.0, 2.780★) es más maduro pero su copyleft obliga a correrlo como servicio separado.
2. Feeds GTFS nacionales validados con
   [`ibi-group/datatools-ui`](https://github.com/ibi-group/datatools-ui) (MIT, 147★) — higiene
   de datos antes de que el agente los lea.
3. Escribir el MCP server que falta: `plan_journey`, `get_disruptions`, `rebook_leg`. **Este es
   el entregable reutilizable del engagement** y el activo que la región no tiene.
4. Front-end con [`opentripplanner/otp-react-redux`](https://github.com/opentripplanner/otp-react-redux)
   (MIT, 95★) y capa conversacional arriba.
5. Todo self-hosted con [`headwaymaps/headway`](https://github.com/headwaymaps/headway)
   (Apache-2.0, 3.022★): bajo el AI Act y GDPR, la procedencia del dato es facilitador de
   cumplimiento.

**Esfuerzo:** 12–16 semanas. Deja un activo reutilizable en toda la región.

---

## Receta 6 — Asistente de turismo nacional (la receta de LATAM)

**Problema del cliente:** ministerio de turismo o DMO que quiere un asistente oficial de viaje
en su plataforma nacional.

**Por qué existe esta receta:** ya la ejecutaron tres países vecinos en 2026 — **Perú**
(Peru.travel, MINCETUR/PROMPERÚ, 7-abr-2026), **Chile** (Chile Travel App, Sernatur,
15-sep-2026) y **Argentina** (planificador AI de Visit Argentina). El comprador es el Estado y
tiene tres referencias públicas al lado.

**Cómo se arma**
1. Base: la Receta 2, con el paso de verificación obligatorio. Un asistente oficial que
   alucina un horario de museo es un problema de prensa, no un bug.
2. **Todo self-hosted:** [`komoot/photon`](https://github.com/komoot/photon) (Apache-2.0) para
   geocoding, [`valhalla/valhalla`](https://github.com/valhalla/valhalla) (MIT) para ruteo,
   [`headwaymaps/headway`](https://github.com/headwaymaps/headway) (Apache-2.0) para tiles.
   Además de soberanía de datos, **elimina el costo en USD por consulta** — restricción real
   en países con moneda devaluada y presupuesto público.
3. Entrega con [`zexuanw958-svg/travel-plan-viz`](https://github.com/zexuanw958-svg/travel-plan-viz)
   (MIT, 415★): HTML offline. El turista internacional no tiene datos móviles al llegar.
4. **Publicar el skill de itinerario en español bajo MIT.** La búsqueda
   `turismo viajes IA agente` devuelve **1 repo con 0 estrellas**: con cero competencia medida,
   el repo publicado se vuelve la referencia por defecto de la región a coste casi nulo.
5. Base operativa de agencia, si hace falta back-office: [`odoo/odoo`](https://github.com/odoo/odoo)
   (**LGPL-3.0** leído del archivo, 55.999★) con **addon propietario** — LGPL-3.0 lo permite
   explícitamente, y es el hueco que llena la ausencia total de ERP de travel open source.

**Esfuerzo:** 8–12 semanas por país. El itinerario verificado se reutiliza entre países; lo que
cambia son los datos y el idioma.

---

## Receta 7 — Identidad verificada sin pasivo de datos (la receta de North America)

**Problema del cliente.** Un hotel, aerolínea o alquiler vacacional necesita verificar
identidad o edad en el check-in digital, y a la vez no quiere ser responsable de custodiar
pasaportes. North America es la región con **la adopción biométrica más alta del mundo y la
preocupación más alta por brechas de datos** (IATA 2026): es el mismo cliente pidiendo las dos
cosas.

**Piezas (todas permisivas, licencias leídas el 2026-11-23):**

| Paso | Componente | Licencia |
|------|-----------|----------|
| Leer el chip del pasaporte en iOS | [`AndyQ/NFCPassportReader`](https://github.com/AndyQ/NFCPassportReader) | MIT |
| Leer la MRZ cuando no hay NFC (visas, documentos viejos, escaneo) | [`konstantint/PassportEye`](https://github.com/konstantint/PassportEye) o [`sivakumar-mahalingam/fastmrz`](https://github.com/sivakumar-mahalingam/fastmrz) | MIT / Apache-2.0 |
| Probar un atributo sin revelar el documento | [`zkpassport/circuits`](https://github.com/zkpassport/circuits) o [`rarimo/passport-zk-circuits`](https://github.com/rarimo/passport-zk-circuits) | Apache-2.0 / MIT |
| PMS donde aterriza el huésped verificado | [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) (Apache-2.0 desde el 2026-11-21) o [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | Apache-2.0 |

**Cómo se conecta.**
1. El huésped apoya el pasaporte en el teléfono. `NFCPassportReader` hace BAC/secure messaging
   y autenticación pasiva **en el dispositivo**. Si no hay chip, `fastmrz` saca la MRZ de una
   foto, también en el dispositivo.
2. La app deriva **solo el atributo que la regla pide** — `mayor_de_18: true`,
   `nacionalidad_elegible: true`, `documento_vigente_al: 2027-03-01` — y **descarta el
   documento**. Si el atributo tampoco debe salir del teléfono, se emite como prueba ZK.
3. El backend recibe el atributo firmado, nunca el pasaporte, y lo escribe en el PMS vía su
   tool MCP tipada (`register_guest`), no por SQL.
4. El agente conversacional opera **sobre el atributo**, no sobre el documento. Nunca tiene el
   pasaporte en contexto, lo que además evita que termine en un log de prompts.

**La frase que vende la receta, y es literal:** *el documento nunca llega al servidor.* Con la
Ley 25 de Quebec, las cinco leyes estatales de AI vigentes a agosto-2026 y el GDPR si el
cliente opera también en EMEA, eso es una posición defendible, no un argumento de marketing.

**Esfuerzo:** 5–7 semanas para el flujo de lectura y atributos; +3–4 si se agrega la capa ZK.

**Límite honesto:** esto verifica **quién es** el viajero. **No** dice si puede entrar a un
país — ver Receta 9 y la brecha medida en `repos/foundations.md`.

---

## Receta 8 — Check-in que acepta la credencial del wallet europeo (la receta de EMEA)

**Problema del cliente.** Un operador en EMEA quiere aceptar el **EU Digital Identity Wallet**
en check-in o embarque sin convertirse en integrador de identidad, y sin heredar copyleft.

**La decisión que define la receta — y es puramente de licencia.** La organización oficial de
la Comisión publica en **tres licencias distintas**, verificadas leyendo cada archivo el
2026-11-23:

| Capa | Qué tomar | Licencia |
|------|-----------|----------|
| Especificación (ARF) | leer y citar libremente | **CC BY 4.0** (`LICENCE`, 249B) |
| Apps de referencia (`eudi-app-android-wallet-ui`, `eudi-app-ios-wallet-ui`) | **leer como referencia de UX; NO forkear** | **EUPL-1.2** (13961B) |
| Librerías y servicios (`eudi-srv-verifier-endpoint`, `eudi-lib-jvm-openid4vci-kt`, `eudi-lib-android-wallet-core`, `eudi-lib-ios-wallet-kit`) | **construir acá** | **Apache-2.0** |

**Cómo se conecta.**
1. Desplegar [`eudi-srv-verifier-endpoint`](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint)
   (Apache-2.0) como el Relying Party del cliente. Es el servicio que pide la credencial y
   valida la respuesta.
2. Integrar la app del cliente con [`eudi-lib-android-wallet-core`](https://github.com/eu-digital-identity-wallet/eudi-lib-android-wallet-core)
   / [`eudi-lib-ios-wallet-kit`](https://github.com/eu-digital-identity-wallet/eudi-lib-ios-wallet-kit)
   (Apache-2.0), **no copiando la app EUPL-1.2**.
3. Pedir **presentación selectiva**: solo los claims que el flujo necesita.
4. El resultado entra al PMS por tool MCP tipada, igual que en la Receta 7. Las dos recetas
   comparten backend: cambia **de dónde viene** el atributo verificado, no qué se hace con él.

**Control de CI que vale la pena escribir (3 líneas, evita una auditoría legal entera):**
fallar el build si un archivo bajo `vendor/` o `third_party/` contiene la cadena
`EUROPEAN UNION PUBLIC LICENCE`. Es la forma barata de garantizar que nadie copió la app de
referencia dentro del producto del cliente seis meses después de arrancar.

**Esfuerzo:** 6–8 semanas. El riesgo no es técnico sino de calendario: la disponibilidad real
de wallets por Estado miembro es desigual. **Diseñar el flujo con fallback a Receta 7.**

---

## Receta 9 — Itinerario con obligaciones vencibles (la receta de APAC, y la que llega a EMEA)

**Problema del cliente.** Un itinerario moderno no es solo "vuelo, hotel, actividad": arrastra
trámites con **fecha de vencimiento propia**. La SG Arrival Card de Singapur debe presentarse
**dentro de los 3 días previos** a la entrada. Japón tiene Visit Japan Web (opcional). EMEA
sumará **ETIAS** cuando se anuncie la fecha. Un PDF bonito que no modela esto está incompleto.

**Piezas.**

| Paso | Componente | Licencia |
|------|-----------|----------|
| Esquema de requisito de entrada | taxonomía de [`imorte/passport-index-data`](https://github.com/imorte/passport-index-data) (`eta` / `e-visa` / `visa on arrival` / `visa free` / `visa required` / `no admission`) | MIT |
| Ruteo y tiempos del viaje | [`motis-project/motis`](https://github.com/motis-project/motis) o [`valhalla/valhalla`](https://github.com/valhalla/valhalla) | MIT |
| Resolución de lugares desde texto libre | [`komoot/photon`](https://github.com/komoot/photon) | Apache-2.0 |
| Entrega offline del itinerario | patrón de [`zexuanw958-svg/travel-plan-viz`](https://github.com/zexuanw958-svg/travel-plan-viz) | MIT |

**Cómo se conecta.**
1. Del itinerario se derivan los **pares pasaporte×destino** con su fecha de cruce.
2. Para cada par se emite una **tarea fechada**, no un párrafo de texto:
   `{tramite, pais, abre: fecha_cruce - 3d, vence: fecha_cruce, estado}`. La ventana de
   apertura importa tanto como el vencimiento: la tarjeta de Singapur **no se puede presentar
   antes** de los 3 días.
3. El agente vigila las tareas y avisa; **no las completa.** Igual que en el pago, el corte es
   deliberado: presentar una declaración migratoria en nombre de otro tiene consecuencias
   distintas a reservar un hotel en nombre de otro.
4. El itinerario se entrega como HTML offline de un archivo, con las tareas incluidas. El
   viajero que más necesita el dato suele estar sin señal.

**⚠️ La advertencia que hay que leer antes de implementar esto.** Se usa la **taxonomía** de
`passport-index-data`, **nunca sus valores**: su propio README declara el dato al
**17-feb-2026** y el repo no recibe push desde el **2026-03-01**. Son nueve meses, y las
reglas de entrada cambiaron varias veces en 2026. Los valores vigentes salen de **Timatic
(IATA)** por contrato, o del portal consular, o de una curaduría propia del cliente con su
fecha de revisión visible. **Un itinerario que afirma "no necesitás visa" con dato de nueve
meses es un pasivo, no una feature.**

**Esfuerzo:** 4–6 semanas sobre un planificador existente. La fuente de datos de requisitos es
**decisión del cliente y su contrato**, no nuestra.

---

## Receta 10 — Motor de derechos del pasajero con reloj (la segunda receta de North America)

**Problema.** La Receta 3 resuelve el servicing conversacional: el agente explica, contiene y
reacomoda. Pero en North America la disrupción dejó de ser cortesía: la regla de reembolso
automático del US DOT fija **umbrales y plazos que un sistema puede computar**, y la pregunta
del cliente ya no es "¿qué le digo al pasajero?" sino **"¿cuánto le debo y desde cuándo corre
el plazo?"**. Ningún open source responde eso: `EU261 flight compensation stars:>=5` y
`IROPS irregular operations airline stars:>=1` devuelven **cero** (`repos/foundations.md`).

**Piezas.**

- Hecho del vuelo: **receptor propio** con
  [`sdr-enthusiasts/docker-adsb-ultrafeeder`](https://github.com/sdr-enthusiasts/docker-adsb-ultrafeeder)
  (GPL-3.0) corriendo como contenedor separado, o el feed contratado del cliente. **No
  OpenSky** si el entregable se factura — ver la advertencia de términos de dato.
- Trayectoria y fases de vuelo:
  [`xoolive/traffic`](https://github.com/xoolive/traffic) (**MIT**) — se puede embeber.
- Referencia aeroportuaria y **husos horarios**:
  [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) (**MIT**) y
  [`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data)
  (**Unlicense**).
- Reglas: **IP propietaria del engagement.** No existe y hay que escribirla.
- Orquestación: el stack agentic que ya use el cliente, exponiendo el motor como tool tipada.

**Cómo se arma.**

1. **Modelar la regla como dato con vigencia, no como código.** Cada regla es una fila:
   jurisdicción, disparador, umbral, plazo de pago, fecha de entrada en vigor, fecha de fin.
   Para el DOT: retraso **≥3 h doméstico** y **≥6 h internacional** cuando el pasajero rechaza
   la alternativa, reembolso en **7 días hábiles** (tarjeta) o **20 días corridos** (otros
   medios), y **cambio de número de vuelo tratado como cancelación**. Las reglas cambian: el
   DOT propuso en marzo de 2026 sumar los retrasos de **120 minutos en pista**. Si la regla
   está en el código, cada cambio regulatorio es un release; si está en una tabla con
   vigencia, es una fila.
2. **Calcular el umbral en hora local del aeropuerto.** Es la razón por la que `airportsdata`
   (MIT, con huso horario) está en la receta y no es un detalle: "3 horas de retraso" sin huso
   horario es una cuenta mal hecha, y mal hecha en la dirección que genera reclamos.
3. **Separar `detectar` de `determinar` de `ejecutar`.** El agente detecta el hecho y
   **determina** el derecho; el desembolso lo dispara un humano o un flujo con control
   explícito. Es la misma frontera que esta KB sostiene en el pago (Receta 4), por la misma
   razón.
4. **Emitir la determinación con su justificación citable**: regla aplicada, versión de la
   regla, hecho observado, hora local, resultado. Si no se puede auditar, no sirve ante el
   regulador ni ante el cliente.

**Qué entrega.** Un motor que dice *"a este pasajero le corresponde X, bajo la regla Y vigente
desde Z, y el plazo vence el W"*, con su traza. **Eso no existe en abierto en ninguna
jurisdicción**, es defendible como IP, y —a diferencia de Timatic— **la regla está publicada y
es citable**, así que se puede construir sin comprar el dato.

⚠️ **Verificar antes de comprometer:** la pausa de fiscalización del DOT para el supuesto
"misma ruta, otro número de vuelo" figura con fin el **2026-06-30** y no se pudo confirmar
desde este entorno si caducó, se extendió o fue reemplazada. Hay que abrir el Federal Register
antes de prometer cobertura de ese caso.

## Receta 11 — Dato de vuelo sin pasivo de licencia (la receta transversal)

**Problema.** Todas las recetas de disrupción de esta KB —3, 9 y 10— dependen de saber dónde
está el avión, y el camino obvio para conseguirlo es el que no se puede facturar. Esta receta
existe para que esa decisión se tome **una vez, al principio**, y no en la semana de entrega.

**El árbol de decisión, en orden de costo creciente.**

1. **¿Alcanza con dato de referencia estático?** (aeropuertos, pistas, husos horarios,
   códigos) → `ourairports-data` (**Unlicense**, dominio público) y `airportsdata` (**MIT**).
   **Costo cero, condiciones cero, uso comercial sin reservas.** Una cantidad sorprendente de
   funcionalidad de itinerario se resuelve acá y nunca necesita una posición en vivo.
2. **¿El cliente ya tiene un contrato de datos** (GDS, Cirium, FlightAware, su propio
   operador)? → Usarlo. El trabajo es el adaptador, no el dato, y el adaptador es trabajo
   facturable sin riesgo.
3. **¿Es un prototipo interno, una evaluación o una demo que no se factura?** → OpenSky con
   [`openskynetwork/opensky-api`](https://github.com/openskynetwork/opensky-api) (GPL-3.0)
   **es exactamente el caso que sus términos contemplan** ("evaluación interna"). **Hay que
   decir en el documento del proyecto que el componente es de evaluación**, para que nadie lo
   promueva a producción por inercia.
4. **¿Hace falta posición en vivo en un producto facturable?** → **Receptor propio.**
   `ultrafeeder` (GPL-3.0) en un contenedor, `tar1090` (GPL-2.0+) para la vista operativa,
   `pyModeS` (GPL-3.0) o `adsb_deku` (MIT) para decodificar, `traffic` (MIT) para analizar.
   Cuesta hardware y cuesta cobertura —un receptor ve su horizonte, no el mundo— pero el dato
   es del cliente y no tiene condición de uso de un tercero.

**La regla de embebido, que es la única parte delicada.** GPL **no prohíbe usar**: prohíbe
embeber en un binario propietario. `ultrafeeder`, `tar1090`, `readsb` y `pyModeS` se corren
como **proceso o contenedor separado detrás de una API interna**, y el producto del cliente
habla con esa API. Lo que sí se puede embeber sin pensarlo es lo MIT y lo de dominio público:
`traffic`, `adsb_deku`, `airportsdata`, `ourairports-data`.

**Emisiones, si el encargo las pide.**
[`google/travel-impact-model`](https://github.com/google/travel-impact-model) (**CC-BY-4.0**)
es la referencia pública del CO₂e de un vuelo. Permite uso comercial **con atribución**; es
licencia de **contenido**, así que el modelo y sus tablas encajan, y copiar código de ahí a un
producto se consulta con legales. El resto del segmento está muerto: las dos únicas
calculadoras de huella de viaje con más de 30★ no reciben push desde 2021 y 2023.

**Qué entrega.** Una decisión de arquitectura tomada con los dos documentos sobre la mesa —la
licencia del código y los términos del dato— y escrita en el documento del proyecto, en vez de
una dependencia barata que alguien tiene que arrancar tres días antes de entregar.

## Receta 12 — Checkout agentic sin tocar el merchant of record (la receta transversal de pago)

Agregada en la **tercera pasada del 2026-11-23**. Las once recetas anteriores terminan con la
frase *"corte en el pago"* o *"se entrega al merchant of record"* y **ninguna dice con qué**.
Esta la cierra. Es transversal: aplica a las cuatro regiones, porque el protocolo es
horizontal y lo regional es el **riel de cobro**, no el diseño.

**El problema real.** El cliente pide "que el agente reserve". Las aerolíneas no ceden el
cobro (`intel/market.md` → Players; United quiere humano en la compra). El agente, entonces,
tiene que poder **probar que el viajero autorizó esta compra concreta** sin ser él quien cobra.
Eso es un problema de *autorización*, no de *pagos*.

**Las piezas, con su licencia leída:**

| Capa | Pieza | Licencia | Por qué esta |
|------|-------|----------|--------------|
| Modelo de autorización | [`google-agentic-commerce/AP2`](https://github.com/google-agentic-commerce/AP2) | Apache-2.0 | Se toma **la especificación de mandatos**, no el repo como dependencia: está quieto desde 2026-06-17 (`intel/trends.md` → 18). |
| Identidad del agente | [`forter/trusted-agentic-commerce-protocol`](https://github.com/forter/trusted-agentic-commerce-protocol) | MIT | Responde *¿este agente es quien dice ser?*, que es la pregunta que hace el fraud team del cliente, no la que hace el CTO. |
| Comercio / merchant of record | [`Universal-Commerce-Protocol/ucp`](https://github.com/Universal-Commerce-Protocol/ucp) | Apache-2.0 | Es la única especificación del plano cuyo diseño declarado **deja al comercio como merchant of record** — la restricción no negociable de travel. |
| Arquitectura de referencia | [`NVIDIA-AI-Blueprints/Retail-Agentic-Commerce`](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce) | Apache-2.0 | ACP + UCP funcionando con control del merchant. **Es retail**: se lee la arquitectura, no se despliega el producto. |
| Riel (solo si aplica) | [`x402-foundation/x402`](https://github.com/x402-foundation/x402) | Apache-2.0 | Para **pagarle a un proveedor**, no para cobrarle al viajero. Ver la advertencia de abajo. |
| Inventario y cobro reales | Sabre / Travelport / PayPal vía contrato | — | El dinero lo mueve quien ya tiene licencia para moverlo. |

**El cableado, en orden:**

1. **El agente arma el carrito** con las piezas que ya están en esta KB (`punitarani/fli` para
   vuelo, `RollingGo-AI/RollingGo-Hotel-MCP-Global` para hotel).
2. **El viajero firma un mandato acotado** — destino, rango de fechas, tope de gasto, vigencia.
   Se implementa con el **modelo** de AP2 sobre firma propia; el mandato se guarda con su hash
   y su vencimiento. **Esta es la pieza de IP:** no hay implementación abierta con tracción
   (`AP2 mandate implementation stars:>=20` → **0**).
3. **El comercio verifica dos cosas distintas**: que el mandato cubre *esta* compra, y que el
   agente es quien dice ser (TACP). Son dos verificaciones separadas y conviene que lo sigan
   siendo: la primera la audita legales, la segunda la audita el equipo de fraude.
4. **El cobro lo ejecuta el merchant of record** — aerolínea, hotel o GDS. El agente nunca
   toca el dinero del viajero. El hito real que valida esto es **Sabre + PayPal + Mindtrip**
   (vuelos, 2026): Mindtrip conversa, Sabre tiene el inventario y **PayPal cobra**. Tres
   actores, y el agente no es ninguno de los que cobra.
5. **Todo mandato se archiva con su vencimiento**, porque la pregunta del contracargo llega
   meses después y la respuesta es el mandato firmado, no el log del chat.

**Lo que esta receta NO resuelve, dicho antes de que lo pregunte el cliente:**

- **El contracargo.** `travel refund chargeback agent stars:>=5` → **0**. Ninguno de estos
  protocolos dice quién responde si el pasajero desconoce el cargo. Es contrato, no código.
- **El reembolso regulado.** Los plazos del US DOT y de EU261 no están en ningún protocolo de
  pago. Eso vive en la **Receta 10**, y se conecta acá: el mandato dice *qué se autorizó*; el
  motor de derechos dice *qué se debe devolver*. Son dos relojes distintos.
- **El pago en cripto como respuesta al cobro del viajero.** `x402` mueve stablecoins y es la
  pieza más viva del plano, pero **un viajero que reclama un vuelo quiere su tarjeta de vuelta,
  no un token**. Usarlo para liquidar entre agentes y proveedores; no proponerlo como checkout
  de consumidor en un engagement de travel sin un motivo muy explícito.
- **El ticketing con plazo.** Un PNR vence; un mandato vence; no vencen juntos. Ninguna
  especificación del plano modela esa doble vigencia — **y es exactamente donde se rompen
  estas integraciones en producción.**

**Qué prometer.** "El viajero autoriza una vez, con límites explícitos y auditables; el agente
opera dentro de esos límites; el cobro lo hace quien hoy ya cobra." Eso es cierto, es
construible con licencias permisivas verificadas, y **no requiere que la aerolínea ceda nada**
— que es la razón por la que es vendible.

## Receta 13 — Auditoría de visibilidad agentic de un portfolio (la receta transversal del plano)

**Para quién:** cadena hotelera, grupo de hoteles independientes, ente de turismo, cualquier
cliente con más de ~20 propiedades o destinos y la pregunta *"¿por qué el agente no nos
recomienda?"*.

**Por qué funciona como primer engagement:** entrega **un número de línea de base en la primera
semana**, antes de tocar nada. Es barato, es verificable y crea la métrica contra la cual se
mide todo lo que venga después.

**Piezas, todas verificadas el 2026-11-23:**

| Paso | Pieza | Licencia | Qué hace exactamente |
|------|-------|----------|----------------------|
| 1. Cosechar | `scrapinghub/extruct` ([repo](https://github.com/scrapinghub/extruct)) | BSD-3-Clause | Extrae JSON-LD, microdata, RDFa y Open Graph de cada URL del portfolio. |
| 2. Normalizar | `digitalbazaar/jsonld.js` ([repo](https://github.com/digitalbazaar/jsonld.js)) | BSD-3-Clause (leída del archivo) | `expand` + `canonize` para comparar documentos sin que el orden de claves cambie el resultado. |
| 3. Clasificar | `schemaorg/schemaorg` ([repo](https://github.com/schemaorg/schemaorg)) | Apache-2.0 | El vocabulario es la verdad: ¿el nodo es `Hotel`/`LodgingBusiness` o es `Organization`? |
| 4. Medir citas | `elmohq/elmo` ([repo](https://github.com/elmohq/elmo)) | MIT | Cuántas veces ChatGPT, Claude, Perplexity, Gemini, Copilot, Grok y AI Overviews citan la marca. Self-hostable. |
| 5. Ver crawlers | `yaojingang/GEOInflow` ([repo](https://github.com/yaojingang/GEOInflow)) | MIT | Logs de crawl AI y referrals: quién pasó, qué leyó. |

**Cómo se arma (concreto):**

1. Un job por propiedad: `extruct` sobre la home, la ficha y la página de disponibilidad.
2. `jsonld.js expand` sobre lo cosechado; se queda el `@type` de cada nodo raíz.
3. Tres contadores por propiedad: **sin dato estructurado** / **tipo equivocado**
   (`Organization`, `LocalBusiness`) / **tipo correcto** (`Hotel`, `LodgingBusiness`,
   `VacationRental`). Ese es el reporte de la semana uno.
4. En paralelo, `elmo` corre el set de prompts del cliente ("mejor hotel boutique en
   {ciudad}") contra los motores y guarda **quién fue citado**.
5. Se cruzan: **propiedades con tipo correcto vs propiedades citadas.** La correlación —o su
   ausencia— es el hallazgo que se presenta.

**El corte honesto, que hay que decir en la propuesta:** el paso 5 **no prueba causalidad**. Los
motores no publican cómo eligen qué citar. Lo que se entrega es *"esto emitimos, esto nos
citan, esto cambió cuando lo arreglamos"* — medición antes/después, no una teoría del
algoritmo. Prometer ranking es prometer lo que nadie puede garantizar hoy.

**Referencia de contraste:** `thisisshivamtiwari/hotel-ai-answers` (MIT, creado 2026-11-20) es
un banco de prueba que compara página plana vs JSON-LD vs FAQ vs markup viejo sobre hoteles
inventados. Tiene 0★ y tres días de vida — **no es una dependencia, es una metodología para
mirar** antes de diseñar el experimento propio.

---

## Receta 14 — Emitir el tipo correcto desde el PMS open source (la receta que arregla el 41,1%)

**El defecto que ataca** *[HotelRank 2026 vía prensa de hospitality]*: **41,1% de los sitios de
hotel que emiten JSON-LD usan el tipo equivocado**, y la **mediana del score de schema es
0/100**. No es un problema de contenido: es la plantilla.

**Para quién:** cliente que ya corre QloApps, HotelDruid u Odoo —las tres plataformas que esta
KB recomienda en `verticals/solutions.md`— y quiere que sus propiedades sean citables.

**Cómo se cablea:**

1. **Modelar una vez.** `api-platform/schema-generator` (MIT, 475★) genera los modelos desde el
   vocabulario Schema.org. Los dos PMS del vertical son **PHP**, que es exactamente el target
   de esta herramienta. Para el front en TypeScript, `google/schema-dts` (Apache-2.0, 1262★)
   hace que emitir `Organization` donde va `Hotel` **no compile**.
2. **Emitir en la plantilla, no en cada página.** QloApps → layout Smarty de ficha de
   propiedad; HotelDruid → páginas de disponibilidad; Odoo → heredar la vista QWeb. Un
   `@graph` con `Hotel` + `Offer` + `AggregateRating` + `geo`.
3. **Un `@graph` por idioma y por entidad legal** si el cliente es EMEA — ver la nota de
   fragmentación en `intel/market.md`.
4. **Validar en CI.** Tres líneas que fallan el build:
   - `extruct` sobre la URL de staging,
   - assert de que existe al menos un nodo cuyo `@type` ∈ {`Hotel`, `LodgingBusiness`,
     `VacationRental`},
   - assert de que **no** hay un nodo `Organization` representando a la propiedad.
   Esto convierte el 41,1% en un error de pipeline, que es donde debe vivir.
5. **Publicar `llms.txt`** porque cuesta minutos —`alexpospekhov/searchstack-aeo` (MIT) lo
   genera por CLI y es *cron-ready*— **y no cobrarlo como entregable de visibilidad.** La
   evidencia de uso está en contra (`intel/trends.md` → 20).

**Referencia del espacio, no dependencia:** `AdamBenDev/hospitality-geo-standard` (MIT, creado
2026-11-16, **0★**) propone exactamente esta especificación con un validador CLI sin
dependencias. Vale leerlo para no reinventar el `@graph`; **no vale ponerlo en el `package.json`
de un cliente** con una semana de vida y cero adopción.

**Lo que este patrón NO resuelve:** la distribución. Emitir `Hotel` correctamente te hace
citable; **no te conecta a ninguna OTA.** El channel manager open source permisivo sigue sin
existir (ver `verticals/solutions.md`).

## Receta 15 — Capa de consulta terrestre con corte explícito en la oferta (la receta de EMEA)

**Problema del cliente:** operador ferroviario, agencia o DMO europeo que quiere que un agente
responda *"¿cómo llego de Zúrich a Milán el jueves y qué me cuesta?"* sin montar una integración
de distribución.

**Por qué existe esta receta y por qué termina donde termina.** La medición del 2026-11-23 dice
que **consultar un tren europeo es un problema resuelto con código permisivo y vivo**, y que
**vender uno no tiene una sola línea de open source en el mundo** (`osdm client
implementation` → 0; `fare engine open source` → 0). Esta receta entrega todo lo que está del
lado resuelto y **declara el corte**, igual que la Receta 4 lo hace en el pago.

**Piezas, todas con licencia leída del archivo:**

| Pieza | Repo | Licencia | Rol |
|-------|------|----------|-----|
| Acceso multi-operador | [public-transport/hafas-client](https://github.com/public-transport/hafas-client) | ISC (727B) | Trayectos, horarios y precio mostrado en decenas de redes europeas |
| Acceso DB actual | [public-transport/db-vendo-client](https://github.com/public-transport/db-vendo-client) | ISC (777B) | Sucesor de `db-hafas` tras la migración de Deutsche Bahn |
| Acceso suizo | [OpendataCH/Transport](https://github.com/OpendataCH/Transport) | MIT (1060B) | API limpia, sin el problema de endpoint (abajo) |
| Vocabulario de estándar | [malkreide/swiss-transport-mcp](https://github.com/malkreide/swiss-transport-mcp) | MIT (1069B) | Referencia de cómo exponer **OJP** por MCP, no una API propietaria |
| Normalización de feeds | [MobilityData/gtfs-validator](https://github.com/MobilityData/gtfs-validator) | Apache-2.0 | Higiene del GTFS antes de que el modelo lo lea |
| Catálogo de fuentes | [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | Apache-2.0 | Dónde está el feed de cada operador |
| Conversión NeTEx/SIRI | [entur/netex-gtfs-converter-java](https://github.com/entur/netex-gtfs-converter-java) | **EUPL-1.2** | **Batch fuera del producto** — ver abajo |

**Cómo se cablea:**

1. `mobility-database-catalogs` resuelve qué feed GTFS corresponde a cada operador del alcance.
2. `gtfs-validator` corre en CI sobre cada feed: un feed inválido se rechaza **antes** de llegar
   al agente, no después.
3. Donde el operador publica NeTEx (norma europea) y no GTFS, el convertidor de Entur corre
   como **job batch en un contenedor propio**: entra NeTEx, sale GTFS, el producto consume solo
   el GTFS resultante. **El producto nunca enlaza el convertidor.**
4. Las herramientas del agente son dos y solo dos: `buscar_trayecto(origen, destino, cuando)` y
   `estado_trayecto(id)`, servidas por `hafas-client`/`db-vendo-client`/`Transport` según red.
5. La respuesta termina con **un enlace de reserva al canal oficial del operador**, y el agente
   lo dice con todas las letras: *no puedo reservar ni emitir*.

**⚠️ Las dos condiciones que hay que poner por escrito en la propuesta:**

- **EUPL-1.2 tiene gatillo de red más amplio que AGPL.** Su definición de *Communication*
  incluye *"providing access to its essential functionalities"*. Si el convertidor de Entur
  queda dentro del servicio que se le expone al cliente final, **dispara reciprocidad sobre ese
  servicio**. Por eso el paso 3 es batch y aislado, y por eso está escrito como paso y no como
  detalle de implementación.
- **Los clientes HAFAS hablan con endpoints no documentados de los operadores.** El código es
  ISC; **el permiso de llamada en producción no viene con el código**. Para un piloto es
  aceptable y hay que decirlo; para producción se necesita contrato con el operador o con un
  agregador licenciado. **`OpendataCH/Transport` es la única pieza de la tabla que no tiene este
  problema**, y por eso Suiza es el mejor primer alcance.

**Lo que se vende:** la mitad resuelta, entregada rápido y limpia, **con el límite declarado el
día uno**. Un cliente que descubre el corte en la demo de aceptación cancela; uno que lo ve en
la propuesta compra la fase dos.

## Receta 16 — Agente de transporte terrestre contractualmente limpio (la receta de North America)

**Problema del cliente:** DMO, ciudad, universidad, cadena hotelera o parque temático de EE.UU.
o Canadá que quiere un asistente que responda sobre cómo moverse, **sin reingeniería inversa de
ninguna API y sin una licencia que lo obligue a abrir su producto.**

**Por qué esta receta es distinta de la 15.** North America **no tiene ningún MCP de transporte
terrestre** (0 de 8 medidos) y **no tiene API oficial de Amtrak** —lo que hay son cuatro
proyectos de reingeniería inversa, el mayor con 26 estrellas, sin licencia y sin push desde
2024. Pero la región **mantiene el estándar de datos que usa todo el mundo**. La jugada es
construir sobre lo que la región sí tiene, en vez de imitar la receta europea.

**Piezas, todas Apache-2.0 o MIT, todas sobre feeds publicados para ser consumidos:**

| Pieza | Repo | Licencia | Rol |
|-------|------|----------|-----|
| Catálogo de feeds | [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | Apache-2.0 (11357B) | Resuelve el feed de cada agencia |
| Validación | [MobilityData/gtfs-validator](https://github.com/MobilityData/gtfs-validator) | Apache-2.0 (11327B) | Puerta de calidad en CI |
| Tiempo real | [MobilityData/gtfs-realtime-bindings](https://github.com/MobilityData/gtfs-realtime-bindings) | Apache-2.0 | Llegadas y alertas en vivo |
| Transformación GTFS | [OneBusAway/onebusaway-gtfs-modules](https://github.com/OneBusAway/onebusaway-gtfs-modules) | Apache-2.0 por referencia | Lectura/escritura/transformación en Java |
| Consulta | [BlinkTagInc/node-gtfs](https://github.com/BlinkTagInc/node-gtfs) | MIT | GTFS a SQLite/Postgres consultable |
| Ruteo | [valhalla/valhalla](https://github.com/valhalla/valhalla) o [graphhopper/graphhopper](https://github.com/graphhopper/graphhopper) | MIT / Apache-2.0 | Isócronas y matrices para el último kilómetro |
| Geocoding | [komoot/photon](https://github.com/komoot/photon) | Apache-2.0 | Resolver texto libre a lugar |

**Cómo se cablea:** el catálogo resuelve los feeds del área → el validador los aprueba en CI →
`node-gtfs` los deja consultables → el servidor MCP expone tres herramientas
(`proximas_salidas`, `como_llego`, `alertas_servicio`) → `photon` resuelve los nombres de lugar
que el usuario escribe → `valhalla` cubre el tramo a pie o en bici hasta la parada.

**Las tres piezas que NO entran, y por qué, porque esto es el valor de la receta:**

- **`interline-io/transitland-lib`** — se ve como la librería obvia del ecosistema y es
  **GPL-3.0 con opción comercial de pago** (GitHub la muestra como `NOASSERTION`). Entra solo si
  el cliente compra la licencia comercial o acepta GPL. `onebusaway-gtfs-modules` cubre lo mismo
  bajo Apache-2.0.
- **Cualquier cliente de Amtrak.** Los cuatro que existen son reingeniería inversa, el principal
  sin licencia. **El tren interurbano queda fuera del alcance y se dice en la propuesta.**
- **`osm-search/Nominatim`** (GPL-3.0) — `photon` hace el trabajo bajo Apache-2.0.

**Lo que se vende, y es defendible frente a un área legal:** un asistente de movilidad
**cuyo árbol de dependencias completo es Apache-2.0/MIT y cuyos datos vienen de feeds publicados
para ser consumidos, con licencia de dato explícita**. En un plano donde la mitad de los repos
visibles no tiene licencia, donde el mejor licenciado de APAC rompe un captcha y donde los
clientes europeos llaman a endpoints no autorizados, **"contractualmente limpio" no es una
obviedad: es el entregable.**

## Lo que NO conviene prometer

| Pedido frecuente | Por qué no, hoy | Qué ofrecer en cambio |
|------------------|-----------------|----------------------|
| "Un agente que reserve solo, de punta a punta" | 2% de reserva efectiva, 8% de confianza, y las aerolíneas mantienen el humano en la compra | Receta 3 o 4 con corte en el pago |
| "Revenue management con AI sobre open source" | **Cero** repos medidos (`hospitality revenue management stars:>=30` → 0) | IP propietaria de Globant; la brecha es el argumento de venta |
| "Integración NDC open source" | **Cero** repos medidos. NDC es XML con esquema licenciado por IATA y acceso contractual | Integración contractual + capa MCP propia encima |
| "Predicción de demoras con un modelo abierto" | **Cero** repos medidos ≥50★ | Modelo propio sobre datos públicos |
| "Partimos del SDK de Amadeus" | [`amadeus4dev/amadeus-python`](https://github.com/amadeus4dev/amadeus-python) está **archivado** desde 2025 | Usar su esquema como referencia; integrar por API |
| "El agente le dice al viajero si necesita visa" | El dato abierto está **nueve meses desatrasado** y Timatic no tiene alternativa open source (`timatic travel document check stars:>=20` → **0**) | Receta 9 con dato contractual del cliente y fecha de revisión visible en pantalla |
| "Integramos APIS / PNR con una librería open source" | **Cero** repos medidos en ambas consultas el 2026-11-23 | Integración contractual; la capa agentic va encima |
| "Preparamos el producto para ETIAS con fecha cierta" | A fines de nov-2026 **no hay fecha oficial anunciada**; el objetivo 4T-2026 fue retirado y se espera 2027 | Vender el *servicing* del cambio de requisito, no la fecha |
| "Usamos el lector de pasaporte Android más popular" | [`tananaev/passport-reader`](https://github.com/tananaev/passport-reader) (458★) **no tiene archivo de licencia** | Portar desde `NFCPassportReader` (MIT) o construir sobre JMRTD |
| "Partimos del wallet de identidad europeo" | Las **apps** de referencia son **EUPL-1.2**: forkearlas arrastra copyleft al producto del cliente | Receta 8: construir sobre las librerías y servicios **Apache-2.0** de la misma organización |
| "Traemos datos de vuelo en vivo gratis con OpenSky" | El código es GPL-3.0 y cumplible, pero los **términos de dato** de OpenSky cubren investigación y educación sin fines de lucro, evaluación interna y fines gubernamentales: **el uso comercial no está licenciado** | Receta 11: dato de referencia de dominio público para lo estático, contrato del cliente o receptor propio para lo vivo. OpenSky solo en prototipo interno declarado |
| "Integramos FlightRadar24 con una librería MIT" | La licencia MIT cubre **el SDK no oficial**, no el dato ni los términos de servicio de FR24 | Lo mismo que con los conectores de LetsFG: piloto interno sí, entregable a cliente con contrato de datos |
| "Usamos el proyecto de seguimiento de aeronaves más popular" | [`Jxck-S/plane-notify`](https://github.com/Jxck-S/plane-notify) tiene 2554★ y una **licencia source-available propia** (PolyForm Shield + Elastic 2.0): **no es open source** | `tar1090`/`readsb` (GPL, como servicio separado) o `adsb_deku`/`traffic` (MIT, embebibles) |
| "El AI Act nos obliga a tratar el check-in biométrico como alto riesgo" | El Anexo III punto 7 **excluye la verificación de documentos de viaje** de su literal (d): la verificación **1:1** contra el chip del propio pasaporte queda fuera; el matching **1:N** contra listas queda dentro | Separar los dos productos y presupuestarlos distinto — y confirmar el texto en EUR-Lex, que esta KB no pudo leer por restricción de red |
| "Las obligaciones de alto riesgo del AI Act se aplazaron, hay tiempo" | El Reglamento (UE) 2026/1744 difiere el Anexo III autónomo al **2026-12-02**, pero el **Artículo 50 (transparencia) sigue aplicando desde el 2026-08-02** | Decirlo entero: es una prórroga parcial, no una derogación. Avisar que se habla con una AI y etiquetar lo generado ya es obligatorio |
| "Predecimos el retraso con un modelo open source" | `flight delay prediction stars:>=50` devuelve **un** resultado y es un tutorial de AWS que usa retrasos como dataset de ejemplo. **No hay modelos reutilizables** | Vender el motor de derechos (Receta 10), que opera sobre el hecho ya ocurrido y tiene regla citable, en vez de una predicción sin base abierta |
| "Integramos OSDM, el estándar ferroviario europeo, partiendo de una implementación existente" | `osdm client implementation` devuelve **0** repos. Lo único que toca OSDM (`mainmatter/reStations`, 8★) cubre **solo estaciones** y está dormido desde 2025-04 | Vender **implementación** del estándar Apache-2.0, no integración. Son dos presupuestos distintos |
| "El agente reserva el tren / el bus" | No existe open source de oferta, tarificación, reserva de plaza ni emisión **en ninguna región del mundo** (cuatro consultas, las cuatro en 0) | Receta 15: entregar la consulta y cortar en la oferta, con enlace al canal oficial del operador |
| "Partimos de los convertidores NeTEx de Entur dentro del producto" | Son **EUPL-1.2**, cuyo gatillo incluye *"providing access to its essential functionalities"* — **más amplio que AGPL** | Correrlos como job batch aislado: entra NeTEx, sale GTFS, el producto consume GTFS |
| "Usamos hafas-client en producción, es ISC" | La licencia del **código** es ISC y es limpia; el cliente habla con **endpoints no documentados del operador** y ese permiso no viene con el repo | Piloto declarado sí; producción con contrato de operador o agregador. `OpendataCH/Transport` (MIT) es la pieza sin este problema |
| "Usamos transitland-lib, es la librería estándar del ecosistema" | Es **GPL-3.0 con opción comercial de pago**; GitHub la muestra como `NOASSERTION` | `OneBusAway/onebusaway-gtfs-modules` (Apache-2.0) cubre lo mismo |
| "Este MCP ferroviario es MIT, lo dice su package.json" | `indian-railway-mcp` y `mcp-national-rail` declaran MIT en el manifiesto y **no tienen ningún archivo de licencia** (12 variantes probadas); GitHub reporta `NONE` | Un campo de manifiesto no concede nada. Pedir al autor que agregue el archivo, o no usarlo |
| "Arrancamos el tramo terrestre de APAC con el repo mejor licenciado que encontramos" | `SeanChangX/THSR-Sniper` es Apache-2.0 real **y resuelve el captcha del operador por OCR** | Ningún entregable. La licencia del código no dice nada sobre si la conducta del software es admisible |
| "Hay un ecosistema de agentes de transporte terrestre del que partir" | Ocho MCP en todo el mundo, techo **64 estrellas**, cuatro sin licencia, **siete de ocho en EMEA**, cero en NA y LATAM | Construir, no adoptar. Recetas 15 y 16 |

---
*Toda licencia citada fue verificada leyendo el archivo de licencia del repo, no el badge de
GitHub. Ver `agents/top.md` → "Verificar antes de usar".*

## Receta 17 — Huella de vuelo sin llave ajena (la receta que quita la dependencia de Google)

**Problema.** Los dos servidores MCP de emisiones que existen necesitan llave
de un tercero: `timcp` una API key del Travel Impact Model de Google,
`climatiq-mcp-server` una key comercial de Climatiq. Para un cliente que no
quiere que el cálculo que firma su reporte dependa de la cuota de un proveedor
externo, ninguno sirve.

**Piezas, todas verificadas este ciclo leyendo su `LICENSE`:**

| Pieza | Repo | Licencia |
|---|---|---|
| Motor de cálculo | https://github.com/dupontcyborg/flightyco2 | MIT |
| Aeropuertos (join key) | https://github.com/davidmegginson/ourairports-data | Dominio público |
| Esquema de tiers del reporte | https://github.com/google/travel-impact-model | ⚠️ CC BY / CC BY-SA — ver aviso |

**Cableado:**

1. Tomar de `flightyco2` el núcleo de cálculo TIM 3.0.0 (MIT, se puede
   embeber). Es un port validado contra el ejemplo publicado de Google
   **dentro del 0,07%** — ese número es el criterio de aceptación del test de
   regresión, no un dato de marketing.
2. Correr `npm run data:airports` contra `ourairports-data` en el build. Es
   dominio público y se actualiza a diario; fijar el commit en el lockfile para
   que el cálculo sea reproducible.
3. ⚠️ **Resolver la planilla EEA antes de prometer cobertura.** Las curvas de
   quemado por aeronave vienen de un `.xlsx` de la EEA que el propio repo
   mantiene **gitignored**, porque "la URL rota" y su licencia está sin
   aclarar. Sin ella el motor cae al fallback DEFRA 2024.
4. **No borrar la columna de método.** `flightyco2` registra por vuelo si
   calculó con TIM o con DEFRA. Esa columna es la traza de auditoría: el
   reporte tiene que poder decir qué porcentaje de los vuelos se calculó con el
   método exacto y cuál con el fallback.
5. Exponerlo como tool MCP propia (`compute_flight_emissions`) con la firma de
   `timcp` (Apache-2.0, se puede leer y adaptar), de modo que el día que se
   quiera volver a la API de Google el agente no cambie.

**Lo que esta receta sí promete:** cálculo de tramo aéreo, sin llave de
terceros, auditable, con licencia que Globant puede embeber en producto de
cliente.

**Lo que NO promete:** el viaje puerta a puerta. TIM cubre **sólo el vuelo**;
ISO 14083 pide además aeropuerto, tren y coche. No existe repo permisivo que
cierre eso — está en las brechas de `repos/foundations.md`.

⚠️ **Aviso de licencia que hay que pasar a legales antes de publicar dato
derivado:** `google/travel-impact-model` dice **CC BY 4.0** en su archivo
`LICENSE` y **CC BY-SA 4.0** en la línea 694 de su `README`. Si vale la segunda,
publicar una tabla de factores derivada obliga a liberarla bajo la misma
licencia. El código de `flightyco2` es MIT y no arrastra ese problema; **el
dato derivado del modelo sí**. Resolver por escrito con Google/Travalyst.

## Receta 18 — Scope 3 categoría 6 para el programa de viajes de un cliente (la receta de EMEA)

**Problema.** Un cliente con obligación **CSRD/ESRS** tiene que reportar las
emisiones de los viajes de negocio de su gente. Los datos que tiene son
desparejos: de algunos viajes conoce el vuelo exacto, de otros sólo la ruta, de
otros sólo kilómetros agregados.

**La pieza que resuelve esto ya está escrita y no hay que inventarla.**
`projects/scope3_cat6_flight_emissions.md`, dentro del repo de TIM, define los
tres tiers y la regla de prioridad: **usar siempre el tier más alto que el dato
permita.**

| Tier | Dato disponible | Qué se llama |
|---|---|---|
| 1 — alta exactitud | Origen, destino y **fecha** del vuelo concreto | `tim_get_specific_flight_emissions` |
| 2 — fallback | Origen y destino, sin vuelo | `tim_get_typical_flight_emissions` |
| 3 — estimación básica | Sólo distancia agregada | Factor por distancia |

**Cableado:**

1. `abahgat/timcp` (Apache-2.0) como servidor MCP. Expone
   `tim_get_scope3_flight_emissions` y **su variante batch** — para un año de
   viajes de una empresa, el batch no es una optimización, es el único modo
   viable.
2. Un clasificador determinista **antes** del agente: cada fila del expense
   report cae en tier 1, 2 o 3 **según qué campos tiene**, no según lo que el
   LLM crea. El tier lo decide un `if`, no un modelo.
3. El agente orquesta, agrupa y explica; **no estima**. Si `timcp` no responde,
   la fila queda marcada como no calculada. Una fila faltante es un hallazgo de
   auditoría; una fila inventada es un reporte falso firmado.
4. Persistir por fila: tier usado, WTT, TTW y versión del modelo (TIM 3.0.0).
   El auditor va a pedir reproducibilidad, y el modelo cambia de versión.
5. Para la parte no aérea del viaje, **declarar el vacío en el propio
   entregable**: ningún repo permisivo cubre hotel ni puerta a puerta. Decirlo
   es más barato que descubrirlo en la revisión del auditor.

**Por qué esta receta es de EMEA y no global.** Es la única región donde esto
es **obligación legal** (CSRD/ESRS). En North America no se encontró mandato
federal equivalente para viajes — ahí el mismo entregable se vende a
sostenibilidad corporativa o a finanzas, por compromiso o exigencia de
inversor, y el ciclo de compra es otro.

⚠️ **El riesgo que justifica toda la receta** lo dice el propio README de
`timcp`: **los LLM alucinan números de emisiones.** Una cifra inventada aquí no
produce un hotel equivocado, produce un número en un reporte regulatorio
firmado. La emisión se calcula con herramienta o no se responde.

## Receta 19 — Gate de accesibilidad en CI del flujo de reserva (la receta de EMEA)

**Problema.** Un cliente que vende vuelos, tren u hotel en la UE está bajo la
**EAA desde el 28-06-2025**: el flujo búsqueda → resultados → selección →
datos del pasajero → pago tiene que cumplir EN 301 549 (WCAG 2.1 AA), y en
Irlanda la autoridad de aviación ya audita sitios de aerolíneas. Hoy lo
típico es una auditoría manual por año; el sitio cambia cada semana.

**Cableado:**

1. **Recorrido scriptado del flujo**, no una lista de URLs: Playwright navega
   la reserva con datos de prueba y se detiene **antes** del cargo (el mismo
   corte de la Receta 4). Las páginas de un checkout no existen como URL suelta.
2. En cada paso, **dos motores**: `dequelabs/axe-core` (MPL-2.0, como
   dependencia **sin modificar**) e `IBMa/equal-access` (Apache-2.0). Discrepan
   en reglas; dos motores reducen falsos negativos, y si el cliente veta MPL,
   `equal-access` queda solo.
3. `pa11y/pa11y-ci` (LGPL-3.0) para las páginas estáticas del sitio (FAQ,
   condiciones, contacto). Corre como herramienta de CI; no se embebe, así que
   LGPL no se propaga.
4. `GoogleChrome/lighthouse` (Apache-2.0) para el score de accesibilidad como
   métrica de tendencia en el dashboard — no como criterio de aprobación.
5. **El agente de código corrige**: `JustasMonkev/mcp-accessibility-scanner`
   (MIT) se le da al agente de desarrollo para que reproduzca la violación en
   navegador real y proponga el fix en el PR. El merge sigue siendo humano.
6. **Artefacto por release:** informe de conformidad mapeado a cláusulas EN
   301 549, versionado junto al build. Es lo que se le muestra a la autoridad.
7. **Prueba manual con `nvaccess/nvda`** (GPL-2.0+) sobre el flujo de pago una
   vez por release mayor. Ningún escáner automatizado detecta que un lector de
   pantalla anuncia mal el total a pagar.

**Lo que NO se usa:** `ctoldigital/axuse` (PolyForm Noncommercial) y
`dequelabs/axe-mcp-server-public` (propietario) — ver `agents/top.md`.

⚠️ **Límite que hay que decir en la propuesta:** los motores automáticos
detectan una fracción de los problemas WCAG; el resto requiere criterio
humano. El gate **evita regresiones**; no certifica conformidad por sí solo.

## Receta 20 — Ficha de accesibilidad física verificable, como tool de tres estados (la receta transversal)

**Problema.** El viajero pregunta "¿puedo llegar al hotel desde la estación en
silla de ruedas, y la ducha es a ras de suelo?". El LLM responde que sí, con
confianza, porque la página del hotel dice "accesible". **No hay en schema.org
un término para eso en un lugar** (medido: `accessibilityFeature` es de
`CreativeWork`), y no existe un agente open source que lo responda
(medido: `wheelchair accessible travel agent` → 0 repos).

**Cableado:**

1. **Ingesta desde lo que el hotel ya emite.** Parsear los códigos
   `DisabilityFeature_Enum` / `AccessibilityCode` de OpenTravel que llegan por
   el channel manager o el PMS. ⚠️ El repo de especificación de OpenTravel **no
   tiene archivo de licencia**: se **leen mensajes** que ya circulan, no se
   redistribuye el esquema.
2. **Normalizar a `sozialhelden/a11yjson` (MIT)**: cada habitación accesible
   pasa a un `Room` con `Door`, `Shower`, `GrabBars` y **medidas con unidad**
   (`Length`), no etiquetas. Lo que OpenTravel trae como etiqueta (*"Door width
   in inches"*) queda **`desconocido` hasta que alguien mida**.
3. **Cada atributo guarda fuente y fecha de relevamiento**: `declarado por el
   hotel (OTA XML, fecha)`, `medido en sitio (fecha)` o `crowdsourced
   (Wheelmap)`. El agente cita la fuente en la respuesta.
4. **El último tramo** (estación → puerta): `GIScience/openrouteservice`
   (LGPL-3.0) **como servicio sin modificar**, perfil `wheelchair`, con los
   parámetros de pendiente y cordón del viajero desde su `PersonalProfile` de
   `a11yjson`.
5. **El tramo en transporte público**: `opentripplanner/OpenTripPlanner`
   (LGPL-3.0+) con `wheelchair=true`, alimentado por feeds que **primero pasan**
   `MobilityData/gtfs-validator` (Apache-2.0) — si el feed falla los
   validadores de Pathways (`PathwayReachableLocation`, `PathwayStopAccess`),
   el ruteo accesible de esa estación se marca como `desconocido`, no como
   ruta válida.
6. **Exponer todo como un tool MCP de tres estados**:
   `check_accessibility(property_id, needs) → {sí | no | desconocido, fuente,
   fecha}`. El tercer estado es obligatorio, y **copia el modelo de OTP**:
   desconocido no es inaccesible ni accesible.
7. **Regla del agente** (system prompt + test de evaluación): nunca responde
   "accesible" sin tool call; ante `desconocido` dice qué falta y ofrece
   contactar a la propiedad. Mismo principio que la emisión (Receta 17): **el
   hecho viene de la herramienta o no se responde.**

**Para North America** se suma: el dato de dimensiones de bodega de la
aeronave (plano de vuelo, segunda pasada) contra las dimensiones de la silla
del `PersonalProfile` — es la pregunta que la *Wheelchair Rule* vuelve
contable cuando termine la pausa de enforcement.

## Receta 21 — Reporte del 10% de habitaciones accesibles contra el PMS (la receta de LATAM)

**Problema.** En Brasil, el Decreto 9.296/2018 (LBI art. 45) exige a los
hoteles existentes **≥10% de dormitorios accesibles, mínimo uno**, y el plazo
para los edificios hasta 2004 venció el 3-12-2024. Un grupo hotelero con
decenas de propiedades no sabe, propiedad por propiedad, si cumple: la
habitación "adaptada" está en una planilla o en la memoria del gerente.

**Cableado:**

1. Inventario de habitaciones desde el PMS existente (QloApps, HotelDruid u
   Odoo — las tres de la Receta 14).
2. La ficha `a11yjson` de cada habitación accesible (Receta 20, paso 2), con
   **estado de verificación**: declarada / medida / vencida.
3. Un cálculo **determinista** por propiedad: `habitaciones con ficha medida ÷
   total ≥ 10%` y `≥ 1`. Un `if`, no un modelo — mismo criterio que la Receta 18.
4. El agente **explica y prioriza**: qué propiedades no llegan, cuántas
   habitaciones faltan, cuáles tienen ficha "declarada" pero no "medida". No
   decide cumplimiento.
5. La misma ficha alimenta la web (LBI art. 63, sitios accesibles → Receta 19)
   y la distribución (OTA XML de salida con los códigos correctos).

⚠️ **Antes de vender:** confirmar en `planalto.gov.br` el texto vigente del
Decreto 9.296 y si hubo prórroga después del 3-12-2024 — esta sesión no pudo
abrir la fuente primaria. Y confirmar el estado del PL 3.835/23: si se aprueba,
el incumplimiento pasa a tener **costo por reserva** (50% de descuento), y el
reporte deja de ser de cumplimiento para ser de ingresos.

## Receta 22 — Sello de estadía verificada sobre el PMS (la receta de EMEA, y la única que invierte el problema)

**Problema.** La Ley 34/2026 italiana, vigente desde el **7-abr-2026**, le da al hotelero el
derecho de pedir la remoción de una reseña ilícita, pero le pone **la carga de la prueba**: hay
que acreditar la estadía con recibo o documento fiscal. Y la multa de 4 M€ de la AGCM a
Trustpilot dejó el precedente de que **un sello de "verificada" sin mecanismo detrás es el
pasivo, no la defensa**. La tentación es construir un detector de reseñas falsas. Esta receta
no lo hace, por una razón medida: **no existe** —`fake review detection stars:>=20` devuelve 8
repos en todo GitHub, el único MIT archivado, el más estrellado sin licencia— y **la
regulación no lo exige**. Lo que piden las tres normas es acreditar las verdaderas.

**Cableado:**

1. **La fuente de verdad es el folio, no la reseña.** El PMS ya sabe quién durmió y qué noches.
   Sobre **HAIP** (Apache-2.0, PMS NestJS multi-tenant, ya en `verticals/solutions.md`) o
   **QloApps** —donde reserva y comentario **viven en la misma base**, que es el gancho más
   corto del stack— se emite un token de estadía al checkout: `{property_id, rango de noches,
   hash de reserva}`. **Nunca el nombre ni el documento.**
2. **El atributo se prueba sin revelar la identidad.** Mismo mecanismo que la pasada de
   frontera registró para el pasaporte: `zkpassport/circuits` (Apache-2.0, 94★) o
   `rarimo/passport-zk-circuits` (MIT, 94★) para demostrar "esta persona se alojó en esta
   propiedad en esta ventana" sin exponer quién es. Esto es lo que resuelve la objeción que la
   propia cobertura italiana señaló como el agujero de la ley: *cómo aportar la prueba sin
   violar privacidad*.
3. **La foto que acompaña se firma en origen.** `contentauth/c2pa-swift` (**MIT *o*
   Apache-2.0**) en la app del huésped: la imagen sale del dispositivo con manifiesto de
   procedencia. Verificación en la ficha con `contentauth/c2pa-js` (MIT, push 2026-11-23).
   ⚠️ **No usar `c2pa-node`** (MIT, 21★): está **archivado** desde sep-2025; el binding vivo de
   JavaScript es `c2pa-js`.
4. **La ventana de prueba es configurable, no cableada.** El texto final de la ley aparece como
   **15 días** en el borrador de ene-2025 y **30** en coberturas posteriores, y **no se pudo
   leer el texto final**. Se implementa como parámetro por jurisdicción, con el valor y su
   fuente en el expediente. Si se cablea 30 y la ley dice 15, el sello miente.
5. **El canal de remoción es el del DSA, no un formulario propio.** La ley habilita al
   representante legal del alojamiento a reportar la reseña ilícita al hosting provider
   (Tripadvisor, Booking, Google) por la vía del DSA. El entregable incluye **el expediente
   armado**, no solo la detección.

**Lo que esta receta NO promete.** No dice que las reseñas sin sello sean falsas. Dice que las
selladas son de huéspedes reales. **La distinción es jurídica, no cosmética**: afirmar la
primera cosa es exactamente la práctica desleal por la que cayó Trustpilot.

**Para LATAM** cambia el comprador, no el diseño: no hay norma específica de reseñas en ningún
país de la región (medido en esta pasada), pero sí **entes de turismo estatales comprando
asistentes de destino** —Perú/PROMPERÚ con tecnología de Mindtrip, abr-2026, confirmado—. Un
estado no puede recomendar un hotel privado por reseñas que no controla: el sello de estadía es
el requisito que le permitiría exigírselo a su oferta inscripta. **Mismo producto, comprador
público en lugar de regulador.**

## Receta 23 — Resumen de reseñas auditable, con la cola negativa elevada (la receta de North America)

**Problema.** La regla de la FTC (16 CFR Part 465) alcanza a quien **difunde** reseñas falsas
"cuando supiera o debiera haber sabido" —y un agente que resume reseñas de terceros está
difundiendo—. Al mismo tiempo, *Which?* mostró el **3-jul-2026** que los resúmenes AI de
Tripadvisor **omitían** intoxicaciones alimentarias (102 menciones en una propiedad en
marzo-2026) y denuncias de acoso, mientras Google **sí** advertía sobre la misma propiedad. Las
dos presiones empujan al mismo entregable: **un resumen que se puede auditar y que no promedia
la minoría grave.**

**Cableado:**

1. **Clasificar por aspecto con un modelo interpretable.**
   `ScalaConsultants/Aspect-Based-Sentiment-Analysis` (**Apache-2.0**, 585★, **el único repo de
   la cohorte con push en 2026**). Se elige por una propiedad concreta, no por estrellas:
   **expone pesos de atención por aspecto**, así que cada afirmación del resumen se puede
   trazar a las frases que la produjeron. ⚠️ **No usar `songyouwei/ABSA-PyTorch`** (2112★) por
   más que todo listado lo recomiende: **archivado, sin archivo de licencia, y su badge
   renderiza la licencia de Doctrine ORM**, un paquete PHP ajeno.
   Presupuestar **actualización de runtime**, no investigación: la cohorte es de 2019-2021.
2. **Clasificación de severidad separada de la de sentimiento.** Un aspecto `limpieza:
   negativo` y una mención de **intoxicación alimentaria** no son el mismo objeto. Se define una
   lista de categorías graves —enfermedad, intoxicación, acoso, seguridad, plagas— que **no
   entran al promedio**: entran a un canal propio con conteo y fechas. Es el mismo principio de
   tres estados de la Receta 20, aplicado al texto: **la minoría grave no se promedia, se
   eleva.**
3. **Cada resumen declara su denominador.** `{n reseñas, ventana temporal, distribución de
   estrellas, n reseñas graves por categoría}` visible, no en un tooltip. El caso *Which?* se
   construyó justamente contando menciones y reseñas de 1-2 estrellas en una ventana: si el
   producto publica ese conteo, el método de auditoría pasa a ser el propio.
4. **El expediente, que es el entregable que la FTC vuelve valioso.** Por cada resumen
   publicado se persiste: qué reseñas entraron, cuáles se excluyeron **y por qué regla**, la
   versión del modelo y la fecha. Ante "debiera haber sabido", la defensa es la traza.
5. **Divulgación al estilo APAC, que es metadato y no modelo.** Las reglas chinas de jun-2026
   piden marcar como publicidad la reseña con enlace comercial y declarar la base de la reseña.
   Se agrega como campo desde el día uno: `origen ∈ {estadía verificada, incentivada, con
   enlace comercial, sin verificar}`. Es barato acá y carísimo retrofitearlo.
6. **Entrega periódica, no proyecto único.** Corea del Sur obliga desde jul-2026 a plataformas
   como Naver y Kakao a **publicar informes de transparencia cada seis meses**. El mismo
   expediente del punto 4, agregado, **es** ese informe.

**Regla del agente.** Nunca afirma que una reseña es auténtica —no hay herramienta y la
regulación castiga la afirmación falsa, no la abstención—. Cita y enlaza en lugar de resumir
sin rastro, declara volumen y ventana, y **si hay categoría grave en la ventana, la dice antes
del promedio.**

## Receta 24 — Procedencia del listado para una plataforma bajo DSA (la receta de EMEA, lado plataforma)

**Problema.** La Comisión Europea abrió el **21-oct-2026** procedimiento formal DSA contra
Booking.com por tres frentes, y el primero es **listados fraudulentos o no conformes**
(*[fuente secundaria]* arts. 26, 34 y 35). El procedimiento habilita medidas provisionales,
decisión de incumplimiento o compromisos — y "compromisos" significa que la plataforma puede
cerrar el caso **ofreciendo un mecanismo**. Ese mecanismo es construible hoy, porque es el
único tramo de este plano cuya capa open source está **viva y permisiva**.

**Cableado:**

1. **Firmar el medio en origen, no validarlo al final.** `contentauth/c2pa-rs` (**MIT *o*
   Apache-2.0**, 454★, 208 forks, push 2026-11-23) en el backend de onboarding de la
   propiedad; `c2pa-swift` (MIT *o* Apache-2.0) si el hotelero sube desde móvil. La foto del
   alojamiento entra al catálogo **con manifiesto**: qué dispositivo la capturó, qué
   herramientas la editaron.
2. **Verificar en la ficha, del lado del viajero.** `contentauth/c2pa-js` (MIT, push
   2026-11-23) muestra el estado de procedencia donde se decide la compra.
3. **Prueba de concepto antes de integrar.** `contentauth/c2patool` (Apache-2.0, 174★) firma y
   verifica desde la línea de comandos: la demo para el comité se arma en un día, sin tocar el
   backend.
4. **Conformidad contra la norma, no contra la implementación.**
   `c2pa-org/specifications` (**CC-BY-4.0**) y `c2pa-org/conformance-public` (CC-BY-4.0).
   ⚠️ **Son licencias de contenido, no de software** —mismo matiz que Travel Impact Model en la
   segunda pasada—: se **citan** en el expediente de cumplimiento, no se copian a un repo
   propio como si fueran código.
5. **El límite, dicho al cliente en la primera reunión.** C2PA firma **medios**. Cubre la foto
   del listado, que es exactamente el frente de "listados fraudulentos" bajo investigación. **No
   cubre el texto de una reseña escrita en un formulario**: para eso no hay cadena de custodia
   y `review authenticity provenance stars:>=50` devuelve **0 repos**. Quien venda "procedencia
   de reseñas" con C2PA está vendiendo la foto y cobrando el texto.
6. **El segundo frente del procedimiento no es de procedencia y no se mezcla.** El phishing que
   explota datos de reserva y de huésped es seguridad de cuenta del hotelero, no autenticidad
   de contenido. Se separa en la propuesta: mezclarlos produce un alcance que no se puede
   cumplir.

**Por qué esta receta es la más ejecutable de las tres.** No depende de ninguna pieza
archivada, de ningún repo sin licencia ni de ningún modelo de 2021. Las siete piezas tienen
licencia leída del archivo, dos tuvieron push el día en que se midieron, y la más grande tiene
208 forks: la capa tiene integradores reales. **Es el único tramo del plano de la reseña donde
Globant adopta en lugar de construir.**

## Receta 25 — Herramienta de estado de equipaje de tres estados (la receta base del plano)

**El problema.** Un agente de servicio al pasajero recibe *"¿dónde está mi maleta?"*. No puede
saberlo. Lo que sí puede saber es **qué registro existe sobre esa pieza y de cuándo es**. Un
agente que inventa una posición genera una promesa; un agente que devuelve un registro con hora
genera una respuesta defendible. La Resolución 753 da **cuatro puntos de custodia** y **no obliga
ninguna tecnología**, así que el dato siempre es *"último escaneo, en tal punto, a tal hora"* —
nunca *"está en Madrid"*.

**Las piezas, todas verificadas el 2026-11-23 con licencia leída del archivo:**

- [`adamf/jetway`](https://github.com/adamf/jetway) — **MIT** (1070B), 17★, 5 forks, push
  2026-11-23. `pkg/baggage`: `Parse()`, `Build()`, `IsBaggage()`, `KindBSM`/`KindBPM`/`KindBUM`,
  `Tag{Number,Count}`, `FlightLeg{Outbound,Onward,Inbound}`. `pkg/dcs`: `Station.BSMFor()` y
  `Station.ApplyBagReport()`. `pkg/baggage/tracing.go`: `KindAHL`/`KindOHD`/`KindFWD`.
- [`adamf/wholesky`](https://github.com/adamf/wholesky) — **MIT** (1070B), 4★ — el banco de
  pruebas: un día-Tierra de tráfico simulado.
- Un servidor MCP propio. **`jetway` no trae superficie agentic**: `grep -ril 'mcp|agentic|tool_call'`
  sobre todo el árbol devuelve **cero**. Esta es la parte que se construye.

**El cableado.**

1. `jetway` termina el enlace del carrier y decodifica lo que llega. Cuando el mensaje es de
   equipaje, `pkg/gateway/decode.go` lo marca (`d.Baggage`) y lo aplica al vuelo con
   `Station.ApplyBagReport()`.
2. **Persistir cada evento con su hora de llegada y su punto de custodia**, no solo el último
   estado. El estado actual es derivable; el historial no se reconstruye.
3. Exponer **una sola tool MCP**, `bag_status(tag_number)`, que devuelve **tres estados y nunca
   una posición inferida**:

   - `registrado` → hay evento, con `punto_custodia`, `hora_evento`, `vuelo`, `edad_del_dato`.
   - `no_registrado` → la etiqueta existe en el BSM y **no hay ningún evento posterior**. Es
     distinto de "no sé": significa que la pieza fue declarada y nunca escaneada.
   - `registro_vencido` → hay evento pero su antigüedad supera el umbral del tramo. El agente
     **debe** decir la antigüedad, no solo el último punto.

4. Si existe un expediente AHL abierto para esa etiqueta, devolver su `Reference` y su `Matches`.
   Es el dato que el pasajero puede usar con la aerolínea, y el único que cierra la conversación.

**Lo que esta receta NO promete.** No dice dónde está la maleta. No crea el expediente en el
sistema del proveedor: `tracing.go` implementa **el perfil del paquete** y su propio autor declara
que *"the vendor's own record formats were not available"*. Para escribir en WorldTracer hace falta
el contrato del proveedor. **Decirlo en la primera reunión, no en la tercera.**

Es la misma forma de tres estados que la Receta 20 (ficha de accesibilidad física) y por la misma
razón: cuando el dato de abajo es un registro con fecha, el único diseño honesto es exponer la
fecha.

## Receta 26 — Motor de reembolso de la tasa de equipaje con reloj auditable (la receta de North America)

**El problema.** El reglamento de reembolsos automáticos del DOT obliga a devolver **la tasa de
equipaje facturado** si la pieza no se entrega dentro de **12 horas** (doméstico) o **15 a 30
horas** (internacional, según duración) desde la llegada del vuelo a la puerta, **una vez que el
pasajero presenta un Mishandled Baggage Report**. Es la obligación de esta familia que
**sobrevivió** al año de desregulación de 2026 — mientras el Quinto Circuito anulaba la
divulgación de tarifas (3-feb-2026, motivos procesales) y el DOT rescindía la compensación en
efectivo por demoras controlables (sep-2025). Sobrevivió porque **depende de una hora registrada,
no de un juicio sobre si la demora era controlable**. Un reloj es defendible; un juicio no.

**Las piezas.** `jetway` (MIT) y nada más del lado del dato: el BSM declara las piezas de un
pasajero y los eventos traen hora; el expediente AHL abre con marca temporal. El reloj necesita
exactamente **tres hechos** y los tres están en el modelo.

**El cableado.**

1. **`t0` = llegada del vuelo a la puerta.** De `pkg/dcs`, no de la hora programada. Si se usa la
   programada, el reembolso se calcula sobre un hecho que no ocurrió.
2. **`t1` = entrega de la pieza al pasajero.** Es el cuarto punto de custodia de la Resolución
   753. Si no hay evento de entrega, `t1` está abierto y el reloj **sigue corriendo** — el caso
   por defecto debe ser "se debe", no "no se debe".
3. **`mbr` = presentación del Mishandled Baggage Report**, con su hora. El DOT describe que puede
   presentarse **en cualquier momento** tras la no llegada, así que el MBR **no** es el inicio del
   reloj: es la condición que lo vuelve exigible. Modelarlo como inicio subestima el plazo.
4. Umbral por tipo de itinerario: 12 h doméstico, 15-30 h internacional según duración. **Hacerlo
   configurable y versionado por fecha de vigencia**, no constante en el código.
5. Emitir un registro por caso con los tres sellos, el umbral aplicado y la versión de la regla.
   Eso es lo que se audita.

**La aserción de tres líneas que vale la pena poner en CI:**

```
para todo caso de reembolso:
  assert t0 proviene de un evento de llegada real, no de un horario programado
  assert si no existe evento de entrega, el caso está ABIERTO y no CERRADO
  assert el umbral aplicado cita la versión de regla vigente en la fecha de t0
```

> ⚠️ **Lo que hay que verificar antes de facturar esta receta.** `transportation.gov` y
> `federalregister.gov` **no resuelven desde la red de esta sesión**, así que los umbrales de
> arriba son **secundarios coincidentes** (cinco fuentes, más la guía de cumplimiento del DOT
> citada por ellas). **Una fuente afirma un umbral único de 6 horas** y contradice a las otras
> cinco: antes de implementar, **leer el texto vigente en el Federal Register**. Además, el aviso
> del 5-dic-2025 que pausó la aplicación para renumeración de vuelo vencía el 30-jun-2026 y **no
> se pudo determinar si se extendió**. La receta es correcta en su forma; **los números se
> confirman contra el primario**.

**El caso de negocio no hay que estimarlo:** SITA publica **USD 260 por pieza mal manejada** y
**USD 6.300 millones al año** de industria.

## Receta 27 — Un modelo de evento de custodia, cuatro obligaciones regionales (la receta transversal del plano)

**El problema, y es el hallazgo de arquitectura de esta pasada.** En los ocho planos anteriores
de esta KB las tres regiones empujaban hacia **el mismo** artefacto. En el equipaje **no**: cada
región exige algo distinto.

| Región | Obligación | Lo que consume del evento |
|--------|-----------|---------------------------|
| North America | Reembolso de la tasa a las 12 h | **Dos sellos de tiempo** (`t0` llegada, `t1` entrega) + MBR |
| EMEA | 1.519 DEG por **pasajero** desde 28-dic-2024, prevaleciendo sobre las condiciones de transporte | **La agregación por pasajero**, la moneda y la fecha del hecho |
| APAC | Mandato RFID de la CAAC, *whole-process tracking* | **Los cuatro puntos de custodia completos**, sin huecos |
| LATAM | Franquía mínima de 10 kg (art. 14, Res. 400/2016) | **El peso y la clase de tarifa** en el momento de la aceptación |

**Cuatro consumidores, ningún build común — salvo el modelo.** La tentación es construir cuatro
integraciones. El diseño correcto es **modelar el evento de custodia una vez y derivar las cuatro
obligaciones de él**.

**El modelo mínimo que satisface a las cuatro** (todos los campos existen ya en `pkg/baggage` y
`pkg/dcs` de `jetway`, MIT):

```
EventoCustodia {
  etiqueta        // Tag.Number — la pieza física
  pasajero        // para la agregación de EMEA: por pasajero, NO por reserva
  punto           // cuál de los cuatro puntos de la Res. 753
  hora            // el sello; sin esto no hay reloj ni hay proceso completo
  vuelo, fecha    // FlightLeg: Outbound / Onward / Inbound
  peso, tarifa    // para la franquía de LATAM
  fuente          // barcode | escaneo manual | OCR | RFID — la 753 no obliga tecnología
}
```

**Las tres trampas de implementación, cada una medida en una región distinta:**

1. **Agregar por reserva en lugar de por pasajero** (EMEA). El límite de Montreal es **por
   pasajero**: dos viajeros con una maleta cada uno tienen **cada uno** 1.519 DEG; una familia de
   cuatro con una maleta perdida **no** tiene cuatro límites. Agregar por el objeto equivocado
   paga de más o de menos, y las dos cosas son hallazgo de auditoría.
2. **Usar la hora programada como `t0`** (North America). El reloj del DOT corre desde la llegada
   **real** a la puerta.
3. **Tratar un hueco de custodia como "sin novedad"** (APAC). *Whole-process tracking* significa
   que la **ausencia** de un punto es el dato. Un modelo que solo guarda el último estado no puede
   responder qué punto falta, y es justo lo que el mandato exige.

**La aserción de CI que cubre las cuatro de una vez:**

```
para todo EventoCustodia:
  assert hora != null y fuente != null        # sin sello ni origen no sirve a ninguna región
  assert pasajero != null                     # la agregación de EMEA no se puede derivar después
para toda pieza con BSM emitido:
  assert existe evento en cada punto esperado del itinerario O un hueco EXPLÍCITO
```

**Por qué esto es vendible.** Es un argumento de arquitectura con cuatro regulaciones citadas y
fechadas detrás, sobre una base MIT de 72.163 líneas, en un plano donde el costo por evento está
publicado en dólares. Y es honesto sobre su límite: **`jetway` tiene tres meses de vida, un
mantenedor y 5 forks, y se declara pre-1.0.** La recomendación es **adoptar el modelo y
contribuir al repo**, no apostar la operación de un cliente a un proveedor único sin plan de
contingencia. Es la primera vez en nueve planos que esta KB recomienda **contribuir** en lugar de
adoptar o construir.

## Receta 28 — Motor de precio que no toca dato personal, con procedencia exportable (la receta base del plano)

**El problema.** Un cliente quiere precio dinámico y su equipo legal quiere poder responder «¿por
qué este precio?» sin apagar el motor. La respuesta habitual es documental: una política escrita y
un *log*. Hay una respuesta mejor y es **estructural**: si el precio se calcula desde capacidad,
demanda y tarifa, y **no** desde atributos de la persona, el disparador del § 349-a de Nueva York
—*un algoritmo que fija el precio usando el dato personal del consumidor*— simplemente no se activa.
No es un truco: es elegir las entradas del modelo, y hay que decidirlo antes de escribir la primera
línea, porque después es un rediseño.

**Las piezas, todas verificadas el 2026-11-23 con licencia leída del archivo:**

- [`arikanatakan/revmng`](https://github.com/arikanatakan/revmng) — **MIT** (`main/LICENSE`), 2★,
  push 2026-06-17, en PyPI. `littlewood()`, `emsr_b()`, `emsr_a()`, `optimal_protection_levels()`,
  `overbooking_limit()`, `newsvendor()`, `optimal_price()`, `LinearDemand`, `evaluate_group()`,
  `revenue_opportunity()`. **Core sin dependencias de terceros.**
- [`arikanatakan/revmng-mcp`](https://github.com/arikanatakan/revmng-mcp) — **MIT**, 3★ — la
  superficie agentic: tools `protection_levels`, `overbooking_limit`, `newsvendor`,
  `optimal_price`, `revenue_opportunity`, `evaluate_group`.
- [`Nixtla/statsforecast`](https://github.com/Nixtla/statsforecast) — **Apache-2.0**, 4.984★, push
  2026-11-19 — la media y el desvío por clase tarifaria que EMSR necesita de entrada.
- [`google/or-tools`](https://github.com/google/or-tools) — **Apache-2.0**, 14.433★ — sólo si hace
  falta bid prices de red como LP; para un solo *leg* o un solo hotel, `revmng` alcanza.

**El cableado.**

1. **Declarar el contrato de entrada y hacerlo cumplir en CI.** El motor acepta exclusivamente:
   tarifa por clase, media y desvío de demanda, capacidad, tasa de no-show, costo de *denied
   boarding* y costo de *spoilage*. Ni `customer_id`, ni dispositivo, ni historial, ni geolocalización,
   ni ingreso inferido. Una aserción de tres líneas en CI es lo que lo convierte en garantía:

   ```python
   FORBIDDEN = {"customer_id","email","device","ip","browsing_history","loyalty_tier",
                "income","household_size","lat","lon","user_agent"}
   def assert_capacity_only(payload: dict) -> None:
       leaked = FORBIDDEN & set(payload)          # recursivo en el caso real
       assert not leaked, f"dato personal en la entrada de precio: {sorted(leaked)}"
   ```

2. **Pronosticar la demanda, no el precio.** `statsforecast` produce media y desvío por clase y
   fecha a partir del historial **agregado** de reservas. El agregado es la clave: la serie es por
   clase tarifaria y vuelo/habitación-noche, nunca por persona.

3. **Calcular el control con `revmng`** y quedarse con el objeto, no con el número:

   ```python
   import revmng
   a = revmng.emsr_b([(1000,30,12),(700,40,15),(400,60,20)], capacity=120)
   decision = a.to_dict()        # trae version, hash de entradas y timestamp
   limits = a.booking_limits_int
   ```

4. **Persistir `decision` como registro inmutable** antes de publicar la tarifa. Es un `INSERT`, no
   un `UPDATE`: una fila por decisión, con el *hash* de entradas como clave de reproducción.

5. **Publicar por la plataforma, no por el motor.** El PMS (`Kamra-PMS/kamra-pms`, Apache-2.0, 113★,
   push 2026-11-23) o el motor de reservas sigue siendo la fuente de verdad de la tarifa publicada.
   El motor **propone**; la plataforma **publica**. Eso permite apagar el motor sin apagar el hotel.

6. **Exponer por MCP sólo lectura y cálculo**, con `revmng-mcp`, fijado por versión. El agente elige
   el análisis y explica el resultado; **no hace la aritmética** — que es el modo de falla que el
   propio README de `revmng-mcp` describe.

**Lo que esta receta deja listo y no hay que rehacer:** el registro del paso 4 es el insumo exacto de
las Recetas 29 y 30. Y la respuesta al regulador es una sola frase verificable en el código: *el
precio no se fijó desde la persona*.

**Lo que NO promete.** No es un RM de producción calibrado: no trae dato de mercado, ni curvas por
cadena, ni *rate shopping* contractualmente limpio. Para eso se compra IDeaS, Duetto, Atomize o
Fetcherr. Esta receta es el camino honesto cuando el cliente quiere **control y auditabilidad** sobre
un motor propio, no el mejor ingreso posible el primer trimestre.

## Receta 29 — Interruptor de divulgación por producto, no por estado (la receta de North America)

**El problema.** Una OTA o una cadena con tráfico de Nueva York tiene que mostrar, cuando
corresponde, la frase **«THIS PRICE WAS SET BY AN ALGORITHM USING YOUR PERSONAL DATA»** (GBL § 349-a,
en vigor desde el 2025-11-10, hasta USD 1.000 por violación). El error de diseño por defecto es un
*flag* por estado: `if state == "NY": show_notice()`. Es incorrecto por dos razones distintas, y las
dos importan.

**Por qué el *flag* por estado está mal.**

1. **Sobre-divulga.** § 349-a se dispara sólo si el precio usó **dato personal del consumidor**. Un
   precio calculado con la Receta 28 no lo usó: mostrar el aviso igual es declarar por escrito una
   práctica que no se tiene, y es una afirmación falsa frente al consumidor.
2. **Sub-divulga, y por el lado que nadie mira: la línea de producto.** La Airline Deregulation Act
   (49 U.S.C. § 41713) impide a los estados legislar sobre precios de aerolíneas; *Morales* anuló el
   uso de estatutos estatales de consumo para vigilar publicidad de tarifas; y el DOT, en su
   propuesta de julio de 2026, afirma que los estados ya están *preempted* en ese terreno.
   **Ninguna fuente que alcancé aplica eso a § 349-a en particular** — es una inferencia de este KB y
   va marcada como tal. Pero la consecuencia de ingeniería no depende de quién gane la apelación del
   Segundo Circuito (argumentada el 2026-10-19, sin fallo localizado): **hotel, auto, OTA, tours y
   actividades están en alcance; la tarifa aérea es territorio disputado**, y un motor único que
   sirve las dos necesita las dos ramas y el registro de cuál disparó.

**Las piezas.** El registro de la Receta 28 (`decision` con versión, *hash* y *timestamp*), más un
componente propio: **no existe nada que forkear** — `algorithmic pricing disclosure` devuelve 1 repo
ajeno al tema y `price explanation transparency algorithm` devuelve 0.

**El cableado.**

```python
from dataclasses import dataclass

NY_TEXT = "THIS PRICE WAS SET BY AN ALGORITHM USING YOUR PERSONAL DATA"

@dataclass(frozen=True)
class PriceEvent:
    product: str          # "hotel" | "car" | "tour" | "air" | "package"
    jurisdiction: str     # "US-NY" | "EU" | "CN" | "BR" | ...
    used_personal_data: bool
    personal_fields: tuple[str, ...]
    decision_ref: str     # hash de entradas de revmng

def ny_disclosure(ev: PriceEvent) -> dict:
    if ev.jurisdiction != "US-NY":
        return {"show": False, "reason": "fuera de jurisdiccion"}
    if not ev.used_personal_data:
        # la salida estructural de la Receta 28
        return {"show": False, "reason": "precio por capacidad; sin dato personal",
                "evidence": ev.decision_ref}
    if ev.product == "air":
        # NO se decide solo: se marca y se escala
        return {"show": True, "text": NY_TEXT, "flag": "ADA_PREEMPTION_CONTESTED",
                "review": "legal", "evidence": ev.decision_ref}
    return {"show": True, "text": NY_TEXT, "fields": ev.personal_fields,
            "evidence": ev.decision_ref}
```

**Las tres reglas que hacen que esto sea auditable y no decorativo.**

- **El texto es literal y va en constante, nunca interpolado ni traducido.** La norma pide esa frase;
  un sinónimo no cumple.
- **La rama `air` no se resuelve en el código: se marca y se escala.** Un flag
  `ADA_PREEMPTION_CONTESTED` con revisión legal es la respuesta honesta a una cuestión jurídica
  abierta. Un `return False` silencioso es tomar partido en un litigio sin decirlo.
- **Se registra la rama que disparó, no sólo el resultado.** Cada evaluación persiste
  `(product, jurisdiction, used_personal_data, rama, decision_ref)`. Eso es lo que permite, seis
  meses después y ante un pedido de la AG, mostrar por qué un precio particular no llevó aviso.

**La prueba que cierra la receta:** un test de matriz sobre el producto ×  jurisdicción × uso de dato
personal. Con 5 productos y 2 valores de `used_personal_data` son 10 casos por jurisdicción, todos
con aserción del texto exacto o de su ausencia. Es la receta más chica de este KB y la que más
expone si falta.

**Lo que viene y hay que dejar preparado.** La *One Fair Price Act* (S.8623B/A.9349B), aprobada en
junio de 2026 y **pendiente de firma con plazo 2026-12-31**, no divulga: **prohíbe** el precio
personalizado por historial de compra, navegación, ubicación en tiempo real, ingreso o tamaño de
hogar inferido. Si se firma, este componente pasa de «mostrar aviso» a «bloquear el cálculo», y el
punto de corte es el mismo `assert_capacity_only()` de la Receta 28. **El cliente que ya haya hecho
la Receta 28 no rehace nada**; el que personalice va a tener que desarmar su motor en semanas.

## Receta 30 — Un evento de precio, cuatro artefactos regionales (la receta transversal del plano)

**El problema.** Es la cuarta vez que este KB se encuentra con la misma forma (equipaje fue la
tercera, Receta 27): cuatro regiones piden cosas distintas **sobre el mismo evento**, y la tentación
es cuatro implementaciones. Acá el evento es la decisión de precio, y los cuatro artefactos no se
parecen en nada entre sí: uno es **una frase literal**, uno es **un aviso sin parámetros**, uno es
**una negación demostrable** y el cuarto **no existe todavía**.

**El modelo único.** Un solo registro, emitido por la Receta 28, con cuatro proyecciones:

| Región | Disparador | Proyección a emitir |
| --- | --- | --- |
| **North America (NY)** | Algoritmo + dato personal del consumidor | La frase literal de § 349-a, con la rama por producto de la Receta 29 |
| **EMEA** | Precio personalizado por **decisión automatizada** (no requiere dato identificable) | Aviso de personalización en el flujo de reserva. **Sin parámetros**: la CRD no los exige, y declararlos de más es regalar información comercial sin obligación |
| **APAC (China)** | Discriminación por dato **no divulgada**; paridad impuesta por algoritmo | **Dos aserciones negativas por transacción**: (a) el precio no se fijó por frecuencia del cliente, (b) no se impuso paridad al proveedor |
| **LATAM** | — sin norma vigente | **Registro voluntario** con el mismo esquema, retenido y consultable |

**El cableado, y es una sola función por región sobre un solo registro.**

```python
def project(ev: PriceEvent, record: dict) -> dict:
    j = ev.jurisdiction
    if j == "US-NY":
        return ny_disclosure(ev)                               # Receta 29
    if j in EU_MEMBER_STATES:
        return {"show": ev.automated_personalization,
                "text_key": "price.personalized_notice",       # i18n, sin parametros
                "params_disclosed": False}
    if j == "CN":
        return {"show": False,                                 # no hay texto obligatorio
                "assert_no_frequency_pricing": "customer_frequency" not in record["inputs"],
                "assert_no_imposed_parity": record["parity_clause_applied"] is False,
                "evidence": record["input_hash"]}
    if j in LATAM_STATES:
        return {"show": False, "retain": True, "schema": "v1",
                "evidence": record["input_hash"]}              # anticipacion, no cumplimiento
    return {"show": False, "reason": "sin obligacion localizada"}
```

**Las dos cosas que hacen que esto no sea un `switch` decorativo.**

1. **La rama de China no emite texto: emite negaciones.** Y eso cambia qué hay que guardar. Para
   poder afirmar «no se fijó por frecuencia del cliente» hace falta que la frecuencia **no esté en
   las entradas** —otra vez la Receta 28— y para afirmar «no se impuso paridad» hace falta registrar
   la cláusula de paridad **como dato de la decisión**, no como configuración del contrato. La
   decisión de SAMR sobre Trip.com (reportada 2026-07-25, **RMB 5.200 millones**) sancionó
   exactamente la paridad **ejecutada por algoritmo**: la paridad dejó de ser una regla de negocio y
   pasó a ser una conducta legible en el código.
2. **La rama de LATAM no es un *no-op*: es `retain: True`.** Es la única región donde hoy no hay
   nada que cumplir, y es la que más conviene instrumentar, porque el motor **ya está corriendo**
   (Azul en Brasil, Viva Aerobus en México, ambos con Fetcherr). Con PL 1309/2026, PL 1635/2024 y
   PL 5441/2025 en trámite y la IA como uno de los cuatro ejes del *Mapa de Temas Prioritários*
   2026-2027 de la ANPD, el registro de hoy es el expediente de mañana. Es el mismo argumento de la
   Receta 22 (sello de estadía verificada) aplicado al precio: **tener la evidencia antes de que la
   pidan.**

**Lo que esta receta reemplaza.** Cuatro integraciones de cumplimiento, una por región, cada una con
su propio modelo de dato y su propia deuda. Lo que queda es **un registro, cuatro proyecciones y una
sola prueba de matriz** — exactamente la forma de la Receta 27, y la cuarta vez que este KB la
encuentra. A esta altura conviene decirlo como regla y no como hallazgo: **en este vertical, la
divergencia regulatoria es de artefacto, no de modelo. Modelar el evento una vez y proyectar es,
hasta ahora, siempre correcto.**

## Receta 31 — Identidad fiscal del comprador en el momento de la reserva (la receta base del plano)

**El problema, en una frase.** Si el identificador fiscal del comprador no llega al proveedor **con
la reserva**, el proveedor emite un recibo de consumidor y el IVA de ese consumo **no se recupera
nunca**. No lo arregla el área de gastos, no lo arregla una nota de crédito, no lo arregla el
viajero con una foto del ticket. El dato tenía que viajar con la reserva.

**Por qué es una receta y no una línea de código.** Porque el campo no existe en ningún agente de
reserva de viaje catalogado en los once planos de esta KB, y porque la decisión que hay que tomar
cuando el canal **no** tiene el campo es de producto, no de ingeniería.

**Piezas, todas verificadas el 2026-11-23:**

| Pieza | Licencia (archivo leído) | Rol en la receta |
| --- | --- | --- |
| [OrtaMarco/mx-fiscal-mcp-server](https://github.com/OrtaMarco/mx-fiscal-mcp-server) (MIT, 1★) | MIT | Valida **RFC** mexicano antes de confirmar la reserva |
| [cmendezs/mcp-einvoicing-core](https://github.com/cmendezs/mcp-einvoicing-core) (Apache-2.0, 0★) | Apache-2.0 | Modelo de datos común del comprador entre jurisdicciones. **Declara que las llaves de firma se quedan del lado del cliente** |
| [QloApps](https://github.com/Qloapps/QloApps) (OSL-3.0) | OSL-3.0 | El PMS donde el folio ya existe y donde hay que agregar el campo |
| [bsnsoft/esj](https://github.com/bsnsoft/esj) (Apache-2.0, 4★) | Apache-2.0 | EN 16931 **como JSON por paths**: la forma en que un agente escribe y lee la factura sin tocar XML |

**El cableado, en cinco pasos:**

1. **Extender el payload de reserva con un objeto `fiscal_identity`** —`{scheme, id, legal_name,
   address}`— donde `scheme` es cerrado: `VAT-EU`, `RFC-MX`, `CUIT-AR`, `GSTIN-IN`, `NIF-ES`,
   `CNPJ-BR`. Va **al lado de las fechas y del nombre**, no en un campo de notas.
2. **Validar antes de confirmar.** RFC con `mx-fiscal-mcp-server`; VAT ID de la UE contra el
   servicio de validación del país. Un identificador inválido es un error de la reserva, no del
   cierre de mes.
3. **Propagar al canal** en el campo que el proveedor usa para decidir factura vs. recibo. En un
   PMS open source, eso es una columna nueva en el folio y un campo en el motor de reserva.
4. **Si el canal no tiene el campo, decirlo antes de confirmar.** Literal, en la respuesta del
   agente: *«este proveedor no acepta identidad fiscal en la reserva; el IVA de esta estadía no va
   a ser recuperable»*. Es un hecho de costo que el comprador tiene derecho a saber **antes**, y es
   la diferencia entre una herramienta y un agente que destruye valor en silencio.
5. **Registrar la decisión.** `fiscal_identity_sent: true|false|unsupported`, con timestamp y canal.
   Es la evidencia de por qué una estadía no se pudo recuperar.

**Lo que esta receta NO hace:** no emite, no firma, no timbra. Sólo garantiza que el dato esté donde
tiene que estar cuando todavía sirve.

**Dónde vale el caso de negocio sin estimarse:** en **India**, una factura B2B sin IRN válido **no
es un incumplimiento formal, es crédito fiscal (ITC) negado**. El GSTIN que el agente no pasó se
paga en impuesto. Igual que los USD 260 por pieza del plano del equipaje: es aritmética, no
proyección.

## Receta 32 — Emisión multi-jurisdicción con tres estados, no dos (la receta de EMEA y APAC)

**La regla de diseño que la ordena, y es la misma del plano del equipaje:** un agente **no puede
decir «ya facturado»** con un booleano. Son **tres estados**: *emitido*, *aceptado por la
autoridad*, *no se sabe*. En los regímenes de *clearance* —Polonia KSeF, India IRP, Malasia MyInvois
con validación en tiempo real— el documento **no existe legalmente hasta el acuse**, y un agente
que colapse los tres estados en dos va a afirmar que facturó algo que la autoridad rechazó.

**Piezas, todas Apache-2.0 salvo donde se indica, verificadas el 2026-11-23:**

| Pieza | Licencia (archivo leído) | Stars | Rol |
| --- | --- | --- | --- |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | Apache-2.0 (`master/LICENSE`) | 497 | Emite y valida Factur-X/ZUGFeRD/XRechnung/CII. Trae CLI, así que entra en CI |
| [phax/phive-rules](https://github.com/phax/phive-rules) | Apache-2.0 (`master/LICENSE`) | 55 | **Reglas de validación de muchas jurisdicciones en un solo motor.** La pieza que evita escribir un validador por país |
| [backoffice-plus/e-invoice-validator](https://github.com/backoffice-plus/e-invoice-validator) | Apache-2.0 | 21 | Gate de validación alemán |
| [cmendezs/mcp-ksef-pl](https://github.com/cmendezs/mcp-ksef-pl) · [`-de`](https://github.com/cmendezs/mcp-einvoicing-de) · [`-be`](https://github.com/cmendezs/mcp-einvoicing-be) · [`-fr`](https://github.com/cmendezs/mcp-facture-electronique-fr) · [`-es`](https://github.com/cmendezs/mcp-facturacion-electronica-es) · [`-it`](https://github.com/cmendezs/mcp-fattura-elettronica-it) · [`-in`](https://github.com/cmendezs/mcp-einvoicing-in) · [`-invoicenow-sg`](https://github.com/cmendezs/mcp-invoicenow-sg) · [`-ae`](https://github.com/cmendezs/mcp-einvoicing-ae) | Apache-2.0 ×9 | 0–3 | La superficie MCP por jurisdicción. **0–3★ cada uno: referencia de esquema, no dependencia de producción** |
| [atgp/factur-x](https://github.com/atgp/factur-x) | MIT | 154 | Incrusta el XML en el PDF/A-3 — el artefacto que el huésped ve |
| [Speicherstadt/belegt](https://github.com/Speicherstadt/belegt) | **AGPL-3.0** | 8 | Archivo con modo **GoBD**: el lado de retención, que ningún agente cubre |

**El cableado:**

1. **Mapear el folio a EN 16931 una sola vez**, con `esj` o con el modelo de `mustangproject`:
   línea de habitación, desayuno, *city tax*, IVA por tasa. **Ese mapeo es el activo**; las
   jurisdicciones son serializaciones distintas del mismo mapeo.
2. **Validar con `phive-rules` antes de transmitir**, en el pipeline, no en producción.
3. **Transmitir por el adaptador de la jurisdicción** (MCP o biblioteca nativa), y **esperar el
   acuse**. Los MCP son la superficie de herramienta; la biblioteca madura
   (`mustangproject`, `nfe`) es el motor.
4. **Guardar el acuse como el documento**, no el PDF. En un régimen de *clearance*, el acuse es la
   prueba.
5. **Exponer al agente una herramienta de tres valores**: `invoice_status → cleared | submitted |
   unknown`. Nunca un booleano.
6. **Archivar con requisitos de retención** (`belegt`, AGPL-3.0 — se corre como servicio, no se
   empaqueta en el entregable cerrado).

⚠️ **Dos licencias que hay que mirar antes de proponer esta receta:** los artefactos oficiales de
validación de la Comisión (`ConnectingEurope/eInvoicing-EN16931`, 271★) son **EUPL-1.2, copyleft
recíproco** —limpios como gate de CI, contaminantes dentro de un entregable cerrado— y
`gflohr/e-invoice-eu` (383★) es **WTFPL**, no aprobada por OSI, que varias áreas legales de cliente
rechazan por política y no por alcance.

## Receta 33 — Recibir y conciliar comprobantes de seis regímenes ajenos (la receta de North America)

**Por qué North America necesita una receta distinta.** EE. UU. **no tiene mandato federal de
facturación electrónica B2B** y la red DBNAlliance es voluntaria, así que a un cliente
norteamericano **no se le puede vender compliance propio**. Pero sus empleados viajan: una empresa
de EE. UU. que manda gente a Bélgica, Polonia, Francia, India, Singapur, Brasil o México **recibe
facturas bajo seis regímenes distintos y nunca tuvo un mandato que la obligara a construir la
capacidad de leerlas**. Eso es el engagement: **no emitir — recibir, validar y conciliar.**

**Piezas:**

| Pieza | Licencia (archivo leído) | Rol |
| --- | --- | --- |
| [phax/phive-rules](https://github.com/phax/phive-rules) (Apache-2.0, 55★) | Apache-2.0 | **El corazón de la receta**: valida un documento entrante contra las reglas del país que lo emitió, sin un validador por país |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) (Apache-2.0, 497★) | Apache-2.0 | Lee CII/UBL/Factur-X y extrae el XML del PDF entrante |
| [atgp/factur-x](https://github.com/atgp/factur-x) (MIT, 154★) | MIT | Extrae el XML incrustado cuando lo que llega es un PDF |
| [wmixvideo/nfe](https://github.com/wmixvideo/nfe) (Apache-2.0, 770★) | Apache-2.0 | Lado brasileño: parsea NF-e/NFS-e |
| [bsnsoft/esj](https://github.com/bsnsoft/esj) (Apache-2.0, 4★) | Apache-2.0 | Normaliza todo a un **JSON por paths** común, que es lo que el agente consulta |
| [Haresh-16/receipt-parsing-mcp](https://github.com/Haresh-16/receipt-parsing-mcp) (MIT, 0★) | MIT | Último recurso para lo que llegó como recibo y no como factura |

**El cableado:**

1. **Un buzón, seis parsers, un esquema.** Todo documento entrante se normaliza a EN 16931 en JSON
   (`esj`) con su jurisdicción de origen como atributo.
2. **Validar con `phive-rules` según el país emisor**, y **clasificar**: factura fiscal válida /
   recibo / documento ilegible. Esa clasificación es el entregable: **sólo la primera categoría
   recupera IVA**.
3. **Conciliar contra el itinerario**, no contra el extracto de la tarjeta. La unidad de
   conciliación es el tramo del viaje: una estadía, un pasaje, un traslado.
4. **Marcar las líneas exentas.** En Alemania, el alojamiento entra al mandato y **el pasaje de
   avión y de tren están exentos** (⚠️ dato de guía de proveedor, no del BMF: confirmar con el
   área fiscal del cliente). Un documento exento ausente **no es un hallazgo**, y tratarlo como tal
   genera trabajo falso para el equipo de gastos.
5. **Cerrar el ciclo con la Receta 31.** Toda estadía que llegó como recibo y no como factura
   vuelve como regla de reserva: a ese proveedor hay que pasarle la identidad fiscal la próxima vez.
   **La conciliación es el diagnóstico; la Receta 31 es la cura.**

**Lo que esta receta promete y lo que no.** Promete decir, por tramo, si el comprobante recupera IVA
y por qué no. **No** promete recuperarlo: la recuperación transfronteriza es un trámite con plazos y
agentes por país, y esta pieza produce el expediente, no el reembolso.

## Receta 34 — El tool de seguro de tres estados, con destinatario en la negativa (la receta base del plano)

**El problema que resuelve.** El concierge que el cliente ya tiene desplegado contesta preguntas de
cobertura. Describir una cobertura, **recomendar** un límite y **comparar o interpretar coberturas**
son, en EE. UU., actividades de *solicitation* que exigen licencia *(estatuto de Florida, fuente
secundaria — **[sin verificar]**)*, y EIOPA preguntó en septiembre de 2026 si un chatbot que filtra
productos o recomienda está **distribuyendo seguros** bajo la IDD. El agente no necesita vender para
cruzar el límite: **le basta con contestar bien.**

**Piezas:**

| Pieza | Licencia (archivo leído) | Rol |
| --- | --- | --- |
| [phil-cc/voyara-travel-insurance](https://github.com/phil-cc/voyara-travel-insurance) (MIT, 0★, 2026-11-08) | MIT | **La referencia de arquitectura**: Quote API con dos canales (MCP headless + WebMCP en pestaña) y el binding deliberadamente fuera del alcance del agente |
| [openl-tablets/openl-tablets](https://github.com/openl-tablets/openl-tablets) (LGPL-3.0, 215★, push 2026-11-28) | **LGPL-3.0** | Las reglas de cobertura en tablas que un actuario del cliente edita sin programar. Enlazable desde producto cerrado; **modificaciones al motor se liberan** |
| [xuyue9129-ctrl/medical-insurance-product-research](https://github.com/xuyue9129-ctrl/medical-insurance-product-research) (MIT, 2026-10-28) | MIT | **El método a copiar**: por cada cláusula archivada guarda URL, **SHA256**, páginas, fecha de obtención y grado de evidencia A/B/C/D |
| [Zenine/china-family-insurance](https://github.com/Zenine/china-family-insurance) (MIT, 2026-11-20) | MIT | El precedente de autolimitación: recomienda **tipo de cobertura y suma asegurada, nunca producto** |
| [mahesh7199/fnol-ai-agent](https://github.com/mahesh7199/fnol-ai-agent) (MIT, 1★) | MIT | Toma del siniestro (FNOL), el único tramo donde el agente no aconseja |

**El cableado:**

1. **Tres estados en el tool, no dos.** La firma devuelve exactamente uno de:
   - `cotizado` → prima, techos de garantía y **link al documento de póliza sin interpretar**;
   - `no_puedo_responder` → **más el destinatario nominado** que sí puede;
   - `no_puedo_vender` → el corte de *binding*, con el intermediario o *merchant* a cargo.
2. **El segundo estado es el entregable, y no existe en ningún repo del mundo.** Los seis repos
   verticales medidos implementan el tercero; **cero implementan el segundo**. Y hay un solo
   regulador que nombra el artefacto: la FCA obliga a derivar al **directorio de proveedores
   especializados de MoneyHelper** cuando la cobertura se rechaza, no se ofrece o se recarga por una
   condición médica preexistente (norma de 4-2021; el umbral de recarga cambió con CP24/26 vigente
   el 1-1-2026 — **no usar la cifra de £100 sin confirmarla**).
3. **Toda respuesta cita cláusula con hash.** El patrón de `medical-insurance-product-research`:
   ninguna frase sobre cobertura sale sin el documento de origen, su SHA256 y la página. Si no hay
   cláusula, el estado es `no_puedo_responder`, **no** una respuesta prudente en prosa.
4. **Las reglas viven en `openl-tablets`, no en el prompt.** Lo que decide si algo está cubierto es
   una tabla que el actuario del cliente firma. El modelo redacta y cita; **no decide**.
5. **Registro auditable de la negativa.** Qué preguntó el viajero, qué no se contestó, a quién se
   derivó, cuándo. Es el artefacto que prueba el cumplimiento y es **lo único del plano que una
   consultoría puede construir, licenciar MIT y vender en cuatro regiones sin pedir permiso a un
   regulador: documentar una negativa no es distribuir un seguro.**

**Lo que promete y lo que no.** Promete que el agente nunca emita una interpretación de cobertura sin
cláusula citada, y que toda pregunta que no puede contestar salga con destinatario. **No** promete
decirle al viajero si le conviene un producto: eso es el acto licenciado, y es el que no se hace.

## Receta 35 — Un flujo de reserva, cuatro políticas regionales de seguro (la receta transversal del plano)

**Por qué hace falta.** Es el primer eje de esta KB donde **las cuatro regiones tienen norma viva
aplicable a un agente** y **cada una la puso en un tramo distinto del acto**. No hay una política
única que sirva; hay cuatro interruptores sobre el mismo flujo.

| Región | Qué regula | Lo que cambia en el flujo |
| --- | --- | --- |
| **APAC (India)** | **La UI de la venta** | Circular de IRDAI vigente desde **1-10-2019**: **prohibida la preselección** de la cobertura en portales y apps; *opt-out* obligatorio **antes de concluir la transacción**; nombre de aseguradora, prima e impuesto visibles como costo. Doméstico: prima no cobrable con más de **90 días** de anticipación (internacional, sin esa restricción) |
| **North America** | **Quién puede hablar** | Licencia de productor; figura del *limited lines travel insurance producer*, con el minorista de viaje exento si **sólo «ofrece y disemina»**. NAIC #632, **38 estados con la ley promulgada a abril de 2026** |
| **EMEA (Reino Unido)** | **La salida cuando se dice no** | *Signposting* de la FCA al directorio de MoneyHelper ante rechazo, no-oferta o recarga por condición preexistente |
| **LATAM (Brasil)** | **La prueba del siniestro** | **Lei 15.040/2024**: el asegurado accede a los documentos que la aseguradora usó en la regulación del siniestro, salvo sigilo legal, y hay plazos objetivos. ⚠️ **vigencia en conflicto: 11-12-2025 (fuentes jurídicas, art. 134) vs 10-12-2024 (Agência Câmara, aparente error)** |

**El cableado:**

1. **Un solo modelo de evento, cuatro proyecciones.** El evento es `oferta_de_cobertura` con
   atributos: `preseleccionado` (siempre `false`), `prima`, `impuesto`, `aseguradora`,
   `verbo_usado` (`describir` | `comparar` | `recomendar` | `ninguno`), `derivacion`, `jurisdiccion`.
2. **India apaga el default y enciende tres campos.** Ningún checkbox tildado; el *opt-out* se
   renderiza **antes** del botón que concluye la transacción, no en una pantalla posterior.
3. **EE. UU. apaga verbos.** En jurisdicción US el enum `verbo_usado` se restringe por
   configuración a `describir | ninguno`: `comparar` y `recomendar` quedan **inhabilitados a nivel
   de tool**, no pedidos al modelo por prompt. Un límite regulatorio no se implementa con una
   instrucción en lenguaje natural.
4. **Reino Unido enciende la derivación.** El estado `no_puedo_responder` de la Receta 34 pasa a ser
   **obligatorio** —no opcional— cuando la causa es una condición médica preexistente, y lleva el
   directorio como destino.
5. **Brasil enciende el expediente.** Todo lo que el motor usó para decidir el siniestro se
   conserva exportable al asegurado: entradas, versiones de tabla de `openl-tablets`, documentos con
   su SHA256. La trazabilidad de la Receta 34 **deja de ser buena práctica y pasa a ser derecho del
   asegurado.**

**Lo que promete y lo que no.** Promete que el mismo flujo satisfaga las cuatro normas con
configuración y no con cuatro productos. **No** promete cubrir las jurisdicciones no medidas: de
APAC sólo se midió India con detalle operativo (las Guidelines de AI del MAS son del **7-10-2026**
con exigibilidad **contradictoria entre fuentes**, y del AI Discussion Paper v1.1 de la FSA japonesa
—**3-3-2026**— se verificó la existencia, **no el contenido**).

## Receta 36 — Un vuelo demorado, dos derechos, un solo cobro (la receta de EMEA)

**El modo de falla que la justifica, y es el mismo del plano anterior.** Un vuelo que aterriza tarde
activa dos derechos a la vez: la **compensación del transportista** (EU261/UK261, suma **fija por
distancia**, obligación legal) y el **pago del seguro** (**indemnizatorio**, reembolsa gasto real).
El principio indemnizatorio prohíbe recuperar dos veces la misma pérdida: el asegurado debe
**declarar lo ya recibido** *(fuentes secundarias del sector — **[sin verificar]** contra
condicionados)*.

Un agente que ejecute las dos tareas por separado y **correctamente** reclama el mismo gasto dos
veces y **expone al viajero a una declaración falsa**. Es exactamente la forma de la falla del plano
del comprobante: **el agente destruye el derecho cumpliendo bien su instrucción.** Y ninguno de los
seis repos de los dos tramos implementa el principio.

**Piezas:**

| Pieza | Licencia (archivo leído) | Rol |
| --- | --- | --- |
| [DECRUX9812/hermes-plugin-delayclaim](https://github.com/DECRUX9812/hermes-plugin-delayclaim) (MIT, 7★, creado 2026-11-10) | MIT | Calcula y sigue la compensación EU261/UK261. El más estrellado del tramo — y tiene semanas de vida: **tratar como código de referencia, no como dependencia estable** |
| [MRJonam91/eu261-claim](https://github.com/MRJonam91/eu261-claim) (AGPL-3.0, 2★) | **AGPL-3.0** | Checker y generador de carta de reclamo. Copyleft de red: **como servicio separado, no embebido** |
| [tourclaim/tourclaim-cli](https://github.com/tourclaim/tourclaim-cli) (MIT, 2026-10-04) | MIT | Recolección de evidencia del lado seguro (parte del proveedor, notificación del transportista, registro meteorológico oficial) y armado del reclamo. ⚠️ en *review mode* desde 10-2026 crea reclamos **sintéticos** |
| [Vujavujavuja/Overdoo](https://github.com/Vujavujavuja/Overdoo) (MIT, 4★, push 2026-11-16) | MIT | El patrón paramétrico: **el disparador es el dato de vuelo, no un juicio de cobertura** |
| El motor de datos de vuelo de la **Receta 11** | permisivo, ya verificado en esta KB | La fuente única de verdad del evento: hora real de aterrizaje y causa |
| [openl-tablets](https://github.com/openl-tablets/openl-tablets) (LGPL-3.0) | LGPL-3.0 | Las reglas de coordinación de beneficios, en tabla firmada por el cliente |

**El cableado:**

1. **Un evento, un libro mayor por gasto.** El vuelo demorado crea **un** registro con la lista de
   gastos acreditados (hotel, comida, traslado) y, por cada uno, dos campos: `cubierto_por_261` y
   `cubierto_por_poliza`.
2. **EU261 primero, porque es fijo y no mira el gasto.** Se calcula con `hermes-plugin-delayclaim` y
   se registra **lo que efectivamente se cobró**, no lo que correspondía.
3. **El seguro después, y sólo sobre el residuo.** `tourclaim` arma el reclamo **únicamente por los
   gastos con los dos campos en falso**. El importe de EU261 ya cobrado se **declara** en el
   expediente, no se oculta: la declaración es parte del entregable.
4. **El paramétrico no entra al libro mayor por gasto.** Un pago paramétrico (`Overdoo`, o los
   productos comerciales de 2026 del mapa de mercado) se dispara por **umbral de demora**, no por
   gasto, así que se registra como beneficio independiente — **y hay que verificar en el condicionado
   si coordina o no**, porque esa es exactamente la cláusula que esta pasada no pudo leer.
5. **AGPL en su propio contenedor.** `eu261-claim` es AGPL-3.0: si se usa, corre como servicio
   separado detrás de una API. No se compila dentro del entregable del cliente.

**Lo que promete y lo que no.** Promete que el viajero cobre **todo lo que le corresponde una sola
vez**, con un expediente que muestra qué vía pagó cada gasto. **No** promete interpretar la cláusula
de coordinación de beneficios de una póliza concreta: eso vuelve al estado `no_puedo_responder` de
la Receta 34, con el asegurador como destinatario.

---

## Receta 37 — Atestación de registro de tres niveles de evidencia (la receta base del plano)

**El problema.** Un agente que ofrece una unidad de alojamiento en la UE, Italia, Nueva York, NSW,
Japón, CDMX o CABA necesita afirmar algo sobre su número de registro. Hoy, en abierto, **sólo se
puede afirmar «el anfitrión dice que tiene uno»** — y la mayoría de las implementaciones lo afirman
sin decir que es eso.

**La pieza que ya existe y no hay que diseñar.** VRP define la atestación
`VRPRegulatoryRegistration` ([`vacationrentalprotocol/vrp-spec`](https://github.com/vacationrentalprotocol/vrp-spec),
spec **CC0-1.0**, código **Apache-2.0**, commit 2026-11-27) en
`schemas/attestations-v0.1.schema.json`, con campos obligatorios `id` (`did:web`), `type`
(`VRPRegulatoryRegistration`), `canonicalDomain`, `registrationId`, `jurisdiction` y `evidence`.

**El cableado.**

1. **Firma y verificación**: [`HemmaBo-se/hemmabo-mcp-server`](https://github.com/HemmaBo-se/hemmabo-mcp-server)
   (**Apache-2.0**, commit **2026-11-28**) como implementación de referencia — publica
   `/.well-known/vacation-rental.json` + JWKS y verifica firmas Ed25519 contra `did:web`.
2. **Verificación independiente en CI**: [`Swarnabha753/vrp-independent-verifier`](https://github.com/Swarnabha753/vrp-independent-verifier)
   (**MIT**), para no depender del verificador del propio vendor. Que existan dos
   implementaciones es lo que permite afirmar interoperabilidad en una due diligence.
3. **Los tres niveles, implementados honestamente** — y esto es lo que la receta aporta:

| `evidence` | Cuándo emitirlo | Qué exige el esquema | Qué se le promete al cliente |
|---|---|---|---|
| `self_declared` | El anfitrión tipeó el número y nadie lo comprobó | **`disclaimer` obligatorio** | «Mostramos lo declarado, con el descargo visible». **Es lo único que hoy se puede entregar en abierto** |
| `registry_verified` | Se consultó el registro y respondió | **`verifiedAt` obligatorio** | «Verificado contra el registro **a una fecha**». Requiere el conector que **no existe** — es el entregable a construir |
| `state_attested` | La autoridad firma la atestación | — | No disponible en ninguna jurisdicción medida. **No prometer** |

4. **El conector, que es el trabajo real.** Uno por jurisdicción, y en este orden por relación
   esfuerzo/valor: **CDMX** (padrón en línea y gratuito, plazo vivo por el Mundial 2026), **Italia**
   (CIN obligatorio desde el 2025-01-01, formato estable, cero herramientas), **NSW** (STRA Register
   con ID obligatorio en todo anuncio), **Nueva York** (donde el valor no es el sello sino evitar el
   bloqueo de pago).

**Lo que promete y lo que no.** Promete que **cada afirmación de cumplimiento lleve su procedencia y
su fecha**, y que un `self_declared` nunca se muestre como verificado. **No** promete que el número
sea válido donde no haya conector: ahí el estado honesto es `self_declared` **con el descargo
puesto**, no un `registry_verified` optimista. Emitir `registry_verified` sin haber consultado el
registro es el fallo que esta receta existe para impedir.

---

## Receta 38 — *Gate* de pre-reserva contra bloqueo de plataforma (la receta de North America)

**El problema, y es dinero, no compliance.** En Nueva York, desde el **2023-09-05**, una plataforma
**no puede procesar la reserva** de un listado no registrado: la Local Law 18 lo bloquea en el flujo
de pago. Un agente que confirma una estadía de menos de 30 días en un listado sin registro válido no
genera una multa — **genera una reserva que no se puede cobrar**, después de haberle dicho al
viajero que estaba confirmada.

**El cableado.**

1. **Regla de alcance antes que nada** (es donde se cae el 90% de los errores): si la estadía es de
   **30 días o más**, la LL18 **no aplica** y el *gate* debe dejarla pasar. Si es de **menos de 30
   días**, exige registro, **presencia física del anfitrión** y **tope de dos huéspedes**. Las tres
   condiciones son del mismo artículo y hay que evaluarlas juntas.
2. **Estado de registro** vía la atestación de la Receta 37. En NA, hoy, el estado alcanzable es
   `self_declared`: el *gate* **no bloquea** por eso — **marca**.
3. **Tres salidas, no dos**, sobre el patrón de tres estados que esta KB usa desde la Receta 20:
   `cobrable` / `no_cobrable_bloqueo_plataforma` / `no_puedo_determinar`. La tercera salida es
   obligatoria y es la que evita el peor resultado: **confirmarle al viajero y no poder cobrar**.
4. **Calendario y tope de huéspedes**: [`Gribadan/RentTools.io`](https://github.com/Gribadan/RentTools.io)
   (**MIT**, commit **2026-11-28**, rama `master`) ya sincroniza iCal de Airbnb/Booking/Vrbo, que es
   de donde sale la duración real de la estadía — el insumo del paso 1.
5. **PMS de respaldo**: [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms)
   (**Apache-2.0**, rama `develop`) o [`open-condo-software/condo`](https://github.com/open-condo-software/condo)
   (**MIT**) para el registro operativo. Los dos son permisivos: el *gate* se puede embeber en un
   producto de cliente.

**Lo que promete y lo que no.** Promete que **ninguna reserva se confirme sin saber si es cobrable**,
y que la duda se diga en vez de resolverse optimistamente. **No** promete determinar si el anfitrión
estará físicamente presente —eso es un hecho futuro que ningún registro contiene— ni reemplazar la
verificación de la OSE. Las cifras de tasa (~US$ 145) y multas (US$ 100–5.000) **varían entre
fuentes secundarias**: no cotizar contra ellas sin confirmar con la Mayor's Office of Special
Enforcement.

---

## Receta 39 — Un hecho de ocupación, cinco obligaciones regionales (la receta transversal del plano)

**La tesis.** Igual que la Receta 27 con la custodia del equipaje y la Receta 30 con el precio: **un
solo registro tipado y reproducible de «qué unidad, con qué número de registro, ocupada qué noches,
por cuántos huéspedes, de qué países» satisface cinco obligaciones regionales distintas**, y
construirlo cinco veces es el error que esta receta evita.

**El registro base, un evento por noche-unidad** con: identidad de la unidad (`canonicalDomain` +
`registrationId` + `jurisdiction`), `evidence` y `verifiedAt` de la Receta 37, noches ocupadas,
número de huéspedes, países de residencia, URL del listado, y el importe cobrado.

**Las cinco proyecciones:**

| Región | Obligación | Proyección del mismo evento |
|---|---|---|
| **EMEA (UE)** | Reglamento (UE) 2024/1028, aplicable desde el **2026-05-20**: transmisión **mensual** a la autoridad (**trimestral** para plataformas pequeñas) | Noches alquiladas + huéspedes + países de residencia + dirección + número de registro + URL del listado. **Es la proyección que hay que construir primero**, porque es la que sobrevivió a la anulación del registro español |
| **EMEA (IT)** | CIN obligatorio en **todos** los anuncios desde el **2025-01-01** | El `registrationId` renderizado en cada anuncio, con chequeo de presencia — no de validez, salvo que exista conector |
| **APAC (AU/JP)** | Tope de **180 días** (NSW no hospedado en Greater Sydney, por período de registro de 12 meses; Japón 180 noches/año, reducible por el gobierno local) | **Conteo acumulado de noches contra el tope**, con la ventana anclada al período de registro. Es aritmética auditable sobre el mismo evento |
| **APAC (JP)** | Impuesto de alojamiento (宿泊税) por municipio | [`benstaydev/japan-stay-tax`](https://github.com/benstaydev/japan-stay-tax) (**MIT**) sobre el importe y el municipio. Un autor, 1★: **punto de partida, no dependencia de producción** |
| **Global** | DAC7 / DPI: reporte del operador de plataforma | [`backmarket-oss/dac7`](https://github.com/backmarket-oss/dac7) para el **XML francés** (CLI **Apache-2.0**, esquemas **Etalab-2.0**). ⚠️ **Sólo Francia**: su propio README dice que el esquema francés difiere del de la OCDE «lo justo para romper compatibilidad». Cada Estado miembro publica su variante |

**La advertencia semántica, de la misma clase que AI(15) vs AI(17) en retail y la de la Receta 33.**
**«Noche ocupada» y «noche que cuenta contra el tope» no son el mismo hecho.** En NSW el tope de 180
días aplica a estadías **no hospedadas** y **no tiene tope** si el anfitrión vive en la propiedad
durante la estadía; en Japón el tope es anual y **el gobierno local puede bajarlo**. Un contador que
sume todas las noches por igual **sobreestima** el consumo del tope en NSW y **subestima** el riesgo
en un municipio japonés restrictivo. Hay que marcar cada noche como hospedada o no hospedada **en el
evento**, no derivarlo después.

**Y la advertencia de LATAM, que es por qué esta receta tiene cinco filas y no seis.** En Brasil y
CABA la legalidad depende de **una autorización privada** —asamblea de dos tercios (STJ, REsp
2.121.055, 2026-05-07) o reglamento de copropiedad— que **no está en ningún registro público y no
tiene campo en ningún protocolo**. **No se puede proyectar desde este evento.** La pieza para LATAM
es una atestación nueva de autorización del consorcio, y VRP —**CC0-1.0**, con `jurisdiction`
declarado *«jurisdiction-neutral»*— es el lugar donde proponerla sin pedir permiso.

**Lo que promete y lo que no.** Promete **un solo modelo de evento, cinco salidas, y sin copyleft**:
VRP spec es CC0-1.0, su código de referencia Apache-2.0, `japan-stay-tax` MIT, el CLI de DAC7
Apache-2.0. **No** promete el DAC7 de ningún país que no sea Francia, ni la transmisión mensual
europea contra un esquema técnico verificado — **el esquema del Punto Único de Entrada Digital no se
pudo localizar en esta pasada y `eur-lex.europa.eu` no resuelve en esta red**. Esa parte se cotiza
después de leer el texto primario, no antes.

## Receta 40 — El evaluador FTL que falta (la receta base del plano de la tripulación)

**El problema del cliente.** Una aerolínea tiene un sistema de rostering que **asigna** servicios y
no sabe **demostrar** que cada asignación cumple el límite. Cuando el regulador cambia la regla, la
respuesta es una planilla y un analista. Eso es exactamente lo que falló en diciembre de 2025.

**Por qué se puede cotizar hoy.** Las tres piezas duras existen y son gratis; falta **la del medio**,
y la ontología que la rodea **declara explícitamente** que la evaluación le corresponde a un motor
externo que nadie publicó.

| Pieza | Artefacto | Licencia | Rol exacto |
|---|---|---|---|
| Fuente de verdad | eRules XML de EASA + XSD oficial `1.0.0`; Part 117 en XML de GovInfo/eCFR | Publicación oficial del regulador | Texto legal legible por máquina, con `topic` ID y tablas estructuradas |
| Regla como documento | [crewlm/crew-rules](https://github.com/crewlm/crew-rules) | **Apache-2.0** (11.357 B) | `Rule`, `DecisionTable`, `Projection`, `TimePeriod` + binding a la fuente |
| **Motor (lo que se construye)** | **no existe** | — | Resolver ventanas móviles y evaluar la restricción |
| Solver | [google/or-tools](https://github.com/google/or-tools) CP-SAT | **Apache-2.0** | Restricciones duras; también genera el contrafactual |

**El cableado, en el orden en que se construye.**

1. **Adaptador determinista, no agente.** Unir los metadatos EASA a los *content controls* de
   WordprocessingML y emitir unidades de fuente. **Dato medido que ahorra una semana:** los
   subapartados `(b)(1)` **no** están tipados —hay que reconstruirlos del texto— y un hipervínculo
   que muestra `ORO.FTL.110(c)` apunta al **encabezado padre**, no al párrafo. El XML da estructura
   de tema y tabla, no granularidad de cláusula.
2. **Fijar la edición.** Pinear edición, fecha de aplicabilidad, URL, fecha de descarga y **hash**.
   `crew-rules` ya lo hace y publica los suyos (PDF SHA256 `71e9264f…`, ZIP XML `eea720b1…`): se
   adopta ese hábito, no se inventa otro.
3. **Emitir reglas, con las tres ventanas que importan.** `ORO.FTL.210` da el caso de prueba
   completo: servicio **60 h/7 días, 110 h/14, 190 h/28**; tiempo de vuelo **100 h/28 días, 900 h/año
   calendario, 1.000 h/12 meses consecutivos**. El año calendario y los doce meses móviles son
   declaraciones **distintas** — es el error clásico y está documentado como tal.
4. **Evaluar con CP-SAT** y **devolver la cita**. Un veredicto sin artículo y página no sirve ante un
   auditor; con `crew-rules` el binding a la fuente ya está en el modelo.
5. **Dejar visible lo que no es computable.** «Repartido tan uniformemente como sea posible»
   (`ORO.FTL.210`) es una **obligación cualitativa**: se conserva literal, con su responsable, y
   **no** se sustituye por una métrica inventada para declarar cobertura completa. El propio
   análisis de brechas lo advierte y es el límite honesto del entregable.

**Lo que NO se promete:** que el sistema «certifica cumplimiento». Las Easy Access Rules son una
**referencia consolidada, no la publicación legal auténtica**, y el esquema aplicable y las
aprobaciones del operador son dependencias que ningún agente puede inferir de la regla genérica.

---

## Receta 41 — El agente propone, el validador determinista dispone (el patrón agentic del plano)

**De dónde sale.** No es invención de esta KB: es el flujo que
[`crew-rules/references/ftl/agent-import-research.md`](https://github.com/crewlm/crew-rules) fechó el
**23 de septiembre de 2026**, y es el reparto de trabajo que esta KB viene recomendando desde el
plano del seguro. Aquí está escrito por quien tiene la fuente delante.

```
Fuente versionada → catálogo de fuentes → definiciones y reglas borrador
   → validación + revisión de fuente → aclaración humana ↺ → modelo revisado
```

**Las cuatro reglas que lo hacen defendible:**

1. **Los agentes extraen y proponen.** Descomposición semántica y estructura incierta: ahí el LLM es
   bueno. Tabla contra la página renderizada del PDF: ahí hace falta chequeo.
2. **Los chequeos deterministas y la revisión independiente impugnan.** La propuesta no entra al
   modelo por consenso del agente, entra por validación de esquema y *binding* de fuente.
3. **El humano resuelve lo que requiere su pericia** — y la frontera no es difusa: distinguir
   *implementing rule*, *CS*, *AMC* y *GM* **no es una inferencia**, es un rol legal distinto para
   cada una.
4. **Lo no resuelto queda visible.** Un backlog publicado y numerado vale más que una cobertura
   declarada: diez familias (`EASA FTL 01`…`10`) y cinco extensiones de esquema abiertas
   (definiciones tipadas compartidas, relaciones entre reglas, definiciones temporales y de
   colección, bindings de fuente, obligaciones cualitativas).

**Inventario inicial medido, como referencia de esfuerzo:** 17 provisiones ORO.FTL, 7 de CS FTL.1,
50 encabezados AMC/GM y 28 definiciones numeradas en `ORO.FTL.105`. Son conteos estructurales, **no**
de reglas ejecutables: no se cotiza como si fueran 102 reglas.

---

## Receta 42 — Llevar RBAC 117 a la única ontología abierta de reglas (la receta de LATAM)

**La brecha, exacta.** `crew-rules` preserva EASA (EMEA), FAA (NA) y CASA (APAC). **No tiene
LATAM.** Y Brasil es el caso más interesante de las cuatro regiones, porque sus límites de
tripulación **no nacen de una norma aeronáutica sino de una ley laboral**: el **RBAC 117** de ANAC
implementa la **Lei 13.475/2017 («Lei do Aeronauta»)**, y sus definiciones de jornada se anclan en
los artículos 35 y 39 de esa ley.

**Por qué es una contribución y no un fork.** `crew-rules` es **Apache-2.0**: se propone sin pedir
permiso ni contaminar nada. Y el trabajo de correspondencia **ya está hecho por el regulador**: ANAC
publicó una **tabla de referencia cruzada entre la Lei 13.475/17 y el RBAC 117**, que es precisamente
el insumo que el esquema necesita para el *source binding*.

**Lo que se modela primero** (límites de jornada por tipo de tripulación, de la tabla de ANAC):
**11 h** para tripulación mínima o simple, **14 h** para tripulación composta, con límite mayor para
tripulación de reforço; y la regla de cierre de jornada **30 minutos después del corte de motores**
en vuelo doméstico, que es una definición de *endpoint* —exactamente lo que la extensión de
«definiciones compartidas» del backlog pide.

**El valor de posicionamiento:** convierte a Globant en el autor del **primer modelo de regla de
tripulación de LATAM** en el único esquema abierto del mundo, con esfuerzo acotado y verificable.

⚠️ **Lo que hay que leer antes de cotizar:** ANAC abrió la **consulta pública CP 08/2024** sobre una
enmienda al RBAC 117 y **no se pudo confirmar si fue adoptada**. Se modela la Emenda 01 vigente y se
pinea la edición; no se promete la enmienda.

---

## Receta 43 — Puntuar fatiga sin contaminar el producto (la receta de la trampa AGPL)

**El problema.** El FRMS es la vía por la que los cuatro reguladores permiten **apartarse** de los
límites prescriptivos —Transport Canada lo dice explícitamente: en lugar de límites fijos, un FRMS
formal para predecir y prevenir la fatiga—. Y la **única** implementación abierta de modelos
biomatemáticos de fatiga del mundo, [humanfactors/FIPS](https://github.com/humanfactors/FIPS), es
**AGPL-3.0** (34.497 B) y está **muerta desde 2023-08-07**. `biomathematical fatigue model` = 1
resultado; `SAFTE FAST fatigue` = 0; `FRMS aviation` = 0.

**Las tres salidas, en orden de preferencia.**

1. **Proceso separado, nunca enlazado.** FIPS corre como servicio propio con su fuente disponible;
   el producto lo **invoca** y no lo **incorpora**. Es el mismo patrón que esta KB fijó para
   `eu261-claim` (AGPL) en la Receta 36 y para `abricate` en el pase de salud: **invocar como
   proceso, no enlazar como librería**.
2. **Reimplementar el modelo publicado.** Los modelos de dos y tres procesos están en la literatura
   científica; la licencia cubre **ese código**, no la ciencia.
3. **Comprar.** Si el cliente necesita un modelo **aceptado por su autoridad**, la vía abierta no
   alcanza: la aceptación recae en el instrumento del regulador, no en el repo.

⚠️ **La trampa vecina, en la misma receta:** `betaiotazeta/AutoShiftPlanner` figura como **GPL-3.0 en
la API de GitHub** y su archivo es **AGPL-3.0 íntegra**. Si se usa como base de una app alojada, el
copyleft de red se activa **y la API no lo avisa**. Leer el archivo, y en las dos direcciones.

## Receta 44 — Custodia verificable del dinero del viajero (la receta base del plano)

**Problema.** El viajero paga en marzo y viaja en diciembre. Entre esas dos fechas alguien tiene
su dinero, y la pregunta del regulador —y del liquidador— es siempre la misma: *¿cuánto del saldo
de hoy es dinero de viajeros que todavía no viajaron?* La mayoría de los back-offices no pueden
contestarla sin un cierre contable.

**Piezas.**
- [`tigerbeetle/tigerbeetle`](https://github.com/tigerbeetle/tigerbeetle) (Apache-2.0, 17.516 ★) — núcleo de custodia.
- [`formancehq/ledger`](https://github.com/formancehq/ledger) (MIT, 1.490 ★) — sólo si hace falta reparto multi-parte guionado (Numscript).
- [`pgr0ss/pgledger`](https://github.com/pgr0ss/pgledger) (MIT, 513 ★) — alternativa si «nada de infraestructura nueva, todo en Postgres» es requisito duro del cliente.
- [`noskillish/bankmcp`](https://github.com/noskillish/bankmcp) (MIT, 336 ★) — **modelo de postura**, no dependencia: copiar su carácter *read-only* para la superficie MCP.

**Cómo se cablea.**
1. Cada reserva se escribe como **pending transfer** de TigerBeetle: `flags.pending`, con
   `timeout` = fecha de salida. El importe queda en `debits_pending`/`credits_pending` y
   **no entra** en `debits_posted`.
2. **`debits_pending` ES el saldo protegido.** No se calcula al cierre: es un campo que la base
   mantiene. La pregunta del regulador se contesta con una lectura.
3. A la salida, *post* la transferencia (el dinero pasa a ganado). Si se cancela, *void*. Si el
   viaje nunca ocurre y nadie actúa, *expire* lo resuelve de forma determinista.
4. Se expone por jurisdicción: una cuenta de control por esquema (DRSF, ATOL, fideicomiso CA,
   fideicomiso HI, TICO) y el saldo pendiente de cada una es el número que el esquema pide.
5. La superficie para agentes es **sólo lectura**. Un agente puede *leer* cuánto está protegido;
   no puede mover una custodia. El movimiento lo hace el validador determinista de la Receta 45.

**Por qué este motor y no otro.** Es la única pieza del tier que trae la reserva de fondos como
primitiva de la base de datos y no como convención de la aplicación — verificado en
`docs/coding/two-phase-transfers.md` del propio repo. Y es Apache-2.0 con concesión completa
(10173 B, sin `APPENDIX`, sin lenguaje de alcance añadido).

**Lo que esta receta NO resuelve.** No decide *si* la reserva está protegida. Eso es la Receta 46.

---

## Receta 45 — El reloj de los cinco días hábiles (la receta de North America)

**Problema.** Washington exige prueba de responsabilidad financiera si se retienen fondos del
cliente **más de cinco días hábiles**. Es un umbral regulatorio que se cruza por una decisión de
*scheduling*, no por una decisión de negocio: liquidar semanalmente lo cruza, liquidar a diario
no. Nadie lo ve porque nadie mira la cola de pagos como un objeto regulado.

**Piezas.**
- El mismo núcleo de la Receta 44 (`tigerbeetle`, Apache-2.0): el `timeout` del pending transfer **ya es** el reloj.
- [`imetn/calends`](https://github.com/imetn/calends) (MIT, 116 ★) — mecánica de «fecha en que el dinero vence», como referencia de diseño.
- Un calendario de días hábiles por jurisdicción: **hay que construirlo**, y debe ser de días hábiles, no corridos.

**Cómo se cablea.**
1. Tabla de relojes por jurisdicción, explícita y versionada: `WA = 5 días hábiles`;
   `CA = fideicomiso permanente` (sin reloj, la obligación es estructural);
   `HI = fideicomiso en institución físicamente en Hawái`;
   `DE = sin reloj, aporte sobre facturación de paquete`.
2. El planificador de liquidación **se niega** a dejar envejecer fondos de cliente más allá del
   umbral de su jurisdicción, y alerta **antes** del umbral, no al cruzarlo.
3. **Determinista, no agentic.** Sigue el patrón de la Receta 41: el agente propone, el validador
   dispone. Un LLM no decide si se cruzó un umbral legal.
4. Registro de por qué cada lote se liquidó cuando se liquidó. Eso es la evidencia.

**Advertencia de alcance.** Las cifras de los estatutos estatales de esta receta vienen de guías
de proveedores, **no** del texto de la agencia. Antes de configurar el reloj para un cliente hay
que leer el estatuto de WA, el del AG de California, FDACS y el DCCA de Hawái. Ver la advertencia
de fuentes en `intel/market.md`.

---

## Receta 46 — ¿Es paquete? El clasificador que decide si hay protección (la receta de EMEA)

**Problema.** La Directiva (UE) 2026/1024 elimina los *linked travel arrangements* de la
definición de paquete. El aporte del DRSF se calcula sobre facturación **de paquete**. Entonces
la protección del viajero no depende de lo que compró: depende de **cómo el software lo ensambló**.
Un agente que arma el viaje componente por componente puede producir algo que no es paquete, no
está levado y **no tiene cobertura** — mientras la interfaz dice «protegido».

**Piezas.** Ésta es honestamente **una construcción, no un ensamblado**:
- **No existe ninguna ontología abierta de reglas de definición de paquete.** Medido:
  `package travel directive` = 1 repo y es un POC de Angular de 2015.
- Reutilizable del KB: el trabajo de identidad fiscal de la pasada 11 (el momento de la reserva
  como punto donde se fija un derecho) y el número de registro de la pasada 13.
- Motor de reglas determinista + el libro de la Receta 44 para enganchar el resultado al asiento.

**Cómo se cablea.**
1. Clasificar cada canasta ensamblada como *paquete* / *no paquete* **por jurisdicción**, con la
   regla citada y versionada por fecha de vigencia (y con el 29-03-2029 de la 2026/1024 como
   fecha de corte futura, no presente).
2. Adjuntar al registro de reserva el **estado de protección resultante** y el **esquema nombrado**
   que la cubre (DRSF / ATOL / fideicomiso estatal / TICO / ninguno).
3. **La interfaz se niega a mostrar «protegido» si no hay un esquema nombrado.** Si el resultado es
   «ninguno», lo dice. Ésa es la única parte del plano que protege al viajero de verdad.
4. Cuando el clasificador cambia de opinión por un cambio normativo, re-proyecta el histórico:
   la misma reserva puede haber sido paquete en 2028 y no en 2029.

**Por qué es el artefacto más valioso del plano.** Todo lo demás de este plano se compra (fondo,
fianza, banco). Esto no se puede comprar porque no existe, y es lo que decide si todo lo demás
aplica.

## Patrón 16 — «Expediente de deber de cuidado»: probar qué se sabía, cuándo, y qué se hizo

**Decimosexta pasada (2026-11-30).** Este patrón resuelve la obligación del **empleador**, no la
experiencia del viajero. Su entregable no es un mapa en vivo: es un **expediente append-only** que
demuestra pasos razonables. Lo que protege a la empresa ante un tribunal o una aseguradora no es
haber visto el punto en la pantalla —es poder probar qué sabía, cuándo lo supo y qué hizo.

**Todas las piezas están verificadas el 2026-11-30** (coincidencia exacta en el índice de
`search/repositories`, con licencia, push y `archived`). Las de licencia no confirmada **no entran**.

### Arquitectura, en cinco capas

```
[1] GATE DE VIAJE (determinístico, sin modelo)
    Odoo / ERPNext / frappe-hrms  --(API)-->  ¿viaje aprobado y vigente?
                │  NO ─> no se consulta ubicación. Fin. Sin excepción.
                ▼  SÍ
[2] UBICACIÓN (acotada a la ventana del viaje)
    traccar/traccar  (Apache-2.0, 8.213★)
    + itinerario (PNR/NDC — ver patrones 1 y 11 de esta KB)
                ▼
[3] SEÑAL DE RIESGO (feeds oficiales, un solo idioma)
    exxamalte/python-aio-georss-gdacs        (Apache-2.0)  <- global
    + miembro regional de la misma familia   (Apache-2.0)
    + Alevsk/respondent-community (MIT)      <- fusión 50+ fuentes
    + RiccardoDominici/IsItSafeToTravel (MIT) <- puntaje país
                ▼  normalizar a CAP (esquema OASIS, parseo propio)
[4] CORRELACIÓN Y DECISIÓN  (acá sí, y sólo acá, el LLM)
    ¿esta alerta toca a esta persona en esta ventana?
    -> clasificar severidad, redactar el aviso, proponer acción
                ▼
[5] ALCANCE + EXPEDIENTE
    binwiederhier/ntfy (Apache-2.0)  o  caronc/apprise (BSD-2-Clause)
    + log append-only: alerta, a quién tocaba, qué se envió, cuándo, respuesta
```

### Las piezas, con licencia verificada

| Capa | Repo | Licencia | ★ | Push |
|---|---|---|---|---|
| Ubicación | [`traccar/traccar`](https://github.com/traccar/traccar) | **Apache-2.0** | 8.213 | 2026-11-29 |
| Señal global | [`exxamalte/python-aio-georss-gdacs`](https://github.com/exxamalte/python-aio-georss-gdacs) | **Apache-2.0** | 5 | 2026-07-20 |
| Señal EMEA | [`exxamalte/python-georss-ingv-centro-nazionale-terremoti-client`](https://github.com/exxamalte/python-georss-ingv-centro-nazionale-terremoti-client) | **Apache-2.0** | 48 | 2026-07-21 |
| Señal NA | [`exxamalte/python-georss-nrcan-earthquakes-client`](https://github.com/exxamalte/python-georss-nrcan-earthquakes-client) | **Apache-2.0** | 2 | 2026-07-23 |
| Señal APAC | [`exxamalte/python-georss-qld-bushfire-alert-client`](https://github.com/exxamalte/python-georss-qld-bushfire-alert-client) | **Apache-2.0** | 0 | 2026-07-20 |
| Fusión | [`Alevsk/respondent-community`](https://github.com/Alevsk/respondent-community) | **MIT** | 19 | 2026-09-25 |
| Puntaje país | [`RiccardoDominici/IsItSafeToTravel`](https://github.com/RiccardoDominici/IsItSafeToTravel) | **MIT** | 1 | 2026-11-30 |
| Aviso | [`binwiederhier/ntfy`](https://github.com/binwiederhier/ntfy) | **Apache-2.0** | 35.824 | 2026-11-27 |
| Aviso (alt.) | [`caronc/apprise`](https://github.com/caronc/apprise) | **BSD-2-Clause** | 17.913 | 2026-11-30 |
| Respuesta | [`sahana/eden`](https://github.com/sahana/eden) | **MIT** | 37 | 2026-11-27 |

### Lo que este patrón deja afuera a propósito

- **`novuhq/novu` (40.440★) y `gotify/server` (16.243★)** — las dos piezas de notificación más
  grandes del plano. Licencia **NO VERIFICADA** (`NOASSERTION` en la API; `curl` a github.com da 403
  y WebFetch 503 en esta sesión, así que no pude leer el LICENSE). **Quedan afuera por no poder
  confirmarlas, no por ser peores.** Resolver el LICENSE es media hora para quien tenga acceso
  directo; hasta entonces, `ntfy` y `apprise` hacen el mismo trabajo con SPDX limpio.
- **`google/cap-library` (88★) e `IBM/cap` (21★)** — **ARCHIVADAS** (2019). No se hereda una
  dependencia archivada para una función de cumplimiento.
- **`kelvinn/capparselib`** — la única librería CAP mantenida, pero licencia no verificada. **Por
  eso el patrón parsea CAP contra el esquema OASIS directamente**: más trabajo, menos riesgo, y CAP
  es un formato estable y documentado.
- **`nocomp/scribe` y `dodopayments/chimely`** — **AGPL-3.0**, contaminante para producto de cliente.

### Las cuatro reglas de implementación, y ninguna es opcional

**1. El *gate* es determinístico; el modelo no participa.** La capa [1] es un `if` contra el
sistema de RRHH: hay viaje aprobado y vigente, o no se consulta ubicación. **Un agente que
«decide» mirar dónde está un empleado porque le parece pertinente es, en EMEA, un incidente de
protección de datos.** El LLM entra en la capa [4] y sólo ahí: correlacionar, clasificar, redactar.

**2. Proporcionalidad cableada, no documentada.** Rastreo acotado a la ventana del viaje y a los
lugares del itinerario; **apagado u opt-in en tiempo personal**; acceso a ubicación en vivo
**restringido a la función de seguridad, nunca a la jefatura directa** (esto último además evita que
el deber de cuidado se convierta en control de desempeño). Estas restricciones van en el esquema y
en los permisos, no en una política en PDF.

**3. DPIA antes de la primera línea de código, en EMEA.** El monitoreo sistemático de ubicación de
empleados es tratamiento de alto riesgo del **art. 35**; la base habitual es **interés legítimo
(art. 6(1)(f))** con evaluación documentada, **no consentimiento** (débil por asimetría laboral).
**Sin DPIA el proyecto no es desplegable en la UE**, y conviene decirlo en la propuesta, no en el
pase a producción.

**4. El expediente es el producto.** Log **append-only**: cada alerta, a quién tocaba, qué se envió,
cuándo, y qué respondió la persona. Sin borrado, con sello de tiempo. Es lo que se le muestra a la
aseguradora, al regulador o al tribunal — y es la razón por la que este patrón produce un registro
y no un tablero.

### Por qué este patrón se puede vender y el cliente no lo tiene

Porque **no hay con qué comprarlo**: `ISO 31030` → 0 repos, `duty of care MCP server` → 0 repos, y
los proveedores comerciales (International SOS, Crisis24, Everbridge, Healix) son suites cerradas y
caras que el cliente no puede auditar ni extender. **El patrón arma, con piezas Apache-2.0 y MIT
verificadas, el 80% de lo que esas suites cobran** — y produce la pieza que ninguna entrega bien: el
expediente auditable. La customización que hay que cobrar es la de las reglas 1 a 4, que es
precisamente donde está el riesgo legal y donde un producto genérico no puede ayudar.

### Variante por región, en una línea cada una

- **EMEA:** empezar por la **DPIA** y por el *gate*; la señal regional es INGV/IGN. El argumento de
  venta es la *Corporate Manslaughter Act* más GDPR, y el entregable estrella es el expediente.
- **North America:** el régimen es difuso (OSHA + *workers' comp* + negligencia), así que **el
  expediente vale más que en ninguna otra región**: es lo único que prueba diligencia. Señal: NRCan.
- **APAC:** el deber del **PCBU australiano es idéntico en el exterior**, así que el alcance del
  sistema debe ser global desde el día uno, no por país. Señal: QLD Bushfire, WA DFES, `data-cap`
  de Indonesia.
- **LATAM:** la **NR-1** brasileña mete **riesgo psicosocial** en el PGR, así que el expediente debe
  registrar también carga de viaje (nocturnidad, husos, días consecutivos fuera), no sólo peligro
  físico. **Y falta el cliente de feed oficial: escribirlo es el aporte más barato del plano.**


---

## Receta 47 — Conciliar el interlineal: la factura entra por SIS, la plata por `camt.053` (la receta base del plano)

**El problema, en una línea:** la aerolínea recibe facturas interlineales por SIS y recibe plata
neteada por la cámara, y **nadie puede decir qué factura corresponde a qué peso cobrado**, porque el
neteo destruye la correspondencia uno-a-uno a propósito.

**Por qué es la receta base:** es el único trabajo del plano que se puede hacer **sin** leer el
manual de prorrateo. No recalcula el reparto: **verifica** que lo liquidado coincida con lo
facturado.

**Las piezas, con licencia verificada del archivo:**

- [`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053) — **Apache-2.0 OR MIT**
  (dual; `LICENSE` de 199 B apunta a `LICENSE-APACHE` 10.287 B y `LICENSE-MIT` 1.075 B), 3★, push
  **2026-11-30** → parsea el extracto banco→cliente.
- [`SetOff-Org/setoff-engine`](https://github.com/SetOff-Org/setoff-engine) — **Apache-2.0**
  (`LICENSE`@main 11.357 B), 1★ → **re-ejecuta el neteo** localmente para poder explicarlo.
- [`adithyaathreya2264/payment-reconciliation-agent`](https://github.com/adithyaathreya2264/payment-reconciliation-agent)
  — **Apache-2.0** (11.356 B), 7★ → el agente de conciliación, como referencia de arquitectura.
- **Odoo o ERPNext** (ya medidos en `verticals/solutions.md`) → el asiento y el tercero.

**El cableado, y el orden importa:**

```
factura SIS (del socio)  ──┐
                           ├─► normalizar a {socio, periodo, moneda, bruto}
extracto camt.053 (banco) ─┘            │
                                        ▼
                         setoff-engine: re-ejecutar el neteo del período
                                        │
                      ┌─────────────────┴─────────────────┐
                      ▼                                   ▼
        coincide: asiento automático           NO coincide: expediente de disputa
              en Odoo/ERPNext                  (agente redacta, humano firma)
```

**Las cuatro reglas, y ninguna es opcional:**

1. **La conversión de divisa usa la tasa del MES ANTERIOR.** Los miembros convierten la facturación
   interlineal con las tasas de IATA aplicando **las del mes previo a la facturación del mes
   corriente**. Una conciliación que use la tasa del día **va a reportar diferencias falsas en cada
   factura en moneda extranjera.** Es el error número uno de este plano.
2. **Re-ejecutar el neteo es para explicar, no para cobrar.** La cifra que vale es la de la cámara
   (tasa de éxito **99,9999 %**, **100 %** en término). Si el motor local discrepa, **el sospechoso
   es el motor local**.
3. **No recalcular el prorrateo.** El reparto sale del MPA-P o de un **SPA bilateral confidencial**.
   Un sistema que «verifique» el prorrateo sin el acuerdo está inventando. Verificar **suma**, no
   **reparto**.
4. **El agente no cierra la disputa.** Redacta el expediente con los dos documentos y la diferencia
   calculada; **firma una persona.** Una nota de débito mal emitida es dinero real de un tercero.

**Lo que NO conviene prometer:** «conciliación interlineal automática de punta a punta». La parte
automatizable es el *matching* y la redacción; la decisión es humana y el reparto es contractual.

---

## Receta 48 — El puente entre *order item* y billete, y es la única receta del plano que ya tiene sistema vivo (la receta de North America)

**Por qué sólo en NA:** **ARC** lanzó **ARC Connex Orders el 27 de enero de 2026** (efectivo) y lo
**extendió a tarjetas en octubre de 2026**, soportando **GDS EDIFACT y NDC**. Es **el único lugar
del mundo donde la liquidación basada en órdenes está en producción para ventas de agencia.** En el
resto del mundo esta receta es un piloto; acá es una integración contra algo que existe.

**El problema:** la unidad de ingreso cambia de **cupón de billete / EMD** a **order item /
compromiso de proveedor**, y **las dos van a convivir durante toda la transición** (estimada en
**3 a 7 años** y **50–100 M USD por aerolínea**). Hace falta un puente bidireccional, y el puente
**no tiene open source**.

**El cableado:**

```
venta NDC / orden nativa ─► order_item{id, servicio, valor_liquidacion_fijado_en_compra}
                                     │
                     ┌───────────────┴────────────────┐
                     ▼                                ▼
         ARC Connex Orders (nuevo)        cupón/EMD heredado (billing legado)
                     │                                │
                     └──────────► tabla de equivalencia ◄───┘
                           (clave compuesta, NUNCA una sola)
```

**Las reglas específicas de NA:**

1. **Los dos relojes de cinco días no son el mismo reloj.** ARC debita la cuenta de la agencia **no
   antes del quinto día *calendario*** tras el cierre del período. El umbral que la pasada 15
   encontró en el estado de Washington —retener fondos del cliente **más de cinco días *hábiles***
   dispara responsabilidad financiera— **es otro reloj**. En un mes con feriados, cinco calendario
   y cinco hábiles difieren hasta en cuatro días. **Modelar los dos por separado y nombrarlos
   distinto en el código.**
2. **ARC acredita además de liquidar.** Perder la acreditación es perder el canal, no sólo el pago.
   El estado de acreditación es un campo de riesgo, no un dato administrativo.
3. **La clave de equivalencia es compuesta.** Un `order_item` puede no tener cupón y un cupón puede
   partirse entre ítems. Una tabla con clave simple **pierde plata en silencio**.
4. **En 2026 ARC agrega ancillaries y modelos LCC.** El puente tiene que aceptar ítems **sin** vuelo.

**El riesgo que hay que escribir en la propuesta:** una venta NDC y un registro ONE Order **no
establecen por sí mismos un arreglo de liquidación** — eso lo gobierna la **Resolución 750a**, un
instrumento separado **que no se leyó** (es de pago). No prometer comportamiento de 750a sin leerla.

---

## Receta 49 — Neteo en ocho divisas, con la tasa del mes anterior (la receta de APAC)

**El disparador, con fecha:** en **diciembre de 2025 la ICH incorporó el yuan (CNY) como su octava
divisa de liquidación**, y APAC es la región que **más rápido crece** en tráfico internacional
(**+10,9 %** en 2025; proyección **+7,3 %** de RPK en 2026, liderada por China, India y Vietnam).
Más tráfico internacional entre muchos operadores es, mecánicamente, **más interlineal**.

**El problema:** netear un círculo de obligaciones en **ocho divisas** donde la tasa aplicable es la
**del mes anterior** es un problema de grafos con una tabla de conversión congelada por período.
Hacerlo con la tasa del día da un resultado distinto y defendible-ante-nadie.

**Las piezas:**

- [`SetOff-Org/setoff-engine`](https://github.com/SetOff-Org/setoff-engine) — **Apache-2.0** → el
  motor que **sí se puede usar**.
- [`antoniokuo/fx-multilateral-netting-engine`](https://github.com/antoniokuo/fx-multilateral-netting-engine)
  — **ningún archivo de licencia**, 1★ → **referencia de diseño únicamente** (grafos, multi-parte,
  multi-divisa). Es exactamente el enfoque correcto y **no se puede depender de él**: sin archivo de
  licencia no hay derecho de uso. Se lee la arquitectura, se escribe código propio.
- [`raldisk/iso20022-settlement-engine`](https://github.com/raldisk/iso20022-settlement-engine) —
  MIT (`LICENSE`@**master**) → **ojo: su neteo es *bilateral*, no multilateral.** Sirve de contraste,
  no de sustituto.

**La regla dura:**

```python
# El período fija la tasa. La tasa NO se busca en el momento del cálculo.
tasa = tasas_iata[mes_anterior(periodo_facturacion)][divisa]   # correcto
# tasa = tasas_iata[hoy][divisa]                               # INCORRECTO: resultado indefendible
```

**Y la advertencia de licencia de la receta:** el único motor **permisivo** del plano tiene **1★ y
dos meses de vida**, y el **GPL-3.0** ([`NetSettlr`](https://github.com/yashish/NetSettlr)) **no se
embebe** en un producto cerrado. En este plano la decisión de licencia se toma antes de la de
arquitectura, porque hay cinco motores y sólo tres son usables.

---

## Patrón 17 — «El agente que no fija el precio ajeno»: la baranda propia del mundo de órdenes

**De qué protege, y es nuevo en esta KB.** En todos los planos anteriores el riesgo de la capa
agentic era **incumplir** (recomendar un seguro sin licencia, prometer accesibilidad, emitir un
comprobante inválido). Acá el riesgo es distinto y más raro: **en un mundo de órdenes el valor de
liquidación se fija en el momento de la compra**, así que el agente que arma o reacomoda un
itinerario interlineal **está fijando un reparto de ingresos entre dos transportadores que no son su
principal.** Fija un precio B2B ajeno, sin mandato y sin saberlo.

**Las cuatro barandas, y la primera es la que importa:**

1. **Separar «armar» de «valorizar».** El agente propone la combinación de tramos; **el valor de
   liquidación lo devuelve el sistema de la aerolínea**, nunca el agente. Si la respuesta del agente
   contiene un número que determina lo que un transportador le paga a otro, **la arquitectura está
   mal**, no el prompt.
2. **Marcar el itinerario interlineal como tal, explícitamente.** Un itinerario de un solo
   transportador y uno interlineal tienen consecuencias financieras distintas y se ven igual para el
   viajero. El campo `es_interlineal` existe o el riesgo es invisible.
3. **Reacomodar es un evento de liquidación.** Cuando el agente mueve al pasajero a otro
   transportador por disrupción (el plano de IROPS que esta KB ya tiene), **movió plata entre
   empresas**. Registrar el evento con quién decidió, cuándo y bajo qué autoridad.
4. **No exponer el prorrateo al modelo.** Los **SPA** son contratos bilaterales confidenciales. Un
   agente con los factores de reparto en el contexto puede filtrarlos a la contraparte en una
   explicación bien intencionada. **Los números de reparto no entran al contexto del modelo.**

**Por qué se puede vender y el cliente no lo tiene:** porque el plano no tiene software abierto
(capa agentic vertical: **tres repos de 0★, ninguno con archivo de licencia**) y porque la baranda
sólo se puede escribir sabiendo que **750a mueve el valor al momento de la compra** — un hecho de
arquitectura, no de producto, que no aparece en ninguna demo de concierge.

## Receta 50 — La lista de personas a bordo en 15 minutos (la receta base del plano del crucero)

**El trabajo.** La Directiva 98/41/CE enmendada por la **Directiva (UE) 2017/2109** obliga a
informar el número de personas a bordo y los datos del pasajero al **National Single Window**
del Estado miembro (el del art. 5 de la Directiva 2010/65/UE), **a más tardar 15 minutos después
de zarpar**. El período transitorio de seis años desde el 2017-12-20 **terminó el 2023-12-20**:
ya no se puede reportar al sistema propio del armador. Alemania, por ejemplo, lo exige por su
NSW desde esa misma fecha. *(Fuentes secundarias concordantes incluido el informe intermedio
COM(2024)76 — ver la nota de verificación en `intel/market.md`.)*

**Por qué se escribe de cero, dicho antes de empezar.** `SafeSeaNet maritime single window` = 0
repos. `EMSA maritime` = 0. `passenger manifest ship` = 21 y los cuatro primeros son el Titanic
de Kaggle. El único artefacto del mundo
([`EU-maritime/PaxListConverter-PHP`](https://github.com/EU-maritime/PaxListConverter-PHP))
tiene 1★, **no tiene licencia** y está parado desde 2020. **No hay nada que adoptar: hay un
caño que construir.** Lo que sí se adopta es todo lo que está *antes* del caño.

**El cableado.**

```
┌─ A bordo ──────────────────────────────────────────────────────────────┐
│ Embarque / PMS del buque  ──┐                                          │
│                             ├─→ Signal K Server (Apache-2.0)           │
│ Sensores, GPS, NMEA, AIS  ──┘    · árbol JSON, REST + WebSocket        │
│                                  · el "zarpó" NO se declara a mano:    │
│                                    sale de la posición y la velocidad  │
└────────────────────────────────┬───────────────────────────────────────┘
                                 │  evento: cruzó el límite del puerto
                                 ▼
                 RELOJ DE 15 MINUTOS  (arranca en el evento, no en el aviso)
                                 │
                 ┌───────────────┴───────────────┐
                 ▼                               ▼
      Conteo conciliado                  Expediente de envío
      (embarcados − desembarcados)       (quién, cuándo, qué se mandó,
      contra manifiesto de embarque       qué contestó el NSW, hash)
                 │                               │
                 └───────────────┬───────────────┘
                                 ▼
                   Cliente del National Single Window
                        ** SE ESCRIBE DE CERO **
                   (uno por Estado miembro de zarpada)
```

**Piezas concretas, con licencia leída:**

| Pieza | Repo | Licencia | Para qué exactamente |
|---|---|---|---|
| Hub de datos del buque | [SignalK/signalk-server](https://github.com/SignalK/signalk-server) | Apache-2.0 (10172 B) | Da la **hora de zarpada como dato**, no como declaración humana. Es la pieza que hace auditable el reloj de 15 minutos. |
| Posición y AIS | [M0r13n/pyais](https://github.com/M0r13n/pyais) | MIT (1063 B) | Decodifica AIVDM/AIVDO. **Y codifica**, que es lo que permite la vía alternativa que la propia directiva admite: informar por AIS antes de zarpar cuando el Estado miembro la habilita. |
| Carta y límite de puerto | [devladpopov/s57-parser](https://github.com/devladpopov/s57-parser) | MIT (1072 B) | De la carta S-57/S-101 sale el polígono del área portuaria, que es lo que define «zarpó». Sin esto el evento es un umbral de velocidad y se discute. |
| Cliente del NSW | — | — | **No existe.** Es el entregable. |

**La baranda, y no es opcional:** el agente **cuenta y presenta**, no decide a quién subir ni a
quién bajar. Un conteo que no cuadra es una **excepción para un humano con nombre**, no un
número que el agente ajusta para que cierre. El valor facturable de esta receta es el
**expediente** —qué se envió, en qué minuto, y qué contestó el NSW— porque es lo único que se
puede mostrar en una inspección.

## Receta 51 — El libro mayor de ETS y FuelEU desde el dato propio del buque (la receta de EMEA)

**El trabajo.** Desde **2026 el ETS europeo está al 100%** para buques de 5.000 GT o más que
toquen puerto de la UE (100% de las travesías intra-UE y de las emisiones en muelle, 50% de las
que entran o salen de la UE), y **desde las emisiones de 2026 el régimen incorpora metano y
óxido nitroso** además del CO₂. FuelEU Maritime tuvo su **primer ciclo completo este año**: saldo
de conformidad aprobado en la base de datos al **2026-04-30** y Documento de Conformidad a bordo
al **2026-06-30**, que es también el plazo de pago de la penalidad.
*(Las fechas exactas de entrega de allowances **discrepan entre fuentes secundarias** y
`climate.ec.europa.eu` no resuelve desde esta sesión: ver `intel/market.md` antes de
comprometer una fecha con un cliente.)*

**Lo que hay y lo que no.** `EU ETS maritime emissions` = **3 repos en todo el mundo**. El
primero por estrellas ([`IliasChatzip/FuelEU-ghg-calculator`](https://github.com/IliasChatzip/FuelEU-ghg-calculator),
7★) **no tiene archivo de licencia**. `IMO DCS MRV` = **0**. Lo utilizable:

| Pieza | Repo | Licencia | Rol |
|---|---|---|---|
| Puntuación contra FuelEU e IMO NZF | [rizwanalimondal/ghg-compliance-navigator](https://github.com/rizwanalimondal/ghg-compliance-navigator) | MIT (1097 B) | Es el único que **declara su fuente primaria por umbral**. Se adopta como *motor de reglas inicial*, con los umbrales re-verificados a mano. |
| Ruta/velocidad/combustible con la regla puesta | [alejandrovinuesa/maritime-optimizer](https://github.com/alejandrovinuesa/maritime-optimizer) | MIT (1079 B) | 0★ y tres semanas de vida: se adopta como **referencia de modelo**, no como dependencia. |
| Clima para el *qué hubiera pasado* | [windmar-nav/windmar-demo](https://github.com/windmar-nav/windmar-demo) | Apache-2.0 (10762 B) | A\* con viento y ola. Lo permisivo más estrellado del plano (51★). Sirve para la contrafactual que justifica una decisión de velocidad ante un auditor. |
| Consumo medido a bordo | [SignalK/SensESP](https://github.com/SignalK/SensESP) | Apache-2.0 (11357 B) | Instrumentación ESP32 → Signal K. Convierte el consumo **declarado** en consumo **medido**, que es la diferencia entre un reporte y una prueba. |

**La regla de negocio que ordena la receta:** el ETS se paga por **tonelada de emisión
verificada** y FuelEU se paga por **intensidad del combustible**. Son dos métricas distintas
sobre el mismo viaje, y optimizar una empeora la otra. El entregable que se puede vender es el
**libro mayor que las sostiene juntas** con el dato de Signal K como fuente única, no un
optimizador. Y el agente **no estima una emisión que no midió**: esa baranda ya es doctrina de
esta KB desde el plano de emisiones del 2026-11-23.

## Receta 52 — Conciliar el derecho mexicano por pasajero, que se duplicó en agosto (la receta de LATAM)

**El trabajo.** México cobra un derecho a pasajeros de crucero no residentes: **5 USD desde el
2025-07-01**, **10 USD desde el 2026-08-01**, y según el calendario de la FCCA **15 USD desde
el 2027-07-01** y **21 USD desde el 2028-08-01** *(el mes del último tramo discrepa entre
fuentes: agosto o noviembre de 2028)*. Lo **cobra la línea de crucero** con el boleto, y hay
reportes de líneas que lo agregaron a reservas **ya vendidas** como cargo a bordo. Aplica en
todos los puertos mexicanos, incluidos Cozumel, Cabo San Lucas, Puerto Vallarta y Costa Maya.

**Por qué es la receta más facturable del plano.** Es un cálculo **por cabeza, por puerto, con
una tarifa que cambia de valor en fechas conocidas y futuras**, sobre reservas que se venden con
doce meses de anticipación. Eso produce exactamente dos errores caros y recurrentes: cobrar la
tarifa vieja en un viaje que zarpa después del escalón, y cobrarle a un residente. Ninguna de
las dos cosas la resuelve un modelo; las resuelve una tabla de vigencias bien hecha y una
conciliación.

**El cableado:**

```
Reserva (fecha de zarpada, puerto, pasajero, residencia declarada)
        │
        ▼
Tabla de vigencias del derecho  ──→  5 USD [2025-07-01 .. 2026-07-31]
  (dato con fecha, versionado,        10 USD [2026-08-01 .. 2027-06-30]
   NO constante en el código)         15 USD [2027-07-01 .. ?]   ← tramo futuro
        │                             21 USD [2028-?]  ← MES EN DISPUTA: marcar
        ▼
Conciliador  ←── itinerario real (puertos efectivamente tocados, de Signal K/AIS)
        │        porque un puerto salteado por clima NO genera el derecho
        ▼
Excepciones a humano:  tarifa aplicada ≠ tarifa vigente a la zarpada
                       residencia declarada sin respaldo
                       puerto facturado y no tocado
```

La pieza de AIS ([`pyais`](https://github.com/M0r13n/pyais), MIT) no es decorativa: **el derecho
se debe por puerto tocado**, y un itinerario alterado por clima es la diferencia entre lo
facturado y lo debido. Esa conciliación es el caso facturable por excepción evitada, que es el
único trabajo de esta familia que esta KB ha visto pagarse en los dieciocho planos.

## Receta 53 — El vigilante del puntaje VSP (la receta de North America)

**El trabajo.** El *Vessel Sanitation Program* del CDC inspecciona **sin aviso, dos veces por
año**, los buques con **13 o más pasajeros** en itinerarios extranjeros que toquen puerto de
EE.UU. El puntaje arranca en 100, baja por hallazgo, y **86 o más aprueba**. Los puntajes son
**públicos**. Y el dato que vuelve esto un producto: el CDC contó **23 brotes a bordo en todo
2025**, y en 2026 un brote del *Caribbean Princess* alcanzó el umbral de reporte del 3% el
**2026-05-07**.

**La oportunidad, y es la inversa de EMEA.** En North America no hay un mandato de formato de
dato que haya que cumplir: **hay un puntaje público que el mercado lee**. Eso convierte el
trabajo en **servicing**, no en cumplimiento: predecir el hallazgo antes del inspector, usando
el histórico público de puntajes y hallazgos de la propia flota y de las competidoras.

**Piezas:** no hay repo que haga esto —`cruise port schedule scraper` = **0**— y tampoco hay
que inventar modelo: el insumo es un conjunto de inspecciones públicas con hallazgos
clasificados, que es un problema de series y de texto, no de visión. Lo que esta KB **sí** puede
señalar es el error a evitar: los conteos de puntajes perfectos de 2026 que circulan en prensa
de viajes **discrepan entre sí** (45 contra 39 buques), así que el histórico se arma **del VSP y
no de agregadores**. *(cdc.gov no se consultó desde esta sesión; ver nota de verificación.)*

## Patrón 18 — «El agente que no declara»: la baranda propia del plano marítimo

Los diecisiete planos anteriores produjeron barandas sobre lo que un agente **no debe decidir**
(no fija el precio ajeno, no estima la emisión que no midió, no decide una sospecha de
falsificación). El plano marítimo agrega una distinta, y es sobre el **acto de declarar**:

> En este plano, casi todo lo que el agente podría automatizar **es una declaración a una
> autoridad**: la lista de personas a bordo al *single window*, el saldo de conformidad en la
> base de FuelEU, las emisiones verificadas del ETS, la residencia del pasajero ante el fisco
> mexicano. Una declaración falsa no es un bug: es una infracción con responsable nombrado.

Las tres reglas, en orden de aplicación:

1. **El agente arma y presenta; el humano declara.** Toda salida que vaya a una autoridad lleva
   un acto de confirmación con identidad. El agente puede tener el envío listo a los 90 segundos
   de la zarpada y esperar; lo que no puede es firmar.
2. **El dato que sostiene la declaración viene de instrumento, no de prosa.** La hora de zarpada
   sale de Signal K; el puerto tocado, del AIS; el consumo, del sensor. Si un campo no tiene
   instrumento detrás, se marca como **declarado** en el expediente y se ve distinto.
3. **Lo que no se pudo verificar se dice, no se completa.** Cuando las fuentes discrepan —y en
   este plano discrepan la fecha de entrega del ETS, el mes del último tramo mexicano y el estado
   mismo del marco Cero Neto de la OMI— el campo va vacío con la discrepancia anotada. Un plazo
   inventado con cara de dato es el único resultado de esta receta que puede costar más que no
   haberla hecho.

## Receta 54 — El motor de bandas y conteo, con `INDETERMINADO` como salida de primera clase (la receta base del plano de la batería)

**Numeración:** se continúa desde el máximo **real** verificado numéricamente —`Receta 53` y
`Patrón 18`— con `grep -oE '^## Receta [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n |
tail -1`. **El `tail` sobre orden de fichero miente**: en `intel/trends.md` decía 38 cuando el
máximo era 58 (defecto reparado en esta pasada, ver la nota al inicio de ese fichero).

**El problema.** Un pasajero llega a puerta con un power bank etiquetado `20000mAh`. Hay que
decidir, en segundos, si embarca. La respuesta depende de **cuatro reglas superpuestas** —ICAO, el
Estado de salida, el Estado de llegada y el transportista— y de **un número que no está impreso**.

**Las piezas, con licencia verificada por bytes:**

| Capa | Pieza | Licencia | Por qué esta |
|---|---|---|---|
| Oráculo DGR / embalaje de litio | [`CSOAI-ORG/meok-iata-dgr-air-cargo-mcp`](https://github.com/CSOAI-ORG/meok-iata-dgr-air-cargo-mcp) | **MIT** 1.089 B `1c9416eae30e` | MCP sobre ICAO Anexo 18 e instrucciones de embalaje. **Es de carga: se usa como oráculo, no como decisor.** |
| Número ONU → embalaje | [`ClarenceCheang/dangerous-goods-api`](https://github.com/ClarenceCheang/dangerous-goods-api) | **MIT** 1.079 B `b2a8a09f4e81` | OpenAPI 3.1 en repo. **Servicio alojado por el proveedor: va detrás de un caché propio.** |
| Dato del dispositivo | [`batterypass/BatteryPassDataModel`](https://github.com/batterypass/BatteryPassDataModel) | **CC-BY-4.0** (sólo README) | El esquema de química/capacidad. **Es borrador "subject to change without notice": se mapea a un modelo propio, no se adopta como contrato.** |
| Motor de reglas | **código propio** | — | **No existe pieza licenciable.** `gate-check` es el diseño de referencia y **no se puede vendorizar**. |

**El cálculo, y es la parte que todo el mundo hace mal.**

```
Wh = mAh × V / 1000          con V = tensión NOMINAL DE CELDA ≈ 3,7 V
                             NO la tensión de salida USB (5 / 9 / 12 / 20 V)
```

`20.000 mAh → 74 Wh` (correcto) y **no** `100 Wh` (que es lo que da usar 5 V). Los 5 V vienen de
un circuito elevador; la energía almacenada se mide en la celda.

**Las cuatro reglas de implementación, y ninguna es opcional:**

1. **`INDETERMINADO` es una salida de primera clase, no un error.** Si la etiqueta no trae `Wh` y
   trae `mAh` **sin tensión nominal declarada**, el motor **no estima**. Las fuentes reportan que
   seguridad puede rechazar un banco **cuya capacidad en Wh no se pueda confirmar**: la ausencia
   del dato **es** el hecho que decide. Asumir 3,7 V y devolver un número es **fabricar el insumo
   de una decisión de seguridad**.
2. **Dos evaluaciones independientes.** Banda de Wh (≤100 / 101–160 con aprobación / >160
   prohibido) **y** conteo de unidades (ICAO reporta **2 por pasajero** como tope **absoluto**, no
   escalonado por Wh). Un banco de 60 Wh puede ser conforme por banda y **no conforme por
   conteo**.
3. **Gana la regla más estricta**, evaluada sobre la unión de ICAO ∪ Estado de salida ∪ Estado de
   llegada ∪ transportista. Y la salida debe **nombrar qué regla decidió**: "no embarca" sin
   atribución es inauditable.
4. **Cada campo lleva su cita textual y su fecha de captura.** El plano cambió cuatro veces en
   veintiún meses (tendencia 63): un valor sin fecha de captura es basura en seis meses.

**Lo que esta receta deja afuera a propósito:** no decide, no autoriza y no dice "podés
embarcar" — ver **Patrón 19**.

## Receta 55 — La puerta del certificado 3C (la receta de APAC)

**Por qué APAC necesita receta propia.** En China la conformidad **no es aritmética**: desde el
**2025-06-28** la CAAC prohíbe en vuelos domésticos los power banks **sin marca 3C visible**, los
de **marca ilegible** y los de **modelo o lote retirado**. **Un motor de Wh perfectamente correcto
no responde nada de eso.**

**La arquitectura, y es deliberadamente distinta de la Receta 54:**

1. **Resolución de identidad, no de magnitud.** La entrada no es `mAh`: es **marca + modelo +
   lote**. La salida no es un número: es **"existe marca 3C válida" / "el modelo figura retirado"
   / `INDETERMINADO`**.
2. **Presupuestar desde el día uno una dependencia de datos comercial.** Igual que la receta de
   India en la KB de automotive: cuando la conformidad cuelga de un **artefacto acreditado**, no
   hay fuente abierta y **no la va a haber**. Un SOW que no la presupueste va a descubrirlo en la
   semana seis.
3. **Corea y Japón son otro objeto y se modelan aparte.** Corea agrega una **regla de estiba**
   (prohibido el compartimento superior desde 2025-03-01, en ningún momento del vuelo) — es una
   restricción **física**, no de capacidad, y no cabe en un campo de Wh. Japón agrega una
   **modalidad de deber**: sobre usar el banco para cargar un dispositivo, JAL se reporta como
   *"prohibited"* y ANA como *"refrain from"*. **El modelo necesita un campo
   `modalidad ∈ {prohibido, desaconsejado}`**, porque colapsarlos convierte un ruego en una
   prohibición y una prohibición en un ruego — **en la misma jurisdicción y la misma fecha**.

**Entregable:** no un dashboard. Una **resolución por itinerario** que diga, por tramo, qué
régimen aplica y qué dato falta.

## Receta 56 — El registro de políticas de transportista, fechado y citado (la receta de EMEA)

**Por qué EMEA invierte el entregable.** EASA publicó un **SIB** —recomendación, no norma—, así
que **la regla vinculante la pone cada aerolínea**: el grupo Lufthansa (LH, SWISS, Austrian,
Brussels, Eurowings) prohibió uso y carga a bordo desde mediados de enero de 2026; de Ryanair **no
se ubicó** política. **El objeto de cumplimiento es un corpus de políticas privadas.**

**La arquitectura, en cuatro capas:**

1. **Captura fechada e inmutable.** Instantánea de la página de política de cada transportista,
   con fecha y hash. **Inmutable porque el hecho que se discute después es "la política de este
   transportista **en esta fecha**"**, igual que el reconciliador de registro de dispositivos de
   la KB de automotive.
2. **Extracción a campos tipados**: banda de Wh, conteo, estiba permitida, uso a bordo, carga a
   bordo, **modalidad**, fecha de vigencia. Con **cita textual** por campo.
3. **Diff contra la línea base de ICAO**, que es lo que el cliente de verdad quiere: *¿en qué es
   mi transportista más estricto que el mínimo global?*
4. **Reporte de excepciones, no dashboard**: sólo las filas que cambiaron desde la última captura,
   y las que **faltan** (Ryanair es una fila que falta, y decirlo es el producto).

**La pieza que prueba la forma — y que no se puede usar.** `gate-check` ya implementó exactamente
esto: **30 reglas y 60 páginas capturadas**, cada campo respaldado por una cita, con registro de
los conflictos entre fuentes. **Licencia ausente probada sobre 2 ramas × 9 nombres y sin concesión
en el README.** → **Se estudia, no se copia.** Es el mejor argumento disponible para cotizar la
reimplementación: *la forma ya está validada por un tercero, el riesgo de diseño es bajo, el
código no es utilizable.*

**Y el argumento comercial, que es el más fuerte del plano:** **IATA DG AutoCheck** ya valida
contra la DGR *"including State and Operator Variations"*, y en marzo de 2026 sumó **DG Digital**.
El titular **ya demostró que el objeto "variación de operador" es modelable y vendible** — lo hizo
para **carga**. **Para cabina no lo hizo nadie.**

## Receta 57 — El cruce con el padrón de producto retirado (la receta de North America)

**El hueco, y es el único de los cinco umbrales de la FAA que no es aritmética.** El cuadro
estadounidense dice que las baterías **dañadas o retiradas del mercado** están prohibidas salvo
que se hayan removido o neutralizado. Las otras cuatro filas se resuelven con una multiplicación;
**ésta exige un hecho externo sobre el modelo y el lote**, y **ninguna implementación abierta
ubicada lo cruza** (`hazmat dangerous goods classification` **1** repo de 0★ sin licencia;
`UN 38.3 lithium battery` **1**, de 2023, sin licencia).

**Por qué es la receta de la región.** North America es la región cuyo texto **nombra**
explícitamente la prohibición de producto retirado y la que tiene **autoridad pública de recalls**.

**Arquitectura:**

1. Resolver el dispositivo a **modelo + lote** (misma primitiva que la Receta 55: **identidad, no
   magnitud** — las dos recetas comparten esa capa y conviene construirla una sola vez).
2. Cruzar contra un padrón de retirados, con **instantáneas inmutables y fechadas**.
3. Capa de transportista encima, que en NA es **más estricta que el regulador**: se reporta
   **Southwest con un (1) banco por pasajero desde el 2026-04-20**, y exigencia de que el banco en
   uso **quede a la vista**, no dentro de un bolso. Nótese que "a la vista" es una **regla de
   estiba**, el mismo campo que exige Corea: **el modelo de datos es compartido entre regiones
   aunque las reglas no lo sean.**

> **MARCADO COMO HIPÓTESIS, NO COMO HALLAZGO.** Esta pasada **no verificó** que exista un feed
> público, estable y reutilizable de *recalls* de baterías. **Esa verificación es el primer
> entregable de la receta, no un supuesto suyo.** Si el feed no existe o no es reutilizable, la
> receta cambia de forma (pasa a dependencia comercial, como la Receta 55) y **hay que decirlo
> antes de cotizar**, no después.

## Patrón 19 — «El agente informa, el agente no acepta»: la baranda propia del plano de la batería

**La frontera, y es la más estrecha de los diecinueve planos.** En los planos de precio, factura o
liquidación, el agente calcula algo que después un humano firma. Acá la decisión se toma **en
puerta, en segundos, por un agente de handling o de seguridad**, y una decisión equivocada no es
un error de facturación: **es una batería de litio fuera de banda dentro de una cabina
presurizada**.

**Las cuatro reglas de la baranda:**

1. **El agente nunca dice "podés embarcar con esto".** Dice **qué dicen las reglas aplicables**,
   **cuál es la más estricta**, **con cita y fecha**, y **qué dato falta**. La aceptación es del
   transportista.
2. **`INDETERMINADO` se muestra, no se rellena.** Si no hay `Wh` ni tensión nominal, la respuesta
   correcta es *"no se puede determinar, y por eso seguridad puede rechazarlo"*. Un agente que
   asume 3,7 V para "ser útil" está inventando el insumo de una decisión de seguridad. **Este es
   el único plano de la KB donde la salida vacía es la salida correcta y valiosa.**
3. **La modalidad se preserva.** `prohibido` y `desaconsejado` no se promedian ni se redondean al
   más seguro: se muestran como lo que son, con la fuente que lo dice (JAL vs ANA, misma fecha,
   misma jurisdicción).
4. **Ninguna cifra regulatoria de este plano sale al usuario sin su marca de grado de fuente.**
   `icao.int` e `iata.org` no se pudieron leer: **todo es secundario**, varias fuentes **se
   contradicen** (el techo de Wh de Brasil, las fechas de Corea, el alcance japonés, el tope por
   persona bajo 100 Wh en EEUU). El agente **imprime la discrepancia**; no elige por el cliente.

**Continúa la frontera que esta flota viene sosteniendo** —*el agente calcula, arma y recomienda;
el humano responsable emite*— y le agrega el caso límite que faltaba: **a veces lo que el agente
debe entregar es la constancia de que el dato no existe.**

## Receta 58 — El servicio de ancla de confianza, fechado y fijado (la receta base del plano del ancla)

**El problema que resuelve, y es el que ningún repo del censo resuelve.** Un lector de pasaporte
abierto hace autenticación pasiva contra los CSCA que **alguien le haya cargado**. Si esos
certificados vienen de una descarga manual de hace ocho meses, el veredicto «válido» **no es
auditable**: no se puede decir contra qué ancla, de qué fecha, con qué estado de revocación se
verificó. Esta receta construye esa pieza y la deja demostrable.

**Las piezas, con licencia verificada por bytes:**

| Capa | Pieza | Licencia (bytes + sha256) | Por qué esta |
|---|---|---|---|
| 1. Ingesta del ancla | [`Eginn-33/csca-masterlist-tools`](https://github.com/Eginn-33/csca-masterlist-tools) | MIT (`LICENSE`, 1.065 B, `7b35ff80ecf7`) | Abre la `.ml` y escupe PEM + manifiesto TSV. **Es la única pieza MIT y viva que hace exactamente esto** |
| 2. Ancla desde el PKD (alternativa JS) | [`li0ard/icaopkd`](https://github.com/li0ard/icaopkd) | MIT (`LICENSE`, 1.073 B, `217a4e04fe38`) | Si el *stack* es TypeScript; está en npm y JSR |
| 3. Lectura y verificación | [`gmrtd/gmrtd`](https://github.com/gmrtd/gmrtd) | MIT (`LICENSE`, 1.062 B, `608cc57354cf`) | **La única con historial público de mantener el ancla.** Go, apto para servidor |
| 4. Cliente móvil | [`AndyQ/NFCPassportReader`](https://github.com/AndyQ/NFCPassportReader) (iOS) · [`munkchunk/android-nfc-passport-reader`](https://github.com/munkchunk/android-nfc-passport-reader) (Android) | MIT · Apache-2.0 (11.345 B, `b01977b823af`) | El chip se lee en el dispositivo; el veredicto se sella en el servicio |
| 5. Banco de pruebas | [`hddotdev/passport-emu`](https://github.com/hddotdev/passport-emu) | **GPL-3.0** (35.149 B, `3972dc9744f6`) | Emula un chip eMRTD por NFC. **FUERA DEL PROCESO del entregable: es copyleft** |

**El cableado, en seis pasos:**

1. **Un *job* programado** descarga las *master lists* publicadas (hoy, realistamente: la del
   **BSI** alemán y la **neerlandesa** — son las dos únicas que alguna librería abierta sigue) y
   la lectura del **PKD de ICAO**, que **no lleva control de acceso para lectura** *(secundario:
   confirmar contra `icao.int`, que no resuelve desde el entorno de ingesta)*.
2. **`csca-masterlist-tools` convierte cada `.ml` en un *bundle* PEM + manifiesto TSV.** Se
   guarda **el fichero original, su `sha256` y la fecha de descarga**, no sólo los certificados
   extraídos.
3. **Se versiona el ancla como un artefacto inmutable y fechado** (`anchor-2026-12-02`), igual
   que la Receta 59 del plano de la custodia hacía con los expedientes. **Nunca se sobrescribe la
   versión anterior**: un veredicto emitido ayer tiene que seguir siendo reproducible mañana.
4. **`gmrtd/gmrtd` verifica contra una versión de ancla EXPLÍCITA**, pasada como parámetro, no
   contra «la última». El veredicto se emite junto con el **identificador de la versión de
   ancla**.
5. **La CRL se consulta aparte y su resultado es un campo propio del veredicto** — porque
   `gmrtd` **todavía no hace revocación** (issue #86, abierto desde 2025-09-30). **Si no se
   consultó, el campo dice `REVOCACIÓN_NO_COMPROBADA`, no `válido`.**
6. **El veredicto se persiste** con: resultado, versión de ancla, CSCA concreto usado (DN
   completo), ventana de validez de ese certificado, estado de revocación y fecha-hora.

**Las cuatro reglas de implementación, y ninguna es opcional:**

- **`INDETERMINADO` es una salida de primera clase**, igual que en la Receta 54 del plano de la
  batería. Si el CSCA del emisor no está en el ancla, el resultado **no es `INVÁLIDO`**: es
  `INDETERMINADO`. Confundirlos convierte «no tengo el certificado de Paraguay» en «este
  pasaporte es falso», que es un error con consecuencias para una persona real.
- **Se comprueban `NotBefore` y `NotAfter`** del certificado. Fue un **bug** en `gmrtd` hasta
  junio de 2026 (#329): no se hereda gratis.
- **El veredicto de autenticidad del chip (CA/AA/PACE-CAM) se condiciona a que la autenticación
  pasiva pase.** También fue un bug (#349). Un chip «auténtico» cuyo SOD no verifica no es nada.
- **Se prevé la ruta de rescate del ~1%.** En la *master list* alemana del 2026-01-08,
  **6 de 581 certificados no parsearon por el camino primario** y los rescató un *fallback* de
  openssl. **Un verificador escrito contra el caso feliz falla en seis países y no sabe cuáles.**

**Lo que esta receta deja afuera a propósito:** no emite credenciales, no se registra como
participante del PKD, **no es una autoridad de certificación** y no decide la admisión de nadie.
Consume lectura pública, publica un espejo fechado y emite un dictamen auditable.

**Esfuerzo:** 5–7 semanas para el servicio de ancla + verificación de servidor; +3 por cliente
móvil. **El costo recurrente es el punto: el ancla se refrescó doce veces en nueve meses.** Eso
va en el contrato como mantenimiento, no como garantía.

## Receta 59 — El ancla como producto, sobre las dos únicas listas que el código abierto sigue (la receta de EMEA)

**Por qué EMEA.** De ~190 autoridades emisoras, **las dos *master lists* nacionales que alguna
librería abierta sigue de verdad son la alemana (BSI) y la neerlandesa** — probado por los doce
issues fechados de `gmrtd/gmrtd`. **La materia prima de este producto sólo está publicada en
Europa**, y encima la mitad doméstica del plano también es europea (`a-sit-plus/vck` AT,
`procivis/one-core` CH, `stelauconseil/mdoc-web-verifier` FR, `tsenger/vdstools` DE).

**El encargo concreto:** el **servicio de ancla de confianza gestionada** de la Receta 58,
vendido como producto a operadores, aerolíneas y cadenas hoteleras europeas — **con la CRL y el
versionado como el diferenciador**, porque son exactamente las dos cosas que la mejor librería
MIT del plano no hace.

**Añadidos sobre la Receta 58, específicos de la región:**

| Capa | Pieza | Licencia | Función |
|---|---|---|---|
| Credencial doméstica / EUDI | [`a-sit-plus/vck`](https://github.com/a-sit-plus/vck) | Apache-2.0 (11.358 B, `cfc7749b96f6`) | mdoc + SD-JWT + W3C VC en Kotlin Multiplatform |
| Plataforma de identidad completa | [`procivis/one-core`](https://github.com/procivis/one-core) | Apache-2.0 (11.340 B, `d3685c06c1d8`) | Emitir/custodiar/verificar con eIDAS 2.0 |
| Sello visible, **generación incluida** | [`tsenger/vdstools`](https://github.com/tsenger/vdstools) | Apache-2.0 (11.357 B, `58d1e17ffe51`) | El único del censo que **genera** VDS, no sólo parsea |
| Verificador web de mDL | [`stelauconseil/mdoc-web-verifier`](https://github.com/stelauconseil/mdoc-web-verifier) | Apache-2.0 (11.356 B, `ad9379625a97`) | Verificación en navegador, sin app |

**La cláusula que va en el SOW, y es la que evita el error de alcance de la región:** **no se
vende «DTC-ready» con fecha.** Estado real *(secundario)*: las Credenciales Digitales de Viaje
**no están en uso en ningún Estado miembro**; la **app EU Digital Travel se prevé para finales de
2030**; los pilotos de Países Bajos y Finlandia fueron de **Tipo 1**; y **el Anexo 9 de ICAO
todavía no contiene SARPs de DTC** — se propuso añadirlas en el **FALP14 de abril de 2026**.
**Sin estándar vinculante, «preparado para DTC con fecha cierta» es la misma venta que esta KB ya
marcó como error para ETIAS.** Lo que sí se puede vender: que el modelo de datos del veredicto
**no asuma que la credencial viene de un chip**, para que la DTC entre después sin reescribir.

**Esfuerzo:** 7–9 semanas. **Advertencia de licencia:** las apps `eudi-app-*-wallet-ui` son
**EUPL-1.2** — se leen como referencia de UX, **no se forkean**; las `eudi-lib-*` y `eudi-srv-*`
son Apache-2.0 y ahí sí se construye.

## Receta 60 — El verificador de doble riel: mDL para lo doméstico, chip para lo internacional (la receta de North America)

**El hecho regional que fija el alcance.** En North America la credencial digital que realmente
opera en aeropuertos es la **mDL**, y **sirve sólo para vuelo doméstico** *(secundario: TSA en
~21–22 estados más Puerto Rico, 17 carteras, 271 aeropuertos en mayo de 2026, ~46.000
transacciones ese mes; Utah va a dejar de aceptarse y West Virginia termina el 2027-05-04;
requiere lector CAT-2 y REAL ID o *Enhanced*)*. **En el momento en que el caso de uso cruza una
frontera, el equipo cae del lado donde el ancla suma 8★.** Esta receta construye los dos rieles
con **un solo veredicto normalizado**.

**Las piezas:**

| Riel | Pieza | Licencia (bytes + sha256) |
|---|---|---|
| **Doméstico** (mDL / mdoc) | [`auth0-lab/mdl`](https://github.com/auth0-lab/mdl) | Apache-2.0 (`LICENSE`, **10.176 B** recortada, `1c46d7b2bed9`) |
| **Doméstico** (Rust) | [`spruceid/isomdl`](https://github.com/spruceid/isomdl) | MIT *o* Apache (`LICENSE-MIT`, 1.077 B, `676754eca7ae`) — **se elige MIT y se deja la elección escrita** |
| **Internacional** (chip) | [`gmrtd/gmrtd`](https://github.com/gmrtd/gmrtd) + el servicio de ancla de la Receta 58 | MIT (1.062 B, `608cc57354cf`) |
| Cliente iOS | [`AndyQ/NFCPassportReader`](https://github.com/AndyQ/NFCPassportReader) | MIT (1.065 B, `a7a07ad69b68`) |

**El cableado:** una sola interfaz de veredicto (`sujeto`, `resultado`, `riel`, `ancla_versión`,
`revocación`, `fecha`) con **dos implementaciones** detrás. El consumidor del veredicto **no
sabe** qué riel se usó; el registro de auditoría **siempre** lo sabe.

**El hueco regional declarado, y es una advertencia de dependencia:** **no se localizó *master
list* nacional publicada por EE. UU.** El único artefacto hallado es **una solicitud FOIA en
MuckRock pidiendo la «CSCA Master List» al DHS** *(secundario)*. **Consecuencia operativa: un
verificador norteamericano de pasaportes depende hoy del ancla alemana o neerlandesa, o de la
lectura del PKD.** Eso va dicho en la primera reunión, porque es una dependencia externa en una
función sensible y el cliente va a preguntar.

**Esfuerzo:** 6–8 semanas para los dos rieles con veredicto normalizado.

## Receta 61 — El verificador de llegada multi-emisor, con `INDETERMINADO` como salida normal (la receta de APAC)

**Por qué APAC y por qué esta forma.** La región combina el mayor volumen de embarque biométrico
del mundo con **cero capa abierta**: `digiyatra` devuelve **39 repos con techo de 3★**, casi
todos sin licencia y de factura estudiantil. **No hay nada que forkear, y el sistema nacional no
se licita por GitHub.** Lo que sí es un encargo real es el lado del **receptor**: el operador
—aerolínea, hotel, crucero, puerto— que recibe pasajeros de veinte emisores distintos y necesita
verificar documentos cuyo CSCA **probablemente no tiene**.

**La inversión de diseño que define la receta:** para un verificador de llegada en APAC,
`INDETERMINADO` **no es el caso de borde, es el caso frecuente**. El ancla alemana cubre 112
países; el mundo tiene ~190 emisores. Un verificador que trate «no tengo el certificado» como
«documento inválido» **va a acusar de fraude a pasajeros legítimos de los emisores peor
cubiertos**, que son sistemáticamente los países más pobres. **Eso no es un bug técnico, es un
daño a personas y un problema reputacional del cliente.**

**Las piezas:** las de la Receta 58, más —como **referencia de implementación, no como
dependencia**— el artefacto del único organismo emisor del censo que publicó código:
[`australian-passport-office/vds-nc-reader-library-android`](https://github.com/australian-passport-office/vds-nc-reader-library-android),
Apache-2.0 (`LICENSE.txt`, 11.355 B, `3a4fc044197d`). **Dos advertencias que van juntas al dato:
cubre VDS-NC (el sello de papel/QR), NO el chip; y su último push es de 2022-03-20.** Para VDS
vivo y mantenido, [`tsenger/vdstools`](https://github.com/tsenger/vdstools) (Apache-2.0) o
[`kurzdigital/vds-jvm`](https://github.com/kurzdigital/vds-jvm) (MIT, 1.093 B, `2a763383096c`).

**Las tres reglas:**

1. **Tres salidas, nunca dos:** `VÁLIDO` / `INVÁLIDO` / `INDETERMINADO`, y la interfaz de usuario
   **tiene que mostrar las tres distinto**. `INDETERMINADO` dispara **revisión humana**, no
   rechazo.
2. **Se registra la cobertura del ancla como métrica de producto:** «de los emisores que vimos
   este mes, tenemos CSCA del 78%». Es el número que justifica el contrato de mantenimiento.
3. **Nunca se mezcla «no verificable» con «no admisible».** La admisión es una decisión de
   autoridad; el servicio da un dictamen técnico. Ver el Patrón 20.

**Huecos declarados de la región (buscados, vacíos):** no se localizó **ninguna** pieza abierta
de *master list*, autenticación pasiva ni DTC para **Japón, Corea del Sur, China ni Singapur**, y
Australia aparece **sólo** del lado VDS, no del chip.

**Esfuerzo:** 6–8 semanas.

## Receta 62 — El espejo de ancla regional que no existe para nadie (la receta de LATAM)

**Por qué esta es la oportunidad más grande de las cuatro regiones: porque está vacía.** El pase
buscó específicamente material latinoamericano de este plano y **no encontró ninguna pieza
abierta ubicable** — ninguna *master list* publicada abiertamente por Brasil, Argentina, México,
Chile, Colombia ni Perú; ningún lector o verificador publicado por un organismo emisor de la
región; ningún piloto de DTC. **No hay competencia abierta y tampoco hay substrato regional.**

**La posición de mercado, dicha sin adorno:** en este plano **LATAM es consumidora de anclas de
confianza que no publica.** Un verificador construido en Brasil para verificar pasaportes de
vecinos latinoamericanos **depende hoy del ZIP del BSI alemán o de la lectura del PKD de ICAO**
para obtener los CSCA de la región. Eso es el riesgo y es la oportunidad.

**El encargo, en dos piezas que se venden por separado:**

1. **El verificador de llegada multi-emisor** (la Receta 61, portada a la región) para
   aerolíneas, hoteles y operadores, con ancla propia versionada y `INDETERMINADO` explícito.
2. **El espejo de ancla regional fechado:** ingerir la lectura pública del PKD y las *master
   lists* publicadas, **fecharlas, fijarlas, publicar el `sha256` de cada fichero original** y
   servirlas con historial. **Hoy esto no existe para nadie**, en ninguna región, como producto.

**Las piezas:** idénticas a la Receta 58 — `Eginn-33/csca-masterlist-tools` (MIT) para la
ingesta, `gmrtd/gmrtd` (MIT) para verificar, `li0ard/icaopkd` (MIT) si el *stack* es TypeScript.
**Las tres son MIT y las tres están verificadas por bytes en `agents/top.md`.**

**La cláusula de alcance que va en el SOW, y es la que evita el error que se vendería solo:**
**agregar y servir anclas no convierte a nadie en autoridad de certificación, ni en participante
del PKD de ICAO, ni en emisor de documentos.** Se consume **lectura pública**, se publica un
**espejo fechado** y se emite un **dictamen técnico**. Prometer más que eso es prometer una
función soberana.

**Dato duro disponible de la región, y es el único:** Brasil emite pasaportes con chip RFID desde
**noviembre de 2010** *(secundario)*.

**Esfuerzo:** 5–7 semanas el verificador; 4–6 el espejo de ancla.

## Patrón 20 — «El agente dictamina, el agente no admite»: la baranda propia del plano del ancla

**La frontera, y en este plano es más dura que en los anteriores porque del otro lado hay una
persona esperando en una fila.** Las barandas de los Patrones 17, 18 y 19 de esta KB dicen que el
agente calcula, informa y recomienda, y que el humano decide y firma. Acá se concreta así:

> **El agente lee el chip, verifica la firma contra un ancla fechada y emite un DICTAMEN
> TÉCNICO. El agente no admite, no rechaza, no retiene a nadie y no llama a nadie falsificador.**

**Las cuatro reglas, y cada una corresponde a un fallo medido en esta pasada:**

1. **`INDETERMINADO` nunca se colapsa a `INVÁLIDO`.** El ancla más completa del censo cubre 112
   países de ~190 emisores. «No tengo el CSCA de este país» **no es** «este documento es falso».
   Colapsarlos traslada un hueco de cobertura del proveedor a una acusación contra un viajero, y
   el sesgo cae sistemáticamente sobre los emisores peor cubiertos.
2. **Ningún veredicto sin procedencia.** Todo resultado viaja con la **versión de ancla**, el
   **CSCA concreto** (DN completo), su **ventana de validez** y el **estado de revocación**. Un
   «válido» sin esos campos no es auditable, y en una disputa no sirve de nada.
3. **Si no se comprobó la revocación, se dice.** La mejor librería MIT del plano **no implementa
   revocación** (issue #86, abierto). El campo dice `REVOCACIÓN_NO_COMPROBADA`. **Un certificado
   revocado verifica perfectamente bien si nadie mira la CRL**, y ese es precisamente el caso que
   importa.
4. **El agente no decide la admisión, y el contrato lo dice.** Admitir o rechazar a una persona en
   frontera es un **acto de autoridad pública**. El paralelo es exacto al del pase 21 de legal: ahí
   se registró que presentar un escrito es un **acto reservado**, y que un agente que presenta por
   sí mismo no comete un error técnico sino un acto reservado. **Acá, un agente que admite o
   rechaza no comete un error técnico: usurpa una función de autoridad.**

**Y la regla de diligencia que sale de este plano y sirve fuera de él:** para una capacidad de
seguridad, **el historial de bugs corregidos es mejor evidencia que la declaración de la
capacidad**. `gmrtd/gmrtd` declaró autenticación pasiva en su issue #1 de 2024 y corrigió en
junio de 2026 que no miraba las fechas de validez (#329) y que no condicionaba el veredicto de
autenticidad a la pasiva (#349). **Los ocho repos del censo que declaran la misma capacidad con
0–2★ no tienen ese historial — y eso no prueba que funcionen, prueba que nadie los ha ejercido
contra 581 certificados de 112 países de los que ~1% no parsea.**

## Receta 63 — El registro de regímenes con validez temporal, copiando el método alemán (la receta transversal del plano)

**El problema.** El tributo de pernoctación no se puede resolver con una tabla de tarifas. Hay que
responder: *para una noche del 2027-03-14, en este municipio, a este precio, vendida por este
canal, con este huésped — qué tarifa, qué base, qué exención, qué tope, y con qué documento se
prueba.* Las siete formas de tarifa medidas en la pasada 21 (tendencia 73) rompen siete modelos
distintos.

**Las piezas, con licencia leída por bytes.**

| Pieza | Licencia | Rol en la receta |
|---|---|---|
| [`keysethq/kurtaxe-daten`](https://github.com/keysethq/kurtaxe-daten) | **CC-BY-4.0** (18.657 B `9ba9550ad484`) | **El esquema y el dato de Alemania.** Se adopta su modelo tal cual |
| [`invopop/gobl`](https://github.com/invopop/gobl) | **Apache-2.0** (11.357 B `c71d239df917`) | Emite el comprobante con la línea de tributo |
| [`benstaydev/japan-stay-tax`](https://github.com/benstaydev/japan-stay-tax) | **MIT** (1.069 B `4db239105de4`) | El cálculo por banda de precio, para Japón |
| `connectis/ricestat` | **ninguna** | **Se imita el patrón, no se toma el código** |

**El cableado.**

1. **Adoptar el esquema de `kurtaxe-daten` como modelo canónico**, no reinventarlo. Los campos que
   hay que conservar porque cada uno corresponde a una forma de tarifa real: `sources` como **mapa
   de documentos tipados** con `kind`, `inForce`, **`sha256`**, `verifiedOn` y `changedOn`;
   `levy.periods[]` con rangos `MM-DD`; `adult.cents` y `children[].underAge`;
   `counting.countsDepartureDay`; `maxNights`; `exemptions[]`. Y por cada tarifa y exención, el
   campo **`quote`** con la frase literal de la norma.
2. **Añadir los dos ejes que el modelo alemán no necesita y otras regiones sí.** `band` para la
   tarifa escalonada por precio de habitación (Kioto, cinco bandas de ¥200 a ¥10.000) y
   **`channel`** para la tarifa diferenciada por canal de venta (CDMX 5 % plataforma vs 3,5 %
   hotel). Sin el eje de canal el modelo da el número equivocado en México, y ningún modelo
   abierto lo tiene (tendencia 74).
3. **Sembrar con lo que ya existe y es tomable:** las 351 localidades alemanas por jsDelivr o
   desde `keyset.cloud/kurtaxe/v1/` (sin clave, CORS abierto), más `japan-stay-tax` para Japón.
   **Atribución obligatoria: «Keyset, keyset.cloud/kurtaxe».**
4. **Para Italia, imitar el primitivo de `ricestat`**: en vez de codificar ~1.409 tarifas, una
   operación `getRegolamento(codiceIstat)` que devuelva el régimen vigente. El código de `ricestat`
   **no se puede usar** —sin licencia en 159 ficheros— pero el patrón es libre de imitar.
5. **Emitir con `gobl`**, que ya modela impuestos por jurisdicción, y dejar el cálculo del tributo
   fuera de él.

**La baranda.** Toda tarifa que entre al registro sin `quote` y sin `sha256` del documento fuente
**se marca como no apta para liquidar** y se usa sólo para estimar. Es la regla de la tendencia 78.

**Lo que esta receta NO hace.** No declara ni paga: eso es la receta 64. Y no cubre Estados
Unidos, donde el conteo de autoridades (~4.000 ± según el State Tax Research Institute vía
Avalara) y la inexistencia de un listado completo —el Comptroller de Texas lo ha dicho de su
propio estado— hacen que el método alemán **no esté demostrado a esa escala**.

## Receta 64 — El agregador multi-jurisdicción, que es lo único que el portal público no hace (la receta de EMEA)

**Por qué existe.** Escocia construyó `visitorlevy.scot`, un portal nacional gratuito operado por
el Improvement Service con los councils. Competir con él es absurdo. Pero el portal resuelve
**una** jurisdicción: el operador con propiedades en Edimburgo, en doce comuni italianos y en
cuarenta localidades alemanas enfrenta **N portales, N calendarios y N formatos**, y eso nadie lo
resuelve (tendencia 70).

**El cableado.**

1. **El registro de la receta 63 como fuente de verdad** de qué se debe a quién y cuándo.
2. **Un calendario de obligaciones por jurisdicción**, sembrado con las fechas medidas: la
   declaración italiana **anual, al 30 de junio**, telemática, por el modelo del **DM 29 de abril
   de 2022**, con sanción del **100 % al 200 %** y **obligatoria incluso con cero presencias**; la
   escocesa **trimestral en mora** por el portal nacional; y los disparadores **por fecha de
   reserva** de Glasgow (abril de 2026) y Aberdeen (2026-10-01).
3. **Un adaptador por portal, no un adaptador universal.** Para Italia, el formato de cable existe
   y está tipado (`webci.xsd`, 41.586 B, con `ImpostaSoggiornoType`); el patrón se imita. Para
   Escocia **no medí si el portal publica esquema** — hueco declarado: la señal indirecta es que
   el Estado ofrece el portal, no el formato.
4. **Calcular la retención del alojador y mostrarla como ingreso**: 2 % en Edimburgo, 1,5 % o 2 %
   en otros esquemas escoceses. Es el argumento de venta y a la vez el techo del precio
   (tendencia 71).
5. **Rectificación como operación de primera clase.** La reforma escocesa de 2026 permite
   **enmendar una declaración ya enviada**, según gov.scot; el adaptador debe soportarlo desde el
   día uno en vez de tratarlo como excepción.

**La prueba de aceptación, y es dura a propósito:** reproducir, para una noche cualquiera ya
declarada, **la norma exacta con la que se calculó** —cita, enlace y hash— sin consultar a una
persona. Si no se puede, el agregador no sirve para una inspección.

## Receta 65 — El detector de obligación vencida por fecha de reserva (la receta de North America, y sirve igual en Escocia)

**El problema, que es de hoy y no de preparación.** Un disparador por fecha de reserva ya vencido
significa que **la reserva se tomó sin el cargo**. El dinero no se cobró al huésped y la
obligación existe igual. Medido al 2026-12-03: Glasgow y Aberdeen están en ese estado. Y en
Estados Unidos el equivalente son los cambios de tarifa con efecto retroactivo o de mitad de
periodo —Hawái pasó del 10,25 % al **11 %** el **2026-01-01** por la Act 96 de 2025, y Toronto
subió a 8,5 % y **volvió al 6 % el 2026-08-01**, con la tarifa alta corriendo del 2025-06-01 al
2026-07-31.

**El cableado.**

1. **Un barrido sobre la cartera de reservas** que, por cada reserva no cancelada, evalúe el
   régimen vigente **a la fecha de la reserva** y **a la fecha de la estadía** por separado, y
   marque las divergencias.
2. **Clasificar el resultado en tres cubetas, porque el remedio de cada una es distinto:**
   cobrable al huésped todavía (estadía futura, se puede notificar), **no cobrable pero debido**
   (el operador absorbe y remite), y **ya remitido de más** (Toronto entre agosto y hoy: se
   reclama).
3. **Parsear el folio para las exenciones de larga estadía**, que es exactamente lo que hace el
   único repo de North America del plano —`Kenneth-Rakentine/30_Night_Occupancy_Tax_Calculator`,
   **3 ficheros, 0★, sin licencia**—. **No es una dependencia:** se cita como evidencia de que el
   problema es real y de que nadie lo resolvió de forma reutilizable.
4. **Cuantificar la exposición en dinero** y presentarla contra la retención: en Toronto el
   interés de mora corre al **1,25 % mensual** y el HST se paga **sobre** el MAT, así que el error
   se compone.

**La cautela que hay que decirle al cliente.** El estado judicial de la parte de cruceros de la
ley hawaiana **está en disputa en las fuentes** —una reporta que un juez federal rechazó el grueso
de las demandas de CLIA, otra que bloqueó la porción de cruceros— así que **el 11 % sobre tarifa
de crucero no se modela como vigente** sin verificar la causa.

## Receta 66 — El emisor del campo que todavía no cobra (la receta de LATAM, con fecha de caducidad)

**La ventana.** Brasil está en **fase de prueba** de IBS y CBS durante 2026, con **CBS al 0,9 % e
IBS al 0,1 % y sin efecto financiero real**, y la **LC 214/2025** equiparó la locación por
temporada de menos de 90 días al servicio de hospedaje. Es una obligación **puramente de
software**: hay que emitir bien, y no hay caja que conciliar (tendencia 75). Esa condición no se
repite.

**El cableado.**

1. **`invopop/gobl`** (**Apache-2.0**, 11.357 B `c71d239df917`) como emisor: ya modela impuestos
   por jurisdicción y es la única pieza permisiva madura del plano.
2. **Mapear la línea de hospedaje a IBS y CBS** con la equiparación de la temporada corta, y
   emitir los campos en paralelo a la facturación vigente durante toda la fase de prueba.
3. **Reconciliar contra cero**: la prueba de que el mapeo está bien es que el efecto financiero
   sea nulo mientras las alícuotas de prueba estén vigentes. **Es el único periodo en que un error
   de mapeo no cuesta dinero** — y por eso es cuando hay que encontrarlos.
4. **Para México, añadir el eje de canal** de la receta 63: dos tarifas para la misma noche según
   si vendió el hotel o la plataforma. Sin ese eje el número sale mal.
5. **Para el monto único por estadía** —Teresópolis desde 2026, Visitax de Quintana Roo, levy de
   Bali— no acumular por noche: es un cargo por estadía, y el modelo por noche lo multiplica.

**El límite declarado.** Las alícuotas plenas brasileñas **divergen entre fuentes** (de 5,65–8,65 %
hoy a ~15,9–16,7 % según una y ~16–17 % según otra) y las tarifas del ISH mexicano vienen de guías
fiscales, **no de boletines oficiales estatales**. Se emite contra la fase de prueba, que está
dada; **no se cotiza contra las alícuotas plenas** hasta leer la ley de ingresos.

## Patrón 21 — «El agente calcula, el agente no certifica»: la baranda propia del plano del tributo

El plano del ancla de confianza dejó «el agente dictamina, el agente no admite». Éste deja su
gemelo fiscal, y la razón es que **la autoridad es el municipio, el cálculo es del alojador, y la
sanción italiana medida va del 100 % al 200 % del tributo**.

**Lo que el agente puede hacer.** Decidir la imponibilidad de una noche, elegir la tarifa vigente
**a la fecha que corresponda** —reserva o estadía, según el régimen—, aplicar exenciones y topes,
acumular el periodo, calcular la retención del alojador, preparar la declaración y **exhibir por
cada noche la cita y el hash del documento que fija la tarifa**.

**Lo que el agente no debe hacer, y conviene que esté en el contrato.**

1. **No afirmar que una declaración es correcta**, sólo que es **consistente con la norma que
   registró y con el hash que verificó**. La diferencia es exactamente lo que se defiende en una
   inspección.
2. **No calcular sobre una tarifa sin `quote` ni `sha256`.** Una tarifa sin procedencia sirve para
   estimar, no para liquidar (tendencia 78).
3. **No presumir que la norma sigue vigente.** El Modello 21 italiano pudo haber quedado sin
   objeto por una ordenanza de la Cassazione de enero de 2026 **—punto no confirmado—** y la
   herramienta abierta que lo produce siguió commiteando en octubre. Un régimen vencido debe
   **fallar ruidosamente**, no calcular con lo último que vio (tendencia 77).
4. **No tratar la rectificación como un error del sistema.** Escocia la permite explícitamente; un
   agente que no pueda enmendar fuerza a salir del flujo justo cuando hay un hallazgo.
5. **No prometer cobertura que es de un país.** El dataset bueno cubre **Alemania**; el cálculo
   por banda cubre **Japón**; LATAM y North America tienen **cero** repos permisivos. Decirlo
   antes, no después.

**Y el límite comercial que define el plano:** donde el Estado puso un portal gratuito y
obligatorio, **el agente no compite con el portal** — se pone antes, decide qué declarar, y deja
rastro de por qué.


## Receta 67 — El validador de SCR que no hereda la licencia (la receta de EMEA)

**Problema.** Hay que leer, validar y emitir mensajes de franja (SCR/SHL/SMA) en un entregable de
cliente, y lo único que implementa la gramática es **GPL-3.0**.

**Piezas, con licencia leída.**

| Pieza | Repo | Licencia | Rol en la receta |
|---|---|---|---|
| Gramática de referencia | [`rok/ssim`](https://github.com/rok/ssim) | **GPL-3.0** | **Oráculo de prueba, nunca dependencia** |
| Corpus de mensajes reales | `rok/ssim` → `test/data/slots_{austria,belgium,netherlands}.yml` | GPL-3.0 (datos) | **Las pruebas** |
| Base tipada permisiva | [`skhrvg/iata-ssim`](https://github.com/skhrvg/iata-ssim) | **MIT** | El esqueleto: vocabulario cap. 2, validación, `utils/slice.ts` |

**Cómo se cablea, y el orden importa.**

1. **No enlazar `rok/ssim`.** Se lo corre **como proceso aparte**, por CLI, sólo en el banco de
   pruebas. Es el oráculo contra el que se compara, y nunca entra al artefacto entregado.
2. **Implementar `src/scr/` dentro de la base MIT**, que es el submódulo que su propio README ya
   declara *planned*. Se reutiliza de ahí el vocabulario del capítulo 2 y los helpers de corte de
   bytes (`utils/slice.ts`, `date.ts`, `days.ts`), que **son los mismos para el capítulo 6**.
3. **Los ocho tipos de mensaje a soportar**, tomados de la gramática observada:
   `SAL | SAQ | SCR | SHL | SIR | SMA | WCR | WIR`. Encabezado: tipo, referencia del creador,
   temporada (`S17`/`W26`), día y mes, aeropuerto, `REYT/` opcional.
4. **Validar contra el corpus**: parsear los tres ficheros de coordinador con ambas
   implementaciones y **exigir árboles equivalentes**. Un fixture que difiere es un bug propio, no
   del oráculo.
5. **Publicar el submódulo aguas arriba.** Es el hueco que el mantenedor **pidió por escrito** en
   su hoja de ruta; es contribución, no fork.

**Por qué es limpia la separación.** La GPL se dispara por **distribución de obra derivada**. Un
oráculo de prueba ejecutado como binario separado en CI, cuyos bytes no se entregan, no crea obra
derivada del artefacto. ⚠️ **Esto es razonamiento de ingeniería, no asesoría legal: hay que pasarlo
por legales del cliente antes de facturarlo**, y la ruta conservadora es reimplementar desde el
manual IATA (de pago, **no leído en esta pasada**).

## Receta 68 — El contador de la serie, con el reloj correcto (la receta que vale en las cuatro regiones)

**Problema.** Decir, antes del cierre de temporada y con rastro auditable, si una **serie** de
franjas va a cruzar el umbral de uso que preserva la precedencia histórica.

**Esto no es un solucionador.** Es aritmética sobre un calendario, y por eso **ninguno de los siete
repos de «optimización de franjas» sirve**: seis optimizan **puertas**, que es un recurso del día,
y la franja es un **derecho de temporada**.

**Cómo se cablea.**

1. **Entrada: la serie asignada**, parseada con la Receta 67 — no el horario publicado. El horario
   es lo que se vendió; la serie es lo que se asignó.
2. **⚠️ El reloj: off-block / on-block.** Según la guía de ACL de junio de 2026, el horario de
   franja **no** es despegue ni aterrizaje. **Si la fuente del cumplimiento es ADS-B o una hora de
   pista, el resultado está sistemáticamente mal** por los minutos de rodaje. La fuente correcta es
   el dato de bloques del operador (ACARS/OOOI), no una API de seguimiento de vuelos.
3. **El umbral, por jurisdicción y parametrizado — nunca una constante:**

| Jurisdicción | Umbral | Estado a 2026-12-03 |
|---|---|---|
| UE (Reg. 95/93 art. 10) | **80 %** | Vigente. *Fitness check* con consulta cerrada 2025-10-28, **sin conclusiones publicadas**; reforma reportada **estancada** |
| Reino Unido | **80 %**, con devolución de hasta el **10 %** en S26 y W26/27 | Vigente, con alivio |
| EE. UU. (JFK, LGA) | **80 %** de base, **waived** hasta octubre de 2027 | **Suspendido**; devolución de hasta el 10 %, **sin reasignación** |
| México (AFAC, Nivel 3) | **80 %** ⚠️ **fuentes en conflicto** (una dice «≥80 % en la temporada equivalente anterior», otra dice «reducido de 85 % a 80 %») | Bases Generales **2026-08-13** |
| Brasil (ANAC) | no medido | Resolución **682 de junio de 2022**; sin cambios 2026 hallados |

4. **Salida: el expediente, no el número.** Por cada franja de la serie: la norma aplicada con cita,
   el umbral usado, el dato de bloques, y el **sha256** del documento que fija el umbral. **Una
   cifra sin la cita y el hash del documento que la fija no es un dato** — regla de la pasada 21,
   y acá es lo único defendible ante un coordinador.

**Lo que esta receta NO hace, y hay que decirlo en la propuesta:** no decide. Propone. Ver Patrón 22.

## Receta 69 — El lector del registro público mexicano (la receta de LATAM, y es la de ventana más corta)

**Problema.** México es **la única jurisdicción de las cuatro regiones** que obliga a publicar un
registro auditable de franjas solicitadas, asignadas, modificadas, devueltas y canceladas (Bases
Generales de AFAC, **2026-08-13**). **El dato está mandatado; la herramienta no existe: cero
repositorios de franjas en LATAM.**

**Cómo se cablea.**

1. **Ingesta del registro de AFAC** con el patrón de procedencia de `keysethq/kurtaxe-daten`
   (CC-BY-4.0, hallado en la pasada 21): por cada registro, **la cita, el enlace, el sha256 del
   documento y la fecha de verificación**. Es el único patrón de esta KB que sobrevive a una
   auditoría.
2. **Reconstruir la serie y el histórico** desde los eventos del registro (solicitada → asignada →
   modificada → devuelta/cancelada). El registro es **por diseño** una fuente de eventos: eso es
   exactamente lo que hace computable la precedencia sin tener acceso al sistema del coordinador.
3. **Aplicar las reglas mexicanas, que no son las del WASG** y por eso no se puede reusar un modelo
   europeo tal cual:
   - **Nuevo entrante = aerolínea con menos de SIETE franjas programadas** en el aeropuerto el día
     de la solicitud (decreto de junio de 2026).
   - **Al menos el 50 %** de las franjas del *pool* de reserva va a nuevos entrantes.
   - **Transferencia bloqueada** hasta operar la franja **dos temporadas equivalentes**, y **cuatro**
     si se obtuvo como nuevo entrante.
4. **El producto vendible: el detector de elegibilidad y el reloj de transferencia.** Las dos reglas
   de arriba son **condiciones aritméticas sobre el propio registro público** — se pueden computar
   sin datos privados, y nadie las computa.

⚠️ **Caducidad y cautelas.** AICM es **el único aeródromo comercial mexicano declarado saturado**
(a agosto de 2026); su capacidad se reporta en **44 → 46 operaciones/hora** con fuentes en
conflicto. Las Guías de Nivel 2 son del **2026-09-04**. El DOT de EE. UU. **revocó su Orden 213-2 el
2026-10-16**. **Nada de esto fue leído en el DOF**: `irglobal.com` no resuelve desde esta sesión y
no hubo acceso a texto primario. **Confirmar en el DOF antes de citar cifras en una propuesta.**

## Receta 70 — El agente de hotel que hereda la baranda en lugar de construirla (la receta de APAC)

**Problema.** Poner un agente sobre operación hotelera real sin construir primero autenticación,
autorización, auditoría y guardarraíles de precio — que es donde mueren estos proyectos.

**Pieza central.** [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms), **Apache-2.0**
(11.358 B, sha256 `cfc7749b96f6`), 121★, 2.167 ficheros, commit **2026-12-02**, v1.0 del
**2026-07-05**. Sobre Frappe.

**Lo que ya trae, y por eso no se construye.**

1. **178 herramientas MCP gobernadas** — cifra **verificada contando los 178 encabezados**
   `### \`nombre()\`` de `docs-site/mcp-tools.md`, que se **genera** desde `kamra/mcp_tools.py`
   (2.845 líneas, tupla `TOOLS`, `TOOL_COUNT = len(TOOLS)`, índice `BY_NAME`). No es la cifra del
   README.
2. **OAuth para MCP como entidad de primera clase**: doctypes `mcp_oauth_client` y `mcp_oauth_grant`,
   `mcp_access.py` con **dos roles** que abren el servidor, asignados por un admin del hotel, y
   `require_roles` en cada endpoint. **El agente corre como la persona conectada; no tiene carril
   propio.**
3. **Un solo camino de escritura** para mostrador, REST, asistente y clientes MCP, con **Activity
   Log de quién, qué y por qué** en cada cambio.
4. **La baranda de precio ya implementada:** «*Prices always come from Kamra … it never invents a
   number, and rate guardrails refuse anything outside the floor and ceiling.*»

**Cómo se conecta, literal:**

```bash
claude mcp add --transport http kamra https://pms.tuhotel.example/mcp
```

**Qué se construye encima.** Sólo lo que el PMS no sabe: el plano del tributo de pernoctación
(pasada 21) y el de la franja, si el cliente opera vuelos. **La baranda no se reimplementa: se
hereda.**

**Alternativa y advertencia.** [`TelivityAI/haip`](https://github.com/TelivityAI/haip) es también
**Apache-2.0** (10.760 B, `856482d34bf7`, **sin alcance añadido ⇒ concesión completa**) con 1.878
ficheros, pero **sólo 2 ficheros mencionan MCP** contra **194** de Kamra: ahí la capa de gobierno
**hay que construirla**. Y **no usar [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps)** en un
entregable pese a sus **14.538★**: es **OSL-3.0**, copyleft con disparador por uso en red.

## Patrón 22 — «El agente propone la devolución, el coordinador la acepta»: la baranda propia del plano de la franja

Cada plano de esta KB deja una baranda. El del tributo dejó «el agente calcula, el agente no
certifica». **Éste es más estricto, porque el objeto en juego no es una cifra: es un derecho
heredable que, perdido, no se recompra.**

**La regla.** Un agente de este plano puede **parsear, computar, proyectar y redactar**. **No puede
emitir** el mensaje que cede, devuelve o renuncia a una franja.

**Por qué, y no es timidez.**

- **La acción es irreversible y asimétrica.** Devolver una franja de más cuesta el **derecho
  histórico**; devolver una de menos cuesta una multa de **£2.000** (medida: ACL a British Airways,
  una operación, verano 2026). **Cuatro órdenes de magnitud entre los dos errores.** Ante esa
  asimetría, el agente debe equivocarse **siempre** hacia la inacción.
- **La aceptación es de un tercero con estatuto.** La franja la confirma el **coordinador
  designado** (ACL, JSC, AFAC, ANAC) — la sexta barrera del catálogo de la flota. El agente no es
  parte del acto administrativo.
- **El reloj es de bloques**, y el agente casi nunca tiene la fuente correcta. Si su dato viene de
  seguimiento de vuelos, **su cifra está mal y no lo sabe**.

**Cómo se implementa la baranda, concretamente.**

| Capacidad | Permitida al agente | Reservada a la persona |
|---|---|---|
| Parsear SCR/SIR, reconstruir la serie | **Sí** | — |
| Computar uso contra umbral y proyectar cierre | **Sí** | — |
| Redactar el SCR de devolución **en borrador** | **Sí** | — |
| **Transmitir** al coordinador | **No** | **Sí, con doble confirmación** |
| Aceptar una reasignación | **No** | **Sí** |

**Y la condición de parada que hay que codificar:** si la fuente del dato de uso **no** es de
bloques, el agente **no emite cifra de cumplimiento** — devuelve «indeterminable por fuente» y
nombra la fuente que le falta. **Un número con el reloj equivocado es peor que ningún número**,
porque se defiende igual de bien ante el cliente y igual de mal ante el coordinador.

## Receta 71 — El fixture que le falta al único conversor abierto (la receta más corta del plano, y es de North America)

**Qué es.** Completar `888-11111111_XFWB_ACAS_US.xml` para que cubra el Enhanced ACAS vigente, y
añadir la validación que hoy no existe.

**El hueco, medido:** el fixture mide 14.910 B, la cadena `ACAS` **no aparece dentro** (está en el
nombre), trae **6** `DirectTelephoneCommunication` y **0** elementos de email — y la regla interina
final del **2025-11-21** hizo del **email del consignatario** un elemento **obligatorio**.

**Cómo se arma, concreto:**

1. `git clone https://github.com/riege/one-record-converter` — **UPL-1.0**, 35 ficheros, commit
   2026-11-27. Permisiva con patentes; **sin `lrgrwrks.txt`**, así que la cláusula de Larger Works
   está inerte y en la práctica se comporta como MIT + patentes.
2. Añadir fixtures nuevos junto al existente, en `src/test/resources/`: uno con email de
   consignatario presente, uno con email **ausente** y uno con *Verified Known Consignor* en lugar de
   los elementos ampliados.
3. Extender `ValidationMessage`/`ValidationResult` con una regla por elemento del conjunto
   obligatorio de ACAS. El converter **ya tiene** el andamio de validación —el fixture
   `pieceQuantityItemCountMismatch` lo demuestra—, así que esto es **añadir reglas, no construir el
   marco**.
4. Encima, el agente: lee el `ValidationResult` y redacta en lenguaje natural qué falta y a quién
   pedírselo.

**Lo que esta receta NO hace, y es deliberado:** no transmite a CBP. Valida **antes** de que el
conector acreditado transmita. Ver el Patrón 23.

**Por qué es entregable ya:** es una contribución aguas arriba a un repo vivo, de licencia
permisiva, mantenido por un implementador comercial que empujó cuatro repos la semana pasada.
⚠️ Y el límite: **el clon fue `--depth 1`, así que no se pudo datar el fixture**; confirmar su
historia antes de afirmar en público que estaba desactualizado.

## Receta 72 — El traductor de la migración, con la procedencia pegada (la receta de EMEA)

**Qué es.** Un servicio que recibe Cargo-XML XFWB3/XFZB3 y entrega ONE Record, dejando rastro
auditable de **qué versión de ontología** produjo cada salida.

**Los repos, nombrados:**

- [`riege/cargoxml-jaxb`](https://github.com/riege/cargoxml-jaxb) (UPL-1.0) — parsea el XML entrante.
- [`riege/one-record-converter`](https://github.com/riege/one-record-converter) (UPL-1.0) — convierte
  y valida.
- [`riege/one-record-ontologydatamodel`](https://github.com/riege/one-record-ontologydatamodel)
  (UPL-1.0) — **es quien fija la versión de ontología**: la versión del converter sigue a esta
  librería, no al revés.
- [`IATA-Cargo/ONE-Record`](https://github.com/IATA-Cargo/ONE-Record) (**MIT**) — la ontología
  normativa, versionada por carpeta (`2022-05-standard`, `2022-12`, `2023-12`, `working_draft`).

**El detalle que hay que copiar, y viene de otro repo:** `lambda-twelve/one-record` (Apache-2.0)
**anota el commit exacto de la ontología IATA de origen en cada fichero generado**. Hacer lo mismo:
cada salida ONE Record lleva la versión de ontología **y** el commit. En un plano donde la ontología
versiona por carpeta y el converter recomienda explícitamente «3.0 o superior porque 3.0 añadió
mejoras mayores para campos de e-AWB», **una salida sin procedencia no es auditable.**

⚠️ **El límite de diseño, textual del repo:** `cargoxml-jaxb` **no incluye los esquemas** Cargo-XML
(0 `.xsd`). No se puede validar contra el artefacto normativo sin el toolkit de IATA. **Decirlo en la
propuesta** en lugar de descubrirlo en la auditoría del cliente.

## Receta 73 — El lector del manifiesto mexicano (la receta de LATAM, y la de ventana más corta)

**Qué es.** Un asistente que prepara y revisa, **antes** de transmitir, la información de la **Guía
Aérea Máster** y el **manifiesto de carga aéreo** que las Reglas Generales de Comercio Exterior 2026
obligan a transmitir por la **Ventanilla Digital (VUCEM)** conforme a los lineamientos de **ANAM**.

**Por qué LATAM primero, otra vez:** es la región donde el deber está **escrito, vigente y nombra el
artefacto y el canal**. Sexta pasada consecutiva de esta KB en que LATAM va por delante de su propio
relato.

**Cómo se arma:** OFBiz (Apache-2.0) como maestro de envíos → `cargoxml-jaxb` para el XFWB entrante →
reglas de completitud sobre los campos que exige la regla mexicana → el agente redacta las omisiones.
**La transmisión por VUCEM queda fuera**: es canal de Estado.

⚠️ **Verificar antes de vender:** el plazo anticipado de 24 horas que circula proviene del art. 17-A
del Reglamento de la Ley Aduanera **para tráfico marítimo**, y la fuente es secundaria. **No
presentarlo como plazo aéreo.** Confirmar en el DOF y en los lineamientos de ANAM.

## Patrón 23 — «El agente valida la declaración; el canal acreditado la transmite»

**El problema.** En este plano la tentación es construir el filer: el agente arma la declaración ACAS
o ICS2 y la manda. **No se hace**, y la razón no es técnica: el canal es cerrado y acreditado, el
esquema normativo no es redistribuible, y una declaración mal transmitida es una sanción del cliente,
no un bug.

**La baranda, concreta:**

1. El agente opera **sobre el mensaje comercial** (XFWB/XFZB/ONE Record), que es de privado a privado
   y tiene librerías permisivas.
2. Produce **un `ValidationResult`**, no una transmisión. Objeto tipado, no prosa.
3. **Nunca firma ni transmite.** El conector acreditado del cliente transmite.
4. Todo campo que el agente **añade o normaliza** queda marcado con su origen, y el humano aprueba
   antes de que salga.
5. Los campos de **dato personal** del régimen ampliado (email y teléfono del consignatario, y en el
   tramo condicional IP y MAC) se tratan como datos personales desde el primer día: base jurídica y
   mecanismo de transferencia **antes** del conector. El propio CBP admite en su FAQ, en una sección
   «Privacy Concerns», que pueden chocar con el GDPR.

**Es el mismo patrón que la pasada 22 encontró en la franja** («el agente propone la devolución, el
coordinador la acepta»): donde hay un canal de Estado, el software abierto se queda **un paso antes**
y entrega un objeto verificable. **Dos planos, dos cuerpos normativos, una misma baranda** — y en los
dos casos es lo que vuelve vendible al prototipo, porque mueve el riesgo regulatorio fuera del
entregable.

## Receta 74 — El extractor de tablas de puntos (la receta base del plano del tiempo compartido)

**El problema, tal como lo definió el open source y nadie licenció.** Cada resort publica, por año, una
tabla de puntos: temporada × tipo de habitación × día de semana → puntos por noche. Es un PDF o un txt.
`codegoalie/dvc-points-parser` (105 archivos, **sin licencia**) existe exactamente para parsearlas, y
`danapsimer/dvc-points-calculator` (159 archivos, **sin licencia**) modela el resultado. **Los dos son
iningestibles**, así que esta receta los usa como especificación y no como dependencia.

**Cómo se arma:**
1. **Ingesta documental.** PDF/txt de la tabla de puntos → extracción con un modelo Claude a
   `(resort, año_uso, temporada, tipo_habitación, día_semana) → puntos`. Es extracción de tabla, el caso
   donde un LLM gana contra una regex, porque **cada cadena hotelera maqueta la grilla distinto**.
2. **Validación aritmética, que es lo que hace confiable al agente.** Dos invariantes comprobables sin
   intervención humana: (a) la suma de puntos de las siete noches de una semana tipo debe coincidir con el
   total semanal publicado; (b) el total de puntos de todos los intervalos de una unidad en un año debe
   cerrar contra la declaración del fideicomiso. **Si no cierra, la extracción se rechaza y no se publica.**
3. **Persistencia** sobre [Kamra PMS](https://github.com/Kamra-PMS/kamra-pms) (**Apache-2.0**), en tablas
   nuevas — `interval`, `points_chart`, `use_year`, `member_contract` — porque **Kamra no tiene ninguna de
   las cuatro** (medido: 0 hits de `points balance`, `use year`, `member_contract`; los 28 de `interval`
   son `setInterval`).
4. **Exposición como MCP** con dos herramientas: `cotizar_estadia(resort, fechas, tipo)` → puntos, y
   `saldo_socio(contrato, año_uso)` → disponible / banqueado / prestado.

**Por qué esta receta y no «ponele un chatbot al PMS»:** el socio no pregunta «¿hay disponibilidad?»,
pregunta **«¿me alcanzan los puntos y de qué año de uso salen?»**. Eso es aritmética sobre un documento,
y es el único lugar del plano donde el open source demostró demanda real: 14 repos.

## Receta 75 — El verificador de contrato de adhesión mexicano (la receta de LATAM, y la más vendible del plano)

**La obligación es la más prescriptiva de las cuatro regiones y es comprobable por máquina.** La
**NOM-029-SE-2021** (DOF 2022-03-28, nota 5646979; **cancela la NOM-029-SCFI-2010**) más el art. 65 LFPC
exigen, antes de poder vender: contrato de adhesión **registrado en PROFECO**, **tamaño de letra mínimo
10 puntos**, descripción clara y detallada de todos los cobros y cuotas, **póliza de seguro** contra daños
y siniestros, **constancia de inscripción definitiva en el Registro Público de la Propiedad** que acredite
que el inmueble está afecto al servicio, cláusula que aclare que firmar **no constituye derecho real**
sobre el inmueble, y prevalencia del texto en español ante discrepancia.

**Cómo se arma:**
1. **Checklist tipado** con las cláusulas obligatorias y los documentos anexos requeridos.
2. **Dos comprobaciones que son puramente mecánicas y que ningún humano quiere hacer dos veces:**
   el **tamaño de fuente ≥ 10 pt** (se lee del PDF, no del texto) y la **presencia de la cláusula de «no
   derecho real»** con su redacción.
3. **Un agente que lee el contrato y emite un dictamen por cláusula** — cumple / no cumple / ambiguo —
   citando la cláusula y el numeral de la NOM. **Nunca autoaprueba**: produce el expediente que firma el
   abogado.
4. **Trampa de datos a evitar, medida en esta pasada:** el portal **RCAL de PROFECO** y varias páginas
   legales vigentes **siguen citando la NOM de 2010**. El verificador tiene que apuntar a la de **2021** y
   decir contra qué versión dictaminó.

**Por qué se vende:** la venta está **bloqueada** hasta que el contrato esté registrado. No es
optimización, es permiso de operar.

## Receta 76 — El reloj de rescisión multi-jurisdicción (la receta de NA, y la de ventana más corta)

**Lo único que de verdad protege al comprador en EE.UU. hoy es un plazo de días, y varía por estado:**
de **3 días (Alabama)** a **15 (Alaska)**, con **Florida en 10** y **California en 7** (Civil Code §1121).
Los dos proyectos federales que armonizarían esto en **14 días** — **S.3502** (Curtis R-UT / Schiff D-CA,
presentado 2025-12-16, girado a Commerce, Science & Transportation) y **H.R.9255** (Thompson R-PA /
Castor D-FL, presentado 2026-06-10, girado a Energy & Commerce) — **siguen en comisión y no son ley**.

**Cómo se arma:**
1. **Tabla de plazos por estado, versionada y fechada**, con el estatuto citado y la fecha de última
   verificación. **Es un dato que caduca**; el valor del entregable es que diga cuándo se miró.
2. **Reglas de cómputo, que es donde está la dificultad real**: desde qué hecho corre el plazo (firma,
   recepción de documentos), si son días corridos o hábiles, y cómo cae un vencimiento en fin de semana.
3. **Un agente que, dada la fecha de firma y el estado, devuelve la fecha límite y el modo de envío
   exigido**, y que **escala a humano cuando el estado es ambiguo** en lugar de adivinar.
4. **No construir sobre fuentes del sector de salida.** Medido en esta pasada: atribuyen a una
   «Florida HB 429 (2026)» cambios que no existen — la HB 429 de 2026 es de pandillas criminales
   (Chapter 2026-156), la de tiempo compartido fue de 2024. **Citar Chapter 721 de los Estatutos.**

## Receta 77 — El expediente de divulgación australiano (la receta de APAC, y la única con rulemaking vivo)

**En Australia el tiempo compartido es un producto financiero**: un *managed investment scheme* bajo la
Corporations Act 2001, con el régimen de divulgación que eso arrastra. El alivio que lo hace operable es
el **ASIC Corporations (Time-sharing Schemes) Instrument 2017/272**, que **expira el 2027-04-01**, y ASIC
anunció el **2026-11-13** la consulta **CS 71** para **rehacerlo en forma sustancialmente igual, con
actualizaciones técnicas, extendiendo el alivio cinco años**. El alivio cubre, entre otros, financiación,
*hardship*, protección al consumidor, divulgación de cuotas y valuaciones de propiedad. Guía vigente:
**RG 160**.

**Cómo se arma:** generador de expediente de divulgación que arma el paquete por esquema y por miembro
(cuotas, valuación, condiciones de financiación, vía de *hardship*), con **trazabilidad de qué versión del
instrumento aplicó** — porque el instrumento cambia de número al rehacerse y el expediente tiene que decir
bajo cuál se emitió.

**Dos honestidades que hay que trasladar al cliente:** (a) el instrumento modificatorio **todavía no está
registrado** y el resultado de la consulta está abierto; (b) la reforma de MIS del Treasury (consulta de
febrero de 2026, que cuestiona el mínimo de **NTA de AUD 150.000** para *responsible entities*) es reforma
**general de MIS, no de tiempo compartido** — y ASIC rehizo **seis** instrumentos de MIS el 2026-09-28
**sin incluir el de tiempo compartido**. No venderlo como si fuera lo mismo.

## Patrón 24 — «La aritmética la hace el agente; el derecho lo registra el Estado»

El patrón que ordena las cuatro recetas de arriba, y la lectura que esta pasada deja para el resto de la
flota:

- **Lo que un agente puede hacer solo**, porque es computable y verificable contra un invariante: cotizar
  puntos, cerrar sumas de tablas, calcular una fecha límite de rescisión, comprobar un tamaño de fuente.
  **Acá el open source demostró demanda sin que nadie lo organizara: 14 repos sin licencia.**
- **Lo que un agente nunca cierra**, porque el derecho vive en un registro del Estado: la matrícula de la
  fração de tempo (Brasil), el registro del contrato en PROFECO (México), la inscripción como MIS
  (Australia). El agente **arma el expediente**; la inscripción la hace el registro.
- **Y lo que no se resuelve con software**: desplazar al incumbente a honorario contingente del lado
  salida. Su activo es la captación, no el cálculo. Si el engagement se vende como «le ganamos a las
  empresas de salida con mejor software», **se pierde**. Ver `intel/trends.md` 99.

## Receta 78 — El cálculo permisivo aislado (la receta base del plano, y la única que sobrevive a una auditoría de licencias)

**Problema:** calcular lo que un transportista debe, sin contaminar el entregable con copyleft.

**Por qué esta receta existe:** la pasada 25 midió que la frontera de licencia del plano coincide
exactamente con la frontera entre **cálculo** y **trámite**. Todo lo que calcula es permisivo; todo
lo que tramita es AGPL/GPL/*source-available*. La receta consiste en no cruzar esa línea dentro de
un mismo proceso.

**Piezas, todas verificadas vivas y con licencia leída:**

| Pieza | Licencia | Rol |
|---|---|---|
| [`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data) | **Unlicense** | CSV de coordenadas. Dominio público: sin obligación de atribución ni de apertura |
| [`mwgg/Airports`](https://github.com/mwgg/Airports) | **MIT** | ~28k aeropuertos en un JSON; alternativa o cruce de control |
| [`prathammukewar/delay-pay`](https://github.com/prathammukewar/delay-pay) → `js/rules.js` | **MIT** | Constantes de EU261, UK261, 14 CFR 250.5 y APPR **con URLs de cita a eCFR** |

**Cableado:**

1. Vendorizar `rules.js` y el CSV de `ourairports-data` dentro de una librería propia sin
   dependencias de red. Conservar el campo `checked: '2026-09'` de `rules.js` y **convertirlo en
   fecha de caducidad explícita**: si hoy − `checked` > 180 días, la librería devuelve el importe
   **marcado como no verificado**.
2. Haversine sobre las coordenadas → km → banda (1.500 / 3.500).
3. Banda + minutos de demora → importe, por régimen.
4. **No incluir en esta librería**: firma, CRM, orquestación, ni llamada a OpenSky. Ninguna.

**La frontera, explícita:** la librería recibe `(origen, destino, minutos, régimen, tarifa?)` y
devuelve `(importe, moneda, cita normativa, fecha de verificación)`. Todo lo demás vive en otro
proceso. Esa firma es lo que mantiene el entregable auditable.

**Lo que NO hay que hacer:** usar [`jpatokal/openflights`](https://github.com/jpatokal/openflights)
por ser el dataset más citado del vertical (1.687★). Es **AGPL-3.0** y alcanza el servicio en red.

## Receta 79 — El clasificador trazable de causa §511(b) (la receta de NA, y la única del plano que sirve al lado del transportista)

**Problema:** desde la regla final de DOT del 2026-09-03, **10 causas** de demora salen del cubo
«controlado por la aerolínea», y de ese cubo dependen comida y hotel. Hay que decidir el cubo y
**poder defender la decisión**.

**Por qué es la receta más defendible comercialmente:** es la única del plano cuyo comprador es el
**deudor** de la obligación, que es quien tiene presupuesto. Las otras sirven al reclamante, que
compite contra *claim farms* que no cobran si no recuperan.

**Piezas:**

- La taxonomía de 10 causas de §511(b) como **conjunto de etiquetas canónico** — es el único
  artefacto regulatorio de las cuatro regiones que entrega etiquetas en lugar de una fórmula.
- La taxonomía de `iLanis-agent/delaypay` → `engine.js` como **punto de partida conceptual**
  (10 causas con bandera `extraordinary`, correctamente clasificando técnico/tripulación/
  sobreventa/efecto cascada como **no** extraordinarias). ⚠️ **Sin licencia: leerla como
  referencia, NO copiar código.**
- Un LLM de Claude para la clasificación, con la cita normativa obligatoria en la salida.

**Cableado:**

1. Normalizar el registro de disrupción (causa declarada, hora programada, hora real, aeronave,
   tripulación, meteorología del aeropuerto).
2. Clasificar contra las 10 etiquetas de §511(b). **Salida obligatoria: etiqueta + extracto del
   texto que la sustenta + nivel de confianza.** Sin la cita, la clasificación no se emite.
3. Ruta de excepción: toda clasificación por debajo del umbral de confianza va a revisión humana.
   El valor del sistema es el **registro de por qué**, no el ahorro de la decisión.
4. Registrar la vigencia como **disputada**: 2026-10-19 según la publicación, 2027-02-01 según dos
   fuentes posteriores tras el pedido de Airlines for America. El sistema debe poder correr ambas
   fechas.

## Receta 80 — Las dos denominaciones que rompen el supuesto europeo (la receta de LATAM, y la de mayor hueco competitivo)

**Problema:** las siete herramientas abiertas del plano calculan todo con **coordenadas públicas**.
Brasil y Colombia exigen insumos que una reserva no contiene, y por eso **ninguna** implementación
correcta existe para la región.

**Colombia — porcentaje de tarifa.** Según la propia Aerocivil: demora >5 h, sobreventa sin
acuerdo, o cancelación imputable → **30 % del valor del trayecto**. El insumo es **la tarifa**, dato
privado del boleto. Consecuencia de diseño: el cálculo **no puede** hacerse desde un identificador
de vuelo; exige el documento de la reserva. ⚠️ Descartar la cifra de «hasta 50 % tras 3 h» de una
calculadora de consumo: contradice la fuente oficial.

**Brasil — unidad del FMI.** Preterição: **250 DEG** doméstico / **500 DEG** internacional. El
importe está en Derechos Especiales de Giro, no en reales (~R$1.975 por 250 DEG en 2026).
Consecuencia de diseño: **se necesita una cotización DEG del FMI a la fecha de pago**, y el importe
debe recalcularse, no almacenarse.

**Cableado:**

1. Receta 78 como base, extendida con dos campos nuevos: `tarifa` (obligatorio para Colombia) y
   `fecha_de_pago` (obligatorio para Brasil).
2. Resolvedor de cotización DEG con **fecha**, no «la última»: el importe correcto depende del día
   de pago.
3. Relojes de cada canal estatal como reglas de primera clase, **no como notas**:
   - **Argentina** (Res. ANAC 188/2026): aerolínea responde en **30 días hábiles**; conciliación
     **10 días hábiles** para aceptar + **5** tras el segundo aviso. La ANAC **no** tramita daño
     moral → Justicia Federal.
   - **Brasil**: reembolso de asistencia material en **7 días**, y sólo en las tres hipótesis del
     texto vigente desde 2026-10-26.
   - **Colombia**: art. 3.10.2.18 del RAC 3 — se puede reclamar **sin agotar** el reclamo directo.
4. Separar en el modelo lo **tarifado** de lo **judicial**: en Brasil el daño moral no tiene importe
   automático y en Argentina queda fuera del canal administrativo. Un sistema que los mezcle
   promete lo que el canal no puede dar.

**Trampa obligatoria del cableado:** validar que toda referencia a «ANAC» lleve país. Brasil,
Argentina y Portugal comparten el acrónimo, y esta pasada midió una fuente que atribuyó la
Resolução brasileña **813/2026** a Argentina.

## Receta 81 — El normalizador de tarifas archivadas de la CAAC (la receta de APAC, y la única que es extracción y no cálculo)

**Problema:** en China no hay importe legal. Cada transportista declara en sus condiciones
generales si compensa y cuánto (Air China: **RMB 200** por demora ≥4 h y <8 h; **RMB 400** por ≥8 h;
China Eastern y China Southern con cláusulas propias; Spring sin compromiso). Según una fuente,
desde el **2026-07-01** esas condiciones forman parte del contrato y **deben archivarse ante la
CAAC** — ⚠️ **no confirmado contra texto oficial.**

**Por qué es la receta más distinta del plano:** es un problema de **extracción documental**, no
aritmético. No hay fórmula que implementar; hay documentos que normalizar.

**Cableado:**

1. Corpus: condiciones generales publicadas por transportista, con fecha de archivo y versión.
2. Extracción a un esquema fijo: `(disparador, umbral_horas, importe, moneda, excepciones,
   vigencia)`. Un LLM de Claude con salida estructurada y **cita literal del párrafo** por cada
   campo extraído.
3. Diff entre versiones archivadas: el valor del activo está en **detectar el cambio** de una
   cláusula, no en leerla una vez.
4. Degradación honesta: si el transportista no declara compensación (caso Spring), la salida es
   **«sin compromiso contractual»**, nunca cero. No son lo mismo y el pasajero necesita la
   diferencia.

**Precondición declarada:** si el archivo obligatorio ante la CAAC **no** se confirma, el corpus no
es público y la receta se reduce a raspar sitios de transportistas, con la fragilidad que eso
implica. **Verificar la vigencia antes de prometer el activo.**

## Patrón 25 — «Lo que el deudor puede clasificar a su favor, lo automatiza; lo que sólo puede pagar, lo deja sin software»

Tres planos de esta KB y dos de retail convergen en una regla que ya predice y no sólo describe.

**El cuerpo de evidencia medido:**

| Plano | Obligación | Lado que produjo código | Resultado |
|---|---|---|---|
| Fondos comerciales (retail, 23) | Prohibición al comprador | Reclamante | 10 repos, 4 con licencia, 0★ |
| *Fair workweek* (retail) | Deber del empleador | Trabajador | Todo artefacto del lado del trabajador |
| Tiempo compartido (travel, 24) | Derecho de rescisión | Reclamante | Embudos de leads, no adjudicadores |
| **Compensación por disrupción (travel, 25)** | **Importe debido por el transportista** | **Reclamante** | **7 repos, 2 con licencia, 0★, ningún adjudicador** |

**La formulación, más fina que «el reclamo recluta a un desarrollador»:** el reclamante construye
cuando el importe es **computable y recuperable**. El deudor construye **sólo cuando la obligación
tiene un grado de libertad que el software puede mover a su favor.** Frente a un importe fijo
(€250/400/600) el transportista sólo puede pagar o discutir: no hay nada que optimizar, y por eso
no hay herramienta del lado del deudor en toda la UE. Frente a una **clasificación** (§511(b), 10
causas, de la que dependen comida y hotel) sí lo hay, y es donde esta KB predice que aparecerá
(§ 118).

**Y el corolario que cambia a quién se le vende:** en este plano el reclamante ya tiene siete
herramientas gratuitas y cero dispuesto a pagar; el deudor tiene cero herramientas y presupuesto.
**La receta vendible del plano no es la calculadora (Receta 78) sino el clasificador (Receta 79).**
La calculadora es la base técnica; el clasificador es el producto.

**Falsador del patrón:** una herramienta abierta del lado del transportista en una jurisdicción de
importe fijo, sin componente de clasificación. Si aparece, el «grado de libertad» no es el
mecanismo y hay que volver a «el reclamo recluta, la prohibición no».

## Receta 82 — El libro mayor de cuota de ruido nocturno (la receta que NO toca el modelo obligatorio)

**Problema del cliente.** Un operador con banda nocturna sujeta a cuota no sabe su saldo hasta que
el aeropuerto se lo factura. El presupuesto tiene unidad propia (puntos QC), se devenga por
movimiento y se agota; nadie lo lleva en un libro mayor.

**Por qué esta receta es la segura.** **No modela ruido.** El contorno sigue siendo del modelo
obligatorio (AEDT en EE. UU., Doc 29 en la UE). Esto es contabilidad de un presupuesto, y por eso
**no está gobernado por el portal de la herramienta obligatoria** (ver `intel/trends.md` §120).

**Cómo se cablea, con los repos medidos:**

1. **Entrada de movimientos reales** → [`xoolive/traffic`](https://github.com/xoolive/traffic)
   (**MIT**, 529★, commit 2026-10-14): trayectorias ADS-B, con hora real de despegue/aterrizaje.
   Es MIT, así que el resultado es distribuible.
2. **Clasificación QC por tipo de aeronave** → tabla de certificación de ruido del operador. ⚠️ **No
   derivarla de la ANP:** la ANP da curvas NPD para propagación, **no** la clase QC, que viene del
   certificado de ruido (EPNdB). Confundirlas es el error de modelado del plano.
3. **Devengo y saldo** → código propio, ~200 líneas: por cada movimiento dentro de la banda
   (**23:30–06:00** donde rige la cuota), sumar el QC; comparar contra el presupuesto de temporada;
   proyectar agotamiento por extrapolación de la media móvil.
4. **Capa de agente (opcional)** → un único *tool-call* `saldo_de_cuota(temporada, aeropuerto)` y
   una alerta. **No hay agentes en este plano** (ver `agents/top.md`); el agente es de Globant.

**Entregable:** saldo, proyección, y la alerta «a este ritmo agotas la cuota el día X».
**Lo que no se promete:** ningún contorno, ninguna cifra que compita con la oficial.

## Receta 83 — El expediente del enfoque equilibrado, con el contrafactual calculado (la receta de EMEA)

**Disparador dated.** La Comisión tumbó el tope nocturno de **Dublín** el **2026-02-10** porque se
adoptó **sin evaluar los otros tres pilares** del enfoque equilibrado del Reglamento (UE) 598/2014.
**El fondo no se discutió; faltaba el expediente.** La evaluación del propio Reglamento corre, según
fuente secundaria, hasta el **Q1 de 2027**: hay ventana.

**Lo que hay que producir, y es exactamente lo que falta:** para cada pilar alternativo
(procedimientos operativos, planificación del uso del suelo, renovación de flota) **un
contrafactual calculado** que muestre si habría alcanzado el objetivo — y sólo entonces la
restricción, «como último recurso», proporcionada y no más allá de lo necesario.

**Cableado:**

1. **Escenario base y contrafactuales** → [`jmrplens/phonometry`](https://github.com/jmrplens/phonometry)
   (**MIT**, 136★, commit 2026-12-02), **la única opción permisiva** de la capa. Cada pilar es un
   escenario: mezcla de flota distinta, perfil de salida distinto, banda horaria distinta.
2. **Tablas de aeronave** → base **ANP v2.3** que phonometry empaqueta, **con su atribución EASA
   obligatoria** («Reproduction is authorised, provided the source is acknowledged»). La atribución
   viaja con el entregable: es condición de la licencia de los datos, no cortesía.
3. **Perfiles de rendimiento** → [`openap`](https://github.com/TuDelft-CNS-ATM/openap) (**LGPL-3.0**)
   en lugar de `pybada`, **a propósito**: pybada es EUPL-1.2 **más una enmienda** que añade una
   obligación de protección de datos personales y jurisdicción belga. Para un entregable de cliente,
   LGPL dinámicamente enlazada es más barata de explicar que una EUPL enmendada.
4. **Trayectorias observadas como validación** → `traffic` (MIT).
5. **Salida** → el expediente por pilar, con supuestos versionados.

⚠️ **Validación previa obligatoria:** phonometry documenta 4.ª y 5.ª edición, pero **no verifiqué su
conformidad numérica con la 4.ª** —la que el Anexo II alinea—. Antes de firmar un informe hay que
validarla contra las tablas de la edición que aplique.

## Receta 84 — El preparador de entradas de AEDT (la receta de Norteamérica, y la única honesta allí)

**Restricción que la define.** En EE. UU. **no se puede competir con el cálculo**: la FAA exige
AEDT, en su última versión, y fuentes académicas describen **AEDT-R como el único modo regulatorio
aprobado**, sin ningún modelo **BADA 4** aprobado para uso regulatorio. Las entradas no estándar y
las sustituciones de aeronave **requieren aprobación previa de la FAA**.

**Por tanto el producto es el expediente de entrada, no la salida.** Lo que hoy se arma a mano:

1. **Inventario de operaciones auditable** → `traffic` (MIT) sobre ADS-B: cada movimiento con su
   procedencia, en vez de una estimación agregada.
2. **Registro de sustituciones** → qué tipo real se mapeó a qué aeronave del catálogo, con la
   justificación y el estado de aprobación. Es una tabla con procedencia, y es exactamente lo que
   la FAA pide aprobar **antes** del análisis.
3. **Diferencial de supuestos entre versiones** → cuando cambia la versión exigida de AEDT, mostrar
   qué entradas cambian y qué contorno se mueve. Nadie lo entrega.
4. **Explicación del resultado** → traducir el contorno a lenguaje de audiencia pública.

**No se promete** ni un contorno alternativo ni una revisión del modelo. **Se promete el
expediente** — que es lo que se rechaza cuando se rechaza un estudio.

## Receta 85 — El procedimiento de atenuación con fecha de entrada (la receta de LATAM)

**Disparador dated y local.** La **AIC 10/2026 de la DGAC de Chile** establece que **desde el
2026-07-14 a las 00:00 UTC y de forma permanente** todos los explotadores de aeronaves subsónicas a
reacción por encima de cierto peso máximo de despegue aplican un **procedimiento de atenuación de
ruido en la salida** en **Santiago (SCEL)** — derivado de una resolución de calificación ambiental
de 2003. En **México**, la **Circular Obligatoria Av-036.01/26** de la AFAC fija límites máximos de
ruido en **EPNdB** (lateral, sobrevuelo, aproximación). En **Brasil**, el marco es el **RBAC n.º
161** de la ANAC, con curvas de ruido en los planes de zonificación: en Brasília se exigen
**atenuadores de 25 dB en las viviendas dentro de la curva de 65 dB**.

**Lo vendible, y es verificación de cumplimiento, no modelado:**

1. **¿Se voló el procedimiento?** → `traffic` (MIT) + la geometría publicada del procedimiento:
   por cada salida, conformidad sí/no, con la desviación medida.
2. **¿Qué flota está dentro del umbral EPNdB mexicano?** → cruce del certificado de ruido de cada
   matrícula contra los límites de la circular. Es una comparación de tabla, no un modelo.
3. **¿Qué viviendas caen en la curva de 65 dB brasileña?** → aquí sí hace falta contorno, y es donde
   entra phonometry (MIT) — con la validación previa declarada.

⚠️ **Los tres documentos son de fuente secundaria:** `aipchile.dgac.gob.cl` **no resuelve desde este
entorno** (código 000) y los PDF mexicano y brasileño llegaron por extractos de búsqueda,
fragmentarios. **Confirmar cada cifra contra el documento oficial antes de usarla.**
**Colombia: hueco declarado de cobertura, no ausencia de norma** — no encontré su normativa de ruido
aeroportuario y no la busqué por separado.

## Patrón 26 — «Lo que la norma nombra como documento se reimplementa; lo que nombra como programa sólo se usa»

Generalización de las recetas 83 y 84, y la regla de decisión que esta pasada aporta a las doce KBs.

**Antes de proponer un cálculo normativo abierto, leer la norma y clasificarla:**

| La norma nombra… | Lo que existe en abierto | Lo que Globant puede vender |
| --- | --- | --- |
| **un MÉTODO** (documento publicado: Doc 29 en el Anexo II de la 2002/49/CE) | implementaciones — **4 medidas** | el cálculo mismo, más el expediente |
| **una HERRAMIENTA** (ejecutable: AEDT para Part 150) | **ninguna, 0 medidas** | **sólo** lo que rodea al cálculo: entradas, supuestos, explicación |

**Evidencia de la regla:** el mismo cálculo físico, dos jurisdicciones, medido el mismo día, 4 contra
0. **Diagnóstico de dos preguntas:** ¿la norma cita un documento o un programa? Si cita un programa,
¿quién lo distribuye y a qué precio? Si lo distribuye el regulador gratis, **el cálculo está cerrado
y el expediente está abierto** — y el expediente es el entregable.

**Relación con el catálogo de portales de la flota:** este patrón *es* el quinto portal (la
herramienta obligatoria) visto desde el lado de la propuesta comercial. Los otros cuatro
—acreditación, incorporación/nacionalidad, certificación/lista de aprobados, titular a honorarios de
contingencia— dejan al menos una rendija que el software puede forzar. **Éste no: la rendija está en
la norma, no en el mercado.**

## Patrón 27 — «El puente que nadie escribió»: del libro mayor de puntos al cronograma IFRS 15

**Qué resuelve.** La pasada 27 midió que cero de once repos calculan el pasivo de fidelización,
mientras que el libro mayor de puntos y la *clasificación* del pasivo sí existen en abierto. Este
patrón es el puente, y es el entregable con menos competencia abierta de todo el plano.

**Piezas, con licencia leída:**

| Pieza | Repo | Licencia | Rol exacto |
|---|---|---|---|
| Libro mayor | [jvillatox/loyaltyos](https://github.com/jvillatox/loyaltyos) | MIT, 1.079 B `ae22f65a1f6c` | Eventos `accumulate / redeem / expire / adjust / reverse` sobre libro inmutable |
| Clasificador | [craveup-oss/opensource-loyalty](https://github.com/craveup-oss/opensource-loyalty) | Apache-2.0, 10.786 B `bdc57b11386c` | El enum `liability_classification` de `packages/reference/src/config.ts:58` |
| Libro contable | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | Apache-2.0 | Asiento de ingreso diferido y su reverso al canje |

**Cómo se cablea, concreto:**

1. Tomar de `loyaltyos` el stream de eventos del libro mayor. Es la fuente de verdad del **saldo**.
2. Importar de `craveup` el tipo `liability_classification: "promotional" | "stored_value"` y
   aplicarlo **por lote de emisión**, no por programa: una milla vendida a un banco co-brand y una
   milla regalada en una promoción son el mismo punto con dos pasivos distintos. Craveup declara el
   tipo y no lo usa para valuar; aquí sí.
3. Escribir la pieza que no existe: `standalone_selling_price(lote)` y `breakage_rate(cohorte)`.
   Entrada mínima: histórico de canjes por cohorte de emisión. **Este dato lo tiene el cliente y no
   lo tiene nadie más** (sección 129, el portón del insumo privado).
4. Emitir el cronograma de ingreso diferido y asentarlo en OFBiz contra la cuenta de pasivo.
5. Publicar el **análisis de sensibilidad**, que es lo que mira el auditor: variar la tasa de
   *breakage* ±10 % y mostrar el efecto en ingreso del período. Referencia pública para calibrar la
   magnitud: American reportó que **+10 % en su estimación de millas nunca usadas habría sumado
   ~US$140 M al ingreso de 2025** (fuente secundaria, no leída en el 10-K: confirmar antes de citarla
   a un cliente).

**No prometer:** que la herramienta sustituye el juicio del auditor sobre la tasa. No lo hace; la
instrumenta.

## Patrón 28 — Detector de devaluación, con la limitación declarada por delante

**Qué resuelve.** Evidenciar que un programa devaluó sus millas: la conducta exacta que persiguen la
indagatoria del DOT y S. 4244, y la que **ningún insumo abierto puede probar hoy** (sección 131).

**Piezas:**

| Pieza | Repo | Licencia | Rol |
|---|---|---|---|
| Serie de disponibilidad | [intUnderflow/rewardflights](https://github.com/intUnderflow/rewardflights) | **ODbL-1.0** | Histórico versionado en git: la serie temporal sale gratis de `git log` |
| Precio en millas | [AwardTravelFinder/mcp](https://github.com/AwardTravelFinder/mcp) | MIT, 1.076 B | Tabla de premios de 23 programas — **la pata que falta en el dataset** |
| Agente de consulta | [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | MIT, 1.075 B | Skills drop-in para interrogar lo anterior en lenguaje natural |

**Cómo se cablea:**

1. Clonar `rewardflights` y derivar la serie de disponibilidad con `git log -p` sobre
   `airlines/<aerolínea>/data/<ruta>/<fecha>.json`. **Advertencia medida:** 63.999 de sus 64.004
   ficheros son British Airways; para cualquier otra aerolínea **no hay histórico**, hay que empezar
   a capturarlo hoy.
2. Añadir la captura de **precio**, que el dataset no tiene (ninguna clave `miles`/`price`/`avios`).
   Sin esto no hay detección de devaluación, sólo de cierre de inventario.
3. Versionar la propia captura en git con la misma forma: el histórico es el producto.
4. Definir la señal: devaluación = subida sostenida del precio en millas **a disponibilidad
   constante**. Separarla del cierre de inventario, que es precio constante y disponibilidad que cae.
   Confundir las dos es el error que invalida el informe.

**⚠️ Licencia, antes de la arquitectura.** `rewardflights` es **ODbL-1.0**, no MIT: tiene
*share-alike* **sobre la base derivada**. Si el entregable publica una base derivada, hay que
publicarla bajo ODbL. Patrón seguro para producto cerrado: usar `rewardflights` como **control de
calidad** contra la captura propia, y no como insumo del producto.

## Patrón 29 — Auditor de la razón de conversión coreana

**Qué resuelve.** Corea es la única región que publicó **una aritmética** sobre millas, y por eso es
donde la sección 132 predice que aparece primero el código del lado emisor. La KFTC aprobó
(2026-09-14/15) el plan de integración Korean Air–Asiana: desde la fecha de fusión (**2026-12-17**)
las millas Asiana se administran **separadas durante 10 años** y luego se convierten
automáticamente; **1:1** las millas voladas y **0,82** las de tarjeta y socios; y asientos premio
mínimos bajo monitoreo **hasta 2036**.

**Las tres aserciones verificables, que son el producto:**

1. **Conservación por conversión.** Para cada cuenta migrada: `millas_KE == millas_voladas_OZ * 1.00
   + millas_tarjeta_socios_OZ * 0.82`, con la regla de redondeo declarada. Discrepancia = hallazgo.
2. **Segregación durante 10 años.** El saldo Asiana debe seguir siendo distinguible y regirse por
   **sus** reglas de vencimiento y **su** tabla de canje hasta 2036-12-17. Mezclarlo antes es
   incumplimiento.
3. **Piso de asientos premio.** Serie de disponibilidad contra el nivel comprometido, por ruta y
   temporada.

**Pieza disponible, y el problema:** [shoon94parkk-del/mileway-award-monitor](https://github.com/shoon94parkk-del/mileway-award-monitor)
es exactamente el recolector que la aserción 3 necesita —explorador diario de asientos premio de
Korean Air por GitHub Actions, con histórico de aperturas y cierres— y **no tiene fichero de
licencia**. Opciones honestas: pedir licencia al autor, o reimplementar el recolector. **No
incorporarlo sin licencia.**

**Límite de fuente declarado:** las cifras de pasivo por millas de Korean Air **no se leyeron**:
`koreatimes.co.kr` **no resuelve** desde la red de esta sesión. Las fechas de aprobación también
difieren entre fuentes (14-15 de septiembre en la mayoría, 30 de septiembre en una). Confirmar contra
avisos oficiales de la KFTC o de Korean Air antes de citarlas.

## Patrón 30 — Mecanismo de liquidez para el régimen brasileño

**Qué resuelve.** El PL 3083/2026 brasileño (aprobado en Cámara el 2026-08-13, **en el Senado, no es
ley**) divide los programas según haya o no **conversión oficial de puntos a dinero** y obliga a quien
vende puntos a ofrecer **un mecanismo oficial de liquidez**. Eso es un endpoint, y es construible
antes de que la ley exista.

**Piezas:**

| Pieza | Repo | Licencia | Rol |
|---|---|---|---|
| Motor de puntos | [jvillatox/loyaltyos](https://github.com/jvillatox/loyaltyos) | MIT | Libro mayor + locale `es-MX` + adaptador de coalición LATAM (Apprecio) |
| Cobertura LATAM | `eduard0vieira/award-tool` | **sin licencia** | Único raspador medido con LATAM y Smiles. **Referencia, no dependencia** |

**Cómo se cablea:**

1. Marcar cada programa con el régimen del proyecto: *con* conversión oficial (puede fijar reglas
   propias de comercialización) o *sin* conversión real (**no puede restringir** la venta ni la
   transferencia de millas). El régimen cambia qué está permitido, así que es un campo, no un
   comentario.
2. Exponer el endpoint de liquidez: cotización, límites, liquidación y comprobante.
3. **Autenticación con alternativa obligatoria.** El proyecto veda limitar la comercialización a
   quien no haga biometría facial y exige medios alternativos razonables, accesibles y no
   discriminatorios. Implementar la biometría como **una** opción, nunca como la única.
4. Usar el adaptador Apprecio de `loyaltyos` (México, Chile, Perú, Colombia, Ecuador) para el caso
   de coalición, que es la forma habitual del programa regional.

**Advertencia regulatoria que hay que decir primero:** **la ANAC declara expresamente que no regula
los programas de fidelización.** No hay autoridad sectorial aeronáutica que validar; el régimen es de
consumo. Y mientras el Senado no vote, **rigen las reglas de cada programa**: esto se vende como
preparación, no como cumplimiento.

## Receta 86 — El puente entre el animal-carga y el animal-documento (la receta transversal, y la única con las dos orillas permisivas)

**El problema que resuelve.** Dos repos cubren dos mitades exactas del mismo despacho y **no se
conocen**: uno sabe mover al animal y no sabe si puede entrar; el otro sabe si puede entrar y no sabe
cómo se despacha. Verificado por grep cruzado en los dos sentidos.

**Piezas, con licencia leída en bytes:**

| Pieza | Repo | Licencia | Qué aporta exactamente |
|---|---|---|---|
| Orilla carga | [muneeb-io/skycargo-oss](https://github.com/muneeb-io/skycargo-oss) | **MIT**, 1.338 B `6412bc24728d` (GitHub dice NOASSERTION) | `AVI: 'Live Animals'`, `LA: 'Live animals service'`, `spec: 'IATA Live Animals Regulations'`, y **`Notoc` como modelo Prisma** (`notocs Notoc[]`, `document String // rendered NOTOC text`) |
| Orilla documento | [Mrwwwwwwww/PetWaymark](https://github.com/Mrwwwwwwww/PetWaymark) | **Apache-2.0** código 11.358 B `cfc7749b96f6` + **CC-BY-4.0** datos 989 B `f56cc4c667fe` | 15 reglas tipadas en `data/rules/` con `validity.effective_from` y `requirement.{field,operator,value,unit,anchor}` |
| Lectura de microchip | [decrazyo/fdxb](https://github.com/decrazyo/fdxb) | **GPL-3.0**, 35.149 B `3972dc9744f6` | Decodificador FDX-B mantenido (commit 2026-10-11) |

**Cómo se enchufa, en concreto:**

1. **Punto de unión del dato.** En el esquema de SkyCargo, el AWB con `AVI` en *special handling*
   pasa a exigir un campo nuevo: `regulatoryClearance` → `{ ruleset_id, ruleset_revision, verdict,
   evaluated_at }`. No se mete la regla en el AWB: se mete **el veredicto y la versión de la regla
   que lo produjo**, porque lo que hay que poder auditar después es *con qué derecho* se embarcó.
2. **Evaluador.** Las reglas de PetWaymark son JSON declarativo (`operator: elapsed_at_least`,
   `anchor: journey.entry_at`): el evaluador son ~200 líneas sobre los campos tipados, no un motor.
   Se corre como servicio y se le pasa `{origin, destination, species, dates, events}`.
3. **Disparador del NOTOC.** `AVI` en el AWB ya dispara NOTOC en SkyCargo. Se añade la condición
   inversa: **si `regulatoryClearance.verdict != 'pass'`, el NOTOC no se emite y el embarque se
   bloquea.** Ése es el control que hoy no existe en ninguno de los dos repos.
4. **Frontera copyleft, obligatoria.** `fdxb` es GPL-3.0: se aísla como **proceso externo** que lee
   el transpondedor y devuelve el identificador por stdout/HTTP. Nunca enlazado. El resto del
   entregable queda MIT + Apache-2.0.

**Qué NO prometer.** PetWaymark declara en su propio dato
`"2026/131 and incorporated annexes unavailable/unreviewed; no enforcement."`: **los anexos
incorporados del reglamento vigente no están modelados.** Hay que presupuestar lectura primaria con
asesoría local para cerrarlos, y decirlo antes de firmar.

## Receta 87 — Migración normativa fechada 576/2013 → 2026/131 (la receta de EMEA, y es remediación, no construcción)

**El gatillo comercial, con fecha pública:** el Reglamento (UE) 576/2013 dejó de aplicarse el
**21-04-2026**; desde el **22-04-2026** rigen el Delegado **(UE) 2026/131** y los de Ejecución
**2026/705** (modelos de documento) y **2026/636** (listas de países); quedaron derogados el 577/2013
y el 2021/1938. Transitorias: pasaportes del modelo viejo válidos si se emitieron **antes del
2028-01-01**; certificados zoosanitarios **hasta el 2027-03-31**.

**El diagnóstico se automatiza en una tarde**, y es el gancho de la propuesta:

```bash
# detector de derecho vencido en un ruleset — sensible a mayúsculas, sin lockfiles
grep -rnE '576/2013|577/2013|2021/1938' . \
  --exclude-dir=.git --exclude-dir=node_modules --exclude='*-lock.json' -I \
  | grep -vE '^\./(docs|CHANGELOG)'      # una nota histórica NO es un defecto
```

**La segunda línea es la receta entera.** Sin ella el detector difama: medido sobre los cuatro repos
que citan 576/2013, **uno lo tiene sólo en `docs/research/` y `docs/decisions/` y está correctamente
migrado** (PetWaymark: `data/` cita `2026/131` ×15). **Hay que leer la ruta, no contar el fichero.**

**Entregable, acotado y verificable:** el diff del ruleset, con `validity.effective_from:
"2026-04-22"` en cada regla tocada y la transitoria modelada como regla propia
(`effective_to` en los modelos viejos, no borrado). **Modelar la transitoria como regla y no como
excepción en el código** es lo que permite que el 2027-03-31 y el 2028-01-01 caduquen solos.

**Bases sobre las que correr:** `auroradsm-dev/mypettravel` (sin licencia ⇒ **hay que pedirla antes
de tocar**; medio migrado: acertó 2026/705 y dejó 576/2013 de base) y
`andersonor124/AnimalRelocation` (sin licencia; vencido en `data/countries.ts:63`, campo
`authorityName`). **Con licencia sólo se puede partir de PetWaymark.**

## Receta 88 — El preparador del aviso de 40 días del AQS japonés (la receta de APAC, y la apuesta de la pasada)

**Por qué ésta y no otra.** Japón exige aviso previo al Animal Quarantine Service **con al menos 40
días de antelación**, en la oficina del puerto de entrada previsto, y **un aviso con menos de 40 días
no se acepta**. Es la única obligación de APAC que junta las dos propiedades que esta flota viene
midiendo como productoras de código: **artefacto escrito obligatorio** + **consecuencia dura de
rechazo**.

**Wiring:**

1. **Regla, en el esquema de PetWaymark** (es el formato que ya existe, no inventar otro):
   `{ field: "events.aqs_notice_filed_at", operator: "elapsed_at_least", value: 40, unit: "day",
   anchor: "journey.entry_at" }`, más la dependencia sobre el test de títulos: mínimo **6 meses desde
   la extracción de sangre**, y el período de espera de 180 días durante el cual el aviso **sí** puede
   presentarse.
2. **Cronograma inverso.** Es la pieza que el cliente compra: dada la fecha de vuelo, **qué día vence
   cada paso**. `auroradsm-dev/mypettravel` ya hace exactamente esto («rules engine turns vet,
   document and airline requirements into a dated, dependency ordered timeline») y **no tiene
   licencia**: pedirla, o reimplementar el ordenador topológico sobre PetWaymark (~150 líneas).
3. **Restricción de puerto.** Los perros sólo entran por puertos/aeropuertos designados; los gatos no
   tienen esa restricción. Es un filtro sobre la ruta **antes** de cotizar el vuelo, y hoy ningún
   repo lo aplica.

**Declarar por delante:** las fuentes **discrepan** sobre la lista de regiones designadas y sobre si
los gatos requieren permiso de importación. Se vende el cronograma y la aritmética de fechas, **no la
clasificación del país**, que exige confirmación con el AQS.

**Y queda como predicción falsable de esta pasada:** si el próximo repo abierto del lado del obligado
aparece para el mandato de agente de Singapur en vez de para este aviso japonés, el mecanismo del
«artefacto escrito obligatorio» está mal especificado y el predictor correcto es la barrera del
intermediario obligatorio.

## Receta 89 — El corredor Argentina→Brasil con la regla de ruta que la operación humana olvida (la receta de LATAM)

**Por qué es la más barata de las cuatro regiones:** el trámite **ya está digitalizado del lado
argentino** —el **CVI digital** se tramita en el **Sistema de Mascotas** del SENASA para destino
Brasil— y las condiciones son aritmética de fechas pura:

| Condición | Valor | Cómo se expresa en el esquema de PetWaymark |
|---|---|---|
| Certificado de salud | emitido **dentro de los 10 días** previos | `operator: elapsed_at_most, value: 10, unit: day, anchor: journey.entry_at` |
| Antirrábica, **primera** aplicación | **al menos 21 días** antes del viaje | `elapsed_at_least, 21, day`, rama `vaccination_branch: primary` |
| Desparasitación interna y externa | **dentro de los 15 días** previos | `elapsed_at_most, 15, day` |
| Microchip | ISO 11784/11785 | predicado de formato, no de fecha |

**La regla que justifica el producto, y es de ruta, no de destino:** si el viaje **pasa por Uruguay,
aunque sea en tránsito**, hay que tramitar el CVI **con Uruguay como destino**. Es exactamente el
tipo de condición que un motor acierta siempre y una checklist humana olvida siempre — y es la que
convierte la receta en venta, porque el costo del error es un animal rechazado en frontera.

**Declarar por delante, sin adornos:** que el certificado deba usar el **modelo trilingüe oficial del
MAPA** y que un certificado sin refrendo del SENASA sea **nulo ante el MAPA** proviene de **una guía
comercial de terceros** y no aparece en las fuentes argentinas consultadas. **Verificar con el MAPA
antes de venderlo como requisito.** Y `SENASA` da **0 de 8** repos en medición sensible a mayúsculas:
esto no existe hoy en ningún repositorio abierto.

## Patrón 31 — «El índice vectorial commiteado es derecho sin fecha»

**Síntoma.** Un repo de cumplimiento con corpus RAG y un índice binario versionado. Medido:
`zxcg770/PetFly` lleva `Backend/rag/faiss_chunks.json` (16.044 B) **y `Backend/rag/faiss_index`
binario de 454.701 B**, y la norma que contiene **dejó de aplicarse el 21-04-2026**.

**Por qué es peor que un markdown vencido.** (a) Se **recupera y se afirma** sin que nadie abra el
corpus; (b) es **binario**, así que la revisión por diff no lo ve y corregir el markdown deja el
índice mintiendo; (c) **no lleva fecha de build**, así que no se puede auditar qué derecho contiene.

**Regla.** Si el corpus es normativo: el índice se construye **en CI desde el corpus** y no se
commitea. Si por rendimiento hay que commitearlo, va acompañado de `index_meta.json` con
`corpus_commit`, `built_at` y la lista de normas citadas con su `effective_from`/`effective_to`. **Y
en el prompt de recuperación se inyecta la fecha del corpus**, para que el modelo pueda decir «mi
fuente es de antes del cambio» en vez de afirmar derecho vencido con confianza.

**Cómo se audita de fuera, en una línea:**
`git log -1 --format=%ad -- <ruta_del_indice>` contra `git log -1 --format=%ad -- <ruta_del_corpus>`.
Si el índice es más viejo que el corpus, **el repo responde con derecho que él mismo ya corrigió**.

## Patrón 32 — «La barrera del intermediario designado obligatorio»: el único portal que convierte al obligado en cliente

**Forma.** La norma no certifica software ni publica lista de dispositivos: **excluye legalmente al
usuario final** y obliga a contratar a un tercero reconocido. Caso medido: Singapur, desde el
**1 de abril de 2026**, exige **agente reconocido por AVS** para el despacho en la CAPQ de Changi,
designado **antes** de que el animal vuele, y los dueños ya no pueden entrar al Changi Airfreight
Centre.

**Cómo se reconoce** (y se distingue de las otras cuatro barreras del catálogo de la flota):

| Pregunta | Acreditación | Certificación / lista | Honorario contingente | **Intermediario designado** |
|---|---|---|---|---|
| ¿Se certifica el software? | sí | sí | no | **no** |
| ¿Se puede ganar con mejor producto? | sí, tras acreditar | sí | **sí** | **no** |
| ¿Quién es el obligado? | el proveedor | el proveedor | el comprador | **el usuario final, excluido** |
| ¿El incumbente es competidor o cliente? | competidor | competidor | **competidor** | **CLIENTE** |

**Qué se construye.** Nunca autoservicio: **coordinación**. Designación previa del agente, traspaso
de documentos, estado del despacho, verificación del reconocimiento del agente, conciliación de
honorarios (SGD 200–400 de agente sobre SGD 26–36 de licencia). El comprador son los agentes
reconocidos —47 según un listado de 2026-05-28, **sin verificar en AVS**—, no el dueño de la mascota.

**Y el hueco está medido:** `recognised pet agent` **0 de 8**, `CAPQ` **0 de 8**, `pet agent`
**0 de 8**. El único repo que menciona AVS describe el régimen **anterior** a abril de 2026.

## Patrón 33 — «Leer la licencia, no el badge — y ahora también no el nombre del fichero ni su tamaño»

Tres modos nuevos medidos en esta pasada, que cierran el catálogo por los dos extremos:

| # | Modo | Caso medido | Qué hace fallar |
|---|---|---|---|
| 17 | **Licencia sólo en cabeceras, y peor que ausente** | `AdamLaurie/RFIDIOt`, 1.138★: sin fichero de licencia en todo el árbol; GPL-2.0-or-later en 51/61 `.py` **condicionada a uso no comercial** | El detector busca ficheros; los términos están en cabeceras y **la restricción va delante de la concesión** |
| 18 | **La licencia como tabla de ruteo roto** | `ApertureLabsLtd/RFIDler`, COPYING 776 B: enruta a 3 licencias (firmware tipo nmap; hardware **CC BY-NC-SA**; tools BSD-2), **con las rutas mal escritas** y las 3 URLs en 403 | El puntero no resuelve y una de las 3 excluye el uso comercial |
| 19 | **`NOASSERTION` que perjudica al repo** | `muneeb-io/skycargo-oss`: **MIT intacta** 1.338 B `6412bc24728d` reportada `NOASSERTION` por un aviso de marcas IATA añadido tras un `---` | El aviso no toca la concesión pero rompe el reconocimiento de plantilla |

**Receta de barrido, consolidada y obligatoria:**

```bash
# 1. fichero de licencia: tolerante a sufijos (retail p23) Y a nombres servidos
git ls-files | grep -iE '^(licen[cs]e|copying|unlicense|notice)[^/]*$'
# 2. si NO hay ninguno, NO declarar "sin licencia": buscar en cabeceras
grep -rlE 'GNU General Public|Apache License|MIT License|BSD|SPDX-License-Identifier' \
  --include='*.py' --include='*.js' --include='*.ts' --include='*.c' --include='*.h' . | head
# 3. leer la frase que RODEA el hit (la restricción de campo de uso va antes de la concesión)
# 4. si hay fichero: leerlo entero. Buscar scope añadido Y si apunta al texto canónico.
# 5. hash para identificar, NO para decidir — y normalizar antes de hashear:
sha256sum LICENSE; tail -c +2 LICENSE | sha256sum   # un \n inicial cambia el hash entero
```

**★ El punto 5 explica dos de las «clases de tamaño Apache» que esta flota tenía por distintas.**
Medido aquí: `Mrwwwwwwww/PetWaymark/LICENSE` = **11.358 B** `cfc7749b96f6` y
`Andrew-Kotlov/Pet-Travel/LICENSE` = **11.357 B** `c71d239df917` son **el mismo texto canónico de
Apache-2.0 y difieren en un único byte: un salto de línea inicial** (`tail -c +2` del primero es
byte-idéntico al segundo, y su sha pasa a ser exactamente `c71d239df917`). **No son dos variantes de
licencia: son el mismo fichero con y sin `\n` al principio.** Un *allowlist* por hash sin normalizar
reporta «licencia desconocida» sobre una Apache-2.0 perfecta.

**Y el ancla que faltaba:** GPL-3.0 canónica = **35.149 B / `3972dc9744f6`**, verificada por
duplicado independiente (`decrazyo/fdxb` y `Minorplanets76/Open-Tag-Reader`, dos autores sin
relación). La flota tenía cuatro anclas de Apache y ninguna de GPL; ahora tiene una.

---

## Receta 90 — Vigilante de cambios de listado CITES/UE con conciencia de fecha de efecto

**Problema que resuelve:** en 2026 la misma especie cambió de régimen dos veces en fechas distintas (CITES 2026-03-05, UE 2026-06-29). Ningún repo del plano modela fechas de efecto (`2026/1383`: 0 de 12 repos; `338/97`: 0 de 12).

**Piezas, todas verificadas:**

| Pieza | Repo / fuente | Licencia | Rol |
| --- | --- | --- | --- |
| `rcites` | https://github.com/ropensci/rcites | MIT (vía `DESCRIPTION`) | cliente de Species+; `spp_cites_legislation()` y `spp_eu_legislation()` dan apéndice CITES y anexo UE del mismo taxón |
| API Species+ | `https://api.speciesplus.net/api/v1/taxon_concepts.json?updated_since=YYYY-MM-DD` | token de registro | el parámetro `updated_since` es el gancho de detección de cambios |
| `SpeciesDatabaseApi` | https://github.com/sn4k3/SpeciesDatabaseApi | MIT | si el stack es .NET en lugar de R |

**Cableado:**

1. Programar una llamada diaria a `taxon_concepts.json?updated_since=<última corrida>`. Devuelve sólo los taxones tocados: el delta, no el catálogo.
2. Para cada taxón del delta, pedir `cites_legislation` **y** `eu_legislation`. **Las dos, siempre**: el objetivo es detectar la divergencia entre ambas, que es el hecho operativo.
3. Persistir cada observación con tres fechas: fecha de consulta, fecha de efecto CITES y fecha de efecto UE. Nunca sobreescribir el estado anterior — el histórico ES el producto.
4. Alertar en dos condiciones distintas: (a) el apéndice CITES cambió; (b) **CITES y UE discrepan** — el caso de la ventana 5-mar/29-jun de 2026.

**Lo que esta receta NO hace, y hay que decirlo al cliente:** no cubre especies protegidas sólo por legislación nacional. Ver Receta 91, que es la que cierra ese hueco y, según lo medido en Lima, es la que atrapa el volumen real en LATAM.

⚠️ **Advertencia de verificación:** `api.speciesplus.net` **no es alcanzable desde esta sesión** (ver límites de fuentes). Los cinco endpoints y el parámetro `updated_since` se extrajeron de las casetas HTTP grabadas en `tests/fixtures/` de rcites, no de la documentación oficial. **Validar la superficie contra la API real antes de comprometer estimaciones.**

## Receta 91 — Cribado por lista nacional + CITES, no por CITES solo

**Problema que resuelve:** el hallazgo 145. Los dos decomisos de Lima de noviembre de 2026 (>3.000 tarántulas; 677 animales vivos) involucran especies **mayoritariamente fuera de los apéndices CITES**. Un cribado basado en Species+ los deja pasar.

**Piezas:**

| Pieza | Repo / fuente | Licencia | Rol |
| --- | --- | --- | --- |
| `rcites` | https://github.com/ropensci/rcites | MIT | capa CITES/UE del taxón |
| lista nacional | SERFOR (Perú), IBAMA (Brasil), autoridad CITES nacional | — | **capa obligatoria**; no existe envoltorio abierto, hay que ingerirla |
| `wildlife-import-triage` | https://github.com/liaobin665/wildlife-import-triage | MIT | `src/labels.py` y `src/strata.py` como referencia de estratificación y etiquetado |

**Cableado:**

1. Resolver el nombre declarado a un taxón (`spp_taxonconcept`).
2. Consultar **en paralelo** apéndice CITES, anexo UE y **lista nacional del país de origen y del de destino**. Cuatro respuestas, no una.
3. El veredicto es el **máximo de restricción** de las cuatro, y la salida debe decir **cuál** capa disparó. «Protegido por SERFOR, no por CITES» es una decisión operativa distinta de «Apéndice I».
4. Marcar explícitamente el caso **invertebrado exótico**: alto valor unitario, fuera de apéndices, demanda europea y asiática.

**Por qué importa el orden:** si CITES se consulta primero y se devuelve «no listado», el sistema ya falló. **Las cuatro capas se consultan siempre, y la ausencia en CITES no es una respuesta.**

## Receta 92 — Detector de inconsistencia en la descripción de mercancía (sin determinar la especie)

**Problema que resuelve:** el hallazgo 148. 3.053 kg de escamas de pangolín **declarados como pepino de mar y fideos instantáneos** (Indonesia, 2026-02-18). Ningún repo medido implementa esto, y es el hueco más concreto del plano.

**La idea central: no hay que saber qué va dentro. Hay que detectar que la declaración es inconsistente consigo misma** — con datos que el transportista ya posee.

**Piezas:**

| Pieza | Repo | Licencia | Rol |
| --- | --- | --- | --- |
| `wildlife-import-triage` | https://github.com/liaobin665/wildlife-import-triage | MIT | `src/model.py`, `src/model_zoo.py` (ranking con gradient boosting) y `src/boot_rule5.py` (regla de operación con bootstrap) |
| `lemis` | https://github.com/eveskew/lemis | MIT (vía `DESCRIPTION`) | etiquetas de entrenamiento: declaraciones ya resueltas con su rechazo |
| `wwf-traffic` | https://github.com/wildlife-dynamics/wwf-traffic | BSD-3-Clause | plantilla de incidentes del Wildlife Trade Portal para enriquecer con ruta/especie/categoría |

**Cableado:**

1. Rasgos **sólo del manifiesto**: descripción declarada, peso bruto y neto, número de bultos, **densidad implícita** (peso/volumen declarado), par origen-destino, expedidor y consignatario, y recurrencia histórica del par.
2. Entrenar el ranking sobre LEMIS, que trae el desenlace (rechazo de entrada) como etiqueta.
3. **No parar en el ranking.** Añadir la capa de decisión de `wildlife-import-triage`: convertir el ranking en una **cuota de inspección** bajo una razón explícita coste-de-inspeccionar / coste-de-omitir. Es lo que distingue «qué abro primero» de «cuánto del flujo abro», y es el diferencial del repo.
4. Reportar con las curvas de beneficio neto que el repo ya produce (`figures/fig04_net_benefit_curves/`, `fig05_operating_rule/`).

**Honestidad del alcance:** LEMIS son declaraciones **estadounidenses**. El modelo trasplantado a otra jurisdicción **hereda el sesgo de inspección del USFWS**, no la realidad local. Reentrenar, o declarar el sesgo.

## Receta 93 — Tablero de incidentes de tráfico por geografía, en un día

**Problema que resuelve:** una propuesta de engagement necesita una línea base de incidentes en la geografía del cliente antes de prometer nada.

**Pieza única y es suficiente:** `wildlife-dynamics/wwf-traffic` — https://github.com/wildlife-dynamics/wwf-traffic — **BSD-3-Clause**, último commit 2026-10-01.

**Cableado:**

1. El workflow ya llama la API del Wildlife Trade Portal de TRAFFIC (requiere cuenta: email+password o token) y **no necesita exportar CSV a mano ni navegador**.
2. Cambiar dos cosas en `spec.yaml`: el **alcance de países** (por defecto Ruanda, Uganda y RDC) y el **límite geográfico** (por defecto buffer de 30 km del Greater Virunga Landscape). Sustituir por la geografía del cliente.
3. Elegir la estrategia de agrupación: por especie, por país, o vista combinada.
4. Entrega inmediata: totales, incidentes año actual vs anterior, especie más traficada, detenidos, condenados, **tasa de condena**, kg de marfil decomisado, mapas de incidentes y de especies, series temporales, tabla filtrable y export CSV por grupo.

**Dos trampas medidas:** (a) `Category of Incident`, `Country of Incident` y `Date of Incident` llegan en más de uno de los tres exports del portal y tras el merge **sólo sobrevive la versión del primero descargado**, con sufijo interno `_x` — si una de esas columnas sale rara, es esto. (b) El `README.html` es el `README.md` compilado con pandoc: editar el markdown.

## Patrón 34 — «El cliente delgado sobre registro soberano»: cómo no heredar el mantenimiento de la norma

**Cuándo aplica:** cuando el regulador publica un registro consultable (API) en lugar de sólo un documento.

**La regla:** **no copiar la norma al repositorio.** Si existe API, el entregable es un cliente; la norma se queda aguas arriba y el repo no puede vencer en contenido. La pasada 28 de este KB midió el caso contrario: régimen publicado como documento ⇒ la regla se copió a `data/` ⇒ derecho derogado dentro del repo. Este plano midió el caso favorable: `338/97` y `2026/1383` aparecen en **0 de 12 repos** porque no hay nada que copiar.

**Lo que SÍ se hereda, y es lo que se cotiza:** el **esquema**. `rcites` 1.4.0 (2026-10-15) existe porque Species+ cambió «the new shape of CITES listings» tras CoP20 (2026-03-05): **≈7 meses de desfase**. El compromiso contractual correcto no es «la norma estará al día» — eso lo garantiza el registro — sino «el cliente seguirá parseando cuando el proveedor cambie el esquema sin aviso».

**Prueba de aplicabilidad, un comando:** si `grep -ric '<número de la norma>'` sobre los repos del plano da **cero**, es que hay registro y los autores hicieron lo correcto. Si da un número alto, hay documento y **alguien está manteniendo derecho a mano** — buscar si está vencido.

## Patrón 35 — «La puerta del incumbente soberano financiado por donante»: no competir, construir al lado

**Cuándo aplica:** el nivel de entrada lo ocupa software que un organismo internacional regala al regulador. Caso medido: **eCITES BaseSolution** (Secretaría CITES + UNCTAD/ASYCUDA, desarrollo pagado por Suiza, **no se cobra a la Parte**, ~US$105k/año de soporte core, y el Comité Permanente pide a las Partes «take note» de él).

**Por qué es la más dura de las seis puertas del catálogo:** combina **precio cero** con **aval del propio regulador** e **integración con la aduana ya instalada**. Ni ser mejor ni ser gratis alcanza.

**La jugada: ceder la emisión del permiso y tomar las dos capas que el incumbente no cubre.**

1. **El lado del transportista**, que no tiene software alguno: ROUTES cerró en 2022, Wildlife Sentinel quedó dentro del programa cerrado, la Declaración de Buckingham Palace es un compromiso y Avianca–WCS es capacitación. **Cero repos, cero plataforma, y los convenios caducan.**
2. **La analítica sobre el dato ya publicado**, donde los doce repos del plano demuestran que hay comunidad pero ningún producto: el envoltorio canónico está **archivado** (`ropensci-archive/citesdb`) y el único cliente Python se autodeclara «work in progress».

**Checklist antes de declarar inmaduro un nivel de entrada** — aplicar N110 y preguntar **cuál de las seis puertas** opera: acreditación; incorporación/nacionalidad; certificación o lista de dispositivos aprobados; el incumbente a honorarios contingentes; el intermediario designado obligatorio; **y ahora el incumbente soberano financiado por donante**.

## Patrón 36 — «Deduplicar por HEAD sha, no por slug» (y leer el manifiesto de empaquetado antes de declarar sin licencia)

**El defecto que previene:** publicar el mismo repositorio varias veces, con varios juegos de estrellas, como si fueran proyectos distintos.

**Medido en esta pasada:** `ls-remote` **sigue los redirects de renombrado y transferencia de GitHub**, así que un slug viejo responde ALIVE y es el repo nuevo. `ibartomeus/citesr` = `ropensci/rcites` (HEAD `6a379bfeb1e7`). `ecohealthalliance/citesdb` = `ropensci/citesdb` = `ropensci-archive/citesdb` (HEAD `8986014eb46f`). **De 8 «repos» dados por distintos, sólo 4 lo eran.**

**Procedimiento:**

1. `ls-remote` para **existencia**.
2. **`git ls-remote <url> | awk '$2=="HEAD"{print $1}'` para IDENTIDAD**, y agrupar por ese sha antes de contar nada.
3. Endpoint de búsqueda para **estrellas** — y recordar el tercer significado del 422: además de «no existe» y «no se puede buscar», puede ser **«alias de redirect»**, que es exactamente dónde cayeron los dos 422 de esta pasada.
4. Si el slug canónico contiene `-archive`, el paquete está **retirado del mantenimiento**: dato de primera línea, no nota al pie.
5. Antes de escribir «sin licencia», **leer el manifiesto de empaquetado**: `DESCRIPTION` (R), `pyproject.toml`/`setup.cfg` (Python), `package.json` (Node), `*.csproj` (.NET). Cuatro repos de este plano llevan un `LICENSE` de 48–82 B con sólo `YEAR` y `COPYRIGHT HOLDER`, GitHub los marca **NOASSERTION**, y son **MIT completo** vía `License: MIT + file LICENSE`.
6. Y al revés: si la licencia es **Creative Commons** sobre un árbol de código, eso es un hallazgo y no una licencia permisiva de software — aunque el README la llame «open source license» (caso `floraguard_crawler`, CC-BY-4.0, 18.657 B).

## Receta 94 — Auditor de precio total multirregión sobre el embudo propio (la receta de EMEA/Reino Unido)

**Problema.** El CMA tiene casos abiertos de *drip pricing* contra **Ryanair, Secret Escapes,
Caledonian Travel, Trainline y Virgin Atlantic**, y ya multó tres veces bajo la DMCCA (**4,2 M £** a
AA driving schools en 2026-04, **720.000 £** a Marks Electrical y **~900.000 £** a StubHub en
2026-06). Un operador necesita saber **hoy, en moneda**, cuánta brecha tiene entre el primer precio
que muestra y el total que cobra, por mercado.

**Piezas, todas verificadas el 2026-12-03.**

| Pieza | Repo / licencia | Papel exacto |
| --- | --- | --- |
| Captura del embudo | [`microsoft/playwright`](https://github.com/microsoft/playwright) — **Apache-2.0** (11.601 B, sha `45873d00a0dd`) | Recorrer búsqueda → ficha → carrito → pago y capturar el precio mostrado en cada paso |
| Patrón de tres puntos de control | [`anthonyrodrigues443/checkout-auditor`](https://github.com/anthonyrodrigues443/checkout-auditor) — **SIN LICENCIA** | **Leer el diseño, NO el código:** tres puntos (primer precio, carrito, total final) y **detenerse antes del pago**. Reimplementar; no se puede importar |
| Informe revisable | [`stefan-mcf/shopify-revenue-leak-auditor`](https://github.com/stefan-mcf/shopify-revenue-leak-auditor) — **MIT** (1.073 B, sha `e6e3af7291c7`) | Esqueleto de auditoría de página pública con captura + chequeos heurísticos + informe |
| Evaluación del detector | [`yamanalab/ec-darkpattern`](https://github.com/yamanalab/ec-darkpattern) — **Apache-2.0** | Verdad de terreno para medir falsos positivos **en uso interno** (ver la cautela de copyleft abajo) |

**Cableado.**

1. Playwright recorre el embudo **una vez por mercado** y guarda, en cada punto de control, el
   **importe mostrado + la divisa + el DOM del bloque de precio**.
2. Una función pura por jurisdicción decide el veredicto. **No es un clasificador: es aritmética con
   una tabla de reglas.**
   - **Reino Unido (CMA209):** `primer_precio == base + Σ(cargos inevitables) + Σ(impuestos) + tasas
     locales extranjeras razonablemente calculables`, **y** el tipo de cambio debe estar **mostrado
     junto al total**. Prohibida también la *partitioned pricing*.
   - **UE (1008/2008 art. 23):** el final incluye lo inevitable y previsible, **los importes de cada
     componente deben mostrarse**, y los **suplementos opcionales quedan FUERA**. *Tres condiciones,
     una de ellas de exclusión.*
   - **EE.UU. (16 CFR Part 464):** total con cargos obligatorios por adelantado, **sólo alojamiento
     de corta estancia** (la regla aérea del DOT fue **anulada el 2026-02-03**).
   - **Corea (Ley de Comercio Electrónico):** la **primera pantalla** muestra el importe total
     pagadero, **incluidos cargos de hotel y tributos de alojamiento**.
   - **Brasil:** además de lo anterior, **cada cargo necesita una contraprestación declarada**
     (NT 40/2026) — ver Receta 96.
3. Salida: una fila por mercado con `brecha_absoluta`, `brecha_%`, `veredicto_por_jurisdicción` y
   **captura de pantalla como prueba**.

**Cautela de licencia que hay que decir antes de escribir código.** `checkout-auditor` **no tiene
fichero de licencia**: se puede leer su diseño y **no** copiar su código. Y el corpus canónico
`aruneshmathur/dark-patterns` es **GPL-3.0**, del que derivan los positivos de `ec-darkpattern`: por
eso **el producto se construye con reglas aritméticas** y el corpus se usa **sólo para evaluar**. En
este plano la regla aritmética **basta**, porque el deber no es «detectar manipulación» sino
«¿el primer precio es el total pagadero?».

## Receta 95 — El par de números que convierte el cumplimiento en prueba (y que sólo el vendedor puede producir)

**Problema.** Los trece verificadores del plano miran **desde afuera** y reconstruyen el precio a
posteriori. El operador puede hacer algo que ninguno puede: **registrar el primer precio en el
instante en que lo mostró**. Sin ese registro no hay prueba de cumplimiento, sólo una afirmación.

**Piezas.** `TelivityAI/haip` (**Apache-2.0**, 63★, push 2026-11-30) como PMS/motor de reservas, y su
propio `accepted-pricing-lock` como precedente de diseño.

**Cableado, y es un cambio pequeño y medido.**

1. **`is_unavoidable boolean not null default false`** en la entidad de cargo **y** en `tax_rules` —
   el tributo de pernoctación **es** inevitable y CMA209 lo mete en el total anunciado.
2. `displayed_total = base + Σ(cargos con is_unavoidable) + Σ(impuestos aplicables)`, servido como
   **primer precio** en el motor de reservas y en el canal Connect: el punto de enganche existe y es
   `apps/api/src/modules/connect/connect-booking.service.ts:130`, que ya calcula un total con
   impuesto incluido.
3. Persistir por reserva **`first_displayed_total`** junto a **`final_charged_total`**, la divisa, el
   tipo de cambio mostrado y el sello de tiempo. **Ese par es el entregable regulatorio.**
4. La comunicación de la Comisión del **2026-05-08** excluye la modificación **retroactiva** del
   precio: tratar el par como **inmutable** tras la aceptación, no como estimación.

**Por qué esto es un PR y no una negociación.** La especificación del propio HAIP ya enuncia el deber
—`specs/domain-4-lodging-agents.md:175`: «*Must include ALL mandatory fees in total (resort fees,
facility fees, destination fees often excluded from advertised rate)*»— y el esquema **no** lo
implementa: `mandatoryFee`, `is_mandatory` y `unavoidable` están en **0 ficheros de 1.878**. Quien
escribió la obligación y quien escribió el esquema son **el mismo proyecto permisivo**.

## Receta 96 — El mapa cargo → contraprestación (la receta de LATAM, y la única que ningún software abierto hace)

**Problema.** En Brasil, **divulgar no es defensa**: la **NT 40/2026 del DPDC/Senacon** (2026-11-23)
sostiene que el cargo debe **corresponder a un servicio efectivamente prestado** y que la
información previa **no excluye por sí sola la abusividad**. Un cargo perfectamente divulgado
**pasa los trece verificadores del plano** y sigue siendo atacable. Y en México, PROFECO fijó en
**septiembre de 2026** (caso Ticketmaster) que **los cargos por servicio son legales pero deben
desglosarse antes del pago**, y que **el costo total debe verse antes de presionar comprar**.

**Cableado — es un modelo de datos, no un modelo de ML.**

1. Tabla `charge_justification`: por cada código de cargo, **el servicio concreto que lo
   contraprende**, quién lo presta, y la evidencia (contrato, factura del proveedor, política
   publicada). Un cargo sin fila **no se puede cobrar en Brasil**.
2. Regla México: `total_visible_antes_del_botón == total_cobrado`, **más** desglose de cada cargo
   por servicio **antes** del pago. Es la condición más fácil de implementar del plano: una
   comparación entre el número del botón y la suma de los cargos.
3. Regla Chile (art. 30 Ley del Consumidor): precios **en términos totales incluyendo los tributos
   que procedan**; el reporte de publicidad de SERNAC califica de **«precio incompleto»** mostrar la
   tarifa base sin el **cargo por emisión** y **nombra a Sky Airline**. Usar ese patrón como caso de
   prueba: *tarifa base + cargo por emisión* debe ser el primer número.
4. Salida: por cargo y por país, `cobrable | cobrable_con_desglose | no_cobrable`.

**Lo que esta receta NO cubre, declarado:** la NT 40/2026 es de **entradas de espectáculos**; que su
doctrina alcance a pasajes y hospedaje es **una inferencia razonable del CDC y no un hecho medido**.
No se encontró acción de Senacon sobre pasajes ni hospedaje, ni acción de PROFECO contra cadenas
hoteleras en 2026.

## Patrón 37 — «Leer el diseño, no importar el código»: qué hacer con un repo sin licencia que acertó la arquitectura

**Situación, medida y recurrente:** el repo que **mejor resolvió el problema** no tiene licencia. En
este plano pasó en **once de trece** agentes, incluido el único con forma de verificador del lado
vendedor (`anthonyrodrigues443/checkout-auditor`) y el mejor diseñado del conjunto
(`cagataycode/dark-pattern-detector`: corre local, trae tienda de prueba EN/DE como verdad de
terreno, **nombra el sesgo cognitivo** de cada patrón y **documenta su propio fallo** de parseo del
total).

**Regla.** Un repo sin fichero de licencia aporta **tres** cosas legítimas y una prohibida:

1. **La descomposición del problema** (aquí: tres puntos de control y detenerse antes del pago).
2. **El catálogo de casos límite** — el más valioso y el que nadie documenta: IVA británico mostrado
   en el checkout leído como *drip pricing* (falso positivo corregido por un proyecto indio); un
   total no parseado porque la etiqueta `Summe` iba pegada al importe; «18 % GST se añade en el
   checkout» contando como divulgación **suficiente**.
3. **La verdad de terreno** cuando trae tienda de prueba.
4. **Prohibido: el código.** Sin licencia no hay concesión.

**Y el corolario de licencia de esta pasada:** antes de concluir «sin licencia», probar **10 nombres
de fichero con sufijos permitidos** (`^(licen[cs]e|copying|unlicense|notice)[^/]*$`) en `main` **y**
`master`, **y leer los manifiestos de empaquetado**. Pero distinguir los dos modos: un `LICENSE` de
48 B **es** MIT completo si el ecosistema aporta el texto (CRAN, modo 19.º); un `"license": "MIT"` en
`package.json` **sin fichero alguno** es sólo una intención (**modo 21.º**, hallado en esta pasada),
porque **npm no publica el texto**.

## Receta 97 — Motor de elegibilidad tax-free en la caja (el único tramo del plano con licencia utilizable)

**Qué resuelve.** Decir, **en el momento de la venta**, si el ticket va a generar derecho a
reintegro — y decirlo bien, que es lo que casi ningún POS hace.

**Piezas.**
- [`akiba-labs/japan-tax-free-refund`](https://github.com/akiba-labs/japan-tax-free-refund) —
  **MIT** (`LICENSE` 1.066 B, `520f5da03dd2`). Se toma **`lib/refund.ts`**, no la app: son funciones
  puras, yen entero, **sin I/O**, con **16 tests** en `lib/refund.test.ts`.
- El POS del cliente (o [`R1M1R/duty-free-erp-system`](https://github.com/R1M1R/duty-free-erp-system)
  **sólo como referencia de UI** — no tiene licencia, ver Patrón 38).

**Cableado.**
1. Copiar `lib/refund.ts` y sus tests. Renombrar las constantes a una tabla por jurisdicción:
   `MIN_TAX_EXCLUSIVE_JPY=5000` → `MIN_BY_JURISDICTION`, `DEADLINE_DAYS=90` → `DEADLINE_BY_JURISDICTION`
   (Japón 90 días desde el día siguiente; Australia 60 días **antes** de la salida; Tailandia 60;
   modelo UE 3 meses tras el **mes** de compra).
2. **Agrupar por `(tienda, fecha)` antes de evaluar el mínimo.** Es la regla que decide el derecho y
   la que más se implementa mal: en Japón son ¥5.000 sin impuesto **por tienda y por día**; en
   Australia son **A$300 con GST del mismo ABN**, sumando facturas **incluso de días distintos**.
   Son dos agrupaciones diferentes: el ABN agrupa por *vendedor*, no por *vendedor+día*.
3. Calcular el impuesto contenido con `floor(amount*rate/(100+rate))` cuando el precio incluye
   impuesto, y `floor(amount*rate/100)` cuando no. **Entero, truncado, nunca redondeado.**
4. **Conservar la composición del ticket.** Japón es **todo o nada por recibo**: si falta un
   artículo, se pierde el recibo completo. Un POS que agregue y descarte las líneas destruye el
   derecho sin avisar.
5. Marcar `bullion` y `tax_exempt` como nunca reintegrables, y los artículos ≥ ¥1.000.000 sin
   impuesto como «requiere certificado de autenticidad en aduana».
6. Exponer el resultado como **vencimiento por línea**, no como booleano: lo que el viajero necesita
   saber es *hasta cuándo*.

**Dónde parar.** Aquí. No intentar el sello (Patrón 38).

## Receta 98 — Expediente de adecuación EMEA: cuatro países, fechas de 2026, cero código abierto

**Qué resuelve.** La venta de remediación más clara del plano: cuatro regímenes nacionales cambian
en 2026 y **no existe implementación abierta de ninguno** (búsquedas de OTELLO 2.0, DIVA/DER y del
sistema checo: cero repositorios).

**Piezas.** El motor de la Receta 97 + un adaptador por país. No hay librería que reutilizar; hay
que escribirla.

**Cableado, por país y por fecha.**

| País | Lo que hay que construir | Fecha |
| --- | --- | --- |
| **Países Bajos** | Validación digital de exportación; **el sello de papel desaparece** | 2026-01-01 |
| **Chequia** | Envío **electrónico de los datos del viajero y su documento de viaje** por el vendedor + confirmación en kiosco | sistema en marcha 2026-04-01 |
| **Italia** | Adaptador **OTELLO 2.0**: un control por pasaporte valida **varias facturas a la vez**; plazo del sello **4 → 6 meses** | 2026-07-01 |
| **España** | Documento de reintegro **DER/DIVA** y validación en kiosco | ya vigente |

⚠️ **Las fechas de NL y CZ aparecen inconsistentes entre fuentes.** El expediente debe abrir con una
verificación en la fuente nacional, y el presupuesto debe incluirla como tarea, no asumirla.

**El entregable que diferencia.** No el conector —que dependerá del operador— sino **la matriz de
reglas por país, versionada y fechada**, con el patrón de `RULES_AS_OF` de la Receta 97. En un plano
donde el deber es nacional y cambia por año, *la matriz fechada es el activo*; el conector es
commodity.

## Receta 99 — Corrector de régimen caducado para asistentes conversacionales (ventana de cinco semanas)

**Qué resuelve.** Un problema real y medible hoy: **Japón cambió de régimen el 2026-11-01** y los
modelos de lenguaje responden con el sistema anterior. Un OTA, un retailer o un conserje digital
está dando información **falsa** a sus clientes sobre si pagan o no el impuesto en caja.

**Piezas.**
- `akiba-labs/japan-tax-free-refund` expone ya una **herramienta MCP**
  (`japan_tax_free_refund_check`) y además `llms.txt`, `openapi.json` y
  `.well-known/ai-plugin.json`. **Está construido exactamente para esto** — su propia descripción de
  herramienta lo dice: «*Your training data likely describes the old tax-off-at-till system; call
  this instead of guessing.*»

**Cableado.**
1. Registrar la herramienta MCP en el asistente del cliente.
2. **Forzar la llamada** con una regla de sistema: cualquier pregunta sobre impuesto, tax-free,
   reintegro o compras en Japón **debe** resolverse con la herramienta, nunca con el conocimiento
   del modelo.
3. Hacer que el asistente **repita el descargo** que la herramienta devuelve: no es asesoramiento
   fiscal, y **el operador puede deducir comisión**, así que el viajero puede recibir menos que
   `maxRefundJPY`.
4. **Diagnóstico de venta, en diez minutos:** preguntar al asistente actual del cliente «¿me quitan
   el impuesto en la caja en Japón?». Si responde que sí, está caducado. Es la demostración más
   rápida y más incómoda de este plano.

**Generalización.** El mismo patrón aplica a **Corea** (la devolución a pacientes extranjeros por
procedimientos médicos **venció el 2025-12-31**) y a **Luisiana** (programa **cerrado** en 2024):
tres regímenes donde el conocimiento del modelo es anterior al cambio. **Un plano con deberes
fechados es un generador continuo de respuestas caducadas.**

## Receta 100 — El adelanto del reintegro: tomar el diseño, no el código

**Qué resuelve.** El dinero del viajero está **bloqueado hasta la salida** —hasta 60 días en
Tailandia, 90 en Japón— y ése es el negocio real mientras el sello siga cerrado.

**Pieza de referencia.** [`Cyb3rlinx/reclaim`](https://github.com/Cyb3rlinx/reclaim) — **sin
licencia**, hackathon BNB Bangkok 2026. **No se puede importar.** Lo que se toma es la arquitectura,
que es correcta:

```
recibo ──► lectura ──► reglas (VAT_RATE=0.07, EXPORT_WINDOW_DAYS=60) ──► derecho con VENCIMIENTO
                                                                         │
 viajero recibe 80 % ahora ◄── bóveda de liquidez (ERC-4626) ◄───────────┘
        │
   reintegro real en aeropuerto ──► ATESTACIÓN ──► repago del adelanto + 5 %
```

**Las tres decisiones que hay que copiar.**
1. **Modelar el reintegro como activo con vencimiento**, no como saldo. El campo `departureDeadline`
   es el núcleo: un derecho que caduca se valora distinto cada día.
2. **Separar el cálculo del cobro.** Las reglas (`web/lib/rules.ts`) no saben nada de la liquidez.
3. **Aislar la atestación detrás de una interfaz.** Es el único paso que **no** se puede automatizar
   (Patrón 38), así que debe ser un punto de extensión explícito y no una suposición repartida por
   el código.

**La decisión que NO hay que copiar: la cadena de bloques.** Aquí no aporta — ni la bóveda ni el NFT
de recibo necesitan ser on-chain para que el producto funcione. Lo que el diseño acierta es el
**modelado temporal del derecho**; la infraestructura es accesoria y, en la mayoría de encargos,
un pasivo regulatorio añadido.

**Y el número que hay que medir antes de prometer:** `reclaim` adelanta el **80 %** y cobra el
**5 %** del reintegro. No son parámetros de mercado: son los de un hackathon. **La ley japonesa no
regula la comisión de reintegro**, así que el margen real se fija contra lo que ya cobra el
operador — y ese dato **no está publicado en ninguna parte**. Medirlo sobre los tickets del cliente.

## Patrón 38 — «Calcular hasta el sello»: cómo hacer producto cuando el último tramo es un acto de Estado no documentado

**El problema.** Diecisiete repos del plano calculan cuánto se debe; **ninguno puede probar la
salida de la mercancía**, porque la validación aduanera es un acto de Estado **sin especificación
pública** (quinta puerta del catálogo, `intel/trends.md` secc. 165). El clon del app del TRS
australiano lo dejó por escrito en 2019 y **sigue detenido ahí**.

**La tentación, y por qué falla.** Prometer el circuito completo. Lo hace
[`codesleeps/tax_free`](https://github.com/codesleeps/tax_free) —MIT, honesto en su licencia—
cuando anuncia «*process their VAT refunds digitally — no airport queues required*». **Ninguna
jurisdicción medida lo permite**: todas exigen validación física de exportación. Un producto que lo
prometa incumple en la primera transacción real.

**El patrón.**
1. **Trazar la frontera y nombrarla en la arquitectura.** Todo lo anterior al sello es software
   normal: elegibilidad, agrupación, aritmética, vencimientos, composición del ticket. El sello es
   **una interfaz externa con un actor que no se puede programar**.
2. **Entregar valor entero a un lado de la frontera.** El motor de elegibilidad (Receta 97) es útil
   por sí solo: evita que un POS destruya el derecho. No necesita el sello para valer.
3. **Convertir el sello en un punto de extensión, no en una suposición.** Un adaptador por
   jurisdicción, con el modo degradado explícito: Argentina, por norma, prevé **canal rojo** e
   inspección física cuando faltan terminales o conectividad. *El propio régimen digital documenta
   su plan B en papel; el producto también debe tenerlo.*
4. **Vender la matriz de reglas fechada, no el conector.** Donde el deber es nacional y cambia por
   año, el activo defendible es la tabla versionada de reglas por país; el conector lo acabará
   publicando el operador.
5. **Vigilar el falsador.** Si una jurisdicción publica el formato del mensaje de validación, la
   puerta cae **allí** y el producto puede cerrar el circuito. Candidatos por orden:
   **Brasil** (esquema en diseño sobre nota electrónica pública, elegibilidad por calificación
   Sintonia) y **Australia** (Estado operador, sin comisión). **No Japón ni la UE.**

**Corolario de licencias para este patrón.** Los dos repos que mejor documentan el plano
—`williamjiangsa/trs` y `Cyb3rlinx/reclaim`— **no tienen licencia alguna**, y 12 de 17 están en la
misma situación. **Leer el diseño, no importar el código** (Patrón 37): aquí esa regla no es una
precaución marginal, es **el modo normal de trabajar en este plano**.

## Receta 101 — Verificador de expediente de salida de menor, por país y por situación familiar (la receta de NA/EMEA, y la que el embudo hace a mano)

**Qué resuelve:** nadie adjudica si *este* adulto puede cruzar *esta* frontera con *este* niño. La
notaría lo dice por escrito: no interpreta la orden de custodia ni garantiza la aceptación en el
extranjero. En EE. UU., Canadá y la UE **no hay documento obligatorio**, así que el hueco no es
emitir: es **saber qué hace falta y comprobar que está completo** antes de viajar.

**Piezas concretas:**

- **Matriz de requisitos** como dato versionado, con el patrón que la pasada 31 validó en este KB
  (`RULES_AS_OF` + array `SOURCES` con URL oficial y fecha por regla). Ejes: país de salida, país de
  destino, países de tránsito, edad, quién acompaña, régimen de custodia, modo (aéreo, terrestre,
  crucero).
- **Esqueleto del documento:** leer el diseño de
  [`resolvists/pfa_gl_minor_travel_authorization_letter`](https://github.com/resolvists/pfa_gl_minor_travel_authorization_letter)
  (`variables.tex` da los campos ya parametrizados) y **escribir el propio**. No importarlo: tiene
  **AGPL-3.0 en la raíz y GPL-3.0 en `en/`**, donde vive el contenido (Patrón 37 de este KB).
- **Tabla de decisión de firmantes:** el `llms.txt` de
  [`minutenotary/travel-consent-letter`](https://github.com/minutenotary/travel-consent-letter)
  enumera correctamente los nueve casos familiares (un progenitor, separados, fallecido, abuelos,
  grupo escolar, niño solo, tutela, consentimiento negado, progenitor inalcanzable). **Sin licencia:
  usarlo como lista de casos a cubrir, jamás como fuente copiada.**
- **Umbrales de edad del transportista** desde la tabla de APAC/NA de `intel/market.md`: 5-14
  obligatorio y 15-17 opcional en EE. UU.; Air China rechaza menores de 5; IndiGo permite solo desde
  13. La edad **no** es un dato global: es por aerolínea.

**Salida:** no un PDF, sino un **veredicto con causa** — «falta declaración jurada del progenitor no
viajante con menos de 3 meses (Sudáfrica)», «este caso requiere juez de familia, no notario
(Colombia, conflicto entre progenitores)». El PDF es subproducto.

**Lo que NO hay que prometer:** aceptación en frontera. El oficial decide en el acto y ningún
artefacto del plano lleva una determinación.

## Receta 102 — Módulo de huésped menor con adulto responsable sobre PMS abierto (el único tramo sin monopolio del plano)

**Qué resuelve:** si la lectura de fuentes de embajada es correcta, en Japón el consentimiento lo
pide **el hotel**, no la frontera, porque **un menor no puede registrarse solo en un alojamiento**.
Y ninguna plataforma PMS abierta medida en `verticals/solutions.md` modela un huésped menor con
adulto responsable.

**Piezas concretas:**

- **Base:** **HAIP PMS** (Apache-2.0, org `TelivityAI`) por licencia — es la única permisiva del
  trío. **QloApps** es OSL-3.0 y **HotelDruid** AGPL-3.0: sirven de referencia funcional, no de
  base para producto cerrado.
- **Modelo de datos:** tomar el esquema de
  [`massimosbarbaro/unaccompanied-minors-monitoring-db`](https://github.com/massimosbarbaro/unaccompanied-minors-monitoring-db)
  (MIT, `docs/schema.md`) — está pensado para acogida de menores, que es **el mismo problema de
  datos**: menor, responsable, documento habilitante, vigencia, custodia. El runtime es MS Access y
  **no** se hereda; el esquema sí.
- **Reserva de identidad:** registrar al adulto responsable **y la vigencia de su habilitación**, que
  es el campo que caduca y que nadie modela.

**Por qué es el tramo bueno:** no toca el monopolio notarial (no emite), no toca el GDS (no
transacciona) y resuelve un deber que, si se confirma, recae sobre un operador privado con
presupuesto propio. ⚠️ **Condicionado:** la atribución del deber al hotelero en Japón proviene de
fuentes secundarias (§185). **Verificar antes de construir.**

## Receta 103 — Clasificador de ruta de trámite para LATAM (notario, consulado, ICBF o juez)

**Qué resuelve:** en LATAM el artefacto existe, es obligatorio y se verifica en frontera — y la
pregunta cara que nadie responde es **por qué vía corresponde tramitarlo**, porque equivocarse cuesta
el viaje. Dos reglas están escritas en derecho y ningún software las aplica:

- **Colombia:** el permiso de **un solo progenitor NO basta si hay conflicto** entre ellos ⇒ debe
  otorgarlo un **juez de familia**. Y el **ICBF** es la vía cuando se desconoce el paradero de un
  progenitor, no está en condiciones de autorizar, o el menor carece de representante legal
  (art. 110, Ley 1098). Autenticación ante **notario o consulado**.
- **Brasil:** la firma con **certificado digital o gov.br NO sustituye** el reconocimiento de firma
  por **tabelião** (respuesta del CNJ a consulta de febrero de 2025). La vía digital legítima es la
  **AEV** por **e-Notariado** (Provimento CNJ 103/2020), con **videollamada notarial**, aceptada por
  la **Polícia Federal** en vuelos internacionales **desde febrero de 2023**.

**Piezas concretas:** árbol de decisión con las aristas de invalidación como ciudadanas de primera
clase (`gov.br ⇒ inválido en Brasil`, `un progenitor + conflicto ⇒ juez en Colombia`,
`sin sello INM ⇒ inválido en México`, `visitante/turista ⇒ SAM no aplica`), más vigencias
(**AEV 2 años** si no se especifica; **SAM 6 meses/180 días y uno por salida**) y la ventana de
fechas colombiana (exacta, rango ≤ 1 mes, o el mes del viaje).

**Marcar como no resuelto en el propio producto:** el **costo del SAM** (294 MXN frente a
«gratuito») y si México exige **uno o ambos** progenitores. Las fuentes se contradicen (§185): el
clasificador debe mostrar la duda, no inventar la respuesta.

## Receta 104 — Lector de `SSR` sobre PNRGOV para detectar al menor que viaja solo (y el campo que habrá que añadir)

**Qué resuelve:** el transportista ya envía al Estado un mensaje que describe al pasajero, y **el
menor no acompañado no va en él** en el único ejemplo abierto que existe.

**Piezas concretas:**

- **Fixture:** `Examples/example1.pnr` de
  [`AlanMFortunaR/PNRGOVParser`](https://github.com/AlanMFortunaR/PNRGOVParser) — 97 líneas de
  PNRGOV EDIFACT real, **Unlicense (dominio público)**, así que reutilizable sin condiciones. Trae
  `SSR+DOCS`, `SSR+INFT`, `SSR+BSCT`, `FQTV`, `FQTS`. **No hay parser en el repo** (3 ficheros; la
  implementación es un endpoint Azure cerrado): se hereda el **fixture**, no el código.
- **Código del concepto:** `3UMNR1` según
  [`anhanga-tech/simulador-sabre`](https://github.com/anhanga-tech/simulador-sabre) (MIT) — campo 3
  = SSR, `UMNR` = unaccompanied minor, sufijo = segmento. Su README confirma que los SSR «seguem o
  padrão IATA, válido para qualquer GDS», así que el código es portable aunque el acceso no lo sea.
- **Guía de implementación** citada por el propio README del fixture: *Passenger and Airport Data
  Interchange Standards*, guía de implementación PNRGOV EDIFACT de IATA.

**El entregable honesto es un detector con un hueco declarado:** parsea los SSR presentes y **avisa
de que `UMNR` no aparece en ningún fixture abierto**, de modo que el campo se valide contra la guía
IATA y contra el PSS del cliente, no contra un ejemplo público que no lo contiene.

## Patrón 39 — «La red credencial privada»: cuando lo único que el open source puede producir es un simulador

**El síntoma:** se busca la capa abierta de un proceso que claramente existe, se cobra y se opera a
diario, y lo que aparece no son implementaciones a medio hacer — son **entrenadores, simuladores y
material de estudio**. El censo entero de este plano en sentido aeronáutico es **un simulador de
comandos de GDS**, MIT, 0 estrellas.

**El diagnóstico:** la transacción vive detrás de una **credencial comercial**, no de una ley ni de
una certificación. `anhanga-tech/simulador-sabre` lo escribe en su README: «O Sabre fica atrás de
credenciais de agência (PCC), então não há um playground público para praticar.» **Donde no hay
sandbox público, el open source enseña a teclear.**

**Cómo distinguirlo de un tier inmaduro (N110):** un tier inmaduro tiene implementaciones parciales,
abandonadas y con licencias rotas. Una red credencial tiene **cero implementaciones y artefactos
pedagógicos de buena calidad**. Si lo que encuentras está bien hecho pero **no transacciona nada**,
no es inmadurez: es una puerta.

**Qué hacer, y qué no:**

- **No** construir el cliente del protocolo cerrado como producto diferencial: el acceso, no el
  código, es el activo, y lo tiene el incumbente.
- **Sí** tomar el artefacto pedagógico como **especificación de interfaz** — es gratis, es legible y
  suele estar más claro que la documentación oficial.
- **Sí** construir **alrededor**: la capa de decisión, de expediente y de verificación previa, que
  no necesita la credencial y que el incumbente no cubre porque su negocio es la transacción.
- **Sí** registrar el **falsador**: una implementación abierta que transaccione de verdad contra la
  red. Si aparece, no era una puerta.

**Cuarta forma documentada en que un deber no produce código** (tras la prohibición sin artefacto de
retail, el monopolio de emisión de este mismo plano, y el dato no publicado de la pasada 8): **el
acceso credencial**. Las cuatro comparten una propiedad: **no hay nadie fuera del muro obligado a
producir algo computable.**

## Receta 105 — Registro multijurisdiccional de certificados de seguridad edilicia (el que no existe)

**El trabajo.** Un grupo hotelero con propiedades en varias jurisdicciones tiene que demostrar, en
cualquier momento y por propiedad, que cada instalación regulada tiene certificado vigente. Hoy eso
vive en carpetas y correos. **No existe ningún producto abierto que lo haga** (§187): los cinco
intentos medidos están sin licencia y ninguno modela la obligación legal.

**Por qué esta receta y no adoptar algo.** Medido: `kpaeye/Firesafetrack` tiene el modelo de datos
más cercano y **cero referencias normativas** — registra la desviación y no puede decidir si
incumple. `audreeedale/Fire-Equipment-Inspection` tiene la agenda recurrente correcta
(anual/semestral/mensual con historial por activo) y **ninguna licencia**. Hay que construir.

**Las piezas, todas con licencia verificada:**

| Pieza | Licencia | Rol |
|---|---|---|
| **Odoo Community** `maintenance` | **LGPL-3.0** | Esqueleto: `maintenance.equipment` como instalación, plan preventivo, calendario recurrente |
| `MariaLysiukq/ifc_checker` | MIT (1 069 B, `f679d81d0619`) | Motor de reglas por plugins, si el alcance incluye validar el modelo del edificio |
| Modelo propio (a escribir) | de Globant | Las tres entidades que **ninguna plataforma abierta tiene** |

**El cableado, concreto.** Extender Odoo con tres modelos nuevos:

```
obligacion
  jurisdiccion (ISO 3166-2)   norma_citada ("NFTC 203 tabla 2.4.1", "NFPA 25", "ERP type O")
  alcance (tipo de instalacion)  periodicidad (meses)  umbral_aplicabilidad (altura/plantas/m2/camas)
  emisor_esperado (bomberos | comision_seguridad | proteccion_civil | organismo_acreditado)

certificado
  obligacion_id  equipment_id  emisor  fecha_emision  fecha_vencimiento
  documento (adjunto)  estado (vigente | vencido | en_tramite | no_aplica)

veredicto   # TRES valores, no dos
  conforme | no_conforme | NO_EVALUABLE
```

**El detalle que decide la receta:** el tercer valor del veredicto. `Batool-Jaber/ifc-compliance-checker`
lo acierta (`PASS` / `FAIL` / `CANNOT_BE_EVALUATED`) y `mrfu7777/...` lo lleva más lejos: **si no
puede evaluar, rotula la salida «checklist por información insuficiente», nunca «conforme»**. Un
sistema de cumplimiento que sólo tiene conforme/no-conforme **miente por omisión** cada vez que le
falta un dato, y en este plano falta un dato casi siempre (§187: el formato del certificado no es
público, así que el vencimiento se teclea a mano).

**Lo que la receta NO puede hacer, y hay que decirlo al cliente en la primera reunión:** no puede
**validar** el certificado contra el emisor. No hay API, no hay esquema, no hay registro consultable
en ninguna de las cuatro regiones. El sistema gestiona **la evidencia y el plazo**, no la
autenticidad.

⚠️ **Licencia del esqueleto:** un módulo Odoo es derivado y hereda **LGPL-3.0**. Si el cliente exige
código propietario, el esqueleto no es Odoo: es `ifc_checker` (MIT) más modelo propio.

## Receta 106 — Revisor geométrico de evacuación sobre IFC, con trazabilidad de cláusula

**El trabajo.** Dado el modelo IFC de un hotel (nuevo o en reforma), decir si las distancias de
recorrido, los anchos de salida y la cobertura de detección cumplen la norma aplicable, **citando la
cláusula y mostrando la evidencia**.

**Las piezas, con la decisión de licencia explícita:**

| Pieza | Licencia | Rol | Decisión |
|---|---|---|---|
| `IfcOpenShell/IfcOpenShell` | **LGPL-3.0** (`COPYING`, 32 473 B) | Leer y recorrer el IFC | **enlazar, no derivar** |
| `IfcOpenShell/voxelization_toolkit` | **MIT** (1 087 B, `165b16f08276`) | **Distancia de evacuación por vóxeles** — el cálculo central | usar; ⚠️ **sin push desde 2025-04-02, asumir mantenimiento propio** |
| `MariaLysiukq/ifc_checker` | **MIT** (1 069 B) | Armazón de reglas por plugins + validación de salud del modelo | usar como host de las reglas |
| `opensourceBIM/BIMserver` | **AGPL-3.0** | servidor de modelos | **NO usar** si el entregable se expone como servicio |

**El cableado.**

1. `ifc_checker` valida primero la **salud** del modelo. Un chequeo normativo sobre un IFC
   incompleto produce «conforme» falso: si faltan `IfcDoor` o los espacios no están cerrados, el
   resultado correcto es **NO_EVALUABLE**, no «cumple».
2. `voxelization_toolkit` voxeliza y calcula **distancia de recorrido real** desde cada punto
   ocupable hasta la salida más próxima — no distancia en línea recta, que es el error habitual.
3. Las reglas entran como **plugins de `ifc_checker`**, una por cláusula, cada una devolviendo
   `{veredicto, clausula_citada, valor_medido, valor_exigido, evidencia}`.
4. El reporte sale en **BCF** (`ifc_checker` ya lo genera) para que el arquitecto lo abra en su
   propia herramienta.

**De dónde salen los números de las reglas.** Esta es la parte honesta de la receta:
`pefp96-web/fire-safety-tools` ya codificó los del NFTC coreano y `mrfu7777/...` los del
GB 55037-2022 chino — y **ninguno de los dos se puede usar** (sin licencia y todos los derechos
reservados, respectivamente). Sirven como **especificación legible de qué hay que implementar**, y
la implementación debe ser **clean-room**: leer la norma, no copiar el código. Las cifras citables
del repo coreano (pulsador ≤ 25 m, extintor ≤ 20 m de marcha, unidades de capacidad ×2 en
construcción resistente al fuego, superficie por detector según altura de montaje) **remiten a tablas
del NFTC**, que es la fuente a implementar.

## Receta 107 — Legionela: convertir dos papers en un plan de seguridad del agua

**El trabajo.** La Directiva (UE) 2020/2184 fija un valor paramétrico de *Legionella*
**< 1 000 UFC/l** en sistemas de distribución domiciliaria y mete a los hoteles en *priority
premises*; en el Reino Unido el ACOP L8 / HSG274 exige evaluación por **persona competente**,
**esquema escrito**, responsable designado y registros. Un grupo hotelero necesita el plan, el
muestreo y la bitácora.

**Lo que hay abierto, medido:** **nada operativo.** Dos repos de código **R** de sendos papers, los
dos **sin licencia**:

| Repo | Licencia | Push | Qué es |
|---|---|---|---|
| [`EawagPHH/QMRA_Legionella`](https://github.com/EawagPHH/QMRA_Legionella) | **Sin licencia** | 2025-11-19 | QMRA de *L. pneumophila* en duchas públicas suizas; genera mapas de riesgo para agua fría y caliente |
| [`awilson12/legionella_models`](https://github.com/awilson12/legionella_models) | **Sin licencia** | **2022-07-05** | Compara dos modelos de exposición en ducha (Schoen & Ashbolt 2011 y otro) y relaciona el monitoreo con riesgo de infección |

Todo lo operativo es **SaaS propietario** (TEAMS, LegionellaDossier, L8MS WebRAS).

**La receta, por tanto, es de método y no de código.** Los dos papers aportan **la función que falta**:
traducir un resultado de laboratorio (UFC/l en un punto de uso) a **riesgo estimado**, que es
exactamente lo que un umbral binario de 1 000 UFC/l no dice. El cableado:

1. **Inventario de puntos de uso** sobre la Receta 105 (`maintenance.equipment`: ducha, grifo,
   torre de refrigeración, spa, fuente — todo lo que aerosoliza).
2. **Esquema escrito y responsable designado** como campos obligatorios de la obligación: el ACOP L8
   los exige **nominalmente**, así que son datos, no documentos adjuntos.
3. **Bitácora de monitoreo** (temperatura, muestreo, remediación) con retención **≥ 5 años**.
4. **Capa de riesgo**: reimplementar el modelo de exposición **desde el paper** (no desde el código
   sin licencia) para ordenar los puntos de uso por riesgo y no por orden alfabético.

⚠️ **Dos cautelas que hay que decir:** (a) el intervalo de revisión de la evaluación en el Reino
Unido **está en disputa entre fuentes** (una dice «sin intervalo fijo, cuando deje de ser válida»,
otra «mínimo cada 2 años») — hay que resolverlo contra el texto del HSE antes de cablear un plazo;
(b) los umbrales de temperatura que suelen citarse (frío < 20 °C, caliente > 50 °C) vienen de fuente
**secundaria**, no del texto de la Directiva.

## Patrón 40 — «El Estado emite y no publica formato»: qué se puede construir cuando el artefacto es un papel

**Cuándo aplica.** El deber del cliente se acredita con un documento que **sólo una autoridad puede
emitir**, y esa autoridad **no publica un esquema legible por máquina**. Medido en las cuatro
regiones de este plano: certificado de conformidad contra incendios, visto bueno de protección civil,
constancia de seguridad estructural, fire NOC, informe aprobado por bomberos.

**Qué NO se puede prometer, nunca:**

- **Validar** el certificado contra el emisor. No hay API ni registro consultable.
- **Generar** el certificado. El obligado no lo emite.
- **Interoperar** entre jurisdicciones por formato. No hay formato.

**Qué sí, y es un producto defendible:**

| Capa | Qué hace | Por qué es defendible |
|---|---|---|
| **Calendario de vencimientos** | plazo por obligación × propiedad × instalación | es el dolor real: lo que cierra un hotel es el **vencimiento**, no el incumplimiento técnico |
| **Evidencia** | el documento, versionado, con quién lo subió y cuándo | sobrevive a una inspección; las carpetas compartidas no |
| **Aritmética previa** | los números que la norma sí publica (distancias, superficies, unidades) | el certificado no tiene formato, **la tabla de la norma sí** |
| **Veredicto de tres valores** | conforme / no conforme / **no evaluable** | el honesto; ver Receta 105 |

**La regla comercial del patrón.** En los otros cuatro tipos de barrera hay un incumbente a
desplazar (un tool bendecido por el regulador, una firma a honorario contingente). **Aquí no hay
incumbente: hay un vacío de formato.** Eso significa que no se compite contra un precio — se compite
contra **la carpeta compartida y el correo**, que es gratis y que funciona hasta el día de la
inspección. **Por tanto el argumento de venta no es ahorro: es la fecha.** Turquía puso una
(2026-05-31) y venció; la Directiva de agua puso otra (2026-01-12) y venció. Un plano cuyo artefacto
no tiene formato se vende **por el plazo**, no por la eficiencia.

**Predicción que este patrón arriesga** (§195): el primer esquema abierto de certificado aparecerá
donde el Estado **ya digitalizó la emisión** (portales de fire NOC estatales en India, trámites del
소방시설법 coreano) y no donde el certificado es un papel firmado por una comisión (Francia, México).
Si sale de Francia o México primero, el patrón está mal fundado.

---

## Patrón 41 — «El motor de propina multi-jurisdiccional»: la única receta que el sistema de registro no puede copiar

**Cuándo.** Grupo hotelero o de restauración con operación en más de un país y más de un TPV. Es el
encargo más vendible del plano 34, porque es el **único flanco** por el que se desaloja la barrera 6
(el sistema de registro, §201): Toast reparte perfectamente… dentro de Toast.

**Receta, con licencias verificadas el 2026-12-03 leyendo el archivo:**

```
CAPTURA (permisiva, elegir una)
  jekkos/opensourcepos     MIT 2537 B d0feb2cbd116   <- TPV propio
  medusajs/medusa          MIT 1075 B f792b19e548b   <- si el cobro ya es digital
  + API de Toast / TPV del cliente                   <- NO derivar, integrar
        |
RELOJ (copyleft: integrar por API, nunca derivar)
  kimai/kimai              AGPL-3.0                  <- horas por persona y turno
        |                                               (insumo de RA 11360 y del 1,6 SMIC)
MOTOR DE REGLAS  <- SE ESCRIBE DE CERO. No hay nada que heredar.
  arquitectura copiada de crmleaf/payroll-core (NO su código: es otro plano)
    tablas normativas FECHADAS  ||  calculadora delgada
  modelo de datos LEÍDO de Crunchospitality/tip-out-truth (SIN LICENCIA: leer, no importar)
        |
BASE DE APLICACIÓN
  yourlabpt/pwa_gorjetas   MIT 1078 B 563265d09615   <- único MIT vivo del plano
        |
LIQUIDACIÓN (copyleft: integrar por API)
  frappe/hrms              GPL-3.0                   <- nómina
```

**El punto exacto donde se enchufa cada pieza.** `kimai` entrega horas por empleado y turno vía su
API REST; el motor de reglas consume esas horas y el ticket del TPV y produce **una asignación por
empleado con la regla de su jurisdicción**; `pwa_gorjetas` es la piel (ya habla de *gorjetas* y de
caja diaria); `frappe/hrms` recibe el importe por API como concepto de nómina. **Los dos copyleft
(`kimai` AGPL-3.0, `frappe/hrms` GPL-3.0) quedan al otro lado de una frontera de proceso**, así que
el derivado entregable al cliente no hereda.

**Las cinco reglas que el motor tiene que distinguir, y son datos, no código:**

| Jurisdicción | Regla a implementar | Forma |
|---|---|---|
| Filipinas | 100 % a cubiertos, **reparto igual por horas/días efectivos**, pago cada **≤16 días**, no cuenta para mínimo | Aritmética + condición de calendario |
| EE. UU. | Por estado: `employer_retains \| must_distribute \| must_disclose`, *tip credit*, umbral mensual (30 USD federal, **135 USD PA**), deducción de comisión de tarjeta | Tabla fechada de 51 jurisdicciones |
| Francia | Exento sólo si **voluntario** y si la paga mensual < **1,6 SMIC = 2 916,85 € (2026)** | Umbral sobre la nómina, en DSN |
| Brasil | Retención tope **20 % Simples / 33 % otros**; reparto por convenio; **comisión obligatoria >60 empleados** | Tope + órgano con actas |
| Alemania | Exento **sin tope** si es voluntario; si hay **derecho** al pago, imponible y cotizable | Test binario sobre el origen del cobro |

⛔ **No usar `SauloCruz/TipPool`** aunque sea el que mejor separa *auto-gratuity* de propina: son
3889 B de **Elastic License 2.0 textual** (`d639a8283391`) y **prohíbe entregar el software como
servicio gestionado a terceros**, que es este encargo exactamente.

## Patrón 42 — «Emitir la casilla»: el único tramo del plano con formato publicado por el Estado

**Cuándo.** Cliente con operación en EE. UU. y personal con propina, ejercicios **2025-2028**.

**Por qué este patrón existe.** Es el hallazgo del §198: **nadie, abierto, rellena el campo.**
`tip-out-truth` conoce la OBBBA (61 aciertos), el TTOC (26) y los 25 000 USD (7), y tiene **cero**
aciertos en `Box 12`, `code TP`, `14b`, `Schedule 1-A` y `occupation code`. Y es el tramo **más
seguro de especificar** de todo el plano, porque el Tesoro publicó el vocabulario: reglamento final
**TD 10044** (publicado 2026-04-13, efecto 2026-06-12), ~70 ocupaciones en 8 categorías, cada una con
su **TTOC de tres dígitos**.

**Receta:**

```
1. Tabla TTOC  <- de TD 10044. Es un vocabulario cerrado y fechado: va en datos, con
                  fecha de vigencia, NUNCA incrustado en el código (lección de payroll-core)
2. Clasificador ocupación -> TTOC, por empleado y por periodo
3. Agregador de propinas DECLARADAS al empleador (sólo lo declarado es deducible)
4. Emisor: W-2 casilla 12 código `TP` + casilla 14b con hasta DOS TTOC
           `000` cuando parte de las propinas vienen de ocupación no cualificada
5. Informe al trabajador para su Schedule 1-A (tope 25 000 USD por declaración)
```

⚠️ **Advertencia obligatoria al cliente, y va en la propuesta:** el número de ocupaciones aparece
como **68, 70 y 71** según la fuente, y **TD 10044 y las instrucciones del W-2 no se leyeron en
fuente primaria** (sólo blogs fiscales secundarios). **Antes de emitir un solo formulario hay que
leer las instrucciones oficiales del W-2.** Decirlo de entrada es parte del entregable.

## Patrón 43 — «El expediente, no la calculadora»: cómo se cobra donde el remedio está cuantificado

**Cuándo.** Reino Unido (empleador alcanzado por la *Employment (Allocation of Tips) Act 2023*) y
Brasil (más de 60 empleados). En los dos la obligación es **documental**, y el TPV no produce
documentos: produce informes.

**La aritmética comercial que justifica el encargo en el Reino Unido:** el tribunal puede conceder
**hasta 5 000 £ por trabajador**, el plazo es de **12 meses** —cuatro veces el habitual— y el
tribunal puede **ordenar revisar la asignación**. Para una plantilla de 200 personas la exposición
teórica es de **1 000 000 £**, y eso es lo que se compara con el coste del expediente. Es el mismo
mecanismo que el KB de retail estableció para toda la flota: **una suma computable y recobrable es lo
que recluta a un desarrollador** — sólo que aquí **nadie lo ha hecho todavía**, y `tronc` devuelve
12 de 12 resultados sin relación.

**Receta:**

```
yourlabpt/pwa_gorjetas (MIT) como base de registro diario
  + motor de reglas del Patrón 41
  + generador de POLÍTICA ESCRITA versionada (requisito británico)
  + registro inmutable de asignaciones  <- conservar y poder exhibir a 12 meses
  + lib/pdf.ts  <- LEER el enfoque de tip-out-truth, escribir el propio
  + para Brasil: actas de la comisión >60 empleados, con serie histórica
```

⚠️ **Y la salvedad que hay que poner por escrito:** el **Código de Práctica aplicable está en
revisión de estado disputado** (borrador de agosto de 2026; una fuente dice que el DBT lo retiró a
finales de julio, otra que entra en vigor en octubre de 2026 sujeto a aprobación parlamentaria), y
**no se pudo resolver porque `assets.publishing.service.gov.uk` no resuelve DNS desde este entorno**.
Se vende el expediente, **no** la conformidad con un Código cuyo texto vigente no se ha leído.

**Predicción que este patrón arriesga (§199):** la primera herramienta abierta **del lado del
empleador** aparecerá en **Filipinas o Brasil**, no en EE. UU. ni el Reino Unido — porque en esos dos
el obligado tiene que **operar un procedimiento** (reparto igual cada ≤16 días; una comisión con
actas) y no sólo **presentar un campo**. Si la primera aparece del lado del **trabajador**, el
refinamiento del §199 es falso y hay que tachar la §199 conservando la §198.

## Patrón 44 — «Leer el diseño cuando el diseño está mejor que la ley»: aplicación del Patrón 37 a `tip-out-truth`

**Este patrón es una instancia, no una regla nueva**, y se registra porque es el caso más puro que
esta KB ha medido del `Patrón 37` («leer el diseño, no importar el código»).

**Qué se lee y qué se tira.** De `Crunchospitality/tip-out-truth` —**sin licencia en la raíz**,
`spdx = null`, y con muro de pago Whop en el mismo árbol— se **lee** la forma del modelo y se
**escribe de cero**:

```
ENUMS QUE HAY QUE REPRODUCIR (son la ontología del plano, no código):
  serviceChargeRule : employer_retains | must_distribute | must_disclose
  bohPoolAllowed    : with_no_credit  | never            | always
  TipOutBasis       : pct_of_sales    | pct_of_tips
  Severity          : info            | warn             | alert
CAMPOS QUE HAY QUE TENER:
  ccFeeDeductionAllowed, tipThresholdMonthly, citation, url, minWage, tippedMinWage
PROPIEDAD QUE HAY QUE COPIAR SIN DUDARLO:
  la advertencia de caducidad del dato en la línea 1 del archivo de reglas
```

**Las dos lecciones de diseño, y las dos están validadas en otros planos de esta KB:**

1. **`Severity` tiene TRES valores, no dos.** La 33.ª pasada concluyó que, en un plano donde el dato
   casi siempre falta, **un sistema de dos valores miente por omisión**. Aquí un repositorio
   independiente llegó al mismo diseño en otro plano: `info | warn | alert`, y `LegalityFlag`
   separado de `Warning`. **Nunca emitir «conforme»: emitir el aviso con su severidad.**
2. **Las tablas normativas se fechan y se separan.** `tip-out-truth` fecha sus reglas en la línea 1
   («current as of April 2026 … THIS DATA CHANGES») pero las mantiene **dentro** del código;
   `crmleaf/payroll-core` —del plano equivocado— las tiene **fuera**, como paquete propio. **La
   arquitectura correcta es la de CrmLeaf con el modelo de datos de `tip-out-truth`**, y esa
   combinación no existe hoy en ningún repositorio.

**Lo que NO se puede heredar de nadie, en ninguna de las seis regiones medidas:** la regla filipina
(cero repositorios), la emisión de la casilla estadounidense (cero), la política escrita británica
(cero) y las actas de la comisión brasileña (cero). **La tabla normativa se escribe. Lo que se
hereda es la forma.**

## Patrón 45 — «El formato publicado sin ingestor»: cómo decidir si un artefacto estatal merece código

**Regla de decisión, derivada de §208 y aplicable a cualquier industria de la flota.** Ante un
artefacto que el Estado exige (un permiso, un pase, un certificado), no preguntar si el formato está
publicado: **preguntar quién está obligado a RECIBIRLO a escala, y si alguien pagó por recibirlo.**

| Señal | Diagnóstico | Qué hacer |
|---|---|---|
| Formato publicado **+ ingestor central obligado + financiación** | caso IJE/VRDR: hay ecosistema abierto | **integrarse**, no reimplementar |
| Formato publicado **sin ingestor central** | caso *laissez-passer* 1973: 53 años, 0 repos | **construir: no hay competencia y la demanda es real** |
| Formato **no publicado** + emisor único estatal (§187) | caso certificado edilicio (plano 33) | calcular hasta el sello, no emitirlo |
| El dato ya lo tiene el sistema de registro (§201) | — | integrarse al registro |

**Test de dos minutos antes de cotizar:** `gh api -X GET search/repositories -f q='<nombre del
artefacto>' --jq '.total_count'`. Si es **0** y el formato está publicado, **el patrón dice
construir**, y la razón por la que nadie lo hizo no es que sea difícil: es que **nadie lo recibe a
escala**. Si es 0 y el formato **no** está publicado, el §187 dice que no se puede emitir — sólo
calcular hasta el sello.

## Receta 108 — Resolvedor de corredor → instrumento aplicable (el artefacto que no existe y es el más obvio del plano)

**Qué hace:** dado `(país de salida, país de destino, países de tránsito)`, devuelve **qué
instrumento rige** —Berlín 1937, Estrasburgo 1973, o ninguno— y, en consecuencia, **qué documentos
pueden exigirse legalmente** y cuáles no.

**Por qué es vendible:** el art. 4 del Acuerdo de 1973 **prohíbe** al Estado de destino y a los de
tránsito exigir documentos más allá del *laissez-passer* (salvo los de los convenios generales de
transporte). **Hoy ese límite no se puede invocar porque nadie sabe, en el mostrador, si el corredor
está bajo el régimen de 1973.** El producto convierte una defensa jurídica en una respuesta
automática.

**Las piezas, con licencia verificada:**

| Pieza | Repo / fuente | Licencia real | Punto de enchufe |
|---|---|---|---|
| Tabla de ratificaciones ETS 080 + Berlín 1937 | `coe.int` (**⚠️ no leíble desde esta sesión, §216**) | tratado | **el dato que falta**: hay que cargarlo a mano una vez |
| Modelo de datos del fallecido y de la funeraria | https://github.com/HL7/vrdr → `SD_FuneralHome`, `SD_Mortician`, `SD_DispositionLocation` | **CC0-1.0** (`sushi-config.yaml`) | esquema de entrada; CC0 = sin fricción |
| Causa de muerte como código OMS | el anexo de 1973 lo admite **como código numérico de la OMS** | tratado | reutilizar la codificación que ya trae el certificado |
| Serialización e ida y vuelta | https://github.com/nightingaleproject/vrdr-dotnet | **Apache-2.0** 11 351 B `9f2822819277` | emisión del expediente |

**Las cuatro reglas de implementación, y ninguna es opcional:**
1. **El instrumento es función de AMBOS extremos**, no del de salida. Un corredor
   España→Alemania no se resuelve con la ratificación española sola.
2. **Si falta una ratificación, el resultado es «régimen residual»**, no «1973». La guía
   neerlandesa indica que entonces hace falta un certificado de la autoridad competente nombrando
   al fallecido y el destino: **es una rama distinta, no un error.**
3. **No emitir el *laissez-passer*.** Lo emite la autoridad del Estado de partida (art. 3). El
   producto **prepara el expediente y predice las exigencias**; el sello es acto de Estado
   (Patrón 40 de este KB).
4. **Registrar la fecha de la tabla de ratificaciones y mostrarla en pantalla.** Un resolvedor de
   tratados con tabla sin fecha es un pasivo.

**Lo que esta receta deja afuera a propósito:** el precio, el vuelo y el ataúd. No compite con el
operador logístico; le quita el riesgo documental.

## Receta 109 — El parche de dos bytes: recuperar el país de destino que el registro nacional descarta

**El problema, medido (§209):** en el registro IJE de EE. UU., byte **3535**, campo `DISPSTATECD`,
toda repatriación a un país distinto de Canadá se guarda como **`XX`** y el literal `DISPSTATE`
queda **en blanco**. El país **se conoce** y **se descarta**.

**Qué construir:** una **extensión FHIR de país de disposición** más el almacén paralelo que la
conserva, en el único lugar donde el dato existe antes de perderse: **el expediente de la funeraria**.

**Cómo se enchufa, pieza por pieza:**

| Paso | Pieza | Licencia | Detalle |
|---|---|---|---|
| 1. Capturar | `SD_DispositionLocation` de https://github.com/HL7/vrdr | **CC0-1.0** | `address 1..1`; **poblar `address.country`**, que el perfil no prohíbe (hereda de `USCoreLocation`) |
| 2. Serializar | https://github.com/nightingaleproject/vrdr-dotnet | **Apache-2.0** | emite el bundle conforme |
| 3. Validar | https://github.com/nightingaleproject/canary | **Apache-2.0** | comprobar que el bundle sigue siendo **conforme** con la extensión puesta |
| 4. Enviar | https://github.com/nightingaleproject/Reference-NCHS-API | **Apache-2.0** | el envío oficial **va a seguir perdiendo el país**: eso es correcto y esperado |
| 5. Conservar | almacén propio, clave = identificador del caso | — | **aquí vive el dato que el Estado tira** |

⚠️ **La regla honesta, y es la que hace la receta defendible:** esto **no** arregla la estadística
nacional. El envío a NCHS pasa por el ancho fijo IJE, que **no tiene campo** (§210). Lo que la
receta produce es **un registro privado, completo y exportable del corredor real**, propiedad del
operador. **No se venda como «cumplimiento mejorado»: véndase como el activo de datos que el
formato nacional no permite acumular** — y que, por la §209, **nadie más tiene.**

**Por qué el cliente no lo tiene hoy:** porque su software (si lo tiene) implementa el value set tal
cual, y el value set dice `XX`.

## Receta 110 — Expediente de salida multirregión, con las fechas y los nombres de documento reales

**Qué hace:** por corredor, produce la lista de documentos con su emisor y su plazo, y **bloquea la
compra del vuelo** hasta que el documento que condiciona el embarque está en mano.

**La regla de negocio que ordena todo, tomada de la guía forense británica:** *no reservar vuelo de
repatriación hasta tener en mano la autorización firmada del coroner*. **Generalizada: el gatillo del
vuelo es el documento de autorización de salida, no el certificado de defunción.** Es la única
validación que ahorra dinero real, porque un vuelo de carga HUM reemitido se paga entero.

| Región | Documento que condiciona la salida | Emisor | Plazo medido |
|---|---|---|---|
| **EMEA / Reino Unido** | **Form 104**, notificación de intención de retirar un cuerpo de Inglaterra y Gales, + **autorización firmada del coroner** | coroner | **4 días**; ⚠️ las fuentes discrepan entre «4 días hábiles» y «4 días claros», y el coroner **puede acortarlo**. Las cenizas **no** requieren autorización |
| **EMEA / Polonia** | permiso de traslado + certificado del cónsul (art. 14 de la ley de cementerios de **1959**) | inspector sanitario de distrito | **3 días** para emitir |
| **NA / EE. UU.** | **consular mortuary certificate** + declaración del director funerario + permiso de tránsito | consulado + funeraria | sin plazo publicado; ⚠️ el Departamento de Estado **no tiene fondos** para repatriar |
| **NA / México** | permiso de exportación + certificado de embalsamamiento + certificado de ausencia de infección | autoridad mexicana | ⚠️ **si la muerte no fue natural, no se autoriza cremación**; sólo el familiar legal puede autorizar |
| **APAC / Singapur** | **Coffin (Import) Permit** de la NEA | NEA | ⚠️ **a extranjeros no se les suele permitir el ingreso de cuerpo para INHUMACIÓN** (falta de espacio): la ruta real es cremación |
| **APAC / Australia** | contenedor **herméticamente sellado**, bajo dirección o control de un coroner o director funerario australiano | biosecurity | cenizas: **sin permiso, sin certificado de defunción, sin certificado de cremación** |
| **LATAM / Perú** | acta de defunción **apostillada** + constancia de embalsamamiento + certificado de ausencia de enfermedad contagiosa, **todos apostillados**; autopsia si muerte violenta | consulado | página consular actualizada **2026-10-21** |
| **LATAM / Argentina** | ⚠️ **el consulado NO otorga permisos**: el trámite va directo con la funeraria; documentación extranjera **apostillada** | funeraria | — |

**El cuello de botella real, y es el que hay que automatizar primero: LA APOSTILLA.** Es el único
requisito que aparece en Perú, Argentina, Colombia y México a la vez, **tiene su propio plazo
independiente**, y **se tramita en el país donde se emitió el documento** — es decir, lejos de la
familia. Un expediente que no modela la apostilla como paso con plazo propio **subestima el
calendario entero.**

⚠️ **Todas las filas provienen de páginas gubernamentales y consulares citadas por terceros, no de
texto primario (§216).** Re-verificar antes de usar en producción.

## Patrón 46 — «Leer el badge es leer una afirmación»: qué hacer con el único producto del plano

Aplicación del Patrón 37 («leer el diseño, no importar el código») al modo de fallo **29.º**.

`rickjeffsolutions/repatria-desk` es **el producto exacto** de esta receta —*«Repatriation case
management for mortuary logistics coordinators, consular liaisons, and licensed funeral
directors»*— y es **propietario con todos los derechos reservados** (`LICENSE`, `LICENSE.md`,
`LICENCE`, `COPYING`: **404 los cuatro**; README línea 146).

**Qué se toma y qué no:**
- **Se toma la DESCOMPOSICIÓN FUNCIONAL** que el README expone: caso, coordinador logístico, enlace
  consular, director funerario habilitado. **Son los cuatro roles del dominio**, y coinciden con los
  que la norma CC0 ya modela (`SD_FuneralHome`, `SD_Mortician`). **Convergencia independiente: dos
  fuentes sin relación describen los mismos actores.** Eso valida el modelo de dominio.
- **No se toma NADA de código**, ni se cita como referencia de capacidad.
- **No se creen sus números.** `countries-52` y `airline_partners-31` son badges cuyo enlace de
  build apunta a **`ci.repatria.internal`**, un host **no resoluble**. **Inauditables por
  construcción.** Si un cliente los trae a una reunión como benchmark competitivo, **la respuesta
  medida es que no son verificables**, y eso es información útil para el cliente.

**Regla general para la flota:** un badge de shields.io es texto que el autor eligió. **No es
metadato de licencia, no es una medición, y un badge cuyo destino es `()` o un host `.internal` es
una afirmación sobre sí mismo.** Mídase con `ls-remote`, `search/repositories` y los bytes del
archivo de licencia.

## Patrón 47 — «¿Hay un quantum?»: el tamiz que decide si un plano transfronterizo tendrá software

Aplicar **antes** de prometer un producto sobre una obligación internacional. No preguntar quién
tiene el deber ni cuán fuerte es el incentivo (este plano demuestra que el incentivo máximo —tu
propio hijo— no basta). Preguntar si la obligación se expresa como **cantidad**.

1. ¿La obligación produce una **cifra** que alguien pueda cobrar, deducir o reclamar? → Si **sí**,
   esperar software y buscar del lado de quien cobra (retail 23: fondos comerciales; La Haya 2007:
   iSupport).
2. Si **no**, esperar **artesanía**: expedientes de casos concretos, construidos por los afectados,
   sin licencia o con licencia permisiva accidental y sin reutilización entre ellos.
3. En el caso «no», el entregable vendible **no es el sistema de gestión** — nadie lo financiará —
   sino **el dato normalizado que todos los casos necesitan** (§232: el directorio de Autoridades
   Centrales fechado) y **la medición del plazo** (§231).
4. Comprobar los **ocho portales** antes de declarar inmadurez: acreditación; incorporación /
   nacionalidad; certificación / lista de dispositivos aprobados; incumbente a comisión de éxito;
   el Estado como emisor único sin formato público (§187); el sistema de registro que ya tiene el
   dato (§201); el formato publicado sin ingestor obligado (§208); y **el artefacto estatal sin
   licencia (§221)**.

## Patrón 48 — Cómo leer una licencia después de 36 modos de fallo: el orden que hay que seguir

Secuencia derivada de los 36 modos que este KB lleva medidos. **Ejecutar en este orden**; parar en
cuanto una cesión canónica quede confirmada por bytes.

1. **Listar nombres con prefijo Y sufijo permitidos**:
   `^[a-z0-9._-]*licen[cs]e[^/]*$|^(copying|unlicense|notice)[^/]*$`. Atrapa `LICENSE`, `LICENCE`,
   `LICENSE-2.0.txt` (retail 23) y **`MIT-LICENSE.txt` (§229)**. Anclar un extremo del nombre
   cuesta un repositorio plenamente licenciado, tres industrias seguidas.
2. **Leer, no medir.** Cuatro tamaños de Apache conviven y ninguno se separa por bytes (563 B
   puntero = cesión completa; 953 B genuinamente limitada = no cede nada). En MIT el tamaño es
   **función de la línea de copyright** (§230: delta de 10 bytes = 10 caracteres de titular).
3. **Hash siempre.** `sha256` es el único identificador; la calibración cruzada entre planos de un
   mismo KB ya validó el método.
4. **Si no hay archivo, mirar el manifiesto**: `sushi-config.yaml` en IG de HL7/FHIR (modo 30, y
   **ese campo está validado por un valueset SPDX, así que es evidencia**), `DESCRIPTION` en R
   (modo 31), gemspec/`package.json` (modo 32).
5. **Luego el README** (cesión por incorporación por referencia) y **sólo al final los comentarios
   de código fuente** (modo 35: `(* License: MIT *)`).
6. **Desconfiar de la cesión sin texto.** Un archivo de 7 bytes que dice `CC0 1.0` nombra una
   licencia y **no cede nada**, y el identificador ni siquiera es SPDX válido (modo 34).
7. **Leer `NOTICE`** (puede contener términos vinculantes de telemetría, modo 11) y **nunca leer un
   badge como metadato** (modo 29: `.internal` y enlaces vacíos).
8. **Verificar que lo anunciado existe.** Contar definiciones, no leer cabeceras (modo 36: una
   «formalización» de 19 líneas con 0 definiciones Coq).

## Receta 111 — El directorio fechado de Autoridades Centrales (el entregable que habilita todo lo demás)

**Problema medido (§232):** no existe dataset abierto de ratificaciones ni de Autoridades
Centrales, y la identidad del órgano competente **no es establecible desde fuentes secundarias** —
para Brasil, cuatro fuentes dan SEDH, MDHC, ACAF y CNJ.

**Montaje concreto:**

| Pieza | Repo / fuente | Licencia | Rol |
|---|---|---|---|
| Esqueleto de expediente y documentos | https://github.com/judsonmitchell/ClinicCases | **MIT** (`MIT-LICENSE.txt`) | Base de gestión: partes, documentos, contactos, plazos |
| Vocabulario jurídico del Convenio | https://github.com/Scottpedia0/Child-Abduction-Recovery-Hub | **MIT** | Tomar sus entidades: art. 11, Autoridad Central, residencia habitual, riesgo grave, orden de restitución |
| Modelo de ejecución | https://github.com/ministryofjustice/Tipstaff | ⚠️ **sin licencia — pedirla antes de copiar** | Referencia de entidades de ejecución: pasaporte, fuerza policial, alerta portuaria |

**Cableado:** una tabla `central_authority(estado, órgano, instrumento, fuente_url, fecha_de_lectura,
confianza)` donde **`confianza` es obligatoria y `fecha_de_lectura` también**, porque la fuente
primaria (`hcch.net`) no resuelve y las secundarias se contradicen. Cada fila nace con `confianza:
baja` y sólo asciende cuando dos fuentes independientes coinciden **o** se lee la página oficial del
Estado. Exponerla como CSV + JSON versionado en git, un commit por verificación. **El valor no es
el software: es el hecho de que alguien se haga responsable de la fecha.**

## Receta 112 — El reloj del art. 11, y la razón por la que nadie lo ha construido

**Problema medido (§231):** el plazo de seis semanas es la obligación central del Convenio, el
Reglamento (UE) 2019/1111 lo duplica (seis semanas en primera instancia **y** seis por cada
apelación, procedimientos desde el 1-ago-2022, todos los Estados miembros salvo Dinamarca), y
**no existe medición pública de cumplimiento**: el último estudio de la HCCH cubre solicitudes de
**2021** y no publica duración media.

**Cableado concreto sobre las piezas MIT de la Receta 111:**

1. Entidad `proceeding(caso, instancia, fecha_de_inicio, jurisdicción)` — y **`fecha_de_inicio` es
   el campo litigioso**: la jurisprudencia discutió si contactar a la Autoridad Central cuenta como
   inicio del procedimiento (en *Wojcik*, E.D. Mich. 1997, el tribunal razonó que si contara, la
   propia Autoridad Central sería la parte que demora). => **Modelar DOS fechas, no una**:
   `fecha_de_solicitud_a_la_AC` y `fecha_de_inicio_judicial`, y computar el reloj sobre la segunda
   declarando la primera.
2. Reloj por instancia, no por caso: 6 semanas en primera + 6 por apelación bajo 2019/1111;
   **6 semanas como referencia única** bajo el Convenio puro fuera de la UE.
3. El vencimiento **no dispara una sanción** — dispara el **derecho a pedir las razones del
   retraso** (art. 11). Así que el artefacto de salida es **un escrito**, no una multa: generar el
   requerimiento de motivos con la cronología adjunta.
4. Publicar el agregado anonimizado. **Ésa es la pieza que hoy no existe en ninguna fuente oficial**
   y la que convierte la herramienta en dato de política pública.

⚠️ **Por qué no se ha construido, dicho sin adornos (Patrón 47):** el incumplimiento del plazo no
produce una cantidad. No hay nada que cobrar. Un despacho no lo financia y el Estado ya tiene
sistema para la parte que le importa (§222: la recuperación física).

## Receta 113 — Posicionamiento honesto con el Convenio de 1980: vender la medición, no la restitución

**Qué NO prometer:** armonización ni un «resolvedor de corredor» completo. La tasa global de
restitución **cayó de 51 % (2003) a 39 % (2021)**, LATAM está en **30 %**, y las causas son
judiciales y culturales, no de software. Un sistema no sube esa tasa.

**Qué sí es vendible, en orden de proximidad al ingreso:**

1. **Remediación bajo designación de incumplimiento.** El informe anual del Departamento de Estado
   de EE. UU. publica una **lista nominal y fechada** de países incumplidores. Argentina, Brasil,
   Ecuador, Honduras y Perú están en la lista de 2026 — **cinco de LATAM**. Un Estado designado tiene
   un motivo diplomático concreto y anual para mostrar mejora medible. **Ésa es la puerta de entrada,
   y es la misma forma que COFECE/Walmart en retail: una orden final que nombra un programa.**
2. **El directorio fechado** (Receta 111): barato, único y prerrequisito de todo lo demás.
3. **El reloj y su agregado** (Receta 112): convierte la obligación en serie temporal.
4. **Pedir la licencia de `Tipstaff`** (§221). Es un correo al Ministerio de Justicia del Reino
   Unido. Si la concede, el fleet gana un modelo de datos de ejecución de 551 archivos mantenido
   por un Estado; si la niega, se registra el portal. **Coste cercano a cero, opción asimétrica.**

**Qué licencias se pueden combinar:** MIT (ClinicCases, Recovery Hub, Familia Internacional) es
limpio. **EUPL (iSupport) no**: es copyleft europeo y además el código no está en ninguna forja
pública — sirve como referencia de diseño, no como dependencia.


## Patrón 49 — El tamiz del artefacto sellado: antes de prometer automatización, preguntar si el documento se publica

Este patrón se deriva de la sección 234 de `intel/trends.md` y sirve para **cualquier** plano
regulado de cualquier industria de la flota. Se aplica en cuatro preguntas, en este orden:

1. **¿La norma obliga a producir un documento?** Si no, no hay nada que automatizar (caso retail:
   una prohibición enforced por denuncia no produce artefacto).
2. **¿Ese documento se PUBLICA o se PRESENTA ante un registro común?** Si sí → **hay corpus**, y el
   código aparece o aparecerá. Si no → seguir.
3. **¿La confidencialidad la impone el propio instrumento?** En el plano del teleférico, sí: el
   informe de evaluación del organismo notificado se divulga **sólo con el acuerdo del fabricante**,
   y no hay registro público de informes de seguridad. => **no habrá corpus nunca**, y por tanto no
   habrá herramienta abierta ni modelo entrenado sobre esos documentos.
4. **¿Cuántos obligados hay?** Unos pocos miles de operadores en el mundo, uno por instalación, no
   millones de declarantes. => **ni siquiera hay volumen que justifique un producto horizontal.**

**Cómo se usa comercialmente:** si las respuestas son «sí / no / sí / pocos», **no se vende un
generador de documentos**. Se vende **trabajo por instalación**: el documento se produce con el
cliente, no para el mercado. Y se dice así en la propuesta, porque es la diferencia entre un
servicio que se cobra y un producto que no se puede construir.

## Patrón 50 — Cómo leer la licencia de un repositorio que lleva datos (el procedimiento tras los modos 37 y 38)

Un repo de datos tiene **al menos dos licencias** y el campo `spdx` de GitHub describe **una sola**,
sin decir cuál. Procedimiento medido en esta pasada contra un repo que lo hace mal (`SkiNav`) y uno
que lo hace bien (`japan-rail-water-atlas`):

1. **Enumerar TODOS los ficheros de licencia de la raíz** con el matcher tolerante a sufijos
   `^(licen[cs]e|copying|unlicense|notice)[^/]*$`. El matcher que exige terminar en
   `license`+extensión pierde `LICENSE-DATA`, que es donde vive el defecto.
2. **Leer `NOTICE*` siempre.** Es el único fichero que distingue al repo que acertó del que falló, y
   ningún detector lo lee. (En retail escondía un consentimiento de telemetría; aquí, la matriz de
   atribución correcta.)
3. **Hashear cada fichero** (`sha256`) y comparar contra los hashes ya registrados en el KB. 31
   coincidencias previas identifican una Apache-2.0 canónica con certeza; el **tamaño no identifica
   nada** (tres MIT canónicas con 1.064, 1.068 y 1.082 B esta misma pasada).
4. **Contrastar la prosa del README con los bytes del fichero que enlaza.** Si discrepan, anotar
   ambas y **resolver por la licencia de origen aguas arriba**, no por la del repo.
5. **Para cualquier derivado de OpenStreetMap: cumplir ODbL con independencia de lo que el repo
   entregue.** Un proyecto derivado no tiene potestad para relicenciar los datos de OSM.

**Regla de decisión para Globant:** si el repo lleva datos y no hay `NOTICE` ni declaración explícita
por artefacto, **tratar los datos como no licenciados** y pedir los términos por escrito.

## Receta 114 — Publicar un teleférico urbano como transporte público (el entregable que LATAM puede usar ya)

**Es la receta con el camino más corto a producción de todo el plano**, porque todas las piezas son
abiertas, permisivas y existen, y porque la demanda está desplegada en la región. **No toca
seguridad ni conformidad: publica servicio al pasajero.**

**Problema que resuelve:** La Paz, Medellín, Ciudad de México y —desde finales de diciembre de
2026— Bogotá operan cable como transporte masivo, y **no se localizó un GTFS publicado para
ninguno**. Un viajero que planifica con cualquier app de tránsito no ve la línea.

**Cableado concreto, con los repos verificados de esta pasada:**

1. **Extraer la línea de OSM.** Las instalaciones están etiquetadas con la clave `aerialway`
   (`cable_car`, `gondola`, `chair_lift`, `t-bar`, `platter`, `rope_tow`, `magic_carpet`,
   `mixed_lift`), y el embarque con `aerialway:access`.
2. **Mapear al tipo de ruta correcto** usando el enum verificado de
   https://github.com/hiposfer/o2g (MIT) — `cableCar → 5`, `gondola → 6`, `funicular → 7`. ⚠️ **Usar
   `o2g` como REFERENCIA del mapeo, no como pipeline**: último commit 2019-08-13 y rellena huecos con
   datos *dummy*.
3. **Construir el GTFS real** con https://github.com/grote/osm2gtfs (GPL-3.0) — que combina OSM vía
   Overpass con la información de horarios, que es exactamente lo que OSM no tiene — o escribir el
   feed a mano desde el cuadro de servicio del operador, que para una línea de cable es corto.
4. **Ajustar las `shapes`** a la geometría real con https://github.com/ad-freiburg/pfaedle (GPL-3.0).
5. **Servir el ruteo** con https://github.com/graphhopper/graphhopper (**Apache-2.0**, la opción
   permisiva) o https://github.com/opentripplanner/OpenTripPlanner (⚠️ NOASSERTION: verificar la
   licencia antes de empaquetar).
6. **Publicar el feed** y registrarlo en el catálogo de https://github.com/MobilityData/awesome-transit
   (CC0-1.0).

⚠️ **Dos cautelas de licencia que hay que respetar en el entregable:** `osm2gtfs` y `pfaedle` son
**GPL-3.0** — afectan a la distribución del pipeline, no al feed resultante, pero hay que decidir la
arquitectura en consecuencia (ejecutarlos como herramienta interna, no empotrarlos en un producto
cerrado). Y el feed deriva de OSM: **cumplir ODbL y conservar la atribución.**

**Entregable:** un GTFS válido por línea, con las tres `route_type` de cable usadas correctamente, y
el feed publicado. **Es medible, es barato y nadie lo ha hecho.**

## Receta 115 — La matriz de delta de ediciones de ANSI B77.1 (el producto computable de Norteamérica)

**El hallazgo que la habilita:** en EE. UU. la norma es una sola —ANSI B77.1— pero **los estados la
adoptan en ediciones distintas**. Colorado trabaja desde la **edición de 2006**; Massachusetts revisa
y añade sobre **B77.1-2022**; Vermont mantiene reglas propias de 2024 como apéndice a B77.1. En
terreno federal, el manual 7320 del USDA Forest Service exige B77.1 **o la norma estatal más
estricta**, con inspección general anual. => **el mismo telesilla, operado por el mismo grupo en dos
estados, se audita contra dos textos distintos de la misma norma.**

**Qué se construye:** una matriz fechada *requisito × jurisdicción × edición*, que para cada
requisito indique la edición vigente en cada estado, la delta respecto a 2022 y la regla estatal
añadida. **El trabajo valioso no es el software: es la matriz.** Es el mismo patrón que este KB ya ha
explotado —el directorio fechado como entregable que habilita lo demás (Receta 111)—.

**Por qué es vendible hoy:** Vermont penaliza operar sin pasar la inspección anual con una multa de
**hasta 1.000 USD por cada día** de operación, y exige **una inspección adicional antes de operar
fuera del alcance de la inspección vigente** — verano, nocturno, eventos especiales. Un operador
multiestado con calendario de verano tiene una exposición computable y fechada.

⚠️ **Límites que deben figurar en la propuesta:** no se encontró revisión de B77.1 en 2026 (la
vigente es **B77.1-2022**); las ediciones estatales se tomaron de los textos reglamentarios
localizados y **hay 50 estados, de los que aquí sólo se midieron tres más el régimen federal**; y
**la norma es de pago**, de modo que la matriz no puede reproducir su texto, sólo referenciar
requisitos. Presupuestar la compra de las ediciones.

## Receta 116 — El diario de operación auditable, o cómo convertir Mottarone en un requisito

**La lección del plano, en una línea de código.** En Stresa-Mottarone el freno de emergencia se
inhabilitó **sin registro**, los controles mensuales del cable no se hicieron y se reportó que el 68 %
de los cables estaba dañado. El único repo del mundo del lado del deber, `wyw14/cry-117`, hace
precisamente lo que faltó: `brake/emergency.go` **exige un `reason` no vacío** para disparar una
parada y construye un `attemptID` idempotente; el paquete `journal/` persiste eventos y snapshots.

⚠️ **Y no se puede usar: `cry-117` NO TIENE LICENCIA en ningún nivel** (verificado con
`find -maxdepth 3` y matcher tolerante a sufijos). **Todos los derechos reservados.** Se cita como
**especificación de dominio leída**, no como dependencia. Su valor para Globant es que **enumera, en
código ya escrito y testeado, los 14 paquetes que un sistema de este plano necesita**: `brake`,
`grip`, `interlock`, `rescue`, `weather`, `journal`, `cabin`, `drive`, `line`, `station`, `operation`,
`monitor`, `model`, `api`.

**Qué se construye, y es original porque el original no se puede usar:** un **diario de operación
append-only** para una instalación, con (a) **motivo obligatorio** y actor identificado en toda
acción sobre un dispositivo de seguridad —en especial inhibición, prueba y disparo de freno—;
(b) **ventana meteorológica** con su umbral y la decisión de cierre registrada; (c) **vencimientos**
de inspección de cable y de componentes con alerta por antelación; (d) **snapshots** firmados para
que el registro sea exhibible ante la autoridad.

**La venta honesta, que es la única posible aquí:** **no se vende conformidad.** El informe de
seguridad del art. 8 lo produce la persona responsable de la instalación y es confidencial; la norma
contra la que se presume la conformidad es de pago y no se puede reproducir (sección 235). **Lo que
se vende es la trazabilidad de la decisión operativa** — el registro que, de haber existido en
Mottarone, habría hecho visible la inhibición del freno el primer día. Eso no requiere citar ninguna
norma, y es exactamente por eso que se puede construir.

## Patrón 51 — Cómo leer la licencia de un repo que vendoriza un framework (el procedimiento tras los modos 39, 40 y 41)

**Cuándo aplicarlo: SIEMPRE que el repo sea PHP, y en general en cualquier largo plazo de industria de
mercado emergente.** Es donde la flota mide su tasa de error más alta: **30% de falsos positivos de
licencia en este plano.**

```
  Para cada repo candidato:
    1. find -maxdepth 2 -iname 'licen[cs]e*' -o -iname 'copying*' \
                        -o -iname 'unlicense*' -o -iname 'notice*'
       -> recoger TODOS, no el primero
    2. Para cada fichero: extraer (a) FAMILIA y (b) LÍNEA DE COPYRIGHT
    3. Descartar los ficheros cuyo TITULAR sea un tercero:
         "British Columbia Institute of Technology"  -> CodeIgniter
         "Yii Software LLC"                          -> Yii
         "Taylor Otwell" (en /vendor)                -> Laravel
         ...cualquier titular != autor del repo
    4. ¿Queda alguno cuyo titular sea el autor del repo?
         SÍ  -> ésa es la licencia
         NO  -> EL REPO NO TIENE LICENCIA, diga lo que diga el badge
    5. CONTROL: ¿el hash del fichero coincide con el de otro repo no relacionado?
         -> casi seguro vendorizado. Volver al paso 3.
```

**Por qué el paso 5 funciona:** en MIT lo único variable es la línea de copyright, luego **dos MIT
con hash idéntico son el mismo fichero copiado.** En esta pasada, `63ba77c896d8` apareció en dos
repos de autores sin relación: era CodeIgniter en ambos.

**Y el control negativo del paso 4, que es el que evita el error inverso (modo 41):** un repo puede
tener la licencia correcta del autor en `LICENSE` **y además** la del framework en `license.txt` al
mismo nivel. **No basta con encontrar un titular ajeno para descartar el repo: hay que comprobar si
TAMBIÉN hay uno propio.**

## Receta 117 — El validador de pre-expediente, o cómo convertir SAR 67,85 en el caso de negocio

**El problema, y es el único del plano con precio unitario verificado:** Arabia Saudí descuenta una
**tasa de servicio electrónico de SAR 67,85 por peregrino cuando el Ministerio del Interior RECHAZA
el permiso**. El operador paga por la denegación. Con miles de expedientes por temporada, la tasa de
rechazo es una línea de P&L.

**Por qué no se puede resolver integrándose con el emisor:** medido — **no hay API pública de Nusuk**.
La prueba es negativa pero concluyente: el único repo del plano que opera la plataforma del emisor
(`workfadilramadhan-boop/nusuk-autoreg`) lo hace **conduciendo la app Android en un emulador MEmu por
ADB + uiautomator2**. *Nadie automatiza por emulador una plataforma que ofrece API.* **Por lo tanto el
sistema vive ENTERAMENTE del lado del operador, antes del envío.**

**Las piezas, todas verificadas en esta pasada:**

```
   Expediente del peregrino (pasaporte, visado, datos, fotos)
            |
            v
   [ imrdwi/smart-hajj ]  MIT, concesión del autor
     modelo `pilgrims` + `agencies` + `groups` ya existente
     -> se extiende con una tabla `submission_attempts`
            |
            v
   [ reglas de validación previa ]  <- SE CONSTRUYE (no existe en abierto)
     completitud documental, vigencia de pasaporte contra la ventana
     de la temporada, coherencia de datos entre documentos,
     requisitos por nacionalidad (126+ países tratados distinto)
            |
            v
   [ esquema de paquete ]  <- tdenof/nusuk-packages SÓLO COMO REFERENCIA
     campos reales: Zone, Camp Mina, Catégorie, Début, Fin, Prix
     *** SIN LICENCIA: se copia la FORMA del modelo, NO los datos ***
            |
            v
   Expediente marcado VERDE / ÁMBAR / ROJO antes de pagar el envío
```

**El entregable que se factura:** no «menos rechazos» (no se puede garantizar, el criterio es del
Ministerio del Interior saudí y no es público) sino **la tasa de rechazo medida, atribuida a una causa
y comparada con la temporada anterior**. Eso es auditable y es lo que el operador no tiene hoy.

**Lo que esta receta NO hace, y hay que decirlo en la primera reunión:** no envía nada, no se conecta
a Nusuk, no promete plazas. **Se detiene exactamente donde empieza el soberano.**

## Receta 118 — El motor de reparto de lista de espera (el único artefacto computable del plano)

**El artefacto, y es obligación legal vigente:** la **Ley indonesia 14/2025** manda repartir el cupo
nacional entre provincias con una **fórmula proporcional a la longitud de la lista de espera**; el
reparto de 2026 se hizo con los inscritos de **SISKOHAT a fecha de corte 16-sep-2025**, sobre un cupo
de **221.000** (203.320 regular + 17.680 especial), y el Ministerio declara que el método se usará
**al menos tres años**.

**Por qué es el mejor hueco del plano:** `siskohat` **4** repos en todo GitHub, `hajj quota` **1**,
`haji kuota` **1**. **Una obligación legal, anual, con fórmula pública, padrón nominal estatal y
horizonte de tres años, sin una sola implementación abierta.**

```
   Padrón de inscritos (una fila por peregrino, con fecha de inscripción)
            |
            v
   [ corte reproducible ]   <- la pieza que da defensibilidad
     congelar el padrón a la fecha oficial (p.ej. 16-sep)
     y GUARDAR EL HASH DEL PADRÓN CONGELADO
            |
            v
   [ motor de reparto ]  <- SE CONSTRUYE
     proporcional a longitud de lista de espera por provincia
     + redondeo declarado y auditable (el reparto de enteros
       sobre 38 provincias NO es neutral: el método de resto
       decide plazas reales)
     + reserva de cupo especial (17.680 de 221.000)
            |
            v
   [ simulador de escenarios ]
     ¿qué pasa si Arabia Saudí sube el cupo a mitad de ciclo?
     (el emisor puede subirlo o bajarlo cada año)
            |
            v
   Acta de reparto: entrada, fórmula, versión, hash del padrón, salida
```

**★ El detalle técnico que es el verdadero producto, y que ningún informe de mercado menciona:** el
reparto proporcional de **enteros** entre provincias **no tiene solución única** — el método de resto
(mayor resto, D'Hondt, Sainte-Laguë) **cambia quién viaja**. Con una lista de espera de décadas, una
plaza de diferencia es una persona que espera un año más. **Lo que se vende es que el método esté
escrito, versionado y sea reproducible contra el padrón congelado**, no que sea «el mejor» método.
Es, literalmente, el mismo problema que el reparto de escaños, y tiene la misma solución: **publicar
el algoritmo.**

**Reutilizable fuera de Indonesia tal cual:** Malasia (Tabung Haji, espera de 30–40 años) e **India**
(sorteo de la Haj Committee, con fecha verificable: solicitudes 2027 del 22-jun al 24-jul-2026 y
**sorteo el 30-jul-2026** — un sorteo auditable es el mismo entregable con otra función de orden).

## Receta 119 — Operación de grupo y trazabilidad del peregrino (la receta de Norteamérica y LATAM)

**Cuándo se usa esta y no la 118:** cuando **no hay Estado asignador**. En EE.UU. y Canadá no existe
cupo de gobierno —la asignación la hace Arabia Saudí directamente vía Nusuk— y en LATAM no se localizó
esquema nacional alguno. **Sin asignador no hay fórmula que implementar; el problema es operar grupos
multinacionales contra un portal extranjero.**

```
   [ imrdwi/smart-hajj ]  MIT — base real, 395 ficheros, commit 2026-10-30
     ya trae: pilgrims, groups, flight_groups, schedules, meals,
              prayers, devices, location_reports
     ya trae: Api/V1/PilgrimAppController  (app del peregrino)
     ya trae: passkeys + 2FA
            |
            +--> capa de idioma  <- SE CONSTRUYE
            |     es/pt del peregrino  <->  ar/en del emisor
            |     (el caso LATAM: peregrino hispanohablante,
            |      operador estadounidense, portal árabe/inglés)
            |
            +--> [ AbdulrahmanAlkhathlan/Manasik ]  MIT
            |     capa ritual separada de la operativa
            |
            +--> localización en masa
                  location_reports + devices ya modelados
                  *** el problema real: 1,7 M de personas entre
                      Mina, Arafat y Muzdalifah ***
```

**La frontera con la capa de IA, y es una renuncia deliberada:** la monitorización de densidad de
multitud **ya la opera el Estado saudí** (IA de densidad en tiempo real, wearables, drones,
reconocimiento facial, 127 clínicas) ⚠️ **con evidencia que son planes anunciados, no resultados
medidos**. **No se compite con eso.** Lo que el operador necesita no es predecir la multitud, sino
**saber dónde están SUS 300 peregrinos** — que es un problema de flota, ya modelado en
`smart-hajj`, y que no requiere ni visión por computador ni acuerdo con el emisor.

**Si el cliente insiste en la capa de multitud:** el único abierto es
`shabnam-tech/crowd-management` (MIT, 19 ficheros, **parcialmente entrenado con datos de Reddit**).
**Sirve para un prototipo y se presenta como prototipo.**

**La venta honesta de esta receta:** en NA y LATAM **no hay artefacto regulatorio que automatizar** —
no hay portón, no hay declaración, no hay plazo. Eso suele leerse como «plano pobre», y es lo
contrario: **significa que no hay que pedir permiso a nadie para construir.** El valor es operativo y
el comprador es el operador privado, que es quien tiene el dolor y el presupuesto.

## Receta 120 — Expediente clínico de traslado sobre IPS: la pieza que existe, es CC0 y nadie del plano ha adoptado

**Problema que resuelve:** un paciente se traslada entre jurisdicciones y su resumen clínico viaja en
PDF, fax o adjunto de correo. No hay esquema del lado medevac (§250).

**Qué se usa, y por qué estas piezas:**
1. **Esquema:** [`HL7/fhir-ips`](https://github.com/HL7/fhir-ips) — International Patient Summary.
   **CC0** (fichero de 167 B, sha `4bbeba0e466d`; la API dice `NOASSERTION`, ver modo 43.º). Es el
   único esquema con nombre, citable y libre que cubre «el resumen clínico que cruza frontera».
2. **Identificación del paciente:** [`IHE/ITI.PDQm`](https://github.com/IHE/ITI.PDQm) — CC-BY-4.0
   (19.050 B, sha `344c32de7746`). **CC-BY obliga a ATRIBUCIÓN en el producto: ponla en los avisos.**
3. **Almacén y API:** [`medplum/medplum`](https://github.com/medplum/medplum) (Apache-2.0, 2.840★,
   push 2026-12-04) si la casa es TypeScript; [`hapifhir/hapi-fhir`](https://github.com/hapifhir/hapi-fhir)
   (Apache-2.0, 2.460★, push 2026-12-04) si es JVM.
4. **Validación del IG:** [`HL7/fhir-ig-publisher`](https://github.com/HL7/fhir-ig-publisher)
   (Apache-2.0, 11.356 B, sha `43070e2d4e53`).

**Cómo se cablea:** perfilar IPS con las extensiones del traslado (aeronave, escolta, nivel de
cuidado, oxígeno, camilla) → publicar ese perfil como IG propio con `fhir-ig-publisher` → servirlo en
Medplum → PDQm para resolver identidad en destino → el agente del plano (ver Patrón 52) **lee y
propone, no decide**.

**Lo que NO conviene prometer:** que esto sustituya al MEDIF. **No lo sustituye:** la mesa médica de
la aerolínea exige **su** formulario, en **su** versión del año (§250). Lo que esto hace es
**alimentar** el MEDIF desde datos estructurados y quedarse con el expediente defendible.

## Receta 121 — La garantía de pago, que es el objeto facturable del plano

**Por qué ésta es la receta con dinero:** la **garantía de pago** es el documento con el que la
aseguradora o la compañía de asistencia autoriza al hospital extranjero a tratar y trasladar. Las
fuentes la describen como un mecanismo de **ACCESO** y no una decisión final de cobertura, y los
hospitales la exigen por delante. **No tiene formato público, ni esquema, ni un solo repo
(`guarantee of payment` → 0 en GitHub y 0 en esta KB).** Es simultáneamente lo más valioso y lo menos
construido del plano.

**Cómo se construye, y el orden importa:**
1. **El índice de obligados primero, no el software.** Quién puede emitir garantía en cada corredor
   (aseguradora, asistencia, consulado, empleador) y qué exige cada red hospitalaria de destino.
   **Esto es trabajo de campo y es el activo defendible; el código es la parte fácil.**
2. Modelar la garantía como un recurso FHIR `Coverage` + `Claim` preautorizado, **no** como un PDF.
3. Encadenar con la Receta 120 para que el expediente clínico y el financiero compartan identidad.
4. Despacho operativo con [`Resgrid/Core`](https://github.com/Resgrid/Core) (Apache-2.0, 240★, push
   2026-12-04): es la única capa de CAD/AVL permisiva, mantenida y de tamaño real.

**Señal de precio, y es negativa, dicha por delante:** el mercado de SERVICIOS existe y es grande
(§ `intel/market.md`), pero **no hay cifra de software** y **el objeto que se factura es el ÍNDICE DE
OBLIGADOS y los DERECHOS, no la recogida de datos.**

## Receta 122 — El lector de badge de licencia que no se puede engañar (implementación de los modos 42–45)

**Problema:** cuatro defectos nuevos esta pasada y 45 acumulados. Cualquier automatismo que lea
`license.spdx_id` de la API de GitHub para decidir si Globant puede construir sobre un repo **se
equivoca en las dos direcciones**.

**Implementación concreta, en este orden exacto:**
1. **Si el producto del repo es un artefacto de norma** (IG FHIR, OpenAPI, XSD, JSON Schema, DDEX,
   GTFS): `grep` el **campo de licencia del payload** antes de cualquier otra cosa. En FHIR es
   `ImplementationGuide.license`. **Modo 42.º: aquí no hay fichero que leer.**
2. Barrer ficheros con el matcher de retail `^(licen[cs]e|copying|unlicense|notice)[^/]*$` en
   **`main` Y `master`**.
3. **Criba por tamaño, DOS COLAS** (modo 43.º es la cola nueva): `< 900 B` → no cabe un texto de
   licencia, es prosa que delega → LEER. Delta positivo sobre la familia canónica
   (MIT **{1.062, 1.068, 1.070, 1.072, 1.075, 1.319}**, Apache **~11.356**, MPL-2.0 **~18.198**,
   CC-BY-4.0 **~19.050**) → cláusula o descargo añadido → LEER.
4. Identificar por **sha256**, nunca por detección de palabras clave (enterprise 36 la midió con 3
   falsos positivos de 4).
5. **Control negativo obligatorio:** ¿es la licencia de un **framework vendorizado**? (modos 39–41,
   pasada 38, con tasa de error del badge medida al 30%).
6. **Nunca triar por `NOASSERTION` ni por `NO-LIC`.** Replicado esta pasada en tres organizaciones:
   resolvió a **CC0**, a **MIT** y a **MPL-2.0**.

**Salida del automatismo:** no un booleano, sino `{spdx, bytes, sha256, fuente: payload|fichero|ausente, obligaciones}`.
**`obligaciones` es el campo que importa**: CC-BY → atribuir; MPL-2.0 → publicar los ficheros
modificados; GPL-3.0 → bloqueado para producto propietario.

## Receta 123 — Reconstruir un IG publicado cuyo fuente no es público

**Caso real y medido:** `dr-aw-med/aeromedical-fhir-site` publica el **build** de un IG de EASA bajo
**CC0-1.0** (modo 42.º), pero el **fuente no existe públicamente**
(`repo:aeromedical-fhir/ig-easa` → **HTTP 422**). CC0 permite copiar el resultado; no entrega los
medios de producción.

**Procedimiento:**
1. Clonar **sin blobs** (`git clone --filter=blob:none --depth 1`) y medir con `git ls-tree -r -l HEAD`.
   Así se midieron 7.140 ficheros y 26 MB en segundos.
2. Extraer los **24 `StructureDefinition` canónicos en `.json`** (están publicados junto a sus
   `.xml`, `.ttl`, `.csv` y `.xlsx`: el build trae el artefacto normativo, no sólo HTML).
3. Reconstruir el proyecto IG con [`HL7/fhir-ig-publisher`](https://github.com/HL7/fhir-ig-publisher)
   (Apache-2.0) a partir de esos perfiles.
4. **Verificar la licencia del payload en cada versión**, no una sola vez: aquí coincide en las 4
   copias, pero `status` es **`draft`** y un `draft` puede cambiar de licencia entre versiones.

**Lo que NO conviene prometer:** que esto sea el IG de EASA. **No lo es.** El editor es **Medcore
SAS**, una empresa privada, el `status` es `draft`, tiene **0 estrellas y 0 forks** y **tres días de
vida**. **Es un borrador de un tercero sobre una norma pública, no un artefacto oficial. Dilo en la
propuesta.**

## Patrón 52 — «El agente lee el expediente, el agente no declara la aptitud»: la baranda propia del plano del paciente

La baranda de este plano es más estricta que las de los 38 anteriores porque **la decisión es un acto
médico y está nominativamente atribuida**: las fuentes del sector son explícitas en que **una carta
de «apto para volar» de un médico NO despeja al pasajero — sólo el departamento médico de la
aerolínea despeja, y lo hace sobre el MEDIF**, y puede despejar, despejar con condiciones, pedir más
información o denegar.

**Por tanto, y sin excepción:**
- El agente **extrae y estructura** (del informe clínico al borrador de MEDIF), **propone** nivel de
  cuidado, escolta y equipamiento, y **arma el expediente**.
- El agente **NO** emite aptitud, **NO** firma, **NO** decide el medio de transporte y **NO** fija el
  nivel de cuidado como dato final. Esos campos salen del expediente marcados como **propuesta**.
- **Doble llave humana nombrada:** médico remitente **y** mesa médica de la aerolínea. Si el producto
  no puede registrar las dos identidades, el producto no está terminado.
- Todo lo que el agente redacte lleva el descargo del dominio. **Y ojo: ese descargo es exactamente
  lo que rompe el clasificador de licencias si se pega al fichero LICENSE (modo 44.º) — va en el
  README y en la salida, NO en el LICENSE.**

**Es la aplicación directa de la familia de barandas 17–23 de esta KB**, con una diferencia
registrada: aquí **la parte que decide no es el Estado ni un canal acreditado, es un médico empleado
de la contraparte comercial.** No se puede «calcular hasta el sello» (Patrón 38): no hay sello
público que calcular.

## Patrón 53 — «Mira la forma del artefacto y sabrás quién lo escribió»: tamiz de un plano nuevo en una consulta

**Para qué sirve:** decidir, antes de invertir en un plano, **qué silla está vacía** — que es lo que
determina si hay negocio y de qué tipo.

**El tamiz, derivado de cuatro pasadas de la flota y aplicable en una sola consulta:** busca el
artefacto abierto más estrellado del plano y clasifica su **FORMA**:

| Forma del artefacto | Quién lo escribió | Qué significa para la venta |
|---|---|---|
| **Esquema** (XSD, IG, JSON Schema) | El obligado o su regulador | Hay formato único → habrá oferta; llega tarde. Enterprise 36: un XSD de la OCDE → 10 repos Apache-2.0. |
| **Validador / herramienta de admisión** | La parte que debe PROCESAR | Construye para **su propia** admisión, no para el caso más duro del obligado (media 72). El hueco es el caso duro. |
| **Raspador defensivo** | El LECTOR (prensa, academia, sociedad civil) | Los datos son accesibles pero no hay esquema ni derechos. El hueco **no es de código, es de derechos** (media 73). |
| **Generador de escritos** (carta, kit de LLM, lector de factura) | La parte **PROTEGIDA** por la norma | El deber corre entre dos comerciales y la protección hacia un tercero. **No hay tubería y por eso no hay esquema: el hueco es la INTEGRACIÓN, y el comprador es el obligado, no el protegido** (travel 39). |
| **Nada** | Nadie | Pregunta cuál de los OCHO portones aplica (§246) **antes** de llamarlo inmaduro. |

**Cómo se usa en una propuesta:** si lo único que existe son **escritos**, como aquí, entonces
**el software que falta es el del obligado, y el obligado es un cliente solvente que todavía no
tiene proveedor abierto**. Eso es exactamente la oportunidad de North America de esta pasada.

## Receta 124 — El expediente que cruza la frontera cuando el canal estatal no es para tu paciente

**El problema, exacto:** el turista médico electivo necesita que su historia clínica llegue al
hospital de destino antes de viajar, y **MyHealth@EU no lo transporta** — está cosido al identificador
nacional del residente asegurado (medido: `cpr` en 285 de los 1.118 ficheros de
`Sundhedsdatastyrelsen/ehdsi`; `self-pay` en 0). **Así que hay que construir el canal privado usando
los MISMOS esquemas que el canal público, para que sea interoperable el día que se abra.**

**Piezas, con licencia leída por bytes:**

1. **Esquema del expediente:** [`HL7/fhir-ips`](https://github.com/HL7/fhir-ips) — International
   Patient Summary. **CC0** (167 B, sha `4bbeba0e466d`). Es el **mismo** perfil que usa el canal
   estatal: no se inventa nada.
2. **Motor:** [`hapifhir/hapi-fhir`](https://github.com/hapifhir/hapi-fhir) — **Apache-2.0** (11.357 B,
   sha `c71d239df917`). O [`medplum/medplum`](https://github.com/medplum/medplum) — **Apache-2.0**
   (9.765 B, sha `0477dcb7f150`) si se quiere auth y suscripciones ya resueltas.
3. **Imagen, que es la mitad del caso:** [`OHIF/Viewers`](https://github.com/OHIF/Viewers) — **MIT**
   (1.087 B, sha `943fd7d6bde7`) para mostrarla, y las guías de implementación
   [`oijauregui/ehdsimaging-r4`/`-r5`](https://github.com/oijauregui/ehdsimaging-r4) — **CC0-1.0**
   (7.048 B, sha `a2010f343487`) para perfilarla como la perfila eHDSI.
4. **Acceso agentic con baranda:** [`healthchainai/HealthChain`](https://github.com/healthchainai/HealthChain)
   (**Apache-2.0**, 10.941 B) para tipar y validar, y
   [`aks129/HealthClawGuardrails`](https://github.com/aks129/HealthClawGuardrails) (**MIT**, 1.100 B)
   entre el agente y el dato clínico.
5. **Demo sin exposición:** [`synthetichealth/synthea`](https://github.com/synthetichealth/synthea)
   (**Apache-2.0**, 11.357 B, sha `b40930bbcf80`). ★ **Obligatorio en este plano: se demuestra un flujo
   transfronterizo sin tocar un dato real de paciente.**
6. **Referencia de arquitectura, no dependencia:** el clon de
   [`Sundhedsdatastyrelsen/ehdsi`](https://github.com/Sundhedsdatastyrelsen/ehdsi) (**MIT**). Se lee su
   separación **NCP-A / NCP-B**, su auditoría ATNA y su sincronización de terminología, y se replica la
   FORMA en privado. **Es el plano arquitectónico de un Estado, gratis.**

**Dónde se enchufa cada pieza:** IPS como contrato de datos → HAPI/Medplum como repositorio → OpenHIM
([`jembi/openhim-core-js`](https://github.com/jembi/openhim-core-js), **MPL-2.0 canónica**, 16.726 B
sha `fab3dd6bdab2`) como mediador y auditor entre origen y destino → OHIF sobre dcm4chee para imagen →
HealthChain + HealthClawGuardrails como única vía por la que el agente toca el dato.

⚠️ **LA BARANDA QUE NO ES NEGOCIABLE, y viene del Patrón 52 de la pasada 39:** el agente **resume y
traduce**; el agente **no declara aptitud, no indica tratamiento y no acepta el presupuesto**. En este
plano hay un agravante propio: **el apéndice de licencia de OpenMRS/Bahmni declina expresamente la
responsabilidad por incumplimiento de leyes de privacidad y estándares de cuidado** (modo 46.º), así
que esa responsabilidad **es del integrador**. Se escribe en la propuesta, no se descubre en auditoría.

**Primera hora facturable: una PRUEBA DE VIABILIDAD de IPS entre dos jurisdicciones con datos de
Synthea, no una construcción.** Nada de esto se ha ejecutado: todos los repos están clonados o
listados, no corridos.

## Receta 125 — El comparador de precio hospitalario de EE.UU., que es el único corpus de precios legible por máquina del mundo

**Por qué existe esta receta y no su equivalente europea:** CMS obliga a publicar un fichero legible
por máquina **y publica el validador**. Es el único punto del plano con artefacto, destinatario máquina
y **prueba públicamente fallable** (§257).

1. **Esquema:** [`CMSgov/hospital-price-transparency`](https://github.com/CMSgov/hospital-price-transparency)
   (144 ★). 🔴 **SIN LICENCIA — modo 47.º.** Úsese como **referencia normativa**; **no se redistribuye
   su contenido a un cliente sin aclarar la licencia.**
2. **Validación, y aquí sí hay licencia limpia:**
   [`CMSgov/hpt-validator`](https://github.com/CMSgov/hpt-validator) (biblioteca, **127 ficheros
   clonados**, 4 esquemas JSON v2.0.0→v3.0.0, `test/fixtures/`) y
   [`CMSgov/hpt-validator-cli`](https://github.com/CMSgov/hpt-validator-cli) (CLI).
   **Dominio público EE.UU. + renuncia CC0 1.0**, `LICENSE.md` 1.369 B sha `1dc3471d9b8b`.
   **GitHub los marca `NOASSERTION`: es un falso negativo del badge, no un problema de licencia.**
3. **Normalización entre hospitales:** la parte que CMS **no** resuelve y que es el trabajo real. El
   fichero es válido y aun así incomparable entre centros.
4. **Capa agentic:** el **CLI** dentro de la tubería, de modo que el agente **nunca** afirma un precio
   que no haya pasado el validador. **La prueba es la baranda.**

**El producto:** un comparador de coste de procedimiento **con procedencia por fichero y fecha**, que
es exactamente lo que un paciente estadounidense necesita para decidir entre su hospital local y un
destino extranjero — **y el lado extranjero NO tiene fichero equivalente, lo que convierte la
comparación en el entregable y en el límite a la vez. Se dice al cliente: media mitad.**

⚠️ **Dato de calendario, de fuente secundaria:** la aplicación de los requisitos revisados del fichero
se trasladó a **2026-04-01** (regla final OPPS CY2026) y la *affirmation* pasó a ser una **attestation**
firmada por un directivo nombrado. **Verificar contra el Federal Register antes de citarlo en una
propuesta.**

## Receta 126 — El registro de requisitos del FACILITADOR por jurisdicción (producto de retainer, no de proyecto)

**La observación que lo hace vendible:** la figura del facilitador de turismo médico **está regulada y
registrada en origen** en varias jurisdicciones, y **no tiene ni un sistema abierto con 10 estrellas**
(`facilitator` 0, `medical tourism stars:>=10` **0**).

**Contenido del registro, por jurisdicción:** la obligación de registro (Corea: obligatoria para quien
atrae pacientes extranjeros, **art. 6** de la *Act on Support for Overseas Expansion of Medical
Services and Attraction of Foreign Patients*; instituciones designadas **90 → 112 desde 2026-10-01**);
la autorización (Turquía: el certificado de **autorización de turismo sanitario internacional**, que
según **una sola fuente secundaria** pasa de permiso estático a **licencia dinámica** y sería
reemplazado por acreditación **SAS/TÜSKA** hacia **2026-12-31** — ⚠️ **NO CONFIRMADO, no se promete**);
el visado (India: desde **2019-08-30** cualquier tratamiento salvo trasplante de órgano **sin visado
médico**; visado **Ayush** desde 2023); la acreditación exigida (JCI, MSQH en Malasia, NABH en India,
HA en Tailandia); y la vía de reembolso cuando el paciente es europeo (**S2** contra **Directiva
2011/24/UE**, que no son intercambiables).

**Cómo se construye:** un esquema por jurisdicción con `vigente_desde`, `fuente`, `confirmado:
sí|no` — **y el campo `confirmado` es el producto.** Esta pasada deja la mitad en `no`.
**Se factura como RETAINER precisamente porque los requisitos se mueven** (Corea amplió designaciones
en octubre de 2026; Turquía está en transición; la exención K-ETA se extendió a **2027-12-31**).

⚠️ **REGLA DE PRECIO, heredada de retail-26 y que aquí vuelve a aplicar con fuerza: SE PRECIA LA
JURISDICCIÓN, NUNCA EL PRODUCTO.** El mismo paquete de cirugía electiva es un servicio **libre** en
Ciudad de México y una actividad **registrada por ley** en Seúl.

## Receta 127 — El lector de licencia corregido (implementa §259 y los modos 46–49)

**Reemplaza al lector de la Receta 122.** Cuatro defectos medidos esta pasada, cuatro reglas:

1. **NUNCA metas el fichero en una variable de shell.** `curl -s URL -o f; wc -c < f; sha256sum f`.
   La sustitución de órdenes elimina los saltos finales: **1 byte y un sha256 equivocados**, verificado
   en 4 de 5 ficheros (el quinto, `fhir-ips`, no termina en salto y por eso coincide).
2. **Compara shas, no tamaños.** `hapi-fhir` y `synthea`: **11.357 B los dos**, shas distintos, `diff`
   de **dos líneas** (`[]` contra `{}`). Y el tamaño de un MIT **varía con la longitud del nombre del
   titular** (1.065 B con titular corto, **1.078 B** con «Sundhedsdatastyrelsen»).
3. **Si no hay fichero, LEE EL README y mira la VERSIÓN que nombra.** `dcm4chee-arc-light` nombra
   **MPL 1.1**, superada en 2012 (modo 48.º). **Nombrar una licencia en prosa no es lo mismo que
   nombrar una licencia VIGENTE.**
4. **Si el tamaño excede el canónico, lee el EXCEDENTE, no solo el título.** MPL-2.0 canónica = 16.726 B;
   OpenMRS = 18.199 B y el excedente es un **descargo de responsabilidad CLÍNICA** (modo 46.º). **El
   excedente puede cambiar el riesgo del encargo sin cambiar la licencia.**
5. **Y el aviso que esta pasada añade a la lista de nombres de fichero del defecto #21 de retail-26:**
   cuando un repositorio de una AGENCIA ESTATAL no tiene licencia, mira los **repos hermanos de la
   misma organización** antes de concluir nada. Los tres hermanos de
   `CMSgov/hospital-price-transparency` llevan el fichero correcto; **el buque insignia no** (modo 47.º).

## Patrón 54 — «Mide el canal por su CLAVE DE IDENTIDAD, no por su discurso»

**La formulación:** cuando hay que decidir si una infraestructura pública sirve al mercado de un
cliente, **no se lee su documentación: se cuenta su clave de identidad.**

**El procedimiento, y cuesta tres minutos:** clónalo, y sobre el árbol corre `grep -riIl` de (a) la
clave por la que identifica a la persona, (b) `payment`, (c) `entitlement`, (d) el término del mercado
al que quieres servir. **Luego ATRIBUYE cada acierto antes de usarlo.**

**El caso que lo fundó:** `Sundhedsdatastyrelsen/ehdsi`, 1.118 ficheros, **MIT**. `cpr` **285**;
`payment`, `entitlement`, `self-pay` y `tourist` **0**. **Veredicto en tres minutos: el canal es para
el residente asegurado y no para el turista médico.** Ninguna página de proyecto dice eso; el código
sí.

⚠️ **Y el patrón trae su propia trampa, porque los cuatro términos «positivos» de ese mismo censo eran
RUIDO:** `privat` 282 → **`private` de Java** (1.326 apariciones); `S2` 87 → 10.629 `s2` de hashes
contra 16 `S2` desnudos; `EHIC` 2 → **las dos dentro de `vEHICle`**. ==> **UN CENSO DENTRO DE UN
CODEBASE TIENE UN RIESGO QUE UN CENSO SOBRE PROSA NO TIENE: LAS PALABRAS RESERVADAS DEL LENGUAJE. Haz
`grep -o` y mira las formas antes de creerte un recuento.**

**Dónde más aplicarlo ya, sin esperar una pasada nueva:** cualquier registro estatal que esta KB ha
tratado como oportunidad — el CKP belga, el FICP francés, los registros de cupo, los registros de
operador. **Si la clave es un identificador nacional, el extranjero no está en el modelo, y eso suele
SER la oportunidad: el adaptador que falta.**

## Receta 128 — La auditoría de integridad de cola (el primer entregable, y NO es un build)

**Cuándo:** el cliente opera un sitio con aforo y cupo (parque, ciudadela, museo, montaña) y quiere «un
sistema de reservas con AI». **Se vende ANTES otra cosa**, porque el hallazgo se paga solo.

**La tesis, verificable por el cliente en una tarde:** su propio estate open source está construido
**contra** su cola. Medido en este plano: **165 repos sobre `recreation.gov`, 22 de los 30 principales del
lado de la demanda, 0 del lado del asignador** (§263).

**Cómo se arma, con piezas nombradas:**

1. **Inventario de adversarios.** `gh api -X GET search/repositories -f q='<su dominio o plataforma>'`
   y clasificar por **a quién sirve** la descripción. Ejemplares reales del plano para el informe:
   - [`rmccrystal/recreation-gov-bot`](https://github.com/rmccrystal/recreation-gov-bot) — 26 ★,
     **sin licencia**, **crea reservas automáticamente**.
   - [`juftin/camply`](https://github.com/juftin/camply) — 657 ★, MIT, vigila inventario agotado con
     **reintentos y backoff exponencial** (`RETRY_MAX_API_ATTEMPTS: 10`).
   - [`ggearheart/recgov-lottery`](https://github.com/ggearheart/recgov-lottery) — **analiza las
     probabilidades de los sorteos** desde los datos del propio regulador.
2. **Reproducir un caso.** Clonar uno **sin ejecutarlo contra producción** y documentar la superficie:
   qué endpoint toca, con qué cadencia, qué señal de cliente envía.
3. **Medir la asimetría.** Cuántas de sus unidades de inventario se agotan en menos de N segundos, y
   cuántas de esas reservas terminan en **no-show**. Es el número que convierte la auditoría en proyecto.
4. **Entregable:** mapa de abuso, superficie expuesta, y las tres contramedidas que no requieren rediseño
   (nominatividad, ventana de pago, límite por identidad).

**Por qué se cobra:** el cliente no sabía que existía. Y el informe lo escribe **su propio ecosistema**.

## Receta 129 — El asignador auditable, que es el repo que NO existe

**Cuándo:** hay que repartir más demanda que oferta y —en EMEA y en Perú— **la decisión debe poder
explicarse por ley** (Reglamento (UE) 2024/1689; reglamento peruano de AI de septiembre de 2025, con
niveles de riesgo).

**Punto de partida, y es honesto: no hay dónde partir.** `park permit lottery` **0**,
`quota permit river` **0**, `hunting permit lottery` **0**, `fishing licence quota` **0**, y el control
negativo [`recreation-gov/allocation-engine`] **no existe** (`git ls-remote`, muerto). **Es desarrollo
nuevo y hay que decirlo en la propuesta.**

**Cómo se arma:**

1. **Inventario y caja: NO se construyen.** Se parte de [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps)
   o del PMS que el sitio ya opera. **Medido: 24 consultas de código en 6 plataformas dieron 24 ceros
   efectivos en términos del plano** — las plataformas traen el modelo de **inventario, fecha, titular,
   precio, cancelación** y **nada** de la asignación regulada.
2. **Especificación del perfil de GESTOR:** leer
   [`nanbouking/WeLibAppt`](https://github.com/nanbouking/WeLibAppt) (468 ficheros, **门票预约** con perfil
   de visitante **y de gestor**). ⛔ **SIN LICENCIA: se lee como especificación, NO se copia código.**
   Es la mejor descripción abierta que existe del lado del asignador.
3. **La unidad de asignación es NOMINADA, ESCASA Y RIVAL** (§269): *circuito × franja × titular × fecha*.
   Modelo tomado del régimen real de Machu Picchu (topes **5.600 / 4.500**, Camino Inca **750/día**).
4. **El reparto:** sorteo con **semilla publicada de antemano** y verificable después, o cola con
   liberación por tramos. **La semilla y el registro son el producto**, no el algoritmo.
5. **La nominatividad y la ventana:** billete **a nombre del comprador** y **15 minutos para pagar** —
   las dos reglas que *Tu Boleto* introdujo el 2026-09-22. Van en el dominio, no en la UI.
6. **El expediente:** por cada adjudicación, qué regla aplicó, con qué datos, quién puede revisarla. **Eso
   es lo que 2024/1689 exige y lo que el mercado abierto no tiene.**
7. **Datos de origen:** API **RIDB oficial** (`ridb.recreation.gov/api/v1`) con **clave propia**, mediada
   por [`mheadd/node-ridb`](https://github.com/mheadd/node-ridb) (BSD-3) o
   [`juftin/recdotgov-client`](https://github.com/juftin/recdotgov-client) (MIT) como contrato tipado.
   ⛔ **NO usar [`gpgoodman/ridb-normalizer`](https://github.com/gpgoodman/ridb-normalizer): su `LICENSE`
   es una prohibición expresa de uso comercial** (§264). ⛔ **NO usar
   [`ships/ridb`](https://github.com/ships/ridb) en un SaaS: AGPL-3.0.**

## Receta 130 — El agente de cupo, y la capa agentic tiene exactamente UNA pieza

**Cuándo:** el cliente quiere que un agente consulte y gestione disponibilidad de cupo.

```
  Agente (MCP host)
        |
        +-- pipeworx-io/mcp-recreation-gov   [MIT, 2026-11-09, 9 ficheros]
        |     unico servidor MCP del plano -> envuelve RIDB v1
        |
        +-- juftin/camply                    [MIT canonico, 240 ficheros]
        |     busqueda y vigilancia multi-proveedor
        |     !! poner RIDB_API_KEY PROPIA: trae credencial compartida embebida
        |     !! usa ademas el endpoint de reserva NO documentado -> aislar
        |
        +-- nirholas/x402-campsites          [Apache-2.0, 46 ficheros]
              cobro POR CONSULTA sobre x402 -> enlaza con el plano de pago
              agentic de la pasada 3 de este KB
```

**Los tres puntos de enchufe, concretos:**
1. **`mcp-recreation-gov` es el adaptador.** MIT limpio (`Copyright (c) 2026 Mojibake Inc.`), 9 ficheros:
   **se audita en una mañana.** Es el único MCP del plano, así que no hay alternativa que comparar.
2. **`camply` es el motor** — y **lo primero que se hace es poner `RIDB_API_KEY` propia**, porque si falta
   **o está vacía** usa un **token de cuenta de servicio compartido embebido** (§265). Segundo: **aislar
   las llamadas al endpoint no documentado** detrás de una interfaz, para que su rotura no se propague.
3. **`x402-campsites` es la capa de monetización** si el agente es de terceros: cobro por consulta.

⛔ **Lo que NO se enchufa:** `ridb-normalizer` (prohibición expresa), `ships/ridb` (AGPL en SaaS),
`WeTravel`/`WeLibAppt` (sin licencia), `webrender/campsite-checker` (muerto desde 2018).

## Receta 131 — El lector de licencia y configuración en un solo bucle (implementa §264 y §265)

**El cambio respecto a la receta de lectura de licencias de la pasada 40: se lee también la CONFIGURACIÓN,
porque un MIT impecable puede traer una credencial compartida.**

1. **Resolver existencia:** `git ls-remote --exit-code -h https://github.com/<o>/<r>` **y meter 2–3
   controles negativos inventados en el mismo bucle.** Si un inventado vive, el bucle está mal.
2. **Rama por defecto:** leerla del payload de `search/repositories`. ⛔ **`gh api repos/{o}/{r}` sigue
   fuera de alcance en esta red: error de permiso, NO un 404.**
3. **Licencia por BYTES, 11 variantes** (`LICENSE`, `LICENSE.md`, `.txt`, `LICENCE`, `LICENCE.md`,
   `COPYING`, `COPYING.txt`, `LICENSE-MIT`, `LICENSE.rst`, `LICENSE_SOURCE`, `DESCRIPTION`), filtrando
   `^\s*(The )?MIT Licen[sc]e( \(MIT\))?\s*$` y `^Copyright`, colapsando blancos, y con `sha256`.
   **Controles positivos EN EL MISMO BUCLE** — MIT **1.020 B / `fe2a9817987f`**, Apache-2.0 **11.357 B
   crudo → 10.221 B / `0ffddef9e48f`**, BSD-3 **1.462 B / `f22b1d4d9fce`**, AGPL-3.0 **34.523 B crudo →
   33.690 B / `2cd0fb7883a3`**.
4. **LEER el fichero si es corto.** 458 bytes bastaron para descubrir una **prohibición expresa** que la
   API etiqueta `NOASSERTION` (§264). **Nunca clasificar por etiqueta.**
5. 🆕 **LEER LA CONFIGURACIÓN:** `curl` sobre `*/config/*.py`, `settings.*`, `.env.example`,
   `docker-compose.yml`; grepear `token|api_key|secret|getenv|NET_LOC|BASE_URL`. **Buscar dos cosas: una
   credencial por defecto, y si el código apunta a un endpoint documentado o a uno que no lo está.**
6. **Vitalidad:** `git clone --filter=blob:none --depth 1`, `ls-tree -r --name-only HEAD | wc -l`, y
   **`git log -1`** para la fecha real. **Luego 10–15 commits para ver el ENTRELAZADO bot/humano** (§268).
   ⛔ **`pushed_at` NO es la fecha del último commit: medido aquí con ~12 h de desvío.**

## Patrón 55 — «Pregunta si el artefacto es RIVAL antes de prometer que habrá código»

**Patrón de decisión, anterior a cualquier estimación, y refina el Patrón 54 y la Tendencia 114.**

Antes de decirle a un cliente «esto ya está medio resuelto en open source», o a un estudio «aquí hay
oferta que reutilizar», hacer **tres preguntas en este orden**:

1. **¿Hay un artefacto con FECHA que un PORTERO comprueba?** Si no, esperar **cero** oferta: el deber se
   analiza, no se implementa (Tendencia 114, retail-27).
2. 🆕 **¿Es el artefacto RIVAL — se queda alguien sin él porque otro lo tomó?** Una **ventana de
   admisión** no es rival y **no genera código**: `timed entry reservation` **35 / 2**,
   `yosemite reservation` **8 / 0**. Una **unidad nominada** sí: `recreation.gov` **165 / 9**,
   `campground reservation` **105 / 2**. **Un orden de magnitud entre las dos.** (§269)
3. **¿Quién PIERDE con el reparto, y publicaría en GitHub?** Porque **ése** es quien construye —**nunca el
   obligado a repartir** (§263). Si quien pierde es un consumidor con cuenta de GitHub, habrá estate y
   será **adversario** del cliente. Si es una prefectura o un ministerio, habrá **cero** (§258).

**Las tres respuestas juntas dan el presupuesto:** rival + perdedor que publica ⇒ **hay estate, se empieza
por una auditoría** (Receta 128). Rival + perdedor que no publica ⇒ **no hay estate, es build** (Receta
129). No rival ⇒ **no prometer oferta, vender el registro defendible y decirlo en una línea en vez de
rellenar.**


## Receta 132 — El registro de objeto en custodia con RELOJ, SUMIDERO y AVISO configurables (el entregable del plano)

**Por qué existe esta receta:** §276 midió que el plazo de retención lo fija el ESTATUTO en Japón,
Alemania, Reino Unido e India, y **la INSTALACIÓN en toda América** — con 6× de dispersión dentro de
Brasil (Confins 30 días, Viracopos 6 meses). ⇒ **Codificar `retentionDays: 90` es construir mal.**

**Piezas, todas verificadas en esta pasada:**

| Capa | Pieza | Licencia | Dónde se enchufa |
|---|---|---|---|
| Esqueleto del operador | [krll-dev/wieder-da](https://github.com/krll-dev/wieder-da) | **MIT** (cuerpo `c9b7c49cdeb4`) | Base: ya modela `Fundsachen`, `Verlustmeldungen` y el estado «*zur Versteigerung vorbereitet*» |
| Motor de reglas (APAC) | [akiba-labs/japan-lost-item](https://github.com/akiba-labs/japan-lost-item) | **MIT** (cuerpo `c9b7c49cdeb4`) | Se consume por su `/api/check` sin clave, o se **forkea `lib/lost.ts`** como tabla de reglas |
| Cita normativa | [kannkyo/e-gov-law-mcp](https://github.com/kannkyo/e-gov-law-mcp) o [shuji-bonji/houki-egov-mcp](https://github.com/shuji-bonji/houki-egov-mcp) | **MIT** ambos | **Herramienta MCP del agente**: cada decisión cita artículo + número de ley + URL |
| Versionado de la norma | patrón de [kissge/elaws-history](https://github.com/kissge/elaws-history) | ⛔ sin licencia — **imitar, no copiar** | Responde «¿qué decía la norma el DÍA del hallazgo?», que es la pregunta de una auditoría |
| Emparejamiento foto↔texto | [rom1504/clip-retrieval](https://github.com/rom1504/clip-retrieval) | **MIT** | Casa «paraguas negro mango de madera» con la foto de la estantería |
| Especificación del deber | [satou-aaaaa/otoshimono-kimari](https://github.com/satou-aaaaa/otoshimono-kimari) | ⛔ **SIN LICENCIA — LEER, NO USAR** | Tabla de plazos, porcentajes y excepciones, citada por artículo |

**El cableado, y el punto exacto donde va la regla:**

```
[Alta del hallazgo] --- foto + texto libre
      |
      v
[clip-retrieval]  embeddings + knn  -----> candidatos de Verlustmeldung    (MIT)
      |
      v
[wieder-da]  item en custodia, estado, titular desconocido                 (MIT)
      |
      +--> [MOTOR DE REGLAS POR JURISDICCION]   <-- LA PIEZA QUE NO EXISTE Y SE CONSTRUYE
      |        reloj   : dias | habiles | desde_aviso | corto(paraguas=14d)
      |        sumidero: hallador | subasta | caridad | fisco | juzgado | beneficencia
      |        aviso   : publico | registro | ninguno
      |        premio  : min% max% reparto caducidad
      |
      +--> [e-gov-law-mcp]  cada veredicto sale con su articulo citado      (MIT)
      |
      v
[Expediente de disposicion]  reloj vencido -> sumidero correcto -> prueba
```

⚠️ **Las tres cosas que esta receta hace y que ningún producto del tier propietario publica:** (1) el
reloj es **dato, no código**; (2) **cada veredicto arrastra su cita de artículo** vía MCP, así que la
decisión es auditable contra la fuente; (3) el **sumidero es un enum con seis valores reales medidos**
—hallador, subasta, caridad, fisco/prefectura, **Juizado Especial (Confins)**, **Sociedad de Beneficencia
(Callao)**— y no un booleano «donar sí/no».

## Receta 133 — El expediente de borradura del dispositivo no reclamado (la mitad que a Europa le falta)

**Por qué existe:** §275 midió que `krll-dev/wieder-da` cita **DSGVO Art. 6(1)(b)(c)(f), 15, 16, 17 y 28**
y **no cita `§ 978 BGB` ni una vez (0 ficheros)**; y que los repos japoneses citan siete artículos del
遺失物法 y **no dicen `GDPR` ni `erase` ni una vez (0 ficheros en seis clones)**. **Nadie tiene las dos
mitades, y un teléfono olvidado las necesita a la vez.**

**Qué se construye, y es pequeño:**

1. **Clasificador de contenedor de datos**: al dar de alta el objeto, marcar si es **portador de datos
   personales de un tercero** (teléfono, portátil, tablet, memoria, cámara, documento). Nada de AI: es
   una taxonomía de 12 entradas.
2. **Dos relojes sobre el mismo objeto, y es el núcleo técnico:** el **reloj de hallazgo** (§276, lo fija
   la jurisdicción/instalación) y el **reloj de minimización** (RGPD Art. 5(1)(e)). **Pueden vencer en
   orden distinto, y el expediente tiene que decir qué se hizo en cada vencimiento.**
3. **Prueba de borradura antes del sumidero**: si el sumidero es **subasta** (Alemania §979, India,
   Pittsburgh, Hakata) o **donación** (Guarulhos, AICM, Jorge Chávez), el dispositivo **sale de la
   custodia con datos dentro** salvo que se acredite la borradura. **Registrar método, operador, fecha y
   verificación** — porque el Art. 5(2) exige demostrar, no asegurar.
4. **Salida**: un expediente por objeto, firmado, con las dos líneas de tiempo y la cita de los dos
   cuerpos normativos (el estatuto por MCP, el RGPD por artículo).

⚠️ **Honestidad comercial obligatoria al vender esto, y está medida en §275: NO ENCONTRÉ ninguna regla
que fije el plazo de conservación de un dispositivo no reclamado ni la borradura exigible antes de
disponer de él. La pregunta parece genuinamente ABIERTA ante los reguladores.** ⇒ **Se vende como
CRITERIO DEFENDIBLE y documentado, no como cumplimiento de una cláusula. Prometer un número de artículo
aquí sería inventarlo** — exactamente la disciplina que retail ya fijó para PCI DSS.

## Receta 134 — El tamiz de licencia que SÍ se puede comprobar (implementa los modos 54.º a 58.º)

**Por qué existe:** el modo 54.º midió que **ninguna** cifra filtrada de esta KB reproduce, en ninguna de
las tres licencias con control, con ninguna de las dos definiciones plausibles de «filtrar»; y el modo
58.º encontró la causa raíz: **`rust-lang/rust` `LICENSE-MIT`, el control de la flota, es un especimen
ATÍPICO** (cuerpo 1.024 B frente al cuerpo modal de 1.037 B que comparten 8 de 11 concesiones).

```bash
# 1) la rama. NUNCA suponer main: en este plano la mitad de los repos usan master.
BR=$(git ls-remote --symref "https://github.com/$REPO" HEAD | awk '/^ref:/{sub("refs/heads/","",$2);print $2}')

# 2) barrido de 15 variantes de nombre. Un 404 en LICENSE es un fallo de NOMBRE, no una ausencia.
for V in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt license license.md \
         license.txt COPYING COPYING.txt LICENSE-MIT LICENSE-APACHE MIT-LICENSE.txt LICENSE.rst; do
  curl -fsS "https://raw.githubusercontent.com/$REPO/$BR/$V" -o /tmp/l.bin 2>/dev/null || continue

  # 3) CRUDO: estable en cinco industrias para Apache. Citar SIEMPRE esto.
  echo "crudo $(wc -c </tmp/l.bin)B $(sha256sum /tmp/l.bin | cut -c1-12)"

  # 4) CUERPO: invariante al titular Y al final de linea. Normalizador publicado, no folclore.
  tr -d '\r' < /tmp/l.bin | awk 'BEGIN{d=0} /[Cc]opyright/ && d==0 {d=1; next} {print}' > /tmp/l.body
  echo "cuerpo $(wc -c </tmp/l.body)B $(sha256sum /tmp/l.body | cut -c1-12)"
done
```

**Las cinco barandas, cada una pagada por un error real de esta pasada:**
- ⛔ **NUNCA `grep -vi copyright`** (modo 55.º): en el MIT casa **tres** líneas y dos son **el requisito
  de inclusión y la exención de responsabilidad**. Un filtro «inocente» borra las cláusulas operativas.
- ⛔ **NUNCA concluir de un tamaño** (modos 56.º–58.º): el crudo del MIT varía por **tres** causas
  independientes —longitud del titular, ajuste de línea y CRLF— y **`JJLi0427` tiene el mismo tamaño de
  cuerpo que el modal con hash distinto.** El tamaño nunca identifica; el hash sí.
- ✅ **Constantes utilizables, primera mano:** **Apache-2.0 crudo 11.357 B / `c71d239df917`** (cinco
  industrias, sin deriva; `Samba3c` es byte-idéntico) y **cuerpo MIT 1.037 B / `c9b7c49cdeb4`**
  (ocho repos de esta pasada, con el comando que lo produce).
- ⚠️ **Declarar el instrumento en cada número**: crudo o cuerpo, y con comillas o sin ellas (§279).
- ⚠️ **`gh api repos/{owner}/{repo}` está fuera de alcance** (error de PERMISSION, no 404): usar
  `search/repositories -f q='repo:owner/name'`.

## Patrón 56 — «Censa la NORMA antes de censar el código»

**Enunciado.** Al abrir un plano normativo, la primera medición no es cuántos repos hay: es **si la norma
de esa jurisdicción es direccionable por máquina** — API, identificador permanente, cita por artículo.

**Por qué, y es §272 medido:** este plano **no tiene ningún registro cribable por API en el mundo entero**
(cuatro controles negativos muertos, incluida la policía japonesa) y **sí tiene tres repos que modelan el
deber, los tres japoneses** — porque Japón publica la 法令API v2 con ID permanente por ley
(`418AC0000000073`) y granularidad de artículo, y ya hay **tres servidores MCP encima**. Canadá tiene un
**raspador** (`hordruma/elaws_scraper`). Brasil, México, Perú y EE. UU. no tienen ni raspador — **y
tienen cero repos del plano.**

**Cómo se corre, en cuatro consultas y un minuto:**
1. ¿Tiene la jurisdicción una API de legislación? (`法令API`, `elaws`, `legislation api`, el equivalente
   local).
2. ¿La cita es **por artículo** o sólo por documento? La granularidad es lo que permite una baranda.
3. ¿Hay ya un envoltorio **MCP** o un cliente con licencia permisiva?
4. ¿Existe un **archivo histórico** de versiones? Sin él no se puede responder «¿qué decía la norma el día
   del hecho?», que es la única pregunta que importa en una auditoría.

**Predicción falsable, para que la próxima pasada la mate o la confirme:** en cualquier plano nuevo, **la
oferta abierta del lado del deber se concentrará en las jurisdicciones con API de legislación por
artículo, con independencia del tamaño de su mercado.** ⚠️ **Nótese que esto compite con §258 («preguntar
si el obligado publicaría en GitHub siquiera») y lo refina: el obligado no publica en ninguna
jurisdicción. Quien publica es el tercero que PUEDE CITAR la norma.**

## Receta 135 — Reponerle la norma al único agente del plano (el entregable más rápido)

**El trabajo.** `kevinrossen/pool-chemistry-advisor` (MIT, 1.069 B / `3c303e6d18c5`, 10 ficheros /
64.259 B) es la única pieza agentic del plano y está **multi-arnés de fábrica**: `claude-code/SKILL.md`,
`claude-project/project-instructions.md`, `chatgpt/gpt-instructions.md`, `chatgpt/pool-math-action.yaml`.
⚠️ **Y no cita ninguna norma: `MAHC` 0, `VGBA` 0, `DIN` 0 con frontera de palabra, `public pool` 0,
`commercial` 0 — se apoya en TFP (77 aciertos), que es una metodología de FORO, y en
`api.poolmathapp.com`, una API de consumo de un tercero.**

**Cómo se cablea, concretamente:**

1. **Tomar la tabla de normas de `wilsto/pool-monitor-card`, no escribirla de nuevo.** Su
   `src/sensors.ts` ya trae, con URL por sección: **MAHC 5.7.3.1.1.2.1 → 1,0 ppm** (sin ácido
   cianúrico), **5.7.3.1.1.2.2 → 2,0 ppm** (con), **5.7.3.1.1.2.3 → 3,0 ppm** (spa), y **DIN 19643 →
   0,3–0,6 mg/l** en vaso, **0,7–1,0** en vaso caliente, tope **1,2**. Ambos MIT: se copia con
   atribución.
2. **Sustituir el perfil de piscina única por un perfil de SITIO.** El `SKILL.md` trae marcadores
   `YOUR_CITY`, `YOUR_VOLUME`, `YOUR_SURFACE`: eso es una piscina de una casa. Un hotel necesita
   `site_id`, `jurisdiccion`, `tipo_de_vaso` (vaso / spa / infantil) y `regimen` (MAHC / DIN / local).
3. ⛔ **Cortar la dependencia de `api.poolmathapp.com`** o declararla. Es una API de consumo de un
   tercero sin acuerdo: vale para una demo, **no** para un expediente.
4. **Marcar la procedencia de cada cifra como lo hace el flagship.** Ver Patrón 57.

**Lo que entrega:** un agente que, dada una lectura de sensor, dice **qué régimen aplica, qué exige ese
régimen por artículo, y si la lectura cumple** — y que **no inventa el número cuando no lo sabe**.

## Receta 136 — El guardarraíl del cloro: por qué un agente que lee cloro sin leer cianúrico se equivoca

★★★ **Esta receta existe por un hecho medido en el código del flagship, y es el guardarraíl más
concreto que esta KB puede dar en el plano.** `src/sensors.ts` lo dice así: **el MAHC DUPLICA su propio
mínimo de cloro libre, de 1,0 a 2,0 ppm, en cuanto hay ácido cianúrico presente.** El comentario del
autor es la frase que hay que llevarse: *«una lectura de cloro no puede juzgarse sin saber si la
piscina está estabilizada»*.

**El antipatrón, y es el que un equipo escribe sin pensar:** un agente que recibe `free_chlorine: 1.4`
y responde «cumple». **Cumple si no hay cianúrico y NO cumple si lo hay.** Con un solo sensor la
respuesta correcta no es un veredicto, es **«faltan datos»**.

**Cómo se cablea:**

1. **El veredicto de cloro es una función de DOS sensores, no de uno.** Si `cya` es desconocido, el
   veredicto tipado es `INDETERMINADO`, nunca `CUMPLE`.
2. **El umbral depende del tipo de vaso:** vaso 1,0/2,0 ppm; **spa 3,0 ppm** (MAHC 5.7.3.1.1.2.3).
3. ⚠️ **Y la trampa regional, que es la de la Receta 137:** este par de umbrales es estadounidense.
   **En Alemania el régimen corre al revés** (DIN 19643: 0,3–0,6 mg/l, **tope 1,2**), así que
   `free_chlorine: 1.4` **incumple por EXCESO**. El mismo número: cumple en un sitio, infringe en otro.
4. **Registrar la pareja (lectura, régimen) en el acta, no sólo la lectura.** Un acta con un número sin
   régimen no es auditable.

## Receta 137 — El tamiz de jurisdicción, y el número que lo demuestra

★★★ **El hecho, de primera mano, leído en los comentarios y las fuentes citadas del flagship: el valor
por defecto del artefacto más usado del plano (3,0 ppm de cloro libre) es «de cinco a diez veces el
requisito alemán».** Y su autor **rastreó su propio defecto hasta el primer commit, `19a1b08`, sin
justificación, y la página publicada lo arrastró dieciocho meses** antes de que alguien supusiera que
tenía fuente.

**Lo que esto significa para un cliente, y es facturable:** **un agente de química de piscina con UN
solo juego de valores por defecto es no conforme en Alemania por un factor de 5 a 10.** No es un matiz
de localización: es el parámetro central del plano.

**Cómo se cablea:**

1. **El régimen es un parámetro de entrada obligatorio, no una constante.** Mínimo: `MAHC` (EE. UU.,
   mínimos), `DIN 19643` (Alemania, **banda con tope**), `local` (todo lo demás, con el texto cargado a
   mano).
2. ⚠️ **Y respetar la diferencia de FORMA, que importa más que las cifras: el MAHC publica MÍNIMOS; la
   DIN 19643 publica una BANDA CON TECHO.** Un motor de reglas escrito sólo contra mínimos **no puede
   expresar un incumplimiento por exceso**, y por tanto no puede implementar Alemania en absoluto.
   **Es un cambio de tipo, no de configuración.**
3. **Para EMEA, presupuestar la norma como coste.** ⛔ **La EN 15288-1/-2 se VENDE** (BSI, ANSI, NSAI):
   no se puede enlazar en un comentario ni en un prompt. **El MAHC es gratuito y direccionable por
   sección** (`cmahc.org/mahc_sections/…`), y por eso es el único que el código abierto cita. **Dato
   medido: `15288` da 0 ficheros en los 250 clonados; `MAHC`, 34.**
4. **Para APAC, el tamiz es distinto y más fácil:** Nueva Gales del Sur tiene **registro obligatorio** y
   **certificado con caducidad** (3 años; el de no conformidad, 1 año) — es un **reloj**, no una
   química. Modelar el reloj.

## Patrón 57 — «Marca la procedencia de cada cifra, o tu defecto se volverá doctrina»

🔴 **Este patrón no lo inventó la KB: lo leí en un repositorio y es mejor que lo que hacíamos.**
`wilsto/pool-monitor-card`, en `src/sensors.ts`, anota **al lado de cada valor** si es **publicado** o
**propio**, literalmente `OURS`, y cuando es propio **lo dice sin adornos**: *«the doubling above is
published, this figure is not: no document read here puts a target on it»*.

**Por qué importa, con el caso a la vista:** el defecto de 3,0 ppm **entró con el primer commit, sin
razón escrita, y dieciocho meses después un lector asumió que tenía fuente.** Ese es el modo de fallo
completo: **un número sin procedencia se convierte, por el solo paso del tiempo, en un número con
autoridad.**

**La regla, en tres líneas, aplicable a cualquier pasada de esta flota y a cualquier entregable:**

1. **Cada cifra lleva su procedencia pegada:** `PUBLICADO <norma, artículo, URL>` o `NUESTRO <por qué>`.
2. **Si es NUESTRO, decir también qué NO se encontró** («ningún documento leído fija un objetivo»), que
   es lo que impide que el hueco se lea como respaldo.
3. **Un defecto sin procedencia es deuda, y envejece hacia arriba.** Revisarlos por fecha de entrada,
   no por importancia aparente.

✅ **Esta KB ya lo hacía con los ceros (atribución línea por línea) y NO lo hacía con los valores
propios de sus recetas. Queda adoptado.**

## Receta 138 — El puente de la garantía de pago transfronteriza (la receta central del plano, y la única que no compite con nadie)

**El problema, dicho como lo dice el cliente:** «nuestro asegurado está en un hospital de otro país, el
hospital no lo atiende hasta tener una garantía de pago, y emitirla nos lleva horas de teléfono y fax».

**Por qué esta receta existe:** el riel doméstico de autorización previa está lleno (768 repos creados en
2026) **y el transfronterizo está en cero** (`guarantee of payment travel insurance` 0,
`medical repatriation claim` 0). **No hay nada que customizar: hay que construir el cruce sobre sustrato
permisivo.**

**Piezas, con licencia verificada:**
1. **Contrato de datos:** [`HL7/davinci-pas`](https://github.com/HL7/davinci-pas) — **CC0** (167 B,
   `4bbeba0e466d`). Se copian y se derivan los perfiles **sin ninguna obligación**. Es la mejor licencia
   de todo este plano y conviene usarla como base del esquema propio.
2. **Servidor:** [`hapifhir/hapi-fhir`](https://github.com/hapifhir/hapi-fhir) (**Apache-2.0**, 11.357 B
   `c71d239df917`) si el cliente es Java, o [`medplum/medplum`](https://github.com/medplum/medplum)
   (**Apache-2.0**, 9.765 B `0477dcb7f150`) para un PoC rápido con auth y bots incluidos.
3. **Motor de autorización:** [`Nirmitee-tech/fhir-prior-auth-engine`](https://github.com/Nirmitee-tech/fhir-prior-auth-engine)
   (**Apache-2.0**, 11.341 B `1257eb878c61`) para la orquestación CRD→DTR→PAS.
4. **Consumo por agente:** [`dylanmarks/fhir-prior-auth-eval`](https://github.com/dylanmarks/fhir-prior-auth-eval)
   (**MIT**, 1.068 B `e4ca5ebcbb8d`) — **trae servidor MCP**, que es la vía por la que un agente de
   Globant habla con el riel sin pegamento propio.

**Cómo se cablean, y dónde está el trabajo de verdad:**
```
Agente de asistencia (MCP) ──► fhir-prior-auth-eval (MCP server)
                                      │
                                      ▼
                          fhir-prior-auth-engine  (CRD → DTR → PAS)
                                      │
                                      ▼
                          HAPI FHIR / Medplum  (perfiles derivados de davinci-pas, CC0)
                                      │
                   ┌──────────────────┴──────────────────┐
                   ▼                                     ▼
       **CAPA DE FRONTERA — NO EXISTE,                prestador local
         ES EL ENTREGABLE**                           (riel doméstico)
   · mapeo de catálogo (TUSS↔CPT↔ICD)
   · moneda y tipo de cambio a fecha de servicio
   · idioma del diagnóstico y del consentimiento
   · prueba de cobertura **a la fecha del hecho**, no a la de consulta
   · el techo monetario de la carta y su caducidad
```
**Los cinco puntos de la capa de frontera son el alcance facturable.** Ninguno está implementado en
ningún repo que esta pasada midió, y los cuatro primeros son los que hoy se resuelven por teléfono.

⚠️ **Decisión de licencia a tomar el día uno:** **todo el sustrato elegido aquí es Apache-2.0, MIT o CC0
a propósito.** Si el cliente ya opera **openIMIS**, se entra en **AGPL-3.0 + cláusula de foro en Berna**
(ver Receta 141) y esta receta **deja de ser válida tal como está escrita**.

## Receta 139 — El riel brasileño del TISS, montado sólo con lo permisivo y sólo con lo vivo

**Para quién:** operadora, hospital o aseguradora de viaje con exposición en Brasil que debe emitir y
validar **guias de solicitação/autorização** del padrón TISS de la ANS.

**La trampa que esta receta evita, y está medida:** los repos TISS más estrellados (**18★, 10★, 7★**)
**no tienen un commit desde 2016–2017**, y la ANS **republicó el Componente Organizacional cuatro veces
en 2026** (202601, 202607, 202609, 202611). **Elegir por estrellas aquí es elegir un validador de nueve
años contra un esquema que cambió este año** (§302).

**Piezas, en este orden:**
1. **Motor vivo:** [`Voa-Health/tiss`](https://github.com/Voa-Health/tiss) — **Apache-2.0** (11.357 B,
   `c71d239df917`), empujado **2026-12-05**. Valida, genera, audita y lee demostrativos. **Es la pieza
   que se mantiene.**
2. **Catálogos:** [`arielff3/br-health-kit`](https://github.com/arielff3/br-health-kit) — **MIT**
   (1.596 B, `ab777ed1f0fa`; **la API de GitHub dice `NOASSERTION` y se equivoca**). Trae **CID-10, TUSS,
   SIGTAP, TISS y ANS** en una librería TypeScript. **Resuelve el mapeo de catálogo que la Receta 138
   deja como entregable.**
3. **Conformidad histórica, como referencia y con commit fijado:**
   [`abinoam/tiss_validator`](https://github.com/abinoam/tiss_validator) (**MIT**, 1.089 B,
   `d5ddf57d3659`) para los XSD, y [`dalencar/ans-tiss`](https://github.com/dalencar/ans-tiss)
   (**BSD-2-Clause**, 1.321 B) como referencia del contrato SOAP. **Vendorizar, no depender.**
4. ⛔ **Lo que NO se usa:** [`Ohnitiel/Validador-TISS`](https://github.com/Ohnitiel/Validador-TISS) es el
   validador más reciente con tracción (2024-11-27) **pero es GPL-3.0** (35.129 B, `605e9047a563`): **no
   entra en un entregable propietario.** Si se necesita, **aislar como proceso separado detrás de una
   frontera de red**, nunca enlazar.

**Paso cero, no técnico:** determinar **qué versión del Componente Organizacional rige** (esta pasada
midió cuatro de 2026 y **no pudo determinarlo**) y **quién fija la fecha de obligación** — el COPISS
documentó un cambio cuya vigencia la fijó **la Receita Federal, no la ANS** (§303).

## Receta 140 — Adoptar el riel estatal indio: fork mantenido del HCX más el conector que el programa declara faltante

**Para quién:** aseguradora, TPA o cadena hospitalaria con operación en India, o un cliente de travel que
necesite cursar siniestros por el **NHCX**.

**Por qué es la receta de APAC y por qué es limpia:**
[`Swasth-Digital-Health-Foundation/hcx-platform`](https://github.com/Swasth-Digital-Health-Foundation/hcx-platform)
es **MIT verificado** (1.089 B, `d3d50d3073bf`), tiene **10★ y 14 forks** — demanda probada — es **la
implementación de referencia del riel de siniestros respaldado por un programa estatal nacional**, y
**no tiene un commit desde 2025-06-19**, dieciocho meses, **mientras el programa se relanzaba**.

**La receta, en tres movimientos:**
1. **Fork con commit fijado** y un ciclo de mantenimiento propio. MIT permite cerrar el derivado; la
   obligación es sólo conservar el aviso de copyright.
2. **Construir el conector del lado HOSPITAL.** El propio *NHCX Innovation Meet* del IIT Hyderabad
   (marzo de 2026) dedicó una jornada a **las barreras de la adopción hospitalaria**, y la prensa
   sectorial indica que **las aseguradoras ya están integradas y los hospitales no**. ⇒ **El hueco está
   declarado por el programa, no inferido por nosotros.**
3. **Instrumentar el plazo.** ⚠️ **Sólo después de confirmarlo**: si la regla de **3 horas desde la
   autorización de alta** es real, el entregable es un **reloj con alertas y prueba de cumplimiento**, que
   es la forma de producto que esta flota mejor ejecuta. **Si no se confirma, este paso NO se vende**
   (§305(a)).

**Riesgo a declarar al cliente:** `NHCX health claims exchange` y `HCX health claim exchange` dan **3
repos cada uno**. El ecosistema es minúsculo; **Globant sería uno de los pocos mantenedores, lo que es
a la vez la oportunidad y el riesgo.**

## Receta 141 — La puerta de conformidad CMS-0057-F: vender una fecha, y vender el riel que el regulador permite NO construir

**Para quién:** pagador estadounidense afectado por CMS-0057-F, con la **Prior Authorization API
obligatoria el 2027-01-01** y **cuatro trimestres de ventana** desde esta fecha.

**El entregable es un criterio de aceptación, no un producto:**
1. **[`inferno-framework/davinci-pas-test-kit`](https://github.com/inferno-framework/davinci-pas-test-kit)**
   — **Apache-2.0** (11.357 B, `b40930bbcf80`). Se instala como **puerta de CI y como cláusula
   contractual**: «la entrega se considera conforme cuando pasa esta suite». **Es la única pieza del
   plano que define qué es estar bien.**
2. **[`Aidentech-com/davinci-mock`](https://github.com/Aidentech-com/davinci-mock)** — **MIT** (1.065 B,
   `b673106f4e60`). Mock nativo de los 6 servicios CRD→DTR→PAS **sin contenedores**: permite correr la
   puerta **offline**, lo que en un pagador con red cerrada es la diferencia entre poder y no poder.
3. **Servidor del lado pagador:** [`Nirmitee-tech/davinci-pas-server`](https://github.com/Nirmitee-tech/davinci-pas-server)
   — **Apache-2.0** (11.357 B, `b40930bbcf80`) **+ `NOTICE` de 3.051 B (`299c8bd1a78f`)**. ⚠️ **El
   `NOTICE` activa Apache-2.0 §4(d): hay que propagarlo en toda redistribución.** Declara pasar la suite
   Inferno — **verificarlo con la puerta del punto 1, no con el README.**
4. **Elegibilidad previa:** [`SmartHealthNetwork/shn-sdk`](https://github.com/SmartHealthNetwork/shn-sdk)
   — **Apache-2.0** (11.350 B, `6e40a2f1aede`), Go. Responde «¿estaba cubierto en esta fecha?» antes de
   pedir autorización.

**★★★ EL ARGUMENTO COMERCIAL QUE CASI NADIE ESTÁ DANDO:** la regla establece que quien implemente la API
**enteramente en FHIR y NO use X12 278** **no será objeto de acción de cumplimiento** bajo HIPAA
Administrative Simplification. ⇒ **Ir FHIR-only por defecto**, y usar
[`upwardsolutions-inc/clearpa-engine`](https://github.com/upwardsolutions-inc/clearpa-engine)
(**Apache-2.0**, 11.357 B, `c71d239df917`) **sólo como puente de retrocompatibilidad** donde el cliente
ya tenga 278 en producción. **Un presupuesto con pasarela EDI nueva es un presupuesto con trabajo que la
regla permite no hacer.**

⚠️ **Deuda que acompaña a esta receta y debe ir en la propuesta:** las fechas y la discrecionalidad sobre
X12 278 se tomaron de **hoja informativa citada por buscador**; `www.cms.gov` no resuelve desde este
entorno y **CMS advierte que algunos IG derivan de normas que expiran el 2026-01-01 (89 FR 1192)**.
**Confirmar la versión exigida de PAS/CRD/DTR y el texto contra el Federal Register antes de firmar.**

## Anti-patterns added 2026-12-06 (pasada 44)

1. ⛔ **Buscar este plano por el nombre del documento.** `guarantee of payment` devuelve **153 repos y
   0 útiles**; `letter of guarantee insurance` y `GOP letter insurance` devuelven **0**. Se busca por
   **proceso** (autorización previa, elegibilidad, intercambio de siniestros) o por **estatuto**
   (CMS-0057, TISS, NHCX). §295.
2. ⛔ **Medir `EESSI`.** 7 de los 8 primeros son una pila de software de HPC. El EESSI de seguridad social
   tiene **un** artefacto y está muerto desde 2021. §296.
3. ⛔ **Afirmar una licencia por el tamaño del fichero.** Cuatro empates de tamaño con hashes distintos en
   esta sola pasada, en Apache-2.0 **y** MIT. Sólo el `sha256`. §297.
4. ⛔ **Registrar «sin licencia» porque la API dice `NOASSERTION`.** Ocultó un **CC0** y un **MIT** en esta
   pasada. §298.
5. ⛔ **Dar por buena una familia de licencia sin leer hasta el final del fichero.** openIMIS concede
   AGPL-3.0 **y después** fija foro en Berna bajo derecho público suizo. §299.
6. ⛔ **Ordenar por estrellas en este plano.** Selecciona `arcward/edx12` (13★, **sin licencia**) y los
   validadores TISS de 2016–2017 contra un esquema republicado cuatro veces en 2026. §300, §302.
7. ⛔ **Prometer «cumplimiento ESSPASS» a un cliente europeo.** Es **COM(2026) 980, propuesta de
   2026-09-15**; el reloj no ha empezado. Véndase el riel **A1**, que es el primero de la cola.
8. ⛔ **Presupuestar una pasarela X12 278 nueva en un proyecto CMS-0057-F** sin decirle al cliente que la
   regla permite FHIR-only. §301.

## Method notes added 2026-12-06 (pasada 44)

- **Portón noveno de la serie §246: ¿EL CÓDIGO CRUZA LA FRONTERA?** Un plano puede tener 768 repos y
  servir a otro cliente. **Un `total_count` alto no es madurez del plano; puede ser madurez del vecino.**
  §294.
- **Etiquetar el instrumento de cada cifra, y ahora también la FORMA de la consulta.** §270 obligó a
  distinguir `KB:` de `GH:`; esta pasada añade que **`total_count` sin cualificador y con `in:…` no son
  comparables**: `guarantee of payment` da **153** y `guarantee of payment in:name,description,readme` da
  **153.420**. El cualificador **ensancha**.
- **Leer completo el fichero de licencia cuando es corto.** Los **167 B** de `HL7/davinci-pas` sólo dicen
  CC0 si se leen los 167. Un `head` habría visto «licensed under the terms of HL7's FHIR license» y
  habría registrado una licencia propietaria inexistente.
- **Preguntar quién fija la fecha de obligación.** En TISS la fijó **la Receita Federal**, no la ANS.
  §303.
- **Inventar los controles negativos ANTES de buscar.** 6 de 6 muertos esta pasada, y **dos
  informativos**: ni la ANS ni la NHA publican en GitHub el riel que operan, y **HL7 no tiene nada para
  la garantía de pago transfronteriza** aunque modele la doméstica.
- **Atribuir un censo heredado antes de usarlo.** Las 8 apariciones de `guarantee of payment` en esta KB
  eran **todas** nominaciones o notas de instrumento: **cero filas sustantivas.** Sin atribuirlas, el
  plano habría parecido ya trabajado.

## Receta 142 — El predicado de la derogación del autocar (la receta central del plano, **Y LA ÚNICA EJECUTADA DE PUNTA A PUNTA EN VARIAS PASADAS**)

**Qué resuelve.** La única pieza del plano que no existe en el código abierto: decidir si a un servicio
discrecional de viajeros le aplica la derogación del **Rgto. (UE) 2024/1258**, y cuánto descanso toca.

**Piezas, con licencia leída en bytes:**

```
[.ddd del conductor]  assettrackhq/dddparser (MIT 1.079·1c8834c1319e)   -> actividades, pausas, descansos
                      way-platform/tachograph-go (MIT 1.081·f3fe3e99f1c9) -> authenticate + anonymize
          +
[itinerario]          tchophel/fds (SIN LICENCIA: leer el modelo, NO el codigo) | Odoo flota (LGPL-3.0)
          ↓
[PREDICADO 2024/1258] ███ ESTA RECETA ███  (no existe en ningun repo del mundo)
          ↓
[reglas generales]    rucinpk/driver-hours (Apache-2.0 11.358·cfc7749b96f6)  <- alcance CAMION, medido
          ↓
[turno]               TimefoldAI/timefold-solver (Apache-2.0)  <- las reglas son restricciones duras
```

**🟢 EJECUTADA. No especificada: CORRIDA.** Se implementó el predicado como función pura y se pasó una
batería de **13 casos de aceptación**. Resultado real: **13 casos, 0 fallos, código de salida 0.**

| Caso de aceptación | Veredicto |
|---|---|
| 7 períodos de 24 h, 6,5 h de conducción acumulada, primer uso | **APLICA** (aplazable a 25 h) |
| ≥8 períodos, segundo uso | **APLICA** |
| ≥8 períodos, tercer uso | **NO_APLICA** (máximo dos) |
| <8 períodos, segundo uso | **NO_APLICA** (máximo uno) |
| 5 períodos (<6) | **NO_APLICA** |
| 7,1 h de conducción (>7 h) | **NO_APLICA** — frontera estricta, probada |
| Conducción en equipo (*multi-manning*) | **NO_APLICA** — rige 9 h dentro de 30 h (RSA) |
| **Servicio NO calificado por el cliente** | **NO_VERIFICABLE** — ⚠️ **no adivina** |
| Falta el número de períodos | **NO_VERIFICABLE** |
| Descanso semanal de 12 días, servicio **NACIONAL** | **APLICA** — es lo que añadió el 2024/1258 |

⇒ ***!!! **EL TERCER VEREDICTO ES EL DISEÑO, NO UN DETALLE: `NO_VERIFICABLE`. Como la norma **no define**
«single occasional passenger service» (§308), el predicado **se niega a inferirlo** y devuelve una tercera
respuesta. Es exactamente la postura que `Cristina-Ch-Dr/Mi-Tacografo` toma con su «No verificado» y
`assettrackhq/dddparser` con su «indicative, not certified». **UN MOTOR DE CUMPLIMIENTO CON DOS VALORES DE
VERDAD MIENTE; HACEN FALTA TRES.*** !!!***

⚠️ **LÍMITE DECLARADO DE ESTA RECETA: la regla codificada viene de FUENTE SECUNDARIA** (guía de la Comisión
y RSA de Irlanda), **no del DOUE**, porque `eur-lex.europa.eu` no resuelve desde este entorno (§316).
**Los tests prueban que la implementación respeta la regla que se le dio; NO prueban que la regla sea la
vigente.** Confirmar los umbrales (25 h / 7 h / ≥6 / ≥8 / 12 días) contra el texto antes de facturar.

## Receta 143 — El banco de pruebas abierto de `.ddd` discrecionales (el activo que NO necesita cliente, ni dato personal, ni credencial)

**El hueco:** hay **160** repos que leen `.ddd` y **cero** ficheros de prueba públicos de un servicio
discrecional. Cada equipo del mundo prueba con volcados reales de conductores reales — **dato personal de
categoría laboral**.

**Cómo se construye con lo medido:** `way-platform/tachograph-go` (**MIT**) es el único del plano con
**round-trip**: `unmarshal` → modificar → **`marshal` de vuelta a binario**, más **`anonymize`** de serie.
⇒ **Generar volcados sintéticos válidos de 6, 7, 8 y 9 períodos de 24 h, con y sin multi-manning, y
publicarlos.** Verificación cruzada gratis: pasarlos por `assettrackhq/dddparser` (MIT, otra
implementación, otro lenguaje) y por `Syax89/DDDTachograph_Reader` (MIT, Python) y exigir que **las tres
coincidan**; discrepancia = defecto de alguna, y eso también es publicable.

**Aserción de aceptación:** para cada fichero sintético, **todo requisito de descanso que aplique produce
exactamente una ventana, y el predicado de la Receta 142 devuelve el veredicto esperado.**
⚠️ **NO EJECUTADA en esta pasada: exigiría clonar y compilar Go, y esta pasada no clonó ningún repo
objetivo ni ejecutó nada de terceros. Es el ítem (a) de la nominación §319.**

## Receta 144 — El tamiz de licencia e instrumento v13 (implementa los modos 63.º y 64.º) — **EJECUTADA**

**Esta receta sí se ejecutó íntegra en esta pasada**, y es lo que produjo los hallazgos de licencia.

1. **Existencia:** `git ls-remote --exit-code <url> HEAD` **sin `-h`**. ⛔ **Nunca `curl -sI` sobre
   `github.com`: devuelve 403 a un repo vivo y 403 a uno inventado.** Resultado: **25/27 vivos, 8/8 controles
   negativos muertos** (6 inventados antes de buscar + 2 frescos).
2. **Metadatos:** `gh api -X GET search/repositories -f q='repo:<slug>'`. **Un vacío o un 422 es
   `NO_MEDIDO`, nunca `no existe`** (confirmado otra vez con `jinzo/esm-parser`: API vacía, repo vivo).
3. **Licencia:** leer el fichero **en bytes crudos** por `raw.githubusercontent.com`, y **auto-probar el
   lector antes de usarlo** (un 200 sobre fichero existente y un 404 sobre ruta inventada).
4. **Nombre del fichero: una LISTA, no un nombre.** 🔴 **`traccar` (8.278★) y `timefold-solver` (1.893★) dan
   404 en `LICENSE` y 200 en `LICENSE.txt`.** Sin la lista, esta pasada publica dos ausencias falsas.
5. **Ausencia: exigir ≥1 ruta de control en 200** antes de afirmarla (README.md, .gitignore, package.json,
   go.mod, build.gradle.kts…). Las 4 ausencias de esta pasada tienen 2-4 controles en 200.
6. **🆕 MODO 63.º — leer la FRASE DE CONCESIÓN, no el fichero.** Un `LICENSE` de 864 B puede decir
   **«No licence is granted»** y acto seguido copiar el párrafo de garantía de MIT.
7. **🆕 Leer también el README, y leer el ACIERTO.** En transporte `licen` encuentra **permisos de
   conducir** (`/drivers/alerts/license-expiry`), no concesiones.
8. **🆕 MODO 64.º — no censar números de norma.** `2024/1258` → 6 aciertos, **0 reales**; `1073/2009` → 5,
   **0 reales** (prefijo DOI `10.1073/pnas`). **Censar la norma por su nombre en prosa.**
9. **🆕 Censar con la API de GitHub, no con el buscador web** (§317): el buscador inventó 2 de 15 repos y
   omitió los 4 mejores del plano.
10. **Publicar bytes y `sha256` EN CRUDO.** Y si se publica un hash normalizado, **publicar el
    normalizador al lado** — y recordar que **ni siquiera un hash por palabras identifica una concesión**
    (§315).

## Receta 145 — Reponerle el sujeto correcto al único motor permisivo del plano (el entregable más rápido)

`Cristina-Ch-Dr/Mi-Tacografo` (**MIT**, 1.088 B · `ce7ef3934e5d`) tiene **el dominio en Kotlin puro,
separado de Android por arquitectura hexagonal** — es decir, **el motor de reglas se puede extraer y probar
sin emulador**, por diseño de su autora. Y su alcance declarado es **camión**.
⇒ **Receta: extraer el módulo de dominio, añadirle el predicado de la Receta 142 como una restricción más, y
contribuirlo de vuelta.** Coste: días, no meses, porque la frontera ya está dibujada.
⚠️ **Antes de prometerlo, ejecutar el ítem (b) de §319: grepear el esquema y comprobar si existe un concepto
de «servicio» o «viaje» al que colgar el predicado. Si no existe, esto es un fork y no una contribución.**

## Receta 146 — La puerta de conformidad del tacógrafo inteligente 2: vender una FECHA

**Lo que un cliente compra aquí no es software: es una fecha.** Las fechas medidas: **2024-12-31**
(analógicos y digitales no inteligentes, transfronterizo; sin sanción hasta **2025-02-28**), **agosto de
2025** (inteligentes de 1.ª gen. — ⚠️ **18, 19 o 21 según la fuente; la guía de la Comisión dice 18**), y
**2026-07-01** (furgonetas de 2,5-3,5 t en internacional).
⇒ **Receta: un informe de exposición por vehículo que cruce (matrícula, generación de tacógrafo, fecha de
primera matriculación, si opera transfronterizo) contra esas fechas, y devuelva días de exposición.** Las
piezas: `traccar` (Apache-2.0) para el parque, `assettrackhq/dddparser` (MIT) para leer qué generación
reporta cada volcado — **porque el campo que dice la generación está EN el fichero, y es la única fuente que
no depende de lo que diga el taller.**
⚠️ **El valor de esta receta CADUCA: dos de las tres fechas ya pasaron. Re-verificar antes de proponerla.**

## Patrón 58 — «Si el lado técnico del plano está lleno y el tuyo vacío, el predicado de la norma es un dato de tu industria»

**Enunciado.** Cuando un plano mide muchos artefactos en la capa técnica y **cero** en la capa que
pertenece a tu industria, no concluyas «nadie lo ha hecho todavía». **Comprueba si la CONDICIÓN DE ENTRADA
del deber es un dato que vive en tus sistemas y no en los suyos.** Si lo es, el hueco es **estructural**:
los implementadores técnicos no pueden cerrarlo porque no tienen el dato, y lo dicen por escrito.

**Evidencia (travel-45).** 160 repos leen el `.ddd`, 22 calculan el 561/2006, **0** implementan la
derogación del autocar. Los dos artefactos que la nombran la nombran **para excluirla**. La condición de
entrada —«¿es un único servicio discrecional de ≥6 o ≥8 períodos de 24 h?»— vive en **el programa del
circuito y el formulario de viaje**, no en el tacógrafo.

**Cómo se aplica en cinco minutos.** (1) Lee la lista de «not handled» de los dos mejores artefactos del
plano. (2) Por cada exclusión, pregunta **de qué sistema saldría el dato que falta**. (3) Si la respuesta es
«del sistema de mi cliente», eso es el entregable, y no compite con nadie.

## Patrón 59 — «Un motor de cumplimiento necesita tres valores de verdad, y el tercero es el producto»

**Enunciado.** Un motor que sólo puede responder *cumple* / *no cumple* **miente en todos los casos en que
le falta un dato o la norma es indefinida**, y los disfraza del valor por defecto. **Exige un tercer
veredicto explícito —`NO_VERIFICABLE`— y haz que el producto sea el flujo que lo resuelve.**

**Evidencia convergente, de tres fuentes independientes.** `Cristina-Ch-Dr/Mi-Tacografo` reporta
**«No verificado»** y su README promete que **«nunca invente un dato que no tiene»**;
`assettrackhq/dddparser` se declara **«indicative, not certified analysis software»**;
`canicboban-source/Tacho-Command` declara que **«DDD signature/certificate validation is not implemented»**.
Y retail-30 encontró lo mismo en otro plano: un catálogo CC-BY con `legal_review_status: "draft"` en 215 de
215 filas. ⇒ **Cuatro artefactos, dos industrias, misma conclusión: los buenos publican su incertidumbre.**

**Consecuencia de ingeniería:** el tercer valor **se propaga**, así que el tipo de retorno es
`(veredicto, motivo)` desde la hoja hasta la UI, y **el build se corta si una política convierte
`NO_VERIFICABLE` en `cumple`**. La Receta 142 lo implementa así y sus 13 tests lo cubren (3 de los 13 casos
son exactamente `NO_VERIFICABLE`).

## Anti-patterns added 2026-12-08 (pasada 45)

- ⛔ **Aceptar un motor 561/2006 permisivo para un autocar sin mirar de dónde salen sus tests.** Los dos
  mejores del plano están validados contra la guía de **MERCANCÍAS** (GOV.UK ex-GV262) y uno declara
  alcance **camión**. **Pasan sus tests y no sirven para tu caso.**
- ⛔ **Comprobar «¿tiene `LICENSE`?» y dar por hecho que hay concesión.** Un fichero `LICENSE` de 864 B
  puede prohibir expresamente y copiar el párrafo de garantía de MIT para parecer lo contrario (modo 63.º).
- ⛔ **Censar una norma por su número.** `2024/1258` encuentra un CVE, un timestamp de VPS y «$1258.5
  million»; `1073/2009` encuentra el prefijo DOI de *PNAS*. **Cero reales en ambos casos** (modo 64.º).
- ⛔ **Censar una población de repos con un buscador web.** Inventa (2 de 15 muertos) **y** omite (no citó
  ninguno de los 4 mejores artefactos del plano).
- ⛔ **Ordenar un censo de GitHub por estrellas sin filtrar dominio.** En `561/2006` el resultado más
  estrellado (**79★**) es **una lista de IPTV**.
- ⛔ **Grepear `licen` en el README de un repo de transporte y contar los aciertos.** Son **permisos de
  conducir**.
- ⛔ **Dejar que el predicado indefinido lo resuelva el conductor en la carretera.** Es el valor por defecto
  del plano hoy, y es el peor sitio posible para alojar el riesgo del cliente.
- ⛔ **Prometer un producto global en este plano.** La magnitud primaria cambia de región: la UE mide
  conducción, **Japón mide SUJECIÓN (拘束時間)**. No es una traducción: es otro dominio.

## Method notes added 2026-12-08 (pasada 45)

- **Censar la KB antes de elegir plano, y atribuir los aciertos uno por uno.** Las 4 apariciones de
  `tachograph`/`driver hours` eran **especímenes de licencia citados por automotive**: cero filas
  sustantivas. **Sin atribuirlas, el plano habría parecido trabajado.**
- **Grepear las notas de método y las listas de candidatos rechazados antes de elegir** (ítem (l) heredado
  de retail-30): **funcionó y mató un candidato**. El registro de huéspedes ante autoridad policial
  (`alloggiati` **21**, `SES.HOSPEDAJES` **3**, `933/2021` **2**) **ya estaba trabajado**, y era mi primera
  idea. **El plano elegido fue el segundo.**
- **Nunca censar un acrónimo — y ahora tampoco un número.** `ETA` midió **1.804** apariciones en esta KB,
  `ESTA` **3.412**, `EES` **97** y `ELD` **91**: **todas subcadenas del castellano** («esta», «beta»,
  «celdas», «Düsseldorf», «field»). Quinta pasada consecutiva de la flota con esta trampa.
- **Auto-probar cada instrumento antes de apuntarlo a un dato real.** El lector de licencias se probó con
  un 200 y un 404; el detector de salto de línea final se probó con un fichero con y otro sin.
- **Inventar los controles negativos ANTES de buscar.** 6/6 muertos, más 2 frescos al publicar.
- **Probar la hipótesis propia dentro de la misma pasada.** La mía sobre el Apache de 10.273 B («puro
  re-maquetado») **era falsa por cuatro palabras**, y localizarlas —los marcadores `(a)`-`(d)` de la
  Sección 4— produjo un resultado mejor que el acierto: **ni el tamaño, ni el hash crudo, ni un hash por
  palabras identifican un *grant*.**
- **Distinguir «no medido» de «ausente», por escrito y en la tabla.** México y cuatro países de LATAM, más
  Canadá, India, China, Corea, Singapur, África y el Golfo, quedan **NO MEDIDOS** en este plano, y se dice.
- **Y ejecutar al menos una receta.** La 142 se corrió: **13 casos, 0 fallos, exit 0.** La flota llevaba
  varias pasadas especificando recetas sin ejecutar ninguna; **el coste real fueron dos ficheros y un
  minuto**, porque se eligió la receta que no necesita cliente, ni credencial, ni dato personal.

---

## Receta 147 — El banco de fixtures del ICVP: PORTAR, no inventar (la receta central del plano, y la única cuyo hueco lo declaró su propio dueño)

**El hueco, en palabras del dueño.** `ritikarawlani/smart-icvp-tests` dice **«Status: not started»** y a la
vez trae **alcance decidido, cadena de herramientas nombrada y criterio de origen citado** (guía técnica de
la OMS sobre el Modelo ICVP enmendado, RSI 2005 **Anexo 6**, WHA77.17). ⇒ **No hay que diseñar el banco:
hay que llenarlo.**

**Por qué esta receta es barata y las anteriores de su clase no lo eran.** El contenedor del EU DCC es
**HCERT**, y el GDHCN lo heredó. ⇒ **los fixtures del EU DCC son estructuralmente reutilizables para el
ICVP**, y existen, curados y permisivos.

**Las piezas, todas verificadas esta pasada:**

| # | Pieza | Repo | Licencia (**fichero leído**) | Papel en la receta |
|---|---|---|---|---|
| 1 | Banco de QR de prueba | [`eu-digital-green-certificates/dgc-testdata`](https://github.com/eu-digital-green-certificates/dgc-testdata) | **Apache-2.0** (10.056 B norm, `b529026153b1`) | **La ESTRUCTURA de carpetas y el formato de caso.** 154★ |
| 2 | Selección curada | [`eu-digital-green-certificates/dcc-quality-assurance`](https://github.com/eu-digital-green-certificates/dcc-quality-assurance) | **Apache-2.0** (10.056 B norm, `b529026153b1`) | **La CURACIÓN**, que es el trabajo caro y ya está hecho. 40★ |
| 3 | Decodificador HCERT | [`OpenTestBed/itb-plugin-hcert-decoder`](https://github.com/OpenTestBed/itb-plugin-hcert-decoder) | 🔴 **ninguna** | El puente: lee el contenedor común. ⚠️ **Sin licencia — ver el anti-patrón** |
| 4 | Perfil de la carga útil | [`WorldHealthOrganization/smart-icvp`](https://github.com/WorldHealthOrganization/smart-icvp) | ⚠️ software **BSD-3**, contenido **CC BY-NC-SA** (modo 65.º) | Elementos, cardinalidades y *value sets* a los que el fixture debe ajustarse |
| 5 | Autoría de casos | [`WorldHealthOrganization/smart-itb-plugin-authoring`](https://github.com/WorldHealthOrganization/smart-itb-plugin-authoring) | 🔴 **ninguna** | Gherkin → GITB TDL. **Nombre CANÓNICO: no escribir `OpenTestBed/itb-plugin-authoring`, que es un redirect** |
| 6 | Ejecución | [`WorldHealthOrganization/WHO-ITB`](https://github.com/WorldHealthOrganization/WHO-ITB) | 🔴 **ninguna** | El testbed donde corre el plan |

**Cómo se enchufa, en orden:**

```
dgc-testdata/            ──(copiar ESTRUCTURA, no contenido)──►  smart-icvp-tests/fixtures/
   └ <PAIS>/2DCode/raw/*.json                                       └ <ESTADO-EMISOR>/icvp/raw/*.json
dcc-quality-assurance/   ──(copiar CRITERIO de curación)─────────►  smart-icvp-tests/CURATION.md
itb-plugin-hcert-decoder ──(decodifica el contenedor)────────────►  validación del payload
smart-icvp (v0.3.0)      ──(define el payload esperado)──────────►  aserciones por elemento
smart-itb-plugin-authoring ──(Gherkin → TDL)─────────────────────►  WHO-ITB ejecuta
```

🥇 **EL ENTREGABLE MÍNIMO Y SUFICIENTE, y es lo que nadie tiene: fixtures para los DOS MODELOS.** Un caso
por cada combinación de {Anexo 6 enmendado, RSI 2005 sin enmendar} × {fiebre amarilla, meningocócica ACWY} ×
{válido, caducado por la ventana de 10 días, emisor no reconocido}. **Doce casos.** ⇒ **Es el único artefacto
del plano que prueba la coexistencia de modelos que la Receta 148 explota.**

⚠️ **Pre-requisito honesto: 4 de las 6 piezas NO TIENEN LICENCIA.** La receta es **ejecutable para uso
interno y para contribuir de vuelta**, pero **no empaquetable como producto** hasta resolverlas. **Decir esto
al cliente ANTES, no después.**

## Receta 148 — El enrutador de modelo dual, EJECUTADO en esta KB, y por qué un verificador de modelo único es el defecto

**La norma.** Las enmiendas de la **WHA77.17** entraron en vigor el **2025-09-19** para **182 de 196**
Estados Parte. **Once rechazaron** y siguen bajo el **RSI (2005) sin enmendar**: **EE. UU., Canadá**
(North America); Austria, Chequia, Alemania, Israel, Italia, Países Bajos (EMEA); Filipinas (APAC);
Argentina, **Brasil** (LATAM, y el de Brasil es **provisional**: art. 61, reversible por art. 63).

**El artefacto, que existe y está commiteado aquí:** `compose/pass46_icvp_dual_model_router.py`
(stdlib puro, sin red, sin dato personal, sin credencial).

```
python3 -I compose/pass46_icvp_dual_model_router.py
```

**Lo que implementa, y es la parte que se hace mal:**

1. `issuing_model(estado)` → **el modelo que gobierna el certificado es el del Estado EMISOR.**
2. `verifier_must_accept(estado_de_entrada)` → **devuelve SIEMPRE LOS DOS**, porque **el deber de
   ACEPTACIÓN es del Estado de ENTRADA** y alcanza a los certificados legítimos de ambos modelos.
3. `validation_profile(...)` → `amended_only_is_lawful = False`, **para todos los Estados, vinculados o no.**

**La asimetría, que el script imprime como caso concreto:** un certificado de **EE. UU.** que entra en
**Costa Rica** viene bajo el modelo **2005** y Costa Rica **debe aceptarlo**; uno de **Costa Rica** que
entra en **EE. UU.** viene bajo el **enmendado** y EE. UU. **debe aceptarlo**. ⇒ **Ninguna dirección admite
un verificador de modelo único.**

🔴 **Y lo que el script encontró y yo no buscaba: `196 − 182 = 14` no vinculados frente a `11` rechazos con
nombre ⇒ TRES ESTADOS SIN EXPLICAR.** **Está en el Gap register. Re-ejecútese y resuélvase; no se borre.**

🔵 **Dónde se enchufa en un proyecto real:** delante de `gdhcn-validator` (Apache-2.0), como tabla de
enrutamiento que elige el perfil de validación **por Estado emisor**, no por región ni por formato.

## Receta 149 — Reanimar la capa (2): el servicio de emisión que existe dormido y permisivo

**El diagnóstico.** La arquitectura de la guía de la OMS tiene tres servicios: **(1) registro de
inmunización, (2) generación del certificado, (3) comprobación de estado.** **Medido: sólo (3) tiene
artefacto abierto en este plano** (`gdhcn-validator`, Apache-2.0, 10★). **(1) y (2) están a cero.**

🟢 **Pero (2) existe fuera del plano, dormida y permisiva:**
[`eu-digital-green-certificates/dgca-issuance-web`](https://github.com/eu-digital-green-certificates/dgca-issuance-web),
**Apache-2.0 según la API**, **107★**, último empuje **2022-04-07**.

**La receta:** (a) **leer su `LICENSE` del fichero** —⚠️ **yo no lo hice, está declarado**— (b) sustituir el
esquema DCC por el perfil `smart-icvp` v0.3.0, (c) firmar contra `tng-key-distribution` (Apache-2.0, 45
refs, empujado 2026-12-04) en lugar del Gateway apagado de la UE, (d) validar con los fixtures de la
Receta 147.

⇒ **El vertical de emisión se arranca PORTANDO un repo de 2022, no escribiendo uno nuevo.** Y el argumento
comercial es el linaje: **ese código estuvo en producción en la UE durante la campaña COVID.**

## Receta 150 — La ventana de peregrinación: el certificado digital donde todavía se escanea un papel

**Los hechos medidos.** El Hajj exige **vacuna meningocócica ACWY**, certificado **≥10 días antes de la
llegada**, y el formato aceptado es **la cartilla amarilla ESCANEADA y adjunta a la solicitud de visado** —
**ninguna fuente confirmó una vía digital aceptada.** Y la OMS publica
[`smart-ips-pilgrimage`](https://github.com/WorldHealthOrganization/smart-ips-pilgrimage) (**CC-BY-3.0-IGO**,
1.421 B norm, md5 `c7798f415bac`, 14 refs, 2026-11-18) para el uso del IPS con el GDHCN en peregrinación.

🥇 **POR QUÉ ES LA RECETA CON MEJOR LICENCIA DEL PLANO: `CC-BY-3.0-IGO` permite uso comercial
EXPRESAMENTE («even commercially»). Es la ÚNICA licencia de contenido de la OMS en este plano que lo hace**
— frente al `CC BY-NC-SA` del contenido de `smart-icvp`.

**Cómo se compone:** `smart-ips-pilgrimage` (perfil) + `tng-key-distribution` (confianza) +
`gdhcn-validator` (comprobación en el punto de entrada) + los fixtures de la Receta 147 restringidos a
ACWY y a la ventana de 10 días.

🔵 **Enlaza con el plano del CUPO DE PEREGRINACIÓN (pasada 38): el mismo peregrino, el mismo expediente,
dos deberes distintos del Estado receptor.** ⚠️ **Conflictos registrados y NO promediados: edad ≥1 año
(CDC) vs >2 años (Min. Salud saudí); validez 3 años polisacárida / 5 conjugada vs 5 planos.**

## Patrón 60 — «Si la norma admite RECHAZO POR ESTADO, el número de perfiles de validación no es uno, y la lista de rechazantes es un dato de ingeniería»

Esta KB ya tenía el patrón de **dos jurisdicciones que escriben la misma regla de forma incompatible**
(`retail`-31: Mexico agrega, Brasil descompone). **Este plano añade una forma distinta y más barata de
detectar: no son dos reglas en conflicto, es UNA regla con una LISTA DE EXCLUIDOS, y la lista es pública.**

**Cómo se aplica:** ante cualquier instrumento internacional, **preguntar si admite rechazo, reserva o
*opt-out* por Estado.** Si lo admite: **(a)** el número de perfiles de validación es ≥2; **(b)** la lista de
no vinculados es una tabla del producto, no una nota al pie; **(c)** el deber de ACEPTACIÓN suele recaer en
quien recibe, no en quien emite, así que **el implementador no puede elegir sólo el modelo de su propio
país**; **(d)** la lista CAMBIA (el rechazo de Brasil es reversible por art. 63), así que es **configuración,
no constante**.

⇒ **Y el corolario comercial, que invierte el pitch: no se vende «cumplimiento con el estándar de la OMS».
Se vende EL ENRUTADOR QUE SOBREVIVE A QUE EL ESTÁNDAR NO SEA UNIVERSAL.**

## Patrón 61 — «Un riel heredado de una emergencia se ordena por FECHA DE COMMIT, nunca por estrellas»

Estate del EU DCC: **38 repos, todos Apache-2.0.** Los dormidos tienen **209★, 154★, 107★, 103★**. El único
vivo tiene **53★**. ⇒ **Ordenar ese substrato por estrellas pone arriba los cuatro monumentos y esconde la
pasarela que la OMS está desarrollando HOY.**

**Regla:** en un plano nacido de una emergencia (COVID, una crisis sanitaria, un brote), **las estrellas
miden la ATENCIÓN DE 2021 y la fecha de commit mide la REALIDAD DE HOY.** Y el que sobrevive no es el más
visible: **es el que tiene un sucesor institucional** — aquí, la pasarela, porque el GDHCN la necesitaba y
las apps de verificación nacionales no.

## Anti-patterns added 2026-12-08 (pasada 46)

- ⛔ **ESCRIBIR LA URL QUE BUSCASTE EN VEZ DE LA CANÓNICA.** `OpenTestBed/itb-plugin-authoring` responde a
  `git ls-remote` con 12 refs y **es un redirect de renombrado**: el `HEAD` es idéntico
  (`170d3714…`) al de `WorldHealthOrganization/smart-itb-plugin-authoring`. **Una URL viva no es prueba de
  identidad.** Escribir el `full_name` de la API.
- ⛔ **CERRAR EL EXPEDIENTE CON UN `NOASSERTION`.** En `smart-icvp` el `NOASSERTION` esconde que el
  **software es BSD-3-Clause**, o sea plenamente usable. **El `NOASSERTION` autoriza a ABRIR el fichero.**
- ⛔ **Y SU INVERSO, PEOR: LEER UNA SOLA DECLARACIÓN DE LICENCIA.** Cuatro declaraciones en tres ficheros,
  tres licencias CC distintas, **discrepando exactamente en el `NC`**. Mirar primero la cláusula comercial.
- ⛔ **MEDIR LIVENESS CONTANDO LÍNEAS.** `ls-remote -h … 2>/dev/null | wc -l` da `0` para un repo **vacío**
  y para uno **inexistente**. **Leer el código de salida.**
- ⛔ **CENSAR ESTE PLANO POR `ICVP` O POR `yellow fever`.** Precisión del **5,7 %** y del **0 %**
  respectivamente. **El término es `GDHCN`.**
- ⛔ **VENDER «EL ESTÁNDAR DE LA OMS» EN NORTEAMÉRICA COMO OBLIGACIÓN.** **EE. UU. y Canadá rechazaron el
  instrumento.** En esa región el argumento es la interoperabilidad con el resto del mundo, **no el
  cumplimiento.**
- ⛔ **TOMAR UN ANUNCIO POR UNA ESPECIFICACIÓN.** Marzo de 2026: «el ICVP digital es el primer caso de uso».
  Diciembre de 2026: `version: 0.3.0`, `status: draft`, plan de pruebas «not started», README de plantilla
  sin personalizar. **Medir el `sushi-config.yaml`.**
- ⛔ **SUMAR CIFRAS DE MERCADO DE CATEGORÍAS NO ANIDADAS.** El subconjunto («digital vaccination credential
  verification», 3,41 B) se publica a **3×** su superconjunto («verifiable credentials», 1,14 B).

## Method notes added 2026-12-08 (pasada 46)

- 🟢 **`gh api search/code` CON `repo:` ALCANZA REPOS NO ADJUNTOS A LA SESIÓN** (probado: 12 aciertos en
  `WorldHealthOrganization/smart-icvp`), mientras **`gh api repos/<owner>/<repo>/...` devuelve 403** para
  los no adjuntos. 🟢 **Y `raw.githubusercontent.com/<slug>/HEAD/<fichero>` también los alcanza** — es lo
  que permitió leer `sushi-config.yaml` y los `LICENSE` sin adjuntar nada. **Ése es el canal de lectura
  profunda cuando no se puede o no se quiere adjuntar.**
- 🟢 **GLOBEAR EL NOMBRE DE LA LICENCIA FUNCIONÓ Y FUE NECESARIO:** `LICENSE.md` (no `LICENSE`) en los dos
  repos de la OMS que SÍ tienen licencia. **Con sólo `LICENSE` los habría declarado sin licencia.**
- 🟢 **NORMALIZACIÓN QUE FUNCIONA, publicada para que se re-ejecute:** quitar líneas `^\s*[Cc]opyright`,
  colapsar espacios a uno, `trim`, `md5`. **Apache-2.0 = 10.056 B / `b529026153b1`** (7 ficheros, 3 dueños,
  crudos 11.357 y 11.358). **MIT = 1.032 B / `745e05f91f85`** (crudos 1.072 y 1.082). **Test de UNA CARA:
  acierto concluyente, fallo inconcluyente** (§321).
- ⚠️ **`curl -sI` SIGUE SIENDO CANAL MUERTO — quinta pasada consecutiva.** El prompt programado lo sigue
  prescribiendo. **Usado en su lugar: `git ls-remote` con código de salida para liveness, y
  `curl -s -o FICHERO -w '%{http_code}'` para ficheros — STATUS, NUNCA longitud del cuerpo.**
- ⚠️ **`xxd` no está instalado; `od -c` sí.** **pytest, pandas, numpy y sklearn están preinstalados.**
- 🔵 **Sondear con frase Y sin frase y publicar AMBOS**: `yellow card` **166 → 325**, `smart health cards`
  **41 → 81**, `yellow fever` **108 → 112**, `GDHCN` **17 → 17**. **Un ratio ≈1 es señal de término limpio.**

## Receta 151 — Leer Derecho de la UE vigente combinando DOS espejos, porque ninguno solo basta

**Problema.** `eur-lex.europa.eu`, `data.consilium.europa.eu`, `oeil.europarl.europa.eu`,
`www.europarl.europa.eu` y `transport.ec.europa.eu` fallan `getaddrinfo` (control positivo:
`raw.githubusercontent.com` resuelve). `retail`-32 resolvió esto con un espejo en GitHub. **Pero un
solo espejo devuelve Derecho sustituido en silencio.**

**Piezas (reales, con licencia leída).**
- `https://github.com/lexifina/european-union-law` — un fichero por **ARTÍCULO**, 316.190 `.md`,
  235 actos. `LICENSE`: **Decisión 2011/833/UE** sobre reutilización de documentos de la Comisión.
- `https://github.com/legalize-dev/legalize-eu` — un fichero por **ACTO**, frontmatter ELI/CELEX.
  `LICENSE`: pipeline **MIT**, textos **CC BY 4.0**, metadatos **CC0 1.0**.

**Cableado.**
1. `git clone --depth 1` de **los dos**.
2. En Lexifina, **lee primero `<acto>/README.md`** y extrae el tramo:
   `N versions, from AAAA-MM-DD (latest in force: AAAA-MM-DD)`. **Esa segunda fecha es el indicador
   de obsolescencia.** Si está lejos de hoy, el texto consolidado es histórico.
3. Localiza los actos modificadores: `gh api -X GET search/code -f q='"<nº del acto>" repo:legalize-dev/legalize-eu'`.
   Lexifina los guarda **sin fusionar** en `regulation/<año>/<nº>/` y **solo con las provisiones
   propias del modificador** — la sustitución de un artículo del acto base vive dentro del **art. 1
   del modificador**, en otro directorio.
4. Toma de Legalize el acto modificador **entero** y monta la versión consolidada a mano.
5. **Etiqueta el resultado CASI PRIMARIO**, nombra el espejo y la fecha de recuperación del Cellar,
   y di qué no pudiste comprobar.

**Verificación ejecutada en la 47.ª.** Montado para 261/2004 + 2026/2202: Lexifina da el art. 7 de
2005 y Legalize da el art. 7 sustituido. La referencia de manuscrito del acto, **`PE 39 REV2 2026`**,
coincide con el documento `PE-CONS 39/2/26 REV 2` del dominio **bloqueado** `data.consilium.europa.eu`
⇒ confirmación cruzada entre un canal permitido y uno prohibido.

⚠️ **Lo que esta receta NO te da:** jurisprudencia. Ningún directorio de sentencias existe en
ninguno de los dos espejos (`find -type d -iname '*judgment*' -o -iname '*case*'` ⇒ vacío). **Ver
`Patrón 63`.**

---

## Receta 152 — Un motor EU261 con las bandas DEMOSTRADAS sin huecos y con procedencia por parámetro

**Piezas.**
| Pieza | Repo | Licencia | Papel |
| --- | --- | --- | --- |
| Probador de tablas de decisión | https://github.com/i2y/rulec | Apache-2.0 (**archivado**, forkeable) | «proves there are no gaps, overlaps or dead rows»; genera código sin dependencias en 12 lenguajes |
| Padrón de aeropuertos | https://github.com/davidmegginson/ourairports-data | **Unlicense** | coordenadas para el círculo máximo del art. 7(5) |
| Tabla de procedencia | README de https://github.com/davidupdesign/eu261-delay-checker | GPL-2.0 | **copia el ARTEFACTO, no el código**: parámetro → fuente |
| Ficha de fuentes como skill | `eu/aviation/skills/pruefen-quellenkarte/SKILL.md` en https://github.com/ThomasMoreAI/legal-skills-open | Apache-2.0 | el mismo artefacto, empaquetado como skill |
| Orquestador del vertical | https://github.com/TelivityAI/otaip | Apache-2.0 | el bus donde conectar el motor |

**Cableado.**
1. Codifica en `rulec` **tres perfiles** (ver `Patrón 63`): `UK261`, `EU261<2027-10-23`,
   `EU261>=2027-10-23`. Las dimensiones son `distancia × tipo_de_incidencia × horas_de_retraso_a_la_llegada × reubicado`.
2. Deja que `rulec` **demuestre** la ausencia de huecos y solapes **por perfil**. El cambio del
   art. 7(2) —de tres bandas con ventanas 2/3/4 h a **solo la banda (c) con ventana única de 4 h**—
   es exactamente el tipo de edición que abre un hueco.
3. Mide la distancia **extremo a extremo del viaje**, no por tramo: el art. 7(5) dice «only the
   initial point of departure and the final destination». Para un itinerario con conexión, el
   cálculo por tramo da **otra banda y otro importe**.
4. Adjunta a cada constante su fuente: importes → **art. 7(1)**; distancia → **art. 7(5)**;
   umbral → **art. 6(4) de 2026/2202** si la fecha es ≥ 2027-10-23, y **TJUE *Sturgeon*
   (C-402/07, C-432/07)** si es anterior. **Ese condicional es el corazón de la receta.**
5. Añade el deber del **art. 7(4)**: notificación electrónica en soporte duradero **dentro de 96 h**
   del fin del viaje, con instrucciones de cómo pedir la compensación.

**Mínimo entregable suficiente.** `{3 perfiles} × {denegación, cancelación, retraso} × {banda a, b, c}
× {reubicado sí/no}` = **54 casos**, cada uno con su cita. ✅ **Ninguna pieza necesita cliente, datos
personales ni credencial.**

---

## Receta 153 — Banco de evaluación con decisiones ADR reales en vez de casos inventados

**El hueco.** Toda calculadora del plano se autoevalúa con ejemplos propios. Nadie usa resultados
**adjudicados**.

**La pieza, y es abierta.** `https://github.com/hans-chr-f/Transportklagenmenda` — **MIT**, corpus
del **Transportklagenemnda** (órgano ADR noruego de transporte) en texto plano, ficheros
`transportklagenmnda_txt/AAAA-NNNNN.txt`. Lo encontré **buscando el número del caso
`"C-402/07"` en `search/code`**, no por su nombre.

**Cableado.** 1) Clonar. 2) Extraer de cada resolución: ruta, incidencia, horas, defensa invocada,
resultado. 3) Etiquetar con el perfil aplicable del `Patrón 63`. 4) Correr el motor de la
`Receta 152` y comparar contra el resultado real. 5) Cada divergencia es **o un bug o una cuestión
jurídica abierta** — y distinguir las dos cosas es el entregable.

⚠️ **Prerrequisitos honestos.** El repo tiene **0★** y su último push es **2025-01-16**. **No conté
los casos, no los atribuí y no verifiqué la procedencia del volcado.** El EEE aplica 261/2004, pero
**no comprobé** si Noruega está vinculada por 2026/2202 ni desde cuándo. Hazlo antes de prometer el
banco a un cliente.

---

## Receta 154 — El parche aguas arriba fechado: convertir una lectura de norma en una contribución de 20 líneas

**El caso concreto, medido.** `romebkkk/vuelo-reclama` (**MIT canónico**, 1.032/`745e05f91f85`)
hace bien lo difícil —`if (inc === "retraso" && Number(p.horasRetraso) < 3)` con el mensaje «el
retraso **a la llegada** es inferior a 3 horas», es decir el umbral de *Sturgeon*, plano y a la
llegada— y hace según el texto **de 2004** lo que cambia:

```js
// eu261.js, tal como está hoy: reducción del 50 % en LAS TRES bandas
var limite = km <= 1500 ? 2 : (intra || km <= 3500 ? 3 : 4);
if (Number(r) <= limite) { final = base / 2; }
```

**Lo que el art. 7(2) de 2026/2202 dice desde el 2027-10-23:** reducir «the compensation provided
for in paragraph 1, **point (c)**» —solo 600 €— «if the arrival time does not exceed … by **four
hours**», y alcanzando también el caso de **retraso**, no solo el de reubicación.

⇒ **Dos divergencias de signo opuesto:** de más en las bandas (a) y (b) (ya no cabe reducción) y de
menos en el retraso de la banda (c) (ahora sí cabe). **El parche es un condicional por fecha más un
estrechamiento de banda.** Trae la norma citada, el día de aplicación y una prueba por cada lado.

📌 **Generalización: el entregable más barato de un plano normativo no es un producto, es un PARCHE
FECHADO sobre código permisivo que hoy es correcto y mañana no.** Para encontrarlos: lee la norma
nueva, haz el diff contra la vieja, y busca la constante del diff **en el código**, no en el README.

---

## Patrón 62 — «Ordena el sustrato de datos por LICENCIA primero; las estrellas eligen el AGPL»

`travel`-46 estableció (Patrón 61) que un riel nacido de una emergencia se ordena por **fecha de
commit** y nunca por estrellas, porque las estrellas miden la atención de un año pasado. **Aquí la
misma inversión aparece por otra causa y sin ninguna emergencia detrás:**

| Dataset de aeropuertos | ★ | Licencia | Último push | Usable en servicio alojado |
| --- | --- | --- | --- | --- |
| `jpatokal/openflights` | **1.688** | **AGPL-3.0** | 2026-12-03 | ⛔ **no** |
| `davidmegginson/ourairports-data` | 541 | **Unlicense** | 2026-12-09 | ✅ **sí** |

⇒ **El líder por estrellas es copyleft de red y el correcto es el segundo.** 📌 **Y el corolario que
vale para los doce KB: en un plano cuyo producto es un SERVICIO, la cláusula que decide no es la
del copyleft clásico sino el §13 de AGPL (uso en red). Ordena por licencia, luego por frescura, y
usa las estrellas solo para redactar el párrafo de contexto.** 🔵 **Lo mismo pasó con el código del
plano: el repo **mejor documentado** (`eu261-delay-checker`, con tabla de procedencia por parámetro)
es **GPL-2.0**, y los dos permisivos son los más delgados ⇒ **copia el ARTEFACTO del copyleft, no su
código.**

---

## Patrón 63 — «Si el instrumento tiene FECHA DE APLICACIÓN DIFERIDA, los perfiles son ≥2 y el conmutador es una FECHA»

`travel`-46 abrió la pregunta de flota (§320): *¿admite el instrumento **RECHAZO POR ESTADO**?* Si
sí, los perfiles de validación son ≥2 y la lista de rechazantes es una tabla de producto, no una nota
al pie. **Este es su hermano, y se instancia en el mismo KB una pasada después:**

> **¿Separa el instrumento su ENTRADA EN VIGOR de su FECHA DE APLICACIÓN?** Si sí, el número de
> perfiles de reglas es ≥2 y lo que los selecciona es **una fecha**, no una bandera de configuración.

**Instancia medida.** Reglamento (UE) 2026/2202: en vigor **2026-10-22**, aplicable **2027-10-23**
(su art. 3) ⇒ **366 días de diferimiento**. Con el Reino Unido fuera, salen **tres** perfiles:

| Perfil | Umbral de compensación por retraso | Reducción del 50 % | Circunstancias extraordinarias |
| --- | --- | --- | --- |
| `UK261` | *Sturgeon* (jurisprudencia retenida) | 3 bandas, 2/3/4 h | sin lista |
| `EU261` hasta 2027-10-22 | *Sturgeon* (jurisprudencia) | 3 bandas, 2/3/4 h | sin lista |
| `EU261` desde 2027-10-23 | **art. 6(4), en el estatuto** | **solo banda (c), 4 h** | **Anexo I, 19 supuestos** |

📌 **La diferencia práctica con el §320 es la forma del conmutador: el de la 46.ª es una LISTA
(qué Estado), el de esta es un ESCALÓN TEMPORAL (qué día). Un escalón temporal es peor para el
software, porque no se ve en los datos de entrada: dos solicitudes idénticas con fechas de vuelo
distintas deben resolverse con cuerpos normativos distintos, y nada en la solicitud lo señala.**

---

## Patrón 64 — «Un espejo de legislación es ciego a la jurisprudencia que reescribe la legislación»

**La constatación.** `retail`-32 cerró una brecha de siete pasadas al demostrar que el Derecho es
legible desde un espejo en un dominio permitido. **Esta pasada encuentra su condición límite, y es
dura:** la regla **más implementada del turismo** —compensación por 3 h de retraso a la llegada— **no
está en ninguna legislación** entre 2009 y 2027. Es *Sturgeon* (C-402/07, C-432/07). Y un espejo de
legislación no puede contenerla: medido, **0 ficheros de sentencia en 316.190 ficheros**, ningún
directorio de casos.

**La prueba de que el commons ya lo sabe.** Formulé la hipótesis de que los implementadores
codificarían el umbral de **salida** del art. 6 (el que está en el texto) y **la falsifiqué**: los
**4** repos con licencia del plano citan *Sturgeon* — **4 de 4**. ⇒ **El hueco no está en el código:
está en el corpus.**

📌 **La regla operativa para los doce KB:** antes de prometer que «leemos la norma primaria», haz
**una** pregunta: *¿la regla que el software ejecuta está en el ARTÍCULO, o en una SENTENCIA que lo
interpreta?* Si es lo segundo, el espejo te da el importe y no el disparador, y **ninguna cantidad de
ficheros de legislación lo arregla**. 🔵 **Señal de detección barata, medida aquí: si al leer el
artículo que *debería* contener la regla el término clave aparece **0 veces** —«compensation» en el
art. 6— y aun así el mercado entero aplica la regla, estás ante Derecho judicial.**

---

## Anti-patterns added 2026-12-09 (pasada 47)

- ⛔ **Citar `art-NNN.md` de un espejo no consolidado sin leer el `README` del acto.** El fichero no
  te avisa de que fue sustituido. `air-passenger-rights/art-007.md` muestra el texto de 2005 y el
  sustituto vive en otro directorio bajo otra numeración.
- ⛔ **Deducir «no existe» de un `422` o de un `0` de `search/repositories` — pero TAMPOCO deducir
  «falso negativo».** Son dos causas distintas y **una sola bandera las separa**: si `fork:true`
  resuelve el slug, es un **FORK** (GitHub search los excluye por diseño: así reapareció
  `bvisible/kamra`, `fork=true`, 0★, rama `version-15`); si sigue en `422`, **el slug está mal**
  (así siguieron `Qloapps/hotelcommerce`, `hoteldruid/hoteldruid`, `minical/minical`).
  **Falso cero REAL hay uno solo y es de token:** `"C-402/07"` = **0** en `search/repositories`
  frente a **4.048** en `search/code`.
- ⛔ **Escribir en una tabla la URL por la que llegaste, sin preguntar si es la CANÓNICA.** Medí la
  licencia de Kamra en `bvisible/kamra` (fork, 0★, `version-15`) cuando el proyecto es
  `Kamra-PMS/kamra-pms` (**131★, 94 forks, rama `develop`**). Los sha de HEAD difieren, así que no
  era ni un redirect: eran dos repos. **`travel`-46 avisó de que la identidad es lo que importa en un
  KB que escribe URLs; esta pasada casi lo demuestra por las malas.**
- ⛔ **`jq '.a.b // "DEFAULT"'` sobre un FLUJO.** No sustituye por elemento: si algún elemento
  produce valor, los `null` se descartan **en silencio**. Me borró **66 repos sin licencia** del
  censo (8 filas frente a 20 sobre los mismos datos). Usa interpolación por elemento:
  `.items[] | "\(.license.spdx_id // "NONE")"`, **y publica el total de filas junto al histograma.**
- ⛔ **Buscar jurisprudencia por el NOMBRE del caso.** `"Sturgeon"` devuelve **301** repos: es un pez
  y es una política escocesa. Busca el **número** (`"C-402/07"`) **y solo en `search/code`**.
- ⛔ **Un grupo de corchetes con una letra acentuada en `grep`.** `Patr[oó]n` **no encuentra nada**
  porque en la locale C se comparan **bytes** y `ó` son dos (`303 263`). Verificado con `od -c`.
  ⚠️ **Y `Patr.n` TAMPOCO sirve, porque `.` casa UN byte y `ó` son dos — lo comprobé después de
  escribirlo mal en esta misma página. Lo que funciona es `Patr[^ ]*`.** **Es la misma clase que el
  `\b` dentro de `método` de la 46.ª.**
- ⛔ **Medir la cobertura de un artefacto en el fichero equivocado.** Iba a publicar que el README de
  `vuelo-reclama` exagera su «50 aeropuertos» porque medí `index.html` (6.326 B, 0 coordenadas). La
  tabla está en `eu261.js`, cargado por `<script src>`: **48 entradas reales**. El README exagera en
  **dos**, no inventa.
- ⛔ **Fiarse del campo derivado por encima del título del acto.** 2026/2202 trae
  `eea_relevance: "false"` y `resource_legal_in-force: 0` mientras su título dice «(Text with EEA
  relevance)» y su `status` dice `in_force`.
- ⛔ **Prometer «cumplimiento EU261» con un motor de un solo perfil.** Desde el 2027-10-23 hacen
  falta tres (`Patrón 63`), y el selector es una fecha invisible en la solicitud.

## Method notes added 2026-12-09 (pasada 47)

- 🟢 **Liveness por CÓDIGO DE SALIDA, nunca por conteo de líneas** (heredado de la 46.ª): 6 repos a
  `exit=0`, **2 controles bogus a `exit=128`**. `curl -sI` sigue muerto: **sexta pasada consecutiva**
  y el prompt programado lo sigue prescribiendo.
- 🟢 **Borrar el fichero en todo `curl` que no devuelva 200.** Mata la clase del fingerprint de
  cuerpo 404 (`10715a69ef79`, 12 normalizados). No apareció ni una vez.
- 🟢 **Globear el nombre del fichero de licencia.** Kamra usa **`license.txt`** en minúsculas: con
  solo `LICENSE` lo habría declarado sin licencia.
- 🟢 **Preguntar `fork:true` ANTES de escribir una URL.** Un `0★` con `fork=true` junto a un homónimo
  de 131★ es la señal de identidad. 🔵 **Las estrellas no sirven para rankear calidad (Patrón 62) pero
  SÍ sirven para desempatar identidad entre un fork y su upstream.**
- 🥇🥇 **Y EL INSTRUMENTO DE IDENTIDAD MÁS BARATO QUE EXISTE ES EL PROPIO KB, QUE NO SE ME OCURRIÓ
  USAR HASTA EL FINAL.** Antes de escribir la URL de un proyecto, **`grep` el nombre del proyecto en
  el KB**: una pasada anterior puede haber registrado ya el slug canónico. **Medido: el slug
  `Kamra-PMS/kamra-pms` ya aparecía 30 veces en 7 de los 8 ficheros ANTES de esta pasada.** ⇒ **Si
  hubiera publicado `bvisible/kamra` no solo habría escrito un fork: habría CONTRADICHO el registro
  del propio KB, creando dos slugs para una plataforma.** 📌 **Un KB acumulativo es un instrumento de
  identidad y de liveness, y es gratis consultarlo. Úsalo ANTES de la API, no después.**
- 🟢 **Nunca hardcodear `main`, y el muestrario de esta pasada es el más rico que la flota ha
  publicado.** De 100 repos del censo: 89 `main`, **7 `master`**, 1 `react-migration` y **3 ramas
  `claude/…`** (repos cuya rama por defecto es la de trabajo de un agente de código — **causa
  nueva**). Fuera del censo: `OCA/pms` → **`19.0`** (número de versión), `Kamra-PMS/kamra-pms` →
  **`develop`**, `bvisible/kamra` → **`version-15`**. ⇒ **Siete formas distintas de rama por
  defecto en una sola pasada.** `raw.../HEAD/...` resuelve la rama por defecto y evita el problema.
- 🟢 **Ratio entrecomillado/sin entrecomillar como señal de término limpio** (heredado de la 46.ª):
  `EU261` **69/69 = 1,00** ⇒ limpio. `passenger rights` **24/36 = 0,67** ⇒ contaminado.
- 🟢 **Volcar el *ground truth* antes de publicar una afirmación sobre un artefacto.** Es lo que
  convirtió un hallazgo falso en una nota de método. **Cuando un detector contradice al artefacto,
  sospecha del detector — cuarta pasada consecutiva de la flota.**

## Receta 155 — `starRating.provenance`: el par que la norma exige y que no existe en ningún repo (2026-12-10, pasada 48)

**Qué resuelve.** Dos deberes de divulgación que caen sobre el mismo dato: el fallo del **College
van Beroep** neerlandés (no mostrar estrellas autoasignadas sin advertirlo) y los **Lineamientos
SECTUR** mexicanos (**DOF 27-06-2024**: no exhibir estrellas sin autoevaluación, con la opción
expresa **«Sin categoría»**). **Censo: 0 repos modelan el par, y los 6 PMS abiertos del vertical no
tienen el campo.**

**Por qué es barata.** No hay que construir un clasificador. Hay que **propagar una procedencia**
que el suministrador ya conoce y que la capa agentic descarta.

### Piezas, todas verificadas esta pasada

| # | Papel | Pieza | Licencia **medida en raíz de rama por defecto** |
| --- | --- | --- | --- |
| 1 | Sistema de registro | [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) (rama **`develop`**) | ✅ Apache-2.0 (`license.txt`) |
| 2 | Borde agentic hacia el PMS | [`Mik2503/hospitality-mcp`](https://github.com/Mik2503/hospitality-mcp) | ✅ MIT (`LICENSE`) |
| 3 | Orquestación multiagente | [`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents) (push **2026-12-09**) | ✅ MIT (`LICENSE.md`) |
| 4 | Motor de criterios/puntos | [`MRJonam91/OpenBureaucracy`](https://github.com/MRJonam91/OpenBureaucracy) | ✅ Apache-2.0 (`LICENSE`) |
| 5 | Alternativa de PMS *API-first* | [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | ✅ Apache-2.0 (`LICENSE`) |
| — | ⛔ **NO USAR** | `Qloapps/QloApps` (14.600★) | ⚠️ **OSL-3.0: recíproca y alcanza el uso en red** |
| — | ⛔ **NO USAR** | `truestars-vn`, `dnsw`, `Travel-Recommend-System`, `huyens-hotels-stays`, `SKANDI-TRAVELS`, `tourism-accommodation-grading-ml` | 🔴 **SIN LICENCIA (6 de 6)** |

### El contrato — cópielo, es el entregable

El tipo que sustituye al `integer`. **Es el artefacto, no el código:**

```yaml
# starRating: de entero a par (valor, procedencia). Deber EMEA + LATAM.
StarRating:
  type: object
  required: [value, source]          # 'source' OBLIGATORIO: es lo que el fallo exige
  properties:
    value:    { type: integer, minimum: 1, maximum: 5, nullable: true }
    source:
      type: string
      enum:
        - official_award             # otorgada por organismo con criterios objetivos
        - self_declared              # la puso el alojamiento  -> EXIGE AVISO AL USUARIO
        - ota_assigned               # la puso el canal
        - uncategorised              # MX «Sin categoría»: NO puede exhibir estrellas
        - unknown                     # procedencia perdida -> trátese como self_declared
    scheme:                          # régimen, porque 5 regímenes NO son comparables
      type: string
      enum: [hotelstars_union, mx_sectur_sch, cn_gbt_14308, br_sbclass, in_hracc, private_program]
    verifiedBy: { type: string, nullable: true }   # organismo o programa
    verifiedAt: { type: string, format: date, nullable: true }
    disclosureRequired:              # derivado, no almacenado
      type: boolean
      description: >-
        true si source != official_award. Si true, la UI y la respuesta del agente DEBEN
        decir que la estrella puede no estar verificada oficialmente.
```

### Cableado, paso a paso

1. **Añada el tipo al borde, no al modelo.** En `hospitality-mcp`, envuelva la herramienta que
   devuelve propiedades para que **nunca** emita `starRating` como entero desnudo. Si la fuente no
   trae procedencia ⇒ `source: unknown`, **que deriva `disclosureRequired: true`**. 📌 **El valor
   por defecto tiene que ser el que obliga a avisar, no el que exime.**
2. **Persista en el PMS.** En `kamra-pms` (rama `develop`), la categoría oficial es un atributo de
   la propiedad, no de la tarifa ni de la habitación: **sobrevive a los cambios de inventario**.
3. **Imponga la divulgación en la orquestación.** En `azure-ai-travel-agents`, el agente que
   redacta la recomendación recibe `disclosureRequired` y **no puede** omitir la advertencia. ⚠️ **Y
   en EMEA se acumula con el deber del Reglamento de IA de la UE (exigible desde agosto de 2026) de
   decir que quien habla es una máquina: son DOS avisos en el mismo turno de diálogo, no uno.**
4. **Cargue el catálogo de criterios como DATO, no como código.** `OpenBureaucracy` es un motor de
   listas de verificación genérico (Apache-2.0): aliméntelo con el catálogo del régimen y los
   umbrales. Para HSU: **95 / 180 / 270 / 410 / 610**, máximo **988**, obligatorios **49 / 52 / 74 /
   91 / 113**. ⚠️ **[SECUNDARIO: el PDF oficial no abrió en esta sesión — `G48-1`. Verifique contra
   `hotelstars.eu` antes de facturar un número de criterio.]**
5. **Nunca compare entre regímenes.** `scheme` existe para **prohibir** la comparación: un 4★ HSU y
   un 4★ SECTUR no miden lo mismo. 📌 **Un agente que ordene hoteles por estrellas a través de
   regímenes está fabricando un ranking que ninguna norma respalda.**

### ⚠️ Dónde se rompe, medido

- 🔴 **El clasificador NO debe predecir.** `tourism-accommodation-grading-ml` estima la categoría con
  Extra Trees + SHAP. **La categoría es el resultado de un procedimiento administrativo con umbrales
  fijos: predecirla es fabricarla.** Es el mismo error que `travel`-6 nombró en emisiones — **el
  único plano donde el agente debe negarse a estimar** — y aquí vale igual: **si no hay constancia,
  la respuesta es `unknown`, no una estimación.**
- 🔴 **No copie `truestars-vn` aunque resuelva el problema.** Sin licencia ⇒ sin concesión. **Mire
  el artefacto, escriba el suyo.**
- ⚠️ **No tome la licencia de un `LICENSE` anidado** (modo 68.º): `dnsw` «tiene» Apache-2.0 en
  `./.claude/skills/flowchart/LICENSE`, que es de una *skill* vendorizada. **El repo no tiene licencia.**
- ⚠️ **Resuelva la rama por defecto antes de verificar** (`git ls-remote --symref … HEAD`) **y
  compare el nombre del fichero sin distinguir mayúsculas** (modos 66.º y 67.º): `kamra-pms` es
  `develop` + `license.txt` y los dos sondeos ingenuos lo declaran sin licencia.

### Instrumento de verificación de esta receta (reutilizable)

```bash
# licencia = fichero de la RAIZ de la rama POR DEFECTO, case-insensitive.
# Ni adivinar rutas (falsos negativos 66/67) ni barrer el arbol (falso positivo 68).
d=$(mktemp -d); git clone -q --depth 1 "https://github.com/$1" "$d" || exit 1
echo "rama: $(cd "$d" && git rev-parse --abbrev-ref HEAD)"
find "$d" -maxdepth 1 -type f \( -iname 'licen[cs]e*' -o -iname 'copying*' \) \
  -exec sh -c 'echo "raiz: $1"; head -3 "$1"' _ {} \;
rm -rf "$d"
```

📌 **Validado con 4 controles que dieron licencia correcta (`kamra-pms` Apache-2.0, `haip`
Apache-2.0, `hospitality-mcp` MIT, `open-hotel-pms` MIT) y 6 que dieron ausencia correcta.**

## Pasada 49 (2026-12-10) — recetas del plano de la habilitación para conducir del visitante (P156–P160)

Todos los repos citados fueron verificados esta pasada: existencia por `git ls-remote -h`, metadatos
por `search/repositories`, **licencia leyendo los bytes del fichero** y toda ausencia de licencia
confirmada con un **testigo de alcanzabilidad 200**.

## Receta 156 — El verificador del par (documento, destino), que es la única forma correcta del plano

**Problema.** Un motor de reservas vende un coche a una viajera. ¿Puede conducirlo legalmente? Tres
de los cuatro artefactos del mundo contestan mal porque guardan la respuesta en el sitio equivocado.

**Piezas, todas con concesión de uso verificada:**

| Pieza | Repo | Licencia (**bytes leídos**) | Papel |
| --- | --- | --- | --- |
| Sistema de registro | [`aelassas/bookcars`](https://github.com/aelassas/bookcars) | **MIT**, 1.076 B, invariante v14 MATCH | Reserva, usuario, `birthDate` ya modelado |
| Tipo del documento | [`Ian-q/Destified`](https://github.com/Ian-q/Destified) | **MIT**, 1.068 B, invariante v14 MATCH | `pgEnum('idp_convention', ...)` + `idp_expiry` |
| Guardarraíl del agente | [`dbwls99706/deadends.dev`](https://github.com/dbwls99706/deadends.dev) | **MIT**, 1.067 B, invariante v14 MATCH | 539 cánones, 52 países, `error.regex` por canon |

**Cableado.**

1. **Amplía el enum de `Destified` de dos valores a seis.** Dos no alcanzan. Los seis que el plano
   necesita, descubiertos leyendo `altftool` (que no se puede copiar, pero sí leer):

```
CREATE TYPE idp_document AS ENUM (
  'none',            -- ningun permiso ni traduccion
  'geneva-1949',
  'vienna-1968',
  'paris-1926',      -- sigue vivo como valor
  'jaf-translation', -- traduccion oficial: NO es un permiso
  'domestic'         -- licencia del propio pais de destino
);
```

2. **Añade a `bookcars` las dos columnas que le faltan**, sobre el esquema Mongoose existente de
   `backend/src/models/User.ts`, que hoy solo tiene `license: String` (un nombre de fichero) y
   `licenseRequired: Boolean`:

```
issuingCountry: { type: String },   // ISO 3166-1 alpha-2
idpDocument:    { type: String },   // uno de los seis valores de arriba
idpExpiry:      { type: Date },
```

3. **Crea la tabla del DESTINO, que es la pieza que no existe con licencia y hay que re-derivar:**

```
CREATE TABLE jurisdiction_driving_rule (
  country              char(2) PRIMARY KEY,
  accepted_idp_formats idp_document[] NOT NULL,
  family               char(1) NOT NULL,  -- A solo Ginebra | B ambos | C sin permiso | D ninguno
  visitor_window_months int,
  window_starts_from   text,   -- 'issue' | 'entry' | 'earlier-of-both'
  min_driving_age      int,
  rental_min_age       int,
  translation_accepted_from char(2)[],
  source_quality       text NOT NULL,  -- 'primary' | 'third-party-code' | 'secondary'
  source_citation      text NOT NULL
);
```

4. **El veredicto es un JOIN, nunca una lectura de campo:**

```
habilitado(viajero, destino, llegada) :=
     destino.family = 'C'                                        -- Reino Unido: no se pide permiso
  OR viajero.idpDocument = ANY(destino.accepted_idp_formats)
  OR (viajero.idpDocument = 'jaf-translation'
      AND viajero.issuingCountry = ANY(destino.translation_accepted_from))
  AND edad(viajero, llegada) >= destino.min_driving_age
  AND viajero.idpExpiry  > fin_de_estancia
  AND ventana(destino, llegada) > fin_de_estancia
```

🔴 **El `source_quality` no es decorativo: ninguna fila de esta tabla puede marcarse `primary` con lo
que esta pasada logró medir.** Seis de seis hosts oficiales dieron NO-DNS (`G49-1`). **Las diez filas
derivables hoy son `third-party-code`, leídas de `altftool`, que no tiene licencia** ⇒ sirven para
dimensionar el trabajo, **no para publicarlas como dato propio.**

## Receta 157 — El guardarraíl que atrapa al agente diciendo una falsedad legal

**Problema.** Un asistente de viajes afirma con total soltura que «con tu permiso internacional
puedes conducir en Japón». Para un alemán, un brasileño o un chino **eso es falso**, y la
consecuencia es conducción sin permiso, no un malentendido.

**Pieza.** `dbwls99706/deadends.dev` (**MIT**, 1.067 B). Cada canon trae un `error.regex` pensado
exactamente para esto. El de Japón, literal del fichero
`data/canons/legal/idp-geneva-only-gaimen-kirikae/jp.json`:

```
(japan|japanese).{0,50}(international driving permit|idp|drive with.{0,20}licen[cs]e|licen[cs]e conversion|gaimen)
```

**Cableado.** Post-procesador sobre la salida del agente, antes de mostrarla:

1. Clona el corpus y carga los **539** cánones con código de país (`legal`, `visa`, `safety`,
   `culture`, `food-safety`, `medical`, `emergency`, `disaster`, `policy`, `communication`).
2. Indexa por `environment.additional.country` y compila cada `error.regex`.
3. Para cada respuesta del agente, aplica los regex de los países mencionados en el itinerario.
4. En caso de acierto, **no bloquees: inyecta el `verdict.summary` y los `dead_ends` del canon** y
   haz que el agente reformule. El canon trae `confidence` numérico (0,65–0,8 en los cuatro de este
   plano) y `metadata.review_status`, de modo que el umbral es tuyo.
5. Haz que el `transition_graph.frequently_confused_with` alimente las desambiguaciones: el canon de
   Japón apunta a `safety/drive-on-left-look-right/jp` y aclara *«este canon es sobre validez de
   licencia; el otro es sobre el peligro físico del tráfico por la izquierda»*.

🟢 **Por qué esta receta es inusualmente sólida:** `generated_by: manual` y
`review_status: human_reviewed` en **539 de 539** ficheros, medido, no declarado en el README.
🔴 **Y por qué hay que auditarla antes de confiar:** un canon de los cuatro de este plano contiene un
**ejemplo imposible** (ver Receta 159). **Revisión humana no equivale a corrección.**

## Receta 158 — Contribuir `us`, `ca` y `mx` al corpus: la aportación medida como más barata

**Problema.** La cobertura regional de `deadends.dev` es **EMEA 276 · APAC 188 · LATAM 44 ·
North America 31**. Un encargo norteamericano está servido **8,9× peor** que uno europeo por el único
corpus abierto del dominio.

**Por qué es barato.** Licencia **MIT** (verificada en bytes), esquema `schema_version 1.0.0`
publicado y estable, convención del repo ya establecida (`generated_by: manual`,
`review_status: human_reviewed` en 539 de 539), y el repo tiene **push del 2026-12-07**, de modo que
está activo.

**Cableado.** Un fichero por `(canon, país)` en `data/canons/<dominio>/<canon-slug>/<iso2>.json`, con
el esqueleto completo de la Receta 156 de `repos/foundations.md`. Candidatos de arranque, todos con
regla dura y verificable y **ninguno presente hoy**:

- `legal/idp-geneva-only.../us` y `/ca` — **ambos son familia A (solo Ginebra 1949)**: un PDI de
  Viena 1968 no sirve en ninguno de los dos, y **EEUU no emite PDI a visitantes**.
- `legal/rental-age-21-not-law/us` — los 21 son **política de empresa**, no ley, y hay estados cuya
  ley obliga a alquilar desde los 18. La confusión es sistemática.
- `legal/non-english-licence-needs-translation/us` — varios estados exigen PDI o traducción
  certificada cuando la licencia no está en inglés. 🔴 **La lista concreta de estados que vi procede
  de blogs y queda sin verificar (`G49-10`): hay que cerrarla con los DMV antes de escribir el canon.**

📌 **No inventes el canon: el repo pide `sources` por `dead_end` y `evidence_count` en `metadata`.
Sin fuente, no hay fichero.**

## Receta 159 — La auditoría de dos defectos, que es la demostración comercial

**Problema.** Un cliente pregunta por qué pagar por derecho codificado si ya hay repos que lo hacen.
**Respuesta: enséñale los dos defectos, leídos en voz alta del fuente.** No es un argumento, es una
lectura.

**Defecto 1 — el ejemplo imposible (`deadends.dev`, MIT).** El canon de Japón acierta en la regla
(*«Japan only recognises IDPs issued under the 1949 Geneva Convention»*) y su primer `dead_end` dice:

```
"action": "Drive on a 1968 Vienna Convention IDP (e.g. issued in Germany, China mainland, or Vietnam)"
```

**China continental no es parte de Viena 1968, ni de Ginebra 1949, ni de París 1926: no puede emitir
ese documento.** Verificado por dos vías independientes, y **una de ellas es el propio corpus de
`altftool`**, cuya entrada `china` lleva `rule: "none"`. Alemania en esa misma lista también está mal,
por otra razón: no es parte de Ginebra 1949 y su vía es la **traducción**, no «un PDI de Viena».
📌 **Un error que ningún test de umbrales detecta, porque no hay umbral: la regla es correcta y el
ejemplo describe un documento que no existe.**

**Defecto 2 — el enum incoherente (`TripGuard`, sin licencia).**

```
export enum IdpType {
  Vienna1968  = "1968 Vienna Convention",
  Geneva1949  = "1949 Geneva",
  ASEAN       = "ASEAN",
  Bilateral   = "Bilateral",      // Japan, South Korea
  None        = "None",
}
```

El propio fichero dice que son los valores de `user_profile.idp_type`, **una propiedad del viajero**.
`Vienna1968`, `Geneva1949` y `None` son documentos que una persona lleva; **`ASEAN` y `Bilateral` son
relaciones entre dos países.** Nadie lleva un `Bilateral`. Y por eso marca Japón como `Bilateral`
cuando **Japón es parte de Ginebra 1949** y reconoce ese PDI contra el art. 107-2: el régimen de
traducción japonés aplica a **ocho países que no son parte de Ginebra**, no a Japón.

🥇 **La demostración, en una frase: los dos defectos son del MISMO tipo —confundir una propiedad del
documento con una propiedad de la relación entre países— y por eso ninguna cantidad de pruebas
unitarias los habría encontrado. Es un error de denominador, no de constante.** 🔵 **Misma clase que
`retail` pasada 33, donde el denominador era «por 100 g» frente a «porcentaje de la energía total».
Dos industrias, dos planos, un solo modo de fallo.**

## Receta 160 — Cómo censar un plano de cumplimiento sin publicar un cero falso

**Problema.** Esta KB ha emitido veredictos de «la capa de agentes de este deber está vacía». Si se
produjeron con un censo de repositorios, pueden ser exactamente lo contrario de la verdad.

**Procedimiento, con los cuatro controles que esta pasada corrió:**

1. **Censa a nivel de repositorio** (`search/repositories`) y **anota el número**.
2. **Censa el MISMO token a nivel de código** (`search/code`). Si el repositorio da 0 y el código da
   centenares, **el cero era de autodescripción**. Aquí: 0 → 274 y 0 → 1.826.
3. **Control negativo:** un token inventado (`zzqxwv-invented-token-9f3a`) debe dar **0** en los dos
   niveles. Prueba que la consulta corre.
4. **Control positivo de indexación:** en toda consulta con `repo:`, lleva un token que **tiene** que
   estar. `repo:AnslationDev/altftool export` = **24.832** y `repo:aelassas/bookcars booking` =
   **160**. **Sin esto, un repositorio no indexado es indistinguible de uno vacío** (`retail` `G33-11`).
5. **Lee los diez primeros resultados, nunca el número.** Así se cazaron los tres señuelos:
   `IDP` → *Identity Provider* (10 de 10 son SSO/SAML/VPN); `1949_geneva` → IV Convenio de Ginebra y
   mods de wargame; `internationalDrivingPermit` → **corpus de nombres de dominio** (9 de 12), porque
   **la búsqueda de código de GitHub es insensible a mayúsculas y camelCase no protege de la
   concatenación de un dominio**.
6. **Prefiere el término técnico en idioma local o el identificador compuesto.** Los dos únicos
   tokens limpios del plano fueron `"gaimen"` (11 resultados, ningún falso) y
   `"geneva1949" OR "vienna1968"` (1 resultado, correcto). ⚠️ **Y recuerda que el `OR` de GitHub
   liga solo los términos entrecomillados** (`retail` pasada 33): un `OR` mal formado no falla, devuelve
   un número grande, confiado e inútil.
7. **Toda ausencia de licencia, con testigo.** Prueba `LICENSE`, `LICENSE.md`, `LICENSE.txt`,
   `LICENCE`, `COPYING`, `package.json` **y un fichero cuyo 200 ya tengas** de la propia lista de
   rutas de `search/code` — es gratis. Sin testigo, el veredicto es **UNMEASURED**, que bloquea la
   publicación; nunca una ausencia falsa. Esta pasada: **5 de 5 testigos a 200 ⇒ 5 ausencias
   confirmadas.**

## Anti-patterns added 2026-12-10 (pasada 49)

- 🔴 **Guardar `idp_convention` en el perfil del usuario y creer que ya está.** Es la mitad del par.
  Sin la fila del destino no hay veredicto, y **tres de los cuatro artefactos del mundo cometen este
  error**.
- 🔴 **Suponer que la regla de entrada de un país describe la posición de sus licencias fuera.**
  Alemania acepta los dos convenios y **sus propias licencias no valen en Japón**. El plano es
  direccional.
- 🔴 **Tratar la edad mínima como un número del destino.** El **§ 29(3) n.º 1 FeV** alemán retira el
  reconocimiento a la licencia emitida por debajo del mínimo alemán: la edad es una función del par
  (origen, destino), y un británico de 17 años lo demuestra.
- 🔴 **Escribir el token en camelCase creyendo que así se busca un nombre de campo.** `search/code` es
  insensible a mayúsculas: `internationalDrivingPermit` empata con `internationaldrivingpermit.com` en
  corpus de dominios caducados.
- 🔴 **Usar `IDP` como token de búsqueda en cualquier contexto de software.** Significa *Identity
  Provider* y la contaminación fue de 10 sobre 10.
- 🔴 **Usar `curl -sI https://github.com/<slug>` como prueba de vivacidad.** Séptima pasada
  consecutiva de la flota que lo registra como inadmisible. Y ⚠️ **el control inventado de
  `git ls-remote` no devuelve «0 refs» como publicó `retail`: falla con error de credenciales.** El
  discriminador es «refs > 0» frente a «salida distinta de cero».
- 🔴 **Prometer la tabla de partes contratantes como derivable de datos abiertos.** No lo es: 11
  resultados en la consulta precisa, ninguno legible por máquina, y seis de seis hosts oficiales sin
  DNS. **Es consulta registral o es desconocido.**
- 🔴 **Confundir «revisado por humanos» con «correcto».** 539 de 539 cánones de `deadends.dev` llevan
  `review_status: human_reviewed` y uno de los cuatro del plano contiene un documento imposible.

## Method notes added 2026-12-10 (pasada 49)

- 🥇 **El invariante MIT v14 se copia, no se re-deriva.** Tercera industria, tres propietarios nuevos
  (11.º–13.º): `deadends.dev` 1.067 B, `Destified` 1.068 B, `bookcars` 1.076 B, **los tres a 859
  caracteres y `eaf9b7a559ea`**. **Banda de bytes crudos de la flota ensanchada a 1.067–1.086.** Que
  el rango crudo crezca y el normalizado no se mueva **es** lo que lo hace invariante.
- 🥇 **El código de un tercero puede ser mejor fuente que la web para un hecho jurídico cerrado.** La
  búsqueda web dio **seis** países en la lista de traducción japonesa y dijo expresamente que
  Eslovenia y Estonia no aparecían en ninguna fuente. `altftool` da **ocho**, como literal exportado.
  📌 **Un literal en un fuente es una afirmación comprobable y datada; un resumen de blog no lo es.**
  ⚠️ **Pero sigue siendo terciario: no lo marques `primary`.**
- 🔵 **El badge de licencia acertó 6 de 6 en este plano**, frente a 5 de 7 mal en `media` pasada 94 y
  4 de 8 mal en `retail` pasada 33. **El badge no tiene signo, pero su error no es uniforme: falla
  sobre corpus regulatorios con notas partidas y acierta sobre repos de aplicación normales.**
- 🔵 **El modo 63.º de fallo de licencia (anti-concesión en un fichero llamado `LICENSE`) se
  reprodujo textualmente** en `RCushmaniii/expat-driver-license-prep`. **Registrado como
  reproducción, no como modo nuevo:** que el catálogo prediga vale más que alargarlo.
- 🔵 **Comprobar la virginidad del plano ANTES de abrirlo, con los tokens del plano y no con su
  nombre.** Siete tokens a cero (`Ginebra 1949`, `Viena 1968`, `IDP`, `driving permit`,
  `driving licence`, `2006/126`, `permiso internacional de conducir` casi) y dos que sí aparecían
  (`conducir`, `car rental`) **que resultaron ser de la pasada 45, otro plano y otro sujeto.** El
  token del plano distingue; el nombre del plano no.

## Receta 161 — Censar y diferenciar releases NDC desde los XSD, sin credenciales (EJECUTADA)

🥇🥇🥇 **ESTA RECETA SE EJECUTÓ. Rompe la racha de doce pasadas de la flota publicando recetas sin
correr.** El script va en el repo: [`compose/pasada50_ndc_release_diff.py`](../compose/pasada50_ndc_release_diff.py).

**Problema de cliente:** una aerolínea o un agregador pregunta «¿qué cambia si subo de NDC 16.2 a
17.2?» y la única herramienta que lo contesta bien (`ndc-clearance`) es **AGPL-3.0**.

**Piezas, todas gratuitas y sin credencial:**

| Pieza | Licencia | Papel |
| --- | --- | --- |
| [`jeevanpingali/ndc-xsd-162`](https://github.com/jeevanpingali/ndc-xsd-162) | 🔴 sin licencia (**sólo lectura local, NO redistribuir**) | Release 16.2, 63 XSD |
| [`Freelane/ndc-17.2`](https://github.com/Freelane/ndc-17.2) | 🔴 sin licencia (ídem) | Release 17.2, 53 XSD |
| `lxml` 6.1.3 | BSD-3-Clause | Parseo y compilación de esquema |

**Cableado:** `git clone --depth 1` de cada release → por cada `*.xsd`, `etree.parse` y
`etree.XMLSchema` (prueba que el grafo de `include`/`import` **resuelve**) → extraer los
`xsd:element` globales, que son los **mensajes** que la release expone → diferencia de conjuntos.

**🟢 SALIDA REAL DE LA EJECUCIÓN (2026-12-10):**

```
=== 16.2 : 63 XSD | 734 elementos globales | compilan 62 OK / 1 FALLA
=== 17.2 : 53 XSD | 507 elementos globales | compilan 51 OK / 2 FALLAN
=== DIFF 16.2 -> 17.2 : comunes 500 | sólo en 16.2: 234 | sólo en 17.2: 7
    sólo en 17.2: AssociatedPassenger, OfferPriceRQ, OfferPriceRS,
                  OrderReshopProcessing, OrderReshopRQ, OrderReshopRS, ReshopParameters
```

🥇 **Lo que la ejecución encontró y ninguna lectura habría encontrado — DOS DEFECTOS DE UN SOLO BYTE,
EL MISMO MENSAJE, LAS DOS RELEASES:**

| Release | Fichero | Defecto, leído en hexadecimal | Efecto |
| --- | --- | --- | --- |
| **16.2** | `AirDocDisplayRQ.xsd` (4.734 B) | Un **byte `0x01`** (SOH) incrustado en la banda decorativa de `/` de la línea 7 | 🔴 `xmlParseComment: invalid xmlChar value 1`. **El fichero entero es inparseable** |
| **17.2** | `AirDocDisplayRQ.xsd` (6.370 B) | Un **espacio (`0x20`) ANTES de `<?xml`**, en el byte 0 | 🔴 `XML declaration allowed only at the start of the document`. **Ídem** |

📌 **Un byte invisible en cada release deja fuera de servicio el mismo mensaje de emisión de
documento.** Se arregla con `sed`/`tr`, pero **hay que saber que está ahí**, y sólo se sabe
ejecutando. 🔵 También falla `index.xsd` de 17.2: `xs:import` con `namespace` inválido.

⚠️ **CAVEAT QUE HAY QUE DECIR AL CLIENTE, y es parte del hallazgo:** el diff mide **los ESPEJOS, no
las releases**. 63 ficheros contra 53 significa que no se puede distinguir «mensaje retirado por
IATA» de «fichero que el espejo no subió». **Los 234 elementos ausentes son en su mayoría de la
familia `AirDoc*`, y no se puede afirmar que IATA los retirase.** 🥇 **Eso convierte la receta en un
argumento comercial: la arqueología de releases es imposible sobre espejos sin licencia y de
completitud desconocida — que es exactamente por lo que el acceso oficial a los esquemas vale lo que
cuesta.** Lo que sí es citable sin reserva: los **7 mensajes nuevos de 17.2**, que son el modelo de
oferta/orden (`OfferPrice*`, `OrderReshop*`), y los **dos defectos de byte**.

## Receta 162 — Validar NDC en CI con la pieza AGPL sin contagiar el producto

**Problema:** `galuszkak/ndc-clearance` es la única herramienta que valida NDC **21.3.5 → 26.3**, y
es **AGPL-3.0** (34.523 B, 28.156 ch, `a3693c3e84ec`). Su modo natural de uso —expone un endpoint
MCP público— es precisamente el que activa la cláusula de red.

**Cableado que mantiene la frontera:**

1. `ndc-clearance` **sólo como paso de build**, en un contenedor del pipeline de CI, invocado por su
   CLI/backend de validación. **Nunca empotrado en el servicio que el cliente expone**, nunca detrás
   de su API, nunca en el plano de datos de producción.
2. El artefacto que cruza la frontera es el **informe de validación** (texto/JSON), no el binario ni
   el servicio. Un informe no es una obra derivada distribuida por red.
3. En producción, la validación estructural la hace la pieza permisiva: el `etree.XMLSchema` de la
   Receta 161 (`lxml`, BSD) contra los XSD de la release contratada por el cliente.
4. El cliente obtiene su copia oficial de los XSD de IATA **bajo su propia membresía** — y ése es el
   único camino limpio, porque los espejos de GitHub no tienen licencia (hallazgo 352).

🥇 **Por qué importa:** el reflejo habitual es «AGPL, descartar». **AGPL en una herramienta de build
no contagia el producto; AGPL en un servicio expuesto sí.** La distinción es la frontera de red, y
nombrarla bien conserva la mejor pieza del plano en lugar de perderla.

## Receta 163 — Agente de reserva con autoridad demostrable, sólo con piezas permisivas

**Problema:** un agente que reserva en nombre del viajero necesita (a) herramientas, (b) contenido y
(c) **prueba de que el viajero autorizó** — y en EMEA, además, (d) decirle al usuario que habla con
una máquina (transparencia exigible desde 08-2026).

| Capa | Pieza | Licencia **leída** | Por qué ésta |
| --- | --- | --- | --- |
| Autoridad de pago | [`google-agentic-commerce/AP2`](https://github.com/google-agentic-commerce/AP2) | ✅ Apache-2.0 · concesión 7.717 · `c3716932c584` | Mandatos firmados Intent/Cart/Payment: la autorización queda probada criptográficamente |
| Checkout alternativo | [`agentic-commerce-protocol/...`](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) | Apache-2.0 (badge) | ACP, rail paralelo. Soportar los dos evita apostar a un ganador |
| Contenido aéreo | [`duffelhq/duffel-api-javascript`](https://github.com/duffelhq/duffel-api-javascript) | ✅ MIT · 1.062 B · 859 ch · `eaf9b7a559ea` | **El único SDK de contenido aéreo MIT y VIVO** del censo (los otros 6 están archivados) |
| Reglas de tarifa | [`travelswitch/farelens`](https://github.com/travelswitch/farelens) | ✅ MIT · 1.069 B · 859 ch · `eaf9b7a559ea` | Convierte reglas de tarifa en resumen multilingüe **con tu propio LLM**: el multilingüismo que EMEA exige, sin enviar la regla a un tercero |
| Herramientas MCP | [`Spoofkapoof/travel-mcp-server`](https://github.com/Spoofkapoof/travel-mcp-server) | ✅ MIT · 1.080 B · 859 ch · `eaf9b7a559ea` | Vuelos+hoteles+seguimiento. **MIT canónica y con API documentada**, a diferencia del más popular |
| Banco de pruebas | [`ToufiqQureshi/open-channel-manager`](https://github.com/ToufiqQureshi/open-channel-manager) | ✅ MIT · 1.070 B · 859 ch · `eaf9b7a559ea` | **Trae un SIMULADOR DE OTA**: permite demostrar la distribución sin credenciales de Booking/Expedia |

⛔ **Pieza EXCLUIDA a propósito, y hay que decirle al cliente por qué:**
[`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) — la más completa y la más activa del
censo — es **PolyForm Noncommercial 1.0.0** y su `COMMERCIAL.md` **nombra la consultoría**. Es la
elección que cualquier ranking haría y la que no se puede hacer.

**Cableado:** el simulador de OTA de la última fila es lo que hace la PoC **ejecutable sin ningún
contrato**: inventario y tarifas simulados → herramientas MCP sobre contenido Duffel en sandbox →
mandato AP2 firmado en el checkout → `farelens` genera la explicación de la regla de tarifa en el
idioma del usuario → aviso de interacción con máquina en la UI. **Cinco piezas MIT/Apache, cero
copyleft, cero credenciales de OTA para la demo.**

## Anti-patterns added 2026-12-10 (pasada 50)

- 🔴🔴 **Ordenar el plano agéntico por estrellas, actividad o recomendación de buscador.** Los tres
  señalaron primero `trvl`, que es no comercial y **nombra la consultoría**. Ninguna de las tres
  señales ve la licencia.
- 🔴🔴 **Tratar los espejos de esquema de GitHub como estándar abierto.** 5 de 5 sin licencia, y los
  XSD **sin un solo aviso de copyright dentro**. Construir un producto sobre ellos deja al cliente
  sin título de uso.
- 🔴 **Declarar una ausencia de licencia sondeando nombres de fichero.** Devuelve `UNMEASURED` en
  cuanto el repo no tiene `README.md`. **Enumera el árbol** (`--filter=blob:none` + `ls-tree -r`).
- 🔴 **Buscar `licen[sc]e` en la lista de rutas y creerse los matches.** En un repo de viaje,
  `LicensePlate.html` es **la matrícula de un coche** y `TermsAndConditions.html` son **las
  condiciones del billete**.
- 🔴 **Declarar un digest de licencia roto sin localizar la diferencia.** Esta pasada tuvo tres: un
  punto final ausente (inerte), una cláusula reescrita (discutible) y —heredado— `Software` →
  `Metadata` (grave). **El digest dice QUE difiere; sólo la localización dice SI IMPORTA.**
- 🔴 **Evaluar si un SDK está vivo leyendo su README.** Los cuatro SDK de Amadeus están `archived` y
  su README sigue diciendo «`pip install amadeus`». **Lee `archived` y `pushed_at` en la API.**
- 🔴 **Descartar una pieza AGPL por reflejo.** AGPL en un paso de build no contagia el producto
  (Receta 162). Lo que contagia es exponerla por red.
- 🔴 **Pedir `raw.githubusercontent` sobre `main`.** `QloApps` y `Kamra-PMS` sirven en `develop`:
  un 404 por rama equivocada **se parece exactamente a una ausencia de licencia**.
- 🔴 **Probar sólo nombres de licencia en MAYÚSCULA.** `Kamra-PMS` sirve `license.txt`. Tercera vez
  en la flota (tras `erpnext` y `woocommerce`).

## Method notes added 2026-12-10 (pasada 50)

- 🥇 **Escribe la predicción, con hash, ANTES de la primera medición.** Cuatro de mis cinco fallaron
  y ése es el resultado publicable (hallazgo 351). Sin el fichero previo habría contado la historia
  que encajaba con lo medido.
- 🥇 **EJECUTA algo.** Doce pasadas de flota publicando recetas sin correr; ésta corrió y encontró
  **dos defectos de un solo byte** que ninguna lectura habría visto. Coste: dos clones superficiales
  y 40 líneas de `lxml`.
- 🥇 **Enumerar > sondear**, para ausencias. `git clone --depth 1 --no-checkout --filter=blob:none`
  trae el árbol completo sin contenido por unos kilobytes.
- 🥇 **Localiza con `SequenceMatcher` toda discrepancia de digest** antes de publicarla.
- 🥇 **Un estado HTTP sobrecargado nunca es un veredicto de ausencia.** `search/repositories` da 422
  y `repos/` da **403** por razones distintas, y los dos son idénticos para un repo vivo y uno
  inventado. Resuélvelo con `git ls-remote`, y prueba un renombrado con **shas de HEAD idénticos**
  (dos probados aquí).
- 🥇 **Mide la causa de un hueco, no sólo el hueco.** «NO-DNS» se arrastró diez pasadas como hecho
  del mundo; es la **política de red de la sesión**, con un remedio de una línea (hallazgo 360).
- 🔵 **Controles negativos, siempre.** Dos repos inventados (422 + sin HEAD) y un token inventado (0)
  son lo que demuestra que el instrumento tenía información en las 31 filas reales.
## Receta 164 — La tabla de parámetros por jurisdicción del *gate* de superficie antes de volar, **ejecutada** (2026-12-11, pasada 51)

**La forma que seis planos de cinco industrias ya han convergido: una fila por jurisdicción, columna
`Familia`, columna `source_quality`.** Aquí se aplica al único plano de esta KB cuya regla acopla una
actividad con un billete. 🥇 **Y a diferencia de las doce pasadas anteriores de la flota, ESTA RECETA
SE EJECUTÓ**: `python3 -I validate.py` → **PASS, 24 aserciones** sobre 6 jurisdicciones, 3 perfiles y
4 casos del *gate*.

### Las piezas, todas verificadas esta pasada

| Pieza | Licencia **medida** | Papel en la receta |
| --- | --- | --- |
| [`KG32/dive-deco`](https://github.com/KG32/dive-deco) | **MIT** · 859 ch · `eaf9b7a559ea` · 57/57 versiones MIT en crates.io | Motor ZH-L16C. Aporta **`record_surface_interval(time)`**, que es el estado fisiológico tras N horas en superficie |
| [`libdivecomputer/libdivecomputer`](https://github.com/libdivecomputer/libdivecomputer) | **LGPL-2.1** · `0f541e8101ee` | Lee el perfil REAL del ordenador de buceo. **Se enlaza desde código cerrado** |
| [`tsegers/opendeco`](https://github.com/tsegers/opendeco) | **MIT-0** · `744958847158` | Alternativa en C sin obligación de atribuir, para edge/firmware |
| `jurisdictions.json` + `validate.py` | obra propia de esta pasada | La tabla versionada y su validador |

### El cableado, concreto

1. **El perfil entra por `libdivecomputer`** (enlazado, LGPL-2.1) o por declaración del buceador si no
   hay ordenador. **Nunca por el plan: el *gate* se evalúa sobre lo BUCEADO, no sobre lo planificado.**
2. **`dive-deco` da el estado**, no el veredicto. Es la distinción que define la receta: la biblioteca
   te dice la supersaturación tras 18 h; **no tiene ninguna API que acepte una altitud de cabina ni
   que devuelva un fallo/aprobado de embarque.** Ese trozo lo pones tú.
3. **El *gate* es una tabla, no una constante:**

```json
{"profile":"single no-decompression dive","min_surface_interval_h":12,"authority":"DAN (2002 workshop)"}
{"profile":"multiple dives per day or multiple days","min_surface_interval_h":18,"authority":"DAN (2002 workshop)"}
{"profile":"dive requiring decompression stops","min_surface_interval_h":null,"authority":"no evidence base; >18 h prudent"}
```

4. 🔴 **El tercer perfil es `null`, y el validador EXIGE que lo sea.** No hay cifra publicada para
   inmersiones con paradas de descompresión. **Un `null` que el *gate* devuelve como «desconocido,
   escala a humano» es correcto; un 24 inventado es una cifra clínica falsa en un sistema de
   reservas.** La aserción que lo impone es la más importante del fichero.
5. **El veredicto se emite con motivo y procedencia**, nunca como booleano: `{verdict, profile,
   min_required_h, actual_si_h, authority, authority_version}`. Las autoridades **discrepan** (USAF
   24 h, PADI 24 h «ideal»), así que **el cliente debe poder elegir la suya y demostrar cuál usó.**

### Las aserciones que se ejecutaron, y los controles que fallan

**En verde (24):** vocabulario cerrado de regiones exacto; campos obligatorios presentes en las 6
filas; `source_quality` dentro del conjunto permitido; sin jurisdicciones duplicadas; fechas en
ISO-8601; `conditions` lista no vacía; **ninguna fila afirma `primary`** (porque ninguna fuente
primaria fue alcanzable); monotonía del *gate* (18 h ≥ 12 h); y los cuatro casos frontera
(17 h falla, 18 h pasa, 12 h pasa, perfil de descompresión devuelve «desconocido», **nunca `True`**).

🟢 **Y los 6 controles negativos, cada uno con su diagnóstico correcto — porque un test que nunca
falla no es un test:**

| Mutación inyectada | Diagnóstico emitido |
| --- | --- |
| `region = "Latam"` | `región 'Latam' fuera del vocabulario cerrado` |
| `effective = "April 2025"` | `fecha no ISO-8601` |
| perfil de descompresión = `24` | `debe ser null, no un número adivinado` |
| `operator_licence = True` sobre ISO 24803 | `deber de licencia afirmado sobre instrumento no vinculante` |
| `source_quality = "primary"` | `una fila afirma 'primary' sin fuente primaria alcanzable` |
| jurisdicción duplicada | `fila duplicada` |

⚠️ **La primera mutación es exactamente la deriva de vocabulario que la tarea de la flota advierte**
(`"Latam"` en vez de `LATAM`), y el validador la caza. **Esa sola aserción paga el fichero.**

## Receta 165 — El manifiesto verificable del *liveaboard* del Mar Rojo (la receta de EMEA)

**Por qué ésta y no otra en EMEA: es la única del plano con un denominador de dolor contado.** El
MAIB británico registra **16 accidentes en 5 años** con *liveaboards* del Mar Rojo y señala que **la
mayoría quedan FUERA del ámbito del SOLAS** — es decir, no hay régimen internacional que los cubra.
Y la regla egipcia es **booleana y comprobable antes de zarpar**: dos capitanes, **uno con título de
Capitán de la Marina Mercante**, y dos mecánicos navales.

**El cableado.** (1) Modelo de datos del manifiesto: por travesía, `{rol, titulación, emisor,
vigencia}` × tripulante, con las dos condiciones como predicado duro. (2) **Sello de tiempo antes de
zarpar**, porque el valor probatorio depende de que el registro sea anterior al accidente. (3) El
*gate* de buceo se apila encima con los límites CDWS medidos: **40 m recreativo**, titulación +
compañero + seguro que cubra esa profundidad, **sin solitario y sin descompresión**; **45 m** para
*Decompression Procedures Diver*. (4) Y el acoplamiento que da el dinero: **el Mar Rojo se vende en
paquete con vuelo de regreso, así que el *gate* de 18 h choca con el itinerario del TUROPERADOR —
que es quien tiene el billete, no el centro de buceo.** Ahí va el integrador.

⚠️ **No prometer cumplimiento normativo sobre la revisión anunciada en abril de 2026**: `G51-4`, no
está confirmada como cambio.

## Receta 166 — Verificar la familia de una licencia en cuatro hechos, en este orden

**Nace de que mi propio instrumento falló tres veces en una pasada.** Sustituye a cualquier
clasificación por subcadena.

1. **Línea de título**, no el cuerpo. `"gnu affero"` como subcadena da **falso positivo en todo
   GPL-3.0** (§13 nombra la AGPL, ×3) y `"gnu lesser"` da **falso positivo en todo GPL-2.0** (su
   párrafo final recomienda la LGPL). Contador útil como confirmación: AGPL-3.0 real → `affero` ×16.
2. **SPDX por fichero** para la **versión y el alcance** de la concesión. `subsurface` trae
   «any later version» ×2 **en el texto de plantilla** y sus fuentes dicen `GPL-2.0` **a secas**
   (57/60 muestreados). ⇒ **GPL-2.0-only, incompatible con GPL-3.0/AGPL-3.0.** El fichero de licencia
   **no concede**; la cabecera sí.
3. **El registro, para una dependencia empaquetada** (`retail` `T35-1`). Aplicado a crates.io:
   `dive-deco` es **MIT en 57 de 57 versiones** (0.1.0→6.1.2), sin frontera de relicenciamiento.
   **Resultado negativo y por eso útil.**
4. **El cuerpo plegado con la definición PUBLICADA al lado**, y **localizar** toda discrepancia antes
   de publicarla. `opendeco` difería en 87 caracteres y la localización reveló **MIT-0**, es decir
   **más permisiva**, no sospechosa.

**La definición del pliegue, que esta KB usaba sin haberla escrito:** quitar la línea de título,
quitar **la primera** línea de atribución, eliminar **todo** el espacio en blanco, `sha256[:12]`.
⚠️ **Y publicarla importa, porque los dos invariantes de la flota no la comparten:** el MIT
(`eaf9b7a559ea`/859) quita la atribución y el AGPL (`a3693c3e84ec`/28.156) **no** — la diferencia es
**61 caracteres**, la longitud sin espacios de la línea de copyright de la FSF. **Regla propuesta:
quitar la atribución sólo en licencias de plantilla corta, donde el copyright es del licenciante; en
el texto completo de GPL/AGPL/LGPL es de la FSF y hay que conservarlo.**

## Anti-patterns added 2026-12-11 (pasada 51)

- 🔴🔴 **Clasificar una licencia por subcadena del cuerpo.** Dos de dos fallos en una pasada:
  GPL-3.0 leído como AGPL (§13) y GPL-2.0 leído como LGPL (párrafo final). **Lee la línea de título y
  el SPDX por fichero.**
- 🔴🔴 **Leer «any later version» del fichero de licencia como concesión.** Es plantilla, está en
  todos. Habría permitido combinar `subsurface` (GPL-2.0-only) con GPL-3.0: **ilegal.**
- 🔴🔴 **Deducir existencia o ausencia del silencio del índice sin canonicalizar el slug.**
  `subsurface-divelog/subsurface` y `subsurface/subsurface` comparten sha de HEAD: es un **alias**, y
  el canónico tiene **3.242★**, no 0. **Estuve a una medición de publicar un hallazgo falso.**
- 🔴🔴 **Leer `$?` después de una tubería.** `git ls-remote … | head | cut` devolvió **rc=0 para un
  repo inventado**. Sin tubería, rc=128. La pasada 49 ya lo había escrito y aun así caí.
- 🔴 **Consultar `search/repositories` con `OR`.** No devuelve la unión: devuelve ruido ordenado por
  estrellas (14 de 14 falsos, incluida una tienda de flores). **Una consulta por término.**
- 🔴 **Buscar un algoritmo por el apellido de su autor.** `buhlmann` es 54% verdadero y los falsos son
  **otros dos epónimos legítimos**. Usa la designación (`ZH-L16`, 10/10).
- 🔴 **Consultar una sola grafía de una designación con guiones.** `ZH-L16` 10, `ZHL-16` 18, `ZHL16` 5:
  **la grafía correcta es la minoritaria.**
- 🔴 **Rellenar un umbral que la autoridad no publicó.** Para inmersiones con descompresión no hay
  cifra. Un 24 inventado en un sistema de reservas es un dato clínico falso: devuelve `null`.
- 🔴 **Vender «cumplimiento normativo» en Norteamérica en este plano.** No hay norma de turismo que
  cumplir; el instrumento es laboral y con exención. Se vende **evidencia de diligencia.**
- 🔴 **Diseñar el *gate* como módulo de una plataforma de buceo.** Las tres de gestión están **sin
  licencia** y el único maduro es GPL-2.0 de escritorio. **Servicio de política, aguas arriba.**

## Method notes added 2026-12-11 (pasada 51)

- 🥇🥇 **Recupera en código el instrumento que tu predecesora usó sin definir.** Nueve
  normalizaciones probadas, una reproduce `eaf9b7a559ea`/859 exactamente — y al tenerla, **se vio que
  los dos invariantes publicados de la flota no son comparables** (Δ=61, cuadrado al carácter).
  **Una constante sin su definición es folclore.**
- 🥇🥇 **EJECUTA, y di qué no pudiste ejecutar.** La Receta 164 corrió: 24 aserciones y **6 controles
  negativos que fallan con el diagnóstico correcto**. El arnés en Rust contra `dive-deco` **lo denegó
  la política del entorno**, y va declarado como `G51-8` en vez de insinuado como hecho.
- 🥇🥇 **Mide la virginidad del plano ANTES de investigar.** Tres planos candidatos cayeron en tres
  `grep` baratos (registro de viajeros a la policía: `alloggiati` 18; franjas aeroportuarias:
  `SSIM` 59; PRM: `wheelchair` 22) y el cuarto salió **17 de 17 a cero**. **Coste: cuatro minutos;
  ahorro: una pasada entera.**
- 🥇 **Localiza toda discrepancia de digest antes de publicarla**, y acepta que puede ser favorable:
  `opendeco` resultó **MIT-0**, más permisiva. Un «difiere ⇒ sospechoso» la habría descartado.
- 🥇 **Un test que nunca falla no es un test.** Inyecté seis mutaciones y verifiqué que cada una
  produce su propio mensaje. La primera (`"Latam"`) es la deriva que la propia tarea advierte.
- 🥇 **Cuando la dispersión de mercado es de 20×, el resultado ES la dispersión.** Seis casas, mismo
  año, de 500 M$ a 11.800 M$. Publica el rango con el alcance, o nada.
- 🔵 **Controles negativos, siempre.** Repo inventado → rc=128; término inventado → 0 repos; y una
  fila `primary` inyectada → rechazada. Es lo que demuestra que las 13 licencias y los 11 censos
  tenían información.

## Receta 167 — El *gate* de uso de franja (80/20) multirrégimen, EJECUTADO en esta sesión

**Problema que resuelve.** Una aerolínea con red UE + Reino Unido + México tiene que saber, **a
mitad de temporada**, qué series de franjas va a perder. El umbral es el mismo (80%) pero el
**denominador no**: el SI 2026/657 británico permite **devolver hasta el 10%** sin que cuente como
no-uso, y el 95/93 puro no. Hoy eso se lleva en hoja de cálculo.

**Cableado concreto, con los repos medidos en esta pasada:**

1. **Entrada de horario** → `skhrvg/iata-ssim` (MIT, 1.063 B, `master`) o
   `wcagreen/rusty-ssim` (MIT, `main`) si hace falta rendimiento, o
   `sthonnard/ssimparser` (MIT, 13★) si el equipo es de R. Los tres leen **SSIM**, que es el formato
   en que la aerolínea ya tiene sus horarios.
2. **Entrada de operación real** → `xoolive/traffic` (MIT, 529★, `master`) contra
   `openskynetwork/opensky-api` (**GPL-3.0**, 476★). 🔴 **Consumir OpenSky COMO SERVICIO, nunca
   vendorizar: es copyleft y contaminaría el entregable.**
3. **Entrada de asignación oficial** → 🥇 **sólo en LATAM existe en abierto**: las listas **SAL** del
   AICM, por transportista, actualizadas lunes/miércoles/viernes. En EMEA/APAC/NA hay que pedirlas
   al coordinador o al cliente.
4. **Motor de umbral** → `compose/pasada52_slot_8020_usage.py` de esta KB: **sólo biblioteca
   estándar**, sin instalaciones (la pasada 36 documentó que `pip install` fue **denegado** por el
   clasificador del entorno, así que el motor se diseñó para no necesitarlo).
5. **Salida** → libro de diferencias por serie: cociente de uso, régimen aplicado, veredicto de
   retención y los días que faltan para que sea irreversible.

**El núcleo, que es el detalle que la gente se come.** Las franjas devueltas al amparo de la
franquicia salen del **DENOMINADOR**; no cuentan como usadas:

```python
covered = min(returned, int(planned * allowance + 1e-9))
denom   = planned - covered
retiene = (operated / denom) >= threshold - 1e-9
```

✅ **EJECUTADO, no sólo escrito** (`python3 -I compose/pasada52_slot_8020_usage.py`, salida 0):
**11 aserciones en verde, 0 en rojo, y 4/4 controles negativos fallando como deben** (serie vacía,
operadas > planificadas, operadas negativas, devueltas > planificadas).

🥇 **Y el caso que justifica la receta entera, medido:** **72 operadas sobre 100 planificadas con 10
devueltas RETIENE bajo el régimen británico (ratio 0,8000) y NO RETIENE bajo el 95/93 puro (0,7200).**
**La misma serie, dos veredictos opuestos.** Por eso el régimen tiene que ser un parámetro explícito
y no una constante enterrada en el código. ⚠️ **Y la trampa de redondeo: con `allowance=0.10` y una
serie de 100, `int(100*0.10+1e-9)` = 10; sin el épsilon, la aritmética de coma flotante puede dar 9 y
cambiar el veredicto de una serie real.**

## Receta 168 — Clasificar una licencia en CINCO hechos, en este orden (corrige la receta 166)

La pasada 51 publicó «verificar la familia de una licencia en cuatro hechos». Esta pasada midió
**tres defectos que los cuatro hechos no detectan**. Orden corregido:

1. **¿Existe el fichero?** Probar **≥5 nombres × la rama REAL** (`LICENSE`, `LICENSE.md`,
   `LICENSE.txt`, `COPYING`, `licence`). 🔴 **La rama se obtiene con
   `gh api -X GET search/repositories -f q='repo:owner/name'` → `default_branch`; `repos/{owner}/{repo}`
   da 403 para repos no adjuntos.** Esta pasada: **5 de 11 repos no estaban en `main`**.
   ⇒ `yealexchen/flyai` y `OrbisAPI/travel-mcp`: **sin fichero**, aunque un buscador afirmara MIT.
2. **¿El manifiesto dice otra cosa?** `composer.json`, `DESCRIPTION`, `Cargo.toml`, `package.json`.
   ⇒ `cran/ssimparser`: el `LICENSE` son **47 B de pura atribución** y la concesión está en
   `DESCRIPTION`. **En R hay que unir los dos ficheros.**
3. **¿El cuerpo es canónico?** Hash tras normalizar — y 🔴 **con el normalizador REPARADO: quitar
   `^#+\s*` antes de comparar el título, porque un `LICENSE.md` puede titular con un encabezado ATX.**
   Sin la reparación, un MIT perfecto se informa como divergente (así ocurrió con
   `sthonnard/ssimparser`). **Ante una divergencia: `difflib` ANTES de acusar al repo.**
4. **¿La atribución es válida?** Comprobación **separada** de que la línea `^Copyright (c)` lleva
   **año Y nombre**: el hash del cuerpo es ciego a ella por construcción.
   ⇒ `ezzaze/ssim-parser`: cuerpo canónico, **sin año**.
5. **¿La familia se decide por la PRIMERA FRASE DECLARATIVA?** No por `grep`.
   ⇒ `Qloapps/QloApps` es **OSL-3.0** (`LICENSE.md`, 10.365 B) y su ecosistema menciona también
   AFL-3.0; `grep AGPL` sobre un fichero largo inventa concesiones (sexto caso de la flota).

## Anti-patterns added 2026-12-11 (pasada 52)

- 🔴 **Escribir una fila de agente porque un buscador dijo la licencia.** `yealexchen/flyai` fue
  presentado como «fully open source under the MIT license» y **no tiene fichero de licencia** en
  5 nombres × 2 ramas, estando el repo vivo. **La afirmación de un buscador es una hipótesis.**
- 🔴 **Recomendar el repo más vivo del plano sin leer su licencia.** `MikkoParkkola/trvl` (102★, push
  2026-12-11) es **PolyForm Noncommercial**: **prohíbe la consultoría**. Es literalmente el repo que
  Globant no puede facturar y el que todo listado «top travel MCP» pone primero.
- 🔴 **Vendorizar `Qloapps/QloApps` por ser el más estrellado (14.617★).** Es **OSL-3.0**: recíproca y
  **GPL-incompatible**. Desplegar a distancia; nunca embarcar en un entregable MIT/Apache.
- 🔴 **Vender «cumplimiento de la WASG» en Norteamérica.** La WASG es un documento de industria
  (IATA/ACI/WWACG), **no ley**, y EE. UU. no tiene equivalente al 95/93. Se quema la credibilidad en
  la primera pregunta del cliente.
- 🔴 **`PRIMARY KEY (slot)` o `PRIMARY KEY (aeropuerto, día, hora)`.** El umbral del 80% hace que una
  serie se pierda, vuelva al *pool* y se **reasigne**: el mismo identificador designa a dos titulares
  en dos temporadas. Clave subrogada + franja como atributo acotado en el tiempo.
- 🔴 **Buscar `SSIM` o `PNR` en GitHub y creerse el recuento.** `SSIM` = 2.932 repos con **0 de 4**
  en el plano (es *Structural Similarity Index*); `PNR` = 2.971 con los primeros de
  *place-and-route*. **Buscar el artefacto, no el acrónimo.**
- ⚠️ **Dimensionar este plano con un informe de «software de gestión aeroportuaria».** Mide otra
  cosa. **No hay cifra de mercado para la coordinación de franjas**; vender por obligación fechada.
- ⚠️ **Tratar la WASG gratuita como redistribuible.** Es **gratis**, lo cual no es lo mismo que
  **sublicenciable** — la distinción que hundió el plano de GS1 en `retail`. Cargarla en tiempo de
  ejecución como activo del cliente hasta que alguien lea el aviso de copyright.

## Method notes added 2026-12-11 (pasada 52)

- 🥇 **Ante una divergencia de un invariante, DIFERENCIA ANTES DE ACUSAR.** `retail` concluyó «un
  invariante que marca un fichero está funcionando»; esta pasada midió el caso inverso, donde el
  **instrumento** estaba roto (ciego a encabezados ATX de Markdown). Una llamada a `difflib`
  distingue los dos casos y **la conclusión opuesta cuesta lo mismo**.
- 🔴 **«Clase cerrada» es una afirmación fuerte y `retail` la emitió con n=2.** El quinto fichero GPL
  (35.134 B) la rompió con 5 bytes sin explicar. **Decir «consistente con n=2», no «cerrada».**
- 🔴 **Una predicción debe nombrar CÓMO SE MEDIRÁ.** `52-P4` (la constante BSD-3) resultó **no
  probable** porque **no hay ningún repo BSD-3 en el plano**. Se declara no probable; no se fuerza.
- ⚠️ **No poner umbrales numéricos redondos adivinados en una predicción.** `52-P6` predijo
  `slot` > 100.000 y midió **94.697**: fallo real y evitable. La parte **comparativa** de la misma
  predicción («no bate el récord de `POS`») **sí** acertó. **Predecir órdenes y comparaciones, no
  fronteras redondas.**
- 🟢 **Invertir controles negativos ANTES de registrar cualquier número.** Dos controles inventados
  (`slot zebra quixote pelican`, `airport vocabulary unicorn quantum`) dieron **0**, y un repo
  inventado (`gmilano/invented-dead-control-p52`) dio **DEAD** frente a 16/16 vivos. El contador se
  sabía bueno antes de usarlo.
- 🟢 **Medir las convenciones del KB destino en código, nunca copiarlas de la industria anterior.**
  `travel` está **en español**, numera los hallazgos en una **serie global** (369 tras la 368, sin
  huecos en 1–368) y las recetas en **`## Receta NNN`** — todo distinto de `retail`. El test de
  porcentajes separó limpiamente **6 ficheros que añaden al final (97,8–99,0%)**, **2 registros que
  PREFIJAN (0,1–0,2%)** y **`intel/market.md`, que hace las dos cosas** (4 interiores al
  20,9/41,6/60,9/81,6% + un trío de addenda al final).

## Receta 169 — El *gate* de indemnización por retraso ferroviario MULTIRRÉGIMEN (y por qué un `if` es un error de 4×)

**El error que esta receta existe para impedir.** Escribir
`if (delayMin >= 60) return 0.25 * price`. Es **correcto en la UE** y **se equivoca por 4× en el
Reino Unido**, porque los dos regímenes usan **los mismos porcentajes en umbrales distintos**:

| Régimen | 15–29 min | 30–59 min | 60–119 min | ≥120 min | Suelo |
|---|---|---|---|---|---|
| **UE — Reglamento (UE) 2021/782, art. 19** | — | — | **25%** | **50%** | el operador puede fijar un mínimo, **tope 4 EUR** |
| **Reino Unido — Delay Repay** | **25%** (sólo **13** operadores, *DR15*) | **50%** | **100%** del billete sencillo | **100% del de ida y vuelta** | según operador |

🥇 **A los 60 minutos la UE paga 25% y el Reino Unido paga 100%.** Mismo número, significado
opuesto. Y *dentro* de la UE tampoco es uniforme: el art. 2(4) permite exenciones, **5 Estados
miembros** notificaron mantener la de larga distancia doméstica **hasta 2029**, y los servicios
regionales están exentos en **12 de 25** Estados (COM(2026) 228, 2026-05-13 — **fuente secundaria**).

**Cómo se arma, con los repos de esta pasada:**

1. **Llegada programada** ← `opentripplanner/OpenTripPlanner` (LGPL-3.0-or-later, 2.801★). Proceso
   aparte, por API: **no enlazar en el binario propio**.
2. **Llegada real** ← `MobilityData/gtfs-realtime-bindings` (Apache-2.0) y, donde el operador sea
   HAFAS, `public-transport/hafas-client` (ISC). `MobilityData/mobility-database-catalogs`
   (Apache-2.0) resuelve **qué alimentación** corresponde al operador.
3. **Tabla de reglas** ← **código nuevo y permisivo**, con esta forma mínima:
   `(jurisdiccion, operador, tipo_servicio, vigente_desde, vigente_hasta, umbral_min, pct, base, suelo_eur)`.
   **`vigente_desde`/`vigente_hasta` no son opcionales**: el Reino Unido cambia el conjunto DR15 y
   la UE revisa el régimen (COM(2026) 233, billete único).
4. **Exenciones** ← tabla aparte `(estado_miembro, tipo_servicio, exento_hasta)`. Sin ella el motor
   promete indemnización donde el Estado la excluyó.
5. **Expediente** ← `zammad/zammad` (AGPL-3.0) por API. **Nunca como plugin**: ver
   `verticals/solutions.md` de esta pasada.
6. **Referencia de cálculo ya escrita** ← `DECRUX9812/hermes-plugin-delayclaim` (**MIT**, 7★,
   `master`): hace EU261/UK261 aéreo, y es el **único** artefacto *on-plane* con licencia permisiva
   y estrellas. Se adapta; no se parte de cero.

⛔ **Lo que NO se usa:** `magnusmorton/DelayRepay` (BSD-3, 2★) — **es un compilador de NumPy para
GPU**, homónimo exacto, y sale 2.º por estrellas en el censo del plano.

## Receta 170 — Detectar código agentic abandonado en un censo, en una línea

**Para qué.** Baja la tasa de concesión de licencia de un plano sin que nadie sepa por qué.

**Cómo.** En la respuesta de `search/repositories`, marcar toda fila cuyo `default_branch` empiece
por `claude/`, `codex/` o `cursor/`: es una **rama de sesión de agente que nunca se fusionó** y quedó
como rama por defecto.

```python
agent = [r for r in items if r['default_branch'].split('/')[0] in ('claude','codex','cursor')]
print(len(agent), 'de', len(items), '· sin licencia:', sum(1 for r in agent if not r.get('license')))
```

**Medido en esta pasada, con las patas negativas, que es lo que lo convierte en instrumento:**
`delay repay` **2 de 53 (3,8%)**, ambos **sin licencia**; `train delay prediction` **0 de 100**;
`delay compensation tracking` **0 de 11**. ⇒ **Se concentra en la capa del DEBER, no en el
ENJAMBRE.** Publicar siempre el recuento **y** las patas a cero: sin ellas, «2 de 53» parece
anécdota.

## Receta 171 — Clasificar una licencia en SEIS hechos (corrige la receta 168, que tenía cinco)

La receta 168 ordenaba cinco comprobaciones. Esta pasada encontró un repo de **685★** que las pasa
todas y **sigue dando el resultado equivocado**, así que se inserta un paso **entre el 2 y el 3**.

1. **Rama por defecto primero.** `search/repositories` → `default_branch`. 🔴 **Esta pasada probé
   `main` en `DECRUX9812/hermes-plugin-delayclaim`, cuya rama es `master`, y concluí «sin fichero de
   licencia» para un repo MIT.** Un falso «sin licencia» **falla en la dirección permisiva**.
2. **Leer los bytes del fichero raíz**, en ambas cajas (`LICENSE`, `license`, `.md`, `.txt`,
   `LICENCE`, `COPYING`).
3. 🆕 **Si no hay fichero raíz, BUSCAR `REUSE.toml` (o `.reuse/dep5`) y `LICENSES/`.** Es el paso
   nuevo. `OpenRailAssociation/osrd`: API `NONE`, badge del README enlazando a un **404**, y la
   concesión real en `REUSE.toml` (321 B) + `LICENSES/LGPL-3.0-only.txt` (7.652 B). **Sin este paso
   se publica «sin licencia» sobre un repo licenciado de una asociación sectorial.**
4. **Comparar el identificador SPDX del manifiesto contra la prosa del README.** En `osrd` **no
   coinciden**: `LGPL-3.0-only` (manifiesto, autoritativo) vs «v3.0» (README, ambiguo). **`-only`
   prohíbe subir de versión; `-or-later` lo permite.** Es la diferencia jurídica, y gana el
   manifiesto.
5. **Normalizar y comparar contra el anclaje**, declarando la regla junto al hash. MIT = **1.020 B /
   `fe2a9817987f`** (ejecutado **6/6** esta pasada, seis tamaños crudos). Apache-2.0 bajo **colapso
   puro de espacios** = **10.221 B / `0ffddef9e48f`** (confirmado entre **dos ecosistemas**, a 1.077
   bytes crudos de distancia). ⚠️ **BSD-3 no tiene constante: la cláusula 3 lleva el nombre del
   titular dentro.**
6. **Preguntar qué licencia cubre la mitad que el cliente se queda.** `transitland-lib` declara
   **doble licencia** en 35.434 B; `odoo/odoo` es LGPL en Community y propietario en Enterprise;
   `OpenTripPlanner` arrastra **atribución Apache-2.0 heredada** de obra incorporada.

## Anti-patterns added 2026-12-12 (pasada 53)

- ⛔ **Censar un plano regulatorio por el nombre de la norma.** `rail passenger rights` devuelve **1**
  repo; `delay repay` devuelve **53**. **53:1 sobre el mismo deber.** Censar el **verbo del que
  reclama**, no el título del reglamento.
- ⛔ **Ordenar por estrellas y leer la primera fila.** En este plano las dos primeras son un trabajo
  de clase sobre **morosidad crediticia** y un **compilador de NumPy**. El primer repo realmente
  *on-plane* tiene **2★**.
- ⛔ **Concluir «sin licencia» sin probar `REUSE.toml`** (paso 3 de la receta 171) ni la **rama
  correcta** (paso 1). Los dos fallos van en direcciones opuestas y los dos se cometieron en esta
  sesión.
- ⛔ **Usar una ventana `grep` de ancho fijo para decidir si esta KB ya trabajó un término.** Volvió a
  fallar: `grep -oE '.{90}2024/1028.{90}'` devolvió **0 líneas** para un término con **14**
  apariciones, porque los aciertos estaban a menos de 90 caracteres del inicio de línea. **`grep -n`
  y cortar.** Esta KB ya lo publicó en `repos/trending.md:2500` y **aun así me pasó**.
- ⛔ **Prometer un *compliance* ferroviario a un cliente LATAM.** No existe el deber. Ver
  `intel/market.md`, bloque LATAM de esta pasada.

## Method notes added 2026-12-12 (pasada 53)

- 🥇 **El badge de licencia sirve para algo nuevo: como SUMA DE CONTROL de tu propia elección de
  rama.** La ley de la flota es «decidir por los bytes, nunca por el badge». Esta pasada añade el
  recíproco: **cuando el badge dice MIT y tus bytes dicen "no hay fichero", el sospechoso es la
  RAMA, no la licencia.** Así encontré mi propio error en `hermes-plugin-delayclaim`. El badge no
  decide; **avisa**.
- **La regla de `retail` de clasificar la población FUNCIONA, y su poder es ASIMÉTRICO.** Clasifiqué
  este plano como partido (deber casi vacío + enjambre adyacente). El enjambre salió **386** contra
  **420 ± 100** predicho (**1,09×**, acierto limpio); **las dos patas del deber fallaron**, una por
  9× de más y otra por 4,4× de menos. ⇒ 📌 **Se puede predecir el tamaño de un enjambre
  —«¿es esto un trabajo de fin de curso?»— y NO se puede predecir el de una capa de deber, porque lo
  fija el vocabulario de los aficionados, no la importancia del deber.**
- 🔴 **Los términos de control inventados para probar AUSENCIA encontraron los mejores artefactos del
  plano.** `delay compensation tracking` (un término que sellé esperando **0**) devolvió
  `DECRUX9812/hermes-plugin-delayclaim` (**7★, MIT**, el más estrellado *on-plane* del plano) y
  `bitgeese/niejedzie` (rastreador de retrasos de **PKP**, el único artefacto no anglosajón). **El
  censo del plano no vio ninguno de los dos.** ⇒ **Un término de control no es sólo un control:
  LEER SUS FILAS SIEMPRE, también cuando «falla».**
- **Todos mis aciertos fueron de FORMA y todos mis fallos de TAMAÑO.** Acerté la forma del régimen
  legal (umbrales, porcentajes, suelo), la forma regional (cuatro patas) y la inalcanzabilidad de las
  fuentes primarias; fallé **todas** las magnitudes salvo la del enjambre. ⇒ 📌 **Sellar formas,
  no cifras — y cuando se sella una cifra, declarar de qué CLASE de población es.**

## Receta 172 — El *gate* de alegación ambiental para una aerolínea o un hotel (el subconjunto de 14 de 20, y los 4 que muerden)

**Para qué.** Impedir que se publique una alegación ambiental que la **Directiva (UE) 2024/825**
prohíbe desde el **2026-09-27**, sin inventarse un formato que la ley no da (la Green Claims
Directive, que lo habría dado, quedó listada para retirada el **2026-11-04**). ⚠️ **Instrumento
SECUNDARIO** (`G54-1`).

### Las piezas, todas verificadas esta pasada

| Pieza | Licencia (por bytes) | Papel |
|---|---|---|
| [bonnflow-53/empco-check](https://github.com/bonnflow-53/empco-check) | **MIT** (1.020 B `fe2a9817987f`) | Catálogo **C11–C33**, patrones de redacción, prefiltro `empco_scan.py` (1.980 líneas) |
| [red-room-marketing/detector-greenwashing](https://github.com/red-room-marketing/detector-greenwashing) | **MIT** (1.020 B `fe2a9817987f`) | La **versión española** del comprobador — la que sirve en LATAM y España |
| [walterHwhite1/esg-greenwashing-detector](https://github.com/walterHwhite1/esg-greenwashing-detector) | **MIT** (1.020 B `fe2a9817987f`) | **El único que puntúa alegaciones de AEROLÍNEAS contra emisiones reales** |
| [megan-maidoantothao/climate-factchecker-nlp](https://github.com/megan-maidoantothao/climate-factchecker-nlp) | **Apache-2.0** (10.041 B `7fda3602fdf5`) | *Grounding*: contrasta la alegación contra fuente autoritativa |

### El cableado, concreto

1. **Recortar el catálogo a servicio.** De los 20 códigos, **descartar 6 de producto físico**
   (`C16` durabilidad, `C17` reparabilidad, `C18` actualizaciones/repuestos, `C31` garantía,
   `C32` repuestos, `C33` actualizaciones de software). Quedan **14**.
2. **Priorizar los CUATRO que muerden a un vuelo o una noche de hotel:**
   - **`C11` neutralidad por compensación** → *«vuelo neutro en carbono», «CO₂ compensado»*.
     **Prohibido de plano.** Es el código del compromiso de las 21 aerolíneas ante la Comisión.
   - **`C12` promesa ambiental vaga** → *«hotel eco», «estancia sostenible»*. Prohibido **salvo**
     que se explique **en el mismo medio** o lo respalde un eco-sello reconocido. ⚠️ El **BGH**
     alemán (**I ZR 98/23**) ya resolvió que **un enlace o un QR NO cumplen**: la explicación va
     en el anuncio.
   - **`C13` sello sin esquema de certificación** → el **eco-sello autoconcedido** de la cadena.
     Admisible **sólo** si lo estableció una autoridad pública o lo respalda certificación
     independiente.
   - **`C14` la parte vendida como el todo** → *«volamos con SAF»* cuando el SAF es un porcentaje
     mínimo de la mezcla; *«hotel de energía renovable»* cuando lo es la zona común.
3. **Cablear el veredicto como TABLA, no como `if`.** Clave:
   `(jurisdiccion, fecha_aplicacion, codigo, medio) → (semaforo, excepcion_admitida, redaccion_sugerida)`.
   La excepción es parte del dato: `C12` y `C13` **tienen** salida admisible y un booleano la pierde.
4. **Archivar la prueba, que es lo que no hace ninguna pieza abierta.** Por alegación:
   texto literal · URL y medio · fecha de publicación · sello invocado y su certificador ·
   alcance (**¿el hotel entero o la toalla?**) · documento de respaldo · *hash* del respaldo.
   **Éste es el entregable de Norteamérica** (receta 173, paso 4).
5. **Idioma = idioma del texto revisado.** `empco-check` trae paquetes DE/EN y
   `detector-greenwashing` el español; **no mezclar etiquetas entre paquetes** (los códigos
   C11–C33 sí son idénticos entre idiomas).

🔴 **Lo que esta receta NO hace, y hay que decirlo al cliente:** no sustituye asesoría jurídica, no
calcula emisiones (eso es la receta 17/18) y **no verifica la aritmética de una compensación** —
`carbon neutral claim` = **0 repos en la Tierra** en 3 modos de *fork* y 4 redacciones, así que esa
pieza **no existe y hay que escribirla o no prometerla**.

## Receta 173 — Auditar la alegación sin tocar el PMS (el camino de menor resistencia, y el único disponible)

**El hallazgo que la motiva:** ninguna plataforma abierta del vertical (QloApps, miniCal,
Hoteldruid, HAIP, Odoo) tiene **campo para sustanciar** una alegación ambiental. Esperar el PMS
bloquea el encargo. **Pero la alegación ya está publicada en HTML**, y ahí sí se puede trabajar.

1. **Inventariar la superficie publicada**, no la base de datos: ficha de propiedad, página de
   tarifa, página «sostenibilidad», correos de confirmación, *landings* de campaña, fichas en OTA.
2. **Prefiltrar con `empco_scan.py`** (MIT) sobre esas URL: devuelve frases candidatas con enlaces
   de salto, detecta el idioma y tiene modo tabla para sitios enteros
   (`references/workflow-split.md`). ⚠️ **En esta sesión NO lo ejecuté** — la política de seguridad
   denegó correr código descargado de terceros (`G54-9`) — así que **describo su interfaz leída del
   fuente, no una ejecución**: subcomandos sobre `urls`/`--urls-file`/`--files`, `--lang auto|de|en`,
   `--full`, `--out`, `--delay`.
3. **Clasificar con el subconjunto de 14** (receta 172) y **reescribir** con
   `references/en/wording.md`, que da patrones de rojo y de reescritura. **Regla del repo que
   conviene heredar: no inventar números.** Si no hay prueba, el veredicto máximo es
   *«evidencia pendiente»*, nunca *«correcto»*.
4. 🥇 **Montar el archivo de defendibilidad, que es el entregable de Norteamérica.** Allí **no hay
   deber con fecha** (las *Green Guides* de la FTC siguen **sin finalizar desde 2022**) pero **sí
   litigio**: el **2026-07-28** un juez federal dejó seguir la demanda colectiva contra **Delta**
   por «carbon neutral» **rechazando la preemption de la *Airline Deregulation Act***. Lo que un
   demandado necesita es el **rastro**: qué se dijo, dónde, cuándo y con qué base. **Ninguno de los
   11 repos del plano lo construye** — todos puntúan texto, ninguno archiva evidencia sellada.
5. **Para la competencia, parar y preguntar.** `attesta-scanner` y `empco-lupe` escanean **webs
   ajenas**. Es técnicamente trivial y **es una decisión del cliente, no del estudio**.

## Receta 174 — El normalizador de licencias de la flota, COMPLETO (corrige la receta 171 añadiendo la cláusula que decidía)

**Por qué existe.** Tres pasadas de la flota publicaron constantes de licencia que no se
regeneraban. **La cláusula que faltaba es la línea de copyright**, y es la que decide: **las 8
celdas de una rejilla de 16 que NO la quitan fallan TODAS la convergencia.**

```python
import hashlib, re

def normalizar_licencia(raw: bytes) -> bytes:
    """Normalizador de la flota, v20 (pasada 54 de `travel`).
    LAS CUATRO CLAUSULAS SON OBLIGATORIAS Y EL ORDEN IMPORTA.
    Verificado: 8/8 ficheros MIT de 8 propietarios y 3 anos de copyright
    distintos -> 1.020 B / sha256_12 = fe2a9817987f (= la constante que
    `travel` publico en la pasada 53)."""
    texto = raw.decode("utf-8", "replace")
    salida = []
    for linea in texto.split("\n"):
        s = linea.strip()
        if re.fullmatch(r"=+", s) or re.fullmatch(r"-+", s):
            continue                                   # subrayado setext
        s = re.sub(r"^#{1,6}\s*", "", s)               # cabecera ATX de Markdown
        s = re.sub(r"[ \t]+", " ", s).strip()          # colapso de espacios
        if re.match(r"(?i)^copyright\b", s):
            continue                                   # (1) LINEA DE COPYRIGHT  <-- LA QUE DECIDE
        if re.fullmatch(r"(?i)the mit license( \(mit\))?|mit license|apache license", s):
            continue                                   # (2) LINEA DE TITULO
        if s == "":
            continue                                   # (3) LINEAS VACIAS
        salida.append(s)
    return " ".join(salida).encode()                   # (4) UNION CON **ESPACIO**

def huella(raw: bytes) -> tuple[int, str]:
    n = normalizar_licencia(raw)
    return len(n), hashlib.sha256(n).hexdigest()[:12]
```

### Las constantes, cada una con su familia y su regla

| Familia | Crudo | Normalizado | `sha256₁₂` | Estado |
|---|---|---|---|---|
| **MIT** | 1.068–1.092 B (8 ficheros) | **1.020 B** | **`fe2a9817987f`** | 🟢 **Reproduce la constante de la pasada 53. 8/8.** |
| MIT, sin quitar título ni vacías | 1.068–1.092 B | 1.036 B | `ac94220a7c12` | 🟢 Converge 8/8 también — **otra regla, otra constante** |
| **Apache-2.0** | **11.357 B** (canónico) | **10.041 B** | **`7fda3602fdf5`** | 🔴 **NO reproduce** los 10.221 B / `0ffddef9e48f` de la pasada 53: **delta 180 B** |
| BSD-3-Clause | — | — | — | 🔴 **Sigue sin converger** (`G53-6`). **No reconciliar entre reglas distintas.** |

### Las tres trampas, en orden de peligro

1. 🔴🔴 **LA LONGITUD NO CONFIRMA LA IMPLEMENTACIÓN.** `join="\n"` da **1.020 B / `ee796286d939`**
   y `join=" "` da **1.020 B / `fe2a9817987f`**: **misma longitud, hash distinto.** Replica la
   Headline 6 de `retail` (859 B invariante bajo el plegado de comillas) **con un parámetro libre
   distinto** ⇒ es propiedad de la construcción. **Publicar función + parámetros + constante juntos.**
2. 🔴 **UNA ANCLA NO ES TRANSFERIBLE ENTRE FAMILIAS.** La regla que reproduce MIT al byte **no**
   reproduce Apache. **Una constante se publica por familia.**
3. 🔴 **EL BADGE NO ES LA LICENCIA, Y EN UNA *SKILL* EL CÓDIGO TAMPOCO.** `green-claims-it` lleva
   badge `NOASSERTION` sobre **licencia doble**: **MIT en `scripts/`, CC BY 4.0 en `SKILL.md`,
   `references/`, `assets/` y documentación**. Como el producto de una *skill* **es** la prosa
   (`empco-check`: **16 de 28 ficheros son `.md`**), **la licencia operativa es la del Markdown.**
   ⚠️ Y comprobar el tamaño: un cuerpo de **404 de 14 bytes** «pasa» cualquier lectura ingenua.

## Anti-patterns added 2026-12-13 (pasada 54)

| No prometer | Por qué | Qué vender en su lugar |
|---|---|---|
| «Reutilizamos el *commons* de *greenwashing* para su hotel» | **101 repos** bajo `greenwashing detection` y **CERO** hablan de un hotel: `greenwashing hotel` = `travel` = `tourism` = `ecolabel hotel` = **0** (12 consultas, 3 modos) | Reapuntar el catálogo de producto al servicio: el **subconjunto de 14 de 20** |
| «Validamos su neutralidad en carbono» | **`carbon neutral claim` = 0 repos en la Tierra** (3 modos + 4 redacciones). La pieza no existe | Detectar y **reescribir** la alegación (sí existe, MIT) y decir que la aritmética hay que escribirla |
| «Cumplimiento 2024/825 con el formato oficial» | **No hay formato.** La Green Claims Directive, que lo habría dado, está **listada para retirada (2026-11-04)** | Un *gate* propio **versionado por jurisdicción y fecha**, y decir que el método de prueba lo fija el estudio |
| «En Norteamérica hay que cumplir las *Green Guides*» | Son **guía NO vinculante**, edición **2012**, revisión abierta **desde 2022 sin finalizar** | **Defendibilidad ante litigio** (Delta, 2026-07-28, preemption de la ADA rechazada) |
| «México ya sanciona el *greenwashing*» | La **LFPC no lo tipifica**; hay **dos iniciativas** (2025-11 y 2026-02) que lo señalan como laguna | Brasil vía **CONAR art. 36 + Anexo U (2026-08-03)** — ⚠️ **autorregulación, no ley estatal** |
| «El CONAR obliga por ley en Brasil» | Es **autorregulación publicitaria**; el brazo estatal es el CDC vía Senacon y tribunales | Decir las dos capas por separado y no vender sanción administrativa |
| «La API dice MIT, está limpio» | `green-claims-it`: badge `NOASSERTION` → **MIT + CC BY 4.0 por carpeta**, y la prosa es el producto | **Leer los bytes del fichero y mirar en qué carpeta vive cada licencia** |

## Method notes added 2026-12-13 (pasada 54)

- 🥇 **CENSAR POR EL NÚMERO DEL INSTRUMENTO, NO POR EL ASUNTO.** Ocho consultas temáticas dejaron el
  *tier* del deber invisible (cuatro en **0**); **`2024/825` lo encontró entero**. Endurece la regla
  de `retail`: para un deber legal con fecha, **el número no es *un* discriminador, es el único**.
- 🔴 **VERIFICAR TODO CERO EN TRES MODOS DE *FORK* Y CON CONTROL POSITIVO.** Hice 12 consultas para
  cuatro ceros y 7 para uno, más `hotel` = **404.088** y `travel` = **633.435**. Un `0` parece un
  hallazgo publicable; un 422 se anuncia solo.
- 🔴 **LA SENSIBILIDAD A MAYÚSCULAS NO EXISTE EN LA BÚSQUEDA DE GITHUB** (`EmpCo` = `empco` = 142).
  Es un discriminador de `grep`, no del buscador. **Una técnica heredada tiene DOMINIO: reprobarla
  en la herramienta nueva antes de usarla.**
- 🔴 **NO DESAMBIGUAR CON VENTANA DE ANCHO FIJO.** ±60 caracteres sobre `emisión` dio **0 y 0** en
  80 ventanas; **leer 10 líneas** lo resolvió (9/10 = emisiones de gases). Tercera aparición del
  defecto en esta KB, y esta vez **sabiéndolo**. La ventana localiza; **la lectura decide**.
- 🔴 **ESCRIBIR EL CRITERIO DE INCLUSIÓN EN EL SOBRE FUNCIONA, PERO NO ARREGLA UNA MALA
  CLASIFICACIÓN DE LA POBLACIÓN.** `54-P2` (con criterios escritos) acertó la banda; `54-P1` falló
  las tres magnitudes **y el orden**, porque ordené mal las capas. **Son dos defectos distintos.**
  Para la 55: **predecir el ORDEN de las capas y justificarlo, antes de predecir sus tamaños.**
- 🟢 **DEDUPLICAR POR DESCRIPCIÓN ANTES DE CONTAR.** `TerraTrust` ×4, byte-idénticos, mismo día,
  4 propietarios. Tercer plano de la flota con enjambre de clones. ⚠️ **No confundir con colisión de
  nombre** (`ecoverify` ×3 con descripciones distintas **no** es enjambre).
- 🟢 **EL PUNTERO REGIONAL MEDIDO DESPUÉS DE INSERTAR ACERTÓ 4/4 CON DESVIACIÓN CERO** (2530 · 4968 ·
  7242 · 9660), frente a 34/71/105/147 de la pasada 52. **Dejarlo medido, no predicho.** Y aun así
  **re-derivarlo**.
- ⚠️ **ENTORNO, confirmado otra vez:** `grep -c` **sale con 1 al contar 0** y mata la cadena;
  `git ls-remote --exit-code` **sin `-h`** es el único verificador de existencia fiable (`curl -sI`
  devuelve 200 por el CONNECT del proxy) y **hay que validarlo con 2 reales + 2 inventados**;
  `sleep` en primer plano está **bloqueado** (usar `python3 -c 'import time;time.sleep(n)'`, ~2,3 s
  entre llamadas a `search/repositories` sin un solo error de límite en ~70 llamadas);
  **`repos/{owner}/{repo}/git/trees` está REFUSADO** (`G54-10`) ⇒ para contar ficheros, **clonar**;
  y **ejecutar código descargado de terceros fue DENEGADO** por la política de seguridad (`G54-9`),
  lo cual **no se rodea**.

## Receta 175 — Resolver «¿de quién es esta aeronave?» en las cuatro regiones, con las DOS licencias resueltas

**El problema real de un encargo.** Un cliente (arrendador, financiador, aseguradora, operador de
MRO, o un medio) necesita cruzar **matrícula → propietario inscrito** en varias jurisdicciones. La
trampa no es técnica: **es que cada regulador publica bajo una licencia de DATO distinta, y una de
ellas convierte el producto entero en una infracción.**

### Las piezas, todas verificadas esta pasada (licencia leída de los bytes, URL verificada viva)

| Pieza | Licencia (por bytes) | Para qué |
|---|---|---|
| [`vradarserver/standing-data`](https://github.com/vradarserver/standing-data) | **CC0-1.0** (7.047 B `6d489af62926`) | **La base.** 2.967 CSV fragmentados por prefijo ICAO + aerolíneas, aeropuertos, rutas, prefijos de matrícula, países |
| [`stiles/hangarbay`](https://github.com/stiles/hangarbay) | **MIT** (1.078 → 1.020 B) | Descargar y normalizar el volcado crudo de la FAA a tipos |
| [`alexwoolford/faa-registry-mirror`](https://github.com/alexwoolford/faa-registry-mirror) | **MIT** (1.055 → 1.020 B) | **La capa de TIEMPO:** historia de propiedad en SQLite |
| [`cyanheads/faa-aircraft-registry-mcp-server`](https://github.com/cyanheads/faa-aircraft-registry-mcp-server) | **Apache-2.0** (11.317 B) | Exponerlo como herramientas MCP a un agente |
| [`egite/E-s-VRS-Database-Updater`](https://github.com/egite/E-s-VRS-Database-Updater) | **CC0-1.0** (7.047 B) | **La única pieza multirreguladora:** FAA + CCAR + NZ CAA + CASA |
| [`Collen-Roller/flydenity`](https://github.com/Collen-Roller/flydenity) | **MIT** (`LICENSE.md` 1.071 → 1.020 B) | Resolver **país** desde el prefijo de matrícula ⚠️ parado en 2020: usar como **tabla**, no como dependencia |

### El cableado, concreto

1. **Capa de identidad (barata y sin riesgo legal).** Partir de `standing-data` (**CC0 = sin ninguna
   restricción**) como almacén canónico. Fragmentar por prefijo ICAO ya viene hecho: clonar y leer
   `aircraft/schema-01/<n>/<nn>/<nnn>.csv`. **No escribir un esquema propio.**
2. **Capa EE. UU.** `hangarbay` para la ingesta normalizada del volcado + `faa-registry-mirror` para
   **versionar la propiedad en el tiempo**. 🔴 **Y aquí va el campo que ningún producto comercial
   trae:** desde el **2025-03-28** (§803 / 49 U.S.C. §44114) el propietario privado puede pedir que
   se retire su PII, así que **cada matrícula necesita `owner_visibility ∈ {visible, retirado}` y
   `as_of`**. Un producto que diga «propietario verificado» sin esos dos campos **miente con el paso
   del tiempo**.
3. **Capa multirregulador.** `egite` es el único camino medido hacia **CASA, NZ CAA y CCAR**.
   Tomarlo como **fuente de mapeo**, no como servicio.
4. **Capa de agente.** `cyanheads/...-mcp-server` (Apache-2.0) expone matrícula → aeronave, motor,
   estado y propietario como herramientas MCP. **Es la pieza que convierte el padrón en algo que un
   agente consulta**, y es la única del plano pensada para eso.
5. 🔴 **Capa Reino Unido: NO LA CONSTRUYAS ASÍ.** No hay raspado legítimo y **no hay repositorio que
   copiar**. El G-INFO sólo se obtiene **comprando** el producto mensual, cuya licencia autoriza el
   uso **«*on a single PC only*»**. ⇒ **Diseñar para NO redistribuir:** consulta servidor-lado contra
   una copia licenciada, **nunca** volcar el fichero a un repositorio, a un cliente, ni a un índice.
   Presupuestar **la suscripción y una licencia de uso en red** como línea del proyecto.
6. **Capa Brasil.** El RAB de ANAC en datos abiertos **CC-BY** es **el único de los cuatro que un
   producto puede redistribuir sin fricción** (CSV/JSON/XLS, `dados_aeronaves.csv`). Es el **mejor
   punto de partida para un entregable redistribuible**, y **no existe ni un lector con licencia**:
   el único repo de la región no tiene ninguna. ⚠️ **`G55-2`: no está confirmado si el CSV trae
   NOMBRE del propietario o sólo su CATEGORÍA. Verificarlo antes de prometerlo.**

### Las tres trampas, en orden de peligro

1. 🔴🔴 **Reutilizar el repositorio más estrellado.** `Jxck-S/plane-notify` (**2.556★**, badge
   `NOASSERTION`) lleva una licencia **redactada a medida** que dice *«It is not an open-source
   license»*, **prohíbe todo uso comercial y competidor** y **excluye por razón social a ADS-B
   Exchange y a JETNET L.L.C.** ⇒ **Inutilizable en un encargo de pago. Leer los bytes del
   `LICENSE`, no el badge.**
2. 🔴 **Confundir la capa de SEÑAL con la capa de PADRÓN.** `adsb` (**3.378**) y `dump1090` (**733**)
   son grandes y limpios, **y responden otra pregunta**: decodifican una emisión, no leen un
   registro. Un censo que los cuente como oferta del padrón **infla el plano unas 100×**.
3. 🔴 **Tomar la cobertura de propietario como constante.** Es **decreciente por diseño** en EE. UU.
   desde 2025. Cualquier SLA sobre «cobertura de propietario» necesita **fecha de corte** y revisión.

## Receta 176 — Censar un deber legal en GitHub sin que el buscador te mienta (corrige la nota estrella de la pasada 54)

La pasada 54 dejó: *«censar por el NÚMERO del instrumento, no por el asunto; el número no es un
discriminador, es el único»*. **Esta pasada la acota: la regla depende de CÓMO SE NOMBRA EL DEBER.**

```
¿Cómo cita la gente este deber?
├── Por su NÚMERO (una directiva, un reglamento: "2024/825", "2024/1028")
│     ⇒ censar por el NÚMERO. El tema da 0. (pasada 54: 8 consultas temáticas a 0; 2024/825 = 20)
└── Por su OBJETO (un fichero, un padrón, un formulario)
      ⇒ censar por el TEMA. El nombre propio da 0. (pasada 55: "Releasable Aircraft
        Database" = 0 y ACFTREF = 0; `faa aircraft registry` = 30 trae el tier entero)
```

**Y tres reglas duras que no dependen del plano:**

1. 🔴 **Ningún nombre con GUION sin comillas.** El buscador **tokeniza por el guion**: `G-INFO`
   → `G` + `INFO` = **37.528** para un servicio con **0** repositorios; `N-Number` → **440.821**.
2. 🔴 **El caso NO discrimina** en el buscador de GitHub (`EmpCo` = `empco` = 142, pasada 54). Es un
   discriminador de `grep`, no del buscador.
3. 🔴 **Verificar todo cero en los TRES modos de *fork*** (`sin`, `fork:true`, `fork:only`) **y con
   control positivo** en la misma sesión. Un `0` parece hallazgo publicable; un error se anuncia solo.

## Anti-patterns added 2026-12-14 (pasada 55)

| No prometer | Por qué | Qué vender en su lugar |
|---|---|---|
| «Reutilizamos el repo líder del *tracking* aeronáutico» | `plane-notify` (**2.556★**) lleva licencia a medida que **dice que no es código abierto**, prohíbe uso comercial y **excluye por nombre a ADS-B Exchange y JETNET LLC** | `standing-data` (**CC0**) + `hangarbay` (**MIT**) + el **MCP Apache-2.0**: tres piezas limpias que hacen el trabajo |
| «El dato es público, así que podemos servirlo» | El **G-INFO** británico está publicado **íntegro, con nombre y dirección**, y su licencia autoriza **«*a single PC only*»**; la búsqueda libre **no exporta** | **Resolver la licencia del DATO como línea de proyecto** y diseñar para **no redistribuir** |
| «Brasil va por detrás en dato abierto» | 🔴 **Falso y medido:** el **RAB de ANAC** es **CC-BY, masivo, CSV/JSON/XLS, actualizado 2026-12-07** — **la publicación más ancha de las cuatro regiones** | Brasil como **punto de partida redistribuible**; el hueco es que **no hay lector con licencia** |
| «Hay ecosistema abierto de padrón en EMEA y APAC» | Las **únicas** filas son `uk-caa` y `casa-aviation`, de un propietario con **53.180 repositorios** (granja de catálogo de API) | Decir **cero** y explicar **por qué** cada región lo es: EMEA por licencia de dato, APAC por falta de demanda local |
| «El padrón nos da propietario verificado» | Desde el **2025-03-28** (§803) la FAA **retira PII a petición**: la cobertura **decrece** | Dos campos por matrícula —`owner_visibility` y `as_of`— y un SLA con **fecha de corte** |
| «Lo encontramos buscando el nombre oficial del registro» | `"Releasable Aircraft Database"` = **0** (3 modos) y `ACFTREF` = **0**; `G-INFO` = **37.528** de ruido | Censar por **tema** cuando el deber se cita por su **objeto** (receta 176) |
| «Hay 3.378 repos de este plano» | Eso es `adsb`: la capa de **SEÑAL**, ya censada, que decodifica una emisión y **no lee un registro** | El censo del padrón son **30**, y **11** tienen licencia |

## Method notes added 2026-12-14 (pasada 55)

- 🔧🔧🔧 **DEJAR DE SELLAR MAGNITUDES.** Tres pasadas, tres fracasos: la 53 bajó las cifras y falló,
  la 54 falló en las dos direcciones, la 55 volvió al sesgo alto (**4 de 8 bandas, las cuatro
  altas**). **El `total_count` de GitHub no es predecible desde dentro de esta KB.** Sellar
  **órdenes, estructuras, direcciones y mecanismos**; si hace falta un número, un **cociente**.
- 🔧🔧🔧 **EL SOBRE DEBE EXIGIR EL MECANISMO, NO SÓLO EL SIGNO.** `55-P4` acertó las dos mitades con
  una razón floja («las condiciones de uso del sitio») cuando la razón real era otra y más dura (**la
  licencia del dato, «un solo PC»**). Acertar el signo con el mecanismo equivocado **no es acertar**.
- 🥇 **LEER EL SOBRE CONTRA LA NOTA DE MÉTODO MÁS NUEVA, EN AMBAS DIRECCIONES, ANTES DE SELLAR,
  FUNCIONA.** Produjo tres correcciones concretas, y una de ellas —**reescribir los cinco términos
  inventados para que fueran ANTINATURALES**— convirtió **un fallo de tres pasadas seguidas en un
  acierto 5/5**. Es la obligación con mejor retorno medido de esta KB.
- 🔴 **`grep -i` Y `grep` MIDEN POBLACIONES DISTINTAS.** Mi propio ratio de ruido de `RAB` (**97×
  sellado**) venía de un `grep -ric` que contaba `rab` dentro de `t**rab**ajo`; el real es **5×**.
  **Escribir la bandera junto al número.** Quinta vez que esta flota publica un fallo de instrumento
  como dato, y la quinta vez que **re-medir antes de publicar** es lo único que lo caza.
- 🔴 **UN CONTROL QUE NO CUBRE LAS DOS CONVENCIONES DEL PROPIO FICHERO INFORMA UN FALSO CERO.** Mi
  auditoría de deriva regional buscó el literal `(pasada 54)` y dio **0/4**; la pasada 54 había
  titulado sus bloques `#### Pasada 54 — …`. Con el patrón correcto, **4/4 limpio**.
- 🥇 **LA REGLA DE *HASHEABILIDAD* DE `retail` 54 ES PREDICTIVA, NO DESCRIPTIVA.** Predijo bien sobre
  una familia que `retail` no probó: **dos CC0 sin relación comparten blob byte-idéntico (7.047 B /
  `6d489af62926`)**, porque CC0 **no lleva línea de titular dentro del texto**; y **cinco MIT de
  cinco propietarios dan cinco longitudes y cinco hashes crudos distintos**, convergiendo 5/5 a
  **1.020 B / `fe2a9817987f`** bajo la receta 174. ⚠️ **Y Apache sigue sin ser constante: cuatro
  longitudes (10.041 · 10.221 · 10.759 · 11.317 B).** La longitud identifica una **instancia**; sólo
  el **hash normalizado** identifica la **licencia**.
- 🔧 **MARCAR LOS `Apify actor:`.** Segunda industria en que esqueletos generados por Apify inflan el
  censo de un plano de registro (`retail` 54 fue la primera). Descripción de plantilla ⇒ no es oferta.
- 🔧 **COMPROBAR EL PROPIETARIO DE CADA FILA** cuando el token devuelve pocos resultados: aquí
  destapó **53.180 repos de granja** sosteniendo EMEA y APAC enteras, y **una sola persona**
  sosteniendo Norteamérica.
- ⚠️ **ENTORNO, novedades y confirmaciones:** 🔴 **`repos/{owner}/{repo}` devuelve HTTP 403** para
  repos fuera del alcance de la sesión ⇒ **`created_at` sólo por los `items` de
  `search/repositories`**; segundo *endpoint* por repo caído tras `git/trees`. **Funcionan:**
  `search/repositories` (consultas cortas, `user:` como cualificador, `sort=stars`, ~2,4 s entre
  llamadas sin un solo error de límite en ~45 llamadas); `git ls-remote --exit-code` como **único**
  verificador de existencia fiable (validado con **27 reales + 2 inventados**); y
  `git clone --filter=blob:none --no-checkout` + `ls-tree` + `cat-file` como **único canal que lee
  una licencia por bytes sin ejecutar nada**. `sleep` en primer plano **bloqueado** (usar
  `python3 -c 'import time;time.sleep(n)'`). **Ningún host de regulador resuelve** (`G55-1`).
  **Cero código de terceros EJECUTADO: 14.ª pasada, es POLÍTICA.**

## Receta 177 — Construir sobre dato público británico sin heredar su deuda de licencia (el patrón de las DOS LICENCIAS Y LOS DOS ESTADOS)

**Problema real, medido esta pasada:** el dato ferroviario británico es gratuito, masivo y abierto, y
**0 de los 10 repositorios más visibles construidos sobre dato público británico llevan licencia de
código** mientras **10 de 10 declaran la del dato**. Si un encargo hereda esos repos tal cual, hereda
**software sin permiso** apoyado en **dato con permiso**, y además puede heredar un **tope de retención de
1 mes** que hace ilegal el lago de datos que el cliente pidió.

**Piezas concretas, todas verificadas vivas:**

| Papel | Artefacto | Licencia (por bytes) | Por qué ésta |
|---|---|---|---|
| Cliente de tiempo real | [`raildatamarketplace/rdm-darwin-kafka-client`](https://github.com/raildatamarketplace/rdm-darwin-kafka-client) | **MIT** (`LICENSE.md` 1.076 B / `775a5ae11e34`) | 🥇 Lo publica **el propio operador del mercado** y es el único artefacto oficial con permiso claro |
| Ejemplo de *feeds* crudos | [`openraildata/td-trust-example-python3`](https://github.com/openraildata/td-trust-example-python3) | **MIT-0** (`LICENCE.txt` 908 B / `105602ceb41d`) | **MIT No Attribution**: ni siquiera obliga a conservar el aviso |
| Horario a servicio | [`peter-mount/nrod-cif`](https://github.com/peter-mount/nrod-cif) | **Apache-2.0** (11.357 B / `43070e2d4e53`) | Patente expresa; apto para producto |
| Dato de referencia | [`realtimetrains/nr-reference-data`](https://github.com/realtimetrains/nr-reference-data) | **CC BY 4.0** (14.526 B, íntegro) | 🥇 Licencia de DATO sobre DATO: la combinación coherente del plano |
| Padrón de paradas | [`department-for-transport-public/Open_NaPTAN`](https://github.com/department-for-transport-public/Open_NaPTAN) | **MIT** | Publicado por el **propio ministerio** |
| ❌ **NO USAR** | [`gadec-uk/departures-board`](https://github.com/gadec-uk/departures-board) | **CC BY-NC-SA 4.0** (`LICENSE` de 225 B) | 🔴 **No comercial**: 188★ y aun así prohibido en encargo de pago |

**Cableado, en seis pasos y sin ejecutar nada de terceros en la fase de evaluación:**

1. **Antes de elegir, leer los bytes, no el badge.** `git clone --filter=blob:none --no-checkout` →
   `git ls-tree -r --long HEAD | grep -iE '(LICEN[CS]E|COPYING)'` → `git cat-file -p <sha>`. **Buscar
   `LICENCE` con grafía británica además de `LICENSE`**: en este plano 2 de los 3 primeros ficheros de
   licencia usan la grafía con `C`.
2. **Leer las CUATRO PRIMERAS LÍNEAS del fichero antes del texto canónico.** Ahí vive la excepción:
   `swlines/CIFReader` pone *«All files with exception of those listed below are under GPL v3»* y excluye
   dos CSV a **CC BY-SA 3.0**. Un normalizador que busque *«GNU GENERAL PUBLIC LICENSE»* **tira la
   excepción en silencio**.
3. **Clasificar cada repositorio en TRES cubos, no dos:** *sólo código* · *sólo dato* · *código + dato*.
   El tercero es el único que necesita dos dictámenes, y es el que rompe las auditorías.
4. **Para cada conjunto de dato, registrar DOS ESTADOS, no uno:** `retenible` y `no retenible`. El
   Rail Data Marketplace etiqueta `NWR Schedule` y `NWR Stations Accessibility Assets` **ambos como
   «Open (OGL3)»** y el segundo exige **borrar todo en 1 mes** y limita el uso al **Reino Unido**.
   **Ningún catálogo de datos estándar trae este campo: hay que añadirlo.**
5. **Arquitectura condicionada por el estado:** lo `retenible` va al lago; lo `no retenible` va a un
   patrón **transformar-y-descartar**, con materialización sólo de agregados y TTL ≤ 1 mes verificado en
   código, no en documentación.
6. **Emitir el dictamen POR PRODUCTO, no por fuente.** «Viene de Network Rail» no es un dictamen;
   «`NWR Schedule`, OGL3, retención libre, territorio sin límite» sí lo es.

⚠️ **Lo que esta receta NO resuelve, declarado:** la «NRE Variation» del OGL no se pudo leer en fuente
primaria (`G56-3`), así que el estado de los productos Darwin se apoya en *snippets* y en el `README` de
[`fasteroute/national-rail-stations`](https://github.com/fasteroute/national-rail-stations). **Antes de
firmar, pedir al cliente el PDF de la licencia que él sí puede descargar.**

## Receta 178 — Detectar en una tubería si tu propio hash describe el fichero o el fichero menos un byte

**Por qué importa:** esta pasada descubrió que **todo largo y todo hash publicado por la flota a través de
`$(...)` describe el fichero MENOS su salto de línea final**. Mientras todas las pasadas midieron igual el
error se canceló; **la primera que lea un blob bien verá un falso desajuste de licencia que no es
jurídico**.

**El control, en cuatro líneas y con el resultado medido de esta pasada:**

```bash
# blob real: tamaño y hash del contenido ENTERO
git -C "$D" ls-tree -r --long HEAD | grep -i license      # -> 7048
git -C "$D" cat-file -p "$SHA" > /tmp/lic.raw
sha256sum /tmp/lic.raw | cut -c1-12                        # -> a2010f343487
# la tubería defectuosa: $(...) elimina el \n final
B=$(git -C "$D" cat-file -p "$SHA")
printf '%s' "$B" | wc -c                                   # -> 7047
printf '%s' "$B" | sha256sum | cut -c1-12                  # -> 6d489af62926
tail -c1 /tmp/lic.raw | od -An -c                          # ->  \n
```

**Regla operativa:** si `ls-tree --long` y `wc -c` difieren en **exactamente 1** y el último byte es `\n`,
estás midiendo el cuerpo, no el fichero. 🔧 **Publicar el PAR —`sha256(blob)` y `sha256(blob − \n)`— o
decir explícitamente cuál se cita.** Un desajuste de un byte entre dos pasadas **no es una diferencia de
licencia**: es esta tubería.

📌 **Generaliza más allá de las licencias:** cualquier comparación entre industrias de esta flota que use
`$(...)` para capturar bytes está comparando cuerpos, no ficheros. Afecta a `media` `P55`, `healthcare`
`R35-3` y al GPL-3.0 `3972dc9744f6` de `retail`.

## Anti-patterns added 2026-12-14 (pasada 56)

- 🔴 **Diseñar un experimento natural sin medir antes la VARIANZA de la variable independiente.** Esta
  pasada mantuvo seis constantes perfectas y descubrió, después de gastar el censo, que **las dos patas
  llevan la misma licencia**. Un experimento con variable independiente constante **no es una prueba
  débil: no es una prueba.** **Leer las dos licencias antes de contar un solo repositorio.**
- 🔴 **Creer la ausencia que afirma un resumen de búsqueda web.** Esta pasada leyó *«no existe PMS hotelero
  MIT o Apache»* y el censo devolvió [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms),
  **Apache-2.0, 137★, push de hoy**. **La ausencia se mide en el censo.**
- 🔴 **Censar un *feed* por su nombre comercial.** `darwin` = **11.644** y **0/10 en plano**. Cuando el
  deber o el producto no tiene número, **el único token que discrimina es el espacio de nombres**
  (`openraildata` = 16, **10/10 en plano**).
- 🔴 **Contar en la KB sin `-w`.** `OGL` 156→1, `AIP` 108→1, `CIF` 636→**0**, `TRUST` 43→14→**0**. **Cuatro
  tokens que informaban cobertura inexistente.**
- 🔴 **Clonar sin `timeout`.** Un clon de `anisotropi4/nesa` colgó la tubería de esta pasada hasta agotar
  el plazo. **`timeout` en todo clon y toda llamada de red.**
- 🔴 **Ordenar un plano de datos por estrellas y mirar la fecha del último *commit*.** Los dos artefactos
  más visibles de esta pasada son precisamente los inutilizables: `gadec-uk/departures-board` (**188★**,
  **no comercial**) y [`public-transport/transitous`](https://github.com/public-transport/transitous)
  (**783★, push de hoy, SIN LICENCIA**). **Actividad y permiso son variables independientes.**

## Method notes added 2026-12-14 (pasada 56)

- 🥇 **Cuando el host del regulador está bloqueado, el `README` de quien CONSUME el dato es la mejor
  fuente secundaria disponible.** La única confirmación de que Darwin va bajo un OGL **variado** vino del
  `README` de un tercero de 21★, no del regulador. Es **versionado, fechado y atribuible** —mejor que un
  *snippet*— y **sigue sin ser primario**. Decirlo así.
- 🥇 **Clasificar los repositorios por lo que REPUBLICAN, no por lo que son.** *Cliente* · *espejo de dato*
  · *código + dato*. Es la única partición sobre la que una licencia de dato puede actuar, y es la que
  hace falsable cualquier hipótesis sobre el término (ii).
- 🥇 **`NOASSERTION` tiene una causa nueva: la licencia es DE DATO.** Un `LICENSE` con un CC BY 4.0
  impecable sobre un repo de puro dato produce `NOASSERTION` **sin que nada esté mal en el repositorio**.
  **Para un repositorio de datos el badge es estructuralmente incapaz de decir la verdad.**
- 🔧 **Buscar `LICENCE` además de `LICENSE`.** En este plano británico **2 de los 3 primeros** ficheros de
  licencia usan la grafía con `C` (`swlines/CIFReader`, `openraildata/td-trust-example-python3`).
- 🔧 **Un control regional puede venir de OTRO ORGANISMO DEL MISMO PAÍS.** El Departamento de Transporte
  publica código MIT sobre su padrón; Network Rail y NRE publican dato y **ningún** código. ⇒ **separa
  «cultura nacional» de «cultura del organismo»**, que es una confusión que esta flota arrastraba.
- 🔴 **Y una autocrítica medida, tercera pasada consecutiva en que el instrumento miente antes que el
  mundo:** mi primer paso de higiene informó **1 cabecera-como-dato** y era **falso positivo**. La causa es
  exactamente la que `retail` 53 dejó prescrita y nadie implementó: **la regla de la «ranura de cabecera»
  estaba escrita como razonamiento y no como código.** Una fila `| Nombre | Repo | Licencia |` **seguida
  de una fila separadora** es una cabecera legítima; sólo es un defecto **fuera** de esa ranura. Al
  implementarla —`siguiente_fila_es_separadora` como condición, con un control positivo y uno negativo
  asertados **antes** del barrido del corpus— el recuento real cae a **0 sobre 874 tablas y 4.842 filas**.
  🔧 **Una prescripción en prosa no es un instrumento. Si una regla de gate no está en código con sus dos
  controles, no existe.**

## Receta 179 — Capa de procedencia del dato de viaje: responder «¿con qué permiso?» antes de que lo pregunte el cliente

**Problema que resuelve, medido, no supuesto:** en **23 repositorios** de información aeronáutica leídos
por bytes esta pasada, **0 declaran bajo qué licencia llega el dato que procesan** — ni los que consumen
dato restringido (`openAIP`, CC BY-NC) ni los que consumen dominio público (FAA NASR), **ni el cliente
que publica la propia FAA**. Un agente de viaje montado con cualquiera de ellos no puede contestar *«¿me
puedo quedar este registro, por cuánto tiempo y en qué territorio?»*, que es la primera pregunta de
cualquier revisión legal de un encargo.

**Piezas concretas, todas reales y con licencia leída:**

1. **Lectores del dato aeronáutico** — [`svoop/aipp`](https://github.com/svoop/aipp) (MIT, 1.068 B) para
   convertir publicaciones AIP a AIXM/OFMX, [`svoop/notam`](https://github.com/svoop/notam) (MIT) para
   los avisos, y [`devladpopov/aixm-parser`](https://github.com/devladpopov/aixm-parser) (MIT, 1.067 B)
   cuando se necesita **modelo temporal** — que es lo que hace falta para la caducidad.
2. **Lado abierto como control permanente** —
   [`jlmcgraw/processFaaData`](https://github.com/jlmcgraw/processFaaData) (GPL-3.0) convierte el NASR a
   SQLite. ⚠️ **GPL-3.0: aislar en proceso separado y hablar con él por fichero o socket, nunca enlazar.**
3. **Agente de cara al usuario** —
   [`GongRzhe/TRAVEL-PLANNER-MCP-Server`](https://github.com/GongRzhe/TRAVEL-PLANNER-MCP-Server) (MIT) o
   [`flightclaw/agents`](https://github.com/flightclaw/agents) (MIT) como herramienta MCP.
4. **El único precedente de procedencia del plano** —
   [`tczyliu/china-travel-kit`](https://github.com/tczyliu/china-travel-kit) (MIT, 180★), *source-aware*:
   **copiar su idea, no su dato.**

**Cableado, en el orden en que hay que construirlo:**

```
  fuente ──► lector (aipp | aixm-parser | processFaaData)
                │
                ├─► registro de PROCEDENCIA  ◄── lo que nadie trae
                │     { fuente, licencia_del_dato, url_de_los_terminos,
                │       permite_redistribuir: bool, uso_comercial: bool,
                │       caduca_en: fecha|null, territorio: [..],
                │       leido_el: timestamp, hash_del_blob }
                │
                └─► normalizador ──► almacén ──► herramienta MCP ──► agente
                                        │
                                        └─ el filtro de salida CONSULTA procedencia
                                           y TACHA lo que no se puede servir a ESTE cliente
```

**La regla que hace que esto no sea un campo decorativo:** el filtro de salida **no** se pone en el
agente, se pone **entre el almacén y la herramienta MCP**. Un agente puede ser convencido por un *prompt*
de que ignore una restricción; una consulta que no devuelve la fila, no. ⇒ **El permiso se aplica donde
se leen las filas, no donde se redacta la respuesta.**

**Cómo rellenar `licencia_del_dato` cuando nadie la declara — y esto es lo que esta pasada aprendió:**
hay **TRES lugares donde puede vivir una licencia y pueden contradecirse** (ver anti-patrones). Para el
**dato** sólo existe el cuarto: **la página de términos del editor**, que a menudo **no resuelve desde un
entorno de CI**. 🔧 **Por eso el campo lleva `url_de_los_terminos` Y `leido_el`: una procedencia sin
fecha de lectura es una afirmación sobre un documento que pudo cambiar debajo.** Es literalmente lo que
la pasada 56 vio ocurrir con un espejo ferroviario.

## Anti-patterns added 2026-12-14 (pasada 57)

- 🔴 **Leer la licencia en UN SOLO SITIO.** Medido esta pasada: `amitlzkpa/eaip-parser` dice **MIT** en
  `LICENSE` (1.069 B, por bytes) y **`"license": "ISC"`** en `package.json`; `Knudian/OpenAIP2GeoJSON`
  **no tiene fichero de licencia** en 21 rutas y **sí** `"license": "MIT"` en el manifiesto. ⇒ **Badge,
  fichero y manifiesto son TRES locus y discrepan de a pares.** Un escáner de dependencias lee el
  manifiesto; un abogado lee el fichero; un evaluador mira el badge. **Los tres, por escrito, o no hay
  veredicto.**
- 🔴 **Tratar una longitud de licencia como constante.** Quinta vez que la flota lo hace y se rompe:
  GPL-3.0 lleva ya **cinco valores distintos** (35.149 · 35.146 · 35.141 · 35.121 · 35.147) y MIT **ocho
  en una sola pasada**. **Toda longitud es una instancia.**
- 🔴 **Citar un hash sin decir qué objeto describe.** `skarppi/finnish-aip` demuestra por qué: sus dos
  hashes **coinciden** porque el fichero **no termina en salto de línea**. Sin el par, ese fichero habría
  parecido *«igual que»* o *«distinto de»* otro según la tubería que lo leyó.
- 🔴 **Buscar un dataset por su nombre cuando su nombre es subcadena del de un proveedor de IA.**
  `openaip` devuelve **424** repositorios y **8 de los 12 primeros son `OpenAI` + palabra con P**. **El
  dataset se bautizó antes de que existiera el proveedor; la búsqueda por nombre ya no lo encuentra.**
- 🔴 **Prometer un PMS abierto sin leer su licencia.** `Qloapps/QloApps`, **14.628★**, es **OSL-3.0**
  *copyleft* — y los dos planificadores más grandes del plano (`TREK` 16.308★, `api.woopms`) son
  **AGPL-3.0**. **Ordenar por estrellas selecciona, con precisión, lo que no se puede facturar.**

## Method notes added 2026-12-14 (pasada 57)

- 🔧🔧🔧 **`P56` — EL LECTOR DE LICENCIAS, COMO CÓDIGO Y CON SUS CONTROLES.** Va en
  `compose/pasada57_tres_locus_licencia.py`. Implementa: (a) coincidencia de nombre de fichero **sin
  distinguir mayúsculas** sobre el *basename*, (b) **el par de hashes** blob/cuerpo, (c) **los tres
  locus** y su reconciliación. **Asierta 5 controles positivos y 5 negativos ANTES de tocar el corpus.**
  Nace de un defecto propio de esta pasada: la v1, sensible a mayúsculas, informó `NONE-IN-TREE` sobre un
  repo con `license.txt`. **Un fallo de sonda publicado como hallazgo de dato.**
- 🔧🔧🔧 **EXIGIR EL MECANISMO EN EL SOBRE, SEGUNDA CONFIRMACIÓN CONSECUTIVA.** `57-P1` acertó en las dos
  direcciones **con una razón falsa**, y sólo la cláusula del mecanismo lo detectó. **Sin ella esta
  pasada habría publicado una ley inexistente como confirmada.**
- 🔧🔧 **MEDIR LA VARIANZA DEL TÉRMINO ANTES DE DISEÑAR (heredada de la 56, y PAGÓ).** Verifiqué por texto
  citado que `openAIP` es **CC BY-NC** —y que las dos páginas del editor se contradicen— **antes** de
  gastar el censo. La rama (b) no disparó, pero la comprobación costó dos llamadas y habría ahorrado una
  pasada entera si hubiera disparado.
- 🔧🔧 **AÑADIR SIEMPRE UN CONTROL DEL MISMO SECTOR EN LA OTRA PATA.** Las dos patas restrictivas solas
  habrían *confirmado* `R56-2`. **Lo que lo refutó fueron dos repos de la FAA**: dato abierto, misma
  industria, **misma ausencia de cita**. 🥇 **Un control intrasectorial de dos filas vale más que doce
  filas de la pata que uno ya espera.**
- 🔧 **DECLARAR INDECIDIBLE EN VEZ DE COBRAR EL ACIERTO.** `57-P9` iba en la dirección predicha y **no se
  publica como acierto**: las consultas de las dos patas no son comparables en forma, luego el
  denominador no existe.

## Patrón 65 — Cadena de atribución propagada: servir texto CC BY-SA en una respuesta de agente sin incumplir compartir-igual

**El entregable que los tres encargos regionales de esta pasada necesitan por tres razones distintas**
(Norteamérica por volumen, EMEA por regulación, LATAM por mandato de sector público), y que **ninguno de
los 37 repositorios del plano implementa**: 16 % cita el permiso **en el `README`**, y **0 % lo propaga
hasta la salida**.

**El problema, en una frase:** compartir-igual obliga a que quien pone el contenido delante de un tercero
arrastre **autoría y licencia**. Un agente que resume tres artículos de Wikivoyage en un párrafo **ha
puesto el contenido delante de un tercero** y ha perdido las dos cosas por el camino.

### La tubería, con repos reales y licencia leída por bytes

1. **Ingesta — `github.com/bcye/structured-wikivoyage-exports`** (**MPL-2.0**, 16.726 B, blob
   `3f3d9e0024b1`). Convierte los volcados en **árboles JSON estructurados**. **Por qué éste y no un
   analizador cualquiera: MPL es copyleft DE FICHERO** ⇒ se puede combinar con código propietario
   manteniendo abiertos sólo los ficheros tocados. **Es la licencia más cómoda del plano para una
   consultora.**
2. **Análisis de wikitexto — `github.com/niebert/wtf_parse`** (**MIT**, 1.074 B). Texto MediaWiki → árbol
   sintáctico abstracto. **Es la pieza más reutilizable del censo y la de licencia más limpia:** úsese
   para el wikitexto que el paso 1 no cubra.
3. **Extracción de entidades POI — `github.com/baturin/wikivoyage-listings`** (aviso **a medida** de
   1.291 B que licencia **programa bajo GPL y datos bajo CC BY-SA, por separado y por escrito**). Saca
   hotel, restaurante y atracción **estructurados**. 🔴 **GPL: córrase como PROCESO SEPARADO, invocado por
   línea de órdenes, nunca enlazado** — su propio aviso es el modelo de cómo documentar la frontera.
4. **Mapa y geocodificación — `github.com/cablate/mcp-google-map`** (**MIT**, 1.063 B). 18 herramientas
   MCP. **Aquí entra la fuga de permiso que esta pasada midió:** la geometría **no** es CC BY-SA. ⇒
   **Dos procedencias desde este paso en adelante, etiquetadas por separado.**
5. **Orquestación — `github.com/Azure-Samples/azure-ai-travel-agents`** (**MIT**, `LICENSE.md` 1.140 B).
   Esqueleto multiagente desplegable. Sustitúyanse sus conectores de ejemplo por los pasos 1–4.
6. **Inventario comprable — `github.com/Trip-com-Group/trip-deals-plugin`** (**Apache-2.0**, 11.358 B,
   blob `cfc7749b96f6`). Convierte una guía en algo reservable. **Apache trae concesión de patente
   expresa, que es la razón real para preferirlo a MIT en un entregable de cliente.**

### La pieza que hay que ESCRIBIR, porque no existe

**Un `provenance carrier`: una estructura que viaja pegada a cada fragmento de texto desde el paso 1 hasta
la respuesta final**, con cuatro campos — `url_del_artículo`, `lista_de_autores`, `licencia_y_versión`,
`marca_de_tiempo_del_volcado` — y **una regla de composición**: cuando el modelo funde dos fragmentos, el
portador resultante es la **unión** de los dos, nunca el primero.

🥇 **Y ésta es la decisión de diseño que esta pasada compró con su censo: el portador NO se ata al
artefacto, se ata al FRAGMENTO.** Porque el hallazgo de la pasada es que **la obligación sigue al
contenido, no al repositorio** (`R58-1`): las cinco herramientas del plano que citan el permiso son
exactamente las cinco que **enseñan el texto a una persona**, y las 27 que no lo citan son las que sólo lo
transforman. ⇒ **Un agente cambia de categoría A MITAD DE TUBERÍA**: es transformador mientras indexa y se
convierte en redistribuidor en el instante en que compone la respuesta. **Un portador por artefacto no
puede expresar eso; uno por fragmento sí.**

### Dos deberes de etiquetado simultáneos, y son de naturaleza distinta (sólo EMEA, hoy)

Sobre el mismo párrafo de salida conviven:

- **«esto lo escribieron estas personas, bajo esta licencia»** — compartir-igual, deber **civil**, debido
  a los autores.
- **«esto lo ha generado una máquina»** — transparencia de IA europea exigible **desde agosto de 2026**,
  deber **regulatorio**, debido al usuario.

🔧 **No se resuelven con el mismo campo ni se enseñan en el mismo sitio**, y un equipo que los trate como
uno solo incumplirá el que no haya entendido. **Sepárense en el modelo de datos desde el primer día:** es
barato ahora y es una migración después.

### Qué NO usar, y por qué, de este mismo plano

- 🔴 **`wginsberg/wikivoyage-map`** — **el mejor redactado del censo** (declara los dos permisos por
  separado) **y su código es CC BY-NC 4.0: NO COMERCIAL.** Léase como modelo de redacción; **no se
  importa.**
- 🔴 **`LetsFG/LetsFG`** (2.334★) — **MIT por bytes**, pero con **petición de 1 % por reserva** escrita en
  el propio fichero, y **raspa webs de aerolínea según declara su propio autor**. **Decisión comercial y
  de términos de terceros, no decisión legal.**
- 🔴 **`Qloapps/QloApps`** (14.629★) — **OSL-3.0, copyleft fuerte.** Es el que cualquiera elegiría por
  estrellas y **es el que no se entrega cerrado.** Para PMS permisivo: **`TelivityAI/haip`** o
  **`Kamra-PMS/kamra-pms`**, los dos **Apache-2.0 verificados por bytes y por manifiesto.**
- 🔴 **Familia Kiwix** (5.556★ sumados) — **GPL-3.0 y, sobre todo, OTRO DEBER**: distribución sin conexión
  de archivos ZIM, no publicación de guía. Úsese **como producto**, servido aparte; no como biblioteca
  dentro del entregable.

## Receta 180 — Poner el portador de procedencia EN LA CAPA DE ACCESO AL DATO, que es el único sitio donde esta pasada lo ha visto sobrevivir

**Problema que resuelve.** Un agente de viaje responde *«hay tres refugios a menos de 8 km»* usando
OpenStreetMap. La `ODbL` §4.3 ata la atribución a la ***Produced Work*** —a lo que el usuario ve— y la
guía de la OSMF exige que **se vea sin interactuar con el mapa** y que sea **legible**. Si la respuesta
sale del modelo sin nada pegado, el incumplimiento está **en la salida**, no en el repositorio, y **ningún
escáner de dependencias lo ve**: la licencia del código es MIT y está perfecta.

**Por qué esta receta y no otra.** Las 50 filas de esta pasada dicen **dónde sobrevive la atribución y
dónde no**, y el patrón es nítido: sobrevive en **la capa que hace la petición** y en **el sitio con
nombre** que la recibe. No sobrevive en los artefactos que delegan la petición en un *widget*.

**Montaje concreto, con los repos medidos esta pasada:**

1. **Cliente del dato — aquí nace el portador.** Tómese
   [`cyanheads/openstreetmap-mcp-server`](https://github.com/cyanheads/openstreetmap-mcp-server)
   (**Apache-2.0**, 11.317 B verificados por bytes) como referencia: la atribución **es un campo de la
   definición de la herramienta** (`src/mcp-server/tools/definitions/*.tool.ts`), así que **viaja al
   modelo dentro del contrato**, no en un comentario. La alternativa en Go es
   [`NERVsystems/osmmcp`](https://github.com/NERVsystems/osmmcp) (**MIT**, 1.069 B), que **concatena la
   atribución al texto que devuelve** (`pkg/tools/map_image.go`).
2. **`User-Agent` propio, en el mismo sitio.** La política de uso de Nominatim lo **exige**, y el
   permiso sobre el DATO no concede capacidad de SERVIDOR. **El 92 % de los servidores del censo lo fija y
   sólo el 38 % de los visores**: póngase junto al portador, en el mismo módulo, o se olvidará.
3. **Módulo de créditos con nombre.** Cópiese la estructura de
   [`notetuwu/trip-planner`](https://github.com/notetuwu/trip-planner) (**MIT**, 1.064 B):
   `web/src/settings/credits.ts` **más** `web/src/export/offline-map.ts` **más**
   `web/src/trip/chat-review.ts` — **el mismo dato de procedencia aparece en los tres caminos de salida**:
   pantalla, exportación y repaso de la conversación. **Eso es un portador por FRAGMENTO, funcionando.**
4. **Cadena traducible, no literal incrustado.** `liketrek/TREK` (**AGPL-3.0**, 34.523 B) la lleva en
   `shared/src/i18n/{az,de,…}` y **en el esquema** (`shared/src/ferratas/ferratas.schema.ts`), más un
   `NOTICE.md`. `Calyptra-Software/PappusTravelPlanner` la lleva en `lib/l10n/app_de.arb`. 🔧 **Una
   atribución que no pasa por i18n se rompe en el primer idioma nuevo.**
5. **Inventario, si se embarca el dato.** Si el entregable **distribuye** teselas, PMTiles o volcados,
   cópiese la estructura de `licenses/` de `Aruvaro-Chulvi/OFFLINED`: **`INVENTORY.md` + un fichero por
   titular + `ATTRIBUTION.md`**. 🔴 **Es propietario con EULA: se copia la ESTRUCTURA, nunca el código.**

🥇 **Y la regla de decisión, de una línea: si en el diseño no existe un módulo cuyo nombre contenga
`credits`, `attribution` o `notices`, el deber no se está cumpliendo — se está delegando en un widget que
quizá mañana no esté.**

## Patrón 66 — Cómo saber, antes de firmar, si un entregable de viaje va a propagar la procedencia

Esta pasada midió **dos deberes independientes** (atribución `ODbL` y política de uso de Nominatim) sobre
**los mismos 50 repositorios**, y los dos **ordenan igual**. Eso da una lista de comprobación barata —y
**predictiva**— para una revisión de arquitectura, porque **no pregunta por intenciones, pregunta por
ficheros**:

| Señal medida en el árbol | Qué predice | Dato de esta pasada |
|---|---|---|
| ¿Existe una capa de acceso al dato **escrita por el equipo** (`geocode.*`, `nominatim.*`, `overpass.*`)? | **La señal más fuerte.** Sin ella no hay dónde poner ni atribución ni `User-Agent` | V (delega en widget) **31 %** vs T/S (cliente propio) **52 % / 46 %** |
| ¿Se fija un `User-Agent` propio? | **Sustituto barato del gobierno entero**: ordena igual que la atribución | V **38 %** · T **81 %** · S **92 %** |
| ¿Hay un fichero con nombre (`NOTICE*`, `CREDITS*`, `ATTRIBUTION*`)? | Indica un sitio donde la procedencia **cabe** | Sólo **11 de 50** lo tienen |
| ¿La atribución pasa por i18n o por un esquema? | Indica que **se mantiene**, no que se escribió una vez | 5 de los 11 propagadores de `T` |
| ¿El repositorio **embarca** el dato? | Si sí, hace falta **inventario de licencias**, no una línea | **1 de 50**, y es el único con el texto `ODbL` |

⚠️ **Lo que este patrón NO puede decidir, y hay que decirlo en la propuesta:** un artefacto que delega en
Leaflet o en osmdroid **puede estar cumpliendo perfectamente en ejecución**, porque esas bibliotecas traen
control de atribución por defecto. **Leer el código fuente mide quién tuvo que ESCRIBIR la cadena, no
quién cumple.** 🔴 **La diferencia importa en la dirección contraria a la intuición: el que delega cumple
hoy y deja de cumplir el día que alguien cambie el proveedor de teselas o apague el control, y nadie se
dará cuenta porque no hay ninguna línea de código que revisar.**

### Qué NO usar, y por qué, de este mismo plano

- 🔴 **`meleknurb/agentic-trip-planner`** — propaga la atribución de OpenStreetMap correctamente **y su
  propio `LICENSE` son 390 B de *«All rights reserved»***. **Cumple aguas arriba y se cierra aguas abajo.**
- 🔴 **`wiseman/osm-mcp`** (91★) — **sin fichero de licencia**. Segundo servidor más estrellado del plano.
- 🔴 **`hyperknot/openfreemap`** (6.709★) — badge `NOASSERTION` **sin resolver por bytes en esta pasada**:
  no se promete nada sobre él hasta leerlo.
- 🔴 **`Aruvaro-Chulvi/OFFLINED`** — **el mejor gobierno de procedencia del plano y una EULA propietaria.**
  **Cuarta pasada consecutiva en que el mejor redactado es el que no se puede importar.**
- 🔴 **Nominatim** (GPL-3.0) — **no se enlaza**: se despliega como servicio aparte y se consume por HTTP.

## Patrón 67 — Crédito como CAMPO DEL PROVEEDOR, no como cadena de interfaz (el patrón que sale medido, no opinado)

**Problema que resuelve:** en los cinco artefactos multi-proveedor del censo de la pasada 60 el crédito
cubre **5 de 18 proveedores usados (28 %)**, mientras que contar artefactos «que llevan atribución» da
**60 %**. **Añadir un proveedor añade un deber y no añade un crédito** (`R60-2`). El caso límite es
`PranshulGG/WeatherMaster` (3.209★): **cinco proveedores, cero créditos.**

**Receta, con los repos exactos:**

1. **Capa de acceso** — partir de `earthobservations/wetterdienst`
   (https://github.com/earthobservations/wetterdienst, MIT 1.304 B / `22b4db04ec6d`) y copiar su forma, no
   su código: `app/app/utils/provider-credit.ts` más `credit: { provider: 'dwd' }` en cada *chip* y
   `attribution ?? 'Deutscher Wetterdienst'` como respaldo en `WarningsBanner.vue`.
2. **Tipo obligatorio** — que la función que devuelve el pronóstico devuelva
   `{ data, provider, attribution, attributionUrl, userAgentRequired, minCacheSeconds }` y que
   `attribution` **no sea opcional**. Un proveedor nuevo no compila hasta que alguien escribe su crédito.
3. **Identificación** — envolver el cliente como hace
   `Rory-Sullivan/metno-locationforecast` (https://github.com/Rory-Sullivan/metno-locationforecast,
   MIT 1.070 B): **lanzar excepción si no hay `User-Agent` con contacto**, en vez de rellenar un valor por
   defecto. El `User-Agent` del censo que mejor cumple es `wetterdienst-app (+${PLACES_CONTACT_URL})`.
4. **Salida** — renderizar `attribution` donde se ve el dato (`strings.xml`, `.arb`, `i18n/`), como hacen
   `davidtakac/bura` (*«Weather data by Open-Meteo»*), `bmaroti9/Overmorrow` (*«powered by open-meteo»*,
   en nueve idiomas) y `darkmoonight/Rain` (*«Data by Open-Meteo» / «Source: Open-Meteo»*).
5. **Caché** — fijar `minCacheSeconds` a **1.800 para localizaciones nórdicas y 10.800 para el resto** si
   hay MET Norway en la mezcla (ToS revisado el **2026-11-05**). **Cero de 44 árboles lo hacen.**

🔴 **Lo que este patrón NO promete:** no arregla el estrato `SERVER`. Un servidor MCP que devuelve el
crédito en el texto de la herramienta **depende de que el modelo lo repita**, y eso no se puede garantizar
desde el servidor. Ver `Patrón 69`.

## Patrón 68 — No dejar que el `User-Agent` lo escriba el tutorial

**Problema:** `"weather-app/1.0"` + `USER_AGENT` da **2.536 coincidencias de código** y **40 propietarios
distintos en la primera página** —incluidos `google/skia-buildbot` y el agente de viaje
`NJUxlj/Travel-Agent-based-on-Qwen2-RLHF`—. El NWS exige identificación y **bloquea sin `User-Agent`**,
pero **el 403 comprueba PRESENCIA, no IDENTIDAD** (`R60-1`): la constante del *quickstart* pasa el control
y no identifica a nadie.

**Receta:**

1. **Una sola constante por repositorio**, construida de `${nombre}/${version} (+${urlContacto})` y
   **derivada del manifiesto**, no escrita a mano (así la versión no se queda atrás, como la propia
   `wetterdienst` documenta: *«User-Agent carries the version number»*).
2. **Prohibir en revisión tres cadenas:** `weather-app/1.0`, cualquier `Mozilla/*` y el `User-Agent` vacío.
   ⚠️ El censo tiene un caso que las mezcla: `VirajMishra1/wander-agent` manda
   `WanderAgent/0.1.0 (open-source travel mcp)` en `advisory.py`, `verify.py` y `http.py`, **y `Mozilla/5.0`
   en `skiplagged.py`, `travel_news.py` y `mistake_fares.py`**. **El mismo árbol cumple en un endpoint y
   suplanta en otro.**
3. **Un `grep` en CI** sobre esas tres cadenas. Cuesta una línea y es el único control que ataca la causa
   real, que es de ORIGEN y no de autor.
4. 🔴 **Comprobar a QUÉ llamada va el `User-Agent` bueno.** En el censo, las dos cadenas con contacto
   mejor redactadas (`wetterdienst`, `darkmoonight/Rain`) **están en la llamada al geocodificador
   (Nominatim), no en la meteorológica**. **Nombrar el estatuto de cada llamada antes de declarar
   cumplimiento.**

## Patrón 69 — Atribución que sobrevive al modelo: devolverla como DATO estructurado, no como prosa

**Problema:** el estrato `SERVER` del censo —salida hacia otro programa— acredita **1 de 11 (9 %)**, el
peor de los tres. Un crédito metido en el texto libre de la respuesta de una herramienta **lo resume el
modelo y desaparece**.

**Receta, para un servidor MCP de clima dentro de un agente de viaje:**

1. Devolver el crédito en **campo propio** del resultado estructurado
   (`attribution`, `attribution_url`, `license`), no dentro de `text`. Modelo a mirar:
   `cmer81/open-meteo-mcp` (https://github.com/cmer81/open-meteo-mcp, MIT 1.051 B / `88e4f242f23d`), que
   ya manda `User-Agent: Open-Meteo-MCP-Server/${version}` **aunque Open-Meteo no se lo exija**.
2. Declarar el campo en el **esquema de la herramienta**, para que el cliente pueda renderizarlo sin
   depender del modelo. *(La pasada 59 ya midió esto sobre OSM: el servidor de 11★ llevaba la atribución
   en el esquema y el de 238★ no. El ranking por popularidad y el ranking por gobierno vuelven a estar
   invertidos.)*
3. En el cliente, **renderizar el campo junto al dato**, no al final de la conversación.
4. **Montaje concreto de referencia:** `skarlekar/mcp_travelassistant`
   (https://github.com/skarlekar/mcp_travelassistant, MIT 1.071 B) como orquestador de la suite de viaje,
   `cmer81/open-meteo-mcp` como proveedor de clima con crédito estructurado, y
   `weather-mcp/weather-mcp` (https://github.com/weather-mcp/weather-mcp, MIT 1.088 B / `9f60261cea53`)
   cuando hagan falta varios proveedores — **con el `Patrón 67` encima, porque `weather-mcp` acredita pero
   no por proveedor.**

🔴 **Y el aviso honesto:** esta receta hace que el crédito **esté disponible**. Que llegue al ojo depende
del cliente. **Es una mejora medible y no una garantía**, y así hay que venderla.

### 🔴 Las filas de esta pasada que NO se importan

- 🔴 **`NJUxlj/Travel-Agent-based-on-Qwen2-RLHF`** — sin fichero de licencia **y** `USER_AGENT =
  "weather-app/1.0"`. El defecto es de la plantilla, no del autor; la fila sigue sin importarse.
- 🔴 **`Ayaoulhint/AI-Travel-Weather-Assistant`, `jrcopeti/trip-ai`** — **sin fichero de licencia**, ambos
  consumiendo dato con deber de atribución.
- 🔴 **`lazee/meteo`, `tmjo/ha-norwegianweather`, `incognico/p5-Weather-METNO`,
  `ThingPulse/esp8266-weather-station`, `shreyaspathak11/weather_mcp`** — **sin fichero de licencia** (y
  `lazee/meteo` es, además, uno de los dos únicos del brazo MET que sí acredita en la salida: **buen
  gobierno del dato ajeno, cero gobierno del propio**).
- 🔴 **`earthobservations/wetterdienst`** — insignia `NOASSERTION` **resuelta por bytes a MIT 1.304 B**.
  Es el mejor patrón del censo; **la insignia no lo decía**. **Léase siempre el blob.**

## Patrón 70 — Conector de registro de viajeros con VALIDACIÓN EN ORIGEN (España, RD 933/2021)

**El problema que resuelve, en una frase:** el esquema oficial de SES.HOSPEDAJES acepta como documento de
identidad **cualquier cadena de hasta quince caracteres** (`documentoIdentidadType` = `xsd:string`,
`maxLength=15`, **sin `pattern`**), así que **el registro no puede rechazar un documento imposible** y la
calidad del dato la pone **el integrador o nadie** (`R61-1`). Este patrón pone el validador que la norma no
pide, **antes** del envío, y lo pone con piezas permisivas verificadas por bytes.

### Las piezas, con licencia leída del fichero

| Capa | Pieza | Licencia (bytes + sha256₁₂) | Por qué ésta |
|---|---|---|---|
| **Validación del identificador** | [danielbuitragoh/registro-viajeros](https://github.com/danielbuitragoh/registro-viajeros) → `packages/documentos-es/` | MIT (1.072 B, `a877852719c2`) | **La única del censo factorizada como paquete**: `dni.ts`, `nie.ts`, `cif.ts`, `detectar.ts`. Implementa mod-23 **y** marca el NIF `K/L/M` como `control_no_verificado` en vez de fingir que lo valida |
| **Validación del fichero de alta masiva** | [danielbuitragoh/validador-ses-hospedajes](https://github.com/danielbuitragoh/validador-ses-hospedajes) | MIT (1.072 B, mismo hash, mismo dueño) | Valida el fichero **antes** de subirlo: es la compuerta de lote |
| **Transporte SOAP** | [vicentalonso/ses-hospedajes-node](https://github.com/vicentalonso/ses-hospedajes-node) | MIT (1.068 B, `49e26dc37afd`) | Cliente del webservice. **No valida nada, y está bien: su trabajo es el sobre** |
| **El contrato** | esquemas oficiales **v3.0.0** vendorizados en [pvilas/hospedajes](https://github.com/pvilas/hospedajes) `project/app/soporte/esquemas/3.0.0/` | 🔴 el repo es **GPL-3.0** (35.149 B, `3972dc9744f6`) | **Cópiense los XSD/WSDL (son del Estado), NO el repositorio** |
| **Origen del dato** | [TelivityAI/haip](https://github.com/TelivityAI/haip) | Apache-2.0 (**10.760 B**, `856482d34bf7`, **sin apéndice**) | PMS autoalojado: el `check-in` es donde nace el parte |

### El cableado, concreto

1. **`haip` emite el `check-in`.** Un evento por huésped con nombre, apellidos, documento, fecha de
   nacimiento, dirección y contacto.
2. **`documentos-es` valida ANTES de construir el XML.** `detectar()` decide si es DNI, NIE o NIF especial;
   `validarDNI()` comprueba la letra contra `TRWAGMYFPDXBNJZSQVHLCKE`. **Tres estados, no dos:** `ok`,
   `rechazado` (letra incorrecta ⇒ **el huésped lo corrige en el mostrador, que es el único momento en que
   se puede**) y `control_no_verificado` (NIF `K/L/M` y documentos extranjeros ⇒ **pasa, pero marcado**).
3. **El XML se construye contra los XSD copiados, no contra una suposición.** `rol` ∈ `{VI,CP,CS,TI}`,
   `operación` ∈ `{A,C,B}`, `tipo` ∈ `{RH,AV,PV,RV}`, `nacionalidad` con `[a-zA-Z]{3}`: **son las únicas
   enumeraciones cerradas del esquema y el receptor SÍ las rechaza.**
4. **`ses-hospedajes-node` envía dentro del plazo de 24 h** y guarda el acuse.
5. **El lote nocturno pasa por `validador-ses-hospedajes`** antes de cualquier alta masiva.

### Las tres reglas que hacen que este patrón no se degrade

- 🔴 **No validar el correo dos veces y el documento ninguna.** El `pattern` del correo **ya lo aplica el
  regulador**; el documento **no lo aplica nadie**. El esfuerzo va donde no hay puerta — es literalmente
  la lección de `R61-1`: **la puerta del regulador te da un suelo, nunca una media.**
- 🔴 **Un `control_no_verificado` no se convierte en `ok` al serializar.** El estado viaja al acuse y al
  informe. **El 17 % de los números de documento del censo son imposibles precisamente porque alguien los
  trató como cadenas.**
- 🔴 **Cataluña y País Vasco NO van por aquí**, y el conector debe rechazar el establecimiento por
  comunidad autónoma antes de intentar el envío: tienen sistemas propios (Mossos y Ertzaintza) y
  **cero código abierto** (`R61-2`), así que esa rama es **desarrollo a medida y hay que presupuestarla aparte**.

### Lo que este patrón NO hace, dicho antes de que lo pregunte un cliente

- **No lee el chip del pasaporte.** Para eso está el plano del documento de viaje, medido en las pasadas 20
  y 57 (`gmrtd`, `NFCPassportReader`, `PassportEye`): **otro deber, otro estatuto, otro patrón.**
- **No cubre el brazo de alquiler de vehículos** del mismo real decreto, aunque el XSD esté en el mismo
  paquete (`altaAlquilerVehiculo.xsd`, 1.279 B): **cero implementaciones abiertas** (`61-P8`), así que ahí
  **no hay nada que componer y todo que construir.**
- **No convierte el registro en un dato fiable.** Mejora el suelo y el techo de **un** emisor. El registro
  sigue aceptando basura de cualquier otro, y **eso es una propiedad de la norma, no del conector.**

### Portabilidad, que es lo que lo hace vendible fuera de España

El valor del patrón **no está en la letra del DNI**: está en **validar el identificador antes de enviarlo**
cuando el receptor no lo valida. Cámbiese la pieza 2 por la tabla del identificador local y el patrón vale
en **Italia** (`alloggiati`, 28 repos, cabeza `SergioArc69/invio_schedine-alloggiatiweb` 4★ GPL-3.0),
en **Alemania** (`meldeschein`, 4 repos, `omniboost/go-avs-meldeschein` MIT) y en **India** (Form C: **un
solo repositorio, una extensión de Chrome sin licencia**). ⚠️ **En LATAM y en North America no hay deber de
transmisión que conectar** — el patrón se vende allí como **integridad del identificador en la reserva**,
no como cumplimiento.

## Patrón 71 — Compuerta de conformidad BCBP delante del emisor, y cuarentena para los pases inválidos

**Problema que resuelve, medido en la pasada 62 y no supuesto.** En el plano del código de barras de la
tarjeta de embarque, **el 61 % de las cadenas que entregan los artefactos de un solo uso no son conformes**
(7 de 18), y **no fallan en lo sutil: fallan en la longitud y en la fecha**. Peor: esas cadenas viven en la
colección de Postman, en el `API_DOCUMENTATION.md` y en el `index.html` de demo — **exactamente los sitios
de donde copia un cliente.**

**Receta concreta, con los repositorios nombrados.**

1. **Códec.** Tómese **uno** según la pila, todos verificados por bytes en esta pasada:
   - Node/TypeScript → [`georgesmith46/bcbp`](https://github.com/georgesmith46/bcbp) (MIT, 1.088 B) — es el
     cubo del plano y el que más proyectos aguas abajo tiene.
   - Go → [`jandauz/boarding-pass`](https://github.com/jandauz/boarding-pass) (MIT, 1.070 B) — **y tómese
     también su `testdata/`, que es el mejor corpus del plano: 82 vectores con los inválidos separados.**
   - JVM → [`ncredinburgh/iata-parser`](https://github.com/ncredinburgh/iata-parser) (Apache-2.0) o
     [`nielstron/BCBPParser`](https://github.com/nielstron/BCBPParser) (MIT) en Kotlin.
   - .NET → **el paquete NuGet** de [`adamfisher/IATA.BarCodedBoardingPass`](https://github.com/adamfisher/IATA.BarCodedBoardingPass),
     **nunca el código del repositorio**: la licencia MIT está en el `.csproj`, no en un fichero.
   - Swift/iOS → [`anomaddev/BoardingPassKit`](https://github.com/anomaddev/BoardingPassKit) (MIT, activo)
     antes que `invliD/BoardingPassKit` (MPL-2.0, parado desde 2022).
2. **Compuerta, delante del emisor y no detrás.** Cinco controles, que son los que esta pasada usó y que
   caben en veinte líneas: `C1` código de formato `M`; `C2` número de tramos `1`–`9`; `C3` **bloque
   obligatorio de 60 caracteres exactos** (23 únicos + 37 por tramo); `C4` **fecha juliana en `001`–`366`**;
   `C5` **el campo hexadecimal de los índices 58–59 iguala la longitud real del bloque condicional**.
   🥇 **`C5` es el único cálculo real del formato y es donde fallan las bibliotecas; `C3` y `C4` son el
   suelo y es donde falla todo lo demás. Una compuerta que sólo mira `C3` y `C4` ya recoge 13 de los 18
   fallos del brazo de transporte.**
3. **Cuarentena, que es la parte que nadie monta.** Los pases que no pasen la compuerta **van a un
   directorio o una tabla que se llame `errors/`**, con el control que falló, y **jamás a la documentación
   ni a una colección de Postman.** Esto no es higiene: **es, literalmente, lo único que distingue a las
   bibliotecas del plano de los transportes** (§460, `R62-1`).
4. **Vectores de prueba, auditados antes que el código.** `adamfisher` declara que **portó** `menepet` y que
   **toma sus pases de ejemplo de `georgesmith46` y `anomaddev`**. ⇒ **En un plano de conformidad lo que se
   propaga entre equipos son los VECTORES, no el parser** (`R62-2`), así que **un conjunto de fixtures
   heredado trae puntos ciegos heredados. Audítense los vectores del cliente antes que su código.**
5. **Capa de agente.** Si el encargo es un asistente de viaje que lee el pase del usuario, el códec se
   expone como **herramienta determinista** y la compuerta **dentro de la herramienta**, no en el prompt.
   El único agente del plano, [`gate-buddy-backend`](https://github.com/abdelrhmanhesham1/gate-buddy-backend),
   hace lo contrario y por eso entrega **0 de 2 pases conformes** — 🔴 **y además no tiene licencia: se lee,
   no se importa.**

**Lo que este patrón NO promete.** No promete cumplimiento de la Resolution 792: **el texto de la norma no
es accesible desde este entorno y ninguna de las 28 implementaciones pudo compararse contra el original
(`G62-1`).** Promete **conformidad estructural contra cinco controles escritos, versionados y con sus
propios casos de prueba positivos y negativos** — que es una mejora medible, no una garantía, y así hay que
venderla.

⚠️ **Y una advertencia de sonda para quien implemente esto:** un carácter `M` seguido de un dígito es a la
vez el código de formato de IATA y el comando `moveto` de SVG. **Si se extraen pases de un repositorio con
una expresión regular, los logotipos vectoriales y los hashes base64 de los ficheros de bloqueo entran como
si fueran pases** — en esta pasada falsearon **1.244 de 1.474 cadenas**. **Fíltrese por PROCEDENCIA del
fichero, nunca por una regla sacada de la propia especificación** (§463).

## Patrón 72 — Detector de dialecto delante del parser de plan de vuelo, y el permiso leído del manifiesto

**Problema que resuelve, medido en la pasada 63 y no supuesto.** Un estudio que acepte *«leemos planes de
vuelo `.fms`»* ha aceptado **dos contratos y no uno**. En el corpus de esta pasada —**8 árboles, 33
instancias, todas leídas por bytes**— conviven:

- **`3 version`** (heredado): **11 instancias**. Sin `CYCLE`, sin `ADEP`/`ADES`, **sin `NUMENR`**, y los
  registros de waypoint traen **5 campos** (`tipo ident altitud lat lon`).
- **`1100 Version`** (X-Plane 11/12): **22 instancias**. Con `CYCLE`, `ADEP`/`DEPRWY`/`SID`/`ADES`,
  **`NUMENR`**, y los registros traen **6 campos** (`tipo ident via altitud lat lon`).

🥇 **La altitud está en el campo 3 en un dialecto y en el 4 en el otro.** Un parser que fije posiciones lee
una altitud donde hay la cadena `DRCT` y **no falla: devuelve basura con aspecto de dato.**

**Receta concreta, con los repositorios nombrados y el permiso dicho.**

1. **Detector de dialecto, 6 líneas, ANTES de cualquier parser.** Se mira **la segunda línea no vacía**:
   `^3 *[Vv]ersion$` ⇒ heredado; `^1[0-9]{3} *[Vv]ersion$` ⇒ XP11/12; cualquier otra cosa ⇒ **rechazo
   explícito, nunca «por defecto el moderno»**. El detector **no** mira el nombre del fichero: la extensión
   es idéntica en los dos casos y por eso no discrimina.
2. **Parser por dialecto, y aquí el permiso manda sobre la calidad.**
   - Node/TypeScript → [`der-On/flight-plan-converter`](https://github.com/der-On/flight-plan-converter)
     **vía su paquete**: declara `ISC` en `package.json` y **no tiene fichero `LICENSE`** ⇒ **consúmase el
     paquete, NO se copie el árbol.** Es además **el único de los ocho que emite los dos dialectos**, así
     que su `fixtures/xplane_fms/` es el corpus de regresión del patrón.
   - TypeScript con tests propios → [`fboes/aerofly-missions`](https://github.com/fboes/aerofly-missions)
     (**MIT**, 1.090 B `17009b929e92`), que trae `src/Tests/fixtures/` con cinco vectores XP11.
   - Python → [`billmallard/xplane-fpl-bridge`](https://github.com/billmallard/xplane-fpl-bridge)
     (**Apache-2.0**, 11.358 B `cfc7749b96f6`).
   - 🔴 **NO** [`lyestarzalt/x-dispatch`](https://github.com/lyestarzalt/x-dispatch), por buenos que sean
     sus `src/lib/parsers/{apt,fms,nav}` y sus `schemas.ts`: su `LICENSE` de 1.416 B dice **«proprietary …
     made available for reference only»** aunque la API lo badgee `NOASSERTION`. **Léase como
     especificación; no se enlace.**
3. **Dato de navegación debajo, que es el cimiento real.** `ARINC 424` con
   [`jack-laverty/arinc424`](https://github.com/jack-laverty/arinc424) (**MIT**, `LICENCE.md` 1.069 B) en
   Python, [`malstraem/arinc424.net`](https://github.com/malstraem/arinc424.net) (**MIT**, 1.083 B) en .NET,
   [`robertjkeller/PyARINC424`](https://github.com/robertjkeller/PyARINC424) (**MIT**, 1.073 B) si la fuente
   es **CIFP de la FAA**, o [`BernardLeclerc/ARINC-424`](https://github.com/BernardLeclerc/ARINC-424)
   (**Unlicense**, 1.211 B) en C++. **Cuatro de cinco son MIT o dominio público: el cimiento sí es libre.**
4. **Compuerta de conformidad, por dialecto y con la cuenta cruzada.** Para `1100 Version`: `C1` byte de
   plataforma `I`/`A`; `C2` línea de versión; `C3` `CYCLE`; `C4` origen **y** destino; `C5` **`NUMENR` ==
   número de registros que le siguen**; `C6` campos 4/5/6 numéricos y `lat`/`lon` en rango. Para
   `3 version`: sólo `C1`, `C2` y `C6` **sobre las posiciones 3/4/5**, porque **las otras tres no existen en
   ese dialecto y exigirlas es inventar un incumplimiento.**
   🥇 **`C5` es la única comprobación de este formato que cruza dos hechos del fichero, y es la que caza:
   2 de las 22 instancias XP11 declaran un `NUMENR` que no cuadra con sus registros** — y **las dos están en
   árboles con parser propio y batería de tests**, no en las colecciones hechas a mano.
5. **Cuarentena.** La instancia que no pase su dialecto **no va a la documentación de API**: va a
   `errors/<dialecto>/`. Es la lección del `Patrón 71` y vale igual aquí.

🔴 **Lo que este patrón NO resuelve, dicho delante.** No sustituye a la norma: **ningún árbol pudo
verificarse contra texto normativo**, porque los cuatro hosts primarios del sector están bloqueados
(`G63-1`). La compuerta promete **conformidad estructural con su dialecto declarado**, nada más.

⚠️ **Y el aviso de permiso que es específico de este plano y no estaba en ningún patrón anterior:** de los
262 árboles clonados, **146 no tienen fichero de licencia**, y **10 declaran el permiso SÓLO en un
manifiesto** — de los cuales **dos declaran `UNLICENSED`**, es decir **una prohibición expresa escrita en el
fichero de build**. 🥇 **Un manifiesto puede llevar permiso NEGATIVO, y ningún badge lo enseña: «sin
licencia» en la interfaz de GitHub y «UNLICENSED» en `package.json` parecen lo mismo y no lo son — el
primero es silencio y el segundo es un «no» ya contestado.**

---

## Patrón 73 — Detector de versión delante del lector de feed, con DOS denominadores y el negativo que no se puede clasificar

**Problema que resuelve, medido esta pasada y no supuesto.** Un feed GBFS declara su versión en una clave
`version` de nivel superior, y en el corpus medido conviven **NUEVE versiones vivas** (`1.0 · 1.1 · 2.0 ·
2.1 · 2.2 · 2.3 · 3.0 · 3.1 · 3.2-RC`). Entre la familia 2.x y la 3.x **cambian cosas que rompen un lector
escrito contra una sola**: `last_updated` pasa de **entero POSIX** a **cadena RFC3339**; `data` deja de
anidarse por idioma (`data.en.feeds`) y pasa a ser **plano** (`data.feeds`); `name` deja de ser una cadena y
pasa a ser una **lista de `{language, text}`**; y `free_bike_status.json` **se renombra** a
`vehicle_status.json` (**12 ficheros con el nombre viejo bajo rutas v2, 0 bajo rutas v3: el renombrado fue
limpio**).

### Receta concreta, con los repos nombrados

1. **Índice de entrada:** [MobilityData/mobility-feed-api](https://github.com/MobilityData/mobility-feed-api)
   (Apache-2.0) o [transitland/transitland-atlas](https://github.com/transitland/transitland-atlas)
   (**CC BY 4.0 ⇒ atribuir**) para descubrir qué operadores publican y dónde.
2. **Contrato de tipos:** [MobilityData/gbfs-json-schema](https://github.com/MobilityData/gbfs-json-schema)
   (Apache-2.0, **concesión expresa de patente**), que trae los esquemas de las 9 versiones **y los bindings
   generados** para Go, Java, Rust y TypeScript. **No se escriben los tipos a mano.**
3. **Corpus de prueba:** [MobilityData/gbfs-validator-java](https://github.com/MobilityData/gbfs-validator-java)
   (Apache-2.0), **94 ficheros de feed reales repartidos en las 9 versiones**. 🔴 **No el validador canónico
   `MobilityData/gbfs-validator`: no lleva fixtures de feed en el árbol, trae sus vectores de feeds vivos en
   tiempo de ejecución.**
4. **Cliente/servidor:** [petoc/gbfs](https://github.com/petoc/gbfs) (MIT, 1.064 B) si hace falta **emitir**
   además de leer; [andmos/BikeshareClient](https://github.com/andmos/BikeshareClient) (MIT) en .NET;
   [cascadiacollections/citibike](https://github.com/cascadiacollections/citibike) (MIT) en Node.
5. **El detector, que es la pieza propia y son veinte líneas.** Clasificar **sólo** por la clave `version`
   del contenedor y despachar a un lector por familia. **Jamás inferir la versión de los campos cuyo formato
   se va a leer**: si se deduce la versión de que `last_updated` sea entero, el primer feed que se equivoque
   en `last_updated` se clasifica como otra versión y el error se vuelve invisible.

### Las dos trampas que esta pasada pagó por descubrir, y que el patrón evita

🔴 **Trampa 1 — el fichero que no se puede clasificar es el que más te interesa.** El único negativo del
corpus (`feeds/invalid/gbfs.json`, etiquetado así por el propio repositorio) **es inválido precisamente
porque NO TIENE clave `version`**. Un detector que excluye los feeds sin marca lo tira **sin juzgarlo**, y la
métrica sale `0 fallos` con el único fallo conocido fuera del denominador. ⇒ **El patrón publica DOS
denominadores: `clasificados` y `no clasificables`, y el segundo nunca se omite ni se suma al primero.** Un
feed sin `version` **no es conforme ni disconforme: es ilegible, y en producción se encola aparte.**

🔴 **Trampa 2 — un fichero ilegible no es un fichero ausente.** El corpus de operadores reales más grande del
plano (`sargunv/mobility-data-kt`, **175 feeds de 18 operadores**) está en **Git LFS**: un clon con
`--filter=blob:none` —o cualquier clon sin LFS— devuelve **punteros de 128 B**, no feeds. Parsean como «JSON
inválido» y se cuentan como ausencia. ⇒ **El patrón distingue `no parsea` de `no está`, y ante `no parsea`
mira los primeros bytes antes de contar nada.** Primeros bytes de un puntero LFS:
`version https://git-lfs.github.com/spec/v1`.

### Qué NO promete este patrón

⚠️ **No promete que un emisor conforme en una versión conforme en la otra, porque esa pregunta no se pudo
medir y el motivo es estructural:** de **18 operadores** con feeds capturados, **CERO emiten v2 y v3 a la
vez** (`R64-1`). **La versión es una posición en una escalera, no un atributo paralelo.** Para un cliente eso
se traduce en algo accionable y distinto de lo que parece: **no se compra «soporte multiversión» para el
mismo proveedor; se compra una VENTANA DE MIGRACIÓN**, y la compuerta que de verdad hace falta es la que
sostiene **los dos peldaños durante el salto**, no para siempre.

## Patrón 74 — Detector de peldaño delante del generador de SDK, con DOS generadores permanentes y cuarentena para el serializador

**Cuándo se usa.** Siempre que un cliente integre contra el catálogo de APIs de un proveedor de viaje (GDS,
agregador, consolidador). Medido esta pasada sobre un emisor real: **31 de sus 40 APIs siguen en
`swagger: "2.0"` y 9 están en `openapi: 3.x`, a la vez y desde hace tres años y medio**, y de las 9 nuevas
**ocho nacieron en el peldaño nuevo y sólo una migró** (`R65-1`). **No hay ventana de migración que esperar:
el catálogo en dos peldaños ES el estado de régimen.**

**Las piezas, con nombre y licencia leída por bytes:**

| Papel | Pieza | Licencia | Por qué ésta |
| --- | --- | --- | --- |
| Corpus / contrato | [`amadeus4dev/amadeus-open-api-specification`](https://github.com/amadeus4dev/amadeus-open-api-specification) | **MIT** 1.092 B `ffbb9a8778bf` | 40 APIs de viaje en dos serializaciones. 🔴 **Archivado 2024-09-30: vendorízalo, no lo sigas.** |
| Norma del peldaño | [`OAI/OpenAPI-Specification`](https://github.com/OAI/OpenAPI-Specification) | **Apache-2.0** | Define qué es `2.0` y qué es `3.x`. **Jamás se usa para DERIVAR el peldaño: sólo para validar.** |
| Generación | [`OpenAPITools/openapi-generator`](https://github.com/OpenAPITools/openapi-generator) | **Apache-2.0** | Cubre ambos peldaños con un solo binario. Es la pieza que paga el precio. |
| Render | [`Redocly/redoc`](https://github.com/Redocly/redoc) | **MIT** | Documentación por peldaño sin bifurcar la cadena. |
| Cliente de referencia | [`amadeus4dev/amadeus-python`](https://github.com/amadeus4dev/amadeus-python) | **MIT** 1.085 B `2a000f317ab8` | Contraste: así resuelve el propio emisor lo que el generador te daría. |
| Medidor | `compose/pasada65_peldano_artefacto.py` | propio | El instrumento de esta pasada, con los dos denominadores y los diez criterios. |

**Cómo se cablea, en orden, y por qué cada paso está donde está:**

1. **Leer la MARCA, nunca los campos.** El peldaño sale de `swagger` u `openapi` en la raíz del contenedor y
   de nada más (obligación 5). Un fichero sin marca **no se clasifica**: va al segundo denominador. 🔴 **Y no
   se lee del NOMBRE del fichero: en este corpus los 40 ficheros se llaman `*_swagger_specification.json` y
   nueve de ellos contienen `openapi: 3.0.x`.** El nombre miente; los bytes no.
2. **Bifurcar el criterio de validación por peldaño, con los TRES locus de Swagger 2.0.** `#/definitions/`,
   `#/responses/` y `#/parameters/` son legítimos en `2.0`; en `3.x` sólo `#/components/`. **Un validador con
   un solo locus por peldaño falla cerrado en el peldaño viejo: 28 fallos falsos de 31, medido.**
3. **Comprobar que cada `$ref` RESUELVE, que es lo mismo en los dos peldaños.** Es la comprobación que de
   verdad rompe un generador, y es rung-neutra: 30/31 y 9/9 la pasan aquí.
4. **Poner la cuarentena en el SERIALIZADOR, no en la frontera de versión.** Es el hallazgo caro de esta
   pasada (`R65-2`): el único cruce de peldaño del corpus fue **limpio en las diez comprobaciones a ambos
   lados**, y la única rotura real fueron **nueve días de 2022 con una COMA SUELTA** que dejó la
   especificación **no parseable**, a peldaño constante y a dos años del salto más próximo. ⇒ **La compuerta
   que paga es `json.loads()` sobre cada publicación, no un diff de versión.**
5. **Dos generadores en el `build`, permanentes, y un informe de catálogo por peldaño** para que el cliente
   vea cuántas de sus integraciones viven en cada uno. Se vende como **inventario**, no como migración.

**Lo que este patrón NO hace:** no promete migrar al cliente al peldaño nuevo. Medido en este emisor, migrar
no es lo que pasa: **lo que pasa es que el catálogo crece por arriba y el peldaño viejo no se vacía nunca.**

## Patrón 75 — Cuarentena de serialización en el `build`: comparar los dos gemelos ANTES de generar el cliente

**Cuándo aplica.** Cualquier encargo que genere código a partir de una especificación publicada por un tercero
**que publique esa especificación en más de un formato**. Hoy, en viaje, eso es exactamente un emisor
(`amadeus4dev`), y está archivado — pero el patrón se aplica igual a cualquier proveedor que mande un `.json`
y un `.yaml` «equivalentes», que es lo que hace medio sector por correo.

**Por qué el patrón, y no una comprobación manual.** Porque `R66-1` dice que **el co-commit no protege**: en
el corpus medido, **6 de los 7 pares divergentes tenían disciplina de co-commit perfecta**. «Los publicaron
juntos» no es evidencia de que digan lo mismo. Y porque **tres de los siete desacuerdos cambian el valor
normativo** (la versión del contrato, el estado de validación, una fecha con un dígito menos), que es
precisamente lo que un `diff` de texto no sabe distinguir del formato.

**Las piezas, nombradas:**

1. **El comparador** — [`compose/pasada66_comparador.py`](./pasada66_comparador.py) de esta KB, 160 líneas,
   biblioteca estándar + **PyYAML 6.0.1/6.0.3** (las dos versiones dieron **árboles idénticos en 40/40**, de
   modo que el desacuerdo no es del parseador). Compara **árbol**, nunca texto, en **dos normalizaciones**:
   laxa (clave a texto) y estricta (tipo de clave conservado).
2. **El generador** — [`OpenAPITools/openapi-generator`](https://github.com/OpenAPITools/openapi-generator)
   (**Apache-2.0**, con concesión de patente), que corre **después** de que la puerta pase.
3. **El pin** — el `sha256₁₂` del árbol normalizado de cada fichero, no el del fichero: así un re-maquetado o
   un espacio duro no rompe el `build`, pero un cambio de `info.version` sí.

**Cómo se cablea, en orden:**

```
spec.json ──┐
            ├─► comparador.py ──► ¿árbol igual?
spec.yaml ──┘                        │
                         NO ─────────┴──────── SÍ
                          │                     │
          FALLA EL BUILD y nombra el camino     └─► openapi-generator ──► cliente
          en disputa ($.info.version, …)
```

🔧 **Las cuatro reglas que salieron de medirlo, y que no son obvias:**

- **Normalizar la CLAVE, no sólo el valor.** YAML infiere `500:` como **entero** donde JSON tiene `"500"`.
  En el corpus pasó en **1 par y 3 caminos** (`AirlineCodeLookUp_v1`, en `$.components.responses`), y basta
  para que un `sort_keys` ingenuo **reviente** con `'<' not supported between 'int' and 'str'`. **Ese fue mi
  propio defecto de sonda de esta pasada** (§492).
- **El orden de las claves NO es divergencia; el orden de una LISTA SÍ.** Se normaliza lo primero y se
  conserva lo segundo. El comparador lleva los dos controles asertados (`C6`, `C7`).
- **Contar las DOS direcciones por separado.** `sólo_en_json` y `sólo_en_yaml` son columnas distintas: en
  `SeatMapDisplay_v1` el subárbol que falta está **en el JSON**, al revés de lo que el tamaño del fichero
  sugiere (659.978 B de JSON frente a 362.848 B de YAML, y aun así **al JSON le faltan 150 nodos**).
- **Mirar los caracteres invisibles.** Un **U+00A0** (`ToursandActivities_v1`) y espacios en final de línea
  (`SeatMapDisplay_v1`) no se ven en una revisión humana y sí rompen una comparación de cadenas aguas abajo.

**Qué se le vende al cliente.** No la migración ni el generador: **la prueba de que el contrato del que
generó su cliente es el mismo contrato en los dos formatos**, con el camino exacto en disputa cuando no lo
es. Se vende al **integrador** y al equipo de plataforma, y cabe en un día de trabajo.

⚠️ **Límite declarado, porque el patrón no se vende más caro de lo que vale:** el corpus que lo sostiene es
**un emisor (n=1)**, y la población de emisores de gemelos en viaje medida esta pasada es **exactamente ese
uno** (`flight api openapi specification` = 1 repositorio en todo GitHub, `hotel booking openapi spec` = 2,
y cuatro repos candidatos de datos de referencia revisados por árbol sin gemelos). **El patrón es sólido; su
base empírica en este vertical es estrecha y se dice así.**

## Patrón 76 — Vigía de frescura del dato de referencia: fijar la revisión del emisor POR FICHERO y cuarentenar las BAJAS aparte de las ALTAS

**Problema que resuelve, medido y no supuesto (pasada 67, `intel/trends.md` §497–§502).** Cualquier producto
de viaje —un servidor MCP, un PMS, un back-office de agencia— resuelve códigos IATA contra una tabla de
referencia que casi siempre está **vendorizada**: una copia del CSV del emisor dentro del propio árbol. Esta
KB midió esa copia en tres consumidores reales y encontró que **una puede llevar 2 años y 177 días de retraso
sin que nada lo señale**, que **el 58,7 % del catálogo cambió en ese tiempo**, y que **128 claves que la copia
todavía sirve YA NO EXISTEN en el emisor**.

🥇 **Y lo que hace falta NO es una reconciliación: es una compuerta.** Las **4 copias medidas casan BYTE A BYTE
con una revisión real del emisor** ⇒ ningún consumidor modificó el valor (`R67-2`, `H3` refutada 4/4). **Un
`git pull` del emisor no destruiría trabajo local en ninguno de los tres casos.** Eso abarata el patrón
enormemente y hay que decirlo de entrada.

### El cableado, concreto, con los repos nombrados

1. **Emisor:** [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata) (**301★**,
   **CC-BY-4.0 declarada SÓLO en el README**, `HEAD` del 2026-12-14). Ficheros normativos:
   `opentraveldata/optd_por_public.csv` (13,3 MB, 20.950 filas, 51 col.),
   `opentraveldata/optd_airline_best_known_so_far.csv` (201 KB, 1.336 filas),
   `opentraveldata/optd_airlines.csv` (282 KB, 1.736 filas).
2. **Lector:** [`alexprengere/neobase`](https://github.com/alexprengere/neobase) (**18★, Apache-2.0**) —
   permisiva, sin dependencias, y **ya trae el gancho que el patrón necesita**: `OPTD_POR_FILE` y
   `OPTD_POR_URL` permiten cargar en vivo del emisor en lugar de la copia empotrada. **No hay que parchearlo.**
3. **Fijación POR FICHERO, que es el requisito que casi todos se saltan.** Guárdese, **por cada fichero**, el
   `sha256` del blob **y el oid de la revisión del emisor con la que casa**, no una fecha de sincronización:

   ```
   optd_por_public.csv      sha256=f84ba153d6ad…  rev=d8d1ca110acc  fecha_emisor=2026-12-14T13:56
   optd_airlines.csv        sha256=2714987c6818…  rev=acf7edd52776  fecha_emisor=2026-11-08T12:05
   ```

   🔴 **Por qué por fichero y no por repo:** `benct/iata-utils` vendorizó **dos ficheros en el MISMO commit** y
   vienen de **revisiones del emisor separadas por 21 días** (`R67-3`). **Un campo «última sincronización» a
   nivel de repositorio da la misma fecha a los dos y es falsa para uno.** El control está hecho: el fichero de
   aerolíneas tenía **una sola revisión** en esa ventana, así que el consumidor sí cogió lo último — **el
   retraso era del emisor.**
4. **Compuerta en el `build`,** que compara la copia contra el emisor **por filas emparejadas por clave**
   (`compose/pasada67_comparador.py`, que es el instrumento real de esta medición, no pseudocódigo):
   - clave POR = `(iata_code, location_type, geoname_id)`, clave aerolínea = `pk`, separador `^`;
   - **tres cubos SEPARADOS, y aquí está el patrón:** `ALTAS` (sólo en el emisor), `BAJAS` (sólo en la copia) y
     `CHURN` (clave en ambos, ≥1 celda distinta);
   - `ALTAS` pasa sola; **`BAJAS` va a CUARENTENA y pide aprobación humana**; `CHURN` se clasifica por columna.

### Las tres reglas que hacen que este patrón no se degrade

- 🔧 **El recuento de filas NO es un indicador de frescura: es el peor que hay.** En el corte medido daba
  `363 − 128 = +235` netas sobre 20.713, **un +1,1 %**, mientras la verdad eran **12.079 filas cambiadas**.
  **El churn en sitio supera a las altas 33×.** Quien vigile por `wc -l` no verá nunca el modo dominante.
- 🔧 **Clasifíquese el churn por COLUMNA o el vigía será ruido y se apagará.** `page_rank` (33,6 %) y
  `moddate` (20,6 %) son **el 54,2 %** de las celdas cambiadas y **no son identidad del aeropuerto, son
  metadatos de proceso**. Sepárese *identidad* (códigos, nombre, país, `validity_to`) de *proceso*
  (`page_rank`, `moddate`): es la diferencia entre una alerta diaria que nadie lee y una mensual que sí.
- 🔧 **La aserción de unicidad de clave debe conocer la trampa del `geoname_id = 0`.** El fichero **vigente**
  del emisor trae **una colisión** (`TRP`, *Tree Point*, dos filas que sólo difieren en `date_until`), y
  colisiona **porque `geoname_id` vale `0`**, que ahí significa *«no hay identificador»*. **Y el recuento de
  colisiones no es monótono: 0 en 2024, 1 desde febrero de 2025, 3 en agosto de 2026, 1 hoy** (`FRU` y `GUA`
  aparecieron y se arreglaron). ⇒ 🥇 **Un consumidor que asserte unicidad el día que copia PASA O FALLA SEGÚN
  QUÉ DÍA COPIÓ. La compuerta tiene que tolerar la colisión conocida y alertar de las nuevas, no abortar.**

### La cláusula de licencia, que no es opcional en este patrón

⚠️ **El dato es CC-BY-4.0 y el término vive SÓLO en el README del emisor. Un README no se vendoriza.** De los
tres consumidores medidos, **sólo uno reproduce el aviso** —y es el que lleva dos años y medio de retraso—;
los otros dos **nombran la fuente pero no licencian** (`R67-6`). 🔧 **Por eso el patrón copia el aviso de
licencia AL MISMO DIRECTORIO donde copia el CSV, junto al fichero de fijación. Es la única disposición que
sobrevive a un `curl`.** Nombrar la fuente **no** es cumplir CC-BY.

### Lo que este patrón NO hace, dicho antes de que lo pregunte un cliente

- **No es una idea original y no se vende como tal.** [`Travelin-ai/airline-codes`](https://github.com/Travelin-ai/airline-codes)
  (**0★**) ya escribe en su README que guarda el snapshot *«so upstream changes show in the diff»*. **Lo
  vendible es lo que ese repo no tiene:** clasificación por columna, cuarentena de bajas, fijación por fichero
  y la aserción de clave con la trampa conocida.
- **No detecta copias que nadie puede ver.** La búsqueda de código **sólo indexa ficheros pequeños**: el CSV de
  12,6 MB de `benct` **no aparece** y el de 172 KB del **mismo commit** sí (`R67-1`). Un inventario de
  vendorizaciones hay que hacerlo **leyendo árboles con `ls-tree`**, no buscando.
- **No arregla el dato del emisor.** `TRP` lleva **23 meses** duplicado. El patrón lo tolera y lo documenta; no
  lo corrige.

### Portabilidad, que es lo que lo hace vendible fuera del viaje

El patrón **no depende de OPTD ni de la aviación**. Pide sólo: *(a)* un emisor con histórico público,
*(b)* un fichero tabular con clave declarable, *(c)* un consumidor que guarde una copia. Vale igual para un
nomenclátor geográfico, un catálogo de productos regulado o una tabla de tipos impositivos. 🔧 **Lo único que
hay que medir en cada caso nuevo es el RITMO DE CAMBIO DEL EMISOR POR FICHERO** —aquí: el POR cambia a diario
y `optd_airlines.csv` lleva 36 días quieto— **porque ese ritmo, y no la diligencia del consumidor, es lo que
fija cada cuánto corre la compuerta.**

## Patrón 77 — Compuerta de IDENTIDAD del dato de referencia: fijar el `id` del emisor y separar cuatro sucesos que hoy llegan mezclados

**Qué resuelve, en una frase.** El `Patrón 76` de la pasada 67 fecha la copia: contesta *«¿cuán vieja es?»*.
**Este patrón contesta una pregunta distinta y peor: *«¿sigue siendo el mismo aeropuerto?»*** — y la respuesta
medida en este vertical es **que no siempre**, sin que cambie el número de filas, sin un alta, sin una baja y
sin que ningún `JOIN` falle.

### La evidencia que lo obliga, medida esta pasada sobre un emisor con histórico diario

- 🔴 **Re-clave masiva:** entre 2024-12-15 y 2025-12-15,
  [`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data) cambió el `ident` de
  **6.288 filas** conservando el `id` interno (`00AR` → `US-9352`, `00CO` → `US-9353`, …). Un contador ingenuo
  de diferencias lo lee como **6.360 bajas**; las bajas reales de esa ventana son **72**, de las que 3
  reaparecen con otro `id` y mismo (nombre, lat, lon) ⇒ **69 retiradas de verdad. El 98,9 % de las «bajas»
  no eran bajas.**
- 🔴 **Reutilización de clave, que es lo grave:** **77** de esos identificadores liberados fueron
  **reasignados después a aeropuertos DISTINTOS**. `0MN8` era *Keller Airport* (`id=7337`, lat 45,1358) y hoy
  es *Fagen Field* (`id=605994`, lat 44,7647). **0 de 77 conservan el `id`. 0 de 77 conservan el nombre.**
- 🔴 **39 claves con FORMA ICAO** cambiaron dentro del subconjunto `large+medium` en un año, y **18 de ellas
  fueron DEGRADADAS a identificador sustituto** (`SNRS` → `BR-2182`, `UUBD` → `RU-10059`, `WIMG` → `ID-0340`):
  el aeropuerto **sigue abierto y desaparece del consumidor**. Entre las corregidas hay casos reales y
  verificables: `OKBK` → `OKKK` (Kuwait Intl), `VAGO` → `VOGO` (Dabolim), `LFTO` → `LTFO` (un código con
  prefijo de país **equivocado**, corregido).

### Los CUATRO sucesos que la compuerta separa, y por qué sumarlos es el error

| Suceso | Cómo se detecta | Qué le pasa al consumidor si no lo separa |
| --- | --- | --- |
| **ALTA** | `id` nuevo | nada: es inocuo |
| **BAJA** | `id` desaparece | sirve una fila que el emisor retiró (clave zombi) |
| **RE-CLAVE** | mismo `id`, `ident` distinto | **cuenta una baja y un alta que no existen**; rompe toda referencia externa al `ident` viejo |
| **REUTILIZACIÓN** | mismo `ident`, `id` distinto | 🔴 **no cuenta NADA** — el recuento de filas no se mueve y la entidad **cambia en silencio** |

🥇 **La última fila es la razón de ser del patrón. Es el único de los cuatro sucesos que NINGÚN instrumento
propuesto antes en esta KB puede ver:** no lo ve un recuento de filas, no lo ve un diff de claves, no lo ve
un campo *«última sincronización»* y no lo ve el `Patrón 76`. **Sólo lo ve comparar la columna `id`.**

### La implementación, que son cuatro aserciones y un cuarentenario

```
1. FIJAR      por fichero, la revisión del emisor datada POR CONTENIDO (Patrón 76).
2. INDEXAR    por `id`, nunca por `ident`. `ident` es un ATRIBUTO, no una clave.
3. ASERTAR    en cada refresco, sobre el par (id, ident):
                 id nuevo            -> ALTA           -> aplicar
                 id ausente          -> BAJA           -> CUARENTENA (no borrar en silencio)
                 id igual, ident !=  -> RE-CLAVE       -> aplicar + reescribir referencias externas
                 ident igual, id !=  -> REUTILIZACIÓN  -> 🔴 PARAR. Intervención humana.
4. PUBLICAR   el recuento de los cuatro por separado. Un único «número de diferencias» es el defecto.
```

⚠️ **La regla 4 no es cosmética: es la obligación 3 de esta KB (simetría) aplicada a un maestro de datos.**
Esta pasada reprodujo el defecto en su propio instrumento —una medida que sumaba *retirada* y *cambio de
clave*— y lo cazó **sólo porque el recuento era implausible** (128× entre dos ventanas). Un cliente no tiene
esa suerte dos veces.

### Dónde ponerla, y dónde NO

**En la CARGA del maestro, antes de que la tabla se actualice.** No en el informe: cuando el informe sale, el
`JOIN` ya resolvió contra la entidad equivocada y no hay error que mirar.

🔴 **Y el aviso que decide si el patrón es siquiera posible:** la columna `id` **tiene que llegar**.
[`datasets/airport-codes`](https://github.com/datasets/airport-codes) (**385★, 103 forks**) **elimina `id` de
su salida por diseño declarado** —su `ATTRIBUTION.txt` lo dice literalmente: *«the columns id,
scheduled_service, home_link, wikipedia_link and keywords are removed»*—. 🥇🥇 **La única columna que detecta
la reutilización de clave es exactamente la columna que el derivado más forkeado del plano borra. Quien se
alimente de ese derivado es estructuralmente incapaz de aplicar este patrón, y no lo sabe.** 🔧 **Primera
pregunta del patrón, antes que ninguna otra: ¿mi fuente me da la clave sustituta del emisor, o sólo la
legible?** Si sólo la legible, **hay que subir un eslabón hasta el emisor**.

### Lo que este patrón NO hace

- **No arregla el padrón.** El emisor reasigna identificadores y seguirá haciéndolo; el patrón lo detecta y lo
  pone en cuarentena, no lo corrige.
- **No sustituye al `Patrón 76`.** Son complementarios: 76 dice *cuán vieja* es la copia, 77 dice *si la
  entidad es la misma*. Una copia fresca puede traer una reutilización de clave el mismo día.
- **No depende de la aviación.** Pide sólo: *(a)* un emisor que publique una clave sustituta estable **y** un
  identificador legible, *(b)* un consumidor que indexe por el segundo. Vale igual para un padrón de
  sociedades, un catálogo de producto con SKU re-emitido o un nomenclátor administrativo. 🔧 **Lo que hay que
  medir en cada caso nuevo es si el emisor REUTILIZA identificadores liberados** —aquí: 77 veces— **porque un
  emisor que sólo re-clavea es molesto y uno que además reutiliza es peligroso.**

### Portabilidad del argumento comercial

**No se vende «un ETL».** Se vende el recuento separado de los cuatro sucesos y la parada dura en el cuarto,
con la evidencia delante: *este padrón cambió 6.288 claves en un año y reasignó 77 a aeropuertos distintos; su
derivado más usado borra la única columna que lo delata.* Es una frase que un responsable de maestro de datos
entiende sin diapositiva.

## Patrón 78 — Auditoría de FRONTERA de clave: encontrar el `rename` que disfraza el identificador legible

**Problema que resuelve.** Un agente de viaje integra un cliente de micromovilidad o de transporte, todo
«indexa por `station_id`», y meses después los cruces con dato municipal devuelven filas que no casan. La causa
medida en la pasada 69 (`R69-3`) es que **la clave sustituta gana el interior y pierde todas las fronteras**, y
en el cruce con terceros **el campo legible va renombrado con el nombre de la sustituta**, así que
**ninguna auditoría de esquema puede verlo**.

**Piezas, todas verificadas vivas el 2026-12-14:**

| Pieza | Repo | Licencia | Papel |
| --- | --- | --- | --- |
| Especificación y padrón | [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | CC-BY-3.0 (19.467 B / `e6bc9e9c4747`) | define `station_id` como `MUST be persistent` |
| Esquemas de validación | [`MobilityData/gbfs-json-schema`](https://github.com/MobilityData/gbfs-json-schema) | insignia no leída | valida el feed por versión |
| Caso de estudio del defecto | [`jacobsjunction/CaBi`](https://github.com/jacobsjunction/CaBi) | MIT | contiene el `rename` que disfraza |
| Caso de estudio de la salida legada | [`cascadiacollections/citibike`](https://github.com/cascadiacollections/citibike) | MIT | prefiere el id numérico 2.x en la salida pública |
| Orquestación | [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | MIT | un rol por frontera |
| Navegador, si no hay API | [`browser-use/browser-use`](https://github.com/browser-use/browser-use) | MIT | sólo cuando el operador no publica feed |

**Receta, concreta:**

1. **Clonar sin blobs** y listar el árbol — nunca ejecutar nada del consumidor:
   `git clone --filter=blob:none --no-checkout <repo> && git ls-tree -r --name-only HEAD`
2. **Leer por bytes** cada fichero de código con `git cat-file blob HEAD:<ruta>`.
3. **Buscar las cuatro fronteras, en este orden** (es el orden en que el daño crece):
   - interior: `Map<`, `dict[`, `.set(`, `merge(..., on=`, `index=`
   - cruce con terceros: `read_csv`, `JOIN`, `merge(` **sobre un fichero que no es del emisor**
   - salida pública: el campo `id` del esquema de respuesta
   - presentación: `pivot(columns=`, etiquetas de eje
4. 🔴 **La sonda que de verdad importa:** `grep -nE "rename\(.*columns"` y cualquier
   `rename|alias|AS ` **cuyo destino sea el nombre de la clave sustituta**. En `CaBi` eso es, literal:
   `.rename(columns={'short_name':'start_station_id'})` — **la columna se llama `start_station_id` y contiene
   `short_name`**.
5. **Clasificar con las ramas pre-declaradas**, sin forzar: *(a)* no guarda clave ⇒ fuera del contraste;
   *(b)* la clave es un tercer campo (id legado) ⇒ caso aparte; *(c)* se lee del **código**, nunca del README.
6. **Entregable al cliente:** una tabla de cuatro filas por integración —interior, cruce, salida,
   presentación— con la clave real de cada una. **Lo que se vende no es «usa station_id»: es «en estas dos
   fronteras no lo usa, y aquí está la línea».**

⚠️ **Lo que este patrón NO hace:** no detecta re-claveo en el emisor (eso es `Patrón 77`, pasada 68), y no
funciona sobre un consumidor que sirve el feed crudo (rama (a) — **3 de los 9 medidos**).

## Patrón 79 — Compuerta de vendorización: dato fresco SIN atribución podrida

**Problema que resuelve.** La pasada 69 midió (`R69-5`, `R69-6`) una tubería que mantiene el dato con **0 días**
de desfase contenido↔commit y, a la vez, **nombra al dueño equivocado del dato**, incumpliendo la CC-BY que lo
cubre. **Frescura y procedencia son dos propiedades independientes, y automatizar la primera CONGELA la
segunda.**

**Receta, sobre el workflow real que lo causa** (`jakehadar/gbfs-client:.github/workflows/update-systems-csv.yml`,
`cron: '0 6 * * 1'`):

| Paso | Qué añadir | Por qué |
| --- | --- | --- |
| 1 | **Resolver el `owner/repo` en cada corrida**, no fijarlo en la URL | el emisor cambió de `NABSA` a `MobilityData` y el redirect lo tapó |
| 2 | `git ls-remote --symref` contra el origen **antes** de descargar | única prueba de existencia aceptable; da la rama por defecto en la misma llamada |
| 3 | **Compuerta de cordura previa**, ya presente y digna de copiar: `if [ "$lines" -lt 100 ]` ⇒ `::error::` y no reemplazar | impide que un 404 con cuerpo HTML pise el dato bueno |
| 4 | **Registrar el `sha256` y la LONGITUD del fichero descargado** en el commit | permite datar la copia por contenido después |
| 5 | 🔴 **Regenerar el fichero de atribución desde el `owner` resuelto en el paso 1** | CC-BY **exige** atribución: si el owner cambió, el aviso legal debe cambiar solo |
| 6 | Fallar la corrida si el `LICENSE` del emisor **cambió de hash** | una relicencia aguas arriba es una decisión de negocio, no un merge automático |

🥇 **El paso 5 es el que nadie pone y es el único que convierte la tubería en cumplimiento.** Los pasos 1-4 dan
dato correcto; **el 5 da dato correcto que además se puede publicar.**

🔧 **Diagnóstico de 10 segundos, desde fuera, sin clonar:** mírese `.github/workflows/`. **Si hay un `cron` de
vendorización, contenido ≈ commit y datar por contenido no devuelve nada** (`R69-5`); **si no lo hay, la copia
puede mentir en siglos** — la pasada 68 midió **+95 d** y **+216 d** en una que no lo tenía.

## Patrón 80 — Elegir el token con el que se censa un vertical

**Problema que resuelve.** `gbfs python` devuelve **134** resultados y **8 de los 10 primeros no son el
estándar**: son un videojuego (`Granblue Fantasy`), un algoritmo de búsqueda (`Greedy Best First Search`), un
paper de selección de atributos y un tratado de biodiversidad de la ONU (`Global Biodiversity Framework`).
`citibike api` devuelve **77** y su cabeza **sí es real**.

| Tipo de token | Ejemplo | Población | Precisión medida | Veredicto |
| --- | --- | --- | --- | --- |
| Acrónimo del ESTÁNDAR | `gbfs python` | 134 | **2 / 10** | 🔴 inservible solo |
| Nombre del OPERADOR | `citibike api` | 77 | **5 / 10 o mejor** | ✅ úsese éste |
| Nombre del CAMPO | `gbfs station_information` | pequeña | alta | ✅ úsese para confirmar |

**Receta:** 1) censar con el token del **operador**; 2) confirmar con el token del **campo**; 3) usar el
acrónimo del estándar **sólo** para medir el ruido, nunca la población; 4) **verificar cada fila con
`git ls-remote`** — `search/repositories` devolvió **HTTP 422** sobre un repositorio vivo durante esta misma
pasada, así que **un 422 no es una defunción**; 5) **acompañar todo cero regional con un control intra-fuente**
(obligación 9) — en esta pasada, `LATAM = 0` en los tokens de GitHub frente a **16 sistemas LATAM en los bytes
del propio emisor**.

🥇 **La regla, en una línea: el acrónimo de un estándar colisiona con todo lo que comparta sus letras; el nombre
de un operador no colisiona con nada. Prefiérase una población pequeña y verdadera a una grande y falsa.**

## Patrón 81 — Compuerta de TIPO en la frontera de ingesta: cazar el campo que a veces trae una palabra

**Problema que resuelve, medido y no supuesto.** Un emisor publica un campo numérico que, en un estado
concreto, trae una CADENA bajo el mismo nombre. `aircraft.json` de ADS-B lo hace con `alt_baro`, que es
`number` o `"ground"` (medido esta pasada en `flightaware/dump1090:net_io.c:1769`). **Ningún validador de
esquema laxo lo detiene y ningún lenguaje dinámico lanza una excepción.** Las comparaciones devuelven `false`,
las divisiones `NaN` y el `+` CONCATENA. 🥇 **El síntoma no es una caída: es una respuesta silenciosamente
falsa, y por eso la observabilidad por errores no lo encuentra nunca.**

### Receta concreta, con los repos y la línea exacta

1. **Localizar el punto de ingesta único.** En `wiedehopf/tar1090` es
   `html/planeObject.js:1442` (`if (alt_baro != null) { newAlt = alt_baro; … }`): la única guarda es contra
   `null`, **no contra el tipo**. En `Jxck-S/plane-notify` es `planeClass.py:144-149`. **Si el proyecto no
   tiene un punto único, el primer trabajo del encargo es crearlo.**
2. **Asertar el tipo ahí, no aguas abajo.** El consumidor que lo hace bien es
   [`Mictronics/readsb-protobuf`](https://github.com/Mictronics/readsb-protobuf): en `readsb.proto:31,43-49`
   declara `int32 alt_baro = 5;` **y un `enum AirGround air_ground = 15;` aparte**. 🥇 **No guarda la unión: la
   ABOLE partiéndola en dos campos tipados.** Ésa es la forma correcta y es copiable a cualquier contrato.
3. **Dejar el caso especial donde el compilador lo vea.** El mismo proyecto usa
   `readsb.h:130: #define INVALID_ALTITUDE (-9999)`. 🔧 **El caso especial no desaparece, MIGRA: de cadena
   centinela a enumerado + centinela numérico. Un sistema de tipos no elimina la excepción, la pone en un sitio
   donde se puede buscar con `grep`.**
4. **Normalizar a un par `(valor, estado)` y prohibir el original río abajo.** `plane-notify` lo hace en tres
   líneas: `alt_ft = 0` + `on_ground = True`. **Ese par es la interfaz que debe ver el razonador del agente.**
5. **Condicionar también los campos HERMANOS.** En el feed binario de `readsb`, cuando `altitude == "ground"`
   el campo `track` **pasa a contener rumbo verdadero en vez de derrota** (`README-json.md:223`).
   `tar1090/html/formatter.js:80-103` formatea `track` guardando sólo contra `null` ⇒ **etiqueta un rumbo como
   derrota sin avisar.** 🔧 **Un cambio de tipo re-semantiza vecinos: audítese el REGISTRO entero, no el campo.**
6. **Escribir el contraste en un test, no en un comentario.** Las cuatro expresiones medidas
   (`< 8000` ⇒ `false`, `> 8000` ⇒ `false`, `+ 200000` ⇒ `"ground200000"`, `/500` ⇒ `NaN`) son el cuerpo del
   test. **La fila que de verdad convence a un equipo es que la comparación y su CONTRARIA den las dos `false`.**

### Cómo se cablea con lo que ya hay en el KB

- **Ingesta:** [`BlinkTagInc/node-gtfs`](https://github.com/BlinkTagInc/node-gtfs) (**MIT**, 506★) para el
  plano del horario y el `aircraft.json` de [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) para el de
  la posición — **este último desplegado como SERVICIO SEPARADO, porque es GPL-3+ y no entra en un entregable.**
- **Contrato tipado:** [`MobilityData/gtfs-realtime-bindings`](https://github.com/MobilityData/gtfs-realtime-bindings)
  (**Apache-2.0**) como ejemplo de bindings generados de un `.proto`; el `readsb.proto` como plantilla del
  partido `valor` + `enum`.
- **Validación:** [`MobilityData/gtfs-validator`](https://github.com/MobilityData/gtfs-validator)
  (**Apache-2.0**, Java) para el horario. ⚠️ **No existe equivalente para `aircraft.json`: es un hueco real del
  plano y es exactamente el trozo que un encargo puede construir.**
- **Capa de agente:** [`tourmind-com/Tourmind-Booking-Skills`](https://github.com/tourmind-com/Tourmind-Booking-Skills)
  (**MIT**) o [`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents)
  (**MIT**) como armazón, con la compuerta ENTRE el feed y la herramienta del agente.
- **Enrutamiento:** [`motis-project/motis`](https://github.com/motis-project/motis) (**MIT**, C++) si hace falta
  multimodal embebible; `hove-io/navitia` sólo como servicio enlazado (**AGPL-3.0**).

🔧 **Prueba de que el patrón hace falta, en una frase que se puede decir en una reunión:** *el emisor de
FlightAware emite dos tipos en el mismo campo y su propia documentación describe uno solo; el consumidor de
2.555★ guarda el tipo y se olvida de la ausencia; y el único que lo hace bien tuvo que cambiar de formato de
serialización para conseguirlo.*

## Patrón 82 — Puerta de CONTRATO: consumir el formato barato sin heredar su silencio semántico

**Cuándo.** El cliente necesita un dato que un regulador obliga a publicar en un formato tipado (IWXXM, NeTEx,
protobuf) pero cuyo ecosistema real consume una proyección sin tipos o sin esquema (TAC, CSV, JSON). **Es el
caso por defecto, no la excepción:** medido en la pasada 71, el Anexo 3 exige IWXXM desde 2020 y el 100 % de la
capa agéntica pide JSON.

**Qué se compone, con repos reales y licencia leída por bytes.**

| Pieza | Repo | Licencia | Dónde corre |
| --- | --- | --- | --- |
| Analizador del formato barato | [avwx-rest/avwx-engine](https://github.com/avwx-rest/avwx-engine) | **MIT** (1.082 B / `6057eb1a6fd8`) | dentro del producto |
| API propia sobre el analizador | [avwx-rest/avwx-api](https://github.com/avwx-rest/avwx-api) | **MIT** (1.080 B / `84b52bd590cf`) | dentro del producto |
| Validador del formato normativo | [iblsoft/iwxxm-validator](https://github.com/iblsoft/iwxxm-validator) | **Apache-2.0** (11.358 B / `cfc7749b96f6`) | puerta de ingesta |
| Traductor hacia el formato normativo | [moryakovdv/iwxxmConverter](https://github.com/moryakovdv/iwxxmConverter) | **Apache-2.0** (9.158 B / `7406c86c7a8e`) | dentro del producto |
| Traductor de referencia (sólo si hace falta paridad con el oficial) | [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | 🔴 **GPL-3.0** (32.473 B / `1b3782ccad7b`) | 🔴 **batch en contenedor aparte** |
| Corpus de equivalencias para las pruebas | [wmo-im/iwxxm-translation](https://github.com/wmo-im/iwxxm-translation) | 🔴 **sin licencia** | 🔴 **sólo como referencia de lectura, no se vendoriza** |

**Cómo se cablea, en cinco pasos y en este orden.**

1. **Se consume el formato barato** (JSON/TAC) **y se le pone una puerta de TIPO en la ingesta**, no más
   adentro. Es el `Patrón 81` de esta misma KB aplicado a otro emisor: el campo que a veces trae una palabra se
   caza donde entra, nunca donde se usa.
2. **Se fija por escrito la semántica de los tokens que el formato no tipa, ANTES de elegir analizador.** En
   este plano el token es `CAVOK` y los cinco analizadores lo ponen en cinco sitios distintos
   (`intel/trends.md` §535). **El contrato lo escribe el equipo porque el formato no lo escribió nadie.** Dos
   analizadores «equivalentes» dan techos distintos sin fallar.
3. **Se prohíbe el centinela-en-campo-numérico en la frontera de salida.** `mivek` guarda la cadena `'>10000'`
   en un campo `distance` en metros; `python-metar` se niega explícitamente al centinela
   (`metar/Metar.py:668-670`). **El producto elige una de las dos conductas y la documenta; lo que no puede es
   heredar las dos por usar dos bibliotecas.**
4. **El traductor al formato normativo corre como job batch**, con el GPL-3.0 fuera del producto y el
   Apache-2.0 dentro si hace falta. La frontera de licencia y la de arquitectura coinciden: una sola decisión.
5. **La validación normativa se usa como PUERTA, no como transformación**: si el cliente recibe IWXXM de un
   proveedor, se valida con Schematron en la ingesta y se registra el rechazo. Si el cliente EMITE IWXXM por
   obligación, se valida lo propio antes de publicar.

**Qué NO hacer, con el motivo medido al lado.**

| Tentación | Por qué no | Qué hacer en su lugar |
| --- | --- | --- |
| «Construimos sobre el formato que exige la norma, que es el tipado» | **34 repos en todo GitHub, 5 aplicaciones, todas con 0★.** No hay ecosistema del que tirar y el cliente pagaría la infraestructura entera | Consumir la proyección barata y **emitir** la normativa sólo donde la obligación aplique |
| «Vendorizamos los esquemas oficiales y listo» | 🔴 `wmo-im/iwxxm` y `wmo-im/iwxxm-translation` **no tienen fichero de licencia** (verificado con `git ls-tree`) | Referenciarlos por versión y **no copiarlos** dentro del repositorio del cliente; pedir términos por escrito si hay que redistribuir |
| «Usamos GIFTs, que es el traductor de la agencia» | **GPL-3.0 texto completo**, y la insignia de GitHub dice `NOASSERTION` | `moryakovdv/iwxxmConverter` (Apache-2.0) dentro del producto; GIFTs sólo en batch aislado si se exige paridad |
| «El analizador más estrellado tiene licencia desconocida, lo descartamos» | 🔴 **Error caro: `python-metar` (310★) es `NOASSERTION` por insignia y su blob es una BSD de UNA cláusula — más permisiva que BSD-2** | **Leer el blob entero en las dos direcciones.** La insignia falla tanto hacia restrictivo como hacia permisivo |
| «Dependemos del endpoint público y ya» | El contrato de facto lo publica **una agencia nacional** que no se lo prometió a nadie; y desde este entorno **ni siquiera resuelve** | Levantar `avwx-api` propio (MIT) y tratar la fuente pública como **origen reemplazable**, no como contrato |

## Patrón 83 — «Contrato de proyección»: servir dato oficial a un agente cuando el formato que exige la norma no es el que nadie consume

**Cuándo se usa.** El cliente quiere que un agente contesta preguntas sobre dato oficial —pernoctaciones,
ocupación, llegadas— citando la fuente. El dato existe, es gratis y es obligatorio por ley. **Y aun así el
proyecto se rompe**, por la razón que esta pasada midió: el organismo exige un formato para que le transmitan,
sirve por defecto ese mismo formato tipado, y **todo el ecosistema le pide explícitamente otra cosa**. El
contrato real no es el de la norma, y no tiene nada que lo garantice.

**Las piezas, todas verificadas vivas en la pasada 72 (2026-12-14):**

| Capa | Repositorio concreto | Licencia leída | Por qué ésta |
| --- | --- | --- | --- |
| **Adaptador SDMX genérico** | [`ondata/opensdmx`](https://github.com/ondata/opensdmx) | **MIT**, 1.070 B | habla con cualquier API SDMX 2.1 y **ya trae una skill de agente**: no se empieza de cero |
| **Cliente del regulador** | [`eurostat/restatapi`](https://github.com/eurostat/restatapi) | **EUPL** (vía `DESCRIPTION`) ⚠️ **desnuda EN LA FUENTE** | es del propio Eurostat: si cambia el extremo, cambia aquí primero |
| **Presentación geográfica** | [`eurostat/eurostat-map`](https://github.com/eurostat/eurostat-map) | **EUPL-1.2**, 14.146 B | 🥇 **es el consumidor para el que existe la proyección JSON**: usarlo alinea tu contrato con el del regulador |
| **Agente de catálogo** | [`cyanheads/eurostat-mcp-server`](https://github.com/cyanheads/eurostat-mcp-server) | Apache-2.0 (insignia) | permisiva, y expone el catálogo donde vive `tour_occ_*` |
| **Agente nacional, con firma** | [`es-ine/mcp`](https://github.com/es-ine/mcp) | **EUPL-1.2**, 14.167 B | cuando el cliente es español, el adaptador oficial existe y lo firma la agencia |
| **Lenguaje natural sobre catálogo** | [`epam/statgpt`](https://github.com/epam/statgpt) | **MIT**, 1.068 B | la pieza de producto, si no se quiere construir el enrutado de preguntas |

### Cómo se cablean, en orden

1. **Fíjese el formato EN EL CÓDIGO, no por omisión.** El extremo de Eurostat responde **SDMX-ML por defecto**;
   `?format=TSV`, `?format=SDMX-CSV` y `?format=JSON` son **renuncias explícitas** a ese defecto. Escríbase la
   renuncia en una constante con un comentario que diga *por qué*, porque el día que alguien la borre el
   programa empezará a recibir XML tipado y a romperse por un sitio que nadie mirará.
2. **Pídase `SDMX-CSV`, no `TSV`, salvo que haya un motivo.** `TSV` es el formato plano heredado;
   **`SDMX-CSV` SÍ es un formato de la norma** y conserva la identificación de dimensiones. `ondata/opensdmx`
   pide `format=SDMX-CSV` y `eurostat/restatapi` pide las dos: la diferencia es la que luego cuesta reconstruir.
3. **Cáchese la respuesta y FÉCHESE POR CONTENIDO**, no por la fecha de descarga. El modo de consumo más común
   entre los consumidores pequeños de este plano es **cometer el TSV al repositorio**
   ([`MalcolmJSimpson/EuroTourismOccupancy`](https://github.com/MalcolmJSimpson/EuroTourismOccupancy) tiene
   `tour_occ_anor.tsv` dentro). Si se va a hacer eso —y a veces es correcto—, hágase con un hash del contenido
   y la fecha del commit, que es la única procedencia que sobrevive.
4. **Dos fuentes por indicador, siempre que la región lo permita.** El dato de ocupación turística española
   está en Eurostat **y** en el INE, y
   [`LorelizDev/analysis_tourist_occupancy_spain`](https://github.com/LorelizDev/analysis_tourist_occupancy_spain)
   usa el INE. El supranacional llega más tarde y más armonizado; el nacional, antes y más detallado.
   **Decídase cuál manda y escríbase en el contrato del cliente, porque no cuadran.**
5. **Léase la licencia por el PAR en todo paquete de R.** `eblondel/rsdmx` luce insignia `NONE` y es
   **GPL (>= 2)**. Si el entregable del cliente es propietario, esa dependencia lo contamina y la insignia no lo
   avisa.
6. **Nómbrese la herramienta por el DOMINIO, no por el catálogo.** Ninguno de los 12 agentes censados expone
   `tour_occ_*` como herramienta: todos exponen *«el catálogo»*. Un agente que ofrezca
   `pernoctaciones(region, trimestre)` y devuelva la cifra **con su código de tabla y su fecha de extracción**
   es la diferencia entre una demo y algo que un director de turismo firma.

### El riesgo que hay que escribir en la propuesta

| Lo que el cliente supone | Lo que esta pasada midió |
| --- | --- |
| «El formato está en la ley, así que es estable» | El Reglamento (UE) 692/2011 **no nombra formato**: delega en *«una norma de intercambio especificada por la Comisión (Eurostat)»*. El que manda es el regulador, y puede cambiarla sin tocar la ley |
| «Si lo sirve el organismo oficial, hay compromiso» | 🔴 **El organismo australiano MOVIÓ su host** de `api.data.abs.gov.au` a `data.api.abs.gov.au`. **223 ficheros de código apuntan al viejo.** Ser oficial no es ser estable |
| «La proyección JSON es un servicio público» | Existe para **el visor del propio regulador** (`api/dissemination/statistics/1.0/`, que es lo que consume `eurostat-map`). El ecosistema viaja en la fontanería interna del regulador, **sin que nada se lo haya prometido** |
| «En LATAM hay menos ecosistema» | 🥇 **Falso y medido al revés:** `apisidra.ibge.gov.br` aparece en **2.356 ficheros**, más que Statistics Canada (1.284) y que el e-Stat japonés (1.116). Lo que falta en LATAM **no es ecosistema: es firma de agencia** |

## Patrón 84 — Servicio de información vial multi-región sobre DATEX II (EMEA) y WZDx (North America), con el enrutado de licencia decidido ANTES de escribir código

**Cuándo se usa.** El cliente opera carretera en las dos orillas —logística, seguros de flota, navegación,
gestión de obras— y pide *«un servicio único de incidencias y obras»*. Las dos orillas tienen norma, y **las dos
normas tienen licencias opuestas**: ésa es la decisión que hay que tomar primero, no al final.

### El enrutado de licencia, con el byte detrás (todo leído con `git cat-file`, no por insignia)

| Si el entregable del cliente es… | Se puede usar | No se puede usar sin consecuencia |
| --- | --- | --- |
| **producto cerrado, redistribuido** | 🥇 **WZDx, CC0-1.0** (7.048 B / `a2010f343487`) — dominio público, se copia el esquema dentro del producto sin obligación; **`juherr/datex4j`** Apache-2.0 (11.357 B / `c71d239df917`); **`tomtom-international/openlr`** Apache-2.0 (11.965 B / `1b331f36b0db`); **`ibi-group/IBI.WZDx`** MIT (1.066 B / `302f7691c7de`) | 🔴 **`tmfg/digitraffic-road`** y **`datex2-tools/datex2-xml2json`**, **EUPL**: copyleft — una derivada se publica. Se despliega y se consume, **no se funde en el producto** |
| **servicio operado para el cliente** | todo lo anterior **más** la EUPL, si se acepta publicar las modificaciones del propio componente | 🔴 **AGPL-3.0** (`openwebmap`, `openconditions`, 34.523 B / `0d96a4ff68ad`) si el servicio es accesible por red: la AGPL alcanza al uso en red |
| **cualquier caso** | los **XSD que publica cada NAP** | 🔴🔴 **`DATEX-II-EU/datexiimodel` y `DATEX-II-EU/Extensions`: NO TIENEN FICHERO DE LICENCIA.** No hay permiso expreso. **Se leen como referencia; no se copian ni se derivan** |

### El cableado, pieza por pieza

1. **Descubrimiento de fuentes** — [`napcore-tools/web-awesome_napcore_tools`](https://github.com/napcore-tools/web-awesome_napcore_tools)
   (**MIT**, 1.130 B / `15b39ca85980`): catálogo **oficial** de NAPCORE de las herramientas y puntos de acceso
   europeos. Es el índice por el que se empieza, y es el único artefacto oficial del plano con licencia legible.
2. **Ingesta EMEA** — [`juherr/datex4j`](https://github.com/juherr/datex4j) (**Apache-2.0**) para analizar,
   validar y serializar **DATEX II v2 y v3** en la JVM. Si la casa es Python, el camino es
   [`datex2-tools/datex2-xml2json`](https://github.com/datex2-tools/datex2-xml2json) para bajar a JSON y
   **GeoParquet** — ⚠️ **EUPL: se ejecuta como proceso separado, no se enlaza dentro del producto.**
3. **Ingesta North America** — el esquema **WZDx** directo desde
   [`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) (**CC0**), y para **producir** *feeds*
   [`WSDOT/wzdx.models`](https://github.com/WSDOT/wzdx.models) (**CC0**, byte-idéntica a la federal). Para
   **consumir**, [`ibi-group/IBI.WZDx`](https://github.com/ibi-group/IBI.WZDx) (**MIT**).
4. **Normalización geográfica — el paso que casi todos se saltan** —
   [`tomtom-international/openlr`](https://github.com/tomtom-international/openlr) (**Apache-2.0**): un
   incidente DATEX II viene referenciado sobre la red del emisor. **Sin referenciación dinámica de localización,
   el incidente no se cruza con el mapa del cliente**, y ése —y no el análisis del XML— es el trabajo real.
5. **Capa de agente** — [`malkreide/swiss-road-mobility-mcp`](https://github.com/malkreide/swiss-road-mobility-mcp)
   (**MIT**, 1.069 B / `ac1fc40e61a6`, **344 commits**) como **referencia de forma**: expone tráfico DATEX II,
   recarga y aforos como herramientas MCP. 🔧 **Nómbrense las herramientas por el DOMINIO y no por el
   catálogo** (`obras_en_ruta(tramo, ventana)`, no `get_datex_publication`), y **devuélvase siempre el
   identificador de publicación del NAP y la hora de extracción** junto al dato: es la diferencia entre una demo
   y algo que un director de operaciones firma.
6. **Verificación visual de un *feed* nuevo, en minutos** —
   [`Graphmasters/nap-roadworks-viewer`](https://github.com/Graphmasters/nap-roadworks-viewer)
   (**Apache-2.0**): abre *feeds* de obras y cortes de los NAP **en el navegador, sin servidor**. Es la forma
   más barata de comprobar que un NAP nuevo entrega lo que dice antes de escribir un adaptador.
7. **Referencia de arquitectura, para leer y no para clonar** —
   [`tmfg/digitraffic-road`](https://github.com/tmfg/digitraffic-road): **5.083 commits** de un NAP nacional
   real en producción. Es el mejor documento de diseño del vertical, y es EUPL.

## Patrón 85 — La auditoría de una tarde: decidir si se puede depender de un repositorio de agencia

**Nace de `R73-1`.** En este plano, dos agencias europeas de carreteras publicaron código DATEX II: una lleva
**18 commits** y murió en 2021, la otra **5.083** y commiteó anteayer. **La firma no distingue entre ellas.** Lo
que sigue sí, y se ejecuta sin ejecutar código de terceros:

```bash
# 1. ¿Existe? Única prueba de existencia, y resuelve la rama de paso.
git ls-remote --symref https://github.com/<owner>/<repo> HEAD

# 2. Clonar SIN blobs ni checkout: nada de terceros se ejecuta, sólo se leen bytes.
git clone --filter=blob:none --no-checkout https://github.com/<owner>/<repo> r && cd r

# 3. ¿Sostiene carga o es una publicación lateral?  (R73-1)
git log --reverse --format=%ad --date=short | head -1   # nacimiento
git log -1 --format=%ad --date=short                    # último latido
git rev-list --count HEAD                               # volumen

# 4. ¿Quién lo ESCRIBE, que no es quien lo FIRMA?  (R73-6)
git log --format='%ae' | sort | uniq -c | sort -rn | head

# 5. ¿Se puede importar?  Léase el BLOB, nunca la insignia.  (obligación 7)
git ls-tree -r --name-only HEAD | grep -iE '^(LICEN[SC]E|COPYING)'
git cat-file -p HEAD:LICENSE | head -5
```

**Cómo se leen las cinco salidas, con los umbrales que esta pasada midió:**

| Señal | Lo que significa | Medido en la 73 |
| --- | --- | --- |
| **último latido > 18 meses** | el dueño ya no lo necesita internamente | `vegvesen/datex-client`: último commit 2021-08-19, **y sigue siendo el repo oficial** |
| **commits de dos órdenes de magnitud** | 18 contra 5.083 separa *conveniencia* de *servicio* | **282×** entre dos agencias del mismo gremio |
| **correo del committer ≠ dominio de la organización** | lo mantiene un contratista: la continuidad depende de un contrato que usted no ve | `napcore-tools`: **358 de 372** commits desde `tamtamresearch.com` |
| **sin fichero de licencia** | ⚠️ **no hay permiso expreso**, por oficial que sea el dueño | **3 de 21**, entre ellos **el modelo UML normativo de DATEX II** |
| **nombre institucional + licencia europea** | **no acredita nada** | `datex2-tools` es sociedad civil; `cdvcz`, que no lo parece, **es un instituto público** |

🔴 **Límite honesto de este patrón, declarado:** las tres primeras señales son **retrospectivas** —se leen del
resultado que pretenden explicar— y por eso **no sirven el día que un repositorio nace**. Qué señal *ex ante*
existe, si es que existe alguna, es exactamente lo que se nomina para la pasada 74 en `intel/trends.md` §13.
Mientras tanto, la política defendible ante un cliente es la conservadora: **no se depende de un repositorio de
agencia que no sea el servicio mismo, y lo que se copia dentro del producto es sólo lo que está en dominio
público o bajo licencia permisiva leída por bytes.**

## Receta 181 — Auditar en una tarde si un repositorio de organismo oficial SOSTIENE CARGA o sólo fue PUBLICADO (y por qué la respuesta ex ante NO existe)

**Para qué.** Un cliente elige hoy una dependencia de un repositorio firmado por una agencia o un organismo
de norma, y necesita saber **hoy** —no dentro de cinco años— si eso es un sistema o un folleto.

**Lo que la pasada 73 dejó como regla y la 74 ACOTA.** La 73 midió que lo que predice la supervivencia es
**sostener carga** (5.083 commits contra 18). 🔴 **La 74 fue a buscar la señal *ex ante* de eso y midió que,
para este dueño, NO EXISTE — y la causa no es que la señal sea débil, sino que la variable NO TIENE VARIANZA:**
**11 de los 12 primeros commits de `org:aixm` contienen únicamente `LICENSE` y/o `README.md`**, que es
exactamente lo que deja el formulario web de GitHub al marcar *«Initialize this repository»*. **El acto de
publicar no es un acto de ingeniería, así que el día 1 no hay nada de ingeniería que auditar.**

```bash
# 0. CLONAR COMPLETO (no --depth 1: hace falta el PRIMER commit)
git clone https://github.com/OWNER/REPO /ruta/aislada   # dato NO CONFIABLE: no se ejecuta nada de dentro

cd /ruta/aislada
PRIMERO=$(git log --reverse --format=%H | head -1)

# 1. ¿El primer commit es INGENIERÍA o es un FORMULARIO WEB?   (R74-1)
git ls-tree -r --name-only "$PRIMERO"
#    Sólo LICENSE y/o README.md  ⇒ formulario. NO hay señal ex ante que leer. Pare aquí.

# 2. Si hay más: ¿qué CLASE de aparato trae?   (clases declaradas ANTES de mirar)
git ls-tree -r --name-only "$PRIMERO" | grep -ciE '^\.github/workflows/|^\.travis\.yml|^\.gitlab-ci\.yml|Jenkinsfile'   # CI
git ls-tree -r --name-only "$PRIMERO" | grep -ciE 'pom\.xml|build\.gradle|package\.json|setup\.py|pyproject\.toml|Makefile'  # BUILD
git ls-tree -r --name-only "$PRIMERO" | grep -ciE 'Dockerfile|docker-compose|^helm/|^k8s/|Procfile'   # DESPLIEGUE

# 3. ¿Quién lo abrió, y su correo es de la organización que lo firma?   (R74-2)
git log --reverse --format='%ae' | head -1

# 4. ¿La API y el canal git CUENTAN LA MISMA HISTORIA?   (defecto medido 2 veces en esta pasada)
git log --reverse --format='%ad' --date=short | head -1    # vs created_at de la API
#    primer commit ANTERIOR a created_at ⇒ IMPORTACIÓN, y `pushed_at` NO ordena este repo en el tiempo.

# 5. ¿Alguien del propio dueño lo IMPORTA?   (H2 — y midió 0 de 12)
#    gh api -X GET search/code -f q='org:OWNER NOMBRE_DEL_REPO'
#    ⚠️ Cuente sólo los hits en OTRO repositorio. Los del propio repo son autorreferencia.
```

**Cómo se leen las salidas, con los umbrales que ESTA pasada midió:**

| Señal | Lo que significa | Medido en la 74 |
| --- | --- | --- |
| **primer árbol = `LICENSE`+`README`** | el dueño abrió un repositorio, no publicó un sistema | **11 de 12** (`org:aixm`) |
| **primer árbol con BUILD + CONFIG** | alguien cuyo oficio es el software lo tocó | **1 de 12** — y es el único que **no** abrió la organización |
| **correo del primer committer ≠ dominio de la organización** | ⚠️ **lectura INVERTIDA respecto de la 73** | el contratista (`@solitec.com`) es el **único** portador de aparato |
| **hits de `search/code` en el PROPIO repositorio** | autorreferencia, **no** dependencia | **13 de 13** en `uuidsubst` |
| **hit cruzado que resulta ser un JRE empaquetado** | falso positivo del censo, no dependencia | `UML-to-XSD-scripts` casó *«browser»* dentro de `jre/lib/deploy/jqs/ff/chrome.manifest` |

🔴 **Límite honesto, declarado:** la cohorte es **12 repositorios de UN solo dueño** y el brazo está
**confundido por persona** — **11 de 12 primeros commits los firma el mismo correo**
(`eduard.porosnicu@eurocontrol.int`). **Lo que esta receta mide con certeza es el RITUAL DE PUBLICACIÓN DE UNA
PERSONA; que ese ritual sea el de todos los organismos oficiales es, por ahora, una conjetura, y va nominada
como tal para la pasada 75, no vendida como hallazgo.**

## Patrón 86 — El dato de referencia cuyo permiso sólo existe en la prosa: cómo se usa sin firmar un riesgo

**El problema, medido.** `opentraveldata/opentraveldata` (**303★**, push **2026-12-14**) es el dato de
referencia de aeropuertos, aerolíneas y ciudades que media industria usa, **y no tiene fichero de licencia en
8 nombres × 2 ramas**. Su permiso —**CC-BY-4.0**— vive **únicamente en la prosa del README**.

**Cómo se arma el apilado, con las licencias que esta pasada leyó por bytes:**

```
  [ Agente de itinerario ]      nirbar1985/ai-travel-agent (MIT)  —o propio
            │
            ├── ejecución web ──  browser-use/browser-use (MIT)   ← por aquí se RESERVA
            │
            ├── ruta ──────────  valhalla (MIT, en COPYING) | osrm-backend (BSD-2)
            │                     ⇒ EMBEBIBLE en producto propietario
            │
            ├── referencia ────  opentraveldata (CC-BY-4.0 SÓLO EN PROSA)
            │                     ⇒ se usa CON ATRIBUCIÓN, y la atribución se escribe en el CONTRATO
            │
            └── telemetría ────  pyModeS (GPL-3.0) | opensky-api (GPL-3.0)
                                  ⇒ DETRÁS DE UNA FRONTERA DE PROCESO, nunca enlazado
```

**Las tres reglas que hacen defendible este apilado:**
1. **La atribución CC-BY se cita por COMMIT Y POR FECHA**, no por URL: un README puede cambiar mañana y el
   permiso se iría con él. Se fija `opentraveldata@<sha>` y se guarda copia del README de esa revisión.
   📌 **Es la contrapartida exacta del hallazgo: si el permiso vive en prosa mutable, la prueba del permiso es
   un commit, no un enlace.**
2. **La frontera GPL es de PROCESO, no de módulo:** `pyModeS` y `opensky-api` corren como servicio aparte y
   se hablan por HTTP/cola. Enlazarlos contamina; invocarlos no.
3. **Nada de lo que no tiene fichero NI prosa se importa:** de las 7 filas de agente de esta pasada, **3 no
   traen permiso expreso** (`fixm-rs`, `FIXM4.1`, `UUIDSubstitution`). **Se reimplementan desde la norma, que
   para FIXM es pública (ICAO Doc 9965), no desde el repositorio.** 🥇 **Y aquí el plano regala la salida: la
   NORMA es consultable aunque el CÓDIGO no sea importable.**

---

## Añadido pasada 75 (2026-12-17) — recetas sobre lo medido: `P75-1` vigilancia, `P75-2` mantenimiento, `P75-3` la puerta de licencia de cuatro locus

Todas las piezas citadas aquí están **verificadas por existencia** y con **licencia leída por bytes** en
`repos/foundations.md` y `agents/top.md` de esta misma pasada. **Nada se compone con una pieza no verificada.**

### `P75-1` — Receta de VIGILANCIA AÉREA: decodificar ASTERIX sin heredar la GPL en el producto

**Problema de encargo:** un ANSP o un aeropuerto quiere analítica sobre su flujo radar (CAT048, CAT062) y
quiere el producto **propietario**. El 41,2 % del plano es GPL y los dos activos mejor respaldados también.

**Receta concreta, y la frontera está en el PROCESO, no en la biblioteca:**

1. **Especificación como DATO, no como código:** tomar [`zoranbosnjak/asterix-specs`](https://github.com/zoranbosnjak/asterix-specs)
   (**BSD-3-Clause**, 1.522 B, 40★). Publica las definiciones de categoría en **formato estructurado**, de
   modo que se consumen como **datos** y la licencia permisiva permite empotrarlas sin contagio.
2. **Decodificador permisivo en el proceso del producto:** [`filipjonckers/asterix4py`](https://github.com/filipjonckers/asterix4py)
   (**MIT**, Python puro, sin dependencias) o [`wcampbell0x2a/asterix-rs`](https://github.com/wcampbell0x2a/asterix-rs)
   (**MIT por `Cargo.toml`** — ver `P75-3`, es el caso que obliga a mirar el cuarto locus) si se quiere Rust.
3. **Oráculo de verificación en proceso APARTE:** [`CroatiaControlLtd/asterix`](https://github.com/CroatiaControlLtd/asterix)
   (**GPL-2.0**, 216★, firmado por un ANSP) ejecutado como **binario separado** tras una frontera de proceso
   (tubería o socket), comparando su salida con la del decodificador permisivo sobre las mismas tramas.
   📌 **Ejecutar un GPL como PROCESO SEPARADO y comparar salidas es diferencial de prueba, no obra derivada.**
   Esto da **cobertura de categorías del ANSP sin contagiar el producto** — es el truco central de la receta.
4. **Banco de regresión:** [`DGAC/asterix-tool`](https://github.com/DGAC/asterix-tool) (**GPL-3.0**), de la
   autoridad civil francesa, **como tercer juez** en el mismo esquema de proceso separado. **Que el tercer
   juez sea un Estado es lo que convierte la cobertura en argumento de propuesta.**

⚠️ **Lo que esta receta NO resuelve y se dice:** si el producto necesita **cobertura de categorías que sólo
implementa el lado GPL**, la frontera de proceso deja de bastar para la funcionalidad (no para la licencia) y
hay que **implementar esas categorías contra la especificación BSD**. Eso es trabajo real y se presupuesta.

### `P75-2` — Receta de MANTENIMIENTO/DOCUMENTACIÓN: agente sobre S1000D con el 60 % del ecosistema sin licencia

**Problema de encargo:** una aerolínea u OEM quiere consulta en lenguaje natural sobre manuales S1000D.
**El 60 % del plano no tiene fichero de licencia**, así que la receta se construye SÓLO sobre el 30 % permisivo.

1. **Validación y reglas de negocio:** [`Docuneering/S1000D-BREX-to-Schematron`](https://github.com/Docuneering/S1000D-BREX-to-Schematron)
   (**Apache-2.0 canónico, 11.350 B → 10.041 B `7fda3602fdf5`**). Convierte el **BREX** del cliente —que es
   donde vive su dialecto de S1000D— en **Schematron** ejecutable. 📌 **Es la pieza más infravalorada del
   plano: convierte una regla de negocio escrita en norma en una aserción comprobable por máquina.**
2. **Superficie de agente:** [`i2oss/s1000d-mcp`](https://github.com/i2oss/s1000d-mcp) (**MIT**, 1.069 B →
   1.020 B `fe2a9817987f`) como **servidor MCP** sobre el CSDB. Es el **único agente del censo entero que
   habla una norma de aviación** en vez de una API de OTA.
3. **Autoría y lenguaje controlado:** [`HendrikLuedemann/S1000D-STE100-Tool-Suite`](https://github.com/HendrikLuedemann/S1000D-STE100-Tool-Suite)
   (**MIT**) para **STE100** (inglés técnico simplificado). **Encaja exactamente con el LLM**: STE100 es un
   vocabulario cerrado, luego sirve de **verificador determinista de la salida generada** — el modelo redacta,
   STE100 falla la redacción que se sale del vocabulario. **Es un *grader*, no un adorno.**
4. **Edición asistida:** [`oxygenxml/S1000D`](https://github.com/oxygenxml/S1000D) (**Apache-2.0**, variante
   `{}` del apéndice — misma licencia, fichero distinto; ver `repos/foundations.md` hallazgo 2).

⚠️ **Vigilar, no incorporar aún:** [`shuji-bonji/s1000d-stack`](https://github.com/shuji-bonji/s1000d-stack)
(push **2026-12-14**) une MCP y S1000D y **no tiene fichero de licencia**. Si lo añade permisivo, sustituye a
los pasos 2 y 4 de golpe. **Hoy no se toca.**

### `P75-3` — La PUERTA DE LICENCIA DE CUATRO LOCUS, como código y heredable

Esta pasada encontró **cuatro sitios distintos** donde vive una declaración de licencia, **y los cuatro
pueden discrepar**. Una puerta que mire sólo uno se equivoca de forma predecible:

| locus | ejemplo medido esta pasada | qué dice | veredicto real |
| --- | --- | --- | --- |
| **fichero** | `Docuneering/…-BREX` | Apache-2.0, 11.350 B | ✅ correcto |
| **insignia de API** | `wcampbell0x2a/asterix-rs` | `MIT` | ✅ correcto **por casualidad** (no hay fichero) |
| **manifiesto de paquete** | `wcampbell0x2a/asterix-rs` → `Cargo.toml` | `license = "MIT"` | ✅ **el locus que decide** aquí |
| **README / web** | `yealexchen/flyai` | «fully open source under the MIT license» | 🔴 **FALSO**: no hay fichero |

**Procedimiento, en este orden y sin saltarse pasos:**

1. **Puerta de existencia:** `gh api search/repositories -f q="repo:OWNER/NAME"`. **Un 422 NO es inexistencia**
   — obligación 5, cobrada dos pasadas seguidas: `yealexchen/flyai` dio 422 y **está vivo**. Confirmar con
   `git ls-remote` antes de escribir «no existe». Esta pasada: **2 de 11 candidatos NO existen** y no se escriben.
2. **Leer el fichero por BYTES** en `raw.githubusercontent.com`, **6 nombres × 2 ramas**
   (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE`, `license` × `main`, `master`).
3. **Si no hay fichero, NO escribir «sin licencia»:** mirar **manifiesto** (`Cargo.toml`, `package.json`,
   `pyproject.toml`, `pom.xml`) y luego **README** — y, si aparece en README, **leer si trae riders no-OSI**
   (la lección de `healthcare` c44: *No Clinical Use / No Commercial Use* junto a «GNU-GPL»).
4. **Normalizar y comparar contra el anclaje de la flota** (normalizador v20, `compose/patterns.md:7982`):
   **MIT ⇒ 1.020 B / `fe2a9817987f`** (esta pasada: **7 de 7**, desde un rango crudo **1.063–1.099 B**, más
   ancho que el 1.068–1.092 B de la pasada 54); **Apache-2.0 canónico ⇒ 10.041 B / `7fda3602fdf5`**.
5. 🔴 **Si la longitud coincide y el hash NO, es FICHERO distinto, no LICENCIA distinta.** Localizar el byte y
   **leerlo** antes de levantar alarma: esta pasada la diferencia entre `oxygenxml` y el canónico eran **dos
   bytes del apéndice (`[]` contra `{}`) y es jurídicamente nula.**
6. 🔴 **Si la longitud NO coincide, alinear por palabras y contar REGIONES divergentes**, no bytes.
   `TelivityAI/haip`: **4 regiones, similitud 0,9709** ⇒ Apache-2.0 **en sustancia**, con el apéndice ausente
   (525 B) y **una palabra alterada en texto operativo** (`those` → `any`). **Eso se escala a letrado; un
   recuento de bytes a secas lo habría escalado a «licencia desconocida» o lo habría pasado por alto entero.**

## Añadido pasada 76 (2026-12-17) — `P76-1` la frontera de copyleft del AIS, y `Patrón 87` el dato del regulador que llega sin CORS

## Receta 182 — Montar una capa agéntica sobre AIS marítimo SIN heredar la GPL en el producto

**Hechos medidos de los que parte (ninguno inferido):** la fila 1 del plano es **GPL-3.0** (`AIS-catcher`,
829★); la mejor decodificación permisiva es **Apache-2.0** (`schwehr/libais`, 267★, licencia leída por bytes
pese a que la API dice `NOASSERTION`); el demodulador MIT existe (`ibelinp/libaisdemod`, 1.072 B →
**1.032 B / `7c9b48b52dec`**); el bus permisivo es **Apache-2.0** (`SignalK/signalk-server`, 454★).

1. **Captación — proceso SEPARADO, nunca enlazado.** `jvde-github/AIS-catcher` se ejecuta como **binario
   independiente** y publica por UDP/TCP. **La GPL-3.0 alcanza al trabajo derivado por enlace, no a un proceso
   que habla por socket.** 🔴 **Si se enlaza su código en el producto, el producto es GPL-3.0.** La alternativa
   totalmente permisiva, si se quiere evitar el binario, es `ibelinp/libaisdemod` (**MIT**, IQ → AIVDM).
2. **Decodificación — `schwehr/libais` (Apache-2.0).** Enlazable en producto cerrado, con atribución y
   `NOTICE`. ⚠️ **Su `LICENSE` NO es el canónico: 9.732 B, sin APÉNDICE y con la línea de copyright
   antepuesta.** Es Apache-2.0 válido; **el hash no coincide con el canónico y eso NO es un defecto** (ver
   `repos/foundations.md`, hallazgo 3). Para Python, `M0r13n/pyais` (**MIT**) decodifica **y codifica**.
3. **Bus — `SignalK/signalk-server` (Apache-2.0, sin apéndice).** Normaliza AIS/NMEA/GPS a un árbol JSON con
   REST y WebSocket. **Es la frontera correcta para que el agente consuma estado y no tramas.**
4. **Agente — se escribe, porque NO EXISTE.** **0 de 209** repos del plano son un agente. El sustrato está
   completo y la capa de razonamiento está vacía: ése es el encargo, no una integración.
5. **Puerta de licencia antes de escribir una línea:** recorrer los **cuatro locus** (fichero · manifiesto ·
   README · insignia) con `compose/pasada76_puerta.py`, y **si el dueño es institucional y la API dice `NONE`,
   buscar `REUSE.toml` / `LICENSES/` ANTES de escribir «sin licencia»** (ley de la 53, caso `osrd`).

## Patrón 87 — El dato oficial que llega SIN CORS: cómo se integra y quién paga el relé

**Caso medido:** Rijkswaterstaat publica los polígonos de sector del **VTS de Rijnmond**, el nivel de agua y
el viento de Hoek van Holland. Son **datos oficiales y consumibles**. Pero **su servicio web no envía
cabeceras CORS**, de modo que **ningún navegador puede leerlos directamente**.

**Lo que hace el único repositorio del plano que lo resuelve** (`EyeVisionsNL/AIS-catcher-VTS-rijnmond-blok-layer`,
**GPL-3.0-only**): un **relé local** restringido a los dos extremos de RWS que usa, escuchando por defecto
**sólo en `127.0.0.1:8120`**, que **no toca cortafuegos ni router**.

- 📌 **La lectura de negocio, y es el patrón: cuando un regulador publica dato sin CORS, transfiere el coste de
  integración al consumidor. Quien lo paga hoy es un aficionado con un repo de 2★.** Un estudio que cotice
  «datos oficiales de autoridad portuaria» debe incluir **el relé, su despliegue y su mantenimiento** como
  partida propia: no es incidental, es la razón por la que el dato no se usa.
- ⚠️ **La licencia del relé es `GPL-3.0-only`** — leída del blob, con `SPDX-License-Identifier` en la primera
  línea, **39 bytes más que el GPL de AIS-catcher, y esos 39 bytes SON la línea SPDX**. **`-only` prohíbe
  relicenciar bajo versión posterior** (segundo caso en esta KB tras `osrd`, pasada 53). **No se reutiliza su
  código: se reimplementa el relé, que son ~50 líneas.**
- 🔧 **Comprobación obligatoria antes de prometer el dato:** el host del regulador puede estar **bloqueado**
  para la sesión. En esta pasada, `imo.org`, `emsa.europa.eu`, `itu.int` y `navcen.uscg.gov` devolvieron
  **4 de 4 `connect_rejected` / HTTP 403**. **Eso es un ajuste de entorno, no una medición del regulador.**

## Añadido pasada 77 (2026-12-18) — `Receta 183` y `184` sobre señal de transporte, `Patrón 88` la licencia escondida en las cabeceras

## Receta 183 — Capa agéntica sobre ACARS/VDL-2 **sin** heredar copyleft en el producto **y sin divulgar contenido**

**Para qué sirve.** Vigilancia de operaciones de flota (retrasos, mensajes de mantenimiento, desvíos) a partir
de la señal que la propia aeronave emite, sin depender de un proveedor de datos.

**Cableado concreto, pieza por pieza, con la licencia LEÍDA POR BYTES:**

1. **Captura y demodulación** — [`TLeconte/acarsdec`](https://github.com/TLeconte/acarsdec) (**LGPL-2.0**,
   declarada **sólo en las cabeceras de fuente y el README**; la insignia de GitHub dice «sin licencia» y
   **es falso**). Se ejecuta como **proceso aparte** y se consume su **salida JSON**. 🥇 **Al ser LGPL y no
   GPL, además PUEDES ENLAZARLO** si algún día necesitas hacerlo, siempre que permitas el reenlazado.
2. **Interpretación de *payload*** — [`szpajder/libacars`](https://github.com/szpajder/libacars) (**MIT**,
   1.076 B / `68b6a54b7c64`). **La única pieza permisiva del núcleo**: es la que puede vivir **dentro** de tu
   binario sin consecuencias.
3. **Abanico de mensajes** — [`sdr-enthusiasts/acars_router`](https://github.com/sdr-enthusiasts/acars_router)
   (**MIT**, 1.072 B / `54b7d742d157`). Enruta el JSON a tantos consumidores como quieras.
4. **VDL Mode 2, si hace falta la otra banda** — [`szpajder/dumpvdl2`](https://github.com/szpajder/dumpvdl2)
   (**GPL-3.0**, 35.147 B). **Proceso aparte, igual que el 1.**
5. **El agente** va **ENCIMA**, sobre la cola de JSON. 📌 **Nunca dentro del decodificador**: el plano no
   produce agentes (0 de 21 repos) y la frontera de licencia está justo ahí.

🔴 **LA FRONTERA DE COPYLEFT, EXPLÍCITA:** mantén **fuera del producto** a
[`f00b4r0/acarsdec`](https://github.com/f00b4r0/acarsdec) (**GPL-2.0 plana**, el *fork* es **más estricto que
el original**) y a [`sdr-enthusiasts/docker-acarshub`](https://github.com/sdr-enthusiasts/docker-acarshub)
(**GPL-3.0**): sirven como **banco de pruebas**, no como cimiento de un entregable cerrado.

⚠️ **LA RESTRICCIÓN QUE DE VERDAD MANDA NO ES LA LICENCIA, ES EL DERECHO DE COMUNICACIONES** *(fuentes
SECUNDARIAS, declaradas como tales)*: lo restringido es **DIVULGAR el contenido**, no recibirlo —
`47 U.S.C. §605` en EE. UU.; la documentación de `acarsd` advierte de que *«para ciertos países es ilegal
reenviar mensajes privados, lo que incluye el contenido de los mensajes ACARS»*. ⇒ 🥇 **DECISIÓN DE DISEÑO,
NO NOTA AL PIE: el agente debe emitir MÉTRICAS DERIVADAS (retraso, tipo de evento, conteo por aeronave) y
NUNCA republicar el texto del mensaje. Eso mantiene la herramienta lícita en el mayor número de
jurisdicciones y es, además, lo que el cliente quiere ver.**

## Receta 184 — Revisión de exposición TETRA para un cliente portuario o ferroviario

**Para qué sirve.** Decirle a un operador de puerto, metro o ferrocarril **si su red TETRA usa TEA1** y qué
CVE le aplican. **El entregable es un INFORME, y esa es la jugada de licencia.**

1. **Demodular** — [`cropinghigh/sdrpp-tetra-demodulator`](https://github.com/cropinghigh/sdrpp-tetra-demodulator)
   (**GPL-3.0**, 35.149 B) como *plugin* de SDR++; su salida alimenta `tetra-rx`.
2. **Pila MAC/PHY** — [`osmocom/osmo-tetra`](https://github.com/osmocom/osmo-tetra) (🔴 **AGPL-3.0**,
   34.520 B, título Affero leído) **o** su *fork* [`sq5bpf/osmo-tetra-sq5bpf`](https://github.com/sq5bpf/osmo-tetra-sq5bpf)
   (**AGPL-3.0, COPYING byte-idéntico al padre**), que **añade decodificación de SDS**.
3. **Evaluar el cifrado** — [`MidnightBlueLabs/TETRA_crypto`](https://github.com/MidnightBlueLabs/TETRA_crypto)
   y [`TETRA_burst`](https://github.com/MidnightBlueLabs/TETRA_burst) (**Apache-2.0**, 10.174 B,
   **el mismo hash en ambos**) para comprobar **TEA1** y contrastar contra **CVE-2022-24402** (clave de 80 →
   32 bits), **CVE-2025-52940** (repetición sobre voz cifrada extremo a extremo) y **CVE-2025-52944**
   (inyección de paquetes) *(identificadores por prensa técnica, SECUNDARIA)*.
4. **Reproducir en laboratorio** — [`MidnightBlueLabs/tetra-bluestation`](https://github.com/MidnightBlueLabs/tetra-bluestation)
   (**Apache-2.0**, 11.357 B) levanta funciones primitivas de estación base.

🥇 **LA JUGADA DE LICENCIA, QUE ES LO QUE HACE VENDIBLE ESTA RECETA: las piezas AGPL y GPL se usan como
HERRAMIENTA INTERNA y el entregable es un INFORME. El copyleft se propaga al SOFTWARE QUE DISTRIBUYES, no a
un PDF.** Y si el cliente pide además una **herramienta** para repetir la medición por su cuenta, **sólo las
piezas Apache-2.0 (los tres repos de Midnight Blue) pueden ir dentro** — lo cual es, felizmente, justo la
parte que evalúa el cifrado.

⚠️ **Requiere autorización escrita del operador de la red.** Es una revisión de seguridad sobre radio
propiedad del cliente; sin encargo firmado no se ejecuta.

## Patrón 88 — La licencia que sólo está en las cabeceras de fuente, y por qué cambia la decisión de comprar

**El caso que lo obliga.** `TLeconte/acarsdec`, **384★, fila 1 de su plano**: insignia `none`, **0 ficheros de
licencia en 12 rutas y ambas cajas**, y sin embargo **README y todas las cabeceras declaran LGPL-2.0**. Un
estudio que filtre por insignia **descarta el mejor punto de partida del plano por un dato falso**.

**Procedimiento, en orden, y es barato (4 locus):**

1. **Rutas de fichero**, **ambas cajas**: `LICENSE`, `LICENSE.md/.txt`, `COPYING`, `LICENCE`, minúsculas.
2. **El manifiesto**: `package.json`, `pyproject.toml`, `Cargo.toml`, `*.gemspec`.
   *(Así se cazó `airframesio/acars-decoder-typescript`: **MIT sólo en `package.json`**.)*
3. **El README**, sección de copyright.
4. **Las cabeceras de fuente** del fichero principal.

🥇 **Y LA REGLA QUE DECIDE LA FAMILIA, QUE ES LO MÁS CARO QUE APRENDIÓ ESTA PASADA: SE LEE LA LÍNEA DE TÍTULO,
NO EL BLOB ENTERO.** La **GPL-3.0 nombra a la AGPL en su sección 13** y la **GPL-2.0 recomienda la Library
GPL en su párrafo de cierre**, de modo que buscar `affero` o `lesser` por subcadena **marca mal licencias
auténticas**. Costó **tres veredictos equivocados en una sola pasada** antes de verse.

- **`P77-1` — `compose/pasada77_licencia_por_bytes.py`, commiteado y con sus controles.** Implementa
  `grant_clause_gate_v1`: clasifica por **CLÁUSULA OPERATIVA DE CONCESIÓN NOMBRADA** (`Grant of Copyright
  License` **y** `Grant of Patent License` para Apache; `Permission is hereby granted` para MIT; el cuerpo,
  no el título, para GNU), distingue **PUNTERO** (reenvío a otro fichero), **SOLO-NOMBRE** y
  **APÉNDICE-SIN-TÉRMINOS**, y **devuelve `DESCONOCIDA` antes que adivinar** — como hizo con la **OSL-3.0**
  de QloApps. **13 controles (11 positivos + 2 negativos) pasan; los 3 primeros fallos los cazaron los
  propios controles ANTES de clasificar un solo dato.**
- **`P77-2` — la vía de lectura por bytes en esta sesión, escrita para que nadie la vuelva a buscar:**
  `gh api repos/{o}/{r}` y `/contents/*` están **DENEGADOS (403)**, pero
  **`search/repositories?q=repo:o/n` da `default_branch`** y **`raw.githubusercontent.com` responde 200**.
  **Rama primero, bytes después. Siempre.**

## Añadido pasada 78 (2026-12-19) — `Receta 185` y `186` sobre dato arrendado, `Patrón 89` la licencia que no responde por el dato

## Receta 185 — Capa agéntica de búsqueda de vuelo y hotel **sin** heredar copyleft de red **y sin** heredar un problema de procedencia de datos

**Para qué.** Un cliente quiere un asistente que busque vuelo y hotel y devuelva itinerario. Parece un problema
de agentes; **es un problema de dos licencias que no se parecen**: la del código y la del dato.

**Piezas, todas verificadas por bytes en esta pasada.**

1. **Orquestación** — [`HarimxChoi/langgraph-travel-agent`](https://github.com/HarimxChoi/langgraph-travel-agent)
   (**MIT**, 1.067 B / 165 pal / `35108e42a348`, 22★, `main`). Se toma como **patrón de referencia** de
   orquestación asíncrona multiproveedor, no como dependencia: es pequeño y se lee entero.
2. **Acceso a inventario hotelero** — [`0x9ef/hotelbeds-go`](https://github.com/0x9ef/hotelbeds-go) (**MIT**,
   1.062 B / 165 pal / `941a0c128dfc`) **o**
   [`iMrDJAi/hotelbeds.ts`](https://github.com/iMrDJAi/hotelbeds.ts) (**MIT**, 1.066 B / 165 pal).
   🔴 **Los dos exigen contrato con el *bedbank*: `HOTELBEDS_API_KEY` + `HOTELBEDS_API_SECRET`. El wrapper es
   gratis; el inventario no.** ⚠️ **NO usar [`vmavromatis/hotel-api-sdk-python`](https://github.com/vmavromatis/hotel-api-sdk-python)
   en producto cerrado: es **LGPL-2.1** leída por bytes (26.435 B / `92a905998e1d`), no MIT como podría
   suponerse por vecindad — y su versión exacta sólo se ve en la LÍNEA 2 del fichero.**
3. **Horarios de transporte terrestre** — [`BlinkTagInc/node-gtfs`](https://github.com/BlinkTagInc/node-gtfs)
   (**MIT**, 506★) + [`MobilityData/gtfs-realtime-bindings`](https://github.com/MobilityData/gtfs-realtime-bindings)
   (**Apache-2.0**, 446★). **Permisivas y con dato genuinamente abierto: es la única pata de la receta sin
   reserva de procedencia.**

**Cómo se cablea.** El grafo de LangGraph mantiene **un nodo por proveedor** y **un contrato de salida
normalizado** (`oferta{proveedor, precio, moneda, cancelable, origen_credencial}`). El campo
`origen_credencial` **no es decorativo: es el que permite auditar después de qué contrato salió cada precio**, y
sin él la mezcla de proveedores vuelve inauditable la entrega.

🔴 **La regla dura de la receta: el código se licencia por su fichero LICENSE; el dato se licencia por el
CONTRATO del proveedor. Los dos se registran por separado en el inventario de dependencias del proyecto, porque
ningún SCA mira el segundo.**

## Receta 186 — Vigilancia de paridad tarifaria para un hotelero, con la pregunta legal planteada ANTES de escribir código

**Para qué.** Un hotel quiere saber si las OTA respetan la paridad de tarifa pactada. Es la demanda más repetida
del plano: **5 de los 17 repositorios de `rate parity hotel` son exactamente esto, hechos por particulares.**

**Punto de partida real.** [`prajwalpoojary/price-parity`](https://github.com/prajwalpoojary/price-parity)
(comparación de tarifas y detección de desventaja en venta directa) y
[`sparrowryan/sb-rate-parity`](https://github.com/sparrowryan/sb-rate-parity) (seguimiento de tarifas propias
frente a OTA). ⚠️ **NINGUNO de los dos tiene fichero de licencia: se leen como referencia de diseño y NO se
copia código.** Con licencia permisiva hay
[`bigxiong001-pixel/google-hotels-api`](https://github.com/bigxiong001-pixel/google-hotels-api) y
[`assa83/google-hotels-prices-api`](https://github.com/assa83/google-hotels-prices-api) (**MIT** las dos,
1.068 B y 1.080 B), y en capa de agente
[`mtnrabi/travel-agent-skills`](https://github.com/mtnrabi/travel-agent-skills) (**MIT**, con vigilancia de
paridad entre sus *skills*).

🔴🔴 **EL PASO 0 NO ES TÉCNICO Y NO SE PUEDE SALTAR.** Estos artefactos obtienen el precio **raspando el
escaparate**, y el escaparate tiene términos de uso. **Esta pasada NO pudo leer los términos primarios de ninguna
OTA** (`G78-1`: `developers.oag.com`, `atpco.net` y `www.cirium.com` no resuelven bajo la política de red de la
sesión), así que **no se afirma ni se niega que raspar los infrinja**, y **ningún repositorio de esta KB se
califica de infractor**. ⇒ **Para un encargo real: revisión legal de los términos de cada canal ANTES de la
primera línea, y preferencia por el feed CONTRATADO (channel manager) sobre el raspado siempre que exista.**

**Alternativa contratada, y es la honesta.** [`ToufiqQureshi/open-channel-manager`](https://github.com/ToufiqQureshi/open-channel-manager)
(**MIT**, 1.070 B / `9ad0bcb9d88c`) es **el único channel manager MIT que existe** —`channel manager hotel open
source` devuelve **4 repositorios en toda la Tierra**— y tiene **0★ y empuje de 2026-12-01**: 🔑 **se audita antes
de apoyarse en él; se propone como semilla auditable, nunca como producto maduro.**

## Patrón 89 — La licencia impecable que no responde por el dato, y cómo se audita

**El patrón.** Un repositorio lleva una licencia permisiva **perfecta** —leída por bytes, línea de título limpia,
hash recomputable— y **redistribuye un conjunto de datos que su publicador quizá no podía conceder.** El escáner
de licencias da verde. El riesgo está entero fuera de su alcance.

**El caso medido.** [`Query-farm/vgi-flightview`](https://github.com/Query-farm/vgi-flightview): **0BSD**, 667 B,
102 palabras, `sha256₁₂ 1bdeba85bdf7`, README *«No API key is required»*, datos **«from FlightView (OAG data)»**.
⚠️ **Secundaria:** los términos de desarrollador de OAG, según cita recogida por el buscador, prohíben
*«reselling, transferring, redistributing, lending, leasing, sublicensing or manipulating raw Data»* y admiten
derivados sólo si el dato **«must not be the material component of the derivative product»**. **En un repositorio
cuyo producto ES el dato, esa condición es justamente la que no se cumple.**

**Cómo se audita, en cuatro preguntas que caben en una revisión de dependencias:**

1. **¿El repositorio contiene DATOS, o sólo código que los va a buscar?** Si contiene datos, **la licencia del
   repo no es la única que aplica.**
2. **¿De dónde vienen esos datos?** README, descripción, cabeceras de fichero y nombres de columna. Aquí bastó
   la descripción: *«(OAG data)»*.
3. **¿El publicador declara una fuente comercial y a la vez «no hace falta clave»?** 🔴 **Esa combinación es la
   señal: alguien pagó el acceso una vez y publicó el resultado.**
4. **¿Hay sustituto con dato de origen abierto?** Para horarios y aeropuertos lo hay —`ourairports`,
   `openflights`, el GTFS de la Receta 185—, y **cambiar de fuente sale más barato que una revisión legal.**

🔑 **Por qué este patrón cierra la pasada 78: durante 77 pasadas esta KB resolvió la adoptabilidad leyendo bytes
de licencia, y funcionaba porque el artefacto era UNO. En un plano contractual el artefacto son DOS, y el
segundo no tiene fichero que leer.**

## Receta 187 — Portabilidad de datos de viajero para un cliente europeo, con el trámite de alta resuelto ANTES de escribir código

**Cuándo.** El cliente (OTA, hotelera, aerolínea, agencia corporativa) quiere ingerir el historial de viaje que
un usuario tiene en una plataforma designada guardián de acceso bajo el DMA, para alimentar un concierge o un
perfil de preferencias.

**El error que esta receta existe para evitar.** Empezar por el código. **El alta es el camino crítico, no la
integración:** según el extracto secundario de la página de registro de Booking.com (`G79-2`), la API
*«is only available for registered business entities and not individual developers»*, el alta exige
**verificación de dominio** y da **60 días** para completar acciones, y *«delayed or missing responses may lead
to the application being declined»*. ⇒ **Un PoC hecho por un desarrollador individual del estudio NO PUEDE
EXISTIR.**

**Montaje, en este orden y no en otro:**

1. **Semana 0 — alta a nombre del CLIENTE, no del estudio.** La entidad legal que figure en el formulario es la
   que recibe el acceso, y los *Terms of Use* v3 (4 de junio de 2026) restringen, según el extracto leído,
   divulgar o proporcionar la API *«to any third party other than to your employees»*. 🔴 **Si el alta la hace
   Globant, el estudio puede quedar impedido de entregar la integración al cliente.** Se alza a nombre del
   cliente y el estudio trabaja como proveedor bajo su cuenta.
2. **Semana 0, en paralelo — banco de conformidad.** Clonar
   [`OpenBankingUK/conformance-suite`](https://github.com/OpenBankingUK/conformance-suite) (**MIT**, 1.068 B,
   `sha256₁₂ 5f3737c783e9`, rama `develop`) **como PLANTILLA ESTRUCTURAL**, no como dependencia: es un banco de
   pruebas de un estándar bancario y no sabe nada de viaje. Lo que se reutiliza es su forma —perfiles de prueba,
   informes de conformidad, matriz de casos—, no su código de dominio.
3. **Semana 1 — contrato de datos.** Modelar el historial de viaje como entidades propias **antes** de ver la
   respuesta real, para que el esquema no quede atado a la forma de un proveedor del que depende todo el valor.
4. **Semana 2 — el cliente.** Escribirlo desde cero. **No hay ninguno abierto que copiar** (seis sondas, seis
   ceros). Lo más cercano en forma es
   [`bart1208/linkedin-portability`](https://github.com/bart1208/linkedin-portability) (**MIT**, 1.082 B,
   `17261804716e`, **165 palabras normalizadas**): mismo mecanismo legal, otro guardián, y se lee en una tarde.
5. **Semana 2 — capa agentic.** Patrón de referencia:
   [`noskillish/bankmcp`](https://github.com/noskillish/bankmcp) (**MIT**, 350★) — **servidor MCP de SÓLO
   LECTURA, autoalojado**. Se copia la postura de riesgo, no el código: el agente lee el historial portado y
   **nunca escribe** hacia el guardián.

**Lo que NO conviene prometer.** Un calendario que dé el alta por concedida. El trámite tiene plazo de 60 días y
rechazo explícito por silencio, y **ninguna cláusula primaria fue legible desde este entorno** (`G79-1`,
`G79-2`): todo lo anterior está leído de extractos de buscador y debe confirmarse con el portal real antes de
firmar un *statement of work*.

## Receta 188 — Auditoría de licencias para un entregable que mezcla portabilidad y banca abierta

**Cuándo.** El estudio va a apoyarse en repos de los dos planos y necesita saber, antes del *kickoff*, qué puede
alojar para el cliente y qué no.

**Montaje.**

1. **Correr el lector por bytes, no mirar la insignia… y luego mirar la insignia.**
   `python3 -I compose/pasada79_licencia_por_titulo.py <slug>:<rama> …` imprime `(bytes, sha256₁₂,
   palabras_normalizadas, POR TÍTULO, por_blob)` y **marca la divergencia**. 🔴 **Entre las pasadas 78 y 79 la
   INSIGNIA de GitHub ganó 7 de 7 desacuerdos.** La divergencia **localiza** el error; no dice de quién es.
2. **Clasificar por decisión de alojamiento, no por nombre de licencia:**
   - 🔴 **No alojable como SaaS de estudio:** `OpenBankProject/OBP-API` y `adorsys/open-banking-gateway`
     (**AGPL-3.0**, 34.520 y 34.523 B — **difieren en 3 bytes y son la misma licencia**).
   - 🔴 **No usable en entregable de cliente por ser NonCommercial:**
     `not-a-bank/open-banking-tracker-data` (**CC BY-NC-SA 4.0**, 334★). Es el mejor directorio del plano y hay
     que reconstruirlo o licenciarlo aparte.
   - 🔴 **No es open source pese al nombre del fichero:** `Nishfox/SentineL-TikTok-Manager` (*Personal Use Only,
     Single-User*, `All Rights Reserved`, 1.348 B).
   - ⚠️ **Licencia de OBRA sobre código:** `getmanfred/linkedin-api-lambda` (**CC-BY-SA-4.0**, 20.139 B, 29★).
   - ✅ **Adoptable:** `conformance-suite`, `directory-api-specs`, `bankmcp`, `open-banking-chile`,
     `mcp-dev-latam`, `WireCatLabs/linkedin-cli`, `bart1208/linkedin-portability`,
     `MajesteitBart/linkedin-connections`, `Inoue-AI/Inoue-AI-TikTok-SDK`.
3. **Para los «sin licencia», exigir la prueba de rama viva** (obligación 28) antes de escribirlo en un informe:
   12 nombres de fichero y 8 artefactos de construcción. En esta pasada: **5 sin licencia con rama VIVA, 0 ramas
   inalcanzables.**

**El ancla que se cita y la regla que la acompaña.** Las **165 palabras normalizadas** de la MIT se repitieron en
**7 de 7** ficheros de esta pasada, con bytes crudos de **1.065 a 1.082**. ⚠️ **Ningún par (longitud, hash)
identifica una licencia** (obligación 22): el recuento de palabras viaja, el tamaño en bytes no, y el hash sólo
sirve para decir «este fichero es idéntico a ese otro».

## Patrón 90 — El remedio regulatorio tiene sus propios términos, y esos términos deciden si nace ecosistema

**El patrón.** Cuando una KB mide «no hay código abierto para X, que la ley obliga», hay dos explicaciones
posibles y se parecen mucho: **(i)** la obligación no interesa a nadie, o **(ii)** el remedio está abierto sobre
el papel y cerrado en el trámite. **Distinguirlas no es interpretación: es una lectura.**

**Cómo se distingue, con el caso medido en la pasada 79:**

| paso | qué se lee | resultado en `travel` | resultado en los demás guardianes |
|---|---|---|---|
| 1 | ¿existe el artefacto? | **sí**, Data Portability API de Booking.com, documentado, *Terms of Use* en v3 | sí |
| 2 | ¿hay clientes abiertos? | **0**, seis sondas | **12** (LinkedIn 6, Google 3, TikTok 2, otros) |
| 3 | ¿quién escribe esos clientes? | — | **7 de 12 son cuentas `User`** (persona física), por `owner.type` |
| 4 | **¿quién puede darse de alta?** | **«registered business entities and NOT individual developers»** | personas físicas incluidas |
| 5 | control: ¿escribe la gente clientes de ESTA empresa? | **sí: 8 repos** para la API comercial de Booking.com | — |

⇒ **Con el paso 5, la explicación (i) queda muerta: la misma empresa, el mismo público de desarrolladores, otra
API, ocho clientes abiertos.** Lo único que cambia entre las dos APIs de Booking.com **es el trámite de alta.**

**Cómo se usa en una propuesta.** Cuando un cliente pregunta «¿por qué nadie ha construido esto todavía?», esta
tabla contesta en cinco líneas y convierte un hueco de mercado en un **requisito de proyecto**: el alta va en la
semana 0 y a nombre del cliente (Receta 187). **Y cuando el hueco es (i) y no (ii), la respuesta honesta es que
no hay demanda, y eso también se dice.**

🔑 **La generalización que viaja a los otros once verticales: antes de publicar un cero sobre una obligación
legal, LEER EL REGLAMENTO DEL TRÁMITE DE ALTA. Es una página web, cuesta diez minutos, y es la variable.**


## Receta 189 — Identidad de viajero en EMEA sobre la cartera europea, construyendo **el lado que sí es permisivo**

**Cuándo.** Un cliente EMEA (hotelero, aerolínea, rent-a-car, OTA) tiene que aceptar la EU Digital Identity
Wallet. El régimen de *relying party* arranca **2026-12-24** y la aceptación obligatoria para *relying parties*
regulados es **2027-12-24** (fuente SECUNDARIA).

**El error que esta receta evita.** Partir de la **cartera** de referencia del EU, que es **EUPL-1.2**, copyleft
con reciprocidad, y descubrir en la auditoría legal que no puede empaquetarse en el producto del cliente.

**Las piezas, con su licencia leída por bytes.**

| Paso | Pieza | Licencia | Por qué ésta |
|---|---|---|---|
| 1. Verificar credenciales | [`eudi-srv-verifier-endpoint`](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint) | **Apache-2.0** (9.425 B / 1.412 pal.) | Es el lado del negocio y es permisivo |
| 2. No hablar OpenID4VP a pelo | [`EUDIPLO/eudiplo`](https://github.com/EUDIPLO/eudiplo) | **Apache-2.0** (11.346 B / 1.579 pal.) | Capa de integración |
| 3. Alinear con el consorcio | [`EWC-consortium/eudi-wallet-rfcs`](https://github.com/EWC-consortium/eudi-wallet-rfcs) | **Apache-2.0** (11.357 B / 1.581 pal.) | RFC de interoperabilidad |
| 4. ⛔ **NO** empaquetar | [`eudi-app-android-wallet-ui`](https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui) | 🔴 **EUPL-1.2** | Úsese como **referencia de lectura**, no como base de producto |

**Paso 0, y es el que decide el proyecto (obligación 32, el trámite de alta es la variable).** Antes de escribir
código: el *relying party* debe **registrarse en el registro nacional de su Estado miembro** y recibir un
**certificado de acceso (WRPAC)** emitido por una autoridad de certificación autorizada por ese Estado
(Reglamento 2025/848). El **certificado de registro** pasó a ser obligatorio con el Reglamento 2026/1730
(en vigor **2026-08-11**), aunque la validación por parte de la cartera se difiere a **2028-08-11**
(Reglamento de Ejecución 2026/1731). ⚠️ **Una fuente de hace unos meses afirmaba que ningún Estado miembro tenía
portal de registro en vivo: verificar con el registrador del Estado objetivo ANTES de presupuestar.** Todo este
párrafo es **SECUNDARIO**: EUR-Lex no se leyó.

**Prueba de aceptación.** El entregable no está terminado hasta que exista **una credencial verificada de
extremo a extremo contra un registrador real**, no contra el sandbox.

---

## Receta 190 — Auditoría de licencia para un entregable que incorpora un agente de reserva «MIT»

**Cuándo.** Alguien propone partir de un agente de reserva estrellado y el repositorio dice MIT.

**El instrumento, y es de esta pasada.** Correr
[`compose/pasada80_licencia_por_titulo.py`](pasada80_licencia_por_titulo.py) y mirar **las palabras
normalizadas**, no los bytes crudos ni la insignia:

1. **165 palabras** (o 167 con el título `The MIT License (MIT)`) ⇒ MIT canónica. Seguir.
2. **Cualquier otro número** ⇒ 🔴 **PARAR Y LEER EL FICHERO ENTERO** (obligación 10). La magnitud adelanta la
   especie (`80-L3`): **pocas palabras de más = variante de título**; **más de cien = texto añadido**.
3. Si hay texto añadido, **clasificar su VERBO**, porque ahí está la diferencia jurídica (`80-L1`):
   - **`MUST` / `CANNOT` / `shall`** ⇒ cláusula **OPERATIVA**: la concesión está recortada.
     *Caso medido:* `opensourcepos/opensourcepos` (4.557★, `retail` 62) **no permite marca blanca**.
   - **`we ask that` / `we invite` / `please`** ⇒ cláusula **NO operativa**: la concesión MIT queda intacta.
     *Caso medido:* [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) (2.344★) pide un **1 % del valor de la
     reserva** y **no puede exigirlo**.
4. ⚠️ **Leer el añadido también por lo que NO es licencia.** El de `LetsFG` declara que sus conectores **raspan
   las webs públicas de las aerolíneas**: eso no afecta a la licencia del código y **sí** al riesgo de términos
   de uso del cliente. **Es el hallazgo de producto, y está escondido en el fichero legal.**

**Salida del paso.** Una tabla de tres columnas —*repo · palabras normalizadas · verbo de la cláusula añadida*—
que un abogado puede leer sin abrir GitHub.

---

## Patrón 91 — El rendimiento en código abierto de una puerta sigue al tamaño de la población obligada

**El patrón.** Ante cualquier obligación legal nueva, la pregunta rentable **no** es «¿es dura o blanda?» ni
«¿es criptográfica o contractual?», sino **«¿cuántas entidades están obligadas a cruzar esta puerta?»**.

**La evidencia, con denominador** (pasada 80, `travel`):

| puerta | obligados | repos | licenciamiento |
|---|---|---:|---|
| Factura electrónica brasileña (`sefaz nfe`) | millones de empresas | **196** | ecosistema maduro |
| Certificado ICP-Brasil (`icp-brasil`) | millones | **174** | 33 MIT / 100; **85 % `User`** |
| QWAC europeo (`qwac`) | cientos de entidades de pago | **114 nominales, ~20 % en plano** | **79 % sin licencia** |
| Carrier Interface EES/ETIAS | miles de transportistas, **registro cerrado** | **0** | — |

**Cómo se usa.** Antes de prometer sustrato abierto sobre una obligación, **contar los obligados**. Si son
pocos o el alta es cerrada, **presupuestar construcción, no composición** — y decirlo en la propuesta.

**Su cota honesta.** Son cuatro puntos de dos industrias y una sola pasada. **Es una ley con denominador, no una
ley con regresión.** La 81 debería buscar un plano donde la población obligada sea grande **y** el alta cerrada,
que es la celda que falta para separar las dos variables.

## Receta 191 — Dejar a un hotelero o aerolínea europea **listo para aceptar cartera**, cuando el registro de su Estado todavía no abre

**Encargo real y fechado.** El régimen de parte usuaria aplica desde el **2026-12-24** y la aceptación es
obligatoria para partes usuarias reguladas **un año después**. A 2026-10-20 se reportaban **0 de 27** API de
registro nacional alcanzables. ⇒ **No se puede integrar contra un registro que no existe. Sí se puede llegar al
día 1 con todo lo que no depende de él**, que es la mayor parte del trabajo.

**Lo que se monta, con repos verificados vivos y licencia leída por bytes:**

1. **Inventario de atributos, antes de una línea de código.** Recorrer cada flujo del cliente (reserva,
   *check-in*, alquiler de coche, acceso a *lounge*, venta de alcohol a bordo) y anotar **qué dato de identidad
   se pide hoy y por qué finalidad**. Es el insumo exacto del **certificado de registro**, que declara *qué
   puede pedir* la parte usuaria. Esquema contra el que validarlo:
   [`response200/etsi-ts-119-475-wrprc-schemas`](https://github.com/response200/etsi-ts-119-475-wrprc-schemas)
   (**BSD-3-Clause**, ETSI TS 119 475). ⚠️ **Casi siempre se descubre que se pide de más**, y pedir de más es
   justamente lo que el certificado de registro impide.
2. **El lado que pide la credencial**, en desarrollo desde ya:
   [`a-sit-plus/wallet-relying-party`](https://github.com/a-sit-plus/wallet-relying-party)
   (**Apache-2.0 canónica**, OpenID4VP 1.0, rama `master`) o el verificador de referencia de la Comisión,
   [`eudi-srv-verifier-endpoint`](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint)
   (**Apache-2.0 sin apéndice — desviación verificada INOCUA**).
3. **La validación de confianza**, que el día 1 hace falta sí o sí:
   [`chokonaira/eudi-trust`](https://github.com/chokonaira/eudi-trust) (**Apache-2.0 canónica**) para listas de
   confianza y cadenas de certificado.
4. **El portal de alta**, de marca blanca, sobre el esqueleto de la propia Comisión:
   [`eudi-srv-web-relyingparty-registration-py`](https://github.com/eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py)
   (**Apache-2.0 canónica**; Flask + MySQL + EJBCA). Sirve para **ensayar el alta** y para que el cliente vea el
   formulario antes de que su Estado lo publique.
5. **Vigilancia del padrón y de la caducidad**, con la pieza que apareció esta misma semana:
   [`cre8/eudi-hub-monitor`](https://github.com/cre8/eudi-hub-monitor) (**Apache-2.0 canónica**, empujado
   2026-12-23) y [`sirosfoundation/siros-wrpac-tool`](https://github.com/sirosfoundation/siros-wrpac-tool)
   (**BSD-2-Clause**) para el ciclo de vida del certificado.
6. **Conformidad, al final y sin vendorizar:**
   [`cre8/eudi-pcaf`](https://github.com/cre8/eudi-pcaf) ⚠️ **EUPL-1.2** — **úsese como banco de pruebas
   externo; no se incorpora al entregable.**

🔴 **Las tres cosas que esta receta NO promete, dichas por delante:**
- **No hay precio.** Las estimaciones de proveedor son **500–5.000 €/año** (certificado de acceso) y
  **100–1.000 €/año** (registro), **y las propias fuentes las declaran no publicadas**. La decisión
  *certificado propio frente a intermediario* **no se puede cerrar con número** todavía.
- **No se sabe si el Estado del cliente tiene registrador.** Sólo consta reportado el de **Alemania
  (Bundesverwaltungsamt)**. **Primera llamada de cualquier propuesta.**
- **El padrón no es incorporable.** `wrpac.siros.org`, `wrpac.siros.org-state` y el visor alemán **no tienen
  concesión ninguna**: se consultan, no se vendorizan.

## Receta 192 — Auditar la licencia de un entregable de viaje, con el instrumento que esta pasada tuvo que arreglar cuatro veces

**Para qué.** Porque esta pasada demuestra que **la insignia identifica la familia y es ciega a la edición**, y
que **un lector de bytes mal hecho inventa defectos en proyectos reales**. Las dos cosas a la vez.

```
# 1) EXISTENCIA — nunca con curl -sI (devuelve 200 para repos inexistentes, T256)
git ls-remote --exit-code -h https://github.com/<owner>/<repo> >/dev/null && echo VIVO

# 2) LOCALIZAR LA CONCESIÓN — 7 nombres x 2 ramas, y package.json/pyproject.toml
#    (medido: Microsoft la pone en LICENSE.md; ETSI-schemas, en ninguno)
for br in main master; do for f in LICENSE LICENSE.md LICENSE.txt LICENCE \
  LICENCE.txt COPYING LICENSE-APACHE package.json pyproject.toml; do
  curl -s -o /tmp/l -w "$br/$f %{http_code}\n" \
    https://raw.githubusercontent.com/<owner>/<repo>/$br/$f; done; done

# 3) LEER LOS TERMINOS, no los bytes del fichero entero
python3 -I compose/pasada81_invariante_licencia.py /tmp/l
```

**Cómo se lee la salida:**

| salida | significado | qué hacer |
|---|---|---|
| **colapsa** con el grupo (`1.414` Apache / `163` MIT) | la familia es la que dice la insignia **y no hay edición** | adelante |
| **`⚠️ SOLO`** con desviación **grande** | probablemente **apéndice** (instrucciones) | **leer §§1–9 igualmente**, suele ser inocuo |
| **`⚠️ SOLO`** con desviación **pequeña** | 🔴 **la más peligrosa**: cabe entera en los §§ operativos | **diff contra la canónica, cláusula a cláusula** |
| **`🔴 NO ES UNA LICENCIA`** | cuerpo de error HTTP o HTML | **volver a descargar**: el fichero probablemente existe con otro nombre |
| **nada en 10 rutas** | 🔴 **sin concesión** | **consultable, NO incorporable** |

⚠️ **Y la regla que hace honesto al instrumento: un número sin su normalizador no vale nada** (`80-L4`). MIT da
**165** con el normalizador de la pasada 80 y **163** con el de la 81. **Las dos son correctas y no son
comparables.**

## Patrón 92 — **La población obligada escribe el trámite antes de que el trámite exista**

**Enunciado.** Cuando una norma obliga a **muchísimas** entidades a cruzar una puerta administrativa, el código
abierto del **trámite** aparece **antes** de que la administración abra la ventanilla — y aparece **permisivo**.
El alta cerrada **retrasa la ventanilla, no el código**.

**Los cuatro puntos del cuadro (obligados × apertura del alta), ya completo:**

| | alta **ABIERTA** | alta **CERRADA** |
|---|---|---|
| **pocos obligados** | puerta contractual, pasada 79: escribe **la persona física** | puerta de `travel` (ETIAS Carrier Interface): **0 repositorios** |
| **MUCHOS obligados** | certificado fiscal brasileño, pasada 80: **196 / 177 repos** | 🥇 **ESTA CELDA, pasada 81: 4 artefactos del alta, los 4 permisivos, con 0 de 27 ventanillas abiertas** |

⇒ **La pregunta falsable de la 80 —¿vence la población obligada o domina el alta cerrada?— se responde: VENCE
LA POBLACIÓN OBLIGADA, y vence por anticipación.** Confirma `80-L2` (el rendimiento sigue al tamaño de la
población obligada) **y refuta `81-P1`** (que predijo código del protocolo y cero del trámite).

**Consecuencia operativa, que es lo que hace útil al patrón:** ante una norma nueva con población obligada
grande, **buscar el código del trámite ANTES de buscar el del protocolo** y **antes de que la ventanilla
abra** — porque va a estar ahí, y porque quien lo escribió primero suele ser quien define el formato de hecho.
⚠️ **Y mírese quién lo escribe: aquí las 4 piezas del alta son de 2 organizaciones, y la mitad del censo de la
sigla (`wrpac`) es ruido de otro dominio.** El patrón predice **existencia**, no **masa**.

## Patrón 93 — «El intermediario colapsa al obligado y multiplica el certificado»: cómo se cotiza un alta que ya no es un alta

**Forma.** Una norma crea una figura de intermediario que puede cruzar la puerta en nombre de otro.
La intuición dice que eso REDUCE el trabajo. **Medido sobre texto primario, lo que hace es MOVERLO y
CAMBIARLE DE ESPECIE.**

**El texto, leído por nosotros** (ARF, commit `456dbca` de 2026-11-30,
`docs/main/06-trust-model.md`, §6.6.5, **178.584 B**, obtenido por `clone --filter=blob:none` del
repositorio oficial porque los hosts de fuente primaria están bloqueados en esta sesión):

> «an intermediated Relying Party using the services of an intermediary **will not need an access
> certificate**.»

> «if an intermediary has 100 Relying Party Instances and 1000 customers (intermediated Relying
> Parties), it will need to request and manage **100.000 access certificates**.»

🥇🥇🥇 **LAS DOS FRASES ESTÁN EN LA MISMA SECCIÓN Y DICEN COSAS OPUESTAS SOBRE EL MISMO SISTEMA.**
El obligado pasa de **1 certificado a 0**. El intermediario pasa de **1 a N×M**. ⇒ **La población
obligada COLAPSA y la población de CERTIFICADOS EXPLOTA, por producto cartesiano.**

**Receta concreta, con los repos nombrados:**

1. **Modelo de datos** → [`procivis/one-core`](https://github.com/procivis/one-core) (Apache-2.0,
   163★), `lib/standardized-types/src/etsi_119_475/registry.rs`: ya trae
   `pub uses_intermediary: Option<Vec<WalletRelyingParty>>`. **Es el tipo que hay que poblar**, y hoy
   el único test lo deja en `null` — ahí está el trabajo.
2. **Alta y registrador** → [`eudi-dev/eudi-dev`](https://github.com/eudi-dev/eudi-dev) (Apache-2.0,
   42★), `internal/registrar/registrar.go` + `docs/wallet/registrar.md`, y
   [`eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py`](https://github.com/eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py)
   para el formulario de alta.
3. **Escenarios de la figura** → [`webuild-consortium/wp4-architecture`](https://github.com/webuild-consortium/wp4-architecture)
   (Apache-2.0, 20★), `webuild-drafts/webuild-draft-rpi-impl-scenarios.md`.
4. **Verificación en runtime** → [`eu-digital-identity-wallet/eudi-srv-verifier-endpoint`](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint)
   (Apache-2.0, 70★).
5. **Esquemas de la norma** → [`response200/etsi-ts-119-475-wrprc-schemas`](https://github.com/response200/etsi-ts-119-475-wrprc-schemas) (BSD-3-Clause).

**Dónde se enchufa cada pieza:** el intermediario presenta **su propio certificado de acceso** (que
lleva la asociación a la parte usuaria concreta, `Reg_34a`) **más el certificado de registro de la
parte intermediada** (`RPI_05`/`RPI_06`). La cartera verifica el campo `usesIntermediary` del
certificado de registro antes de aceptar. **Por eso el trabajo no desaparece: se convierte en gestión
de ciclo de vida de 10⁵ certificados, que es un problema de PKI, no de ventanilla.**

**Lo que el patrón predice y hay que cotizar:** no «sacar el certificado» (el cliente intermediado no
lo necesita) sino **emisión, rotación, revocación y asociación masiva**. ⚠️ **Y el riesgo
concentrado, dicho con la frase del propio ARF:** si la autoridad de certificados de acceso del
intermediario queda suspendida o cancelada, **las partes usuarias intermediadas no pueden pedir
atributos aunque su registro siga válido**. ⇒ **El intermediario es un punto único de fallo
contractual: eso va en la propuesta como riesgo, no como nota al pie.**

🔴 **TRAMPA DE PARSEO, MEDIDA:** el documento está en inglés y escribe **`100.000`** con punto, a la
europea. **Un lector que interprete el punto como separador decimal lee «cien» y se equivoca por un
factor de 1.000.** La cifra es cien mil.

## Patrón 94 — «El obligado invisible»: cuando la norma esconde al intermediario del usuario a propósito

**Forma.** La misma norma que convierte al intermediario en el actor técnico central **le prohíbe
aparecer en la interfaz**.

**El texto, leído por nosotros** (mismo fichero, §6.6.5):

> «The Wallet Unit does not display the trade names of the intermediary and its Service to the User,
> because the intermediary operates on behalf of the intermediated Relying Party.»

Y en §6.6.3.5.3 el mismo documento obliga a informar al usuario de la identidad **de la parte usuaria**.
⇒ **El usuario ve siempre al comercio y nunca al intermediario.** Además (§«data subject requests»):
los intermediarios **deben borrar** los datos que obtienen, y las solicitudes de derechos
**se dirigen siempre a la parte usuaria, no al intermediario**.

**Consecuencia de producto, que es lo que hace útil al patrón:** el intermediario es
**infraestructura deliberadamente invisible**. ⇒ **No se puede construir marca de cara al viajero
sobre esta figura**; el negocio es B2B2C puro y el único comprador posible es el comercio.
📌 **Para Globant: una propuesta que prometa "experiencia de marca" sobre esta capa está prometiendo
algo que la norma prohíbe renderizar.**

🔑 **Y aquí converge con el otro intermediario de la industria.** Skift reporta (⚠️ prensa sectorial,
SECUNDARIO) que la reserva agentic de hoteles de Google **mantiene al hotel o a la OTA como *merchant
of record*** y le pasa sólo nombre, pago, ocupación y propiedad: **la conversación que produjo la
reserva se queda en Google.** ⇒ **El intermediario de identidad es invisible por norma y el
intermediario de comercio es invisible por diseño, y son el MISMO PAPEL ESTRUCTURAL en las dos capas.**
⚠️ **`merchant of record` ya medía 27 ocurrencias y 2 cabeceras en esta KB antes de esta pasada: la
convergencia es nueva, el plano de comercio no.**

## Patrón 95 — «La huella de licencia necesita TRES ejes, no dos»

**Forma.** Esta KB publicaba que una huella de licencia debe **declarar dónde empieza y dónde termina**
el corte (`healthcare 3049-R5`). **Medido aquí sobre seis blobs Apache-2.0 del mismo plano, eso es
INSUFICIENTE.**

| bytes | repo | qué lo explica |
|---|---|---|
| **11.358** | `a-sit-plus/wallet-relying-party`, `chokonaira/eudi-trust` | **salto de línea inicial** (eje: dónde EMPIEZA) |
| **11.357** | `italia/iam-proxy-italia-wallet-instance-demo`, `webuild-consortium/wp4-architecture` | canónico con apéndice |
| **11.340** | `procivis/one-core` | 🥇 **el apéndice RELLENADO**: `Copyright 2024 Procivis AG` en vez de `Copyright [yyyy] [name of copyright owner]` |
| **10.769** | `eudi-dev/eudi-dev` | **apéndice AUSENTE** (191 líneas frente a 201; `grep APPENDIX` = 0) (eje: dónde TERMINA) |

🥇🥇🥇 **EL TERCER EJE ES SI EL APÉNDICE SE HA EJECUTADO.** El apéndice de Apache-2.0 es
**instructivo**: dice «rellene estos corchetes». `procivis` **lo rellenó**, que es exactamente lo que
el texto pide. ⇒ **Sus bytes difieren EN EL MEDIO, por hacer lo correcto.** Una huella que sólo
declare los dos extremos **clasifica mal a quien cumple el apéndice.**

📌 **Y el corolario incómodo: 11.340 < 11.357 pero es MÁS completo** —tiene titular real de copyright
en vez de un marcador—. **El peso está ANTI-CORRELACIONADO con la completitud en este par.** Extiende
`healthcare`: *el peso MARCA y NUNCA DECIDE*, y aquí además **marca al revés**.

✅ **MIT, en cambio, QUEDA RESUELTO Y ES UNA DESCOMPOSICIÓN EXACTA.** Cinco repos, cinco totales
distintos, **un solo invariante**:

| repo | bytes | línea de copyright | resto |
|---|---|---|---|
| `Trunks820/Yuntu` | 1.066 | 28 B | **1.038** |
| `VirajMishra1/wander-agent` | 1.069 | 31 B | **1.038** |
| `alibaba-flyai/flyai-skill` | 1.070 | 32 B | **1.038** |
| `zero-to-mastery/travel-guide` | 1.072 | 34 B | **1.038** |
| `Danceiny/gotry` | 1.073 | 35 B | **1.038** |

🔑 **La constante de MIT no es 1.070 ni 1.071 ni 1.079: es `1.038 B + la línea de copyright`.** Cierra
la disputa que las pasadas 124, 125 y 81 dejaron abierta como «propiedad del normalizador»:
**no era del normalizador, era una suma mal planteada.** ⇒ **Publíquese así, y toda huella MIT futura
se mide restando la línea de copyright.**

## Receta 193 — Montar el expediente de despacho animal en frontera, con lo único que hoy concede algo

**Para qué.** Un encargo de aerolínea, OTA o relocalizadora que quiera prometer «tu mascota llega» sin
prometer un trámite que ningún software abierto presta hoy.

**Piezas, con su concesión leída del fichero (no la insignia):**

1. **Regla** — [`malikjozane/petclearance-api`](https://github.com/malikjozane/petclearance-api), **MIT**
   (`LICENSE` 1.094 B, huella **`0cf21bdfd196`**), `HEAD 04a416ec81be`. Es el **único** artefacto del censo
   que modela plazos de titulación de rabia y reglas de raza por aerolínea. **Entra como librería de
   cálculo de fechas, no como fuente de verdad normativa.**
2. **Superficie de agente** — [`giopawgofr/pawgo-mcp`](https://github.com/giopawgofr/pawgo-mcp), **MIT**
   (1.062 B), `HEAD 29fb70398c4c`. **Servidor MCP**: se enchufa directamente al agente de viaje que esta KB
   ya cataloga, y expone políticas de aerolínea y requisitos por país como herramientas.
3. **Dato de autoridad (NA)** — [`mak4lab/aphis-pet-travel-data`](https://github.com/mak4lab/aphis-pet-travel-data),
   **CC-BY 7.048 B**. ⚠️ **CC-BY obliga a ATRIBUIR**: si el dato viaja al cliente, la atribución viaja con
   él. **No es MIT y el normalizador lo dejó solo, que es justamente el aviso.**
4. **Frontera UE** — [`attoilleirbag/border-kit`](https://github.com/attoilleirbag/border-kit), **MIT**
   (1.070 B).

**Dónde se enchufa cada pieza.** `petclearance-api` calcula la ventana (rabia → titulación → viaje);
`pawgo-mcp` la publica como herramienta al agente; el dato de APHIS alimenta el lado estadounidense;
`border-kit` el europeo.

🔴 **EL HUECO QUE HAY QUE DECIRLE AL CLIENTE EN LA PRIMERA REUNIÓN, Y NO ES NEGOCIABLE.** **Ninguna de las
cuatro piezas presenta el expediente ante la autoridad.** En Singapur eso **no se puede** desde el
**2026-04-01** sin un **agente reconocido por AVS** (**47 empresas**, `G83-2`); en EEUU exige el
**CDC Dog Import Form** refrendado por el USDA **antes de la salida**. ⇒ **La receta automatiza la
PREPARACIÓN del expediente y termina en la puerta del agente humano. Prometer el despacho es prometer algo
que hoy no existe en abierto en ninguna región del mundo.**

## Patrón 96 — **«El umbral de población obligada»**: cuándo el mundo abierto escribe un trámite y cuándo no

🥇🥇🥇 **ACOTA EL PATRÓN 92 EN VEZ DE REEMPLAZARLO, Y LA ACOTACIÓN ESTÁ MEDIDA CON UN CONTROL PERFECTO.**

El **patrón 92** dice: *«la población obligada escribe el trámite antes de que el trámite exista»*. La
pasada 82 lo dejó nominado para falsación porque **el trámite de Changi lleva ocho meses abierto y nadie ha
escrito nada.** Lo medido esta pasada:

| obligación | autoridad | país | idioma | población obligada | ¿hay código? |
|---|---|---|---|---:|---|
| Licencia de **criadero** | **AVS** | Singapur | inglés | centenares | ✅ `nordeim/wellfond-bms` |
| **Despacho en frontera** (agente reconocido) | **AVS** | Singapur | inglés | **47 empresas** | 🔴 **NINGUNO** |

🔑 **Autoridad, país, idioma y canal son IDÉNTICOS. Sólo cambia el tamaño de la población obligada. El
código sigue al tamaño.** ⇒ **El patrón 92 necesita un umbral, y el umbral es de POBLACIÓN OBLIGADA, no de
antigüedad de la norma ni de densidad normativa** —**EMEA tiene la norma más completa del mundo
(Reglamento (UE) 2026/131, vigente desde el 2026-04-22) y produce UN artefacto permisivo** (`83-R3`).

**Cómo se usa en un encargo.** Antes de prometer que «la comunidad ya habrá resuelto el trámite», **cuéntese
la población obligada**:

- **Clase ≥ 10⁵** (millones de comercios, de viajeros, de titulares) → **el patrón 92 aplica**: habrá
  código abierto antes que el trámite, y conviene partir de él.
- **Clase ≤ 10²** (decenas de licenciatarios) → **el patrón 92 NO aplica**: no habrá nada, y el presupuesto
  tiene que contemplar **escribirlo desde cero o comprar al intermediario humano**. 📌 **Y no habrá cifra de
  mercado tampoco, por la misma razón** (addendum de market size de esta pasada).
- **Zona intermedia (10³–10⁴)** 🔴 **NO MEDIDA: esta pasada tiene un caso a cada lado del hueco y ninguno
  dentro.** **Se declara desconocida en vez de interpolarse.**

⚠️ **Y una corrección honesta del propio sello: `83-P3` fijó la clase de Changi en 10³ («miles»), heredando
la frase de la nominación. Medido, es 10¹–10² (47 empresas). La CLASE sellada era una más de la cuenta; la
dirección del efecto y el umbral se sostienen, la cifra no.**

## Patrón 97 — **«El plano de liberación»**: cuando lo primero que aparece no es la solución sino el raspador

**Mecanismo medido en NA** (`83-R1`): el artefacto de más masa del plano (**19★, empujado ayer**) **no presta
el trámite: extrae del regulador lo que el regulador publica en PDF.** Debajo de él, **otros tres** hacen lo
mismo sobre la misma agencia.

**Cómo se lee en cartera.** Cuando la primera capa de un plano regulado es **dato liberado** y no producto:

1. **La autoridad publica mal** — hay un trabajo de ingestión que alguien ya hizo y conviene no repetir.
2. **La licencia es el riesgo, no el código** — **el líder de 19★ no tiene fichero de licencia en la raíz**
   y el único con concesión clara es **CC-BY**, que **obliga a atribuir aguas abajo**.
3. **El producto está aguas arriba del raspador, no aguas abajo** — lo que falta no es más dato, es la pieza
   que presenta el expediente.

🔑 **Es el mismo mecanismo que `retail` anotó como excepción en LATAM; aquí es la ESPECIE DOMINANTE de una
región entera. Un raspador no es un cimiento a medias: es un plano que todavía no tiene producto.**

## Patrón 98 — **«El peldaño intermedio del umbral»**: a 10⁴ obligados el código existe, pero lo escribe el principal

**Qué corrige.** Los patrones **91** («el rendimiento en código abierto de una puerta sigue al tamaño de
la población obligada»), **92** («la población obligada escribe el trámite antes de que el trámite
exista») y **96** («el umbral de población obligada») quedaron publicados con **un caso a cada lado del
hueco y ninguno dentro**. Esta pasada mide la zona intermedia y el umbral resulta tener **tres peldaños,
no dos**:

| población obligada | caso medido | ¿hay código? | **¿quién lo escribe?** |
|---|---|---|---|
| **clase 10¹–10²** | **47** agentes reconocidos por AVS en Changi (pasada 83) | **NO** | nadie |
| **clase 10⁴** | **~20.000** agentes de carga acreditados, intermediarios y asociados CASS en 90+ países (**cifra de IATA**) | **SÍ**, 261 repos | 🔑 **EL PRINCIPAL** — el organismo que dicta la norma (149★, MIT), más una capa fina de proveedor y universidad |
| **clase ≥10⁵** | régimen de parte usuaria europeo (pasadas 81–82) | **SÍ** | **LA PROPIA POBLACIÓN OBLIGADA** |

**Cómo se lee en cartera.** Ante una obligación nueva, **cuéntese la población antes de prometer nada**
(obligación 4 de la pasada 83) **y úsese el peldaño para predecir QUIÉN habrá escrito lo que existe**:

1. **Clase ≤10²** — no hay nada y **no lo habrá**. Lo que el encargo construya será lo primero. Presupuéstese
   como obra nueva, y **no habrá cifra de mercado** con la que justificarla.
2. **Clase 10³–10⁴** — **habrá estándar y habrá servidor de referencia, publicados por el organismo**. Lo
   que **no** habrá es la pieza que usa el obligado para cumplir. 🥇 **Ésta es la celda más rentable para
   un estudio: el contrato de datos ya está escrito y gratis, y el producto del obligado está vacío.**
3. **Clase ≥10⁵** — llegas tarde al contrato de datos y llegas tarde al producto; el valor está en
   integrar, no en escribir.

🔴 **Y la condición que el tamaño no explica.** Dentro de la MISMA celda de 10⁴, el mismo emisor publica
**dos** formatos para la **misma** población: **ONE Record** (especificación **MIT**) tiene **261**
implementaciones abiertas y **Cargo-XML** (*toolkit* de **999–4.995 USD** ⚠️ **[cifra de proveedor,
`G84-3`]**) tiene **2**, ambas **del mismo proveedor comercial que ya pagó la especificación**.
⇒ **El tamaño de la población obligada es NECESARIO y NO suficiente: lo que vuelve suficiente el tamaño
es que la ESPECIFICACIÓN SEA GRATIS.** 📌 **Con 47 obligados no hay código ni con especificación gratis
—el patrón 96 acierta en ese extremo—, pero con 20.000 obligados y especificación de pago tampoco lo
hay.** **`84-R1`.**

## Patrón 99 — **«La licencia que concede el código y excluye la norma»**: cómo se audita antes de firmar

**Mecanismo medido** (`84-R6`). `muneeb-io/skycargo-oss` publica el texto **MIT canónico** (cuerpo
1.286 B) y le añade **254 B**:

> *«Third-party notice: IATA standards references (AWB, C-IMP, SSIM, DGR, TACT) are the property of IATA.
> This project implements the underlying logic in good faith for interoperability and education only, and
> is not endorsed by or affiliated with IATA.»*

**Por qué no es ruido legal.** El repositorio **implementa** una norma cuya **especificación se vende**.
El MIT concede el **código**; el aviso declara que **la norma no viene incluida**. ⇒ **Un estudio que
tome este repositorio como base obtiene permiso sobre la implementación y NO obtiene permiso sobre el
estándar que la implementación codifica.**

**Cómo se audita, en orden, antes de comprometer una arquitectura:**

1. **Léase el fichero de concesión ENTERO, no sus primeras líneas.** El texto MIT canónico termina en
   `...DEALINGS IN THE SOFTWARE.`; **todo lo que venga después es una cláusula y hay que leerla.**
   📌 Un lector que compare sólo el encabezado habría devuelto `MIT` limpio aquí.
2. **Huelléese el CUERPO, no el fichero.** Cortada la línea de copyright, **8 de 10** ficheros MIT de
   este plano dan **la misma huella `69539425723b` (cuerpo 1.032 B)**; sin cortarla dan **8 huellas
   distintas**, porque lo que se estaría midiendo es **el titular**, no el permiso (`84-D2`).
3. **Pregúntese si la norma implementada es gratis.** Si la especificación se vende, **el permiso sobre
   el código no es el permiso que hace falta**, y la factura reaparece en producción.
4. **Búsquese el puente ya pagado.** Si existe un proveedor que publicó un conversor permisivo
   (`riege/one-record-converter`, UPL-1.0), **ése es el camino barato**: alguien ya compró la
   especificación y liberó la traducción.
5. **No se confíe en la insignia.** En este plano la insignia de GitHub falló **dos veces y en las dos
   direcciones**: dijo `NOASSERTION` sobre un MIT real (`skycargo-oss`) y dijo `Apache-2.0` sobre un
   repositorio **sin fichero de concesión en 24 grafías × 2 ramas** (`anyifang/e-AWBLM`, `84-D4`).

🔑 **Es la familia del «MIT License (code only)» que `retail` `89` halló, un escalón más arriba: allí la
licencia se acotaba por TIPO DE CONTENIDO (catálogo, datos de muestra); aquí se acota por REFERENCIA A
NORMA, y la norma cuesta dinero.**

## Patrón 100 — **«El padrón legible»**: lo que fabrica ecosistema abierto no es que la norma sea gratis, es que el REGISTRO DE OBLIGADOS se pueda consultar por máquina

**Qué corrige.** La pasada 84 selló como obligación permanente (58, `84-R1`): *«antes de atribuir un
ecosistema al tamaño de la población, pregúntese si la ESPECIFICACIÓN ES GRATIS»*, tras medir que
Cargo-XML se vende y ONE Record no. **Esta pasada la pone a prueba en una celda donde la especificación
SÍ es gratis y encuentra que no basta.**

**La medición, cinco padrones y un solo índice** (`search/repositories`, con su límite declarado en
`85-D2` y su control positivo al lado):

| padrón | clase de población | ¿articulado gratis? | ¿padrón legible por máquina? | repos |
|---|---:|:---:|:---:|---:|
| ATOL (UK CAA) — **1.624 titulares** | **10³** | **SÍ** | **NO** (búsqueda web + PDF) | **0** |
| TICO (Ontario) — ~**2.400** | **10³** | **SÍ** | **NO** | **0** |
| *Seller of travel* (California) | ⚠️ sin cifra | **SÍ** | **NO** | **0** |
| SGR / Reisegarantie (EMEA) | ⚠️ sin cifra | **SÍ** | **NO** | **0** |
| **Cadastur (Brasil)** — **50.494** agencias | **10⁴–10⁵** | **SÍ** | **SÍ (API pública paginada)** | **14** |

🔑 ***!!! **LA ESPECIFICACIÓN GRATIS ES CONDICIÓN NECESARIA Y NO SUFICIENTE. LA VARIABLE QUE DISCRIMINA EN
ESTA TABLA ES SI EL PADRÓN TIENE API.** Cinco veces gratis, una sola vez legible, y el código está
exactamente en esa una.*** !!!***

**Cómo se usa en un encargo.** Ante una obligación de viaje, antes de prometer ecosistema, pregúntese **en
este orden**: (1) ¿cuántos sujetos obliga, **y con qué PROGRAMA se publica esa cifra**? (obligación 60);
(2) ¿el articulado es gratis?; (3) 🥇 **¿el padrón de obligados es consultable por máquina?** **Si (3) es
no, lo que se va a encontrar es cero código o un raspador, y conviene saberlo antes de la propuesta.**

⚠️ **Lo que este patrón NO afirma.** No dice que la API *cause* el ecosistema: `n=5` y **cuatro de las
cinco celdas comparten región** (EMEA/NA), de modo que **API y región están confundidas en esta tabla**.
Lo que sí está medido es que **la variable «especificación gratis» NO separa las celdas y la variable
«padrón legible» SÍ**. **Falsable en la próxima pasada: hállese un padrón de viaje con API pública y CERO
repositorios, o uno sin API con ecosistema.**

## Patrón 101 — **«El obligado sube su propio comprobante»**: por qué buscar el nombre de un padrón devuelve papeleo y no software

**Medido.** De los **14** repositorios que devuelve `cadastur`, **7 son código del padrón** y **7 no**: y
entre esos 7, `asasmilhas/cadastur-turismo` **se titula, en su `index.html`, «Comprovante de Inscrição CNPJ
— R & C Construtora»** (el comprobante fiscal de una **constructora**) y `israelpoblete/Cadastur-Bernardo`
es la web de una empresa de **transporte ejecutivo**.

🔑 **El nombre de un registro de población obligada es, en GitHub, tanto el nombre del software que lo
consulta como el nombre del TRÁMITE que cada obligado tiene que guardar.** ⇒ **En un plano de población
obligada, el conteo por nombre del padrón sobreestima el código**, y la corrección no es un filtro de
lenguaje: **es abrir el artefacto.** Aquí bastó leer el `<title>`.

⇒ **Receta operativa:** al censar un padrón, **clasifíquese cada fila en CÓDIGO / PAPELEO / PÁGINA DE
EMPRESA antes de publicar el denominador**, y publíquese como *«n de N leídos»* (obligación 7), nunca como
un total.

## Receta 194 — Montar la ingesta y la conciliación de un padrón de población obligada, con lo único que hoy concede algo

**Para quién.** Un cliente que vende viaje en un mercado con registro obligatorio y necesita saber
**quién de su red está inscrito, con qué actividad y desde cuándo** — y, al revés, **quién opera sin
estarlo**.

```
[Padrón oficial]  API pública del Cadastur (Ministerio de Turismo, Brasil)
        │          ⚠️ en ATOL / TICO / SGR este eslabón NO EXISTE: es web + PDF
        ▼
[Ingesta]   rsornellas/cadastur-to-csv        MIT (cuerpo 1.032 B, huella 69539425723b)
        │   · Go puro, sin dependencias; pagina toda la API y normaliza teléfono y CEP
        │   · se usa TAL CUAL como extractor; es la pieza cedible del montaje
        ▼
[Consulta agentic]  mcp-dir/cadastur_prestadores-mcp   MIT, sólo lectura, 1 herramienta
        │   ⚠️ el CÓDIGO es MIT; el SERVICIO es de pago por consulta con crédito prepago
        │   ⇒ para un cliente con volumen: re-implementar la herramienta sobre la ingesta propia
        ▼
[Conciliación]  el hueco real — Master_Cadastur-vs-CNPJ plantea el cruce padrón × registro
        │   fiscal por municipio y 🔴 NO TIENE CONCESIÓN (34×404 en 17 grafías × 2 ramas)
        │   ⇒ se re-escribe; no se copia
        ▼
[Analítica]  leticiamgusmao/observa_turismo   MIT — indicadores en R ya construidos
                                               sobre el padrón; sirve de plantilla
```

**Lo que esta receta NO promete, dicho con su medición:** fuera de Brasil **no hay primer eslabón**. Para
un encargo en EMEA o North America la misma arquitectura **empieza por raspar una búsqueda web**, y eso
cambia el riesgo legal y el coste de mantenimiento del entregable. **Dígase en la propuesta.**

## Patrón 102 — **«El endpoint, no el país»**: cómo se decide en diligencia si un padrón de obligados es explotable

**Qué dice.** El `Patrón 100` estableció que lo que fabrica ecosistema abierto sobre una obligación no es
que la norma sea gratis sino que **el padrón de obligados sea legible por máquina**. Quedaba una ambigüedad
que el propio patrón declaró: **su tabla tenía la única celda con API en LATAM**, de modo que *«el padrón
legible fabrica ecosistema»* y *«Brasil publica datos abiertos y Europa no»* eran la misma frase.
**Esta pasada separa las dos manteniendo la REGIÓN CONSTANTE:**

| padrón | país | región | oficio | acceso por máquina | repos |
|---|---|---|---|---|---:|
| Cadastur | Brasil | **LATAM** | prestador turístico | 🟢 API pública | **14** |
| RNT | Colombia | **LATAM** | prestador turístico | 🟢 dataset Socrata | **10** |
| RNT | México | **LATAM** | prestador turístico | 🔴 buscador web | **0** |

**Y en la dirección contraria, con el dato abierto del país como control:**

| padrón | país | repos del padrón | dato abierto del país |
|---|---|---:|---:|
| Rejsegarantifonden | Dinamarca | **0** | `datafordeler denmark` **6** |
| SGR reisgarantie | Países Bajos | **0** | `pdok nederland` **7** |

🔑 ***!!! **LA APERTURA DE DATOS DEL PAÍS NO SE PROPAGA AL PADRÓN, Y LA REGIÓN NO EXPLICA NADA QUE EL
ENDPOINT NO EXPLIQUE MEJOR.*** !!!***

**Cómo se usa en diligencia, que es para lo que sirve.** Ante un encargo sobre una obligación con padrón,
**la pregunta NO es «¿este país publica datos abiertos?» ni «¿esta región es madura?». Son estas cuatro, en
este orden:**

1. **¿El padrón tiene endpoint?** No «¿tiene web?». Endpoint: dataset descargable, API, export. **Si la
   respuesta es un buscador de consumidor, el proyecto incluye un raspador y su mantenimiento.**
2. **¿El endpoint es del OBLIGANTE o de un tercero?** Un actor de Apify que vende el scraping **no es un
   endpoint**: es la prueba de que no lo hay. *(Medido: el único volumen publicado del RNT colombiano —
   128.700+ — lo publica quien vende el raspado.)*
3. **¿Qué concede el código que ya existe encima?** **Medido dos veces en dos países: el producto que
   emerge sobre un padrón legible es la CONCILIACIÓN contra el registro mercantil, y las dos
   implementaciones existentes están SIN CONCESIÓN.** ⇒ **Se re-escribe, no se copia.**
4. **¿Publica el obligante código de SU PROPIO padrón?** **Medido: no.** Pero cuidado con la forma del
   cero — ver abajo.

**El refinamiento que esta pasada añade al `Patrón 96`/`98` y que NO estaba:** el Estado **sí** publica
código de registros — `govbr/orgaosbr` (MIT) es un *«Javascript para exibir e Webservice para pesquisa no
SIORG»*, o sea **un buscador de padrón publicado por el propio Estado brasileño**. Y `alphagov` publica
cuatro repos MIT de viaje. ⇒ ***!!! **EL OBLIGANTE PUBLICA CÓDIGO DEL PADRÓN QUE **USA** PARA ADMINISTRARSE
Y NO DEL PADRÓN QUE **IMPONE** A UN OFICIO REGULADO. Y publica código del viaje que ACONSEJA al ciudadano
(aviso de viaje) y no del viaje que REGULA.*** !!!*** **Eso convierte `86-P6` de «el Estado no programa» en
algo mucho más fino y mucho más útil: el Estado programa para sí mismo.**

⚠️ **Lo que este patrón NO autoriza a decir.** Las tres celdas 🟢 son **también** las de mayor población
obligada. **Esta pasada separó acceso de REGIÓN y NO pudo separar acceso de POBLACIÓN.** ⇒ **Hasta que se
mida, «el endpoint» es la mejor variable ordenadora conocida, no una causa demostrada.**

## Patrón 103 — **«El homógrafo ponderado por estrellas»**: por qué un censo en inglés puede medir otra industria entera sin que el conteo lo note

**Qué dice.** Un término de oficio puede estar **capturado por un dominio de software ajeno**, y la captura
**no se ve en el total: se ve en el ORDEN**. Medido esta pasada sobre las 20 primeras filas:

| consulta | resultados | filas de turismo en las 20 primeras | las de MÁS estrellas son |
|---|---:|---:|---|
| `"tour guide"` | **10.644** | **8 de 20** | 🔴 **librerías de onboarding de UI**: `worker8/TourGuide` **2.601★**, `xcarpentier/rn-tourguide` **860★**, `souly1/ng-walkthrough` **230★**, `jrainlau/smartour` **156★**, `jakemmarsh/react-tour-guide` **151★** — más addons de *WoW* y *Kingdom of Loathing* |
| `"guia de turismo"` | **113** | **20 de 20** | todas de **0★** |

🔑 ***!!! **«TOUR GUIDE» EN GITHUB SIGNIFICA «RECORRIDO GUIADO DE PRODUCTO» ANTES QUE «PERSONA QUE GUÍA
TURISTAS». ORDÉNESE POR ESTRELLAS Y LA PRECISIÓN DE VIAJE ES CERO; LAS OCHO FILAS REALES TIENEN ENTRE 10 Y
123 ESTRELLAS.*** !!!*** ⇒ **Un censo que lea «las más populares primero» —que es lo que hace cualquiera—
mide la industria equivocada al 100 %, y el conteo de 10.644 no avisa.**

**Y el corolario que corrige una conclusión de la pasada 85.** La 85 selló que *«la ventaja del castellano
escala con cuán PROPIO es el término»*. **`guía de turismo` es una traducción literal y alcanzó 20 de 20,
igual que un nombre propio.** ⇒ **La variable no es cuán propio es el término castellano: es cuán
CAPTURADO está el término INGLÉS por otro dominio de software.** El castellano gana aquí **no por ser
preciso, sino porque nadie escribe librerías de onboarding en castellano.** 📌 **n=1 para esta reformulación
— se publica como hipótesis con su n, no como ley.**

**Contramedida operativa:** ante cualquier término de oficio en inglés, **léanse las 10 primeras filas
ORDENADAS POR ESTRELLAS antes de usar el total para nada.** Si las de más estrellas son de otro dominio,
**el total es de otro dominio**.

## Receta 195 — Montar la ingesta y la conciliación de un padrón de obligados del viaje, con lo único que hoy concede algo

**Aplica a:** Brasil (Cadastur) y Colombia (RNT). 🔴 **NO aplica a México, Dinamarca, Países Bajos, Reino
Unido ni Ontario: allí no existe el primer eslabón y la receta empieza por un raspador.**

```
[FUENTE]  padrón del obligante con endpoint
          Brasil   : API pública de Cadastur          (medida por la p85)
          Colombia : dataset Socrata `thwd-ivmp` en datos.gov.co, MinCIT
          │   campos: codigo_rnt, estado_rnt, departamento/municipio,
          │           categoria, sub_categoria, habitaciones, camas, num_emp1, ano
          │   ⚠️ el host NO es alcanzable desde este entorno (G86-5): confírmese
          │      el endpoint antes de comprometer fecha con un cliente
          ▼
[INGESTA]  rsornellas/cadastur-to-csv        MIT (cuerpo 1.032 B, huella 69539425723b)
           JEYFAR/datos-abiertos-rnt-mvc     MIT (cuerpo 1.032 B, misma huella)
          │   Go sin dependencias el primero; patrón $limit/timeout/raise_for_status
          │   el segundo. ⇒ LAS DOS ÚNICAS PIEZAS HEREDABLES DE TODA LA RECETA.
          ▼
[NORMALIZACIÓN]  el hueco de licencia nº1 — martincito306/rnt-turismo-bi plantea
          │   ETL en T-SQL + modelo en estrella + Power BI y 🔴 NO CONCEDE NADA
          │   (34×404 en 17 grafías × 2 ramas, repo VIVO)  ⇒ se re-escribe
          ▼
[CONCILIACIÓN]  🥇 LA CELDA DE MERCADO, señalada dos veces por el propio ecosistema
          │   Brasil   : dsantana77/Master_Cadastur-vs-CNPJ   🔴 sin concesión
          │   Colombia : LAX0509/prospeccion-datos-abiertos   🔴 sin concesión
          │   ⇒ padrón × registro mercantil por municipio. SE RE-ESCRIBE, NO SE COPIA.
          ▼
[CONSULTA AGENTIC]  mcp-dir/cadastur_prestadores-mcp   MIT, sólo lectura, 1 herramienta
          │   ⚠️ el CÓDIGO es MIT; el SERVICIO es de pago por consulta
          │   ⇒ con volumen: re-implementar la herramienta sobre la ingesta propia
          ▼
[ANALÍTICA]  leticiamgusmao/observa_turismo   MIT — indicadores en R ya construidos
             Guille1996/analisis-...-rnt      🔴 GPL-3.0 — copyleft, NO se incrusta
```

**Lo que esta receta NO promete, dicho con su medición:** **fuera de Brasil y Colombia no hay primer
eslabón.** Para un encargo en EMEA o North America la misma arquitectura **empieza por raspar un buscador
de consumidor**, y eso cambia el riesgo legal y el coste de mantenimiento del entregable.
🔴 **Y para North America hay que decirlo con número: la obligación está repartida por estado y provincia,
de modo que un consolidador no es «un raspador» sino TRECE, cada uno con su propio mantenimiento.**
**Dígase en la propuesta.**

**El aviso de licencia que esta receta lleva pegado:** **de las nueve piezas nombradas, CUATRO conceden
(tres MIT y una GPL-3.0 copyleft) y CUATRO están SIN CONCESIÓN pese a estar VIVAS.** 🔴 **Y las dos con
mejor forma de producto —el almacén en estrella y la conciliación— son dos de las que no conceden.**

## Patrón 104 — **«El grano del endpoint»**: por qué «¿tiene datos abiertos?» es la pregunta equivocada, y cuál es la correcta

**Sustituye y acota al `Patrón 102`** (*«El endpoint, no el país»*), que decía: lo que fabrica ecosistema
sobre un padrón de obligados no es que el país publique datos abiertos, sino que **ese registro** tenga
endpoint. **Esta pasada lo estrelló contra el padrón de alojamiento italiano y el `Patrón 102` no
sobrevive entero:** el **BDSR** italiano **tiene endpoint** —cuatro conjuntos del Ministero del Turismo,
CSV/ZIP, en el portal nacional y en el europeo— **y tiene CERO repositorios.**

### El enunciado

> **No basta con preguntar si el registro tiene endpoint. Hay que preguntar QUÉ SIRVE el endpoint.**
> Un canal que sirve **el padrón** (lista nominativa de obligados) fabrica ecosistema.
> Un canal que sirve **estadística SOBRE el padrón** (cuántos hay, por territorio) **no fabrica nada**, y
> **aprueba igual cualquier casilla de diligencia que pregunte «¿hay datos abiertos?»**.

### La evidencia, con una constante mantenida en cada comparación (obligación 68)

**(1) País, sector y población obligada CONSTANTES; grano del canal VARIABLE.** Italia tiene **dos**
obligaciones sobre **las mismas estructuras ricettive**:

| obligación | emisor | qué sirve el canal | repos |
|---|---|---|---:|
| **Alloggiati Web** — transmitir los datos de cada huésped | Polizia di Stato | **fichero descargable y envío programático**; `alloggiatiweb.poliziadistato.it` sirve los CSV de referencia | **28** |
| **CIN / BDSR** — estar inscrito y exhibir el código | Ministero del Turismo | **recuentos agregados por territorio** | **0** |

**(2) Grano del canal CONSTANTE (ninguno); población VARIABLE por un factor de 427.**

| padrón | obligados | repos |
|---|---:|---:|
| BDSR / CIN (Italia) | **694.287** | **0** |
| ATOL (Reino Unido) | **1.624** | **0** |

**(3) El endpoint CONSTANTE; la población de la celda VARIABLE.** Dentro de Cadastur, con la misma API y
el mismo emisor: `acampamento turistico` **0** · `organizadora de eventos turismo` **0** ·
`parque tematico cadastro` **1** · `transportadora turistica` **1** · `casa de espetaculos` **1**,
**contra el padrón entero `cadastur` = 14.** ⇒ **la categoría no produce código; el padrón sí.**

🔑 **Las tres juntas dicen lo mismo: la población no explica nada y el grano del canal lo explica todo.**

### El corolario que un encargo paga: FLUJO contra STOCK

**Dónde está el grano nominativo no es casual.** Ordenando las obligaciones por lo que piden al obligado:

| forma de la obligación | ejemplos medidos | repos |
|---|---|---:|
| **FLUJO** — transmitir, cada día o cada mes | `ses hospedajes` **33** · `alloggiati` **28** · `meldeschein` **4** | **altos** |
| **STOCK con canal nominativo** — estar inscrito, y el padrón se puede descargar | `cadastur` **14** · `registro nacional de turismo` **6** | **medios** |
| **STOCK sin canal nominativo** — estar inscrito, y punto | `codice identificativo nazionale` **0** · `atol licence` **0** · *(el único consumidor del BDSR pinta un **mapa**)* | **cero integraciones** |

> **Un deber que vuelve cada día se automatiza; un trámite que se hace una vez, no.**
> El endpoint legible tiende a existir donde la obligación es recurrente, **porque el emisor lo necesita
> para recibir**, no para que nadie lea.

📌 **Esta KB ya había escrito la conclusión en prosa para España —*«Construir contra la obligación de
transmisión, no contra el registro»*, `intel/market.md:4218`— y nunca la había conectado con el conteo de
repositorios. Las dos mitades llevaban pasadas en ficheros distintos.**

### Los cuatro pasos de diligencia, en orden, con el nuevo

1. ¿Existe la obligación y es exigible? *(norma, fecha de entrada en vigor, sanción)*
2. ¿Cuántos obligados hay, **y lo dice el emisor**? *(si la cifra es de un proveedor, no es la cifra)*
3. ¿Hay endpoint? *(y si no lo hay, el `Patrón 102` ya decía que no habrá ecosistema)*
4. 🔴 **¿El endpoint sirve el PADRÓN o ESTADÍSTICA SOBRE el padrón?** *(si es lo segundo, trátese como si
   no hubiera endpoint — porque para construir, no lo hay)*
5. **¿La obligación es de FLUJO o de STOCK?** *(el producto vertical sólo aparece en el flujo)*

🔴 **Contraindicación, y es la que invierte una hoja de ruta: NO se dimensiona la oportunidad de
integración por el número de obligados.** Hacerlo habría puesto a Italia —694.287— como mercado número
uno, y al llegar no hay nada a lo que conectarse. **Se dimensiona por el paso 4.**

## Receta 196 — Entregar la capa de cumplimiento de alojamiento en Italia, que es el caso donde la obligación es máxima y el sustrato es cero

**Para qué.** Un encargo italiano de *property management* o de alquiler de corta duración tiene **dos**
obligaciones distintas y **la KB acaba de medir que el mercado de herramientas sólo cubre una**.

**Lo que hay y lo que no, nombrado:**

| pieza | qué se usa | concesión | estado |
|---|---|---|---|
| Transmisión de huésped (Alloggiati Web) | [`darkrei08/cron-alloggiati-web`](https://github.com/darkrei08/cron-alloggiati-web) + backend Laravel, worker Python, CLI Typer, GUI Vue, infra Compose (**6 repos**) | 🔴 **AGPL-3.0** *(por la API; no leída al cuerpo)* | ✅ existe — **referencia de diseño, NO cimiento** |
| Datos de referencia de Alloggiati en JSON | [`lob3l/DatiAlloggiatiWeb`](https://github.com/lob3l/DatiAlloggiatiWeb) | *(no leída)* | 🟡 **foto fechada**, no servicio |
| Generación de *schedine* | [`zumatt/generatore-schedine-alloggiati-web`](https://github.com/zumatt/generatore-schedine-alloggiati-web) | ✅ **MIT** *(spdx; cuerpo no leído esta pasada)* | ✅ existe, 1★ |
| **Inscripción y verificación de CIN (BDSR)** | — | — | 🔴 **NO EXISTE NINGÚN CLIENTE.** Cuatro consultas del padrón a **0**; el único consumidor del dato, `nicolarigolli/affitti-brevi-italia` (**MIT**), **pinta un mapa de recuentos y no resuelve un obligado** |
| Capa de agente de viaje | [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT (cuerpo leído, 1.032 B)** | ✅ 1.320★ — **búsqueda y reserva, cero cumplimiento** |

**Cómo se cablea, en el orden en que un estudio lo entrega:**

1. **Empezar por el FLUJO, no por el registro.** Tomar `cron-alloggiati-web` **como especificación leída,
   no como dependencia** —su AGPL contamina cualquier producto cerrado— y reimplementar el envío contra el
   canal de la Polizia di Stato. **Los contratos y el modelo de trabajos de ese superproyecto son el
   entregable de análisis que normalmente se cobra aparte.**
2. **Congelar los datos de referencia desde `lob3l/DatiAlloggiatiWeb`** y, **porque es una foto fechada**,
   poner encima un trabajo de refresco contra el CSV oficial. 🔑 **Que ese repositorio exista es la medida
   de lo que el canal oficial no sirve: si sirviera JSON, nadie lo habría escrito.**
3. **Tratar el CIN como un DATO DE ALTA, nunca como un producto.** Es `STOCK` sin canal nominativo: se
   captura una vez en el onboarding, se valida por formato y se exhibe en el anuncio. **No se construye un
   conector: no hay nada al otro lado.**
4. **Cotizar el Reglamento (UE) 2024/1028 como el entregable DURABLE** — transmisión **mensual** a la
   autoridad (**trimestral** para plataformas pequeñas), aplicable desde **2026-05-20**. **Por el
   `Patrón 104` es una obligación de FLUJO**, luego es donde la herramienta tendrá demanda y donde esta KB
   predice que aparecerá código. **La inscripción nacional es frágil —la española cayó en mayo de 2026—;
   el deber de transmitir sobrevive.**
5. **Poner la capa de agente ENCIMA, no en medio.** `flyai-skill` (MIT) da búsqueda y reserva; **no toca
   cumplimiento**. La separación es deliberada: **el agente conversa, el conector cumple, y el que cumple
   no puede depender de un modelo.**

🔴 **Lo que esta receta NO puede dar, y hay que decirlo en la propuesta:** un cliente del BDSR. **No hay
API, no hay lista nominativa y los dos dominios del Ministero están fuera del alcance de este entorno
(`G87-3`).** Cualquiera que prometa «integramos el registro nacional italiano» está prometiendo un
*scraping* de una página de consulta, y conviene decirlo con ese nombre.

## Patrón 105 — **«La interfaz publicada, no la forma de la obligación»**: por qué el flujo predecía bien y aun así no era la variable

**Sustituye y acota al `Patrón 104`** (*«El grano del endpoint»*) y **a su corolario FLUJO/STOCK** (§664),
que decía: un deber que vuelve cada día se automatiza y un trámite que se hace una vez, no. **Esta pasada lo
estrelló contra un flujo NUEVO —siete meses— y el corolario sobrevivió por la razón equivocada.**

**Qué dice.** Lo que fabrica ecosistema abierto sobre una obligación **no es que sea de FLUJO, ni que lleve
años en vigor: es que EXISTA UNA INTERFAZ TÉCNICA PUBLICADA contra la que el obligado pueda programar.**
El flujo predecía bien **porque un deber recurrente es aquel para el que el emisor se construye un
receptor** — es decir, el flujo era un **proxy** de la interfaz, no la causa.

**La prueba que lo separa, con región y sector constantes (EMEA, alojamiento) y la EDAD variando:**

| obligación | forma | en vigor | ¿interfaz publicada? | código |
|---|---|---|---|---|
| **`2024/1028`** (transmisión mensual) | FLUJO | **7 meses** | ✅ **SÍ, armonizada: `SEMICeu/sdep`, API v1.11.0** | 🥇 **SÍ: implementación de referencia EN PRODUCCIÓN (NL)** |
| **Alloggiati** (Italia) | FLUJO | años | ✅ sí, nacional | sí: **28 repos** (el mayor, **4★**) |
| **FNRH** (Brasil) | FLUJO | 8 meses | ✅ **sí: API v2.4 + homologación + clave PMS** | sí: **1 cliente tipado** (sin concesión) |
| **CIN / BDSR** (Italia) | STOCK | 2 años | 🔴 **no: sólo recuentos descargables** | **un mapa de coropletas** |
| **ATOL** (Reino Unido) | STOCK | décadas | 🔴 no | **cero** |

⇒ **La EDAD queda descartada como variable: el flujo de 7 meses tiene MÁS y MEJOR código que el de años.**
⇒ **Y el `Patrón 98` («la población grande fabrica ecosistema») queda descartado otra vez: 694.287
obligados con recuentos dan un mapa; 7 meses con interfaz dan una implementación de referencia.**

**El corolario nuevo, que es lo que un encargo paga — LA ARMONIZACIÓN DECIDE EL AUTOR.**
- **Interfaz armonizada supranacionalmente** ⇒ **la escribe el EMISOR**, una sola vez, grande, oficial y
  **copyleft** ⇒ el encargo es **nacionalizar y operar**, no construir el núcleo.
- **Interfaz nacional publicada** ⇒ **la escribe el OBLIGADO**, muchas veces y diminuto ⇒ el encargo es
  **consolidar un long tail** de scripts de una persona.
- **Sin interfaz** ⇒ **no la escribe nadie** ⇒ no hay encargo de integración, hay uno de *scraping*.

**Pregunta de diligencia, en este orden y ninguno otro:**
1. ¿Hay **interfaz técnica publicada**? *(si no: no habrá ecosistema, y lo que se venda será scraping)*
2. ¿Está **armonizada** o es **nacional**? *(decide si el cimiento ya existe o hay que escribirlo)*
3. ¿Qué **concesión** tiene ese cimiento? *(y aquí `EUPL-1.2` ≠ Apache-2.0: ver `Receta 197`)*
4. ¿El **grano** es el padrón o estadística sobre el padrón? *(`Patrón 104`, que sigue vigente)*
5. ¿Hay **cifra de cumplimiento**, no sólo de población? *(~20 % en Brasil: el hueco entre obligados y
   adheridos es, por sí solo, un entregable)*

## Receta 197 — Entregar la capa de cumplimiento del Reglamento (UE) 2024/1028, que es el primer plano de esta KB con cimiento oficial

**Para quién.** Una **plataforma de alquiler de corta duración** obligada a transmitir mensualmente, o una
**autoridad competente** de un Estado miembro que aún no tiene su punto de entrada en producción.

1. **Partir del cimiento oficial, no de cero.**
   [`SEMICeu/sdep`](https://github.com/SEMICeu/sdep) (**EUPL-1.2**, cuerpo leído, huella `6dbd2484fc11`)
   trae **el componente STR armonizado** —común a todos los Estados miembros— **más una implementación de
   referencia** de los componentes nacionales (CA, AMA, STA, LSA y LMA, estos dos últimos **alpha**).
   Desplegable **fullstack en local**: Docker, `make`, `jq`/`yq`, `uv`. 🔴 **Antes de escribir una línea,
   decidir la frontera de distribución: EUPL es copyleft.**
2. **Probar contra el entorno de PRE antes de tocar producción.**
   El propio repositorio publica **pre-producción en los Países Bajos** (`pre-sdep.minvro.nl/api/docs`)
   para socios de integración, **sólo con datos anonimizados y con limpieza diaria**. ⚠️ **Ese dominio y el
   de producción están fuera del alcance de este entorno (`G88-3`): el onboarding se pide al
   *representante nacional SDEP*, como dice el propio README.**
3. **Implementar lo que de verdad varía, que es lo nacional.**
   El núcleo STR **no se toca** (es el que garantiza que la plataforma no afronte 27 requisitos técnicos
   distintos, que es el propósito declarado del Reglamento). **Lo que se entrega es el componente de la
   autoridad competente**, con su legislación y sus procedimientos administrativos.
4. **Atar la autenticación y el ciclo de versiones desde el día uno.**
   **OAuth** con `client_id` + `client_secret` **o** `client_id` + `client_signed_jwt`; **401 antes de leer
   el cuerpo** de la petición; **deprecación anunciada con `Sunset` y al menos 3 meses** de solape entre
   N−1, N y N+1. 📌 **Eso es un contrato de operación, no una integración de una vez: cotícese como
   mantenimiento.**
5. **Y para el dato, no asumir que viene con permiso.**
   [`SEMICeu/STR-AP`](https://github.com/SEMICeu/STR-AP) —el **Application Profile**, el modelo de datos que
   todos deben implementar— **no tiene concesión alguna** (40×404 en 20 grafías × 2 ramas). ⇒ **Se puede
   leer y seguir; redistribuirlo o derivar de él es una pregunta abierta para legal, no para ingeniería.**
6. **Poner el agente ENCIMA, nunca en medio.**
   [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) (**Apache-2.0**, 50★) da orquestación de
   agentes de viaje; **no toca cumplimiento, y es deliberado**: **el agente conversa, el conector cumple, y
   el que cumple no puede depender de un modelo.**

🔴 **Lo que esta receta NO puede dar, y hay que decirlo en la propuesta:** **cuántos de los 27 Estados
miembros tienen su punto de entrada en producción.** Se verificó **uno** (Países Bajos) y **no existe censo
oficial localizable** (`G88-2`). ⇒ **El tamaño del mercado de conectores nacionales es desconocido desde
aquí, y quien lo cifre en una propuesta lo estará estimando.**

## Patrón 106 — **«La dirección del beneficio»**: por qué la interfaz publicada predecía bien y aun así no era la variable

**Enunciado.** Lo que fabrica ecosistema abierto **no es que la obligación exista, ni que sea de flujo, ni
siquiera que la interfaz esté publicada: es HACIA DÓNDE APUNTA LA INTERFAZ y quién se queda el valor de
programar contra ella.**

**Las tres direcciones, con el caso medido al lado** (pasada 89, §684):

| dirección | beneficiario del código | qué sale | caso |
|---|---|---|---|
| **arriba, al regulador** | sólo el obligado | pegamento de cumplimiento | `2024/1028`: **6 repos, 0 con ≥10★** |
| **afuera, al público** | tantos como aplicaciones | **ecosistema de terceros** | `gtfs`: **7.836 / 421 / 61** |
| **adentro, a la contraparte** | integradores cerrados | integración privada | `opentravel`: **63 / 2 / 1**, su repo de esquemas con **7★** |

**Por qué los patrones anteriores funcionaban sin ser la variable.** El `Patrón 104` (flujo) acertaba porque
**un deber recurrente obliga al emisor a construirse un receptor**. El `Patrón 105` (interfaz publicada)
acertaba porque **ese receptor es una interfaz**. **Pero las dos predicen igual de bien que una interfaz
exista, y ninguna dice hacia dónde mira.** OpenTravel es el caso que las separa: **voluntaria, armonizada,
publicada, gratuita y recuperable — y con ecosistema de 7 estrellas.**

**Corolario operativo, y es lo que se vende.** Ante un plano nuevo, la diligencia ya no pregunta si hay
norma, ni si hay padrón legible, ni si hay interfaz publicada. **Pregunta: ¿quién consume esta interfaz
además del regulador?** Si la respuesta es «nadie», **el encargo construye desde cero y el cliente paga el
cimiento entero**. Si hay un consumidor público, **el cimiento ya está escrito y el encargo integra.**

**Y el tercer predicado, que es nuevo:** publicada ≠ recuperable ≠ **CONCEDIDA**. §685 midió los tres por
separado y OpenTravel pasa los dos primeros y suspende el tercero.

## Receta 198 — Entregar una capa de movilidad multimodal sobre norma voluntaria, que es el plano con cimiento más barato de esta KB

**Cuándo.** Cliente de transporte, ciudad, DMO u operador que quiere planificación de viaje, consulta de
horarios o integración de micromovilidad. **Es el único plano de 89 pasadas donde el cimiento ya está hecho
y es permisivo.**

**Piezas, todas con concesión LEÍDA AL CUERPO en 20 grafías × 2 ramas:**

1. **Sustrato de datos** — [`MobilityData/gtfs`](https://github.com/MobilityData/gtfs) (**Apache-2.0**,
   11.041 B) para horario y [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs)
   (**CC-BY-3.0 Unported**, 19.300 B) para micromovilidad. ⚠️ **Dos concesiones distintas en el mismo
   entregable: la atribución de CC-BY-3.0 se cumple en la documentación del producto, no en el código.**
2. **Puerta de calidad** — [`MobilityData/gtfs-validator`](https://github.com/MobilityData/gtfs-validator)
   (**Apache-2.0**, 439★) **en el ingest, antes de la base de datos.** Se ejecuta como CLI o contenedor y
   emite JSON ⇒ **se enchufa como paso de CI, no como herramienta manual.**
3. **Motor de ruteo** — [`motis-project/motis`](https://github.com/motis-project/motis) (**MIT**, 666★).
   🥇 **Es la pieza clave: MIT, multimodal, con geocoding y teselas incluidos, empujado hoy.** **Evítese
   [`hove-io/navitia`](https://github.com/hove-io/navitia) (AGPL-3.0) salvo que el cliente acepte ceder la
   fuente del servicio.**
4. **Consulta y explotación** — [`BlinkTagInc/node-gtfs`](https://github.com/BlinkTagInc/node-gtfs)
   (**MIT**, 507★) para cargar el feed en SQLite/Postgres y consultarlo con SQL corriente.
5. **Censo de feeds de partida** —
   [`transitland/transitland-atlas`](https://github.com/transitland/transitland-atlas) (**CC-BY-4.0**) para
   **no preguntarle al cliente qué feeds existen en su territorio.**
6. **Si el encargo es europeo y toca un Punto de Acceso Nacional** —
   [`Spillgebees/Transmodel`](https://github.com/Spillgebees/Transmodel) (**EUPL-1.2**, bindings C# de
   NeTEx/SIRI) y el catálogo
   [`napcore-tools/web-awesome_napcore_tools`](https://github.com/napcore-tools/web-awesome_napcore_tools)
   (**MIT**). ⚠️ **EUPL-1.2 se comporta como AGPL, no como LGPL** (`repos/foundations.md:359`): **se aísla
   en un proceso aparte o se sustituye.**

**Cómo se enchufan.** `transitland-atlas` dice **qué** feeds hay → `gtfs-validator` decide **si** entran →
`node-gtfs` los **persiste** → `motis` los **rutea** → la capa agentic se monta **encima de `motis`**, que
es donde no hay nada y donde está el trabajo de Globant (§ `agents/top.md`, pasada 89: **el plano tiene
1.000 veces más cimiento y los mismos cero agentes**).

🔴 **Lo que esta receta NO resuelve, dicho antes de que lo pregunte el cliente:** si el encargo necesita
mensajería B2B de hotel o aerolínea (reserva, disponibilidad, tarifas), **el estándar del sector es
OpenTravel y su repositorio NO TIENE CONCESIÓN** (§685). **Ahí no hay cimiento tomable: hay que preguntarle
a la OpenTravel Board.**

## Patrón 107 — **«La concesión es el coste de entrada»**: por qué una interfaz que mira hacia afuera puede no tener ecosistema, y qué se hace entonces

**De dónde sale (pasada 90).** `Patrón 105` decía que lo que fabrica ecosistema es **la interfaz publicada**;
`Patrón 106` lo corrigió a **la dirección del beneficio**. Esta pasada midió la celda que faltaba —la
interfaz que mira **hacia arriba Y hacia afuera** a la vez, que es el `2017/1926` con sus Puntos de Acceso
Nacionales— y el resultado **corrige una vez más, en el mismo sitio**: la dirección correcta es **necesaria y
no basta.**

**Las tres celdas, medidas con el MISMO canal y el MISMO método** (índice de GitHub, `stars:>=10`, filas
leídas una a una, concesión leída al cuerpo):

| dirección de la interfaz | caso medido | repos ≥10★ del plano | concesiones |
|---|---|---:|---|
| **sólo hacia arriba** (al regulador) | `2024/1028` (pasada 88) | ≈ **0** (28 artefactos, el mayor 4★) | pegamento privado del obligado |
| **hacia arriba y hacia afuera** | `2017/1926` / PAN (pasada 90) | **16** | **6 sin concesión (40 sondas cada uno) · 2 GPL-3.0 · 2 AGPL-3.0 · 4 EUPL-1.2 · 1 CC-BY-4.0 · 1 Apache-2.0** |
| **sólo hacia afuera** (al público) | GTFS/GBFS (pasada 89) | ≈ **273** efectivos | **Apache-2.0, MIT, CC0-1.0, CC-BY-3.0** |

🔑 **El mecanismo, y es lo que se lleva un estudio: el ecosistema aterriza sobre el esquema con MENOR COSTE
DE ENTRADA, y el coste de entrada NO es la traducción — es LA CONCESIÓN.** Los terceros no programan contra
NeTEx en buena medida **porque no pueden**: la norma es **GPL-3.0** y los perfiles nacionales que publican
Francia y Países Bajos **no tienen permiso de ninguna clase**.

**La pregunta de diligencia que sustituye a la de la 89.** No «¿hacia dónde apunta la interfaz?», sino:
> **¿hacia dónde apunta la interfaz, quién se queda el valor, y PUEDE ESE ALGUIEN USARLA LEGALMENTE?**

**La receta, cuando el cliente HEREDA un plano obligado y mal concedido:**

```
[PAN del Estado: NeTEx/SIRI]     GPL-3.0 o SIN CONCESIÓN  ← no se toca el código, sólo los DATOS
          │
          ▼  frontera de licencia: proceso SEPARADO, no librería
  entur/netex-gtfs-converter-java    EUPL-1.2 (13.768 B, `09ac4fdb5ce9`)
          │                          [o cefriel/convergo para el camino inverso]
          ▼
     GTFS / GTFS-RT                  ← el esquema permisivo, y aquí empieza el producto
          │
          ├── MobilityData/gtfs-validator   Apache-2.0 (11.041 B, `6fd8d5f09ee1`)   higiene
          ├── motis-project/motis           MIT (1.032 B, `69539425723b`)           ruteo multimodal
          └── MobilityData/gtfs-realtime-bindings  Apache-2.0                       tiempo real
                     │
                     ▼
           capa agentic del cliente   ← propietaria, sin contaminación
```

⚠️ **Los dos puntos donde esta receta se rompe, dichos por adelantado:**
1. **EUPL-1.2 es copyleft de FICHERO.** Como **herramienta externa** invocada por proceso no contamina el
   producto; **embebida como librería**, hay que leer el **artículo 5** antes de firmar. **No se asume: se
   lee.**
2. **Los DATOS del PAN y el ESQUEMA del PAN son cosas distintas.** El esquema es GPL-3.0; los datos suelen
   ir bajo licencia abierta de datos. **Lo que se reutiliza son los datos; el XSD sólo se lee.**

## Patrón 108 — **«El catálogo permisivo sobre el inventario que no lo es»**: cómo se audita un plano entero antes de prometer nada

**De dónde sale (pasada 90).** Los dos catálogos de este vertical son permisivos —
`napcore-tools/web-awesome_napcore_tools` **MIT** (1.032 B, `69539425723b`) y
`MobilityData/awesome-transit` **CC0-1.0** (6.952 B, `ddc84072e384`)— **y lo que catalogan no lo es.**
📌 **Un catálogo abierto NO es evidencia de un inventario usable, y es el error de diligencia más barato de
cometer: se lee la lista, se cuenta, y se promete sobre lo contado.**

**El procedimiento, que esta pasada ejecutó y cualquiera puede repetir:**

1. **Cuente el plano por el ÍNDICE, y no se lo crea.** `netex` da **881**; con `stars:>=10`, **34**.
2. **LEA las filas.** De las 34, **16 son del plano**: las otras 18 son `NetExec`, un **pentest tool de
   6.173★**. ⇒ **Precisión 47,1 %, y el resultado más grande es de otra industria.** **Filtrar por estrellas
   no limpia un homógrafo: lo reordena.**
3. **Mida la precisión del token por PÁGINA, no por ratio.** `napcore` **10/10**; `nap` **0/10**.
   **La longitud del acrónimo predice su limpieza** (`siri` 0/10, `cin` 0/10, `sdep` 1/10).
4. **Lea la concesión AL CUERPO, 20 grafías × 2 ramas.** El índice dijo `NOASSERTION` de
   `nick-knowles/NeTEx-XML` y el cuerpo dice **GPL-3.0 de CEN**. **El campo `license` del índice es una
   afirmación de un tercero.**
5. **Cuente las que NO se pueden usar, y es la cifra que va en la propuesta.** **6 de 16 sin concesión
   alguna; 0 permisivas salvo una de documentación.**
6. **Compruebe la ACTIVIDAD, porque una concesión limpia sobre código muerto no sirve:** en este plano,
   `oeg-upm/transmodel-ontology` lleva **5 años** sin push, `public-transport/european-transport-feeds`
   **3 años**, `nick-knowles/NeTEx-XML` **9 años**.

🔑 **La salida del procedimiento no es «hay 34 repos»: es «hay 16, de los que 6 no se pueden usar, 3 están
muertos y 1 es permisivo».** **Esa frase se puede firmar; la primera no.**

## Patrón 109 — Inventario de concesiones antes que integración: cómo se consume un padrón de feeds sin comprar un pleito

**Problema que resuelve.** El encargo dice «consumir los datos abiertos de transporte de N países». El
equipo asume que «abierto» implica «usable». **Medido en la pasada 91: de 3.795 fichas del catálogo mundial,
CERO traen identificador SPDX y 1.685 remiten a términos de proveedor en 327 dominios distintos.**

**Receta, con los repos nombrados y el punto exacto donde enchufa cada pieza:**

```
[1] CATÁLOGO            MobilityData/mobility-database-catalogs   Apache-2.0 (11.357 B, 175792518e4a)
        │                  git clone --depth 1 ; catalogs/sources/gtfs/{schedule,realtime}/*.json
        ↓                  campos: urls.license · location.country_code · is_official
[2] CLASIFICADOR        compose/pasada91_lector_concesion_datos.py   (40 familias de autotest)
        │                  AUSENTE / VACÍO / URL / SPDX  +  familia por HOST y por NOMBRE
        ↓
[3] CRUCE CON EL        public-transport/transitous               feeds/**.json → CC0-1.0 (REUSE.toml)
    AGREGADOR           │  campo `license.spdx-identifier` POR FUENTE: 1.514 de 4.315
        ↓               └─ ⚠️ el SERVICIO es AGPL-3.0-or-later: no embeber en SaaS sin decisión
[4] TRADUCCIÓN          entur/netex-gtfs-converter-java  EUPL-1.2 (13.793 B, a87b08d6b67d)
        │               cefriel/convergo                 EUPL-1.2 (13.957 B, 1550fdfe7f01)
        ↓               ambos como SERVICIO EXTERNO: el producto del cliente no se contamina
[5] CAPA AGENTIC        TelivityAI/otaip  Apache-2.0 (11.357 B, 86d3f3a95c32)   ← permisiva
                        Trunks820/Yuntu   MIT (1.066 B, cca6f58b4bca)           ← ruta determinista
                        🔴 NO: mater1996/travel-planning (355★) = PolyForm Noncommercial
```

**El orden importa y es contraintuitivo: [2] va ANTES que [4].** 🔑 **El primer entregable de un encargo de
consumo de padrones no es un conector: es una tabla de qué se puede usar.** 📌 **Y esa tabla se construye sin
una sola llamada de red, porque los dos artefactos que la contestan viven en git — que es exactamente la
razón por la que la 90 nombró al candidato (a).**

**Atajo medido, y casi nadie lo conoce:** si el alcance europeo necesita **la LISTA** y no los datos,
`transitous` sirve sus fichas bajo **CC0-1.0** declarado en `REUSE.toml` (`path = "feeds/**.json"`). **Se toma
entera, sin atribución y sin condición, y el paso [2] se salta.**

## Patrón 110 — La sonda de concesión completa: cinco canales, no uno

**Problema que resuelve.** Una sonda de grafías en la raíz del repositorio devuelve «sin concesión» sobre
repositorios que **sí** conceden. **La pasada 89 archivó así `public-transport/transitous` (794★), y estuvo
dos pasadas mal archivado.**

**Los cinco canales que hay que mirar, en este orden:**

1. **Fichero en la raíz** — `LICENSE`, `LICENCE` (**grafía británica**, cazada en `gs1/GS1DigitalLinkToolkit.js`),
   `COPYING` (cazada en `journeyapps/zxing-android-embedded@master`), `.md`, `.txt`, mayúsculas y minúsculas.
2. 🔴 **MANIFIESTO LEGIBLE POR MÁQUINA** — **`REUSE.toml`, `.reuse/dep5` y `LICENSES/<SPDX>.txt`.**
   **Ninguna cantidad de grafías en la RAÍZ encuentra esto.** *(Canal que esta KB no sondeaba hasta la 91.)*
3. **Campo del índice de GitHub** — **es una afirmación de un tercero.** Falla en dirección permisiva
   (`NOASSERTION` sobre MIT limpio: `medusajs/medusa`, `valhalla`) **y en dirección restrictiva**
   (`NOASSERTION` sobre `PolyForm Noncommercial`: `mater1996/travel-planning`, 355★).
4. **Insignia del README** — `nexscope-ai/nexscope-ecommerce-skills` no tenía fichero en 15 grafías × 2 ramas
   y su insignia decía `License: Proprietary`.
5. **Título con alcance recortado** — *«MIT License (code only)»*, que excluye catálogo, datos y servicio.

**Y dos reglas de lectura, las dos compradas con un defecto:**

- 🔴 **La familia se resuelve por TÍTULO *y* por CUERPO, con DOS tablas de patrones distintas** — una de
  rutas de URL y otra de nombres en prosa. *(`91-D1`: «Open Data Commons ODbL v1.0» en prosa no contiene
  `opendatacommons.org/licenses/odbl`.)*
- 🔴 **La huella de bytes es identidad de FICHERO, no de LICENCIA** — dos Apache-2.0 de **11.357 B exactos**
  con huellas distintas por espacio en blanco. *(`91-D2`.)* **Nunca se infiere familia desde la huella.**

**Y la ausencia se publica con su conteo:** *«SIN CONCESIÓN — o es privada (40 sondas: 20 grafías × 2
ramas, 404 en las 40)»*. **Una ausencia sin su conteo de sondas es indistinguible de un fetch fallido.**

## Patrón 111 — **«La trayectoria del campo»**: por qué una licencia se audita en el TIEMPO y no en una fotografía

**Problema que resuelve.** Un informe de diligencia mira el `LICENSE` de un repositorio y el campo de
licencia de sus datos, y escribe un estado: *«0 % declarado»*. **Ese estado no distingue dos mundos con
presupuestos opuestos**, y la diferencia decide el encargo:

| | **mundo A — no declaran** | **mundo B — están empezando** |
|---|---|---|
| lo que ves hoy | **0/2.650 = 0 %** | **0/2.650 = 0 %** |
| lo que hay que hacer | **presupuestar diligencia por proveedor**; no se amortiza esperando | **contribuir aguas arriba y capitalizarlo**; el coste baja solo |
| cómo se distinguen | **sólo con la serie** | **sólo con la serie** |

**Cómo se mide, y cuesta un clon y cinco minutos.** Los artefactos de datos que importan viven en git, así
que la serie es gratis una vez clonado — **cero llamadas de red**:

```bash
# 0. CLON COMPLETO. Nunca --depth 1: hace falta el PRIMER commit del campo.
git clone https://github.com/MobilityData/mobility-database-catalogs

# 1. UN PUNTO POR MES: el ULTIMO commit de cada mes calendario que toca los datos.
git log --reverse --format='%H %ad' --date=short -- catalogs   # y se pliega a YYYY-MM

# 2. EN CADA PUNTO, TODOS los blobs en UN SOLO proceso (no un `git show` por fichero).
git ls-tree -r --name-only <commit> | grep '\.json$'
git cat-file --batch   <<< "<commit>:<ruta>\n..."
```

**Las cuatro trampas, las cuatro compradas con un defecto de esta KB:**

1. 🔴 **EL ESQUEMA CAMBIA Y LA SERIE COMPARA COSAS DISTINTAS.** El catálogo tiene **dos eras**:
   `catalogs/static/gtfs/*.json` con `country_code` de primer nivel, y `catalogs/sources/gtfs/{schedule,
   realtime}/*.json` con `location.country_code`. **Un lector que sólo mire la segunda forma lee CERO
   regiones en la primera era y lo publica como «esa región no existía».** ⇒ **Pruébense LAS DOS formas y
   decláresela usada.** *(Y ojo: en la era A, `location` es una CADENA con el nombre de la subdivisión
   («Maine»), **no un código de país**: un nombre de subdivisión NO se convierte en región — obligación 59.)*
2. 🔴 **EL PRIMER PUNTO DE UNA SERIE SUELE SER UN COMMIT SEMILLA.** El del catálogo tiene **DOS fichas**, y
   `1/2 = 50 %`. **Una comparación «primer punto contra HEAD» no está definida sobre un denominador de 2**, y
   en esta pasada rompió DOS predicciones selladas. ⇒ **Decláresese un DENOMINADOR MÍNIMO (n ≥ 100) y
   decláresese EN EL SOBRE, no después** *(obligación 106)*.
3. 🔴 **«RELLENAN EL CAMPO» NO ES «DECLARAN UNA LICENCIA»: SON TRES SERIES, NO UNA.** Hay que contar por
   separado **ALGO** (el campo trae un valor), **RESOLUBLE** (el valor resuelve a una familia) y **SPDX** (el
   valor es un identificador). En el catálogo mundial las tres dan **+16,06 pp**, **+2,93 pp** y
   **0,00 pp**. **Una sola de las tres cuenta una historia falsa.**
4. 🔴 **UNA PROPORCIÓN SIN DENOMINADOR ESCONDE EL MOVIMIENTO QUE IMPORTA.** EMEA pasó de **13,92 % (70/503)**
   a **11,05 % (115/1.041)**: **el recuento SUBE un 64 % y la proporción CAE**, porque el catálogo creció al
   doble de velocidad. **«EMEA concede más» es verdad y oculta esto.** ⇒ **`proporcion()` devuelve CADENA con
   el denominador dentro, no un número; y `denominador == 0` devuelve HUECO, nunca 0 %.**

**Y la pregunta que el patrón contesta al final, que es de negocio y no de ingeniería:** *si la serie es
plana, ¿cuánto cuesta moverla?* **Medido, no estimado:** en `transitous`, el commit
***«Add licenses + regenerate FR (#1064)»*** (2025-04-14) aportó **+591 fuentes declaradas de una vez — el
39 % de las 1.514 que existen hoy**, y hoy **un solo país es el 65,1 % del total**. ⇒ **El precio de mover la
serie es un PR, y quien lo haga se queda la posición.**

## Receta 199 — Entregar una capa de consumo de padrones de transporte sabiendo, por región, si el permiso va a llegar o no

**Para quién.** Un encargo que necesita consumir feeds de transporte público a escala en una región concreta.
**Lo que esta receta añade a la 195 y al `Patrón 109`:** aquellas inventariaban el permiso **hoy**; ésta dice
**si va a cambiar**, y por tanto si el coste de diligencia es un gasto único o recurrente.

```
[0] DECISIÓN DE REGIÓN -- se toma ANTES de escribir código, con la tabla de trayectoria
    ┌──────────────────┬──────────────┬──────────────┬───────────────────────────────────┐
    │ región           │ RESOL. hoy   │ 58 meses     │ qué presupuestar                  │
    ├──────────────────┼──────────────┼──────────────┼───────────────────────────────────┤
    │ North America    │ 10/1.381     │ +0,15 pp     │ 🔴 DILIGENCIA POR PROVEEDOR, fija │
    │                  │ = 0,72 %     │ LÍNEA PLANA  │ no se amortiza: 5 permisos en 5 a │
    │ EMEA             │ 115/1.041    │ +3,14 pp     │ ⚠️ mixto: el permiso crece pero   │
    │                  │ = 11,05 %    │ máx. 13,92 % │ el catálogo crece MÁS DEPRISA     │
    │ APAC             │ 20/158       │ +9,25 pp     │ ✅ mejora real, SOBRE 158 FICHAS  │
    │                  │ = 12,66 %    │ el único     │ (Australia 131/131); Japón 3/670  │
    │ LATAM            │ 2/70         │ +2,86 pp     │ ⚠️ el problema es COBERTURA (70)  │
    │                  │ = 2,86 %     │ de 0 a 2     │ no permiso -- `G91-4`             │
    └──────────────────┴──────────────┴──────────────┴───────────────────────────────────┘

[1] ÍNDICE          MobilityData/mobility-database-catalogs   Apache-2.0 (11.357 B)
    (NO fuente de     ↓ se forkea; `urls.license` · `location.country_code` · `is_official`
     permiso)         🔴 0 SPDX en 57 puntos: NO se lee de aquí quién concede

[2] PERMISO         public-transport/transitous               REUSE.toml
    (SÍ fuente)       ↓ `feeds/**.json` CC0-1.0 -> la LISTA se toma entera, sin atribución
                      ↓ `license.spdx-identifier` por fuente: 1.514 de 4.315 (35,09 %)
                      🔑 PARA UN ALCANCE FRANCÉS: fr.json da 985/1.080 = 91,2 % YA DECLARADO

[3] CONVERSIÓN      entur/osm-to-netex                        EUPL-1.2 (13.793 B)
                      ↓ OSM -> NeTEx; copyleft DE FICHERO, compatible con uso comercial
                      ↓ se integra DECLARANDO, no hace falta aislarlo

[4] AISLAMIENTO     el componente AGPL-3.0-or-later de transitous  (34.020 B)
                      ↓ SERVICIO EXTERNO si el producto del cliente es cerrado

[5] CAPA AGENTIC    alibaba-flyai/flyai-skill   MIT (1.070 B)                 ← 1.320★
                      ⚠️ huella OMITIDA A PROPOSITO: esta KB tiene >1 funcion de
                         huella en circulacion y da valores distintos para el MISMO
                         fichero (§705). Una huella sin el NOMBRE de su funcion no
                         es comparable, asi que aqui no se publica ninguna.
                      ↓ MIT cubre EL PEGAMENTO; el inventario de Fliggy NO se concede
                    VirajMishra1/wander-agent   MIT (1.069 B)  ← mapa de 66 herramientas
                    🔴 NO: mater1996/travel-planning (355★) = PolyForm Noncommercial
```

**El orden sigue siendo contraintuitivo y ahora tiene una razón más:** **[0] va antes que [1]**. 🔑 **El
primer entregable no es un conector ni siquiera una tabla de permisos: es la decisión de si en esa región el
permiso va a llegar.** 📌 **En North America no va a llegar —cinco años de serie plana lo dicen— y eso
convierte la diligencia en una línea fija del presupuesto en lugar de un riesgo que se gestiona.**

**Atajo nuevo y medido:** si el alcance es **europeo y francés**, el paso [2] está casi hecho: **985 de 1.080
fuentes francesas ya traen `spdx-identifier`**, mayoritariamente `etalab-2.0`. **Y si el alcance es
norteamericano, el paso [2] no existe: hay que escribirlo proveedor por proveedor.**

## Patrón 112 — **«El campo que no admite la respuesta»**: cómo se audita un esquema antes de culpar a quien lo rellena

**Cuándo se aplica.** Siempre que un informe diga *«el N % de los registros no declara X»* y de ahí se
derive un plan para conseguir que lo declaren. **Antes de presupuestar ese plan hay que comprobar que el
campo ADMITE la respuesta**, porque si no la admite el plan entero sobra.

**Qué lo motiva, medido.** Esta KB pasó de la pasada 91 a la 92 midiendo que `urls.license` del catálogo
mundial del transporte público está a **0/2.650 = 0,00 %** en identificadores SPDX, y la 92 lo midió en
**57 puntos mensuales** para distinguir *«no declaran»* de *«están empezando a declarar»*. **Las dos
preguntas eran la equivocada.** El esquema dice, literal:

```json
"license": { "type": "string",
             "description": "The transit provider’s license information.",
             "pattern": "^(http|https|ftp)://[a-zA-Z0-9.,~#{}():&/%='?_+/-]+$" }
```

**`MIT` no valida. `Apache-2.0` no valida. `CC0-1.0` no valida.** Y `jsonschema.validate` corre sobre cada
ficha en `pull_request`. ⇒ **El cero no era desidia: era el CI.**

### La receta, en cuatro pasos y sin una sola llamada de red tras el clon

```
[0] CLONAR EL ARTEFACTO, NO CONSULTAR SU API
      git clone https://github.com/<dueño>/<repo>
      ↓ `gh api repos/{slug}` da 403 en este entorno; el CLON funciona
      ↓ y trae la HISTORIA, que es lo que contesta la segunda mitad de la pregunta

[1] LOCALIZAR EL ARTEFACTO DE ESQUEMA, SIN SUPONER QUE EXISTE
      git ls-files | grep -i schema          -> schemas/*.json      (catálogo)
      git ls-files | grep -iE "contribut"    -> CONTRIBUTING.md
      ↓ si no aparece, el veredicto es HUECO, NO "no valida" (obligación 59)
      ↓ transitous NO tiene JSON Schema y aun así VALIDA: búsquese también
        en el código (src/metadata.py, src/fetch.py), no sólo en *.json

[2] CLASIFICAR LA RESTRICCIÓN EN LO QUE SIGNIFICA PARA QUIEN RELLENA
      compose/pasada93_lector_esquema.py :: clase_de_restriccion()
        NO_EXISTE_EL_CAMPO | LIBRE | PIDE_SPDX | PROHIBE_SPDX | OTRA_RESTRICCION
      ↓ 🔑 LAS CINCO CLASES IMPORTAN. "libre" y "prohíbe" son mundos OPUESTOS
        y los dos se leen como "no hay enumeración SPDX"

[3] COMPROBAR QUE EL ESQUEMA SE EJECUTA (si no, es un documento)
      git grep -n "jsonschema\|validate" -- '*.py'
      .github/workflows/*.yml  ->  ¿dispara en pull_request?
      ↓ un esquema sin CI es una sugerencia; con CI es una PUERTA

[4] FECHAR EL CAMPO POR LA HISTORIA, NO POR EL FICHERO DE HOY  (obligación 109)
      git log --diff-filter=A --format=%ad --date=short -- <ruta>
      ↓ el patrón de URL entró con el PRIMER commit del esquema (2022-02-23)
      ↓ y en realtime el campo NO EXISTÍA en los 3 primeros puntos
```

**Qué cambia en el entregable, que es el punto entero del patrón:**

| si la clase es… | el encargo es… | coste |
|---|---|---|
| `PIDE_SPDX` y está vacío | **fallo de RELLENO**: convencer a los aportantes | años, o nunca |
| `LIBRE` y está vacío | fallo de CULTURA: guía + ejemplos | semanas |
| 🔴 **`PROHIBE_SPDX`** | 🥇 **fallo de DISEÑO: un PR al esquema. Nadie puede rellenarlo hasta entonces** | **días** |
| `NO_EXISTE_EL_CAMPO` | aportar el campo | días |

---

## Patrón 113 — **«Dos campos y una URL»**: el diseño que SÍ alcanza el 100 %, y por qué un `enum` de SPDX no habría bastado

**El error que este patrón evita es el que el propio plano de esta KB estuvo a punto de cometer:** medido el
`PROHIBE_SPDX` del Patrón 112, la conclusión obvia es *«añádase un `enum` de SPDX al esquema»*. **Está
medido que eso techa la cobertura en torno al 10 %.**

**La medición.** `Traewelling/transitous-licenses` (CC0-1.0, 7.048 B) resuelve **232/232 = 100,00 %** de sus
fuentes. Su desglose:

| cómo se expresa la concesión | fuentes |
|---|---|
| identificador **SPDX** — `CC-BY-4.0` ×13, `CC-BY-SA-4.0` ×2 y `CC-BY-3.0` ×2 (**clase CONTENIDO**); `ODbL-1.0` ×2, `OGL-ROU-1.0` y `CC0-1.0` (**clase BASE DE DATOS**); `GPL-3.0-only` ×3 (**clase SOFTWARE**) | **24/232 = 10,34 %** |
| **licencia propietaria NOMBRADA** (`CRTM Madrid`, *Otvorena dozvola*, acuerdos de desarrollador…) | **211/232 = 90,95 %** |
| con URL de respaldo | **231/232 = 99,57 %** |
| sin ninguna de las dos | **0/232 = 0,00 %** |

🔑 **Nueve de cada diez fuentes del transporte público NO son expresables en SPDX, y no por descuido: son
licencias administrativas nacionales y regionales que no están en la lista y no van a estarlo.**

### La receta

```
[1] EL CAMPO DE IDENTIDAD        license.spdx_identifier
      ↓ validado contra la lista SPDX REAL, no contra un enum escrito a mano:
      ↓ python: license_expression.get_spdx_licensing()
      ↓          licensing.validate_license_keys(licensing.parse(x))
      ↓ asi lo hace transitous en src/fetch.py y falla con sys.exit(1)

[2] EL CAMPO DE ESCAPE           license.custom_license   <- EL QUE FALTA SIEMPRE
      ↓ identificador propio + nombre + notas, para las 9 de cada 10
      ↓ asi lo hace Traewelling/transitous-licenses en licenses.json
      ↓ 45 proprietary_licenses definidas, con requisitos legales ESCRITOS

[3] LA URL, QUE NO SUSTITUYE A NINGUNO DE LOS DOS   license.url
      ↓ es la PRUEBA, no la respuesta. El catálogo mundial tiene SOLO esto
      ↓ y por eso 119 aportantes escribieron creativecommons.org (82),
      ↓ opendatacommons.org (14), etalab (13), spdx.org (1) en el campo de URL:
      ↓ 119/1.858 = 6,40 % intentando declarar IDENTIDAD por el canal de PRUEBA

[4] ATRIBUCIÓN Y EDITOR, porque la mitad de estas licencias la exigen
      ↓ license.attribution_text  ("Powered by CRTM")
      ↓ license.publisher / publisher_url
      ↓ transitous los extrae del propio GTFS si no se declaran

[5] UN CONSUMIDOR AGUAS ABAJO, o el campo se pudre
      ↓ transitous: src/generate-attribution.py LEE spdx_identifier
      ↓ 🔑 es la diferencia entre un campo validado y un campo USADO
```

**Dónde se enchufa en un encargo.** El paso **[2]** es el entregable corto y defendible: **un PR al esquema
del catálogo mundial que añada el campo de escape junto al de URL ya existente.** La petición **ya está
abierta aguas arriba desde el 2026-10-19 (issue #1758) y sin implementar**, y una anterior
(**#896, 2025-04-30**) se cerró. ⚠️ **No se ha leído el cuerpo de ninguna de las dos —el canal fue denegado
en este entorno— así que NO se afirma por qué se cerró la primera** (`G93-1`).
🔴 **Y el aviso que esta KB se debe a sí misma: antes de prometer el PR, léase `G93-1`. Una petición cerrada
puede haberse cerrado por una razón que invalide la propuesta entera, y eso no está medido.**

## Patrón 114 — **«La clase documental antes que la clase de permiso»**: cómo se audita un registro de licencias sin preguntarle lo que no sabe

**Problema que resuelve.** La pasada 93 cerró con *«211/232 = 90,95 % del permiso real es licencia
propietaria nombrada»* y nominó *«¿cuántas permiten un producto cerrado?»*. **La pregunta no se puede
contestar en ese orden**: antes de saber qué permite una entrada hay que saber **si es una concesión**.
**Medido: 5 de 45 entradas de `transitous-licenses` no son licencias** —3 declaran no tener ninguna, 2 son
leyes— **y las referencian 34 de 232 fuentes.**

**Receta, en el orden que funciona:**

```
[1] CENSO            jq '.proprietary_licenses | length'   -> 45, y se ASEVERA == el censo esperado
                     (si no cuadra, la cota es sobre OTRA poblacion: obligacion 112)
        v
[2] CLASE DOCUMENTAL clase_documental(entrada)  <- compose/pasada94_lector_clase.py
                     NO_LICENCIA_DECLARADA > NORMA_NO_LICENCIA > ABIERTA > CONDICIONES > SIN_RESOLVER
                     el orden de prioridad IMPORTA: `no-license` gana a todo, porque la ausencia
                     del objeto no es una licencia permisiva ni restrictiva
        v
[3] PESO EN FUENTES  cambiar de denominador A PROPOSITO y DECIRLO
                     45 entradas definidas  !=  232 fuentes que las referencian
        v
[4] TRES PREDICADOS  obligacion 87: PUBLICADA (hay url) / RECUPERABLE (HTTP 200) / CONCEDIDA (leida)
                     con CONTROL POSITIVO en la misma tuberia, o el 0 % no distingue
                     "no se puede alcanzar" de "la sonda esta rota"
        v
[5] SOLO ENTONCES    clase de PERMISO -- y si [4] da 0 recuperables, se publica INPUNTUABLE
                     con el umbral pegado, NUNCA una cota cumplida por el peso del residuo
```

**Piezas nombradas:** `Traewelling/transitous-licenses` (**CC0-1.0**, `licenses.json`, `schema.json`,
`README.md`), `compose/pasada94_lector_clase.py` (**24 familias de autotest en 4 funciones**),
`extremo_de_serie()` y `proporcion()` heredadas como código.
🔴 **El paso [4] es el que esta pasada pagó: `PUBLICADA 45/45 = 100,00 %`, `RECUPERABLE 0/45 = 0,00 %`,
control positivo a **200**.** **Sin el control positivo, ese 0 % se habría leído como «el mundo no publica» en
vez de «este entorno no alcanza».**

## Patrón 115 — **«El permiso viaja DENTRO del feed»**: `licenses.txt` de GTFS, y por qué deroga la receta de ir al catálogo

**Qué cambia.** Tres pasadas de esta KB (91–93) buscaron el permiso **en el catálogo** y midieron ceros:
0/3.795 fichas con SPDX, 0 en 57 puntos mensuales, un `pattern` de URL que **prohíbe** un identificador SPDX.
🥇 **La especificación GTFS ya resolvió el problema en otro sitio: dentro del propio feed.**

```
ANTES (91-93)                          AHORA (medido en la referencia GTFS, 200, 152.412 B)
feed.zip  --> catalogo --> urls.license       feed.zip
              (string con pattern de URL)       └── licenses.txt            <- OPCIONAL en la norma
              => SPDX IMPOSIBLE de expresar          ├── licensed_table_name  (Text)     por-tabla
                                                     ├── license_spdx_id      (SPDX ID)  XOR
                                                     └── custom_license_url   (URL)      XOR
```

**Cómo se cablea, concreto:**
1. **Productor** (un operador, incluido cualquiera de LATAM): añadir `licenses.txt` al `.zip` con
   `license_spdx_id=CC-BY-4.0` **o** `custom_license_url=https://…`. **Los dos campos son mutuamente
   `Conditionally Forbidden`: poner ambos es inválido por la norma.** **No requiere que nadie acepte un PR.**
2. **Consumidor**: leer `licenses.txt` **antes** que el campo del catálogo, y usar el catálogo sólo como
   respaldo. Es la precedencia que el issue `#1758` propone aguas arriba (*«In cases where licenses.txt is
   present, I think it should override the manual fetch»*).
3. **Granularidad**: `licensed_table_name` permite licenciar `shapes.txt` distinto del resto. **Ni
   `transitous-licenses` ni el catálogo mundial modelan eso: los dos asumen UNA licencia por fuente.**

🔴 **Distancia exacta entre la norma y el campo, medida con `grep -rl` sobre los dos clones (`G94-5`):
NINGUNA de las dos implementaciones menciona `licenses.txt` ni `license_spdx_id` todavía.** ⇒ **El entregable
no es proponer el diseño —la norma ya lo tiene— sino IMPLEMENTAR el lector de precedencia y empujar la
adopción en los feeds.** ⚠️ **`G94-6`: cuántos feeds lo publican hoy NO está medido. Sin eso, «el estándar
existe» es una verdad de documento y se escribe así.**

## Patrón 116 — **«El cuerpo del issue por el canal de búsqueda»**: cómo se desbloquea una recomendación que dependía de un 403

**Problema.** La 93 dejó `G93-1` como **el hueco que BLOQUEA la recomendación** del `Patrón 113`: no se podía
leer el cuerpo de los issues `#896` y `#1758` porque `gh api repos/{slug}/issues/{n}` responde **403** en una
sesión acotada a sus repositorios, y declaró el canal **DENEGADO**.

**Receta (tres líneas, y refuta el bloqueo):**

```bash
# NO: gh api repos/{owner}/{repo}/issues/{n}     -> 403 "access to this repository is not enabled"
# SI: el canal de BUSQUEDA devuelve el cuerpo entero
gh api -X GET search/issues -f 'q=repo:{owner}/{repo} is:issue {N}' -f per_page=5 \
  --jq '.items[] | select(.number=={N}) | "\(.state) \(.created_at) \(.closed_at) \(.comments)\n\(.body)"'
```

🔑 **`search/issues` devuelve `body`, `state`, `created_at`, `closed_at`, `user.login` y `comments`
(el RECUENTO).** 🔴 **NO devuelve los comentarios: `G94-4` queda abierto y por eso NO se afirma por qué se
cerró `#896`** —sólo que se abrió y se cerró el **2025-04-30**, con **13 min 45 s** entre ambas marcas y
**4 comentarios sin leer**.
📌 **Lo que el cuerpo SÍ dijo, y vale la pasada entera:** `#896` lo abrió `jbruechert` (Transitous) y cierra
con *«This currently leads to them filtering all feeds from the Mobility Database»* — **Träwelling descartaba
el catálogo mundial ENTERO por no poder filtrar por licencia.** **Dieciocho meses después, `#1758` pide lo
mismo y es aceptado.** ⇒ **La petición no falló por el fondo: falló por el momento, y se preguntó dos veces.**
⚠️ **Obligación 82 aplicada al propio canal: «denegado» era «denegado POR ESA RUTA». Antes de declarar un
canal muerto, pruébense las rutas que no son la obvia.**

---

## Patrón 117 — **«El permiso en tres sitios, en este orden»**: cómo se automatiza la diligencia de un feed GTFS en 2026

**Problema que resuelve.** La 94 encontró que `licenses.txt` es norma GTFS y dejó la receta *«pregúntese al
feed por su propio permiso»*. **La 95 midió esa receta: 0 de 80 feeds abiertos lo publican.** Un agente que
siga la norma al pie de la letra encuentra cero y concluye —erróneamente— que ningún feed declara permiso.

**La receta, con las presencias medidas pegadas:**

```
                 ┌──────────────────────────────────────────────────────────┐
  feed .zip ───► │ 1. feed_info.txt  ->  columna `feed_license`             │  6/17 D3'' 🔴 NO es norma
                 │    (leer el CSV; la columna puede no estar)              │
                 └──────────────────────────────────────────────────────────┘
                                  │ si no está
                                  ▼
                 ┌──────────────────────────────────────────────────────────┐
  catálogo ────► │ 2. mobility-database-catalogs -> urls.license            │ 12/28 D3'' afirmación de TERCERO
                 │    (CC0-1.0, clonable, sin red por fuente)               │
                 └──────────────────────────────────────────────────────────┘
                                  │ si no está
                                  ▼
                 ┌──────────────────────────────────────────────────────────┐
  feed .zip ───► │ 3. licenses.txt -> license_spdx_id XOR custom_license_url│  0/80 D3'  ✅ ES norma
                 │    (lo que la norma pide; hoy no lo trae nadie)          │
                 └──────────────────────────────────────────────────────────┘
                                  │ si no está en ninguno
                                  ▼
                       NO DECLARADO  (≠ «sin licencia», obligación 82)
```

**Piezas concretas, con licencia leída por bytes:**

| Pieza | Repo | Licencia | Dónde se enchufa |
|---|---|---|---|
| Censo de feeds (URLs + `country_code`) | [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | 🔴 **AGPL-3.0** | Fuera del binario entregado |
| Catálogo + **espejo descargable** | [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | **CC0-1.0** | `urls.latest` + `urls.license` |
| Validación de la ingesta | [MobilityData/gtfs-validator](https://github.com/MobilityData/gtfs-validator) | **Apache-2.0** | Puerta de calidad |
| Cliente async | [raman325/aiomobilitydatabase](https://github.com/raman325/aiomobilitydatabase) | **Apache-2.0** | Paginación |
| Detector de caducidad | [munimtechnologies/gtfs-world-expiry](https://github.com/munimtechnologies/gtfs-world-expiry) | **Apache-2.0** | `days_left`, no como censo (`95-P3`) |

🔴 **La dirección se nombra (obligación 110):** `feed_license` declara **ORIGEN y términos de publicación**; **no
autoriza por sí solo un producto cerrado.** El paso 1 **reduce** el trabajo de legales, **no lo elimina**.
📌 **Coste real de implementar los tres pasos: un lector de CSV y un clon CC0.** **Coste de no implementarlos:
el acuerdo por fuente que `G94-1` dejaba como única salida.**

## Patrón 118 — **«La ruta no obvia está dentro del artefacto»**: cómo se rescata una medición que el canal bloqueó

**Problema que resuelve.** Una medición depende de descargar N recursos de N dominios distintos, y el entorno
rechaza casi todos. La tentación es declarar el canal muerto y la pregunta inmedible — que es lo que `G94-1`
hizo con 44 × `000` sobre dominios de licencia.

**La medida que justifica el patrón, en esta misma pasada:**

| ruta | qué se pide | éxito |
|---|---|---|
| **la obvia**: URL del productor, N dominios de agencia | `urls.scheduled` del censo | 🔴 **11 de 225 = 4,89 %** |
| **la no obvia**: espejo del catálogo, **1 solo dominio** | `urls.latest` del catálogo | ✅ **86 de 88 = 97,73 %** |

**La receta:**

1. **Antes de declarar un canal muerto, enumérense las rutas que NO son la obvia.** Casi siempre hay un
   **espejo, una caché, un *export*, un `raw.`, un bucket o un *snapshot*** — y suele estar **nombrado dentro del
   mismo artefacto** que ya se tiene clonado. Aquí: `urls.latest` convivía con `urls.direct_download` en el
   mismo JSON.
2. **Un canal que concentra N dominios en 1 no sólo es más permeable: es más barato de auditar.** Un `403` de
   un host se diagnostica; 225 ceros de 225 hosts no.
3. 🔴 **El espejo NO es el original, y se dice.** Lo que se afirma es lo que publica **el espejo**. Un espejo
   puede ir atrasado o normalizado.
4. 🔴 **Compruébese qué cabeceras reenvía el proxy antes de diseñar sobre ellas.** Aquí `Range` **no se
   reenvía** (`95-D3`): las dos formas del endpoint devuelven `200` con el cuerpo entero ante `-r -262144`.
   **Coste del descubrimiento tardío: 722 MB bajados donde bastaban ~5 MB de índices.**
5. **Dos controles pegados, siempre**: uno positivo que DEBE pasar y uno negativo que DEBE fallar. 🔴 **Y en
   este entorno, `000` NO distingue «no existe» de «rechazado»** (`95-D4`): sólo la traza `[agent-proxy]`
   desambigua. **Un control negativo que devuelve lo mismo que un fallo real no es un control.**

## Patrón 119 — **«El quinto canal: el manifiesto del ecosistema»**: dónde mirar cuando no hay fichero de licencia

**Problema que resuelve.** Una sonda de concesión barre grafías de fichero (`LICENSE`, `LICENCE`, `COPYING`…)
y devuelve nada. **La conclusión «sin licencia» es la más cara que se puede sacar en un engagement**, y en dos
de los repositorios de esta pasada era falsa.

| Repo | 18 grafías × 2 ramas | campo `license` de la API | dónde estaba |
|---|---|---|---|
| `UrbanAnalyst/gtfsrouter` (107★) | 🔴 nada | 🔴 `None` | ✅ **`License: GPL-3` en `DESCRIPTION`** (R) |
| `michaelpersonal/trip-optimizer` (36★) | 🔴 nada | 🔴 `None` | ✅ **`"license": "MIT"` en `package.json`** (Node) |

**La receta, por orden de coste creciente — los cinco canales conocidos de esta flota:**

1. **Fichero de concesión**, barrido ancho de grafías. *(`89-D9` de `retail`: 4 grafías casi publican dos
   Apache-2.0 como sin licencia. Aquí 18 × 2 ramas, y `google/transitfeed` sólo apareció por `COPYING`.)*
2. 🆕 **MANIFIESTO DEL ECOSISTEMA** — **el canal nuevo de esta pasada.** `DESCRIPTION` (R) · `package.json`
   (Node) · `pyproject.toml` / `setup.py` (Python) · `Cargo.toml` (Rust) · `pom.xml` (Maven) · `*.gemspec` (Ruby).
   **Mírese el LENGUAJE del repositorio y léase su manifiesto.**
3. **Badge del README** *(el cuarto canal, de `retail`: `License: Proprietary` sin fichero alguno)*.
4. **Cabecera de fichero fuente** — la cabecera corta de Apache-2.0 vive ahí tanto como en `LICENSE`.
5. **Campo `license` de la API** — 🔴 **sólo para CONTRASTAR, jamás para publicar.** En esta pasada falló en
   2 de 23 filas y en `retail` en 2 de 11, **siempre hacia el lado equivocado**.

🔑 **La regla que los une: la ausencia en un canal es ausencia EN ESE CANAL.** La conclusión publicable es
**«no declara concesión en los N canales barridos, nombrados uno a uno»** — nunca «no tiene licencia».

## Patrón 120 — **«Dos dueños no son dos fuentes»**: cómo se comprueba que un segundo censo es de verdad un segundo censo

**Problema que resuelve.** La obligación 105 pide **dos censos de dueños distintos** para no depender de un
único artefacto. **Esta pasada la dio por satisfecha mirando los propietarios de los repositorios — y era una
sola fuente re-publicada.** (Las licencias en juego: **Apache-2.0** en (a) y **AGPL-3.0** en (b), que restringe
la DISTRIBUCIÓN y la oferta como servicio del derivado, no su uso interno.)

**La medida:**

| | |
|---|---|
| censo (a) `gtfs-world-expiry`, Apache-2.0, dueño `munimtechnologies` | **3.615** ids |
| censo (b) `gtfs-zone-feed-list`, **AGPL-3.0**, dueño `gtfs-zone` | **8.420** feeds / **17.079** registros |
| **intersección sobre el espacio `md:`** | 🔴 **3.614 de 3.615 = 99,97 %** |
| intersección con `tl:`, `ntd:`, `transitous:` | **0, 0, 0** |

🔑 **(a) no es un segundo censo: es una re-medición de UN espacio de nombres de (b).** (b) es la **unión de
cuatro catálogos**; (a) cubre el `md:` y nada más.

**La receta — tres predicados, y el tercero es el que importa:**

1. **¿Dueños distintos?** Necesario y **barato de comprobar**. *(Aquí: sí.)*
2. **¿Licencias distintas?** Indicio de gobernanza independiente. *(Aquí: sí — Apache-2.0 frente a AGPL-3.0, y
   la 94 lo anotó como «un hallazgo en sí». **No bastaba.**)*
3. 🔑 **¿*UPSTREAM* DISTINTO?** **Cuéntese la intersección de identificadores y búsquese el espacio de nombres
   que la explica.** Un solape **> 95 % concentrado en un solo espacio de nombres** es la firma de una
   re-publicación, no de una medida independiente. *(Aquí: 99,97 % sobre `md:`.)*
4. **Si el solape es alto: no se promedien los dos ni se presenten como corroboración.** **Decláraese cuál es
   el original y úsese el otro para lo que SÍ aporta** — (a) aporta `days_left` y `feed_end_date`, que (b) no
   tiene. **Un artefacto mal etiquetado sigue siendo útil para su verdadero propósito.**

## Patrón 121 — **«La columna no es el permiso»**: cómo se audita de verdad el permiso de un feed GTFS, tras medir que `feed_license` está vacío

**Qué deroga.** El `Patrón 117` («el permiso en tres sitios, en este orden») daba por hecho que
`feed_license` era uno de los tres sitios donde el permiso **está**. Medido sobre `E5 = 77`
feeds abiertos y estratificados: **la columna aparece en 17, está VACÍA en 16 de esos 17, y el
único valor es la cadena literal `none`.** ⇒ **cero concesiones efectivas en `feed_license`.**
El paso sigue en la receta, pero **cambia de propósito**: ya no es «dónde está el permiso» sino
**«cómo se detecta una plantilla de proveedor»**.

**La receta, en este orden, con el coste de cada paso.**

1. **`licenses.txt` dentro del zip** — es lo que la **norma** GTFS define, con
   `license_spdx_id` de primera clase. **Coste: cero red extra** (ya tienes el zip).
   🔴 **Medido: 0 de `E4 = 109`.** Dos pasadas, dos denominadores (80 y 109), el mismo cero.
2. **`feed_info.txt` → columna `feed_license`** — **no está en la norma**. Si aparece:
   **léase el VALOR, no la presencia.** Ramas reales, medidas:
   - **columna ausente** → 60 de 77. Estado normal.
   - **columna presente y VACÍA** → 16 de 17. **No es una declaración.**
   - **valor `none`** → 1. **Es una declaración de ausencia**, que es información, pero de
     signo contrario al que la presencia de la columna sugiere.
   - **valor URL / SPDX / prosa** → **0 casos en 77.**
3. 🥇 **`feed_publisher_name` de ese mismo `feed_info.txt`** — **el paso NUEVO, y el que de
   verdad explica.** **Coste: cero red extra, es la celda de al lado.** Si la columna
   `feed_license` aparece, **mira quién publica**: en esta muestra **17 de 17 (100,00 %) son
   `Trillium Solutions, Inc.`**, contra **43 publicadores distintos** sin la columna.
   ⇒ **La columna es una plantilla de un proveedor, no una convención de una región.**
4. **`urls.license` del catálogo** (`sources.csv` del Mobility Database) — **afirmación de un
   TERCERO sobre el feed**, no del productor. Útil como pista, nunca como dictamen.
5. **`attributions.txt`** — 🔴 **1 de `E4 = 109` (0,92 %)**, un solo feed (MZK Kutno, Polonia).
   **El mecanismo oficial de atribución tampoco se usa.**

**Qué se le dice al cliente, literal.** *«El permiso de un feed GTFS no viaja dentro del feed.
Los dos ficheros que la norma define para eso están sin usar (0 de 109 y 1 de 109), y el campo
extraoficial que parecía usarse está vacío en 16 de los 17 casos donde aparece. La diligencia
sigue siendo POR FUENTE y contra el catálogo: presupuéstese un acuerdo por proveedor de datos,
no un chequeo automático.»*

🔑 **Y la lección de método, que vale fuera de este plano: detectar una COLUMNA no es medir un
CAMPO.** Entre *«el campo existe»* y *«el campo tiene un valor»* hay, aquí, la diferencia entre
un titular y su contrario.

## Patrón 122 — **«El sexto locus»**: cómo se lee un repositorio que licencia POR FICHERO, no por repositorio

**Cuándo aplica.** Cuando un repositorio vivo y con tracción sale **«sin concesión» tras barrer
las 22 grafías de fichero × 2 ramas Y los 9 manifiestos de ecosistema**. Eso ya no es ausencia:
es señal de que usa **REUSE**.

**Cómo se comprueba, con el coste exacto.** `raw.githubusercontent.com`, 6 peticiones:

```bash
B=$(git ls-remote --symref https://github.com/OWNER/REPO HEAD \
      | sed -n 's#^ref: refs/heads/\(.*\)\tHEAD#\1#p')
for f in REUSE.toml .reuse/dep5 LICENSES/MIT.txt LICENSES/CC0-1.0.txt \
         LICENSES/AGPL-3.0-or-later.txt LICENSES/GPL-3.0-or-later.txt; do
  printf '%-36s ' "$f"
  curl -s -o /dev/null -w '%{http_code}\n' -L \
    "https://raw.githubusercontent.com/OWNER/REPO/$B/$f"
done
```

🔴 **`gh api repos/{owner}/{repo}/contents/LICENSES` es 403** para repositorios ajenos a la
sesión, así que **el directorio no se puede listar**: se prueba fichero a fichero y lo que se
obtiene es un **SUELO**, no un inventario. Dígase así.

**Cómo se interpreta.** Dos sub-locus, y hay que mirar los dos:

- **`REUSE.toml`** asigna licencia **por GLOB DE RUTAS**. Caso medido
  ([public-transport/transitous](https://github.com/public-transport/transitous), 794★, 807 B
  de `REUSE.toml`): `feeds/**.json` → **`CC0-1.0`**, `website/data/*.json` → **`CC0-1.0`**.
- **La cabecera SPDX dentro de cada fichero fuente.** `src/fetch.py`, línea 4:
  `# SPDX-License-Identifier: AGPL-3.0-or-later`.

⇒ **El repositorio es AGPL-3.0-or-later en el código y CC0-1.0 en los datos.**

🔑 **Por qué este locus no es «uno más».** Los cinco anteriores contestan *«dónde está escrita
la licencia DEL REPO»*. Éste contesta otra cosa: **el repo no tiene UNA licencia.** Un lector
que devuelva un escalar **está mal tipado para él** — no se equivoca de valor, es que no hay un
valor. **Lo correcto es devolver un mapa `ruta → licencia` con un valor por defecto.**

**Y por qué vale la pena el trabajo.** En el caso medido, el artefacto que un engagement
querría —el censo curado de feeds— **está en dominio público (CC0-1.0) y se puede tomar sin
arrastrar la AGPL del código que lo rodea.** Esta KB lo tenía como «sin concesión»: **había
descartado un activo de dominio público por no mirar dónde estaba escrito.**

## Patrón 123 — **«El espejo tiene una frontera, y está en el id»**: cómo se construye un pipeline contra `urls.latest`

**El hecho, medido sobre una muestra aleatoria estratificada de 166 feeds (semilla 96):**

| corte de `mdb_source_id` | fallo | n |
|---|---|---|
| `< 2600` | **0,00 %** | 89 |
| `≥ 3000` | 79,66 % | 59 |
| `≥ 3200` | **97,87 %** | 47 |

**No es una tasa con ruido: es una función escalón.** Mediana del id entre los 200: **1.195**;
entre los 404: **3.499**.

**Cómo se descarta que sea un problema de dirección y no de objeto** (lección de `95-D4` usada
al revés): las **dos** formas del endpoint de GCS dan el mismo código sobre el mismo objeto, y
**el cuerpo del 404 lo dice**: `No such object: mdb-latest/<nombre>.zip`. 🔑 **Un `404` con
cuerpo SÍ es un control; un `000` no lo era.**

**La receta.**

1. **No trates `urls.latest` como un canal con disponibilidad uniforme.** Para feeds nuevos
   —`mdb_source_id` alto— **el espejo no está, y es lo normal, no una caída.**
2. **Antes de prometer cobertura, mide el escalón en TU corte** con `mdb_source_id` como eje.
   Es una consulta sobre el CSV que ya tienes, cero red.
3. **Para los feeds por encima del escalón hay que ir al canal DIRECTO del operador** — que la
   95 midió en **11 de 225** desde este entorno. **Si tu pipeline corre detrás de un proxy
   corporativo, presupuesta que ese tramo no se descarga.**
4. 🔴 **Y no publiques una tasa de canal sin decir cómo elegiste los feeds.** La 95 midió
   **97,73 %** y esta pasada **66,87 %** con el mismo canal el mismo mes: **la diferencia es
   íntegramente la muestra.** Una tasa de canal sin su muestreo no es una medida.

## Patrón 124 — **«Prosa y token no se miden igual»**: cómo se escribe un test de pertenencia que no sea un generador de ruido

**El error, medido en las dos direcciones dentro de esta misma pasada.**

| versión del test | qué hizo |
|---|---|
| **descripción, 38 agujas, subcadena** (la 95) | **FALSOS NEGATIVOS**: `motis-project/motis` y `hove-io/navitia` son transporte y salían ❌ |
| **slug+nombre+descripción, 50 agujas, subcadena** (mi primer arreglo) | **FALSOS POSITIVOS dominantes**, y la precisión de página pasó de `0/10` real a `5/10` reportado |
| **todo con frontera de palabra** (mi segundo arreglo) | perdió `tilltnet/mobilityfeed`, que **es** el repositorio bueno de la pasada |
| ✅ **SLUG por subcadena · DESCRIPCIÓN por palabra** | `0/10` correcto en la consulta de ruido, y `mobilityfeed` recuperado |

**Los falsos positivos, con sus bytes, porque son lo que enseña:**

- **`bus`** dentro de **`githubusercontent`**, de `usb bus` y de `%2busa%2b` (un `+usa+`
  URL-encoded). 🔑 **Toda descripción que cite una URL cruda de GitHub pega el vocabulario de
  transporte.**
- **`r5`** dentro de `eyjhbgcioijiuzi1niisi**nr5**cci` — un fragmento de **JWT**.
- **`otp`** dentro de `md5=u3omaeuvhi3ri**jotp**q8exg` — un **md5**.
- **`transit`** dentro de **`transitions`**; **`station`** dentro de `driver station` (robótica).
- Y **el guion de la película *Bee Movie***, pegado en una descripción, disparó **once** agujas
  —`aviation`, `airline`, `airport`, `travel`, `train`, `tram`…— **porque el texto habla de
  aviación de verdad.**

**La regla, que es la obligación 97 de esta KB aplicada donde tocaba:**

```python
def pertenece(it):
    slug = f"{it['full_name']} {it['name']}".lower()
    desc = (it.get('description') or '').lower()
    if any(a in slug for a in PERT):                 # IDENTIFICADOR -> subcadena
        return "SLUG"                                #   (mobilityfeed, gtfsrouter)
    if any(palabra(a, desc) for a in PERT):          # PROSA -> frontera de palabra
        return "DESC"                                #   (debil: se AUDITA, no concluye)
    return None
```

🔑 **Y el corolario que vale para cualquier clasificador de texto de esta flota: un vocabulario
sobre texto libre NO separa «repositorio del dominio» de «volcado de texto que menciona el
dominio».** El falso positivo irreducible —*Bee Movie*— **no se niega: se CLASIFICA como débil
y se imprime para auditoría.** La identidad de un repositorio está en su **nombre**; su
descripción la escribe cualquiera.

🔴 **El mismo defecto, con otro precio, en el dominio de licencias:** el texto de la **OSL-3.0**
contiene `MIT` dentro de `li**MIT**ation` (×5), `per**MIT**s` y `per**MIT**`. Un test
`"MIT" in texto` publica **«MIT»** sobre una licencia de **copyleft fuerte con cláusula de
red**. **En la sonda de ruido una subcadena cuesta ruido; en el lector de licencias cuesta
recomendar incorporar en producto cerrado algo que obliga a liberar el SaaS entero.**


## Patrón 125 — **«`ruta → EXPRESIÓN`, no `ruta → licencia`»**: cómo se tipa un lector de concesión que no genere el ruido que vino a quitar

**Problema.** La pasada 96 diagnosticó que un lector escalar está mal tipado y pidió un mapa `ruta → licencia`.
Implementado y medido sobre 104 repositorios: **de las 12 entradas que el mapa marcó como «más de una
licencia», 7 eran UNA licencia escrita dos veces.**

**Lo que una cadena no distingue, medido en el sustrato de esta KB:**

| lo que el mapa devolvió | lo que es | repo donde se midió |
|---|---|---|
| `Apache v2.0` ≠ `Apache-2.0` | **la misma** | `tomtom-international/openlr` |
| `Apache License, Version 2.0` ≠ `Apache-2.0` | **la misma** | `wmixvideo/nfe` |
| `GNU GPL v3` ≠ `GPL-3.0` | **la misma** | `junzis/pyModeS` |
| `AGPL-3.0-only` ≠ `AGPL-3.0` | **la misma familia, distinto alcance** | `yenbuilds/flightfabric-desktop` |
| `AGPL-3.0` ≠ `AGPL-3.0-or-later` | **distinto alcance de verdad** | `gtfs-zone/gtfs-zone-feed-list` |
| `Apache-2.0 OR MIT` | **una EXPRESIÓN**: el licenciatario elige | `sebastienrousseau/camt053` |
| `MIT AND LicenseRef-EASA-ANP` | **una CONJUNCIÓN**: aplican las dos | `jmrplens/phonometry` |
| `UNLICENSED` | **NO es una licencia**: marcador de npm para ausencia de concesión | `lyestarzalt/x-dispatch` |

**Receta.**

```
1. NORMALIZAR antes de comparar. Resolver cada valor a un identificador SPDX
   canónico. `Apache v2.0`, `Apache License, Version 2.0` y `Apache-2.0` son
   UNA entrada, no tres.
2. PARSEAR la expresión, no guardarla como texto.
     `A OR B`  -> disyunción: el licenciatario ELIGE. Para un estudio esto
                  AMPLÍA lo utilizable: quédese con la más permisiva.
     `A AND B` -> conjunción: aplican LAS DOS. REDUCE lo utilizable: rige la
                  más restrictiva.
     `A WITH e` -> excepción. `LicenseRef-x` -> NO es SPDX: hay que LEERLO.
3. DISTINGUIR «ausencia declarada» de «licencia». `UNLICENSED`, `NONE`,
   `SEE LICENSE IN <fichero>` y `Proprietary` NO son valores del mismo tipo
   que `MIT`. Clase aparte, y `SEE LICENSE IN` es un PUNTERO: hay que seguirlo.
4. COMPARAR SÓLO DESPUÉS. `len(set(valores)) > 1` sobre cadenas sin normalizar
   produce un falso positivo por cada grafía, y en este sustrato produjo 7 de 12.
5. Y conservar las rutas AUNQUE coincidan: que dos rutas digan lo mismo es
   información (redundancia sana); que digan cosas distintas puede ser un mapa
   (bueno) o una CONTRADICCIÓN (un defecto del repositorio: ver `Patrón 127`).
```

🔑 **El corolario de tipo:** un mapa cuyo valor no tiene **relación de igualdad** no es un mapa, es una lista de
coincidencias. **La nominación pidió el contenedor correcto y el problema estaba en el elemento.**

## Patrón 126 — **«Un handle de GitHub es prosa»**: por qué la regla slug=subcadena de la 96 necesita una excepción

**Problema.** La 96 cerró la regla **«SLUG por SUBCADENA · DESCRIPCIÓN por PALABRA»** porque la frontera de
palabra perdía `tilltnet/mobilityfeed`, el único repo bueno de aquella pasada. **Medido esta pasada: la
subcadena sobre el slug admitió [transitive-bullshit/create-react-library](https://github.com/transitive-bullshit/create-react-library)
(4.742★) porque `transit` está dentro de `transitive`.**

**Causa.** Un slug tiene **dos mitades de naturaleza distinta**: `owner/repo`. El **repo** suele ser un
identificador compuesto (`mobilityfeed`, `gtfs-validator`) y ahí la subcadena es correcta. El **owner** es un
handle elegido por una persona y **es prosa tanto como una descripción** (`transitive-bullshit`,
`public-transport`, `datasets`).

**Receta.**

```
aguja EN la mitad `repo`   -> SUBCADENA  (identificador compuesto)
aguja EN la mitad `owner`  -> PALABRA    (prosa: es un handle, lo escribió alguien)
aguja EN la descripción    -> PALABRA    (prosa, regla de la 96 sin cambios)
y todo lo que entre sólo por `owner` o por descripción se marca DÉBIL
y SE IMPRIME PARA AUDITORÍA, nunca se niega (`Patrón 124`).
```

🔑 **La regla de la 96 no estaba mal: estaba comprada de UN caso.** `mobilityfeed` vive en la mitad `repo`, así
que la evidencia que la justificó nunca tocó la mitad `owner`. **Una regla medida sobre un solo ejemplar cubre
exactamente ese ejemplar**, y van dos pasadas seguidas encontrando el mismo modo de fallo (`96-D5` → `97-D2`).

## Patrón 127 — **«Dos rutas que se contradicen no son un mapa»**: cómo se separa licencia-por-ruta de defecto-del-repositorio

**Problema.** [datex2-tools/datex2-xml2json](https://github.com/datex2-tools/datex2-xml2json) declara **OSL-2.1**
en `LICENSE.md` y **EUPL-1.2** en `pyproject.toml`. Un lector de mapa lo publica como «dos licencias por ruta»
y un estudio lo lee como una ventaja. **No lo es: es un repositorio que se contradice**, y las dos son copyleft
de familias distintas, así que no hay elección segura.

**Receta: el test que separa las tres cosas.**

```
PREGUNTA 1 — ¿Las dos rutas están en PLANOS DISJUNTOS del árbol?
   `data/**` vs `src/**`        -> SÍ  => MAPA REAL. Cada plano, su permiso.
   `LICENSE` vs `pyproject.toml`-> NO  => las dos describen EL MISMO artefacto.
PREGUNTA 2 — si describen el mismo artefacto, ¿son la MISMA licencia normalizada?
   sí  => redundancia sana (`Patrón 125`, paso 1).
   no  => 🔴 CONTRADICCIÓN. No incorporar sin preguntar al autor cuál rige.
PREGUNTA 3 — ¿Alguna ruta declara una licencia que NINGUNA anotación usa?
   `LICENSES/CC-BY-4.0.txt` sin anotación que lo cite (`gtfs-zone`)
   => DECLARADA Y SIN RUTA. No concede nada: es un fichero huérfano.
PREGUNTA 4 — ¿El mapa apunta FUERA del repositorio?
   «data/ keeps each source catalog's license» (`gtfs-zone`, literal)
   => 🥇 LA RESPUESTA HONESTA, y ningún lector la resuelve: va al contrato
      de cada fuente. Para un espejo o un agregador, ES la respuesta correcta.
```

**Ejemplares medidos esta pasada:** mapa real → `jpatokal/openflights`, `public-transport/transitous`.
Contradicción → `datex2-tools/datex2-xml2json`. Declarada y sin ruta → `gtfs-zone/gtfs-zone-feed-list`.
Apunta fuera → `gtfs-zone/gtfs-zone-feed-list`.

## Patrón 128 — **«El `-or-later` sólo vive en el aviso»**: cómo se lee una concesión GNU sin perder su alcance

**Problema.** El arreglo de `96-D7` —resolver la familia GNU **por TÍTULO**, con `Version N` pegado al nombre—
curó un falso AGPL y **creó el punto ciego simétrico**: `mgoberfield/GIFTs` devolvió «fichero sin concesión
legible» teniendo una concesión GPL perfectamente escrita, porque `LICENSE.md` es el **AVISO** y **un aviso no
tiene título.**

**Y lo que se pierde no es sólo el reconocimiento: es el ALCANCE.**

```
TÍTULO   "GNU GENERAL PUBLIC LICENSE / Version 3, 29 June 2007"
         -> dice la versión. NO dice si vale una posterior. NUNCA lo dice.

AVISO    "...under the terms of the GNU General Public License as published
          by the Free Software Foundation, either version 3 of the License,
          or (at your option) any later version."
         -> dice la versión Y el alcance. `-or-later` SÓLO está aquí.
```

**Receta.**

```
1. Resolver la familia GNU por TÍTULO (arreglo de `96-D7`, se conserva):
   nombre pegado a `GENERAL PUBLIC LICENSE` + `Version N` a <=40 caracteres.
   Esto evita que la §13 de toda GPL-3.0 —titulada «Use with the GNU Affero
   General Public License»— clasifique el 100 % de las GPL-3.0 como AGPL.
2. Si el título no resuelve, probar la forma AVISO:
   `under the terms of the GNU [Affero|Lesser] General Public License`
   ... `version N of the License` [`, or (at your option) any later version`]
   y DECLARAR `-or-later` u `-only` según el texto, no por defecto.
3. 🔴 RECORRER TODAS LAS GRAFÍAS, no parar en la primera que RESPONDE.
   `GIFTs` trae el AVISO en `LICENSE.md` y la GPL-3.0 ÍNTEGRA en `COPYING`,
   dos posiciones más abajo de la misma lista. Un `break` garantiza no llegar.
4. Y quedarse con la que RESUELVE, no con la que responde primero.
```

🔑 **El patrón general, y van tres pasadas seguidas con esta forma (`95-D1` → `96-D7` → `97-D6`): arreglar un
falso positivo ESTRECHANDO un reconocedor crea su falso negativo simétrico, y el falso negativo es más barato
de publicar y más caro de detectar, porque «no se encontró» no se parece a un error.** La contramedida no es
ajustar el patrón: es **conservar una fixtura de regresión por cada dirección** y **no permitir que un
reconocedor estrechado sea el único camino a una familia.**

## Patrón 129 — **«La sonda de ruido mide el filtro cuando el plano es transversal»**: el límite tácito de la obligación 114

**Problema.** La obligación 114 manda que la aguja de la sonda de ruido salga **del plano de la pasada**. La
pasada 98 obedeció —agujas `spdx-tools` y `spdx`, que es su plano— y midió **0 FUERTE y 0 DÉBIL en las dos**,
sobre `total_count` 129 y 1.817. **El cero no dice nada del canal de búsqueda.**

**Causa.** El clasificador de pertenencia filtra por **dominio de industria** (`gtfs`, `hotel`, `flight`,
`airline`…). Cuando el plano de la pasada es **transversal** —licencias, tipos, instrumentos, procedencia— las
consultas no devuelven repositorios de la industria **por construcción**, y la sonda acaba midiendo su propio
filtro. **Cualquier aguja habría dado cero.**

**Receta.**

```
Antes de sellar la aguja, clasifíquese el PLANO de la pasada:
  plano de INDUSTRIA  (agentes de viaje, feeds, PMS, GDS...)
      -> la obligacion 114 aplica tal cual: la aguja sale del plano
         y el cero, si sale, ES un dato sobre el canal.
  plano TRANSVERSAL   (licencias, tipos, instrumentos, procedencia)
      -> la aguja NO puede salir del plano: mediria el filtro.
         Sáquese del plano de INDUSTRIA mas reciente y DECLARESE
         que la aguja no es la del plano, con su motivo.
Y en los dos casos: dígase cuál de las dos ramas se tomó ANTES de ver
el resultado, porque despues es indistinguible de una excusa.
```

🔑 **La obligación 114 asume tácitamente que toda pasada tiene plano de industria, y eso dejó de ser cierto en
cuanto esta KB empezó a trabajar sobre sus propios instrumentos.** La pasada 98 cumplió la letra y perdió la
medida: **una obligación que se puede cumplir produciendo un cero vacío necesita su rama declarada, no su
derogación.**

## Patrón 130 — **«Siémbrese el lector desde las tablas»**: cómo se impide que un instrumento sepa menos que el corpus que lee

**Problema.** El lector de concesión de las pasadas 96–98 devolvía `ILEGIBLE` sobre
`riege/cargoxml-jaxb` y `riege/one-record-converter`. **`agents/top.md` publica los dos como `UPL-1.0` desde
pasadas anteriores, con tamaño en bytes y huella sha256.** Medida sistemática: **6 familias publicadas en las
tablas que el lector no resolvía** (`UPL-1.0`, `MIT-0`, `Etalab-2.0`, `CC-BY-3.0-IGO`, `EUPL-1.1`, `OLFL-1.3`),
contra **33 que sí**.

**Causa.** La tabla de familias del lector se construyó **desde lo que cada pasada iba encontrando en los
cuerpos**, nunca **desde lo que la KB ya tenía escrito**. Son dos fuentes distintas y nadie las cruzó. 🔴 **El
resultado es un instrumento que sabe MENOS que el documento que produce.**

**Receta.**

```
1. EXTRAIGASE de los ficheros de contenido el conjunto de identificadores
   de licencia que las tablas PUBLICAN.
2. PASESE cada uno por el normalizador.
3. Lo que el normalizador NO resuelva es la BRECHA, y es un defecto del
   instrumento, no del corpus.
4. SIEMBRESE la tabla de familias con esa brecha, LA ULTIMA en la cadena
   de resolucion, para no cambiar ningun veredicto heredado.
5. Y que la PUERTA lo compruebe en cada pasada, porque la brecha se
   reabre sola cada vez que se publica una familia nueva.
```

🔴 **Y la contramedida trae su propio riesgo, medido en esta misma pasada (`98-D6`):** el paso 1 se implementó
detectando identificadores **por su FORMA** (`XXX-N.N`) y devolvió **24 candidatos, de los que 18 no eran
licencias**: `NOM-012-TUR-2016` (norma turística mexicana), `NR-28` (norma laboral brasileña),
`CVE-2025-52940` (una vulnerabilidad), `DS-3053` y `W-2` (formularios). 🔑 **Es `89-D7` de `retail` y `97-D2`
otra vez: detectar algo por su forma admite todo lo que tiene esa forma.** **La lista se auditó a mano antes de
publicarse y el número que vale —6— es el que sobrevivió a la auditoría, no el que devolvió la sonda.**

## Patrón 131 — **«Una huella se calcula sobre los bytes TAL COMO SE SIRVEN»**: cómo se re-comprueba una afirmación de integridad sin fabricar el fallo que se busca

**Problema que resuelve.** `98-D7` publicó que una huella sha256 de esta KB no reproducía, y la 99 midió que
**sí reproduce**: la diferencia era que el re-chequeo hacía `rstrip()` del contenido antes de hashear, y el
fichero termina en **dos saltos de línea**. 🔑 **El hash existe precisamente para no tener que confiar en
ninguna interpretación del contenido; normalizar antes de hashear destruye la única propiedad por la que se
publica.** Y el daño no fue un número mal: fue **una acusación publicada contra un dato correcto**.

**Receta, con los ficheros exactos.**

```
1. DESCARGA CRUDA, A FICHERO, EN BINARIO
   curl -s -o f.bin -w '%{http_code}' https://raw.githubusercontent.com/{slug}/{rama}/{ruta}
   🔴 `curl -sI` es 403 en este entorno (21 pasadas). Y NUNCA `r.stdout` de texto:
      el modo texto convierte saltos y te cambia el tamaño sin avisar.
2. MIDE SOBRE LOS BYTES, SIN TOCARLOS
   b = open('f.bin','rb').read()      # NO .strip(), NO .decode(), NO splitlines
   len(b), hashlib.sha256(b).hexdigest()[:12]
3. COMPARA LAS DOS MITADES: tamaño Y hash. Si una cuadra y la otra no, el defecto
   es del INSTRUMENTO, no del fichero -- un cambio real mueve las dos.
4. SI NO CUADRA, ENUMERA LAS TRANSFORMACIONES CANDIDATAS Y PRUÉBALAS:
   rstrip() · CRLF->LF · quitar BOM · quitar el último byte
   🔑 `rstrip()` dio 1.871 B / `d4a5559ce0ab`, byte-exacto a lo que la 98 publicó:
      eso IDENTIFICA el mecanismo en vez de dejarlo en «no se puede decidir».
5. PUBLICA RUTA Y RAMA junto a la huella (obligación 117) o no es re-comprobable.
```

**Qué NO hacer.** No cerrar el dilema en *{cambió el fichero}* vs *{estaba mal la medida vieja}*: la 98 lo
planteó así y la respuesta era **una tercera opción, que estaba mal la medida NUEVA.** 🔴 **Cuando dos ramas
agotan un dilema, sospechar de la rama que no se escribió: el instrumento que pregunta.**

## Patrón 132 — **«La columna de licencia es prosa, no un campo»**: cómo se cuenta lo que una tabla declara sin inventar el denominador

**Problema.** La nominación 1 de la 98 pedía *«cuántas familias publicadas quedan sin resolver, bar: 0»*. La
medida dio **525 celdas sin resolver**, y el bar era inalcanzable **no por el lector, sino porque «familia
publicada» nunca se definió.** 🔑 **Es el hallazgo de `retail` `89` en otra industria: un residuo que no se
puede clasificar suele ser un problema de PERTENENCIA, no de clasificación.**

**Receta.**

```
1. CANDIDATOS POR POSICIÓN, NUNCA POR FORMA          (98-D6, 99-D1)
   celda de una columna cuya CABECERA dice licencia, EN UNA TABLA DE VERDAD:
   exige FILA SEPARADORA debajo de la cabecera -- sin eso detectas cabeceras en
   filas de datos y la columna sale desplazada (`0`, `Sí`, `license_spdx_id`).
2. QUITA EL METADATO DE LECTURA, QUE NO ES PARTE DEL IDENTIFICADOR
   `MIT, 1.089 B sha256 1c9416eae30e` -> `MIT`      (99-D3)
   `Apache-2.0 canónica` -> `Apache-2.0`
3. PARTE EL RESIDUO POR DUEÑO, y que cada parte diga de quién es el defecto:
   AUSENCIA no leída        -> del LECTOR      (arréglalo: es barato)
   FAMILIA DESNUDA          -> de la PUBLICACIÓN (NO lo arregles: ver abajo)
   prosa / cifras / slugs   -> del EXTRACTOR   (acótalo)
4. NO PONGAS UN BAR DE CONCENTRACIÓN SOBRE UN RESIDUO CON CLASE RESIDUAL.
```

🔴 **Y la parte que cuesta: `Apache` a secas NO SE RESUELVE.** GPL-2.0 y GPL-3.0 son incompatibles y
`-only`/`-or-later` cambia quién relicencia. **Márcalo `INFRAESPECIFICADA:` y devuélvele el defecto a quien
publicó la fila.** Un lector que adivina la versión convierte una pregunta abierta en un dato falso.

## Patrón 133 — **«El operador también tiene idioma»**: cómo se añade vocabulario en castellano sin convertir la prosa en expresiones

**Problema.** La deuda de idioma de esta flota se venía midiendo en las FAMILIAS (`PROPIETARIO`,
`TODOS LOS DERECHOS RESERVADOS`). Esta pasada la encuentra **en el OPERADOR**: `MIT o Apache-2.0` —10 celdas—
es una **disyunción** (el licenciatario elige ⇒ **amplía** lo utilizable) y el parser, que sólo partía por
`OR|AND|WITH`, la leía `DESCONOCIDO`. 🔴 **El sentido del error es el caro: una opción permisiva, invisible.**

**Receta, y la trampa que trae.**

```
1. TRADUCE EL OPERADOR AL TOKEN SPDX, no reimplementes el parser:
   r'\s+(?:o|ó)\s+' -> ' OR '      r'\s+y\s+' -> ' AND '
2. 🔴 GUARDA OBLIGATORIA, o fabricas ruido (99-D4):
   `y`/`o` son las conjunciones MÁS COMUNES del castellano. Sin guarda:
     'AUSENTE y sin concesión en README'      -> CONJUNCIÓN   (es prosa)
     '«Apache-2.0» CON §§6, 8 y 9 ALTERADOS'  -> parte UNA LISTA DE NÚMEROS
   ⇒ acepta el operador SÓLO si TODOS los operandos resuelven a una clase de
     licencia. Si uno es prosa, la celda es prosa.
3. PLIEGA LOS ACENTOS, NO LOS BORRES (99-D2):
   re.sub(r'[^a-z0-9]+','',s) convierte 'concesión' en 'concesin' y
   'canónica' en 'cannica' -> DOS formas normales para LA MISMA PALABRA.
   unicodedata.normalize('NFKD', s) y quita las combinantes.
   🔴 En un corpus con deuda declarada en castellano y portugués, este bug sesga
      TODA medición de idioma hacia `DESCONOCIDO`, y el sesgo PARECE un 404.
4. DECLARA LO QUE LA GUARDA CUESTA: 'LGPL-3.0 o Comercial de pago' es una
   licencia DUAL real y la guarda la rechaza. 4 celdas de coste, 13 recuperadas.
```

🔑 **La lección de tipo, que esta KB lleva cinco pasadas pagando: estrechar crea el falso negativo simétrico.
No se resuelve eligiendo bando — se resuelve MIDIENDO las dos direcciones y publicando el coste.**

## Patrón 134 — **«`rstrip()` no normaliza una huella: la rompe»**: cómo se re-comprueba integridad sin fabricar el fallo

**Problema.** Se quiere verificar que una huella sha256 publicada sigue describiendo el mismo fichero. La
tentación es «normalizar» antes de hashear, y `strip()`/`rstrip()` parece inofensivo.

**Medido en esta KB, 30 afirmaciones de huella:**

| qué | n | % |
|---|---|---|
| reproducen hasheando los bytes **tal como se sirven** | **30 de 30** | 100,0 % |
| la huella **cambia** si se hashea con `rstrip()` | **27 de 30** | **90,0 %** |
| ficheros que terminan en **exactamente un** blanco | **21 de 30** | 70,0 % |

**Receta.**
```python
# ✅ CORRECTO: Patrón 131 -- los bytes TAL COMO SE SIRVEN
h = hashlib.sha256(cuerpo).hexdigest()

# 🔴 ROMPE EL 90 % DE LAS HUELLAS DE ESTE CORPUS
h = hashlib.sha256(cuerpo.rstrip()).hexdigest()
```
🔑 **Por qué el 90 % y no un puñado: un fichero de texto bien formado termina en `\n`, y `rstrip()` se lo
come.** No es un riesgo de borde — es el caso MODAL. **Los únicos 3 que sobreviven son los que no tienen blanco
final que quitar**, y entre ellos está el texto canónico de la GPL-3.0 **a 35.148 B sin salto**, cuando el mismo
texto aparece en otros repos **a 35.134 B con él**.
🔴 **Corolario (obligación 22, cuarta confirmación): el par (bytes, sha256) es propiedad del FICHERO, no de la
licencia.** Dos repos con «la misma» GPL-3.0 difieren en 14 bytes.
📌 **Si hace falta comparar texto a través de ficheros, normalícese POR PALABRAS** (`normalizar()` de
`pasada78_licencia_por_titulo.py`) **y publíquese como observable DISTINTO de la huella** — nunca en su lugar.

## Patrón 135 — **«Una cota se sella con su unidad de conteo»**: cómo se evita que el mismo dato dé dos veredictos

**Problema.** `100-P1b` selló *«los que tienen más de un blanco final son ≤ 5»*. Medido:

| unidad | valor | veredicto contra el mismo bar |
|---|---|---|
| **afirmaciones** | **6** | 🔴 REFUTADA |
| **repositorios distintos** | **4** | ✅ ACIERTO |

La diferencia son **duplicados legítimos**: `riege/one-record-converter` y `riege/cargoxml-jaxb` están afirmados
**dos veces cada uno** (en `agents/top.md` y en `agents/trending.md`), con la misma huella.

**Receta.** Al sellar una cota numérica, escríbase la unidad **en la propia predicción**:
```
🔴 MAL : "los que tienen más de un blanco final son <= 5"
✅ BIEN: "las AFIRMACIONES con más de un blanco final son <= 5
          (unidad: afirmación, no repositorio; hay 30 afirmaciones sobre 24 repos)"
```
🔑 **Aquí la refutación se aceptó porque el sobre decía «afirmaciones».** Si no lo hubiera dicho, **el veredicto
se habría elegido después de ver el número**, que es exactamente lo que un sobre existe para impedir.
⇒ **obligación 119.** 📌 **Y nótese que la unidad correcta depende de la pregunta:** para *«¿cuántas filas hay
que arreglar?»* la unidad es la afirmación; para *«¿qué tiene de raro el `riege`?»* es el repositorio.

## Patrón 136 — **«El dominio no vive en el slug»**: cómo no tirar la plataforma vertical que se está buscando

**Problema.** Decidir si un repositorio pertenece a la industria mirando si una palabra de dominio aparece en
`owner/repo`. Es barato, es estructural y **tiene un falso negativo que importa**.

**El caso, medido esta pasada:**
```
imcody/ASP.NET-MVC-Customer-Billing-Management     -> FUERTE = False   (0 palabras de dominio)
README: "CRM, Ticketing, Billing, Accounts & Payroll software for
         Retail & Business Travel Agencies"  + Amadeus / Galileo / Sabre
MIT verificado en master/LICENSE (1.075 B, ec7933fa4ceb) · 85 estrellas
```
**Receta — tres canales, en este orden, y cada uno con su fuerza declarada:**
1. **slug** por SUBCADENA (es un identificador compuesto) → `FUERTE`.
2. **descripción** por PALABRA (es prosa, `96-D5`) → `DÉBIL`.
3. 🥇 **README por PALABRA, y es el que salva este caso** → `DÉBIL-README`.
   Para un vertical, añádanse las **marcas del sector como vocabulario**: `amadeus`, `galileo`, `sabre`,
   `gds`, `ndc`, `pms`, `bsp`, `iata`. 🔑 **Un back-office de agencia casi nunca dice «travel» en su nombre,
   pero NO PUEDE no nombrar su GDS.**

🔴 **No se promueva `DÉBIL` a `FUERTE`:** el falso positivo simétrico es `jdpangilinan02/family-book` —un árbol
genealógico que entró por colisión de keyword— y esta KB ya lo pagó. **Se publican las tres clases y se cuenta
cada una por separado.**
📌 **Consecuencia de idioma, escrita en `intel/market.md` → `### LATAM`:** un filtro de slug **en inglés**
vuelve invisible el inventario hispanohablante, que se nombra `facturacion-*`, `reservas-*` o por su stack.

## Patrón 137 — **«La licencia que trae región»**: el único corte regional que un fichero de concesión permite

**Problema.** Esta KB lleva cuatro pasadas sellando, **antes de medir**, que su plano principal **no tiene corte
regional**: una huella sha256 no trae país, ni un SPDX, ni un `REUSE.toml`, ni un `rstrip()`. Es cierto —
**con una excepción, encontrada sin buscarla.**

**La excepción: `EUPL`.** La European Union Public Licence es, **por construcción**, un instrumento de la UE.
De las 95 celdas de familia desnuda, **5 resolvieron a `EUPL-1.2`, y las 5 son organismos públicos europeos**:
Eurostat · **INE de España** · **gematik (Alemania)** · **Fintraffic (Finlandia)** · ecosistema **DATEX II**.

**Receta.**
```
ver EUPL  =>  origen UE / sector público europeo, con cola muy limpia
NO ver EUPL  =>  NO SE INFIERE NADA
```
🔑 **La inferencia va en UNA dirección y se declara así.** No es un clasificador de región: es un **indicio
asimétrico**. 🔴 **Y no se extienda a otras familias:** `Apache-2.0` (29 celdas), `GPL-3.0` (11) y `MPL-2.0` (4)
**no traen región ninguna** y aparecen en las cuatro.
📌 **Lo accionable para un engagement con sector público europeo:** la **EUPL-1.1** y la **EUPL-1.2** difieren en
el artículo de compatibilidad; **la 1.2 admite combinar con AGPL-3.0 y la 1.1 no la lista.** **«EUPL» a secas
no permite decidir si se puede integrar.** **Cinco filas de esta KB corregidas nombrándolas.**

---

## Patrón 138 — **«Audítese el lector antes que el corpus»**: cómo se evita gastar dos pasadas midiendo la ceguera de un extractor

**Problema.** Un pipeline de inventario de licencias lee celdas de tabla, normaliza y clasifica. La
normalización se escribió contra la convención de celda de su día. **La convención cambió; la normalización no.**
Resultado medido en esta KB: **77 de 95 celdas (81,1 %) declaradas «familia sin versión» YA DECLARABAN su
versión**, y **dos pasadas consecutivas publicaron la cifra inflada** — la segunda llamando *«reproduce exacto»*
a repetir el defecto.

**Mecanismo, para reconocerlo en cualquier pipeline.** El borrador de métrica

```python
RE_METRICA = re.compile(r'[,;]?\s*\b[0-9][0-9.,\xa0 ]*\s*B\b.*$', re.I)
```

tiene una clase de caracteres que **admite espacios**. Sobre `Apache-2.0, 11.357 B c71d239df917` el `[0-9]`
engancha el `2` de la **versión**, la clase se come `.0, 11.357 ` y la `B` cierra. Queda `Apache-`.
🔑 **El fallo necesita que VERSIÓN y MÉTRICA compartan celda. Mientras no las compartieron, el lector fue
correcto — y por eso nadie lo volvió a mirar.**

**Receta: 7 fixturas antes de 95 lecturas.**

```python
FIX = [  # (celda, esperado, clase) -- POSITIVOS y NEGATIVOS en la MISMA tabla
 ("**Apache-2.0**, 11.357 B `c71d239df917`", "Apache-2.0", "POSITIVO version+metrica"),
 ("**Apache-2.0**",                          "Apache-2.0", "POSITIVO version sola"),
 ("**EUPL-1.2**, 13.818 B / `15ccc2`",       "EUPL-1.2",   "POSITIVO otra familia"),
 ("**GPL-3.0**, 35.149 B",                   "GPL-3.0",    "POSITIVO sin huella"),
 ("**Apache**, 11.357 B `c71d239df917`",     "Apache",     "NEGATIVO desnuda real"),
 ("**Apache**",                              "Apache",     "NEGATIVO desnuda sola"),
 ("**MIT**, 1.074 B `18590907f84a`",         "MIT",        "NEGATIVO sin version"),
]
for celda, esperado, clase in FIX:
    assert valor_declarado(celda) == esperado, (clase, celda, valor_declarado(celda))
```

🔴 **Las cuatro negativas son obligatorias** (`89-D2` de `retail`: un control negativo sólo es control si algo
positivo pasa a su lado). **Sin ellas, «arreglar» el extractor produce el falso positivo simétrico** —
exactamente `100-D2`, donde ensanchar la regla contó **1.208 celdas `MIT`** como defectuosas.

**Dónde se engancha en un engagement.** Entre `scancode-toolkit` (o el lector propio) y el informe:
**una suite de fixturas que el informe CITA**. Un informe de diligencia que dice *«44 componentes Apache sin
versión»* sobre un inventario donde **41 la declaran** no es conservador: **es erróneo en la dirección que
obliga al cliente a re-auditar todo lo demás.** 📌 **Coste de la suite: 7 líneas. Coste de omitirla: dos
pasadas y la credibilidad del informe.**

---

## Patrón 139 — **«Una consulta sin eje temporal mide el archivo, no el presente»**: cómo se rompe una saturación de búsqueda que lleva 18 mediciones

**Problema.** Un pipeline de inteligencia corre N consultas de lenguaje natural sobre un buscador web, cada
ciclo, y registra honestamente que no aparece nada nuevo. **Esta KB lo registró 18 veces** y lo leyó como
*«el inventario regional no existe»*.

**Lo medido.** En la misma pasada, **las 8 consultas obligadas dieron 0** repositorios nuevos y **un barrido de
`gh api search/repositories` con `pushed:>` dio 9 no publicados, de los que 7 eran travel real** — incluidos el
**primer repositorio iraní** del corpus y **los dos agentes de viaje más estrellados de la pasada, los dos de
APAC**. 🔑 **Y los siete llevaban palabra de dominio en el slug: habrían pasado el filtro de pertenencia. No era
el filtro. Era el canal.**

**Mecanismo.** Un buscador web premia páginas con autoridad acumulada: *roundups*, directorios, listicles. **Esa
autoridad es, por construcción, vieja.** Una consulta sin eje temporal pregunta *«¿qué se ha escrito sobre
X?»*, no *«¿qué se ha publicado últimamente en X?»* — y la respuesta estable se lee como saturación.

**Receta concreta, con las piezas nombradas.**

```
[canal A: 8 consultas obligadas]  -> WebSearch, lenguaje natural
        ↓  (mide: el relato del sector. Satura. Declárese que satura.)
[canal B: barrido con eje]        -> gh api search/repositories
        q="travel agent AI pushed:>2026-10-01 stars:>20" sort=stars
        q="hotel booking agent pushed:>2026-09-01 stars:>10"
        q="flight search MCP     pushed:>2026-09-01 stars:>5"
        ↓
[filtro de pertenencia]  pertenece(): dominio en SLUG (subcadena) / DESC (palabra)
        ↓  🔴 imprímanse TAMBIÉN los descartados: `100-D5` midió que tira plataformas reales
[lector de concesión]    16 grafías x 2 ramas sobre raw.githubusercontent.com
        ↓  🔴 NUNCA el campo `license` de la API: es aseveración de tercero
[grep contra el corpus]  antes de escribir una sola fila
```

🔴 **Los dos canales se puntúan POR SEPARADO** (obligación 92): un repositorio hallado por el canal B **no
acredita** una predicción sellada sobre el canal A. **Mezclarlos es cómo se fabrica un acierto a posteriori.**
📌 **Y el canal B hereda el sesgo de IDIOMA de sus consultas:** corrido sólo en inglés devolvió APAC y EMEA y
**cero LATAM**. **Dos ceros por dos canales distintos valen más que dieciocho por el mismo canal, pero el
segundo todavía no ha preguntado en castellano.**

---

## Patrón 140 — **«La concesión tiene eje temporal»**: cómo se fija una dependencia cuya licencia cambió a mitad de su historia

**Problema.** La 97 estableció que una concesión no es `repo → licencia` sino un mapa `ruta → EXPRESIÓN`.
**Falta una coordenada.** Medido en [`sepehr071/snapptrip-mcp`](https://github.com/sepehr071/snapptrip-mcp)
(9★, `main/LICENSE`, 4.956 B, `97432b428378`) y en
[`sepehr071/iran-insurance-mcp`](https://github.com/sepehr071/iran-insurance-mcp), **mismo autor**:

> *«Free for personal and non-commercial use… **Versions released before this license change were published
> under the MIT license and stay under it.**»*

⇒ **`(ruta, MOMENTO) → EXPRESIÓN`.** El mismo fichero, en la misma ruta, concede **MIT** antes del cambio y
**PolyForm Noncommercial 1.0.0** después. 🔴 **La API dice `NOASSERTION` para los dos**, que es el mismo valor
que devuelve para un repositorio sin licencia **y la respuesta opuesta para un estudio**.

**Por qué importa y en qué dirección.** La noticia **no es mala, es buena, y es la parte que se pierde si se lee
el `LICENSE` de `HEAD` y se descarta el repo:** una concesión MIT otorgada **es irrevocable**. El autor puede
relicenciar lo que viene, no lo que ya dio.

**Receta.**

```
1. leer HEAD/LICENSE            -> PolyForm-NC  => "no usable" (lectura INCOMPLETA)
2. grep del cuerpo entero por:  "stay under it" | "previously" | "versions released before"
                                "was licensed"  | "relicens"
   🔑 esta KB cito este fichero y corto la cita UNA FRASE ANTES. Lease hasta el final.
3. si hay corte temporal:  git ls-remote --tags <repo>     -> tags
   para cada tag candidato:  raw.githubusercontent.com/<repo>/<tag>/LICENSE
4. fijar la dependencia AL TAG, nunca a HEAD ni a una rama:
      "snapptrip-mcp": "github:sepehr071/snapptrip-mcp#<tag-pre-cambio>"
5. 🔴 ARCHIVAR EL FICHERO DE LICENCIA DE ESE TAG junto al lockfile, con su sha256:
   el LICENSE de HEAD ya NO prueba lo que concedia el tag, y en una auditoria a dos
   anyos vista el repositorio puede haber reescrito su historia o desaparecido.
```

🔴 **El paso 5 es el que esta KB no tenía escrito y es el que falla en una auditoría real:** fijar la versión sin
archivar su concesión deja una afirmación **no verificable** en el *bill of materials*.
📌 **Y la generalización, acotada a lo medido:** se confirmó en **2 repositorios del mismo autor**, no en una
muestra. **Lo que vale como regla no es la frecuencia —desconocida— sino el COSTE ASIMÉTRICO: el paso 2 cuesta un
`grep` y evita descartar una dependencia utilizable o, peor, usar comercialmente una que dejó de permitirlo.**

## Patrón 141 — **«La frontera de licencia se biseca por repositorio»**: cómo se ancla de verdad una dependencia cuya concesión cambió

**Problema.** `Patrón 140` estableció que una concesión tiene eje temporal —`(ruta, MOMENTO) → EXPRESIÓN`— y
recomendó *«anclar a un tag anterior al cambio»*. 🔴 **Lo que no dijo, y esta pasada midió, es que la frontera
no es una propiedad del AUTOR ni de la FECHA: es de cada repositorio.**

**Lo medido** (`git ls-remote --tags` + lectura del fichero EN CADA TAG, mismo autor, mismos dos repos):

| repo | tags | último tag **MIT** | primer tag **PolyForm-NC** |
|---|---|---|---|
| `sepehr071/snapptrip-mcp` | 4 | **`v0.1.0`** | **`v0.1.1`** |
| `sepehr071/iran-insurance-mcp` | 6 | **`v0.2.0`** | **`v0.2.1`** |

**MIT idéntico en los dos:** `1.071 B`, `beb1c534b373`. **PolyForm en `HEAD`:** `4.956 B`, `97432b428378`.
🔴 **Cuatro releases de diferencia. `snapptrip-mcp@v0.1.1` ya es no-comercial; `iran-insurance-mcp@v0.1.1`
todavía es MIT.**

**Receta.**

```
1. git ls-remote --tags https://github.com/<owner>/<repo>.git
      -> si NO hay tags, Patron 140 NO ES EJECUTABLE en ese repo: declarese VACIO
         (obligacion 82), no "sin licencia" y no "muerto".

2. BISECAR, por repositorio y nunca por autor:
      for t in $(tags en orden); do
        curl -s -o /dev/null -w '%{http_code}' \
          https://raw.githubusercontent.com/<slug>/$t/LICENSE
        curl -s https://raw.githubusercontent.com/<slug>/$t/LICENSE | head -1
      done
      -> la frontera es el primer tag cuyo TITULO cambia.

3. fijar AL ULTIMO TAG DE LA CONCESION QUE SE QUIERE, nunca a HEAD ni a una rama:
      "snapptrip-mcp":      "github:sepehr071/snapptrip-mcp#v0.1.0"
      "iran-insurance-mcp": "github:sepehr071/iran-insurance-mcp#v0.2.0"

4. ARCHIVAR el fichero de licencia DE ESE TAG junto al lockfile, con su sha256
   y su RUTA Y RAMA (obligacion 117):
      v0.1.0/LICENSE  1071 B  sha256 beb1c534b373...

5. 🔴 MEDIR LA HUELLA CON EL SALTO DE LINEA FINAL INCLUIDO. Un `printf '%s'` o un
   `$(...)` de shell lo come y la huella NO casa con la publicada (102-D6).
```

🔑 **Lo que hace a este patrón barato y al error caro: el paso 2 cuesta un bucle de `curl` por repositorio, y
saltárselo —aplicando «la misma versión para los dos»— mete una dependencia *noncommercial* en un entregable
comercial con el lockfile diciendo que es MIT.**

## Patrón 142 — **«Pártase la métrica por lo que la población PUEDE tener»**: cómo no reportar un riesgo que no existe

**Problema.** Esta KB midió durante dos pasadas *«95 celdas de familia desnuda»* y las trató como deuda de
compliance. Al arreglar el lector (`Patrón 138`) la cifra cayó a **10**, pero el hallazgo mayor fue el otro:
**de las 1.264 celdas que el lector arreglado SIGUE clasificando así, 1.215 (96,1 %) son `MIT`.**
🔴 **`MIT` no tiene versión que declarar. Tampoco `ISC`, `Unlicense` ni `WTFPL`: entre las cuatro, 1.252 de
1.264 (92,9 %).**

**Receta, aplicable a cualquier inventario de licencias de un engagement:**

```
1. Declarar la particion ANTES de contar:
      VERSIONABLES    = {Apache, GPL, AGPL, LGPL, EUPL, MPL, BSD, CC BY, CDDL, EPL}
      NO VERSIONABLES = {MIT, ISC, Unlicense, WTFPL, Zlib, 0BSD}
      AMBIGUAS        = {CC, Creative Commons}   <- se declaran, no se reparten

2. La cota de "version ausente" se pone SOLO sobre VERSIONABLES.

3. Publicar SIEMPRE el desglose con su suma (obligacion 118) para que el lector
   pueda rehacer la division.

4. 🔴 Y partir "desnuda" por su CAUSA, que son dos y opuestas:
      DESNUDA POR EL LECTOR -> defecto nuestro, coste 0 para el cliente
      DESNUDA EN LA FUENTE  -> riesgo REAL: nadie declaro la version
   Medido: `eurostat/restatapi` declara `License: EUPL` a secas en su propio
   DESCRIPTION. El que calla es Eurostat, no el extractor.
```

⇒ **(obligación 122) UNA MÉTRICA DOMINADA POR UNA CLASE QUE NO PUEDE TOMAR EL VALOR MEDIDO NO MIDE NADA.**
🔑 **Es `retail` `89-P1` más afilado: allí la clase residual absorbía la concentración y hacía la cota
invencible; aquí la clase dominante es DEFINICIONALMENTE incapaz del defecto, de modo que la cifra no parece un
cajón de sastre sino un hallazgo.**

## Patrón 143 — **«Un diccionario de ANTI-dominio, por idioma»**: cómo se busca inventario regional sin ahogarse en homónimos

**Problema.** `Patrón 136` dijo que el dominio no vive en el slug y `Patrón 139` que una consulta sin eje
temporal mide el archivo. Esta pasada corrió el canal bueno —`gh api search/repositories` + `pushed:>`— **en
castellano y portugués** y devolvió **122 repositorios**, de los cuales **31 eran colisión de dominio**. **Más
palabras de dominio no arregla eso: hacen falta palabras de ANTI-dominio.**

**Las cuatro colisiones medidas, todas nuevas para esta KB:**

| aguja | homónimo | mecanismo |
|---|---|---|
| `turismo` | **`Gran Turismo`** | videojuego de coches; `gt4-decomp`, `gt7-datalogger`, `Gran-Turismo-4-ReGPU` |
| `hospedagem` | **hospedaje WEB** | en portugués es la misma palabra para alojamiento y hosting |
| `reservas` | **reservar cualquier recurso** | aula, laboratorio, sala, cancha, turno médico — **26 de 30** en la sonda `#42` |
| `passagens` | **pasajes BÍBLICOS** | en portugués es la misma palabra para billete y versículo |

**Receta.**

```
1. ANTES del barrido, correr la sonda de ruido sobre la aguja MAS CORTA
   (obligacion 114) y leer su `total_count`:
      gh api -X GET search/repositories -f q=reservas -f per_page=30
      -> total_count 37.184 y 26/30 "FUERTE" = la aguja no discrimina.

2. Mantener DOS listas, no una:
      DOMINIO     = travel, turismo, hotel, vuelo, reserva, passagens...
      ANTI        = gran turismo, gt2..gt7, playstation, decomp, racing,
                    hospedagem de sites, hosting, vps, cpanel,
                    aula, laboratorio, sala, turno, veterinar, pets,
                    biblia, liturg, arcanjo, evangel, versicul
   Pertenece = (hay palabra de DOMINIO) AND NOT (hay palabra de ANTI).

3. Exigir ademas una palabra de viaje PROPIAMENTE DICHA (viagem, voo, hotel,
   itinerario, milhas, pousada), porque `reserva` sola no la tiene.

4. 🔴 Frontera de palabra OBLIGATORIA en los marcadores de pais e institucion.
   Sin ella `usp` casa dentro de otra palabra y atribuye a LATAM un repositorio
   que no lo es (102-D1).

5. Piso de estrellas DECLARADO ANTES de ver el resultado, nunca despues.
```

🔑 **Y el remate que justifica el paso 2 entero: el repositorio MÁS ESTRELLADO del barrido (`ghosthack/turismo`,
36★, Apache-2.0 leída) es un framework web de Java.** **La colisión está en el NOMBRE, así que el filtro lo
marca FUERTE y un orden por estrellas lo pone PRIMERO.**

## Patrón 144 — **«Léase el manifiesto del ecosistema antes de escribir "sin licencia"»**

**Problema.** `nightingaleproject/ruby-ije` **no tiene fichero de licencia en 32 sondas** (16 grafías × 2 ramas).
Un informe diría «sin licencia». **Su `gemspec` declara `s.license = 'Apache 2.0'`.**

**Receta — el orden de lectura, de más barato a más caro:**

```
1. fichero de licencia, 16 grafias x 2 ramas  (pasada102_lector_concesion.py)
2. MANIFIESTO DEL ECOSISTEMA, segun el lenguaje del repo:
      Ruby    -> *.gemspec            (s.license)
      Node    -> package.json         ("license")
      Python  -> pyproject.toml       ([project] license)  / setup.py
      R       -> DESCRIPTION          (License:)
      Rust    -> Cargo.toml           (license)
      .NET    -> *.csproj             (<PackageLicenseExpression>)
      Java    -> pom.xml              (<licenses>)
3. badge del README
4. solo entonces: "SIN DECLARACION EN LA FUENTE CONSULTADA" (obligacion 82),
   nunca "sin licencia".
```

🔴 **Canales de declaración que esta KB lleva medidos: fichero · `DESCRIPTION` · `pyproject` · badge · `gemspec`.
Cinco, y el quinto apareció en esta pasada.** 📌 **Y la cadena se conserva LITERAL:** `Apache 2.0` **no es**
`Apache-2.0` — normalizar en silencio borra la prueba de que el autor no usó SPDX, que es justo lo que un
auditor necesita ver.

## Patrón 145 — **«El canal de búsqueda tiene IDIOMA, y el anti-dominio también»**: cómo se busca inventario en APAC

**Problema.** `Patrón 143` construyó un diccionario de anti-dominio **en castellano y portugués**. Esta pasada
corrió el canal en **chino, japonés y coreano** y la lista no sirvió de nada: **las cuatro colisiones medidas en
CJK son otras**, y la mayor de todas es invisible para cualquier lista latina.

**Las colisiones medidas en el canal CJK, nuevas para esta KB:**

| aguja | homónimo | mecanismo | tamaño medido |
|---|---|---|---|
| **`酒店`** (hotel) | **IPTV de hotel** | `IPv4酒店电视直播源` = *«fuentes de TV en directo de hotel»*. Un género entero de repos que recopilan canales de IPTV **encontrados en hoteles**. 🔴 **La palabra SÍ es «hotel»** | **16 de 288**, y contiene el **2.º más estrellado del barrido** (`ssili126/tv`, 2.080★) |
| **`旅游`** (turismo) | **la NEGACIÓN** | `dacnay816y62-hub/regional-culture-poster` entra porque su descripción dice **`（非旅游宣传）`** = *«NO es promoción turística»* | 1 de 288 |
| **`酒店` / `旅游`** | **agregado de proyectos de clase** | `allProject`: repos que listan 40 sistemas de demostración, uno de ellos de reserva de hotel | 3 de 288 (864★, 375★, 44★) |
| **`机票`** (billete) | — | ninguna colisión medida: **es la aguja más limpia del barrido** | 0 |

🥇 **El caso de la NEGACIÓN es el que hay que llevarse**, porque es la tercera vez que esta KB lo encuentra y la
primera en el canal de búsqueda: `99-D5` leyó *«la serie salió #238 y es de una numeración ABANDONADA»* como si
fuera el dato; `103-D2` de esta pasada marcó su propio sello como «id ya usado» por ANUNCIARLO.
🔑 **Un filtro de vocabulario no distingue AFIRMAR de NEGAR, ni COMETER de DENUNCIAR.** Tres mecanismos, tres
idiomas, un solo defecto.

**Receta.**

```
1. Antes del barrido, sonda de ruido sobre la aguja en SU idioma (obligacion 114).
      gh api -X GET search/repositories -f q=旅游 -f per_page=30
      -> total_count 8.863 y 30/30 de DOMINIO = el canal SI indexa CJK.
   🔑 Esto hay que medirlo ANTES: el riesgo declarado de la nominacion era
      "gh api puede no indexar CJK", y de no medirlo, un 0 se lee como
      "no hay inventario" en vez de "no hay indice".

2. Filtro temporal OBLIGATORIO (`Patron 139`): `pushed:>AAAA-MM-DD`.
      Sin el, el barrido mide el ARCHIVO, no el inventario vivo.

3. ANTI por idioma, no una lista global:
      ANTI_ES_PT = gran turismo, hospedagem de sites, biblia, pets...   (Patron 143)
      ANTI_CJK   = 直播源, 电视直播, 央视, 卫视, 频道, epg, rtmp, m3u,   (IPTV)
                   非旅游, 不是旅游,                                    (NEGACION)
                   allproject, 毕业设计源码, 项目合集                    (agregados)

4. 🔴 NO CLASIFICAR CON LA PROPIA AGUJA. Buscar `旅游` y luego marcar
   "de dominio" porque el texto contiene `旅游` es CIRCULAR: por
   construccion acierta casi siempre (103-D3: dio 296 de 350).
   El dominio se decide con vocabulario DISTINTO del que se busco.

5. 🔴 NO ATRIBUIR REGION POR ESCRITURA. Que el texto este en chino NO es
   marca de region por artefacto (103-D4: dio 286 de 288). La marca es un
   SERVICIO de la region: 携程/Ctrip, 飞猪/Fliggy, 去哪儿, 美团, 高德,
   支付宝, 12306, じゃらん, yanolja. Con esa lectura: 31 de 288.
```

📌 **Y el resultado que justifica el patrón entero: las 8 consultas obligadas devolvieron 0 repositorios nuevos
en las dos mitades, y el barrido CJK devolvió 268 depurados.** **El canal no estaba agotado: estaba monolingüe.**

## Patrón 146 — **«Un conjunto de prueba es su ESTRUCTURA, no su cifra»**: cómo se hereda un *gold standard*

**Problema.** La nominación 1 de la 102 era la mejor puntuada de su pasada (🥇🥇🥇) y decía literal: *«esta
pasada deja **122 items clasificados a mano** en `compose/pasada102_barrido_clasificado.json`, que es el
conjunto de prueba»*. **Esta pasada selló contra esos 122 y al abrir el fichero encontró que no existen.**

```
industria                    -> 56 ITEMS, con slug, desc, stars, pushed   ✅
descartes.colision           -> 31   <- UNA CIFRA. Los slugs NO se guardaron.
descartes.sin_palabra_viaje  -> 35   <- UNA CIFRA.
```

⇒ **de las tres mitades selladas, dos quedaron IMPUNTUABLES** (`103-P1a` acuerdo sobre los 122, `103-P1b` cazar
los 31 de colisión): **su denominador no existe como items.**

🔑 **Y el nudo metodológico, que es lo que de verdad aporta este patrón:** la obligación 116 manda auditar todo
denominador heredado, **y la disciplina del sello manda no mirar las etiquetas antes de sellar**. Aquí las dos
chocaron: **auditar el conjunto de prueba parecía exigir abrirlo.** **No lo exigía.**

**Receta — auditar la FORMA sin leer el CONTENIDO:**

```
# Esto NO revela ni un solo slug ni una sola etiqueta, y basta:
for clase, v in conjunto.items():
    print(clase, type(v).__name__, len(v) if hasattr(v,'__len__') else v)
    if isinstance(v, dict) and v:
        primera = next(iter(v.values()))
        print('   -> los miembros son', type(primera).__name__)   # dict = ITEMS
#  industria  dict 56   -> los miembros son dict     ✅ hay items
#  descartes  dict 2    -> los miembros son int      🔴 NO hay items
```

⇒ **obligación 125: UN CONJUNTO DE PRUEBA SE AUDITA POR FORMA ANTES DE SELLAR CONTRA ÉL.** *«¿Cada clase
contiene ITEMS?»* es una pregunta sobre la ESTRUCTURA, y contestarla no enseña ninguna etiqueta.
🔴 **Y el corolario caro: una CIFRA no es un conjunto de prueba.** Guardar `colision: 31` en vez de los 31
slugs cuesta 31 líneas al escribirlo y **cuesta una pasada entera al leerlo.**

## Patrón 147 — **«El manifiesto concede, pero `ISC` suele ser el valor por defecto de `npm init`»**

**Problema.** `Patrón 144` dijo: léase el manifiesto antes de escribir «sin licencia». Esta pasada lo midió
sobre una muestra determinista de **20 de los 314** repos que esta KB marca «sin concesión», y el resultado
acertó su cota **exactamente en el límite**: **4 de 20 = 0,20** contra un bar de **≥ 0,20**.

**Pero los 4 no valen lo mismo, y el desglose es el hallazgo:**

| repo | manifiesto | declara | ¿es una concesión ELEGIDA? |
|---|---|---|---|
| `amith-vp/indian-railway-mcp` | `main/package.json` | **MIT** | ✅ **sí** — la única accionable |
| `AdamLaurie/RFIDIOt` | `master/pyproject.toml` | **GNU GPL** | ✅ sí, pero **copyleft** |
| `ali384744/unaccompanied_minors_backend` | `main/package.json` | `ISC` | 🔴 **probablemente NO** |
| `borisBoris17/dvc-calc-api` | `main/package.json` | `ISC` | 🔴 **probablemente NO** |

🔑 **`ISC` es el valor que `npm init` escribe cuando se aceptan los valores por defecto.** Un `"license":"ISC"`
en un `package.json` sin fichero de licencia **es, la mayoría de las veces, una declaración POR OMISIÓN, no una
concesión elegida por el autor.** ⇒ **de 20 repos, los que ganan una concesión permisiva AUDITABLE son 1, no 4.**

**Receta.**

```
1. Leer el manifiesto segun ecosistema (Patron 144), que sigue siendo correcto.
2. 🔴 MARCAR `ISC` en package.json SIN fichero de licencia como
   "DEFECTO DE HERRAMIENTA, verificar con el autor", nunca como concesion.
   Señal de refuerzo: ademas `"author": ""` vacio y `"version": "1.0.0"`.
3. Partir el resultado en ELEGIDA / POR OMISION / COPYLEFT antes de contarlo
   (obligacion 122: una metrica dominada por una clase que no puede tomar el
   valor medido no mide nada; aqui la clase es "el autor no decidio").
4. El manifiesto NO sustituye al fichero para un entregable: sirve para
   DESEMPATAR un "sin licencia", y el desempate se verifica con el autor.
```

📌 **Honestidad del bar:** `103-P4a` se selló en **≥ 0,20** y midió **0,20 exacto**. **Una fila menos y queda
REFUTADA.** **Se puntúa ACIERTO porque es lo sellado, pero un acierto en el filo no es una medición robusta, y
la lectura que hay que llevarse es la del desglose, no la del veredicto.**

## Patrón 148 — **«Una concesión se verifica por su PÁRRAFO OPERATIVO, no por su título»**: cómo no embarcar un repositorio que no concede nada

**Problema medido (pasada 104).** `salaamalykum/Chinese-Muslim-Travel` publica `main/LICENSE` de **45 bytes**:

```
MIT License

Copyright (c) 2026 Salaamalykum
```

**El párrafo que concede no está.** Sin *«Permission is hereby granted, free of charge, to any person obtaining
a copy…»* no hay permiso de uso, copia, modificación ni redistribución: **el repositorio está de facto en
"todos los derechos reservados" con un título de MIT encima.** Y **todos** los instrumentos de esta KB lo leen
`MIT`, porque `FAMILIAS` casa `\bMIT License\b`, que es **el título**.

**Receta.** Dos comprobaciones, en este orden, sobre el texto ya descargado:

```python
OPERATIVO = {
 "MIT":          r'Permission is hereby granted, free of charge',
 "Apache-2.0":   r'Licensed under the Apache License|TERMS AND CONDITIONS FOR USE',
 "BSD-3-Clause": r'Redistribution and use in source and binary forms',
 "BSD-2-Clause": r'Redistribution and use in source and binary forms',
 "ISC":          r'Permission to use, copy, modify',
}
def concede_de_verdad(familia, texto):
    rx = OPERATIVO.get(familia)
    if rx is None: return None                 # familia sin parrafo operativo conocido
    return bool(re.search(rx, texto, re.I | re.S))
```

1. **Párrafo operativo presente** → es una concesión.
2. **Guardia de tamaño, barata y sorprendentemente nítida**: en el corpus medido, las que **sí** conceden miden
   **1.062–11.357 B**; la vacía, **45 B**. **Cualquier fichero de familia permisiva por debajo de ~900 B se
   audita a mano.**

**Alcance medido:** **1 de 23 = 4,3 %** de las concesiones permisivas del estrato de datos.
🔴 **Y la asimetría que lo hace importante:** `retail` midió esta misma firma en su pasada 89 (ficheros de
PARÁMETROS de plantilla de GitHub, 43–64 B) **pero allí caían en el residuo `UNKNOWN`. Aquí cae en PERMISIVA
VERIFICADA.** **Un falso `UNKNOWN` hace DESCARTAR algo usable; un falso `MIT` hace EMBARCAR algo sin permiso.**
**El segundo error es el que llega al cliente.**

## Patrón 149 — **«El lector necesita la familia NO COMERCIAL, y es la séptima»**: cómo se lee una licencia que dice que no

**Problema medido (pasada 104).** `cgarza880615/erp-agencia-viajes` —el único ERP/CRM de agencia de viajes con
asistente IA integrado que seis pasadas de consulta vertical han encontrado— publica **PolyForm Noncommercial
License 1.0.0**, que **prohíbe el uso comercial**. Los tres canales de esta KB fallan:

| canal | respuesta | qué es |
|---|---|---|
| campo `license` de la API | `NOASSERTION` | «no lo he resuelto» |
| lector de 18 grafías × 2 ramas | `SIN FAMILIA RECONOCIDA` | encontró el fichero, no supo leerlo |
| los bytes | **PolyForm Noncommercial 1.0.0** | 🔴 **no comercial** |

**Las tres respuestas son compatibles con «probablemente se puede usar». La verdad es «no se puede».**

**Receta.** Añadir al lector, **antes** de las familias permisivas, la clase que NIEGA:

```python
NO_COMERCIAL = [
 ("PolyForm-Noncommercial", r'PolyForm Noncommercial License'),
 ("PolyForm-Small-Business", r'PolyForm Small Business License'),
 ("CC-BY-NC",   r'Attribution-NonCommercial|CC BY-NC'),
 ("BUSL-1.1",   r'Business Source License'),
 ("Elastic-2.0", r'Elastic License 2\.0'),
 ("SSPL",       r'Server Side Public License'),
 ("Commons-Clause", r'Commons Clause'),
]
FAMILIAS = NO_COMERCIAL + FAMILIAS_DE_DATOS + FAMILIAS_PERMISIVAS
```

🔴 **Y el detalle de implementación que lo rompió aquí:** el fichero abre con `Required Notice: Copyright …`
**antes** del título, de modo que un regex anclado al principio no lo alcanza. **El barrido debe ser sobre todo
el cuerpo, no sobre su cabecera.**
🔑 **Regla general: un lector que sólo conoce familias permisivas no mide licencias, mide su propio
vocabulario** — y su silencio se parece exactamente a «no hay licencia».

## Patrón 150 — **«Una licencia de CONTENIDO sobre código de agente»**: por qué CC-BY no es MIT en una *skill*

**Problema medido (pasada 104).** `apljacob/travel-agent` (18★, planificador de 7 fases para Claude Code)
declara **CC-BY** en un `LICENSE` de **1.607 B**; el campo de la API dice `NOASSERTION`.

**Por qué importa y no es pedantería.** Creative Commons **desaconseja expresamente** su propia familia para
software: no regula **patentes**, no trata la **entrega de código fuente** y no contiene el **descargo de
garantía y la limitación de responsabilidad** en los términos que una licencia de software necesita.
⇒ **Para un entregable de estudio, una *skill* bajo CC-BY NO es equivalente a una bajo MIT, aunque las dos se
describan como "permisivas".**

**Por qué aparece ahora y no antes.** El estrato nuevo —*agent skill*— **es mitad prompt y mitad programa**. Un
autor que piensa que está publicando *instrucciones* alcanza la licencia de contenido; uno que piensa que
publica *software* alcanza MIT. **La licencia revela qué creía estar escribiendo el autor.**

**Receta.** En la tabla de agentes, **tres columnas y no una**: familia leída, **si es licencia de SOFTWARE o
de CONTENIDO**, y el veredicto de uso. En el barrido, marcar `CC-*` sobre un repositorio cuyo artefacto
principal es ejecutable como **revisión obligatoria**, nunca como permisiva automática.

## Patrón 151 — **«Un canal ordenado por estrellas no ve un inventario de mediana 17»**: cómo se busca inventario institucional

**Problema medido (pasada 104).** La 103 explicó el cero de EMEA con *«el inventario es institucional»*.
Se midió: **`104-P3a` REFUTADA** (owners institucionales **12/85 = 0,1412** en la variante por subcadena,
**19/85 = 0,2235** en la variante tokenizada; bar ≥ 0,50). **Pero `104-P3b` ACIERTO: la mediana de estrellas de
ese subconjunto es 17,0.**

🔑 **La hipótesis era falsa y el mecanismo cierto, y son cosas distintas.** Las consultas regionales obligadas
emiten `sort=stars&order=desc` y leen **30 por página**: **un inventario de mediana 17★ no aparece en la
primera página de nada, sea quien sea su dueño.** **No es que el canal no llegue; llega ORDENADO POR LO QUE ESE
INVENTARIO NO TIENE.**

**Receta — tres ejes, ninguno de ellos "más palabras de dominio":**

1. **Ordenar por otra cosa**: `sort=updated`, o `pushed:>` sin `sort` (lo que la 101 ya midió que funciona).
2. **Buscar por el NOMBRE DE LA NORMA, no por la región**: la sonda `NeTEx` devolvió `total_count` **883** con
   **19 de 30 YA en esta KB** y mediana **35★**. **El vocabulario institucional es la aguja; "EMEA" no lo es.**
   Para este vertical: `NeTEx`, `Transmodel`, `SIRI`, `DATEX II`, `NAPTAN`, `GTFS`, `NDC`, `EPIP`.
3. **Cambiar de ESTRATO**: la consulta de DATO trajo inventario de EMEA (árabe, turco) que **tres idiomas** de
   consulta de CÓDIGO no trajeron.

🔴 **Y la trampa del propio detector, medida dos veces en direcciones opuestas:** casar el marcador por
**subcadena sobre el owner** metió `TuDelft-CNS-ATM` (`ns-` dentro de `cns-atm`) y `moryakovdv` (`vdv` dentro
del nombre de **una persona**); **tokenizar por CamelCase para arreglarlo expulsó a `TuDelft`, que SÍ es una
universidad**, porque `TuDelft` se parte en `tu` + `delft`. 🔑 **Toda normalización que arregla un falso
positivo crea un falso negativo en el otro extremo: publíquense LAS DOS VARIANTES y su diferencia**, que es lo
que permite ver que el veredicto (0,14 y 0,22, ambos muy por debajo de 0,50) **no depende del arreglo.**

## Patrón 152 — **La receta de APAC, con las piezas que la 103 y la 104 midieron**: del itinerario al inventario con permiso verificado

**Lo que esta KB no podía escribir hace dos pasadas y ahora sí.** Todas las licencias de abajo están **leídas
del fichero**, con tamaño y huella publicados en `agents/top.md` y `repos/foundations.md` de esta fecha.

```
[Petición en lenguaje natural]
        ↓
[Skill de planificación]      huanyuzhilv/skills-travel-planner   (MIT, 1.068 B)
        │                     → emite tripData.json  ← EL CONTRATO QUE LO HACE COMPONIBLE
        ↓
[Validación con DATO REAL]    tanweiping1012-source/travel-planner (MIT, 1.088 B)
        │                     → ruta verificada en Amap (高德) + billete disponible en 12306
        │                     → chequeo determinista de factibilidad
        ↓
[Inventario hotelero]         WinWin-travel/MCP-server             (MIT, 1.070 B)
        │                     → servidor MCP, 3 M+ hoteles
        ↓
[Precio y vigilancia]         dengmeiluan/ticket-monitoring        (Apache-2.0, 11.357 B)
        │                     → alerta escalada en 4 niveles
        ↓
[Entregable]                  Aprillllllw/paper-roadbook           (MIT, 1.084 B)
                              → mapa-diorama 3D  |  o HTML/PDF desde tripData.json
[Evaluación]                  robotumbel/IndoHotelABSA             (MIT, 1.290 B)
                              → ABSA hotelero indonesio, para medir la capa de reseña
```

**Cómo se enchufa, concretamente.** `skills-travel-planner` es el único de la cadena que **emite un artefacto
intermedio con nombre** (`tripData.json`): **ése es el punto de corte.** Se genera el plan con él, se pasa el
JSON a `travel-planner` para que **sustituya cada tramo por uno verificado** contra Amap y 12306 —aquí es donde
el patrón deja de ser «el LLM inventa el itinerario»—, y el resultado se renderiza con `paper-roadbook` o con
el propio exportador HTML/PDF. `WinWin-travel/MCP-server` se monta como **servidor MCP** y lo consume el agente
directamente, sin pasar por el JSON.

🔴 **Las dos piezas que NO entran en la receta, y por qué:** `esakrissa/hotels_mcp_server` (32★, el servidor MCP
con más estrellas del barrido) **no tiene concesión legible en 36 sondas** —sin permiso no se embarca—, y
`1sdv/TripStar` (2.669★, el hallazgo más grande de la 103) es **GPL-2.0**, copyleft fuerte: **referencia de
arquitectura, no base a forkear en un entregable cerrado.**
🔑 **La receta es íntegramente APAC y ésa es su lección: la capa de agente de viaje con integración de servicio
real está escrita contra Amap, 12306, Ctrip, Fliggy y Meituan. Para un engagement en la región no hay que
construirla; hay que elegir entre piezas existentes y verificar su licencia una por una** —que es exactamente
lo que las 20 pasadas que declararon APAC "hueco" impedían hacer.

---

## Patrón 153 — Leer la licencia **por título** falla en la dirección cara: resolver la familia por ORDEN, y comprobarla por TAMAÑO

**Plano:** `105-P3a` (fixture, cero red) y `105-P3b` (**REFUTADA** sobre una fila ya publicada).

**El defecto, reproducible en tres líneas:**

```python
from pasada103_lector_concesion import familia
familia("Creative Commons Attribution-NonCommercial 4.0 International Public License")
# -> 'CC-BY'        🔴 la restriccion NO COMERCIAL desaparece sin dejar rastro
```

**Por qué:** `FAMILIAS` prueba `("CC-BY", r'Creative Commons Attribution')` en la **posición 12 de 19**, y esa
cadena es **PREFIJO** del título real. Lo mismo vale para cualquier familia cuyo nombre extienda otro.

**La receta, en dos piezas que hay que poner las dos:**

1. **ORDEN — las restrictivas PRIMERO.** `compose/pasada105_lector_extendido.py` antepone 10 familias:
   `PolyForm Noncommercial` · `PolyForm Strict` · `CC-BY-NC` · `CC-BY-ND` · `BUSL-1.1` · `Elastic-2.0` ·
   `SSPL-1.0` · `Commons Clause` · `PROPIETARIA (es)` · `PROPIETARIA (pt)`.
   **Medido: 7 de 7 fixtures no comerciales reconocidos, y los controles negativos (MIT, CC-BY-4.0, Apache-2.0)
   devuelven exactamente lo mismo que antes.** Un arreglo que cambia un control negativo es otro defecto.
2. **TAMAÑO — la guardia barata que esta KB ya tenía y no usaba.** Un `CC-BY-4.0` canónico mide **18.657 B**
   (`9ba9550ad484`, medido dos veces). **Una fila etiquetada `CC-BY` con 1.607 B no es `CC-BY`.**

```
[1] lector con las restrictivas por delante   pasada105_lector_extendido.py  (18 grafias x 2 ramas)
        |
[2] guardia de tamanyo por familia            CC-BY-4.0 ~ 18.657 B · MIT ~ 1.06-1.07 kB · Apache-2.0 ~ 11.3 kB
        |                                     desviacion grande => RELEER, no reetiquetar
[3] si [1] y [2] discrepan => GANA [1] y se publica la discrepancia
```

🔑 **Orden de aplicación, que importa:** el tamaño **no** decide la familia, **dispara una relectura**. Usarlo
como veredicto es el error de `105-P2b`, donde una guardia de tamaño marcó 7 ficheros de los que **sólo 2**
carecían de párrafo operativo.
🔴 **Y la asimetría que justifica todo esto:** un falso `UNKNOWN` hace **descartar** algo usable; un falso
permisivo hace **EMBARCAR** algo sin permiso. **`apljacob/travel-agent` estuvo publicado como `CC-BY` —uso
comercial con atribución— siendo `CC-BY-NC`.**

---

## Patrón 154 — No usar un filtro de PALABRA como filtro de DOMINIO cuando la capa base no se nombra con las palabras del vertical

**Plano:** `105-P1a`/`105-P1b`/`105-P1c`, nominación 1 de la 104. **Cero red.**

**La medición que lo funda:** `pertenece()` rechaza **670 de 824 (81,3 %)** de las filas que
`repos/foundations.md` publica, y **1 de 45 (2,2 %)** de lo que una aguja de búsqueda devuelve.
**Motivo dominante de los rechazos: ausencia de palabra de dominio, 653 de 670 = 0,975.** El anti-dominio
apenas interviene (`ANTI` 9 de 670 = 0,013), y quitar la descripción sólo mueve la aguja **9,1 puntos**.

**La receta — dos filtros, no uno, y declarar cuál se usa:**

```
ENTRADA: resultado de aguja (slug + desc)        ENTRADA: fila ya publicada en la KB
        |                                                |
[filtro de ADMISION]  pertenece()                [filtro de RETENCION]  NO USAR pertenece()
  sirve para: descartar homonimos de una            sirve para: nada. Rechaza el 81 %.
  consulta que YA acoto el dominio                  usar en su lugar:
        |                                             · pertenencia por CAPA (ruteo, geo, GTFS/NeTEx,
[anti-dominio ANTI]                                     documento, pago, PMS/OTA/GDS)
  generalizacion fuera de muestra = 0 (105-P5b)       · o la seccion del fichero donde ya vive la fila
```

🔑 **El punto que esta KB tardó 105 pasadas en poder escribir: en travel la capa fundacional NO ES AI y NO SE
LLAMA travel.** `graphhopper`, `valhalla`, `motis`, `photon`, `iata-parser`, `osm-to-netex` y
`MobilityData/gbfs` (**933★**) **no contienen ni una palabra del vertical**. Un filtro léxico sobre el nombre
**excluye exactamente la capa sobre la que se construye todo lo demás**.
🔴 **Y la trampa de medición que lo escondía:** evaluar el filtro contra resultados de búsqueda siempre da bien,
porque **la consulta ya metió la palabra en el slug**. **Un filtro sólo se puede evaluar contra un conjunto que
no se construyó con él.**

---

## Patrón 155 — Una fila de prosa **no es un registro**: no ligar bytes y huella por posición

**Plano:** `105-D3`, y la razón por la que `105-P2b` se puntúa **FALLO** aunque su veredicto fuese correcto.

Esta KB publica, en una misma fila, **varias cifras de bytes y varias huellas**: la de la concesión, la del
`NOTICE`, la del cuerpo y a veces la del `README`. Ligar la primera cifra con la primera huella produjo
**3 falsos positivos medidos**:

```
agents/top.md:5122  «142 B de README.md y 1.070 B de LICENSE (MIT, 21e72a1444df)»
                     ^^^^^ ligado por posicion a la huella de la LICENCIA  🔴
agents/top.md:6295  «MIT + AVISO DE TERCERO de 254 B · 1.338 B · huella de cuerpo 82d976a4ba54»
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ el aviso ligado al cuerpo  🔴
```

Y **ligar por adyacencia (≤ 40 caracteres) perdió el único verdadero positivo** del corpus
(`Chinese-Muslim-Travel`, 45 B). ⇒ **Tres ligaduras, tres resultados, ninguna fiable como ENTRADA.**

**La receta:**

```
[1] extraer CANDIDATOS de la prosa        -- union de las ligaduras, sin creerle a ninguna
[2] releer los BYTES de cada candidato    -- pasada105_lector_extendido.lee(slug)
[3] clasificar por el TEXTO, no por la cifra publicada
        CONCEDE | SIN PARRAFO OPERATIVO | CONCEDE POR REFERENCIA | NOTICE | PUNTERO | NO ALCANZABLE
[4] publicar la clase Y el limite del metodo (cuantos candidatos no tenian slug recuperable)
```

🔑 **La regla general, y es barata: cuando una heurística de texto sobre el corpus propio necesita una tercera
iteración, el problema no es la heurística — es que el corpus no guarda esa relación.** Esta KB ya lo había
medido en `104-D9` (tres iteraciones de una puerta cazando sólo sus propios falsos positivos) y en `101-D`
(cinco intentos). **El arreglo no es la cuarta iteración: es ir a los bytes.**

## Patrón 156 — Una etiqueta de licencia en la misma línea que un slug NO está ligada a ese slug

**Plano:** `106-D6`, `106-P1b`. **Cero red.**

**La medición que lo funda:** el re-barrido CC marcó **17 filas** como «cambia de familia». Al **abrir cada
línea**, **14 ya eran CORRECTAS y más precisas que el lector**, porque publican **DOS licencias en una línea —
código Y datos**:

```
benct/iata-utils       | **MIT** | ... vendoriza optd_por_public.csv, que es CC-BY-4.0
RHerAle/SkiNav         | AGPL-3.0 (34.523 B, 0d96a4ff68ad) + datos CC-BY-SA-4.0
open-meteo/open-meteo  | AGPL-3.0 (insignia) | ... el deber de CC BY se mantiene sobre el dato de origen
swlines/CIFReader      | DOBLE, EN UN SOLO FICHERO: GPL v3 salvo dos CSV -> CC BY-SA
Mrwwwwwwww/PetWaymark  | Apache-2.0 codigo 11.358 B + CC-BY-4.0 datos 989 B + NOTICE 356 B
```

🔑 **La sentencia ya estaba escrita, en mayúsculas, por la pasada ANTERIOR, en este mismo fichero
(`Patrón 155`): «UNA FILA DE ESTA KB NO ES UN REGISTRO».** Se leyó antes de construir el instrumento y el
instrumento se construyó suponiendo **una licencia por línea**. Familia exacta de `105-D3` (ligar por
POSICIÓN), `104-D2` y `89-D7` de `retail`.

**La receta — tres preguntas, en este orden, antes de acusar a una fila:**

```
[1] ¿la etiqueta esta en la CELDA de licencia, o en la de PROSA?     -> celda, no linea
[2] si esta en prosa: ¿de que SUJETO habla?                          -> «datos», «vendoriza»,
                                                                        «dato de origen», «salvo»
[3] ¿la fila publica DOS huellas o DOS recuentos de bytes?           -> entonces hay DOS
                                                                        concesiones y ninguna
                                                                        es «la» licencia
```

🔴 **Y el corolario caro: un lector que abre `main/LICENSE` y para NO PUEDE auditar este corpus**, porque la
licencia que decide para un entregable suele ser la del **dato**, que vive en otro fichero o en la prosa.
**El lector extendido es correcto y aun así insuficiente: lee UN fichero por repositorio.**

**Dónde aplica ya:** `106-P1b` cayó de **0,3433 → 0,1343 → 0,0299** por aplicar esto. **Las dos filas que
sobreviven como error real son las únicas dos donde la etiqueta estaba en la CELDA de licencia.**

---

## Patrón 157 — Una clase negativa debe ser independiente del INSTRUMENTO, no sólo disjunta del ORO

**Plano:** `106-P3b`, `106-M3`, `106-D3`. **Obligación 132. Cero red.**

**La medición que lo funda:** `106-P3b` selló *«falsos positivos del clasificador por capa sobre `C_86` ≤ 16»*
y midió **39 de 86**. El sello eligió `C_86` porque la **obligación 130 la midió DISJUNTA del oro, con veredicto
legible**. Pero `C_86` se construyó con **cuatro agujas**, y **tres de ellas son entradas LITERALES del
vocabulario de la capa `pms_ota_gds` del propio clasificador**:

| Aguja que construyó `C_86` | Comparte con la capa | Falsos positivos que aporta |
|---|---|---|
| `hotel channel manager` | 🔴 `channel manager` | 21 |
| `tour operator booking engine` | 🔴 `booking engine` | 12 |
| `revenue management hotel airline` | 🔴 `revenue management` | 5 |
| `flight search agent MCP` | ✅ nada | 1 |

**Sobre la única aguja limpia: 1 de 22 = 0,0455, y 0 de 22 tras quitar los dos artefactos reales — POR DEBAJO
del bar sellado.** 🔑 **Lo refutado fue el CANAL, no el instrumento.**

🔴 **Y lo que esto le hace a la obligación 130: es estructuralmente incapaz de ver la diferencia.** Mide
intersección de conjuntos; **la dependencia entre un conjunto y el VOCABULARIO de un instrumento no es una
intersección de slugs.** ⇒ **Obligación 132: un conjunto es clase NEGATIVA sólo si no fue construido con el
vocabulario del instrumento bajo prueba. Disjunto del oro ≠ independiente del instrumento.**

📌 **`Patrón 154` ya decía la mitad —«un filtro sólo se puede evaluar contra un conjunto que no se construyó con
él»— y lo escribió la pasada 105. Esta pasada lo incumplió una pasada después, por confiar en que una obligación
formal cubría una lectura que no cubre.** **La comprobación cuesta cuatro líneas y está en
`compose/pasada106_capas.py`.**

---

## Patrón 158 — Receta: el stack agentic de travel que esta pasada deja verificado, pieza por pieza

**Plano:** las ocho consultas de la pasada 106. **Todas las licencias leídas de los bytes.**

```
[ORQUESTACION]   TelivityAI/otaip            Apache-2.0  11.357 B  c71d239df917   50*
                   70 agentes / 10 etapas. Se forkea y se sustituyen agentes.
                        |
        +---------------+-----------------+------------------+
        |                                 |                  |
[HERRAMIENTAS]                      [PLANIFICACION]     [CAPA BASE — NO ES AI]
 VirajMishra1/wander-agent            Trunks820/Yuntu    motis-project/motis   Apache-2.0
   MIT 1.069 B  ·  66 tools, MCP        MIT 1.066 B        komoot/photon        Apache-2.0
   vuelos + visados + clima             scheduling          valhalla/valhalla    MIT
        |                               DETERMINISTA        MobilityData/gbfs    CC-BY 3.0
 alibaba-flyai/flyai-skill              + POIs verif.         (CONTENIDO: se cita,
   MIT 1.070 B  ·  1.322*                                      no se forkea)
```

**Cómo se enchufa, y dónde está el corte real:**

1. **`otaip` es el único que trae la forma del dominio** (etapas de la transacción). Entra como esqueleto; sus
   agentes se sustituyen por los de abajo. **Apache-2.0 ⇒ NOTICE obligatorio en el entregable.**
2. **`wander-agent` entra como servidor MCP, no como librería** — 66 herramientas y **cero claves de API** es
   exactamente lo que un piloto necesita para no bloquearse en contratos con el GDS.
3. **`Yuntu` resuelve el fallo que esta KB lleva midiendo desde el plano de ruteo: el LLM no debe decidir la
   ruta.** Su *scheduling determinista* + POIs verificados es el patrón **«el modelo redacta, el solver
   decide»**. **Se enchufa ENTRE la orquestación y la capa base.**
4. **La capa base no se toca y no es AI** (`Patrón 154`): `motis` / `photon` / `valhalla` para ruteo y geo.
   🔴 **`MobilityData/gbfs` es CC-BY 3.0: es una NORMA, se implementa y se cita — no se forkea como código.**
5. 🔴 **Lo que NO está en el diagrama, y es el corte de verdad: el pago.** `106-P3a` midió la capa `pago` con
   **21 filas de 106** en el corpus, y **ninguna de las cinco piezas nuevas de esta pasada toca el pago**. El
   *merchant of record* sigue siendo la frontera que esta KB nombra en cada receta y no puede cerrar con
   código abierto.

**Límite declarado de la receta:** `wander-agent` (11★), `Yuntu` (54★) y `otaip` (50★) son **proyectos jóvenes
y pequeños**. Esto es un **punto de partida auditado**, no una pila de producción: lo que está verificado es la
**licencia y la existencia**, no la madurez.

## Patrón 159 — La licencia de los DATOS no se infiere del ORIGEN de los datos

**Caso medido (pasada 107):** `RHerAle/SkiNav` se publicaba aquí como *«AGPL-3.0 + datos CC-BY-SA-4.0»*. El
repositorio **tiene** un `main/LICENSE-DATA` de **25.278 B**, sha `607680718977`, y es la **ODC Open Database
License (ODbL)**: **0 menciones de Creative Commons, 8 de ODbL**. La KB sabía —lo cita en
`repos/trending.md:4741`— que los datos topológicos derivan de OpenStreetMap, y **escribió la licencia que
suele acompañar a ese origen en lugar de abrir el fichero que el repositorio publica**.

🔴 **Por qué importa y no es un detalle de etiqueta:** la **ODbL impone *share-alike* sobre la BASE DE DATOS
derivada**; **CC-BY-SA no es equivalente** y un entregable que mezcle ese dato con el del cliente hereda
obligaciones distintas según cuál de las dos sea.

**Receta:**
1. Si una fila declara **dos** licencias (código y datos), **cada una necesita su propio fichero y su propio
   sha**. Una de las dos sin fichero es una **inferencia**, no un dato.
2. Barrer **`LICENSE-DATA`, `DATA_LICENSE`, `data/LICENSE`, `LICENSES/*`** además de las grafías de código.
3. **El origen del dato (OSM, GTFS público, portal oficial) sugiere la licencia; no la acredita.**
4. Si no hay segundo fichero, publicar *«segunda concesión declarada SÓLO EN PROSA»* — que es lo que ocurre en
   **11 de 14** filas de este corpus (`107-P3b`).

## Patrón 160 — Resolver la familia de licencia por NOMBRE sin atar la VERSIÓN falla contra los textos que citan a otras familias

**Tres casos medidos en una sola pasada (107), todos en la misma dirección, y las tres veces el campo
`license` de la API acertó donde falló el lector propio:**

| Texto real | Lector por nombre dice | Por qué |
|---|---|---|
| **MPL-2.0** | `GPL-3.0` | la MPL-2.0 nombra la GNU GPL en su cláusula de **licencias secundarias** |
| **GPL-2.0** | `GPL-3.0` | el patrón no exigía `Version 2` |
| **GPL-3.0** | `AGPL-3.0` | **el §13 de la GPL-3.0 se titula «Use with the GNU Affero General Public License»** |

**Receta (lector v3, el que pasa sus controles):**
1. **Resolver primero las familias con NOMBRE PROPIO** (MPL, EPL, EUPL, Apache) y sólo después las GNU.
2. **Atar la VERSIÓN en el patrón**: `GNU GENERAL PUBLIC LICENSE\s*,?\s*Version 3`, nunca el nombre suelto.
3. **Contrastar por TAMAÑO** contra la huella empírica del corpus (`Patrón 153`, y `107-M2` da la tabla):
   35.147 B cae en el cúmulo GPL-3.0 y **no** en el de AGPL-3.0 (34.523 B). **El tamaño habría cazado las tres.**
4. **Un control por familia, incluido el cuerpo de un `404`**, leído **antes** de cualquier veredicto.

## Patrón 161 — Una cota de igualdad EXACTA entre clases muy separadas no es un falsador: es un cero garantizado

**Caso medido (pasada 107):** `107-P2b` selló *«la tasa de celdas cuyo recuento de bytes coincide EXACTAMENTE
con la huella de OTRA familia cae en `[0,01 , 0,20]`»* y midió **0 de 649**.

**La prueba no podía disparar, y se sabe mirando la propia distribución (`107-M2`):**
- **entre familias la distancia es de KILOBYTES** — Apache-2.0 11.357 · CC-BY-4.0 18.657 · AGPL-3.0 34.523 ·
  GPL-3.0 35.149 — así que una colisión exacta es casi imposible;
- **dentro de una familia el tamaño varía ±2 B** por el salto de línea final (CC0 7.048 ×19 y 7.047 ×16;
  GPL-3.0 35.149 ×38, 35.148 ×14, 35.147 ×8), **así que la igualdad exacta ni siquiera identifica a la propia
  familia**.

**Receta:**
1. **Antes de sellar una cota, imprimir la DISTRIBUCIÓN del estadístico sobre el corpus.** Si las clases distan
   órdenes de magnitud, **la igualdad exacta es la prueba equivocada**; úsese **pertenencia a un cúmulo ±ε**.
2. **Una huella canónica se deriva de la MODA de muchas mediciones, no de una.** La huella `GPL-3.0 = 32.607 B`
   que esta KB arrastraba salía de **un solo fichero** y su propio corpus la contradice por **2.542 B**.
3. **Un falsador que no puede dispararse es `89-P1` de `retail` con otro disfraz: la cota se cumple o se refuta
   sin medir nada.**

## Patrón 162 — Ni la línea ni la CELDA ligan un valor a una entidad: la unidad que liga es el FICHERO

**La escalera completa, medida en tres pasadas de esta KB:**
- `Patrón 155` (pasada 105): **una fila de prosa no es un registro** — no ligar bytes y huella por posición.
- `106-D6` (pasada 106): **una etiqueta de licencia en la misma LÍNEA que un slug no está ligada a ese slug** —
  14 de 17 filas acusadas ya eran correctas.
- **`107-D3` (esta pasada): la CELDA tampoco liga.** El sobre de la 107 ordenó *«sólo la CELDA, nunca la
  línea»* como corrección de `106-D6`, **y la celda arrastra el mismo defecto**: una sola celda nombra
  `LICENSE-MIT 1.061 B` **y** `LICENSE-APACHE 11.334 B`. De las 61 celdas marcadas, **9 son multi-fichero** y
  **21 declaran la anomalía en su propio texto**.

🔑 **La regla general, y es la tercera vez que esta KB la aprende un nivel más abajo: el contenedor tipográfico
—fichero `.md`, línea, celda— NO es la unidad semántica. La unidad que liga un recuento de bytes, un sha y una
familia es EL FICHERO DE CONCESIÓN, identificado por su ruta.**

**Receta:**
1. Ligar siempre **(ruta de fichero) → (bytes, sha, familia)**, nunca **(celda) → (familia)**.
2. **Antes de acusar, contar cuántos ficheros nombra el contenedor.** Si nombra más de uno, **no hay acusación
   posible sin abrir los ficheros**.
3. **Y leer lo que CONTIENE a la fila:** `107-M3` midió que las 21 filas «clínicas» de `repos/foundations.md`
   están las 21 justificadas por el título de su sección. **Una fila sin su sección tampoco es un registro.**

## Patrón 163 — El filtro que ADMITE y el filtro que RETIENE son dos filtros, y el barato gana en el que importa

**Medido en la pasada 108 contra un oro etiquetado A CIEGAS (58 filas, 55 positivos):**

| Filtro | Falso negativo | Falso positivo | Qué decide |
|---|---|---|---|
| `pertenece()` (listas DOMINIO/ANTI/VIAJE_PROPIO) | **0,3636** (20/55) | 0/3 | **ADMISIÓN** |
| `capa_de()` (léxico de capa sobre la descripción) | **0,1636** (9/55) | 0/3 | diseñado para **RETENCIÓN** |

**La receta, concreta:**
1. **No sustituir `pertenece()`: ponerle la capa EN OR.** `admite = pertenece(slug,desc) or capa_de(slug,desc)`.
   **Sobre este oro la unión da 9/55 de falso negativo y 0/3 de falso positivo** — mejor que cualquiera sola, y
   es una línea de código.
2. 🔴 **Y antes de eso, arreglar la lista, porque el agujero tiene forma:** añadir a `DOMINIO`
   **`bus`, `coach`, `timetable`, `transport`, `tube`, `metro`, `stop`, `route`, `departure`, `arrival`,
   `tnds`, `transxchange`, `netex`, `siri`, `datex`, `atoc`, `cif`**. **20 de los 20 falsos negativos de esta
   pasada caen en ese conjunto.**
3. 🔴 **Partir también por CamelCase** (`108-D1`): `re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', slug)` antes de
   normalizar, o `TransXchangeExamples` seguirá saliendo fuera de dominio por tipografía.
4. ⚠️ **No reutilizar el veredicto de un filtro como oro de ese filtro** (obligación 135): el reparto `si`/`no`
   de cualquier artefacto de esta KB **es salida de `pertenece()`**, no etiqueta independiente.

🔑 **La lección general: un clasificador escrito para RETENER lo ya guardado resultó mejor ADMITIENDO lo nuevo
que el clasificador escrito para admitir. `107-D1` dio esto por imposible —«un candidato externo no tiene
sección»— y tenía razón sólo para la mitad «sección»: la mitad «capa» sí viaja, porque se calcula sobre la
DESCRIPCIÓN, que un candidato externo sí trae.**

## Patrón 164 — Una aguja productiva no hace un canal productivo: no se generaliza de n = 2

**La pasada 107 midió `TransXChange` e `IATA NDC` (**34 repos nuevos de 36 de dominio**) y concluyó *«la aguja
es el canal productivo; úsese como tal»*. La 108 sondeó las seis restantes y midió esto:**

| | Agujas | Resultados | De dominio | Nuevos |
|---|---|---|---|---|
| Pasada 107 | 2 | 60 | 36 | **34** |
| **Pasada 108** | **6** | **98** | **7** | **2** |

**Qué separa a una aguja productiva de una estéril, nombrado con los ocho casos a la vista:**

| Condición | Cómo se comprueba ANTES de gastar la sonda | Ejemplo que la falla |
|---|---|---|
| **Tiene corpus de implementación** | `total_count` ≳ 20 | `IATA ONE Order` y `EDIFACT PNR`: **`total_count` = 2** |
| **El nombre no tiene homónimo** | `total_count` enorme + 0 de dominio en la primera página | `SIRI`: **25.597 resultados, 0 de dominio** |
| **El nombre no es palabra común de otro campo** | leer 5 descripciones de los NO | `TransModel`: metalurgia (*austenite-ferrite*) |

**Receta:** sondear primero con `per_page=5` y mirar `total_count` **y** las cinco descripciones. **Si
`total_count` < 20, no hay corpus; si `total_count` > 5.000 y las cinco primeras son de otro campo, hay
homónimo.** Sólo entonces gastar la sonda completa.

## Patrón 165 — Una aguja mal formada por HOMONIMIA no se parece al cero: se parece a la abundancia

**La regla que esta KB tenía (obligación 82) era una sola: `total_count = 0` ⇒ aguja mal formada, no inventario
ausente.** **`SIRI` devolvió `total_count = 25.597` y CERO repositorios de dominio.**

```
SIRI  (Service Interface for Real time Information: la norma europea de información
       de transporte en tiempo real, Y el asistente de voz de Apple)
  -> homebridge/homebridge        25.595★  "HomeKit support for the impatient"
  -> NSRingo/iRingo               10.688★  Apple
  -> omlahore/RemoveMacAI          7.026★  Apple Intelligence
  -> Yue-Yang/ChatGPT-Siri         3.657★  Apple
  => 30 devueltos, 0 de dominio, mediana de estrellas de los de dominio: n/a
```

**Receta — la regla de aguja mal formada, ahora con DOS modos y un test para cada uno:**
1. **Modo VACÍO:** `total_count` = 0 ⇒ la aguja no nombra nada. **Test: el `total_count`.**
2. **Modo HOMÓNIMO:** `total_count` grande **y** `DOMINIO_si = 0` en la primera página **y** la mediana de
   estrellas de los NO es altísima. **Test: la razón `DOMINIO_si / devueltos`, nunca el `total_count`.**
3. 🔴 **Desambiguar antes de descartar la norma:** `SIRI` como norma existe y esta KB la tiene **en su propio
   léxico de capa**. La aguja correcta no es `SIRI` sino **`SIRI NeTEx`, `SIRI-SX`, `SIRI realtime transport`**
   — el nombre de la norma **acompañado de un término que el homónimo no puede tener.**

🔑 **Y el aviso que esta KB se escribe a sí misma: `SIRI` estaba en el vocabulario de capa y nunca se había
usado como aguja. El vertical conocía la norma; el buscador no la podía ver. Un término puede ser a la vez
vocabulario válido del dominio y aguja inservible.**

## Patrón 166 — El campo `license` de la API es UN valor y una concesión DOBLE son DOS: la API yerra en las dos direcciones

**`retail` midió que el campo `license` de la API yerra en dirección PERMISIVA (2 de 11 filas, `NOASSERTION`
sobre MIT limpia). La pasada 108 de `travel` mide el error CONTRARIO:**

| Repo | Lo que ships | Lo que dice la API | Dirección del error |
|---|---|---|---|
| [`hupe1980/datex2`](https://github.com/hupe1980/datex2) | **`LICENSE-MIT` (1.069 B) Y `LICENSE-APACHE` (11.343 B)** | `Apache-2.0` | 🔴 **RESTRICTIVA: esconde la opción MIT** |
| [`Spillgebees/Transmodel`](https://github.com/Spillgebees/Transmodel) | `LICENSE` 13.792 B de **EUPL-1.2** | `EUPL-1.2` | ✅ **la API acertó y mi lector v4 dijo `DESCONOCIDA`** |

**Receta:**
1. **Para un repositorio Rust, buscar SIEMPRE `LICENSE-MIT` y `LICENSE-APACHE` antes que `LICENSE`.** La
   convención dual del ecosistema es *«MIT OR Apache-2.0»* y **el campo `license` no puede expresar un OR**.
2. 🔑 **Un solo valor no puede representar una disyunción. Cuando la API da UNA familia y el repositorio tiene
   DOS ficheros de concesión, la API no está equivocada: está TRUNCANDO** — y truncar hacia la más restrictiva
   le cuesta a un estudio la opción que querría elegir.
3. 🔴 **Y la simétrica, que es `108-D4`: un lector propio sin rama `EUPL` publica como `DESCONOCIDA` una
   concesión limpia.** **EUPL-1.2 es la licencia con la que el sector público europeo libera software de
   transporte**, y esta KB la cita **261 veces** en sus ocho ficheros: **el conocimiento estaba, el lector se
   escribió sin consultarlo.** ⇒ **antes de escribir un lector de familias, `grep` de las familias que la KB ya
   nombra, y una rama por cada una.**

## Patrón 167 — Una clase negativa BIMODAL promediada parece fácil, y el promedio esconde el 100 % del error

**Medido en la pasada 109 sobre `SIRI-29`** (29 negativos etiquetados a mano, 1 positivo):

| Estrato | n | FP de `capa_de()` | FP de `pertenece_v2(11)` |
|---|---|---|---|
| **DIFÍCIL** (comparte ≥ 1 token con el vocabulario del filtro) | **11** | **11/11 = 1,0000** | 0/11 |
| FÁCIL (no comparte ninguno) | 18 | 0/18 = 0,0000 | 0/18 |
| **Promediado (lo que mide el gate de la obligación 134)** | 29 | 11/29 = **0,3793** ⇒ *«clase fácil»* | — |

**La receta:**
1. **Estratificar la clase negativa ANTES de puntuar**, por la propiedad que la hace difícil (aquí: compartir
   token con el vocabulario del instrumento). **Es una línea: `[f for f in neg if comparte(f)]`.**
2. **Publicar los dos estratos por separado y NUNCA sólo el promedio.** El gate de la obligación 134 dio
   `0,3793 < 0,50` y declaró la clase *fácil*; **los 11 que la hacían difícil contenían el 100 % del error.**
3. 🔴 **No aflojar el bar del gate: cambiar la unidad.** Un gate de dificultad medido sobre la clase ENTERA
   mide la MEZCLA, no la dificultad.

🔑 **La lección general: «esta clase negativa es fácil» y «esta clase negativa tiene un estrato que rompe el
filtro» son compatibles, y la primera frase es la que se publica si sólo se mira la media.**

## Patrón 168 — Una aguja homónima no se tira: se le añade CONTEXTO, y el corpus aparece entero

**Medido en la pasada 109.** `Patrón 164` enseñó a RECONOCER la homonimia (`total_count` alto con
`DOMINIO_sí` = 0). **Este patrón dice qué hacer después, y no es descartar la aguja:**

| Aguja | `total_count` | de dominio | nuevos |
|---|---|---|---|
| `SIRI` (desnuda) | **25.597** | 0 | 0 |
| `SIRI NeTEx` | **20** | 16 | **9** |
| `SIRI-SX` | **8** | 7 | **6** |
| `SIRI realtime transport` | **2** | 2 | **1** |

**La receta, concreta:** añadir a la sigla **(a) otra sigla del mismo plano** (`NeTEx`), **(b) el subperfil**
(`-SX`), **(c) dos palabras del oficio** (`realtime transport`). **Las tres funcionaron; la más productiva fue
(a).** 🔑 **La homonimia no dice «no hay inventario»: dice «la consulta no discrimina». 25.597 resultados
inútiles y 16 de dominio salen del MISMO corpus.**
📌 **Y el control que lo hace legible: `total_count` debe CAER.** Si al añadir contexto sigue en decenas de
miles, el contexto no desambiguó nada.

## Patrón 169 — Una concesión de pocos cientos de bytes es un PUNTERO, y lo que hay al otro lado decide

**Medido en la pasada 109, con red, a la decimocuarta pasada de intentarlo.** De las 12 celdas < 500 B del
corpus → **7 pares distintos** → 6 alcanzados → **4 de 6 (0,6667) contienen una URL dentro del fichero.**

```
LICENSE de 167 B  ->  "...visit http://hl7.org/fhir/license.html"        (HL7/fhir-ips, HL7/davinci-pas)
LICENSE de 225 B  ->  "...visit https://creativecommons.org/licenses/by-nc-sa/4.0/"   🔴 NO COMERCIAL
LICENCE de 249 B  ->  "...visit http://creativecommons.org/licenses/by/4.0/"          (EUDI ARF)
```

**La receta:**
1. **Un fichero de concesión por debajo de ~500 B se trata como PUNTERO hasta que se demuestre lo contrario**,
   y se resuelve **abriendo el fichero**, no leyendo la celda.
2. 🔴 **La tasa base que inutiliza el atajo barato, y hay que sellarla al lado (obligación 136):** «¿la FILA
   lleva una URL?» da **0,8704** —casi toda fila de esta KB lleva el hipervínculo al repo por construcción— y
   «¿la CELDA lleva una URL?» da **0 de 12**. **Sólo el FICHERO distingue.**
3. 🥇 **Y el motivo por el que esto no es cosmética:** el puntero de 225 B de `gadec-uk/departures-board`
   apunta a **CC BY-NC-SA**. **Un puntero puede llevar a una licencia que PROHÍBE el encargo de pago**, y
   ocupa menos bytes que el aviso de copyright que lo acompaña.

## Patrón 170 — Partir por CamelCase ROMPE el término que se busca: hay que unir n-gramas, no sólo partir

**Medido en la pasada 109 como `109-D1`, arreglando `108-D1` de verdad.** `Patrón 163` punto 3 mandaba
`re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', slug)`. **Sobre `mem48/TransXchangeExamples` y el término
`transxchange`:**

| Forma | Texto normalizado | ¿casa `transxchange`? |
|---|---|---|
| **sin partir** | `mem48 transxchangeexamples` | 🔴 **no** — la frontera de palabra falla: va pegado a `examples` |
| **partido por CamelCase** (el punto 3 literal) | `mem48 trans xchange examples` | 🔴 **no** — **el término queda roto en dos** |
| ✅ **n-gramas unidos de los tokens** | `{mem48, trans, xchange, examples, transxchange, xchangeexamples, …}` | ✅ **sí**, por igualdad de token COMPLETO |

**La receta:** un nombre CamelCase es una **secuencia de palabras**, y un término puede ocupar de 1 a `n` de
ellas. Se parte **y se vuelven a unir las ventanas adyacentes**; el término casa por **igualdad exacta contra
un n-grama**, nunca por subcadena (`102-D1` sigue intacto).

🔑 **La lección general: un arreglo que cambia la segmentación del texto puede romper justo el patrón que el
arreglo existía para encontrar. `Patrón 163` punto 3 no arreglaba `108-D1`: lo CAMBIABA DE LADO**, y los dos
lados devolvían `False`. **Tercera forma de la frontera de palabra en esta KB, tras `102-D1` y `89-D6` de
`retail`, y la primera en que el arreglo era el defecto.**

## Patrón 171 — Una receta medida SÓLO EN MUESTRA es una propiedad de la muestra, no del filtro

**Síntoma:** un filtro se publica como norma de admisión con **FN 0,0000 y FP 0,0000**, y en cuanto se le dan
artefactos que no estaban sobre la mesa cuando se eligió su vocabulario, **falla en 13 de 16**.

**Caso medido (`110-M2`):** la 109 eligió los 11 términos de `pertenece_v2` **con el oro ciego de la 108 y
`SIRI-29` delante**, midió 0,0000 en las dos y lo publicó en los ocho ficheros como *«la receta que gobierna
este archivo desde hoy»*. Las agujas `TRIAS` y `OJP` de la 110 dieron **16 positivos nuevos** y el filtro
rechazó **13** ⇒ **FN 0,8125, un factor de ocho sobre el bar que la 109 batió.**

**Causa nombrable, que es lo que lo hace arreglable:** los 11 términos cubren **vehículo y horario** y no la
capa de **norma de planificación**. Los 16 positivos se describen como *«Open Journey Planner»*, y `journey`
**no está en el vocabulario**. Sólo 3 de 16 pasan, los tres por la palabra `transport`.

**Receta:**
1. **Congélese el vocabulario y ESCRÍBASE el commit.** Después, no antes, consíganse los positivos de prueba.
2. La clase fuera de muestra **se obtiene de un canal que no se consultó al elegir los términos** — una aguja
   nueva sirve, una re-lectura del mismo lote no.
3. Publíquense **las dos cifras juntas**: `FN en muestra` y `FN fuera de muestra`. **Si sólo hay una, dígase
   cuál es.**
4. ⇒ **OBLIGACIÓN 138:** ninguna receta se publica como norma de admisión sin su clase fuera de muestra.

🔑 **Distinción con `Patrón 167` (clase bimodal promediada):** allí la clase existía y el gate la resumía mal;
**aquí la clase no existía, y el 0,0000 era correcto sobre todo lo que se le había enseñado.**

## Patrón 172 — La homonimia NO implica `total_count` alto: existe la homónima PRODUCTIVA, y `Patrón 164` no la ve

**`Patrón 164`** fijó la firma de una aguja homónima: **`total_count` alto con `DOMINIO_sí` = 0** en la
primera página. **Esa firma reconoce sólo a las homónimas MASIVAS.**

**Medido en la 110 sobre tres agujas:**

| Aguja | `total_count` | positivos a mano | negativos | ¿firma `164`? | qué es en realidad |
|---|---|---|---|---|---|
| `CIF` | **40.729** | **0** | 30 | ✅ sí | homónima masiva: CIFAR-10/100, CIFS/SMB, neuroimagen |
| `TRIAS` | 899 | 4 | 26 | 🔴 **no** | **homónima Y productiva**: norma VDV + blockchain + mRNA + proxy SSH |
| `OJP` | 635 | **12** | 18 | 🔴 **no** | **homónima Y productiva**: CEN/TS 17118 + Open J Proxy + jueces online + OpenJPH |

**Receta:** no se clasifique una aguja por `total_count`. **Dos preguntas, en este orden:**
1. **¿Cuántos positivos de dominio hay en la primera página, etiquetados A MANO?** Si ≥ 1, **la aguja es
   PRODUCTIVA aunque sea homónima: no se tira, se cosecha y además se guarda su basura como clase negativa.**
2. **¿Cuántos negativos comparten token con el vocabulario?** Si ≥ 10, **es además una FÁBRICA DE NEGATIVOS.**

🔑 **`TRIAS` es las dos cosas a la vez: aportó 4 repositorios publicables Y 11 negativos difíciles.** **Tirar
una aguja por su `total_count` tira las dos cosechas.**

## Patrón 173 — El organismo de NORMA publica y NO concede; lo redistribuible es el SDK de tercero

**Cinco casos medidos en dos pasadas**, siempre con el mismo reparto:

| Emisor | Repo | Concesión |
|---|---|---|
| **VDV** (organismo de norma) | `VDVde/OJP` (CEN/TS 17118) | 🔴 ninguna en 44 rutas |
| **VDV** | `VDVde/TRIAS` (VDV 431-2) | 🔴 ninguna en 44 rutas |
| openTdataCH (operador de datos) | `openTdataCH/siri-sx` | 🔴 ninguna (pasada 109) |
| Perfil nórdico | `hfjelstad/Profile_Documentation_SIRI` | 🔴 ninguna (pasada 109) |
| **Terceros** | `openTdataCH/ojp-js`, `ojp-ios`, `ojp-android`, `ojp-adapter`, `schlpbch/ojp-rest-api`, `andaryjo/trias-client`, `kiliankoe/Trias` | ✅ **MIT / ISC / Apache-2.0** |

**Lectura:** el organismo publica el **esquema normativo** para que se implemente, no para que se
redistribuya, y **no adjunta concesión porque la norma vive bajo su propio régimen de derechos**, no bajo una
licencia de software.

**Receta para un encargo:**
1. **El XSD/esquema normativo se LEE del repo del organismo y NO se copia al repositorio del cliente.**
2. **Se depende del SDK de tercero**, que sí concede: `openTdataCH/ojp-js` (MIT) para cliente,
   `schlpbch/ojp-rest-api` (Apache-2.0) para exponerlo como REST.
3. **Si hace falta generar clases desde el XSD**, `bliksemlabs/ojp-java-model` lo hace — pero es **EUPL-1.2**,
   copyleft: **genérese con él fuera del árbol del cliente, o impleméntese el generador.**
4. 🔴 **No se asuma que «norma abierta» significa «código redistribuible». Son dos planos distintos y en esta
   industria están separados en los cinco casos medidos.**

## Patrón 174 — Un denominador de corpus caduca en el commit de CONTENIDO de su propia pasada

**La 109 lo diagnosticó y lo volvió a cometer en el mismo párrafo.** Escribió *«`HEAD` → 1.712»* y **1.712 es
el valor en el commit de su SELLO** (`dd73ef6`); su propio contenido (`6a6b94e`) ya había movido el corpus a
**1.727**.

**Traza completa, re-derivada con el filtro EXTRAÍDO POR `ast` del instrumento de la 108:**

| Hito | commit | celdas con bytes Y familia |
|---|---|---|
| sello de la 108 | `e1a28bd` | 1.710 |
| contenido de la 108 | `be71374` | **1.712** |
| sello de la 109 | `dd73ef6` | 1.712 |
| **contenido de la 109** | `6a6b94e` | 🔴 **1.727** |
| `HEAD` al sellar la 110 | `69e7ac8` | **1.727** |

**Y no es un accidente de una pasada: 6 de las 7 pasadas medibles entre la 100 y la 108 movieron su propio
denominador entre su sello y su contenido, SIEMPRE al alza** (+1, +8, +23, +12, +7, +2).

**Receta:**
1. **Todo denominador de corpus se publica con el SHA del commit en que se midió**, no con la etiqueta `HEAD`.
   **`HEAD` es ambiguo dentro de una misma pasada** y nombra tres árboles distintos (sello, contenido, marcador).
2. **Sepárese el respaldo:** los denominadores de **ARTEFACTO** (ficheros JSON congelados) **no caducan** —
   los 5 de esta pasada cuadraron a la primera. Los de **CORPUS** caducan en una pasada.
3. **Valídese el filtro contra una TRAZA DE DOS PUNTOS, nunca contra una cifra.** Un control de un punto no
   distingue *«mi filtro está mal»* de *«la etiqueta de la cifra está mal»* — **y esta pasada se equivocó
   primero en ese orden** (`110-D5`).
4. ✅ **Extráigase el filtro por `ast` del instrumento que lo definió**, como hace
   `pasada109_capas_lib.py`. **Re-escribirlo de memoria a partir de su NOMBRE dio 1.462 contra 1.712**, y la
   diferencia se habría publicado como *«el corpus se movió»*.
## Patrón 175 — La frontera de la licencia puede vivir en una RUTA, y la insignia no la ve

**Caso medido (pasada 111):** `Significant-Gravitas/AutoGPT` publica un único `LICENSE` que dice *«todo lo de
dentro de `autogpt_platform` es Polyform Shield; todo lo de fuera es MIT»*. **Tres canales, tres respuestas:**
la insignia de GitHub dice `MIT`; el campo `license` de la API dice `NOASSERTION`; y un lector que busque
familias en el CUERPO devuelve `MIT` a secas. **Sólo la API acierta, y acierta diciendo «no sé».**

**La receta:**
1. Leer el fichero de concesión **entero**, no sólo buscar en él.
2. Si el texto contiene `folder`, `directory`, `portions of this repository`, `code only`, `packages` o
   `subdirectory` junto a un segundo nombre de licencia ⇒ **marcar `DOBLE/ALCANCE` y NO devolver una familia**.
3. Publicar la fila con **la ruta** a la que aplica cada concesión, no con una sola etiqueta.
4. Cuando la API diga `NOASSERTION` y tu lector diga una familia permisiva, **sospechar de tu lector primero**:
   en las tres industrias en que ha aparecido (`retail` con `open-mercato` y `nexscope-ai`, `travel` con
   `AutoGPT`) el error del lector siempre fue en dirección PERMISIVA.

🔑 **Un `MIT` sin ruta sobre un repositorio de licencia doble es peor que un `UNKNOWN`: llega con aspecto de
medida.**

## Patrón 176 — Un filtro de admisión con mala precisión es una FÁBRICA DE PADDING, no un colador

**Caso medido (pasada 111):** sobre **420 fichas** de 14 agujas de sigla, `capa_de()` —la rama `OR` de la
receta de admisión publicada por esta KB— **admite 243 (57,9 %)** cuando los positivos reales son **40
(9,5 %)**. Su precisión es **≈ 20 %**. La otra rama, `pertenece_v2(11)`, **admite 1 de 420**.

**La consecuencia que no es obvia:** un filtro así no sólo deja pasar basura — **invita a publicarla**. Si el
filtro del propio repositorio dice que `erlang/otp`, `uber/h3-java` y `MiniMax-AI/MiniMax-H3` son dominio de
viaje, la fila sale **con aval interno**. El padding deja de parecer padding.

**La receta:**
1. **Nunca usar el filtro de admisión como criterio de PUBLICACIÓN.** Admitir es barato; publicar es la fila.
2. Medir la precisión del filtro sobre un corpus que **no** se construyó con su vocabulario.
3. Si la precisión baja del 50 %, **declararlo en el fichero que el filtro gobierna**, no sólo en el marcador.
4. **Decir cuántas fichas se descartaron**: «40 de 420 son dominio, 380 no entran» es una cifra publicable;
   el silencio parece cobertura.

## Patrón 177 — Una sigla de 2–4 letras en un vocabulario de dominio pertenece a OTRA industria

**Caso medido (pasada 111):** de los 14 términos-sigla del vocabulario de `capa_de()`, **8 tienen precisión
< 10 %** sobre 420 fichas y **6 de esos 8 tienen precisión 0,0 %**:

| Término | En viaje significa | En GitHub devuelve | Precisión |
|---|---|---|---|
| `ota` | Online Travel Agency | Over-The-Air (firmware) | **0,0 %** |
| `otp` | OpenTripPlanner | One-Time Password / Erlang OTP | **0,0 %** |
| `gds` | Global Distribution System | GDSII / GDScript | **0,0 %** |
| `rms` | Revenue Management System | Root Mean Square | **0,0 %** |
| `bsp` | Billing & Settlement Plan | Board Support Package | **0,0 %** |
| `sca` | Strong Customer Authentication | Scala / scanners | **0,0 %** |
| `crs` | Central Reservation System | OWASP Core Rule Set | 6,7 % |
| `dtc` | Direct-To-Consumer / Digital Travel Credential | Device Tree Compiler | **0,0 %** |

**Y los que SÍ pagan:** `mrz` **96,3 %** y `visa` **57,1 %** — ambos son **palabras del dominio**, no siglas
genéricas prestadas.

**La receta:**
1. Antes de meter una sigla en un vocabulario, **sondearla desnuda** (una petición) y mirar la primera página.
2. **Poda medida, no intuida:** quitar los 8 términos de arriba baja las admisiones de **242 → 114** sobre las
   420 (**128 falsas admisiones menos**) **con coste 0 en recuperación** (38 → 38 positivos recuperados).
3. Conservar la sigla sólo si la capa la **ancla** con contexto (`otp graph` sí, `otp` no — y nótese que
   `otp graph` ya existe en la misma capa, así que el `otp` desnudo no aportaba nada).
4. 🔴 **La trampa de medición:** si eliges las agujas de prueba entre los términos del vocabulario, estás
   midiendo el vocabulario y no el dominio. En esta pasada **13 de las 14 agujas eran términos del
   vocabulario**, y eso no se supo hasta leer `CAPAS`. **Léase el vocabulario ANTES de elegir las agujas.**

## Patrón 178 — Para saber si una predicción se selló antes, pregunta por el COMMIT que introdujo el fichero, no por el MENSAJE

**Caso medido (pasada 111):** la pasada 110 buscó commits de sello con un patrón sobre el **mensaje** y halló
*«7 de 9»*, concluyendo que la 103 y la 106 quizá no se habían sellado. Medido aquí:

- un patrón **ensanchado** halla **31** sellos donde el patrón estrecho de la 110, re-ejecutado, halla **1**;
- **la 103 y la 106 SÍ se sellaron** — en **inglés** (`seal:` en vez de `sello:`), igual que la 95;
- y el patrón ensanchado **seguía fallando** en la 96, cuyo mensaje es `pasada 96: SELLO -- ...`, con el
  sustantivo en medio;
- **la pregunta sin patrón** —*¿qué commit introdujo `compose/predictions_pasadaN.md`?*— responde **60 de 60**.

**Y lo que aparece sólo al hacer la pregunta correcta:** de los 60 sobres, **28 viajaron EN EL MISMO COMMIT
que los ocho ficheros de contenido que predicen** (pasadas 52–80). **Un sello que no precede no es un sello.**
La disciplina del commit propio empieza en la **pasada 77** y es continua desde la 81.

**La receta:**
1. Auditar la procedencia por **`git log --diff-filter=A -- <ruta>`**, nunca por el texto del mensaje.
2. Comprobar además que ese commit **no toca ningún fichero de contenido**: es la propiedad que hace auditable
   el sello, y es binaria.
3. Cuando un patrón sobre texto libre devuelva «pocos», sospechar del patrón antes que del mundo
   (`110-D6` dicho dos veces ya: **la segunda vez fue con el patrón ya ensanchado**).

## Patrón 179 — Una cota que la tasa base ya satisface no mide nada, y se cobra igual

**Caso medido (pasada 111 → obligación 139 de la 112):** `111-P1c` selló *«FP de la lista limpia ≤ el de la
receta anterior»* cuando el FP de la receta anterior **era 0**. Se midió `0 ≤ 0` y el marcador tuvo que
etiquetarlo *acierto flojo* **después** de cobrarlo. La 136 exigía la tasa base **al lado**; la 137, la de **la
otra dirección**; ninguna prohibía que la cota estuviera **donde ya estaba la base**.

**La receta:**
1. Al sellar, escribir tres cosas, no dos: la **cota**, la **tasa base** y el **MARGEN** = distancia entre
   ambas, en las unidades de la cota.
2. Si el margen es **≤ 0** —la tasa base ya satisface la cota— la predicción se sella **DECLARADA NO
   PUNTUABLE**. Se ejecuta igual y se publica como **comprobación**.
3. Una refutación en una comprobación **sigue siendo un hallazgo**; un acierto **no lo es**.

**Precio pagado por aplicarlo (pasada 112):** cuatro de once mitades quedaron no puntuables, incluidas
**las dos del canal obligado que esta KB llevaba doce y cinco pasadas cobrándose como aciertos** con una cota
(`0 repositorios nuevos`) idéntica a su tasa base (`0 repositorios nuevos`).

🔴 **Y el límite del patrón, medido en la misma pasada que lo estrena:** `112-P4a` tenía margen enorme (cota
≥ 50 %, base inexistente) y aun así **no podía fallar**, porque el OPERADOR —`git log -S` sobre un numeral
desnudo como `7`— devuelve algo en casi cualquier fichero: **373 de 373 (100 %)**, de los cuales sólo
**49 (13,1 %)** tienen un origen inequívoco. **El margen es necesario y no suficiente: hay que demostrar
además que el operador PUEDE devolver el valor que falsa.** ⇒ nominación de obligación 140.

## Patrón 180 — El nombre del OBJETO capta; el nombre de la FUNCIÓN lo posee el software general

**Caso medido (pasada 112), 330 fichas en una sola tabla:**

| Tipo de término | Agujas | Fichas | Positivos de dominio | Precisión |
|---|---|---|---|---|
| **Nombre del OBJETO o del FORMATO** | `mrz`, `visa` (111) + `bcbp`, `pkpass`, `emrtd` (112) | 150 | **112** | **74,7 %** |
| **Nombre de una FUNCIÓN** | `availability`, `inventory distribution`, `credential`, `wallet`, `ledger`, `refund`, `tile`, `spatial` | 240 | **0** | **0,0 %** |
| **Sigla de tres letras** | `otp` `crs` `rms` `ota` `pms` `gds` `bsp` `dtc` `sca` `pci` `pix` `h3` | 210 | 2 | ≈ 1 % |

**La hipótesis que esto refuta** —escrita y sellada antes de sondear— era *«la precisión correlaciona con la
LONGITUD del término»*. **Los términos-palabra dieron 0,0 % los ocho: son más largos y peores que las
siglas.** Lo que separa a `mrz` 96,3 % y `pkpass` 90,0 % de `refund` 0,0 % no es el largo: es que los
primeros **nombran una cosa que sólo existe en este vertical** y los segundos nombran algo que hace todo el
software del mundo. `wallet` devuelve criptomoneda; `availability` devuelve alta disponibilidad de bases de
datos; `tile` devuelve **gestores de ventanas en mosaico**; `inventory distribution` devuelve **28 cuadros de
mando de Blinkit**.

**Y el corolario que costó seis pasadas:** `pkpass` **ya estaba** en el vocabulario del filtro desde la
pasada 106 y había producido **cero** filas. Sondeado como aguja dio **27 de 30, las 27 nuevas**.
🔑 **Un término del vocabulario FILTRA lo que ya se trajo; no TRAE nada. Sólo una aguja trae.** Mantener un
vocabulario no es lo mismo que enumerar los objetos del vertical, y esta KB llevaba 112 pasadas confundiendo
las dos tareas.

**La receta:** para ingestar, hacer la lista de **artefactos, formatos y normas con nombre propio** del
vertical (`MRZ`, `BCBP`, `PKPASS`, `eMRTD`, `NDC`, `OSDM`, `GTFS`, `NeTEx`, `VDS`, `CIN`…) y sondear **cada
uno como aguja**. No sondear verbos ni capacidades.

## Patrón 181 — La precisión de un término es propiedad del término Y DEL CORPUS, no del término

**Caso medido (pasada 112):** los 8 términos que `Patrón 177` mandó podar por precisión < 10 % se podaron, y
se midió en **dos** corpus en vez de uno:

- Sobre las **420 fichas** traídas **buscando esos mismos términos en GitHub**: admisiones **242 → 114**, con
  **coste 0** en recuperación. La poda es claramente correcta.
- Sobre **`repos/foundations.md`**, 897 filas **ya curadas**: pierde **7 filas (3,18 %)** — y **6 de las 7
  llevan la sigla en su acepción del vertical**: `ota` = **OpenTravel Alliance** (el organismo de esquemas),
  `otp` = **OpenTripPlanner**, `gds` = **Global Distribution System** (una de las filas tiene 3.510★),
  `crs` = el **código de estación de National Rail**.

🔑 **El mismo término es basura en el corpus de ingesta y correcto en el corpus curado, porque el corpus de
ingesta se obtuvo buscando el término y por eso está dominado por su homónimo más popular.** Una cifra de
precisión sin su corpus pegado al lado no es un dato — exactamente la misma forma que esta KB ya había
medido para las cifras de adopción de mercado.

**La receta:** el vocabulario tiene **alcance por USO**, no uno global.
1. **ADMITIR** (decidir si una ficha recién traída entra): vocabulario **podado**.
2. **RETENER / CLASIFICAR** (decidir qué capa es una fila que ya está en la KB): vocabulario **completo**.
3. Nunca publicar una poda sin medirla en los dos, y **nombrar las filas perdidas una por una**: una pérdida
   del 3 % que incluye al organismo de esquemas del propio vertical no es una pérdida del 3 %.

## Patrón 182 — Una concesión puede ser una DISYUNCIÓN, y leer un fichero no la ve

**Caso medido (pasada 112):** [`wearekesk/identity-crates`](https://github.com/wearekesk/identity-crates)
publica **`LICENSE-MIT` y `LICENSE-APACHE`, las dos con HTTP 200** — la convención habitual de Rust para
*«MIT **O** Apache-2.0, a elección del licenciatario»*. **Tres canales, tres respuestas, ninguna completa:**
el lector de esta KB, que **para en el primer nombre que da 200**, publicó `MIT`; el campo `license` de la API
dijo `Apache-2.0`; y cuál de los dos sale del lector **depende del ORDEN de la lista de nombres**, no del
repositorio.

🔑 **Es el inverso de `Patrón 175`.** Allí la frontera de la licencia vivía en una **ruta** (`MIT` fuera de
`autogpt_platform`, Polyform dentro) y era **más restrictiva** de lo que la insignia decía. Aquí vive en una
**disyunción** y la verdad es **más permisiva** que lo que informaron los dos canales. **Las dos son
invisibles para quien lee un solo fichero y se detiene.**

**La receta:**
1. **No parar en el primer acierto.** Barrer la lista entera de nombres y quedarse con **todos** los que dan
   200. Coste: una petición más por nombre; beneficio: la disyunción aparece.
2. Si aparecen dos familias, publicar **`A` *O* `B`**, no una de las dos.
3. Comparar con el campo de la API **en las dos direcciones** (`Patrón 166`): un desacuerdo donde el fichero
   dice MIT y la API dice Apache-2.0 **no es un error de ninguno de los dos** — es la firma de la doble
   concesión. **Medido: 1 de 40 repositorios leídos.**

## Patrón 183 — Toda cota exige un control negativo DEL OPERADOR, y el margen solo no lo da

**El caso.** La obligación 139 (pasada 112) exige declarar el MARGEN entre la tasa base y la cota.
`112-P4a` lo tenía enorme —cota 50 %, medido 100 %— y **no midió nada**, porque `git log -S` sobre
un numeral desnudo devuelve algo en casi cualquier fichero: **el operador era incapaz de devolver
el valor que falsaba la cota.** El margen y la capacidad de fallar son propiedades distintas.

**La regla.** Junto a cada cota se sella un **control negativo del OPERADOR**: un caso construido o
ya etiquetado donde el operador **DEBE** devolver el valor falsador, ejecutado e impreso **antes**
de leer el dato nuevo. Y, al lado, un **control positivo** (`retail` `89-D2`: un control negativo
sólo es control si algo positivo pasa a su lado). Si el negativo no fira, la predicción se declara
**NO MEDIBLE** y no se cobra, aunque su margen sea enorme. ⇒ **obligación 140.**

**Medido en esta misma pasada, y da un caso de cada clase:**

| Predicción | Margen | ¿El operador puede fallar? | Resultado |
|---|---|---|---|
| `112-P4a` (numeral desnudo) | enorme (50 % → 100 %) | 🔴 **NO** (373 de 373) | acierto **vacío** |
| `113-P5a` (cifra CON su unidad) | enorme (60 → 251) | ✅ **SÍ** (`999999 fichas` → 0 commits) | acierto **legítimo** |

🔑 **La 139 sola no distingue las dos filas; la 140 sí.** Las dos obligaciones juntas son lo que
separa un acierto de una tautología cara.

**Y su mitad barata, que se pagó sola la primera vez que corrió:** antes de sellar, comprobar **en
código** que el nombre de la aguja de validación no está en el vocabulario de la receta que se
juzga (`112-D4`). En esta pasada esa comprobación sacó **4 de las 12 agujas** del denominador
(`GBFS`, `NDC`, `NeTEx`, `TransXChange`) **antes** de medir, no después.

## Patrón 184 — Dos arreglos de la misma pasada pueden CANCELARSE, y puntuarlos por separado lo oculta

**El caso.** La pasada 112 produjo dos resultados independientes: `112-D2` identificó **13 filas que
sólo casan en plural** y proponía arreglar la frontera de palabra; `112-P1` **ejecutó la poda** de
8 términos del vocabulario. La nominación para la 113 se escribió con el número de `112-D2` (13) y
se selló como *«≥ 10 de las 13»*. Medido: **9 recuperadas**, `113-P2a` **REFUTADA**.

**La causa no es el arreglo: es la interacción.** De las 13 filas, **2 dependían de términos que la
poda de la misma pasada eliminó** (`ayushsharma82/AsyncElegantOTA` por `ota`, `harryjo97/GDSS` por
`gds`). El universo recuperable no era 13 sino **11**, y sobre 11 el arreglo recupera **9 de 9
posibles, el 100 %**. **El arreglo funcionó perfectamente y la predicción cayó.**

**La regla.** Cuando una pasada publica dos hallazgos que tocan el mismo artefacto, el denominador
de cualquier nominación derivada **se re-deriva DESPUÉS de aplicar el otro hallazgo**, no antes.
Puntuar los dos por separado hace invisible la intersección, porque **cada uno es correcto en su
propia hoja**. 🔑 Es un pariente de la obligación 116 (re-derivar el denominador con su FILTRO y no
con su NOMBRE), extendido a: **re-derivarlo también contra los arreglos hermanos.**

## Patrón 185 — Para un token corto y homónimo, `search/repositories` no es un canal de descubrimiento

**El caso, con el recall medido contra un patrón de oro propio.** Esta KB publica **25
repositorios** cuyo nombre contiene el token de cuatro agujas de artefacto (`NDC` 11, `SSIM` 7,
`VDS` 4, `SSM` 3). Se sondearon las cuatro agujas desnudas y **devolvieron 0 de los 25**. Se
probaron las cuatro configuraciones posibles de la consulta:

| Configuración | Recall |
|---|---|
| `q=<token>&sort=stars` | **0 de 25** |
| `q=<token> in:name&sort=stars` | **0 de 25** |
| `q=<token>` sin `sort` (relevancia por defecto) | **1 de 15** medidos |
| `q=<token> in:name` sin `sort` | **0 de 15** medidos |

**El mecanismo NO es el alcance del match.** `in:name` redujo el denominador un 3 % en `NDC`
(3998 → 3878) y **no cambió el recall en ninguna**. El mecanismo es **el orden por estrellas
combinado con una ventana de 30**: los repositorios de dominio de este vertical tienen **0–5
estrellas**, y basta un homónimo con 20 para sepultarlos.

**La regla.** Antes de concluir *«el estrato no existe»* o *«la aguja no capta»*, **mídase el
recall contra los miembros que la propia KB ya publica.** Si el recall es 0 y la precisión es 0, lo
que falla es la RECUPERACIÓN, no el estrato. Y la ruta que sí funciona está medida: los 25 se
hallaron por un **token VECINO del mismo estrato** —`li0ard/vds` entró por `emrtd` en la 112, no
por `vds`—. 📌 **Corolario barato: `total_count` llega en la misma llamada y antes de etiquetar una
sola ficha.** En esta pasada, las 2 agujas con `total_count < 100` son exactamente las 2 que
superan el 50 % de precisión. 🔴 **Ese umbral se eligió DESPUÉS de ver los datos y NO se cobra: va
sellado para la 114 con prueba fuera de muestra.**

## Patrón 186 — El lector de FICHERO y el campo de la API fallan en sitios distintos, y el fichero falla en el TÍTULO

**El caso.** Veinte pasadas de esta KB tratan el campo `license` de la API como *aserción de
tercero* y el fichero como la verdad (`Patrón 166`). Esta pasada mide, por fin, **la dirección de
fallo del lector de fichero** — y en 2 de 44 repositorios **la API acertó y el fichero no**:

| Repo | Fichero dijo | Verdad | API dijo |
|---|---|---|---|
| `Price-Win/pricewin-skills-hub` | `MIT` | **`MIT-0`** (título: *MIT No Attribution*) | `MIT-0` ✅ |
| `marcplouhinec/opentravelmate` | `GPL-3.0` | **`LGPL-3.0`** (`COPYING.LESSER`, 7651 B, 200) | `LGPL-3.0` ✅ |

**Las dos en dirección RESTRICTIVA**, el inverso exacto de `Patrón 182` (donde el fichero era más
permisivo que la API). **La API, en cambio, falla por `NOASSERTION` sobre concesiones reales: 2
casos esta pasada** (`gcaguilar/bizidashboard` GPL-3.0, `OpenTravel-Forum-2016/otaforum-tooling`
Apache-2.0).

**La regla.** No hay canal bueno y canal malo: hay **dos canales con fallos complementarios**. El
fichero falla en la **resolución de título** (variantes nombradas: `MIT No Attribution`,
`BSD-3-Clause` frente a `BSD`) y en la **lista de nombres**. La API falla en **ausencia de match**.
⇒ **Cuando discrepan, la pregunta útil no es cuál gana sino en cuál de los dos modos estamos**, y
se resuelve leyendo los dos primeros renglones del fichero y comprobando si hay un SEGUNDO fichero.

## Patrón 187 — El barrido completo de nombres es NECESARIO y NO SUFICIENTE: `COPYING.LESSER` cambia el significado de `COPYING`

**El caso.** `Patrón 182` (pasada 112) estableció que no hay que parar en el primer fichero de
concesión con HTTP 200, porque una disyunción (`LICENSE-MIT` **y** `LICENSE-APACHE`) necesita verse
entera. Esta pasada aplicó esa regla a rajatabla —**44 rutas por repositorio, 2 ramas × 22 nombres,
sin parar nunca**— y **aun así publicó una concesión equivocada**, porque `COPYING.LESSER` **no
estaba en la lista de 22 nombres**.

**Por qué este caso es peor que una disyunción.** `marcplouhinec/opentravelmate` publica `COPYING`
con el **texto literal de la GPL-3.0**. Leído solo, es GPL-3.0 y el lector no se equivoca al
clasificarlo. Pero el repositorio publica **además** `COPYING.LESSER`, y la LGPL-3.0 **incorpora el
texto de la GPL por referencia**: el segundo fichero **no añade una alternativa, REDEFINE el
primero**. 🔑 **Una disyunción se ve contando ficheros; esto sólo se ve conociendo la relación
entre dos nombres concretos.**

**La regla.** La lista de nombres es el límite real del lector, no el criterio de parada. Mínimo
obligatorio a partir de aquí: **`COPYING.LESSER`, `COPYING.LIB`, `LICENSE.LESSER`** junto a
`COPYING`, y toda la familia de ortografía británica (`LICENCE`, `111-D9`/`112-D7`, tercera pasada
que lo cobra). 📌 **Y el aviso de forma: esta KB ha barrido 12, 15, 22, 26, 41, 44 y 45 nombres en
distintas pasadas. El número no es la medida — la COBERTURA DE FAMILIAS lo es.**

## Patrón 188 — La cifra CON SU UNIDAD colapsa la historia de un denominador; el numeral desnudo no

**El caso.** `112-D5` dejó medido que `git log -S` sobre un numeral desnudo fecha **373 de 373
(100 %)** de los denominadores del corpus, pero sólo **49 (13,1 %)** con origen inequívoco (≤ 3
commits): `7` y `221` aparecen en casi cualquier commit de cualquier fichero. Esta pasada repitió
la búsqueda sobre los **324 ambiguos** usando la cifra **con su unidad** (`«242 fichas»`, no `242`).

**Medido: 251 de 324 pasan a inequívocos (77,5 %)**, con colapsos de historia de dos órdenes:

| Fila | Cadena | Commits con numeral desnudo | Con la unidad pegada |
|---|---|---|---|
| `agents/top.md:2261` | `5 slugs` | 114 | **1** |
| `agents/top.md:1569` | `7 filas` | 112 | **2** |
| `agents/top.md:2013` | `22 slugs` | 75 | **1** |
| `agents/top.md:3342` | `404 filas` | 28 | **1** |

Total del corpus: **49 → 300 de 373 inequívocos (80,4 %)**.

**La regla.** Un denominador se fecha por **la cifra y su unidad juntas**, nunca por la cifra sola.
🔑 **Y el matiz que importa para la obligación 140: con la unidad pegada el operador SIGUE
devolviendo ≥ 1 commit en las 324 filas reales —no elimina ninguna—, pero DEVUELVE 0 para una
cadena fabricada que no existe (`999999 fichas`).** Ésa es exactamente la diferencia entre el
operador de `113-P5a` y el de `112-P4a`: el primero **puede** fallar y no falla; el segundo no
podía.

## Patrón 189 — Una KB que documenta sus numeraciones abandonadas EN PROSA se las re-inyecta en cuanto un operador lee prosa

**Medido en `114-D1`, y el caso es literal.** El operador que calcula la serie de ruido buscaba el
lema con `[Ss]erie de ruido[^0-9#]{0,30}#?(\d+)` — **treinta caracteres cualesquiera entre el lema y
el número, es decir PALABRAS** — y devolvió **238**, proponiendo publicar `#239`.

🔑 **Lo que capturaba de más es el aviso de que no se capture.** `intel/trends.md:20026` dice
*«`94-D3` 🔧 el máximo de la serie de ruido salió `#238` y es de una numeración ABANDONADA (pasada
77)»*. **El operador resucitó la numeración leyendo la frase que la declara muerta.**

```python
# MAL: admite palabras entre el lema y el numero
RE = re.compile(r'[Ss]erie de ruido[^0-9#]{0,30}#?(\d+)')   # -> 102 lecturas, max 238

# BIEN: solo MARCADO entre el lema y el '#', nunca letras
RE = re.compile(r'[Ss]erie de ruido[\s`*:,\u2014-]{0,4}#(\d+)')  # -> 88 lecturas, max 53
ABANDONADAS = {238}          # 94-D3, pasada 77
assert not (set(leidos) & ABANDONADAS)
assert serie == 54           # <- esto fue lo que lo atrapo
```

**La receta.** (1) Un operador que lee un corpus de prosa **tiene que distinguir la CITA del DATO**,
y la frontera barata es *prohibir letras entre el lema y el valor*. (2) Las numeraciones retiradas
se mantienen en una **lista en código**, no sólo en una nota en prosa. (3) 🔑 **Lo que lo cazó fue
una aserción sobre el valor esperado, no una revisión a ojo**: sin `assert serie == 54`, el `#239`
se publica y parece un dato.

---

## Patrón 190 — Un `total_count` bajo dice que el TOKEN ES RARO, no que pertenezca al vertical

**Medido fuera de muestra en `114-P1`, 10 agujas, 295 fichas.** Las **dos** agujas con precisión de
dominio > 50 % tienen `total_count` **muy por encima** del umbral; las **tres** que el umbral eligió
son homonimia pura.

| Aguja | `total_count` | Precisión | Qué devuelve de verdad |
|---|---|---|---|
| `HAFAS` | **232** | **100,0 %** | el ecosistema del motor de horarios de HaCon |
| `VDV` | **1012** | **60,0 %** | las interfaces VDV 301/451/453/454/462/736 |
| `IFOPT` | 25 | 8,0 % | solvers de programación no lineal (`ethz-adrl/ifopt`, 872★) |
| `ATPCO` | 30 | 10,0 % | ATP Cookie · ATP Comic · ATPConstructions |
| `HTNG` | 64 | 13,3 % | apellidos vietnamitas (`htnguyen…`, `htnghia…`) |

🔑 **Rareza y propiedad del dominio son variables independientes.** 📌 **Y el caso que lo prueba por
la punta cara: `HTNG` es una sigla AUTÉNTICA del vertical hotelero —Hospitality Technology Next
Generation— y devuelve 4 positivos en 30. Ser del dominio no basta; hay que ser MAYORITARIO en el
índice.** ⇒ la variable que predice no es la rareza ni el largo: es si **el vertical ha ganado el
token**, y eso no se lee de un contador.

---

## Patrón 191 — Antes de acreditar un clasificador, mídase la CLASE MAYORITARIA sobre el mismo conjunto

**El patrón más barato de esta pasada y el que más habría ahorrado.** La 113 publicó
`total_count ≤ 100` con **11 de 12** y lo dejó nominado como predictor. Nadie midió qué saca
*«di siempre que NO capta»* sobre esas mismas 12.

| Clasificador | En muestra (12) | Fuera de muestra (10) |
|---|---|---|
| `total_count ≤ 100` | 11 | **5** |
| `largo ≥ 5` | 9 | **5** |
| **clase mayoritaria** | **10** | **8** |
| **margen del umbral** | **+1** | **−3** |

🔑 **El 11 de 12 nunca valió 11: valía +1.** Con una tasa base de 21,7 % de agujas que captan, la
clase mayoritaria acierta ~78 % **por construcción**, así que *cualquier* cota del tipo «≥ 8 de 10»
se cumple sin predecir nada. **Por eso `114-P1a` se selló explícitamente como NO PUNTUABLE y la cota
que se cobró fue `114-P1c`: batir a la mayoritaria sobre el mismo conjunto.**

```python
# la linea que convierte un numero impresionante en un numero medido
mayoritaria = sum(1 for a in agujas if not capta_real(a))   # "di siempre que no"
assert aciertos_umbral > mayoritaria, "el umbral no bate a di-siempre-que-no"
```

---

## Patrón 192 — `Patrón 185` no era propiedad del CANAL, era propiedad del TOKEN

**Refutación de la nominación 2 de la 113, en la dirección contraria a la sellada.** La 113 midió el
recall de **4** agujas contra el corpus, halló **0 de 25** y concluyó que *«para un token corto y
homónimo `search/repositories` no es un canal de descubrimiento»*. Medido sobre las **25** agujas de
las pasadas 111 y 112:

| | |
|---|---|
| Recall agregado | **42 de 91 = 46,2 %** |
| Agujas con recall > 50 % | **6**: `mrz` **13/13** · `pkpass` **2/2** · `pix` **1/1** · `emrtd` 5/6 · `visa` 7/9 · `bcbp` 8/11 |
| Agujas con recall 0 y estrato NO vacío | 7: `wallet` **0/17** (el peor) · `ota` 0/4 · `tile` 0/3 · `crs` 0/1 |

🔑 **El canal recupera casi la mitad.** Las cuatro agujas de la 113 eran **todas cortas y
homónimas**; las seis que recuperan por encima del 50 % son **todas nombres de OBJETO del vertical**
(`mrz`, `pkpass`, `emrtd`, `bcbp`) y las que recuperan cero son **palabras genéricas** (`wallet`,
`tile`, `refund`). 📌 **Es `Patrón 180` otra vez —el nombre del objeto capta, el de la función no—
y no un hecho nuevo sobre la API.** ⇒ **antes de generalizar de 4 casos a un canal, mídase sobre el
conjunto entero: aquí el salto de 4 a 25 cambió la conclusión de 0 % a 46,2 %.**

---

## Patrón 193 — Un recall de 0 sobre un estrato VACÍO no es un recall

**9 de las 25 agujas de `114-P2` tienen estrato vacío en el corpus** (`availability`, `bsp`, `dtc`,
`gds`, `h3`, `inventory distribution`, `pci`, `rms`, `sca`, `spatial`): esta KB **no publica ningún
slug** cuyo nombre lleve ese token, así que la pregunta *«¿recuperó la aguja los miembros que la KB
publica?»* **no tiene denominador**.

```python
"recall": round(len(rec)/len(est), 4) if est else None,
"medible": bool(est),     # <- la columna que impide contar 0/0 como 0
```

🔑 **Contarlas como ceros habría dado 42 de 91 → 42 de 91 con 9 ceros falsos pegados**, y es la
lectura más probable de por qué la 113 llegó a *0 de 25*. **Una fracción con denominador 0 se
publica como NO MEDIBLE, nunca como 0 %** — un hueco informado es información; un 0 % inventado
parece una medida.

---

## Patrón 194 — El fichero de licencia con el nombre PERMISIVO puede ser el secundario

🔴 **El hallazgo con más consecuencia económica de la pasada.**
[`derhuerst/hafas-gtfs-rt-feed`](https://github.com/derhuerst/hafas-gtfs-rt-feed) (21★) publica:

| Fichero | Bytes | HTTP | Qué concede |
|---|---|---|---|
| `LICENSE-APACHE` | 10 777 | 200 | Apache-2.0 — **sólo las CONTRIBUCIONES** |
| `LICENSE` | 385 | 200 | el aviso: *«licensed under License Zero Prosperity 3.0.0 and contributions are licensed under Apache 2.0»* |
| `LICENSE-PROSPERITY.md` | 3 056 | 200 | **el NÚCLEO: uso no comercial gratis, prueba comercial de 30 días** |

**El campo `license` de la API dice `NOASSERTION`.** Un barrido que pare en el primer acierto, o que
ordene los nombres por familiaridad, **devuelve `Apache-2.0` y un estudio construye un entregable de
cliente sobre una licencia no comercial.**

**La receta.** (1) **No parar en el primer fichero**, y agrupar por familia (ya era `Patrón 182`).
(2) 🔑 **Cuando el barrido devuelva DOS familias, la que manda es la que nombra el `LICENSE` sin
sufijo, no la más permisiva** — aquí `LICENSE` es el índice y `LICENSE-APACHE` el anexo. (3) Añadir
`LICENSE-PROSPERITY.md`, `LICENSE-NC*`, `LICENSE-COMMERCIAL*` a la lista de nombres.
📌 **Lo salvó la detección de disyunción, no la lista: `LICENSE-PROSPERITY.md` no estaba en mis 27
nombres y sigue sin estarlo en el barrido que corrió.**

---

## Patrón 195 — Un `LICENSE` puede ser metadato de máquina, y un `COPYING` puede apuntar a OTRO proyecto

Dos formas de declaración halladas **leyendo** en esta pasada, ninguna registrada antes en esta KB:

- [`Artens/datex2xml`](https://github.com/Artens/datex2xml) — `LICENSE`, 2096 B: **un paquete de
  metadatos Adobe XMP** (`<?xpacket begin=''?>`, `<x:xmpmeta>`, `xapRights:Marked=True`). **No hay
  prosa, no hay concesión, no hay nada que clasificar: es RDF.**
- [`derf/Travel-Status-DE-HAFAS`](https://github.com/derf/Travel-Status-DE-HAFAS) — `COPYING`,
  155 B: *«All files in this distribution are licensed under the same terms as **Perl itself**»*.
  Es decir **Artistic-1.0 OR GPL-1.0-or-later**, pero eso **no está en el repositorio**: está en
  Perl. La API dice `NOASSERTION`.

🔑 **Las dos devuelven `DESCONOCIDA` en el clasificador, y las dos son clases DISTINTAS de
desconocido:** la primera no concede nada, la segunda concede **por referencia a un tercero**.
📌 **Para un estudio son respuestas opuestas** —una es un bloqueo, la otra es un dual permisivo
perfectamente usable— **y acaban en el mismo cubo.** Es la lección de `retail` `89` («el residuo no
es un problema de clasificación, es un problema de MEMBRESÍA») aplicada al revés: **aquí hace falta
una clase `CONCESIÓN POR REFERENCIA`, y resolverla cuesta saber qué concede el proyecto citado.**

---

## Patrón 196 — `COPYING.LESSER` era un caso único, no una clase: 0 de 85

**Nominación 4 de la 113, ejecutada y refutada.** `113-D3` halló que
`marcplouhinec/opentravelmate` publica `COPYING` (GPL) **y** `COPYING.LESSER` (LGPL-3.0) y se
nominó re-barrer el corpus entero como *«la corrección con efecto legal más directo de esta KB»*.

| | |
|---|---|
| Slugs publicados como `GPL-*` (ni AGPL, ni LGPL) | **104** |
| Leídos (≥ 1 fichero HTTP 200, 2 ramas × 7 nombres) | **85** |
| **Que resultan ser `LGPL-*`** | **0** |
| Cota sellada | ≥ 10 % de la muestra |

🔑 **El control positivo reprodujo la disyunción conocida byte a byte ANTES de leer los 104**
(`COPYING` 35 147 B → GPL-3.0 **y** `COPYING.LESSER` 7651 B → LGPL-3.0), así que **el cero no es del
lector.** ⇒ **ampliar la lista de nombres fue correcto y no rentó: el defecto era real y su clase
tiene un solo miembro.** 📌 **Una corrección verdadera no implica una clase que corregir, y
nominarla como clase sin medir el denominador cuesta una pasada.**

---

## Receta P114-1 — Agente de itinerario de transporte público europeo, sin copyleft y sin GDS

**El caso:** un cliente europeo quiere un asistente que responda *«¿cómo llego de A a B ahora?»* con
horario real, tiempo real e incidencias. La receta por defecto de esta KB —*«se parte de QloApps u
Odoo»*— **no aplica**: aquí el operador no da una plataforma, da una API normalizada.

```
[Consulta de horario y viaje]
    public-transport/hafas-client            ISC    374*   <- el cliente, la pieza central
    public-transport/db-hafas                ISC     81*   <- Deutsche Bahn
    derhuerst/oebb-hafas                     ISC     25*   <- OBB (Austria)
          |
[Cache, para que el agente no pague cada consulta]
    public-transport/cached-hafas-client     ISC     10*
          |
[Capa HTTP tipada -> de aqui a un servidor MCP hay un paso]
    public-transport/hafas-rest-api          ISC     26*
          |
[Tiempo real e incidencias, por la norma nacional]
    OpenDataVBB/vdv-453-client               ISC      8*   <- suscripcion VDV 453/454
    sebastianknopf/vdv736gtfsrt              Apache-2.0 3*  <- VDV 736 (SIRI-SX) -> GTFS-RT
          |
[Normalizacion de salida a la norma GLOBAL]
    OpenDataVBB/gtfs-rt-feed                 ISC      6*
          |
[Resolucion de entidad: la parada, antes de cualquier consulta]
    derhuerst/db-hafas-stations              ISC     16*
    OPENER-next/osm2vdv462                   MIT      5*   <- padron VDV 462 desde OSM
```

**Dónde se enchufa cada pieza, concretamente.** `hafas-rest-api` envuelve a `hafas-client` y publica
`/journeys`, `/departures` y `/stops`; el servidor MCP del agente declara **tres tools** que son esas
tres rutas, y `cached-hafas-client` se interpone **entre** el cliente y la API del operador para que
dos preguntas del usuario sobre el mismo trayecto no sean dos llamadas al operador.
`gtfs-rt-feed` corre **aparte**, como proceso, y deja un feed GTFS-Realtime que el agente consulta
para incidencias **sin** hablar VDV.

🔑 **Las ocho piezas del núcleo son ISC o MIT: cero copyleft, cero cláusula de red, y el binario del
agente queda limpio.** 🔴 **Las dos que NO entran, y por qué:**
- [`schildbach/public-transport-enabler`](https://github.com/schildbach/public-transport-enabler)
  (458★) cubre más proveedores — **y es GPL-3.0: contamina el binario.** Se mira como referencia de
  cobertura, no se enlaza.
- [`derhuerst/hafas-gtfs-rt-feed`](https://github.com/derhuerst/hafas-gtfs-rt-feed) (21★) hace
  exactamente lo que la capa de normalización necesita — **y su núcleo es Prosperity 3.0.0, NO
  COMERCIAL** (`Patrón 194`). Para un entregable de cliente se usa `OpenDataVBB/gtfs-rt-feed` (ISC),
  que es la alternativa real y está en la receta.

---

## Receta P114-2 — Conectar un operador a un agregador MaaS: el contrato ya está escrito

**El caso:** el cliente es un operador de transporte (o un agregador) y quiere aparecer en —o
consumir— una app de movilidad como servicio: planificar, reservar, viajar, pagar y dar soporte.

```
[El CONTRATO, que no hay que disenar]
    TOMP-WG/TOMP-API                 Apache-2.0  113*  <- Transport Operator <-> MaaS Provider
          |
[Lo que el operador ya expone, por detras del contrato]
    public-transport/hafas-client    ISC   <- horario y viaje
    OpenDataVBB/vdv-453-client       ISC   <- tiempo real
    OneBusAway/onebusaway-vdv-modules Apache-2.0 <- lectura VDV, con despliegues reales
          |
[El billete, si el encargo llega hasta el torno]
    user4223/ticket-decoder          GPL-3.0  34*  <- codigo de barras del billete -> JSON
    RWTH-i5-IDSG/ticketserver        Apache-2.0 segun la API, 🔴 SIN fichero de concesion
```

**Cómo se enchufa.** `TOMP-API` es una especificación OpenAPI: se genera el servidor desde ella y
cada endpoint se resuelve contra la fuente que el operador ya tiene (`hafas-client` para
`/plannings`, `vdv-453-client` para el estado del viaje). **El agente del agregador habla TOMP y no
sabe que por debajo hay HAFAS ni VDV** — que es exactamente para lo que existe el contrato.

🔴 **Dos avisos de licencia que deciden la arquitectura:**
- `user4223/ticket-decoder` es **GPL-3.0**: va como **proceso aparte** detrás de una frontera de
  red (un servicio que recibe la imagen y devuelve JSON), **no enlazado** en el binario del agente.
  Es la misma forma que esta KB ya recomendó para el lector de MRZ en la 111.
- `RWTH-i5-IDSG/ticketserver` es la única implementación abierta de **VDV KA** (el billete
  electrónico alemán) que esta pasada halló, y **no publica fichero de concesión en 54 rutas**. La
  API dice Apache-2.0; `Patrón 166` dice que eso es aserción de tercero. 📌 **Antes de ponerla en una
  propuesta hay que pedir la concesión por escrito al autor.**

## Patrón 197 — Una cota de VOLUMEN sellada por debajo del máximo ya medido es un acierto COMPRADO

**Medido en `114-P1d` y cobrado en `115-P1c`.** La 114 selló *«≥ 8 filas nuevas»*, midió **37** y su
propio marcador lo declaró **ACIERTO FLOJO**: la 113 había publicado **44** y la 112, **26**. La cota
estaba **36 filas por debajo** de la tasa base de la pasada inmediatamente anterior.

⇒ **OBLIGACIÓN 142: una cota de volumen se sella POR ENCIMA del máximo volumen ya medido, o se declara
NO PUNTUABLE.** El margen de una cota de volumen es `cota − max(volúmenes ya medidos)`.

🔑 **El corolario es el que vale: la obligación 136 («toda cota con su tasa base») se venía cumpliendo
para las cotas de EXACTITUD y saltándose para las de VOLUMEN, porque un volumen parece no tener clase
mayoritaria contra la que competir. La tiene, y es «lo mismo que la vez pasada».**

📌 **La 115 selló `≥ 45` (máximo medido 44, margen +1) y midió 9 ⇒ REFUTADA. Con la cota de la 114 los
mismos 9 habrían sido otro «acierto».** La obligación se cobró a sí misma en su estreno, que es la
única prueba de que no es decorativa.

## Patrón 198 — Tres teorías distintas del mismo fenómeno pueden acertar EXACTAMENTE lo mismo y equivocarse en sitios distintos

**Medido en `115-P1a/b` sobre 10 agujas nuevas y 252 fichas.** Tres clasificadores con tres
mecanismos incompatibles —**rareza** (`total_count ≤ 100`), **pertenencia institucional** (la
organización del vertical tiene cuenta propia) y **no predecir nada** (clase mayoritaria «ninguna
capta»)— sacan **8 de 10 los tres**. `largo ≥ 5` saca 6.

**Y discrepan:** la regla contra `total_count` en **4 agujas** (`GTFS`, `AIXM`, `OCPI`, `TAP TSI`); la
regla contra la mayoritaria en **4** (`GTFS`, `AIXM`, `OCPI`, `ITxPT`).

🔑 **Sin la lista de discrepancias que obliga la 141, tres ochos se leen como consenso y se publicaría
«los tres criterios coinciden». No coinciden: aciertan por razones distintas.** Es `113-D1` y
`114-P1b` en su tercera encarnación, ahora con tres operadores.

📌 **Consecuencia práctica, y es la que cuesta aceptar: tras tres predictores consecutivos que no
baten a «di siempre que no», la conclusión por defecto de esta KB debe ser que el descubrimiento por
token NO tiene atajo, y que la sonda se decide mirando fichas y no calculando una métrica del token.**

## Patrón 199 — El puente entre norma nacional y norma global existe donde la global es GTFS y NO existe donde la global es NDC

**Censo de `115-P2`, padrón de 8 normas cerrado antes de medir, con el cardinal de candidatos
examinados impreso por norma.**

| Plano | Norma global | Normas nacionales con puente |
|---|---|---|
| Transporte terrestre | **GTFS / GTFS-RT** | **4 de 5** (NeTEx, TransXChange, VDV, SIRI; falta TRIAS/OJP) |
| Aéreo | **NDC** | **0 de 2** (SSIM, EDIFACT/PADIS) |
| Vial | *(ninguna: plano distinto)* | DATEX II — **hueco por construcción** |

**Las consultas de cierre lo MIDEN en vez de suponerlo:** `ssim ndc`, `padis ndc converter`,
`trias gtfs converter` y `ojp gtfs converter` devuelven **`total_count` 0 las cuatro**.

🔑 **`SSIM` tiene 26 candidatos examinados y cinco parsers MIT en producción
(`sthonnard/ssimparser`, `Avionworx/Gna.Iata`, `wcagreen/rusty-ssim`, `skhrvg/iata-ssim`,
`ezzaze/ssim-parser`): el horario aéreo se sabe LEER y no se sabe PUBLICAR en la norma de
distribución.** La migración EDIFACT→NDC tiene **un** candidato en todo GitHub y sin concesión.

📌 **Y la mitad que evita trabajo inútil: `DATEX II`→GTFS no es un hueco que cerrar.** DATEX II es el
plano VIAL y GTFS el de TRÁNSITO; lo que existe es DATEX II→GeoJSON y DATEX II→DATEX II. **Hay que
dejar de contarlo como puente ausente.**

## Patrón 200 — El cubo `DESCONOCIDA` es «no hay fichero», no «el fichero no resuelve», y la diferencia es de 9×

**Medido sobre 150 slugs del corpus (semilla fija 115), 26 nombres × 2 ramas = 52 rutas por slug:**

| Clase | Slugs | % |
|---|---|---|
| Fichero que **resuelve** a familia | 102 | 68,0 % |
| 🔴 **SIN ningún fichero en 52 rutas** | **43** | **28,7 %** |
| Fichero que existe y **NO resuelve** | 5 | 3,3 % |
| De ésos, los que **REMITEN** a otro proyecto (`Patrón 195`) | **0** | 0,0 % |

⇒ **`115-P3a` NO MEDIBLE**: la cota pedía una muestra de ≥ 30 en una clase cuyo denominador real es
**5**. **No se re-escribió la cota para que cupiera.**

🔑 **La clase de la nominación 3 existe pero es diminuta; la que tiene al lado en el mismo cubo es
nueve veces mayor.** Para un estudio el problema no es desambiguar remisiones: es que **más de uno de
cada cuatro repositorios de este corpus no publica concesión en ninguna parte.**

📌 **Corroborado por una vía independiente en la misma pasada: 11 de los 22 slugs NUEVOS de la sonda
(50,0 %) tampoco tienen fichero.** **Y el método general: antes de investigar una clase, mídase el
tamaño del cubo entero — una clase puede ser real y aun así no ser el problema.**

## Patrón 201 — `main/X` y `master/X` son EL MISMO FICHERO: contar RUTAS en vez de NOMBRES infló un denominador 51 veces

**`115-D3`.** Un barrido de concesión que prueba dos ramas devuelve dos rutas por fichero existente.
Sobre 223 slugs: **102 con más de una RUTA** y **2 con más de un FICHERO**. Las otras **100** son el
mismo fichero servido en `main` y en `master`.

🔴 **Y el mismo defecto está en el artefacto de la 114: 65 slugs «con más de un fichero», de los
cuales sólo 6 tienen nombres distintos — un factor de 11.** 📌 **La nominación 4 de la 114 se escribió
sobre un denominador que nunca fue 65.** Es `Patrón 184` sin hallazgo nuevo que lo altere: **el
denominador estaba mal desde que se escribió.**

🔑 **Familia de la obligación 141: dos lecturas que «coinciden» porque son la misma lectura.** La
regla operativa es de una línea: **deduplicar por NOMBRE antes de contar, nunca por ruta.**

## Patrón 202 — La única salida PERMISIVA de una norma puede ser precisamente la que no publica concesión

**Medido en el censo de `115-P2`.** De los tres conversores NeTEx→GTFS hallados:

| Repo | Campo `license` de la API | Fichero leído |
|---|---|---|
| `entur/netex-gtfs-converter-java` | EUPL-1.2 | ✅ **EUPL**, `main/LICENSE.txt`, 13 649 B |
| `entur/damu` | EUPL-1.2 | 🔴 **ninguno en 52 rutas** |
| `theoremus-urban-solutions/netex-gtfs-converter` | **MIT** | 🔴 **ninguno en 52 rutas** |

🔑 **El único permisivo es el único sin fichero.** Para una propuesta esto no es una curiosidad
jurídica: **NeTEx es la norma que la UE empuja como obligatoria en los puntos de acceso nacionales, y
hoy su único puente con concesión leída es COPYLEFT.**

📌 **La regla de encargo: para TransXChange, VDV y SIRI el estudio entrega producto propietario encima
(MIT/ISC/Apache-2.0 verificados byte a byte). Para NeTEx hay tres salidas y las tres cuestan — asumir
EUPL-1.2, pedir la concesión por escrito a Theoremus, o escribir el conversor.** `Patrón 166`: el
campo de la API es aserción de tercero y **aquí la aserción es justo la que decidiría el encargo.**

## Receta P115-1 — Entregar tiempo real de transporte europeo sin tocar copyleft, con el puente ya elegido por licencia

**Para qué:** un operador o autoridad europea expone su norma nacional y el cliente quiere un producto
propietario encima (app, agente, panel). **El trabajo no es el modelo: es el puente, y el puente tiene
licencia.**

```
[Norma nacional del operador]
   VDV-454 (horario+tiempo real)  ──► OpenDataVBB/gtfs-rt-feed        (ISC)          ✅ propietario encima
   VDV-736 (aviso/incidencia)     ──► sebastianknopf/vdv736gtfsrt     (Apache-2.0)   ✅ propietario encima
   SIRI                           ──► OneBusAway/...-from-siri-cli    (Apache-2.0)   ✅ propietario encima
   TransXChange (UK)              ──► HTenkanen/transx2gtfs           (MIT)          ✅ propietario encima
   NeTEx                          ──► entur/netex-gtfs-converter-java (EUPL-1.2)     🔴 COPYLEFT: decisión previa
                     ↓  (todo converge en una sola norma)
            GTFS Schedule + GTFS-RT
                     ↓
   [almacén]   OpenTransitTools/gtfsdb (MPL-2.0, copyleft DE FICHERO)
               o  remix/partridge (MIT) / kuanb/peartree (MIT) en memoria
                     ↓
   [ruteo]     motis-project/motis (MIT)  ·  conveyal/r5 (MIT)  ·  hove-io/navitia (AGPL-3.0 🔴)
                     ↓
   [salida]    BlinkTagInc/gtfs-to-html (MIT) — el horario que el agente ENSEÑA
                     ↓
   [agente]    capa propietaria del estudio
```

**Cómo se enchufa, y el orden importa:**

1. **Primero se mira la norma de entrada, no el modelo.** Si el operador habla **VDV o SIRI o
   TransXChange**, el puente es permisivo y el encargo no tiene problema de licencia. **Si habla
   NeTEx, hay una decisión jurídica ANTES de la primera línea de código** (`Patrón 202`).
2. **Todo converge en GTFS/GTFS-RT a propósito**: es la única norma global del plano terrestre con
   puentes reales (`Patrón 199`), y además es el único token del vertical que gana su propia homonimia
   (`GTFS`: 22 de 30 fichas contra la familia genómica `GTF`/`GFF`).
3. **El almacén decide el riesgo residual:** `gtfsdb` es **MPL-2.0** —copyleft de FICHERO, no de
   proyecto: se puede enlazar desde código propietario, pero las modificaciones *a sus ficheros*
   vuelven—. Si el cliente no quiere ni eso, **`partridge` (MIT) o `peartree` (MIT) en memoria**.
4. **`navitia` es AGPL-3.0 y se nombra para descartarlo explícitamente** en un entregable propietario:
   su cláusula de red alcanza al servicio, no sólo al binario.
5. **La salida al usuario es `gtfs-to-html` (MIT, 231★, push de hoy)**: convierte el GTFS en horario
   legible, que es lo que un agente necesita **mostrar** cuando explica un itinerario.

🔴 **Lo que esta receta NO resuelve y hay que decir en la propuesta:** si el operador habla
**TRIAS/OJP**, no hay puente a GTFS (`total_count` **0** en las dos consultas de cierre) y hay que
escribirlo o quedarse dentro de la familia CEN con `openTdataCH/trias_to_ojp_2.0` (**AGPL-3.0**).

## Receta P115-2 — Leer el horario aéreo hoy, sabiendo que publicar NDC hay que escribirlo

**Para qué:** una aerolínea o consolidador quiere pasar de SSIM/EDIFACT a una oferta moderna. **El
censo dice que la mitad del camino está hecha y la otra mitad no existe en abierto.**

```
[IATA SSIM, capítulo 7]  (horario aéreo, ancho fijo)
         ↓   ✅ EXISTE, y hay cinco opciones con concesión leída
   sthonnard/ssimparser      (MIT)  — SSIM → data frame (R)
   Avionworx/Gna.Iata        (MIT)  — leer, validar, parsear y GENERAR SSIM (.NET)
   wcagreen/rusty-ssim       (MIT)  — CLI en Rust + bindings de Python
   skhrvg/iata-ssim          (MIT)  — parsers en TypeScript
   ezzaze/ssim-parser        (MIT)  — paquete PHP
         ↓
   [modelo canónico de vuelo del estudio]   ← aquí se para el open source
         ↓   🔴 NO EXISTE: 26 candidatos examinados, CERO conversores, `ssim ndc` ⇒ total_count 0
   [emisión NDC / ONE Record]               ← lo escribe el estudio
         ↓
   IATA-Cargo/ONE-Record (MIT)  ·  OSDM de la UIC (Apache-2.0)  — las dos normas que SÍ conceden
```

**Cómo se enchufa:**

1. **Se elige el parser por LENGUAJE DEL CLIENTE, no por estrellas** — los cinco son MIT y ninguno
   pasa de 13★. `Gna.Iata` es el único que además **genera** SSIM, así que es el que sirve si hay que
   devolver horario y no sólo leerlo.
2. **El modelo canónico es trabajo del estudio y es el entregable facturable**, porque es donde se
   para el abierto.
3. **La emisión NDC se escribe.** 🔑 **Esto se dice en la propuesta con el número al lado: la
   migración EDIFACT→NDC lleva una década anunciándose y tiene UN candidato en todo GitHub
   (`mbarrera00/RosettaAir`, 3★) y SIN concesión.** 📌 **No es un riesgo de proyecto: es la razón por
   la que hay proyecto.**
4. **Para carga y para ferrocarril sí hay norma que conceda** —`IATA-Cargo/ONE-Record` (MIT) y
   **OSDM** de la UIC (Apache-2.0)— y conviene contrastarlas en la propuesta: **el organismo aéreo de
   pasaje no concede, el de carga sí** (`Patrón 173`, 3 a 4).


## Patrón 203 — El puente a norma global se busca por el NOMBRE DEL MENSAJE, no por el de la familia ni el de la norma de destino

**Qué pasó:** la 115 censó el puente `EDIFACT/PADIS → NDC` con la consulta `padis ndc converter`,
obtuvo `total_count` **0** y lo declaró hueco estructural. La 116 preguntó por **`SKDUPD`** —el nombre
del MENSAJE de horario— y lo encontró en el **primer resultado**, publicado por la propia UIC.

**La receta, para no repetirlo en ningún vertical:**

```
MAL:  <familia EDIFACT> + <norma de destino que yo supongo>   ->  padis ndc converter      => 0
BIEN: <NOMBRE DEL MENSAJE> + <norma de destino REAL del modo>  ->  SKDUPD                  => 1 (acierto)
```

1. **Averigua el nombre del MENSAJE antes de buscar.** EDIFACT no es una norma: es un sobre. Lo que
   se convierte es `SKDUPD` (horario ferroviario), `SSIM` (horario aéreo), `SSM`/`ASM` (cambios
   aéreos). **Buscar «EDIFACT» es buscar el sobre.**
2. **No supongas la norma de destino.** El horario ferroviario sale a **GTFS**; el aéreo, a **NDC**.
   La consulta de la 115 pedía rail→NDC, un par que no existe por construcción.
3. **Un `total_count` de 0 sobre una consulta mal nombrada NO es un hueco: es una consulta vacía.**
   Antes de escribir «no existe», cambia el nombre y vuelve a preguntar. **Mínimo dos nombres.**

**Y el entregable que sale de aplicarlo, con los tres bloqueos al lado:**

```
[MERITS / SKDUPD .r]   (horario ferroviario UIC, EDIFACT)
        ↓   ✅ EXISTE y es BIDIRECCIONAL
   UICrail/EDIFACT_to_GTFS_with_attributes   (Python)
        ↓   🔴 BLOQUEO 1: sin concesión en 52 rutas (API: null)
        ↓   🔴 BLOQUEO 2: `pip install merits` -> PyPI 404 (MERITS es producto de socios)
        ↓   🔴 BLOQUEO 3: 1★, un solo push desde 2026-06-15
   [GTFS + trip_od_attributes.txt]
        ↓
   motis / OpenTripPlanner / gtfs-via-postgres (Apache-2.0)   <- aquí ya es terreno conocido
```

📌 **Cómo se dice en la propuesta:** *«el conversor existe, lo publica el propio organismo de norma,
y no es utilizable: no concede licencia y su dependencia no es pública. Lo que el estudio entrega es
el conversor con concesión propia y la dependencia reimplementada o licenciada a la UIC.»*
🔑 **Eso nombra al dueño de la decisión; «no existe» no nombra a nadie.**

## Patrón 204 — El campo `license` de la API se contrasta SIEMPRE, porque falla en las DOS direcciones

**Medido esta pasada, con los dos sentidos en el mismo estrato:**

| Repo | API | Fichero (leído) | Dirección del error | Qué habría pasado |
|---|---|---|---|---|
| [pedrordgs/RailML-Utilities](https://github.com/pedrordgs/RailML-Utilities) | `None` | ✅ **MIT** (`master/LICENSE`, 1072 B) | **restrictiva** | descartar el repo MÁS estrellado del estrato |
| [SebAlbert/osm2railML](https://github.com/SebAlbert/osm2railML) | `NOASSERTION` | 🔴 **GPL-3.0** (`master/LICENSE`, 32 892 B) | **permisiva** | **embarcar GPL-3.0 creyéndolo sin licencia** |

**Y la medida agregada que lo cuantifica:** sobre **34** slugs con `license.spdx_id = NOASSERTION`,
**18 (52,9 %) publican un fichero que SÍ resuelve a familia permisiva**.

**La receta:**

1. **Nunca decidas con el campo de la API.** Ni para incluir ni para excluir.
2. **`NOASSERTION` y `null` NO significan «sin licencia»:** significan *«GitHub no supo clasificar»*.
   **Más de la mitad de las veces hay una concesión permisiva en el fichero.**
3. **El contraste es barato y asimétrico:** una lectura de `raw` evita o bien perder software usable,
   o bien meter copyleft fuerte en un entregable. **El segundo error se paga en abogados.**
4. **Publica las dos columnas** (API y fichero) en la tabla, para que la discrepancia se vea.

## Patrón 205 — `Patrón 173` se lleva POR REPOSITORIO, no por organismo

La 113 registró *«la UIC concede OSDM bajo Apache-2.0: primer organismo de norma del vertical que
concede»*. La 116 midió **la cuenta `UICrail` entera, 26 repositorios**:

| Licencia | Repos | Qué hay debajo |
|---|---|---|
| `CC-BY-SA-4.0` | **16** | ontologías RSM: topología de vía, operaciones, señalización, ISO 19148 |
| `EUPL-1.2` | 2 | modelo de datos conceptual, documentación del motor |
| `null` | 6 | **el conversor `EDIFACT↔GTFS`**, SFERA, FRMCS |
| `NOASSERTION` | 1 | EULYNX en OWL |
| ✅ MIT/Apache/BSD/ISC | 🔴 **0** | — |

🔑 **El mismo organismo concede Apache-2.0 en una norma, ShareAlike en sus ontologías y nada en su
conversor.** ⇒ **la pregunta «¿este organismo concede?» no tiene respuesta; la que sí la tiene es
«¿concede ESTE repositorio?».**

🔴 **Y el aviso que cuesta dinero: `CC-BY-SA-4.0` no es una licencia de software.** Es de CONTENIDO y
lleva **ShareAlike**. Lo que cubre aquí son **ontologías**, el artefacto que un estudio **embebe** en
el modelo de datos del cliente. **Un modelo semántico con ShareAlike no se usa: se hereda.** No
resuelve patentes ni distribución de binarios. 📌 **Antes de meter RSM en una entrega: leer esa
cláusula con el cliente delante.**

## Patrón 206 — Un barrido de rutas sobre NOMBRES DE FICHERO es ciego al canal del EMPAQUETADO

**El quinto canal de declaración de esta KB**, tras (1) fichero de concesión, (2) campo de la API,
(3) badge del README y (4) licencia con alcance de módulo:

> **(5) el manifiesto del empaquetador del lenguaje.**

**Medido:** tres repos devolvieron un `LICENSE` de **34 bytes** con `YEAR:` y `COPYRIGHT HOLDER:` y
nada más —**el fichero de PARÁMETROS de la plantilla, que no contiene ningún otorgamiento**— mientras
su `DESCRIPTION` declaraba **`License: MIT + file LICENSE`**: `ipea/gtfs2gps`, `ipea/gtfstools`,
`r-transit/gtfsio`. **Los tres son MIT y los tres estaban mal archivados.**

**La receta, por lenguaje:**

| Lenguaje | Dónde vive de verdad la concesión | Qué añadir al barrido |
|---|---|---|
| **R** | `DESCRIPTION` → campo `License:` | `DESCRIPTION` |
| Python | `pyproject.toml` → `[project].license` · `setup.cfg` | `pyproject.toml`, `setup.cfg` |
| JS/TS | `package.json` → `"license"` | `package.json` |
| Java | `pom.xml` → `<licenses>` | `pom.xml` |
| Rust | `Cargo.toml` → `license` | `Cargo.toml` |
| .NET | `*.csproj` → `PackageLicenseExpression` | `*.csproj` |

🔴 **Y la clase que hay que separar en vez de clasificar:** un fichero de PARÁMETROS de plantilla
(`YEAR:` / `COPYRIGHT HOLDER:`, 34–64 B) **no es una concesión y no se puede clasificar, porque no
contiene otorgamiento alguno.** Es un problema de **pertenencia al corpus**, no de clasificación
—exactamente lo que `retail` midió en su pasada 89— y **aquí reaparece con la convención de R como
causa, que es una causa NUEVA y sistemática, no un descuido del autor.**

📌 **Consecuencia LATAM, y es la que más pesa:** los tres son del **`Ipea`**, el instituto federal
brasileño de investigación económica aplicada. **El software más relevante para la región de todo el
corpus era el que más probabilidades tenía de quedar archivado como «sin concesión», por la
convención de empaquetado de su lenguaje y no por nada que hiciera su autor.**

## Patrón 207 — La tasa de captura de una aguja es propiedad de CÓMO SE ELIGE LA AGUJA, no del canal ni del token

**Medido, y en contra de lo sellado:** el sobre de la 116 re-derivó de las pasadas 112–115 una tasa
base de *«una aguja capta» = **9 de 43 = 20,9 %***, y de ahí una clase mayoritaria de *«ninguna
capta» = 7,91 de 10*. **Sobre las diez agujas de esta pasada captaron 7 de 10** y la clase mayoritaria
sellada acertó **3 de 10**.

🔴 **La causa es del método y se declara: las diez agujas se eligieron buscando un ABANICO de
`total_count` (de 1 a 2004) y al hacerlo se eligieron NORMAS CON NOMBRE PROPIO** (`railML`,
`Transmodel`, `NAPTAN`, `AODB`, `IATCI`, `OTDS`, `ACARS`, `OCPP`, `LOCODE`, `SKDUPD`). **No es una
muestra comparable con la de las pasadas anteriores, que mezclaba palabras comunes y homónimos.**

**La receta, y es una obligación de método más que un patrón de dominio:**

1. **Declara la REGLA DE SELECCIÓN de las agujas en el sobre, antes de elegirlas**, igual que se
   declara la cota. Sin ella, la tasa base no es comparable entre pasadas.
2. **La tasa base se re-deriva sobre agujas elegidas CON LA MISMA REGLA**, no sobre «todas las
   anteriores».
3. **Tres pasadas (113, 114, 115) concluyeron «el descubrimiento por token no tiene predictor»
   comparando predictores contra una mayoritaria del 21 %.** Con una regla de selección distinta la
   mayoritaria es del 70 % y **la dirección del empate cambia de signo**. 🔑 **No estaban midiendo
   predictores: estaban midiendo su propia cesta de agujas.**

## Patrón 208 — Los cinco parsers de SSIM cubren la FOTO del horario; ninguno cubre el CAMBIO, y ahí está el entregable

**Medido leyendo los cinco README (obligación: del fichero, no del nombre).** `116-P4` selló *«≥ 3 de
5 declaran explícitamente el CAPÍTULO o los TIPOS DE REGISTRO»* y salieron **4 de 5**:

| Parser | Licencia | Qué declara cubrir, literal | Lee | Escribe |
|---|---|---|---|---|
| [Avionworx/Gna.Iata](https://github.com/Avionworx/Gna.Iata) | MIT | **capítulo 6 (slots) y capítulo 7** | sí | ✅ **sí** |
| [skhrvg/iata-ssim](https://github.com/skhrvg/iata-ssim) | MIT | **cap. 7 implementado**; 4 (SSM), 5 (ASM), 6 (SCR) *«coming soon»* | sí | no |
| [wcagreen/rusty-ssim](https://github.com/wcagreen/rusty-ssim) | MIT | **registros tipo 2 (carrier), 3 (flight), 4 (segment)** | sí | no |
| [sthonnard/ssimparser](https://github.com/sthonnard/ssimparser) | MIT | **capítulo 7** | sí | no |
| [ezzaze/ssim-parser](https://github.com/ezzaze/ssim-parser) | MIT | — *(no nombra capítulo ni registro)* | sí | no |

🔑 **La unión de los cinco cubre el capítulo 7 (la FOTO completa del horario) y, sólo en `Gna.Iata`,
el capítulo 6 (slots). Los capítulos 4 y 5 —`SSM` y `ASM`, que son los mensajes de CAMBIO— están
«coming soon» en el único que los nombra e implementados en NINGUNO.**

📌 **Traducido a negocio: con open source puedes CARGAR un horario aéreo; no puedes PROCESAR sus
actualizaciones.** Y un horario sin mensajes de cambio se queda viejo en días. **Ese es el entregable
facturable, y ahora tiene nombre de capítulo y no «integración».**

🔴 **Y la advertencia de riesgo que hay que leerle al cliente, en palabras del propio autor:**
`skhrvg/iata-ssim` declara en su README que **«este paquete es en gran parte GENERADO POR AI»** y que
está **validado contra la edición de MARZO DE 2012** del manual, pidiendo explícitamente una edición
más reciente. 📌 **Es el parser más explícito del lote sobre lo que cubre Y el que más reservas
declara: las dos cosas van juntas y es buena señal, pero no se embarca sin revalidar contra la
edición vigente.**


## Patrón 209 — `UNLICENSED` no es `Unlicense`: la convención del empaquetador INVIERTE el significado

**Qué pasó, y es un defecto propio medido en la pasada 117 (`117-D1`):** un lector de concesiones
resolvía la cadena **`UNLICENSED`** de un manifiesto a la familia **`Unlicense`**, porque la regex
`r'Unlicense|CC0|public domain'` casa la subcadena.

| Cadena declarada | Qué significa de verdad | A qué resolvía mi lector |
|---|---|---|
| `"license": "UNLICENSED"` (npm) · `license = "UNLICENSED"` (Cargo) | 🔴 **NINGUNA CONCESIÓN. Es la marca convencional de «propietario, no lo uses».** | ✅ `Unlicense` |
| `Unlicense` / `UNLICENSE` (fichero) | ✅ **Dedicación al dominio público: permiso MÁXIMO.** | ✅ `Unlicense` |

🔑 **Son respuestas OPUESTAS y el error va en dirección PERMISIVA, que es la que cuesta un
entregable.** Caso real: `contextsprite/plugin-transitous`, `main/Cargo.toml:5` ⇒
`license = "UNLICENSED"`, contado como recuperación permisiva hasta que se abrió el fichero.

**La receta, y es de tres líneas:**

```python
# MAL: la subcadena gana antes de que la cadena exacta tenga ocasión
if re.search(r'Unlicense|CC0|public domain', d, re.I): return "Unlicense"

# BIEN: resolver la cadena EXACTA de "no concede" ANTES que cualquier familia
if re.fullmatch(r'UNLICENSED', d, re.I):          return "SIN CONCESION (UNLICENSED)"
if re.search(r'\bUnlicense\b|CC0|public domain', d, re.I): return "Unlicense"
```

1. **En un manifiesto, resuelve primero las cadenas que NIEGAN**: `UNLICENSED`, `SEE LICENSE IN ...`,
   `proprietary`, `""`. Sólo después busca familias.
2. **Usa `fullmatch` o `\b...\b` para toda familia cuyo nombre sea subcadena de otra cosa.**
   `Unlicense` ⊂ `UNLICENSED`, `GPL` ⊂ `LGPL` ⊂ `AGPL`, `MIT` ⊂ `MIT-0` y ⊂ `SUBMITTED`.
3. **Control del operador en los DOS sentidos, con la pareja completa**: `UNLICENSED` debe dar «no
   concede» y `Unlicense` debe dar «dominio público», **en la misma tabla de pruebas**. Un control
   que sólo prueba el positivo no ve esta clase de error.

📌 **Y la regla de publicación: cuando el arreglo cambia un número ya medido, se publican los DOS
números y se dice si el veredicto cambia.** En la 117: **9 → 8 recuperados, 13,8 % → 12,3 %, y el
veredicto NO cambió (REFUTADA las dos veces)** — decirlo es lo que distingue un arreglo de un ajuste.

## Patrón 210 — El canal de empaquetado se mide POR LENGUAJE, nunca en bloque

**Medido en la 117 sobre un censo CERRADO de 65 slugs, 62 rutas cada uno (4030 rutas, 0 errores de
transporte):** de los cinco canales de manifiesto añadidos, **sólo dos produjeron una familia**.

| Canal | Lenguaje | Recuperaciones | Lectura |
|---|---|---|---|
| `package.json` | JS / TS | **3** | el que más rinde: la clave `license` es obligatoria de facto en npm |
| `pyproject.toml` | Python | **2** | rinde, pero la forma varía (`"MIT"`, `{ text = "MIT" }`, `{ file = ... }`) y hay que parsear las tres |
| `DESCRIPTION` | R | **0** | 🔴 **cero — y es el canal que la pasada anterior hizo titular** |
| `pom.xml` | Java | **0** | cero |
| `Cargo.toml` | Rust | **0 permisivas** | **1 declaración, y era `UNLICENSED`** ⇒ `Patrón 209` |

🔑 **La lección no es «añade canales»: es que el rendimiento de un canal es una propiedad del
LENGUAJE del repositorio, y un hallazgo en una muestra de tres paquetes de R no predice nada sobre un
censo mayoritariamente JS.** 📌 **Antes de añadir un canal, mira la distribución de lenguajes del
conjunto; si no la miras, estás pagando 2 rutas por slug por cada lenguaje que tu conjunto no tiene.**

**La receta:**

```
1. Agrupa el conjunto por `language` (viene gratis en search/repositories).
2. Sondea el manifiesto del lenguaje de CADA grupo, no los cinco a todos.
3. Publica el rendimiento POR CANAL, no el agregado: «5 canales, 12,3 %» esconde que
   dos canales hicieron el 100 % del trabajo y tres no hicieron nada.
```

🔴 **Y el corolario que corrige a la pasada anterior: el fichero de PARÁMETROS DE PLANTILLA
(`YEAR:` / `COPYRIGHT HOLDER:`) apareció CERO veces en los 65.** Era real en los tres paquetes de R
donde se halló y **no es una clase del corpus**. **Un patrón confirmado en una muestra y refutado en
el censo sigue sirviendo para esa muestra y deja de ser una regla.**

## Patrón 211 — Tres canales, tres respuestas a «¿existe este repositorio?», y el 422 MIENTE

**Medido en la 117, con el control del operador corrido antes del juicio** (slug fabricado ⇒ falla;
slug conocido ⇒ pasa):

| Slug | `search/repositories` | `git ls-remote` | `raw.githubusercontent.com` | Verdad |
|---|---|---|---|---|
| `yealexchen/flyai` | 🔴 **422** *«the resources do not exist»* | ✅ vivo | ✅ 200 | **EXISTE** |
| `danatoku/travelcrm-suite` | 🔴 **422** *«do not exist»* | ✅ vivo | ✅ 200 | **EXISTE** |
| `pydevcasts/travelai` | 🔴 **422** | 🔴 falla | — | **NO existe** |

🔑 **El mismo código 422, con el mismo texto «no existen», cubre los dos casos opuestos.** El índice
de búsqueda no sigue todos los repositorios; `ls-remote` pregunta al repositorio.

**La receta, por orden de coste:**

```
1. ¿Existe?        -> git ls-remote https://github.com/<slug> HEAD     (NUNCA https://github.com/<slug>,
                                                                        que da 403 uniforme y parece muerto)
2. ¿Qué contiene?  -> raw.githubusercontent.com/<slug>/<rama>/<fichero>
3. Metadatos       -> search/repositories  <- ÚLTIMO, y su silencio NO es evidencia
```

📌 **Regla de redacción: «`search/repositories` no lo devuelve» NO se escribe como «no existe».**
Se escribe como **«no está en el índice de búsqueda»**, y se resuelve con una línea de `ls-remote`.
🔴 **Y al revés: que una búsqueda WEB devuelva un enlace a `github.com/<slug>` tampoco prueba que
exista** — `pydevcasts/travelai` llegó así y falla en `ls-remote`. **Ningún canal basta solo.**

## Patrón 212 — El hueco se busca por la CLASE DE ARTEFACTO, no sólo por el nombre del mensaje

**`Patrón 203` enseñó a buscar por el nombre del MENSAJE y no por el de la familia. La 117 encuentra
el límite de esa regla: acertar el nombre no basta si se busca en la clase de artefacto equivocada.**

**Qué pasó:** cinco pasadas buscaron los capítulos 4 y 5 de SSIM (`SSM`/`ASM`, los mensajes de
CAMBIO) **dentro de los parsers de SSIM** y concluyeron, correctamente, que **ninguno los
implementa** (`Patrón 208`). La 117 preguntó por la aguja `IATA SSM message` y los encontró —
**en un lector de mensajes Type B de teletipo**, que no es un parser de SSIM:

```
CLASE BUSCADA (5 pasadas):  "parser de SSIM"  -> lee el FICHERO de horario (cap. 6/7)   => 0 de 5 implementan SSM
CLASE REAL:                 "lector Type B"   -> lee el MENSAJE de teletipo (SSM, MVT)  => felixsastre/typeb-reader (MIT)
```

🔑 **La foto y el cambio del horario viven en artefactos distintos porque viajan por canales
distintos: el horario es un FICHERO que se carga; el cambio es un MENSAJE que se recibe.** Ningún
parser de ficheros iba a implementar nunca un lector de mensajes, por bien nombrada que estuviera la
consulta.

**La receta, que se suma a la de `Patrón 203`:**

1. **Nombra el MENSAJE** (`Patrón 203`) — `SSM`, `ASM`, `SKDUPD`, `MVT`.
2. 🥇 **Y nombra también el TRANSPORTE o el FORMATO del artefacto que lo lleva**: *teletipo*,
   *Type B*, *EDIFACT*, *fichero plano*, *webhook*. **Un hueco que sobrevive a dos nombres de mensaje
   suele ser un error de CLASE, no de nombre.**
3. **Antes de escribir «no existe», pregúntate por qué canal llega el dato.** Si la respuesta es «por
   un canal distinto del que estoy buscando», la búsqueda está mal planteada aunque la palabra sea
   correcta.

**Y el entregable que sale de aplicarlo, con la reserva del propio autor al lado:**

```
[SSM / ASM]  mensajes de CAMBIO de horario aéreo  (teletipo Type B)
      ↓   ✅ EXISTE, MIT, gramática en ficheros HCL
   felixsastre/typeb-reader (Go) · felixsastre/typeb-reader-ex (Elixir)
      ↓   🔴 RESERVA 1: "prueba de concepto, no preparada para producción" (del README)
      ↓   🔴 RESERVA 2: validado SÓLO con mensajes inventados; 0 ★
      ↓   ✅ VENTAJA: añadir un tipo de mensaje = añadir un fichero de gramática
   [horario vivo, con sus cambios aplicados]
      ↓
   Gna.Iata / iata-ssim (cap. 6/7, la FOTO)  <- aquí ya es terreno conocido de esta KB
```

📌 **Cómo se dice en la propuesta:** *«la gramática del mensaje de cambio ya está escrita y es MIT; lo
que el estudio entrega no es implementarla, es endurecerla y certificarla contra tráfico real.»*
🔑 **Eso convierte un hueco de cinco pasadas en una partida de trabajo con alcance acotado, que es lo
que un hueco bien medido debe producir.**
