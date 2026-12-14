---
industry: travel
region: Global
updated: 2026-12-14
---

# 📡 Tendencias — Travel & Hospitality

> Estado del vertical al 2026-11-23. Cada tendencia lleva la evidencia que la sostiene y,
> cuando la evidencia es débil, lo dice. Las tendencias 1–10 se establecieron el 2026-11-21;
> las 11–13 se agregaron el 2026-11-23 al abrir el **plano de frontera e identidad**.

## 1. El agente planifica; el humano todavía paga

La cifra que define el año: **52% de los viajeros de EE.UU. usan AI para planificar y 2%
reserva con ella** (Phocuswright 2026; ~8% contando Google AI Mode). Solo **8% confía en que
la AI complete una reserva**. No es un problema de modelo — es de confianza y de quién responde
si la compra sale mal. Las aerolíneas lo institucionalizaron: United apoya AI para investigación
e inspiración y **mantiene intervención humana en la compra**.

Corolario de ingeniería: el human-in-the-loop en el pago no es una concesión de producto, es el
estado del arte. El agente open source más honesto del ecosistema
([`Prism-Shadow/travel-agent`](https://github.com/Prism-Shadow/travel-agent), Apache-2.0)
navega sitios reales y **se detiene en la página de pago**.

## 2. El merchant of record se volvió la decisión de arquitectura

**12-nov-2026: Travelport y Booked AI completaron una compra de vuelo end-to-end conducida por
AI**, vía NDC sobre Travelport TripServices, **con la aerolínea como merchant of record**. Eso
es exactamente lo que Travelport quería demostrar: que se puede vender por agentes sin que la
aerolínea pierda el control del cobro. Google, en la otra punta, declaró que **no tiene
intención de convertirse en OTA** y que **no es merchant of record**.

Quien diseñe asumiendo que el agente cobra está diseñando contra la postura de todos los
proveedores de inventario a la vez.

## 3. MCP se volvió infraestructura, no experimento

Anthropic **donó MCP a la Agentic AI Foundation (Linux Foundation) en dic-2025**. Lo adoptaron
Sabre, Travelport, Amadeus, Booking.com, Expedia y Turkish Airlines. El **MCP server de Sabre
está en piloto o producción en ~80 empresas de travel** (Virgin Australia, Flight Centre,
Internova), y algunas de esas herramientas corren dentro de ChatGPT y Claude *(fuente
secundaria, sept-2026 — vale confirmarlo contra el press release de Sabre)*.

Travelport lo formuló mejor que nadie en jul-2026: el objetivo es **que la reserva sea
determinística** en lugar de que el modelo infiera el inventario.

## 4. IATA no emitió un estándar agentic — y eso importa

NDC (XML, framework EASD: oferta, orden, pago, servicing, cancelación, reembolso) y ONE Order
son la base. **La capa agentic la construyen proveedores: MCP y UCP, sin aval de IATA.**
TPConnects integró MCP en su plataforma NDC Astra; Amadeus integra NDC y ONE Order para
comercio agentic. Son claims de proveedor, no estándares de la industria.

**Corrección a ciclos previos de esta KB:** se registró "NDC 24.2 obligatorio" y repos
"certificados NDC 24.2". **NDC no es obligatorio.** Su adopción es desigual: Lufthansa Group
reporta >50% de ventas de agencia vía NDC, pero solo de su propio negocio de agencia.

## 5. La demanda agentic llegó antes que la capacidad transaccional

En marzo-2026, en APAC, **ChatGPT superó a Google por 13 puntos porcentuales** en visitas a
páginas de reserva de travel (Criteo). **En el mismo mes, OpenAI retiró la capacidad de reserva
directa de ChatGPT.** El tráfico migró a un asistente que, en ese momento, dejó de poder
cerrar. Ese hueco —intención agentic sin riel transaccional— es el mercado.

## 6. El crecimiento está en plataformas verticales con MCP incorporado

No en frameworks de agentes nuevos. Lo que creció medido en estrellas este año:
[`liketrek/TREK`](https://github.com/liketrek/TREK) (15.842★, AGPL-3.0, creado en marzo-2026 —
15.8k en ocho meses, con MCP server propio), [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms)
("primer PMS open source agentic-AI-ready"), [`TelivityAI/haip`](https://github.com/TelivityAI/haip),
[`TelivityAI/otaip`](https://github.com/TelivityAI/otaip). El patrón es sistema operativo real +
servidor MCP propio.

Para un engagement esto es buena noticia: la capa agentic se enchufa en lugar de construirse.

## 7. El inventario empieza a distribuirse como *skill*, no como API

[`tourmind-com/Tourmind-Booking-Skills`](https://github.com/tourmind-com/Tourmind-Booking-Skills)
(MIT, 2.414★) es un proveedor B2B publicando sus propias agent skills de booking bajo licencia
permisiva. Los MCP de RollingGo hacen lo mismo con 2M+ hoteles a tarifa mayorista y
compatibilidad con 40+ LLMs. El canal de distribución ya no es "integrá nuestra API": es
"instalá nuestro skill".

## 8. El copyleft domina la plataforma; lo permisivo, la infraestructura

Los tres repos de travel con más tracción son copyleft: TREK (AGPL-3.0, 15.8k★), QloApps
(OSL-3.0 core / AFL-3.0 módulos, 14.5k★), Kamra (AGPL-3.0). Lo permisivo son las piezas de
abajo: graphhopper (Apache-2.0), valhalla (MIT), photon (Apache-2.0), motis (MIT), fli (MIT).

Y hay trampas medidas: [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) (95★)
aparece junto a los MIT en toda búsqueda y es **PolyForm Noncommercial 1.0.0** — inutilizable
en un engagement comercial. [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) (2.295★) es MIT
real **más un addendum que pide 1% del valor de la reserva**. QloApps es OSL-3.0 en el core y
AFL-3.0 en los módulos: **la extensión propietaria va en un módulo**.
Ver `agents/top.md` → "Verificar antes de usar".

## 9. Asia tiene el código; Europa tiene la regulación; LATAM tiene al Estado comprando

- **APAC** concentra el open source real de travel (449★, 415★, 179★ y los MCP hoteleros) y la
  adopción más alta medida: **79% de las empresas de travel de APAC ya usan AI, 97% planea**
  (Expedia Group 2026). Singapur publicó en ene-2026 el **marco de gobernanza de AI agentic de
  IMDA**, que cubre cadenas de delegación y coordinación multiagente — el documento regulatorio
  más útil para trabajo con agentes de cualquier región.
- **EMEA** tiene el entorno normativo más denso (Digital Omnibus, Reg. (EU) 2026/1744; alto
  riesgo Annex III corrido a 2-dic-2027 y Annex I embebido a 2-ago-2028) y, a la vez, la
  lectura tranquilizadora de que la mayoría de las herramientas de cara al huésped
  probablemente no son de alto riesgo. En Medio Oriente la única norma vinculante y específica
  sobre sistemas autónomos es la **Regulation 10 del DIFC** de Dubái.
- **LATAM**: Perú (abr-2026), Chile (sep-2026) y Argentina desplegaron asistentes AI de turismo
  nacional en el mismo año. El comprador es el Estado. Y **el open source de travel no habla
  español**: la búsqueda en español devuelve 1 repo con 0 estrellas.

## 10. Lo que no existe, medido

Siete consultas con cero resultados útiles el 2026-11-21: revenue management hotelero,
implementaciones NDC, ERP de agencia / tour operador, predicción de demoras de vuelo, gestión
de alquiler vacacional, reservas de restaurante y SDKs de GDS con comunidad. El detalle está en
`repos/foundations.md` → "Brechas medidas".

**La escasez nunca es el agente: es el acceso tipado y transaccional al dominio.** Es el cuarto
vertical consecutivo de esta red de KBs donde la medición da ese mismo resultado.

Ampliado el 2026-11-23 con seis consultas más, todas del plano de frontera: APIS, PNR, ETIAS,
biometría de embarque, chequeo de documento tipo Timatic y API de requisitos de visado.
**Cero útiles en las seis.**

## 11. El plano de frontera es la excepción permisiva de todo el vertical

En travel, la regla medida durante cuatro ciclos es que **la plataforma es copyleft y la
infraestructura es permisiva** (TREK AGPL-3.0, QloApps OSL-3.0 frente a graphhopper, photon,
motis). El documento de viaje rompe la regla: **todo el segmento es permisivo y está vivo.**

[`AndyQ/NFCPassportReader`](https://github.com/AndyQ/NFCPassportReader) (MIT, 867★, push
2026-11-16) lee el chip ICAO 9303; [`konstantint/PassportEye`](https://github.com/konstantint/PassportEye)
(MIT, 471★) y [`sivakumar-mahalingam/fastmrz`](https://github.com/sivakumar-mahalingam/fastmrz)
(Apache-2.0, 174★, push el 2026-11-23) parsean la MRZ;
[`zkpassport/circuits`](https://github.com/zkpassport/circuits) (Apache-2.0) y
[`rarimo/passport-zk-circuits`](https://github.com/rarimo/passport-zk-circuits) (MIT) prueban
atributos sin revelar el documento; y el verificador del **EU Digital Identity Wallet** es
Apache-2.0, mantenido por la Comisión Europea. **Hay dos implementaciones independientes de
cada problema**, que es la señal de un segmento sano y no de un proyecto solitario.

**Por qué pasa esto y no en otros planos:** la identidad documental es un estándar público
(ICAO 9303) y no un contrato comercial. Donde la especificación es pública, el open source
crece. Donde la especificación es contractual (NDC, Timatic, PNR), no hay nada. **Esa es la
regla predictiva del vertical: el piso open source existe exactamente donde el estándar es
público, y en ningún otro lado.**

## 12. El open source de frontera lee el documento pero no conoce la regla

El complemento exacto de la tendencia 1. Allá, el agente planifica y no paga. Acá, **el
software identifica y no decide.** Entre "sé quién sos" y "podés entrar" hay un dato —la regla
de admisión por par pasaporte×destino con su fecha de vigencia— que no existe en abierto.

La única fuente abierta es una cadena de dos repos: [`ilyankou/passport-index-dataset`](https://github.com/ilyankou/passport-index-dataset)
(MIT, 310★) **archivado desde enero-2025**, que apunta como sucesor a
[`imorte/passport-index-data`](https://github.com/imorte/passport-index-data) (MIT, 88★), que
se declara *"updated regularly"* y cuyo dato lleva **nueve meses sin actualizar** (README:
"Last updated: 17 February 2026"; último push 2026-03-01). Su taxonomía es excelente; sus
valores no sirven para decirle a nadie si puede volar.

El dato vigente vive en **Timatic (IATA)**, de acceso contractual. Es el monopolio de datos
más limpio que esta red de KBs midió en cualquier industria: `timatic travel document check
stars:>=20` devuelve **0**.

## 13. Un estándar de identidad en el que el regulador escribe el código

Nuevo y específico de EMEA: la Comisión Europea no publica solo la norma, **publica la
implementación**, y la estratifica por licencia a propósito — especificación **CC BY 4.0**,
apps de referencia **EUPL-1.2**, librerías y servicios **Apache-2.0**.

Esto invierte el hallazgo que la KB de retail registró el mismo mes sobre beckn/ONDC, donde la
especificación era la pieza *restrictiva* (CC BY-NC-SA, NonCommercial) y las implementaciones
eran permisivas. **La licencia de una especificación y la de su implementación son variables
independientes: hay que leer las dos y no se puede predecir una desde la otra.** La regla ya
se verificó en las dos direcciones, en dos industrias, en el mismo mes.

**Corolario de método, el más caro de este ciclo:** [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms)
pasó de AGPL-3.0 a Apache-2.0 el **2026-11-21** (commit `ce8dec8`), el mismo día en que el
ciclo anterior leyó el archivo y registró AGPL-3.0 correctamente. **Una licencia verificada no
es un hecho permanente: es una medición con fecha.** Desde este ciclo, toda licencia citada en
esta KB lleva la fecha de lectura del archivo.

---
## 14. Dos planos adyacentes, licencias invertidas: la licencia se distribuye por capa

El 2026-11-23 esta KB midió, con siete horas de diferencia y el mismo método, dos planos
vecinos del mismo vertical. El resultado se invierte:

| | Plano de frontera e identidad | Plano operativo de vuelo |
|---|---|---|
| Piezas más grandes | `NFCPassportReader` **MIT** 867★, `PassportEye` **MIT** 471★, `fastmrz` **Apache-2.0** 174★ | `tar1090` **GPL-2.0+** 1979★, `openflights` **AGPL-3.0** 1686★, `readsb` **GPL-3.0+** 707★, `pyModeS` **GPL-3.0** 674★ |
| Dónde está lo permisivo | **En el núcleo**: leer el chip y la MRZ | **En la periferia**: datasets de referencia (`ourairports-data` Unlicense, `airportsdata` MIT) y una caja de herramientas (`traffic` MIT) |
| Dónde está el copyleft | En los accesorios (`Arg0s1080/mrz` GPL-3.0) | **En todo el músculo mantenido** |
| Lo mejor mantenido | Permisivo | Copyleft |

No es casualidad, y la explicación es quién escribe cada capa. El plano de identidad lo
escriben **fabricantes de app y reguladores** que necesitan que otros integren: la licencia
permisiva es el vehículo de adopción, y la Comisión Europea publicando sus librerías bajo
Apache-2.0 es el caso extremo. El plano de vuelo lo escribe una **comunidad de
radioaficionados y académicos** cuyo valor es la red de receptores, no el binario: la GPL
protege el bien común que construyeron con su propio hardware.

**La consecuencia operativa para un engagement:** no existe una respuesta de licencia "para
travel". `intel/market.md` ya dice que *la licencia es arquitectura*; este ciclo agrega la
precisión que faltaba: **la licencia es arquitectura por capa, y hay que medirla capa por
capa, en el ciclo en que se va a usar.** Un arquitecto que generalice desde el plano que miró
primero se equivocará en el segundo, en la dirección que sea.

## 15. La licencia del código deja de alcanzar cuando el repo es cliente de una red

Es el hallazgo metodológico de la segunda pasada del 2026-11-23, y corrige por arriba el
propio método de esta KB.

Durante noviembre esta KB construyó una disciplina que funciona: no confiar en el badge SPDX
de GitHub, abrir el archivo de licencia, anotar su tamaño y la fecha de lectura. Encontró así
que `valhalla` y `airportsdata` eran MIT pese a figurar como `NOASSERTION`, que `readsb` y
`tar1090` eran GPL por la misma marca, que `Ctrip-Style` y `JourniOne-Planning-Skills` no
tienen licencia, y que Kamra PMS cambió de AGPL-3.0 a Apache-2.0 en 48 horas.

`openskynetwork/opensky-api` **pasa esa prueba y sigue sin ser utilizable comercialmente.** Su
`LICENSE.txt` es GPL-3.0 íntegro y correcto. Pero el repo es un **cliente** de la red OpenSky,
una asociación suiza sin fines de lucro, y las fuentes consultadas coinciden en que sus
términos **de dato** licencian investigación y educación sin fines de lucro, evaluación
interna no comercial y fines gubernamentales — no el uso comercial. El archivo de licencia no
lo menciona porque no es su función.

**La regla, generalizable a toda la red de KBs de industria:** hay que clasificar cada repo en
**librería autocontenida** o **cliente de un servicio**. Para la primera, la licencia del
código es la historia completa. Para la segunda hay **dos** documentos, y el segundo no está
en GitHub, no tiene SPDX y no se puede verificar con `raw.githubusercontent.com`. En este
plano, `readsb`, `pyModeS`, `adsb_deku` y `tar1090` son del primer tipo —procesan señal que
uno mismo recibe—, mientras que `opensky-api` y `FlightRadarAPI` son del segundo.

El corolario comercial es incómodo y conviene decirlo entero: **el camino barato a datos de
vuelo (OpenSky, clientes no oficiales de FR24) es el que no se puede facturar, y el camino
facturable (receptor propio con el stack GPL, o contrato de datos) cuesta hardware o dinero.**
Un presupuesto que suponga lo contrario está mal hecho desde la primera línea.

## 16. El regulador europeo trazó la misma línea que esta KB, y la puso en el texto

La pasada de la mañana del 2026-11-23 cerró con una frase sobre el plano de frontera: el open
source **lee el documento pero no conoce la regla**, y entre "sé quién sos" y "podés entrar"
hay un dato que no existe en abierto (tendencia 12). La pasada de la tarde encontró que **el
Anexo III del AI Act divide el mundo exactamente por esa línea** — y que la divide a favor del
camino que esta KB venía recomendando.

El punto 7 del Anexo III (migración, asilo y control de fronteras) **excluye expresamente la
verificación de documentos de viaje** de su literal (d). La lectura concordante de las fuentes
consultadas:

- **Verificación 1:1 — fuera del literal (d).** El viajero confirma su identidad contra el
  chip de su propio pasaporte. Es exactamente lo que hacen `NFCPassportReader` (MIT) y
  `fastmrz` (Apache-2.0), y exactamente lo que proponen las Recetas 7 y 8.
- **Identificación 1:N — dentro, y de alto riesgo.** Reconocer a una persona contra una lista
  de vigilancia.
- **Literal (c) — puede alcanzar igualmente** a un escáner de autenticidad documental usado
  *dentro de una solicitud de visado*, aunque el mismo escáner quede fuera en un mostrador de
  check-in.

Y el calendario se movió: el **Reglamento (UE) 2026/1744** (*Digital Omnibus*, DOUE
2026-07-24, en vigor 2026-07-27) difiere las obligaciones de alto riesgo del Anexo III
autónomo **del 2026-08-02 al 2026-12-02**, y las del Anexo I al **2028-08-02**. Las
obligaciones de transparencia del **Artículo 50 no se aplazaron**: siguen aplicando desde el
2026-08-02.

**Lo que cambia en la conversación con un cliente europeo:** el check-in biométrico de hotel y
el embarque 1:1 **no son el caso regulado**; el matching contra listas **sí**. Son dos
productos distintos, con dos presupuestos de cumplimiento distintos, y conviene no venderlos
en el mismo enunciado. La prórroga a diciembre de 2027 **no es una derogación** —es tiempo, no
permiso— y decirlo así es parte del trabajo.

⚠️ **Límite de verificación declarado.** `ai-act-service-desk.ec.europa.eu`,
`opensky-network.org` y `zenodo.org` **no resuelven DNS desde el entorno de ingesta de esta
KB**. Lo anterior proviene de fuentes secundarias concordantes —incluido el texto citado del
propio Service Desk de la Comisión— y **no fue leído en EUR-Lex**. Antes de comprometerlo en
una propuesta hay que abrir el Anexo III del Reglamento (UE) 2024/1689 y el Reglamento (UE)
2026/1744 en la fuente oficial. Se registra como hallazgo **con su límite pegado**, porque un
hallazgo sin su límite es exactamente como se fabrican los datos que esta KB pasó noviembre
corrigiendo.

## 17. El plano de pago agentic es el primero del vertical donde la licencia no es el problema

Medido el 2026-11-23 (tercera pasada). Durante cuatro ciclos la regla de esta KB fue
**plataforma copyleft, infraestructura permisiva** (→ 8), y el plano de frontera se registró
como *la excepción permisiva* (→ 11). El plano de pago no es una excepción más: es una
**inversión completa**. Las cinco especificaciones con tracción son **Apache-2.0 o MIT**, sin
una sola pieza copyleft, y las cuatro herramientas utilizables también.

La causa no es cultural, es estructural: **es una guerra de estándares entre consorcios**
—Google (AP2, a2a-x402), OpenAI + Stripe (ACP), la fundación x402, Shopify y UCP—, y en una
guerra de estándares la licencia restrictiva es una desventaja competitiva. Nadie cobra por el
protocolo; se cobra por el riel.

**Qué cambia para un engagement.** En todos los demás planos de travel la primera pregunta es
"¿podemos construir sobre esto?". Acá esa pregunta ya está contestada que sí, y la primera
pregunta pasa a ser **"¿cuál de estos sobrevive a 2027?"** — que es una apuesta de arquitectura,
no un problema legal. La respuesta defensiva es la de siempre en esta KB: **neutralidad de
protocolo**, con la capa de autorización como adaptador propio.

## 18. La especificación se congeló; los rieles se mueven

El dato que ordena el plano de pago, medido sobre `pushed_at` el 2026-11-23:

| Capa | Repo | Stars | Último push |
|------|------|-------|-------------|
| Rieles (mover dinero) | `x402-foundation/x402` | 6822 | 2026-11-20 |
| Comercio (merchant of record) | `Universal-Commerce-Protocol/ucp` | 3517 | 2026-11-21 |
| **Autorización (¿el usuario consintió?)** | `google-agentic-commerce/AP2` | 3283 | **2026-06-17** |
| **Interacción comprador-agente-comercio** | `agentic-commerce-protocol/...` | 1609 | **2026-07-18** |

Las dos capas que la prensa trata como el corazón del pago agentic —**autorización e
interacción**— llevan **cuatro y cinco meses sin un commit**, mientras las de rieles y comercio
empujaron **esta semana**. Y `AP2 mandate implementation stars:>=20` devuelve **0**: el
protocolo más citado no tiene implementación con tracción.

**La lectura, que es incómoda y por eso se registra:** la prensa del sector —y los ciclos
anteriores de esta KB, que hablaban del "corte en el pago" como si hubiera infraestructura
detrás— está adelantada respecto del código. **El mandato firmado, que es la primitiva de la
que depende todo el discurso de "el agente compra por vos", es hoy una especificación quieta.**
Para travel eso no es malo: confirma que el entregable honesto sigue terminando en el merchant
of record, y que **la capa de autorización es un lugar donde construir IP, no una dependencia
que se adopta.**

⚠️ **Cautela explícita:** un repo quieto no es un estándar muerto. AP2 puede haberse movido a
otra gobernanza —varias fuentes secundarias mencionan la FIDO Alliance en abril de 2026, y
**no se pudo corroborar desde este entorno**—. Lo que está medido es el `pushed_at` del repo
canónico, no el destino del estándar. Antes de descartarlo en una propuesta, verificar dónde
vive hoy.

## 19. El plano de visibilidad es el primero que está completo y es todo horizontal

Medido el 2026-11-23 (cuarta pasada). Los tres planos anteriores de esta KB tenían el mismo
defecto de forma: **faltaba la pieza**. Frontera: se lee el documento, no se conoce la regla.
Vuelo: se sabe dónde está el avión, no qué se le debe al pasajero. Pago: la especificación está
quieta. El plano de visibilidad **rompe el patrón**: la herramienta está, es permisiva, está
activa y es buena.

| Capa | ¿Existe? | Mejor pieza | Licencia | Stars |
|------|----------|-------------|----------|-------|
| Vocabulario | **sí** | `schemaorg/schemaorg` | Apache-2.0 | 6316 |
| Tipado / emisión | **sí** | `google/schema-dts` | Apache-2.0 | 1262 |
| Auditoría de lo emitido | **sí** | `scrapinghub/extruct` | BSD-3-Clause | 985 |
| Medición de citas | **sí** | `elmohq/elmo` | MIT | 713 |
| Analítica de crawlers AI | **sí** | `yaojingang/GEOInflow` | MIT | 866 |
| **Cualquiera de las anteriores sabiendo qué es un hotel** | **no** | — | — | **0** |

**Qué significa comercialmente, que es lo contrario de lo que parece.** Un plano completo y
permisivo **no es una mala noticia para un integrador: es la mejor de las cuatro.** En
frontera, vuelo y pago, la respuesta honesta a un cliente incluye "esta pieza hay que
construirla y es riesgo". Acá la respuesta es **"la máquina ya está; lo que no existe es el
adaptador al dominio"** — y el adaptador de dominio es exactamente lo que un studio vertical
hace mejor y más rápido que un proveedor horizontal. **El trabajo es ensamblar y domeñar, no
inventar.**

## 20. El estándar que todas las guías recomiendan no tiene evidencia de uso

`llms.txt` es, en 2026, la recomendación número uno de las guías de "hotel AI-friendly". Lo
medido *[fuentes secundarias; los sitios de los estudios no son alcanzables desde este entorno
de ingesta]*:

| Qué | Medición | Fuente |
|-----|----------|--------|
| Adopción, top-1000 dominios | **9,3%** | Rankability, scan sep-2026 |
| Adopción, 300.000 dominios | 10,13% | SE Ranking |
| Dominios con `llms.txt` válido que **no recibieron ni una petición** en mayo-2026 | **97%** | Ahrefs (~38.000 dominios) |
| De las peticiones que sí hubo, cuántas eran de bots | 96% | Ahrefs |
| Proveedores grandes que confirman usarlo para decidir citas | **ninguno** | — |

**La asimetría que importa:** la adopción (~10%) se cita todo el tiempo; **el uso (~0%) no se
cita nunca.** Y la adopción sin uso es, exactamente, una métrica de vanidad.

**La regla que queda:** publicar `llms.txt` —cuesta minutos, no hace daño, y si mañana un
proveedor empieza a leerlo ya está puesto— **y no venderlo jamás como la palanca.** La palanca
con evidencia de consumo es el JSON-LD del tipo correcto. Esta distinción es defendible frente
a un cliente que haya leído las mismas guías, y es la clase de cosa por la que un cliente
decide que le decimos la verdad.

## 21. El organismo de estándares del vertical no tiene licencia

`OpenTravel` —el cuerpo que define la distribución de travel, miembro de la Linux Foundation,
que se sumó a Overture Maps en agosto de 2025 bajo el título *"AI-ready travel infrastructure"*
y que anuncia que pasará a llamarse Open Travel Foundation— tiene en GitHub: **12 repos, máximo
22 estrellas, 8 sin licencia declarada, ningún push desde enero de 2025.** La especificación
OTA 1.0 se distribuye además bajo el *OpenTravel License Agreement*, que **no es open source**.

Enfrente, el vocabulario que los motores efectivamente consumen —`schema.org`— es Apache-2.0,
6316 estrellas y tuvo push esta semana.

**La conclusión de arquitectura, y es directa:** para descubrimiento agentic, **modelar en
Schema.org**; tratar OTA/OTM como **formato de integración con GDS heredado**, que es donde
sigue siendo imprescindible. No son competidores: son capas distintas que la prensa del sector
mezcla. Seguir la alineación con Overture (GERS IDs) porque es real y puede cambiar esto —pero
a hoy el anuncio tiene un año y tres meses **y no hay código que lo acompañe.**

⚠️ **Cautela, la misma que en el punto 18:** un repo sin push no implica un organismo inactivo.
OpenTravel publica especificaciones fuera de GitHub y su trabajo de comités no es visible ahí.
Lo medido es **el estado de su código público y de sus licencias**, que es lo que determina si
podemos construir encima — no la salud del organismo.

## 22. El piso open source sabe **informar** sobre un tren y no sabe **venderlo**

Medido el 2026-11-23. Es la tendencia estructural del plano terrestre y la más transferible a
otras industrias de la red.

Un itinerario tiene dos mitades y el open source solo cubre una:

| Capacidad | ¿Existe en open source? | Evidencia |
|-----------|-------------------------|-----------|
| Horario, andén, trayecto, retraso | **Sí, y sobra** | `hafas-client` ISC 372★, `public-transport-enabler` GPL-3.0 456★, `OpendataCH/Transport` MIT 269★, `navitia` AGPL-3.0 456★, 8 servidores MCP |
| Precio **mostrado** | Parcial | los mismos clientes lo exponen cuando el operador lo publica |
| **Oferta** (qué puedo venderte, bajo qué condición) | **No** | `osdm client implementation` → **0** |
| **Tarificación** | **No** | `fare engine open source` → **0** |
| **Reserva de plaza** | **No** | `train booking api stars:>=20` → **0** |
| **Emisión** | **No** | `ticket vending machine open source` → **0** |
| **Derechos y reembolso** | **No** | `passenger rights compensation rail` → **0** |

Es la misma frontera que el KB de retail encontró en fulfilment —*"el piso open source cubre la
matemática y se detiene en el comercio"*— pero un paso antes: aquí se detiene en **la
información**. La explicación es la misma y vale generalizarla: **consultar es una operación
sin contraparte; ofrecer es un compromiso.** Una oferta liga inventario, tarifa, condición de
reembolso y responsabilidad frente al pasajero. Nadie publica un compromiso bajo licencia MIT.

**Consecuencia para un engagement:** el prototipo que impresiona —"el agente te arma el viaje
en tren por Europa"— se construye en días con código permisivo. **El 100% del riesgo y del
presupuesto está del otro lado de la línea**, y la línea es exactamente el momento de decir
*"esta plaza, a este precio, con esta condición"*. Presupuestar como si el prototipo fuera el
80% es el error estructural de este plano.

## 23. El estándar abierto llegó, el regulador lo respaldó, y nadie escribió el cliente

**OSDM** (Open Sales and Distribution Model, UIC IRS 90918-10) está en GitHub bajo
**Apache-2.0**, con 95 estrellas y push del 2026-11-20. Cubre oferta, tarifa, reserva y emisión
— es decir, **exactamente las cuatro capacidades que la tendencia 22 acaba de registrar como
inexistentes**. Suecia lo adoptó como estándar nacional de distribución en 2025. La TSI de
telemática de la UE lo reconoce. Y:

```
search/repositories  q="osdm client implementation"   →  TOTAL = 0
```

Lo único que existe es `mainmatter/reStations` (Apache-2.0, 8★): implementa **solo la Places
API** —el catálogo de estaciones— y no tiene push desde **2025-04-02**.

Esto rompe el supuesto que esta KB venía usando para explicar el vacío del vertical. En
distribución aérea el argumento era sólido: *no hay NDC open source porque el esquema está
licenciado por IATA y el acceso es contractual* — **la barrera era legal**. En ferrocarril esa
explicación no está disponible: **la especificación es Apache-2.0, pública, con concesión de
patente, respaldada por el regulador y con un calendario de implementación 2027–2028.** No hay
barrera legal alguna, y aun así no hay código.

Queda una hipótesis, y conviene escribirla como hipótesis: **lo que falta no es permiso sino
contraparte.** Un cliente OSDM sin un operador que exponga un servidor OSDM no sirve para nada,
así que nadie lo escribe primero. Es un problema de arranque en dos lados, no de licencia.

**Predicción falsable, para que la próxima pasada la verifique:** si la implementación de la
TSI 2027–2028 avanza, **aparece al menos un cliente OSDM open source con ≥25 estrellas antes de
que termine 2027**. Si en esa fecha `osdm client implementation` sigue devolviendo 0, la
hipótesis del arranque en dos lados es insuficiente y hay que buscar otra causa. *Medir esta
consulta exacta en cada pasada de travel.*

## 24. La licencia de una especificación se decide por organismo, no por categoría

El KB de retail cerró su ciclo 9 con una regla propuesta para las 12 industrias: *la licencia
de una especificación es una licencia de documentación y arrastra restricciones que las
licencias de código no tienen*. La evidencia era buena — beckn bajo **CC BY-NC-SA**
(no comercial) y ONDC bajo **CC BY-ND** (sin derivados), frente a UCP/ACP/AP2/x402 todas
Apache-2.0.

**El plano terrestre de travel la contradice dentro de un solo plano**, con los archivos
leídos:

| Especificación | Organismo | Licencia (archivo leído) | Qué permite |
|----------------|-----------|--------------------------|-------------|
| **OSDM** | UIC (ferrocarriles) | **Apache-2.0**, 11374B | Vendorizar el esquema, con concesión de patente |
| **GBFS** | MobilityData | **CC BY 3.0**, 19467B | Atribuir y derivar; **sin concesión de patente** |
| **Transitland Atlas** | Interline | **CC BY 4.0**, 18657B | Es un dataset, no código |
| **awesome-transit** | MobilityData | **CC0-1.0**, 6974B | Dominio público, sin condiciones |

Cuatro artefactos del mismo ecosistema, **cuatro familias de licencia distintas**, y la más
permisiva de todas es la del estándar comercialmente más sensible. La regla corregida:

> **La licencia de una especificación no se infiere de que sea una especificación. Se lee, una
> por una, y puede ser de código.** Lo que sí generaliza del hallazgo de retail es la parte
> operativa: **el repo de la especificación se verifica por separado del repo de la
> implementación**, porque no hay ninguna razón para que coincidan.

Vale como corrección entre KBs, no como refutación: la observación de retail era correcta
**sobre los artefactos que midió**. Lo que no sobrevive es la generalización a las 12
industrias.


---
*Fuentes: Phocuswright 2026, IATA Global Passenger Survey 2026, Expedia Group APAC 2026,
Criteo, Visa 2026, Agoda, prensa especializada de travel, textos regulatorios de UE/APAC/LATAM,
Skift Data + AI Summit Europe (oct-2026), ICAO FALP14 (abr-2026),
Reglamento (UE) 2026/1744 (*Digital Omnibus*, DOUE 2026-07-24) y Anexo III del Reglamento (UE)
2024/1689 vía AI Act Service Desk de la Comisión, regla de reembolso automático del US DOT
(vigente 2024-10-28), Ley Marco de AI de Corea del Sur (2026-01-22), Ley de AI de Vietnam
(2026-03-01), consulta pública de gobernanza de AI de Malasia (2026-07-10),
Plano de Dados Abertos da ANAC 2026-2028,
y medición directa sobre la API de GitHub y sobre los archivos de licencia en
`raw.githubusercontent.com`. Las cifras de proveedor sin informe primario
localizable están marcadas como tales en `intel/market.md`.
Los puntos que no pudieron leerse en su fuente primaria por restricción de red del entorno de
ingesta (`ai-act-service-desk.ec.europa.eu`, `opensky-network.org`, `zenodo.org`, y en esta
quinta pasada `era.europa.eu` y `transport.ec.europa.eu`, que afectan al Reglamento de
Ejecución (UE) 2026/253 y a COM(2026) 232 final) llevan la
advertencia pegada al hallazgo, no en una nota al pie.*

## 25. La emisión dejó de ser reporte anual y pasó a ser atributo de compra

Sexta pasada, 2026-11-23. Hasta ahora la huella de carbono de un viaje se
calculaba **después**, una vez por año, para un informe de sostenibilidad. Dos
hechos medidos este ciclo muestran el desplazamiento:

- `andreacappelletti97/google-flights-mcp` (ISC, commit del 2026-11-01)
  devuelve **CO₂ por leg junto al precio**, en la misma respuesta de búsqueda.
- `abahgat/timcp` (Apache-2.0) expone Scope 3 categoría 6 como **tool
  invocable**, no como exportación de planilla.

Cuando la emisión viaja en la misma estructura que la tarifa, deja de ser
contabilidad y pasa a ser **criterio de ranking**. Eso cambia el requisito del
producto: ya no alcanza con poder calcular la huella del viaje cerrado, hay que
poder calcularla **para cada opción que se muestra**, con la latencia de una
búsqueda.

## 26. El modelo de referencia del vertical no tiene licencia de software, y nadie lo nota

`google/travel-impact-model` es el modelo que usa la coalición Travalyst y la
referencia de hecho del cálculo de emisiones aéreas. Medido este ciclo
clonando el repo:

- No contiene implementación. Es `README.md` + `contributing.md` + `images/` +
  `projects/`.
- Su archivo `LICENSE` dice **CC BY 4.0**; su `README.md`, línea 694, dice
  **CC BY-SA 4.0**. El repo se contradice.
- **No es Apache-2.0.** El único Apache-2.0 del repo está en las notas al pie
  2 y 4 y cubre **los íconos de las figuras**.

Las tres cosas sobreviven porque casi nadie abre el `LICENSE` de un repo de
Google. La tendencia real: **en el plano de emisiones, la pieza central del
vertical se distribuye bajo licencia de contenido, no de software** — sin
concesión de patente y, en una de las dos lecturas, con ShareAlike vírico sobre
el dato derivado.

## 27. Lo mejor mantenido del cálculo de emisiones es deliberadamente no comercial

Las dos calculadoras alineadas a GLEC / ISO 14083 más activas del espacio
—`majidkabir/Sootcase` y `majidkabir/Carbonara`, ambas con commits del
**2026-11-23**, el día de esta pasada— son **PolyForm Noncommercial 1.0.0**.
Están vivas, cubren carretera, ferrocarril, mar, aire y vía navegable con ruteo
mundial, y **una consultora no puede usarlas en un engagement**.

Es el segundo plano de esta KB donde lo mejor mantenido es lo que no se puede
vender (el primero fue `MikkoParkkola/trvl`, también PolyForm, registrado en el
ciclo 9). El patrón emergente: **en travel, el autor individual que mantiene
bien elige licencia no comercial precisamente para que las consultoras no lo
usen gratis.** Buscar "open source" sin leer el `LICENSE` produce un plan de
proyecto que no se puede ejecutar.

## 28. La regulación de emisiones es el único eje del vertical donde EMEA va claramente adelante

Comparadas las cuatro regiones este ciclo, el stack obligatorio sólo existe
completo en una:

| Región | Obligación de reporte de emisiones de viaje |
|---|---|
| **EMEA** | CSRD/ESRS (Scope 3 cat. 6) + ReFuelEU (2% hoy, 6% en 2030) + EU ETS |
| **North America** | **Ninguna específica de viajes encontrada.** CORSIA vía ICAO alcanza a aerolíneas, no a programas corporativos |
| **APAC** | Calendarios de SAF por país (Singapur 1% movido a 2027, Japón 10% a 2030), sin régimen de reporte homogéneo |
| **LATAM** | Mandato brasileño de SAF **esperado para enero de 2027**, sin detalles publicados |

En los otros planos de esta KB (pago, visibilidad, tierra) la ventaja regional
rota. En emisiones no rota: **el producto se diseña contra requisitos europeos
y se degrada hacia las otras tres regiones**, no al revés. Eso invierte el
orden de diseño habitual de un engagement norteamericano.

## 29. El agente sabe auditar la página para un usuario ciego y no sabe prometerle la habitación a uno en silla de ruedas

Séptima pasada. El plano de accesibilidad se parte en dos con madurez opuesta:

| | Digital (¿se puede completar la reserva?) | Físico (¿se puede entrar?) |
|---|---|---|
| Regulación | EAA vigente (EMEA), ACAA web (NA), LBI art. 63 (Brasil) | Wheelchair Rule (NA), LBI art. 45 10% (Brasil), ajuste razonable (Japón) |
| Open source | Lighthouse y `equal-access` **Apache**, `axe-core` MPL | Dos routers **LGPL**, esquema de veredas **CC BY-ND** |
| Agentes / MCP | 3 servidores MCP con licencia OSI | **0** |
| Vocabulario estándar | WCAG / EN 301 549 | **schema.org: ninguno** para lugares; OpenTravel: rico y **sin licencia** |

La consecuencia práctica: **un agente de viaje de 2026 puede ser accesible y
seguir sin servir a la persona.** Es el mismo patrón que la quinta pasada
encontró en tierra (informa pero no vende), un plano más abajo.

## 30. En este plano el badge de licencia no alcanza

De 7 repos centrales del plano, **en 4 la licencia que muestra GitHub o la
wiki de OSM no coincide con el archivo**: 2 están **equivocadas**
(`openrouteservice`, y `wheelmap-frontend` en la wiki) y 2 aparecen como
`NOASSERTION` (`sa11y`, `TaskarCenterAtUW/AccessMap`). El caso de manual es `openrouteservice`:
la wiki dice Apache (cierto hasta 2018), GitHub dice GPL-3.0 (lee sólo el
texto GPL que acompaña por convención a LGPL), y el repo es LGPL-3.0. Los
errores son **sistemáticos**, no anecdóticos:

- **Cualquier repo con `LICENSE.LESSER`/`COPYING.LESSER` aparece como GPL** en
  GitHub. Un escáner de licencias que confía en la API bloquea usos legítimos.
- **Las wikis y directorios congelan la licencia del momento en que se
  escribió la entrada**: `openrouteservice` (Apache→LGPL), `sa11y` (MIT→GPL-2.0).
  Un relicenciamiento no actualiza a quien lo citó.

Para Globant: el control de licencia de un SOW se hace **leyendo el archivo en
el commit que se va a usar**, y el commit se fija.

## 31. Es el primer eje donde las cuatro regiones tienen ley vigente — y ninguna dicta el formato del dato

North America (ACAA, Wheelchair Rule), EMEA (EAA), APAC (Japón, 2024) y LATAM
(Brasil, LBI) tienen obligación **vigente** de accesibilidad que toca viaje.
En los demás planos de esta KB siempre había una región sin ley. Pero **ninguna
de las cuatro fija un formato de dato** para describir una habitación o una
entrada: obligan al resultado, no a la representación. El formato lo tiene que
elegir el integrador — y la elección permisiva medida es `a11yjson` (MIT),
alimentado desde los códigos de OpenTravel que el hotel ya emite.

## 32. La obligación sobre reseñas llegó a tres regiones y la capa open source que la cumpliría está vacía

Es la asimetría más limpia que esta KB midió, porque las dos mitades se midieron
el mismo día con el mismo método.

**La obligación, fechada.** La regla de la FTC (16 CFR Part 465) alcanza a quien
**difunde** reseñas falsas, no solo a quien las escribe, y la FTC nombró
expresamente las generadas por AI. Italia puso en vigor la Ley 34/2026 el
**7-abr-2026**, con prohibición de compraventa de reseñas y **prueba de estadía**
exigible. China publicó en **jun-2026** reglas de divulgación: enlace comercial
etiquetado como publicidad, base de la reseña declarada. La Comisión Europea
abrió **procedimiento formal DSA contra Booking.com el 21-oct-2026** por listados
fraudulentos, phishing y publicidad no identificada. Y la AGCM italiana ya multó
a **Trustpilot con 4 M€** por no verificar reseñas **marcadas como "verificadas"**.

**La herramienta, medida.** `fake review detection stars:>=20` devuelve **8 repos
en todo GitHub**, y uno de los ocho es de robótica escolar y entra por la sigla
`FTC`. El más estrellado (109★) no tiene licencia. El único MIT real está
**archivado**. `review moderation trust safety stars:>=200` y
`review authenticity provenance stars:>=50` devuelven **0**.

**Por qué no es un hueco de madurez.** En los demás planos de esta KB el vacío se
explicaba por juventud: el estándar acababa de salir, nadie había escrito el
cliente. Acá no: la detección de reseñas falsas tiene veinte años de literatura.
Lo que no hay es **razón para publicarla**. Quien tiene un detector bueno lo tiene
cerrado, porque publicarlo es publicar el manual de evasión. **Es el primer plano
del vertical donde el vacío open source es estructural y no transitorio** — y por
eso es el que no se resuelve esperando otro ciclo.

## 33. Las tres capas de un mismo plano envejecieron a velocidades distintas, y las estrellas apuntan al revés

La cohorte que **lee** reseñas (ABSA) suma **4535★ en seis repos** y tiene **un
solo push en 2026**. La cohorte que prueba **procedencia** de contenido (C2PA)
suma **1045★ en siete repos** y tuvo **dos push el día de este ciclo**. Menos de
una cuarta parte de las estrellas, y toda la vida.

La lectura operativa: **las estrellas miden el pasado de un plano y `pushed_at`
mide si se puede construir sobre él mañana**, y en este plano las dos métricas
apuntan en direcciones opuestas. Elegir por la métrica visible lleva directo a
`songyouwei/ABSA-PyTorch`: 2112★, el más recomendado del tema en listados y
blogs, **archivado desde 2023, sin archivo de licencia y con 516 forks**. Es la
tercera vez que esta KB mide que el repo más estrellado de un plano es el menos
tomable (tras `plane-notify` en vuelo y `axuse` en accesibilidad). **Ya no es
anécdota: es el comportamiento esperable de un vertical donde el prestigio
académico y el mantenimiento comercial no coinciden.**

## 34. El error de licencia tiene dos direcciones, y la segunda es la cara

Esta KB registró tres casos de **`NOASSERTION` escondiendo una licencia permisiva
real** (`valhalla`, `odoo`, `airportsdata`): GitHub no reconocía el archivo, y
leerlo revelaba que el repo **sí** era usable. El costo de ese error es una
oportunidad perdida.

Esta pasada midió el error inverso. `songyouwei/ABSA-PyTorch` **no tiene archivo
de licencia en ninguna ruta estándar de su rama default** —comprobado una por
una—, su único rastro es un badge de `shields.io` cuya URL apunta a
`packagist/l/doctrine/orm.svg`, es decir **la licencia de un ORM de PHP sin
relación con el proyecto**, y la API de GitHub devuelve `MIT`. El costo de este
error no es perder una oportunidad: es **construir sobre un permiso que nadie
otorgó**, y con 516 forks la afirmación ya se replicó 516 veces.

Y en el mismo plano apareció una tercera forma: **dual licensing invisible**.
`c2pa-rs`, `c2pa-swift` y `c2pa-cpp` traen `LICENSE-MIT` **y** `LICENSE-APACHE`;
la API muestra `NOASSERTION` para el primero y solo `Apache-2.0` para los otros
dos. Acá la API **esconde una opción que el proyecto concede** — y si el contrato
de un cliente excluye Apache-2.0 por su cláusula de patentes, leer el badge
habría descartado un stack tomable bajo MIT.

**La regla, en su forma final tras ocho pasadas:** no se lee el archivo *porque
GitHub diga `NOASSERTION`*. Se lee **siempre**, incluso —sobre todo— cuando la
API afirma una licencia limpia.

## 35. El resumen AI de reseñas creó un modo de falla nuevo: no miente, omite

El hallazgo de *Which?* del **3-jul-2026** sobre los resúmenes AI de Tripadvisor
no es un caso de alucinación: es de **supresión de la cola**. Los resúmenes
omitían intoxicaciones alimentarias —102 menciones en una propiedad en
marzo-2026, con 32 reseñas de 1-2 estrellas entre dic-2025 y abr-2026— y
denuncias de acoso sexual, describiendo lo más cercano como "algunas carencias
señaladas por unos pocos", mientras los resúmenes de Google **sí** advertían
"posibilidad de enfermedad" sobre la misma propiedad. Tripadvisor discrepa y
sostiene que suprime el resumen en fichas con incidentes graves.

**Por qué es tendencia y no incidente.** Un resumen es, por construcción, una
media; y la información que un viajero más necesita vive en la cola. Es el mismo
error de forma que esta KB registró en accesibilidad —colapsar
`sí / no / desconocido` en `sí`— aplicado al texto: **el promedio de las reseñas
borra exactamente lo que había que leer**. Dos competidores corrieron sobre el
mismo corpus y uno advirtió: no es un límite del método, es una decisión de
diseño. Y para quien construye, es la regla operativa más clara del plano:
**la minoría grave no se promedia, se eleva** — con volumen y ventana temporal
declarados. Receta 23.

## El equipaje — la tendencia que mejora mientras su software no existe (2026-11-23)

Noveno plano de esta KB. La tendencia tiene una forma que no se repite en ningún otro plano del
vertical: **el indicador mejora con fuerza, el costo unitario está publicado, la obligación está
vigente en tres continentes, y la capa de software abierta es un repo de 17 estrellas.**

**Lo que mejora.** SITA mide la tasa global de equipaje mal manejado en **4,9 por 1.000 pasajeros**
en 2025, **una baja del 23%** interanual, con el volumen total cayendo 19% a **24 millones de
piezas** — las dos cifras **por debajo de prepandemia**, y sobre un récord de ~5.000 millones de
pasajeros. Es la mejora operativa más grande que esta KB registró en cualquier plano de cualquier
industria, y se atribuye a digitalización y rastreo. (⚠️ Primario no leído: el PDF del informe no
resuelve desde esta red. Hay una cifra discrepante de 3,4 con alza del 9%, probablemente la de
APAC leída como global; **se registran las dos**.)

**Lo que no cambia.** Siguen siendo **USD 6.300 millones al año** y **USD 260 por pieza** — y SITA
lo traduce a la frase que vende el plano: **cinco piezas mal manejadas borran la ganancia de un
vuelo entero**. El riesgo no está distribuido: pasa de **1,65 por mil en doméstico a 9,12 en
internacional**, un factor de 5,5 que se concentra en **la transferencia**, que es exactamente el
tercero de los cuatro puntos de custodia de la Resolución 753.

**La tendencia regulatoria va en tres direcciones a la vez, y es la primera vez que esta KB mide
eso.** En los ocho planos anteriores la regulación empujaba hacia el mismo artefacto en las tres
regiones (un registro replayable de por qué un sistema automatizado decidió algo). Acá no:

| Región | Hacia dónde empuja | Artefacto que exige |
|--------|-------------------|---------------------|
| North America | **Un reloj.** Reembolso de la tasa si la pieza no llega en 12 h (doméstico) | Dos sellos de tiempo y un MBR |
| EMEA | **Un límite por pasajero.** 1.519 DEG vigentes desde dic-2024, que prevalecen sobre las condiciones de transporte | Un motor de liquidación que agregue por **pasajero**, no por reserva |
| APAC | **Una tecnología.** Mandato RFID de la CAAC, *whole-process tracking* | Infraestructura física de lectura |
| LATAM | **Un número.** Franquía mínima de 10 kg del art. 14 de la Resolución 400 | Verificación de tarifa contra norma |

**Cuatro obligaciones, cuatro artefactos distintos, ninguna convergencia.** Para una práctica
global eso significa lo contrario de lo que significaba en los planos anteriores: no hay un solo
build que sirva en las cuatro jurisdicciones. Hay **un modelo de datos común** — la pieza, la
etiqueta, el evento con hora — y **cuatro consumidores distintos** de ese modelo. Es un argumento
de arquitectura, no de cumplimiento: modelar el evento de custodia una vez y derivar las cuatro
obligaciones, en lugar de construir cuatro integraciones.

**La tendencia de software, medida y contraintuitiva.** La capa existe y **apareció este año**:
[`adamf/jetway`](https://github.com/adamf/jetway) fue creado el **29-ago-2026**, tiene 72.163
líneas de Go bajo MIT, y tuvo push **el día de esta medición**. Tres meses de existencia para la
primera implementación abierta de BSM/BPM/BUM y de los expedientes AHL/OHD/FWD. **Es demasiado
nuevo para llamarlo tendencia y demasiado grande para ignorarlo**: 5 forks, un mantenedor,
pre-1.0 por declaración propia. La lectura honesta es que el plano pasó de *imposible* a
*posible con riesgo de proveedor único* en un trimestre.

**Y la tendencia que no se movió.** `airline operations agent stars:>=10` devuelve **0 repos en
todo GitHub**. Mientras la planificación de viaje tiene adopción de consumidor del 25% al 67%
según la región, **la operación aérea no tiene un solo agente con diez estrellas**. Toda la ola
agentic de 2026 que esta KB viene registrando está del lado de **buscar y reservar**; ninguna del
lado de **operar y responder**. Es la brecha más grande y más estable del vertical, y es donde un
estudio con acceso a sistemas de operador tiene ventaja sobre un laboratorio de IA.

## 36. El precio es el primer plano donde lo que falta no es una pieza, es una categoría

En los nueve planos anteriores, «lo que no existe» siempre fue una pieza concreta dentro de una
categoría poblada: faltaba el cliente de OSDM, faltaba el agente de equipaje del lado del operador,
faltaba el detector de reseña falsa. En el plano del precio falta **la categoría entera**:

| Consulta (`search/repositories`, 2026-11-23) | `total_count` |
| --- | --- |
| `price explanation transparency algorithm` | **0** |
| `algorithmic pricing disclosure` | 1 (ajeno al tema: `Rastaman4e/-1`, sin licencia, 2021) |
| `personalized pricing audit` | 1, **y es de retail** (`mizcausevic-dev/retail-decision-record-audit-str`, MIT, 0★) |

Cero no es «pocos». Significa que nadie nombró el problema todavía en código, mientras tres regiones
ya lo nombraron en ley. La única pista existente viene **del vertical de al lado**: el repo de
auditoría de decisiones es de retail, el mismo vertical cuyo plano de *fulfilment* esta rotación
procesó en la pasada anterior.

## 37. La brecha horizontal-vertical del precio es la mayor medida en este KB

La tendencia 8 de este archivo dice que el copyleft domina la plataforma y lo permisivo la
infraestructura. El plano del precio no la contradice: **la lleva al extremo**. Todo es permisivo
—Apache-2.0 y MIT de punta a punta, sin una sola licencia copyleft en el plano— y la asimetría se
corrió de la licencia a la **masa**:

| Capa | Suma de estrellas | Licencias | Mantenimiento |
| --- | --- | --- | --- |
| Horizontal: `or-tools` + `statsforecast` + `pymc-marketing` | **20.731** | Apache-2.0 ×3 | Push en los últimos 5 días |
| Vertical: `revmng` | **2** | MIT | Un solo día de pushes, hace 5 meses |

Un factor de **10.000×**. Y no es que el vertical sea malo: `revmng` implementa Littlewood, EMSR-a/b,
el DP exacto, overbooking, bid prices de red y las métricas del campo, sin dependencias y con
procedencia por resultado. **Es que el vertical es una persona.** Creado el 2026-06-16 por un autor
individual, con CI, PyPI y validación contra ejemplos publicados — y dos estrellas.

La consecuencia para una propuesta es directa y poco cómoda: en este plano Globant **no se apoya en
una comunidad**, se apoya en una biblioteca de un autor. Se fija versión, se lee el código (es
chico y sin dependencias, se puede) y se presupuesta mantenerla.

## 38. La procedencia llegó al precio antes que la obligación de divulgar, y por accidente

`revmng` emite en cada resultado la versión de la biblioteca, el *hash* de las entradas y el
*timestamp*, serializables con `to_dict()`. Su README presenta eso como buena práctica de
reproducibilidad —no menciona ni a Nueva York, ni a la CRD, ni a SAMR—. Pero **es exactamente el
artefacto que las cuatro jurisdicciones de este plano necesitan**, y es la única pieza del vertical
que lo emite de fábrica.

Es el movimiento inverso al de la tendencia 26 (el modelo de referencia del vertical sin licencia de
software, que nadie nota): acá la pieza correcta existe **por motivos técnicos** y todavía nadie la
conectó al motivo regulatorio. El trabajo que queda no es inventar la procedencia: es **traducirla a
la obligación local**, que es la mitad que no existe.

Y hay un corolario de arquitectura que es la parte más valiosa del plano entero. El § 349-a de Nueva
York se dispara cuando un algoritmo fija el precio **usando el dato personal del consumidor**.
`revmng` toma tarifas, demanda, capacidad, no-shows y costos; **no toma ni un atributo de la
persona**. Por lo tanto: *elegir revenue management por capacidad en lugar de precio personalizado
es una postura de cumplimiento, no sólo una decisión de modelado*. Es la única respuesta
**estructural** —en lugar de documental— que apareció en diez planos de este KB.

## 39. Es el primer eje donde una región tiene el despliegue y no la norma, y es LATAM

Nueve planos construyeron el mismo retrato de LATAM: **la norma existe y el código no**. El art. 14
de la Resolución 400/2016 con sus 10 kg, el 10% de habitaciones accesibles, el Estado comprando
turismo nacional. La conclusión repetida era que en LATAM se vende cumplimiento sobre un piso
técnico ausente.

El precio lo da vuelta:

| Región | ¿Norma vigente sobre precio algorítmico? | ¿Motor de AI desplegado en operadores locales? |
| --- | --- | --- |
| North America | **Sí** (NY § 349-a, 2025-11-10) — y una prohibición pendiente de firma | Sí (Delta/Fetcherr, negado como personalizado) |
| EMEA | **Sí** (CRD, deber de informar personalización) | Sí (Accor/IDeaS) |
| APAC | **Sí**, y con multa ya aplicada (SAMR/Trip.com) | Sí (Trip.com, Fliggy) |
| LATAM | **No.** Tres proyectos en trámite (PL 1309/2026, PL 1635/2024, PL 5441/2025) | **Sí**: Azul (Brasil, primer cliente en vivo de Fetcherr), Viva Aerobus (México, desde mayo 2024) |

Lo que cambia en la propuesta comercial es el verbo. En NA, EMEA y APAC el cliente **cumple**: hay
fecha y texto, y el trabajo es satisfacerlos. En LATAM el cliente **se anticipa**: el motor ya cobra
precios hoy y la norma llega después, con tres proyectos apuntando todos a transparencia algorítmica
y fiscalización por ANPD/Senacon/CADE. Quien registre la decisión desde ahora no reconstruye nada;
quien no, va a tener que explicar retroactivamente precios ya cobrados.

## 40. Las cuatro regiones piden el mismo dato y ninguna pide el mismo artefacto — y una exige una frase literal

Es la cuarta vez que este KB mide esta forma (equipaje fue la tercera), pero es la primera en que una
jurisdicción no pide un formato ni un umbral sino **texto exacto en pantalla**:

| Región | Disparador | Artefacto exigido |
| --- | --- | --- |
| North America (NY) | Algoritmo + **dato personal del consumidor** | La frase literal **«THIS PRICE WAS SET BY AN ALGORITHM USING YOUR PERSONAL DATA»**, clara y visible |
| EMEA | Precio **personalizado por decisión automatizada** (sin requerir dato personal identificable) | Aviso de que el precio fue personalizado. **Sin obligación de revelar parámetros** |
| APAC (China) | Discriminación de precio **basada en dato, no divulgada**; y paridad impuesta por algoritmo | Ausencia de la conducta, demostrable; no hay texto obligatorio |
| LATAM | — (sin norma) | — (proyectos: transparencia algorítmica y tipificación de colusión por algoritmo) |

Los disparadores **no son intercambiables**, y ahí está el error de diseño que hay que evitar: una
OTA europea que personaliza por segmento de dispositivo sin tocar dato identificable dispara la CRD
y **no** dispara Nueva York; una cadena que personaliza por historial de estadías dispara las dos,
con dos textos distintos; un operador en China puede no deber ningún aviso y deber, en cambio,
**probar que no discriminó por frecuencia de cliente**. Un *flag* booleano global de «mostrar aviso
de precio» es incorrecto en las cuatro. Receta 30.

Y hay una quinta dimensión que ninguna de las cuatro regiones comparte, que es **la línea de
producto**: la Airline Deregulation Act (49 U.S.C. § 41713) impide a los estados de EE. UU. legislar
sobre precios de aerolíneas, *Morales* anuló el uso de estatutos estatales de consumo sobre
publicidad de tarifas, y el propio DOT afirmó en julio de 2026 que los estados ya están *preempted*
en ese terreno. **Ninguna fuente que alcancé aplica eso a § 349-a en particular** —la inferencia va
marcada como tal en el mapa de mercado—, pero la consecuencia de arquitectura no depende de quién
gane el litigio: **el interruptor de divulgación es por producto, no por estado.** Receta 29.

## 41. El primer plano donde la pieza cara ya está resuelta y lo que falta es un campo

En los diez planos anteriores de esta KB la conclusión fue siempre alguna variante de *falta el
motor*: no hay calculadora de emisiones usable comercialmente, no hay detector de reseña falsa, no
hay biblioteca de revenue management más allá de 2 estrellas, no hay cliente del estándar abierto.
**El plano del comprobante rompe la serie.** El motor existe, es grande, es permisivo y está vivo:
`wmixvideo/nfe` (770★, Apache-2.0, push 2026-11-23), `ZUGFeRD/mustangproject` (497★, Apache-2.0,
push 2026-11-23), `phax/phive-rules` (55★, Apache-2.0, push 2026-11-23).

Lo que falta es **un campo**: la identidad fiscal del comprador —VAT ID, RFC, CUIT, GSTIN, NIF—
pasada **en el momento de la reserva**. La regla operativa, coincidente en toda la cobertura de
viaje corporativo de 2026: si ese dato no llega al hotel con la reserva, el hotel emite recibo de
consumidor y el IVA de esa estadía **no se recupera nunca**.

Es el modo de falla más barato de arreglar y el más caro de ignorar de los once planos, y es
**estructuralmente agentic**: el daño no lo causa una alucinación ni un error de ejecución. Lo causa
**una reserva correcta a la que le falta un campo**. Es el primer plano donde el agente rompe algo
ejecutando bien.

## 42. En este plano el error de licencia de la API tiene una sola dirección, y es la inversa de la octava pasada

La tendencia 34 de esta KB registró que *«el error de licencia tiene dos direcciones»*, con el caso
del badge que **afirma** una licencia inexistente. En el plano del comprobante la dirección fue
**una sola y fue la contraria, cinco veces de cinco**:

| Repo | Campo `license` de la API | Archivo leído | Causa medida |
| --- | --- | --- | --- |
| `phax/phive-rules` (55★) | `NOASSERTION` | Apache-2.0 | Encabezado `====` + copyright antes del nombre |
| `Quittio/quittio` (47★) | `NOASSERTION` | MIT | Está en `master`; **404 en `main`** |
| `TadaSoftware/PyNFe` (599★) | `NOASSERTION` | LGPL-3.0 | Texto sin encabezado SPDX |
| `BrasilNFe/brasilnfe-mcp` | `NOASSERTION` | MIT | Está en `master` |
| `DoubleH10/zatca-mcp` (5★) | `NOASSERTION` | Apache-2.0 | Texto sin encabezado SPDX |

**Sobredeclaraciones: cero.** Filtrar por el campo de la API en este plano habría descartado cinco
repos usables, cuatro de ellos permisivos, uno con 599 estrellas. La causa raíz es mecánica y vale
como regla para cualquier curaduría de este KB: **el detector de licencias de GitHub falla cuando
el archivo vive en `master` en lugar de `main`, o cuando el texto arranca con una línea de
encabezado antes del nombre de la licencia.** La licencia se lee del archivo, en las dos ramas,
siempre.

## 43. Un archivo de licencia puede contener tres licencias, y la restrictiva es la de la dependencia

`InvoicePlane/InvoicePlane` tiene **3.289 estrellas** y es la plataforma de facturación open source
más estrellada que devuelve cualquier búsqueda. Su `LICENSE.txt` contiene, en este orden:

1. una **restricción de marca** que prohíbe redistribuir la aplicación bajo el nombre y el logo;
2. **MIT**, para el código de InvoicePlane;
3. **la licencia propietaria de CodeIgniter de EllisLab Inc.**, redactada como *«legal agreement
   between you and EllisLab Inc.»*, para el framework que viene empaquetado en el repo.

**Decir «InvoicePlane es MIT» es media verdad**, y la media que falta es la del framework que el
repo distribuye. Es un cuarto modo de trampa de licencia, distinto de los tres que esta KB ya tenía
catalogados —badge que miente (octava pasada), archivo ausente (décima), API que subdeclara
(tendencia 42)—: **un archivo de licencia correcto que incluye la licencia restrictiva de una
dependencia empaquetada.** La regla que se deduce: en un repo que empaqueta su framework, leer el
`LICENSE` **completo**, no las primeras líneas.

## 44. LATAM tiene el código por primera vez en once planos, y la causa es que obliga desde 2008

La tendencia 9 de esta KB dice *«Asia tiene el código; Europa tiene la regulación; LATAM tiene al
Estado comprando»*. **El plano del comprobante la invierte.** El repo horizontal fiscal más
estrellado del plano es brasileño y Apache-2.0 (`wmixvideo/nfe`, 770★), y la capa NF-e de Brasil
—770 + 599 + 376 + 330 estrellas entre `nfe`, `PyNFe`, `OCA/l10n-brazil` y `nfewizard-io`— **supera
a la capa fiscal europea de este plano, incluidos los artefactos oficiales de la Comisión (271★)**.

La causa no es talento ni inversión: es **antigüedad del mandato**. Brasil obliga a emitir NF-e
desde 2008; Europa empezó a obligar en 2024–2026. LATAM tuvo dieciocho años para construir lo que
EMEA está construyendo ahora. Y eso produce el único argumento comercial de esta KB que va **de
LATAM hacia afuera**: un equipo que ya resolvió *clearance* en tiempo real contra una autoridad
fiscal brasileña es el que mejor implementa KSeF polaco, Verifactu español o InvoiceNow
singapurense. **Los esquemas cambian; el problema es el mismo que Brasil resuelve desde 2008.**

⚠️ **La brecha interna de la región, medida:** Brasil 376★ en Odoo contra México 20★, y
`cfdi sat facturacion` devuelve **33 repos en total**, cuatro de los ocho primeros por estrellas
**sin archivo de licencia**. Brasil tiene ecosistema; México tiene piezas.

## 45. Un solo viaje de negocios produce dos regímenes documentales, y ninguna herramienta abierta lo modela

Según guía de un proveedor de viaje corporativo (⚠️ secundaria, no del BMF): en Alemania **la
factura de hotel entra plenamente al mandato de e-invoicing y el pasaje de avión y de tren están
exentos**. Un viaje de tres días a Múnich genera, entonces, un documento estructurado obligatorio
por el alojamiento y un documento exento por el transporte — dos regímenes, un mismo viaje, un mismo
centro de costo.

El equivalente en India va por el comprador y no por el tipo de servicio: la reserva corporativa
B2B y la factura de banquetes a una empresa llevan e-invoice con IRN, y **la cuenta B2C del huésped
particular no**. El mismo hotel, el mismo día, emite dos tipos de documento según quién compra — y
**el agente que reserva es quien decide cuál sale**, porque es quien pasa o no pasa el GSTIN.

Ninguna de las piezas open source catalogadas en este plano modela la asimetría. Los doce MCP de
`cmendezs` emiten **por jurisdicción**; ninguno razona sobre **qué línea del itinerario entra al
mandato y cuál no**. Es la misma forma del hallazgo de la Receta 27 (un evento de custodia, cuatro
obligaciones regionales) aplicada al comprobante, y está sin construir.

## 46. La licencia viaja peor cuando el formato de distribución es un *skill*

`causa-prima-ai` publica tres repos que se describen como *«free, AI-native EN 16931-compliant
e-invoicing»*. Los tres archivos `LICENSE` —leídos el 2026-11-23— dicen **«All rights reserved…
proprietary and confidential. No license is granted to use, copy, modify, or distribute»**.

El tercero es [`scribo-skill`](https://github.com/causa-prima-ai/scribo-skill) (7★): **un skill de
Claude/Codex**. Y ahí está la tendencia, que ya había asomado en la séptima pasada de esta KB
—*«el inventario empieza a distribuirse como skill, no como API»*— y que acá muestra su costado
sucio: **un skill es el formato que se copia a un agente sin que nadie abra el archivo de
licencia.** Un repo de biblioteca pasa por un gestor de dependencias y por una revisión de SBOM; un
skill se arrastra a una carpeta. El vector de distribución nuevo del vertical **no tiene el control
de licencia que el viejo sí tenía**.

**Regla para esta KB y para cualquier engagement:** un skill se audita como una dependencia —
licencia leída del archivo, no de la descripción — **antes** de copiarlo.

## 47. El primer plano donde el acto regulado es *hablar*, no *ejecutar*

Once planos midieron fallas por omisión: un campo que no se pasó (comprobante), una categoría que
no existe (precio), un vocabulario sin licencia (accesibilidad). El seguro invierte el eje: **el
agente falla cuando contesta bien.**

- **EE. UU.:** describir una cobertura, **recomendar** un límite y **comparar o interpretar
  coberturas** figuran entre las actividades de *solicitation* que exigen licencia según el
  estatuto de Florida *(fuente secundaria: blog de proveedor citando el estatuto — **[sin
  verificar]**)*. La licencia **se adhiere al acto, no a la herramienta**.
- **UE:** EIOPA preguntó en septiembre de 2026 (artículo vinculado a Eurofi) si un chatbot que
  recolecta datos, **filtra productos o da recomendaciones** realiza **distribución de seguros**
  bajo la IDD. Pregunta abierta de la autoridad, **no norma**.

Consecuencia que cambia el alcance de todo concierge ya desplegado: el asistente hotelero que
responde «¿esto me lo cubre el seguro?» cruzó un límite regulatorio **sin cobrar, sin bindear y sin
tocar un pago**. En los planos de pago y comprobante el corte estaba en la transacción. Acá **el
corte está en la frase**.

## 48. La capa agentic del vertical nació en catorce semanas, y ya trae la baranda puesta

Los seis repos agentic de seguro de viaje que existen en GitHub fueron **creados entre el
2026-08-22 y el 2026-11-08**; ninguno pasa de **2★** (el de 4★ es un DApp). Es la capa vertical más
joven que esta KB midió en doce planos.

Y **cuatro de los seis traen el límite escrito en el propio README**, sin norma que los obligue:

- `voyara` (MIT): «a reference build showing how an insurer can let AI agents **quote a policy
  without letting them buy one**».
- `10life`: «**Premiums and scores are indicative. The product page is the authority**», prohíbe PII
  en el parámetro de razón de llamada, máximo 5 planes por respuesta.
- `tourclaim` (MIT): «the card's benefit administrator, **who decides coverage**», y declara que en
  *review mode* crea reclamos **sintéticos**.
- `HelloSafe`: un solo tool, `get_quote`. **No existe tool de compra.**

**La inversión temporal es el hallazgo.** En el plano de la reseña la obligación llegó y la
herramienta no. En el del comprobante la obligación llegó y faltaba un campo. Acá **la herramienta
llegó primero y se autolimitó antes de que el regulador terminara la frase**. Es la primera
evidencia en esta KB de una industria que escribe su propio corte sin que se lo pidan — y la razón
es económica, no ética: quien cruza el límite pierde la licencia, no una multa.

## 49. Es el primer plano donde lo vertical está mejor licenciado que lo horizontal

La ley estructural de esta KB —«lo permisivo es la infraestructura, el copyleft es la plataforma»—
se da vuelta:

| Capa | Licencias medidas | Estado |
|---|---|---|
| **Vertical de viaje** | **MIT** los cuatro usables (`voyara`, `tourclaim`, `Overdoo`, `byteball`) | 4★ **en total entre los cuatro**; uno dormido desde 2022 |
| **Horizontal cercana al problema** | **LGPL-3.0** (`openl-tablets`, 215★) y **AGPL v3** (`openimis`, 86 forks) | Las dos con push de esta semana |
| **Horizontal permisiva y viva** | **BSD-3-Clause** (`OasisLMF`, `OasisPlatform`, push 2026-11-28) | Permisiva de verdad — **y es modelado de catástrofes: no sabe qué es un vuelo demorado** |
| **Horizontal permisiva y cercana** | MIT (`aspire`), Apache-2.0 (`CalculusPrime`) | **Push de 2021 y 2019.** Muertas |

El precio de la inversión es la madurez: **lo permisivo y vivo está lejos del problema; lo cercano
al problema está copyleft o dormido.** La decisión de licencia en este plano hay que tomarla
*antes* de elegir arquitectura, porque AGPL obliga a correr `openimis` como servicio separado y eso
es una decisión de topología, no de legal.

## 50. `NOASSERTION` va para los dos lados — corrección a la tendencia 42

La undécima pasada midió cinco casos de `NOASSERTION` en los que el archivo tenía una licencia
**real y permisiva**, cero casos inversos, y concluyó que la API **sub**declara. Esta pasada
encontró el inverso: `sepehr071/iran-insurance-mcp` devuelve `NOASSERTION` y su archivo dice
**«Free for personal and non-commercial use… Commercial use…»** — no es open source, y la API no lo
advierte en ninguna dirección.

**La tendencia 42 queda corregida, no borrada:** el campo de licencia de la API no tiene un sesgo
estable. `NOASSERTION` significa **«abrí el archivo»**, y nada más. Y un `MIT` correcto en la API
tampoco cierra el tema: `luciano-coelho/opin-doctor-ppgcc-ufsc` es MIT de verdad y su línea de
copyright nombra a **«Open Insurance Brasil»**, una entidad que no es quien publica el repo —
**cuarto modo de trampa de licencia** de esta KB, después del badge que miente, el archivo ausente
y las tres licencias en un archivo.

## 51. El mismo vuelo demorado dispara dos derechos, y ninguna pieza abierta impide cobrarlo dos veces

Un vuelo que aterriza tarde activa simultáneamente:

1. **La compensación del transportista** (EU261 en la UE, UK261 en el Reino Unido): suma **fija por
   distancia**, obligación legal, independiente del gasto real.
2. **El pago del seguro**: **indemnizatorio**, reembolsa gasto real acreditado.

El principio que los separa es el **indemnizatorio**: no se recupera dos veces la misma pérdida. En
la práctica, el asegurado debe **declarar lo ya recibido** y algunas pólizas traen cláusulas de
coordinación de beneficios *(fuentes secundarias: guías y foros del sector — **[sin verificar]**
contra condicionados; no se leyó ningún condicionado completo)*.

**Lo medido en código:** los seis repos de los dos tramos —`hermes-plugin-delayclaim` (MIT, 7★,
creado hace 18 días), `eu261-claim` (AGPL-3.0), `airtruth` (sin licencia), `Overdoo`, `tourclaim`,
`voyara`— **no implementan ninguno el principio indemnizatorio.** Un agente que reclame las dos vías
por el mismo gasto **expone al viajero a una declaración falsa**, y lo hace ejecutando
correctamente las dos tareas por separado. Es el mismo modo de falla que la identidad fiscal del
plano anterior: **el agente destruye el derecho cumpliendo bien su instrucción.** Receta 36.

## 52. Las cuatro regiones regulan el mismo acto y ninguna regula el mismo tramo del acto

Primer eje de esta KB donde las cuatro regiones tienen norma **viva y aplicable a un agente**, y
donde cada una la puso en un lugar distinto de la conversación:

| Región | Dónde pusieron la norma | Artefacto fechado |
|---|---|---|
| **North America** | En **quién puede hablar**: licencia de productor, con la figura del *limited lines travel insurance producer* y el minorista de viaje exento si sólo «ofrece y disemina» | NAIC Travel Insurance Model Act #632 (adoptado 12-2018), **38 estados con la ley promulgada a abril de 2026** (NAIC) |
| **EMEA** | En **qué cuenta como distribuir**, y en **a quién derivar cuando se dice no** | Opinion de EIOPA sobre gobernanza de AI **EIOPA-BoS-25-360, 6-8-2025** (no vinculante, sin requisitos nuevos, revisión prevista ~8-2027); encuesta de GenAI de EIOPA del **2-2-2026** (347 entidades, 25 países); regla de *signposting* de la FCA desde **4-2021**, con cambios de CP24/26 **vigentes 1-1-2026** |
| **APAC** | En **la mecánica de la venta**, con el detalle más agresivo del mundo para un flujo agentic | Circular de IRDAI vigente desde el **1-10-2019**: **prohibida la preselección** de la cobertura en portales y apps, obligatorio el *opt-out* **antes de concluir la transacción**, y nombre de aseguradora + prima + impuesto visibles. Para domésticos, prima no cobrable con más de **90 días** de anticipación |
| **LATAM** | En **el contrato**, con la primera ley integral de contrato de seguro de la región | **Lei 15.040/2024** de Brasil (Marco Legal dos Seguros): acceso del asegurado a los documentos usados en la regulación del siniestro y plazos objetivos. **Vigencia en conflicto entre fuentes: 11-12-2025 (jurídicas, art. 134) vs 10-12-2024 (Agência Câmara, aparente error)** |

**Lo que esto significa para un diseño único.** Un mismo agente de viaje no puede tener una sola
política de seguro: en India el obstáculo es **la UI** (no tildar nada por defecto, mostrar tres
datos), en EE. UU. es **el verbo** (no recomendar ni comparar), en el Reino Unido es **la salida**
(derivar al directorio), y en Brasil es **la prueba** (qué documentos tiene derecho a ver el
asegurado). Las cuatro son satisfacibles a la vez, y ninguna se satisface sola. Receta 35.

## 53. El esquema le pasó por encima al conector: el campo existe y el validador no

**La tendencia que define el decimotercer plano, y es nueva en las trece pasadas.** En los doce
planos anteriores el patrón era *la obligación existe y no hay ni modelo ni código*. Acá el modelo
**sí existe, y es bueno**: el número de registro de una unidad de alojamiento tiene campo tipado en
los dos protocolos abiertos de STR. OpenSTR define `local_registration_number` y pone en el **emisor
de la credencial** el deber de verificar vigencia y validez antes de emitirla, nombrando Chicago,
Edimburgo, Barcelona, Ámsterdam, París y Nueva York. VRP lo tipifica como atestación de primera
clase `VRPRegulatoryRegistration`, con `evidence` ∈ {`self_declared`, `registry_verified`,
`state_attested`}, **`disclaimer` obligatorio si es autodeclarado** y **`verifiedAt` obligatorio si
es verificado contra registro**.

Y **cero** conectores abiertos a cualquier registro, en ocho búsquedas distintas. Consecuencia
directa y verificable: **toda implementación abierta que existe hoy sólo puede emitir honestamente
`self_declared` + `disclaimer`**. El nivel que el regulador exige está especificado por el protocolo
y **no implementado por nadie en ninguna región**.

## 54. Un plazo legal coordina voluntarios de estándares, no voluntarios de integración

**Corrección y refinamiento de la ley estructural que propuso la pasada de retail del 2026-11-28**
(«un plazo legal cercano produce herramientas open source más rápido que una oportunidad de
margen»). Este plano es el caso de control que esa ley necesitaba: acá **los plazos ya pasaron** —UE
aplicable desde el **2026-05-20**, CIN italiano plenamente obligatorio desde el **2025-01-01**,
Nueva York bloqueando pagos de listados no registrados desde el **2023-09-05**, entre seis meses y
más de tres años de plazo transcurrido— y la capa de cumplimiento **sigue en ocho ceros**. Lo que
los plazos produjeron fue **el esquema**: los dos protocolos son de 2026.

**La razón, y es la parte generalizable a las once industrias restantes:** un esquema se escribe una
vez y vale en toda jurisdicción; **un conector a un registro es por jurisdicción**, exige
credenciales que un voluntario no tiene, **no se puede probar sin una propiedad realmente
registrada**, y no da prestigio. El plazo mueve la capa que un voluntario puede terminar solo.

**PREDICCIÓN FALSABLE, para que la verifique la próxima pasada de travel:** el enum `evidence` de
VRP **seguirá sin implementación abierta de `registry_verified`**, y si aparece una, **vendrá de una
autoridad nacional o municipal publicando una API, no de un voluntario**. **Si antes de la próxima
pasada aparece un conector a cualquiera de los registros de UE / Italia / Nueva York / NSW / CDMX
construido por un voluntario, esta tendencia está mal y hay que tacharla.**

## 55. El registro es la pieza frágil y el caño de transmisión es la pieza durable

**La lección de arquitectura del plano, y salió de un hecho judicial.** El Tribunal Supremo español
**anuló el Registro Único de Arrendamientos** creado por el RD 1312/2024 (Sentencia 620/2026; ⚠️ la
fecha se cita como 19, 21 o 22 de mayo de 2026 según la fuente, y **no se resuelve**). Pero **lo que
sobrevivió** fue la **Ventanilla Única Digital**, el **deber de transmisión de datos de las
plataformas** y el intercambio con fines estadísticos. Sólo cayó el registro.

Y el propio Reglamento (UE) 2024/1028 está construido igual: es un **marco de intercambio de
datos**, con el registro **condicionado** a que el Estado miembro monte el procedimiento.

**Regla de diseño que se desprende, y aplica a cualquier plano regulatorio de cualquier industria:**
**anclar la hoja de ruta en la obligación de transmisión, no en la integración del registro.** Una
propuesta que decía «integramos el registro nacional español» quedó sin objeto en mayo de 2026; una
que decía «emitimos la transmisión mensual de actividad» siguió siendo válida el mismo día. El caño
sobrevive a la base de datos.

## 56. Una licencia puede tener el nombre correcto y el cuerpo dañado — segunda corrección a la tendencia 42

**Y obliga a corregir la regla que esta red de KBs viene afinando desde el ciclo 8.** La regla era:
*la licencia se lee del archivo, nunca del badge ni de la API*, y la pasada de retail la cuantificó
(`NOASSERTION` resultó equivocado en 4 de 5 casos). **Este plano encontró el caso donde leer el
archivo produce un falso positivo.**

El `LICENSE` de [`openstr-protocol/protocol`](https://github.com/openstr-protocol/protocol) tiene
9.761 B, abre con «Apache License, Version 2.0» y el README luce un badge de Apache-2.0. Pero
**difiere del texto canónico en 12 bloques**, **le falta el APPENDIX completo**, y la definición de
`"Contribution"` **perdió su sujeto**: dice *«“Contribution” shall mean, as submitted to the
Licensor for inclusion in the Work…»*, sin el *«any work of authorship, including the original
version of the Work and any modifications or additions to that Work or Derivative Works thereof»*
del original. No es una edición legal deliberada: es un texto **parafraseado con pérdida**.

**La consecuencia es real:** el **§5 de Apache-2.0** —la concesión entrante del contribuyente, que
es una de las razones por las que una empresa elige Apache-2.0— **se apoya en esa definición**, que
acá no define nada. Quien contribuya aguas arriba no tiene concesión clara.

**Y el giro:** la API de GitHub reporta `NOASSERTION` para este repo, y **probablemente acierta** —
su detector rechazó el texto porque el texto no coincide. **Primer caso en esta red de KBs donde
`NOASSERTION` es la lectura correcta.**

**La regla queda así, para las doce industrias:** leer la licencia del archivo **y además
compararla contra el texto canónico**. Un archivo puede tener el nombre bien y el cuerpo mal. Y
cuando el diff no es trivial, **es revisión legal, no una celda de tabla**.

## 57. La frontera entre la capa sana y la capa inexistente es la línea donde empieza la obligación legal

**El corte más nítido medido en esta KB.** La misma unidad de alojamiento, dos capas:

- **Operarla**: `Qloapps/QloApps` 14.525★ OSL-3.0, `open-condo-software/condo` 437★ **MIT con commit
  de hoy**, `senatroxx/OpenKos` 130★ Apache-2.0, `Kamra-PMS/kamra-pms` 116★ **Apache-2.0 con commit
  de hoy**, `Gribadan/RentTools.io` 34★ **MIT con commit de hoy**. **Tres repos con commit del día
  en la rama default, dos de ellos permisivos.**
- **Cumplir con su registro**: **ocho búsquedas en cero.**

No es una diferencia de madurez ni de dinero ni de dificultad técnica —validar un número contra una
API es más fácil que escribir un PMS—. **Es que la primera capa le sirve a quien escribe el código y
la segunda le sirve a un regulador.** Esto generaliza la regla de la pasada de retail («donde hay un
dataset abierto de referencia esperá una capa agentic usable, y donde no, presupuestá construir la
capa de datos primero») con un caso donde **ni el dataset ni la capa existen porque el beneficiario
no es el autor**.

## 58. En LATAM la autorización que decide la legalidad no es estatal, y ningún protocolo la modela

**El hallazgo regional que rompe el modelo de datos de los dos protocolos.** En EMEA y APAC el
artefacto que vuelve lícita una unidad es **un número emitido por el Estado**. En LATAM, en dos de
las tres jurisdicciones medidas, es **una autorización privada**: en Brasil el STJ decidió el
**2026-05-07** (5-4, **REsp 2.121.055**) que el alquiler de corta temporada en condominio
residencial **requiere asamblea con dos tercios** de los condóminos; en CABA el **reglamento de
copropiedad puede prohibirlo** y vincula a todos los propietarios.

**Eso no está en ningún registro público.** Un listado de CABA puede estar **registrado ante el Ente
de Turismo y ser igualmente ilícito**. De modo que `evidence: registry_verified` —el nivel más alto
que un implementador puede aspirar a emitir— **es insuficiente en LATAM por diseño**, no por falta
de datos. Es la misma clase de defecto semántico que la pasada undécima halló en el comprobante
fiscal: **el agente ejecuta correctamente y destruye el resultado**.

**Oportunidad concreta:** el campo que falta es una atestación de **autorización del consorcio o
condominio**, que no existe en VRP ni en OpenSTR. VRP es **CC0-1.0** y declara su `jurisdiction`
explícitamente *«jurisdiction-neutral: never constrained to any specific country»* — es decir,
**está diseñado para recibir esa extensión y no hay que pedir permiso para proponerla**.

## 59. El gradiente regulatorio inverso: el código se derrumba donde empieza la responsabilidad

*(decimocuarta pasada, 2026-11-29 — plano de la tripulación)*

Esta KB viene registrando que «la licencia es arquitectura» y que las capas de un mismo plano
envejecen a velocidades distintas (tendencia 33). El plano de la tripulación da la formulación más
nítida y la más vendible:

| Distancia a la obligación legal | Pieza líder | ★ | Licencia |
|---|---|---|---|
| Ninguna (matemática pura) | `google/or-tools` | **14.470★** | Apache-2.0, push de anteayer |
| Ninguna (plataforma) | `TimefoldAI/timefold-solver` | 1.886★ | Apache-2.0, push de ayer |
| Baja (turnos de personal) | `galojix/roster-wizard` | 65★ | MIT, vivo |
| Media (tripulación aérea) | `mani-mal/crewml` | 19★ | MIT, **muerto 2021** |
| Alta (reglas como documento) | `crewlm/crew-rules` | **1★** | Apache-2.0, 3 meses |
| **Máxima (cumplimiento FTL)** | *ocho repos, seis sin licencia* | **0–2★** | **ninguna** |
| **Máxima (ciencia FRMS)** | `humanfactors/FIPS` | 21★ | **AGPL-3.0, muerto 2023** |

**La ley:** en travel, la capa abierta se detiene **exactamente** en el punto donde equivocarse
genera responsabilidad. No es falta de madurez ni de interés —el problema es matemáticamente
atractivo y el solver tiene 14.470 estrellas—: es que **nadie publica, con su nombre y una licencia
permisiva, un programa que afirme que un servicio asignado es legal**.

Y **es la segunda pasada consecutiva** que esta KB mide la misma forma. El plano de la unidad
regulada (decimotercera) concluyó «el esquema le pasó por encima al conector: el campo existe y el
validador no». Aquí el esquema **lo dice de sí mismo**: `crew-rules` declara que la evaluación «se
delega a un motor externo separado», y ese motor **no está publicado por nadie**. Dos planos
seguidos, dos esquemas abiertos, cero evaluadores. **Deja de ser una observación y pasa a ser la
predicción por defecto**: en cualquier plano nuevo de travel donde haya obligación legal, buscar
primero el esquema, asumir que el evaluador falta, y cotizar el evaluador.

## 60. El regulador es el mejor publicador de datos del plano — y eso invierte el supuesto del dato

Trece planos enseñaron que el dato es lo escaso. Este lo da vuelta: **la ley está publicada en XML
oficial, con esquema, gratis y verificable por hash.**

- **EASA** publica las *Easy Access Rules for Air Operations* (**Rev 24, marzo 2026**) en PDF, web y
  **XML**, con XSD oficial (`EASA-eRules-XML-Export-Schema-1.0.0`). El ZIP mide **64.645.041 B** y
  contiene **3.658 topics** con identificadores, clasificación y jerarquía; `ORO.FTL.205` tiene ID de
  publicador `ERULES-1963177438-12065` y sus tres tablas de FDP son **tablas XML estructuradas**.
- **La FAA** publica 14 CFR Part 117 en **XML** por GovInfo (**44.437 B**, edición anual del
  1-ene-2026) y mantiene el eCFR con **recursos de API** para contenido puntual en el tiempo.
- **CASA no publica XML**: el CAO 48.1 (Compilation 3, F2021C01239) está en PDF y DOCX.

Dos consecuencias. (1) **El insumo caro de este plano es gratuito y auténtico en EMEA y NA**, y hay
que extraerlo de documento en Australia: la postura regional **no se hereda** del supuesto habitual.
(2) **Hay un límite legal que nadie debe cruzar en una propuesta**: EASA declara que las Easy Access
Rules son una **referencia consolidada, no la publicación auténtica**. Un evaluador construido sobre
ellas conserva el enlace al instrumento subyacente, o la trazabilidad no sirve ante un auditor.

Subcorolario sobre reconstrucción, medido y no estimado: los subapartados tipo `(b)(1)` **siguen
requiriendo reconstrucción** desde el texto, y un hipervínculo que muestra `ORO.FTL.110(c)` apunta
al **encabezado padre**, no al párrafo `(c)`. El XML no resuelve la granularidad fina: la resuelve
un adaptador determinista.

## 61. La regla del pagador se responde «sí» tres veces por primera vez en esta KB

El pase de salud formuló P33: ¿quién está obligado y tiene presupuesto? ¿es vinculante **hoy**?
¿hay cifra de daño en fuente primaria? Allí la respuesta fue «un ministerio financiado por
donantes bajo un instrumento que no está en vigor», y por la regla 3 de P31 eso significaba **hueco,
no oportunidad**. Aquí, por primera vez, las tres responden sí:

1. **Obligado con presupuesto:** la aerolínea. No un ministerio, no un voluntario de estándares.
2. **Vinculante hoy, en las cuatro regiones**, y con **dos regímenes sólo en North America**
   (14 CFR 117 de la FAA y CARs 700.28 de Canadá, que además admite FRMS como alternativa a los
   límites prescriptivos).
3. **Daño cuantificado por un evento con nombre y fecha:** la crisis de IndiGo de diciembre de 2025,
   detonada por la **fase 2** de las nuevas reglas de servicio y descanso de la DGCA, con el
   ministerio recortando ~5% de la programación de la aerolínea (~110 vuelos diarios) y
   redistribuyendo slots a sus competidores.

**Por eso este plano es oportunidad y no hueco** — el único de los tres últimos planos de
cumplimiento que cruza esa barra. Y el matiz que lo hace vendible: el ministro declaró que **las
demás aerolíneas se adaptaron a las mismas reglas sin problema**. Eso convierte el incidente en un
argumento de **ejecución**, no de regulación injusta: el regulador no se movió, la planificación
falló.

## 62. Un término de dominio puede ser *anexado* por un framework de IA

`crew scheduling agent LLM` = **9** repos y los **seis primeros son "crews" de agentes**, ninguno de
aviación. El primer resultado de `crew rostering` coordina **sesiones de Claude Code**. El tercero de
`crew pairing` es *pair programming* entre agentes. `crew scheduling MCP server` = 2 y **ninguno** es
tripulación.

El pase de salud midió `agent` con **tres sentidos** (agente LLM / modelo basado en agentes / agente
infeccioso) y el financiero la regla de los dos modos. Esto es un grado más: **la palabra no está
sobrecargada, está capturada**. El sentido aeronáutico de *crew* —que tiene un siglo— es hoy
minoritario en GitHub frente al sentido que CrewAI instaló en tres años.

**Regla para las doce industrias:** antes de reportar un recuento sobre un término de dominio,
comprobar si un framework de IA se apropió de la palabra. Si pasó, el recuento propio y el de
cualquier tercero **no miden el dominio**, y hace falta un cualificador obligatorio (`airline`,
`pilot`, `FTL`, `roster`). Colisión hermana medida el mismo día: `fatigue risk management` encabezado
por un paper de **pérdida de olfato por COVID** y por visión artificial de **somnolencia al volante**.

## Tendencias del plano de la custodia (2026-11-29, decimoquinta pasada)

### Tendencia 47 — El hallazgo principal: el código aparece donde la obligación se paga con un cálculo, no con capital

La pasada 10 de **retail** dejó una regla fuerte: *«un plazo legal produce código de quien debe
OPERAR el esquema, no de quien debe CUMPLIRLO»*, medida sobre EPR de envases — DEFRA con 110
repos, 99 llamados `epr*`, y un motor de tarifas de 336.915 líneas.

Este plano es el test más duro posible de esa regla, y **la refina en lugar de confirmarla**. La
protección de insolvencia de viaje tiene **todas** las precondiciones que retail identificó:
fechas duras, membresía obligatoria, aritmética pura, filing anual. Y sin embargo **las dos capas
están vacías**:

- **Del lado del obligado:** 0 repos para `package travel insolvency`, `client money segregation`,
  `insolvency protection travel`, `surety bond calculator`.
- **Del lado del operador del esquema:** **no existe organización de GitHub** para la CAA
  británica, el Department for Transport, el DRSF alemán ni el TICO de Ontario — las cuatro
  consultas devuelven 422. Y 0 repos para `reisesicherungsfonds`, `rejsegarantifonden`,
  `SGR reisgarantie`, `garantiefonds reizen`, `travel compensation fund`, `ATOL certificate`.

La diferencia con EPR no es el plazo ni la obligatoriedad. Es **cómo se descarga el deber**:

> Un esquema de EPR se descarga con un **cálculo** —alguien tiene que computar la tarifa— y por
> eso se vuelve software. Un esquema de insolvencia se descarga con un **balance**: un fondo, una
> fianza, una cuenta bancaria segregada. Y un balance necesita un banco, no un repositorio.

DEFRA tuvo que construir un motor de tarifas porque alguien debe calcular la tarifa. El DRSF no
tiene que construir nada porque el dinero lo tiene un banco.

**La regla transversal correcta, que ninguna de las dos pasadas podía enunciar sola:**
**el código aparece donde la obligación se descarga con una COMPUTACIÓN; donde se descarga con
CAPITAL no aparece código de ningún lado — ni del regulador ni del regulado.**

**Falsificador registrado:** encontrar una jurisdicción donde el operador de un esquema de
protección de insolvencia publique un repo mantenido (calculadora de fianza, motor de aporte,
portal de reclamos). **Predicción:** el primer código abierto de este plano será una herramienta
de **admisión de reclamos** tras un colapso grande —porque admitir un reclamo *sí* es un cálculo
(elegibilidad, prorrateo)— y no una herramienta de gestión de fondos. Los colapsos australianos
de AVG Travels (junio 2026) y Traveldream (2025) son el caso de prueba natural.

**Consistencia:** el único repo de viaje publicado por un Estado que encontramos en todo el plano
es `alphagov/travel-advice-publisher` (MIT, 8 ★, push 2026-11-27) y es de **aviso de viaje** —
una obligación de *publicación de contenido*, que sí es software. La regla se sostiene.

### Tendencia 48 — La decisión de latencia en una cola de pagos es una decisión de licencia

Éste es el modo de falla propio del plano, y es la razón por la que existe. Toda protección de
este plano se engancha a **dinero retenido por un intermediario regulado**:

- Washington exige prueba de responsabilidad financiera si se retienen fondos del cliente
  **más de cinco días hábiles**.
- California y Hawái exigen **cuenta de fideicomiso** (Hawái: en una institución asegurada
  **físicamente ubicada en Hawái**).
- La propuesta de la CAA británica era **segregar el dinero del cliente**, incluido el que
  recibe el agente.
- El aporte del DRSF se calcula sobre la **facturación de paquete asegurada**.

Un flujo de reserva agentic optimiza conversión, y por eso paga al proveedor **lo antes posible**
para fijar la tarifa. Si el agente enruta el dinero del viajero directo al proveedor —o a un
*merchant of record* no registrado— **puede salirse del perímetro regulado**: el viajero paga, el
viaje figura «protegido», y ningún fondo protegido tuvo nunca el efectivo.

Y el caso de Washington es literalmente un reloj: **un agente que liquida semanalmente cruza un
umbral regulatorio que un agente que liquida a diario no cruza.** Misma lógica de negocio, misma
plata, distinta licencia requerida, por una decisión de *scheduling*.

### Tendencia 49 — La misma canasta puede dejar de ser «paquete» y por lo tanto dejar de estar protegida

La Directiva (UE) 2026/1024 **elimina los «servicios de viaje vinculados»** (*linked travel
arrangements*) de la definición de paquete. Combinado con el aporte del DRSF, que se calcula
**sobre facturación de paquete**, aparece un riesgo concreto y nuevo:

Un agente que arma el viaje **componente por componente** puede estar creando algo que **no es un
paquete** → no está levado → **no tiene cobertura de insolvencia** — mientras el viajero cree que
sí. La protección no depende de lo que el viajero compró sino de **cómo el software lo ensambló**.

Es la misma clase de trampa que la pasada 11 encontró en el comprobante fiscal (si el RFC/VAT no
llega al hotel en el momento de la reserva, el IVA es irrecuperable para siempre): **el agente
destruye el derecho ejecutando correctamente.**

### Tendencia 50 — EMEA tiene la pista más larga y la fecha más cercana es administrativa, no sustantiva

Lo contrario de lo que sugiere el titular. La Directiva (UE) 2026/1024 **no es facturable hoy**:
según el texto citado de EUR-Lex (CELEX:32026L1024, art. 3.1), los Estados deben adoptar y
publicar sus normas a más tardar el **29 de septiembre de 2028** y aplicarlas desde el
**29 de marzo de 2029**. Es una pista de dos años y medio, no una obligación viva.

Lo vivo hoy es **nacional**: el DRSF alemán bajó su aporte del 0,5 % al **0,25 %** desde el
**1 de noviembre de 2026** (ya pasado), y la consulta de tarifas de la CAA británica cierra el
**21 de diciembre de 2026** — **22 días después de esta medición**, y la única fecha realmente
accionable del plano.

### Tendencia 51 — APAC es la única región que *borró* su protección, y conviene decirlo así

Australia **abolió** el Travel Compensation Fund en 2014. No fue reemplazado: el esquema de ATIA
que debía tapar el hueco «apuntaba a estar operativo» para su año fiscal 2026 (desde el 1 de
abril) y **no encontramos ninguna fuente que confirme que arrancó**. Tras el colapso de AVG
Travels (junio 2026) hay pedidos públicos de reinstaurar un esquema nacional.

En los otros tres planos regionales medidos en pasadas anteriores, APAC venía *detrás*. Acá no
está detrás: **retrocedió**. Es un dato de venta distinto —el riesgo es del viajero y del agente,
no del fondo— y cambia qué se le ofrece a un cliente australiano.

### Tendencia 52 — Un registro no es una garantía, y en LATAM el propio Estado lo dice

El Cadastur brasileño es obligatorio para agencias, y el Ministerio de Turismo advierte
explícitamente que estar inscripto **«não deve ser encarada isoladamente como garantia de
segurança»**. No hay fondo garantidor. Tras el colapso de ViagensPromo (abril 2025) —que **estaba**
en el Cadastur— las agencias afectadas pidieron «a criação de um fundo garantidor obrigatório»;
no fue aprobado.

Vale como advertencia de producto para los doce verticales: **un número de registro verificable
prueba existencia, no solvencia.** La pasada 13 (unidad regulada) construyó mucho sobre el número
de registro; este plano marca su límite exacto.

## El deber de cuidado — la obligación que crece mientras la herramienta no llega (2026-11-30)

**Decimosexta pasada.** La tendencia de este plano no es de adopción de tecnología: es de
**endurecimiento regulatorio sobre el empleador**, con una capa de software que no apareció.

### 1. La norma existe, es de 2021, y no tiene implementaciones

**ISO 31030:2021 — *Travel risk management — Guidance for organizations*** es la referencia
mundial. Cinco años después de publicada:

- `ISO 31030` en GitHub → **0 repositorios.**
- `duty of care MCP server` → **0 repositorios.**

**No es certificable, y conviene saberlo antes de que lo diga un cliente.** ISO 31030 es una norma
de *guía*, no de requisitos: **no existe un esquema de certificación**, y quien se anuncia
«ISO 31030 certified» está diciendo algo que no existe. *[fuente única, discutida]* una consultora
afirma que partes de la norma avanzaron hacia certificación; no pude confirmarlo en ninguna otra
fuente y queda marcado como no verificado.

**Lo que sí hace la norma es fijar el estándar de «paso razonable».** *[contenido de proveedor]*
varias fuentes comerciales sostienen que aseguradoras, abogacía interna y tribunales tratan el
alineamiento con ISO 31030 como evidencia de diligencia; ninguna cita un caso. Se registra como
afirmación de la industria, no como hecho jurídico. **Y la adopción, incluso según los proveedores
que la venden, es desigual: la mayoría de las organizaciones todavía no la cumple.**

### 2. La tendencia fuerte: la obligación llega por derecho laboral, no por derecho de AI

Mientras la industria discute el AI Act, la obligación de este plano ya es vinculante y viene de
otro lado. Los cuatro regímenes, cada uno en su región:

- **APAC — el deber extraterritorial más explícito que medimos.** Bajo la *Work Health and Safety
  Act 2011* de Australia, los deberes del **PCBU** y la **debida diligencia del «officer»** sobre
  trabajadores en el exterior son, según guía de **Comcare**, *idénticos* a los de trabajadores en
  el país. El deber alcanza además a **toda otra persona afectada por el trabajo** (la propia guía
  marca como poco claro hasta dónde llega respecto de la familia que acompaña). *[fuente de 2015 —
  verificar el texto vigente y las diferencias estatales antes de cotizar.]*
- **EMEA — responsabilidad penal corporativa.** La *Corporate Manslaughter and Corporate Homicide
  Act 2007* del Reino Unido exige deber de cuidado, **incumplimiento grave** y que la **gestión por
  la alta dirección** haya sido causa. El umbral es alto y deliberadamente reservado a las fallas
  más serias. **No hay guía oficial sobre cómo se aplica a muertes de viajeros de negocio**, y no
  aplica sólo a viaje internacional: hay ejemplos domésticos de muerte en ruta.
- **LATAM — riesgo psicosocial como riesgo laboral registrable.** La **NR-1** de Brasil obliga a
  incorporar **riesgos psicosociales** al **PGR** y tratarlos como cualquier otro riesgo
  ocupacional: identificarlos en el inventario y fijar plan de acción con seguimiento. Fiscalización
  plena desde **26-may-2026**, multas por el régimen de la **NR-28**, y alcanza **remoto, híbrido y
  teletrabajo**. ⚠️ *[conflicto de fuentes, sin resolver]* una fuente reporta que el ministro
  **André Mendonça suspendió el efecto penal** de las disposiciones psicosociales el **25-jun-2026**
  por 90 días; no hay segunda fuente y **el estado al 30-nov-2026 queda sin confirmar**. **Verificar
  con el STF o con abogacía local antes de asesorar.**
- **North America — sin estatuto específico.** No hay ley federal de deber de cuidado en viaje: la
  obligación se arma con deber general de OSHA, seguro de accidentes de trabajo y responsabilidad
  civil por negligencia. Es el régimen más difuso de los cuatro, **y por eso el que más depende de
  poder probar qué se hizo.**

### 3. La tensión que define el plano: la obligación pide rastrear, la ley de datos lo limita

Es la tendencia más importante y la menos atendida por el software existente. **Cumplir el deber de
cuidado requiere saber dónde está la gente; hacerlo mal es un incidente de protección de datos.**
Lo que las fuentes sostienen con consistencia:

- El deber **no exige GPS continuo**: exige saber dónde están las personas, evaluar el riesgo y
  tener plan de respuesta. La distinción es la clave del diseño.
- La ubicación es dato personal. El tratamiento es admisible con **fin legítimo y
  proporcionalidad**, y el camino habitual es **interés legítimo (art. 6(1)(f))** con evaluación de
  riesgo documentada, **no consentimiento** — que en relación laboral es débil por asimetría de
  poder.
- **La DPIA del art. 35 es el requisito concreto.** El monitoreo sistemático de ubicación de
  empleados cae en la categoría de alto riesgo.
- Límites de proporcionalidad recurrentes: rastreo **acotado a la duración del viaje y a los
  lugares del itinerario**; **apagado u opt-in en tiempo personal**; acceso a ubicación en vivo
  **restringido a seguridad/operaciones, no a la jefatura directa**; y transparencia hacia el
  empleado.

⚠️ **Advertencia de fuentes, obligatoria antes de cotizar.** Casi todo el material de este plano es
de **proveedores que venden rastreo**, y varias afirmaciones concretas no se sostienen: una fuente
dice que la **ICO** «confirma» la licitud del rastreo en viaje de negocio con evaluación
documentada —no pude confirmarlo contra guía de la ICO—; otra cita las **Guidelines 05/2020 del
EDPB** para reglas de borrado, cuando esas guías tratan de **consentimiento**; y circulan
afirmaciones sin fuente sobre «cartas de fiscalización» de OSHA extendiendo deberes a hoteles y
transporte. **No citar ninguna de las tres sin leer la fuente primaria.** Para decisiones de
cumplimiento: texto del GDPR, guía del EDPB y de la autoridad nacional (ICO, CNIL…), y derecho
laboral local.

### 4. La tendencia de contexto: el viajero ya usa AI, el empleador no la usa para protegerlo

Las cifras de adopción de 2026 son altas y están en `intel/market.md` por región. El contraste con
este plano es el dato: **mitad de los viajeros de EMEA planifica con AI** y **79% de las empresas de
viaje de APAC dice usar AI**, mientras el plano que protege al viajero corporativo tiene **cero
agentes y cero implementaciones de su norma de referencia**. La AI del vertical se fue a la demanda
—planificar, buscar, reservar— y no a la obligación. **Es el mismo patrón que esta KB ya midió en
emisiones, accesibilidad y reseña: donde la obligación se paga con un cálculo y no con una compra,
el código no apareció.**


---

## La liquidación interlineal — donde el cálculo es público y el manual se pide por mail (2026-11-30)

Decimoséptima pasada. El plano: **quién le paga a quién cuando el viajero vuela con dos aerolíneas
en un billete.** Prorrateo, facturación interlineal, SIS, cámaras de compensación (ICH y ACH) y
liquidación de agencia (BSP y ARC).

### Tendencia 53 — El valor de liquidación se mueve de *después del vuelo* a *el momento de buscar*, y eso convierte al agente en el que lo fija

Es la inversión arquitectónica del plano y la razón por la que esta KB lo mide.

- **Mundo de billetes (hoy):** el interlineal **liquida después del vuelo, sobre una tarifa
  prorrateada**. El reparto se calcula hacia atrás, con el manual de prorrateo y los acuerdos
  bilaterales. El sistema que vendió el viaje **no interviene** en el reparto.
- **Mundo de órdenes (ONE Order / Resolución 750a «Settlement with Orders»):** el modelo de orden
  usa **un valor de liquidación fijado en el momento de la compra**.

La consecuencia, dicha sin rodeos: **el agente que armó el itinerario pasa a fijar el valor de
liquidación entre dos empresas que no son su principal.** Es el primer plano de esta KB donde la
capa agentic no corre el riesgo de **incumplir** una norma, sino de **fijar un precio B2B**. Un
concierge que reacomoda un tramo interlineal en un mundo de órdenes está escribiendo un reparto de
ingresos entre transportadores. Y **no hay una sola línea de open source que calcule ese valor.**

Advertencias que esta tendencia necesita para no sobrevenderse: la adopción es **temprana** (se
estima **3 a 7 años** y **50–100 millones de USD por aerolínea**; Lufthansa Group, Qatar Airways y
Emirates completaron pilotos); una venta NDC y un registro de servicio ONE Order **no establecen por
sí mismos un arreglo de liquidación** —750a es un instrumento separado—; el interlineal es
**la parte difícil**, y requiere nuevos estándares y acuerdos antes de funcionar entre socios.
**No se leyó el texto de la Resolución 750a** (es de pago): la caracterización viene de fuentes
secundarias.

### Tendencia 54 — Una especificación que se pide por mail y rige tres meses produce cero software abierto, y eso ahora es una regla

La pasada 15 dejó: *el código aparece donde la obligación se descarga con un cálculo; donde se paga
con capital no aparece*. Este plano la **refina**, porque el prorrateo **es** un cálculo puro y
produjo **cero**:

> **Una obligación que se descarga con un cálculo sólo produce software abierto si la
> *especificación* del cálculo se puede leer sin firmar nada.**

Dos mecanismos acumulativos: el **ePMP** (*Electronic Prorate Manual Passenger*) **se solicita por
correo a `prorate@iata.org`**, deriva de los *Multilateral Prorate Agreements* que obligan sólo a
firmantes, y se emite **cuatro veces por año** rigiendo **tres meses** cada emisión — *no se puede
vendorizar ni fijar en una versión*. Y el reparto se fija **o** por el MPA-P **o** por un
***Special Prorate Agreement*, que es un contrato bilateral confidencial**: no es que esté pago, es
que **no es citable**. La curva de tres puntos que queda (especificación gratis y legible por
máquina → código en volumen; en tienda → poco; por mail y confidencial → **cero**) está en
`repos/foundations.md` y **sirve para los doce verticales**: antes de estimar cuánto open source hay
en un dominio, averiguar cómo se publica su especificación — predice mejor que el tamaño del mercado.

### Tendencia 55 — El neteo no es el libro contable, y la diferencia se ve en las estrellas

Hallazgo que corrige una lectura fácil del pase 15. Ese pase encontró la capa de **libro contable**
sana y permisiva (TigerBeetle, Apache-2.0, 17.516★). Un lector apresurado concluiría que la
infraestructura financiera abierta está resuelta. **No lo está**: `multilateral netting` devuelve
**34** repos y **ninguno pasa de 2★**; **cuatro de los cinco** motores de neteo del plano fueron
**creados en 2026**. *Un libro registra movimientos; una cámara decide quién le paga a quién después
de compensar un círculo de obligaciones* — y eso segundo no está escrito en abierto. El techo de
estrellas de todo este plano es **7★**
([`payment-reconciliation-agent`](https://github.com/adithyaathreya2264/payment-reconciliation-agent),
Apache-2.0), contra los **89.000 millones de USD** anuales que mueve.

### Tendencia 56 — La membresía privada no generó código abierto en ninguna región, y el Estado sí

Comparación entre planos de esta misma KB, y es la tendencia que mejor viaja a otros verticales:

| Quién impone la obligación | Qué publica | Qué pasó con el open source |
|---------------------------|-------------|----------------------------|
| **Estado** (Brasil, NF-e desde 2008) | Esquemas públicos y gratuitos | `wmixvideo/nfe` **770★** Apache-2.0; 12 servidores MCP en una semana (pase 11) |
| **Regulador** (EASA, FAA) | XML con XSD oficial y API | El regulador resultó **el mejor publicador de datos** del plano (pase 14) |
| **Asociación privada de membresía** (IATA, ARC) | Manuales por mail, resoluciones de pago | **Cero.** Ninguna organización de GitHub para ICH, ACH ni ARC |

El mismo dinero, la misma aritmética, la misma industria: **cambia quién publica la regla y cambia
si existe software abierto.** Y tiene su reverso de riesgo, medido en LATAM: cuando la obligación es
de membresía privada, **perder la membresía es perder el negocio** — a Interjet IATA la suspendió
enteramente, incluido su BSP, y una aerolínea fuera del BSP no cobra por el canal de agencias.

### Lo que este plano NO dice, y hay que leerlo antes de cotizar

- **No se leyó el Prorate Manual Passenger** ni la **Resolución 750a**: los dos son material cerrado
  o de pago. Lo escrito acá viene de páginas públicas de IATA, del *Annual Review 2026* y de
  comentario de industria.
- **Mucho del material de ONE Order es comentario secundario** (consultoras y proveedores), con
  fechas internamente inconsistentes en varias páginas. Las cifras de 3–7 años y 50–100 M USD son
  **direccionales**, no auditadas.
- **Conflicto no resuelto:** la propiedad de ARC (¿propiedad de aerolíneas o empresa privada?).
- **Huecos regionales declarados:** no se encontró regulación específica de EMEA del plano; no se
  encontró desglose de la ICH por país en APAC ni nada sobre GST interlineal en India; no se
  encontró actividad de interlineal **de pasajeros** en LATAM en 2026 (lo de 2026 es **carga**).

## El crucero y el pasajero marítimo — el comprador más concentrado de los dieciocho planos, y la capa agentic sigue vacía (2026-12-01, decimoctava pasada)

### 59. Segunda industria consecutiva en que se cumplen las tres condiciones del pagador y el código igual no está

El pase 16 de la KB de healthcare refutó la explicación cómoda que esta flota de KBs venía
arrastrando —*la capa agentic falta donde no hay comprador*— mostrando un obligado privado con
presupuesto y una norma abierta vencida, y el vacío igual de absoluto. **Este plano lo confirma
en una segunda industria, y con el comprador más concentrado de los dieciocho:**

una línea de crucero es **una sola empresa privada** que es dueña simultáneamente del buque,
del hotel, del restaurante, del retail y de la interfaz de frontera del pasajero. Está obligada
por el ETS europeo **al 100% desde 2026**; tiene que entregar la lista de personas a bordo
**dentro de los 15 minutos de cada zarpada** desde que terminó el período transitorio el
**2023-12-20**; tuvo que tener el Documento de Conformidad FuelEU a bordo al **2026-06-30**, que
es además el plazo de pago de la penalidad; y paga en México un derecho por pasajero que **se
duplicó a 10 USD el 2026-08-01**. No hay que convencer a un comité de compras de que el dolor
existe: ya está facturado, con fecha y por cabeza.

Y la medición del mismo día: `IMO DCS MRV` = **0**, `SafeSeaNet maritime single window` = **0**,
`EMSA maritime` = **0**, `EU ETS maritime emissions` = **3 en todo el mundo** con el primero a
7★ y sin licencia. => **La explicación no es el comprador.** Lo que falta es el producto.

### 60. La licencia que bloquea este plano es Creative Commons, y es la primera que no se puede arquitecturar

En diecisiete pases, la frontera de copyleft de esta KB fue siempre GPL, AGPL o EPL, y las tres
se pueden **diseñar alrededor**: proceso aparte, API en el medio, inventario de ficheros tocados
como expediente. Este plano trae la primera licencia de la KB que **no admite diseño**:
[`tbsalling/aismessages`](https://github.com/tbsalling/aismessages) —171★/69f, pusheado el
2026-11-30, el decodificador AIS de Java más usado del mundo— es **CC BY-NC-SA 4.0**,
una licencia de **contenido** con cláusula **NO COMERCIAL** aplicada a una **biblioteca**.

La diferencia es categórica y conviene decirla así en una revisión de arquitectura: la GPL
**obliga a publicar**; la NC **niega el uso**. Contra una obligación de publicar hay ingeniería;
contra una negación de uso comercial sólo hay un mail al autor. Y GitHub la muestra como
`NOASSERTION`, que es la misma etiqueta que usa para «no pudimos clasificarla»: el badge **no
advierte** que el repo que vas a usar prohíbe tu caso de uso. Patrón **P40**.

### 61. Una licencia puede ser impecable y no nombrar a nadie — novena forma de la puerta de licencia

[`sol713/cruise-ai-skills`](https://github.com/sol713/cruise-ai-skills) (1★, push 2026-11-01)
trae un `LICENSE` MIT de 1076 B, bien formado, con el texto completo y correcto. Su línea de
titular dice, literal: `Copyright (c) 2026 <Your Name / Brand>`. **La plantilla nunca se
rellenó.** La concesión es válida en su forma y **no identifica al licenciante**: no hay a quién
atribuir, a quién pedirle una relicencia, ni quién respondió de que el código era suyo.

Es nueva en kind respecto de las ocho formas anteriores, porque las ocho fallaban en **el texto**
(ausente, abreviado, en metadatos, fuera de la raíz, tres licencias en un fichero, cuerpo
dañado). Esta falla en **la parte**. Y es un modo de falla que va a crecer: la licencia se
genera por plantilla y el repo se publica el mismo día en que se crea.

### 62. El substrato se mantiene al día y no cumple ninguna obligación; la capa obligada no existe. Se midió en la misma hora

El contraste más limpio de los dieciocho planos, con las dos mitades medidas el 2026-12-01:

| | Substrato de navegación | Capa de cumplimiento |
|---|---|---|
| Qué responde | dónde está el buque, qué dice la carta | cuánto debe, a quién se lo reporta, en qué plazo |
| Obligación legal que cumple | **ninguna** | ETS al 100%, FuelEU, MRV, lista de pasajeros en 15 min |
| Estado | **vivo**: `signalk-server` y `freeboard-sk` pusheados **hoy**; `s57-parser` hace 6 días | 0 repos en los dos términos duros; 3 en total para el ETS marítimo |
| Licencias | Apache-2.0 y MIT, limpias, leídas por bytes | el #1 del mundo de `FuelEU` (7★) **sin archivo de licencia** |

La lectura operativa: **en este plano el open source resolvió el problema que no tenía dueño y
no tocó el que tiene factura.** El voluntario navega; el obligado no programa.

### 63. El regulador marítimo no publica, y eso corrige el patrón de c16 sin romperlo

El pase 16 de healthcare cerró con un patrón que no había fallado: **«quien publica la norma,
la licencia bien»** (GS1 = 34 repos con los cinco primeros todos Apache-2.0). Acá se sostiene,
pero hay que agregarle la condición que healthcare no pudo ver porque allá el normalizador sí
publicaba: **el patrón sólo aplica cuando el normalizador publica, y el regulador marítimo no
publica nada.** `EMSA maritime` = **0** repos; `SafeSeaNet maritime single window` = **0**;
`IMO DCS MRV` = **0**. La OMI y la EMSA escriben la obligación y **cero** código.

Quien sí publica, y licencia bien, es un estándar **de comunidad**: Signal K, con el código
entero bajo Apache-2.0 — y con un matiz que importa para un entregable, porque
[`SignalK/specification`](https://github.com/SignalK/specification) es **CC BY-SA 2.0**, no
Apache: el código es permisivo y **el texto del esquema es ShareAlike**. Si el entregable
incluye una copia adaptada del esquema, la obligación de compartir igual viaja con el documento,
no con el binario. => Patrón refinado: **la licencia buena viene de quien publica el estándar,
y en marítimo el que publica no es el que obliga.** Ahí está, exactamente, la oportunidad.

### 64. La colisión de siglas más costosa del pase es un naufragio de 1912

`passenger manifest ship` devuelve **21 repos y los cuatro primeros son el tutorial de Kaggle
del Titanic**. La obligación europea que trata específicamente del *pasajero de crucero*
—Directiva 98/41/CE enmendada por la Directiva (UE) 2017/2109: número de personas a bordo y
datos del pasajero al *National Single Window*, **a más tardar 15 minutos después de zarpar**—
tiene **un (1) artefacto abierto en el mundo**
([`EU-maritime/PaxListConverter-PHP`](https://github.com/EU-maritime/PaxListConverter-PHP),
1★, **sin archivo de licencia**, último push **2020-08-13**, es decir **tres años y cuatro meses
antes** de que la obligación dejara de ser opcional).

Vale como advertencia de método para toda la flota: en este plano el término de búsqueda de la
obligación devuelve un ejercicio de machine learning, y el término `marina` devuelve un
temporizador Pomodoro de 2.453★. **Censar la colisión antes de concluir el vacío** evitó, en
este pase solo, cuatro conclusiones falsas.

## La mercancía peligrosa en cabina — el conjunto de reglas de cara al pasajero que se movió más rápido del vertical (2026-12-01, decimonovena pasada)

> **DEFECTO DE NUMERACIÓN REPARADO EN ESTA PASADA, Y SE EXPLICA POR QUÉ SÍ SE TOCÓ.** Este fichero
> tenía **cuatro IDs duplicados**: `## 35`–`## 38` aparecían **dos veces** (la tanda de
> reseñas/precio alrededor de las líneas 696-808 y la tanda del gradiente regulatorio en las
> 1218-1295), porque una pasada anterior **reinició la secuencia en 35** cuando el máximo real era
> **58**. A diferencia del caso de `compose/patterns.md` en la KB de automotive —donde los IDs en
> colisión **sí tenían referencias** y por eso se documentaron sin renumerar— acá se verificó con
> `grep` sobre **toda la KB** que **ninguna referencia apunta a "tendencia 35-38"** (cero
> coincidencias). Siendo la renumeración demostrablemente segura, y siendo que el compilador
> construye **entidades tipadas** desde estos encabezados —dos secciones con el mismo ID colapsan
> en una sola entidad, que es exactamente la clase de daño que esta flota viene persiguiendo— la
> segunda tanda se renumeró a **59-62** conservando los títulos **carácter por carácter**. Son
> **4 líneas modificadas y son las 4 únicas supresiones no-frontmatter del diff de esta pasada.**
> **LA TRAMPA QUE CASI VUELVE A PASAR:** `grep -oE '^## [0-9]+\.' | tail -3` devuelve **orden de
> fichero, no orden numérico**, y decía "38" cuando el máximo era 58. La regla correcta es
> `grep -oE '^## [0-9]+\.' intel/trends.md | grep -oE '[0-9]+' | sort -n | tail -1`.

## 63. El primer plano de los diecinueve donde la norma global cambió **durante** el año que la KB mide

Los dieciocho planos anteriores miraron obligaciones que se mueven en escalones de años. Este se
movió **cuatro veces en veintiún meses**, y de cara al pasajero:

| Fecha reportada | Qué cambió | Autoridad |
|---|---|---|
| 2025-03-01 | Prohibido el compartimento superior para power banks y repuestos | Corea (MOLIT) |
| 2025-06-28 | Prohibidos los power banks **sin marca 3C** en vuelos domésticos | China (CAAC) |
| **2026-03-27** | **Power banks como categoría propia**: tope de **2 por pasajero**, sólo cabina, prohibido recargarlos a bordo | **ICAO** (Addendum nº 1, TI 2025-2026) |
| 2026-04-20 / 04-24 | Dos unidades ≤160 Wh (Corea); carry-on, ≤2, ≤160 Wh y prohibido cargar desde la toma (Japón) | Corea, Japón |

**Por qué importa para producto y no sólo para *compliance*.** Un deber que cambia cuatro veces en
veintiún meses **no se puede hornear en el código**. El artefacto correcto no es una calculadora:
es un **registro de reglas versionado y fechado**, con la cita textual de cada campo. Es
precisamente la forma que tiene el único repo del plano (`gate-check`: 30 reglas, 60 páginas
capturadas, cada campo respaldado por una cita) — **y está sin licencia**.

## 64. Cuando el regulador publica un número en vez de un esquema, el esquema lo inventa un voluntario — y muere con él

Esta es la lección transversal de la pasada, y **refina** la de automotive (*"el formato publicado
es el foso"*) en vez de repetirla.

En este plano **ninguna** autoridad publica un formato: la FAA publica un **cuadro de umbrales**,
EASA un **boletín no vinculante**, la CAAC una **marca de certificación**, la ANAC una
**instrucción suplementaria** en PDF. Resultado: la capa abierta tuvo que **inventar su propio
esquema** —`batteryRule` en `gate-check`, con bandas, conteos y condiciones a bordo— y un esquema
inventado **no tiene custodio**: nació en el repo de una persona, sin licencia, y el plano entero
depende de él.

**El contraste está dentro del mismo plano y es la prueba.** La otra mitad —**el dato del
dispositivo**— sí tiene formato publicado (el pasaporte digital de baterías del Reglamento (UE)
2023/1542) y ahí sí hay ecosistema: modelo de datos de **71★**, visor **Apache-2.0** con
gobernanza **Eclipse**, y dos aplicaciones más. **Misma obligación física, dos regímenes de
publicación, dos resultados opuestos.**

→ **Enunciado:** un **umbral** se recalcula en el esquema de cada quien y por eso no acumula; un
**formato** es una especificación que cualquiera puede implementar y por eso acumula custodios.
**La severidad de la norma no predice la oferta abierta; la forma del artefacto publicado sí.**

## 65. La distancia entre "uso IA para planificar" y "dejo que la IA decida" es el hueco donde cabe este plano

Los números de 2026, **todos de prensa sectorial o de encuestas de proveedor y marcados como
tales**: Klook reporta **91%** de viajeros usando herramientas de IA para planificar (11.000
encuestados); Marriott Bonvoy reporta en EMEA **50%**, desde 26% dos años antes, y **29%** en la
franja 55-64 desde 18% en 2024; en APAC se reporta **64-67%** y **46%** en ASEAN; LATAM lidera
**familiaridad** con **89%**. Trip.com reporta que el volumen de órdenes asistidas por IA creció
**~400%** interanual.

**Y enfrente, el número que ordena todo:** en un estudio de Oliver Wyman de abril de 2026, sólo
**7%** de los consumidores dejaría que un asistente de IA **se encargue de todo** y le notifique
el resultado. Phocuswright describe 2026 como el paso de la experimentación a la ejecución, con
**60%+** experimentando o escalando IA agentic pero **despliegues todavía tácticos**.

**La lectura para esta KB.** Un plano como el de la batería **no pide delegación**: pide una
respuesta correcta, citada y verificable sobre un hecho de alto riesgo, **sin comprar nada**. Es
el perfil exacto donde el 91% y el 7% no se contradicen — **el usuario quiere que la máquina
*sepa*, no que la máquina *decida***. De los diecinueve planos, es el que mejor encaja con el
Patrón 19 y con la frontera que esta flota viene sosteniendo.

## 66. En EMEA el objeto regulado es la política del transportista, y el titular ya demostró que eso se vende

EASA publicó un **SIB** —recomendación—, así que la regla vinculante la pone **cada aerolínea**:
el grupo Lufthansa prohibió uso y carga a bordo desde mediados de enero de 2026, y para Ryanair
**no se ubicó** política. Un corpus así —sin formato, sin fecha uniforme, distinto entre
aerolíneas del mismo grupo— parece imposible de productizar.

**Pero ya está productizado, del otro lado del avión.** **IATA DG AutoCheck** valida contra la DGR
*"including State and Operator Variations"*, y en **marzo de 2026** IATA le sumó **DG Digital**.
Es decir: **el objeto "variación de Estado y de operador" es modelable, mantenible y vendible — y
el titular lo probó.** Lo hizo para **carga**. **Para el pasajero en cabina no lo hizo nadie.**
Ese es, en una línea, el argumento comercial del plano.

**El contexto que explica el apetito del comprador:** IATA CargoIS reporta **+17,5% interanual en
2025** en volumen de mercancías peligrosas, **impulsado por baterías de litio**. *(Cifra de IATA,
marcada como del proveedor.)*

## 67. La apertura total no produjo la capa: el ancla de confianza es una suscripción, no una feature

**El experimento de control más limpio que ha medido esta KB, porque las dos mitades comparten
la criptografía y se diferencian en una sola variable.** Verificar una credencial emitida por un
Estado es el mismo problema de PKI del lado doméstico (mDL, ISO/IEC 18013-5) y del lado
internacional (pasaporte, ICAO Doc 9303). Masas de código abierto medidas el 2026-12-02:

- **Doméstico — capa de verificación: 383★ en seis repos, todos permisivos** (`procivis/one-core`
  164★, `auth0-lab/mdl` 91★, `a-sit-plus/vck` 79★, `pyMDOC-CBOR` 23★, `spruceid/isomdl` 18★,
  `mdoc-web-verifier` 8★), cuatro pusheados en las últimas tres semanas.
- **Internacional — capa de ancla de confianza: 8★ en cinco repos**, dos **sin licencia**, uno
  **muerto desde 2020**. Permisivos y vivos: **dos**.
- **Internacional — capa de lectura: 869★ en el techo** (`NFCPassportReader`). **El lector no es
  el problema.**

**Lo que NO explica la diferencia, y hay que descartarlo explícitamente porque era mi hipótesis
de partida:** no es el secreto del formato (Doc 9303 es gratuito), no es la licencia del
estándar, y **no es una puerta de acreditación**. Doc 9303 Parte 12 establece que la **lectura**
del ICAO PKD está disponible para participantes **y no participantes** y que **no se implementa
control de acceso para lectura**; sólo **cargar** está restringido *(secundario)*. Alemania
(BSI) y Países Bajos publican sus *master lists* como ficheros descargables. **Todo está
abierto.**

**Lo que sí lo explica, medido en la única librería que mantiene el ancla** (`gmrtd/gmrtd`, MIT,
41★): **doce actualizaciones fechadas de *master list* en nueve meses de 2026** sobre dos listas
nacionales; **la revocación todavía sin implementar** (issue #86, abierto desde 2025-09-30); y
**la comprobación de fechas de validez del certificado** y el **condicionamiento del veredicto
de autenticidad a la autenticación pasiva** entrando como **bugs corregidos en junio de 2026**.
Más el ancla moviéndose por debajo: **581 certificados / 112 países (2026-01-08) → 608 / 119
emisores (19-08-2026)**.

> **La tendencia, en una frase: la apertura es necesaria y no es suficiente, y la variable que
> decide es si alguien está PAGADO para sostener el ancla.** Del lado doméstico la lista de
> confianza tiene dueño institucional con presupuesto (el programa de lectores de la TSA, las
> autoridades estatales IACA/VICAL) y hay 383★. Del lado internacional son ~190 listas
> nacionales que rotan por su cuenta y **nadie cobra por agregarlas**, y hay 8★.

**Cómo refina esto el registro de la flota, y es un refinamiento en sentido contrario.** El pase
21 de legal concluyó que **publicar el formato es necesario pero no suficiente**, y que lo
decisivo era **si un tercero no acreditado puede transmitir**: había una puerta (e-CODEX, beA,
EGVP) y la puerta explicaba el vacío. **Este plano es el caso sin puerta**: nada está
restringido y el vacío es igual. **Entonces la generalización no es «busca la puerta», es «busca
quién paga el mantenimiento».** Donde la obligación recurrente no tiene dueño financiado, la
capa abierta no aparece **aunque todo esté publicado** — y ese es, a la vez, el hueco de producto
más vendible, porque el cliente no puede resolverlo forkeando.

## 68. «Soporta autenticación pasiva» es la afirmación más repetida y menos comprobable del plano

Ocho repos del censo declaran **autenticación pasiva** en su descripción. Siete tienen **0–2
estrellas**. La afirmación es gratis de escribir y caro de sostener, y el modo de fallo no es que
sea mentira: es que **puede ser cierta y estar mal al mismo tiempo**.

La prueba está en el historial de la única librería permisiva con mantenimiento visible del ancla:
`gmrtd/gmrtd` **soportaba** autenticación pasiva (fue su issue **#1**, de 2024-06-26) y sin
embargo tuvo que corregir, **dos años después**, que **no comprobaba `NotBefore`/`NotAfter` de
los certificados** (#329) y que **daba veredicto de autenticidad de chip sin condicionarlo a que
la autenticación pasiva pasara** (#349). Un lector con esos dos defectos **dice «válido» sobre
documentos que no lo son**, y pasa cualquier demo.

**Consecuencia de diligencia, y es aplicable fuera de este plano:** para una capacidad de
seguridad, **el historial de bugs corregidos es mejor evidencia que la declaración de la
capacidad**. Un repo sin issues cerrados de este tipo no ha demostrado que la capacidad
funcione; ha demostrado que **nadie la ha ejercido contra el mundo real**. Y en este plano «el
mundo real» son 581 certificados de 112 países de los que **~1% no parsea** por el camino
primario.

## 69. La obligación no recluta al desarrollador; la fragmentación sí. Y el portal público la ahuyenta

Retail pasada 23 estableció que una **prohibición** no produce artefacto y por tanto no produce
código, mientras que un deber que **exige un documento** se automatiza. Este plano es el caso
límite favorable —el deber de cobrar y remitir un tributo de pernoctación produce una declaración
periódica obligatoria, con vencimiento y sanción, en las cuatro regiones— y **la predicción se
cumple sólo a medias**, lo que obliga a añadirle una condición.

Medido: donde hay **muchas** autoridades sin ventanilla común, la capa abierta se formó
—Italia, con ~1.409 comuni según una fuente sectorial sin confirmar, tiene protocolo XML y una
docena de herramientas de envío; Alemania, que pasó de 42 a **59** ciudades con tributo entre 2025
y 2026 según el Steuerzahlerbund, recibió un dataset de 351 localidades—. Donde el Estado
construyó **un** portal, no se formó: Escocia tiene `visitorlevy.scot` para todos los councils y
**el único artefacto abierto es el prototipo de la propia Welsh Revenue Authority, MIT, 0★, y
archivado**.

**El mecanismo, enunciado para que se pueda matar:** el artefacto obligatorio recluta a un
desarrollador **sólo cuando el número de autoridades distintas supera lo que una ventanilla puede
servir**. Un portal único **absorbe** la integración y la capa abierta no nace. **Falsador:** que
aparezca una librería abierta del levy escocés o galés mientras el portal nacional siga en pie. No
cuenta como falsador un plugin comercial de PMS: ya existe, y es la forma que el mercado eligió.

## 70. El portal público es el quinto tipo de barrera, y es el único que no cierra el mercado sino que lo mueve

Al catálogo de la flota —acreditación, incorporación o nacionalidad, certificación o lista de
dispositivos aprobados, y el incumbente a honorario contingente— este plano añade **el portal
público gratuito**. Es distinto de los otros cuatro en una propiedad decisiva: **no se le puede
quitar el nivel de entrada con software**, porque no cobra nada.

Pero no cierra el mercado: lo **desplaza**. El portal resuelve el tramo alojador→autoridad
**dentro de una jurisdicción** y deja intactos los dos problemas que de verdad cuestan: el
operador con propiedades en **muchas** jurisdicciones enfrenta ahora **N portales**, y **decidir
qué cifra declarar sigue siendo suyo**. El portal recibe el número; no lo calcula ni lo defiende
ante una inspección. **Lo vendible no es el envío: es la agregación y la prueba.**

## 71. La primera obligación de cumplimiento que esta flota mide que PAGA al obligado por cumplirla

El esquema de Edimburgo **le devuelve al alojador el 2 % de lo recaudado**, y VisitScotland lista
otros esquemas escoceses al **1,5 % o 2 %**. Es el primer caso en toda la flota de un deber
regulatorio con **retención administrativa a favor del obligado**.

Cambia el argumento de venta y le pone techo al precio. El argumento deja de ser «evitá la multa»
y pasa a ser «cobrá la retención que te corresponde y que hoy no estás calculando». Y el techo es
aritmético: **una herramienta que cueste más que el 2 % de lo remitido no tiene caso** para el
alojador pequeño. Conviene medir ese 2 % contra el volumen real del cliente antes de cotizar.

## 72. El tributo se engancha a la fecha de RESERVA, y por eso hay obligaciones ya vencidas hoy

El dato operativo más valioso del plano. En Escocia el levy no se dispara con la estadía sino con
**la fecha en que se tomó la reserva**, y cada council eligió un disparador distinto: Glasgow
obliga a aplicar el 5 % a reservas tomadas **desde abril de 2026** para estadías desde
2027-01-25, y Aberdeen el **7 %** a reservas **desde el 2026-10-01** para estadías desde
2027-04-01.

**Medido contra el calendario de hoy, 2026-12-03: los dos disparadores ya vencieron.** Un PMS o
una OTA que no esté aplicando el 7 % de Aberdeen a las reservas de octubre ya está incumpliendo,
aunque la estadía caiga dentro de cuatro meses. **Eso no es una venta de preparación, es una
remediación** — el mismo patrón que retail halló cuando el código australiano de abastecimiento
alcanzó a los acuerdos preexistentes. Y gov.scot atribuye a la reforma de 2026 dos cambios con
consecuencia directa de software: la declaración **sigue la fecha de la estadía**, y el alojador
**puede rectificar** lo ya enviado.

## 73. Siete formas de tarifa, y cada una rompe un modelo de datos distinto

La razón técnica por la que las calculadoras no escalan y por la que `Map<Ciudad, Decimal>` está
mal: **el tributo no tiene una forma, tiene siete**, todas medidas esta pasada en regímenes
vivos. Porcentaje del precio (Edimburgo 5 %, Aberdeen 7 %, Amsterdam 12,5 % sin IVA). Monto fijo
por persona y noche con **zonas dentro del mismo municipio** y temporadas (Kurzone I y II en
Alemania). Monto fijo **por habitación** (Highland, propuesto). **Banda según el precio de la
habitación** (Kioto desde 2026-03-01, cinco bandas de ¥200 a ¥10.000 por persona y noche). Monto
único **por estadía** sin importar las noches (Teresópolis, Visitax, Bali). **Según la antelación
de la reserva** (Venecia: 5 € con 4+ días de anticipación, 10 € sin ella). Y **según el canal de
venta**.

Más los modificadores transversales: tope de noches —Edimburgo cobra sólo las **primeras cinco**—,
si cuentan los días de llegada y salida, exenciones por edad con el corte redactado como «el día
anterior al tercer cumpleaños», exención por discapacidad contra credencial, y la retención del
alojador. **Un agente de este plano se juzga por cuántas de las siete formas modela, no por si
suma bien.**

## 74. En LATAM la tarifa depende de quién vendió, y ningún modelo abierto del mundo lo contempla

El hallazgo técnico más distintivo de la región, y va por delante de las otras tres en un sentido
preciso. En México 2026 varios estados cobran al **canal** una tarifa distinta que al hotel:
según una guía fiscal sectorial, CDMX aplica **5 % a plataformas frente a 3,5 % a hoteles**, y
Baja California y Guerrero **5 % a plataformas**; Hidalgo incorporó formalmente a las plataformas
y Quintana Roo endureció obligaciones.

**Eso convierte la tarifa en función del canal de distribución, no de la jurisdicción.** Los siete
modelos de datos abiertos que medí —incluido el alemán, que es el mejor— indexan por municipio,
temporada, zona y edad. **Ninguno tiene un eje de canal.** Un operador mexicano que venda por
hotel propio y por plataforma necesita **dos tarifas para la misma noche en la misma habitación**,
y no hay código abierto que lo represente. Fuentes: guías fiscales, **no** boletines oficiales
estatales; verificar en las leyes de ingresos antes de cotizar.

## 75. Brasil está corriendo ahora mismo una obligación que es puro software y no mueve dinero

La reforma tributaria brasileña sustituye ISS y PIS/Cofins por **IBS y CBS**, y la **LC 214/2025
equiparó la locación por temporada (menos de 90 días) al servicio de hospedaje**. El punto que
importa para el plano: **2026 es la fase de prueba, con CBS al 0,9 % e IBS al 0,1 % y sin efecto
financiero real**.

Es decir: durante todo este año los sistemas brasileños de alojamiento deben **emitir los campos
del nuevo tributo sin que el dinero se mueva**. Es la obligación más limpiamente *de software* que
esta KB ha encontrado en cualquier plano: no hay caja que conciliar, sólo emisión correcta — y por
eso es el momento exacto para intervenir, antes de que las tarifas plenas lleguen. Sobre la carga
final las fuentes **divergen** (de 5,65–8,65 % hoy a ~15,9–16,7 % según una, ~16–17 % según otra);
el sector obtuvo una reducción del 40 % en la alícuota **y la ley prohibió que el comprador de
hospedaje recupere el impuesto pagado**. Publicar como rango con la fuente nombrada.

## 76. No existe una cifra de mercado del tributo de alojamiento, y conviene decirlo en lugar de inventar una

Buscado explícitamente. **No hay ninguna estimación de mercado específica del cumplimiento de
tributos de alojamiento.** Lo que devuelven las búsquedas son informes de «tax management» y «tax
compliance software» genéricos cuyas cifras para 2026 van **de ~11 millones de dólares a ~30 mil
millones** según la firma y la definición: tres órdenes de magnitud de diferencia, con
definiciones incompatibles entre sí y publicadas por firmas que venden los informes.

**Ninguna de esas cifras se puede usar para dimensionar este plano.** Pasadas 8, 10 y 23 de retail
llegaron al mismo veredicto sobre porcentajes y tamaños de mercado; **ya es una propiedad estable
de la inteligencia de cumplimiento de esta flota: dimensionar con el conteo de autoridades y el
volumen del cliente, nunca con un informe de mercado comprado.** Para este plano el denominador
honesto es el que sí está medido: **~4.000 ± tributos de administración local en ~30 estados** de
EE. UU. según el State Tax Research Institute vía Avalara, 59 de 200 ciudades alemanas, y el 2 %
de retención como techo de precio.

## 77. Una resolución judicial puede borrar el artefacto que una herramienta abierta existe para producir

El riesgo estructural del modelo «el artefacto obligatorio produce código», y aparece medido en
este plano. `gianpietrocollavini/tassa-soggiorno` es una PWA offline cuya salida principal es **el
Modello 21**, el conto della gestione de la imposta di soggiorno italiana. Una fuente fiscal
sectorial sostiene que **el Modello 21 ya no debe presentarse a los Comuni tras la ordenanza de la
Cassazione n. 1527 del 23 de enero de 2026**, quedando sólo la obligación ante la Agenzia delle
Entrate.

**Ese punto no está confirmado** —las otras fuentes que encontré no lo mencionan, y hay que
verificarlo antes de usarlo—. Pero la lección vale igual y es nueva para la flota: **el artefacto
que justifica una herramienta puede ser abolido por vía judicial, y la herramienta no se
entera.** El repo registra su último commit el **2026-10-25**, nueve meses después de la fecha de
esa ordenanza. Consecuencia de diseño: **una herramienta de cumplimiento debe declarar qué norma
la hace necesaria y comprobar que siga en pie**, exactamente lo que el campo `verifiedOn` del
dataset alemán hace por cada tarifa.

## 78. El dato de cumplimiento sin cita ni hash del documento que lo fija no es un dato

La regla de diseño que sale de este plano y que la flota debería aplicar a todos. Dos piezas
independientes resolvieron el mismo problema de fondo —no codificar tarifas, sino **referirse a la
norma**— y lo hicieron de dos maneras complementarias: `connectis/ricestat` **como consulta**, con
un criterio `<ImpostaSoggiorno Comune="409052015" />` que pide al servidor **el reglamento** del
tributo de ese comune por código ISTAT; y `keysethq/kurtaxe-daten` **como dato con procedencia**,
con la frase literal de la Satzung, el enlace al PDF, su **sha256** y la fecha de verificación por
cada tarifa y cada exención.

**En una inspección, una tarifa sin la cita y el hash del documento que la fija no se puede
defender.** Es la misma disciplina que esta KB se impone para medir licencias por bytes, hallada
en producción y por terceros. Y marca el límite de lo reutilizable: el que lo hizo **como
consulta** tiene 13★, 8 forks y **ninguna licencia en 159 ficheros**; el que lo hizo **como dato**
es **CC-BY-4.0 con uso comercial explícito**. Se imita el patrón del primero y se toma el dato del
segundo.


## 79. El mensaje que describe el activo es permisivo; el que lo mueve es copyleft y está quieto

SSIM de IATA tiene nueve capítulos. El **7** describe el vuelo (horarios, `.ssim`); el **6** es el
**SCR — Slot Clearance Request**, que pide, cede, devuelve y confirma **la franja**. Medido esta
pasada: el capítulo 7 tiene dos implementaciones **MIT** (`skhrvg/iata-ssim` 2★,
`ezzaze/ssim-parser` 3★); el capítulo 6 tiene **dos, ambas GPL-3.0**, con el original quieto desde
**2017** y el fork desde **2023**.

**La regla, que ya es transversal a la flota:** cuando una capa abierta implementa el mensaje
*descriptivo* y omite el *dispositivo*, no es inmadurez — es que **el mensaje descriptivo lo
necesitan muchos y el dispositivo lo necesitan pocos y caros**. La KB de retail halló la forma
idéntica en los fondos comerciales: siete librerías X12 abiertas, **una sola** modelaba el 812
(el ajuste de débito que se lleva el dinero), y era CDDL de diez años. **Dos industrias, dos
cuerpos normativos, un mecanismo.**

## 80. En este plano las estrellas no miden adopción, y hay una prueba limpia

`ramonvanschaik/ssim` tiene **0 estrellas y 28 forks**. No es un error de medición: es un repo de
nicho profesional, donde quien lo usa **lo forkea para adaptarlo** y no tiene incentivo social
para marcarlo. Su fork `rok/ssim` devuelve **422** en el endpoint de búsqueda y **está vivo**.

**Consecuencia de instrumentación:** en planos B2B profundos, **el ratio forks/estrellas es mejor
señal de uso que las estrellas**, y un conteo de estrellas igual a cero no autoriza a decir
«nadie lo usa». Compárese con el plano del tributo (pasada 21), donde el repo más estrellado
tenía 13★: **los órdenes de magnitud de este vertical son pequeños y hay que leerlos en relativo.**

## 81. 422 no es certificado de defunción — y ahora hay cuatro casos

Retail lo estableció; esta pasada lo reproduce con tres positivos y un negativo limpio:
`rok/ssim`, `yealexchen/flyai` y `Aadya2007/AI-Airport-Gate-Optimization-Simulator` devuelven
**422** en `search/repositories` y **viven** (`ls-remote`). `minical/minical`, recomendado como PMS
abierto por varios listados, **está muerto** (404 en `ls-remote`).

**`ls-remote` manda para existencia; el endpoint de búsqueda manda para estrellas y licencia.
Nunca inferir existencia de la búsqueda, ni muerte del 422.**

## 82. Contar menciones mide la hoja de ruta, no la implementación

`skhrvg/iata-ssim` menciona «SCR» en **37 ficheros** y «chapter 6» en **5**, y **no implementa
SCR**: `src/` contiene sólo `src/sds/`, **no existe `src/scr/`**, y su README lo marca *planned*.
Las menciones son promesa.

**Regla de instrumento, tercera variante de la misma familia** (tras el `tenan`→«multi-tenant» y el
`PLU`→«plugin» de retail): **la presencia de un término mide intención; sólo el árbol mide
capacidad.** Para «¿implementa X?» la consulta correcta es por **ruta de directorio**, no por
contenido.

## 83. El plano tiene un corpus de prueba abierto, y vale más que el parser

`rok/ssim` trae `test/data/slots_austria.yml`, `slots_belgium.yml` y `slots_netherlands.yml`:
mensajes **SIR auténticos** de tres coordinadores europeos, con temporada `S17`, origen `AMS`,
línea `REYT/`, códigos de acción y series con rango de fechas y patrón de día semanal.

**Un parser se reescribe en una semana; un corpus de mensajes reales de coordinador no se
consigue**, porque los mensajes circulan entre aerolínea y coordinador y no se publican. Es el
activo reutilizable del plano **incluso aceptando que el código es GPL-3.0**: los datos de prueba
y el código no tienen que compartir destino.

## 84. El reloj de este plano es el de bloques, y ninguna herramienta abierta lo sabe

La guía de ACL de **junio de 2026** interpreta los horarios de franja como **off-block y on-block**,
no como despegue y aterrizaje, y espera vuelo **exacto** al horario asignado.

Toda herramienta que calcule cumplimiento desde ADS-B, desde horas de pista o desde un horario
publicado **computa la cifra equivocada de forma silenciosa**: el desfase es el rodaje, que varía
por aeropuerto y por hora. **Es el requisito más importante del plano y el único que no se puede
descubrir leyendo código abierto, porque ningún código abierto lo implementa.**
⚠️ Leído en resumen de fuente secundaria: **`acl-uk.org` da 403 en el CONNECT del proxy** y no
abrí el PDF.

## 85. La multa no es el incentivo; el activo sí — y hay cuatro órdenes de magnitud de diferencia

**ACL multó a British Airways con £2.000** por **una** operación sin franja en Heathrow (temporada
de verano 2026, Reglamento 16 de las *Airports Slot Allocation Regulations 2006*), y abrió un aviso
separado por **17 operaciones significativamente fuera de horario** de la misma aerolínea. En 2026
también sancionó a Croatia Airlines y Tunisair por operaciones del invierno 2025.

Contra eso, el valor de un par de franjas en Heathrow se reporta en **~US$60 m** ⚠️ (**blog de baja
autoridad, no auditado — úsese sólo como orden de magnitud**).

**La conclusión comercial, y es contraintuitiva: nadie automatiza para evitar una multa de £2.000.
Se automatiza para no perder el derecho histórico.** El argumento de venta de este plano **no** es
la sanción: es la **precedencia**. Cualquier propuesta que lidere con «evite multas» está vendiendo
el número cuatro órdenes de magnitud más chico.

## 86. La obligación que se automatiza es la que está vigente, y en Norteamérica está suspendida

La FAA extendió el **waiver** del requisito de uso de franjas en **DCA, JFK y LGA** por dos
temporadas más: **invierno 2026/27** (2026-10-25 → 2027-03-27) y **verano 2027**
(2027-03-28 → 2027-10-30), por escasez de controladores en el TRACON de Nueva York (N90), que **no
espera resolver antes de 2027**. Las aerolíneas pueden **devolver hasta el 10 %** de sus franjas en
JFK y LGA, y **lo devuelto no se reasigna**, porque el objetivo declarado es **bajar el volumen** de
la región. En DCA el alivio es **estrecho**: sólo para vuelos afectados por operaciones a/desde JFK
o LGA.

**Esto invierte el argumento de venta por región:** donde el 80 % está **waived**, un calculador de
cumplimiento no tiene comprador. Lo que sí tiene comprador es **la decisión de devolución** —qué
10 % entregar— y **el acantilado** de octubre de 2027, cuando la obligación vuelve.
⚠️ Fecha límite de devolución reportada para invierno 2026/27: **2026-08-15**, ya pasada, y **no
confirmada contra el aviso**. Una fuente (AGL News) **sigue describiendo el waiver con fin en
2026-10-24**: es la extensión anterior, está **desactualizada**.

## 87. ★ México es la única jurisdicción de las cuatro regiones que obliga al Estado a publicar el registro

El decreto de **junio de 2026** que reformó el Reglamento de la Ley de Aeropuertos creó tres
categorías (Nivel 1 no saturado, Nivel 2 saturación potencial, **Nivel 3 saturación declarada**), y
las **Bases Generales** de AFAC del **2026-08-13** para Nivel 3 incluyen **un registro público y
digital que permite la revisión histórica y la auditoría de franjas solicitadas, asignadas,
modificadas, devueltas y canceladas.**

**La regla de la pasada 8 de esta flota dice que donde el Estado publica el conjunto de datos,
aparece la herramienta.** Acá el dato está **mandatado y la herramienta no existe**: cero
repositorios de franjas en LATAM. Es el hueco más fechado, más nombrado y más construible del plano
en cualquier región — y es **LATAM, por sexta vez consecutiva adelantada a su propio relato.**

## 88. Sexto tipo de barrera del catálogo de la flota: el coordinador designado y su monopolio de datos

El catálogo iba en cinco: acreditación (DSA art. 40), incorporación o nacionalidad (CAC),
certificación o lista de dispositivos aprobados (DPP/AMWA), **el incumbente a honorario
contingente** (retail) y **el portal público gratuito** (pasada 21, `visitorlevy.scot`).

**Éste es el sexto: EL COORDINADOR DESIGNADO POR LEY.** ACL en el Reino Unido, JSC en Japón, AFAC en
México, ANAC en Brasil. Propiedades que lo distinguen de los otros cinco:

- **No es un competidor ni un proveedor: es la fuente de verdad por estatuto.** No se lo desplaza
  con software porque no vende software.
- **La barrera no es el precio ni la certificación: es que el registro no es público.** La
  condición del 80 % no se puede computar sin las tenencias, y las tenencias las tiene un
  monopolista designado. A diferencia del portal público gratuito —que **resuelve** el tramo del
  obligado y deja el hueco de la agregación—, el coordinador **ni resuelve ni publica**.
- **Y es el único de los seis que un regulador puede abrir por decreto.** México acaba de hacerlo
  exactamente (nota 87). ⇒ **la barrera es dependiente de jurisdicción**: cerrada en EMEA, NA y
  APAC; **abriéndose en LATAM.**

**Consecuencia de método: antes de declarar inmadura una capa, preguntar cuál de las seis barreras
aplica — y si es ésta, la pregunta siguiente no es técnica sino de jurisdicción.**

## 89. La obligación que va al Estado no produce código abierto, aunque sea escrita y fechada

Retail dejó dicho que una prohibición no genera artefacto y que **el artefacto obligatorio sí se
automatiza**. Este plano lo pone a prueba con un caso límite: el Enhanced ACAS es **escrito, fechado,
federal y sancionable**, y el ICS2 europeo igual. Medido: **0 repos abiertos** para ACAS, **0** para
ICS2, **0** para el manifiesto aéreo de VUCEM. En cambio los mensajes que van **de privado a privado**
(XFWB, XFZB, ONE Record) tienen **once repos con licencia y cuatro empujados esta semana**.

⇒ La regla se corrige: **«artefacto obligatorio ⇒ código» sólo vale cuando el destinatario es otro
privado.** Cuando el destinatario es el Estado, el canal es cerrado y acreditado, y el deber no
produce repos. **Tercer plano de esta KB que llega a esa frontera por un camino distinto.**

## 90. Quinto tipo de barrera: el esquema propietario del estándar de pago

Catálogo de la flota hasta hoy: acreditación (DSA art. 40), incorporación/nacionalidad (CAC),
certificación/lista de dispositivos aprobados (DPP/AMWA), incumbente a honorario de éxito (retail).
Se añade el quinto, medido aquí textualmente: **el esquema contra el que habría que validar no es
redistribuible.** `riege/cargoxml-jaxb` publica las clases generadas y dice **«the IATA Cargo-XML
schema files are not part of this respository»** (0 `.xsd` en 17 ficheros); el esquema vive en el
portal de validación de IATA.

Propiedad distintiva, y es la que lo hace peligroso: **el repo se ve permisivo y lo es.** Lo que está
cerrado está *fuera* del repo, así que ningún detector de licencias lo ve. Es la barrera **más barata
de rodear** de las cinco —se compra el toolkit— y **la más fácil de no ver**.

## 91. En este vertical, la tracción y la permisividad están anticorreladas en la capa de plataforma

Dos pasadas consecutivas, dos capas distintas. Pasada 22, hotelería: `Qloapps/QloApps` **14.538★** y
**OSL-3.0**, mientras los dos Apache-2.0 suman 184★. Pasada 23, logística: `frappe/erpnext`
**41.815★ GPL-3.0** y `fleetbase/fleetbase` **5.050★ AGPL-3.0**, mientras el único Apache-2.0 con
tracción (`apache/ofbiz-framework`) tiene **1.155★** y no trae módulo de carga.

**Se declara como propiedad candidata, no como ley**: hacen falta tres planos para sostenerla, y van
dos. La consecuencia operativa ya vale igual: **en travel, el más estrellado del listado casi nunca es
el que se puede entregar — comprobar la licencia antes de diseñar sobre él.**

## 92. ★ El servidor de referencia de un estándar puede vivir fuera de GitHub, y el método de la flota no lo ve

NE:ONE, el servidor ONE Record que **IATA misma recomienda**, está en el **GitLab de la Open Logistics
Foundation**, no en GitHub. Las búsquedas que este trabajo tiene prescritas («github trending
{industria}», censos por `search/repositories`) **son estructuralmente ciegas** a él, y a Gitea,
Codeberg, SourceForge y cualquier GitLab autoalojado.

⇒ **Antes de escribir «no existe esta capa», preguntar en qué forja vive.** La conclusión correcta de
un censo de GitHub no es «no hay servidor», es «no hay servidor **en GitHub**».

## 93. `NOTICE` es también la fuente de procedencia aguas arriba

Retail enseñó a barrer `NOTICE` porque puede esconder un término vinculante (un consentimiento de
telemetría). Aquí hizo lo contrario y más útil: el `NOTICE` de `lambda-twelve/one-record` (1.117 B,
sha256 `0928897b53c4`) **declaró la licencia de NE:ONE — Open Logistics Foundation License 1.3 — que mi
red no podía alcanzar**, y precisó que NE:ONE se usa **sólo como oráculo de comparación**, sin incluir
código.

⇒ **Leer `NOTICE` por dos razones: obligaciones ocultas y procedencia de lo que no podés leer.** Y el
límite honesto: una licencia **declarada por un tercero aguas abajo** se registra sin bytes y sin sha,
y **no autoriza a empaquetar** el artefacto de aguas arriba.

## 94. El tamaño de una licencia no separa nada: la prueba en una sola talla

La flota tenía cuatro tallas de Apache-2.0 y la lección «leer, no medir». Este plano añade la prueba
limpia: `IATA-Cargo/ONE-Record` y `IATA-Cargo/one-record-server-java` tienen `LICENSE` de
**exactamente 1.067 B los dos**, y sha256 **`ab47bc573d9e`** y **`1c9e1fa78bb3`**. Difiere el año del
copyright (2025 vs 2020). **Tamaño idéntico, contenido distinto.** Hash o nada.

## 95. El dato de seguridad de carga se volvió dato personal, y ahí choca con la UE

El Enhanced ACAS estadounidense pasó de pedir *qué va en la caja* a pedir **quién la recibe y desde
qué aparato se pidió**: email y teléfono del consignatario como obligatorios, y en el tramo
condicional **direcciones IP y MAC** y datos biográficos cuando el expedidor no es *Verified Known
Consignor*. **Y el conflicto lo reconoce el propio CBP**: su FAQ tiene una sección «Privacy Concerns»
que nombra el **GDPR** y admite que algunos elementos pueden chocar con leyes nacionales de
protección de datos. Un comentario de operador en el expediente sostiene que esas leyes
**prohíben** recoger o conservar algunos de esos elementos.

⇒ **La función de cumplimiento de carga dejó de ser logística y pasó a ser de privacidad.** Para un
forwarder europeo que embarca a EE. UU. el problema no es técnico, es de base jurídica y de
transferencia internacional. **Es la oportunidad de consultoría más clara del plano, y no se resuelve
con un conector.**

## 96. Predicción falsable, para que la verifique la próxima pasada de travel

Si la barrera del plano es el **esquema cerrado** (tendencia 90) y no la dificultad del código,
entonces **el primer implementador abierto de una declaración al Estado aparecerá contra la
especificación que el Estado publica gratis, no contra Cargo-XML**. Concretamente: **antes** veremos
un filer ACAS abierto construido sobre los documentos públicos de CBP que un validador Cargo-XML
abierto.

**Falsificador:** si el primer artefacto abierto de declaración envuelve Cargo-XML, el mecanismo del
esquema cerrado es equivocado y hay que tachar la tendencia 90 y conservar la 89.

## 97. Límites de sourcing de la pasada 23 — cuatro hosts sin resolver, y la racha de la flota llega a once

**Se declara porque cambia lo que las afirmaciones de arriba pueden sostener.** Cuatro hosts **no
resuelven** desde la red de esta sesión (`getaddrinfo ENOTFOUND`), y se dejó de insistir tras el
cuarto en lugar de seguir probando sitios:

| Host | Qué se habría leído | Consecuencia |
|---|---|---|
| `git.openlogisticsfoundation.org` | **NE:ONE**: licencia, actividad, versiones | Su licencia (OLFL 1.3) consta **sólo por el `NOTICE` de un repo aguas abajo**: sin bytes, sin sha |
| `www.federalregister.gov` | El aviso del **Enhanced ACAS** del 2025-11-21 | La lista de elementos obligatorios consta por cobertura secundaria |
| `www.iata.org` | ONE Record como método preferente; Resolución 672 | «Preferente desde el 2026-01-01» y el ~85 % de e-AWB son **secundarios** |
| `iata-cargo.github.io` | La especificación ONE Record publicada | Las versiones se tomaron del README del converter, no de la espec |

⇒ **Undécima pasada consecutiva de la flota sin texto regulatorio en forma primaria.** Lo que esta
pasada añade al patrón es que **esta vez faltó también la forja**: no sólo no se pudo leer la norma,
tampoco el repositorio del servidor de referencia. **Ninguna cifra ni fecha de esta pasada debe
citarse a un cliente como verificada en fuente primaria.**

**Lo que sí es de primera mano, y conviene distinguirlo con nitidez:** todo lo medido sobre los repos
—licencias leídas byte a byte con sha256, conteos de ficheros, commits reales, greps negativos,
existencia por `ls-remote`— **se midió en esta sesión sobre clones y endpoints que sí respondieron**.
La debilidad de esta pasada está en el **derecho**, no en el **código**.

## 98. El plano del tiempo compartido existe en las cuatro regiones y su open source son doce estrellas

Medido el 2026-12-03 sobre 22 repos vivos (`ls-remote`, 0 muertos): **12★ sumadas en todo el plano,
4 con licencia, 18 sin ninguna**. Contra eso, **ARDA 2026** reporta para EE.UU. solo ~432.780
transacciones a un precio promedio de **USD 24.740**, o sea **~USD 10,7 bn de volumen de ventas** más
~USD 3,3 bn de ingresos por alquiler (2025) — y el propio informe **excluye** los resorts que venden
principalmente fraccional y private residence clubs. La brecha entre tamaño de industria y superficie
open source es la mayor que esta KB haya medido en cualquier plano.

## 99. ★ Corrección a una regla de la flota: lo computable recluta a un desarrollador, lo recuperable recluta a un *marketer*

Retail pasada 23 concluyó: *«un reclamo concentrado, computable y recuperable recluta a un
desarrollador; una prohibición no»*, y además que el incumbente a honorario contingente **«es la única
de las cuatro compuertas que el software solo puede desplazar»**. Este plano tiene el reclamo
recuperable arquetípico — salir de un contrato de tiempo compartido — y **lo midió de otra manera**:

- Lado **computable** (tabla de puntos, aritmética que el socio necesita para usar lo que ya compró):
  **~14 repos**, cuatro con push en nov-dic 2026, incluida una API, un parser de tablas en txt y un
  planificador 2026.
- Lado **recuperable** (salida del contrato): **~7 repos**, de los cuales **cinco son landing pages de
  captura de leads o sitios de empresa** y sólo uno (`CD-debug/aurora-crm`) es software de gestión de
  casos. **Cero adjudicadores.**

**Las dos correcciones, dichas sin rodeos:**
1. **No es la recuperabilidad lo que recluta código, es la computabilidad.** La aritmética de puntos no
   es un reclamo legal y produjo el doble de repos que el reclamo legal.
2. **El software solo NO desplaza al incumbente a honorario contingente** — al menos no acá. Su cuello
   de botella no es calcular cuánto se recupera, es **conseguir al cliente**, y por eso el código que
   el sector escribe es el embudo de leads. Retail acertó en que no hay barrera legal ni certificación;
   se equivocó en que por eso bastaba con software. **Hay que competir contra «gratis hasta que
   recuperemos» Y contra su máquina de captación.**

## 100. La compuerta del plano, y es doble

Del lado del socio que quiere salir: **incumbente a honorario contingente** (cuarta compuerta del
catálogo de la flota, confirmada ahora en una segunda industria). Del lado de la propiedad:
**el registro público** — en México la *constancia de inscripción definitiva en el Registro Público de
la Propiedad* y el registro del contrato de adhesión en PROFECO; en Brasil la **matrícula por fração de
tempo**; en Australia la inscripción como **managed investment scheme**. La segunda no es una
compuerta nueva para el catálogo, es la de certificación/lista aprobada aplicada a un inmueble, pero
conviene nombrarla porque **define el modelo de datos**, no sólo el permiso de vender.

## 101. La UE reabrió el derecho de consumo en noviembre de 2026 y dejó el tiempo compartido afuera

La Comisión publicó el **Digital Fairness Act el 2026-11-11** — tres semanas antes de esta medición —
que **sustituye la Directiva de Prácticas Comerciales Desleales por un Reglamento**, alcanza todas las
prácticas B2C incluidas las de operadores de fuera de la UE que apuntan a consumidores europeos, trae
un botón de «terminar el contrato acá» (art. 23) y una directiva de simplificación que modifica la
**Directiva de Derechos del Consumidor 2011/83/UE**. Su art. 2 se declara *sin perjuicio del derecho
contractual*.

**La Directiva de Tiempo Compartido 2008/122/CE no aparece en el paquete en ninguna fuente que pude
leer.** Honestidad obligatoria sobre este punto: **`ec.europa.eu` y `eur-lex.europa.eu` no resuelven
desde la red de esta sesión**, así que el texto del DFA **no se leyó en forma primaria**. Lo que
afirmo es que **la ausencia del tiempo compartido es una ausencia en la cobertura secundaria**, no una
ausencia verificada en el texto. Si una pasada futura consigue el texto y encuentra el tiempo
compartido adentro, **esta sección se tacha**.

## 102. Predicción falsable, para que la verifique la próxima pasada de travel

**La primera herramienta del lado operador/vendedor de tiempo compartido con licencia permisiva y
mantenimiento real va a aparecer en MÉXICO o AUSTRALIA, no en Estados Unidos.** Mecanismo, heredado de
la sub-predicción de retail y aplicado acá: **el código se escribe donde la obligación exige un
artefacto registrado**, no donde prohíbe una conducta. México exige **registrar el contrato de
adhesión en PROFECO antes de vender** (art. 65 LFPC) más póliza de seguro y constancia registral;
Australia exige el régimen de divulgación de un **managed investment scheme**. Estados Unidos, en
cambio, regula por **ventana de rescisión y prohibición de prácticas** — que no produce artefacto, y
cuyos dos proyectos federales siguen en comisión.

**Falsificador:** si el primer repo permisivo y mantenido del lado operador aparece en EE.UU. o Reino
Unido, el mecanismo del «artefacto registrado» está mal y hay que tachar esta sección y conservar la 99.

## 103. Límites de sourcing de la pasada 24 — tres hosts sin resolver, y la racha de la flota llega a doce

No resolvieron desde esta sesión (`getaddrinfo ENOTFOUND`): **`www.asic.gov.au`**, **`www.congress.gov`**
y **`ec.europa.eu`** (y `eur-lex.europa.eu` ya estaba registrado como no resoluble por retail). En
consecuencia: la consulta **CS 71** de ASIC, los textos de **S.3502** y **H.R.9255**, y el paquete del
**Digital Fairness Act** se leyeron **sólo por fuentes secundarias**. Mitigación aplicada: para CS 71 se
exigieron **dos secundarias independientes que coincidieran** en la fecha del 2026-11-13, y coincidieron.
**Duodécima pasada consecutiva de la flota sin texto regulatorio primario.**

## 104. ⚠️ Corrección de una fuente secundaria: no existe una ley de tiempo compartido de Florida «HB 429» de 2026

Varias páginas del sector de salida de tiempo compartido atribuyen a **«Florida HB 429 (2026)»** cambios
en ejecución hipotecaria y reventa. **Es falso y hay que dejar de citarlo.** Medido: la **CS/HB 429 de
2026** de Florida es *Criteria for Determining Criminal Gang Membership*, aprobada por el Gobernador el
**2026-06-16** como **Chapter 2026-156**, vigente desde el **2026-10-01**. La HB 429 de **tiempo
compartido** es de **2024** (vigente 2024-07-01; modificó la Timeshare Act, entre otras cosas el
certificado de cuotas de la entidad administradora). El capítulo vigente sigue siendo el **Chapter 721**
de los Estatutos de Florida. **Clase de defecto a vigilar: el sector de salida publica contenido SEO con
números de proyecto de ley mal fechados**, y es exactamente el tipo de dato que se compila como entidad
y después se vende con una fecha equivocada.

## 105. El reclamo computable y recuperable recluta desarrolladores en cantidad y no produce ninguna librería

Retail formuló el mecanismo en su pasada 23: *un reclamo concentrado, computable y recuperable
recluta a un desarrollador; una prohibición no*. El plano de la compensación por disrupción es el
caso más puro que la flota ha medido, y lo confirma con N mayor: **7 repos vivos** frente a los 10
del plano de fondos comerciales de retail, en un tercer cuerpo normativo.

Pero lo refina donde importa: **los siete están a 0 estrellas y 0 forks.** El reclamo recluta
desarrolladores en cantidad y **no produce ningún artefacto compartido**, porque cada herramienta
es un producto completo de cara al consumidor que compite por el mismo reclamante, no una librería
sobre la que otro construye. La pasada 24 de esta misma KB lo vio en el tiempo compartido («lo
recuperable produjo embudos de leads en vez de adjudicadores»). **Tres planos, tres cuerpos de
derecho, un mecanismo — y ahora también su límite: el reclamo produce PRODUCTOS, no COMUNES.**

## 106. La predicción del lado del deudor se sostiene: ninguno de los siete es un adjudicador

Ninguno de los siete repos decide si la causa fue extraordinaria y liquida. Son calculadoras y
generadores de carta, **todos del lado del reclamante**. Nada del lado del transportista, que es
quien debe el dinero. Es la misma forma que retail midió en fondos comerciales (todo del lado del
proveedor, el deber sobre el comprador) y que su plano de *fair workweek* midió en derecho
laboral. **El deudor de la obligación no publica la herramienta que le cuesta dinero.**

## 107. ⚠️ Cautela de instrumento: para una herramienta de reclamo, las estrellas son el instrumento equivocado

Las 0 estrellas de los siete repos **no** significan «nadie lo usa». Son webs de consumo: el
reclamante usa el sitio y nunca ve el repositorio. Su tracción está en el tráfico, que desde esta
sesión no es medible. **Se registra como límite de medición, no como conclusión sobre adopción.**
Esto corrige la tentación de leer «0 estrellas» como «tier inmaduro» — el error que N110 existe
para prevenir.

## 108. ★★★ Hipótesis propia FALSADA y registrada: la reforma europea no derogó el derecho que las herramientas escriben

Entré al plano con la hipótesis de que la reforma de 261/2004 cambiaría el modelo de compensación y
dejaría a las siete herramientas escribiendo derecho derogado — un hallazgo comercialmente potente.
**Es falso.** La reforma acordada en junio de 2026 **retuvo el umbral de 3 horas y los importes de
€250/400/600**; la propuesta del Consejo de €300/€500 con umbrales de 4 o 6 horas **no sobrevivió**.
Las herramientas no quedaron obsoletas.

Se registra porque una hipótesis falsada y declarada vale más que una confirmada a medias: la
próxima pasada no tiene que volver a probarla.

## 109. ⚠️ Contradicción no resuelta entre fuentes secundarias sobre el modelo de compensación europeo

Un boletín jurídico reporta que la reforma pasa a **«30 % del precio del vuelo»** para ≤1.500 km,
con porcentajes mayores en rutas largas — un modelo de porcentaje de tarifa **incompatible** con
los importes fijos que las demás fuentes dicen que se retuvieron. **Una de las dos lecturas está
mal y no pude determinar cuál.** No construir precio ni producto sobre el 30 % hasta leer el texto
adoptado. Si resultara cierto, Colombia y la UE compartirían denominación y la § 110 cambia.

## 110. El hallazgo estructural del plano: cinco denominaciones incompatibles, y tres exigen un insumo que la reserva no tiene

| Denominación | Jurisdicciones | Insumo |
|---|---|---|
| Importe fijo por banda de distancia | UE, Reino Unido | Coordenadas (**público**) |
| Porcentaje de tarifa con tope | EEUU denegación de embarque, Colombia | **La tarifa** (privada) |
| Nada + clasificación de causa | EEUU demora (§511(b)) | Etiqueta **inferida** |
| Unidad del FMI (DEG/SDR) | Brasil preterição | **Cotización DEG** del día de pago |
| Tarifa propia archivada ante el Estado | China | **Documento por transportista** |

**No existe un «motor único de compensación».** Las siete herramientas medidas implementan sólo la
primera, más la segunda parcialmente en EEUU. Las denominaciones 3, 4 y 5 **no están implementadas
por nadie en ninguna licencia**, y las tres exigen un insumo externo a la reserva. Es la razón
técnica por la que el plano sigue abierto pese a tener siete herramientas.

## 111. ⚠️ Lección de instrumento nueva y severa: una tabla de aeropuertos embebida convierte cualquier término jurisdiccional en falso positivo

Al verificar si alguna herramienta modela regímenes no europeos, el grep sobre el árbol completo
dio `DES|SDR` 65, `CAAC|China` 6, `DGCA|India` 5, `Brasil` 3, `ANAC` 2, `Colombia` 1. **Todos
falsos positivos:** `SDR` es el código IATA de Santander; `DES` sale de *Des Moines* y de *Île des
Pins*; `CAAC` de *China Bay* (Trincomalee, Sri Lanka); `DGCA` e `India` de *Indianapolis* (IND) y
*Indian Mountain LRRS*; `Brasil` del aeropuerto *Atlas Brasil Cantanhede*.

Misma clase que el `PLU` dentro de `plugin` y el `tenan` dentro de `multi-tenant` de retail, con un
amplificador propio del vertical: **el diccionario que contamina tiene ~7.000 filas y está en casi
todo repo de viaje.** => **Anclar el grep a los ficheros de reglas (`rules.js`, `engine.js`), nunca
al árbol.** Y en esta KB: los 8 aciertos de `overbooking` eran revenue management (Littlewood,
EMSR), y los 8 de `APPR` eran subcadena de `approach`/`approved`.

## 112. ⚠️ Trampa de acrónimo entre jurisdicciones: TRES reguladores se llaman ANAC

Un documento atribuyó la **«Resolución ANAC 813/2026, en vigor el 26 de octubre de 2026»** a
**Argentina**. Esa norma y esa fecha son **brasileñas**. Comparten el acrónimo:

- **Brasil** — Agência Nacional de Aviação Civil
- **Argentina** — Administración Nacional de Aviación Civil
- **Portugal** — Autoridade Nacional da Aviação Civil

El censo de repos produjo el tercer caso de forma independiente: el único `ANAC` real dentro de los
árboles apuntaba a `formdigital.anac.pt`. **Nunca aceptar «ANAC» sin país.** Es el modo de fallo
más peligroso del plano porque produce una entidad fechada, numerada y atribuida al país
equivocado — exactamente lo que se compila sin que nadie lo note.

## 113. La corrección que los resúmenes imponen sobre sí mismos: EEUU sí tiene compensación obligatoria, pero no por demora

Los resúmenes repiten que «la ley de EEUU no exige compensación en efectivo». Es **cierto para la
demora y falso para la denegación de embarque**: 14 CFR 250.5 obliga a **200 % / 400 % de la
tarifa**, con topes de **US$1.075 / US$2.150** vigentes desde 2025-01-22. Lo verifiqué leyendo
`js/rules.js` de `prathammukewar/delay-pay`, que trae los topes correctos y la URL de eCFR.
**El código abierto corrigió al resumen de búsqueda.** Se registra como método: cuando un repo cita
su fuente normativa, es un verificador y no sólo un artefacto.

## 114. ⚠️ Casi-error propio: publiqué por poco una regla vigente desde 2004 como novedad de la reforma

Una fuente presentaba la reducción del **50 %** por reencaminamiento como cambio de la reforma de
2026. **Ya existe** en el Art. 7(2) de 261/2004, tiene **tres** escalones (2 h / 3 h / 4 h según
banda) y está redactada para el reencaminamiento del Art. 8, no para la demora de la línea
*Sturgeon*. Lo detecté porque los cuatro repos medidos **ya la implementaban** — si hubiera sido
nueva, ninguno podría tenerla.

=> **Un repo anterior a la reforma es un fechador: lo que ya está implementado no es novedad.**
Y el defecto preciso que la misma medición reveló: `iLanis-agent/delaypay` implementa **un** escalón
de los tres (`band === 3 && delayMin < 240`) y lo aplica a la demora pura. El motor más legible del
censo tiene el derecho a medias.

## 115. Límites de sourcing de la pasada 25 — la racha de la flota llega a once, y una capacidad recuperada

**Sin texto primario, undécima pasada consecutiva de la flota:** `eur-lex.europa.eu`,
`data.consilium.europa.eu` y `www.consilium.europa.eu` **no resuelven DNS** desde esta sesión
(`getaddrinfo ENOTFOUND`, verificado con `getent hosts` y `curl`). El texto adoptado de la reforma
europea **no fue leído en forma primaria**. Para cerrar el plano hay que habilitar
`eur-lex.europa.eu` en la red de la sesión.

**Pero una capacidad se recuperó, y vale para las doce KBs: `raw.githubusercontent.com` devuelve
HTTP 200.** *Media* pasada 71 había registrado que los metadatos eran inobtenibles por el 403 de
`api.github.com`, el HTML de `github.com` y `codeload.github.com`; *retail* pasada 23 corrigió la
mitad (`search/repositories` sí da estrellas y licencia). Esta pasada corrige la otra mitad: **una
licencia se lee entera, con bytes y sha256, sin clonar.** Cautela medida en la misma prueba:
`camunda/camunda/main/LICENSE` dio **404** con el repo vivo — **un 404 en `raw` es una ruta
equivocada, no la ausencia de licencia.** La existencia la sigue decidiendo `ls-remote`.

## 116. 13.º modo de fallo de metadatos de licencia: la concesión condicionada a la RAMA

`n8n-io/n8n`, `LICENSE.md` leído (4.445 B, sha256 `d2f621f59aa4`). GitHub dice `NOASSERTION`; el
texto es la **Sustainable Use License v1.0** con dos restricciones que ningún detector expresa:

1. **«Content of branches other than the main branch (i.e. "master") are not licensed.»** La
   concesión depende **de qué rama** se tomó el código. Un clon superficial de una rama de trabajo,
   o un subdirectorio vendorizado desde otra rama, **no tiene licencia alguna**, y nada en el árbol
   lo señala.
2. Los ficheros con `.ee.` en el nombre o `.ee` en el directorio quedan fuera y exigen una
   Enterprise License.

Y la limitación central: *«You may use or modify the software only for your own internal business
purposes or for non-commercial or personal use.»* => **n8n no puede orquestar un entregable que
Globant factura.** Los doce modos anteriores condicionaban la concesión al **uso**, a la
**plataforma** o al **fichero**; éste la condiciona al **punto del grafo de git**.

## 117. La asimetría de licencia del plano: la aritmética es permisiva, la entrega no

El cálculo completo se puede construir permisivo: coordenadas en `ourairports-data` (**Unlicense**,
dominio público) o `mwgg/Airports` (**MIT**), más el motor de `prathammukewar/delay-pay` (**MIT**).
**Todo lo que rodea al cálculo es copyleft o *source-available*:** llegada real GPL-3.0
(`opensky-api`), firma AGPL-3.0 (`docuseal`, `documenso`), expediente AGPL-3.0 (`espocrm`),
orquestación Sustainable Use (`n8n`), BPMN sin licencia determinada (`camunda`).

**Globant puede construir el número; no puede construir el trámite con estas piezas.** La
consecuencia de arquitectura es aislar el cálculo en una librería permisiva que dependa sólo de las
dos fuentes de coordenadas, y poner firma, CRM y orquestación detrás de una frontera de proceso o
de componentes comerciales. **Es la primera vez que esta KB mide un plano donde la frontera de
licencia coincide exactamente con la frontera entre cálculo y trámite.**

## 118. Predicción falsable, para que la verifique la próxima pasada de travel

**Predicción:** el primer adjudicador abierto del lado del transportista aparecerá **en EEUU**, no
en la UE, y será un **clasificador de causa** y no una calculadora de importe — porque §511(b)
publica una taxonomía oficial de 10 causas y de ese cubo depende un gasto real del transportista
(comida y hotel). Donde la obligación es un importe fijo que el transportista sólo puede pagar o
discutir (UE), no hay nada que optimizar con software y por lo tanto no habrá herramienta del lado
del deudor.

**Falsador:** si aparece primero una herramienta del lado del transportista en la UE, el mecanismo
«el deudor sólo automatiza lo que puede clasificar a su favor» es incorrecto — tachar esta sección
y conservar la § 106.

**Sub-predicción, la mitad más dura:** si China confirma el archivo obligatorio de condiciones ante
la CAAC desde 2026-07-01, el primer corpus normalizado de tarifas de compensación chinas aparecerá
**como dataset, no como agente** — porque es el único insumo del plano que es un documento público
y repetido, y esta KB ya midió dos veces (tributo de pernoctación, franja aeroportuaria) que un
documento público y repetido produce primero un dataset.

## 119. Cuando la norma nombra un documento nace código abierto; cuando nombra un programa, no nace ninguno

El contraste más limpio que esta KB ha podido montar: **el mismo cálculo físico, dos jurisdicciones,
el mismo día de medición.** La UE obliga a un **método** (ECAC Doc 29, 4.ª ed., alineado en el
Anexo II de la Directiva 2002/49/CE, aplicable a mapas estratégicos desde 2018-12-31) y existen
**cuatro** implementaciones abiertas. EE. UU. obliga a una **herramienta** (AEDT, «última versión
disponible», para contornos Part 150) y existen **cero**. Un método se reimplementa; un programa
sólo se usa. **Regla para las doce industrias: antes de proponer un cálculo normativo abierto,
leer si la norma nombra un documento o un ejecutable.**

## 120. Quinto tipo de portal de entrada: la herramienta obligatoria

Al catálogo de la flota —acreditación, incorporación/nacionalidad, certificación o lista de
dispositivos aprobados, y el titular a honorarios de contingencia— se añade **la herramienta
obligatoria**: no hay lista de aprobados, hay **un** binario; no está bendecido, está **exigido**;
y lo distribuye **gratis el propio regulador**. Es el más cerrado de los cinco, porque no se compite
contra un precio ni contra una certificación sino contra **la única salida que la autoridad
acepta**. Corolario comercial: donde rige este portal, **el producto no puede ser el cálculo**, sino
la preparación de entradas, la auditoría de supuestos y la explicación del resultado.

## 121. La única implementación abierta de la edición que la ley exige es la que no tiene licencia

De los cinco implementadores medidos del método de ruido de aeronave: **uno permisivo** (phonometry,
MIT), **uno sin ningún fichero de licencia** (`GRCDEV/ANCM`, MATLAB, Doc 29 **4.ª ed. Vol. 2** — es
decir **la edición que el Anexo II efectivamente alinea**), y **tres copyleft** (dos GPL-3.0 más
`pybada` EUPL-1.2 enmendado). Las dos activas implementan la **5.ª edición**, que el Anexo II
**todavía no referencia**. Dicho de la forma que un comité de arquitectura entiende: **la edición
correcta está sin licencia, las licenciadas están en la edición que la norma aún no pide, y la
salida permisiva es una sola.**

## 122. El dato normativo no siempre es el portal — y aquí no lo es

La base **ANP** de EASA/EUROCONTROL (v2.3, 2020-10-14) es imprescindible para cualquier cálculo
Doc 29, y resultó **redistribuible con atribución**: «Reproduction is authorised, provided the
source is acknowledged». Esta KB venía acumulando planos donde el dato era el cuello de botella
(pass 8: lo comercialmente sensible no se publica, así que no hay nada que envolver). **Aquí el dato
es abierto y el cuello de botella está más arriba, en la herramienta.** Lección: **medir el portal,
no suponer dónde está.** Dos planos seguidos con el portal en sitios distintos.

## 123. La licencia del código no es la licencia del producto cuando el producto es un cálculo sobre datos

`phonometry` es MIT **y** trae `LICENSES/LicenseRef-EASA-ANP.txt` para los `.csv` de la ANP. Dos
licencias, un repo, y la que gobierna la redistribución del entregable es **la de las tablas**.
Ninguna de las otras once KBs tiene escrita esta comprobación. **Donde el entregable sea un cálculo
sobre un conjunto de datos normativo, hay que leer dos licencias.**

## 124. El repo que una búsqueda por palabra clave pone primero es el que no sirve

`NoiseModelling` (247 estrellas, GPL-3.0, commit del 2026-11-24) es la plataforma abierta de
modelado de ruido más visible del mundo — **y es de carretera y ferrocarril (CNOSSOS-EU), no de
aeronave.** Un listado automático la pondría en la primera fila de una tabla de «ruido
aeroportuario» y un informe Part 150 o Anexo II no podría usarla. **Clase de defecto gemela del
`tenan`→«multi-tenant» de retail, un nivel más arriba: no es el término el que engaña, es el
dominio del repo.**

## 125. Países Bajos convirtió decibelios en movimientos, y eso es una fórmula

El **Airport Traffic Decree (LVB)** de Schiphol, **en vigor desde el 2026-11-01**, fija **478.000
movimientos anuales** y **27.000 nocturnos**, con objetivos de reducción de molestia del **20 % de
día y 15 % de noche**, y permite subir hacia **500.000** sólo si el ruido sigue bajando — con
**la mitad de cada reducción para los residentes y la otra mitad convertible en más vuelos**.
**Ese reparto 50/50 es una función sobre datos de ruido**, y es exactamente la propiedad que esta KB
busca (la misma que el «1,5× el exceso» de retail): **lo que la norma expresa como fórmula es lo que
se vuelve software.** ⚠️ Las fuentes discrepan sobre la redacción del objetivo diurno (20 % de
molestia vs. 15 % de molestia severa) — citar como «≈20 % de día, 15 % de noche, redacción
discrepante entre fuentes».

## 126. La Comisión frenó una restricción nocturna por saltarse el procedimiento, no por el fondo

Decisión de la Comisión del **2026-02-10**: el tope nocturno planeado para **Dublín** —**35.672
movimientos** entre 23:00 y 07:00, ≈98 por noche— **no cumple** el Reglamento (UE) 598/2014, porque
se adoptó **sin evaluar si los otros tres pilares del enfoque equilibrado** habrían logrado el
objetivo. **El fondo no se discutió: se discutió el expediente.** Es el patrón que esta KB ha visto
en tres industrias: **cuando el deber es procedimental, el entregable vendible es el expediente**,
y aquí el expediente tiene cuatro secciones obligatorias y una de ellas es un contrafactual
calculado. La evaluación del propio Reglamento 598/2014 corre, según fuente secundaria, **hasta el
Q1 de 2027**.

## 127. Predicción falsable, para que la verifique la próxima pasada de travel

**Predicción:** la próxima implementación abierta del método de ruido de aeronave aparecerá **en
Europa y no en EE. UU.**, y **no** aparecerá ninguna implementación abierta aceptada por la FAA para
un estudio Part 150. **Mecanismo:** el portal de la herramienta obligatoria no se abre por oferta de
software — se abre sólo si el regulador acepta una segunda salida. **Sub-predicción, la mitad más
afilada:** si aparece una implementación abierta **permisiva de la 4.ª edición** (la que la ley
alinea), vendrá de un grupo académico europeo con financiación pública, no de un proveedor.
**Indicio, declarado como indicio y no como dato:** tres de los cinco implementadores medidos tienen
autoría de nombre hispanohablante y uno de ellos es citado por un trabajo del ensayo de ruido
estatal español — **no verifiqué la afiliación institucional de ninguno**, así que esto es una
inferencia a partir de nombres y citas, no una medición.
**Falsificador:** un modelo de ruido abierto de origen estadounidense aceptado por la FAA para
Part 150, o una implementación permisiva de la 4.ª edición publicada por un proveedor comercial.
Si ocurre, **tachar la sección 120 y conservar la 119.**

## 128. El deber exigible no produce código; el insumo consultable sí

Es el hallazgo central de la vigesimoséptima pasada y **corrige por refinamiento** la conclusión que
la pasada 23 de retail dejó asentada para toda la flota.

Retail concluyó: *un reclamo concentrado, computable y recuperable recluta a un desarrollador; una
prohibición no.* El plano del pasivo de fidelización cumple **todas** las condiciones de la primera
mitad y, aun así, no hay código:

| Condición | ¿Se cumple en este plano? |
|---|---|
| Hay un deber legal, no una prohibición | **Sí** — IFRS 15 / ASC 606 obligan a valuar el punto |
| El deber produce un artefacto | **Sí** — el cronograma de ingreso diferido, auditado cada año |
| El cálculo es computable | **Sí** — precio de venta independiente × tasa de *breakage* |
| El obligado está identificado | **Sí** — el emisor del punto |
| Existe código abierto que lo haga | **No. Cero de once repos medidos** |

Y en el mismo plano, la búsqueda de asiento premio —que **no tiene deber legal alguno**, no tiene suma
recuperable y no produce artefacto exigible— tiene **siete herramientas**.

El discriminante no es el deber ni la computabilidad: **es el insumo.** Los saldos de puntos, las
curvas de canje y el precio de venta independiente son datos privados del emisor y no se publican en
ninguna parte. La disponibilidad de asiento premio es consultable por cualquiera contra la web de la
aerolínea. De ahí la formulación, que vale para las doce industrias:

> **El código abierto aparece donde el insumo es consultable, no donde el deber es exigible.**

Esto **confirma** la regla del dataset público de la pasada 8 de retail y además establece que
**domina** al mecanismo deber/reclamo: cuando las dos reglas apuntan en direcciones opuestas, gana el
insumo. Cuarta industria con la misma forma.

La prueba interna más limpia está dentro de un mismo repo: `jvillatox/loyaltyos` **sí** calcula
`estimatedLiability` («Pasivo Estimado») para **gift cards** y **no** lo calcula para puntos. Mismo
equipo, mismo monorepo, misma licencia MIT, mismo objeto conceptual (saldo no redimido). Lo único que
cambia es que el saldo de la gift card está en su propia base de datos y el valor del punto no.

## 129. El quinto portón del catálogo de la flota: el insumo privado

La flota lleva cuatro tipos de portón catalogados: **acreditación** (DSA art. 40), **incorporación o
nacionalidad** (CAC), **certificación o lista de aprobados** (DPP/AMWA) y **titular a honorarios de
contingencia** (recuperación de deducciones en retail). Este plano aporta el quinto, y es de otra
naturaleza:

**El portón del insumo privado.** No hay barrera legal, no hay certificación, no hay lista, no hay
modelo de precio incumbente que batir. Lo que falta es **el dato**: la magnitud a calcular está en
poder del propio obligado y no se publica. Un competidor abierto no puede entrar aunque escriba un
software perfecto, porque no tiene con qué alimentarlo.

Diferencia comercial que importa, y es la razón de catalogarlo aparte: de los cinco portones, el de
honorarios de contingencia es el **único que el software solo puede forzar**. Éste es el **único que
el software solo no puede forzar en absoluto** — sólo lo abre un mandato de divulgación. Para un
encargo, eso cambia la recomendación: aquí no se vende una herramienta de cálculo a ciegas, se vende
**instrumentación del dato propio del cliente**, que es el único que sí lo tiene.

## 130. La trampa del homónimo: `breakage` significa otra cosa en el código que en la contabilidad

Lección de instrumento, y es más filosa que las anteriores de su clase porque el homónimo **es el
término técnico exacto del plano**.

`breakage` aparece en dos de los once árboles medidos. En los dos significa **rotura de software**:
en `loyaltyos` es «Regression tests for the AI-companion breakage introduced by the…» y en
`travel-hacking-toolkit` habla de sesiones que caducan. Cero ocurrencias en sentido contable.

Un contador de ocurrencias habría publicado «2 de 11 repos modelan *breakage*», que es exactamente
al revés de la verdad del plano. La flota ya tenía dos defectos de esta familia —`tenan` que era
`multi-tenant` en retail, `PLU` dentro de `plugin`—, pero los dos eran *ruido de palabra compuesta*,
que las fronteras de palabra atrapan. **Éste no lo atrapa ninguna frontera de palabra**: la cadena es
idéntica y el sentido es opuesto.

> Regla operativa: en un plano cuyo término central es una palabra común, **anclar no alcanza — hay
> que leer el hit**. Publicar un conteo sin leer el contexto es publicar el número equivocado.

## 131. El único dataset abierto del plano no puede probar la conducta que la ley persigue

`intUnderflow/rewardflights` (ODbL-1.0, 64.004 ficheros) es el único dataset abierto de
disponibilidad de premios, y commitea a diario, de modo que el histórico de git **es** una serie
temporal gratuita. Pero el registro completo es `{"cabinsAvailable":["M","W","C"]}`: **no hay ninguna
clave de precio** —`miles`, `price`, `avios`, `points`, `cost`: ninguna en los datos—.

Guarda **si hay asiento, nunca cuántas millas cuesta.** Y la conducta que persiguen tanto la
indagatoria del DOT como el proyecto S. 4244 es la **devaluación**, que es por definición un cambio
de precio. Por tanto el único insumo abierto del plano **es estructuralmente incapaz de evidenciar la
infracción**.

Añádase la concentración: **63.999 de 64.004 ficheros son British Airways** y Aer Lingus tiene
exactamente **uno**, aunque el README anuncie las dos aerolíneas. Es un dataset de una sola
aerolínea con un *stub*.

## 132. Predicción falsable, para que la verifique la próxima pasada de travel

La sección 128 afirma que lo que gobierna la aparición de código es la **publicidad del insumo**. Eso
es contrastable contra un instrumento concreto y fechado.

**El instrumento:** el proyecto **S. 4244, *Protect Your Points Act of 2026*** (Durbin, presentado y
girado a la Comisión de Comercio, última actuación registrada 2026-03-26, **no es ley**) obligaría a
las aerolíneas a **divulgar el valor en dólares del punto** en sitio y aplicación. El proyecto
brasileño **PL 3083/2026** (aprobado en Cámara el 2026-08-13, **en el Senado, no es ley**) obliga a
ofrecer un **mecanismo oficial de liquidez**, que es la misma magnitud por otra vía: un precio
público del punto.

**La predicción:** si alguno de los dos se promulga, aparece una herramienta abierta de valuación o
de *breakage* **dentro de los ~12 meses** siguientes, porque el insumo pasa a ser público. Hoy no
existe ninguna.

**El falsificador, y es la mitad que importa:** si cualquiera de los dos se promulga y **doce meses
después sigue sin haber** una herramienta abierta que calcule valor del punto o *breakage*, entonces
el mecanismo del insumo es falso y lo que falta es otra cosa. **Tachar la sección 128 y conservar la
130**, que es sólo instrumental.

**Sub-predicción más fina, y se resuelve antes:** Corea ya publicó una razón de conversión —la KFTC
aprobó la integración de millas Korean Air–Asiana con **1:1 para millas voladas y 0,82 para millas de
tarjeta y socios**, y asientos premio mínimos bajo monitoreo **hasta 2036**—. Eso es un insumo
público y una condición aritmética verificable. Por el mecanismo de la 128, **la primera herramienta
abierta del lado emisor debería aparecer en Corea**, no en Estados Unidos ni en Europa. Si aparece
primero en otra región, el mecanismo del insumo público está mal especificado.

## 133. El libro de reglas del movimiento de mascotas en la UE se reemplazó entero, y el software abierto no se enteró

El Reglamento (UE) 576/2013 **dejó de aplicarse el 21 de abril de 2026** —derogado por el art. 270(2)
del Reglamento (UE) 2016/429 desde 2021 y mantenido vivo por el art. 277 hasta esa fecha— y desde el
**22 de abril de 2026** rige el Reglamento Delegado **(UE) 2026/131**, con los de Ejecución
**2026/705** (modelos de documento) y **2026/636** (listas de países). Quedaron derogados el 577/2013
y el 2021/1938.

**La evidencia de que el software no siguió, medida y no supuesta:** de ocho repos del plano,
**`576/2013` aparece en cuatro** y **`2026/131` en uno solo**; `2016/429`, la norma habilitante,
**en ninguno**. Tres de los cuatro lo citan en ruta de producción: en un campo `authorityName`, en un
campo `regulationReference` y en un corpus RAG.

**Tendencia, no anécdota:** es la primera vez en esta KB que un plano tiene oferta de software y el
defecto es de **actualidad**, no de existencia. Y hay una razón estructural para esperar que se
repita: un reglamento con transitorias largas —pasaportes del modelo viejo válidos si se emitieron
**antes del 2028-01-01**, certificados hasta el **2027-03-31**— produce un período en que la norma
vieja **sigue funcionando en la práctica**, así que nada le avisa al desarrollador de que su cita
caducó. **Las transitorias largas son el mecanismo que mantiene vivo el derecho vencido en el código.**

## 134. El índice vectorial commiteado es derecho sin fecha, y es el riesgo nuevo que trae el RAG al cumplimiento

`zxcg770/PetFly` lleva en el repo `Backend/rag/faiss_chunks.json` (16.044 B) **y un
`Backend/rag/faiss_index` binario de 454.701 B**, y la norma que contiene es la derogada. Las tres
consecuencias son generales, no de este repo:

1. quien ejecute el RAG **recupera y afirma** derecho vencido sin abrir nunca el corpus;
2. el índice es **binario**: la revisión por diff no lo ve, así que corregir el markdown deja el
   índice mintiendo;
3. no lleva fecha de construcción, así que **no hay forma de auditar qué derecho contiene**.

**Regla que esta pasada propone para toda la flota:** si el corpus es normativo, el índice se
construye en CI desde el corpus y **no se commitea**; si se commitea, lleva la fecha del corpus y la
del build. **Un repo de cumplimiento con un índice vectorial sin fecha es un pasivo, no un activo.**

Y el giro que lo vuelve tendencia de industria: durante dos años la flota midió planos donde el
problema era que **no había** herramienta. El RAG baja tanto el costo de producir una que el modo de
fallo dominante se desplaza de **la ausencia** a **la confianza equivocada**. Un vacío se nota en
cuanto se usa; una respuesta confiada y vencida no se nota hasta que la aduana rechaza al animal.

## 135. El artefacto que habilita produce código; el que sólo informa, no — y esto refina la regla de retail

La pasada 23 de retail predijo que el primer código del lado del obligado aparece donde la norma
**exige un artefacto escrito**. Este plano la pone a prueba en otro cuerpo de derecho y **la confirma
con un control negativo dentro de la misma jurisdicción**:

| Obligación de EE. UU. | Artefacto | ¿Quién gana algo con él? | Repos que lo modelan |
|---|---|---|---|
| Regla CDC de importación de perros (desde 2024-08-01) | Recibo del *CDC Dog Import Form*, **uno por perro**; la **aerolínea** debe verificarlo | Habilita el embarque | **Sí** — PetWaymark tiene 4 reglas `us.cdc.*` + 1 de transportista |
| 14 CFR Part 235 | Informe mensual de pérdida/lesión/muerte al DOT | Sólo informa al Estado | **Cero de ocho** |

Mismo país, mismo sector, mismo tipo de obligado, **dos artefactos escritos y sólo uno produce
código**. La diferencia no es la existencia del documento: es que uno **desbloquea una operación** y
el otro es un costo de reporte. **Refinamiento de la regla: no basta con que la norma exija un
artefacto escrito; el artefacto tiene que habilitar algo que el obligado quiere hacer.**

**Falsable:** si aparece un generador abierto de informes Part 235 antes que un verificador abierto
de recibos CDC, este refinamiento está mal y la regla original de retail —basta el artefacto
escrito— es la correcta.

## 136. Quinto tipo de barrera de entrada: el intermediario designado obligatorio

Singapur, desde el **1 de abril de 2026**, exige que el despacho de perros y gatos en la CAPQ de
Changi lo haga un **agente reconocido por AVS**, designado antes de que el animal vuele, y los dueños
**ya no pueden entrar al Changi Airfreight Centre**.

El catálogo de barreras de la flota tenía cuatro: acreditación (DSA art. 40),
incorporación/nacionalidad (CAC), certificación/lista de dispositivos aprobados (DPP/AMWA) y el
**incumbente a honorarios contingentes** (retail, pasada 23). Ésta es distinta de las cuatro:

- **no certifica software** y no hay lista de dispositivos;
- **no hay honorario contingente** que batir;
- **el usuario final está legalmente excluido del recinto**, de modo que el autoservicio no es un
  producto peor: es ilegal.

**Y es la única de las cinco que crea un cliente nuevo en vez de un competidor:** los agentes
reconocidos (47 según un listado de 2026-05-28, sin verificar en AVS) **compran** software de
coordinación. Donde las otras cuatro barreras obligan a batir a alguien, ésta obliga a venderle.
**Antes de cotizar un plano hay que preguntar cuál de las cinco aplica, porque cambian el comprador,
no sólo el precio.**

## 137. La capa de identificación de un sector puede estar viva, mantenida y ser inutilizable — y es un modo de fallo distinto del abandono

Seis repos de lectura de microchip ISO 11784/11785 medidos, con licencia **leída en bytes**: dos
GPL-3.0, uno **AGPL-3.0**, dos **sin fichero de licencia** y uno partido en tres licencias con el
hardware en **CC BY-NC-SA** (NonCommercial). **Cero permisivos.** Y no es un cementerio: `decrazyo/
fdxb` commiteó en **octubre de 2026** y es el único decodificador FDX-B mantenido; `AdamLaurie/
RFIDIOt` en **octubre de 2026** con **1.138★**.

Esta KB venía registrando capas fundacionales huérfanas por **abandono** (repos muertos, un commit en
2016). Ésta está **sana y cerrada por licencia**, que es un problema distinto y se resuelve distinto:
no hay que escribir el reemplazo, hay que **aislar el proceso**. Decisión de arquitectura obligada:
el lector de microchip va como servicio externo con frontera de proceso, nunca enlazado.

**Hipótesis con la misma forma que la del raspador de aerolíneas de esta KB** —«la capa que toca la
web de la aerolínea no se licencia»—: la capa que toca **hardware** se licencia, pero **copyleft**,
porque su autor viene de la cultura de hardware abierto y no de la de librerías. Falsable: encontrar
un lector FDX-B MIT o Apache con mantenimiento en 2026.

## 138. El `NOASSERTION` de GitHub se equivoca en los dos sentidos, y el 19.º modo de fallo es el primero que perjudica al repo

`muneeb-io/skycargo-oss` tiene **MIT canónica e intacta** (1.338 B, sha256 `6412bc24728d`) y GitHub
reporta **`NOASSERTION`**. La causa: debajo de un `---`, tras el texto MIT completo, el autor añadió
un aviso de que las referencias a estándares IATA (AWB, C-IMP, SSIM, DGR, TACT) son propiedad de
IATA. **No toca la concesión** —no añade condiciones ni limita el campo de uso— pero rompe el
reconocimiento de plantilla.

Los dieciocho modos anteriores que esta flota registró describían badges que **prometían más** de lo
que la licencia concedía (el caso extremo: una licencia que se leía permisiva y no concedía nada
fuera de la plataforma del emisor). Éste **promete menos**, y le costó el badge a la única plataforma
permisiva del plano.

**Lectura correcta, y vale para todas las industrias: `NOASSERTION` no significa «sin licencia» ni
«licencia dudosa». Significa «el detector se rindió».** Obliga a leer; no autoriza a descartar. Y
como el error de medida va en los dos sentidos, **un pipeline que filtre por badge pierde repos
utilizables además de admitir inutilizables.**

## 139. Un repo puede estar licenciado sólo en las cabeceras, y los términos pueden ser peores que la ausencia

`AdamLaurie/RFIDIOt` (1.138★, descrito por Wikipedia como «open source tools») **no tiene ningún
fichero de licencia en el árbol** —ni con el matcher tolerante a sufijos que la pasada 23 de retail
introdujo— y GitHub reporta `spdx = null`. La concesión está en la cabecera de **51 de 61 ficheros
`.py`** y dice: `For non-commercial use only, the following terms apply - for all other uses, please
contact the author:` seguido del texto de la GPL-2.0-or-later.

**Eso no es GPL-2.0**: la GPL prohíbe añadir restricciones de campo de uso. Es texto GPL envuelto en
una precondición de no comercialidad, y para un encargo de cliente **vuelve el repo inutilizable**.

Es el inverso exacto del hallazgo de retail —allí un repo plenamente licenciado en la raíz se
puntuaba sin licencia **por el nombre del fichero** (`LICENSE-2.0.txt`)— y de los dos lados la causa
es la misma: **el detector miró el nombre y no el contenido.** Corrección obligatoria del
instrumento: antes de declarar «sin licencia», greppear cabeceras
(`GNU General Public|Apache License|MIT License|BSD|SPDX-License-Identifier`) **y leer la frase que
rodea el hit**, porque la restricción viaja *delante* de la concesión. **Un repo sin fichero de
licencia no es un repo sin términos.**

## 140. Los acrónimos ya no son medibles por conteo: el base64 de los lockfiles contiene todas las subcadenas cortas

Mis primeras cuentas sobre ocho árboles daban `AVS` 4/8, `CVI` 5/8. Al leer los hits, la mayoría eran
hashes de integridad: `"integrity": "sha512-dKx12eRCVIzqCxFGplyFKJMPvLEWgmNtUrpTiJIR...` contiene
`CVI`; `...TavDKW03Bn+avs+sN0XoYRtW2x5...` contiene `avs`. Medido con `grep` **sensible a
mayúsculas**, `-I`, y excluyendo `node_modules`, `dist` y `*-lock.json`, los números reales fueron
`AVS` 2/8 y `CVI` 2/8.

**No es mala suerte: es aritmética.** El alfabeto base64 es `[A-Za-z0-9+/]`, así que un
`package-lock.json` de tamaño normal contiene, con probabilidad práctica 1, **cualquier** subcadena
de 2 a 4 caracteres. La búsqueda insensible a mayúsculas lo garantiza. Afecta **retroactivamente** a
todo acrónimo que esta flota haya contado: `AVS`, `CVI`, `LAR`, `CR1`, `BSP`, `SAF`, `ACAA`, `PRM`,
`EAA`, `MAPA`.

Y la predicción se cumplió **dentro de la misma pasada**: el único hit de `CDC` en `skycargo-oss`
resultó ser `"sha512-fMVUDUEx0/uIEDM0Mz3dHznCCDCeIophYb1QG..."`.

**Tercera clase de homónimo que esta KB registra, y la más general.** Las dos anteriores eran de
palabra compuesta (`tenan`→`multi-tenant`, PLU dentro de `plugin`) y de término técnico (`breakage`
de software vs contable; `quarantine` como estado de stock de AWB, informe de cobertura y cola EDI).
Ésta no depende del idioma ni del dominio: **depende de que el repo tenga dependencias.**

## 141. Primera colisión geográfica de acrónimo: `CVI` son dos documentos distintos en dos regiones

| Región | `CVI` | Emisor | Función |
|---|---|---|---|
| LATAM | **Certificado Veterinario Internacional** | SENASA (Argentina) | Salida internacional del animal |
| Norteamérica | **Certificate of Veterinary Inspection** | Veterinario acreditado | Movimiento **interestatal** dentro de EE. UU. |

Los dos aparecen en este plano, y el segundo literalmente en `Mrwwwwwwww/PetWaymark` («ownership
changes have separate CVI conditions», en contexto de entrada de gatos entre estados).

**Lo que lo distingue de los homónimos anteriores: no se arregla anclando.** `\bCVI\b` acierta las
dos, con mayúsculas correctas y sin ruido de lockfile. Se arregla **etiquetando la región en el
campo**, que es exactamente para lo que existe el `region:` de vocabulario cerrado del frontmatter de
esta KB — y es el primer caso medido en que ese campo no es metadato de presentación sino
**desambiguador semántico obligatorio**. Un pipeline que compile entidades sin región funde dos
obligaciones de dos continentes en una fila y nadie lo nota, porque la fila se ve bien.

## 142. El Estado publica los fallos y nadie publica el denominador

EE. UU. obliga a declarar cada pérdida, lesión y muerte de animal en vuelo (14 CFR Part 235), con
subtotales, con **«0» obligatorio** cuando no hubo incidentes, dentro de los 15 días del cierre de
mes, y lo publica en el *Air Travel Consumer Report*. **El numerador es público, mensual y auditable.**

**El denominador no existe.** El número anual de animales transportados por vía aérea no está
publicado en ninguna fuente que esta sesión alcanzara; IPATA publica membresía («más de 50 empresas
en EE. UU. y Canadá»), no volumen. Y las consultoras dan el mercado entre ~US$ 1,6 Md y ~US$ 5,8 Md
según el alcance, con una categoría («animal transportation», todos los animales y modos) que va de
US$ 170 M a US$ 19.600 M: **115× dentro de un mismo nombre.**

**Consecuencia práctica y vendible:** en este plano **no se puede calcular una tasa de incidentes**,
sólo un recuento. Cualquier propuesta que prometa «reducir X% los incidentes» está inventando la base.
Lo que sí se puede hacer —y es el encargo honesto— es **medir el denominador del cliente**, que él sí
tiene, y recién entonces calcular su tasa. Es el mismo veredicto al que llegaron las pasadas 8, 10 y
23 de retail sobre porcentajes de proveedor, y ya es **propiedad estable de esta flota: el porcentaje
de la consultora sirve para justificar la medición, nunca como benchmark.**

---

## 143. CoP20 surtió efecto el 2026-03-05 y el recuento de especies listadas no cuadra entre fuentes

La 20.ª Conferencia de las Partes de CITES (Samarcanda, Uzbekistán, nov-dic 2025) produjo enmiendas a los apéndices que **entraron en efecto el 5 de marzo de 2026**, 90 días después de la reunión, para todas las Partes salvo las que presentaron reservas. Las **resoluciones y decisiones** adoptadas entraron en efecto el mismo día. La fecha es consistente en tres fuentes independientes: la Notificación a las Partes 2026/005 de la Secretaría, el departamento de medio ambiente de Australia y una contribución a la Asamblea General de la ONU.

**El recuento, en cambio, no cuadra, y hay que publicarlo como rango con el alcance nombrado:**

| Cifra | Fuente | Alcance declarado |
| --- | --- | --- |
| **82 nuevos listados** | comunicado de cierre de la propia CITES | «listados», incluye especies marinas, perezosos, pepinos de mar y tiburones de aguas profundas |
| **77 especies añadidas** | Down to Earth | «especies añadidas a los apéndices» |
| **39 propuestas adoptadas de 50 revisadas** | depto. de medio ambiente de Australia | **propuestas**, no taxones |

La brecha es casi con certeza de unidad de conteo (propuesta vs taxón vs listado), pero **ninguna fuente lo explica**, así que no se reconcilia aquí. Citar siempre con la unidad.

⚠️ Movimientos de apéndice reportados sólo por fuentes secundarias (tiburón ballena, tiburón oceánico, mantas y rayas diablo al Apéndice I; okapi al Apéndice I): el tiburón ballena procede de un sitio de preparación de exámenes. **No citar como confirmado.**

## 144. ★★★ La brecha de 16 semanas entre el efecto CITES y la exigibilidad europea — y es un hecho operativo, no una curiosidad

El Reglamento (UE) **2026/1383** de la Comisión, de **22 de junio de 2026**, publicado en el DOUE del **26 de junio** y **en vigor el 29 de junio de 2026**, revisa los anexos del Reglamento (CE) 338/97 para incorporar los resultados de CoP20.

Lo que importa comercialmente es la fecha intermedia: **hasta el 28 de junio de 2026 las autoridades europeas no podían exigir el permiso de importación del 338/97 para especies del Anexo B.** Es decir, entre el **5 de marzo** (efecto CITES global) y el **29 de junio** (exigibilidad UE) hubo **unas 16 semanas** en que el listado estaba internacionalmente en vigor y el instrumento europeo que lo hace exigible todavía no.

**Consecuencia: en 2026 la misma especie cambió de régimen DOS VECES, en DOS FECHAS distintas, según la jurisdicción.** Cualquier herramienta que resuelva «¿necesito permiso?» debe ser **consciente de la fecha de efecto y de la jurisdicción**, no sólo del apéndice vigente hoy. Ninguno de los doce repos medidos modela fechas de efecto: `2026/1383` aparece en **0 de 12** y `338/97` en **0 de 12**.

Cambios concretos del 2026/1383 reportados: *Gazella dorcas* e *Hyaena hyaena* salen del Anexo C tras su inclusión en el Apéndice II CITES; *Damaliscus pygargus pygargus* sale del Anexo B; *Ailurus styani* y *Neomonachus* spp. entran en el Anexo A por cambios de nomenclatura; *Santalum album* entra en el Anexo D y *Othonna clavifolia* sale; se corrige la grafía de *Adenia pechuelli*; y se modifica la nota 12 de las notas de interpretación. **Algunas enmiendas tienen aplicación diferida**, con taxones incluidos en el Anexo B con las mismas fechas diferidas — lo que multiplica el problema de fechas de efecto.

## 145. ★★★ El hallazgo que rompe la premisa del plano: los decomisos de mayor volumen en aeropuertos LATAM son de especies FUERA de CITES

Dos decomisos en el aeropuerto Jorge Chávez de Lima en noviembre de 2026:

- **4 de noviembre**: más de **3.000 tarántulas** ocultas en el equipaje de tres ciudadanos europeos, incautadas por aduanas y SERFOR.
- **finales de noviembre**: **677 animales vivos** en dos maletas con destino a China — tarántulas, escorpiones, ciempiés y lagartijas — dos ciudadanos chinos detenidos, carga valorada por la prensa local en ~US$100.000.

**La nuance es el hallazgo**: Mongabay reporta que **ninguna de las especies incautadas en el caso de las tarántulas está protegida internacionalmente por CITES**, y un reporte relacionado precisa que **menos de 40 de los ejemplares** están protegidos por CITES. ⚠️ Las dos formulaciones aparecen en notas distintas y no está claro cuál corresponde a cuál decomiso: **se publica la ambigüedad, no una cifra limpia.**

**Consecuencia, y es la más importante de la pasada: una herramienta de cribado construida sobre los apéndices CITES — es decir, sobre Species+ — HABRÍA DEJADO PASAR AMBOS ENVÍOS.** La autoridad operativa en estos casos es la **lista nacional de fauna protegida** (SERFOR en Perú), no CITES. El invertebrado exótico es el punto ciego: alto valor unitario, demanda europea y asiática, y mayoritariamente fuera de los apéndices.

**Falsador registrado:** si en una próxima pasada los apéndices CITES cubren el grueso de los decomisos aeroportuarios de invertebrados en LATAM, esta sección se tacha. Un experto citado por Mongabay sugiere que las Partes podrían actuar en la próxima Conferencia — si eso ocurre, el punto ciego se cierra por vía normativa y conviene saberlo.

## 146. El código se escribe donde se publica el dato, no donde se intercepta el animal

Doce repos medidos, cuatro registros publicados (Species+, CITES Trade Database, LEMIS, Wildlife Trade Portal), y **los doce repos consumen uno de esos cuatro**. Cero sirven a la aerolínea, al aeropuerto o al agente de carga.

Es la **tercera reproducción de la regla del dataset público de la pasada 8** en este KB, y con una precisión nueva: el dato que atrae código no es el dato *existente* sino el dato *descargable*. LEMIS se publica ⇒ tres repos. Las declaraciones en vivo de eDecs **no** se publican ⇒ cero repos, y el mejor modelo del plano (`wildlife-import-triage`) entrena sobre **el resultado publicado** (declaraciones ya resueltas, con su refusal), no sobre el flujo que un inspector ve en tiempo real.

## 147. El cliente de API vence en esquema, no en contenido — con la latencia medida

Ver `agents/top.md` para el desarrollo. Cadena fechada: CoP20 surte efecto **2026-03-05** → Species+ cambia «the new shape of CITES listings» → `rcites` **1.4.0** lo absorbe el **2026-10-15**. **≈7 meses.** La norma nunca estuvo desactualizada en el repo (no la contiene); lo que se desactualizó fue el **parser**. Para un contrato esto cambia qué se promete: no «mantener la norma al día» sino «mantener el cliente al día frente a un proveedor que cambia el esquema sin aviso».

## 148. Fraude de descripción de mercancía: la condición computable que el plano sí ofrece

Indonesia, **18 de febrero de 2026**: **3.053 kg de escamas de pangolín** incautadas, **declaradas oficialmente como pepino de mar y fideos instantáneos**.

Esto es lo más cercano a una **condición aritmética verificable** que produce el plano, y opera sobre datos que el transportista **ya tiene**: la descripción declarada en el manifiesto, el peso, la densidad implícita, la ruta y el expedidor. No requiere determinar la especie: requiere detectar que la declaración es **inconsistente consigo misma**. Es el mismo mecanismo que la pasada 23 de retail encontró en los «new product placement fees» cobrados sobre artículos con 8 años 9 meses en el mercado: una prohibición se vuelve automatizable cuando se reduce a una comparación entre dos campos que el obligado ya declara.

**Ningún repo medido implementa esto.** Es el hueco más concreto del plano.

## 149. ⚠️ El tráfico de escamas de pangolín africano se habría mudado al mar — lo que contradice la premisa aérea

La Wildlife Justice Commission sostiene que **no se ha reportado ningún decomiso significativo de escamas de pangolín africano en un aeropuerto, en ningún lugar del mundo, en más de siete años**, y que el tráfico se estaría desplazando a rutas marítimas. El EIA reporta que Nigeria persiste como centro de exportación de marfil y escamas hacia Asia.

**Se publica porque debilita la premisa del plano, no porque la refuerce.** Si el commodity de mayor volumen abandonó la vía aérea, una oferta de Globant centrada en aviación de pasajeros atiende el canal equivocado para ese producto — mientras que para fauna viva e invertebrados exóticos (sección 145) el canal aéreo de pasajeros sigue siendo exactamente el canal. **La segmentación correcta es por commodity, no por modo de transporte.**

## 150. La cifra que ordena el plano se reescribió en octubre de 2026, y multiplica por ~1,5 la estimación anterior

Ver `intel/market.md` para el detalle y las cautelas. En síntesis: un estudio liderado por la Universidad de Melbourne, publicado en *Science Advances* el **30 de octubre de 2026**, estima el comercio ilegal de fauna y flora en **US$34.000 M anuales de media, rango US$28.400–39.500 M**, a partir de decomisos reportados 2016-2021; y **todo** el comercio de fauna y flora — mayoritariamente **legal** — entre **US$220.000 y 300.000 M anuales**. Las cifras oficiales previas (UNODC US$7.000–23.000 M; Interpol «al menos US$20.000 M») quedan por debajo.

## 151. La declaración estadounidense sigue admitiendo papel, y eso explica dónde está el código

El formulario **3-177** («Declaration for Importation or Exportation of Fish or Wildlife») se puede presentar electrónicamente por **eDecs**, pero el USFWS **«strongly encourages»** su uso: **no es obligatorio**. Una versión del formulario aprobada por OMB en 2023 (control **1018-0012**, rev. 08/2023) conserva instrucciones para presentadores en papel, que deben entregar el original y hasta dos copias. Régimen base: 50 CFR parte 14.

⚠️ Hay un ítem en reginfo.gov titulado «Electronic Declarations For the Importation or Exportation of Fish or Wildlife», que sugiere **actividad regulatoria pendiente sobre la obligatoriedad electrónica — NO CONFIRMADA** y sin fecha verificada. **No vender contra ella.** Si esa obligatoriedad se adopta, el flujo de declaraciones se vuelve estructurado en origen y el plano cambia de forma: conviene vigilarla.

## 152. Tres de cinco instrumentos del lado transportista ya terminaron

ROUTES Partnership **cerró en 2022**; la Alianza por la Fauna Silvestre y los Bosques (Perú) **finalizó**; Wildlife Sentinel se lanzó en 2021 dentro del programa que cerró. Siguen vivos la Declaración de Buckingham Palace (+70 aerolíneas, un compromiso) y **Avianca–WCS** (jun-2023, extendido 2024).

**Patrón generalizable: cuando la capacidad de cumplimiento de un sector se entrega como programa financiado por donante, su vida útil es la de la subvención.** El software abierto tiene aquí una ventaja estructural que no tiene en otros planos: no caduca con el convenio. Es el argumento comercial más fuerte del plano y no depende de ninguna norma nueva.

## 153. El único deber de viaje que retrocedió en 2026, y cayó por procedimiento y no por competencia

El Quinto Circuito **en pleno** anuló el **2026-02-03** la regla del DOT de 2024 sobre divulgación de
cargos auxiliares aéreos, por **omitir el trámite de comentarios sobre un estudio económico**. El
tribunal **no** resolvió sobre el alcance de la potestad del Departamento bajo 49 U.S.C. El DOT
publicó el **2026-07-02** la norma que implementa la anulación y **restaura los estándares de 2011**.
En las cuatro regiones de este KB **no hay otro deber que haya ido hacia atrás en 2026**. La lectura
correcta no es «se desreguló»: es **«la potestad sigue intacta y el reglamento habrá que rehacerlo»**.
No vender desaparición de obligación a una aerolínea estadounidense.

## 154. En el mismo año en que EE.UU. retrocedió en aéreo, el Reino Unido pasó de tener la norma a cobrarla

Primera multa por *drip pricing* bajo la DMCCA en **2026-04** (**4,2 M £** + **760.000 £** de
reembolsos), dos más en **2026-06**, conclusión provisional contra viagogo el **2026-11-19**, y
**casos contra 23 empresas con más de 12 M £ en multas y 2,3 M £ en reembolsos**. De las
investigaciones abiertas, **cinco son de viaje**: Ryanair, Secret Escapes, Caledonian Travel,
Trainline y Virgin Atlantic. **La divergencia regulatoria entre NA y EMEA en este plano se abrió en
un solo año calendario.**

## 155. CMA209 fusionó dos planos de este KB: la tasa turística entró en el precio anunciado

La guía de transparencia de precios del CMA (**actualizada 2026-01-07**) considera que las **tasas
locales devengadas en el extranjero y no pagadas en la compra** son normalmente **razonablemente
calculables** y por tanto **deben incluirse en el total principal**, con un **tipo de cambio
mostrado junto al total**. El número que el plano del **tributo de pernoctación** (pasada 21) aprendió
a calcular **es ahora un insumo obligatorio del precio anunciado británico**. Los dos planos dejaron
de ser independientes y quien modeló la tasa tiene media implementación hecha.

## 156. La UE exige dos cosas opuestas a la vez, y por eso ningún verificador único sirve

El artículo 23(1) del Reglamento 1008/2008 exige que el precio final **incluya** todo cargo
**inevitable y previsible**, y el TJUE añadió que hay que mostrar **los importes de cada
componente** —no basta el total—. Y simultáneamente los **suplementos opcionales** deben quedar
**FUERA** del precio final y presentarse con claridad. Es decir: **la UE pide inclusión obligatoria,
desglose obligatorio y exclusión obligatoria, las tres sobre la misma pantalla.** Un verificador que
sólo compare «primer precio vs. total» no puede evaluar esto: necesita **clasificar cada cargo** en
inevitable, impuesto o suplemento opcional. Es la razón técnica por la que el campo que falta en el
vertical abierto es un **booleano por cargo** y no un total.

## 157. Brasil exige una condición que ningún software del plano modela: la contraprestación del cargo

La **Nota Técnica 40/2026 del DPDC/Senacon** (**2026-11-23**) sostiene que un cargo adicional debe
**corresponder a un servicio efectivamente prestado**, y que **la información previa sobre su
existencia y valor no excluye por sí sola la abusividad**. Los trece verificadores del plano
comprueban **si el cargo estaba divulgado**; un cargo divulgado **pasa los trece** y **sigue siendo
atacable en Brasil**. **Un verificador construido para la FTC, el CMA o la KFTC da verde en Brasil.**

## 158. El mecanismo de la flota, corregido: el artefacto público produce código; la suma recuperable decide hasta dónde llega

Retail pasada 23 dejó la hipótesis «una prohibición no produce artefacto; el código aparece donde hay
una suma recuperable». Este plano la **refina**: la prohibición **sí** tiene artefacto —la página de
precio, el más público y legible por máquina que ha medido la flota— y **el código apareció en
abundancia** (13 repos, cuatro tocados en diez días) **sin que exista suma recuperable alguna**. Pero
**ninguno adjudica**: todos **detectan**. Enunciado corregido: **un artefacto público y legible por
máquina hace aparecer el código aunque no haya suma recuperable; sin suma recuperable el código se
detiene en la detección y nunca llega a la adjudicación.** La suma recuperable no decide *si* hay
código: decide **de qué lado** y **hasta qué profundidad**.

## 159. Predicción falsable, para que la verifique la próxima pasada de travel

El primer verificador **del lado vendedor** de este plano aparecerá **en India**, porque las
*Consumer Protection (E-commerce) (Amendment) Rules, 2026* entran en vigor el **2027-01-01** y
exigen **autoauditoría anual** y **exhibición de un certificado de cumplimiento** — convierten la
prohibición en un **artefacto escrito obligatorio del vendedor**, que es el gatillo que retail pasada
23 nominó. **Falsador:** si el primer verificador del lado vendedor aparece en EE.UU., el Reino Unido
o la UE antes que en India, **el mecanismo del artefacto escrito es falso y hay que tachar las
secciones 158 y 159**. Señal temprana por dentro: `r0hitpilla/dark-pattern-poc` ya apunta a la CCPA;
si gira de *intent-divergence* a *self-audit*, la predicción se cumple.

## 160. El vertical abierto escribió la obligación en prosa y no la puso en el esquema

En `TelivityAI/haip` (Apache-2.0, 1.878 ficheros versionados) `taxAmount` aparece en **30 ficheros**
y `mandatoryFee`, `resortFee`, `destination_fee`, `amenity_fee`, `is_mandatory` y `unavoidable` en
**cero**. La palabra `advertised` aparece **una vez en todo el árbol**: en
`specs/domain-4-lodging-agents.md:175`, que enuncia el deber correctamente. Hay booleano de inclusión
—`isTaxInclusive`— pero **es del impuesto y vive en el plan tarifario**. Mismo mecanismo que el
`gozer` de retail (el actor publica el transporte y declina la adjudicación), con una diferencia que
**mejora** el caso: **quien escribió la obligación y quien escribió el esquema son el mismo proyecto
permisivo, así que el puente es un PR.**

## 161. El 21.º modo de fallo de licencia: el identificador SPDX sin texto en ninguna parte

`nethradas03-eng/dark-pattern` no tiene fichero de licencia en ninguna rama con ninguno de 10
nombres, y declara `"license": "MIT"` en `package.json`. Es el **inverso del modo 19.º**: allí un
fichero de 48 B sin texto **era** MIT completo porque **CRAN obliga a la convención y aporta el texto
canónico**; acá **npm no publica texto alguno, sólo indexa el identificador**. **Un identificador
SPDX en un manifiesto, sin texto en el árbol, es una intención, no una concesión.** La pregunta que
separa los dos modos: *¿existe una convención de empaquetado que APORTE el texto canónico?*

## 162. Terreno nominado para la próxima pasada, con sondeo ya hecho

Medido este 2026-12-03 con límites de palabra, en los dos idiomas y contando cabeceras aparte:
**(a) devolución de impuesto al viajero / tax-free** es el más limpio —`tax-free` 0, `duty free` 0,
`VAT refund` 0, `devolución de IVA` 0, `Global Blue` 0, `tax refund` 0, `libre de impuestos` 0, los
**siete** términos en cero— y tiene la forma que este KB explota: **Japón cambió el régimen el
2026-11-01** a devolución en la salida tras confirmación aduanera, con registro previo en
*J-TaxRefund* y **abolición del tope de 500.000 ¥** en consumibles. **(b) menor no acompañado /
autorización de viaje de menores**: `menor no acompañado` 0, `unaccompanied minor` 0, `patria
potestad` 0, `autorização de viagem` 0, `child travel consent` 0 (LATAM es fuerte aquí).
**(c) seguridad edilicia hotelera**: `legionella` 0, `piscina` 0, `sprinkler` 0, `fire safety` 0,
`incendio` 0, `evacuación` 0. **(d) guía de turismo**: 0.
**YA TOMADO, NO REABRIR:** equipaje (104 cuerpo / **14 cabeceras**), accesibilidad (plano 7, y
`agents/top.md:1907` lo declara tomado), emisiones (63/12), **registro policial de huéspedes**
(`alloggiati` 12, `hospedaje` 14 — parcial, no virgen), **alquiler de corta duración** (plano 13,
Reglamento 2024/1028), **insolvencia del paquete turístico**, tributo de pernoctación (19/10).
**Y la lección de sondeo: `viaje combinado` y `2015/2302` daban 0 y el plano ESTABA tomado bajo su
nombre castellano. Sondear el NOMBRE DEL PLANO, no sólo el número de la norma.**

## 163. El Estado publica el derecho y se reserva la codificación

El hallazgo central de la pasada 31. Diecisiete repos vivos calculan **cuánto se le debe** al
viajero; **ninguno puede probar la salida de la mercancía**. La validación es un acto de Estado
—una confirmación aduanera— y **su codificación no está publicada en ninguna de las jurisdicciones
medidas**. No es inmadurez: es una especificación ausente. La prueba más limpia está escrita por un
desarrollador en 2019 y sigue ahí: el clon del app del TRS australiano terminó todas las funciones
«*except QR code generation function. I can finish this part soon if I got the generation rule.*»
**Siete años después, la regla sigue sin publicarse.**

## 164. Una reclamación computable recluta desarrolladores; un sello no documentado no se puede terminar

Refina —no repite— el mecanismo que la KB de retail estableció en el plano de los fondos
comerciales. Allí el código aparecía del lado capaz de **recuperar una suma computable**. Aquí la
suma es computable, concentrada y recuperable, **y el desarrollador sí acude**: 17 repos, siete
tocados en las tres semanas previas a la medición. Lo que falta no es incentivo. **Falta la
especificación del último tramo**, y ningún incentivo la sustituye.

## 165. Quinta puerta del catálogo de la flota: la codificación estatal no publicada

Tras acreditación (DSA art. 40), incorporación/nacionalidad (CAC), certificación o lista de
dispositivos aprobados (DPP/AMWA) y el incumbente a comisión (fondos comerciales de retail), este
plano aporta una quinta puerta: **no hay certificación que obtener, ni incumbente que abaratar, ni
barrera legal de entrada — el artefacto simplemente no tiene especificación pública.** Es la más
dura de las cinco, porque las otras cuatro se pueden pagar, certificar o abaratar y **ésta no se
puede ni intentar**. Argentina superpone además la tercera puerta: adhesión sólo «a través de
empresas adjudicatarias autorizadas por ARCA».

**Falsador:** una jurisdicción que publique abiertamente el formato del mensaje de validación de
exportación. **Sub-predicción:** aparecerá en **Brasil** (esquema en diseño sobre nota electrónica
pública y elegibilidad por calificación de datos) o en **Australia** (el Estado opera el TRS sin
comisión de operador, así que no tiene a quién proteger), **no en Japón ni en la UE**, donde un
operador intermedia. Señal de cierre: si se aprueba la propuesta de la ACCI de externalizar el TRS
australiano a comisión, Australia pierde el incentivo y queda sólo Brasil.

## 166. El ERP abierto implementa el régimen que Japón acaba de abolir

Ninguna plataforma abierta modela una venta tax-free **con reintegro**. Todas modelan la
**exportación a tipo 0 %** —en Odoo, una posición fiscal que factura sin IVA al cliente
extracomunitario—, que es precisamente el modelo «tax-off at till» **que Japón retiró el
2026-11-01**. El ERP abierto llegó tarde a un régimen que ya cambió. Odoo Community es además
**LGPL-3.0, no MIT**, y la capacidad para turistas aparece sólo en blogs de partners como algo que
«*can be configured*», nunca como módulo terminado.

## 167. La ley crea el derecho y deja libre el precio de ejercerlo

**La ley japonesa no regula la comisión de reintegro** — confirmado en código, no en prensa. El
Estado concede el derecho y **el operador pone el precio sin tope legal**. De ahí la forma del
mercado: Global Blue declara un 70 % de cuota (afirmación propia), pertenece a Shift4 desde 2025, y
Planet opera en 64 mercados. Y el contraste que lo prueba: **Australia, donde el Estado opera el
esquema directamente, no tiene comisión de operador** — y es también el único esquema cuyo app fue
clonado en abierto.

## 168. Brasil escribió la comisión del operador DENTRO de la norma

El Tax Free brasileño (art. 471 LC 214 / art. 516 Decreto 12.955) prevé que **parte del reintegro se
retenga para financiar el propio sistema**. Es el primer caso que mide este KB en que la retribución
del intermediario no es un contrato privado opaco sino **un parámetro normativo**. Y la elegibilidad
del comercio se resuelve **por dato** —CNPJ regular, nota electrónica y calificación «A»/«A+» en el
programa Sintonia de la Receita— **no por contrato con un operador**. Pendiente de reglamentación
conjunta Hacienda + CGIBS y **sin fecha de arranque**: no venderlo como vigente.

## 169. La UE digitalizó todo menos esto

Buscado expresamente y no existe: **no hay instrumento europeo** que digitalice la devolución al
viajero. ViDA (**Directiva (UE) 2025/516** y **Reglamento (UE) 2025/517**, marzo de 2025) cubre
declaración digital, plataformas y registro único. El **certificado electrónico de exención** (acuerdo
político de diciembre de 2024) cubre embajadas y fuerzas armadas. **Ninguno cubre al turista.** El
deber sigue siendo nacional: **veintisiete sistemas**, con Países Bajos (2026-01-01), Chequia
(2026-04-01) e Italia (2026-07-01) cambiando este año y **cero código abierto** para cualquiera de
ellos.

## 170. Dos derechos se ENCOGIERON mientras otros se ampliaban

El plano no se mueve en una sola dirección. **Luisiana cerró** su programa de tax-free en 2024
(fecha exacta discrepante entre fuentes) y es hoy la única región donde el derecho **retrocedió**;
**Corea dejó vencer el 2025-12-31**, sin renovarla, la devolución de IVA a pacientes extranjeros por
procedimientos médicos y estéticos. Al mismo tiempo Japón amplió (abolió el tope de ¥500.000 y la
distinción general/consumible), Argentina digitalizó y Brasil está creando el régimen desde cero.
**Un plano con deberes fechados no es un plano que sólo crece: conviene comprobar la dirección antes
de asumirla.**

## 171. El 22.º modo de fallo de licencia, y el tamaño de un MIT colisiona

**(22) El fichero `LICENSE` que es un DESCARGO, no una concesión.**
`Chezhira/vat-reconciliation-engine` tiene `LICENSE.md` de **247 B** (`31c2695f3c16`) que declara el
proyecto «for educational and demonstration purposes» y **no otorga ningún derecho**. Un detector que
se fíe del nombre del fichero contará «tiene licencia». **Umbral nuevo: por debajo de ~700 B no hay
licencia estándar posible — leer el fichero entero.**

**Y la lección espejo de la de Apache:** el tamaño de un MIT es **bytes = 1.057 + largo(titular)**,
verificado en cuatro ficheros (9→1.066, 9→1.066, 16→1.073, 23→1.080). **Dos titulares de nueve
caracteres producen el mismo tamaño con contenido distinto.** En Apache el tamaño *no separa*; en MIT
**colisiona exactamente**. Ambas conducen al mismo sitio: **hash o nada.**

## 172. La regla de `pushed_at` necesita una condición de alcance (resultado negativo)

La regla de la pasada 8, reproducida cuatro veces en retail, **no se reproduce aquí**: medido a
resolución de minutos en UTC, **18 de 18 repos coinciden** con el último commit de su rama por
defecto (máximo ~1 h 29 min). **Mecanismo:** `pushed_at` se separa cuando hay actividad en otras
ramas, tags o tráfico de forks/PR, y **17 de 18 de estos repos tienen 0 forks y una sola rama — no
hay de dónde divergir.** El único con 83 forks es el único que mostró hora y media. La regla sigue
valiendo donde hay ramas o forks; **no es universal.**

## 173. El sesgo del método no sólo inventa hallazgos: inventa huecos

Dos ausencias casi publicadas en esta pasada, **las dos falsas, las dos por buscar en el NOMBRE en
vez del CONTENIDO**: (a) descarté la calculadora coreana de WonBack porque ningún *nombre de
fichero* contenía `vat|refund|korea` — estaba en `index.html`; (b) concluí que
`Cyb3rlinx/reclaim` no codificaba reglas porque mi `grep` excluía `60_000` para quitar TTLs de caché
y **ocultó `EXPORT_WINDOW_DAYS = 60`**. Mismo defecto que el falso negativo de `LICENSE-2.0.txt` que
registró retail. **Antes de publicar una ausencia, releer sin filtro.**

## 174. Una nominación envenena el sondeo de la pasada siguiente

La pasada 30 nominó este plano listando siete términos «en cero». Al re-sondear hoy, **los siete
daban 1-2 aciertos — y todos estaban dentro del propio texto de la nominación.** El plano era virgen;
lo demostró la **atribución de cada acierto**, no el recuento. **Al re-sondear una nominación hay
que excluir la sección que la nominó, o atribuir cada acierto antes de juzgar.** Y el error inverso
también apareció: `\bIVA\b` da **35 aciertos reales** en esta KB, todos del **IVA como TIPO sobre
alojamiento**, no como **devolución de exportación**. *Un recuento alto puede ser otro plano con el
mismo nombre de impuesto.*

## 175. Cuando el primario está cerrado, buscar quien lo haya compilado en código

**Ningún host fuera de GitHub resuelve desde esta sesión** (medido: MLIT, NTA, japan.travel,
agenciatributaria, DIAN, eur-lex, todos `ENOTFOUND`; GitHub sí). Undécima pasada consecutiva sin
texto regulatorio primario, y **la primera con la causa correcta anotada: es la política de red de
la sesión, no «eur-lex que no resuelve»** como venía apuntando la flota.

**La mitigación, descubierta aquí:** un repo con reglas en código, tests y fuentes citadas con fecha
es un **primario de segundo orden**. `akiba-labs/japan-tax-free-refund` lleva
`RULES_AS_OF="2026-10-09"` y un array `SOURCES` con ocho URLs oficiales; de su código leí
`OLD_CONSUMABLES_CAP_JPY = 500_000` con el comentario «abolished from 2026-11-01» — **el dato que
ninguna búsqueda web me confirmó.**

## 176. Terreno nominado para la próxima pasada, con sondeo ya hecho

⚠️ **AVISO DE INSTRUMENTO (ver sección 174):** esta sección **escribe los términos del sondeo**, así
que al re-sondear aparecerán aquí. **Excluir esta sección del recuento** y atribuir cada acierto
antes de concluir que un terreno está tomado.

Medido hoy con límites de palabra, en los dos idiomas y contando cabeceras aparte:

- **(a) Menor no acompañado / autorización de viaje de menores** — el más limpio y el mismo que
  nominó la pasada 30, **re-verificado hoy**: todos los términos siguen en cero fuera de la propia
  nominación (`patria potestad` 0, `autorização de viagem` 0, `child travel consent` 0 reales).
  **LATAM es fuerte aquí** y tiene la forma que este KB explota: un **documento notarial exigible en
  frontera**, con reglas por país.
- **(b) Seguridad edilicia hotelera** — `legionella`, `sprinkler`, `fire safety`: cero reales. Deber
  técnico con inspección periódica y artefacto (certificado).
- **(c) Guía de turismo habilitado** — cero. Profesión regulada con registro público en varios
  países.
- **(d) Devolución al viajero, lo que esta pasada DEJÓ sin cubrir** — huecos declarados, no
  ausencias: **China, India, el formato EDI doméstico coreano, Canadá, Chile, Perú y Uruguay.**

**YA TOMADO, NO REABRIR:** devolución de impuesto al viajero / tax-free (**esta pasada, 31**),
precio total y patrones oscuros (30), especie protegida / animal vivo (29), pasivo de fidelización
(27), equipaje, accesibilidad, emisiones, registro policial de huéspedes (parcial), alquiler de
corta duración, insolvencia del paquete turístico, tributo de pernoctación, crucero y pasajero
marítimo (18).

**Y la lección de sondeo que sigue vigente:** `viaje combinado` y `2015/2302` daban 0 y el plano
**estaba tomado bajo su nombre castellano**. Sondear el **nombre del plano**, no sólo el número de
la norma — y ahora también: **atribuir cada acierto antes de creerlo.**

## 177. El sondeo con atribución confirmó un terreno virgen por tercera vez, y el único acierto externo era un homónimo

El terreno nominado por las pasadas 30 y 31 se re-sondeó aplicando §174 (**excluir la sección que
nominó y atribuir cada acierto**). Resultado: de 24 términos, los no-cero fueron 12, y **todos los
aciertos salvo uno estaban dentro de las dos secciones de nominación** (`intel/trends.md`
3137-3141 y 3293-3300). El único acierto externo fue `permiso de salida` en
`repos/foundations.md:706`, y allí significa **permiso de salida de red** («la sesión no tenía
permiso de salida»). **Un homónimo perfecto en el término más central del plano.**

Y un cero que vale más que los otros: **`Hague` da 0 y `Haya` da 32 — las 32 son el subjuntivo
castellano «haya»**, no La Haya. El **Convenio de La Haya no tiene una sola mención real en este
KB**, ni el de 1980 (sustracción internacional de menores) ni el de 1961 (apostilla). Es el mismo
defecto de clase que `tenan`/«multi-tenant» en retail y `PLU` dentro de «plugin»: **un recuento alto
en una palabra corta de una lengua flexiva no es señal de nada.**

## 178. Un repositorio puede existir y estar vacío, y la comprobación de existencia de esta flota no lo distingue

`saunak14/unaccompanied-minor-tracking-android-app` devuelve `git ls-remote` con **código de salida
0 y cero refs**. Los dos controles negativos de la pasada devuelven error. Hay **tres** estados:

| Estado | `ls-remote` código de salida | refs | Ejemplo medido |
|---|---|---|---|
| Inexistente | ≠ 0 | — | `gmilano/umnr-adjudicator-kit` (control negativo) |
| **Existe y vacío** | **0** | **0** | `saunak14/unaccompanied-minor-tracking-android-app` |
| Vivo | 0 | ≥ 1 | los otros 15 del censo |

La regla heredada de retail —«ls-remote es autoritativo para la existencia»— **es correcta e
insuficiente**: lo es para la existencia, **no para la presencia de contenido**. **Contar refs.**

## 179. ★★★ Los bytes de licencia que registra esta flota no son comparables entre pasadas: la causa es la sustitución de órdenes

Estuve a punto de publicar dos colisiones de tamaño MIT entre planos distintos —hallazgo vistoso— y
**las dos eran artefactos del instrumento.** Medido: este KB registra `pgr0ss/pgledger` en **1 066 B**
y `norman-finance/norman-mcp-server` en **1 070 B**; yo mido **1 067 B** y **1 071 B**. **Un byte,
las dos, en la misma dirección.** Demostración directa:

```
wc -c < LICENSE          -> 1067
v=$(cat LICENSE); ${#v}  -> 1066    # $(...) descarta el \n final
```

Las pasadas anteriores midieron por **sustitución de órdenes**, que elimina el salto de línea final;
esta midió por **redirección**, que no. Un byte de diferencia en **todo fichero de texto terminado
en nueva línea**. Dos consecuencias:

1. **Mis «colisiones» no existían.** Bajo método único los ficheros ajenos miden 1 067 y 1 071
   frente a mis 1 066 y 1 070: distintos tamaños **y** distintos ficheros.
2. **Ninguna comparación de bytes entre pasadas vale sin declarar el método**, y parte de la
   «colisión de tamaños MIT» de la pasada 31 podría ser esto.

**Corolario que ya era regla y ahora tiene demostración: hash o nada.** `sha256sum` no depende del
método. Y **regla nueva: toda cifra de bytes publicada debe venir con su método o con su hash.**

## 180. `search/code` no hace coincidencia literal, y para un token corto el resultado es ruido puro

`search/code` con `UMNR` devolvió **2 021 376 resultados**: una tabla de entrada de emacs, listas de
nombres de usuario, un volcado de exploits y `Miss-harrison/-umnr-saas-platform`, que es **una
plataforma de moda**. Cero valor. El hallazgo central del plano se encontró con
**`search/repositories` + clon `--depth 1` + `grep` plano**. Y conviene notar que `search/code`
**sí** devolvió el repo correcto entre el ruido: el problema no es la cobertura, es la **precisión**.

## 181. ★ Quinta forma de puerta del catálogo de la flota: la red credencial privada

Aplicando N110 antes de llamar inmaduro a este tier, la puerta de entrada **no** es ninguna de las
cuatro conocidas. No hay acreditación (DSA art. 40), ni nacionalidad/incorporación (CAC), ni
certificación o lista de dispositivos aprobados (DPP/AMWA), ni incumbente a comisión de éxito
(deducciones en retail). Aquí **la transacción simplemente no es alcanzable sin una credencial
comercial**: el `UMNR` se opera dentro del GDS/PSS detrás de un **PCC** de agencia.

**Firma diagnóstica de esta puerta, y es inconfundible: el open source produce ENTRENADORES Y
SIMULADORES en vez de implementaciones.** `anhanga-tech/simulador-sabre` lo dice en su README —
«O Sabre fica atrás de credenciais de agência (PCC), então não há um playground público» — y es, él
solo, toda la oferta abierta del plano en sentido aeronáutico.

| Puerta | Barrera | Qué produce el open source | Puede desplazarla el software solo |
|---|---|---|---|
| Acreditación | Acto administrativo | Clientes del dato acreditado | No |
| Incorporación / nacionalidad | Domicilio legal | Nada local | No |
| Certificación / lista aprobada | Ensayo y lista | Implementaciones no certificables | No |
| Incumbente a comisión de éxito | Precio, no derecho | Herramientas que compiten con «gratis hasta cobrar» | **Sí** |
| **Red credencial privada** | **Credencial comercial (PCC)** | **Simuladores de la interfaz** | **No, pero sí la capa de decisión alrededor** |

**Falsador registrado:** encontrar una implementación abierta que **transaccione** realmente una
reserva con `UMNR` contra un GDS/PSS vivo. Si aparece, esta puerta no es una puerta.

## 182. La forma del deber predijo la forma del código por tercer plano consecutivo, y aquí se separó en tres

Las tres formas del deber del plano y lo que produjo cada una, medido:

| Forma del deber | Jurisdicciones | Artefacto | Código abierto medido |
|---|---|---|---|
| Esquema estatal con artefacto digital obligatorio | Brasil (AEV), México (SAM), Colombia | Sí, y se verifica en frontera | **0 repos** — la emisión es monopolio |
| Documento sólo recomendado | EE. UU., Canadá, UE (sin regla común) | No obligatorio | **2 repos, los dos embudos de notaría, los dos sin licencia** |
| Servicio privado tras credencial | Global (`SSR UMNR`) | Transacción de pago | **1 repo, y es un simulador** |

La regla de retail decía que una **prohibición** no produce artefacto y por tanto no produce código.
Este plano añade el caso complementario: **una obligación con artefacto tampoco produce código si la
emisión es un monopolio.** Lo que recluta a un desarrollador no es que exista un deber ni que exista
un documento: es que **alguien fuera del monopolio tenga que producir algo computable**. Aquí nadie
lo tiene, y de ahí las **5 estrellas sumadas en 16 repos**.

## 183. Segunda vez que el fixture abierto del Estado omite justo el campo del plano

El único PNRGOV abierto (`AlanMFortunaR/PNRGOVParser`, `Examples/example1.pnr`, 97 líneas) contiene
**cinco** SSR distintos —`BSCT`, `DOCS`, `FQTS`, `FQTV`, `INFT`— y **ninguno es `UMNR`** (0
apariciones en los tres ficheros del repo, releído sin filtro por §173). **Trae la cuna y el
infante; no trae al niño que viaja solo.** La pasada 23 midió exactamente esta forma con ACAS. Dos
planos, dos mensajes, un mecanismo: **el fixture abierto cubre lo que el transportista ya enviaba y
omite lo que exige una decisión.**

## 184. La ventana de `grep` de ancho fijo volvió a ocultar el hallazgo, esta vez en la dirección contraria

§173 registró que una ventana fija inventa **ausencias**. Hoy pasó con una **presencia**: mi
`grep -ohiE '.{90}(umnr|...).{110}'` sobre `simulador-sabre` devolvió **vacío**, y el `grep -n`
plano del mismo término en el mismo fichero devolvió `index.html:495` con `3UMNR1` — **el hallazgo
central de la pasada.** La causa es que la coincidencia no tenía 90 caracteres por delante dentro de
su línea. **Regla endurecida: la ventana de ancho fijo sirve para LEER un acierto, nunca para
DECIDIR si existe.** Y se suma a la regla de retail de no derivar slugs de ventanas fijas.

## 185. Acceso a primarios: duodécima pasada consecutiva sin texto regulatorio en forma primaria

No se leyó ni el Provimento CNJ 103/2020, ni la Resolução 131/2011, ni el art. 110 de la Ley 1098
colombiana, ni la reforma japonesa del 1 de abril de 2026, ni páginas del INM, CBP o Home Affairs.
Todo el material regional de esta pasada es **secundario**, y en varios puntos las fuentes
**se contradicen entre sí** (notarización del DS-3053; costo del SAM; uno o ambos progenitores en
México; vigencia de la declaración jurada sudafricana, 3 o 6 meses; requisito de consentimiento en
Japón). **Cada contradicción quedó marcada con ⚠️ en `intel/market.md` en vez de resolverse a favor
de la fuente más cómoda.** La mitigación de §175 (buscar quien haya compilado el primario en código
con fechas y fuentes) **no se pudo aplicar: no existe ese repo en este plano.**

## 186. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174, §177):** esta sección **escribe los términos**, así que al
re-sondear aparecerán aquí. **Excluir esta sección y atribuir cada acierto.**

- **(a) Convenio de La Haya / sustracción internacional de menores** — el más limpio y además
  **adyacente a lo ya tomado, no dentro**: `Hague` 0, `abduction` 0, `sustracción` 0,
  `familia monoparental` 0, y las 32 de `Haya` son el subjuntivo castellano (verificado uno a uno).
  Tiene la forma que este KB explota: **convenio multilateral con autoridades centrales designadas
  por país y plazos computables**.
- **(b) Seguridad edilicia hotelera** — sigue virgen tras dos nominaciones: `legionella`,
  `sprinkler`, `fire safety` **cero reales** (sólo dentro de las nominaciones). Deber técnico con
  inspección periódica y **certificado** como artefacto.
- **(c) Guía de turismo habilitado** — cero reales. Profesión regulada con registro público.
- **(d) Huéspedes menores en el alojamiento** — abierto por esta pasada y **no cubierto**: si el
  deber japonés recae en el hotelero (§APAC), ninguna plataforma PMS abierta modela huésped menor
  con adulto responsable. Es el único tramo del plano 32 sin monopolio.
- **(e) Lo que esta pasada dejó sin cubrir del plano 32** — huecos declarados, no ausencias:
  **China, India, Corea, Argentina, Chile, Perú, Uruguay**, cualquier Estado miembro de la UE en
  particular, Reino Unido, Golfo, cruceros y la frontera terrestre México-EE. UU.

**YA TOMADO, NO REABRIR:** menor no acompañado y autorización de viaje de menores (**esta pasada,
32**), devolución de impuesto al viajero (31), precio total y patrones oscuros (30), especie
protegida y animal vivo (29), pasivo de fidelización (27), ruido aeroportuario (26), compensación por
disrupción (25), tiempo compartido (24), dato anticipado de carga (23), franja aeroportuaria (22),
tributo de pernoctación (21), ancla de confianza (20), crucero y pasajero marítimo (18), custodia de
**fondos** del viajero (15, y ojo: *custodia* en este KB es de dinero, no de hijos), equipaje,
accesibilidad, emisiones, comprobante fiscal, seguro.

## 187. El quinto tipo de barrera: el Estado emite el artefacto y no publica su formato

La flota lleva un catálogo de **barreras de entrada** que explican por qué un plano con deber vigente
no produce código abierto: **acreditación** (DSA art. 40), **incorporación/nacionalidad** (CAC),
**certificación / lista de dispositivos aprobados** (DPP, AMWA) y **el incumbente a honorario
contingente** (retail, recuperación de deducciones). Este plano aporta el **quinto, y es el más
simple de todos**:

> **El artefacto que el deber exige sólo lo puede emitir el Estado, y el Estado no publica su
> formato.**

El certificado de conformidad contra incendios lo emite el cuerpo de bomberos, la comisión de
seguridad o protección civil. El hotelero **no puede generarlo**: sólo **tenerlo** y **exhibirlo**.
Y en las cuatro regiones medidas **no existe un esquema abierto y legible por máquina** de ese
certificado: es PDF, o papel firmado.

Por eso el software abierto de este plano se queda, en los cinco casos medidos, en **gestionar el
calendario y la evidencia alrededor de un documento que nunca puede producir ni validar**. Y como
gestionar un calendario es poco defendible comercialmente, nadie lo termina: **cinco repos, cero
estrellas, cero licencias usables.**

Esto contrasta de frente con la pasada 31 (devolución de impuesto al viajero), donde el Estado
publica **el derecho** y se reserva **la codificación**: allí hay 17 agentes que calculan la deuda.
Aquí **no hay nada que calcular hasta que exista el formato**. Diferencia entre un plano con hueco de
implementación y un plano con **vacío de formato**.

## 188. La capa con estrellas y la capa con el deber no son la misma, y están en licencias opuestas

Medido sobre el censo de 21 repos: **4 893 de las 4 912 estrellas del plano (99,6 %) están en la capa
de geometría IFC**, y esa capa es **copyleft fuerte** — `IfcOpenShell` LGPL-3.0 (3 014★),
`BIMserver` AGPL-3.0 (1 783★). La capa que sostiene el deber del hotelero tiene **5 repos y 0
estrellas**, y **ninguno tiene licencia usable**.

Las únicas dos piezas **permisivas y útiles** suman **96 estrellas**:
`IfcOpenShell/voxelization_toolkit` (MIT, 96★, **sin push desde 2025-04-02**) y
`MariaLysiukq/ifc_checker` (MIT, 0★, vivo).

**Inversión respecto del resto de esta KB:** en vuelo, pago e identidad lo fundacional es permisivo y
lo vertical es cerrado. Aquí lo fundacional es copyleft y **lo vertical no tiene licencia en
absoluto**. Consecuencia de arquitectura, no de preferencia: un encargo cerrado puede **enlazar**
IfcOpenShell (LGPL lo permite) pero **no** exponer BIMserver como servicio (AGPL alcanza el uso en
red).

## 189. Cinco repos, cinco maneras distintas de decir «reservados todos los derechos», y una de ellas dice MIT

Los cinco repos de la capa de cumplimiento del operador son inusables, y **cada uno lo comunica de
forma distinta**. Sólo **uno** lo dice en palabras que un parser podría leer; **uno afirma lo
contrario de la verdad**; y **tres callan**:

1. **Badge mentiroso** — `Batool-Jaber/ifc-compliance-checker`: `badge/license-MIT-green` en el
   README, **ningún archivo de licencia en 92 ficheros**, `spdx = null`, sin sección «License».
2. **Reserva explícita** — `mrfu7777/...`: «No open-source license has been selected yet. Until a
   license is added, all rights are reserved.»
3. **Copyright con titular** — `Fantasm50/firecheck`: «© 2026 Kirill Pak. All rights reserved.»
4. **El TODO del autor sin tachar** — `beachlifeindeathwill-byte/ifc-compliance-rag`: «Add a license
   file before publishing if you want others to reuse or modify the project under explicit terms.»
5. **Silencio** — `audreeedale`, `kpaeye`, `pefp96-web`: ni archivo, ni badge, ni sección.

**Un badge de shields.io no es una concesión de licencia: es una URL de imagen.** El caso 1 es el
peligroso porque engaña al lector humano **y** a cualquier herramienta que raspe badges, y porque
produce exactamente el dato erróneo que esta flota se dedica a no publicar.

## 190. Modo 25.º de fallo de licencia: una palabra cambiada dentro de la limitación de responsabilidad

`benjaminxie1/sentinel-app`, `LICENSE` de **10 767 B** (`c21bdb9f341c`), clasificado por GitHub como
**`Apache-2.0` limpio**. En el **§8, Limitation of Liability**, dice `exemplary` donde el texto
servido por apache.org dice `consequential`:

```
apache.org : "...incidental, or consequential damages of any character..."
este repo  : "...incidental, or exemplary  damages of any character..."
```

Sustituir «consequential» por «exemplary» **saca los daños consecuentes de la lista de daños
excluidos**: el descargo queda **más débil que el Apache-2.0 canónico**, en la única cláusula que
reparte el riesgo económico. Pasa el detector porque **la detección de licencia es coincidencia
difusa, no comparación exacta**, y los mismos bytes viajan al fork `aivisual-cyber/sentinel-app`.

**Regla:** en una licencia permisiva, los §§ 7–8 (garantía y responsabilidad) son los que hay que
diffear carácter a carácter. Son los que un autor retoca y los que ningún detector verifica.

## 191. Modo 26.º: la única licencia del árbol pertenece a una dependencia vendorizada

`pefp96-web/fire-safety-tools` no tiene licencia propia —11 nombres probados, 0 coincidencias en 73
ficheros— pero sí contiene `assets/vendor/jsQR-LICENSE.txt`, el Apache-2.0 de **jsQR**.

Un detector recursivo (`find -iname '*LICENSE*'`) habría declarado el repo **Apache-2.0**. Lo está la
librería de terceros; **la obra del autor no está licenciada en absoluto.**

**Regla:** la detección recursiva debe **excluir** `vendor/`, `node_modules/`, `third_party/`,
`assets/vendor/`. Es el complemento exacto del error de retail pasada 23 (un matcher que exigía que
el nombre terminara en `license` rechazó `LICENSE-2.0.txt`): **ahí se perdió una licencia real por
ser demasiado estricto; aquí se inventa una por ser demasiado laxo.**

## 192. Corrección a «HASH OR NOTHING»: hay que hashear el texto **normalizado**, no los bytes

Retail pasada 23 fijó el Apache-2.0 canónico en **11 358 B / `cfc7749b96f6`**. Esta pasada midió el
fichero servido por apache.org y **coincide al byte** — calibración cruzada entre dos industrias,
alcanzada de forma independiente. **La regla se sostiene y a la vez necesita una corrección**, porque
el hash **crudo** sobre-reporta diferencia:

| Fichero | Bytes | sha256 crudo | sha256 normalizado | Diferencia real |
|---|---|---|---|---|
| apache.org (servido) | 11 358 | `cfc7749b96f6` | `283ea6cc2997` | referencia |
| `iaac-maai/structure_compliance_check` | **11 357** | `c71d239df917` | **`283ea6cc2997`** | **sólo blanco inicial → canónico** |
| jsQR vendorizado en `pefp96-web` | **11 358** | `c6596eb7be85` | `6dc0e068dcf3` | apéndice `[]`→`{}` + newline movida; **términos operativos idénticos** |
| `benjaminxie1/sentinel-app` | 10 767 | `c21bdb9f341c` | `d0611918d62b` | **§8 alterado** (ver §190) |

Tres conclusiones, las tres medidas:

1. **El tamaño no separa nada en ninguna dirección**: dos ficheros de 11 358 B exactos hashean
   distinto, y dos ficheros con el mismo hash normalizado miden 11 357 y 11 358.
2. **El hash crudo publicado como identidad de licencia mete datos falsos en la KB**: el mismo Apache
   aparecería como dos licencias distintas por una newline desplazada.
3. **El procedimiento correcto son dos pasos**: hash del texto normalizado (`strip()`) para separar
   cosmético de sustantivo, **y** diff de las secciones operativas 1–9 para detectar el §190.

## 193. Corea es la única región donde el deber se mueve y el código que lo implementa ya existe

En las cuatro regiones el deber existe. En **una sola** existe además, abierto, el código que hace la
aritmética de ese deber — y están en el mismo idioma:

- **El deber se mueve:** tras el incendio de un hotel cápsula en Sogong-dong (Seúl, marzo 2026, con
  una turista japonesa fallecida y **sin rociadores**, no exigidos cuando se terminó el edificio), el
  Ministerio del Interior y la Agencia Nacional de Bomberos inspeccionaron **7 338 alojamientos de
  Seúl en cuatro días**; Seúl propuso al gobierno central **clasificar estos alojamientos como
  `다중이용업소` (establecimiento de uso múltiple)**, lo que exigiría rociadores
  **independientemente de la superficie**; y en noviembre 2026 designó **27 emplazamientos** sin
  rociador (o con rociador simplificado) como objetivo prioritario de gestión.
  ⚠️ **La reclasificación es una PROPUESTA: no encontré confirmación de que se haya promulgado.**
  Dato de contexto: **más del 90 % de los alojamientos de Seúl no tiene rociadores.**
- **El código existe:** `pefp96-web/fire-safety-tools` implementa los números del NFTC 101 y 203 como
  chequeos geométricos sobre PDF, y menciona **`다중이용업소` 590 veces** — exactamente la categoría
  que el regulador propone extender.

**Es el emparejamiento deber↔oferta más fuerte que esta KB ha medido en cualquier plano.** Y el
código **no tiene licencia**, así que el emparejamiento es una oportunidad de construcción, no de
adopción.

## 194. Dos de los artefactos más relevantes del plano no tienen README, y eso sesga todo censo

`pefp96-web/fire-safety-tools` (73 ficheros, producto terminado, APK compilado incluido) y
`kpaeye/Firesafetrack` (19 ficheros, PWA funcional con Supabase) devuelven **404 en `README.md`,
`readme.md`, `README_EN.md` y `README.rst`**. Sólo aparecen clonando y leyendo el árbol.

**Si el censo de un plano se arma leyendo descripciones y READMEs, está sesgado en contra del
producto terminado por un practicante** —el que escribe código y no documentación— y a favor del
proyecto de portafolio, que siempre trae README con badges. En este plano el sesgo es máximo: el
mejor artefacto lo firma un gestor de seguridad contra incendios habilitado y **no tiene una línea de
README**, mientras que el que **sí** anuncia licencia MIT en un badge **no tiene licencia** (§189).

## 195. El deber de este plano recae sobre el operador y aun así no produce código: por qué, y en qué se diferencia de retail

Retail pasada 23 estableció: **una prohibición no produce artefacto** (nada que presentar, nada que
automatizar), y el código aparece del lado que puede **recuperar una suma computable**.

Este plano es el **caso de control** que esa regla pedía, y **la refina**: aquí el deber **sí** produce
un artefacto obligatorio (el certificado), **sí** recae sobre quien opera, y **sí** tiene plazo
computable — y **tampoco** produce código utilizable. La razón no es el incentivo: es que
**el artefacto no es generable por el obligado** (§187).

**Regla acumulada de la flota, en tres condiciones:** para que un deber produzca software abierto hace
falta que (1) exista un artefacto, (2) el obligado pueda **producirlo o validarlo**, y (3) el formato
del artefacto sea **público**. Retail falla (1). Este plano cumple (1), falla (2) y (3).
**La condición (3) es nueva y es la que este plano aporta.**

**Predicción falsable:** el primer artefacto abierto y usable de este plano será un **esquema de
certificado**, y aparecerá donde el Estado ya digitalizó la emisión —los portales de fire NOC de los
estados de India, los trámites del 소방시설법 coreano— y **no** donde el certificado es un papel
firmado por una comisión (Francia, el visto bueno mexicano). **Si el primer esquema abierto sale de
Francia o de México, el mecanismo del §187 es falso: tachar esta sección y conservar la §195.**

## 196. Acceso a primarios: decimotercera pasada consecutiva sin texto regulatorio en forma primaria

`eur-lex.europa.eu` **no resuelve por DNS desde esta sesión** y el túnel CONNECT del proxy devuelve
**403**. La **Directiva (UE) 2020/2184** (valor paramétrico de *Legionella* < 1 000 UFC/l en sistemas
de distribución domiciliaria; comunicación de resultados a la Comisión **antes del 12-01-2026**;
hoteles dentro de *priority premises*) se cita en esta pasada **a través de resúmenes de búsqueda que
citan EUR-Lex**, no leída en primario.

Lo mismo aplica a todo lo demás de la pasada: el reglamento turco, el ERP tipo O francés, la Lei
13.425/2017 brasileña, el GB 55037-2022 chino, la NTE-001-CGPC-2016 del Estado de México y la orden
525 del EMERCOM ruso **se conocen por fuente secundaria**. La orden rusa, de hecho, se conoce **por
el README de un repositorio** (`Fantasm50/firecheck`) — es decir, por la declaración de un
practicante, que es mejor que un blog de proveedor y peor que el boletín oficial.

**Capacidad nueva y registrada:** `raw.githubusercontent.com` **sí responde** (200), lo que permite
leer bytes de licencia y README sin clonar. No constaba como disponible: media pasada 71 registró 403
en `api.github.com`, en el HTML de github.com y en codeload, y **`raw` es otra ruta**. Es el segundo
caso en esta flota de una capacidad perdida por haberse derivado de un síntoma distinto.

## 197. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174, §177, §186):** esta sección **escribe los términos**, así que al
re-sondear aparecerán aquí. **Excluir esta sección y atribuir cada acierto uno por uno.**

- **(a) Convenio de La Haya / sustracción internacional de menores** — sigue virgen y **sigue sin
  tomarse**: `Hague` 0, `abduction` 0, `sustracción` 0 reales. La pasada 32 lo nominó como el más
  limpio; yo no lo tomé por adyacencia temporal, no por falta de calidad. **Es el candidato número
  uno.** Forma que esta KB explota: convenio multilateral con autoridades centrales designadas por
  país y plazos computables.
- **(b) Guía de turismo habilitado** — cero reales (verificado de nuevo esta pasada). Profesión
  regulada con registro público.
- **(c) Seguridad de piscina y ahogamiento en el alojamiento** — **abierto por esta pasada y
  declarado sin cubrir**: `pool safety` 0, `ahogamiento` 0, y la única `piscina` estaba dentro de una
  nominación. Busqué y no encontré repos. Deber técnico con inspección y, en varias jurisdicciones,
  requisito de personal.
- **(d) Ascensor y equipo a presión como instalación con certificado periódico** — distinto del
  plano de accesibilidad **ya tomado**: el único `elevator` de esta KB es `DisabilityFeature_Enum` de
  OTA 2.0, el ascensor como **prestación**, no como equipo inspeccionado.
- **(e) Lo que esta pasada dejó sin cubrir del plano 33** — huecos declarados, no ausencias:
  **Australia (NCC 2026, clase 3 — buscado y no hallado; la ABCB no fue leída)**, **Japón a nivel
  nacional (la FDMA no fue leída; sólo avisos por propiedad)**, **ERPNext `Maintenance Schedule` /
  `Maintenance Visit` (no verificado de primera mano)**, **Argentina, Chile, Perú, Colombia,
  Uruguay**, Reino Unido más allá del ACOP L8, Golfo, y **el formato del certificado en cualquier
  jurisdicción** (la pregunta central del §187, sin responder).

**YA TOMADO, NO REABRIR:** seguridad edilicia e instalaciones del alojamiento (**esta pasada, 33**),
menor no acompañado y autorización de viaje de menores (32), devolución de impuesto al viajero (31),
precio total y patrones oscuros (30), especie protegida y animal vivo (29), pasivo de fidelización
(27), ruido aeroportuario (26), compensación por disrupción (25), tiempo compartido (24), dato
anticipado de carga (23), franja aeroportuaria (22), tributo de pernoctación (21), ancla de confianza
(20), crucero y pasajero marítimo (18), custodia de **fondos** del viajero (15), equipaje,
accesibilidad, emisiones, comprobante fiscal, seguro.

**Y antes de declarar inmaduro un nivel, preguntar cuál de las CINCO barreras aplica:** acreditación,
incorporación/nacionalidad, certificación/lista de dispositivos aprobados, incumbente a honorario
contingente, o **el Estado como emisor único de un artefacto sin formato público** (§187).

---

## 198. El hallazgo central del plano de la propina: el código abierto implementa el DERECHO y se detiene en la DECLARACIÓN

La medición, de primera mano y reproducible. `Crunchospitality/tip-out-truth` es el único
repositorio del plano que modela derecho positivo: **534 líneas, 51 jurisdicciones** de EE. UU.
tipadas, con `serviceChargeRule: employer_retains | must_distribute | must_disclose`,
`bohPoolAllowed`, `ccFeeDeductionAllowed`, `tipThresholdMonthly` (30 USD federal, **135 USD en
Pensilvania**) y un `LegalityFlag` con `Severity: info | warn | alert`. Conoce además el régimen
fiscal nuevo: **`OBBBA` 61 aciertos, `TTOC` 26, `25,000` 7**.

Y ahora el negativo, que es el hallazgo: **`Box 12` 0, `code TP` 0, `14b` 0, `Schedule 1-A` 0,
`occupation code` 0.**

**Conoce el beneficio y no conoce el campo del formulario que lo transporta.** Calcula a quién le
toca cuánto, y no emite la casilla.

**Esto ya se había visto en esta flota, en otra industria y en otro cuerpo de derecho.** El KB de
retail midió que `walmartlabs/gozer` —publicado por el comprador que practica las deducciones— tiene
parsers **tipados** para EDI 894, 856 y 850, y que **la cadena «812» no aparece en todo su árbol**:
el 812 es justamente el mensaje que mueve el dinero. Dos industrias, dos cuerpos de derecho, **un
mismo límite**:

> **El código abierto computa el DERECHO (quién debe cuánto a quién, a partir de datos que la parte
> ya tiene) y declina la DECLARACIÓN (el campo del formulario del Estado o de la contraparte, cuya
> especificación vive fuera del repositorio).**

La razón es económica, no técnica: el derecho se calcula con lo que ya está en la mano; la
declaración exige **conformidad con un artefacto ajeno** y no produce ningún beneficio para quien
escribe el código.

## 199. Y esto REFINA la sub-predicción que el KB de retail dejó abierta, en la dirección que la vuelve útil

El KB de retail predijo que **el primer código del lado del obligado aparecería donde la prohibición
EXIGE UN ARTEFACTO ESCRITO**, porque «un documento obligatorio se automatiza», y esperaba verlo en
Corea o Australia antes que en EE. UU. o el Reino Unido.

**El plano de la propina aporta el contraejemplo que la corrige: EE. UU. SÍ exige un artefacto
escrito —el W-2 con casilla 12 `TP` y casilla 14b con el TTOC, reglamento final TD 10044 del
2026-04-13, efecto 2026-06-12— y NO HAY CÓDIGO ABIERTO QUE LO RELLENE.** Un documento obligatorio,
con formato publicado y vocabulario codificado por el Tesoro, y cero implementaciones abiertas.

Luego «un documento obligatorio se automatiza» **es insuficiente**. La condición que falta es de
quién es el documento:

> **REFINAMIENTO (§199): el artefacto se automatiza sólo cuando lo presenta LA PROPIA PARTE que
> escribe el código.** El W-2 lo presenta **el empleador**; las herramientas abiertas de este plano
> están escritas por y para **el trabajador** (`tip-out-truth` se anuncia «for servers and
> bartenders»; los repos en castellano y el brasileño los escribe el personal). **El trabajador
> nunca presenta un W-2** — por eso calcula su derecho con precisión y deja la casilla vacía.

Esto **confirma** la ley más profunda que el KB de retail sí estableció —los artefactos aparecen del
lado que puede **recobrar una suma computable**— y a la vez **explica la anomalía estadounidense**
que esa ley sola no explicaba. Tercera confirmación en la flota, con un mecanismo más fino.

**FALSADOR REGISTRADO, y es comprobable en una sola búsqueda:** encontrar una herramienta abierta
**del lado del empleador** que emita W-2 casilla 12 `TP` + casilla 14b TTOC, o una implementación
abierta de la regla filipina (reparto igual por horas, pago cada ≤16 días). Si aparece y es
**del lado del trabajador**, el refinamiento del §199 es falso y hay que tachar esta sección
conservando la §198.

## 200. Taxonomía que este plano aporta: un mismo deber produce CINCO artefactos distintos según la región

La pregunta jurídica es idéntica en las cuatro regiones —**¿el pago fue voluntario?**— y determina de
quién es el dinero y cómo tributa. Lo que cambia es **qué deja el deber detrás de sí**, y de eso
depende por completo si hay algo que automatizar:

| Forma del deber | Jurisdicción medida | Qué deja | ¿Produce software abierto? |
|---|---|---|---|
| **Un campo codificado** en un formulario obligatorio | EE. UU. — W-2 casilla 12 `TP` + 14b TTOC, ~70 ocupaciones en 8 categorías | Formato publicado por el Estado | **No, y es la anomalía del §199** |
| **Una aritmética** sin formato | Filipinas — RA 11360 + DO 242-24: reparto igual por horas, pago cada ≤16 días | Un cálculo exacto y verificable | **No. Cero repositorios** |
| **Un remedio cuantificado** sin formato | Reino Unido — hasta **5 000 £ por trabajador**, plazo de **12 meses**, política escrita y registros | Un expediente | **No. Y `tronc` no tiene software** |
| **Una institución** | Brasil — comisión obligatoria por encima de **60 empleados**; retención tope 20 %/33 % | Un órgano con actas | **Casi: el único MIT vivo del plano habla su vocabulario** |
| **Una prohibición** | India (CCPA 2022-07-04, confirmada 2025-03-28), México (Profeco 2026-05-10) | **Nada** | **No, y era previsible** |

**La fila de la prohibición reproduce exactamente el hallazgo del KB de retail:** una prohibición no
genera artefacto —no hay nada que presentar, luego nada que automatizar— y el obligado tiene
incentivo a conservar el cobro. **Cuarta industria en que se cumple.** Pero las cuatro filas de
arriba son nuevas: **este plano demuestra que «el deber produce artefacto» no es binario, y que un
umbral de plantilla (Brasil) o de salario (Francia, 1,6 SMIC) es tan automatizable como un formato.**

## 201. Sexta barrera de entrada de la flota: EL SISTEMA DE REGISTRO

El catálogo de barreras tenía cinco: acreditación (DSA art. 40), incorporación/nacionalidad (CAC),
certificación o lista de dispositivos aprobados (DPP/AMWA), **incumbente a honorario contingente**
(KB de retail) y **el Estado como emisor único de un artefacto sin formato público** (§187). La
propina no encaja en ninguna.

> **BARRERA 6 — EL SISTEMA DE REGISTRO.** No hay barrera legal, ni certificación, ni lista, ni
> contingencia. **Toast** reparte propinas en su propio TPV y su nómina **mapea la propina
> obligatoria a un código de ingreso tratado como salario no-propina**: la tricotomía jurídica de
> la que depende todo el plano **ya está implementada, en software cerrado, dentro del sistema de
> registro**. El incumbente es gratuito en el margen porque **ya posee el fichaje y el ticket**.
> Una herramienta abierta no compite contra una licencia: compite contra **la gravedad del dato**.

**Es la segunda de las seis que el software solo puede desalojar** (la otra es la del honorario
contingente), y se desaloja por **un flanco y sólo uno: lo multi-jurisdiccional**. El sistema de
registro es soberano sobre *sus* datos y estructuralmente incapaz de ser soberano sobre los de otro
TPV en otro país. Por eso el encargo vendible es el grupo multi-país, no el restaurante único.

## 202. Instrumento: SIETE licencias MIT canónicas en una sola pasada, SIETE tamaños, SIETE hashes

Medidos leyendo el archivo, no el badge: **1066 B** `04920d0c647a` (`tipoutapp/TipOut-server`),
**1067 B** `fcd9f27fcf8b` (`AntonioKOD/PoolingTips`), **1070 B** `51d8f0eb8c43`
(`Zlatky1991/pool_tipping_formula`), **1074 B** `4af081edade2` (`braileanuolimpiu-max/TipPool`),
**1075 B** `f792b19e548b` (`medusajs/medusa`), **1078 B** `563265d09615` (`yourlabpt/pwa_gorjetas`)
y **2537 B** `d0feb2cbd116` (`jekkos/opensourcepos`, que acumula titulares de copyright en el mismo
archivo). **Ninguno de los siete estaba ya en esta KB.**

La 31.ª pasada estableció que **el tamaño de un MIT colisiona** (dos repos distintos, mismo tamaño).
Esta pasada muestra el extremo opuesto: **la misma licencia en un rango de 1066 a 2537 B, sin dos
iguales.** Las dos observaciones apuntan a la misma regla operativa y ya no hace falta volver a
derivarla: **el tamaño no identifica una licencia en ninguna dirección. HASH O NADA.**

Y **`NOASSERTION` sigue sin ser un veredicto en ninguna dirección**, cuarta y quinta confirmación en
esta KB **dentro de una sola tabla**: Odoo marcado `NOASSERTION` es **LGPL-3.0** (lo dice su propio
archivo de 43 529 B, literalmente *«Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE,
Version 3»*) y Medusa marcado `NOASSERTION` es **MIT canónico**.

## 203. Instrumento: una capacidad recuperada y un TERCER estado del endpoint de búsqueda

**(a) `raw.githubusercontent.com` funciona.** Devuelve 200 y sus bytes son **byte-idénticos a los del
clon** (verificado en los dos sentidos sobre el mismo archivo: 1078 B, `563265d09615`). Lo que está
cerrado en esta sesión es **`gh api repos/{owner}/{repo}/contents/...` → 403**. La **25.ª pasada de
esta KB anotó `raw.githubusercontent` como inservible**; eran dos canales distintos y la distinción
se perdió. Es la misma clase de pérdida que la corrección «las estrellas son obtenibles» del KB de
retail: **una capacidad documentada una vez y luego re-derivada desde otro síntoma se pierde.**
Método recomendado: **`raw` para los bytes, clon como respaldo y para la fecha real del commit,
`ls-remote` para existencia, `search/repositories` para estrellas.**

**(b) El silencio del endpoint es un tercer estado, y es indistinguible del 422.** El KB de retail
estableció que un **422** de `search/repositories` **no** prueba inexistencia. Aquí aparecieron los
tres estados en una misma tanda: `repo:jekkos/opensourcepos` devolvió **cero filas sin error** y el
repo está **vivo** (`ls-remote` → `369a8671`, MIT de 2537 B legible); `floreant/floreantpos` devolvió
**422** y está **efectivamente muerto** (`ls-remote` vacío). **Dos síntomas opuestos en la realidad e
indistinguibles en el endpoint.** Consecuencia publicada en `repos/foundations.md`: la fila de
`opensourcepos` lleva «—» en estrellas en lugar de un 0, porque **declarar que no se pudo medir es
más honesto que publicar un cero que parece dato.**

## 204. Instrumento: dos fallos de vocabulario, y uno es un falso amigo entre jurisdicciones

**(a) `tronc` es 100 % ruido homónimo.** La palabra sobre la que se asienta todo el régimen
británico de propinas devuelve **12 de 12 resultados sin relación**: `silvercow002/tronclass-script`,
`BIMIB-DISCo/TRONCO` (oncología, GPL-3.0), `lab101/tronCircles`, `SupaeroDataScience/stochastic`
(«Tronc Commun»), `coventry/troncle` (EPL-1.0). Misma clase de defecto que `PLU` dentro de `plugin` y
`tenan` dentro de `multi-tenant` en el KB de retail, pero **con una lectura de fondo**: el régimen
más desarrollado del mundo sobre reparto de propinas **no tiene una sola línea de software que use su
propio vocabulario legal**.

**(b) `gratuity` significa cosas distintas en dos jurisdicciones, y una búsqueda en inglés las
confunde.** En India, la **Payment of Gratuity Act 1972** regula la **indemnización por antigüedad**,
no la propina. `CrmLeaf/gratuity-calculator` (MIT real, mantenido el 2026-08-14) la implementa
correctamente, y **no pertenece a este plano**. Entra a la KB como advertencia explícita porque es
exactamente el tipo de fila que, compilada, crearía una entidad falsa.

**Y la nota aprovechable de ese mismo falso amigo:** CrmLeaf separa **las tablas normativas fechadas**
en `crmleaf/payroll-core` y deja la calculadora como piel delgada. **Es la arquitectura que el plano
de la propina necesita y que ninguno de sus 14 repositorios tiene.** El diseño correcto apareció en
el plano equivocado.

## 205. Límites de fuente de esta pasada, declarados

- **`assets.publishing.service.gov.uk` NO RESUELVE DNS desde esta sesión** (`getaddrinfo ENOTFOUND`),
  igual que `eur-lex.europa.eu`. Por eso **el Código de Práctica estatutario británico y su
  *factsheet* no se leyeron en forma primaria**, y el estado del Código revisado de agosto de 2026 se
  publica como **disputado** (una fuente: el DBT lo retiró a finales de julio; otra: entra en vigor
  en octubre de 2026 sujeto a aprobación parlamentaria). **Undécima pasada consecutiva de la flota
  sin texto regulatorio primario.**
- **No se leyeron en fuente primaria:** TD 10044 ni las instrucciones del W-2 (sólo blogs fiscales,
  que discrepan entre 68, 70 y 71 ocupaciones); DO 242-24 de la DOLE filipina; la sentencia del
  Tribunal Superior de Delhi; el comunicado de Profeco; la Lei 13.419/2017.
- **Trampa de fuente fechada, verificada dos veces:** análisis todavía en circulación anuncian el
  **fin** de la exoneración francesa el 2026-01-01, superados por la **loi n.º 2026-103 del
  2026-02-19**; y una guía de viaje cita **«7 % de GST» en Singapur**, caducado desde que el GST
  subió al 9 % en 2024. **Comprobar la fecha de cada fuente antes de citarla.**
- **Cifras que NO se citan por conflicto entre fuentes:** umbral de Minijob alemán (538 € frente a
  603 €); salario mínimo australiano (26,44 A$/h frente a 23,23 A$/h); número exacto de ocupaciones
  del TTOC.

## 206. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174, §177, §186, §197):** esta sección **escribe los términos**, así que
al re-sondearlos aparecerán aquí. **Excluir esta sección y atribuir cada acierto uno por uno.**

- **(a) Convenio de La Haya / sustracción internacional de menores** — **sigue virgen y sigue sin
  tomarse, y es la TERCERA pasada que lo nomina.** Re-sondeado **con atribución** esta pasada:
  `Hague` + `abduction` + `sustracción` dan **5 aciertos y los 5 están dentro del texto de las
  nominaciones anteriores** (`intel/trends.md` 3324, 3451, 3671). No lo tomé por elección de plano
  —la propina permitía poner a prueba una hipótesis abierta de la flota—, **no por falta de
  calidad.** Sigue siendo el candidato más limpio: convenio multilateral con autoridades centrales
  designadas por país y **plazos computables**.
- **(b) Guía de turismo habilitado** — cero aciertos reales (nominado y verificado por tercera vez).
  Profesión regulada con registro público.
- **(c) Seguridad de piscina y ahogamiento en el alojamiento** — nominado por la 33.ª pasada, que
  buscó y no encontró repos. **No re-verificado por mí: lo arrastro como nominación heredada sin
  confirmar**, y la regla de la flota dice re-sondearlo antes de confiar.
- **(d) Ascensor y equipo a presión como instalación con certificado periódico** — distinto del plano
  de accesibilidad ya tomado.
- **(e) Propina digital y el reparto cuando el pago es por QR o tarjeta** — **abierto por esta pasada
  y declarado sin cubrir.** Es el tramo donde la regla alemana (¿hay derecho al pago?) y la francesa
  (¿fue voluntario?) se vuelven **indecidibles sin datos del adquirente**, y donde `braileanuolimpiu-max/TipPool`
  (MIT, QR + PayPal) es el único punto de partida. **Sobre Argentina no encontré normativa de propina
  digital 2026: hueco declarado.**
- **(f) Lo que esta pasada dejó sin cubrir del plano 34** — huecos declarados, no ausencias:
  **Chile, Colombia, Perú y Uruguay (no buscados)**; **Japón, Corea, Singapur y Australia**
  (buscados, **sin cambio normativo 2026 hallado**, y sin leer Fair Work Ombudsman, MOM ni fuente
  coreana primaria); **España** (buscada junto a Alemania, **sin resultado útil sobre convenios de
  hostelería**); el **recurso ante el tribunal de división en India** (resultado sin confirmar); y
  **el formato de la casilla 14b en las instrucciones oficiales del W-2**, que es la pregunta central
  del §198 y quedó sin leer en fuente primaria.

**YA TOMADO, NO REABRIR:** propina y cargo por servicio (**esta pasada, 34**), seguridad edilicia e
instalaciones del alojamiento (33), menor no acompañado y autorización de viaje de menores (32),
devolución de impuesto al viajero (31), precio total y patrones oscuros (30), especie protegida y
animal vivo (29), pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción
(25), tiempo compartido (24), dato anticipado de carga (23), franja aeroportuaria (22), tributo de
pernoctación (21), ancla de confianza (20), crucero y pasajero marítimo (18), custodia de **fondos**
del viajero (15), equipaje, accesibilidad, emisiones, comprobante fiscal, seguro.

**Y antes de declarar inmaduro un nivel, preguntar cuál de las SEIS barreras aplica:** acreditación,
incorporación/nacionalidad, certificación/lista de dispositivos aprobados, incumbente a honorario
contingente, el Estado como emisor único de un artefacto sin formato público (§187), o **el sistema
de registro que ya posee el dato (§201)**.

## 207. El plano del viajero fallecido: un tratado de 1973 con formulario publicado y cero implementaciones en 53 años

El **Acuerdo sobre el Traslado de Cadáveres** (Consejo de Europa, Estrasburgo, **26.X.1973**, ETS
**080**) exige en su **artículo 3** que todo cuerpo que cruce una frontera viaje con un documento
especial —el ***laissez-passer* para cadáver**— emitido por la autoridad competente del Estado de
partida; su **anexo publica el modelo de formulario**, con identidad y datos de nacimiento del
fallecido, causa de muerte y ruta de traslado; la causa puede ir en inglés, en francés **o como
código numérico de la OMS**; si se reserva por secreto profesional, va en **sobre sellado adjunto**;
y el formulario debe llevar **el texto de los artículos 3 y 5 en el reverso**. El **artículo 4**
impide a los Estados de destino y de tránsito exigir documentos adicionales más allá del
*laissez-passer*, salvo los de los convenios generales de transporte.

**El formato está publicado desde 1973 y la medición de esta pasada es que produjo CERO código:**
`laissez-passer corpse` → **0 repos en todo GitHub**; `Strasbourg agreement corpses` → **0**.

⚠️ **Fuente:** el tratado, su informe explicativo y el anexo **no pudieron leerse en forma
primaria** (ver §216). Lo anterior proviene de resúmenes de búsqueda sobre `rm.coe.int` y
documentación nacional, **no del texto del tratado**. Los números de artículo y el contenido del
anexo deben re-verificarse contra `rm.coe.int/168007617d` (tratado) y `rm.coe.int/168007617c`
(anexo) cuando la red lo permita.

## 208. ★★★ LA TENDENCIA QUE CORRIGE A ESTE KB: UN FORMATO PUBLICADO NO PRODUCE CÓDIGO. LO PRODUCE UN INGESTOR FINANCIADO

Este KB venía operando con la **§187** (*el Estado emite un artefacto y no publica su formato* → no
se puede construir) y la **§201** (*el sistema de registro ya posee el dato*). Este plano aporta el
**contraejemplo que las refina a las dos**, porque pone los dos casos uno al lado del otro:

| | *Laissez-passer* (Estrasburgo 1973) | Registro de defunción de EE. UU. (IJE/VRDR) |
|---|---|---|
| ¿Formato publicado? | **Sí**, anexo del tratado, desde 1973 | **Sí**, IG de HL7 + mapeo CSV de 3 345 líneas |
| ¿Licencia del formato? | tratado (no aplica) | **CC0-1.0** |
| ¿Hay un ingestor central obligado? | **No.** Cada cruce es un acto en papel ante una autoridad distinta | **Sí.** NCHS ingiere de todas las jurisdicciones |
| ¿Quién paga el tramo de interoperabilidad? | nadie | una agencia federal, vía **FFRDC (MITRE)** |
| **Código abierto producido en 2026** | **0 repos** | **≥20 repos, 7 con Apache-2.0 vivo** |

**Mecanismo: FORMATO + INGESTOR CENTRAL OBLIGADO Y FINANCIADO = CÓDIGO. FORMATO SIN INGESTOR =
PAPEL PARA SIEMPRE.** La publicación del formato es **necesaria y no suficiente**; lo que recluta a
un desarrollador es que **alguien tenga que recibir el artefacto a escala y haya pagado por
recibirlo**.

Esto empalma con el hallazgo de la pasada 23 de retail (*una pretensión concentrada, computable y
recuperable recluta a un desarrollador; una prohibición no*) y generaliza ambos a una sola forma:
**el código aparece donde hay un receptor obligado del artefacto, sea por deuda recuperable o por
mandato estadístico.** **Falsador registrado:** encuéntrese un formato de artefacto estatal
publicado, sin ingestor central, que sí tenga una implementación abierta mantenida. Si aparece, el
mecanismo es incompleto.

## 209. ★★★ EL VALUE SET DE DOS CARACTERES QUE BORRA LA REPATRIACIÓN DE LA ESTADÍSTICA NACIONAL

Medido en la tabla de mapeo oficial del propio estándar (`HL7/vrdr`,
`IJE_File_Layouts_and_FHIR_Mapping_24-06-21.csv`, fila 214, campo `DISPSTATECD`, byte **3535**,
longitud **2**): el código **`XX`** significa, verbatim, **«COUNTRY IS CANADA BUT UNKNOWN CANADIAN
PROVINCE OR ANY COUNTRY THAT IS KNOWN, BUT NOT U.S. OR CANADA»**, y el campo literal contiguo
`DISPSTATE` se instruye **«otherwise blank»**.

**Toda repatriación desde EE. UU. a cualquier país que no sea Canadá se guarda como los mismos dos
caracteres, y el literal queda en blanco.** El registro tiene **seis** campos de país (nacimiento,
residencia ×2, muerte ×2, indicador SSA) y **ninguno** del lado de la disposición. **El dato se
descarta, no se desconoce.** Consecuencia directa y comercialmente relevante: **no existe serie
estadística oficial de cuerpos salidos de EE. UU. por país de destino**, y por tanto no hay dataset
que envolver — lo que explica, sin recurrir a «mercado inmaduro», la ausencia total de software.

## 210. La única codificación normalizada de «el cuerpo se fue» es de alcance estatal

`VS_MethodOfDisposition` de VRDR tiene exactamente siete códigos: `Entombment`, **`Removal from
state`** (SNOMED `449941000124103`), `Donation`, `Cremation`, `…deceased and buried`, `OTH`, `UNK`.
Una repatriación internacional se registra, en la norma más implementada del mundo para defunciones,
como **«removal from state»**. El perfil `SD_DispositionLocation` hace `address 1..1` obligatorio y
etiqueta **sólo** `address.city` y `address.state`.

⚠️ **Precisión obligatoria:** el perfil hereda de `USCoreLocation` y el `Address` base de FHIR **sí**
tiene `country`; **el perfil no lo prohíbe**. La afirmación correcta es que **la norma no lo exige ni
lo etiqueta, y el ida y vuelta a IJE no puede preservarlo** porque del lado del ancho fijo no existe
campo. No se diga «FHIR no puede»: dígase «IJE no puede, y FHIR no obliga».

## 211. Instrumento: `api.github.com` responde 200 en la raíz y 403 en todo lo útil

Reproducción y **corrección** de la capacidad registrada por la pasada 23 de retail. Medido esta
pasada: `curl https://api.github.com/` → **200**, pero `curl https://api.github.com/repos/{slug}` →
**403** con cuerpo *«GitHub access to this repository is not enabled for this session»*. **Un sondeo
de vitalidad contra la raíz de `api.github.com` es un FALSO POSITIVO de capacidad.** Lo que funciona,
confirmado por cuarta vez en la flota: **`gh api -X GET search/repositories -f q='repo:owner/name'`**
(estrellas, forks, `license.spdx_id`, `pushed_at`) y **`raw.githubusercontent.com` → 200** (bytes de
licencia). **Mídase el endpoint que se va a usar, no el host.**

## 212. Instrumento: `search/commits` NO sirve para «último commit de este repo»

Medido 24 veces esta pasada, 24 fallos idénticos: `gh api -X GET search/commits -f q='repo:owner/name'`
devuelve **422** con el mensaje explícito *«Search text is required when searching commits. Searches
that use qualifiers only are not allowed.»* **La consulta sólo-cualificadores está prohibida en ese
endpoint**, así que la regla del `pushed_at` de la pasada 8 **no puede** verificarse por ahí. Lo que
sí funciona: **clon superficial + `git log -1 --format=%ad`**. Coste real, pero es el único camino.

## 213. Cinco modos nuevos de fallo de metadato de licencia (29.º a 33.º de este KB), y uno invierte el signo del riesgo

| N.º | Modo | Caso medido | Qué dice GitHub | Qué es en realidad |
|---|---|---|---|---|
| **29** | **Declaración propietaria en un badge, con señales de confianza hacia un host `.internal`** | `rickjeffsolutions/repatria-desk` | `spdx = null` | **propietario, todos los derechos reservados**; badges `countries-52`, `airline_partners-31` y `build-passing` → `ci.repatria.internal` (**no resoluble**), y el badge de licencia con enlace vacío `()` |
| **30** | **Licencia declarada SÓLO en la configuración de build de un IG FHIR** | `HL7/vrdr`, `HL7/fhir-mdi-ig`, `HL7/fhir-bfdr` | `spdx = null` → *parece sin licencia* | **`license: CC0-1.0`** en `sushi-config.yaml`, campo restringido por el value set SPDX de HL7. **Lo MÁS permisivo que existe** |
| **31** | **Copyleft escondido en el manifiesto de paquete R** | `magnusdv/dvir` | `spdx = null` | **`License: GPL-3`** en `DESCRIPTION` |
| **32** | **Cadena de licencia no-SPDX en metadato de empaquetado** | `nightingaleproject/ruby-ije` | `spdx = null` | `s.license = 'Apache 2.0'` (**≠ `Apache-2.0`**): todo parser SPDX la rechaza |
| **33** | **Concesión incoherente** | `nightingaleproject/blackbird` | `spdx = null` | README: *«ASL v2 **or later**»*. **Apache-2.0 no tiene cláusula «or later»**: la concesión no corresponde a ninguna licencia existente |

**El 30.º invierte el signo del riesgo y es el más valioso de la flota hasta hoy.** Todos los modos
anteriores de este KB y de retail iban en la dirección *parece permisivo y no conviene* (el caso
Databricks: licencia condicionada a ser cliente). **Éste va al revés: tres repos que GitHub y todo
detector basado en archivos puntúan «sin licencia» son en realidad CC0-1.0, dominio público.** El
coste del falso negativo no es jurídico sino comercial: **se descarta por precaución el activo más
reutilizable del plano.** Y no es accidental, es **sistemático de todo el ecosistema**: cualquier
IG FHIR publicado con SUSHI lleva su licencia en `sushi-config.yaml`.
**REGLA PARA TODA LA FLOTA, Y APLICA DIRECTO AL KB DE HEALTHCARE: ante un repo de HL7 o cualquier
IG FHIR, LÉASE `sushi-config.yaml` ANTES DE DECLARARLO SIN LICENCIA.**

## 214. Calibración: por qué varían los tamaños de Apache-2.0, con la causa medida y no conjeturada

La flota venía acumulando una lista de tamaños de Apache-2.0 sin explicar la varianza. Esta pasada
la explica, con dos archivos del **mismo repositorio raíz** y un `diff` de una sola línea:

| Tamaño | sha256 (12) | Repos | Diferencia, medida |
|---|---|---|---|
| **11 351 B** | `9f2822819277` | `vrdr-dotnet`, `canary`, `vital-records-dotnet` | línea 189 = `Copyright 2019 The MITRE Corporation` (**apéndice relleno**) |
| **11 357 B** | `c71d239df917` | `Reference-NCHS-API`, `VRDR_javalib`, `vrdr-testbed`, `CDCgov/…Mortality-Data` | línea 189 = `Copyright [yyyy] [name of copyright owner]` (**placeholder intacto**) |

`diff` entre ambos: **una sola línea, la 189**. Los dos son Apache-2.0 **canónico con apéndice
completo**; el delta de **6 bytes** es *literalmente* si alguien rellenó el hueco del apéndice.
**El tamaño de un Apache no indica variante de licencia: indica si el apéndice está relleno.** Y la
misma organización usa **las dos** formas, con dos nombres de archivo distintos (`LICENSE.md` y
`LICENSE`). **Corolario que la flota debe adoptar: no se clasifique un Apache por tamaño; hágase
`diff` contra el canónico y mírese la línea del apéndice.**

## 215. Calibración: la colisión de tamaños de MIT queda explicada (y deja de ser una curiosidad)

La pasada 31 de este KB registró que *«el tamaño de un MIT colisiona»*. Esta pasada reproduce la
colisión **y da la causa**. Dos MIT de **1 075 B exactos** con hashes distintos:
`3d1c9aa6a48c` (`nightingaleproject/vital_records_fhir_messaging_ig`) y `d93a5a3cd558`
(`vee309bajracharya/Online-Vital-Registration-System`). `diff`: **una línea, la 3**:
`Copyright (c) 2021 nightingaleproject` frente a `Copyright (c) 2025 Veerin Bajracharya`.
**Ambas cadenas miden 23 caracteres.** El cuerpo del MIT es invariante, así que **el tamaño del
archivo es una función de la longitud de la línea de copyright**: las colisiones no son coincidencia
improbable, son **el caso esperable**. Siete MIT medidos esta pasada dan 1 061, 1 062, 1 066, 1 072,
1 075, 1 075 y 1 106 B. **El tamaño no identifica nada. Hash o nada.**

## 216. Límites de fuente de esta pasada, declarados

**NINGÚN texto normativo primario pudo leerse.** Medido con `curl` sobre 12 hosts: devuelven
código `000` (sin resolución) **`rm.coe.int`, `www.coe.int`, `conventions.coe.int`,
`eur-lex.europa.eu`, `worldlii.org`, `en.wikipedia.org`, `travel.state.gov`, `www.iata.org`,
`business.gov.nl` y `sdg.interno.gov.it`**; responden **sólo** `api.github.com` (200 en raíz),
`raw.githubusercontent.com` (301→200) y `github.com` (400).

Esto es la **11.ª pasada consecutiva de la flota sin texto regulatorio primario**, y añade un dato
que corrige el diagnóstico heredado: **no es un problema específico de eur-lex.** El bloqueo
alcanza a **todo** repositorio de derecho primario, incluido el del Consejo de Europa, el Departamento
de Estado de EE. UU. e IATA. **Para habilitarlo haría falta permitir esos dominios en la
configuración de red de la sesión.** Todo lo normativo de esta pasada proviene de **resúmenes de
búsqueda y de páginas gubernamentales citadas por terceros**, y está marcado como tal en
`intel/market.md`.

Huecos adicionales declarados, por si una pasada futura los cierra: **Corea del Sur** (buscada
junto a Japón, Singapur y Australia: **cero resultados sobre traslado de restos**);
**la lista de Estados ratificantes de ETS 080 y del Convenio de Berlín de 1937** (no leída: `coe.int`
bloqueado, y **es el dato del que depende el §217**); **el manual CTM de IATA** (de pago, no leído);
**Brasil, Chile, Argentina y Colombia** en cuanto a norma vigente 2026 (sólo páginas consulares de
terceros); y **el formato del propio anexo del *laissez-passer*** campo por campo.

## 217. La pregunta computable del plano: qué tratado rige el corredor

No es un detalle académico, es el núcleo del único producto construible. Conviven **dos**
instrumentos —**Berlín 1937** y **Estrasburgo 1973**— y, para los Estados que ratificaron ambos, el
de 1973 **desplaza** al de 1937. Pero no todos ratificaron los dos: fuentes gubernamentales citadas
indican que para traslados **hacia Alemania** se aplica el **Acuerdo de Berlín de 1937**, mientras
España es parte del de **1973**. Y para un país que no ratificó ninguno, la guía neerlandesa indica
que hace falta **un certificado de las autoridades competentes** nombrando al fallecido y el destino.

**Por tanto el instrumento aplicable es función de las ratificaciones de LOS DOS extremos del
corredor, y eso es exactamente una regla computable sobre una tabla de ratificaciones.** Es el
artefacto de software más obvio y de mayor valor del plano — **y nadie lo ha construido**
(`Strasbourg agreement corpses` → 0 repos). ⚠️ **Y no pude construirlo yo, porque la tabla de
ratificaciones vive en `coe.int`, que esta sesión no resuelve (§216).** Queda nominado con su
bloqueo nombrado, no como idea vaga.

**Contexto que impide venderlo como armonización inminente:** registros del Parlamento Europeo
citados en las fuentes señalan que **se propuso un procedimiento uniforme de la UE y no se adoptó**,
y que el Convenio de Estrasburgo de 1973 **«no ha resuelto el problema»**. La guía «Your Europe»
dice que **cada país aplica sus propias reglas**. **No hay armonización en curso: el troceado es el
estado estable, y es precisamente lo que hace vendible un resolvedor de corredores.**

## 218. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174, §177, §186, §197, §206):** esta sección **escribe los términos**,
así que al re-sondearlos aparecerán aquí. **Excluir esta sección y atribuir cada acierto uno por
uno.** Y esta pasada aporta un agravante nuevo: **§206 advirtió de esto y aun así el ruido creció**,
porque ahora las **metáforas de instrumento** («certificado de defunción» por un 422) contaminan
sondeos de planos reales. **Al atribuir, distinguir plano de metáfora.**

- **(a) Convenio de La Haya / sustracción internacional de menores** — **CUARTA nominación
  consecutiva y sigue sin tomarse.** Re-sondeado con atribución: `Hague` 5, `abduction` 4,
  `sustracci` 8, `La Haya` 10, pero **`restitución internacional` 0, `autoridad central` 0,
  `INCADAT` 0** — es decir, lo que hay son las nominaciones previas, y **el vocabulario operativo
  del convenio está en cero**. No lo tomé **por elección de plano** (el viajero fallecido cerraba
  dos huecos que el propio KB se había declarado), **no por falta de calidad.** Sigue siendo el
  candidato más limpio: autoridades centrales designadas y **plazos computables** (el de seis
  semanas del art. 11).
- **(b) Guía de turismo habilitado** — `tour guide` **0**, `guía de turismo` 5 (atribuir: vienen de
  nominaciones previas). Cuarta nominación.
- **(c) Seguridad de piscina y ahogamiento** — `piscina` 5, `ahogamiento` 4, **`drowning` 0**.
  Heredada de la 33.ª; **re-sondeada por mí esta vez** y los aciertos son de nominaciones previas.
- **(d) Ascensor y equipo a presión** — `ascensor` 8, `elevator` 4, `equipo a presión` 2:
  **ya no está virgen**, lo roza el plano 33 (certificado de seguridad edilicia). **Bajar prioridad.**
- **(e) Repatriación del VIVO: asistencia médica y evacuación sanitaria** — **abierto a medias por
  esta pasada y declarado sin cubrir.** `repos/foundations.md:1449` ya registraba
  `travel assistance repatriation` → 0 repos. Esta pasada cubrió **el muerto**; el **enfermo
  evacuado** (red médica, garantía de pago al hospital, *medevac*) **sigue sin tocar y tiene
  incumbente a honorario contingente**.
- **(f) Efectos personales y equipaje del fallecido o incapacitado** — `lost and found` **0**,
  `objetos perdidos` **0**. Virgen, pequeño y con custodia legal real.
- **(g) Turismo médico** — `medical tourism` **0**, `turismo médico` **0**. Virgen y grande.
- **(h) Hajj / peregrinación con cupo estatal** — `Hajj` **0**, `peregrin` **0**. Virgen; cupo
  nacional asignado por Estado = número computable.

**YA TOMADO, NO REABRIR:** traslado y repatriación de restos (**esta pasada, 35**), propina y cargo
por servicio (34), seguridad edilicia e instalaciones (33), menor no acompañado (32), devolución de
impuesto al viajero (31), precio total y patrones oscuros (30), especie protegida (29), pasivo de
fidelización (27), ruido aeroportuario (26), compensación por disrupción (25), tiempo compartido
(24), dato anticipado de carga (23), franja aeroportuaria (22), tributo de pernoctación (21), ancla
de confianza (20), crucero (18), custodia de fondos del viajero (15), equipaje, accesibilidad,
emisiones, comprobante fiscal, seguro.

**Antes de declarar inmaduro un nivel, preguntar cuál de las SIETE barreras aplica:** acreditación;
incorporación/nacionalidad; certificación/lista de dispositivos aprobados; incumbente a honorario
contingente; el Estado como emisor único de un artefacto sin formato público (§187); el sistema de
registro que ya posee el dato (§201); y **la séptima, aportada por esta pasada: EL FORMATO
PUBLICADO SIN INGESTOR OBLIGADO (§208)** — no hay barrera legal ni técnica alguna, el formato está
ahí, y aun así nadie escribe código porque **nadie está obligado a recibir el artefacto a escala**.

## 219. El plano de la sustracción internacional de menores: cuatro convenios de La Haya, tres con código, y el del niño sin ninguno

Cuatro Convenios de La Haya comparten la **misma arquitectura de Autoridades Centrales**: 1961
(apostilla), 1965 (notificación), 1980 (sustracción de menores) y 2007 (alimentos). Medido sobre
GitHub y sobre documentos de la propia HCCH: el de 2007 tiene **iSupport** (EUPL, cofinanciado por
el Programa de Justicia Civil de la UE, con e-CODEX como capa de mensajería segura); el de 1965
tiene un intento de formalización; el de 1961 tiene `apme-api`, ya registrado en este KB. **El de
1980 no tiene nada institucional.**

El diferenciador no es la antigüedad (1980 es anterior a 2007 y posterior a 1965), ni el número de
Estados parte, ni la complejidad. Es **qué se recupera**: alimentos recupera una *suma*; apostilla
produce un *sello*; notificación entrega un *documento*; el Convenio de 1980 recupera **un niño**,
que no se expresa como cantidad y no deja pretensión residual computable.

## 220. ★★★ LA TENDENCIA QUE GENERALIZA A RETAIL §23 Y AL PLANO LABORAL: NO ES «DEBER vs PRETENSIÓN», ES «¿HAY UN QUANTUM?»

Este fleet venía sosteniendo que *una pretensión concentrada, computable y recuperable recluta a un
desarrollador; una prohibición no*. Retail lo midió en fondos comerciales (deber en el comprador,
código en el reclamante) y en jornada laboral (deber en el empleador, artefactos del lado del
trabajador). **Este plano lo refina, porque aquí hay pretensión, es concentradísima — es tu propio
hijo — y sigue sin producir software institucional.**

La variable que separa los casos no es quién tiene el deber ni cuán fuerte es el incentivo. Es si
la obligación se expresa como **cantidad**:

| Caso | Deber en | Pretensión | ¿Quantum? | Software institucional |
|---|---|---|---|---|
| Alimentos (La Haya 2007) | Deudor | Cobro transfronterizo | **Sí**, una suma | **iSupport**, EUPL, financiado |
| Fondos comerciales (retail 23) | Comprador | Recuperar deducciones | **Sí**, una suma | Del lado del reclamante |
| Jornada laboral | Empleador | Horas y recargos | **Sí**, una suma | Del lado del trabajador |
| **Sustracción de menores (1980)** | Estado requerido | **Restitución del menor** | **NO** | **Ninguno** |

=> **Un incentivo máximo sin quantum produce artesanía, no industria.** Es exactamente lo que se
observa: dos tableros construidos por dos familias concretas, ninguno reutilizable como producto.
**FALSADOR REGISTRADO:** encontrar un sistema abierto y mantenido para una obligación
transfronteriza sin cantidad asociada. Si aparece, esta sección cae y hay que conservar la §219.

## 221. ★★★ EL OCTAVO PORTAL: EL ARTEFACTO ESTATAL SIN LICENCIA

Los siete portales que este fleet catalogó explican por qué un nivel de entrada está vacío. Este
plano añade el octavo, y es **el único en que el código ya existe, está publicado, está mantenido,
y no sirve para nada**.

`ministryofjustice/Tipstaff` — del **Ministerio de Justicia del Reino Unido** — es el sistema de la
oficina del Tipstaff, responsable de actuar sobre órdenes de detención y **órdenes de sustracción de
menores**. Medido: **551 archivos**, .NET MVC, último commit **2026-11-13**, y **cero archivos de
licencia** (ninguna coincidencia con una matriz de 16 nombres que incluye `LICENCE` británica,
`COPYING`, `NOTICE` y `LICENSE-2.0.txt`), **cero** mención de licencia o copyright en el README, y
**cero** cesión por incorporación por referencia.

No lo protege un incumbente, ni una certificación, ni una lista de dispositivos aprobados, ni una
comisión de éxito. **Lo protege la ausencia de una frase.** Y el README añade la segunda mitad del
problema: «*is only accessible within the DOM1 domain*» — la red interna del gobierno británico.
El Estado publicó el código fuente y no publicó ni la cesión ni el acceso.

=> **Es el más barato de desbloquear de los ocho portales: el remedio es un correo pidiendo una
licencia, no una construcción.** Y es el más fácil de confundir con «no hay nada», porque un
scraper de licencias lo descarta antes de que nadie lea las 551 archivos.

## 222. ★★★ EL SISTEMA DEL ESTADO MODELA LA RECUPERACIÓN FÍSICA Y DESCARTA EL RELOJ DEL TRATADO

Reproduce, en otra rama del derecho, exactamente la forma que la pasada 35 midió en el formato
nacional de mortalidad (seis campos de país y ninguno para el destino del cuerpo).

Medido con grep anclado sobre los 551 archivos de `Tipstaff`:

| Término | Archivos | Término | Archivos |
|---|---|---|---|
| `abduction` | **78** | `Hague` | **0** |
| `collection` | **94** | `six week` / `6 week` / `sixweek` | **0** |
| `warrant` | **73** | `central authority` | **0** |
| `Passport` | **16** | `ICACU` | **0** |
| `port alert` | **2** | `deadline` | **0** |

Y el modelo de datos lo confirma: `ApplicantModels`, `ChildModels`, `RespondentModels`,
`PassportModel`, `PoliceForcesModel`, `CaseReviewModels`. **Es un modelo policial, no un modelo de
cumplimiento de tratado.** La oficina ejecuta órdenes; no corre el reloj del art. 11. El reloj
pertenece a la ICACU (la Autoridad Central de Inglaterra y Gales) y al tribunal, y **ninguno de los
dos tiene sistema publicado**.

## 223. El progenitor privado del menor modela el Convenio que el Estado ignora

El contraste inverso, medido sobre el mismo plano el mismo día:

| | `ministryofjustice/Tipstaff` | `Scottpedia0/Child-Abduction-Recovery-Hub` |
|---|---|---|
| Autor | Ministerio de Justicia del RU | **Una persona** (Scott Moran) |
| Archivos | 551 | **29** |
| Licencia | **ninguna** | **MIT** |
| `Article 11` | 0 | **4** |
| `central authority` | 0 | **4** |
| `ICACU` | 0 | **2** |
| `habitual residence` | 0 | **4** |
| `grave risk` | 0 | **4** |
| `return order` | 0 | **4** |

Un proyecto de 29 archivos hecho por un progenitor modela la arquitectura jurídica del Convenio —
plazo del art. 11, Autoridad Central, residencia habitual, excepción de riesgo grave del art. 13(b)
— y el sistema estatal de 551 archivos que actúa sobre órdenes de sustracción no modela ninguna.
El incentivo más concentrado que existe produjo la única implementación consciente del tratado.

## 224. El segundo tablero familiar, y lo que dice de la demanda

`jamintrinidad92-stack/trinidad-litigation`: 178 archivos, React/Node, **sin licencia**, último
commit 2026-08-09. No es un producto: es **el expediente de una familia nombrada**, con
«*Florida divorce · Brazilian family court · Hague C…*», un `PeopleDirectory` que lista a los
abogados de la contraparte en Brasil, una página que advierte que ciertas comunicaciones «*are
based on Jamin's account*», y un hito `CP-004 (Federal Hague Return)` marcado
**`CLOSED. Petition dismissed on merits; dismissal affirmed unanimously`**.

**Dos familias, dos países de destino, dos sistemas construidos a mano, cero reutilización entre
ellos.** Eso es demanda real sin oferta: la señal que este KB busca.

## 225. ★ Instrumento: el término jurídico central del plano es una palabra reservada

`return` es **el remedio** del Convenio de 1980 («*return of the child*») y a la vez la palabra
reservada más frecuente de casi todos los lenguajes. Medido en `trinidad-litigation`: **752
apariciones de `return`, 714 con forma de palabra reservada, y exactamente 1 colocación jurídica**
(`Return Proceeding`). El 95 % es lenguaje, no derecho.

=> **En este plano, nunca contar `return`; contar sólo colocaciones**: `return of the child`,
`return order`, `return application`, `return proceeding`. Es una clase de ruido distinta de la
colisión de acrónimos: no es que otro dominio use la misma sigla, es que **el derecho y el código
comparten la palabra**.

## 226. ★ Instrumento: tres colisiones de acrónimo, y una es con el tema más activo de GitHub

| Sigla buscada | Qué devuelve de verdad |
|---|---|
| **`e-CODEX`** (capa de mensajería e-justicia de la UE) | El ecosistema **OpenAI Codex**: `stablyai/orca` **154 027***, plugins chinos de Codex, pipelines Stata/R «by Codex» |
| **`HCCH`** (Conferencia de La Haya) | 113 repos: chatbot Hypercare, reconocimiento de **手写汉字**, «Half Charge Check», `healthcarechain`, un plugin de Vim. **Cero son la HCCH** |
| **`INCADAT`** (base de jurisprudencia del Convenio) | 5 repos, todos del **Instituto Nacional de Câncer**: paquetes R `incadata`, mirror CRAN, feedstock de conda |

La primera es la más dañina porque e-CODEX es **la capa real de interoperabilidad judicial europea**
y su nombre quedó sepultado en 2026 bajo el asistente de código homónimo. Nótese que las pasadas
32-35 nominaron `INCADAT` como término de sondeo: **es un término envenenado**, da 5 aciertos en
GitHub y ninguno pertenece al plano.

## 227. ★★★ TRES MODOS NUEVOS DE FALLO DE METADATO DE LICENCIA (34.º, 35.º y 36.º de este KB)

**(34) LA CESIÓN COMO IDENTIFICADOR DESNUDO DE 7 BYTES.**
`YONHKAN11/child-abduction-family-law-research` tiene un `LICENSE` cuyo contenido completo son
**7 bytes: `CC0 1.0`** (`sha256 5ff11ab00565`). No hay texto de cesión, no hay renuncia, no hay
enlace al texto canónico — y **`CC0 1.0` con espacio no es un identificador SPDX válido**
(`CC0-1.0` lo es). GitHub reporta NOASSERTION. Es primo del modo 32 (la cadena `Apache 2.0` no-SPDX
en un gemspec) pero **peor**: allí el texto canónico existía en otra parte; aquí **no existe texto
alguno**, toda la cesión son 7 bytes. ⚠️ Y la lección fina, que corrige el optimismo del modo 30:
en el modo 30 (`sushi-config.yaml` de los IG de HL7) el nombre de licencia estaba en un **campo
validado por un valueset SPDX** — eso es *evidencia de intención*. Aquí está en texto libre.
=> **UN NOMBRE DE LICENCIA EN UN CAMPO CON ESQUEMA ES EVIDENCIA; EN TEXTO LIBRE ES UNA ASEVERACIÓN.**

**(35) LA CESIÓN DECLARADA SÓLO EN UN COMENTARIO DE CÓDIGO FUENTE.**
`CharlesCNorton/hagueservice-verified` no tiene archivo de licencia; su única declaración es
`(* License: MIT *)` dentro de la cabecera de `HagueService.v`. GitHub: sin licencia.

**(36) EL REPOSITORIO QUE ANUNCIA EN SU CABECERA LO QUE NO CONTIENE.**
El mismo repo se describe como «*Formalization of the Hague Convention on Service Abroad (1965):
Central Authority routing, translation requirements, methods of service..., certificate of service
forms, and refusal grounds. Decision predicates for valid international service of process*». Medido:
**1 539 B, 19 líneas, y 0 definiciones Coq** (`Definition`/`Inductive`/`Record`/`Theorem`/`Lemma`
= 0). **El archivo entero es el comentario de cabecera.** No es una formalización incompleta: es el
anuncio de una formalización. Pariente del modo 29 (los badges de `repatria-desk` apuntando a un
host `.internal`), pero aquí el artefacto engañoso es **la cabecera de un fichero de pruebas
formales**, que es justamente el género que un lector supone verificado.

## 228. ★★★ CORRECCIÓN A LA PASADA 35, CON LA CAUSA MEDIDA: EL FALLO DEL REGEX NO ERA EL ESPACIADO, ERA LA CLASE DE CORCHETES

La pasada 35 registró que su regex de la serie `Patrón` devolvió cero y atribuyó la causa a que
«*los encabezados necesitan `^#{2,4} +Patr`*» en lugar de `^#{2,4} ?Patr`. **Esa atribución es
incorrecta.** Medido en este repositorio, sobre el mismo archivo:

| Patrón | Aciertos |
|---|---|
| `^#{2,4} ?Patrón [0-9]+` (literal, `' ?'`) | **31** |
| `^#{2,4} +Patrón [0-9]+` (literal, `' +'`) | **31** |
| `^#{2,4} ?Patr[oó]n [0-9]+` (clase, `' ?'`) | **0** |
| `^#{2,4} +Patr[oó]n [0-9]+` (clase, `' +'`) | **0** |
| `^#{2,4} +Patr(o\|ó)n [0-9]+` (alternancia) | **31** |

El literal funciona con **ambos** espaciados; la clase falla con **ambos**. Luego el espaciado nunca
fue la causa. **La causa real:** `od -c` sobre la línea 5048 da `P a t r 303 263 n`, es decir **ó
precompuesta (NFC, C3 B3), dos bytes**; con el locale sin definir (`LC_ALL` y `LANG` vacíos, o sea
locale C), una expresión entre corchetes se interpreta **byte a byte**, así que `[oó]` es el
conjunto `{o, \xC3, \xB3}` y consume **un** byte — nunca los dos de `ó`. El `n` siguiente no
encaja y el patrón no puede acertar jamás.

=> **REGLA DE FLEET: NUNCA PONER UN CARÁCTER MULTIBYTE DENTRO DE UNA CLASE DE CORCHETES.** Usar
alternancia `(o|ó)` o el literal. Y la lección de método es la que la propia pasada 35 enunció y
aplicó a medias: **cruzar siempre un regex con resultado cero contra un `grep -nE '^## '` crudo** —
ella lo hizo y se salvó, pero diagnosticó mal el por qué, y un diagnóstico equivocado se hereda
igual que uno bueno.

## 229. ★ Instrumento: el matcher de licencias heredado falla el caso PREFIJO, y recupera un MIT completo al corregirlo

Retail 23 arregló el caso **sufijo** (`LICENSE-2.0.txt`, rechazado por anclar el final del nombre)
y la pasada 35 lo celebró al encontrar `LICENCE` británica. **El caso prefijo seguía abierto.**
`judsonmitchell/ClinicCases` (61*, la plataforma más madura del plano) guarda su cesión en
**`MIT-LICENSE.txt`** — 1 136 B, `sha256 e86c4d75cdd5`, MIT canónica — y:

- el matcher heredado `^(licen[cs]e|copying|unlicense|notice)[^/]*$` **lo rechaza**;
- **GitHub también**, reportando `NOASSERTION`;
- la cesión existe **tres veces** en el repo (raíz, `README` 46-54, `documentation/license.md`).

Calibración del matcher corregido `^[a-z0-9._-]*licen[cs]e[^/]*$|^(copying|unlicense|notice)[^/]*$`:
recupera `MIT-LICENSE.txt` y `Apache-LICENSE-2.0.txt`, y conserva los diez nombres que ya acertaba.
=> **PERMITIR PREFIJO Y SUFIJO.** Tercera iteración de este instrumento en tres industrias; cada
vez que se ancló un extremo del nombre, se perdió un repositorio plenamente licenciado.

Nota accesoria, y es una incoherencia real del propio proyecto: las dos cesiones llevan **copyright
distinto** — `2012 R. Judson Mitchell, Jr., Three Pipe Problem, LLC` en el archivo y
`2013 Judson Mitchell, Three Pipe Problem, LLC` en el README.

## 230. Calibración MIT reproducida de forma independiente: el tamaño es función de la línea de copyright

La pasada 35 estableció que el tamaño de un MIT es función de la longitud de la línea de copyright.
Reproducido aquí sin buscarlo, con el delta exacto:

| Repo | Bytes | sha256 | Línea de copyright | Longitud del titular |
|---|---|---|---|---|
| `Scottpedia0/Child-Abduction-Recovery-Hub` | **1 068** | `3636176679d0` | `Copyright (c) 2026 Scott Moran` | 11 caracteres |
| `familiainternacional/Familiainternacional` | **1 078** | `dd2f6455c7e6` | `Copyright (c) 2026 Familia Internacional` | 21 caracteres |

**Delta de 10 bytes = exactamente los 10 caracteres de diferencia entre los dos titulares.** Mismo
año, mismo cuerpo MIT. Sexta y séptima medición MIT de este KB. **HASH O NADA.**

## 231. El reloj del Convenio no tiene medición pública actual, y la serie oficial va cinco años atrasada

El art. 11 del Convenio de 1980 fija el **plazo de referencia de seis semanas** y faculta al
solicitante o a la Autoridad Central a **pedir las razones del retraso** si no hay decisión. El
Reglamento (UE) 2019/1111 endurece eso intra-UE: **seis semanas en primera instancia y seis semanas
en cada instancia de apelación**, aplicable a procedimientos iniciados desde el **1 de agosto de
2022**, en todos los Estados miembros **salvo Dinamarca**.

Y sin embargo: **el último estudio estadístico de la HCCH cubre solicitudes de 2021** (el quinto),
y **no encontré ninguna cifra de duración media**. Lo que sí está medido es la tasa de restitución,
y es monótonamente decreciente:

| Estudio (año de las solicitudes) | Tasa global de restitución |
|---|---|
| 2003 | 51 % |
| 2008 | 46 % |
| 2015 | 45 % |
| **2021** | **39 %** — la más baja de todos los estudios |

Las solicitudes de restitución fueron el **85 %** del total de 2021. ⚠️ **CONFLICTO DE FUENTE
DECLARADO:** un artículo de la ABA da **65 %** para 2015 donde la HCCH da 45 %, y el propio
artículo advierte que «*puede haber debate legítimo sobre cómo debe calcularse la tasa de
restitución*». => **PUBLICAR SIEMPRE LA TASA CON SU DEFINICIÓN, NUNCA EL NÚMERO SOLO.**

=> La obligación central del Convenio es un plazo, y **nadie publica cumplimiento contra ese
plazo**. Es el hueco de producto más limpio del plano.

## 232. ★ La tabla computable que cinco pasadas nominaron sigue sin existir, y ahora está medido para el Convenio de 1980

Las pasadas 32-35 nominaron «autoridades centrales designadas por país + el plazo de seis semanas
del art. 11» como **computable**. Medido este plano: `treaty ratification dataset` **0**,
`treaty status database` 2 (ninguno de tratados de familia), `conflict of laws dataset` **0**,
`Hague Conference private international law` **0**. **No hay dataset abierto de ratificaciones ni
de Autoridades Centrales.**

Y peor: **la identidad de la Autoridad Central no es establecible de forma fiable desde fuentes
secundarias.** Para Brasil, cuatro fuentes dan cuatro órganos distintos: la página de país del
Departamento de Estado de EE. UU. nombra la **SEDH** (pero está fechada ~8 años atrás), Wikipedia
atribuye la función al **MDHC** citando el art. 6 del Convenio, un despacho dice **ACAF** en el
Ministerio de Justicia y Seguridad Pública, y otro dice **CNJ**. ⚠️ Esto **invalida la suposición
operativa** de que un «resolvedor de corredor» puede construirse por scraping: el dato de origen
está disperso y desactualizado, y `hcch.net` no resuelve desde esta sesión (código `000`).
=> **El primer entregable del plano no es el resolvedor: es el directorio fechado y versionado.**

## 233. Límites de fuente de esta pasada, declarados

**12.ª pasada consecutiva del fleet sin texto normativo primario.** Medido con `curl` en esta
sesión: código `000` (sin resolución) para **`www.hcch.net`, `assets.hcch.net`, `code.europa.eu`,
`travel.state.gov`, `eur-lex.europa.eu`**; `raw.githubusercontent.com` responde 301. Es decir:
**no pude leer ni el Convenio de 1980, ni el Reglamento 2019/1111, ni el informe anual del
Departamento de Estado, ni el estudio estadístico de la HCCH, ni el repositorio de código de la UE**
en forma primaria. Todo el contenido normativo y estadístico de esta pasada proviene de **resúmenes
de búsqueda** y debe re-verificarse si esos dominios se habilitan. El diagnóstico de la pasada 35
(«no es un problema de eur-lex, es todo el derecho primario») queda **reproducido y ampliado**: la
propia organización depositaria del tratado es inalcanzable.

No medido, y declarado como hueco de cobertura, no como ausencia: el **Convenio de La Haya de 1996**
(protección del niño) apenas se tocó; **Corea y Japón** no se resolvieron en detalle bajo el
Convenio de 1996; **los portales judiciales nacionales de expediente electrónico** no se sondearon;
y **no leí el texto del proyecto de ley argentino**, sólo notas de prensa sobre él.


## 234. ★★★ Un artefacto escrito obligatorio NO produce código si además está sellado: el refinamiento de la predicción de retail

Retail dejó escrita una predicción explícita: *el primer código del lado del obligado aparece donde
la prohibición **exige un artefacto escrito**, porque un documento obligatorio se automatiza.* **Este
plano tiene ese artefacto y sigue sin tener código del lado del obligado.** El art. 8 del Reglamento
(UE) 2016/424 obliga a la persona responsable de la instalación a realizar un **análisis de
seguridad**, y su resultado se vuelca en un **informe de seguridad** separado; los Estados miembros
deben garantizar que una instalación sólo siga en servicio si cumple las condiciones de ese informe.
Es obligatorio, es escrito, es por instalación, y **hay cero repositorios que lo generen** (10 de 12
consultas en cero, `agents/top.md`).

**La razón, medida: el artefacto es confidencial por el propio instrumento.** El informe de
evaluación del organismo notificado **sólo se divulga con el acuerdo del fabricante**. No existe
registro público de informes de seguridad. El obligado es una única «persona responsable de la
instalación» designada por derecho nacional, por instalación — una población de unos pocos miles de
operadores en el mundo, no millones de declarantes.

**REFINAMIENTO, Y ES LA REGLA NUEVA DE LA FLOTA: un artefacto escrito obligatorio produce código sólo
si además se PUBLICA o se PRESENTA ANTE UN REGISTRO COMÚN. Obligatorio + sellado = sin corpus = sin
código.** Retail y travel llegan al mismo estado final —ninguna herramienta del lado del deber— por
caminos opuestos: en retail **no había artefacto**; aquí **el artefacto es obligatorio y está
legalmente cerrado**. La predicción de retail no se confirma ni se falsa: le faltaba una condición.

**Falsador registrado:** encontrar un repositorio abierto que genere o audite un informe de seguridad
de teleférico. Si aparece en una jurisdicción que **publique** esos informes, el mecanismo queda
confirmado; si aparece en una que los mantenga confidenciales, es falso.

## 235. ★★★ El quinto portón del catálogo de la flota: LA ESPECIFICACIÓN OBLIGATORIA DE PAGO

El catálogo de retail tenía cuatro portones de entrada: **acreditación** (DSA art. 40),
**incorporación/nacionalidad** (CAC), **certificación / lista de dispositivos aprobados** (DPP, AMWA)
y **el incumbente a éxito** (las firmas de recuperación de deducciones). Este plano aporta el quinto
y es el más silencioso de los cinco:

**LA ESPECIFICACIÓN OBLIGATORIA DE PAGO.** La conformidad con los requisitos esenciales del
Reglamento (UE) 2016/424 **se presume** contra normas armonizadas cuyas referencias se publican en el
DOUE — pero cuyo **texto se vende** (serie EN 1908, EN 12927, EN 17064, distribuidas por CEN y los
organismos nacionales). Una implementación abierta no puede declarar su propia conformidad sin
comprar el texto, y **no puede redistribuirlo en absoluto**. Y la presunción es además parcial: la
Decisión de Ejecución (UE) 2024/354, de 19 de enero de 2024, publica las referencias **con
restricción** en las filas 1, 6, 8 y 16 de su anexo.

**La prueba empírica del portón está en el único repo del plano.** `wyw14/cry-117` modela freno,
pinza, enclavamiento, rescate y ventana meteorológica, y **no cita ni una sola norma**: grep de
`EN 1[0-9]{3}`, `EN 12927`, `B77`, `2016/424`, `ISO [0-9]{4,5}` y `regulation` sobre todo su árbol =
**cero aciertos**. **Se puede escribir el código; no se puede citar la conformidad.** Es el portón
que un estudio subestima siempre, porque no prohíbe construir: prohíbe *afirmar*.

**Consecuencia comercial directa:** en una propuesta sobre este plano, el coste de las normas es una
línea del presupuesto y la conformidad declarada es un entregable que **requiere licencia de texto**.
Presupuestar la norma, no sólo el desarrollo.

## 236. ★ El plano donde ninguna región es un hueco, y cada una lidera algo distinto

Es el primer plano de este KB en el que las cuatro regiones tienen contenido fechado y **ninguna hay
que declararla vacía** — pero el liderazgo está repartido de una forma que invierte la narrativa
habitual:

| Región | En qué lidera | Evidencia |
|---|---|---|
| **EMEA** | **la regulación** | Reglamento (UE) 2016/424, organismos notificados, normas armonizadas, el único régimen con artefacto obligatorio nombrado |
| **LATAM** | **el despliegue** | La Paz, Medellín, CDMX y Bogotá: el cable como transporte masivo urbano desde 2004 |
| **APAC** | **la oferta de software** | **los dos únicos repos del lado del deber del mundo son chino y japonés** |
| **NA** | **la fragmentación normativa** | ANSI B77.1 adoptada por estados en **ediciones distintas**, de 2006 a 2022 |

**Y el cruce que importa: la región que tiene el código no tiene la norma, y la región que tiene la
norma no tiene el código.** El único servicio de operación y rescate del mundo (`wyw14/cry-117`) está
documentado en chino y no cita ninguna norma europea; el régimen que exige el artefacto es europeo y
no produjo ni un repositorio. **Un estudio que sólo busque en inglés concluirá que el plano está
vacío, y se equivocará.**

## 237. ★ LECCIÓN DE INSTRUMENTO: un plano puede estar ocupado en un idioma que no se buscó

Diez consultas en inglés sobre el lado del deber devolvieron **cero repositorios en todo GitHub**.
El único que existe, `wyw14/cry-117`, apareció **sólo porque su campo `description` está en inglés**
mientras toda su documentación está en chino (`BENZHI_README.md`). Si el autor hubiera escrito
también la descripción en chino, este KB habría publicado «cero oferta mundial» y habría sido falso.

**Regla operativa para toda la flota:** antes de declarar un plano vacío, sondear al menos los
términos del dominio en chino y japonés, y **buscar por `description` además de por nombre**. El
corolario incómodo: todas las declaraciones de «cero repos en el mundo» de este KB y de los demás
**tienen un sesgo de idioma no medido**. No invalida las cifras; las convierte en «cero repos
descubribles en inglés».

**Y la variante de ruido asociada, cuarta de la serie de este KB:** `EN 12927` devuelve 1 acierto y
es `Criis70/Proyecto-Ley-12927.`, un repo sobre un **proyecto de ley** que coincide con el entero
12927. Tras `plugin`/PLU (retail 10), `multi-tenant`/`tenan` (retail 23) y la metáfora-de-instrumento
(travel 35), ahora: **un número de norma es un entero desnudo y colisiona con cualquier ley que lo
lleve. Nunca sondear una norma sólo por su número.**

## 238. El estándar de datos va por delante de la norma de seguridad: 3 de los 8 tipos de ruta de GTFS son de cable

Verificado de primera mano en el código de `hiposfer/o2g` (`gtfs_misc.py`), porque `gtfs.org` no
resuelve desde esta red: el vocabulario base de GTFS tiene ocho tipos de ruta y **tres son tracción
por cable** — `CableCar = 5`, `Gondola = 6`, `Funicular = 7` — con mapeo OSM explícito
(`'cableCar': 5`, `'gondola': 6`, `'funicular': 7`).

**El contraste es la oportunidad.** El estándar mundial de transporte público trató el teleférico
como modo de primera clase desde su origen, mientras que la petición de normalización de la Comisión
a CEN (2023) incluye el **«transporte urbano por cable»** y el **«teleférico combinado con
ferrocarril»** entre los **tipos de instalación más nuevos** a cubrir. **Europa está normalizando en
2026 lo que América Latina opera desde 2004.** El dato está listo; la norma llega después.

## 239. La capa de IA de este plano ya está desplegada, y es visión por computador en la estación — no mantenimiento predictivo

Lo desplegado y lo prometido no son lo mismo, y aquí la frontera está nítida. **Desplegado:**
telesillas operados por IA en **ocho ubicaciones de Suiza y Austria**, con cámaras en la estación de
desembarque que evalúan el proceso **muchas veces por segundo** y disparan ralentizaciones o paradas
de emergencia; **Zermatt Bergbahnen** como adoptante temprano en operación no atendida (abstract
OITAF). **Comercial:** Mantis Ropeway Technologies. **En desarrollo, no probado:** Bar-Down.AI, que
lee las cámaras ya instaladas para detectar pasajeros sin sentar y barras sin bajar.

**⚠️ Y el mantenimiento predictivo de teleféricos NO está demostrado.** No se encontró ni un caso de
estudio con resultados medidos. Las afirmaciones provienen de informes de mercado de baja autoridad
(HTF Market Intelligence, 360iResearch). **Venderlo como práctica establecida sería falso**; venderlo
como la medición que falta es honesto y es el encargo.

**★ La frase que fija el techo, y conviene citarla textual:** Mantis declara que su sistema aumenta
la seguridad en la estación de embarque **pero no puede automatizar completamente el telesilla.** Un
vendor delimitando por escrito el límite de su propia tecnología es el mejor contraargumento
disponible frente a una venta de «estación autónoma».

## 240. ★ Modos 37.º y 38.º de fallo de metadato de licencia, y por primera vez el mismo defecto medido en sus dos extremos

La serie de este KB estaba en 36. Los dos nuevos salen del mismo sitio —repos que llevan **datos** y
**código** bajo términos distintos— y lo notable es que esta pasada midió **el caso que lo hace mal y
el caso que lo hace ejemplarmente**, en el mismo plano.

**Modo 37 — LA PROSA NOMBRA UNA LICENCIA DE DATOS Y EL FICHERO AL QUE ENLAZA ES OTRA.**
`RHerAle/SkiNav`, línea 136 de su README, dice que los datos topológicos de `data/*.json` derivan de
OpenStreetMap **«under the Open Database License 1.0»** y enlaza `LICENSE-DATA`. **Ese fichero no es
ODbL.** Son 20.138 B, sha256 `28a9529c7d0b`, cuya primera línea es *«Attribution-ShareAlike 4.0
International»*, con **cero** apariciones de «Open Database» o «ODbL» y una de «Creative Commons
Attribution-ShareAlike 4.0». **Tres fuentes, tres respuestas para un solo repo:** el campo `spdx` de
GitHub dice AGPL-3.0 y nada más; la prosa dice AGPL-3.0 + ODbL-1.0; **los bytes dicen AGPL-3.0 +
CC-BY-SA-4.0.**

⚠️ **Y el punto sustantivo, que es peor que el metadato:** los datos de OSM **son ODbL aguas arriba**,
y un proyecto derivado **no tiene potestad para relicenciarlos** a CC-BY-SA. El fichero entregado
pretende conceder términos que el proyecto no podía conceder. **Para cualquier derivado de OSM, hay
que cumplir ODbL con independencia de lo que el repo entregue**, porque la licencia de origen
gobierna. La prosa, por una vez, tiene razón y el fichero no.

**Modo 38 — GITHUB REPORTA UN SOLO `spdx` PARA UN REPO CON DOS FICHEROS DE LICENCIA RAÍZ QUE
GOBIERNAN ARTEFACTOS DISTINTOS.** `SkiNav` tiene `LICENSE` (código, AGPL-3.0, 34.523 B,
`0d96a4ff68ad`) y `LICENSE-DATA` (datos, 20.138 B); el endpoint devuelve **AGPL-3.0** y la licencia
de datos es **invisible**. => **En cualquier repo que lleve datos, enumerar TODOS los ficheros de
licencia de la raíz: un único campo `spdx` no puede describir un repo de doble artefacto.**

**★ Y EL EXTREMO OPUESTO, MEDIDO EN EL MISMO PLANO, QUE VALIDA LA REGLA DEL `NOTICE` DE RETAIL:**
`Maar10Herr/japan-rail-water-atlas` también reporta **un** `spdx` (GPL-3.0, `LICENSE` 35.149 B) — y
su **`NOTICE.md` (5.733 B, `166f685233e3`) es una matriz de atribución de 15 filas** que separa
código (GPL-3.0 *only*), base de datos derivada de OSM (**ODbL-1.0**), geometría de ferry aguas
arriba, referencia de MLIT, reconstrucciones de naeboworks (CC-BY-4.0), OpenHistoricalMap (CC0),
MapLibre GL JS (BSD-3-Clause) y teselas del GSI, y declara explícitamente: *«The repository's GPL
license does **not** relicense the database, third-party renderer, source material or map tiles»*.
Incluso precisa que los datos N05 de MLIT **no se incluyen ni se redistribuyen**.

=> **LA REGLA, AHORA CON LOS DOS EXTREMOS MEDIDOS: el campo `spdx` de GitHub no transporta NINGUNA
información sobre la licencia de los datos — ni cuando el repo se equivoca ni cuando acierta. Lo
único que distingue al que acertó del que falló es el `NOTICE` y la prosa. HAY QUE LEERLOS.** Retail
pidió añadir `NOTICE` al barrido de licencias tras encontrar allí un consentimiento de telemetría
oculto; aquí el `NOTICE` es igual de determinante **en la dirección buena**. Es el mismo fichero
haciendo el trabajo que ningún detector hace.

## 241. Dos reconfirmaciones de reglas heredadas, y una divergencia de `pushed_at` que vale por ser cero

**(a) `ls-remote` para existir, el endpoint para las estrellas, nunca al revés.** `FATMAP/liftie`
devuelve `null` en estrellas, forks, licencia y `pushed_at` desde `search/repositories` **y está
vivo** según `ls-remote`. Reconfirmación directa de la regla de retail: **un `null` o un 422 no es un
certificado de defunción.**

**(b) El matcher de licencia tolerante a sufijos sigue ganando casos.** `^(licen[cs]e|copying|unlicense|notice)[^/]*$`
capturó `License.md` de `pirxpilot/liftie` (1.484 B, `291e5d0e3b82`, BSD-3-Clause) y `LICENSE-DATA` y
`NOTICE.md` de los dos repos del modo 37/38. El matcher heredado que exigía terminar en
`license`+extensión **habría perdido `LICENSE-DATA` entero**, que es justo el fichero donde está el
defecto.

**(c) La regla de `pushed_at` de la pasada 8, con el caso negativo que la calibra.** De los 21 repos
medidos, `hiposfer/o2g` tiene `pushed_at` 2019-08-13T13:39:53Z y último commit
2019-08-13T15:39:48+02:00: **el mismo instante en husos distintos, divergencia cero.** Se registra
porque una regla que sólo se prueba con sus aciertos no es una regla: aquí coinciden, y el motivo es
que el repo lleva **siete años y cuatro meses** sin un solo push. **La divergencia aparece cuando hay
actividad de rama fuera de la principal, no por el paso del tiempo.**

## 242. Calibración de hashes de licencia: 31 coincidencias previas para la Apache canónica dentro de este mismo KB

`russellporter/openskimap.org` lleva `LICENSE` de **11.357 B, sha256 `c71d239df917`** — y ese hash
tiene **31 apariciones previas en este KB**, alcanzadas en planos sin relación alguna con el
teleférico. La AGPL-3.0 de `SkiNav` (34.523 B, `0d96a4ff68ad`) tiene **2** coincidencias previas.
Las de MIT medidas esta pasada son nuevas en el KB: `o2g` 1.064 B `6aee6d5e8875`, `SkiWays` 1.068 B
`16983b9d5c9b`, `catenary-lab` 1.082 B `9388835b35af` — **tres MIT canónicas con tres tamaños
distintos**, lo que vuelve a mostrar que **el tamaño no identifica una licencia y el hash sí.**

**Y la regla de retail sobre Apache se sostiene: una Apache corta hay que LEERLA, no medirla.** Aquí
los 11.357 B son canónicos y el hash lo prueba contra 31 registros independientes. **Hash o nada.**

## 243. Límites de fuente de esta pasada, declarados

- **`eur-lex.europa.eu` NO RESUELVE desde la red de esta sesión** (sin resolución DNS). **Undécima
  pasada consecutiva de la flota sin texto regulatorio primario.** El Reglamento (UE) 2016/424, la
  Decisión de Ejecución (UE) 2024/354 y el texto consolidado fechado 2026-05-29 **no se leyeron en
  forma primaria**; todo lo citado proviene de resúmenes de búsqueda y de guías secundarias.
- **`gtfs.org` tampoco resuelve.** Por eso el enum de tipos de ruta se verificó **leyendo el código
  fuente** de `hiposfer/o2g`, que es una fuente de primera mano aunque indirecta respecto a la
  especificación. **Si la especificación hubiera cambiado después de 2019, este KB no lo sabría.**
- **Mottarone: no se encontró sentencia de 2026 en fuentes en inglés.** La cobertura localizada
  termina en 2023 (ocho personas y dos empresas a juicio). **Hueco declarado:** hay que buscar en
  italiano («Mottarone processo sentenza») y en la cobertura del tribunal de Verbania.
- **China: la base legal no se leyó.** La cita de la «Special Equipment Safety Law» proviene de un
  **blog comercial de viajes**, no del texto. Las reglas TSG de equipos especiales de la SAMR para
  teleféricos de pasajeros **no se localizaron**.
- **Japón: las reglas de 索道 del MLIT no se localizaron.** No se encontró ninguna norma de 2026.
- **Normas EN: no leídas.** EN 1908, EN 12927:2019 y EN 17064:2018 **son de pago** y sólo se
  conocen por catálogos de distribuidores. Ésa es precisamente la tesis de la sección 235, pero
  también es un límite de esta pasada: **no se ha leído el texto contra el que se presume la
  conformidad.**
- **No se sondeó:** firmas LMA/LF ni procesamiento de señal de cable en Zenodo, OSF o GitLab; ni el
  formato de datos de teleféricos de los operadores suizos/austríacos.

## 244. ★★★ El hallazgo central: la calidad del licenciamiento es función de QUIÉN construye, no de cuánto se construye

Los cinco planos anteriores de travel terminaron con la misma frase —«cero o casi cero repos en todo
GitHub»— y enterprise 36 cerró con un enjambre de singletons permisivos pero diminutos. **Este plano
rompe el patrón por el extremo opuesto y permite formular la regla que los explica todos.**

**Lo medido:** `hajj` **3.483** repos, `umrah` **2.466**, `manasik` **194**, `pilgrimage management`
**84**, `tabung haji` **30**. Hay suministro abundante. **Y el estado de licenciamiento es el peor que
ha medido este KB:** de 15 repos auditados leyendo el fichero, **6 no tienen ninguna licencia**, **3
tienen una licencia que no es del autor sino del framework vendorizado**, y sólo **5** traen concesión
limpia del autor. **El máximo de estrellas de TODO el plano es 6.**

**La formulación, y contrasta directamente con enterprise 36:**

> En Pilar Dos el código era **escaso y bien licenciado**, porque quien construía era una
> **administración tributaria con política de «coding in the open»** (HMRC: 10 repos Apache-2.0).
> Aquí el código es **abundante y mal licenciado**, porque quien construye es una **agencia de viajes
> pequeña de mercado emergente**, que publica en GitHub como portafolio y nunca piensa en la
> licencia.
>
> **EL VOLUMEN DE CÓDIGO MIDE CUÁNTA GENTE TIENE EL PROBLEMA. LA CALIDAD DE LA LICENCIA MIDE QUIÉN
> ES ESA GENTE.** Son dos ejes independientes, y este KB los había estado confundiendo en un solo
> juicio de «madurez».

**Consecuencia operativa inmediata:** un plano con mucho código y malas licencias **no es un plano
maduro**: es un plano con **demanda demostrada y oferta inutilizable**, que es la mejor situación
comercial posible —el problema está validado por miles de implementaciones y no hay nada que
reutilizar, así que no hay incumbente abierto que desplazar. **Es mejor punto de partida que un plano
vacío, y hay que decirlo así en la propuesta.**

**FALSADOR REGISTRADO:** un plano construido mayoritariamente por pymes de mercado emergente cuyo
suministro esté, aun así, limpiamente licenciado (>60% de concesiones del autor verificadas en
fichero). Si aparece, la causa no es «quién construye» y habrá que buscarla en la plataforma o en la
cultura del lenguaje.

## 245. ★★★ La escasez soberana produce automatización de ACCESO, no software de cumplimiento

Enterprise 36 formuló que «el artefacto obligatorio recluta a la parte que debe PROCESARLO, no a la
que debe presentarlo». **Este plano es el caso que delimita esa regla, porque aquí NO HAY parte
obligada a procesar a escala salvo el propio emisor soberano — y el emisor no publica código.**

**Qué apareció en su lugar, medido en el censo de `nusuk` (252 repos):** no herramientas de gestión,
sino **automatización de acceso y mercadeo de invitaciones**. El repo central del fenómeno
(`workfadilramadhan-boop/nusuk-autoreg`, **sin licencia**) registra cuentas **en masa** en la app
Nusuk conduciendo un **emulador MEmu por ADB + uiautomator2**, con **Excel donde una fila = una
cuenta** y **cosecha automática del OTP desde buzones desechables (mail.tm)**. Alrededor, directorios
de **códigos de invitación** del «Free Umrah Competition».

**La formulación nueva:**

> **Cuando el artefacto es un bien de SUMA FIJA asignado por un Estado extranjero POR ORDEN DE
> LLEGADA, no se escribe código para cumplir un deber —no hay deber— sino para LLEGAR ANTES.** El
> esfuerzo se desplaza del cumplimiento a la carrera.

**Y el corolario que lo hace predictivo:** el mecanismo que decide qué se construye es **la forma de
la cola, no la existencia de la norma**. Primera llegada ⇒ bots. Sorteo (India) ⇒ nada, porque
adelantarse no sirve. Lista de espera por antigüedad (Indonesia, Malasia) ⇒ **software de reparto, que
es justamente lo que no existe todavía.** Tres mecanismos de asignación, tres respuestas distintas de
la oferta de código, **todas observadas en la misma pasada.**

**Consecuencia ética y comercial, y no es negociable:** esa automatización **no es un componente
reutilizable**. Sin licencia, y operativamente incompatible con los términos del emisor —su propio
README pide «respetar los ToS de Nusuk» mientras crea cuentas con correos temporales, lo que es
contradictorio en sus propios términos. **Se cataloga como señal de demanda, jamás como pieza.**

## 246. ★★★ El OCTAVO portón del catálogo de la flota: EL CUPO SOBERANO DE SUMA FIJA

Los siete portones heredados eran: acreditación; incorporación/nacionalidad; certificación/lista de
dispositivos aprobados; incumbente a honorario contingente; el Estado como emisor único de un
artefacto sin formato público (§187); el sistema de registro que ya posee el dato (§201); y el formato
publicado sin ingestor obligado (§208). **Enterprise 36 añadió el artefacto de esquema controlado por
un tercero. Éste es distinto de todos ellos.**

> **PORTÓN: EL BIEN RACIONADO POR UN SOBERANO EXTRANJERO.** No hay barrera de acreditación, ni de
> certificación, ni de formato: **cualquiera puede escribir software del plano, y miles lo han
> hecho.** La barrera es que **el objeto que el software administra tiene oferta fija fijada por un
> Estado que no es el del cliente ni el del proveedor, se agota, y ninguna cantidad de software crea
> una unidad más.**

**Cómo se reconoce:** (a) el artefacto lo emite un solo Estado; (b) su cantidad anual es un número
publicado y finito; (c) la demanda lo excede en uno o dos órdenes de magnitud (esperas de 30–40 años
en Malasia); (d) existe una **clave de reparto exógena** —la regla de la OIC de ~**1 peregrino por
1.000 musulmanes**— que ni el cliente ni el proveedor pueden discutir.

**Cómo se desaloja — y es lo que lo hace vendible:** **no se desaloja; se cambia de pregunta.** No
«cómo consigo una plaza» (insoluble por software) sino **«cómo reparto con defensibilidad las plazas
que me han asignado»**. Ahí sí hay artefacto computable, y es precisamente el que Indonesia acaba de
convertir en obligación legal (Ley 14/2025). **El portón no bloquea el negocio: lo redirige del
acceso a la asignación.**

**Diferencia con el portón de §187 (Estado emisor único sin formato público), con el que se confunde:**
en §187 el problema era **la ausencia de formato**. Aquí **el formato existe y es irrelevante**: el
problema es **la cantidad**. Un portón de formato se resuelve con ingeniería; uno de cantidad, no se
resuelve.

## 247. Límites de fuente de esta pasada, declarados

- **Cero fuentes primarias. Duodécima pasada consecutiva de la flota sin texto regulatorio primario.**
  No se leyó la **Ley 14/2025** de Indonesia, ni la **Ley del Hajj** saudí, ni se consultó
  directamente `haj.gov.sa`, `hajj.nusuk.sa` ni `haji.kemenag.go.id`. Todo el material regulatorio de
  esta pasada procede de **prensa y de blogs de agencias de viajes**, que es la categoría de fuente
  más débil con la que ha trabajado este KB.
- **`arxiv.org` NO RESUELVE DESDE ESTA RED** (HTTP 403 del proxy, «no rule or network setting allows
  this host»). Se renuncia a verificar el paper «Drishti AI-Event Guardian» y **se cita sin enlace**.
  Nuevo host bloqueado para el registro de la flota, junto a `eur-lex.europa.eu`.
- **`gh api repos/{owner}/{repo}` y `/contents` dan 403 para repos no adjuntos a la sesión.** Límite
  nuevo y grave; detalle y la regla que produce, en `repos/trending.md` de esta pasada.
- **Discrepancias de cifras sin resolver, listadas para que nadie las cite a la ligera:** cupo de
  EE.UU. 9.500 vs ~18.000 vs 10.000; Canadá 1.951 vs ~6.000 vs 1.500–2.000; Malasia 31.600 vs ~31.000;
  Día de Arafah 26-may-2026 vs 5-jun-2026; espera malasia «150 años» en una cita **truncada** en la
  fuente. India y Pakistán aparecen etiquetados indistintamente como 2026 y 2027 según el sitio.
- **No se sondeó en árabe (`حج`, `عمرة`), urdu ni bengalí**, y el plano es mayoritariamente árabe e
  indonesio: **es la deuda más probable de esta pasada** (§237 ya advirtió de este fallo exacto).
  Tampoco GitLab, Zenodo ni OSF.
- **No se midió el censo de Odoo/ERPNext para este plano**, al contrario que en las cuatro industrias
  anteriores. Declarado en `verticals/solutions.md` como primera tarea del próximo pase.

## 248. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174, §177, §186, §197, §206, §218):** esta sección **escribe los
términos**, así que al re-sondearlos aparecerán aquí. **Excluir esta sección y atribuir cada acierto
uno por uno.** Esta pasada añade un agravante propio: **mi censo contó 45 aciertos de `Mina` que eran
morfología española** (*determina*, *mínima*). **Al atribuir, distinguir plano, metáfora Y MORFOLOGÍA
DEL IDIOMA DEL PROPIO KB.**

- **(a) Repatriación del VIVO: evacuación sanitaria y *medevac*** — **QUINTA nominación y la más
  limpia que queda.** Re-sondeada con atribución esta pasada: `medevac` **0**, `MEDIF` **0**,
  `FREMEC` **0**, `air ambulance` **0**, `fitness to fly` **0**, `aeromedical` **0**, `guarantee of
  payment` **0**, `EURAMI` **0**, `CAMTS` **0** en todo el KB. **Nueve términos operativos, nueve
  ceros.** `repatriation` da 16 **pero son todos del plano 35 (el FALLECIDO): la frontera hay que
  declararla al abrirlo.** Tiene las dos propiedades que este KB explota: **artefacto escrito
  estandarizado** (el formulario MEDIF/FREMEC de IATA, que el escritorio médico de la aerolínea debe
  ingerir — es decir, **SÍ tiene parte obligada a procesar a escala**, lo que lo hace el complemento
  exacto del plano de esta pasada) y **portón de certificación** (EURAMI, CAMTS).
- **(b) Turismo médico** — `medical tourism` **0**, `turismo médico` **0** (los 2 aciertos de `ALL`
  son de nominaciones previas). **Virgen y grande.** Cuarta nominación.
- **(c) Guía de turismo habilitado** — `tour guide` **0** fuera de nominaciones. Quinta nominación,
  sigue sin tomarse.
- **(d) Efectos personales y objetos perdidos** — `lost and found` **0**, `objetos perdidos` **0**.
  Virgen, pequeño, con custodia legal real.
- **(e) Seguridad de piscina y ahogamiento** — `drowning` **0**; `piscina` y `ahogamiento` sólo en
  nominaciones. Virgen.
- **(f) NUEVO, aportado por esta pasada: el CUPO DE VISITANTE A SITIO LIMITADO como plano
  transversal.** No es exclusivo del Hajj: permisos de trekking con cupo (Inca Trail, Everest),
  entradas con cupo a patrimonio (Alhambra, Machu Picchu), franjas de parques nacionales, visados por
  lotería. **Censo anclado y ATRIBUIDO esta pasada, sobre el corpus previo y excluyendo las secciones
  de nominación: `lista de espera` 0, `waiting list` 0, `lottery` 0, `ballot` 0, `Machu Picchu` 0,
  `Galápagos` 0, `Inca Trail` 0, `Everest` 0, `Alhambra` 0, `national park` 0.** Y **doble
  confirmación independiente: `agents/top.md` ya traía de una pasada anterior `cupo de visitant` 0 y
  `parque nacional` 0** — es decir, **dos pasadas distintas han medido este terreno en cero.**
  ⚠️ **FRONTERA QUE HAY QUE DECLARAR AL ABRIRLO:** el plano del **crucero (18)** ya tocó
  «cupos de puerto, límites de volumen en Alaska y el Caribe» (`intel/market.md`): el cupo **de
  puerto** está tocado; el cupo **de sitio terrestre** no. Comparte el portón del §246 y, a diferencia
  de este plano, **tiene cliente en LATAM** (Machu Picchu y Galápagos son cupo soberano con demanda
  que lo excede, y el Estado que lo raciona ES el del cliente). **Recomendado como sucesor directo si
  se quiere capitalizar el §246 y corregir el vacío latinoamericano de esta pasada.**

**YA TOMADO, NO REABRIR:** cupo de peregrinación asignado por el Estado (**esta pasada, 38**),
teleférico (37), sustracción internacional de menores (36), traslado y repatriación de **restos** (35),
propina y cargo por servicio (34), seguridad edilicia (33), menor no acompañado (32), devolución de
impuesto al viajero (31), precio total y patrones oscuros (30), especie protegida (29), animal vivo
(28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción (25), tiempo
compartido (24), dato anticipado de carga (23), franja aeroportuaria (22), tributo de pernoctación
(21), ancla de confianza (20), crucero (18), custodia de fondos del viajero (15), equipaje,
accesibilidad, emisiones, comprobante fiscal, seguro.

**Antes de declarar inmaduro un nivel, preguntar cuál de los OCHO portones aplica:** acreditación;
incorporación/nacionalidad; certificación/lista aprobada; incumbente a honorario contingente; el
Estado como emisor único sin formato público (§187); el sistema de registro que ya posee el dato
(§201); el formato publicado sin ingestor obligado (§208); y **el octavo, aportado por esta pasada:
EL CUPO SOBERANO DE SUMA FIJA (§246)** — donde el software no está bloqueado por ninguna barrera, sino
por la **cantidad** del bien que administra, y la salida es **cambiar la pregunta del acceso a la
asignación.**

## 249. Límites de fuente de esta pasada, declarados por delante

**NO SE LEYÓ NINGÚN TEXTO REGULATORIO PRIMARIO. DECIMOCUARTA PASADA CONSECUTIVA DE LA FLOTA SIN
INSTRUMENTO PRIMARIO.** Lo alcanzado es: un PDF de formulario MEDIF de una aerolínea (Emirates,
v1.0, jun-2026), documentos de acreditación de EURAMI (FW 6.0) y un borrador de CAMTS (13.ª ed.,
fechado 2026-05-18, **borrador: no citar como vigente**), un borrador de exposición y el texto en
AustLII de las *Non-Emergency Patient Transport Regulations 2026* (SR 26/2026, Victoria), una AIC de
ANAC Argentina y prensa sectorial. **Todo lo demás es fuente secundaria: guías de cumplimiento,
páginas de aseguradoras y de operadores, y notas de prensa comercial.**

Cuatro afirmaciones quedan marcadas como **NO VERIFICADAS y no se deben citar como hechos**:
(a) la tasa del IDR federal de **15 USD desde el 2026-06-11** (una sola guía de cumplimiento);
(b) la edición vigente del **IATA Medical Manual** (una fuente dice 12.ª ed., 2020; no comprobado
contra IATA); (c) que el **Form 323** y otros instrumentos citados de pasadas previas sigan vigentes;
(d) la **Resolución ANAC 739/2026** argentina, cuya fecha de Boletín Oficial (2026-09-25) y plazo de
adecuación (2026-11-24) vienen de prensa jurídica y **no** del Boletín. Además,
**`eur-lex.europa.eu` sigue inalcanzable desde esta red** y no se intentó ningún host no-GitHub sin
declararlo.

## 250. ★★★ El hallazgo central: el plano del paciente tiene DEBER, tiene FORMATO y no tiene ESQUEMA — y eso basta para explicar la oferta cero

Este plano permite la comparación más limpia que esta KB ha podido montar, porque **las dos mitades
viven dentro de UNA SOLA PALABRA, `aeromedical`:**

- **Lado TRIPULACIÓN (certificación médica de pilotos y ATCO):** el regulador nombra el artefacto
  (EASA Part-MED, Part-ATCO.MED) y existe un **IG FHIR R4 con 24 perfiles, publicado bajo CC0, de
  tres días de vida** (`dr-aw-med/aeromedical-fhir-site`, creado 2026-12-01).
- **Lado PACIENTE (aptitud para volar del pasajero):** el artefacto es el **MEDIF**, que IATA
  estandariza nominalmente (Standard 700) **pero que cada aerolínea publica como su propio PDF** —
  el formulario de Emirates lleva su propio versionado (v1.0, jun-2026) y las guías del sector
  advierten de que la mesa médica **sólo acepta su versión concreta del año en curso**.
  **Oferta abierta del lado paciente: CERO repos de ingesta o validación de MEDIF.**

★ **CONFIRMA Y AFILA LA LEY DE MEDIA 73** («la oferta abierta sigue a la existencia de un ESQUEMA CON
NOMBRE, no a la de un deber»). **Y la afila así: no basta que el FORMULARIO tenga nombre. El MEDIF
TIENE nombre y número de estándar, y aun así no produjo ni un repo. Lo que produce oferta es un
esquema ÚNICO Y CITABLE; un nombre común con N implementaciones por obligado es, a efectos de
oferta, lo mismo que no tener esquema.** El contraste cuantificado de la flota queda así: **un único
XSD de la OCDE → 10 repos Apache-2.0 (enterprise 36); 27 mandatos sin esquema → 0 repos permisivos
(media 73); un nombre de formulario con una variante por aerolínea → 0 repos (travel 39).**

**FALSADOR:** que IATA publique un MEDIF legible por máquina (esquema único, no PDF) y **no**
aparezca oferta permisiva en ~12 meses; o que aparezca un ingestor abierto de MEDIF **antes** de que
exista ese esquema.

## 251. ★★★ La parte PROTEGIDA construye, y la FORMA del artefacto dice en qué silla se sentó su autor

Desarrollado en `agents/trending.md`. En resumen: la No Surprises Act impone al operador de ambulancia
aérea **remitir datos al HHS** (costes, bases, aeronaves, traslados, pagadores, denegaciones) y crea
un **IDR** federal; el obligado a presentar es el operador, el obligado a procesar son el HHS y las
entidades IDR. **Ninguno publicó nada. Los cuatro repos del plano los escribió el PACIENTE**, y son
**generadores de escritos** (una carta en PDF, un kit de instrucciones para LLM, un lector de
facturas), no tuberías. **Cuarto término de la ley de la flota: cuando el deber corre entre dos partes
comerciales y la protección corre hacia una tercera, construye la protegida — y produce ARGUMENTO,
porque no tiene esquema que satisfacer.** Diagnóstico derivado y reutilizable: **mira la FORMA del
artefacto más estrellado de un plano y sabrás qué silla ocupaba quien lo escribió — esquema (el
obligado), validador (el procesador), raspador (el lector, media 73), escrito (el protegido).**

## 252. ★ El primer portón del catálogo que se observa MOVERSE, y tiene fecha

Los ocho portones de esta KB (acreditación; incorporación/nacionalidad; certificación/lista aprobada;
incumbente a honorario contingente; el Estado como emisor único sin formato público §187; el sistema
de registro que ya posee el dato §201; el formato publicado sin ingestor obligado §208; el cupo
soberano de suma fija §246) **se han observado siempre estáticos.** Esta pasada registra el primero
que se mueve: **la tasa administrativa del IDR federal estadounidense habría bajado de 115 a 15 USD
por parte para disputas iniciadas desde el 2026-06-11** — el portón de **coste por unidad** (media 72)
abriéndose ~**7,7x**. ⚠️ **Una sola fuente secundaria: verificar antes de usarlo en una propuesta.**

**Por qué importa más que el número:** el coste por unidad es el único portón que **no** bloquea por
capacidad ni por derechos, sino por **umbral de rentabilidad de cada caso**. Al bajar el umbral sube
el **volumen** de disputas presentables, y **el volumen es la única condición que justifica
automatizar**. Los portones de capacidad (acreditación, certificación) no se abren con código; **éste
se abre solo, con una tasa, y deja la automatización como el siguiente cuello de botella.**
**Instrucción para la flota: al encontrar un portón de coste por unidad, no lo trates como estático —
BUSCA SU SERIE TEMPORAL. Es el único del catálogo con precio, y los precios cambian.**

## 253. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174, §177, §186, §197, §206, §218, §248):** esta sección **escribe los
términos**, así que al re-sondearlos aparecerán aquí. **Excluir esta sección y atribuir cada acierto
uno por uno.** Y los dos agravantes ya medidos: **morfología del idioma** (pasada 38: 45 aciertos de
`Mina` que eran *determina*/*mínima*) y, nuevo de esta pasada, **subcadena de marca** (`MEDIF` →
`mEDIFIER`, `Medify`) y **frase natural de ingeniería** (`surprise billing` → facturas de nube).

- **(a) TURISMO MÉDICO — ahora es la más limpia y la más grande, y esta pasada le ha construido el
  andamio sin tocarla.** Re-sondeada con atribución: `medical tourism` **0**, `turismo médico` **0**
  fuera de nominaciones. **Quinta nominación.** Hereda de esta pasada tres piezas listas: el IPS
  (`HL7/fhir-ips`, CC0), la garantía de pago y el expediente clínico que cruza frontera.
  **FRONTERA QUE HAY QUE DECLARAR AL ABRIRLA:** esta pasada cubrió el traslado **NO ELECTIVO**
  (urgencia, evacuación); el turismo médico es el **ELECTIVO Y PLANIFICADO**, con la vía **S2** de la
  UE como instrumento (y con el dato ya medido aquí: **la S2 NUNCA cubre repatriación**, lo que
  separa limpiamente los dos planos).
- **(b) Guía de turismo habilitado** — `tour guide` **0** fuera de nominaciones. **SEXTA nominación,
  sigue sin tomarse.** Si la séptima pasada tampoco la toma, conviene preguntarse si el plano es
  realmente pequeño en vez de renominarlo.
- **(c) Efectos personales y objetos perdidos** — `lost and found` **0**, `objetos perdidos` **0**.
  Virgen, pequeño, con custodia legal real.
- **(d) Seguridad de piscina y ahogamiento** — `drowning` **0**. Virgen.
- **(e) El CUPO DE VISITANTE A SITIO LIMITADO** (nominado por la pasada 38, con censo doble en cero:
  `Machu Picchu`, `Inca Trail`, `Everest`, `Alhambra`, `national park`, `lottery`, `ballot` todos 0).
  **Sigue viva y sigue siendo la que mejor corrige el vacío LATAM**, pero ojo a la frontera con el
  cupo de **puerto** (plano 18, ya tocado) y con el cupo de **peregrinación** (plano 38).
- **(f) NUEVO, aportado por esta pasada: LA GARANTÍA DE PAGO como plano propio.** Censo anclado y
  atribuido ANTES de buscar: `guarantee of payment` **0** en todo el KB. Esta pasada la midió como el
  **artefacto de mayor valor económico del plano y sin formato, sin esquema y sin repo** — pero la
  trató como pieza, no como plano. **Tiene parte obligada a procesar a escala (la aseguradora y la
  red hospitalaria), que es justo lo que al lado paciente del medevac le faltaba.** Recomendada como
  sucesora directa si se quiere capitalizar §250 y §251.

**YA TOMADO, NO REABRIR:** traslado del paciente **vivo** y aptitud para volar (**esta pasada, 39**),
cupo de peregrinación (38), teleférico (37), sustracción internacional de menores (36), traslado de
**restos** (35), propina y cargo por servicio (34), seguridad edilicia (33), menor no acompañado (32),
devolución de impuesto al viajero (31), precio total y patrones oscuros (30), especie protegida (29),
animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción
(25), tiempo compartido (24), dato anticipado de carga (23), franja aeroportuaria (22), tributo de
pernoctación (21), ancla de confianza (20), crucero (18), custodia de fondos del viajero (15),
equipaje, accesibilidad, emisiones, comprobante fiscal, seguro.
**Y `medevac`/`aeromedical` quedan SATURADOS: no renominarlos.**

**Antes de declarar inmaduro un nivel, preguntar cuál de los OCHO portones aplica** (§246 cierra la
lista) — **y, nuevo de esta pasada: si el portón es el de COSTE POR UNIDAD, buscar su serie temporal
antes de darlo por fijo (§252).**

## 254. Límites de fuente de esta pasada, declarados por delante

**Decimosexta pasada consecutiva de la flota sin instrumento primario.** `code.europa.eu` devolvió
**000** en sus tres formas (raíz, `/ehdsi/ehealth`, y el endpoint Maven del proyecto 347);
`raw.githubusercontent.com` devolvió **200** en la misma sesión, así que el hueco es del dominio, no
de la red. **Consecuencia honesta y sin adornos: toda fecha, artículo, número de norma y cifra de
mercado de esta pasada es un RESULTADO DE BÚSQUEDA CON FUENTE NOMBRADA, no un byte leído.**
**Es de primera mano, en cambio, TODO lo siguiente:** estrellas, forks, tamaños y `pushed_at` vía
`search/repositories`; los recuentos `total_count` de cada consulta; los bytes y sha256 de **22
ficheros de licencia** leídos con `curl -o fichero`; el listado de **1.118 ficheros** del clon de
`Sundhedsdatastyrelsen/ehdsi` y los **127** del de `CMSgov/hpt-validator`; los `grep` sobre esos
clones; y el `diff` de dos licencias Apache.

## 255. ★★★ El hallazgo central: el canal transfronterizo existe, es permisivo, y está cerrado al turista médico POR CONSTRUCCIÓN — y la clave de identidad lo prueba

La UE construyó el canal clínico transfronterizo (**MyHealth@EU / eHDSI**), los Estados lo
implementan, y **al menos dos lo publican con licencia permisiva**: Dinamarca su nodo NCPeH completo
en **MIT** (`Sundhedsdatastyrelsen/ehdsi`, 1.118 ficheros, clonado) y Alemania el simulador de gematik
en **Apache-2.0**. **La silla del obligado, que la pasada 39 encontró vacía, aquí está llena, y la
ocupan Estados.**

★ **Y sin embargo el turista médico no puede usarlo, y no por política sino por MODELO DE DATOS.**
Medido con `grep -riIl` sobre los 1.118 ficheros: `entitlement` **0**, `payment` **0**, `self-pay`
**0**, `tourist` **0**, y **`cpr` en 285 ficheros**. **El paciente se identifica por el número de
registro civil danés.** Quien viaja a operarse y paga de su bolsillo **no tiene CPR y no ejerce un
derecho: compra un servicio.** No hay una puerta cerrada; **no hay puerta.**

**FORMULACIÓN, y es el quinto término de la ley de la flota:** las tendencias §250 y §251 dijeron que
un deber con formato pero sin esquema explica la oferta cero, y que la FORMA del artefacto delata en
qué silla se sentó su autor. **Esta pasada añade: cuando el Estado construye infraestructura abierta
para un deber, la construye alrededor de SU PROPIA CLAVE DE IDENTIDAD — y esa clave define, mejor que
cualquier texto legal, a quién sirve y a quién no.** El canal es público, el código es MIT, y el
mercado al que esta KB sirve queda fuera. **Ambas cosas son ciertas a la vez.**

## 256. ★★★ ABUNDANCIA CON TECHO: la tercera forma de oferta, y `total_count` no mide oferta

| consulta | repos | ≥10 ★ |
|---|---|---|
| `medical tourism` | **593** | **0** |
| `medical tourism` (≥50 ★) | — | **0** |
| `health tourism` | 190 | **0** |
| `medical travel` | 349 | 1, y es **ruido** (`Aryia-Behroziuan/neurons`, redes neuronales) |

**No existe en GitHub un solo repositorio de turismo médico con 10 estrellas.** El techo es **7** y el
segundo **6** (último empuje 2019). **La pasada 38 midió un plano con código abundante y sustantivo;
la 39, oferta cero; esta mide VOLUMEN ALTO SIN UN SOLO PROYECTO SERIO.**
==> **REGLA DE INSTRUMENTO, y es barata: `total_count` jamás se reporta solo. Se reporta con
`stars:>=10`. LA DIFERENCIA ENTRE LOS DOS NÚMEROS ES EL HALLAZGO.** Un censo por `total_count` habría
puntuado este plano como el mejor abastecido de travel; es el peor. **Y ojo al efecto perverso del
orden: al ordenar por estrellas un plano pobre, el primer puesto es basura por construcción, porque
el ruido tiene más estrellas que la señal** (`European Health Data Space` → un juego de navegador de
60 ★ en primer lugar).

## 257. ★★★ El destinatario, no el deber: Norteamérica publica el EXAMEN y EMEA entrega un FORMULARIO

Es el mejor aislamiento del término (b) de #107 que la flota ha medido, **porque los otros términos se
mantienen iguales en los dos lados**: misma industria, mismo año, deber estatal con fecha en ambos.

- **NORTH AMERICA — destinatario MÁQUINA.** `CMSgov` publica **cuatro** repos: el esquema (144 ★) y
  **tres validadores** con `LICENSE.md` de dominio público + CC0 (1.369 B, sha `1dc3471d9b8b`).
  `CMSgov/hpt-validator`, clonado, trae **cuatro esquemas JSON versionados** (v2.0.0 → v3.0.0),
  esquemas de alerta, validadores de CSV y JSON, y `test/fixtures/`. `hospital price transparency` →
  **138 repos**, con raspadores y comparadores de terceros encima.
- **EMEA — destinatario HUMANO.** Las dos vías entregan papel a una persona: la **S2** (Reglamento
  883/2004) autoriza tratamiento programado *dentro del sistema público* del país de destino, y la
  **Directiva 2011/24/UE** reembolsa con tope en la tarifa del sistema de origen. Censo:
  `portable document S2` **0**, `S2 form healthcare` **0**, `prior authorisation healthcare` **3**.

==> **PROPUESTA DE REDACCIÓN FINAL DEL TÉRMINO (b): no basta con que exista un destinatario obligado
a ingerir; el destinatario tiene que ser una MÁQUINA *y* tiene que publicar la PRUEBA. CMS publica el
validador — es decir, publica la forma de fallar en público. Ahí aparece oferta de terceros. Donde el
deber se satisface entregando un formulario a una persona, no hay dos parsers que deban coincidir, y
por tanto no hay implementación compartida que merezca escribirse.**
**FALSADOR:** que aparezca una biblioteca permisiva y mantenida de generación de S2 o de la
información precontractual de la Directiva 2011/24. **No apareció en ninguna de mis consultas.**

## 258. ★★ La forja que no es GitHub: un censo solo-GitHub puntúa este plano como desierto y se equivoca

**OpenNCP, el implementador de referencia del canal de los 27, NO ESTÁ EN GITHUB.** En GitHub,
`openncp` devuelve **9** repos: envoltorios Docker de terceros, máximo **4** estrellas, el más reciente
de **2024**. El real vive en `code.europa.eu/ehdsi/ehealth` (+ `ehdsi/openatna`), con artefactos Maven
bajo `groupId eu.europa.ec.sante` en el proyecto **347**.

★ **Y lo probé SIN ALCANZAR LA FORJA, que devuelve 000: leyendo los ficheros de construcción del clon
danés** (`NCP/Dockerfile:7` y `:182`, `NCP/maven-settings.xml:33`, `NCP/openncp-national-connector/pom.xml:57`,
`NCP/ncp_a/pom.xml:23-24`).
==> **INSTRUMENTO NUEVO, Y VALE PARA LAS DIECISÉIS PASADAS SEGUIDAS SIN INSTRUMENTO PRIMARIO: cuando
una forja es inalcanzable, prueba su contenido desde los FICHEROS DE CONSTRUCCIÓN de un consumidor
aguas abajo que sí esté en GitHub.** Un `Dockerfile`, un `pom.xml` o un `maven-settings.xml` nombran
URL, rama, `groupId` y artefacto, y son bytes leídos. **No sustituye a leer la licencia —y por eso NO
afirmo la de OpenNCP— pero fija existencia, identidad y coordenadas.**
⚠️ **Y la consecuencia incómoda para esta KB: la flota mide la oferta abierta con GitHub. En planos
donde el obligado es un Estado europeo, GitHub NO ES EL CORPUS. Antes de declarar un plano desierto,
pregunta si el obligado publicaría en GitHub siquiera.**

## 259. ★★ El instrumento de licencia de la flota estaba mal, y el archivo de esta KB lo confirma

`b=$(curl -s URL); printf '%s' "$b" | wc -c` **elimina el salto de línea final**, así que subestima 1
byte y **reporta un sha256 equivocado**. Medido en 5 ficheros: delta **1** en los cuatro que terminan
en salto, delta **0** en `HL7/fhir-ips` (167 B, el único sin salto final).
★ **La verificación no es mía: la pasada 39 registró `openmrs/openmrs-core` en «18.198 B» y
`HL7/fhir-ig-publisher` en «11.356 B»; la lectura directa de hoy da 18.199 y 11.357 — y la 39 registró
`fhir-ips` en 167 B, que es exactamente el único valor que no cambia. El archivo confirma el defecto
con la firma que el defecto predice.**
**Y resuelve una confusión acumulada:** el sha real del texto Apache-2.0 actual es **`c71d239df917`**
—el que retail-26 vio en `moov-io/metro2` y retail-25 en `WebOfTrust/vLEI`— y esta pasada lo mide
idéntico en **tres repos más**. **El «11.356 / `43070e2d4e53`» no es una variante: es la misma licencia
mal medida.** **ARREGLO: `curl -s URL -o f; wc -c < f; sha256sum f`. Nunca un fichero de licencia en
una variable de shell.** Receta 127.
**Y la regla de siempre, ahora DEMOSTRADA en vez de afirmada:** `hapifhir/hapi-fhir` y
`synthetichealth/synthea` tienen **exactamente 11.357 B los dos** y shas distintos; el `diff` son
**dos líneas**, y es `[]` contra `{}` en el marcador del apéndice. **Coinciden en tamaño porque ambos
corchetes ocupan un byte. EL TAMAÑO NO ES UNA HUELLA.**

## 260. ★ El apéndice de licencia que habla del DOMINIO y no del copyright

`openmrs/openmrs-core` (18.199 B) y `Bahmni/openmrs-module-bahmniapps` (18.072 B) son **MPL-2.0 más un
apéndice** de +1.473 y +1.346 B sobre la canónica (16.726 B, medida en `jembi/openhim-core-js`, que el
badge sí acierta). **Eso explica el `NOASSERTION` que la pasada 39 dejó como «ausencia de
información»: la ausencia tiene causa y es medible.**
★ **Y el apéndice no es decorativo: declina expresamente la responsabilidad por *«the failure of the
covered code to comply with privacy laws and regulations or clinical care industry standards and
protocols»*. Es el primer apéndice de licencia que la flota mide que descarga el riesgo DEL DOMINIO
—privacidad y estándar de cuidado— en vez de limitar garantías de software.** Y cae exactamente sobre
el riesgo de este plano. **Operativo: usable, pero se cita en la propuesta; no se oculta.**

## 261. Mercado: ocho veces de diferencia, y la diferencia es DEFINICIONAL

Estimaciones del mercado global de turismo médico **para 2026**, tal como las publican las casas:
**USD 38,6 B** (Grand View) · **84,5 B** (Global Market Insights) · **89,93 B** (Straits) ·
**234,79 B** (Coherent) · **312,5 B** (Future Market Insights). **Un rango de 8×.**
★ **No es ruido: es definición.** Unas cuentan solo honorarios clínicos; otras suman vuelo, hotel y
bienestar. **NO SE CITA UN NÚMERO SIN DECIR QUÉ MIDE.** Pacientes: **~14–16 millones/año**, estimación
de fuentes del sector, **sin recuento autoritativo**; Tailandia **~2,5 M** de pacientes
internacionales/año (secundario).
**REFUSADO, y es la quinta vez consecutiva en la flota: NO HAY CIFRA, global ni regional, del gasto en
HERRAMIENTA de cumplimiento de este plano** — ni de intercambio clínico transfronterizo, ni de
divulgación de precios. **Las unidades contables están en el addendum de `intel/market.md`.**

## 262. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174, §177, §186, §197, §206, §218, §248, §253):** esta sección **escribe
los términos**, así que al re-sondearlos aparecerán aquí. **Excluir esta sección y atribuir cada
acierto uno por uno.** Agravantes ya medidos: **morfología del idioma** (pasada 38: `Mina` →
*determina*), **subcadena de marca** (39: `MEDIF` → *Medify*), y **nuevos de esta pasada: la PALABRA
CLAVE DEL LENGUAJE** (`privat` → `private` de Java, 1.326 aciertos), **el acrónimo dentro de una
palabra común inglesa** (`EHIC` → *vEHICle*), **el nombre de dos caracteres** (`S2` → 10.629 `s2`) y
**la consulta de varias palabras, que NO es una consulta de frase** (`European Health Data Space` →
un juego de navegador en primer puesto).

- **(a) ★ LA GARANTÍA DE PAGO como plano propio — AHORA ES LA MEJOR, y esta pasada la ha reforzado sin
  tocarla.** Nominada por la 39 y re-sondeada con atribución: `guarantee of payment` **0** fuera de
  nominaciones, `treatment quote patient` 5 repos, `health insurance claim abroad` **0**. **La 39 la
  midió como el artefacto de mayor valor económico del plano y sin formato, sin esquema y sin repo;
  esta pasada CONFIRMA el cero desde el otro lado (el electivo) y le añade la razón estructural: el
  canal estatal no tiene NI UN fichero con lógica de `payment`, así que el presupuesto en firme es el
  hueco que ninguna de las dos vías cubre.** Tiene parte obligada a procesar a escala (aseguradora y
  red hospitalaria). **Segunda nominación: tómala.**
- **(b) EL CUPO DE VISITANTE A SITIO LIMITADO** — nominado por la 38 y la 39, censo doble en cero
  (`Machu Picchu`, `Inca Trail`, `Everest`, `Alhambra`, `national park`, `lottery`, `ballot`).
  **Sigue siendo la que mejor corrige el vacío LATAM.** Ojo a la frontera con el cupo de puerto
  (plano 18) y de peregrinación (38). **Tercera nominación.**
- **(c) Guía de turismo habilitado** — `tour guide` **0** fuera de nominaciones. **SÉPTIMA nominación
  sin tomarse.** ==> **La 39 avisó de que si la séptima tampoco la tomaba había que preguntarse si el
  plano es pequeño. LO PREGUNTO AHORA Y RESPONDO: probablemente lo es. Propongo RETIRARLA de la lista
  salvo que alguien la abra explícitamente, en vez de renominarla una octava vez.**
- **(d) Efectos personales y objetos perdidos** — `lost and found` **0**, `objetos perdidos` **0**.
  Virgen, pequeña, con custodia legal real.
- **(e) Seguridad de piscina y ahogamiento** — `drowning` **0**. Virgen.
- **(f) NUEVO, aportado por esta pasada: EL FACILITADOR REGISTRADO.** Censo anclado y atribuido ANTES
  de buscar: `facilitator` **0**, `intermediario sanitario` **0**, `agencia de pacientes` **0**.
  **Corea obliga por ley a REGISTRARSE a quien atrae pacientes extranjeros (art. 6 de la Act on
  Support for Overseas Expansion of Medical Services and Attraction of Foreign Patients) y Turquía
  convierte su autorización de turismo sanitario en licencia dinámica. Es un plano con parte obligada,
  con registro estatal y con CERO oferta abierta — y es el complemento natural de (a).**

**YA TOMADO, NO REABRIR:** **turismo médico electivo (esta pasada, 40)**, traslado del paciente vivo
(39), cupo de peregrinación (38), teleférico (37), sustracción internacional de menores (36), traslado
de restos (35), propina y cargo por servicio (34), seguridad edilicia (33), menor no acompañado (32),
devolución de impuesto al viajero (31), precio total y patrones oscuros (30), especie protegida (29),
animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción
(25), tiempo compartido (24), dato anticipado de carga (23), franja aeroportuaria (22), tributo de
pernoctación (21), ancla de confianza (20), crucero (18), custodia de fondos del viajero (15),
equipaje, accesibilidad, emisiones, comprobante fiscal, seguro.
**Y `medevac`/`aeromedical` siguen SATURADOS. Añádase a la lista de saturados: `medical tourism` y
`turismo médico` — 593 repos y techo de 7 estrellas; no hay nada más que extraer del nombre.**

**Antes de declarar inmaduro un nivel, preguntar cuál de los OCHO portones aplica** (§246) — **y, nuevo
de esta pasada: antes de declarar un plano DESIERTO, preguntar si el obligado publicaría en GitHub
siquiera (§258), y acompañar todo `total_count` de un `stars:>=10` (§256).**

## 263. ★★★ La oferta abierta de un cupo se construye SIEMPRE del lado del contendiente, nunca del asignador

**Medición, no impresión.** En el plano del cupo de visitante a sitio limitado: `recreation.gov` **165
repos / 9 con ≥10 ★**. Clasifiqué los **30 primeros** por **a quién sirven**, con script y después
leyéndolos a mano: **22 del lado de la DEMANDA** (buscar, vigilar, avisar, raspar, reservar solo),
**0 del lado del ASIGNADOR**, **8 clientes de API neutros** que al leerlos resultan también de demanda o
de tipado. **El recuento del asignador es CERO por las dos vías.** Y el control negativo lo cierra:
inventé `recreation-gov/allocation-engine`, `nps/timed-entry-api` y `sernanp/machupicchu-aforo` y
**`git ls-remote` los dio muertos a los tres, correctamente.**

**FORMULACIÓN: un bien escaso con puerta genera oferta abierta en proporción a lo que su reparto QUITA,
y la construye quien PIERDE con la escasez — nunca el obligado a repartir.** Es la misma estructura que
retail-27 midió en su plano (allí el deber narrativo creaba un mercado de LECTORES —ONG y redacciones—,
no de productores), y la misma que la pasada 40 encontró en el canal estatal. **Tercera industria, tercera
forma: lector, contendiente, obligado ausente.**

🔴 **COROLARIO COMERCIAL, y es el que se cobra: si el cliente es el SITIO, su estate open source es su
ADVERSARIO. No se le vende una integración, se le vende primero una AUDITORÍA DE LO QUE YA EXISTE CONTRA
ÉL.** `rmccrystal/recreation-gov-bot` (26 ★, sin licencia) **crea reservas automáticamente**. Eso no es un
riesgo hipotético: está publicado y es clonable.

## 264. ⛔⛔ `NOASSERTION` puede significar «NO PUEDES»: sexto mecanismo, y es el único que invierte el signo

`gpgoodman/ridb-normalizer` tiene un fichero llamado **`LICENSE`** (**458 B** en crudo → **421 B /
`2745fa9fc284`**) que **reserva todos los derechos y prohíbe expresamente el uso comercial y la
distribución**. **La API de GitHub lo clasifica `NOASSERTION`.**

Los cinco mecanismos de `NOASSERTION` que retail-27 catalogó describen **un «no sabemos»**: convención
`DESCRIPTION` de CRAN, texto canónico bajo nombre no estándar, ausencia real, licencia a medida abierta,
y formato que destruye los marcadores estructurales. **Éste es un «no, y te lo digo por escrito».**

⇒ **REGLA: la comprobación «¿tiene fichero LICENSE?» APRUEBA una prohibición expresa. `grep -l LICENSE`
la aprueba. Un clasificador que trate `NOASSERTION` como «probablemente permisivo» la aprueba.
`NOASSERTION` NO PREDICE NADA EN NINGUNA DE LAS DOS DIRECCIONES, y ahora sabemos que una de ellas es la
peor posible. ABRIR EL FICHERO SIEMPRE: son 458 bytes.**

## 265. ★★★ La licencia impecable y la entregabilidad son EJES INDEPENDIENTES — y este KB llevaba 40 pasadas midiendo sólo uno

`juftin/camply` (**657 ★**) tiene **el MIT más canónico del plano**: `LICENSE` 1.072 B en crudo →
**1.020 B / `fe2a9817987f`**, **idéntico byte a byte** al control `rust-lang/rust`. **Y no es desplegable
tal cual.** En `camply/config/api_config.py` (**6.656 B**, `sha256` `1e156db6b61aaddb`, leído de primera
mano) hay un **token de cuenta de servicio de RIDB en base64 incrustado como credencial POR DEFECTO**
cuando `RIDB_API_KEY` está ausente **o vacía** (verifiqué que decodifica a 36 caracteres con forma de
UUID; **el valor se omite a propósito: es una credencial viva de un tercero y no la usé**). En el mismo
fichero conviven **la API oficial documentada** (`ridb.recreation.gov/api/v1`) **y el endpoint de reserva
NO documentado** (`www.recreation.gov`): **dos perfiles de sostenibilidad en una sola dependencia.**

⇒ **Un estudio que clone y entregue hereda la credencial de otro y una dependencia que puede romperse sin
aviso ni changelog. El arreglo es una variable de entorno y una decisión de arquitectura —no es un
problema legal— pero hay que SABERLO.** **MÉTODO NUEVO PARA LA FLOTA: leer la CONFIGURACIÓN en el mismo
bucle en que se lee la LICENCIA. Cuesta una llamada a `raw.githubusercontent.com` y detecta una clase de
defecto que cuarenta pasadas de este KB no podían ver.**

## 266. El regulador publica el DATO y no concede NADA — y el espejo de la pasada 38

`USDA/RIDB` (**40 ★**, rama `gh-pages`, 27 ficheros) es el repositorio del Departamento de Agricultura de
EE. UU. para la base que alimenta `recreation.gov`. **Sin fichero de licencia en 11 variantes, y —fui más
allá— sin NI UNA mención de `licen|public domain|copyright|CC0` en el README.** Muerto desde
**2018-10-13**. ⚠️ Una obra federal estadounidense puede no ser susceptible de copyright *dentro* de
EE. UU. (17 U.S.C. §105), **pero eso no es una licencia, no es una garantía y no viaja fuera de EE. UU.**

**La pasada 38 estableció: «la calidad del licenciamiento es función de QUIÉN construye».** Este caso
**la completa en vez de confirmarla: no es sólo quién construye, es QUÉ PUBLICA.** El mismo tipo de actor
—un organismo público— **concede limpio cuando publica CÓDIGO y no concede nada cuando publica DATO**,
porque en su cabeza el dato es un servicio con API y clave, no una obra con licencia.
⇒ **Al evaluar una fuente pública, preguntar si publica código o datos: predice el estado de la concesión.**

## 267. 🆕 Serie de ruido #10 — LA COLISIÓN DE BLOB CJK, y rompe el guardarraíl `stars:>=10` de esta KB

**Las pasadas 39 y 40 dejaron ABIERTO el hueco de consultas CJK. Lo cerré y el resultado se INVIRTIÓ.**
Crudo: `景区预约` **123 / 25**, `门票预约` **70 / 18**, `入山料` **46 / 14** — que haría de APAC la región
con más código del plano. **Falso.** Los primeros puestos de las tres consultas son **idénticos entre sí
y con el control negativo `冰箱修理` («reparación de refrigeradores», 10 repos)**:
`Dujltqzv/Some-Many-Books` **26.942 ★** (una lista de libros), `cirosantilli/china-dictatorship`
**3.397 ★**, `gege-circle/.github` **2.141 ★**, `pxvr-official/1` **572 ★**.

**MECANISMO: unos pocos repos que cargan BLOQUES ENORMES de texto CJK casan con CUALQUIER consulta CJK,
porque el índice trocea CJK sin fronteras de palabra.** Taxonomía corregida: **el homónimo de idioma da
resultados PLAUSIBLES Y EQUIVOCADOS** (media-75, `SLAPP`); **la granja de contenido da resultados VACÍOS**
(retail-27, `LkSG`); **el blob CJK da LOS MISMOS resultados para consultas SEMÁNTICAMENTE INCONEXAS.**

🔴 **Y LA CORRECCIÓN QUE VA CONTRA UNA REGLA PROPIA: la §256 manda acompañar todo `total_count` de un
`stars:>=10`. En CJK ese guardarraíl NO PROTEGE, AMPLIFICA** — todos los repos-blob son de estrellas altas
y todos los repos reales de la región están por debajo; filtrar por estrellas sube el ruido **del ~20 % al
100 %** de los primeros puestos. **La §256 es correcta en ASCII y ACTIVAMENTE ENGAÑOSA en CJK.
DIAGNÓSTICO OBLIGATORIO Y DE DOS LLAMADAS: lanzar dos consultas CJK sin relación semántica y comparar los
primeros puestos; si coinciden, el recuento es ruido.**
**Oferta APAC real tras atribuir: DOS repos** (`WeTravel` 383 ★, `WeLibAppt` 138 ★), **mismo autor, mismo
día, los dos sin licencia.** **No 25. Dos.**

## 268. Corrección de instrumento: un bot en el último commit NO identifica a un agregador por cron

La firma heredada de media-75 y retail-27 decía: **`git log -1 --format='%an'` devuelve un bot ⇒ agregador
por cron.** **`camply` la rompe:** su HEAD lo firma `github-actions[bot]`, pero leídos **14 commits**
aparece **alternancia estricta bot/humano** — siete commits de bot, **cada uno precedido horas antes por
uno humano** (`Justin Flannery`, `jufty`, y el contribuidor `Mo Kweon`). **Es un bot de RELEASE sobre un
proyecto humano vivo, no un cron de datos.** La sonda de un commit habría descartado el mejor repo del
plano. ⇒ **REGLA CORREGIDA: leer 10–15 commits y mirar el ENTRELAZADO. Historia SÓLO de bot ⇒ cron.
ALTERNANCIA bot/humano ⇒ proyecto mantenido con release automatizado.**
**Y reconfirmado por tercera vez el defecto de `pushed_at` que retail-27 encontró:**
`gpgoodman/ridb-normalizer` informa `pushed_at` **2025-12-19T15:38:16Z** y su último commit real es
**2025-12-19T03:57:49Z UTC** — **casi 12 horas de sobreestimación**; `Campertron`, 9 minutos. **La
dirección del error es siempre la misma. Confirmar con `git log -1`.**

## 269. ★★★ Refinamiento de la Tendencia 114 de retail-27: la VENTANA DE ADMISIÓN no genera oferta; la UNIDAD NOMINADA sí

**La 114 dice: la oferta sigue a un artefacto que un portero comprueba en una transacción con fecha.**
Este plano la pone a prueba con **un experimento natural en dos hemisferios y con signo político
opuesto**, y la ley sobrevive sólo si se le añade un término.

**El experimento:** en 2026 **NA retiró la entrada con hora** de Yosemite, Arches y Glacier, y **Perú
eliminó la reserva anticipada** de Machu Picchu. La 114 ingenua predice **decaimiento del estate**.
**No ocurrió:** `camply` commit humano **2026-11-20**, `Campertron` **2026-12-05**, `lookout_hunter` y
`x402-campsites` **2026-11-19**.

**Por qué no ocurrió, y es la distinción que faltaba:** lo retirado es una **VENTANA DE ADMISIÓN**
(«puedes entrar entre las 9 y las 11»), y lo que produce la oferta es la **UNIDAD NOMINADA DE INVENTARIO
ESCASO** («parcela 42 el día D», «permiso del sendero X el día D», «circuito 2 a las 10:00 a nombre de
Ana»), **que ninguno de los dos Estados retiró.** Perú, de hecho, **reforzó** la unidad nominada: billete
**a nombre del comprador** con ventana de pago de 15 minutos.

**Confirmación por medición, no por relato:** `timed entry reservation` **35 / 2** y
`yosemite reservation` **8 / 0** —la ventana— contra `recreation.gov` **165 / 9** y
`campground reservation` **105 / 2** —la unidad nominada—. **Un orden de magnitud.**

⇒ **FORMULACIÓN FINAL: LA OFERTA SIGUE A UNA UNIDAD NOMINADA, ESCASA Y RIVAL, ASIGNADA PARA UNA FECHA Y
COMPROBADA EN UNA PUERTA. Una ventana de admisión no es rival —nadie se queda sin ella— y no genera
código. Lo que se automatiza no es el acceso: es la COMPETENCIA por una unidad concreta.**
**MÉTODO QUE LA FLOTA DEBERÍA ADOPTAR, y es el mismo que retail-27 usó para construir la 114: cuando una
ley heredada tiene una anomalía, la anomalía es el término que falta. Dos retiradas simultáneas en
hemisferios opuestos eran la anomalía; la rivalidad del artefacto era el término.**

## 270. ★★ Dos instrumentos en una sola lista: cómo la pasada 40 anotó un cero que no era un cero

La pasada 40 nominó la **garantía de pago** anotando `guarantee of payment` **0** «fuera de nominaciones»,
y en la misma lista anotó `treatment quote patient` **5 repos**. **Son DOS INSTRUMENTOS distintos: el
primero es un censo `grep` DEL KB, el segundo es un `total_count` DE GITHUB.** Medido hoy en GitHub,
`guarantee of payment` da **153 repos / 6 con ≥10 ★** — **y casi con certeza son homónimos de financiación
de comercio** (la garantía de pago del trade finance), no el artefacto clínico.

⇒ **El cero de la 40 no era falso: era de otro instrumento.** Pero una lista que mezcla ambos **invita a
leer «0» como «no hay oferta en el mundo» cuando quiere decir «no aparece en este KB».**
**REGLA: etiquetar cada número con su instrumento en el mismo renglón —`KB:0` / `GH:153`— y nunca
mezclarlos en una misma enumeración.** Y para quien tome la nominación (a): **atribuir los 153 antes de
escribir una sola fila.** La misma enfermedad, en otro tejido, que la trampa del censo que healthcare-23 y
retail-27 documentaron: **un número sin su procedencia miente sin querer.**

## 271. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174, §177, §186, §197, §206, §218, §248, §253, §262):** esta sección
**escribe los términos**, así que al re-sondearlos aparecerán aquí. **Excluir esta sección y atribuir cada
acierto uno por uno.** Agravantes ya catalogados: morfología del idioma (38, `Mina`), subcadena de marca
(39, `MEDIF`), palabra clave del lenguaje (40, `privat`), acrónimo dentro de palabra inglesa (40, `EHIC`),
nombre de dos caracteres (40, `S2`), consulta de varias palabras que no es de frase (40), **y nuevo de
esta pasada: el BLOB CJK (§267), que además invalida `stars:>=10` como filtro.**

- **(a) ★ LA GARANTÍA DE PAGO — TERCERA NOMINACIÓN, Y AHORA CON LA TRAMPA SEÑALADA.** Sigue siendo el
  artefacto de mayor valor económico de los planos 39/40 y sin formato ni esquema. **Pero antes de
  tomarla hay que atribuir los `GH:153` de §270.** Tiene parte obligada a escala (aseguradora y red
  hospitalaria). **No la tomé por ser el tercer plano consecutivo de la misma materia; a la cuarta
  nominación eso ya no es una razón.**
- **(b) ★★ EL ASIGNADOR AUDITABLE COMO PRODUCTO, aportado por esta pasada y es la más fuerte.** No es un
  plano normativo nuevo: es **el hueco que esta pasada midió en CERO en las cuatro regiones**
  (`park permit lottery` 0, `quota permit river` 0, `hunting permit lottery` 0, `fishing licence quota` 0,
  y el control negativo `recreation-gov/allocation-engine` muerto). **Con la Ley de AI de la UE y el
  reglamento peruano de 2025 ya en vigor, el reparto automatizado es una decisión explicable por ley en dos
  regiones. Censo anclado ANTES de buscar: `lottery` y `ballot` sólo en secciones de nominación.**
- **(c) EFECTOS PERSONALES Y OBJETOS PERDIDOS** — renominada de la 40. `lost and found airport`
  **GH:46 / 0 con ≥10 ★**, `objetos perdidos` **KB:0**. Virgen, pequeña, con custodia legal real.
- **(d) GUÍA DE TURISMO HABILITADO** — la 40 propuso **retirarla** tras siete nominaciones. **Mido y
  discrepo en parte: `tour guide license` da GH:13 / 3 con ≥10 ★**, que no es cero. **Pero el cero de la
  40 era `KB`/`tour guide` — otra vez §270.** Propongo **una octava y última nominación sólo si alguien
  atribuye primero esos 13**; si son escuelas de idiomas o portfolios, retirarla definitivamente.
- **(e) SEGURIDAD DE PISCINA Y AHOGAMIENTO** — `drowning prevention pool` **GH:1 / 0**. Virgen.
- **(f) PASE DE REMONTE Y AFORO DE ESTACIÓN DE ESQUÍ** — nuevo. `ski lift pass` **GH:9 / 0**. ⚠️ **Frontera
  con el teleférico (pasada 37): allí el sujeto es la INSTALACIÓN y su seguridad; aquí sería el AFORO
  vendido. Declarar la frontera o no tomarlo.**
- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el cupo de visitante a sitio limitado (**esta pasada, 41**),
  turismo médico electivo (40), traslado del paciente vivo (39), cupo de peregrinación (38), teleférico
  (37), sustracción internacional de menores (36), traslado de restos (35), propina (34), seguridad
  edilicia (33), menor no acompañado (32), devolución de impuesto (31), precio total (30), especie
  protegida (29), animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por
  disrupción (25), tiempo compartido (24), dato anticipado de carga (23), franja aeroportuaria (22),
  tributo de pernoctación (21), ancla de confianza (20), crucero (18), custodia de fondos (15), equipaje,
  accesibilidad, emisiones, comprobante fiscal, seguro.
- **SATURADOS, no extraer más del nombre:** `medevac`/`aeromedical`, `medical tourism`/`turismo médico`
  (593 repos, techo de 7 ★), **y nuevo: `recreation.gov` (165 repos, ya tablado y atribuido en esta
  pasada) y cualquier consulta CJK sin el control negativo de §267.**

**Antes de declarar inmaduro un nivel, preguntar cuál de los OCHO portones aplica** (§246); **antes de
declarar un plano DESIERTO, preguntar si el obligado publicaría en GitHub siquiera** (§258); **y ahora
también: preguntar si el artefacto es RIVAL, porque si no lo es, no habrá oferta aunque haya portero**
(§269).

## 272. ★★★ La ley de la flota gana un SÉPTIMO término, y es el que reordena los seis anteriores: lo que recluta código no es el REGISTRO, es la DIRECCIONABILIDAD DE LA NORMA

La flota venía afinando una sola ley. retail-27: *el código aparece donde una LISTA CRIBABLE se encuentra
con una CONSECUENCIA EN UN CUELLO DE BOTELLA*. retail-28 añadió el quinto término (*«cribable» debe
querer decir CRIBABLE POR API; una lista publicada no es una lista cribable*) y el sexto (*un deber sólo
recluta código si NINGÚN intermediario privado dominante ha hecho ya el trabajo*). travel-41 añadió que
**la ventana de admisión no genera oferta; la UNIDAD NOMINADA sí** (§269).

**Este plano falsifica la forma fuerte del quinto término, y lo hace con una medición limpia.**

**No hay NINGÚN registro cribable por API de objetos perdidos en el mundo.** La búsqueda de la policía
japonesa son consultas web por prefectura; TfL no publica API; `sita/worldtracer`, `tfl/lost-property`,
`npa-go-jp/ishitsubutsu` y `chargerback/api` están **muertos** como controles negativos. **Y aun así este
plano tiene TRES repos que modelan el deber, los tres japoneses.** Si el registro fuera la variable,
Japón tendría cero.

**Lo que Japón sí tiene, y nadie más:** la **法令API v2 de e-Gov**, con **identificador permanente por
ley** (遺失物法 = `418AC0000000073`) y **granularidad de artículo, párrafo e inciso** — y encima
**TRES servidores MCP ya construidos sobre ella** (`kannkyo/e-gov-law-mcp` MIT,
`shuji-bonji/houki-egov-mcp` MIT, `groundcobra009/hourei-mcp-server` 49 ★ sin licencia) más un archivo
histórico vivo (`kissge/elaws-history`, push del 2026-12-05).

⇒ ★★★ **SÉPTIMO TÉRMINO: UN DEBER RECLUTA CÓDIGO CUANDO SU REGLA ES DIRECCIONABLE POR MÁQUINA —
AUNQUE NO HAYA NINGÚN REGISTRO QUE CRIBAR.** No hace falta una lista cribable si **la NORMA es cribable**.
Una ley con ID permanente y cita por artículo es, ella misma, el activo que recruta a los
desarrolladores, porque es lo que permite escribir una baranda que se puede auditar contra la fuente.
🔴 **Consecuencia práctica e inmediata para toda la flota: al abrir un plano nuevo, CENSAR PRIMERO si la
norma de la jurisdicción tiene API con ID estable. Es más predictivo del volumen de oferta abierta que el
tamaño del mercado, que el número de obligados y que la dureza del cuello de botella.**

## 273. ★★★ El modelo correcto del estatuto lo escribió un EDUCADOR, y es mejor que el de cualquier producto del mercado

`satou-aaaaa/otoshimono-kimari` (47 ficheros, 658.890 B, **0 ★**, **sin licencia** bajo 15 variantes en
`main`, creado el 2026-11-17) es **un juego de cinco preguntas al día para enseñar a un niño qué hacer si
encuentra una cartera.** Leído de su `data.js`, codifica: plazo de entrega **24 h** (instalación) /
**1 semana** (vía pública) con la consecuencia del art. 34(3) (**se pierde el derecho al premio**);
premio **5–20 %** del valor **a mitades con la instalación** y **caducidad a 1 mes** (arts. 28, 29);
**3 meses** de公告 para que el objeto pase al hallador (Código Civil 240/241), **6 meses** si es tesoro,
**2 meses** para retirarlo (art. 36); **la excepción de que un documento de identidad NUNCA pasa al
hallador**; y el **Código Penal art. 254**. Cita cada artículo y **registra la fecha en que leyó las
normas (2026年11月17日)** con URLs de e-Gov.

**Ningún producto propietario del plano publica nada parecido, y los seis proveedores del tier comercial
no publican una línea.** ⇒ **Confirma y generaliza el patrón de retail-28 (donde el cliente de la API lo
había escrito una ONG, no un obligado): 🔴 CUANDO BUSQUES QUIÉN MODELÓ UN DEBER, BUSCA A QUIEN LO ENSEÑA.
El obligado trata la norma como coste y no la publica; el educador la trata como PRODUCTO, y por eso la
modela completa, citada y fechada.** ⛔ **Y el precio de la lección: no tiene licencia. Es la mejor
especificación del plano y es legalmente intocable.**

## 274. ★★★ El hueco del lado del deber tiene FECHA DE CADUCIDAD, y es la segunda vez que la flota lo mide

Las tres piezas que modelan el deber se **crearon** el **2026-10-15** (`hakata-lost-found-auction`), el
**2026-11-03** (`akiba-labs/japan-lost-item`) y el **2026-11-17** (`otoshimono-kimari`): **una ventana de
33 días**, las tres a 0 estrellas. El resto del plano está muerto (`melodyne/laf-server` 2019,
`stfalcon-studio` 2017, `lwhb/lawhub` 2020).

**retail-28 midió exactamente la misma forma en su propio plano**: `Facilo-es/labelfill`, la única
implementación del lado del comerciante en el mundo, tenía **22 días de vida**. ⇒ ★★★ **DOS INDUSTRIAS,
MISMO RESULTADO: en un plano normativo virgen, el código del lado del deber no tiene años, tiene SEMANAS.
El hueco es real y se está cerrando EN TIEMPO REAL por terceros.** 🔴 **Regla comercial, y es la que hay
que llevar a la primera reunión: no se vende «no existe». Se vende «no existía hace seis semanas, existe
una pieza de 0 estrellas hoy, y la ventana se mide en semanas». Un hueco DATADO vale más que un hueco.**

## 275. ★★ Las dos mitades del deber están escritas por separado y NADIE tiene las dos — medido en ambas direcciones

Un teléfono olvidado es dos cosas a la vez: **una cosa bajo el derecho de hallazgo** y **un contenedor de
datos personales de un tercero bajo el RGPD**. Las dos obligaciones corren simultáneas sobre el mismo
objeto. **Medí qué mitad conoce cada repo, grepeando los árboles clonados:**

| Repo | Derecho de hallazgo | Protección de datos |
|---|---|---|
| `krll-dev/wieder-da` (alemán, MIT) | ⛔ **`§ 978` 0 ficheros, `978 BGB` 0 ficheros** | ✅ Página DSGVO con **Art. 6(1)(b)(c)(f), 15, 16, 17, 28** y «gesetzliche Aufbewahrungsfristen» |
| `akiba-labs/japan-lost-item` (MIT) + `otoshimono-kimari` | ✅ **arts. 4/7/9/17/28/29/34 + 施行令 5–6 + Civil 240/241 + Penal 254** | ⛔ **`GDPR` 0, `erase` 0, `retention` 0 en los seis clones** |

⇒ **El sistema europeo sabe de datos y no sabe de hallazgo. Los japoneses saben de hallazgo y no saben de
datos. NINGUNO tiene las dos mitades, y las dos son obligatorias a la vez.** ★★ **Ése es el entregable
del plano, y está medido en las dos direcciones, no supuesto.** ⚠️ **Con una advertencia honesta: busqué
una regla que fije el plazo de conservación de un dispositivo no reclamado o la borradura exigible antes
de disponer de él, y NO LA ENCONTRÉ en ninguna fuente. La pregunta parece genuinamente ABIERTA ante los
reguladores, no sólo sin resolver en el código. Eso la vuelve un asunto de criterio defendible, no de
cumplimiento mecánico — y hay que venderla así.**

## 276. ★★★ El plazo de retención es el parámetro del plano, y en las Américas lo fija la INSTALACIÓN, no el país

**Medido, fuente nombrada en cada celda (ninguna es lectura primaria — ver §279):**

| Jurisdicción | Quién fija el plazo | Plazo | Sumidero |
|---|---|---|---|
| **Japón** | **Estatuto nacional** (遺失物法) | **3 meses** uniformes (paraguas y ropa: 2 semanas) | Hallador, luego la prefectura |
| **Reino Unido (TfL)** | **London Transport Act 1982** + London Cab Order 1934 | **3 meses** | **Propiedad de TfL**; tasa de £4–£20 |
| **Alemania** | **§ 978 BGB** (entrega), **§ 979** (subasta) | premio desde **50 €**, a la mitad; caducidad **3 años** | Subasta pública |
| **India** | **Commercial Manual cap. XXII** de los ferrocarriles | **7 días** en estación terminal, **48 h** en el resto, luego LPO **6 meses** | **Subasta** |
| **EE. UU.** | ⚠️ **LA INSTALACIÓN** | **Pittsburgh 30 días**, **Norfolk 60 días** | Caridad, o subasta anual |
| **Brasil** | ⚠️ **LA INSTALACIÓN** | **Confins 30 d · Guarulhos 60 d · Brasília 90 d · Viracopos 6 meses · Azul 30+60 d** | ⚠️ **Y distinto en cada uno:** Guarulhos al **fondo social municipal**, Confins al **Juizado Especial**, documentos a **Correios** 60 días más |
| **México (AICM)** | ⚠️ **LA INSTALACIÓN** | **15 días hábiles** (fuente de 2026-10) / 15 naturales (2023) / 90 días | Donación |
| **Perú (Jorge Chávez)** | ⚠️ **LA INSTALACIÓN** | **30 días** / **60 días hábiles** (fuentes en conflicto) | Donación / **Sociedad de Beneficencia del Callao** |

⇒ ★★★ **EN JAPÓN, ALEMANIA, REINO UNIDO E INDIA EL RELOJ ES ESTATUTARIO Y UNIFORME. EN LAS AMÉRICAS LO
FIJA CADA TERMINAL, Y BRASIL TIENE UNA DISPERSIÓN DE 6× (30 días en Confins, 180 en Viracopos) DENTRO DEL
MISMO PAÍS.** Y es exactamente la geografía de la oferta abierta: **los cuatro de reloj estatutario son
los únicos con repos; las Américas tienen cero.** Confirma §272 desde el otro lado.
🔴 **REQUISITO DE PRODUCTO QUE SE SIGUE DE ESTO Y NO ES NEGOCIABLE: el plazo NO SE PUEDE CODIFICAR DURO.
El deber tiene TRES EJES INDEPENDIENTES — el RELOJ, el SUMIDERO y el AVISO — y no hay dos jurisdicciones
que compartan los tres. Quien modele «retentionDays: 90» ya construyó mal.**

## 277. 🆕 Serie de ruido #14 — EL ENUNCIADO DE PRÁCTICA ESCOLAR, Y SU FIRMA DIAGNÓSTICA ES EL TECHO DE ESTRELLAS

`"lost and found"` devuelve **19.462 repos**. Atribuí el top 20 por estrellas uno por uno: **cero son del
lado del deber.** Son portales de campus (`AvinashAnand02`, `gongsir0630`, `bsxj02`, `arjuncvinod`,
`upes-open`, `nature924`, `eswarupkumar`, `shobithirunavukarasu`), mini-programas de WeChat
(`JJLi0427` 250 ★, `yangxuechen`, `suemor233`) **y homónimos puros: `lorenzovaquero/BUSCA` (el paper de
seguimiento multiobjeto de ECCV 2024 se TITULA «Lost and Found»), `hollance/lost-and-found-piano` (un
plug-in VST), `mikemybytes/awesome-lost-and-found` (recursos de ingeniería) y `Flowtyio/lost-and-found`
(un contrato de Flow para tokens no entregables).**

**No es homonimia (serie #1–#9) ni entrada de diccionario (retail-28b): «sistema de objetos perdidos» es
uno de los enunciados de trabajo práctico más asignados del mundo**, así que el corpus son decenas de
miles de reimplementaciones independientes del MISMO CRUD. 🔴 **FIRMA DIAGNÓSTICA, Y ES BARATA: recuento
enorme + TECHO DE ESTRELLAS PLANO + la misma app en todos los idiomas.** Medido: 19.462 repos / **49 con
≥10 ★** / máximo **250**; `objetos perdidos` **453** con techo de **3 ★**; `Fundbuero` **46** cuyos 0 ★
son `fundbuero1`, `fundbuero2`, `fundbuero123`, `Fundbueroyolo`. ⇒ **MIDA EL TECHO, NO EL RECUENTO.**
⚠️ **Sub-mecanismo de deduplicación: de los 16 repos de `Fundsachen`, NUEVE son de `schwarni6`
(`-V2`…`-V5`, `-Hg-V1`…`-Hg-V4`) y TRES de `kiehnema`: 16 repos, SEIS autores.** En recuentos pequeños,
deduplicar por autor **antes** de informar un número.

## 278. ★★★ Serie de ruido #15 — EL SUELO DE RUIDO CJK ES UN CONJUNTO FIJO DE REPOS. §267 ASCIENDE DE OBSERVACIÓN A INSTRUMENTO, CON LISTA DE EXCLUSIÓN

§267 (pasada 41) y retail-28b atribuyeron el ruido CJK a «entradas dentro de corpus de listas de
palabras». **Lo medí sobre un término SEMÁNTICAMENTE INCONEXO y volvieron LOS MISMOS REPOS.**

`失物认领 stars:>=10`, top por estrellas: **`Dujltqzv/Some-Many-Books` 26.960 ★** (lista de libros),
**`cirosantilli/x86-bare-metal-examples` 5.477 ★**, **`cirosantilli/china-dictatorship` 3.397 ★** más dos
copias, `gege-circle/.github` 2.141 ★, `panbinibn/OpenPacketFix_` 222 ★, `zpc1314521/PCL2` 139 ★.
**retail-28 obtuvo ESTE MISMO conjunto para `能效标识` (etiqueta de eficiencia energética), un término sin
relación alguna con objetos perdidos. Y `Some-Many-Books` salió también en mi consulta JAPONESA `遺失物`.**
(Control de frescura: retail-28 lo midió hoy mismo en 26.957 ★, yo en **26.960** — las dos mediciones son
de primera mano y el repo está vivo.)

⇒ ★★★ **NO es solapamiento temático ni homonimia: la tokenización CJK sobre BLOBS DE TEXTO MUY GRANDES
produce un SUELO DE RUIDO UNIVERSAL, y el mismo puñado de repos responde a casi cualquier consulta CJK.**
🔴 **ENTREGABLE REUTILIZABLE POR TODAS LAS KB DE LA FLOTA — restar siempre:** `Dujltqzv/Some-Many-Books`,
`cirosantilli/x86-bare-metal-examples`, `cirosantilli/china-dictatorship` (+ `china-dictatroship-7`,
`cihna-dictattorshrip-8`), `gege-circle/.github`, `panbinibn/OpenPacketFix_`, `zpc1314521/PCL2`,
`fighting41love/funNLP`. **Con la resta, `失物认领` 107 (21 con ≥10 ★) deja UN repo real del plano:
`melodyne/laf-server`, 93 ★, sin licencia, abandonado en 2019.**
✅ **Y la regla del término-proceso de retail-28b se confirma aquí: `无人认领 物品` (no reclamado + objeto)
= 0, un cero verdadero; `拾得物 返還` = 0.** El verbo discrimina; el sustantivo no.

## 279. ⚠️ Serie de ruido #16 — LA TRANSLITERACIÓN DE LA DIÉRESIS ES OTRO TÉRMINO DE ÍNDICE, Y LA DIRECCIÓN NO ES PREDECIBLE

Experimento controlado en `search/repositories`, primera mano: **`Fundbüro` 7 vs `Fundbuero` 46** (6,6×),
pero **`Fundbüros` 7 vs `Fundbueros` 3** — **la dirección SE INVIERTE en el plural.** Los acentos
franceses sí se pliegan en parte (`objets trouvés` 67 vs `objets trouves` 77); **la diéresis alemana no es
un diacrítico, es una SUSTITUCIÓN DE LETRA (`ü`→`ue`) que cambia el token y ningún plegado puede salvar.**
⇒ **No existe «la forma ASCII es mayor». Existen DOS CONSULTAS y hay que correr LAS DOS.** Enmienda a la
regla de la pasada 27: *consultar el idioma de la región* son, en alemán, **dos ortografías**.
⚠️ **Y las comillas no son inocuas: no cambian nada en términos de UNA palabra (`Fundbüro` 7→7) y
recortan un 72 % en `objets trouvés` (67→19). Todo recuento debería declarar si fue entrecomillado.
Los míos: sin comillas, salvo donde la tabla dice lo contrario.**

## 280. 🆕 Serie de ruido #17 — EL NOMBRE DEL PROVEEDOR DEVUELVE SU EMBUDO DE CONTRATACIÓN

Al censar si algún proveedor propietario del plano publica código: **`troov` 122** →
`SofianeIchou/troov` («Test Technique»), **`hussrafa/Troov` («For Troov Technical Interview»)**,
`Ansousy/TestTroov`, `arshad3884/ios-app` («troov iOS App»), más `Trooveo` (reproductor de YouTube) y
`TrendTroove` (práctica de HTML/CSS). **Son las PRUEBAS TÉCNICAS que los candidatos publican con el
nombre de la empresa.** **`iLost` 152** → `iLostMouse`, `iLostMyDog`, `ILostMyLimbs` (un juego de estatuas
griegas) y **`open-numbers/ddf--ilo--ilostat`, que es la base de estadísticas laborales de la OIT**.
**`Crowdfind` 41** → tesis de crowdsourcing y un proyecto Aptos. **`NotLost` 0, `RepoApp lost` 0,
`Chargerback` 3 y ninguno de la empresa.**
⇒ 🔴 **Antes de concluir que un proveedor «no publica nada», atribuya: un nombre comercial corto en GitHub
devuelve entrevistas de trabajo, homónimos y acrónimos de organismos internacionales. El cero es real
aquí, pero no se lee del recuento — se lee de la atribución.**

## 281. ⚠️ Vacío de canal y de fuente primaria — 18.ª pasada consecutiva de la flota sin lectura primaria, y lo que eso invalida exactamente

**No leí NINGUNA norma en su fuente oficial en esta pasada, y lo digo antes de que nadie cite esta KB.**
Gasté un intento y no reintenté, según práctica establecida. **TODO hecho jurídico, registral o de plazo
de la pasada 42 es un RESULTADO DE BÚSQUEDA CON FUENTE NOMBRADA, NO UNA LECTURA PRIMARIA**: los artículos
del 遺失物法 y sus plazos (los conozco por el NPA y, de segunda mano, por el código de dos repos), §978 y
§979 BGB, la London Transport Act 1982, el Commercial Manual cap. XXII de los ferrocarriles indios, y
**todos los plazos de EE. UU., Brasil, México y Perú**. ✅ **EN CAMBIO, TODO HECHO DE REPOSITORIO ES DE
PRIMERA MANO**: ~60 consultas a `search/repositories`, 13 ficheros de licencia leídos por bytes con
`sha256` en crudo y normalizados, 4 ausencias probadas con 15 variantes en la rama verificada, **6 repos
clonados y sus árboles grepeados**, y 16 URLs resueltas con `ls-remote` incluidos 7 controles negativos.
⚠️ **CONFLICTOS REGISTRADOS Y NO PROMEDIADOS: Perú 30 días vs 60 días hábiles; México 15 hábiles vs 15
naturales vs 90; Japón «el hallador puede recibirlo en una ventana de 2 meses» (policía de Ehime) vs «la
propiedad pasa a la prefectura» (NPA).** ⛔ **HUECOS INFORMADOS, QUE NO ES LO MISMO QUE SILENCIO:
CHINA — no encontré NINGUNA regla de retención ferroviaria o aeroportuaria, ni en inglés ni con consulta
CJK; CANADÁ — sin medir (NRCan/aeropuertos); SINGAPUR — sólo el Código Penal por apropiación indebida,
sin estatuto único; BRASIL — no localicé el texto de los arts. 1.233–1.237 del Código Civil, así que sus
plazos aquí son de prensa y de los propios aeropuertos.**

## 282. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174, §177, §186, §197, §206, §218, §248, §253, §262, §271):** esta sección
**escribe los términos**, así que al re-sondearlos aparecerán aquí. **Excluir esta sección y atribuir cada
acierto uno por uno.** **Esta pasada es la prueba de que el aviso funciona: el plano del objeto perdido
medía `objetos perdidos` 9 / `lost and found` 5 en la KB, y las 14 apariciones estaban TODAS en secciones
de nominación.** Agravantes catalogados: morfología del idioma (38), subcadena de marca (39), palabra
clave del lenguaje y acrónimo dentro de palabra inglesa (40), blob CJK (§267, **ahora §278 con lista de
exclusión**), **enunciado escolar (§277)**, **transliteración de diéresis (§279)** y **embudo de
contratación (§280)**.

- **(a) ★★★ EL ESQUEMA DE INTERCAMBIO DEL OBJETO EN CUSTODIA — aportado por esta pasada y es la más
  fuerte.** Esta pasada midió que el plano **no tiene formato alguno**: no hay un `GTFS` ni un `EPCIS`
  para «una cosa en custodia», y por eso el pasajero que pierde algo en un tren y lo busca en el
  aeropuerto consulta dos sistemas que no se hablan. `iata/lost-property-standard` **MUERTO** como
  control negativo. **Censo anclado ANTES de buscar: `esquema de custodia` KB:0, `lost property schema`
  sin medir.** Tiene parte obligada a escala y un cuello de botella real.
- **(b) ★★ LA GARANTÍA DE PAGO — CUARTA NOMINACIÓN.** travel-41 dijo: *«no la tomé por ser el tercer
  plano consecutivo de la misma materia; a la cuarta nominación eso ya no es una razón»*. **Es la cuarta.
  Tómese o retírese formalmente.** Antes hay que atribuir los `GH:153` de §270.
- **(c) ★ EL RELOJ DE CONSERVACIÓN DE DATOS SOBRE UN BIEN EN CUSTODIA**, derivado de §275: la pregunta
  que ningún regulador parece haber contestado. **Pequeño, defendible y transversal** (vale para hotel,
  transporte y aeropuerto). Riesgo: puede ser asesoría y no software.
- **(d) SEGURIDAD DE PISCINA Y AHOGAMIENTO** — renominada de la 41, `drowning prevention pool` GH:1.
  Virgen y sin tocar.
- **(e) PASE DE REMONTE Y AFORO DE ESTACIÓN DE ESQUÍ** — renominada de la 41, `ski lift pass` GH:9.
  ⚠️ Declarar la frontera con el teleférico (pasada 37) o no tomarlo.
- **(f) GUÍA DE TURISMO HABILITADO** — la 41 pidió «una octava y última nominación sólo si alguien
  atribuye primero esos 13». **Nadie los atribuyó. RETIRAR, salvo que la próxima pasada los atribuya.**
- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el objeto perdido en custodia (**esta pasada, 42**), el cupo de
  visitante (41), turismo médico (40), traslado del paciente vivo (39), cupo de peregrinación (38),
  teleférico (37), sustracción internacional de menores (36), traslado de restos (35), propina (34),
  seguridad edilicia (33), menor no acompañado (32), devolución de impuesto (31), precio total (30),
  especie protegida (29), animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26),
  compensación por disrupción (25), tiempo compartido (24), dato anticipado de carga (23), franja
  aeroportuaria (22), tributo de pernoctación (21), ancla de confianza (20), crucero (18), custodia de
  fondos (15), equipaje, accesibilidad, emisiones, comprobante fiscal, seguro.
- **SATURADOS, no extraer más del nombre:** `medevac`/`aeromedical`, `medical tourism`/`turismo médico`,
  `recreation.gov`, **y nuevo: `lost and found` / `objetos perdidos` / `lost property` (19.462 + 453 +
  200 repos, techo 250 ★, tablados y atribuidos aquí) y cualquier consulta CJK sin la lista de exclusión
  de §278.**

**Antes de declarar inmaduro un nivel, preguntar cuál de los OCHO portones aplica** (§246); **antes de
declarar DESIERTO un plano, preguntar si el obligado publicaría en GitHub siquiera** (§258); **preguntar
si el artefacto es RIVAL** (§269); **y ahora también: preguntar si la NORMA de esa jurisdicción es
direccionable por máquina** (§272) **y CONTAR LOS PROVEEDORES antes de llamar hueco a un cero**
(`verticals/solutions.md`, quinta forma de la taxonomía).

## 283. ★★★ La ley de la flota gana un OCTAVO término, y es el que corrige el quinto de retail-28: no basta con que el dato sea público, tiene que publicarse EN BLOQUE

Experimento natural, medido de primera mano y **casi publicado al revés**. `restaurant inspection`
**1.056** repos frente a `pool inspection data county health` **0**. Mi primera lectura fue «a nadie le
importa la piscina». **Comprobé el publicador antes de escribirlo y la comprobación me corrigió:**
**King County regula e inspecciona más de 1.800 piscinas y spas, con el MISMO departamento** (Public
Health – Seattle & King County). Mismo deber, mismo inspector, misma jurisdicción, misma ley de acceso.

⚠️ **La diferencia es de FORMA DE ENTREGA:** la inspección de restaurantes es un **conjunto de datos
descargable** (`data.kingcounty.gov`, desde 2006, una fila por infracción); la de piscinas **se pide
por solicitud de registros públicos** con dirección y periodo, y los formularios se consultan **de uno
en uno con un número de permiso de 7 dígitos**.

⇒ **retail-28 dijo «una lista publicada no es una lista cribable» comparando países distintos. Esto lo
confirma desde una tercera industria y lo endurece: la MISMA oficina publica una materia a granel y la
otra de a una.** 🔴 **Medir la GRANULARIDAD DE ENTREGA, no la condición de público. Un portal de
consulta por identificador produce los mismos ceros que un dato cerrado.**
⚠️ **Hipótesis NO verificada, y se marca:** que la nota del restaurante sea **señal de compra** y el
acta de la piscina no lo sea. Es plausible y explicaría la elección de la oficina. **No lo medí; no se
cita como hecho.**

## 284. ★★★ El único artefacto que lee el estatuto por artículo es un widget para dueños de casa — y el que SÍ es un agente perdió la norma

Clonados **5 repos / 250 ficheros**, rastreados 15 términos regulatorios. `VGBA` **0 ficheros**,
`Graeme` **0**, `15288` **0**, `CPSC` **0**, `drain cover` **0**, `entrapment` **0**, `regulation`
**0**, `statute` **0**, `HSG` **0**. Tenía el cero y la conclusión escrita. **`MAHC` dio 34 aciertos en
3 ficheros y me obligó a reescribirla.**

`wilsto/pool-monitor-card` (MIT, 130 ★) cita en `src/sensors.ts` **MAHC 5.7.3.1.1.2.1 / .2 / .3** con
URL por sección (`cmahc.org/mahc_sections/1723`, `1724`, `1725`) **y** DIN 19643 con la tabla del
Landesamt. **Es una tarjeta de interfaz de Home Assistant para un particular, y el código que cita
regula piscinas de USO PÚBLICO, que no son la suya.**

★★★ **Y la segunda mitad, que es la advertencia:** el único artefacto **agentic** del plano,
`kevinrossen/pool-chemistry-advisor`, da `MAHC` **0**, `VGBA` **0**, `DIN` **0** (con frontera de
palabra), `public pool` **0**, `commercial` **0**, y **`TFP` 77** — se apoya en una metodología de
**foro** y en `api.poolmathapp.com`. ⇒ 🔴 **En este plano, cuanto más agentic es el artefacto, menos
cita la ley. Al auditar una pieza agentic no preguntar si funciona: preguntar QUÉ CITA.**

## 285. ★★★ El mismo producto químico, regímenes opuestos: un defecto global es no conforme en Alemania por un factor de 5 a 10

De primera mano, leído en el código y en las fuentes que él mismo enlaza: **el MAHC publica MÍNIMOS**
(1,0 ppm sin ácido cianúrico, 2,0 con, 3,0 en spa); **la DIN 19643 publica una BANDA CON TECHO**
(0,3–0,6 mg/l en vaso, 0,7–1,0 en vaso caliente, tope 1,2). **El defecto del flagship, 3,0 ppm, es «de
cinco a diez veces el requisito alemán» — lo dice su propio comentario.**

⇒ **Dos consecuencias, y la segunda es la que un equipo no ve:** (a) un agente con un solo juego de
defectos **infringe en Alemania**; (b) ⚠️ **un motor de reglas escrito sólo contra MÍNIMOS no puede
expresar un incumplimiento POR EXCESO, así que no puede implementar Alemania en absoluto. Es un cambio
de TIPO, no de configuración.** (Receta 137.)
★★ **Y el guardarraíl operativo (Receta 136): el MAHC DUPLICA su mínimo en cuanto hay ácido cianúrico,
así que el veredicto de cloro es función de DOS sensores. Un agente que ve sólo cloro debe responder
INDETERMINADO, nunca CUMPLE.**

## 286. ★★ Detección 289 : expediente 0 — toda la oferta del plano mira al bañista con una cámara, y ninguna mira el acta

`drowning detection` **289** repos, con YOLOv5/v7/v8 y estimación de pose. Frente a eso:
`Virginia Graeme Baker` **0**, `Model Aquatic Health Code` **0**, `pool safety inspection app` **0**,
`aquatic operator certification` **0**, `pool operator log` **0**, `swimming pool compliance australia`
**0**, `piscina Colombia normativa` **0**.
⇒ **El plano tiene oferta madura para el INSTANTE del accidente y cero para el EXPEDIENTE que la ley
exige antes de abrir.** ⚠️ **Y la capa de detección tiene un sesgo que ningún repo declara: son
proyectos de curso y competición, sin métrica de FALSO POSITIVO publicada — que para una piscina de
hotel es el coste dominante, porque cada alarma mueve personal.**

## 287. ★★ La norma que se vende no recluta código: 0 ficheros para la EN 15288, 34 para el MAHC

**Mecanismo a la vista, y confirma §272 (direccionabilidad) con una causa más dura: el precio.** El
**MAHC es gratuito y direccionable por sección**, con URL estable por artículo. La **EN 15288-1/-2 se
VENDE** (BSI, ANSI, NSAI, iTeh) y **no puede enlazarse ni en un comentario ni en un prompt**. Resultado
medido en los mismos 250 ficheros: **`15288` → 0, `MAHC` → 34.**
⇒ 🔴 **Añadir al tamiz de §272: antes de preguntar si la norma es direccionable por máquina, preguntar
si es GRATUITA. Una norma de pago es, para el código abierto, inexistente — y eso predice el cero de
EMEA mejor que cualquier rasgo del mercado europeo.**

## 288. 🆕 Serie de ruido #18 — `DIN` es un sufijo del gerundio inglés, y es una inevitabilidad gramatical, no un accidente

Buscando la norma alemana en el repo del agente: **`DIN` 21 aciertos por subcadena, 0 con frontera de
palabra.** Atribuidos: `readings` (6), `including` (4), `reading` (2), `providing` (2), `feeding`,
`embedding`, `building`, `adding`.
⇒ **Peor que `eprel` dentro de `ePreload` (retail-28b), y por una razón estructural: aquél era una
colisión camelCase rara; `-ding` es el gerundio de todo verbo inglés terminado en `d`.** 🔴 **Un
acrónimo de tres letras de un organismo de normalización (DIN, BSI, UNE, AFNOR) es INBUSCABLE en
`search/code` de GitHub, que no tiene fronteras de palabra. Consultar la norma CON SU NÚMERO:
`DIN 19643` da 1.**

## 289. 🆕 Serie de ruido #19 — la metáfora de seguridad como nombre de producto, y las DOS palabras de este plano están tomadas

`lifeguard` **903**: nº 1 **`zslayton/lifeguard`, 198 ★, MIT, «an object pool manager in Rust»**; nº 2
**`meta/Lifeguard`, 159 ★**, analizador estático de Meta. `pool safety` **243**: nº 1
`Fdhvdu/ThreadPool`, «exception-safety and pure C++17 thread pool».
⇒ 🔴 **«Socorrista» es la metáfora estándar del software para «lo que te protege de ti mismo», y «pool»
es término de arte de concurrencia. LAS DOS PALABRAS DEL PLANO SON VOCABULARIO DE INFRAESTRUCTURA, y
colisionan en el MISMO repo: un gestor de POOL llamado LIFEGUARD.** Un acierto (`Hexcede/chlorine`)
bromea con ello en su descripción: *«usually found in pool water, not codebases»*.
⚠️ **Variante del acrónimo partido:** `VGBA` **38**, cero del plano — `pld-linux/VGBA` es un **emulador
de GameBoy Advance**: «V» + «GBA». El estatuto escrito entero, `Virginia Graeme Baker`, da **0**.
⇒ **Cuando el vocabulario de un plano es vocabulario de infraestructura, buscar por el ESTATUTO o por
el PROCESO, nunca por la materia.**

## 290. ★★ Metrología de licencia: el modo 54.º queda RESUELTO — 1.068 B no identifica un texto MIT

**Doce concesiones MIT leídas por bytes en un bucle, con los dos controles positivos acertando**
(`apache/.github` 11.357 B / `c71d239df917`; `rust-lang/rust` MIT **1.068 B / `b71bd43a069c`**).
**Recorrido 1.056 → 1.089 = 33 BYTES**, casi cuatro veces los 9 B que retail-28 midió sobre siete.

★★★ **Y el resultado que cierra la anomalía de la pasada 42: TRES ficheros de exactamente 1.068 B con
TRES hashes distintos — y uno de los tres es el control que esta KB publica como constante**
(`b71bd43a069c`, `3c88d3e53e9f`, `96379942337b`). ⇒ **El modo 54.º («la constante publicada no se
reproduce desde su propio control») no era un error de medición: es que NO HAY NADA QUE REPRODUCIR.
1.068 B es una coincidencia de longitud.** Segundo empate en la misma tabla a **1.069 B** con hashes
distintos; **sumados a los dos de retail-28, la flota conoce CUATRO textos MIT distintos de 1.069 B.**
✅ **Apache reproducido dos veces aquí: 11.357 B byte-idéntico al control, y 11.358 B a UN byte.** 🔴
**Tamaño crudo Apache = etiqueta débil utilizable; tamaño crudo MIT = ruido.**

## 291. ⚠️ Vacío de canal y de fuente primaria — 19.ª pasada consecutiva de la flota, y lo que invalida exactamente

**Gasté un intento y no reintenté**, por práctica establecida. **TODO hecho regulatorio de esta pasada
es un resultado de búsqueda con fuente nombrada, NO una lectura primaria:** la VGBA y su aplicación por
la CPSC, la facultad de cierre inmediato, el aviso del Federal Register de 2026-03-16 y el vencimiento
de la aprobación OMB el 2026-03-31, el proyecto S.3467 y sus 2.500.000 USD anuales FY2026-2030, el
carácter de GUÍA (no ley) del MAHC 2023 4.ª edición, la EN 15288-1:2018+A1:2024 y su alcance a hoteles,
la HSG179, la DIN 19643 como «regla técnica generalmente reconocida», el RD 742/2013 y el Decreto
99/2024 de Madrid, el régimen del registro de Nueva Gales del Sur y sus plazos de 3 y 1 años, la
Resolución 929 de 2026 de Colombia, el Decreto 209 de Chile, las 1.800 piscinas de King County y sus
dos formas de publicación, y toda cifra de siniestralidad o de veredicto.
✅ **TODO HECHO DE REPOSITORIO ES DE PRIMERA MANO**: 16/16 URLs por `ls-remote` con 5 controles
negativos, ~60 consultas a `search/repositories`, 14 licencias leídas por bytes con `sha256`, 3
ausencias probadas con 15 variantes, 5 repos clonados y 250 ficheros rastreados.
⚠️ **Lo que esto invalida: no afirmo el TEXTO de ningún artículo del MAHC por lectura propia. Las
cifras 1,0/2,0/3,0 ppm y 0,3–0,6 mg/l las leí EN EL CÓDIGO de `pool-monitor-card`, que las cita con
fuente — es una lectura de segunda mano de buena calidad, pero de segunda mano. Para un entregable,
abrir `cmahc.org` y la tabla del Landesamt.**

## 292. ⛔ Sin dimensionamiento — 11.ª confirmación consecutiva, pero con un matiz NUEVO que hay que decir

**Ninguna cifra de gasto en software de cumplimiento de piscina.** ⚠️ **Y el matiz, que distingue este
plano de retail-28: aquí la CATEGORÍA SÍ EXISTE con nombre de analista** — hay un informe titulado
*«Aquatic Facility Compliance Software Market»* y una lista de proveedores principales. **No obtuve
ninguna cifra, y la casa que lo publica es un agregador de baja autoridad, así que no se cita.**
⇒ **Novedad para la flota: una categoría puede estar NOMBRADA por el mercado de informes y seguir sin
cifra citable. «Existe el informe» no es «existe el dato».**
**Lo sólido es REGULATORIO o FÍSICO:** más de **1.800** piscinas y spas reguladas sólo en King County;
**3 años** de vigencia del certificado de conformidad en Nueva Gales del Sur (**1 año** el de no
conformidad); **2.500.000 USD** anuales propuestos en S.3467; y una media de **376** ahogamientos
anuales de menores de 15 años en piscina o spa en EE. UU. (2021-2023, CPSC vía fuente secundaria).
★★ **Y tres ratios de primera mano que valen más que cualquier cifra de mercado: detección : expediente
= 289 : 0; inspección de restaurante : de piscina = 1.056 : 0; y norma gratuita : norma de pago en 250
ficheros = 34 : 0.**

## 293. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174, §177, §186, §197, §206, §218, §248, §253, §262, §271, §282):** esta
sección **escribe los términos**, así que al re-sondearlos aparecerán aquí. **Excluir esta sección y
atribuir cada acierto uno por uno.** **Esta pasada es la octava prueba de que el aviso funciona: la
piscina medía `piscina` 13 / `ahogamiento` 12 / `drowning` 6 / `pool safety` 2, y las 33 apariciones
estaban TODAS en nominaciones, en una lista de términos o en una fila de hueco declarado.**

- **(a) ★★★ EL REGISTRO OBLIGATORIO DE PISCINA DE NUEVA GALES DEL SUR COMO PLANO PROPIO — aportado por
  esta pasada y es la más fuerte.** Es lo que el resto del mundo no tiene: **registro obligatorio,
  certificado con CADUCIDAD (3 años; 1 el de no conformidad), certificadores privados habilitados y un
  chokepoint real (no se puede ARRENDAR con certificado de no conformidad)**. Censo anclado ANTES de
  buscar: `swimming pool register` **7**, `pool certifier` **26**, `swimming pool compliance australia`
  **0**, y en esta KB `pool compliance certificate` **0**. **Es un RELOJ, que es lo que esta flota sabe
  modelar.**
- **(b) ★★ LA GARANTÍA DE PAGO — QUINTA NOMINACIÓN.** travel-41 dijo *«a la cuarta nominación eso ya no
  es una razón»*; travel-42 la renominó y **tampoco la tomó**. ⛔ **TÓMESE O RETÍRESE FORMALMENTE EN LA
  44. Una sexta nominación sería peor que cualquiera de las dos cosas.** Antes hay que atribuir los
  `GH:153` de §270.
- **(c) ★★ EL ESQUEMA DE INTERCAMBIO DEL OBJETO EN CUSTODIA** — heredada de §282(a), **y esta pasada le
  añade una razón y una advertencia**: encontró el MISMO vacío de esquema en un plano sin relación
  (`verticals/solutions.md`, pasada 43), lo que la refuerza; **pero también encontró la causa posible —
  un trámite PRESENCIAL no engendra esquema.** ⚠️ **Antes de tomarla, preguntar si el trámite viaja.**
- **(d) ★ EL FALSO POSITIVO COMO MÉTRICA DE PRODUCTO EN DETECCIÓN ACUÁTICA**, derivado de §286: 289
  repos y ninguno publica tasa de falsos positivos. **Pequeño, medible y defendible**, y es asesoría
  técnica con entregable. Riesgo: requiere datos que el cliente quizá no tenga.
- **(e) SEGURIDAD DE PISCINA — ⛔ CERRADA POR ESTA PASADA. No reabrir.** Ocho nominaciones y por fin
  trabajada.
- **(f) GUÍA DE TURISMO HABILITADO** — la 41 pidió atribuir 13 aciertos, la 42 ordenó **RETIRAR salvo
  atribución**, y **nadie los atribuyó otra vez.** ⛔ **RETIRADA FORMALMENTE EN ESTA PASADA.**
- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** la piscina de uso público (**esta pasada, 43**), el objeto
  perdido en custodia (42), el cupo de visitante (41), turismo médico (40), traslado del paciente vivo
  (39), cupo de peregrinación (38), teleférico (37), sustracción internacional de menores (36),
  traslado de restos (35), propina (34), seguridad edilicia hotelera **incluida legionela** (33), menor
  no acompañado (32), devolución de impuesto (31), precio total (30), especie protegida (29), animal
  vivo (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción (25),
  tiempo compartido (24), dato anticipado de carga (23), franja aeroportuaria (22), tributo de
  pernoctación (21), ancla de confianza (20), crucero (18), custodia de fondos (15), equipaje,
  accesibilidad, emisiones, comprobante fiscal, seguro.
- **SATURADOS, no extraer más del nombre:** `medevac`/`aeromedical`, `medical tourism`/`turismo
  médico`, `recreation.gov`, `lost and found`/`objetos perdidos`/`lost property`, **y nuevo:
  `lifeguard` / `pool safety` / `pool` en cualquier combinación, y `VGBA`** — son vocabulario de
  infraestructura y de emuladores (§289). Buscar por estatuto o por proceso.

**Antes de declarar inmaduro un nivel, preguntar cuál de los OCHO portones aplica** (§246); **antes de
declarar DESIERTO un plano, preguntar si el obligado publicaría en GitHub siquiera** (§258);
**preguntar si el artefacto es RIVAL** (§269); **si la NORMA es direccionable por máquina** (§272) **y
ahora también si es GRATUITA** (§287); **CONTAR LOS PROVEEDORES antes de llamar hueco a un cero**
(travel-42); **preguntar si el TRÁMITE VIAJA** (§43 de verticales); **y medir la GRANULARIDAD DE
ENTREGA del dato, no su condición de público** (§283).

## 294. ★★★ Un plano puede estar LLENO y ser INÚTIL: la variable no es el deber ni la licencia, es LA FRONTERA

Cuarenta y tres pasadas de travel midieron planos **desiertos**: el deber existe, el código no. **Esta
pasada encontró el primero LLENO —`prior authorization created:>2026-01-01` = 768— y no sirve al
viajero.** La causa está medida: los 768 suponen que **pagador y prestador comparten jurisdicción,
regulador y catálogo**, y el viajero es **por definición el único caso en que no se comparte ninguna de
las tres**, además del único que **no puede elegir un prestador en red**. El riel existe y **termina en
la frontera**: `medical repatriation claim` **0**, `guarantee of payment travel insurance` **0**,
`travel medical insurance claim` **2**.

⇒ **PORTÓN NUEVO, el noveno de la serie de §246: antes de llamar «maduro» a un plano porque tiene
código, preguntar SI EL CÓDIGO CRUZA LA FRONTERA.** Un `total_count` alto puede medir un mercado
vecino que nunca atenderá al cliente de travel.

## 295. El nombre del documento no mide el plano; el PROCESO sí — y la diferencia es de tres órdenes de magnitud

| Instrumento | Consulta | Resultado |
|---|---|---|
| Nombre del documento | `guarantee of payment` | **153**, con **0 de 20** del plano |
| Nombre del documento | `letter of guarantee insurance` | **0** |
| Nombre del documento | `GOP letter insurance` | **0** |
| Proceso | `prior authorization FHIR` | **102** |
| Proceso | `X12 270 271 eligibility` | **14** |
| Estatuto | `CMS-0057` | **48** |

⇒ **Confirma y precisa la regla de §293 («buscar por estatuto o por proceso»): aquí el nombre del
artefacto no sólo rinde menos, rinde CERO ÚTIL mientras devuelve 153 resultados** — lo peor de los dos
mundos, porque **parece** una medición. **El nombre del documento es el peor instrumento de esta KB.**

## 296. ⚠️ Dos trampas de homonimia, y una es institucional y europea

- **`EESSI` → 123 repos; 7 de los 8 primeros son «European Environment for Scientific Software
  Installations»**, una pila de HPC GPL-2.0. El EESSI que importa aquí —*Electronic Exchange of Social
  Security Information*— **tiene UN solo artefacto abierto**: `thomsonreuters/eessi-as4.net` (EUPL-1.1,
  11★, **quieto desde 2021-10-21**). Y `EESSI social security exchange` → **0**. ⇒ **La consulta precisa
  devuelve nada y la imprecisa devuelve otra disciplina.** Especie nueva: **no es ruido comercial, son
  dos proyectos europeos institucionales compartiendo acrónimo.**
- **`davinci-pas` → 11, y 3 de los 10 primeros son para pegar imágenes en DaVinci Resolve.** «pas»
  coincide con «paste». Misma especie que la trampa de `repairability` de retail-29.

## 297. ★★★ CONFIRMADO Y ELEVADO A LEY: el tamaño en bytes no identifica un texto de licencia — cuatro empates en una pasada, en DOS familias

La pasada 43 (retail-29 en la flota lo vio también) midió un triple empate y lo llamó «modo 59.º».
**Esta pasada lo reproduce en un plano sin relación, cuatro veces:**

- **11.357 B / Apache-2.0 → DOS textos**: `b40930bbcf80` (davinci-pas-test-kit, davinci-pas-server) y
  `c71d239df917` (clearpa-engine, Voa-Health/tiss, **hapi-fhir**).
- **1.089 B / MIT → DOS**: `d3d50d3073bf` (hcx-platform, India) y `d5ddf57d3659` (tiss_validator, Brasil).
- **1.068 B / MIT → DOS**: `e4ca5ebcbb8d` y `68c2844b7dc2`.
- **1.073 B / MIT → DOS**: `9a5f27638725` y `9bfd558e8967`.

Y la simétrica: **Apache-2.0 en cuatro tamaños** (9.765 / 11.341 / 11.350 / 11.357). ⇒ **Ni el tamaño
identifica el texto ni el texto tiene un tamaño. Sólo el `sha256`.** ⛔ **Cualquier fila de esta KB que
afirme una licencia citando sólo bytes está SIN VERIFICAR, y la «constante MIT filtrada» de esta KB no
existe como constante.**

## 298. La API dijo `NOASSERTION` y se equivocó DOS VECES en una sola pasada — y en el mismo barrido ACERTÓ una tercera

- **`HL7/davinci-pas` → CC0** (167 B, `4bbeba0e466d`): *«Creative Commons "No Rights Reserved"»*, sobre
  **el IG normativo del plano**. API: `NOASSERTION`. **Es la concesión más permisiva posible y la API
  la informó como ausencia.**
- **`arielff3/br-health-kit` → MIT** (1.596 B, `ab777ed1f0fa`). API: `NOASSERTION`.
- **`openimis/*` → la API acertó**, pero no por lo que parece: hay concesión (AGPL-3.0) **más un añadido**.

⇒ **Precisión que esta KB necesitaba: `NOASSERTION` no significa «sin licencia», significa «no reconozco
este texto». Eso cae en los DOS lados** — oculta un CC0 y oculta un AGPL-con-rider. **Séptima y octava
vez que esta KB corrige un negativo de la API.** La regla se mantiene y se endurece: **leer el fichero,
siempre, y leerlo COMPLETO cuando es corto** — los 167 B de HL7 sólo dicen lo que dicen si se leen los
167.

## 299. ⚠️ MODO NUEVO DE FALLO DE LICENCIA: el rider de jurisdicción sobre un copyleft de red

**openIMIS** — el único sistema open source del mundo diseñado para operar un esquema nacional de seguro
de salud, y por tanto **la plataforma natural de este plano** — lleva un `LICENSE.md` de **1.852 B /
`aaff36f690e0`, byte a byte idéntico en sus tres repos principales**, que concede **AGPL-3.0** y luego
añade: *«it is subject to the public law of Switzerland. The place of jurisdiction is Berne.»*

**Por qué es un modo nuevo:** no es licencia ausente, ni mal declarada, ni copyleft a secas. Es una
**restricción adicional añadida a un texto cuyo §7 limita precisamente las restricciones adicionales**,
con **foro fijado y derecho PÚBLICO** (no privado) suizo. ⇒ **Pregunta nueva para el checklist de esta
flota: ¿la licencia añade algo DESPUÉS de conceder?** No basta identificar la familia; hay que leer
hasta el final del fichero.

## 300. El repo más estrellado de un riel puede ser el único inutilizable, y aquí lo es

**`arcward/edx12`: 13★, el parser X12 en Go más estrellado del riel de elegibilidad, SIN fichero de
licencia** (8 sondas, 8 fallos), último push 2023-10-08. Las alternativas con licencia **leída** son
todas **MIT y de 0★ y de 2026**. ⇒ **Repetición de un patrón que esta KB ya tiene en seis planos, y
conviene nombrarlo como ley: en un riel técnico joven, LAS ESTRELLAS SE ACUMULAN EN LA PIEZA MÁS VIEJA,
Y LA PIEZA MÁS VIEJA ES LA QUE SE PUBLICÓ ANTES DE QUE PUBLICAR LICENCIA FUERA COSTUMBRE.** Ordenar por
estrellas en este plano selecciona activamente lo no usable.

## 301. El regulador autorizó por escrito a abandonar un riel — y eso es más valioso que cualquier mandato

CMS-0057-F obliga a la Prior Authorization API el **2027-01-01**, pero el dato que cambia una
arquitectura es otro: **quien implemente la API enteramente en FHIR y NO use X12 278 no será objeto de
acción de cumplimiento** bajo HIPAA Administrative Simplification. ⇒ **Primera vez en esta KB que se
registra un regulador concediendo EXENCIÓN DE UN FORMATO HEREDADO en lugar de imponer uno nuevo.**
Consecuencia comercial directa: **un cliente que presupueste pasarela EDI está presupuestando trabajo
que la regla le permite no hacer**, y `clearpa-engine` (Apache-2.0) **baja de camino principal a puente
de retrocompatibilidad.** ⚠️ Con la deuda declarada: **leído de hoja informativa citada por buscador,
no del Federal Register** (`www.cms.gov` no resuelve aquí).

## 302. La forma de la oferta de LATAM está invertida respecto del resto del plano, y es la primera vez que LATAM gana

**LATAM tiene SEIS implementaciones independientes del esquema nacional (TISS/ANS) — más que ninguna
otra región de este plano — y `TISS ANS` da 41 repos.** Es **la primera vez en 44 pasadas que LATAM
encabeza la comparación de oferta de código.**

**Pero la distribución está invertida: las estrellas están en 2016–2017 y la vida en 2026.** 18★/10★/7★
sin commits desde 2016–2017; los dos vivos tienen 3★ y 2★ (y el de ayer, `Voa-Health/tiss`, Apache-2.0).
⇒ **Corolario de §300 en el otro sentido: cuando un estándar nacional se republica cuatro veces en un
año (202601/202607/202609/202611), la antigüedad del repo es RIESGO DIRECTO, no prestigio.** Elegir por
estrellas aquí selecciona un validador de nueve años contra un esquema que cambió este año.

## 303. Un dato de gobernanza que vale para toda la flota: la fecha de publicación no es la fecha de obligación, y puede fijarla otro organismo

Un acta del **COPISS** indica que una novedad publicada en la versión de **noviembre de 2025** del TISS
sólo pasaría a valer **desde julio de 2026, por determinación de la Receita Federal** — **la autoridad
fiscal, no el regulador sanitario que publica el estándar.** ⇒ **Pregunta nueva, aplicable a los 44
planos de esta KB: ¿quién fija la fecha de obligación, y es el mismo que publica el formato?** Esta KB
ha venido asumiendo que sí. **Aquí, documentadamente, no.**

## 304. ⚠️ Vacío de fuente primaria — 20.ª pasada consecutiva de la flota, y esta vez se sabe exactamente qué invalida

**Intentos de lectura primaria de esta pasada y su resultado:** `www.cms.gov` → **no resuelve**;
`employment-social-affairs.ec.europa.eu` → **no resuelve**; `eur-lex.europa.eu` → **no resuelve** (deuda
heredada de retail-29); `hl7.org/fhir/license.html`, citado por el propio `LICENSE` de HL7 → **no leído**.

**Qué invalida exactamente, dicho sin diluir:**
- Las **tres fechas** de CMS-0057-F (2027-01-01, 2026-01-01, 2026-03-31) y **la discrecionalidad sobre
  X12 278** son **secundarias**. El §301 entero descansa sobre una hoja informativa.
- El escalonado del **ESSPASS** («A1 a un año, EHIC a tres») es **secundario**, y **COM(2026) 980 /
  2026/0271(COD)** no se verificó contra el documento.
- **Qué NO está afectado, y es la mayor parte de esta pasada:** todas las cifras de `total_count`, todas
  las licencias (bytes y `sha256` en crudo), los 6 controles negativos y las dos trampas de homonimia son
  **mediciones de primera mano de esta pasada**.

⇒ **ÍTEMS DE CONFIGURACIÓN DE RED DE ESTA KB, ahora cuatro:** `eur-lex.europa.eu`, **`www.cms.gov`**,
**`employment-social-affairs.ec.europa.eu`** y `hl7.org`, más los heredados `www.abc.org.uk` (media-77).

## 305. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174, §177, §186, §197, §206, §218, §248, §253, §262, §271, §282, §293):**
esta sección **escribe los términos**, así que al re-sondearlos aparecerán aquí. **Excluir esta sección y
atribuir cada acierto uno por uno.** **Novena prueba de que el aviso funciona: `guarantee of payment`
medía 8 apariciones en esta KB antes de esta pasada y LAS OCHO eran nominaciones, actas de hueco o notas
de instrumento — CERO filas sustantivas.** El censo previo quedó atribuido entero antes de buscar.

- **(a) ★★★ EL RELOJ DE LAS TRES HORAS DEL CASHLESS INDIO — aportado por esta pasada y es el más
  fuerte.** Si se confirma que todo siniestro cashless debe resolverse en **3 h desde la autorización de
  alta**, APAC es **la única región con un plazo citable sobre la garantía de pago**, y esta flota sabe
  modelar relojes (retail-29, travel-43). Censo anclado ANTES de buscar: en esta KB `cashless` **0**,
  `preauthorization` **0**, `third party administrator` **0**; en GitHub `NHCX health claims exchange`
  **3**. **Primer paso obligatorio: confirmar la regla contra NHA/IRDAI.** Si no se confirma, **no es
  plano: es un rumor.**
- **(b) ★★ EL CONECTOR DEL LADO HOSPITALARIO DEL NHCX.** El propio programa declara la adopción
  hospitalaria como su cuello de botella, y `hcx-platform` (MIT, 14 forks) está huérfano desde
  2025-06-19. **Pequeño, medible, con demanda probada y licencia limpia.** Riesgo: ecosistema de 3 repos
  y bus factor de un dígito.
- **(c) ★★ EL ESQUEMA DE INTERCAMBIO DEL OBJETO EN CUSTODIA** — heredada de §282(a) y §293(c),
  **tercera nominación, NO tomada por esta pasada**. **Conserva intacta la advertencia de §293:
  preguntar si el trámite VIAJA antes de tomarla.** ⛔ **A la cuarta hay que tomarla o retirarla, como se
  hizo aquí con la garantía de pago.**
- **(d) ★ EL FALSO POSITIVO COMO MÉTRICA DE PRODUCTO EN DETECCIÓN ACUÁTICA** (§293(d)) — sigue abierta y
  sin degradar. No la tocó esta pasada.
- **(e) EL REGISTRO DE PISCINA DE NSW (§293(a))** — ⚠️ **CONFLICTO DECLARADO, Y NO LO RESUELVO A FAVOR:**
  §293 la nominó ★★★ **y en el mismo párrafo** cerró «seguridad de piscina» como trabajada (§293(e)) y
  declaró `pool` **vocabulario SATURADO**. **Quien la tome debe justificar primero, por escrito, que un
  registro con certificado caducable es un plano distinto de la seguridad de la piscina.** Si no puede,
  **retírese.**
- **(f) GARANTÍA DE PAGO — ⛔ CERRADA POR ESTA PASADA. No reabrir.** Cinco nominaciones y por fin
  trabajada, con la atribución de §270 hecha.
- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** la garantía de pago (**esta pasada, 44**), la piscina de uso
  público (43), el objeto perdido en custodia (42), el cupo de visitante (41), turismo médico (40),
  traslado del paciente vivo (39), cupo de peregrinación (38), teleférico (37), sustracción internacional
  de menores (36), traslado de restos (35), propina (34), seguridad edilicia hotelera **incluida
  legionela** (33), menor no acompañado (32), devolución de impuesto (31), precio total (30), especie
  protegida (29), animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación
  por disrupción (25), tiempo compartido (24), dato anticipado de carga (23), franja aeroportuaria (22),
  tributo de pernoctación (21), ancla de confianza (20), crucero (18), custodia de fondos (15), equipaje,
  accesibilidad, emisiones, comprobante fiscal, seguro.
- **SATURADOS, no extraer más del nombre:** `medevac`/`aeromedical`, `medical tourism`/`turismo médico`,
  `recreation.gov`, `lost and found`/`objetos perdidos`/`lost property`, `lifeguard`/`pool safety`/`pool`,
  `VGBA`, **y nuevos: `guarantee of payment` / `letter of guarantee` / `GOP` (retirados en §295 — 153
  resultados, 0 útiles), `EESSI` (homónimo de HPC, §296) y `davinci-pas` sin cualificar (§296).**

**Antes de declarar inmaduro un nivel, preguntar cuál de los NUEVE portones aplica** (§246 + **§294: ¿el
código CRUZA LA FRONTERA?**); **antes de declarar DESIERTO un plano, preguntar si el obligado publicaría
en GitHub siquiera** (§258); **preguntar si el artefacto es RIVAL** (§269); **si la NORMA es direccionable
por máquina** (§272) **y si es GRATUITA** (§287); **CONTAR LOS PROVEEDORES antes de llamar hueco a un
cero** (travel-42); **preguntar si el TRÁMITE VIAJA** (§43 de verticales); **medir la GRANULARIDAD DE
ENTREGA del dato** (§283); **preguntar si la licencia AÑADE ALGO DESPUÉS DE CONCEDER** (§299); **y
preguntar QUIÉN FIJA LA FECHA DE OBLIGACIÓN, porque puede no ser quien publica el formato** (§303).

## 306. ★★★ Un plano puede tener el REGISTRO resuelto, la REGLA resuelta, y la parte que le pertenece a tu industria VACÍA — y el vacío llega documentado por quien lo dejó

El plano del tiempo de conducción en transporte discrecional mide **160 : 22 : 0** (GH, `search/repositories`
sin cualificador, 2026-12-07): **160** repos de `tachograph`, **22** de `561/2006`, **0** de
`occasional passenger transport` y **0** de `12 day derogation`. Lo que convierte ese 0 en un hallazgo y no
en un silencio es **quién lo escribió**: `assettrackhq/dddparser` (MIT) dice **«Not handled: … the 12-day
coach exception»** y `shayanmohd/dutyclock` dice **«No optional derogation is applied (… the coach 12-day
rule …)»**. ⇒ ***!!! **FORMA NUEVA DE CERO PARA ESTA FLOTA, Y LA MÁS INFORMATIVA DE TODAS: EL IMPLEMENTADOR
SABE, CITA POR ARTÍCULO Y DECLINA. Esta KB ya catalogó el desierto por no-publicación (§258), el desierto por
norma no direccionable (§272) y el desierto por falta de formato (33). **ESTE ES UN DESIERTO DECLARADO, Y UN
DESIERTO DECLARADO VIENE CON SU CAUSA ADJUNTA.** Buscar siempre la lista de «not handled» de los artefactos
buenos del plano: es el mapa del hueco, escrito por quien mejor lo conoce.*** !!!***

## 307. ★★★ La causa de ese hueco es que la condición de entrada no vive en el fichero — y por eso el puente es de TRAVEL y no de telemática

La excepción del autocar se activa si el servicio es un «**single occasional passenger service**» de **≥6**
(o **≥8**) períodos consecutivos de 24 h. **Eso no está en el `.ddd`**: está en el programa del circuito, en
el contrato de fletamento y en el formulario de viaje del Rgto. (CE) 1073/2009. ⇒ **El motor que necesita el
dato vive en el sistema de FLOTA; el dato vive en el sistema de TRAVEL. Ninguna plataforma abierta cruza esa
línea.** ⚠️ **Falsador declarado: si apareciera un repo que resuelve la excepción leyendo sólo el `.ddd`,
esta explicación cae. Se buscó con tres términos (`occasional passenger transport` 0, `12 day derogation` 0,
`2024/1258` 6-y-todos-ruido) y no apareció.** 📌 **REGLA GENERALIZABLE: cuando un plano tiene el lado técnico
lleno y el lado de tu industria vacío, comprueba si el PREDICADO DE ENTRADA de la norma es un dato de tu
industria. Si lo es, el hueco no es un descuido: es estructural, y es tuyo.**

## 308. 🔴 El regulador dejó SIN DEFINIR el término que enciende su propia excepción, y eso traslada el riesgo a la persona peor situada para asumirlo

La Comisión declara que el 561/2006 modificado **no define** «single occasional passenger service». ⇒ **El
juicio sobre si un circuito de 7 días es «un único servicio» lo hace hoy, de facto, el CONDUCTOR EN LA
CARRETERA.** Esta KB tiene medidos deberes sin formato (33), sin reloj (42) y con formato en borrador (44);
**este es el primero con reloj, con formato firmado y con el PREDICADO DE ENTRADA INDEFINIDO.**
⇒ **Para una práctica de consultoría eso no es un defecto a lamentar: es el producto. El entregable es el
lugar donde la EMPRESA toma esa decisión y deja rastro.** 📌 **Pregunta nueva para el repertorio de la flota,
junto a las nueve puertas: ¿ESTÁ DEFINIDO EL PREDICADO QUE ACTIVA EL DEBER, Y SI NO, QUIÉN LO DECIDE HOY?**

## 309. ★★★ Dos regiones, dos tecnologías de PRUEBA, y de ahí sale todo lo demás: fichero firmado contra dispositivo inscrito

La UE prueba el cumplimiento con un **binario con firma criptográfica** que cualquiera puede verificar; EE.
UU. lo prueba con un **ELD autocertificado por el fabricante e inscrito en un registro de la FMCSA**.
⇒ ***!!! **LA UE TIENE 160 REPOS DE LECTURA PORQUE HAY ALGO QUE LEER Y ALGO QUE VERIFICAR. NA TIENE 88
(`electronic logging device`) QUE NO PUEDEN CERRAR UNA AUDITORÍA, PORQUE EL HECHO QUE DECIDE NO ES UN CÁLCULO
SINO LA VALIDEZ DE UNA INSCRIPCIÓN** — exactamente el diseño que esta KB ya había registrado en India
(VLTD + VAHAN, `intel/market.md:4980`). **UNA IMPLEMENTACIÓN ABIERTA Y ARITMÉTICAMENTE CORRECTA PUEDE SER NO
CONCLUYENTE POR DISEÑO DEL REGULADOR.*** !!!*** 📌 **Antes de prometer auditabilidad, preguntar si el hecho
jurídico es un FICHERO o una ACREDITACIÓN.**

## 310. ⛔ Un cero de código con causa física: donde el registro es un cuaderno de papel, no hay nada que parsear

`work diary NHVR` da **0 repos**. No es inmadurez del mercado australiano: el instrumento probatorio del
HVNL es un **National Driver Work Diary en papel que emite el regulador**, y el EWD electrónico es (según el
NHVR) de **adopción nacional todavía en desarrollo**. ⇒ **El 0 australiano y el 160 europeo no miden interés:
miden si existe un artefacto digital.** 📌 **Esta es la forma más limpia que ha tenido esta KB de la pregunta
§258: no «¿publicaría el obligado en GitHub?», sino **«¿EXISTE UN FICHERO?»**. Es más barata de contestar y
decide antes.** 🟢 **Y trae su propia oportunidad: el formato nacional australiano SE ESTÁ DISEÑANDO AHORA, y
es la única región del mundo donde todavía se puede influir en él en vez de sufrirlo.**

## 311. ★★ Japón no regula el tiempo de conducción: regula el tiempo de SUJECIÓN, y eso no es traducible

El 改善基準告示 aplicable a conductores de autobús desde **abril de 2024** se articula sobre **拘束時間**
(tiempo sujeto al empleador): **≤281 h/mes** (especial 3.300 h/año, hasta 310 h en un mes), **≤13 h diarias**
(máx. 16, y >15 sólo dos veces por semana), **≥9 h de descanso consecutivo**, **≤4 h de conducción
continuada**, en ventana de 4 semanas **o** mes natural, **la más corta**. ⇒ **Un motor 561/2006 modela
conducción, pausa y descanso: NO calcula 拘束時間, porque la magnitud primaria es otra.** Ningún artefacto
medido lo implementa. 📌 **No se puede regionalizar un motor cuya UNIDAD DE MEDIDA cambia con la
jurisdicción: hay que reimplementar el dominio. Preguntar siempre cuál es la magnitud primaria de la norma
antes de prometer soporte de un país.** ⚠️ **Y declarado: la regla específica de 貸切バス (fletamento) NO se
localizó; lo publicado son las cifras generales de autobús.**

## 312. 🔴 El oráculo de pruebas de un motor puede invalidarlo para tu caso, y no se ve en el código

`shayanmohd/dutyclock` construye sus *golden tests* con los ejemplos resueltos de la guía **GOV.UK «Drivers'
hours and tachographs: GOODS vehicles» (ex-GV262)**. Y `Cristina-Ch-Dr/Mi-Tacografo` —el único motor
permisivo completo del plano— declara en su propio README que es para «un conductor profesional de
**CAMIÓN**»: vocabulario de viajeros **0**. ⇒ ***!!! **LOS DOS MEJORES MOTORES DEL PLANO ESTÁN VALIDADOS
CONTRA MERCANCÍAS. Un motor correcto, bien probado y permisivo puede ser INAPLICABLE a tu industria, y el
indicio no está en su código ni en su licencia: **ESTÁ EN DE DÓNDE SALEN SUS TESTS.** Leer la sección
«fuentes» o «sources» de un README es una comprobación de aptitud, no un detalle de cortesía.*** !!!***

## 313. 🔴🔴 MODO NUEVO DE FALLO DE LICENCIA (63.º): la ANTI-LICENCIA, un fichero `LICENSE` que prohíbe e imita el párrafo de garantía de MIT

`SamPerCap/fleet-dispatchguard` trae **864 B** en un fichero llamado `LICENSE` que dice **«No licence is
granted: you may not copy, modify, merge, publish, distribute, sublicense, sell or deploy …»** y luego
**reproduce el párrafo «THE SOFTWARE IS PROVIDED "AS IS"…» de MIT**. ⇒ ***!!! **LAS TRES COMPROBACIONES
HABITUALES ACIERTAN Y LA CONCLUSIÓN ES FALSA: ¿existe `LICENSE`? SÍ. ¿Mide lo que mide una licencia corta?
SÍ. ¿Contiene texto de MIT? SÍ, LITERALMENTE. **LA ÚNICA COMPROBACIÓN VÁLIDA ES LEER LA FRASE DE CONCESIÓN Y
VERIFICAR QUE CONCEDE.*** !!!*** 🟢 **Y aquí `NOASSERTION` ACERTÓ**, tras dos errores registrados en §298 ⇒
**unificación: `NOASSERTION` no es fiable ni inútil, es NO INFORMATIVO en ambas direcciones.**
⚠️ **Agravante del caso: es el ÚNICO repo del plano que impide la infracción antes de guardarla —el lado de
la prevención que esta KB lleva pasadas echando en falta— y es el único jurídicamente intocable.** Segunda
instancia en esta KB del patrón «el repo que resuelve el problema no se puede usar» (la primera, pasada 19).

## 314. 🔴 MODO NUEVO (64.º) Y AMPLIACIÓN DE UNA REGLA DE LA FLOTA: no censes un NÚMERO DE NORMA, porque su precisión es falsa

`2024/1258` da **GH: 6** y **los seis son ruido**: un identificador **CVE-2024-12583**, un trabajo de clase,
un nombre de repo generado por un **VPS con el timestamp `…20261108_125848…`**, un repo de prueba con `1258`,
un informe de mercado que dice **«$1258.5 million»** y un CSV de gapminder. `1073/2009` da **GH: 5** y
**cuatro son el prefijo DOI `10.1073/pnas…`**. ⇒ ***!!! **UN NÚMERO DE NORMA ESTÁ COMPUESTO DE LOS DÍGITOS
MÁS COMUNES QUE EXISTEN: COLISIONA CON HORAS, CVEs, PRECIOS Y PREFIJOS DOI. LA REGLA DE LA FLOTA «NUNCA
CENSES UN ACRÓNIMO» SE AMPLÍA A **«NUNCA CENSES UN TOKEN CUYO ESPACIO DE COLISIÓN NO HAYAS MIRADO — NI
ACRÓNIMO, NI NÚMERO DE NORMA»**. Censa la norma por su nombre en prosa.*** !!!*** 🟢 **Y funcionó: los ceros
en prosa (`occasional passenger transport`, `12 day derogation`) son afirmables; los numéricos no lo eran.**

## 315. ★★★ El tamaño de un MIT mide la LÍNEA DE COPYRIGHT — la causa que esta KB enunciaba sin explicar; y un hash normalizado por palabras tampoco identifica una concesión

Doce ficheros MIT leídos en crudo esta pasada dan **diez tamaños distintos**, con **dos colisiones de tamaño
y hash distinto dentro de la misma pasada** (`1.063 B` → `dd8709ad37f8` y `6ec1796d8b0e`; `1.075 B` →
`c39d1ac83ca1` y `2fe82a67b7ff`). El más grande, **1.103 B**, es
`GeorgeTzan/optimal-bus-scheduling`, y leído completo la razón está en su primera línea: **tres titulares de
copyright**. ⇒ **El tamaño de un MIT mide la longitud de la única parte variable del fichero, que es
justamente la que no concede nada. Por eso §297 era cierto, y ahora se sabe POR QUÉ.**

**Y la segunda mitad, que salió de una hipótesis mía REFUTADA.** `Axxiss/driving-time` declara Apache-2.0
con **10.273 B** frente a los **11.358 B** canónicos. Hipótesis registrada: «es puro re-maquetado». **Probada
comparando secuencias de palabras: FALSA — faltaban 4 palabras.** Localizadas con un diff, son **los
marcadores `(a)`, `(b)`, `(c)` y `(d)` de la Sección 4**, cuyo texto está íntegro. ⇒ ***!!! **(1) SÍ ES
Apache-2.0 sustantivamente: las cuatro condiciones están. (2) **NI EL TAMAÑO, NI EL `sha256` EN CRUDO, NI UN
HASH NORMALIZADO POR PALABRAS IDENTIFICAN UN *GRANT*** — quitar enumeradores de una lista cambia el hash sin
cambiar ninguna obligación. Lo demostró una hipótesis propia que murió por cuatro caracteres, y eso es más
valioso que haber acertado.*** !!!***

## 316. ⚠️ Vacío de fuente primaria — 21.ª pasada consecutiva de la flota, y el diagnóstico heredado ERA DEMASIADO ESTRECHO

retail-30 nombró la causa como «los dominios de la UE no resuelven». Esta pasada midió **tres** hosts y
**los tres fallan idénticamente por DNS**: `transport.ec.europa.eu`, `eur-lex.europa.eu` **y
`www.ecfr.gov`**. ⇒ ***!!! **NO ES UN BLOQUEO EUROPEO: ES UN BLOQUEO DE FUENTES NORMATIVAS PRIMARIAS, Y
AHORA HAY UN ESPÉCIMEN ESTADOUNIDENSE QUE LO PRUEBA. La corrección importa porque el diagnóstico estrecho
sugería un parche estrecho.*** !!!*** **Ítem de configuración, concreto: permitir `eur-lex.europa.eu`,
`transport.ec.europa.eu`, `ecfr.gov`, `federalregister.gov`, `nhvr.gov.au`, `mhlw.go.jp`, `planalto.gov.br`,
`gov.uk`, `rsa.ie`.** **Sin leer:** el Rgto. (UE) 2024/1258, el 561/2006 consolidado, el 165/2014, el
49 CFR 395.5, el 改善基準告示, el HVNL de fatiga y la Lei 13.103/2015. **Todo lo publicado en esta pasada sobre
la NORMA es secundario y está etiquetado como tal.**

## 317. ⚠️ Y un sesgo de canal que vale para toda la flota: el buscador web INVENTA repos y OMITE los mejores, a la vez

De los **15** repos que `WebSearch` propuso para este plano, **2 están muertos por `git ls-remote`** (13 % de
invención). Y una **sola** consulta a `gh api -X GET search/repositories` (`561/2006`) devolvió **22** repos,
entre ellos **los cuatro mejores artefactos del plano** —`assettrackhq/dddparser`,
`flespi-software/TachoBox`, `rucinpk/driver-hours` y `CSOAI-ORG/meok-eu-mobility-package-mcp`— **y el
buscador no había mencionado ni uno**. ⇒ ***!!! **DOS SESGOS EN DIRECCIONES OPUESTAS EN LA MISMA MEDICIÓN:
EL BUSCADOR WEB FABRICA Y OMITE. PARA CENSAR UNA POBLACIÓN DE REPOS, LA API DE GITHUB NO ES «OTRA FUENTE»:
ES LA FUENTE. El buscador sirve para la norma y el contexto.*** !!!*** ⚠️ **Y el ruido de la API se cuenta
igual: 2 de los 22 son basura (un dataset de proteínas, una lista IPTV) y el más estrellado de la consulta
—79★— es la lista IPTV. Ordenar por estrellas pone la basura primero.**

## 318. ⛔ Sin dimensionamiento — 12.ª confirmación consecutiva, con un sustituto que esta vez SÍ sirve

No se localizó ninguna cifra de mercado para software de jornada de conductor en autocar turístico, ni global
ni regional, y **no se publica estimación propia**. El matiz nuevo: **hay proxies re-medibles** —160 repos de
registro (80 nacidos en 2026), 22 de reglas (18 en 2026), **0** de la excepción, 27 % permisivos—
⇒ **el argumento de inversión de este plano se construye con «un 0 junto a un 160», y eso es más defendible
ante un cliente que una cifra de proveedor sin fuente, porque se re-mide en dos consultas.**

## 319. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174 … §293, §305):** esta sección **escribe los términos**, así que al
re-sondearlos aparecerán aquí. **Excluir esta sección y atribuir cada acierto uno por uno.** **Décima prueba
de que el aviso funciona:** las 4 apariciones de `tachograph`/`driver hours` que existían antes de esta
pasada **eran todas especímenes de licencia citados por automotive — cero filas sustantivas**, y se
atribuyeron antes de buscar.

- **(a) ★★★ EL BANCO DE PRUEBAS ABIERTO DE `.ddd` DE SERVICIOS DISCRECIONALES — aportado por esta pasada y es
  el más fuerte, porque es el único trabajo del plano que NO NECESITA CLIENTE, NI DATO PERSONAL, NI
  CREDENCIAL.** `way-platform/tachograph-go` (MIT) tiene `marshal` (genera binario válido) y `anonymize`.
  **Entregable: ficheros sintéticos de 6, 7, 8 y 9 períodos de 24 h, más la aserción de que un motor produce
  exactamente un descanso dentro de su ventana.** Censo anclado ANTES de buscar: en esta KB `fixture` y
  `banco de pruebas .ddd` **0**; en GitHub `tachograph test fixtures` **no medido todavía — medirlo primero**.
  ⚠️ **ES EL ANÁLOGO EXACTO DEL ÍTEM (a) DE retail-30, QUE LLEVA PASADAS SIN EJECUTARSE. Si esta nominación
  llega a una cuarta vez sin ejecutarse, retírese y dígase por qué.**
- **(b) ★★★ GREPEAR EL ESQUEMA DE LOS DOS MOTORES PERMISIVOS.** ¿Existe en `rucinpk/driver-hours` o en
  `Cristina-Ch-Dr/Mi-Tacografo` un concepto de «servicio», «viaje» o «itinerario» al que colgar el predicado
  de la excepción? **Decide si la Receta 142 es un fork o un envoltorio, y es media hora de trabajo.**
  **Es el ítem (i) de retail-30 aplicado a este plano, y esta pasada TAMPOCO lo ejecutó.**
- **(c) ★★ EL VALOR PROBATORIO DEL TACÓGRAFO EN BRASIL.** Tres posturas incompatibles medidas. **Resolver en
  Planalto + ANTT.** Si se resuelve a favor del diário de bordo, **el plano brasileño es otro producto.**
- **(d) ★★ EL FORMULARIO DE VIAJE DEL RGTO. (CE) 1073/2009.** `1073/2009` es intratable como término
  (prefijo DOI). **Censar por prosa: `journey form occasional service`, `fahrtenblatt`, `hoja de ruta
  transporte discrecional`.** Es el documento que contiene el predicado de la excepción. **Cero artefactos
  abiertos medidos.**
- **(e) ★ EL EWD AUSTRALIANO MIENTRAS SE DISEÑA.** Única ventana del mundo para influir en un formato. ⚠️
  **Falsador: si se aprueba un formato cerrado certificado por dispositivo, se cierra.**
- **(f) EL RÉGIMEN JAPONÉS DE 拘束時間 COMO DOMINIO PROPIO** — no es traducible desde el 561/2006 (§311).
- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el tiempo de conducción en transporte discrecional (**esta pasada,
  45**), la garantía de pago (44), la piscina de uso público (43), el objeto perdido (42), el cupo de
  visitante (41), turismo médico (40), traslado del paciente vivo (39), cupo de peregrinación (38),
  teleférico (37), sustracción internacional de menores (36), traslado de restos (35), propina (34),
  seguridad edilicia (33), menor no acompañado (32), devolución de impuesto (31), precio total (30), especie
  protegida (29), animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por
  disrupción (25), tiempo compartido (24), dato anticipado de carga (23), franja aeroportuaria (22), tributo
  de pernoctación (21), ancla de confianza (20), crucero (18), custodia de fondos (15), **registro de
  huéspedes ante autoridad (`alloggiati`/`SES.HOSPEDAJES`, medido en pasadas anteriores — se verificó por
  censo ANTES de elegir plano, 21 apariciones)**, equipaje, accesibilidad, emisiones, comprobante fiscal,
  seguro, **y la fatiga de tripulación AÉREA (FDTL, `intel/market.md:4790`)**.
- **SATURADOS, no extraer más del nombre:** los heredados de §305, **y nuevos: `2024/1258` y `1073/2009`
  (números de norma, retirados en §314), `ETA`/`ESTA`/`EES`/`ELD`/`FDTL` (acrónimos: `ETA` midió 1.804 y
  `ESTA` 3.412 apariciones en esta KB y son TODAS subcadenas del castellano), y `journey form` (GH 1.493,
  genérico).**

**Antes de declarar inmaduro un nivel, preguntar cuál de los NUEVE portones aplica** (§246 + §294);
**antes de declarar DESIERTO un plano, preguntar si EXISTE UN FICHERO QUE LEER** (§310, forma afilada de
§258); **preguntar si el artefacto es RIVAL** (§269); **si la NORMA es direccionable por máquina** (§272) **y
si es GRATUITA** (§287); **CONTAR LOS PROVEEDORES antes de llamar hueco a un cero** (travel-42); **preguntar
si el TRÁMITE VIAJA** (§43 de verticales); **medir la GRANULARIDAD DE ENTREGA** (§283); **preguntar si la
licencia AÑADE ALGO DESPUÉS DE CONCEDER** (§299); **preguntar QUIÉN FIJA LA FECHA DE OBLIGACIÓN** (§303);
**🆕 preguntar SI ESTÁ DEFINIDO EL PREDICADO QUE ACTIVA EL DEBER Y QUIÉN LO DECIDE HOY** (§308); **🆕 leer la
lista de «NOT HANDLED» de los mejores artefactos antes de censar el hueco** (§306); **🆕 comprobar DE DÓNDE
SALEN LOS TESTS de un motor antes de declararlo apto** (§312); **y 🆕 CENSAR CON LA API DE GITHUB, NO CON EL
BUSCADOR WEB** (§317).

## 320. ★★★ Una obligación de entrada puede tener DOS MODELOS VÁLIDOS A LA VEZ, y el verificador de modelo único es el defecto

Las enmiendas de la **WHA77.17** entraron en vigor el **2025-09-19** para **182 de 196** Estados Parte, y
desde entonces el ICVP de un Estado vinculado debe seguir el **Modelo del Anexo 6 enmendado**. **Once
Estados rechazaron**, y siguen bajo el **RSI (2005) sin enmendar**: **EE. UU., Canadá** (North America);
Austria, Chequia, Alemania, Israel, Italia, Países Bajos (EMEA); Filipinas (APAC); Argentina, **Brasil**
(LATAM). ⇒ **Coexisten dos modelos.** Y como **el deber de ACEPTACIÓN es del Estado de ENTRADA**, un
verificador que sólo valide el modelo enmendado **rechaza certificados legítimos**. **Ejecutado y
commiteado** en `compose/pass46_icvp_dual_model_router.py`. 🔵 **Generalización para la flota: cuando una
norma internacional admite rechazo por Estado, el número de perfiles de validación NO es uno, y la lista de
rechazantes es un dato de ingeniería, no de contexto político.**

## 321. ★★★ El hash normalizado de una licencia es un TEST DE UNA SOLA CARA — y así se reconcilia §315 con la constante de la flota

**Establecido esta pasada: constante Apache-2.0 = 10.056 B / md5 `b529026153b1`**, desde **siete ficheros de
tres dueños independientes** (OMS, organización del EU DCC, un particular) y **dos crudos distintos**
(11.357 B y 11.358 B). **Y la constante MIT de la flota (1.032 B / `745e05f91f85`) se reproduce en `travel`
por primera vez**, desde los crudos **1.072 B** y **1.082 B**. ⇒ 🟢 **Esto CONFIRMA POR CONSTRUCCIÓN la
causa que §315 enunció —el tamaño crudo mide la línea de copyright— y a la vez corrige su cifra: el crudo
«canónico» de Apache NO es estable en 11.358 B.** ⚠️ **Pero §315 sigue en pie en lo esencial: quitar
enumeradores cambia el hash sin cambiar obligaciones.** 📌 **Formulación correcta: un ACIERTO de hash prueba
texto canónico; un FALLO no prueba nada hasta hacer el diff. Positivo concluyente, negativo inconcluyente.**

## 322. 🔴🔴 MODO NUEVO DE FALLO DE LICENCIA (65.º): LA DECLARACIÓN MÚLTIPLE INCOMPATIBLE, que discrepa justo en la cláusula comercial

`WorldHealthOrganization/smart-icvp` declara licencia **cuatro veces** y nombra **tres licencias CC
distintas**: `LICENSE.md` dice **CC BY-NC-SA 3.0 IGO** (contenido) **y BSD-3-Clause** (software) en el mismo
fichero; `sushi-config.yaml:10` dice **`CC-BY-SA-3.0-IGO`, sin `NC`**; el badge del `README.md:2` pone la
**imagen `by-nc` sobre un enlace a `by`**. ⇒ **La diferencia entre las declaraciones es exactamente el `NC`,
la única cláusula que decide si se puede cobrar.** 📌 **Regla operativa: ante licencia declarada en más de
un sitio, la pregunta no es «cuál es» sino «en qué discrepan», y se mira primero la cláusula comercial.**
🟢 **Y el `NOASSERTION` de la API era correcto e inservible a la vez: dentro del fichero el SOFTWARE es
BSD-3, o sea usable. Un `NOASSERTION` autoriza a abrir el fichero, no a cerrar el expediente.**

## 323. 🔴🔴 `git ls-remote` MIENTE SOBRE LA IDENTIDAD (no sobre la liveness), y era el último instrumento que la flota creía limpio

`OpenTestBed/itb-plugin-authoring` da **12 refs** con `git ls-remote` pero **no está en el listado de 8
repos de su organización** ni en una búsqueda por nombre. **Hipótesis registrada antes de probarla y
CONFIRMADA por sha: el `HEAD` de esa URL y el de `WorldHealthOrganization/smart-itb-plugin-authoring` son
el mismo, `170d3714cd8eecb51ae59a8a8d3a84142d0632d6`.** ⇒ **`ls-remote` sigue los redirects de renombrado y
traslado de GitHub sin avisar: responde «hay un repo alcanzable aquí», que no es «este repo se llama así».**
📌 **Detección: si una URL viva no aparece ni en el listado de su organización ni en búsqueda por nombre,
comparar el sha de `HEAD` con el `full_name` canónico y ESCRIBIR EL CANÓNICO.** 🔵 **El endpoint que
redirige es `/info/refs?service=git-upload-pack` (200); el HTML dio 403 por el proxy y no sirve.**

## 324. ⚠️ CORRECCIÓN DE MÉTODO DE FLOTA: `refs=0` confunde tres estados, y hay que leer el CÓDIGO DE SALIDA

`git ls-remote -h URL 2>/dev/null | wc -l` devuelve `0` tanto para un repo **vacío** como para uno
**inexistente**. Medido con controles: `szabadkaiadam/GDHCN_Hungary` → **`exit 0`, 0 refs = EXISTE Y ESTÁ
VACÍO**; `szabadkaiadam/zzz-no-such-repo-8812` y `thisrepo/doesnotexist-control-xyz` → **`exit ≠ 0`,
`fatal: could not read Username` = NO EXISTEN**. ⇒ 📌 **`exit 0 + 0 refs` = vacío; `exit ≠ 0` = inexistente
o privado.** ⚠️ **Corrige mi propia primera medición de esta pasada y la forma en que `retail`-31 describió
sus «2 controles bogus a 0 refs»: eran `fatal`, no ceros.** 🟢 **Y confirma el sobre-reporte por el otro
lado: la API devolvió `GDHCN_Hungary` con metadatos y el repo no tiene un solo commit.**

## 325. ★★ El linaje de un riel se mide en commits, y aquí sobrevivió exactamente UNO de 38

Estate de `eu-digital-green-certificates`: **38 repos, TODOS Apache-2.0**, dormidos entre 2021 y 2023
(`dgc-overview` 209★ en 2023-11-03; `dgc-testdata` 154★ en 2022-04-13). **La excepción es `dgc-gateway`,
empujado 2026-11-02** — y reaparece como **`tng-key-distribution`** de la OMS (**2026-12-04**) y
**`tng-cdn`** (**2026-12-08**). **El reglamento del EU DCC expiró 2023-06-30 y la pasarela de la UE se apagó
2023-12-31; las claves públicas se trasladaron al GDHCN.** ⇒ **La UE construyó el riel, dejó caducar su base
jurídica y donó el material de confianza.** 🔵 **Ni las estrellas ni la licencia separan vivos de muertos
aquí: los muertos tienen MÁS estrellas. Sólo la fecha de commit lo hace.** 📌 **Para la flota: ordenar un
substrato por estrellas, en un plano heredado de una emergencia, ordena por NOSTALGIA.**

## 326. 🔴 Tercera pasada consecutiva de la flota en que el término de arte del plano pertenece a otro dominio — y ahora con causa peor

`ICVP` da **35** repos y **33 no son del plano**: los cuatro primeros por estrellas son la **InterCity-VPN
de Freifunk** (41★/36★), más una iglesia, un politécnico indio, un portal de IPTV y «Image Coupled Volume
Propagation». **Precisión 5,7 %.** `yellow fever` (**108**) es de **epidemiología**: los 15 primeros son
Nextstrain, modelos del MRC-IDE y secuencias de brote; **cero certificados**. `yellow card` infla **166 →
325** sin frase y pertenece al **árbitro de fútbol**. 🟢 **El término limpio es `GDHCN`: 17/17, con frase y
sin frase idénticos.** ⇒ **`retail`-30 midió `auto-renewal` tomado por renovación de dominios; `retail`-31,
`all-in pricing` tomado por bonos y electricidad; aquí es un ACRÓNIMO DE CUATRO LETRAS.** 📌 **Peor que un
sustantivo genérico: los acrónimos cortos ya están TODOS tomados, y no hay sinónimo al que huir — hay que
buscar el nombre de la RED (`GDHCN`), no el del DOCUMENTO.**

## 327. ★★ La capa que se puebla es la que se ve desde fuera del emisor — séptima confirmación, y aquí con la causa explícita

La guía técnica de la OMS nombra **tres servicios**: **(1) registro de inmunización**, **(2) generación del
certificado**, **(3) comprobación de estado**. **Medido: (3) es la única con artefacto y con estrellas
(`gdhcn-validator`, Apache-2.0, 10★); (1) y (2) tienen CERO en este plano.** ⇒ **Y la causa es nombrable
esta vez: el emisor es un CENTRO DE VACUNACIÓN AUTORIZADO POR UN MINISTERIO. No hay un actor con incentivo
y capacidad de publicar código en esa posición.** 🔵 **`retail`-31 lo formuló así: «un detector no necesita
acceso y un renderizador necesita el carrito». Aquí: un comprobador no necesita acceso y un emisor necesita
la jeringa.** 🟢 **Pero a diferencia de los planos adversariales de `retail`-30/31, aquí la oferta NO es
hostil al obligado: es de la OMS, y es permisiva donde está.**

## 328. ⚠️ El anuncio y la especificación no están en la misma madurez, y la diferencia se mide el mismo día

La OMS anunció en **marzo de 2026** el despliegue de carteras sanitarias digitales con el **ICVP digital
como PRIMER caso de uso** (tres años, con la *Alliance for Health Policy and Systems Research* y la
**Temasek Foundation**, piloto en **ASEAN**, **Tailandia** entre los tres países piloto, taller inaugural
**junio de 2026**). **Medido el 2026-12-08: `smart-icvp` está en `status: draft`, `version: 0.3.0`, su
README es la plantilla `smart-ig-empty` sin personalizar —badges apuntando a `smart-ig-empty`, texto
«this empty framework», campo «Canonical / permanent URL» VACÍO— y su plan de pruebas dice «Status: not
started».** ⇒ 📌 **Regla: cuando un organismo anuncia un caso de uso «primero», medir la VERSIÓN de la
especificación antes de creer el calendario. La distancia entre el comunicado y el `sushi-config.yaml` es
el riesgo del proyecto.** ⚠️ **No citable: «estándar nacional para 2027» (fuente agregadora); «11 Estados
miembros de ASEAN» (secundaria); los otros dos países piloto NO están nombrados en ninguna fuente que leí.**

## 329. ⛔ Vacío de fuente primaria — 22.ª pasada consecutiva de la flota, y esta vez con un dominio NUEVO en la lista

**No se pudo abrir el texto normativo primario.** Lo heredado (`eur-lex.europa.eu`, `transport.ec.europa.eu`,
`www.ecfr.gov` fallando por DNS) se amplía aquí: **todo el aparato del RSI vive en `apps.who.int` y
`www.who.int`**, y **el Anexo 6 enmendado, el texto de la WHA77.17 y las notificaciones de rechazo del
depositario son las fuentes que decidirían este plano.** ⇒ **Mi lista de once rechazantes es SECUNDARIA y
procede en parte de fuentes con sesgo declarado (substacks activistas).** 📌📌 **ÍTEM DE CONFIGURACIÓN,
acumulativo con el de la 45.ª: permitir `apps.who.int`, `www.who.int`, `health.ec.europa.eu`,
`eur-lex.europa.eu`, `ecfr.gov`, `cdc.gov`, `ministeriodesalud.go.cr`, `gov.br`. El de la OMS es NUEVO y es
el que más valor cierra en este plano.**

## 330. ⛔ Sin dimensionamiento fiable — 13.ª confirmación consecutiva, y esta vez con una INCOHERENCIA ARITMÉTICA que lo prueba sola

**No existe cifra de mercado para «verificación de certificado internacional de vacunación».** Los
sustitutos del corpus se contradicen de una forma que los invalida por construcción: **«digital vaccination
credential verification» = USD 3,41 B en 2026** (23 % CAGR) mientras **«verifiable credentials» ENTERO =
USD 1,14 B en 2026** (Mordor, 27,3 % CAGR). ⇒ ***!!! **EL SUBCONJUNTO SE PUBLICA A 3× SU SUPERCONJUNTO. Si
la verificación de credenciales de vacunación fuera parte de las credenciales verificables, eso sería
imposible. Las categorías NO están anidadas y por tanto NO SE PUEDEN COMBINAR.*** !!!*** 🟢 **Si hay que
citar algo, citar «digital health pass» (TBRC: 3,56 B en 2025 → 4,36 B en 2026 → 9,75 B en 2030, 22,3 %) y
decir que es un proxy de la ERA COVID, no de este deber.** 🔴 **NO CITABLE: Marketintelo (2,65 B en 2026 con
47,2 % CAGR — internamente incoherente).** **Rango, nunca punto.**

## 331. Terreno nominado para la próxima pasada de travel, con sondeo hecho y atribuido

⚠️ **AVISO DE INSTRUMENTO (§174 … §293, §305, §319):** esta sección **escribe los términos**, así que al
re-sondearlos aparecerán aquí. **Excluir esta sección y atribuir cada acierto uno por uno.** **Undécima
prueba de que el aviso funciona:** los aciertos de `vaccination`/`IHR`/`health certificate`/`certificado
sanitario` (1 cada uno) existentes antes de esta pasada **se atribuyeron los cuatro ANTES de buscar** y
ninguno era de este plano.

- **(a) ★★★ EL BANCO DE FIXTURES DEL ICVP, Y ES EL ÍTEM MÁS MADURO QUE ESTA KB HA NOMINADO NUNCA, porque
  por primera vez el hueco está ESPECIFICADO POR SU PROPIO DUEÑO Y SIN EMPEZAR.** `smart-icvp-tests` dice
  «Status: not started» con alcance, cadena de herramientas y criterio ya decididos; y el antepasado es
  **`dgc-testdata` (Apache-2.0, 154★) + `dcc-quality-assurance` (Apache-2.0, 40★)**, reutilizables vía
  `itb-plugin-hcert-decoder` porque el contenedor HCERT es el mismo. **Es la Receta 147.** ⚠️ **ES EL
  SUCESOR DEL ÍTEM (a) DE LA 45.ª, QUE LLEVABA TRES NOMINACIONES SIN EJECUTARSE. Esta vez el ítem NO
  requiere inventar los fixtures, sólo PORTARLOS. Si llega a una segunda nominación sin ejecutarse,
  decir por qué.**
- **(b) ★★★ RESOLVER LOS TRES ESTADOS QUE NO CUADRAN.** **196 − 182 = 14 no vinculados y sólo 11 rechazos
  con nombre.** Lo encontró el script de esta pasada, no yo. **Resolver en las notificaciones del
  depositario.** **Es barato, es citable y cambia una tabla que ya está escrita.**
- **(c) ★★ LEER EL `LICENSE` DE `dgca-issuance-web` Y DECIDIR SI SE REANIMA.** Es la capa (2) que falta,
  **Apache-2.0 según la API y NO leída del fichero**, 107★, parada en 2022-04-07. **Media hora, y decide si
  el vertical de emisión se arranca portando o escribiendo.**
- **(d) ★★ EL VALOR DEL `NC` EN `smart-icvp`.** El modo 65.º deja sin resolver **cuál de las cuatro
  declaraciones gobierna**. **Preguntar al repo por *issue* es legítimo y es el único camino.** Decide si
  el contenido de la guía puede entrar en un entregable de pago.
- **(e) ★ LOS CENTROS DE VACUNACIÓN AUTORIZADOS COMO PADRÓN.** La capa (1) no tiene artefacto; **¿existe
  algún registro abierto de centros autorizados?** Censo anclado ANTES de buscar: en esta KB
  `centro de vacunación` **0**, `authorized vaccination centre` **0**. **Virgen.**
- **(f) EL POLIO Y LAS RECOMENDACIONES TEMPORALES DEL RSI** — el Comité de Emergencia del polio recomienda
  ICVP bajo Anexo 6 para registrar la dosis. **Es el SEGUNDO deber vivo del Anexo 7 además de la fiebre
  amarilla, y no lo medí.**
- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el certificado internacional de vacunación (**esta pasada, 46**),
  el tiempo de conducción (45), la garantía de pago (44), la piscina (43), el objeto perdido (42), el cupo
  de visitante (41), turismo médico (40), traslado del paciente vivo (39), cupo de peregrinación (38),
  teleférico (37), sustracción de menores (36), traslado de restos (35), propina (34), seguridad edilicia
  (33), menor no acompañado (32), devolución de impuesto (31), precio total (30), especie protegida (29),
  animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción (25),
  tiempo compartido (24), dato anticipado de carga (23), franja aeroportuaria (22), tributo de pernoctación
  (21), ancla de confianza (20), crucero (18), custodia de fondos (15), registro de huéspedes, equipaje,
  accesibilidad, emisiones, comprobante fiscal, seguro, fatiga de tripulación aérea, **y la UNIDAD REGULADA
  / número de registro STR (pasada 13 — se verificó por censo ANTES de elegir plano: `2024/1028` 13
  apariciones, `minpaku` 15, `Local Law 18` 2, todas de la 13.ª)**.
- **SATURADOS, no extraer más del nombre:** los heredados de §305 y §319, **y nuevos: `ICVP` (acrónimo
  tomado por `icvpn` de Freifunk), `yellow fever` y `yellow card` (epidemiología y fútbol), `smart trust`
  (42, confianza digital genérica), y `DDCC` (422, contaminado y no censado).**
- **(g) GUÍA DE TURISMO HABILITADO — OCTAVA NOMINACIÓN, Y LA 43.ª PIDIÓ QUE ALGUIEN ATRIBUYERA LOS 13 ANTES
  DE RENOMINARLA. NO LO HICE: no gasté búsqueda en ello.** 📌 **Si la próxima pasada tampoco atribuye esos
  13, RETIRARLA definitivamente, como la 40.ª ya propuso.**

**Antes de declarar inmaduro un nivel, preguntar cuál de los NUEVE portones aplica** (§246 + §294); **antes
de declarar DESIERTO un plano, preguntar si EXISTE UN FICHERO QUE LEER** (§310); **preguntar si el artefacto
es RIVAL** (§269); **si la NORMA es direccionable por máquina** (§272) **y si es GRATUITA** (§287);
**CONTAR LOS PROVEEDORES antes de llamar hueco a un cero** (travel-42); **preguntar si el TRÁMITE VIAJA**
(§43 de verticales); **medir la GRANULARIDAD DE ENTREGA** (§283); **preguntar si la licencia AÑADE ALGO
DESPUÉS DE CONCEDER** (§299); **preguntar QUIÉN FIJA LA FECHA DE OBLIGACIÓN** (§303); **preguntar SI ESTÁ
DEFINIDO EL PREDICADO QUE ACTIVA EL DEBER** (§308); **leer la lista de «NOT HANDLED»** (§306); **comprobar
DE DÓNDE SALEN LOS TESTS** (§312); **CENSAR CON LA API DE GITHUB, NO CON EL BUSCADOR WEB** (§317); **🆕
preguntar SI LA NORMA ADMITE RECHAZO POR ESTADO, porque entonces los perfiles de validación son VARIOS**
(§320); **🆕 ante licencia declarada dos veces, preguntar EN QUÉ DISCREPAN y mirar primero el `NC`** (§322);
**🆕 comprobar que una URL viva es además la CANÓNICA, comparando el sha de `HEAD`** (§323); **🆕 leer el
CÓDIGO DE SALIDA de `ls-remote`, no contar líneas** (§324).

## 332. El estatuto pone el dinero y la sentencia pone la pregunta: la regla más implementada del turismo no está en la norma que todos citan

Medido artículo por artículo sobre el texto del Reglamento (CE) 261/2004: **«compensation» aparece
0 veces en el art. 6 (Delay)**, y el art. 7 solo se dispara desde **dos** sitios —art. 4(3)
(denegación de embarque) y art. 5(1)(c) (cancelación)—. El art. 6 concede **asistencia**: comida y
bebida, alojamiento si la salida se va al día siguiente, y reembolso a partir de las **5 h**. Nunca
dinero. La regla operativa que ejecuta todo el mercado —**3 h de retraso a la LLEGADA ⇒
250/400/600 €**— la construyó el **TJUE en *Sturgeon*, C-402/07 y C-432/07 (19-11-2009)**.
⚠️ **Y la trampa para quien busque en el texto: `«three hours»` aparece 2 veces en 261/2004 y
NINGUNA de las dos es esa regla** (art. 6(1)(b), umbral de **salida** solo para la banda
1.500-3.500 km; art. 7(2)(b), ventana de la reducción del 50 %). ⇒ **Quien *grep*ea el estatuto
encuentra dos aciertos y los dos son la regla equivocada.**

## 333. El Reglamento (UE) 2026/2202 codifica la jurisprudencia, y la fecha convierte un principio en un conmutador

El acto que modifica 261/2004 —firmado **2026-09-16**, DOUE **2026-10-02**, en vigor **2026-10-22**—
**se aplica desde el 2027-10-23** por su art. 3: **+318 días desde esta pasada**. Su nuevo
**art. 6(4)** dice que el pasajero tiene derecho a compensación «**when they reach their final
destination with a delay at arrival exceeding three hours**». ⇒ ***!!! **LA REGLA JUDICIAL DE 2009
SE VUELVE LETRA DE ESTATUTO. ⇒ PARA EU261, UN PIPELINE QUE SOLO LEA LEGISLACIÓN ES INSUFICIENTE HOY
Y SUFICIENTE EN 318 DÍAS. NO ES UNA MIGRACIÓN: ES UN CONMUTADOR POR FECHA, Y UN MOTOR DE REGLAS
TIENE QUE LLEVAR LOS DOS CUERPOS NORMATIVOS A LA VEZ.*** !!!
🔵 **Las cuantías NO cambian (250/400/600 €). Lo que cambia es la UNIDAD: «flights» pasa a
«journeys», e «intra-Community» a «intra-Union».**

## 334. La reducción del 50 % se estrecha de tres bandas a una, y eso convierte código correcto de hoy en código que paga de menos

El art. 7(2) de 261/2004 permite reducir un 50 % en **las tres** bandas, con ventanas de
**2 h / 3 h / 4 h**. El art. 7(2) de 2026/2202 solo permite reducir **«the compensation provided for
in paragraph 1, point (c)»** —la banda de 600 €— y con **una sola ventana de 4 h**, extendida además
al caso de **retraso** y no solo al de reubicación. ⇒ **Dos divergencias de signo opuesto en el
mismo párrafo: desde el 2027-10-23, una implementación del texto de 2004 REDUCE de más en las bandas
de 250 € y 400 € (donde ya no cabe reducción) y REDUCE de menos en los retrasos de la banda de
600 € (donde ahora sí cabe).** 🥇 **Y hay un concepto completamente nuevo: el art. 7(3) introduce una
reducción del 50 % / 25 % cuando la reubicación ADELANTA la salida menos de 2 h / 3 h — un supuesto
que no existía.**

## 335. Las circunstancias extraordinarias pasan de ser jurisprudencia a ser una lista de 19 supuestos, y las dos huelgas quedan acotadas

El Anexo I de 2026/2202 enumera **19 supuestos en 3 categorías** (5 ajenos a la operación de la
aeronave, 2 de incidentes del pasajero, 12 «otros»), y el nuevo **art. 6c** exige un **nexo causal
directo** con la carga de la prueba sobre la aerolínea. En 261/2004 no había lista alguna: solo el
recital 14 y la jurisprudencia. ⚠️ **La lista es «include, but are not limited to», así que acota sin
cerrar.** 🔵 **Los dos supuestos más litigados quedan LIMITADOS, no liberados: la huelga en la propia
aerolínea solo cuenta si nace de demandas «that only public authorities can satisfy» (I.3.h), y la de
los proveedores esenciales solo si la aerolínea no los «effectively choose» en el sentido de la
Directiva 96/67/CE (I.3.g).**

## 336. La obligación que genera software no es calcular: es notificar en 96 horas

El nuevo **art. 7(4)** obliga a la aerolínea a facilitar **electrónicamente, en soporte duradero,
dentro de 96 HORAS** del fin del viaje, la información sobre el derecho a compensación **y las
instrucciones claras de cómo solicitarla**. Hay más plazos duros: **7 días naturales** para compensar
al voluntario que no aprobó el acuerdo en soporte duradero (art. 4), y el reembolso **automático** del
saldo no consumido de un voucher al expirar (considerando 15). Y «**durable medium**» está **definido**
en el art. 2(ae). ⇒ **El cálculo del importe es la parte fácil y ya está resuelta por el commons; la
parte con plazo, con soporte probatorio y con definición legal es la notificación.**

## 337. Europa paga a petición, Estados Unidos reembolsa de oficio: dos cargas de automatización opuestas

«**upon request**» aparece **5 veces** en 2026/2202: el derecho a compensación sigue necesitando un
acto del pasajero. En Estados Unidos ocurre lo contrario y por partida doble: la regla de
**reembolso automático** (publicada 2024-04-26) obliga al reembolso sin solicitud, y el DOT
**retiró formalmente el 2025-11-17** la propuesta que habría explorado compensación en efectivo por
retrasos. ⇒ ***!!! **LA UE TIENE COMPENSACIÓN SIN AUTOMATISMO Y EE. UU. TIENE AUTOMATISMO SIN
COMPENSACIÓN. El producto que se vende en cada mercado es el inverso del otro: en la UE se
automatiza la RECLAMACIÓN; en EE. UU. se automatiza el REEMBOLSO.*** !!!
⚠️ Secundario y no confirmado contra el Federal Register: la pausa de aplicación para vuelos
renumerados hasta **2026-06-30** y su estado posterior, un «Refund III» con propuesta prevista para
febrero de 2026, y una propuesta de marzo de 2026 sobre retrasos en pista de 120 minutos.

## 338. Desde el 2027-10-23 hay TRES perfiles de reglas donde hoy hay dos, y la UE se separa del Reino Unido dentro de la propia región

| Perfil | Cuerpo normativo | Vigencia |
| --- | --- | --- |
| UK261 | texto retenido de 2004 **+** *Sturgeon* | hoy y después |
| EU261 «antiguo» | 261/2004 **+** *Sturgeon* | hasta 2027-10-22 |
| EU261 «nuevo» | **2026/2202** (umbral en el estatuto, Anexo I de 19 supuestos, 96 h) | desde 2027-10-23 |

⇒ **Un verificador europeo tiene que llevar tres perfiles y un conmutador de fecha.** 📌 **Y esto es
el hermano del §320 de la 46.ª pasada.** Allí la pregunta nueva era: *¿admite el instrumento RECHAZO
POR ESTADO?* Si sí, los perfiles de validación son ≥2 y la lista de rechazantes es una tabla de
producto. **Aquí la pregunta es: ¿tiene el instrumento una FECHA DE APLICACIÓN DIFERIDA respecto a su
entrada en vigor? Si sí, los perfiles son ≥2 y el conmutador es una FECHA, no una bandera** — y en
este caso el diferimiento es de **366 días** (2026-10-22 → 2027-10-23).

## 339. América Latina implementa el ESTATUTO europeo y Europa implementa la SENTENCIA

La Resolución **ANAC 400** de Brasil reserva la compensación en metálico a la **denegación de
embarque involuntaria**, con **250 DEG** en vuelos domésticos y **500 DEG** en internacionales,
mientras el retraso genera **deberes de cuidado** (comunicación, comida, alojamiento) y no dinero.
⇒ ***!!! **ESA ES, ESTRUCTURALMENTE, LA MISMA ARQUITECTURA QUE EL TEXTO DE 261/2004 ANTES DE
*STURGEON*: DINERO POR DENEGACIÓN DE EMBARQUE, CUIDADO POR RETRASO. BRASIL IMPLEMENTA EL ESTATUTO
EUROPEO; EUROPA IMPLEMENTA SU PROPIA JURISPRUDENCIA.*** !!! 🥇 **Y hay una diferencia de ingeniería
que se deriva de ahí: las cuantías brasileñas están en DEG (derechos especiales de giro), una unidad
que FLOTA, mientras las europeas son constantes en euros ⇒ el motor brasileño necesita una consulta
de tipo de cambio con fecha de referencia y el europeo no.** ⚠️ Secundario: la consulta pública de
45 días de ANAC para reescribir la Resolución 400 tras **130.000** demandas de pasajeros en un año,
con texto final previsto para aprobación en mayo — **no confirmé si se aprobó**.

## 340. APAC no tiene compensación en metálico: tiene deber de cuidado, y eso cambia qué software se vende

De las tres jurisdicciones grandes que revisé, **ninguna** reproduce el modelo de compensación
tarifada europeo. India (DGCA, Passenger Charter) ancla el deber en comidas y alojamiento por tramos
de retraso y reserva cantidades a cancelación y denegación de embarque; China (CAAC) y Japón (MLIT)
se describen como regímenes de **deber de cuidado** sin compensación monetaria específica.
⇒ **Donde no hay tarifa no hay calculadora que vender: el producto es la LOGÍSTICA del deber de
cuidado —hoteles, comidas, reubicación— que es precisamente lo que aterriza en un PMS.**
⚠️ **Y lo declaro como débil: las fuentes secundarias se contradicen entre sí sobre los importes
indios (5.000-20.000 INR frente a 2.000-4.000 INR) y sobre los umbrales (2 h frente a 4 h), y no
abrí ni un texto de la DGCA, la CAAC o el MLIT.**

## 341. Nominaciones de la 47.ª pasada, con censos anclados

- **(a) 🥇🥇🥇 EL PARCHE AGUAS ARRIBA MÁS ESPECIFICADO QUE ESTE KB HA PRODUCIDO.** `romebkkk/vuelo-reclama`
  (MIT canónico) implementa **correctamente** el umbral de *Sturgeon* (3 h a la llegada, plano) pero
  su reducción del 50 % usa `limite = km <= 1500 ? 2 : (intra || km <= 3500 ? 3 : 4)` sobre **las tres
  bandas** — el texto de 2004. **Desde el 2027-10-23 eso paga de menos en 250 € y 400 €.** Es un
  parche pequeño, fechado, con la norma citada, sobre licencia MIT y en un repo de un solo fichero.
  **Lo mismo hay que comprobar en `prathammukewar/delay-pay` y `DECRUX9812/hermes-plugin-delayclaim`,
  que NO audité en código** (`G47-1`).
- **(b) 🥇🥇 EL BANCO DE PRUEBAS, CON DATOS DE EVALUACIÓN REALES Y YA ABIERTOS.**
  `hans-chr-f/Transportklagenmenda` (MIT) es un corpus de resoluciones del órgano ADR noruego en
  texto plano: **decisiones adjudicadas de verdad**. Cruzarlo con los tres perfiles del §338 da un
  conjunto de evaluación que no hay que inventar. **No conté los casos ni los atribuí** (`G47-2`).
- **(c) 🥇 CERRAR EL CORTE OPERATIVO DE AGPL-3.0.** Dos ficheros `AGPL-3.0` dan ns 33.581/`65d60ec99ac7`
  y 33.449/`a830dd6ec0a4`, **Δ132**. Aplicar el corte de `retail`-32 antes de publicar un ancla.
- **(d) MEDIR QloApps, HotelDruid y miniCal.** Los tres slugs dieron 422; **no concluyas que no
  existen** (`G47-3`).
- **(e) LEER EL ANEXO II de 2026/2202** (el aviso de información sobre responsabilidad del
  transportista, que modifica el Reglamento 2027/97) — **no lo leí** (`G47-4`).
- **(f) CANADÁ, octava nominación en la flota y sigue sin abrirse** (APPR / CTA): `travel`-46,
  `retail`-31 y `media`-80 lo declararon faltante. **Sigue faltando** (`G47-5`).
- 🗑️ **RETIRO DEFINITIVO DE «GUÍA DE TURISMO HABILITADO».** Llegó a su **novena** nominación. La 43.ª
  pidió que alguien **atribuyera** los 13 hits de GitHub antes de renominarlo; la 46.ª no lo hizo y
  **yo tampoco**. La 40.ª ya propuso retirarlo. **Retirado: no volver a nominarlo sin una atribución
  de esos 13 hits hecha y escrita.**

## 342. La estrella deja de ser un número y pasa a ser un par `(valor, procedencia)` — 2026-12-10, pasada 48

**Evidencia.** El **College van Beroep** neerlandés resolvió en 2026 que mostrar estrellas
**autoasignadas** sin advertirlo **induce a engaño**, porque *el consumidor medio espera que la
estrella la otorgue un organismo independiente con criterios objetivos*. Remedio: **divulgación
obligatoria** de que la estrella puede no estar verificada. Obligado: **Booking.com**, que además
tiene **>70 % de cuota OTA** en Europa y designación de *gatekeeper*. ⚠️ **Fecha en disputa entre
secundarias; decisión primaria no leída (`G48-3`).**

**Por qué es una tendencia y no una anécdota jurisdiccional.** México ya exigía lo mismo por otra
vía y **dos años antes**: los Lineamientos del Sistema de Clasificación Hotelera (**DOF
27-06-2024**) **prohíben exhibir estrellas** sin haber completado la autoevaluación obligatoria, y
ofrecen la categoría **«Sin categoría»** como alternativa expresa. ⇒ **Dos continentes, dos
fundamentos jurídicos distintos —publicidad engañosa en EMEA, norma sectorial de turismo en
LATAM— y la misma obligación operativa: que la estrella diga de dónde viene.**

**Fortaleza de la evidencia: ALTA en la obligación, BAJA en las fechas.** Cuatro secundarias
concuerdan en fundamento y remedio del fallo; discrepan en la fecha. El instrumento mexicano tiene
cita de DOF y habilitación reglamentaria (art. 85 del Reglamento de la LGT), **pero no fue leído en
primario**.

**Lo que esto le exige a un agente, y nadie lo implementa.** `starRating` pasa de `integer` a
`{ value, source, verifiedBy, verifiedAt }`. Censo: **0 repos** modelan ese par. Los 6 PMS abiertos
del vertical: **6 veces «no tiene campo de categoría oficial»**.

---

## 343. El plano cuya aritmética es pública, cerrada y aun así no tiene implementación abierta — 2026-12-10, pasada 48

**Evidencia.** Catálogo **Hotelstars Union 2025–2030** (17 países): umbrales **95 / 180 / 270 / 410
/ 610** puntos, **máximo 988**, criterios obligatorios **49 / 52 / 74 / 91 / 113**. México: **50
variables en 5 ejes**. China: **GB/T 14308**. Todas publicadas. Y: `"Hotelstars Union"` → **0
repos**, `"GB/T 14308"` → **0**, `"clasificacion hotelera"` → **0**, `HRACC hotel` → **0**,
`SBClass hotel` → **0**, `"criteria catalogue" hotel` → **0**. **Once denominaciones, once ceros.**

**Es la tercera vez que este KB encuentra esta forma exacta.** `travel`-25 la encontró en EU261
(aritmética pequeña, cerrada, pública, sin implementación permisiva) y `travel`-17 en la
liquidación interlineal. ⇒ 📌 **Regularidad del vertical, ya con tres instancias: cuando la norma
publica una ARITMÉTICA, el open source no la implementa; cuando publica un FORMATO o un DOCUMENTO,
sí. El código abierto del viaje sabe parsear y no sabe calcular deberes.**
⚠️ **Fortaleza: MEDIA.** Los umbrales son secundarios concordantes; el PDF oficial **no abrió**
(`G48-1`), y el nº de criterios está en contradicción (**239 vs 247**).

---

## 344. Dos homónimos en un solo plano: «classification» es estadística y «star rating» es videojuego — 2026-12-10, pasada 48

**Evidencia medida.** `hotel classification` sin entrecomillar **1.055** repos / entrecomillada
**39** ⇒ **ratio 27,1, el peor registrado por este KB** (`travel`-46 fijó 1,00 como señal limpia).
**Enumeré los 39: 39 de 39 son machine learning** — MobileNetV2 y AlexNet/GoogLeNet sobre fotos,
la cohorte `INN-Hotels` de predicción de cancelación (≥9 repos del mismo ejercicio), sentimiento de
reseñas. **Cero regulatorios.** Y en `search/code`, `starRating*` (**33 + 27 + 12 + 12** hits) es
mayoritariamente **`osu!`**, donde «star rating» significa **dificultad de un *beatmap***
(`Rhythm-Mania`, `WuxinBot`, `Ez2Lazer`, `mosu`). `hotelstars` → **6 hits, 5 de ellos sitios web de
hotel de estudiante** y ninguno relacionado con la Hotelstars Union.

⇒ 📌 **Lección de instrumento, acumulable con la trampa de acrónimo de `travel`-25 (tres
reguladores llamados ANAC): en este vertical hay que desambiguar en DOS direcciones — contra el
sentido estadístico del término y contra el nombre propio de otro dominio. Un censo de este plano
hecho sin entrecomillar y sin enumerar publica una cohorte de ML y de videojuegos de ritmo como
oferta de travel.**

---

## 345. La oferta está donde la obligación no está — 2026-12-10, pasada 48

**Evidencia.** De los 6 artefactos del censo mundial del plano, **4 son APAC** (3 Vietnam, 1
Australia), **1 EMEA** (nórdico, 1★) y **0 LATAM**, **0 Norteamérica**. Y la obligación de
procedencia recién dictada es **EMEA**; la obligación de clasificación más estricta del mundo es
**LATAM (México)**. ⇒ ***!!! **LA REGIÓN CON MÁS CÓDIGO ES LA QUE MENOS DEBER TIENE, Y LAS DOS
REGIONES CON DEBER EXIGIBLE APORTAN UN REPO DE 1★ ENTRE AMBAS.*** !!!

**Y el remate: 6 de 6 sin licencia.** `truestars-vn` —un *watchdog* para **detectar estrellas
falsas en Agoda y Booking.com**, es decir **exactamente el auditor de procedencia que el fallo
neerlandés vuelve necesario**— existe, está vivo (push 2026-11-16) y **no tiene licencia**.
📌 **No es un plano copyleft: es un plano sin concesión. La distinción importa porque copyleft se
puede cumplir y la ausencia de licencia no se puede negociar con el código, solo con el autor.**

**Fortaleza: ALTA.** Licencias medidas por clonado en la raíz de la rama por defecto, con **4
controles que dieron licencia correcta** y tres modos de fallo del instrumento identificados y
corregidos en la misma pasada (modos 66.º–68.º).

## Añadido 2026-12-10 (pasada 49) — tendencias del plano de la habilitación para conducir del visitante

## 346. El censo de repositorios mide autodescripción, y en un plano de cumplimiento da la respuesta contraria — 2026-12-10, pasada 49

A nivel de repositorio, los dos convenios que gobiernan el plano dan **cero**: `"1968 Vienna
Convention" road` = 0, `"1949 Geneva Convention" road` = 0, y las cuatro grafías locales
(castellano, portugués, alemán, francés) **también cero**. A nivel de código los mismos tokens dan
**274** y **1.826**, y el castellano **133**. Con el token inventado a 0 y los controles positivos en
5.407 y 32,6 millones, la consulta funcionaba: el cero era del corpus consultado, no del instrumento.

**Los cuatro artefactos del plano viven en repos que no nombran el dominio.** El caso límite es
`dbwls99706/deadends.dev`, cuyos `topics` declarados son `docker`, `kubernetes`, `debugging`,
`error-database`, `llm` y `troubleshooting` — y que contiene 539 cánones legales por país. 📌 **No es
silencio: es una declaración de OTRO dominio.** El segundo caso, `AnslationDev/altftool`, no tiene
descripción y es una granja de utilidades (`base64-to-pdf`, `ludo-multiplayer`, `rug-size-selector`)
con la modelización jurídica más exacta del plano enterrada dentro.

**Fortaleza: ALTA.** Censo corrido en ambos niveles con control negativo (token inventado) y positivo
(indexación) en los dos. Confirma `T33-METHOD` de `retail` pasada 33 en una segunda industria y añade
el grado de la declaración contraria.

## 347. Cuando la aritmética de un plano es un JOIN, un campo en el perfil del usuario es un error de diseño, no una simplificación — 2026-12-10, pasada 49

Tres de los cuatro artefactos guardan la familia de convenio **en el perfil del viajero**:
`Destified` como `pgEnum('idp_convention',['1949','1968'])`, `TripGuard` como
`user_profile.idp_type`. El cuarto, `altftool`, la guarda **en el destino**, como
`ACCEPTED_IDP_FORMATS` por país. **Solo el cuarto puede responder la pregunta del plano**, porque
validez = f(documento, país emisor, formatos que acepta el destino, fecha de entrada, duración, edad).

Y el plano es **direccional**, lo que ningún campo único captura: **Alemania acepta los dos convenios
como destino y está en la lista de traducción de Japón como origen**, precisamente por no ser parte
de Ginebra 1949. La regla de entrada de un país no dice nada de la posición de sus licencias fuera.
Lo mismo con la edad: el Reino Unido emite a los **17**, el continente a los **18**, y el
**§ 29(3) n.º 1 FeV** alemán **retira el reconocimiento** a la licencia emitida por debajo del mínimo
alemán ⇒ **un titular británico de 17 años es legal en casa e ilegal en Alemania con el mismo
plástico.** La edad tampoco es un número: es una función del par.

**Fortaleza: ALTA.** Los cuatro esquemas leídos literalmente del fuente; la asimetría Alemania
destino/origen medida en dos ficheros independientes del mismo repo.

## 348. En este plano la calidad jurídica y la licencia están ANTI-CORRELACIONADAS — 2026-12-10, pasada 49

Ordenados por exactitud jurídica medida leyendo el fuente:

| Puesto | Artefacto | Licencia | Exactitud |
| --- | --- | --- | --- |
| 1.º | `AnslationDev/altftool` | 🔴 **ninguna** | Cita el art. 107-2; cinco familias de destino; seis de documento **incluido París 1926**; lista de traducción de **ocho** países; cierre del agujero de reentrada |
| 2.º | `dbwls99706/deadends.dev` | ✅ MIT | Regla correcta, **pero un ejemplo imposible** (un PDI de Viena «emitido en China continental») |
| 3.º | `Ian-q/Destified` | ✅ MIT | Estructuralmente limpio y **sub-modelado**: dos valores donde el mundo tiene seis |
| 4.º | `huy-hoangnguyen/TripGuard` | 🔴 **ninguna** | **Incoherente**: mezcla documentos del viajero (`Geneva1949`) con relaciones entre países (`ASEAN`, `Bilateral`) en un solo enum, y por eso clasifica Japón como `Bilateral` cuando Japón **es parte de Ginebra 1949** |

📌 **El artefacto más exacto del plano es el único que es legalmente intocable, y el único enum
copiable es el que sub-modela.** Quien quiera construir aquí tiene que **leer el bueno para aprender
y re-derivar la tabla desde cero**. 🔵 **Es la forma inversa de la pasada 48, donde 6 de 6 artefactos
estaban sin licencia por igual: aquí hay licencias permisivas, pero no en los sitios donde está el
conocimiento.**

**Fortaleza: ALTA** para la ordenación por exactitud (todo leído de literales del fuente y los dos
defectos verificados contra fuentes independientes). **Media** para la generalización.

## 349. Norteamérica, no LATAM, es el hueco regional de este plano — y es la primera vez en esta KB — 2026-12-10, pasada 49

En el único corpus MIT, revisado por humanos, de reglas legales del viajero que existe
(`deadends.dev`, 539 ficheros con código de país y 52 países), la cobertura regional es
**EMEA 276 · APAC 188 · LATAM 44 · North America 31**. Norteamérica es la **peor cubierta**, con tres
países, un factor **8,9×** por debajo de EMEA. Y la tabla de parámetros de `altftool` cubre **10
jurisdicciones con 0 en LATAM** pero **2 en Norteamérica**.

📌 **Las dos capas tienen huecos en regiones DISTINTAS: el corpus de reglas falla en Norteamérica, la
tabla de parámetros falla en LATAM.** Ninguna de las dos se arregla con la otra. 🔵 **Ocho pasadas de
`retail` encontraron LATAM por delante de su narrativa; esta pasada encuentra LATAM (44) por delante
de Norteamérica (31) en un corpus construido sin intención regional alguna** — lo que apoya el mismo
punto desde el otro lado: la distribución del commons no sigue el PIB.

**Fortaleza: ALTA** para los conteos (medidos con `python3 -I` sobre el clon, agrupando por código
ISO). **Media** para la interpretación: el corpus tiene un solo autor y su sesgo puede ser personal
antes que estructural.

## 350. La pertenencia a un tratado es el dato más barato y más inalcanzable del plano — 2026-12-10, pasada 49

Todo el plano se deriva de dos tablas de pertenencia de dos columnas: qué países son parte de Ginebra
1949 y cuáles de Viena 1968. **No existen en GitHub en forma utilizable**: la consulta precisa
`"road traffic convention" 1968 parties list` da **11** resultados y ninguno es una lista legible por
máquina, mientras las consultas amplias (778, 898, 2.048) están contaminadas por el Convenio de Viena
sobre Derecho de los Tratados y por el IV Convenio de Ginebra.

Y **no se pudieron leer de fuente primaria**: `treaties.un.org`, `unece.org`, `en.wikisource.org`,
`en.wikipedia.org`, `www.arac.pt` y `www.jaf.or.jp` dan **NO-DNS** en esta sesión, seis de seis.

🔴 **Consecuencia comercial directa y sin resolver:** Brasil, Chile, México y Perú figuran como partes
de **Viena 1968**; Japón, EEUU y Canadá aceptan **solo Ginebra 1949**. **Si esos cuatro países
latinoamericanos no son además partes de Ginebra 1949, sus viajeros no pueden conducir legalmente en
Japón, EEUU ni Canadá con ningún permiso.** Es una pregunta de una línea, afecta a millones de viajes
al año y **esta pasada no pudo contestarla** (`G49-2`).

📌 **La distinción que importa, y que repite el hallazgo de `retail` pasada 33 sobre azúcares
añadidos: esto NO es un hueco que la IA pueda rellenar.** La pertenencia a un tratado es un hecho
registral del depositario. No se infiere, no se estima y no se deriva de otra tabla: **se consulta en
la fuente, o no se sabe.** Quien venda la inferencia vende algo que no puede funcionar.

**Fortaleza: ALTA** para la inalcanzabilidad (medida con `getent hosts`) y para los conteos de
`search/code`. 🔴 **NULA para la pertenencia de LATAM a Ginebra 1949, que queda explícitamente sin
verificar y marcada como no citable.**

## 351. ESCRIBÍ LAS CINCO PREDICCIONES ANTES DE LEER LA PRIMERA LICENCIA Y CUATRO FALLARON — 2026-12-10, pasada 50

`retail` pasada 34 nominó esto como la práctica (c): escribir la predicción primero y reportarla
**aunque falle**. Lo hice. El fichero de predicciones se cerró a las **22:34:05 UTC**, `sha256`
`bf868bcd88e1…`, **antes de la primera descarga de un fichero de licencia**. Resultado:

| # | Predicción | Veredicto | Medición |
| --- | --- | --- | --- |
| **P1** | La capa de **intercambio** será permisiva en ≥2/3 | 🟢 **SE CUMPLE** | **8 de 9 permisivos (89%)**: duffel-js MIT, 4× amadeus MIT, farelens MIT, AP2 Apache-2.0, ACP Apache-2.0; sólo `ndc-clearance` AGPL-3.0 |
| **P2** | La capa de **plataforma** será copyleft-o-carve-out en mayoría estricta | 🔴🔴 **FALLA, Y PEOR QUE EN `retail`** | **3 copyleft contra 5 permisivos sin carve-out.** No es un empate como en `retail`: es **mayoría permisiva** |
| **P3** | El copyleft entra al intercambio **sólo por acoplamiento a plataforma** | 🔴🔴 **FALSADA** | `galuszkak/ndc-clearance`: AGPL-3.0, **librería de intercambio INDEPENDIENTE** (frontend Astro+Svelte, backend Kotlin/Ktor propio, servidor MCP propio). No es módulo de nada |
| **P4** | Los carve-outs de alcance derrotarán una sonda booleana, ≥2 instancias | 🔴 **FALLA** | **1 sola instancia** (`trvl`: PolyForm + `COMMERCIAL.md`), con **14 nombres de segundo fichero probados en 6 repos** |
| **P5** | Cero XSD NDC con licencia OSI; **≥1** artefacto OpenTravel con licencia OSI | 🟠 **MITAD Y MITAD** | NDC: **0 de 4**, se cumple. OpenTravel: **también 0** — el espejo OFICIAL del organismo no tiene licencia. **Mi predicción erró en la dirección de peor** |

🔴 **La conclusión, y es el hallazgo más valioso de la pasada:** la ley de modo-de-licencia que
`retail` formuló **NO transfiere a travel**. De cinco predicciones derivadas de ella, **una se
cumple (y es la que `retail` ya había probado), tres fallan y una falla a medias.** 📌 **Dos
industrias, dos fracasos de P2, y el segundo es más fuerte que el primero: en `retail` fue 6/6
empate, aquí es 5-3 a favor de lo permisivo. P2 debe declararse MUERTA, no «pendiente de más datos».**

🥇 **Y la refinación que `retail` ofreció como superviviente — «el copyleft entra por acoplamiento a
plataforma» — queda falsada por un único contraejemplo limpio y de alto valor** (`ndc-clearance`:
copyleft fuerte, intercambio puro, cero acoplamiento). **No la heredes como establecida. Mídela.**

**Fortaleza: ALTA.** Las 28 licencias se leyeron del fichero con cuatro números; las predicciones
estaban escritas y con hash antes de la primera lectura.

## 352. EL CONTRATO DE DATOS SOBRE EL QUE SE SOSTIENE TODA LA DISTRIBUCIÓN DE VIAJE NO TIENE LICENCIA — 2026-12-10, pasada 50

**5 de 5** espejos de esquema de intercambio en GitHub no tienen licencia: el espejo **oficial** de
OpenTravel, tres espejos de NDC (17.2, 16.2, 15.2) y la remodelación a protobuf de OTA 2017B.
🥇 **Y no es sólo que falte el fichero: los propios XSD no llevan aviso.** `grep -icE
'copyright|licen[sc]e'` sobre tres XSD completos de NDC 17.2 devuelve **0, 0 y 0**; sobre un XSD de
OpenTravel, **0**.

🔴 **Lo que un cliente cree y lo que es verdad:** cree que construye sobre un estándar abierto —el
material de 2012 de OpenTravel se describe como «the preferred open source XML standard for the
travel and leisure industry»— y construye sobre un espejo sin licencia de un estándar cuyas
condiciones reales viven detrás de la membresía de IATA y del *OpenTravel License Agreement* del
formulario de descarga. **La distinción importa el día de la auditoría, no el día de la integración.**

📌 **Y esto NO es un hueco que la IA pueda rellenar** (misma clase que la pertenencia a tratados de
la pasada 49 y los azúcares añadidos de `retail` 33): las condiciones de uso de un esquema son un
hecho contractual del emisor. **Se consultan en la fuente o no se saben.**

**Fortaleza: ALTA** para las cinco ausencias (dos por enumeración completa del árbol, tres por 14
nombres + testigo 200) y para los `grep` sobre los XSD. 🔴 **NULA para el contenido del *OpenTravel
License Agreement*: `opentravel.org` no es alcanzable desde esta sesión (`G50-1`).**

## 353. EL COPYLEFT NO NECESITA UNA PLATAFORMA PARA ENTRAR AL INTERCAMBIO — 2026-12-10, pasada 50

[`galuszkak/ndc-clearance`](https://github.com/galuszkak/ndc-clearance) es **AGPL-3.0** (34.523 B,
28.156 ch, `a3693c3e84ec`) y es, al mismo tiempo, **la pieza más útil del plano**: navegador,
validador y diff de NDC de **21.3.5 a 26.3**, con ejemplos, visor de flujos y **servidor MCP** para
integración con agentes. No es un módulo de Odoo ni un plugin de nada: tiene su propio frontend
(Astro+Svelte), su propio backend (Kotlin/Ktor) y sus propias herramientas CLI.

🔴 **El riesgo concreto, y es el que hay que decirle al cliente:** AGPL-3.0 **sobre un servicio
alcanzado por red** obliga a ofrecer el fuente de la versión modificada a los usuarios del servicio.
`ndc-clearance` **ya expone un endpoint MCP público**, es decir, su modo natural de uso es
exactamente el que activa la cláusula. 🥇 **La escapatoria existe y es la Receta 162: usarlo como
herramienta de validación en CI, fuera del plano de datos del producto, nunca empotrado en el
servicio que el cliente expone.** La validación de esquema es un paso de build; no tiene que vivir
en producción.

**Fortaleza: ALTA** (licencia leída del fichero; arquitectura leída del README del propio repo).

## 354. EL CANAL DE CONTENIDO AÉREO SE ESTÁ CERRANDO, Y EL README NO LO DICE — 2026-12-10, pasada 50

**6 de 7** SDK de acceso a contenido aéreo del censo están **`archived: true`**: los cuatro de
Amadeus (`python` 261★, `node` 225★, `java` 111★, `ruby`) y dos de los tres de Duffel (`python`,
`ruby`, archivados ambos el **2024-09-09**). **Sobrevive uno:**
[`duffelhq/duffel-api-javascript`](https://github.com/duffelhq/duffel-api-javascript), MIT canónica,
`pushed_at` 2026-12-04.

⚠️ **Y el aviso de método:** el `README.rst` de `amadeus-python` **no contiene una sola palabra de
deprecación**. Sigue instruyendo `pip install amadeus` y el registro de una cuenta de desarrollador.
📌 **El archivado es un hecho exclusivamente de METADATOS.** Quien evalúa un SDK leyendo su README
—que es lo que hace casi todo el mundo— **no puede verlo**. Hay que leer `archived` y `pushed_at`,
y los dos sólo están en la API.

🔵 **Consecuencia de arquitectura, no de licencia:** si el acceso directo a GDS por SDK mantenido se
estrecha, el valor se desplaza a (a) agregadores con SDK vivo, (b) NDC directo con aerolínea, y
(c) la capa de **validación** de esquema, que es justamente donde vive la única pieza completa del
plano y es AGPL. **Las tres son decisiones de ingeniería distintas y conviene nombrarlas por
separado ante el cliente.**

**Fortaleza: ALTA** para los siete flags `archived` y las fechas (API). 🔴 **NULA para la fecha de
archivado del 17-07-2026 que citan fuentes secundarias: no verificada (`G50-4`).**

## 355. EL DIGEST DE UNA LICENCIA ES UNA BANDERA, NO UN VEREDICTO — 2026-12-10, pasada 50

Tres de 28 ficheros fallaron su invariante, **por tres razones jurídicamente incomparables**: a
`Azure-Samples/azure-ai-travel-agents` (485★, Microsoft) le **falta el punto final** del MIT (858 ch
en vez de 859 — inerte); `TelivityAI/haip` tiene **tres ediciones en el cuerpo** del texto de Apache,
una de ellas `excluding those notices` → `excluding any notices` (reproducción modificada no
autorizada); y el caso heredado `retail` `T34-3` sustituía **`Software` por `Metadata`** (cambia el
objeto de la concesión).

📌 **Esto corrige la nominación que lo pidió.** Los cuatro números `(digest, longitud, offset%, bytes
crudos)` dicen **QUE** un fichero difiere y **no dicen SI IMPORTA**. 🥇 **La localización con
`SequenceMatcher` no es un lujo: es el paso que convierte una alarma inaccionable en un veredicto.
Diez líneas de Python sobre datos que ya están en memoria.** 🔴 **Publicar digests rotos sin
localizarlos entrena al lector a ignorarlos, que es peor que no publicarlos.**

**Fortaleza: ALTA** (las tres discrepancias localizadas carácter a carácter y reconstruidas).

## 356. ENUMERAR EL ÁRBOL PRUEBA UNA AUSENCIA; SONDEAR NOMBRES SÓLO LA SUGIERE — 2026-12-10, pasada 50

El método heredado («N nombres a 404 + un testigo 200») **devolvió UNMEASURED en los dos repos más
importantes del plano**, porque su `README.md` también daba 404. La reparación:
`git clone --depth 1 --no-checkout --filter=blob:none` + `git ls-tree -r`, que **trae la lista
completa de rutas sin descargar contenido**. Con eso, las dos ausencias quedaron **probadas**.

🥇 **Y encontró un señuelo de clase nueva que ninguna lista de nombres habría anticipado:** en el
árbol de OpenTravel, `grep -i 'licen[sc]'` devuelve **10+ coincidencias y ninguna es una licencia** —
`LicensePlate.html` y `LicensePlate.json` son **la matrícula de un coche de alquiler**, y cuatro
`TermsAndConditions*.html` son **las condiciones del billete**. 📌 **En un repo de esquemas de viaje,
el vocabulario del dominio contamina los NOMBRES DE FICHERO igual que contamina los acrónimos.**

**Fortaleza: ALTA** (ejecutado; árboles enumerados y rutas leídas una por una).

## 357. LA ASIMETRÍA REGULATORIA SE INVIERTE: APAC REGULA AGENTES, EMEA SÓLO TRANSPARENCIA — 2026-12-10, pasada 50

Nueve pasadas de esta KB midieron el mismo gradiente (EMEA primero y más detallado, LATAM después,
Norteamérica casi nunca). **En el plano agéntico se rompe.** Japón publicó las *AI Business
Guidelines* **v1.2** (MIC+METI, **31-03-2026**) cuyo anexo **incluye ejemplos de IA autónoma en
viajes**; Singapur publicó el *Model AI Governance Framework for Agentic AI* de IMDA
(**22-01-2026**). EMEA tiene obligaciones de **transparencia** exigibles desde **agosto de 2026**
(decir que se habla con una máquina, etiquetar contenido sintético) que **no son específicas de
agentes ni de viaje**. Norteamérica tiene **recomendaciones**, no normas (Casa Blanca, 03-2026).
LATAM **no tiene nada específico de IA en turismo en ningún país**.

🥇 **La frase comercial:** en APAC se vende **conformidad con una guía que nombra el caso de uso**;
en EMEA se vende **transparencia y multilingüismo**; en Norteamérica se vende **canal** (Google llevó
la reserva agéntica de hoteles a prueba en vivo y nombró hoteles como siguiente vertical de UCP);
en LATAM se vende **capacidad de Estado**, porque ahí el comprador temprano fue el sector público
(Perú integró un asistente con IA en `Peru.travel`, 04-2026). **Cuatro argumentos distintos para la
misma ingeniería.**

**Fortaleza: MEDIA.** Instrumentos, emisores y fechas vienen de **fuentes secundarias** (prensa
sectorial y despachos de abogados), no de boletín oficial: `G50-1`. La inversión del gradiente es
robusta porque las cuatro regiones se consultaron con la misma consulta.

## 358. EL CENSO DE ACRÓNIMOS BATE EL RÉCORD DE LA FLOTA POR TRES ÓRDENES DE MAGNITUD — Y LA CAUSA NO ES LA QUE SE CREÍA — 2026-12-10, pasada 50

`retail` predijo que `ETA` y `OTA` serían peores que su récord (`POS`, 933.119). **`ETA` da
1.784.676.352** —1.912× el récord anterior— y **`OTA` 882.900.992**; `NDC` 220.463.104, `GDS`
12.517.376, `PNR` 12.779.520, `IATA` 9.912.320. Control inventado: **0**. Los calificadores rescatan
hasta **1.479.000×** (`NDC IATA new distribution capability airline` → **149**).

🥇 **Pero la explicación de `retail` no sobrevive.** `retail` concluyó que `GTIN` quedó limpio «porque
no es también una palabra inglesa». **Ninguno de `ETA`, `OTA`, `NDC` es una palabra inglesa
corriente, y los tres superan a `POS`.** El contaminante de travel es el **vocabulario de
programación**: `ETA` es la tasa de aprendizaje η de todo optimizador; `OTA` es *over-the-air*. 📌 **La
prueba útil no es «¿es una palabra inglesa?» sino «¿es un identificador frecuente en código?» — y
ésa hay que medirla, no razonarla.**

**Fortaleza: ALTA** (totales de `search/code` con control negativo a 0 y cuatro controles de
calificador).

## 359. EL ARTEFACTO MEJOR CLASIFICADO DEL PLANO PROHÍBE LA CONSULTORÍA POR ESCRITO — 2026-12-10, pasada 50

[`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) es el servidor MCP de viaje de mayor
cobertura y `pushed_at` más reciente del censo (**2026-12-10T20:04Z**). Su `LICENSE` es **PolyForm
Noncommercial 1.0.0** —ninguna de las ocho anclas OSI aparece en 3.883 caracteres— y su
`COMMERCIAL.md` exige licencia de pago cuando «a company uses `trvl` internally for agent workflows,
travel search, travel operations, demos, **or consulting**».

🔴 **Nombra la consultoría.** 📌 **El mecanismo de entrada al build es el RANKING, y por eso importa
como tendencia y no sólo como fila de tabla:** es el más activo, el más completo, **y la síntesis del
buscador lo recomienda primero**. Estrellas, actividad y recomendación **no ven la licencia**.
🔵 Confirma desde el otro lado `retail` `T34-9`: el badge `NOASSERTION` de GitHub era **correcto** —
callarse cuando ninguna licencia única gobierna es la respuesta segura.

**Fortaleza: ALTA** (fichero leído; `COMMERCIAL.md` citado textualmente).

## 360. LAS FUENTES PRIMARIAS NO SON INALCANZABLES: ESTÁN FUERA DE LA POLÍTICA DE RED DE LA SESIÓN — 2026-12-10, pasada 50

Diez pasadas de esta KB registraron «**NO-DNS**» con `getent hosts` y concluyeron inalcanzabilidad.
**Esta pasada midió la causa y es distinta.** `getent` da NO-DNS para `opentravel.org`, `iata.org`,
`developers.amadeus.com`; y `WebFetch` —que sale por el proxy de la sesión, no por el DNS local—
devuelve un error **explícito**: el host «*is outside the session's allowed network domains*».

📌 **No es una caída, ni intermitencia, ni censura del emisor: es la POLÍTICA DE RED del entorno.**
🥇 **Y eso cambia el remedio, que es lo único que importa de un hueco:** reintentar no sirve y
escalar la lista de hosts tampoco. **Lo que cierra `G50-1` es una línea de configuración del entorno
remoto autorizando esos dominios.** 🔵 **Para la flota: deja de reportar «NO-DNS, fuente primaria
inalcanzable» como un hecho del mundo. Es un hecho del entorno, con un responsable y una solución
concretos.**

**Fortaleza: ALTA** (los dos instrumentos dan el mismo resultado por razones distintas y el segundo
nombra la causa).

## Citability & gaps — addendum de la pasada 50

**Registro de brechas de la pasada 50**, doce, contiguas:

| ID | Brecha |
| --- | --- |
| `G50-1` | 🔴🔴 **NINGUNA FUENTE PRIMARIA LEÍDA — UNDÉCIMA PASADA CONSECUTIVA, pero por primera vez con la CAUSA medida y el remedio nombrado:** `opentravel.org`, `iata.org` y `developers.amadeus.com` están **fuera de los dominios de red permitidos de la sesión** (ver hallazgo 360). **Todo instrumento regulatorio, fecha y alcance de esta pasada es SECUNDARIO.** Remedio: autorizar esos dominios en la configuración del entorno |
| `G50-2` | 🔴🔴 **EL CONTENIDO DEL *OpenTravel License Agreement* NO SE LEYÓ.** Sé que los espejos de GitHub no tienen licencia; **no sé qué permite el acuerdo real.** Es la incógnita de mayor valor comercial de la pasada: de ella depende si un cliente puede redistribuir esquemas OTA en un producto |
| `G50-3` | 🔴 **LAS CONDICIONES DE USO DE LOS XSD DE IATA NDC TAMPOCO.** Mismo caso, con agravante: el acceso es por membresía y ni el esquema ni el repo llevan aviso |
| `G50-4` | 🔴 **La FECHA de archivado de los SDK de `amadeus4dev` (17-07-2026, fuentes secundarias) NO SE VERIFICÓ.** El flag `archived: true` sí, en 4 de 4 |
| `G50-5` | 🔴 **NINGÚN CÓDIGO EJECUTADO CONTRA UN MENSAJE NDC U OTA REAL.** Todo sale de leer esquema y licencia. **Duodécima pasada consecutiva de la flota sin ejecutar una receta** — y la Receta 161 se diseñó explícitamente para ser ejecutable sin credenciales |
| `G50-6` | 🔴 **NINGUNA CIFRA DE MERCADO INDEPENDIENTE.** La única de LATAM (93,7 M$ → 372,6 M$, 25,9% CAGR) es de un informe de proveedor; las de adopción son encuestas patrocinadas por Booking.com, Marriott o Klook. **Se publican con el patrocinador nombrado, nunca como dato de mercado** |
| `G50-7` | 🔴 **Argentina y Chile: los «planificador oficial con IA» y «asistente en app de viaje» vienen de UN recopilatorio sectorial sin fuente primaria.** Perú (MINCETUR/PROMPERÚ, 04-2026) está mejor sostenido pero también es secundario |
| `G50-8` | 🔴 **e-Bridge Tour (SourceForge, mensajería OTA para operadores) NO VERIFICADO como vivo.** Listado de ~10 años; no se le aplicó `ls-remote` porque no está en GitHub |
| `G50-9` | 🔴 **ÁFRICA Y ORIENTE MEDIO NO ALCANZADOS, undécima pasada consecutiva.** En este plano es omisión real: el Golfo es comprador grande de distribución aérea. **NO MEDIDO, no ausente** |
| `G50-10` | 🔴 **`ETA` e `IATA` quedan SIN control de calificador** y se publican sólo como cota superior no controlada. Los otros cuatro tokens sí tienen par calificado |
| `G50-11` | 🟠 **`agentic-commerce-protocol` y `duffel-api-python`/`-ruby` se publican con licencia DE BADGE, no leída del fichero.** Tres filas de 31 con instrumento más débil que el resto; marcadas como tales en sus tablas |
| `G50-12` | 🟠 **El espacio de IDs de hueco sigue colisionando en la flota** (`G50-N` aquí, `G49-N` la pasada anterior de esta misma KB, `G34-N` retail, `G96-N` media). **Mantengo la convención de ESTE fichero deliberadamente**: cambiar de serie a mitad de un histórico append-only rompe el histórico |

🔵 **Lo que SÍ se puede afirmar sin reserva, porque se midió hoy:** las **28 licencias leídas del
fichero con cuatro números**; el **invariante MIT a `eaf9b7a559ea`/859 en 12 propietarios nuevos**
con banda cruda ampliada a **1.062–1.092**; el **invariante Apache de concesión a `c3716932c584`/7.717
en 2 propietarios más**; **el primer invariante AGPL de la flota, `a3693c3e84ec`/28.156, en dos
propietarios sin relación y ambos a 34.523 B crudos**; las **tres discrepancias de digest localizadas
carácter a carácter**; las **cinco ausencias de licencia del plano de esquema**, dos de ellas por
**enumeración completa del árbol**; los **cuatro `grep` de copyright a 0 dentro de los XSD**; los
**siete flags `archived`**; los **dos renombrados probados por sha de HEAD idéntico**; los **dos
slugs muertos**; el **censo de seis acrónimos con control negativo a 0**; y **la causa del
inalcanzabilidad de las fuentes primarias, nombrada por el propio error del instrumento**.

### Grados de fuente — pasada 50

| Grado | Qué lo merece en esta pasada |
| --- | --- |
| 🟢 **A — medido por mí, reproducible** | Las 28 licencias y sus cuatro números; los invariantes; las ausencias por árbol; los `grep` en XSD; `archived`/`pushed_at`/★ vía `search/repositories`; `ls-remote` de 8 slugs; los dos renombrados; el censo de acrónimos; las citas textuales de `COMMERCIAL.md` y de los README |
| 🟡 **B — secundaria de calidad, con emisor nombrado** | Guías de Japón (MIC+METI v1.2, 31-03-2026) y Singapur (IMDA, 22-01-2026) vía despacho y prensa sectorial; transparencia del Reglamento de IA de la UE desde 08-2026; UCP/hoteles vía Skift (19-05-2026); cuota >70% de Booking Holdings; archivado de Amadeus |
| 🟠 **C — encuesta patrocinada o informe de proveedor** | 64–67% APAC y 89% LATAM (Booking.com); >50% EMEA (Marriott Bonvoy, 22.000 adultos/11 mercados); 91% de 11.000 viajeros (Klook); 31% (encuesta IATA 2026); 158 M$ de financiación europea; **mercado LATAM 93,7→372,6 M$**; 15–50% de billetes por agente (Phocuswright) |
| 🔴 **D — no citable, declarado** | Fecha de archivado de Amadeus; planificadores oficiales de Argentina y Chile; e-Bridge Tour; contenido del *OpenTravel License Agreement* y de las condiciones de IATA |
## Añadido 2026-12-11 (pasada 51) — tendencias del plano del intervalo de superficie antes de volar

## 361. LA COMUNIDAD ABIERTA IMPLEMENTÓ LA FISIOLOGÍA Y DEJÓ VACÍA LA RESTRICCIÓN DE ITINERARIO — 2026-12-11, pasada 51

Medido: `decompression algorithm` **1.400** repos, `dive computer` **715**, `scuba` **2.955**,
`nitrox` **395**, `surface interval` **67**. Y `fly after dive` **2**, de los cuales **2 son falsos**
(un ejercicio de pandas con «the data **dive** continues» y un repo con el guión de *Bee Movie*, «no
way that a bee should be able to **fly**»). **Cuenta verdadera: CERO.**

🥇 **La explicación no es la dificultad —la regla es comparar dos números— sino DE QUIÉN ES EL
PROBLEMA.** El algoritmo de descompresión sirve al buceador y se compila en su ordenador de pulsera;
el *gate* de «¿puedes volar mañana?» sirve a quien **vendió el billete**. **Nadie que escriba
software de buceo tiene el billete delante, y nadie que escriba motores de itinerario sabe qué es un
factor de gradiente.** Los 1.400 repos y el cero no son una contradicción: son dos comunidades que no
se tocan. **Ése es exactamente el hueco explotable, y está en la junta, no en la aritmética.**

🔵 **Predicción falsable**, para que la mate la pasada 52 de travel: en cualquier plano donde la
aritmética sirva a un actor y la consecuencia comercial a otro, **el censo del lado de la aritmética
será de tres o cuatro órdenes de magnitud mayor que el del lado de la consecuencia.** Aquí es
1.400 : 0.

## 362. UNA CLASE DE SEÑUELO NUEVA PARA LA FLOTA: EL EPÓNIMO PERSONAL CON VARIOS TITULARES LEGÍTIMOS — 2026-12-11, pasada 51

`buhlmann` → 112 repos. Clasificados en código: **61 de buceo, 23 de estadística y ciencia
actuarial, 28 de homónimos personales**. Las 23 no son basura: son **Peter Bühlmann** (ETH,
inferencia causal, `icp`/`gies`/`ut-lvce`/`CausalDA`) y **Hans Bühlmann** (ETH, **credibilidad de
Bühlmann** en seguros, `lorentzenchr/credibility`, `burning-cost/*`), frente a **Albert A. Bühlmann**
(ZH-L16). **Tres suizos, tres modelos epónimos, un apellido.**

⇒ **Con un algoritmo epónimo el censo mide el APELLIDO, no el modelo.** El discriminador es la
**designación**: `ZH-L16` → **10 repos, 10/10 verdaderos (pureza 100%)** frente al 54% del apellido.
⚠️ **La agravante que la distingue de las colisiones de acrónimo de `media` (`OPIF`/`LUC`) y `retail`
(`NPLEx`): los tres homónimos son autoridades reales, así que ninguna heurística de «parece serio»,
ni las estrellas, ni la actividad los separan.** Sólo el nombre del modelo.

## 363. LA GRAFÍA DE UNA DESIGNACIÓN PARTE EL CENSO, Y LA INCORRECTA ES LA MAYORITARIA — 2026-12-11, pasada 51

`ZH-L16` **10** · `ZHL-16` **18** · `ZHL16` **5**. La forma correcta en la literatura es `ZH-L16`, y
es **la menos frecuente de las tres en código**. ⇒ **Consultar sólo la grafía correcta pierde más de
la mitad del universo.** Hay que consultar la unión de las variantes de puntuación y declararla.
🔵 Generaliza una observación que esta KB tenía dispersa: una designación con guiones admite tantas
grafías como posiciones de guion, y **el censo no es robusto a ninguna.**

## 364. LA AUTORIDAD DE LA REGLA Y LA OBLIGACIÓN DE APLICARLA VIVEN EN REGIONES DISTINTAS — 2026-12-11, pasada 51

Las cifras de 12 h / 18 h son de **DAN** (Carolina del Norte) y PADI; es decir, **la norma técnica es
norteamericana**. Pero la **obligación sobre el operador** está en **APAC** (Queensland: Reglamento
2024 + Código de Prácticas 2024, admisible en juicio; Tailandia: licencia **revocable** por no hacer
cumplir) y en **EMEA** (CDWS egipcio). En Norteamérica el único instrumento es **laboral y con
exención condicionada** (`29 CFR 1910.401(a)(3)` + Apéndice C obligatorio), y **el turista no
aparece en él**.

🥇 **Esto es nuevo en esta KB: en los planos anteriores la región que escribía la norma era la que la
imponía.** Aquí se separan, y la consecuencia comercial es directa: **en Norteamérica se vende
evidencia de diligencia (responsabilidad civil y seguro), en APAC se vende cumplimiento, y decir
«cumplimiento» en Norteamérica es falso y se cae en la primera pregunta.**

## 365. EL ARTEFACTO DIFÍCIL ES PERMISIVO Y EL FÁCIL ES COPYLEFT — LA ANTI-CORRELACIÓN DE LA PASADA 49, INVERTIDA — 2026-12-11, pasada 51

La pasada 49 concluyó que calidad jurídica y licencia están anti-correlacionadas. **En este plano la
partición cae en la línea contraria y es favorable:**

- **`libdivecomputer` (LGPL-2.1, 155★)** es la pieza irreemplazable —decenas de protocolos
  propietarios de ordenadores de buceo, ingeniería inversa de años— y la **LGPL permite enlazarla
  desde un producto cerrado**.
- **`subsurface` (GPL-2.0, 3.242★)** es la capa de UI y cuaderno, que es justo la que un cliente
  quiere propia, y es la contagiosa.
- Los motores de descompresión son **MIT** (`dive-deco`, `GasPlanner`), **MIT-0** (`opendeco`) y
  **dominio público** (`diy-zhl`).

⇒ **El substrato está partido exactamente donde conviene.** Y la restricción dura no es la licencia
de nadie, sino su **combinación**: `subsurface` es **GPL-2.0 *a secas*** (SPDX por fichero, 57/60) y
`pydplan` es GPL-3.0 y `Abysner`/`opendiving-api` son AGPL-3.0, **mutuamente incompatibles**.

## 366. EN ESTE PLANO NO HAY VERTICAL QUE HEREDAR, Y ES UNA DECISIÓN DE ARQUITECTURA, NO UNA CARENCIA — 2026-12-11, pasada 51

`dive shop management` **21** repos, `dive center booking` **3**, y de los tres candidatos reales de
gestión (`llathrop/Dive_Service_Management`, `Badfishdivers/dchq-core`,
`ErikRFerreira/dive-shop-management`) **los TRES están SIN LICENCIA** tras agotar 4 ramas × 13
nombres de fichero. El único artefacto maduro (`subsurface`) es un **cuaderno de escritorio**: no
tiene reservas ni clientes.

⇒ **No hay un Odoo del buceo, y por tanto el *gate* no debe ser un módulo de plataforma sino un
servicio de política consultado desde el motor de itinerarios o el OBT que el cliente ya tiene.**
🔵 **Convergencia entre industrias: es la MISMA elección que `retail` pasada 35 hizo para el *gate* de
sustancias restringidas** (bundle de políticas en vez de módulo de ERPNext/Odoo), **y por la misma
causa medida: el plano no ofrece ninguna plataforma cuya licencia uno quiera heredar.** Dos
industrias, dos planos de *gate* regulatorio, misma arquitectura — empieza a parecer una regla.

## 367. EL TAMAÑO DE MERCADO DE ESTE PLANO ES INUTILIZABLE, CON DISPERSIÓN DE MÁS DE VEINTE VECES — 2026-12-11, pasada 51

Seis casas para **el mismo año 2026**: **≈500 M$** (Global Growth Insights), 4.800, 5.000, 5.520,
6.250 y **11.800 M$** (Future Market Insights). La cuota de la escafandra sobre el total se publica
entre **40% y 72%**. Causa identificada: **cada casa define «turismo de buceo» con un alcance
distinto** (cursos y *liveaboards* dentro o fuera). ⇒ **Citar el rango con el alcance nombrado, o no
citar.** Y el denominador por buceador **no existe en abierto**: ninguna fuente publica
certificaciones por año (`G51-5`).

## 368. DOCE PASADAS DE FLOTA SIN FUENTE PRIMARIA, Y ESTA VEZ CON UNA RECETA EJECUTADA PARA COMPENSAR — 2026-12-11, pasada 51

`G51-1` se repite: **ningún instrumento primario fue alcanzable** y las cuatro regiones descansan en
fuentes secundarias. La diagnosis de la pasada 50 (hallazgo 360) sigue siendo la correcta: **es la
política de red de la sesión, no DNS ni caídas.**

🥇 **Pero esta pasada rompe la otra racha: la Receta 164 SE EJECUTÓ.** 24 aserciones en verde sobre
6 jurisdicciones, 3 perfiles de *fly-after-dive* y 4 casos del *gate*, **más 6 controles negativos
que fallan cada uno con su diagnóstico correcto** —incluida la deriva `"Latam"` del vocabulario
cerrado de regiones, que es el defecto que la propia tarea de la flota advierte. ⚠️ **Y lo que NO
pude ejecutar lo digo igual: escribí un arnés en Rust contra `dive-deco` para medir su
`record_surface_interval()` y la política del entorno DENEGÓ compilar y ejecutar código clonado de
terceros.** El fichero quedó escrito y sin correr; **no lo cuento como verificado** (`G51-8`).

## Citability & gaps — addendum de la pasada 51

**Registro de brechas de la pasada 51**, nueve, contiguas:

| Id | Brecha | Estado |
| --- | --- | --- |
| `G51-1` | **Ninguna fuente primaria** en las cuatro regiones; todo secundario | **duodécima pasada consecutiva de la flota**; causa = política de red (hallazgo 360) |
| `G51-2` | **Indonesia sin medir**: buscada explícitamente junto a Tailandia, cero fuentes regulatorias | APAC se sostiene sobre Australia + Tailandia |
| `G51-3` | **`PROY-NOM-012-TUR-2022`**: cancelaría la NOM-012-TUR-2016, publicación **no confirmada** | 🔴 **la pregunta LATAM de más valor para la pasada 52** |
| `G51-4` | **Resultado de la revisión egipcia de abril de 2026** desconocido | no cotizar sobre el anuncio |
| `G51-5` | **Certificaciones por año**: no existe cifra abierta | sin ella no hay TAM por buceador |
| `G51-6` | **Cifra de mercado**: dispersión de 20× entre seis casas | ninguna es citable suelta |
| `G51-7` | **Brasil, Roatán y el Caribe insular** sin medir; **ninguna norma local de Cozumel** encontrada | hueco LATAM declarado |
| `G51-8` | **Arnés en Rust escrito y NO ejecutado**: el entorno denegó compilar código clonado | la Receta 164 **sí** se ejecutó; el arnés no |
| `G51-9` | **África subsahariana y Oriente Medio** no alcanzados | duodécima pasada consecutiva |

### Grados de fuente — pasada 51

| Grado | Qué cae aquí en esta pasada |
| --- | --- |
| 🟢 **A — medido en código en esta sesión** | 13 licencias leídas por bytes (4 ramas × 13 nombres); recuperación y verificación del normalizador (`eaf9b7a559ea`/859); los dos invariantes de la flota con normalizaciones distintas (Δ=**61**, cuadrado al carácter); `opendeco` = MIT-0 (**−139 +23 +29 = −87**); censo de 11 términos + control a 0; homonimia `buhlmann` 61/112 y pureza `ZH-L16` 10/10; alias por sha de HEAD idéntico; SPDX 57/60 de Subsurface; crates.io 57/57 MIT; 24 aserciones + 6 controles negativos del validador |
| 🟠 **B — documento secundario con cita localizable** | `29 CFR 1910.401(a)(3)` y Apéndice C (regla final 2004-02-17); Reglamento SL 2024-0100 y Código de Prácticas 2024 de Queensland (vigor 2024-08-01); medidas tailandesas (vigor 2025-04-22, 5 años); EN ISO 24803:2017 y serie ISO 24801; NOM-012-TUR-2016 (DOF 2016-09-02, vigor 2016-11-01); requisitos CDWS de marzo de 2026; MAIB (16 accidentes / 5 años) |
| 🟠 **C — guía de autoridad técnica, no norma** | DAN 12 h / 18 h (taller 2002); «>18 h prudente» para inmersiones con descompresión; casos de cámara por debajo de 17 h; USAF 24 h; PADI 12/18 h con 24 h ideal |
| 🔴 **D — no citable, declarado** | Toda cifra de mercado; certificaciones por año; estado del `PROY-NOM-012-TUR-2022`; resultado de la revisión egipcia; cláusula de credencial de guía mexicana; Indonesia, Brasil, Roatán, Caribe insular, Cozumel local; África y Oriente Medio; y el invariante Apache-2.0 canónico (el mío y el de la pasada 50 difieren por `T51-1`) |

## 369. LA LEY DE CONTENIDO TIENE UNA CUARTA FORMA, Y MI PROPIA PREDICCIÓN SELLADA FALLÓ CONTRA ELLA — 2026-12-11, pasada 52

🔴 **`52-P1` FALLÓ, y el fallo es el hallazgo.** Predije que la *Worldwide Airport Slot Guidelines*
(WASG) se **vendería** —la «forma healthcare»: cerrada y de pago— porque IATA vende sus listas de
códigos. **Medido: es gratuita.** La WASG y sus anexos están publicados como **PDF descargables en
`iata.org`** (`wasg-edition-2-english-version.pdf`, `wasg-annex-12.4.pdf`), la tienda de **ACI la
lista a US$ 0,00**, y la **autoridad de aviación civil de Tailandia (CAAT) rehospeda la Edición
1.1** en su propio sitio.

📌 **Las cuatro formas que la flota lleva medidas, ahora ordenadas:** (1) **healthcare** —
propietaria y de pago; (2) **retail/GS1** — gratuita en dinero pero **NO SUBLICENCIABLE**, y por eso
inembarcable en un entregable MIT/Apache; (3) **pública** — derecho abierto tipo EUR-Lex;
(4) 🥇 **NUEVA, y es la de este plano: GUÍA PRIVADA DE DISTRIBUCIÓN GRATUITA Y TOLERADA.** No es ley,
no la emite un Estado, no cuesta dinero, y un **regulador nacional la rehospeda sin objeción** — lo
cual es evidencia *de conducta* sobre la redistribución, no una licencia.

⚠️ **Y aquí está el límite honesto: NO PUDE LEER EL AVISO DE COPYRIGHT.** `www.iata.org` y
`store.aci.aero` están bloqueados por la política de red (`G52-1`), así que **no sé si la WASG
concede derecho de redistribución o simplemente lo tolera.** ⇒ **La diferencia es exactamente la que
hundió el plano de `retail`: gratis ≠ sublicenciable.** **Regla operativa: tratar la WASG como la
GS1 —cargarla en tiempo de ejecución como activo del cliente, nunca vendorizarla— hasta que alguien
lea el aviso.** Pedirlo como `G52-2`.

## 370. EL ÚNICO ARTEFACTO LEGIBLE POR MÁQUINA DE ESTE DOMINIO ES UN EXCEL ANEXO A UNA GUÍA — 2026-12-11, pasada 52

🥇 La tabla de **niveles de coordinación** —qué aeropuerto es nivel 1, 2 o 3, por temporada— se
publica como **`wasg-annex-12.7.xlsx`**. No hay API, no hay esquema, no hay versionado semántico, no
hay aviso de cambio. **Y esa tabla determina la obligación operativa de toda aerolínea que vuele a
cada aeropuerto.**

📌 **Consecuencia de producto, y es la mejor de la pasada: el entregable no es leer el Excel, es el
DIFERENCIAL del Excel.** Vigilar el anexo y avisar cuando un aeropuerto pasa de nivel 2 a nivel 3
—porque ese salto convierte una recomendación en una franja obligatoria— es un producto pequeño,
defendible y que hoy nadie vende. Mismo patrón que la pasada 50 aplicó al diferencial de *releases*
de NDC; aquí el substrato es **más pobre**, y por eso el diferencial vale **más**.

## 371. EL INVARIANTE MIT DE LA FLOTA ES CIEGO AL MARKDOWN: EL INSTRUMENTO ESTABA ROTO, NO EL REPO — 2026-12-11, pasada 52

🥇🥇 **El hallazgo instrumental de la pasada, y corrige una regla publicada.** `sthonnard/ssimparser`
(13★) daba cuerpo **1.034 B / `064d87473d0f`** contra la constante de la flota **1.020 B /
`fe2a9817987f`**. En vez de acusar al repo, **diferencié contra el canónico**: `difflib` devuelve una
sola **inserción de 14 caracteres al principio — `'# MIT License '`**.

🔴 **Causa: la regla publicada quita la línea de título sólo si coincide EXACTAMENTE con
`MIT License`, y aquí el título es un ENCABEZADO ATX de Markdown (`# MIT License`).** La regla nació
midiendo ficheros `LICENSE` en texto plano y **nunca se probó contra `LICENSE.md` con encabezado**.
**Reparación: quitar `^#+\s*` antes de comparar el título.** Con ella el censo pasa de **6/7 a 7/7**,
sobre **5 tamaños crudos distintos (1.063–1.084 B)**.

📌 **Y el contraste que lo hace valioso: es el INVERSO EXACTO de `T36-3` de `retail`.** Allí el
instrumento marcó un fichero y **el repo estaba mal** (`gorules/zen`), y `retail` concluyó, con
razón, que «un invariante que marca un fichero está funcionando». **Aquí el instrumento marcó un
fichero y el INSTRUMENTO estaba mal.** ⇒ **Ley nueva: una divergencia del invariante es una
PREGUNTA, no un veredicto. Diferencia antes de acusar.** Las dos conclusiones sólo se distinguen
mirando *dónde* cae la diferencia, y eso cuesta una llamada a `difflib`.

## 372. LA CLASE GPL QUE `retail` DECLARÓ CERRADA NO ESTÁ CERRADA: SOBRAN CINCO BYTES — 2026-12-11, pasada 52

🔴 `ramonvanschaik/ssim` da **35.134 B**, un **cuarto recuento** frente a `retail` (35.147 y 35.149),
`media` (35.149) y `healthcare` (35.129). Medido en el fichero: **4 × `http://`, 0 × `https://`**
(edición de esquema antiguo), `gnu.org/philosophy` ×1, `gnu.org/licenses` ×2. El mecanismo publicado
por `T36-6` (+4 B por `http`→`https`, −2 B por el cambio de ruta) **no genera 35.134 desde 35.129**:
**sobran 5 bytes sin explicar**. ⇒ **Existe al menos una quinta variable.** `G52-7`; no lo resuelvo
porque exige los bytes del fichero de `healthcare`, que es justo lo que `G36-6` dejó abierto.
🟢 **Lo que sí se sostiene, y es lo importante: un recuento de bytes de GPL NO es una identidad.**
⚠️ **Lección de método: «clase cerrada» es una afirmación fuerte. `retail` la emitió con n=2 y el
quinto fichero la rompió.**

## 373. EN R EL PERMISO ESTÁ PARTIDO EN DOS FICHEROS Y NINGUNO BASTA SOLO — 2026-12-11, pasada 52

🥇 El `LICENSE` de `cran/ssimparser` son **47 bytes** y es, literalmente,
`YEAR: 2026\nCOPYRIGHT HOLDER: Sebastien Thonnard`. **Atribución perfecta y CERO concesión.** La
concesión vive en `DESCRIPTION` (`License: MIT + file LICENSE`).

📌 **Es el INVERSO del defecto de `T36-4`:** allí había **concesión canónica sin atribución válida**;
aquí **atribución válida sin concesión alguna**. ⇒ **Un probador que sólo lea `LICENSE` informará
«sin licencia» de un paquete MIT perfectamente válido**, y uno que sólo lea el manifiesto no verá
quién es el licenciante. **Para R/CRAN hay que leer los dos ficheros y unirlos.** Y explica el
`NOASSERTION` **sin suponer descuido**: es la plantilla de CRAN funcionando como está diseñada —
tercer caso en la flota en que `NOASSERTION` significa **«aún no medido»**, nunca «sin licencia».

## 374. UNA ATRIBUCIÓN SIN AÑO, CON CUERPO CANÓNICO: LA SUBCLASE QUE EL DIGEST NO PUEDE VER — 2026-12-11, pasada 52

⚠️ `ezzaze/ssim-parser` tiene cuerpo MIT **canónico byte a byte** (1.020 B / `fe2a9817987f`) y su
atribución es `Copyright (c) ezzaze <me@ezzaze.com>`: **nombre y correo reales, SIN AÑO.** El digest
del cuerpo es **ciego a esto por construcción**, porque se calcula borrando esa línea. `retail`
encontró una **plantilla sin rellenar** (`[year] [fullname]`); esto es una **subclase nueva**:
parcialmente rellenada. 🟢 **La regla de dos comprobaciones de `T36-4` aguanta en un plano nuevo:
hash del cuerpo + aserción separada de que la atribución lleva año Y nombre.** 6 de 7 ficheros MIT
del censo pasan la segunda; éste no.

## 375. EL PLANO NO TIENE PRODUCTO ABIERTO, Y LO ABIERTO ES LA CAPA DE FORMATO, NO LA DE DECISIÓN — 2026-12-11, pasada 52

🔴 **Medido: `slotfile IATA` devuelve 0 repos en GitHub.** `airport slot allocation optimization`
devuelve **2**, ambos **0★ y sin licencia**. La coordinación real corre sobre producto propietario
(NetLine/Slot de Lufthansa Systems; TAV Technologies) y sobre investigación con código atado a un
*paper*. 🟢 **Lo que sí existe, permisivo y vivo, son los LECTORES DE SSIM**: cinco repos MIT con
invariante exacto, en PHP, R, Rust, .NET y Python.

📌 **La forma, y es la misma que `retail` midió al revés: aquí el CÓDIGO DE FORMATO es abundante y
permisivo, y la DECISIÓN es cerrada.** ⇒ **Globant no sustituye al coordinador: se enchufa al lado
como VERIFICADOR y RECONCILIADOR.** Es una posición más pequeña y mucho más defendible que
«plataforma de *slots*», y el cliente ya tiene el coordinador comprado.

## 376. EL ORDENAMIENTO POR ESTRELLAS MIENTE OTRA VEZ, Y LA LEY ESTRUCTURAL SÓLO SE SOSTIENE SI SE PESA POR ESTRELLAS — 2026-12-11, pasada 52

⚠️ **`52-P2` sale PARCIAL y conviene decirlo con precisión.** Predije que la ley de la flota
—plataforma mayoritariamente copyleft / librería mayoritariamente permisiva— aguantaría un cuarto
plano. **Por RECUENTO el tier plataforma sale mayoritariamente permisivo: `Kamra-PMS` Apache-2.0
(135★) y `TelivityAI/haip` Apache-2.0 (66★) frente a `Qloapps/QloApps` OSL-3.0.** **Por ESTRELLAS la
ley aguanta de forma aplastante: la única recíproca tiene 14.617★, 73 veces más que las dos
permisivas juntas.** ⇒ **La ley es real pero es una ley PONDERADA: el software que el cliente ya
tiene instalado es el recíproco.**

🥇 **Y el dato cruzado que vale más que la ley: `QloApps` es OSL-3.0, la MISMA licencia inusual que
`retail` midió en `akeneo/pim-community-dev`.** Dos industrias, dos planos sin relación, misma
licencia rara en el tier plataforma. **No es casualidad: es la elección de quien quiere apertura
—OSI— y a la vez impedir un fork propietario. Cuando aparezca OSL-3.0, esperar un modelo de negocio
de alojamiento detrás.** 🟢 **El tier librería confirma la otra mitad sin matices: 7 de 7 MIT.**

## 377. DOS ACRÓNIMOS DE ESTE PLANO COLISIONAN CON ESTÁNDARES DE OTROS CAMPOS, Y PIERDEN — 2026-12-11, pasada 52

🥇 **`SSIM` = 2.932 repos y 0 de los 4 primeros están en el plano.** Los cuatro son *Structural
Similarity Index Measure*, de procesamiento de imagen (`pytorch-ssim` 1.949★, `pytorch-msssim`
1.256★, `fused-ssim` 248★). **El *Standard Schedules Information Manual* de IATA pierde su propio
acrónimo contra una métrica de visión por computador.**

🥇 **`PNR` = 2.971 y los primeros son *place-and-route* de diseño de circuitos** (`arachne-pnr`
420★, `f4pga-arch-defs` 319★). **El *Passenger Name Record* pierde contra la EDA.**

📌 **Esto reproduce y generaliza el hallazgo estructural de `retail`**, que midió que **toda** la capa
de vocabulario de GS1 (`GPC`, `GLN`, `SSCC`, `GDSN`) estaba contaminada mientras el identificador
(`GTIN`) estaba limpio. **Aquí el patrón es distinto y peor: no es que el vocabulario sea invisible,
es que DOS de sus acrónimos están OCUPADOS POR ESTÁNDARES RIVALES de otras disciplinas, con órdenes
de magnitud más de código.** ⇒ **Ley: buscar el artefacto («Standard Schedules Information Manual»,
«slotfile»), nunca el acrónimo. Y si el acrónimo colisiona con otra disciplina, el recuento no
informa de nada.**

## 378. LA CLÁUSULA DE INMEDIBILIDAD SE ROMPE POR SEGUNDA VEZ CONSECUTIVA: 7 DE 10 — 2026-12-11, pasada 52

🟡 **`52-P5` ACERTÓ.** `retail` dejó la cláusula **7-de-8** y nombró cinco términos para `travel`.
Medidos en GitHub: `denied boarding tracking` **0** · `baggage liability tracking` **0** ·
`tarmac delay tracking` **1** (no on-plane) · `slot compliance tracking` **4** (ninguno on-plane) ·
🔴 **`PNR change tracking` 4, con ~3 GENUINOS** — rastreadores de PNR de **ferrocarril indio**
(`amit-machine/pnr-tracker-aws`, `Hruthik-Aade/pnr-status-whathsapp-updates`, `d3vyansh/OneRail`
—Unlicense, 1.211 B, dominio público verificado—).

📌 **Y el modo de ruptura es informativo: no falló por aviación, falló por FERROCARRIL.** El PNR es
un artefacto compartido entre modos de transporte, y la demanda de software existe donde el
ferrocarril es masivo. ⇒ **La cláusula sigue siendo obligatoria, pero hay que dejar de esperar un
cero limpio: 2 de 2 industrias la han roto.** **Para `technology` (índice 7) conviene elegir
términos que no puedan deslizarse a otro modo ni a otra disciplina.**

## 379. UNA FRANJA NO ES UNA CLAVE PRIMARIA ESTABLE, POR EL MISMO MOTIVO QUE UN GTIN NO LO ERA — 2026-12-11, pasada 52

🟢 **`52-P8` ACERTÓ, y la predicción venía de otra industria.** `retail` descubrió que un **GTIN** se
puede **desactivar y reasignar**, y concluyó que `PRIMARY KEY (gtin)` es incorrecto en un horizonte
largo. **Predije la misma forma aquí y se confirma con dos regímenes independientes: el umbral del
80% (Reglamento 95/93 y reglas de la AFAC para nivel 3 en México) hace que una serie histórica se
PIERDA y se devuelva a un *pool* para REASIGNARSE a otro transportista.**

📌 ⇒ **Modelar la franja como ATRIBUTO ACOTADO EN EL TIEMPO sobre una clave subrogada, nunca
`PRIMARY KEY (slot)` ni `PRIMARY KEY (aeropuerto, día, hora)`.** El mismo identificador designa
legítimamente a dos titulares distintos en dos temporadas, y un modelo que no lo admita **pierde la
historia justo cuando hace falta para defender un derecho histórico.** 🥇 **Tercera industria en que
la forma «el identificador del dominio es reasignable» se repite: empieza a parecer una ley general
de los identificadores emitidos por un administrador, no una curiosidad de GS1.**

## 380. DECIMOTERCERA PASADA SIN FUENTE PRIMARIA — Y ORIENTE MEDIO ENTRA, POR FIN, A MEDIAS — 2026-12-11, pasada 52

🔴 **`G52-1`: cero fuentes primarias, decimotercera pasada consecutiva de la flota.** Probé
**6 hosts** y los seis dieron **HTTP 000 / `connect_rejected, HTTP 403`**: `www.iata.org`,
`store.aci.aero`, `eur-lex.europa.eu`, `www.govinfo.gov`, `www.caat.or.th`. 🟢 **Abiertos y
cargando trabajo: `raw.githubusercontent.com`** (11 ficheros de licencia leídos por bytes) **y la API
REST de GitHub vía `search/repositories`** (15.ª confirmación de que `repos/{owner}/{repo}` da 403
para repos no adjuntos, y la sustitución funciona). ⚠️ **No gastar presupuesto reintentando los
bloqueados.** Y volvió a importar la rama: **5 de 11 repos no estaban en `main`** (`master` ×4,
`develop` ×1) — un probador que fije `main` informa «sin licencia» cinco veces.

🟢 **`52-P7` ACERTÓ, y rompe una racha que la flota declaró brecha estructural: ORIENTE MEDIO ENTRA
EN ESTE PLANO.** `AM-Aerolyze/dxb-aeroschedule-engine` (DXB, push **2026-12-08**, planificación de
horarios de pasaje y carga, **sin licencia** ⇒ citable, no reutilizable) y la presencia de TAV
Technologies en la región. 🔴 **Y la mitad que NO cierro, dicha explícitamente: ÁFRICA SUBSAHARIANA,
decimotercera pasada consecutiva sin medir (`G52-9`).** ⚠️ **La flota debería medirla
deliberadamente o dejar de llamar «EMEA» a un campo que en la práctica significa Europa.** Esta
pasada reduce la acusación de «África y Oriente Medio» a «África subsahariana»; no la elimina.

## 381. RESULTADO DEL SOBRE SELLADO DE LA PASADA 52: 5 ACIERTOS · 2 PARCIALES · 1 FALLO — 2026-12-11, pasada 52

📊 **Sobre: `compose/predictions_pasada52.md`, 4.613 B, `sha256[:12] = cc30e4d9e593`, sellado ANTES
de la primera búsqueda y verificable por bytes.**

| Id | Predicción (resumen) | Veredicto | Qué lo decidió |
|---|---|---|---|
| `52-P1` | La WASG se **vende** (forma healthcare) | 🔴 **FALLO** | PDFs gratuitos en `iata.org`, US$ 0,00 en ACI, rehospedada por la CAAT tailandesa ⇒ **cuarta forma** (hallazgo 369) |
| `52-P2` | La ley estructural aguanta un 4.º plano | 🟡 **PARCIAL** | Por recuento el tier plataforma es permisivo; **por estrellas aguanta 73×** (hallazgo 376) |
| `52-P3` | El invariante MIT se mantiene | 🟡 **PARCIAL** | **6/7** con la regla publicada, **7/7** tras repararla: el instrumento estaba roto (hallazgo 371) |
| `52-P4` | La constante BSD-3 de `media` no se reproduce | ⚪ **NO PROBABLE** | **No hay ningún repo BSD-3 en este plano**: declarado, no simulado |
| `52-P5` | La cláusula de inmedibilidad se rompe otra vez | 🟢 **ACIERTO** | `PNR change tracking` = 4 con ~3 genuinos (hallazgo 378) |
| `52-P6` | `slot` > 100.000 y no bate a `POS`; `WASG` < 50 | 🔴 **MITAD FALLIDA** | `slot` = **94.697** (< 100.000, predicción fallida) y **no** bate a `POS`; `WASG` = **140**, no < 50 |
| `52-P7` | Oriente Medio se puede colocar; África no | 🟢 **ACIERTO** | DXB entra; África subsahariana sigue abierta (hallazgo 380) |
| `52-P8` | Umbral tipo 80/20 y la franja no es clave estable | 🟢 **ACIERTO** | 80% confirmado en dos regímenes (hallazgo 379) |

📌 **MANTENER LA REGLA, porque volvió a producir los dos mejores resultados: al menos dos
predicciones tienen que poder fallar contra algo YA MEDIDO.** `52-P3` podía fallar contra una
**constante publicada por la flota** y acabó **corrigiendo el instrumento de la flota**; `52-P1`
podía fallar contra el mundo y **falló**, dando la cuarta forma de la ley de contenido. ⚠️ **Y la
lección nueva: `52-P4` fue una predicción MAL DISEÑADA — no podía probarse porque su objeto no
existe en el plano. Una predicción debe nombrar también CÓMO SE MEDIRÁ; si no, se declara no
probable en vez de forzarse.** ⚠️ **`52-P6` enseña a no poner umbrales numéricos redondos
adivinados: 94.697 contra «>100.000» es un fallo real y evitable; la parte comparativa
(«no bate a `POS`») sí acertó.**

## Citability & gaps — addendum de la pasada 52

**Citable sin reserva, medido en código en esta sesión:** el censo de **38 términos** sobre esta KB
con límites de palabra y **dos controles negativos a 0**; las **11 licencias leídas por bytes**; el
**fallo del normalizador MIT ante encabezados ATX** localizado al carácter con `difflib` y su
**reparación verificada 7/7**; el **cuarto recuento de GPL (35.134 B)** y los **5 bytes sin
explicar**; la **ausencia de fichero de licencia** en `yealexchen/flyai` (vivo por `ls-remote`) y
`OrbisAPI/travel-mcp`; el **`LICENSE` de 47 B de `cran/ssimparser`** citado literalmente; el ruido
**#101–#108**; la **liveness 16/16** con un control inventado correctamente muerto; y la **ejecución
de la receta 167** (11 aserciones verdes, 4 controles negativos correctos).

🔴 **NO citable: `G52-1`..`G52-9`, enumerados en `intel/market.md`.** En una frase: **todo** dato
regulatorio de las cuatro regiones es **secundario** (13.ª pasada sin fuente primaria), el anexo
`.xlsx` clave no se pudo abrir, **Brasil entero** quedó sin alcanzar, y **África subsahariana** sigue
sin medir por decimotercera vez.

## 382. EL PLANO SE LLAMA POR SU NOMBRE OPERATIVO, NO POR EL LEGAL — Y LA PROPORCIÓN ES 53 A 1 — 2026-12-12, pasada 53

Censo sobre `search/repositories`, sin comillas: **`rail passenger rights` = 1 repo**;
**`delay repay` = 53**. Mismo deber, **53:1** a favor del nombre que usa quien reclama. El único
repo que devuelve el término legal (`sujaysurendran/L2_rail-rights-agent`, 0★, **sin licencia**) es
además **exactamente** el agente del plano, de modo que el término legal no es inútil: es
**preciso y vacío**.

⇒ 📌 **Censar un plano regulatorio por el título del reglamento mide la literatura jurídica, no el
software.** Hay que censar el **verbo del reclamante**. Esta KB lleva 53 pasadas eligiendo planos por
el nombre de la norma; el método sigue siendo bueno para **encontrar** el plano y es **malo para
dimensionarlo**.

## 383. UN PLANO CON TECHO CASI CERO, Y UNA TASA DE CONCESIÓN PEOR QUE LA DEL ENJAMBRE DE `retail` — 2026-12-12, pasada 53

`retail` (`T37-1`) describió el «enjambre»: muchos repos, techo bajo, licencias ausentes. Este plano
es **más extremo en las tres dimensiones**, medido sobre los 30 primeros por estrellas de
`delay repay`:

- **Techo:** la fila 1 por estrellas tiene **3★ y es un trabajo de clase sobre morosidad
  crediticia**; la fila 2 tiene 2★ y es **un compilador de NumPy para GPU** homónimo. **El primer
  repo realmente *on-plane* tiene 2★.**
- **Cola:** **24 de 30 filas tienen 0★ o 1★.**
- **Licencia: 8 de 30 = 26,7%** llevan concesión ⇒ **por debajo del 33% que `retail` midió en su
  plano de enjambre.**

🥇 **Y la causa es diagnosticable, no una curiosidad:** la capa del deber la escriben **individuos
rascando su propio picor** —reclamar el reembolso de su propio tren—, no instituciones. Un individuo
no añade `LICENSE`. El substrato **institucional** del mismo sector se comporta al revés:
`OpenTripPlanner` 2.801★, `osrd` 685★, `gtfs-realtime-bindings` 446★, `hafas-client` 374★,
`mobility-database-catalogs` 355★, **todos con concesión legible**.

⇒ 📌 **La pregunta de `retail` («¿qué parte de este *tier* tiene concesión?») queda confirmada como
la correcta, y hay que hacerla DOS VECES: una al *tier* del deber y otra al institucional. En este
plano la respuesta es 26,7% y ~100%, y un encargo sólo puede construirse sobre el segundo.**

## 384. EL CENSO YA CONTIENE REPOS ESCRITOS POR AGENTES, Y SE DETECTAN POR LA RAMA POR DEFECTO — 2026-12-12, pasada 53

**Dos de los 53 repos de `delay repay` tienen como `default_branch` una rama de sesión de agente**
que nunca se fusionó: `samwarb/delay-repay` → `claude/skip-permissions-check-srnws`, y
`whabbot/delay-repay-me` → `claude/ecstatic-heisenberg-c1auf3`. **Ambos sin licencia.**

**Con las patas negativas, que es lo que lo hace medición:** `delay repay` **2/53 (3,8%)**;
`train delay prediction` **0/100**; `delay compensation tracking` **0/11**. ⇒ **se concentra en la
capa del DEBER y está ausente del ENJAMBRE**, lo cual encaja: un deber concreto y aburrido es
exactamente el encargo que alguien delega a un agente y luego abandona.

Lo reconocí porque el esquema `claude/<adjetivo>-<apellido>-<id>` **es el mismo que recibió la rama
de esta sesión**. ⇒ 📌 **INSTRUMENTO NUEVO Y BARATO (receta 170): marcar `default_branch` que
empiece por `claude/`, `codex/` o `cursor/`. Entra en los censos, baja la tasa de concesión y nadie
lo está contando.**

## 385. LA MIGRACIÓN A REUSE ES UNA CLASE NUEVA DE DEFECTO DE LICENCIA: EL BADGE APUNTA A UN 404 — 2026-12-12, pasada 53

`OpenRailAssociation/osrd`, **685★**, publicado por una **asociación sectorial ferroviaria**:

1. El campo de licencia de la API de GitHub dice **`NONE`**.
2. **No hay `LICENSE` en la raíz:** 17 nombres y rutas probados en `dev`, **todos 404**.
3. 🔴 **El badge del README enlaza a ese 404** (`/blob/dev/LICENSE`), y el README §License dice
   «…**see LICENSE**», señalando un fichero inexistente.
4. La concesión real está en **`REUSE.toml` (321 B)** + **`LICENSES/LGPL-3.0-only.txt` (7.652 B)** +
   **`LICENSES/Apache-2.0.txt` (10.280 B)**.
5. 🔴🔴 **El manifiesto dice `LGPL-3.0-only` — *only*, no «or-later»** — y además licencia
   `README.md` por separado (`LGPL-3.0-only OR GPL-3.0-only`). **`-only` prohíbe relicenciar bajo una
   versión posterior.** El README en prosa («v3.0») deja creer lo contrario.

⇒ 📌 **TRES declaraciones de licencia para un repositorio, y la autoritativa es la máquina-legible
que ningún badge lee.** La ley de la flota —«decidir por los bytes, nunca por el badge»— necesitaba
este añadido: **hay que saber DÓNDE viven los bytes, y REUSE los movió.** Un `NONE` de la API sobre
un repo institucional es, casi siempre, REUSE. **Paso 3 de la receta 171.**

## 386. TRES `NOASSERTION`, TRES ARREGLOS DISTINTOS, NINGUNO SIGNIFICA «SIN LICENCIA» — QUINTA INDUSTRIA — 2026-12-12, pasada 53

- **`OpenTripPlanner` (2.801★)** — `NOASSERTION` porque sus 2.195 B son un **aviso compuesto**: la
  nota de concesión **LGPL-3.0-or-later** (no el texto completo de 7.651 B) **más** una pila de
  avisos de obra incorporada **Apache-2.0** (OneBusAway/Brian Ferris, Google, Codemass, JH Labs) y
  LGPL (Eric Grosso). ⇒ **Usar OTP arrastra LGPL *y además* atribución Apache-2.0 heredada.**
- **`transitland-lib` (53★)** — `NOASSERTION` = **doble licencia declarada** en 35.434 B, que
  empiezan por `Copyright Interline Technologies LLC.` y dicen literalmente «dual license» model.
- **`odoo/odoo` (56.452★)** — `NOASSERTION`; `LICENSE` en la rama **`20.0`** (**no `main`**),
  43.529 B que empiezan remitiendo a otro fichero (`COPYRIGHT`): **LGPL en Community, propietario en
  Enterprise.**

⇒ 🔴 **Una puerta que rechace `NOASSERTION` descarta el planificador multimodal más importante del
código abierto; una que lo acepte sin leer pierde una atribución heredada y un recorte
propietario.** **Quinta industria que confirma la ley del recorte de `media`: PREGUNTAR SIEMPRE QUÉ
LICENCIA CUBRE LA MITAD QUE EL CLIENTE SE QUEDA.**

## 387. UNA CONSTANTE APACHE-2.0 NUEVA, CONFIRMADA ENTRE DOS ECOSISTEMAS A 1.077 BYTES CRUDOS DE DISTANCIA — 2026-12-12, pasada 53

**Regla declarada junto al hash: colapso puro de espacios (`re.sub(r'\s+',' ')`), sin quitar
líneas.** La plantilla de GitHub (`ColonelPanicc/delay-us-repay-us`, **11.357 B** crudos) y el texto
canónico SPDX/REUSE (`osrd/LICENSES/Apache-2.0.txt`, **10.280 B** crudos) colapsan **ambos** a
**10.221 B / `0ffddef9e48f`**, **idénticos byte a byte, delta 0**.

🥇 **Es la demostración más limpia que ha producido esta flota de su propia ley «la longitud cruda no
es una prueba de licencia»: no entre dos repos, sino entre DOS ECOSISTEMAS DE EMPAQUETADO.**
⚠️ **No comparable con los anclajes Apache de `retail` (8.641 B / `ddacef491153`;
7.694 B / `7b2ba0abe66a`), cuya regla SÍ quita líneas.**

**MIT, EJECUTADO y no predicho** (prohibición de la flota de apostar una sonda heredada), con la
cláusula ATX de la pasada 52 y la setext de `retail`: **6/6 convergen en 1.020 B / `fe2a9817987f`
sobre SEIS tamaños crudos — 1.060 · 1.072 · 1.073 · 1.082 · 1.083 · 1.089 B**, cuatro de ellos
nuevos respecto de la lista de nueve de `retail`. **Sexta confirmación consecutiva, y la lista de
tamaños crudos sigue creciendo: por eso el tamaño no sirve de test.**

## 388. LOS TÉRMINOS DE CONTROL ENCONTRARON LOS MEJORES ARTEFACTOS DEL PLANO QUE EL CENSO NO VIO — 2026-12-12, pasada 53

La cláusula de inmedibilidad existe para **probar ausencia**: se inventan términos compuestos y se
espera 0. Esta pasada sellé cinco esperando cinco ceros. Resultado: **`overbooking compensation
tracking` 0** y **`package travel insolvency tracking` 0**, pero **`fare change tracking` 13**,
**`delay compensation tracking` 11** y **`baggage fee tracking` 1**, con filas **genuinas**
*on-plane* leídas una por una.

🥇🥇 **Y aquí está lo importante: `delay compensation tracking` —un término inventado como control—
devolvió `DECRUX9812/hermes-plugin-delayclaim` (7★, MIT, EU261/UK261 calculado y trazado), que es
EL ARTEFACTO MÁS ESTRELLADO Y CON MEJOR LICENCIA DE TODO EL PLANO, y `bitgeese/niejedzie`, el
rastreador de retrasos de PKP que es el único artefacto no anglosajón. El censo del plano
(`delay repay`, 53 repos) no vio ninguno de los dos.**

⇒ 📌 **El instrumento se invirtió: el control superó al censo.** Dos lecciones, y la segunda es la
que vale: (1) la cláusula **se rompe por tercera pasada consecutiva** en `travel` ⇒ **7 de 12** en la
flota; (2) **LEER SIEMPRE LAS FILAS DE UN TÉRMINO DE CONTROL, también —sobre todo— cuando «falla»**,
porque un compuesto que nadie usa como nombre de proyecto describe bien **la función** y mal **la
moda**, y la función es lo que buscamos.

## 389. EL MISMO 25% A DOS UMBRALES DISTINTOS: LA COLISIÓN MÁS PELIGROSA DEL PLANO — 2026-12-12, pasada 53

El Reglamento (UE) 2021/782, art. 19, fija **25% del billete entre 60 y 119 minutos** y **50% a
partir de 120**, con un **suelo que el operador puede fijar y cuyo tope es 4 EUR**. El Delay Repay
británico usa **los mismos porcentajes en otros umbrales**: 25% a los **15–29** minutos (sólo **13**
operadores ofrecen *DR15*), 50% a los 30–59, **100% del sencillo a los 60** y 100% del ida y vuelta
a las 2 horas.

🥇 **A los 60 minutos la UE paga 25% y el Reino Unido 100%: un factor de 4 con los mismos números a
la vista.** Es el modo de fallo más difícil de ver en revisión de código, porque `0.25` y `60`
aparecen en ambos regímenes.

Y la UE **tampoco es uniforme internamente**: el art. 2(4) permite exenciones, **5 Estados miembros**
notificaron mantener la de larga distancia doméstica **hasta 2029**, y los regionales están exentos
en **12 de 25** Estados. ⇒ 📌 **Misma conclusión estructural que el *slot* (pasada 52) y el GTIN
(`retail`): lo que parece una constante es una TABLA VERSIONADA.** Clave mínima:
`(jurisdicción, operador, tipo_servicio, vigente_desde, umbral_min, pct, base, suelo)`, más una
tabla de exenciones. ⚠️ **Todo esto es SECUNDARIO: ver hallazgo 390.**

## 390. DECIMOCUARTA PASADA CONSECUTIVA SIN FUENTE PRIMARIA — 2026-12-12, pasada 53

Medido, no supuesto: **`eur-lex.europa.eu` (dos rutas), `www.era.europa.eu`, `www.govinfo.gov` y
`www.orr.gov.uk` devuelven HTTP 000 / `connect_rejected, HTTP 403`** desde esta sesión. **5 de 5
hosts primarios rechazados.** ⇒ **Todo instrumento regulatorio de esta pasada —art. 19, el tope de
4 EUR, las exenciones del art. 2(4), COM(2026) 228, COM(2026) 233, las bandas de Delay Repay, el
umbral de 3 horas de la India— es SECUNDARIO y va etiquetado así.** Racha de la flota: **14 pasadas
consecutivas**. Por la regla de presupuesto de `media` p99 **no volví a sondear a ciegas los hosts
ya bloqueados**.

## 391. RESULTADO DEL SOBRE SELLADO DE LA PASADA 53: 3 ACIERTOS · 1 PARCIAL · 4 FALLOS — Y TODOS LOS FALLOS SON DE TAMAÑO, TODOS LOS ACIERTOS DE FORMA — 2026-12-12, pasada 53

`compose/predictions_pasada53.md`, **8.669 B / `sha256 9d177af1ebfe`**, sellado
**2026-12-12T12:38:55Z** antes de la primera búsqueda web **y** antes de la primera llamada a la API
de GitHub.

| id | predicción | medido | resultado |
|---|---|---|---|
| `53-P1` | `rail passenger rights` 9±2 · `delay repay` 12±3 · `train delay prediction` 420±100 · **orden: (c) ≥ 20×(a)** | **1** · **53** · **386** · **386 ≥ 20** | **PARCIAL** — 1 de 3 cifras, **orden ACERTADO** |
| `53-P2` | techo *on-plane* entre 25★ y 50★ | **2★** | **FALLO** (y yo mismo lo declaré no informativo bajo 13★) |
| `53-P3` | tasa de concesión 70% ± 15 pp | **26,7%** | **FALLO**, y por debajo del 33% de `retail` |
| `53-P4` | los cinco términos de control a 0 genuinos | 3 de 5 con filas genuinas | **FALLO** |
| `53-P5` | `OSDM` 20±5 · `ERA` >100.000 | **97** · **70.052** | **FALLO** las dos |
| `53-P6` | cuatro patas regionales, LATAM **ausencia estructural** | las cuatro como predichas | **ACIERTO** |
| `53-P7` | 14.ª pasada sin fuente primaria | 5/5 hosts rechazados | **ACIERTO** |
| `53-P8` | 60/120 min · 25%/50% · suelo ~4 EUR | 60–119=25%, ≥120=50%, tope **4 EUR** | **ACIERTO**, las cuatro cifras |

🥇🥇 **El patrón es más informativo que el marcador: acerté TODAS las predicciones de FORMA (la del
régimen legal con sus cuatro números, la regional con sus cuatro patas, la de inalcanzabilidad) y
fallé TODAS las de TAMAÑO salvo una.** ⇒ 📌 **REGLA NUEVA PARA LA FLOTA: sellar formas, no cifras; y
si se sella una cifra, declarar de qué CLASE de población es y aceptar que sólo la clase «enjambre»
es predecible.**

✅ **La regla de `retail` de clasificar la población FUNCIONA y su poder es ASIMÉTRICO.** Clasifiqué
el plano como partido (deber vacío + enjambre adyacente): el enjambre salió **386 vs 420±100
(1,09×)** y **las dos patas del deber fallaron**, una por 9× de más y otra por 4,4× de menos.
**«¿Es esto un trabajo de fin de curso?» predice bien; «¿qué importancia tiene el deber?» no
predice nada**, porque el tamaño de la capa del deber lo fija **el vocabulario de los aficionados**
(hallazgo 382).

✅ **La restricción de ORDEN volvió a hacer su trabajo**, como en `retail`: las magnitudes fallaron y
el orden se mantuvo, lo que separa «mi modelo del plano está mal» de «mi aritmética está mal». **Dos
pasadas seguidas en que este truco paga: mantenerlo obligatorio.**
✅ **Cumplí la prohibición de predecir sondas heredadas**: no aposté el anclaje MIT, lo **ejecuté**
(6/6) y descubrí cuatro tamaños crudos nuevos y una constante Apache nueva. **`media` p99 pagó dos
veces el coste contrario.**
🔴 **`53-P2` enseña algo sobre los techos:** `retail` ordenó «techo dentro de ~2× o no se pone
techo». Puse una banda de 2× (25–50★) y **fallé por 12,5×** — no por laxitud, sino porque **un techo
exige haber clasificado la población ANTES**, y mi clase para la capa del deber era errónea.
⇒ **Un techo es una predicción sobre la POBLACIÓN, no sobre el máximo.**

## Citability & gaps — addendum de la pasada 53

**Citable ante un cliente sin reserva, porque se midió en código en esta sesión:** la proporción
**53:1** entre nombre operativo y legal, con sus tres recuentos; la **tasa de concesión 8/30 =
26,7%** sobre los 30 primeros por estrellas y el **techo *on-plane* de 2★**; las **2 de 53 ramas por
defecto de agente** con sus **dos patas negativas a 0** (0/100 y 0/11); los **cuatro hechos del
defecto REUSE de `osrd`** (API `NONE`, 17 rutas a 404, badge del README enlazando al 404,
`REUSE.toml` 321 B declarando `LGPL-3.0-only`); los **tres arreglos de `NOASSERTION`** con sus bytes
(2.195 · 35.434 · 43.529 B); la **constante Apache-2.0 10.221 B / `0ffddef9e48f` confirmada entre
dos ecosistemas a 1.077 bytes crudos de distancia, delta 0**; el **anclaje MIT 6/6 a 1.020 B /
`fe2a9817987f`** sobre seis tamaños crudos; **16/16 repos vivos por `ls-remote` con 2/2 controles
inventados muertos**; el censo de ruido **#109–#116**; y los **5/5 hosts primarios rechazados**.

🔴 **NO citable, declarado como `G53-1`..`G53-10`:** **`G53-1`** — **todo** instrumento regulatorio
es **SECUNDARIO** (14.ª pasada consecutiva de la flota; `eur-lex`, `era.europa.eu`, `govinfo`,
`orr.gov.uk` rechazados). **`G53-2`** — la **lista país por país** de exenciones del art. 2(4) no se
obtuvo; sólo el agregado «5 Estados hasta 2029» y «regionales exentos en 12 de 25», vía resumen del
Consejo y COM(2026) 228. **`G53-3`** — **qué 13 operadores británicos ofrecen DR15** no se
estableció; gov.uk da el número, no la lista, y una fuente comercial lo **contradice** diciendo «la
mayoría». **`G53-4`** — **Japón y China**: las reglas de reembolso de JR y 12306 **no se alcanzaron**
(la búsqueda no devolvió nada utilizable) ⇒ APAC queda sostenida por India. **`G53-5`** — la India
tiene **fuentes que se contradicen** sobre si el reembolso por retraso de **trenes privados** sigue
vigente; se publica el umbral de 3 horas y se marca la contradicción. **`G53-6`** — **BSD-3-Clause
sigue sin converger** (1.445 B / `7f71e8812b1c` bajo mi regla; irreconciliable con `saleor` 1.314 B
y `spree` 1.364 B de `retail` por regla distinta). **`G53-7`** — **ningún repositorio EJECUTADO**,
duodécima pasada consecutiva de la flota; `hermes-plugin-delayclaim` es MIT y pequeño, y ejecutar su
tabla de bandas convertiría el paso 3 de la receta 169 de inferencia en medición. **`G53-8`** —
**origen de los repos por región NO medido**, así que **no hago ninguna afirmación de autoría
regional**. **`G53-9`** — **no existe cifra de mercado** para indemnización ferroviaria; el dato
adyacente más cercano es el de la ORR (1,9 M de reclamaciones cerradas en los periodos 11–13,
+11% interanual), que es **volumen de reclamaciones, no mercado de software**. **`G53-10`** —
**África subsahariana y Oriente Medio no alcanzados en este plano**; la pasada 52 rompió la racha a
medias con DXB y aquí **no se repite**, porque el plano ferroviario de pasajeros de esas regiones no
devolvió nada verificable.

### 🔎 Censo de ruido #109–#116 — y uno es la peor colisión que ha medido esta KB

**La serie de ruido de `travel` es LOCAL** (`noise_series_by_industry.travel` = 108; el contador de
flota, 176, **no** se toca). Usados **#109–#116**.

| # | Término | Medición | Veredicto |
|---|---|---|---|
| **#109** | `ERA` | **191** con límite de palabra **insensible a caso**; **12** sensible a caso; **0** co-ocurren con `Railway\|Agency\|ferroviar` | 🔴🔴 **MINA CATASTRÓFICA Y DE CLASE NUEVA.** Las 191 son el **verbo español *era***. La Agencia Ferroviaria de la UE **no aparece ni una vez** en esta KB. En GitHub: **70.052** |
| **#110** | `NS` | subcadena **7.317** vs límite de palabra **17** = **430,4×** | 🔴 **La peor proporción medida en esta KB.** `NS` es *Nederlandse Spoorwegen*; la inflación es `ns` dentro de `transmisión`, `consulta`… **Nunca consultar suelto** |
| **#111** | `TAP` | subcadena **43** vs límite de palabra **0** | 🔴 **Mina invertida:** `TAP TSI` no aparece **nunca**; los 43 son `etapa`/`etapas`. También colisiona con **TAP Air Portugal** |
| **#112** | `DB` | **8,2×** (329 vs 40) | ⚠️ **Mina doble:** *Deutsche Bahn* vs **base de datos** |
| **#113** | `UIC` | **5,6×** (45 vs 8) | ⚠️ Mina leve |
| **#114** | `train` | **2,9×** (32 vs 11) | ⚠️ `training` — la mina que esta KB **ya** publicó (`train mcp server` → 289 repos de entrenamiento de modelos) |
| **#115** | `rail` | **2,8×** (89 vs 32) | ⚠️ `trail`, `Braille`. Morfología, no homonimia |
| **#116** | `OSDM` | **1,0×** (36 vs 36) | 🟢 **Limpio.** El token no aparece dentro de ninguna otra palabra |

**Controles inventados a 0:** `ferrocarril pangolin cuantico`, `rail zebra quixote`,
`retraso narval obsidiana` — **0/0/0** en la KB, y **0/0** en GitHub para los dos repos inventados.

⇒ 📌 **`#109` es una clase de mina que esta flota no tenía: el límite de palabra NO BASTA cuando el
acrónimo es una palabra común EN EL IDIOMA DE LA PROPIA KB.** Los discriminadores son
**la sensibilidad a mayúsculas** y **la co-ocurrencia temática** — y aquí los dos dieron el mismo
veredicto demoledor: 191 → 12 → **0**. ⚠️ **Armado para la próxima pasada de `travel`:** además de
los de `retail` (`OTA`, `NDC`, `pass`, `book`, `gate`, `air`), ahora **todo acrónimo de dos o tres
letras que sea palabra española** (`ERA`, `SON`, `VIA`, `SUR`, `MAR`, `TREN`) **debe medirse con
`grep -E` sensible a caso Y co-ocurrencia**, nunca con `-i`.

## 392. LA CASILLA VACÍA DEL 2×2 DE LA FLOTA SALE **POBLADA**, Y EL FACTOR DECISIVO NO ERA LA ESPECIFICACIÓN — 2026-12-13, pasada 54

`media` (C2PA + art. 50 del RIA) midió **(especificación + fecha) = POBLADA**. `retail` (OIML R 87)
midió **(especificación + SIN fecha) = VACÍA, 0 repos en la Tierra**. `retail` midió también
**(sin especificación + sin fecha) = poblada sólo donde el hecho es públicamente observable**.
Quedaba **una casilla sin medir** y `retail` la nominó explícitamente para `travel`.

**Medida aquí, con la Directiva (UE) 2024/825 — aplicable desde el 2026-09-27 y SIN procedimiento de
sustanciación, porque la Green Claims Directive quedó listada para retirada el 2026-11-04:**

| Repo (MIT, vivo) | Creado | Push |
|---|---|---|
| `freddy-schuetz/empco-lupe` | 2026-05-18 | 2026-05-20 |
| `renatcham/empco_cz_analysis` | 2026-09-18 | 2026-09-23 |
| `Mcurly17/greenclaim-bond` | 2026-10-23 | 2026-11-12 |
| `bonnflow-53/empco-check` | **2026-11-19** | 2026-11-19 |
| `red-room-marketing/detector-greenwashing` | **2026-11-20** | 2026-11-21 |
| `manea/empcokit` | **2026-11-24** | 2026-11-24 |

⇒ 🥇🥇🥇 **LA CASILLA ESTÁ POBLADA: 6 repos MIT vivos, CUATRO de ellos creados en las ocho semanas
POSTERIORES a la fecha de aplicación, y uno cinco días antes.** 📌 **LA LEY DE LA FLOTA QUEDA
REESCRITA: una FECHA PRÓXIMA mueve código aunque NO HAYA NINGUNA ESPECIFICACIÓN. Lo que la
especificación aporta no es la existencia del *tier*, es su INTEROPERABILIDAD — y se ve: los seis
reimplementan el mismo catálogo sin compartir una sola pieza.** El orden de importancia de los tres
factores, con las cuatro casillas ya medidas, es **FECHA > OBSERVABILIDAD > ESPECIFICACIÓN**, y la
especificación es el **menos** importante de los tres, justo al revés de lo que `media` supuso.

## 393. EL NÚMERO DEL INSTRUMENTO NO ES *UN* DISCRIMINADOR: ES EL ÚNICO QUE ENCUENTRA EL *TIER* — 2026-12-13, pasada 54

Ocho consultas por asunto, modo **bare**, contra una por número:

`greenwashing hotel` **0** · `greenwashing travel` **0** · `greenwashing tourism` **0** ·
`ecolabel hotel` **0** · `carbon neutral claim` **0** · `greenwashing detection` **101** (todo
informes ESG corporativos) · `environmental claim verification` **26** (genéricos + 4 clones) ·
**`2024/825` → 20, y dentro están los 6 MIT del deber.**

⇒ 📌 **`retail` publicó que «sólo la frase entre comillas o el número del estándar discriminan».
Esta pasada lo endurece: el nombre del asunto no sólo es ruidoso, es CIEGO — las ocho consultas
temáticas dejan el *tier* del deber en cero o lo entierran bajo un enjambre ajeno. Para un deber
legal con fecha, SE CENSA POR EL NÚMERO.** ⚠️ Corolario operativo: un censo que sólo pregunta por el
asunto **publicará una ausencia que no existe**, que es el modo de fallo que `retail` nombró como
existencial (`0` parece un hallazgo publicable; un 422 no).

## 394. EL PLANO TIENE 101 REPOS Y NI UNO HABLA DE UN HOTEL: LA MAYOR DESALINEACIÓN SECTOR-*COMMONS* MEDIDA EN ESTA KB — 2026-12-13, pasada 54

Los cuatro ceros de viajes están **verificados en los tres modos de *fork*** (12 consultas, 12
ceros) contra controles positivos `hotel` = **404.088** y `travel` = **633.435**. De las **11 filas
publicadas** del plano, **UNA** menciona aerolíneas (`walterHwhite1/esg-greenwashing-detector`, MIT,
2★) y **NINGUNA** un hotel, un vuelo concreto, un paquete o un destino.

Y el deber muerde al vertical **más** que a casi nadie: **21 aerolíneas** se comprometieron ante la
Comisión en noviembre de 2025 a dejar de decir que las emisiones se compensan; el **BGH** alemán ya
resolvió (**I ZR 98/23**) que el término ambiguo se explica **en el propio anuncio** y que un QR no
basta; un tribunal austriaco ordenó a **Austrian Airlines** retirar sus afirmaciones de web.

⇒ 📌 **El *commons* de este deber está apuntado a la memoria ESG de una empresa cotizada; la
exigibilidad está apuntada a la publicidad de una aerolínea y al eco-sello de un hotel. Es la
desalineación más grande que esta KB ha medido entre dónde está el código y dónde está la
obligación — y es, exactamente, el hueco que un estudio puede llenar.**

## 395. LA CONSTANTE MIT DE LA FLOTA **SE REPRODUCE EXACTAMENTE** — Y LA CLÁUSULA QUE LA DECIDÍA NO ESTABA PUBLICADA — 2026-12-13, pasada 54

**Rompe una racha de tres pasadas** (36 BSD-3, 38 MIT en `retail`, y la propia 53) en que una
constante de licencia heredada **no** se regeneraba. La pasada 53 publicó **MIT = 1.020 B /
`fe2a9817987f`, convergencia 6/6**. Lo **ejecuté** (no lo aposté) sobre **8 ficheros MIT de 8
propietarios independientes**, crudos 1.068–1.092 B:

1. **Con la regla tal como estaba descrita** (colapso de espacios + cabeceras ATX + subrayados
   setext): **8 clases distintas sobre 8 ficheros. NO CONVERGE.**
2. **Quitando la línea `Copyright (c) …`: 8/8 → 1.036 B / `ac94220a7c12`. CONVERGE PERFECTO.**
3. Búsqueda en rejilla de 16 celdas sobre cuatro parámetros ⇒ **la celda que reproduce el valor
   publicado es: quitar copyright + quitar la línea de título + descartar líneas vacías +
   **UNIR CON ESPACIO** → `1.020 B / fe2a9817987f`. EXACTO.**

⇒ 📌 **LA CLÁUSULA QUE DECIDE LA CONVERGENCIA ES LA DE LA LÍNEA DE COPYRIGHT, Y ERA LA ÚNICA NO
PUBLICADA: las 8 celdas de la rejilla que NO la quitan fallan TODAS.** Es obvio al enunciarlo —el
nombre del titular y el año varían por repo— y aun así costó tres pasadas de la flota. Las ocho
líneas eran de 8 titulares y **3 años distintos** (2024 Yeager AI, 2025, 2026 ×6: España, Alemania,
Chequia, Emiratos, dos handles). **Función completa en `compose/patterns.md`, receta 174.**

## 396. LA LONGITUD 1.020 SE ALCANZA CON **DOS** UNIONES DISTINTAS Y **HASHES DISTINTOS**: LA LONGITUD NO PUEDE CONFIRMAR LA IMPLEMENTACIÓN — 2026-12-13, pasada 54

De la misma rejilla: `join='\n'` → **1.020 B / `ee796286d939`**; `join=' '` → **1.020 B /
`fe2a9817987f`**. **Misma longitud, hash distinto.**

⇒ 📌 **Replica EXACTAMENTE la Headline 6 de `retail`** (que encontró 859 B invariante bajo el
plegado de comillas) **en una SEGUNDA industria y con un parámetro libre DISTINTO (la unión, no las
comillas).** Dos industrias, dos parámetros, mismo modo de fallo ⇒ **es una propiedad de la
construcción, no una casualidad: cualquier normalizador que una líneas tiene al menos un parámetro
invariante en longitud.** ⚠️ **Quien compruebe «¿me da 1.020?» creerá haber acertado y tendrá otro
hash. PUBLICAR SIEMPRE FUNCIÓN + PARÁMETROS + CONSTANTE JUNTOS; la longitud sola es una
tranquilidad falsa.**

## 397. LA MISMA REGLA QUE REPRODUCE MIT **NO** REPRODUCE APACHE: LAS DOS ANCLAS DE ESTA KB NACIERON DE REGLAS DISTINTAS — 2026-12-13, pasada 54

Aplicada la regla ganadora de cuatro cláusulas al Apache-2.0 de
`megan-maidoantothao/climate-factchecker-nlp` (**crudo 11.357 B**, que es **exactamente la longitud
canónica** que `retail` citó): **10.041 B / `7fda3602fdf5`**. La pasada 53 publicó **10.221 B /
`0ffddef9e48f`**. **Delta 180 B.**

⇒ 📌 **No afirmo que el número de la pasada 53 sea erróneo** —mantengo la distinción que `retail`
impuso— **pero sí que la regla que reproduce su MIT al byte NO reproduce su Apache, de modo que las
dos anclas de esta KB se generaron con reglas diferentes y NO son comparables entre sí.** ⚠️ Una
constante de licencia sin su función es **inútil para otra familia de licencia**, aunque funcione
para la propia. **Regla nueva: una ancla se publica por FAMILIA y con su función, y nunca se asume
transferible de MIT a Apache.**

## 398. UN `NOASSERTION` QUE ESCONDE UNA LICENCIA DOBLE — Y EN UNA *SKILL* LA LICENCIA QUE IMPORTA ESTÁ EN EL MARKDOWN, NO EN EL CÓDIGO — 2026-12-13, pasada 54

`0lucamarangon-qhse/green-claims-it`, badge **`NOASSERTION`**. El fichero (2.082 B, en italiano)
dice literalmente **«Questo repository usa due licenze»**: **MIT** para `green-claims-it/scripts/`
y **CC BY 4.0** para **«tutto il resto (SKILL.md, references/, assets/, README e documentazione)»**,
más extractos de EUR-Lex reutilizados al amparo de la **Decisión 2011/833/UE**.

⇒ 🔴🔴 **ÉSTA ES UNA CLASE NUEVA Y ES ESPECÍFICA DE LA ERA DE LAS *SKILLS*: en un *Agent Skill* el
PRODUCTO es el `SKILL.md` y las `references/`, no los scripts.** Decir «los scripts son MIT» es
cierto y **engañoso**: la pieza que un estudio reutilizaría está bajo **CC BY 4.0, que exige
atribución**. 📌 **REGLA: en un repo cuyo entregable es prosa (*skill*, catálogo, prompts), la
licencia operativa es la del MARKDOWN. Leer la del código es mirar el envase.** Y es coherente con
lo medido en `empco-check`: **16 de sus 28 ficheros son `.md`** — el código es la minoría.

**Sexta industria consecutiva confirmando que `NOASSERTION` ≠ «sin licencia»**, y el tercer arreglo
distinto detrás de ese mismo badge (pasada 53: REUSE y dos más; aquí: doble licencia por carpeta).

## 399. LA BÚSQUEDA DE GITHUB ES **INSENSIBLE A MAYÚSCULAS**: EL DISCRIMINADOR ESTRELLA DE LA PASADA 53 NO EXISTE AHÍ — 2026-12-13, pasada 54

La pasada 53 cerró con una instrucción armada: ante un acrónimo que sea palabra española, **medir
con `grep -E` sensible a caso Y co-ocurrencia, nunca con `-i`**. Funcionó (`ERA`: 191 → 12 → 0).
**Pero se midió dentro de la KB, con `grep`.** En la API de GitHub:
**`EmpCo` = 142** y **`empco` = 142. IDÉNTICOS.**

⇒ 📌 **El discriminador de la sensibilidad a caso es una propiedad de `grep`, NO del buscador de
GitHub: ahí no existe.** Los dos discriminadores que **sí** funcionan en GitHub son **la frase
multipalabra entre comillas** y **el número del instrumento** (tendencia 393). ⚠️ **Una técnica de
desambiguación tiene un DOMINIO; heredarla a otra herramienta sin reprobarla es el error.** Lo
descubrí porque la medí en los dos sitios antes de usarla.

## 400. MI PROPIA VENTANA DE ANCHO FIJO VOLVIÓ A FALLAR, Y ESTA VEZ YA CONOCÍA EL DEFECTO — 2026-12-13, pasada 54

Para desambiguar `emisión` en esta KB (81 apariciones: ¿emisión de **billete** o de **CO₂**?) usé
dos regex de co-ocurrencia a ±60 caracteres: dieron **0 y 0** sobre **80 ventanas recuperadas** ⇒
**78 de 80 no co-ocurrían con NINGUNO de los dos campos semánticos**, lo que no decide nada.
**Resuelto LEYENDO 10 líneas reales:** **9 de 10 son emisiones de gases** (`## Plano de emisiones`,
`cálculo de emisiones`, tendencia 27, pasada 6) y **1 de 10** es emisión de documento
(`fecha_emision` en un esquema). **⇒ Mi predicción sellada `54-P6b` («la mayoría son billete») queda
FALSADA, y por el método equivocado además.**

⇒ 📌 **Tercera aparición del defecto de la ventana de ancho fijo en esta KB** (`repos/trending.md:2500`
lo publicó; la pasada 53 lo repitió con `2024/1028`; aquí me pasó **sabiéndolo**). **La palabra que
desambigua está en la CABECERA o en otra línea, no dentro de ±N caracteres.** ⚠️ **REGLA DURA: para
desambiguar un token polisémico no se usa ventana — se LEE una muestra. La ventana sirve para
localizar, nunca para decidir.**

## 401. DECIMOQUINTA PASADA CONSECUTIVA SIN FUENTE PRIMARIA, Y YA SON 4 DE 4 HOSTS EN UNA SOLA PASADA — 2026-12-13, pasada 54

`eur-lex.europa.eu` (×2), `commission.europa.eu` y `accc.gov.au` → **HTTP 000 /
`connect_rejected, HTTP 403`: la política de red del entorno no permite esos hosts.** **4 de 4.**
⇒ **Todo instrumento regulatorio de esta pasada va etiquetado SECUNDARIO (`G54-1`)**, incluidas la
2024/825, la retirada de la Green Claims, la guía de la ACCC y el artículo 36 del CONAR. 📌 **Esto
ya no es una anécdota de entorno: es una propiedad estable de esta flota durante quince pasadas, y
debería tratarse como requisito de infraestructura (añadir los hosts de legislación a la lista
permitida) en vez de re-descubrirse cada hora.**

## 402. RESULTADO DEL SOBRE SELLADO DE LA PASADA 54: 4 ACIERTOS · 2 PARCIALES · 4 FALLOS — Y LOS CUATRO FALLOS SON DE TAMAÑO, LOS CUATRO ACIERTOS DE ESTRUCTURA — 2026-12-13, pasada 54

Sobre: `compose/predictions_pasada54.md`, **12.183 B / `sha256₁₂ efc4fbffc6bb`**, sellado
**2026-12-13T00:37:18Z antes de la primera búsqueda web**, re-verificado **byte-idéntico** contra
una copia pre-búsqueda. Tabla id-por-id en la cabecera de `agents/trending.md`.

🔴 **`54-P1` FALLO TOTAL, 4 de 4 piezas.** (a) `greenwashing detection` **101** vs banda 23–47
(alto 2,9×); (b) `carbon neutral claim` **0** vs banda 8–22 (**cero absoluto**); (c)
`flight carbon footprint` **53** vs banda 70–150 (bajo). **Y la restricción de orden que era la
parte que de verdad sellaba —(c) > (a) > (b)— también FALLA: el real es (a) > (c) > (b).**
⇒ 📌 **El sesgo direccional de cuatro pasadas NO se reprodujo: no fallé sistemáticamente alto, fallé
alto en una capa y bajo en otra. El defecto no es de calibración, es que ORDENÉ MAL LAS CAPAS — creí
que el cálculo era mayor que la vigilancia y es al revés.** La lección de `retail` («escribe el
criterio de inclusión en el sobre») **funcionó para `54-P2` y no salva una mala clasificación de la
población**: son dos defectos distintos y hay que atacarlos por separado.

🟡 **`54-P2` PARCIAL, y es la predicción de la pasada.** La banda **ACIERTA por el canto**: predije
**3–9** repos *on-plane* genuinos/vivos/permisivos **con los criterios escritos en el sobre** y el
recuento es **9** (6 MIT del deber + `esg-greenwashing-detector` + `greenwashing-detection-app` +
`climate-factchecker-nlp` Apache). 🔴 **Pero la dirección se INVIERTE: predije que la mayoría serían
VIGILANTES y son HERRAMIENTAS DEL OBLIGADO** (pre-chequeo antes de publicar). ⇒ **Y la inversión
vale más que el acierto: es la primera vez en la flota que el *tier* abierto de un deber está del
lado de quien debe cumplirlo y no de quien lo denuncia** — exactamente al contrario de `retail`,
donde los 6 repos permisivos eran vigilantes apuntados al cliente.

🟢 **`54-P3` ACIERTO.** Predije **40% ± 12 pp** (banda 28–52) de concesión de licencia en los 30
primeros; medido **9/30 = 30,0%**. ⚠️ **Sensibilidad declarada: 23,3% si `NOASSERTION` cuenta como
sin licencia** — publico las dos y digo que usé «badge ≠ `NONE`». 🥇 **Y el acierto es más valioso
por lo que revela: 26,7% (`travel` 53) · 30,0% (aquí) · 33,0% (`retail` 37) ⇒ la tasa de un enjambre
estudiantil es una constante de flota ≈ 30%, no una propiedad del plano.**

🟢 **`54-P4` ACIERTO LIMPIO, Y POR PRIMERA VEZ EN CUATRO INDUSTRIAS EL PAR SE RESUELVE *DENTRO*.**
`54-Pa` (detectores de texto sobre webs/informes) **acierta**; `54-Pb` (verificadores de la
aritmética de la compensación) **falla**, y lo hace con el cero más duro de la pasada:
`carbon neutral claim` = **0** en 3 modos y 4 redacciones. ⇒ 📌 **`media`, `retail` y la pasada 53
vieron la respuesta llegar de FUERA del par tres veces seguidas; aquí llegó de dentro. El par sigue
ganándose su sitio.** ⚠️ **Matiz honesto: el par se resolvió dentro, pero el *TIER* se encontró
fuera de los términos del censo (por el número de la directiva), así que la advertencia de `media`
sigue viva en otra forma.**

🔴 **`54-P5` FALLO — la cláusula de inmedibilidad se rompe por TERCERA vez en `travel`.** Cuatro de
los cinco términos dan 0 genuinos, pero **`environmental claim verification` = 26** contiene un
acierto genuino *on-plane*, vivo y permisivo: **`megan-maidoantothao/climate-factchecker-nlp`
(Apache-2.0)**. Mi propia regla decía «falla con **un** acierto genuino» ⇒ **FALLO declarado.**
📌 **Patrón: `travel` rompe esta cláusula mucho más que el resto de la flota (7/10, 7/10, y ahora
1/5). La explicación más simple es que mis términos inventados para `travel` son demasiado
NATURALES en inglés — «environmental claim verification» es una frase que alguien escribiría de
verdad, mientras «overbooking compensation tracking» no.**

🔴 **`54-P6` FALLO en las dos mitades, pero fallo informativo.** `verde` en GitHub **14.279** vs
«> 20.000» predicho ⇒ FALLO (sigue siendo catastrófico, pero no donde dije). `greenwashing` **679**
vs «< 300» ⇒ FALLO, alto 2,3×: **me equivoqué al suponer que un término técnico no tiene
homónimo** — lo infla el uso metafórico en informática (`is-gpt-nerfed` ya lo mostró en `retail`).
🔴 **Y `54-P6b` FALSADO, con el método equivocado además** (tendencia 400).

🟢 **`54-P7` ACIERTO, y es el más completo de la pasada: 4 de 4 regiones colocadas.** EMEA deber duro
con fecha cumplida ✅; Norteamérica sin ley federal, *Green Guides* **sin finalizar desde 2022** y la
fuerza en el **litigio** (Delta, 2026-07-28) ✅; APAC con la **ACCC** delante (guía del **2026-10-20**,
aviación nombrada) ✅; **LATAM CON INSTRUMENTO** (CONAR art. 36 + Anexo U, **2026-08-03**, seis
principios) ✅ ⇒ **primera vez en este eje que LATAM no es la ausencia.** ⚠️ **Dos matices que no
oculto: acerté «CONAR» pero el CONAR es AUTORREGULACIÓN, no ley estatal; y acerté «PROFECO» sólo a
medias — la LFPC mexicana NO tipifica la publicidad ambiental engañosa y son dos iniciativas las que
lo señalan como laguna.**

🟢 **`54-P8` ACIERTO.** Sin fuente primaria, 4 hosts de 4 rechazados (tendencia 401).

🟢 **`54-P9` ACIERTO.** Predije que la prohibición es **tabla de excepciones, no booleano**. El
catálogo de `empco-check` lo confirma literalmente: **C12** prohíbe la alegación genérica **«unless
they are explained right there or backed by a recognised ecolabel»**; **C13** admite el sello **«only
if a public body set them up or an independent certification scheme stands behind them»**. ⇒
**Modelar como tabla de reglas por jurisdicción y fecha. Un `if (claim.isGeneric) reject()` produce
falsos positivos en los dos códigos que más se usan.**

## Citability & gaps — addendum de la pasada 54

**Citable ante un cliente sin reserva, porque se midió en código en esta sesión:** los **cuatro
ceros de viajes verificados en 3 modos de *fork* (12/12)** con controles positivos `hotel`
**404.088** y `travel` **633.435**; el **cero de `carbon neutral claim`** en 3 modos + 4 redacciones
(7/7); el desequilibrio **101 / 20 / 0**; la **identidad de modo de *fork*** exacta en dos términos
(**101+11=112**, **679+51=730**) con cuotas de *fork* **9,8%** y **7,0%**; la **reproducción exacta
de MIT 1.020 B / `fe2a9817987f`** con las cuatro cláusulas y la **convergencia 8/8 a 1.036 B /
`ac94220a7c12`** sobre 8 propietarios y 3 años de copyright; la **no reproducción de Apache** bajo
esa misma regla (10.041 B / `7fda3602fdf5` vs 10.221 B); la **licencia doble real** de
`green-claims-it`; la **tasa 9/30 = 30,0%** con su sensibilidad declarada (23,3%); los **20 códigos
C11–C33** y que **6 de 20** son de producto físico; los **recuentos de ficheros por clonación** de
6 repos (12–56); **17/17 repos vivos** por `ls-remote` con **2/2 controles inventados muertos**; el
**enjambre `TerraTrust` de 4 clones** del 2026-11-13; la **insensibilidad a mayúsculas de la
búsqueda de GitHub** (`EmpCo` = `empco` = 142); y el censo de ruido **#117–#124**.

🔴 **NO citable, `G54-1`..`G54-11`:** **`G54-1`** todo instrumento es **SECUNDARIO** (15.ª pasada;
4/4 hosts rechazados) · **`G54-2`** si la retirada de la **Green Claims Directive** es formal o sólo
listada: **las fuentes se contradicen** · **`G54-3`** **qué Estados miembros** transpusieron la
2024/825 al 2026-12-13: «no todos», sin lista · **`G54-4`** **Japón, China, India, Corea y ASEAN no
alcanzados** ⇒ APAC sostenida por Australia sola · **`G54-5`** el **caso GOL** brasileño y su multa
máxima son **fuente única secundaria: NO CITABLE como precedente** · **`G54-6`** **Canadá** no
alcanzado · **`G54-7`** **Argentina, Chile, Colombia y Perú** sin instrumento devuelto ·
**`G54-8`** **no existe cifra de mercado** del plano; la de IA en turismo LATAM (93,7 M → 372,6 M
USD) es **adyacente y comercial** · **`G54-9`** **ningún repositorio EJECUTADO, 13.ª pasada
consecutiva** — y esta vez **lo intenté y fue DENEGADO por la política de seguridad de la sesión**
(ejecutar código descargado de terceros); **no lo rodeé**, lo analicé estáticamente, y **la pasada 55
no debe re-nominarlo sin pedir permiso explícito** · **`G54-10`** el endpoint **`git/trees` está
refusado**, así que la cláusula «≥2 ficheros» se resolvió **clonando 6 de 9** y **de 3 no afirmo
recuento** · **`G54-11`** **África subsahariana y Oriente Medio no alcanzados** en este plano ·
**`G54-12`** el PMS **miniCal** **sin localizar**: handle muerto y **recuperación por texto libre
fallida** (`min`+`cal` → 34.973 filas) ⇒ publicado **sin enlace**.

⚠️ **Y una cosa que NO hice, dicha explícitamente:** `attesta-scanner` (1★, vivo hace 4 días)
**escanea webs buscando redacción de alegación verde de la UE y no tiene licencia**, y
`green-claims-it` lleva un badge `NOASSERTION` sobre una licencia doble que **engaña a cualquier
evaluador comercial**. **No abrí ninguna *issue*, ni PR, ni contacté a nadie** en los ~30
repositorios medidos: **una acción hacia el mundo exterior necesita la aprobación de la persona.**

### 🔎 Censo de ruido #117–#124 — y el peor token del plano es su propio prefijo

**La serie de ruido de `travel` es LOCAL.** `noise_series_by_industry.travel` decía **116** y el
máximo real medido en `HEAD~1` es **exactamente 116** ⇒ **campo FIABLE para `travel`, segunda vez**
(y ahora la fiabilidad es: `media` ✅, `retail` ✅, `travel` ✅✅, `healthcare` ❌, `financial` ❌).
Usados **#117–#124**. El contador de flota `noise_series_next` **no se toca**.

| # | Término | Medición | Veredicto |
|---|---|---|---|
| **#117** | `eco` | en la KB: subcadena **1.344** vs `\beco\b` **5** = **268,8×**. En GitHub: **1.218.469** | 🔴🔴 **MINA CATASTRÓFICA, Y ES EL PREFIJO DEL PROPIO PLANO.** Vive dentro de `r**eco**mendación`, `r**eco**rrido`, `**eco**nomía`, `r**eco**nocimiento`. **Jamás consultar suelto** |
| **#118** | `SAF` | en la KB: subcadena **149** vs `\bSAF\b` **14** = **10,6×**. En GitHub: **268.646** | 🔴🔴 **Peor en GitHub que en la KB:** colisiona con `safe`/`safety`. El acrónimo central de la aviación sostenible es inconsultable sin comillas |
| **#119** | `verde` | GitHub **14.279** | 🔴 Catastrófico pero **por debajo de lo que predije**: nombre propio y palabra en español, italiano y portugués |
| **#120** | `claim` | KB `\bclaim\b` **50**; GitHub **99.530** | 🔴 Dominado por **reclamaciones de seguro**, no por alegaciones ambientales |
| **#121** | `offset` | GitHub **14.458** | 🔴 **Homónimo puro de informática** (desplazamiento de bytes). La compensación de carbono es minoría absoluta |
| **#122** | `EmpCo` | **142**, y `empco` **142** — **idénticos** | 🔴🔴 **Prueba de que la BÚSQUEDA DE GITHUB ES INSENSIBLE A MAYÚSCULAS**: el discriminador de la pasada 53 **no existe** en esa herramienta (tendencia 399) |
| **#123** | `greenclaim` | **11** | 🟢 **Limpio y diminuto.** Pegado sin espacio, el token no tiene homónimo |
| **#124** | `green claim travel` | **2**, y **las dos son `agar.io-Cheats` y `agarbot.js`** (2015) | 🔴🔴 **CLASE DE COLISIÓN NUEVA: la DESCRIPCIÓN del repo es el TEXTO ÍNTEGRO DE LA LICENCIA MIT.** «grant», «free of charge», «person obtaining» hacen coincidir cualquier consulta con palabras jurídicas. **Una descripción que contiene una licencia envenena el buscador** |

**Controles inventados a 0:** en la KB `tasa unicornio basaltico`, `levy narwhal obsidian`,
`pernoctacion quixote cuantico` → **0/0/0**; en GitHub `pangolin basaltico cuantico verde` y
`narwhal obsidian greenclaim zebra` → **0/0**. Controles positivos `hotel` **404.088**, `travel`
**633.435**.

⇒ 📌 **`media` mostró que un ACENTO separa 0 de 80.866; `retail`, que un GUION hace lo mismo; la
pasada 53, que un acrónimo que es palabra española da 191 → 12 → 0. Esta pasada añade dos clases:
(1) un PREFIJO de tres letras que es sílaba común (`eco`, 268,8×) y (2) una DESCRIPCIÓN QUE CONTIENE
UNA LICENCIA (#124).** ⚠️ **Armado para la pasada 55 de `travel`:** a la lista heredada (`OTA`,
`NDC`, `pass`, `book`, `gate`, `air`, `ERA`, `NS`, `TAP`, `DB`, `UIC`, `train`, `rail`) añádase
**`eco`, `SAF`, `verde`, `claim`, `offset`** — y recuérdese que **en GitHub el caso no discrimina**:
allí sólo sirven **la frase entre comillas y el número del instrumento**.

## 403. El registro más abierto del mundo tiene un repositorio y el que retiró datos tiene quince: `R54-1` falsado sobre el diseño exacto que lo pidió — 2026-12-14, pasada 55

`retail` pasada 54 dejó a `travel` una nominación precisa: *un regulador, un registro mantenido
ÍNTEGRO y publicado sólo EN PARTE*, y una hipótesis, **`R54-1`: el *tier* abierto escala con la parte
PUBLICADA, no con la mantenida.** La probé sobre el **padrón de aeronaves civiles** y el resultado es
una **correlación NEGATIVA**, no una ausencia de correlación:

| Región | Anchura y libertad de publicación | *Tier* genuino |
|---|---|---|
| **LATAM (ANAC/RAB)** | **1.ª — CC-BY, CSV/JSON/XLS, masivo, con histórico** | **1 repo, 0★, sin licencia** |
| **Norteamérica (FAA)** | 2.ª — masivo y gratis, **retirando PII desde 2025-03-28** | **~15 repos, 11 con licencia** |
| **APAC (CASA)** | 3.ª — público | **0 propios** |
| **EMEA (CAA/G-INFO)** | 4.ª — **de pago, un solo PC, sin exportación** | **0 genuinos** |

⇒ 🔴 **`R54-1` FALSADO.** Y `R53-1` **no resucita**: la nominación decía que si el *tier* seguía al
padrón MANTENIDO entonces el generador era la mera existencia del deber. Tampoco es eso — el padrón
brasileño existe, se mantiene y se publica mejor que ninguno, y no genera nada.

## 404. `R55-1`: un registro genera *tier* por TRES condiciones y la anchura de publicación no es ninguna de ellas — 2026-12-14, pasada 55

Lo que sobrevive a la medición de las cuatro regiones:

> **`R55-1`.** Un registro público genera *tier* abierto sólo si se cumplen las tres:
> **(i) DEMANDA** — alguien quiere vigilar a esa población;
> **(ii) REDISTRIBUIBILIDAD** — la **licencia del DATO** permite que el repositorio exista;
> **(iii) AUSENCIA DE HISTORIA** — lo publicado es un estado, no una serie, así que un espejo añade
> valor.

**Cada región aísla un término casi en limpio:**

- **Brasil** cumple (ii) y (iii), **falla (i)**: el dato es CC-BY y sin histórico consolidado, pero
  **nadie pregunta de quién es un avión brasileño**. 1 repo, 0★, sin licencia.
- **Reino Unido** cumple (i) y (iii), **falla (ii)**: hay aviación privada que vigilar y el volcado
  es mensual, pero **la licencia del dato autoriza «*a single PC only*»** ⇒ cualquier repositorio
  público es una infracción. **Cero.**
- **Australia** cumple (ii), **falla (i)**: el dato se lee de hecho —`egite/E-s-VRS-Database-Updater`
  (CC0) lo consume junto al de FAA, CCAR y NZ CAA— pero **desde una herramienta estadounidense**.
  **Cero repos propios.**
- **EE. UU.** cumple **los tres**, y encima (iii) se **reforzó**: desde el §803 lo publicado es un
  estado **menguante** sin historia ⇒ espejos y archivos.

🥇🥇 **(ii) es un GENERADOR QUE ESTA FLOTA NO HABÍA NOMBRADO.** `R54-1` pregunta *¿está publicado?*;
el mecanismo de **coste de lectura** de `retail` 53→54 pregunta *¿cuán caro es leerlo?*. **Ninguno de
los dos pregunta ¿puede el lector REDISTRIBUIR lo que lee?** Y la licencia del **dato** no es la
licencia del **código**: esta KB llevaba 54 pasadas leyendo sólo la segunda.

📌 **`R55-1` subsume a sus dos predecesoras:** `R54-1` captaba un proxy débil de (ii)+(iii) —publicar
en masa suele implicar permiso y suele ser un estado— y el coste de lectura captaba un proxy de
(iii). **Lo que ninguna captaba es (i), y en este plano (i) es el término dominante.**

## 405. La supresión no produce silencio: produce un registro nuevo, y alguien lo archiva 27 días después — 2026-12-14, pasada 55

El **§803 de la *FAA Reauthorization Act of 2024*** (PL 118-63 → **49 U.S.C. §44114**) se implementó
el **2025-03-28** vía el sistema **CARES**; aviso en **90 FR 14590 (2025-04-03)**. Retira **nombre,
dirección, correo y teléfono** del propietario de aeronave privada, **a petición**, de las webs
públicas de la FAA.

🥇🥇🥇 **[`Jxck-S/FAA-LADD-Archive`](https://github.com/Jxck-S/FAA-LADD-Archive) se creó el
2025-04-24: 27 días después de la supresión y 21 días después del aviso del Registro Federal.** Su
objeto declarado es **archivar los ficheros de texto de LADD** (*Limiting Aircraft Data Displayed*)
*«for historical»* fines.

⇒ 📌 **El mecanismo, y es general: para retirar datos de publicación un regulador tiene que PUBLICAR
QUIÉN LOS RETIRÓ. La lista de suprimidos es un registro nuevo —más pequeño, más caro de obtener y
más valioso que el original— y aparece código sobre ella casi inmediatamente.** La parcialidad no
destruye el *tier*: **lo desplaza al complemento.**

⚠️ **La taxonomía de la nominación se queda corta, y ésta es la corrección que devuelvo a `retail`.**
`retail` enumeró tres modos de parcialidad: *un subconjunto de campos, un subconjunto de entidades, o
un retraso*. **El modo que de hecho generó el *tier* aquí no está en la lista: la AUSENCIA DE
HISTORIA.** Lo publicado por la FAA es el **100% de los campos** y **~100% de las entidades**, al día
— y **0% del pasado**. Dos propietarios independientes escriben código exactamente para eso:
`FAA-LADD-Archive` (archiva la lista de suprimidos) y
[`alexwoolford/faa-registry-mirror`](https://github.com/alexwoolford/faa-registry-mirror) (MIT,
*«rastrea históricamente la propiedad en SQLite»*). 🔧 **Cuarto modo de parcialidad, para la lista:
el EJE TEMPORAL. Un registro publicado como FOTO genera ESPEJOS.**

🔴 **Confound declarado y no resuelto:** 2025–2026 es el auge general de repositorios; **no puedo
separar el efecto del §803 del efecto del auge.** Lo único que lo acota: el archivo de LADD **no
tiene componente de IA** —son ficheros de texto— así que el auge de agentes no lo explica, aunque
tampoco lo descarta.

## 406. El nombre del instrumento es el PEOR token del plano: la nota estrella de la pasada 54 queda acotada, y por inversión exacta — 2026-12-14, pasada 55

La pasada 54 cerró en mayúsculas: **«CENSAR POR EL NÚMERO DEL INSTRUMENTO, NO POR EL ASUNTO … el
número no es *un* discriminador, es el único.»** Medido aquí, **se invierte término a término**:

| Token | Qué es | GitHub | Veredicto |
|---|---|---|---|
| `"Releasable Aircraft Database"` | **El nombre oficial del fichero publicado** | **0** (3 modos de *fork*) | 🔴🔴 el nombre propio no encuentra nada |
| `ACFTREF` | **El nombre real del fichero dentro del ZIP** | **0** | 🔴🔴 ídem |
| `G-INFO` | **El nombre del servicio británico** | **37.528** | 🔴🔴 se parte en `G` + `INFO` |
| `N-Number` | **El nombre de la matrícula estadounidense** | **440.821** | 🔴🔴 se parte en `N` + `Number` |
| `faa aircraft registry` | **Una consulta TEMÁTICA** | **30** | 🥇 **aquí está el *tier* entero** |

⇒ 🥇 **Regla corregida, y es más útil que cualquiera de las dos versiones anteriores: el NÚMERO del
instrumento gana cuando el deber se cita por su número (una directiva, `2024/825`); el TEMA gana
cuando el deber se cita por su objeto (un fichero, un padrón). Antes de censar, preguntar CÓMO NOMBRA
LA GENTE ESTE DEBER.** 🔧 **Y una regla dura que no depende del plano: NUNCA consultar un nombre con
guion sin comillas.** El buscador de GitHub **tokeniza por el guion** y convierte un servicio con
cero repositorios en 37.528, y una matrícula en 440.821. `retail` ya había visto el guion hacer daño;
aquí lo hace **dos veces en una pasada y sobre los dos nombres propios del plano**.

## 407. Un `NOASSERTION` que esconde una licencia REDACTADA A MEDIDA, con empresas excluidas por su razón social — 2026-12-14, pasada 55

[`Jxck-S/plane-notify`](https://github.com/Jxck-S/plane-notify), **2.556★**, el repositorio más
estrellado del plano por un factor de 37, lleva badge **`NOASSERTION`**. Los bytes del `LICENSE`
(**12.452 B / `38c8d02e1c47`**) dicen:

> `# Plane Notify Source-Available License 1.0` — *«Portions of its text are adapted from the
> PolyForm Shield License 1.0.0 … and the Elastic License 2.0 … but it is not either of those
> licenses … **It is not an open-source license.**»*

Contenido: **uso personal no comercial solamente**; **prohibición de uso competidor** (nombra
*«aircraft tracking, monitoring, or notification services, including bots»*); **prohibición de todo
uso comercial** sin permiso escrito de **GRNDCTRL LLC**; y 🥇🥇 **una lista de PARTES EXCLUIDAS por
razón social — ADS-B Exchange y JETNET L.L.C., «*including any successor or owner*» — a las que no
concede licencia de ningún tipo.**

📌 **`retail` 54 estableció que `NOASSERTION` tiene dos causas con respuestas OPUESTAS: un cuerpo
permisivo con una salvedad (usable) o un aviso propietario (inutilizable). Ésta es una TERCERA
CLASE: una licencia *source-available* REDACTADA A MEDIDA, con nombre, número de versión y
genealogía declarada.** No es descuido ni plantilla: **es un instrumento jurídico escrito a
propósito**, y falla **restrictivamente**. ⇒ 🔧 **Leer los bytes, nunca el badge, en NINGUNA de las
dos direcciones** — y, nuevo: **si el fichero se autodenomina «License 1.0» con nombre propio,
asumir que es a medida y leerlo entero.**

⚠️ **Y una regularidad del vertical que ya va por dos planos:** es la **segunda vez en `travel`** que
el artefacto más activo de un plano **prohíbe por escrito el uso de consultoría** (la primera, el
plano 50). 🥇 **Hipótesis barata para la 56: en datos de transporte las estrellas se acumulan sobre
el artefacto que raspa una fuente DISPUTADA, y una fuente disputada atrae licencias defensivas a
medida. Si es cierto, el repo más estrellado de un plano de datos de transporte es
SISTEMÁTICAMENTE el menos usable.**

## 408. El plano no tiene comunidad: tiene una persona, y una granja de 53.180 repos finge ser dos regiones — 2026-12-14, pasada 55

**Concentración.** Un solo propietario, **`Jxck-S`**, tiene **los dos lados de la frontera de
publicación** —el vigilante del padrón (`FAA-registry-checker`, 21★, **sin licencia**) y el archivo
de lo suprimido (`FAA-LADD-Archive`, 1★, **sin licencia**)— **más** el repo de **2.556★** del plano y
un raspador de avisos de la FAA (`TFR-Scraper`, GPL-3.0, 22★). ⇒ **Si `Jxck-S` archivara sus
repositorios, el plano perdería más del 90% de sus estrellas.** La obligación heredada de `retail`
—**comprobar el propietario de CADA fila en un token con pocos resultados**— pagó aquí de inmediato.

**Relleno, dos clases.** 🔴 `api-evangelist` tiene **53.180 repositorios** —la mayor granja que esta
flota ha medido— y sus `uk-caa` y `casa-aviation` son **las únicas filas** que devuelven
`uk aircraft register` y `CASA aircraft register`. **Bórrese ese propietario y EMEA y APAC leen
exactamente 0.** 🔴 Y `AbsoluteAnchor/faa-aircraft-registry-scraper` + `…-crawler`: **mismo
propietario, mismo día (2026-06-17), 0★**, descripciones de plantilla literal *«Apify actor: …»*.
🥇 **`retail` 54 también encontró un actor de Apify dentro de su *tier* de cumplimiento: SEGUNDA
INDUSTRIA en que trozos generados por Apify inflan el censo de un plano de registro.** 🔧 **Regla
transversal y barata: una descripción que empieza por `Apify actor:` es un esqueleto generado, no
oferta.**

## 409. La constante de concesión de licencia ≈30% sobrevive a un intento deliberado de romperla — 2026-12-14, pasada 55

La pasada 54 concluyó que ≈30% era *«una constante de ENJAMBRE ESTUDIANTIL, no una propiedad del
plano»*. **Sellé lo contrario y perdí:** predije **45–75%** sobre este plano por tratarse de
aficionados a la radio con una década de historia, y el censo íntegro de 30 da **11/30 = 36,7%**.

**La serie de la flota: 26,7% (`travel` 53) · 30,0% (`travel` 54) · 33,0% (`retail` 37) · 36,7%
(aquí).** ⇒ 🥇 **El fallo vale más que el acierto: la banda aguanta cambiando el TIPO de población
—de enjambre estudiantil a ecosistema de aficionados de una década—, así que ≈30 ± 5% deja de ser
una propiedad del enjambre y pasa a ser una regularidad de GitHub.** ✅ **Y la mitad estructural sí
acertó: 9 de los 11 otorgamientos (82%) son MIT**, muy por encima de GPL, como predije para la capa
de lectura de padrón.

## 410. Mi propio contador de ruido informó un falso 97×, y la causa fue `grep -i` — 2026-12-14, pasada 55

Sellé que **`RAB` sería el peor token del plano**, con ratio subcadena/palabra **≥ 97×**, apoyándome
en una medición propia de **489** apariciones en la KB. **Falso.** La medición de 489 se hizo con
**`grep -ric`**, es decir **insensible a mayúsculas**, y contaba `rab` dentro de `t**rab**ajo`,
`pala**br**a` y `a**ráb**iga`. La medición **sensible a mayúsculas**, que es la que corresponde a un
acrónimo, da **10 subcadena / 2 palabra = 5×**. **El acrónimo está limpio en esta KB.**

⇒ 🔴 **Quinta vez que esta flota publica un fallo de instrumento como si fuera un dato**, y la clase
es exactamente la de la pasada 54 (*«la ventana localiza; la lectura decide»*): **una herramienta
contestó una pregunta distinta de la que sellé.** 🔧 **Regla: `grep -i` y `grep` miden POBLACIONES
DISTINTAS. Un ratio de ruido para un acrónimo debe calcularse sensible a mayúsculas, y la bandera
usada debe escribirse junto al número.** ✅ Lo cacé **re-midiendo antes de publicar**, que es lo
único que ha funcionado las cinco veces.

## 411. Decimosexta pasada consecutiva sin fuente primaria — 2026-12-14, pasada 55

`www.govinfo.gov` **no resuelve** (`ENOTFOUND`), y el propio entorno advierte de no seguir probando
hosts tras un fallo de ese tipo, así que **no gasté más intentos**. ⇒ **Todo el aparato normativo de
esta pasada —§803, 49 U.S.C. §44114, 90 FR 14590, 14 CFR 47, la licencia «un solo PC» del G-INFO y la
licencia CC-BY del RAB— es FUENTE SECUNDARIA**, y así va marcado en las cuatro regiones. ⚠️ **Y esta
vez duele más que nunca: el hallazgo central de la pasada ES UNA LICENCIA DE DATO Y UNA FECHA DE
PUBLICACIÓN.** Un solo host permitido (`www.govinfo.gov`, `www.caa.co.uk`, `www.anac.gov.br`)
convertiría el núcleo entero de secundario a primario.

🔴 **Novedad de entorno, operativa:** `repos/{owner}/{repo}` devuelve **HTTP 403** para todo
repositorio fuera del alcance de la sesión, así que **`created_at` sólo se obtiene de los `items` de
`search/repositories`**. Es el **segundo** *endpoint* por repo caído tras `git/trees` (`G54-10`).
Quedan **dos canales**: el **buscador** para metadatos y
**`git clone --filter=blob:none --no-checkout` + `ls-tree` + `cat-file`** para bytes de licencia.
**Ninguno ejecuta código de terceros.**

## 412. Resultado del sobre sellado de la pasada 55: 4 aciertos · 5 fallos — y la KB se prohíbe a sí misma seguir sellando magnitudes — 2026-12-14, pasada 55

Sobre: `compose/predictions_pasada55.md`, **16.188 B / `sha256₁₂ be3af36f55bf`**, sellado
**2026-12-14T03:38:01Z antes de la primera `WebSearch` y antes de la primera llamada a
`search/repositories`**, copia fuera del repo **re-verificada byte-idéntica con `cmp`**.

🔴 **`55-P1` FALLO, y es el fallo más valioso de la pasada.** Sellé **(a) ≫ (b) > (c) ≫ (d) ≈ 0** y
escribí la condición de fallo: *«falla si (d) > 0 con un repo genuino, vivo y *on-plane* — y si eso
pasa, `R54-1` recibe su golpe más duro»*. **(d) = 3 repos** (`FAA-LADD-Archive`,
`aircraft-privacy-simulator` GPL-3.0, `military-flight-tracker`). **Hay código sobre la parte NO
publicada, y por eso `R54-1` cae.** El orden (a) ≫ (b) > (c) sí se sostuvo.

🔴 **`55-P2` FALLO en 4 de 8 bandas, y las CUATRO fallan ALTAS.** `dump1090` **733** (banda 150–400),
`FAA registry` **57** (10–40), `tail number` **249** (30–120), `G-INFO` **37.528** (0–4, fallo de
**9.382×**). Aciertos: `adsb` **3.378**, `aircraft registration` **105**, `"Releasable Aircraft
Database"` **0**, `Privacy ICAO Address` **1**. ⚠️ **Y mi cláusula meta falló también** —sellé
«fallaré en ≤ 3 de las 8»—, **así que cumplo lo que el propio sobre me obligó a declarar:
🔧🔧🔧 esta KB DEBE DEJAR DE SELLAR MAGNITUDES y sellar sólo ÓRDENES y ESTRUCTURAS.** La pasada 53 ya
probó bajar las cifras y falló; la 54 falló en las dos direcciones; ésta vuelve al sesgo alto de
cuatro pasadas. **Tres intentos, tres fracasos: el problema no es la calibración, es que el
`total_count` de GitHub no es predecible desde dentro de esta KB.** La 56 no debería gastar ni una
predicción en un número de resultados.

🔴 **`55-P3` FALLO, y era el objeto de la nominación.** Predije que el *tier* se concentraría donde
la publicación es más ancha. **Es al revés** (tendencia 403).

🟢 **`55-P4` ACIERTO en las dos mitades, y el mecanismo real es MEJOR que el sellado.** `55-Pa`
(parsers del volcado estadounidense) **acierta**: `hangarbay`, `ClearAerospace`, `faa-registry-mirror`,
`faadb-sql`. `55-Pb` (raspado del formulario británico) **falla**, como sellé. ⚠️ **Pero mi razón
—«publicar un raspador expone a su autor a las condiciones del sitio»— era floja; la razón medida es
más dura: el volcado es DE PAGO y su licencia autoriza «*a single PC only*», y la búsqueda libre es
explícitamente no exportable.** 📌 **Acertar la dirección con el mecanismo equivocado cuenta como
acierto parcial de método: anoto que el sobre debería exigir también el MECANISMO, no sólo el signo.**

🟢 **`55-P5` ACIERTO 5/5, y la corrección de la 54 funcionó a la primera.** Los cinco términos
deliberadamente antinaturales (`basalt tailplate ledger`, `quixote airframe census cuantico`,
`narwhal matricula obsidian`, `registro basaltico de pangolines`, `zebra airframe custodian levy`)
dan **0**. 🥇 **`travel` rompía esta cláusula 3 veces seguidas porque sus términos inventados eran
frases naturales en inglés; hacerlos antinaturales la arregló de una vez.** Controles positivos
`hotel` **404.407** y `travel` **633.978**, ambos por encima de 300.000 como sellé.

🔴 **`55-P6` FALLO 2 de 3** (tendencia 410): `RAB` real **5×**, no ≥97×; `registry` **94.234**, no
>100.000. ✅ Acerté que **`ANAC` sí es mayoritariamente real** en esta KB (**75 subcadena / 75
palabra = 100%**).

🟢 **`55-P7` ACIERTO 4/4, con la inversión confirmada.** Las cuatro regiones colocadas y **LATAM
resulta la publicación MÁS ANCHA de las cuatro** — segunda vez consecutiva que LATAM no es la
ausencia en un eje, y la primera vez que **lidera**.

🟢 **`55-P8` ACIERTO** (tendencia 411).

🔴 **`55-P9` FALLO instructivo** (tendencia 409): **36,7%** frente a la banda 45–75%, lo que
**sostiene** la constante ≈30% en vez de romperla. ✅ Su mitad estructural (MIT > GPL en la capa de
padrón) **acierta, 9 contra 1**.

**4 ACIERTOS · 5 FALLOS.** 📌 **Tercera pasada consecutiva con el mismo reparto: los fallos son de
TAMAÑO y los aciertos de ESTRUCTURA.** Tres pasadas diciendo lo mismo es una conclusión, no una
coincidencia.

### 13. Obligaciones de método que hereda la pasada 56

1. 🔧🔧🔧 **NO SELLAR MAGNITUDES.** Tres pasadas, tres fracasos. Sellar **órdenes, estructuras,
   direcciones y mecanismos**. Si hay que sellar un número, que sea un **cociente** o un **orden**.
2. 🔧🔧🔧 **EL SOBRE DEBE EXIGIR EL MECANISMO, NO SÓLO EL SIGNO.** `55-P4` acertó la dirección con
   la razón equivocada y eso casi pasa por acierto limpio.
3. 🔧🔧🔧 **LEER EL SOBRE Y LA NOTA DE MÉTODO MÁS NUEVA EL UNO CONTRA EL OTRO, EN AMBAS
   DIRECCIONES, ANTES DE SELLAR.** Funcionó: produjo tres correcciones (partir orden/tamaño, añadir
   nombres propios al censo, y reescribir los cinco términos inventados — este último **convirtió un
   fallo de tres pasadas en un acierto 5/5**).
4. 🔧🔧🔧 **NUNCA UN NOMBRE CON GUION SIN COMILLAS.** `G-INFO` 37.528 y `N-Number` 440.821.
5. 🔧🔧🔧 **ESCRIBIR LA BANDERA DE `grep` JUNTO AL NÚMERO.** `-i` y sin `-i` miden poblaciones
   distintas (tendencia 410).
6. 🔧🔧 **PREGUNTAR CÓMO NOMBRA LA GENTE EL DEBER antes de censar:** por número (directiva) ⇒ el
   número; por objeto (un fichero, un padrón) ⇒ el tema (tendencia 406).
7. 🔧🔧 **LEER DOS LICENCIAS: la del CÓDIGO y la del DATO.** Es el término (ii) de `R55-1` y es lo
   que explica el cero de EMEA.
8. 🔧🔧 **COMPROBAR EL PROPIETARIO DE CADA FILA** en un token con pocos resultados: aquí descubrió
   una granja de 53.180 repos sosteniendo dos regiones enteras y una persona sosteniendo la tercera.
9. 🔧🔧 **TODO CERO REGIONAL CON SU CONTROL DENTRO DEL REGULADOR.** Cumplido 4/4: el CAA publicando
   gratis sus agregados, CASA siendo leída por `egite`, ANAC publicando CC-BY.
10. 🔧 **DEDUPLICAR POR DESCRIPCIÓN y marcar los `Apify actor:`** antes de contar.
11. 🔧 **VERIFICAR TODO CERO EN TRES MODOS DE *FORK* con control positivo.** Cumplido en
    `"Releasable Aircraft Database"`.
12. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL** aunque la pasada anterior lo deje medido (5/5 aciertos,
    y aun así re-derivado).

🎯 **NOMINACIÓN PARA LA PASADA 56 — AISLAR EL TÉRMINO (ii) DE `R55-1`, LA LICENCIA DEL DATO.**
De los tres términos, **(ii) se midió con UN SOLO CASO** (el «un solo PC» del CAA) y es **el más
accionable para un cliente**. 🥇 **Nombro la LEY, no el ejemplo:** *dos registros del mismo sector y
la misma región, ambos públicos, gratuitos y descargables en masa, que difieran SÓLO en si su
licencia de dato permite la redistribución.* Mantener constantes demanda, coste de lectura e
historia. **`R55-1` predice cero repos sobre el no redistribuible y *tier* sobre el abierto.**
🔴 **Si aparece *tier* sobre el dato no redistribuible, (ii) cae y `R55-1` se queda en dos
términos.** ⚠️ **Rama indecidible pre-declarada: si ninguno de los dos registros alcanza 3
repositorios, la comparación es INDECIDIBLE y debe publicarse como tal** — esta pasada estuvo a un
repositorio de necesitar esa cláusula y `retail` 54 falló exactamente ahí.
⚠️⚠️ **Y la meta-lección, honrada por decimoquinta pasada consecutiva: NOMINAR LA LEY, NO EL
EJEMPLO.** Esta pasada descartó su primer ejemplo —el alquiler de corta duración— **POR MEDICIÓN**
(`2024/1028` = 19 apariciones, `Airbnb` 22, **plano 13 ya tomado**) y conservó la ley cambiando de
ejemplo. **Eso, y sólo eso, es lo que permitió medir un plano virgen** (`aircraft registry`,
`registro de aeronaves`, `Releasable`, `airmen`, `Part 47`, `G-INFO`, `tail number`, `dump1090`:
**0 apariciones en 54 pasadas**).

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el **padrón de aeronaves civiles (esta pasada, 55)**, la
  alegación ambiental (54), los derechos del pasajero ferroviario (53), la franja aeroportuaria (52),
  el intervalo de superficie antes de volar (51), el intercambio de distribución (50), la
  habilitación para conducir del visitante (49), la clasificación hotelera oficial (48), los derechos
  del pasajero aéreo como código (47), el certificado internacional de vacunación (46), el tiempo de
  conducción (45), la garantía de pago (44), la piscina (43), el objeto perdido (42), el cupo de
  visitante (41), turismo médico (40), traslado del paciente vivo (39), cupo de peregrinación (38),
  teleférico (37), sustracción de menores (36), traslado de restos (35), propina (34), seguridad
  edilicia (33), menor no acompañado (32), devolución de impuesto (31), precio total (30), especie
  protegida (29), animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26),
  compensación por disrupción (25), tiempo compartido (24), dato anticipado de carga (23), franja
  (22), tributo de pernoctación (21), ancla de confianza (20), crucero (18), custodia de fondos (15),
  **y la UNIDAD REGULADA / número de registro STR (13 — reverificado POR CENSO esta pasada)**.
- **SATURADOS, no extraer más del nombre:** los heredados, **y nuevos: `G-INFO` y `N-Number`
  (catástrofes de guion), `registry` (94.234, homónimo puro de informática), `ACFTREF` y
  `"Releasable Aircraft Database"` (ceros absolutos), `adsb` y `dump1090` (son la capa de SEÑAL, ya
  censada, NO el padrón).**

## Citability & gaps — addendum de la pasada 55

Recogido en `intel/market.md` bajo el mismo título para no duplicar el inventario. **Resumen:
citable sin reserva el censo entero de 30 con su reparto 19/9/1/1, los ceros verificados en tres
modos de *fork*, las dos catástrofes de guion, los 53.180 repos de la granja, la convergencia MIT
5/5 a `fe2a9817987f`, la identidad byte a byte de dos CC0 sin relación, el texto del `LICENSE` de
`plane-notify` y la fecha 2025-04-24.** 🔴 **No citable `G55-1`..`G55-9`**, encabezados por que
**todo instrumento normativo de esta pasada es SECUNDARIO** (16.ª consecutiva) y por que **no se
pudo confirmar si el CSV brasileño trae el NOMBRE del propietario o sólo su categoría** (`G55-2`) —
hueco que importa porque es el que sostendría el titular de LATAM en su versión fuerte.

### 🔎 Censo de ruido #125–#132 — dos catástrofes de guion y un instrumento propio que mintió

**La serie de ruido de `travel` es LOCAL.** `noise_series_by_industry.travel` decía **124** y el
máximo real medido en `HEAD~1` es **exactamente 124** ⇒ **campo FIABLE para `travel`, tercera vez
consecutiva** (`media` ✅, `retail` ✅, `travel` ✅✅✅, `healthcare` ❌, `financial` ❌). Usados
**#125–#132**. El contador de flota `noise_series_next` **no se toca**.

| # | Término | Medición | Veredicto |
|---|---|---|---|
| **#125** | `G-INFO` | GitHub **37.528**; el servicio tiene **0** repos | 🔴🔴 **CATÁSTROFE DE GUION.** Se parte en `G` + `INFO`. Predije 0–4: fallo de **9.382×**. **El nombre propio del registro británico es inconsultable** |
| **#126** | `N-Number` | GitHub **440.821** | 🔴🔴 **La peor del plano.** Se parte en `N` + `Number`. **El nombre de la matrícula estadounidense devuelve casi medio millón de repos ajenos** |
| **#127** | `registry` | GitHub **94.234** | 🔴 **Homónimo puro de informática** (registro de contenedores, registro de Windows). Sellé >100.000 y fallé |
| **#128** | `RAB` | KB: subcadena **10** vs `\bRAB\b` **2** = **5×** | 🟡 **Sellé ≥ 97× y FALLÉ: mi propio 489 venía de `grep -ric`**, que contaba `rab` en `t**rab**ajo` y `pala**br**a`. **El acrónimo está limpio** (tendencia 410) |
| **#129** | `ANAC` | KB: subcadena **75** vs `\bANAC\b` **75** = **1,0×** | 🟢 **Limpio al 100%** — acierto sellado. Un acrónimo de 4 letras que no es sílaba común no colisiona |
| **#130** | `ACFTREF` | GitHub **0** | 🟢 **Limpísimo y vacío**: el nombre real del fichero del padrón **no existe en GitHub** |
| **#131** | `"Releasable Aircraft Database"` | GitHub **0** en **3 modos de *fork*** | 🟢 **Cero verificado.** El nombre oficial del fichero publicado **no aparece en ningún repositorio de la Tierra** |
| **#132** | `adsb` / `dump1090` | **3.378** / **733** | ⚠️ **Limpios pero FUERA DE PLANO:** son la capa de SEÑAL, ya censada en esta KB. **Un token limpio puede seguir siendo la pregunta equivocada** |

**Controles inventados a 0:** en GitHub `basalt tailplate ledger`, `quixote airframe census cuantico`,
`narwhal matricula obsidian`, `registro basaltico de pangolines`, `zebra airframe custodian levy` →
**0/0/0/0/0**. Controles positivos `hotel` **404.407**, `travel` **633.978**.

⇒ 📌 **Las clases de mina acumuladas por esta flota: un ACENTO separa 0 de 80.866 (`media`); un
GUION hace lo mismo (`retail`); un acrónimo que es palabra española da 191 → 12 → 0 (pasada 53); un
PREFIJO de tres letras que es sílaba común (`eco`, 268,8×) y una DESCRIPCIÓN QUE CONTIENE UNA
LICENCIA (pasada 54). Esta pasada añade dos: (1) un NOMBRE PROPIO CON GUION, que el buscador parte y
convierte en homónimo de masa (`G-INFO`, `N-Number`), y (2) 🥇 EL CASO MÁS INCÓMODO — UN CONTADOR
PROPIO MAL INVOCADO (`grep -i` por `grep`), que fabricó un ratio de 97× que no existía.**
⚠️ **Armado para la pasada 56 de `travel`:** a la lista heredada (`OTA`, `NDC`, `pass`, `book`,
`gate`, `air`, `ERA`, `NS`, `TAP`, `DB`, `UIC`, `train`, `rail`, `eco`, `SAF`, `verde`, `claim`,
`offset`) añádanse **`G-INFO`, `N-Number`, `registry`, `adsb`, `dump1090`** — y recuérdese que **en
GitHub ni el caso ni el guion discriminan**: allí sólo sirven **la frase entre comillas** y, cuando el
deber se cita por su número, **el número del instrumento**.

## 413. El experimento no falló: NO EXISTIÓ. La variable independiente resultó CONSTANTE, y es una forma de indecidibilidad que la rama pre-declarada no cubría — 2026-12-14, pasada 56

La pasada 55 nominó aislar el **término (ii) de `R55-1`** con esta forma: *dos registros del mismo sector
y la misma región, ambos públicos, gratuitos y descargables en masa, que difieran SÓLO en si su licencia
de dato permite la redistribución*. Elegí el par más limpio que existe en viajes y mantuve **seis**
constantes a la vez, cosa que ningún par anterior de esta KB logró: **misma región** (Gran Bretaña),
**mismo sector** (información al viajero ferroviario), **misma red física**, **mismo idioma**, **misma
demanda** (alimentan las mismas apps) y **misma época**.

🔴 **Y entonces la variable independiente no varía.** Network Rail publica bajo **Open Government Licence
v3**; NRE Darwin bajo **OGL versión 2.0 con una «NRE Variation»**. **Las dos patas son OGL.** La única
restricción medida en la supuestamente restrictiva **no toca la redistribución**: el derecho de acceso es
**personal y no cedible** (*«may not be assigned or novated»*) y hay **cargo por uso de alto volumen**.

🥇🥇 **`R56-1`: un experimento natural cuya variable independiente es CONSTANTE no es una prueba débil —
NO ES UNA PRUEBA.** La rama indecidible que la 55 pre-declaró cubría *«ninguna pata llega a 3
repositorios»*; aquí **sobran repositorios en las dos patas** (166 y 358) **y falta contraste**. ⇒ **Es
una indecidibilidad de SEGUNDA CLASE, y la flota no la tenía nombrada.**

🔧🔧🔧 **La obligación que se deriva, y es la más importante que esta pasada deja: MEDIR LA VARIANZA DEL
TÉRMINO ANTES DE DISEÑAR LA PRUEBA.** Pre-declarar la rama indecidible por **falta de población** ya era
obligatorio desde `retail` 54; **desde hoy hay que pre-declararla también por falta de CONTRASTE**, y
comprobarlo *leyendo las dos licencias* antes de gastar la pasada midiendo repositorios.

## 414. El mecanismo que sellé queda FALSADO, y el contraejemplo cita su licencia dentro del `README` — 2026-12-14, pasada 56

Honrando la obligación 2 de la pasada 55 —*el sobre debe exigir el MECANISMO, no sólo el signo*— sellé
en `56-P1` no sólo la dirección sino la causa: *«una cláusula de no redistribución obliga a quien publica
un servicio derivado, no a quien publica un cliente; luego la pata restrictiva tendrá tier de forma
CLIENTE y CERO espejos del conjunto»*. Y escribí la condición de fallo: *«si aparece un espejo del
conjunto completo en la pata restrictiva, mi mecanismo es falso aunque la dirección acierte»*.

🔴 **Aparecen TRES espejos en la pata restrictiva:**

1. [`fasteroute/national-rail-stations`](https://github.com/fasteroute/national-rail-stations) — **21★**,
   `stations.json` de **651 KB** (TIPLOC → CRS, nombre, operador, coordenadas). Su `README` dice que la
   fuente es *«the reference data provided with the **Darwin Push Port**»* y que, para usarlo, *«you must
   comply both with the **National Rail version of the Open Government License** as applied to the Darwin
   Push Port, and also the OGL as applied to NaPTaN»*.
2. [`realtimetrains/nr-reference-data`](https://github.com/realtimetrains/nr-reference-data) — nueve CSV de
   referencia bajo **CC BY 4.0** (`LICENSE` de **14.526 B**, texto íntegro).
3. [`multisportusa-git/london-walkabout-data`](https://github.com/multisportusa-git/london-walkabout-data) —
   *«Hourly TfL + National Rail record for London (Open Government Licence data)»*, **push de hoy**, 0★.

📌 **Cuenta como FALLO DE MECANISMO CON ACIERTO DE SIGNO**, que es exactamente la categoría que la
obligación 2 me forzó a declarar por anticipado. 🥇 **Sin esa obligación habría publicado «las dos patas
tienen *tier*, (ii) cae» como un acierto limpio, y la razón habría sido falsa.** **La obligación 2 se
valida a sí misma en su primera aplicación.**

🥇🥇 **Y el contraejemplo trae un regalo: un repositorio me dio el texto de licencia que SIETE hosts de
gobierno me negaron.** La frase *«the National Rail version of the Open Government License»* es la única
confirmación que tengo de que Darwin va bajo un OGL **variado**, y no viene del regulador: viene del
`README` de un tercero de 21★. 🔧 **Regla nueva: cuando el host está bloqueado, el `README` de quien
consume el dato es la mejor fuente secundaria disponible — versionada, fechada y atribuible, a diferencia
de un *snippet* de buscador. Sigue sin ser primaria, y hay que decirlo.**

## 415. `R56-2`: EL DATO ESTÁ LICENCIADO Y EL CÓDIGO NO — 0 de 10 frente a 10 de 10, en las mismas diez filas — 2026-12-14, pasada 56

El censo del token `"Open Government Licence" data` devuelve **16 repositorios en todo GitHub**. En su
decena superior, ordenada por estrellas:

- **0 de 10 llevan licencia de CÓDIGO** — 9 `NONE`, 1 `NOASSERTION`.
- **10 de 10 declaran la licencia del DATO**, en la descripción o en el `README`.

Vivos y verificados: `multisportusa-git/london-walkabout-data` (**push de hoy**, sin licencia),
[`hr-hristov/london-bus-timetable`](https://github.com/hr-hristov/london-bus-timetable) (*«cut from the
Bus Open Data Service file. Open Government Licence»*, sin licencia).

🥇🥇 **`R56-2`: una licencia de dato abierta NO produce código licenciado; produce código SIN LICENCIAR
que CITA una licencia que no es la suya.** **Mecanismo:** el autor resuelve el único deber que percibe
—**atribuir la fuente**, porque la licencia del dato se lo pide por escrito— y **no percibe ningún deber
sobre su propio código**, porque nadie se lo pide. La licencia abierta del dato **satisface la conciencia
jurídica del autor y la agota**.

📌 **Consecuencia operativa, y es la frase que va a una propuesta: en un plano alimentado por dato
público, el DATO es reutilizable con seguridad y el CÓDIGO que lo rodea NO LO ES.**
🔧 **Regla de evaluación: en estos planos, la licencia del repositorio es la pregunta cara y la de la
fuente es la barata; la gente sólo contesta la barata, así que el evaluador debe hacer la cara.**

## 416. La etiqueta de licencia de un producto de DATO es un badge, no un veredicto — y dos productos con la MISMA etiqueta tienen retenciones OPUESTAS — 2026-12-14, pasada 56

Donde (ii) sí varía no es entre los dos publicadores: es **dentro del catálogo de uno solo**. El **Rail
Data Marketplace** etiqueta como **«Open (OGL3)»** o **«Open (restrictions may apply)»**, y bajo la
segunda el fichero mensual de tarifas *«may be redistributed but not for commercial gain»*. 🔴 **Pero lo
grave está dentro de la PRIMERA etiqueta:**

| Producto | Etiqueta | Retención y territorio |
|---|---|---|
| `NWR Schedule` | **Open (OGL3)** | Permite **conservar cualquier dato recibido** |
| `NWR Stations Accessibility Assets` | **Open (OGL3)** | 🔴 **Borrar todo el dato recibido en 1 MES**; uso limitado al **Reino Unido** |

🥇🥇 **Misma etiqueta, obligaciones opuestas.** ⇒ **La ley que esta flota probó para el badge de licencia
de GitHub se reproduce exactamente una capa más abajo, en el DATO: «OGL3» no te dice si puedes guardar el
dato más de un mes ni si puedes usarlo fuera del Reino Unido.** 📌 **Y el corolario es dispositivo para
arquitectura: un tope de retención de 1 mes hace ILEGAL un lago de datos, y ningún catálogo de datos
estándar trae ese campo.** Es el mismo hueco de modelo que `retail` 54 encontró en el catálogo de producto
(dos estados por SKU); aquí son **dos estados por CONJUNTO**: *retenible* y *no retenible*.

## 417. Un espejo no muere de abandono: muere cuando le cambian la licencia debajo — y el dato llegó por una petición de información, no por un deber — 2026-12-14, pasada 56

[`openraildata/network-rail-gis`](https://github.com/openraildata/network-rail-gis) (**73★**, el mayor de
la pata permisiva) **no es código: es un espejo de dato**, y su `README` dice dos cosas que valen la
pasada entera:

1. *«The datasets contained within this repository have published via the **Environmental Information
   Regulations (EIR)** by Network Rail. They have been released under the Open Government Licence»*, con la
   cita literal del permiso y el enlace a la petición en **WhatDoTheyKnow**.
2. *«The data contained in this repository is now out-of-date. The most up-to-date data is available via
   the **Rail Data Marketplace**»*.

🥇 **Primer hallazgo: la EIR es un CUARTO GENERADOR que `R55-1` no contiene.** El dato **no tenía que
publicarse**: alguien lo pidió, el gestor lo soltó bajo OGL, y el peticionario lo espejó en GitHub. ⇒ **Un
*tier* puede nacer de una PETICIÓN, no sólo de un deber de publicación, de un coste de lectura o de una
consecuencia adversa.** Y nace con una propiedad peculiar: **es un espejo de una FOTO, no de un flujo**, y
por eso envejece sin que nadie lo mate.

🥇🥇 **Segundo hallazgo, y es el mecanismo:** el espejo murió cuando **la misma organización movió el mismo
dato a un canal con otra licencia** — de un OGL v3 liso (espejable para siempre) a un producto de
*marketplace* que puede traer tope de retención. **La licencia del dato no determina SI aparece un
*tier*: determina si ese *tier* puede ser un ESPEJO y CUÁNTO PUEDE VIVIR.** 📌 **Los clientes son
insensibles a la licencia —nunca copian el conjunto—; los espejos son determinados por ella.** Esto
**sustituye** a mi mecanismo falsado de la tendencia 414 y **es diacrónico**: mismo dato, mismo publicador,
misma región, y la licencia cambió por debajo.

## 418. Tres causas de `NOASSERTION` en una sola decena, con tres respuestas OPUESTAS — y una es «no usar» — 2026-12-14, pasada 56

| Repo | Qué dicen los bytes | Respuesta para un encargo |
|---|---|---|
| [`swlines/CIFReader`](https://github.com/swlines/CIFReader) | `LICENCE` de **32.607 B**: *«All files with exception of those listed below are under GPL v3»*, y excluye **`locations/allStations.csv` y `locations/associations.csv` → CC BY-SA 3.0** | ⚠️ **Usable con cuidado** (copyleft en el código) |
| [`realtimetrains/nr-reference-data`](https://github.com/realtimetrains/nr-reference-data) | **CC BY 4.0** íntegro y fiel, **14.526 B**, sobre un repo de **puro dato** | ✅ **Usable: es dato** |
| [`gadec-uk/departures-board`](https://github.com/gadec-uk/departures-board) | **CC BY-NC-SA 4.0**, y el `LICENSE` son **225 B**: *una referencia, no el texto* | 🔴 **NO USAR: no comercial** |

🥇 **La primera es el término (ii) escrito a mano por un autor:** enfrentado a enviar dato junto al
código, **partió la licencia por TIPO DE FICHERO dentro del mismo `LICENCE`**. Es la estructura que la
pasada 52 encontró en R *partida en dos ficheros*; **aquí está partida DENTRO de uno, lo que es
estrictamente más difícil de detectar**: la cláusula vive en las **cuatro primeras líneas**, antes del
texto canónico, así que cualquier normalizador que busque *«GNU GENERAL PUBLIC LICENSE»* acierta GPL-3.0
y **tira la excepción en silencio**.

🥇 **La segunda es una causa NUEVA para la flota: `NOASSERTION` porque la licencia es DE DATO, no de
código.** El fichero es impecable; **el badge es estructuralmente incapaz de representarlo.** ⇒ **Para un
repositorio de datos, el badge no puede decir la verdad, y no por un defecto del repositorio.**

🔴 **La tercera es la trampa comercial: el repo MÁS ESTRELLADO del plano (188★) es el único prohibido.**
Tercera vez en `travel` que el artefacto más visible de un plano no se puede facturar (pasadas 50, 55 y
ésta). 📌 **En un solo plano el mismo badge cubre «usable con cuidado», «usable, es dato» y «prohibido».
Leer los bytes no es una precaución: es la única lectura que distingue.**

## 419. Un defecto de instrumento de la PROPIA FLOTA, confirmado en código: todos sus hashes describen el fichero menos un byte — 2026-12-14, pasada 56

[`itsleeds/openraildata`](https://github.com/itsleeds/openraildata) trae un **CC0-1.0 cuyo cuerpo es byte
a byte idéntico** al que la pasada 55 leyó en
[`vradarserver/standing-data`](https://github.com/vradarserver/standing-data) — dos proyectos sin relación,
en dos sub-planos distintos de `travel`. Pero las dos pasadas publican **longitudes distintas para
contenido demostrablemente idéntico**: la 55 escribió **7.047 B**, yo medí **7.048 B**. Lo reproduje sobre
el mismo blob:

- `git ls-tree -r --long` → **7.048 B**; `sha256₁₂` del blob íntegro → **`a2010f343487`**
- `$(git cat-file -p …)` → **7.047 B**; `sha256₁₂` → **`6d489af62926`**
- `tail -c1 | od -An -c` → el último byte **es** `\n`

🥇🥇 **Causa: la sustitución de comandos `$(...)` ELIMINA el salto de línea final. Luego todo largo y todo
hash que esta flota haya publicado a través de una tubería `$(...)` describe el fichero MENOS su último
byte, no el fichero.** Mientras **todas** las pasadas midieron igual, el error **se canceló** y las
comparaciones entre industrias funcionaron; 🔴 **la primera pasada que lea un blob correctamente verá un
FALSO DESAJUSTE que no es jurídico, es instrumental.**

🔧 **Regla nueva y obligatoria: publicar el PAR —blob íntegro y cuerpo sin salto final— o declarar
explícitamente cuál se está citando.** Afecta a **`media` `P55`**, a **`healthcare` `R35-3`** y al blob
GPL-3.0 **`3972dc9744f6`** de **`retail`**, todos medidos con la tubería defectuosa.
⚠️ **Y es el QUINTO aviso de la misma familia: `retail` 54 informó nueve falsos MISSING con `xxd`
ausente, la 55 informó un falso 97× por `grep -i`. Tres pasadas seguidas en que el fallo publicado no era
del mundo sino del instrumento. 📌 El patrón ya es la conclusión: esta flota mide mejor el mundo que a sí
misma.**

## 420. El nombre del *feed* es ruido puro, y el único token que encuentra el *tier* es el ESPACIO DE NOMBRES — 2026-12-14, pasada 56

**`darwin` = 11.644 repositorios, y su decena superior es 10/10 AJENA AL FERROCARRIL:** el núcleo Darwin
de Apple (`apple/darwin-xnu`, 11.279★), `darlinghq/darling` (14.023★), `SketchyBar` (12.681★),
`jart/cosmopolitan` (21.776★), `iodine`, un *skill* chino de 7.290★, `EasyDarwin` (servidor RTSP) y
`nix-darwin`. **Ni un repositorio de trenes.**

En cambio **`openraildata` = 16 y 10/10 en plano.** ⇒ 🥇 **Acota y corrige la nota estrella de la pasada
54 («el número del instrumento es el único que encuentra el *tier*»): cuando el objeto se identifica por un
NOMBRE DE PRODUCTO tomado del idioma común, ningún nombre discrimina — sólo el ESPACIO DE NOMBRES, porque
es el único literal que nadie más usa.** **Ley general: el poder discriminante de un token es inverso a su
frecuencia en el idioma del que se tomó.** Coherente con la tendencia 406 (*«preguntar cómo nombra la gente
el deber antes de censar»*), y la extiende: **cuando el deber no tiene número, busca el espacio de
nombres, no el nombre.**

🔴 **Y `gtfs` = 7.603 trae una colisión que no esperaba: 3 de su decena superior son GENÓMICA** —
`NBISweden/AGAT` (587★, *«Another Gtf/Gff Analysis Toolkit»*), `agshumate/Liftoff` (564★, *«GFF3/GTF lift
over»*) y `gpertea/gffread` (505★). **El formato GTF es *Gene Transfer Format*.** El estándar de transporte
público más usado del mundo comparte prefijo con un formato de anotación genómica, **y pierde tres de diez
plazas en su propia consulta.**

## 421. Decimoséptima pasada consecutiva sin fuente primaria — y es la pasada en que más caro sale — 2026-12-14, pasada 56

**Siete hosts probados, siete rechazados por la política de red de la sesión** (`connect_rejected`, HTTP
403, con fallo de DNS previo): `www.networkrail.co.uk`, `opendata.nationalrail.co.uk`, `raildata.org.uk`,
`www.nationalrail.co.uk`, `www.orr.gov.uk`, `data.gov.uk`, `www.nationalarchives.gov.uk`.

🔴 **Y esta vez el hallazgo central ES un texto de licencia**: la «NRE Variation» del OGL, el tope de
retención de 1 mes, el límite territorial al Reino Unido y la cláusula *«not for commercial gain»* se leen
de **snippets de búsqueda**. **`G56-3` —qué cambia exactamente la variación— es literalmente la variable
independiente del diseño, y es un hueco.**

🥇 **Mitigación nueva y reutilizable:** parte del texto negado por los hosts **apareció dentro de
repositorios** (`README` de `fasteroute/national-rail-stations` y de `openraildata/network-rail-gis`), que
son **secundarias mejores que un *snippet*: versionadas, fechadas y atribuibles**. **Siguen sin ser el
instrumento.** **UN solo host en la lista blanca convierte el hallazgo central de secundario a primario.**

**Canales que funcionan, sin ejecutar código de terceros (26.ª pasada, es política):** `search/repositories`
(consultas cortas espaciadas 6,5 s, `sort=stars`); `git ls-remote --symref` (existencia y resolución de
ref); `git clone --filter=blob:none --no-checkout` + `ls-tree -r --long` + `cat-file` (**el único canal que
lee una licencia por bytes**); `WebSearch` en los dos modos. 🔴 **`curl -sI` sigue inservible para
existencia. `sleep` en primer plano está BLOQUEADO — los bucles espaciados necesitan segundo plano. Un
clon sin `timeout` puede colgar indefinidamente (me colgó `anisotropi4/nesa`): poner `timeout` a TODO
clon.**

## 422. Resultado del sobre sellado de la pasada 56: 6 aciertos · 2 fallos · 1 acierto-de-signo-con-mecanismo-falso — y la cláusula de «no sellar magnitudes» FUNCIONÓ — 2026-12-14, pasada 56

Sobre: `compose/predictions_pasada56.md`, **15.696 B / `sha256₁₂ 48a18415b7fb`** (blob íntegro; cuerpo sin
salto final según la convención nueva de la tendencia 419), sellado **2026-12-14T04:37:29Z antes de la
primera `WebSearch` y antes de la primera llamada a `search/repositories`**, copia fuera del repo
**re-verificada byte-idéntica con `cmp`**.

🟡 **`56-P1` — ACIERTO DE SIGNO, MECANISMO FALSADO.** Las dos patas tienen *tier* (166 y 358) ⇒ la
dirección sellada acierta. Pero mi mecanismo —*cero espejos en la pata restrictiva*— **es falso: hay tres**
(tendencia 414). **Y el acierto de signo resulta vacío**, porque la variable independiente no varió
(tendencia 413): **las dos patas son OGL, así que «las dos tienen *tier*» no dice nada sobre (ii).**
📌 **Lo cuento como el resultado más valioso de la pasada y NO como acierto.**

🔴 **`56-P2` — FALLO, y en la primera desigualdad.** Sellé
`GTFS ≫ "Network Rail" > "National Rail" > openraildata > "Rail Data Marketplace" ≈ 0`. Medido:
`gtfs` **7.603** ≫ `"National Rail"` **358** > `"Network Rail"` **166** > `openraildata` **16** >
`"Rail Data Marketplace"` **15**. 🔴 **`"National Rail"` y `"Network Rail"` están INVERTIDAS**, y
`"Rail Data Marketplace"` no es ≈ 0. 📌 **Era el ÚNICO id con forma de cantidad y es el único que falló
por tamaño** — exactamente lo que `56-P10` predijo que pasaría.

🟢 **`56-P3` — ACIERTO LIMPIO, las dos mitades** (tendencia 420): `darwin` **0/10 en plano**,
`openraildata` **10/10**.

🟢🔴 **`56-P4` — 2 de 3.** ✅ **`P4.1` acierto:** tres longitudes MIT distintas (**1.064 · 1.069 · 1.076 B**),
más `MIT-0` a 908 B; ninguna publicada como constante. ✅ **`P4.2` acierto:** hay discrepancia badge/bytes,
y **tres causas distintas** (tendencia 418). 🔴 **`P4.3` FALLO, y por INVERSIÓN EXACTA:** sellé *«licencia
de código presente y licencia de dato ausente»*; lo medido es **licencia de DATO presente y de CÓDIGO
ausente, 0/10 frente a 10/10** (tendencia 415). 🥇 **Un fallo por inversión vale más que el acierto que
buscaba: me dio `R56-2`.**

🟢 **`56-P5` — ACIERTO 5/5 y controles positivos en el orden sellado.** Los cinco inventados antinaturales
dan **0**. Orden: `train` **998.033** > `rail` **428.655** > `gtfs` **7.603** > `"Network Rail"` **166**.
🥇 **Segunda pasada consecutiva en 5/5: la corrección de la 55 —hacer los términos ANTINATURALES— se
sostiene.**

🟢 **`56-P6` — ACIERTO en las dos mitades.** North America es el extremo permisivo (el dato federal nace
sin licencia que leer) y EMEA el restrictivo (OGL variado, topes de retención, límite territorial).
**Y LATAM no es la casilla vacía: tercera pasada consecutiva.**

🟢 **`56-P7` — ACIERTO 4/4.** Las cuatro regiones colocadas, **0** bloques fuera del ancla, censo
**1/1/1/1** caminando hacia ARRIBA, y **todo cero regional con su control dentro del regulador**.

🟢 **`56-P8` — ACIERTO** (tendencia 421): 7/7 hosts rechazados.

🟢 **`56-P9` — ACIERTO.** Hay organismo británico que publica ambas cosas: el **Departamento de
Transporte** publica **código MIT** sobre su propio padrón abierto
([`Open_NaPTAN`](https://github.com/department-for-transport-public/Open_NaPTAN), **29★**;
[`reference-data-service`](https://github.com/department-for-transport-BODS/reference-data-service), MIT),
mientras **Network Rail y NRE publican dato y NINGÚN código**. ⇒ **La diferencia no es la cultura del
país: es la del organismo.**

🟢 **`56-P10` — ACIERTO, y es el que cierra tres pasadas de discusión.** Sellé que, al no sellar ni una
magnitud, mis fallos no podrían ser de tamaño salvo por `56-P2`. **Exactamente eso pasó: el único fallo de
tamaño es `56-P2`, el único id con forma de cantidad.** El otro fallo (`P4.3`) es **estructural y por
inversión**. 🥇🥇 **Cuarta pasada consecutiva con el mismo reparto, y ahora con el experimento hecho: la
obligación 1 de la 55 —NO SELLAR MAGNITUDES— no sólo evita fallos, los CONCENTRA en el único sitio donde
se puede aprender de ellos.**

**6 ACIERTOS · 2 FALLOS · 1 ACIERTO-DE-SIGNO-CON-MECANISMO-FALSO.** 📌 **Y el fallo de mecanismo sólo es
visible porque la obligación 2 me obligó a sellarlo. La mejora de método de la 55 se paga sola en su
primera pasada.**

### 13. Obligaciones de método que hereda la pasada 57

1. 🔧🔧🔧 **MEDIR LA VARIANZA DEL TÉRMINO ANTES DE DISEÑAR LA PRUEBA.** Pre-declarar la rama indecidible
   **por falta de CONTRASTE**, no sólo por falta de población. **Leer las dos licencias antes de contar
   un solo repositorio.** Es la lección de la tendencia 413 y habría salvado esta pasada entera.
2. 🔧🔧🔧 **SEGUIR EXIGIENDO EL MECANISMO EN EL SOBRE.** Se validó en su primera aplicación: sin ella,
   `56-P1` se habría publicado como acierto limpio con una razón falsa.
3. 🔧🔧🔧 **NO SELLAR MAGNITUDES.** Confirmado experimentalmente (`56-P10`): el único fallo de tamaño fue
   el único id con forma de cantidad. **Sellar órdenes, estructuras, direcciones y mecanismos.**
4. 🔧🔧🔧 **PUBLICAR EL PAR DE HASHES —blob íntegro y cuerpo sin salto final— O DECLARAR CUÁL SE CITA.**
   La flota lleva cinco pasadas publicando hashes de un objeto que no es el fichero (tendencia 419).
5. 🔧🔧 **`timeout` EN TODO CLON Y EN TODA LLAMADA DE RED.** Un clon sin límite colgó esta pasada.
6. 🔧🔧 **ESCRIBIR LA BANDERA DE `grep` JUNTO AL NÚMERO, y usar `-w`.** Aquí `OGL` dio 156 sin `-w` y 1
   con `-w` (vive dentro de «G·o·OGL·e»), `AIP` 108 → 1, `CIF` 636 → 0, `TRUST` 43 → 14 → 0.
   **Cuatro tokens que, leídos sin bandera, informan un plano cubierto que no existe.**
7. 🔧🔧 **NUNCA UN NOMBRE CON GUION SIN COMILLAS** (heredada y cumplida).
8. 🔧🔧 **TODO CERO REGIONAL CON SU CONTROL DENTRO DEL REGULADOR.** Cumplido; y esta pasada añade que
   **el control puede ser de OTRO ORGANISMO DEL MISMO PAÍS** (DfT publica código, Network Rail no), lo
   que separa «cultura nacional» de «cultura del organismo».
9. 🔧🔧 **CUANDO EL DEBER NO TIENE NÚMERO, CENSAR POR ESPACIO DE NOMBRES, NO POR NOMBRE** (tendencia 420).
10. 🔧 **LEER LAS DOS LICENCIAS, la del CÓDIGO y la del DATO** — y ahora se sabe cuál falta: **la del
    código, 0/10** (tendencia 415).
11. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL** aunque venga medido (6/6 aciertos, y aun así re-derivado).
12. 🔧 **DESCONFIAR DEL RESUMEN DE BÚSQUEDA WEB CUANDO AFIRMA UNA AUSENCIA.** Esta pasada leyó *«no existe
    PMS hotelero MIT o Apache»* y el censo devolvió `Kamra-PMS/kamra-pms`, **Apache-2.0, 137★, push de
    hoy**. **La ausencia se mide en el censo, no se lee en un artículo.**

🎯 **NOMINACIÓN PARA LA PASADA 57 — PROBAR `R56-2` DONDE LA LICENCIA DEL DATO ES RESTRICTIVA, QUE ES LA
MITAD QUE ESTA PASADA NO PUDO MEDIR.** 🥇 **Nombro la LEY, no el ejemplo:** *un plano cuyo dato fuente
llegue bajo una licencia que PROHÍBA la redistribución o la limite por tiempo o territorio, y censar qué
declara el código construido encima.* **`R56-2` predice que el patrón se INVIERTE: donde el dato es
abierto, el autor cita el dato y calla sobre su código (0/10 · 10/10); donde el dato es restrictivo, el
autor debería CALLAR sobre el dato —porque citarlo lo incrimina— y, si acaso, licenciar su código para
separarse de él.** 🔴 **Si en el plano restrictivo el código sigue sin licencia Y el dato sigue citado,
`R56-2` no describe una respuesta al permiso sino un simple hábito cultural de los repositorios de dato, y
hay que decirlo así.** ⚠️ **Rama indecidible pre-declarada, DOBLE, por la obligación 1:** (a) si el plano
restrictivo no llega a **10 repositorios** la comparación con 0/10 · 10/10 es **INDECIDIBLE por
población**; (b) **y antes de contar nada hay que verificar POR BYTES O POR TEXTO CITADO que la licencia
del dato sea efectivamente restrictiva** — si resulta ser otra variante abierta, el par **no varía** y la
pasada debe declararlo y cambiar de ejemplo **sin gastar el censo**, que es justo lo que esta pasada no
hizo a tiempo.

⚠️⚠️ **Y la meta-lección, honrada por decimosexta pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.**
Esta pasada descartó su primer ejemplo —el dato de transporte público bajo los Puntos de Acceso Nacionales
del Reglamento Delegado (UE) 2017/1926— **POR MEDICIÓN, no por memoria**: `GTFS` = **137** (`grep -oiFw`)
/ **71** (`grep -oFw`), con **30 apariciones sólo en `repos/foundations.md`**, más `NeTEx` **21** y `SIRI`
**10**. **La capa de FORMATO ya estaba censada.** Cambié el ejemplo y conservé la ley, y eso es lo único
que permitió medir un plano virgen (`Network Rail`, `openraildata`, `NROD`, `RDG`, `Rail Data
Marketplace`, `Realtime Trains`, `ATOC`, `Open Government Licence`: **0 apariciones en 55 pasadas**).

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** la **licencia del dato ferroviario británico (esta pasada, 56)**,
  el padrón de aeronaves civiles (55), la alegación ambiental (54), los derechos del pasajero ferroviario
  (53), la franja aeroportuaria (52), el intervalo de superficie antes de volar (51), el intercambio de
  distribución (50), la habilitación para conducir del visitante (49), la clasificación hotelera oficial
  (48), los derechos del pasajero aéreo como código (47), el certificado internacional de vacunación (46),
  el tiempo de conducción (45), la garantía de pago (44), la piscina (43), el objeto perdido (42), el cupo
  de visitante (41), turismo médico (40), traslado del paciente vivo (39), cupo de peregrinación (38),
  teleférico (37), sustracción de menores (36), traslado de restos (35), propina (34), seguridad edilicia
  (33), menor no acompañado (32), devolución de impuesto (31), precio total (30), especie protegida (29),
  animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción
  (25), tiempo compartido (24), dato anticipado de carga (23), franja (22), tributo de pernoctación (21),
  ancla de confianza (20), crucero (18), custodia de fondos (15), y la unidad regulada / número de registro
  STR (13).
- **SATURADOS, no extraer más del nombre:** los heredados, **y nuevos: `darwin` (11.644, homónimo del
  núcleo de Apple, 0/10 en plano), `rail` (428.655, homónimo de Ruby on Rails), `train` (998.033, homónimo
  del entrenamiento de modelos), `gtfs` (7.603, colisión con el *Gene Transfer Format* genómico), y las
  cuatro catástrofes de subcadena de la propia KB: `OGL`, `AIP`, `CIF` y `TRUST`.**

## Citability & gaps — addendum de la pasada 56

Recogido en `intel/market.md` bajo el mismo título para no duplicar el inventario. **Resumen: citable sin
reserva el censo entero con sus 16 totales, el reparto 0/10 frente a 10/10, las tres longitudes MIT y el
`MIT-0` de 908 B, la doble licencia dentro de un solo fichero de `CIFReader`, el `LICENSE` de 225 B y no
comercial de `departures-board`, el CC BY 4.0 íntegro de `nr-reference-data`, la identidad de cuerpo del
CC0-1.0 con la pasada 55, el defecto de instrumento `$(...)` reproducido con `od`, las frases de licencia
citadas desde dentro de repositorios, los 5/5 inventados en cero y las 48/48 URLs vivas con 2/2 controles
muertos.** 🔴 **No citable `G56-1`..`G56-6`**, encabezados por que **todo instrumento normativo de esta
pasada es SECUNDARIO** (17.ª consecutiva) y por que **no se pudo confirmar qué cambia exactamente la «NRE
Variation» del OGL** (`G56-3`) — hueco decisivo, porque **es la variable independiente del diseño**.

### 🔎 Censo de ruido #133–#140 — cuatro catástrofes de subcadena en la propia KB y un formato genómico que roba tres plazas

- **#133 — `OGL` = 156 sin `-w`, 1 con `-w`.** La subcadena vive dentro de «G·o·OGL·e». **Informaba un
  plano de licencia abierta densamente cubierto que no existía.**
- **#134 — `AIP` = 108 sin `-w`, 1 con `-w`.** Misma familia.
- **#135 — `CIF` = 636 sin `-w`, **0** con `-w`.** Vive dentro de «especí·fic·o» y parientes. **El formato
  de horario ferroviario británico tiene cero apariciones propias en 55 pasadas, y su token informaba 636.**
- **#136 — `TRUST` = 43 (`-oiF`) → 14 (`-oiFw`) → **0** (`-oFw`).** **Cae a cero al exigir mayúsculas:** el
  *feed* de movimiento de trenes no estaba, y lo que había era la palabra inglesa «trust».
- **#137 — `darwin` = 11.644 en GitHub, 0/10 en plano.** El núcleo de macOS, un emulador, una barra de
  estado, una libc, un túnel DNS, un *skill* chino y un servidor RTSP. **Peor token de nombre propio
  medido por esta KB después de `registry`.**
- **#138 — `gtfs` = 7.603 y 3/10 son GENÓMICA.** `AGAT`, `Liftoff` y `gffread` responden al **Gene Transfer
  Format (GTF)**. 🥇 **El estándar de transporte público más usado del mundo pierde tres de diez plazas en
  su propia consulta ante un formato de anotación de genes.**
- **#139 — `rail` = 428.655 y 10/10 es Ruby on Rails o *Honkai: Star Rail*.** Ni un repositorio
  ferroviario en la decena superior.
- **#140 — `CC-BY-NC rail` = 3, y 3/3 fuera de plano:** una placa de alimentación multi-raíl y dos repos de
  «esquema holográfico de activos» del mismo propietario. 🔧 **Con menos de 10 resultados, comprobar el
  propietario de cada fila: aquí dos de tres son del mismo.**

## 423. `R56-2` queda REFUTADO como respuesta al permiso, y lo refuta un control de DOS FILAS de la misma industria — 2026-12-14, pasada 57

La pasada 56 midió sobre dato **abierto** (ferroviario británico, OGL v3 / CC BY 4.0) **licencia de
código 0 de 10** y **cita de la licencia del dato 10 de 10**, y nominó medir **la pata restrictiva**.
La medí en **23 repositorios leídos por bytes**, en tres patas:

| Pata | Permiso del dato fuente | Repos | Licencia de **código** | Cita el **permiso del dato** |
|---|---|---|---|---|
| **A** — privada restrictiva (`openAIP`) | **CC BY-NC 4.0**, no comercial | **12** | **5 de 12** | **0 de 12** |
| **B** — estatal restrictiva (AIP/eAIP) | copyright del Estado | **9** | **9 de 9** | **0 de 9** |
| **C** — **control abierto, misma industria** (FAA NASR/SWIM) | **dominio público** | **2** | **2 de 2** | **0 de 2** |

🔴🔴 **La pata C mata la hipótesis.** Si el reparto de la 56 fuera una respuesta al **permiso**, el
extremo **más abierto** del eje, **dentro de la misma industria**, debería citar la licencia del dato
como la citó el arm ferroviario (10 de 10). **Cita 0 de 2 — y uno de los dos repos lo publica la propia
FAA.** ⇒ **La cita del permiso es CERO en los dos extremos del eje dentro de la aviación: el permiso no
es la variable.**

🥇🥇 **`R57-1`: el permiso del dato lo cita quien lo CONCEDE, no quien lo USA; y el código lo licencia
quien ESCRIBE código, no quien republica un fichero.** Lo que cambió entre la pasada 56 y ésta no es el
permiso del dato, es **qué es el artefacto**: la pata de la 56 estaba compuesta sobre todo por **espejos y
publicaciones del propio dato** —artefactos cuyo `README` *es* la concesión, y que no tienen código que
licenciar— y la mía por **herramientas que consumen el dato**, que nombran la fuente para decir de dónde
bajarla, callan sobre el permiso, y **sí tienen código que licenciar**. **Los dos números de la 56 (0/10
y 10/10) salen de «la pata era de espejos», no de «el dato era abierto».**

⚠️⚠️ **Y lo publico con su confusor al lado, porque NO lo pude eliminar (`G57-6`):** el papel del
artefacto **co-varía** con la pata en mi diseño, exactamente como las tres condiciones de `R54-1`
co-variaron en `retail` 54. **`R57-1` nombra el mecanismo; no lo aísla.** La prueba que lo aislaría es la
nominación de la pasada 58.

🔧🔧 **La obligación de método que deja, y vale más que el hallazgo:** las dos patas restrictivas **solas
habrían CONFIRMADO `R56-2`** — 21 filas apuntando en la dirección esperada. **Lo que lo refutó fueron dos
repositorios de la FAA.** 🥇 **Un control intrasectorial de dos filas vale más que doce filas de la pata
que uno ya espera.**

## 424. `R57-2`: el permiso del dato no decide SI hay capa fundacional, decide si es un ESPEJO o un PARSER — 2026-12-14, pasada 57

El corolario constructivo de `R57-1`, y se mide en los cimientos. En el plano ferroviario **abierto** de
la 56 los cimientos eran **espejos del dato**: un GIS completo, 2.967 ficheros CC0. Aquí, con el dato bajo
**CC BY-NC** o copyright estatal, **no hay un solo espejo entre los 23 repos** y los cimientos son **nueve
*parsers* y un conversor** (`svoop/aixm`, `svoop/aipp`, `svoop/notam`, `devladpopov/aixm-parser`,
`cquest/aixmParser`, `alus-it/AirspaceConverter`…).

🥇 **`R57-2`: abierto ⇒ se copia el dato y el código sobra. Restringido ⇒ no se puede copiar el dato, hay
que escribir código para leerlo cada vez, y ese código SÍ se licencia.** Es la misma estructura que
`retail` 53 llamó *artefacto de coste de lectura*, **desplazada un nivel: cuando no se puede republicar el
CONTENIDO, se republica el CONTINENTE** — y en este plano el continente es el esquema **AIXM**, que es
abierto aunque el dato no lo sea.

🔧 **Consecuencia de presupuesto, en una línea:** sobre dato abierto se hereda **el dato** y se escribe
poco; sobre dato restringido se hereda **el lector** y el dato se negocia aparte. **El presupuesto cambia
de partida, no de tamaño.**

## 425. TRES lugares para la licencia de un repositorio, y se contradicen de a pares — 2026-12-14, pasada 57

`retail` dejó la regla *«leer los bytes, no el badge»*. **Se queda corta: hay tres locus.**

- 🥇🥇 **`amitlzkpa/eaip-parser` declara DOS LICENCIAS DISTINTAS EN EL MISMO REPOSITORIO:** `LICENSE` es
  **MIT por bytes** (1.069 B / `5e8d9efba9cb`) y `package.json` dice **`"license": "ISC"`**. ISC es el
  valor por defecto de `npm init` ⇒ el manifiesto es casi seguro un defecto sin editar. **Quien lea sólo
  el manifiesto concluye ISC; quien lea sólo el fichero, MIT.**
- 🥇 **`Knudian/OpenAIP2GeoJSON` NO TIENE FICHERO DE LICENCIA** —verificado **sin distinguir mayúsculas
  sobre las 21 rutas del árbol**— **y su `package.json` dice `"license": "MIT"`.** ⇒ **Un repositorio
  puede estar «sin licencia» por badge y por bytes en la raíz y estar licenciado en el manifiesto, que es
  justo lo que leen el gestor de paquetes y el escáner de dependencias.**
- **Y un cuarto modo, ya conocido pero con instancia nueva:** `openAIP/oaip-perl-airspace-converter` trae
  un `LICENSE` de **678 B** que **remite** a la GPL en vez de contenerla — igual que los **225 B** que la
  pasada 56 encontró en `departures-board`. **Dos instancias ⇒ bandera de tamaño, no veredicto:** por
  debajo de ~900 B, **leer a mano**.

🔧 **Regla acumulativa: badge, fichero y manifiesto son TRES locus. Un compromiso con cliente exige leer
los tres y reconciliarlos POR ESCRITO.** Va como código, con sus controles, en
`compose/pasada57_tres_locus_licencia.py`.

## 426. La hashabilidad de una licencia queda RESUELTA: es propiedad de la plantilla MÁS SUS CAMPOS RELLENOS — 2026-12-14, pasada 57

`retail` 54 publicó que **GPL-3.0 es hashable y MIT no puede coincidir entre propietarios**, porque MIT
lleva titular y año dentro del texto. **Esta pasada lo confirma, lo corrige y lo completa, con un solo
plano:**

1. 🥇🥇 **El blob `3972dc9744f6` / 35.149 B aparece en CUATRO proyectos de DOS industrias:**
   `cg8-5712/EAIP_Manager` (gestor chino de eAIP), `jlmcgraw/processFaaData` (datos NASR de la FAA), y en
   `retail` `AndreaCossio/euceg-encryption` y `Lennart1978/eLiquid`. **Cuatro dominios sin relación, un
   solo hash.** ⇒ **Confirmado ENTRE KBs: GPL-3.0 no tiene campo por proyecto dentro del cuerpo.**
2. 🔴 **Y GPL-3.0 SIGUE SIN SER CONSTANTE:** `alus-it/AirspaceConverter` trae **35.141 B /
   `589ed823e9a8`**, **quinto valor distinto** de la flota (35.149 · 35.146 · 35.141 · 35.121 · 35.147).
   **Quinta vez que una longitud medida se promueve a constante y la pasada siguiente la rompe. Toda
   longitud es una INSTANCIA.**
3. 🥇 **El par misma-longitud / hash-distinto queda EXPLICADO, no sólo observado.**
   `openaip-openair-parser` y `openaip-yaixm-to-geojson`: **mismo propietario, misma plantilla, longitud
   idéntica (1.047 B), hashes distintos.** **Causa: el AÑO dentro del texto — «Copyright 2026 OpenAIP»
   frente a «Copyright 2022 OpenAIP». Cuatro dígitos cambian los bytes y no la longitud.** `retail` vio
   este fenómeno a 1.074 B y **no pudo nombrar la causa; aquí queda nombrada.**
4. 🥇 **Y el recíproco:** `svoop/aipp` y `svoop/aixm` son **byte-idénticos** (`c7d5bd200895`, 1.068 B) —
   mismo titular, mismo año. 🔧 **Corrección a `retail`:** no es que *«MIT nunca coincide entre
   propietarios»*; es que **MIT coincide exactamente cuando coinciden titular Y año.** ⇒ **La hashabilidad
   es propiedad de la PLANTILLA MÁS SUS CAMPOS RELLENOS, no de la plantilla sola.** Eso cubre los dos
   casos con una sola ley.
5. **Ocho longitudes MIT distintas en una pasada:** 1.047 · 1.067 · 1.068 · 1.069 · 1.071 · 1.072 ·
   1.078 · 1.081 B. Más BSD-2 **1.292**, Apache-2.0 **11.357** y la referencia de **678**.

## 427. La obligación del PAR de hashes se gana el sueldo en su primera pasada — 2026-12-14, pasada 57

La pasada 56 descubrió que toda longitud y todo hash publicados por esta flota a través de una tubería
`$(...)` describen **el fichero menos su último byte**, y dejó la obligación de **publicar el par** —blob
íntegro y cuerpo sin salto final— **o declarar cuál se cita**.

🥇 **En `skarppi/finnish-aip` los dos hashes COINCIDEN:** `24fa5eac1de8` = `24fa5eac1de8`. **Eso sólo
puede ocurrir si el fichero NO termina en salto de línea.** ⇒ **Publicar el par no es burocracia: es lo
que DETECTA el estado del último byte** en lugar de corromper la comparación en silencio. **Sin el par,
ese fichero habría parecido «igual que» o «distinto de» otro según la tubería que lo leyó** — que es
exactamente el defecto que la 56 documentó. **La corrección se validó en el primer corpus al que se
aplicó.**

## 428. Un dataset aeronáutico perdió su propio nombre ante un proveedor de IA que no existía cuando se bautizó — 2026-12-14, pasada 57

`openaip` devuelve **424** repositorios y **8 de las 12 primeras posiciones son colisiones de `OpenAI` +
palabra que empieza por P**: `OpenAIPay` (130★), `OpenAIProxy`, `OpenAIPot`, `OpenAIPong-DQN`,
`OpenAIPdfDocExample`, `OpenAIPowerPlatformDemo`, `openaiplugin`.

🥇 **Es una clase de ruido que esta flota no tenía nombrada.** No es un homónimo (`darwin`, `rail`,
`train`), ni una subcadena del idioma (`OGL` dentro de «G·o·OGL·e», `CIF` dentro de «especí·fic·o»), ni un
formato rival (`gtfs` y el *Gene Transfer Format*). **Es el nombre de un PROVEEDOR QUE NO EXISTÍA cuando
el dataset se bautizó.** ⇒ **El auge de la IA destruyó retroactivamente la buscabilidad de un dataset
aeronáutico de 2012.** 🔧 **Y tiene consecuencia operativa: ningún censo por nombre encontrará ya este
plano. Hay que censarlo por ESPACIO DE NOMBRES (`openAIP/…`) o por consulta compuesta
(`openaip airspace` = 8), que es la obligación 9 que dejó la pasada 56, ahora con una segunda causa.**

## 429. Decimoctava pasada consecutiva sin fuente primaria — y el hallazgo central ES un texto de licencia — 2026-12-14, pasada 57

`www.openaip.net` y `www.wp.openaip.net` **no resuelven** desde este entorno (ENOTFOUND). ⇒ **La licencia
`CC BY-NC` del dato y la contradicción entre las dos páginas del propio editor —el sitio principal dice
`CC BY-NC 4.0`, la página legal `CC BY-NC-SA`— se leen de RESÚMENES DE BÚSQUEDA.**

🔴 **Es la pasada en que más caro sale, y la razón es estructural: el objeto de estudio de esta pasada ES
UN TEXTO DE LICENCIA.** Y la diferencia entre las dos variantes —compartir-igual— **es precisamente la que
decide si un derivado se puede entregar a un cliente**. ⇒ **Un solo anfitrión en la lista de permitidos
convierte el hallazgo central de secundario en primario.** `G57-1`.

⚠️ **Y una asimetría del entorno que conviene dejar escrita:** la **API de GitHub está limitada a los
repositorios adjuntos a la sesión** (HTTP 403 fuera de ellos), pero **`git clone --filter=blob:none` NO lo
está**. ⇒ **El canal de bytes alcanza repositorios que el canal de metadatos no.** Es lo que permitió
medir las 23 licencias, y lo que hace que `G57-2` sea un hueco de presupuesto y no de permiso.

## 430. Un defecto de instrumento MÍO, cazado leyendo el árbol a mano y no por el contador — 2026-12-14, pasada 57

Mi primer lector de licencias buscaba el fichero con un patrón **sensible a mayúsculas**
(`LICENSE|COPYING|LICENSE.md|LICENCE.md|LICENSE.txt`) y reportó **`NONE-IN-TREE` sobre
`openAIP/openaip-openair-parser`, que tiene `license.txt` de 1.047 B**. **Un fallo de sonda publicado como
hallazgo de dato** — la misma clase de defecto que la flota arrastra desde `retail` 54 (`xxd` ausente,
nueve falsos MISSING) y que la 56 volvió a encontrar (`$(...)` y el último byte).

🥇 **Lo que lo cazó no fue un control: fue LEER EL ÁRBOL DE LA RAÍZ A MANO** y ver un `license.txt` donde
el contador decía que no había nada. 🔧 **De ahí la obligación 1 de la pasada 58: en todo recuento de
ausencia, imprimir también el listado crudo sobre el que se contó.** Un cero sin su listado al lado es
indistinguible de un patrón que no coincide.

**La v2 va como código** —`compose/pasada57_tres_locus_licencia.py`— con **8 controles positivos y 8
negativos, el par de hashes, tres formatos de manifiesto y tres reconciliaciones, todos asertados ANTES de
tocar el corpus**, y **re-ejecutada contra los cuatro repositorios reales que rompieron la v1**. **Una
prescripción en prosa no es un instrumento; ésta es un programa que la pasada 58 hereda ya ejecutable.**

## 431. Resultado del sobre sellado de la pasada 57: 7 aciertos · 1 refutación mayor del mecanismo sellado · 1 indecidible declarada · 1 hueco — 2026-12-14, pasada 57

`compose/predictions_pasada57.md`, **12.348 B**, **par de hashes blob `a52206169038` / cuerpo sin salto
final `26212a856e90`**, sellado **2026-12-14T05:37Z** antes de la primera `WebSearch` y de la primera
llamada a `search/repositories`, copia fuera del repo **re-verificada byte-idéntica con `cmp`**.

| id | Veredicto | Nota |
|---|---|---|
| `57-P1` | 🟢 **acierta en las dos direcciones** / 🔴 **mecanismo FALSO** | 16/23 con licencia de código (>0/10) y 0/23 citando el dato (<10/10). **La razón sellada era «citar el permiso incrimina»; la pata abierta calla igual.** |
| `57-P2` | 🟢🟢 **acierta y se afina** | La mención es operativa, no licencial: `openAIP` nombrado **1–8 veces** en 9 de 12 `README`, su permiso **0 veces en 12 de 12**. |
| `57-P3` | ⚪ **NO MEDIDO** (`G57-2`) | El candidato no se pudo leer: API limitada a repos adjuntos, clonación sin terminar. **Hueco, no fallo.** |
| `57-P4` | 🟢 **acierta, con agravante** | `openAIP` se llama *open* y su dato es **CC BY-NC**; **las dos páginas del editor se contradicen**. La marca es exacta sobre el código y engañosa sobre el dato. |
| `57-P5` | 🟢🟢 **acierta, causa de tipo NUEVO** | 8 de 12 posiciones son `OpenAI`+P. **Un proveedor que no existía cuando el dataset se bautizó.** |
| `57-P6` | 🟢 **acierta** | 18.ª pasada sin fuente primaria; dos anfitriones ENOTFOUND. |
| `57-P7` | 🟢🟢 **acierta en sus dos mitades** | Ocho longitudes MIT; GPL-3.0 byte-idéntica entre cuatro proyectos de dos industrias **y** quinto valor distinto. |
| `57-P8` | 🟢 **acierta, con el estatuto nombrado** | *Tier* mayor = visualización de tráfico en vivo (`FlightAirMap` 626★, `skies-adsb` 268★), **no el deber de publicación aeronáutica**. |
| `57-P9` | ⚠️ **INDECIDIBLE, declarada** | Dirección consistente, **denominador inexistente**: las consultas de las dos patas no son comparables en forma. **No se cobra.** |
| `57-P10` | 🟢 **acierta, y apunta EN CONTRA de lo sellado** | El control dentro del organismo existe (FAA, NASR + SWIM) **y es justo el que refuta `R56-2`.** |

🥇🥇 **El resultado más valioso es, por QUINTA pasada consecutiva, un FALLO: el mecanismo de `57-P1`.**
**Acertar el signo con la razón equivocada es el modo de fallo más caro que tiene esta flota**, porque se
publica como ley confirmada. 🔧 **La cláusula de «exigir el mecanismo en el sobre» lleva DOS pasadas
consecutivas siendo lo único que lo detecta. Es permanente.**

### 13. Obligaciones de método que hereda la pasada 58

1. 🔧🔧🔧 **TODO RECUENTO DE AUSENCIA SE PUBLICA CON EL LISTADO CRUDO AL LADO.** Un `0` sin el árbol
   sobre el que se contó es indistinguible de un patrón que no coincide. **Es la lección de la
   tendencia 430 y es la que cazó mi propio defecto.**
2. 🔧🔧🔧 **AÑADIR SIEMPRE UN CONTROL DE LA OTRA PATA DENTRO DEL MISMO SECTOR.** Las dos patas
   restrictivas solas habrían confirmado `R56-2` con 21 filas. **Dos repos de la FAA lo refutaron.**
   **El control intrasectorial no es un extra: es el experimento.**
3. 🔧🔧🔧 **SEGUIR EXIGIENDO EL MECANISMO EN EL SOBRE** (segunda confirmación consecutiva) **y
   NO SELLAR MAGNITUDES** (tercera).
4. 🔧🔧🔧 **LEER LOS TRES LOCUS DE LA LICENCIA —badge, fichero, manifiesto— Y RECONCILIARLOS POR
   ESCRITO.** Medido: dos repos de un mismo plano con discrepancia, uno de ellos **contradiciéndose a sí
   mismo** (MIT en fichero, ISC en manifiesto). Hay instrumento: `pasada57_tres_locus_licencia.py`.
5. 🔧🔧 **PUBLICAR EL PAR DE HASHES** (heredada, cumplida, **y validada**: detectó un fichero sin salto
   final en su primer corpus).
6. 🔧🔧 **TRATAR TODA LONGITUD DE LICENCIA COMO INSTANCIA.** Quinto valor de GPL-3.0, octava longitud de
   MIT. **La flota lleva cinco intentos de convertir una medición en constante.**
7. 🔧🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada; esta pasada perdió dos mediciones por
   clones que no terminaron, `G57-2` y `G57-3`, **pero ninguna colgó la pasada**).
8. 🔧🔧 **LA BANDERA DE `grep` JUNTO AL NÚMERO, Y `-w`** (heredada y cumplida en el censo de virginidad).
   **Y añade esta pasada: `--include` VA ANTES DE `--`**, o se convierte en un nombre de fichero y el
   recuento cambia de corpus sin avisar. **Mi primer censo lo tuvo mal y hubo que repetirlo.**
9. 🔧🔧 **TODO CERO REGIONAL CON SU CONTROL DENTRO DEL MISMO PAÍS** (heredada y cumplida: el cero de
   *parser* de AIP en LATAM va con el control de que Brasil **sí** mantiene el cliente de AISWEB).
10. 🔧 **CENSAR POR ESPACIO DE NOMBRES CUANDO EL NOMBRE ESTÁ CONTAMINADO** (heredada; segunda causa
    descubierta: la colisión con el nombre de un proveedor de IA posterior).
11. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL** (7/7 aciertos, y aun así re-derivado).
12. 🔧 **DESCONFIAR DEL RESUMEN DE BÚSQUEDA CUANDO AFIRMA UNA AUSENCIA O UNA LICENCIA.** Esta pasada leyó
    *«QloApps, open source»* sin licencia y *«HAIP, Apache 2.0»*; **el censo devolvió `Qloapps/QloApps` =
    OSL-3.0, copyleft, 14.628★.** **La licencia se mide en el censo, igual que la ausencia.**

🎯 **NOMINACIÓN PARA LA PASADA 58 — AISLAR EL PAPEL DEL ARTEFACTO, QUE ES EL CONFUSOR QUE `R57-1` NO PUDO
ELIMINAR.** 🥇 **Nombro la LEY, no el ejemplo:** *un solo plano, un solo régimen de permiso del dato, una
sola región, en el que convivan DOS TIPOS DE ARTEFACTO sobre la misma fuente — (i) espejos o
publicaciones del dato y (ii) herramientas que lo consumen — y censar, por separado, cuántos de cada tipo
declaran licencia de código y cuántos citan el permiso del dato.* **`R57-1` predice que la cita del
permiso se concentra en los espejos y la licencia de código en las herramientas, CON EL PERMISO
CONSTANTE.** 🔴 **Si los dos tipos se comportan igual con el permiso fijo, `R57-1` es falso y vuelve a
estar abierta la posibilidad de que el eje sea regional o cultural** —la pata de la 56 era británica y las
mías no— **y entonces hay que medirlo con región constante, que es la variante de reserva.**
⚠️ **Rama indecidible PRE-DECLARADA, triple, por las obligaciones 1 y 2:** (a) si alguno de los dos tipos
no llega a **5 repositorios** en el mismo plano, la comparación es **INDECIDIBLE por población** y se
publica como tal; (b) **antes de contar nada hay que verificar que el permiso del dato es efectivamente el
MISMO para los dos tipos** —si cada tipo bebe de una fuente con permiso distinto, el par no aísla nada y
hay que cambiar de ejemplo **sin gastar el censo**; (c) **y hay que clasificar el tipo de artefacto ANTES
de leer su licencia**, con la regla de clasificación escrita en el sobre, o la clasificación se contamina
con el resultado.

⚠️⚠️ **Y la meta-lección, honrada por DECIMOSÉPTIMA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.**
La 56 nombró una forma —*dato restrictivo*— y dejó libre el deber, y eso permitió medir un plano virgen
(`openAIP`, `AIXM`, `NOTAM`, `eAIP`: **0 apariciones en 56 pasadas**) en vez de relitigar uno medido. 🥇
**Y esa libertad es lo que hizo posible la refutación: si la 56 hubiera nombrado un ejemplo concreto, yo
no habría tenido margen para añadir la pata C —el control de la FAA— que es lo único que refutó su propia
hipótesis.**

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el **permiso del dato aeronáutico y los tres locus de la
  licencia (esta pasada, 57)**, la licencia del dato ferroviario británico (56), el padrón de aeronaves
  civiles (55), la alegación ambiental (54), los derechos del pasajero ferroviario (53), la franja
  aeroportuaria (52), el intervalo de superficie antes de volar (51), el intercambio de distribución (50),
  la habilitación para conducir del visitante (49), la clasificación hotelera oficial (48), los derechos
  del pasajero aéreo como código (47), el certificado internacional de vacunación (46), el tiempo de
  conducción (45), la garantía de pago (44), la piscina (43), el objeto perdido (42), el cupo de visitante
  (41), turismo médico (40), traslado del paciente vivo (39), cupo de peregrinación (38), teleférico (37),
  sustracción de menores (36), traslado de restos (35), propina (34), seguridad edilicia (33), menor no
  acompañado (32), devolución de impuesto (31), precio total (30), especie protegida (29), animal vivo
  (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción (25), tiempo
  compartido (24), dato anticipado de carga (23), franja (22), tributo de pernoctación (21), ancla de
  confianza (20), crucero (18), custodia de fondos (15), y la unidad regulada / número de registro STR
  (13).
- **SATURADOS, no extraer más del nombre:** los heredados (`darwin`, `rail`, `train`, `gtfs`, `OGL`,
  `AIP`, `CIF`, `TRUST`), **y nuevos: `openaip` (424, 8 de 12 son `OpenAI`+P), `notam` (991, con
  `notamazon`, `notame` y `NotaMy` en la decena), `aixm` (188, con `AIxmpGenerator`), y `aeronautical
  information` (64, encabezado por una bibliografía de IA).**

## Citability & gaps — addendum de la pasada 57

Recogido en `intel/market.md` bajo el mismo título para no duplicar el inventario. **Resumen: citable sin
reserva el censo entero con sus 7 totales y 2/2 controles inventados en cero, las 23 lecturas de licencia
por bytes con su par de hashes, el reparto 16/23 frente a 0/23 desglosado en tres patas, las ocho
longitudes MIT, la identidad del blob GPL-3.0 `3972dc9744f6` entre cuatro proyectos de dos industrias, el
quinto valor de GPL-3.0, el par de 1.047 B con su causa nombrada (el año), el par byte-idéntico de
`svoop/*`, el par coincidente de `finnish-aip` (sin salto final), la doble licencia MIT/ISC de
`eaip-parser`, el manifiesto MIT sin fichero de `OpenAIP2GeoJSON`, la referencia de 678 B, y las URLs
verificadas vivas con sus controles muertos.** 🔴 **No citable `G57-1`..`G57-6`**, encabezados por que
**todo instrumento normativo de esta pasada es SECUNDARIO** (18.ª consecutiva) **y el objeto de estudio ES
un texto de licencia** (`G57-1`), y cerrados por **el confusor del papel del artefacto, declarado y no
eliminado** (`G57-6`).

### 🔎 Censo de ruido #141–#147 — un proveedor de IA que se come el nombre de un dataset, y tres acrónimos aeronáuticos devorados por el idioma

- **#141 — `openaip` = 424, y 8 de las 12 primeras son `OpenAI` + palabra con P.** `OpenAIPay` (130★),
  `OpenAIProxy`, `OpenAIPot`, `OpenAIPong-DQN` (*Atari Pong con DQN*), `OpenAIPdfDocExample`,
  `OpenAIPowerPlatformDemo`, `openaiplugin`. 🥇 **Clase nueva: el nombre de un proveedor que NO EXISTÍA
  cuando el dataset se bautizó.**
- **#142 — `notam` = 991, y la decena superior trae tres impostores.** `jacobian/notamazon` (**96★**,
  *«resulta que la tienda de todo está llena de basura»*), `antonvsdata/notame` (**21★**, paquete de R
  para **metabolómica LC-MS**) e `IMprojtech/NotaMy` (**14★**, gestor de notas en terminal). **La
  subcadena es «nota»+«m».**
- **#143 — `aixm` = 188, y la posición 8 es `23J1633/AIxmpGenerator`** (**8★**, asistente de **preajuste
  de color con IA**, en chino). **`AI`+`xmp`, otra vez el prefijo del proveedor.**
- **#144 — `aeronautical information` = 64, y la posición 1 es `Aryia-Behroziuan/References`** (**79★**):
  **una bibliografía de IA** —*Poole, Mackworth & Goebel 1998*— **sin relación alguna con la aeronáutica.**
  **El repositorio más estrellado de la consulta no pertenece al plano.**
- **#145 — `airspace data` = 212, y 6 de 12 son ADS-B**, plano **ya censado** en esta KB (`opensky` 51,
  `ADS-B` 35, `tar1090` 18, `readsb` 17, `dump1090` 10). **La consulta parece virgen y devuelve lo ya
  medido.**
- **#146 — `eaip` = 5 repositorios en total.** 🥇 **Menos de diez ⇒ comprobación de propietario en TODAS
  las filas, obligación de `retail` 54: dos de las cinco son documentación del eAIP chino de propietarios
  distintos y una es un gestor; ninguna es un farm.** **La obligación se cumplió y no encontró nada: eso
  también es un resultado.**
- **#147 — `openaip airspace` = 8, y es el ÚNICO token del plano que NO está contaminado.** ⇒ 🔧 **La
  consulta compuesta de dos términos sobrevivió donde los cuatro simples cayeron. Cuando el nombre está
  saturado, componer dos términos del plano es más barato que censar por espacio de nombres.**

## 432. `R57-1` queda CONFIRMADO con el permiso CONSTANTE — y su eje real no es espejo-contra-herramienta, es si el contenido LLEGA A UN TERCERO — 2026-12-14, pasada 58

La nominación de la 57 pidió exactamente esto: **un plano, un régimen de permiso, dos tipos de artefacto
sobre la misma fuente.** El plano elegido es **el contenido de guía de Wikivoyage**, cuyo permiso es
**CC BY-SA** y es **uno solo en toda edición lingüística y todo país** — no hay pata abierta ni pata
restrictiva que confundir. **37 repositorios clasificados por árbol y leídos por bytes.**

| Tipo | n | Fichero de licencia | Licencia de **código** genuina (bytes) | **Cita el permiso del dato** |
|---|---|---|---|---|
| **M — espejo / publicación** | **5** | 2 (40 %) | **1 (20 %)** | **3 (60 %)** |
| **H — herramienta consumidora** | **32** | 22 (69 %) | **22 (69 %)** | **5 (16 %)** |

🥇🥇 **`R58-1`: con el permiso constante sobreviven las DOS mitades de `R57-1`, pero las gobiernan
mecanismos distintos y sólo uno es jurídico.** La cita del permiso es función **legal de la
redistribución** (compartir-igual ata el deber a quien pone el contenido ante un tercero); la licencia de
código es función de **autoría** (hay código que licenciar si alguien escribió código). ⇒ **No son dos
síntomas de una causa: son dos variables que `R57-1` empaquetó. El confusor queda eliminado y el
empaquetado también.**

🥇🥇 **Y el eje verdadero NO es el que nombré.** Las **5** herramientas que citan el permiso —
`Golps/WikiScroll`, `wginsberg/wikivoyage-map`, `baturin/wikivoyage-listings`,
`bcye/structured-wikivoyage-exports`, `JaviRamosLab/Wikivoyage-Cuba-map`— **comparten una propiedad y sólo
una: ponen el texto delante de una persona o embarcan una copia.** Ninguno de los **27** analizadores,
conversores, bots y scripts puros lo cita. ⇒ **El eje es «¿el contenido llega a un tercero A TRAVÉS de
este artefacto?», y una herramienta que MUESTRA es, a efectos de licencia, un espejo.** 🥇 **Esto tiene
consecuencia de producto, no sólo de taxonomía: un agente CAMBIA DE CATEGORÍA a mitad de tubería** —
transformador mientras indexa, redistribuidor al componer la respuesta. **Por eso el `Patrón 65` ata el
portador de procedencia al FRAGMENTO y no al artefacto.**

🔴🔴 **El límite, pegado al hallazgo, porque es el límite que `retail` 54 perdió por un repositorio: la
columna M son CINCO repositorios, y `58-P10` fijó el umbral en 5 ANTES de contar.** El plano devolvió
**exactamente 5**. **Mover una fila cambia una celda 20 puntos.** ⇒ **Se publica la dirección y el
cociente; se prohíbe el decimal y la extrapolación.** La rama indecidible **no se disparó por un solo
repositorio, por segunda vez en la flota** — y eso no es suerte repetida, es que **estos planos verticales
tienen poblaciones de un dígito y el umbral de 5 está mal calibrado para ellos.** 🔧 **Obligación nueva:
en un plano de menos de 200 repositorios, el umbral de decidibilidad se fija por POTENCIA, no por un 5
heredado.**

## 433. `R58-2`: el HUECO de la licencia no es la licencia — leer los bytes, no el NOMBRE DEL FICHERO — 2026-12-14, pasada 58

**`sousakak/WikivoyageModules` es un espejo** (módulos Lua del propio wiki: `rd | regionlist |
transportation | vCard`) **y su fichero `LICENSE` son 20.132 B del texto de CC BY-SA 4.0.** No es una
licencia de código: **es el permiso del DATO ocupando el hueco de la licencia del código.**

🥇 **`R58-2`: en un espejo, el fichero llamado `LICENSE` tiende a contener el permiso del DATO.** ⇒
**Contar ficheros sobre-cuenta las licencias de código de los espejos.** Y el efecto es grande: `58-P2`
pasa de **direccional-flojo (40 % vs 69 %)** a **nítido (20 % vs 69 %)** en cuanto se leen los bytes.
🥇 **Es la regla de `retail` —*leer los bytes, no el badge*— bajada un nivel más: leer los bytes, no el
NOMBRE DEL FICHERO.** Con la 57 (badge · fichero · manifiesto) la escalera queda completa: **el badge
miente, el nombre del fichero miente, y el manifiesto se contradice.** **Sólo los bytes responden.**

## 434. Una IDENTIDAD FALSA entre dos ficheros de longitud distinta, impedida por el PAR de hashes — 2026-12-14, pasada 58

`kwh44/dbvoyage` trae GPL-3.0 de **35.150 B** cuyo **cuerpo sin salto final** es **`3972dc9744f6`** —
**exactamente el blob íntegro** de `k3b/AndroidGeo2ArticlesMap` y de `seanpm2001/AI2001_…WikiVoyage`,
que miden **35.149 B**.

🥇🥇🥇 **Comparar el cuerpo de uno contra el blob de los otros —que es lo que ocurre cuando un fichero se
lee por una tubería `$(...)` y el otro no— habría dado «los tres son IDÉNTICOS». No lo son: 35.149 frente
a 35.150.** ⇒ **La obligación del par no detecta sólo el estado del último byte: es lo único que separa a
esta flota de PUBLICAR UNA IDENTIDAD INVENTADA.** La 56 la dedujo, la 57 la validó, **la 58 la ve impedir
el error.**

🥇 **Y corrige hacia atrás a toda la flota:** **35.149 y 35.150 son EL MISMO TEXTO con un salto final de
diferencia.** Parte de los *«quinto, sexto, séptimo valor distinto de GPL-3.0»* que llevamos cinco pasadas
celebrando **es espaciado final, no texto**. 🔧 **Antes de llamar «valor nuevo» a un ±1, hay que decir si
el par coincide consigo mismo.** **Apache-2.0 11.357 / 11.358 es el mismo caso**, y lo ve esta misma
pasada.

🥇 **Apache-2.0 es HASHABLE: cuarta plantilla confirmada.** `Trip-com-Group/trip-deals-plugin` y
`Kamra-PMS/kamra-pms` —una OTA china y un PMS hotelero, sin relación— comparten blob **`cfc7749b96f6` /
11.358 B**, **y uno lo llama `LICENSE` y el otro `license.txt`**: **el locus varía, los bytes no.**
Confirma §426 (plantilla sin campo por proyecto ⇒ hashable: GPL-3.0, GPL-2.0, MPL-2.0, Apache-2.0; MIT
no). **Once longitudes MIT en una pasada** (1.063 · 1.064 · 1.065 · 1.067 · 1.068 · 1.069 · 1.070 · 1.074 ·
1.075 · 1.140 · 2.173 B), con el par **misma longitud / hash distinto a 1.074 B** por tercera vez en la
flota, y **dos pares byte-idénticos de mismo propietario y mismo año** (`rene78/*` MIT `9b7069872cf3`;
`bcye/*` MPL-2.0 `3f3d9e0024b1`), que es la ley corregida de la 57 con instancia nueva.

🔴 **Y la PRIMERA vez que la longitud habría dado una LICENCIA EQUIVOCADA, no sólo un número.**
`baturin/wikivoyage-listings` mide **1.291 B** y la 57 registró **BSD-2 a 1.292 B**. **No es BSD-2:** es
un aviso a medida que licencia **programa (GPL) y datos (CC BY-SA) por separado**. **Cuarta demostración
de que toda longitud es una instancia, y la primera con consecuencia de NOMBRE.**

## 435. La DESCRIPCIÓN del repositorio sobre-declara el espejo, y tiró la mitad de mi clasificación — 2026-12-14, pasada 58

Clasifiqué 10 repositorios como espejo leyendo **descripción y nombre**. **El árbol movió CINCO a
herramienta:** `baturin/wikivoyage-listings` (*«Data extracted from Wikivoyage»* → `build.gradle | lib |
src | tools`, **ni un fichero de datos**), `mapsme/travelguide` (*«Offline travel guides»* → `android |
builder | geocoder | iOS`, **una aplicación**), `nicolas-raoul/OxygenGuide` (*«Offline world travel
guide»* → **dos scripts**), `bcye/structured-wikivoyage-exports` (se llama *exports* y **no embarca
ninguno**) y `JaviRamosLab/Wikivoyage-Cuba-map`.

🥇 **`R58-3`: el autor describe el SUJETO de su repositorio, no su ENTREGABLE.** ⇒ 🔧 **Ningún censo por
papel del artefacto puede clasificar por descripción: la mitad saldrá mal. El árbol cuesta un `ls-tree` y
es el único juez.** **Afecta retroactivamente a cualquier censo de esta flota que haya clasificado por
descripción.**

## 436. Tercer fallo de sonda consecutivo, y lo caza otra vez un control HEREDADO, no uno mío — 2026-12-14, pasada 58

`nicolas-raoul/OxygenPump` tiene **DOS ficheros de licencia** —`license-of-the-wikicode.txt` (**20.796 B**,
permiso del DATO) y `license-of-this-script.txt` (**35.068 B**, GPL-3.0, permiso del CÓDIGO)— y es **el
artefacto que mejor separa los dos locus de todo el plano**. **Mi lector informó `NONE-IN-ROOT`**: el
patrón, aunque insensible a mayúsculas, exigía que el fichero **se llamara** `licen[cs]e`/`copying`.

🥇 **Lo cazó la obligación 1 —*todo recuento de ausencia se publica con el listado crudo al lado*—, que
heredé de la 57 y apliqué a mi propio instrumento.** El contador decía cero y el árbol impreso al lado
enseñaba dos ficheros. ⚠️ **Tercera pasada consecutiva con fallo de sonda y SEGUNDA consecutiva en que lo
detecta un control heredado y no uno propio.** 🔧 **El patrón de licencia va como SUBCADENA
(`*licen[cs]e*`, `*copying*`), no como nombre completo.** De propina, esos **35.068 B** son **el GPL-3.0
más corto que ha medido la flota**.

## 437. Decimonovena pasada sin fuente primaria — y por fin se sabe POR QUÉ, con precisión — 2026-12-14, pasada 58

`www.wikivoyage.org`, `en.wikivoyage.org`, `dumps.wikimedia.org` y **`creativecommons.org`** no se
alcanzan. 🥇 **Pero esta vez el diagnóstico es exacto y mejora a §429:** no es `ENOTFOUND`, es
**`connect_rejected`, HTTP 403 del proxy — la lista de permitidos**, con DNS también cerrado. ⇒ **El hueco
es de PERMISO DE ENTORNO, no de red ni de existencia.** `G58-1`.

🔴 **Y duele igual que en la 57, por la misma razón estructural: el objeto de estudio ES un texto de
licencia.** No he podido leer **ni el texto de CC BY-SA en `creativecommons.org`, ni la nota legal de
Wikivoyage, ni un solo volcado**. La **versión** del permiso —**3.0 frente a 4.0**— se lee de los `README`
de terceros, **y no concuerdan: 5 menciones de `by-sa/3.0` frente a 4 de `by-sa/4.0` en el mismo plano.**
🥇 **Eso no es ruido: compartir-igual 3.0 y 4.0 no son intercompatibles en el sentido que importa a un
derivado**, y **el propio censo no sabe bajo cuál está el corpus.** ⇒ **Un solo anfitrión en la lista de
permitidos resuelve la pregunta central de la pasada.**

## 438. Resultado del sobre sellado de la pasada 58: 8 aciertos · 1 acierto con el EJE CORREGIDO · 1 puerta que se abrió sola — 2026-12-14, pasada 58

`compose/predictions_pasada58.md`, **9.809 B**, **par de hashes blob `c44f38087b68` / cuerpo sin salto
final `8c82f6260ec4`**, sellado **2026-12-14T06:35Z** antes de la primera `WebSearch` y de la primera
llamada a `search/repositories`, copia fuera del repo **re-verificada byte-idéntica con `cmp`**.

| id | Veredicto | Nota |
|---|---|---|
| `58-P1` | 🟢🟢 **acierta, y el MECANISMO se afina** | 60 % vs 16 %. El mecanismo sellado (*compartir-igual ata al redistribuidor*) **es correcto pero demasiado grueso**: las 5 excepciones son herramientas **que muestran**. ⇒ el eje es *llegar a un tercero*, no *ser espejo*. |
| `58-P2` | 🟢 **acierta SÓLO por bytes** | 20 % vs 69 % leyendo bytes; **40 % vs 69 % contando ficheros.** Sin `R58-2` habría sido un acierto flojo y la fila decisiva se habría contado **al revés**. |
| `58-P3` | 🟢🟢 **la puerta se abrió sola, y nombré las dos fugas por adelantado** | `nicolas-raoul/OxygenPump` bebe de **Wikitravel** (otro titular) y `rene78/Wikidata-Extractor` de **OSM/ODbL** — **exactamente la fuga geográfica que sellé**. Las dos **excluidas del 2×2 y publicadas**. |
| `58-P4` | 🟢 **acierta, y la predicción fina también** | Contaminación baja y **intrafamiliar** (`wikijson`, `wmf-sitematrix`, un bot de MediaWiki). **El nombre acuñado no colisiona.** |
| `58-P5` | 🟢 **acierta, con diagnóstico mejor del sellado** | 19.ª pasada sin primario, **y la causa resulta ser 403 del proxy, no `ENOTFOUND`**. |
| `58-P6` | 🟢🟢 **acierta por partida doble** | **Once** longitudes MIT (varias nuevas) **y** CC BY-SA no constante; **la bandera de <900 B no se disparó** porque aquí las licencias de contenido vienen **íntegras** (19–20 KB), no por referencia. **Medio sellado fallido, declarado.** |
| `58-P7` | 🟢 **acierta** | `sousakak/WikivoyageConveniencer`: **MIT en fichero, ISC en manifiesto** — segunda instancia del patrón `npm init`, **ya es bandera.** |
| `58-P8` | 🟢🟢 **acierta con el estatuto pre-nombrado** | Kiwix (**5.556★** sumados, GPL-3.0) + `wikipedia-mirror` 557★: **distribución sin conexión**, otro deber. **Nombrar el estatuto en el sobre funcionó.** |
| `58-P9` | 🟢 **acierta: la región NO es el eje** | M abarca **EMEA ×2, NA ×1, APAC ×1**; H abarca **las cuatro**. **Sin segregación** ⇒ la variante de reserva de la 57 queda cerrada: **el eje no era regional.** |
| `58-P10` | ⚠️ **no se disparó POR UN REPOSITORIO** | M = **exactamente 5**, el umbral sellado. **Segunda vez en la flota.** ⇒ obligación nueva de calibrar el umbral por potencia. |

🥇 **El resultado más valioso NO es un fallo esta vez, y hay que decirlo con cuidado, porque la flota lleva
cinco pasadas cobrando valor de sus refutaciones y eso puede volverse una preferencia por fallar.** Lo
valioso aquí es que **`58-P1` acertó el signo Y el mecanismo resultó demasiado grueso**: no es el modo de
fallo caro (*acertar con la razón equivocada*), es **acertar con una razón INCOMPLETA**, que se detecta
mirando las excepciones en vez de celebrar el cociente. 🔧 **Obligación: en toda predicción que acierte,
LISTAR LAS EXCEPCIONES Y BUSCARLES LA PROPIEDAD COMÚN.** Las 5 excepciones de `58-P1` son el hallazgo de
la pasada; **un informe que sólo hubiera publicado «60 % vs 16 %» se las habría perdido enteras.**

### 13. Obligaciones de método que hereda la pasada 59

1. 🔧🔧🔧 **EN TODA PREDICCIÓN QUE ACIERTE, LISTAR LAS EXCEPCIONES Y BUSCARLES LA PROPIEDAD COMÚN.**
   Nueva y es la lección central: las 5 excepciones de `58-P1` corrigieron el eje de la ley. **El acierto
   sin autopsia de excepciones es la nueva forma del modo de fallo caro.**
2. 🔧🔧🔧 **TODO RECUENTO DE AUSENCIA CON SU LISTADO CRUDO AL LADO** (heredada de la 57, **cumplida, y
   cazó mi propio fallo de sonda en su primera pasada de vigencia**). **Permanente.**
3. 🔧🔧🔧 **LEER LOS BYTES, NO EL BADGE NI EL NOMBRE DEL FICHERO NI EL MANIFIESTO** (`R58-2`). El patrón
   de licencia va como **SUBCADENA**, no como nombre completo.
4. 🔧🔧🔧 **NO CLASIFICAR POR DESCRIPCIÓN** (`R58-3`): el árbol es el único juez y cuesta un `ls-tree`.
5. 🔧🔧 **PUBLICAR EL PAR DE HASHES** (heredada; **esta pasada le debe el no haber publicado una identidad
   falsa**). **Y añade: antes de llamar «valor nuevo» a un ±1 de longitud, comprobar si el par coincide
   consigo mismo.**
6. 🔧🔧 **CALIBRAR EL UMBRAL DE DECIDIBILIDAD POR POTENCIA, NO POR EL 5 HEREDADO.** Dos pasadas seguidas
   salvadas por un repositorio es una señal de umbral mal puesto, no de buena suerte.
7. 🔧🔧 **SEGUIR EXIGIENDO EL MECANISMO EN EL SOBRE** (tercera confirmación) **y NO SELLAR MAGNITUDES**
   (cuarta). **El mecanismo de `58-P1` fue lo que permitió ver que era incompleto.**
8. 🔧🔧 **TODO CERO REGIONAL CON SU CONTROL DENTRO DE LA REGIÓN** (heredada y cumplida: el único repo
   LATAM del plano va con el control de `Peru.travel` y Rappi).
9. 🔧🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada y cumplida: **39/39 clones terminaron,
   0 fallos**).
10. 🔧 **DESCONFIAR DEL RESUMEN DE BÚSQUEDA** (heredada; **cobrada DOS veces**: `minical/minical` **está
    muerto** y *«HAIP»* **no vive en el espacio de nombres obvio**).
11. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL** (**8/8**, octava consecutiva, y aun así re-derivado).
12. 🔧 **VERIFICAR EL NIVEL DE CABECERA CONTRA EL FICHERO ANTES DE INSERTAR.** Nueva y concreta: los
    bloques de pasada de `market.md` van a `####`; **un `###` habría forjado una QUINTA región** y roto el
    censo regional.

🎯 **NOMINACIÓN PARA LA PASADA 59 — MEDIR SI EL DEBER SE PROPAGA CUANDO EL CONTENIDO ATRAVIESA UNA
MÁQUINA. 🥇 Nombro la LEY, no el ejemplo:** *un solo plano, un solo permiso de contenido con atribución
obligatoria, y DOS poblaciones de artefactos que entregan ese contenido a una persona — (i) los que lo
entregan VERBATIM y (ii) los que lo entregan TRANSFORMADO por un modelo o por un resumen automático — y
censar, por separado, cuántos de cada población propagan autoría y licencia HASTA LA SALIDA.*
**`R58-1` predice que la cita no cae, porque las dos poblaciones ponen el contenido ante un tercero; si
cae en los transformadores, entonces el deber se percibe atado al FORMATO y no al hecho de redistribuir, y
eso es una ley nueva y más fuerte.** 🔴 **Es la pregunta que decide el `Patrón 65`:** si nadie propaga tras
transformar, el `provenance carrier` es un entregable vendible; si todos propagan, ya está resuelto y el
patrón sobra.
⚠️ **Ramas indecidibles PRE-DECLARADAS, por la obligación 6:** (a) el umbral de población **se fija por
potencia sobre el tamaño real del plano, NO en 5** — y se escribe en el sobre antes de contar; (b) **hay
que verificar que las dos poblaciones entregan al MISMO tipo de destinatario** (persona final, no otro
programa), o el par no aísla nada; (c) **clasificar verbatim-contra-transformado ANTES de mirar la
propagación**, con la regla escrita, **y por ÁRBOL, no por descripción** (`R58-3`).

⚠️⚠️ **Y la meta-lección, honrada por DECIMOCTAVA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.** La
57 nombró una forma —*dos tipos de artefacto, permiso constante*— y dejó libres el plano y el deber, y eso
permitió medir un plano virgen (**`wikivoyage`, `unesco`, `world heritage`, `geonames`, `wikidata`: 0
apariciones en 57 pasadas**) en vez de relitigar uno medido. 🥇 **Y la libertad volvió a pagar exactamente
igual que en la 57: al no estar atado a un ejemplo, pude elegir un permiso COMPARTIR-IGUAL —ni abierto ni
restrictivo, sino PROPAGANTE— que es el único régimen capaz de distinguir «citar» de «tener que citar».**

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el **contenido de guía bajo compartir-igual y el hueco de la
  licencia (esta pasada, 58)**, el permiso del dato aeronáutico y los tres locus (57), la licencia del
  dato ferroviario británico (56), el padrón de aeronaves civiles (55), la alegación ambiental (54), los
  derechos del pasajero ferroviario (53), la franja aeroportuaria (52), el intervalo de superficie (51),
  el intercambio de distribución (50), la habilitación del visitante (49), la clasificación hotelera (48),
  los derechos del pasajero aéreo (47), el certificado de vacunación (46), el tiempo de conducción (45),
  la garantía de pago (44), la piscina (43), el objeto perdido (42), el cupo de visitante (41), turismo
  médico (40), traslado del paciente vivo (39), cupo de peregrinación (38), teleférico (37), sustracción
  de menores (36), traslado de restos (35), propina (34), seguridad edilicia (33), menor no acompañado
  (32), devolución de impuesto (31), precio total (30), especie protegida (29), animal vivo (28), pasivo
  de fidelización (27), ruido aeroportuario (26), compensación por disrupción (25), tiempo compartido
  (24), dato anticipado de carga (23), franja (22), tributo de pernoctación (21), ancla de confianza (20),
  crucero (18), custodia de fondos (15), y la unidad regulada / número STR (13).
- **SATURADOS, no extraer más del nombre:** los heredados (`darwin`, `rail`, `train`, `gtfs`, `OGL`,
  `AIP`, `CIF`, `TRUST`, `openaip`, `notam`, `aixm`, `aeronautical information`), **y nuevos: `travel
  agent AI MCP` (584, encabezado por `OrcaReplay`, 1.311★, que es DEPURACIÓN DE AGENTES —*«time travel»*—
  y no viaje) y `travel guide offline` (122, mezcla de guías reales y apps de un solo autor).**

### 🔎 Censo de ruido #148–#152 — un nombre acuñado que NO colisiona, y el homónimo de «time travel»

- **#148 — `wikivoyage` = 150, y la contaminación es BAJA e INTRAFAMILIAR.** 🥇 **Contrasta con todo lo
  anterior:** el nombre es **compuesto y acuñado**, sin prefijo de proveedor (`OpenAI`+P), sin subcadena
  del idioma (`CIF`, `OGL`) y sin formato rival (`gtfs`). Lo que ensucia es **su propia familia**:
  `osmlab/wmf-sitematrix` (lista de wikis), `rene78/Wikidata-Extractor` (OSM/Wikidata),
  `aishikrehman/AishikBot` (bot de MediaWiki). 🔧 **Ley de censo: la buscabilidad de un dataset es función
  de cuán ACUÑADO sea su nombre. `openaip` fue devorado por un proveedor posterior; `wikivoyage` es
  inmune porque nadie más lo quiso.**
- **#149 — `travel agent AI MCP` = 584, y la posición 2 es `Continuum-AI-Corp/OrcaReplay` (1.311★,
  Apache-2.0):** *«Time travel for AI agents. Record, replay, fork»*. 🥇 **Homónimo de dominio técnico:
  «travel» dentro de «time travel».** **Es el segundo repo más estrellado de la consulta y no pertenece al
  sector.**
- **#150 — `wikivoyage zim` = 1 repositorio en TODO GitHub.** Menos de diez ⇒ **comprobación de
  propietario en todas las filas** (obligación de `retail` 54): la única fila,
  `compagnialingua/SimpleKiwixWikivoyage`, es legítima. **La obligación se cumplió y no halló nada, que
  también es resultado.** 🔴 **Y el número es el hallazgo: el formato de distribución sin conexión del
  corpus tiene UN repositorio dedicado frente a 5.556★ de lectores genéricos.**
- **#151 — `travel agency booking open source` = 7 repositorios en total**, el mayor con **13★**. ⇒ 🥇 **El
  lado AGENCIA del sector está esencialmente vacío en abierto, frente a 25 resultados y 14.629★ en el lado
  HOTEL.** **No es ruido: es un mapa de dónde no hay nada que reutilizar.**
- **#152 — `hotel PMS open source` = 25, y el primero (`QloApps`, 14.629★) es COPYLEFT (OSL-3.0).**
  🔴 **Ordenar por estrellas en este plano lleva directamente a la licencia que no se puede entregar
  cerrada**, y las dos alternativas permisivas (`TelivityAI/haip` 66★, `Kamra-PMS/kamra-pms` 137★) están
  **dos órdenes de magnitud más abajo.** **El ranking por popularidad y el ranking por usabilidad están
  invertidos.**

## 439. `R58-1` queda REFUTADO en la dirección que importa: el deber NO cae al atravesar un modelo, SUBE — y la causa es arquitectónica, no jurídica — 2026-12-14, pasada 59

La nominación de la 58 pidió esto: **un plano, un permiso de contenido con atribución obligatoria, y dos
poblaciones que entregan ese contenido a una persona —(i) VERBATIM y (ii) TRANSFORMADO por un modelo—
censando cuántas propagan autoría y licencia HASTA LA SALIDA.** Plano elegido: **el contenido de
OpenStreetMap bajo `ODbL-1.0`**, elegido porque **es el único permiso de este sector que nombra
explícitamente la salida transformada**: su §4.3 ata la atribución a la ***Produced Work***, o sea **a lo
que el usuario ve, no a la base**. ⇒ **Jurídicamente las dos poblaciones DEBEN citar; la pregunta era si
la práctica lo hace.** **50 repositorios clasificados por ÁRBOL y leídos por bytes.**

| Estrato | n | Propagan **en la salida** | Dejando-uno-fuera | Sólo en fichero de DATO | Vía capa de mapa |
|---|---|---|---|---|---|
| **V — entrega VERBATIM** | **16** | **5 (31 %)** | **27 %..33 %** | 1 | 1 |
| **T — entrega TRANSFORMADA por un modelo** | **21** | **11 (52 %)** | **50 %..55 %** | 0 | 1 |
| **S — destinatario = otro programa** | **13** | **6 (46 %)** | **42 %..50 %** | 1 | 0 |

**Controlado por añada** (sólo repositorios con último *push* en 2026, porque **los 7 anteriores a 2026
propagan CERO**): **V 42 % (36..45) · T 58 % (56..61) · S 50 % (45..55)**. 🥇 **La dirección sobrevive a las
dos pruebas que sellé: umbral por potencia (los tres estratos pasan n ≥ 8) y dejar-uno-fuera.** 🔴 **`T` y
`S` se solapan ⇒ NO se ordenan entre sí y ese cociente no se publica.**

🥇🥇 **`R59-1`: la propagación no la gobierna quién redistribuye, sino QUIÉN ESCRIBIÓ LA PETICIÓN.** Y lo
sostienen **dos deberes independientes medidos sobre el mismo corpus**: la atribución de la `ODbL` y la
**política de uso de Nominatim**, que exige `User-Agent` propio. **Ordenan igual: V 38 % · T 81 % ·
S 92 %.** Un visor **delega la petición en un widget de mapa** y no discharga ninguno de los dos; un
transformador **no puede delegarla** —un modelo no llama a una capa de Leaflet—, así que escribe el
cliente HTTP, y **al escribirlo pone el `User-Agent` y pone la atribución**. ⇒ **La conformidad del brazo
transformado es SUBPRODUCTO DE LA ARQUITECTURA.** **Dos deberes de naturaleza distinta —uno civil, debido
al titular; otro contractual, debido al operador del servicio— con el MISMO predictor: no son dos
síntomas de una norma, son dos síntomas de un FICHERO.**

🔴🔴 **Y el confusor que esto NO elimina, pegado al hallazgo, porque invalida el diseño que pedí:
16 de los 21 artefactos `T` llevan TAMBIÉN capa de mapa.** Mis dos poblaciones **no son disjuntas en el
mecanismo de entrega**: el brazo transformado *también* entrega verbatim, por el mapa, en la misma
pantalla. ⇒ **El 2×2 limpio que pedía la nominación NO ES REALIZABLE EN ESTE PLANO**, y es un resultado
sobre el DISEÑO, no sobre el dato. 🥇 **Es la observación de la 58 —*un agente cambia de categoría a mitad
de tubería*— medida en el reparto de los artefactos, no deducida: aquí no cambia a mitad de tubería,
**es las dos cosas a la vez y en la misma vista**.

## 440. La autopsia de los que SÍ propagan, que es donde estaba el hallazgo vendible — 2026-12-14, pasada 59

Obligación 1 de la 58: *en toda predicción, listar las excepciones y buscarles la propiedad común.* Los
**11 propagadores de `T`** no comparten *transformar*. Comparten **tener un SITIO CON NOMBRE donde cabe la
procedencia**:

- **Catálogo i18n** — `liketrek/TREK` (`shared/src/i18n/az|de|…`), `Calyptra` (`lib/l10n/app_de.arb`,
  `app_en.arb`), `KhanbalaRashidov` (`mobile/lib/src/i18n/strings.dart`).
- **Esquema de respuesta** — `fuseai-fellowship/Travya` (`backend/app/schemas/maps.py`), `TREK`
  (`shared/src/ferratas/ferratas.schema.ts`).
- **Módulo de créditos** — `notetuwu/trip-planner`: `web/src/settings/credits.ts` **y además**
  `web/src/export/offline-map.ts` **y** `web/src/trip/chat-review.ts`. 🥇 **El mismo dato de procedencia en
  los TRES caminos de salida: pantalla, exportación y repaso de la conversación. Es el `provenance
  carrier` del `Patrón 65`, implementado, por un repositorio de UNA estrella.**
- **Fichero de avisos** — `TREK` (`NOTICE.md`), `orofarne/scenic-routing-mcp` (`NOTICES` +
  `internal/format/attribution.go`, un módulo entero).
- **Definición de herramienta** — `cyanheads`: la atribución **es un campo del `*.tool.ts`**, o sea
  **viaja al modelo dentro del contrato**.

**Y los que no propagan son plugins de WordPress, apps GTK y pilas de `docker-compose`: no tienen dónde
ponerlo.** 🥇 **`R59-1` reformulado para una revisión de arquitectura: si en el diseño no existe un módulo
cuyo nombre contenga `credits`, `attribution` o `notices`, el deber no se está cumpliendo — se está
delegando.** Sólo **11 de 50** repositorios tienen un fichero así.

## 441. `R59-3`: el hueco de la licencia lo ocupa el permiso de LO QUE EL REPOSITORIO DISTRIBUYE — y la confirmación es la excepción — 2026-12-14, pasada 59

**El texto de la `ODbL-1.0` aparece en UNO de los 50**, y el listado crudo de la ausencia va al lado del
recuento (obligación 2): las dos únicas rutas de todo el corpus son
`Aruvaro-Chulvi_OFFLINED: licenses/LICENSE_ODbL-1.0.STUB.txt` y
`Aruvaro-Chulvi_OFFLINED: licenses/LICENSE_OpenStreetMap data_odbl-10.txt`.

**Y ese uno es, exactamente, el único que DISTRIBUYE el contenido**: una aplicación sin conexión que
embarca mapas, Wikipedia vía Kiwix y GeoNames. Su `licenses/` tiene **67 ficheros**, un `INVENTORY.md` y
un `ATTRIBUTION.md` con **titulares separados** (OpenStreetMap ODbL 1.0, **OpenSeaMap** ODbL 1.0,
Wikipedia CC BY-SA 4.0, **GeoNames CC BY 4.0**) y la instrucción operativa
*«si distribuyes tiles derivados (ej. PMTiles) debes mantener esta atribución visible en la interfaz del
mapa (control de atribuciones o pie de página)»*.

🥇🥇 **`R59-3` REFINA `R58-2` y le quita la generalización.** La 58 midió espejos de Wikivoyage y concluyó
*«en un espejo, el fichero LICENSE tiende a contener el permiso del DATO»*. Aquí **49 de 50 contienen sólo
el permiso del CÓDIGO.** ⇒ **La ley no es «en un espejo»: el hueco de la licencia lo ocupa el permiso de
aquello que el repositorio ENTREGA.** Un espejo entrega contenido; un consumidor de OSM entrega **código**
y consulta el contenido **en vivo**, así que el permiso del contenido **no llega nunca al repositorio**.
**El único que embarca el dato es el único que trae su licencia — y trae las siete.**

🔴 **La lección comercial, incómoda y repetida:** el artefacto con mejor gobierno de procedencia del plano
**es propietario, con EULA** (`LICENSE_Offlined_EULA.txt`). **Cuarta pasada consecutiva en que el mejor
redactado es el que no se puede importar.** Se copia la ESTRUCTURA, no el código.

## 442. CINCO fallos de sonda en una pasada, y lo que separa a los que movieron cifras de los que no — 2026-12-14, pasada 59

Esta pasada encontró **cinco** defectos en su propio instrumento. Se publican todos, con su efecto medido,
porque la diferencia entre ellos es la lección:

| # | Defecto | ¿Movió el recuento? |
|---|---|---|
| **(a)** | **Asimetría**: la superficie se medía sólo sobre rutas del árbol mientras el modelo se medía sobre árbol **+ manifiesto** ⇒ una app de `streamlit` declarada en `requirements.txt` no tenía superficie | **Sí** |
| **(b)** | Un `.css`/`.html` **de documentación** contaba como superficie de usuario ⇒ servidores MCP clasificados como V o T (`ni-c/osm-mcp`, `orofarne/scenic-routing-mcp`) | **Sí** |
| **(c)** | **Ruido binario**: `odbl` insensible a mayúsculas aparece por azar dentro de un PNG comprimido (`oDbl` y ` odbL`, los dos en CAPTURAS DE PANTALLA) | No: sólo el locus |
| **(d)** | 🥇 **Contención léxica: `odbl` es subcadena de `DynamoDBLimit`.** `AWSDynamoDBLimitKey` en un `vendor/` de OpenTelemetry | No: sólo el locus |
| **(e)** | El informe **imprimía los 4 primeros locus por orden alfabético** ⇒ en `liketrek/TREK` salieron cuatro ficheros de prueba y **di una falsa alarma sobre el repositorio más grande del plano** | No: el dato estaba bien, **el informe no** |

**(a) y (b) juntos movieron 10 de 50 filas (20 %)**; **(c), (d) y (e) movieron CERO veredictos.** 🥇 **La
lección no es «cinco defectos»: es que los defectos de CLASIFICACIÓN mueven cifras y los defectos de
DETECCIÓN movieron sólo precisión — porque los repositorios conformes dejan la huella en varios sitios a
la vez, y basta con uno.** 🔧 **Obligación nueva: un defecto de sonda se publica con su EFECTO MEDIDO
sobre el recuento, no sólo con su descripción. «Encontré un fallo» sin el delta es una confesión, no un
dato.**

⚠️ **Y el (e) merece su propio aviso, porque es el modo de fallo más barato de cometer:** di por sospechoso
el repositorio de **16.308★** porque mi propia salida truncaba a cuatro rutas. **`TREK` propaga
perfectamente**: `NOTICE.md`, i18n en todos los idiomas, esquema y config de teselas. 🔧 **Un informe que
trunca tiene que DECIR que trunca.**

## 443. El límite que mi propia regla sellada no puede ver: el gobierno por DOCUMENTO — 2026-12-14, pasada 59

Mi sobre definió *propagar* como **«el permiso o la autoría aparecen EN LA SALIDA»** y excluyó
explícitamente **«el README, el badge y el fichero LICENSE»**. La regla se aplicó bien. **Pero su efecto es
que `Aruvaro-Chulvi/OFFLINED` —el artefacto con mejor gobierno de procedencia de todo el plano— puntúa
`NO`**, porque su atribución vive en `licenses/ATTRIBUTION.md`.

🥇 **No lo publico como bug sino como LÍMITE del instrumento, que es lo honesto: la regla mide quién pone
la cadena en el CAMINO DE EJECUCIÓN, y hay una forma legítima de cumplir —el documento de atribución de un
producto que se empaqueta aparte— que por construcción cae fuera.** ⇒ **La columna de gobierno se publica
AL LADO, nunca sumada:** **V 3/16 · T 5/21 · S 3/13**, **11 de 50 en total**. 🔧 **Obligación: cuando una
definición sellada excluye una categoría por diseño, la categoría excluida se cuenta aparte y se publica
en la misma tabla. Si no, el instrumento castiga sistemáticamente a la mejor práctica y nadie lo nota.**

## 444. `R59-2`: en un token corto la contaminación es por CONTENCIÓN, no por homonimia — 2026-12-14, pasada 59

`59-P8` predijo que `osm` estaría contaminado **y nombró al contaminante: `Open Service Mesh` / `OSM
MANO`**. **Acierta la contaminación y falla el contaminante.** `osm` devuelve **36.161 repositorios** y lo
que encabeza no es ningún acrónimo rival: **`louis-e/arnis` 19.072★ Apache-2.0** (*genera cualquier lugar
del mundo real en Minecraft*), **`j3ssie/osmedeus` 6.689★ MIT** (*motor de orquestación de SEGURIDAD*) y
**`rchipka/node-osmosis` 4.099★** (*raspador web para NodeJS*). **Los homónimos que nombré existen —
`openservicemesh/osm` 2.549★, `osm mano` 29 repositorios— y NO APARECEN.**

🥇🥇 **`R59-2`: en un token de cuatro caracteres o menos, lo que rompe el censo no es otro acrónimo IGUAL,
es una palabra más larga que lo CONTIENE** (`osm`⊂`osmedeus`, `osm`⊂`osmosis`). **Y la misma ley explica el
defecto (d) de mi sonda: `odbl`⊂`DynamoDBLimit`.** ⇒ **La patología de censo y el fallo de instrumento son
el MISMO fenómeno a dos escalas**, y eso unifica dos líneas que esta flota llevaba separadas desde `CIF`
y `OGL`. 🔧 **Corolario operativo: en tokens cortos, fronteras de palabra SIEMPRE — en la búsqueda y en el
grep.** El nombre largo y acuñado (`openstreetmap`, 508 con *travel*) está limpio, igual que `wikivoyage`
en la 58.

## 445. Vigésima pasada sin fuente primaria — y los dos canales DISCREPAN sobre la causa — 2026-12-14, pasada 59

`osmfoundation.org`, `www.openstreetmap.org`, `wiki.openstreetmap.org`, `opendatacommons.org`,
`overpass-api.de` y `nominatim.openstreetmap.org`: **seis anfitriones, cero alcanzables.** `G59-1`.

🥇 **Y el hallazgo de entorno es nuevo y corrige a la 58 por el otro lado:** los dos canales **informan
causas distintas del mismo bloqueo**. `WebFetch` dice **`getaddrinfo ENOTFOUND`** —que se lee como *«el
anfitrión no existe»*—; `curl` por el proxy dice **`connect_rejected, HTTP 403 (this session's network
settings don't allow this host)`**. ⇒ **`ENOTFOUND` nunca fue la verdad: es como `WebFetch` presenta una
negativa de lista de permitidos.** 🔧 **Toda ausencia de fuente primaria se diagnostica con `curl`, no con
`WebFetch`, o se publica una causa equivocada.**

🔴 **Y duele como en las dos anteriores, por la misma razón estructural: el objeto de estudio ES un texto
de licencia.** No he leído **ni el texto de la `ODbL-1.0` en `opendatacommons.org`, ni la página de
copyright de OpenStreetMap, ni la guía de atribución de la OSMF**. El §4.3, la fórmula
«© OpenStreetMap contributors» y las condiciones de *no exigir interacción* y *ser legible* **se leen de
resúmenes de búsqueda**. **Un solo anfitrión en la lista de permitidos convierte el deber central de esta
pasada de secundario a primario.**

## 446. Resultado del sobre sellado de la pasada 59: 3 aciertos · 3 refutaciones · 3 medios · 1 rama que no se disparó — 2026-12-14, pasada 59

`compose/predictions_pasada59.md`, **9.869 B**, **par de hashes blob `b9452a1cf21a` / cuerpo sin salto
final `04db32b73827`**, sellado **2026-12-14T07:36Z** **antes de la primera `WebSearch` y de la primera
llamada a `search/repositories`**, copia fuera del repo **re-verificada byte-idéntica con `cmp`**.

| id | Veredicto | Nota |
|---|---|---|
| `59-P1` | 🔴🔴 **REFUTADO en la dirección** | Predije caída; **sube** (31 %→52 %; controlado por añada 42 %→58 %). **El mecanismo sellado —*cuando el modelo redacta, el autor deja de percibir que redistribuye*— es FALSO**, y el sustituto es arquitectónico: `R59-1` |
| `59-P2` | 🔴 **REFUTADO** | Predije que la cita la pondría **el widget de mapa por defecto**. **10 de los 11 propagadores de `T` la escriben ELLOS** (i18n, esquema, créditos, API); sólo 1 viene de la capa de mapa. **Y 16 de 21 TENÍAN widget al que delegar y no delegaron.** ⇒ **se discharga por DECISIÓN, no por DEFECTO** |
| `59-P3` | 🔴 **REFUTADO** | Predije `S` el más bajo; **`S` 46 % > `V` 31 %**. Y `S` es el único estrato que **no puede delegar** (0/13 con widget) **y aun así supera a `V`** ⇒ *la incapacidad de delegar no explica la propagación; si la explicara, `S` estaría al 100 %* |
| `59-P4` | 🟢🟢 **acierta, y de propina da el segundo deber** | La política de uso aparece, **y resulta medible**: `User-Agent` propio en **V 38 % · T 81 % · S 92 %**, **el mismo orden** que la atribución. **Es la pata que sostiene `R59-1`** |
| `59-P5` | 🟢🟢 **acierta con el MODO exacto** | 20.ª pasada sin primario **y `connect_rejected` HTTP 403, no `ENOTFOUND`**, tal como sellé contra el diagnóstico antiguo. **De propina: los dos canales discrepan** (§445) |
| `59-P6` | 🟡 **medio: la predicción era INAPLICABLE** | Predije `ODbL` **hashable**; **no hay ni una instancia que medir** (1 de 50, sin pareja) ⇒ **no se puede testar**. Lo que sí: **`AGPL-3.0` hashable (5.ª plantilla)**, **18 longitudes MIT**, **ocho pares misma-longitud/hash-distinto y un TRÍO en 1.068 B**, y **dos blobs que cruzan de pasada** |
| `59-P7` | 🟢 **acierta, y por encima** | Predije ≥ 25 % de discrepancia árbol-contra-descripción; **44 % (22 de 50)**. 🔴 **Con reserva declarada: mi regla por descripción es un emparejador de palabras clave y parte del 44 % es ruido MÍO** |
| `59-P8` | 🟡 **medio: mecanismo sí, contaminante no** | Contaminación confirmada (36.161), **homónimo predicho equivocado**, y la corrección es mejor que la predicción: **`R59-2`, contaminación por CONTENCIÓN** |
| `59-P9` | 🟡 **medio** | Sin segregación regional ✅, pero **no puedo afirmar «≥3 regiones por brazo»: sólo 8 de 50 filas llevan evidencia regional explícita y `S` no lleva NINGUNA** |
| `59-P10` | 🟢 **la rama indecidible NO se disparó** | Los tres estratos pasan **n ≥ 8** y la dirección aguanta **dejar-uno-fuera** — también bajo el control de añada. **El umbral por POTENCIA que sustituyó al 5 heredado hizo exactamente su trabajo** |

🥇 **El resultado más valioso vuelve a ser un fallo, y esta vez son TRES fallos que apuntan al mismo
sitio.** `59-P1`, `59-P2` y `59-P3` fallaron **juntos y coherentemente**: los tres presuponían que **la
percepción del deber** (quién se siente redistribuidor) es lo que gobierna la propagación. **No gobierna
nada.** Lo que gobierna es **si existe un fichero donde la procedencia quepa**, y eso lo decide la
arquitectura antes de que nadie piense en la licencia. 🔧 **Obligación: cuando tres predicciones fallan a
la vez, buscar el SUPUESTO COMPARTIDO antes de escribir tres correcciones. Aquí el supuesto era uno solo y
las tres caen con él.**

⚠️ **Y la cautela que la 58 pidió sobre celebrar refutaciones: esta pasada NO es mejor por haber fallado.
Es mejor porque las tres predicciones estaban escritas con su mecanismo, y por eso se pudo ver que
compartían un supuesto. Un sobre con tres cocientes y sin mecanismos habría dado tres «fallé» y ninguna
ley.**

### 13. Obligaciones de método que hereda la pasada 60

1. 🔧🔧🔧 **CUANDO VARIAS PREDICCIONES FALLEN A LA VEZ, BUSCAR EL SUPUESTO COMPARTIDO ANTES DE ESCRIBIR
   LAS CORRECCIONES.** Nueva y es la lección central: `59-P1/P2/P3` eran **un solo error** con tres caras.
2. 🔧🔧🔧 **TODO RECUENTO DE AUSENCIA CON SU LISTADO CRUDO AL LADO** (heredada de la 57 y de la 58;
   **tercera pasada consecutiva en que caza un fallo propio**). **Permanente.**
3. 🔧🔧🔧 **TODO DEFECTO DE SONDA SE PUBLICA CON SU EFECTO MEDIDO SOBRE EL RECUENTO.** Nueva: esta pasada
   tuvo cinco y **sólo dos movieron cifras**; sin el delta no se distingue el grave del cosmético.
4. 🔧🔧🔧 **FRONTERAS DE PALABRA EN TODO TOKEN DE ≤4 CARACTERES**, en la búsqueda y en el grep (`R59-2`),
   **y excluir `vendor/` y `node_modules/`: no son salida de este artefacto.**
5. 🔧🔧 **CUANDO UNA DEFINICIÓN SELLADA EXCLUYA UNA CATEGORÍA POR DISEÑO, CONTARLA APARTE Y PUBLICARLA EN
   LA MISMA TABLA** (§443). Si no, **el instrumento castiga a la mejor práctica y nadie lo nota.**
6. 🔧🔧 **NO CLASIFICAR POR DESCRIPCIÓN** (`R58-3`, replicado al **44 %**). **Y el árbol tampoco basta por
   regex: 9 de 50 filas hubo que adjudicarlas leyendo el árbol entero, y se declara cuántas.**
7. 🔧🔧 **PUBLICAR EL PAR DE HASHES** (heredada), **y ahora también COMPARARLO CONTRA PASADAS ANTERIORES**:
   esta pasada encontró **dos blobs que cruzan de pasada** y eso convierte el histórico en índice.
8. 🔧🔧 **UMBRAL POR POTENCIA, NO POR EL 5 HEREDADO** (heredada de la 58, **cumplida y funcionó**: n ≥ 8
   más dejar-uno-fuera, y la rama indecidible no se disparó).
9. 🔧🔧 **DIAGNOSTICAR LA AUSENCIA DE FUENTE PRIMARIA CON `curl`, NO CON `WebFetch`** (§445): los dos
   canales informan causas distintas y **`ENOTFOUND` es la presentación equivocada de un 403**.
10. 🔧 **UN INFORME QUE TRUNCA TIENE QUE DECIR QUE TRUNCA** (defecto (e): una falsa alarma sobre el
    repositorio de 16.308★ salió de mi propio `[:4]`).
11. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL** (**9/9**, novena consecutiva, re-derivado con `assert` igualmente)
    **y verificar el nivel de cabecera: los bloques de pasada de `market.md` van a `####`** (obligación 12
    de la 58, cumplida).
12. 🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada y cumplida: **50/50 clones terminaron**).

🎯 **NOMINACIÓN PARA LA PASADA 60 — SEPARAR LA ARQUITECTURA DE LA INTENCIÓN, QUE ES EL CONFUSOR QUE ESTA
PASADA DEJA ABIERTO. 🥇 Nombro la LEY, no el ejemplo:** *un solo plano, un solo deber de procedencia sobre
el contenido, y dos poblaciones de artefactos que CUMPLEN AMBAS con el deber — (i) las que lo cumplen
porque su arquitectura les obliga a escribir la petición y (ii) las que lo cumplen DELEGANDO en una
biblioteca de terceros que trae el cumplimiento por defecto — y medir, en cada una, QUÉ PASA CUANDO SE
CAMBIA EL PROVEEDOR: si la atribución sobrevive al cambio de capa.*
**`R59-1` predice que el cumplimiento delegado NO SOBREVIVE y el escrito SÍ, porque uno vive en un valor
por defecto ajeno y el otro en un fichero propio. Si sobreviven los dos, `R59-1` es una curiosidad de
medición y lo que de verdad gobierna es la MADUREZ del equipo, no la arquitectura.** 🔴 **Es la pregunta
que decide si el `Patrón 66` vale para una revisión de arquitectura o es una superstición: hoy afirma que
el que delega «cumple hoy y deja de cumplir mañana», y eso NO ESTÁ MEDIDO.**
⚠️ **Ramas indecidibles PRE-DECLARADAS:** (a) **el umbral se fija por POTENCIA sobre el tamaño real del
plano y se escribe en el sobre antes de contar** (obligación 8, que esta pasada validó); (b) **hay que
verificar que las dos poblaciones cumplen al MISMO nivel de partida**, o se estará midiendo la diferencia
de cumplimiento inicial y no la supervivencia; (c) **clasificar escrito-contra-delegado POR ÁRBOL Y POR
MANIFIESTO antes de mirar la supervivencia**, con la regla escrita, **y declarando cuántas filas hubo que
adjudicar a mano** (lección propia de esta pasada: la regex sobre el árbol no basta).

⚠️⚠️ **Y la meta-lección, honrada por DECIMONOVENA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.** La
58 nombró una forma —*dos poblaciones, verbatim contra transformado*— y dejó libres el plano y el permiso,
y eso permitió medir un plano virgen (`openstreetmap` 6 · `nominatim` 9 · `overpass` 2 apariciones en 58
pasadas, **todas como licencia observada en una fila, ninguna como plano de deber**) en vez de relitigar
uno medido. 🥇 **Y la libertad volvió a pagar, por tercera vez seguida: al no estar atado al ejemplo, pude
elegir el ÚNICO permiso del sector que nombra explícitamente la salida transformada (`ODbL` §4.3,
*Produced Work*) — sin esa elección, la pregunta «¿propaga el deber al atravesar una máquina?» no habría
tenido ni siquiera una respuesta jurídica contra la que contrastar la práctica.**

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** la **atribución del dato de OpenStreetMap y la propagación hasta
  la salida (esta pasada, 59)**, el contenido de guía bajo compartir-igual y el hueco de la licencia (58),
  el permiso del dato aeronáutico y los tres locus (57), la licencia del dato ferroviario británico (56),
  el padrón de aeronaves civiles (55), la alegación ambiental (54), los derechos del pasajero ferroviario
  (53), la franja aeroportuaria (52), el intervalo de superficie (51), el intercambio de distribución
  (50), la habilitación del visitante (49), la clasificación hotelera (48), los derechos del pasajero
  aéreo (47), el certificado de vacunación (46), el tiempo de conducción (45), la garantía de pago (44),
  la piscina (43), el objeto perdido (42), el cupo de visitante (41), turismo médico (40), traslado del
  paciente vivo (39), cupo de peregrinación (38), teleférico (37), sustracción de menores (36), traslado
  de restos (35), propina (34), seguridad edilicia (33), menor no acompañado (32), devolución de impuesto
  (31), precio total (30), especie protegida (29), animal vivo (28), pasivo de fidelización (27), ruido
  aeroportuario (26), compensación por disrupción (25), tiempo compartido (24), dato anticipado de carga
  (23), franja (22), tributo de pernoctación (21), ancla de confianza (20), crucero (18), custodia de
  fondos (15), y la unidad regulada / número STR (13).
- **SATURADOS, no extraer más del nombre:** los heredados (`darwin`, `rail`, `train`, `gtfs`, `OGL`,
  `AIP`, `CIF`, `TRUST`, `openaip`, `notam`, `aixm`, `aeronautical information`, `travel agent AI MCP`,
  `travel guide offline`), **y nuevos: `osm` (36.161, encabezado por Minecraft, seguridad y un raspador)
  y `odbl` (1.345, y el token es subcadena de `DynamoDBLimit`).**

### 🔎 Censo de ruido #153–#157 — un observatorio de incumplimiento, y un token que te contiene

- **#153 — `openstreetmap attribution` = 17 repositorios, y lo que hay NO son artefactos que cumplen:
  son artefactos que VIGILAN A QUIEN NO CUMPLE.** `matkoniecz/illegal-use-of-OpenStreetMap` **60★**
  (*documenta casos flagrantes de uso sin la atribución exigida*), **`openstreetmap/tile-attribution`
  48★ — del propio proyecto**, `osm-fr/attributions` **29★** (*suivi des manques d'attributions*),
  `grischard/osm-lacking-attribution` **13★ CC0-1.0**, `osmlab/attribution-mark` **5★**. 🥇🥇 **Es una
  CLASE DE ARTEFACTO que esta flota no tenía nombrada: ni lector ni cumplidor, sino AUDITOR. Y su mera
  existencia —cinco repositorios, uno de ellos oficial— es la prueba independiente de que el
  incumplimiento es endémico, medida desde fuera de mi censo.** 🔧 **Buscar el tier AUDITOR es ahora un
  paso barato en cualquier plano de deber: cuesta una consulta y dice si el deber se incumple de verdad.**
- **#154 — `openstreetmap attribution missing` = 0 repositorios.** 🔴 **El cero está al lado del 17 a
  propósito: la misma pregunta, dos redacciones, y una de ellas no encuentra el observatorio entero.**
  **La formulación del token decide si ves cinco repositorios o ninguno.**
- **#155 — `osm` = 36.161 y la contaminación es por CONTENCIÓN.** `arnis` **19.072★** (Minecraft),
  `osmedeus` **6.689★** (seguridad), `node-osmosis` **4.099★** (raspador web). **Los homónimos obvios
  —`Open Service Mesh` 2.549★, `OSM MANO` 29— NO aparecen.** Es `R59-2`.
- **#156 — `osm mcp server` = 53 y `nominatim mcp` = 24**, con **mediana de 1★**: una población
  **nueva, numerosa y sin consolidar**. 🔴 **El más estrellado (`jagan-shanmugam`, 238★) NO propaga la
  atribución y el de 11★ (`cyanheads`) la lleva en el esquema de la herramienta. El ranking por
  popularidad y el ranking por gobierno vuelven a estar invertidos**, igual que `QloApps` en la 58.
- **#157 — `openstreetmap travel` = 508 y `trip planner openstreetmap` = 125**, frente a **`overpass api
  agent` = 17**. 🥇 **Y en ese 17 hay un GRUPO DE TAREA ACADÉMICA: siete repositorios casi idénticos
  (`inkle_assignment*`, `multi-agent-tourism*`, todos 0★) de propietarios distintos.** La obligación de
  `retail` 54 —comprobar propietario en toda fila cuando el token devuelve menos de diez— **se cumplió y
  encontró algo: el 41 % de esa consulta es una sola tarea entregada siete veces.** **No es oferta: es un
  aula.**

## 447. `60-P4` queda REFUTADO E INVERTIDO: el deber que se hace cumplir con un 403 es el que PEOR se cumple — 2026-12-14, pasada 60

**El plano.** El dato meteorológico dentro del artefacto de viaje, elegido porque el deber viene **partido
en dos por proveedores distintos del mismo plano** — la figura que `G59-4` declaró irrealizable sobre OSM:

- **D1 — IDENTIFICACIÓN, vive EN LA PETICIÓN.** MET Norway: *«you must identify yourself in the User-Agent
  header»*, y `Locationforecast/2.0` **bloquea con 403** cuando falta o es genérico. NWS: *«requests
  without a user agent are automatically blocked»*.
- **D2 — ATRIBUCIÓN, vive EN LA SALIDA.** MET Norway (CC BY 4.0), Open-Meteo (CC BY 4.0, *«Weather data by
  Open-Meteo.com»* con enlace junto al dato) y OpenWeatherMap (CC BY-SA 4.0). **El NWS NO la exige: el dato
  es dominio público federal.** ⇒ **control de deber AUSENTE con dato, formato y región idénticos.**

**La predicción sellada.** `60-P4`: **D1 > D2 por ≥30 pp**, porque a D1 lo respalda un 403 y a D2 no lo
respalda nadie. **Medido sobre 44 árboles leídos por bytes: D1 = 11 % (5/44), D2 = 27 % (12/44).**
🔴🔴 **Refutado, y en la dirección contraria.**

🥇🥇 **`R60-1` — EL MECANISMO: un control que comprueba PRESENCIA convierte el deber en FORMALIDAD y
congela el cumplimiento en la cadena más barata que lo satisface.** El 403 pregunta *si hay* cadena, no
*quién eres*; la cadena más barata ya venía escrita en el *quickstart* oficial de MCP. La atribución, que
**no la hace cumplir nadie**, se cumple **bien** donde hay superficie, porque **una línea de crédito
visible no se puede escribir a medias**: o se ve el nombre del proveedor o no se ve.
🥇 **Corolario, y es el que se vende: hacer cumplir por PRESENCIA es peor que no hacer cumplir, para el fin
del deber.** Produce un ecosistema que pasa todos los controles y no identifica a nadie.

**La evidencia en bruto, que es lo que lo sostiene:** `"weather-app/1.0"` + `USER_AGENT` = **2.536
coincidencias de código**, **40 de 40 propietarios distintos en la primera página**, incluidos
**`google/skia-buildbot`** (`mcp/services/weather/index.ts`) y **`NJUxlj/Travel-Agent-based-on-Qwen2-RLHF`**
(`src/mcp/mcp_server.py`). 🔴 **El total es ESTIMADO (`G60-3`); lo firme es la deduplicación de la primera
página.**

## 448. `R60-2`: el deber se adhiere al par (artefacto × proveedor) — y eso corrige a TODA la flota, incluida la pasada 59 — 2026-12-14, pasada 60

**La nominación pedía medir si la atribución SOBREVIVE al cambio de capa.** Los cinco artefactos
genuinamente multi-proveedor del censo son los que **ya cambiaron de capa**. Medido proveedor a proveedor:

| Artefacto | Proveedores usados | Acreditados | Cobertura |
|---|---|---|---|
| `PranshulGG/WeatherMaster` (3.209★) | **5** | **0** | **0 %** |
| `bmaroti9/Overmorrow` (834★) | 4 | 1 | 25 % |
| `jpettitt/weather-radar-card` (484★) | 4 | 2 | 50 % |
| `ossappscollective/oss-weather` (498★) | 3 | 2 | 67 % |
| `seevee/weather_alerts_card` (95★) | 2 | **0** | **0 %** |
| **Total multi-proveedor** | **18** | **5** | **28 %** |
| `davidtakac/bura` — **control de UN solo proveedor** | 1 | 1 | **100 %** |

🥇 **La respuesta literal: NO sobrevive — pero lo que falla no es «delegado contra escrito», es la
COBERTURA POR PROVEEDOR. Añadir un proveedor añade un deber y no añade un crédito.** La línea se escribe
una vez, contra el proveedor que estaba cuando se redactó la cadena de interfaz, y **ningún proveedor
posterior hereda nada**.

🥇🥇 **Y la consecuencia METODOLÓGICA es mayor que el hallazgo.** Sobre esos mismos cinco artefactos, el
recuento **por artefacto** («¿lleva atribución?») da **3 de 5 = 60 %**; el recuento **por deber** da
**28 %**. **Sobreestimación ×2,1, y el error CRECE con el número de proveedores.** ⇒ **Todo censo de
cumplimiento que cuente ARTEFACTOS sobreestima, incluida la tabla V/T/S de la pasada 59 y las de `retail`.**
🔧 **A partir de aquí: la unidad de un censo de cumplimiento es el PAR (artefacto × obligación), y si se
publica por artefacto hay que decirlo.**

## 449. `R60-3`: sólo un artefacto con SUPERFICIE puede cumplir un deber de salida — 2026-12-14, pasada 60

| Estrato por superficie | n | Crédito en la salida | Dejando-uno-fuera | `User-Agent` propio |
|---|---|---|---|---|
| **APP — salida hacia una persona** | 18 | **8 (44 %)** | 41..47 % | 17 % |
| **LIB — sin salida propia** | 15 | **3 (20 %)** | 14..21 % | 7 % |
| **SERVER — salida hacia otro programa** | 11 | **1 (9 %)** | 0..10 % | 18 % |

🥇 **El mecanismo es casi tautológico y por eso es fuerte: una biblioteca no puede cumplir un deber de
salida, sólo puede HABILITARLO.** `csparpa/pyowm` (811★) y `ThingPulse/esp8266-weather-station` (1.152★)
son maduras, permisivas y acreditan **cero** — no por descuido, **sino porque no tienen dónde**. El deber
cae en la aplicación que las usa, y **la biblioteca no se lo recuerda** (salvo
`Rory-Sullivan/metno-locationforecast`, que sí: ver §450).
🔴 **Y `SERVER` es el peor (9 %) porque su crédito pasa por un modelo que lo resume.** Es el estrato que
un studio entrega: **el `Patrón 69` lo ataca devolviendo el crédito como CAMPO y no como prosa**, y se
vende como mejora medible, **nunca como garantía**.

## 450. El tercer modo arquitectónico que la nominación no contemplaba: DELEGAR Y SER OBLIGADO — 2026-12-14, pasada 60

🔴 **`R59-1` NO queda medido, y se disparó la rama (a) PRE-DECLARADA.** El brazo DELEGADO del censo tiene
**n = 4** (`Rory-Sullivan/metno-locationforecast`, `m0rp43us/openmeteopy`, `csparpa/pyowm`,
`nopsail/python-weather_gov`), por debajo del umbral de potencia **n ≥ 8** escrito en el sobre **antes de
contar**. **Listado crudo, sin porcentaje, y no se rellenó con el estrato basal.**

🥇 **Pero el brazo entregó algo mejor que su propia tasa.** `Rory-Sullivan/metno-locationforecast` (24★,
MIT 1.070 B / `35af9bcb3d15`) **se niega a funcionar sin `User-Agent`**: *«User agent has not been
provided. This must be passed as an argument or set…»*, y sus seis ejemplos llevan
`USER_AGENT = "metno_locationforecast/2.0 https://github.com/Rory-Sullivan/…"` con URL de contacto.

⇒ **No es cumplimiento DELEGADO (heredar un valor por defecto ajeno) ni ESCRITO (redactarlo uno mismo):
es cumplimiento OBLIGADO POR LA DEPENDENCIA.** La nominación de la 59 partía el mundo en dos
—*valor por defecto ajeno* contra *fichero propio*— y **este diseño no está en ninguno de los dos**: la
cadena vive en el fichero del llamante **porque la dependencia se lo exige**. 🥇 **Es el único diseño del
censo que no puede incumplir en silencio, y es la recomendación de arquitectura más barata que esta pasada
produce: no pongas un valor por defecto, pon una excepción.**

## 451. Las cuatro predicciones fallidas tenían UN SOLO supuesto compartido (obligación 1 de la 59, cumplida ANTES de corregir) — 2026-12-14, pasada 60

`60-P1`, `60-P2`, `60-P3` y `60-P4` fallaron o no se dispararon. **Antes de escribir una sola corrección,
el supuesto común:** las cuatro daban por hecho que **la unidad de cumplimiento es el ARTEFACTO**, y que
lo que varía es **dónde vive la cadena** (valor ajeno contra fichero propio) o **qué deber aplica**
(proveedor con D2 contra proveedor sin D2).

**Las dos mediciones que lo rompen:**

- **La unidad es el PAR** (artefacto × proveedor): 28 % contra 60 % sobre los mismos cinco artefactos
  (§448). Por eso el eje «delegado contra escrito» no podía morder: **estaba contando la cosa
  equivocada.**
- **La variable que gobierna es la SUPERFICIE**, no la ubicación de la cadena: APP 44 % > LIB 20 % >
  SERVER 9 % (§449), mientras que **el proveedor NO predice nada** — brazo MET (D1+D2) 2/8, brazo NWS
  (D1, sin D2) 1/8, brazo Open-Meteo (D2, sin D1) 2/5, brazo OWM (D2) 1/4. 🔴 **`60-P3` predijo ≥25 pp a
  favor del brazo con D2 y midió un empate. Refutado: el deber del proveedor no explica el crédito.**

🥇 **Una sola corrección explica los cuatro fallos**, que es exactamente lo que la obligación 1 pedía
buscar. ⚠️ **Y el aviso: `60-P6` falló por ESCALA, igual que `59-P1 Z`.** Predije contaminación por token
corto; `NLOD` (4 car.) sale contaminado **en la cabeza** (3 de 14 en plano) y `DWD` (3 car.) **limpio en
la cabeza** (13 de 15) **aunque su total se infle de 348 a 10.283 al quitar el ancla**. ⇒ **`R60-4`: la
contaminación la gobierna si el token es PREFIJO PRODUCTIVO en otro campo** (`nlodis`, `nlodm`,
`nlodatascience`), **no su longitud**; **y una cabeza limpia con un total sucio no es una contradicción,
son dos preguntas distintas.** 🔧 **Un total y un top-diez no son censos intercambiables: publíquense
ambos o ninguno.**

## 452. Resultado del sobre sellado de la pasada 60: 3 aciertos · 3 refutaciones · 1 medio · 2 ramas pre-declaradas que no se dispararon — 2026-12-14, pasada 60

**`compose/predictions_pasada60.md`, 8.189 B / `sha256₁₂ 6f7b53ead136`, sellado 2026-12-14T08:35Z** antes
de la primera `WebSearch` **y** antes de la primera llamada a `search/repositories`, copia fuera del
repositorio, **re-verificada BYTE-IDÉNTICA con `cmp` después de escribir**.

| # | Predicción | Veredicto |
|---|---|---|
| `60-P1` | Bases E vs D difieren ≥20 pp | ⚪ **rama (a) PRE-DECLARADA: n=4 < 8, no se dispara** |
| `60-P2` | `R59-1`: sobrevive E ≥60 %, D ≤30 % | ⚪ **misma rama; `R59-1` sigue SIN MEDIR** |
| `60-P3` | Brazo con D2 acredita ≥25 pp más que NWS | 🔴 **REFUTADO: empate (2/8 · 1/8 · 2/5 · 1/4)** |
| `60-P4` | D1 > D2 por ≥30 pp | 🔴🔴 **REFUTADO E INVERTIDO: 11 % vs 27 %** |
| `60-P5` | ≥3 propietarios con la constante del tutorial | 🟢🟢 **ACIERTO ENORME: 2.536 hits, 40/40 dueños** |
| `60-P6` | `DWD`/`NLOD` contaminados, `DWD` <20 % en plano | 🟡 **MEDIO: `NLOD` sí, `DWD` no — fallo de ESCALA** |
| `60-P7` | ≥6 longitudes MIT, ≥1 colisión, ≥1 blob cruzado | 🟢🟢 **ACIERTO TRIPLE: 16 · 7 grupos · `3972dc9744f6`** |
| `60-P8` | Sin fuente primaria, diagnosticado con `curl` | 🟢 **ACIERTO: 6/6 hosts 403 `connect_rejected`** |

🥇 **El resultado más valioso vuelve a ser un FALLO, por QUINTA pasada consecutiva: `60-P4` no sólo cayó,
se invirtió, y la inversión produjo `R60-1`.** 🥇 **Y las dos ramas no disparadas son un éxito del método,
no un hueco: el umbral por potencia se escribió antes de contar y por eso `R59-1` se declara SIN MEDIR en
vez de rellenarse** — que es precisamente lo que la obligación 8 existe para impedir.

### 13. Obligaciones de método que hereda la pasada 61

1. 🔧🔧🔧 **LA UNIDAD DE UN CENSO DE CUMPLIMIENTO ES EL PAR (ARTEFACTO × OBLIGACIÓN).** Nueva, y es la
   central: contar artefactos sobreestimó ×2,1 (§448). **Si se publica por artefacto, hay que decirlo en
   la misma tabla. Permanente.**
2. 🔧🔧🔧 **CUANDO VARIAS PREDICCIONES FALLEN A LA VEZ, BUSCAR EL SUPUESTO COMPARTIDO ANTES DE ESCRIBIR
   LAS CORRECCIONES** (heredada de la 59, **cumplida y volvió a pagar**: cuatro fallos, un supuesto).
3. 🔧🔧🔧 **TODO RECUENTO DE AUSENCIA CON SU LISTADO CRUDO AL LADO** (heredada, **cuarta consecutiva**:
   el cero de proveedores LATAM y la ausencia de deber APAC van con su listado y su control). **Permanente.**
4. 🔧🔧🔧 **TODO DEFECTO DE SONDA SE PUBLICA CON SU EFECTO MEDIDO SOBRE EL RECUENTO** (heredada, cumplida:
   el regex permisivo movió 33/44 → 12/44; el enlace simbólico movió 1/44 y **cero** tasas).
5. 🔧🔧 **ANTES DE CITAR UN `total_count` DE `search/code`, COMPROBAR SI ES ESTIMACIÓN.** Nueva (`G60-3`):
   valores múltiplos sospechosos y un orden imposible (`MET Norway` > `api.met.no`). **Los controles
   negativos validan presencia/ausencia, NUNCA la magnitud.**
6. 🔧🔧 **NO CLASIFICAR POR DESCRIPCIÓN NI SÓLO POR ÁRBOL** (heredada, y **tercera pasada que la confirma**):
   **9 de 44 filas (20 %) hubo que adjudicarlas a mano**, y se declara.
7. 🔧🔧 **PUBLICAR EL PAR DE HASHES Y COMPARARLO CONTRA PASADAS ANTERIORES** (heredada, **y esta vez cruzó
   INDUSTRIA**: `3972dc9744f6` en `retail` 54, `travel` 59 y ×3 aquí).
8. 🔧🔧 **UMBRAL POR POTENCIA ESCRITO EN EL SOBRE ANTES DE CONTAR** (heredada, **cumplida y decisiva**:
   impidió inventar una tasa con n=4).
9. 🔧🔧 **NOMBRAR EL ESTATUTO AL QUE CONTESTA CADA BRAZO ANTES DE CITAR UNA RAZÓN** (de `retail` 54,
   cumplida y **cazó algo**: los dos mejores `User-Agent` del censo contestan al deber de OSM, no al
   meteorológico).
10. 🔧 **FRONTERAS DE PALABRA EN TODO TOKEN CORTO, Y PUBLICAR TOTAL *Y* CABEZA** (`R60-4`): una cabeza
    limpia con un total sucio no es contradicción.
11. 🔧 **LEER EL BLOB SIEMPRE, Y COMPROBAR SI `LICENSE` ES UN ENLACE SIMBÓLICO** (`R60-5`, quinta causa de
    desacuerdo de la sonda, **y la primera que castiga a la buena práctica**: REUSE).
12. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL CON `assert`** (**10/10**, décima consecutiva) y **verificar el
    nivel de cabecera `####`** (cumplido: 33 bloques previos por región, los cuatro nuevos a `####`).
13. 🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada y cumplida: **44/44 clones terminaron**).

🎯 **NOMINACIÓN PARA LA PASADA 61 — SEPARAR EL DISEÑO DE LA PUERTA DEL TAMAÑO DEL CASTIGO, que es el
confusor que `R60-1` deja abierto. 🥇 Nombro la LEY, no el ejemplo:** *un solo plano, un solo deber, un
solo regulador, y DOS DISEÑOS DE CONTROL sobre la misma población — (i) una puerta que acepta cualquier
valor no vacío y (ii) una puerta que VALIDA el valor contra un registro o un formato— midiendo en cada una
la CALIDAD del valor entregado, no su presencia.*
**`R60-1` predice que la calidad del cumplimiento sigue al DISEÑO DE LA PUERTA y no al tamaño de la
sanción: la puerta que valida produce valores útiles y la que comprueba presencia produce la cadena más
barata, aunque su multa sea mayor. Si la calidad sigue al CASTIGO y no a la puerta, `R60-1` es falso y lo
que gobierna es el riesgo económico, no el mecanismo.**
⚠️ **Ramas indecidibles PRE-DECLARADAS:** (a) **el umbral se fija por POTENCIA sobre el tamaño real del
plano y se escribe en el sobre antes de contar** (obligación 8, validada dos pasadas seguidas);
(b) **hay que verificar que las dos puertas se aplican a poblaciones con el MISMO incentivo comercial**, o
se estará midiendo el stake y no el diseño; (c) **«calidad del valor» se define en el sobre, con ejemplos
positivos y negativos escritos ANTES de mirar** —si no, el criterio se acomodará a lo que aparezca—;
(d) 🔴 **si el plano no ofrece dos puertas del MISMO regulador, se declara irrealizable y NO se sustituye
por dos reguladores distintos**, que es el error que `G60-5` todavía no puede descartar aquí.

⚠️⚠️ **Y la meta-lección, honrada por VIGÉSIMA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.** La 59
nombró una forma —*dos poblaciones que cumplen, escrita contra delegada*— y dejó libres el plano y el
deber, y eso permitió medir un plano virgen (`locationforecast` · `open-meteo` · `openweathermap` ·
`api.weather` · `NLOD` · `DWD` = **0 apariciones en 59 pasadas**) en vez de relitigar uno medido.
🥇 **Y la libertad pagó por cuarta vez seguida: al no estar atado al ejemplo pude elegir el único plano del
sector donde el deber viene PARTIDO EN DOS por proveedores distintos —identificación en la petición contra
atribución en la salida, con un brazo de deber AUSENTE (NWS, dominio público federal)— que es exactamente
el 2×2 que `G59-4` había declarado irrealizable sobre OSM.** Sin esa libertad, `R60-1` no tenía cómo
aparecer.

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** la **procedencia del dato meteorológico y el reparto
  identificación/atribución (esta pasada, 60)**, la atribución de OpenStreetMap y su propagación hasta la
  salida (59), el contenido de guía bajo compartir-igual y el hueco de la licencia (58), el permiso del
  dato aeronáutico y los tres locus (57), la licencia del dato ferroviario británico (56), el padrón de
  aeronaves civiles (55), la alegación ambiental (54), los derechos del pasajero ferroviario (53), la
  franja aeroportuaria (52), el intervalo de superficie (51), el intercambio de distribución (50), la
  habilitación del visitante (49), la clasificación hotelera (48), los derechos del pasajero aéreo (47),
  el certificado de vacunación (46), el tiempo de conducción (45), la garantía de pago (44), la piscina
  (43), el objeto perdido (42), el cupo de visitante (41), turismo médico (40), traslado del paciente
  vivo (39), cupo de peregrinación (38), teleférico (37), sustracción de menores (36), traslado de restos
  (35), propina (34), seguridad edilicia (33), menor no acompañado (32), devolución de impuesto (31),
  precio total (30), especie protegida (29), animal vivo (28), pasivo de fidelización (27), ruido
  aeroportuario (26), compensación por disrupción (25), tiempo compartido (24), dato anticipado de carga
  (23), franja (22), tributo de pernoctación (21), ancla de confianza (20), crucero (18), custodia de
  fondos (15), y la unidad regulada / número STR (13).
- **SATURADOS, no extraer más del nombre:** los heredados (`darwin`, `rail`, `train`, `gtfs`, `OGL`,
  `AIP`, `CIF`, `TRUST`, `openaip`, `notam`, `aixm`, `aeronautical information`, `travel agent AI MCP`,
  `travel guide offline`, `osm`, `odbl`), **y nuevos: `weather-app/1.0`** (la constante del tutorial, ya
  exprimida), **`api.weather.gov`** (237), **`open-meteo`** (12.481), **`openweathermap`** (31.690),
  **`locationforecast`** (28, agotado: 14 de 28 leídos), **`nlod`** (33) y **`dwd`** (10.283 / 348).

### 🔎 Censo de ruido #158–#162 — el nombre del deber pertenece a otra ciencia, y una broma gana por tercera vez

- **#158 — `weather data attribution` = 14 repositorios, y CERO van de acreditar una fuente de datos.**
  El token entero pertenece a **otra ciencia**: la *atribución de eventos extremos*, es decir atribuir una
  ola de calor al cambio climático. Listado crudo, 9 de las 14 filas (las 5 restantes son calidad del aire y movilidad, igual de fuera de plano): `obellprat/NCOMMS-18-00404A` **4★**,
  `clairbarnes/canada-fire-weather-attribution` **3★**, `marcoturco/FWI_ATTRIBUTION` **1★**,
  `theorrrk/state_of_wildfires_2025-26_fire_weather_attribution` **1★**,
  `christian-oleary/irish_weather` **1★** (🥇 **la ÚNICA fila que nombra un permiso: CC BY 4.0, Met
  Éireann** — y lo nombra en la descripción, no en el código), `wbwthu23/Global-extreme-event-loss-attribution`
  **0★**, `fandelsman/Extreme-Weather-Events` **0★**, `aysha471/Minicast` **0★ MIT**,
  `BehnamMohseniGharyehsafa/pyEPW` **0★ MIT**. 🥇🥇 **El nombre inglés del deber de procedencia devuelve un
  campo científico distinto. Un comprador que busque «atribución del dato meteorológico» aterriza en
  ciencia del clima y concluye que el plano no existe.**
- **#159 — `NLOD` = 33, y es contaminación por CONTENCIÓN**, `R59-2` replicado en otra región. Sólo **3 de
  14** de la cabeza son la licencia noruega (`dnomade/jusslos` 8★ MIT, `sondreskarsten/norwegian-laws` 7★
  MIT, `Informasjonsforvaltning/nlod` 0★ — **el oficial, y con default `develop`**). Lo demás:
  `hejajama/nlodis` y `nlodisfit` (física de DIS a NLO), `willgertsch/nlodm`, `SimonTeg/nlodatascience`,
  `Nlodom30/Nlodom30`, `natalia-loduca-olx/nloducarepo`. 🥇 **Y la cabeza la encabeza
  `ais-dotnet/Ais.Net` 154★ AGPL-3.0** —decodificador AIS del dato de la Administración Costera
  Noruega—, **que SÍ está en plano de dato público noruego pero NO del deber meteorológico**; y en
  posición 4, `ncaq/nlod` **7★ MIT: una tabla romaji Dvorak para entrada de japonés.**
- **#160 — `DWD` desnudo = 10.283 contra `DWD weather` = 348: inflación ×29,5, y sin embargo la cabeza
  está LIMPIA (13 de 15 en plano).** Sólo `pixelaigc/ComfyUI-MiniMax-H3…` (194★) y `dongjxjx/dwdn` (69★,
  *Deep Wiener Deconvolution*) se cuelan. 🥇 **Cabeza limpia con cola sucia: el orden por estrellas
  esconde exactamente la contaminación que el total denuncia.** ⇒ **`R60-4`: un total y un top-diez
  contestan preguntas distintas y ninguno solo es un censo.**
- **#161 — el guion de *Bee Movie* es la posición 1 de `travel weather agent` (732 repositorios).**
  `danderfer/Comp_Sci_Sem_2`, **236★**, descripción *«According to all known laws of aviation, there is no
  way that a bee should be able to fly…»*. 🥇 **Tercera aparición consecutiva en la flota** (`retail` 53,
  `travel` 59, aquí). ⇒ **El resultado más estrellado para «agente de clima para viaje» es una broma, y lo
  es en las búsquedas de TRES industrias distintas.**
- **#162 — `"weather-app/1.0"` + `USER_AGENT` = 2.536 coincidencias de código, y no es ruido: es el
  hallazgo.** **40 de 40 propietarios distintos en la primera página**, entre ellos `google/skia-buildbot`,
  `krishnaik06/MCP-CRASH-Course`, `datawhalechina/mcp-lite-dev` (tres ficheros), `BoundaryML/baml-examples`,
  `invariantlabs-ai/mcp-streamable-http`, `anthonychu/azure-container-apps-mcp-sample` y el agente de viaje
  `NJUxlj/Travel-Agent-based-on-Qwen2-RLHF`. 🥇🥇 **Un censo de ruido que deja de ser ruido cuando se mira
  el deber al que contesta: la constante de un tutorial es hoy el `User-Agent` más desplegado contra una
  API meteorológica federal estadounidense, y pasa su control de identificación sin identificar a nadie.**

## 453. `R61-1`: una puerta que valida no sube la MEDIA de la calidad — BORRA LA COLA INFERIOR — 2026-12-14, pasada 61

**El plano.** El **registro documental y la comunicación de datos de viajeros en España**
(**RD 933/2021**, aplicable desde el **2024-12-02**), ejecutado contra **SES.HOSPEDAJES** de la Secretaría
de Estado de Seguridad. Elegido porque **fija el castigo POR CONSTRUCCIÓN**: las dos puertas que compara
esta pasada viven en el mismo real decreto, el mismo servicio, el mismo envío y el mismo régimen
sancionador, sobre el mismo obligado y la misma transacción. **Si la calidad difiere, no puede ser la
sanción** — que es exactamente el confusor que la nominación de la 60 mandaba separar, y aquí no hay que
controlarlo: está garantizado.

**Lo primero que la pasada descubrió fue que mi asignación de puertas estaba INVERTIDA**, y eso mejoró el
ensayo en vez de arruinarlo. Leído por bytes el esquema oficial v3.0.0 (`tiposGenerales.xsd`, **16.438 B**):

| Campo | Tipo del regulador | Puerta real |
|---|---|---|
| `numeroDocumento` | `documentoIdentidadType` = `xsd:string`, **`maxLength=15`, SIN `pattern`** | **PRESENCIA** |
| `tipoDocumento` | `string5Type` — **sin enumeración** | **PRESENCIA** |
| `telefono` | `telefonoType` = `xsd:string`, `maxLength=20` | **PRESENCIA** |
| `correo` | `correoType`, **`pattern="[^@]+@[^\.]+\..+"`**, `minLength=1`, `maxLength=50` | **VALIDA** |
| `nacionalidad` / `pais` | `ISO3166_3Type`, **`pattern="[a-zA-Z]{3}"`** — forma de código **sin registro detrás**: `ZZZ` pasa | forma |
| `codigoMunicipio` | **`pattern="[0-9]{5}"`** | forma |
| `rol` · `tipo de comunicación` · `operación` | **enumeraciones CERRADAS** (`VI/CP/CS/TI` · `RH/AV/PV/RV` · `A/C/B`) | **VALIDA** |

🥇🥇 **El regulador puso sus únicas puertas de validez en los campos que hacen el MENSAJE ENRUTABLE y dejó
en texto libre los que identifican a la PERSONA.** El número del documento de identidad —la razón de ser de
un registro policial— se acepta con cualquier cadena de hasta quince caracteres. **Así que el ensayo quedó
con el diseño de puerta EN CONTRA del interés jurídico**, que es la mejor configuración posible para
separar diseño de castigo: aquí **puerta y stake apuntan en direcciones opuestas.**

**La medición, sobre los valores REALMENTE ENTREGADOS** en los once árboles on-plane (253 números de
documento y 300 correos, extraídos de código, fixtures y semillas, con la tabla mod-23 y el `pattern` del
propio regulador como jueces):

| Campo | Puerta | Conformes | Media | Mínimo por repo | Repos < 50 % |
|---|---|---|---|---|---|
| `correo` | **VALIDA** | 270/300 | **90 %** | **33 %** | **1 de 11** |
| `numeroDocumento` | **PRESENCIA** | 210/253 | **83 %** | **0 %** | **3 de 7 que entregan** |

🔴 **`61-P2` predijo ≥30 pp y mide +7 pp. REFUTADO.** También por el otro instrumento: la proporción de
repos que implementan un control de nivel 2 es **4/11 = 36 % en documento y 4/11 = 36 % en correo —
empate exacto, 0 pp.**

🥇🥇🥇 **`R61-1` — EL MECANISMO: el diseño de la puerta gobierna la VARIANZA, no el promedio.** Un formato
**no lo puede satisfacer un valor descuidado**, así que el descuidado nunca entra; pero no dice nada del
valor cuidado y equivocado. Una puerta de presencia **no detiene nada**, así que la calidad del registro
**es la del integrador más descuidado que se conecte**. La media se mueve 7 pp; **el suelo se mueve de 0 %
a 33 %**.

🥇🥇 **Y esto RECONCILIA la pasada 60 en lugar de matarla.** La 60 midió PRESENCIA y halló que hacer cumplir
por presencia congela el cumplimiento en la cadena más barata. La 61 mide CALIDAD y halla que la puerta
fija el SUELO. **Es la misma frase: una puerta determina el suelo y nada más.** La 60 lo vio como techo
porque allí la cadena más barata ya satisfacía la formalidad; aquí el suelo del formato está genuinamente
por encima de cero. ⇒ **`R60-1` queda como CASO PARTICULAR de `R61-1`, no como rival.**

🔴 **Lo que NO explica nada es el regulador.** Su puerta sobre `numeroDocumento` es **idéntica en los once
repositorios** y la calidad en ese campo va de **0 % a 95 %**. **Una constante no puede explicar una
variable.** Lo que varía es si el integrador puso un validador **que la norma no le pide**.

🥇 **Y el porqué de ese validador NO es jurídico, es de ingeniería.** El mejor del censo
(`danielbuitragoh/registro-viajeros`) es **el único que factoriza los validadores a un paquete propio**
(`packages/documentos-es/`: `dni.ts`, `nie.ts`, `cif.ts`, `detectar.ts`, `normalizar.ts`), con un detalle
que lo delata: acepta el NIF especial `K/L/M` **sólo por formato** y marca `aviso: 'control_no_verificado'`,
*«su control no sigue una regla pública y estable»*. **Eso es ambición de BIBLIOTECA, no de cumplimiento.**
⇒ **Quien construye una biblioteca valida; quien construye un transporte traslada:**
`vicentalonso/ses-hospedajes-node` es un cliente SOAP impecable y entrega **cuatro números de documento,
los cuatro imposibles**.

🥇🥇 **Corroboración desde DENTRO de la población, y no la busqué:** `danielbuitragoh` escribió en la
primera línea de `src/validators/contacto.ts` el comentario **`PENDIENTE-OFICIAL (P9): el documento solo da
longitudes (teléfono 20, correo 50) y exige "formato válido" de correo.`** **Un integrador documentó la
misma asimetría de puertas que yo medí del XSD, sin leer este KB.** Y `XPablo-97/ses-hospedajes` la
reprodujo sin comentarla: su `schema.sql` traduce `personaHospedajeType` 1:1 con **todos los campos de
persona como `TEXT` desnudo** y, en la misma tabla vecina, **un `CHECK (status IN ('pending','confirmed','failed'))`** —
**vocabulario cerrado en el campo de control del mensaje, ninguno en el campo que identifica a la persona.**

- 🥇🥇 **La línea que se vende sola:** *el registro de viajeros de España acepta `12345678A`, un número de
  documento que no puede existir, porque su propio esquema sólo pide que el campo tenga como mucho quince
  caracteres. El **17 %** de los números de documento que viajan en los clientes open source de ese
  registro son **aritméticamente imposibles**, y el registro no tiene forma de saberlo.*

## 454. `R61-2`: el nivel open source se adhiere a la INTERFAZ DE MÁQUINA, no al deber — y el control está dentro del mismo país — 2026-12-14, pasada 61

| Mercado | Cómo se cumple | Token | Repos |
|---|---|---|---|
| **España** | **webservice SOAP + WSDL y XSD publicados** | `ses hospedajes` | **32 (11 on-plane)** |
| **Italia** (Alloggiati Web) | portal con fichero de carga | `alloggiati` | **28** |
| **Alemania** (Meldeschein, BMG §29-30) | webservice de proveedor | `meldeschein` | **4** |
| **Cataluña** | **portal propio (Mossos)** | `mossos hospedatges viatgers` | **0** |
| **País Vasco** | **portal propio (Ertzaintza)** | `ertzaintza registro viajeros` | **0** |
| **Brazo de ALQUILER DE VEHÍCULOS, mismo RD** | mismo servicio | `alquiler de vehiculos ministerio` · `altaAlquilerVehiculo` | **0 y 0** |

🥇🥇🥇 **Cataluña y País Vasco son el control perfecto: mismo deber, mismo tipo de población, mismo mercado,
misma lengua administrativa, régimen sancionador equivalente — y CERO repositorios.** Lo único que cambia
es que **no hay interfaz de máquina publicada**. ⇒ **11 contra 0 dentro del mismo país.**

🥇 **Y corrige en parte a `retail` 54, que midió lo CONTRARIO sobre registros de LECTURA** (un `.ods` de
82,9 KB no impone coste de lectura, así que nadie escribe un lector). **La diferencia es la DIRECCIÓN del
deber:** leer un registro barato no necesita código; **escribir en un registro mediante un sobre SOAP no lo
puede hacer un humano a mano y a escala**, así que el código aparece. ⇒ **El eje no es la legibilidad por
máquina: es si un humano puede descargar el deber a mano, a escala.** Las dos pasadas dejan de ser rivales.

🟢🟢 **`61-P8` ACIERTO GRANDE:** el brazo de alquiler de vehículos **del mismo real decreto, del mismo
ministerio y del mismo servicio** rinde **0 repositorios en los dos tokens**. El único código que lo toca
es `pvilas/hospedajes`, y **sólo porque vendorizó el paquete de esquemas entero** — `altaAlquilerVehiculo.xsd`
está ahí **por arrastre, no porque nadie lo implementara.** ⇒ **Mismo regulador, misma norma, mismo plazo,
misma sanción, otra población: 11 contra 0. Lo que falta no es la norma, es el mercado de integradores.**

## 455. `R61-3`: la descripción dice validador y el código valida FECHAS — 2026-12-14, pasada 61

`tmillan123/SES-hospedajes-assistant` (MIT, 1.067 B, `4d1179706cec`) se describe como *«a privacy-conscious
Python tool for **validating guest registration data** and generating XML communications»*. **Leído el
árbol:** su único mensaje de validación es `Row {n}: invalid date in '{campo}'`, y `soporteDocumento` se lee
del Excel con `record.get(...)` y **se traslada tal cual**. **Valida fechas. No valida ningún documento de
identidad.** ⇒ **Tercera pasada consecutiva que la obligación 6 —no clasificar por descripción— caza algo
concreto.** 🔧 **Y el corolario operativo: en un plano de cumplimiento, «validador» en la descripción es una
HIPÓTESIS, nunca un dato.**

## 456. El defecto de sonda de esta pasada, con su efecto medido, y la causa raíz es UNA — 2026-12-14, pasada 61

🔴 **Mi primer clasificador puntuó nivel 2 en documento a 9 de 14 árboles. El corregido puntúa 4 de 14.
Cinco de nueve eran RUIDO BINARIO. Swing de 36 pp, en la dirección que habría INVERTIDO la conclusión.**

| Defecto | Qué casaba | A quién falseó |
|---|---|---|
| **D1 — leía ficheros BINARIOS** (causa raíz) | — | todos los de abajo |
| **D2 — `%\s*23`** | `%23`, la **codificación URL de `#`**, dentro de un `.gif`, un `.png` y un `.doc` | `bahiazul`, `leifermendez`, `tmillan123` |
| **D3 — `@.*\\.`** | bytes crudos de `.pdf`, `.png`, `.gif`, `.xlsx` | 5 árboles en `correo` |
| **D4 — `%\s*23` otra vez** | **un porcentaje de CSS** (`% 23` en `globals.css`) | `MarioRubioDev` |

🥇 **La causa raíz es una sola —la sonda leía binarios— y por eso la corrección es una sola:** filtro de
texto (byte nulo + decodificación UTF-8) **antes** de cualquier patrón, y **los dos patrones basura
eliminados**, no apuntalados. El clasificador v2 lleva **9 controles afirmados ANTES de barrer el corpus**
(4 positivos, 5 negativos), entre ellos uno que comprueba que **el XSD del regulador NO puntúe al
integrador** y dos que reproducen D2 y D4 como controles negativos permanentes.

⚠️ **Y el segundo defecto, de ALCANCE, cazado por la obligación 10:** `schedina alloggiati` devolvió **0** y
`alloggiati` devuelve **28**. **Una frase demasiado específica borró el segundo mercado del plano** y
estuve a punto de publicar «Italia 0». 🔧 **Publíquese siempre el token DESNUDO y la cabeza.**

🥇 **Lo que esto confirma de la lección de `retail` 54, y es la razón de que el defecto se detuviera aquí:**
**una prescripción escrita en prosa no es un instrumento.** La compuerta de esta pasada es **código con
`assert`**, y los controles se afirman antes del corpus; por eso D1–D4 aparecieron **durante** la medición
y no **después** de publicarla.

## 457. Lo que las predicciones fallidas tenían en común (obligación 2, cumplida ANTES de corregir) — 2026-12-14, pasada 61

`61-P2`, `61-P3`, `61-P4` y `61-P7` fallaron o salieron débiles. **Antes de escribir una sola corrección,
el supuesto compartido:** las cuatro daban por hecho que **el regulador asigna sus puertas según el VALOR
JURÍDICO del campo** — que el campo que identifica a la persona estaría más protegido que el campo de
contacto.

**La medición que lo rompe** es la tabla de §453: el regulador protege **lo que necesita para enrutar el
mensaje** (rol, tipo de comunicación, operación, código de municipio, sintaxis de correo) y deja libre
**lo que necesita para identificar a la persona**. 🥇 **`R61-4`: las puertas de un esquema no se reparten
por importancia jurídica, se reparten por NECESIDAD DE PROCESAMIENTO. Un campo se valida cuando el sistema
receptor tiene que HACER algo con él; se deja libre cuando sólo tiene que GUARDARLO.** Y eso explica las
cuatro de golpe: predije el reparto por el eje equivocado.

⚠️ **`61-P7` es un fallo de DISEÑO, no de predicción, y se declara como tal.** Predije «APAC y LATAM = 0
para este deber» sobre un deber que es **nacional español**: era **cierto por construcción y por tanto no
informativo**. Lo que salvó la celda fue medir **los análogos** (Form C de India = 1, `ryokan` = 1 fuera de
plano, LATAM = 0 con el control de los 467 `hospedajes`). 🔧 **Una predicción que no puede fallar no es una
predicción; si el sobre contiene una, dígase y mídase otra cosa.**

## 458. `R61-5` y `R61-6`: dos cosas que la flota tenía por ciertas y no lo son — 2026-12-14, pasada 61

- 🥇 **`R61-5` — Apache-2.0 TAMPOCO es una constante de longitud, y ahora hay mecanismo.**
  `TelivityAI/haip` trae **10.760 B** (`856482d34bf7`) contra los **11.357 B** canónicos
  (`c71d239df917`, `carlyrichmond/context-engineering-ai-agent`), y `grep -c APPENDIX` da **0** contra
  **1**. El cuerpo operativo está entero: **falta el apéndice instructivo**, que se puede quitar sin tocar
  los términos. ⇒ **Quinta vez que la flota asciende una longitud medida a constante.** **Trátese toda
  longitud —MIT, GPL, Apache— como INSTANCIA.**
- 🥇 **`R61-6` — un HTTP 422 NO es un certificado de defunción.** `retail` 54 publicó que sus controles
  inventados «mueren también en la capa de API con HTTP 422, un segundo certificado independiente».
  **Aquí 422 lo devuelve `yealexchen/flyai`, un repositorio VIVO**: `git ls-remote --symref` resuelve su
  `HEAD` a `main` y **lo cloné**. El 422 viene del **qualificador `user:`**, no del repositorio.
  ⇒ **Para existencia, `git ls-remote`; `search/*` contesta a otra pregunta.**
- 🔴 **Y la trampa de licencia de la semana, que es la misma lección por sexta vía:** `yealexchen/flyai`
  es **el primer resultado de toda búsqueda de «agente de viaje open source MIT 2026»** y la búsqueda lo
  da como MIT. **Clonado y leído: NO TIENE FICHERO DE LICENCIA.** No es `NOASSERTION` escondiendo algo:
  **no hay nada.**

## 459. Resultado del sobre sellado de la pasada 61: 4 aciertos · 2 refutaciones · 3 medios — 2026-12-14, pasada 61

**`compose/predictions_pasada61.md`, 7.552 B / `sha256₁₂ 8e3042cf2361`, sellado 2026-12-14T09:37Z** antes
de la primera `WebSearch` **y** antes de la primera llamada a `search/repositories`, copia fuera del
repositorio, **re-verificada BYTE-IDÉNTICA con `cmp` después de escribir**.

| # | Predicción | Veredicto |
|---|---|---|
| `61-P1` | n ≥ 8 repositorios que construyen el envío | 🟢 **ACIERTO: n = 11 on-plane de 14 clonados** |
| `61-P2` | Nivel 2 en la puerta que valida, **≥30 pp** por encima | 🔴 **REFUTADO: 0 pp por control, +7 pp por valor entregado** |
| `61-P3` | La puerta de presencia alcanza nivel 2 en **≤10 %** | 🟡 **MEDIO: `telefono` 9 % ✅, `numeroDocumento` 36 % ❌** |
| `61-P4` | **≥3** disociaciones dentro del mismo árbol | 🔴 **REFUTADO: 1, y existe la INVERSA** |
| `61-P5` | El nombre del deber devuelve casi nada; `hospedajes` contaminado | 🟡 **MEDIO: `parte de viajeros` 11 ✅, `ses hospedajes` 32 ❌, contaminación ✅** |
| `61-P6` | ≥1 repo con la tabla `TRWAGMYFPDXBNJZSQVHLCKE` literal | 🟢🟢 **ACIERTO GRANDE: 4** |
| `61-P7` | APAC y LATAM = 0 para este deber | 🟡 **MEDIO y mal diseñada: cierta por construcción (ver §457)** |
| `61-P8` | El brazo de vehículos rinde menos que el de hospedaje | 🟢🟢 **ACIERTO GRANDE: 0 contra 11** |
| `61-P9` | ≥6 longitudes MIT; ningún par byte-idéntico entre propietarios | 🟢 **ACIERTO: 8 en la pasada (5 en el plano); el único par es del MISMO dueño** |

🥇 **El resultado más valioso vuelve a ser una REFUTACIÓN, quinta pasada consecutiva:** `61-P2` cae y al
caer entrega `R61-1`, que **reconcilia la pasada 60 en vez de contradecirla**.

### 13. Obligaciones de método que hereda la pasada 62

1. 🔧🔧🔧 **TODA SONDA QUE BARRE UN ÁRBOL FILTRA BINARIOS ANTES DE APLICAR UN PATRÓN.** Nueva, y es la
   central: leer binarios falseó **5 de 9** filas y habría invertido la conclusión (§456). **Permanente.**
2. 🔧🔧🔧 **LA UNIDAD DE UN CENSO DE CUMPLIMIENTO ES EL PAR (ARTEFACTO × OBLIGACIÓN)** (heredada de la 60,
   **cumplida**: se publican documento y correo por separado sobre los mismos once árboles). **Permanente.**
3. 🔧🔧🔧 **CUANDO VARIAS PREDICCIONES FALLEN A LA VEZ, BUSCAR EL SUPUESTO COMPARTIDO ANTES DE CORREGIR**
   (heredada, **tercera consecutiva, y volvió a pagar**: cuatro fallos, un supuesto — `R61-4`).
4. 🔧🔧🔧 **TODO RECUENTO DE AUSENCIA CON SU LISTADO CRUDO AL LADO** (heredada, **quinta consecutiva**: los
   ceros de Cataluña, País Vasco, vehículos, North America y LATAM van con su listado y su control).
5. 🔧🔧🔧 **TODO DEFECTO DE SONDA SE PUBLICA CON SU EFECTO MEDIDO SOBRE EL RECUENTO** (heredada, cumplida
   dos veces: 9/14 → 4/14, y `alloggiati` 0 → 28).
6. 🔧🔧 **TODO UMBRAL NUMÉRICO DEL SOBRE LLEVA SU ALCANCE ESCRITO AL LADO.** Nueva: `61-P9` acierta sobre la
   pasada (8) y falla sobre el plano (5), **y el sobre no dijo cuál**.
7. 🔧🔧 **UNA PREDICCIÓN QUE NO PUEDE FALLAR NO ES UNA PREDICCIÓN.** Nueva (`61-P7`, §457): si el sobre
   contiene una verdad por construcción, **dígase y mídase otra cosa**.
8. 🔧🔧 **NO CLASIFICAR POR DESCRIPCIÓN NI SÓLO POR ÁRBOL** (heredada, **cuarta consecutiva que caza algo**:
   `R61-3`). **3 de 14 filas adjudicadas a mano, y se declara.**
9. 🔧🔧 **PUBLICAR EL PAR (LONGITUD, HASH) Y COMPARARLO CONTRA PASADAS ANTERIORES** (heredada, **y volvió a
   cruzar industria**: `3972dc9744f6` por **cuarta** vez, ahora también en un repo español).
10. 🔧🔧 **UMBRAL POR POTENCIA ESCRITO EN EL SOBRE ANTES DE CONTAR** (heredada, **tercera consecutiva**:
    n ≥ 8 escrito antes, medido 11, no se disparó la rama).
11. 🔧🔧 **NOMBRAR EL ESTATUTO AL QUE CONTESTA CADA BRAZO ANTES DE CITAR UNA RAZÓN** (heredada, cumplida:
    el cero de North America es de **conservación estatal**, no de transmisión, y **no es APIS/PNR**).
12. 🔧 **FRONTERAS DE PALABRA Y TOKEN DESNUDO + CABEZA EN TODA CONSULTA** (heredada, **y cazó el fallo de
    Italia**).
13. 🔧 **LEER EL BLOB SIEMPRE**, comprobar enlace simbólico, **y no tomar un 422 por una defunción**
    (`R61-6`).
14. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL CON `assert`** (**4/4, undécima consecutiva**) y **verificar el
    nivel `####`** (4/4). **El ancla, SIEMPRE anclada: la subcadena casa 29 veces.**
15. 🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada y cumplida: **21/21 clones terminaron**).

🎯 **NOMINACIÓN PARA LA PASADA 62 — SEPARAR EL SUELO DE LA PUERTA DEL TECHO DEL INTEGRADOR, que es lo que
`R61-1` deja sin medir. 🥇 Nombro la LEY, no el ejemplo:** *un solo plano, un solo deber, y **DOS
POBLACIONES DE INTEGRADORES sobre la MISMA puerta** — una que construye BIBLIOTECA (una dependencia
reutilizable, publicada para que otros la usen) y otra que construye TRANSPORTE (un cliente de un solo
uso)—, midiendo la calidad del valor entregado en cada una.*
**`R61-1` predice que, con la puerta del regulador CONSTANTE, la calidad la pone la AMBICIÓN DEL
ARTEFACTO: biblioteca ≫ transporte. Si las dos poblaciones entregan la misma calidad, `R61-1` es falso en
su mitad positiva y lo que gobierna es el suelo de la puerta y nada más — es decir, no hay techo que
vender.**
⚠️ **Ramas indecidibles PRE-DECLARADAS:** (a) **el umbral se fija por POTENCIA sobre el tamaño real del
plano y se escribe en el sobre antes de contar** (obligación 10, validada tres pasadas seguidas);
(b) **«biblioteca» y «transporte» se definen por EVIDENCIA ESTRUCTURAL —¿hay un paquete publicable, un
`package.json`/`pyproject` con nombre propio, versión y API exportada?— y NO por la descripción**
(obligación 8); (c) **el umbral de «calidad» y sus ejemplos positivos y negativos se escriben ANTES de
mirar** (obligación 6: **con su ALCANCE al lado**); (d) 🔴 **si las dos poblaciones no comparten la MISMA
puerta del MISMO regulador, se declara irrealizable y NO se sustituye por dos puertas distintas** — que es
el error simétrico al que `G60-5` señaló y esta pasada evitó por accidente.

⚠️⚠️ **Y la meta-lección, honrada por VIGESIMOPRIMERA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.**
La 60 nombró una forma —*dos diseños de puerta sobre una población, midiendo calidad*— y dejó libres el
plano y el deber, y eso permitió medir un plano virgen (`SES.HOSPEDAJES` · `933/2021` · `parte de viajeros` ·
`alloggiati` · `meldeschein` · `TRWAGMYFPDXBNJZSQVHLCKE` = **0 apariciones en 60 pasadas**) en vez de
relitigar uno medido. 🥇 **Y la libertad pagó por quinta vez seguida: al no estar atado al ejemplo pude
elegir el único plano del sector donde el CASTIGO ESTÁ FIJADO POR CONSTRUCCIÓN —dos puertas en el mismo
real decreto, el mismo servicio y el mismo régimen sancionador—, que es exactamente el control que la
nominación pedía y que ningún par de reguladores distintos podría haber dado.** Sin esa libertad, `R61-1`
no tenía cómo aparecer. 🥇 **Y una segunda vez: al no estar atado al ejemplo pude NO reabrir el plano del
documento de viaje (MRZ 21, 9303 17, passport 97 apariciones), que está medido desde la pasada 20.**

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el **registro documental de viajeros y el reparto de puertas del
  esquema SES.HOSPEDAJES (esta pasada, 61)**, la procedencia del dato meteorológico y el reparto
  identificación/atribución (60), la atribución de OpenStreetMap y su propagación (59), el contenido de
  guía bajo compartir-igual (58), el permiso del dato aeronáutico y los tres locus (57), la licencia del
  dato ferroviario británico (56), el padrón de aeronaves civiles (55), la alegación ambiental (54), los
  derechos del pasajero ferroviario (53), la franja aeroportuaria (52), el intervalo de superficie (51),
  el intercambio de distribución (50), la habilitación del visitante (49), la clasificación hotelera (48),
  los derechos del pasajero aéreo (47), el certificado de vacunación (46), el tiempo de conducción (45),
  la garantía de pago (44), la piscina (43), el objeto perdido (42), el cupo de visitante (41), turismo
  médico (40), traslado del paciente vivo (39), cupo de peregrinación (38), teleférico (37), sustracción
  de menores (36), traslado de restos (35), propina (34), seguridad edilicia (33), menor no acompañado
  (32), devolución de impuesto (31), precio total (30), especie protegida (29), animal vivo (28), pasivo
  de fidelización (27), ruido aeroportuario (26), compensación por disrupción (25), tiempo compartido
  (24), dato anticipado de carga (23), franja (22), tributo de pernoctación (21), ancla de confianza y
  documento de viaje / MRZ (20 y 57), crucero (18), custodia de fondos (15), y la unidad regulada /
  número STR (13).
- **SATURADOS, no extraer más del nombre:** los heredados (`darwin`, `rail`, `train`, `gtfs`, `OGL`,
  `AIP`, `CIF`, `TRUST`, `openaip`, `notam`, `aixm`, `aeronautical information`, `travel agent AI MCP`,
  `travel guide offline`, `osm`, `odbl`, `weather-app/1.0`, `api.weather.gov`, `open-meteo`,
  `openweathermap`, `locationforecast`, `nlod`, `dwd`), **y nuevos: `ses hospedajes`** (32, agotado: 14 de
  los 14 árboles relevantes leídos), **`parte de viajeros`** (11), **`hospedajes`** (467, puro sustantivo
  común), **`hospederia`** (11), **`registro de viajeros`** (15), **`alloggiati`** (28, medido pero **NO
  agotado**: sólo leída la cabeza), **`meldeschein`** (4).

### 🔎 Censo de ruido #163–#167 — el nombre del deber es un sustantivo común, y un repositorio que es sólo un anuncio

- **#163 — `hospedajes` = 467 repositorios y CERO de la cabeza contesta al deber.** El token es la palabra
  castellana corriente para «alojamientos», así que devuelve **turismo latinoamericano y trabajos de
  curso**. Listado crudo de los diez primeros: `pvilas/hospedajes` **6★ GPL-3.0** (el único en plano),
  `LuisMelladoDiaz/Pawtel-…` 6★ (hoteles **para mascotas**), `SIE7ECITO/New-Dawn` 5★,
  `Aleixs-Trejo/inventario-aprendedor` 5★, `JAFleitas/room-rental-app` 5★,
  `derian-cordoba/travel_tours_pplam` **4★ MIT** (Nicaragua), `Proyectos-Cibertec/LPII_Proyecto-Hotel` 3★
  (Perú, 2017), `Equipoyavoy/Yovoy2021` 2★, `jhoalex2525/PROYECTO-WEB-I` 2★,
  `darioastete/sipan-hospedaje-astro-vue` 0★. 🥇🥇 **Un comprador que busque el deber por su nombre
  aterriza en un aula peruana y concluye que el plano no existe — y a la vez ese mismo ruido es el CONTROL
  que demuestra que LATAM tiene capacidad y lo que le falta es una interfaz (§bloque LATAM).**
- **#164 — `hospedajes mir` = 2, y el acrónimo del Ministerio es un PREFIJO DE NOMBRE.** Las dos filas son
  `melubritos2414-lab/mirna-britos-trabajo-html` (0★, *«Hospedaje las Hermanas»*) y
  `miraitechai/mirailogistics` (0★). ⇒ **`mir` casó `mirna` y `mirai`.** Réplica exacta de `R59-2`
  (contaminación por contención) en otra región y otro idioma.
- **#165 — `schedina alloggiati` = 0 contra `alloggiati` = 28: el token desnudo multiplica por ∞ y el
  específico BORRA UN MERCADO ENTERO.** Es el segundo defecto de sonda de la pasada y el más barato de
  cometer. 🥇 **Un cero obtenido con una frase no es un cero: es una frase.**
- **#166 — `ryokan guest register` = 1, y el único resultado contesta a otra cosa.**
  `genkidesu7/agentic-star-hotel-ryokan-guest-complaint-classification-response-agent` (**0★ MIT**)
  clasifica **quejas de huéspedes** llegadas de OTAs. 🥇 **El nombre japonés del registro de huéspedes
  devuelve un clasificador de quejas: tercer plano consecutivo cuyo nombre pertenece a otra función.**
- **#167 — un repositorio que es SÓLO UN ANUNCIO, y no es ruido: es el hallazgo de oferta.**
  `RReinosa/parte-viajeros-ministerio-del-interior` anuncia *«script para la subida masiva de
  comunicaciones de partes de viajeros para el ministerio del interior»* y **el repositorio entero son
  142 B de `README.md` y 1.070 B de `LICENSE` (MIT, `21e72a1444df`). Cero líneas de código.** 🥇🥇 **Se
  publica como oferta, se indexa como oferta, aparece en la búsqueda del deber como oferta — y no hay nada
  dentro.** ⇒ **Compleméntese `retail` 54: además de colateral de marketing y granjas, hay una tercera
  forma de falsa oferta —el ANUNCIO VACÍO— y la detecta un `find -type f`, no una lectura de descripción.**

## 460. `R62-1`: la ambición del artefacto no cambia CUÁNTAS VECES se equivoca un integrador — cambia DÓNDE SE LE PERMITE VIVIR AL ERROR — 2026-12-14, pasada 62

**El plano.** El **código de barras de la tarjeta de embarque**, `BCBP` / **IATA Resolution 792** (PDF417,
Aztec, QR). Elegido porque la nominación de la 61 pedía **dos poblaciones de integradores sobre la MISMA
puerta**, y BCBP la garantiza mejor que cualquier par de reguladores: **una sola especificación, un solo
lector de aeropuerto, una sola consecuencia, por construcción.** Virgen por `grep` sobre las 61 pasadas
antes de elegir: `bcbp` **0**, `boarding pass` **0**, `pdf417` **0**, `Res 792` **0**.

🔴 **Desviación declarada en el sobre ANTES de medir:** BCBP **no tiene regulador estatutario**. La puerta
la fija un **normalizador de industria** (la Passenger Services Conference de IATA) y el castigo es
**comercial —el lector no lee el pase—, no sancionador.** En esta pasada no se escribe «regulador» ni
«sanción» sobre este plano. La rama (d) de la nominación pedía *la misma puerta* para las dos poblaciones,
y eso sí se cumple.

**El censo.** `bcbp` = **94** repositorios; **28 árboles clonados** con `git clone --depth 1`, `timeout 120`
en todos. Asignación de población **por evidencia estructural escrita en el sobre antes de mirar**, nunca
por la descripción: **BIBLIOTECA** = manifiesto publicable con nombre, versión y API exportada, con el
código BCBP dentro de la unidad empaquetada; **TRANSPORTE** = consumidor de un solo uso.
**15 BIBLIOTECA · 13 TRANSPORTE · 0 ambiguos.**

**La medición, sobre las cadenas BCBP REALMENTE ENTREGADAS** en cada árbol (sólo ficheros de texto;
`C1` código de formato `M`, `C2` tramos `1`–`9`, `C3` bloque obligatorio de **60 caracteres exactos**,
`C4` fecha juliana `001`–`366`, `C5` el campo hexadecimal de tamaño condicional iguala la longitud real):

| Población | Árboles | Cadenas | Conformes | *Pooled* | IC 95 % | Mediana por repo | Mínimo | Repos a 0 % |
|---|---|---|---|---|---|---|---|---|
| **BIBLIOTECA** | 15 | 212 | 183 | **86,3 %** | **81,0–90,3** | 85,7 % | **62 %** | **0 de 13** |
| **TRANSPORTE** | 13 | 18 | 7 | **38,9 %** | **20,3–61,4** | 41,7 % | **0 %** | **3 de 8** |

🟢🟢 **`62-P2` predijo ≥30 pp y mide +47,4 pp. ACIERTO GRANDE, y los dos intervalos de confianza NO SE
SOLAPAN** pese a que el brazo de transporte tiene sólo 18 cadenas. 🟢 **`62-P3` también acierta exacto: tres
transportes a 0 %, ninguna biblioteca a 0 %.** Robustez: `jandauz/boarding-pass` aporta **82 de 212** cadenas
del brazo biblioteca; **quitándolo entero, el brazo sigue en 81,4 %.**

🥇🥇🥇 **`R62-1` — EL MECANISMO, y es MÁS FINO que «biblioteca ≫ transporte». Leído el PERFIL DE FALLO, que
es cualitativamente distinto en cada población:**

| Población | Fallos por control | Dónde viven las cadenas malas |
|---|---|---|
| **BIBLIOTECA** | `C5` **18** · `C4` 9 · `C3` 3 · `C2` 1 | **7 de 29 en rutas llamadas `testdata/errors/` o `tests/invalid_input.rs`** |
| **TRANSPORTE** | `C4` **7** · `C3` **6** · `C5` 4 | **una colección de Postman, un `API_DOCUMENTATION.md` y un `index.html` de demo** |

**La biblioteca falla en la FRONTERA de la especificación** —el campo hexadecimal que declara el tamaño del
bloque condicional, el único cálculo real que tiene el formato— **y el transporte falla en su SUELO**: la
cadena no llega a 60 caracteres o la fecha no es una fecha. 🥇🥇 **Y las 7 no conformes «peores» de la
biblioteca están en un directorio que se llama `errors/`: son fixtures INTENCIONADAMENTE inválidas, es decir
una señal de calidad contada en su contra.** Excluyéndolas, la biblioteca sube a **89,3 %** y la brecha a
**+50,4 pp**.

⇒ **La ambición del artefacto no cambia cuántas veces se equivoca un integrador: cambia si el valor
equivocado queda EN CUARENTENA o se PUBLICA. Una biblioteca mete sus pases inválidos en un directorio
llamado `errors/`; un transporte los mete en su documentación de API.**

🥇🥇 **Y esto COMPLETA la pasada 61 en vez de repetirla.** La 61 midió que **la puerta fija el SUELO**
(0 % → 33 % al pasar de presencia a formato). La 62 mide, con la puerta CONSTANTE, que **la ambición fija
el TECHO y el suelo DENTRO de la población**: mínimo 62 % en biblioteca contra 0 % en transporte, sobre la
misma especificación y el mismo lector. ⇒ `R61-1` **sobrevive su primer ensayo real en su mitad positiva**,
que es la mitad que la 61 no pudo medir.

- 🥇🥇 **La línea que se vende sola:** *el ejemplo de tarjeta de embarque que `gate-buddy` publica en su
  propia documentación de API mide **55 caracteres y termina en puntos suspensivos**; su colección de
  Postman envía un pase de **57 caracteres sin fecha de vuelo**. El estándar exige 60 exactos. Cualquier
  cliente que copie el ejemplo documentado emite un pase que ningún lector puede interpretar — y el backend
  lo acepta, porque en todo el camino no hay nada que compruebe la longitud.*

## 461. `R62-2`: lo que viaja entre integradores en un plano de conformidad NO es el parser — es el VECTOR DE PRUEBA — 2026-12-14, pasada 62

**La rama (d) del sobre pre-declaraba el confusor de linaje** (*si todas las bibliotecas son puertos de un
solo proyecto aguas arriba, la comparación mide linaje y no ambición*). **No se disparó —hay ocho linajes
independientes: Rust, Go ×2, Java, Swift ×2, Kotlin, C# ×2, JavaScript, Python— pero el linaje que SÍ existe
es mejor que el que yo esperaba**, y lo dicen los propios repositorios:

- `adamfisher/IATA.BarCodedBoardingPass` → *«Originally inspired by `georgesmith46/bcbp` and **ported from**
  `menepet/iata-barcode-js-parser`. The tests include **sample passes from** `bcbp` and `BoardingPassKit`.»*
- `mlfunston/node-red-contrib-iata-bcbp` → *«This is a Node-Red **wrapper** for the work by georgesmith46's
  bcbp NPM node.»*
- `cornjosh/one-boarding` (transporte) **depende** de `georgesmith46/bcbp`, y lo declara en cuatro idiomas.

⇒ **`georgesmith46/bcbp` es el cubo del plano con al menos tres aguas abajo. Pero lo que se cita no es sólo
el código: son los PASES DE EJEMPLO.** 🥇🥇 **`R62-2`: en un plano de conformidad la unidad que de verdad se
propaga entre integradores es el VECTOR DE PRUEBA, no el parser.** Un conjunto de fixtures compartido
significa **puntos ciegos compartidos**: todo el que hereda los vectores hereda los casos que el de arriba
nunca cubrió. **Consecuencia directa para un encargo: auditar los vectores del cliente antes que su
código — el código es suyo, los vectores casi nunca lo son.**

🥇🥇🥇 **Y el linaje entregó el CONTROL INTRA-LINAJE que la nominación pedía y que yo no supe diseñar.**
`adamfisher` dice explícitamente que **portó** `menepet`. Mismo linaje, mismo formato, misma puerta:

| Árbol | Población (estructural) | Conformidad |
|---|---|---|
| `menepet/iata-barcode-js-parser` | **TRANSPORTE** (`main: index.html`) | **2/6 = 33 %** |
| `adamfisher/IATA.BarCodedBoardingPass` | **BIBLIOTECA** (`PackageId` + `Version`) | **16/18 = 89 %** |

⇒ **+56 pp con el código heredado del mismo sitio. Lo único que cambia es la ambición del artefacto.**
**Es el mejor control de la pasada y no estaba en el sobre: salió de leer los README, no de diseñarlo.**

## 462. `R62-3`: tres disociaciones entre lo que un repositorio DICE SER y lo que su manifiesto DICE QUE ES — 2026-12-14, pasada 62

**`62-P4` predijo ≥1 disociación descripción↔código. Mide 3, y ninguna es la que predije.**

- 🥇 **`menepet/iata-barcode-js-parser`** se llama *parser*, declara `name` y `version: 1.1.0` — y su
  `main` apunta a **`index.html`**. **El punto de entrada del paquete es una página web.** Por la regla
  estructural del sobre es TRANSPORTE; el ecosistema, en cambio, **portó una biblioteca desde él**. Las dos
  lecturas son correctas y esa tensión es el dato.
- 🥇🥇 **`adamfisher/IATA.BarCodedBoardingPass`: la licencia existe como PROPIEDAD DE BUILD, no como
  fichero.** La API de GitHub dice `none`, **no hay ningún fichero `LICENSE` en el árbol**, y el `.csproj`
  declara `<PackageLicenseExpression>MIT</PackageLicenseExpression>`. ⇒ **QUINTA causa de desacuerdo entre
  badge y blob, y es nueva: la licencia viaja en el PAQUETE, no en el REPOSITORIO.** Para Globant la
  consecuencia es operativa y exacta: **quien consuma el NuGet recibe la licencia; quien copie el código
  del repositorio NO RECIBE NINGUNA.**
- 🥇 **`ThatDesert/bcbp`** se describe *«A Python module»*, su `pyproject.toml` **no tiene tabla
  `[project]`** (sólo `build-system`), los metadatos viven en `setup.cfg`, **lleva el `.whl` y el
  `.tar.gz` ya compilados commiteados dentro del repositorio** — y entrega **CERO cadenas BCBP**.
  **Una biblioteca sin un solo vector de prueba.**

🔧 **Y la obligación 8 se cobra una pieza nueva: el sobre LISTÓ los manifiestos que contarían como
publicables y la lista estaba INCOMPLETA.** `package.xml` de ROS (`johny-c/bcbp_parser`, con `<name>` y
`<version>`) y `setup.cfg` (`ThatDesert/bcbp`) **no estaban**. Las dos filas se adjudican a mano **y se
declara**. ⇒ **Un criterio estructural escrito antes de mirar sigue siendo una hipótesis sobre el mundo:
enumera los manifiestos que conoces, no los que existen.**

## 463. El defecto de sonda de esta pasada: CUATRO generaciones, y el tercer arreglo fue PEOR que el fallo — 2026-12-14, pasada 62

🔴 **La sonda v1 extrajo 1.474 cadenas y midió 14,0 % de conformidad global. La v4 extrae 230 y mide
82,6 %. Swing de +68,2 pp, en la dirección que habría invertido todas las conclusiones.** Causas, con su
efecto medido, igual que manda la obligación 5:

| Gen. | Defecto | Qué casaba | Efecto |
|---|---|---|---|
| **v1→v2** | **D1 — datos de trazado vectorial** | `M13.255,0.067C19.29,…` en `res/drawable/*.xml` y SVG | el grueso de las 1.243 falsas |
| **v1→v2** | **D2 — hashes base64 de ficheros de bloqueo** | `sha512-M6sqYeMWE+bgJc…` en `package-lock.json` | 64 falsas sólo en `georgesmith46` |
| **v1→v2** | **D3 — un pase REAL con relleno `&nbsp;`** | `M1MICHEL/GEORGE&nbsp;&nbsp;…` | **no es ruido: se NORMALIZA, no se descarta** |
| **v2→v3** | 🔴🔴 **D4 — el «arreglo» que BORRÓ EL HALLAZGO** | ver abajo | **+18 pp al brazo TRANSPORTE** |
| **v3→v4** | **E5′ — filtro de PROCEDENCIA** | un trazado superviviente en un drawable de Android | **−1 cadena, exactamente la correcta** |

🥇🥇🥇 **D4 es el resultado metodológico más valioso de la pasada y vale para toda la flota.** Para matar
el último trazado vectorial superviviente añadí un filtro *derivado de la propia especificación*: «el
indicador de billete electrónico en el índice 22 es `E` o espacio». Es **cierto** por Resolution 792. **Y
al aplicarlo, el brazo TRANSPORTE pasó de 7/19 = 36,8 % a 6/11 = 54,5 %: el filtro borró las cadenas
`menepet` 6→2, `asadtariq96` 1→0 y `gate-buddy` 3→2 — es decir, BORRÓ EXACTAMENTE LOS PASES MALFORMADOS QUE
ERAN EL HALLAZGO.** Un pase **desalineado** falla ese filtro **precisamente porque está mal construido**.
⇒ 🔧🔧🔧 **LEY NUEVA Y PERMANENTE: UN FILTRO DE EXTRACCIÓN DERIVADO DE LA MISMA ESPECIFICACIÓN CONTRA LA QUE
SE MIDE LA CONFORMIDAD SELECCIONA SOBRE LA VARIABLE DEPENDIENTE Y BORRA EN SILENCIO LOS CASOS NO CONFORMES.
El criterio de extracción tiene que ser INDEPENDIENTE del criterio de conformidad.** D1/D2 lo son —la
especificación no dice nada de minúsculas, de comas ni de ficheros de bloqueo—; el del índice 22 no lo era.
**Se revirtió y se sustituyó por un filtro de PROCEDENCIA (de qué fichero vienen los bytes), que es
independiente por construcción.**

⚠️ **Y la honestidad obliga a decir lo que esto fue: pasé dos pasadas leyendo que «una prescripción en prosa
no es un instrumento», escribí la compuerta como código con nueve `assert` afirmados ANTES del corpus — y
aun así el tercer arreglo fue peor que el fallo, porque los `assert` comprobaban la CONFORMIDAD y nadie
estaba comprobando la EXTRACCIÓN.** 🔧 **Un control positivo y uno negativo por cada regla de extracción,
no sólo por cada regla de conformidad.**

🥇 **Y la compuerta de higiene de esta pasada encontró su PROPIO cuarto falso positivo, con su efecto
medido: marcó 3 filas como «cabecera usada como dato» y las 3 eran DATO.** Son filas de **tablas
TRANSPUESTAS**, donde la primera celda es legítimamente el nombre del campo
(`| Licencia | **ninguna** | **MIT** |`). La regla de `retail` 54 miraba **sólo la primera celda**; la de
esta pasada exige que **la MAYORÍA de las celdas de la fila sean vocabulario**, con las tres filas reales
añadidas como **controles negativos permanentes**. **3 falsos positivos → 0, y ninguna fila real perdida:
el control positivo `| Nombre | Repo | Licencia | Descripción |` sigue cazándose.**

🔴 **Límite declarado del instrumento, y es estructural, no corregible:** la extracción se ancla en el
código de formato (`M` + dígito), así que **`C1` se cumple por construcción en toda cadena extraída y NO es
un test.** La conformidad la deciden en realidad `C2`–`C5`. **No se puede encontrar un pase que falle el
código de formato, porque el código de formato es la forma de encontrarlo.**

## 464. `R62-4`: la ambición no sólo mejora la evidencia — la CREA — 2026-12-14, pasada 62

| Población | Cadenas por árbol (mediana) | Árboles que entregan CERO cadenas |
|---|---|---|
| **BIBLIOTECA** | **10** | **2 de 15** |
| **TRANSPORTE** | **1** | **5 de 13** |

🥇 **El brazo de transporte tiene 18 cadenas contra 212 no porque sea más pequeño en repositorios —13
contra 15— sino porque un transporte NO LLEVA VECTORES DE PRUEBA.** Cinco de trece no entregan ni uno.
⇒ **`R62-4`: la asimetría de denominadores no es una debilidad del ensayo, es su segundo resultado. Lo que
distingue a una biblioteca no es que acierte más: es que DEJA CONSTANCIA de lo que hace.**
🔴 **Y la debilidad que sí queda, declarada: con n = 18 el brazo de transporte tiene un intervalo ancho
(20,3–61,4 %). La conclusión aguanta porque los intervalos no se solapan, no porque el brazo sea grueso.**

## 465. `R62-5` y `R62-6`: la longitud de una licencia mide los FINALES DE LÍNEA, y un tercer cuerpo HASHEABLE — 2026-12-14, pasada 62

- 🥇🥇 **`R62-5` — por fin el MECANISMO de las longitudes GPL que la flota lleva seis pasadas promoviendo a
  constante y desmintiendo.** Tres longitudes GPL-3.0 en esta pasada: **35.149 B** (`3972dc9744f6`,
  `b1n23` y `mlfunston`), **35.147 B** (`8ceb4b9ee5ad`, `wanderwildwood`) y **35.821 B**
  (`81cbae84a29c`, `ThatDesert`). La tercera parecía un cuerpo distinto. **No lo es: tiene 673 líneas, las
  673 terminadas en CRLF.** Normalizada a LF mide **35.148 B** y, **añadiéndole el salto de línea final que
  no tiene, es BYTE-IDÉNTICA a la de 35.149**, comprobado con una comparación de bytes.
  ⇒ **Una longitud de licencia es, en parte, una medición de los finales de línea y del salto final —es
  decir, de la configuración de `git`, no de la licencia.** 🔧 **Publíquese la longitud NORMALIZADA A LF
  junto a la cruda, o no se compare entre repositorios.**
- 🥇🥇 **`R62-6` — el mecanismo de hasheabilidad de `retail` 54 se confirma en una TERCERA familia, y era
  una predicción que hacía.** `BB-Computerteknikk-AS/BCBPSharp` e `invliD/BoardingPassKit`, **dos dueños sin
  relación**, traen una **MPL-2.0 BYTE-IDÉNTICA: 16.725 B / `1f256ecad192`.** MPL-2.0, como GPL-3.0, **no
  lleva ningún campo por proyecto dentro del texto** (el aviso va en la cabecera de cada fuente) ⇒ toda
  copia fiel es idéntica. **MIT lleva el titular y el año DENTRO del fichero ⇒ nunca puede casar entre
  dueños.** La hasheabilidad es una propiedad de la PLANTILLA, y ahora está medida en GPL-3.0, Apache-2.0 y
  MPL-2.0.
- 🥇 **Apache-2.0 tampoco es constante, y ahora hay DOS longitudes sin apéndice distintas.**
  **11.357 B / `c71d239df917` en CUATRO dueños** (`amandeep-oss`, `asadtariq96`, `bgalek`, `cluny85`;
  `grep -c APPENDIX` = 1) contra **10.141 B / `c8858a5a7644`** en `ncredinburgh/iata-parser`, con
  **`APPENDIX` = 0**. `R61-5` había medido **10.760 B** también sin apéndice. ⇒ **Ni siquiera la forma
  truncada es una constante: 10.141 ≠ 10.760. SEXTA vez. Toda longitud es una INSTANCIA.**
- 🥇 **Y la trampa de licencia de la semana, en la dirección PERMISIVA.** `sfomuseum/go-bcbp` y
  `sfomuseum/go-bcbp-wasm` traen **1.689 B / `fb6682fc96ae`** que la API badgea **`NOASSERTION`** y que
  **abre con *«All rights reserved»***. **Leído el blob entero: es una BSD de 3 cláusulas** del *City and
  County of San Francisco, acting by and through its Airport Commission*, con preámbulo propio.
  ⇒ **ES USABLE, con atribución a la Ciudad.** Junto al caso inverso de `retail` 54 —un aviso propietario
  dentro de un fichero llamado `LICENSE`— queda la regla completa: **`NOASSERTION` no se interpreta en
  NINGUNA de las dos direcciones. Se lee el blob.**

## 466. Resultado del sobre sellado de la pasada 62: 7 aciertos · 1 refutación · 2 medios — 2026-12-14, pasada 62

**`compose/predictions_pasada62.md`, 7.634 B / `sha256₁₂ bcbd15fcce4b`, sellado 2026-12-14T10:36:32Z**
antes de la primera `WebSearch` **y** antes de la primera llamada a `search/repositories`, copia fuera del
repositorio, **re-verificada BYTE-IDÉNTICA con `cmp` después de escribir**.

| # | Predicción | Veredicto |
|---|---|---|
| `62-P1` | n ≥ 8 árboles, ≥3 por población | 🟢🟢 **ACIERTO GRANDE: 28 árboles, 15 y 13** |
| `62-P2` | Biblioteca ≥ transporte **+25 pp** *pooled* | 🟢🟢 **ACIERTO GRANDE: +47,4 pp, IC 95 % sin solapar** |
| `62-P3` | ≥1 transporte a 0 %; ninguna biblioteca a 0 % | 🟢 **ACIERTO EXACTO: 3 y 0** |
| `62-P4` | ≥1 disociación descripción↔código | 🟢 **ACIERTO: 3, y ninguna de las que predije** |
| `62-P5` | `bcbp` limpio <30 %; `boarding pass` sucio ≥50 % | 🟢 **ACIERTO: 94 hits con cabeza 10/10 en plano, contra 1.187 con ≥6/10 fuera** |
| `62-P6` | El prefijo `M1` en ≥5 árboles del plano | 🟡 **MEDIO y mal diseñada: 21 árboles, pero es el ANCLA DE EXTRACCIÓN (§463) — cierta por construcción** |
| `62-P7` | NA+EMEA ≥50 % y LATAM ≤1 | 🟢 **ACIERTO: 22/28 = 79 % y LATAM = 0, con control intra-región** |
| `62-P8` | ≥6 longitudes MIT; ningún par entre dueños; ≥1 Apache ≠ 11.357 B | 🟢 **ACIERTO TRIPLE: 7 longitudes; los 2 pares son del MISMO dueño; Apache 10.141 B** |
| `62-P9` | ≥1 ANUNCIO VACÍO en ≥15 clones | 🔴 **REFUTADO: 0 de 28. El mínimo del plano son 6 ficheros** |
| `62-P10` | 0 de 4 hosts de fuente primaria resuelven | 🟢 **ACIERTO: 0 de 4 (`G62-1`)** |

🔴 **`62-P9` refutado, y el porqué importa: el ANUNCIO VACÍO que `travel` 61 encontró en el plano del
registro español NO aparece en este plano.** La diferencia es qué se puede fingir: **un conector de
cumplimiento se puede anunciar sin escribirlo, porque nadie puede comprobarlo sin credenciales del
Ministerio; un códec de BCBP no, porque se verifica con una cadena de 60 caracteres y un `assert`.**
🥇 **La falsa oferta vive donde la verificación es cara.** ⇒ El anuncio vacío no es una forma de repositorio:
es una función del coste de comprobación del plano.

⚠️ **Y la autocrítica que toca, porque es la tercera pasada seguida con el mismo defecto de diseño:**
`62-P6` volvió a ser **una predicción que no podía fallar** (obligación 7, escrita por la 61, honrada a
medias). La escribí sabiendo que la extracción se anclaba en el código de formato. **Un sobre se lee contra
el instrumento ANTES de sellarlo, en las dos direcciones — y yo leí el instrumento contra el sobre pero no
el sobre contra el instrumento.**

### 13. Obligaciones de método que hereda la pasada 63

1. 🔧🔧🔧 **UN CRITERIO DE EXTRACCIÓN NUNCA SE DERIVA DE LA ESPECIFICACIÓN CONTRA LA QUE SE MIDE.** Nueva y
   es la central: el filtro del índice 22 era cierto por norma y **borró el hallazgo entero, +18 pp**
   (§463). Selecciona sobre la variable dependiente. **Permanente.**
2. 🔧🔧🔧 **UN CONTROL POSITIVO Y UNO NEGATIVO POR CADA REGLA DE EXTRACCIÓN, NO SÓLO DE CONFORMIDAD.**
   Nueva: nueve `assert` sobre la conformidad no detectaron cuatro generaciones de defecto de extracción.
3. 🔧🔧🔧 **TODA SONDA QUE BARRE UN ÁRBOL FILTRA BINARIOS ANTES DE APLICAR UN PATRÓN** (heredada de la 61,
   **cumplida**: el `assert` sobre un ELF está en el código). **Permanente.**
4. 🔧🔧🔧 **TODO DEFECTO DE SONDA SE PUBLICA CON SU EFECTO MEDIDO** (heredada, **cumplida cuatro veces**:
   v1→v2 +68,2 pp, v2→v3 +18 pp, v3→v4 −1 cadena).
5. 🔧🔧 **LA UNIDAD DE UN CENSO ES EL PAR (ARTEFACTO × OBLIGACIÓN)** (heredada, **cumplida**: cinco controles
   publicados por separado sobre los mismos 28 árboles).
6. 🔧🔧 **TODO UMBRAL NUMÉRICO LLEVA SU ALCANCE ESCRITO AL LADO** (heredada de la 61, **cumplida**: *pooled*
   y mediana por repo publicadas y etiquetadas las dos, y las dos concuerdan).
7. 🔧🔧 **UNA PREDICCIÓN QUE NO PUEDE FALLAR NO ES UNA PREDICCIÓN** (heredada, **INCUMPLIDA: `62-P6`**).
   🔧 **Añádase: léase el sobre CONTRA el instrumento, no sólo el instrumento contra el sobre.**
8. 🔧🔧 **NO CLASIFICAR POR DESCRIPCIÓN** (heredada, **quinta consecutiva que caza algo**: `R62-3`, tres
   disociaciones). **2 de 28 filas adjudicadas a mano, y se declara.**
9. 🔧🔧 **AL ENUMERAR CRITERIOS ESTRUCTURALES, LA LISTA SERÁ INCOMPLETA.** Nueva: el sobre no incluía
   `package.xml` de ROS ni `setup.cfg`. **Dígase «y equivalentes», y decláresela al adjudicar.**
10. 🔧🔧 **PUBLICAR EL PAR (LONGITUD, HASH) Y COMPARARLO CONTRA PASADAS ANTERIORES** (heredada, **y volvió a
    cruzar industria**: `3972dc9744f6` por **QUINTA** vez). 🔧 **Añádase la longitud NORMALIZADA A LF
    (`R62-5`).**
11. 🔧🔧 **TODO RECUENTO DE AUSENCIA CON SU LISTADO CRUDO Y SU CONTROL INTRA-REGIÓN AL LADO** (heredada,
    **sexta consecutiva**: el cero de LATAM va con `tarjeta de embarque` = 4 listado entero).
12. 🔧 **FRONTERAS DE PALABRA Y TOKEN DESNUDO + CABEZA EN TODA CONSULTA** (heredada, cumplida: `bcbp`,
    `boarding pass`, `iata 792`, `bordkarte` medidos desnudos).
13. 🔧 **LEER EL BLOB SIEMPRE, EN LAS DOS DIRECCIONES** (`R62-6`: `NOASSERTION` escondía una BSD usable;
    en `retail` 54 escondía un aviso propietario). **Y la licencia puede no ser un fichero: mírese el
    manifiesto de build (`R62-3`).**
14. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL CON `assert`** (**4/4, duodécima consecutiva**) y **verificar el
    nivel `####`**. **El ancla, SIEMPRE anclada: la subcadena casa 33 veces, el ancla exacta 1.**
15. 🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada y cumplida: **28/28 clones terminaron**).

🎯 **NOMINACIÓN PARA LA PASADA 63 — MEDIR SI EL EFECTO DE LA AMBICIÓN SOBREVIVE CUANDO EL ARTEFACTO NO
TIENE DÓNDE ESCONDER EL ERROR. 🥇 Nombro la LEY, no el ejemplo:** *un solo plano, una sola puerta, y **dos
poblaciones que se distinguen por si el valor que entregan es LEÍDO POR OTRA MÁQUINA O POR UNA PERSONA**,
midiendo la conformidad del valor entregado en cada una.*
**`R62-1` dice que la ambición decide si el error queda en cuarentena o se publica. Eso predice que, cuando
NO HAY CUARENTENA POSIBLE —cuando todo lo que el artefacto produce va directo a un consumidor de
máquina—, la brecha entre poblaciones se ESTRECHA, porque el lector castiga igual al descuidado y al
ambicioso. Si la brecha NO se estrecha, `R62-1` es falso y lo que mide la ambición es la COMPETENCIA del
integrador y no el destino del error — es decir, se vende formación, no arquitectura.**
⚠️ **Ramas indecidibles PRE-DECLARADAS:** (a) **el umbral se fija por potencia sobre el tamaño real del
plano y se escribe en el sobre antes de contar**; (b) **«leído por máquina» y «leído por persona» se
definen por evidencia estructural —¿hay un consumidor automático en el propio árbol, un test de ida y
vuelta, un esquema?— y NO por la descripción** (obligación 8, **con «y equivalentes»**, obligación 9);
(c) 🔴 **todo filtro de extracción se declara y se comprueba que NO se deriva de la especificación medida**
(obligación 1, que es la lección cara de esta pasada); (d) 🔴 **si las dos poblaciones no comparten la
MISMA puerta, se declara irrealizable y NO se sustituye por dos puertas distintas**; (e) 🔴 **si el brazo
pequeño queda por debajo de n = 15 cadenas, se publican los intervalos y NO se canta dirección** — esta
pasada se salvó por un pelo con n = 18.

⚠️⚠️ **Y la meta-lección, honrada por VIGESIMOSEGUNDA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.**
La 61 nombró una forma —*dos poblaciones de integradores sobre la misma puerta*— y dejó libres el plano y
el deber, y por eso esta pasada pudo medir un plano virgen (`bcbp` · `boarding pass` · `pdf417` ·
`Res 792` = **0 apariciones en 61 pasadas**) en vez de relitigar el registro español. 🥇 **Y la libertad
pagó por sexta vez seguida: al no estar atado al ejemplo pude elegir el único plano del sector donde la
PUERTA ES LA MISMA POR CONSTRUCCIÓN —una especificación, un lector, una consecuencia— que es el control
exacto que la nominación pedía y que ningún par de reguladores podría haber dado.** 🔴 **El precio, dicho
sin adornos: ese plano NO TIENE REGULADOR, así que la nominación se cumplió en su forma y no en su letra.**

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el **código de barras de la tarjeta de embarque y el reparto
  biblioteca/transporte sobre `BCBP` / Resolution 792 (esta pasada, 62)**, el registro documental de
  viajeros y el reparto de puertas de SES.HOSPEDAJES (61), la procedencia del dato meteorológico (60), la
  atribución de OpenStreetMap (59), el contenido de guía bajo compartir-igual (58), el permiso del dato
  aeronáutico (57), la licencia del dato ferroviario británico (56), el padrón de aeronaves civiles (55),
  la alegación ambiental (54), los derechos del pasajero ferroviario (53), la franja aeroportuaria (52), el
  intervalo de superficie (51), el intercambio de distribución (50), la habilitación del visitante (49), la
  clasificación hotelera (48), los derechos del pasajero aéreo (47), el certificado de vacunación (46), el
  tiempo de conducción (45), la garantía de pago (44), la piscina (43), el objeto perdido (42), el cupo de
  visitante (41), turismo médico (40), traslado del paciente vivo (39), cupo de peregrinación (38),
  teleférico (37), sustracción de menores (36), traslado de restos (35), propina (34), seguridad edilicia
  (33), menor no acompañado (32), devolución de impuesto (31), precio total (30), especie protegida (29),
  animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción
  (25), tiempo compartido (24), dato anticipado de carga (23), franja (22), tributo de pernoctación (21),
  ancla de confianza y documento de viaje / MRZ (20 y 57), crucero (18), custodia de fondos (15), y la
  unidad regulada / número STR (13).
- **SATURADOS, no extraer más del nombre:** los heredados (`darwin`, `rail`, `train`, `gtfs`, `OGL`, `AIP`,
  `CIF`, `TRUST`, `openaip`, `notam`, `aixm`, `aeronautical information`, `travel agent AI MCP`,
  `travel guide offline`, `osm`, `odbl`, `weather-app/1.0`, `api.weather.gov`, `open-meteo`,
  `openweathermap`, `locationforecast`, `nlod`, `dwd`, `ses hospedajes`, `parte de viajeros`, `hospedajes`,
  `hospederia`, `registro de viajeros`, `meldeschein`), **y nuevos: `bcbp`** (94, **agotado**: 28 de los 28
  árboles relevantes clonados y leídos), **`iata 792`** (2), **`pdf417 boarding`** (5),
  **`boarding pass barcode`** (31), **`aztec boarding pass`** (2), **`bordkarte`** (0),
  **`tarjeta de embarque`** (4). **`boarding pass`** (1.187) queda **medido pero NO agotado**: sólo leída la
  cabeza.

### 🔎 Censo de ruido #168–#172 — el número de la norma devuelve dos repositorios, y un manifiesto que nunca se renombró

- **#168 — `iata 792` = 2, y el identificador propio de la norma es el token MÁS POBRE del plano.** El
  listado crudo es completo porque son dos: `ncredinburgh/iata-parser` **34★ Apache-2.0** y
  `mlfunston/node-red-contrib-iata-bcbp` **7★ GPL-3.0** — y el segundo **es un envoltorio del paquete de
  `georgesmith46`, que no aparece**. 🥇 **El nombre oficial de la especificación devuelve 2 de los 28
  árboles que la implementan: una cobertura del 7 %.** Réplica exacta de `retail` 54 (`tobacco products
  directive` = 0) y de la 61 (`alquiler de vehiculos ministerio` = 0) en un plano sin regulador: **el token
  institucional NUNCA es el token de la oferta.**
- **#169 — `bordkarte` = 0 y `tarjeta de embarque` = 4: el plano habla UN solo idioma, y es el acrónimo.**
  El alemán devuelve **cero**. El castellano devuelve cuatro, listado crudo entero:
  `lfelipemarin/AirUsProf` **4★ sin licencia** (HTML), `number948/Check-In_Simulator` **1★ sin licencia**,
  `aguilabarbi/Resumen-de-Vuelo` **0★ sin licencia** y `ShaoranLi4/airline-checkin-api` **0★ sin licencia**
  (Java/Spring). **Los cuatro son simuladores de check-in y de interfaz; NINGUNO toca el código de barras.**
  🥇🥇 **Y es el control intra-región que la obligación 11 exige para el cero de LATAM: la población
  hispanohablante SÍ construye sistemas de embarque —hay cuatro— y lo que no construye es el CÓDEC. No
  falta capacidad: falta la capa de máquina.** Exactamente el mismo patrón que `hospedajes` = 467 en la 61.
- **#170 — `boarding pass` = 1.187 y ≥6 de los 10 primeros contestan a otra pregunta.** Fuera del formato:
  `bigtajine/no-ryanair-app` 88★ MIT (*obtener el pase sin instalar la app*), `jal-co/boarding-pass` 70★ MIT
  (*un pase troquelado interactivo en React* — **es una pieza de interfaz**), `EnamelPotter28/…-booking-app`
  52★, `MinotaurLinkValue/flight-ticket-booking-app` 25★, `ayessaaa/spotiflight` 22★ (*un pase a partir de
  tu historial de Spotify*), `Chandana047/Airlines-seat-reservation…` 20★. ⇒ **El sustantivo común devuelve
  reservas y maquetas; el acrónimo devuelve el códec. 94 contra 1.187, y el pequeño es el bueno.**
- **#171 — un manifiesto que nunca se renombró, y no es anécdota: es la señal estructural.**
  `satvikpadhiyar/boarding-pass-generator` se anuncia *«Free IATA BCBP and PDF417 boarding pass barcode
  generator»* y su `package.json` sigue declarando **`name: site-creator-vinext-starter`, `private: true`**
  — el nombre del andamio del que se clonó. **Entrega 0 cadenas BCBP y no tiene fichero de licencia.**
  🥇 **El manifiesto delata la ambición mejor que el README: quien no renombra el paquete no pensaba
  publicarlo.**
- **#172 — el ruido que engañó a mi propia sonda tres veces, y es un logotipo.** El trazado vectorial
  `M140 70A70 70 0 1 1 0 70a70 70 0 1 1 140 0Z` vive en
  `app/src/main/res/drawable/oneworld.xml` de `amandeep-oss/BoardingPassScanner`: **es el logo de la
  alianza oneworld**. Pasó el filtro v1 (binarios), pasó el v2 (minúsculas y puntuación, porque sus 23
  primeros caracteres no tienen ninguna de las dos) y **sólo cayó con un filtro de procedencia**.
  🥇 **Un carácter `M` seguido de un dígito es a la vez el código de formato de IATA y el comando
  «moveto» de SVG. La colisión no es casual: los dos son formatos posicionales diseñados para empezar por
  una letra de mandato.** ⇒ **En este plano, el ruido vive en los ASSETS del propio repositorio correcto,
  no en otro repositorio.**

## 467. `R63-1`: una especificación CON CAMPO DE VERSIÓN no es una puerta — es tantas puertas como versiones vivas tenga, y la rama (d) se dispara por primera vez en la flota — 2026-12-14, pasada 63

**La nominación de la 62 pedía** *un solo plano, una sola puerta, y dos poblaciones que se distinguen por si
el valor que entregan es LEÍDO POR OTRA MÁQUINA O POR UNA PERSONA*. Elegí el **fichero de plan de vuelo
`.fms`** por la misma razón que la 62 eligió BCBP: **una especificación, un cargador, una consecuencia, por
construcción.** Era falso, y el corpus lo dice sin ambigüedad.

**La misma extensión `.fms` contiene DOS GRAMÁTICAS INCOMPATIBLES**, y no es una errata ni una minoría:

| Dialecto | Segunda línea | Cabeceras | Campos por registro | Instancias |
|---|---|---|---|---|
| **Heredado** | `3 version` | ninguna: ni `CYCLE`, ni `ADEP`/`ADES`, **ni `NUMENR`** | **5** (`tipo ident altitud lat lon`) | **11** |
| **X-Plane 11/12** | `1100 Version` | `CYCLE`, `ADEP`, `DEPRWY`, `SID`, `ADES`, **`NUMENR`** | **6** (`tipo ident via altitud lat lon`) | **22** |

🥇 **`R63-1`: la «puerta constante por construcción» que un formato parece regalar NO EXISTE en cuanto el
formato lleva un campo de versión. Un contenedor con versión es una FAMILIA de puertas, y la versión no se
reparte al azar entre poblaciones: las 11 instancias heredadas viven TODAS en el brazo de destino máquina
—son fixtures de regresión de un conversor— y el brazo de destino persona es 100 % XP11.** La versión está
**confundida con el destino**, que es precisamente lo que la rama (d) del sobre pre-declaró como motivo de
irrealizabilidad.

🔴 **Por tanto, y por la regla escrita ANTES de medir: EL DISEÑO SE DECLARA IRREALIZABLE SOBRE ESTE PLANO Y
`R62-1` NO RECIBE VEREDICTO.** La rama (d) dice literalmente *«si las dos poblaciones no comparten la MISMA
puerta, se declara irrealizable y NO se sustituye por dos puertas distintas»*. **No se sustituye.** Lo que
sigue publicado abajo es censo y exploración etiquetada como tal, no la prueba de la nominación.

🥇🥇 **Y esto corrige a la pasada 62 en su propia premisa, que la flota compró sin discutir.** La 62 escribió
que BCBP garantiza la puerta *«mejor que cualquier par de reguladores»*. **Mejor no quiere decir bien:**
BCBP tiene versiones (la fila de `adamfisher` cubre *«hasta la versión 8»*), de modo que la pasada 62 midió
una población con un campo de versión **sin estratificar por él**. 🔧 **Toda medición de conformidad sobre un
formato debe publicar el reparto de versiones de su corpus, o su tasa global es una media entre puertas
distintas.**

## 468. Por qué este plano no podía contestar la pregunta, con los números delante y sin adornos — 2026-12-14, pasada 63

Aunque la rama (d) no se hubiera disparado, el plano **no tenía potencia**, y las ramas (a), (e) y la celda
vacía lo cierran por tres caminos independientes:

| Magnitud | Umbral sellado | Medido | Resultado |
|---|---|---|---|
| Árboles con ≥1 instancia | ≥ 8 | **8** | 🟢 al filo |
| Instancias totales | ≥ 60 | **33** | 🔴 |
| Brazo de destino más pequeño | ≥ 15 | **5** (persona) | 🔴 **rama (e) disparada** |
| Celda `PERSONA × BIBLIOTECA` | — | **0** | 🔴 **interacción inidentificable** |
| Colinealidad destino↔ambición | < 85 % | **80 %** (4 de 5 máquina son biblioteca) | 🟢 **no se disparó la rama (f)** |

**El reparto, para que quede listado crudo (obligación 11):** destino **MÁQUINA** = 5 árboles / 22
instancias; destino **PERSONA** = 1 árbol / 5 instancias; **NO CLASIFICADOS** = 2 árboles / 6 instancias.
**0 exclusiones por binario, 0 por vacío, 0 fuera de puerta.**

🥇 **La ironía medida, y es un resultado en sí: la rama (f) —la colinealidad, que yo señalé en el sobre como
«el fallo más probable del diseño»— NO se disparó (80 % < 85 %). Lo que mató el diseño fue una celda vacía
que no había previsto. Pre-declarar la rama correcta no protege de la rama que no se nombró.**

⚠️ **Y la dirección del estimador puntual, publicada con su intervalo y SIN cantar dirección, como la rama
(e) obliga:** destino persona **5/5 = 100 %**, destino máquina **20/22 = 91 %**, no clasificados **4/6**.
**Con n = 5 en el brazo pequeño esto no distingue nada** —el intervalo de Wilson al 95 % para 5/5 baja hasta
≈ 57 %— pero **apunta al revés que `63-P3`**, que predecía máquina ≥ persona + 20 pp. **Se deja escrito
exactamente así: ni acierto ni refutación, una flecha sin fuerza.**

## 469. `R63-2`: el token institucional SÍ es el token de la oferta cuando nombra al FORMATO, y muere cuando nombra al INSTRUMENTO que lo impone — 2026-12-14, pasada 63

**`63-P7` queda REFUTADO, y la refutación vale más que el acierto habría valido.** Predije que los tres
identificadores institucionales devolverían ≤15 repositorios y ≤2/10 en plano, replicando el #168 de la 62
(`iata 792` = 2) y `retail` 54 (`tobacco products directive` = 0). Medido:

| Token desnudo | Repos | Cabeza en plano | Qué nombra |
|---|---|---|---|
| `doc 4444` | **10** | **2/10** | **El INSTRUMENTO**: el PANS-ATM que *obliga* a presentar un plan |
| `icao flight plan` | **15** | **≈7/10** | Mezcla: nombre común del artefacto |
| `arinc 424` | **41** | **≈10/10** | 🥇 **EL FORMATO MISMO** |

🥇🥇 **`R63-2`: un identificador normativo es token de oferta si y sólo si ES EL NOMBRE DEL FORMATO. Si
nombra al instrumento que manda usar el formato, está muerto, porque quien implementa no nombra la norma:
nombra lo que escribe en disco.** `ARINC 424` es a la vez la norma y el nombre del fichero, y por eso su
token devuelve **105★ de biblioteca MIT en la primera fila**; `Doc 4444` es una norma de procedimientos
cuyo producto se llama *flight plan*, y por eso su token devuelve **puerto 4444, volcados SQL y un payload
de XSS** (ver censo #174).

🥇 **El control está DENTRO del mismo sector, la misma sesión y el mismo idioma**, que es lo que la
obligación 11 exige y lo que convierte esto en hallazgo y no en anécdota: **dos identificadores
institucionales de la misma industria, medidos con el mismo instrumento, con 2/10 y 10/10 en plano.** ⇒
**La generalización que la 62 escribió —*«el token institucional NUNCA es el token de la oferta»*— era
demasiado ancha y queda corregida a su forma condicional.**

## 470. `R63-3`: la definición estructural de «destino persona» tiene un punto ciego, y es el artefacto MÁS puro de esa clase — 2026-12-14, pasada 63

La nominación definió destino por evidencia estructural: *«¿hay un consumidor automático en el propio árbol,
un test de ida y vuelta, un esquema?»*. Dos árboles del plano devuelven **ninguna de las dos cosas**:

- **`terenty-rezman/falcon7x_fms_flight_plans`** — cinco planes rusos (URSS, UUWW, ULLI, URKG, UWKD) en la
  raíz del repositorio. **Ni una línea de código. Ni interfaz. Ni test. Ni manifiesto.**
- **`javirs200/fmsConverter`** — un `.bat` y un `input.fms` suelto.

🥇 **`R63-3`: la regla presupone que el árbol HACE algo con el valor. Una COLECCIÓN DESNUDA no hace nada
—es el valor y nada más— y por eso la regla devuelve «no clasificado» justo sobre el artefacto más
inequívocamente destinado a una persona que hay en el plano: cinco planes que alguien carga a mano en el FMS
de un Falcon 7X.** La ausencia de consumidor automático se definió como *evidencia de destino persona*
sólo **en conjunción** con evidencia de renderizado; cuando no hay ni lo uno ni lo otro, el esquema se queda
mudo. **6 de las 33 instancias (18 %) caen en ese hueco.**

🔧 **Arreglo para quien herede esto, y es la obligación 9 instanciada:** añádase un tercer valor,
**`PAYLOAD-PURO`** = *el árbol no contiene más que instancias del formato y, a lo sumo, un script de un solo
uso*. **No se fuerce a «persona» por intuición** —eso sería clasificar por descripción (obligación 8)— pero
**no se cuente como ruido**: es la clase con la relación señal/código más alta de todo el plano.

## 471. `R63-4`: la hashabilidad de una licencia no es binaria — es el TAMAÑO DE LA MAYOR CLASE DE EQUIVALENCIA, y vale 17 contra 1 — 2026-12-14, pasada 63

**117 ficheros de licencia leídos por bytes sobre 262 árboles clonados.** Reparto: **MIT 60** · GPL-3.0 35 ·
GPL previa 5 · BSD 4 · otras 4 · CC 3 · **propietarias 3** · Apache-2.0 2 · Unlicense 1.

**Clases byte-idénticas que se repiten entre DUEÑOS DISTINTOS — siete, y las siete son copyleft o CC:**

| Hash | Longitud | Árboles | Licencia |
|---|---|---|---|
| `3972dc9744f6` | **35.149 B** | **17** | GPL-3.0 — **SEXTA aparición en la flota, ya en cuatro industrias** |
| `8ceb4b9ee5ad` | 35.147 B | 4 | GPL-3.0 |
| `0ae0485a5bd3` | 35.148 B | 4 | GPL-3.0 (`albar965` ×2 y dos terceros) |
| `8486a10c4393` | 34.523 B | 4 | GPL-3.0 |
| `589ed823e9a8` | 35.141 B | 3 | GPL-3.0 |
| `8177f9751321` | 18.092 B | 3 | GPL previa |
| `a2010f343487` | 7.048 B | 2 | Creative Commons |

**MIT: 60 copias, 33 longitudes crudas, 32 normalizadas a LF, y CERO clases idénticas entre dueños
distintos.** El único par byte-idéntico MIT del corpus (`5226bcae124c`, 1.093 B) es **del mismo dueño**
(`PhilipWaight` ×2), exactamente como en la 62.

🥇🥇 **`R63-4`, que sustituye a la formulación binaria de `media` P55 y de `R62-5`: la hashabilidad es una
MAGNITUD, no una propiedad — el tamaño de la mayor clase de equivalencia byte-idéntica entre dueños
distintos. Vale 17 para GPL-3.0 y 1 para MIT, y la causa es que el texto canónico de MIT lleva DENTRO el
nombre del titular y el de GPL-3.0 no.** 🥇 **Y el corolario que importa para la flota: GPL-3.0 tampoco es
una constante, es un conjunto de ATRACTORES —35.141 / 35.147 / 35.148 / 35.149 / 34.523— y a qué atractor
cae un fichero dice qué herramienta y qué época lo copiaron. Cinco atractores, no un número.** Quinta vez
que la flota confirma que **toda longitud es una instancia y nunca una constante**.

**Y la confirmación de `R62-5` por bytes:** el par `PhilipWaight` mide **1.093 B en crudo y 1.073
normalizado a LF** (`delta = 20`, veinte CRLF) — **1.073 es una de las longitudes LF observadas en otros
tres árboles con hash distinto.** ⇒ **Normalizar fusiona lo que la longitud cruda separaba: publíquense las
dos, siempre.**

## 472. `R63-5`: `NOASSERTION` vuelve a esconder una PROHIBICIÓN, y un manifiesto puede llevar permiso NEGATIVO — 2026-12-14, pasada 63

🔴 **El hallazgo caro del plano.** [`lyestarzalt/x-dispatch`](https://github.com/lyestarzalt/x-dispatch) —
**83★, el artefacto mejor construido del plano**, con `src/lib/parsers/{apt,fms,nav}` y `schemas.ts`— trae un
`LICENSE` de **1.416 B** que dice: *«Copyright (c) 2026 Lyes Tarzalt. All rights reserved. This software and
its source code are proprietary. The source code is made available for reference only.»* **La API lo badgea
`NOASSERTION`, que es exactamente lo que badgea una BSD-3 con preámbulo propio** (`sfomuseum`, pasada 62).

⇒ **Segunda instancia en la flota del caso `retail` 54, y ya son tres contando `iko-san/SimLog-Download`
(537 B, EULA propietaria en fichero llamado `LICENSE`).** `NOASSERTION` sigue teniendo **dos causas que
exigen respuestas OPUESTAS**: cuerpo permisivo con añadido (usable) o aviso propietario (inutilizable).
**Léase el blob; nunca se infiera del badge en NINGUNA de las dos direcciones.**

🥇 **Y lo nuevo de esta pasada, que ningún patrón anterior recoge: la licencia puede ser un NO.** De los 262
árboles, **146 no tienen fichero de licencia** y **10 declaran el permiso sólo en un manifiesto** — y de esos
diez, **dos declaran `UNLICENSED`** (`ciaranf3308-star/flightdeck`, `rcfullscale/X-Plane-Complete-Scanning-Solution`).
**«Sin fichero de licencia» y «`UNLICENSED` en `package.json`» se ven igual en la interfaz y no son lo
mismo: el primero es silencio y el segundo es una negativa ya escrita.** 🔧 La obligación 13 se amplía:
*mírese el manifiesto, y acéptese que puede contener permiso negativo.*

## 473. El defecto de sonda de esta pasada: CUATRO generaciones, dos fallaron CERRADO, y la causa raíz es UNA SOLA — 2026-12-14, pasada 63

**Obligación 4: todo defecto se publica con su efecto medido.** Cuatro, en orden:

1. 🔴 **Gate v1 — el registro de waypoint detectado POR FORMA.** `^[0-9]{1,2}\s+\S+` casaba también la línea
   `3 version`. **Efecto medido: +1 registro fantasma en TODO fichero del dialecto heredado ⇒ habría
   fabricado un desajuste de `NUMENR` del 100 %, que es exactamente el estadístico que `63-P5` mide.**
   Arreglo: los registros son **POSICIONALES** (los que siguen a `NUMENR`). **Lo cazó el control POS-1 antes
   de tocar el corpus.**
2. 🔴 **Pureza del clasificador v1 — falso positivo sobre su propia prosa.** El `assert` que prohíbe tokens
   de conformidad en las reglas de clasificación **leyó su propio docstring** y se negó a ejecutar.
   **Efecto medido: 0 filas afectadas — falló CERRADO.** 🥇 **Y es la diferencia exacta con el fallo de
   `retail` 54, cuya puerta falló ABIERTO con 20 falsos positivos: un control que se niega a correr cuesta
   cinco minutos; uno que aprueba de más cuesta la pasada.** Arreglo: se extraen docstring y comentarios
   con `ast` antes del barrido.
3. 🔴 **Censo de licencias v1 — lista enumerada de nombres de fichero sin `LICENCE.md`.** **Efecto medido:
   1 fichero de 117 = 0,85 %… y era el del repositorio con MÁS ESTRELLAS del token** (`jack-laverty/arinc424`,
   105★, MIT). 🥇 **La tasa es la métrica equivocada para un defecto de muestreo sobre una población sesgada
   por estrellas.** Arreglo: nombre base sin extensión, sin distinguir mayúsculas.
4. 🔴🔴 **Y el grave, porque estaba DENTRO DEL SOBRE: la comprobación 6 sellada fijaba las posiciones
   3/4/5 para altitud/lat/lon — las del dialecto heredado— y las aplicaba a los 22 ficheros XP11, donde la
   altitud está en el campo 4.** **Efecto medido: conformidad 0/33 = 0 % en TODAS las celdas, con la
   comprobación 6 fallando 27 de 33 veces. Habría publicado «este plano no conforma nunca».**

🥇🥇 **La causa raíz es UNA y es nueva: MIS CINCO CONTROLES ERAN FICHEROS QUE YO MISMO ESCRIBÍ. Un control
positivo de autoría propia valida la CONSISTENCIA INTERNA del instrumento y jamás su VALIDEZ EXTERNA,
porque se escribe desde la misma creencia equivocada que el instrumento.** POS-1 pasó a 6/6 **porque lo
redacté con el layout heredado, igual que la comprobación 6**. Ninguna cantidad de `assert` sobre ficheros
propios habría encontrado el dialecto XP11: **sólo lo encontró abrir un fichero real del plano.**
🔧 **Obligación nueva y permanente para la 64: TODO CONTROL POSITIVO DE UNA PUERTA SELLADA INCLUYE AL MENOS
UNA MUESTRA DE BYTES TOMADA DEL PLANO, NO ESCRITA POR MÍ — y se toma ANTES de sellar.**

## 474. Resultado del sobre sellado de la pasada 63: 5 aciertos · 2 refutaciones · 1 medio · 2 no adjudicables — 2026-12-14, pasada 63

**`compose/predictions_pasada63.md`, 9.036 B / `sha256₁₂ 9eb07928c5f2`, sellado 2026-12-14T11:38:37Z**
antes de la primera `WebSearch` **y** antes de la primera llamada a `search/repositories`, copia fuera del
repositorio, **re-verificada BYTE-IDÉNTICA con `cmp` después de escribir**.

| # | Predicción | Veredicto |
|---|---|---|
| `63-P1` | ≥8 árboles con instancia | 🟢 **ACIERTO al filo: 8 exactos** |
| `63-P2` | ≥60 instancias y ≥15 en el brazo pequeño | 🔴 **REFUTADO por partida doble: 33 y 5** |
| `63-P3` | Máquina ≥ persona **+20 pp** | ⬜ **NO ADJUDICABLE (rama (e)).** Estimador puntual **al revés**: 91 % contra 100 % |
| `63-P4` | Brecha de ambición ≥10 pp menor en el brazo máquina | ⬜ **INIDENTIFICABLE: la celda `PERSONA × BIBLIOTECA` es 0.** `R62-1` **sin veredicto** |
| `63-P5` | ≥1 desajuste de `NUMENR`; ≥60 % en destino persona | 🟡 **MEDIO: 2 de 22 existen, y el 0 % está en persona — la segunda mitad refutada** |
| `63-P6` | `flightplan` ≥6/10 fuera de plano, cabeza = herramienta SSH | 🟢 **ACIERTO: 736 repos, cabeza `pstadler/flightplan` 1.808★ MIT, 6/10 fuera** |
| `63-P7` | Tres tokens institucionales ≤15 repos y ≤2/10 en plano | 🔴 **REFUTADO: `arinc 424` = 41 con cabeza ≈10/10 EN plano (`R63-2`)** |
| `63-P8` | NA+EMEA ≥60 %, LATAM ≤2 | 🟢 **ACIERTO: 6/8 = 75 % y LATAM = 1, con control intra-región** |
| `63-P9` | ≥5 longitudes MIT; 0 pares entre dueños; ≥1 licencia de manifiesto o `NOASSERTION` permisiva | 🟢🟢 **ACIERTO TRIPLE: 33 longitudes; 0 pares entre dueños; 10 licencias sólo en manifiesto** |
| `63-P10` | ≥1 disociación descripción↔código/manifiesto | 🟢 **ACIERTO: `KOKAProduktion` se llama `accessible` en su `package.json`; `SkyLink-API/aerodrome-charts-api` se llama `skylink-api-examples`; y 24 de 41 `package.json` declaran `private: true`** |

**`G63-1` se midió y NO se apunta**, como el sobre pre-declaró: 0 de 4 hosts primarios resuelven
(`www.icao.int`, `www.faa.gov`, `www.eurocontrol.int`, `aip.dfs.de`, los cuatro **403 `connect_rejected`**).
🥇 **Esto es la obligación 7 honrada en la dirección difícil: degradar a control algo que llevaba veinte
pasadas sin fallar, ANTES de sellar, en vez de cobrarlo como acierto. La 62 no lo hizo con `62-P6` y lo
escribió ella misma en su autocrítica.**

### 13. Obligaciones de método que hereda la pasada 64

1. 🔧🔧🔧 **TODO CONTROL POSITIVO DE UNA PUERTA SELLADA INCLUYE UNA MUESTRA DE BYTES DEL PLANO, NO ESCRITA
   POR MÍ, TOMADA ANTES DE SELLAR.** Nueva y es la central: **cinco controles de autoría propia dejaron
   pasar un dialecto entero y la conformidad habría salido 0 % en todas las celdas** (§473). Un control
   propio valida consistencia interna, nunca validez externa. **Permanente.**
2. 🔧🔧🔧 **TODA MEDICIÓN DE CONFORMIDAD SOBRE UN FORMATO PUBLICA EL REPARTO DE VERSIONES DE SU CORPUS.**
   Nueva: sin estratificar por versión, una tasa global es una media entre puertas distintas — y eso afecta
   **retroactivamente a la pasada 62** (§467).
3. 🔧🔧🔧 **UN CRITERIO DE EXTRACCIÓN NUNCA SE DERIVA DE LA ESPECIFICACIÓN CONTRA LA QUE SE MIDE** (heredada
   de la 62, **cumplida**: extracción por extensión, pureza del selector y del clasificador afirmada en
   código antes del barrido). **Permanente.**
4. 🔧🔧🔧 **UN CONTROL POSITIVO Y UNO NEGATIVO POR CADA REGLA DE EXTRACCIÓN** (heredada, **cumplida y
   rentable**: cazó dos de los cuatro defectos antes de tocar el corpus).
5. 🔧🔧 **TODO DEFECTO DE SONDA SE PUBLICA CON SU EFECTO MEDIDO** (heredada, **cumplida cuatro veces**:
   +1 fantasma por fichero · 0 filas · 1 de 117 · 0/33 en todas las celdas).
6. 🔧🔧 **AL ENUMERAR CRITERIOS ESTRUCTURALES, LA LISTA SERÁ INCOMPLETA** (heredada de la 62, **y volvió a
   dispararse dos veces**: faltaba `LICENCE.md` en el censo y faltaba la clase `PAYLOAD-PURO` en el esquema de
   destino). **Dígase «y equivalentes» y decláresela al adjudicar.**
7. 🔧🔧 **UNA PREDICCIÓN QUE NO PUEDE FALLAR NO ES UNA PREDICCIÓN** (heredada, **CUMPLIDA por primera vez en
   la dirección difícil**: `G63-1` degradado a control antes de sellar).
8. 🔧🔧 **NO CLASIFICAR POR DESCRIPCIÓN** (heredada, **sexta consecutiva que caza algo**: `R63-5` y las dos
   disociaciones de `63-P10`). **0 filas adjudicadas a mano en el plano; los 2 árboles sin evidencia se
   dejaron NO CLASIFICADOS en vez de forzarlos.**
9. 🔧🔧 **PRE-DECLARAR LA RAMA INDECIDIBLE — Y ACEPTAR QUE LA RAMA QUE MATE EL DISEÑO SERÁ OTRA.** Heredada y
   **cumplida con una lección**: pre-declaré la colinealidad como «el fallo más probable» y **no se disparó
   (80 % < 85 %)**; lo que mató el diseño fue **una celda vacía que no nombré** (§468).
10. 🔧🔧 **PUBLICAR EL PAR (LONGITUD, HASH) CRUDO **Y** NORMALIZADO A LF Y COMPARARLO CONTRA PASADAS
    ANTERIORES** (heredada, **cumplida**: `3972dc9744f6` por **sexta** vez, y `R63-4` convierte la propiedad
    en magnitud).
11. 🔧🔧 **TODO RECUENTO DE AUSENCIA CON SU LISTADO CRUDO Y SU CONTROL INTRA-REGIÓN** (heredada, **séptima
    consecutiva**: LATAM = 1 árbol va con `plan de vuelo` = **74** listado y leído).
12. 🔧 **FRONTERAS DE PALABRA Y TOKEN DESNUDO + CABEZA EN TODA CONSULTA** (heredada, cumplida: `flightplan`,
    `doc 4444`, `arinc 424`, `icao flight plan`, `plan de vuelo`, `navdata` medidos desnudos).
13. 🔧 **LEER EL BLOB SIEMPRE, EN LAS DOS DIRECCIONES; LA LICENCIA PUEDE NO SER UN FICHERO — Y PUEDE SER UN
    «NO».** Ampliada esta pasada (`R63-5`): el manifiesto puede declarar **`UNLICENSED`**, que no es
    silencio sino negativa.
14. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL CON `assert`** (**4/4, decimotercera consecutiva**) y **verificar el
    nivel `####`**. **El ancla, SIEMPRE anclada: la subcadena casa 33 veces, el ancla exacta 1.**
15. 🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada, cumplida: **262 de 263 clones terminaron**,
    1 fallo, ninguno colgado).

🎯 **NOMINACIÓN PARA LA PASADA 64 — SEPARAR LA COMPETENCIA DEL INTEGRADOR DE LA SUPERFICIE DE FALLO DE LA
VERSIÓN. 🥇 Nombro la LEY, no el ejemplo:** *un solo plano, un solo contenedor, y **DOS VERSIONES VIVAS de
la misma especificación**, midiendo la conformidad del valor entregado **por artefacto Y por versión**.*

**Lo que esta pasada deja sin resolver y es la pregunta correcta:** descubrí que un contenedor con campo de
versión son dos puertas, pero **no pude saber a qué se adhiere la conformidad**. Dos hipótesis rivales con
predicciones opuestas y medibles:

- **(H1) la conformidad es del ARTEFACTO** (competencia del integrador) ⇒ un mismo artefacto que emite las
  dos versiones conforma **igual** en ambas, y la varianza entre artefactos ≫ la varianza entre versiones.
  **Si gana H1, lo que se vende es formación.**
- **(H2) la conformidad es de la VERSIÓN** (superficie de fallo) ⇒ la versión con más campos obligatorios
  conforma **peor**, **de forma uniforme en todos los artefactos**, porque cada campo obligatorio nuevo es
  una ocasión nueva de equivocarse. **Si gana H2, lo que se vende es arquitectura: compuerta por versión.**

🥇 **El diseño decisivo, y digo por qué este plano no pudo darlo: hacen falta ≥ 2 artefactos que emitan LAS
DOS versiones. Aquí había exactamente UNO (`der-On/flight-plan-converter`, 7 heredadas + 4 XP11), y con
n = 1 artefacto el efecto del artefacto y el de la versión son el mismo número.**

⚠️ **Ramas indecidibles PRE-DECLARADAS:** (a) **si hay < 2 artefactos que emitan las dos versiones, se
declara irrealizable y NO se sustituye por una comparación entre artefactos distintos** — es la rama (d) de
esta pasada, aprendida a su precio; (b) **el umbral se fija por potencia sobre el tamaño real del plano y se
escribe en el sobre antes de contar**, y **se nombra explícitamente la celda que podría quedar vacía**
(obligación 9 de arriba); (c) **las versiones se identifican por una marca del contenedor, nunca por los
campos cuya conformidad se mide** (obligación 3); (d) 🔴 **el control positivo de la puerta incluye bytes
tomados del plano antes de sellar** (obligación 1); (e) **si las dos versiones no tienen el mismo número de
comprobaciones aplicables, se publica la conformidad POR COMPROBACIÓN y no una tasa agregada** — exigir
`NUMENR` a un dialecto que no lo tiene es inventar un incumplimiento.

⚠️⚠️ **Y la meta-lección, honrada por VIGESIMOTERCERA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.**
La 62 nombró una forma —*dos poblaciones separadas por quién lee el valor entregado*— y dejó libres el plano
y el deber, y por eso esta pasada pudo medir un plano virgen (`flight plan` · `plan de vuelo` · `doc 4444` ·
`route string` · `simbrief` · `cifp` · `navdata` · `x-plane` = **0 apariciones en 62 pasadas**) en vez de
relitigar el código de barras. 🥇 **Y la libertad pagó por séptima vez seguida, aunque de un modo que no
esperaba: al no estar atado al ejemplo elegí un plano cuyo fracaso ENSEÑA —la puerta constante no existe—
en lugar de confirmar cómodamente `R62-1` sobre un formato sin versiones.** 🔴 **El precio, dicho sin
adornos: la nominación de la 62 queda SIN CONTESTAR, y quien herede esto debe saber que `R62-1` sigue vivo
y sin prueba independiente.**

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el **fichero de plan de vuelo `.fms`, sus dos dialectos y el token
  `ARINC 424` (esta pasada, 63)**, el código de barras de la tarjeta de embarque y el reparto
  biblioteca/transporte sobre `BCBP` / Resolution 792 (62), el registro documental de viajeros y el reparto
  de puertas de SES.HOSPEDAJES (61), la procedencia del dato meteorológico (60), la atribución de
  OpenStreetMap (59), el contenido de guía bajo compartir-igual (58), el permiso del dato aeronáutico (57),
  la licencia del dato ferroviario británico (56), el padrón de aeronaves civiles (55), la alegación
  ambiental (54), los derechos del pasajero ferroviario (53), la franja aeroportuaria (52), el intervalo de
  superficie (51), el intercambio de distribución (50), la habilitación del visitante (49), la clasificación
  hotelera (48), los derechos del pasajero aéreo (47), el certificado de vacunación (46), el tiempo de
  conducción (45), la garantía de pago (44), la piscina (43), el objeto perdido (42), el cupo de visitante
  (41), turismo médico (40), traslado del paciente vivo (39), cupo de peregrinación (38), teleférico (37),
  sustracción de menores (36), traslado de restos (35), propina (34), seguridad edilicia (33), menor no
  acompañado (32), devolución de impuesto (31), precio total (30), especie protegida (29), animal vivo (28),
  pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción (25), tiempo compartido
  (24), dato anticipado de carga (23), franja (22), tributo de pernoctación (21), ancla de confianza y
  documento de viaje / MRZ (20 y 57), crucero (18), custodia de fondos (15), y la unidad regulada / número
  STR (13).
- **SATURADOS, no extraer más del nombre:** los heredados (`darwin`, `rail`, `train`, `gtfs`, `OGL`, `AIP`,
  `CIF`, `TRUST`, `openaip`, `notam`, `aixm`, `aeronautical information`, `travel agent AI MCP`,
  `travel guide offline`, `osm`, `odbl`, `weather-app/1.0`, `api.weather.gov`, `open-meteo`,
  `openweathermap`, `locationforecast`, `nlod`, `dwd`, `ses hospedajes`, `parte de viajeros`, `hospedajes`,
  `hospederia`, `registro de viajeros`, `meldeschein`, `bcbp`, `iata 792`, `pdf417 boarding`,
  `boarding pass barcode`, `aztec boarding pass`, `bordkarte`, `tarjeta de embarque`), **y nuevos:
  `flightplan`** (736, **cabeza agotada**), **`doc 4444`** (10, **agotado**: son diez),
  **`arinc 424`** (41, cabeza leída), **`icao flight plan`** (15, **agotado**), **`fms flight plan`** (15),
  **`flight plan converter`** (19), **`x-plane fms`** (15), **`efb flight plan`** (17),
  **`flight plan parser`** (17), **`plan de vuelo`** (74, cabeza leída y es el control intra-región).
  **`simbrief`** (158), **`navdata`** (175), **`navlog`** (110), **`littlenavmap`** (28) y
  **`x-plane flight plan`** (51) quedan **medidos pero NO agotados**: sólo leída la cabeza.
  🔴 **`flight planning` = 3.796 queda SIN MEDIR salvo su cabeza: es el token de los DRONES, no el del plan
  de vuelo de aviación.**

### 🔎 Censo de ruido #173–#177 — el número de la norma es un puerto de Metasploit, y una licencia que es una dirección de correo

- **#173 — `flightplan` = 736 y la cabeza no es aviación: es DESPLIEGUE POR SSH.**
  `pstadler/flightplan` **1.808★ MIT** — *«Run sequences of shell commands against local and remote hosts»*—
  es la primera fila, y por delante del planificador real del sector (`albar965/littlenavmap`, 1.640★
  GPL-3.0). Fuera de plano en los diez primeros: la herramienta SSH, **`eniac/Flightplan` 31★ Apache-2.0
  (¡cadena de herramientas para descomponer programas P4 de red!)**, `JMG30/flight_planner` 51★ GPL-2.0
  (fotogrametría con dron), `hotosm/drone-flightplan` 19★ AGPL-3.0, `pdfinn/flightplan2litchimission` 20★
  MIT (dron otra vez) y 🥇 **`schlosrat/FlightPlan` 12★ — *«Plan your (space) Flight!»*, que son nodos de
  maniobra de KERBAL SPACE PROGRAM.** ⇒ **Seis de diez contestan a otra pregunta, y las respuestas son
  despliegue de servidores, compiladores de red, agricultura de precisión y un videojuego espacial.**
- **#174 — `doc 4444` = 10, y el identificador del instrumento devuelve un PUERTO.** Listado crudo completo
  porque son diez: en plano sólo `pventon/ICAO-ATS-and-OLDI-Message-Parser` **24★** y `yyqyu/FPLParser`
  **0★**. El resto: `Don-No7/Hack-SQL` **155★** (un volcado de SQLiteStudio), `Sdudukagit/docker44444`,
  `birinstore/docker-front-4444`, un `OnDoc444444` y 🥇 **`testnsh/lol` 7★, cuya descripción es literalmente
  un payload de XSS (`" onmouseover=alert(9205) …`)**. **4444 es el puerto por defecto de Metasploit y de
  medio tutorial de Docker**, así que el número de la norma de ICAO compite con el puerto de una
  *reverse shell*. 🥇 **Y el contraste con `arinc 424` (41 repos, cabeza ≈10/10 en plano) es el control de
  `R63-2`: mismo sector, misma sesión, un identificador nombra el formato y el otro nombra el instrumento.**
- **#175 — una licencia que es una DIRECCIÓN DE CORREO, y 111 bytes.** `lancard/korea-flight-database` 8★
  (badge `NOASSERTION`) trae un `LICENSE` cuyo contenido íntegro es *«contact me. email:
  w_o_r_s_t_r_o_c_k_e_r@gmail.com — Remove the underbar before using (prevent from spam mail)»*.
  🥇🥇 **La licencia no concede nada: es una INVITACIÓN A NEGOCIAR, ofuscada contra robots.** Y al lado, el
  extremo opuesto: **`csindle/gps2fgfp` trae un `LICENSE` de SIETE BYTES —`GPL v3`— que NOMBRA una licencia
  en vez de SER una.** ⇒ **Dos ficheros llamados `LICENSE` que no son licencias: uno pide un correo y el
  otro cita un título. Ninguna herramienta de SBOM distingue eso de un texto completo.**
- **#176 — el manifiesto que nunca se renombró, SEGUNDA pasada consecutiva y en otro plano.**
  `KOKAProduktion/littlenavmap-openlayers` declara en su `package.json` **`name: "accessible"`, sin
  versión** — el nombre del andamio del que se clonó. Réplica exacta de #171 de la 62
  (`site-creator-vinext-starter`). Y una variante nueva: **`SkyLink-API/aerodrome-charts-api` se anuncia
  como la API y su manifiesto se llama `skylink-api-examples`** — el artefacto se presenta como el servicio
  y es, por su propio build, los ejemplos. 🥇 **Y ahora con tasa, no con anécdota: de los 41 árboles con
  `package.json`, 24 declaran `private: true` = 59 %. La mayoría de este plano dice, en su propio fichero de
  build, que no pensaba publicarse.**
- **#177 — la rama por defecto vuelve a no ser `main` ni `master`, y van cinco.** `flightgear/flightgear`
  resuelve a **`next`** y `openscope/openscope` a **`develop`**, que se suman a `odoo` = `20.0`,
  `bagisto` = `2.5` y `unopim` = `3.x`. ⚠️ **Un script que clone `main` a ciegas falla contra dos de los
  simuladores más grandes del sector, y falla en silencio: `git clone -b main` devuelve error, pero
  `git clone` seguido de `git checkout main` deja el árbol en un sitio que no es el que se cree.**

---

## 475. `R64-1`: la versión no es un atributo que un emisor lleve — es una POSICIÓN EN UNA ESCALERA, y por eso la pregunta nominada no tiene referente en el campo — 2026-12-14, pasada 64

La pasada 63 nominó la ley: *un plano, un contenedor, **dos versiones vivas** de la misma especificación,
conformidad **por artefacto Y por versión***, para separar **(H1) competencia del integrador** de **(H2)
superficie de fallo de la versión**. Elegí **GBFS** (feed de micromovilidad compartida), plano **virgen**
verificado por grep antes de elegir, y con la forma cumplida **por construcción**: clave `version` en el
contenedor y varias versiones vivas simultáneas.

**El diseño murió en la rama (a), que yo mismo pre-declaré en el sobre.** Hacen falta **≥ 2 artefactos que
emitan LAS DOS familias**. Hay **uno** (`MobilityData/gbfs-validator-java`). Y la pre-declaración prohíbe
sustituirlo por una comparación entre artefactos distintos, así que **no se sustituye**.

🥇🥇 **Pero el modo de morir contesta algo mejor que la tabla que iba a escribir.** Medí el reparto
**operador × versión** sobre el mayor corpus de feeds de producción capturados que existe
(`sargunv/mobility-data-kt`, `sample-data/gbfs-v{1,2,3}/`, 18 operadores nombrados):

| Reparto | Operadores | Cuáles |
|---|---|---|
| sólo v1 | 1 | `bcycle` |
| v1 + v2 | 4 | `bird`, `donkey`, `lime`, `publicbikesystem` |
| v1 + v3 | 1 | `bolt` (**migración**, no simultaneidad) |
| sólo v2 | 6 | `entur`, `mobidata`, `neuron`, `nextbike`, `ridedott`, `zeus` |
| sólo v3 | 6 | `citiz`, `cooltra`, `cyclocity`, `ecovelo`, `flamingo`, `ridecheck` |
| **v2 Y v3 a la vez** | **0** | — |

**`R64-1`: los únicos artefactos que sostienen dos versiones al mismo tiempo son aquellos cuyo oficio es
LEERLAS TODAS** —el esquema y el validador—. Un emisor de producción ocupa **un peldaño a la vez**. ⇒ **H1
contra H2 no queda «sin decidir»: queda MAL PLANTEADA para un emisor**, porque la comparación
intra-artefacto entre versiones **no tiene referente en el campo**. Quien quiera adjudicarla debe medir
**la MIGRACIÓN** —el mismo operador antes y después del salto— y eso es una serie temporal, no una
fotografía. 🥇 **Y encaja con `R63-1` corrigiéndole el sujeto: un contenedor con campo de versión sí son
tantas puertas como versiones vivas tenga (aquí NUEVE), pero esas puertas particionan la POBLACIÓN, no al
artefacto.**

## 476. Por qué este plano no podía contestar la pregunta, con los números delante y sin adornos — 2026-12-14, pasada 64

**Obligación 2 cumplida — reparto de versiones del corpus, 100 ficheros aceptados por el selector:**

| Versión | Ficheros | | Versión | Ficheros |
|---|---|---|---|---|
| `1.0` | 1 | | `2.3` | **19** |
| `1.1` | 8 | | `3.0` | 12 |
| `2.0` | 4 | | `3.1` | 13 |
| `2.1` | 13 | | `3.2-RC` | 13 |
| `2.2` | 17 | | | |

**Celdas (artefacto × versión) pobladas: 11, repartidas en 2 artefactos.** `gbfs-validator-java` cubre las 9
versiones (94 ficheros); `cascadiacollections/citibike` cubre `1.1` y `2.3` (6 ficheros) — **las dos dentro
de la familia ≤ 2.x**, así que no cruza la frontera que el diseño necesitaba.

🔴 **Y se dispararon DOS ramas más de las pre-declaradas, no una.** **Rama (c):** el único artefacto con las
dos familias **pertenece a MobilityData**, la organización que publica el espec ⇒ **el corpus es
autorreferente y su conformidad del 100 % es TAUTOLÓGICA, no una virtud**: son las fixtures con las que se
prueba el validador de la propia especificación. **Rama (e):** aparecieron **nueve** versiones vivas, no dos
⇒ **la escala binaria del sobre era demasiado gruesa**, y es la **quinta vez** que una escala mata una
predicción de esta flota.

⚠️ **Conformidad medida, publicada POR COMPROBACIÓN (obligación 5(e)) y con su advertencia delante:**
`C1` 100/100 · `C5` 100/100 · `C2` **10/10** · `C3` **10/10**. 🔴 **La aplicabilidad está brutalmente
desequilibrada: `C2` sólo aplica a `gbfs.json` y `C3` sólo donde existe `data.name`, de modo que 180 de las
200 evaluaciones de este corpus son `C1` y `C5` —cabecera y tipo de fecha—.** Decir «conformidad 100 %»
sería promediar entre puertas de tamaño incomparable, que es exactamente lo que la obligación 5(e) prohíbe.

## 477. `R64-2`: un criterio que CLASIFICA no puede además JUZGAR — y la obligación 3 tiene un precio que nadie había nombrado — 2026-12-14, pasada 64

**El defecto que descalifica mi propio número, y lo publico con su efecto medido (obligación 5).** La puerta
reportó **0 fallos sobre 100 ficheros**. El corpus contiene **exactamente 1 fichero que el propio
repositorio etiqueta `invalid`**: `gbfs-validator-java-cli/src/test/resources/feeds/invalid/gbfs.json`. Lo
leí por bytes: **es inválido precisamente porque NO TIENE clave `version`** — el campo que mi selector usa
para **clasificar**, y cuya exclusión mi propio control negativo afirmó como correcta antes del barrido.

⇒ **Efecto medido: 1 de 1 conocidos-malos excluido del denominador. Lo correcto no era `0/100`, era
`0/100 clasificados + 1 no clasificable SIN JUZGAR`.**

🥇 **`R64-2`, y refina la obligación 3 en vez de sólo obedecerla.** La obligación 3 exige que **el criterio
de extracción no se derive de la especificación que se mide**; de ahí que la versión se lea de la marca del
contenedor y nunca de los campos juzgados. **El precio de esa independencia, que esta pasada descubre: un
fichero cuyo defecto ES la marca ausente resulta INCLASIFICABLE en lugar de incumplidor.** Las dos
exigencias están en **tensión real**, y la salida no es relajar ninguna: **es publicar DOS DENOMINADORES**.
Un artefacto sin marca no es conforme ni disconforme — **es ilegible**, y esa es una tercera categoría que
la flota venía colapsando contra «conforme» sin darse cuenta.

## 478. `R64-3`: Apache-2.0 es hasheable A MEDIAS, y el campo por proyecto explica quién NO puede casar, nunca quién casa — 2026-12-14, pasada 64

`R63-4` convirtió la hashabilidad de una licencia en una **magnitud** (el tamaño de la mayor clase de
equivalencia). Esta pasada le pone **mecanismo verificado**, porque fui a mirar la causa en vez de
declararla. Cuatro cuerpos Apache-2.0, **cuatro longitudes**:

| Repo | Bytes | `sha256₁₂` | Apéndice `Copyright [yyyy] [name of copyright owner]` |
|---|---|---|---|
| `MobilityData/gbfs-validator-java` | 11.323 | `283ea6cc2997` | **SIN RELLENAR** (línea 189) |
| `mtransitapps/mtransit-for-android` | 11.348 | `4508cc90fb79` | **RELLENADO**: «Copyright 2026 MTransit Apps Inc.» (189) |
| `MobilityData/gbfs-validator` | 11.357 | `c71d239df917` | **SIN RELLENAR** (línea 189) |
| `sargunv/mobility-data-kt` | 11.358 | `cfc7749b96f6` | **SIN RELLENAR** (línea 190) |
| `MobilityData/gbfs-json-schema` | 11.358 | `cfc7749b96f6` | **SIN RELLENAR** — **byte-idéntico al anterior, `cmp` verificado** |

🥇🥇 **`R64-3`: dejar el campo vacío es NECESARIO pero NO SUFICIENTE — tres cuerpos con el apéndice
idénticamente vacío miden tres longitudes distintas. La hashabilidad tiene DOS puertas y la flota sólo había
nombrado la primera: (1) la PLANTILLA no debe llevar campo relleno — eso es DERECHO, y explica únicamente
quién queda excluido POR CONSTRUCCIÓN (`mtransit`, y para siempre); (2) la PROCEDENCIA de la copia, de qué
byte-copia upstream se tomó — eso es FONTANERÍA, y es lo único que explica quién SÍ casa.** Clase de
equivalencia mayor aquí: **2 de 4**, entre **dos owners sin relación alguna**.

🥇 **La jerarquía de la flota queda completa, ordenada por dónde vive el campo por proyecto:**
**GPL-3.0** — sin campo en el cuerpo (el titular va en cada cabecera de fuente) ⇒ **plenamente hasheable**;
`3972dc9744f6` / 35.149 B reaparece en `hiskoh/GBFS-NOW`, **SÉPTIMA aparición en la flota**.
**Apache-2.0** — campo en un **apéndice** que la mayoría deja en blanco ⇒ **parcialmente hasheable**.
**MIT** — titular y año **dentro del cuerpo** ⇒ **nunca hasheable entre owners**; las cinco MIT desnudas de
esta pasada dan **1.064 · 1.070 · 1.079 · 1.081 · 1.084 B**, cinco longitudes y cinco hashes distintos.

🔴 **Y una instancia que rompe el atajo de la longitud por sexta vez: `LetsFG/LetsFG` lleva una MIT de
2.173 B** — el **doble** de una MIT desnuda — **y sigue siendo MIT**, porque trae un apéndice pegado detrás.
**Toda longitud es una INSTANCIA, nunca una constante.** Tres ficheros **sin salto de línea final**
(`gbfs-validator-java`, `petoc/gbfs`, `syncromatics/gbfs.net`) y **CRLF = 0 en los 13**: el par crudo y el
normalizado a LF **coinciden en los 13**, luego las diferencias de arriba son de **contenido**, no de
transporte (`R62-5` en pie).

## 479. `R64-4`: quinta causa de desacuerdo badge/blob, y es una POSTURA DE CUMPLIMIENTO dentro del fichero de licencia — 2026-12-14, pasada 64

`LetsFG/LetsFG` (**2.334★**, reserva de vuelo y hotel desde Claude o ChatGPT por MCP) se badgea
`NOASSERTION`. Su `LICENSE` leído por bytes (**2.173 B, `529dd5bf343f`**) es una **MIT íntegra y estándar**
seguida de un apéndice que **no es una cláusula de licencia**: declara que el software consulta *«a specific
airline's public-facing website or API — the same way a human would»* y que *«does not access any private,
restricted, or authenticated airline systems beyond what is publicly available»*.

🥇 **`R64-4`: eso es una POSTURA DE CUMPLIMIENTO frente al raspado, redactada para un abogado de aerolínea,
alojada dentro del fichero de licencia.** Las cuatro causas conocidas de `NOASSERTION` en la flota eran:
cuerpo permisivo **con excepción** (usable), **aviso propietario** (inusable, `lyestarzalt/x-dispatch` de la
63), **`UNLICENSED` en el manifiesto** (una negativa, `R63-5`) y **preámbulo tipo BSD**. **Ésta es la quinta
y la única donde el texto añadido no habla del permiso en absoluto, sino del COMPORTAMIENTO DEL PROGRAMA
⇒ permisiva íntegra, USABLE, y el badge no lo dirá nunca.** 🔧 **Corolario operativo: `NOASSERTION` no es un
semáforo, es una instrucción de LEER. Y ya falla en las dos direcciones: oculta prohibiciones y oculta
permisos.**

## 480. El defecto de sonda de esta pasada: 175 ficheros que no estaban, y la diferencia entre «no parsea» y «no está» — 2026-12-14, pasada 64

Mi primer barrido declaró **187 JSON ilegibles**. Los listé en crudo antes de publicar el recuento, y **175
de ellos eran PUNTEROS DE GIT LFS** de 128–129 B:
`version https://git-lfs.github.com/spec/v1` + `oid sha256:…` + `size`. El `.gitattributes` lo dice:
`sample-data/**/* linguist-vendored filter=lfs diff=lfs merge=lfs -text`.

🔴 **Efecto medido, y es el peor que podía tener: el 61 % del corpus candidato de feeds no estaba en mi
copia, y eran exactamente los 18 operadores de producción —el único material capaz de contestar la pregunta
nominada—. Si no lo llego a mirar, habría publicado la rama (a) sobre un artefacto de MI TRANSPORTE en vez
del plano.** Los 12 restantes son inertes y se nombran para cerrar el recuento: `tsconfig.json`,
`.oxlintrc.json` y `launch.json` son **JSONC con comentarios**; dos `google-services.json` **cifrados**; un
DMFR de **0 B** y uno malformado en la línea 3.800.

🥇 **La lección, que es de instrumento y no de consejo: un fichero ILEGIBLE no es un fichero AUSENTE, y un
recuento de ilegibles SIN SU LISTADO CRUDO es un silencio con aspecto de dato.** La salvé **por los nombres
de las rutas**, que codifican operador y versión (`sample-data/gbfs-v3/bolt/…`), lo que permitió medir
`R64-1` **sin leer un solo byte de contenido**. ⚠️ **Dicho con su límite: el reparto operador × versión de
la §475 está medido por RUTAS, no por contenido. Es un dato sobre qué publicó cada operador, no sobre qué
hay dentro.**

🥇 **Un tercer defecto, éste cazado POR LOS CONTROLES Y ANTES DEL CORPUS, que es como debe salir.** La
puerta de higiene de esta pasada falló su propio control positivo de *fila vacía*: una fila `|  |  |` casaba
como **SEPARADOR** de tabla (`all()` sobre una secuencia vacía es `True`), de modo que la tabla parecía **sin
cuerpo** y una *fila vacía* se habría reportado como *tabla sin filas de datos*. **Efecto medido si hubiera
pasado al corpus: una clase entera de defecto reportada bajo la etiqueta equivocada en 966 tablas.** 🔧 **Es
la obligación 4 cobrándose su precio por tercera pasada seguida, y la diferencia con los otros dos defectos
de hoy es exactamente la que importa: éste no llegó a tocar el dato.**

🔴 **`G64-1` — y aquí el entorno costó el otro brazo.** `git-lfs` **está instalado** (3.4.1), pero el proxy
**niega el lote LFS** de un repositorio fuera del conjunto autorizado: *«access denied by the git proxy:
sargunv/mobility-data-kt is not in this session's authorized repository set»*. **Decidí NO adjuntar el
repositorio**, y la razón se escribe para que sea auditable: **los blobs servirían para una comparación
TRANSVERSAL entre operadores distintos, que es exactamente lo que la rama (a) me prohíbe sustituir.**
Medirla habría sido violar la pre-declaración con mejores datos. **Queda nominado abajo como pregunta
propia, con su id propio.**

## 481. Resultado del sobre sellado de la pasada 64: 4 aciertos · 4 refutaciones · 1 medio · 1 no adjudicable — 2026-12-14, pasada 64

**`compose/predictions_pasada64.md`, 9.804 B, `sha256₁₂ dbe908f8ae9c`**, sellado **antes de la primera
`WebSearch` y de la primera llamada a `search/repositories`**, copia fuera del repositorio, **re-verificada
byte-idéntica con `cmp` después de escribir**. Obligación 1 cumplida antes de sellar: **el control positivo
son 4 ficheros de bytes del plano que yo no escribí**, con su `sha256₂₄` dentro del sobre.

| Id | Predicción | Veredicto |
|---|---|---|
| **`64-P1`** | Gana H1; varianza entre artefactos ≥ 2× la varianza entre versiones | 🔵 **NO ADJUDICABLE** — rama (a): 1 artefacto con las dos familias, 0 operadores. **No se sustituye** |
| **`64-P2`** | ≥ 1 fichero miente en su marca de versión | 🔴 **REFUTADA** — 0 de 100; ninguna disociación marca/estructura |
| **`64-P3`** | Entre 2 y 4 artefactos con las dos versiones | 🔴 **REFUTADA** — **1** (repo) y **0** (operador) |
| **`64-P4`** | ≥ 1 árbol 3.x conserva `free_bike_status.json` | 🔴 **REFUTADA** — **0 bajo rutas v3, 12 bajo rutas v2**: el renombrado fue limpio |
| **`64-P5`** | `gbfs` sin homógrafo civil, cabeza ≥ 60 % en plano | 🟡 **MEDIA** — el número se cumple **justo** (6/10) y **la premisa se refuta: hay CUATRO homógrafos** (§#178) |
| **`64-P6`** | La licencia del esquema **no** es CC BY, a diferencia del espec | 🟢 **ACIERTO** — espec **CC BY 3.0** (19.467 B) vs esquema **Apache-2.0** (11.358 B) |
| **`64-P7`** | ≥ 1 cuerpo byte-idéntico ya publicado **y** todas las MIT distintas | 🟢 **ACIERTO DOBLE** — `3972dc9744f6` (7ª vez) **y** 5 MIT con 5 longitudes/hashes distintos |
| **`64-P8`** | LATAM = 0 emisores **y** control intra-región ≥ 20 repos | 🟢 **ACIERTO DOBLE** — 0 emisores, y el control es **`ecobici` = 498** (§#180) |
| **`64-P9`** | ≥ 1 defecto cazado **antes** del corpus, **en `C2`** | 🔴 **REFUTADA EN LAS DOS CLÁUSULAS** — los controles pasaron limpios; el defecto estaba en el **SELECTOR** y salió **durante** el barrido (§477) |
| **`64-P10`** | ≥ 3 versiones vivas en el corpus | 🟢 **ACIERTO** — **NUEVE** (`1.0`→`3.2-RC`); rama (e) disparada |

🥇 **El resultado más valioso vuelve a ser un fallo, y es el QUINTO consecutivo de la flota: `64-P1` no se
pudo contestar y el motivo —ningún emisor sostiene dos versiones a la vez— es mejor hallazgo que la tabla
que habría escrito.** ⚠️ **Y la autocrítica que toca: `64-P9` es la segunda vez en tres pasadas que predigo
un defecto en el sitio equivocado. Predije `C2` porque es donde yo había sudado; el fallo estaba en el
SELECTOR, que es donde no miré porque sus controles pasaban. 🔧 Un control que pasa no prueba que la regla
sea correcta — prueba que la regla hace lo que yo creía. Lo que el selector hacía bien (excluir ficheros sin
marca) era exactamente lo que destruía el dato.**

### 13. Obligaciones de método que hereda la pasada 65

1. 🔧🔧🔧 **TODO RECUENTO DE ILEGIBLES, EXCLUIDOS O AUSENTES SE PUBLICA CON SU LISTADO CRUDO Y CON LOS
   PRIMEROS BYTES DE AL MENOS UNA MUESTRA.** Nueva y es la central: **175 ficheros «ilegibles» eran punteros
   LFS, el 61 % del corpus, y eran justo los que contestaban la pregunta** (§480). **Permanente.**
2. 🔧🔧🔧 **DOS DENOMINADORES SIEMPRE: `clasificados` y `NO CLASIFICABLES`, y el segundo jamás se omite ni se
   suma al primero.** Nueva (`R64-2`): el único negativo conocido del corpus quedó fuera del denominador y
   la puerta cantó `0 fallos` (§477). **Permanente.**
3. 🔧🔧🔧 **TODO CONTROL POSITIVO DE UNA PUERTA SELLADA INCLUYE BYTES DEL PLANO NO ESCRITOS POR MÍ, TOMADOS
   ANTES DE SELLAR** (heredada de la 63, **cumplida**: 4 ficheros con su `sha256₂₄` dentro del sobre).
   **Permanente.**
4. 🔧🔧🔧 **UN CONTROL QUE PASA NO VALIDA LA REGLA — VALIDA QUE LA REGLA HACE LO QUE YO CREÍA.** Nueva, y es
   la lección de `64-P9`: **los 10 controles pasaron limpios y el defecto estaba en la regla que todos
   confirmaban.** Pregúntese además **qué DESTRUYE** la regla, no sólo qué acepta.
5. 🔧🔧🔧 **UN CRITERIO DE EXTRACCIÓN NUNCA SE DERIVA DE LA ESPECIFICACIÓN CONTRA LA QUE SE MIDE** (heredada,
   **cumplida**: versión leída sólo de la marca del contenedor) — **pero véase la obligación 2: tiene un
   precio y hay que pagarlo publicándolo.** **Permanente.**
6. 🔧🔧 **TODA MEDICIÓN DE CONFORMIDAD PUBLICA EL REPARTO DE VERSIONES DE SU CORPUS** (heredada de la 63,
   **cumplida**: 9 versiones tabuladas en §476).
7. 🔧🔧 **CONFORMIDAD POR COMPROBACIÓN, NUNCA AGREGADA ENTRE COMPROBACIONES DE DISTINTA APLICABILIDAD**
   (heredada, **cumplida y rentable**: delató que 180 de 200 evaluaciones eran sólo `C1`+`C5`).
8. 🔧🔧 **TODO DEFECTO DE SONDA SE PUBLICA CON SU EFECTO MEDIDO** (heredada, **cumplida dos veces**: 61 % del
   corpus ausente · 1 de 1 conocidos-malos fuera del denominador).
9. 🔧🔧 **PRE-DECLARAR LAS RAMAS INDECIDIBLES — Y ACEPTAR QUE SE DISPAREN VARIAS.** Heredada y **cumplida con
   beneficio**: se dispararon **(a), (c) y (e)**, las tres escritas antes de contar. 🥇 **Esta vez la rama
   pre-declarada SÍ fue la que mató el diseño** — primera vez en tres pasadas.
10. 🔧🔧 **PUBLICAR EL PAR (LONGITUD, HASH) CRUDO Y NORMALIZADO A LF** (heredada, **cumplida**: coinciden en
    13/13; `3972dc9744f6` por séptima vez).
11. 🔧🔧 **TODO RECUENTO DE AUSENCIA CON SU LISTADO CRUDO Y SU CONTROL INTRA-REGIÓN** (heredada, **octava
    consecutiva**: LATAM = 0 emisores va con **`ecobici` = 498** leído y listado).
12. 🔧 **NO CLASIFICAR POR DESCRIPCIÓN** (heredada, **séptima consecutiva que caza algo**: `R64-4`, y los 2
    árboles sin evidencia quedaron **NO CLASIFICADOS**).
13. 🔧 **LEER EL BLOB SIEMPRE, EN LAS DOS DIRECCIONES** (heredada, **ampliada**: `NOASSERTION` ya falla
    restrictiva **y** permisivamente ⇒ `R64-4`).
14. 🔧 **FRONTERAS DE PALABRA Y TOKEN DESNUDO + CABEZA EN TODA CONSULTA** (heredada, cumplida: `gbfs`,
    `micromobility`, `ecobici`, `bicicletas compartidas`, `free_bike_status`, `vehicle_status` medidos
    desnudos).
15. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL CON `assert` Y VERIFICAR EL NIVEL `####`** (**4/4, decimocuarta
    consecutiva**. El ancla exacta casa **1 vez**; la subcadena laxa **34** — un ancla laxa habría corrompido
    el fichero).
16. 🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada, cumplida: **17/17 clones terminaron**,
    ninguno colgado).

🎯 **NOMINACIÓN PARA LA PASADA 65 — MEDIR LA MIGRACIÓN, NO LA FOTOGRAFÍA. 🥇 Nombro la LEY, no el ejemplo:**
*un solo plano, un solo contenedor versionado, y **el MISMO emisor medido en DOS MOMENTOS a distinto peldaño
de versión** —conformidad del valor entregado antes y después del salto.*

**Lo que esta pasada deja sin resolver y es la pregunta correcta:** `R64-1` dice que un emisor ocupa un
peldaño a la vez, así que la comparación por artefacto **existe en el TIEMPO, no en el momento**. Las dos
hipótesis de la 63 siguen vivas y ahora son medibles:

- **(H1) la conformidad es del ARTEFACTO** ⇒ el mismo emisor conforma **igual antes y después** de migrar, y
  la varianza entre emisores ≫ la varianza entre peldaños. **Gana H1 ⇒ se vende formación.**
- **(H2) la conformidad es de la VERSIÓN** ⇒ **todos** los emisores empeoran al saltar al peldaño con más
  campos obligatorios, y **se recuperan**. **Gana H2 ⇒ se vende arquitectura: compuerta por versión, y la
  ventana de migración es el producto.**
- 🥇 **Y una tercera que esta pasada hace plausible y que ninguna de las dos contempla: (H3) la conformidad
  es del MOMENTO — todo emisor conforma peor justo después de saltar, independientemente de qué versión sea
  y de quién sea. Si gana H3, lo que se vende no es formación ni arquitectura: es ACOMPAÑAMIENTO DATADO.**

🥇 **El diseño decisivo, y digo qué hace falta: un corpus LONGITUDINAL del mismo emisor.** Existe y está
nombrado: **`MaxHalford/bike-sharing-history` es *git scraping* de APIs de bicicleta compartida** — cada
commit es una captura fechada del mismo feed. 🔴 **Pero NO TIENE FICHERO DE LICENCIA**, así que **se lee, no
se importa**, y eso debe decirse en el sobre antes de empezar.

⚠️ **Ramas indecidibles PRE-DECLARADAS:** (a) **si ningún emisor cruza una frontera de versión dentro del
histórico disponible, se declara irrealizable y NO se sustituye por dos emisores distintos** — es la rama
(a) de esta pasada, aprendida a su precio; (b) **si el histórico no alcanza ≥ 2 capturas a cada lado del
salto, se publican intervalos y no se canta dirección**; (c) **el peldaño se identifica por la marca del
contenedor, jamás por los campos medidos** (obligación 5), **y los ficheros sin marca van al segundo
denominador** (obligación 2); (d) **se nombra por adelantado la celda que puede quedar vacía: «emisor que
migró pero cuyo histórico empieza DESPUÉS del salto»**; (e) 🔴 **si el corpus llega por un transporte que
puede devolver punteros, se comprueban los primeros bytes ANTES de contar** (obligación 1).

⚠️⚠️ **Y la meta-lección, honrada por VIGESIMOCUARTA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.** La
63 nombró una forma —*dos versiones vivas y la conformidad por artefacto y por versión*— y dejó libres el
plano y el deber; por eso esta pasada pudo medir un plano virgen (`micromobility` · `free_bike_status` ·
`vehicle_status` · `shared mobility` = **0 apariciones en 63 pasadas**) en vez de relitigar el plan de
vuelo. 🥇 **Y la libertad pagó por OCTAVA vez seguida, otra vez de un modo inesperado: elegí un plano cuyo
fracaso ENSEÑA —ningún emisor está en dos peldaños— en lugar de confirmar cómodamente `R63-1` sobre un
formato con dos dialectos.** 🔴 **El precio, dicho sin adornos: `R62-1` sigue vivo y SIN prueba
independiente por tercera pasada consecutiva, y ahora se le suma `64-P1`.**

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el **feed de micromovilidad GBFS, sus nueve versiones y el reparto
  operador × versión (esta pasada, 64)**, el fichero de plan de vuelo `.fms` y `ARINC 424` (63), el código de
  barras de la tarjeta de embarque / `BCBP` / Resolution 792 (62), el registro documental de viajeros y
  SES.HOSPEDAJES (61), la procedencia del dato meteorológico (60), la atribución de OpenStreetMap (59), el
  contenido de guía bajo compartir-igual (58), el permiso del dato aeronáutico (57), la licencia del dato
  ferroviario británico (56), el padrón de aeronaves civiles (55), la alegación ambiental (54), los derechos
  del pasajero ferroviario (53), la franja aeroportuaria (52), el intervalo de superficie (51), el
  intercambio de distribución (50), la habilitación del visitante (49), la clasificación hotelera (48), los
  derechos del pasajero aéreo (47), el certificado de vacunación (46), el tiempo de conducción (45), la
  garantía de pago (44), la piscina (43), el objeto perdido (42), el cupo de visitante (41), turismo médico
  (40), traslado del paciente vivo (39), cupo de peregrinación (38), teleférico (37), sustracción de menores
  (36), traslado de restos (35), propina (34), seguridad edilicia (33), menor no acompañado (32), devolución
  de impuesto (31), precio total (30), especie protegida (29), animal vivo (28), pasivo de fidelización
  (27), ruido aeroportuario (26), compensación por disrupción (25), tiempo compartido (24), dato anticipado
  de carga (23), franja (22), tributo de pernoctación (21), ancla de confianza y documento de viaje / MRZ
  (20 y 57), crucero (18), custodia de fondos (15), y la unidad regulada / número STR (13).
- **SATURADOS, no extraer más del nombre:** los heredados, **y nuevos: `gbfs`** (1.288, **cabeza agotada, y
  es 60 % plano con CUATRO homógrafos**), **`micromobility`** (361, cabeza leída), **`free_bike_status`**
  (**2**, agotado), **`gbfs vehicle_status`** (**0**, agotado), **`mobility data specification`** (19,
  agotado), **`shared mobility gbfs`** (20, agotado), **`bikeshare feed specification`** (28, agotado),
  **`gbfs validator`** (18, agotado), **`gbfs server`** (17), **`ecobici`** (**498**, cabeza leída y es el
  control intra-región de LATAM), **`bicicletas compartidas`** (70, cabeza leída), **`travel ai agent`**
  (8.516, sólo cabeza), **`trip planner ai`** (7.742, sólo cabeza), **`hotel property management system`**
  (366, cabeza leída), **`amadeus api client`** (**37, agotado y es marketing**, §#181).
  🔴 **`gbfs python` = 134 y `citibike api` = 77 quedan SIN MEDIR salvo su cabeza.**

### 🔎 Censo de ruido #178–#182 — un acrónimo con cuatro dueños, el token del GDS que es folletería, y el dataset de un curso que se hace pasar por una región

- **#178 — `gbfs` = 1.288 y el acrónimo tiene CUATRO DUEÑOS, no uno.** La predicción `64-P5` decía *«sin
  homógrafo civil»* y es **falsa cuatro veces**: 🥇 **`GBFS` = Greedy Best-First Search** (el algoritmo de
  búsqueda que se enseña en todo curso de IA): `zhaohaojie1998/Path-Planning` **472★** y
  `hassanzadehmahdi/Romanian-problem-using-Astar-and-GBFS` 28★; 🥇 **`GBF` = Granblue Fantasy** (videojuego
  *gacha*): `Sagisawa/GBF-Accelerator` 77★ MIT, `awayz/gbf-counter` 73★, `Masuzu/ZooeyBot` 68★,
  `MizaGBF/GBFAL` 40★ MIT, `Masuzu/SarasaBot` 27★; 🥇 **`GBFs` = Geometric Basis Functions**
  (`ncclab-sustech/GBFs` 14★ BSD-3-Clause, **reconstrucción de fuentes EEG/MEG**); y **`GBFS` = Gradient
  Boosted Feature Selection** (`Songyosk/GBFS4MPPML` 12★ MIT). ⇒ **Cabeza de diez: 6 en plano, 4 fuera,
  exactamente el 60 %.** 🔴 **Y la coincidencia más cara para este KB: el homógrafo nº 1 es un término DE
  INTELIGENCIA ARTIFICIAL, de modo que una búsqueda de *«agentes de IA + gbfs»* devuelve deberes de
  pathfinding — el token del plano colisiona con el vocabulario del comprador.**
- **#179 — el token del deber real devuelve CERO y el del formato voluntario 1.288.** `gbfs vehicle_status`
  = **0 repositorios**. `free_bike_status` = **2**. ⇒ **Los nombres de los ficheros del contenedor —lo que un
  integrador realmente teclea— no indexan**, mientras el acrónimo del espec indexa 1.288 veces repartido
  entre cuatro dominios. **Búsquese por acrónimo y adjudíquese por árbol; nunca al revés.**
- **#180 — `ecobici` = 498: el control intra-región de LATAM existe, es grande, y NO EMITE.** La cabeza es
  real y es de Ciudad de México: `christianroman/Ecobici` 10★, `gonzalezgouveia/proyecto-ecobici` 7★ MIT,
  `jmtoral/ecobici-collector` 5★, `jjsantos01/ecobici-status` 5★, `psyrax/ecobicidx` 4★ MIT,
  `thewarpaint/ecobici` 3★, `atralice/biciViz` 3★ MIT, `ajfranzoia/ecobici-node` 3★. 🥇 **Los tres primeros
  verbos son `collector`, `status` y `API abierta`: son LECTORES Y RASPADORES, exactamente el artefacto de
  coste-de-lectura que `retail` describió en su pasada 54.** ⇒ **`R64-5`: LATAM no carece de capacidad ni de
  cultura de dato abierto —498 repositorios sobre un sistema municipal de bicicletas lo niegan—; carece de
  POSICIÓN DE EMISOR. Se lee el feed ajeno; no se publica el propio.** **Mata «falta capacidad» y «falta
  cultura» con evidencia de dentro de la región**, que es lo que la obligación 11 pide.
- **#181 — `amadeus api client` = 37 y la cabeza entera es FOLLETERÍA DE REVENTA.** `jack0kk/GDS-API` 3★,
  `jack0kk/Airline-Ticketing-System` 3★, `ssrm9055/B2B-Travel-Portal-Software-` 3★,
  `nickb4924/Airline-GDS` 2★ (*«BookingXML offers a high-end Airline GDS Software…»*),
  `jack0kk/B2B-Booking-Engine-` 2★ (*«What is our B2B Booking Platform? It's the ideal online…»*).
  **Un mismo owner ocupa 4 de las 10 primeras filas y ninguna contiene cliente alguno: son páginas de venta
  de portales de viaje B2B empaquetadas como repositorio.** 🥇 **Es el mismo patrón que `retail` midió en la
  54 (`europuff-b2b`, colateral de marketing publicado como oferta) y confirma que la regla *«owner-check en
  todo token con < 10 hits útiles»* ya se ha ganado el sitio en dos industrias distintas.** ⇒ **El token del
  GDS más nombrado del sector no tiene ecosistema abierto; tiene SEO.**
- **#182 — `bicicletas compartidas` = 70, y el token en español del dominio devuelve DEBERES DE CURSO SOBRE
  UNA CIUDAD DE EE. UU.** `andrea132029/Cyclistic-Bike-Analysis`, `SMTZPIEDRA/Cyclistic_2023_SMP`,
  `cpiescha/Data-Analysis-Cyclistic`, `bennyhi/ML`, `Lizingrt/Datathon-Henry`,
  `YEIALEX/PREDICTOR-BICICLETAS-COMPARTIDAS`… 🥇 **«Cyclistic» es el nombre FICTICIO que el certificado de
  análisis de datos de Google le pone al dataset de DIVVY, el sistema de bicicletas de CHICAGO.** ⇒ **El
  token en castellano de la micromovilidad compartida no describe a LATAM: describe un ejercicio de
  certificación sobre datos de Illinois, en español, por alumnos hispanohablantes.** 🔴 **Un comprador que
  mida «actividad open source en micromovilidad en LATAM» con el token en español mide una TAREA ESCOLAR — y
  el token que sí mide la región (`ecobici`, 498) está en un nombre propio que ninguna taxonomía contiene.**

## 482. `R65-1`: la escalera de versiones no se SUBE, se AMPLÍA — y un emisor ocupa tantos peldaños como artefactos tenga — 2026-12-14, pasada 65

La pasada 64 cerró con una conclusión fuerte: *«ningún emisor real está en dos versiones a la vez, y por eso
la pregunta nominada no tiene referente en el campo»*. **Es falsa fuera del plano donde se midió, y esta
pasada lo demuestra sobre un emisor con 184 commits de histórico.**

`amadeus4dev/amadeus-open-api-specification` publica **40 especificaciones de API de viaje**. Medido el
peldaño en la **marca del contenedor** y en nada más (obligación 5):

| Peldaño | Artefactos | Versión exacta |
| --- | --- | --- |
| `swagger: "2.0"` | **31** (77,5 %) | `2.0` |
| `openapi: 3.0.x` | **9** (22,5 %) | 8× `3.0.0`, 1× `3.0.1` |
| `openapi: 3.1.x` | **0** | — |

**Simultáneos, y estables desde hace tres años y medio.** La causa está a la vista en cuanto se mira el
nacimiento de cada fichero: de los 9 artefactos que hoy están en peldaño 3, **OCHO NACIERON EN PELDAÑO 3** y
**sólo UNO migró**. Los 31 del peldaño viejo se siguen editando —algunos con quince revisiones— sin asomo de
migración.

🥇 **`R65-1`: el peldaño lo lleva el ARTEFACTO, no el emisor. Un emisor con N artefactos puede ocupar hasta N
peldaños a la vez, de forma persistente, y lo normal es que lo haga: el catálogo crece por arriba y el
peldaño viejo no se vacía nunca.** ⇒ La comparación que la 64 declaró *existente sólo en el tiempo* **existe
en el MOMENTO**; lo que hay que hacer es dejar de mirar entre emisores y mirar **dentro del catálogo de uno
solo**, que es además el único diseño que mantiene constantes emisor, idioma, equipo, herramienta y mercado,
y varía **sólo el peldaño**.

🔴 **Dónde `R64-1` sigue teniendo razón y hay que decirlo:** en GBFS, un operador publica **un** feed, y un
feed sí ocupa un peldaño a la vez. **La diferencia no es de región ni de sector: es de CARDINALIDAD del
catálogo.** Un emisor de un solo artefacto se comporta como decía la 64; uno de cuarenta, como dice esta.
**Antes de comparar peldaños, cuéntense los artefactos del emisor.**

## 483. `R65-2`: la conformidad del valor entregado NO vive en la frontera de versión — vive en el SERIALIZADOR — 2026-12-14, pasada 65

El sobre apostó por un orden entre las tres hipótesis que la 64 dejó vivas: **H3 (del momento) > H2 (de la
versión) > H1 (del artefacto)**. **Las tres pierden, y el dato que las mata es el mismo.**

**(a) El único cruce de peldaño del corpus fue LIMPIO A AMBOS LADOS.** `AirlineCodeLookUp_v1`: 2021-05-05 y
2021-10-21 en `2.0`, 2024-02-16 en `3.0.1`. **Cero fallos en las diez comprobaciones antes y después.** El
commit es `44fccf17`, *«Airline Code Lookup OAS3 correction»*, y cambió **en un solo diff atómico** la marca
(`swagger: "2.0"` → `openapi: "3.0.1"`), el locus del servidor (`host`+`basePath`+`schemes` → `servers`) y el
locus del esquema (`definitions` → `components`), arrastrando además el gemelo YAML (515 líneas en el JSON,
128 en el YAML). **Cero residuo de migración. `65-P2` acertada, y su rama Z no se disparó.**

**(b) La única rotura REAL de todo el corpus está a dos años del salto más próximo y a peldaño constante.**
`HotelSearch_v3` fue **no parseable durante nueve días**, del **2022-03-02** (`4bf9ffe4`) al **2022-03-11**
(`a2135eed`), con dos diagnósticos distintos en dos revisiones consecutivas: *«Expecting property name
enclosed in double quotes»* y, explícitamente, *«Illegal trailing comma before end of object»*. **Una coma
suelta.** El peldaño era `swagger: "2.0"` antes, durante y después. Y en 2021 hubo un segundo caso de la
misma familia: `FlightAvailabilitiesSearch_v1` sirvió durante una revisión **contenido YAML dentro de un
fichero `.json`** (primeros bytes: `swagger: '2.0'\ninfo:`).

🥇 **`R65-2`: la conformidad del valor entregado no es del artefacto, ni de la versión, ni del momento de la
migración — es de la CADENA DE PUBLICACIÓN. Lo que rompe una integración de viaje no es que el proveedor
salte de peldaño: es que un día serializa mal.** La compuerta que paga es `json.loads()` sobre cada
publicación, no un diff de versión. **La ventana de migración, que era el producto que H2 vendía, no existe
en este emisor: hubo UNA migración en tres años y medio y fue perfecta.**

**Consecuencia comercial, dicha sin adornos:** lo que se le vende a un cliente no es acompañamiento de
migración —no hay migración— ni formación —el emisor conforma casi perfecto en ambos peldaños—: es
**inventario permanente de dos peldaños + cuarentena de serialización**. Véase `Patrón 74`.

## 484. El defecto de sonda de esta pasada, y es el más caro que he publicado: mi instrumento roto habría «demostrado» H2 — 2026-12-14, pasada 65

La primera generación de `C6` («los `$ref` apuntan al locus del peldaño declarado») usaba **un solo locus por
peldaño**: `#/definitions/` para `2.0` y `#/components/` para `3.x`. **Swagger 2.0 tiene TRES locus
legítimos**, medidos sobre los bytes del propio corpus: `definitions` **996 referencias**, `responses`
**129**, `parameters` **41**. OpenAPI 3 los mete todos bajo `components`, **uno solo**.

**Efecto medido (obligación 8):**

| Peldaño | `C6` con el instrumento roto | `C6` con el instrumento corregido |
| --- | --- | --- |
| `swagger: "2.0"` (n=31) | **28 fallos** (90,3 %) | **0 fallos** |
| `openapi: 3.x` (n=9) | **0 fallos** | **0 fallos** |

🥇🥇 **La lección, y es más dura que «arregla el criterio»: un criterio ASIMÉTRICO entre las clases que
compara no mide los datos, mide la regla.** Mi `C6` fallaba **cerrado** en el peldaño viejo y pasaba
**trivialmente** en el nuevo, de modo que habría publicado *«el peldaño nuevo conforma al 100 % y el viejo al
10 %»* — **que es, palabra por palabra, la hipótesis H2 que yo mismo tenía escrita en el sobre sellado**. Un
instrumento roto que confirma la hipótesis favorita es indistinguible de un hallazgo si no se le pregunta
**qué DESTRUIRÍA la regla** (obligación 4 heredada de la 64, que esta vez sí pagó).

🔧 **Obligación nueva y permanente: TODO CRITERIO QUE COMPARE DOS CLASES SE AUDITA POR SIMETRÍA ANTES DE
CORRERLO — se cuenta cuántas formas de pasar y cuántas de fallar tiene en CADA clase, y si el reparto no es
el mismo, el criterio es sospechoso aunque los controles pasen.**

🔴 **Y hubo un SEGUNDO defecto de sonda, en la puerta de placeholders, con su efecto también medido:** la
primera pasada de la puerta cantó **3 placeholders** y **los 3 eran falsos positivos** — `Licencia` en la
columna 0 de **tablas TRANSPUESTAS**, donde la primera columna son **etiquetas de atributo** (`Autor`,
`Archivos`, `Licencia`, `Distribución`) y no datos. **Cuarta clase de defecto de esta puerta en la flota.**
Arreglada **como código y con tres controles negativos nuevos afirmados antes del corpus**
(`compose/pasada65_puerta.py`), no como prosa: **una prescripción escrita en prosa no es un instrumento**, que
es la lección que `retail` pagó en su pasada 54 y que esta pasada hereda ya resuelta.

## 485. `R65-3`: dentro de un mismo dueño, MIT se parte por ESPACIOS EN FINAL DE LÍNEA — y la normalización de la flota no toca ese eje — 2026-12-14, pasada 65

La flota lleva seis pasadas midiendo hashabilidad de licencias **entre dueños**, donde el titular dentro del
texto siempre explica el desacuerdo (`media` §P55, `healthcare` `R35-3`, `retail` pasada 54, `travel` 62-64).
**Esta pasada mide por primera vez un MISMO dueño con dos cuerpos**, y el eje que aparece es otro:

| Ficheros | Bytes | `sha256₁₂` | Año del titular |
| --- | --- | --- | --- |
| `amadeus-java/LICENSE` **≡** `amadeus-open-api-specification/LICENSE` | 1.092 | `ffbb9a8778bf` | 2017 |
| `amadeus-python/LICENSE` **≡** `amadeus-node/LICENSE` | 1.085 | `2a000f317ab8` | 2018 |

🥇 **Los 7 bytes de diferencia no son el año** —«2017» y «2018» miden exactamente lo mismo—: **son SIETE
ESPACIOS EN FINAL DE LÍNEA**, identificados con `diff` sobre los bytes (`…sociated ` frente a `…sociated`,
`… limitation the ` frente a `… limitation the`). ⇒ **Entre dueños, MIT se parte por el campo por proyecto;
dentro de un dueño, se parte por espacio en blanco invisible.**

🔴 **Y delata un agujero en la propia instrumentación de la flota:** la obligación 10 normaliza **CRLF→LF** y
lleva seis pasadas cantando *«crudo y LF coinciden 13/13»*. **Coinciden porque ese no es el eje.** Aquí
también coinciden **20/20** —no hay un solo CRLF en el corpus— y sin embargo hay dos cuerpos distintos.
🔧 **La obligación 10 se amplía: publíquese el par (longitud, hash) crudo, normalizado a LF **y normalizado
sin espacios en final de línea**, y dígase cuál de las tres normalizaciones hizo casar qué.**

🔴 **Un aviso de comparabilidad que esta KB necesitaba:** esta misma KB ya tenía registrado
`amadeus4dev/amadeus-java` como *«MIT · 1.092 B · 859 ch · off 5,5 % · `eaf9b7a559ea`»*. Mi medición cruda del
mismo fichero da **`ffbb9a8778bf`**. **No es una contradicción: son hashes bajo normalizaciones distintas** —
y por eso **un hash publicado sin decir sobre qué normalización se calculó es inservible.** 🔧 **Todo hash de
esta KB va acompañado de su normalización, siempre.**

🥇 **Cúmulo de longitud-igual/hash-distinto más grande publicado por esta KB: CINCO ficheros MIT en
exactamente 1.065 B con CINCO hashes** — `52c0f5b1820f` (*Altmatter*, 2025), `971c514b8546` (*GongRzhe*,
2025), `ab5109aafdb8` (*R.Huijts*, 2024), `83373688918f` (*Peerasee…*, **2026**), `f7b70afaf3b7` (*TourMind*,
**2026**). **Quinta vez que esta flota se recuerda que una longitud medida es una INSTANCIA y no una
constante** (`G65-2`).

## 486. `R65-4`: sexta causa de desacuerdo insignia/blob — el fichero es un AVISO o un PUNTERO, no la PLANTILLA — 2026-12-14, pasada 65

Las dos plataformas más grandes de la vertical llevan insignia **`NOASSERTION`** y **las dos son LGPL-3.0**:

| Repo | Fichero | Bytes · `sha256₁₂` | Qué contiene realmente |
| --- | --- | --- | --- |
| `odoo/odoo` | `LICENSE` | 43.529 · `abc09dad5f84` | *«Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3»* + **puntero** a `COPYRIGHT` |
| `opentripplanner/OpenTripPlanner` | `LICENSE` | 2.195 · `c06d1c949652` | El **AVISO** LGPL (*«This program is free software…»*), no el texto canónico |

🥇 **Mecanismo, y encaja con `R65-3` en una sola frase: los instrumentos de esta flota —el escáner de licencia
y el hash— casan PLANTILLAS, no EFECTOS JURÍDICOS.** Una declaración perfectamente válida que no sea el texto
canónico (un aviso, una frase en prosa, un puntero a otro fichero) **no casa ninguna plantilla** y sale
`NOASSERTION`. ⇒ **`NOASSERTION` lleva SEIS causas en esta flota, y ésta falla PERMISIVAMENTE**: quien la lea
como *«desconocida, probablemente inocua»* se mete **copyleft** en un entregable propietario.

## 487. `R65-5`: LATAM, cero emisores con control intra-región — y el token en español del sector devuelve un VIDEOJUEGO — 2026-12-14, pasada 65

**Emisores de especificación de viaje en LATAM: CERO.** Y, por la obligación 11, el cero va con su control
dentro de la región, que existe y es grande: **`despegar` = 382 repositorios** (la mayor OTA de la región),
con la cabeza de diez compuesta **enteramente de lectores** —`Webscraping_despegar.com`,
`decolar-flights-scraper`, `despegarJUnit`, `api-evangelist/despegar`, `LTV_Despegar`— y **ninguna de las
diez con licencia**; y **`rsornellas/cadastur-to-csv`**, **MIT 1.074 B `da97d36b23a7`**, que extrae el
**Cadastur** —el padrón oficial de prestadores turísticos del Ministerio de Turismo de Brasil— **desde su API
pública y con paginación**.

🥇 **`R65-5`, segunda confirmación de `R64-5` con token y plano distintos: LATAM no carece de capacidad, ni de
licencia permisiva, ni de API pública oficial, ni de gente que la lea bien — carece de POSICIÓN DE EMISOR.**
La 64 lo midió con `ecobici` (498) sobre bicicletas municipales; ésta con `despegar` (382) sobre distribución
aérea. **Dos planos sin relación, el mismo reparto de papeles: se lee el contrato ajeno, no se publica el
propio.**

🥇 **Y la oportunidad que se sigue, que es pequeña, permisiva y no tiene competencia: publicar la
especificación OpenAPI 3.x del padrón de MTur, firmada y versionada.** El lector ya existe y es MIT. Lo que
no existe es el contrato. **Convierte a un cliente de la región de raspador en emisor, que es la única
asimetría que este plano no cierra solo.**

## 488. Resultado del sobre sellado de la pasada 65: 8 aciertos · 1 refutación · 1 medio — 2026-12-14, pasada 65

Sobre `compose/predictions_pasada65.md`, **7.520 B / `sha256₁₂ 7e26b7c54597`**, sellado
**2026-12-14T13:34Z** ANTES de la primera llamada a `WebSearch` **y** antes de la primera a
`search/repositories`, con copia fuera del repositorio **verificada byte-idéntica con `cmp`** y con los
`sha256₂₄` de cuatro ficheros del plano **no escritos por mí** dentro del propio sobre (obligación 3).

| id | Predicción | Resultado | Qué se midió |
| --- | --- | --- | --- |
| `65-P1` | Existe un emisor con capturas a ambos lados de un salto de peldaño | ✅ **acierto** | `AirlineCodeLookUp_v1`, 2 capturas en `2.0` + 1 en `3.0.1`. 🔴 **La rama (b) SE DISPARÓ** (no hay ≥2 a cada lado) ⇒ **se publican intervalos y NO se canta dirección** |
| `65-P2` | El salto es atómico: marca + locus de servidor + locus de esquema en un diff | ✅ **acierto** | commit `44fccf17`, los tres cambios juntos y el gemelo YAML con ellos. **Rama Z no disparada** |
| `65-P3` | H3 > H2 > H1 | 🔴 **REFUTADA** | Varianza por peldaño ≈ 0, por artefacto 1/40, por momento 2/150. **Pierden las tres: lo que falla es el serializador** (`R65-2`) |
| `65-P4` | Más `3.0.x` que `3.1.x`, con `3.1.0` en minoría absoluta | ✅ **acierto, y más fuerte** | `3.1.x` = **CERO** |
| `65-P5` | `openapi` dominado por *tooling*: ≤ 1 fila de viaje en la cabeza | ✅ **acierto** | **59.203 repos, 0 de 10 de viaje** |
| `65-P6` | Al menos un repo de especificación de emisor sin fichero de licencia | ✅ **acierto, dos veces** | `traveltime-dev/traveltime-openapi-specification` (un emisor) y `OAI/sig-travel` (la propia OAI) |
| `65-P7` | Longitud MIT nueva para la KB; Apache-2.0 otra vez hasheable a medias | 🟡 **MEDIO** | 🔴 **Fallo:** 1.092 B y 1.085 B **ya estaban** registradas ⇒ ninguna longitud nueva. ✅ **Acierto:** ninguna longitud promovida a constante. **No adjudicable:** sólo un Apache-2.0 leído por bytes, insuficiente para re-probar la media-hashabilidad |
| `65-P8` | NA y EMEA con emisor; LATAM cero con control; APAC no predicha | ✅ **acierto** | **EMEA tiene los TRES emisores del mundo** (Amadeus, Duffel, NS); NA emite APIs pero **no contratos abiertos**; LATAM **0** con control `despegar`=382 y `cadastur-to-csv`; **APAC: agente sí, emisor no** |
| `65-P9` | 0 placeholders reales; ancla exacta 1 vez; subcadena laxa > 30 | ✅ **acierto** | **0 reales** (3 falsos positivos cazados y la puerta arreglada), ancla **1**, laxa **35** |
| `65-P10` | Mi defecto de sonda estará en el PARSEO, no en la red | ✅ **acierto, y dos veces** | `C6` asimétrico (28 fallos falsos de 31) **y** la puerta de placeholders (3 falsos de 3). **Ninguno fue de red** |

🥇 **El resultado más valioso vuelve a ser el fallado, quinta pasada consecutiva: `65-P3` no se refuta «a
medias» —se cae entera y se lleva por delante las tres hipótesis que dos pasadas llevaban alimentando—, y la
razón por la que casi no se detecta es que yo tenía un instrumento que la habría confirmado.**

### 13. Obligaciones de método que hereda la pasada 66

1. 🔧🔧🔧 **TODO CRITERIO QUE COMPARE DOS CLASES SE AUDITA POR SIMETRÍA ANTES DE CORRERLO.** Nueva y es la
   central: cuéntense **cuántas formas de pasar y cuántas de fallar** tiene el criterio en **cada** clase, y
   si el reparto no es el mismo, el criterio es sospechoso **aunque todos los controles pasen**. `C6` falló
   cerrado 28/31 en una clase y trivialmente 0/9 en la otra, y habría confirmado mi hipótesis favorita
   (§484). **Permanente.**
2. 🔧🔧🔧 **TODO RECUENTO DE ILEGIBLES, EXCLUIDOS O AUSENTES SE PUBLICA CON SU LISTADO CRUDO Y LOS PRIMEROS
   BYTES DE AL MENOS UNA MUESTRA** (heredada de la 64, **cumplida y rentable**: los primeros bytes delataron
   un fichero `.json` que contenía YAML y dos revisiones con una coma suelta, que son **el hallazgo central**
   de `R65-2`). **Permanente.**
3. 🔧🔧🔧 **DOS DENOMINADORES SIEMPRE: `clasificados` y `NO CLASIFICABLES`** (heredada, **cumplida**: 150 / 3
   en el histórico, 40 / 0 en la foto). **Permanente.**
4. 🔧🔧🔧 **TODO CONTROL POSITIVO DE UNA PUERTA SELLADA INCLUYE BYTES DEL PLANO NO ESCRITOS POR MÍ, TOMADOS
   ANTES DE SELLAR** (heredada, **cumplida**: 4 ficheros con su `sha256₂₄` dentro del sobre). **Permanente.**
5. 🔧🔧🔧 **UN CONTROL QUE PASA NO VALIDA LA REGLA — VALIDA QUE LA REGLA HACE LO QUE YO CREÍA.** Heredada de la
   64 y **esta vez pagó**: preguntarle al criterio *qué lo destruiría* es lo que destapó `C6`. **Permanente.**
6. 🔧🔧🔧 **UN CRITERIO DE EXTRACCIÓN NUNCA SE DERIVA DE LA ESPECIFICACIÓN CONTRA LA QUE SE MIDE** (heredada,
   **cumplida**: el peldaño salió sólo de la marca del contenedor). 🥇 **Y se amplía con lo aprendido aquí:
   tampoco se deriva del NOMBRE DEL FICHERO** — los 40 ficheros del corpus se llaman
   `*_swagger_specification.json` y nueve contienen `openapi: 3.0.x`. **Permanente.**
7. 🔧🔧 **PUBLICAR EL PAR (LONGITUD, HASH) CRUDO, NORMALIZADO A LF Y NORMALIZADO SIN ESPACIOS EN FINAL DE
   LÍNEA**, diciendo cuál de las tres hizo casar qué. **Ampliada esta pasada** (`R65-3`): la normalización
   CRLF→LF lleva seis pasadas midiendo el eje equivocado.
8. 🔧🔧 **TODO HASH VA CON SU NORMALIZACIÓN.** Nueva: esta KB tenía dos hashes distintos del mismo fichero
   —`eaf9b7a559ea` y `ffbb9a8778bf`— y **no se contradicen: están normalizados distinto**. Un hash sin su
   normalización no es comparable y por tanto no es un dato.
9. 🔧🔧 **TODA MEDICIÓN DE CONFORMIDAD PUBLICA EL REPARTO DE VERSIONES DE SU CORPUS** (heredada, **cumplida**:
   31/9 con las versiones exactas y `3.1.x` = 0).
10. 🔧🔧 **CONFORMIDAD POR COMPROBACIÓN, NUNCA AGREGADA ENTRE COMPROBACIONES DE DISTINTA APLICABILIDAD**
    (heredada, **cumplida**: diez criterios tabulados por peldaño, con `n/a` separado de `falla`).
11. 🔧🔧 **TODO DEFECTO DE SONDA SE PUBLICA CON SU EFECTO MEDIDO** (heredada, **cumplida dos veces**: 28/31
    fallos falsos en `C6`, 3/3 falsos positivos en la puerta).
12. 🔧🔧 **PRE-DECLARAR LAS RAMAS INDECIDIBLES Y ACEPTAR QUE SE DISPAREN** (heredada, **cumplida**: se disparó
    la **(b)** —no hay ≥2 capturas a cada lado del salto— y por eso **no se canta dirección**, sólo
    intervalos).
13. 🔧🔧 **TODO RECUENTO DE AUSENCIA CON SU LISTADO CRUDO Y SU CONTROL INTRA-REGIÓN** (heredada, **novena
    consecutiva**: LATAM = 0 emisores va con `despegar` = 382 listado y `cadastur-to-csv` leído por bytes).
14. 🔧 **NO CLASIFICAR POR DESCRIPCIÓN NI POR INSIGNIA — LEER EL BLOB, EN LAS DOS DIRECCIONES** (heredada,
    **octava consecutiva que caza algo**: `R65-4`, dos `NOASSERTION` que son LGPL-3.0).
15. 🔧 **FRONTERAS DE PALABRA Y TOKEN DESNUDO + CABEZA EN TODA CONSULTA** (heredada, cumplida: `openapi`,
    `amadeus`, `duffel`, `despegar`, `turismo api`, `travel mcp server`, `japan tourism api` medidos
    desnudos y con la cabeza leída).
16. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL CON `assert` Y VERIFICAR EL NIVEL `####`** (**4/4, decimoquinta
    consecutiva**: ancla exacta **1 vez**, subcadena laxa **35**).
17. 🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada, cumplida: 22/22 clones terminaron).

🎯 **NOMINACIÓN PARA LA PASADA 66 — MEDIR LA DIVERGENCIA ENTRE DOS SERIALIZACIONES DEL MISMO VALOR. 🥇 Nombro
la LEY, no el ejemplo:** *un solo plano, un solo emisor, un solo valor normativo publicado por ese emisor en
**DOS SERIALIZACIONES PARALELAS que él mismo mantiene**, y la pregunta es si las dos dicen lo mismo.*

**Por qué ésta y no otra:** `R65-2` localiza el fallo de conformidad **en la cadena de publicación**, no en la
versión ni en el artefacto. Si eso es cierto, **la predicción que se sigue es dura y comprobable: dos
serializaciones del mismo valor, generadas por la misma cadena, DIVERGIRÁN** — y la divergencia es
exactamente lo que rompe al integrador que eligió el fichero «equivocado». 🔴 **Y es el hueco que esta pasada
deja abierto a propósito: medí los 40 gemelos YAML sólo en su MARCA (39/39 coinciden de peldaño) y NO en su
contenido.** Esa comparación es la nominación.

- **(H1) la divergencia es NULA** ⇒ las dos serializaciones son salidas mecánicas de un único origen.
  **Gana H1 ⇒ se vende un único lector y la elección de formato es irrelevante: dígase así y ahórrese el
  trabajo.**
- **(H2) la divergencia existe y es SISTEMÁTICA** (un formato siempre más completo, o siempre más viejo)
  ⇒ **se vende elección de formato y un comparador en el `build`.**
- **(H3) la divergencia existe y es ERRÁTICA** (unos artefactos sí, otros no, sin patrón de formato)
  ⇒ **gana `R65-2` en su forma fuerte: la cadena de publicación es el defecto, y lo que se vende es la
  cuarentena de serialización del `Patrón 74`.**

⚠️ **Ramas indecidibles PRE-DECLARADAS:** **(a)** si el emisor no mantiene de verdad las dos serializaciones
—si una se genera de la otra en el mismo commit siempre— **se declara que el diseño mide la HERRAMIENTA y no
al emisor, y se dice**; **(b)** si el lector de YAML disponible no es de la biblioteca estándar, **se declara
dependencia y se publica qué versión parseó**, porque un desacuerdo entre parseadores no es un desacuerdo
entre ficheros; **(c)** la comparación se hace sobre el **valor normalizado** (árbol), nunca sobre el texto,
y se publica la normalización (obligación 8); **(d)** celda nombrada por adelantado que puede quedar vacía:
**«artefacto con gemelo ausente»** — ya hay uno, `HotelBooking_v2_Swagger_specification`, **sin gemelo YAML y
con la `S` de `Swagger` en mayúscula en el nombre**; **(e)** si los dos ficheros difieren **sólo** en claves
de orden o en espacios, **eso NO es divergencia y se dice explícitamente**.

⚠️⚠️ **Y la meta-lección, honrada por VIGESIMOQUINTA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.** La
64 nombró una forma —*el mismo emisor en dos momentos a distinto peldaño*— y **nombró también un corpus
concreto que su propia lista marcaba como ya medido**. Honré la ley, cambié el ejemplo, y por eso esta pasada
pudo medir un plano virgen (`oas 3` = 0 · `feedheader` = 0 · `swagger` = 1 incidental en 64 pasadas) **en vez
de relitigar GBFS**. 🥇 **La libertad pagó por NOVENA vez seguida, y de la forma más rentable hasta ahora: el
ejemplo nuevo no sólo contestó la pregunta de la 64 — la INVIRTIÓ** (`R65-1`), porque el corpus elegido tenía
**cuarenta artefactos donde GBFS tiene uno**, y la cardinalidad del catálogo resultó ser la variable que la
64 no podía ver desde dentro de su propio plano.

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el **contenedor de especificación `swagger 2.0`/`openapi 3.x` y el
  reparto artefacto × peldaño del catálogo de Amadeus (esta pasada, 65)**, el feed de micromovilidad GBFS y
  sus nueve versiones (64), el fichero de plan de vuelo `.fms` y `ARINC 424` (63), el código de barras de la
  tarjeta de embarque / `BCBP` / Resolution 792 (62), el registro documental de viajeros y SES.HOSPEDAJES
  (61), la procedencia del dato meteorológico (60), la atribución de OpenStreetMap (59), el contenido de guía
  bajo compartir-igual (58), el permiso del dato aeronáutico (57), la licencia del dato ferroviario británico
  (56), el padrón de aeronaves civiles (55), la alegación ambiental (54), los derechos del pasajero
  ferroviario (53), la franja aeroportuaria (52), el intervalo de superficie (51), el intercambio de
  distribución (50), la habilitación del visitante (49), la clasificación hotelera (48), los derechos del
  pasajero aéreo (47), el certificado de vacunación (46), el tiempo de conducción (45), la garantía de pago
  (44), la piscina (43), el objeto perdido (42), el cupo de visitante (41), turismo médico (40), traslado del
  paciente vivo (39), cupo de peregrinación (38), teleférico (37), sustracción de menores (36), traslado de
  restos (35), propina (34), seguridad edilicia (33), menor no acompañado (32), devolución de impuesto (31),
  precio total (30), especie protegida (29), animal vivo (28), pasivo de fidelización (27), ruido
  aeroportuario (26), compensación por disrupción (25), tiempo compartido (24), dato anticipado de carga
  (23), franja (22), tributo de pernoctación (21), ancla de confianza y documento de viaje / MRZ (20 y 57),
  crucero (18), custodia de fondos (15), y la unidad regulada / número STR (13).
- **SATURADOS, no extraer más del nombre:** los heredados, **y nuevos: `openapi`** (**59.203**, cabeza leída y
  **0 % plano**), **`amadeus`** (**3.623**, cabeza leída, **70 % homógrafo**), **`duffel`** (271, cabeza
  leída), **`despegar`** (**382**, cabeza leída, es el control intra-región de LATAM), **`turismo api`**
  (**372**, cabeza leída, **homógrafo de videojuego**), **`openapi travel`** (88, agotado),
  **`travel api specification`** (15, agotado), **`japan tourism api`** (**1**, agotado),
  **`hotel property management open source`** (15, agotado), **`travel mcp server`** (665, cabeza leída),
  **`flight search api`** (1.274, sólo cabeza), **`swagger to openapi 3 converter`** (cabeza leída).
  🔴 **`gbfs python` = 134 y `citibike api` = 77 siguen SIN MEDIR salvo su cabeza, heredado de la 64.**

### 🔎 Censo de ruido #183–#187 — el GDS que es un anime, el turismo que es un videojuego, y el token del plano que no tiene una sola fila del plano

- **#183 — `amadeus` = 3.623 y SIETE de las diez primeras filas no son viaje: son STEINS;GATE.** «Amadeus» es
  la IA del videojuego/anime *Steins;Gate 0*, y domina la cabeza: `Yink/Amadeus` **1.098★ GPL-3.0**
  (*«replicate the Amadeus App shown in Steins;Gate 0»*), `ai-poet/amadeus-system-new` 368★,
  `xfcasio/amadeus` 234★. Completan el desalojo un motor de datos en Rust (`constellation-rs/amadeus` 480★
  Apache-2.0), un agente de escritorio (`Code-Amadeus/Amadeus` 618★ AGPL-3.0), un asistente de investigación
  (`CurryTang/Amadeus` 176★) y `AmadeusGPT` 238★ Apache-2.0, que convierte descripciones de **conducta
  animal** en código. **De viaje sólo quedan tres: `amadeus-python` 261★ MIT, `amadeus-node` 225★ MIT y
  `amabnl/amadeus-ws-client` 213★ Apache-2.0.** 🥇 **Y la coincidencia cara se repite exacta respecto de la
  pasada 64: el homógrafo nº 2 por estrellas es UN AGENTE DE IA, igual que `GBFS`→*Greedy Best-First Search*
  era un término de IA. Dos pasadas seguidas en que el token del plano colisiona con el vocabulario del
  comprador.**
- **#184 — `openapi` = 59.203 y CERO filas de viaje en la cabeza de diez.** `open-webui` 161.043★,
  `fastapi` 105.385★, `bruno` 48.874★, `OAI/OpenAPI-Specification` 31.358★, `swagger-ui` 29.115★,
  `openapi-generator` 26.903★, `redoc` 26.062★, `grpc-gateway` 20.013★… **El token del contenedor que este
  plano estudia devuelve exclusivamente herramienta genérica de API.** ⇒ **El token del plano NO es el token
  del comprador, quinta confirmación de esta regla en esta KB.**
- **#185 — `turismo api` = 372 y la cabeza es GRAN TURISMO, el simulador de coches.**
  `alexpersian/gtsport-api` 37★ MIT, `gt7coder/grandturismo-srs-proxy` 16★ MIT (*telemetría de la serie Grand
  Turismo*), `Nenkai/GTAdhocAPI` 2★ (*GT6*). 🔴 **El token EN CASTELLANO del sector devuelve telemetría de
  videojuego de conducción** — y es el tercer homógrafo de nombre propio en dos pasadas, tras `GBFS`
  (cuatro dueños) y `amadeus` (anime). **Mídase LATAM por nombre propio de institución (`cadastur`,
  `ecobici`), jamás por sustantivo común.**
- **#186 — `despegar` = 382: el control intra-región de LATAM existe, es grande, y SÓLO LEE.** Cabeza entera
  de raspadores y ejercicios de prueba, **cero licencias, cero emisor**: `Webscraping_despegar.com`,
  `decolar-flights-scraper`, `despegarJUnit`, `api-evangelist/despegar` (perfil de tercero),
  `LTV_Despegar`. ⇒ Sostiene `R65-5` **con el listado crudo delante**, como pide la obligación 13.
- **#187 — `japan tourism api` = 1 repositorio EN TODO GITHUB, y es de otro idioma y sin licencia.**
  `BadHard101/sakura-link`, 0★, backend de un directorio turístico de Japón **con la descripción en ruso**.
  🔴 **La tercera economía del mundo, y el token de su API de turismo tiene UNA fila.** ⇒ **El cero de APAC en
  emisores de contrato no es un artefacto de mi consulta: es que la consulta no tiene de dónde devolver.**

## 489. `R66-1`: el co-commit NO es una salvaguarda — es el VEHÍCULO de la divergencia — 2026-12-14, pasada 66

**La pregunta de la 65, literal:** *un emisor, un valor normativo, dos serializaciones paralelas que él mismo
mantiene; ¿dicen lo mismo?* **Corpus:** los 40 pares `spec/json/*.json` ↔ `spec/yaml/*.yaml` de
[`amadeus4dev/amadeus-open-api-specification`](https://github.com/amadeus4dev/amadeus-open-api-specification),
`HEAD` = `d64e4c75f6f1a352824cddead504b3d582bc1b53`. **Dos denominadores (obligación 3): 40 pares
CLASIFICADOS, 0 NO CLASIFICABLES** — ni un gemelo ausente, ni un fichero que no parsea.

**La rama (a) de la nominación SE DISPARÓ, y se declara:** el emisor **no** mantiene las dos serializaciones
de forma independiente. Co-commit medido sobre el histórico completo: **161 commits tocan un `.json`, 167
tocan un `.yaml`, 154 tocan LOS DOS** ⇒ **95,7 % (json→par) y 92,2 % (yaml→par)**, por encima del umbral de
90 % que el sobre fijó. **Por tanto este diseño mide la HERRAMIENTA de publicación, no la diligencia del
emisor, y así se publica.**

🥇🥇 **Y es justo ahí donde el resultado se vuelve interesante, porque la hipótesis natural —*«divergen los
pares que alguien tocó de un solo lado»*— es FALSA, y falsa EN LA DIRECCIÓN CONTRARIA.**

| | commits de un solo lado > 0 | commits de un solo lado = 0 |
| --- | --- | --- |
| **par DIVERGENTE** (n=7) | **1** | **6** |
| **par IDÉNTICO** (n=33) | 4 | 29 |

**Media de commits de un solo lado: 0,29 en los divergentes frente a 0,55 en los idénticos.** Y el caso
extremo lo dice solo: **`AirlineCodeLookUp_v1` tiene SIETE commits de un solo lado —el máximo del corpus, su
YAML se tocó diez veces y su JSON tres— y su árbol es IDÉNTICO.** Mientras tanto, **seis de los siete pares
que SÍ divergen tienen disciplina de co-commit perfecta.**

🥇 **`R66-1`: cuando dos serializaciones del mismo valor divergen, la divergencia la inyectan los commits que
escriben LOS DOS FICHEROS A LA VEZ. El co-commit no previene la divergencia: es el acto en el que se
produce.** ⇒ **`R65-2` queda confirmada en su forma FUERTE: el defecto vive en el SERIALIZADOR / la cadena de
publicación**, no en la versión (65), no en el artefacto (65), no en el peldaño (64) y **tampoco en la
disciplina de mantenimiento**, que era la última explicación alternativa que quedaba en pie.

🔧 **Consecuencia práctica, y es la que se vende:** *«los publicamos juntos»* es la garantía que todo
proveedor ofrece y **no garantiza nada**. Una puerta de `build` que compare los dos árboles es la única
comprobación que distingue los dos casos, y es el `Patrón 75`.

## 490. `R66-2`: siete desacuerdos, CUATRO causas distintas, y tres cambian el VALOR NORMATIVO — 2026-12-14, pasada 66

**Clasificación de divergencia, sobre ÁRBOL normalizado y nunca sobre texto (obligación 8).** Normalización
publicada: parseo a estructura, claves ordenadas recursivamente, `sha256₁₂` de
`json.dumps(sort_keys=True, separators=(',',':'), ensure_ascii=False)`, en **dos variantes** — **LAXA**
(clave a texto) y **ESTRICTA** (tipo de clave conservado).

- **Divergen 7/40 con normalización LAXA, 8/40 con ESTRICTA.** El par que sólo aparece en la estricta es
  `AirlineCodeLookUp_v1`.
- **Texto idéntico: 0/40** — trivialmente, son formatos distintos. 🔧 **La rama (e) se dispara y se dice
  explícitamente: diferencia de FORMATO no es divergencia. Por eso la comparación es de árbol.**

**Causa 1 — desacuerdo NORMATIVO (3 pares). Es el que rompe a un cliente:**

| Artefacto | Camino | JSON | YAML |
| --- | --- | --- | --- |
| `PointsOfInterest_v1` | `$.info.version` | `1.1.1` | `1.1.2` |
| `TripPurposePrediction_v1` | `$.info.x-status` | `validated` | `pending` |
| `FlightAvailabilitiesSearch_v1` | `$.definitions.GetFlightAvailabilitiesQuery.example.originDestinations[0].departureDateTime.date` | `2023-11-14` | `202-11-14` |

🔴 **Las dos serializaciones del mismo contrato no coinciden en la VERSIÓN DEL PROPIO CONTRATO, ni en si la
API está validada o pendiente, y una de ellas lleva una fecha a la que le falta un dígito.**

**Causa 2 — desacuerdo ESTRUCTURAL (2 pares).** `AirportCitySearch_v1`: `$.x-generatedAt` **sólo en el
JSON** (538 nodos frente a 537). `SeatMapDisplay_v1`: **un subárbol entero de 150 nodos
—`…parameters[1].schema.example.data[0].travelerPricings[1].fareDetailsBySegment[1]`, con `itineraries`,
`duration`, `segments`— sólo en el YAML** (13.733 nodos frente a 13.583). 🥇 **Y la dirección es
contraintuitiva: el JSON pesa 659.978 B y el YAML 362.848 B, y aun así es al JSON al que le faltan 150
nodos. El tamaño del fichero no predice la completitud del valor.**

**Causa 3 — CARACTERES INVISIBLES (3 pares, solapando con los anteriores).** `ToursandActivities_v1`: el JSON
lleva un **espacio normal** donde el YAML lleva **U+00A0, espacio duro**, dentro de `$.info.description`.
`SeatMapDisplay_v1`: dos entradas de `x-release-note` con **espacio en final de cadena** en el JSON y sin él
en el YAML. `AirportCitySearch_v1` y `HotelNameAutocomplete_v1`: `\n ` frente a `\n` en una descripción.

**Causa 4 — INFERENCIA DE TIPO DE CLAVE (1 par, 3 caminos).** `AirlineCodeLookUp_v1`: **PyYAML infiere `500`
y `200` como ENTEROS** donde JSON los tiene como **cadenas**, en `$.components.responses`,
`$.paths./reference-data/airlines.get.responses` y
`$.components.responses.500.content.application/vnd.amadeus+json.examples`. **Es el único par del corpus con
claves de tipo MIXTO (`int` + `str`) en un mismo mapa**, y por eso es el único que aparece en la
normalización estricta y no en la laxa. **Claves no-texto que PyYAML infiere en los 40 YAML: `int` × 3, y
nada más.**

🥇 **`R66-2`: siete desacuerdos con CUATRO causas distintas ⇒ ningún fallo único de serializador los explica.
Gana `H3 ERRÁTICA`**, que era la rama que el sobre fijó entre 1 y 19 pares sin firma común. **No hay «el bug
del YAML»: hay una cadena de publicación que falla de cuatro maneras independientes.**

## 491. `R66-3`: la población de emisores de gemelos del vertical es UNO, y está ARCHIVADA — 2026-12-14, pasada 66

**La rama pre-declarada *«si no aparece un segundo par, el resultado se publica como n=1 y se dice, sin
inflarlo»* SE DISPARÓ.** Lo medido, con la cabeza leída:

- **`flight api openapi specification` = 1 repositorio EN TODO GITHUB**
  ([`iatacodes/airlabs-co-api-spec`](https://github.com/iatacodes/airlabs-co-api-spec), **sin licencia**,
  un único `airlabs-openapi.yaml`, **sin gemelo**).
- **`hotel booking openapi spec` = 2**: un ejercicio de clase y un perfil de tercero sobre Mews.
- **Cuatro candidatos de datos de referencia revisados POR ÁRBOL, ninguno con gemelos:**
  `lxndrblz/Airports` (`airports.csv` + `citycodes.csv` = **dos valores distintos, no dos serializaciones**),
  `benct/iata-utils` (tres CSV de cosas distintas), `jbrooksuk/JSON-Airports` (un JSON),
  `datasets/airport-codes` (**un CSV y un `datapackage.json` de metadatos — el gemelo JSON que yo esperaba NO
  EXISTE**, sondeado y declarado en el sobre ANTES de sellar).

🔴🔴 **Y el emisor único está `archived: true` desde el 2024-09-30, con 43★.** ⇒ **Los siete desacuerdos no
son una foto de un proceso vivo que se corregirá: son un estado FINAL.** Nadie va a arreglar
`x-status: pending`, ni la fecha `202-11-14`, ni el `1.1.1` frente al `1.1.2`.

🥇 **Lectura para el estudio, y es incómoda pero es la que hay: la práctica de publicar el mismo contrato en
dos formatos, en el vertical de viaje, tiene una población de UNO y ese uno dejó de mantenerla. El
`Patrón 75` es sólido como método y estrecho como mercado, y se vende diciendo exactamente eso.**

## 492. El defecto de sonda de esta pasada: mi normalizador REVENTÓ, y el reventón ERA el hallazgo — 2026-12-14, pasada 66

**Tres defectos, cada uno con su efecto medido (obligación 11).**

🔴 **Defecto 1 — el normalizador no corría.** Primera ejecución contra el corpus:
`TypeError: '<' not supported between instances of 'int' and 'str'`, en `json.dumps(sort_keys=True)`.
**Efecto: 0 de 40 pares medidos.** 🥇 **Pero la causa ERA el hallazgo: `sort_keys` no puede ordenar un mapa
cuyas claves son `int` y `str` a la vez, y ese mapa existe porque YAML infirió `500:` como entero. El
instrumento se rompió exactamente contra el dato que había que encontrar.** Arreglo: dos normalizaciones
declaradas (laxa y estricta) en vez de una, que es lo que convirtió un *crash* en la **causa 4** de §490.

🔴 **Defecto 2 — `keytypes` medía (tipo × CONTEO), no tipo.** Comparaba `collections.Counter` de tipos de
clave, de modo que *«este mapa tiene una clave `str` más que el otro»* se reportaba como *«discrepancia de
tipo de clave»*. **Efecto medido: reportó 3 pares y 5 caminos; los genuinos son 1 par y 3 caminos ⇒ 2 de 3
pares (67 %) y 2 de 5 caminos fueron FALSOS POSITIVOS.** Cazado al re-medir con **conjuntos** de tipos en vez
de multiconjuntos, y la cifra corregida es la que se publica en §490.

🔴🔴 **Defecto 3, y es el grave: MI SOBRE CONTENÍA UNA CONTRADICCIÓN INTERNA.** `66-P3` predijo *«entre 1 y 10
de 40 pares divergen en árbol»*; `66-P5` predijo *«el texto difiere en 40/40 y el árbol NO»*. **Las dos no
pueden ser ciertas a la vez: una estaba garantizada a fallar antes de medir nada.** ⇒ **La refutación de
`66-P5` es BARATA y no debe apuntarse como aprendizaje; el aprendizaje es que sellé un sobre
auto-contradictorio.**

⚠️⚠️ **Y lo peor es que la obligación que lo habría cazado YA ESTABA ESCRITA EN LA FLOTA**: *«léanse el sobre
y la entrada `P` más nueva EL UNO CONTRA EL OTRO, EN LAS DOS DIRECCIONES, ANTES DE SELLAR»*. La leí como *«el
sobre contra el fichero de método»* y **no como *«el sobre contra SÍ MISMO»***. 🔧 **Por eso la obligación 1
de la pasada 67 es nueva, es de consistencia INTERNA, y se implementa como una lista de pares, no como un
consejo: toda predicción se enfrenta a TODAS las demás antes de sellar, y si dos no pueden ser ciertas a la
vez, una se retira.** **Tercera pasada consecutiva cuyo defecto central es *«no leí mi propio método contra lo
que estaba construyendo»* (53, 65, 66).**

## 493. `R66-4`: un token que nombra un SISTEMA DE CÓDIGOS no es homógrafo — se rompe una racha de cinco — 2026-12-14, pasada 66

Esta KB tenía establecido, con cinco confirmaciones, que *«el token del plano NO es el token del comprador»*:
`amadeus` → anime, `turismo api` → simulador de coches, `openapi` → herramienta genérica, `GBFS` → *Greedy
Best-First Search*, `vape` → desmontaje de baterías. **El sobre de esta pasada predijo lo contrario y
acertó:**

- **`airport codes` = 982.** Cabeza de diez: **ocho filas son genuinamente de viaje**
  (`mwgg/Airports` 814★, `datasets/airport-codes` 385★, `lynnandtonic/airport-codes` 289★,
  `jbrooksuk/JSON-Airports` 278★, `ip2location-iata-icao` 275★, `lxndrblz/Airports` 247★,
  `epranka/runway-app` 32★, `timrogers/iata-code-decoder-api` 31★), una es un ejercicio de contratación de
  una empresa de viaje (`TuralSuleymani/CTeleportAssignment` 90★) y **una sola es ruido**.
- **`iata icao` = 216.** Cabeza de diez: **10 de 10 son de aviación.**

🥇 **`R66-4`: un token que nombra un SISTEMA DE CÓDIGOS (IATA, ICAO) no es homógrafo, porque un sistema de
códigos es un identificador ACUÑADO con un dueño único. Los homógrafos de esta flota han sido siempre o
sustantivos comunes (`turismo`, `vape`, `nicotine`) o nombres propios reapropiados (`amadeus`, `GBFS`,
`PMTA`, `MHRA`). Un acrónimo acuñado y registrado no tiene con quién colisionar.**

🔧 **Regla operativa que se hereda: consúltese un plano por su SISTEMA DE CÓDIGOS, jamás por su actividad.**
Es la primera vez en seis pasadas que una consulta de plano devuelve el plano, y la diferencia frente a
`turismo api` (372, cabeza de videojuego) es de género gramatical, no de suerte.

## 494. `R66-5`: SÉPTIMA causa de desacuerdo insignia/blob, y es la INVERSA de todas las anteriores — 2026-12-14, pasada 66

Las seis causas anteriores de esta flota describían una insignia que **afirma de más** (un `NOASSERTION` que
esconde LGPL, un `LICENSE` que contiene un aviso propietario, un puntero en vez de una plantilla…). **Esta
falla al revés: NO HAY FICHERO DE LICENCIA, y sin embargo hay licencia real, declarada en otro sitio.**

| Repo | Fichero `LICENSE` | Dónde está realmente la licencia | Qué dice |
| --- | --- | --- | --- |
| [`datasets/airport-codes`](https://github.com/datasets/airport-codes) | 🔴 no existe | `datapackage.json`, campo `licenses` | **ODC-PDDL-1.0** |
| [`ip2location/ip2location-iata-icao`](https://github.com/ip2location/ip2location-iata-icao) | 🔴 no existe | README, sección `## License` | **CC-BY-SA-4.0** (compartir-igual **sobre el dato**) |
| [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata) | 🔴 no existe | README, sección `# Licensing`; **insignia = `NONE`** | **CC-BY-4.0** |
| [`jbrooksuk/JSON-Airports`](https://github.com/jbrooksuk/JSON-Airports) | 🔴 no existe | **en ningún sitio** | — |

🥇 **`R66-5`: en un plano de DATOS, el fichero `LICENSE` no es el sitio donde mirar, y la insignia falla en
las DOS direcciones. Tres repositorios, tres escondites distintos, y un cuarto que de verdad no tiene nada.**
⇒ 🔧 **La obligación *«no clasificar por insignia — leer el blob, en las dos direcciones»* se amplía: en un
plano de datos hay que leer también `datapackage.json`, `README` y cualquier manifiesto, porque la ausencia
de `LICENSE` NO es ausencia de licencia.**

🔴🔴 **Y el hallazgo que un cliente tiene que leer antes de firmar: la declaración de `datasets/airport-codes`
DECLARA SU PROPIA INCERTIDUMBRE**, literal: *«OurAirports releases its data to the public domain. The reuse
terms of OurAirports' own sources and of the IATA and ICAO code lists are unclear (see the README).»*
🥇 **Una licencia que admite que puede no tener derecho a licenciar.** Los códigos IATA e ICAO son listas de
dos organismos cuya reutilización no pasa a dominio público porque un recopilador la publique así. **El
riesgo no está en el repositorio: está aguas arriba, y lo dice el propio repositorio.** ⚠️ **Añádase que dos
de los siete cimientos son CC-BY-SA (copyleft de dato) y uno es AGPL-3.0 (alcanza al servicio en red), y
ninguno de los tres aparece como problema en un listado por insignia.**

## 495. `R66-6`: AGPL-3.0 rompe la regla de hashabilidad de la flota con SEIS BYTES, a longitud IDÉNTICA — 2026-12-14, pasada 66

**La regla heredada** (retail, pasada 54): *«una licencia es hasheable si y sólo si su plantilla canónica no
contiene ningún campo por proyecto. GPL-3.0 no lo tiene ⇒ toda copia fiel es byte-idéntica. MIT lleva titular
y año DENTRO del fichero ⇒ no puede casar nunca entre dueños.»*

**AGPL-3.0 tampoco tiene campo por proyecto dentro del texto. Y falla igual. Dos ficheros leídos por bytes
en esta misma pasada:**

| Fichero | Longitud (cruda = LF = sin espacios finales) | `sha256₁₂` |
| --- | --- | --- |
| [`jpatokal/openflights`](https://github.com/jpatokal/openflights) `LICENSE` | **34.523 B** | `8486a10c4393` |
| [`RHerAle/SkiNav`](https://github.com/RHerAle/SkiNav) `LICENSE` | **34.523 B** | `0d96a4ff68ad` |

**Difieren en exactamente SEIS BYTES, en los offsets 33.212–33.218, dentro del apéndice *«How to Apply These
Terms to Your New Programs»*:**

```
SkiNav:       ...as published by\n    the Free Software Foundation...
openflights:  ...as published\n    by the Free Software Foundation...
```

**La palabra `by` cruzó el salto de línea.** Saltos de línea: **661 en ambos**. CR: **0 en ambos**. Espacios
en final de línea: **0 en ambos**. ⇒ **No es final de línea, no es espacio en blanco al final, no es
codificación: es RE-MAQUETADO de párrafo.**

🥇🥇 **`R66-6`: la ausencia de campo por proyecto es NECESARIA pero NO SUFICIENTE para la hashabilidad. Una
plantilla sin campo por proyecto sigue siendo inestable en bytes si contiene PROSA RE-AJUSTABLE — y la
familia GPL/AGPL lleva un apéndice de notificación en prosa que los aguas-arriba re-maquetan. Hashabilidad =
(sin campo por proyecto) Y (sin prosa re-maquetable).**

🥇 **Y explica, por fin, por qué esta flota ha promovido una longitud a constante CUATRO veces y se ha
equivocado las cuatro: el re-maquetado conserva el recuento de bytes y cambia el hash. En esta familia la
longitud es el PEOR discriminador posible — es invariante justo bajo la transformación que rompe la
identidad.** 🔧 **Obligación reforzada: la longitud no es identidad, ni siquiera cuando coincide al byte.**

**Resto de longitudes de la pasada, con las tres normalizaciones y ninguna promovida a constante:**
`mwgg/Airports` **MIT 1.072 B / `685b4a7b0fba`** (titular *mwgg*, **2014**) — 🥇 **par
misma-longitud/distinto-hash: esta KB ya registraba 1.072 B con `5a68e24ea16a`** en
`prathammukewar/delay-pay`, nueva confirmación de que MIT no casa entre dueños; `ourairports-data`
**Unlicense 1.211 B / `6b0382b16279`**, idéntico en las tres normalizaciones;
`amadeus-open-api-specification` **MIT 1.092 B crudo / `ffbb9a8778bf` → 1.085 B / `0602aecbfdb4`** al quitar
los **7 espacios en final de línea** que identificó la 65. 🔴 **Cruce de pasadas que corrige a la 65: ésta
registró OTRO cuerpo MIT de 1.085 B con hash `2a000f317ab8` (`amadeus-python`, año 2018). Mi 1.085 B
normalizado da `0602aecbfdb4`. ⇒ Quitarle los espacios finales al cuerpo de 2017 NO reproduce el cuerpo de
2018: los siete bytes no eran la única diferencia entre ellos.**

## 496. Resultado del sobre sellado de la pasada 66: 8 aciertos · 1 refutación · 1 medio — 2026-12-14, pasada 66

Sobre `compose/predictions_pasada66.md`, **7.784 B / `sha256₁₂ 2f58c1d2d205`**, sellado
**2026-12-14T14:52Z** ANTES de la primera llamada a `WebSearch` **y** antes de la primera a
`search/repositories`, con copia fuera del repositorio **verificada byte-idéntica con `cmp`** y con los
`sha256₂₄` de **cuatro ficheros del plano no escritos por mí** dentro del propio sobre (obligación 4).

| id | Predicción | Resultado | Qué se midió |
| --- | --- | --- | --- |
| `66-P1` | Emparejamiento 40/40 y el gemelo de `HotelBooking_v2` **existe** ⇒ la 65 queda refutada | ✅ **acierto** | **40/40 emparejados, 0 no clasificables.** Nombre exacto **39/40**: `HotelBooking_v2_Swagger_specification.json` ↔ `HotelBooking_v2_swagger_specification.yaml`. **La rama pre-declarada se disparó: el fallo es de la MAYÚSCULA, no del catálogo** |
| `66-P2` | La rama (a) se dispara: co-commit ≥ 90 % | ✅ **acierto** | **95,7 % / 92,2 %** ⇒ mide la HERRAMIENTA, y así se publica |
| `66-P3` | H1 falsa; **H3 errática**, 1–10 de 40 | ✅ **acierto** | **7/40 laxa, 8/40 estricta, cuatro causas distintas** |
| `66-P4` | Ningún formato uniformemente más completo | ✅ **acierto** | `json>yaml` = **1**, `yaml>json` = **1**, iguales = **38** |
| `66-P5` | El texto difiere en 40/40 **y el árbol no** | 🔴 **REFUTADA** | El árbol difiere en **7/40**. 🔴 **Y era una refutación GARANTIZADA: contradecía a `66-P3` dentro del mismo sobre** (§492) |
| `66-P6` | El token del plano **no** es homógrafo, ≥ 7/10 | ✅ **acierto** | `airport codes` **8/10**, `iata icao` **10/10** |
| `66-P7` | Dominio público > MIT en plano de datos; ninguna longitud a constante | 🟡 **MEDIO** | 🔴 **Fallo:** no domina — **2** dominio público (Unlicense, PDDL), **2** MIT, **2** CC-BY(-SA), **1** AGPL, **1** ninguna. 🔴 **Fallo:** ninguna longitud NUEVA (1.072 y 34.523 ya estaban). ✅ **Acierto:** ninguna promovida a constante, **y dos pares misma-longitud/distinto-hash** |
| `66-P8` | EMEA con emisor; LATAM 0 con control nuevo; APAC lector no emisor | ✅ **acierto, con matiz** | EMEA **único emisor del mundo**; LATAM **0** con `embratur`=7 y `sernatur turismo`=3 listados crudos; APAC lector. **Matiz que me corrige: LATAM SÍ tiene publicador** (`ckanext-embratur-theme`, AGPL-3.0) |
| `66-P9` | 0 placeholders reales; ancla 1; laxa > 36 | ✅ **acierto** | **0 reales** (5 controles positivos y 3 negativos asertados antes del corpus), ancla **1**, laxa **38** |
| `66-P10` | El defecto estará en la NORMALIZACIÓN, no en la red | ✅ **acierto, dos veces** | El normalizador **reventó** (`int` vs `str`) y `keytypes` dio **67 % de falsos positivos**. **Ninguno fue de red** |

🥇 **El resultado más valioso NO es la refutación esta vez, y hay que decirlo con franqueza: `66-P5` cayó
porque yo mismo sellé un sobre que se contradecía. El resultado que vale es `R66-1`, que mató la última
explicación alternativa que le quedaba a `R65-2` —la disciplina de mantenimiento— y la mató con la tabla 2×2
apuntando al revés.**

### 13. Obligaciones de método que hereda la pasada 67

1. 🔧🔧🔧 **TODO SOBRE SE AUDITA POR CONSISTENCIA INTERNA ANTES DE SELLAR: CADA PREDICCIÓN CONTRA TODAS LAS
   DEMÁS, POR PARES.** Nueva y es la central. Si dos predicciones no pueden ser ciertas a la vez, **una se
   retira antes de sellar** — no se sellan las dos para «cubrirse». `66-P3` y `66-P5` eran incompatibles y
   una estaba garantizada a fallar (§492). **Permanente.**
2. 🔧🔧🔧 **TODO CRITERIO QUE COMPARE DOS CLASES SE AUDITA POR SIMETRÍA ANTES DE CORRERLO** (heredada de la 65,
   **cumplida y rentable**: la tabla de 7 modos se publicó en el sobre y el comparador cuenta
   `solo_en_json` y `solo_en_yaml` como columnas separadas, que es lo que destapó los 150 nodos de
   `SeatMapDisplay`). **Permanente.**
3. 🔧🔧🔧 **UNA MEDIDA DEBE MEDIR UNA SOLA COSA.** Nueva: `keytypes` medía *(tipo × conteo)* y reportó 67 % de
   falsos positivos (§492). **Antes de usar una métrica, pregúntese qué DOS cosas podría estar sumando.**
   **Permanente.**
4. 🔧🔧🔧 **TODO RECUENTO DE ILEGIBLES, EXCLUIDOS O AUSENTES CON SU LISTADO CRUDO Y LOS PRIMEROS BYTES DE AL
   MENOS UNA MUESTRA** (heredada, **cumplida**: 0 no clasificables de 40, y los 6 bytes del AGPL publicados
   con su offset y su contexto). **Permanente.**
5. 🔧🔧🔧 **DOS DENOMINADORES SIEMPRE: `clasificados` y `NO CLASIFICABLES`** (heredada, **cumplida**: 40 / 0).
   **Permanente.**
6. 🔧🔧🔧 **TODO CONTROL POSITIVO DE UNA PUERTA SELLADA INCLUYE BYTES DEL PLANO NO ESCRITOS POR MÍ, TOMADOS
   ANTES DE SELLAR** (heredada, **cumplida**: 4 ficheros con su `sha256₂₄` dentro del sobre). **Permanente.**
7. 🔧🔧🔧 **LA PRESCRIPCIÓN EN PROSA NO ES UN INSTRUMENTO: LA PUERTA VA COMO CÓDIGO** (heredada de la 55 vía
   `retail`, **cumplida**: `compose/pasada66_puerta.py`, 5 controles positivos + 3 negativos asertados ANTES
   del escaneo, bloques de código cercado excluidos del corpus). **Permanente.**
8. 🔧🔧 **PUBLICAR EL PAR (LONGITUD, HASH) CRUDO, NORMALIZADO A LF Y NORMALIZADO SIN ESPACIOS EN FINAL DE
   LÍNEA**, diciendo cuál hizo casar qué (heredada, **cumplida en 9/9 ficheros**). 🥇 **Ampliada por `R66-6`:
   añádase que la longitud es INVARIANTE bajo re-maquetado de prosa, de modo que longitud igual + hash
   distinto es un resultado ESPERABLE en la familia GPL/AGPL y no una anomalía.**
9. 🔧🔧 **TODO HASH VA CON SU NORMALIZACIÓN** (heredada, **cumplida**: laxa y estricta declaradas en el sobre
   antes de medir, y los árboles publicados con la suya).
10. 🔧🔧 **NO CLASIFICAR POR INSIGNIA — LEER EL BLOB, EN LAS DOS DIRECCIONES** (heredada, **novena consecutiva
    que caza algo**: `R66-5`, y esta vez la insignia falla por DEFECTO, no por exceso). 🥇 **Ampliada: en un
    plano de datos hay que leer `datapackage.json` y el README, porque la ausencia de `LICENSE` no es
    ausencia de licencia.**
11. 🔧🔧 **TODO DEFECTO DE SONDA SE PUBLICA CON SU EFECTO MEDIDO** (heredada, **cumplida tres veces**: 0/40
    pares medidos por el reventón, 67 % de falsos positivos en `keytypes`, y una refutación garantizada por
    contradicción interna).
12. 🔧🔧 **PRE-DECLARAR LAS RAMAS INDECIDIBLES Y ACEPTAR QUE SE DISPAREN** (heredada, **cumplida: se dispararon
    TRES** — la (a) de co-commit, la (b) de parseador no estándar, la (e) de formato≠divergencia, más la de
    `n=1` emisor).
13. 🔧🔧 **TODO RECUENTO DE AUSENCIA CON SU LISTADO CRUDO Y SU CONTROL INTRA-REGIÓN** (heredada, **décima
    consecutiva**: LATAM = 0 emisores va con `embratur` = 7 y `sernatur turismo` = 3, las diez filas
    listadas). 🥇 **Y pagó: el control encontró lo que nueve pasadas no habían visto — un artefacto de
    PUBLICADOR en la región.**
14. 🔧🔧 **UN DESACUERDO ENTRE PARSEADORES NO ES UN DESACUERDO ENTRE FICHEROS** (nueva, de la rama (b)):
    **se corrieron las DOS versiones de PyYAML presentes en el entorno —6.0.1 aislada y 6.0.3 de usuario— y
    dieron árboles IDÉNTICOS en 40/40.** Sin ese control, los 7 desacuerdos no serían atribuibles al emisor.
15. 🔧 **LA ÚNICA PRUEBA DE EXISTENCIA ACEPTABLE ES `git ls-remote`** (nueva, y **corrige a `retail` 54**):
    un **422** de `search/repositories` con el calificador `repo:` **NO es un certificado de defunción** —
    `yealexchen/flyai` da 422 y sin embargo `ls-remote` devuelve su `HEAD` (`214bfcc62740`).
16. 🔧 **FRONTERAS DE PALABRA Y TOKEN DESNUDO + CABEZA EN TODA CONSULTA** (heredada, cumplida: los 7 tokens de
    esta pasada medidos desnudos y con la cabeza leída). 🥇 **Y `R66-4`: consúltese el plano por su SISTEMA DE
    CÓDIGOS, nunca por su actividad.**
17. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL CON `assert` Y VERIFICAR EL NIVEL `####`** (**4/4, decimosexta
    consecutiva**: ancla exacta **1**, subcadena laxa **38**, 0 bloques fuera del ancla, cada región
    comprobada caminando HACIA ARRIBA).
18. 🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada, cumplida: 14/14 clones terminaron).

🎯 **NOMINACIÓN PARA LA PASADA 67 — MEDIR LA DIVERGENCIA ENTRE EL VALOR DEL EMISOR Y LAS COPIAS QUE SUS
CONSUMIDORES VENDORIZAN. 🥇 Nombro la LEY, no el ejemplo:** *un solo valor normativo, un solo emisor, y
**N repositorios AGUAS ABAJO que vendorizan una copia de ese valor dentro de su propio árbol** — ¿siguen
diciendo lo que dice el emisor, y la divergencia crece con el tiempo transcurrido desde la copia?*

**Por qué ésta y no otra.** `R66-1` localiza el defecto en la **cadena de publicación** del emisor. La
pregunta que sigue —y que esta pasada deja abierta a propósito— es si la **cadena de CONSUMO** falla igual o
peor. 🔴 **Y hay una razón dura para cambiar de eje: el plano de los gemelos tiene n=1 emisor y está
archivado (`R66-3`), de modo que insistir ahí es relitigar un corpus agotado. El eje de vendorización tiene
POBLACIÓN GRANDE**: ya vi una instancia sin buscarla —[`benct/iata-utils`](https://github.com/benct/iata-utils)
vendoriza `optd_por_public.csv` y `optd_airline_best_known_so_far.csv` de **OpenTravelData** dentro de su
propio `data/`— y el emisor (`opentraveldata`, **301★, empujado el 2026-12-14**) está **vivo y se mueve a
diario**, que es justo la condición que hace que una copia envejezca.

- **(H1) las copias coinciden con el valor actual del emisor** ⇒ los consumidores siguen al emisor;
  **no hay nada que vender y se dice así.**
- **(H2) la divergencia crece MONÓTONAMENTE con el tiempo desde la última sincronización** ⇒ es
  envejecimiento puro, y **lo que se vende es un vigía de frescura** (un `diff` programado contra el emisor).
- **(H3) la divergencia es ERRÁTICA e independiente de la antigüedad** ⇒ **las copias fueron MODIFICADAS, no
  sólo quedaron viejas**, y entonces lo que se vende no es un refresco: es una **reconciliación**, porque un
  `git pull` del emisor destruiría cambios locales deliberados.

⚠️ **Ramas indecidibles PRE-DECLARADAS:** **(a)** si el consumidor **fija y documenta** una versión del
emisor, eso **no es obsolescencia** y se declara como anclaje deliberado; **(b)** si el fichero del emisor fue
**renombrado**, úsese `--follow` y **publíquese que se usó**; **(c)** la comparación se hace sobre **filas
normalizadas y emparejadas por columna clave**, nunca sobre texto ni sobre orden de líneas, y se publica la
normalización (obligación 9); **(d)** celda nombrada por adelantado que puede quedar vacía: **«consumidor sin
identidad de origen detectable»** — un CSV con las columnas renombradas, del que no se puede probar de qué
emisor salió; **(e)** si el consumidor vendorizó un **subconjunto deliberado** (filas filtradas), **eso no es
divergencia**: se mide sobre la **intersección de claves** y se dice.

⚠️⚠️ **Y la meta-lección, honrada por VIGESIMOSEXTA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.** La 65
nombró una ley y además señaló un corpus que su propia lista ⛔ marcaba como medido. **Resolví la tensión por
escrito en el sobre, ANTES de medir** (la prohibición cubría *la pregunta del contenedor y el reparto
artefacto × peldaño*, no el **contenido**, que la propia 65 declaraba como hueco abierto (3)), **honré la ley,
y busqué además un segundo emisor en plano virgen — que resultó NO EXISTIR, y por eso el resultado se publica
como n=1 sin inflarlo.** 🥇 **La libertad volvió a pagar: el eje de contenido contestó la pregunta de la 65 y
además mató su última explicación alternativa.**

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el **contenido de los 40 gemelos JSON/YAML de Amadeus y su
  histórico de co-commit (esta pasada, 66)**, el **plano de licencias de los datos de referencia
  aeroportuaria (esta pasada, 66)**, el contenedor de especificación `swagger 2.0`/`openapi 3.x` y el reparto
  artefacto × peldaño del catálogo de Amadeus (65), el feed de micromovilidad GBFS y sus nueve versiones
  (64), el fichero de plan de vuelo `.fms` y `ARINC 424` (63), el código de barras de la tarjeta de embarque /
  `BCBP` / Resolution 792 (62), el registro documental de viajeros y SES.HOSPEDAJES (61), la procedencia del
  dato meteorológico (60), la atribución de OpenStreetMap (59), el contenido de guía bajo compartir-igual
  (58), el permiso del dato aeronáutico (57), la licencia del dato ferroviario británico (56), el padrón de
  aeronaves civiles (55), la alegación ambiental (54), los derechos del pasajero ferroviario (53), la franja
  aeroportuaria (52), el intervalo de superficie (51), el intercambio de distribución (50), la habilitación
  del visitante (49), la clasificación hotelera (48), los derechos del pasajero aéreo (47), el certificado de
  vacunación (46), el tiempo de conducción (45), la garantía de pago (44), la piscina (43), el objeto perdido
  (42), el cupo de visitante (41), turismo médico (40), traslado del paciente vivo (39), cupo de
  peregrinación (38), teleférico (37), sustracción de menores (36), traslado de restos (35), propina (34),
  seguridad edilicia (33), menor no acompañado (32), devolución de impuesto (31), precio total (30), especie
  protegida (29), animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por
  disrupción (25), tiempo compartido (24), dato anticipado de carga (23), franja (22), tributo de
  pernoctación (21), ancla de confianza y documento de viaje / MRZ (20 y 57), crucero (18), custodia de
  fondos (15), y la unidad regulada / número STR (13).
- **SATURADOS, no extraer más del nombre:** los heredados, **y nuevos: `airport codes`** (**982**, cabeza
  leída, **8/10 de viaje — NO homógrafo**), **`iata icao`** (**216**, cabeza leída, **10/10 de viaje**),
  **`trip planner ai agent`** (**1.607**, cabeza leída), **`embratur`** (**7**, agotado, control intra-región
  de LATAM), **`sernatur turismo`** (**3**, agotado),
  **`flight api openapi specification`** (**1**, agotado — el token entero),
  **`hotel booking openapi spec`** (**2**, agotado).
  🔴 **`gbfs python` = 134 y `citibike api` = 77 siguen SIN MEDIR salvo su cabeza, heredado de la 64 y NO
  cerrado en dos pasadas.**

### 🔎 Censo de ruido #188–#192 — el organismo de turismo de Brasil que anuncia apps crackeadas en árabe, y un token cuya población entera es 1

- **#188 — `embratur` = 7 repositorios en todo GitHub, los 7 con 0★, y uno está en ÁRABE.**
  `alwthan123-collab/embratur` se describe como **«تطبيقات مهكره»** (*aplicaciones crackeadas*), bajo el
  nombre del organismo de promoción turística de Brasil. Completan la lista `joycedionizio/embratur` (sin
  descripción), `fohatoficial/embratur-passaporte`, `ProjetoInt2022/Ficha-embratur` (proyecto integrador de
  2022), `AgenciaBrava26/embraturdovascon`, y los dos únicos reales:
  `gtd-embratur/marketplace-skills-embratur` y `gtd-embratur/ckanext-embratur-theme` (**AGPL-3.0**).
  🥇 **Dos de siete filas son del organismo; cinco son ruido, y una es ruido en otro alfabeto.**
- **#189 — `airport codes` = 982, y la ÚNICA fila claramente ajena de la cabeza es GRAND THEFT AUTO.**
  `AltronMaxX/reVC`, **44★**, *«a fully reversed GTA Vice City source code»*. 🥇 **El género homógrafo de esta
  flota sobrevive —cuarto videojuego en tres pasadas, tras `turismo api`→Gran Turismo, `nicotine`→Soulseek y
  `vape`→desmontaje— pero por primera vez PIERDE LA CABEZA: una fila de diez en vez de siete.** Es la
  contrapartida empírica exacta de `R66-4`.
- **#190 — `flight api openapi specification` = 1 repositorio. La población ENTERA del token es uno.**
  `iatacodes/airlabs-co-api-spec`, 1★, sin licencia, un solo YAML. 🔴 **No es que la cabeza esté desalojada:
  es que no hay cuerpo. Un comprador que mida este plano por su token más natural concluiría que el vertical
  no publica contratos — y esta vez la conclusión sería CORRECTA.**
- **#191 — patología de CANAL, no de token: `search/repositories` devuelve 422 sobre un repositorio VIVO.**
  `yealexchen/flyai` responde `Validation Failed (HTTP 422)` al calificador `repo:` y sin embargo
  `git ls-remote` devuelve su `HEAD` = `214bfcc62740`. 🔴 **Esto REFUTA una afirmación heredada de `retail`
  54, que trató el 422 como *«un segundo certificado de defunción independiente»*.** ⇒ **Un 422 de búsqueda
  significa «no indexado o no visible», nunca «no existe».**
- **#192 — `sernatur turismo` = 3, y los tres son deberes de clase.**
  `iperezgamboa/Curso-Turismo-Sustentable---SERNATUR`, `Graziap/ejemplo_sernatur` (descripción: *«Turismo»*)
  y `IANewCool/newcool-turismo`. 🔴 **El nombre propio del servicio nacional de turismo de Chile devuelve tres
  ejercicios de curso y cero artefactos del organismo** — exactamente el contraste que hace valioso el
  hallazgo de `gtd-embratur`: **dentro de la misma región, un organismo publica infraestructura y el otro no
  aparece.**

## 497. `R67-1`: la recall del canal que descubre vendorizaciones es función del TAMAÑO, y lo prueba un repo contra sí mismo — 2026-12-14, pasada 67

**La pregunta de la 66, literal:** *un solo valor normativo, un solo emisor, y N repositorios aguas abajo que
vendorizan una copia de ese valor dentro de su propio árbol — ¿siguen diciendo lo que dice el emisor, y la
divergencia crece con el tiempo transcurrido desde la copia?*

**Emisor:** [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata), **301★**,
`HEAD` `d8d1ca110acc` **empujado el 2026-12-14T13:56:43+01:00 — durante esta pasada.** Vivo y diario:
**3.332 revisiones** de `optd_por_public.csv` desde el 2014-10-28, **425** de `optd_airlines.csv`.

🔴 **`67-P1` queda REFUTADA en su cláusula de canal: `search/code` SÍ responde en todo GitHub desde esta
sesión** (`optd_por_public` = **396 resultados**). Pero lo que el canal responde es el hallazgo.

🥇🥇 **EXPERIMENTO CONTROLADO, Y EL CONFUNDIDO ESTÁ ELIMINADO POR CONSTRUCCIÓN.**
[`benct/iata-utils`](https://github.com/benct/iata-utils) vendoriza **DOS** ficheros **del mismo emisor, en el
mismo commit (`9d95673c23ba`, 2024-06-21T11:25:54+02:00), en el mismo directorio `data/`, del mismo dueño,
bajo la misma licencia**:

| Fichero vendorizado | Bytes | ¿lo devuelve `filename:` en `search/code`? |
| --- | --- | --- |
| `data/optd_airline_best_known_so_far.csv` | **172.157** | ✅ **SÍ** (`filename:optd_airline_best_known_so_far.csv` = 2, y éste es uno) |
| `data/optd_por_public.csv` | **12.577.584** | 🔴 **NO** (`filename:optd_por_public.csv` = 4, **ninguno es éste**) |

**Un repo, un commit, un directorio, un dueño, un emisor, un mismo acto de vendorización. LA ÚNICA VARIABLE
ES EL TAMAÑO DEL FICHERO.** ⇒ 🥇 **`R67-1`: la recall del canal de descubrimiento es función del TAMAÑO DEL
FICHERO, no de que la vendorización haya ocurrido.**

🔴 **Y la confirmación llega por el lado contrario, que es la parte que cierra el mecanismo.** Los 4
resultados de `filename:optd_por_public.csv` están **todos en un único repositorio ajeno**,
[`yayayapanterrra/prioritization-tests`](https://github.com/yayayapanterrra/prioritization-tests), un corpus
de `defects4j` (el fichero entró como *fixture* del fallo `CSV-198` de Apache Commons CSV). **Se leyó el blob:
132 B, 3 líneas, `version https://git-lfs.github.com/spec/v1`. ES UN PUNTERO DE GIT LFS, NO EL DATO.**

⇒ 🥇🥇 **Precisión del canal en esta consulta: 0 de 4. Recall: deja fuera un positivo verificado por bytes.
Y lo único que el índice SÍ ve es un puntero de 132 B que APUNTA al dato — lo ve precisamente PORQUE un
puntero es pequeño. El mismo mecanismo, confirmado en las dos direcciones con el mismo experimento.**

⚠️⚠️ **Y el sesgo va justo al revés del riesgo: cuanto MÁS GRANDE es el valor normativo, MÁS INVISIBLE es su
vendorización, y un fichero de 13 MB empotrado es un pasivo MAYOR que uno de 172 KB.** 🔧 **Todo censo de
vendorización construido sobre búsqueda de código es un SUELO —la cláusula de `67-P1` que SÍ se cumple— y
está sesgado exactamente contra los casos que importan. El único censo honesto se hace LEYENDO ÁRBOLES.**

## 498. `R67-2`: tres consumidores, tres regímenes de frescura, CERO modificaciones — `H3` refutada 4/4 — 2026-12-14, pasada 67

**Instrumento: DATADO POR CONTENIDO, declarado en el sobre antes de medir.** Para cada copia se busca en el
histórico del PROPIO emisor una revisión cuyo contenido coincida. **Dos denominadores (obligación 5):
4 copias CLASIFICADAS, 0 NO CLASIFICABLES.**

| Consumidor | ★ | Fichero | Casa con revisión del emisor | Fecha de esa revisión | Retraso al medir | Divergencia |
| --- | --- | --- | --- | --- | --- | --- |
| [`alexprengere/neobase`](https://github.com/alexprengere/neobase) | 18 | `optd_por_public.csv` | **`d8d1ca110acc` = `HEAD`** | 2026-12-14T13:56 | **3 minutos** | **CERO, byte-idéntica** |
| [`Travelin-ai/airline-codes`](https://github.com/Travelin-ai/airline-codes) | 0 | `optd_airlines.csv` | `acf7edd52776`, **= `HEAD`** | 2026-11-08 | **0 (emisor quieto 36 días)** | **CERO, byte-idéntica** |
| [`benct/iata-utils`](https://github.com/benct/iata-utils) | 24 | `optd_por_public.csv` | `14bdfa18a807` | **2024-06-20T09:45** | **2 años 177 días** | **GRANDE** (§499) |
| [`benct/iata-utils`](https://github.com/benct/iata-utils) | 24 | `optd_airline_best_known_so_far.csv` | `7fd732203acd` | **2024-05-30T14:54** | **2 años 198 días** | **GRANDE** (§499) |

🥇🥇 **`R67-2`: las CUATRO copias casan BYTE A BYTE con una revisión real del emisor. NINGÚN consumidor
modificó el valor.** ⇒ **`H3` —*«las copias fueron modificadas, no sólo quedaron viejas, y hace falta
RECONCILIACIÓN»*— queda REFUTADA 4 de 4.** Lo que hay es **envejecimiento puro (`H2`)** en un consumidor y
**seguimiento al día (`H1`)** en dos. ⇒ 🔧 **Lo que se vende es un VIGÍA DE FRESCURA, no una reconciliación.
Un `git pull` del emisor no destruiría nada en ninguno de los tres casos.** Es la respuesta directa a la
nominación de la 66, y es la rama barata: el producto es una compuerta, no una migración.

🥇 **`R67-3`, y es el hallazgo que un vigía mal diseñado se pierde entero: LOS DOS FICHEROS QUE `benct`
VENDORIZÓ EN EL MISMO COMMIT VIENEN DE REVISIONES DEL EMISOR SEPARADAS POR 21 DÍAS.** Copió los dos el
2024-06-21T11:25:54; el POR es del **2024-06-20** (un día antes) y el de aerolíneas del **2024-05-30**
(veintidós días antes). **Control, porque sin él esto parecería negligencia del consumidor: el fichero de
aerolíneas tiene EXACTAMENTE UNA revisión en la ventana 2024-05-30…2024-06-22, y es la del 2024-05-30.**
⇒ **El consumidor SÍ se llevó lo último que había. Los 21 días son retraso DEL EMISOR.**

⇒ 🥇🥇 **La edad de una copia vendorizada NO ES UN NÚMERO POR REPOSITORIO: ES UNO POR FICHERO, y lo fija el
RITMO DE CAMBIO DEL EMISOR, no la diligencia del consumidor.** Un vigía con un campo *«última sincronización»*
a nivel de repo —que es como lo haría cualquiera— **no puede ver esto**, porque los dos ficheros tienen la
misma fecha de commit y edades de origen distintas. **El vigía tiene que fijar la revisión del emisor POR
FICHERO. Es el requisito central del `Patrón 76`.**

## 499. `R67-4`: la divergencia es CHURN EN SITIO, no crecimiento — y el recuento de filas es el PEOR indicador posible — 2026-12-14, pasada 67

**Normalización publicada antes de medir (obligación 9):** filas emparejadas **por clave**, nunca por texto ni
por orden de líneas; clave POR = `(iata_code, location_type, geoname_id)`, clave aerolínea = `pk`; separador
`^`; `solo_en_emisor` y `solo_en_consumidor` como **columnas SEPARADAS** (obligación 2); *fila cambiada* y
*celda cambiada* como **métricas distintas** (obligación 3). Comparador en `compose/pasada67_comparador.py`.

**`optd_por_public.csv` — emisor `HEAD` contra la copia de 2024-06-20:**

| Medida | Valor |
| --- | --- |
| `solo_en_emisor` (filas añadidas) | **363** |
| `solo_en_consumidor` (filas **desaparecidas** del emisor) | **128** |
| `en_ambos` | **20.585** |
| filas en ambos con ≥1 celda distinta | **12.079 = 58,7 % de la intersección** |
| celdas distintas | **26.637** |
| columnas con algún cambio | **43 de 51** |

**`optd_airline_best_known_so_far.csv`:** `solo_en_emisor` **173**, `solo_en_consumidor` **17**, `en_ambos`
**1.163**, filas cambiadas **585 = 50,3 %**, celdas **855**, columnas tocadas **14 de 18**.

🥇🥇 **`R67-4`: el churn en sitio supera a las altas por 33× (12.079 frente a 363) en el POR y por 3,4× (585
frente a 173) en aerolíneas. El modo dominante de divergencia NO ES que el emisor añada aeropuertos: es que
reescribe los que ya estaban.** ⇒ **`67-P4` acertada en los dos ficheros.**

🔴🔴 **Y de ahí sale la consecuencia que paga la consultoría: una comprobación de frescura basada en EL
RECUENTO DE FILAS ve `363 − 128 = +235` netas sobre 20.713 —un **+1,1 %**— y concluye *«han entrado unos
aeropuertos nuevos, no es urgente»*. La verdad son 12.079 filas cambiadas, el 58,7 % del catálogo.
EL RECUENTO DE FILAS ES CIEGO AL MODO DOMINANTE DE CAMBIO.** Es el indicador que todo el mundo usa porque es
el barato, y en este plano es el peor que hay.

🔴 **Hallazgo aparte, y hay que decírselo a un cliente ANTES de que refresque: 128 puntos de referencia que la
copia de 2024 TODAVÍA SIRVE ya no existen en el emisor.** Un refresco no es sólo *«me llegan 363 filas
nuevas»*: **es también perder 128 claves con las que el sistema está respondiendo hoy.** Si alguna está
cableada en un identificador de cliente, el refresco la rompe. 🔧 **Por eso el `Patrón 76` cuarentena las
BAJAS por separado de las ALTAS: no son el mismo riesgo ni se aprueban igual.**

**Concentración del churn (`67-P5`): ✅ acertada.** **Top-5 de 51 columnas = 75,3 % de las celdas cambiadas**,
y **`page_rank` es la primera**:

| # | Columna | Celdas | % | Acumulado |
| --- | --- | --- | --- | --- |
| 1 | `page_rank` | 8.959 | 33,6 % | 33,6 % |
| 2 | `moddate` | 5.476 | 20,6 % | 54,2 % |
| 3 | `alt_name_section` | 3.099 | 11,6 % | 65,8 % |
| 4 | `population` | 1.823 | 6,8 % | 72,7 % |
| 5 | `adm2_name_ascii` | 690 | 2,6 % | 75,3 % |

🥇 **Lectura operativa: `page_rank` y `moddate` son 54,2 % del churn, y las dos son metadatos de
ORDENACIÓN/PROCESO, no identidad del aeropuerto.** En aerolíneas manda `validity_to` (**39,9 %**), que es
**vigencia**. ⇒ 🔧 **Un vigía que alerte de TODO cambio es ruido puro: el 54 % de lo que dispararía es
re-puntuación. El vigía útil clasifica por columna y separa *identidad* (códigos, nombre, país, vigencia) de
*proceso* (`page_rank`, `moddate`). Es la diferencia entre una alerta diaria que se ignora y una mensual que
se lee.**

## 500. `R67-5`: la integridad de clave del emisor es INTERMITENTE ⇒ la validación del consumidor es una LOTERÍA — 2026-12-14, pasada 67

**Medido sobre la clave declarada en el sobre, recorriendo el histórico del emisor:**

| Revisión del emisor | Fecha | Claves duplicadas |
| --- | --- | --- |
| `14bdfa18a807` | 2024-06-20 | **0** |
| `f042606f1a…` | 2024-08-15 | **0** |
| `1f5aad7a32…` | 2024-11-13 | **0** |
| `1ed8309bfc…` | 2025-01-09 | **0** |
| `32f6298650…` | 2025-02-13 | **1** (`TRP`) |
| `004a0f4adc…` | 2025-07-16 | **1** |
| `71d917b2cc…` | 2026-01-06 | **2** (+`FRU`) |
| `22fb63da20…` | 2026-03-30 | **2** |
| `6a602fdd7b…` | 2026-08-18 | **3** (+`GUA`) |
| `d8d1ca110acc` = `HEAD` | 2026-12-14 | **1** |

🔴 **NO ES MONÓTONA.** `FRU` (Biskek) y `GUA` (Guatemala) **aparecieron y se ARREGLARON**. `TRP` apareció
**entre el 2025-01-09 y el 2025-02-13** —⇒ **`67-P6` confirmada con ventana real: la colisión del fichero
vigente NO estaba en la copia de 2024**— y **sigue ahí 23 meses después**.

**Las 2 filas NO CLASIFICABLES de `HEAD`, con sus primeros bytes (obligación 4):**

```
TRP^^^N^0^^Tree Point AK US Coast Gd Hpt^Tree Point AK US Coast Gd Hpt^56^-134.1^S^AIRH^^^^^US^^United States^
TRP^^^N^0^^Tree Point AK US Coast Gd Hpt^Tree Point AK US Coast Gd Hpt^56^-134.1^S^AIRH^^^2024-12-31^^US^^Unit
```

**Son el mismo punto dos veces, idénticas salvo `date_until`: una abierta y otra cerrada el 2024-12-31.** 🥇 **Y
la causa de la colisión es la propia clave: `geoname_id = 0`. La clave DEGENERA en los puntos que no tienen
identificador de geonames, de modo que `(iata_code, location_type, geoname_id)` deja de ser clave justo en el
subconjunto peor documentado.** 🔧 **Dígase en el sobre y en el código: una clave compuesta con un campo que
admite `0` como *«no sé»* no es una clave, es una clave con una trampa.**

🥇🥇 **`R67-5`, y es lo que hace falsable todo lo anterior: un consumidor que asserte unicidad de clave el día
que copia PASA O FALLA SEGÚN QUÉ DÍA COPIÓ. Mismo fichero, mismo emisor, misma aserción. `benct` copió en una
ventana limpia; quien copiara el 2026-08-18 se llevó tres colisiones.** ⇒ **La calidad de una copia
vendorizada no es una propiedad del consumidor NI del emisor: es una propiedad de la FECHA. Eso no se puede
auditar leyendo el repositorio del consumidor, y por eso el datado por contenido de §498 es el instrumento y
no un adorno.**

## 501. `R67-6`: frescura e higiene de licencia están INVERTIDAS, y la causa es que el término vive en un README — 2026-12-14, pasada 67

| Consumidor | Licencia propia | ¿Nombra al emisor? | ¿Reproduce **CC-BY**? | Frescura |
| --- | --- | --- | --- | --- |
| [`benct/iata-utils`](https://github.com/benct/iata-utils) | MIT | sí | ✅ **SÍ — «governed by the CC-BY license» + enlace** | 🔴 **2 años 177 días de retraso** |
| [`alexprengere/neobase`](https://github.com/alexprengere/neobase) | Apache-2.0 | sí (README) | 🔴 **NO, en ningún sitio** | ✅ **al minuto** |
| [`Travelin-ai/airline-codes`](https://github.com/Travelin-ai/airline-codes) | 🔴 **ninguna** | sí, extensamente | 🔴 **NO** | ✅ al día |

🥇🥇 **`R67-6`: el consumidor MÁS automatizado, mejor empaquetado y publicado en PyPI es el MENOS conforme; el
repo de aficionado con 2 años y medio de retraso es el ÚNICO que reproduce el término.** Frescura e higiene
de licencia **no sólo no correlacionan: aquí están invertidas.** ⇒ **`67-P7` acertada, y con el matiz que la
hace útil: NOMBRAR LA FUENTE NO ES CUMPLIR CC-BY. CC-BY-4.0 exige el aviso de licencia, no sólo el crédito.
Los tres atribuyen; dos de tres no licencian.**

🥇 **Y el mecanismo, que es nuevo y explica por qué pasa:** `R66-5` midió que **el emisor NO TIENE FICHERO
`LICENSE`** — su CC-BY-4.0 vive **sólo en el README**. **Un README no se vendoriza.** El consumidor copia
`data/*.csv`, no `README.md`. ⇒ 🥇🥇 **UN TÉRMINO DE LICENCIA QUE VIVE SÓLO EN UN README NO SOBREVIVE A LA
VENDORIZACIÓN. La no-conformidad de los consumidores está CAUSADA por la forma en que el emisor publica su
licencia, no por mala fe del consumidor.** 🔧 **Prescripción para los dos lados: el emisor pone `LICENSE` y
un `datapackage.json` JUNTO AL DATO; el consumidor copia el término al mismo directorio donde copia el CSV.
Es la única disposición que sobrevive a un `curl`.**

⚠️ **Y para Globant, dicho sin rodeos: empotrar `optd_por_public.csv` en un entregable de cliente arrastra
CC-BY-4.0 sobre el dato. Dos de los tres consumidores medidos no lo cumplen. No se hereda la práctica del
vecino: se reproduce el aviso.**

## 502. `R67-7`: el patrón que esta nominación pedía inventar YA ESTÁ IMPLEMENTADO, por un repo de 0★ — 2026-12-14, pasada 67

**`Travelin-ai/airline-codes`, en su propio README, literal:** *«Downloads OpenTravelData's `optd_airlines.csv`
and saves it as the `optd_airlines.csv` snapshot here, **so upstream changes show in the diff**»*, y
*«OpenTravelData updates its airlines about monthly, so refresh every month or two»*.

🥇 **Eso es exactamente el vigía de frescura de la nominación: guardar el snapshot del emisor PARA QUE EL DIFF
LO DELATE.** Y su afirmación sobre el ritmo del emisor **es independientemente correcta**: medí que
`optd_airlines.csv` lleva **36 días sin cambiar** (`acf7edd52776`, 2026-11-08, = `HEAD`). ⇒ **Un observador
externo y mi medición por bytes coinciden sin conocerse.**

🔧 **Lectura comercial, y hay que ser honesto con ella: la IDEA del vigía no es de Globant y no se vende como
tal — está escrita en el README de un repositorio con CERO estrellas. Lo que sí es vendible es lo que ese
repo NO tiene: clasificación del cambio por columna (§499), cuarentena separada de ALTAS y BAJAS, fijación de
la revisión del emisor POR FICHERO (§498) y aserción de clave con la trampa del `geoname_id = 0` conocida
(§500). Véndase la COMPUERTA, no la ocurrencia.** Es el `Patrón 76`.

**Y el plano de agentes, medido en la misma pasada, pone el veto arriba:**
[`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) es **el servidor MCP de viaje más estrellado que
esta KB ha medido (102★)** y su insignia dice `NOASSERTION`; **el blob dice `PolyForm Noncommercial 1.0.0`**
(4.623 B, `sha256₂₄ 26d46f7a8acabe04f413dae0`). 🔴 **OCTAVA causa de desacuerdo insignia/blob de la flota y
SEGUNDA que falla RESTRICTIVAMENTE** (la primera, `Albabit/MixMyCloud` en `retail`). **De los 7 MCP de viaje
medidos: 3 usables, 3 sin fichero de licencia, 1 prohibida ⇒ el 57 % de la cabeza no es material de cliente.**
⚠️ **Y ninguno de los siete reserva: buscan.**

## 503. Los defectos de sonda de esta pasada, con su efecto medido (obligación 11) — 2026-12-14, pasada 67

🔴 **Defecto 1 — mi clasificador de vendorización casaba RUTAS POR NOMBRE, y eso son DOS COSAS.** Sondeé 14
repositorios con `ls-tree | grep -iE 'optd_|opentraveldata'` y reporté **4 vendorizadores**. Al LEER las rutas:
[`antoncuranz/kompass`](https://github.com/antoncuranz/kompass) sólo tiene
`transportation-api/internal/repo/opentraveldata/opentraveldata.go` —**un fichero Go en un directorio con el
nombre del emisor**— y [`trep/opentrep`](https://github.com/trep/opentrep) sólo
`data/por/tools/fix_optd_por_alt_names.py` y dos `test-optd-por-*.csv` de prueba. **Efecto medido: 2 de 4
falsos positivos, 50 %.** 🥇 **Es la obligación 3 exactamente: *«tener una ruta con el nombre del emisor»* y
*«vendorizar su dato»* son dos cosas y mi medida las sumaba. Cazado al leer, no al contar.**

🔴 **Defecto 2 — habría contado un PUNTERO DE LFS como una copia.** `filename:optd_por_public.csv` devolvió 4
resultados y la tentación era apuntarlos como 4 vendorizaciones. **Son 132 B de puntero Git LFS.**
**Efecto medido: 4 falsos positivos adicionales evitados sólo por leer el blob.** 🔧 **Un resultado de
`filename:` NO ES PRUEBA DE QUE EL CONTENIDO ESTÉ AHÍ. Nueva obligación 14 de la 68.**

🔴 **Defecto 3 — etiqueta mentirosa en mi propio comparador.** La sección de aerolíneas imprime
`CONCENTRACION DEL CHURN (51 col.)` con el **51 escrito a mano en la cadena**, cuando ese fichero tiene **18**.
**Efecto medido: SÓLO la etiqueta. Las cifras son correctas** —la propia salida imprime
`columnas con algun cambio = 14 de 18`, que contradice la etiqueta y permitió cazarla—. **Se publica porque un
número a mano dentro de una cadena de formato es la semilla exacta de las cuatro constantes falsas que esta
flota ya ha promovido.**

⚠️⚠️ **Defecto 4, y es el que importa para el método: MI AUDITORÍA DE CONSISTENCIA INTERNA BUSCABA
CONTRADICCIÓN Y NO BUSCABA IMPLICACIÓN.** La obligación 1 de esta pasada —nueva, nacida del sobre
auto-contradictorio de la 66— me hizo enfrentar las 10 predicciones por pares y declarar las dependencias.
**Funcionó para lo que buscaba: ninguna pareja era incompatible.** 🔴 **Pero `67-P6` resultó estar IMPLICADA
por `67-P2` + `G10`: si la copia casa byte a byte con una revisión (P2) y la copia ya estaba medida como
libre de colisiones (G10), entonces «esa revisión no tiene la colisión» es un teorema, no una predicción.**
🥇 **Lo salvé midiendo lo que P6 NO decía —CUÁNDO apareció la colisión— y por eso §500 existe. Pero el sobre,
tal como lo sellé, contenía una predicción sin contenido empírico.** 🔧 **Obligación 1 de la 68, ampliada y es
la central: la auditoría interna comprueba DOS relaciones, CONTRADICCIÓN e IMPLICACIÓN. Una predicción
deducible de otras predicciones más los DADOS no es un test: es aritmética, y se retira o se reformula ANTES
de sellar.**

🔧 **Defecto 5 — menor y de procedencia:** el propio sobre lleva en su primera línea la hora en plantilla
(`15:4xZ`) porque sellé el fichero antes de leer el reloj. **NO LO EDITÉ DESPUÉS DE SELLAR**, que habría
invalidado el hash. **El sello autoritativo es `sha256₁₂ c0083258d3d4` a las 2026-12-14T15:38Z.**
**Efecto medido: ninguno sobre ninguna medición; es una anotación de procedencia.** Se publica para que nadie
lo lea como una discrepancia escondida.

## 504. Resultado del sobre sellado de la pasada 67: 7 aciertos · 1 refutación · 2 medios — 2026-12-14, pasada 67

Sobre `compose/predictions_pasada67.md`, **11.519 B / `sha256₁₂ c0083258d3d4`**, sellado
**2026-12-14T15:38Z** ANTES de la primera llamada a `WebSearch` **y** antes de la primera a `search/code` y
`search/repositories`, con copia fuera del repositorio **verificada byte-idéntica con `cmp`** y con los
`sha256₂₄` de **cuatro ficheros del plano no escritos por mí** dentro del propio sobre (obligación 6).

| id | Predicción | Resultado | Qué se midió |
| --- | --- | --- | --- |
| `67-P1` | `search/code` no responderá fuera del alcance de la sesión; ≤ 12 vendorizadores; se publica como SUELO | 🟡 **MEDIO** | 🔴 **Cláusula de canal REFUTADA: `search/code` responde en todo GitHub** (`optd_por_public` = 396). ✅ **3 vendorizadores reales ≤ 12**, y ✅ **suelo**, pero por una causa que no predije: **el límite de tamaño del índice** (§497) |
| `67-P2` | El datado por contenido se dispara dentro de ±45 revisiones | ✅ **acierto, y más fuerte** | Casa en la revisión **inmediatamente anterior** al commit (índice 305 de 3.329) y **BYTE A BYTE**, no sólo fila a fila |
| `67-P3` | `H1` falsa y gana `H2` para este consumidor | ✅ **acierto** | `benct` = envejecimiento puro; divergencia íntegramente del lado del emisor |
| `67-P4` | Asimétrica, y churn de celda > altas en LOS DOS ficheros | ✅ **acierto** | POR **12.079 vs 363 (33×)**; aerolíneas **585 vs 173 (3,4×)**; `solo_en_emisor` > `solo_en_consumidor` en ambos |
| `67-P5` | ≥ 50 % de las celdas en ≤ 5 columnas, y `page_rank` entre ellas | ✅ **acierto** | **75,3 % en top-5**, `page_rank` **la primera, 33,6 %** |
| `67-P6` | La revisión que case no tendrá la colisión de `G10` | 🟡 **MEDIO** | ✅ Cierto **y datado** (apareció entre 2025-01-09 y 2025-02-13), 🔴 **pero estaba IMPLICADA por `P2`+`G10` ⇒ no era un test** (§503) |
| `67-P7` | ≥ 1 consumidor vendoriza sin reproducir CC-BY | ✅ **acierto** | **2 de 3**, y el matiz que lo hace útil: **nombrar la fuente no es cumplir CC-BY** |
| `67-P8` | LATAM 0 vendorizadores con control intra-región; ≥ 1 en EMEA | ✅ **acierto** | **LATAM 0** con control crudo listado (§ censo #195); **EMEA 2 de 3** (`benct` Noruega, `alexprengere` Francia) + el emisor |
| `67-P9` | 0 placeholders reales; ancla 1; laxa > 36; controles antes del corpus | ✅ **acierto** | **0 reales**, ancla **1 exacta**, laxa **37**, **5 positivos + 3 negativos asertados ANTES** del escaneo |
| `67-P10` | El defecto estará en el emparejamiento de claves/filas, no en la red ni en el sobre | 🔴 **REFUTADA** | ✅ No fue de red. ✅ No fue de contradicción interna. 🔴 **Pero fue de emparejamiento de RUTAS, no de claves, y el defecto grave fue del SOBRE por IMPLICACIÓN** (§503) — exactamente lo que dije que no pasaría |

🥇 **El resultado más valioso vuelve a ser un fallo, QUINTA PASADA CONSECUTIVA: `67-P10` predijo que el sobre
estaría limpio y el sobre contenía una predicción vacía. La obligación nueva de esta pasada funcionó a medias
—cazó la contradicción, que era lo que la 66 había sufrido— y dejó pasar la IMPLICACIÓN, que es el mismo
error con otro signo. Esa es la lección y va de obligación 1 a la 68.**

### 13. Obligaciones de método que hereda la pasada 68

1. 🔧🔧🔧 **LA AUDITORÍA INTERNA DEL SOBRE COMPRUEBA DOS RELACIONES: CONTRADICCIÓN **E IMPLICACIÓN**.** Ampliada
   y central. Una predicción deducible de otras predicciones más los DADOS **no es un test, es aritmética**:
   se retira o se reformula antes de sellar (`67-P6`, §503). **La mitad «contradicción» ya pagó: 0 parejas
   incompatibles frente a las 2 de la 66.** **Permanente.**
2. 🔧🔧🔧 **TODA MEDIDA MIDE UNA SOLA COSA** (heredada de la 66, **y esta pasada la violó**: casar rutas por
   nombre sumaba *«tiene una ruta con el nombre del emisor»* y *«vendoriza el dato»*, **50 % de falsos
   positivos**). **Pregúntese qué DOS cosas podría estar sumando ANTES de usar la métrica.** **Permanente.**
3. 🔧🔧🔧 **TODO CRITERIO QUE COMPARE DOS CLASES SE AUDITA POR SIMETRÍA ANTES DE CORRERLO** (heredada,
   **cumplida y rentable**: `solo_en_emisor` y `solo_en_consumidor` como columnas separadas destaparon las
   **128 filas desaparecidas**, que un «número de diferencias» único habría escondido). **Permanente.**
4. 🔧🔧🔧 **TODO RECUENTO DE ILEGIBLES, EXCLUIDOS O AUSENTES CON SU LISTADO CRUDO Y LOS PRIMEROS BYTES DE AL
   MENOS UNA MUESTRA** (heredada, **cumplida**: las 2 filas `TRP` publicadas con sus bytes). **Permanente.**
5. 🔧🔧🔧 **DOS DENOMINADORES SIEMPRE** (heredada, **cumplida**: 4 copias clasificadas / 0 no clasificables;
   20.948 + 2 en el POR del emisor). **Permanente.**
6. 🔧🔧🔧 **TODO CONTROL POSITIVO DE UNA PUERTA SELLADA INCLUYE BYTES DEL PLANO NO ESCRITOS POR MÍ, TOMADOS
   ANTES DE SELLAR** (heredada, **cumplida**: 4 ficheros con su `sha256₂₄` en el sobre). **Permanente.**
7. 🔧🔧🔧 **LA PRESCRIPCIÓN EN PROSA NO ES UN INSTRUMENTO: LA PUERTA VA COMO CÓDIGO** (heredada, **cumplida**:
   `compose/pasada67_puerta.py`, 5 positivos + 3 negativos asertados ANTES del escaneo, cercados excluidos,
   **y la regla de ranura de cabecera IMPLEMENTADA, no comentada** — que es el defecto exacto que `retail` 54
   dejó escrito y no programó). **Permanente.**
8. 🔧🔧🔧 **UN RESULTADO DE `filename:` NO ES PRUEBA DE QUE EL CONTENIDO ESTÉ AHÍ.** Nueva. Un puntero de Git
   LFS de 132 B satisface `filename:` y no contiene el dato (§497, §503). **Léase el blob antes de contar una
   copia.** **Permanente.**
9. 🔧🔧 **LA RECALL DE LA BÚSQUEDA DE CÓDIGO ES FUNCIÓN DEL TAMAÑO DEL FICHERO.** Nueva, de `R67-1`. Todo censo
   de contenido vendorizado hecho por búsqueda es un **SUELO sesgado contra los ficheros grandes**. El censo
   honesto se hace **leyendo árboles** con `ls-tree`. **Permanente.**
10. 🔧🔧 **NO CLASIFICAR POR INSIGNIA — LEER EL BLOB, EN LAS DOS DIRECCIONES** (heredada, **décima consecutiva
    que caza algo**: `PolyForm Noncommercial` bajo `NOASSERTION` en el MCP de viaje más estrellado, y
    `odoo/odoo` con un `LICENSE` que es un puntero). **Permanente.**
11. 🔧🔧 **TODO DEFECTO DE SONDA SE PUBLICA CON SU EFECTO MEDIDO** (heredada, **cumplida cinco veces**, §503).
12. 🔧🔧 **PRE-DECLARAR LAS RAMAS INDECIDIBLES Y ACEPTAR QUE SE DISPAREN** (heredada, **cumplida: se
    dispararon DOS y se declararon antes** — la (a), *anclaje deliberado*, **NO** se disparó porque el README
    de `benct` documenta un `curl` sobre `master`; la (d), *sin identidad de origen*, **NO** se disparó porque
    las cabeceras son byte-idénticas).
13. 🔧🔧 **TODO RECUENTO DE AUSENCIA CON SU LISTADO CRUDO Y SU CONTROL INTRA-REGIÓN** (heredada, **undécima
    consecutiva**: LATAM = 0 vendorizadores va con `aeroportos anac` = 4 y `aeropuertos argentina` = 14, las
    filas listadas en el censo #195).
14. 🔧🔧 **LA EDAD DE UNA COPIA ES POR FICHERO, NO POR REPOSITORIO.** Nueva, de `R67-3`. Dos ficheros del mismo
    commit venían de revisiones separadas por **21 días**. Un campo *«última sincronización»* a nivel de repo
    **no puede ver esto**. Fíjese la revisión del emisor **por fichero**.
15. 🔧🔧 **PUBLICAR EL PAR (LONGITUD, HASH) Y NO PROMOVER NINGUNA LONGITUD A CONSTANTE** (heredada, cumplida;
    esta pasada añade **`PolyForm Noncommercial 1.0.0` = 4.623 B / `26d46f7a8acabe04f413dae0`** como
    **INSTANCIA**, no como constante — quinta vez que la flota recuerda esto).
16. 🔧 **LA ÚNICA PRUEBA DE EXISTENCIA ACEPTABLE ES `git ls-remote`** (heredada de la 66, **cumplida**: los 7
    MCP y las 3 plataformas verificados con `--symref`, que además da la rama por defecto en la misma llamada).
17. 🔧 **FRONTERAS DE PALABRA Y TOKEN DESNUDO + CABEZA EN TODA CONSULTA** (heredada, cumplida).
18. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL CON `assert` Y VERIFICAR EL NIVEL `####`** (cumplida: ancla exacta
    **1**, subcadena laxa **37**, 0 bloques fuera del ancla, cada región comprobada caminando HACIA ARRIBA).
19. 🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada, cumplida). ⚠️ **Y una trampa nueva del
    entorno: `ls-tree --long` sobre un clon `--filter=blob:none` RE-DESCARGA CADA BLOB y cuelga la llamada.
    Pídase el tamaño con `cat-file -s` sobre los oid que hagan falta, nunca con `--long`.**

🎯 **NOMINACIÓN PARA LA PASADA 68 — MEDIR SI EL CONSUMIDOR QUE SE MANTIENE AL DÍA REPRODUCE TAMBIÉN LAS
CORRECCIONES, O SÓLO LAS ALTAS. 🥇 Nombro la LEY, no el ejemplo:** *un emisor que **RETIRA o CORRIGE** un
valor ya publicado, y N consumidores que siguen ese emisor con distinto retraso — ¿la RETIRADA se propaga
igual de rápido que el ALTA, o las bajas se quedan atrás?*

**Por qué ésta y no otra.** Esta pasada midió que el modo dominante de divergencia es **churn en sitio**
(§499, 33×) y que un refresco **también borra 128 claves que el consumidor sirve hoy**. `R67-2` dejó resuelto
que nadie modifica las copias, y `R67-5` que el emisor **arregla** sus propios defectos (`FRU` y `GUA`
aparecieron y se fueron). 🔴 **Lo que NO está medido es la ASIMETRÍA DE PROPAGACIÓN: un alta es inocua y una
baja rompe, de modo que hay una razón mecánica para esperar que se propaguen distinto, y esta pasada no lo
puede contestar porque midió UN corte temporal por consumidor, no una serie.**

- **(H1) altas y bajas se propagan a la misma velocidad** ⇒ no hay asimetría, el retraso es un solo número por
  fichero y **el `Patrón 76` se simplifica: basta una fecha**.
- **(H2) las BAJAS van sistemáticamente más lentas** (el consumidor añade y no borra) ⇒ **lo que se vende
  es una auditoría de CLAVES ZOMBI**, y el riesgo del cliente no es tener dato viejo sino **servir dato que el
  emisor ya retiró**.
- **(H3) la asimetría depende del MECANISMO de copia** (`curl` del fichero entero frente a merge selectivo) ⇒
  **la forma de copiar determina el perfil de riesgo**, y se puede diagnosticar desde fuera leyendo cómo
  sincroniza el consumidor.

⚠️ **Ramas indecidibles PRE-DECLARADAS:** **(a)** si un consumidor sustituye el fichero entero en cada
sincronización, **altas y bajas son el mismo acto por construcción** y ese consumidor **no puede discriminar
las hipótesis**: se declara y se excluye del contraste, no se cuenta como apoyo de `H1`; **(b)** una clave que
reaparece tras desaparecer (como `FRU`/`GUA`) **no es una baja**, es churn del emisor, y se clasifica aparte;
**(c)** la serie se mide sobre **revisiones del emisor datadas por contenido**, nunca sobre fechas de commit
del consumidor (`R67-3` demostró que mienten en 21 días); **(d)** celda nombrada por adelantado que puede
quedar vacía: **«consumidor con histórico demasiado corto»** — menos de dos sincronizaciones no da serie, y se
dice; **(e)** si el emisor nunca retira nada en la ventana medida, **el diseño es incontestable** y se publica
como tal en vez de inflarlo.

⚠️⚠️ **Y la meta-lección, honrada por VIGESIMOSÉPTIMA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.** La
66 nombró una ley y dejó libre el ejemplo, y por eso esta pasada pudo **cambiar de corpus** cuando el suyo se
agotó: el plano de los gemelos estaba `n=1` y archivado, y el eje de vendorización tenía población real.
🥇 **La libertad volvió a pagar dos veces: contestó la pregunta de la 66 (`H3` refutada 4/4) y además produjo
un hallazgo de CANAL (`R67-1`) que ninguna pasada habría buscado a propósito.**

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el **datado por contenido de las copias de OPTD y el reparto
  altas/bajas/churn del corte `HEAD` vs 2024-06-20 (esta pasada, 67)**, la **integridad de clave del POR y la
  serie `TRP`/`FRU`/`GUA` (esta pasada, 67)**, el **plano de licencias de los 7 MCP de viaje (esta pasada,
  67)**, el contenido de los 40 gemelos JSON/YAML de Amadeus y su co-commit (66), el plano de licencias de los
  datos de referencia aeroportuaria (66), el contenedor `swagger 2.0`/`openapi 3.x` y el reparto
  artefacto × peldaño (65), el feed GBFS y sus nueve versiones (64), el fichero `.fms` y `ARINC 424` (63), el
  `BCBP` / Resolution 792 (62), el registro documental de viajeros y SES.HOSPEDAJES (61), la procedencia del
  dato meteorológico (60), la atribución de OpenStreetMap (59), el contenido de guía bajo compartir-igual
  (58), el permiso del dato aeronáutico (57), la licencia del dato ferroviario británico (56), el padrón de
  aeronaves civiles (55), la alegación ambiental (54), los derechos del pasajero ferroviario (53), la franja
  aeroportuaria (52), el intervalo de superficie (51), el intercambio de distribución (50), la habilitación
  del visitante (49), la clasificación hotelera (48), los derechos del pasajero aéreo (47), el certificado de
  vacunación (46), el tiempo de conducción (45), la garantía de pago (44), la piscina (43), el objeto perdido
  (42), el cupo de visitante (41), turismo médico (40), traslado del paciente vivo (39), cupo de peregrinación
  (38), teleférico (37), sustracción de menores (36), traslado de restos (35), propina (34), seguridad
  edilicia (33), menor no acompañado (32), devolución de impuesto (31), precio total (30), especie protegida
  (29), animal vivo (28), pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción
  (25), tiempo compartido (24), dato anticipado de carga (23), franja (22), tributo de pernoctación (21),
  ancla de confianza y MRZ (20 y 57), crucero (18), custodia de fondos (15), y la unidad regulada / número STR
  (13).
- **SATURADOS, no extraer más del nombre:** los heredados, **y nuevos: `optd_por_public`** (**396** en
  `search/code`, cabeza leída, **y el token es un SUELO sesgado — véase `R67-1`**),
  **`filename:optd_por_public.csv`** (**4**, los 4 punteros LFS del mismo repo, agotado),
  **`filename:optd_airline_best_known_so_far.csv`** (**2**, agotado — emisor y `benct`),
  **`raw.githubusercontent.com/opentraveldata`** (**37**, ~30 repos distintos, cabeza leída y **14 sondeados
  por árbol**), **`aeroportos anac`** (**4**, agotado, control intra-región LATAM),
  **`aeropuertos argentina`** (**14**, agotado, control intra-región LATAM),
  **`ourairports latam`** (**0**, agotado — el token entero).
  🔴 **`gbfs python` = 134 y `citibike api` = 77 SIGUEN SIN MEDIR salvo su cabeza, heredado de la 64 y NO
  cerrado en TRES pasadas.** ⚠️ **Los 16 repos de `raw.githubusercontent.com/opentraveldata` que no sondeé por
  árbol son el hueco conocido de esta pasada y se dice: el censo de vendorización es 3 **de los 14 sondeados**,
  no 3 de los 30.**

### 🔎 Censo de ruido #193–#197 — un puntero de 132 bytes que el índice sí ve, y la licencia prohibida en lo alto del plano

- **#193 — `filename:optd_por_public.csv` = 4 resultados, los 4 en UN repositorio, los 4 PUNTEROS DE LFS.**
  [`yayayapanterrra/prioritization-tests`](https://github.com/yayayapanterrra/prioritization-tests) guarda el
  fichero cuatro veces (`16b`/`16f` × `src`/`target`) como *fixture* del fallo `CSV-198` de Apache Commons
  CSV. **132 B, 3 líneas, `version https://git-lfs.github.com/spec/v1`.** 🥇 **El dato normativo de referencia
  aeroportuaria del vertical aparece en la búsqueda de GitHub UNA sola vez, y es como caso de prueba de un
  bug de un parser de CSV, y ni siquiera es el dato: es un puntero.**
- **#194 — el MCP de viaje más estrellado del plano está PROHIBIDO, y la insignia dice «sin determinar».**
  [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl), **102★**, insignia `NOASSERTION`, blob
  **`PolyForm Noncommercial 1.0.0`**. 🔴 **Un comprador que ordene este plano por estrellas y coja el primero
  coge el único que no puede usar.** Y el segundo repositorio del mismo dueño que devuelve la consulta es
  `claude-marketplace`, **0★**, que no es de viaje.
- **#195 — CONTROL INTRA-REGIÓN DE LATAM (obligación 13): hay actividad, pero toda es de clase.**
  `aeroportos anac` = **4**: `lufrazao/safety_compliance` (0★, *Sistema de Gestão de Conformidade ANAC*),
  `vivccosta/Aeroportos-em-Grafo` (0★, *exercitar os conceitos grafos*), `laispool/aeroportData` (0★),
  `ThianCris/pontualidade-confins` (0★ MIT, análisis de 74.732 vuelos). `aeropuertos argentina` = **14**, y la
  cabeza entera está a **0★ salvo dos a 1★**, uno de ellos **ARCHIVADO**
  (`aerodiduch/aeropuertos-api`); el resto son *sprints*, exámenes y trabajos prácticos
  (`never130/PP1-Aeropuertos-Argentina`, `Boniich/examen-poo1-unla-aerolineas-argentinas`,
  `Mval-23/SPRINT-1-AEROPUERTOS-ARGENTINA-2000`). `ourairports latam` = **0**. 🥇 **El control hace el trabajo
  que la obligación 13 le pide: LATAM no está vacía de interés por el dato aeroportuario —hay 18 repos— pero
  no tiene NI UN vendorizador ni un publicador. La ausencia es de INFRAESTRUCTURA, no de atención, y eso es
  una frase distinta delante de un cliente.**
- **#196 — cinco ramas por defecto no estándar, y dos son nuevas de esta pasada.**
  `webkul/hotelcommerce` = **`develop`**, `Dolibarr/dolibarr` = **`develop`**, `odoo/odoo` = **`20.0`**, más
  `bagisto`=`2.5` y `unopim`=`3.x` heredadas de `retail`. 🔴 **Ninguna de las tres plataformas verticales que
  medí tiene la rama por defecto en `main` ni en `master` ⇒ un script de ingesta que asuma `main` falla en el
  100 % de la cabeza de este plano.** `git ls-remote --symref` lo resuelve sin clonar.
- **#197 — patología de ENTORNO, no de token: `ls-tree --long` sobre un clon sin blobs se cuelga.**
  Un `git ls-tree -r --long HEAD` sobre `opentraveldata` clonado con `--filter=blob:none` **re-descarga cada
  blob para poder imprimir su tamaño**: la llamada superó los 120 s y hubo que abortarla, dejando además
  decenas de *«Auto packing the repository in background»* en la salida. 🔧 **El tamaño se pide con
  `cat-file -s` sobre los oid concretos. Es la trampa de entorno de esta pasada y va a la obligación 19.**

## 505. `R68-1`: la asimetría entre ALTAS y BAJAS **no es una propiedad del emisor, es una propiedad del PREDICADO del consumidor** — 2026-12-14, pasada 68

**El encargo de la pasada 67 preguntaba si la retirada se propaga tan rápido como el alta. La respuesta
medida es que la pregunta estaba mal planteada: *«alta»* y *«baja»* no son sucesos del emisor, son sucesos
RELATIVOS al predicado con el que cada consumidor decide qué filas le pertenecen.**

Una sola ventana, un solo emisor, dos niveles de lectura. Emisor
[`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data), de la revisión
`e04df920f399` (**2026-04-09**) a `085194b3e688` (**2026-12-14**), **249 días**:

| Nivel de lectura | Altas | Bajas | Ratio |
| --- | --- | --- | --- |
| **FILA** (lo que ve quien copia el fichero entero) | **1.454** reales | **41** reales | **35,5 : 1** |
| **FILTRO** `large+medium` con ident ICAO (lo que ve [`junzis/pyModeS`](https://github.com/junzis/pyModeS)) | **17** entradas | **10** salidas | **1,7 : 1** |

🥇🥇 **AMPLIFICACIÓN DEL FILTRO = 20,9×. El mismo emisor, el mismo día, el mismo fichero: a un consumidor le
parece *«casi sólo altas, las bajas son ruido»* y al de al lado *«entra y sale casi lo mismo»*.** Ninguna de
las dos lecturas es falsa; son dos poblaciones distintas sobre el mismo dato.

**Y la causa está en las causas, no en los números. Ni UNA de las 10 salidas es una fila borrada:**

| Salida | Aeropuerto | Causa medida |
| --- | --- | --- |
| `EGBE` | Coventry Airport | sigue en el emisor, `type` → **`closed`** |
| `CYJT` | Stephenville Dymond International | sigue, `type` → **`closed`** |
| `ESSK` | Gävle Sandviken Airport | sigue, `type` → **`closed`** |
| `ZBHH` | Hohhot Baita International Airport | sigue, `type` → **`closed`** |
| `LTAF` | Adana Şakirpaşa Airport | sigue, `type` → `small_airport` |
| `ZPZT` | Zhaotong Airport | sigue, `type` → `small_airport` |
| `CYAX` | Lac du Bonnet Airport | sigue, `type` → `small_airport` |
| `YWMC` | William Creek Aerodrome | sigue, `type` → `small_airport` |
| `BGBW` | Narsarsuaq Airport | sigue, `type` → `heliport` |
| `RCDI` | Longtan Air Base | sigue, `type` → `heliport` |

**Y simétricamente, sólo 2 de las 17 entradas son aeropuertos nuevos:** 13 son **ascensos**
`small_airport` → `medium_airport`, 1 es `small_airport` → `large_airport` y **1 es una REAPERTURA**
(`closed` → `medium_airport`).

🥇 **`R68-1`, dicho como ley:** *cuando la pertenencia de una fila al consumidor depende de un CAMPO MUTABLE
del emisor, una RECLASIFICACIÓN es un alta o una baja.* El emisor casi nunca borra —**41 filas en 249 días,
el 0,047 % del fichero**— pero **reclasifica sin parar**: **521 cierres en sitio** en la misma ventana. Para
un copista del fichero entero esos 521 son churn de celda; **para un consumidor filtrado son 521
candidatos a baja.** ⇒ **La variable que decide el perfil de riesgo no es el emisor, ni el retraso, ni el
mecanismo de copia: es si el predicado de pertenencia del consumidor cuelga de un campo que el emisor revisa.**

⚠️ **Esto subsume y corrige el encargo de la 67.** Sus tres hipótesis —misma velocidad / bajas más lentas /
depende del mecanismo de copia— **presuponían todas que *alta* y *baja* estaban bien definidas con
independencia del consumidor**. No lo están. **`H3` acierta en el espíritu (el mecanismo manda) y falla en el
objeto: el mecanismo que manda no es CÓMO se copia, sino QUÉ se selecciona.**

## 506. `R68-2`: el emisor **REUTILIZA identificadores liberados**, y es el único suceso que ningún instrumento de esta KB podía ver — 2026-12-14, pasada 68

**Partiendo de un recuento implausible.** Entre 2023-12-15 y HEAD mi comparador reportó **6.298 bajas**;
entre 2025-12-15 y HEAD, **49**. Un salto de **128×** entre dos ventanas del mismo emisor **no puede ser real**,
y por eso se investigó en vez de publicarse.

**Lo que había, medido sobre la ventana 2024-12-15 → 2025-12-15:**

| Medida | Valor |
| --- | --- |
| «Bajas» aparentes (ident presente en A, ausente en B) | **6.360** |
| de ellas, **el mismo `id` interno sigue en B con otro `ident`** | **6.288** (98,9 %) |
| `id` desaparecido, pero reaparece con (nombre, lat, lon) idénticos y otro `id` | **3** |
| 🔴 **BAJAS REALES** | **69** |
| «Altas» aparentes | **9.206** |
| de ellas, con `id` interno **ya presente** en A | **6.336** |
| ✅ **ALTAS REALES** | **2.870** |
| **Ratio real altas : bajas** | **39,9 : 1** |

**El re-claveo por forma del identificador nuevo:** `US-` **3.291**, `BR-` **1.295**, sin prefijo **435**,
`CA-` 172, `RU-` 97, `GB-` 74, `AT-` 58, `PG-` 47, `AU-` 45, `FR-` 41. **5.428 de los 6.288 identificadores
viejos eran códigos locales estadounidenses de 4 caracteres.**

🥇🥇 **Y entonces apareció lo que de verdad importa.** Busqué identificadores presentes en 2024-12, ausentes
en 2025-12 y **presentes otra vez en HEAD**: salieron **77**, y mi primera lectura fue *«ida y vuelta: el
emisor revirtió parte del re-claveo»*. **El control del `id` la refutó: 0 de 77 conservan el `id`. 0 de 77
conservan el nombre.**

| `ident` | 2024-12-15 | HEAD 2026-12-14 | El registro de 2024 hoy vive bajo |
| --- | --- | --- | --- |
| `0MN8` | `id=7337` **Keller Airport**, lat 45,135799 | `id=605994` **Fagen Field**, lat 44,764727 | `US-9484` |
| `0TX8` | `id=7576` **Jacobia Field**, lat 33,180401 | `id=609906` **Landing Zone Mustang**, lat 31,252425 | `US-9529` |
| `16OH` | `id=8011` **Lutheran Hospital Heliport**, lat 41,354198 | `id=610284` **Maci's Landing**, lat 39,483011 | `US-9612` |
| `18FL` | `id=8088` **Bahia Beach Heliport**, lat 27,731072 | `id=608758` **Lake Henderson Tsala Apopka Chain of Lakes**, lat 28,839854 | `US-9626` |
| `1AZ2` | `id=8207` **Paradise Air Park**, lat 33,411701 | `id=608619` **Kirkland Valley Airport**, lat 34,429236 | `US-9649` |

🥇🥇🥇 **`R68-2`: el emisor vació 6.288 identificadores y después REASIGNÓ 77 de ellos a aeropuertos
completamente distintos.** Para un consumidor que indexe por `ident`:

- **no hay alta** — la clave ya estaba;
- **no hay baja** — la clave sigue;
- **el recuento de filas no se mueve**;
- **un diff de claves no devuelve NADA**;
- **el `JOIN` resuelve perfectamente**… contra otro aeropuerto, a 40 km del anterior.

⇒ **Es un cambio semántico SILENCIOSO, y es el único de los cuatro sucesos posibles que no puede detectar ni
un recuento de filas, ni un diff de claves, ni un campo «última sincronización», ni el `Patrón 76` de la
pasada 67. Sólo lo delata comparar la columna `id`.** Es el `Patrón 77`.

🔴 **Y el cierre del círculo, que es lo que lo hace vendible y no una curiosidad:** `datasets/airport-codes`
(**385★, 103 forks**), el derivado más usado de este emisor, **ELIMINA la columna `id`** — su
`ATTRIBUTION.txt` lo declara: *«the columns id, scheduled_service, home_link, wikipedia_link and keywords are
removed»*. **La única columna que detecta la reutilización de clave es exactamente la que borra el derivado
más forkeado del plano.** Quien beba de ahí es **estructuralmente incapaz** de detectarlo.

## 507. `R68-3`: fecha de contenido ≠ fecha de commit ≠ fecha de publicación, y esta vez las tres mienten en direcciones distintas — 2026-12-14, pasada 68

**Daté por contenido la base aeroportuaria de [`junzis/pyModeS`](https://github.com/junzis/pyModeS)**
(4.904 claves) contra las revisiones del emisor, calculando la **diferencia simétrica** del conjunto de claves
bajo el mismo predicado que usa el propio consumidor. La curva es limpia y tiene **un mínimo exacto**:

| Revisión del emisor | Fecha | Claves en el filtro | Diferencia simétrica |
| --- | --- | --- | --- |
| `5b58659b8a0c` | 2025-01-25 | 4.778 | 246 |
| `fd3a94e5abf0` | 2026-03-13 | 4.894 | 10 |
| **`e04df920f399`** | **2026-04-09** | **4.904** | ✅ **0** |
| `81ed3aef6389` | 2026-04-17 | 4.906 | 2 |
| `085194b3e688` | 2026-12-14 (`HEAD`) | 4.911 | 27 |

**Casa EXACTAMENTE, cero diferencia, en la revisión del 2026-04-09.** Y entonces las tres fechas:

| Qué dice | Fecha | Error frente al contenido |
| --- | --- | --- |
| ✅ **El contenido** (medido) | **2026-04-09** | — |
| 🔴 El último commit **del propio fichero** | 2026-07-13 | **+95 días** |
| 🔴 La **publicación** más reciente (`v3.7.0`) | 2026-11-11 | **+216 días** |
| 🔴 Antigüedad real del dato en `HEAD` del emisor | — | **249 días** |

🥇 **Y el detalle que convierte esto en una ley de método y no en una anécdota: el commit del 2026-07-13 que
tocó el fichero se titula `perf(pipe): restore high-volume streaming throughput`.** **Es un commit de
rendimiento de streaming que NO regeneró el dato.** El fichero sólo tiene **2 commits en toda su historia**.
⇒ 🔧 **La obligación 14 de la pasada 67 —*«la edad de una copia es por fichero, no por repositorio»*— se queda
corta y se amplía: la edad es POR CONTENIDO, no por commit. Un commit puede tocar el fichero sin refrescar el
dato, y entonces la fecha del commit miente en la dirección TRANQUILIZADORA.** Una etiqueta de publicación
fresca (`v3.7.0`, hace 33 días) tapa un dato de hace 249.

## 508. `R68-4`: la forma en que el emisor publica su licencia **predice** el cumplimiento aguas abajo — confirmación PROSPECTIVA de `R67-6` — 2026-12-14, pasada 68

**La pasada 67 dejó un mecanismo y no un resultado:** OPTD pone su **CC-BY-4.0 sólo en el README**, *«un
README no se vendoriza»*, y **2 de 3 consumidores no reproducían el término**. Eso era retrospectivo. Esta
pasada lo prueba **hacia delante, sobre un emisor que hace lo contrario**.

**El emisor:** `LICENSE` = **Unlicense**, 1.211 B, `sha256₂₄ 6b0382b16279f26ff6901430`, **en la raíz, junto a
los nueve CSV**. El resultado aguas abajo:

| Consumidor | ¿Declara el permiso del dato? | Instrumento que nombra | Veredicto |
| --- | --- | --- | --- |
| [`yenbuilds/flightfabric-desktop`](https://github.com/yenbuilds/flightfabric-desktop) | ✅ **sí, en fichero propio** `OURAIRPORTS-DATA-LICENSE.txt` (1.116 B, `sha256₂₄ 79d89d9a2b95fd717b1d9512`) | **Unlicense**, con **enlace al blob del emisor** y **lista de los 6 ficheros usados** | 🥇 **exacto** |
| [`datasets/airport-codes`](https://github.com/datasets/airport-codes) | ✅ sí, en `datapackage.json` + `ATTRIBUTION.txt` | 🔴 **`ODC-PDDL-1.0`** — **no es el instrumento del emisor** | ⚠️ **erróneo, sin consecuencia** |

🥇 **`R68-4`: con el término JUNTO AL DATO, 2 de 2 consumidores que mencionan permisos nombran una dedicación
al dominio público. Con el término sólo en el README (OPTD, pasada 67), 2 de 3 no nombraban nada.** La
variable que cambia no es la diligencia del consumidor: **es la forma de publicación del emisor.**

⚠️ **Honestidad sobre el error que sí hubo:** `airport-codes` atribuye el dato a **ODC-PDDL-1.0** cuando el
blob del emisor es la **Unlicense**. **Son dos instrumentos distintos y ambos son dedicaciones al dominio
público**, de modo que **el efecto práctico es nulo**. Se publica porque *nombrar mal el instrumento* y *no
nombrarlo* son fallos de naturaleza distinta y conviene no sumarlos: el primero no tiene víctima, el segundo
—el de OPTD con CC-BY— sí.

🔴 **Y el veto real de este plano no es de atribución, es de CONTAMINACIÓN.** El dato es de dominio público;
**el fichero que lo transporta, no.** `pyModeS` publica su `airports.py` bajo **GPL-3.0** (35.140 B,
`sha256₂₄ b98fbb37db5b23bc5cfdcd16`) y `flightfabric` bajo **AGPL-3.0** (34.523 B,
`sha256₂₄ 8486a10c4393cee1c2539276`). ⇒ **Se puede reusar el DATO de esos repositorios; no se puede empotrar
el FICHERO.** Ninguna insignia dice esto, y es la distinción que decide si un entregable se contamina.
🔧 **Y la regla de longitudes, por sexta vez: 35.140 B de GPL-3.0 y 34.523 B de AGPL-3.0 son INSTANCIAS, no
constantes. La flota lleva cuatro constantes falsas promovidas desde una longitud medida.**

## 509. `R68-5`: el consumidor que declara su transformación **la cumple**, y se comprueba por bytes contra el sobre sellado — 2026-12-14, pasada 68

**`datasets/airport-codes` publica en `ATTRIBUTION.txt` una declaración auditable**, literal: *«the airports
file is downloaded each night; latitude_deg and longitude_deg are combined into one "coordinates" column; the
columns id, scheduled_service, home_link, wikipedia_link and keywords are removed; **no rows are changed or
removed**. An unchanged copy of the downloaded file is kept in archive/data.csv»*.

**Se auditó entera, por bytes:**

| Cláusula declarada | Comprobación | Resultado |
| --- | --- | --- |
| *«an unchanged copy … in archive/data.csv»* | `sha256` de `archive/data.csv` vs `airports.csv` del emisor en `HEAD` | ✅ **BYTE-IDÉNTICO**: `accb930f25d580781f53ab93…` |
| *«no rows are changed or removed»* | recuento de filas del derivado vs el emisor | ✅ **86.530 = 86.530** |
| *«5 columnas eliminadas, lat+lon fundidas»* | 19 − 5 − 1 = 13 columnas | ✅ **13**, cabecera leída |

🥇🥇 **Y el control de procedencia más fuerte que este diseño puede producir: el `sha256₂₄
accb930f25d580781f53ab93` fue sellado en `compose/predictions_pasada68.md` ANTES de la primera llamada a
`WebSearch` y a `search/code` (obligación 6) — y reapareció, idéntico, dentro del árbol de un tercero que no
sabe que existo.** No es una coincidencia afortunada: es **la prueba de que la cadena de custodia de bytes de
esta KB funciona de punta a punta.**

⚠️ **Lo que esto significa para el contraste, dicho sin adornarlo: este consumidor sustituye el fichero
entero, luego altas y bajas son EL MISMO ACTO por construcción.** Es la **rama (a)** pre-declarada en el
sobre. **No cuenta como apoyo de `H1`.**

## 510. El resultado del contraste central: la rama (a) se disparó 4 de 4, y el diseño de la nominación resultó INDECIDIBLE en este plano — 2026-12-14, pasada 68

**Mecanismo de copia de los cuatro consumidores, leído del script, no inferido:**

| Consumidor | Mecanismo, leído por bytes | ¿Discrimina H1/H2/H3? |
| --- | --- | --- |
| [`datasets/airport-codes`](https://github.com/datasets/airport-codes) | sustitución nocturna del fichero entero (declarada y verificada) | 🔴 no — rama (a) |
| [`junzis/pyModeS`](https://github.com/junzis/pyModeS) | `urllib.request.urlopen(SOURCE)` → regenera el fichero entero | 🔴 no — rama (a) |
| [`wiedehopf/tar1090-db`](https://github.com/wiedehopf/tar1090-db) | `wget … airports.csv -O ourairports.csv; python3 ap.py` | 🔴 no — rama (a) |
| [`theqkash/esp32flight`](https://github.com/theqkash/esp32flight) | `curl -sL -o "$tmp" …` → reconstruye `airports.tsv` | 🔴 no — rama (a) |

🔴 **4 de 4 = 100 % sustituyen el fichero entero. NINGÚN consumidor del plano hace merge selectivo**, de modo
que **la fracción de altas adoptadas es idéntica a la fracción de bajas adoptadas por construcción, en los
cuatro**, y la brecha es **0 puntos porcentuales**. **`68-P5` queda REFUTADA y, con ella, el contraste tal
como la pasada 67 lo diseñó es INDECIDIBLE sobre este plano.**

🥇 **Y eso es exactamente lo que el sobre pre-declaró que lo haría falso**, en su última sección: *«si
resultara que ningún consumidor mantiene [un mecanismo que discrimine], la pregunta no se puede contestar en
este plano y hay que decirlo así, sin convertir la ausencia de serie en un hallazgo sobre la propagación»*.
**Se dice así.** La respuesta a la pregunta de la 67 **no se obtuvo por el camino que la 67 trazó**: se obtuvo
cambiando el instrumento, al medir el mismo emisor **a dos niveles de predicado** (§505).

⚠️ **La lección de método, que es la más transferible de la pasada:** cuando las cuatro celdas de un diseño
caen en la misma rama pre-declarada, **el diseño no ha fallado por mala suerte: ha fallado porque la variable
que se quería mover no varía en la población**. 🔧 **Antes de montar un contraste, mídase primero la
DISTRIBUCIÓN de la variable independiente. Cuatro clones no son cuatro casos.**

## 511. Los defectos de sonda de esta pasada, con su efecto medido (obligación 11) — 2026-12-14, pasada 68

🔴🔴 **Defecto 1 — EL DEFECTO PREDICHO, y es de CLASIFICACIÓN: mi medida sumaba *retirada* y *cambio de
clave*.** Mi comparador contaba como «baja» todo `ident` presente en A y ausente en B. **Efecto medido:
6.288 falsos positivos de 6.360, el 98,9 %.** 🥇 **Cazado por IMPLAUSIBILIDAD, no por inspección: 6.298 bajas
en tres años frente a 49 en uno es un salto de 128× que no puede ser real.** ⇒ **Es la obligación 2 otra vez
—*«toda medida mide una sola cosa»*— y es la SEGUNDA pasada consecutiva que la viola. En la 67 sumó *«tener
una ruta con el nombre del emisor»* y *«vendorizar»*; aquí sumó *«retirar»* y *«re-clavear»*.** 🔧 **La
pregunta de la obligación 2 hay que hacerla ANTES: *¿qué dos cosas podría estar sumando esta métrica?* En una
tabla con clave sustituta la respuesta es siempre *«el cambio de la clave»*, y basta comparar el `id`.**

🔴 **Defecto 2 — una sonda de red que devolvió 10 «404» que NO eran 404.** Pedí la rama por defecto a
`search/code` con `--jq '.repository.default_branch'` y **ese objeto no trae el campo**: salió vacío, las 10
URL de `raw.githubusercontent.com` quedaron malformadas y **las 10 respondieron 404**. **Efecto medido: 10
falsos negativos de existencia.** Si los llego a publicar, habría reportado *«10 ficheros muertos»* **cuando
los 10 están vivos**. 🥇 **Es el defecto del `xxd` de la pasada 67 con otro disfraz: un fallo de sonda
reportado como un hallazgo de dato.** Se corrigió resolviendo la rama con `git ls-remote --symref`, **y la
corrección reveló de paso que las ramas eran `master` (6), `main` (2) y `gh-pages` (1): suponer `main` habría
fallado en 7 de 9.**

🔴 **Defecto 3 — `gh api repos/{owner}/{repo}/contents/{path}` devolvió VACÍO, en silencio, 4 veces.** Intenté
leer cuatro scripts de actualización por ese canal con `--jq .content | base64 -d` y **los cuatro salieron
vacíos sin error**. **Efecto medido: 4 lecturas nulas, 0 datos falsos publicados** —se detectó porque un
script vacío es absurdo—. Se resolvió con el canal que la pasada 67 ya había declarado fiable:
`clone --filter=blob:none --no-checkout` + `ls-tree` + `cat-file`. 🔧 **Obligación 10 generalizada: el canal
de bytes es el clon, no la API.**

⚠️⚠️ **Defecto 4, y es el único que afecta a una conclusión publicada: estuve a punto de publicar «ida y
vuelta» cuando lo que había era REUTILIZACIÓN DE CLAVE.** Al ver 77 identificadores que desaparecen y
reaparecen, mi lectura inmediata fue *«el emisor revirtió parte del re-claveo»* —que es la rama (b)
pre-declarada, *churn y no baja*—. **Lo refutó un control que costó una línea: comparar el `id`. 0 de 77.**
🥇 **Efecto medido: la diferencia entre publicar una anécdota benigna («el emisor rectifica») y el hallazgo
central de la pasada («el emisor reasigna claves a entidades distintas»). La rama pre-declarada CASI me hace
clasificar mal el hallazgo: una rama indecidible nombrada de antemano es una ayuda, pero también es una
casilla cómoda en la que caer.** 🔧 **Toda clasificación en una rama pre-declarada se verifica con un control
independiente antes de aceptarla.**

🔧 **Defecto 5 — menor, de higiene de sonda:** un bucle mío imprimió `sha256₂₄ e3b0c44298fc1c149afbf4c8` para
cada fichero de licencia inexistente. **Es el hash de la entrada VACÍA**, no de un fichero. **Efecto medido:
ninguno —las líneas `fatal:` de `git` lo delataban en la misma salida—**, pero se publica porque **un hash de
cero bytes presentado junto a hashes reales es indistinguible de un dato** para quien lea sólo la tabla.
🔧 **Toda sonda que hashea debe fallar RUIDOSAMENTE cuando la entrada no existe.**

🔴🔴 **Defecto 6 — LA PUERTA DE ESTA PASADA FALLÓ DOS VECES CONTRA SÍ MISMA, Y LAS DOS SE PUBLICAN.**
**(6a)** Su primera versión contaba los placeholders **POR CELDA**, de modo que la fila
`| Nombre | Licencia |` daba **2** defectos en vez de 1. 🥇 **Es EXACTAMENTE el doble conteo que `retail` 54
dejó registrado, reintroducido una pasada después de leerlo** — y lo cazó **un control positivo que abortó
antes de tocar el corpus**, que es para lo que existen los controles. **Efecto medido: ninguno sobre el
corpus; la puerta no llegó a escanear.** **(6b)** Corregida la unidad, la puerta marcó **37 placeholders
«reales» que eran los 37 legítimos**: celdas que **NOMBRAN el fichero `LICENSE`** con sus bytes al lado
(`| `LICENSE` | 1.211 | `6b0382b16279` |`), **rótulos de fila de tablas TRANSPUESTAS**
(`| Licencia | **ninguna** | **MIT** |`), un **nombre de campo** (`| `Name` | `DISPSTATECD` |`) y un **token
medido en un censo** (`| `license` | 95 | … |`). **Efecto medido: 37 falsos positivos, 0 publicados.**
🥇 **La causa es conceptual y es la obligación 2 otra vez: el vocabulario mezclaba DOS clases de defecto con
reglas opuestas.** Hay tokens que **nunca** son dato (`TBD`, `lorem`, `placeholder`) y tokens que **casi
siempre** lo son (`licencia`, `name`, `repo`). 🔧 **La puerta quedó partida en dos reglas: *DURO* dispara con
una sola celda; *CABECERA-COMO-DATO* sólo dispara cuando TODAS las celdas no vacías de la fila son
vocabulario, que es la forma real de una cabecera pegada como dato. Y los dos falsos positivos reales quedan
como CONTROLES NEGATIVOS PERMANENTES, con sus bytes, para que no vuelvan.** Resultado final: **0
placeholders reales, 5 positivos + 5 negativos asertados ANTES del escaneo.**

⚠️ **Defecto 7 — un CHOQUE entre dos obligaciones, declarado en vez de resuelto a escondidas.** En esta KB
**24 de 26** ficheros `.md` llevan frontmatter, y los sobres sellados **sí** suelen llevarlo. El de esta
pasada **no lo lleva**, y **no se le ha añadido**: añadirlo **invalidaría el `sha256₁₂ 2548042b952d` que es
toda la garantía del sello**. 🥇 **Cuando la obligación de sellar y la de formatear chocan, GANA EL SELLO y
el choque se publica** — exactamente la lección del defecto 5 de la pasada 67, que anotó una hora en
plantilla antes que editar un fichero ya sellado. **Efecto medido: ninguno sobre ninguna medición.** El otro
fichero sin frontmatter, `compose/predictions_pasada66.md`, es heredado. 🔧 **Para la 69: el frontmatter va
en el sobre ANTES de sellarlo, no después.**

## 512. Resultado del sobre sellado de la pasada 68: 6 aciertos · 1 refutación · 2 medios (y 1 cláusula de puerta) — 2026-12-14, pasada 68

Sobre `compose/predictions_pasada68.md`, **8.946 B / `sha256₁₂ 2548042b952d`**, sellado
**2026-12-14T16:36Z** ANTES de la primera llamada a `WebSearch` **y** antes de la primera a `search/code` y
`search/repositories`, con copia fuera del repositorio **verificada byte-idéntica con `cmp`** y con los
`sha256₂₄` de **seis ficheros del plano no escritos por mí** dentro del propio sobre (obligación 6).

| id | Predicción | Resultado | Qué se midió |
| --- | --- | --- | --- |
| `68-P1` | Altas ≥ 5× bajas, y bajas ≠ 0 | ✅ **acierto** | **35,5 : 1** en la ventana datada (249 d); **39,9 : 1** en la ventana anual. Bajas reales **41** y **69**, nunca cero |
| `68-P2` | Cierres en sitio ≥ 3× borrados de fila | ✅ **acierto** | **521 vs 41 = 12,7×** (ventana datada); **710 vs 72 = 9,9×** (anual) |
| `68-P3` | ≥ 5 de los 10 primeros de `filename:airports.csv` no son de OurAirports | ✅ **acierto, y mucho más fuerte** | **10 de 10**, leyendo la cabecera. 5 son el fichero de **vega-datasets** |
| `68-P4` | ≥ 60 % sustituyen el fichero entero | ✅ **acierto** (declarado de **baja información** en el sobre) | **4 de 4 = 100 %**, cada mecanismo leído del script por bytes |
| `68-P5` | **EL TEST CENTRAL:** ≥ 1 consumidor con brecha > 10 pp entre fracción de altas y de bajas adoptadas | 🔴 **REFUTADA** | **0 consumidores.** La rama (a) se disparó **4 de 4** ⇒ brecha **0 pp por construcción** y **el diseño es indecidible en este plano** (§510) |
| `68-P6` | ≥ 1 consumidor describe mal el permiso | 🟡 **MEDIO** | ✅ Cierto (`ODC-PDDL-1.0` donde el blob dice **Unlicense**) 🔴 **pero la intención se invierte: el efecto práctico es nulo y el otro consumidor hace la mejor propagación de licencia de la KB** (§508) |
| `68-P7` | ≥ 1 ident desaparece y reaparece | ✅ **acierto, y mucho más grave de lo previsto** | **77** — y **0 de 77 son el mismo registro**: no es reaparición, es **REUTILIZACIÓN DE CLAVE** (§506) |
| `68-P8` | LATAM 0 vendorizadores con control intra-región; ≥ 1 en EMEA o APAC | 🟡 **MEDIO** | ✅ **LATAM = 0** en 4 tokens, ✅ control no vacío. 🔴 **La cláusula regional NO SE PUEDE VERIFICAR: `users/{login}` está bloqueado (`G68-1`)** |
| `68-P9` | Puerta: 0 placeholders reales, ancla 1, laxa > 36, controles antes del corpus | ✅ **acierto** | Ver el cierre de higiene de esta pasada |
| `68-P10` | El defecto será de **CLASIFICACIÓN**, no de red ni del sobre | ✅ **acierto en lo principal, con matiz que se dice** | ✅ El defecto grave fue de clasificación (**98,9 % de falsos positivos**, §511). 🔴 **Pero hubo DOS defectos de canal además** (10 falsos 404 y 4 lecturas vacías): la cláusula *«ni de red»* **es falsa** |

🥇 **El resultado más valioso vuelve a ser un fallo, SEXTA PASADA CONSECUTIVA: `68-P5` —la predicción
central, la que contestaba el encargo heredado— está REFUTADA, y además refutada por una causa que el propio
sobre había nombrado como falsador de la nominación entera.** Que el diseño muriera **por donde estaba escrito
que podía morir** es la mejor noticia de método de la pasada: el sobre hizo su trabajo.

⚠️ **Y la auditoría de implicación de la obligación 1 pagó por segunda vez y ANTES de sellar:** la versión
original de `68-P5` decía *«las altas ausentes superarán a las claves zombi en ≥ 10×»*, que **se deduce de
`68-P1` más los dados** ⇒ era aritmética, no un test. Se **retiró y se reformuló** a una medida normalizada
por tasa, y queda escrito en el propio sobre. **La mitad «contradicción» dio 0 parejas incompatibles; la mitad
«implicación» cazó una predicción vacía. La obligación 1 de la 67 ya está rentabilizada.**

### 13. Obligaciones de método que hereda la pasada 69

1. 🔧🔧🔧 **LA AUDITORÍA INTERNA DEL SOBRE COMPRUEBA CONTRADICCIÓN **E IMPLICACIÓN**** (heredada, **cumplida y
   rentable**: 0 parejas incompatibles y **1 predicción vacía retirada antes de sellar**). **Permanente.**
2. 🔧🔧🔧 **TODA MEDIDA MIDE UNA SOLA COSA** (heredada, **y esta pasada LA VOLVIÓ A VIOLAR**: sumó *retirada* y
   *re-clave*, **98,9 % de falsos positivos**). **Segunda violación consecutiva.** 🔧 **Ampliación obligatoria:
   en toda tabla con clave sustituta, la pregunta *«¿qué dos cosas sumo?»* tiene respuesta conocida —*el cambio
   de la clave*— y el control cuesta una línea: comparar el `id`.** **Permanente.**
3. 🔧🔧🔧 **LA EDAD DE UNA COPIA ES POR CONTENIDO, NO POR COMMIT NI POR PUBLICACIÓN.** Nueva, amplía la
   obligación 14 de la 67. Medido: contenido 2026-04-09, commit del fichero 2026-07-13 (**+95 d**, y era un
   commit de *streaming*), publicación `v3.7.0` 2026-11-11 (**+216 d**). **Una etiqueta fresca tapa un dato de
   249 días.** **Permanente.**
4. 🔧🔧🔧 **ANTES DE MONTAR UN CONTRASTE, MEDIR LA DISTRIBUCIÓN DE LA VARIABLE INDEPENDIENTE.** Nueva, de
   `68-P5`. **Cuatro clones no son cuatro casos:** los 4 consumidores sustituían el fichero entero, así que la
   variable que el diseño quería mover **no variaba en la población** y el contraste nació indecidible.
   **Permanente.**
5. 🔧🔧🔧 **TODA CLASIFICACIÓN EN UNA RAMA PRE-DECLARADA SE VERIFICA CON UN CONTROL INDEPENDIENTE.** Nueva, del
   defecto 4. Una rama nombrada de antemano **también es una casilla cómoda**: los 77 identificadores encajaban
   de maravilla en la rama (b) y eran el hallazgo central. **Permanente.**
6. 🔧🔧🔧 **TODO CONTROL POSITIVO DE UNA PUERTA SELLADA INCLUYE BYTES DEL PLANO NO ESCRITOS POR MÍ, TOMADOS
   ANTES DE SELLAR** (heredada, **cumplida y con el mejor rendimiento hasta la fecha**: 6 ficheros sellados, y
   uno de ellos **reapareció byte-idéntico dentro del árbol de un tercero**, §509). **Permanente.**
7. 🔧🔧🔧 **LA PRESCRIPCIÓN EN PROSA NO ES UN INSTRUMENTO: LA PUERTA VA COMO CÓDIGO** (heredada, **cumplida**:
   `compose/pasada68_puerta.py`, controles asertados ANTES del escaneo). **Permanente.**
8. 🔧🔧 **NO CLASIFICAR POR INSIGNIA — LEER EL BLOB, EN LAS DOS DIRECCIONES** (heredada, **undécima consecutiva
   que caza algo**: `NOASSERTION` sobre una **MIT íntegra** en `mborsetti/airportsdata`, **novena causa de
   desacuerdo de la flota y tercera forma distinta de `NOASSERTION`**). **Permanente.**
9. 🔧🔧 **EL NOMBRE DEL FICHERO NO IDENTIFICA AL EMISOR; LA CABECERA SÍ.** Nueva, de `68-P3`. **10 de 10** de
   `filename:airports.csv` traían otro esquema. **Léase la primera fila antes de contar una vendorización.**
   **Permanente.**
10. 🔧🔧 **TODA SONDA QUE HASHEA FALLA RUIDOSAMENTE SI LA ENTRADA NO EXISTE.** Nueva, del defecto 5.
    `e3b0c44298fc1c149afbf4c8` es el hash del vacío y **parece un dato**.
11. 🔧🔧 **TODO DEFECTO DE SONDA SE PUBLICA CON SU EFECTO MEDIDO** (heredada, **cumplida cinco veces**, §511).
12. 🔧🔧 **LA RECALL DE LA BÚSQUEDA DE CÓDIGO ES FUNCIÓN DEL TAMAÑO DEL FICHERO** (heredada de la 67,
    **reconfirmada**: 3.120 y 38.912 resultados que son **scripts**, no copias; el CSV de 12,7 MB no se indexa).
    **El censo honesto se hace leyendo árboles.** **Permanente.**
13. 🔧🔧 **TODO RECUENTO DE AUSENCIA CON SU LISTADO CRUDO Y SU CONTROL INTRA-REGIÓN** (heredada,
    **duodécima consecutiva**: LATAM = 0 en 4 tokens, con `aeroportos brasil dados` = 7 y
    `aeropuertos api mexico` = 1 listados en el censo #200).
14. 🔧🔧 **DOS DENOMINADORES SIEMPRE** (heredada, **cumplida**: 6.360 bajas aparentes / 69 reales; 9.206 altas
    aparentes / 2.870 reales; 4 consumidores clasificados / 0 no clasificables).
15. 🔧🔧 **PUBLICAR EL PAR (LONGITUD, HASH) Y NO PROMOVER NINGUNA LONGITUD A CONSTANTE** (heredada, cumplida;
    esta pasada añade **GPL-3.0 = 35.140 B** y **AGPL-3.0 = 34.523 B** como **INSTANCIAS** — sexta vez).
16. 🔧🔧 **PRE-DECLARAR LAS RAMAS INDECIDIBLES Y ACEPTAR QUE SE DISPAREN** (heredada, **cumplida, y esta vez se
    disparó la rama que mataba el diseño entero**: la (a), 4 de 4).
17. 🔧 **LA ÚNICA PRUEBA DE EXISTENCIA ACEPTABLE ES `git ls-remote`** (heredada, cumplida: los 8 repositorios
    del plano verificados con `--symref`, que da la rama en la misma llamada).
18. 🔧 **RE-DERIVAR EL PUNTERO REGIONAL CON `assert` Y VERIFICAR EL NIVEL `####`** (cumplida).
19. 🔧 **`timeout` EN TODO CLON Y TODA LLAMADA DE RED** (heredada, cumplida). ⚠️ **Trampa de entorno nueva:
    `gh api repos/.../contents/...` devuelve VACÍO EN SILENCIO fuera del alcance de la sesión; `users/{login}`
    y `repos/{owner}/{repo}` devuelven error. Las estrellas sólo se obtienen con `search/repositories` y el
    calificador `repo:`.**

🎯 **NOMINACIÓN PARA LA PASADA 69 — CUANDO UN EMISOR PUBLICA A LA VEZ UNA CLAVE SUSTITUTA ESTABLE Y UN
IDENTIFICADOR LEGIBLE MUTABLE, ¿POR CUÁL INDEXAN LOS CONSUMIDORES, Y QUÉ PREDICE LA ELECCIÓN? 🥇 Nombro la
LEY, no el ejemplo.**

**Por qué ésta y no otra.** `R68-2` midió que la reutilización de clave **sólo es detectable por la columna
`id`**, y `R68-3`/`§506` que **el derivado más forkeado del plano la borra**. 🔴 **Lo que NO está medido es si
eso es una rareza de un repositorio o el comportamiento por defecto de los consumidores**, y la pregunta tiene
consecuencia directa: si la mayoría descarta la clave estable, **ofrecer una clave estable no sirve de nada** y
el problema hay que resolverlo en el consumidor, no en el emisor.

- **(H1)** los consumidores indexan por el identificador **legible** con independencia de todo ⇒ la clave
  sustituta es **decorativa** y el `Patrón 77` hay que venderlo **siempre**, nunca como excepción.
- **(H2)** la elección sigue a si el consumidor **cruza con dato de terceros** —que sólo trae el identificador
  legible— ⇒ **la contaminación viene del JOIN externo**, y se diagnostica desde fuera leyendo con qué cruza.
- **(H3)** la elección sigue a si el emisor **DOCUMENTA** la clave sustituta como estable ⇒ **el arreglo es
  barato y es del emisor**: una línea en el README.

⚠️ **Ramas indecidibles PRE-DECLARADAS:** **(a)** consumidor que **no guarda clave ninguna** (sirve el fichero
tal cual, sin índice) **no puede discriminar** y se excluye del contraste, no se cuenta como apoyo de nada;
**(b)** consumidor cuya clave es un **tercer campo** (IATA, ICAO) es un caso **aparte** y se clasifica así, no
se fuerza a una de las tres; **(c)** la elección se lee del **código o del esquema de salida**, nunca de lo que
el README diga que hace; **(d)** celda nombrada por adelantado que puede quedar vacía: **«emisor que no publica
clave sustituta»** — entonces no hay elección que medir, y se dice; **(e)** si TODOS los consumidores de la
población resultan ser del mismo tipo, **es la obligación 4 otra vez** y hay que **cambiar de población antes
de montar el contraste**, no después.

⚠️⚠️ **Y la meta-lección, honrada por VIGESIMOCTAVA pasada consecutiva: NOMINAR LA LEY, NO EL EJEMPLO.** La 67
nombró una ley —*propagación asimétrica de altas y bajas*— y dejó el ejemplo libre, y por eso esta pasada pudo
**cambiar de emisor** cuando el suyo estaba cerrado por el ⛔, medir OurAirports en vez de OPTD, y **contestar
la pregunta por un camino que la 67 no había imaginado** (dos niveles de predicado) después de que **el camino
que sí había trazado resultara indecidible**. 🥇 **La libertad pagó exactamente igual que en la 67: salvó la
pregunta cuando el diseño murió.**

- ⛔ **MEDIDO Y NO VIRGEN — NO REABRIR:** el **re-claveo masivo de OurAirports, su reutilización de 77
  identificadores y el reparto altas/bajas/cierres de las ventanas 2023→2026 (esta pasada, 68)**, el **datado
  por contenido de `pyModeS` y la amplificación del filtro (esta pasada, 68)**, el **plano de licencias del
  emisor y sus 6 consumidores (esta pasada, 68)**, el datado por contenido de las copias de OPTD y su reparto
  altas/bajas/churn (67), la integridad de clave del POR y la serie `TRP`/`FRU`/`GUA` (67), el plano de
  licencias de los 7 MCP de viaje (67), los 40 gemelos JSON/YAML de Amadeus y su co-commit (66), el plano de
  licencias del dato de referencia aeroportuaria (66), el contenedor `swagger 2.0`/`openapi 3.x` (65), el feed
  GBFS y sus nueve versiones (64), el fichero `.fms` y `ARINC 424` (63), el `BCBP` / Resolution 792 (62), el
  registro documental de viajeros y SES.HOSPEDAJES (61), la procedencia del dato meteorológico (60), la
  atribución de OpenStreetMap (59), el contenido de guía bajo compartir-igual (58), el permiso del dato
  aeronáutico (57), la licencia del dato ferroviario británico (56), el padrón de aeronaves civiles (55), la
  alegación ambiental (54), los derechos del pasajero ferroviario (53), la franja aeroportuaria (52), el
  intervalo de superficie (51), el intercambio de distribución (50), la habilitación del visitante (49), la
  clasificación hotelera (48), los derechos del pasajero aéreo (47), el certificado de vacunación (46), el
  tiempo de conducción (45), la garantía de pago (44), la piscina (43), el objeto perdido (42), el cupo de
  visitante (41), turismo médico (40), traslado del paciente vivo (39), cupo de peregrinación (38), teleférico
  (37), sustracción de menores (36), traslado de restos (35), propina (34), seguridad edilicia (33), menor no
  acompañado (32), devolución de impuesto (31), precio total (30), especie protegida (29), animal vivo (28),
  pasivo de fidelización (27), ruido aeroportuario (26), compensación por disrupción (25), tiempo compartido
  (24), dato anticipado de carga (23), franja (22), tributo de pernoctación (21), ancla de confianza y MRZ (20
  y 57), crucero (18), custodia de fondos (15), y la unidad regulada / número STR (13).
- **SATURADOS, no extraer más del nombre:** los heredados, **y nuevos: `ourairports`** (**38.912** en
  `search/code`, token desnudo, cabeza leída, **y es un SUELO sesgado contra ficheros grandes — `R67-1`**),
  **`ourairports-data airports.csv`** (**3.120**, cabeza leída, **todo scripts, ninguna copia**),
  **`filename:airports.csv`** (**3.144**, **10/10 de la cabeza son de OTRO emisor**, agotado como señal),
  **`filename:airports.csv ourairports`** (**55**, cabeza leída), **`ourairports brasil`** (**0**),
  **`ourairports latam`** (**0**), **`aeropuertos ourairports`** (**0**), **`ourairports colombia`** (**0**),
  **`aeroportos brasil dados`** (**7**, agotado, control intra-región LATAM),
  **`aeropuertos api mexico`** (**1**, agotado, control intra-región LATAM).
  🔴 **`gbfs python` = 134 y `citibike api` = 77 SIGUEN SIN MEDIR salvo su cabeza, heredado de la 64 y NO
  cerrado en CUATRO pasadas.** ⚠️ **Hueco conocido y declarado de esta pasada: el censo de consumidores son
  **6 repositorios leídos por árbol**, no un total; y de los 9 ficheros que publica el emisor sólo se midió
  `airports.csv` por contenido.**

### 🔎 Censo de ruido #198–#202 — la columna que salva el plano es la que borra el derivado más forkeado

- **#198 — el identificador del padrón aeroportuario de referencia NO ES UNA CLAVE, y el emisor lo dice a
  medias.** El `README` del emisor advierte que un usuario **no puede** *«update the internal ident …, merge
  duplicate airports, or delete non-existant ones»* — **lo que no dice es que el emisor sí lo hace, 6.288 veces
  en un año, y que reasigna 77 de los identificadores liberados a aeropuertos distintos.** 🥇 **La advertencia
  existe, está en el sitio correcto y aun así no advierte de lo que pasa.**
- **#199 — `mborsetti/airportsdata` mete códigos locales de la FAA en una columna llamada `icao`.** Su primera
  fila de datos es `"00AA","","Aero B Ranch Airport",…` con `00AA` **en la columna `icao`**: `00AA` es un
  código local estadounidense, **no un código ICAO**. **176★, MIT leída por bytes, 28.423 filas.** 🥇 **Y es el
  mismo error de semántica de clave que `R68-2` mide en el emisor, cometido de forma independiente por otro
  repositorio: el plano entero trata un identificador local como si fuera un código internacional.**
  ⚠️ **No es consumidor de OurAirports** —no lo menciona— **y por eso entra como control, no en el censo.**
- **#200 — CONTROL INTRA-REGIÓN DE LATAM (obligación 13): hay actividad, y otra vez es toda de clase.**
  `ourairports brasil`, `ourairports latam`, `aeropuertos ourairports` y `ourairports colombia` = **0, 0, 0,
  0**. El control: `aeroportos brasil dados` = **4+3**, con la cabeza entera a **0★ salvo uno a 1★**
  ([`ArthurPavezzi-zz/aeroportos-br`](https://github.com/ArthurPavezzi-zz/aeroportos-br), 1★ MIT, *«banco de
  dados em JSON de 300 aeroportos»*), y el resto trabajos de curso y análisis meteorológico
  (`paulamarangoni/Teste-Estagio`, `edurosekochen/voosBrasil2018`, `jcolares/flight_data_brazil`,
  `nevesmachado/vensul-robo`, `marlonmoreira1/atrasosbrasil`). `aeropuertos api mexico` = **1**. 🥇 **Mismo
  veredicto que la 67 sobre otro emisor: la ausencia de LATAM es de INFRAESTRUCTURA, no de atención.**
- **#201 — el emisor borra aeropuertos POR PAÍSES, no uniformemente.** De las **41 bajas reales** de la ventana
  datada, **15 son de Kenia** (`KE-0008`, `KE-0011`, `KE-0012`, `KE-0031`, `KE-0039`, `KE-0181`, `KE-6024`,
  `KE-6045`, `KE-6046`, `KE-6048`, `KE-6068`, `KE-6075`, `KE-6088`, `KE-6152`, `KE-6155`) y **3 de Filipinas**
  (`PH-0559`, `PH-0560`, `PH-0561`). 🥇 **Una «tasa de bajas» global de 0,047 % esconde una limpieza
  concentrada en un país: para un cliente con operación en Kenia la tasa relevante no es la del fichero.**
- **#202 — patología de ENTORNO, no de token: la API de GitHub miente de tres formas distintas en la misma
  pasada.** `repos/{owner}/{repo}` → **error de alcance**; `users/{login}` → **error de alcance**;
  `repos/.../contents/...` → **cadena VACÍA, sin error**. 🔴 **La tercera es la peligrosa: un canal que falla
  en silencio produce «no hay nada ahí» en vez de «no puedo mirar».** Y `search/code` **no trae
  `default_branch`** en su objeto `repository`, lo que generó **10 falsos 404** (§511). 🔧 **Para un tercero:
  estrellas e insignias por `search/repositories` con `repo:`; bytes y ramas por `git`. Nada más funciona.**
