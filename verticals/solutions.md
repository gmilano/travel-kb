---
industry: travel
region: Global
updated: 2027-01-02
---

# 🏭 Verticales de partida — Travel & Hospitality

> Plataformas verticales reales y funcionales, customizables con una capa agentic arriba.
> Modelo: partir de algo que ya opera un hotel o una agencia, no de un framework vacío.
> Verificadas el 2026-11-21; **re-verificadas el 2026-11-23**, y una cambió de licencia en
> esas 48 horas (Kamra PMS). Existencia, estrellas y **licencia leída del archivo**.

## Plataformas recomendadas

| Plataforma | Repo | Licencia (verificada) | Stars | Stack | Caso de uso |
|------------|------|----------------------|-------|-------|-------------|
| **QloApps** | [Qloapps/QloApps](https://github.com/Qloapps/QloApps) ≡ **`webkul/hotelcommerce`** (mismo HEAD `3e218eb0…`, verificado; 27 citas de esta KB usan el nombre viejo) | **OSL-3.0 el core + AFL-3.0 los módulos** | 14750 | PHP (fork de PrestaShop), MySQL | PMS + booking engine + sitio del hotel + channel manager. El "Odoo del hotel": lo más maduro y probado del vertical. **La asimetría de licencia es la clave: los módulos son AFL-3.0 (permisiva), así que la extensión propietaria va en un módulo, no en el core.** |
| **TREK** | [liketrek/TREK](https://github.com/liketrek/TREK) | **AGPL-3.0** (34524B leídos) | 15842 | TypeScript, MCP server incluido | Planificador de viaje completo: colaboración en tiempo real, bookings, presupuestos, packing. Trae su propio MCP server. **AGPL-3.0 = copyleft de red: si se ofrece como servicio, el fuente modificado se debe publicar.** Excelente para PoC y producto interno; revisar con legales antes de un SaaS a cliente. |
| **Odoo** | [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** (leído del `LICENSE`; GitHub reporta `NOASSERTION`) | 55999 | Python, PostgreSQL | Back-office de agencia de viajes y tour operador: CRM, facturación, contabilidad, compras, RRHH. **LGPL-3.0 significa que los módulos propietarios SÍ están permitidos** — el dato más útil y más mal reportado del espacio. Cubre el hueco de "no existe ERP de travel open source" con un ERP genérico más módulos. |
| **Kamra PMS** | [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | **Apache-2.0** (`license.txt`, minúscula, 11358B — **leído el 2026-11-23**) | 113 | TypeScript | PMS de hotel y alquiler de corto plazo que se declara "agentic-AI-ready". Push diario. **Relicenciado de AGPL-3.0 a Apache-2.0 el 2026-11-21** (commit `ce8dec8`). Es ahora **el PMS permisivo más grande del vertical** y el único diseñado desde el inicio para que un agente lo opere. **Recomendación por defecto para un piloto de PMS agentic.** |
| **HAIP** | [TelivityAI/haip](https://github.com/TelivityAI/haip) | **Apache-2.0** (texto completo) | 60 | TypeScript, NestJS, PostgreSQL, Drizzle | PMS hotelero API-first con motor de reserva directa. Hasta el 2026-11-21 era **la única** opción de PMS permisiva; desde el relicenciamiento de Kamra ya no lo es. Sigue siendo la opción más limpia si se quiere NestJS/Drizzle, pero con 60★ frente a 113★ es la segunda. |
| **Headway** | [headwaymaps/headway](https://github.com/headwaymaps/headway) | Apache-2.0 | 3022 | Docker, OSM | Stack de mapas self-hosted (tiles + geocoding + ruteo). No es travel per se, pero resuelve el requisito recurrente de "no podemos mandar ubicaciones de huéspedes a Google". |
| **OpenFlights** | [jpatokal/openflights](https://github.com/jpatokal/openflights) | **AGPL-3.0** (34523B leídos el 2026-11-23) | 1686 | Perl/PHP, MySQL | Plataforma de registro y visualización de vuelos, y la fuente del dataset de aeropuertos, aerolíneas y rutas más citado del mundo. Se incorpora en la segunda pasada del 2026-11-23 como **la única plataforma del plano de vuelo**. **AGPL-3.0 = copyleft de red**: ofrecerla como servicio obliga a publicar el fuente modificado. Para el *dato* de rutas conviene además revisar los términos del dataset, que no son el archivo de licencia del repo. |
| **SyncZen Cloud** | [Felix-au/SyncZen-Cloud](https://github.com/Felix-au/SyncZen-Cloud) | MIT | 47 | Next.js | PMS y dashboard de check-in. Chico, pero MIT y moderno: buena base para un piloto de check-in conversacional. |
| **open-hotel-pms** | [peeraseepat-cell/open-hotel-pms](https://github.com/peeraseepat-cell/open-hotel-pms) | MIT | 6 | Next.js + Supabase | PMS operations-first para hoteles independientes. 6★: tratar como referencia de esquema, no como base de producción. |
| **EU Digital Identity Wallet** (capa de librerías) | [eu-digital-identity-wallet](https://github.com/eu-digital-identity-wallet) | **Apache-2.0 las librerías y servicios; EUPL-1.2 las apps; CC BY 4.0 la especificación** | 66 / 64 / 47 / 43 (libs) | Kotlin, Swift, JVM | No es una plataforma de travel, es la **infraestructura de identidad del huésped en EMEA**, mantenida por la Comisión Europea. Un check-in que acepta credenciales del wallet se construye sobre `eudi-srv-verifier-endpoint` y `eudi-lib-jvm-openid4vci-kt`, **ambos Apache-2.0**. ⚠️ **No forkear las apps de referencia: son EUPL-1.2.** Ver `repos/trending.md` → *Estratificación de licencia*. |

## ⚠️ Lo que los listados recomiendan y no conviene tomar

| Plataforma | Por qué aparece | Por qué no |
|------------|-----------------|------------|
| [antonkarasbiz/qloapps-hotel-booking](https://github.com/antonkarasbiz/qloapps-hotel-booking) | 59★, aparece **primero** al buscar "open source hotel PMS booking engine" y se describe igual que el original | Es un **fork** de QloApps, no el upstream. Último push 2026-09-13 frente al 2026-11-20 del original. Partir del fork es heredar el mantenimiento de otro. |
| [digital-druid/hoteldruid](https://github.com/digital-druid/hoteldruid) | Citado en todo listado de "mejores PMS open source 2026" | Mirror de GitHub **sin push desde 2018-07-01** (19★). El proyecto upstream sigue vivo fuera de GitHub, pero este repo no es un punto de partida. Además es AGPL-3.0 y solo back-office: no trae booking engine público. |
| [moizkamran/ExcursioX](https://github.com/moizkamran/ExcursioX) | Es **el único resultado travel-específico** al buscar "travel CRM open source", y una fuente secundaria lo describe explícitamente como **MIT**: CRM de viajes con ticketing, booking y gestión hotelera sobre MERN | **No tiene archivo de licencia.** Probadas `LICENSE`, `LICENSE.md` y `license` en `main` y `master` el 2026-11-23: **404 en las seis**. 22★ y **sin push desde el 2024-03-11**; el propio README dice "we are working on this, please be patient". La fuente secundaria **afirmó una licencia que el repo no tiene** — el motivo exacto por el que esta KB lee el archivo en vez del listado. El hueco de "CRM/back-office de agencia open source" **sigue vacío**, y se cubre con Odoo (LGPL-3.0) + módulos propietarios, como ya indica la tabla de arriba. |

## Cómo customizar con AI

El patrón que funciona con estas plataformas, en orden:

1. **No forkear el core.** QloApps se extiende con un módulo (AFL-3.0); Odoo con un addon
   (LGPL-3.0 permite que sea propietario). Forkear el core convierte cada upgrade upstream en
   un merge manual.
2. **Exponer el sistema como MCP server** antes de escribir un agente. TREK, Kamra, HAIP y
   OTAIP ya traen el suyo; QloApps y Odoo no, y ahí está el trabajo real del engagement.
3. **Agentes especializados sobre las tools tipadas**, no sobre la base de datos. El agente
   debe llamar `search_availability`, no escribir SQL.
4. **Verificar identidad sin almacenarla.** Si el flujo necesita documento (check-in,
   cruce de frontera, verificación de edad), el orden es: leer el chip o la MRZ con
   `AndyQ/NFCPassportReader` (MIT) o `fastmrz` (Apache-2.0), **derivar el atributo que la
   regla exige y descartar el documento**. Para el caso en que ni siquiera el atributo deba
   salir del dispositivo, `zkpassport/circuits` (Apache-2.0) y `rarimo/passport-zk-circuits`
   (MIT) permiten probarlo sin revelarlo. En North America esto no es un lujo: es la región
   con la adopción biométrica más alta **y** la preocupación más alta por brechas de datos
   (IATA 2026), y las dos cosas son el mismo cliente.
5. **Leer dos licencias, no una, cuando el sistema consume una red de datos.** Para una
   plataforma que se instala (QloApps, Odoo, Kamra, HAIP) la licencia del repo es la historia
   completa. Para un componente que es **cliente de un servicio de datos** hay un segundo
   documento que no vive en GitHub: `openskynetwork/opensky-api` es GPL-3.0 impecable **y sus
   términos de dato no licencian el uso comercial**; `FlightRadarAPI` es MIT real **y es un
   cliente no oficial** de un servicio con sus propios ToS. Antes de poner un dato de vuelo en
   una demo de cliente hay que saber en cuál de los dos casos se está. Detalle en
   `repos/foundations.md` → *La licencia del dato no es la licencia del código*.
6. **Human-in-the-loop obligatorio en el pago.** No es una preferencia de diseño: es lo que
   hacen hoy las aerolíneas (United mantiene la intervención humana en la compra) y lo que
   la evidencia de confianza del consumidor exige (ver `intel/trends.md`).

## Lo que cambió entre el 2026-11-21 y el 2026-11-23

Una sola cosa, y vale como advertencia de método para toda la KB: **Kamra PMS pasó de
AGPL-3.0 a Apache-2.0 en 48 horas**, con el archivo en la misma ruta y el mismo nombre
(`license.txt`). Un lector que confiara en la nota del ciclo anterior habría descartado la
mejor opción permisiva del vertical por una licencia que ya no estaba vigente.

**Por eso cada licencia de esta tabla lleva la fecha en que se leyó el archivo, y antes de
comprometer una licencia en una propuesta hay que volver a abrirlo.**

## Lo que agregó la segunda pasada del 2026-11-23


Una plataforma (**OpenFlights**, AGPL-3.0) y **una advertencia que cambia el checklist de
diligencia** de todas las demás.

Hasta hoy, la pregunta de licencia de esta KB era *"¿qué dice el archivo?"* — y esa pregunta
resolvía todos los casos que había medido, incluidos los difíciles (`valhalla` MIT bajo
`NOASSERTION`, Odoo LGPL-3.0 bajo `NOASSERTION`, Kamra relicenciado en 48 horas). El plano de
datos de vuelo trajo el primer caso del vertical en que **la respuesta correcta a esa pregunta
sigue sin autorizar el uso**: el código es GPL-3.0 y cumplible, y el **dato** no está
licenciado para uso comercial.

La diligencia, entonces, pasa a tener dos pasos y no uno:

1. **¿Qué dice el archivo de licencia?** — abrirlo, anotar tamaño y fecha. Sin cambios.
2. **¿Este componente consume una red o un servicio de un tercero?** — si la respuesta es sí,
   buscar los términos de ese servicio, que **no están en el repositorio**. Si no se pueden
   leer, el componente es apto para prototipo interno y **no** para un entregable facturable,
   y así hay que decirlo en la propuesta.

## Lo que agregó la tercera pasada del 2026-11-23

**Ninguna plataforma nueva, y el hallazgo es ese.** La pasada se dedicó al **plano de pago
agentic** (`repos/foundations.md` → *Plano de pago agentic*), y el resultado para este archivo
es negativo y conviene dejarlo escrito: **ninguna de las plataformas verticales de arriba
—QloApps, Odoo, Kamra PMS, HAIP, TREK— documenta soporte para ninguno de los protocolos de
pago agentic** (AP2, ACP, UCP, x402).

Eso no es una falla de las plataformas: es **la distancia real entre las dos capas**. El
discurso de "el agente reserva y paga" supone que el PMS o el motor de reserva sabe recibir un
mandato firmado, y **hoy ninguno sabe**. Para un piloto eso significa que la integración de
pago agentic sobre una de estas plataformas es **desarrollo a medida completo**, no
configuración — y es una de las pocas cosas de esta KB que conviene decir en la primera
reunión, no en la tercera.

La única excepción adyacente es [`Shopify/ucp-cli`](https://github.com/Shopify/ucp-cli) (MIT,
84★), que es el patrón correcto —el comercio expone su inventario como *skill* para agentes—
pero es retail y no travel. **Sirve como referencia de arquitectura para envolver QloApps o
Kamra PMS; no como pieza a desplegar.**
---
*Ver también: `repos/foundations.md` (ruteo, datos e identidad) y `compose/patterns.md`
(recetas concretas).*

## Lo que agregó la cuarta pasada del 2026-11-23

La pasada midió el **plano de visibilidad agentic**, y eso cambia una cosa concreta para las
plataformas verticales que esta KB recomienda: **ninguna emite, de fábrica, el JSON-LD que un
agente necesita para citar la propiedad.**

**La evidencia del problema** *[fuentes secundarias, estudio HotelRank 2026 citado por prensa
de hospitality]*: sobre **121.425 home pages de hotel en 7 países**, **36,3% no tiene ninguna
dato estructurado**; sólo **~10,6%** alcanza una marca "buena"; la **mediana del score de
schema hotelero es 0 sobre 100**; y —el dato que más importa— **41,1% de los sitios que sí
emiten JSON-LD usan el tipo equivocado**, típicamente `Organization` o `LocalBusiness` en lugar
de `Hotel` / `LodgingBusiness`.

**Por qué esto es una oportunidad de customización y no una queja.** El 41,1% es un bug
mecánico, no un problema de contenido: el tipo está mal. Es exactamente la clase de defecto que
se arregla **una vez en la plantilla del PMS y se propaga a todas las propiedades**.

| Plataforma | Lenguaje | Dónde se emite el JSON-LD | Trabajo real |
|------------|----------|---------------------------|--------------|
| [QloApps](https://github.com/Qloapps/QloApps) | PHP (PrestaShop) | Plantillas Smarty del front hotelero | Agregar `@graph` con `Hotel` + `Offer` + `AggregateRating` en el layout de ficha de propiedad. |
| [HotelDruid](https://github.com/digital-druid/hoteldruid) | PHP | Páginas de disponibilidad/reserva | Igual, con menos capa de tema: el riesgo es que el HTML es generado a mano. |
| [Odoo](https://github.com/odoo/odoo) (hotel) | Python / QWeb | Vistas QWeb del website | Heredar la vista y añadir el bloque JSON-LD; es el más limpio de los tres. |

**La pieza que convierte esto en un entregable verificable:**
[`scrapinghub/extruct`](https://github.com/scrapinghub/extruct) (BSD-3-Clause, 985★) extrae el
JSON-LD/microdata/RDFa de una URL, y
[`google/schema-dts`](https://github.com/google/schema-dts) (Apache-2.0, 1262★) convierte
"emitir el tipo correcto" en un **error de compilación** en vez de un hallazgo de auditoría
seis meses después. Para los dos PMS PHP,
[`api-platform/schema-generator`](https://github.com/api-platform/schema-generator) (MIT, 475★)
genera los modelos desde el vocabulario.

⚠️ **Lo que no cambió, y conviene no prometer:** sigue sin existir un channel manager open
source permisivo. Lo medido este ciclo: los módulos de Odoo para conectividad OTA son
**AGPL-3** o **licencia propietaria de Odoo**, y el channel manager de QloApps es **un servicio
SaaS pago**, no software libre. La conectividad de distribución sigue siendo trabajo de
integración presupuestado, no una pieza que se adopta.


## Lo que agregó la quinta pasada del 2026-11-23

**Plano terrestre: hay plataformas desplegables, y la elección es de licencia, no de función.**

Hasta esta pasada este archivo cubría hotelería (QloApps, HotelDruid, Kamra, Odoo) y un solo
ítem de transporte (OpenFlights). El plano terrestre aporta **plataformas completas de grado
operador** —software que ciudades y empresas ferroviarias corren hoy en producción— y las tres
mayores son copyleft:

| Plataforma | Repo | Licencia (archivo leído) | Stars | Qué es | Cómo se customiza con AI |
|------------|------|--------------------------|-------|--------|--------------------------|
| **OneBusAway** | [OneBusAway/onebusaway-application-modules](https://github.com/OneBusAway/onebusaway-application-modules) | **Apache-2.0 por referencia** (`LICENSE.txt`, 547B) | 243 | Suite completa de información al pasajero en tiempo real: backend, APIs, apps Android/iOS. Corre en agencias reales de EE.UU. | **La opción permisiva, y la recomendada.** Se despliega para el cliente, se le agrega un servidor MCP encima sobre sus propias APIs REST |
| **navitia** | [hove-io/navitia](https://github.com/hove-io/navitia) | **AGPL-3.0** (`COPYING`, 34520B) | 456 | Motor de planificación multimodal de grado operador (detrás de Île-de-France Mobilités) | **Como servicio separado, nunca embebido.** El producto del cliente llama a su API HTTP |
| **OpenTripPlanner** | [opentripplanner/OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) | LGPL-3.0 | 2781 | El planificador multimodal de referencia (GTFS + OSM) | LGPL permite enlazar desde software propietario, no derivar. Ya estaba en `repos/foundations.md`; se registra acá como **plataforma desplegable**, no como librería |
| **Ara** | [enroute-mobi/ara](https://github.com/enroute-mobi/ara) | **AGPL-3.0** (`LICENSE`, 34520B) | 22 | Servidor de intercambio de datos en tiempo real por protocolo **SIRI** (el estándar CEN) | Como servicio. Es la pieza que falta cuando el cliente europeo publica SIRI y no GTFS-RT |

**La regla de elección, en una línea:** para un entregable que el cliente **posee y puede
cerrar**, la única plataforma terrestre de la tabla es **OneBusAway**. Las otras tres se
despliegan **al lado** del producto y se consumen por API — exactamente la misma disciplina que
este archivo ya aplica a Nominatim.

⚠️ **Dos advertencias de licencia propias de este plano:**

1. El `LICENSE.txt` de OneBusAway son **547 bytes** cuya primera línea es el token sin expandir
   `COPYRIGHT_SECTION`. La concesión Apache-2.0 está por referencia y es identificable —no es
   un badge vacío— pero **falta el titular del copyright**, y la Apache-2.0 §4(d) obliga a
   propagar avisos de atribución. **Resolver ese string con el proyecto antes de entregar.**
2. **No existe una plataforma vertical de *venta* terrestre, de ninguna licencia.** Las cuatro
   de arriba informan, planifican y distribuyen datos; **ninguna emite un billete.** Para
   hotelería este archivo tiene PMS completos; para tierra no hay equivalente, y la diferencia
   hay que decirla en la primera reunión.

## Lo que agregó la sexta pasada del 2026-11-23

Plano de emisiones y reporte. La pregunta de este archivo es siempre la misma:
qué plataforma real se puede customizar con IA encima. Para este plano la
respuesta tiene una forma distinta a la de los planos anteriores.

### No hay una plataforma vertical de emisiones de viaje que sea open source

Buscado y medido este ciclo: **no existe el "Odoo de la huella de viaje"**. Lo
que hay es un **modelo** (TIM, licencia de contenido, sin código), una
**implementación** de ese modelo (`flightyco2`, MIT) y **wrappers MCP**
(`timcp` Apache-2.0, `climatiq-mcp-server` MIT). Es una librería y un
protocolo, no un sistema con usuarios, roles y pantallas.

Consecuencia para un engagement: el plano de emisiones **no se customiza, se
construye**, y se enchufa a la plataforma que el cliente ya tiene (su sistema
de expense, su PMS, su motor de reservas). Es integración, no implantación.

### Lo que sí es customizable, y dónde enchufa

| Plataforma del cliente | Dónde entra el cálculo | Pieza |
|---|---|---|
| Sistema de expense / viajes corporativos | Una fila por vuelo del expense report → tier 1/2/3 | `abahgat/timcp` (Apache-2.0) |
| Motor de búsqueda y reserva | CO₂ por leg **junto al precio**, en la misma respuesta | `andreacappelletti97/google-flights-mcp` (ISC) |
| Producto propio sin dependencia externa | Motor embebido, sin API key | `dupontcyborg/flightyco2` (MIT) |

### ⚠️ Lo que los listados recomiendan en este plano y no conviene tomar

- **`majidkabir/Sootcase` y `majidkabir/Carbonara`** aparecen descritos como
  "open freight CO₂e calculator" siguiendo GLEC e ISO 14083, están **activos
  hoy** y son las opciones más completas del espacio. Son **PolyForm
  Noncommercial 1.0.0**: Globant **no puede usarlas en trabajo de cliente**.
  Leer el `LICENSE` antes de ponerlas en una propuesta.
- **`google/travel-impact-model`** se cita como si fuera una librería. **No lo
  es**: no contiene código, y su licencia se contradice entre el archivo
  `LICENSE` (CC BY 4.0) y el `README` (CC BY-SA 4.0). No es Apache-2.0 —
  ese Apache-2.0 cubre los íconos de las figuras.
- **`branliu0/flight-calculator`** y **`muhammad7hadii/flight-emissions-app`**
  aparecen en resultados de búsqueda y **no tienen archivo de licencia**. Sin
  licencia explícita, todos los derechos reservados.
- **`VIMS-Coder/Sootcase`** lo devuelve el buscador y **no existe**: `git
  clone` da 404.

### El hueco de producto más claro de este plano

**Emisiones de alojamiento: cero.** No se encontró ningún repo permisivo de
huella de hotel (ni HCMI, ni CHSB, ni ISO 14083 para la cama). El vertical sabe
medir el vuelo con precisión de tres tiers y **no sabe medir la noche de
hotel**. Para un cliente hotelero que necesita reportar bajo CSRD, hoy eso se
resuelve con planilla y consultoría — que es exactamente la definición de un
hueco de producto.

## Lo que agregó la séptima pasada del 2026-11-23

### No hay plataforma vertical de viaje accesible open source — hay piezas

Plano de accesibilidad. Ninguna plataforma de travel open source de las que
esta KB recomienda (QloApps, HotelDruid, Odoo, TREK) trae un **modelo de dato
de accesibilidad física** de primera clase. Lo customizable está en tres
lugares:

| Plataforma | Licencia (archivo) | Qué se customiza con AI encima |
|---|---|---|
| [OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) | LGPL-3.0-or-later | La plataforma de planificación accesible que **ya operan agencias de transporte**. El agente consulta su API con `wheelchair=true`; no se modifica el motor. |
| [openrouteservice](https://github.com/GIScience/openrouteservice) | LGPL-3.0 | Perfil `wheelchair` con pendiente, cordón y superficie. Se corre como servicio sin modificar; el agente lo llama como tool para "el último tramo hasta la puerta del hotel". |
| Wheelmap ([frontend](https://github.com/sozialhelden/wheelmap-frontend), MIT) + [a11yjson](https://github.com/sozialhelden/a11yjson) (MIT) | MIT | El stack de dato de accesibilidad física más maduro y permisivo. Base para la ficha de accesibilidad de una propiedad. |

### ⚠️ Lo que los listados recomiendan en este plano y no conviene tomar

| Recomendado | Problema medido |
|---|---|
| AccessMap (`AccessMap/*`) | Sin licencia y dormido desde 2023. Se mudó a `TaskarCenterAtUW/AccessMap` (GPL-3.0+). |
| accessibility.cloud | Sin archivo de licencia. Consumir la API, no forkear. |
| `axuse` como "browser accesible para agentes" | PolyForm Noncommercial. |
| Workspaces del TDEI (UW Taskar Center) | [Backend](https://github.com/TaskarCenterAtUW/workspaces-backend) MIT, **[frontend](https://github.com/TaskarCenterAtUW/workspaces-frontend) sin licencia**. Medio stack no se puede redistribuir. |

### El hueco de producto más claro de este plano

**Un servicio de "ficha de accesibilidad verificable" por propiedad**: lee los
códigos `DisabilityFeature_Enum` que el hotel ya emite por OTA XML, los
normaliza a `a11yjson` con medidas y fecha de relevamiento, y los expone como
tool MCP de tres estados (`sí / no / desconocido`). No existe en open source
(ver *Brechas* en `repos/foundations.md`). Es la Receta 20.

## Lo que agregó la octava pasada del 2026-11-23

### No hay plataforma vertical de reputación open source — y acá la ausencia es un mercado

| Consulta (`search/repositories`) | Resultado |
|----------------------------------|-----------|
| `reputation management open source stars:>=100` | **0** |
| `review moderation trust safety stars:>=200` | **0** |
| `hotel review analysis stars:>=30` | **1**, sin licencia, último push 2017 |

La gestión de reputación es una categoría de producto que la hotelería **ya compra**
—TrustYou, Revinate, ReviewPro y los módulos de reputación de los PMS— y no tiene **ninguna**
contraparte open source. Es la tercera vez que esta KB mide este patrón (emisiones, séptima
pasada: accesibilidad; ahora reputación) y la lectura se repite: **donde la obligación es
nueva y el comprador tiene presupuesto, el open source no llegó.**

### Dónde enchufa esto en las plataformas que esta KB ya recomienda

La reseña no entra por una plataforma nueva: entra **en la que el cliente ya tiene**.

| Plataforma ya recomendada en este archivo | Dónde vive la reseña | Qué se le agrega con lo medido en la octava pasada |
|-------------------------------------------|----------------------|----------------------------------------------------|
| **QloApps** (hotel booking, basado en PrestaShop) | Módulo de comentarios de producto, con la reserva asociada en la misma base | El **gancho de prueba de estadía** más directo del stack: la reserva y la reseña ya están en la misma tabla. Es exactamente la evidencia que pide la Ley 34/2026 italiana. |
| **HAIP** (Apache-2.0, PMS NestJS multi-tenant) | No trae módulo de reseñas | Punto de integración del folio con la reseña: el folio prueba la estadía sin exponer el documento del huésped. |
| **Odoo** (ERP) | Portal y módulos de rating | Clasificación por aspecto con `ScalaConsultants/ABSA` (Apache-2.0) sobre el texto que ya almacena. |

### ⚠️ Lo que los listados recomiendan en este plano y no conviene tomar

| Lo que aparece recomendado | Por qué no |
|----------------------------|------------|
| `songyouwei/ABSA-PyTorch` como "el estándar de análisis de reseñas" (2112★) | **Archivado, sin archivo de licencia, y su badge muestra la licencia de un paquete PHP ajeno.** Es el repo más recomendado del plano en listados y blogs, y el menos tomable. |
| `TrueStarHQ/browser-extension` como detector de reseñas falsas | MIT real, pero **archivado** desde sep-2025. |
| `SayamAlt/Fake-Reviews-Detection` (109★) | **Sin licencia.** Aparece primero en casi toda búsqueda del tema. |
| `OpinRank` como corpus de entrenamiento de hotel | **Sin licencia**: no se redistribuye ni se entrena para un cliente con él. |
| C2PA vendido como "procedencia de reseñas" | C2PA firma **medios**, no el texto de un formulario. Sirve para la **foto** de la habitación; para la reseña escrita no hay cadena de custodia. |

### El hueco de producto más claro de este plano

**Un "sello de estadía verificada" por propiedad, montado sobre el PMS que el cliente ya
tiene.** No intenta detectar reseñas falsas —no existe la herramienta y la regulación no la
exige—: invierte el problema y **prueba las verdaderas**. El PMS ya sabe quién durmió ahí y qué
noches; la reseña se emite con un atributo verificable de estadía (sin exponer identidad, con
el mismo mecanismo ZK que la séptima pasada registró para el pasaporte:
`zkpassport/circuits`, Apache-2.0), y la foto que la acompaña se firma con C2PA en el
dispositivo del huésped (`c2pa-swift`, MIT *o* Apache-2.0). Es lo único de este plano que
puede construirse **hoy, con licencias limpias, sin pedirle a nadie que detecte un fraude**.
Es la Receta 22.

## Plano del equipaje — qué se puede personalizar y qué hay que comprar (2026-11-23)

El patrón de este archivo es *plataforma real que se puede customizar con IA encima*. En el plano
del equipaje el reparto es inusualmente nítido, y conviene llevarlo así a una primera reunión.

### Lo que existe como plataforma abierta y se puede customizar

| Sistema | Licencia (archivo leído) | Qué cubre del plano | Qué se le puede poner encima |
|---------|--------------------------|---------------------|------------------------------|
| [adamf/jetway](https://github.com/adamf/jetway) | **MIT** (1070B) | **Mensajería y custodia**: Type B/AIRIMP, EDIFACT/PADIS, NDC, `pkg/dcs` de control de salida, y `pkg/baggage` con BSM/BPM/BUM + expedientes AHL/OHD/FWD | La superficie agentic **no viene incluida** (`grep` de `mcp`/`agentic` → cero). Es exactamente el hueco donde se construye: Recetas 25, 26 y 27 |
| [adamf/wholesky](https://github.com/adamf/wholesky) | **MIT** (1070B) | Un día-Tierra de aviación simulado sobre Jetway | El banco de pruebas: se ejercita la integración contra tráfico global sintético **antes** de pedir un enlace a un carrier |
| [AxelUser/carry-fit](https://github.com/AxelUser/carry-fit) | **MIT** (1072B) | Medidas de equipaje de mano por aerolínea | La verificación de franquía de la Receta de LATAM y la transparencia de precio que la reforma EMEA exige |

**`jetway` es, en el sentido de este archivo, el "Odoo" de la mensajería aérea**: una base
permisiva, grande y completa sobre la que se customiza, en un plano donde la alternativa es un
proveedor cerrado. Con una diferencia que hay que decir: **Odoo tiene veinte años y miles de
integradores; `jetway` tiene tres meses, un mantenedor y 5 forks.** Se propone como base, no como
garantía.

### Lo que hay que comprar, porque no existe abierto

| Pieza | Estado abierto medido | Consecuencia |
|-------|----------------------|--------------|
| **WorldTracer** (emparejamiento de expedientes entre aerolíneas) | 4 repos lo nombran, **ninguno pasa de 0★** | Se integra al proveedor. `jetway/pkg/baggage/tracing.go` implementa **el perfil del paquete** y declara que **no** es el formato del proveedor |
| **AODB / A-CDM / gestión de cinta** | `airport operations stars:>=20` → **0** | No hay base abierta de operación aeroportuaria. Se compra |
| **Lectura RFID** | `rfid asset tracking stars:>=50` → **0** | Aun con el mandato de la CAAC vigente (ver APAC en `intel/market.md`), la capa física se compra |
| **Etiqueta de equipaje** | `bag tag IATA` → **0** | El documento que identifica la pieza no tiene implementación abierta |
| **Resolución 753** (el texto) | Documento de pago de IATA | Se licencia. [`Lex-van-Os/Beltline`](https://github.com/Lex-van-Os/Beltline) es el único repo que la nombra y **no tiene licencia** |

### La forma de la propuesta que se deduce de esto

Un engagement de equipaje **no es un reemplazo de plataforma**: es una **capa de registro y de
respuesta** entre sistemas comprados. El cliente ya tiene el AODB, el lector y el contrato con el
proveedor de tracing. Lo que no tiene es **el modelo de evento de custodia que las cuatro
obligaciones regionales consumen** (reloj en NA, liquidación por pasajero en EMEA, rastreo de
proceso completo en APAC, franquía numérica en LATAM). Eso es construible, es MIT, y es la
Receta 27.

## Plano del precio — qué se puede personalizar y qué hay que comprar (2026-11-23, décima pasada)

### No hay plataforma vertical de revenue management open source, y acá la ausencia es casi total

En los planos de emisiones, accesibilidad y reputación este KB encontró «no hay plataforma, hay
piezas». En el plano del precio el hallazgo es más duro: **hay una sola pieza**
(`arikanatakan/revmng`, MIT, 2★) y una capa horizontal gigante. No existe ni un Odoo, ni un
OpenMRS, ni un Moodle del precio de viajes.

### Lo que existe como plataforma abierta y se puede customizar

Las plataformas que este KB ya recomienda **almacenan la tarifa pero no la deciden**. Ahí es donde
enchufa este plano:

| Plataforma | Licencia | Stars | Último push | Qué hace con el precio hoy | Dónde enchufa `revmng` |
| --- | --- | --- | --- | --- | --- |
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | Apache-2.0 | 113 | 2026-11-23 | Guarda tarifas y disponibilidad por habitación y fecha | El PMS pide el *booking limit* por clase tarifaria y fecha; `revmng.emsr_b()` lo devuelve con procedencia. El PMS no cambia su modelo de datos: agrega un campo de decisión y un registro. |
| QloApps / HotelDruid / miniCal *(ya auditados en este archivo)* | ver filas de arriba en este mismo archivo | — | — | Tarifa manual o por temporada | Mismo punto de enchufe: la plataforma sigue siendo la fuente de verdad de la tarifa publicada; el motor sólo propone y deja evidencia. |

> El patrón es deliberadamente conservador: **el motor propone, la plataforma publica**. Es lo que
> permite apagar el motor sin apagar el hotel, y es también lo que permite responderle a un
> regulador qué precio se publicó y de dónde salió.

### Lo que hay que comprar, porque no existe abierto

| Capacidad | Productos de mercado | Por qué no hay alternativa abierta |
| --- | --- | --- |
| RM hotelero de producción | IDeaS (desplegado por **Accor** en su portfolio, citado por ITB y Skift), Duetto, Atomize | Requieren dato de mercado propietario y curvas calibradas por cadena; `revmng` da los métodos, no el dato. |
| Precio aéreo generativo | **Fetcherr** — clientes publicados: Delta, WestJet, Virgin Atlantic, **Azul** (Brasil), **Viva Aerobus** (México) | Es el modelo más la operación de publicación de tarifas; no hay equivalente open source ni cerca. |
| Dato competitivo de producción | Rate shoppers comerciales | Lo abierto (`hotelrate-crawl`, `hotel-price-aggregator`, ambos MIT) es crawling: sirve de esquema, no de fuente contractualmente limpia. |
| Publicación de tarifa a GDS/NDC | Travelport, Amadeus, Sabre | Ya cubierto por el plano de distribución de este KB. |

### ⚠️ Lo que los listados recomiendan en este plano y no conviene tomar

- **`tule2236/Airbnb-Dynamic-Pricing-Optimization` (243★)** aparece primero en casi toda búsqueda de
  precio de viajes. **Sin archivo de licencia y último push 2018-11-14.** No es un punto de partida:
  es un trabajo académico de hace ocho años.
- **`DallasBuyer/awesome-dynamic-pricing` (127★)** es la lista de referencia del campo y **tampoco
  tiene licencia**. Úsese como bibliografía, nunca como dependencia.
- Los cinco repos de RM de viajes **sin licencia** (tabla completa en `repos/foundations.md`): varios
  tienen código técnicamente bueno —EMSR-b con modelo de cancelación XGBoost, DAVN en red— y son
  igualmente inusables en una entrega a cliente.
- **Odoo** aparece con «revenue management» en su vertical de hotel. Lo que se encontró son páginas
  de producto de la edición hosteada, **sin módulo open source de RM confirmado**; y la comunidad es
  LGPL, no permisiva. No se cuenta como motor de precio.

### El hueco de producto más claro de este plano

**Un «registro de decisión de precio» como componente instalable**, agnóstico de motor: recibe el
evento de precio (entradas, modelo, versión, resultado), decide si hay que divulgar y con qué texto
según jurisdicción y **línea de producto**, emite el artefacto regional y guarda la evidencia
consultable.

Tres hechos lo convierten en producto y no en idea:

1. **No existe**: `price explanation transparency algorithm` → 0 repos.
2. **Ya es obligatorio en tres regiones** y hay una multa de RMB 5.200 millones en una de ellas.
3. **La pieza que lo alimenta ya está escrita y es MIT**: `revmng` emite versión, *hash* de entradas
   y *timestamp* en cada resultado. Falta la mitad que traduce eso a la obligación local.

Y la variante más vendible es la de LATAM, porque ahí **todavía no es obligatorio**: se vende como
gobierno de dato sobre un motor ya desplegado, y se convierte en cumplimiento el día que el
PL 5441/2025 o su sucesor salga. Receta 30.

## Plano del comprobante — qué se puede personalizar y qué hay que comprar (2026-11-23, undécima pasada)

### No hay plataforma de facturación de viaje open source — pero sí hay motor fiscal maduro

Es la primera vez en once planos que la ausencia vertical **no duele**: una factura de hotel es una
factura, y los motores fiscales horizontales la emiten igual de bien. Lo que falta no es el motor,
es el **cableado del dato fiscal del comprador en el flujo de reserva**.

| Plataforma / pieza | Licencia (archivo leído) | Qué resuelve del plano | Qué hay que construir encima |
| --- | --- | --- | --- |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) (497★, Apache-2.0) | Apache-2.0 | Emite y valida Factur-X/ZUGFeRD/XRechnung, con CLI para meter en CI | El mapeo folio→factura: línea de habitación, desayuno, *city tax*, IVA por tasa |
| [wmixvideo/nfe](https://github.com/wmixvideo/nfe) (770★, Apache-2.0) | Apache-2.0 | NF-e brasileña contra SEFAZ, en Java | El modelo de servicio de hospedaje y el régimen CBS/IBS de 2026 |
| [OCA/l10n-brazil](https://github.com/OCA/l10n-brazil) (376★) | **AGPL-3.0** | Localización fiscal brasileña **dentro de Odoo**, mantenida por la OCA | Módulo de hospedaje; se publica como módulo Odoo, igual que el patrón de la pasada cuarta |
| [OCA/l10n-mexico](https://github.com/OCA/l10n-mexico) (20★) | **AGPL-3.0** | Ídem para CFDI 4.0 en Odoo | Ídem. **20★ contra 376★**: México está mucho menos cubierto que Brasil en el ecosistema Odoo |
| [QloApps](https://github.com/Qloapps/QloApps) | **OSL-3.0** (ya catalogada en este KB) | PMS + motor de reserva donde el folio ya existe | El campo de identidad fiscal del comprador **en el momento de la reserva**, que es lo que falta |
| [automationsmanufaktur-labs/open-invoice-germany](https://github.com/automationsmanufaktur-labs/open-invoice-germany) (35★) | **AGPL-3.0** | Facturación self-hosted alemana con E-Rechnung | Nada de viaje. Sirve como referencia de UX de emisión |
| [Speicherstadt/belegt](https://github.com/Speicherstadt/belegt) (8★) | **AGPL-3.0** | Archivo documental con modo **GoBD**: guarda e-facturas y escaneos con requisitos de retención | El lado de retención del plano, que ningún agente cubre |

### ⚠️ Lo que los listados recomiendan en este plano y no conviene tomar

- **[InvoicePlane/InvoicePlane](https://github.com/InvoicePlane/InvoicePlane) (3.289★)** es la
  plataforma de facturación open source más estrellada que devuelve cualquier búsqueda, y su
  `LICENSE.txt` **contiene tres licencias, no una**: (1) una **restricción de marca** que prohíbe
  redistribuir la aplicación bajo el nombre y el logo InvoicePlane, (2) **MIT** para el código de
  InvoicePlane, y (3) **la licencia propietaria de CodeIgniter de EllisLab Inc.** para el framework
  que viene empaquetado, redactada como *«legal agreement between you and EllisLab Inc.»*.
  **Decir «InvoicePlane es MIT» es media verdad.** Es un modo de trampa que esta KB no había visto
  en diez pasadas: no es un badge que miente ni un archivo ausente, es **un archivo de licencia que
  contiene la licencia restrictiva de una dependencia empaquetada**. Si entra a un engagement, el
  framework empaquetado va a revisión legal aparte.
- **`causa-prima-ai/scribo`, `scribo-mcp` y `scribo-skill`** se describen como *«free, AI-native
  EN 16931-compliant e-invoicing»* y sus tres archivos `LICENSE` dicen **«All rights reserved…
  proprietary and confidential. No license is granted»**. Leídos los tres el 2026-11-23.
  **No se pueden usar.** El tercero se distribuye como **skill de Claude/Codex**.
- **`gflohr/e-invoice-eu` (383★, push de hoy)** es técnicamente excelente y su licencia es la
  **WTFPL**, no aprobada por OSI. No es un problema de alcance, es un problema de política de área
  legal: hay que preguntar antes de proponerla.
- **`ConnectingEurope/eInvoicing-EN16931`** son los artefactos oficiales de la Comisión y son
  **EUPL-1.2**, copyleft recíproco. Como gate de validación en CI, limpio. Redistribuidos dentro de
  un entregable cerrado, arrastran reciprocidad.

### El hueco de producto más claro de este plano

**Un adaptador de identidad fiscal del comprador para el momento de la reserva.** No es un motor
fiscal —ésos existen y son Apache-2.0— es el campo que falta antes:

- Recibe el identificador fiscal del comprador (VAT ID, RFC, CUIT, GSTIN, NIF) junto con la
  solicitud de reserva, **no después**.
- Lo valida contra la fuente del país cuando hay una (`OrtaMarco/mx-fiscal-mcp-server` valida RFC;
  en la UE hay servicios de validación de VAT ID).
- Lo pasa al PMS o al canal en el campo que el hotel usa para decidir si emite **factura** o
  **recibo de consumidor**.
- Declara explícitamente *«no se pudo pasar la identidad fiscal, el IVA de esta estadía no va a ser
  recuperable»* cuando el canal no tiene el campo, **antes de confirmar la reserva**.

Esta pieza no existe en GitHub con ninguna licencia: `travel agency invoice billing system`
devuelve **2 repos** (uno GPL de 2017 con 0★, uno sin licencia) y `hotel folio invoice` devuelve
**5**, ninguno de ellos software con licencia. Es el hueco de producto mejor delimitado de los once
planos, porque el motor caro ya está resuelto y lo que falta es un adaptador de un solo campo.

## Plano del seguro — qué se puede personalizar y qué hay que comprar (2026-11-28, duodécima pasada)

### No hay plataforma de seguro de viaje open source — y acá la ausencia es doble

En los planos anteriores la ausencia era de **producto**. Acá es de producto **y de operación**:

- **No existe una plataforma de seguro de viaje open source.** Ni una. Lo más cercano es
  `openimis` (**AGPL v3**, 13★ y **86 forks**, push 2026-11-27), un núcleo de gestión de
  asegurados/pólizas/siniestros de origen salud y financiado por cooperación al desarrollo. Se
  puede adaptar a un producto de viaje, pero **no trae nada de viaje**: ni demora de vuelo, ni
  equipaje, ni red médica internacional, ni tramos.
- **No existe la asistencia.** `travel assistance repatriation` → **0 repositorios**.
  `medical assistance travel api` → **0**. La red médica, la garantía de pago a un hospital en el
  exterior y la repatriación son el corazón operativo del producto y **no tienen una línea de
  código abierto en el mundo**. Esto no se construye en un engagement: **se compra, o se integra
  contra el asistidor del cliente.**

### Lo que existe como plataforma abierta y se puede customizar

| Plataforma | Licencia (archivo) | Estado | Dónde enchufa la capa agentic |
|---|---|---|---|
| `openimis` | **AGPL v3** | 86 forks, push 2026-11-27 | Núcleo de póliza y siniestro. Se corre **como servicio** (AGPL): la capa AI va *al lado*, hablándole por API, no compilada adentro |
| `openl-tablets` | **LGPL-3.0** | 215★, push 2026-11-28 | Reglas de cobertura y tarifa **en tablas que un actuario edita**. Es la pieza que convierte «la póliza dice» en algo ejecutable y auditable. LGPL permite enlazarlo desde producto cerrado |
| `OasisLMF` + `OasisPlatform` | **BSD-3-Clause** | push 2026-11-28 los dos | Sólo si el engagement incluye agregación de riesgo por evento (clima, catástrofe). Permisivo de verdad |
| `phil-cc/voyara-travel-insurance` | **MIT** | 0★, 2026-11-08 | **La referencia de arquitectura**, no una plataforma: copiar su corte (cotiza sí, bindea no) y sus dos canales (MCP + WebMCP) |

### Dónde enchufa esto en las plataformas que esta KB ya recomienda

El seguro no es un sistema aparte: es **un campo en el flujo de reserva que ya existe**.

- **QloApps / Kamra PMS / HAIP** (plano base de esta KB): el seguro entra como *ancillary* en el
  checkout. La regla india lo vuelve concreto: **no puede venir pre-tildado** (ver abajo), así que
  el punto de integración es un *opt-in explícito* con nombre de aseguradora, prima e impuesto
  visibles — tres campos, no un checkbox.
- **Odoo** (plano cuarto y décimo): el siniestro es un caso de uso de *helpdesk* + documentos. El
  módulo que falta es el de **evidencia de siniestro de viaje** (parte médico, notificación del
  transportista, registro meteorológico oficial), que es exactamente lo que `tourclaim` recolecta.
- **El motor de derechos del pasajero de la Receta 10** (EU261): es el vecino de pared. Mismo
  evento, dos derechos, y hoy **ninguna pieza abierta impide cobrar dos veces el mismo gasto**.

### ⚠️ Lo que los listados recomiendan en este plano y no conviene tomar

| Lo que aparece recomendado | Por qué no |
|---|---|
| `HelloSafe/travel-insurance-mcp`, `10Life/10life-travel-mcp` como «MCP open source de seguro» | **No tienen archivo de licencia y no son software**: son manuales de conexión a un endpoint remoto ajeno. El código abierto es de cero bytes. Como *proveedor* de cotizaciones pueden servir; como *base* para construir, no existen |
| `sepehr071/iran-insurance-mcp` (18 tools, compara precios de seguro de viaje) | El archivo de licencia dice **«free for personal and non-commercial use»**. Una consultoría **no puede** embeberlo en un entregable. La API dice `NOASSERTION` y no lo advierte |
| Los DApps de *flight delay insurance* de blockchain (`FlightSurety`, `Degis-Core`, `archwing`, `dkhroad-blockchain/flight-delay-insurance`) | Son la cohorte más poblada de la búsqueda (139 repos) y casi toda es **trabajo académico de 2019-2023, sin mantenimiento**. El único vivo es `Overdoo` (MIT, 2026-11-16) y es de un autor |
| `nemmons/aspire` y `aposin/CalculusPrime-PnC` como motores de tarifación | Permisivos y bien escritos, pero **el último push es de 2021 y 2019**. Referencia de diseño, no dependencia |
| Un «agente que vende seguro de viaje» como entregable | Es el punto del plano entero: **vender —y en varias jurisdicciones también recomendar y comparar— es un acto licenciado**. El entregable es el agente que cotiza, documenta y deriva |

### El hueco de producto más claro de este plano

**El tool de tres estados con destinatario en la negativa.** Los seis repos verticales que existen
implementan el tercer estado (*no puedo venderlo*). **Ninguno implementa el segundo** (*no puedo
responder esto, y acá está quién sí*), aunque hay un regulador que lo exige por norma y nombra el
artefacto: la FCA obliga a derivar al directorio de proveedores especializados de MoneyHelper
cuando la cobertura se rechaza, no se ofrece o se recarga por condición médica preexistente.

Es un hueco chico, barato y defendible: un módulo de derivación con un registro auditable de *qué
preguntó el viajero, qué no se contestó, y a quién se lo derivó*. Es la **Receta 34**, y es la
única pieza del plano que una consultoría puede construir, licenciar como MIT y vender a cuatro
regiones sin pedirle permiso a un regulador — porque **documentar una negativa no es distribuir un
seguro**.

---

## 2026-11-28 — decimotercera pasada · Plataformas de la unidad regulada

### ⚠️ Corrección a esta KB: Kamra es Apache-2.0, no AGPL-3.0

El README de esta KB afirmaba, desde la reescritura del 2026-11-21, que *«los tres repos más
grandes del vertical son copyleft (TREK AGPL-3.0, QloApps OSL-3.0, **Kamra AGPL-3.0**)»*. **La
afirmación sobre Kamra es falsa al día de hoy** y se corrige acá y en el README.

Lo que dice el archivo, leído en un clon `--depth 1` de la rama default (`develop`):

- `license.txt` — **11.358 B, texto íntegro de Apache License 2.0**.
- `pyproject.toml` — `license = { text = "Apache-2.0" }`.
- `TRADEMARK.md` — separa explícitamente el código de la marca: *«The code is Apache-2.0: you may
  use, change, host and sell it under that license. The name "Kamra", "Kamra PMS", "Kamra Agent"
  and the Kamra mark are not part of that license»*, «in the same spirit as Frappe and ERPNext».
- La API de GitHub también dice `Apache-2.0`, y **acierta**.

**Por qué importa comercialmente:** Kamra pasa de ser el PMS que había que descartar por copyleft a
ser **el PMS permisivo más activo del vertical** (116★, commit en `develop` del **2026-11-28**). Se
puede modificar, alojar y revender bajo Apache-2.0. **Lo único que no se puede** es usar el nombre
y la marca: una implementación para cliente se presenta como «runs on Kamra PMS» o «Kamra
implementation by Globant», no como un producto propio llamado Kamra. Eso es exactamente el modelo
Frappe/ERPNext y es un patrón con el que la industria ya sabe trabajar.

**Cómo se produjo el error, para no repetirlo:** el archivo se llama `license.txt` —**minúscula y
con extensión**— y una lista de 13 grafías habituales **no lo encuentra**. Un chequeo automático
habría reportado «sin licencia». Ver el defecto de medición en `agents/top.md`.

### Las plataformas del plano

| Plataforma | Repo | Licencia (**archivo leído**) | ★ | Rama / último commit | Qué se puede hacer con ella |
|---|---|---|---|---|---|
| **Kamra PMS** | [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | **Apache-2.0** (`license.txt`) + `TRADEMARK.md` | 116★ | `develop` / **2026-11-28** | PMS hotelero completo: recepción, folio, POS, pagos anticipados. **Permisivo**: base legítima para un producto de cliente. Trae ramas de `feat/guest-visa-oci` y `feat/kamra-connect`, y un directorio `mcp/` — es decir, **ya tiene superficie agentic propia** |
| **QloApps** | [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **OSL-3.0** (`LICENSE.md`, 10.365 B) | **14.525★** | `develop` / 2026-11-20 | El más maduro del vertical. **OSL-3.0 es copyleft con reciprocidad de red**: sirve para desplegar y customizar para un cliente, **no** para embeber en un producto cerrado propio |
| **Condo** | [`open-condo-software/condo`](https://github.com/open-condo-software/condo) | **MIT** (1.077 B) | 437★ | `main` / **2026-11-28** | Gestión de propiedades multi-inquilino: tickets, residentes, cobros. **MIT y con push de hoy** — la base permisiva más grande para la capa de administración |
| **OpenKos** | [`senatroxx/OpenKos`](https://github.com/senatroxx/OpenKos) | **Apache-2.0** (11.357 B) | 130★ | `main` / 2026-09-28 | Pensiones, alquileres y departamentos. **Nacido en Indonesia**: el único de la lista pensado desde APAC, y el modelo de *kos* se parece más al alquiler urbano latinoamericano que un PMS hotelero |
| **RentTools.io** | [`Gribadan/RentTools.io`](https://github.com/Gribadan/RentTools.io) | **MIT** (1.065 B) | 34★ | **`master`** / **2026-11-28** | Gestor para anfitriones de STR: sincroniza calendarios de Airbnb/Booking/Vrbo por iCal, agenda limpieza y **extrae datos de pasaporte del huésped**. MIT y vivo. Es el candidato más directo para colgarle encima la capa de cumplimiento que falta |
| **CM Free** | [`viljemd-hub/channel-manager`](https://github.com/viljemd-hub/channel-manager) | **AGPL-3.0** (34.523 B) | 7★ | `main` / 2026-11-22 | Channel manager autoalojado mínimo; guarda estado en archivos JSON. **AGPL**: se corre como servicio, no se embebe |
| Demo minpaku | [`OceansCreative/oceans-minpaku-demo`](https://github.com/OceansCreative/oceans-minpaku-demo) | **Apache-2.0** (11.358 B) | 0★ | `main` / 2026-06-07 | ⚠️ Su `NOTICE` (708 B) **se declara publicada «as a portfolio»**. Es material de lectura sobre el flujo minpaku, **no una base de producto** |

### Lo que ninguna de estas plataformas hace

**Ninguna de las siete valida un número de registro contra un registro.** Ninguna emite la
transmisión mensual de actividad que el Reglamento (UE) 2024/1028 pide a las plataformas. Ninguna
calcula una tasa turística europea. Ninguna transmite el parte de viajero a una autoridad policial.
Esa es, literalmente, **la superficie de construcción de este plano**: la capa de operación está
resuelta y permisiva, y **el tramo regulado se agrega encima**, lo que es una posición de partida
mucho mejor que la de los planos donde faltaba la pieza cara.

### La trampa de este plano en verticales

[`ivannikolovbg/repull-channel-manager`](https://github.com/ivannikolovbg/repull-channel-manager)
(6★, commit 2026-11-10) **se describe como «open-source channel manager starter»** y su
`LICENSE.md` de 11.134 B es una licencia propia —«Repull Channel Manager Community License
Agreement»— que **contiene «All rights reserved»**. No se puede usar como base. Es la quinta vez en
esta red de KBs que la descripción dice «open source» y el archivo dice lo contrario.

## Plano de la tripulación — qué se puede personalizar y qué hay que comprar (2026-11-29, decimocuarta pasada)

**El veredicto honesto de este plano es incómodo y hay que decirlo en la reunión: la plataforma
vertical de tripulación es CERRADA.** En los trece planos anteriores siempre hubo al menos una
plataforma open source customizable (QloApps, Odoo, Kamra, HAIP, InvoicePlane). Aquí **no existe
un "Odoo de crew management"**: lo que hay open source son **motores de optimización** y **una app
de rostering genérica**, y los sistemas que las aerolíneas usan de verdad son productos de
proveedor.

### Lo que se puede personalizar (open source, licencia leída del archivo)

| Plataforma | Licencia | Qué es, y cuánto cubre del plano |
|---|---|---|
| [TimefoldAI/timefold-solver](https://github.com/TimefoldAI/timefold-solver) | **Apache-2.0** (11.358 B) | Plataforma de planificación Java/Kotlin con *quickstart* de turnos de personal. Cubre la **asignación**; no trae ni una regla FTL |
| [google/or-tools](https://github.com/google/or-tools) | **Apache-2.0** (12.419 B) | CP-SAT. La vía Python real para restricciones duras de servicio y descanso |
| [galojix/roster-wizard](https://github.com/galojix/roster-wizard) | **MIT** (1.068 B) | App Django **desplegable** con *skill mix*, peticiones del personal y reglas de turno. Lo más cercano a un producto; es genérica, no aeronáutica |
| [crewlm/crew-rules](https://github.com/crewlm/crew-rules) | **Apache-2.0** (11.357 B) | La capa de **reglas como documento**, con EASA/FAA/CASA preservados. Se personaliza añadiendo jurisdicciones; **no ejecuta** |

### Lo que hay que comprar o integrar (y por eso conviene no prometer reemplazarlo)

El mercado de gestión de tripulación está en manos de proveedores: **Sabre**, **Lufthansa Systems**,
**Jeppesen** (Boeing), **IBS Software**, **Hexaware**, **SITA** y **Merlot Aero** aparecen de forma
recurrente en los informes del sector. Despliegue con nombre y fecha, útil como referencia de
oportunidad: **Korean Air desplegó la plataforma `iFlight` de IBS Software en marzo de 2026**,
descrita como *cloud-native* y con IA, integrando operaciones de vuelo y gestión de tripulación de
pilotos y tripulantes de cabina.

**La forma vendible del encargo, entonces, no es "reemplazamos el sistema de crew".** Es la capa
que ninguno de esos productos abre: **el evaluador de reglas auditable y portable entre
jurisdicciones**, construido sobre la ley en XML del propio regulador, que se integra **al lado**
del sistema de rostering existente y explica cada veredicto citando el artículo y la página.

### ⚠️ Lo que NO conviene tomar de este tramo

1. **`weiran-aitech/shift_schedule`** (48★, vivo, modela turnos y nurse rostering): **sin archivo de
   licencia**. Verificado en 9 nombres × 2 ramas y en clon superficial.
2. **`betaiotazeta/AutoShiftPlanner`**: la API dice GPL-3.0, el archivo es **AGPL-3.0**. Si se aloja
   como servicio, el copyleft de red se activa. Además está muerto desde 2018.
3. **Los dos repos de `Mphasis-ML-Marketplace`** (Apache-2.0, 3★ y 4★): son **fichas de
   marketplace** de un proveedor, no librerías mantenidas. Permisivas y sin comunidad.
4. **`optapy/optapy`**: muerto desde 2023. No es la vía Python, aunque el README sugiera lo contrario.
5. **`apache/incubator-kie-optaplanner`**: 3.512★ y es un **repo movido**. El sucesor es Timefold.
6. **`humanfactors/FIPS`** (la única ciencia de fatiga abierta del mundo): **AGPL-3.0**. No se
   enlaza dentro de un producto cerrado; se ejecuta como proceso separado o se reimplementa el
   modelo publicado desde la literatura.
7. **Cualquier *checker* FTL de GitHub como base de producto**: seis de los ocho medidos no tienen
   licencia, y dos de ellos **dicen «MIT» sólo en el README**.

## Plano de la custodia — qué se puede personalizar y qué hay que comprar (2026-11-29, decimoquinta pasada)

### Lo que existe y se puede customizar con IA encima

| Plataforma | Repo / sitio | Licencia (leída) | Qué es | Cómo se customiza acá |
|---|---|---|---|---|
| **TigerBeetle** | [`tigerbeetle/tigerbeetle`](https://github.com/tigerbeetle/tigerbeetle) | Apache-2.0 | Base de datos de transacciones financieras | Es el *sustrato* de custodia, no una app. Se le construye encima el modelo de proyección regulatoria. Ver Receta 44. |
| **Formance Ledger** | [`formancehq/ledger`](https://github.com/formancehq/ledger) | MIT | Libro programable (Numscript) | Guiones de reparto viajero→operador→proveedor con reglas por jurisdicción. |
| **LedgerSMB** | [`ledgersmb/LedgerSMB`](https://github.com/ledgersmb/LedgerSMB) | GPL-2.0-or-later | ERP contable web completo | Es la pieza más cercana a un back-office real, pero **copyleft**: sirve de back-office interno, no para empaquetar y revender. |
| **Firefly III** | [`firefly-iii/firefly-iii`](https://github.com/firefly-iii/firefly-iii) | **AGPL-3.0** | Gestor de finanzas | Incluido **con advertencia explícita**: AGPL alcanza el uso en red. Útil para prototipar y entender el dominio; **no** para una entrega a cliente. |
| **GOV.UK Travel Advice Publisher** | [`alphagov/travel-advice-publisher`](https://github.com/alphagov/travel-advice-publisher) | MIT | Publicador de avisos de viaje del Estado británico | Plataforma estatal real, viva (push 2026-11-27), MIT. Sirve al plano de *aviso*, no al de custodia. |

### Lo que hay que comprar, y por qué (medido, no supuesto)

**No existe ningún back-office / mid-office de agencia de viajes abierto con módulo de cuentas de
fideicomiso.** Ni permisivo ni copyleft. Lo que devuelven las búsquedas es otra cosa y conviene
nombrarla:

| Término | Repos | Qué son realmente |
|---|---|---|
| `tour operator management system` | 97 | **Spam SEO de proveedores.** Los primeros hits son BookingXML, TripFro y la cuenta `ssrm9055`: repos creados para posicionar, con texto de marketing y sin código. 0–4 ★, ninguno tocado desde 2022, ninguno con licencia. |
| `travel agency back office` | 24 | Lo mismo: `nickb4924/Travel-Back-Office-Systems`, `kcharles0126/-Mid-and-Back-Office-Solutions`. Folletos, no software. |
| `travel mid office booking accounting` | 2 | Nada utilizable. |

**Tipo de hallazgo nuevo para este KB: un tier de palabras clave poblado íntegramente por repos
de SEO de proveedores.** No es oferta escasa: es oferta **cero** disfrazada de 97 resultados. La
misma cuenta (`ssrm9055`) aparece en varias consultas distintas de este plano.

Las dos opciones comerciales que la búsqueda mandatoria sí devolvió, con lo que se pudo verificar:

- **Icaro** (SourceForge) — se publica como **GPLv2**, orientado a agencias y tour operadores.
  Copyleft y sin actividad reciente comprobada.
- **phptravels** — se vende como «travel CRM open source» pero su propia página de precios tiene
  un tier *Free (Open Source)* y un *Pro (Self-hosted License)* **comercial**: la versión abierta
  no es el producto completo. **No tratar como open source sin leer la licencia del tier free.**
- **travelcrm** (PyPI) — CRM para agencias en Pyramid; **la licencia no aparece en los resultados**
  y no la verificamos. No se cita como fundacional hasta leerla.

### La conclusión de compra para este plano

La custodia **no se compra como software**: se compra como **cuenta bancaria segregada, fianza o
membresía de fondo**. Lo que Globant construye es la *proyección regulatoria* encima de un libro
permisivo — qué parte del saldo está protegida, por qué esquema, y con qué reloj. Ver el hallazgo
principal en `intel/trends.md`.

## Deber de cuidado — plataformas reales que pueden alojar el expediente (2026-11-30)

**Decimosexta pasada.** El mercado comercial de este plano está consolidado y es caro: International
SOS, Crisis24 (GardaWorld), Everbridge, Healix, Riskline, Northcott Global Solutions. Ninguno es
open source. La pregunta útil para la práctica no es «¿hay un competidor open source de
International SOS?» — no lo hay — sino **«¿sobre qué sistema real se construye el expediente de
deber de cuidado sin partir de cero?»**. Esto es lo que existe, medido el 2026-11-30.

### El sustrato de ubicación: Traccar

| Plataforma | ★ | Licencia | Push | Qué resuelve |
|---|---|---|---|---|
| [`traccar/traccar`](https://github.com/traccar/traccar) | **8.213** | **Apache-2.0** | 2026-11-29 | Plataforma de rastreo GPS madura: >200 protocolos de dispositivo, geocercas, eventos, API REST, notificaciones |

**Es el hallazgo de verticales de la pasada.** Traccar es a este plano lo que Odoo es a ERP: un
sistema real, mantenido, **Apache-2.0**, que ya resuelve la parte aburrida y difícil —ingesta de
posiciones, geocercas, eventos, retención— y sobre el que se customiza. Nació para flotas, no para
viajeros corporativos, y esa diferencia es exactamente el trabajo de customización:

- **Lo que ya trae y sirve igual:** geocercas (¿el viajero entró en una zona de alerta?), eventos y
  notificaciones, API REST, retención configurable, multiusuario con permisos.
- **Lo que hay que construir encima:** el *gate* por ventana de viaje (Traccar asume que un
  dispositivo se rastrea siempre; un viajero **no**), la separación entre acceso de seguridad y
  acceso de jefatura, y el expediente append-only.
- **⚠️ La advertencia que hay que dar al cliente de entrada:** Traccar rastrea **dispositivos**.
  Montarlo sobre teléfonos de empleados sin el *gate* de viaje y sin DPIA convierte una obligación
  de seguridad en un sistema de vigilancia laboral. La customización no es un detalle: es el
  control de legalidad.

### Gestión de crisis y coordinación humanitaria

| Plataforma | ★ | Licencia | Push | Nota |
|---|---|---|---|---|
| [`sahana/eden`](https://github.com/sahana/eden) | 37 | **MIT** | 2026-11-27 | **Sahana Eden**: plataforma de gestión de desastres de linaje humanitario (personas, organizaciones, inventarios, incidentes). MIT y **viva**. Pocas estrellas, mucho dominio. |
| [`ushahidi/platform`](https://github.com/ushahidi/platform) | 735 | **NO VERIFICADA** (`NOASSERTION`) | 2026-11-27 | **Ushahidi**: mapeo de crisis por reportes de la gente. Referencia histórica del sector. Licencia no legible esta pasada. |
| [`nocomp/scribe`](https://github.com/nocomp/scribe) | 38 | AGPL-3.0 | 2026-11-22 | Gestión de crisis hospitalaria multi-sitio y multi-idioma. **AGPL: contaminante para producto cliente.** |
| [`CodeSchool-LK/relief-connect`](https://github.com/CodeSchool-LK/relief-connect) | 10 | MIT | 2025-12-03 | Coordinación de ayuda: necesidades, voluntarios, donantes. Chico pero MIT. |

**Sahana Eden es la pieza subestimada.** 37★ engaña: es un sistema con modelo de datos de respuesta
a desastres de años de uso real, con licencia MIT y push de hace tres días. Para un cliente que
necesita el lado «qué hacemos cuando pasa» del deber de cuidado —no el lado «dónde está la
gente»— es un punto de partida mejor que cualquier cosa escrita desde cero.

### Donde vive el viaje aprobado: HR/ERP

El *gate* de este plano («¿hay viaje aprobado y vigente?») vive en el sistema de RRHH o de gastos,
no en la plataforma de riesgo. Los sustratos reales, todos verificados hoy:

| Plataforma | ★ | Licencia | Push | Nota |
|---|---|---|---|---|
| [`odoo/odoo`](https://github.com/odoo/odoo) | **56.205** | **NO VERIFICADA** (`NOASSERTION`) | 2026-11-30 | ERP de referencia; módulos de RRHH y gastos. La API reporta `NOASSERTION` por el modelo de ediciones (Community vs Enterprise): **confirmar la licencia de la edición exacta antes de cotizar**. |
| [`frappe/erpnext`](https://github.com/frappe/erpnext) | **41.746** | GPL-3.0 | 2026-11-30 | ERP completo. **GPL-3.0: copyleft**, decide arquitectura — integrar por API, no enlazar. |
| [`frappe/hrms`](https://github.com/frappe/hrms) | 9.137 | GPL-3.0 | 2026-11-29 | RRHH sobre Frappe: empleados, ausencias, gastos. Misma consideración de copyleft. |

**La consecuencia de licencias, dicha una vez:** los tres sustratos de RRHH/ERP son copyleft o
inciertos, y los dos sustratos específicos del plano (**Traccar**, Apache-2.0; **Sahana Eden**, MIT)
son permisivos. **La arquitectura defendible, entonces, es poner la lógica propia en el lado
permisivo y hablarle al ERP por API** — nunca al revés. Es la misma conclusión a la que llegó el
plano del comprobante, por el mismo motivo.

### ⚠️ Una trampa de medición de esta sección

`GPS tracking server platform` → 24 repos, y **los seis primeros por estrellas son repositorios de
propaganda política en chino** (3.385★, 399★, 221★…), sin ninguna relación con rastreo GPS. Traccar
—la respuesta correcta y obvia— **no aparece en esa consulta**; hubo que buscarlo por nombre.
**La regla de la pasada 15 se confirma otra vez, y en su forma más cara: un conteo no es una
medición hasta leer los primeros hits, y la ausencia de la respuesta correcta en una búsqueda por
palabras no es evidencia de que no exista.**


---

## Liquidación interlineal — el plano sin plataforma, y hay que decirlo en la primera reunión (2026-11-30)

Decimoséptima pasada. Las otras secciones de este archivo nombran una plataforma real
customizable: QloApps para hotel, Odoo para ERP, Kamra para PMS, Traccar para ubicación. **Este
plano no tiene una.** No es una omisión de la búsqueda: es la característica del plano.

### Lo que ocupa el lugar de la plataforma son servicios de membresía, no software

| Pieza | Qué es | ¿Software que se instala? | ¿Organización en GitHub? |
|-------|--------|---------------------------|--------------------------|
| **SIS** (*Simplified Invoicing and Settlement*) | Capa de facturación entre aerolíneas y socios | **No.** Servicio de IATA; adherirse es **obligatorio** para liquidar por la ICH | **No existe** |
| **ICH** (IATA Clearing House) | Compensación y neteo; **más de 580** participantes; **66.010 M USD** en 2025 | **No.** Cámara de compensación, con protección ante incumplimiento y quiebra | **No existe** |
| **ACH** (*Airlines Clearing House*) | La segunda cámara, estadounidense, con la que SIS también interopera | **No** | **No existe** |
| **BSP** / **ARC** | Liquidación de ventas de agencia: BSP fuera de EE. UU., **ARC sólo en EE. UU.** (y ARC además **acredita**) | **No** | **No existe** |

**La consecuencia comercial, y es la frase para la reunión:** en este plano no se customiza una
plataforma, **se integra contra un servicio al que el cliente ya pertenece**. El entregable no es
«montamos el sistema de liquidación»: es **conciliación, puente y control**. Quien prometa un
motor de prorrateo propio está prometiendo reimplementar un manual que se pide por mail y se
reemplaza cada trimestre (ver `repos/foundations.md`).

### Lo que sí se puede montar, y es la pila honesta de este plano

Ninguna pieza es nueva para esta KB salvo la del medio; **se nombra la combinación, no se
re-mide lo ya medido**:

1. **El sustrato contable: Odoo o ERPNext** — ya medidos en este archivo. Es donde viven el asiento,
   el tercero (la aerolínea socia) y el libro mayor. No hay que construirlo.
2. **El motor de neteo: [`SetOff-Org/setoff-engine`](https://github.com/SetOff-Org/setoff-engine)**
   (Apache-2.0, `LICENSE`@main 11.357 B, 1★, creado 2026-10-06, push 2026-11-03). **La única pieza
   del plano con licencia permisiva, descripción clara y propósito exacto**: neteo multilateral
   determinista. Advertencia de tamaño dicha de frente: **1★ y dos meses de vida**. Se embebe y se
   testea, no se adopta a ciegas.
3. **El carril bancario: [`camt053`](https://github.com/sebastienrousseau/camt053)**
   (**Apache-2.0 OR MIT**, push de **hoy**) para leer el extracto `camt.052/053/054` y conciliar lo
   que el banco informa contra lo que la cámara liquidó.
4. **El libro, si hace falta retención: TigerBeetle** — ya medido en el pase 15, y sus
   *two-phase transfers* son literalmente «dinero comprometido y todavía no ganado». Se reusa esa
   sección, no se repite acá.
5. **La referencia de dominio: [`airsim/airrac`](https://github.com/airsim/airrac)** (LGPL-2.1,
   `COPYING`@**master**) — para **entender** el modelo de contabilidad de ingresos aéreos. Es
   **simulación** y es **copyleft débil**: se lee y se enlaza dinámicamente, no se forkea dentro de
   un producto cerrado.

### ⚠️ La trampa de medición de esta sección, y es la mejor de la KB

Buscar la plataforma de este plano por palabra clave devuelve, como **repo más estrellado**
(230★), [`danderfer/Comp_Sci_Sem_2`](https://github.com/danderfer/Comp_Sci_Sem_2): **el guion de
*Bee Movie***, que empieza *«According to all known laws of aviation…»*. Encabezó **cuatro**
búsquedas distintas del plano. En un archivo de *plataformas reales* eso es exactamente el fallo que
este archivo existe para evitar: **ordenar por estrellas sin leer la descripción publica un chiste
como infraestructura financiera.**

### La conclusión de compra para este plano

**No hay plataforma que comprar ni forkear.** Hay un ERP que el cliente ya tiene, una cámara a la
que el cliente ya pertenece, y **un hueco en el medio de 89.000 millones de USD anuales donde el
open source aporta un motor de neteo de 1★ y un lector de extractos bancarios.** Ese hueco es
trabajo de integración puro, y es la razón por la que este plano es vendible **a pesar** de —y en
realidad **por**— no tener software.

## Crucero y pasajero marítimo — hay plataforma, pero no es una vertical de crucero (2026-12-01, decimoctava pasada)

**La respuesta corta, para la primera reunión:** en este plano **no existe una plataforma
vertical de crucero** que se pueda tomar y customizar. Lo que existe es un **hub de datos de
buque** de calidad industrial y licencia permisiva, y hay que presentarlo como lo que es.

Esto se midió, no se supone: `harbour management system` = 26 repos, **todos** trabajos
prácticos de 1–4★ sin archivo de licencia; `port community system` = 154 **sin un solo
sistema portuario real** en la cabeza; `ferry booking system` = 44 cuyo primero (10★, MIT) se
describe a sí mismo como «código legacy muy malo para practicar»; `marina management` = 74
encabezado por un temporizador Pomodoro. No hay un Odoo, un OpenMRS ni un Moodle del crucero.

### La única plataforma real del plano

| Plataforma | Repo | Licencia (leída) | ★/forks | Push | Qué es, y qué no es |
|---|---|---|---|---|---|
| **Signal K Server** | [SignalK/signalk-server](https://github.com/SignalK/signalk-server) | Apache-2.0 (`LICENSE`, 10172 B) | 452★/231f | **2026-12-01** | **Es** el bus de datos del buque: normaliza NMEA 0183/2000, AIS y sensores a un árbol JSON y lo sirve por REST y WebSocket, con sistema de plugins y 61 repos en la organización. **No es** un PMS, no es un motor de reservas, no factura y no conoce al pasajero. Se usa como *fuente de verdad del buque*, no como vertical. |
| **Freeboard-SK** | [SignalK/freeboard-sk](https://github.com/SignalK/freeboard-sk) | Apache-2.0 (`LICENSE`, 11562 B) | 70★/60f | **2026-12-01** | La interfaz de cartas sobre Signal K. Sirve como front listo para una consola de operación. |
| **SensESP** | [SignalK/SensESP](https://github.com/SignalK/SensESP) | Apache-2.0 (`LICENSE`, 11357 B) | 212★/112f | 2026-10-29 | El lado hardware: sensores ESP32 que publican a Signal K. Relevante si el proyecto incluye instrumentar consumo o cadena de frío a bordo. |

### Lo que los listados recomiendan y no conviene tomar

- **OpenCPN** ([OpenCPN/OpenCPN](https://github.com/OpenCPN/OpenCPN), 1520★/656f, push
  2026-11-30) es el software más maduro del mundo marino y **GPL-2.0** (texto en
  `data/license.txt`, 29486 B). Como **aplicación de escritorio que el cliente usa**, perfecto.
  Como base de un producto embarcado que se entrega al cliente, contamina. No bifurcar.
- **`tbsalling/aismessages`** (171★, Java, push 2026-11-30) aparece primero en toda búsqueda
  de AIS en el ecosistema JVM y es **CC BY-NC-SA 4.0 — NO COMERCIAL**. Queda fuera de todo
  trabajo de cliente, en cualquier arquitectura. La salida es `pyais` (MIT) o `pyAISm` (MIT).
- **`tg12/phantomtide`** (130★) se vende como «plataforma global de inteligencia marítima» y
  **no tiene archivo de licencia**. Es lo primero que aparece y lo primero que hay que descartar.

### La recomendación de arquitectura, y el motivo es de licencia

Para un encargo de crucero, la pila que se puede entregar es:

```
Hospitalidad y pasajero  →  la vertical de hotel que esta KB ya validó (QloApps / Odoo),
                            NO una vertical de crucero, porque no existe
Dato del buque           →  Signal K Server (Apache-2.0) como hub
Posición y tráfico       →  pyais (MIT) — nunca aismessages (NC) ni Ais.Net (AGPL) embebido
Carta electrónica        →  s57-parser / tile57 / chartplotter (MIT) + enc-sync (Apache-2.0)
Cumplimiento (ETS, FuelEU,
lista de pasajeros)      →  SE ESCRIBE DE CERO. No hay nada que adoptar.
```

**Es la segunda vez en la historia de esta KB que la recomendación vertical es «no uses la
vertical del sector»** —la primera fue el pase 16 de la KB de healthcare, y ahí el motivo fue
que las verticales eran todas copyleft. **Acá el motivo es distinto y peor: no hay verticales.**

## Mercancía peligrosa — hay vertical, y está del lado de la carga; la cabina no tiene ninguna (2026-12-01, decimonovena pasada)

**Quinta vez que esta KB mira una vertical y la primera para el deber de aceptación de artículos
peligrosos.** El resultado es el más nítido de las cinco: **la vertical existe, es madura, es
propietaria, y resuelve el problema del lado equivocado del avión.**

### El titular a desplazar, y hay que nombrarlo en la primera reunión

**IATA DG AutoCheck** valida declaraciones de mercancías peligrosas (DGD) contra la **DGR vigente,
*incluyendo las variaciones de Estado y de operador***. En **marzo de 2026** IATA le sumó
**DG Digital** —declaración sin papel— como módulo integrado o solución autónoma. Adopción
reportada: Air France/KLM, Japan Airlines, All Nippon Airways y dnata, esta última conectándolo a
su almacén sobre **iCargo de IBS Software**. IATA ofrece además un asistente de IA sobre la DGR y
el ICHM. *(Fuentes: páginas propias de IATA — material de marketing del proveedor, no verificación
independiente.)*

**La cifra que explica por qué el titular invirtió.** IATA CargoIS reporta un aumento de **17,5%
interanual en 2025** en volumen de mercancías peligrosas, **impulsado en buena medida por las
baterías de litio**, sobre un orden de **~1,25 millones** de envíos DG al año entre aerolíneas,
transitarios y agentes de tierra. *(Cifras de IATA; marcadas como del proveedor.)*

> **LA DIVISIÓN QUE DEJA EL HUECO FACTURABLE, Y ES LA MISMA FORMA QUE ESTA KB VIO EN EDUCATION Y
> AUTOMOTIVE.** `DG AutoCheck` resuelve **la declaración de un expedidor sobre un envío de carga**:
> hay un documento, un expedidor identificado, un contrato y una cadena de custodia. **El deber de
> cabina no tiene ninguna de las cuatro cosas**: no hay declaración, el "expedidor" es un pasajero
> que no sabe que transporta mercancía peligrosa, el objeto es un accesorio de consumo con una
> etiqueta en mAh, y la decisión se toma en **segundos, en puerta o en el control de seguridad**.
> **Ninguna plataforma —abierta o propietaria— ubicada en esta pasada cubre el lado cabina.**

Y el detalle que convierte eso en argumento comercial: **DG AutoCheck ya modela las "State and
Operator Variations"**, que es exactamente el objeto que el bloque de EMEA de `intel/market.md`
identifica como el único que de verdad obliga en Europa (porque EASA sólo publicó un boletín no
vinculante y la regla la pone cada transportista). **El titular demostró que ese objeto es
modelable y vendible. Lo hizo para carga. Nadie lo hizo para el pasajero.**

### Zonas de aterrizaje abiertas, y ninguna es una vertical de viajes

No hay un "Odoo de mercancías peligrosas". Lo que hay son **tres substratos** que pueden alojar la
pieza, con licencia verificada por bytes en `repos/foundations.md`:

| Zona de aterrizaje | Licencia | Qué aporta | Límite honesto |
|---|---|---|---|
| [`eclipse-tractusx/digital-product-pass`](https://github.com/eclipse-tractusx/digital-product-pass) | **Apache-2.0** (11.504 B `33255181dfdb`) | La única pieza del plano con **custodio institucional** (Eclipse Tractus-X) y licencia permisiva. Visor de pasaporte digital de producto. | Es un **visor de DPP industrial**, no un motor de aceptación. Sin push desde **2025-09-18**. 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) |
| [`batterypass/BatteryPassDataModel`](https://github.com/batterypass/BatteryPassDataModel) | **CC-BY-4.0** (sólo en README) | **El esquema** donde viven química, capacidad y conformidad: el insumo que el plano necesita y que hoy nadie tiene. | **Borrador autodeclarado**, "demonstration purposes only", **"subject to change without notice"**. No contratable. ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| [`CSOAI-ORG/meok-iata-dgr-air-cargo-mcp`](https://github.com/CSOAI-ORG/meok-iata-dgr-air-cargo-mcp) | **MIT** (1.089 B `1c9416eae30e`) | Oráculo MCP de DGR / Anexo 18 / instrucciones de embalaje de litio. | **Carga, no cabina.** Y 0★: una persona, un mes de vida pública. |

### Lo que NO se tabuló, y por qué

- **Ningún módulo del app-store de Odoo**, por la razón de siempre en esta KB: sin dirección git
  verificable no hay licencia verificable.
- **`kish210/airload`**, aunque sea software de operaciones de vuelo real (peso y balance,
  AHM 560): su `LICENSE` dice **"All rights reserved"**. Aparece en `repos/foundations.md`
  **sólo para que nadie lo tome por abierto.**
- **Labelmaster y DGOffice**: nombres que aparecieron como hipótesis del mercado propietario y
  **las búsquedas NO los confirmaron**. **No se nombran como titulares porque no se verificaron**
  — y nombrar un competidor sin verificarlo es el tipo de dato que vuelve como error en una
  reunión.

## El ancla de confianza — no hay vertical, hay dos plataformas de identidad y un organismo que publicó código (2026-12-02, vigésima pasada)

**La respuesta honesta primero: para este plano no existe una «plataforma vertical» al estilo
Odoo, OpenMRS o Moodle.** No hay un sistema abierto, instalable y personalizable de verificación
de documento de viaje. Lo que hay son **dos plataformas de identidad digital de propósito
general** que se pueden vestir para el caso, y un **artefacto de gobierno** que sirve de
referencia. Se dice así en vez de inventar una vertical que no existe.

### Las dos plataformas reales que se pueden customizar con AI encima

| Plataforma | Repo | Licencia (leída por bytes) | ★ | Qué es, y qué le falta para este plano |
|---|---|---|---|---|
| **Procivis One** | [procivis/one-core](https://github.com/procivis/one-core) | Apache-2.0 (`LICENSE`, 11.340 B, `d3685c06c1d8`) | 164 | **La más cercana a una plataforma completa:** emitir, custodiar y verificar credenciales, con cumplimiento eIDAS 2.0, ISO 18013-5 e **ISO 18013-7**. Hay además `procivis/one-wallet` (154★, Apache-2.0). **Le falta la capa eMRTD: no lee el chip del pasaporte ni gestiona CSCA.** |
| **EUDI Wallet (capa de librerías)** | [eu-digital-identity-wallet](https://github.com/eu-digital-identity-wallet) | **Apache-2.0 las librerías y servicios; EUPL-1.2 las apps de referencia** | 783 (ARF) | Ya registrada en esta KB por la decimoquinta pasada. **La distinción de licencia sigue siendo la decisión de arquitectura:** se construye sobre `eudi-lib-*` y `eudi-srv-*` (Apache-2.0); las apps `eudi-app-*-wallet-ui` son **EUPL-1.2 y se leen como referencia de UX, no se forkean.** |

### El artefacto de gobierno, con su matiz completo

| Organismo | Repo | Licencia (leída por bytes) | Qué cubre | Advertencia |
|---|---|---|---|---|
| **Australian Passport Office** | [australian-passport-office/vds-nc-reader-library-android](https://github.com/australian-passport-office/vds-nc-reader-library-android) | Apache-2.0 (`LICENSE.txt`, 11.355 B, `3a4fc044197d`) | Lectura y evaluación de **VDS-NC** (sello visible de papel/QR de Doc 9303) | **Es VDS-NC, NO el chip.** Último push **2022-03-20**: publicado y abandonado. **Referencia, no dependencia.** |

**Es el único organismo emisor de documentos de viaje de todo el censo que publicó una librería
permisiva.** Vale como prueba de que se puede hacer, y como advertencia de lo que pasa después.

### Las piezas que se ensamblan encima, por función

| Función | Pieza | Licencia | Apto para entregable cerrado |
|---|---|---|---|
| Leer y verificar el chip (servidor / Go) | [gmrtd/gmrtd](https://github.com/gmrtd/gmrtd) | MIT (1.062 B `608cc57354cf`) | **Sí** |
| Leer el chip (iOS) | [AndyQ/NFCPassportReader](https://github.com/AndyQ/NFCPassportReader) | MIT (1.065 B `a7a07ad69b68`) | **Sí** |
| Leer y verificar el chip (Android) | [munkchunk/android-nfc-passport-reader](https://github.com/munkchunk/android-nfc-passport-reader) | Apache-2.0 (11.345 B `b01977b823af`) | **Sí** (1★: leer el código antes) |
| **Convertir una *master list* en anclas usables** | [Eginn-33/csca-masterlist-tools](https://github.com/Eginn-33/csca-masterlist-tools) | MIT (1.065 B `7b35ff80ecf7`) | **Sí** |
| Sellos visibles (parsear **y generar**) | [tsenger/vdstools](https://github.com/tsenger/vdstools) | Apache-2.0 (11.357 B `58d1e17ffe51`) | **Sí** |
| Verificar mDL en navegador | [stelauconseil/mdoc-web-verifier](https://github.com/stelauconseil/mdoc-web-verifier) | Apache-2.0 (11.356 B `ad9379625a97`) | **Sí** |
| Banco de pruebas: **emular un chip** | [hddotdev/passport-emu](https://github.com/hddotdev/passport-emu) | **GPL-3.0** (35.149 B `3972dc9744f6`) | **No** — oráculo fuera de proceso |
| Criptografía EAC v2 / PACE | [frankmorgner/openpace](https://github.com/frankmorgner/openpace) | **GPL-3.0** (`COPYING`, 36.092 B `0a4eb9f09317`) | **No** — copyleft |

### Lo que NO se nombra como plataforma, y por qué

- **No hay «vertical de verificación de viajero» abierta.** Se buscó (`border control open
  source`, `passport verification server`, `ePassport reader`) y lo que aparece son **librerías
  y apps de una persona**, no plataformas instalables. **Nombrar una vertical inexistente es el
  tipo de dato que vuelve como error en una reunión.**
- **El mercado de este plano es propietario y de pocos nombres**, y los que aparecieron en el
  censo con SDK comercial —`microblink/blinkid-android` (468★, `NOASSERTION`),
  `microblink/blinkid-ios` (400★, `NONE`), `DoubangoTelecom/ultimateMRZ-SDK` (205★,
  `NOASSERTION`), `recognito-vision/...` (sin licencia)— **son SDK de pago con repositorio de
  demostración**. Están listados **sólo para que nadie los tome por abiertos.** Los grandes
  integradores de frontera (Thales, IDEMIA, Veridos) **aparecieron como hipótesis de mercado y
  NO se verificaron en esta pasada: no se nombran como titulares.**
- **`ZeroPass/dmrtd` (98★) NO es una opción de plataforma** aunque su tracción lo sugiera: es
  **LGPL-3.0 o comercial de pago**, y la rama de pago **prohíbe redistribuir**. Ver
  `agents/top.md`, pase 20.

## Lo que agregó la vigesimoprimera pasada del 2026-12-03 — el tributo de pernoctación: ninguna plataforma abierta lo liquida, y la que más se acerca lo trata como un bug

**El hallazgo de plataforma, y es incómodo.** Ninguna de las plataformas abiertas de alojamiento
que esta KB ya tiene registradas **liquida** el tributo de pernoctación. Lo cobran como una línea
más del folio; ninguna modela la norma, la vigencia, la exención ni la declaración periódica.

### Las plataformas, contra lo que este plano necesita

| Plataforma | Licencia | ★ | Qué hace con el tributo | Veredicto para este plano |
|---|---|---|---|---|
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **OSL-3.0** | **14.538★** | Tiene tributo turístico como cargo configurable. **El resumen de búsqueda describe un PR #1901, «Apply tourism tax based on individual room occupancy», es decir el tributo por ocupación de la habitación tratado como corrección** | **Copyleft recíproco en red.** Y el matiz revela el nivel de madurez: por-persona es un *fix*, no el modelo |
| [`invopop/gobl`](https://github.com/invopop/gobl) | **Apache-2.0** (11.357 B leídos) | 323★ | Emite el documento con la línea de impuesto por jurisdicción | **La pieza permisiva correcta para la EMISIÓN.** No tiene concepto de noche ni de huésped |
| [`casazen/backend`](https://github.com/casazen/backend) | **MIT** (1.063 B leídos) | 0★ | Gestión de alojamiento con imposta **por comune**, con pagos y recibos | 0★ y rama `develop`: producto en curso, no plataforma |
| [`pvilas/hospedajes`](https://github.com/pvilas/hospedajes) | **GPL-3.0** (35.149 B leídos) | 6★ | Registro de huéspedes español, no tributo | Referencia de modelo de datos. **Copyleft** |

**Nota de honestidad sobre la fila de QloApps:** el endpoint `/pulls/{n}` devuelve **403** para
repos no adjuntos a esta sesión, así que **no pude verificar el estado de ese PR**. Queda como
descrito por el resumen de búsqueda y **no comprobado**. Lo que **sí** está medido con el endpoint
abierto es el repo: OSL-3.0, 14.538★, 847 forks, push 2026-11-20.

### El sistema real que se puede customizar con AI encima, y no es un PMS

**`keysethq/kurtaxe-daten` (CC-BY-4.0) funciona como la «plataforma de datos» de este plano** del
mismo modo que Odoo funciona para ERP u OpenMRS para salud: es el sistema de referencia sobre el
que se construye, y está publicado con permiso comercial explícito. Expone:

- `https://keyset.cloud/kurtaxe/v1/<localidad>.json` **sin clave, sin registro y con CORS
  abierto**, o el mismo fichero por jsDelivr desde el repo.
- `v1/orte.json` con las 351 localidades, `v1/orte.csv` con una fila por localidad **y
  temporada**, `v1/aenderungen.json` con **24 cambios ya decididos a futuro**, y
  `v1/kurtaxe.js`, **el propio calculador como módulo JavaScript**, el mismo que corre en las
  páginas del sitio.
- Montos en **céntimos**, y por cada tarifa la cita literal de la Satzung más el **sha256** del
  PDF y la fecha de verificación.

**Eso es customizable con AI encima de inmediato y sin negociar licencia**: el modelo de datos ya
separa norma, vigencia, zona, temporada, banda de edad y tope. Lo que falta es **cobertura
geográfica**, y ésa es la parte que se vende.

### Lo que ocupa el nivel de entrada, y es el quinto tipo de barrera del catálogo de la flota

En Escocia el nivel de entrada **no** lo ocupa software libre ni un proveedor bendecido por el
incumbente: lo ocupa **el Estado**. `visitorlevy.scot`, operado por el **Improvement Service** con
los councils y lanzado —según el Improvement Service— en **abril de 2026**, cubre registro,
declaración y pago para todos los esquemas aprobados, gratis para el alojador.

Retail dejó cuatro tipos de barrera: acreditación (DSA art. 40), incorporación o nacionalidad
(CAC), certificación o lista de dispositivos aprobados (DPP/AMWA) y **el incumbente a honorario
contingente**. **Éste es el quinto: EL PORTAL PÚBLICO GRATUITO.** Propiedades que conviene
distinguir de las otras cuatro:

- **No se puede desplazar con software**, porque no cobra: competir con gratis-y-obligatorio no
  tiene caso.
- **No cierra el mercado, lo desplaza**: resuelve el tramo alojador→autoridad **dentro de una
  jurisdicción** y deja intacto el problema del operador con propiedades en **muchas**
  jurisdicciones, que ahora enfrenta **N portales**.
- **Y deja un hueco propio que el portal no cubre**: decidir *qué* declarar —la imponibilidad,
  la tarifa vigente a la fecha de la noche, la exención, el tope— sigue siendo del alojador. El
  portal recibe la cifra; no la calcula ni la defiende.

**Consecuencia comercial, y es la del plano entero: no se vende un portal, se vende la
AGREGACIÓN y la PRUEBA.** El producto vendible es el que atraviesa jurisdicciones y deja rastro
auditable de con qué norma se calculó cada noche.

### Las piezas que se ensamblan encima, por función

| Función | Pieza | Licencia | Límite honesto |
|---|---|---|---|
| La norma como dato | `keysethq/kurtaxe-daten` | **CC-BY-4.0** | Alemania solamente |
| El cálculo por banda | `benstaydev/japan-stay-tax` | **MIT** | Japón; 1★, un autor |
| El formato de cable y el patrón «pedir el reglamento» | `connectis/ricestat` | **ninguna** | **Imitar el patrón, no tomar el código** |
| La emisión del comprobante | `invopop/gobl` | **Apache-2.0** | Ignora el vertical |
| El registro de huéspedes (ES) | `tmillan123/SES-hospedajes-assistant` | **MIT** | Registro policial, no tributo |
| El registro de huéspedes (IT) | `zumatt/generatore-schedine-alloggiati-web` | **MIT** | Sólo genera el txt |

### Lo que NO se nombra como plataforma, y por qué

- **Ningún ERP abierto modela este tributo.** No lo busqué en Odoo ni en ERPNext módulo por
  módulo: **declarado como hueco de cobertura mío**, no como ausencia en el producto. Lo que sí
  está medido es que ninguna de las plataformas de alojamiento que esta KB ya registró lo
  liquida.
- **Las herramientas comerciales existen y conviene nombrarlas para no prometer de más**: hay
  software de visitor levy para autoalojamiento escocés en el mercado (Bookster), y Avalara
  vende contenido de tarifas de alojamiento y MyLodgeTax. **El mercado eligió el plugin de PMS
  comercial.** Que exista no falsa el hallazgo del plano —sigue sin haber capa abierta— pero sí
  fija contra qué se compite.
- **TaxLens** apareció como «API gratuita de impuesto de alojamiento» en una nota de prensa; **su
  listado no declara licencia**, así que **no entra** como pieza abierta.


## Plataformas del plano de la franja, y la que resultó ser el hallazgo (2026-12-03, pasada 22)

### No hay plataforma de franjas. Hay dos PMS Apache-2.0 y una trampa de licencia

Buscando plataforma vertical para este plano el resultado es claro y negativo: **ninguna plataforma
abierta modela una franja aeroportuaria.** Lo que sí hay, medido y con licencia leída:

| Plataforma | Repo | Licencia (leída en bytes) | ★ | Ficheros | Commit | Veredicto |
|---|---|---|---|---|---|---|
| **Kamra PMS** | [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | **Apache-2.0** (11.358 B, `cfc7749b96f6`) | 121★ | 2.167 | 2026-12-02 | **Tomable y es el hallazgo del plano** |
| **HAIP** | [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | **Apache-2.0** (10.760 B, `856482d34bf7`, sin alcance añadido) | 63★ | 1.878 | 2026-11-29 | Tomable; **sólo 2 ficheros mencionan MCP** |
| **QloApps** | [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **OSL-3.0** | **14.538★** / 847f | n/m | 2026-11-20 | ⚠️ **copyleft con disparador de red — no empaquetable** |
| miniCal | — | — | — | — | — | **MUERTO**: 404 en `ls-remote`. Control negativo |

**La forma de la capa, en una línea: el 98 % de las estrellas está en la licencia que no se puede
usar.** QloApps solo tiene 14.538★; los dos Apache-2.0 suman 184★.

### ★★★ Kamra PMS: un tercero implementó, en producción y con licencia, la baranda que esta KB derivó

Esto es el equivalente del hallazgo de `kurtaxe-daten` en la pasada 21, y es más fuerte.

Esta KB viene sosteniendo, pasada tras pasada, una regla de diseño propia: **el agente calcula y
propone, pero no fija el precio ajeno ni certifica** (Patrón 17 «el agente que no fija el precio
ajeno», Patrón 21 «el agente calcula, el agente no certifica»). Era **nuestra** regla, derivada de
los planos normativos.

`Kamra-PMS` la tiene **escrita en su README y respaldada por el código**, y lo dice así:

> «**Prices always come from Kamra.** Quotes, tax, deposits and availability are computed by
> Kamra's pricing code. An AI can ask for a quote or post a charge; **it never invents a number**,
> and rate guardrails refuse anything outside the floor and ceiling.»

Y la arquitectura que lo hace cumplir, medida en el árbol, no en el README:

- **Un solo camino de escritura.** El mostrador, la API REST, el asistente y los clientes MCP
  llaman a las **mismas funciones gobernadas**; cada llamada se verifica contra los roles y la
  propiedad de la persona, y **todo cambio queda en el Activity Log con quién, qué y por qué**.
- **178 herramientas MCP gobernadas**, y **el número es verificable**: `docs-site/mcp-tools.md` se
  **genera** desde `kamra/mcp_tools.py` con `gen_mcp_tools.py`, y tiene **exactamente 178
  encabezados** `### \`nombre()\``. Conté los encabezados del artefacto generado; no cité la cifra
  del README. (El registro vive en la tupla `TOOLS` de `mcp_tools.py`, 2.845 líneas, con
  `TOOL_COUNT = len(TOOLS)` y un índice `BY_NAME`.)
- **OAuth propio para MCP**, como entidades de primera clase: doctypes `mcp_oauth_client` y
  `mcp_oauth_grant`, más `mcp_access.py` con **dos roles** que abren el servidor, asignados por un
  admin del hotel, y `require_roles` en cada endpoint. **El agente hereda los permisos de una
  persona; no tiene un carril propio.**
- Conexión declarada para Claude y ChatGPT: `claude mcp add --transport http kamra https://pms.<host>/mcp`.
- v1.0 publicada el **2026-07-05**. Su propia afirmación de ser el primer PMS abierto, gratuito y
  MCP-nativo es **suya y no la verifiqué**; lo que sí verifiqué es la licencia, el recuento de
  herramientas y la capa OAuth.

**Por qué importa comercialmente:** es la primera plataforma del vertical sobre la que se puede
poner un agente **sin construir primero la capa de gobierno**, y con licencia Apache-2.0. Para una
conversación de hospitality es el punto de partida por defecto desde esta pasada.

### Señal regional que no esperaba, y vale para APAC

`Kamra` es **india**: su i18n trae interfaces en **siete lenguas de India** (`bn`, `hi`, `kn`, `ml`,
`mr`, `ta`, `te`) además de inglés, alemán, español, árabe RTL, portugués de Brasil, indonesio,
filipino, vietnamita, suajili y chino simplificado.

Esto corrige, en parte, el hueco de APAC de esta pasada: **la búsqueda de franjas en APAC devolvió
cero repositorios, pero el PMS abierto más vivo del vertical es de la región.** La oferta de APAC
existe **una capa por encima** del plano de la franja. No se puede decir «APAC no produce software
de travel»; sí se puede decir «no produce software de franjas», que es otra cosa.

### Cómo se customiza con AI encima, concretamente

Sobre `Kamra` **no hay que construir la baranda**: ya está. Lo que se construye encima es lo que el
PMS no sabe, y en este plano es todo lo de la franja. Receta en `compose/patterns.md` (Recetas 67 a
70). Sobre `HAIP` hay que construir **también** la capa de gobierno: tiene **2 ficheros** que
mencionan MCP contra **194** de Kamra, así que su etiqueta de «AI platform» es, hoy, de marca.

⚠️ **Procedencia de HAIP:** llegó por un listado de ProductHunt/SourceForge y por un artículo de
`dev.to` firmado `dusan_telivity` — **la misma organización que publica el repo** (`TelivityAI`).
Es **autopromoción**, lo cual no lo invalida pero obliga a medir en el árbol, que es lo que hice.

## Plataformas del plano del dato anticipado de carga — y la que no existe (2026-12-03, pasada 23)

**El veredicto primero: ninguna plataforma abierta declara carga a una aduana.** Lo que hay son
plataformas de transporte genéricas, y el módulo de carga aérea no está en ninguna.

### Las plataformas medidas

| Plataforma | Repo | Licencia | ★ | ¿Sirve de base? |
|---|---|---|---|---|
| **Apache OFBiz** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.155 | **Sí** — la única con tracción y licencia permisiva. Trae pedidos, inventario y envíos; **no** trae guía aérea ni manifiesto 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) |
| **ERPNext** | [`frappe/erpnext`](https://github.com/frappe/erpnext) | **GPL-3.0** | 41.815 | **No para un entregable propietario.** Tiene módulo de stock y entregas |
| **Fleetbase** | [`fleetbase/fleetbase`](https://github.com/fleetbase/fleetbase) | **AGPL-3.0** | 5.050 | **No** — copyleft con disparador de red, igual de inservible que el OSL-3.0 de la pasada 22 |
| **dambro-freightbroker** | [`mdambro/dambro-freightbroker`](https://github.com/mdambro/dambro-freightbroker) | **Apache-2.0** | 0 | Sólo como referencia: TMS de corretaje, 0★ |
| **Awesome-Air-Cargo-Management** | [`ishandutta2007/Awesome-Air-Cargo-Management`](https://github.com/ishandutta2007/Awesome-Air-Cargo-Management) | MIT | 1 | **No es plataforma, es un índice** — y su propia conclusión es que los sistemas de producción de carga aérea son **casi exclusivamente comerciales** |

### Lo que esto significa, dicho sin adornos

El plano tiene **ontología abierta** (MIT), **conversores abiertos** (UPL-1.0) y **cero plataforma**.
No hay un «Odoo de la carga aérea». La comparación con los otros planos de esta KB es útil:

- En hotelería (pasada 22) **sí** hay plataforma abierta: dos Apache-2.0 y un OSL-3.0 con 14.538★.
- En carga aérea **no hay ninguna**, y el índice MIT del propio nicho lo dice en voz alta.

**Causa medida, no especulada:** el sistema de producción de carga aérea tiene que hablar con
**canales de Estado cerrados** (ACAS en EE. UU., ICS2 en la UE, VUCEM en México) y validar contra un
**esquema que no se publica** (Cargo-XML, detrás del portal de IATA). Un proyecto abierto puede
escribir el modelo de datos — y lo hizo, es MIT — pero **no puede incluir ni el canal ni el esquema**.
Eso explica por qué la capa de plataforma quedó comercial mientras la capa de modelo quedó abierta.

### Cómo customizar con AI sobre lo que sí existe

La base utilizable es **OFBiz (Apache-2.0) + las librerías UPL-1.0 de riege**, y la capa AI va encima
de la **traducción y la validación**, no de la declaración:

1. **OFBiz** como maestro de envíos, partes y consignatarios.
2. **`riege/cargoxml-jaxb`** para parsear XFWB/XFZB entrantes.
3. **`riege/one-record-converter`** para llevarlos a ONE Record y **obtener `ValidationResult`**.
4. El agente actúa **sobre los `ValidationMessage`**: explica el defecto, propone el campo que falta,
   y **no firma ni transmite** la declaración.
5. La transmisión al Estado queda en el conector comercial acreditado. **Es un límite de diseño, no
   una carencia del prototipo** — ver el patrón de baranda de la pasada 22.

⚠️ **No usar `IATA-Cargo/one-record-demonstrator` ni `one-record-two-nodes` como base de un
entregable**: ejecutan, son el camino que IATA recomienda, y **no tienen licencia** (verificado: 7
nombres × 2 ramas, ninguna respuesta 200). Sirven para aprender en local; no para entregar.

## Plataformas del plano del tiempo compartido — lo que se puede customizar y lo que hay que construir (2026-12-03, pasada 24)

| Capa | Qué existe de verdad | Licencia | Veredicto para un engagement |
|---|---|---|---|
| PMS / reservas por noche | [Kamra PMS](https://github.com/Kamra-PMS/kamra-pms) (121★, 2.167 archivos, commit 2026-12-02) | **Apache-2.0** | **La base recomendada.** Permisiva, activísima, sin cuota por habitación. Hay que escribirle el intervalo encima |
| PMS / reservas por noche | [QloApps](https://github.com/Qloapps/QloApps) (14.540★) | **OSL-3.0** | Copyleft incompatible con GPL; se corre como producto separado, no se embebe en entregable propietario |
| PMS / reservas por noche | [HotelDruid](https://github.com/digital-druid/hoteldruid) (20★) | AGPL-3.0 | Sólo si el cliente acepta AGPL en red |
| ERP debajo del PMS | [globcomqatar/hospitality_pms](https://github.com/globcomqatar/hospitality_pms) sobre Frappe v16 / ERPNext v16 | MIT (el módulo) | Ruta permisiva si hace falta contabilidad y CRM de verdad. **Ojo: ERPNext es GPL-3.0**; el módulo MIT no cambia la licencia del framework |
| Inventario de intervalos / puntos | **NO EXISTE** en ninguna plataforma open source medida | — | **Hay que construirlo.** Es el núcleo del engagement |
| Intercambio entre resorts (RCI / Interval International) | Redes propietarias, **sin esquema publicado** | — | Integración por acuerdo bilateral; no hay estándar abierto que implementar |
| Gestión del caso de salida | [CD-debug/aurora-crm](https://github.com/CD-debug/aurora-crm) (Next.js + Supabase, 138 archivos) | **NINGUNA** | No ingestible. Prueba que el caso existe |
| Libro mayor de créditos | [ARYA-RAY-0/stayledger](https://github.com/ARYA-RAY-0/stayledger) (58 archivos, doble entrada autoconciliable) | **NINGUNA** | No ingestible. Es el único intento del lado operador |

### Lo que hay que decirle al cliente en la primera reunión

1. **No hay un Odoo del tiempo compartido.** En otros planos de esta KB la respuesta era «tomá la
   plataforma y ponele AI encima». Acá la plataforma no modela el activo. Lo que se customiza es un
   PMS por noche; **el intervalo, el saldo de puntos y el año de uso son desarrollo nuevo**.
2. **El activo es un derecho sobre un calendario, y en dos regiones es algo más.** En Australia el
   tiempo compartido es un **managed investment scheme** bajo la Corporations Act 2001 — un producto
   financiero, con el régimen de licencias y divulgación que eso implica. En México el contrato de
   adhesión **debe estar registrado en PROFECO antes de poder vender** (art. 65 LFPC). En Brasil cada
   fração de tempo lleva **matrícula propia** en el registro inmobiliario (Lei 13.777/2018). Un diseño
   de datos que trate el intervalo como una reserva larga falla los tres.
3. **La compuerta comercial del lado salida es un modelo de precio, no software.** Las empresas de
   salida cobran a honorario contingente. Ver la corrección de la pasada 24 en `intel/trends.md` 99:
   **acá el software solo no alcanza para desplazarlas**, porque su cuello de botella es la captación.
4. **Elegir Kamra (Apache-2.0) y no QloApps (OSL-3.0)** si el entregable va a contener código propio
   que el cliente quiera licenciar de forma cerrada.

## Plataformas del plano de la compensación — ninguna la modela, y el hueco tiene forma de expediente (2026-12-03, pasada 25)

La pregunta de plataforma del plano es: **¿existe un sistema abierto que lleve el expediente de un
reclamo de compensación aérea de punta a punta?** Medido: **no**. Lo que existe son piezas
genéricas que habría que adaptar, y la adaptación tropieza con la licencia antes que con la
funcionalidad.

| Plataforma | Licencia (medida) | ★ | Qué resolvería del plano | El límite real |
|---|---|---|---|---|
| [espocrm/espocrm](https://github.com/espocrm/espocrm) | AGPL-3.0 | 3.694 | Expediente por reclamante, SLA de respuesta, historial | AGPL alcanza el servicio en red: contamina un SaaS de reclamos |
| [docusealco/docuseal](https://github.com/docusealco/docuseal) | AGPL-3.0 | 19.214 | Firma del poder de representación y de la carta | Igual que arriba; licencia comercial disponible aparte |
| [documenso/documenso](https://github.com/documenso/documenso) | AGPL-3.0 | 15.989 | Firma con trazabilidad | Igual |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | **Sustainable Use License v1.0** | 212.936 | Orquestar: detectar vuelo, calcular, enviar, escalar | **Prohibido en entregable facturado** — y las ramas distintas de `master` no están licenciadas |
| [camunda/camunda](https://github.com/camunda/camunda) | `spdx = null`, **no leída** | 4.371 | BPMN del flujo de adjudicación y escalamiento al regulador | Licencia sin determinar: no usar hasta leerla |
| [davidupdesign/eu261-delay-checker](https://github.com/davidupdesign/eu261-delay-checker) | GPL-2.0 | 0 | Lo más cercano a «plataforma»: plugin WordPress con REST API y WP-Cron | Copyleft + atado a WordPress + sólo EU261 |

### Lo que ninguna plataforma del vertical modela

Ningún PMS, GDS, OTA abierta ni CRM de viaje modela **la obligación de compensar** como entidad.
No hay un campo «disrupción», ni «causa imputable al transportista», ni «importe debido». El
expediente de reclamo vive hoy en hojas de cálculo de los despachos y en los paneles privados de
las *claim farms* que cobran a comisión.

**La compuerta del plano es la 4.ª del catálogo de la flota: el incumbente a honorarios de éxito.**
Igual que en el plano de fondos comerciales de retail, el nivel de entrada está ocupado por un
**modelo de precio**, no por software: las *claim farms* cobran entre el 25 % y el 50 % del importe
recuperado y **no cobran nada si no recuperan**. No hay barrera legal, ni certificación, ni lista
aprobada — hay un «gratis hasta que cobremos». Software abierto tiene que competir contra eso.

La consecuencia comercial es la misma que registró retail: **tarificar contra una contingencia, no
contra una licencia.** Y la lectura específica de este plano: el margen de la *claim farm* sale de
la **asimetría de información**, no del trabajo — el cálculo que justifica su comisión son las 105
líneas de `engine.js` que esta pasada midió. Cuando el cálculo es público y gratuito, lo que queda
de la comisión es el trámite y el riesgo procesal.

### La plataforma pública que sí existe, y es el canal, no el producto

En tres de las cuatro regiones el **Estado** publica el canal de reclamo, y ése es el punto de
integración que una solución debe tomar en serio:

- **EMEA** — organismos nacionales de aplicación (NEB) por Estado miembro, más el procedimiento
  europeo de escasa cuantía.
- **NA** — formulario de DOT (EEUU) y la CTA canadiense, hoy con **97.000 reclamos acumulados** y
  una reforma que propone derivarlos a firmas de ADR acreditadas.
- **LATAM** — Argentina: **conciliación en línea y gratuita de la ANAC** (Res. 188/2026, Decreto
  809/2024), con plazos duros: 10 días hábiles para aceptar y 5 más tras el segundo aviso.
  Brasil: `consumidor.gov.br` y la ANAC. Colombia: Aerocivil, y el art. 3.10.2.18 del RAC 3 permite
  reclamar **sin agotar** antes el reclamo directo ante la aerolínea.
- **APAC** — China: línea **12326** de la CAAC.

**Dónde está el entregable de plataforma:** no en otra calculadora, sino en el **conector al canal
oficial** — un sistema que arme el expediente con los plazos de cada canal como reloj de primera
clase. El reloj argentino (10 + 5 días hábiles) y el canadiense (30 días de respuesta del
transportista, 1 año para reclamar) son requisitos de producto, no notas al pie.

## Plataformas del plano del ruido — el titular es un binario del regulador, y la capa abierta es de medición, no de adjudicación (2026-12-03, pasada 26)

### Qué ocupa el nivel de entrada

| Capa | Quién la ocupa | Licencia / precio | Qué se puede construir encima |
| --- | --- | --- | --- |
| **Modelo normativo (EE. UU.)** | **AEDT** de la FAA | Propietario, **gratuito**, exigido para contornos Part 150 | **Nada que lo sustituya.** Sólo preparación de entradas, auditoría de supuestos y explicación de resultados |
| **Modelo normativo (UE)** | **Método ECAC Doc 29** (documento), alineado en el Anexo II de la 2002/49/CE | El método es público; las implementaciones comerciales no | **Implementación propia es legal y ya existe abierta** (ver `agents/top.md`) |
| **Datos de aeronave** | Base **ANP** de EASA/EUROCONTROL, v2.3 (2020-10-14) | **«Reproduction is authorised, provided the source is acknowledged»** — redistribuible con atribución | Empaquetado, versionado y validación de tablas |
| **Rendimiento de aeronave** | **BADA** de EUROCONTROL (vía `pybada`) | **EUPL-1.2 + enmienda** con obligación de protección de datos | Alternativa permisiva: `openap` (LGPL-3.0) |
| **Monitorización física** | Terminales de medición de fabricantes especializados | Propietario, hardware | Integración, no reemplazo |

### Lo que ninguna plataforma del vertical modela

**Ningún PMS, ningún sistema de gestión aeroportuaria y ningún ERP abierto modela una CUOTA DE
RUIDO.** Lo que falta, concretamente, es el objeto contable del plano:

- **el presupuesto de cuota** (p. ej. el *noise quota* de Heathrow: **2.735 puntos** en verano y
  **2.415** en invierno según documentación operativa y una fuente de blog respectivamente, con
  **3.250** y **2.550** movimientos) y su **consumo acumulado** movimiento a movimiento;
- la **clasificación QC** de cada aeronave y el **devengo** del punto al despegar o aterrizar dentro
  de la banda nocturna (**23:30–06:00** para la cuota; **23:00–07:00** para contornos);
- el **saldo** y la proyección de agotamiento — la pregunta que un operador hace de verdad:
  *¿llego a fin de temporada con la cuota que me queda?*

Es aritmética de libro mayor sobre un presupuesto con unidad propia, **y no hay ningún módulo
abierto que la lleve.** La razón es la de pass 8 reproducida: **el presupuesto de cuota y su consumo
son datos de relación entre aeropuerto, aerolínea y Estado, y no se publican** — así que no hay
nada que envolver.

### La plataforma que sí existe y no se debe confundir

**`NoiseModelling` (Université Gustave Eiffel, GPL-3.0, 247 estrellas)** es una plataforma de
modelado de ruido **madura y viva** — **de carretera y ferrocarril (CNOSSOS-EU)**. **No modela
ruido de aeronave.** Se registra aquí porque es exactamente el resultado que devuelve una búsqueda
por «open source noise modelling platform» y **no sirve para el Anexo II aéreo**. Para un estudio
aeroportuario hay que ir a la capa Doc 29.

### Cómo customizar con AI sobre esto, sin prometer lo que no se puede

1. **No ofrecer «contornos alternativos» en EE. UU.** La salida oficial es AEDT y no es disputable.
2. **Sí ofrecer la capa de supuestos:** de dónde salió cada movimiento, qué sustitución de aeronave
   se usó, qué perfil, qué mezcla de flota — el expediente que el regulador pide aprobar **antes**
   del análisis, y que hoy se arma a mano.
3. **Sí ofrecer el libro mayor de cuota**, que no es modelado y por tanto no está gobernado por el
   modelo obligatorio: devengo, saldo, proyección y alerta.

## Capa de plataforma para el plano del pasivo de fidelización (vigesimoséptima pasada, 2026-12-03)

| Plataforma / pieza | Licencia (archivo leído) | Qué resuelve del plano | Qué hay que construir encima |
|---|---|---|---|
| [QloApps](https://github.com/Qloapps/QloApps) | **OSL-3.0** en el núcleo, **AFL-3.0** en módulos de terceros | PMS + motor de reservas + sitio del hotel, autoalojado y sin comisión | Todo lo de fidelización. **Y revisar licencia módulo por módulo** |
| [jvillatox/loyaltyos](https://github.com/jvillatox/loyaltyos) | MIT, 1.079 B `ae22f65a1f6c` | Programa de puntos completo con libro mayor inmutable y expiración | La **valuación**: precio de venta independiente, tasa de *breakage*, cronograma de ingreso diferido |
| [craveup-oss/opensource-loyalty](https://github.com/craveup-oss/opensource-loyalty) 🔄 **hoy [`craveup-oss/openregulars`](https://github.com/craveup-oss/openregulars)** (viva, 7★) | Apache-2.0, 10.786 B `bdc57b11386c` | Clasifica el pasivo (`promotional` / `stored_value`) y reporta saldo pendiente | El cálculo contable y el mapeo a IFRS 15. El repo es de **restaurantes**, no de viajes |
| [Apache OFBiz](https://github.com/apache/ofbiz-framework) | Apache-2.0 | ERP abierto con contabilidad general donde asentar el ingreso diferido | El módulo de fidelización: OFBiz no modela millas 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) |
| [Odoo Community](https://github.com/odoo/odoo) | **LGPL-3.0** (no MIT) | `loyalty` nativo para retail y e-commerce | Aviación/hotelería y la valuación. La LGPL condiciona el empaquetado |

### La advertencia de licencia de esta pasada: QloApps no es permisivo

Es la plataforma hotelera abierta más recomendada del mercado y **no es MIT ni Apache**. El núcleo
está bajo **OSL-3.0**, los módulos de Webkul conservan su licencia en su propio directorio raíz y
otros módulos van bajo **AFL-3.0**: **tres regímenes en un mismo despliegue**. La OSL-3.0 es una
licencia recíproca, y las fuentes consultadas **no coinciden** en si cuenta como OSI-aprobada —una la
llama recíproca aprobada, otra la marca como «no claramente OSI»—. Para un encargo esto no es un
detalle: **hay que verificar licencia por módulo antes de comprometer arquitectura**, y declararlo.

### Lo que ninguna plataforma abierta hace

Ningún ERP ni plataforma de fidelización abierta medida produce el artefacto que la norma contable
exige: el **cronograma de ingreso diferido por millas emitidas y no canjeadas**, con su tasa de
*breakage* y su análisis de sensibilidad. OFBiz tiene dónde asentarlo y no sabe qué asentar;
LoyaltyOS sabe cuántos puntos hay y no sabe cuánto valen; craveup sabe **clasificar** el pasivo y no
calcularlo. Tercera industria en que esta flota encuentra la misma forma: **la contabilidad está, el
objeto del vertical está, y el puente entre los dos no está escrito.**

## Plano del animal vivo — el vertical sí modela al animal, pero como **carga**, y el puente no está escrito (2026-12-03, pasada 28)

Aquí hay que corregir una afirmación que yo mismo hice en `agents/top.md` de esta pasada, porque
medida sobre otro conjunto de repos resulta parcial: **`IATA LAR` aparece 0 de 8 veces entre los
repos de viaje con mascota, pero la plataforma de carga aérea abierta SÍ la nombra como
especificación.** El estándar operativo del sector es conocido en el lado **flete** y desconocido en
el lado **pasajero**. Ésa es la forma real del plano.

| Plataforma | Repo | Licencia (leída en bytes) | ★ | `pushed_at` | Ficheros | Qué modela del animal vivo |
|---|---|---|---|---|---|---|
| **SkyCargo OSS** | [muneeb-io/skycargo-oss](https://github.com/muneeb-io/skycargo-oss) | **MIT**, 1.338 B `6412bc24728d` (GitHub dice NOASSERTION — ver modo 19) | 4★ | **2026-12-03** | 539 | **El único que modela al animal como carga regulada.** `AVI: 'Live Animals'`, `LA: 'Live animals service'`, `spec: 'IATA Live Animals Regulations'`, `TACT Rules 3.7.2 — live animals (AVI)`, y **NOTOC como entidad de primera clase en el esquema** |
| CargoFlow | [Bouyagui-diakite/CargoFlow](https://github.com/Bouyagui-diakite/CargoFlow) | **sin fichero de licencia** | 0★ | 2026-11-01 | 148 | AWB, DGR IATA, NOTOC (20 ficheros), «Live Animals» en 1 fichero. Sin licencia ⇒ no utilizable |
| ita-web-frontend | [M5Csoftware/ita-web-frontend](https://github.com/M5Csoftware/ita-web-frontend) | **sin fichero de licencia** | 0★ | 2026-11-17 | 57 | Interfaz de AWB/MAWB alineada a Resolución 600b y e-AWB Cargo-IMP/XML; «Live Animals» en 3 ficheros |
| air-cargo-lms | [anirudhatalmale6-alt/air-cargo-lms](https://github.com/anirudhatalmale6-alt/air-cargo-lms) | **sin fichero de licencia** | 0★ | 2026-10-05 | 128 | AWB, cargos, tracking de transportista. **Cero referencias al animal vivo** |

### ★ Modo de fallo de licencia 19.º, y por primera vez el badge se equivoca **en contra** del repo

`muneeb-io/skycargo-oss` es **MIT canónica e intacta** —leída completa, 1.338 B,
sha256 `6412bc24728d`— y GitHub la reporta **`NOASSERTION`**. La causa está en el propio fichero:
debajo de un `---`, después del texto MIT completo, el autor añadió

> `Third-party notice: IATA standards references (AWB, C-IMP, SSIM, DGR, TACT) are the property of`
> `IATA. This project implements the underlying logic in good faith for interoperability and`
> `education only, and is not endorsed by or affiliated with IATA.`

Eso **no toca la concesión**: no añade condiciones, no limita el campo de uso, no reclama nada sobre
el software. Es un *disclaimer* de marcas de terceros. Pero basta para que el detector deje de
reconocer la plantilla y devuelva `NOASSERTION`.

**Los dieciocho modos anteriores de esta flota describían badges que prometían más de lo que la
licencia concedía. Éste es el primero que promete menos.** La lectura correcta de `NOASSERTION` no es
«sin licencia» ni «licencia dudosa»: es **«el detector se rindió»**. Y aquí rendirse le costó el
badge a la única plataforma permisiva del plano. Regla práctica: **`NOASSERTION` obliga a leer; no
autoriza a descartar.** Es la mitad que faltaba del modo 10 (databricks, permisivo en apariencia y
vacío en sustancia): el error de medida va en los dos sentidos.

### El puente que nadie escribió, por cuarta vez en esta KB — y por primera vez con las dos orillas permisivas

Grep cruzado, sensible a mayúsculas, sin *lockfiles* ni binarios:

| | SkyCargo OSS (MIT, carga) | PetWaymark (Apache-2.0, documento) |
|---|---|---|
| `AVI` / `NOTOC` / `TACT` / `AWB` | **sí** — `NOTOC` es modelo Prisma (`notocs Notoc[]`, `document String // rendered NOTOC text`) | **cero** |
| `rabies` / `microchip` / `vaccinat` / `health certificate` | **cero ficheros** | **sí** — reglas tipadas con `effective_from` |
| `2026/131` / `576/2013` / `2016/429` / `Part 235` | **cero ficheros** | `2026/131` ×15, `2026/705` ×2 |

**Son dos mitades exactas del mismo problema y no se conocen.** SkyCargo sabe **mover** al animal y
no sabe si **puede entrar**; PetWaymark sabe si puede entrar y no sabe **cómo se despacha**. El
documento que une las dos mitades —el certificado veterinario que viaja con el AWB y el NOTOC que
avisa al comandante de que hay un animal a bordo— no existe en ningún repo medido.

Y lo que lo vuelve el hueco más construible que esta KB ha encontrado: **las dos orillas son
permisivas** (MIT y Apache-2.0). En el plano del pasivo de fidelización (pasada 27) y en los dos de
retail que encontraron esta misma forma, al menos una orilla era copyleft, sin licencia o propietaria.
Aquí no: **el puente se puede escribir y publicar.** El cuello de botella es el único eslabón
copyleft, la lectura del microchip (ver `repos/foundations.md`), y se resuelve aislándolo como proceso.

### ★ Tres homónimos de software para el término exacto del plano, en un solo repo

`quarantine` da 9 ficheros en SkyCargo OSS y **ninguno es cuarentena animal**:

1. **estado de stock de AWB** — `QUARANTINED: "b-red"`, y «Allocate, quarantine and watch utilization»
   sobre rangos de numeración estilo CASS;
2. **informes de cobertura de test** — `"quarantine": {"executed_lines": [], ...}`;
3. **cola de descarte del gateway EDI** — «only-once, idempotency, exponential backoff, quarantine».

Y su único hit de `CDC` es `"sha512-fMVUDUEx0/uIEDM0Mz3dHznCCDCeIophYb1QG..."`: **base64 en un
lockfile**, exactamente el fallo que esta misma pasada acababa de documentar en `repos/trending.md`.
La predicción se cumplió dentro de la propia pasada. Es la tercera vez en esta KB que el homónimo
cae sobre *el término técnico del plano* (`breakage` en la 27, `tenan` en retail): cuando el plano se
llama como un concepto de ingeniería, **el conteo no sirve y hay que leer**.

### Slug muerto descrito **con licencia** por un resumen de búsqueda — 9.º de la flota

`GroupMaria/ACSMS` fue descrito como «Air Cargo Shipping Management System» y **con licencia
GPL-2.0** —el único de su lista con licencia declarada— y **da 404 en `git ls-remote`**. Se publica
como código en línea y nunca como enlace. Noveno caso de la flota y el patrón no se agota: **el
resumen de búsqueda inventa el campo que más confianza transmite, la licencia.**

---

### Plano de la especie protegida (pasada 29): la capa de plataforma existe, es de la ONU, y es gratis para el regulador

A diferencia de casi todos los planos que ha abierto este KB, aquí **sí hay una plataforma vertical madura** para el obligado principal (la Autoridad Administrativa CITES de cada país). No es abierta, y eso define la oportunidad.

| Plataforma | Quién la hace | Modelo | Qué cubre | Estado medido |
| --- | --- | --- | --- | --- |
| **eCITES BaseSolution** | Secretaría CITES + UNCTAD (programa ASYCUDA de automatización aduanera), desarrollo financiado por Suiza | **Gratis para la Parte**: el desarrollo «has already been paid for and is therefore not charged to the Party». Soporte core ~US$105k/año | Solicitud, tramitación, emisión y reporte de permisos CITES | Desplegada en **Mozambique y Sri Lanka** según documento de la Secretaría. Dirigida a las Partes que no tienen sistema electrónico de permisos |
| **Species+ / CITES Checklist** | UNEP-WCMC | API pública con token | Taxonomía, apéndices, cuotas de exportación, suspensiones de comercio, anexos UE | Activa; es la base de `rcites` |
| **CITES Trade Database** | Secretaría CITES / UNEP-WCMC | descarga pública | Comercio declarado a nivel de envío | Activa; su envoltorio canónico está **archivado** |
| **Wildlife Trade Portal** | TRAFFIC | API con cuenta | Incidentes de tráfico: especies, categoría, detenidos, condenas, decomisos | Activa; la consume `wwf-traffic` |

### ★★★ Sexta puerta del catálogo de la flota: **EL INCUMBENTE SOBERANO FINANCIADO POR DONANTE**

Aplicando N110 antes de declarar inmaduro el nivel de entrada: **no lo está**. Pero la puerta es de un tipo que esta flota no había catalogado.

El nivel de entrada lo ocupa `eCITES BaseSolution`, y sus propiedades son:

1. **Precio cero para el comprador.** El desarrollo lo pagó un donante bilateral (Suiza); a la Parte no se le cobra.
2. **Aval del propio regulador.** Una decisión del Comité Permanente pide a las Partes «take note of the eCITES BaseSolution as an automated permit management system option that is now available to Parties for implementation».
3. **Integración con la infraestructura aduanera ya instalada**, ASYCUDA, que es el sistema de aduanas de referencia en gran parte del sur global.
4. **El comprador es un Estado**, con ciclos de compra y requisitos de soberanía de datos propios.

Es la **sexta puerta**, tras: acreditación (DSA art. 40), incorporación/nacionalidad (CAC), certificación o lista de dispositivos aprobados (DPP/AMWA), el incumbente a honorarios contingentes (recuperación de deducciones en retail), y el intermediario designado obligatorio (pasada 28 de travel).

**Y es la puerta más difícil de las seis para el software abierto**, porque combina precio cero con aval normativo: no basta con ser mejor ni con ser gratis. **La estrategia viable no es competir con eCITES: es construir en las capas que eCITES no cubre** — el lado del transportista (ver abajo) y la analítica sobre el dato ya publicado.

### ★★★ El vacío de plataforma, y es el más nítido del plano: **CERO software para el transportista**

eCITES sirve al **Estado que emite el permiso**. Los doce repos sirven al **analista que estudia el dato publicado**. Nadie sirve a la **aerolínea o al aeropuerto que mueve el ejemplar** — que es precisamente donde ocurre la interdicción.

Lo que el transportista recibe en lugar de software son **convenios y capacitación, y caducan**:

| Instrumento del lado transportista | Alcance | Estado medido |
| --- | --- | --- |
| **ROUTES Partnership** (Reducing Opportunities for Unlawful Transport of Endangered Species), financiado por USAID, con IATA, ACI y TRAFFIC | Formación y guías para personal de aviación | **TERMINÓ EN 2022.** IATA lo dice en su propia página. Los materiales siguen descargables en TRAFFIC, ACI e IATA, pero **sin dueño que los actualice** |
| **Wildlife Sentinel**, app de reporte para personal de aviación (ROUTES + Crime Stoppers International) | Reporte de sospechas por el personal | Lanzada en 2021, dentro del programa que cerró en 2022. **No se encontró repositorio abierto** |
| **Declaración de Buckingham Palace** | Compromiso de la industria del transporte | **+70 aerolíneas** firmantes junto a IATA. Es un compromiso, no un sistema |
| **Avianca + WCS** | Capacitación de personal en aeropuertos y revisión de políticas internas de detección y reporte, Colombia y Ecuador | **VIVO.** Firmado jun-2023, extendido en 2024 a Colombia y la región (ver LATAM en `intel/market.md`) |
| **Alianza por la Fauna Silvestre y los Bosques** (Perú, con delegación UE) | Programa regional | **FINALIZÓ** sus acciones |

**Patrón: en el lado del transportista los instrumentos son acuerdos con fecha de caducidad y material de capacitación huérfano. Tres de los cinco ya terminaron.** Ninguno dejó código abierto detrás.

Esto es lo contrario del patrón habitual de este KB. En la mayoría de los planos el defecto es «nadie escribió esto». Aquí **sí se escribió — pero se escribió como PDF de capacitación financiado por un donante, y el donante se fue.** Un entregable que caduca con la subvención no es infraestructura.

### ★ Un homónimo que estuvo a punto de entrar en la tabla, y cómo se descartó

`wildlife-dynamics/wwf-traffic` llegó por una búsqueda de «wildlife seizure» y el nombre invitaba a leer «traffic» como **tráfico vehicular o movimiento animal** — la organización `wildlife-dynamics` es la de `ecoscope`/EarthRanger, que hace analítica de **movimiento** de fauna. Habría sido un falso positivo exacto del tipo que esta flota ya registró (el `tenan` = «multi-tenant» de retail, el `MAPA` = «mapa» de la pasada 28).

Se resolvió **leyendo el README.md** (no el `README.html`, que es el mismo documento compilado por pandoc): el workflow «connects directly to the TRAFFIC Wildlife Trade Portal to download wildlife trafficking incident reports». Es **TRAFFIC la ONG**, y el tema es tráfico ilegal. **Entra en la tabla con razón.** Regla: ante un nombre ambiguo, el desempate es el README en su forma fuente, y verificarlo cuesta un comando.

## Plano del precio total — el vertical abierto modela el IMPUESTO con precisión quirúrgica y no modela el CARGO (2026-12-03, pasada 30)

**Qué se midió y cómo.** `TelivityAI/haip` (Apache-2.0, 63★, 44 forks, push 2026-11-30) clonado
completo: **1.878 ficheros versionados**, recorridos con `git grep` término por término. No es una
lectura del README: es un conteo sobre el árbol.

**El resultado, en una línea:** el motor fiscal es **mejor de lo que pide cualquiera de las cuatro
normas regionales**, y el concepto que las cuatro normas exigen **no existe**.

| Capacidad | ¿Existe en HAIP? | Evidencia medida |
| --- | --- | --- |
| Reglas de impuesto por propiedad | **Sí** | Tabla `tax_rules` con `code`, `type`, `rate`; módulo `tax` con controlador, servicio y 5 DTO |
| Reparto de un cargo entre dos tipos de IVA | **Sí, y es refinado** | Tipo de regla `split_component` + columna `split_percentage`, añadido explícitamente para que los hoteles alemanes repartan el desayuno entre 7 % (comida) y 19 % (bebida) |
| Precio con impuesto incluido | **Sí, a nivel de plan tarifario** | `isTaxInclusive?: boolean` en `create-rate-plan.dto.ts:87` |
| Cargo obligatorio como entidad propia | **No** | `mandatoryFee` 0 ficheros, `resortFee` 0, `destination_fee` 0, `amenity_fee` 0 |
| Marca «¿este cargo es inevitable?» | **No** | `is_mandatory` 0 ficheros, `unavoidable` 0 |
| Proyección al precio anunciado | **No** | `advertised` aparece **1 vez en 1.878 ficheros**, y es una línea de especificación |
| *Resort fee* como caso conocido | **Sólo como cadena en un test** | `code: 'RESORT_FEE'` en `apps/api/src/modules/tax/tax.service.spec.ts:612` |

Y la especificación del propio proyecto enuncia el deber correctamente, en
`specs/domain-4-lodging-agents.md`:

- línea 169 — «*Total cost breakdown: base rate + taxes + resort fees + mandatory fees (the REAL price)*»
- línea 175 — «*Must include ALL mandatory fees in total (resort fees, facility fees, destination fees often excluded from advertised rate)*»

### Por qué esto es una oportunidad y no una crítica

El proyecto **ya decidió** cuál es la conducta correcta y la dejó escrita. Lo que falta es
estructura de datos, y es pequeña: **un booleano por cargo y una proyección**. Concretamente, el
cambio mínimo que hace a HAIP cumplidor en las cuatro regiones:

1. Añadir `is_unavoidable boolean not null default false` a la entidad de cargo (y a `tax_rules`,
   porque el tributo de pernoctación **es** inevitable y CMA209 lo mete en el total anunciado).
2. Derivar `displayed_total = base + Σ(cargos donde is_unavoidable) + Σ(impuestos aplicables)` y
   **servir ese número como el primer precio** en el motor de reservas y en el canal Connect
   (`connect-booking.service.ts` ya calcula un total con impuesto incluido: es el punto de enganche,
   línea 130).
3. Guardar, por reserva, el **primer precio mostrado** junto al total final. Sin ese par de
   números no hay prueba de cumplimiento, y es exactamente lo que los auditores externos del plano
   reconstruyen desde afuera con Playwright.

El punto 3 es el que ningún detector externo puede dar y el operador sí: **el vendedor es el único
que puede registrar el primer precio en el momento en que lo mostró.** Ahí está el producto.

### Lo que NO se pudo verificar en esta pasada

- **`Qloapps/QloApps`** (14.540★, **OSL-3.0**) — no medido, árbol grande. *Hueco declarado.* Y la
  licencia importa: **OSL-3.0 es copyleft con cláusula de red**, no permisiva; la plataforma
  hotelera abierta más estrellada del vertical no es un punto de partida permisivo.
- **`minical/minical`**, recomendado por un resumen de búsqueda como «open-source PMS» con motor de
  reservas, inventario y CRM: **404 en `ls-remote`**. No existe.
- **OpenTravel / HTNG / NDC**: no se comprobó si el formato de cable distingue cargo obligatorio de
  impuesto. *Hueco declarado* — y es la pregunta más valiosa que queda abierta en el plano.

## Plano de la devolución al viajero — el ERP abierto implementa el régimen que Japón acaba de ABOLIR (2026-12-03, pasada 31)

### El hallazgo de la capa de plataforma

Ninguna plataforma abierta modela una **venta tax-free con reintegro**. Lo que modelan todas, y
modelan bien, es la **exportación a tipo 0 %**: en Odoo, una *posición fiscal* que mapea al cliente
extracomunitario a un impuesto del 0 % y le factura sin IVA.

**Y eso es exactamente el régimen que acaba de retirarse.** El sistema japonés anterior al
2026-11-01 era «tax-off at till»: la tienda no cobraba el impuesto. Desde el 2026-11-01 el viajero
**paga el precio con impuesto incluido** y lo recupera *después* de que aduana confirme la salida.
El modelo del ERP abierto —quitar el impuesto en la caja— es el modelo **viejo**.

| Plataforma | Licencia | Qué modela hoy | Qué le falta para este plano |
| --- | --- | --- | --- |
| **Odoo** (Community) | **LGPL-3.0** (no MIT) | Posiciones fiscales que aplican 0 % de exportación automáticamente a clientes fuera de la UE. Blogs de partners para EAU describen que el POS «**can be configured** to flag qualifying tourist transactions» y listan un código de régimen «*tax refunds to tourists scheme*» | **No existe módulo terminado.** Ninguna fuente encontrada muestra captura de pasaporte, documento de reintegro, ni registro de la validación aduanera. Es configuración y desarrollo a medida, no funcionalidad |
| **ERPNext / Frappe** | GPL-3.0 | Facturas conformes a IVA. Una propuesta del foro Frappe sugiere **marcar la Sales Invoice para categorizar la venta como venta a turista** | La propuesta es de la era 2019 y **no consta implementada**. Declarado como hueco de mi cobertura, no como ausencia probada en el producto |
| [`R1M1R/duty-free-erp-system`](https://github.com/R1M1R/duty-free-erp-system) | **NINGUNA** | **Lo único que sí captura pasaporte y vuelo en la caja**, con multidivisa USD/KGS/EUR y «customs compliance» | Persiste en `localStorage`/`sessionStorage`. Es una demo de front-end, sin API ni backend |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | **Apache-2.0** (11.358 B, `cfc7749b96f6`) | PMS hotelero completo, 121★/83 forks, empujado hoy | Fuera del plano: el alojamiento **no** genera derecho a reintegro de exportación (es consumo en destino) |

### Por qué el hueco es estructural y no un retraso

Tres razones medidas, no inferidas:

1. **El dato del plano es el más sensible de la relación comercio–operador.** El documento de
   reintegro, la comisión del operador y la tasa de conversión no se publican en ninguna parte.
2. **La validación es un acto de Estado sin especificación pública** (ver `agents/top.md`, pasada
   31): no hay esquema que un módulo pudiera implementar aunque quisiera.
3. **El operador ya ocupa el hueco y cobra por ocuparlo.** Global Blue declara en su propio sitio
   una cuota de mercado del **70 %** —*afirmación de la propia empresa, no cifra independiente*— y
   desde 2025 forma parte de **Shift4 Payments Group**. Planet (antes Premier Tax Free), respaldada
   por Advent International, declara operar en **64 mercados**. Un módulo abierto tendría que
   hablar con su API cerrada para cerrar el circuito.

### El puente que sí se puede construir hoy, y es pequeño

El tramo abierto empieza y acaba **antes** de aduana. Lo que un vertical puede hacer sin pedir
permiso a nadie:

- **Elegibilidad en la caja**: tomar `akiba-labs/japan-tax-free-refund` (MIT) como librería de
  reglas y evaluar, en el momento de la venta, si el ticket alcanzará el mínimo por tienda y día.
- **Agrupación por (tienda, fecha)**: es la regla que decide el derecho en Japón (¥5.000 sin
  impuesto) y en Australia (A$300 con GST, **mismo ABN**, sumando varias facturas incluso de días
  distintos). Un ERP que no agrupe así calcula mal el derecho.
- **El reloj**: 90 días en Japón, 60 días antes de la salida en Australia, 60 días en Tailandia,
  3 meses tras el mes de compra en el modelo general de la UE. **Es un vencimiento por línea**, y
  es exactamente lo que `Cyb3rlinx/reclaim` modela on-chain como `departureDeadline`.
- **La regla todo-o-nada por ticket**: si falta un solo artículo de un recibo, *nada* de ese recibo
  se reintegra (Japón). Un POS que no conserve la composición del ticket destruye el derecho.

Lo que **no** se puede construir: el sello. Ahí se detiene todo el software abierto del plano.

## Pasada 32 — plataformas sobre las que se puede montar el plano del menor que cruza la frontera

**Ninguna plataforma abierta del vertical modela al menor no acompañado.** Medido, no supuesto: la
capa de reserva abierta no tiene el concepto, y la que lo tiene está detrás de una credencial.

| Plataforma | Licencia | Qué aporta al plano | Qué le falta |
|---|---|---|---|
| **HAIP PMS** (canónico en GitHub, org `TelivityAI`) | Apache-2.0 (según su propia ficha) | PMS hotelero autoalojado completo: reservas, folio, facturación, auditoría nocturna | No tiene concepto de huésped menor ni de adulto responsable. Un hotel **no puede registrar a un menor solo**, y eso es precisamente lo que obliga a la carta en Japón. |
| **QloApps** | **OSL-3.0** (no MIT/Apache) | La opción autoalojada más recomendada para hotel pequeño/mediano con motor de reserva directa | Licencia no permisiva; sin modelo de acompañante. |
| **HotelDruid** | **AGPL-3.0** | PMS veterano autoalojado | Copyleft de red; sin modelo de acompañante. |
| **Sabre / GDS** (vía `simulador-sabre`) | Propietario; el simulador es MIT | **Es el único lugar donde el menor no acompañado es una entidad de primera clase**: `3UMNR1` como SSR sobre un segmento | Inaccesible sin **PCC** (credencial de agencia). Lo abierto imita las teclas, no transacciona. |
| **e-Notariado / AEV** (Brasil) | Estatal-notarial, cerrado | El único flujo del mundo donde la autorización del menor es **nativamente digital y aceptada en frontera** (Policía Federal, desde febrero de 2023) | Sin API pública documentada que se haya podido encontrar; la emisión exige videollamada notarial. |
| **Portal de Servicios del INM** (México) | Estatal, cerrado | Trámite en línea del Formato SAM | **Sin el sello del INM el documento no es válido.** El último tramo es un acto de Estado. |

**Advertencia de abastecimiento que conviene conservar:** una auditoría de 2026 citada por
Stayntouch —**proveedor, y por tanto parte interesada**— sostiene que la mayoría de los
repositorios hoteleros abiertos están abandonados, sin licencia o sin commits recientes. Coincide
con lo que este KB mide pasada tras pasada, pero la fuente es comercial: úsese como hipótesis a
verificar repo por repo, no como dato.

**Lo que sí se puede construir encima, y es el único tramo libre:** el **expediente probatorio
previo al viaje** (qué documentos exige cada país para este menor, este acompañante y esta ruta) y
su verificación de completitud. No la emisión, que es estatal; no la reserva, que está tras el PCC.
Ver `compose/patterns.md`, Recetas 101-104.

## Pasada 33 — plataformas sobre las que montar el certificado: el PMS abierto no modela la instalación, y el CMMS que la modela no es hotelero

El plano de la seguridad edilicia necesita un sistema que sostenga **activo → plan de inspección →
hallazgo → acción correctiva → certificado con vencimiento**. Medido: **ninguna plataforma vertical
abierta de hospitalidad modela nada de eso**, y las que lo modelan no saben qué es un hotel.

### Lo que hay, con su licencia y su límite

| Plataforma | Licencia | Qué aporta al plano | Límite medido |
|---|---|---|---|
| **Odoo Community** — módulo `maintenance` | **LGPL-3.0** (el núcleo Community; **no es MIT**) | Equipo, solicitud de mantenimiento, plan preventivo y calendario recurrente. Es el esqueleto correcto. | **No modela obligación legal ni certificado con vencimiento.** Lo que falta se vende como add-on **propietario (OPL-1)**: `maintenance_inspection_forms` (8cells) hace inspección con plantilla reutilizable, bloquea la inspección cerrada contra edición y borrado, y escala al responsable si falla — **pagado y cerrado**; `cs_maintenance_inspections` añade calibración y reporte para auditoría, también de pago. **El patrón de retail se repite exacto: la capacidad de cumplimiento existe sólo como add-on pagado de terceros.** |
| **ERPNext** — `Maintenance Schedule` / `Maintenance Visit` | **GPL-3.0** | Doctypes de plan y visita de mantenimiento. | **Hueco declarado de mi cobertura, no ausencia en el producto:** no verifiqué de primera mano si modela certificado ni vencimiento normativo. Una pasada futura debe leer los doctypes. |
| `kpaeye/Firesafetrack` | **Sin licencia** | El modelo de datos **más cercano al plano** que existe abierto: equipos, tipos de equipo, ubicaciones, inspecciones, **desviaciones**, acciones correctivas, reportes. PWA offline + Supabase. | Sin licencia → inusable. Y **cero referencias normativas**: registra la desviación y no puede decidir si incumple. |
| `audreeedale/Fire-Equipment-Inspection` | **Sin licencia** | Agenda recurrente **anual/semestral/mensual** por domicilio y cliente, con historial de defecto **por activo** y foto. Rails 8.1.3. | Sin licencia. Su propio README lo declara «early draft, set up for local development only». Sesgado a NSW (Australia). |
| `pefp96-web/fire-safety-tools` (`kit/`) | **Sin licencia** | 30 páginas de PWA de campo con **diccionario de defectos** y pantalla de **판정 (juicio)**: es el único abierto que llega a emitir un veredicto. | Sin licencia, y la base normativa es sólo coreana. |

### Lo que ninguna plataforma hotelera abierta hace

Verificado contra las plataformas que esta KB ya tiene registradas en este mismo fichero: **ningún
PMS abierto modela la instalación de protección contra incendios como activo con régimen de
inspección.** Un PMS abierto modela habitación, tarifa, reserva, huésped y folio. La instalación
—rociador, detector, pulsador, puerta cortafuego, bomba, torre de refrigeración— **no existe como
entidad en ninguno.**

Esto es consistente con el resultado de la pasada 32 (ninguna plataforma PMS abierta modela huésped
menor con adulto responsable) y apunta a la misma causa estructural: **el PMS abierto modela el
ingreso, no el deber.**

### La recomendación, y es de construcción, no de adopción

No hay nada que adoptar. La ruta defendible es **Odoo Community `maintenance` (LGPL-3.0) como
esqueleto de activo y plan**, extendido con un módulo propio que aporte las tres entidades que
ninguna plataforma abierta tiene:

1. **Obligación** (jurisdicción, norma citada, alcance, periodicidad, umbral de aplicabilidad).
2. **Certificado** (emisor, fecha de emisión, **vencimiento**, documento adjunto, estado).
3. **Veredicto** con tres valores, no dos: **conforme / no conforme / no evaluable** — la tripleta que
   `Batool-Jaber/ifc-compliance-checker` acierta (`PASS` / `FAIL` / `CANNOT_BE_EVALUATED`) y que
   `kpaeye/Firesafetrack` no tiene, que es precisamente por lo que no puede juzgar.

⚠️ **Cautela de licencia sobre el esqueleto:** Odoo Community es **LGPL-3.0**, no MIT. Un módulo
Odoo es un derivado y hereda. Para un cliente que exija código propietario, el esqueleto correcto no
es Odoo sino `ifc_checker` (MIT) más un modelo de datos propio.

---

## Capa vertical del plano de la propina (34.ª pasada, 2026-12-03)

> **La pregunta de esta sección es la que el KB de retail dejó planteada para toda la flota: ¿hay una
> plataforma abierta que ya opere el proceso, para montarle una capa agentic encima? Para la propina,
> la respuesta medida es NO.** Y el nivel de entrada no está ocupado por un software gratuito
> bendecido por el incumbente, ni por una firma a honorario contingente: está ocupado por
> **el sistema de registro**, que ya tiene el dato.

### Lo que se midió de primera mano, no deducido de resúmenes

| Consulta a `search/repositories` | Resultados | Lectura |
|---|---|---|
| `odoo tip pool` | **0** | Ningún módulo Odoo abierto de reparto de propinas |
| `odoo propinas` | **0** | Tampoco en castellano |
| `erpnext tips` | **1, y es ruido** | `Yosef-AlSabbah/Docker-ERPNext-Cookbook`: recetario de Docker, el acierto está dentro de *«configuration tips»*. Tercera aparición en la flota del defecto de palabra compuesta (tras `PLU`⊂`plugin` y `tenan`⊂`multi-tenant`) |
| `pos tip pool open source` | **0** | — |
| `restaurant pos gratuity module` | **0** | — |

**Ninguna plataforma vertical abierta modela una propina.** Ni Odoo (LGPL-3.0, verificado en el
archivo), ni ERPNext/Frappe HRMS (GPL-3.0), ni Dolibarr (GPL-3.0). Declaro el alcance con precisión:
**busqué por repositorio y por módulo; no auditué el código fuente de cada ERP función por función.**
Si existe un `hr_tips` en algún repositorio corporativo de terceros, esta medición no lo vería.

### Quién ocupa hoy el nivel de entrada — y es la parte comercialmente decisiva

| Plataforma | Qué resuelve | Modelo | Por qué importa para un encargo |
|---|---|---|---|
| **Toast** (Tips Manager + Toast Payroll) | Pooling y *tip-out* dentro del propio TPV, y **mapeo de la propina obligatoria a un código de ingreso tratado como salario NO-propina** en la nómina | Cerrado, incluido en la suscripción del TPV | **La tricotomía jurídica sobre la que gira todo el plano ya está implementada — en software cerrado y dentro del sistema de registro.** El incumbente no tiene que convencer a nadie: ya posee el reloj y la venta |
| **Gratuity Solutions / GratShare** | Motor dedicado de pools, *tip-outs*, cargos por servicio y exportación a nómina | Cerrado, SaaS | Es el especialista puro del plano; define el vocabulario de producto que un cliente va a citar |
| **etip** | Reparto y distribución de propinas | Cerrado, SaaS | Competidor directo del anterior |
| **Gusto** | Integra gestión de propinas con nómina y RR. HH. | Cerrado, SaaS | Es la ruta por la que el problema entra como «asunto de nómina» y no como «asunto de hostelería» |

### La sexta barrera de entrada de esta flota: **el sistema de registro**

El catálogo de barreras que esta flota viene construyendo tenía cinco entradas: acreditación
(DSA art. 40), incorporación/nacionalidad (CAC), certificación o lista de dispositivos aprobados
(DPP/AMWA), **el incumbente a honorario contingente** (KB de retail) y **el Estado como emisor único
de un artefacto sin formato público** (§187 de esta KB). El plano de la propina no encaja en ninguna
y aporta la sexta:

> **Barrera 6 — EL SISTEMA DE REGISTRO.** No hay barrera legal, ni certificación, ni lista, ni
> contingencia. El incumbente es gratuito *en el margen* porque **ya tiene el fichaje y ya tiene el
> ticket**, y el reparto es una función derivada de dos datos que él custodia. Una herramienta
> abierta no compite contra una licencia: compite contra **la gravedad del dato**, y antes de
> calcular algo tiene que conseguir datos que no posee.

**Cómo se vende contra esta barrera, concretamente.** No por precio ni por funcionalidad de reparto
—eso ya viene incluido—, sino por las **dos cosas que el sistema de registro estructuralmente no
hace**: (1) **ser multi-TPV y multi-país**, porque un grupo hotelero con Toast en EE. UU., otro TPV
en España y un tercero en Brasil no tiene ningún sistema que reparta con la regla correcta en cada
sitio; y (2) **defender el reparto ante un tercero** —tribunal británico, DOLE filipina, Profeco
mexicana, comisión brasileña de más de 60 empleados—, que exige **tabla normativa fechada,
trazabilidad y documento**, no un informe de TPV. El TPV calcula; **nadie adjudica**.

⚠️ **Cautela de licencia sobre el esqueleto, repetida aquí porque aquí es donde se decide:** el reloj
(Kimai) es **AGPL-3.0** y el copyleft alcanza el servicio; la nómina abierta (Frappe HRMS) es
**GPL-3.0**. Para entregable propietario, los dos se **integran por API** y no se derivan. Los únicos
permisivos verificados del substrato son `jekkos/opensourcepos` (MIT, 2537 B, `d0feb2cbd116`) y
`medusajs/medusa` (MIT, 1075 B, `f792b19e548b`, marcado `NOASSERTION` por GitHub).

## Capa vertical del plano del viajero fallecido (35.ª pasada, 2026-12-03)

**Pregunta de la capa: ¿qué plataforma abierta existente puede operar un caso de repatriación?**
Respuesta medida: **ninguna lo hace hoy, y sólo dos pueden adoptarse como base.**

| Plataforma | Repo | Licencia real (leída) | ★ | Qué opera hoy | Qué le falta para el plano |
|---|---|---|---|---|---|
| **Sunrise CMS** | https://github.com/cityssm/sunrise-cms | **MIT**, `LICENSE.md` 1 106 B `db5b54219eed` | 21★/9f, `pushed_at` **2026-12-03** | registros de cementerio, parcelas, inhumaciones, contratos — **en producción en un municipio real** | no conoce frontera, ni *laissez-passer*, ni aerolínea; es el **destino**, no el **tránsito** |
| **`ume`** | https://github.com/mwaurallan/ume | **MIT**, `LICENSE` 1 061 B `8358344b4c1c` | 0★/0f, 2026-04-13 | gestión de morgue, mínima | todo el expediente documental |
| **Thanatos** | https://github.com/SylvainBoudacher/Thanatos | **MIT**, `LICENSE` 1 062 B `5fc489f0bae8` | 3★/2f, **2022-08-16** | marketplace funerario («uberización del mercado mortuorio») | abandonado 4 años; **tómese el modelo de dominio, no el código** |
| **`after-death-assistant`** | https://github.com/PaddyGilliland1/after-death-assistant | **MIT**, `LICENSE` 1 072 B `c4a82072e283` | 0★/0f, 2026-07-25 | sucesión e inventario patrimonial, lado familia | es *post-mortem administrativo*, no logístico |

### ★ El hallazgo de la capa vertical: el mantenedor es un AYUNTAMIENTO

`cityssm/sunrise-cms` lleva en su `LICENSE.md` **`Copyright (c) 2026 The Corporation of the City of
Sault Ste. Marie`** — un municipio de Ontario— y su `pushed_at` es **hoy mismo, 2026-12-03**. Es,
de todo lo medido en este plano, **el único software vertical que está mantenido, licenciado MIT y
en operación real**, y lo sostiene un gobierno local, no un proveedor. Comercialmente esto cambia la
conversación: la base no es un proyecto de hobby ni un producto con muro de pago, es
**infraestructura municipal publicada**, y un municipio es un mantenedor estable pero **sin
incentivo alguno a internacionalizar**: Sault Ste. Marie no repatría cuerpos a Oaxaca. **La
extensión transfronteriza es territorio libre y no competido.**

### Lo que los listados sugieren y NO conviene tomar (verificado uno por uno)

| Candidato | Por qué aparece | Por qué no |
|---|---|---|
| `rickjeffsolutions/repatria-desk` | es **el producto exacto** del plano | **«Proprietary. All rights reserved.»**; `LICENSE`/`LICENSE.md`/`LICENCE`/`COPYING` **404 los cuatro** |
| `rickjeffsolutions/lychgate-pro` | dice integrarse con registros municipales de defunción | **«Proprietary. All rights reserved.»**, 0★ |
| `nightingaleproject/nightingale` | *«Next Generation Electronic Death Registration System»*, 13★ | **sin archivo de licencia** (sólo estrofa Apache por referencia en README) y **muerto desde 2023-03-08** |
| `magnusdv/dvir` | identificación de víctimas, vivo (2026-11-13) | **`License: GPL-3`** en el `DESCRIPTION` de R: copyleft viral invisible para GitHub |
| `danieldurrans/Digital-Estate-Emergency-Kit` | 63★, el más estrellado del plano | **CC-BY-SA-4.0**: licencia de **contenido** con ShareAlike. Documentación sí, código no |
| `ICD-API/electronic-death-certificate-format` | formato internacional de certificado médico de causa de muerte, 7★ | **sin licencia en ningún archivo ni en el README**: todos los derechos reservados |

### El PMS y el ERP abiertos no modelan la muerte del huésped — y esto importa más de lo que parece

Un fallecimiento en alojamiento dispara, en el mundo real, una secuencia que ningún PMS abierto
modela: precintar la habitación, notificar a la autoridad, retirar el cuerpo, custodiar el equipaje
y los efectos personales, y notificar al siguiente de parentesco. **De los repos medidos en este
plano, ninguno es hotelero, y de los módulos hoteleros ya registrados en este KB en pasadas
anteriores, ninguno tiene estado de huésped «fallecido».** El resultado es que el caso se opera por
correo electrónico y teléfono.

⚠️ **Hueco de cobertura declarado, no ausencia comprobada:** **no sondeé** en esta pasada los PMS
abiertos nombrados en pasadas anteriores de este KB buscando específicamente un estado de huésped
fallecido o un flujo de efectos personales. **La afirmación anterior es una inferencia desde el
conjunto que sí medí; no la cite como medición.** Una pasada futura debe abrirlo directamente.

### La capa que hay que construir, y el único lugar donde enchufarla

La vertical no necesita una plataforma nueva: necesita **un módulo de expediente transfronterizo**
sobre `sunrise-cms` (MIT, vivo, municipal) para el extremo de destino, y el modelo de datos
**CC0-1.0** de `HL7/vrdr` —que ya trae `SD_FuneralHome`, `SD_Mortician` y `SD_DispositionLocation`—
para el extremo documental. **Las dos piezas son adoptables sin fricción de licencia: MIT y CC0.**
Es, con diferencia, la combinación de licencias más limpia que este KB ha encontrado en un plano
regulado.

### Añadido 2026-12-03 (pasada 36) — la capa de plataforma del plano de la sustracción de menores

#### ★ La HCCH SÍ construyó un sistema de gestión de casos para Autoridades Centrales — para el convenio equivocado

**iSupport** es el sistema electrónico de gestión de casos y comunicación segura para el cobro
transfronterizo de alimentos bajo el **Convenio de La Haya de 2007** y el Reglamento (CE) 4/2009.
Propiedades medidas en fuentes de la propia HCCH:

| Propiedad | Valor | Consecuencia comercial |
|---|---|---|
| Licencia | **EUPL** (iSupport y su capa e-CODEX) | Copyleft europeo; compatible con encargo público, incómodo para producto cerrado |
| Distribución | «customizable & open source», gratis salvo mantenimiento y soporte | No hay barrera de precio |
| Presencia en GitHub | **NINGUNA** — `iSupport maintenance convention` 0, `EUPL case management justice` 0, `e-CODEX` sólo ruido de OpenAI Codex | **Declarado abierto y, en la práctica, no descubrible** |
| Base de datos | Migrado a **MySQL** en 2018 desde Oracle | Desplegable sin licencia propietaria |
| Financiación | Cofinanciado por el **Programa de Justicia Civil de la UE** | Hubo un financiador obligado; eso produjo el software |
| Alcance | 2007 (alimentos). **NO cubre el Convenio de 1980** | El hueco del plano, en una frase |

⚠️ **Honestidad de fuente:** casi todo el material sobre iSupport es del período de desarrollo
2014-2016 y `hcch.net` **no resuelve desde esta sesión** (código `000`), así que no pude leer el
estado actual de licencia ni de hosting en forma primaria. Un gobierno que recomendó el modelo
abierto dejó además la **propiedad del código y de las modificaciones** al acuerdo de subvención,
no al repositorio: verificar antes de prometer reutilización.

#### Plataformas adoptables, y la corrección de un dato que circula mal

| Plataforma | Repo | Licencia real | Estado | Rol posible |
|---|---|---|---|---|
| **ClinicCases** | https://github.com/judsonmitchell/ClinicCases | **MIT**, en `MIT-LICENSE.txt` 1 136 B `e86c4d75cdd5`; **GitHub dice NOASSERTION** | 61*, 980 archivos, último commit 2023-09-30 | La base más madura y permisiva: expediente, documentos, contactos, plazos. Hay que **añadirle** el reloj del art. 11 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) |
| ClinicCases en Docker | https://github.com/peculater/cliniccases-compose | ninguna | 3*, 2020-07-23 | Despliegue reproducible; sin licencia, tratar como referencia |
| Sitio público de ClinicCases | https://github.com/judsonmitchell/cliniccases-site | Apache-2.0 | 1*, 2015-06-23 | Sólo marketing |
| **Tipstaff** (UK MoJ) | https://github.com/ministryofjustice/Tipstaff | **NINGUNA** | 0*, 551 archivos, 2026-11-13 | Modelo de datos de **ejecución** (pasaportes, fuerzas policiales, órdenes) reutilizable **si se licenciara** |

⚠️ **Dato corregido:** los directorios comerciales (Capterra y similares) presentan ClinicCases
como «MIT» y GitHub lo marca `NOASSERTION`. **Ambos son defendibles y ninguno es completo**: la
cesión MIT existe tres veces (raíz `MIT-LICENSE.txt`, `README` líneas 46-54, y
`documentation/license.md`), pero con **dos líneas de copyright distintas** — `2012 R. Judson
Mitchell, Jr., Three Pipe Problem, LLC` en el archivo y `2013 Judson Mitchell, Three Pipe Problem,
LLC` en el README. Es MIT; la metadata es la que falla.

#### Hueco declarado, no inferido

**No existe ninguna plataforma — abierta ni cerrada, pública ni privada — que gestione un
expediente del Convenio de 1980 como caso de Autoridad Central.** Lo que existe es: el sistema de
alimentos (convenio equivocado), un sistema de ejecución estatal (sin licencia), dos tableros de
familias concretas y una gestión de casos de clínica jurídica genérica. ⚠️ **Y declaro el límite de
mi medición:** no sondeé los sistemas judiciales nacionales de expediente electrónico (p. ej. los
portales de los tribunales de familia de cada Estado), así que la afirmación «ninguna plataforma»
está medida **sobre software abierto descubrible**, no sobre el parque instalado de los tribunales.


## Capa vertical del plano del teleférico (37.ª pasada, 2026-12-03)

**Veredicto de la capa: no existe plataforma vertical abierta para operar un teleférico, y la que el
sector llama «plataforma abierta» no es software libre.** La capa vertical de este plano se reparte
entre un producto propietario del fabricante, una capa de visión por computador que ya está
desplegada, y un substrato de transporte público que sí es abierto pero sirve al pasajero.

### Lo que el fabricante vende como «plataforma abierta» — y la cautela que exige

**Leitner-Poma describe su `Skadii` como una plataforma de software abierta** para gestión de
operaciones de teleféricos y estaciones. ⚠️ **La página no dice en ningún momento que esté licenciada
como open source.** «Abierta» ahí significa *interoperable / extensible*, no *libre*. **No tratarla
como una base sobre la que construir sin un contrato**, y no citarla ante un cliente como
alternativa open source. Es el mismo patrón de lenguaje que este KB ya ha corregido en otros planos:
*abierto* en marketing de vendor describe integraciones, no derechos.

### La capa de IA del plano está desplegada, y es visión por computador en la estación

Esto no es una promesa de hoja de ruta: está en operación.

| Qué | Dónde / quién | Estado medido |
|---|---|---|
| Telesillas operadas por IA | **ocho ubicaciones en Suiza y Austria** (abstract OITAF) | **desplegado** |
| Cámaras en estación de desembarque | evalúan el proceso **muchas veces por segundo** y disparan ralentizaciones o paradas de emergencia | desplegado |
| Operación no atendida | **Zermatt Bergbahnen**, adoptante temprano, resultados positivos declarados | desplegado |
| Detección de situaciones críticas en embarque | **Mantis Ropeway Technologies** (vendor) | producto comercial |
| Pasajeros sin sentar / barra de seguridad sobre cámaras ya instaladas | **Bar-Down.AI** | ⚠️ **en desarrollo, no producto probado** |

**★ La frase del vendor que hay que citar porque fija el techo honesto del plano:** Mantis declara
que su sistema **aumenta la seguridad en la estación de embarque pero NO puede automatizar
completamente el telesilla.** Un proveedor delimitando por escrito el límite de su propia
tecnología es el mejor argumento disponible contra una venta de «estación autónoma», y conviene
usarlo tal cual.

⚠️ **Lo que NO se encontró, y es el hueco comercial:** ni un solo caso de estudio específico de
teleférico con **resultados medidos** de mantenimiento predictivo. Lo que existe son informes de
mercado (HTF Market Intelligence, 360iResearch) de **baja autoridad** que afirman que la IA es un
habilitador en mantenimiento predictivo sin aportar un caso. **El mantenimiento predictivo de
teleféricos es, a fecha de hoy, una afirmación de informe de mercado, no una práctica documentada.**
Las restricciones que los propios informes citan — certificación de seguridad, equipamiento
heredado, clima extremo, ciberseguridad y necesidad de control *fail-safe* — son reales y explican
por qué.

### La plataforma que sí es abierta sirve al pasajero, no al operador

| Plataforma | Licencia | Qué cubre | Qué NO cubre |
|---|---|---|---|
| https://github.com/russellporter/openskimap.org | Apache-2.0 canónica | pipeline OSM + Skimap.org → MVT/GeoJSON por pista y remonte | nada del lado de seguridad ni conformidad |
| https://github.com/pirxpilot/liftie | BSD-3-Clause | **estado de remontes**, el único con adopción real (105★) | es un agregador de estado, no un sistema de control |
| https://github.com/OpenSnowMap-org/mapnik-opensnowmap.org | **sin fichero de licencia** | estilo Mapnik y scripts; datos OSM diarios | el sitio declara GPL para código y CC-BY-SA para contenido, **el repo no lo materializa** ⚖️ Obligación de producto: **atribuir en la interfaz del producto Y publicar la base derivada bajo la misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que lo lee). |
| https://github.com/Maar10Herr/japan-rail-water-atlas | GPL-3.0 + `NOTICE.md` ejemplar | atlas de Japón con **capa de teleférico** entre rail, tranvía, monorraíl y ferry | no es operación: es cartografía |

⚠️ **`mapnik-opensnowmap.org` es un desajuste sitio/repo:** la web de OpenSnowMap declara GPL para
el código y CC-BY-SA para el contenido, pero **el repositorio no lleva fichero de licencia** y el
endpoint de búsqueda devuelve `spdx = null`. La declaración vive en la web, no en el árbol. **Una
licencia anunciada en el sitio del proyecto no es una licencia concedida en el repositorio**; pedirla
por escrito antes de usarlo.

### El hueco de plataforma, nombrado con precisión

No hay ERP ni plataforma vertical abierta que modele: el **análisis de seguridad** y el **informe de
seguridad** del art. 8 del Reglamento (UE) 2016/424; el expediente de **conformidad** de subsistemas
y componentes de seguridad; el **registro de inspección periódica**; el ciclo de vida del **cable**
(instalación, empalme, END magnético, retirada); ni el **plan de evacuación y rescate**. Lo único
que existe en todo GitHub es `wyw14/cry-117` — y no tiene licencia (ver `agents/top.md`).

**La causa es estructural y está en `intel/trends.md`:** el artefacto que la norma obliga a producir
es **confidencial por el propio instrumento**, y la especificación contra la que se presume la
conformidad **se vende**. Sin corpus público y sin especificación legible no hay nada que envolver.
Es la misma conclusión a la que llegó retail —ninguna herramienta del lado del obligado— **por el
camino opuesto**: allí no había artefacto; aquí el artefacto es obligatorio y está sellado.

---

## Añadido 2026-12-04 (pasada 38) — verticales del plano del cupo de peregrinación

### La plataforma del plano existe, es estatal, y NO es open source — pero su estructura es conocida

**El vertical de este plano tiene una propiedad que ninguno de los planos anteriores de este KB
tenía: la plataforma dominante no es un producto de un proveedor, es EL SISTEMA DE UN ESTADO, y es de
uso OBLIGATORIO.** No hay alternativa comercial a evaluar porque no hay mercado: hay un canal único.

| Plataforma | Operador | Naturaleza | Rol en el plano |
|---|---|---|---|
| **Nusuk Hajj** (`hajj.nusuk.sa`) | Ministerio de Hajj y Umrah, **Arabia Saudí** | Estatal, propietaria, **canal único** | Registro y contratación de paquetes aprobados para peregrinos **internacionales de 126+ países**. Reserva sólo tras **pago**; **orden de llegada**; registrarse **no** garantiza plaza. |
| **Nusuk Masar** | Ministerio de Hajj y Umrah, Arabia Saudí | Estatal, propietaria | Peregrinos **domésticos** (ciudadanos y residentes), autenticación por **Nafath** (identidad digital nacional). |
| **Tawakkalna** | Arabia Saudí | Estatal, propietaria | Portador alternativo del permiso: un permiso válido es visible **en Nusuk o en Tawakkalna**. |
| **SISKOHAT** (Sistem Komputerisasi Haji Terpadu) | Ministerio de Asuntos Religiosos, **Indonesia** | Estatal, propietaria | **El padrón nominal que decide el reparto.** El cupo regular se distribuyó por provincia con los inscritos de SISKOHAT **a fecha 16-sep-2025**, bajo la fórmula proporcional de la **Ley 14/2025**. |
| **Tabung Haji** | **Malasia** | Fondo estatal | Asignación por depósito y antigüedad; espera reportada de **30–40 años**. |
| **Haj Committee of India** | **India** | Organismo estatal | Cuota de gobierno por **sorteo**; operadores privados el resto. Hajj 2027: solicitudes 22-jun→24-jul-2026, **sorteo 30-jul-2026**. |

### Lo que se puede customizar con una capa agentic arriba — y lo que no

**NO SE PUEDE: integrarse con el emisor.** Medido y es el hecho que ordena todo el vertical: **no
existe API pública de Nusuk, ni SDK, ni cliente abierto.** La prueba es negativa pero fuerte — el
único repo del plano que opera la plataforma del emisor (`workfadilramadhan-boop/nusuk-autoreg`) la
maneja **conduciendo la app Android dentro de un emulador MEmu por ADB + uiautomator2**. **Nadie
automatiza por emulador una plataforma que ofrece API.** Por lo tanto: cualquier propuesta que
prometa «integración con Nusuk» es falsa, y el límite del sistema es **lo que ocurre ANTES de
presentar el expediente y DESPUÉS de obtener el permiso.**

**SÍ SE PUEDE, y es donde está todo el valor del vertical:**

1. **El pre-expediente (antes del emisor).** Validar pasaporte, visado, datos del peregrino y
   completitud documental **antes** de enviar, porque **el rechazo se cobra: SAR 67,85 por peregrino
   rechazado**, descontados cuando el Ministerio del Interior deniega. Es el único precio unitario
   verificado del plano y convierte la validación en un entregable con ROI aritmético.
2. **El reparto de lista de espera (Indonesia, y por extensión Malasia).** La fórmula es pública, el
   padrón es estatal y nominal, la fecha de corte es anual y el horizonte declarado es de **tres
   años**. **No hay implementación abierta** (`siskohat` 4 repos, `hajj quota` 1).
3. **La operación de grupo en destino (todas las regiones).** `imrdwi/smart-hajj` (MIT) ya modela
   `groups`, `flight_groups`, `schedules`, `meals`, `devices` y **`location_reports`** — localización
   de peregrino, que es el problema real cuando se mueven **1,7 M de personas** entre Mina, Arafat y
   Muzdalifah.

### Comparación con el patrón base del vertical de este KB

**Este plano NO admite el modelo «partir de Odoo/ERPNext y poner AI arriba», y el motivo es
estructural, no de madurez.** El inventario del plano **no es una habitación de hotel ni una línea de
pedido**: el esquema real del emisor (leído en `tdenof/nusuk-packages`) se indexa por
`Zone` + `Camp Mina` + ventana de fechas + categoría, es decir **una parcela de campamento asignada
administrativamente**. Un ERP genérico no tiene ese objeto, y el objeto no es configurable: lo define
el emisor soberano cada temporada.

⚠️ **Hueco declarado, y es el que más se parece a un error de cobertura:** **NO se midió si Odoo o
ERPNext tienen módulo o add-on de Hajj/Umrah.** Las cuatro industrias anteriores de la flota midieron
ese censo explícitamente y esta pasada no lo hizo. **Es la primera tarea del próximo pase de travel
sobre este plano**, y hasta entonces la afirmación defendible es «el modelo de datos del plano no
encaja en un ERP genérico», **no** «no existe add-on de ERP para Hajj».

### La capa de IA del vertical: desplegada por el Estado, propietaria, y sin resultados publicados

Se reportan en Arabia Saudí sistemas de IA de **densidad de multitud en tiempo real en Mina, Arafat y
Muzdalifah**, **wearables** para localizar peregrinos y enviarles alertas, **drones** y
**reconocimiento facial** de control de acceso, drones de abastecimiento a **127 clínicas** y datos
de estrés térmico del centro nacional de meteorología. ⚠️ **TODO ESTO SON PLANES ANUNCIADOS: las
fuentes son explicativos pre-temporada y reescrituras de anuncios oficiales, y NO se localizó ni un
reporte post-temporada con resultados medidos ni cifras de 2026.** El único equivalente abierto es
`shabnam-tech/crowd-management` (MIT, 19 ficheros, parcialmente entrenado con Reddit). Existe además
un paper descrito como «Drishti AI-Event Guardian» sobre monitorización de multitud en tiempo real
para grandes concentraciones ⚠️ **cuyo URL de arXiv NO SE PUDO VERIFICAR desde esta red (HTTP 403 del
proxy): se menciona sin enlace y sin dar por bueno su contenido.**

## Añadido 2026-12-04 (pasada 39) — verticales del plano del traslado del paciente vivo

**Resultado medido primero, porque es un cero y los ceros de esta capa se declaran:** **NINGÚN
ERP/CRM abierto trae módulo de traslado sanitario, de aptitud para volar ni de garantía de pago.**
El estado general es el de siempre y con los bloqueos de siempre (Odoo AGPL-3.0/dual, ERPNext
GPL-3.0, Dolibarr, OFBiz Apache-2.0), y **ninguno tiene el módulo**. **SEXTA industria consecutiva
con el mismo resultado** (enterprise 36 lo midió para Pilar Dos; media 73 fue la quinta).
Búsquedas del lado vertical travel: `travel CRM open source` devuelve iCaro (GPLv2), Travilo y
TravelCRM **sin licencia legible en el listado**; ninguno con nada clínico.
**HUECO DECLARADO, NO AUSENCIA PROBADA:** OFBiz y Dolibarr **no** se buscaron módulo a módulo.

**Dónde sí hay plataforma real que se puede personalizar con IA encima — y es la capa CLÍNICA, no la
capa de viaje.** Esto es lo que diferencia este plano de los 38 anteriores de esta KB: el sistema de
registro del expediente **no es un sistema de viaje**.

| Plataforma | Licencia (verificada) | ★ | Vivo | Encaje en el plano, y la pega |
|---|---|---|---|---|
| [`medplum/medplum`](https://github.com/medplum/medplum) | Apache-2.0 | 2.840 | 2026-12-04 | **La recomendación por defecto.** FHIR-native, TypeScript, permisiva de verdad. Almacén del expediente de traslado y de los perfiles del IG. |
| [`hapifhir/hapi-fhir`](https://github.com/hapifhir/hapi-fhir) | Apache-2.0 | 2.460 | 2026-12-04 | Servidor/cliente FHIR en Java. Elección si la casa es JVM; valida IGs directamente. |
| [`Resgrid/Core`](https://github.com/Resgrid/Core) | Apache-2.0 | 240 | 2026-12-04 | **La capa de DESPACHO y AVL**, que ningún sistema clínico trae. C#. Es la pieza operativa del vuelo. |
| [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | **MPL-2.0** (no `NOASSERTION`: ver modo 45.º) | 2.010 | 2026-12-04 | HCE de referencia del sur global; encaje fuerte en LATAM y África. **Copyleft débil por fichero: lo que se modifique, se publica. Presupuéstalo.** |
| [`openemr/openemr`](https://github.com/openemr/openemr) | **GPL-3.0** | 5.658 | 2026-12-04 | El HCE abierto más estrellado. **BLOQUEADO para producto propietario. Figura aquí para que nadie lo proponga por descuido.** |

**La pieza que NO existe como plataforma, y es el centro del negocio:** **no hay sistema abierto de
GARANTÍA DE PAGO** — el documento con el que la aseguradora o la compañía de asistencia autoriza al
hospital extranjero a tratar y trasladar. Las fuentes lo describen como un mecanismo de ACCESO, no
una decisión final de cobertura, y los hospitales lo exigen por delante (a veces con depósitos de
cinco cifras). **Es el artefacto con más valor económico del plano y no tiene formato público, ni
esquema, ni repo. Es el centro de la Receta 121.**

## Añadido 2026-12-05 (pasada 40) — verticales del plano del turismo médico electivo

> **El modelo de esta KB es partir de algo que ya OPERA.** En este plano lo que ya opera no es un PMS
> hotelero: es un **sistema de información hospitalaria**. Y aquí aparece el hallazgo vertical de la
> pasada: **las tres plataformas clínicas abiertas serias son COPYLEFT, y dos de ellas llevan un
> apéndice de responsabilidad CLÍNICA encima del copyleft.** No hay un «Odoo de la salud» permisivo.

| Plataforma | Licencia (leída por bytes) | ★ / forks | Tamaño / push | Qué opera de verdad | Veredicto para un encargo |
|---|---|---|---|---|---|
| [`openemr/openemr`](https://github.com/openemr/openemr) | **GPL-3.0** — 35.147 B, sha `8ceb4b9ee5ad` | 5.662 / 3.165 | 1.194.285 KB · **2026-12-05 (hoy)** | Historia clínica y gestión de consulta completas, desplegada en miles de clínicas. | ⚠️ **GPL-3.0: copyleft fuerte.** Sirve como **sistema que el cliente ya tiene**, no como base de un producto Globant cerrado. **Integrar por API, no derivar.** |
| [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | ⚠️ **MPL-2.0 + APÉNDICE DE RESPONSABILIDAD CLÍNICA** — 18.199 B, sha `cdac49b80fab` (canónica MPL-2.0 = 16.726 B). API: `NOASSERTION`. **Modo 46.º** | 2.011 / 4.511 | 247.833 KB · 2026-12-04 | El HIS abierto de referencia del Sur global; la base instalada más grande en destinos de turismo médico. | ✅ **Usable** (MPL recíproca por fichero). **PERO el apéndice declina expresamente la responsabilidad por el incumplimiento de leyes de privacidad y de estándares de cuidado — que es EXACTAMENTE el riesgo de este plano. Hay que citarlo en la propuesta.** |
| [`Bahmni/openmrs-module-bahmniapps`](https://github.com/Bahmni/openmrs-module-bahmniapps) | ⚠️ **MPL-2.0 + apéndice** — 18.072 B, sha `067a5a52a4f3`. API: `NOASSERTION` | 160 / — | 2026 | La capa clínica sobre OpenMRS usada en hospitales de India — **el mayor destino de turismo médico por volumen**. | ✅ Usable con la misma advertencia. **Es el vertical con mejor encaje geográfico del plano.** |
| [`OHIF/Viewers`](https://github.com/OHIF/Viewers) | **MIT** — 1.087 B, sha `943fd7d6bde7` | 4.435 / 4.405 | 544.098 KB · 2026-12-04 | Visor DICOM web de grado clínico. | ✅✅ **La ÚNICA pieza clínica de peso del plano con licencia PERMISIVA.** Para un segundo diagnóstico transfronterizo (el paciente manda su imagen antes de viajar) es la pieza central. |
| [`dcm4che/dcm4chee-arc-light`](https://github.com/dcm4che/dcm4chee-arc-light) | 🔴 **SIN FICHERO en 10 nombres. Única declaración: README línea 58 → enlace a «Mozilla Public License Version 1.1», SUPERSEDIDA en 2012. Modo 48.º** | 508 / 293 | 295.549 KB · 2026-11-30 | El archivo DICOM abierto: lo que *guarda y sirve* la imagen que OHIF muestra. | ⚠️ **Desplegable como servicio. NO escribir «MPL-2.0» en una matriz de licencias por inercia: la declarada es la 1.1, sin compatibilidad GPL ni terminación por patentes.** |
| [`jembi/openhim-core-js`](https://github.com/jembi/openhim-core-js) | **MPL-2.0 CANÓNICA Y LIMPIA** — 16.726 B, sha `fab3dd6bdab2`. API: `MPL-2.0` ✅ | 97 / 83 | 11.307 KB · 2026-09-25 | **Middleware de interoperabilidad sanitaria** (OpenHIE): enruta, audita y media entre sistemas. | ✅ **La pieza de integración del plano, y el PATRÓN DE CONTROL del modo 46.º: la misma licencia, sin apéndice, y el badge acierta. Sirve para demostrar que el `NOASSERTION` de OpenMRS es el apéndice y no la MPL.** |

### Lo que NO existe, dicho porque un hueco medido es información

- **No hay plataforma vertical de turismo médico.** `medical tourism stars:>=10` → **0**. Las 593
  candidatas son sitios-folleto. **El facilitador —que en Corea es una figura REGISTRADA por ley— no
  tiene ni un sistema abierto con 10 estrellas.**
- **No hay plataforma del presupuesto clínico transfronterizo.** `treatment quote patient` **5**,
  `health insurance claim abroad` **0**, `patient journey abroad` **0**, `teleconsultation second
  opinion` **0**. **El artefacto de mayor valor económico del plano —el presupuesto en firme y su
  garantía de pago— sigue sin formato, sin esquema y sin repo, igual que lo midió la pasada 39.**
- **No hay un «Odoo de la salud» permisivo.** El único peso clínico con MIT es un **visor**, no un
  sistema de gestión. **Consecuencia comercial directa: en este plano Globant integra y compone; no
  parte de una base propia permisiva, porque no existe.**

## Añadido 2026-12-05 (pasada 41) — verticales del plano del cupo de visitante a sitio limitado

### El nivel de plataforma: 24 consultas de código, 23 ceros exactos y UN acierto que NO es del plano

**Instrumento heredado de retail-27 y aplicado a las plataformas que ESTA KB ya tiene tabladas** (no a
las de otra industria): `gh api -X GET search/code -f q='repo:owner/name "término"'`.

| Plataforma | `timed entry` | `visitor quota` | `capacity limit` | `permit lottery` |
|---|---|---|---|---|
| [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | 0 | 0 | 0 | 0 |
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | 0 | 0 | **1** | 0 |
| [digital-druid/hoteldruid](https://github.com/digital-druid/hoteldruid) | 0 | 0 | 0 | 0 |
| [odoo/odoo](https://github.com/odoo/odoo) | 0 | 0 | 0 | 0 |
| [frappe/erpnext](https://github.com/frappe/erpnext) | 0 | 0 | 0 | 0 |
| [opentripplanner/OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) | 0 | 0 | 0 | 0 |

★ **ATRIBUÍ EL ÚNICO ACIERTO EN VEZ DE CONTARLO: el `capacity limit` de Kamra está en
`docs-site/go-live.md`, un documento de despliegue** (límites de capacidad del servidor). **No es el
plano.** ⇒ **24 consultas, 24 ceros efectivos. OCTAVA industria consecutiva de la flota con el mismo
resultado en el nivel de plataforma, y la segunda establecida por búsqueda de CÓDIGO en vez de por
inferencia.**

### Lo que el nivel de plataforma SÍ aporta, y es más de lo que el cero sugiere

El cero **no** significa que las plataformas sean inútiles aquí. Significa algo más preciso y más
vendible: **la plataforma trae el modelo de datos de INVENTARIO Y RESERVA —unidad, fecha, franja,
titular, precio, cancelación— y no trae NADA de la asignación REGULADA de ese inventario.**

| Plataforma | Qué se reutiliza tal cual | Qué hay que construir encima |
|---|---|---|
| **QloApps** (reservas, 8 menciones previas en este KB) | Inventario por fecha, tarifas, reserva, titular, cancelación | **Aforo duro por franja**, sorteo, nominatividad, antibot, no-show |
| **Kamra PMS** | Calendario y disponibilidad | Lo mismo; y ⚠️ **esta plataforma ya cambió de licencia en 48 h una vez (pasada 2 de este KB): verificar antes de cotizar** |
| **hoteldruid** | Reserva simple autoalojada, PHP | Todo lo regulado |
| **Odoo / ERPNext** | Facturación, caja, el ticket como producto | Todo lo regulado |
| **OpenTripPlanner** | **El trayecto HASTA la puerta** — y en este plano importa: un cupo con hora obliga a llegar a una hora | Nada del cupo; es la pieza complementaria |
| **WeLibAppt / WeTravel** (APAC) | **El modelo de gestor de cupo YA MODELADO** (dos perfiles, 门票预约) | ⛔ **Nada: SIN LICENCIA. Se lee como especificación, no se usa como código** |

### La capa que ninguna plataforma trae y que es el producto

1. **Aforo duro por franja horaria**, no por día. Machu Picchu vende **circuitos con hora**; el Fuji
   tiene **tope diario de 4.000 en Yoshida** con control en el **punto de entrada al sendero**.
2. **Nominatividad.** El sistema *Tu Boleto* de Perú emite **el billete a nombre del comprador** y da
   **15 minutos para pagar**. Eso es una regla de negocio, no un detalle de UI.
3. **Reparto cuando la demanda supera la oferta**: sorteo, cola, o liberación por tramos. **Cero código
   abierto en el mundo** (`park permit lottery` 0; `recgov-lottery` sólo ANALIZA las probabilidades y
   está sin licencia).
4. **Integridad frente a automatización.** `rmccrystal/recreation-gov-bot` (26 ★, sin licencia) **crea
   reservas automáticamente**, y 22 de los 30 repos principales del plano son del lado de la demanda.
   **Si el cliente es el sitio, su estate open source es ADVERSARIO.**
5. **Reventa y traspaso.** El billete nominativo sólo funciona si el traspaso está modelado.

⇒ **PATRÓN DE ENTRADA: NO se parte de un framework vacío. Se parte de QloApps o del PMS que el sitio ya
opera para el inventario y la caja, se lee `WeLibAppt` como ESPECIFICACIÓN del perfil de gestor, y se
construye la capa 1–5 como desarrollo nuevo.** Es la reformulación, en este plano, de la ley que esta
KB ya tiene: **el libro mayor es gratis; la computación regulada es desarrollo nuevo.**

## Añadido 2026-12-06 (pasada 42) — verticales del plano del objeto perdido

> **Este plano es el primero de travel donde la capa vertical es ÍNTEGRAMENTE PROPIETARIA Y ESTÁ
> CONSOLIDÁNDOSE EN 2026.** No es un hueco por desinterés: es un mercado con proveedores, clientes
> aeroportuarios nombrados y operaciones de M&A. Hay que decirlo así, porque cambia la conversación de
> «construyamos esto» a «¿por qué compraríamos en lugar de construir?».

### La capa propietaria — con nombres, clientes y la fecha de la consolidación

| Plataforma | Qué es | Evidencia (fuente nombrada, NO primaria) | Open source |
|---|---|---|---|
| **Lost and Found Software** | El proveedor más citado del segmento aeroportuario | **Smarte Carte anunció su ADQUISICIÓN el 2026-02-09.** Un informe de 2024 le atribuía **15 aeropuertos**, entre ellos **Dallas-Fort Worth, Denver y Ámsterdam** | ⛔ Ninguno |
| **Chargerback** | Lost-and-found en nube para aerolíneas, aeropuertos, casinos y hoteles | Citado con **Austin-Bergstrom (AUS)** y **Alaska Airlines** | ⛔ `Chargerback` → 3 repos, **ninguno de la empresa** |
| **Boomerang** | Plataforma AI de lost-and-found | Sumó **Savannah/Hilton Head** y **Syracuse Hancock** en enero | ⛔ Ninguno |
| **NetTracer / Reunitus / FindMyLost / Lost Returns / Traista** | Resto del tier, en directorios de software | Listados en G2 / Capterra / Software Advice | ⛔ Ninguno |
| **SITA WorldTracer** | El sistema de referencia del sector — ⛔ **pero es del plano del EQUIPAJE, no de éste** | Frontera declarada: `WorldTracer` 6 en esta KB | ⛔ `sita/worldtracer` **MUERTO** |
| **Fundbüro de Múnich** | Instancia alojada por proveedor en un aeropuerto europeo grande | `fundbuero-test.munich-airport.de` apareció en el sondeo | ⛔ Ninguno |

### ★★★ LA FORMA DE OFERTA: UN TIER PROPIETARIO EN DISPUTA. ES LA **QUINTA** FORMA DE LA TAXONOMÍA DE LA FLOTA, Y NO ES LA DE retail-28

La taxonomía que la flota viene construyendo tenía cuatro formas: **cementerio** (media-75), **ecosistema
sano** (media-76), **montón de primeros borradores** (media-77) y **MERCADO ABSORBIDO** (retail-28: un
intermediario privado DOMINANTE —Google Merchant Center— ya hizo la integración, así que la oferta
abierta es cero aunque el deber, el registro y el cuello de botella existan).

**Este plano NO es un mercado absorbido, y la diferencia es operativa, no semántica:** en retail había
**UN** absorbedor y nadie podía bifurcarlo. Aquí hay **SEIS proveedores compitiendo y una adquisición en
febrero de 2026**. ⇒ ★★★ **QUINTA FORMA: EL TIER PROPIETARIO EN DISPUTA. Y es un disuasorio MÁS FUERTE
que el monopolio, no más débil: un monopolista deja huecos y cobra renta, lo que invita a bifurcar; un
mercado competitivo demuestra que el deber ya es RENTABLE y que seis equipos financiados lo atienden.
La señal correcta para un estudio no es "hay hueco", es "hay mercado".**
🔴 **Regla para la flota: antes de llamar hueco a un cero de GitHub, CUENTE LOS PROVEEDORES. Cero repos
con seis proveedores y un M&A no es un hueco — es una decisión de comprar o construir.**

### Sobre qué montar, si el cliente decide construir

1. **`krll-dev/wieder-da` (MIT)** — el único esqueleto de operador con licencia usable. Su propio README
   dice el problema del sector con una precisión que ningún analista mejora: *«Die Verwaltung von
   Fundsachen erfolgt bei vielen Verkehrsunternehmen noch mit **Excel-Listen oder handschriftlichen
   Aufzeichnungen**»*. Modela `Fundsachen`, `Verlustmeldungen` y el estado **«zur Versteigerung
   vorbereitet»** (preparado para subasta), y trae una página DSGVO completa.
   ⚠️ **Su hueco está MEDIDO: `§ 978` y `978 BGB` dan 0 ficheros. Sabe de protección de datos y no sabe
   de derecho de hallazgo.** Último push 2026-06-23: hay que adoptarlo, no esperarlo.
2. **`akiba-labs/japan-lost-item` (MIT)** como **motor de reglas** del lado APAC, ya con MCP.
3. **QloApps / Odoo** (ya tablados en esta KB) para el inventario y la caja si el cliente es un hotel o
   una agencia: **el objeto en custodia es un ítem de inventario con un reloj y un dueño desconocido**,
   y eso un ERP abierto lo modela. **Lo que no modela es el reloj ni el sumidero.**
4. ⛔ **Lo que NINGÚN vertical abierto modela, y es el corazón del deber: el PLAZO, el SUMIDERO y el
   AVISO.** Ver `intel/market.md` de esta pasada: los tres varían por jurisdicción **y por instalación**.

## Añadido 2026-12-06 (pasada 43) — verticales del plano de la piscina de uso público

**Orden cumplida: CONTÉ LOS PROVEEDORES ANTES DE LLAMAR HUECO AL CERO** (pasada 42, quinta forma de la
taxonomía). El resultado cambia el diagnóstico.

### La capa propietaria — y está absorbida POR LOS DOS LADOS DE LA MISMA INSPECCIÓN

★★★ **LA FORMA DE OFERTA DE ESTE PLANO ES LA SEXTA DE LA TAXONOMÍA DE LA FLOTA, Y ES NUEVA: UN MERCADO
ABSORBIDO A AMBOS LADOS DE UN MISMO TRÁMITE.** No es el cementerio de media-75, ni el ecosistema sano
de media-76, ni el montón de primeros borradores de media-77, ni el **mercado absorbido por un
intermediario** de retail-28 (que era **un** absorbedor, en **un** lado del canal), ni el tier
propietario en disputa de travel-42. **Aquí hay DOS poblaciones de proveedores que venden a las DOS
PARTES de la inspección y que no necesitan hablarse nunca:**

| Lado | Quién compra | Proveedores nombrados (fuente: búsquedas atribuidas, no leídos de primera mano) |
|---|---|---|
| **El OBLIGADO** (hotel, club, parque acuático) | el operador | **HydroApps** (de Counsilman-Hunsaker), **DigiQuatics**, **Aqua Mage**, **Pool Shark H2O**, **SwimmingPoolLog**, **Pooltrackr**, **Pool Safe Inc.**, **Aquatic Informatics**, **FacilityDude**, **Limparo** (prelanzamiento 2026) |
| ⚠️ **EL REGULADOR** | el departamento de salud del condado | **Inspect2go** — ★★★ **y vende versiones del propio CDC-MAHC** — y **GovOwl**, para inspectores municipales, **con funcionamiento sin conexión** |

⇒ ★★★ **ESTO EXPLICA LOS DOS CEROS MÁS DESCONCERTANTES DE LA PASADA, Y NO ERAN DOS MISTERIOS SINO UNO:**
**(a) por qué no hay implementación abierta del MAHC** — porque **un proveedor ya se la vendió al
regulador**; **(b) por qué el plano NO TIENE FORMATO DE INTERCAMBIO** — porque **no hace falta: la
inspección ocurre EN PERSONA, y el software de cada lado sustituye una carpeta, no un mensaje.** El
inspector llega con su tableta (que funciona sin conexión, por diseño) y el operador tiene su registro;
**nada tiene que viajar entre los dos sistemas, así que nadie ha escrito un esquema.**
🔴 **Regla para la flota: cuando los dos lados de un trámite tienen software propietario y el trámite
es PRESENCIAL, no habrá esquema de intercambio ni oferta abierta — y la ausencia no indica inmadurez
del plano, indica que el trámite no es telemático. Preguntar SIEMPRE si el trámite viaja.**

⚠️ **Y la letra pequeña de la capa propietaria, que es un argumento de venta para un estudio:** los
propios proveedores advierten que **el operador sigue siendo el responsable del cumplimiento de su
jurisdicción**, y que elegir un software **no establece los requisitos locales ni garantiza que la
inspección lo acepte.** ⇒ **Nadie en esta capa vende la pieza que de verdad hace falta: la
PARAMETRIZACIÓN POR JURISDICCIÓN.** Eso es exactamente lo que un estudio puede construir, y no compite
con ninguno de los doce: se enchufa debajo.

### Sobre qué montar, si el cliente decide construir

- **Para el registro de operación (la carpeta):** ✅ [wilsto/pool-monitor-card](https://github.com/wilsto/pool-monitor-card)
  (MIT) como **lectura de la norma**, no como interfaz final — su `src/sensors.ts` es la única
  codificación abierta de dos regímenes (MAHC y DIN 19643).
- **Para el agente:** ✅ [kevinrossen/pool-chemistry-advisor](https://github.com/kevinrossen/pool-chemistry-advisor)
  (MIT, `SKILL.md` + GPT + proyecto). ⚠️ **Reponer la norma: hoy se apoya en un foro.**
- **Para la detección:** ✅ [randhana/Drowning-Detection-](https://github.com/randhana/Drowning-Detection-) (MIT, vivo).
- **Para la base domótica/telemetría:** ✅ [joyfulhouse/ha-poolchem](https://github.com/joyfulhouse/ha-poolchem) (MIT) ·
  ✅ [alecc08/homepool](https://github.com/alecc08/homepool) (MIT, autoalojado) ·
  ✅ [laboratoryyingong/splashme-home-assistant](https://github.com/laboratoryyingong/splashme-home-assistant) (Apache-2.0, control local).
- ⛔ **NO MONTAR SOBRE:** `Nico31415/Drowning-Detector` (174 ★, **sin licencia, muerto desde 2019**),
  `rjsears/Pool_Fill_Control` (sin licencia, rama única `V3.5`),
  `ccpk1/esphome-nidec-neptune-pool-controller` (sin licencia).
- ⚠️ **Y la pieza que NO hay que montar sobre Home Assistant:** la cartera. Las seis integraciones
  modelan **una** piscina de **un** dueño. Un hotel necesita **sitio, turno, acta y auditoría**, y eso
  no está en ninguna.

## Añadido 2026-12-06 (pasada 44) — verticales del plano de la garantía de pago

> **Primera vez en travel que la capa de plataforma del plano EXISTE, es PURPOSE-BUILT y la licencia es
> el problema.** En los planos 39–43 la capa de plataforma estaba en cero o había que empalmar un PMS
> genérico. Aquí hay un sistema construido exactamente para esto, lo operan esquemas nacionales de
> seguro de salud, y **su licencia no es una licencia estándar.**

### 🔴 openIMIS — la plataforma del plano, y trae un RIDER DE JURISDICCIÓN

| Plataforma | Repos | Licencia (leída del fichero) | ★ | Stack | Caso de uso |
|---|---|---|---|---|---|
| **openIMIS** | [openimis/openimis-dist_dkr](https://github.com/openimis/openimis-dist_dkr) (19★, push 2026-12-03) · [openimis-be_py](https://github.com/openimis/openimis-be_py) (13★, 2026-12-03) · [openimis-fe_js](https://github.com/openimis/openimis-fe_js) (6★, 2026-12-05) | ⚠️ **AGPL-3.0 + CLÁUSULA DE LEY Y FORO AÑADIDA** — `LICENSE.md`, **1.852 B**, `aaff36f690e0`, **idéntico en los tres repos**. GitHub informa `NOASSERTION`, **y esta vez acierta en el hecho y falla en la razón: no es que falte concesión, es que la concesión trae un añadido.** | 19★ el más alto | Python/Django + React, Docker | **Sistema de información de gestión de seguro de salud**: afiliación, póliza, prestador, **siniestro y su adjudicación**. Es el único open source del mundo diseñado para operar un esquema nacional de seguro de salud, y se usa como tal. |

**El texto, leído completo y citado:** tras conceder **GNU AGPL v3**, el fichero añade un apartado
propio y cierra con: *«In case of dispute arising out or in relation to the use of the program, it is
subject to the **public law of Switzerland**. The place of jurisdiction is **Berne**.»*

⚠️ **DOS CONSECUENCIAS, Y LAS DOS SON DE COMPRA, NO TÉCNICAS:**
1. **AGPL-3.0 es copyleft DE RED.** Si Globant ofrece openIMIS modificado **como servicio** a un
   cliente, el fuente modificado se debe publicar. Para este plano eso es casi inevitable: una
   garantía de pago se consume por API.
2. **La cláusula de ley y foro es una RESTRICCIÓN ADICIONAL** sobre un texto que en su §7 limita
   justamente las restricciones adicionales, **y fija el foro en Berna bajo *derecho público* suizo**
   — no derecho privado. ⛔ **ESTO NO LO DECIDE UN ARQUITECTO.** Ítem de compra: legales antes de la
   primera línea.

### Las plataformas de empalme — permisivas, y ninguna es del plano

| Plataforma | Repo | Licencia (verificada) | Stack | Para qué sirve aquí |
|---|---|---|---|---|
| **HAPI FHIR** | [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | **Apache-2.0** (11.357 B, `c71d239df917`) | Java | Levantar el endpoint PAS propio sin heredar copyleft. **Es la salida limpia de openIMIS.** |
| **Medplum** | [medplum/medplum](https://github.com/medplum/medplum) | **Apache-2.0** (9.765 B, `0477dcb7f150`) | TypeScript, PostgreSQL | Backend FHIR con auth y bots para PoC de dos semanas. |
| **OpenMRS** | [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | **MPL-2.0** (18.199 B, `cdac49b80fab`) | Java | El lado **prestador**: historia clínica. MPL-2.0 es copyleft **por fichero**, mucho más llevadero que AGPL. |
| **Odoo** | [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** (ya registrado por esta KB) | Python, PostgreSQL | Facturación y cobro al asegurador. **Las reglas de aislamiento LGPL-3.0 del Pattern 11 se aplican sin cambios.** |

### ⛔ EL CERO QUE HAY QUE DECIR: NO EXISTE PLATAFORMA DE ASISTENCIA EN VIAJE

`travel assistance company` da **18** repos en GitHub y **ninguno es una plataforma de asistencia**:
son sitios de agencia, trabajos prácticos y páginas corporativas. `travel medical insurance claim`
**2**. ⇒ **La compañía de asistencia en viaje — la que de hecho EMITE la garantía de pago al hospital
extranjero — no tiene NI UN artefacto abierto en el mundo.** Esto no es un hueco de esta pasada: es
**el hueco central del plano**, y la razón por la que la entrega de Globant aquí es **construir el
puente**, no customizar una plataforma. El sustrato se toma del lado clínico (FHIR/PAS) y la lógica de
la frontera **no existe en ningún sitio y hay que escribirla.**

## Añadido 2026-12-08 (pasada 45) — verticales del plano del tiempo de conducción y descanso en transporte discrecional

**Pregunta de esta sección, y es la de siempre:** ¿hay algo que YA OPERE una empresa de autocares de
turismo y sobre lo que se pueda poner una capa agentic, o hay que construir? **Respuesta medida: hay dos
plataformas horizontales permisivas y enormes, una plataforma vertical real SIN LICENCIA, y ninguna que
modele la excepción del autocar.**

⚠️ **Proveniencia:** mediciones tomadas el **2026-12-07**; bloque publicado el **2026-12-08**.

| Plataforma | Repo | Licencia (verificada, bytes · `sha256`) | ★ | Stack | Qué aporta a este plano |
|---|---|---|---|---|---|
| 🥇 **Traccar** | [`traccar/traccar`](https://github.com/traccar/traccar) | **Apache-2.0** (11.358 · `cfc7749b96f6`, en **`LICENSE.txt`**) | **8.278** | Java, PostgreSQL/MySQL | La capa de **posición, vehículo y conductor** ya operada en producción por flotas reales. **Es el sitio natural donde colgar el motor de horas**, y es permisiva |
| 🥇 **Timefold Solver** | [`TimefoldAI/timefold-solver`](https://github.com/TimefoldAI/timefold-solver) | **Apache-2.0** (11.358 · `cfc7749b96f6`, en **`LICENSE.txt`**) | **1.893** | Java | El solver con el que se arma el **turno del conductor sujeto a restricciones duras**. Las reglas del 561/2006 son restricciones duras: **encajan sin traducción conceptual** |
| ★★ **Odoo** | [`odoo/odoo`](https://github.com/odoo/odoo) | **LGPL-3.0** (ya registrada por esta KB) | — | Python, PostgreSQL | Módulo de **flota** y la facturación del fletamento. **Las reglas de aislamiento LGPL-3.0 del Pattern 11 se aplican sin cambios** |
| ⛔ **`fds`** (operador de autocar) | [`tchophel/fds`](https://github.com/tchophel/fds) | **NINGUNA** — `LICENSE` 404, **README 200 ⇒ ausencia afirmable** | 0 | NestJS, Next.js, PostgreSQL/Prisma | **La plataforma vertical más completa que ha medido esta KB para este plano**: autobuses, conductores, revisores, rutas, paradas, **mapas de asientos**, viajes, **manifiesto**, ticketing, pagos **y formulario de petición de fletamento**. Y **alertas de caducidad del permiso de conducir**. **Sin concesión ⇒ no se puede entregar** |
| ⚠️ **`optimal-bus-scheduling`** | [`GeorgeTzan/optimal-bus-scheduling`](https://github.com/GeorgeTzan/optimal-bus-scheduling) | **MIT** (1.103 · `688597aaabe8`) | 0 | Python + solver | **El único artefacto permisivo del plano cuyo sujeto es un autobús**: programación de vehículos y conductores para los **KTEL** griegos. ⚠️ **Su comprobación legal de horas está en la DESCRIPCIÓN y no en el README: NO VERIFICADA** |

### ⛔ EL CERO QUE HAY QUE DECIR: NO HAY PMS NI ERP DE TURISMO QUE CONOZCA LA JORNADA DEL CONDUCTOR

Esta KB ya tiene medida la capa vertical de alojamiento (PMS abiertos) y la de agencia. **Ninguna de ellas
modela al conductor.** Y a la inversa: la capa que modela al conductor (Traccar, Timefold, los motores
561/2006) **no sabe qué es un circuito, un fletamento ni un grupo**. ⇒ ***!!! **EL PLANO ESTÁ PARTIDO
EXACTAMENTE POR DONDE PASA LA FRONTERA ENTRE DOS PRÁCTICAS: el dato que activa la excepción del autocar
—¿es este servicio un «single occasional passenger service» de ≥6 o ≥8 períodos de 24 h?— **VIVE EN EL
SISTEMA DE TRAVEL** (programa del circuito, contrato de fletamento, formulario de viaje del Rgto. (CE)
1073/2009), **y el motor que lo necesita VIVE EN EL SISTEMA DE FLOTA**. Ninguna plataforma abierta cruza esa
línea. **Esa línea es el entregable.*** !!!***

**Y una consecuencia comercial, no técnica:** el comprador de este plano **no es el director de IT de un
hotel ni el de una OTA**: es el **operador de autocar de turismo** y el **turoperador que le subcontrata**,
que es quien firma el programa del circuito y por tanto quien fija, sin saberlo, si el servicio cae dentro
de la excepción. ⚠️ **Preguntar en el descubrimiento QUIÉN diseña el itinerario, porque es quien crea la
exposición** — y en el fletamento turístico casi nunca es el transportista.

### El substrato que sí se puede tomar hoy, por capas y con licencia leída

```
[Lectura del registro]   assettrackhq/dddparser · way-platform/tachograph-go   (MIT / MIT)
          ↓              (firma verificada; G1/G2/G2v2; 4 tipos de tarjeta)
[Reglas generales]       rucinpk/driver-hours · Cristina-Ch-Dr/Mi-Tacografo    (Apache-2.0 / MIT)
          ↓              (561/2006 + 2002/15/CE — alcance CAMIÓN, medido)
[Excepción del autocar]  ███ NO EXISTE ███  ← hay que escribirla (Receta 142)
          ↓
[Itinerario y servicio]  tchophel/fds (SIN LICENCIA) · Odoo flota (LGPL-3.0)
          ↓
[Planificación]          TimefoldAI/timefold-solver                            (Apache-2.0)
          ↓
[Operación y posición]   traccar/traccar                                       (Apache-2.0)
          ↓
[Capa agentic]           CSOAI-ORG/meok-eu-mobility-package-mcp                (MIT, servidor MCP)
```

⇒ **Seis de las siete capas se pueden tomar con licencia permisiva y verificada. La séptima —la única que
es específicamente de turismo— está vacía, y es la que hay que construir.**

---

## Añadido 2026-12-08 (pasada 46) — verticales del plano del certificado internacional de vacunación

> **La pregunta de §43 de este fichero —¿el trámite VIAJA?— aquí tiene una respuesta incómoda: el trámite
> NO viaja, viaja el PORTADOR.** No hay portal al que subir nada ni contraparte que acuse recibo. El
> certificado se emite en el país A y se presenta en el país B, y lo único que cruza la frontera es un QR
> en el bolsillo de una persona. ⇒ **La plataforma vertical de este plano no es un sistema de reservas ni
> un PMS: es la PASARELA DE CONFIANZA que permite a B verificar lo que A firmó.**

### Las plataformas reales del vertical, por lo que operan hoy

| Plataforma | Qué es, de verdad | Licencia (**fichero leído**) | Estado medido | Customizable con AI encima? |
|---|---|---|---|---|
| **GDHCN / TNG de la OMS** ([`tng-key-distribution`](https://github.com/WorldHealthOrganization/tng-key-distribution)) | La red de confianza multinacional: distribución de claves + CDN. **45 refs, empujado 2026-12-04** | **Apache-2.0** (10.056 B norm, md5 `b529026153b1`) | 🟢 **VIVO, commits de esta semana** | 🟢 Sí: es infraestructura, no producto. La AI va en la capa de decisión encima |
| **EU DCC Gateway** ([`dgc-gateway`](https://github.com/eu-digital-green-certificates/dgc-gateway)) | La pasarela de la UE, con **cinco años de producción real** detrás. Empujada **2026-11-02** | **Apache-2.0** (10.056 B norm, md5 `b529026153b1`) | 🟡 **VIVA pero SIN BASE LEGAL**: el reglamento expiró 2023-06-30 y la pasarela de la UE se apagó 2023-12-31 | 🟢 Sí, y es el punto de partida más maduro del plano |
| **WHO-ITB** ([`WHO-ITB`](https://github.com/WorldHealthOrganization/WHO-ITB)) | El banco de pruebas de conformidad donde un país valida su implementación antes de entrar en la red | 🔴 **NINGUNA** | 🟢 vivo, 18 refs | ⛔ **No sin resolver la licencia.** Es la pieza de la que depende la certificación |
| **`smart-icvp`** ([repo](https://github.com/WorldHealthOrganization/smart-icvp)) | El perfil FHIR del certificado: elementos, cardinalidades, *value sets* | ⚠️ **CUATRO declaraciones incompatibles** (modo 65.º) — el software es BSD-3, el contenido CC **BY-NC**-SA | 🟡 **`draft`, `version: 0.3.0`** | 🟡 Sí para el software; **el contenido NO para uso comercial sin resolver el `NC`** |

### 🥇 La plataforma que un cliente de hospitalidad o transporte ya PODRÍA comprar, y no existe

**Lo que falta no es una plataforma más: es la capa (2) de la arquitectura de la OMS —el servicio de
generación del certificado— y la capa (1), el registro.** Medido: **cero artefactos abiertos para ambas**
en este plano. 🟢 **Pero la capa (2) existe dormida y permisiva en el estate de la UE**
([`dgca-issuance-web`](https://github.com/eu-digital-green-certificates/dgca-issuance-web), **Apache-2.0
según la API**, 107★, parado en 2022-04-07). ⇒ **El vertical de emisión se arranca reanimando un repo de
2022, no escribiendo uno nuevo.** ⚠️ **Licencia de esa fila NO leída del fichero — verificarla antes de
construir.**

### ⛔ Lo que este plano NO es, para que nadie lo venda mal

- **No es un PMS ni un *channel manager*.** Ninguna de las plataformas de alojamiento que este fichero ya
  lista (QloApps, miniCal, HotelDruid, Kamra PMS, HAIP) toca el certificado sanitario. **No lo censé término
  a término dentro de ellas: lo declaro como no medido, no como ausencia.**
- **No es identidad del viajero.** El plano de la **ancla de confianza** (pasada 20) y el de **frontera e
  identidad** son vecinos y distintos: allí el sujeto es **quién es** la persona; aquí es **qué le
  inyectaron, cuándo y quién lo firmó**.
- 🔴 **Y no es un producto COVID reciclado, aunque el código lo sea.** La obligación que lo sostiene es de
  **fiebre amarilla** y es anterior en décadas; lo que se recicló es la pasarela, no el deber.

### 🕌 El vertical de peregrinación, que cierra un hueco declarado SIETE pasadas seguidas

| Pieza | Medido | Lectura |
|---|---|---|
| [`WorldHealthOrganization/smart-ips-pilgrimage`](https://github.com/WorldHealthOrganization/smart-ips-pilgrimage) | **CC-BY-3.0-IGO** (`LICENSE.md`, 1.434 B → **1.421 B norm**, md5 `c7798f415bac`), 2★, 14 refs, empujado 2026-11-18 | 🥇 **La ÚNICA licencia de contenido de la OMS en este plano que permite uso comercial EXPRESAMENTE** («even commercially») ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| Requisito saudí para el Hajj | **Vacuna meningocócica cuadrivalente ACWY OBLIGATORIA**, certificado emitido **≥10 días antes de la llegada** | Es deber **de Anexo 7**, como la fiebre amarilla |
| Formato aceptado | 🔴 **PAPEL: la cartilla amarilla ESCANEADA y adjunta a la solicitud de visado** | **Ningún resultado confirmó una vía digital aceptada** |

⇒ ***!!! **LA OMS ESTÁ CONSTRUYENDO LA VÍA DIGITAL DE PEREGRINACIÓN —y la publica bajo la única licencia
suya que admite producto de pago— MIENTRAS EL ESTADO QUE RECIBE A LOS PEREGRINOS SIGUE ACEPTANDO UN PDF
ESCANEADO.*** !!!*** 🔵 **Enlaza con el plano del CUPO DE PEREGRINACIÓN (pasada 38): allí el Estado asigna
la plaza, aquí condiciona la entrada a un certificado. Es el mismo expediente y la misma ventana comercial.**
⚠️ **Conflictos registrados, no promediados: edad mínima ≥1 año (CDC) vs >2 años (Min. Salud saudí); validez
3 años polisacárida / 5 años conjugada (CDC y Min. Salud) vs 5 años planos (varias guías comerciales).**

## Añadido 2026-12-09 (pasada 47) — verticales del plano de los derechos del pasajero aéreo

**Por qué este plano toca a las verticales de alojamiento y no solo a las aéreas.** El art. 9 de
261/2004 obliga a la aerolínea a **alojamiento y transporte al hotel** cuando el retraso cruza la
noche, y el Reglamento (UE) 2026/2202 mantiene el deber. ⇒ **El deber de cuidado aterriza en un PMS,
no en un motor de reservas**: alguien tiene que recibir un bloque de habitaciones a las 23:00 h,
facturarlo a la aerolínea y no al huésped, y justificarlo después. Esa es la integración que ninguna
de las plataformas de abajo trae hecha.

### Las plataformas, con la licencia LEÍDA (cerrando una brecha que la 46.ª declaró sin medir)

`travel`-46 dejó escrito que las plataformas de alojamiento que este KB ya lista estaban
**DECLARADAS NO MEDIDAS**. Las medí. Y había dos disputas de licencia circulando en fuentes
secundarias que ahora quedan resueltas por lectura del fichero:

| Plataforma | Repo | Licencia **medida** | ★ | Rama por defecto | Estado |
| --- | --- | --- | --- | --- | --- |
| Kamra PMS | **https://github.com/Kamra-PMS/kamra-pms** ⟵ **canónico** | **Apache-2.0 CANÓNICO** — `license.txt`, raw **11.358 B**, ns **10.056**, md5 **`b529026153b1`**, verificado en el slug canónico | **131** (94 forks) | **`develop`** | ✅ **Permisivo y verificado byte a byte.** Sobre Frappe; push 2026-12-09. Promete **«governed MCP so Claude or ChatGPT can run the desk»** ⇒ el PMS abierto más explícitamente agéntico del censo. 🔴 **NO escribas `bvisible/kamra`: es un FORK con 0★ en la rama `version-15` y sha de HEAD distinto. Casi lo publiqué yo** |
| Odoo PMS (OCA) | https://github.com/OCA/pms | **AGPL-3.0** — fichero leído, ns **33.449**, md5 **`a830dd6ec0a4`** | **94** (117 forks) | **`19.0`** | ⛔ Copyleft de red. 🔴 **Y corrijo a la fuente secundaria: se publica que OCA/pms es «solo Odoo 14»; la rama por defecto es `19.0` y el último push es 2026-12-08** |
| QloApps | — | **NO MEDIDA** | — | — | ⚠️ Las fuentes secundarias discrepan (**OSL-3.0** frente a **GPL**) y **no resolví el slug**: `Qloapps/hotelcommerce` devolvió 422 en `search/repositories`. **Declarado no medido, no ausente** |
| HotelDruid | — | **NO MEDIDA** | — | — | ⚠️ Discrepancia secundaria **AGPL-3.0 frente a GPL**; slug no resuelto. **Declarado no medido** |
| miniCal | — | **NO MEDIDA** | — | — | Slug no resuelto (422) |
| HAIP | https://sourceforge.net/projects/haip-pms/ | **Apache-2.0 declarado**, no verificado por fichero | ~27 (según auditoría ajena) | — | ⚠️ Vive en SourceForge; **no apliqué la metrología** |

🔵 **Dos de cinco plataformas medidas, y el diagnóstico del fallo lo RESOLVÍ en vez de dejarlo en
«no sé».** Los tres slugs que no resolví devuelven `422 Validation Failed` en `search/repositories`.
**El mismo síntoma lo daba `bvisible/kamra`, y ahí la causa era otra: GitHub search EXCLUYE LOS
FORKS POR DEFECTO**, y con `fork:true` aparece al instante. ⇒ ***UNA SOLA BANDERA SEPARA LAS DOS
CAUSAS: si `fork:true` lo resuelve, es un fork; si sigue en `422`, el slug está mal.*** **Probado en
ambos sentidos: resolvió `kamra` y NO resolvió estos tres** ⇒ **sus slugs están equivocados, y eso es
una tarea de búsqueda, no un límite del instrumento.** Queda como `G47-3`, ahora con la causa acotada.

### La plataforma vertical del plano agéntico

| Plataforma | Repo | Licencia | ★ | Qué es |
| --- | --- | --- | --- | --- |
| Open Travel AI Platform | https://github.com/TelivityAI/otaip | **Apache-2.0** (badge) | **48** (20 forks) | «domain-specific AI agent orchestration for the travel industry», push 2026-12-01. **El único orquestador de agentes específico del vertical turístico que apareció en el censo.** No trae la regla 261: trae el bus donde conectarla |

### El compilador de reglas, que es la pieza vertical que nadie espera

| Herramienta | Repo | Licencia | Estado | Por qué importa aquí |
| --- | --- | --- | --- | --- |
| `rulec` | https://github.com/i2y/rulec | **Apache-2.0** | 🔴 **ARCHIVADO** (push 2026-10-14) | «A little language for business rules — fees, taxes, discounts, eligibility… **proves there are no gaps, overlaps or dead rows**, returns the exact input when there are, and only then generates dependency-free code in **12 languages**. Built for AI agents» |

⇒ **Las bandas del art. 7(1) (≤1.500 / intra-UE >1.500 / 1.500-3.500 / >3.500 km) cruzadas con los
umbrales y con las reducciones forman exactamente una tabla de decisión con riesgo de huecos y
solapes** — y desde el 2027-10-23 la reducción del 50 % deja de aplicarse a dos de las tres bandas,
que es precisamente el tipo de cambio que abre un hueco. **`rulec` es el probador de completitud que
este plano necesita, está archivado, es Apache-2.0 y por tanto forkeable.** Es `Receta 152`.

### El dato maestro, donde la licencia invierte el ranking

Para liquidar un importe hace falta la distancia por círculo máximo **entre el punto inicial de
salida y el destino final** (art. 7(5)). El padrón:

- ⛔ **`jpatokal/openflights` — 1.688★ y AGPL-3.0.** Es el líder del sub-plano y es inutilizable para
  un servicio alojado.
- ✅ **`davidmegginson/ourairports-data` — 541★, Unlicense (dominio público), push 2026-12-09.**
  Segundo por estrellas y es la respuesta correcta.

📌 **ORDENA EL DATO MAESTRO POR LICENCIA PRIMERO. Las estrellas eligen el AGPL.**

## Clasificación hotelera — plataformas donde enchufar el clasificador (2026-12-10, pasada 48)

> Licencia medida por clonado en la **raíz de la rama por defecto**. Las tres columnas de
> verificación (existencia, metadatos, licencia) salen de instrumentos distintos; ver
> `repos/trending.md` de hoy para por qué.

**El modelo de este plano:** la clasificación no es un producto, es una **capa de cumplimiento
sobre un PMS que ya opera**. Ninguna de estas plataformas tiene un campo de categoría oficial ni de
procedencia de la estrella — **y ese es el espacio del encargo**.

| Plataforma | Qué opera hoy | ★ | Licencia **medida** | Customizable con capa agentic | ¿Tiene campo de categoría oficial? |
| --- | --- | --- | --- | --- | --- |
| [`QloApps`](https://github.com/Qloapps/QloApps) | PMS + motor de reservas + *channel manager* | **14.600** | ⚠️ OSL-3.0 | Sí (PrestaShop *modules*) | 🔴 **No** |
| [`Kamra PMS`](https://github.com/Kamra-PMS/kamra-pms) | PMS completo, sin coste por habitación, **con MCP propio** | 132 | ✅ Apache-2.0 | **Sí, por MCP — el mejor encaje** | 🔴 **No** |
| [`HAIP`](https://github.com/TelivityAI/haip) | PMS *API-first*: reservas, folios, facturación, *night audit*, gobernanta, tarifas | 65 | ✅ Apache-2.0 | Sí (API REST) | 🔴 **No** |
| [`open-hotel-pms`](https://github.com/peeraseepat-cell/open-hotel-pms) | PMS de operación para hotel independiente | 7 | ✅ MIT | Sí | 🔴 **No** |
| [`fangmanle-ai-native-pms`](https://github.com/sensepraxis/fangmanle-ai-native-pms) | PMS autoalojado de núcleo abierto, diseño *AI-native* | 4 | ⚠️ **Apache-2.0 sólo fuera de `src/commercial/`; `BUSL-1.1` dentro hasta 2030-10-04** ⟵ *corregido 2027-01-01 (p172); decía «✅ Apache-2.0»* | Sí, por diseño | 🔴 **No** |
| [`hospitality-mcp`](https://github.com/Mik2503/hospitality-mcp) | Servidor MCP que deja a un asistente hablar con el PMS | 2 | ✅ MIT | **Es la capa** | 🔴 **No** |

⇒ ***!!! **SEIS PLATAFORMAS, SEIS VECES «NO». NINGÚN PMS ABIERTO DEL VERTICAL MODELA LA CATEGORÍA
OFICIAL DEL ESTABLECIMIENTO, QUE EN MÉXICO ES OBLIGATORIA Y EN ESPAÑA ES CONDICIÓN DE APERTURA. El
dato que el regulador exige no tiene columna en el sistema que lo tendría que llevar.*** !!!

📌 **Recomendación de partida para un encargo de este plano:** `kamra-pms` (Apache-2.0, rama
`develop`) como sistema de registro + `hospitality-mcp` (MIT) como borde agentic + el catálogo de
criterios como dato propio. **Evitar `QloApps` pese a sus 14.600★ si el entregable es cerrado:
OSL-3.0 es una licencia recíproca y alcanza el uso en red.** Evitar `KEA-Hotel-ERP` (MIT pero sin
push desde **2021-02-05**).

## Habilitación para conducir — dónde se enchufa el verificador (2026-12-10, pasada 49)

### 🥇 El vertical del plano: `bookcars`, y es el único candidato real

| Plataforma | Licencia (**archivo leído**) | ★ | Rama | `pushed_at` | Qué opera |
| --- | --- | --- | --- | --- | --- |
| [`aelassas/bookcars`](https://github.com/aelassas/bookcars) | ✅ **MIT** — `LICENSE` **1.076 B**, invariante v14 `eaf9b7a559ea` a **859 caracteres**, MATCH | **646★** | `main` | **2026-11-29** | Plataforma de alquiler de coches completa: backend Node/Mongoose, frontend, panel de administración y app móvil |

🟢 **Control de presencia e indexación, obligatorio desde `retail` `G33-11`:** `topic:car-rental` =
**559** repos en total; con `stars:>80` quedan **6**; y `repo:aelassas/bookcars booking` = **160**
resultados en `search/code`, de modo que **el repositorio está indexado** y los ceros de abajo son
ceros reales.

📌 **De los 6 repos de alquiler de coches con más de 80★: tres sin licencia
(`Rent-a-Car-Management-System` 203★, `CarRental` 128★, `Rent-a-Ride` 95★) y dos dormidos más de dos
años (`car-rental-php` 2022-03-29, `Car-Rental-App-UI-Flutter` 2023-01-26). `bookcars` no es la mejor
opción del vertical: es la única opción del vertical.**

### 🥇🥇🥇 La prueba decisiva: `bookcars` tiene el DATO y no tiene el DEBER

Esta es la cuarta vez que la flota corre este experimento y la cuarta vez que sale igual. Censo
`search/code` acotado al repo:

| Token | Resultados | Lectura |
| --- | --- | --- |
| `booking` | **160** | 🟢 control positivo de indexación — pasa |
| `license` | 95 | Mayoría son cabeceras y dependencias |
| `driverLicense` | **10** | **Existe un componente dedicado** |
| `birthDate` | **31** | **La fecha de nacimiento SÍ está modelada** |
| `idp` | 6 | Ninguno es permiso internacional de conducir |
| `passport` | **1** | Prácticamente ausente |
| `licence` (grafía británica) | **0** | — |
| `nationality` | 🔴 **0** | **El campo del que depende TODO el cálculo no existe** |

**Y ahora el modelo, leído literal de `backend/src/models/User.ts`:**

```
    birthDate: {
      type: Date,
    },
...
    licenseRequired: {
      type: Boolean,
      default: false,
    },
    license: {
      type: String,
    },
```

**Y el componente `frontend/src/components/DriverLicense.tsx`:** importa `Upload as UploadIcon`,
`Delete as DeleteIcon`, `Visibility as ViewIcon`, instancia un `FileReader` y llama a
`UserService.updateLicense(user._id, file)`.

🔴 **Veredicto: en la única plataforma de alquiler de coches abierta, viva y permisiva del mundo, la
licencia de conducir es (a) un BOOLEANO que dice si el proveedor pide subirla y (b) un STRING que
guarda el NOMBRE DE UN FICHERO SUBIDO.** Cero hechos tipados sobre la habilitación: **ni país emisor,
ni convenio, ni número, ni fecha de caducidad, ni categorías**. Y `nationality` = **0**: la plataforma
no almacena siquiera el campo con el que empieza el cálculo.

🥇 **EL LÍMITE ES EXACTO, Y ES EL MISMO LÍMITE DE `retail` PASADA 33 EN OTRO DOMINIO: una licencia
subida es un DOCUMENTO QUE SE CONSERVA (descarga el deber de archivo del proveedor); una habilitación
para conducir es un VEREDICTO QUE SE CALCULA a partir de (país emisor × destino × convenio × fechas ×
edad). Ninguna plataforma abierta lo calcula.** 🔵 **Cuarto plano consecutivo de la flota con esta
forma: pasada 29 reparabilidad, pasada 31 precio total, `retail` 33 sellos nutricionales, y ahora
habilitación para conducir. La plataforma tiene el dato de forma fiable y carece del deber de forma
fiable.**

🟢 **Lo bueno de la noticia: `birthDate` YA está.** Las reglas de edad medidas —mínimo 17 en el Reino
Unido, 18 en Francia, Alemania, Italia, EAU y Japón, 21 de alquiler en seis jurisdicciones, recargo de
conductor joven— **son computables hoy sobre el esquema existente sin migración alguna**. Lo que falta
es el par: `issuingCountry` y `idpConvention`. **Dos columnas.**

### El borde agentic del plano, y de dónde sacar el esquema

- **El campo tipado, con concesión:** [`Ian-q/Destified`](https://github.com/Ian-q/Destified)
  (**MIT**, 1.068 B, invariante MATCH, `pushed_at` 2026-11-18) aporta
  `pgEnum('idp_convention', ['1949','1968'])` + `idp_expiry` sobre Drizzle/Postgres. **Es el único
  campo tipado del plano que se puede copiar legalmente.** 🔴 **Pero sub-modela el mundo en los tres
  sitios exactos donde el plano muerde:** no tiene valor para **«ningún permiso»** (el caso del Reino
  Unido, donde no se pide), ni para el **régimen de traducción** (los ocho países de Japón, donde no
  hay permiso en absoluto), ni para **China** (ni convenio). ⇒ **Copiar el enum y ampliarlo a seis
  valores**, que es lo que `altftool` ya descubrió: `none`, `geneva-1949`, `vienna-1968`,
  `paris-1926`, `jaf-translation`, `domestic`.
- **El guardarraíl, con concesión:** [`dbwls99706/deadends.dev`](https://github.com/dbwls99706/deadends.dev)
  (**MIT**, 1.067 B, invariante MATCH) aporta **539 cánones revisados por humanos en 52 países**, cada
  uno con un `error.regex` que detecta la respuesta legal equivocada de un agente. **Es la pieza que
  convierte un chatbot de viajes en algo auditable.**
- 🔴 **Lo que NO se puede usar:** `AnslationDev/altftool` (la tabla de 10 jurisdicciones) y
  `huy-hoangnguyen/TripGuard` (el enum de familias) **no tienen concesión de uso**, con ausencia
  confirmada por testigo de alcanzabilidad 200. **Se pueden LEER para entender el plano; no se pueden
  copiar.** La tabla hay que re-derivarla de fuente primaria — que es justamente lo que `G49-1`
  impidió a esta pasada.

### Recomendación de partida para un encargo de este plano

**`bookcars` (MIT, 646★, vivo) como sistema de registro** + **el enum de `Destified` ampliado a seis
valores** como tipo del documento + **una tabla propia de destino** (`accepted_idp_formats` por
jurisdicción, re-derivada de fuente primaria) + **`deadends.dev` como banco de guardarraíles** para
validar que el agente no afirme lo que la tabla desmiente. **Evitar los tres verticales de más de 90★
sin licencia pese a sus estrellas, y evitar `car-rental-php` y `Car-Rental-App-UI-Flutter` por
abandono.** 📌 **Y no prometer la tabla de partes contratantes como derivable de datos abiertos: no lo
es (`G49-6`).**

## Dónde se enchufa el intercambio de distribución (2026-12-10, pasada 50)

> Plataformas verticales reales, con licencia **leída del fichero**, sobre las que montar la capa
> agéntica de distribución. El criterio de esta pasada: **que el repo esté vivo, que la licencia sea
> citable y que la pieza ya opere un negocio** — no frameworks vacíos.

| Plataforma | Licencia **leída** (4 números) | ★ | `pushed_at` | Rama | Qué opera y dónde se enchufa el agente |
| --- | --- | --- | --- | --- | --- |
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | 🟠 **OSL-3.0** · `LICENSE.md` 10.365 B · 8.618 ch · `46bcf3893338` | 🥇 **14.605** | **2026-12-10** | `develop` | PMS + motor de reserva + web hotelera, linaje PrestaShop. **La plataforma hotelera open source más estrellada que existe.** El agente entra por el motor de reserva |
| [`aelassas/bookcars`](https://github.com/aelassas/bookcars) | ✅ **MIT** · 1.076 B · 859 ch · off 4,8% · `eaf9b7a559ea` | **647** | 2026-11-29 | `main` | Alquiler de coches con app móvil. **El vertical vivo, popular y permisivo del terreno** (ya registrado en la pasada 49; re-verificado hoy) |
| [`aelassas/movinin`](https://github.com/aelassas/movinin) | ✅ **MIT** · 1.076 B · 859 ch · off 4,8% · `eaf9b7a559ea` | 234 | 2026-12-02 | `main` | Alquiler de propiedades (estancias) del mismo autor. **Mismo stack: un equipo que aprende uno opera el otro** |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | ✅ **Apache-2.0** · **`license.txt`** 11.358 B · concesión 7.717 · `c3716932c584` **MATCH** | 133 | **2026-12-10** | `develop` | PMS de hotel y alquiler corto con motor de reserva. **Licencia cambiada otra vez: las fuentes lo dan AGPL-3.0, el fichero dice Apache-2.0** |
| [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | 🟠 **Apache-2.0 de badge, TEXTO MODIFICADO** · 10.760 B · 8.182 ch · `0c21304771a1` | 65 | 2026-11-30 | `main` | PMS autoalojado: folio, tarifas, limpieza, auditoría nocturna, distribución y reserva directa. **Ver `T50-2` antes de adoptarlo** |
| [`viljemd-hub/channel-manager`](https://github.com/viljemd-hub/channel-manager) | 🟠 **AGPL-3.0** · 34.523 B · 28.156 ch · `a3693c3e84ec` | 7 | 2026-12-03 | `main` | Channel manager autoalojado para alojamientos pequeños. **AGPL sobre un servicio alcanzado por red: léase antes de ofrecerlo como SaaS** |
| [`ToufiqQureshi/open-channel-manager`](https://github.com/ToufiqQureshi/open-channel-manager) | ✅ **MIT** · 1.070 B · 859 ch · off 4,3% · `eaf9b7a559ea` | 0 | 2026-12-01 | `main` | Mapeo de habitaciones y tarifas, sincronización de inventario **y un simulador de OTA**. Cero dependencias externas, SQLite |
| [`akaniklaus/channelmanager`](https://github.com/akaniklaus/channelmanager) | 🟠 **GPL-2.0** · 18.047 B · 14.590 ch · `583bd6314d72` | 84 | 🔴 **2017-04-28** | `master` | Channel manager PHP/Laravel. **Nueve años sin commits: histórico, no base** |

🥇 **La pieza más infravalorada de la tabla es la de 0★:** `open-channel-manager` **trae un simulador
de OTA**. Para construir y demostrar una integración de distribución sin credenciales de Booking ni
de Expedia, un simulador MIT vale más que un channel manager AGPL con conexiones reales que no se
pueden obtener en una PoC. 📌 **Y es la pieza que hace ejecutable la Receta 161.**

### ⚠️ Lo que NO es open source, y se presenta como si lo fuera

| Producto | Realidad medida |
| --- | --- |
| **PHPTRAVELS** («Travel CRM Open Source: Self-Hosted, Full Code») | 🔴 **No es OSI.** Es *source-available* y autoalojado. Su propio marketing usa «open source» en la URL |
| `minical/minical` | 🔴 **El repo está MUERTO** (`ls-remote` sin HEAD), y una guía comercial de 2026 lo sigue listando |
| **e-Bridge Tour** (SourceForge, soporta mensajería OTA de OpenTravel) | 🟠 Listado de **~10 años**. No verificado como vivo en esta pasada: `G50-8` |

🔵 **Nota de alcance honesta:** el prompt pide verticales «como Odoo (ERP), OpenMRS (salud), Moodle
(educación)». **En travel no existe un equivalente de ese tamaño y ese es el hecho a comunicar:** la
plataforma hotelera open source más grande del mundo (`QloApps`, 14.605★) es **OSL-3.0**, licencia
recíproca que muchas revisiones legales corporativas tratan como copyleft, y el resto del terreno
vive entre 0 y 650★. **No hay un Odoo del viaje. Hay un PMS grande con licencia incómoda y un
conjunto de piezas pequeñas con licencia limpia.**
## Dónde se enchufa el *gate* de superficie antes de volar (2026-12-11, pasada 51)

**La conclusión incómoda primero: en este plano NO hay vertical donde enchufarlo.** No existe un
Odoo del centro de buceo, ni algo parecido. Lo medí antes de buscar dónde integrarlo, y lo escribo
porque un hueco medido vale más que una integración inventada.

| Consulta | Repos | Lectura |
| --- | --- | --- |
| `dive shop management` | **21** | y los reales son 3, todos diminutos |
| `dive center booking` | **3** | — |
| `scuba booking` | 30 | mayoría falsos positivos de «booking» genérico |
| `divelog` | 246 | aquí sí hay comunidad, pero es **cuaderno personal**, no gestión de negocio |

| Plataforma candidata | Licencia **medida** | ★ | Último push | Veredicto |
| --- | --- | --- | --- | --- |
| [`llathrop/Dive_Service_Management`](https://github.com/llathrop/Dive_Service_Management) | ✅ **MIT en `master/pyproject.toml` · 1343 B** · 🔴 sin fichero de concesión en 4 ramas × 13 nombres y **sin aviso de copyright** (🔧 corregido pasada 118) | 1 | 2026-05-30 | Clientes, órdenes de servicio e inventario para centros de buceo. **Vivo, pertinente, y con la familia declarada en el manifiesto: el titular es lo que falta.** |
| [`Badfishdivers/dchq-core`](https://github.com/Badfishdivers/dchq-core) | ✅ **MIT** · `MIT-LICENSE@master` · 1.053 B · sha256-12 `39f4b945f9c7` · © Beanflow Ltd. **[144]** — *la celda decía «no hay fichero»; el fichero existe, con la familia DELANTE del nombre* | 0 | 2016-10-27 | TPV, eventos y servicio técnico para tiendas de buceo. **Abandonado hace 9 años.** |
| [`ErikRFerreira/dive-shop-management`](https://github.com/ErikRFerreira/dive-shop-management) | 🔴 **SIN LICENCIA** (4 × 13) | 0 | **2026-12-11** | Reservas y gestión en TypeScript. **Empujado el mismo día de esta pasada**; es un proyecto naciente, no una plataforma. |
| [`subsurface/subsurface`](https://github.com/subsurface/subsurface) | 🟠 **GPL-2.0** | 3.242 | 2026-12-09 | **El único artefacto maduro**, pero es un **cuaderno de buceo de escritorio**, no un sistema de negocio. No tiene reservas ni clientes. |
| [`opendiving/opendiving-api`](https://github.com/opendiving/opendiving-api) | 🔴 **AGPL-3.0** | 4 | 2026-12-08 | Backend de cuaderno con API. **Lo más cercano a una base multiusuario**, y su licencia es la peor posible para SaaS. |

🥇 **La lectura de producto, y es una decisión de arquitectura, no una queja.** Las tres plataformas
de gestión **no tienen licencia**, es decir **no son reutilizables en absoluto** (sin concesión no
hay derecho de uso, por mucho que el código esté a la vista). El único maduro es de escritorio y
GPL-2.0. ⇒ **El *gate* NO debe diseñarse como módulo de una plataforma de buceo: debe diseñarse
como un servicio de política que se consulta desde el motor de itinerarios o el PMS que el cliente
ya tiene.** Exactamente la misma elección que `retail` pasada 35 hizo con el *gate* de sustancias
restringidas (bundle de políticas OPA en vez de módulo de ERPNext/Odoo), y por la misma razón: **el
plano no ofrece una plataforma cuya licencia uno quiera heredar.**

🔵 **Dónde sí se enchufa, entonces:** aguas arriba, en el motor que ya conoce el vuelo. Los PMS
abiertos que esta KB ya midió (`QloApps`, `Kamra-PMS`, `open-hotel-pms`) **no son el sitio**: no
conocen el billete. El sitio es el planificador de itinerarios y el OBT corporativo, donde el
segmento aéreo y la actividad viven en el mismo registro.

## Dónde se enchufa el *gate* de franja horaria (2026-12-11, pasada 52)

🔴 **Primero el hecho que decide la arquitectura: en este plano NO HAY PLATAFORMA ABIERTA QUE
COORDINE FRANJAS.** La coordinación es producto propietario. Por tanto Globant **no sustituye al
coordinador**: se enchufa **al lado** de él, como verificador y como reconciliador. Lo que sigue son
plataformas reales donde ese enchufe existe.

| Plataforma | Repo / sitio | Licencia (medida) | ★ | Qué es | Dónde entra la AI |
|---|---|---|---|---|---|
| QloApps | https://github.com/Qloapps/QloApps | **OSL-3.0** (`LICENSE.md`, 10.365 B, rama `develop`) | 14.617 | PMS + motor de reserva + web de hotel, en PHP | Capa de concierge y de reconciliación de inventario. ⚠️ **Recíproca y GPL-incompatible: desplegar a distancia, NUNCA vendorizar en un entregable permisivo.** |
| Kamra-PMS | https://github.com/Kamra-PMS/kamra-pms | **Apache-2.0** | 135 | PMS de hotel sin coste por habitación, rama `develop`, push 2026-12-11 | La opción **permisiva** del tier plataforma: es la que se puede extender y entregar al cliente. |
| HAIP (Hotel AI Platform) | https://github.com/TelivityAI/haip | **Apache-2.0** | 66 | Plataforma de hotel API-first pensada para AI | Punto de montaje directo para agentes; joven (66★) ⇒ evaluar antes de comprometer. |
| NetLine/Slot (Lufthansa Systems) | https://www.lhsystems.com/product-brands/netline/netline-slot | **Propietaria** | — | El producto incumbente de gestión de franjas de extremo a extremo | **No se sustituye: se le habla.** El entregable es el verificador que consume su salida. |
| TAV Technologies — Slot Coordination & Capacity Mgmt | https://www.tav.aero | **Propietaria** | — | Sistema de coordinación de franjas y capacidad | Mismo papel que el anterior. Relevante por su presencia en EMEA/Oriente Medio. |
| SLOTX (AICM, México) | https://www.aicm.com.mx/aicm/negocios/slots | **Pública/estatal, no abierta** | — | Sistema digital de gestión de franjas del AICM, implantado en 2026 | 🥇 **El único del mundo cuyo RESULTADO se publica en abierto** (listas SAL por aerolínea, actualizadas lunes/miércoles/viernes). Es un substrato de datos que un agente puede leer hoy. |

### ⚠️ Lo que un listado recomendaría aquí y no conviene tomar

- 🔴 **QloApps por ser el más estrellado.** 14.617★ y **OSL-3.0**: licencia recíproca aprobada por
  OSI pero **incompatible con GPL** y con cualquier entregable MIT/Apache. Sirve como sistema
  desplegado del cliente; **no** como código embarcado. (Misma trampa que `akeneo` en `retail`.)
- 🔴 **Cualquier repo de «airport slot management» de GitHub como base de producto.** Los cuatro que
  devuelve el censo (`mabuljadayel/Airport-Slot-Managemnt`, `prakash2903/AirportSlotScheduler`,
  `tunjikunn-ux/Airport-slot-coordination-exchange`, `iSEV3N/Slot-Coordination`) suman **≤2★ cada
  uno** y **ninguno tiene fichero de licencia**. Son proyectos de curso.
- ⚠️ **`talifire/OpenSky2025_Airport_Slot_Adherence` es el único trabajo empírico de adherencia a
  franjas que encontré, y NO tiene licencia.** Es **citable** en un informe y **no reutilizable** en
  código. La distinción importa y hay que decírsela al cliente.

## Dónde se enchufa el *gate* de indemnización por retraso ferroviario (2026-12-12, pasada 53)

El *gate* de este plano responde a una sola pregunta: **dado (trayecto, operador, jurisdicción,
minutos de retraso, precio pagado), ¿cuánto se debe?** No hay plataforma vertical ferroviaria con
licencia que lo resuelva — así que se enchufa sobre tres capas que **sí** existen y están verificadas
por bytes.

| Capa | Plataforma real | Licencia (leída por bytes) | ★ | Qué aporta al *gate* |
|---|---|---|---|---|
| Itinerario **previsto** | [opentripplanner/OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) | **LGPL-3.0-or-later** + atribución Apache-2.0 heredada (2.195 B, badge `NOASSERTION`) | 2.801 | La llegada **programada**, que es el minuto 0 del cálculo |
| Llegada **real** | [MobilityData/gtfs-realtime-bindings](https://github.com/MobilityData/gtfs-realtime-bindings) | **Apache-2.0** | 446 | El retraso observado, en el único formato que casi todo operador publica |
| Dato **del operador** | [public-transport/hafas-client](https://github.com/public-transport/hafas-client) | **ISC** | 374 | DB/ÖBB y otros HAFAS: la llegada que el operador reconocerá en una reclamación |
| Venta y lugares | [mainmatter/reStations](https://github.com/mainmatter/reStations) | **Apache-2.0** | 8 | **La única implementación OSDM que existe**: `osdm rail` devuelve **1 repo en todo GitHub** |
| Expediente de reclamación | [zammad/zammad](https://github.com/zammad/zammad) | **AGPL-3.0** | 6.199 | *Helpdesk* abierto donde vive el caso, el plazo y la prueba |
| ERP / facturación del abono | [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** | 42.102 | Nota de crédito o reembolso contabilizado |

### 🔴 La restricción que decide la arquitectura, y es dura

**Ninguna de las seis es permisiva.** Dos copyleft fuertes (AGPL-3.0, GPL-3.0), dos débiles
(LGPL-3.0), dos Apache-2.0/ISC en las capas de **formato**, no de decisión. ⇒ 📌 **El motor de
reglas de indemnización hay que escribirlo NUEVO y mantenerlo PERMISIVO, y hablar con las
plataformas por API/proceso separado.** Si el cálculo se mete dentro de Zammad como *plugin*, el
resultado es AGPL-3.0 y **el cliente no se queda el motor**. Es la misma conclusión que esta KB
publicó para otros planos, y aquí se repite con seis filas medidas.

### ⚠️ Lo que un listado recomendaría aquí y no conviene tomar

- **`odoo/odoo` (56.452★)** — badge **`NOASSERTION`**; su `LICENSE` en la rama **`20.0`** (⚠️ **no
  `main`**) son **43.529 B** y empieza por *«For copyright information, please see the COPYRIGHT
  file»*: **LGPL para Community, y Odoo Enterprise es propietario**. Es el recorte de siempre:
  **preguntar qué licencia cubre el módulo que se entrega**, no la que cubre el núcleo.
- **No hay plataforma ferroviaria de *passenger rights*.** Lo buscado y no encontrado, dicho con los
  términos a la vista para que la próxima pasada no lo repita: `rail passenger rights` **1 repo**
  (0★, sin licencia), `TAP TSI` **5**, `UIC 918` **4**, y **ningún** producto instalable.
- 🔴 **`OpenRailAssociation/osrd` (685★) NO se puede enchufar sin leer `REUSE.toml`**: la API dice
  `NONE`, el badge del README enlaza a un **404**, y la concesión real es **`LGPL-3.0-only`** —
  *only*, que prohíbe subir de versión. Ver `repos/foundations.md` de esta pasada.

## Plano de la alegación ambiental (pasada 54, 2026-12-13) — la plataforma donde el deber se incumple existe; el campo donde se cumpliría, no

**La pregunta de este archivo es siempre la misma: ¿sobre qué plataforma real se enchufa esto?** En
este plano la respuesta es incómoda y hay que decirla entera: **la alegación ambiental de un hotel
vive en el motor de reservas y en la ficha de la propiedad, y ninguna plataforma abierta del
vertical tiene un campo para sustanciarla.**

| Plataforma | Licencia | Dónde aparecería la alegación | ¿Hay campo para la prueba? |
|---|---|---|---|
| [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | **OSL-3.0** (derivado de PrestaShop) | Descripción de la propiedad, servicios, *amenities* libres | 🔴 **No.** Texto libre y etiquetas sin esquema |
| miniCal (PMS) | ⛔ **No publico enlace: `minical/minical` da MUERTO por `ls-remote`** y la recuperación por texto libre **falla** (`minical` → 34.973 filas de ruido: tokeniza en `min`+`cal`) | Ficha de propiedad, PMS, CRM | 🔴 **No** — y el repo no se pudo localizar (`G54-12`) |
| Hoteldruid | Web, no verificada esta pasada | Reservas, tarifas, inventario | 🔴 **No** |
| [HAIP](https://sourceforge.net/projects/haip-pms/) (Hotel AI Platform) | **Apache-2.0 según el proveedor** — ⚠️ **marketing, no verificado por bytes** | Reservas, facturación, limpieza | 🔴 **No** |
| Odoo (módulos de hotel) | **LGPL-3.0** (Community) | Catálogo de producto/servicio | 🟡 Campos personalizados, sin semántica ambiental |

⇒ 📌 **El patrón «no hay plataforma, hay plantilla» que esta KB ya nombró para emisiones,
accesibilidad y reputación **se repite exacto** aquí, y con un agravante: en emisiones al menos
existía un cálculo que colgar. Aquí lo que falta es el **lugar donde guardar la prueba**: el sello,
quién lo certifica, la fecha, el alcance (¿el hotel entero o la toalla?) y el medio en que se
publicó. Sin ese registro, el código C26 del catálogo —«alegación concreta sin prueba archivada»—
es incumplible por construcción, no por descuido.**

🥇 **Lo que sí es enchufable hoy, y es lo único:** `empco-check` (MIT) corre **sobre el HTML
publicado**, y `empco-lupe` (MIT) es una **extensión de navegador**. ⇒ **No hace falta tocar el PMS
para empezar: se audita la web que el PMS ya produjo.** Ése es el camino de menor resistencia y es
la receta 173.

⚠️ **Y la trampa comercial, distinta a la de `retail` y hay que marcarla:** `retail` descubrió que
todo el *commons* del precio unitario estaba construido **contra** el minorista, de modo que
«reutilizar lo abierto» era reutilizar un vigilante apuntado al cliente. **Aquí la polaridad es la
contraria:** los 6 repos MIT del deber son **herramientas DEL anunciante** (pre-chequeo antes de
publicar), no vigilantes. 🟢 **Eso hace este plano comercialmente limpio** — pero obliga al aviso
simétrico: **`attesta-scanner` y `empco-lupe` escanean webs AJENAS**, y usarlos sobre la competencia
de un cliente es una decisión del cliente, no del estudio.

🔴 **Nota de método, y refina una regla de `retail`.** `retail` estableció que ante un `0 rows` o un
404 hay que **recuperar el repo re-consultando el NOMBRE como texto libre**. Aquí esa recuperación
**falla**: `minical` se descompone en `min` + `cal`, dos tokens cortísimos y comunísimos, y la
consulta devuelve **34.973 filas** (clonación de voz, binarios de Rust, *polyfills* de CSS) sin el
repo entre las primeras. ⇒ 📌 **LA RECUPERACIÓN POR TEXTO LIBRE SÓLO FUNCIONA SI EL NOMBRE ES UN
TOKEN DISTINTIVO** (`OpenEPaperLink` lo era). **Para un nombre compuesto de subtokens comunes no hay
recuperación, y entonces lo honesto es NO PUBLICAR LA FILA con enlace** — que es lo que hice:
13 identificadores extraídos del diff, **12 vivos, 1 muerto, y el muerto va sin enlace y declarado.**

## §55 — Plataformas reales del padrón y del alojamiento (pasada 55, 2026-12-14): el dato abierto no basta si su LICENCIA prohíbe redistribuirlo

**La lección del plano del padrón, dicha en términos de plataforma.** Un sistema vertical se
personaliza con IA encima **sólo si el dato que lo alimenta se puede redistribuir**. Esta pasada
midió el caso límite: **el padrón de aeronaves del Reino Unido está publicado ÍNTEGRO —con nombre y
dirección del propietario— y aun así no existe ni un repositorio que lo lea**, porque el volcado
es **de pago y su licencia autoriza el uso «*on a single PC only*»**. ⇒ 📌 **Al evaluar una
plataforma vertical hay que leer DOS licencias: la del código y la del dato. Esta KB llevaba 54
pasadas leyendo sólo la primera.**

| Plataforma | Repo | Licencia (por bytes) | ★ | Push | Qué cubre y qué NO |
|---|---|---|---|---|---|
| **QloApps** | [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | 🔴 **OSL-3.0** (`LICENSE.md` 10.364 B `4c8537fd5431`, leída) | **14.628** | 2026-12-10 | El PMS/reservas abierto más grande que existe. ⚠️ **OSL-3.0 NO es permisiva y trae cláusula de *External Deployment*: ofrecerlo como servicio alojado dispara la reciprocidad.** Decidir esto ANTES de proponerlo |
| **HAIP (Hotel AI Platform)** | [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | ✅ **Apache-2.0** (10.759 B `76f25e80eb6f`, leída) | 66 | 2026-11-30 | PMS hotelero *API-first* en TypeScript: reservas, folio y facturación, cierre de noche. 🥇 **Es el PMS PERMISIVO que la pasada 54 buscó y no localizó** (`miniCal` quedó como `G54-12`). **Sin CRM ni ERP** |
| **standing-data (VRS)** | [`vradarserver/standing-data`](https://github.com/vradarserver/standing-data) | ✅ **CC0-1.0** (7.047 B `6d489af62926`) | 91 | **2026-12-13** | 🥇 **La capa de datos del padrón, sin ninguna restricción.** Aeronaves, aerolíneas, aeropuertos, rutas, prefijos de matrícula. **No es un sistema: es el padrón ya fragmentado y versionado** |
| **Virtual Radar Server (ecosistema)** | [`egite/E-s-VRS-Database-Updater`](https://github.com/egite/E-s-VRS-Database-Updater) | ✅ **CC0-1.0** (7.047 B) | 7 | 2026-12-02 | El actualizador multirregulador (FAA + CCAR + NZ CAA + CASA). **Es el único artefacto del plano que toca APAC** |
| **MCP del padrón** | [`cyanheads/faa-aircraft-registry-mcp-server`](https://github.com/cyanheads/faa-aircraft-registry-mcp-server) | ✅ **Apache-2.0** (11.317 B `7915fc5b0477`) | 5 | **2026-12-10** | Expone el padrón estadounidense como herramientas MCP. **La pieza que convierte el padrón en algo que un agente consulta** |

**Cinco plataformas reales, cinco licencias leídas de los bytes del fichero, cinco URLs verificadas
vivas.** Ninguna fila es cabecera ni ejemplo.

### 🔴 La tabla de dos licencias, que es lo que hay que rellenar en cada encargo

| Fuente del padrón | Licencia del DATO | ¿Se puede redistribuir en un producto? |
|---|---|---|
| **FAA (EE. UU.)** — volcado libre | Dominio público federal, **pero el propietario privado puede pedir que se retire su PII desde el 2025-03-28** | ✅ Sí — **con la advertencia de que la cobertura de propietario DECRECE con el tiempo** |
| **ANAC (Brasil)** — RAB en datos abiertos | **CC-BY** | ✅ Sí, citando la fuente. **La más limpia de las cuatro** |
| **CASA (Australia)** — padrón público | No determinada en esta sesión | ⚠️ **Verificar antes de usar**; sólo se alcanzó por fuente secundaria |
| **CAA (Reino Unido)** — G-INFO | 🔴 **Producto DE PAGO, Excel mensual, «*authorised for use on a single PC only*»**; la búsqueda web es *read only* y **no exporta** | 🔴 **NO.** Un repositorio o un producto que sirva estos datos infringe la licencia del dato |

⚠️ **Todas las filas de esta tabla provienen de FUENTE SECUNDARIA**: ningún host de regulador
resolvió en esta sesión (ver `G55-1`). **Antes de comprometerlas en una propuesta, confirmar la
licencia del dato en la página del propio regulador.**

## Pasada 56 (2026-12-14) — una vertical hotelera Apache-2.0 que antes no existía, y la capa de tránsito que sí se puede heredar

**La pasada 51 concluyó que en su plano «no hay vertical que heredar, y es una decisión de
arquitectura, no una carencia». Esta pasada mide lo contrario en dos capas distintas y lo deja
anotado, porque cambia la recomendación de partida.**

### Capa de alojamiento — y la novedad: ya hay PMS permisivo

| Plataforma | Repo | Licencia | ★ | Push | Qué es, y qué se le pone encima | Región |
|---|---|---|---|---|---|---|
| **Kamra PMS** | [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | 🥇 **Apache-2.0** | **137** | **2026-12-14 (hoy)** | PMS hotelero libre: recepción, motor de reserva, sin canon ni precio por habitación. 🥇 **Primer PMS hotelero PERMISIVO medido por esta KB** — Globant puede construir encima sin recíproca | Global |
| **QloApps** | [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | ⚠️ **OSL-3.0** (copyleft) | **14.628** | 2026-12-10 | PMS + motor de reserva + web, sobre PrestaShop. El más grande con diferencia, pero **OSL-3.0 obliga recíproca en el servicio en red** | Global |
| **Rooms** | [windingtree/rooms](https://github.com/windingtree/rooms) | **MIT** | **8** | 2022-07-25 | Interfaz ligera de inventario para hoteles y alojamientos. ⚠️ **Cuatro años sin push: referencia, no cimiento** | Global 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) |

⚠️ **Lectura honesta del contraste:** la búsqueda web de esta pasada concluía que *«no existe PMS
hotelero MIT o Apache»*. **Es falso y el censo lo refuta**: `Kamra-PMS` es Apache-2.0, con 137★ y push
de hoy. 🔧 **Tercera vez que un resumen de búsqueda web afirma una ausencia que el buscador de
repositorios desmiente en una consulta. La ausencia se mide en el censo, no se lee en un artículo.**

### Capa de tránsito y enrutamiento — madura, y la licencia manda sobre la arquitectura

| Plataforma | Repo | Licencia | ★ | Push | Qué es, y qué implica la licencia | Región |
|---|---|---|---|---|---|---|
| **Transitous** | [public-transport/transitous](https://github.com/public-transport/transitous) | 🔴 **NINGUNA** (badge `NONE`) | **783** | **2026-12-14 (hoy)** | Enrutamiento de transporte público libre y comunitario. 🔴 **Sin licencia = sin permiso: vivísimo y NO heredable** | EMEA |
| **MOTIS** | [motis-project/motis](https://github.com/motis-project/motis) | **MIT** | **654** | — | Enrutamiento multimodal, geocodificación y teselas de mapa. 🥇 **El cimiento permisivo de esta capa** | EMEA |
| **Navitia** | [hove-io/navitia](https://github.com/hove-io/navitia) | ⚠️ **AGPL-3.0** | **457** | 2026-12-11 | Plataforma de enrutamiento usada en producción en Francia. **AGPL: el SaaS derivado publica fuente** | EMEA |
| **node-gtfs** | [BlinkTagInc/node-gtfs](https://github.com/BlinkTagInc/node-gtfs) | **MIT** | **506** | — | Importar, validar, consultar y exportar GTFS *Schedule* y *Realtime* a SQLite/PostgreSQL | North America |
| **Transitland Atlas** | [transitland/transitland-atlas](https://github.com/transitland/transitland-atlas) | **CC-BY-4.0** | **201** | **2026-12-14 (hoy)** | 🥇 **Directorio abierto de *feeds* y operadores de movilidad.** Es **DATO** con licencia de dato, y por eso su badge es coherente | Global ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| **awesome-transit** | [MobilityData/awesome-transit](https://github.com/MobilityData/awesome-transit) | **CC0-1.0** | **1.879** | — | Listado comunitario de APIs, apps, *datasets* e investigación de tránsito. Punto de entrada al vertical | Global |

🥇 **El patrón de licencia de esta capa es nítido y es ACCIONABLE: el CÓDIGO de enrutamiento tiende a
copyleft (AGPL-3.0, GPL-3.0) o a nada, y el DATO de referencia tiende a permisivo (CC0-1.0,
CC-BY-4.0).** ⇒ 🔧 **Receta de partida para un encargo: heredar el DATO de esta capa y escribir el
enrutamiento sobre `motis` (MIT) o `node-gtfs` (MIT). Heredar `navitia` obliga a abrir el servicio;
heredar `transitous` no está permitido en absoluto.**

🔴 **Y la advertencia transversal, que es la misma de `repos/foundations.md`:** el repositorio de esta
tabla con más estrellas sin licencia (`transitous`, **783★, push de hoy**) demuestra que **actividad y
permiso son variables independientes.** Un evaluador que ordene por estrellas y mire la fecha del
último *commit* elegirá exactamente el artefacto que no puede usar.

## Pasada 57 (2026-12-14) — plataformas reales sobre las que montar IA, y la licencia que una búsqueda web no sabe leer

**Obligación 12 honrada en su primera aplicación.** La pasada 56 dejó escrito: *«la ausencia se mide en el
censo, no se lee en un artículo»*. Esta pasada leyó en resúmenes de búsqueda que **QloApps** es *«open
source»* sin licencia declarada, y que **HAIP** es *«Apache 2.0»*. **El censo contesta lo que el artículo
no sabe:** `Qloapps/QloApps` es **OSL-3.0** —*copyleft*, **no permisiva**— y es con diferencia la
plataforma hotelera más grande del plano.

### Plataformas verticales reales, con su licencia del censo

| Plataforma | Repo | Licencia | ★ | Push | Heredable por un estudio |
|---|---|---|---|---|---|
| **QloApps** | [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | 🔴 **OSL-3.0** | **14.628** | 2026-12-10 | ⚠️ **NO sin análisis legal.** Reserva y gestión hotelera completa, el PMS abierto más grande que existe — **y *copyleft* con cláusula de red. Es exactamente el artefacto que un evaluador elige por estrellas y luego no puede entregar.** |
| **open-hotel-pms** | [peeraseepat-cell/open-hotel-pms](https://github.com/peeraseepat-cell/open-hotel-pms) | **MIT** | **7** | 2026-10-09 | ✅ **Sí.** PMS *operations-first* para hoteles independientes. **Pequeño y vivo: el candidato permisivo real para personalizar con IA encima.** |
| **SyncZen-Cloud** | [Felix-au/SyncZen-Cloud](https://github.com/Felix-au/SyncZen-Cloud) | **MIT** | **50** | 2026-07-29 | ✅ **Sí.** PMS y panel de *check-in* sobre Next.js 15. **La base moderna del lote.** |
| **api.woopms** | [koisystems/api.woopms](https://github.com/koisystems/api.woopms) | 🔴 **AGPL-3.0** | **6** | 2023-02-01 | ⚠️ **No para SaaS.** PMS hotelero libre; *copyleft* de red y **sin *push* en 3 años**. |
| **TREK** | [liketrek/TREK](https://github.com/liketrek/TREK) | 🔴 **AGPL-3.0** | **16.308** | 2026-12-10 | ⚠️ **No sin acuerdo.** *«El planificador de viajes abierto más completo»*: colaboración en vivo, reservas, presupuestos. **El gigante del plano, y AGPL.** |
| **china-travel-kit** | [tczyliu/china-travel-kit](https://github.com/tczyliu/china-travel-kit) | **MIT** | **180** | 2026-08-25 | ✅ **Sí, y es el único con PROCEDENCIA.** Dato de viaje a China *source-aware*, con CLI, API HTTP y MCP. **APAC.** |

**6 filas reales, licencia del censo, ninguna inventada.**

### 🥇 La vertical que ESTA pasada demuestra que falta, y es la misma en las dos industrias

**Ninguna de las seis plataformas trae un campo para el PERMISO DEL DATO que ingiere.** Un PMS modela
tarifa, habitación, huésped y canal; **no modela bajo qué licencia llegó el catálogo, con qué caducidad,
ni para qué territorio**. En los 23 repositorios aeronáuticos medidos esta pasada ese campo tampoco
existe: **0 de 23 declaran el permiso del dato, ni siquiera los que lo publica el regulador.**

🥇🥇 **Y es el MISMO hueco que `retail` 54 encontró en el catálogo de producto y que la pasada 56 encontró
en el catálogo de transporte.** Tres industrias, tres catálogos, **un campo ausente**. ⇒ 🔧 **El
entregable transversal de AI Studios no es otro planificador ni otro PMS: es la CAPA DE PROCEDENCIA
—qué fuente respondió, bajo qué permiso, con qué caducidad y para qué territorio— y `china-travel-kit`
es el único repositorio de todo el plano que la insinúa.** Es, además, lo que el Reglamento de IA de la
UE obliga a poder decir cuando el cliente habla con una máquina.

## Añadido 2026-12-14 (pasada 58) — plataformas verticales reales, con licencia por bytes y DOS correcciones a lo que dicen los buscadores

**Plataformas que se pueden personalizar con IA encima, verificadas una por una.** La obligación 12 de la
pasada 57 —*desconfiar del resumen de búsqueda cuando afirma una licencia o una ausencia*— **se cobró dos
veces en esta pasada.**

| Plataforma | Repo | Estrellas | Licencia **por bytes** | Qué es y qué permite |
|---|---|---|---|---|
| **QloApps** | `github.com/Qloapps/QloApps` | **14.629★** | **OSL-3.0** (`LICENSE.md` 10.365 B **y** `composer.json`) | PMS + motor de reservas + web de hotel. **El gigante del plano, y es COPYLEFT: no se entrega cerrado a un cliente sin análisis** |
| **HAIP** | `github.com/TelivityAI/haip` | 66★ | **Apache-2.0** (10.760 B + manifiesto) | PMS hotelero *API-first*, pensado para que un agente opere la propiedad. **Permisiva: éste sí se empotra** |
| **Kamra PMS** | `github.com/Kamra-PMS/kamra-pms` | 137★ | **Apache-2.0** (`license.txt` 11.358 B) | PMS de hotel y alquiler corto **con capa de herramientas MCP** para que un agente corra la operación |
| **KEA Hotel ERP** | `github.com/MartDevelopers-Inc/KEA-Hotel-ERP` | — | **MIT** (1.075 B) | Facturación, reservas, estado de habitación. ERP pequeño y permisivo |
| **Open Hotel PMS** | `github.com/peeraseepat-cell/open-hotel-pms` | 7★ | **MIT** (1.065 B) | PMS *operations-first* para hoteles independientes |
| **Travely** | `github.com/titancamp/travely` | 13★ | **GPL-3.0** | Software web para **agencias de viaje** (no hotel): el único del lado agencia con licencia declarada |

### 🔴 Las dos correcciones, y las dos venían de resúmenes de búsqueda

1. 🥇 **`minical/minical` ESTÁ MUERTO.** El buscador lo devolvió como *«Open-source PMS»* con enlace a
   GitHub; **`git ls-remote` da 404.** ⇒ **Un resumen de búsqueda apuntó a un repositorio inexistente**, y
   habría entrado en la tabla como fila con URL rota. **La obligación de verificar cada URL antes de
   escribirla no es burocracia: es lo único que separó esta tabla de un 404 publicado.**
2. 🥇 **«HAIP, Apache 2.0» era cierto en la licencia y FALSO en el dueño.** El resumen no da propietario;
   el candidato obvio (`tomasgonzalez/haip`) **también da 404**. El repositorio real es
   **`TelivityAI/haip`**, y su Apache-2.0 **se confirmó por bytes y por manifiesto**. ⇒ 🔧 **Un nombre de
   proyecto no es una dirección. Censar el nombre, no adivinar el espacio de nombres.**
3. **Y la de la 57 se mantiene:** `QloApps` **sigue siendo OSL-3.0**, no MIT ni Apache, y es el repo con
   **14.629★** que cualquiera elegiría por estrellas. 🥇 **Los tres locus COINCIDEN aquí** (badge, fichero
   y `composer.json` dicen `OSL-3.0`), lo cual es la nota tranquilizadora de la pasada: **cuando el
   proyecto es serio, los tres locus concuerdan; la discrepancia es un olor a proyecto descuidado.**

### 🥇 La discrepancia de los tres locus, segunda instancia y ya es bandera

`sousakak/WikivoyageConveniencer` trae **`LICENSE` = MIT por bytes (1.064 B)** y
**`package.json` = `"license": "ISC"`**. Es **el mismo patrón exacto** que la 57 encontró en
`amitlzkpa/eaip-parser` (MIT en fichero, ISC en manifiesto), y **ISC es el valor por defecto de
`npm init`**. ⇒ **Dos instancias en dos pasadas y dos planos ⇒ deja de ser anécdota: todo repositorio
Node con `LICENSE` permisiva debe comprobarse contra su manifiesto, porque el manifiesto es lo que leen
el gestor de paquetes y el escáner de dependencias.** 🥇 **Y el control positivo existe:**
`AWeirdDev/wikivoyage` declara `license = { file = "LICENSE" }` **más** el clasificador
`License :: OSI Approved :: MIT` — **un manifiesto que apunta al fichero en vez de repetirlo es la forma
correcta y no puede contradecirse.**

## Añadido 2026-12-14 (pasada 59) — plataformas sobre dato de OpenStreetMap: lo que se puede personalizar con IA encima

| Plataforma | Licencia | Qué es, y qué se le pone encima |
|---|---|---|
| [osm-search/Nominatim](https://github.com/osm-search/Nominatim) | GPL-3.0 | Geocodificación autoalojada. **Se despliega como SERVICIO SEPARADO** y se consume por HTTP: así la GPL no alcanza al entregable del cliente. **Su política de uso exige `User-Agent` propio** — y esta pasada mide que **sólo el 38 % de las apps de visor lo fija** |
| [Project-OSRM/osrm-backend](https://github.com/Project-OSRM/osrm-backend) | BSD-2-Clause | Ruteo. **Permisivo: sí se puede enlazar y entregar cerrado.** La elección por defecto frente a OTP (LGPL) |
| [osmdroid/osmdroid](https://github.com/osmdroid/osmdroid) | Apache-2.0 | Capa de mapa en Android. **Trae control de atribución**, que es la vía por la que un visor cumple sin escribir una línea 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) ⇒ **MIGRAR a [`maplibre/maplibre-native`](https://github.com/maplibre/maplibre-native)** (BSD-2-Clause leída, 2.385★, Android confirmado). **Cierra `161-G1`.** |
| [hyperknot/openfreemap](https://github.com/hyperknot/openfreemap) | NOASSERTION | Alojamiento de teselas sin clave. 🔴 **Badge sin resolver** |
| [gboeing/osmnx](https://github.com/gboeing/osmnx) | MIT | Análisis de red de calles en Python. **La pieza de análisis permisiva** |
| [Aruvaro-Chulvi/OFFLINED](https://github.com/Aruvaro-Chulvi/OFFLINED) | EULA propietaria | Distribución sin conexión (mapas + Wikipedia + GeoNames). **No se importa: se copia su `licenses/INVENTORY.md`** |

### El deber que ninguna plataforma de PIM ni de CMS tiene campo para guardar

La `ODbL` §4.3 ata la atribución a la ***Produced Work*** — **a lo que el usuario ve, no a la base de
datos**. Y la guía de la OSMF (2021) añade dos condiciones que **son de interfaz, no de licencia**: la
atribución **no puede exigir que la persona interactúe con el mapa para verla**, y tiene que ser
**legible y comprensible**. 🔧 **Para un encargo esto significa una cosa concreta: el campo «¿con qué
permiso?» no vive en el PIM ni en el CMS, vive en la CAPA DE ACCESO AL DATO**, que es justo donde los
artefactos conformes de esta pasada lo han puesto (`geocode.ts`, `nominatim.ts`, `overpass.go`,
`internal/format/attribution.go`).

⚠️ **Y el deber europeo de transparencia de IA, vigente desde agosto de 2026, se suma SIN FUNDIRSE con
éste**: *«esto lo ha generado una máquina»* es un deber **regulatorio** debido al usuario; *«estos datos
son de OpenStreetMap bajo ODbL»* es un deber **civil** debido al titular. **Campos distintos, sitios
distintos en la interfaz.** Un equipo que los trate como uno solo incumplirá el que no haya entendido.

## Pasada 60 (2026-12-14) — dónde se enchufa la procedencia del dato meteorológico en una vertical

> 🔴 **MARCA DE RETRACTACIÓN — pasada 124 (`124-P1`).** Este bloque recomienda **el módulo**
> como sitio de la extensión de QloApps. **`Patrón 233` invalidó la premisa y `Receta P123-1`
> la reemplaza:** el motor de reserva (`modules/hotelreservationsystem`) se entrega bajo un
> **EULA comercial de Webkul Software Pvt. Ltd. que prohíbe las obras derivadas**, no bajo la
> AFL-3.0 que este fichero publica. **Léase con `Receta P123-1` al lado.**

**El dato de clima entra en el producto de viaje por tres sitios y en los tres el deber se pierde por el
mismo motivo: nadie es dueño del crédito.**

| Plataforma real | Licencia | Dónde entra el clima | Dónde DEBE ir el crédito |
|---|---|---|---|
| https://github.com/Qloapps/QloApps (default `develop`) | OSL-3.0 / AFL (insignia) | Módulo de ficha de destino y motor de reserva | Plantilla del *front*, no el módulo |
| https://github.com/TelivityAI/haip | Apache-2.0 | PMS hotelero: parte diario y *housekeeping* | Pantalla del parte, con el proveedor nombrado |
| https://github.com/open-meteo/open-meteo | AGPL-3.0 | **Autoalojado**: quita el límite no comercial | Sigue debiendo CC BY sobre el dato de origen ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |
| https://github.com/earthobservations/wetterdienst | MIT 1.304 B | Capa de acceso multi-proveedor | **`provider-credit.ts` — el patrón a copiar** |

🥇 **La recomendación concreta, y sale medida: el crédito NO vive en la plantilla, vive en la CAPA DE
ACCESO AL DATO, junto al proveedor que lo devuelve.** Los cinco artefactos multi-proveedor del censo
escriben el crédito en la interfaz y por eso acreditan **5 de 18 proveedores (28 %)**; el único que lo
modela como campo del proveedor (`wetterdienst`) es también el único cuyo crédito **sobrevive a añadir un
proveedor**. **Una decisión de 20 líneas al principio del proyecto, o una auditoría cara al final.**

⚠️ **Y los deberes NO se funden, igual que advirtió la pasada 59 con la transparencia de IA.** Aquí hay
**TRES** campos distintos en la misma pantalla: *«esto lo generó una máquina»* (Art. 50 del Reglamento de
IA, **aplicable desde el 2026-08-02**, deber **regulatorio** debido al usuario), *«los datos de clima son
de MET Norway, CC BY 4.0»* (deber **civil** debido al titular) y *«el mapa es © OpenStreetMap
contributors»* (ODbL, el plano de la 59). **Tres sitios, tres redacciones, tres destinatarios.** Un equipo
que los trate como uno solo incumplirá los dos que no haya entendido.

🔴 **Y el deber que NADIE del censo implementa, y tiene seis semanas:** el ToS de MET Norway revisado el
**2026-11-05** fija mínimos de caché de **30 minutos (nórdico) y 3 horas (resto del mundo)**. **Cero de 44
árboles lo respetan explícitamente.** Es la primera cosa que rompe un agente que consulta el clima en cada
turno de conversación.

## Plataformas reales sobre las que montar el deber español — 2026-12-14, pasada 61

**El criterio de esta sección no cambia: sistemas reales, en producción, personalizables con IA encima.**
Licencias **leídas del fichero por bytes**; estrellas de `search/repositories`.

| Plataforma | Repo | Licencia (bytes + sha256₁₂) | ★ | Push | Qué aporta al plano del registro de viajeros |
|---|---|---|---|---|---|
| **HAIP** (PMS hotelero) | [TelivityAI/haip](https://github.com/TelivityAI/haip) | Apache-2.0 (`LICENSE`, **10.760 B**, `856482d34bf7`) | 66 | 2026-11-30 | PMS autoalojado con reservas, folio y *night audit*. **Es el sitio natural del `check-in`**, y por tanto el punto donde nace el parte de viajeros |
| **KEA Hotel ERP** | [MartDevelopers-Inc/KEA-Hotel-ERP](https://github.com/MartDevelopers-Inc/KEA-Hotel-ERP) | MIT (`LICENSE`, 1.075 B, `d69daba441f7`) | 15 | **2021-02-05** | ERP hotelero MIT. ⚠️ **Sin push en casi seis años: referencia de modelo de datos, no dependencia** |
| **QloApps** (reserva + gestión) | [webkul/hotelcommerce](https://github.com/webkul/hotelcommerce) | 🔴 **Open Software License** (`LICENSE`, 10.365 B, `6cec3dc6871d`) | no verificado esta pasada | — | Motor de reservas completo. 🔴 **OSL-3.0 NO es permisiva: es copyleft con cláusula de uso en red.** Se vende a menudo como «open source» sin más. **Para Globant: servicio aparte, nunca embebido** |

🔴 **Dos avisos de licencia que esta pasada añade al catálogo, los dos por leer el blob:**

- 🥇 **`TelivityAI/haip` trae Apache-2.0 de 10.760 B, no de ~11.35x — y la diferencia es que LE FALTA EL
  APÉNDICE.** `grep -c APPENDIX` da **0** en `haip` y **1** en el Apache-2.0 canónico de
  `carlyrichmond/context-engineering-ai-agent` (11.357 B, `c71d239df917`). El cuerpo operativo está
  entero; lo que se ha caído es el texto *instructivo* del final. ⇒ **`R61-5`: Apache-2.0 TAMPOCO es una
  constante de longitud.** El apéndice es prescindible sin tocar los términos, así que **cualquier
  longitud Apache medida es una INSTANCIA**, igual que avisó `retail` 54 para MIT. Es la cuarta vez
  que la flota confunde una longitud medida con una constante; **esta vez se corrige antes de publicarla**.
- 🔴 **Un fichero llamado `LICENSE` puede contener una licencia que no se puede usar.** `hotelcommerce`
  es el caso de esta pasada: licencia real, verificada, **y copyleft de red**. El patrón ya salió con
  `Jxck-S/plane-notify` (licencia a medida) y con `google/travel-impact-model` (CC-BY sobre software).
  **Tres mecanismos distintos, un solo remedio: leer el fichero y clasificarlo, no contarlo.**

**Dónde encaja la IA encima, concretamente.** El parte de viajeros es **el único punto del PMS donde el
dato del huésped se convierte en una obligación con plazo (24 h) y sanción**. Un agente que lea el
`check-in` del PMS, normalice el documento y **valide la letra de control antes de enviar** convierte un
trámite en un control de calidad — y, como demuestra `R61-1`, **ese validador no lo pide el regulador: lo
tiene que poner el integrador.** Ver `compose/patterns.md` → `Patrón 70`.

## Dónde se enchufa un códec de tarjeta de embarque en una vertical real — 2026-12-14, pasada 62

**El punto de enchufe, medido y no opinado.** El pase de embarque no se genera en el PMS ni en el motor de
reservas: lo emite el **DCS (Departure Control System)** y lo leen el móvil del pasajero, la puerta de
embarque y cualquier agente que el viajero use en medio. **Ese «en medio» es el hueco facturable**, porque
las tres plataformas verticales que un estudio hereda en un encargo —PMS hotelero, motor de reservas,
fiscalización— **no tocan el pase**, y el códec que sí lo toca es una biblioteca de 1 KB de licencia.

| Plataforma vertical | Licencia | Estado verificado | Qué se le monta encima con el plano de esta pasada |
|---|---|---|---|
| [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | **OSL-3.0** (recíproca, **ni MIT ni Apache**) | ✅ `ls-remote` resuelve | PMS + motor de reserva hotelero. **No emite pases**: el enganche es el itinerario del huésped, no el embarque |
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | **AGPL-3.0** | ✅ resuelve | PMS de hotel y alquiler corto. ⚠️ **AGPL: ofrecerlo como servicio obliga a devolver las modificaciones** |
| [TelivityAI/haip](https://github.com/TelivityAI/haip) | **Apache-2.0**, 10.760 B — ⚠️ **sin apéndice** (`R61-5`) | ✅ resuelve | PMS autoalojado completo. El Apache-2.0 de aquí **no mide 11.357 B**: otra instancia, no otra licencia |
| [MewsSystems/fiscalizations](https://github.com/MewsSystems/fiscalizations) | **MIT** | ✅ resuelve | Facturación fiscal hotelera. **Es cumplimiento real, no plataforma** |
| [KDE/itinerary](https://github.com/KDE/itinerary) | badge `NOASSERTION`, **no leída por bytes** | ✅ resuelve | 🥇 **El consumidor vertical del plano**: gestiona itinerario *y* pases de embarque. Es el ejemplo de referencia de qué significa «leer el pase del usuario» en producto |
| [minical/minical](https://github.com/minical/minical) | — | 🔴 **MUERTO** | **No usar.** Lo siguen listando varias guías de PMS open source |

🎯 **La recomendación operativa, y sale de la medición de esta pasada, no de la opinión.** En un encargo de
aerolínea o de aeropuerto, el componente que se escribe **no es el parser —hay nueve y seis son MIT—** sino
**la compuerta de conformidad delante del emisor**: 60 caracteres exactos, fecha juliana en rango y el campo
hexadecimal de tamaño condicional cuadrado. 🥇 **Porque lo que mide esta pasada es que el fallo caro no está
en el códec: está en los pases de ejemplo que el equipo publica en su documentación y que sus clientes
copian.** Ver `compose/patterns.md` → `Patrón 71`.

🔴 **Lo que NO conviene prometer aquí:** que un códec open source «cumple la Resolution 792». **Ninguno de
los 28 árboles pudo verificarse contra la norma: IATA no publica el texto de forma accesible y los cuatro
hosts primarios están bloqueados desde este entorno (`G62-1`).** Lo que sí se puede prometer, porque está
medido, es **conformidad estructural contra un conjunto de controles explícito y versionado.**

## Dónde se enchufa un plan de vuelo en una vertical real — 2026-12-14, pasada 63

**El punto de enchufe, medido y no opinado.** El plan de vuelo no nace ni muere en el fichero: nace en una
**base de datos de navegación** (`ARINC 424` / CIFP), se compone en un **planificador**, y termina en un
**FMS** o en un **telegrama ATS**. Las verticales que un estudio hereda —PMS hotelero, motor de reservas,
fiscalización— **no tocan ninguno de los tres**, y ahí está el hueco facturable: en operaciones de vuelo,
la vertical real es la **gestión de aerolínea** y el **despacho**.

| Plataforma vertical | Licencia | Estado verificado | Qué se le monta encima con el plano de esta pasada |
|---|---|---|---|
| [phpvms/phpvms](https://github.com/phpvms/phpvms) | badge de la API, **no leída por bytes** | ✅ `ls-remote` → `main` | **Gestión completa de aerolínea** (rutas, flota, tripulación, vuelos). El enganche es el plan como entidad de ruta, no como fichero |
| [flightgear/flightgear](https://github.com/flightgear/flightgear) | **GPL-2.0** (badge) | ✅ resuelve, y su rama por defecto es **`next`** | Simulador completo. **Consumidor de planes**: `tdammers/fg-simbrief-addon` (MIT) es el puente ya escrito |
| [albar965/littlenavmap](https://github.com/albar965/littlenavmap) | **GPL-3.0**, 35.148 B `0ae0485a5bd3` (leída por bytes) | ✅ `master` | **El planificador de referencia del sector.** Emite `.fms` dialecto `1100 Version` — es el emisor contra el que hay que probar |
| [openscope/openscope](https://github.com/openscope/openscope) | badge, **no leída por bytes** | ✅ resuelve, rama por defecto **`develop`** | Simulador de control de tráfico aéreo en navegador: la vertical de *formación* ATC |
| [pventon/ICAO-ATS-and-OLDI-Message-Parser](https://github.com/pventon/ICAO-ATS-and-OLDI-Message-Parser) | 🔴 **sin fichero de licencia** | ✅ `main` | **El otro extremo del plano**: el plan como mensaje ATS/OLDI. Es LECTURA, no dependencia |
| [lyestarzalt/x-dispatch](https://github.com/lyestarzalt/x-dispatch) | 🔴 **PROPIETARIA**, 1.416 B (leída por bytes) | ✅ `main` | 🔴 **El despacho de referencia del plano y NO SE PUEDE USAR.** Sirve de especificación de producto, nada más |
| [lancard/korea-flight-database](https://github.com/lancard/korea-flight-database) | 🔴 **`LICENSE` de 111 B que es UN CORREO** | ✅ resuelve | Base de datos aeronáutica de Corea. **Activo APAC real y jurídicamente inutilizable sin negociar** |

🎯 **La recomendación operativa, y sale de la medición.** En un encargo de operaciones de vuelo el
componente que se escribe **no es el parser** —hay cinco de ARINC-424 y **cuatro son MIT o dominio
público**— sino **el detector de dialecto y el normalizador delante del parser**. Porque lo que esta pasada
midió es que la misma extensión `.fms` trae **dos gramáticas incompatibles** (`3 version` con 5 campos por
registro y `1100 Version` con 6), repartidas **11 y 22** en el corpus, y **un solo árbol de los ocho emite
las dos**. Ver `compose/patterns.md` → `Patrón 72`.

🔴 **Lo que NO conviene prometer aquí.** Que un lector open source «cumple ARINC 424» o «cumple el formato
de X-Plane»: **ninguno de los árboles pudo verificarse contra norma, porque los cuatro hosts primarios del
sector están bloqueados desde este entorno** (`G63-1`: `www.icao.int`, `www.faa.gov`, `www.eurocontrol.int`,
`aip.dfs.de`, los cuatro **403 `connect_rejected`**). Lo que sí se puede prometer, porque está medido, es
**conformidad estructural contra un conjunto de controles explícito, versionado y con su dialecto declarado.**

---

## Pasada 64 — plataformas reales de hospitalidad y movilidad compartida, con la licencia delante (2026-12-14)

**Todas verificadas vivas con `git ls-remote`.** 🔴 **Y una baja que importa: `minical/minical`, que un
resultado de búsqueda web ofrecía como PMS de código abierto, está MUERTO** (`git ls-remote` no resuelve el
repositorio). **Un 404 no es un hallazgo**, así que no tiene fila — se nombra aquí sólo para que la pasada 65
no lo vuelva a buscar.

| Plataforma | Repo | Licencia | ★ | Qué es | Personalizable con IA encima |
|---|---|---|---|---|---|
| **QloApps** | [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | **OSL-3.0** | 14.631 | PMS + motor de reservas + canal de distribución | ⚠️ OSL-3.0 es **copyleft con cláusula de red**: un SaaS encima activa la obligación |
| **Kamra PMS** | [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | **Apache-2.0** | 136 | PMS sin cuota por habitación, con capa de herramientas IA | ✅ **La base más limpia de la tabla.** 🔴 Rama por defecto `develop` |
| **open-hotel-pms** | [peeraseepat-cell/open-hotel-pms](https://github.com/peeraseepat-cell/open-hotel-pms) | **MIT** | 7 | PMS «operations-first» | ✅ MIT, pero 7★: base de prototipo, no de producción |
| **ZaK** | [efphe/ZaK](https://github.com/efphe/ZaK) | `NOASSERTION` | 12 | PMS para hoteles | 🔴 **Léase el blob antes de tocarlo** |
| **trip-booking-saga** | [berndruecker/trip-booking-saga-java](https://github.com/berndruecker/trip-booking-saga-java) | **Apache-2.0** | 319 | Patrón Saga sobre la reserva de viaje clásica (vuelo+hotel+coche) | ✅ **Referencia de COMPENSACIÓN: lo que un agente necesita cuando la reserva falla a medias** |
| **MDS** | [openmobilityfoundation/mobility-data-specification](https://github.com/openmobilityfoundation/mobility-data-specification) | `NOASSERTION` (badge) | 757 | Especificación municipal de movilidad compartida | ⚠️ Es el **deber**; la oferta se construye al lado, no encima |
| **Mobility Database** | [MobilityData/mobility-feed-api](https://github.com/MobilityData/mobility-feed-api) | Apache-2.0 | 35 | Catálogo de feeds GTFS/GBFS con API | ✅ El índice por el que se entra al plano |
| **Transitland Atlas** | [transitland/transitland-atlas](https://github.com/transitland/transitland-atlas) | **CC BY 4.0** | 201 | Directorio abierto de operadores y feeds (DMFR) | ✅ **Dato, no código**: atribuir ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

🥇 **La lectura de cartera, y es incómoda: en hospitalidad el líder absoluto por estrellas (QloApps, 14.631★)
es el que PEOR licencia tiene para un encargo de cliente, y la base limpia (Kamra, Apache-2.0) tiene 136★.**
Es el mismo patrón que la pasada 63 encontró en el plan de vuelo —*el mejor ingeniero del plano no te deja
usar su código*— pero por una causa distinta: **allí era propiedad declarada; aquí es copyleft de red
elegido a propósito por un vendedor que también vende la versión alojada.** ⇒ **Para Globant la pregunta no
es «cuál es mejor» sino «cuál puedo alojar para un tercero»**, y esa pregunta **sólo la contesta el fichero
de licencia**, nunca la tabla de estrellas.

🥇 **Y el hueco de verticalización que deja este plano, dicho como encargo:** no falta un PMS ni falta un
feed. **Falta la pieza entre los dos.** `berndruecker/trip-booking-saga-java` (Apache-2.0) es la única cosa
medida esta pasada que modela **qué hacer cuando media reserva ya se confirmó y la otra media falla** — y es
exactamente el fallo que un agente autónomo produce al reservar. **Una saga de compensación delante del PMS
es más vendible que otro planificador de itinerarios**, porque hay diez de los segundos en `agents/top.md` y
**uno** de los primeros en todo el plano.

## Pasada 65 — dónde se enchufa una especificación de viaje en una vertical real (2026-12-14)

Plataformas reales, **con la licencia leída por bytes delante**, porque en esta vertical la insignia miente
en dos de las cinco filas.

| Plataforma | Repo | Licencia (bytes · `sha256₁₂`) | ★ | Rama | Qué es, y qué se puede hacer con ella |
| --- | --- | --- | --- | --- | --- |
| **Odoo** | [`odoo/odoo`](https://github.com/odoo/odoo) | 🔴 **LGPL-3.0** leída (insignia `NOASSERTION`) · 43.529 B · `abc09dad5f84` | 56.487 | **`20.0`** | El ERP sobre el que se monta agencia, *back-office* y facturación de viaje. **LGPL: el módulo propio puede quedar fuera del contagio si se enlaza, no si se deriva.** Decisión de arquitectura, no de redacción. |
| **OpenTripPlanner** | [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | 🔴 **LGPL-3.0** leída (insignia `NOASSERTION`) · 2.195 B · `c06d1c949652` | 2.801 | **`dev-2.x`** | El planificador multimodal de referencia. Consume GTFS y es el sitio natural para colgar un agente de itinerario. |
| **QloApps** | [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | 🔴 **OSL-3.0** · 10.365 B · `6cec3dc6871d` | 14.632 | **`develop`** | PMS y motor de reserva hotelera. 🔴 **OSL-3.0 NO es MIT ni Apache**: es copyleft con cláusula de red. Se despliega; no se absorbe. |
| **open-hotel-pms** | [`peeraseepat-cell/open-hotel-pms`](https://github.com/peeraseepat-cell/open-hotel-pms) | ✅ **MIT** · 1.065 B · `83373688918f` (titular **2026**) | 7 | `main` | PMS orientado a operación para hoteles independientes. **La única pieza PMS realmente permisiva del plano, y es nueva y pequeña: se adopta como semilla, no como producto.** |
| **api.woopms** | [`koisystems/api.woopms`](https://github.com/koisystems/api.woopms) | 🔴 **AGPL-3.0** (insignia) | 6 | `master` | PMS hotelero libre. **AGPL + último empuje 2023-02-01 ⇒ ni componible ni mantenido.** Fila de *no importar*. |

**Cinco filas, cinco repositorios reales, 5/5 verificadas VIVAS. Y el dato que ordena la vertical: de las
cinco plataformas de hospitalidad y movilidad con tracción, CUATRO son copyleft y la única permisiva tiene
7 estrellas.** ⇒ **En esta vertical, el precio de entrada no es técnico, es de licencia**: el camino
permisivo existe pero obliga a construir, y el camino construido obliga a desplegar separado.

### Dónde entra la especificación, en concreto

El contenedor `openapi`/`swagger` es **la frontera entre el GDS y la vertical**. Medido en el corpus de esta
pasada, **un mismo emisor sirve 31 de sus 40 APIs en `swagger: "2.0"` y 9 en `openapi: 3.x`, a la vez y desde
hace tres años y medio** (`R65-1`). Consecuencia operativa, directa y vendible: **cualquier integración
contra ese catálogo necesita DOS generadores de SDK en el mismo `build`, de forma permanente** —
`OpenAPITools/openapi-generator` los cubre ambos, que es exactamente por qué es la pieza que paga el precio.
**No es una ventana de migración: es el estado de régimen.**

🔴 **Hueco declarado:** no se ha leído ningún portal de desarrollador de emisor (Amadeus, Sabre, Travelport,
Expedia): **ningún host de proveedor resuelve desde este entorno** (`G65-1`). Todo lo de arriba sale de
bytes de repositorio o de fragmentos de búsqueda, y está marcado como tal.

## Pasada 66 (2026-12-14) — la plataforma que el plano de gemelos deja al descubierto: NINGUNA valida dos serializaciones

**Lo que se buscó.** Una plataforma vertical de viaje —PMS, GDS, motor de reservas— que **compare dos
serializaciones del mismo contrato** antes de publicarlas. **No existe, y se dice.** Lo que sí existe es
tooling genérico de API que puede hacerlo si se le pide, y ahí es donde se monta el entregable.

| Plataforma / pieza | Repo | Licencia | Qué aporta al plano de gemelos |
| --- | --- | --- | --- |
| OpenAPI Generator | [OpenAPITools/openapi-generator](https://github.com/OpenAPITools/openapi-generator) | **Apache-2.0** | Genera cliente desde UNA serialización. 🔴 **No compara dos: si se le da el fichero equivocado, genera el contrato equivocado en silencio** |
| CKAN (tema de Embratur) | [gtd-embratur/ckanext-embratur-theme](https://github.com/gtd-embratur/ckanext-embratur-theme) | **AGPL-3.0** | 🥇 **El único artefacto de PUBLICADOR de LATAM que esta pasada encontró**: el portal de datos abiertos del organismo de turismo de Brasil. 0★, pero existe y es del lado emisor |
| AirLabs OpenAPI spec | [iatacodes/airlabs-co-api-spec](https://github.com/iatacodes/airlabs-co-api-spec) | 🔴 **ninguna** | El **único** otro contrato de vuelo publicado como especificación en todo GitHub (`flight api openapi specification` = **1**). Un solo YAML, **sin gemelo** |

**Tres filas reales, y el resto es un hueco informado.** 🔴 **Se midieron `flight api openapi specification`
(= 1 repositorio en todo GitHub) y `hotel booking openapi spec` (= 2, uno de ellos un ejercicio de clase y
otro un perfil de tercero).** ⇒ **El vertical de viaje publica APIs y NO publica contratos: la plataforma que
faltaría comparar no tiene a qué aplicarse más que a un emisor, y ese emisor archivó el repositorio.**

**Lo que se vende, entonces, no es una plataforma: es una PUERTA en el `build`.** Se monta con
`openapi-generator` (Apache-2.0, con concesión de patente) más un comparador de árbol de 120 líneas
—el de esta pasada, `compose/pasada66_comparador.py`, que corre con la biblioteca estándar más PyYAML— y se
vende al **integrador**, no al emisor. El argumento es el de `R66-1`: **el co-commit no protege**, de modo que
«los dos ficheros se publican juntos» no es garantía de nada y hay que comprobarlo en cada `build`.

## Añadido 2026-12-14 (pasada 67) — las plataformas verticales, con la rama por defecto y la licencia leídas por bytes

**Tres plataformas sobre las que un estudio puede construir de verdad, verificadas esta pasada con
`git ls-remote --symref` y `cat-file`. Las tres estaban VIVAS Y EMPUJADAS EL MISMO DÍA de la medición.**

| Plataforma | Qué es | Rama por defecto **medida** | `HEAD` | Fichero de licencia | Licencia **leída** |
| --- | --- | --- | --- | --- | --- |
| [`webkul/hotelcommerce`](https://github.com/webkul/hotelcommerce) (QloApps) | Gestión hotelera y motor de reserva completo (PMS + OTA), sobre PrestaShop | 🔴 **`develop`** | 2026-12-14T20:11:06+05:30 | `LICENSE.md` | ⚠️ **Open Software License (OSL) 3.0 — RECÍPROCA, no permisiva** |
| [`odoo/odoo`](https://github.com/odoo/odoo) | ERP/CRM generalista; base habitual para operaciones de agencia y turoperador | 🔴 **`20.0`** | 2026-12-14T11:54:37+00:00 | `LICENSE` | ⚠️ **PUNTERO: *«For copyright information, please see the COPYRIGHT file»*** — el fichero no contiene la licencia |
| [`Dolibarr/dolibarr`](https://github.com/Dolibarr/dolibarr) | ERP/CRM para pyme; usado como back-office de agencia | 🔴 **`develop`** | 2026-12-14T16:48:56+01:00 | `COPYING` | **GNU General Public License** (copyleft) |

🔴🔴 **NINGUNA de las tres tiene la rama por defecto en `main` ni en `master`.** `develop`, `20.0`, `develop`.
⇒ 🔧 **Un script de ingesta que asuma `main` falla en el 100 % de la cabeza de este plano.** Esto eleva a
**cinco** los defaults no estándar que la flota lleva medidos (`odoo`=`20.0`, `bagisto`=`2.5`,
`unopim`=`3.x` desde `retail`, y ahora **`hotelcommerce`=`develop`** y **`dolibarr`=`develop`**).
**`git ls-remote --symref` resuelve esto en una llamada y sin clonar: úsese siempre antes de construir una URL `raw`.**

⚠️ **Y ninguna de las tres es MIT/Apache/BSD.** OSL-3.0 es **recíproca** y se dispara también al desplegar
como servicio; GPL es copyleft; y el `LICENSE` de Odoo **no dice qué licencia es**, es un puntero a otro
fichero — la causa de desacuerdo insignia/blob que esta flota ya tenía catalogada, confirmada aquí otra vez.
🔧 **Para un entregable de cliente: estas plataformas se INTEGRAN y se EXTIENDEN por sus puntos de extensión
documentados; no se empotran en un producto cerrado sin pasar por legal.**

### Lo que esta pasada añade por debajo de la plataforma, y es donde está el problema real

Una plataforma hotelera o un ERP de agencia **no resuelve un código IATA**: lo busca en una tabla de
referencia. Esta pasada midió esa tabla y encontró que **una copia vendorizada puede llevar 2 años y 177 días
de retraso sin que nada lo señale**, y que **128 puntos de referencia que una copia de 2024 todavía sirve
YA NO EXISTEN en el emisor** (`intel/trends.md` §499). ⇒ 🥇 **La capa que falta no es la plataforma, que
existe y está viva: es la COMPUERTA DE FRESCURA entre la plataforma y su tabla de referencia. Es barata de
construir, es el `Patrón 76`, y ninguna de estas tres plataformas la trae.**

🔧 **Receta de integración, concreta:** QloApps o Dolibarr como back-office → el dato de referencia
aeroportuario desde [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata)
(**CC-BY-4.0, atribución OBLIGATORIA y que hay que reproducir, no sólo enlazar**) →
[`alexprengere/neobase`](https://github.com/alexprengere/neobase) (**18★, Apache-2.0**) como lector, que
además admite `OPTD_POR_FILE` y `OPTD_POR_URL` para cargar en vivo en vez de la copia empotrada → y la
compuerta del `Patrón 76` en el `build`.

**Todo lo de esta sección está leído de bytes de repositorio o de fragmentos de búsqueda, y está marcado como
tal. Cero código de terceros ejecutado — 28.ª pasada consecutiva.**

## Añadido 2026-12-14 (pasada 68) — dónde se enchufa la compuerta de identidad en una plataforma real

**El hallazgo de esta pasada no cambia la lista de plataformas del vertical: cambia DÓNDE se pone el
control.** `R68-1` midió que la asimetría entre altas y bajas **no es una propiedad del emisor sino del
PREDICADO del consumidor**, y `R68-2` que el identificador legible del padrón aeroportuario de referencia
**se reutiliza** sobre aeropuertos distintos. Las dos cosas se pagan dentro de una plataforma, no en el script
de ingesta.

| Plataforma | Licencia | Dónde entra el dato aeroportuario | Qué rompe si la clave se reutiliza |
| --- | --- | --- | --- |
| [`odoo/odoo`](https://github.com/odoo/odoo) (rama por defecto **`20.0`**) | LGPL-3.0 (núcleo) | Maestro de ubicaciones / logística de viaje | Un maestro con `ident` como clave natural **enlaza pedidos históricos al aeropuerto equivocado** |
| [`Dolibarr/dolibarr`](https://github.com/Dolibarr/dolibarr) (rama **`develop`**) | GPL-3.0 | Ficha de proveedor y de destino en agencia | Informes por destino **cambian de sujeto** sin que cambie ninguna fila |
| [`webkul/hotelcommerce`](https://github.com/webkul/hotelcommerce) (rama **`develop`**) | OSL-3.0 | Traslados y aeropuerto de referencia del hotel | El campo *«aeropuerto más cercano»* **apunta a otro sitio** tras un refresco |
| [`trep/opentrep`](https://github.com/trep/opentrep) | **LGPL-2.1** (`COPYING`, 26.489 B, leída por bytes esta pasada) | Resolución de topónimo a código de aeropuerto | El índice de búsqueda **devuelve el aeropuerto nuevo para la consulta vieja** |

🔴 **Cuatro plataformas, cuatro ramas por defecto, y NINGUNA de las tres primeras está en `main` ni en
`master`** (`20.0`, `develop`, `develop`). Heredado y reconfirmado: un script de ingesta que asuma `main`
falla en la cabeza de este plano. `git ls-remote --symref` lo resuelve sin clonar.

**Dónde va el control, en una frase: en la CARGA, no en el informe.** El padrón entra en una plataforma como
tabla maestra, y toda la lógica de negocio cuelga de su clave. Si la clave es `ident`, el día que el emisor la
reasigna **no falla nada**: el `JOIN` sigue resolviendo, el recuento de filas no se mueve y el informe sale.
🥇 **Por eso el control tiene que estar en la carga y tiene que mirar la columna `id`, que es la única que
delata el cambio — y que es exactamente la columna que
[`datasets/airport-codes`](https://github.com/datasets/airport-codes) elimina de su salida por diseño
declarado.** Quien se alimente de ese derivado **no puede detectar esto nunca**, ni él ni nadie aguas abajo.

🔧 **El encargo, nombrado como se vende:** *compuerta de identidad del dato de referencia en la carga de la
plataforma* — `Patrón 77` de `compose/patterns.md`. No es un ETL: es **una aserción sobre la identidad de la
entidad** que se ejecuta antes de que el maestro se actualice, y que separa cuatro sucesos que hoy llegan
mezclados: alta, baja, **re-clave** y **reutilización de clave**. Se vende al responsable del maestro de
datos y al arquitecto de la plataforma, **no al equipo de producto**, y es la continuación natural del
encargo de frescura de la pasada 67 (`Patrón 76`): aquél fechaba la copia, éste **verifica que la entidad
sigue siendo la misma entidad**.

⚠️ **Y la salvedad honesta, que va delante del cliente y no detrás:** este plano no tiene plataforma vertical
de viaje que traiga la compuerta hecha. Las cuatro de arriba traen el hueco donde ponerla. **La base empírica
es de UN emisor y SEIS consumidores medidos, y se dice así.**

## Plataformas verticales — addendum de la pasada 69 (2026-12-14)

**Sistemas reales, personalizables, con IA encima — y su licencia leída, no supuesta.**

| Plataforma | Repo | ★ | Licencia | Qué cubre en viaje | ¿Base para un encargo? |
| --- | --- | --- | --- | --- | --- |
| **QloApps** | [`qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **14.633** | **OSL-3.0** (insignia) | PMS + motor de reserva hotelera completo | ⚠️ **OSL-3.0 no es MIT/Apache**: copyleft con cláusula de red. **Léase el blob antes de prometer** |
| **Odoo** | [`odoo/odoo`](https://github.com/odoo/odoo) | — | LGPL-3.0 (núcleo) | ERP/CRM para la agencia: reservas, pagos, proveedores | ✅ el patrón ERP del vertical; rama por defecto **`20.0`** |
| **Dolibarr** | [`Dolibarr/dolibarr`](https://github.com/Dolibarr/dolibarr) | — | GPL-3.0 (insignia) | ERP/CRM de PyME: operadores y receptivos pequeños | ⚠️ GPL-3.0; rama **`develop`** |
| **OpenTripPlanner** | [`OpenTripPlanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | **2.802** | 🔴 **LGPL-3.0 leída por bytes** (insignia: `NOASSERTION`) | planificación multimodal puerta a puerta | ⚠️ enlazable sin liberar; **modificar el motor sí obliga** |
| **Navitia** | [`hove-io/navitia`](https://github.com/hove-io/navitia) | — | no leída | API de transporte público e itinerarios | ⚠️ **licencia sin leer, no se afirma nada** |
| **Mobility Database** | [`MobilityData/mobility-database-catalogs`](https://github.com/MobilityData/mobility-database-catalogs) | **356** | **Apache-2.0** | catálogo de fuentes GTFS/GBFS por operador | ✅ **el más limpio del lote: Apache-2.0, patente expresa** |

🔴 **El dato que cambia una recomendación: de las 6 plataformas de arriba, CERO son MIT y sólo UNA es
Apache-2.0.** El vertical de viaje abierto es **copyleft por defecto** (OSL-3.0, LGPL-3.0, GPL-3.0, AGPL) —
exactamente al revés que el tier de agentes, donde **4 de 5 son MIT**. 🥇 **Para un encargo esto se traduce en
una regla simple: la INTELIGENCIA se puede importar, la PLATAFORMA hay que enlazarla o comprarla.**

### `G69-1` — el hueco de licencia que esta pasada NO cerró

**De las 6 filas, sólo 2 traen blob leído por bytes** (`OpenTripPlanner` 2.195 B / `c06d1c949652` y, fuera de
esta tabla, `MobilityData/gbfs` 19.467 B / `e6bc9e9c4747`). Las otras 4 van **con su insignia y así se
marcan**. 🔧 **Pendiente explícito para la pasada 70: leer el blob de `QloApps` (OSL-3.0 es la insignia más
inusual del vertical y nadie de esta flota la ha verificado nunca) y el de `navitia`.**

### El padrón de sistemas como producto en sí mismo

`MobilityData/gbfs:systems.csv` **es** una vertical lista para usar: **1.289 operadores de micromovilidad en
48 países**, con URL de auto-descubrimiento, versiones soportadas y tipo de autenticación por operador, bajo
**CC-BY 3.0**. Columnas literales:
`Country Code,Name,Location,System ID,URL,Auto-Discovery URL,Supported Versions,Authentication Info URL,Authentication Type,Authentication Parameter Name`.

| Para qué sirve, concretamente | Cómo se lee |
| --- | --- |
| saber si una ciudad tiene micromovilidad abierta antes de prometerle un piloto | filtrar `Country Code` + `Location` |
| saber si hace falta negociar credenciales | `Authentication Type` no vacío |
| saber a qué versión hay que programar | `Supported Versions` (coexisten `1.1`, `2.3` y `3.0` en una misma fila) |
| atribuir correctamente | 🔴 **CC-BY 3.0 EXIGE atribución — y nombrar a `MobilityData`, no a `NABSA`** |

⚠️ **La columna `Supported Versions` trae valores múltiples en una sola celda** (`1.1 ; 2.3 ; 3.0`): quien la
cargue como enum simple pierde datos. **Es un campo multivalor separado por `;`, no una versión.**

**Cero código de terceros ejecutado al medir todo esto — 29.ª pasada consecutiva, y es POLÍTICA, no suerte:
el único canal usado para leer bytes fue `git clone --filter=blob:none --no-checkout` + `ls-tree` +
`cat-file`, que lee sin ejecutar nada.**

## Plataformas verticales — addendum de la pasada 70 (2026-12-14)

> 🔴 **MARCA DE RETRACTACIÓN — pasada 124 (`124-P1`).** Este bloque recomienda **el módulo**
> como sitio de la extensión de QloApps. **`Patrón 233` invalidó la premisa y `Receta P123-1`
> la reemplaza:** el motor de reserva (`modules/hotelreservationsystem`) se entrega bajo un
> **EULA comercial de Webkul Software Pvt. Ltd. que prohíbe las obras derivadas**, no bajo la
> AFL-3.0 que este fichero publica. **Léase con `Receta P123-1` al lado.**

**El encargo del KB pide «plataformas reales que se puedan personalizar con IA encima, como Odoo para ERP».
Esta pasada mide si el vertical de viaje tiene su Odoo. La respuesta es matizada y la cifra es dura.**

| Plataforma | ★ | Licencia | Rama por defecto | Qué cubre | ¿Se puede embeber en un entregable? |
| --- | --- | --- | --- | --- | --- |
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **14.634** | 🔴 **OSL-3.0** | ⚠️ `develop` | gestión hotelera y motor de reservas completo, sobre la base de PrestaShop | **No. OSL-3.0 es copyleft y con cláusula de red** ⇒ se despliega y se extiende, no se incorpora |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | **136** | ✅ **Apache-2.0** — blob `license.txt` **11.358 B / `cfc7749b96f6`** | ⚠️ `develop` | PMS hotelero sin cuota de licencia ni precio por habitación; empuje **2026-12-14** | 🥇 **Sí. Es la ÚNICA plataforma vertical permisiva y VIVA del censo** |
| [`modalityone/modality`](https://github.com/modalityone/modality) | **32** | ✅ **Apache-2.0** | `main` | sistema de reservas orientado a hostelería, en Java | Sí, pero ⚠️ último empuje **2026-02-02** |
| [`globcomqatar/hospitality_pms`](https://github.com/globcomqatar/hospitality_pms) | **3** | ✅ **MIT** | ⚠️ **`version-16`** | 🥇 **PMS hotelero COMO APP DE FRAPPE/ERPNext v16**, con frontal Vue 3 | Sí — **y es el análogo exacto de «Odoo para ERP»: no es una plataforma nueva, es un módulo sobre un ERP abierto** |
| [`BeWelcome/rox`](https://github.com/BeWelcome/rox) | **227** | 🔴 **GPL-2.0** | ⚠️ `develop` | comunidad de alojamiento entre viajeros; empuje **2026-12-14** | No se embebe |
| [`peeraseepat-cell/open-hotel-pms`](https://github.com/peeraseepat-cell/open-hotel-pms) | **7** | ✅ **MIT** | `main` | PMS «operations-first» para hoteles independientes (Next.js + Supabase) | Sí, pero es temprano |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | **457** | 🔴 **AGPL-3.0** | ⚠️ `dev` | la plataforma de movilidad de referencia en EMEA | No se embebe; **se enlaza como servicio** |

🔴🔴 **EL DATO DURO DEL CENSO, Y HAY QUE DECIRLO ASÍ: en el token `hotel property management system` (366
repositorios) la cabeza es QloApps con 14.634★ y LA SEGUNDA TIENE 50★.** Tres órdenes de magnitud de caída en
una sola posición. En `travel agency management system` (**770 repositorios**) **la cabeza entera está en 50★ y
son trabajos de asignatura**. 🥇 **Conclusión que un cliente puede usar: el vertical de viaje NO tiene su Odoo.
Tiene un PrestaShop hotelero con licencia que no sirve para embeber, y un desierto detrás.**

🥇 **Y la salida que el censo sí ofrece, que es la respuesta correcta al encargo:** `globcomqatar/hospitality_pms`
(**MIT**) demuestra el camino real — **no construir la plataforma, construir el MÓDULO VERTICAL SOBRE UN ERP
ABIERTO YA MADURO** (Frappe/ERPNext, igual que Odoo en otros verticales). **Globant no necesita un PMS; necesita
el módulo de hospitalidad y la capa agéntica encima de un ERP que ya existe, con licencia que ya permite
embeber.** `Kamra-PMS` (Apache-2.0, 136★, activo hoy) es la alternativa si el cliente quiere producto y no
módulo.

🔧 **Dónde se enchufa la compuerta de tipo de esta pasada en una plataforma real.** Cualquiera de las de arriba
que ingiera un feed externo —disponibilidad de canal, horario de transporte, posición de vehículo— tiene el
mismo punto único de fallo que midió el plano ADS-B: **un campo numérico que a veces trae una palabra.** En
Frappe/ERPNext ese punto es el *hook* de validación del DocType; en `Kamra-PMS`, el serializador de entrada.
**Es una función, no un proyecto, y es donde va el Patrón 81.**

⚠️ **Hueco declarado:** de las 7 plataformas, sólo **2** traen blob de licencia leído por bytes
(`Kamra-PMS` y las insignias MIT se publican como insignia). **Siete de las 37 URL de esta pasada no usan
`main` ni `master`, y cinco de esas siete están en esta tabla** — es la tabla con más riesgo de script de
clonado roto de todo el KB.

## Plataformas verticales — addendum de la pasada 71 (2026-12-14) — lo que se puede LEVANTAR en meteorología aeronáutica

**Criterio de esta sección, el de siempre: una plataforma es algo que se despliega y se personaliza, no una
biblioteca.** En este plano hay cuatro cosas desplegables y conviene saber cuál es cuál **antes** de prometer
nada, porque dos de ellas son el traductor de un formato obligatorio y una de ellas es GPL.

| Qué es | Repo | Licencia (blob leído) | Se despliega como | Veredicto para un encargo |
| --- | --- | --- | --- | --- |
| **API REST de meteorología aeronáutica, auto-hospedable** | [avwx-rest/avwx-api](https://github.com/avwx-rest/avwx-api) | **MIT** (1.080 B / `84b52bd590cf`) | servicio HTTP sobre `avwx-engine` | 🥇 **El punto de partida.** MIT de arriba abajo (motor + API), y el cliente se queda con su propio endpoint en vez de depender de una agencia extranjera |
| **Validador de IWXXM** | [iblsoft/iwxxm-validator](https://github.com/iblsoft/iwxxm-validator) | **Apache-2.0** (11.358 B / `cfc7749b96f6`) | job de validación XSLT/Schematron | ✅ **Embebible.** Es lo que se pone en la puerta de ingesta si el cliente RECIBE IWXXM de un proveedor |
| **Traductor TAC→IWXXM de referencia** | [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | 🔴 **GPL-3.0** (32.473 B / `1b3782ccad7b`) | **proceso batch en contenedor propio** | ⚠️ **Sólo fuera del producto.** Entra TAC, sale IWXXM, el producto consume el resultado — nunca enlazado dentro del servicio que se vende |
| **Traductor TAC→IWXXM embebible** | [moryakovdv/iwxxmConverter](https://github.com/moryakovdv/iwxxmConverter) | **Apache-2.0** (9.158 B / `7406c86c7a8e`) | biblioteca Java / servicio JAXB | ✅ **La alternativa permisiva a GIFTs** cuando el cliente necesita la conversión DENTRO del producto |
| **Esquemas normativos IWXXM** | [wmo-im/iwxxm](https://github.com/wmo-im/iwxxm) | 🔴 **SIN CONCESIÓN — 0 de 32 rutas, verificado por fichero propio en la 145** (rama por defecto `master`) | artefactos de datos que se vendorizan | 🔴 **Y son los que la norma OBLIGA a usar.** Sin permiso expreso: se leen para entender el modelo, no se redistribuyen en un entregable |
| **Tablas BUFR4** | [wmo-im/BUFR4](https://github.com/wmo-im/BUFR4) | ✅ **MIT** — `master/LICENSE.md`, **1.083 B leídos en la 145**, *«The MIT License (MIT) Copyright © 2020-2024»* | artefactos de datos que se vendorizan | ✅ Usable y redistribuible. **Fila propia desde la 145: el `MIT (1.083 B)` que la celda vieja publicaba era SUYO, no de IWXXM** (`144-D3` cerrado con los dos blobs leídos por separado) |

🔴 **EL CERO QUE HAY QUE DECIR, y es el mismo patrón que esta KB ya documentó en asistencia en viaje y en
categorización hotelera: NO EXISTE PLATAFORMA ABIERTA DE METEOROLOGÍA AERONÁUTICA.** No hay un «Odoo del
OPMET». Hay analizadores (bibliotecas), traductores (batch), un validador y una API de un solo autor. Las cinco
aplicaciones que consumen IWXXM en todo GitHub **suman cero estrellas**. Quien prometa «una plataforma abierta
que personalizamos» en este plano está prometiendo un desarrollo a medida con otro nombre.

🥇 **La regla de esta KB se vuelve a cumplir, por enésima vez y conviene decirlo en la sala: la INTELIGENCIA se
importa (MIT, analizadores, validadores), la PLATAFORMA hay que construirla o enlazarla.** Lo específico de
este plano es que **el traductor del formato obligatorio es GPL-3.0**, así que la frontera de licencia y la
frontera de arquitectura **coinciden**: el batch de conversión vive en su propio contenedor por las dos
razones a la vez, y eso hace la decisión fácil de defender ante el cliente.

## Añadido pasada 72 (2026-12-14) — las plataformas de dato oficial que se pueden personalizar con IA encima

**El criterio de este fichero no cambia:** sistemas reales, desplegables, que admiten una capa de IA encima
—como Odoo en ERP u OpenMRS en salud—. Lo que esta pasada añade es la capa de **dato estadístico oficial**, que
es la que sostiene cualquier producto de *insight* de turismo.

| Plataforma | Qué es | Licencia | Personalizable con IA encima | Región de su emisor |
| --- | --- | --- | --- | --- |
| [`amattioc/SDMX`](https://github.com/amattioc/SDMX) | conectores SDMX para Excel, R, SAS, Matlab y Python: la capa de integración que ya usan oficinas estadísticas | **EUPL-1.2** (blob leído, 13.826 B) | sí — es el adaptador sobre el que montar el agente | EMEA |
| [`ondata/opensdmx`](https://github.com/ondata/opensdmx) | CLI y librería para **cualquier** API SDMX 2.1; **ya trae `skills/sdmx-explorer/SKILL.md`** | **MIT** (blob leído, 1.070 B) | 🥇 sí, y el trabajo de *skill* está empezado | EMEA |
| [`epam/statgpt`](https://github.com/epam/statgpt) + [`epam/statgpt-backend`](https://github.com/epam/statgpt-backend) | plataforma de pregunta en lenguaje natural sobre catálogos estadísticos, con backend separado | **MIT** (blob leído, 1.068 B) | sí — es el producto, no la pieza | Global |
| [`es-ine/mcp`](https://github.com/es-ine/mcp) | servidor MCP **oficial** del INE español | **EUPL-1.2** (blob leído, 14.167 B) | sí, y con firma de agencia detrás | EMEA |
| [`eurostat/eurostat-map`](https://github.com/eurostat/eurostat-map) | la librería de mapas coropléticos de Eurostat, con ejemplos de turismo incluidos | **EUPL-1.2** (blob leído, 14.146 B) | sí — es la capa de presentación del dato regulado | EMEA |
| [`unicef-drp/unicefData`](https://github.com/unicef-drp/unicefData) | plataforma de dato abierto y analítica de UNICEF | **MIT** (blob leído, 1.087 B) | sí | Global |

**6 plataformas, 6 vivas, 6 con blob de licencia leído por bytes — ninguna fila de ejemplo, ninguna cabecera
como dato.**

⚠️ **Lo que NO hay, y conviene decirlo antes de que un comercial lo prometa:** no existe en este plano un
equivalente de Odoo —un sistema vertical completo de estadística de turismo, instalable y personalizable—.
**Lo que hay son adaptadores y visores.** El sistema que falta no es un repositorio: es el que convierte
`tour_occ_nin` en una pregunta de negocio, y **esa pieza se construye, no se instala.**

🔴 **Y una advertencia de licencia que decide arquitecturas:** **EUPL-1.2 es copyleft débil con cláusula de
compatibilidad**, no una permisiva. Tres de las seis plataformas de esta tabla la llevan, y son justo las
institucionales. **Se puede construir encima, pero el régimen no es el de MIT y la decisión debe tomarse a
sabiendas, no por inercia.** Para una entrega donde el cliente exige permisiva pura, las candidatas son
`ondata/opensdmx` (MIT), `epam/statgpt` (MIT) y `unicef-drp/unicefData` (MIT) — y ninguna de las tres la firma
una agencia.

## Pasada 73 (2026-12-14) — plataformas reales de dato vial sobre las que se puede poner IA encima

El equivalente de Odoo en este plano no es un ERP: es **el servicio nacional de dato de tráfico**. Tres son
customizables de verdad, y una no lo es aunque lo parezca.

| Plataforma | Qué es, en producción | Licencia (leída por bytes) | Qué se le pone encima |
| --- | --- | --- | --- |
| [`tmfg/digitraffic-road`](https://github.com/tmfg/digitraffic-road) — **Digitraffic** (Fintraffic, Finlandia) | el **servicio nacional finlandés de dato vial**: incidentes, obras, meteorología de calzada, aforos, cámaras. **5.083 commits**, último el 2026-12-11 | **EUPL-1.2**, 13.827 B / `6fc9e709ccbf` | es la referencia de arquitectura de NAP completa que existe en abierto. **Aviso: EUPL es copyleft con cláusula de compatibilidad** — se despliega y se extiende, pero una derivada se publica; conviene decidirlo antes, no después |
| [`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) — **WZDx** (USDOT) | la **especificación** de intercambio de datos de obras, publicada como repositorio, **113★**, 1.605 commits | **CC0-1.0**, 7.048 B / `a2010f343487` | 🥇 **dominio público: se puede copiar el esquema dentro de un producto cerrado sin obligación alguna.** Es la base más libre del vertical |
| [`tomtom-international/openlr`](https://github.com/tomtom-international/openlr) — **OpenLR** | referenciación dinámica de localización: traduce «este incidente, en este tramo» entre mapas distintos | **Apache-2.0**, 11.965 B / `1b331f36b0db` | la pieza sin la que un *feed* DATEX II no se cruza con el mapa del cliente. Se integra como biblioteca, con patente expresamente licenciada |
| [`DATEX-II-EU/datexiimodel`](https://github.com/DATEX-II-EU/datexiimodel) | el **modelo UML oficial** del estándar | 🔴 **SIN FICHERO DE LICENCIA — 0 de 32 rutas** (rama por defecto `main`, re-verificado en la 145 con fichero propio) | ⚠️ **no es una plataforma: es un documento sin permiso expreso.** Se lee para entender el modelo; lo que se consume son los XSD que publica cada NAP |
| [`DATEX-II-EU/Extensions`](https://github.com/DATEX-II-EU/Extensions) | las **extensiones oficiales** del estándar, fila propia desde la 145 | 🔴 **SIN FICHERO DE LICENCIA — 0 de 32 rutas** (rama por defecto `main`) | ⚠️ Mismo veredicto que el modelo, y ahora con sujeto propio: **la ausencia es de LOS DOS, medida por separado** |

### El hueco de plataforma que esta pasada midió y no va a rellenar con relleno

🔴 **No existe un ERP/CRM de viaje bajo MIT o Apache-2.0.** Se buscó explícitamente
(`open source platform travel ERP CRM MIT Apache`) y lo que hay es: **Icaro** (agencias de viaje y
turoperadores: reservas, pagos, documentación, proveedores) bajo **GPL-2.0**; **TravelCRM** (CRM en Pyramid
para agencias) **sin licencia acreditada en la fuente**; y los generalistas **Odoo** y **Dolibarr**, que no
traen módulo de viaje. **Fuente secundaria (búsqueda web), no verificada por bytes: se etiqueta como tal y no
se promueve a fila de dato.** La recomendación honesta para un estudio es la de siempre en este vertical:
**base permisiva generalista + módulo de dominio propio**, nunca un *fork* de GPL-2.0 en un producto que el
cliente quiere cerrar.

## Añadido pasada 74 (2026-12-16) — plataformas sobre las que SÍ se puede montar una capa agéntica de viaje

**Verificadas el 2026-12-16** por `repo:` y licencia **leída por bytes**.

| Plataforma | Repo | Licencia (**por bytes**) | ★ | Último push | Qué es y cómo se le pone IA encima |
| --- | --- | --- | --- | --- | --- |
| **QloApps** | https://github.com/Qloapps/QloApps | **OSL-3.0** | 14.643 | 2026-12-15 | PMS + motor de reserva hotelera completo. Es el **«Odoo del hotel»**: el único turnkey de este dominio con masa real |
| **OpenTripPlanner** | https://github.com/opentripplanner/OpenTripPlanner | **LGPL-3.0** ⚠️ insignia `NOASSERTION` | 2.803 | 2026-12-16 | planificador multimodal de viaje (GTFS + NeTEx) |
| **OpenFlights** | https://github.com/jpatokal/openflights | **AGPL-3.0** | 1.687 | 2026-12-03 | base de aeropuertos/rutas + app de seguimiento de vuelos |
| **Valhalla** | https://github.com/valhalla/valhalla | **MIT** (en `COPYING`) | 6.566 | 2026-12-14 | motor de ruta embebible — la pieza que SÍ entra en producto cerrado |
| **OSRM** | https://github.com/Project-OSRM/osrm-backend | **BSD-2-Clause** | 8.300 | 2026-12-16 | idem, con el perfil de licencia más limpio de la lista |

### 🔴 La forma de licencia de esta capa, y por qué decide la propuesta antes que la arquitectura

**El turnkey es COPYLEFT y el componente es PERMISIVO. Sin excepción en esta tabla.** Las tres plataformas
que un cliente reconocería como «el producto» —QloApps (**OSL-3.0**), OpenTripPlanner (**LGPL**), OpenFlights
(**AGPL-3.0**)— son las tres copyleft; las dos piezas permisivas (**Valhalla**, **OSRM**) son motores que no
son producto de nadie. **Es la misma forma que `media` midió en su capa de plataforma y la que `healthcare`
midió en la suya: el patrón se confirma en una TERCERA industria.**

📌 **Qué significa para un encargo, dicho sin rodeos:**
- **AGPL-3.0 (OpenFlights) servido por red activa la cláusula de red**: si el producto del cliente lo expone
  como servicio, **el código del servicio se debe ofrecer**. Para un OTA de marca blanca eso **no es
  negociable**: o se aísla tras una frontera de proceso que no sea «obra derivada», o se sustituye el dato
  (`opentraveldata`, CC-BY-4.0 según su README, es el reemplazo natural **y su permiso sólo vive en la prosa**).
- **OSL-3.0 (QloApps)** es copyleft *fuerte* con cláusula de patentes y **activación por despliegue externo**
  — se parece más a AGPL que a LGPL. **Personalizarlo para un cliente es seguro; convertirlo en producto
  SaaS propietario no lo es.**
- **LGPL (OpenTripPlanner)** permite **enlace dinámico** desde código cerrado: es el único copyleft de la
  tabla con el que se puede construir un producto cerrado **si y sólo si** se respeta el enlace y se permite
  la sustitución de la biblioteca. ⚠️ **Y la insignia de la API decía `NOASSERTION` — un equipo que confíe en
  la insignia construiría sobre OTP creyéndolo sin licencia, que es el peor de los dos errores posibles.**

⚠️ **Hueco declarado, con su denominador:** **ninguna de las 5 plataformas es de origen LATAM o APAC**
(0 de 5, unidad = plataformas). No se afirma que no existan: se afirma que **este censo, por estos canales,
no las encontró**, y el control intra-región que sí disparó está en `intel/market.md` de esta misma pasada.

---

## Añadido pasada 75 (2026-12-17) — las dos plataformas hoteleras reales, y la mejor licenciada tiene la licencia MODIFICADA

**Denominador declarado:** 5 plataformas verticales candidatas salidas de `WebSearch`; **1 no existe**
(`minical/minical`, ambas puertas de acuerdo) y no se escribe; **2 quedan verificadas por bytes** y se
publican; 2 (`Kamra-PMS`, `jomres`) se nombran sin fila porque no se les leyó el fichero esta pasada —
**ausencia de medición, no medición de ausencia**.

| Plataforma | Repo | Licencia **leída por bytes** | ★ | Último push | Qué es y qué permite encima |
| --- | --- | --- | --- | --- | --- |
| **QloApps** | [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | **OSL-3.0** (10.365 B `6cec3dc6871d`, leído) | **14.647** | 2026-12-15 | PMS + motor de reserva + web, sobre PrestaShop. **El Odoo de la hostelería**: vivo, enorme y con push de anteayer |
| **HAIP** | [TelivityAI/haip](https://github.com/TelivityAI/haip) | ⚠️ **Apache-2.0 MODIFICADA** (10.760 B → 9.516 B `d6c3cc1b0692`) | 67 | 2026-11-30 | PMS autoalojado: reservas, facturación y motor directo. **El único Apache del conjunto** |

### 🔴🔴 HALLAZGO — EL ACTIVO MÁS ATRACTIVO DEL CONJUNTO ES EL QUE PEOR SOSTIENE SU PROPIA LICENCIA

`TelivityAI/haip` es, sobre el papel, **exactamente** lo que un encargo de hostelería quiere: PMS autoalojado,
Apache-2.0, mantenido (push 2026-11-30). **Leído por bytes, su fichero no es Apache-2.0 canónico.**
Normaliza a **9.516 B** contra los **10.041 B** del canónico: **525 B de menos**. Diferencia alineada palabra a
palabra contra el canónico de `Docuneering`: **1.472 palabras contra 1.554, similitud 0,9709, y exactamente
4 regiones divergentes**:

| # | región | canónico | `haip` | lectura |
| --- | --- | --- | --- | --- |
| 1 | §1 Definiciones | «submitted to Licensor» | «submitted to **the** Licensor» | cosmética |
| 2 | §1 Definiciones | (sin artículo) | «**the**» | cosmética |
| 3 | texto operativo | «**those**» | «**any**» | ⚠️ **una palabra, en texto OPERATIVO** |
| 4 | **APÉNDICE COMPLETO** | «APPENDIX: How to apply the Apache License…» | **AUSENTE** | **82 palabras / 525 B** |

🟢 **Veredicto honesto, y es mayormente bueno:** el apéndice ausente **no altera los términos** —es la plantilla
de «cómo aplicar esta licencia a tu obra»— y replica exactamente el patrón que `healthcare` c44 midió en
`rayc0/iddsi-open` (**983 B de menos = apéndice ausente, términos intactos**). Con 0,9709 de similitud,
**`haip` es Apache-2.0 en sustancia y así se debe presupuestar.**

🔴 **Y la reserva, que se publica igual de fuerte:** la sustitución **`those` → `any`** no está en el apéndice
sino en el cuerpo operativo, y en Apache-2.0 el cuantificador `those` es el que **ACOTA** la concesión de
patentes a las reivindicaciones necesariamente infringidas. Cambiarlo por `any` **ensancha** lo concedido.
📌 **No es un defecto para el adoptante —un grant más ancho le favorece— pero convierte el fichero en una
licencia NO ESTÁNDAR, y eso sí importa: un adoptante corporativo no puede marcar la casilla «Apache-2.0» en su
inventario de terceros sin que alguien lea esas cuatro regiones.** ⇒ **Recomendación concreta: usable, con
revisión de letrado de UNA PÁGINA, no de tres meses. Se declara que NO se pidió esa revisión en esta pasada.**

⚠️ **QloApps es OSL-3.0 y eso NO es permisivo.** Los 14.647★ lo hacen el activo más tentador de la vertical y
la licencia es **recíproca**: OSL-3.0 obliga a liberar las modificaciones **y** tiene cláusula de uso en red
(§5, *External Deployment*), que es más agresiva que la GPL clásica para un SaaS. 📌 **Para un encargo de OTA o
cadena hotelera en SaaS, OSL-3.0 es, en la práctica, la licencia MÁS restrictiva del conjunto de esta KB —
más que la AGPL en percepción corporativa, por ser mucho menos conocida y por tanto más difícil de aprobar en
un comité de arquitectura.** Las fuentes web la daban por «disputada / requiere revisión»; **los bytes la
resuelven: es OSL-3.0, sin ambigüedad.**

## Añadido pasada 76 (2026-12-17) — las plataformas marítimas reales, y la mejor licenciada es la que el regulador NO publica

**Criterio de esta tabla, igual que en la 75:** plataforma **real y personalizable**, licencia **leída por
bytes**, y **clase de publicador declarada** — porque en este plano la clase decide si se puede construir.

| Plataforma | Repo | Licencia (por bytes) | ★ | Sobre qué se le pone IA encima | Clase |
|---|---|---|---|---|---|
| **Signal K Server** | [SignalK/signalk-server](https://github.com/SignalK/signalk-server) | **Apache-2.0** (`LICENSE` 10.172 B → 9.129 B, **sin apéndice**) | 454 | **Es** el bus de datos del buque: árbol JSON + REST + WebSocket sobre NMEA/AIS/GPS. **La mejor base permisiva del plano y la única con ecosistema de plugins** | comunidad |
| **OpenCPN** | [OpenCPN/OpenCPN](https://github.com/OpenCPN/OpenCPN) | `GPL-2.0` (API) — ⚠️ **`UNRESOLVED`**: 404 en 3 rutas, cuatro locus no recorridos | 1.535 | Chartplotter de escritorio con plugins. **Copyleft: condiciona el producto, no sólo el módulo** | comunidad |
| **AIS-catcher** | [jvde-github/AIS-catcher](https://github.com/jvde-github/AIS-catcher) | **GPL-3.0** (35.149 B) | 829 | La captación: SDR → AIVDM → red. **Tiene sistema de plugins propio** (`AIS-Catcher-PLUGINS`, sin licencia) | **C3** |
| **aisstream.io** | [aisstream/aisstream](https://github.com/aisstream/aisstream) | ⛔ **SIN CONCESIÓN EN 4 LOCUS** | 238 | Feed global por websocket. ⚠️ **Integrable por API, NO reutilizable como código** | **C2** 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) |
| **AIShub** | [mplattu/aishub-collector](https://github.com/mplattu/aishub-collector) | **MIT** (1.068 B → **1.032 B / `7c9b48b52dec`**) | 13 | Red cooperativa de receptores: **se aporta cobertura y se recibe el agregado**. El recolector a MySQL es MIT | **C2/C3** |

### 🔴 LA FORMA DE LICENCIA DE ESTA CAPA, Y POR QUÉ DECIDE LA PROPUESTA

**Las dos piezas de más estrellas del plano (OpenCPN 1.535★ GPL-2.0 y AIS-catcher 829★ GPL-3.0) son
copyleft, y la única base permisiva con ecosistema **medida al 2026-11-21** (Signal K, Apache-2.0) tenía 454★ — tres veces menos.**
⇒ 📌 **El camino que elige un estudio que ordena por estrellas es el que le obliga a abrir su producto. La
recomendación es EXPLÍCITA: Signal K como bus + `libais`/`libaisdemod` como decodificación, y AIS-catcher
SÓLO como proceso separado detrás de una frontera de red, nunca enlazado.** La receta está en `P76-1`.

🥇 **Y la asimetría real de esta capa: no hay ni una plataforma publicada por un regulador marítimo.** El dato
oficial de Rijkswaterstaat existe y es consumible, pero **se sirve sin CORS**, de modo que la única forma de
usarlo en navegador es el **relé que un particular escribió y mantiene**
(`EyeVisionsNL/AIS-catcher-VTS-rijnmond-blok-layer`). **Eso es coste de integración transferido del Estado al
aficionado, y es exactamente el hueco que un estudio puede cotizar.**

## Añadido pasada 77 (2026-12-18) — no hay Odoo de esto, y la plataforma vertical más grande del viaje **no es permisiva**

### Para la monitorización de señal: TIER C VACÍO, y medido

🔴 **No existe ningún «Odoo / OpenMRS / Moodle» de la monitorización de señal de transporte.** Medido: `acars`
**378** repos con **máximo 384★**; `tetra` **6.510** con **máximo del plano 220★**; `vdl2` **26** con
**máximo 1★**; **`org:etsi` = 1 repositorio**. **No hay plataforma, no hay cadencia de *release*, no hay
*marketplace*.** Lo que hay son **componentes de un solo propósito** que se componen a mano — y por eso las
recetas de `compose/patterns.md` son recetas de **integración**, no de personalización.

### Para alojamiento, lo que sí existe — con la licencia LEÍDA, que cambia la conclusión

| Plataforma | Licencia **leída por bytes** | ★ | Último *push* | Veredicto para un estudio |
|---|---|---|---|---|
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | 🔴 **OSL-3.0** — *«Open Software License ("OSL") v. 3.0»*, `LICENSE.md` 10.365 B / `6cec3dc6871d`, **título leído** | **14.650** | **2026-12-15** | **El PMS hotelero abierto más grande que existe, y está VIVO.** 🔴 **Pero OSL-3.0 NO es MIT/Apache/BSD: es copyleft fuerte con cláusula de uso en red. Queda FUERA del conjunto sobre el que Globant puede construir sin más.** *(Mi lector devolvió `DESCONOCIDA` en vez de adivinar: la familia OSL no está en su vocabulario de 7, y **ése es el fallo correcto**)* |
| [`mehedijaman/hotelio`](https://github.com/mehedijaman/hotelio) | **MIT** (`LICENSE` 1.069 B / `64fbada4f35f`) | 45 | **2023-09-26** | Permisivo de verdad, **pero sin *push* desde hace más de 3 años**. Sirve de referencia de modelo de datos, no de cimiento |
| **HAIP** *(SourceForge, Apache-2.0 según su ficha)* | ⚠️ **no leída por bytes: no está en GitHub** | — | — | **Declarado y no verificado.** Único candidato Apache localizado; **no se publica como hallazgo firme** |
| **HotelDruid** *(SourceForge, AGPL según su ficha)* | ⚠️ **no leída por bytes** | — | — | Igual: ficha, no bytes |

⚠️ **`minical/minical` devuelve HTTP 422 ⇒ `NO RESUELTO`, no «ausente»** (`G77-3`).
🔴 **Y Odoo NO apareció en ninguna consulta de PMS hotelero: no se afirma que tenga ni que no tenga módulo
hotelero. No medido.**

🥇 **LA MORALEJA VERTICAL DE ESTA PASADA, QUE CRUZA LOS DOS PLANOS: en `travel`, cuando una plataforma abierta
llega a ser grande, deja de ser permisiva.** `QloApps` 14.650★ **OSL-3.0**; `osmo-tetra`, la pila más
completa del otro plano, **AGPL-3.0**. **Lo permisivo es lo pequeño (`libacars` 156★ MIT) o lo que viene de
investigación de seguridad (`TETRA_burst` Apache-2.0). Si el criterio de un estudio es «permisivo Y grande»,
en esta industria ese cuadrante está casi vacío, y conviene saberlo antes de prometerlo.**

## Añadido pasada 78 (2026-12-19) — plataformas reales del vertical contractual, con la cláusula que decide

> 🔴 **MARCA DE RETRACTACIÓN — pasada 124 (`124-P1`).** Este bloque recomienda **el módulo**
> como sitio de la extensión de QloApps. **`Patrón 233` invalidó la premisa y `Receta P123-1`
> la reemplaza:** el motor de reserva (`modules/hotelreservationsystem`) se entrega bajo un
> **EULA comercial de Webkul Software Pvt. Ltd. que prohíbe las obras derivadas**, no bajo la
> AFL-3.0 que este fichero publica. **Léase con `Receta P123-1` al lado.**

El criterio de este fichero es el de Odoo o Moodle: **sistemas reales, desplegables, personalizables con IA
encima.** En `travel` el vertical se parte entre el **PMS/motor de reservas** (hay plataformas grandes) y el
**channel manager** (el componente que habla con la OTA contractualmente cerrada, y ahí no hay casi nada).

| Plataforma | Repo | Licencia (por bytes) | ★ | ¿Personalizable con IA encima? | Reserva operativa |
|---|---|---|---|---|---|
| QloApps | [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **OSL-3.0** | 14.655★ | Sí: PMS + motor de reservas completo, arquitectura de módulos heredada de PrestaShop | 🔴🔴 **§5 *External Deployment*: alojarlo para el cliente cuenta como distribución ⇒ obliga a liberar fuente.** Para SaaS de estudio, **descartada salvo acuerdo comercial aparte** |
| HotelDruid | [`digital-druid/hoteldruid`](https://github.com/digital-druid/hoteldruid) | **AGPL-3.0** | 20★ | Sí, pero el núcleo es PHP veterano | 🔴 Copyleft de red. Además **el motor de reservas y el channel manager no están en el repo**: sólo en el hosting del fabricante (secundaria) |
| Open Hotel PMS | [`peeraseepat-cell/open-hotel-pms`](https://github.com/peeraseepat-cell/open-hotel-pms) | **MIT** | 8★ | Sí, y es el único PMS permisivo de tamaño utilizable | Proyecto joven; **se adopta como semilla, no como producto** |
| Open Channel Manager | [`ToufiqQureshi/open-channel-manager`](https://github.com/ToufiqQureshi/open-channel-manager) | **MIT** | 0★ | Sí | 🥇 **Único channel manager MIT del mundo.** 0★ y empuje 2026-12-01: **se audita antes de apoyarse en él** |
| node-gtfs | [`BlinkTagInc/node-gtfs`](https://github.com/BlinkTagInc/node-gtfs) | **MIT** | 506★ | Sí: base de consulta de horarios de transporte | Permisiva, madura, empujada el día de esta pasada |
| GTFS-RT bindings | [`MobilityData/gtfs-realtime-bindings`](https://github.com/MobilityData/gtfs-realtime-bindings) | **Apache-2.0** | 446★ | Sí | Permisiva. Es sustrato, no producto |

**6 filas, 6 plataformas reales.** 🔑 **La lectura de cartera: el vertical hotelero abierto tiene TAMAÑO en
copyleft de red y PERMISIVIDAD en proyectos de 0–8 estrellas. No hay término medio, y esa ausencia es el
hueco de mercado más concreto que esta KB ha publicado para `travel`.**

## 2026-12-19 — pasada 79: las plataformas reales del acceso obligado, y la que `travel` no tiene

**Plataformas que se pueden personalizar con IA encima, verificadas una por una, licencia leída por bytes en la
rama medida.** El plano de esta pasada —acceso a datos obligado por un regulador— **no tiene plataforma vertical
en `travel`**; la tiene en banca, y la comparación es el producto de la pasada.

| Plataforma | Repo | Licencia (por bytes) | ★ | ¿Personalizable con IA encima? | Reserva operativa |
|---|---|---|---:|---|---|
| Open Bank Project | [`OpenBankProject/OBP-API`](https://github.com/OpenBankProject/OBP-API) | **AGPL-3.0** (34.520 B) | 1.746★ | Sí: API REST completa de cuentas, transacciones y pagos, con sandbox PSD2 | 🔴🔴 **Copyleft de RED. Alojarlo como SaaS de estudio obliga a liberar la fuente.** Mismo veredicto que QloApps en el vertical hotelero, y por la misma razón |
| Open Banking Gateway | [`adorsys/open-banking-gateway`](https://github.com/adorsys/open-banking-gateway) | **AGPL-3.0** (34.523 B) | 342★ | Sí: adaptadores y conectores a bancos europeos | 🔴 Copyleft de red **y sin empuje desde 2026-01-09** |
| Suite de conformidad OBIE | [`OpenBankingUK/conformance-suite`](https://github.com/OpenBankingUK/conformance-suite) | **MIT** (1.068 B, sin línea de título) | 24★ | Sí: se envuelve como servicio de auditoría continua | 🥇 **La única plataforma permisiva y oficial del plano.** Rama `develop`, empuje 2026-12-16 |
| BankMCP | [`noskillish/bankmcp`](https://github.com/noskillish/bankmcp) | **MIT** (1.066 B) | 350★ | Sí, y **ya es agentic por diseño**: servidor MCP de sólo lectura | **Sólo lectura por diseño** — es una decisión de riesgo, no una limitación |
| Open Banking Chile | [`kaihv/open-banking-chile`](https://github.com/kaihv/open-banking-chile) | **MIT** (1.068 B) | 237★ | Sí | ⚠️ **Son SCRAPERS, no clientes de API: dependen del HTML del banco y se rompen sin aviso.** Se adopta como semilla, nunca como producto |
| MCP dev LATAM | [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) | **MIT** (1.065 B) | 280★ | Sí: Pix, NF-e y banca como servidores MCP | 🥇 La pieza LATAM mejor licenciada del plano |

**6 filas, 6 plataformas reales.**

### 🔑 La lectura de cartera, y es la frase que hay que llevar a una reunión

**En banca abierta existe exactamente lo que `travel` no tiene: una SUITE DE CONFORMIDAD OFICIAL Y PERMISIVA
contra la que un tercero puede probarse antes de pedir acceso.** `travel` tiene la obligación (DMA art. 6(9)–(10)),
tiene el artefacto (el Data Portability API de Booking.com) y **no tiene ni un banco de pruebas abierto ni un
cliente de referencia** — ni siquiera cerrado, porque los *Terms of Use* v3 impiden, según el extracto
secundario leído, *«disclose or provide the Data Portability API to any third party other than to your
employees»*. ⚠️ **Cláusula de fuente SECUNDARIA, cortada en el extracto; se cita con esa cota (`G79-2`).**

⇒ **Hueco de producto concreto y fechable:** un **banco de conformidad abierto para la portabilidad de datos de
viaje**, con `OpenBankingUK/conformance-suite` (MIT) como plantilla estructural. No existe en el mundo y la
obligación lleva en vigor desde la designación de Booking Holdings como guardián de acceso.


## 2026-12-19 — pasada 80: las plataformas reales de la puerta criptográfica, y por qué ninguna es de viaje

**La pregunta de este fichero es siempre la misma: ¿hay un Odoo de esto?** Para la quinta clausura la respuesta
es **sí, y está en el sitio equivocado para `travel`**.

### Tier A — plataformas reales que ya operan la puerta, con la licencia LEÍDA

| Plataforma | Repo | Licencia (por bytes) | ★ | Para qué sirve en un encargo |
|---|---|---|---:|---|
| **EUDI Verifier Endpoint** | [eu-digital-identity-wallet/eudi-srv-verifier-endpoint](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint) | **Apache-2.0** | 70 | 🟢 El servicio que un hotel o aerolínea corre para **pedir y validar** credenciales |
| **EUDIPLO** | [EUDIPLO/eudiplo](https://github.com/EUDIPLO/eudiplo) | **Apache-2.0** | 66 | 🟢 Capa de integración para no hablar OpenID4VP a pelo |
| **EUDI Wallet (cartera de referencia)** | [eu-digital-identity-wallet/eudi-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui) | 🔴 **EUPL-1.2** | 245 | ⚠️ Copyleft con reciprocidad: **no** entra en producto cerrado |
| **Laravel A1 PDF Sign** | [lsnepomuceno/laravel-a1-pdf-sign](https://github.com/lsnepomuceno/laravel-a1-pdf-sign) | **MIT** | 324 | 🟢 Firma con certificado A1 (LATAM) |
| **QloApps** | [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | **OSL-3.0** (10.365 B / 1.457 pal.) | 14.655 | ⚠️ El PMS hotelero abierto más grande, y **no es permisivo** |
| **open-hotel-pms** | [peeraseepat-cell/open-hotel-pms](https://github.com/peeraseepat-cell/open-hotel-pms) | **MIT** (1.065 B / 165 pal.) | 8 | 🟢 PMS pequeño pero permisivo, base de personalización |

### 🔴 Tier C — VACÍO, y se dice con su denominador

**No existe plataforma vertical de viaje que implemente la puerta criptográfica.** `etias carrier interface`
= **0** · `advance passenger information API carrier` = **0** · `open banking certificate mtls client` = **0**,
**frente a** `schengen border` = **16** y `hotel property management system open source` = **13**. El Carrier
Interface de eu-LISA es de **uso obligatorio desde el 10 de abril de 2026** y **no tiene ni un repositorio**.

### 🔑 La lectura de cartera — la frase que hay que llevar a una reunión

**«El lado del viajero es copyleft; el lado del negocio es Apache-2.0.»** La cartera de referencia del EU es
EUPL-1.2 y no se puede empaquetar en un producto cerrado; el **verificador**, que es exactamente lo que
construye un cliente del sector —hotel, aerolínea, agencia, alquiler de coche—, es **Apache-2.0**. Un encargo
de identidad de viajero en EMEA **no se bloquea por licencia**, siempre que se construya el lado correcto.

⚠️ **Y la fecha importa: el régimen de *relying party* arranca el 24 de diciembre de 2026 —cinco días después de
esta pasada— y los *relying parties* regulados deben ACEPTAR cartera el 24 de diciembre de 2027.** Fuente
**SECUNDARIA** (blogs de proveedor y análisis); los textos de EUR-Lex no se leyeron en esta pasada.

## 2026-12-23 — pasada 81: no hay «Odoo» del régimen de parte usuaria, y por tercera vez consecutiva la celda C está VACÍA

**Tier C de este plano —una plataforma vertical que un cliente instale y personalice, al modo de Odoo (ERP),
OpenMRS (salud) o Moodle (educación)— está VACÍA en las cuatro regiones.** No existe plataforma que traiga el
régimen de parte usuaria como módulo: registro, ciclo de vida del certificado de acceso, catálogo de atributos
por finalidad y caducidades.

🔴 **Y ya es un PATRÓN con tres puntos, no una observación:** `retail` midió la celda C vacía en el plano de la
aceptación de efectivo (62) y en el de los horarios comerciales (63); `travel` la mide vacía aquí. **Tres planos
regulatorios consecutivos de la flota, tres celdas C vacías, y en los tres el único sitio donde existe una
tabla de reglas por jurisdicción sigue siendo el plano fiscal / de lugar de prestación (pasada 39).** ⇒ 📌 **La
conclusión ya no es «falta una plataforma»: es que las plataformas verticales modelan el PRODUCTO y nunca la
JURISDICCIÓN, y por eso la tabla de reglas la acaba escribiendo el integrador en cada encargo.**

### Lo que SÍ es plataforma real sobre la que se puede poner IA encima, en este plano

| Plataforma | Licencia (verificada) | Qué es de verdad | Cómo se le pone IA encima |
|---|---|---|---|
| [eudi-srv-web-relyingparty-registration-py](https://github.com/eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py) | **Apache-2.0** canónica | **Servicio de registro de la Comisión**: Flask + MySQL + EJBCA, con plantillas y API Swagger | Es el esqueleto de un portal de alta de partes usuarias **de marca blanca**: un agente puede rellenar la solicitud desde el inventario de atributos del cliente |
| [sirosfoundation/siros-wrpac-tool](https://github.com/sirosfoundation/siros-wrpac-tool) | **BSD-2-Clause** | CA de acceso **y** registrador, operable desde GitHub Actions | Capa de agente para **vigilar caducidad y renovar** el certificado antes de que caiga |
| [a-sit-plus/wallet-relying-party](https://github.com/a-sit-plus/wallet-relying-party) | **Apache-2.0** canónica | Parte usuaria OpenID4VP 1.0, de un instituto austríaco | El punto donde se decide **qué atributo se pide** en cada flujo: ahí va la política, y ahí va el agente |
| [cre8/eudi-pcaf](https://github.com/cre8/eudi-pcaf) | ⚠️ **EUPL-1.2** | Catálogo de **tests de conformidad funcional** | Úsese para **validar**, no para vendorizar: el copyleft europeo viaja |

### ⚠️ Lo que los listados recomiendan de este plano y NO conviene tomar

- 🔴 **El padrón de `sirosfoundation` (`wrpac.siros.org`, `wrpac.siros.org-state`) y el visor alemán
  (`jacoco-jambo/…`): SIN CONCESIÓN NINGUNA.** Son excelentes **fuentes a consultar** y **no son incorporables**.
  Un listado que los ponga junto a la herramienta BSD-2 del mismo dueño está mezclando dos estados legales
  distintos en una sola fila.
- 🔴 **`tripledownab/tessio-verifier`: la insignia dice `Apache-2.0` y los §§6, 8 y 9 están reescritos**
  —con la exclusión de responsabilidad **ampliada** a daños consecuenciales—. No es que no se pueda usar: es
  que **no es la licencia que el comprador cree que está aceptando**, y eso se decide con el jurídico del
  cliente, no con la insignia.
- 🔴 **`LC044/TrailSnap` (983★): AGPL-3.0, copyleft DE RED.** Aparece en listas de «álbum de viaje con IA» sin
  nota de licencia. **Servirlo como SaaS a un cliente obliga a publicar la fuente de lo que lo rodea.**

### Plataformas de viaje con capa de agente, licencia verificada esta pasada

| Plataforma | Licencia (por bytes) | Qué aporta a un encargo |
|---|---|---|
| [AmadeusITGroup/amadeus-travel-toolkit](https://github.com/AmadeusITGroup/amadeus-travel-toolkit) | **Apache-2.0** (desviación única: el hueco `[yyyy]` relleno — **inocua**) | El **GDS incumbente** expone su catálogo a agentes, permisivo |
| [Trip-com-Group/trip-deals-plugin](https://github.com/Trip-com-Group/trip-deals-plugin) | **Apache-2.0** canónica | El **OTA incumbente** expone hotel y vuelo a agentes, permisivo |
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | **Apache-2.0** canónica | Orquestación de agentes específica de viaje (*open core*: verificar qué queda fuera) |
| [Azure-Samples/azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents) | **MIT** (en `LICENSE.md`) | Referencia multi-agente sobre MCP **desplegable**, no un ejemplo de juguete |

🥇 **Lectura para la práctica: por primera vez en este KB el conector del incumbente es permisivo y reciente.**
Amadeus y Trip.com publicaron ambos bajo **Apache-2.0 canónica verificada palabra a palabra** en diciembre de
2026. **Eso cambia el punto de partida de un encargo de distribución: ya no hay que negociar un SDK cerrado
para prototipar.**

## 2026-12-23 — pasada 82: el «Odoo» del alojamiento **existe, tiene 14.690 estrellas y su licencia es la que nadie mira**

🥇 **Tercera pasada consecutiva preguntando por la plataforma vertical del plano, y esta vez la celda
NO está vacía — pero la respuesta útil es la licencia, no la existencia.**

| Plataforma | Licencia (medida) | ★ | push | Lectura para un encargo |
|---|---|---|---|---|
| [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | 🔴 **OSL-3.0** (Open Software License) | **14.690** | 2026-12-15 | PMS + motor de reservas hotelero completo. **La plataforma vertical más grande del plano con diferencia** |
| [italia/iam-proxy-italia-wallet-instance-demo](https://github.com/italia/iam-proxy-italia-wallet-instance-demo) | **Apache-2.0** | 2 | **2026-12-23** | Cómo un Estado miembro enchufa la cartera a su IAM existente |
| [mosip/esignet](https://github.com/mosip/esignet) | ⚠️ **MPL-2.0** | 44 | 2026-12-21 | Identidad como plataforma, desplegable; **copyleft de fichero** |

🔴 **OSL-3.0 NO ES MIT NI APACHE, Y ES LA TRAMPA DE ESTA FILA.** Es una licencia **recíproca** con
cláusula de **uso en red** (prestar el servicio cuenta como distribución) y cláusula de represalia de
patentes. ⇒ **Un hotel que se monta sobre QloApps y le pone una capa agentic encima está, según la
lectura corriente de OSL-3.0, obligado a ofrecer su fuente.** 📌 **Para el encargo esto no es un
detalle: es la diferencia entre "partimos de QloApps" y "partimos de QloApps y el cliente abre su
código". Hay que decidirlo ANTES de la demo, no después.**

⚠️ **Y la ruta con la que casi todo el mundo la cita —`webkul/hotelcommerce`— es la ruta VIEJA del
mismo repositorio transferido** (mismo HEAD `3e218eb`, medido en `repos/foundations.md` de esta pasada).
**Citar las dos es citar una.**

🔵 **Lo que se buscó y NO apareció, dicho en vez de callado:** no se encontró ningún PMS hotelero bajo
**MIT o Apache-2.0** con tracción comparable. Los candidatos que el buscador ofreció —HAIP PMS
(Apache-2.0 según su ficha de SourceForge), HotelDruid, e-Bridge Hotel, icaro (GPLv2)— **viven en
SourceForge o no resolvieron por `git ls-remote` en GitHub**: `hoteldruid/hoteldruid` dio **MUERTO**.
⇒ **El tier abierto del alojamiento no está en GitHub bajo licencia permisiva; está en SourceForge o
bajo recíproca.** Es un hueco de la industria, no de la sonda.

## 2026-12-24 — pasada 83: **no hay «Odoo» del despacho animal**, y la plataforma real más cercana llega con dos CVE pegados

> Verificadas el **2026-12-24**: existencia por `git ls-remote`, **concesión leída del fichero por canal
> `git`** (`83-L2`).

### Lo que SÍ es plataforma real sobre la que se puede poner IA encima, en este plano

| plataforma | repo | ★ | concesión **leída del fichero** | `HEAD` | empujado | para qué sirve |
|---|---|---:|---|---|---|---|
| **HotelDruid** | [`digital-druid/hoteldruid`](https://github.com/digital-druid/hoteldruid) | **20** | **AGPL-3.0**, `COPYING` **34.520 B**, `sha12 57c8ff33c9c0` | `4838487fc422` | 2026-12-01 | PMS hotelero real y en producción; el punto donde se añade el campo «admite mascota» y su regla |
| **paw-print** | [`pcstoyle/paw-print`](https://github.com/pcstoyle/paw-print) | 1 | **MIT**, `LICENSE` **1.065 B**, `sha12 dd4a4fd5349f` | `19d732dc1683` | 2023-12-15 | Gestión de residencia canina orientada al empleado — lo más parecido a un «PMS de perrera» permisivo |

### ⚠️ Lo que los listados recomiendan de este plano y NO conviene tomar tal cual

- 🔴 **HotelDruid arrastra CVE públicos y están EN GITHUB, en la misma sonda que lo encuentra.** De los 29
  resultados de `hoteldruid`, **dos son repositorios de explotación**: `CVE-2023-33817 — SQL Injection found
  in HotelDruid 3.0.5` y `HotelDruid-2.2.3-SQL — disponibilidad.php`. 🔑 **La sonda que localiza la
  plataforma localiza también sus vulnerabilidades, y un encargo que copie la fila sin leer los vecinos se
  lleva el PMS sin enterarse del historial.** ⇒ **Tomar HotelDruid es viable; tomarlo sin auditoría de
  inyección SQL y sin fijar versión, no.**
- 🔴 **`nordeim/wellfond-bms` (la única plataforma AVS-compliant del mundo) tiene `.env` y `.env.bak`
  VERSIONADOS** junto a una veintena de informes de auditoría generados. **Se cita como evidencia del
  mecanismo (`83-R4`), jamás como base de partida.**
- ⚠️ **`grosser/kennel` (146★) NO es software de perrera**: son monitores de Datadog como código. **Es el
  líder de estrellas de `kennel management` y es un homógrafo** (`83-R6`).

### 🔴 La celda C vuelve a estar VACÍA, y van CUATRO pasadas consecutivas

**No existe plataforma vertical abierta del despacho animal en frontera.** Medido: `boarding kennel
software` = **0**. Lo que sí existe es la capa **clínica/criadero** —`veterinary management system`
**893**, `vetclinic` **1.301**, `kennel management` **64** (con su líder fuera de plano)— que **sirve al
cuidado del animal y no a su cruce de frontera.**

🔑 **`83-R8` — LA REGLA DE LAS SEIS CELDAS DE PRODUCTO SE SOSTIENE AQUÍ, Y CON EL MATIZ QUE `retail`
`65-R6` LE PUSO: el mundo abierto construye el negocio de un oficio SÓLO SI EL NEGOCIO TIENE FORMA DE ERP.
Una clínica veterinaria la tiene (agenda, ficha, cobro) y hay 893. Un agente de despacho en frontera NO la
tiene: su negocio es presentar un expediente ante una autoridad, y de eso no hay ERP porque no hay
mercado** (`G83-2`: decenas de empresas por país).

## El vertical del intermediario de carga — la celda de producto, medida (2026-12-28, pasada 84)

**La pregunta de cartera es la de siempre: ¿hay algo que YA OPERE a un transitario y se pueda customizar
con una capa agentic arriba, como QloApps opera a un hotel?** Medido:

| Plataforma | Repo | Licencia (LEÍDA del fichero) | ★ | Stack | Veredicto de partida |
|---|---|---|---:|---|---|
| **RRG Freight Services** | [arvl130/rrg-freight-services-web](https://github.com/arvl130/rrg-freight-services-web) | **MIT** · 🔴 `LICENSE.md@master` · cuerpo 1.028 B · huella `63d6711a7d39` | **16** | Next.js | **La más completa del oficio y la única con dos dígitos de estrellas.** Seguimiento de envíos, roles de operación. **Es un sistema real de una empresa real**, no un framework. ✅ **Base de piloto razonable.** |
| **SkyCargo OSS** | [muneeb-io/skycargo-oss](https://github.com/muneeb-io/skycargo-oss) | 🔴 **MIT + aviso de tercero de 254 B** · 1.338 B · huella de cuerpo `82d976a4ba54` | 5 | — | Lógica de AWB, C-IMP, SSIM, DGR, TACT. **La pieza con más NORMA dentro de todo el plano.** ⚠️ **Su propio aviso declara que las referencias a normas IATA son propiedad de IATA y que el proyecto no está avalado.** Ver el aviso completo en `agents/top.md`. |
| **Cargo Concierge** | [Umarfarook1/Cargo-Concierge](https://github.com/Umarfarook1/Cargo-Concierge) | **MIT** · cuerpo 1.032 B · huella `69539425723b` | 2 | Agentic | Copiloto del transitario: correo de cotización → tarifas ordenadas. **2★: referencia de forma, no base de producción.** |
| **LogiHub AI** | [ivanzlu/logihub-ai](https://github.com/ivanzlu/logihub-ai) | 🔴 **SIN FICHERO DE CONCESIÓN** (la API tampoco declara ninguna) | 1 | — | «Hub operativo AI-native para transitarios y agentes de aduana». **Se cita como evidencia de que la idea está en el aire, JAMÁS como base de partida: sin concesión no hay permiso.** |
| **The Container Problem** | [murilodepa/The-Container-Problem](https://github.com/murilodepa/The-Container-Problem) | **MIT** | 4 | — | Optimización de qué importar y en qué contenedor. **Push de 2020-02-28: 82 meses parado.** Referencia algorítmica, no plataforma. |

**Son 5 filas reales y ninguna es un ERP.**

### 🔴 La celda de PRODUCTO está vacía, y por quinta vez la regla de las seis celdas explica por qué

**No existe plataforma vertical abierta del transitario comparable a QloApps o a Odoo.** Lo que hay es
**una** aplicación de empresa (16★), **una** librería de norma (5★), **un** copiloto de concepto (2★) y
**dos** piezas sin concesión o paradas. ⚠️ **Ninguna tiene módulos, ni comunidad, ni versionado de
producto.**

🔑 **`84-R5` — LA REGLA DE LAS SEIS CELDAS SE SOSTIENE, CON EL MATIZ DE `retail` `65-R6` («el mundo
abierto construye el negocio de un oficio SÓLO SI EL NEGOCIO TIENE FORMA DE ERP») Y CON UNO NUEVO.** El
transitario **sí** tiene forma de ERP —cotiza, reserva, factura, liquida en CASS— y **aun así no hay
ERP abierto del transitario**. ⇒ **La forma de ERP es necesaria y tampoco es suficiente.** Lo que falta
aquí **no es la forma del negocio: es que el DATO del negocio esté detrás de una especificación de
pago.** Un ERP de hotel se escribe leyendo un hotel; un ERP de transitario **necesita hablar Cargo-XML, y
la especificación de Cargo-XML cuesta entre 999 y 4.995 USD** ⚠️ **[cifra de proveedor, `G84-3`]**.
📌 **Por eso los únicos dos implementadores de Cargo-XML del censo son el MISMO proveedor comercial que
ya pagó la especificación.** **La barrera de entrada del vertical no es técnica: es una factura.**

### Lo que sí se puede prometer hoy en un encargo de carga aérea

**No «una plataforma», sino un nodo del estándar nuevo más un puente al viejo:**

1. **`IATA-Cargo/ONE-Record`** (MIT) como modelo de datos y contrato de API — **gratis y del organismo**.
2. **`riege/one-record-converter`** (UPL-1.0) como puente a Cargo-XML — **y es el que evita la factura**,
   porque el proveedor ya tradujo lo que la especificación de pago define.
3. **`ddoeppner/one-record-server-first-steps`** (MIT) para levantar el nodo en horas, no semanas.
4. **`Umarfarook1/Cargo-Concierge`** (MIT) como forma de referencia de la capa agentic.
5. **El PMS del plano no existe** — y eso se dice al cliente al principio, no al final.

## El vertical del peldaño de 10³: no hay «Odoo» de esto, y por cuarta pasada consecutiva la celda de PRODUCTO está vacía (2026-12-28, pasada 85)

**La pregunta del archivo es siempre la misma:** *¿existe una plataforma real, operando, que un estudio
pueda tomar y customizar con una capa agentic encima?* **Para la licencia obligatoria de quien vende
viaje —ATOL, TICO, *seller of travel*, Cadastur— la respuesta es NO, y esta vez se dice con el
denominador y con el control al lado.**

| Plataforma candidata | Repo | Licencia (verificada) | ★ | Stack | Veredicto para el vertical |
|---|---|---|---|---|---|
| **Cadastur: Prestadores (MCP)** | [`mcp-dir/cadastur_prestadores-mcp`](https://github.com/mcp-dir/cadastur_prestadores-mcp) | **MIT** (cuerpo 1.032 B) | 0 | MCP hospedado | **Lo más parecido a un producto que hay, y no es una plataforma: es UNA herramienta de consulta, sólo lectura.** ⚠️ **Código MIT, acceso de pago por consulta.** |
| **cadastur-to-csv** | [`rsornellas/cadastur-to-csv`](https://github.com/rsornellas/cadastur-to-csv) | **MIT** (cuerpo 1.032 B) | 9 | Go, sin dependencias | **Herramienta, no plataforma.** Útil como **ingesta** del padrón en un producto propio. |
| **turismo-brasil-lakehouse** | [`eduardowanderleyde/turismo-brasil-lakehouse`](https://github.com/eduardowanderleyde/turismo-brasil-lakehouse) | 🔴 **SIN CONCESIÓN** | 0 | Python, medallion | **Es la forma de producto más cercana del censo —y no se puede partir de ella.** |
| *«Odoo» del trámite de licencia* | — | — | — | — | 🔴 **NO EXISTE.** `ATOL CAA travel` **0**, `TICO travel registrant` **0**, `SGR reisgarantie` **0**, `seller of travel registration california` **0**. ✅ Control positivo: `cadastur` **14** en el mismo índice. |

🔑 **La lectura de producto, y es la que vende:** en este plano **el obligado no compra un sistema, compra
un CERTIFICADO**. Mientras el regulador no exponga el padrón como dato, **lo que el mercado abierto
produce no es una plataforma de cumplimiento sino un EXTRACTOR** —y eso es precisamente lo que se midió en
Brasil, que es el único sitio donde el padrón se puede leer. ⇒ **Para un encargo, la capa vendible no es
«el Odoo del ATOL»: es la INGESTA + CONCILIACIÓN del padrón contra el registro mercantil, que es lo que
`Master_Cadastur-vs-CNPJ` ya intenta y no puede cederse por no tener concesión.**

## El vertical del padrón con API: por quinta pasada consecutiva no hay «Odoo» de esto — pero esta vez se sabe qué producto SÍ aparece, y aparece DOS VECES (2026-12-28, pasada 86)

**La celda de PRODUCTO vuelve a estar vacía y el cero ya no es la noticia.** Lo medido hoy, con denominador
y control al lado:

| Plataforma candidata | Repo | Licencia **verificada** | ★ | Stack | Veredicto para el vertical |
|---|---|---|---:|---|---|
| **Almacén analítico del RNT** | [`martincito306/rnt-turismo-bi`](https://github.com/martincito306/rnt-turismo-bi) | 🔴 **SIN CONCESIÓN** (34×404, repo **vivo**) | 0 | T-SQL, modelo en estrella, Power BI | **La forma de producto más cercana del padrón colombiano — y no se puede partir de ella.** |
| **Lector del dataset RNT** | [`JEYFAR/datos-abiertos-rnt-mvc`](https://github.com/JEYFAR/datos-abiertos-rnt-mvc) | **MIT** (cuerpo 1.032 B leído) | 0 | MVC sobre `datos.gov.co` | **Herramienta, no plataforma.** Útil como **ingesta** de un producto propio. |
| **SDK de la API FNRH** | [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) | 🔴 **SIN CONCESIÓN** (ídem, **vivo**) | 0 | PHP | **Cliente tipado de una API OFICIAL de padrón** — el único del censo. **No cedible.** |
| **Padrón de guías** (Cadastur, **47.819**) | — | — | — | — | 🔴 **NO HAY NADA DIRIGIDO A LA CATEGORÍA.** `cadastur guia` **3** y los tres son el extractor del padrón entero o plataformas de turismo litoral ajenas. |
| *«Odoo» del trámite de inscripción* | — | — | — | — | 🔴 **NO EXISTE, quinta pasada.** `rnt sectur` **0** · `registro nacional de turismo mexico` **0** · `prestadores de servicios turisticos mexico` **0** · `rejsegarantifonden` **0** · `sgr reisgarantie` **0**. ✅ Controles positivos: `turismo mexico` **62**, `sectur` **56**, `datafordeler denmark` **6**, `pdok nederland` **7**. |

🔑 ***!!! **LA LECTURA DE PRODUCTO, Y ES LA QUE VENDE: EN LOS DOS PADRONES CON ACCESO POR MÁQUINA APARECIÓ
EL MISMO PRODUCTO, Y NO ES UNA PLATAFORMA DE CUMPLIMIENTO — ES LA CONCILIACIÓN DEL PADRÓN CONTRA EL
REGISTRO MERCANTIL.*** !!!*** En Brasil es
[`dsantana77/Master_Cadastur-vs-CNPJ`](https://github.com/dsantana77/Master_Cadastur-vs-CNPJ) (padrón ×
CNPJ por municipio, medido por la 85). En Colombia es
[`LAX0509/prospeccion-datos-abiertos`](https://github.com/LAX0509/prospeccion-datos-abiertos) (*«base de
clientes verificada con datos abiertos de Colombia (RNT/datos.gov.co) cruzada con…»*).
🔴 **Y LOS DOS ESTÁN SIN CONCESIÓN.** ⇒ **Dos países, dos padrones, el mismo producto emergente y la misma
imposibilidad de partir de él. Eso no es una coincidencia: es una CELDA DE MERCADO señalada dos veces por
el propio ecosistema.**

📌 **Qué se cotiza, entonces.** No «el Odoo del RNT». **La INGESTA + CONCILIACIÓN del padrón contra el
registro mercantil, re-escrita desde cero** —porque las dos implementaciones que existen no se pueden
copiar— **con `JEYFAR/datos-abiertos-rnt-mvc` (MIT) y `rsornellas/cadastur-to-csv` (MIT) como las dos
únicas piezas heredables.** ⚠️ **Y con el aviso de alcance escrito en la propuesta: esta arquitectura
funciona en Brasil y Colombia y NO funciona en México, Dinamarca, Países Bajos, Reino Unido ni Ontario,
porque allí no hay primer eslabón.**

### ⚠️ Lo que esta sección NO afirma

- **No afirma que México, Dinamarca o Países Bajos carezcan de plataforma**: afirma que **no aparece en un
  índice que no lee el cuerpo de los ficheros** (`G86-6`). Los ceros acotan metadatos.
- **No afirma haber leído los padrones**: `www.datos.gov.co`, `www.sgr.nl`, `www.rejsegarantifonden.dk`,
  `dados.gov.br` y `www.datatur.sectur.gob.mx` **son inalcanzables desde este entorno por política de red**
  (`G86-5`), que **no es inexistencia**. **El carácter «dataset» de Colombia y «buscador» de México se
  afirma por documentación secundaria consistente, no por lectura directa del sitio.**

## El vertical del padrón de inmueble: por SEXTA pasada no hay «Odoo» de esto — y esta vez se sabe que el producto existe, pero del lado del FLUJO (2026-12-28, pasada 87)

**Sexta pasada consecutiva sin un producto vertical del padrón de obligados del viaje.** Pero esta pasada
cambia el signo de ese cero: **no es que no haya producto; es que el producto está todo del lado de la
obligación de TRANSMITIR y nada del lado de la obligación de ESTAR INSCRITO.**

| obligación | qué pide al obligado | ¿hay producto abierto? |
|---|---|---|
| **Alloggiati Web** (Polizia di Stato, Italia) — transmisión de datos de huésped | **recurrente**: cada huésped, cada día | ✅ **Sí: 28 repositorios.** Un solo autor publica **seis** (`darkrei08/cron-alloggiati-web` + backend Laravel + worker Python + CLI + GUI Vue + infra Docker Compose), y otro publica la **versión JSON de los datos de referencia** (`lob3l/DatiAlloggiatiWeb`) |
| **SES.HOSPEDAJES** (MIR, España) — comunicación de viajeros | **recurrente** | ✅ **Sí: 33 repositorios** (el valor más alto medido en esta familia) |
| **Meldeschein** (Alemania) — parte de alojamiento | **recurrente** | 🟡 **4** |
| **CIN / BDSR** (Ministero del Turismo, Italia) — inscripción y exhibición del código | **única**: una vez y ya | 🔴 **1, y no es un producto: es un MAPA** ([`nicolarigolli/affitti-brevi-italia`](https://github.com/nicolarigolli/affitti-brevi-italia), **MIT leído al cuerpo**). Las cuatro consultas del padrón dan **0**; el sector entero da **44** y ninguno toca el trámite |
| **ATOL** (CAA, Reino Unido) — licencia de garantía | **única** (renovación anual) | 🔴 **0** |
| **Cadastur** (Ministério do Turismo, Brasil) — inscripción | **única** (renovación) | 🟡 **14**, y son **extractores del padrón**, no gestores del trámite |

🔑 **La celda de PRODUCTO no está vacía por el tamaño del mercado: está vacía donde la obligación se cumple
UNA VEZ.** Nadie compra un producto para hacer un trámite que hará una vez; se compra para un deber que
vuelve cada día. ⇒ **Para un encargo: el vertical se cotiza contra la obligación RECURRENTE, y la
inscripción se trata como un dato de alta, no como un producto.** 📌 **Esta KB ya había escrito la
conclusión en prosa para España —*«Construir contra la obligación de transmisión, no contra el
registro»*, `intel/market.md:4218`— y nunca la había conectado con el conteo de repositorios. Ahora los
dos lados están medidos y pegados.**

### Plataformas reales sobre las que un estudio puede construir, con su concesión

🔴 **Ninguna de estas es un «Odoo del padrón de viaje»: ese producto sigue sin existir.** Son sustratos
adyacentes que ya tienen el verbo que falta.

| plataforma | concesión | qué resuelve ya | lo que habría que añadir |
|---|---|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** (cuerpo leído) | Búsqueda y reserva de vuelo, hotel, atracción y espectáculo como skill instalable | La capa de cumplimiento: nada de padrón ni de transmisión |
| [`darkrei08/cron-alloggiati-web`](https://github.com/darkrei08/cron-alloggiati-web) *(6 repos)* | 🔴 **AGPL-3.0** *(por la API; no leída al cuerpo esta pasada)* | **Archivo y recuperación autorizada de recibos de Alloggiati**: el flujo completo, con contratos, worker y CLI | 🔴 **La AGPL lo hace inservible como base de producto cerrado** — es referencia de diseño, no cimiento |
| [`lob3l/DatiAlloggiatiWeb`](https://github.com/lob3l/DatiAlloggiatiWeb) | *(no leída)* | **Los datos de referencia de AlloggiatiWeb en JSON** | Mantenimiento: es una foto fechada, no un servicio |
| [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) | 🔴 **SIN CONCESIÓN** | Cliente tipado de la **API FNRH** del MinTur brasileño | **Todo: no se puede usar.** Séptima pasada que se dice, y sigue siendo el que más falta hace |
| [`rsornellas/cadastur-to-csv`](https://github.com/rsornellas/cadastur-to-csv) | ✅ **MIT** | Extracción del padrón brasileño a CSV | El resto del trámite |

🔴 **Y la pieza que un encargo italiano pediría primero —un cliente del BDSR— NO EXISTE en ninguna
concesión, porque no hay nada a lo que un cliente se pueda conectar.**

## El vertical del deber de transmisión: **el «Odoo» de esto EXISTE, lo publica la Comisión Europea y es copyleft** (2026-12-28, pasada 88)

**Seis pasadas diciendo que no hay «Odoo» del padrón de obligados. En la séptima lo hay, y para el plano de
FLUJO, no para el de STOCK.** La diferencia importa: **nadie ha publicado un sistema que resuelva la
inscripción en un padrón; lo que se ha publicado es el sistema que RECIBE LA TRANSMISIÓN.**

| plataforma | concesión | qué resuelve ya | lo que habría que añadir |
|---|---|---|---|
| [`SEMICeu/sdep`](https://github.com/SEMICeu/sdep) — **Punto de Entrada Digital Único** | 🔶 **EUPL-1.2** (cuerpo leído) | 🥇 **El trámite entero del lado del receptor**: ingesta de áreas reguladas desde la autoridad, entrega de áreas a las plataformas, ingesta de anuncios y de actividades de alquiler, reporte estadístico. Con **OAuth** (`client_secret` o `client_signed_jwt`), **ClamAV** sobre los ZIP de áreas, versionado de API y **deprecación mínima de 3 meses**. **En producción en los Países Bajos** y con **pre-producción para socios de integración** | **La nacionalización**: los componentes CA/AMA/STA/LSA/LMA son *guidance* y varían por Estado miembro. **Y el encargo es ÉSE**, no el núcleo |
| [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) + [`telivityai/haip`](https://github.com/telivityai/haip) | ✅ **Apache-2.0** (cuerpo leído) | **Orquestación de ~75 agentes de viaje** con interfaz común, agentes sin estado y componibles | **Nada de cumplimiento**: no toca padrón ni transmisión. **Es la capa de ARRIBA** |
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** (cuerpo leído) | Búsqueda y reserva de vuelo, hotel y atracción como *skill* | La capa de cumplimiento, igual que arriba |
| **FNRH** (MinTur de Brasil + Serpro) — **módulo de hospedaje** | *(API oficial documentada; el padrón no es un repo)* | **API v2.4 de producción** con **homologación**, TLS 1.2+, JSON UTF-8, versionado `/v2`, changelog y **clave de API para PMS** | **Un cliente cedible**: `prhost/fnrh-sdk` existe y **no tiene concesión — octava pasada** |
| [`darkrei08/cron-alloggiati-web`](https://github.com/darkrei08/cron-alloggiati-web) *(6 repos)* | 🔴 **AGPL-3.0** *(por la API)* | Archivo y recuperación de recibos de Alloggiati: flujo completo | 🔴 **AGPL inservible como base de producto cerrado**: referencia de diseño |
| **CIN / BDSR** (Ministero del Turismo, Italia) | *(recuentos, no padrón)* | 🔴 **Nada del trámite.** Sólo un **mapa** (`nicolarigolli/affitti-brevi-italia`, **MIT**) | **Todo**: no hay API ni lista nominativa |

### 🔑 La lectura de vertical que esta pasada deja, y es nueva

**La armonización de la interfaz decide QUIÉN escribe el software, y por tanto qué se puede comprar:**

| forma de la interfaz | quién escribe el código | qué sale | ejemplo medido |
|---|---|---|---|
| **Armonizada supranacionalmente** | **el emisor** (Comisión Europea) | **UN artefacto grande, oficial, en producción, copyleft** | `SEMICeu/sdep` — 13,9 MB, v1.11.0, EUPL-1.2 |
| **Nacional con canal publicado** | **el obligado**, uno por uno | **MUCHOS artefactos diminutos** | `alloggiati` — **28 repos, el mayor con 4★**, y 10 de 10 del plano |
| **Nacional con API oficial y PMS** | **el integrador** | **UN cliente tipado, y sin licencia** | `prhost/fnrh-sdk` — 0★, SIN CONCESIÓN |
| **Sin interfaz** (sólo recuentos o nada) | **nadie** | **cero, o un mapa** | CIN/BDSR, ATOL |

📌 **Para un encargo esto es directamente accionable: antes de cotizar «integración con el registro X»,
pregúntese de cuál de las cuatro filas es X.** 🔴 **Y si es de la última, lo que se está vendiendo es un
scraping, conviene decirlo con ese nombre.**

## El vertical de la especificación voluntaria: **el «Odoo» de esto existe, lleva veinte años existiendo y NO lo manda nadie** (2026-12-28, pasada 89)

La 88 cerró diciendo que el «Odoo» del deber de transmisión **existe y lo publica la Comisión Europea**.
Esta pasada mide el lado **voluntario** y encuentra algo distinto: **no hay un producto, hay un
ECOSISTEMA**, y es el más maduro que esta KB ha censado en el vertical.

| producto | qué opera de verdad | concesión (cuerpo) | ★ | customizable con AI encima |
|---|---|---|---:|---|
| [`motis-project/motis`](https://github.com/motis-project/motis) | **motor de ruteo multimodal en producción** + geocoding + teselas | **MIT** (1.032 B) | 666 | ✅ **el mejor punto de partida permisivo del vertical** |
| [`public-transport/transitous`](https://github.com/public-transport/transitous) | servicio de ruteo público, federado, operando | 🔴 **SIN CONCESIÓN** | 794 | ⚠️ **no adoptable hasta que concedan** 🔴 **CORREGIDO EN SU SITIO por la 141: «SIN CONCESIÓN» es FALSO.** `transitous` declara por **REUSE**: `REUSE.toml` (200) + `LICENSES/MIT.txt` (200) en `main`; `LICENSE` da 404, que es por lo que un barrido de GRAFÍAS DE FICHERO no lo encuentra. **La concesión está en un DIRECTORIO, no en un nombre de fichero** (`Patrón 296`). |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | plataforma de movilidad completa, usada por operadores reales | **AGPL-3.0** (33.447 B, `9beab70a2fed`) | 457 | ⚠️ **AGPL: contamina el servicio en red** |
| [`MobilityData/gtfs-validator`](https://github.com/MobilityData/gtfs-validator) | validación operativa de feeds (CLI, web, Docker) | **Apache-2.0** (11.327 B, `4ca8bf86d222`, medido 2026-12-31) | 439 | ✅ se enchufa en el ingest |
| [`transitland/transitland-atlas`](https://github.com/transitland/transitland-atlas) | directorio operativo de feeds y operadores del mundo | **CC-BY-4.0** (18.440 B, `bbc1bc00da26`) | 204 | ✅ como censo de partida ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

🔑 **COMPARACIÓN QUE ESTE VERTICAL NECESITABA Y NO TENÍA:** el vertical del **padrón obligatorio** (pasadas
85–88) lleva **seis pasadas** sin un solo producto operable de terceros; el vertical de la **norma
voluntaria** tiene **cinco** en una sola pasada, dos de ellos permisivos y con más de 400 estrellas.
⇒ **La diferencia no es la madurez del vertical: es la dirección de la interfaz** (`Patrón 106`).

⚠️ **AVISO DE CONCESIÓN PARA UN ENCARGO, por orden de riesgo:**
1. 🔴 **`transitous` (794★) no tiene permiso leíble.** El más tentador es el que no se puede usar.
2. ⚠️ **`navitia` y `transit_model` son AGPL-3.0**: si el entregable es un servicio en red, **la obligación
   de ceder fuente alcanza al servicio**, no sólo a la distribución.
3. ✅ **`motis` (MIT) y `gtfs-validator` (Apache-2.0) son los dos que un encargo puede tomar sin
   conversación jurídica.**
4. 🔑 **La norma GBFS es CC-BY-3.0, no una licencia de software**: atribución obligatoria y **sin cláusula
   de patentes**. **Las dos mitades del plano se conceden distinto.**

🔴 **ESTA TABLA LA PARÓ LA PUERTA DE HIGIENE, Y SE DEJA DICHO** (`89-D7`, §688): tres de sus filas
publicaban la familia de licencia **sin la medida del cuerpo al lado**, entre ellas
**`hove-io/navitia`**, cuya `AGPL-3.0` **se había tomado del índice de GitHub y no se había leído**. Al
leerla resultó **correcta** —y apareció bajo la grafía **`COPYING`**, no `LICENSE`— **pero un valor
acertado publicado sin evidencia sigue siendo un defecto: la puerta tenía razón al pararlo.**

## El vertical del plano de doble dirección: **el «Odoo» de esto es un CATÁLOGO de siete herramientas, y lo mantiene el propio club de obligados** (2026-12-28, pasada 90)

**Pregunta del vertical en este plano: si treinta y pico Estados están obligados a publicar datos de viaje,
¿qué plataforma se customiza para servir a uno?** La respuesta medida es incómoda y vale decirla entera:
**no hay plataforma vertical del plano. Hay un catálogo, y es pequeño.**

| Plataforma / catálogo | Repo | Licencia (verificada al CUERPO) | ★ | Stack | Caso de uso |
|---|---|---|---:|---|---|
| **Awesome NAPCORE Tools** | [`napcore-tools/web-awesome_napcore_tools`](https://github.com/napcore-tools/web-awesome_napcore_tools) | **MIT** (cuerpo 1.032 B, huella `69539425723b`) | 8 | **Vue + TypeScript** (70 `.ts`, 24 `.vue`, 23 `.yml`) | catálogo público de herramientas de datos de movilidad para Europa: **7 herramientas en 11 categorías** |
| **Chouette** | [`enroute-mobi/chouette-core`](https://github.com/enroute-mobi/chouette-core) | **AGPL-3.0** (34.136 B, `3a73b0faa83f`) | 18 | Ruby on Rails | **lo más parecido a un PMS del plano**: gestiona datos estáticos de transporte en NeTEx, GTFS y Neptune. **Financiada en su origen por el ministerio francés (MEDDTL)** |
| **Tiamat** | [`entur/tiamat`](https://github.com/entur/tiamat) | **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) | 26 | Java / Spring | **registro nacional de paradas** en producción (Noruega): el caso de referencia de un PAN que opera |
| **Transmodel API** | [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | *(medida por la 89; no se reabre)* | — | — | envoltorio **NeTEx (perfil italiano) + SIRI-Lite** sobre el Open Data Hub: **sirve el PAN italiano** |

🔴 **SIETE HERRAMIENTAS. El catálogo oficial del club de los Puntos de Acceso Nacionales —más de treinta
PAN operativos y más de treinta plataformas de datos de movilidad, según Rijkswaterstaat— lista SIETE
herramientas de código abierto en ONCE categorías.** 📌 **Más categorías que herramientas por cada cuatro
categorías vacías de cada once.** ⇒ **Compárese con `MobilityData/awesome-transit` (CC0-1.0, 6.952 B
`ddc84072e384`, **1.888★**), el catálogo equivalente del plano voluntario: 236 veces más estrellas.**

🔑 **Y el dato de vertical que de verdad decide:** el catálogo del plano obligado **es MIT** y el del plano
voluntario **es CC0-1.0** — **los dos CATÁLOGOS son permisivos, y casi nada de lo que catalogan lo es.**
📌 **Se puede forkear la lista; no se puede forkear la mitad de la lista.**

### Qué se customiza de verdad en un encargo de este plano

1. **Si el cliente es un operador obligado** (publica al PAN): **`cefriel/convergo`** EUPL-1.2 (13.931 B,
   `09ac4fdb5ce9`) hace **GTFS/GTFS-RT → NeTEx/SIRI**, que es la dirección del cumplimiento. **Se despliega
   como servicio externo y el producto del cliente no se contamina.**
2. **Si el cliente CONSUME** el PAN: **`entur/netex-gtfs-converter-java`** EUPL-1.2 (13.768 B,
   `09ac4fdb5ce9`) traduce a GTFS, **y a partir de ahí todo el ecosistema permisivo está disponible.**
3. **Si el cliente quiere operar un registro de paradas**: **`entur/tiamat`** es el único ejemplo en
   producción con código, **y su dueño es un operador estatal, no un proveedor.** ⚠️ **Eso significa que no
   hay proveedor del que comprar soporte: el encargo incluye mantener lo que se despliegue.**

## Pasada 91 — el vertical de DATOS: qué se compra, qué se forkea y qué hay que negociar (2026-12-28)

**La pregunta de diligencia vigente (obligación 94, nueva de la 90) tiene TRES partes: ¿hacia dónde apunta la
interfaz, quién se queda el valor, y PUEDE ESE ALGUIEN USARLA LEGALMENTE?** Esta pasada es entera la tercera.

| Plataforma / artefacto | Repo | Licencia (verificada al cuerpo) | Stars | Qué se customiza encima |
|---|---|---|---:|---|
| **Catálogo mundial de feeds** | [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | **Apache-2.0** (11.357 B, `175792518e4a`) | 358 | **El contenedor se forkea sin fricción.** Se usa como índice de cobertura y de frescura. 🔴 **Lo que NO se puede es redistribuir en bloque los datos que indexa: 0 de 3.795 fichas traen SPDX.** |
| **Agregador europeo** | [public-transport/transitous](https://github.com/public-transport/transitous) | **MIT + CC0-1.0 + AGPL-3.0-or-later** (REUSE; cuerpos **1.078 B · 7.048 B · 34.020 B**) — **clase: SOFTWARE el servicio, CONTENIDO las fichas** | 794 | ⚠️ **El AGPL-3.0-or-later del servicio es el eje de la decisión**: si el encargo se ofrece como SaaS al cliente, el fuente modificado se publica. **Las FICHAS de feed son CC0-1.0** (`REUSE.toml`: `path = "feeds/**.json"` → `SPDX-License-Identifier: CC0-1.0`): **la lista se puede tomar entera y sin condiciones.** |
| **Traducción de cumplimiento** | [cefriel/convergo](https://github.com/cefriel/convergo) | **EUPL-1.2** (13.957 B, `1550fdfe7f01`) | n/d | GTFS → NeTEx/SIRI. Servicio externo; el producto del cliente no se contamina. |
| **Traducción de consumo** | [entur/netex-gtfs-converter-java](https://github.com/entur/netex-gtfs-converter-java) | **EUPL-1.2** (13.793 B, `a87b08d6b67d`) | 13 | NeTEx → GTFS, y de ahí todo el ecosistema permisivo. |
| **Datos de ejemplo del perfil** | [entur/profile-examples](https://github.com/entur/profile-examples) | **CC-BY-4.0** (18.657 B, `2ab724713fda`) — **clase: CONTENIDO** | 18 | Fixtures de validación. **Atribución obligatoria; derivadas y uso comercial permitidos.** ⚖️ Obligación de producto: **atribuir en la interfaz del producto del cliente** — el deber viaja al entregable, no se queda en el repositorio. |

### 🔑 La partición de concesión del dueño que mejor concede, medida entera

**En `entur`, 18 de los 20 repositorios del plano llevan `EUPL-1.2` y los otros dos llevan `CC-BY-4.0`** —
`profile-examples` y `nordic-netex-documentation`. 🔑 **Dos capas, dos concesiones, el mismo dueño, y la
frontera cae exactamente donde el artefacto deja de ser CÓDIGO y pasa a ser CONTENIDO.** 📌 **Es el modelo a
copiar y se puede nombrar en una propuesta: el cliente que publica esquema + datos + herramienta no necesita
una licencia, necesita TRES, y la que va en los datos no es la que va en el código.**
🔴 **Y ni siquiera ese dueño lo cubre todo: `entur/netex-utils`, `entur/nordic-netex-ontology` y
`entur/entur-netex-ontology` NO CONCEDEN NADA — 40 sondas cada uno, 404 en las 120.**

### Qué se customiza de verdad en un encargo de este plano

1. **Si el cliente CONSUME datos de un PAN a escala**: 🔴 **el primer entregable no es código, es un
   INVENTARIO DE CONCESIONES.** Esta pasada cifra el trabajo: **1.685 feeds (44,40 %) cuyo campo de licencia
   es un URL a términos del proveedor, repartidos en 327 DOMINIOS DISTINTOS.** **Se presupuesta como
   diligencia legal por proveedor, no como integración.**
2. **Si el cliente quiere la lista y no los datos**: **`transitous` sirve sus fichas bajo CC0-1.0** — tómese
   entera, sin atribución y sin condición. **Es el camino barato y casi nadie lo sabe porque la concesión
   está en un `REUSE.toml` y no en un `LICENSE`.**
3. **Si el encargo es para un operador OBLIGADO a publicar**: el modelo de `entur` —EUPL-1.2 el código,
   CC-BY-4.0 los datos— **es el único ejemplo en producción del plano con las dos capas separadas y
   declaradas.** ⚠️ **Y sigue sin haber proveedor de soporte: el dueño es un operador estatal.**
4. 🔴 **Si el encargo necesita capa agentic propietaria, descártese `mater1996/travel-planning` por mucho que
   lidere en estrellas (355):** `PolyForm Noncommercial 1.0.0` **prohíbe el uso comercial**, y el índice de
   GitHub lo presenta como `NOASSERTION`.

## Pasada 92 — las plataformas reales del plano, ordenadas por lo que CONCEDEN y por lo que ya han demostrado en el tiempo (2026-12-28)

**La pregunta de esta pasada no era qué plataforma existe, sino cuál ha demostrado movimiento.** Lo que
sigue está ordenado por eso y cada fila lleva su concesión leída al cuerpo y **su clase**.

| plataforma | qué es | concesión LEÍDA AL CUERPO | ★ | veredicto de personalización |
|---|---|---|---:|---|
| [public-transport/transitous](https://github.com/public-transport/transitous) | Agregador multimodal europeo en producción (servicio público, feeds + enrutado) | **`REUSE.toml`: `feeds/**.json` CC0-1.0** (**BASE DE DATOS**), código **MIT** (1.078 B) y **AGPL-3.0-or-later** (34.020 B) — **clase MIXTA** | **794** | 🥇 **La base más sólida del vertical de transporte público.** **Atajo medido: si el alcance necesita LA LISTA y no los datos, las fichas van bajo CC0-1.0 declarado — se toman enteras, sin atribución.** 🔴 **Pero el componente AGPL obliga a aislarlo como SERVICIO EXTERNO si el producto del cliente es cerrado.** |
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | El padrón de padrones: 3.795 fichas de feed del transporte público mundial | **Apache-2.0** del CONTENEDOR (11.357 B, `175792518e4a`) — **clase SOFTWARE**; **sus filas NO** | 358 | **Se forkea y se extiende sin fricción.** 🔴 **Lo que contiene no se redistribuye en bloque: 0 SPDX en 57 puntos mensuales y 1.685 fichas cuyo permiso vive en 327 páginas web.** ⇒ **Úsese como ÍNDICE, nunca como fuente de permiso.** |
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | Skill de búsqueda y reserva (vuelos, hoteles, atracciones) sobre backend de Fliggy | **MIT** (`LICENSE` 1.070 B, huella `f455e1c24f7d`) — **clase SOFTWARE** | **1.320** | **La capa de distribución, con su límite escrito** (⚠️ **ya estaba en esta KB desde antes de esta pasada: se RE-VERIFICA al byte, no se descubre** — `92-D6`)**:** MIT cubre **el pegamento**; **el inventario de Fliggy es servicio externo con términos propios**. ⇒ **Se compone, no se absorbe.** |
| [entur/osm-to-netex](https://github.com/entur/osm-to-netex) | Conversor OpenStreetMap → NeTEx del operador nacional noruego | **EUPL-1.2** (13.793 B, `cuerpo_b` 13.768 B) — **clase SOFTWARE, COPYLEFT DÉBIL** | 2 | **Resuelve un paso concreto del plano obligado europeo.** EUPL-1.2 es **compatible con uso comercial** y su reciprocidad es **de fichero**, no viral: **se integra, declarando.** ⚖️ Obligación sobre el DATO (no sobre esta licencia): consume datos de **OpenStreetMap**, cuya **ODbL** obliga a **atribuir la fuente en el producto** y a **publicar la base derivada** si se redistribuye. **La licencia de este repositorio es otra y está en su propia celda: el deber viaja con el DATO, no con el código.** |
| [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | Guía de actividades por destino | **MIT** (1.072 B, huella `71495ea822f5`) — **clase SOFTWARE** | 120 | **Andamio de catálogo de actividades.** No es motor ni plataforma: se canibaliza el modelo de datos y se tira el resto. |

🔴 **Y lo que esta pasada añade a la lectura de plataformas, que es nuevo:** la pregunta «¿se puede
personalizar?» tiene **una tercera parte temporal**. `transitous` demuestra que **su campo de licencia creció
de 4,35 % a 35,09 % en 35 meses**; el catálogo demuestra que **el suyo lleva 57 puntos a cero**. ⇒ **Dos
plataformas igual de abiertas en el contenedor y OPUESTAS en la trayectoria de sus datos. Un informe que sólo
mire la licencia del repositorio las pondría en la misma fila.**

## Pasada 93 — las plataformas del plano ordenadas por **lo que su ESQUEMA permite declarar**, que es lo que decide si se pueden personalizar sin pleito (2026-12-28)

**La pasada 92 ordenó por trayectoria. Ésta ordena por una propiedad que ninguna tabla de licencias
captura: qué deja ESCRIBIR el formulario de la plataforma.** Dos plataformas igual de abiertas en el
contenedor y con el mismo campo opcional dan **0 %** y **100 %** según lo que ese campo ADMITE.

| plataforma | qué es | concesión LEÍDA AL CUERPO | ★ | veredicto de personalización |
|---|---|---|---:|---|
| [Traewelling/transitous-licenses](https://github.com/Traewelling/transitous-licenses) | Capa de anulación de licencias para datos GTFS: `licenses.json` con 232 fuentes y 45 licencias propietarias definidas, validador en CI y plantilla de PR dedicada | **CC0-1.0** (`LICENSE` 7.048 B, alta 2026-02-27) — **clase BASE DE DATOS / DEDICACIÓN AL DOMINIO PÚBLICO: los datos se toman enteros, sin atribución** | 5 | 🥇🥇 **EL ATAJO DE DILIGENCIA MÁS BARATO QUE ESTA KB HA MEDIDO EN 93 PASADAS.** Resuelve **232/232 = 100,00 %** de sus fuentes y está bajo CC0: **se clona, se consulta y se extiende sin negociar nada.** 🔴 **Su límite, declarado: cubre 232 fuentes, no las 4.315 de `transitous` ni las 3.795 del catálogo mundial** |
| [public-transport/transitous](https://github.com/public-transport/transitous) | Agregador multimodal europeo en producción | **`REUSE.toml`: `feeds/**.json` CC0-1.0** (**BASE DE DATOS**), código **MIT** (1.078 B) y **AGPL-3.0-or-later** (34.020 B) — **clase MIXTA** | **794** | 🥇 **Sigue siendo la base más sólida del vertical** y ahora con una razón de esquema: **separa `spdx_identifier`, `url`, `attribution_text` y `publisher` en CUATRO campos y valida el primero contra la lista SPDX real.** ⇒ **1.514/4.315 = 35,09 %.** 🔴 **El componente AGPL sigue obligando a aislarlo como servicio externo si el producto del cliente es cerrado** |
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | El padrón de padrones: 3.795 fichas del transporte público mundial | **Apache-2.0** del CONTENEDOR (11.357 B) — **clase SOFTWARE**; **sus filas NO** | 358 | **Se forkea sin fricción.** 🔴 **Pero su campo de licencia ADMITE SOLO URL y su CI RECHAZA un identificador SPDX**, así que **0/2.650 = 0,00 %** y el permiso de 1.858 fichas vive en páginas web ajenas. ⇒ **Úsese como ÍNDICE, jamás como fuente de permiso — y ahora se sabe que eso no va a cambiar solo** |
| [udondan/transitous](https://github.com/udondan/transitous) | CLI y servidor MCP sobre el agregador | **Apache-2.0** (`LICENSE` 11.357 B, alta 2026-11-27) — **clase SOFTWARE** | 1 | **La capa de acceso tipado que esta KB venía escribiendo a mano en cada receta.** Apache-2.0: uso comercial, modificación y concesión de patente, sin copyleft. 🔴 **1 estrella y 31 días de vida: se adopta como código a leer y forkear, no como dependencia con soporte** |

### 🔑 Lo que esta pasada añade a la pregunta «¿se puede personalizar?», y es una cuarta parte

La 92 añadió **la parte temporal** (¿mejora su campo?). Esta añade **la parte de ESQUEMA**: **¿qué deja
declarar la plataforma?** Las tres capas del mismo plano, con el mismo campo OPCIONAL en las tres:

```
catálogo mundial   urls.license         SOLO URL, SPDX rechazado por el CI   ->   0/2.650 = 0,00 %
transitous         license.spdx-identifier  validado contra la lista SPDX    ->   1.514/4.315 = 35,09 %
transitous-licenses  spdx O custom_license  no admite ficha sin resolver     ->   232/232 = 100,00 %
```

📌 **Ninguna de las tres OBLIGA a declarar: el campo es opcional en las tres. La diferencia entera está en
qué ACEPTA el campo y si algo aguas abajo lo USA.** ⇒ **Un informe que mirase sólo la licencia del
repositorio pondría a las tres en la misma fila, y las tres son encargos distintos.**

### Recomendación de personalización, con la decisión que cambia respecto de la 92

1. 🥇 **Si el encargo necesita saber bajo qué permiso está un feed concreto**: **empiécese por
   `transitous-licenses`**, no por el catálogo mundial. **CC0, 232 fuentes resueltas al 100 %, y acepta PRs
   de licencia por plantilla.** **Es la única de las cuatro capas donde aportar es barato y el resultado es
   inmediatamente reutilizable por todos.**
2. **Si el alcance es europeo y francés**, el paso sigue casi hecho: **985/1.080 = 91,20 % de las fuentes
   francesas ya traen `spdx-identifier`** (medido por la 92).
3. 🔴 **Si el alcance es norteamericano, NO se presupueste «rellenar el campo»: el campo no admite la
   respuesta.** El trabajo es **leer 327 páginas de términos** o **aportar el campo aguas arriba**, y ahora
   se sabe que **la petición ya está abierta (issue #1758, 2026-10-19) y sin implementar**.
4. **Si el encargo necesita capa agentic sobre transporte público**: hay **tres** servidores MCP permisivos
   e independientes (Apache-2.0, MIT, 0BSD) y **ninguno con más de 1 estrella**. ⇒ **Se elige por modelo de
   despliegue, se forkea, y NO se trata como dependencia con soporte.**
5. 🔴 **Sigue sin haber proveedor de soporte comercial en todo el plano de transporte público abierto.** Los
   dueños son **un operador estatal** (`entur`), **un proyecto comunitario** (`transitous`), **una ONG de
   datos** (MobilityData) y **una red social de trenes** (Träwelling). **Eso es una oportunidad de servicio y
   un riesgo de continuidad a la vez, y se dice en lugar de callarse.**

## Pasada 94 (2026-12-28) — el registro de permisos COMO vertical, y qué clase de documento lo sostiene

**`Traewelling/transitous-licenses` (CC0-1.0, `LICENSE` leído al cuerpo: 7.048 B) no es una plataforma de
operación: es un REGISTRO DE PERMISOS, y esta pasada lo trata como lo que un estudio compraría — un padrón
que se consume, se audita y se extiende por PR.** Censo completo medido: **45 licencias definidas · 232
fuentes**, validador propio en TypeScript, esquema JSON con `additionalProperties: false`.

### Qué clase de documento sostiene el permiso (los 45, con CERO red)

| clase documental | cuántas de 45 | qué es | qué hace un estudio con ella |
|---|---:|---|---|
| `CONDICIONES_DE_USO_PROPIETARIAS` | **31/45 = 68,89 %** | términos de uso o acuerdo de desarrollador | **se lee uno a uno; es el grueso del trabajo** |
| `SIN_RESOLVER` | **5/45 = 11,11 %** | ni nombre ni identificador resuelven la familia | **se abre a mano; clase contada APARTE, nunca dentro de una cota** |
| `LICENCIA_ABIERTA_NOMBRADA` | **4/45 = 8,89 %** | `Open Government Licence – Canada`, `– City of Ottawa`, `Otvorena dozvola (data.gov.hr)`, `Open Data License` | ✅ **la parte barata: familia conocida** |
| 🔴 `NO_LICENCIA_DECLARADA` | **3/45 = 6,67 %** | `no-license-dft`, `no-license-amtrak`, `no-license-odot` | 🔴 **el identificador DICE que no hay licencia** |
| 🔴 `NORMA_NO_LICENCIA` | **2/45 = 4,44 %** | `MTA Open Data Law (A1442-B/S4625-A)`, `Ustawa o dostępie do informacji publicznej` | 🔴 **una LEY no concede: describe un régimen de acceso** |

🔑 **5 de 45 = 11,11 % de las entradas de un registro de licencias NO SON LICENCIAS.** **Y pesan más de lo que
su proporción sugiere: las referencian 34 de 232 fuentes = 14,66 %**, porque `no-license-odot` sola arrastra
**15 fuentes** y la ley de Nueva York **9**. 📌 **Obligación 112: 11,11 % y 14,66 % son proporciones de cosas
DISTINTAS —entradas definidas y fuentes que las referencian— y por eso se publican con sus dos denominadores
pegados y nunca como una sola cifra.**

### 🔴 El criterio de admisión del registro: la DIRECCIÓN de la restricción (obligación 110)

El README de **`Traewelling/transitous-licenses`** **sí** enuncia requisitos legales para entrar en
**`proprietary_licenses`**, y van **HACIA** el permiso de redistribución, **no EN CONTRA** del uso comercial.
Literal, los cinco:

1. *«Must allow users to use, modify, and distribute the licensed work»* ⇒ **`proprietary_licenses` restringe
   HACIA: exige permitir usar, modificar y distribuir.**
2. *«Must not require users to pay royalties or fees»* ⇒ **restringe HACIA: libre de canon.**
3. *«Must not be specific to a product or technology»* ⇒ **restringe HACIA: no atada a un producto.**
4. 🔴 *«**May restrict the use of the licensed work in certain ways (e.g., non-commercial use only)**, but
   these restrictions must be clearly stated»* ⇒ **ADMITE EXPLÍCITAMENTE el «sólo uso no comercial».**
5. *«May restrict sub-licensing»* ⇒ **admite restringir la sublicencia.**

🔑 **La puerta del registro filtra por lo que el PROYECTO necesita —poder republicar el feed— y NO por lo que
un CLIENTE necesita —poder venderlo dentro de un producto—. Son dos puertas distintas y esta KB llevaba 93
pasadas tratándolas como una.** 🥇 **Estar en `proprietary_licenses` NO implica que se pueda usar
comercialmente: el criterio lo dice con todas las letras.**
🔴 **Y el criterio es INTERNAMENTE INCONSISTENTE, lo que impide aplicarlo mecánicamente:** el requisito 1
exige *permitir el uso* y el 4 permite *restringir el uso a no comercial*, mientras el 4 se remata con
*«must not violate the above requirements»*. **Las dos cláusulas no pueden ser ambas verdaderas de una misma
licencia no comercial.** ⇒ **No hay forma de decidir admisión por código contra este texto, y por eso la
clasificación por permiso NO se puede automatizar aunque se alcanzaran las 45 URLs.**
📌 **Segundo hallazgo del README, y contradice al esquema: dice que una licencia puede incluir «additional
notes», pero `schema.json` declara `additionalProperties: false` sobre `License` y sólo admite cuatro campos.
El documento promete una extensibilidad que el validador rechaza.**

---

## 2026-12-28 — pasada 95: **el vertical de datos de transporte, y el ERP que no existe**

### El vertical que las ocho consultas vuelven a confirmar que NO EXISTE

Undécima pasada preguntando por un **ERP/CRM de travel open source bajo licencia permisiva tipo MIT o
Apache-2.0 —es decir, que NO restrinja la distribución de un módulo propietario encima—**, y la respuesta no
cambia.
Lo que devuelve la consulta `open source platform travel ERP CRM MIT Apache`, leído y clasificado:

| Candidato | Licencia | Veredicto para un engagement |
|---|---|---|
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (11.906 B leídos, 1.192★, push 2026-12-26) | ✅ **La única base permisiva real. NO es de travel: es un ERP genérico de la ASF.** Los flujos de travel se construyen encima |
| **ERPNext** | GPL-3.0 (según su propia documentación) | 🔴 Copyleft fuerte: módulo propietario NO |
| **Icaro** (SourceForge) | GPL-2.0 | 🔴 Copyleft, y **no está en GitHub**: no se pudo leer la concesión por el canal de esta KB |
| **TravelCRM** (PyPI) | 🔴 **sin licencia declarada en el listado** | 🔴 No se publica como opción: **afirmación de tercero sin fichero** |
| **Travilo**, **PHPTravels** | 🔴 material de proveedor, sin concesión verificable | 🔴 Fuera |

🔑 **El hueco es estructural y ya es una conclusión, no una ausencia de búsqueda:** *no hay ERP de travel open
source permisivo, y el camino sigue siendo **Odoo (LGPL-3.0, módulos propietarios SÍ permitidos)** o **OFBiz
(Apache-2.0)** más módulos de dominio.* **Que la respuesta se repita once veces es información; dejar de
preguntar la convertiría en silencio.**

### 🥇🥇 El vertical que SÍ existe y esta pasada deja listo: la capa de datos de transporte

**No es una plataforma de hotel: es la infraestructura de datos sobre la que se monta un planificador, un
agente de movilidad o una diligencia de fuentes.** Todas las concesiones leídas por bytes:

| Pieza | Repo | Licencia (LEÍDA) | Papel en el stack |
|---|---|---|---|
| **Censo de feeds** | [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | 🔴 **AGPL-3.0** (código) · datos con atribución por catálogo | **6.958 feeds con URL + `country_code` + `state`.** El denominador del mundo |
| **Catálogo + espejo** | [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | ⛔ ~~CC0-1.0~~ → **Apache-2.0** (11.357 B, `58d1e17ffe51`, `main/LICENSE`), **leída de los bytes en la pasada 106**. Corrección de `106-P1b`: uno de los **2 errores reales en 67 filas CC**. La obligación sigue siendo atribución+NOTICE, no cesión al dominio público | **2.650 fuentes `schedule` con `urls.latest`: el único canal de descarga que funciona desde un entorno restringido** |
| **Validación** | [MobilityData/gtfs-validator](https://github.com/MobilityData/gtfs-validator) | **Apache-2.0** | Puerta de calidad de la ingesta |
| **Cliente tipado** | [raman325/aiomobilitydatabase](https://github.com/raman325/aiomobilitydatabase) | **Apache-2.0** | Paginación resuelta |
| **Caducidad** | [munimtechnologies/gtfs-world-expiry](https://github.com/munimtechnologies/gtfs-world-expiry) | **Apache-2.0** | `days_left` y `feed_end_date` sobre 3.615 feeds |
| **Ruteo encima** | [valhalla/valhalla](https://github.com/valhalla/valhalla) · [graphhopper/graphhopper](https://github.com/graphhopper/graphhopper) | **MIT** · **Apache-2.0** | Ya en esta KB desde la 1ª pasada |

🔴 **La asimetría de licencia que decide el diseño:** el **censo** es AGPL-3.0 y el **catálogo** es CC0-1.0.
⇒ **Úsese el catálogo como dependencia del producto y el censo como herramienta de análisis fuera del binario
entregado**, o resuélvase con legales. **La dirección de la restricción se nombra (obligación 110): AGPL-3.0
restringe la DISTRIBUCIÓN y la oferta como servicio del código derivado; no restringe el uso de los datos, que
van bajo su propia atribución.**

### 🔑 Lo que esta pasada cambia en la receta de diligencia de un vertical de datos

La 94 dejó escrito: *«¿trae el feed su propio `licenses.txt`?»*. **Medido: 0 de los 80 feeds ABIERTOS (`D3'`, por encima del `n_min_adopcion = 30` sellado).** La pregunta correcta,
ahora con bytes detrás, es **triple y en este orden**: **(1) `feed_license` en `feed_info.txt`** — fuera de la
norma pero **en uso en 6 de 17** —, **(2) `urls.license` del catálogo** — **12 de 28**, afirmación de un
tercero —, **(3) `licenses.txt`** — **0 de 80**, lo que la norma pide.
📌 **Un vertical de datos de transporte se audita con un lector de CSV, no con un abogado por fuente — pero
sólo si el lector mira los tres sitios.**

## 2026-12-29 — pasada 96: **el «Odoo» de este vertical existe, tiene 14.725★ y su licencia OBLIGA A LIBERAR EL SaaS** — `QloApps` es OSL-3.0, y esta KB no sabía nombrarla

> La pregunta de un vertical no es *«¿qué plataforma hay?»* sino *«¿se puede personalizar con
> AI encima y cobrar por ello?»*. Esta pasada la contesta leyendo los bytes de la licencia de
> las plataformas reales del plano, con el lector arreglado (`96-D4`, `96-D6`, `96-D7`).

### 🥇🥇🥇 `Qloapps/QloApps` — 14.725★, PMS hotelero completo, **OSL-3.0**

| qué | medido |
|---|---|
| repo | [Qloapps/QloApps](https://github.com/Qloapps/QloApps) |
| ★ | **14.725** — **la plataforma más estrellada de este vertical** |
| `pushed_at` | 2026-12-15 (vivo) |
| concesión LEÍDA | **OSL-3.0** — `develop:LICENSE.md`, **10.365 B** |
| rama por defecto | **`develop`** (no `main` ni `master`) |
| qué es | PMS + motor de reservas hotelero sobre la base de PrestaShop |

🔴 **Lo que hay que saber antes de proponerlo, y está en su sección 5:**

> *«**External Deployment.** The term "External Deployment" means the use, distribution, or
> communication of the Original Work or Derivative Works in any way such that the Original Work
> or Derivative Works **may be used by anyone other than You**, whether those works are
> distributed or communicated to those persons **or made available as an application intended
> for use over a network**. As an express condition for the grants of license hereunder, You
> must treat any External Deployment by You of the Original Work or a Derivative Work **as a
> distribution under section 1(c)**.»*

Y la sección 1(c) exige que las obras derivadas que se distribuyan **se licencien bajo esta
misma Open Software License**.

🔑 **⇒ OSL-3.0 es, en efecto práctico, una AGPL: montar QloApps personalizado como SaaS para un
cliente dispara la obligación de liberar las modificaciones.** Es OSI-aprobada y es *open
source* de verdad — **y no es incorporable en un producto cerrado**. Para un engagement eso
no la descarta: **cambia el modelo de negocio del entregable**, y es una conversación que se
tiene al principio o se tiene en legal al final.

🔴 **Y esta KB no podía tenerla porque ninguno de sus dos lectores sabía nombrar OSL-3.0**: el
de la 95 y el primero de ésta devolvían *«fichero sin concesión legible (10.365 B)»*.

### 🔴 La trampa de subcadena MÁS CARA del dominio, medida sobre este mismo fichero

El texto de la OSL-3.0 **contiene la subcadena `MIT` seis veces**: dentro de `liMITation` (×5),
`perMITs`, `perMIT` y `liMITations`. Medido:

```
  "MIT" in texto (ingenuo)        : True
  patron anclado "MIT License"    : False
  patron "Permission is hereby"   : False
  patron "Open Software License"  : True
```

🔑 **Un test `"MIT" in texto` publica «MIT» sobre una licencia de copyleft fuerte con cláusula
de red.** Es el mismo defecto que `96-D5` —`bus` dentro de `githubusercontent`— pero el precio
cambia de magnitud: allí produce ruido; **aquí recomienda al cliente incorporar en producto
cerrado algo que le obliga a liberar su SaaS.**

### Las plataformas reales de este vertical, por lo que CONCEDEN

| plataforma | repo | ★ | concesión LEÍDA | ¿se puede cerrar el derivado? | para qué sirve aquí |
|---|---|---|---|---|---|
| **Apache OFBiz** | [apache/ofbiz](https://github.com/apache/ofbiz) | 805 | **Apache-2.0** — `trunk:LICENSE`, 13.759 B | ✅ **SÍ** | El único ERP permisivo del listado. No es de viaje: hay que construir los flujos encima 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) |
| **EspoCRM** | [espocrm/espocrm](https://github.com/espocrm/espocrm) | 3.762 | **AGPL-3.0** — `master:LICENSE.txt`, 34.522 B | 🔴 NO (red) | CRM extensible; sirve de capa de cliente para una agencia |
| **QloApps** | [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | **14.725** | 🔴 **OSL-3.0** — `develop:LICENSE.md`, 10.365 B | 🔴 NO (red, vía §5) | **PMS + motor de reservas hotelero.** Lo más parecido a un «Odoo hotelero» que existe |
| **Transitous** | [public-transport/transitous](https://github.com/public-transport/transitous) | 794 | 🥇 **AGPL-3.0-or-later (código) + CC0-1.0 (`feeds/**.json`)** | ⚠️ **los DATOS sí** | Agregador de feeds. **El censo es dominio público aunque el código sea AGPL** |
| **Mobility Database** | [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | 358 | **Apache-2.0** — `main:LICENSE`, 11.357 B | ✅ **SÍ** | El censo mundial de feeds: 3.794 filas, con código de país de primera clase |

### 🔴 Lo que los listados recomiendan en esta categoría y NO conviene tomar sin leerlo

Las cuatro consultas globales de esta pasada devolvieron, para *«open source platform travel
ERP CRM MIT Apache»*, sobre todo páginas de vendedor y directorios. De lo citable:

- **ERPNext** aparece recomendado como alternativa: es **GPL-3**, copyleft, **no** MIT ni
  Apache. No es un error de la fuente, pero el titular *«MIT Apache»* de la consulta no se
  cumple en el resultado.
- **Icaro** (SourceForge), presentado como gestor para agencias de viaje y turoperadores:
  **GPLv2** según su propia ficha.
- **PHPTravels** se publicita como *self-hosted* en la misma categoría: **es producto
  comercial** con acceso al código, no software libre. Sus páginas enumeran «MIT, GPL,
  Apache-2.0» **sin decir cuál aplica a qué**, que es exactamente la forma de una afirmación no
  verificable.
- **travelcrm** (PyPI, plataforma CRM en Pyramid para agencias): **su ficha no declara
  licencia**. No se escribe «no tiene»: **no se encontró** (obligación 82).

📌 **Regla del vertical, confirmada otra vez: en esta categoría la estrella no predice el
permiso.** La plataforma con 14.725★ es la más restrictiva de las cinco, y la que un estudio
puede cerrar —OFBiz, Apache-2.0— tiene 805★ y ni siquiera es de viaje.


## Pasada 97 (2026-12-29) — la consulta de plataformas devolvió el mismo inventario de la 96, y eso ya es un dato

La consulta obligada `open source platform travel ERP CRM MIT Apache` devolvió **exactamente los mismos cuatro
artefactos que esta KB ya tenía medidos**, más uno nuevo que tampoco está en GitHub:

| artefacto | lo que la fuente dice hoy | lo que esta KB midió |
|---|---|---|
| **PHPTRAVELS** | *«a travel CRM… MIT, GPL, Apache-2.0 and similar»* | 🔴 **producto comercial con acceso al código.** Enumera licencias **sin decir cuál aplica a qué** — la forma exacta de una afirmación no verificable |
| **ICARO** (SourceForge) | *«GNU General Public License version 2.0 (GPLv2)»* | ✅ coincide con lo publicado aquí |
| **TravelCRM** (PyPI, Pyramid) | *«the listing didn't state its license»* | ✅ coincide: **no se encontró**, que no es «no tiene» (obligación 82) |
| 🆕 **Travilo** (SourceForge) | booking, ticketing, finanzas, gestión B2B de agentes y CRM | ⚠️ **la ficha no declara licencia y no hay repositorio de GitHub**: no se publica fila hasta leer una concesión |
| **Odoo / ERPNext** | *«Odoo's license wasn't confirmed in these results»*; ERPNext **GPL v3** | 📌 la propia fuente **declara que no confirmó** la de Odoo. Se registra la abstención, no se rellena |

📌 **Regla del vertical, confirmada por sexta vez y ahora con un mecanismo: en esta categoría la fuente
secundaria no mejora.** Tres pasadas seguidas preguntando lo mismo devuelven el mismo cuadro, y **el valor ya
no está en volver a preguntar, sino en que esta KB puede CONTRASTAR la respuesta contra bytes leídos.** La
plataforma de 14.725★ (QloApps) sigue siendo la más restrictiva de las cinco (**OSL-3.0**, con la cláusula de
despliegue externo de su §5), y la que un estudio puede cerrar —**OFBiz, Apache-2.0**— sigue teniendo 805★ y
sin ser de viaje.

🔴 **Y una consecuencia nueva del plano de esta pasada, directamente aplicable a la elección de plataforma:**
cuando una plataforma vertical trae **datos de ejemplo, catálogos o padrones** en el mismo árbol que el código,
**hay que mirar si tienen fichero propio antes de suponer que heredan la licencia del repositorio.** Medido:
de 104 repositorios del sustrato, **uno** (`jpatokal/openflights`) separa datos y código por fichero, y lo hace
en la dirección que **amplía** lo utilizable —datos `ODbL-1.0` bajo código `AGPL-3.0`—. **Suponer herencia le
habría costado a un engagement un dataset de 1.693★ que sí puede usar.**

## Pasada 98 (2026-12-29) — la consulta de plataformas devuelve el mismo inventario por TERCERA vez, y esta pasada puede decir qué licencia tiene cada pieza sin volver a preguntar

La consulta obligada `open source platform travel ERP CRM MIT Apache` devolvió, un ciclo más, **cero plataformas
nuevas de GitHub**. Lo que trajo:

| lo devuelto | dónde vive | licencia | ¿utilizable por un estudio? |
|---|---|---|---|
| **ICARO** — gestión para agencias y turoperadores | SourceForge, **no GitHub** | **GPLv2** | copyleft fuerte; no entra en el criterio MIT/Apache/BSD |
| **travelcrm** — CRM Pyramid para empresas de viaje | PyPI | **no declarada en la fuente** | ⚠️ **no se afirma nada sin leer el cuerpo** |
| **Travilo** — reservas, ticketing, finanzas, B2B, visados | SourceForge | **no declarada en la fuente** | ⚠️ ídem |
| **PHPTravels** «open source» | web de proveedor | *«MIT, GPL, Apache-2.0 y similares»* | 🔴 **página de marketing con edición Pro de pago: la licencia depende de la EDICIÓN, y la fuente no la distingue** |
| **ERPNext** | GitHub | **GPL-3.0** | copyleft; el ERP genérico, no de viaje |

🔑 **Tres pasadas preguntando lo mismo devuelven el mismo cuadro, y el valor ya no está en volver a preguntar.**
La plataforma más estrellada del vertical sigue siendo **QloApps (14.725★, OSL-3.0** con su cláusula de
despliegue externo**)**, y la que un estudio puede cerrar sigue siendo **Apache OFBiz (Apache-2.0, 805★)**, que
no es de viaje. **Nada de eso se ha movido.**

### 🔴 Lo que esta pasada SÍ añade a la elección de plataforma, y es nuevo

**Antes de descartar una plataforma por su licencia, compruébese que el lector sabe leerla.** Medido esta
pasada: **6 familias que las tablas de esta KB publican —`UPL-1.0`, `MIT-0`, `Etalab-2.0`, `CC-BY-3.0-IGO`,
`EUPL-1.1` y `OLFL-1.3`— no las resolvía su propio lector** (`98-D5`), y **dos repositorios del plano de carga
aérea estaban publicados como «ilegible» siendo `UPL-1.0`**, que es **más permisiva que MIT**.

🔑 **La consecuencia para una elección de plataforma es directa y va en la dirección cara:** un filtro
automático que descarte lo que su lector no resuelve **descarta lo permisivo junto con lo desconocido**, y
«no se encontró» no se parece a un error. 🔴 **Regla operativa: `ILEGIBLE` y `SIN CONCESIÓN` son estados
distintos y el segundo nunca se deriva del primero.**

📌 **Y la regla de la 97 sigue vigente y esta pasada la confirma sobre más repositorios:** cuando una plataforma
trae **datos, catálogos o padrones** en el mismo árbol que el código, **hay que mirar si tienen fichero propio
antes de suponer que heredan la licencia del repositorio.** Medido sobre `98-M2` = 105: **sólo
[jpatokal/openflights](https://github.com/jpatokal/openflights) separa datos y código por fichero en la
dirección que AMPLÍA lo utilizable** (datos `ODbL-1.0` bajo código `AGPL-3.0-only`). **Suponer herencia cuesta
un dataset de 1.693★ que sí se puede usar.**

## 🏭 Pasada 99 (2026-12-29) — **la columna «Licencia» de estas tablas no es un campo: es PROSA, y se midió**

> Censo completo de **620 tablas** con columna de licencia en los 8 ficheros ⇒ **3.579 celdas**, **509 valores
> distintos**. 🔴 **Detectadas por POSICIÓN** (cabecera con separadora debajo), **no por forma** (`98-D6`).

| clase del valor publicado | valores | celdas |
|---|---|---|
| identificador de licencia que el lector resuelve | **84** | **2.454** |
| **declaración de AUSENCIA** (`NINGUNA`, `SIN CONCESIÓN`, …) | **46** | **505** |
| **familia DESNUDA, sin versión** (`Apache`, `GPL`, `EUPL`) | **11** | **95** |
| prosa, cifras, slugs y celdas que no declaran licencia | **368** | **525** |

🔑 **Para una plataforma vertical esto es lo accionable: el 14,1 % de las celdas de licencia de esta KB son
declaraciones de AUSENCIA, y hasta esta pasada se archivaban junto a «no lo leí».** Para un estudio
**«no hay permiso» y «no lo comprobé» son respuestas OPUESTAS**: la primera cierra la puerta, la segunda es una
tarea. **Ahora se distinguen** (`AUSENCIA:NINGUNA` contra `DESCONOCIDO:`).

### 🔴 Y lo que NO se arregla, a propósito: **`Apache` a secas no es una licencia**

**95 celdas** publican una familia **sin versión**: `Apache` (44), `GPL` (16), `EUPL` (14), `AGPL` (5),
`MPL` (4), `BSD` (4), `CC BY` (4). 🔑 **El lector tiene RAZÓN al negarse a resolverlas, y el defecto está en la
PUBLICACIÓN, no en el lector:** GPL-2.0 y GPL-3.0 son **incompatibles entre sí**, y `-only` contra
`-or-later` **cambia quién puede relicenciar**. Se marcan `INFRAESPECIFICADA:` **en vez de adivinar una
versión**. 🔴 **Para una plataforma que se va a customizar, «Apache» sin versión no permite firmar nada.**

### 📌 La regla de la 97 y la 98, confirmada otra vez sobre el plano de ésta

Cuando una plataforma trae **datos o padrones** junto al código, hay que mirar si tienen fichero propio. Esta
pasada lo vuelve a tocar por el lado de la grafía: **[unseen1980/awesome-travel](https://github.com/unseen1980/awesome-travel)**
(421★, índice de APIs de viaje) **declara MIT en `LICENCE` —grafía británica— y en ninguna de las otras 18
grafías probadas.** 🔴 **Suponer ausencia tras 3 sondas habría descartado un índice de proveedores usable.**

## 🏭 Pasada 100 (2026-12-29) — **el único repositorio nuevo de las ocho consultas es un back-office de agencia con GDS, y el filtro de pertenencia de esta KB lo habría tirado**

### 🆕 La fila nueva, verificada entera

| Plataforma | Repo | Licencia (verificada) | Stars | Último push | Stack | Caso de uso |
|---|---|---|---|---|---|---|
| Travel Agency Software Solution | [`imcody/ASP.NET-MVC-Customer-Billing-Management`](https://github.com/imcody/ASP.NET-MVC-Customer-Billing-Management) | **MIT** — `master/LICENSE`, 1.075 B, sha256 `ec7933fa4ceb`, «Copyright (c) 2019 Tarek Ibne Showkot» | **85** | 🔴 **2019-04-14** | ASP.NET MVC (.NET Framework) | CRM, **ticketing con Amadeus / Galileo / Sabre**, facturación, contabilidad y nóminas para agencias minoristas y corporativas |

**Verificación, canal por canal:** `ls-remote` **resuelve** · `raw` **200** en `master/LICENSE` ·
título **`MIT License`** leído del fichero · `search/repositories` confirma **85★**, `license.spdx_id` **MIT**
(coincide con los bytes) y `pushed_at` **2019-04-14**.

🔴 **Y SE DICE LO QUE ESTO ES Y LO QUE NO ES.** Lleva **más de siete años y medio sin un commit**. **No es una
base sobre la que construir**: el stack es .NET Framework, no .NET moderno. **Es una referencia de MODELO DE
DOMINIO** — es, por lo que esta KB ha barrido en 100 pasadas, **el único código abierto y permisivo que modela
el back-office completo de una agencia de viajes con los tres GDS nombrados**. 🔑 **Para un engagement vale
como mapa de entidades (reserva, billete, comisión, liquidación BSP), no como punto de partida de código.**

### 🥇 Y el hallazgo de método que trae esta fila: **el filtro de pertenencia de esta KB lo descarta**

La sonda de ruido decide que un repositorio es de la industria si una palabra de dominio aparece **en el slug**
(`FUERTE`) y, si sólo está en la descripción, lo marca `DEBIL` — y **sólo cuenta los `FUERTE`**.

```
slug: imcody/ASP.NET-MVC-Customer-Billing-Management
palabras de dominio en el slug: NINGUNA   ->  FUERTE = False
```

🔑 **Un back-office de agencia con integración Amadeus/Galileo/Sabre, 85★ y MIT, clasificado como «no es de la
industria» por su nombre.** 🔴 **Es el reverso exacto de `jdpangilinan02/family-book`**, que esta KB ya
documentó: allí un nombre que sonaba a viajes no lo era; **aquí un nombre que no suena a nada lo es del todo.**
⇒ **`Patrón 136`**, y la consecuencia regional está escrita en `intel/market.md` → `### LATAM`: **el filtro que
mira el slug en inglés es el que vuelve invisible el inventario hispanohablante.**

### 🔧 Cinco filas de esta tabla corregidas: `EUPL` → `EUPL-1.2`

De las 95 celdas con familia desnuda, **5 publicaban `EUPL` a secas y las cinco resuelven a `EUPL-1.2`**
leyendo el fichero (13.818–14.167 B, cinco ficheros **distintos**, ninguno coincide con otro en bytes):
[`eurostat/eurostat-map`](https://github.com/eurostat/eurostat-map) ·
[`es-ine/mcp`](https://github.com/es-ine/mcp) ·
[`gematik/api-ncpeh`](https://github.com/gematik/api-ncpeh) ·
[`tmfg/digitraffic-road`](https://github.com/tmfg/digitraffic-road) ·
[`datex2-tools/datex2-xml2json`](https://github.com/datex2-tools/datex2-xml2json).

🔴 **Para una plataforma que se va a customizar esto no es cosmético: la EUPL-1.1 y la 1.2 difieren en el
artículo de compatibilidad.** **La 1.2 admite combinar con AGPL-3.0; con «EUPL» a secas no se puede decidir.**
🥇 **Y las cinco son organismos públicos de la UE** — ver `intel/market.md` → `### EMEA`: **la EUPL es la única
familia de licencia de este corpus que trae región.**

### 📌 La consulta de plataformas devuelve el mismo inventario por CUARTA vez

`open source platform travel ERP CRM MIT Apache` devolvió lo ya publicado: **iCaro** (GPLv2, SourceForge, no
GitHub) · **Travilo** (licencia no declarada en la fuente) · **TravelCRM** (Pyramid, licencia no declarada) ·
**PHPTRAVELS** (⚠️ **material de proveedor, producto comercial**) · y **QloApps**, que esta KB ya tiene medido
en **OSL-3.0** con 111 menciones. 🔑 **Cuarta pasada con el mismo resultado: el vertical de viajes NO tiene un
ERP/CRM abierto y permisivo de referencia.** **Lo permisivo de la categoría es general (Odoo, ERPNext bajo
copyleft; «AI-native CRM/ERP» MIT pero no vertical), y lo vertical es copyleft o cerrado.** **Se declara por
cuarta vez porque la ausencia repetida y medida es un dato de arquitectura: en travel, el vertical se
construye, no se adopta.**

---

## 🏭 Pasada 101 (2026-12-29) — **la consulta de plataformas devuelve el mismo inventario por QUINTA vez, y esta pasada deja de llamarlo «hueco» para llamarlo por su nombre: una DECISIÓN DE ARQUITECTURA**

`open source platform travel ERP CRM MIT Apache` devolvió, por quinta pasada consecutiva, exactamente lo ya
publicado: **iCaro** (GPLv2, SourceForge, no GitHub) · **Travilo** (licencia no declarada en la fuente) ·
**TravelCRM** (Pyramid, licencia no declarada) · **PHPTRAVELS** (⚠️ **material de proveedor, producto
comercial**) · **QloApps** (OSL-3.0, ya medido, 347 menciones aquí) · **ERPNext** (GPLv3) · **Twenty**
(BSL-1.1, **que no es open source aprobada por la OSI**).

### 📌 Lo único nuevo de la quinta repetición, y es una precisión que faltaba

La fuente de esta pasada nombra **[`apache/ofbiz`](https://github.com/apache/ofbiz)** como *el* candidato
Apache-2.0 de la categoría. **Ya está publicado en esta KB (18 menciones)** y no se le añade fila.
🔑 **Pero sirve para cerrar la frase con precisión:** OFBiz es **Apache-2.0 y es un framework de ERP
generalista**; no trae ni una entidad de viaje. **Adoptarlo para travel no es «partir de algo que ya opera una
agencia»: es partir de un framework vacío con contabilidad.**

**El patrón de cinco pasadas, dicho de una vez:**

| capa | lo permisivo | lo vertical |
|---|---|---|
| ERP/CRM **generalista** | ✅ **Apache OFBiz** (Apache-2.0), «AI-native CRM» MIT | ❌ no sabe nada de viajes |
| ERP/CRM **de viajes** | ❌ iCaro GPLv2 · QloApps OSL-3.0 · Travilo y TravelCRM sin declarar · PHPTRAVELS comercial | ✅ modela reservas, proveedores, documentación |

🔴 **Quinta medición del mismo resultado: en travel, lo permisivo es generalista y lo vertical es copyleft o
cerrado. No hay una celda llena en la diagonal.** 🔑 **Eso deja de ser un hueco de inventario y pasa a ser un
dato de arquitectura con consecuencia presupuestaria: en este vertical el dominio SE CONSTRUYE. La pregunta de
un engagement no es "¿qué adoptamos?" sino "¿sobre qué contabilidad lo montamos?"** — y la respuesta permisiva a
*esa* pregunta sí existe, y es OFBiz.

📌 **Y la precisión de licencia que esta KB ya pagó por aprender, aplicada aquí:** **OSL-3.0 (QloApps) obliga a
liberar el SaaS** — el despliegue como servicio cuenta como distribución. **BSL-1.1 (Twenty) no es open source.**
**GPLv2 (iCaro) y GPLv3 (ERPNext) son incompatibles entre sí.** **Ninguna de las cinco pasadas podía haber dicho
esto sin leer las concesiones una por una, y es lo que vale de haberlas leído.**

### 🔴 Hueco declarado de esta pasada, en su sitio

**Travilo y TravelCRM siguen sin licencia declarada EN LA FUENTE, quinta pasada.** 🔴 **Se escribe «SIN
DECLARACIÓN EN LA FUENTE CONSULTADA», no «sin licencia»**: no se ha probado el árbol de ninguno de los dos, y
esta KB ya pagó por confundir *ausencia de fichero en las grafías probadas* con *ausencia de concesión*
(`89-D9` de `retail`: `LICENCE` británico; `100-D1`: la CC BY cuyo título no dice «Creative Commons»).
**Instrumento disponible y no corrido aquí por presupuesto: `compose/pasada101_lector_concesion.py`, 16 grafías
× 2 ramas.** ⇒ **nominación para la 102.**

## Pasada 102 (2026-12-29) — **dos celdas de licencia de este fichero, cerradas leyendo los bytes; y una que NO se puede cerrar porque el que calla es el organismo europeo**

### ✅ `tmfg/digitraffic-road` — **EUPL-1.2**, cerrada

La fila de **Digitraffic** (Fintraffic, el servicio nacional finlandés de dato vial) decía `**EUPL**, 13.827 B /
`6fc9e709ccbf``. Leído `master/LICENSE.txt`: **13.827 B, `6fc9e709ccbf`** — la huella **reproduce exacto** — y
el título es *European Union Public Licence v1.2*. ⇒ **la celda pasa a `EUPL-1.2`.**
📌 **Es la única de las diez celdas que traía ya su huella publicada, y por eso fue la más barata de cerrar:
una huella con ruta y rama (obligación 117) convierte una re-verificación en un `curl` y un `sha256sum`.**

### 🔴 `eurostat/restatapi` — **`EUPL` a secas, y la fuente es Eurostat**

`master/DESCRIPTION` (**1.120 B, `16bc1b8c0d02`**) declara literalmente **`License: EUPL`**, sin versión.
🔑 **La celda de esta KB era FIEL: el que no declara versión es el upstream, y el upstream es el propio
organismo de la Unión Europea que publica la EUPL.** ⇒ **se anota `⚠️ desnuda EN LA FUENTE` en vez de inventar
`EUPL-1.2`**, porque **la EUPL tiene 1.1 y 1.2 con textos distintos y elegir por el lector es fabricar un dato.**
🔴 **Y la lección de clasificación: «desnuda» tenía DOS causas opuestas —el LECTOR o la FUENTE— y hasta hoy
esta KB las tenía en el mismo cajón.** Un componente cuya versión no se puede escribir **porque nadie la
declaró** es un riesgo real de compliance; uno cuya versión **el extractor se comía** no lo era nunca.

### 🔴 Hueco declarado de esta pasada, en su sitio

**Travilo y TravelCRM siguen sin licencia declarada EN LA FUENTE, sexta pasada.** 🔴 **Se escribe «SIN
DECLARACIÓN EN LA FUENTE CONSULTADA», no «sin licencia»** — y esta pasada añade la razón nueva de por qué esa
distinción no es pedantería: **`ruby-ije` acaba de demostrar, en esta misma pasada, que un repositorio sin
fichero de licencia en 32 grafías PUEDE declarar su concesión en el `gemspec`.** **Instrumento disponible y no
corrido sobre los dos por presupuesto: `compose/pasada102_lector_concesion.py` + lectura del manifiesto de
paquete.** ⇒ **nominación para la 103.**

### 🆕 Lo que el barrido en castellano y portugués dice del VERTICAL, y es un cero útil

**56 repositorios de la industria** devueltos por `reservas · agencia de viajes · facturacion · turismo ·
passagens · hospedagem`, y **ni uno es una plataforma vertical customizable**. El reparto: **51 de 1–4★**,
**4 de 5–19★**, **1 de ≥20★ que no es travel**. Los cuatro de 5–19★ son
[`LiamVitor/hotel-management-system`](https://github.com/LiamVitor/hotel-management-system) (6★, gestión de hotel
y pousada en Python), [`brunoteixeiralc/bsb_track_price`](https://github.com/brunoteixeiralc/bsb_track_price)
(6★, monitor de pasajes desde Brasilia), [`Medeiroshenrique/international-flight-booking-api`](https://github.com/Medeiroshenrique/international-flight-booking-api)
(5★, API de pasajes en ASP.NET) y [`alejoxpp/Aventura-Global-Senda-Explorer`](https://github.com/alejoxpp/Aventura-Global-Senda-Explorer)
(5★). ⛔ **Los cuatro, SIN CONCESIÓN LEGIBLE EN 32 SONDAS.**
🔑 **Para un engagement en LATAM eso cierra una pregunta que esta KB venía dejando abierta: no existe un
«QloApps hispanohablante» que forkear.** **La recomendación defendible es localizar `QloApps` u `Odoo`, no
buscar una base regional que el canal, ahora sí en su idioma, demuestra que no está publicada.**

## Añadido pasada 103 (2026-12-29) — una vertical de DESTINO, y el cierre de `Travilo`/`TravelCRM` tras seis pasadas

> El barrido CJK aporta la pieza que faltaba del lado **destino** (no alojamiento, no agencia).

| Plataforma | Repo | Licencia **(verificada leyendo el fichero)** | Stars | Stack | Caso de uso |
|---|---|---|---|---|---|
| **EVA-2 / 智慧景区** | `github.com/Fankekeke/EVA-2` | ✅ **Apache-2.0** · 11.357 B · `c71d239df917` · `master/LICENSE` | 65 | SpringBoot + Vue + MySQL | Gestión de **zona turística**: venta de entradas, puntos de interés, servicios y personal de la zona. **Customizable con capa agentic de aforo, recorrido recomendado y precio dinámico de entrada** |
| **Hotel Information Management System** | `github.com/ranxi2001/Hotel-information-management-system` | ✅ **MIT** · 1.065 B · `7289cdac5ac6` · `main/LICENSE` | 129 | PyQt5 + Python + MySQL 8 | PMS de escritorio con **modelo de datos documentado**. Útil como **referencia de esquema** más que como producto a desplegar |

### 🔴 `Travilo` y `TravelCRM`: SEXTA pasada, y ahora con la razón EXACTA en vez de «sin declaración en la fuente consultada»

La nominación 4 de la 102 pedía *«leer el manifiesto de paquete de Travilo y TravelCRM»*. **Se intentó y el
resultado es un LÍMITE DE CANAL, declarado antes de medir y confirmado al medir:**

| artefacto | dónde vive | por qué este entorno no lo resuelve |
|---|---|---|
| **Travilo** | **SourceForge**, no GitHub | **No hay manifiesto de ecosistema que leer**: no es un paquete publicado, es una descarga. `Patrón 144` sólo aplica a repos con manifiesto |
| **TravelCRM** | **PyPI** (`travelcrm 0.6.4-beta2`), no GitHub | Es un paquete **Python** y sí tiene manifiesto en principio, **pero la consulta obligada devuelve la ficha de PyPI sin campo de licencia visible** |
| **iCaro** | **SourceForge** | ✅ **Resuelto y ya publicado: GPL-2.0**, confirmado otra vez por la consulta global de esta pasada |

🔑 **La conclusión que sí se puede escribir, y es la misma que esta KB lleva midiendo seis pasadas con otras
palabras: el vertical travel NO TIENE un ERP/CRM abierto y permisivo.** La consulta global
`open source platform travel ERP CRM MIT Apache` de esta pasada devuelve, literalmente, **un único Apache-2.0
confirmado: Apache OFBiz**, que es un framework de negocio **genérico**, no de viaje. **Lo específico del
vertical es GPL (iCaro, ERPNext) o no declara (Travilo, TravelCRM, PHPTravels con tier comercial).**
⇒ **La recomendación defendible para un engagement no cambia: localizar `QloApps` u `Odoo`, o partir de
`OFBiz` si el requisito es permisivo de verdad.** 🔴 **Y se cierra la nominación 4 como «no ejecutable por este
canal», no como «sin licencia»** (obligación 82: *no existe o no es alcanzable*).

## 🏭 Pasada 104 (2026-12-29) — 🥇🥇 **el único ERP/CRM de viaje nuevo en seis pasadas es NO COMERCIAL, y los tres canales de esta KB lo dicen todos mal**

> **La consulta obligada de plataformas devuelve el mismo inventario por SEXTA vez** (OFBiz Apache-2.0,
> ERPNext GPL-3.0, Odoo CE LGPL-3.0, QloApps OSL-3.0, iCaro GPLv2, Travilo y TravelCRM fuera de GitHub,
> PHPTravels con *tier* comercial). **Eso ya no es un hueco: es la DECISIÓN DE ARQUITECTURA que la 101
> nombró** — este vertical no tiene un «Odoo propio» permisivo, y la recomendación defendible sigue siendo
> **localizar `QloApps` u `Odoo`, o partir de `OFBiz` si el requisito es permisivo de verdad.**
> 📌 **Lo nuevo de esta pasada no vino de esa consulta, sino del re-corrido del barrido es/pt** (nominación 1b).

| Plataforma | Repo | Licencia **leída del fichero** | Stars | Stack | Veredicto para un engagement |
|---|---|---|---|---|---|
| **erp-agencia-viajes** | `github.com/cgarza880615/erp-agencia-viajes` | 🔴 **PolyForm Noncommercial 1.0.0** · 5.419 B · `2092c40f44a5` · `main/LICENSE.md` | 2 | FastAPI + SQLite + asistente IA integrado | 🔴 **NO UTILIZABLE en trabajo de cliente.** Es ERP/CRM de agencia de viajes pequeña **con asistente IA ya integrado** —exactamente la forma que este vertical pedía— **y su licencia prohíbe el uso comercial.** Sirve como **referencia de modelo de datos**, nunca como base |
| **agencia-viajes-sqlserver** | `github.com/fybersec/agencia-viajes-sqlserver` | ✅ **MIT** · 1.065 B · `027ec2ee4dc7` · `main/LICENSE` | 1 | SQL Server | Esquema de base de datos de agencia de viajes, documentado paso a paso. **Pequeño, pero es MIT y es un MODELO DE DATOS del vertical**, que es lo que escasea |
| **price_prediction** | `github.com/reulison/price_prediction` | ✅ **MIT** · 1.072 B · `be04f993e748` · `main/LICENSE` | 1 | Python / regresión | Modelos de regresión para **precio de billete aéreo**. Fila de *pricing*, el plano que el vertical monetiza |

### 🔴 Los TRES canales fallan sobre la misma fila, y cada uno de una forma distinta

| canal | qué dice de `erp-agencia-viajes` | qué es |
|---|---|---|
| campo `license` de la **API de GitHub** | **`NOASSERTION`** | «no lo he resuelto» — indistinguible de un MIT no detectado |
| **lector de concesiones** de esta KB (18 grafías × 2 ramas) | **`SIN FAMILIA RECONOCIDA`** | encontró el fichero y **no supo leerlo** |
| **los bytes** | **PolyForm Noncommercial License 1.0.0** | 🔴 **prohíbe el uso comercial** |

🔑 **Las tres respuestas son compatibles con «probablemente se puede usar», y la verdad es «no se puede».**
⇒ **PolyForm Noncommercial es la SÉPTIMA familia de declaración que este corpus encuentra y la primera
NO COMERCIAL.** Se añade a la lista que el lector debe conocer (`Patrón 149`).
📌 **El fichero abre con un `Required Notice:` con el copyright del autor antes del título de la licencia** —por
eso el regex de familia, que busca el título al principio, no lo alcanzó. **El nombre del autor y su correo van
en ese encabezado y aquí no se reproducen: es un dato personal de un tercero, no un dato de licencia.**
🔴 **Y la asimetría que importa para un estudio: `NOASSERTION` se ha medido tres veces en esta KB en dirección
RESTRICTIVA (un permisivo leído como dudoso) y ahora UNA en dirección PERMISIVA (un NO COMERCIAL leído como
dudoso). El campo no tiene sesgo: no tiene SEÑAL.**

---

## 2026-12-29 — pasada 105: el estrato de **CHANNEL MANAGER**, que esta KB nombraba y no tenía

> 🔴 **MARCA DE RETRACTACIÓN — pasada 124 (`124-P1`).** Este bloque recomienda **el módulo**
> como sitio de la extensión de QloApps. **`Patrón 233` invalidó la premisa y `Receta P123-1`
> la reemplaza:** el motor de reserva (`modules/hotelreservationsystem`) se entrega bajo un
> **EULA comercial de Webkul Software Pvt. Ltd. que prohíbe las obras derivadas**, no bajo la
> AFL-3.0 que este fichero publica. **Léase con `Receta P123-1` al lado.**

Trece pasadas de recetas de esta KB citan *«channel manager»* como pieza del plano hotelero —QloApps lo trae
dentro— **sin una sola fila propia de código de channel manager independiente**. La aguja de artefacto
`hotel channel manager` (`total_count` **80**) lo destapa. **Licencia leída del fichero con el lector extendido.**

| Plataforma | Repo | Licencia (leída) | ★ | Stack | Caso de uso |
|---|---|---|---|---|---|
| **OmniHost PMS** | [ForrestNight17/omnihost-pms](https://github.com/ForrestNight17/omnihost-pms) | ✅ **MIT** · 1.068 B · `be3e8b76369f` · `main/LICENSE` | 2 | Node.js **sin dependencias** | PMS + channel manager en un binario, con **cumplimiento fiscal turco de serie** (KDV, Konaklama Vergisi, KBS, e-Fatura). 🥇 **La pieza más interesante del lote y por una razón de negocio, no técnica: el cumplimiento fiscal LOCAL es lo que no se puede forkear de un producto global.** Precedente directo de `MewsSystems/fiscalizations` que esta KB ya publica |
| **open-hotel** | [n0c0nt3xt/open-hotel](https://github.com/n0c0nt3xt/open-hotel) | ✅ **MIT** · 1.069 B · `5c807e0d32fc` · `main/LICENSE` | 2 | — | *Open Source Hotel Channel Manager*. **MIT limpio**, pero **último push 2021-08-30: cinco años y cuatro meses.** ⚠️ **Se publica como referencia de MODELO DE DATOS, no como base viva** |
| **Channel-manager** | [rigelito/Channel-manager](https://github.com/rigelito/Channel-manager) | ⚠️ **GPL-3.0** · 35.149 B · `3972dc9744f6` · `main/LICENSE` | 3 | — | Channel manager con **API de Expedia, Booking y Airbnb** — las tres integraciones que de verdad cuestan. 🔴 **GPL-3.0 es copyleft fuerte: referencia de integración, NO base a forkear en un entregable cerrado** |
| **hospitality-cms** | [1012ayush/hospitality-cms](https://github.com/1012ayush/hospitality-cms) | 🔴 **SIN CONCESIÓN LEGIBLE** en 36 sondas | 2 | Node.js, PostgreSQL *serverless*, Upstash Redis | Backend de channel manager **dirigido por eventos**. Arquitectura relevante; **sin permiso no se embarca** (obligación 82: no existe **o es privado**) |

**Suma: 4 filas · 2 MIT · 1 GPL-3.0 · 1 sin concesión** (obligación 118).

🔑 **La lectura del estrato: el channel manager open source existe, es diminuto y está partido entre MIT muerto
y GPL vivo.** Ninguna de las cuatro supera las 3 estrellas. **Para un engagement real la decisión sigue siendo
QloApps (OSL-3.0 núcleo + AFL-3.0 módulos) o integrar contra el channel manager del cliente** — y ahora eso se
puede decir **con las cuatro alternativas medidas al lado**, que es distinto de decirlo sin haber mirado.

🔴 **Y una corrección de higiene que sale de medir el corpus entero esta pasada:** `verticals/solutions.md`
publica filas cuya concesión se citó con **recuentos de bytes que no son de la concesión** (el `NOTICE`, el
cuerpo o el `README` de la misma fila). No es un error de licencia —las familias leídas son correctas— pero
**una cifra de bytes junto a una huella parece una ligadura y no lo es.** Medido en `105-D3`; la guardia de
tamaño **no debe aplicarse sobre esas cifras sin releer el fichero.**

## Pasada 106 (2026-12-29) — OTAIP entra en el estrato vertical; HAIP se busca y no aparece

| Plataforma | Repo | Licencia (leída del fichero) | ★ | Stack | Caso de uso |
|---|---|---|---|---|---|
| **OTAIP** (*Open Travel AI Platform*) | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** · 11.357 B · `c71d239df917` | 50 | Orquestación de agentes | **70 agentes sobre 10 etapas del ciclo de la transacción de viaje.** La única pieza del barrido que es *plataforma* y no *demo*: se forkea y se le cambian los agentes, no se reescribe |

🔴 **Y el hueco informado, que es la mitad del valor de este estrato: `HAIP` (*Hotel AI Platform*) no se
encuentra.** La prensa del sector la describe como **PMS hotelero completo, autoalojable, Apache 2.0**, con
reservas, *folio* y facturación y **auditoría de noche**. **Cuatro consultas distintas a
`search/repositories`** (`HAIP hotel ai platform property management`, `hotel ai platform apache pms`,
`hotel property management system apache night audit folio`, y la genérica de plataforma) **no devuelven
ningún repositorio con ese nombre.** ⇒ **Se anota como NO LOCALIZABLE por los canales de esta sesión, no como
inexistente** (obligación 82). **El directorio que la lista es SourceForge, no GitHub, y este entorno no lo
alcanza: eso es un límite de canal y se declara.**

📌 **Lo que el barrido sí confirma sobre el estrato, y es una repetición medida:** las consultas de plataforma
vertical devuelven otra vez **fichas de agencia de desarrollo** —`Genxesolutions/travel-technology`,
`tarunsingh0290/Travel-Platform`, `AdvayV/AI-Travel-Intelligence-Platform`, todas **0★ y sin licencia**—.
🔑 **`106-P2` midió exactamente esta clase y le puso número: un corte por «≥ 2 repos del mismo owner en el
barrido» caza el **94,1 %** de ella (32 de 34), y `pertenece()` **no caza ninguna (0 de 32)**. Para este
estrato, el filtro de owner es el primer corte y cuesta cero.**

**La decisión de engagement no se mueve: QloApps (OSL-3.0 núcleo + AFL-3.0 módulos) o integrar contra el
channel manager del cliente.** **OTAIP cambia la capa de ARRIBA —la orquestación de agentes— no la de abajo.**

## Pasada 107 (2026-12-29) — la consulta de plataformas devuelve el MISMO inventario por SEXTA vez, y una vertical real entra por el canal equivocado

**La consulta obligada `open source platform travel ERP CRM MIT Apache` se corrió entera y devolvió, otra vez,
el mismo conjunto que las pasadas 101–106 ya habían clasificado:** `ICARO` (**GPLv2**, SourceForge),
`Travilo` (SourceForge), `PHPTravels` (**marketing de proveedor con capa comercial**, no open source),
`travelcrm` en PyPI (**sin licencia declarada en la ficha**), y los ERP generalistas `Odoo` y `ERPNext`
(**GPL-3.0**). 🔑 **Sexta pasada idéntica. La 101 dejó de llamarlo «hueco» y lo llamó por su nombre —una
DECISIÓN DE ARQUITECTURA del sector— y esta pasada no añade nada que cambie esa lectura.**

🔴 **Lo único que la consulta sugiere y no se puede usar:** un listado describe *«una base CRM/ERP AI-native
bajo MIT»* **sin nombrar el proyecto**. **Una fila sin slug no es una fila** (obligación 82): se declara y no
se publica.

### 🥇 La vertical que SÍ entró esta pasada, y entró por la aguja, no por la consulta de verticales

[`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) — **MPL-2.0 leída de los bytes**
(`main/LICENSE`, 16.725 B, `1f256ecad192`), **149★**, (Geo)Django.
**Es un sistema en OPERACIÓN —cada parada, ruta y horario de autobús del Reino Unido— no un framework vacío**,
que es exactamente el criterio de admisión de este fichero.

| Plataforma | Repo | Licencia (verificada) | Stars | Stack | Caso de uso |
|---|---|---|---|---|---|
| **bustimes.org** | [`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) | **MPL-2.0** (16.725 B, `1f256ecad192`) | 149 | Python · (Geo)Django · PostGIS | **portal nacional de transporte público en producción**: ingesta TransXChange/GTFS, paradas, rutas, horarios y puntualidad. Base para un asistente de movilidad regional |

🔴 **Y hay que decir CÓMO se encontró, porque es el hallazgo de método de la pasada:** `bustimes.org` lo
devolvió la aguja `TransXChange`, **y el filtro de dominio de esta KB lo RECHAZÓ** — su descripción,
*«Every bus stop, route and timetable, using (Geo)Django and things»*, **no contiene ni una palabra del
vocabulario del vertical**. 🔑 **Es `Patrón 154` en vivo: la capa base no se nombra con las palabras del
vertical, y un filtro de PALABRA la tira.** **La plataforma de transporte público más real que ha entrado en
este fichero en seis pasadas llegó marcada como fuera de dominio.**

## Verticales — pasada 108 (2026-12-29): CERO plataformas nuevas, y la consulta de verticales cumple SIETE pasadas dando lo mismo

🔴 **Se declara antes que nada: la consulta obligada de verticales
(`open source platform travel ERP CRM MIT Apache`) NO devolvió ninguna plataforma nueva publicable.**
**Séptima pasada consecutiva con el mismo resultado**, y lo que devolvió es, otra vez, exactamente el mismo
conjunto que la 101 dejó de llamar «hueco» para llamarlo por su nombre:

| Lo que la consulta devuelve, otra vez | Qué es | Por qué no entra |
|---|---|---|
| `Icaro` (SourceForge) | app de agencia de viajes y turoperador: reservas, pagos, documentación, proveedores | **GPL-2.0** y **no está en GitHub**: fuera del criterio de este fichero |
| `Travilo` (SourceForge) | *booking*, *ticketing*, finanzas, B2B, visado, CRM | **licencia no declarada en la ficha** — obligación 82: no se publica |
| `travelcrm` (PyPI) | CRM en Pyramid para agencias | **sin licencia declarada en la ficha** |
| `PHPTravels` | software de viaje «open source» | **marketing de proveedor**: sus páginas listan MIT/GPL/Apache como «licencias típicas» sin atar ninguna a un repositorio |
| `ERPNext` · `Odoo` | ERP generalistas | **ya publicados arriba**, y son GPL-3.0 / LGPL-3.0 |

🔑 **La lectura NO cambia y por eso vale: la ausencia de un ERP/CRM de viaje open source y permisivo es una
DECISIÓN DE ARQUITECTURA DEL SECTOR, no un hueco de búsqueda.** Lo vertical de verdad —PMS, *channel manager*,
motor de reserva— **se vende**; lo que se libera es **la norma y el parser**, que es justo el estrato que esta
pasada sí inventarió (ver `repos/foundations.md`).

🔴 **Y lo único que la consulta sugiere y sigue sin poder usarse, idéntico a la 107:** un listado describe
*«un framework CRM/ERP modular sobre Next.js y TypeScript, bajo MIT»* **sin nombrar el proyecto**.
**Una fila sin slug no es una fila** (obligación 82): se declara y no se publica. **Segunda pasada con la misma
sugerencia sin nombre.**

### 📌 Lo que SÍ cambia para un engagement, y no viene de la consulta de verticales

**La capa de plataforma vertical no se movió; la capa de VISIBILIDAD sí, y es nueva.** Skift documenta que
**los hoteles independientes europeos corren el riesgo de ser invisibles en las respuestas de AI de viaje antes
de competir por una reserva** (ver `intel/market.md`, bloque EMEA de esta pasada).

🔑 **Para este fichero importa porque cambia qué se customiza:** sobre `QloApps` u `Odoo` el trabajo clásico es
*booking engine* y back-office; **lo que el mercado europeo está empezando a comprar es que el inventario de ese
PMS sea LEGIBLE PARA UN AGENTE** — datos estructurados, *feeds*, presencia en el corpus. 📌 **Es una capa que se
monta sobre las plataformas que este fichero ya lista, no una plataforma nueva**, y por eso se escribe aquí y no
como fila de tabla.

## Pasada 109 (2026-12-29) — La capa de NORMA bajo el PMS, y tres plataformas verticales que esta pasada sí pudo nombrar

### Lo que cambia para este archivo: el conversor que faltaba debajo

Este archivo recomienda partir de `QloApps`, `Odoo` o un PMS existente. **Lo que la pasada 109 añade está una
capa por debajo y es lo que hace que ese PMS hable con el transporte público europeo:**
[bozsikarmand/budapest-transit-delays-siri-netex](https://github.com/bozsikarmand/budapest-transit-delays-siri-netex)
(**MIT, leída del fichero**) **convierte GTFS y GTFS-RT a NeTEx y SIRI ET/SX validando contra los XSD
oficiales**, y [hupe1980/siri-transit](https://github.com/hupe1980/siri-transit) (**MIT *y* Apache-2.0**,
reparto doble) da el cliente SIRI tipado en Rust y Python.

📌 **Por qué importa para una vertical y no sólo para un repo:** en Europa, **un operador que quiera publicar
datos de transporte a la administración los publica en NeTEx/SIRI, no en GTFS.** Hasta esta pasada la KB
recomendaba GTFS y nombraba NeTEx **sin una pieza que cruzara de uno a otro**. **Ahora la hay, es MIT y valida
contra el esquema oficial.** ⚠️ **Es una pieza de integración, no una plataforma**: se escribe aquí porque
cambia qué se puede prometer sobre `Odoo`/`QloApps` en un encargo europeo, no como fila de plataforma.

### Plataformas verticales reales nombradas por las consultas regionales de esta pasada

| Plataforma | Región | Qué es | Estado del código |
|---|---|---|---|
| **Peru.travel + asistente de viaje AI** (MINCETUR / PROMPERÚ) | **LATAM** | 🥇 Asistente AI **integrado en la plataforma turística oficial del Estado peruano** | 🔴 **No hay repositorio público localizado.** Se declara como plataforma, no como base |
| **App nacional de viaje de Chile + asistente AI** | **LATAM** | App oficial con geolocalización e información personalizada, ahora con asistente AI | 🔴 **Sin repositorio público localizado** |
| **Accor × IDeaS G3 RMS** | **EMEA** | Despliegue de *revenue management* a escala de cartera hotelera | 🔴 **Propietario.** Se cita como referencia de escala, no como base |
| **Finnair × Amadeus Nevio (*Native Order*)** | **EMEA** | 🥇 **Primera aerolínea del mundo con un *Native Order*** — el modelo de pedido que sustituye al PNR/billete | 🔴 **Propietario**, y es exactamente el plano de `IATA ONE Order` |

🔑 **El patrón regional que esto dibuja, y es nuevo para este archivo: en LATAM quien despliega la capa AI de
turismo es EL ESTADO** (Perú, Chile), **y en EMEA es el proveedor propietario** (Amadeus, IDeaS).
📌 **Consecuencia para un estudio: en LATAM la conversación de partida es con un ministerio y un portal
oficial; en EMEA es integración sobre un stack propietario ya comprado.** Ninguna de las cuatro es
customizable como open source — **y por eso ninguna entra en la tabla de plataformas recomendadas de arriba.**

🔴 **Hueco declarado:** la cuarta consulta obligada (`open source platform travel ERP CRM MIT Apache`) devolvió
**cero plataformas verticales de viaje bajo MIT o Apache-2.0**. Lo que devolvió fue **ERP genérico**
(Apache OFBiz, Apache-2.0; ERPNext, GPL-3.0; Odoo) y **travel-específico bajo GPL o sin licencia declarada**
(iCaro GPLv2, `travelcrm` sin licencia, Travilo sin licencia). **Es el mismo resultado que las pasadas
anteriores y se dice en vez de rellenarse: no hay ERP/CRM de viaje permisivo que recomendar.**

## Pasada 110 (2026-12-29) — La consulta de verticales devuelve el MISMO inventario por OCTAVA vez, y esta vez se nombra la trampa de licencia que trae dentro

La consulta obligada `open source platform travel ERP CRM MIT Apache` devolvió, por **octava pasada
consecutiva**, el mismo conjunto: **ERP genérico permisivo** y **travel-específico bajo copyleft o sin
licencia declarada**. **Cero plataformas verticales de viaje nuevas bajo MIT o Apache-2.0.**

| Lo que devolvió | Licencia según la fuente | Lectura de esta KB |
|---|---|---|
| **Apache OFBiz** | **Apache-2.0** | ✅ permisivo, pero **ERP genérico**: el modelo de viaje hay que construirlo entero |
| **ERPNext** | **GPL-3.0** | 🔴 copyleft; ya marcado así desde la pasada 56 |
| **Odoo** (community) | LGPL-3.0 | ⚠️ sigue siendo la base vertical más viable, con su copyleft dicho |
| `phptravels` *(open source edition)* | «MIT, GPL **y** Apache-2.0» a la vez | 🔴 **tres licencias incompatibles anunciadas para el mismo producto, y una edición «Pro» comercial al lado: es MARKETING DE VENDEDOR, no una concesión.** No se inventaría |
| `travelcrm` (PyPI, Pyramid) | **no declarada** | 🔴 sin concesión localizable |
| `icaro` (SourceForge) | **GPLv2** | 🔴 copyleft |
| `Travilo` (SourceForge) | no declarada | 🔴 sin concesión |

### 🥇 La trampa nueva de esta pasada, y es de las que pasan por permisivas

🔴 **`Twenty` (CRM) aparece en los rankings de «ERP/CRM open source más estrellados» bajo
`Business Source License 1.1`.** **BSL 1.1 NO es open source**: es *source-available* con cláusula de uso
restringido y conversión diferida. 🔑 **En una tabla ordenada por estrellas, BSL se lee exactamente igual que
MIT, y un encargo que la copie hereda una restricción de uso.** 📌 **Esta KB ya tenía `Twenty` inventariado
desde el estrato de `retail`; lo que se añade hoy es la ETIQUETA DE RIESGO, no la fila.**

### 📌 Lo que SÍ se mueve en este archivo: la capa de NORMA bajo el planificador

La 109 añadió la capa de norma bajo el PMS. **Esta pasada añade la capa de norma bajo el PLANIFICADOR
MULTIMODAL:** una vertical de movilidad que tenga que cruzar dos autoridades de transporte ya no empieza en un
framework vacío, **empieza en `openTdataCH/ojp-js` (MIT) o `schlpbch/ojp-rest-api` (Apache-2.0)** y expone
OJP como REST. **Ver `repos/foundations.md`, pasada 110.**
🔑 **Es la respuesta honesta a ocho pasadas de «no hay ERP de viaje permisivo»: no lo hay, pero el hueco real
nunca fue el ERP — era el PROTOCOLO, y ése sí tiene inventario permisivo desde hoy.**
## Pasada 111 (2026-12-29) — las cinco siglas del vertical, sondeadas y con CERO plataforma nueva

> Esta sección existe para registrar un **hueco informado**, que es información; el silencio habría parecido
> cobertura.

Las cinco siglas que nombran exactamente esta capa — **`PMS`** (Property Management System), **`OTA`** (Online
Travel Agency), **`GDS`** (Global Distribution System), **`CRS`** (Central Reservation System) y **`RMS`**
(Revenue Management System) — se sondearon desnudas, 30 fichas cada una, **150 fichas en total**.

| Sigla | Lo que significa en viaje | Fichas | Plataformas de viaje halladas | Lo que la sigla devuelve EN REALIDAD |
|---|---|---|---|---|
| `pms` | Property Management System | 30 | **2, y las dos YA estaban en esta tabla** ([`OCA/pms`](https://github.com/OCA/pms), [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms)) | **Plex Media Server** y sensores de partículas PMS5003 |
| `ota` | Online Travel Agency | 30 | **0** | **Over-The-Air**: actualización de firmware de Android y ESP8266 |
| `gds` | Global Distribution System | 30 | **0** | **GDSII** (trazado de chips) y **GDScript** (Godot) |
| `crs` | Central Reservation System | 30 | **0** | **OWASP Core Rule Set** y protocolo de radiocontrol CRSF |
| `rms` | Revenue Management System | 30 | **0** | **Root Mean Square** y cartas de apoyo a Richard M. Stallman |

🔑 **Cero plataformas verticales nuevas en 150 fichas, y el motivo no es que no existan: es que sus siglas
pertenecen a otra industria en GitHub.** Un estudio que busque un PMS libre por la sigla encontrará un
servidor de vídeo. **Las dos plataformas reales de esta capa se encontraron por NOMBRE (`Odoo`, `Kamra`), no
por sigla**, y eso es una instrucción de búsqueda, no una anécdota.

🔴 **Y la consecuencia sobre el filtro de esta KB, medida:** las cinco siglas **son términos del vocabulario
de `capa_de()`** (capa `pms_ota_gds`). Entre las cinco admiten **78 fichas de las 150 y sólo 2 son de viaje**
— **precisión conjunta 2,6 %**. ⇒ se proponen para poda en `compose/patterns.md` (`Patrón 177`).

## La capa de PASE como vertical customizable — pasada 112 (2026-12-29)

> Esta KB mide «vertical de partida» como *algo que ya opera y se le monta AI encima*. El estrato `.pkpass`
> de la pasada 112 aporta **dos aplicaciones terminadas** y **un núcleo empotrable**, con una forma de
> licencia que repite exactamente la del plano del dinero anticipado (pasada 15).

| Plataforma | Repo | Licencia (verificada, leída del fichero) | Stars | Stack | Caso de uso |
|------------|------|------------------------------------------|-------|-------|-------------|
| **FOSS Wallet** | [`SeineEloquenz/fosswallet`](https://github.com/SeineEloquenz/fosswallet) | **GPL-3.0** (`main/LICENSE`) | 489 | Kotlin / Android, Material Design 3 | Cartera `.pkpass` libre para Android. **Es la app del viajero**: si el encargo es «que el pasajero lleve el pase sin Google/Apple Wallet», esto ya funciona. 🔴 **GPL-3.0: se distribuye, no se cierra.** |
| **Passes** | [`pablo-s/passes`](https://github.com/pablo-s/passes) | **GPL-3.0** (`main/COPYING`) | 111 | GTK / Linux de escritorio | Gestor de pases digitales de escritorio. Nicho, pero es el único con interfaz de escritorio. |
| **Walt / passes-android (núcleo)** | [`tutu-wallet/passes-android`](https://github.com/tutu-wallet/passes-android) | **Apache-2.0** (`main/LICENSE`) | 197 | Kotlin, librería | 🥇 **El núcleo EMPOTRABLE y permisivo**: parsea PKPASS y **verifica la firma**. Es lo que se mete dentro de una app de marca blanca sin heredar copyleft. |
| **edutap wallet_apple** | [`edutap-eu/edutap.wallet_apple`](https://github.com/edutap-eu/edutap.wallet_apple) | **EUPL-1.2** (`main/LICENSE`) | 9 | Python | API de servidor para emitir pases de Apple. **Única EUPL-1.2 del inventario**: copyleft europea, compatible por cláusula con GPL/AGPL/MPL. Relevante si el cliente es administración pública de la UE, que es donde la EUPL se exige. |

🔑 **La regla de la capa, medida y no supuesta:** de los **12** repositorios `.pkpass` cuya concesión se leyó,
**las dos aplicaciones terminadas son copyleft (2/2)** y **los motores y librerías son permisivos (9 de 10,
la décima sin concesión)**. 📌 **Es la tercera capa del vertical en la que sale la misma forma** —motores
permisivos, aplicaciones copyleft— tras los libros contables (pasada 15) y los lectores de MRZ (pasada 111).
⇒ se propone como regla de arquitectura, no como anécdota: **el producto terminado de open source en este
vertical casi siempre es copyleft, así que el estudio compra la LIBRERÍA y construye el PRODUCTO.**

🔴 **Y la trampa de búsqueda de esta capa, por si se repite el ejercicio:** las cinco siglas del vertical
(`pms`, `ota`, `gds`, `crs`, `rms`) no trajeron una sola plataforma en la pasada 111, y los ocho
términos-FUNCIÓN de la 112 (`availability`, `inventory distribution`, `credential`, `wallet`, `ledger`,
`refund`, `tile`, `spatial`) **no trajeron ninguna en 240 fichas**: `wallet` devuelve **carteras de
criptomoneda** y `availability` devuelve **alta disponibilidad de bases de datos**. **Las cuatro plataformas
de esta capa se hallaron con `pkpass`, que es el NOMBRE DEL FORMATO.** ⇒ `Patrón 180`.

## Verticales del plano de distribución — pasada 113 (2026-12-29)

> Dos plataformas verticales nuevas y una advertencia de madurez. Concesión **leída del fichero**
> en 44 rutas; estrellas y `pushed_at` de `search/repositories` el 2026-12-29.

| Plataforma | Repo | Concesión (LEÍDA) | Stars | Stack | Caso de uso |
|---|---|---|---|---|---|
| **OpenTravel CRM** | [IamWarlock/opentravel-crm](https://github.com/IamWarlock/opentravel-crm) | **MIT** | 1 | web, open source | CRM y gestión de negocio para **agencias de viaje y tour operadores**. 🔑 **Es el hueco que esta KB lleva nombrando desde la pasada 1** —*«no existe un ERP/CRM de travel open source, se usa Odoo genérico más módulos»*— y aquí hay por fin uno **específico del vertical y MIT**. ⚠️ **1 estrella: es una semilla, no una plataforma probada.** Se publica con la reserva pegada, no como recomendación. |
| **Generic OTA Hotel API Service** | [andya901/generic-ota-hotel-api-service](https://github.com/andya901/generic-ota-hotel-api-service) | 🔴 **SIN CONCESIÓN** en 44 rutas | 3 | servicio de API de hotel | Servicio de API de hotel genérico sobre las especificaciones **OpenTravel 2003B-1.0**. Es la forma canónica del contrato hotelero del vertical. **Y no concede nada.** |
| **MonTransit** | [mtransitapps/mtransit-for-android](https://github.com/mtransitapps/mtransit-for-android) | **Apache-2.0** | 45 | Android, GTFS + GBFS | Aplicación multi-agencia de transporte público **en producción en Canadá**. **Apache-2.0 en una aplicación terminada es la excepción de este vertical**, donde las aplicaciones suelen ser copyleft. Base real para una capa agentic de movilidad urbana. |

🔴 **LA ADVERTENCIA DE MADUREZ, Y ES LA MÁS IMPORTANTE DE ESTA SECCIÓN.** De las tres filas, **dos
tienen 1 y 3 estrellas**. La pasada 112 ya dejó escrito que *«un pipeline que ordena por trending
sin piso de estrellas ni chequeo de dominio produce ruido con forma de datos»*, y la auditoría de
la pasada 111 halló **5 de 10 filas muertas** entre las de 0–3 estrellas. 📌 **`opentravel-crm` se
publica porque cierra un hueco nombrado y porque su concesión está leída, NO porque sea una
plataforma madura. En un encargo real se parte de QloApps u Odoo y se mira ésta como referencia de
modelo de datos.**

🔑 **Y la trampa de búsqueda de esta capa, por si se repite el ejercicio:** las cuatro plataformas
de arriba salieron de **dos** de las doce agujas (`OpenTravel` y `GBFS`). Las otras diez no trajeron
ni una plataforma: `SSIM` devuelve **métricas de calidad de imagen**, `VDS` devuelve **hosting
VPS/VDS**, `SSM` devuelve **Spring+SpringMVC+MyBatis** y `CIN` devuelve **cine y Cinnamon**.
⇒ `Patrón 185`, y confirma `Patrón 180` por la otra punta: **el nombre del objeto capta sólo
cuando el objeto no comparte nombre con otra industria.**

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

## Pasada 115 (2026-12-29) — ITxPT: la vertical de a bordo, y el estrato entero cabe en diez repositorios

> Verificado el 2026-12-29: existencia por `git ls-remote`, licencia **leída del fichero**.

**`ITxPT` (Information Technology for Public Transport, asociación con sede en Bruselas) es la
arquitectura de a bordo del autobús europeo** — inventario de módulos, `xstatus`, AVMS,
comunicación vehículo-backoffice. Su `total_count` en GitHub es **10**: el estrato **entero** cabe en
una sola sonda de 30, y **9 de sus 10 fichas son del vertical** (0,900 de precisión, la segunda más
alta que esta KB ha medido tras `TransXChange` 28/28 y `HAFAS` 1,000).

| Plataforma / capa | Repo | Licencia (**leída**) | ★ | Stack | Caso de uso |
|---|---|---|---|---|---|
| Servidor AVMS ITxPT | [atoropov/itxpt_avms_server](https://github.com/atoropov/itxpt_avms_server) | **Apache-2.0** (`main/LICENSE`, 11 357 B) | 1 | — | Monitorización de vehículo conforme a la norma de a bordo |
| Parser `ModuleInventory xstatus` | [LassiHeikkila/xstatusParsing](https://github.com/LassiHeikkila/xstatusParsing) | **MIT** (`main/LICENSE`, 1071 B) | 0 | JS | Leer el estado de los módulos embarcados |
| Implantación de operador | [keolis-metropole-orleans/ITxPT](https://github.com/keolis-metropole-orleans/ITxPT) | **MIT** (`main/LICENSE.md`, 1080 B) | 2 | — | **Un operador real (Keolis Métropole Orléans) publicando su integración** |
| Banco de pruebas de servicios | [LMontalbano/Tests_Services_ITxPT](https://github.com/LMontalbano/Tests_Services_ITxPT) | **MIT** (`main/LICENSE.md`, 1080 B) | 1 | — | Validar conformidad de servicios ITxPT |
| Esquemas OTA de backoffice | [RuterNo/ota-schemas](https://github.com/RuterNo/ota-schemas) | 🔴 **sin fichero en 52 rutas** | 1 | — | Mensajes over-the-air entre PTA backoffice y vehículo (**Ruter, Oslo**) 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) |
| Especificación de arquitectura | [ITxPT/S03](https://github.com/ITxPT/S03) | 🔴 **sin fichero en 52 rutas** | 4 | — | La **cuenta oficial de la asociación**, y no concede |

🔴 **La fila que un estudio tiene que leer primero es la última: `ITxPT/S03` es la cuenta oficial de
la asociación y no publica concesión en 52 rutas.** Igual `RuterNo/ota-schemas`, de la autoridad de
transporte de Oslo. ⇒ `Patrón 173`, séptima pasada. 📌 **Lo usable de este estrato lo publican el
OPERADOR (Keolis, MIT) y los individuos, no el organismo.**

### 🔑 La conclusión de vertical, que contradice la receta por defecto de esta KB — y la matiza

La 114 estableció que *«para transporte público europeo no hay QloApps y no hace falta: el operador
ya expone API normalizada»*. Esta pasada **confirma la primera mitad y acota la segunda**: sí hay
capa de a bordo abierta y permisiva, pero **tiene 0–2 estrellas y el último push de cuatro de sus
seis piezas es de 2021**. 📌 **Para un encargo de a bordo el sustrato abierto existe como
REFERENCIA DE CONFORMIDAD, no como base de producto: se lee para cumplir la norma, no se despliega.**

### Lo que esta pasada NO halló, y lo dice (obligación 82)

- **Ninguna plataforma vertical nueva de hotel o agencia.** Las cuatro búsquedas regionales
  devolvieron **0 repositorios nuevos verificados** (decimoquinta pasada consecutiva), y la búsqueda
  global de plataforma (`open source platform travel ERP CRM MIT Apache`) devolvió lo de siempre:
  **Icaro (GPLv2), Travilo (licencia no declarada en la fuente), `travelcrm` (sin licencia en la
  fuente)** — ninguna MIT/Apache verificable y ninguna nueva respecto de QloApps/Odoo.
- 🔴 **`*.europa.eu` sigue inalcanzable desde este entorno: DUODÉCIMA pasada.** También
  `camara.leg.br`, `senado.leg.br` y `www.phocuswright.com`. **Declarado, no omitido.**


## Pasada 116 (2026-12-29) — el organismo que sí publica, la licencia que no es de software, y lo que esta pasada NO halló

### 🔴 `UICrail`: 26 repositorios, CERO permisivos, y 16 bajo una licencia de CONTENIDO

La 113 estableció que **la UIC concede OSDM bajo Apache-2.0** y la registró como *«el primer
organismo de norma del vertical que concede»*. Esta pasada mide **la cuenta entera** y el resultado
obliga a matizar esa frase:

| Licencia que declara la API | Repos | Ejemplos |
|---|---|---|
| **`CC-BY-SA-4.0`** | **16** | `SemanticRSM`, `RSM-Topology`, `RSM-OPE`, `CDM-RSM`, `RSM-GEO`, `RSM-LRS`, `CDM-Signalling` |
| `EUPL-1.2` | 2 | `CDM-MOTIONAL`, `OntoRailAppUserWiki` |
| `null` (sin concesión) | 6 | **`EDIFACT_to_GTFS_with_attributes`**, `SFERA-public`, `FRMCSSandbox`, `RSM`, `IRSe50405` |
| `NOASSERTION` | 1 | `CDM-EULYNX` (versión OWL del modelo de señalización EULYNX) |
| ✅ **MIT / Apache-2.0 / BSD / ISC** | 🔴 **0** | **ninguno** |

**Verificado leyendo el fichero, no el badge:** `UICrail/SemanticRSM` → `main/LICENSE`, **20 139 B**,
primera línea *«Attribution-ShareAlike 4.0 International»*; `UICrail/CDM-MOTIONAL` → `main/LICENSE`,
**13 800 B**, *«EUROPEAN UNION PUBLIC LICENCE v. 1.2»*.

🔑 **`CC-BY-SA-4.0` no es una licencia de software: es una licencia de CONTENIDO, y lleva
ShareAlike.** Lo que está bajo ella son **ontologías** (topología de vía, operaciones de tren,
señalización, referenciación lineal ISO 19148) — exactamente el tipo de artefacto que un estudio
**embebe** en un entregable. 📌 **Un modelo semántico con ShareAlike no se «usa»: se hereda.**
🔴 **Antes de meter una ontología RSM en una entrega hay que leer esa cláusula, porque Creative
Commons no fue escrita para código y no resuelve patentes ni distribución de binarios.**

⇒ **El marcador correcto de `Patrón 173` no es «el organismo concede o no concede», es
POR REPOSITORIO:** la misma UIC concede Apache-2.0 en OSDM, CC-BY-SA en sus ontologías y **nada** en
su conversor EDIFACT↔GTFS. ⇒ `Patrón 205`.

### Lo que esta pasada NO halló, y lo dice (obligación 82)

- 🔴 **Ninguna plataforma vertical nueva de hotel o agencia: DECIMOSEXTA pasada consecutiva.** La
  consulta global `open source platform travel ERP CRM MIT Apache` devolvió **exactamente lo de
  siempre**: **Icaro (GPLv2)**, **Travilo** (licencia no declarada en la fuente), **`travelcrm`** (sin
  licencia en la fuente) y **PHPTravels** (producto comercial de pago). **Ninguna MIT/Apache
  verificable y ninguna nueva respecto de QloApps/Odoo.** Lo permisivo que devolvió es **genérico, no
  de viaje**: Huly (Apache-2.0), Krayin (MIT), Apache OFBiz (Apache-2.0).
- 🔴 **Las CUATRO consultas regionales devolvieron 0 repositorios nuevos verificados: DECIMOSEXTA
  pasada consecutiva.** Se declara con el número delante para que **no parezca cobertura**.
- 🔴 **El directorio sectorial `aiagentsdirectory.com/category/travel` publica literalmente
  «0 agentes, 0 gratuitos, 0 open source»**: es una página PLANTILLA sin datos. 📌 **Una fuente que
  devuelve ceros no es una medida de que no haya nada; es una fuente vacía, y se distingue.**
- 🔴 **`*.europa.eu` (DECIMOTERCERA pasada), `camara.leg.br`, `senado.leg.br` y
  `www.phocuswright.com` siguen inalcanzables desde este entorno de ingesta.** Declarado, no omitido.
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA CUARTA pasada sin concesión.**


## Plataformas verticales — pasada 117 (2026-12-29): el hueco del BACK-OFFICE deja de ser un hueco

> **Las cuatro consultas REGIONALES volvieron a devolver 0 repositorios nuevos verificados:
> DECIMOSÉPTIMA pasada consecutiva** (`117-P3`, declarada NO PUNTUABLE en el sello por margen cero
> sobre una tasa base de 16 de 16). **Se midió igual, porque un hueco declarado es información y el
> silencio se parece demasiado a la cobertura.** Lo que sigue viene de la mitad **GLOBAL** del canal,
> que por segunda pasada consecutiva **no** está agotada.

| Plataforma | Repo | Licencia (**verificada en fichero**) | ★ | Stack | Caso de uso |
|---|---|---|---|---|---|
| 🥇🥇🥇 **OTAIP** | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** · `main/LICENSE` · 11 357 B | **50** | TypeScript estricto, monorepo de paquetes (`@otaip/core`, `@otaip/agents-booking`, `@otaip/connect`) | **Construir una OTA, un back-office de TMC o un mid-office**: búsqueda y reserva multi-proveedor con *fallback* de canal, cumplimiento de política corporativa, *duty of care*, y **liquidación BSP/ARC**. 🔑 **Es a la distribución de viaje lo que Odoo es al ERP: el sistema que ya modela el proceso, listo para ponerle una capa agentic encima.** 🔴 **Pero con NUEVE MESES de vida y alcance autodeclarado — se evalúa, no se adopta a ciegas** |

🔴 **Lo que esta pasada NO encontró, y se declara para que no parezca cobertura:** la consulta
`open source platform travel ERP CRM MIT Apache` devolvió sobre todo **producto comercial que se
describe a sí mismo como open source** (PHPTRAVELS), **directorios sin licencia publicada** (Travilo,
Rezgo) y **GPL-2.0** (Icaro, CRM/contabilidad en PHP). 📌 **El patrón se repite por quinta pasada: en
el vertical de viaje, «open source» en la portada de un proveedor significa con frecuencia «código
visible», no «concesión».** **Verificar siempre el fichero antes de la portada.**

🔴 **Y una candidata que no se puede recomendar:**
[`danatoku/travelcrm-suite`](https://github.com/danatoku/travelcrm-suite) —CRM de viaje, **VIVO** por
`ls-remote` y `raw` pese al **HTTP 422** de `search/repositories`— **no concede nada en 52 rutas.**
**Se publica la fila con su ausencia al lado para que nadie la vuelva a buscar.**

---

## Pasada 118 (2026-12-29) — la plataforma, sexta pasada con el mismo resultado, y una capa nueva que sí se puede customizar

🔴 **`open source platform travel ERP CRM MIT Apache`, SEXTA pasada idéntica.** Devolvió otra vez
**producto comercial que se describe como open source** (PHPTravels y sus páginas
*«travel CRM open source»*), **directorios sin concesión publicada** (Travilo, en SourceForge) y
**GPL-2.0** (ICARO, CRM y contabilidad para agencias y turoperadores). **Cero ERP/CRM de viaje nuevo
bajo MIT o Apache.** 📌 **El patrón ya no es una observación, es una regla del vertical: «open source»
en la portada de un proveedor de viaje significa con frecuencia «código visible», no «concesión».
Verificar el fichero antes que la portada.**

### 🥇 Lo que sí entra como vertical customizable: la capa de DESCUBRIBILIDAD de un alojamiento

| Plataforma / pieza | Repo | Licencia (verificada · titular) | ★ | Stack | Caso de uso |
|---|---|---|---|---|---|
| **Hospitality GEO Standard v1.0** | [AdamBenDev/hospitality-geo-standard](https://github.com/AdamBenDev/hospitality-geo-standard) | **MIT** · `main/LICENSE` 1090 B · *«2026 Ospivia»* | 0 | Node, **sin dependencias** | Auditar y certificar la **ficha legible por máquina** de un hotel independiente: `/llms.txt`, `/llms-full.txt` y `Schema.org @graph` con `Offer`/`ReserveAction` cableados a la reserva DIRECTA |
| **Schema markup para Sanity** | [evelan-de/sanity-plugin-schema-markup](https://github.com/evelan-de/sanity-plugin-schema-markup) | **MIT** · `main/LICENSE` 1077 B · *«2023 Operation Nation LLC»* | 0 | TypeScript / Sanity 5 | Inyectar ese JSON-LD **desde el CMS que el hotel ya usa**, con `LodgingBusiness` soportado |
| **Plantilla `llms.txt` de hotel** | [y8y-hq/llms-txt-for-hotels](https://github.com/y8y-hq/llms-txt-for-hotels) | 🥇 **CC0-1.0** · `main/LICENSE` **181 B** | 0 | Markdown | Punto de partida **de dominio público** para el manifiesto, con ejemplos de `Hotel` y `VacationRental` |
| **Localizador de operador directo** | [ckd6020-eng/directhost-finder](https://github.com/ckd6020-eng/directhost-finder) | **MIT** · `main/LICENSE` 1076 B | 0 | — | Del anuncio de OTA al **canal directo del operador**; `SKILL.md` y `llms.txt` para 10 plataformas |

🔴 **La reserva, y es grande: los cuatro suman 0 ★.** **La customización es barata (son especificación
y un CLI sin dependencias) y la comunidad no existe.** 📌 **Como vertical de partida esto no es un
Odoo: es un estándar temprano con validador. Se recomienda como ALCANCE DE AUDITORÍA, no como
plataforma sobre la que montar un producto.**

### 🔧 Dos filas de esta KB corregidas en su sitio (`118-P2a`)

- [`llathrop/Dive_Service_Management`](https://github.com/llathrop/Dive_Service_Management) **ya no
  dice «SIN LICENCIA»**: declara **MIT en `master/pyproject.toml` · 1343 B**, y lo que de verdad le
  falta —y ahora la fila lo dice— es **el aviso de copyright**: no hay fichero de concesión en 4 ramas
  × 13 nombres y **ningún titular en ninguna parte**.
- 🔴 [`danatoku/travelcrm-suite`](https://github.com/danatoku/travelcrm-suite), publicada por la 117
  con su ausencia al lado, **sigue sin concesión** y sigue siendo **no recomendable**. **No se
  re-sondeó esta pasada: declarado, no medido.**


### 🔧 Pasada 119 (2026-12-29) — la capa que le falta al vertical no es un PMS: es el medidor de visibilidad, y existe en MIT

`119-P4` buscaba un repositorio abierto que midiera **lo que un asistente RESPONDE** (y no la
adherencia a una lista de entidades `schema.org`, que es lo que la 118 midió con Ospivia). **Existe,
y son tres** — ver `repos/trending.md` de esta misma pasada para las filas con licencia leída:
[`oneglanse/oneglanse`](https://github.com/oneglanse/oneglanse) (MIT, 287★),
[`ansvisor/ansvisor`](https://github.com/ansvisor/ansvisor) (MIT, 288★) y
[`nibzard/llm-answer-watcher`](https://github.com/nibzard/llm-answer-watcher) (MIT, 10★).

🔴 **Ninguno es una plataforma vertical y por eso no entran en la tabla de arriba.** Se dejan aquí
porque cambian el ALCANCE de un encargo hotelero: hasta la 118, «descubribilidad» en esta KB era
*auditar el marcado de la ficha*; desde la 119 hay sustrato MIT para **medir el resultado** —si el
asistente nombra al hotel, cómo lo describe y qué dominios cita— sin construir el medidor.

**Lo que sigue sin existir, y es la mitad de la cota que sobrevivió:** **ninguno mide REFERRALS**
—tráfico efectivamente llegado desde el asistente—. ⇒ `Receta P119-2` cablea las dos mitades y dice
cuál hay que construir.

### 🔴 Nota de madurez que afecta a toda recomendación de esta KB que cite `otaip`

`docs/architecture/ADAPTER_STATUS.md` del propio proyecto declara sus 27 adaptadores como
***library / sandbox-tested with mocks — not supplier-certified in CI***. **Ninguna de las
plataformas de la tabla de arriba se recomienda como «certificada contra el proveedor»**, y en el
caso de `otaip` **el propio repositorio lo dice antes que nosotros**. 📌 **En una propuesta eso no es
un pero: es el alcance.**

---

## Pasada 120 (2026-12-30) — 🥇🥇🥇 los 20 adaptadores de `otaip` que `Receta P119-1` manda citar, UNO A UNO y con su capacidad: el anexo de propuesta que la nominación 2 pedía

> **Serie de ruido #60.** Instrumento: `compose/pasada120_capacidad.py` sobre el clon
> `TelivityAI/otaip` @ **`1be0d6f`** — **el MISMO `HEAD` que midió la 119**, así que las dos pasadas
> hablan del mismo árbol. 🔴 **CERO TESTS EJECUTADOS: todo recuento de casos es ESTÁTICO** (`it(` /
> `test(` contados por expresión regular, no por corrida).
> **Los 20 nombres estaban SELLADOS en `compose/predictions_pasada120.md` antes de abrir el árbol**,
> porque así fue exactamente como la 119 descubrió que la cifra anterior («17 sin probar») era falsa.

`Receta P119-1` ordena citar en una propuesta **«20 adaptadores sin ensayo de camino del dinero
propio»**. Hasta hoy esa cifra se conocía **sólo por su cardinal**. Aquí están los 20, con la columna
`Book` leída de `docs/architecture/ADAPTER_STATUS.md` y el árbol cruzado encima:

| # | Adaptador | Tabla del fichero | `Book` declarado | Invoca el TCK | Nombra `money-path` | Ficheros de test | Casos (estáticos) |
|---|---|---|---|---|---|---|---|
| 1 | `accelya` | Connect | Yes (`OrderCreate`) | ✅ | — | 1 | 2 |
| 2 | `airgateway` | Connect | Yes (`OrderCreate`) | ✅ | — | 1 | 8 |
| 3 | `apaleo` | Standalone | Yes (`POST /booking/v1/bookings`) | ✅ | ✅ | 1 | 3 |
| 4 | `beds24` | Standalone | Yes (`POST /bookings`) | ✅ | ✅ | 1 | 3 |
| 5 | `booking-demand` | Standalone | Yes (`/orders/create`) | ✅ | ✅ | 1 | 3 |
| 6 | `channex` | Standalone | Yes (`POST /bookings`) | ✅ | ✅ | 1 | 3 |
| 7 | `cloudbeds` | Standalone | Yes (`POST /postReservation`) | ✅ | ✅ | 1 | 3 |
| 8 | `expedia-rapid` | Standalone | Yes (`POST /itineraries`) | ✅ | ✅ | 1 | 5 |
| 9 | `hostaway` | Standalone | Yes (`POST /reservations`) | ✅ | ✅ | 1 | 3 |
| 10 | `kyte` | Connect | Yes (`flights/book`) | ✅ | — | 1 | 6 |
| 11 | `mews` | Standalone | Yes (`reservations/add`) | ✅ | — | 1 | 5 |
| 12 | `mystifly` | Connect | Yes | ✅ | — | 1 | 6 |
| 13 | `nuitee-liteapi` | Standalone | Yes (`rates/book`) | ✅ | ✅ | 1 | 3 |
| 14 | `opera-cloud` | Standalone | Yes (`POST /reservations`) | ✅ | ✅ | 1 | 3 |
| 15 | `pkfare` | Connect | Yes (`preciseBooking_V8`) | ✅ | — | 1 | 6 |
| 16 | `priceline` | Standalone | Yes (`getExpress.Book` Direct Billing) | ✅ | ✅ | 1 | 3 |
| 17 | `ratehawk` | Standalone | Yes (`booking/form` + `finish`) | ✅ | ✅ | 1 | 3 |
| 18 | `siteminder` | Standalone | 🔴 **Pending (`POST /properties/{uuid}/reservations`)** | ✅ | ✅ | 1 | 3 |
| 19 | `travelport` | Connect | Yes | ✅ | — | 1 | 3 |
| 20 | `verteil` | Connect | Yes (`OrderCreate`) | ✅ | — | 1 | 2 |

**Los 7 con `money-path` propio, para cerrar el catálogo de 27:** `amadeus` · `booking-connectivity` ·
`ean` · `hotelbeds` · `sabre` · `tbo` · `webbeds`.

### Lo que la tabla dice y la cifra sola no decía

- 🥇 **19 de los 20 tienen `Book` IMPLEMENTADA.** El **único** `Pending` es
  **`siteminder`** (`POST /properties/{uuid}/reservations`), y el propio fichero explica por qué:
  *«stops at `createPendingReservation` pending partner tokenization; pmsXchange/SiteConnect WSDLs
  partner-gated»*. 🔑 **No es deuda de código: es una PUERTA DE SOCIO, igual que el `ASM` de la 119
  resultó ser una partida de compra.** `120-P2` **ACIERTO** (cota: ≥ 15).
- 🔴 **`120-P2a` REFUTADA en 0: el fichero cubre a los 27, no a 14.** La cota se selló sobre la
  lectura de la 119 (*«12 celdas `TCK verified` + 2 `Pending` = 14»*) infiriendo cobertura parcial.
  **Las 14 eran de UNA COLUMNA (`Status`), no del catálogo:** `ADAPTER_STATUS.md` tiene **DOS tablas
  de adaptador** — **15 Standalone + 12 Connect = 27** — y los 20 aparecen en ellas. **La
  autodeclaración se sostiene por segunda auditoría consecutiva, y la sospecha era mía.**
- 📌 **El reparto de `money-path` no es ruido, es estructura:** **12 de los 20 lo nombran y 8 no**, y
  los 8 son **los 7 de la tabla Connect más `mews`**. ⇒ **el ensayo del camino del dinero vive en los
  adaptadores de alojamiento standalone; los de aire (GDS/NDC) no lo tienen, y `mews` es el único
  standalone que falta.** 🔴 **Operador declarado: el mío cuenta la CADENA `money-path` en el
  fichero de test; el de la 119 contaba un ENSAYO PROPIO de camino del dinero. Son preguntas
  distintas y la distancia entre 12 y 7 es exactamente esa — no se publica como corrección de la
  119.**
- **76 casos estáticos** en los 20, **1 fichero de test por adaptador**, y **los 20 invocan el TCK**
  (lo que reproduce el hallazgo central de la 119: lo que el scorecard llama «cubierto» es cobertura
  del camino del dinero, no existencia de ensayo).

### 📌 Cómo se cita esto en una propuesta (corrige el alcance, no la recomendación)

**«27 adaptadores, 27 con ensayo propio, 27 bajo el kit de conformidad del proyecto, 19 de 20 con
reserva implementada, y UNA capacidad pendiente —`siteminder/Book`— que no se desbloquea
programando: se desbloquea con tokenización de socio.»**
🔴 **Y la frase de madurez sigue siendo del propio repositorio, no nuestra:**
*«library / sandbox-tested with mocks — not supplier-certified in CI»*. **En una propuesta eso no es
un pero: es el alcance.**

---

## Pasada 121 (2026-12-30) — 🔴🔴🔴 **CORRECCIÓN: esta KB publica `Huly (Apache-2.0)` y el fichero de concesión dice `Eclipse Public License v2.0`**

> **Serie de ruido #61.** Corrección sobre `verticals/solutions.md:4944`, escrita por una pasada
> anterior de este mismo fichero. **Dirección del error: PERMISIVA.**

### La fila, el error y la causa

`verticals/solutions.md:4944` dice, cerrando el apartado de lo que una pasada no halló:

> *«Lo permisivo que devolvió es **genérico, no de viaje**: Huly (Apache-2.0), Krayin (MIT),
> Apache OFBiz (Apache-2.0).»*

**Verificadas las tres leyendo el fichero de concesión:**

| Producto | Repo | Licencia **publicada por esta KB** | Licencia **LEÍDA del fichero** | Veredicto |
|---|---|---|---|---|
| Huly | [`hcengineering/platform`](https://github.com/hcengineering/platform) | `Apache-2.0` | 🔴 **`EPL-2.0`** — `main:LICENSE`, 14.197 B, línea 1 *«Eclipse Public License - v 2.0»* | ❌ **MAL, y en dirección permisiva** |
| Krayin | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | `MIT` | ✅ **`MIT`** — `master:LICENSE`, 1.078 B | ✅ correcta |
| Apache OFBiz | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | `Apache-2.0` | ✅ **`Apache-2.0`** — `LICENSE`, 11.906 B (rama por defecto **`trunk`**) | ✅ correcta |

🔑 **2 de 3 correctas y la que falla es la de 28.409★** — la más grande de las tres por un factor de
24 frente a Krayin y de 24 frente a OFBiz, y por tanto la que más probablemente acabe en una
propuesta.

### 🔴 Por qué ninguna de las 121 pasadas lo detectó: la clase `Patrón 227`

Las tres están nombradas **EN PROSA**, con la licencia **pegada entre paréntesis**, y **sin una sola
URL de `github.com`**. El operador de corpus de esta KB exige `github.com/‹owner›/‹repo›` para admitir un
slug. ⇒ **estas tres afirmaciones de licencia nunca entraron en ningún denominador, y por eso
ninguna pasada de verificación las tocó.**

**Medido con `compose/pasada121_prosa_sin_url.py` (cero red), controles en los dos sentidos:**

| Medida | Valor |
|---|---|
| Afirmaciones `Nombre (LICENCIA)` en línea **sin** URL de github | **41** |
| Nombres distintos | **28** |
| 🔴 De las 41, **ruido del operador** al leerlas a mano | **11** (7× la frase *«The MIT License»*, más `COVID`, `Copyleft`, `Server`, `Caro`) |
| ⇒ **afirmaciones reales de producto + licencia sin verificar** | **~30 sobre ~17 productos** |

**Se publica el 41 CON su fracción de ruido en la misma tabla, en lugar de publicar 41 a secas.**
Entre los ~17: `QloApps`, `Kamra`, `Dolibarr`, `ERPNext`, `Frappe HRMS`, `Fleetbase`, `Icaro`,
`MapLibre GL JS`, `OTP`, `UIC`. 🔴 **Ninguno de ellos ha sido verificado por el canal de fichero en
esta KB, porque el operador no los ve.**

⇒ `Patrón 227`. ⇒ `Receta P121-2`.

### 🔧 Y la causa técnica del error de Huly es de MI lector, no de la API — primera vez en esta KB

| Canal | Qué dijo sobre Huly |
|---|---|
| Blog de la consulta global | **`Apache-2.0`** ❌ |
| Esta KB (`solutions.md:4944`) | **`Apache-2.0`** ❌ — **coincide con el blog equivocado** |
| `gh api search/repositories` | **`EPL-2.0`** ✅ |
| Fichero `main:LICENSE`, leído | **`EPL-2.0`** ✅ (verdad) |
| 🔴 **Mi propio lector de familias** | **`GPL-2.0`** ❌ |

**Mi lector falló porque el texto de la EPL-2.0 NOMBRA a la GPL en su propia definición**
(línea 57: *«"Secondary License" means either the GNU General Public License, Version 2.0…»*), y mi
lista cerrada de familias **no tenía entrada para `EPL`**, así que la referencia cruzada se llevó el
veredicto. 🔑 **Es el ESPEJO exacto de lo que esta KB ya había medido en `intel/trends.md:15691`
—el apéndice de la EUPL es una lista de otras licencias y nombra la Eclipse Public License— y el
espejo se cobró la pieza de 28.409★ dos pasadas después.** ⇒ `Patrón 226`.
🔴 **Y es la PRIMERA vez en esta KB que el campo `license` de la API acierta donde el lector de
fichero falla. La regla «la API es afirmación de tercero» sigue valiendo; lo que se añade es que el
lector propio TAMBIÉN lo es cuando su lista de familias está cerrada.**

---

## Pasada 122 (2026-12-30) — 🥇🥇🥇 La fila insignia de esta KB era inverificable por DOS cegueras apiladas, y las dos se cierran hoy

`Qloapps/QloApps` (**14.500★**) es la plataforma que `verticals/solutions.md` encabeza desde la
pasada 1, y su frase de venta es la **asimetría de licencia**: *«los módulos son AFL-3.0
(permisiva), así que la extensión propietaria va en un módulo, no en el core»*. **Esa afirmación
nunca había sido verificada por el instrumento de esta KB, y esta pasada mide por qué: fallaban DOS
cosas a la vez, cada una suficiente por sí sola.**

### Ceguera 1 — `QloApps` no tiene `main` NI `master` (`122-P6`, `Patrón 228` confirmado)

`git ls-remote --heads` devuelve **12 cabezas** y **ninguna se llama `main` ni `master`**:

```
develop · v0.9 · v1.0 · v1.1.0 · v1.1.1 · v1.2.0 · v1.3.x · v1.4.x · v1.5.x · v1.6.x · v1.7.x · v1.8.x
```

🔴 **Todo sondeo `raw.githubusercontent.com/Qloapps/QloApps/{main,master}/LICENSE*` que esta KB haya
hecho devolvió 404, y un 404 es indistinguible de «sin concesión».** El fichero está en
**`develop/LICENSE.md`** (10.365 B).

### Ceguera 2 — el lector no tenía entrada para `OSL` ni para `AFL` (`122-M2`)

Aunque el sondeo hubiera acertado la rama, `familia()` **no podía devolver `OSL-3.0`**: la lista
`FAMILIAS` no tiene entrada para OSL, AFL, EPL ni PolyForm. Medido: el lector sellado devuelve
**`None`** sobre el cuerpo correcto.

### El resultado, con el lector v2

| | Valor |
|---|---|
| Ruta | **`develop/LICENSE.md`**, 10.365 B |
| Línea de título | *«Open Software License ("OSL") v. 3.0»* |
| **Familia que MANDA** | **`OSL-3.0`** ✅ **vía TÍTULO** |
| `webkul/hotelcommerce` (mismas 12 cabezas) | **`OSL-3.0`** ✅, `develop/LICENSE.md` |

✅ **El core es OSL-3.0 y queda CONFIRMADO leyendo el fichero, por primera vez.**
🔴 **La mitad AFL-3.0 de la afirmación sigue SIN confirmar, y ahora se sabe por qué no basta un
barrido de raíz: las licencias de módulo viven en los directorios de los módulos, no en la raíz del
repositorio. Un sondeo de 37 grafías sobre la raíz es estructuralmente ciego a ellas.** ⇒ queda
nominado con su forma exacta, no como sospecha.

### 🔴 Dos filas que esta KB publica como `PolyForm` y NO son PolyForm

| Slug | Esta KB dice | Línea de título del fichero REAL | Qué es en realidad |
|---|---|---|---|
| [`Jxck-S/plane-notify`](https://github.com/Jxck-S/plane-notify) | `PolyForm` | *«# Plane Notify Source-Available License 1.0 · Copyright (c) Jack Sweeney and GRNDCTRL LLC. All rights reserved»* | **Licencia PROPIA del autor**, *source-available*, no una PolyForm. El lector sellado la filó **`Elastic`** |
| [`sepehr071/snapptrip-mcp`](https://github.com/sepehr071/snapptrip-mcp) | `PolyForm` | *«Required Notice: Copyright (c) 2026 Sepehr Radmard · Free for personal and non-...»* | **Aviso propio**, sin familia reconocible. Los dos lectores devuelven `None` |

🔑 **Las dos son licencias ARTESANALES que se parecen a PolyForm (no comercial, *source-available*)
sin serlo, y ninguna tabla de familias las va a reconocer nunca — porque no pertenecen a ninguna
familia.** ⇒ para una propuesta, **«licencia propia del autor» es una categoría que hay que poder
escribir**, y hoy esta KB sólo sabe escribir `UNKNOWN` o el nombre de una familia ajena.

---

## Pasada 123 (2026-12-30) — 🥇🥇🥇 La frase que esta KB vende como LA CLAVE de su vertical es FALSA, y los 24 módulos que importan traen un EULA comercial que PROHÍBE las obras derivadas

Esta KB publica, en la fila insignia de este mismo fichero, que **QloApps** es
*«**OSL-3.0 el core + AFL-3.0 los módulos**»*, y de ahí deriva su recomendación más citada:

> *«La asimetría de licencia es la clave: los módulos son AFL-3.0 (permisiva), así que la extensión
> propietaria va en un módulo, no en el core.»*

**Lleva 122 pasadas sin verificarse.** La 123 la verificó. **Es falsa en la dirección más cara
posible.**

### Cómo se midió (canal NUEVO en esta KB)

`gh api repos/{slug}/contents/...` devuelve **HTTP 403** en esta sesión, así que **la API de
contenidos no lista nada**. La 123 abrió un canal que esta KB no había usado nunca:

```bash
git clone --filter=tree:0 --no-checkout --depth 1 --branch develop \
  https://github.com/Qloapps/QloApps /tmp/qlo-tree
git -C /tmp/qlo-tree ls-tree HEAD modules/
```

Un **clon sin árboles** lista directorios **sin bajar un solo blob de código**. Instrumentos:
`compose/pasada123_modulos.py` y `compose/pasada123_eula.py`.
🔴 **`modules/` tiene 63 entradas pero sólo 61 son subcarpetas**: `.htaccess` e `index.php` no son
módulos, y contarlos habría inflado el denominador con dos no-módulos.

### Lo que hay realmente en los 61 módulos

| Canal | Reparto | Qué significa |
|---|---|---|
| **Fichero de licencia propio** | **24 de 61 lo traen · 37 no** | — |
| **De esos 24, cuántos son AFL-3.0** | 🔴 **CERO** | **Ninguno.** |
| **De esos 24, cuántos son OSL-3.0** | 🔴 **CERO** | **Ninguno.** |
| **De esos 24, cuántos son el EULA comercial de Webkul** | 🔴 **LOS 24** | `SOFTWARE LICENCE AGREEMENT`, 19.391 B |
| **Cabecera `.php` que nombra AFL-3.0** | **37 de 61** | **Son los módulos HEREDADOS de PrestaShop** (`@copyright 2007-2016 PrestaShop SA`) |
| **Cabecera `.php` que nombra OSL-3.0** | **24 de 61** | Son los módulos **propios de QloApps** (`@copyright Since 2010 Webkul`) |

🔑 **El reparto es casi perfectamente ANTI-CORRELADO, y ésa es la clave que la KB tenía al revés:
los módulos AFL-3.0 son los 37 BLOQUES DE TIENDA GENÉRICOS que QloApps hereda de PrestaShop
(`blockcart`, `blocknewsletter`, `blocksocial`, `bankwire`, `cheque`…). Los 24 módulos que
contienen la FUNCIONALIDAD HOTELERA son los que NO son AFL.**

### 🔴 La contradicción, dentro del mismo directorio

En **22 de los 24**, la cabecera del `.php` dice literalmente:

> `* This source file is subject to the Open Software License version 3.0`
> `* that is bundled with this package in the file LICENSE.md`

**y el `LICENSE.md` que esa cabecera CITA no es la OSL.** Es un contrato comercial que **no menciona
la OSL ni una sola vez** (`grep -c 'Open Software Licen[cs]e'` sobre el cuerpo = **0**; AFL = **0**):

| Cláusula del `SOFTWARE LICENCE AGREEMENT` | Texto |
|---|---|
| Naturaleza | *«made effective on the date of **the purchase** of the software between Webkul Software Pvt. Ltd.»* |
| Obras derivadas | 🔴 *«As creation of **Derivative Works by the Licensee is prohibited**…»* |
| Redistribución | *«Licensee **does not have the right** to hand over, sell, distribute, sub-license, rent, lease or lend any portion of the Software»* |
| Alcance | *«does not authorize the Licensee to **migrate the domain license to another domain**»* |
| Pago | *«License Fees shall be **non-refundable**»* |
| Ley aplicable | **«*laws of India*» · jurisdicción: «*the Courts at Delhi, India*»** |

**Los 2 restantes son peores:** `qloduitkupayment` y `qlopaypalcommerce` —**los dos módulos de
PAGO**— traen cabecera **AFL-3.0 (permisiva)** y envían el **mismo EULA comercial** como
`LICENSE.txt`. Y `qlohotelreports` **mezcla cabeceras OSL y AFL en ficheros distintos del mismo
módulo**.

### Qué módulos son, y por qué esto decide una propuesta

Los 24 con EULA incluyen **exactamente la funcionalidad por la que se elige QloApps**:

`hotelreservationsystem` (**el motor de reserva**) · `qlogooglehotelconnector` (Google Hotel Ads) ·
`qlocmconnector` (**channel manager**) · `qlohotelreview` · `qlositemap` · `qlocrontaskmanager` ·
`wkhotelroom` · `wkroomsearchblock` · `wkhotelfilterblock` · `wkhotelfeaturesblock` ·
`wkabouthotelblock` · `wktestimonialblock` · los seis `dash*` de analítica · `blocknavigationmenu`…

🔑 **La recomendación publicada —«la extensión propietaria va en un MÓDULO, no en el core»— apunta
al único sitio donde la licencia PROHÍBE las obras derivadas.** El core OSL-3.0 **sí** permite
derivar (con reciprocidad); el módulo hotelero **no**, y además ata la licencia **a un dominio** y
la cobra **por compra**. **Es el consejo exactamente invertido.**

> **Corrección de la fila insignia, para leer con la tabla de arriba:** donde este fichero dice
> *«OSL-3.0 el core + AFL-3.0 los módulos»*, léase: **OSL-3.0 el core (confirmado: `LICENSE.md`,
> línea 1 «*Open Software License ("OSL") v. 3.0*») + AFL-3.0 los 37 módulos HEREDADOS de
> PrestaShop + EULA COMERCIAL DE WEBKUL, ley de la India, en los 24 módulos propios —incluido el
> motor de reserva.** **El `README` del repositorio se titula *«An Open Source and Free Platform to
> Launch your own Hotel Booking website»*.**

### 🔴 Y una retractación de la pasada 122, medida en esta

La 122 publicó en este fichero que **dos filas que esta KB etiqueta `PolyForm` NO son PolyForm**:
`Jxck-S/plane-notify` y `sepehr071/snapptrip-mcp`. **La mitad de esa afirmación es falsa.**

| Slug | La 122 dijo | La 123 mide, leyendo el cuerpo entero | Veredicto |
|---|---|---|---|
| [`Jxck-S/plane-notify`](https://github.com/Jxck-S/plane-notify) | «no es PolyForm» | **Correcto.** `main/LICENSE`, 12.453 B, se AUTODECLARA: *«This is a custom license. Portions of its text are adapted from the PolyForm Shield License 1.0.0 and the Elastic License 2.0»* | ✅ **la 122 acertó** |
| [`sepehr071/snapptrip-mcp`](https://github.com/sepehr071/snapptrip-mcp) | «no es PolyForm» | 🔴 **ES PolyForm Noncommercial 1.0.0.** El título está en la **línea 8**: el autor IZÓ la cláusula *«Required Notice: Copyright (c) 2026 Sepehr Radmard»* por encima del título | ❌ **la 122 se equivocó** |

**Causa, y es la misma que `122-M2` le sacó a `familia()`: parar de leer demasiado pronto.** La 122
leyó la **primera línea**; la PolyForm Noncommercial **trae una cláusula `Required Notice` que el
autor puede colocar antes del título**. Sobre los 10 slugs `PolyForm` del estrato, el título de
familia aparece en la línea **1, 3, 5 u 8** — y **la etiqueta `PolyForm` que esta KB publica es
CORRECTA en 9 de 10** (`compose/pasada123_artesanal_v2.py`).
🔑 **«Licencia artesanal» es una categoría real y esta KB tiene UNA, no cinco: `plane-notify`, que
lo dice de sí misma en su primera línea.** Ver `123-P3` (**REFUTADA en 1**, cota ≥ 3) y `123-D1`.

---

## Pasada 124 (2026-12-30) — 🥇🥇🥇 UN REPOSITORIO CON **DOS** FICHEROS DE CONCESIÓN DE **FAMILIAS DISTINTAS**, Y TRES LECTORES INDEPENDIENTES ELIGIERON DISTINTO: LA PREGUNTA «¿QUÉ LICENCIA TIENE?» TIENE DOS RESPUESTAS DENTRO DEL PROPIO REPOSITORIO

> **Serie de ruido `#64`.** Medido con `compose/pasada124_canal_tree0.sh` sobre el estrato congelado
> de 30 filas de este mismo fichero. **Cero blobs de código.**

### El caso

[`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) — **2.020★**, rama por
defecto `main`, *push* **2026-12-28** (vivo) — **entrega DOS ficheros de concesión en la raíz**:

| fichero | línea de título, leída |
|---|---|
| `LICENSE` | `GNU GENERAL PUBLIC LICENSE — Version 3, 29 June 2007` |
| `LICENSE.LESSER` | `GNU LESSER GENERAL PUBLIC LICENSE — Version 3, 29 June 2007` |

(y además un `NOTICE.md`). **Tres lectores independientes, tres elecciones:**

| lector | devuelve | cómo eligió |
|---|---|---|
| **el instrumento de esta pasada** | **GPL-3.0** | 🔴 tomó `head -1` de las candidatas; `LICENSE` precede alfabéticamente a `LICENSE.LESSER` |
| **la API de GitHub** (`search/repositories`) | **GPL-3.0** | tercero, criterio no publicado |
| **este corpus**, `verticals/solutions.md:257` | **LGPL-3.0** | pasadas anteriores, leyendo fichero |

🔑 **Lo que esto NO es: no es que el corpus esté mal.** El par `GPL` + `LESSER` **es la forma
canónica en que se distribuye la LGPL**, porque la LGPL se define como la GPL más permisos
adicionales. **Lo que esto SÍ es: un repositorio cuya cardinalidad de concesión es DOS, archivado en
un corpus cuya celda de licencia tiene capacidad UNO.** Cualquier lector de un solo fichero devuelve
un valor correcto *del fichero que abrió* y falso *del repositorio*, **y no tiene forma de saber que
eligió.** ⇒ **`Patrón 237`.**

🔴 **Y el dato que lo vuelve accionable: la API cometió EXACTAMENTE el mismo error que mi
instrumento.** Dos lectores construidos por separado, con el mismo sesgo de orden, dando el mismo
valor incompleto. **Que dos fuentes coincidan no es corroboración cuando las dos pueden fallar por
el mismo motivo.** El único método que resuelve es **listar TODAS las candidatas y contarlas antes
de leer ninguna** — que es lo que esta pasada no hizo y la 125 debe hacer.

### 🔵 El campo `license` de la API, re-medido esta pasada: **inservible en 4 de 10**

| slug | API dice | fichero leído dice |
|---|---|---|
| `GIScience/openrouteservice` | `GPL-3.0` | **dos ficheros**, GPL **y** LGPL |
| `opentripplanner/OpenTripPlanner` | `NOASSERTION` | **LGPL** (`LICENSE`, legible) |
| `odoo/odoo` | `NOASSERTION` | **LGPL** (`LICENSE`, legible) |
| `moizkamran/ExcursioX` | `null` | **no hay fichero** (aquí el `null` acierta) |

⇒ **`NOASSERTION` sobre un `LICENSE` perfectamente legible, dos veces.** **La lectura del fichero
resolvió los tres casos que la API no supo nombrar.** Decimoséptima pasada de flota con la misma
conclusión: **el campo `license` de la API es una aserción de tercero, no una licencia.**

### ✅ Nominación 1, EJECUTADA: las cuatro recetas que recomendaban el módulo están marcadas

`124-M1` midió la composición **antes** de fijar ningún número —y por eso esta pasada no selló una
cota imposible—: de **4.572 bloques** en los ocho ficheros, **197 mencionan QloApps**, y el conjunto
que la nominación quería marcar tiene **exactamente 4 miembros**, los cuatro en este fichero:

| bloque marcado | cabecera |
|---|---|
| `verticals/solutions.md:2918` | *Pasada 60 — dónde se enchufa la procedencia del dato meteorológico* |
| `verticals/solutions.md:3255` | *Plataformas verticales — addendum de la pasada 70* |
| `verticals/solutions.md:3516` | *Añadido pasada 78 — plataformas reales del vertical contractual* |
| `verticals/solutions.md:4563` | *Pasada 105 — el estrato de CHANNEL MANAGER* |

(líneas **medidas antes** de insertar; la inserción fue **de abajo arriba** y
`compose/pasada124_marca.py` **verificó las cuatro cabeceras y abortaba si alguna no coincidía** —
las cuatro coincidieron.)

**`124-P1` ACIERTO.** Re-corrido el clasificador **sin tocarlo**:
`A_RECOMIENDA_MODULO_SIN_AVISO` **4 → 0**, y `B_RECOMIENDA_MODULO_CON_AVISO` **14 → 18**.
🔑 **Las otras tres clases no se movieron ni una unidad (34, 32, 113 antes y después): los cuatro
bloques fueron exactamente a donde debían y ninguno más se tocó.** Esa conservación es la
verificación, no el 0.

🔴 **Lo que la marca NO arregla:** el bloque de **4563** sigue diciendo en su prosa *«Extender
QloApps (OSL-3.0 núcleo + AFL-3.0 módulos)»* y el de **2918** sigue publicando *«Módulo de ficha de
destino y motor de reserva»*. **La marca los encabeza con la retractación; no reescribe la frase.**
Reescribir 197 bloques es trabajo de otra pasada y **se nomina, no se simula.**

---

## 🔁 Pasada 125 (2026-12-30) — **el hueco de la plataforma vertical, declarado en vez de rellenado**

> **Serie de ruido #65.** La consulta obligada `open source platform travel ERP CRM MIT Apache` se
> corrió entera. **Lo que devolvió es un hueco, y un hueco informado es información.**

### 🔴 No hay ERP/CRM **específico de viaje** bajo MIT, Apache 2.0 ni BSD

La consulta devolvió **cuatro** candidatos de dominio travel y **ninguno sirve a un estudio**:

| candidato | qué es | por qué NO entra como fila |
|---|---|---|
| **Travilo** (SourceForge) | booking + ticketing + finanzas + gestión B2B de agentes + CRM | 🔴 **no publica licencia** en la ficha. **Sin concesión nombrada no hay fila** |
| **PHPTravels** | CRM de viaje «con código fuente incluido» | 🔴 **producto COMERCIAL por tramos de pago.** *Source-available*, **no open source** |
| **ICARO** (SourceForge) | herramienta para agencia de viaje | **GPLv2** — copyleft fuerte, **fuera del foco MIT/Apache/BSD** |
| **TravelCRM** (PyPI) | CRM en Pyramid para agencias | **no declara licencia** en la ficha del paquete |

⇒ **El patrón del vertical se sostiene, por enésima pasada: lo permisivo es GENÉRICO y lo
específico de viaje es COPYLEFT o CERRADO.** Lo permisivo que devolvió la consulta
—`krayin/laravel-crm` (MIT), `hcengineering/platform` (Huly, Apache-2.0),
`apache/ofbiz-framework` (Apache-2.0)— **no es de viaje**, y **los tres ya están en este corpus**.
⚠️ **Las licencias de esta tabla provienen de FICHAS DE DIRECTORIO, no de lectura de fichero de
concesión**, y van etiquetadas como tales: **este corpus no las publica como filas verificadas.**

### 🟢 Lo que sí quedó verificado por lectura de fichero esta pasada, sobre filas YA publicadas

| plataforma | concesión REAL, leída | consecuencia para un encargo |
|---|---|---|
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) (14.738★, rama **`develop`**) | **`LICENSE.md` → OSL-3.0** | núcleo OSL-3.0; **los módulos son otra cosa** — ver `Patrón 233` y `Receta P123-1` |
| [`odoo/odoo`](https://github.com/odoo/odoo) (56.757★, rama **`20.0`**) | **`LICENSE` → LGPL** + un **`COPYRIGHT`** que no concede | LGPL: **enlazable**, pero la API de GitHub dice `NOASSERTION` y un inventario automático lo deja en blanco |
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) (2.812★, rama **`dev-2.x`**) | **`LICENSE` → LGPL**, fichero único | idem: **`NOASSERTION` en la API** |
| [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) (2.020★) | **`LICENSE` GPL + `LICENSE.LESSER` LGPL + `NOTICE.md`** | 🟢 **LGPL-3.0 CONFIRMADA.** La API dice `GPL-3.0` y **descalificaría de más** |
| [`ZUGFeRD/mustangproject`](https://github.com/ZUGFeRD/mustangproject) (535★, rama **`master`**) | **`LICENSE` → Apache-2.0** + `NOTICE` | **facturación electrónica alemana, Apache-2.0**: el tramo fiscal EMEA sí es permisivo |
| [`TaskarCenterAtUW/workspaces-backend`](https://github.com/TaskarCenterAtUW/workspaces-backend) (4★) | ✅ **`main/LICENSE.template` → MIT íntegra, 1.074 B leídos en la 145** (*«Copyright (c) 2024 Luciano Garbarino»*) | usable; es **la mitad servidora** del stack |
| [`TaskarCenterAtUW/workspaces-frontend`](https://github.com/TaskarCenterAtUW/workspaces-frontend) | 🔴 **SIN CONCESIÓN.** La 145 lo sondeó en `main`, `master` **y `develop` — que es su rama por defecto real** (`git ls-remote --symref`) — y en las 9 grafías de `develop`: **0 de 41 rutas** | 🔴 **La mitad cliente del stack NO es redistribuible.** Fila propia desde la 145: el par era asimétrico y la celda única lo escondía en una subordinada |

🔑 **Tres de las seis plataformas insignia de este vertical NO viven en `main` ni en `master`**
(`develop`, `20.0`, `dev-2.x`). **Un `git clone` sin `--branch` resuelto por `ls-remote --symref`
trae otra cosa de la que el pliego dice.**

### 🔴 Advertencia de composición para un pliego, nueva y concreta

[`TelivityAI/haip`](https://github.com/TelivityAI/haip) (Apache-2.0, 73★) es **código Apache-2.0 sin
el modelo dentro**. Su `THIRD_PARTY_LICENSES` dice que **no redistribuye pesos** y que el modelo
**se entrega aparte como GGUF para Ollama**, derivado de **Gemma 4 E4B** (Google DeepMind) y
**Qwen 3.5-4B** (Alibaba). ⇒ **Componer sobre `haip` es aceptar DOS cadenas de licencia, y la del
modelo no está en el repositorio.** Un inventario que lea sólo `LICENSE` publica «Apache-2.0
limpio» y **no ve que el artefacto que hace funcionar al producto viaja por otro canal.**

---

## Pasada 126 (2026-12-30) — qué NO es una concesión en las plataformas insignia de este vertical

> **Serie de ruido #66.** Cuerpos leídos, no inferidos: `compose/pasada126_cuerpos.tsv`.

Esta pasada abrió los ficheros que un inventario confunde con licencias en **tres plataformas que
este vertical recomienda**, y ninguna de las tres cambia de veredicto — pero las tres cambian de
RAZÓN, que es lo que un pliego necesita saber:

| Plataforma | Fichero que confunde | Qué es realmente | Concesión que de verdad manda |
|---|---|---|---|
| **Odoo** ([odoo/odoo](https://github.com/odoo/odoo), 56.758★) | `COPYRIGHT` (433 B, rama `20.0`) | Aviso de titularidad: *«Most of the files are Copyright (c) 2004-2015 Odoo S.A.»* | **LGPL-3.0** (`LICENSE`) — **los módulos propietarios SIGUEN permitidos** |
| **TREK** ([liketrek/TREK](https://github.com/liketrek/TREK), 16.677★) | `NOTICE.md` (6.876 B) | **Atribución de DATOS de terceros** (geoBoundaries, fronteras admin-0/admin-1) | **AGPL-3.0** — copyleft de red, sin cambios |
| **Mustangproject** ([ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject), 535★) | `NOTICE` (2.425 B) | Boilerplate del apéndice Apache: *«you may not use this file except in compliance with the License»* | **Apache-2.0** (`LICENSE`) |

🔑 **El hallazgo útil para un encargo no es la licencia —ya estaba bien publicada— es que
`NOTICE` de TREK impone una OBLIGACIÓN DISTINTA de la licencia del código:** atribuir
**geoBoundaries** en el producto. **Un estudio que cumpla la AGPL-3.0 y no atribuya los datos
sigue incumpliendo**, y eso no está en ninguna celda de licencia de esta KB.
⇒ Ver `Receta P126-2`.

🔴 **Y el aviso operativo:** `odoo/odoo` se encontró en la rama **`20.0`**, no en `main` ni en
`master` (`Patrón 238`, re-confirmado). Un `git clone` sin `--branch` sobre esta plataforma trae
otra cosa de la que diga el pliego.

---

## Pasada 127 (2026-12-30) — la plataforma insignia de este vertical sí concede, y la pasada anterior casi publica lo contrario

### ✅ `Qloapps/QloApps` — OSL-3.0, y la celda publicada estaba BIEN

[`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) (PMS y motor de reserva hotelera sobre
PrestaShop) publica `LICENSE.md` de **10.365 B: la Open Software License v3.0 íntegra**, cuyo
artículo 1 otorga expresamente — *«Licensor **grants** You a worldwide, royalty-free,
non-exclusive, sublicensable license»*.

🔴 **Y la regla del verbo que esta KB mandó implementar la declaró NO CONCEDE** (`127-D1`),
porque el patrón exigía *«Licensor **hereby** grants»* y **la OSL no escribe «hereby»**. La celda
de `verticals/solutions.md` **no se cambia**: estaba bien antes y sigue bien. **Lo que falló fue
el instrumento nuevo, sobre la primera plataforma vertical que tocó.** ⇒ `Patrón 246`.

🔑 **Dos pasadas, dos errores de signo contrario sobre plataformas insignia de este vertical:** la
126 estuvo a una minúscula de publicar `Apache-2.0` sobre la `LGPL-3.0` de `openrouteservice`
(**permisivo**); la 127 negó la `OSL-3.0` de `QloApps` (**restrictivo**). **Ninguno de los dos lo
habría detectado un test de que «el instrumento corre sin error»: los dos corrieron limpios.**

### ⚠️ `opentripplanner/OpenTripPlanner` — LGPL de verdad, y un fichero que no lo demuestra

OTP publica en `dev-2.x` un `LICENSE` de **2.195 B** que es la **cabecera de aviso que la FSF
prescribe** (*«This program is free software: you can redistribute it and/or modify it under the
terms of the GNU Lesser General Public License»*) y **no incluye el texto de la licencia**.

Para un estudio: **OTP es LGPL-3.0-or-later y eso no está en duda.** Lo que esta pasada mide es
que **la fila no se puede verificar leyendo un único fichero**, porque el proyecto declara por
referencia. **Se mantiene la celda y se anota el canal** — exactamente al revés que con un
`NOTICE` de Apache, que también remite pero **sobre un repositorio cuyo `LICENSE` sí trae el
texto**. 🔑 **Remitir no es lo mismo cuando no hay nada más a lo que remitir.**

### Atribución de DATOS en las plataformas: el entregable que falta

Ninguna de las plataformas verticales de este fichero (`QloApps`, `hoteldruid`, `Kamra PMS`,
`open-hotel-pms`, `OpenKos`, `condo`) trae fichero de atribución de datos — **no empaquetan
cartografía**. Las que sí la traen son las de **plano terrestre** (`TREK`, `openflights`), y esas
están en `repos/foundations.md`.

⇒ **Para un engagement hotelero puro, el inventario de licencias de código basta. En cuanto entra
un mapa, un itinerario o un cálculo de ruta, hacen falta DOS inventarios.** Ver
`Receta P127-1`.

> **Serie de ruido #67** — ver `agents/trending.md`.

## Pasada 128 (2026-12-30) — la plataforma de datos abiertos que un pliego de movilidad necesita estaba marcada como inutilizable por el propio lector de esta KB

### 🥇🥇 Lo que cambia en un pliego, en una frase

Un estudio que leyera las tablas de esta KB a través de su lector de producción habría concluido que
**21 repositorios de datos abiertos de transporte y aviación no tienen concesión utilizable.**
Son **CC0-1.0**: la licencia **más permisiva que existe**, sin atribución, sin *copyleft*, sin
obligación alguna sobre la obra derivada. 🔑 **El error iba en la dirección cara: hacía descartar
exactamente el material que no impone ninguna condición.**

| Plataforma / base | Qué aporta a un pliego de viaje | Licencia (LEÍDA) |
|---|---|---|
| [`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) + [`WSDOT/wzdx.models`](https://github.com/WSDOT/wzdx.models) | Especificación y modelos de **obra en calzada** (Work Zone Data Exchange) — afectación de ruta en NA | **CC0-1.0** (7.048 B) |
| [`vradarserver/standing-data`](https://github.com/vradarserver/standing-data) | **Aeronaves, aerolíneas, aeropuertos y rutas** — padrón de referencia para aviación | **CC0-1.0** (7.048 B) |
| [`public-transport/transitous`](https://github.com/public-transport/transitous) + [`Traewelling/transitous-licenses`](https://github.com/Traewelling/transitous-licenses) | **Agregación GTFS multi-país** y el inventario de licencias de cada *feed* | **CC0-1.0** en el de licencias; 🔴 **sin fichero localizable** en `transitous` |
| [`MobilityData/mobility-database-catalogs`](https://github.com/MobilityData/mobility-database-catalogs) | Catálogo canónico de *feeds* GTFS/GTFS-RT | **Apache-2.0** (11.357 B) |
| [`itsleeds/openraildata`](https://github.com/itsleeds/openraildata) | Datos de **ferrocarril británico** | **CC0-1.0** (7.048 B) |
| [`mak4lab/aphis-pet-travel-data`](https://github.com/mak4lab/aphis-pet-travel-data) | Requisitos de **viaje con animales** por país | **CC0-1.0** (7.048 B) |
| [`y8y-hq/llms-txt-for-hotels`](https://github.com/y8y-hq/llms-txt-for-hotels) | `llms.txt` para hotelería — **visibilidad del hotel independiente ante un agente** | **CC0-1.0** (aviso corto, 181 B) |

🔴 **`Traewelling/transitous-licenses` merece una lectura aparte: es un repositorio CC0 cuyo
CONTENIDO es el inventario de licencias de los *feeds* de terceros.** Su propia concesión es
permisiva; **las de los datos que cataloga, no necesariamente.** Es `Receta P127-1` en su forma más
limpia: **el inventario A y el inventario B son objetos distintos incluso cuando viven en el mismo
repositorio.**

### 🔴 Advertencia de composición para un pliego, nueva y concreta

**No se acepta una celda de licencia como concesión si el fichero que la respalda concede sobre
OTRO repositorio.** Caso medido: `legalize-dev/legalize-eu` publica
*«the software that generates and maintains this repository is open source under the MIT License:
github.com/legalize-dev/legalize-pipeline»*. 🔑 **El MIT es real y no cubre este repositorio.** Para
un pliego, la pregunta no es *«¿qué licencia nombra el fichero?»* sino **«¿sobre QUÉ OBRA la
nombra?»** — y esa pregunta no existía en ninguna receta de esta KB hasta esta pasada.
⇒ `Receta P128-1`.

### 🔧 Y la obligación de datos, que sigue sin estar donde se la busca

De las 8 plataformas de ruteo publicadas, **7 nombran de qué extracto de OpenStreetMap se alimentan
y sólo `valhalla/valhalla` nombra la ODbL que lo gobierna.** **La obligación no está ausente del
ecosistema: está ausente del repositorio que la hereda** — y un itinerario servido a un cliente
sigue siendo una *Produced Work* de la ODbL aunque ningún README lo diga. ⇒ `Receta P128-2`.

> **Serie de ruido #68** — ver `agents/trending.md`.

## Pasada 129 (2026-12-30) — el padrón de transporte abierto se puede tomar entero; la plataforma «Apache» no era Apache

### 🥇 `public-transport/transitous` pasa de «sin concesión» a **base utilizable, con la línea trazada**

| Plataforma | Repo | Licencia (verificada) | Stars | Stack | Caso de uso |
|------------|------|----------------------|-------|-------|-------------|
| **Transitous** | [`public-transport/transitous`](https://github.com/public-transport/transitous) | **Datos CC0-1.0 · código AGPL-3.0** (`REUSE.toml`, leído) | **794** | Python + MOTIS, despliegue Ansible | Agregación GTFS multi-país. **Se toma el catálogo de *feeds* (CC0, sin atribución) y se deja el código fuera del binario entregado.** 🔑 **La licencia parte el repositorio en dos y hay que respetarlo en el empaquetado, no en el contrato** |
| **Huly** | [`hcengineering/platform`](https://github.com/hcengineering/platform) | 🔴 **EPL-2.0** (`LICENSE` **14.197 B**, `sha12 8c349f80764d`) — **NO Apache-2.0** | **28.413** | TypeScript, Node | Suite de gestión (proyectos, CRM, RRHH) como back-office de agencia. 🔴 **El roundup que la recomienda dice *«fully open-source under the Apache License 2.0»*; el fichero dice Eclipse Public License v2.0.** **EPL-2.0 es copyleft por FICHERO: modificar un fuente obliga a publicar ESE fuente.** Usable, pero el pliego debe decirlo |
| **Krayin CRM** | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | **MIT** (`LICENSE` 1.078 B) | **24.465** | PHP/Laravel, MySQL | CRM de agencia de viajes sin condición de copyleft. **La alternativa permisiva a Huly, y la diferencia de licencia es el argumento** |
| **Apache OFBiz** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (`trunk/LICENSE` 11.906 B) | 1.194 | Java, Groovy | Back-office de turoperador. 🔴 **Usar `ofbiz-framework`: `apache/ofbiz` lleva muerto desde `2020-04-27`** |

🔑 **Las tres plataformas genéricas de esta tabla cubren el hueco que esta KB lleva midiendo desde
el principio —no existe un ERP de viaje open source— y la variable que las separa NO es la
funcionalidad, es la licencia: MIT (Krayin) < Apache-2.0 (OFBiz) < EPL-2.0 (Huly) < AGPL (el código
de Transitous).** Para un entregable cerrado a cliente, ese orden ES el orden de preferencia.

### 🔴 Lo que NO entra en la tabla, con el motivo leído

- **`MikkoParkkola/trvl`** — **`PolyForm Noncommercial License 1.0.0`** (4.623 B, leído). **Prohíbe
  el uso comercial.** No es candidato para ningún engagement, por capaz que sea el agente.
  🔑 **Y el aviso que importa: el lector de esta KB le asigna `familia: None` y la API
  `NOASSERTION`. Una licencia que prohíbe lo único que un estudio quiere hacer queda archivada
  exactamente igual que un fichero ausente.**
- **`michaelpersonal/trip-optimizer`** — **404 en 15 grafías** con el repo vivo: sin concesión.

## Pasada 130 (2026-12-30) — una plataforma vertical nueva, y la primera cuya concesión es canónica byte a byte

| Plataforma | Repo | Licencia (verificada) | Stars | Último push | Stack | Caso de uso |
|------------|------|----------------------|-------|-------------|-------|-------------|
| **OTAIP** (Open Travel AI Platform) | [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) | **Apache-2.0** · `LICENSE` **11.357 B** — **el texto canónico de SPDX byte a byte** (`sha256` del canónico = el del fichero) | 50 | **2026-12-29** | TypeScript | **Orquestación de agentes para OPERACIONES de viaje**: 70 agentes repartidos en **10 etapas del ciclo de la transacción** (inspiración → reserva → servicio → posventa). **Es la primera pieza de esta KB que modela la TRANSACCIÓN entera y no un tramo.** 🔴 **Se declara «open core»: Apache-2.0 cubre lo publicado; lo que haya detrás del core no lo dice este fichero.** Mismo autor que **`TelivityAI/haip`**, el PMS que esta KB ya recomienda ⇒ **se pueden componer con un solo proveedor** |

### Por qué OTAIP entra en `verticals/` y no en `agents/`

Las filas de `agents/top.md` son **piezas**: un planificador, un MCP de hoteles, un *skill* de
reserva. OTAIP es **el armazón donde esas piezas encajan**, y ése es el criterio de este fichero:
*algo que ya opera, no un framework vacío*. 🔑 **Con `haip` (PMS, Apache-2.0, API-first) del mismo
autor, es la primera vez que esta KB puede proponer back-office y orquestación de agentes bajo la
MISMA licencia permisiva y el MISMO mantenedor** — que es exactamente lo que falta cuando hay que
explicarle a legales por qué un piloto toca cuatro repositorios con cuatro licencias.
🔴 **Y la advertencia que va con ello: un solo mantenedor para dos piezas del stack es también un
solo punto de fallo. 50★ y 60★ no son una comunidad.**

### 🔴 Lo que NO entra, y la razón es la misma de siempre

[`danatoku/travelcrm-suite`](https://github.com/danatoku/travelcrm-suite) se anuncia como *«travel CRM
extension for SuiteCRM, distributed under the MIT License»*. **404 en las 19 grafías** (las 15 de la
129 más `.reuse/dep5` y tres rutas de `LICENSES/`), y `ls-remote` sirve el repo: **existe y no
concede nada.** Sin concesión = **todos los derechos reservados**, y una extensión de CRM es
precisamente lo que un engagement querría modificar.
🔑 **Segunda pasada seguida con el mismo patrón** (`yealexchen/flyai` en la 128, `MikkoParkkola/trvl`
en la 129): **la prosa que nombra una familia y el fichero que la otorga son dos cosas distintas, y
en el vertical de viaje la prosa gana por goleada en los *roundups*.**

## Pasada 131 (2026-12-30) — el vertical de operación turística abierta: un candidato nuevo y por qué NO se recomienda

> **Serie de ruido #71.** Existencia por `ls-remote --symref`; metadatos por
> `gh api search/repositories`; **concesión por lectura del fichero, 15 grafías.**

### Candidato medido y DESCARTADO, con el número delante

| Plataforma | Repo | Rama | Licencia | Stars | Último push | Veredicto |
|---|---|---|---|---|---|---|
| **TourGeek** | [`tourgeek/tourgeek`](https://github.com/tourgeek/tourgeek) | `master` | **`null`** (API) · **0 de 15 grafías servidas** | 4 | **2023-04-01** | 🔴 **DESCARTADO: muerto hace 3 años y 9 meses, y sin concesión** |

`tourgeek` apareció como *«open source tour operation system»* con reserva y contabilidad — **el
único slug genuinamente nuevo que devolvió la consulta obligada de plataformas verticales.** Existe
(`ls-remote` resuelve `master` en `c32282e9`), pero **lleva sin un commit desde el 1 de abril de
2023** y **no sirve fichero de licencia en ninguna de las 15 grafías**.
🔑 **Se publica como descarte MEDIDO y no se omite:** la consulta de verticales lleva varias pasadas
devolviendo el mismo conjunto, y **decir cuál es el candidato nuevo y por qué no sirve es
información; callarlo se parece demasiado a no haber buscado.**

**Sus repositorios hermanos tampoco salvan el caso:** `tourgeek/tourgeek-parent` (0★, 2023),
`tourgeek/workspace` (0★, 2023) y `tourgeek/docker-tourgeek` (**Apache-2.0**, 0★, **2019**).
🔴 **El único de la familia que declara Apache-2.0 es el envoltorio de Docker, no el sistema** —
**que es exactamente la trampa de QloApps al revés**: allí lo permisivo eran los módulos de tienda
heredados y no el motor hotelero; aquí lo permisivo es el `Dockerfile` y no la aplicación.

### Pieza nueva utilizable, en el lado del hotel independiente

| Plataforma | Repo | Licencia (LEÍDA) | Stars | Último push | Dónde encaja |
|---|---|---|---|---|---|
| **govisit-toolkit** | [`inhotel-io/govisit-toolkit`](https://github.com/inhotel-io/govisit-toolkit) | **MIT** · `CONCEDE: true` · `LICENSE` 1.070 B @`main` | 8 | **2026-12-30** | Capa de visita/estancia para hotelería independiente; **8★, así que es pieza de composición, no plataforma** |

🔴 **No sustituye a un PMS y no se presenta como tal.** La recomendación de esta KB para un núcleo
hotelero permisivo **sigue siendo [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms)**
(Apache-2.0 verificada, rama por defecto `develop`), y **sigue vigente la corrección de la pasada
123: los 24 módulos hoteleros de QloApps traen un EULA comercial de Webkul que PROHÍBE las obras
derivadas, y CERO de ellos son AFL-3.0.** Ver `Receta P123-1`.

## Pasada 132 (2026-12-30) — una primitiva de reserva permisiva, y un BSD de nueve años que NO es una vertical de viaje

> Verificadas el 2026-12-30. Concesión **leída del fichero** con `lector_concesion_v5.py`.

### Nueva pieza vertical: la primitiva de reserva

| Plataforma | Repo | Licencia (verificada) | ★ | Stack | Caso de uso |
|---|---|---|---|---|---|
| **thebookingkit** | [`zainalshanan/thebookingkit`](https://github.com/zainalshanan/thebookingkit) | **MIT** ✅ leída | 15 | TypeScript, *headless* | esquema de base, scheduling y disponibilidad para construir un motor de reserva propio |
| **konaklamaflow** | [`erenariel/konaklamaflow`](https://github.com/erenariel/konaklamaflow) | **MIT** ✅ leída | 15 | privacidad primero | revisión de operación de reservas hoteleras |

🔴 **Las dos son piezas, no plataformas, y las dos están poco mantenidas** (`konaklamaflow`:
ocho días de actividad; `thebookingkit`: vivo pero 15★). **No sustituyen a un PMS.**

### 🔴 `phpvms/phpvms`: 204★, BSD-3-Clause verificada, y aun así NO entra en esta lista

[`phpvms/phpvms`](https://github.com/phpvms/phpvms) es un sistema maduro —**2017, push de hoy,
204★**— de **gestión de aerolíneas VIRTUALES**: la comunidad de simulación de vuelo. Su
`LICENSE` es un **BSD-3-Clause verbatim** y esta pasada lo verificó leyéndolo.

🔑 **No se recomienda como vertical de partida de viaje porque no opera viaje: opera un hobby.**
Aparece en esta KB por otra razón —es el fichero que destapó el fallo del lector (`132-D1`)— y se
deja escrito aquí **para que una búsqueda futura por «airline management, BSD, 204★» no lo
encuentre en `verticals/` y lo tome por lo que no es.** **Dominio primero, licencia después.**

### Lo que sigue vigente

**La recomendación de esta KB para un núcleo hotelero permisivo sigue siendo
[`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms)** (Apache-2.0 verificada, rama por
defecto `develop`, **190★ y push del 2026-12-30** — comprobado hoy). **Y sigue vigente la
corrección de la pasada 123: los 24 módulos hoteleros de QloApps traen un EULA comercial de Webkul
que PROHÍBE las obras derivadas, y CERO de ellos son AFL-3.0.**

## Pasada 133 (2026-12-30) — el residuo que una cota quería hacer pequeño es donde viven las licencias que un estudio NO puede usar

> Medido con `compose/pasada133_membresia.py` (**cero red**, 352 cuerpos) y verificado abriendo
> los seis ficheros uno por uno. Sobre sellado en `8bfe2e5`.

### `133-P3` REFUTADA (6, el bar era < 3) — y la refutación es el hallazgo

La nominación 2 de la 132 pedía una **regla de pertenencia** del corpus de cuerpos, con el bar de
dejar el residuo `familia: None` **por debajo de 3**. La regla se escribió **sin nombrar ni un
fichero**, como el sobre se obligó:

| Regla | Enunciado |
|---|---|
| **R1 pertenencia** | un cuerpo pertenece al corpus de concesiones si su **NOMBRE promete una concesión**; un nombre de documentación no la promete |
| **R2 población** | un cuerpo del repositorio que esta KB usa como **conjunto de validación** no es población de medida (`Patrón 267`) |
| **R3 clases** | dentro del corpus: `CONCESION` · `PUNTERO` (nombra y no otorga) · `PROCEDENCIA` · `RESIDUO` |

Resultado sobre 352 cuerpos: **CONCESION 99 · PUNTERO 34 · PROCEDENCIA 17 · RESIDUO 6 ·
NO_MIEMBRO 186 · VALIDACION 10.**

**El residuo quedó en 6 y la cota cae. Pero los 6 tienen TODOS una licencia** — ninguno es un
repositorio sin licenciar:

| Repo | Qué es realmente su `LICENSE` | ¿Puede un estudio construir encima? |
|---|---|---|
| [`jeangnc/us-visa-bot`](https://github.com/jeangnc/us-visa-bot) | **PolyForm Noncommercial 1.0.0** (4.550 B) | 🔴 **NO — prohíbe uso comercial** |
| [`mater1996/travel-planning`](https://github.com/mater1996/travel-planning) | **PolyForm Noncommercial 1.0.0** (4.626 B) | 🔴 **NO — prohíbe uso comercial** |
| [`n8n-io/n8n`](https://github.com/n8n-io/n8n) | **Sustainable Use License**, y los ficheros con `.ee.` en el nombre **quedan FUERA** de ella | 🔴 **Con cuidado — el núcleo sí, los módulos `.ee.` exigen licencia Enterprise** |
| [`visa/trusted-agent-protocol`](https://github.com/visa/trusted-agent-protocol) | **no es una licencia**: remite a los *Visa Developer Center Terms of Use* (398 B) | 🔴 **Indeterminado — hay que leer unos términos externos** |
| [`w3c/baggage`](https://github.com/w3c/baggage) | **DOS licencias por tipo de fichero**: W3C Software and Document License para los *reports*, **W3C 3-clause BSD** para los tests | ⚠️ **Sí, pero depende de QUÉ fichero se copie** |
| [`NOAA-MDL/iwxxm-us-modelling`](https://github.com/NOAA-MDL/iwxxm-us-modelling) | obra del Gobierno de EE. UU. (17 U.S.C. §105): **concede licencia de uso sólo FUERA de Estados Unidos** | ⚠️ **Sí, con un límite GEOGRÁFICO en la propia concesión** |

🥇🥇🥇 **Éste es el resultado que importa de toda la pasada: una cota que pedía «haz el residuo
pequeño» estaba pidiendo esconder cuatro licencias que prohíben exactamente lo que un estudio hace.**
Si `133-P3` hubiera salido 2, el informe habría dicho *«residuo resuelto»* y **dos PolyForm
Noncommercial, un módulo Enterprise y un puntero a términos de Visa se habrían ido con él.**
⇒ `Patrón 272`. 🔑 **El residuo de un clasificador de licencias no es ruido: es donde se acumula
todo lo que no cabe en SPDX, y lo que no cabe en SPDX suele ser lo restrictivo.**

🔴 **`mater1996/travel-planning` apareció en una de las búsquedas obligadas de ESTA pasada**, citado
por un recopilatorio como *«proyecto Python de planificación de viaje»*. **Un recopilatorio lo
recomienda; su fichero dice PolyForm Noncommercial.** `Patrón 266` otra vez, en su forma más cara:
**el riesgo no es sólo que el repo no sea de viaje, es que sea de viaje y no se pueda usar.**

### `NOAA-MDL/iwxxm-us-modelling`: una concesión con frontera

> *«The Department of Commerce hereby **grants to Recipient** a royalty-free, nonexclusive license to
> use, copy, and create derivative works of the Software **outside of the United States**.»*

El lector no la nombra, y la razón es fina: la 132 añadió el patrón de ODbL
*«grants **to** You a worldwide, royalty-free, non-exclusive»* y **este texto dice `Recipient`, no
`You`, y NO dice `worldwide` — porque la concesión excluye EE. UU.** 🔑 **La palabra que falta en
el patrón es justamente la que lleva la restricción legal.** Para un encargo de aviación
meteorológica en Norteamérica, **esta licencia es la que menos sirve, y es la que peor se lee.**

### Una vertical nueva, medida: CMS de operador turístico

| Plataforma | Repo | Licencia (leída) | ★ | Región | Qué resuelve |
|---|---|---|---|---|---|
| tanzania-tourism-cms | [`cleven12/tanzania-tourism-cms`](https://github.com/cleven12/tanzania-tourism-cms) | **MIT** ✅ (1.063 B) | 1 | EMEA | **Strapi v5** preconfigurado para operadores turísticos y agencias (Tanzania): catálogo de tours, reservas, contenidos |

**Por qué entra aun con 1★:** es el patrón que esta sección busca —**una plataforma estándar
(Strapi) con el modelo de datos del vertical ya hecho**, igual que Odoo para ERP u OpenMRS para
salud— y su concesión es MIT leída del fichero. 🔴 **Y se marca lo que es: 1★ y push de hace
2,5 meses. Es un punto de partida de modelado, no una base mantenida.**

## Pasada 134 (2026-12-30) — ninguna vertical nueva, dos bases re-verificadas, y un fichero de licencia que concede como MIT y prohíbe facturar

> **Serie de ruido #74** — ver `agents/trending.md`. Licencias **leídas del fichero** con
> `compose/lector_concesion_v6.py` (15 grafías × 2 ramas). Sobre sellado en `5ab7595`.

### Las dos bases genéricas del vertical, re-verificadas hoy

| Plataforma | Repo | Licencia LEÍDA | ★ | Último push | Para qué sirve aquí |
|---|---|---|---|---|---|
| **Apache OFBiz** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** ✅ (`LICENSE@master`) | 1.194 | 2026-12-26 | ERP/CRM de la ASF. **No es travel, y por eso sigue entrando:** las ocho consultas de esta pasada vuelven a confirmar que **no existe un ERP de travel open source permisivo** 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) |
| **Krayin CRM** | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | **MIT** ✅ (`LICENSE@master`) | 24.467 | 2026-12-28 | CRM Laravel permisivo: la capa de cliente de una agencia, sin copyleft. **+24k★ y push de anteayer** |

**Ninguna de las dos es nueva en esta KB** y **no se añade ninguna fila**: se re-verifican porque
la consulta mandada `open source platform travel ERP CRM MIT Apache` volvió a devolverlas, y
porque el campo `license` de la API coincidió esta vez con el fichero en las dos (no siempre lo
hace: ver abajo).

### 🥇 El caso que ninguna vertical debería copiar: `Hsuant/LifeLens`

```
CC BY-NC 4.0 License

Copyright (c) 2025 Hsuant <...>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this work (the "Material"), to use, copy, modify, adapt, merge, publish,
distribute, and/or share copies of the Material, subject to the following
conditions:

1. Attribution — ...
2. NonCommercial — You may not use the Material for any commercial purposes,
   including selling, licensing, or otherwise exploiting it for financial gain, ...
```

🔑 **Es la frase de concesión del MIT con una prohibición de uso comercial pegada debajo.** Un
lector que resuelva por el **verbo** lo archiva como **MIT**; uno que resuelva por el **título**
lo archiva como **CC BY-NC**. **Las dos lecturas son opuestas para un estudio que factura, y la
permisiva es la que sale del canal más moderno.** `v6` lo nombra bien (`CC-BY-NC-4.0`) **porque
el título va primero**; el lector por articulado lo llama `MIT-0`. ⇒ `Patrón 274`.

🔴 **Regla para elegir una vertical de partida, escrita a partir de este caso:** un fichero de
licencia **no se resume por su primera línea ni por su verbo**: hay que leer **las condiciones
numeradas**. Cuatro repositorios de esta KB conceden con verbo permisivo y **prohíben el uso
comercial** (`ClickHouse/adsb.exposed`, `tbsalling/aismessages`, `chris-dworschak/acled.api`,
`Hsuant/LifeLens`). **Para un encargo de cliente, esos cuatro son intocables.**

### 12 celdas de este fichero están contradichas por el fichero del repositorio

`134-P3` las cuenta: **12 celdas** de `verticals/solutions.md` llevan hoy marcador de
no-concesión sobre repositorios cuyo fichero **sí concede**. **Contadas y nominadas, no
reescritas** (`128-P1`). Lista completa con línea en `compose/pasada134_filas.json`.

## Pasada 135 (2026-12-30) — las verticales que un estudio NO puede usar están bien escritas en esta tabla y mal archivadas en su instrumento

**Verticales nuevas añadidas: 0.** La consulta mandada `open source platform travel ERP CRM MIT
Apache` devolvió exactamente los mismos candidatos travel-específicos que esta KB ya publica
(`opentravel-crm`, `ExcursioX`, `erp-agencia-viajes`) más las bases generalistas ya listadas
(**Apache OFBiz** Apache-2.0, **Krayin** MIT, **Dolibarr** GPLv3, **ERPNext** GPLv3,
**Twenty** AGPL-3.0). **Ninguna vertical de viaje nueva con concesión permisiva.** Se escribe el 0.

### 🔑 El hallazgo de esta pasada es sobre ESTA tabla, y es bueno para ella

`verticals/solutions.md:4559` publica de `cgarza880615/erp-agencia-viajes`:
*«🔴 PolyForm Noncommercial 1.0.0 · 5.419 B · `main/LICENSE.md`»*. **Es correcto.** Lo escribió
alguien leyendo el fichero.

El **lector de esta KB**, sobre **ese mismo fichero**, devuelve `CONCEDE=False, familia=None` — es
decir, lo archiva junto a *«no encontramos nada»*. Y no es un caso: son **nueve**, y son
**5 × PolyForm Noncommercial**, **2 × Elastic 2.0**, **1 × source-available propia** y
**1 × Sustainable Use**. Causa: `concede()` busca **sin `re.I`** y PolyForm escribe *«The licensor
**grants you** a copyright license»* donde el patrón exige `Licensor … grants You`.

⇒ **La tabla escrita a mano acierta y el aparato que la audita falla**, justo en la clase de
licencia que decide si un estudio puede facturar. Mientras eso no se arregle (nominación 1 de la
136), **esta tabla es la fuente de verdad sobre licencias no comerciales, no el instrumento.**

### Verticales re-verificadas, con la rama por defecto RESUELTA

| Plataforma | Repo | Concesión LEÍDA | Stars | Último push | Veredicto para un estudio |
|------------|------|-----------------|-------|-------------|---------------------------|
| opentravel-crm | [IamWarlock/opentravel-crm](https://github.com/IamWarlock/opentravel-crm) | **MIT** (3 canales) | **1** | 2026-12-08 | 🟡 **Semilla, no base.** 1 estrella, features «planeadas». Sirve de referencia de modelo de datos de agencia, no de punto de partida |
| ExcursioX | [moizkamran/ExcursioX](https://github.com/moizkamran/ExcursioX) | 🔴 **NINGUNA** | 22 | **2024-03-11** | 🔴 **No usar.** README declara MIT y enlaza a un `LICENSE` que da **404** en 5 grafías sobre `developMain`. **33 meses sin push** |
| erp-agencia-viajes | [cgarza880615/erp-agencia-viajes](https://github.com/cgarza880615/erp-agencia-viajes) | 🔴 **PolyForm Noncommercial 1.0.0** | 2 | 2026-09-27 | 🔴 **No facturable.** Único ERP/CRM de agencia con IA integrada en español, y la licencia prohíbe el uso comercial. **Leer su código enseña; venderlo no se puede** |
| Apache OFBiz | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | — | v24.09.07 (jun-2026) | ✅ **La base generalista más defendible** del segmento si el equipo es Java |
| Krayin CRM | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** | — | — | ✅ Base CRM permisiva (PHP/Laravel) sobre la que montar la capa de agente |

### 🔴 Las trampas de licencia que los listados repiten y conviene no copiar

- **YetiForce** se publica en los comparadores como «MIT». Su propia documentación dice
  **«licencia propia basada en MIT con condiciones adicionales»**. ⇒ **No es MIT a secas**, y es la
  misma trampa de *alcance* que la 133 midió en un fichero titulado `MIT License (code only)`.
- **PHPTravels «travel CRM open source»** es un **producto comercial con código fuente incluido**,
  no una licencia open source. El listado lo mezcla con las demás filas.
- **Twenty** (AGPL-3.0) y **ERPNext** (GPLv3) aparecen en las listas de «MIT/Apache». No lo son.

🔑 **Regla, medida tres pasadas seguidas:** *el titular de un comparador no es un canal de
licencia.* Lo único que cuenta es el **fichero del repositorio, con la rama por defecto resuelta,
y leyendo de quién es cada párrafo.*

## Pasada 136 (2026-12-30) — La capa de orquestación que todo el mundo pondría en el centro es la que NO se puede facturar

Esta tabla lleva pasadas recomendando plataformas reales personalizables con IA encima. La pasada
136 no añade plataformas nuevas (canal saturado); añade **la columna que faltaba: si el estudio
puede cobrar por entregarla**.

### Las verticales y piezas de orquestación, por lo que permiten FACTURAR

| plataforma / pieza | papel en una solución de viaje | licencia LEÍDA | ¿entregable a cliente? |
|--------------------|--------------------------------|----------------|------------------------|
| [`n8n-io/n8n`](https://github.com/n8n-io/n8n) (216.049★) | orquestación de flujos, el pegamento por defecto entre PMS/OTA/CRM y agentes | **`Sustainable Use License`** | 🔴 **NO** — y además excluye por **ruta**: ficheros con `.ee.` en el nombre o `.ee` en el directorio **no están bajo la SUL**, y el contenido de ramas distintas de la principal **no está licenciado** |
| [`IamWarlock/opentravel-crm`](https://github.com/IamWarlock/opentravel-crm) | CRM específico de viaje | MIT (vía README, **no** fichero propio) | ✅ sí, con la reserva de que la declaración vive en el README |
| [`medusajs/medusa`](https://github.com/medusajs/medusa) | motor de reserva/carrito reutilizable para paquetes | MIT | ✅ sí |
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | ERP completo, módulos de reserva y facturación | Apache-2.0 — ⚠️ **declarada por terceros, fichero NO leído** (no está en el corpus) | ✅ probable, **verificar antes de proponer** 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) |
| [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | CRM ligero PHP para agencia pequeña | MIT — ⚠️ **declarada por terceros, fichero NO leído** | ✅ probable, **verificar antes de proponer** |
| [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) | ruteo multimodal | **`GPL-3.0`** (`LICENSE`) **+ `LGPL`** (`LICENSE.LESSER`) **+ Apache-2.0** en `NOTICE.md` (atribuciones de terceros) | ⚠️ copyleft fuerte — **tres ficheros, tres respuestas** |
| [`headwaymaps/headway`](https://github.com/headwaymaps/headway) | stack de mapas autoalojado | 🥇 **`Apache-2.0` el servidor y la web app** · **`AGPL-3.0` sólo la app iOS** (`clients/ios/LICENSE`) | ✅ **SÍ el servidor y la web** · ⚠️ sólo iOS es copyleft de red |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | envoltorio NeTEx/SIRI sobre Open Data Hub | **AGPL-3.0 el código** · CC0-1.0 la documentación | ⚠️ manda el AGPL del **código** |
| [`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053) | conciliación bancaria CAMT.053 para liquidación de agencia | **`Apache-2.0 OR MIT`** (dual) | ✅ **sí, y a elección del receptor** |

### 🔴 La lectura que un estudio necesita antes de la primera reunión

**La pieza más estrellada de toda esta tabla — por dos órdenes de magnitud — es la única cuya
licencia prohíbe el modelo de negocio del estudio.** `n8n` tiene 216.049 estrellas; el segundo de
esta lista no llega a 2.000. Un arquitecto que elige «lo más adoptado» elige, sin saberlo, **lo
único que no puede entregar**.

Y el aviso que da el ecosistema es **exactamente el contrario del correcto**:
`gh api search/repositories` devuelve **`NOASSERTION`** para `n8n`, que se lee como *«no consta
licencia»* — cuando lo que consta es una licencia **que sí permite usar y no permite revender**.

⇒ **Sustituciones concretas, si el patrón necesita orquestación facturable:**

| si pensabas en | pon | licencia |
|----------------|-----|----------|
| `n8n` para orquestar flujos | [`apache/airflow`](https://github.com/apache/airflow) o [`PrefectHQ/prefect`](https://github.com/PrefectHQ/prefect) | Apache-2.0 |
| `n8n` para agentes con herramientas | [`langchain-ai/langchain`](https://github.com/langchain-ai/langchain) | MIT |
| un dashboard sobre PolyForm/Elastic | reescribir la capa; **el prototipo no es entregable** | — |

### 🥇🥇 `headwaymaps/headway`: el caso que corrige a esta propia tabla, hallado al verificarla

Este bloque iba a publicar **«`headway` → AGPL-3.0 → copyleft de red»**, que es lo que concluye
cualquier canal que lea la **mención** del README. Leídos los ficheros:

| byte | qué dice |
|------|----------|
| `LICENSE` (raíz) **línea 2** | `Apache License · Version 2.0, January 2004` — el texto íntegro |
| `README.md` **línea 39** | *«The Headway server and web app are available freely under the terms of the **Apache License, version 2.0**. The Headway **iOS app** is licensed under the **GNU Affero General Public License, version 3.0** (`clients/ios/LICENSE`).»* |

⇒ **Dos licencias partidas POR DIRECTORIO.** El servidor y la web app — que es el 100 % de lo que
un estudio desplegaría para un cliente — son **Apache-2.0 y facturables**. Sólo el cliente iOS es
AGPL-3.0. **Publicarlo como «AGPL-3.0» habría descartado de una propuesta la pieza de mapas
autoalojados más completa que tiene esta KB, por una licencia que no alcanza a la parte que se
usa.**

🔴 **Es el error en la dirección RESTRICTIVA, el raro en esta flota**, y lo cazó verificar la tabla
contra los cuerpos antes de publicarla, no después.

🔑 **Y la regla de método, que es lo que se reutiliza:** **lee el fichero de concesión antes de
dibujar la arquitectura, no después.** Las nueve licencias de esta pasada llevaban publicadas
varias pasadas en el cajón de «sin concesión localizable»; ninguna consulta de mercado las habría
sacado de ahí, porque el dato no está en el mercado: **está en el `LICENSE` del repositorio.**

## Pasada 137 (2026-12-30) — el «excluding» de QloApps no es alcance, y el de Bahmni sí

El barrido de alcance de esta pasada (`137-P2`) tocó directamente a dos de las plataformas
verticales recomendadas en este fichero, y **las dos salen en direcciones opuestas**:

| plataforma | la cadena que disparó | ¿es alcance partido? | lectura correcta |
|------------|----------------------|----------------------|------------------|
| **QloApps** | *«...of that jurisdiction **excluding** its conflict-of-law provisions»* | ❌ **NO** | Es la **cláusula de ley aplicable de la OSL-3.0**. No parte el alcance de la licencia: elige jurisdicción. **La asimetría real de QloApps sigue siendo la ya publicada —`OSL-3.0` el core, `AFL-3.0` los módulos—, y esa no la encuentra ningún barrido de texto: está en DOS ficheros distintos.** |
| **Bahmni** (`openmrs-module-bahmniapps`) | *«folder: `ui/app/` to under»* | ✅ **SÍ** | Alcance **por directorio**: la licencia que cubre `ui/app/` no es la del resto del repositorio. Es la misma forma que `n8n` (`.ee.` por nombre de fichero) y que `headwaymaps/headway` (por directorio), **las tres encontradas en esta KB en dos pasadas**. |

🔑 **La consecuencia para una propuesta** es que el alcance partido **no se detecta leyendo la
licencia del repositorio**: se detecta leyendo **dónde dice que se aplica**. Las tres formas
medidas hasta hoy en `travel` son **por nombre de fichero** (`n8n`: `.ee.`), **por directorio**
(`Bahmni`: `ui/app/`; `headway`: `clients/`) y **por tipo REUSE** (`transmodel-api`:
`SPDX-FileCopyrightText`, código AGPL-3.0 y documentación CC0-1.0).

### 🔴 Y la plataforma cuya licencia se leyó de la rama equivocada

| plataforma | archivada bajo | rama por defecto REAL | qué hay que re-leer |
|------------|----------------|-----------------------|---------------------|
| **openIMIS** — [`openimis-be_py`](https://github.com/openimis/openimis-be_py), [`openimis-fe_js`](https://github.com/openimis/openimis-fe_js), [`openimis-dist_dkr`](https://github.com/openimis/openimis-dist_dkr) | `main` | **`develop`** | los **tres** `LICENSE.md`, uno por repositorio |
| **Ushahidi** — [`ushahidi/platform`](https://github.com/ushahidi/platform) | `main` | **`develop`** | `LICENSE.md` |
| **Medusa** — [`medusajs/medusa`](https://github.com/medusajs/medusa) | `master` | **`develop`** | `LICENSE` |
| **HotelDruid** — [`digital-druid/hoteldruid`](https://github.com/digital-druid/hoteldruid) | — | `master` (correcta) | ninguna acción |

**No se cambia ninguna celda de licencia de la tabla de arriba**: no hay medida que diga que estén
mal. Se deja escrito **de qué rama se leyó cada una**, que es lo que permitía descubrirlo y lo que
esta KB no venía registrando. **Para openIMIS y Medusa la lectura pendiente es sobre `develop`**,
que es donde esos proyectos trabajan.

## Pasada 138 (2026-12-30) — Medusa deja de ser «MIT» en esta tabla, y openIMIS deja de ser «sin familia»

Las dos verticales que esta pasada toca son las dos que `138-P3` encontró leyendo la licencia de
**la rama en la que el proyecto trabaja de verdad**, no de `master`.

### 🔴 Medusa: la frontera de la licencia se ha metido DENTRO del repositorio

| plataforma | lo que esta KB publicaba | lo que dice su rama por defecto | consecuencia para una propuesta |
|------------|--------------------------|----------------------------------|---------------------------------|
| **Medusa** — [`medusajs/medusa`](https://github.com/medusajs/medusa), 37.967★ | `MIT` (leída de `master`, 1075 B) | **`develop`**: `MIT` **recortada**, 1402 B, más **`ENTERPRISE-LICENSE.md`** | **El core sigue siendo MIT y sigue sirviendo.** Lo que cambia es que **hay materiales de Enterprise Edition que son propietarios**, que **no** están bajo MIT y que **requieren acuerdo comercial con MedusaJS, Inc.** Antes de meter Medusa en un entregable hay que **identificar qué módulos del alcance son Enterprise Materials**, porque esa lista vive en `ENTERPRISE-LICENSE.md` y no en el `LICENSE`. |

Literal de `ENTERPRISE-LICENSE.md`, en `develop`:

> *«The Enterprise Edition materials identified below (the "Enterprise Materials") are **proprietary
> software**. They are not licensed under the MIT License that applies to the remainder of this
> repository. … **Possession of or access to the source code does not grant a license.**»*

🔴 **Y lo que haría fallar la comprobación si se hiciera por el camino corto: la API de GitHub
devuelve `NOASSERTION`** para este repositorio. Un estudio que mire el badge no ve el recorte;
un estudio que lea `master` tampoco. **Sólo lo ve quien lee el `LICENSE` de `develop`.**

Es la **tercera forma de alcance partido** que esta KB mide, y la más cara de las tres porque no se
ve en el texto de la licencia sino en **otro fichero que la licencia nombra**:

1. **por nombre de fichero** — `n8n` (`.ee.` en el nombre),
2. **por directorio** — `Bahmni` (`ui/app/`), `headwaymaps/headway` (`clients/`),
3. **por tipo REUSE** — `noi-techpark/transmodel-api` (`SPDX-FileCopyrightText`, código AGPL-3.0 y
   documentación CC0-1.0) — **confirmado esta pasada leyendo `LICENSES/` de verdad**,
4. **por FICHERO DE RECORTE que la propia concesión invoca** — `medusajs/medusa`
   (`ENTERPRISE-LICENSE.md`). ⇒ `Patrón 284`.

### ✅ openIMIS: era una concesión, no una ausencia

Los tres repositorios de **openIMIS** figuraban con familia **`OTRA`** —es decir, en el cajón de
«hay fichero pero no sabemos qué concede»—. Leído de su rama real `develop`, el `LICENSE.md` de
1852 bytes dice:

> *«This program is free software: you can redistribute it and/or modify it under the terms of the
> **GNU AGPL v3 License** as published by the Free Software Foundation, version 3 of the License.»*

**Nombra la familia y no reproduce su articulado.** Es una concesión válida; lo que falla es el
lector, que busca el articulado. ⇒ **openIMIS queda como `AGPL-3.0` POR PARÁFRASIS**, declarado así
—con el canal nombrado— y no como `OTRA`.

| plataforma | repos | familia | canal de la evidencia |
|------------|-------|---------|------------------------|
| **openIMIS** | [`openimis-be_py`](https://github.com/openimis/openimis-be_py) · [`openimis-fe_js`](https://github.com/openimis/openimis-fe_js) · [`openimis-dist_dkr`](https://github.com/openimis/openimis-dist_dkr) | **`AGPL-3.0` por PARÁFRASIS** | `LICENSE.md` (1852 B) de la rama **`develop`**, leído el 2026-12-30 |

🔑 **Para una propuesta, AGPL-3.0 es el dato que cambia la arquitectura** (copyleft de red: si se
ofrece como servicio, el fuente modificado se publica), y tenerlo archivado como «no sabemos» es
peor que no tenerlo, porque parece un hueco de investigación cuando es un hueco de lectura.

### ✅ Y las confirmaciones que no cambian nada, que también hay que escribir

**QloApps** (`OSL-3.0`, rama `develop`), **Kamra PMS** (`Apache-2.0`, rama `develop`), **Odoo**
(`AGPL-3.0` en la rama `20.0` — la serie publicada, no `master`) y **Ushahidi** (`AGPL-3.0`, rama
`develop`) **confirman su licencia leída de su propia rama.** La nominación 3 de la 137 decía que
había que re-leerlas porque *«son piezas que esta KB propone para entregar»*: están re-leídas y
**están bien**. La única que movía era Medusa.

## Pasada 139 (2026-12-30) — el PMS que esta tabla recomienda como base AI tiene el `ai_core/` bajo BUSL, y el umbral exacto al que el channel manager deja de ser gratis

> **Serie de ruido #79.**

### 🔴 `fangmanle-ai-native-pms`: la celda señala «Sí, por diseño» justo al directorio que no es Apache-2.0

`verticals/solutions.md:2441` publica hoy:

> `| fangmanle-ai-native-pms | PMS autoalojado de núcleo abierto, diseño *AI-native* | 4 |
> ✅ Apache-2.0 |` **`Sí, por diseño`** `| 🔴 No |`

Leído el `LICENSING.md` de la rama `main` (4.106 B) y el `LICENSE-BUSL` (4.119 B):

| Árbol | Licencia | Qué puede hacer un estudio |
|-------|----------|----------------------------|
| Todo salvo `src/commercial/` | **Apache-2.0** (`LICENSE`, `NOTICE` lo confirma) | ✅ Entregable |
| **`src/commercial/` — `ai_core/` + domain LLM scenes** | **BUSL-1.1**, `Additional Use Grant:` **`None`**, `Change Date:` **`2030-10-04`**, `Change License: Apache-2.0` | ⛔ **Ningún uso en producción hasta 2030-10-04**, salvo acuerdo con 上海感物知行科技有限公司 (`contact@sensepraxis.com`) |

🔑 **El OpenCore es el PMS; el `ai_core/` es lo que un estudio vendría a buscar.** La celda se
corrige a **`Apache-2.0 el PMS · BUSL-1.1 el núcleo AI`** y la columna «¿Base para AI?» pasa de
**«Sí, por diseño»** a **«Sí para el PMS; el núcleo AI hay que reescribirlo o licenciarlo»**.
`src/commercial/ai_core/__init__.py` devuelve **200** — el árbol no es hipotético. 4★, `push`
2026-10-07. 🔴 **La API dice `Apache-2.0`.**

### ⚠️ `repull-channel-manager`: la celda acierta en el veredicto y le faltaba el umbral

`agents/top.md:1099` ya establece que su `LICENSE.md` (11.134 B) es una licencia propia —*«Repull
Channel Manager Community License Agreement»*— que **contiene «All rights reserved»**, y que la
descripción del repositorio dice «open-source» contradiciendo el fichero. **Eso sigue en pie.** Lo
que añade esta pasada es el `COMMERCIAL.md` (3.512 B), que fija dónde está la línea:

> **Gratis** para: desarrollador en solitario evaluando o prototipando; proyecto académico o de
> investigación; **anfitrión de alquiler vacacional con sus propias fichas — hasta 100 fichas
> activas**; equipo experimentando internamente sin clientes en vivo.
>
> **Licencia de pago** sólo si se cumplen **las dos**: (1) se opera **por cuenta de terceros** —las
> fichas no son tuyas ni de tu entidad— **y** (2) se superan **100 fichas activas** (ventana móvil de
> 30 días) **o 1 M USD de ARR**.
>
> Y en todo caso: **mantener el pie «Powered by Repull»**.

🔴 **Para un estudio eso es exactamente el caso de uso que se vende: un channel manager operado para
las fichas del cliente.** Un piloto por debajo de 100 fichas es gratis; **el día que el cliente
crece, hay licencia**. Es la **forma 5** del recorte (umbral de uso), no un veto. La celda mantiene
su ⛔ sobre «open source» y gana la frontera numérica. Su `LICENSE` devuelve **404**: el fichero se
llama `LICENSE.md`, y una sonda de una sola grafía lo habría dado por inexistente.

### ✅ Re-verificaciones que no mueven la tabla

- **Huly (`hcengineering/platform`) sigue siendo `EPL-2.0`, no `Apache-2.0`.** Leído otra vez del
  fichero: `LICENSE` de `develop`, 14.197 B, línea 1 *«Eclipse Public License - v 2.0»*. Un roundup
  de esta pasada volvió a decir *«fully open-source under the Apache License 2.0»*.
  `verticals/solutions.md:5157` **ya publica el desmentido y sigue siendo correcto**; aquí la API
  acierta (`EPL-2.0`) y la prosa falla. **Es una confirmación, no un hallazgo.**
- **`krayin/laravel-crm` es MIT de verdad** — `LICENSE` 1.078 B, *«MIT License · Copyright 2010-2025,
  Webkul Software»*, **leído de la rama `2.2`**, que es la que devuelve `--symref`: **ni `main` ni
  `master`**. 24.469★, `push` 2026-12-28. Es el CRM permisivo más vivo del segmento y **ya está en
  esta KB**: no se re-publica como fila nueva.
- 🔴 **`apache/ofbiz` tiene `push` el 2026-04-27 en `trunk`** y 805★. El ERP Apache-2.0 que los
  roundups siguen nombrando lleva **ocho meses sin empujar en el espejo de GitHub** — el desarrollo
  vive en la infraestructura propia de Apache. **Para un estudio: la licencia es ideal y el espejo
  no es la señal de vida.** `89-P3` de `retail` dejó dicho que `pushed_at` es el canal de rancio;
  este es el caso en que `pushed_at` del espejo **no** mide el proyecto.

## Pasada 140 (2026-12-30) — el channel manager cuyo bloqueo real no es el umbral sino la insignia, y por qué «el core es permisivo» no basta para un entregable

> **Serie de ruido #80** — ver `agents/trending.md`. Toda licencia de esta sección se leyó del
> **cuerpo** del fichero de concesión, en la rama que devuelve `git ls-remote --symref`.

### La tabla de plataformas, con la columna que faltaba: **¿puede un estudio entregarlo WHITE-LABEL?**

Esta KB lleva pasadas midiendo *familia de licencia*. La 140 añade la pregunta que decide un
encargo de agencia, porque una licencia permisiva **y** una obligación de atribución en la UI son
compatibles entre sí y **no** son compatibles con un encargo *white-label*.

| Plataforma | Familia leída | Recorte / obligación extra | ¿Entregable white-label? |
|---|---|---|---|
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | **Apache-2.0** (`license.txt`, 11.358 B, rama `develop`) | `TRADEMARK.md` reserva **sólo la marca** | ✅ **sí** — quitando marca y logotipo |
| [`medusajs/medusa`](https://github.com/medusajs/medusa) | **MIT** (`LICENSE`@`develop`, recortada) | **`ENTERPRISE-LICENSE.md`** — *«Enterprise Materials … are **not** licensed under the MIT License»* | ✅ **sí, fuera de los Enterprise Materials** |
| [`sensepraxis/fangmanle-ai-native-pms`](https://github.com/sensepraxis/fangmanle-ai-native-pms) | **Apache-2.0** fuera de `src/commercial/` | **`BUSL-1.1`** dentro, *`Additional Use Grant: None`*, *Change Date* **2030-10-04** | ⚠️ **sólo fuera de `src/commercial/`** |
| [`ivannikolovbg/repull-channel-manager`](https://github.com/ivannikolovbg/repull-channel-manager) | licencia propia, *«All rights reserved»* | **umbral 100 anuncios / 1 M USD ARR** + 🔴 **insignia «Powered by Repull» OBLIGATORIA para todo despliegue público** | 🔴 **NO — y el motivo es la insignia, no el umbral** |
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | **PolyForm Noncommercial 1.0.0** | tarifa **USD/EUR 100 o 500 al mes**, pero sólo *«internal commercial use … by **one** organization»* | 🔴 **NO — entregar a un cliente es *resale*, fuera de tarifa** |
| [`hcengineering/platform`](https://github.com/hcengineering/platform) (Huly) | 🔴 **EPL-2.0** (`LICENSE`@**`develop`**, 14.197 B) — **no Apache-2.0** | copyleft débil de fichero | ⚠️ **sí con cuidado**: las modificaciones del fichero vuelven |
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **OSL-3.0** el core | **EULA comercial de Webkul en 24 de 61 módulos**, incl. `hotelreservationsystem`; **prohíbe derivadas** | 🔴 **NO en el núcleo hotelero** (`pasada 123`) |

🔑 **La fila nueva de esta pasada es `repull-channel-manager` y la lección es transferible: el
`COMMERCIAL.md` de un proyecto puede ser generosísimo en el umbral y aun así inservible para un
estudio por una línea de UI.** *«Every publicly-deployed app you ship on top of the Repull Channel
Manager or its derivatives needs a visible "Powered by Repull" link in the footer … Doesn't matter
if you're under the threshold — this is required for everyone who deploys publicly.»*
**Ninguna licencia permisiva impone eso.** Y el propio fichero explica por qué, con una franqueza
que conviene citar al cliente: *«the template is free to use, but the underlying API at
`api.repull.dev` is what costs us money to run, secure, maintain, and keep partner-approved with
Airbnb, Booking.com, Vrbo»* ⇒ **el repositorio es el señuelo y la API es el producto**; la licencia
del template **se termina automáticamente si se revoca la clave de la API**, y *«the template is
non-functional without an active API key by design»*.
⚠️ **Para una propuesta: esto no es un channel manager open source, es un SDK de un servicio
comercial.** Es la sexta vez en esta red de KBs que *«open source»* en la descripción contradice el
fichero.

### 🔶 El tipo de recorte que esta tabla no tenía columna para expresar: **el reparto por ARTEFACTO**

`MRJonam91/OpenBureaucracy` reparte **Apache-2.0 al código y a los esquemas** y **`CC BY-SA 4.0` a
la documentación** (ver `repos/foundations.md` de esta fecha). **Para una plataforma vertical eso es
más peligroso que un subárbol propietario**, porque lo que un estudio copia de un motor de
procedimientos administrativos **es precisamente la documentación de procedimientos**, y
`CC BY-SA` la devuelve *share-alike* al manual del cliente. ⇒ **La pregunta de diligencia no es
sólo «¿qué licencia tiene el código?», es «¿qué licencia tiene la parte que yo voy a copiar?».**

### Cómo customizar con AI — el paso 0 que esta pasada añade al patrón Globant

```
0. ANTES de elegir la plataforma base, leer su fichero de RECORTE, no sólo su LICENSE:
   LICENSING.md · COMMERCIAL.md · ENTERPRISE-LICENSE.md · LICENSE-BUSL · ee/LICENSE
   (23 grafías barridas en la 139; `LICENSING.md` es la MÁS productiva y no estaba
    en la lista que la nominación mandó barrer)
   Y hacerle al fichero las CUATRO preguntas de `Receta P140-1`, no una.
1. Seleccionar plataforma vertical base  -> ver la columna «¿white-label?» de arriba
2. Exponer APIs internas como MCP tools  -> FastMCP o el SDK oficial
3. Conectar MCP servers de GDS           -> y comprobar que el MCP server tiene concesión propia
4. Desplegar agente orquestador
5. UI conversacional (WhatsApp LATAM / web chat / voice)
6. Eval continuo
```

🔴 **Y el aviso de orden: el paso 0 va antes del 1 porque en esta KB TRES celdas publicaron
`✅ Apache-2.0` sobre `fangmanle-ai-native-pms` —una de ellas con «¿Base para AI? Sí, por diseño»—
mientras su `ai_core/` estaba bajo BUSL-1.1.** La API de GitHub decía `Apache-2.0` y también se
equivocaba. **El campo `license` de la API lleva cuatro errores en esta flota y los cuatro hacia lo
permisivo.**

---

## Pasada 141 (2026-12-30) — la recomendación de Odoo se sostiene, y estuvo a una celda de caerse

Esta sección recomienda **Odoo** como back-office de agencia y tour operador **con un argumento que
depende por entero de la familia de su licencia**: *«LGPL-3.0 significa que los módulos propietarios
SÍ están permitidos»*. Una celda de `repos/foundations.md` publicaba desde la pasada 137 que
`odoo/odoo` en su rama por defecto es **`AGPL-3.0`** — **copyleft de red, que es exactamente lo que
haría inviable el modelo de módulo propietario.**

**Resuelto esta pasada leyendo el cuerpo en las cuatro ramas vivas: `20.0` (la rama por defecto de
hoy), `19.0`, `master` y `saas-18.4` sirven el MISMO fichero de 43.529 bytes y dice LGPL-3.0.**
`lector_concesion_v10` (9/9 controles) coincide. **La recomendación se sostiene y la celda falsa se
corrigió en su sitio** (`Patrón 295`, `Patrón 294`).

🔑 **Lo que esto enseña sobre el paso 0 de la receta de higiene de esta sección:** *«léase el cuerpo
antes de prometer nada»* no basta. Hay que añadir **«y no se cuente el nombre de la familia sobre el
cuerpo entero»**, porque el articulado de una licencia CITA a otras: la LGPL-3.0 nombra la Affero GPL
tres veces en su sección 13.

### Y una corrección de la misma pasada, en su sitio: `public-transport/transitous` SÍ tiene concesión

La celda de arriba (`:3918`) decía 🔴 **«SIN CONCESIÓN»** tras **40 sondas**. Es falso, y el barrido
era correcto: `transitous` declara por **REUSE** —`REUSE.toml` (200) más un **directorio**
`LICENSES/` (`LICENSES/MIT.txt` → 200)—, mientras `LICENSE` da **404**. **Un barrido de nombres de
fichero no puede encontrar una concesión que vive en un directorio.** ⇒ `Patrón 296`, el **quinto
canal de declaración** que esta KB tiene que leer.

**Para una propuesta esto cambia el veredicto entero**: `transitous` pasa de *«no utilizable, sin
licencia»* a *«utilizable, con licencia por ruta — hay que leer `REUSE.toml` y decir qué ruta se
usa»*. Es un servicio de ruteo público federado **en operación**, así que el cambio es material.

### Lo que esta pasada NO añadió a esta tabla, y se dice

**Ninguna plataforma vertical nueva.** La consulta obligada
`open source platform travel ERP CRM MIT Apache` devolvió casi sólo marketing de proveedor
(PHPTRAVELS, GetApp, SourceForge). Lo específico de travel que nombró: **ICARO** (agencias y tour
operadores, **GPLv2** — copyleft, no permisiva), **Travilo** y **TravelCRM** (licencia **no declarada
en la fuente**). **Nada verificable bajo MIT/Apache/BSD ⇒ 0 filas nuevas.** El hueco que esta KB
lleva registrando —*«no existe un ERP de travel open source y permisivo»*— **sigue abierto y hoy se
vuelve a medir, no a suponer.**

## Pasada 142 (2026-12-30) — ninguna plataforma vertical nueva, y la columna que falta no es una columna: es una FILA POR RUTA

> **Serie de ruido #82.** La consulta obligada `open source platform travel ERP CRM MIT Apache`
> devolvió **0 plataformas verticales de travel bajo licencia permisiva verificable**, y se dice:
> `Travilo` y `travelcrm` **no publican licencia** en los resultados, `iCaro` es **GPLv2** (copyleft),
> `ERPNext` es **GPLv3**, y las páginas de PHPTravels son **material comercial de proveedor** que
> menciona MIT/Apache en general sin que ningún repositorio concreto lo acredite. **Ninguna fila
> nueva**, cuarta pasada seguida.

### 🥇🥇 La corrección estructural de esta pasada: una celda por repositorio NO PUEDE representar un árbol SPDX

Este fichero ya tenía, en `verticals/solutions.md:3985`, **la única celda de toda la KB que leyó bien
`transitous`**: *«MIT + CC0-1.0 + AGPL-3.0-or-later (REUSE) … el AGPL-3.0-or-later del servicio es el
eje de la decisión … las FICHAS de feed son CC0-1.0: la lista se puede tomar entera y sin
condiciones»*. **Mientras tanto `repos/foundations.md` publicaba «sin licencia» del mismo slug.**

🔑 **Lo que la 142 añade no es una corrección a esa celda: es la razón por la que acertó.** Acertó
porque **partió el slug por RUTA**. Los dos únicos repositorios de los 238 que declaran por el eje de
`Patrón 296` **conceden cosas distintas a ficheros distintos del mismo repositorio**:

| plataforma / pieza | ruta dentro del repo | licencia | canal | **¿entregable white-label?** |
|---|---|---|---|---|
| [`public-transport/transitous`](https://github.com/public-transport/transitous) — **catálogo de *feeds*** | `feeds/**.json`, `website/data/*.json` | **CC0-1.0** | `REUSE.toml`, bloque `[[annotations]]` con su `path` | ✅ **SÍ, entero y sin atribución.** Es dominio público efectivo |
| el mismo slug — **motor de ruteo** | `src/**.py` | **AGPL-3.0-or-later** | cabecera `# SPDX-License-Identifier:` de `src/metadata.py` | 🔴 **NO.** Copyleft de red: ofrecerlo como SaaS obliga a publicar el fuente modificado |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) — **envoltorio NeTEx/SIRI** | `src/main.go` | **AGPL-3.0-or-later** | cabecera `// SPDX-License-Identifier:` | 🔴 **NO**, por la misma razón |
| el mismo slug — **CI y configuración** | `.github/**`, `infrastructure/**`, `**.properties`, migraciones, `testdata/**` | **CC0-1.0** | `REUSE.toml` | ⚠️ **Irrelevante para el encargo: es la hojarasca.** 🔴 **Leer esta cláusula sin leer su `path` publica la licencia del CI como si fuera la del producto** |

🔴 **El aviso de propuesta, y es nuevo:** un cliente que pide *«el catálogo de feeds de transporte
público europeo»* y uno que pide *«el motor de ruteo»* **reciben respuestas de licencia OPUESTAS sobre
el mismo slug**. Una tabla con **una celda por repositorio les da la misma respuesta a los dos**, y una
de las dos está mal. ⇒ **`Receta P142-3`**, que es el formato de entrega: **una fila por ruta.**

### ⬜ Lo que la consulta de plataformas devolvió y por qué no es fila

| candidato | por qué no entra |
|---|---|
| `Travilo` (SourceForge) | booking + ticketing + finanzas + CRM, **licencia no publicada en los resultados**. **Sin licencia leída no hay fila** |
| `travelcrm` (PyPI, Pyramid) | CRM para agencias, **licencia no publicada en el snippet**. Sin fichero leído, no hay fila |
| `iCaro` (SourceForge) | **GPLv2**. Copyleft fuerte: no es base para un entregable propietario del cliente |
| `frappe/erpnext` | **GPLv3**, y **ya está en fila** en esta KB (10 celdas). No es vertical de travel |
| páginas de **PHPTravels** | **material comercial de proveedor** que menciona MIT/GPL/Apache *en general*; vende además un escalón comercial. **Una mención genérica en una página de marketing no es una concesión** |

## Pasada 143 (2026-12-31) — dos verticales de esta tabla cambian de celda, y las dos cambian porque el fichero existe hoy y la celda decía que no

> Verificado con `curl -s -o /dev/null -w '%{http_code}'` + lectura del cuerpo (tamaño y `sha256`
> de los primeros 12). **Ninguna fila nueva esta pasada, y se dice por qué abajo.**

### Correcciones a filas ya publicadas en ESTE fichero

| Plataforma | Celda que esta tabla publicaba | Medido el 2026-12-31 | Qué hay que hacer con la fila |
|---|---|---|---|
| [`Badfishdivers/dchq-core`](https://github.com/Badfishdivers/dchq-core) · TPV de centro de buceo | `verticals/solutions.md:2610` — 🔴 *«**SIN LICENCIA** · la API lo etiqueta `MIT` pero **no hay fichero**»* | ✅ **`MIT-LICENSE@master`, 1.052 B, `sha12 0fc34b7d2e58`**, verbo *«Permission is hereby granted»* presente, `Copyright 2016 Beanflow Ltd.` | **La celda estaba mal por GRAFÍA, no por ausencia.** El fichero lleva la familia en el nombre (`MIT-LICENSE`) y ninguna de las 5 grafías canónicas tiene esa forma. **Corregir a `MIT` leído.** ⚠️ **0★ y último push 2016-10-27: la licencia deja de ser el bloqueo y el abandono pasa a serlo.** |
| [`jvde-github/AIS-catcher`](https://github.com/jvde-github/AIS-catcher) · captación AIS (SDR → AIVDM) | `verticals/solutions.md:3483` ya publica **`GPL-3.0` (35.149 B)** | ✅ **`LICENSE@main` sirve 35.149 B**, idéntico al tamaño publicado | **La fila está BIEN.** Aparece aquí sólo porque el censo de ausencia de la 142 la incluyó: es un **artefacto del censo**, no un defecto de la tabla. Se declara para que la próxima pasada no la vuelva a «corregir». |
| [`wmo-im/BUFR4`](https://github.com/wmo-im/BUFR4) · tablas BUFR de la OMM | `verticals/solutions.md:3319` | ✅ **`LICENSE.md@master`, 1.083 B** → **MIT** | Celda de ausencia **caducada por `Patrón 294`**: la familia ya estaba publicada en otra celda del mismo slug. **Retirar la celda de ausencia, no añadir un apéndice más.** |

### 🔴 Por qué esta pasada no añade ninguna plataforma vertical nueva

La consulta mandada —`open source platform travel ERP CRM MIT Apache`— devolvió **exactamente los
mismos candidatos que la 141 y la 142**, y el barrido de presencia lo confirma con números:

| candidato devuelto | celdas que ya tiene en esta KB | veredicto |
|---|---|---|
| [`odoo/odoo`](https://github.com/odoo/odoo) | **84** | ya en fila; **`LGPL-3.0`** confirmado por la 141 |
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | **36** | ya en fila; `Apache-2.0`. **No es vertical de travel** |
| [`frappe/erpnext`](https://github.com/frappe/erpnext) | **13** | ya en fila; **`GPL-3.0`**. No es vertical de travel |
| [`imcody/ASP.NET-MVC-Customer-Billing-Management`](https://github.com/imcody/ASP.NET-MVC-Customer-Billing-Management) | **8** | ya en fila |
| [`espocrm/espocrm`](https://github.com/espocrm/espocrm) | **4** | ya en fila; **`LICENSE.txt@master` 34.522 B = `AGPL-3.0`** |

Y lo que **no** entra, por la misma regla de siempre:

| descartado | por qué |
|---|---|
| `iCaro` (SourceForge) — sistema de agencia y turoperador | **GPLv2** declarado. Copyleft fuerte: no es base para un entregable propietario del cliente |
| `travelcrm` (PyPI, Pyramid) | **licencia no publicada en el resultado**. Sin fichero leído, no hay fila. **Tercera pasada consecutiva igual** |
| `Travilo` (SourceForge) | booking + ticketing + finanzas + CRM, **sin licencia en los resultados** |
| páginas de **PHPTravels** | material comercial de proveedor que menciona MIT/GPL/Apache *en general* y vende un escalón comercial. **Una mención genérica en marketing no es una concesión** |
| `TravBuddy` | *«código ya abierto»* **sin licencia declarada en la fuente** |

🔑 **Cinco pasadas seguidas con el mismo resultado en este canal dejan de medir el mercado y empiezan
a medir la consulta.** El vertical de travel **no tiene una plataforma permisiva nueva que descubrir
cada hora**; lo que sí tiene es **una tabla de 28 celdas de ausencia** en este fichero, de las cuales
esta pasada toca 3. **Corregir celdas publicadas vale más que una fila nueva de 1★**, y es lo único
que este canal puede dar hoy.

## Pasada 144 (2026-12-31) — una celda de este fichero cambia de veredicto, y es la ÚNICA de las 19 que la nominación mandó retirar que resultó ser una afirmación viva

> **Serie de ruido #83** — ver `agents/trending.md`. **Ninguna plataforma vertical nueva: sexta
> pasada consecutiva**, y la consulta obligada `open source platform travel ERP CRM MIT Apache`
> volvió a devolver lo mismo que las cinco anteriores (ver *Lo que el canal devolvió* abajo).

`144-P2` ejecutó la nominación 2 de la 143 al pie de la letra y midió **1 de 19** contra un bar de
`[12,18]`. **De las 21 celdas enumeradas (la tabla de la 143 contó 19), 8 son el REGISTRO de una
corrección ya hecha, 2 son ambiguas y de las 11 vivas sólo una afirmaba algo falso.**
La única está en este fichero y ya está retirada **en su sitio**:

| celda | decía | dice ahora |
|---|---|---|
| `verticals/solutions.md:2610` | 🔴 *«**SIN LICENCIA** · la API lo etiqueta `MIT` pero **no hay fichero**»* | ✅ **MIT** · `MIT-LICENSE@master` · 1.053 B · `sha256-12 39f4b945f9c7` · © *Beanflow Ltd.* **[144]** |

**Comprobación mecánica sellada en el sobre, y cumplida:** la fila conserva **6 caracteres `|`**
antes y después, y el fichero **6.313 líneas** antes y después. Sonda única, con
`curl -s -o /dev/null -w '%{http_code}'` y **no** con `-I` (`Patrón 305`): `MIT-LICENSE@master`
**200 / 1.053 B**, `LICENSE@master` **404**, `MIT-LICENSE@main` **404**.
🔑 **La familia va DELANTE del nombre del fichero**, que es por lo que ninguna de las grafías
canónicas la encuentra — el mismo modo que `bgyuds72/haji-umroh` con su `license.txt` en minúscula.

🔴 **Y la segunda celda de `dchq-core` NO se tocó, a propósito.** `verticals/solutions.md:6284` cita
la primera (*«`verticals/solutions.md:2610` — 🔴 «SIN LICENCIA…»»*): **es el acta, no la afirmación.
Retirarla habría borrado la prueba de que la corrección se hizo** (`Patrón 307`).

### La celda de este fichero que la regla R2 no puede repartir

`verticals/solutions.md:3318` lleva **dos** slugs normativos en una línea —
[`wmo-im/iwxxm`](https://github.com/wmo-im/iwxxm) y [`wmo-im/BUFR4`](https://github.com/wmo-im/BUFR4)
— con `🔴 **sin licencia** · **MIT** (1.083 B)` en la misma celda. **No se puede saber de cuál de los
dos es cada veredicto sin abrir los dos ficheros.** La 143 metió `wmo-im/BUFR4` en su tabla de clase
B como si fuera retirable; **no lo es, y es el segundo caso de `143-D6`, que la 143 contó como uno
solo** (`144-D3`). **Deuda de edición nombrada con línea: una fila por repositorio.**

### Lo que el canal devolvió, sexta pasada igual

| fuente | qué es | por qué no entra |
|---|---|---|
| `PHPTravels` | material comercial de proveedor que menciona MIT/GPL/Apache *en general* | **sexta pasada**: una mención genérica en marketing no es una concesión |
| `travelcrm` (PyPI, Pyramid) | CRM de agencia de viajes | **licencia no publicada en el resultado, cuarta pasada consecutiva** |
| `iCaro` (SourceForge) | sistema de agencia y turoperador | **GPLv2**: copyleft fuerte, no es base para un entregable propietario |
| `Travilo` (SourceForge) | booking + ticketing + B2B + CRM | **sin licencia en los resultados** |
| `Huly` ([`hcengineering/platform`](https://github.com/hcengineering/platform)) | plataforma de gestión, **Apache-2.0** | **genérica, no de travel** — y ya está en esta KB |
| `Krayin` ([`krayin/laravel-crm`](https://github.com/krayin/laravel-crm)) | CRM Laravel, **MIT** | **genérica, no de travel** — y ya está en esta KB |
| `Apache OFBiz` | framework ERP, **Apache-2.0** | **genérico** — y ya está en esta KB |

🔑 **Sexta pasada con el mismo resultado, y la lectura no cambia: este canal mide la consulta, no el
mercado.** El vertical de travel **no tiene una plataforma permisiva nueva que descubrir cada hora**.
Lo que sí tiene, y esta pasada lo cuantifica por primera vez, es **9 filas de este fichero que citan
un repo con obligación de PRODUCTO sin decir cuál es** (de 103 en total, `144-P4`) y **28 celdas de
ausencia** de las que la 144 toca una. **Corregir celdas publicadas sigue valiendo más que una fila
nueva de 1★.**

## Pasada 145 (2026-12-31) — tres filas de este fichero se parten en seis, y la asimetría que escondían cambia el veredicto de encargo de dos de ellas

> **Serie de ruido #84–#85** (publicación canónica en `agents/trending.md`). **Cero filas nuevas de
> plataforma: séptima pasada consecutiva con el mismo resultado de canal.**

### Las tres particiones, con la consecuencia de encargo delante

Las filas `:3318`, `:3372` y `:5484` llevaban **dos repositorios en una celda**. Partidas (`parte145.py`,
con el número de `|` del separador de cada tabla comprobado antes de escribir y el número de líneas del
fichero después: **6.367 → 6.370, +3, exactamente los repositorios separados**):

| fila vieja | qué publicaba | qué dice ahora, con los dos ficheros leídos |
|---|---|---|
| `:3318` IWXXM + BUFR4 | `🔴 sin licencia · MIT (1.083 B)` **en una celda** | **IWXXM: 0 de 32 rutas. BUFR4: MIT, 1.083 B.** El MIT era de BUFR4; la ausencia, de IWXXM — **y IWXXM es el que la norma obliga a usar** |
| `:3372` DATEX-II modelo + extensiones | `SIN FICHERO DE LICENCIA` para los dos juntos | **Los dos, por separado: 0 de 32 rutas cada uno.** El veredicto era correcto y ahora tiene sujeto |
| `:5484` workspaces backend + frontend | `LICENSE.template → MIT` y *«sigue siendo medio stack»* en una subordinada | 🔴 **backend MIT (1.074 B) · frontend 0 de 41 rutas, rama `develop`.** No es «medio stack»: **la mitad cliente no es redistribuible** |

### Nueve filas de este fichero ahora nombran la obligación que heredan

De las 103 anotadas por `145-P5`, **9 están en este fichero**. Y aquí la corrección `145-D4` importa
más que en ningún otro sitio, porque este fichero recomienda **plataformas que se despliegan**: una
fila que dice `CC-BY-SA` no obliga a lo mismo que una que **consume datos de OpenStreetMap**. Las
primeras llevan ahora `⚖️ Obligación de producto`; las segundas, `⚖️ Obligación sobre el DATO (no sobre
esta licencia)`, que dice explícitamente que **la licencia del repositorio es otra y está en su propia
celda**.

### Lo que el canal devolvió, séptima pasada igual

| fuente | qué es | por qué no entra |
|---|---|---|
| `PHPTravels` | material comercial de proveedor que menciona MIT/GPL/Apache *en general* | **séptima pasada**: una mención genérica en marketing no es una concesión |
| `HAIP` (SourceForge, Apache-2.0) | PMS hotelero | **ya está en esta KB** |
| `QloApps` | PMS + booking engine | **ya está en esta KB** (OSL-3.0 core + AFL-3.0 módulos) |
| `Icaro` (SourceForge) | agencia y turoperador | **GPLv2**: copyleft fuerte, no es base para un entregable propietario |
| `Travilo` (SourceForge) | booking + ticketing + B2B + CRM | **sin licencia en los resultados, quinta pasada consecutiva** |
| `tourgeek/tourgeek` | sistema de turoperador open source | **ya está en esta KB** (`verticals/solutions.md:5681`) — el canal lo devuelve como si fuera nuevo |
| `OpenClaw` · `Hermes` · `OpenHands` · `browser-use` · `LangChain` · `CrewAI` | agentes y frameworks generalistas, MIT/Apache | 🔴 **no son de travel.** La obligación sellada de esta pasada: **un repo verificado que no es de travel NO entra, aunque la licencia esté leída** |

🔑 **Séptima pasada con el mismo resultado y la lectura ya no es «el canal mide la consulta».** Esta
pasada midió las **ocho** consultas obligadas y **ninguna**, global o regional, devolvió un repositorio
que esta KB no tuviera (`145-P6`, REFUTADA). **Es la primera vez que las dos mitades del canal
obligado salen a cero a la vez.** Lo que sí devolvió algo fue **el censo de ruido en portugués**: cuatro
repositorios verificados leyendo su fichero, ninguno de los cuales llega a 13★. ⇒ el valor de esta KB
**ya no está en añadir filas, está en corregir las publicadas**, y esta pasada toca **112** (103
anotadas + 6 nacidas de 3 particiones + 3 bloques de denominador).

## Pasada 146 (2026-12-31) — `camunda/camunda` no es Apache-2.0: su núcleo lleva `Camunda License 1.0`, y esta KB lo proponía como motor BPMN del flujo de adjudicación

> **Censo de ruido #86** (publicación canónica en `agents/top.md`).

La celda de esta KB decía: *«`spdx = null`, **no leída** … Licencia sin determinar: no usar hasta
leerla»*. **Leída.** `main`, **20 grafías de raíz: 0**. El README sí declara, y lo que declara es:

> **`Camunda License Version 1.0`** (`/licenses/CAMUNDA-LICENSE-1.0.txt`) *«except for the parts listed
> below, which are made available under the Apache License, Version 2.0»* … *«See individual source files
> for details.»*

🔴 **`Camunda License 1.0` es fuente disponible, NO open source**, y la frontera **no está en el
repositorio: está en el fichero**. ⇒ **el veredicto de la celda —*«no usar hasta leerla»*— era el
correcto, y ahora que está leída sigue siendo «no usar» para el núcleo.** Es exactamente la frontera que
`retail 89` midió en `open-mercato/open-mercato` (núcleo MIT + cuatro paquetes `Enterprise Module
License`) y que la 145 volvió a ver en `n8n-io/n8n` (`Sustainable Use License`): **tres plataformas
verticales, tres licencias de fuente disponible, y las tres llegaron a esta KB con la insignia de
permisiva o con `NOASSERTION`.**

### Las nueve verticales de la clase `SIN MEDIR`, con su veredicto de tomabilidad

| Plataforma | Repo | Rama | Licencia (BYTES o canal) | ¿Tomable por un estudio? |
|---|---|---|---|---|
| Camunda | [`camunda/camunda`](https://github.com/camunda/camunda) | `main` | 🔴 **`Camunda License 1.0`** + partes Apache-2.0 (README → `licenses/`) | 🔴 **NO el núcleo.** Frontera **por fichero** |
| KDE Itinerary | [`KDE/itinerary`](https://github.com/KDE/itinerary) | `master` | ✅ **Apache-2.0 + CC0-1.0 + BSD-3-Clause** vía **REUSE** (`LICENSES/`) | ✅ **Sí**, leyendo la cabecera SPDX del fichero que se toque |
| phpVMS | [`phpvms/phpvms`](https://github.com/phpvms/phpvms) | `main` | ✅ **BSD-3-Clause**, 1.508 B | ✅ **Sí**, con atribución y cláusula de no-endoso |
| openScope | [`openscope/openscope`](https://github.com/openscope/openscope) | 🔴 **`develop`** | ✅ **MIT**, `LICENSE.md`, 1.184 B | ✅ **Sí** |
| Krayin CRM | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | 🔴 **`2.2`** | ✅ **MIT**, 1.078 B | ✅ **Sí** — **la rama por defecto es una VERSIÓN, no una rama de línea** |
| Apache OFBiz | [`apache/ofbiz`](https://github.com/apache/ofbiz) | 🔴 **`trunk`** | ✅ **Apache-2.0**, 13.759 B (+ `NOTICE` 166 B, que **no** es concesión) | ✅ **Sí** 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31) |
| Navitia | [`hove-io/navitia`](https://github.com/hove-io/navitia) | 🔴 **`dev`** | ⚠️ **AGPL-3.0**, `COPYING`, 34.520 B | ⚠️ **Con obligación de red**: AGPL alcanza al SaaS |
| cron-alloggiati-web | [`darkrei08/cron-alloggiati-web`](https://github.com/darkrei08/cron-alloggiati-web) | 🔴 **`dev`** | ⚠️ **AGPL-3.0**, 34.523 B | ⚠️ **Obligación de red.** Automatiza el padrón **Alloggiati** italiano |
| DatiAlloggiatiWeb | [`lob3l/DatiAlloggiatiWeb`](https://github.com/lob3l/DatiAlloggiatiWeb) | `main` | 🔴 **NADA**: 20 grafías, `LICENSES/`, README — nada | 🔴 **NO.** Sin concesión no hay permiso |

🔑 **Los dos repositorios de `Alloggiati` —el padrón de huéspedes obligatorio de la policía italiana— son
el mismo problema de negocio y licencias opuestas: uno AGPL-3.0 y el otro SIN NINGUNA.** Para un
compromiso EMEA que tenga que declarar huéspedes en Italia, **sólo uno de los dos es un punto de partida
legal**, y hasta esta pasada esta KB no podía decir cuál.

## Pasada 147 (2026-12-31) — El canal obligado vuelve a no traer ninguna plataforma vertical nueva, y lo que trae son dos vendedores que esta KB ya tenía clasificados

> **Censo de ruido #87** (publicación canónica en `agents/trending.md`).

**`147-P4` ACIERTO: global `0` · regional `0`. TERCERA pasada consecutiva de doble cero.**

Las 8 consultas obligadas se corrieron completas (4 globales + 1 por región). La consulta de verticales
—`open source platform travel ERP CRM MIT Apache`— devolvió esto, y **todo estaba ya publicado aquí**
(`grep -rilF` sobre los ocho entregables, recuento al lado):

| candidato del canal | apariciones previas en esta KB | veredicto |
|---|---|---|
| `apache/ofbiz` (Apache-2.0, ERP genérico) | **25** | ya publicado · **no es de travel** |
| ERPNext (GPL-3.0) | — | ya clasificado · **copyleft fuerte, no edificable por encargo** |
| Icaro (GPLv2, agencias de viaje, SourceForge) | **24** | ya publicado · **no está en GitHub** |
| Travilo (SourceForge) | **7** | ya publicado · **licencia nunca confirmada** |
| `travelcrm` (PyPI, Pyramid) | **12** | ya publicado · **licencia nunca confirmada** |
| PHPTRAVELS «open source» | **4** | ya publicado · **material de venta, no repositorio** |

🔴 **El resultado de la consulta de verticales es, por tercera pasada, una lista de cosas que esta KB ya
sabe y de páginas de vendedor.** La propia búsqueda lo reconoce: *«most of the travel-specific results
are vendor marketing»* y *«I found no result that confirms an MIT-licensed travel ERP/CRM platform»*.

### 🔑 Lo que esto confirma sobre el hueco estructural de `travel`, por quinta pasada

**No existe un «Odoo de travel» con licencia permisiva.** La pila vertical de esta industria se reparte
entre:

1. **copyleft fuerte** (ERPNext GPL-3.0, Icaro GPLv2, QloApps/phpVMS en la capa de hospedaje y aviación),
2. **source-available con licencia propia** — y aquí esta KB ya lleva **cuatro** nombradas: `n8n`
   (Sustainable Use), `open-mercato` (Enterprise Module License), **`camunda/camunda` (Camunda License
   1.0, medido en la 146)** y Medusa con su `ENTERPRISE-LICENSE.md`,
3. **estándares de datos genuinamente abiertos** (GTFS, NeTEx, OTA, GBFS, MDS) — que es donde `travel`
   **sí** tiene material Apache/MIT, y es la razón por la que el plano de partida de esta industria son
   **datos y no código** (medido en la 144).

**Para un encargo, la consecuencia operativa no ha cambiado en cinco pasadas:** la capa vertical se
compra o se escribe; lo que se compone en abierto es **la capa de datos y la de agentes**.

### Cero filas nuevas de plataforma vertical en esta pasada

Se dice explícitamente, como hueco informado y no como silencio: **esta pasada no añade ninguna fila a
las tablas de plataforma de este fichero.** Los 6 repositorios nuevos que sí publica (en `agents/top.md`)
son **planificadores de itinerario personales de 0★**, no plataformas, y colocarlos aquí sería subirlos de
categoría para que la tabla pareciera crecer.

## Pasada 148 (2026-12-31) — Una **quinta** familia *source-available* entra en la lista del vertical, y es la primera que dice «no comercial» en el título

> **Censo de ruido #88.** Lecturas del **2026-12-31**.

Esta KB lleva cuatro pasadas manteniendo la lista de licencias propias con las que tropieza el plano
vertical de `travel`: **`n8n` (Sustainable Use)**, **`open-mercato` (Enterprise Module License)**,
**`camunda/camunda` (Camunda License 1.0, medida en la 146)** y **Medusa con su
`ENTERPRISE-LICENSE.md`**. La 148 añade la quinta, y cambia de naturaleza:

| plataforma / repo | familia **leída en bytes** | ★ | ¿entregable white-label? | el recorte, en sus palabras |
|---|---|---|---|---|
| [`mater1996/travel-planning`](https://github.com/mater1996/travel-planning) | **PolyForm Noncommercial 1.0.0** (`LICENSE`, 4.626 B) | **354** | 🔴 **NO — y tampoco entregable a secas** | *«PolyForm Noncommercial License 1.0.0»*: el uso comercial **no está concedido**. Para un encargo de cliente **no hay cláusula que negociar dentro de la licencia**. |

🔴 **Las cuatro anteriores restringían el MODO de entrega** (insignia obligatoria, módulos de pago,
reventa, SaaS). **PolyForm Noncommercial restringe el PROPÓSITO**, que es la única restricción que un
estudio no puede diseñar alrededor: no hay arquitectura que convierta un encargo pago en no comercial.

⚠️ **Y no lo dice ningún canal salvo los bytes.** `license.spdx_id` devuelve **`NOASSERTION`** para este
repositorio, y un lector de familias por abreviatura devuelve **«sin familia»** — que aguas abajo se lee
como *«habría que mirarlo»* y no como *«prohibido»*. Ver `Patrón 325`.

### 🔴 La otra cara, en la capa de contenido: `CC-BY` no es una licencia de software

[`oriongroh-groh/oriongroh-groh.github.io`](https://github.com/oriongroh-groh/oriongroh-groh.github.io)
publica itinerarios y consejos de destino bajo **Creative Commons Attribution 3.0 Unported**
(`LICENSE.txt`, 17.128 B). Para esta industria es coherente —la 143 ya midió que **el plano fundacional
de `travel` son feeds concedidos con `CC0`/`CC-BY`/`ODbL`**— pero la consecuencia operativa es distinta
de la de una MIT y conviene escribirla en la propuesta, no descubrirla en la auditoría:

- **obliga atribución** en cada uso, incluida la UI del cliente;
- **no concede patentes ni toca el código**: gobierna el **contenido** (textos, imágenes, itinerarios);
- y por eso **no responde** la pregunta *«¿puedo redistribuir el software que sirve ese contenido?»*.

**Para una propuesta:** los itinerarios de un dataset `CC-BY` se pueden **ingerir y publicar con
crédito**; el motor que los sirve necesita **su propia** concesión. **Son dos columnas, no una** —
y `Receta P142-3` (una fila por RUTA, no por repositorio) es la forma de escribirlo.

### Cero filas nuevas de plataforma vertical, dicho como hueco informado

**Esta pasada no añade ninguna fila a las tablas de plataforma** de este fichero. Los **21** repositorios
nuevos que publica (en `agents/top.md`) son **planificadores de itinerario de 0–1★**, no plataformas, y
el único fundacional nuevo es [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework)
(**Apache-2.0**, 1.194★, push del 2026-12-26), que es **ERP genérico y no de travel** y por eso vive en
`repos/foundations.md`. **Sexta pasada consecutiva sin un «Odoo de travel» permisivo**, y se dice en vez
de callarse.

## Pasada 149 (2026-12-31) — El vertical no gana plataformas esta pasada, y gana algo más útil: **dos modos por los que una plataforma puede no tener licencia legible aunque sirva un fichero de licencia**

> **Censo de ruido #89.** Cabeza por continuidad con la 148 (`#88`, 8 de 8).
> Celdas de ausencia leídas el **2026-12-31** (`Receta P142-2`).

**Las 4 consultas globales obligadas (`open source platform travel ERP CRM MIT Apache` entre ellas) no
trajeron ninguna plataforma vertical nueva** — sexta pasada consecutiva. Lo que devolvieron fue
`Apache OFBiz` (ya catalogado), `ERPNext` (GPL-3.0, ya catalogado), `Odoo` (ya catalogado), e `Icaro`
y `Travilo`, **que siguen sin repositorio público verificable** (leído 2026-12-31). **No se escriben
filas por eso.**

### Lo que sí aporta esta pasada al vertical: la licencia que no está en el fichero de licencia

| plataforma / repo | qué sirve | por qué un estudio NO puede cerrarlo desde el fichero |
|---|---|---|
| [`visa/trusted-agent-protocol`](https://github.com/visa/trusted-agent-protocol) **224★** — protocolo de **pago agentic**, pieza directa de cualquier agente de viaje que reserve | `main/LICENSE.md` de **398 B** | 🔴 **No hay concesión: hay un PUNTERO.** *«you agree to the terms and conditions contained in the Visa Developer Center Terms of Use»*. **Clickwrap por referencia a un contrato que puede cambiar sin tocar el repositorio.** Frente a `AP2`, `ACP` y `UCP`, que sí son Apache-2.0, es el único del grupo que no se puede evaluar leyendo el repo. |
| [`hcengineering/platform`](https://github.com/hcengineering/platform) — plataforma de gestión tipo ERP/CRM (Huly), candidata real de personalización | `main/LICENSE`, **14.197 B**, **Eclipse Public License v2.0** | ⚠️ **EPL-2.0 es copyleft DÉBIL de ámbito de fichero con cláusula de patentes y requisito de poner a disposición el fuente**: ni «permisiva» ni GPL. **Está ausente del vocabulario sellado de esta KB**, así que sale `SIN_FAMILIA` — *desconocida* cuando en realidad es *conocida y condicionada*. |

🔑 **Los dos casos son el mismo error del catálogo en direcciones opuestas: el primero parece tener
licencia y no tiene; el segundo tiene una perfectamente nombrable y el catálogo no sabe nombrarla.**
Para la propuesta de un estudio, los dos terminan en la misma casilla —«revisar con legal»— **y por
motivos que no se parecen en nada**.

### Quinta familia *source-available* y el recuento vivo del vertical

Sin altas nuevas. El recuento de familias no permisivas catalogadas en el vertical sigue en **cinco**
(`PolyForm Noncommercial`, `BSL`, `Elastic License`, `SSPL`, `Sustainable Use License`), **más dos
clases nuevas que no son familias sino MODOS DE DECLARACIÓN**: el **puntero externo** (Visa) y el
**cuerpo sin nombre** (5 MIT medidos esta pasada sin la palabra `MIT` en el fichero).

## Pasada 150 (2026-12-31) — La plataforma que el buscador vende como **Apache-2.0** sirve **EPL** en sus bytes, y aparece una **tercera** clase de fichero de licencia que no concede nada: el **ÍNDICE**

> **Ruido #90.** Ausencias leídas el 2026-12-31 (`Receta P142-2`).

### Una plataforma entra en la lista, y entra con la licencia corregida

| Plataforma | Repo | Licencia (verificada en bytes) | Stack | Caso de uso en travel |
|---|---|---|---|---|
| **Huly Platform** | [`hcengineering/platform`](https://github.com/hcengineering/platform) | 🔴 **EPL** (`LICENSE`, 14.197 B leídos el 2026-12-31) — **NO Apache-2.0**, que es lo que reporta la consulta obligada del prompt | TypeScript, Node, Postgres/Mongo | Back-office de agencia y tour operador: proyectos, tickets, CRM, documentos y chat en un solo producto. Compite con la pila **Odoo + módulos** de más arriba. ⚖️ **EPL es copyleft POR FICHERO con cláusula de patentes: un módulo propietario SÍ es posible, pero cualquier fichero de Huly que se modifique hay que ofrecerlo. Es más estricta que la LGPL-3.0 de Odoo para el mismo encargo y más laxa que la AGPL-3.0 de TREK.** |

🔑 **Para el estudio, la frase operativa es ésta:** de las cinco plataformas que esta KB cataloga para el
back-office del vertical, **la licencia ordena así, de más edificable a menos: Odoo (LGPL-3.0) → QloApps
(OSL-3.0 core / AFL-3.0 módulos) → Huly (EPL) → TREK (AGPL-3.0)**. **El punto de extensión cambia con la
licencia: en Odoo y QloApps va en un MÓDULO; en Huly va en un FICHERO NUEVO, nunca en uno existente; en
TREK no va en ningún sitio si el entregable es un SaaS a cliente.**

### 🔴 Tercera clase de fichero de licencia que NO concede: el **ÍNDICE**

`Receta P149-3` catalogó dos clases —**PUNTERO** (clickwrap por referencia) y **ALCANCE EN MITADES**—. Esta
pasada aparece la tercera, y la encontró el falsador `150-P2` y no la cota estrella:

| clase | caso medido el 2026-12-31 | qué hacer en una propuesta |
|---|---|---|
| **ÍNDICE** (el fichero de licencia es un *directorio* de otras licencias) | [`backmarket-oss/dac7`](https://github.com/backmarket-oss/dac7), `LICENSE.md` de **922 B**: *«All the Python code (./cli) is released under the Apache License 2.0»*, *«All the schemas … are released under the Etalab-2.0 license»*, lo mismo para `./examples` | 🔴 **Ni «Apache-2.0» ni «sin licencia»: son TRES concesiones en tres ficheros distintos, y el `LICENSE.md` de la raíz no es ninguna de ellas.** El lector v2 publicaba `Apache-2.0` (cosechado del nombre) y habría puesto bajo Apache **los esquemas fiscales franceses, que son Etalab-2.0**. ⚖️ **`Etalab-2.0` no está en NINGÚN vocabulario de esta KB ni de la flota** — es la licencia abierta del Estado francés, permisiva con **obligación de atribución a la fuente**. |

**Regla general de las tres clases:** **un catálogo necesita una columna «¿qué ÁMBITO cubre esta
concesión?» además de «¿hay fichero?» y «¿concede?».** Dos columnas bastaban para el puntero; el índice
exige la tercera, porque **la respuesta correcta no es una licencia, es un mapa de rutas a licencias.**

## Pasada 151 (2026-12-31) — **La concesión con ÁMBITO deja de ser una nota al pie: el lector ya devuelve `[(familia, ámbito)]`, y un vertical mal leído por ámbito pone bajo Apache unos esquemas que son Etalab**

> **Ruido #91.** Cuerpos leídos en bytes el 2026-12-31.

La `Receta P149-3` catalogó tres clases de fichero que **no concede una licencia**: **PUNTERO**,
**ALCANCE EN MITADES** e **ÍNDICE**. La 150 cerró con la regla de que *«un catálogo necesita una
columna ¿qué ÁMBITO cubre esta concesión?»*. Esta pasada la columna **existe en código**
(`151-P2`), y lo primero que hace es cambiar dos fichas de este fichero.

| Repo | lo que un lector de UNA familia publica | **lo que devuelve el lector de ÁMBITO (v4)** | consecuencia para una propuesta |
|---|---|---|---|
| [`backmarket-oss/dac7`](https://github.com/backmarket-oss/dac7) | `Apache-2.0` (cosechado del nombre) — o `SIN FAMILIA` con v3 | **3 entradas:** `Apache-2.0`@`cli` · `Etalab-2.0`@`schemas` · `Etalab-2.0`@`examples` | 🔴 **Publicar «Apache-2.0» pone bajo Apache los esquemas fiscales franceses, que son `Etalab-2.0`.** ⚖️ **`Etalab-2.0` obliga a ATRIBUIR la fuente** y no está en ningún vocabulario de la flota. El `LICENSE.md` de la raíz (922 B) **no concede nada: es un mapa de rutas a otras licencias.** |
| [`0lucamarangon-qhse/green-claims-it`](https://github.com/0lucamarangon-qhse/green-claims-it) | `CC-BY-4.0` (v2) o media licencia | **2 entradas:** `MIT`@`green-claims-it/scripts/` · `CC-BY-4.0`@*«Tutto il resto (SKILL.md, references/, assets/, README e documentazione)»* | **El código es reutilizable sin condiciones; el CONTENIDO obliga a atribuir.** Publicar sólo una de las dos mitades pierde justamente la que trae deber. |

🔴 **Y el cuerpo está en ITALIANO** (*«Questo repository usa due licenze»*, *«cartella»*,
*«Tutto il resto»*). `retail` nominó para su pasada 90 *«añadir español y portugués al
clasificador de familias»*; **aquí el idioma que rompía el ámbito era el italiano.** 🔑 **La
lección general no es «añádase el idioma X»: es que el ÁMBITO se declara en la lengua del autor
mientras que la FAMILIA se declara casi siempre en inglés, y por eso un lector puede acertar la
familia y perder el ámbito en el mismo fichero.**

### 🔴 El CRM vertical de travel que existe, con concesión legible, y que está muerto

El hueco *«no existe ERP/CRM de travel open source permisivo»* que esta KB cubre con **Odoo +
módulos** sigue abierto, pero ya no por ausencia total:

| Plataforma | Repo | Licencia (leída) | ★ / último push | Lectura |
|---|---|---|---|---|
| **travelcrm** | [`mazvv/travelcrm`](https://github.com/mazvv/travelcrm) | **GPL-3.0** (`master/LICENSE.txt`, 35.147 B) | 33★ / **2020-04-02** | CRM de agencia de viajes en Python/Pyramid. **80 meses sin push.** Sirve como **modelo de dominio** (qué entidades modela una agencia: proveedores, reservas, pagos, comisiones) y **no** como base de código. **GPL-3.0 además impide el módulo propietario que Odoo (LGPL-3.0) sí permite** — y ésa es la razón por la que la recomendación de este fichero NO cambia. |
| **opentravel-crm** | [`IamWarlock/opentravel-crm`](https://github.com/IamWarlock/opentravel-crm) | **MIT** (`main/LICENSE`, 1.067 B) | 1★ / 2026-12-08 | CRM y gestión para agencias, tour operadores y DMC. **Ya estaba catalogado por una pasada anterior** (`agents/top.md`, `agents/trending.md`, `repos/trending.md`) — **se re-cita aquí sólo para dejar dicho que 1★ no es una base de plataforma**, por la misma regla con la que la 150 retiró `OpenHotelFR`. |

✅ **Lo que NO cambia, y conviene que se lea:** **QloApps** (OSL-3.0 core + AFL-3.0 módulos),
**Odoo** (LGPL-3.0, módulo propietario permitido) y **TREK** (AGPL-3.0, prohibido para SaaS a
cliente) siguen siendo la recomendación. **Ninguna de las dos filas de arriba las desplaza, y
decirlo explícitamente es parte del dato.**


## Pasada 152 (2026-12-31) — ⚖️ **Dos plataformas de transporte público EN PRODUCCIÓN, las dos AGPL-3.0: sirven de modelo de dominio y no de entregable**

> **Ruido #92.** Concesiones **leídas de los bytes el 2026-12-31**, con fecha en la celda.

| Plataforma | Repo | Concesión (leída) | ★ / push | Stack | ¿Entregable para cliente? |
|---|---|---|---|---|---|
| **Träwelling** | [`Traewelling/traewelling`](https://github.com/Traewelling/traewelling) | **AGPL-3.0** (`LICENSE`, 34.283 B, **2026-12-31**) | **411★** / 2026-12-30 | PHP/Laravel, servicio público vivo | ❌ **NO como SaaS a cliente** — copyleft de red obliga a publicar el fuente modificado. ✅ **Sí** como modelo de dominio y como PoC interno |
| **travelynx** | [`derf/travelynx`](https://github.com/derf/travelynx) | **AGPL-3.0** (**`COPYING`**, 33.934 B, **2026-12-31**) | 190★ / **2026-12-31** | Perl/Mojolicious | ❌ **NO como SaaS a cliente**. ✅ Sí como referencia de *check-in* con datos en tiempo real |
| **RentTools.io** | [`Gribadan/RentTools.io`](https://github.com/Gribadan/RentTools.io) | **MIT** (`master/LICENSE`, 1.065 B, **2026-12-31**) | **37★** / **2026-12-31** | Gestor de alquiler corto | ✅ **Sí, y es la única permisiva de las tres**: sincroniza Airbnb/Booking, automatiza limpieza y **extrae datos de pasaporte** — toca el plano de identidad, así que **revisar GDPR antes de tocarlo en EMEA** |

✅ **Y re-medido hoy, sin cambiar la recomendación:** **Kamra PMS**
([`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms)) sigue siendo **Apache-2.0** — `license.txt`,
**11.358 B**, `sha12 cfc7749b96f6`, **byte-idéntico** a la lectura del 2026-12-10 y servido en `main`,
`master` **y** `develop`, **leído el 2026-12-31**, **192★**. **Es el PMS permisivo más activo del vertical
y el único de esta tabla que admite entregable white-label sin condiciones de red.**

🔴 **Lo que NO cambia:** **QloApps** (OSL-3.0 core + **AFL-3.0 módulos** → la extensión propietaria va en
un módulo), **Odoo** (**LGPL-3.0**, módulo propietario permitido — re-confirmado hoy: `master/LICENSE`,
**43.529 B**, v4 → `LGPL-3.0`) y **TREK** (**AGPL-3.0**, prohibido para SaaS a cliente) siguen siendo la
recomendación del vertical. **Ninguna fila de esta pasada las desplaza, y decirlo es parte del dato.**

## Pasada 153 (2026-12-31) — ⚖️ **El motor de reservas más veterano del vertical es GPL-2.0, y la plataforma de datos de transporte de Colombia no tiene concesión ninguna: dos maneras distintas de NO ser un entregable**

> **Ruido #93.** Licencias leídas de los bytes el **2026-12-31** con el lector **v4.1**. Rama sondeada:
> la **`default_branch` que devuelve la API**, no adivinada — aunque `153-P2` midió que para esta KB
> eso es cosmético (ver `repos/foundations.md`).

| Plataforma | Repo | Licencia (verificada en bytes) | Stars | Último push | Qué es y qué se puede hacer con ella |
|---|---|---|---|---|---|
| Jomres | [WoollyinWalesIT/jomres](https://github.com/WoollyinWalesIT/jomres) | ⚖️ **GPL-2.0** (`LICENSE` 18.092 B, **texto verbatim**, rama `master`) | 39 | 2024-10-30 | Motor de reservas + PMS que corre **como plugin de WordPress o Joomla**. Cubre propiedades, tarifas, disponibilidad y pasarela. **Copyleft fuerte: sirve de MODELO DE DOMINIO para un engagement, no de base del entregable.** Y **2 años sin push**: tampoco es una apuesta de mantenimiento |
| ColombiaTransit / colombia-mbtiles | [ColombiaTransit/colombia-mbtiles](https://github.com/ColombiaTransit/colombia-mbtiles) | 🔴 **NINGUNA** — 404 en las **17** grafías sobre `main`; la API dice `SIN_SPDX` | 1 | 2026-11-15 | Teselas vectoriales y tooling GTFS para Colombia, **activo hace mes y medio**. 🔴 **Sin concesión = todos los derechos reservados.** Es el canal LATAM más pertinente que devolvió la geografía y **no se puede usar**: se publica como **hueco con nombre**, no como opción |

### 🔑 Lo que esta pasada cambia para elegir plataforma: **el fichero de concesión no es el único sitio donde mirar, y ya van SEIS**

`supercoderz/pyflightdata` concede **MIT** y **no tiene fichero de licencia en 17 grafías**: la
concesión está en `setup.py`, escrita **`licence='MIT'` — con la palabra clave en británico**.
Sumado a lo que esta KB ya había medido, los canales de declaración son **seis**:

| # | Canal | Dónde se midió |
|---|---|---|
| 1 | Fichero de concesión (18 grafías y subiendo) | `Patrón 343`, enmendado en la 153 |
| 2 | Campo `license` de la API | falló permisivo en `retail` 89, restrictivo en la 152, **y ACERTÓ donde los bytes fallaron en la 153** |
| 3 | **Badge del README** | `retail` pasada 89 (`License: Proprietary`) |
| 4 | **Licencia por MÓDULO** dentro de un repo MIT | `retail` 89 (`open-mercato`: core MIT + 4 paquetes `Enterprise Module License`) |
| 5 | **Metadato de paquete** (`DESCRIPTION` de R) | `152-G2` / `Patrón 348` (`ipea/flightsbr`: `License: MIT + file LICENSE`) |
| 6 | 🥇 **`setup.py` de Python** | **pasada 153** (`supercoderz/pyflightdata`) |

🔴 **Para un engagement esto es operativo, no académico:** en la 152 el canal 5 hizo que v4 dijera
`SIN_FAMILIA` y la API `NOASSERTION` **los dos en dirección restrictiva** — es decir, **descartar un
repositorio MIT perfectamente utilizable**. El canal 6 repite exactamente esa forma. **Antes de
declarar «sin licencia, no se puede usar», hay que haber mirado los seis.**

## Pasada 154 (2026-12-31) — ⚖️ **El buscador vende Huly como «fully open-source under the Apache License 2.0» y sus bytes dicen `Eclipse Public License - v 2.0`: tercera pasada seguida en que la afirmación de licencia de un TERCERO falla sobre una plataforma del vertical**

> **Ruido #94.** Plataformas re-verificadas el **2026-12-31** leyendo **el fichero de licencia**, no la
> insignia ni el resumen del buscador. La consulta vertical obligada del prompt
> (*open source platform travel ERP CRM MIT Apache*) se corrió entera.

### La consulta vertical obligada: **ninguna plataforma vertical nueva**, y hay que decirlo

La consulta devuelve, por tercera pasada consecutiva, **plataformas genéricas que esta KB ya tiene
clasificadas** más candidatas de travel que **no son entregables**. **Cero altas.** El reparto, con el
motivo de cada descarte:

| Candidata | Lo que dice el buscador | Lo que dicen los bytes / el registro | Veredicto |
|---|---|---|---|
| **Huly** [`hcengineering/platform`](https://github.com/hcengineering/platform) | *«fully open-source under the **Apache License 2.0**»* | 🔴 **`LICENSE` = 14.197 B, `Eclipse Public License - v 2.0`** | **YA CLASIFICADA y el buscador se equivoca.** EPL-2.0 es copyleft **por fichero**: lo que se modifica de la plataforma se publica. **No es Apache.** |
| **Krayin CRM** [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | *«fully open-source under the MIT license»* | ✅ **`LICENSE` = 1.078 B, `MIT License`** — confirmado | **YA CLASIFICADA.** Aquí el buscador acierta. |
| **Apache OFBiz** [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | ERP bajo Apache-2.0 | Apache-2.0, **ya en el catálogo** (cuerpo cacheado desde la 153) | **YA CLASIFICADA.** |
| **iCaro** | *«travel agency and tour operator application»* — reservas, pagos, documentación, proveedores | **GPLv2**, y **no está en GitHub: vive en SourceForge** | ⬜ **No entra**: el operador de corpus de esta KB exige `github.com/‹owner›/‹repo›`. **Se declara en vez de omitirlo.** |
| **TravelCRM** (PyPI `travelcrm`) | CRM Pyramid para agencias de viaje | **licencia no mostrada en la ficha** | ⬜ **Sin concesión legible desde el canal que la nombra.** |
| **Travilo** · **PHPTravels** | booking, ticketing, B2B, visados, CRM | **Travilo sin licencia visible; PHPTravels es producto COMERCIAL** con fuente incluido por plan | 🔴 **No son open source**; PHPTravels además **se publicita como «travel CRM open source»**. |

🔑 **La lección no es «el buscador miente»: es que FALLA EN LAS DOS DIRECCIONES y no se puede usar su
dirección para decidir cuándo comprobar.** `retail` 89 lo midió **permisivo** (dio `NOASSERTION` a un
MIT limpio), la 152 **restrictivo**, la 153 lo vio **acertar donde los bytes fallaban** (`153-D5`), y la
154 lo ve **inventar permisividad** sobre Huly. **Hay que leer el fichero siempre, y el canal del
tercero sólo sirve como control de si el fichero se ENCONTRÓ.**

### Dos plataformas del vertical que conceden donde nadie las mira

De `154-P2`, y las dos son **modelo de dominio, no entregable**:

| Plataforma | Concesión real | Qué aporta a un encargo de travel |
|---|---|---|
| [`OpenCPN/OpenCPN`](https://github.com/OpenCPN/OpenCPN) | **GPL-2.0** en **`data/license.txt`** (29.486 B) — **un subdirectorio** | Plotter de navegación marítima maduro: **modelo de dominio de rutas náuticas, cartas y AIS**. GPL-2.0 ⇒ no se entrega enlazado a propietario. |
| [`nvaccess/nvda`](https://github.com/nvaccess/nvda) | **GPL-2.0-or-later ⚠️ con dos excepciones** en **`copying.txt`** (53.408 B) | Lector de pantalla de referencia. **La excepción *«Non-GPL Components in Plugins and Drivers»* es la pieza accionable**: permite **plugins propietarios** sobre un núcleo GPL. **Es el patrón de asimetría de QloApps (core OSL / módulos AFL) en otro vertical** — y es el único modo conocido de entregar extensión cerrada sobre base copyleft. |

🔴 **Y una grafía de esta tabla está publicada dos veces por caja del dueño**: `Qloapps/QloApps`
(`repos/trending.md:4700`) y `qloapps/QloApps` (`verticals/solutions.md:3221`) **son el mismo
repositorio**. Ver `Patrón 365` en `repos/foundations.md`.

## Pasada 155 (2026-12-31) — ✅ **Dos plataformas verticales Apache-2.0 del MISMO autor: un PMS hotelero API-first y un orquestador de agentes de viaje — las primeras permisivas del vertical en varias pasadas**

> **Ruido #95.** Licencias **leídas de los bytes** el 2026-12-31, no del badge ni del campo `license`.

El barrido global (**no el regional** — ver `155-P5`) devolvió dos plataformas que sí son candidatas a
punto de partida, y **las dos son Apache-2.0 verificada en bytes**:

| Plataforma | Repo | Licencia (**bytes**) | ★ | Stack | Para qué sirve |
|---|---|---|---|---|---|
| **HAIP** (Hotel AI Platform) | [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | **Apache-2.0** (`LICENSE` **10.760 B**) | 73 | TypeScript / Node.js / **NestJS** | **PMS hotelero API-first**: reservas, folio y facturación, cierre de noche. **Es la capa que un concierge agentic necesita debajo** |
| **OTAIP** (Open Travel AI Platform) | [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) | **Apache-2.0** (`LICENSE` **11.357 B**, apéndice íntegro) | 50 | — | **Orquestación de agentes específica del dominio de viaje.** Se anuncia con 70 agentes |

🔑 **Por qué importan más que su número de estrellas:** este vertical lleva varias pasadas publicando
plataformas **AGPL-3.0, OSL-3.0, GPL-2.0 y EPL-2.0** — útiles como modelo de dominio y **no entregables**.
`QloApps` es **OSL-3.0** con cláusula de red, `OpenTripPlanner` es **LGPL**, Huly resultó **EPL-2.0**.
**Un PMS Apache-2.0 que ya opera reservas y facturación es la pieza que faltaba en la base de la
pirámide**, y 73★ en una plataforma de nicho no es poco: `QloApps` tiene 14.750 pero bloquea el producto.

⚠️ **Dos cautelas, declaradas:**
1. **Los dos repos son del mismo autor (`TelivityAI`)**, que además promociona OTAIP en posts de `dev.to`
   firmados por él. **El repositorio y la licencia son reales y leídos; la difusión es del propio autor.**
   **Eso no invalida los bytes, pero sí la «tracción» que un listado pudiera sugerir.**
2. **`haip` sirve 10.760 B donde el Apache estándar son 11.357.** 🔑 **No está truncada: sustituye el
   apéndice de PLANTILLA por el aviso RELLENO (*«Copyright 2026 Telivity»*).** Los 9 artículos están
   íntegros; lo que falta es el instructivo de cómo rellenarlos. ⇒ `Patrón 371`. **Antes de escribir
   «Apache modificada» hay que mirar QUÉ falta, no cuánto.**

🔴 **Y la plataforma que NO entra, con su motivo:** [`1sdv/TripStar`](https://github.com/1sdv/TripStar)
es el repositorio más estrellado de todo el barrido (**2.675★**, agente multi-agente de turismo cultural
con mapa, hotel y clima) y su `LICENSE` es **GPL-2.0 verbatim (18.092 B)**. **Modelo de dominio
excelente, entregable imposible.** Es, otra vez, la forma del vertical: **lo más adoptado es lo menos
licenciable.**

## Pasada 156 (2026-12-31) — ⚠️ **La pieza que faltaba para rail EMEA es una BASE DE DATOS, no un agente — y su concesión está acotada a UN FICHERO del repositorio**

> **Ruido #96.** Plataformas verificadas el **2026-12-31**, **licencia leída de los bytes**.
> **1 plataforma nueva de 8 candidatos.** Sobre sellado en `4d1eb5c`.

| Plataforma | Repo | Licencia (bytes) | Qué resuelve | Cómo se personaliza con IA encima |
|---|---|---|---|---|
| **Trainline Stations** | [`trainline-eu/stations`](https://github.com/trainline-eu/stations) | ⚠️ **ODbL-1.0 — acotada a `stations.csv`** (`LICENCE.txt`, 25.317 B) | **Resolución de identidad de estación en Europa**: ids de Trainline ↔ **UIC**, ATOC/CRS y de transportista, con fuentes SNCF/DB/admin.ch | Es la **tabla de verdad** que un agente de viaje necesita antes de reservar tren: sin ella *Gare de Lyon*, `FRLPD` y `8768600` son tres entidades. Se monta como capa de *entity resolution* bajo un agente MCP, y se compone con `OpenRailAssociation/osrd` (LGPL-3.0) y `motis-project/motis` (MIT, re-medida hoy en bytes) |

🔴 **Las dos condiciones de uso, que no son letra pequeña:**
1. **El README concede sobre `stations.csv`, no sobre el repositorio.** *«The file `stations.csv` is
   distributed under the Open Database License (ODbL)»*. **El resto del árbol no está cubierto por esa
   frase.** Para un estudio esto significa: **el dato se puede usar, el código del repositorio hay que
   preguntarlo.**
2. **ODbL es copyleft de DATOS.** *«any modification to this data source must be published»*. Un cliente
   que enriquezca la tabla con sus propias estaciones **tiene que publicar el enriquecimiento**. 🔑 **Es
   exactamente la conversación que hay que tener ANTES de la propuesta, no en la auditoría legal.**

### Lo que esta pasada NO publica, y por qué

El canal global obligado devolvió **recopilatorios generales de agentes** (OpenClaw, Hermes, LangChain,
Browser Use) y **ERP/CRM genéricos** (Krayin MIT, Huly Apache-2.0, ERPNext GPL-3.0). **Ninguno es del
vertical.** Un CRM MIT al que hay que escribirle los módulos de viaje encima **no es una solución
vertical de viajes**: es un punto de partida genérico que esta KB ya tiene catalogado. **Se rechazan
los seis con el motivo escrito, y la tabla de arriba tiene una fila porque se encontró una.**

## Pasada 157 (2026-12-31) — ✅ **Dos plataformas genéricas verificadas en bytes, y una de ellas desmiente a la fuente que la recomendó — más la acotación que `apache/ofbiz` llevaba sin publicar**

> **Ruido #97.** Verificado el **2026-12-31**: rama por `git ls-remote --symref`, **licencia leída de los
> bytes**. Sobre sellado en `1b877ab`.

### Lo que entra al estrato genérico (el hueco que Odoo cubre en esta KB)

Este fichero admite plataformas **no específicas de viaje** cuando cubren el hueco real del vertical
—*«no existe ERP/CRM de travel open source maduro»*— igual que [`odoo/odoo`](https://github.com/odoo/odoo).
Las dos de esta pasada entran por esa puerta y **no** por la de `agents/top.md`.

| Plataforma | Repo | Licencia (leída de los bytes) | Rama por defecto | Para qué sirve en un encargo de viaje |
|---|---|---|---|---|
| **Corteza** | [`cortezaproject/corteza`](https://github.com/cortezaproject/corteza) | ✅ **Apache-2.0** · `LICENSE` **11.358 B** · `sha256 cfc7749b96f6` · título *«Apache License»* | **`2026.9.x`** | Plataforma low-code con CRM y modelador de datos propios. **La alternativa Apache-2.0 a Odoo (LGPL-3.0)** cuando el cliente exige una permisiva sin copyleft de ningún grado: back-office de agencia o de tour operador modelado a medida, con la capa agentic encima. |
| **iDURAR** | [`idurar/idurar-erp-crm`](https://github.com/idurar/idurar-erp-crm) | 🔴 **AGPL-3.0** · `master/LICENSE` **34.230 B** · título *«GNU AFFERO GENERAL PUBLIC LICENSE»* | `master` | ERP/CRM de facturación sobre MERN. **Se publica con la licencia CORREGIDA: la fuente que lo recomendó afirmaba «MIT».** AGPL-3.0 = **copyleft de red**: ofrecerlo como servicio obliga a publicar el fuente modificado. **Útil para piloto interno; revisar con legales antes de un SaaS a cliente.** |

🔴 **La corrección importa más que la fila.** La consulta vertical obligada devolvió *«Krayin CRM e
iDURAR son las dos MIT-licensed»*. **Leídos los bytes: Krayin SÍ** (`2.2/LICENSE`, **1.078 B**, *«MIT
License»*) **e iDURAR NO** (**AGPL-3.0**). 🔑 **Una de dos afirmaciones de licencia de la búsqueda era
falsa, y en la dirección permisiva — la misma dirección en que falla el campo `license` de la API.
Séptima medición de esta clase en esta KB y la primera sobre el canal «resultado de búsqueda».**

### 🥇🥇 `apache/ofbiz`: Apache-2.0 **y** componentes EPL-1.0 empaquetados

| Repo | Lo que esta KB publica | Lo que dicen los 13.759 B del `LICENSE` |
|---|---|---|
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | *«Apache-2.0 @33 (13.759 B) ✅ la KB tenía razón»* (`agents/top.md:10451`) | Apache-2.0 canónico (**11.357 B**) **+ 2.402 B** de declaraciones de terceros: *«This product bundles "Webhelp for DocBook", which is available under the "MIT" License»*, y **Eclipse Public License v1.0 para `plugins/birt/`** |

**La familia estaba bien y el ALCANCE no.** La KB midió el tamaño correcto y no lo restó del canónico.
📌 **Para una propuesta:** OFBiz sigue siendo recomendable como back-office genérico Apache-2.0, **pero
el anexo de licencias tiene que listar los componentes EPL-1.0 y MIT que empaqueta.** Ver el canal del
exceso de tamaño en `repos/foundations.md` → *Pasada 157*.

### 🥇🥇🥇 El sustrato de referencia que cambia la conversación del corte en el pago

[`anthropics/commerce-agents`](https://github.com/anthropics/commerce-agents) (**Apache-2.0**, 11.358 B
leídos, **3.646★**, push **2026-12-11**) no es un PMS ni un ERP, así que **no sustituye a QloApps, Kamra
ni HAIP** — pero su `examples/travel/` (*ACME Travel*) es **la primera implementación permisiva donde la
puerta de aprobación del comerciante es código y no prosa**: `MERCHANT_REQUIRE_HOST_APPROVAL` decide si
una aprobación dicha en el chat aplica un movimiento de tarifa, y **por defecto no lo aplica** — se
aplica desde la tarjeta de previsualización.

📌 **Dónde encaja:** encima de un PMS que ya opera (Kamra, HAIP, QloApps) como **patrón de la frontera
humano/agente**, no como la plataforma. ⚠️ **Es una referencia, no un producto.** La cobertura
secundaria dice que no acepta pull requests y que no hay SLA *[sin verificar: no comprobado en el
repositorio]*.

### 🔴 Lo que NO se pudo verificar y se escribe en vez de omitirlo

[`moizkamran/ExcursioX`](https://github.com/moizkamran/ExcursioX) —CRM de viaje MERN que la consulta
vertical devolvió como **MIT**— tiene la rama por defecto en **`developMain`** y **no sirve concesión en
7 grafías** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `LICENCE.txt`, `COPYING`,
`COPYING.LESSER`). **El README puede decir MIT; el repositorio no lo concede en ningún fichero que esta
sonda alcance.** No se publica como MIT.

## 2026-12-31 — pasada 158: lo que `Odoo` y `OFBiz` conceden de verdad, con el apéndice separado del canónico

> **Ruido #250.** **Cero red** salvo la re-lectura de `apache/ofbiz`. Sobre sellado en `0c31527`.

Las dos plataformas genéricas que esta KB recomienda como back-office de agencia y tour operador
—**Odoo** y **Apache OFBiz**— tienen **la familia bien publicada y el ALCANCE no**. Esta pasada separa
las dos cosas con los bytes delante, porque es lo que cambia un anexo de propuesta.

| Plataforma | Concesión del core | Bytes del `LICENSE` | **Qué hay ADEMÁS del canónico** | ¿Entregable white-label? |
|---|---|---|---|---|
| **Odoo** [`odoo/odoo`](https://github.com/odoo/odoo) | **LGPL-3.0** | **43.529 B** @`20.0` | preámbulo LGPL + **texto íntegro del GPL-3.0** (la LGPL es *«a set of additional permissions on top of the GPL»*) + 🔶 *«Some external libraries and contributions bundled with Odoo may be published under other GPL-compatible licenses»* | 🔶 Sí vía **addon**, nunca forkeando el core. ⚠️ **Odoo Enterprise NO es esto** |
| **Apache OFBiz** [`apache/ofbiz`](https://github.com/apache/ofbiz) | **Apache-2.0** | **13.759 B** @`trunk` | 🔶 **+2.402 B de apéndice** que empaqueta componentes **EPL-1.0 y MIT** | ✅ Sí, **con anexo de licencias** 🔴 **ARCHIVADO 2020-04-27 (805★, `pushed_at` leído)** → sucesor activo [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) (**Apache-2.0 leída del fichero**, 11.906 B, 1.195★, push **2026-12-31**). ⚠️ **NO es un renombre y no se anota como «trasladado»:** `apache/ofbiz` **sigue resolviendo** (`ls-remote` HEAD `3f276d51`) y el **cuerpo difiere** (README 20.509 B `6009f6a5…` vs 35.374 B `905d5d7b…`; LICENSE 13.759 B `67f568ad…` vs 11.906 B `cbac9a0f…`) — es **ESCISIÓN**, la clase que halló la 165 (p174). |

### 📌 Dónde encaja, y qué NO prometer

**Odoo y OFBiz son el back-office, no el plano de viaje.** Ninguno de los dos trae GDS, NDC, GTFS ni
*revenue management*: eso es el trabajo real del encargo y está en `repos/foundations.md`. Lo que sí
resuelven es CRM, facturación, contabilidad y proveedores de una agencia o tour operador.

🔴 **Lo que NO conviene prometer, y es nuevo de esta pasada:** *«Odoo es LGPL, así que el entregable es
LGPL»*. **El core lo es; lo empaquetado con él puede no serlo**, y el propio `LICENSE` lo dice en una
frase que la familia de la celda se come. **Para un entregable cerrado hay que enumerar los
componentes del árbol**, no leer una celda. Mismo patrón, misma frase, para OFBiz: la fila de esta KB
decía *«Apache-2.0 ✅ la KB tenía razón»* **habiendo medido los 13.759 B** — tenía razón en la familia y
no había mirado los 2.402 B de diferencia. ⇒ `Receta P158-2`.

### 🔴 Lo que sigue sin existir en el vertical, re-probado y escrito en vez de omitido

La consulta vertical (`open source platform travel ERP CRM MIT Apache`) **vuelve a no devolver ninguna
plataforma travel-específica bajo MIT o Apache** — **cuarta pasada consecutiva**. Lo que devuelve:

- **Apache OFBiz** — Apache-2.0 ✅ pero **ERP genérico**, no travel.
- **Icaro** (SourceForge, agencias y tour operadores) — **GPLv2**, no MIT/Apache; y **no está en GitHub**.
- **TravelCRM** (PyPI, Pyramid) — **la fuente no declara licencia**; no se publica como nada.
- **PHPTRAVELS** — *«núcleo open source con niveles de pago»*: **es material de marketing de un
  proveedor comercial**, no una concesión verificable. **No entra.**

🔑 **La lectura, cuarta vez igual: en travel el ERP/CRM vertical bajo licencia permisiva NO EXISTE.**
Lo que existe es **ERP genérico permisivo (OFBiz) + PMS vertical con licencia incómoda (QloApps
OSL-3.0, Icaro GPLv2)**. Un encargo elige entre *«genérico y libre, y me construyo el vertical»* o
*«vertical y atado»*. **Esa frase es el entregable de esta sección y no ha cambiado en cuatro
pasadas.**

## 2026-12-31 — pasada 159: la puerta de calidad del feed, con su licencia por fin re-verificable

> **Serie de ruido #99.** Licencia leída de los **BYTES** en la rama resuelta con `ls-remote --symref`;
> ficha por `gh api search/repositories`. Sobre sellado en `0afa6b6`.

La celda de `MobilityData/gtfs-validator` en la tabla de arriba publicaba **11.041 B / `6fd8d5f09ee1`**,
una huella que **no coincide con este repositorio ni con los otros tres que la llevaban**. Hoy mide
**11.327 B / `4ca8bf86d222`** y la celda lleva la **fecha de medición**, así que la próxima pasada puede
refutarla sin volver a abrir `144-G1`.

| Plataforma | Repo | Licencia (verificada de los bytes) | Stars | Stack | Caso de uso |
|---|---|---|---|---|---|
| GTFS Validator | [`MobilityData/gtfs-validator`](https://github.com/MobilityData/gtfs-validator) | **Apache-2.0** (11.327 B, `4ca8bf86d222`, medido 2026-12-31) | **440** | Java 17, CLI + web + Docker | Validar un feed de horarios **antes** de que un agente lo lea |
| Apache OFBiz | 🔴 `apache/ofbiz` **ARCHIVADO 2020-04-27** → usar [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (el espejo medía `trunk/LICENSE` 13.759 B en la 158; **el apéndice hay que releerlo en el repo vivo**, `160-G1`) | **1.194** (espejo: 805) | Java, entidad/servicio | Back-office (pedido, catálogo, contabilidad) bajo una agencia o un operador |

🔴 **Y lo que un cliente preguntará primero, dicho sin adornos: no existe un PMS ni un ERP de viaje bajo
licencia permisiva.** La capa que opera un hotel o una agencia está, en abierto, bajo **copyleft**
(`Icaro` GPL-2.0, `ERPNext` GPL-3.0) o detrás de un proveedor que vende los módulos. **La vía
practicable sigue siendo OFBiz como base permisiva general + la capa de viaje construida encima**, y eso
es una decisión de producto, no un hallazgo de catálogo. **Se dice en vez de omitirse.**

## 2026-12-31 — pasada 160: el párrafo de cierre de arriba nombraba un repositorio ARCHIVADO

> **Serie de ruido #100.** Sobre sellado en `58d55ce` antes de la primera `WebSearch`.

El párrafo inmediatamente anterior dice, de la voz de esta KB, que *«la vía practicable sigue siendo OFBiz
como base permisiva general + la capa de viaje construida encima»*. **La vía sigue siendo correcta. El
repositorio que nombraba, no.**

[`apache/ofbiz`](https://github.com/apache/ofbiz) tiene **`archived: true`**, último push **2020-04-27** y
una descripción que lo dice con todas las letras: *"Main development has moved to the ofbiz-frameworks
repository."* El repo vivo es [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) —
**Apache-2.0, 1.194★, push de hoy mismo (2026-12-31)**— con
[`apache/ofbiz-plugins`](https://github.com/apache/ofbiz-plugins) (199★) para los componentes de negocio.

🔑 **La recomendación de producto no cambia; cambia el slug al que apunta.** Y el motivo por el que el
error sobrevivió es instructivo: **esta KB lee licencia, estrellas y `pushed_at`, y nunca había leído
`archived`** — el campo más barato de la respuesta. ⇒ **`Patrón 388`.** 🔴 **Y no fue falta de información:
`apache/ofbiz-framework` ya aparece 13 veces en los entregables. El dato vivo y la conclusión muerta
convivían en el mismo repositorio.**

⚠️ **Lo que esto NO resuelve (`160-G1`):** la concesión de `ofbiz` medía **13.759 B** = 11.357 canónicos
**+ 2.402 B de apéndice de componentes** (con EPL-1.0 y MPL dentro). **Esa medición es del espejo y no se
hereda**: hay que releer el apéndice en `ofbiz-framework` antes de prometerle a un cliente que el
back-office entero es permisivo. **Heredar una medición entre dos slugs distintos es exactamente el error
de las 23 celdas de la 159.**

**Y lo que un cliente pregunta primero, otra vez sin adornos:** **sigue sin existir un PMS ni un ERP de
viaje bajo licencia permisiva.** Lo que opera un hotel o una agencia está, en abierto, bajo **copyleft**
(`Icaro` GPL-2.0, `ERPNext` GPL-3.0, `odoo/odoo` GPL-3.0) o detrás de un proveedor que vende los módulos
(PHPTravels). **Quinta pasada que se mide y quinta con el mismo resultado.** La vía practicable es
**`apache/ofbiz-framework` como base permisiva general + capa de viaje encima**, y eso es una decisión de
producto, no un hallazgo de catálogo.

## 2026-12-31 — pasada 161: la respuesta de las cinco pasadas, resuelta en la dirección buena — y 9 plataformas de este fichero están archivadas

> **Serie de ruido #101.** Sobre sellado en `9476d7b` antes de la primera `WebSearch`. Licencia leída de
> los **bytes** en la rama resuelta; `archived` de `search/repositories`.

### 🥇 La base permisiva de back-office **ES permisiva entera** (cierra `160-G1`)

`160-G1` dejó abierto si el apéndice de concesión de `apache/ofbiz-framework` hereda el **EPL-1.0 y MPL**
que la 160 midió **en el espejo archivado**. Leído de los bytes del repo vivo (`trunk`, 11.906 B,
`sha256 cbac9a0fde05`) y de `apache/ofbiz-plugins` (11.824 B, `5578810ffaba`), el apéndice entero es:
**Noto Sans → Apache-2.0**, **timezones → Public Domain**, **Bootstrap y Bootstrap GDPR Cookies → MIT**.

🔑 **Ni copyleft ni reciprocidad en todo el stack vivo.** El EPL-1.0 venía de `plugins/birt/` **en el
monorepo archivado**, y en el repo vivo de plugins `birt` y `eclipse` aparecen **cero** veces. **El
corte del árbol en `framework` + `plugins` movió la frontera de licencia**, y heredar la medición del
monorepo habría atribuido al cliente un EPL que no tiene. **`160-G1` se cierra: la vía
`apache/ofbiz-framework` + capa de viaje encima es recomendable sin nota al pie de licencia.**

### 🔴 Las 9 plataformas de este fichero que están archivadas

| Plataforma (en fila aquí) | ★ | Último push | Consecuencia |
|---|---|---|---|
| [osmdroid/osmdroid](https://github.com/osmdroid/osmdroid) | **3081** | 2024-11-20 | Vista de mapa Android; **sin sucesor localizado** (`161-G1`) |
| [apache/ofbiz](https://github.com/apache/ofbiz) | 805 | 2020-04-27 | Ya sustituido arriba por `ofbiz-framework` |
| [aisstream/aisstream](https://github.com/aisstream/aisstream) | 239 | 2026-12-18 | Archivado **con push de hace 13 días** |
| [judsonmitchell/ClinicCases](https://github.com/judsonmitchell/ClinicCases) | 61 | 2023-09-30 | En tres entregables |
| [eclipse-tractusx/digital-product-pass](https://github.com/eclipse-tractusx/digital-product-pass) | 51 | 2025-09-18 | |
| [windingtree/rooms](https://github.com/windingtree/rooms) | 8 | 2022-07-25 | Inventario hotelero descentralizado |
| [i2y/rulec](https://github.com/i2y/rulec) | 3 | 2026-10-14 | |
| [entur/osm-to-netex](https://github.com/entur/osm-to-netex) | 2 | 2025-12-23 | |
| [RuterNo/ota-schemas](https://github.com/RuterNo/ota-schemas) | 1 | 2021-03-05 | Esquemas OTA |

### Y lo que un cliente pregunta primero, otra vez y con el mismo resultado

**Sigue sin existir un PMS ni un ERP de viaje bajo licencia permisiva.** La consulta mandada de
verticales se corrió entera y devolvió, **sexta pasada consecutiva**, lo mismo: **marketing de
proveedor** (PHPTravels, con «edición open source» y licencia comercial al lado) o **copyleft**
(`Icaro` **GPL-2.0**, `ERPNext` **GPL-3.0**, `odoo/odoo` community **GPL-3.0**). Lo permisivo que
devolvió —**Krayin CRM (MIT)**, **Huly (Apache-2.0)**, **EspoCRM**— **no es de viaje y ya estaba en esta
KB** (24, 19 y 5 menciones respectivamente); `TravelCRM` y `Travilo`, que sí son de viaje, siguen **sin
licencia localizable** y llevan aquí 19 y 11 menciones. **Sexta pasada con el mismo resultado: ya no es
un hallazgo, es una propiedad del mercado.**

⚠️ **Dato de método, de esta pasada:** la rama por defecto de `krayin/laravel-crm` es **`2.2`** y la de
`hcengineering/platform` (Huly) es **`develop`**. **Probar `main` y parar habría dado «sin fichero de
licencia» en los dos.** La rama se resuelve con `ls-remote --symref`; no se adivina.

## 2026-12-31 — pasada 162: 12 plataformas marcadas en la fila, la vista de mapa Android por fin tiene sustituto, y la pregunta de la nominación 3 se resuelve en la dirección buena

> **Serie de ruido #102.** Sobre sellado en `4fe43b5` antes de la primera consulta y de la primera
> edición de celda. `git diff --numstat`: **13/13** — trece líneas modificadas, ninguna añadida ni
> borrada.

### 1. Las 12 filas marcadas

De las **32 líneas de tabla** de este fichero que citan un slug archivado, **15 están bajo cabecera de
recomendación** (*«¿Sirve de base?»*, *«Rol posible»*, *«Para qué sirve aquí»*); **3 ya llevaban marca**
y **12 se han marcado ahora** con `🔴 ARCHIVADO (censo p161/p162, verificado 2026-12-31)` **dentro de la
última celda**.

### 2. ✅ `osmdroid` tiene sustituto — y es permisivo

La nominación 3 de la 161 planteaba la disyuntiva honesta: *«o se nombra sustituto vivo con licencia
leída, o se retira de las dos filas y se dice que no hay»*. **Hay.**

| Pieza | Repo | Concesión **leída del fichero** | ★ | Último push | Android |
|---|---|---|---|---|---|
| Vista de mapa (sustituto) | [`maplibre/maplibre-native`](https://github.com/maplibre/maplibre-native) | **BSD-2-Clause** (`LICENSE.md`, 1.374 B) | 2.385 | 2026-12-30 | ✅ `platform/android/` (200) |
| Vista de mapa (retirada) | [`osmdroid/osmdroid`](https://github.com/osmdroid/osmdroid) | Apache-2.0 | 3.081 | **2024-11-20** | 🔴 **ARCHIVADO** |

**BSD-2-Clause es más permisiva que la Apache-2.0 que sustituye** (sin cláusula de patentes ni de marcas),
así que **un entregable white-label no pierde nada en el cambio** — que es la pregunta que un estudio
hace de verdad.

### 3. Lo que un cliente debe saber de las plataformas marcadas

**No todas las filas marcadas hay que tirarlas.** Una plataforma archivada con código permisivo sigue
siendo **un punto de partida forkeable**; lo que ya no es, es **una dependencia**. La distinción que esta
KB no estaba haciendo y ahora escribe en la celda:

- **Archivado + permisivo + completo** ⇒ sirve de **base a forkear**, con el coste de mantenimiento
  asumido por quien lo tome (`apache/ofbiz` ya migrado a `ofbiz-framework`; `osmdroid` → MapLibre).
- **Archivado + es un SDK de proveedor** ⇒ **no sirve de nada**: el inventario está detrás de una API que
  el proveedor cambia (`amadeus4dev`, `duffelhq`). **Aquí hay que elegir el lenguaje que el proveedor
  mantiene.**
- **No resuelve** ⇒ se retira. `pydevcasts/travelai` está en esta familia y sigue citado en
  `agents/top.md` y `repos/foundations.md`.

## Pasada 163 (2026-12-31) — dos verticales de este fichero viven bajo otro nombre, y uno es PERMISIVO

> **Serie de ruido #103.** Plataformas verticales: **cero plataformas nuevas.** Esta pasada **corrige el
> nombre canónico de dos que ya estaban** y **lee sus concesiones de los bytes**, no del badge.

### 1. 🥇🥇 `phpVMS` — BSD-3-Clause, leída de los bytes, y la KB la citaba como `nabeelio/phpvms`

| Plataforma | Repo canónico (probado) | Licencia (leída de los bytes) | Stack | Caso de uso |
|------------|-------------------------|-------------------------------|-------|-------------|
| **phpVMS** | [`phpvms/phpvms`](https://github.com/phpvms/phpvms) *(era `nabeelio/phpvms`)* | **BSD-3-Clause** · `LICENSE`@`main` **1.508 B** · `sha12 f183e7e67e77` | PHP (Laravel), MySQL | Gestión de **aerolínea virtual**: flota, rutas, tripulación, bitácora de vuelos, PIREPs, finanzas |

**Prueba del renombre:** `git ls-remote` de `nabeelio/phpvms` y de `phpvms/phpvms` devuelven **el mismo
HEAD byte a byte** (`Patrón 395`). **No es parecido de nombre: es el mismo repositorio.**

**Por qué importa para el estudio:** 🥇 **es de las POQUÍSIMAS plataformas verticales de viaje con licencia
PERMISIVA de verdad.** Las tres cláusulas se leyeron una a una en el cuerpo — retener el aviso, reproducirlo
en binario y **no usar el nombre del titular para promocionar un derivado**. Esa tercera cláusula es la
única obligación real: **se puede cerrar el derivado, pero no se puede vender diciendo «basado en phpVMS»
sin permiso escrito.** Contrástese con el resto del vertical, que es OSL/AGPL.

### 2. `hotelcommerce` — OSL-3.0, y el nombre que publicamos NO está probado

| Plataforma | Repo citado | Licencia (leída de los bytes) | Estatus del nombre |
|------------|-------------|-------------------------------|--------------------|
| **HotelCommerce** | [`webkul/hotelcommerce`](https://github.com/webkul/hotelcommerce) | **OSL-3.0** · `LICENSE.md`@`master` **10.365 B** · `sha12 6cec3dc6871d` | ⚠️ **`VIVO_SIN_CANDIDATO`** |

**La licencia sí está verificada; el nombre no.** `repo:webkul/hotelcommerce` devuelve **HTTP 422** y
`<nombre> in:name` no ofrece ningún candidato con su HEAD. **Vive —`ls-remote` responde y `raw` sirve su
licencia— pero este entorno no puede probar que `webkul/hotelcommerce` sea su nombre de hoy**, porque un
repositorio renombrado sigue sirviendo `200` bajo el nombre viejo (medido con control positivo esta pasada).

🔑 **OSL-3.0 lo coloca en la MISMA familia que QloApps, y por la misma razón: los dos son forks de
PrestaShop.** La asimetría que esta KB ya publica para QloApps —**core OSL-3.0, módulos AFL-3.0**— es el
patrón del segmento entero, no una rareza de QloApps. **La extensión propietaria va en un módulo.**

### 3. El mapa de licencias del vertical, con lo medido hoy añadido

| Familia | Plataformas | Qué permite al estudio |
|---|---|---|
| **BSD-3-Clause** | **phpVMS** | 🥇 derivado cerrado; sólo prohíbe promocionar con el nombre del titular |
| **OSL-3.0 / AFL-3.0** | QloApps (core/módulos), **HotelCommerce** | copyleft en el core; **la extensión va en módulo** |
| **AGPL / LGPL / GPL** | TREK, Icaro (GPL-2.0), ERPNext (GPL-3.0) | servicio en red obliga a publicar; revisar antes de SaaS |

### 4. Lo que esta pasada NO resolvió sobre este fichero

- ⚠️ **`danatoku/travelcrm-suite` → [`djay93/travelcrm-suite`](https://github.com/djay93/travelcrm-suite)**
  (`MISMO_REPO`, HEAD idéntico). **Su concesión sigue sin aparecer**: `LICENSE`, `LICENSE.md`,
  `LICENSE.txt`, `COPYING`, `LICENCE` y `license` dan **404 en `main`**. La 162 ya había medido 19 grafías
  en vano. **Renombre resuelto; licencia no. Son dos preguntas distintas y se responden por separado.**
- 🔴 **El mercado dice que no hay vertical de viaje permisivo y la consulta mandada lo confirma:** la
  consulta `open source platform travel ERP CRM MIT Apache` devolvió **Icaro (GPL-2.0)**, **Travilo** y
  **TravelCRM** *sin licencia publicada en la fuente*, y **ERPNext (GPL-3.0)**. **Ni un MIT ni un Apache
  vertical de viaje.** Es el mismo resultado que las pasadas anteriores, y se escribe como lo que es:
  **una propiedad del vertical, no una laguna de la búsqueda.**

## Pasada 164 (2027-01-01) — la plataforma nº 1 de este fichero y el slug «irresoluble» más citado de la KB son EL MISMO REPOSITORIO

> **Serie de ruido #104.** Cero plataformas nuevas: las 4 consultas globales y las 4 regionales no
> devolvieron ninguna vertical de travel con concesión permisiva que el catálogo no tuviera ya. La
> consulta `open source platform travel ERP CRM MIT Apache` devolvió **cero ERP/CRM de travel bajo MIT o
> Apache** y sólo genéricos (OFBiz, Huly, Krayin) más verticales de licencia no declarada (PHPTravels,
> TravelCRM, Travilo) o copyleft (Icaro, GPLv2). **Hueco informado: sigue sin existir un ERP de travel
> open source permisivo, y por eso la recomendación de este fichero sigue siendo «ERP genérico + módulos».**

### 🔑 `webkul/hotelcommerce` ≡ `Qloapps/QloApps`

**Verificado con `git ls-remote` sobre los dos nombres: HEAD idéntico
`3e218eb0c71dcba34b0b9c1e3ea37b27f546ba4f`.** Son un solo repositorio.

- **`Qloapps/QloApps`** es la **primera fila de la tabla «Plataformas recomendadas»** de este fichero
  —«el Odoo del hotel», 14.750★, OSL-3.0 el core + AFL-3.0 los módulos— con **175 citas** en la KB.
- **`webkul/hotelcommerce`** era, según la 163, **el slug «irresoluble» más citado** y la prioridad nº 1
  de su nominación 1, con **27 citas** en los 8 entregables.

**Esta KB llevaba recomendando la misma plataforma bajo dos nombres, y contándola como dos cosas.**
El nombre viejo es el del fork original de Webkul; el proyecto se movió a su propia organización.
**La recomendación NO cambia —sigue siendo la vertical más madura del segmento— pero el nombre correcto
a escribir en una propuesta es `Qloapps/QloApps`**, y la asimetría de licencia que la hace útil
(core OSL-3.0, módulos AFL-3.0 permisiva ⇒ la extensión propietaria va en un módulo) se verifica en
ese repositorio, no en el viejo.

### Lo mismo, dos veces más, en el mismo emisor

| Nombre viejo | Canónico | Estado |
|---|---|---|
| `telivity-otaip/otaip` | **`TelivityAI/otaip`** | Viva, 50★, **Apache-2.0 leído del fichero (11.357 B)** — plataforma open-core de agentes para operación de viaje |
| `telivity-otaip/haip` | **`TelivityAI/haip`** | Viva, 73★, Apache-2.0 |

🔴 **El censo de la 163 tenía `TelivityAI/otaip` como fila VIVA y `telivity-otaip/otaip` en la lista de
AUSENTES a la vez.** Un repositorio contado como uno vivo y uno muerto. **`TelivityAI/otaip` es la
plataforma vertical permisiva que esta pasada puede recomendar**, y estaba ya en el catálogo bajo su
nombre bueno sin que ninguna fila lo dijera.

## Añadido 2027-01-01 (pasada 165) — **el ERP permisivo del vertical existe, pero no en el slug que recomienda el buscador**, y la plataforma nº 1 de esta tabla tenía dos nombres

> **Serie de ruido #109.** Dos correcciones sobre la tabla de arriba y **una plataforma nueva**,
> que es la primera de esta KB publicada por **un OTA en operación**.

### La fila nueva

| Plataforma | Repo | Concesión (LEÍDA) | ★ | Stack | Caso de uso y cuidado |
|---|---|---|---|---|---|
| **Apache OFBiz** (framework) | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) + [`apache/ofbiz-plugins`](https://github.com/apache/ofbiz-plugins) | **Apache-2.0** — `LICENSE`, **11.906 B**, leído hoy | **1194** + 199 | Java, Groovy, entity engine propio | ERP/CRM genérico **permisivo de verdad**: pedidos, catálogo, contabilidad, CRM, almacén. **Cubre el mismo hueco que Odoo en esta tabla pero sin el copyleft**: donde Odoo es LGPL-3.0, OFBiz es Apache-2.0, así que **el módulo propietario no necesita argumentación legal**. Para back-office de agencia o tour operador. 🔴 **Usar ESTE slug, no `apache/ofbiz`** (ver abajo) |
| **AIGC Agents** (Tuniu) | [`TuniuCorp/AIGC-Agents`](https://github.com/TuniuCorp/AIGC-Agents) | **Apache-2.0** — `LICENSE`, **11.357 B**, leído hoy | 50 | — | Marco de asistentes de viaje liberado por **Tuniu (途牛, OTA china cotizada, NASDAQ: TOUR)**. **Valor real: ver cómo un OTA en operación estructura su capa de agentes.** 🔴 **Parado desde 2025-04-19 (20 meses): referencia de arquitectura, no base de producto** |

### 🔴 Corrección 1 — el slug de OFBiz que todo el mundo cita está ARCHIVADO

[`apache/ofbiz`](https://github.com/apache/ofbiz): **805★, archivado, último push 2020-04-27 —
6,7 años.** Responde 200, `git ls-remote` le da exit 0, y la API dice `Apache-2.0`. **Los tres
canales de verificación de esta KB lo aprueban.** Es un **espejo archivado**, no un alias: el repo
vivo tiene **HEAD e historia distintos**, así que **no hay renombre que resolver** y el canal de la
164 no puede verlo. Ver `Patrón 408`.

### 🔄 Corrección 2 — la fila 1 de esta tabla tenía dos nombres y ahora lo dice

**`webkul/hotelcommerce` ≡ `Qloapps/QloApps`** — **mismo HEAD `3e218eb0…`**, verificado en la 164.
Escrito ya en la fila 1, con los dos nombres en una sola fila (nominación 2 de la 165, cerrada).
**27 citas de esta KB usaban el nombre viejo.** Estrellas actualizadas **14.500 → 14.750** (medido
hoy por `search/repositories`).

### Nota de encargo: el ERP de travel permisivo sigue sin existir *como tal*

Las 13 consultas de esta pasada **no devolvieron ni un solo ERP/CRM específico de travel bajo
MIT / Apache-2.0 / BSD**. Lo que hay, y es lo que se debe ofrecer: **ERP genérico permisivo
(OFBiz, Apache-2.0) o LGPL (Odoo) + módulos de dominio propios**, o **PMS vertical permisivo
(Kamra PMS Apache-2.0, 113★; HAIP Apache-2.0)**. Los verticales de travel que aparecen —ICARO
(GPLv2), ERPNext (GPLv3), PHPTravels (doble licencia comercial), Travilo y TravelCRM (sin
concesión declarada en los resultados)— **no son permisivos o no declaran concesión.**

## Añadido 2027-01-01 (pasada 166) — **el catálogo de verticales está sano: 0 de 15 archivados**, y el único que «faltaba» estaba vivo en cuatro canales

> **Serie de ruido #117.** Primera vez que este fichero se mide con **`archived` dentro del piso de
> salud**. Hasta la 165 el piso era estrellas + `pushed_at`; **`apache/ofbiz` demostró que eso deja
> pasar un repositorio muerto desde 2020 con licencia impecable.**

### Las 16 plataformas de cabecera, contra el piso con `archived`

Piso de esta pasada: **`archived == false` Y `stars ≥ 50` Y `pushed_at` dentro de 12 meses.**

| Plataforma | `archived` | Stars | Último push | Veredicto contra el piso |
|---|---|---|---|---|
| [`odoo/odoo`](https://github.com/odoo/odoo) | false | **56.796** | 2027-01-01 | ✅ |
| [`liketrek/TREK`](https://github.com/liketrek/TREK) | false | 16.704 | 2026-12-29 | ✅ |
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | false | 14.750 | 2026-12-15 | ✅ |
| [`headwaymaps/headway`](https://github.com/headwaymaps/headway) | false | 3.028 | 2026-12-29 | ✅ |
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | false | 2.818 | 2026-12-31 | ✅ |
| [`jpatokal/openflights`](https://github.com/jpatokal/openflights) | false | 1.693 | 2026-12-31 | ✅ |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | false | 457 | 2026-12-14 | ✅ |
| [`OneBusAway/onebusaway-application-modules`](https://github.com/OneBusAway/onebusaway-application-modules) | false | 246 | 2026-12-25 | ✅ |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | false | 192 | 2027-01-01 | ✅ |
| [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | false | 73 | 2026-12-24 | ✅ |
| [`antonkarasbiz/qloapps-hotel-booking`](https://github.com/antonkarasbiz/qloapps-hotel-booking) | false | 60 | 2026-09-13 | ✅ |
| [`peeraseepat-cell/open-hotel-pms`](https://github.com/peeraseepat-cell/open-hotel-pms) | false | — | — | ⚠️ **vivo, ver abajo** |
| [`Felix-au/SyncZen-Cloud`](https://github.com/Felix-au/SyncZen-Cloud) | false | 48 | 2026-07-29 | ⚠️ 48★ — **2 estrellas bajo el piso** |
| [`moizkamran/ExcursioX`](https://github.com/moizkamran/ExcursioX) | false | 22 | **2024-03-11** | ❌ **34 meses parado y 22★** |
| [`enroute-mobi/ara`](https://github.com/enroute-mobi/ara) | false | 21 | 2026-11-14 | ⚠️ 21★ pero **push reciente** |
| [`digital-druid/hoteldruid`](https://github.com/digital-druid/hoteldruid) | false | 20 | 2026-12-01 | ⚠️ 20★ pero **push reciente** |

🥇 **Resultado: `archived == false` en las 15 medidas. CERO archivados.** Esto confirma y extiende
`165-P3` (*0 de 20 recomendaciones de cabecera fallaban el piso*): **el catálogo que este fichero
recomienda primero está vivo; lo que está podrido es la cola histórica.** 🔑 **El único que falla de
verdad es `moizkamran/ExcursioX`** (34 meses, 22★): **se marca, no se borra** — sigue siendo
referencia de arquitectura de *tour operator*, pero **no es base viva** y así debe ofrecerse.

### 🔴 `166-D4` — el que «faltaba» estaba vivo, y descubrirlo exigió no creerse la ausencia

`peeraseepat-cell/open-hotel-pms` **no apareció** en la consulta por lotes. La tentación era
archivarlo como muerto: **9 citas en este fichero habrían pasado a «repositorio desaparecido»**.
Comprobado en **cuatro canales**, está **vivo**:

| Canal | Respuesta |
|---|---|
| `search/repositories q=…in:full_name` | `total_count = 1` |
| `search/repositories q=user:peeraseepat-cell` | `total_count = 4` |
| `git ls-remote … HEAD` | `3f6956a54aa9…` |
| `raw.githubusercontent.com/…/main/README.md` | **200** |

**Causa real, y son DOS, indistinguibles desde fuera porque las dos devuelven lo mismo — nada:**

1. **HTTP 422.** Si **un solo owner del lote no existe**, la API rechaza **la consulta entera**
   (*«The listed users and repositories cannot be searched…»*). Los otros nueve owners del lote
   desaparecen sin error visible. Medido con `user:adamfisher` y `user:aleccaputo` — **y
   `aleccaputo` es precisamente un nombre viejo que el mapa de renombres de la 164 ya había
   sustituido por `alanec0`**.
2. **Amontonamiento de página.** Un owner prolífico (`odoo`) **llena los 100 ítems de la página 1** y
   **borra en silencio a sus compañeros de lote**. Fue exactamente esto: la consulta ad-hoc de esta
   tabla no paginaba.

🔑 **La regla que queda, y es la misma que esta KB lleva comprando desde el `[^\n]` de `retail`:
la ausencia de una fila NO es evidencia de ausencia del repositorio.** Antes de escribir «no
existe» hacen falta **dos canales que lo digan**, y uno de ellos **no puede ser la misma consulta
por lotes que lo omitió**.

### Nota sobre el CRM de agencia: no hay fila nueva, hay refresco

[`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) — **MIT** (`master/LICENSE`, 1.078 B
releídos esta pasada), **24.473★** (desde 24.467), push **2026-12-31**, `archived: false`. **Ya
estaba en este fichero desde la 152.** Se refresca la cifra y **no se presenta como hallazgo**:
era el séptimo «descubrimiento» de esta pasada que ya estaba escrito en el fichero.

## Añadido 2027-01-01 (pasada 167) — el PMS hotelero más grande del open source es OSL-3.0, y el lector tuvo razón en NO adivinar

> **Serie de ruido #265.** Verticales: **una plataforma nueva con su concesión leída, y es
> copyleft**; más un vertical real de APAC que **no se puede adoptar porque no concede nada**.

### QloApps — 14.751★, hotel PMS completo, **OSL-3.0**

| Plataforma | Repo | Licencia (leída del fichero) | Stars | Último push | Stack | Caso de uso |
|---|---|---|---|---|---|---|
| **QloApps** | [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | 🔴 **OSL-3.0** (`master/LICENSE.md`, 10.365 B, *«Open Software License ("OSL") v. 3.0»*) | **14.751★** | 2026-12-15 | PHP (base PrestaShop), MySQL | PMS + motor de reservas + canal directo para hotel independiente y cadena pequeña |

**Verificación:** `ls-remote` → `3e218eb0c71d`; `archived: false`.

🔑 **Es, con diferencia, el vertical hotelero más grande del catálogo de esta KB —y no es
permisivo.** La **OSL-3.0** es **copyleft fuerte** y, a diferencia de la LGPL-3.0 de `odoo`
(donde los módulos propietarios **sí** están permitidos y esta KB lo tiene escrito), la OSL
**alcanza las obras derivadas** y su cláusula 5 trata el **despliegue como distribución** —
es decir, se comporta como una licencia de red. ⚠️ **Para un encargo esto NO es equivalente a
Odoo: montar una capa agentic propietaria encima de QloApps es una pregunta para el abogado del
cliente, no una decisión de arquitectura.** Se publica **marcada**, no recomendada sin más.

🟢 **`167-D5` (positivo, por una vez): mi lector devolvió `SIN_FAMILIA_RECONOCIDA`, no una
familia inventada.** Ninguno de los 9 patrones de familia casa el texto de la OSL, y el lector
**dijo que no sabía en vez de adivinar**. 🔑 **Es el comportamiento contrario al `89-D3` de
`retail`** (allí el clasificador llamó PROPIETARIA a la OpenLDAP Public License por un *«All
rights reserved»*). **Una clase residual honesta vale más que una familia equivocada** — y por eso
la concesión se resolvió a mano, leyendo las primeras líneas del fichero.

### 智旅云图 (`zhilv-yuntu`) — vertical real de APAC, **sin concesión ninguna**

[`tutu-zzz/zhilv-yuntu`](https://github.com/tutu-zzz/zhilv-yuntu) — **384★**, push **2026-09-10**,
vivo (`73378d5d4b1e`), **ausente del censo**. Es un **sistema de planificación de viaje en chino**
que combina LLM + RAG + guías locales + **API de Amap (高德地图)**: el usuario da destino, fechas,
presupuesto, nº de personas y preferencias, y el sistema genera un plan estructurado con puntos
sobre el mapa. **Dominio correcto, tracción real, el caso de uso exacto de un encargo APAC.**

🔴 **Y no tiene concesión: `NINGUNA_EN_32_SONDAS`** (16 grafías × 2 ramas). **Sin grant no hay
derecho de uso**, así que **no entra en la tabla de plataformas recomendadas**: se registra aquí
como **inteligencia de mercado**, que es lo que es. 🔑 **Es el patrón dominante del canal ZH en
esta pasada: 5 de los 6 repos de dominio real encontrados (`findtrip`, `zhilv-yuntu`,
`multi-agent-travel-planner`, `trip-map-builder`, `java_travel`) NO declaran licencia.**
⇒ **El cuello de botella de APAC no es encontrar software: es que el software existe y no concede
nada.** Eso es una frase que sí se le puede decir a un cliente — y es **accionable**: significa que
un encargo APAC se construye, no se adopta.

### Refresco sin hallazgo

[`phpvms/phpvms`](https://github.com/phpvms/phpvms) — **BSD** (`main/LICENSE`, 1.508 B), **204★**,
push **2027-01-01**. Gestión de aerolínea virtual; ya censado. Se refresca y **no se presenta como
hallazgo**.

## Añadido 2027-01-01 (pasada 168) — **el buscador sigue recomendando un ERP archivado hace 6,7 años, y de los tres «CRM de viajes MIT» que ofrece, uno no tiene concesión y otro es NO COMERCIAL**

> **Serie de ruido #275.** Cuatro plataformas verificadas, **cero altas**. Los cuatro motivos están
> escritos: uno archivado, uno sin concesión, uno no comercial y uno de 1★.

### 🔴 Tercera corroboración independiente: `apache/ofbiz` sigue siendo lo que el buscador ofrece

La pasada 165 lo llamó **ESCISIÓN** (no un renombre: el slug recomendado está muerto y el vivo es
otro). Medido hoy, sin cambios y **peor de lo que la 165 escribió**:

| | Medido 2027-01-01 |
|---|---|
| `archived` | **`true`** |
| Último push | **2020-04-27** (**6 años y 8 meses**) |
| Stars | 805 |

Y la consulta obligatoria *«open source platform travel ERP CRM MIT Apache»* lo devuelve hoy
descrito como *«la principal opción con licencia Apache»* para ERP/CRM de viajes. 🔑 **Tres
pasadas distintas, tres canales distintos, el mismo resultado: los listados no miran `archived`.
Esta KB ya no necesita volver a medirlo — necesita que la recomendación lleve el aviso.**

### Las tres plataformas «MIT para agencias de viaje» que devolvió la consulta, leídas una a una

| Plataforma | Repo | Lo que el listado AFIRMA | Lo que dice el FICHERO | Stars · último push | Veredicto |
|---|---|---|---|---|---|
| OpenTravel CRM | [`IamWarlock/opentravel-crm`](https://github.com/IamWarlock/opentravel-crm) | «MIT» | 🟢 **MIT** confirmada (`main/LICENSE`, 1.067 B) | **1★** · 2026-12-08 | ❌ **No pasa el piso de salud** (≥ 50★). La concesión es correcta; el proyecto es un esqueleto |
| ExcursioX | [`moizkamran/ExcursioX`](https://github.com/moizkamran/ExcursioX) | «licensed under the MIT License» | 🔴 **NINGUNA en 32 sondas** (16 grafías × 2 ramas) | 22★ · **2024-03-11** | ❌ **El listado MIENTE la licencia**, y además lleva 33 meses parado |
| ERP agencia de viajes | [`cgarza880615/erp-agencia-viajes`](https://github.com/cgarza880615/erp-agencia-viajes) | «no es MIT/Apache; PolyForm Noncommercial» | 🟡 **PolyForm Noncommercial License 1.0.0** (`main/LICENSE.md`, 5.419 B) — **confirmado leyendo la cabecera** | 2★ · 2026-09-27 | ❌ **NO COMERCIAL: bloqueante absoluto para un encargo de estudio**, con independencia de su calidad |

🔑 **El patrón, y es el mismo de `168-D1` en el otro fichero: la afirmación de licencia de un
tercero es la menos fiable de todas las señales.** Aquí un listado asegura MIT de un repositorio
**sin ningún fichero de concesión**, y acierta en cambio con el que no es permisivo. **No hay
correlación entre lo seguro que suena un listado y lo que hay en el repositorio.**

🟢 **Y un positivo del lector, continuación de `167-D5`:** ante la **PolyForm Noncommercial** el
clasificador devolvió **`SIN_FAMILIA_RECONOCIDA`** en lugar de inventar una familia, igual que hizo
con la **OSL-3.0** de QloApps en la 167. **Dos clases residuales honestas seguidas.** La API, en
cambio, devolvió `NOASSERTION` — que es el mismo valor que da para «hay un MIT perfectamente legible
que no sé casar», así que **`NOASSERTION` no distingue «licencia rara» de «fallo del clasificador
ajeno»**.

### Estado de la plataforma nº 1 de este fichero

[`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) — **14.751★**, push **2026-12-15**,
`archived: false`, **OSL-3.0** (establecido en la 167, no re-medido por lectura esta pasada).
Sigue siendo el PMS hotelero más grande del open source **y sigue sin ser permisivo**: la
recomendación de customizarlo con una capa agentic encima se mantiene, con la **recíproca de la
OSL-3.0** como condición de encargo, no como nota al pie.

## Añadido 2027-01-01 (pasada 169) — El barrido de plataformas verticales no produjo ninguna de clase Odoo, y eso es el dato

> **Serie de ruido #283.** La consulta obligatoria de plataformas
> (*«open source platform travel ERP CRM MIT Apache»*) se corrió entera. **Devolvió cuatro productos
> travel-específicos y NINGUNO es verificable desde este entorno ni permisivo:** iCaro (agencia de
> viajes y turoperador: reservas, pagos, perfiles de cliente) está bajo **GPLv2**; Travilo y
> `travelcrm` **no declaran licencia en los resultados**; PHPTravels es **material de marketing**.
> 🔴 **Los cuatro viven en SourceForge y PyPI, y todo host ajeno a GitHub responde 403 por política de
> red en este entorno (`168-G2`, 17 de 17, cerrado como bloqueo del entorno).** No se puede leer su
> fichero de concesión desde aquí, así que **no entran**: la regla de este fichero es concesión leída.

**Hueco informado, no silencio:** a esto se suma que el barrido por API de `hotel management system`,
`property management system hotel` y `travel agency` devolvió **5 repositorios** sobre el piso de salud
fuera del censo, y **ninguno es una plataforma que opere un hotel**. Se listan con lo que realmente son:

| Candidato | Licencia (leída del fichero) | Stars | Push | Qué es DE VERDAD |
|---|---|---|---|---|
| [Leandro-Juan/paladio](https://github.com/Leandro-Juan/paladio) | **AGPL-3.0** (`main/LICENSE`, 33.669 B) | 180 | 2026-12-31 | *«Una agencia de viajes en casa»*: planifica viajes realistas con vuelos reales. **Del dominio y activo**, pero **AGPL-3.0 es la licencia más exigente del catálogo**: obliga a liberar el derivado **incluso si sólo se ofrece como servicio en red**. Para un encargo SaaS es, en la práctica, un bloqueo |
| [contactvaibhavi/Online-Hotel-Management-System](https://github.com/contactvaibhavi/Online-Hotel-Management-System) | **MIT** (`master/LICENSE`, 1.071 B) | 70 | 2026-09-18 | Aplicación **Flask** de gestión hotelera con listado dinámico de habitaciones. **Es un proyecto académico, no un PMS**: útil como referencia de modelo de datos, no como base de encargo |
| [mojahidhasan/fullstack-nextjs-golobe-travel-agency](https://github.com/mojahidhasan/fullstack-nextjs-golobe-travel-agency) | **MIT** (`master/LICENSE`, 1.070 B) | 99 | 2026-05-07 | Su propio README lo declara: *«a full-stack nextjs project to practice and showcase the work»*. **Es un portafolio.** Se registra para que la próxima pasada no vuelva a evaluarlo |
| [`ashraf-kabir/travel-agency`](https://github.com/ashraf-kabir/travel-agency) | **sin concesión** | 67 | 2026-06-19 | Web de gestión de viajes en PHP/MySQL. Sin licencia ⇒ no adoptable |
| [`anmolitor/travelm-agency`](https://github.com/anmolitor/travelm-agency) | — | 52 | 2026-02-09 | **NO es del vertical**: compilador de internacionalización para **Elm**. Entró por `travel agency` porque el slug contiene `travelm-agency` — **envenenamiento por subcadena en el slug**, no en la descripción (`169-D4`) |

🔑 **Conclusión honesta de la pasada: el vertical de travel NO tiene un segundo Odoo.**
[`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) (14.751★, **OSL-3.0** el core + **AFL-3.0** los
módulos) **sigue siendo la única plataforma de clase Odoo del vertical**, y sigue **sin ser permisiva**.
Tres pasadas seguidas buscando una alternativa permisiva de clase plataforma han devuelto **cero**.
⇒ **Para un encargo hotelero, la decisión no es «qué plataforma permisiva elegimos»: es «aceptamos la
recíproca de la OSL-3.0 y extendemos por MÓDULO AFL-3.0, o construimos».** Es una decisión de encargo,
y esta KB ya puede afirmar que **no hay tercera opción en el open source de hoy**.

🟢 **Lo que sí apareció, y va en `repos/foundations.md` y no aquí:** plataformas *self-hosted* de
**viajero**, no de operador — [`itskovacs/trip`](https://github.com/itskovacs/trip) (MIT, 1.988★),
[`seanmorley15/AdventureLog`](https://github.com/seanmorley15/AdventureLog) (GPL-3.0, 4.009★) y
[`chairemobilite/transition`](https://github.com/chairemobilite/transition) (MIT, planificación de red
de transporte público). **El open source de travel es fuerte del lado del viajero y del dato, y débil
del lado del operador** — que es exactamente donde están los encargos.

## Añadido 2027-01-01 (pasada 170) — El vertical sigue sin un segundo Odoo por CUARTA pasada, pero aparece algo que ninguna de las tres anteriores tenía: el CONTRATO del PMS dominante, bajo licencia permisiva

> **Serie de ruido #291.** La consulta obligatoria de plataformas
> (`open source platform travel ERP CRM MIT Apache`) devolvió **por cuarta pasada consecutiva los
> mismos cuatro productos** y **ninguno nuevo**: **iCaro**, **Travilo**, **`travelcrm`** y
> **PHPTravels**. Tres viven en **SourceForge** y uno en **PyPI**, y **ningún host ajeno a GitHub es
> alcanzable desde este entorno** (`168-G2`, **cerrado como bloqueo de entorno: no se re-mide y no se
> re-nomina**). Así que lo que sigue se mide donde sí se puede medir.

### Lo único nuevo que la consulta añadió sobre los cuatro de siempre

🔴 **iCaro aparece declarado como GPLv2** en el propio resultado de búsqueda. **Es una afirmación de
tercero, no un fichero leído**, y esta KB acaba de medir en esta misma pasada que el campo `license`
de la API —un tercero mejor situado que un directorio de SourceForge— **falló 3 de 3**. Se registra
como **pista, no como dato**, y queda marcado: si alguna vez se alcanza SourceForge desde un entorno
con red abierta, **leer `LICENSE` y no el badge del directorio**.

🟢 **`QloApps` sigue siendo la única plataforma de clase plataforma del vertical** (OSL-3.0 el core +
AFL-3.0 los módulos) y **sigue sin ser permisiva**. `169-G4` pedía dejar de nominarlo como **búsqueda**
y pasarlo a **decisión de encargo**. Esta pasada no lo re-busca y mantiene esa recomendación.

### 🥇 La pieza nueva: `oracle/hospitality-api-docs` — UPL-1.0, leída del fichero

| Plataforma | Repo | Licencia (verificada leyendo el fichero) | ★ | Stack | Caso de uso |
|------------|------|------------------------------------------|---|-------|-------------|
| **Oracle Hospitality — especificaciones de API** | [oracle/hospitality-api-docs](https://github.com/oracle/hospitality-api-docs) | **UPL-1.0** · `main/LICENSE.txt` **1.844 B** · *«Copyright (c) 2021, 2026 Oracle and/or its affiliates. The Universal Permissive License (UPL), Version 1.0»* | 245 | OpenAPI + colecciones Postman | 🥇 **El contrato REST de OPERA**, el PMS del hotel grande. Push **2026-12-16** |

🔑 **Por qué esto cambia el mapa sin ser una plataforma:** las tres pasadas anteriores midieron que
*«no hay un Odoo del hotel permisivo»* y es verdad. **Pero el obstáculo de un encargo hotelero casi
nunca es que falte un PMS open source: es que el hotel YA tiene OPERA y hay que integrarse con él.**
Tener **las especificaciones bajo UPL-1.0** significa que el cliente del PMS se puede escribir, probar
y publicar **sin NDA y sin adivinar el esquema**. ⚠️ **Y lo que NO significa, dicho para que no se cite
mal:** la licencia cubre **las especificaciones y las colecciones**, **no el acceso al producto** ni
las credenciales — que siguen siendo comerciales. **Es el plano, no la llave.**

### Dos plataformas de alojamiento que el término `hospitality` arrastró, y por qué no entran

| Repo | Concesión leída | ★ | Por qué NO entra |
|---|---|---|---|
| [Trustroots/trustroots](https://github.com/Trustroots/trustroots) | **AGPL-3.0** · `main/LICENSE.md` 34.272 B | 418 | Comunidad de **alojamiento gratuito entre viajeros**, no operación hotelera. **AGPL sobre un servicio en red obliga a publicar el servicio entero** |
| [tejoesperanto/pasportaservo](https://github.com/tejoesperanto/pasportaservo) | **AGPL-3.0** · `master/LICENSE` 34.588 B, 🔴 con un **puntero ANTES del texto**: *«For usage outside this license you should get permission from TEJO»* | 73 | Igual, y además la API decía **`NOASSERTION`**. El puntero es justo lo que `Receta P169-1` manda leer **antes** que la cabecera |

### 🔴 Y un aviso sobre el término con el que se buscó

La 169 midió `hospitality` como **el único término de una palabra sin otro dominio que declarar**. El
barrido de esta pasada le encuentra **dos**: **POS de restauración**
([`ViewTouch/viewtouch`](https://github.com/ViewTouch/viewtouch), GPL-3.0, 225★;
[`URBoRTEX/fartuk-resto`](https://github.com/URBoRTEX/fartuk-resto), 303★, alternativa a iiko y
r_keeper) y **redes de sofá** ([`hackercouch/hackercouch`](https://github.com/hackercouch/hackercouch), 213★).
**No está envenenado como `transit` —que se arregla añadiendo una palabra— está ENSANCHADO, y eso se
arregla al revés: leyendo la descripción de cada resultado.** 🔑 **Un término limpio en una pasada no
es un término limpio para siempre: lo que cambió no fue el término, fue el corpus que indexa.**

## Añadido 2027-01-01 (pasada 171) — **El canal de MANIFIESTO no contradijo ni una fila, y el hallazgo está en las cuatro que el comparador llamó «coincide»**

> **Serie de ruido #299.** Instrumentos en `compose/code/p171-manifiesto/`.

### `171-P3` — **REFUTADA a 0** (cota: ≥ 2 filas publicadas que contradigan su manifiesto)

Barrido de `package.json` / `composer.json` / `pyproject.toml` / `Cargo.toml`, 2 ramas, sobre 82
slugs con licencia registrada (de 1.217 distintos; 1.632 pares `slug → licencia` en las tablas):

| Veredicto | n |
|---|---|
| Manifiesto recuperado | **36 de 82** |
| **COINCIDE** con lo publicado | **31** |
| Coincide como **subcadena** | **4** |
| No parseable | **1** |
| 🔴 **CONTRADICE** | **0** |

**0 < 2 ⇒ REFUTADA.** El manifiesto **confirma** lo que esta KB publica, en 31 de 35 casos comparables.

### 🥇🥇 Pero las cuatro «subcadenas» son el hallazgo, y el comparador las aprobó

| Slug | Esta KB publica | El manifiesto declara | Qué cambia |
|---|---|---|---|
| [`sensepraxis/fangmanle-ai-native-pms`](https://github.com/sensepraxis/fangmanle-ai-native-pms) | `Apache-2.0` | **`Apache-2.0 AND LicenseRef-BUSL-1.1`** | 🔴 **Añade una Business Source License.** Envía `LICENSE` **y `LICENSE-BUSL`**, y sus `classifiers` dicen `OSI Approved :: Apache` **y** `Other/Proprietary License` |
| [`Matdata-eu/slides-telematics-xsd-source-issues`](https://github.com/Matdata-eu/slides-telematics-xsd-source-issues) | `MIT` | **`MIT AND CC-BY-4.0`** | Compuesta: el **dato** va por CC-BY, no por MIT |
| [`rustledger/rustledger`](https://github.com/rustledger/rustledger) | `GPL-3.0` | **`GPL-3.0-only`** | `GPL-3.0` a secas es ambiguo entre `-only` y `-or-later`; **`-only` es la lectura ESTRECHA** |
| [`yenbuilds/flightfabric-desktop`](https://github.com/yenbuilds/flightfabric-desktop) | `AGPL-3.0` | **`AGPL-3.0-only`** | Igual |

🔑 **La regla medida: en una expresión SPDX, `AND` ESTRECHA la concesión, y un comparador de
subcadena lee ese estrechamiento como un acuerdo.** `Apache-2.0` está contenido literalmente en
`Apache-2.0 AND LicenseRef-BUSL-1.1` y significa algo materialmente distinto — **y la diferencia cae
justo en la dirección que le importa a un estudio: una se puede construir, la otra lleva cláusula
comercial.** Mismo patrón que `open-mercato` en `retail` y que el `MIT License (code only)` de la 89.
⇒ `Receta P171-1`.

🔴 **Y una quinta forma que el parser no sabe leer:**
[`dungnotnull/pet-farm-biosafety-monitor-agent-skill`](https://github.com/dungnotnull/pet-farm-biosafety-monitor-agent-skill)
declara `license = { file = "LICENSE" }` — **el manifiesto APUNTA a un fichero en vez de declarar un
id**, y el parser devolvió la palabra literal `LICENSE` como si fuera una licencia llamada así
(`171-D3`, familia de las filas-cabecera que esta KB arrastra desde hace pasadas).

### 🔴 `171-D4` — 20 «contradicciones internas» que no lo son, y por qué el recuento está mal planteado

El mismo barrido encontró **20 slugs con dos o más licencias registradas dentro de esta KB**. Abiertos
los dos más llamativos, **ninguno es una contradicción**:

- [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) — `AGPL-3.0` **y** `Apache-2.0`. Pero
  `agents/top.md:1102` **documenta la corrección**: *«el README de esta propia KB afirmaba AGPL-3.0;
  `license.txt` (11.358 B) es Apache-2.0 íntegro»*. **Los dos valores son un ANTES y un DESPUÉS.**
- [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) — `Apache-2.0`,
  `GPL-3.0` **y** `LGPL-3.0`. Pero la raíz envía **`LICENSE` (GPL-3.0) + `LICENSE.LESSER` (LGPL-3.0)
  + `NOTICE.md`**, y la KB ya resolvió *«`LGPL-3.0` CONFIRMADA»*. **Los tres valores son una
  cardinalidad real de ficheros, ya resuelta.**

🔑 **En un corpus APPEND-ONLY, que la KB «diga dos cosas» es el estado NORMAL, no el estado de error:
un valor corregido y su corrección conviven por diseño. Sólo el ÚLTIMO valor en orden de fichero es
la afirmación de la KB.** Contar valores distintos como contradicciones mide **historia**, no
conflicto. Familia de `89-D4` de `retail` (un recuento de contenido duplicado leído como doble conteo).

## Añadido 2027-01-01 (pasada 172) — **El stack de datos de transporte de la UE NO es permisivo: son 10 repos bajo EUPL-1.2, y es una decisión de arquitectura, no de preferencia**

> **Serie de ruido #307.** Hallazgo lateral del barrido de concesiones de `172-P1`, y el más útil
> para un encargo EMEA. Diez repositorios del corpus publican un fichero de ~13,8 kB cuya primera
> línea es **`EUROPEAN UNION PUBLIC LICENCE v. 1.2`**. El detector de familias los marcó como
> `AGPL LGPL GPL CC EPL` **porque el apéndice de la EUPL LISTA sus licencias compatibles** — cinco
> nombres, una sola concesión (`172-D1`).

| Repo | ★ | `pushed_at` | Qué es |
|---|---|---|---|
| [`entur/netex-gtfs-converter-java`](https://github.com/entur/netex-gtfs-converter-java) | — | — | Conversor **NeTEx ⇄ GTFS** de **Entur**, la autoridad noruega de datos de transporte público |
| [`cefriel/convergo`](https://github.com/cefriel/convergo) | 3 | **2025-10-23** | Conversor **GTFS/GTFS-RT → NeTEx/SIRI** |
| [`Spillgebees/Transmodel`](https://github.com/Spillgebees/Transmodel) | 3 | **2026-12-03** | Implementación de **Transmodel**, el modelo de datos de referencia del transporte público europeo |
| [`SEMICeu/sdep`](https://github.com/SEMICeu/sdep) | 7 | **2026-12-30** | **Single Digital Entry Point** de la Comisión Europea |
| [`eu-digital-identity-wallet/eudi-app-android-wallet-ui`](https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui) | — | — | **Cartera de Identidad Digital de la UE** — la base de la credencial de viaje digital |
| [`datex2-tools/datex2-xml2json`](https://github.com/datex2-tools/datex2-xml2json) | — | — | **DATEX II**, el estándar europeo de datos de tráfico por carretera |
| [`cre8/eudi-pcaf`](https://github.com/cre8/eudi-pcaf) · [`es-ine/mcp`](https://github.com/es-ine/mcp) · [`edutap-eu/edutap.wallet_apple`](https://github.com/edutap-eu/edutap.wallet_apple) · [`tyclipso/dac7_reporter`](https://github.com/tyclipso/dac7_reporter) | — | — | Identidad, estadística oficial, *wallet* y reporte fiscal DAC7 |

🔴 **La EUPL-1.2 es COPYLEFT.** Su artículo 5 obliga a distribuir las obras derivadas bajo la propia
EUPL o una de las licencias compatibles de su apéndice (GPL, AGPL, LGPL, EPL, MPL, CeCILL, OSL…).
**No es un Apache-2.0 con acento europeo.** Para un encargo esto significa:

- **Usar como servicio externo / convertidor fuera del producto: sin problema.**
- **Derivar el producto del código: obliga**, y la licencia compatible que se elija arrastra su
  propio alcance — si se escoge AGPL, el alcance llega **al uso en red**.
- ⇒ **Misma decisión de arquitectura que `opensourceBIM/BIMserver` (AGPL) en el plano IFC: aislar
  por proceso o consumir como servicio, no enlazar.**

🔑 **Y el dato de encuadre: el campo `license` de la API acertó EUPL-1.2 en los diez.** Esta KB lleva
varias pasadas mostrando que ese campo miente (`NOASSERTION` sobre MIT limpios, `Apache-2.0` sobre
un árbol con BUSL dentro). **Acierta cuando el fichero es un texto canónico intacto y falla cuando
la concesión está compuesta o acotada** — que es exactamente cuando hace falta.

### El segundo Odoo del vertical: **QUINTA pasada sin encontrarlo, y ahora con el barrido hecho**

Consulta obligatoria `open source platform travel ERP CRM MIT Apache`, re-ejecutada:

| Candidato | Licencia | ¿Sirve de base permisiva? |
|---|---|---|
| **Icaro** (app de agencia de viajes y turoperador, SourceForge) | **GPLv2** | ❌ copyleft, y **no está en GitHub** |
| **PHPTRAVELS** | núcleo libre + **licencia comercial** para el *self-hosted* Pro | ❌ no es open source para producto |
| **Travilo** (SourceForge) | **no declarada en la ficha** | ❌ sin concesión legible |
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | **Apache-2.0** | ⚠️ **lo más cercano**, pero es un framework ERP **genérico**, sin dominio de viaje 🔴 **ARCHIVADO 2020-04-27 (805★, `pushed_at` leído)** → sucesor activo [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) (**Apache-2.0 leída del fichero**, 11.906 B, 1.195★, push **2026-12-31**). ⚠️ **NO es un renombre y no se anota como «trasladado»:** `apache/ofbiz` **sigue resolviendo** (`ls-remote` HEAD `3f276d51`) y el **cuerpo difiere** (README 20.509 B `6009f6a5…` vs 35.374 B `905d5d7b…`; LICENSE 13.759 B `67f568ad…` vs 11.906 B `cbac9a0f…`) — es **ESCISIÓN**, la clase que halló la 165 (p174). |
| [`frappe/erpnext`](https://github.com/frappe/erpnext) | **GPL-3.0** | ❌ copyleft |
| [`twentyhq/twenty`](https://github.com/twentyhq/twenty) | **BSL-1.1** | ❌ **no es una licencia aprobada por la OSI** |

⇒ **No existe un ERP/CRM de viaje bajo MIT/Apache/BSD.** Cinco pasadas consecutivas con el mismo
resultado y el mismo barrido. 🔑 **Esto ya no es un hueco de búsqueda: es una propiedad del
vertical, y conviene tratarla como tal en una propuesta.** La ruta realista sigue siendo la que la
170 dejó escrita: **tomar el CONTRATO del PMS dominante** y construir encima, no buscar un Odoo
hotelero que no existe.

### Celda arreglada en este fichero (`172-P2`)

`verticals/solutions.md:2441` — [`sensepraxis/fangmanle-ai-native-pms`](https://github.com/sensepraxis/fangmanle-ai-native-pms):
decía `✅ Apache-2.0`, dice ahora ⚠️ **`Apache-2.0` sólo fuera de `src/commercial/`, `BUSL-1.1`
dentro hasta 2030-10-04**, con la marca y la fecha **dentro de la celda**.

## Añadido 2027-01-01 (pasada 173) — **La consulta de plataformas verticales devuelve, por quinta pasada, ningún segundo Odoo; y el ERP genérico que esta KB sí recomienda estaba apuntado al espejo retirado**

> **Serie de ruido #315.** `open source platform travel ERP CRM MIT Apache` se ejecutó otra vez.
> **Resultado: ninguna plataforma vertical de travel bajo MIT o Apache-2.0 que esta KB no tuviera.**
> Lo que la consulta sí produjo es una corrección sobre la recomendación existente.

### Lo que devolvió la consulta, con su concesión real

| Candidato | Concesión | ¿Vertical de travel? | Veredicto |
|---|---|---|---|
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (leída, 11.906 B) | No — framework de negocio genérico | **Sirve, y es el slug que hay que citar** (ver abajo) |
| [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** | No — ERP genérico | Copyleft fuerte: descartado para producto propietario |
| iCaro (SourceForge) | **GPL-2.0** | Sí — gestión de viajes | Copyleft fuerte; además no está en GitHub |
| Travilo (SourceForge) | **sin concesión localizable** | Sí — booking, ticketing, visados, CRM | **No publicable como recomendación**: sin licencia no hay permiso |
| PHPTravels | páginas de marketing que nombran *«MIT, GPL, Apache-2.0»* sin producto ni fichero | Sí | 🔴 **No es una concesión: es una lista de palabras.** Descartado |

**Cinco filas reales. Ninguna de ejemplo. Y ninguna es un segundo Odoo.**

🔴 **El patrón que ya lleva cinco pasadas:** el vertical de travel **no tiene** una plataforma
open source permisiva de clase Odoo/OpenMRS/Moodle. Lo que hay es **(a)** PMS hotelero permisivo
(Kamra PMS Apache-2.0, HAIP Apache-2.0, ambos ya en la tabla principal), **(b)** el core OSL-3.0
de QloApps con módulos AFL-3.0, y **(c)** un ERP **genérico** al que se le monta travel encima.
**Eso último es la recomendación real, y es donde estaba el error de slug.**

### 🔴 La corrección: `apache/ofbiz` → `apache/ofbiz-framework`

Esta KB cita **`apache/ofbiz` 148 veces** (recuento con frontera de palabra) y
**`apache/ofbiz-framework` 91**. Medido esta pasada:

- `apache/ofbiz` — 805★, **último push 2020-04-27**, ≈ **80 meses**. Espejo retirado.
- `apache/ofbiz-framework` — **1.195★**, **último push 2026-12-31**, Apache-2.0 leída del fichero.

**Los dos existen, los dos son Apache-2.0 y los dos son de la ASF**, así que los controles de
existencia, dueño y concesión dan verde en ambos. **La recomendación dominante de esta KB, 148 a
91, apunta al muerto.** Para un back-office de agencia o tour operador sobre OFBiz, el slug es
**`apache/ofbiz-framework`**.

### Y el contraste que vale la pena registrar

**Odoo sigue siendo la respuesta correcta para este hueco** —
[odoo/odoo](https://github.com/odoo/odoo), **LGPL-3.0** leída del `LICENSE` (GitHub reporta
`NOASSERTION`), y **LGPL-3.0 permite módulos propietarios**, que es el dato más útil y peor
reportado de todo este espacio. OFBiz es la alternativa **Apache-2.0** cuando el copyleft débil
de la LGPL no se acepta; pero **sólo apuntando al repositorio vivo**.

## Añadido 2027-01-01 (pasada 174) — **Las dos únicas filas que recomendaban un ERP muerto ya llevan marca, y la capa de venta ferroviaria permisiva estaba publicada aquí desde antes**

> **Serie de ruido #323.**

### Lo tocado en este fichero, con número de línea

| Línea | Antes | Ahora |
|---|---|---|
| `6860` | **Apache OFBiz** presentado como base con anexo de licencias, **sin marca de estado** | + 🔴 **ARCHIVADO 2020-04-27 (805★) → sucesor activo `apache/ofbiz-framework`** (Apache-2.0 **leída**, 11.906 B, 1.195★, push **2026-12-31**), con la nota de que **no es renombre sino escisión** |
| `7526` | *«⚠️ lo más cercano, pero es un framework ERP genérico»*, **sin marca de estado** | idem |

**Son 2 de 2.** No hay una tercera fila en este fichero que recomiende el slug muerto: las otras 17
coincidencias son **registros de medición** (bytes de licencia, recuentos de citas, veredictos de
canal) o **prosa de hallazgo**, y reescribirlas habría falsificado una medición. Ver la
descomposición completa en `repos/foundations.md`.

### 🔑 La capa que esta KB ya tenía y `intel/market.md` declaraba inexistente

La fila de `verticals/solutions.md:2670` —publicada antes de esta pasada— dice, en la capa
**«Venta y lugares»**:

| Capa | Plataforma | Licencia (leída) | ★ | Qué aporta |
|---|---|---|---|---|
| Venta y lugares | [`mainmatter/reStations`](https://github.com/mainmatter/reStations) | **Apache-2.0** | **8** | **La única implementación OSDM que existe** |

**OSDM** es el *Open Sales and Distribution Model* de la **UIC** (**Apache-2.0**, citado en
`compose/patterns.md:14066`): la norma ferroviaria de **venta y distribución**. Mientras tanto
`intel/market.md` le decía a una propuesta de North America que **«no existe open source que lo haga
en ninguna región del mundo»**.

⚠️ **El matiz que hay que llevar a la propuesta, y es el verdadero valor de la corrección:** que
exista **no** significa que esté maduro. **8★ y una sola implementación** es, exactamente, **el
tamaño del hueco** — y es un argumento mucho más fuerte que un «no existe» que el cliente puede
refutar con una búsqueda de treinta segundos. **Vender el tamaño medido, no la ausencia.**

---

## Pasada 175 (2027-01-01) — **cero plataformas nuevas, y el renombre de QloApps queda verificado por cuatro canales**

> **Serie de ruido #331.** La consulta obligada `open source platform travel ERP CRM MIT Apache` se
> corrió entera. **Devolvió cero plataformas nuevas de travel.** Lo que devolvió, y se escribe porque
> un hueco informado es información:
>
> - **Ninguna plataforma ERP/CRM específica de travel con licencia permisiva.** Lo vertical que
>   aparece es **copyleft o sin licencia declarada**: `ICARO` (agencias y turoperadores) es **GPLv2**
>   — copyleft, no permisiva — y `Travilo` y `TravelCRM` **no publican licencia en la ficha**.
>   `PHPTravels` menciona MIT, GPL y Apache-2.0 **en genérico, sin decir cuál aplica a su producto**:
>   por `Patrón 279` eso **no concede nada**.
> - **Lo permisivo sigue siendo horizontal y ya está en este fichero:** `krayin/laravel-crm` (MIT) y
>   `hcengineering/platform` / Huly (Apache-2.0) — **los dos ya en el censo, en 8 ficheros cada uno** —
>   y `apache/ofbiz` (Apache-2.0). **Ninguno es de travel; la capa de reserva y proveedores hay que
>   ponerla encima.**
> - ⇒ **Sin cambios en la lectura que esta KB sostiene desde la 123:** en este vertical *lo grande es
>   copyleft y lo permisivo es infraestructura*. **Cuarta pasada consecutiva sin un contraejemplo.**

### ✅ `webkul/hotelcommerce → Qloapps/QloApps`: renombre REAL, verificado hoy por cuatro canales

La fila de **QloApps** de este fichero se apoya en esa flecha. Medida esta pasada (`175-P5`):

| canal | resultado |
|---|---|
| `ls-remote HEAD` en los dos extremos | **los dos responden** |
| rama por defecto, resuelta con `--symref` | **`develop`** en los dos (no `main`) |
| `README@develop`, bytes y hash | **5.314 B / `c54057355885` en AMBOS — idéntico** |
| `search/repositories` (`repo:`) | `webkul/hotelcommerce` **fuera del índice (422)**, `Qloapps/QloApps` **dentro** |

⇒ **Mismo repositorio, nombre nuevo.** La fila de QloApps puede seguir citándose, **con el slug
`Qloapps/QloApps`**.

🔴 **Lo que este renombre NO toca, y conviene decirlo junto a la fila:** la medición de la pasada 123
sigue en pie — de los **61 módulos** de QloApps, los **24** que contienen la funcionalidad hotelera,
**incluido el motor de reserva `hotelreservationsystem`**, traen **EULA comercial de Webkul Software
Pvt. Ltd.** que **prohíbe obras derivadas**. **Un renombre verificado no mueve ni un byte de esa
restricción**, y la recomendación permisiva del vertical sigue siendo
[`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) (Apache-2.0 leída del fichero).

## Añadido 2027-01-01 (pasada 176) — **Sexta pasada sin un segundo Odoo, y esta vez la consulta devolvió el motivo: lo que el mercado llama «travel ERP open source» es marketing de proveedor o copyleft fuerte**

> **Serie de ruido #339.** La consulta obligada de plataformas verticales
> (`open source platform travel ERP CRM MIT Apache`) se corrió igual. **Cero plataformas nuevas
> publicables** — y el reparto de por qué, que las cinco pasadas anteriores no habían escrito.

| Candidato devuelto | Qué es | Licencia | Por qué no entra |
|---|---|---|---|
| **Apache OFBiz** | Framework de aplicaciones de negocio | **Apache-2.0** ✅ | **Ya está en esta KB.** No es travel: hay que construir los flujos del vertical encima |
| **ERPNext** | ERP generalista | **GPL-3.0** | Copyleft fuerte: contamina el producto derivado |
| **ICARO** | Gestión para agencias y turoperadores (reservas, pagos, documentación, proveedores) | **GPL-2.0** | Copyleft, y vive en SourceForge, no en GitHub |
| **TravelCRM** | CRM en Python/Pyramid para agencias | **no declarada en la fuente** | Sin concesión verificable desde la ficha de PyPI |
| **PHPTravels** | Producto comercial de travel CRM/booking | **«MIT, GPL, Apache-2.0 y similares»** según su propio sitio | 🔴 **Marketing de proveedor.** Una página que enumera cuatro licencias a la vez no declara ninguna |

🔑 **El hallazgo no es «no hay nada»: es que la categoría «travel ERP open source» está ocupada
por dos cosas distintas que se presentan igual** — copyleft real y verificable (ICARO, ERPNext) y
producto comercial que usa la palabra «open source» como reclamo (PHPTravels). **Para un
compromiso de estudio, el primero es una decisión de arquitectura y el segundo es una
negociación comercial.**

⇒ **La recomendación del vertical no cambia**: **QloApps** (OSL-3.0 el core, **AFL-3.0 los
módulos** — la extensión propietaria va en un módulo) sigue siendo el punto de partida maduro, y
**OFBiz (Apache-2.0)** el suelo permisivo cuando el cliente no acepta copyleft de ninguna clase.

📌 **Nota de higiene sobre este fichero:** `Gribadan/RentTools`, citado aquí y en
`repos/foundations.md`, es el **nombre viejo** de `Gribadan/RentTools.io`, y esta KB lo escribe
con dos cajas distintas (`Gribadan/RentTools` y `gribadan/renttools`). Ver `176-D7`.

## 2027-01-01 — pasada 177: la recomendación del vertical no cambia, y por primera vez se dice qué la haría cambiar

> **Serie de ruido #347.** La consulta obligada `open source platform travel ERP CRM MIT Apache`
> volvió a **no devolver ninguna plataforma vertical de travel bajo MIT o Apache-2.0**. Es una
> **ausencia estructural, no un fallo de canal**, y conviene escribirla como tal.

**Lo que devolvió la consulta, clasificado por lo que es:**

| Resultado | Qué es realmente | ¿Sirve de partida vertical? |
|---|---|---|
| **Apache OFBiz** (Apache-2.0) | Framework de aplicaciones de negocio **archivado hace 6,7 años** (`165`) | **Suelo permisivo, sí — pero archivado** |
| **Huly Platform** (Apache-2.0), **Krayin CRM** (MIT) | CRM/ERP **genéricos**, sin dominio de viaje | **No** — son base horizontal |
| **ERPNext** (GPL-3.0), **Odoo** | ERP generalistas, copyleft o licencia dual | Sólo si el cliente acepta copyleft |
| **ICARO** (GPLv2) | Gestión de viaje real, **copyleft fuerte** | Sí, con la conversación de licencia |
| **`travelcrm`** (PyPI, Pyramid) | CRM de agencia de viaje — **licencia no declarada en la ficha** | **Sin verificar ⇒ sin fila** |
| **PHPTravels** | **Producto comercial** que usa «open source» como reclamo | **No** |

⇒ **La recomendación se mantiene, sin novedad y sin maquillaje:** **QloApps** (núcleo **OSL-3.0**,
**módulos AFL-3.0** — la extensión propietaria va en un módulo) como punto de partida maduro, y
**OFBiz (Apache-2.0)** como suelo permisivo cuando el cliente no acepta copyleft de ninguna clase,
**con su archivado declarado por delante, no como letra pequeña**.

### 📌 Dato nuevo y verificado sobre QloApps: el límite está en el MÓDULO, y ahora tiene precio

El `README` de `Qloapps/QloApps` dice literal que *«los módulos de autoría de Webkul llevan su
licencia aplicable»* — es decir, **el núcleo OSL-3.0 no cubre el catálogo de módulos**. Esta
pasada le pone **cifra** a lo que eso significa en un proyecto:

- El conector **QloApps ↔ Odoo** es un **módulo de pago de Webkul: 300 USD/año por propiedad**.
- El **channel manager** del que depende: **30 USD/mes por propiedad**.
- En el lado Odoo el patrón se repite: el módulo hotelero de **Bizople es `OPL-1` (propietario)**;
  el de la **OCA (`vertical-hotel`) es LGPL-3.0**.

🔑 **Para un compromiso de estudio esto convierte una pregunta de arquitectura en una de coste
recurrente por unidad.** Un piloto de 1 hotel y uno de 200 hoteles **no tienen la misma licencia
efectiva aunque partan del mismo núcleo OSL-3.0**: el segundo paga 300 USD × 200/año sólo por el
conector. ⇒ **La pregunta correcta en la reunión de arranque no es «¿es open source?» sino
«¿cuántas propiedades, y qué módulos?»** — y es exactamente lo que `Patrón 417` anticipaba al
separar el núcleo de sus módulos, ahora con números en vez de con advertencia.

⚠️ **Lo que NO se pudo verificar y por eso no se publica como dato:** no hay fuente de una
**release de QloApps u Odoo fechada en 2026 o 2027**; las páginas de módulo consultadas son
**`apps.odoo.com` y fichas de revendedor**, no notas de versión. **El precio procede de la ficha
del módulo, no de un contrato.** Antes de comprometer coste con un cliente, pedir la ficha vigente.

---

## 2027-01-01 — pasada 178: **séptima pasada sin plataforma nueva, y esta vez el motivo no es el mercado: es que el candidato ya tenía fila en otro fichero**

> **Serie de ruido #355.** Cero plataformas nuevas. **La recomendación del vertical NO cambia:**
> **Kamra PMS** (Apache-2.0) para un piloto de PMS agentic; **QloApps** si pesa la madurez;
> **Odoo** (LGPL-3.0) para el back-office de agencia.

**El candidato de esta pasada y por qué no entra.** `TelivityAI/otaip` (OTAIP, *Open Travel AI
Platform*) es, sobre el papel, exactamente lo que este fichero busca: **Apache-2.0 verificado del
fichero** (`LICENSE`, **11.357 B**, `main` y `master`), el ciclo completo de reserva aérea y hotelera
—*search, pricing, booking, ticketing, exchange, refund* y liquidación **BSP/ARC**— modelado como
agentes tipados, **con MCP server propio**. **No entra porque ya está publicado en esta KB**, con
fila en **`agents/top.md:55`**, **`:6147`** y **`:6533`**, y **ya está citado en este mismo fichero**
(`:45`) como uno de los que *«ya traen el suyo»*.

🔴 **Y la cautela que esta KB ya había comprado, re-confirmada:** `agents/top.md:344` mide la
inflación de estrellas del proveedor — *«OTAIP ~400★ → ~460★ → ~550★»* en su material frente a
**47★ reales**, **~12× inflado**. El artículo que lo surfaceó esta pasada es **del propio proveedor**
y dice **70 agentes** donde su README dice **77**. **Se cita el README; el material de proveedor se
marca como tal.** ⇒ **No es una plataforma nueva: es la misma plataforma contada otra vez.**

### Qué haría cambiar la recomendación (cuarta pasada que se escribe, y sigue sin cumplirse)

1. **Que Kamra PMS pierda el push diario** o vuelva a relicenciarse. *(Se vigila; sin cambio.)*
2. **Que aparezca un ERP de travel permisivo de verdad.** **No apareció**, y la consulta obligada
   `open source platform travel ERP CRM MIT Apache` devolvió, por séptima vez, **o marketing de
   proveedor o copyleft fuerte**: **ICARO** (GPL-2.0), **ERPNext** (GPL-3.0), **TravelCRM** (licencia
   no declarada en la fuente), y las páginas de PHPTRAVELS, que **listan un nivel comercial junto al
   abierto**. 🔑 **El hueco «no hay ERP de travel permisivo» se confirma por séptima pasada
   consecutiva; se escribe en lugar de dejarlo en blanco.**
3. 🆕 **Que la lectura de licencia de una plataforma se haga por el canal de SU ecosistema.** Lo que
   esta pasada aprendió con `ipea/gtfstools` aplica aquí: **un paquete de R declara en `DESCRIPTION`,
   no en `LICENSE`**. Para este fichero eso significa que **cualquier plataforma en R, Python
   (`pyproject.toml`), Node (`package.json`) o PHP (`composer.json`) tiene un canal de declaración
   que esta KB no está leyendo**, y que `NOASSERTION` sobre ellas **no significa nada**.
   ⇒ `Patrón 421`, y **nominación 3 de la 179**.


## 2027-01-01 — pasada 179: **octava pasada sin plataforma nueva, y la consulta del vertical devolvió páginas de marketing; lo que sí se compra es el reparto de concesiones del banquillo, leído de fichero**

> **Serie de ruido #363.** Sobre sellado en `ad16f64` antes de la primera consulta.

**La consulta obligada del vertical** (`open source platform travel ERP CRM MIT Apache`) devolvió,
**medido**: páginas comerciales de `phptravels.com` que *enumeran* «MIT, GPL, Apache-2.0» como
reclamo, directorios de SourceForge y un PyPI (`travelcrm`) **sin licencia declarada en el
resultado**. 🔴 **Ni un solo candidato con concesión verificable que no estuviera ya en fila.**
**Es un hueco informado, no cobertura: la consulta se corrió y esto es lo que hay.**

### Lo que sí deja: el banquillo del vertical, con la concesión LEÍDA DEL FICHERO hoy

| Plataforma | Fichero de concesión | Bytes | Familia | ¿Puede Globant construir encima y facturar? |
|---|---|---|---|---|
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | `LICENSE`@`master` | 11.906 B | **Apache-2.0** | ✅ **Sí, sin condiciones de publicación.** No es de viaje: es el framework ERP genérico a medida |
| [`odoo/odoo`](https://github.com/odoo/odoo) | `LICENSE`@`master` | 43.529 B | **LGPL-3.0** (*«Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE»*) | ⚠️ **Sí, con disciplina de enlace**: el módulo propio puede quedarse cerrado, la modificación del núcleo no |
| [`frappe/erpnext`](https://github.com/frappe/erpnext) | 🔴 **`license.txt`**@`master` (**minúsculas**) | 34.916 B | **GPL-3.0** | ⚠️ Copyleft fuerte |
| [`EspoCRM/espocrm`](https://github.com/EspoCRM/espocrm) | `LICENSE.txt`@`master` | 34.522 B | **AGPL-3.0** | 🔴 **SaaS obliga a publicar el fuente.** Es el CRM que más se propone y el de peor encaje |
| [`ledgersmb/LedgerSMB`](https://github.com/ledgersmb/LedgerSMB) | `LICENSE`@`master` | 12.339 B | **GPL** | ⚠️ Copyleft fuerte |

🔴 **Y la grafía vuelve a morder, novena vez en esta flota:** `frappe/erpnext` sirve **`license.txt`
en minúsculas** y `EspoCRM/espocrm` sirve **`LICENSE.txt`**. **Una sonda a `LICENSE` devuelve `404`
en los dos y los dejaría publicados como «sin concesión».** `apache/ofbiz-framework`, `odoo/odoo` y
`ledgersmb/LedgerSMB` sí responden a `LICENSE`. ⇒ **Sondear la grafía SIEMPRE; un `404` de una sola
grafía no es una ausencia.**

🔑 **Lectura para una propuesta, y no ha cambiado en ocho pasadas: el vertical de viaje NO tiene
plataforma permisiva propia.** Lo permisivo es **horizontal** (`apache/ofbiz-framework`) y hay que
vestirlo de viaje; lo que ya es de viaje es **copyleft** o **no tiene concesión**.
⚠️ **Nuevo esta pasada, y es un riesgo de pliego:** el peligro ya no es sólo el copyleft, es el
**NO COMERCIAL** escondido en un `NOASSERTION` — dos de las nueve concesiones recuperadas hoy
(`PolyForm-Noncommercial-1.0.0`, `CC BY-NC 4.0`) **prohíben facturar**, y el censo las tenía como
«se desconoce». **Antes de meter una pieza en una propuesta, resolver su `NOASSERTION`, no
heredarlo.** ⇒ `Receta P179-3`.

### 🔴 Límite de canal declarado, y hoy queda NOMBRADO

`https://github.com/{slug}` (HTML) devuelve **HTTP 403** en este entorno para **los cinco** slugs de
la tabla. **Lo que sí responde es `raw.githubusercontent.com` (200) y `git ls-remote`.**
**Toda la tabla de arriba se verificó por esos dos canales**, no por la página del repositorio.

## 2027-01-01 — pasada 180: **novena pasada sin plataforma vertical nueva, y la consulta devolvió UN NOMBRE QUE NO EXISTE; lo que sí entra son dos plataformas del censo con concesión LEÍDA hoy**

> **Serie de ruido #371.** Sobre sellado en `9ceea7a`, commit propio anterior al de contenido.

### Lo que devolvió la consulta del vertical, con su concesión real

La consulta obligada (`open source platform travel ERP CRM MIT Apache`) devolvió, por novena pasada,
**marketing de proveedor o copyleft fuerte** — exactamente lo que midieron la 176, la 178 y la 179:

| Nombre devuelto | Qué es | Concesión | ¿Entra? |
|---|---|---|---|
| 🔴 **PHPTRAVELS** | `phptravels.com` anuncia *«MIT, GPL, Apache-2.0 y similares»* | **`git ls-remote https://github.com/phptravels/phptravels` NO RESUELVE** | ⛔ **No existe el repositorio. Un folleto no es una concesión** |
| **Travilo** (SourceForge) | booking, ticketing, finanzas, B2B, CRM | **sin licencia declarada en la ficha** | ⛔ no verificable |
| **Icaro** (SourceForge) | agencia de viajes y tour operador | **GPLv2** | ⛔ copyleft fuerte |
| **ERPNext** | ERP/CRM general | **GPL-3.0** | ⛔ copyleft fuerte |
| **Odoo** | ERP/CRM general | par `AGPL-3.0`/`LGPL-3.0` (ya en **27 celdas** de esta KB) | ✅ ya publicado |

🔑 **Novena pasada sin un segundo Odoo, y esta vez el canal no devolvió «nada»: devolvió un 404
presentado como producto con tres licencias permisivas.** ⇒ La advertencia de la 179 (*«el vertical
devuelve páginas de marketing»*) se endurece: **ahora devuelve páginas de marketing DE REPOSITORIOS
INEXISTENTES.** ⇒ `Patrón 437`.

### 🥇 Lo que sí entra: dos plataformas del censo, con la concesión leída del manifiesto HOY (`180-P4`)

| Plataforma | Repo | Manifiesto (bytes) | Concesión LEÍDA | Para qué sirve en un encargo |
|---|---|---|---|---|
| **Open Source Point of Sale** | [`opensourcepos/opensourcepos`](https://github.com/opensourcepos/opensourcepos) | `package.json` **2.843 B** y `composer.json` **2.705 B** | **MIT** en **los dos** | 🟢 TPV para la capa de punto de venta de hotel/restaurante. **Primer caso de esta KB con DOS manifiestos que CONCUERDAN** — hasta ahora sólo se habían medido discordancias |
| **OpenHIM** | [`jembi/openhim-core-js`](https://github.com/jembi/openhim-core-js) | `package.json` **4.286 B** | **MPL-2.0** | ⚠️ bus de interoperabilidad (salud). Copyleft **por fichero**: se puede enlazar desde código propietario, pero **cada fichero modificado queda MPL** |

### 🔴 Y una pieza del vertical que queda DESCARTADA por concesión, no por calidad

[`cotletdev/omio-api-mcp-server`](https://github.com/cotletdev/omio-api-mcp-server) — MCP sobre la API
de Omio, justo la capa de venta terrestre que esta KB viene pidiendo — declara **`Elastic-2.0`** en su
`pyproject.toml` (**1.157 B**, leído hoy). **Elastic-2.0 NO es open source**: prohíbe ofrecer el
producto como **servicio gestionado** a terceros. 🔑 **Para un entregable SaaS de AI Studios eso es una
exclusión, y el censo lo tenía como `NOASSERTION`, que se lee como «por averiguar» y no como
«prohibido».** ⇒ `Patrón 426` confirmado con un segundo caso, y ahora en el plano del vertical.

### Qué haría cambiar la recomendación (quinta pasada que se escribe, y sigue sin cumplirse)

Sin cambios: la recomendación del vertical sigue siendo **QloApps** (hotel) y **Odoo** (back-office),
y cambiaría si apareciera una plataforma de **gestión hotelera o de agencia** con **concesión
permisiva leída del fichero** y **push en los últimos 12 meses**. **Nueve pasadas preguntando, cero
candidatos.**

## 2027-01-01 — pasada 181: **décima pasada sin plataforma vertical nueva, y la consulta del vertical devolvió por segunda vez el dominio que vende la versión comercial del 404 de la 180**

> **Serie de ruido #379.** Fichero que **APILA AL FINAL**.

### La consulta obligada del vertical, corrida y reportada sin cota

`open source platform travel ERP CRM MIT Apache`. **Devolvió, otra vez, páginas de
`phptravels.com`** — el mismo dominio cuya supuesta pieza abierta (`phptravels/phptravels`) **la
pasada 180 midió como 404**. Lo demás del canal:

| candidato | licencia que declara la fuente | veredicto |
|---|---|---|
| **Icaro** (SourceForge) | **GPLv2** | ✅ real, pero **copyleft fuerte** y **no está en GitHub** ⇒ fuera del criterio de esta tabla |
| **Travilo** | no declarada en la fuente | ⚠️ sin concesión legible ⇒ no entra |
| **travelcrm** (PyPI) | no declarada en la fuente | ⚠️ sin concesión legible ⇒ no entra |
| **ERPNext** | **GPLv3** | ya en censo; copyleft |
| **EspoCRM**, **NocoBase** | permisiva / mixta | ya en censo; **no son de viaje** |

🔑 **Los cinco estaban ya en el censo y ninguno cumple las dos condiciones a la vez** (concesión
permisiva **y** ser una plataforma de viaje). **No se añade fila.**

### Qué haría cambiar la recomendación (sexta pasada que se escribe, y sigue sin cumplirse)

Sin cambios: **QloApps** (hotel) y **Odoo** (back-office). Cambiaría si apareciera una plataforma de
**gestión hotelera o de agencia** con **concesión permisiva leída del fichero** y **push en los
últimos 12 meses**. **Diez pasadas preguntando, cero candidatos.**

### 🔴 Lo que esta pasada sí aporta al vertical, y no viene del canal de descubrimiento

**Viene de leer concesiones** (`181-P4`), y cambia una decisión de arquitectura real:

- **`n8n-io/n8n`** —el orquestador que media receta de esta KB nombra como pegamento— declara
  **Sustainable Use License**, que **NO es open source**: restringe el uso a fines internos y prohíbe
  revender el producto como servicio. **Para un entregable de estudio, eso es una cláusula de
  contrato, no una nota al pie.**
- **`visa/trusted-agent-protocol`** —pieza del plano de **pago agentic**, que es justo donde va este
  vertical en 2027— **no trae concesión: trae un acuerdo de click** (*«By using, downloading, or
  installing this code, you agree to the terms and conditions contained in the Visa…»*, **398 B**).
  🔑 **Un acuerdo de click no se audita leyendo el repositorio: se audita leyendo el contrato que
  enlaza.** Se marca así y no como «licencia desconocida», que es lo que diría un clasificador.
- **Seis piezas bajo PolyForm Noncommercial 1.0.0** (ver `repos/foundations.md`). **PolyForm-NC
  prohíbe el uso comercial de forma explícita y moderna** — es más legible que una CC-BY-NC y
  **igual de incompatible** con un entregable facturable.

⇒ **Para el vertical, el hallazgo operativo de la pasada es que tres de las piezas que una receta
de esta KB daba por utilizables no lo son a título comercial, y ninguna de las tres lo dice en el
campo que un pipeline mira.**

## Añadido 2027-01-01 (pasada 182) — 🥇🥇 **Odoo vuelve a la lista de usables y `OpenTripPlanner` sale de «una licencia» para entrar en «tres»: las dos correcciones cambian lo que se puede facturar**

> **Serie de ruido #387.** Sobre sellado en `2b3e112`. Licencias **leídas del fichero**, no del badge
> ni del campo de API.

| Plataforma | Licencia publicada antes | **Licencia verificada hoy** | Qué cambia para un entregable |
|------------|--------------------------|------------------------------|-------------------------------|
| [odoo/odoo](https://github.com/odoo/odoo) | `GPL-3.0` según el clasificador sobre el cuerpo | ✅ **LGPL-3.0** (cabecera explícita) | 🟢 **Cambio grande:** LGPL permite **enlazar** un módulo propietario; la GPL-3.0 no. Odoo CE **sí** sirve de base ERP para un entregable con capa cerrada encima |
| [OpenTripPlanner/OpenTripPlanner](https://github.com/OpenTripPlanner/OpenTripPlanner) | `LGPL` | ⚠️ **MULTI: LGPL-3.0 + Apache-2.0 + LGPL-2.1 en el mismo fichero** | 🟡 **Hay que leer POR COMPONENTE antes de prometer nada.** Un único veredicto sobre este repo es falso cualquiera que sea |
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | `MPL-2.0` | ✅ **MPL-2.0** (confirmada en cabecera) | 🟢 Sin cambio: copyleft **por fichero**, compatible con entregable mixto |
| [entur/osm-to-netex](https://github.com/entur/osm-to-netex) | `EUPL` | ✅ **EUPL-1.2** (confirmada) | 🟢 Sin cambio. **El `AGPL` que un clasificador ve aquí es el apéndice de compatibilidad**, no la concesión |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | `UNKNOWN` | 🔴 **Sustainable Use License** (fuente-disponible) | 🔴 **No facturable sin acuerdo.** Estaba en la casilla «desconocida», que es la que un comercial lee como «probablemente sí» |
| [swlines/CIFReader](https://github.com/swlines/CIFReader) | `UNKNOWN` | ⚠️ **GPL-3.0 salvo ficheros listados**; las excepciones (`locations/allStations.csv`, `locations/associations.csv`) son **CC BY-SA 3.0** | 🟡 Usable con **atribución obligatoria** en los dos CSV |

🔑 **El patrón comercial de la pasada:** de las seis, **la única que mejora la posición de Globant es
`odoo/odoo`**, y mejoró **porque se dejó de creer al clasificador y se leyó la cabecera**. Las otras
cinco o no se mueven o empeoran. **Una auditoría de licencias honesta no produce buenas noticias de
media; produce noticias correctas.**

🔴 **Y el recuento que un estudio debe llevar encima:** **9 de los 88 repositorios con concesión leída
(10,2 %) PROHÍBEN el uso comercial** — 5 × PolyForm-NC, más Elastic 2.0, n8n SUL,
«Source-Available License 1.0» y un carve-out comercial explícito. **Ninguno de los nueve lo dice en
el campo que un pipeline mira.**

## Pasada 183 (2027-01-01) — las plataformas verticales no cambian, y la que cambia es la FORMA de la celda

> **Serie de ruido #395.** Fichero que **APILA AL FINAL**.

**Sin filas nuevas.** La consulta mandada de plataformas verticales
(`open source platform travel ERP CRM MIT Apache hospitality PMS`) devolvió **cuatro candidatas y las
cuatro ya están en censo**: **QloApps** (680 apariciones en esta KB), **HAIP** (214), **Minical** (97),
**Hoteldruid** (60). **12.ª saturación del canal.** Y el propio resultado trae el aviso que esta KB
lleva pasadas publicando: una página de proveedor (*PHPTravels*) **se anuncia como open source y a
renglón seguido admite que su licencia no es pública** ⇒ `Patrón 277` sigue vigente.

### Lo que sí cambia: `verticals/solutions.md` admite `{familia, ámbito}`

`183-P5` añade el segundo campo también aquí, porque **una plataforma vertical es justo donde el
ámbito muerde**: el núcleo y los módulos rara vez llevan la misma concesión.

| Plataforma | `familia` | **`ámbito`** | Consecuencia para el estudio |
|---|---|---|---|
| **QloApps** | núcleo **OSL-3.0**, módulos **AFL-3.0** | **núcleo vs módulo** | ya catalogado en esta KB (*«QloApps se extiende con un módulo (AFL-3.0)»*). **Dos familias, dos ámbitos, y el channel manager no es ninguna de las dos: es un SERVICIO** |
| **HAIP** | **Apache-2.0** *(declarada en el directorio de origen, no leída del fichero por esta pasada)* | **repositorio completo** | ámbito único aparente; **celda marcada como no verificada por mí** |
| **HotelDruid** (`digital-druid/hoteldruid`) | **AGPL-3.0** | **repositorio completo** | 🔴 Copyleft de red sobre un PMS **servido por red**. ⚠️ **Esta KB tiene una discrepancia secundaria declarada `AGPL-3.0` frente a `GPL`, marcada NO MEDIDA, y sigue sin medirse**: no se cierra aquí |
| **Minical** | — | — | 🔴 **celda ABIERTA**: esta KB no publica licencia de Minical y esta pasada no la leyó. **No se rellena** |

🔑 **La regla que deja la pasada para este fichero:** una celda de licencia de plataforma vertical
**sin ámbito** es una afirmación sobre el núcleo presentada como afirmación sobre el producto. Es el
mismo defecto que `Patrón 449` encontró en las filas de agentes, **y aquí sale más caro**, porque lo
que un cliente despliega es el producto con sus módulos, no el núcleo pelado.

## Pasada 184 (2027-01-02) — **11.ª pasada sin plataforma vertical nueva, y las dos plataformas que SÍ se mueven lo hacen en direcciones opuestas: `openmrs` se confirma y `osm-to-netex` pierde su ✅**

> **Serie de ruido #403.** Sobre sellado en `e80ad9c` antes de la primera consulta.
> La consulta mandada del vertical (`open source platform travel ERP CRM MIT Apache`) devolvió, por
> **tercera pasada consecutiva**, **páginas de marketing de `phptravels.com`** — el dominio que vende
> la versión comercial del **404** que la 180 midió (`phptravels/phptravels` **no resuelve**). **Se
> escribe el cero.** Lo demás que devolvió (Odoo, ERPNext, iCaro) **ya está en esta KB** o es
> **copyleft GPL**, no la lista MIT/Apache que la consulta pedía.

### Lo que cambia, leído de `pom.xml` (`184-P5`)

| Plataforma | Cómo estaba | **Cómo queda** | Qué cambia para un entregable |
|---|---|---|---|
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | ⚠️ `MPL-2.0` + apéndice de responsabilidad clínica (hallado por **diferencia de bytes**: 18.199 vs 16.726 canónicos) | ✅ **`MPL-2.0 with Healthcare Disclaimer`, CONFIRMADO en palabras por el manifiesto** | 🟢 **Sube la confianza, no cambia la obligación.** Copyleft por fichero + descargo clínico explícito. **El descargo no es una restricción de licencia: es una limitación de responsabilidad.** Usable |
| [entur/osm-to-netex](https://github.com/entur/osm-to-netex) | ✅ `EUPL-1.2` *(confirmada, pasada 182)* | ⚠️ **`EUPL-1.2 WITH MODIFICATIONS`** según su propio `pom.xml` | 🔴 **Baja de ✅ a ⚠️.** Una EUPL modificada **no es la EUPL**: su cláusula de compatibilidad es lo que permite combinarla, y modificarla puede romper eso. **No prometer esta pieza hasta diffear el cuerpo** |

🔑 **Las dos se midieron con el MISMO comando, en la MISMA tanda, y una sube y la otra baja.** Es el
resultado que más veces ha dado esta KB y el que menos se espera: **una auditoría honesta no produce
buenas noticias de forma sistemática, y tampoco malas.**

### Lo que NO se toca, y por qué importa para el vertical

`184-P1` medía si las celdas de este fichero debían re-escribirse con el brazo E. **Para
`verticals/solutions.md` la respuesta es NO en 13 celdas de 14:** el brazo emite `LGPL` donde este
fichero publica `LGPL-3.0` para **`odoo/odoo`** (8 celdas) y **`opentripplanner/OpenTripPlanner`**
(5 celdas). 🔴 **Y aquí la degradación no sería cosmética: `LGPL` sin versión no dice si se puede
ENLAZAR un módulo propietario, que es la única pregunta que un estudio le hace a Odoo.** La versión
es la parte facturable del dato.

**Se anota, en cambio, el ámbito de tres filas** (`openimis/openimis-dist_dkr` → `ACUERDO-CLICK` por
la cláusula de ley y foro; `w3c/baggage` → `MULTI`, W3C-SDL para *reports* y BSD-3 para tests;
`swlines/CIFReader` → `POR-FICHERO`, GPL-3.0 salvo dos CSV en CC BY-SA 3.0). **Ninguna cambia de
familia: las tres ganan la cardinalidad que les faltaba.**

---

## 2027-01-02 — pasada 185 (#411): lo que el arreglo de versiones cambia **en este fichero**, y por qué aquí sí importa la versión

> **Serie de ruido #411.** Sobre sellado en `8064a4e`. **Cero plataformas nuevas**: las 4 consultas
> de verticales se corrieron y no devolvieron ninguna plataforma de travel con concesión MIT/Apache
> que no estuviera ya en censo (ver `intel/market.md`, § hallazgo del canal vertical).

La 184 midió que re-escribir este fichero con el **brazo E** habría sido un error en **13 de 14
celdas**, porque E emitía `LGPL` donde aquí se publica **`LGPL-3.0`**. El **brazo F** de esta pasada
(`compose/code/p185-versiones/clasifica185f.py`) lee la versión de su propia línea y **ahora coincide
con lo publicado**:

| Plataforma | Publicado aquí | Brazo E (184) | Brazo F (185) | Efecto |
|---|---|---|---|---|
| [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** | `LGPL` ❌ degrada | **`LGPL-3.0`** ✅ | 8 celdas dejan de estar en riesgo |
| [opentripplanner/OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) | **LGPL-3.0** | `LGPL` ❌ degrada | **`LGPL-3.0`** ✅ (oro dice `MULTI`: ver nota) | 5 celdas |

🔑 **Aquí la versión no es un adorno y ésta es la frase que lo explica:** **`LGPL` a secas no dice si
se puede ENLAZAR un módulo propietario.** `LGPL-3.0` sí. Para **Odoo** ésa es *la* pregunta del
encargo — el dato más útil y peor reportado del espacio (GitHub dice `NOASSERTION`). **Un
clasificador que emite la familia sin la versión no degrada el dato: lo vacía de la parte
facturable.**

⚠️ **Y la nota que no se puede omitir:** el **oro de esta KB** para `OpenTripPlanner` dice **`MULTI`**
(varias licencias en el árbol), no `LGPL-3.0`. **El brazo F acierta la versión y sigue sin ver la
cardinalidad.** Antes de prometerle a un cliente que OTP es «LGPL-3.0 y por tanto enlazable», hay que
resolver **qué** partes del árbol están bajo qué concesión. **No se resolvió en esta pasada.**

## 2027-01-02 — pasada 186 (#419): el primer PMS hotelero **permisivo** que aparece en 12 pasadas, y lo que el oro corregido cambia **en este fichero**

> **Serie de ruido #419.** Sobre sellado en `1a1ab34` antes de la primera consulta. **Cero red** salvo la verificación de
> concesión (32 sondas) del repo nuevo.

### Una plataforma vertical nueva, y rompe una racha de once pasadas

Las once pasadas anteriores cerraron **sin plataforma vertical nueva**. Esta sí, y del canal B
(`186-P5`), no de las consultas mandadas:

| Plataforma | Repo | Licencia (del cuerpo) | ★ | Push | Personalizable con IA encima |
|---|---|---|---:|---|---|
| **HAIP** | [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | ✅ **Apache-2.0** (`main/LICENSE`, 10.760 B) | 73 | 2026-12-24 | PMS autoalojado: reservas, folio, facturación, *night audit*. **Apache-2.0 = el estudio puede construir encima y facturar** |

🔑 **Por qué importa el matiz de licencia aquí y no en otros ficheros.** El comparable directo,
[`Qloapps/QloApps`](https://github.com/Qloapps/QloApps), tiene **~4.680★ frente a 73** —sesenta
veces más masa— y es el que cualquiera elegiría por popularidad. **Pero su cuerpo, leído
(`master/LICENSE.md`, 10.365 B), es la `Open Software License ("OSL") v. 3.0`**: copyleft, con
cláusula de patentes y de terminación. 🔴 **Y los resultados de búsqueda que lo sirven dicen
*«Apache»* refiriéndose al SERVIDOR WEB que ejecuta, no a su concesión** — un agregador que clasifique
por palabra clave lo publicaría como Apache-2.0.

🔴 **El tercer PMS del mercado, y es el caso más sucio: `Kamra-PMS/kamra-pms` NO TIENE FICHERO DE
CONCESIÓN tras 16 grafías × 2 ramas = 32 sondas.** Su **wiki** declara `AGPL-3.0` —así lo sirven los
buscadores— pero **el repositorio no concede nada en ninguna rama**. Una declaración en un wiki no es
una concesión, igual que *«Suggested `LICENSE`: MIT»* en un README no lo es (`Patrón 463`). **Esta
pasada midió que el modo propositivo es raro en READMEs (0 de 129); el canal WIKI no se ha barrido
nunca y acaba de dar su primer caso.**

⇒ **en PMS hotelero open source, masa y permisividad apuntan a repositorios distintos (73★ Apache-2.0
contra 4.680★ OSL-3.0 contra un tercero sin concesión), y la decisión es de producto, no de
ingeniería.**

### Lo que el oro corregido (`186-P1`) cambia en las celdas de ESTE fichero

`verticals/solutions.md` es una de las tres tablas que el puntuador de licencias lee. Dos de sus
plataformas quedan con identificador **más específico**, leído del cuerpo:

| Plataforma | Antes | **Ahora** | Consecuencia para el estudio |
|---|---|---|---|
| [`odoo/odoo`](https://github.com/odoo/odoo) | `LGPL` | **`LGPL-3.0`** | La versión **decide** si un módulo enlazado se puede distribuir cerrado. `LGPL` a secas no contestaba esa pregunta |
| [`entur/osm-to-netex`](https://github.com/entur/osm-to-netex) | `EUPL` | **`EUPL-1.2`** | La **1.2** trae la cláusula de compatibilidad que la 1.1 no tenía; con `EUPL` a secas no se sabe si es compatible con AGPL |

🔴 **Y una advertencia nueva aguas arriba de `osm-to-netex`:** los esquemas de la norma que consume,
[`NeTEx-CEN/NeTEx`](https://github.com/NeTEx-CEN/NeTEx), son **GPL-3.0** (cuerpo leído, 35.147 B).
**Consumir el formato es libre; incorporar los esquemas arrastra copyleft fuerte.** Ninguna tabla de
esta KB lo decía.

## 2027-01-02 — pasada 187 (#427): el canal WIKI sale VACÍO en 62 repos, y el control positivo demuestra que **el caso que lo fundó no tiene wiki**

> **Serie de ruido #427.** Cota `187-P5`: **62 slugs barridos** (pedía ≥ 60) y **recuento publicado: 0
> declaran licencia sólo en el wiki.**

### Lo que se barrió

Universo: slugs de `censo_total.txt` **sin fichero de concesión tras 6 grafías**
(`LICENSE`, `LICENSE.md`, `LICENCE`, `LICENSE.txt`, `COPYING`, `license`). De ahí, **62** slugs, y de
cada uno el wiki en **4 grafías** (`Home.md`, `Home.mediawiki`, `Home.rst`, `Home.textile`) —
**no una sola, porque `89-D9` ya se pagó tres veces en esta KB.**

| | slugs | % |
|---|---:|---:|
| **sin wiki** (4 grafías) | 58 | 93,5 % |
| con wiki (`Home.md`) | 4 | 6,5 % |
| **declaran una licencia sólo en el wiki** | **0** | **0,0 %** |

Los 4 con wiki: `connectis/ricestat`, `dcm4che/dcm4chee-arc-light`, `demoiselle/signer`,
`eblondel/rsdmx`. **Ninguno declara licencia en él.**

### 🔴 Dos controles que corrigen el resultado, y uno de ellos corrige a la pasada anterior

**(a) El regex sin frontera de palabra fabricó los dos únicos «hallazgos».** La primera lectura dio
**2 de 62 declarando `ISC`** (`dcm4chee-arc-light` y `rsdmx`). Con `\b`: **cero**. El `isc` salía de
**`Discussions`** y de **`discovering`/`discuss`**. 🔑 **El 100 % de los positivos del canal eran
subcadenas de palabras corrientes** — y sin el control habrían entrado como dos declaraciones de
licencia. ⇒ `Patrón 472`.

**(b) EL CONTROL POSITIVO FALLA, y eso reabre el caso fundador.** `89-D2` exige que un cero sólo
cuente si algo positivo pasa al lado. El caso que fundó la nominación es
**`Kamra-PMS/kamra-pms`**, del que la 186 escribió que *«su wiki declara `AGPL-3.0`»*. Medido hoy:

| transporte | `Kamra-PMS/kamra-pms` | control `odoo/odoo` |
|---|---|---|
| `raw…/wiki/<slug>/Home.md` + 6 grafías más | **404 en las 7** | **200** (1.304 B) |
| `git ls-remote <slug>.wiki.git` | **SIN WIKI** | **HEAD `b14da5e4a7b3`** |

🔑 **El transporte funciona —`odoo` y `dcm4che` devuelven wiki por los dos caminos— y aun así el caso
fundador no tiene wiki por ninguno.** ⇒ **la afirmación de la 186 descansa en una instantánea de
buscador, no en una lectura del wiki.** **El canal no tiene un caso: tiene cero casos verificados.**
Queda **CERRADO**, como `Patrón 463`.

**(c) Y el transporte importa: `.wiki.git` encuentra 5 donde `Home.md` encuentra 4.**
`edifabric/edifabric-examples-edifact` tiene wiki (`HEAD c190bc5e719c`) y **su página de inicio no se
llama `Home.md`** ⇒ la sonda por grafía **sub-cuenta un 20 % (1 de 5)**. **Para existencia de wiki, la
sonda correcta es `git ls-remote <slug>.wiki.git`, no una lista de grafías.**

### Plataformas: lo que cambia en este fichero

- **`Qloapps/QloApps`** sigue siendo el PMS hotelero de referencia del canal curado (**OSL-3.0**,
  ~4.680★, PHP, con *booking engine* y web de hotel). **Sin cambio de concesión respecto de la 186.**
- **`Kamra-PMS/kamra-pms`**: el canal curado lo vuelve a servir describiendo *front desk*, folios,
  *housekeeping*, POS **y una capa de herramientas MCP para que los agentes operen la propiedad** —
  que es exactamente el perfil que esta KB quiere. 🔴 **Pero sigue SIN fichero de concesión (32 sondas
  en la 186, 6 grafías más hoy) y ahora además sin wiki verificable.** **No se promueve a la tabla:
  una plataforma sin concesión legible no es un punto de partida, por bien que encaje.**
- **Nuevo en el plano self-hosted, con concesión leída:** **`liketrek/TREK`** (AGPL-3.0, `LICENSE`
  34.523 B, **16.751★**, push 2026-12-29) — planificador de viaje self-hosted con colaboración en
  tiempo real, mapas, presupuesto, lista de equipaje, PWA y SSO. ⚠️ **AGPL-3.0: utilizable como
  producto, NO como base de un derivado cerrado.** Es la advertencia que decide si entra o no en un
  *engagement*, y va en la misma línea que la fila.

### La única celda de licencia escrita esta pasada

`verticals/solutions.md:3394` — `opentripplanner/OpenTripPlanner`: **`LGPL` → `LGPL-3.0`**.
Respaldo: el cuerpo dice *«GNU Lesser General Public License … either version 3 of the License»*.
**Es 1 de las 9 celdas discrepantes; las otras 8 se dejaron como estaban** y el porqué está en
`agents/top.md` de esta pasada. 🔑 **Una pasada que mide «no escribir 8» y escribe 1 ha hecho el
trabajo; una que escribe 9 habría destruido información con dos controles verdes al lado.**

---

## 2027-01-02 — pasada 188: 🥇 **Tres plataformas nuevas, y la de revenue management que el vertical no tiene**

> **Serie de ruido #435.** Canal B, 12 consultas. Licencias **leídas del cuerpo**; estrellas y
> `pushed_at` por `search/repositories`, o **`n/d`** si el repo persiste fuera del índice (`187-D3`).

| Plataforma | Repo | Licencia (verificada) | Stars | Stack | Caso de uso |
|------------|------|----------------------|-------|-------|-------------|
| **POS2** | [`satisfecho/pos`](https://github.com/satisfecho/pos) | 🔴 **AGPL-3.0** (`LICENSE`, 34.522 B, sha `8486a10c4393`, texto literal) | **78** | multi-tenant, tiempo real | POS de restauración **con reservas**: gestión de reservas por el personal, página pública de reserva y lista de espera. **Es lo más cercano a un «PMS de F&B» open source que ha encontrado esta KB.** ⚠️ **AGPL-3.0: si se ofrece como servicio al cliente, el fuente modificado se publica.** Push **2027-01-02** — vivo hoy |
| **RevPy** | [`sash-ko/RevPy`](https://github.com/sash-ko/RevPy) | **MIT** (`LICENSE`, 1.070 B, sha `4f24e39fee70`) | **n/d** (fuera del índice, PERSISTE 3/3) | Python | Caja de herramientas de **revenue management**: EMSR-a/b, estimación de demanda, control de cupos. Viene del mundo aéreo, se aplica igual al inventario hotelero. **MIT: se puede incorporar a un producto cerrado sin obligación** |
| **Hotel Management Platform** | [`harrievincent-dev/hotel-management-platform`](https://github.com/harrievincent-dev/hotel-management-platform) | **MIT** (`LICENSE`, 1.077 B, sha `7543f0ed2b3c`) | **0** | multi-tenant | Se describe como PMS multi-tenant con motor de precios dinámicos. 🔴 **0★ y su README afirma «+18 % de ingresos» sin un solo dato.** **Se nombra y NO se recomienda:** la licencia es correcta y la evidencia de producto no existe |

🔑 **El hueco medido, que es el hallazgo del fichero:** la consulta *«open source hotel revenue
management pricing engine github»* devolvió **cuatro productos comerciales y ningún sistema open
source de revenue management hotelero**. `RevPy` (aéreo, MIT) es lo único incorporable, y lleva
**sin push desde antes de que existiera esta KB**. **Para un *engagement* de revenue management
hotelero hay que construir sobre `RevPy` o desde cero: no hay `Odoo` de este plano, y conviene
decirlo antes de que un cliente lo pregunte.**

### 🔴 Lo que el canal prometió y el cuerpo negó, en este plano

- **`alphabit-technology/erpnext-restaurant`** — el canal lo dio por **GPL-3.0** con ~106★. **No
  tiene fichero de concesión tras 27 sondas (9 grafías × 3 ramas).** El módulo de restauración de
  ERPNext hereda de su *host*, pero **la herencia no es una concesión escrita** y un *engagement* no
  se apoya en una herencia sin fichero. **Nombrado y fuera de la tabla.**
- **`miladsade96/cabinly`** (gestión de alquiler de cabañas) — **sin concesión tras 27 sondas.**
- **`lemonyte/ferry-planner`** — el canal lo dio por **MIT**; **sin concesión tras 27 sondas.**

### Padding rechazado por escrito, 3.ª pasada consecutiva

`bittricky/rentals` (*work in progress* declarado por su propio índice), `abkux/restr` (*«pushed the
code till schema. Not completed yet»*, textual), `vladbrok/donut-pos` (POS sin reservas: no es del
vertical), `juhani-o/stationtimetable`, `mre/trips` y `tg12/phantomtide` (ya censado).
🔑 **Seis repos que existen, resuelven y algunos llevan licencia. Siguen siendo relleno.**

---

## 2027-01-02 — pasada 189: el vertical de **TPV de restauración** y el de **revenue management** entran; el de **alquiler vacacional** sale en CERO y se escribe el cero

> **Serie de ruido #443.** Todas las concesiones **leídas del cuerpo** (9 grafías × 3 ramas; las que
> no devolvieron nada, re-sondeadas con 23 × 4 = **92 sondas**).

### Plataformas nuevas, con su licencia leída y su consecuencia de despliegue

| Plataforma | Repo | Licencia **del cuerpo** | ¿Se absorbe o se despliega? |
|---|---|---|---|
| **Nutrix POS** | [`nutrixpos/pos`](https://github.com/nutrixpos/pos) | **GPL-2.0** (`LICENSE`, 18.091 B, *«Version 2, June 1991»*) | 🔴 **Se despliega.** API REST en Go para inventario, ventas y producto. GPL-2.0 obliga a publicar derivados; es el TPV de restauración más vivo del lote (**push 2026-12-31**) |
| **HotelCommerce** | [`shreesh-webkul/hotelcommerce`](https://github.com/shreesh-webkul/hotelcommerce) | **OSL-3.0** (`LICENSE.md`, 10.364 B) | 🔴 **Se despliega.** Linaje de QloApps. **OSL-3.0 NO es MIT ni Apache**: copyleft con cláusula de red |
| **TvlSim + StdAir + AirInv + AirTSP** | [`airsim/*`](https://github.com/airsim) | **LGPL-2.1** (`COPYING`, 26.418 B, los cuatro) | ⚠️ **Se envuelve.** Copyleft débil: enlazar está permitido, modificar obliga a publicar. **Es el único plano de revenue management aéreo abierto que existe** |
| **RevPy** | [`flix-tech/RevPy`](https://github.com/flix-tech/RevPy) | **MIT** (`LICENSE`, 1.070 B) | ✅ **Se absorbe.** El ÚNICO permisivo del plano de revenue management. 🔴 **Pero lleva desde 2023-07-06 sin un push** |
| **vesiliikenne-maas** | [`City-of-Helsinki/vesiliikenne-maas`](https://github.com/City-of-Helsinki/vesiliikenne-maas) | **MIT** (`LICENSE.txt`, 1.067 B) | ⚠️ **Referencia, no base.** Venta de billetes de transporte acuático vía terceros. 🔴 **El propio repositorio se declara DEPRECATED** |
| **Maritimo** | [`t-recx/maritimo`](https://github.com/t-recx/maritimo) | **MIT** (`LICENSE`, 1.067 B) | ✅ **Se absorbe.** Recepción y decodificación AIS, Docker Compose |
| **BoatOS** | [`bigbrainlabs/BoatOS`](https://github.com/bigbrainlabs/BoatOS) | **GPL-3.0** (`LICENSE`, 35.148 B) | 🔴 **Se despliega.** Navegación sin conexión y AIS sobre Raspberry Pi |
| **Otripy** | [`kleag/otripy`](https://github.com/kleag/otripy) | **AGPL-3.0** (`LICENSE`, 34.522 B) | 🔴🔴 **Ni se absorbe ni se despliega en SaaS sin publicar el fuente.** AGPL tiene cláusula de red |

### 🔴 El vertical que devuelve CERO, escrito como cero

**Alquiler vacacional / *channel manager*: 0 plataformas abiertas utilizables.** La consulta devolvió
páginas de catálogo comercial (GetApp, SourceForge, Slashdot) **etiquetadas como «open source» sin que
el software lo sea** — DiBooq, Vacation RentPro, Beds24, Homerez. Lo más cercano es **Hoteldruid**, que
es hotelero y no de alquiler vacacional. **Un catálogo que se etiqueta «open source» no es una
concesión**, y es la tercera vez que esta KB mide esa trampa en un directorio de terceros.

**DMO / gestión de destino: 0 repositorios localizables.** OpenDestinations se presenta como plataforma
de datos de viaje sobre **Drupal 11** y su propia página la marca *Coming Soon*; **no tiene repositorio
que se pueda sondear**. La alternativa nombrada por el mercado (Granicus, antes Simpleview) es
**propietaria**. ⇒ **Para un encargo de DMO esta KB no tiene hoy punto de partida abierto, y eso es una
respuesta, no un hueco de búsqueda.**

### 🔴 Tres plataformas que NO conceden nada, y por eso no entran en la tabla

`michaelfranzl/SalorHospitality` (54★, TPV de hostelería sobre Rails), `bagisto/booking-product` (14★,
añadido de reservas para Bagisto) y `osmlab/expedia` (4★, trabajo de Expedia Group sobre geografías
turísticas en OSM) **no tienen fichero de concesión en 23 grafías × 4 ramas = 92 sondas cada uno, y
0 menciones de licencia en su README con `grep -w`** (`Patrón 480`: sin `-w`, `osmlab/expedia` parecía
declarar MIT porque su README dice *«committed»*).

🔑 **Para un estudio esto es peor que una licencia restrictiva: una plataforma sin concesión no se
puede ni desplegar ni envolver, porque el titular no ha concedido nada.** Se nombran aquí para que la
próxima pasada no las vuelva a proponer.

---

## 2027-01-02 — pasada 190: 🥇🥇🥇 **«OSL-3.0, ni MIT ni Apache» se cosecha como `MIT`: la celda que AVISA de una licencia restrictiva se convierte en la afirmación contraria**

> **Serie de ruido #451.** Cota `190-P1` (**oro**): 🔴 **REFUTADA** — el instrumento dio **17** y la
> **adjudicación a mano dio 6**, por debajo del suelo de `[8,120]`. Medido sobre `d23b833^`.

### El caso, y por qué le importa a quien elige plataforma

`verticals/solutions.md:2995` publica, correctamente, la licencia de la plataforma hotelera más madura
del vertical:

> `| [Qloapps/QloApps](...) | **OSL-3.0** (recíproca, **ni MIT ni Apache**) | ... |`

El cosechador de familias de esta KB (`compose/code/p149-matriz/censo149.py`) lee esa celda y registra
**`MIT`**. Dos causas, y las dos son de diseño:

1. 🔴 **`OSL-3.0` NO ESTÁ en su `VOCAB` de 30 términos** — no puede ver la familia verdadera.
2. 🔴 **El primer término del `VOCAB` que aparece en la celda es `MIT`… dentro de la frase que lo
   NIEGA.** No hay detección de negación, así que **«ni MIT» se archiva como «MIT»**.

🔑 **El efecto es el peor posible para un estudio: la celda escrita para ADVERTIR de que la plataforma
es copyleft recíproco se convierte, aguas abajo, en la afirmación de que es permisiva.** Una
advertencia que se invierte es peor que una celda vacía. ⇒ `Patrón 484`.

### La cota se REFUTÓ, y la refutación es mejor hallazgo que el acierto

El instrumento marcó **17 slugs** (dentro de `[8,120]`, con el denominador en **1.177 ≥ 1.100** ⇒ la
primera pierna se sostuvo, `Patrón 482`). **Leídos los 17 a mano** (`182-D2`), el reparto real es:

| Clase adjudicada a mano | N | Qué es |
|---|---|---|
| **NEGACIÓN REAL** | **6** | la celda niega la familia y el cosechador la afirma |
| **SIN FICHERO, pero DECLARADA en otro canal** | **6** | la celda dice *«NINGUNA»*/*«NO HAY ARCHIVO»* y nombra la familia que declara el README, el `package.json` o la API |
| **FALSO POSITIVO DE MI PROPIO INSTRUMENTO** | **4** | el negador estaba en **otra cláusula** de la misma celda |
| **CONCESIÓN ACOTADA** (no es negación) | **1** | `camunda/camunda`: *«Camunda License 1.0 (no open source) **excepto partes bajo Apache-2.0**»* |

**6 de 1.177 = 0,51 %.** 🔑 **La negación es real, está confirmada con nombre y línea, y es PEQUEÑA:**
`Qloapps/QloApps` (MIT↔**OSL-3.0**), `hcengineering/platform` (Apache-2.0 y GPL ↔ **EPL-2.0**),
`eianlei/pydplan` (AGPL↔GPL-3.0), `Jxck-S/plane-notify` y `sepehr071/snapptrip-mcp` (PolyForm),
`CMSgov/hospital-price-transparency` (CC0 cosechado de una frase que dice que el README **no** dice CC0).

🔑 **Y la clase DOMINANTE no es la negación: son las 6 celdas que dicen «no hay fichero» y nombran la
familia de OTRO canal.** Esas celdas **son correctas**; lo que falla es que el cosechador las convierte
en una concesión. **`Patrón 485`: «ausencia de FICHERO de concesión» y «ausencia de DECLARACIÓN» son
cosas distintas, y una tabla que las mezcla produce licencias que nadie concedió.**

### Las 15 familias que esta KB publica y su propio cosechador no puede ver (`190-P2`, ✅ ACIERTO **en el borde exacto**)

| Familia | Celdas | Familia | Celdas |
|---|---|---|---|
| `NOASSERTION` | **394** | `WTFPL` | 9 |
| **`OSL`** | **112** | `CC-BY-NC` | 9 |
| `EPL` | 32 | `0BSD` | 5 |
| `UPL` | 27 | `Camunda License 1.0` | 2 |
| `CC-BY-SA` | 27 | `CDDL` | 1 |
| **`AFL`** | 23 | `BSD-4-Clause` | 1 |
| `BSL-1.1` | 16 | `Enterprise Module License` | 1 |
| | | `Commons Clause` | 1 |

**15 familias, y la cota pedía `[3,15]` ⇒ ACIERTO justo en el EXTREMO SUPERIOR.** Por la regla que la
189 dejó escrita, **eso se declara y el intervalo se mueve, no se celebra**: es el **cuarto borde
consecutivo** de esta KB. (Si se exige además ≥ 1 celda AFIRMATIVA, `CDDL` sale — su única celda es
*«cero CDDL»* — y quedan **14**; dentro del intervalo igualmente.)

⚖️ **Para el vertical esto no es trivia de vocabulario:** **`OSL` y `AFL` son exactamente el par que
gobierna QloApps** (core OSL-3.0, módulos AFL-3.0), **la plataforma hotelera más usada de esta KB**, y
**`EPL-2.0` gobierna `hcengineering/platform`**. **Las dos decisiones de licencia más consecuentes del
vertical están fuera del vocabulario que mide las licencias.** La propia KB ya lo había anotado a mano
en `agents/top.md:10403` (*«`EPL` NO ESTÁ en el vocabulario sellado»*) — **y nadie lo había contado.**

---

## 2027-01-02 — pasada 191: **la plataforma más citada de este vertical está censada dos veces, y el censo lo sabía**

> **Serie de ruido #459.** Procede de `191-P4` (✅ ACIERTO, 24 de 81 grupos) y de `191-P2`
> (✅ ACIERTO, 36 de 226).

### `Qloapps/QloApps` ≡ `webkul/hotelcommerce`: confirmado por HEAD, y cuesta una celda de licencia

Esta KB ya afirmaba la equivalencia. **Verificada hoy en la misma corrida, con control negativo al
lado:** `git ls-remote` devuelve **`3e218eb0c71d` para los dos**, y `zzz-nope-zzz/zzz` devuelve vacío.

**Lo nuevo es la consecuencia sobre la licencia.** Al ensanchar el vocabulario con `OSL`
(`191-P1`), **los DOS nombres ganan la familia `OSL` por separado**:

| Slug | Familia antes del ensanche | Familia después | ¿Es otro repositorio? |
|------|---------------------------|-----------------|------------------------|
| `Qloapps/QloApps` | `MIT` 🔴 | `MIT, OSL` | **No** — `3e218eb0c71d` |
| `webkul/hotelcommerce` | *(ninguna)* | `OSL` | **No** — `3e218eb0c71d` |

🔑 **De los 17 slugs que ganan una familia de licencia REAL en `191-P1`, dos son el mismo
repositorio.** El recuento honesto es **16 repositorios distintos, no 17**. Se corrige aquí en vez de
dejarlo en el numerador.

🔴 **Y el `MIT` de la primera fila sigue siendo el defecto que la 190 diagnosticó** (`190-P1`): el
cosechador leyó *«**OSL-3.0** (recíproca, **ni MIT ni Apache**)»* y extrajo `MIT` de la **negación**.
**El ensanche del vocabulario NO lo arregla: ahora la celda dice `MIT, OSL`, que es la unión de la
respuesta correcta y la equivocada.** ⇒ Para el vertical, la fila de licencia de QloApps **sigue sin
ser fiable** y la concesión real es **OSL-3.0 el core + AFL-3.0 los módulos**, leída del fichero en
pasadas anteriores. ⇒ `Patrón 494`.

### 🔴 «Sin concesión» en esta KB significa dos cosas opuestas: 36 de 226

`191-P2` midió, **sin una sola petición de red**, cuántos de los **226 slugs publicados como SIN
CONCESIÓN** llevan **en su propia fila publicada** una declaración nombrada en otro canal:

| Canal donde SÍ hay declaración | Slugs |
|---|---|
| README | 12 |
| la API (`spdx_id` / `NOASSERTION`) | 12 |
| `package.json` / `pyproject.toml` / `composer.json` | 7 |
| insignia (badge / REUSE) | 5 |
| **Total** | **36 de 226 (15,9 %)** — dentro de la cota `[15, 120]` ⇒ ✅ **ACIERTO** |

**Casos leídos enteros, con fichero y línea, porque la celda se contradice a sí misma en la misma fila:**

| Slug | Lo que dice su propia celda publicada | Dónde |
|---|---|---|
| `777EICAS/UK-FTL-Calc` | *«**NINGUNA** — «MIT» sólo en el README»* | `agents/top.md:1169` |
| `Y-66/Traveler` | *«sin concesión \| ✅ **MIT** en `master/pyproject.toml` · 1505 B»* | `agents/top.md:8108` |
| `MobilityData/gbfs` | *«`FICHERO SIN CONCESIÓN LEGIBLE` \| 🥇 **CC-BY-3.0**»* | `agents/top.md:7065` |
| `OpenCPN/OpenCPN` | *«**`data/license.txt`** @`master` \| **GPL-2.0**»* | `agents/top.md:10665` |
| `OpenRailAssociation/osrd` | *«**LGPL-3.0-only** vía **REUSE** — badge»* | `repos/foundations.md:4590` |
| `alibaba-flyai/flyai` | *«🔴 **ninguno** \| `MIT` \| **sólo el README**»* | `agents/top.md:11230` |

🔑 **La categoría mezcla «no concede nada» con «concede, pero no en un fichero en la ruta que barrió la
sonda».** Para un estudio son decisiones **opuestas**: la primera bloquea el uso, la segunda sólo pide
leer otro fichero. ⇒ La columna hay que **partirla en dos**: `fichero_de_concesión` y `declaración`.
⇒ `Patrón 495`.

🔴 **Y la población de 226 tiene además falsos positivos, medido aquí:** `Qloapps/QloApps` **está en la
población «sin concesión»** (línea 60 de `poblacion191.txt`) **mientras esta misma KB lo publica con
`LICENSE.md` de 10.365 B**. El comando de población captura una fila que **menciona** *«sin
concesión»* en sus dos primeras celdas aunque la mención sea de otra cosa. **La categoría está rota
por los dos extremos, y eso refuerza la conclusión en vez de debilitarla.**

## 2027-01-02 — pasada 192 (#467): **tres plataformas verticales citaban un owner retirado, y el barrido de deprecación sobre los 361 slugs de este fichero sale en CERO controlado**

> **Serie de ruido #467.** Este fichero aportó la **población declarada** de `192-P5`: los **361 slugs
> distintos que aparecen en sus filas**. Cota 🔴 **REFUTADA por la pierna baja (0, pedía `[1,12]`)**.

### Lo corregido aquí (3 filas)

| Plataforma, antes | Hoy | Concesión ya leída del cuerpo | Estado |
|---|---|---|---|
| `nabeelio/phpvms` | **`phpvms/phpvms`** | BSD-3-Clause | ✅ Gestión completa de aerolínea. Push **2027-01-02** |
| `telivity-otaip/otaip` | **`telivityai/otaip`** | **Apache-2.0** (11.357 B, leída del fichero) | ✅ Open-core de ~75 agentes de operación de viaje |
| `telivity-otaip/haip` | **`telivityai/haip`** | Apache-2.0 | ✅ Gestión hotelera con AI |

🔑 **Las tres son plataformas que esta KB recomienda como punto de partida de un *engagement*.** Un
slug muerto en una fila de `agents/top.md` cuesta una búsqueda; en este fichero cuesta **el arranque
de un proyecto**, porque es la fila que un estudio clona.

### El barrido de deprecación por owner, sobre este fichero, y el cero que sí significa algo

| Medida | Valor | Comando |
|---|---|---|
| Slugs distintos en filas de este fichero | **361** | `grep '^\|' verticals/solutions.md \| grep -oE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' \| sed 's\|.*github.com/\|\|' \| sort -u \| wc -l` |
| Owners ya de archivo (excluidos) | **0** | — |
| Sondas (361 × 4 grafías) | **1.444** | `barre192.sh`, `xargs -P 12`, `</dev/null` |
| **Sucesores con owner de archivo** | **0** | — |
| Control positivo / negativo | ✅ / ✅ | en la misma corrida |

**Lectura para el estudio:** en este vertical, la deprecación **no se anuncia renombrando al owner**.
`ropensci/citesdb → ropensci-archive/citesdb` existe, pero es **uno, y venía de `agents/top.md`, no de
aquí**. ⇒ **el detector de proyecto muerto de este vertical tiene que seguir siendo `pushed_at`**
(cerrado en la 189 con 29 de 30 frente a 1 de 30 del canal de año de copyright), **no el nombre del
owner**. `Patrón 499`.

### ⚠️ Lo que este fichero NO ganó esta pasada

**Cero plataformas verticales nuevas.** Las consultas mandadas de plataforma
(`open source platform travel ERP CRM MIT Apache`) devolvieron, otra vez, **ERP genéricos
(Apache OFBiz bajo Apache-2.0, ERPNext bajo GPL-3.0) y verticales de viaje bajo GPL o licencia no
declarada** (Icaro, GPL-2.0; Travilo y `travelcrm` de PyPI, **sin licencia visible en la fuente**;
PHPTravels, **edición «open source» sin licencia nombrada y tier Pro comercial**). **Ninguna entra
como fila**: una plataforma cuya licencia la fuente no nombra no es un punto de partida verificado.
🔑 **Es el mismo resultado que la 188 y la 190: el vertical de travel no tiene ERP/CRM permisivo
propio, y el camino sigue siendo ERP permisivo genérico + módulos de viaje encima.**

## 2027-01-02 — pasada 193: cuarta confirmación consecutiva de que el vertical de viaje no tiene ERP/CRM permisivo propio, y ahora con el mecanismo nombrado

> **Serie de ruido #475.** Consulta mandada `open source platform travel ERP CRM MIT Apache`, corrida
> íntegra. **Cero filas nuevas.** Se escribe el cero (`nominación 6` de la 192).

Lo que devolvió el canal, re-verificado contra lo que esta KB ya tenía en las pasadas **188, 190 y 192**:

| Candidato | Lo que dice la fuente | Veredicto de fila |
|---|---|---|
| **Icaro** (SourceForge) | Gestión de agencias y turoperadores, **GPL-2.0** | 🔴 **No entra**: copyleft fuerte, ya registrado |
| **PHPTravels** | *«edición gratuita open source»* + tier Pro comercial, **sin licencia nombrada** | 🔴 **No entra**: la fuente no nombra la concesión |
| **Travilo** (SourceForge) | Booking, ticketing, B2B, visados, CRM — **licencia no mostrada** | 🔴 **No entra** |
| **Apache OFBiz** | **Apache-2.0**, ERP genérico | ✅ **Ya es fila**: sigue siendo el camino |
| **ERPNext** | **GPL-3.0** | ⚠️ Ya registrado, copyleft |
| **Twenty** | **BSL 1.1 — no es una licencia OSI** | 🔴 Ya registrado como no-open-source |

🔑 **El resultado es idéntico al de las pasadas 188, 190 y 192, y esta vez el canal nombra el
mecanismo**: lo que existe en travel es **o bien copyleft** (Icaro, ERPNext), **o bien de licencia no
declarada** (PHPTravels, Travilo), **o bien fuente-disponible pero no abierta** (Twenty, BSL 1.1).
**No hay un ERP/CRM de viaje permisivo, y el camino sigue siendo ERP permisivo genérico + módulos de
viaje encima.** ⚖️ **Cuatro pasadas con el mismo resultado por el mismo canal: la línea está saturada
y se declara como tal, no se vuelve a nominar como fuente de filas.**

### Lo que esta pasada SÍ añade al vertical: dos piezas de estándar, recuperadas de la papelera

Del barrido `193-P6`, **dos de las cinco concesiones recuperadas son infraestructura de vertical**, no
agentes:

- [`Esri/nautical-chart-symbols`](https://github.com/Esri/nautical-chart-symbols) — **Apache-2.0**
  (leído en `license.txt`, **minúsculas**), 22★. Simbología de **carta náutica S-52/S-57**: la capa de
  representación para cualquier producto marítimo o de crucero. **Esta KB lo tenía como «sin fichero».**
- [`y8y-hq/llms-txt-for-hotels`](https://github.com/y8y-hq/llms-txt-for-hotels) — **CC0-1.0**, dominio
  público. Convención `llms.txt` **para hoteles**: cómo un hotel se declara ante un agente.
  ⚠️ **0★ — no es una plataforma y no entra como fila de plataforma**; se registra porque la
  **convención** es la pieza que falta en el plano de visibilidad agentic de esta KB, y su concesión
  (CC0) **no pone ninguna fricción**.

⚠️ **`Quittio/quittio` (MIT, 53★, empujado el 2026-12-24) queda SIN clasificar como vertical**: la
concesión está verificada, pero **no se ha comprobado qué hace**, y **una fila de plataforma exige saber
qué opera**. Se nomina para la 194 en vez de publicarse con una descripción inventada.

## Añadido 2027-01-02 (pasada 194) — **El hueco del ERP de viaje permisivo cumple cinco pasadas, y la pieza nueva no es un vertical: es el cumplimiento que el back-office va a necesitar en EMEA**

> **Serie de ruido #483.** Nominación 7 de la 193 respetada: **el ERP/CRM de viaje permisivo NO se
> vuelve a nominar.** Quinta pasada con el mismo resultado.

### 🔴 El hueco, quinta pasada: sigue sin existir y el camino sigue siendo el mismo

El canal mandado `open source platform travel ERP CRM MIT Apache` devolvió hoy, una vez más,
**ninguna plataforma de viaje permisiva**. Lo que devolvió, y lo que ya estaba en esta tabla:

| Devuelto hoy | Licencia | ¿Es vertical de viaje? | ¿Ya en esta KB? |
|---|---|---|---|
| **Apache OFBiz** | Apache-2.0 | ❌ ERP **genérico** | **sí** — y con la corrección de slug desde la pasada 174 |
| **Odoo** | LGPL-3.0 (leída del fichero; GitHub dice `NOASSERTION`) | ❌ ERP genérico | **sí**, con la nota de que **LGPL-3.0 permite módulos propietarios** |
| **Krayin CRM** | MIT | ❌ CRM genérico | no como fila |
| **Huly Platform** | Apache-2.0 | ❌ colaboración/gestión | no como fila |
| **travelcrm** (PyPI) | no declarada en el resultado | ✅ CRM de agencia | licencia **no confirmada ⇒ no se publica fila** |
| **Travilo** (SourceForge) | no declarada en el resultado | ✅ suite de agencia | licencia **no confirmada ⇒ no se publica fila** |
| **iCaro** | GPL-2.0 | ✅ agencia | **copyleft fuerte ⇒ fuera del criterio permisivo** |

🔑 **La recomendación no cambia y se repite con su número de línea para que no haya que re-medirla:**
**ERP genérico permisivo + módulos de viaje encima**, y si se elige OFBiz, **el slug vivo es
`apache/ofbiz-framework`, no `apache/ofbiz`** (`verticals/solutions.md:7566`, pasada 174: *«no es
renombre sino escisión»*; **re-confirmado hoy por HEAD distinto en cada lado con `git ls-remote`**).

### ✅ La pieza nueva, y por qué va aquí y no en `agents/top.md`

[`Quittio/quittio`](https://github.com/Quittio/quittio) — **MIT leída del fichero**, **53★**, push
**2026-12-24** — **no es un agente ni un vertical de viaje**: es **facturación electrónica EN 16931**
(ZUGFeRD/Factur-X, XRechnung, UBL, Peppol BIS) para **PHP/Laravel**, que corre **dentro** de la
aplicación, **sin cuenta ni servicio alojado**.

| Por qué importa a un estudio, aunque no sea de viaje | Detalle |
|---|---|
| **Dónde encaja** | Back-office de **agencia / tour operador en EMEA** sujeta a mandato de facturación electrónica |
| **Por qué encaja con la recomendación de esta tabla** | Es exactamente un **módulo permisivo** para montar sobre el ERP genérico: el patrón que esta KB recomienda desde hace cinco pasadas |
| **Por qué NO es fila de agente** | No planifica, no reserva, no atiende: **emite y valida facturas** |
| **Límite declarado** | La **norma** es europea (EN 16931). **Fuera de EMEA no aporta cumplimiento**, sólo un modelo de datos de factura |

🔴 **Y la advertencia de método que se lleva esta fila:** la KB tenía **licencia, estrellas y fecha de
push** de este repositorio en **tres sitios** y **ni una línea de qué hace**. **Con esos metadatos
bastaba para publicarlo como agente de viaje.** **Lo único que lo impidió fue leer el README.**
⇒ `Patrón 508`.

---

## Pasada 195 (2027-01-02) — el ERP/CRM de viaje permisivo, SEXTA pasada: sigue sin existir

> **Serie de ruido #491.**

La consulta mandada `open source platform travel ERP CRM MIT Apache` se corrió entera. **Resultado,
idéntico al de las cinco pasadas anteriores y se escribe en vez de rellenar:**

| Lo que devolvió el canal | Licencia real | ¿Sirve de base permisiva de viaje? |
|---|---|---|
| **Icaro** (agencia / tour operador, SourceForge) | **GPL-2.0** | 🔴 No — copyleft fuerte, y **no está en GitHub** |
| **Travilo** (booking, ticketing, B2B, visados, CRM) | **no declarada en la ficha** | 🔴 No — **sin concesión localizable**, que es el modo de fallo número uno de este vertical |
| **travelcrm** (PyPI, Pyramid) | **no mostrada** | 🔴 No — ver arriba |
| **PHPTRAVELS** | *«Free: open source · Pro self-hosted: comercial»* | 🔴 No — **licencia por NIVEL DE PRODUCTO**, no por repositorio |
| **Apache OFBiz** | **Apache-2.0** ✅ | ✅ **Sí, pero es ERP GENÉRICO**, no de viaje |
| **ERPNext** | **GPL-3.0** | ⚠️ Copyleft — sirve, con la obligación puesta |
| **Odoo** | **LGPL-3.0** el core | ⚠️ Ya en esta tabla desde hace pasadas |

⇒ **Conclusión sin cambio, ahora por sexta vez: no existe un ERP/CRM de VIAJE bajo licencia permisiva.
El camino sigue siendo ERP genérico permisivo + módulo de dominio**, que es lo que esta tabla recomienda
desde la pasada 190.

🔴 **Y la trampa que el propio canal volvió a tender, nombrada para que no se vuelva a caer en ella:**
el resultado de más arriba del buscador fue **`apache/ofbiz`**. **Esta KB ya tiene medido que
`apache/ofbiz` → `apache/ofbiz-framework` NO es un renombre sino una ESCISIÓN**
(`verticals/solutions.md:7566`, desde la **pasada 174**, confirmado por `ls-remote` en la 194).
**Quien arranque de la URL que el buscador sirve arranca del repositorio equivocado.**

### La advertencia de licencia que esta tabla se lleva de `195-P3`

`195-P3` leyó 35 cuerpos de concesión y encontró **dos plataformas del plano de viaje bajo
`Elastic License 2.0`** (`cotletdev/omio-api-mcp-server`, `SauloCruz/TipPool`) y **una bajo
`Sustainable Use License`** (`n8n-io/n8n`, con **alcance partido por directorio**).

| Licencia | Concede | ¿Open source? | Qué prohíbe, en una línea |
|---|---|---|---|
| **Elastic License 2.0** | ✅ sí | 🔴 **NO** | ofrecer el producto **como servicio gestionado a terceros** |
| **Sustainable Use License** (n8n) | ✅ sí | 🔴 **NO** | uso **más allá del interno**, salvo lo que el fichero exceptúe |
| **ODbL** | ✅ sí | ✅ sí (de DATOS) | **no redistribuir la base derivada sin publicarla** (*share-alike*) |

⚖️ **Para un estudio la distinción operativa no es «libre o no»: es si el cliente puede OPERAR el
resultado como servicio.** **ELv2 y SUL conceden para construir y niegan exactamente eso.** **Ninguna de
las tres estaba marcada como tal en este catálogo antes de hoy** — **la ODbL sí, pero sólo como
obligación sobre el DATO de OpenStreetMap** (`repos/foundations.md`, celda de `graphhopper`), **no como
familia de licencia de un repositorio.** ⇒ `Patrón 514`.

## Pasada 196 (2027-01-02) — el ERP/CRM de viaje permisivo, SÉPTIMA pasada: sigue sin existir, y la franja *source-available* ya tiene tamaño medido

> **Serie de ruido #499.** Publicada desde `max(máximo local LEÍDO por etiqueta 494) + 1`.
> **No hay cota sobre el vertical: la consulta mandada es categórica, no numérica** (`192-D3`).

### La consulta mandada, corrida entera, y lo que devuelve

`open source platform travel ERP CRM MIT Apache`, año **calculado** (2027):

| Candidato devuelto | Licencia | Veredicto para un estudio |
|---|---|---|
| **Icaro** (SourceForge) — gestión para agencias y turoperadores | **GPLv2** | 🔴 copyleft: no sirve de base propietaria |
| **ERPNext** | **GPL-3.0** | 🔴 copyleft; genérico, no de viaje |
| **Travilo** (SourceForge) — reservas, ticketing, finanzas, B2B, visados, CRM | **no declarada en la ficha** | ⚠️ sin concesión legible ⇒ no se cataloga |
| **travelcrm** (PyPI) — CRM para agencias | **no declarada en la ficha** | ⚠️ ídem |
| **PHPTravels** — «scripts open source» de gestión y CRM de viaje | MIT/GPL/Apache **según su propia página de marketing** | 🔴 **página de VENDEDOR con nivel comercial de pago al lado**; no es una concesión verificable |

⇒ **Séptima pasada consecutiva con el mismo resultado: no existe un ERP/CRM vertical de viaje bajo
licencia permisiva.** **El camino sigue siendo ERP genérico permisivo + módulos**, y **el cero se
escribe en vez de rellenar el mínimo de 5** (nominación 6 de la 195, respetada).

### Lo que esta pasada SÍ añade al vertical: la franja *source-available*, con tamaño

`Patrón 514` decía que *«concede»* y *«es open source»* son preguntas distintas. Hasta hoy tenía **tres**
ejemplos. `196-P5` barrió los **651 cuerpos** (571 repositorios) y la franja resulta ser de
**11 repositorios distintos** (12 filas antes de corregir un doble de convención de nombre):

| Marca | Repositorios | Qué le niega al cliente |
|---|---|---|
| **PolyForm** (`-Noncommercial`) | **9** | **el uso comercial**: el caso más común de la franja, con diferencia |
| **Elastic License 2.0** | 3 | **ofrecer el software como servicio gestionado** |
| **Sustainable Use License** (n8n) | 1 | ídem, con alcance por directorio |
| Business Source · Commons Clause | **0** | — (cero auditado: ningún cuerpo del corpus las menciona) |

⚖️ **La lectura de estudio, que es el motivo por el que esto vive en `verticals/` y no sólo en
`repos/`:** **la franja no se elige, se hereda.** Si un encargo arranca de `n8n-io/n8n` como orquestador
—que es una elección razonable y frecuente— **el entregable no se puede operar como servicio gestionado
para el cliente final sin licencia comercial**, y eso no aparece en ninguna insignia del README. **Y
`PolyForm-Noncommercial` al 75 % de la franja significa que lo típico aquí no es «copyleft molesto»:
es «no puedes cobrar por ello».**
🔑 **Y lo que hay que decir, porque contradice lo que esta misma pasada iba a escribir:** se comprobó
**antes de publicar** (`Patrón 508`) si los 11 tenían fila de catálogo sin marcar, para dejarlo como
deuda nombrada. **No la tienen: los 11 YA llevan la marca de franja en filas de catálogo, entre 2 y 8
filas cada uno.** ⇒ 🔴 **La nominación 5 de la 195 estaba contestada DOS VECES** —
`compose/code/p182-entrada/adjudica182.tsv` ya adjudicó **9 repositorios a mano** en la pasada 182,
**y el catálogo ya estaba marcado**— y aun así pedía *«entre 3 y 20 repositorios en la franja»*.
⚖️ **El borrador de esta sección afirmaba lo contrario y el `grep` previo lo corrigió.** **Es la
tercera vez en esta pasada que el hábito de consultar antes de escribir cambia una frase ya redactada.**

## Añadido pasada 197 (2027-01-02) — el ERP/CRM de viaje permisivo, OCTAVA pasada sin existir, y un nombre de plataforma que el canal da mal

> **Serie de ruido #507.** Publicada desde `max(máximo local LEÍDO por etiqueta 502) + 1`.

La consulta mandada de plataformas (`open source platform travel ERP CRM MIT Apache`) se corrió entera.
**Resultado: la misma respuesta que las siete pasadas anteriores, y ahora con el desglose por licencia
del propio canal.**

| Plataforma | Qué es | Licencia según el canal | Vertical de viaje | Veredicto para el estudio |
|---|---|---|---|---|
| [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | CRM Laravel | **MIT** | 🔴 no | ✅ **Permisivo y genérico.** `ls-remote` HOY → `36318ab46581`. Ya en catálogo (50 citas) |
| [`hcengineering/platform`](https://github.com/hcengineering/platform) | Huly — suite todo-en-uno | **Apache-2.0** | 🔴 no | ✅ Permisivo y genérico. `ls-remote` HOY → `a1dd19d4f769`. Ya en catálogo (46 citas) |
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | Marco ERP | **Apache-2.0** | 🔴 no | ✅ Permisivo y genérico. `ls-remote` HOY → `3f276d51e233`. Ya en catálogo (290 citas) |
| **Icaro** | Agencia de viajes y tour operador: reservas, pagos, documentación, perfiles, proveedores | 🔴 **GPLv2** | ✅ **sí** | 🔴 **Copyleft recíproco.** Es el único VERTICAL de verdad del lote, y es el que no se puede usar como base cerrada |
| **Travilo** | Booking, ticketing, finanzas, B2B, visados, CRM, analítica | ⚠️ **no declarada en la fuente** | ✅ sí | ⛔ **No se escribe fila sin leer el fichero de concesión** |
| **TravelCRM** | CRM Pyramid/Python para agencias | ⚠️ **no declarada en la fuente** | ✅ sí | ⛔ ídem |
| **PHPTravels** | «open source travel management software» | ⚠️ producto comercial con fuente incluida | ✅ sí | ⛔ ídem |

🔑 **La forma del hueco, octava pasada consecutiva y sin una sola excepción: lo permisivo es GENÉRICO y
lo VERTICAL es copyleft o no declara.** El camino sigue siendo **ERP genérico permisivo + módulos de
dominio**, y esta pasada no gastó red en leer las tres concesiones no declaradas porque la pregunta
lleva siete pasadas cerrada por nominación (`nominación 5 de la 196`, respetada).

### 🔴 `197-D7` — el canal nombra «Huly» y el nombre que se deduce de él NO EXISTE

El canal devuelve *«**Huly Platform** is fully open-source under the Apache License 2.0»*. El slug que
cualquiera deduciría de esa frase es `hcengineering/huly`. **Medido hoy, con control positivo y
negativo en la misma corrida** (`189-D1`):

| Slug probado | `git ls-remote … HEAD` | Veredicto |
|---|---|---|
| `hcengineering/huly` | **vacío** | 🔴 **NO EXISTE** |
| `huly-io/huly` | **vacío** | 🔴 **NO EXISTE** |
| `hcengineering/platform` | `a1dd19d4f769` | ✅ **es éste, y ya estaba en catálogo** |
| `valhalla/valhalla` (**CTL+**) | `1a1a072e38e8` | ✅ el canal funciona |
| `zzz-nope-zzz/zzz` (**CTL-**) | vacío | ✅ el canal distingue |

🔑 **El producto es real, permisivo y está bien descrito; lo que no existe es el nombre que el canal
invita a escribir.** **Es la familia de `yealexchen/flyai` por la puerta suave:** allí el canal inventa
un repositorio entero, aquí sólo el slug de uno real. ⚖️ **Y el coste habría sido el mismo: una fila de
catálogo con una URL 404.** ⇒ **Se verifica el slug, nunca se deduce del nombre comercial.**

## Añadido pasada 198 (2027-01-02) — el ERP/CRM de viaje permisivo, NOVENA pasada sin existir, y el canal vuelve a ofrecer un repositorio que no resuelve

> **Serie de ruido #515.** Publicada desde `max(máximo local LEÍDO por etiqueta 510) + 1`.

La consulta mandada `open source platform travel ERP CRM MIT Apache` se corrió entera. **Novena
pasada consecutiva: no existe un ERP/CRM vertical de viaje con licencia permisiva.** Lo que el
canal devuelve se reparte, otra vez, en tres clases y ninguna es la buscada:

| Lo que devolvió el canal | Licencia real | Por qué no sirve |
|---|---|---|
| [apache/ofbiz](https://github.com/apache/ofbiz) | **Apache-2.0** | **Permisivo pero GENÉRICO**: framework de negocio, no vertical de viaje |
| [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** (leída del fichero) | **Genérico y copyleft débil**; la API de GitHub dice `NOASSERTION` |
| [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** | **Copyleft fuerte** |
| ICARO (tour operators) | **GPL-2.0** | **Vertical de viaje, pero copyleft** |
| `phptravels/phptravels` | **ninguna** | 🔴 **El repositorio NO RESUELVE** (`ls-remote` → `rc=128`) |
| Travel CRM (Pyramid/Python), Travilo | **no declarada** | Sin concesión localizable |

🔑 **El reparto lleva nueve pasadas idéntico y ya es una afirmación estructural, no una
ausencia de búsqueda: lo permisivo es genérico y lo vertical es copyleft o no declara.**
Para una ingeniería de Globant eso significa que **la capa de back-office de viaje se compone,
no se adopta**: Odoo/OFBiz como base genérica permisiva-o-LGPL más los módulos de viaje
propios, y nunca un vertical de viaje permisivo listo para usar, porque no lo hay.

🔴 **`phptravels/phptravels`, tercera confirmación y ahora con el control al lado.**
`verticals/solutions.md:7827` ya tenía *«`git ls-remote` NO RESUELVE»* y `agents/top.md:12292`
*«**0** — y no existe»*. Esta pasada lo re-sondea **junto a un control negativo escrito a mano**
(`gmilano/este-repo-no-existe-198`): **los dos dan `rc=128 «could not read Username»`**, y
`valhalla/valhalla` da `rc=0` con hash en la misma corrida. ⚖️ **El sitio `phptravels.com`
sigue anunciando *«MIT, GPL, Apache-2.0 y similares»* sobre un repositorio que no existe: la
declaración comercial y el árbol de código llevan nueve pasadas sin coincidir.**

## 2027-01-02 — pasada 199: **El ERP/CRM de viaje permisivo no existe, DÉCIMA pasada, y esta vez la consulta lo dijo sola**

> **Serie de ruido #523.** Publicada desde `max(máximo local LEÍDO por etiqueta 518) + 1`.

La consulta mandada 3 (`open source platform travel ERP CRM MIT Apache`, año calculado) devolvió
**cero plataformas verticales de viaje bajo licencia permisiva**, y lo devolvió con la forma que
esta KB lleva nueve pasadas registrando: **lo permisivo es genérico y lo vertical es copyleft, de
pago, o no declara.** Releído **del fichero** esta pasada:

| candidato del canal | licencia LEÍDA | ¿es travel? | veredicto para un engagement |
|---------------------|----------------|-------------|------------------------------|
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (`trunk:LICENSE`, 11.906 B) | ❌ genérico | ✅ **base permisiva, módulos de viaje propios** |
| [`frappe/erpnext`](https://github.com/frappe/erpnext) | 🔴 **GPL-3.0** (`develop:license.txt`, 35.149 B) | ❌ genérico | ❌ **copyleft fuerte: descartado como base** |
| [`odoo/odoo`](https://github.com/odoo/odoo) | **LGPL-3.0** (`master:LICENSE`, 43.529 B) | ❌ genérico | ✅ **recomendación por defecto de back-office** |
| `travelcrm` (PyPI, Pyramid) | ⚠️ **no declara en el índice del paquete** | ✅ sí | ⚠️ sin concesión legible: no se adopta |
| Travilo (SourceForge) | ⚠️ **ninguna** | ✅ sí | ❌ no hay concesión que leer |
| `icaro` (SourceForge) | 🔴 **GPL-2.0** | ✅ sí | ❌ copyleft |

⚖️ **La asimetría, medida por décima vez y ahora con el canal diciéndola en voz alta:** los tres
candidatos permisivos-o-LGPL **no son de viaje**, y los tres de viaje **no son permisivos o no
declaran nada**. **Para una ingeniería de Globant eso sigue significando que la capa de back-office
de viaje SE COMPONE, NO SE ADOPTA**: Odoo (LGPL, módulos propietarios permitidos) u OFBiz
(Apache-2.0) como base genérica, más los módulos de viaje propios — y **nunca** un vertical de
viaje permisivo listo para usar, porque no lo hay.

🔴 **`phptravels/phptravels`, DÉCIMA confirmación, y el sitio comercial sigue sin coincidir con el
árbol.** La consulta 3 devolvió tres páginas de `phptravels.com` anunciando *«MIT, GPL, Apache-2.0
y similares»*. Medido esta pasada junto a un control negativo escrito a mano: `ls-remote` sobre
`phptravels/phptravels` da **`rc=128`** y el índice **422**, igual que
`gmilano/este-repo-no-existe-199`, mientras `valhalla/valhalla` da `rc=0` con 3.819 refs en la
misma corrida. ⚖️ **Diez pasadas con la declaración comercial y el árbol de código sin coincidir.**
**No se recomienda, y se escribe por qué en vez de omitirlo.**

🔑 **Y una distinción nueva que cambia la recomendación, no sólo el registro:**
`desarrollador011/RegistroNacionaldeTurismo` llevaba dos pasadas archivado aquí y en
`repos/trending.md` como **«NO EXISTE»**. Medido con el tercer eje (`199-D1`), **existe y está
VACÍO**: `rc=0`, **0 referencias**, índice `total_count=1`. Para un estudio que evalúa sobre qué
construir, *«no existe»* y *«existe y está vacío»* son **respuestas opuestas**: la primera cierra
la vía y la segunda dice que hay un nombre reservado, un propietario localizable y nada de código.
**Se corrige el registro sin añadir una fila nueva.**
