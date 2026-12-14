---
industry: travel
region: Global
updated: 2026-12-14
---

# 🗺️ Mapa de mercado — Travel & Hospitality

> Key players, oportunidades y posicionamiento. Investigado globalmente y luego una vez por
> región el 2026-11-21.
> **Convención de evidencia:** cada cifra lleva su fuente. Lo que solo aparece en blogs de
> proveedor se marca **[sin verificar]** en lugar de presentarse como dato. Ciclos anteriores
> de esta KB citaron cifras de proveedor como hechos establecidos; eso se corrige aquí.
>
> **Límite del entorno de ingesta, declarado (2026-11-23):** los dominios oficiales de la UE
> (`travel-europe.europa.eu`, `home-affairs.ec.europa.eu`) **no son alcanzables desde este
> entorno** por política de red. Todo lo que sigue sobre EES y ETIAS es de **fuente
> secundaria** y está marcado como tal. **Antes de comprometer una fecha de EES o ETIAS con
> un cliente hay que confirmarla contra el sitio oficial.** Se deja escrito en lugar de
> omitirlo: un límite declarado es información; el silencio parece cobertura.
>
> **GRADO DE FUENTE DEL PASE 20 (2026-12-02), plano del ancla de confianza — octavo pase
> consecutivo con el mismo defecto de red.** `www.icao.int` y `www.bsi.bund.de`
> **NO RESUELVEN** desde este entorno (`getaddrinfo ENOTFOUND`), igual que los dominios de la UE
> ya declarados arriba. En consecuencia, **la separación es estricta**:
> - **PRIMARIO (resuelto y medido en esta pasada):** `github.com` y `raw.githubusercontent.com`
>   sí resuelven. Son primarios, y las cifras son las realmente ejecutadas y CONTADAS, no
>   estimadas: **40 repos comprobados con `git ls-remote` (0 muertos)**, **34 licencias leídas
>   por BYTES** (código HTTP + tamaño + `sha256`) y **6 ausencias de licencia PROBADAS listando
>   el árbol de raíz** (40 = 34 + 6). Las **34 URLs de repo que este diff introduce** están
>   todas dentro de ese conjunto comprobado (verificado con `comm`). También son primarias las
>   estrellas, forks, fechas de push y el **historial de issues de `gmrtd/gmrtd`** vía
>   `search/issues`. Las
>   cifras de la *master list* alemana del **2026-01-08 (581 certificados, 112 países,
>   891.227 B)** son **primarias**: salen de la salida de ejemplo del README de
>   `Eginn-33/csca-masterlist-tools`.
> - **SECUNDARIO (NO verificable desde acá — confirmar antes de comprometerlo con un cliente):**
>   todo lo referido al texto de **ICAO Doc 9303 Parte 12** (incluida la regla de que la lectura
>   del PKD no lleva control de acceso), las **versiones y conteos de la *master list* del BSI**
>   de mayo y agosto de 2026, el estado de los **pilotos de DTC**, el **FALP14**, la fecha de la
>   **app EU Digital Travel** y **todas las cifras de aceptación de mDL en la TSA**.
>
> **Un dato que esta pasada CORRIGIÓ sobre su propia hipótesis inicial, y se deja escrito:** se
> partió de que el ancla de confianza estaría **cerrada por acreditación** (la forma del hallazgo
> del pase 21 de legal). **Es falso.** Doc 9303 Parte 12 establece que la **lectura** del PKD
> está disponible para participantes **y no participantes**, y que **no se implementa control de
> acceso para lectura**; sólo la **carga** está restringida a participantes, que pagan cuota
> *(secundario)*. La hipótesis se descartó **antes** de escribir la tabla, no después. **El
> hallazgo real resultó más fuerte y es el opuesto: no hay puerta, y la capa está vacía de todos
> modos.**

## El hecho que ordena todo el vertical

**El viajero planifica con AI y no compra con AI.** Phocuswright (conferencia 2026) mide que
**52% de los viajeros de EE.UU. usan AI para planificar, y solo 2% reserva a través de ella**
— ~8% si se cuenta Google AI Mode. Un artículo de prensa especializada cita que **solo 8% de
los viajeros confía en que la AI complete una reserva**. La brecha planificación→compra es la
estructura del mercado, no una fase pasajera.

Consecuencia directa para un engagement: el valor vendible hoy está **antes** del pago
(inspiración, armado, verificación, reacomodo) y **después** del pago (servicing, disrupción,
rebooking). El pago mismo es territorio del merchant of record, y las aerolíneas lo están
defendiendo deliberadamente.

## Players globales

| Empresa | Tipo | Fortaleza | Debilidad |
|---------|------|-----------|-----------|
| Booking Holdings / Booking.com | OTA | Escala de inventario; socio de lanzamiento de Google AI Mode y adoptante de MCP | Si el agente se vuelve la puerta de entrada, la OTA pasa a ser un proveedor de inventario sin marca |
| Expedia Group | OTA | Investigación propia de adopción por región; socio de Google AI Mode | Sus propias encuestas son las que documentan la brecha de confianza que la amenaza |
| Airbnb | Alojamiento alternativo | Inventario no hotelero difícil de replicar | Sin historia agentic pública comparable a la de los GDS |
| Sabre | GDS | **MCP server con ~80 clientes travel** (Virgin Australia, Flight Centre, Internova), algunos corriendo dentro de ChatGPT y Claude *(fuente secundaria, sept-2026)* | Modelo de negocio atado a la intermediación que el agente puede saltear |
| Travelport | GDS | **12-nov-2026: compra de vuelo completada por AI end-to-end** con Booked AI vía NDC sobre TripServices, **con la aerolínea como merchant of record**. Plataforma construida sobre MCP (jul-2026) | El tercero de los tres GDS en escala |
| Amadeus | GDS | Integra NDC y ONE Order para comercio agentic; adoptante de MCP | Su SDK Python open source está **archivado** desde 2025 — la vía open source está cerrada |
| Google | Buscador / distribución | AI Mode con reserva de hotel y vuelo; socios Booking.com, Expedia, Marriott, IHG, Wyndham | Declaró "**no intention of becoming an OTA**" y **no es merchant of record**: cede la transacción |
| OpenAI | Asistente | ChatGPT **superó a Google por 13 puntos** en visitas a páginas de reserva de travel en APAC (Criteo, marzo 2026) | **Dio marcha atrás con la reserva directa en ChatGPT en marzo 2026** |
| Aerolíneas (ej. United) | Proveedor | Control del inventario y del cobro | Postura explícita: AI para investigación e inspiración, **intervención humana en la compra** |
| IATA | Organismo de estándares | NDC + ONE Order son la base de oferta y orden | **No ha emitido ningún estándar agentic.** MCP y UCP los construyen proveedores, sin aval de IATA |

#### Dónde está realmente el estándar

- **IATA: NDC (XML, framework EASD) + ONE Order.** Base de oferta/orden, pago, servicing,
  cancelación y reembolso. Es lo que un agente necesita para transaccionar de verdad.
- **MCP:** donado por Anthropic a la **Agentic AI Foundation (Linux Foundation) en dic-2025**.
  Es la capa de acceso que están adoptando Sabre, Travelport, Amadeus, Booking.com, Expedia y
  Turkish Airlines.
- **La lectura práctica:** NDC gobierna la oferta, el agente gobierna cómo el software la
  alcanza. Son complementarios, no competidores. Ciclos anteriores de esta KB registraron
  "NDC 24.2 obligatorio": **eso es falso** — NDC es voluntario y su adopción es desigual
  (Lufthansa Group reporta >50% de ventas de agencia vía NDC, pero solo de su propio negocio
  de agencia).

## Tamaño de mercado — con la cautela que corresponde

| Cifra | Fuente | Confianza |
|-------|--------|-----------|
| GenAI es la **prioridad #1 de inversión tecnológica** a 12-18 meses para empresas de travel | Phocuswright, vía prensa especializada | Alta — encuesta de la industria |
| 52% planifica con AI / 2% reserva con AI (EE.UU.) | Phocuswright 2026 | Alta |
| 49% de los pasajeros usó AI para planificar un viaje | IATA Global Passenger Survey 2026 | Alta — primaria de IATA |
| AI en travel: ~USD 2.1B → ~12.1B a 2034 (CAGR ~22,5%) | reportes de market research | **[sin verificar]** — ningún informe primario localizado; los ciclos 5/6/8 de esta KB la citaron como hecho |
| OTA: USD ~561B (2026) → ~1.3T (2033) | reportes de market research | **[sin verificar]** — las cifras varían entre informes |
| LATAM travel USD 109B → 196,6B | nota de ciclos previos de esta KB | **[sin verificar]** — sin fuente localizable |

**Viaje accesible — séptima pasada.** Las cifras divergen **más de 10×** por
alcance: Mordor Intelligence estima el mercado de viaje accesible y asistido en
**78.740 M USD (2026)**, mientras un panel de ATTA cita **>1 billón USD (2025)**
contando a todos los viajeros mayores. **Para material de cliente usar Open
Doors / Harris (~50.000 M USD/año, sólo EE.UU., sólo viajeros con
discapacidad)** y decir el alcance. La cifra de 17.300 M que todavía circula es
de 2015.


### El costo del equipaje, la cifra que ordena el noveno plano (2026-11-23)

Informe **SITA Baggage IT Insights 2026** (datos de 2025). ⚠️ **El PDF del primario no se pudo
abrir desde esta red** (`media.asianaviation.com` no resuelve): todas estas cifras son
**secundarias coincidentes** entre varias fuentes, no leídas del informe.

| Métrica | Valor 2025 | Nota |
|---------|-----------|------|
| Tasa global de equipaje mal manejado | **4,9 por 1.000 pasajeros** | **Baja del 23%** interanual, por debajo de prepandemia |
| Volumen total | **24 millones de piezas** | Baja del 19%, sobre un récord de ~5.000 millones de pasajeros |
| Costo promedio por pieza | **USD 260** | Nuevo *benchmark* de SITA |
| Costo anual de la industria | **USD 6.300 millones** | SITA: *cinco piezas mal manejadas borran la ganancia de un vuelo entero* |
| Doméstico vs internacional | **1,65** vs **9,12** por mil | El riesgo se multiplica por 5,5 al cruzar una frontera — el tramo con transferencia |
| Perdida vs demorada | Una perdida cuesta **2,6×** una demorada | Pero la demorada es la frecuente |

> ⚠️ **Discrepancia abierta, registrada y no resuelta.** Una fuente describe una tasa de **3,4 por
> mil con un alza del 9%**, que contradice el 4,9 con baja del 23% de todas las demás. Lo más
> probable es que sea **la cifra de APAC (3,41) leída como global**, pero no se pudo confirmar.
> **Se registran las dos y no se afirma ninguna.**

**Por qué esta cifra ordena el plano:** USD 260 por pieza es lo que un operador paga por **no
tener el registro**. Es el único plano de esta KB donde el valor de la custodia está publicado en
dólares por evento, y por eso es el plano donde un caso de negocio no necesita estimarse.
### El precio, la cifra que ordena el décimo plano (2026-11-23)

No hay una «cifra de mercado del precio»: el precio no es un segmento, es la función que decide el
ingreso de todos los segmentos ya listados arriba. Lo que sí se puede medir, y es lo que ordena el
plano, es **la distancia entre lo que la industria despliega y lo que el código abierto ofrece**:

| Medida | Valor | Cómo se midió |
| --- | --- | --- |
| Repos de *revenue management* específicos de viajes encontrados | **8** | `search/repositories` sobre EMSR, yield y revenue management, más el topic de GitHub |
| De esos 8, **sin archivo de licencia** (inusables) | **5** | `curl` de LICENSE/LICENSE.md/LICENSE.txt/COPYING en `main` y `master` |
| Estrellas de la única biblioteca de RM real y permisiva (`revmng`, MIT) | **2** | `search/repositories`, 2026-11-23 |
| Estrellas de la capa horizontal que sí sirve (`or-tools` Apache-2.0) | **14.433** | ídem |
| Repos de *divulgación* de precio algorítmico | **1, y no es del tema** | `algorithmic pricing disclosure` → `total_count: 1` |
| Repos de explicación/transparencia de precio | **0** | `price explanation transparency algorithm` → `total_count: 0` |
| Aerolíneas de EE. UU. con pedido de explicación del Congreso | **8** | Cobertura de prensa, plazo reportado 2026-08-25 |
| Multa travel por algoritmos de precio ya aplicada (China, SAMR) | **RMB 5.200 millones** | Secundario coincidente, decisión no leída |

La proporción es el hallazgo: **la industria tiene motores de precio por AI corriendo en producción
en cuatro continentes, y el código abierto del vertical ofrece una biblioteca de 2 estrellas y cero
herramientas de divulgación.** Es la brecha más grande medida en los diez planos de este KB.


### El comprobante, la cifra que ordena el undécimo plano (2026-11-23)

No hay una «cifra de mercado del comprobante»: la factura no es un segmento, es la condición para
que el gasto del viaje corporativo sea recuperable. Lo que se puede medir —y es lo que ordena el
plano— es **cuántas jurisdicciones ya obligan, y qué tan grande es la capa open source que las
cubre frente a la capa específica de viaje**:

| Medida | Valor | Cómo se midió |
| --- | --- | --- |
| Servidores MCP de facturación electrónica por jurisdicción, Apache-2.0 | **12** (de un solo autor) | `user:cmendezs` + lectura de los 12 `LICENSE` |
| De esos 12, con push en los últimos 7 días | **10** | `search/repositories`, 2026-11-23 |
| Estrellas del más estrellado de los 12 | **3** | ídem. **Sin adopción medible: riesgo de autor único** |
| Estrellas del repo horizontal fiscal más grande (`wmixvideo/nfe`, Apache-2.0, **brasileño**) | **770** | ídem, push 2026-11-23 |
| Repos de facturación **específica de viaje** | **2** | `travel agency invoice billing system` |
| De esos 2, usables (licencia + vivos) | **0** | Uno GPL-3.0 con **0★ y último push en 2017**; el otro sin licencia |
| Repos de folio hotelero fiscal | **5, ninguno software con licencia** | `hotel folio invoice` |
| Repos de la red de EE. UU. (DBNAlliance) | **1, de 2023, sin licencia** | `dbnalliance` |
| Repos de cliente Peppol Access Point | **0** | `peppol access point client library` |
| Repos de cálculo de per diem | **0** | `per diem allowance calculator` |
| Veces que la API de GitHub **subdeclaró** la licencia en este plano | **5** | Lectura del archivo en `main` y `master` |
| Veces que la **sobredeclaró** | **0** | ídem |

**Por qué esta cifra ordena el plano:** es el único plano de los once donde **la pieza cara ya está
resuelta y es permisiva**. En los diez anteriores faltaba el motor; acá el motor existe, tiene 770
estrellas, licencia Apache-2.0 y push de hoy. Lo que falta es **un campo**: la identidad fiscal del
comprador, pasada en el momento de la reserva. Y ese campo no existe en ningún agente de reserva
catalogado por esta KB.

**El hecho travel-específico que hace al plano, y es el más accionable de la pasada:** si el número
de IVA del comprador no llega al hotel **en la reserva**, el hotel emite recibo de consumidor y el
IVA de esa estadía **no se recupera nunca**. El agente de reserva es, por lo tanto, el punto donde
se pierde la recuperación — y la pierde ejecutando correctamente.

### El seguro, la cifra que ordena el duodécimo plano (2026-11-28)

**Y la cifra que lo ordena no es el tamaño de mercado.** Las estimaciones del mercado global de
seguro de viaje para 2026 que devolvió esta pasada **no coinciden entre sí**, y todas son informes
pagos con definiciones distintas:

| Fuente | 2026 | Proyección |
|---|---|---|
| IMARC | USD **25,5** mil millones | USD 56,5 mm a 2034 |
| Mordor Intelligence | USD **30,08** mil millones | USD 62,53 mm a 2031 |
| GII Research | USD **31,25** mil millones | USD 53,66 mm a 2032 (CAGR 9,35%) |
| The Business Research Company | USD **35,97** mil millones | CAGR 16,9% |
| Expert Market Research | — | USD 261 mm a 2035 (CAGR 24,5%) — **atípico, descartar** |

**Rango honesto: USD 25–36 mil millones para 2026.** Esta KB no elige un número: la dispersión es de
**más del 40%** entre la cifra más baja y la más alta para el mismo año, lo que indica que las
definiciones de «mercado de seguro de viaje» de cada proveedor no son comparables.

**Lo que no se encontró:** un **ratio de siniestralidad global**. Lo único disponible es por país y
de un solo proveedor: India, siniestralidad incurrida de viaje al exterior **66,35% (2021) → 41,59%
(2023) → 49,45% (2025)**, y doméstico cerca del **11,62%** *(un único vendor de market research —
**[sin verificar]**, no es un benchmark global)*.

**La cifra que sí ordena el plano es regulatoria, no financiera:**

> **38 estados** de EE. UU. con el NAIC Travel Insurance Model Act #632 promulgado (NAIC, abril de
> 2026) · **4 reguladores** con norma viva aplicable a un agente en las cuatro regiones ·
> **0 repositorios** de asistencia en viaje open source en todo GitHub.

Es el primer plano de los doce donde **el presupuesto del cliente lo mueve la licencia y no el
ahorro**: el riesgo no es pagar de más, es **perder la habilitación para distribuir**.

⚠️ **Un dato que circula y no soporta peso:** «casi la mitad de los profesionales de seguros ve al
seguro de viaje como el ramo más listo para automatización end-to-end con AI» (GlobalData). Es una
**encuesta de opinión de 98 respuestas**. Sirve como color, no como evidencia de mercado.

**Brasil, el único dato de prima de la región que se pudo ubicar:** **R$ 965 millones** de primas de
seguro de viaje en 2024 (HelloSafe citando SUSEP vía CNSEG).

### El registro, la cifra que ordena el decimotercer plano (2026-11-28)

**La cifra es un cero, y es el cero mejor medido de las trece pasadas.** Ocho consultas distintas a
`gh api search/repositories` sobre la capa de cumplimiento del registro de alojamiento devuelven
**0 repositorios**, mientras la capa de operación de la misma unidad tiene **15.000+ estrellas
acumuladas y tres repos con commit de hoy**. La frontera entre ese cero y esas estrellas **es la
línea donde empieza la obligación legal**.

**La segunda cifra, y es la que sirve en una reunión:** el deber de verificar el número de registro
**ya está escrito en los protocolos abiertos** —OpenSTR lo pone como deber del emisor de la
credencial; VRP lo tipifica con un enum `evidence` de tres valores (`self_declared`,
`registry_verified`, `state_attested`) que **exige un descargo cuando es autodeclarado**— y el
nivel `registry_verified` **no tiene una sola implementación abierta en ninguna región del mundo**.
Toda implementación existente hoy sólo puede emitir `self_declared`.

**La tercera, la que corrige la ley estructural que esta red de KBs viene construyendo.** La pasada
de retail del 2026-11-28 sostuvo que *un plazo legal cercano produce herramientas open source más
rápido que una oportunidad de margen*. Este plano **refina esa ley y no la confirma**: acá los
plazos **ya pasaron** —UE desde el 2026-05-20, CIN italiano obligatorio desde el 2025-01-01, Nueva
York con bloqueo de pagos a listados no registrados desde el 2023-09-05, es decir entre seis meses
y más de tres años de plazo transcurrido— y la capa de cumplimiento **sigue en ocho ceros**. Lo que
sí apareció con los plazos fue **el esquema**: los dos protocolos son de 2026.

**La conclusión, que es una regla de estimación para las once industrias restantes:** *un plazo
legal coordina voluntarios de **estándares**, no voluntarios de **integración***. Un esquema se
escribe una vez y sirve en toda jurisdicción; un conector a un registro es **por jurisdicción**,
necesita credenciales que un voluntario no tiene, no se puede probar sin una propiedad realmente
registrada, y no da prestigio. Por eso el campo existe y el conector no.

### La tripulación, la cifra que ordena el decimocuarto plano (2026-11-29)

**El daño está cuantificado por un evento con nombre, y es el mejor caso de negocio de esta KB.**
La crisis de **IndiGo** de diciembre de 2025: la aerolínea canceló vuelos en masa cuando la **fase 2**
de las reglas revisadas de servicio y descanso de la DGCA (vigente desde el **1 de noviembre**)
excedió sus previsiones de tripulación. La propia aerolínea admitió haber **subestimado la
tripulación necesaria** para las nuevas normas.

Lo que sí es citable, porque es consistente entre fuentes:

- El episodio arrancó alrededor del **2 de diciembre de 2025** y tuvo su pico el **4–5 de diciembre**.
- La DGCA indicó que la aerolínea venía cancelando **~170–200 vuelos diarios** desde fines de noviembre.
- El ministerio **recortó ~5% de la programación** de IndiGo (~**110 vuelos diarios**) y
  **redistribuyó slots a sus competidores**.
- La aerolínea ofreció reembolsos, exención de cargos y un voucher de **₹10.000**, y se constituyó un
  **comité de cuatro miembros**.
- El **ministro de aviación civil** declaró que la planificación de tripulación de la aerolínea fue
  deficiente y que **las demás aerolíneas se adaptaron a las mismas reglas sin problema**.

⚠️ **NO citable como número único: el total de cancelaciones.** Las fuentes dan **~1.600** el 5 de
diciembre, **>2.100** entre el 4 y el 5, y **>2.000** acumulado, según la ventana de conteo. Se cita
el rango y la ventana, nunca una cifra sola. Dato de escala que sí ayuda a entender la mecánica: la
aerolínea opera **más de 2.200 vuelos diarios**, así que una perturbación pequeña produce centenares
de cancelaciones.

**Tamaño de mercado del software de gestión de tripulación: hay cifra, y NO es citable como una.**
Cuatro informes de proveedor para 2026 dan **2,16 / 2,80 (2025) / 3,48 / 3,78 mil millones de USD**,
con CAGR entre **6,64% y 10,5%**. El extremo alto es **1,75 veces** el bajo: la dispersión es la
información, no el punto medio. Se presenta como «mercado de miles de millones de un dígito bajo con
definiciones de alcance incompatibles entre analistas», y se evita el número exacto.

**Proveedores que recurren en todos los informes:** Sabre, Lufthansa Systems, Jeppesen (Boeing), IBS
Software, Hexaware, SITA, Merlot Aero. **Despliegue con nombre y fecha:** **Korean Air** desplegó
`iFlight` de **IBS Software** en **marzo de 2026**, descrito como *cloud-native* y con IA, integrando
operaciones de vuelo y gestión de tripulación de pilotos y cabina.


### El deber de cuidado, la cifra que ordena el decimosexto plano (2026-11-30)

**La cifra es cero, y es la más limpia que medimos en dieciséis pasadas.**

| Medición | Valor |
|---|---|
| Implementaciones públicas de **ISO 31030:2021** en GitHub | **0** |
| Servidores MCP de deber de cuidado | **0** |
| Repos on-plane con licencia permisiva y mantenimiento | **1**, y es un portafolio en Markdown |
| Miembros **LATAM** de la familia Apache-2.0 de feeds oficiales de peligro | **0** |

**Por qué esta cifra ordena el plano, y por qué es distinta de los ceros anteriores.** En custodia,
accesibilidad y emisiones el cero venía acompañado de conteos inflados: los términos eran palabras
corrientes del inglés y había que leer los hits para descubrir que no había nada. Acá **las dos
mediciones coinciden**: los conteos son chicos (`ISO 31030` → 0; `lone worker safety app` → 2;
`travel risk management` → 44 encabezado por un repo de *pathfinding* con aprendizaje por refuerzo)
**y** los hits son basura (los 22 de `traveler tracking safety` son todos de ≤1★ y sin licencia).
Cuando el conteo y la lectura dicen lo mismo, el vacío es un hecho y no una sospecha.

**El mercado comercial, en cambio, está consolidado y es caro:** International SOS, Crisis24
(GardaWorld), Everbridge, Healix, Riskline, Northcott Global Solutions. Suites cerradas, no
auditables, no extensibles. **La asimetría entre un mercado consolidado y un ecosistema abierto
vacío es, en sí, la oportunidad** — y es la primera vez en esta KB que esa asimetría aparece tan
marcada en un plano cuya obligación es *legal* y no comercial.

**El dato de contexto que completa la cifra:** mientras este plano tiene cero agentes, **la mitad de
los viajeros de EMEA planifica con AI** y **79% de las empresas de viaje de APAC dice usar AI**. La
AI del vertical se fue a la demanda y no a la obligación. Es el mismo patrón que esta KB midió en
emisiones, accesibilidad y reseña: **donde la obligación se paga con un cálculo y no con una compra,
el código no apareció.**

⚠️ **No hay cifra de tamaño de mercado de *travel risk management* en esta sección a propósito.** Las
que circulan vienen de los mismos proveedores que venden el servicio, y esta KB ya se quemó
arrastrando proyecciones de agregador. Si un cliente la pide, se la busca con la fuente a la vista.

### El crucero, la cifra que ordena el decimoctavo plano (2026-12-01)

**La cifra, con su conflicto declarado.** CLIA proyecta para 2026 **38,3 millones** de pasajeros
oceánicos en su *State of the Cruise Industry Report* de 2026 —la cifra mejor respaldada, citada
por varias coberturas— pero el CEO de CLIA presentó **39,1 millones** en el *Cruise Forward
Summit* de 2026, con 2025 en 37,3 M en lugar de 37,2 M. Una tercera cobertura da **39,6 M** y
contradice a las otras dos: no se usa. 2025 cerró en **37,2 M** (o 37,3 M según la fuente
anterior) y 2027 se proyecta en **40,3 M**. North America sigue siendo el mercado de origen más
grande con **22,1 M** de los pasajeros de 2025.
**Todas estas cifras son de cobertura secundaria**: no se alcanzó el informe de CLIA.
=> Para una propuesta: usar **38,3 M en 2026** y decir que hay una lectura más alta de 39,1 M.
No usar 39,6 M.

**Por qué esta cifra ordena el plano y no es una más.** 38,3 millones de pasajeros es menos del
1% del tráfico aéreo mundial, así que la oportunidad **no está en el volumen**. Está en que cada
uno de esos pasajeros, en un solo viaje, dispara **cuatro obligaciones distintas sobre un solo
obligado**: una lista de personas a bordo a un *single window* en 15 minutos, una cuota de ETS
por la emisión del tramo, un derecho por cabeza en cada puerto mexicano que se toque, y una
inspección sanitaria sin aviso con puntaje público si el itinerario toca EE.UU. En aviación esas
cuatro obligaciones estarían repartidas entre la aerolínea, el aeropuerto, el *handler* y el
Estado. **Acá tienen un solo dueño, con un solo presupuesto y un solo CIO.** Eso es lo que hace
vendible un plano de 38 millones de personas.

**Nota de verificación de este plano, y es importante.** Los textos legales primarios **no se
pudieron leer desde esta sesión**: `climate.ec.europa.eu` y `eur-lex.europa.eu` no resuelven
(fuera del dominio de red permitido; habría que habilitarlos en la configuración de red de la
sesión). Todo lo que sigue sobre **EU ETS marítimo, FuelEU, la Directiva 98/41/CE enmendada por
la 2017/2109 y el Reglamento 1177/2010** es de **fuente secundaria concordante** y se marca así
en cada punto. `WebSearch` sí funciona; `github.com` y `raw.githubusercontent.com` sí resuelven,
y por eso las licencias y los metadatos de repos de este pase **sí** son de primera mano.

### La batería, la cifra que ordena el decimonoveno plano (2026-12-01)

**La cifra es 3,7 — y es un voltaje, no un precio.** Los dieciocho planos anteriores de esta KB se
ordenaron por una cifra de dinero o de volumen. Este se ordena por la **tensión nominal de la
celda**, porque es el número que decide si un dispositivo embarca.

Casi ningún power bank imprime su capacidad en vatios-hora: imprime **mAh**. La conversión es
`Wh = mAh × V / 1000`, y **V es la tensión nominal de la celda interna (≈3,7 V), no la tensión de
salida USB (5 V, 9 V, 12 V o 20 V)**, que se obtiene con un circuito elevador. De ahí sale el
error más caro del plano:

| Banco | Wh correcto (3,7 V) | Wh si se usa 5 V | Consecuencia del error |
|---|---|---|---|
| 20 000 mAh | **74 Wh** | 100 Wh | Sobreestima ~35%: manda a la banda de aprobación un banco que no la necesita |
| 27 000 mAh | **~100 Wh** | 135 Wh | Cruza falsamente a 101–160 Wh |
| 30 000 mAh | **~111 Wh** | 150 Wh | Banda correcta por casualidad, número equivocado |

**Las dos direcciones del error no son simétricas, y por eso importa.** Calcular con 5 V
**sobreestima** y hace perder un accesorio que era legal —costo del pasajero, fricción en puerta—.
Pero el error inverso, tomar el `mAh` como si fuera `Wh`, **subestima** y manda a la aeronave un
dispositivo fuera de banda: ese es un riesgo de seguridad operacional, no un inconveniente.

**La regla dura que de esto se deriva, y que ningún producto ubicado implementa.** Si la etiqueta
**no trae Wh** y sólo trae mAh **sin indicar la tensión nominal**, el resultado correcto **no es
una estimación: es `INDETERMINADO`**. Las fuentes reportan que seguridad puede rechazar un banco
**cuya capacidad en Wh no se pueda confirmar** — es decir, *la ausencia del dato es, en sí, el
hecho que decide*. Un agente que "calcula igual" con 3,7 V asumido está **fabricando el insumo de
una decisión de seguridad**. Esta es la frontera del Patrón 19.

**Y la cifra tiene una segunda mitad: el conteo.** ICAO pasó de regular *baterías de repuesto* a
regular **power banks como categoría propia**, con un tope reportado de **dos por pasajero** y
prohibición de recargarlos a bordo desde el **2026-03-27** (Addendum nº 1 a la edición 2025-2026
de las *Technical Instructions*). El tope de dos se reporta como **absoluto**, no escalonado por
Wh. Por eso el motor del plano necesita **dos cálculos independientes** —banda de Wh **y** conteo
de unidades— y un tercer paso que no es cálculo: **gana la regla más estricta** entre ICAO, el
Estado y el transportista.

> **Advertencia de grado de fuente, y aplica a todo este plano.** `icao.int` y `iata.org` dan
> `ENOTFOUND` en este entorno por política de red. **Esta es la sexta pasada consecutiva de la
> flota sin leer un solo texto regulatorio primario.** Todas las fechas y umbrales de este plano
> son de **fuente secundaria** (blogs de viaje, prensa sectorial, guías de fabricantes de
> accesorios) y **varias se contradicen entre sí**; donde eso pasa, la contradicción está impresa
> en el bloque de su región en vez de resuelta. En cambio **licencias, estrellas, `pushed_at` y
> contenido de README son de primera mano**: `github.com` y `raw.githubusercontent.com` sí
> resuelven.
### La verificación, la cifra que ordena el vigésimo plano (2026-12-02)

**8 contra 383.** La capa de código abierto que provee el **ancla de confianza** del documento de
viaje **internacional** (los certificados CSCA sin los cuales la autenticación pasiva de un
pasaporte no verifica nada) suma **ocho estrellas** repartidas en **cinco repos**, de los cuales
**dos no tienen licencia** y **uno está muerto desde 2020**. La capa que verifica la credencial
**doméstica** equivalente (mDL / mdoc, ISO/IEC 18013-5) suma **383 estrellas** en seis repos,
**todos permisivos** y cuatro pusheados en las últimas tres semanas. **Mismo problema
criptográfico, 48× de diferencia en masa de código abierto.**

**Y la cifra que explica el hueco es 12.** Doce actualizaciones fechadas de *master list* en
nueve meses de 2026 en la única librería permisiva que mantiene el ancla (`gmrtd/gmrtd`, MIT,
41★), sobre dos listas nacionales — **con la revocación todavía sin implementar** (su issue #86,
**abierto** desde 2025-09-30) y con la **comprobación de fechas de validez del certificado** y el
**condicionamiento del veredicto de autenticidad a la autenticación pasiva** entrando como
**bugs corregidos en junio de 2026**.

**La conclusión que ordena el plano, y refina en sentido contrario el hallazgo del pase 21 de
legal.** En legal, lo que decidía era si **un tercero no acreditado podía transmitir**: había
puerta. Acá **no hay puerta** —el formato es gratuito, la lectura del ancla es explícitamente sin
control de acceso, dos Estados publican sus listas como ficheros descargables, los lectores
abundan con 869★ en el techo— **y la capa de verificación está vacía igual**. Por lo tanto:

> **La apertura es necesaria y tampoco es suficiente. Lo que decide es si alguien está pagado
> para sostener el ancla.** La verificación no es una *feature* que se implementa: es una
> **suscripción que se mantiene** —refrescar ~190 listas que rotan por su cuenta, mirar la CRL,
> respetar ventanas de validez, versionar y fechar cada decisión—. Del lado doméstico esa
> suscripción **tiene dueño institucional pagado** (el programa de lectores de la TSA, las
> autoridades IACA/VICAL estatales) y por eso hay 383★. Del lado internacional **no lo tiene**, y
> por eso hay 8★.

**Consecuencia comercial directa, y es la frase para la primera reunión:** leer el chip es
gratis y está resuelto (`AndyQ/NFCPassportReader`, 869★, MIT). **Lo vendible es el ancla
mantenida y la trazabilidad del veredicto**: poder mostrar contra qué CSCA, de qué fecha de
lista, con qué estado de revocación, se verificó cada documento. Eso no lo da ningún repo del
censo.

### El ruido, la cifra que ordena el vigesimosexto plano (2026-12-03)

El plano del ruido aeroportuario no tiene una cifra de mercado limpia: tiene **tres editoriales con
tres definiciones de alcance y un factor 2 entre ellas**. Se publica como rango, con el alcance
nombrado, siguiendo la regla que esta flota ya aplicó en retail y en travel pass 8.

| Editorial | Base 2025 | Proyección | Alcance declarado |
| --- | --- | --- | --- |
| Fortune Business Insights | **US$ 398,8 M** | ≈US$ 423,5 M (2026) → US$ 709,4 M (2034), CAGR 6,66 % | «airport noise monitoring market» |
| Data Insights Reports | **≈US$ 620 M** | ≈US$ 660 M (2026) | ídem, sin definición publicada |
| Market Intelo | **≈US$ 0,8 B** | US$ 1,3 B (2034), CAGR 6,2 % | «airport noise monitoring **system**» |
| *(categoría más amplia, no comparable)* | US$ 1,64 B (2025) | — | «noise monitoring» en general |

**Cómo citarlo:** «el mercado de monitorización de ruido aeroportuario se estima entre **US$ 0,4 y
0,8 mil millones** en 2025 según el alcance, con crecimiento del orden del **6–7 % anual**». ⚠️
**Ninguna de las tres fue auditada** y **ninguna búsqueda devolvió los nombres de los fabricantes de
terminales** que esperaba (consulta explícita por tres fabricantes: cero resultados que los
nombraran), así que **la concentración de proveedores de este plano queda como hueco declarado.**

**La cifra que de verdad ordena el plano no es monetaria, es un cociente: 4 contra 0.** Cuatro
implementaciones abiertas del método donde la norma obliga a un **documento** (UE), cero donde
obliga a un **programa** (EE. UU.). Y dentro de esas cuatro: **una permisiva, una sin licencia, dos
copyleft.** Ese reparto decide qué puede entregar Globant en cada región mejor que cualquier
proyección de mercado.


### El animal, la cifra que ordena el vigesimoctavo plano (2026-12-03)

Y es la primera vez en esta KB que **la cifra que ordena el plano no existe**. Buscada
explícitamente: **el número anual de animales transportados por vía aérea no está publicado** en
ninguna fuente que esta sesión pudiera alcanzar. IPATA publica **«más de 50 empresas registradas en
EE. UU. y Canadá»**, que es *membresía, no volumen*. Queda **declarado como brecha de cobertura**, no
como ausencia de dato: habría que leer datos de carga de aerolíneas, registros de USDA/APHIS o
estadísticas propias de IPATA.

Lo que sí hay son estimaciones de mercado de consultoras, y el rango es inservible si no se nombra el
alcance **[sin verificar — todas son proyecciones pagas, ninguna auditada]**:

| Alcance declarado por la firma | Estimación 2026 | Nota |
|---|---|---|
| *Pet relocation* (estrecho) | ~US$ 1.637 M | La más baja de las narrow |
| *Pet relocation* (otra firma) | US$ 5.800 M (2025) → US$ 11.200 M (2033) | **3,5× la anterior para casi el mismo nombre** |
| *Pet travel services* | US$ 2.520 M – US$ 2.800 M | Dos firmas, dos cifras |
| *Pet transport service* | US$ 3.800 M | |
| Sólo EE. UU. (IBISWorld) | US$ 2.200 M | La única con geografía acotada |
| *Animal transportation* (todos los animales, todos los modos) | US$ 170 M – US$ 19.600 M | **115× de dispersión dentro de un mismo nombre** |

**Publicar como rango con el alcance nombrado, nunca como cifra.** Las definiciones estrechas van de
~US$ 1,6 Md a ~US$ 5,8 Md (≈3,6×); mezclar alcances da dos órdenes de magnitud. Tercera industria y
quinto plano consecutivo en que esta flota llega al mismo veredicto sobre porcentajes y tamaños de
consultora: **ya es propiedad estable de esta KB, y el uso correcto es justificar que se mida el dato
del cliente, no citar un benchmark.**

**La única cifra pública y auditable del plano es la del regulador, y es de incidentes, no de
volumen:** EE. UU. obliga a declarar pérdida, lesión y muerte de animales (14 CFR Part 235) y publica
el resultado en el *Air Travel Consumer Report*. Es la asimetría que define el plano: **el Estado
publica los fallos y nadie publica el denominador.** Un rastreador de terceros (petflight.com)
reportó **cero pérdidas, cero lesiones y cero muertes para el mes de viaje de enero de 2026**
—fuente no oficial—; el total anual exigiría sumar los PDF mensuales del DOT, que esta sesión no
pudo descargar (ver brechas de fuente abajo).

### El comercio de especies, la cifra que ordena el 29.º plano — y se reescribió en octubre de 2026

| Cifra | Fuente | Alcance declarado — **no conflatar** |
| --- | --- | --- |
| **US$34.000 M/año** (rango **28.400–39.500**) | Estudio liderado por la Universidad de Melbourne, *Science Advances*, **30-oct-2026** | Comercio **ILEGAL**, estimado sobre decomisos reportados **2016-2021** |
| **US$220.000–300.000 M/año** | mismo estudio | **TODO** el comercio de fauna y flora, **mayoritariamente LEGAL** |
| US$7.000–23.000 M/año | UNODC | Comercio ilegal; cifra **anterior** y más baja, aún muy repetida |
| «al menos US$20.000 M/año» | Interpol | Comercio ilegal; la propia Interpol dice que la cifra real es probablemente mayor |

**Tres lecturas que importan comercialmente:**

1. **El estudio de octubre de 2026 multiplica por ~1,5 la estimación oficial previa.** Citar UNODC en 2026 es citar una cifra superada; citar el estudio nuevo sin su rango (28,4-39,5) es falsa precisión. **Publicar siempre como rango y con la unidad.**
2. **La cifra grande es la LEGAL, y es la que genera trabajo.** Entre US$220.000 y 300.000 M de comercio mayoritariamente lícito **requiere permisos, certificados y declaraciones**. El mercado direccionable del plano no es la interdicción criminal: es **la documentación del comercio legal**, que es entre 6 y 9 veces mayor.
3. **La base del cálculo ilegal son DECOMISOS**, es decir lo que se detectó. Por construcción es un suelo, no una medida. Y como mostró Lima (ver LATAM), **parte del volumen decomisado no es ni siquiera CITES**, así que el denominador y el numerador no son la misma población.

⚠️ Fuentes secundarias (blogs y agregadores de estadísticas) reciclan estas cifras sin verificar el estudio original. **No usar agregadores como fuente de la cifra.**



### El traslado del paciente, la cifra que ordena el 39.º plano (2026-12-04) — y es el PEOR dispersión que esta KB ha medido

**Se dice el número y se dice el problema del número, en ese orden.** Para el **mismo año base 2026**
y el mismo nombre de mercado («air ambulance services»), ocho casas publican:

| Casa | 2026 | Horizonte | CAGR declarada |
|---|---|---|---|
| Fact.MR | **27,9 MM USD** | 84,9 MM USD (2036) | 8,5% |
| Research and Markets | 22,67 MM USD | 27,79 MM USD (2030) | 5,2% |
| Precedence Research | 18,78 MM USD | 34,56 MM USD (2035) | inconsistente en su propia página |
| Mordor Intelligence | 14,55 MM USD | 23,54 MM USD (2031) | ~10,1% |
| Emergen Research | 13,13 MM USD | 20,70 MM USD (2035) | 5,2% |
| Persistence Market Research | 11,4 / 7,9 MM USD | — | **se contradice a sí misma** |
| Straits Research | 9,73 MM USD | 16,98 MM USD (2034) | 7,2% |
| Market Reports World | **7,58 MM USD** | — | 10,4% |

★ **DISPERSIÓN DE 3,68x EN UN MISMO AÑO BASE (27,9 contra 7,58). Es la MAYOR que esta KB y la flota
han registrado** — media 73 midió 1,45x en RegTech y lo llamó inaceptable. **Dos casas se contradicen
dentro de su propia publicación.** Las CAGR van de **5,2% a 10,4%**, casi el doble, así que
**componer la equivocada domina el error igual que en media 73.**

**LA CAUTELA QUE DECIDE SI SE USA O NO, Y ES LA DE SIEMPRE EN ESTA KB (regla retail 8/10/23, SÉPTIMA
confirmación): ninguna de estas cifras es una cifra de SOFTWARE.** Todas dimensionan el **servicio de
volar pacientes** — aeronaves, tripulaciones, horas de vuelo. **No existe dimensionamiento del
software de gestión de traslado sanitario, de aptitud para volar, ni de garantía de pago. No se
rellenó el hueco: se declara.**

**Si el cliente pide dimensión, se mide SU universo, no el mercado:** traslados/año x corredores x
ciclos de disputa; y para el lado estadounidense, **número de remisiones al HHS obligatorias al año x
número de disputas IDR presentables** — que es la cifra que la bajada de tasa del 2026-06-11 mueve
(§252), si se confirma.

**Única señal de precio localizada, y es del lado del paciente:** los hospitales extranjeros exigen
pago por adelantado **«a veces de diez mil dólares o más»** o una garantía de pago de una aseguradora
que conozcan. **No es un precio de software; es la medida del dolor que el software alivia.**

## Opportunities by region

### North America

**Evidencia.** 52% planifica con AI, 2% reserva (Phocuswright 2026). **63% de adopción
biométrica, la más alta del mundo**, junto con la preocupación más fuerte por seguridad de
datos (IATA 2026). Las **reglas de visado disuaden al 43% de los viajeros** (IATA 2026).
*[sin verificar]* 45% de los asesores de viaje de NA usan herramientas AI frente a <15% de las
agencias a nivel global (agregador).

*Agregado el 2026-11-23:*
- **La misma casa publica 52% y 56%.** Phocuswright da 52% en los datos de su conferencia 2026
  y **56%** para viajeros activos de EE.UU. en el 1S-2026 (y 39% en el 2S-2025). No es
  contradicción: son ventanas y definiciones distintas. **Citar el rango y la fecha, nunca un
  número suelto** — un cliente que compare dos presentaciones nuestras con cifras distintas
  deja de creernos las dos.
- *[fuente única]* 54% de los viajeros de EE.UU. usa AI para planificar, pero **solo 22% de
  las organizaciones de destino ofrece planificación con AI**. Si se sostiene, es la brecha
  oferta-demanda más explotable de la región, y es el mismo patrón que LATAM ya resolvió por
  el lado de la compra estatal.

**Regulación.** No hay estatuto federal de AI; la obligación vinculante viene de las
legislaturas estatales: **cinco leyes estatales de AI vinculaban a empresas a agosto-2026**,
entre ellas la ley de modelos frontera de California y **TRAIGA en Texas**. Nada específico de
travel: aplica derecho de consumidor, privacidad y seguridad de datos. **Canadá** no tiene
estatuto de AI, pero su ley federal de privacidad y la **Ley 25 de Quebec** ya alcanzan a
cualquier sistema de AI que trate datos personales — que es exactamente lo que hace un flujo
de identidad del viajero. **México** no tiene ley general de AI; hay proyectos en trámite.
Canadá opera además con un marco de confianza y estándares. El **"AI AGENT Act"
del senador Warner, que cubre agentes de cara al consumidor, es un borrador de discusión, no
ley** — se registra así porque un ciclo anterior lo arrastró sin poder verificarlo.

**Oportunidades.**
1. **Servicing y disrupción, no booking.** Es el único lugar donde la brecha de confianza no
   bloquea: reacomodo por clima, recálculo de conexiones, gestión de interrupción. Receta en
   `compose/patterns.md` → Receta 3.
2. **Biometría + agente, con el dato quedándose en casa.** La adopción biométrica más alta
   del mundo convive con la mayor preocupación por datos: el stack self-hosted
   (`headwaymaps/headway`, `komoot/photon`) es un argumento comercial, no un detalle técnico.
3. **Equipar al asesor humano, no reemplazarlo.** Si NA concentra el uso de AI entre asesores,
   el producto es el copiloto del asesor: `borski/travel-hacking-toolkit` (MIT, 1029★) es el
   único activo open source serio de puntos, millas y award flights.
4. **Merchant of record como requisito de arquitectura.** El hito de Travelport funciona
   porque la aerolínea cobra. Cualquier diseño que asuma que el agente cobra choca con la
   postura de las aerolíneas.
5. **Identidad verificada sin pasivo de datos — la oportunidad que une las dos cifras de NA.**
   La región tiene a la vez la adopción biométrica más alta del mundo y la mayor preocupación
   por brechas de datos. No son públicos distintos: es el mismo viajero. El entregable que
   resuelve ambas es **verificar el documento en el dispositivo y no guardarlo**:
   [`AndyQ/NFCPassportReader`](https://github.com/AndyQ/NFCPassportReader) (MIT) para leer el
   chip, [`zkpassport/circuits`](https://github.com/zkpassport/circuits) (Apache-2.0) o
   [`rarimo/passport-zk-circuits`](https://github.com/rarimo/passport-zk-circuits) (MIT) para
   probar el atributo sin revelarlo. Con la Ley 25 de Quebec y las leyes estatales encima,
   "no almacenamos el documento" es defensa legal, no marketing. Receta en
   `compose/patterns.md` → Receta 7.

6. **La disrupción dejó de ser cortesía y pasó a ser obligación con reloj — y esta es la
   región donde eso ya ocurrió.** La regla de reembolso automático del US DOT (vigente desde
   el 2024-10-28 y en vigor durante 2026) fija umbrales operables por software: **3 h de
   retraso en doméstico, 6 h en internacional**, reembolso en **7 días hábiles** si se pagó
   con tarjeta y **20 días corridos** en otras formas de pago, y trata como cancelación el
   vuelo que cambia de número. En marzo de 2026 el DOT propuso sumar los **retrasos de 120
   minutos en pista** al mismo marco. Eso convierte la Receta 3 (servicing y disrupción) en
   un **motor de derechos con fecha de vencimiento**, no en un chatbot de contención: la
   pregunta del cliente deja de ser "¿qué le digo al pasajero?" y pasa a ser "¿cuánto le debo
   y desde cuándo corre el plazo?". **Dos cautelas medidas, no omitidas:** (a) la pausa de
   fiscalización para el caso "misma ruta, otro número de vuelo" figura con fin el
   2026-06-30 y **no se pudo confirmar desde este entorno** si caducó, se extendió o fue
   reemplazada — hay que verificarlo en el Federal Register antes de prometer cobertura de
   ese supuesto; (b) la regla de transparencia de cargos accesorios **fue anulada por el
   Quinto Circuito en pleno el 2026-02-03** y no forma parte de este marco. El cálculo se
   apoya en datos de referencia sin costo de licencia —
   [`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data)
   (Unlicense, dominio público) y
   [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) (MIT, husos
   horarios incluidos, que es lo que hace computable un umbral en horas) — **no** sobre
   OpenSky, cuyos términos de dato son no comerciales (ver `repos/foundations.md`). Receta en
   `compose/patterns.md` → Receta 10.


7. **El pago agentic ya ocurrió acá, y conviene saber exactamente qué ocurrió.** El hito es
   **Sabre + PayPal + Mindtrip**: reserva de vuelo dentro del chat, lanzada en 2026
   (*Mindtrip Flights*; la prensa difiere entre el anuncio de febrero/marzo y el lanzamiento
   del 6 de mayo — **citar "2026" y no un día**). Lo que importa no es que "un agente
   reservó": es **cómo se repartió**. Mindtrip conversa, **Sabre** pone inventario, ticketing
   y servicing, y **PayPal** cobra y verifica identidad. **El agente no es el merchant of
   record en ninguna parte del flujo** — es la confirmación comercial de la tendencia 2, y el
   argumento más fuerte que Globant tiene para decirle a un cliente que el entregable honesto
   no incluye cobrar. Se suma el movimiento de distribución: **Marriott integró Google AI Mode
   para reserva directa**, y Google declaró que **no es merchant of record**. North America es
   hoy la **única región con un flujo agentic de punta a punta en producción**, y la pieza que
   falta para construirlo es la capa de mandato, que no existe en abierto (`AP2 mandate
   implementation stars:>=20` → 0). Receta en `compose/patterns.md` → Receta 12.
**Agregado en la cuarta pasada del 2026-11-23 — visibilidad agentic: la región donde el
problema ya tiene dueño y presupuesto.**

- **Google puso en prueba viva la reserva hotelera agentic en EE.UU. en agosto de 2026**
  *[fuente secundaria, cobertura de conferencia]*. Es la región donde el canal agentic deja de
  ser hipótesis: si el motor reserva, **ser citado por el motor es ingreso, no marketing.**
- **El defecto está medido y es mecánico** *[estudio HotelRank 2026 vía prensa de
  hospitality]*: sobre 121.425 home pages de hotel en 7 países, **36,3% sin dato estructurado**,
  **mediana de score 0/100**, y **41,1% de los que emiten JSON-LD usan el tipo equivocado**
  (`Organization`/`LocalBusiness` en vez de `Hotel`/`LodgingBusiness`).
- **La competencia es de proveedor cerrado.** Las herramientas de "AI visibility" para hoteles
  que circulan en NA son productos comerciales. La capa open source equivalente existe y es
  permisiva (`elmohq/elmo` MIT, `yaojingang/GEORank` Apache-2.0), **pero no sabe de travel.**

**Oportunidad, dicha como entregable:** *remediación de schema a escala de portfolio*. No es un
proyecto de AI: es un pipeline que audita N propiedades con `extruct`, detecta el tipo
equivocado, corrige la plantilla del PMS una vez y **mide la variación de citas** con `elmo`.
Se vende con un número de línea de base el día uno —cosa que casi ningún proveedor hace— y es
defendible porque el 41,1% es un error reproducible, no una opinión.

⚠️ **Lo que no hay que prometer en NA:** que publicar `llms.txt` mueve la aguja. La evidencia
disponible dice lo contrario (ver `repos/foundations.md`), y un cliente de esta región
contrasta.

#### Plano terrestre — medido el 2026-11-23

**Evidencia.** North America es la región que **inventó el formato de datos de transporte que
usa todo el mundo** (GTFS, nacido en Portland con TriMet y Google) y **no tiene un solo
servidor MCP de transporte terrestre**. De los ocho medidos globalmente, siete son EMEA y uno
es APAC. Cero aquí.

- El ecosistema de infraestructura sí es norteamericano y es fuerte: `MobilityData` (Montreal)
  mantiene el validador canónico de GTFS (434★, Apache-2.0) y la Mobility Database (354★,
  Apache-2.0); `OneBusAway` (Seattle) es la suite de información al pasajero de grado operador
  (243★, Apache-2.0 por referencia). **La región exporta el estándar de datos y no consume la
  capa agentic que se podría construir encima.**
- Ferrocarril interurbano: no hay API oficial de Amtrak. Lo que existe son cuatro proyectos de
  reingeniería inversa, el mayor con **26 estrellas y sin licencia** (`mgwalker/amtrak-api`,
  sin push desde 2024-07). Uno de ellos se describe literalmente como *"reverse engineer
  amtrak API"*. **No hay base contractual limpia para un entregable de cliente.**
- `interline-io/transitland-lib`, la librería de procesamiento de datos de transporte más usada
  de la región, es **GPL-3.0 con opción comercial de pago** (ver `repos/foundations.md`). Un
  cliente que la adopte sin leer el archivo compra una obligación o una factura.

**Oportunidad:** *la capa agentic sobre el estándar que la región ya mantiene*. El trabajo
construible aquí no es un cliente ferroviario —no hay con qué— sino **un servidor MCP sobre
GTFS + GTFS-Realtime alimentado por la Mobility Database**, que es Apache-2.0 de punta a punta
y no toca un endpoint no autorizado. **Es el único camino del plano terrestre que es a la vez
permisivo, vivo y contractualmente limpio**, y hoy no lo ocupa nadie en esta región.

⚠️ **Lo que no hay que prometer en NA:** reserva o emisión de tren o bus. No existe open source
que lo haga en ninguna región del mundo, y aquí ni siquiera hay API oficial de la que colgarse.



#### Sexta pasada 2026-11-23 — adopción, regulación y el plano de emisiones

**Adopción.** Deloitte (outlook 2026) registra que el uso de IA generativa en
la planificación de viajes **se triplicó entre 2023 y 2025**, con millennials
al frente, mientras la compra y el contenido siguen sin estar conectados. Un
informe de marzo de 2026 difundido por Skift pone a las plataformas de IA
autónomas como las más usadas, con **64% de adopción entre quienes usan IA**, y
la cohorte boomer **duplicada al 27%**. Del lado de la oferta, Google pasó la
reserva agentic de hotel a **testeo en vivo en EE.UU. en agosto de 2026**.

**El techo, que conviene decirle al cliente.** Una encuesta del Oliver Wyman
Forum encontró que **sólo el 7%** de los consumidores dejaría que un asistente
de IA "se encargue de todo" y le notifique el resultado. La delegación total no
es el producto; la delegación con punto de control humano sí.

**Regulación.** El movimiento principal es federal: en **marzo de 2026** la
Casa Blanca publicó recomendaciones legislativas para un marco nacional de IA,
empujando hacia un estándar único en lugar del mosaico estatal. Para un
despliegue multiestado eso reduce fricción, pero todavía es recomendación, no
ley.

**Emisiones — la brecha regional.** Las búsquedas de esta pasada **no
encontraron un mandato federal estadounidense de reporte de emisiones de viaje
equivalente a CSRD**. La obligación que sí alcanza a las aerolíneas de la
región es **CORSIA**, vía ICAO, no vía Washington. Consecuencia práctica: en
Norteamérica el Scope 3 categoría 6 se reporta **por compromiso corporativo
voluntario o por exigencia de cliente/inversor**, no por ley de viajes — lo que
cambia a quién se le vende (sostenibilidad corporativa y finanzas, no
compliance).

⚠️ **Cifra que esta pasada rechaza:** circula un dato de "40% de los viajes de
placer de EE.UU. asistidos por IA" y un PIB de 43.000 M USD atribuido a WTTC,
publicado por un sitio de baja calidad. **No se pudo verificar contra fuente
primaria. No usar en material de cliente.**

#### Séptima pasada 2026-11-23 — plano de accesibilidad

**Regulación.** El US DOT publicó la *Wheelchair Rule* (Federal Register
2024-29731, 17-12-2024; vigente desde el 16-01-2025). La pausa de
cumplimiento sobre **cuatro** de sus disposiciones —incluida la presunción de
violación de la ACAA si se vende un vuelo que no puede llevar la silla del
pasajero, que es la que dispara reembolso— se **extendió del 31-12-2026 al
30-04-2027** (FR 2026-15835), mientras se tramita una *Wheelchair Rule II*.
A4A y varias aerolíneas litigan la regla. ⚠️ **Fuente secundaria:** el sitio
del DOT no resuelve desde esta sesión; verificar la fecha antes de usarla con
cliente.

Además, la ACAA ya exige desde hace una década que el sitio principal de una
aerolínea que vende a consumidores de EE.UU. cumpla **WCAG 2.0 AA** (14 CFR
382.43). *(Conocido; no re-verificado en esta sesión.)*

**Canadá.** *Accessible Transportation for Persons with Disabilities
Regulations* (SOR/2019-244, bajo la Canada Transportation Act), consolidación
vigente a 2026-03-17. La CTA identifica la **reserva** como punto de fricción;
**esta sesión no pudo confirmar qué exige el reglamento al canal de reserva
online.** Brecha escrita.

**Demanda.** Open Doors Organization / Harris Poll: viajeros con discapacidad
de EE.UU. gastan **~50.000 M USD/año** en viaje, **>100.000 M** con
acompañantes; el gasto en crucero pasó de 10,4 a 18,5 mil M entre 2020 y 2024.
Es la cifra citable de este plano (ver *Tamaño de mercado*).

**Oportunidad.** La pieza que la regla del DOT vuelve contable —"¿este vuelo
puede llevar **esta** silla?"— es un dato de **dimensiones de bodega y de la
silla**, no una casilla. Un agente de reserva que no pregunta y no verifica
vende el billete que la regla presume ilegal cuando la pausa termine. Receta 20
con el dato de aeronave de la segunda pasada.

*Agregado en la octava pasada del 2026-11-23 — plano de la reseña:*

**Regulación.** La **Consumer Review Rule de la FTC (16 CFR Part 465)** es la norma sobre
reseñas más dura de las cuatro regiones y la única de alcance federal en EE.UU. Prohíbe
crear, vender, comprar y **difundir** reseñas falsas "cuando la empresa supiera o debiera
haber sabido" que lo eran, y la FTC citó expresamente las **reseñas generadas por AI** como
caso cubierto, por representar a alguien que no existe. *[fuentes secundarias coincidentes]*
sanción civil de hasta **USD 53.088 por infracción**, y acciones que en 2026 ya invocan la
regla. El punto que importa para el diseño: **"difundir" alcanza a quien muestra la reseña,
no solo a quien la escribe.** Un agente de viaje que resume reseñas de terceros está
difundiendo.

**Oportunidad.** La más vendible de la región en este plano no es un detector: es **el
expediente**. Si la responsabilidad se activa por "debiera haber sabido", el entregable es la
**traza**: qué reseñas entraron al resumen, de qué ventana temporal, con qué volumen, y qué se
dejó afuera y por qué. `ScalaConsultants/ABSA` (Apache-2.0) sirve justamente porque **expone
pesos de atención por aspecto** — es decir, es auditable, no una caja negra. Receta 23.

#### Plano del equipaje — North America (2026-11-23)

**El artefacto que la regulación de esta región vuelve obligatorio: un reloj.** El reglamento de
reembolsos automáticos del DOT exige devolver **la tasa de equipaje facturado** si la pieza no se
entrega dentro de un plazo, contado desde la llegada del vuelo a la puerta, **una vez que el
pasajero presenta un Mishandled Baggage Report (MBR)**.

| Elemento | Valor | Confianza |
|----------|-------|-----------|
| Umbral doméstico | **12 horas** desde la llegada a la puerta | Coincidente en la guía de cumplimiento para pequeñas empresas del DOT y en cuatro fuentes secundarias |
| Umbral internacional | **15 a 30 horas** según la duración del vuelo | Igual |
| Disparador | El pasajero **presenta un MBR**; el reembolso es automático después | El propio DOT describe que el MBR puede presentarse en cualquier momento tras la no llegada |
| Alcance | **La tasa pagada por facturar**, no el contenido de la maleta | Coincidente |
| Cifra en disputa | Una fuente afirma un **umbral único de 6 horas** | **Atípica contra cinco fuentes. Se registra y no se afirma** |

> ⚠️ **`transportation.gov` y `www.federalregister.gov` no resuelven desde esta red.** Para
> confirmar el estado vigente del reglamento hay que habilitar esos dominios en la configuración
> de red de la sesión. Todo lo de arriba es **secundario coincidente**.

**El contexto regulatorio se movió en contra en 2026, y hay que decirlo completo:**

- El **Quinto Circuito anuló** el reglamento de divulgación de tarifas de 2024 el **3-feb-2026**,
  por motivos **procesales** — no porque la divulgación sea ilegal. El DOT volvió al estándar de
  2011 el **2-jul-2026**. Una futura reglamentación puede reabrirlo.
- El DOT **rescindió** la regla de compensación en efectivo por demoras y cancelaciones
  controlables en **sep-2025**. Es una norma **distinta** del reembolso de la tasa de equipaje y
  no parece afectarlo.
- *"Airline Refunds and Other Consumer Protections III"* está en etapa de propuesta y una fuente
  lo describe explícitamente como **reducción de carga regulatoria**. Sin resultado final.
- Un aviso del **5-dic-2025** pausó la aplicación de la regla de reembolso por cancelación para
  **renumeración de vuelo** hasta el **30-jun-2026**. Esa fecha ya pasó y **no se pudo determinar
  si se extendió o caducó**.

**Lectura para un engagement:** el reembolso de la tasa de equipaje es el elemento de esta familia
que **sobrevivió** a un año de desregulación, y es el único que depende de **una hora registrada**
en lugar de un juicio sobre si la demora era controlable. Un reloj es defendible; un juicio no.
Por eso es el que conviene construir.

**Adopción y players (2026):** Deloitte mide **25%** de viajeros estadounidenses usando IA
generativa para planificar, contra 15% en 2025 (encuesta de 4.003 personas). Phocuswright mide
**33%** usando plataformas tipo ChatGPT para investigar un viaje, **quintuplicado desde 2024**, y
**64%** de los usuarios de IA usan herramientas autónomas antes que las del proveedor. En la
conferencia Phocuswright 2026 expusieron United, Hilton, Airbnb, Priceline, Spotnana y Booking
Holdings; Google puso en prueba en vivo la reserva agentic de hotel en EE.UU. en **ago-2026**. La
Casa Blanca publicó en **mar-2026** recomendaciones legislativas para un marco federal único de IA.

**Oportunidad Globant en North America, este plano:** un **motor de reembolso de tasa de equipaje
con reloj auditable** — la Receta 26. Los insumos existen y son MIT: `jetway` emite y parsea el
BSM y abre el expediente AHL con marca temporal, y el reloj del DOT necesita exactamente dos
sellos de tiempo (llegada a puerta, entrega de la pieza) más el MBR. Es el mismo patrón que la
Receta 10 (motor de derechos del pasajero con reloj) aplicado al objeto físico, y se vende solo
con la cifra de SITA: **USD 260 por pieza**.


#### El plano del precio — North America (2026-11-23, décima pasada)

Es la región con la obligación **más literal** de todo este KB: no pide un informe ni un
formato de dato, pide **una frase exacta en la pantalla**.

| Elemento | Dato | Fuente |
| --- | --- | --- |
| Norma | NY General Business Law § 349-a, *Algorithmic Pricing Disclosure Act* | Múltiples firmas (Skadden, Duane Morris, Kelley Drye, WSGR) coincidentes |
| En vigor | 2025-11-10 | Anuncio de la NY AG (Letitia James), citado por Kelley Drye y Legal 500 |
| Qué exige | Divulgación clara y visible: **«THIS PRICE WAS SET BY AN ALGORITHM USING YOUR PERSONAL DATA»** | § 349-a subd. 2, citada textualmente por Kelley Drye y jdsupra |
| Disparador | Precio fijado por algoritmo **usando dato personal del consumidor** | § 349-a |
| Sanción | Hasta **USD 1.000 por violación**, aplica la AG | Skadden, Duane Morris |
| Exentos | Aseguradoras e instituciones financieras reguladas | Mondaq, Skadden |
| Litigio | La National Retail Federation perdió en primera instancia (SDNY); apelación **argumentada el 2026-10-19** en el Segundo Circuito, **sin fallo localizado** | Duane Morris, Lexology |
| Lo que viene | *One Fair Price Act* (S.8623B / A.9349B), aprobada por la legislatura en **junio de 2026**: **prohíbe** el precio personalizado por historial de compra, navegación, ubicación en tiempo real, ingreso o tamaño de hogar inferido. **Pendiente de firma del gobernador, plazo 2026-12-31** | WSGR, nysenate.gov (vía buscador) |

**La pregunta travel que la cobertura general no hace, y su respuesta honesta.** § 349-a es
ley **estatal**. La Airline Deregulation Act (49 U.S.C. § 41713) impide a los estados legislar
sobre «prices, routes or services» de una aerolínea; en *Morales* la Corte Suprema anuló el uso
de estatutos estatales de consumo para vigilar la publicidad de tarifas; y el propio DOT, en su
propuesta de julio de 2026 sobre publicidad de tarifas, afirma que «States are already preempted
from regulating in this area by the Airline Deregulation Act, 49 U.S.C. 41713».

> **Esto es una INFERENCIA de esta sesión, no un fallo.** Ninguna fuente que alcancé aplica la
> preemption de la ADA a § 349-a en particular. Lo que se puede afirmar: hotel, alquiler de auto,
> OTA, tours y actividades caen de lleno en el alcance; **la tarifa aérea es territorio disputado**.
> La consecuencia de arquitectura es la parte sólida, y no depende de quién gane: **el interruptor
> de divulgación es por línea de producto, no por estado.** Un motor único que sirve hotel y vuelo
> necesita las dos ramas y el registro de cuál disparó. Receta 29.

**El vector contrario, en la misma región y el mismo año.** Mientras Nueva York aprieta, el
federal afloja: el DOT propuso en julio de 2026 *Enhancing Flexibility of Air Fare Price
Advertising* y restauró las reglas de divulgación de cargos auxiliares previas a 2024. North
America es la única región donde el eje regulatorio **apunta en dos direcciones a la vez**, y la
dirección depende de si el producto es un vuelo o una habitación.

**La presión no regulatoria, que llegó antes que la norma.** El Congreso envió cartas a **ocho
aerolíneas** pidiendo explicación de sus sistemas de precios (plazo reportado: 2026-08-25); un
subcomité del Senado (Judiciary, Crime and Counterterrorism) hizo su **primera audiencia dedicada
a *surveillance pricing* el 2026-08-04**; los senadores Gallego, Warner y Blumenthal escribieron a
Delta por su acuerdo con Fetcherr. Delta negó formalmente: «no fare product Delta has ever used,
is testing or plans to use that targets customers with individualized prices based on personal
data». **Las fechas de esta secuencia varían entre fuentes** (hay reportes que ubican la carta en
2025) y van marcadas como tales.

**Oportunidad Globant en North America, este plano:** el **interruptor de divulgación por producto
con registro de decisión** (Receta 29). No es un modelo de precios: es la pieza de gobierno que una
cadena hotelera o una OTA con tráfico de Nueva York necesita para responder «por qué este precio»
sin apagar su motor. El diferenciador es que se puede auditar hacia atrás: qué rama disparó, con
qué entradas, con qué versión de biblioteca. Y la variante defensiva —**precio desde capacidad y no
desde la persona** (Receta 28)— es la única que contesta la pregunta del regulador de forma
estructural en lugar de documental.


#### Comprobante fiscal — la región sin mandato, y por eso con la oportunidad invertida (undécima pasada, 2026-11-23)

**Evidencia.** **EE. UU. no tiene mandato federal de facturación electrónica B2B** y, según
cobertura de compliance actualizada a septiembre de 2026, **tampoco hay propuesta en trámite**. La
red **DBNAlliance** es un marco de intercambio **voluntario**, alineado a Peppol, presentado como
la contraparte norteamericana de la red europea; tuvo su primera conferencia en Nueva York en abril
de 2026 (las fuentes discrepan entre el 1 y el 22 de abril). La adopción sigue siendo limitada: la
mayor parte de la facturación B2B de EE. UU. es papel, PDF o EDI. La excepción es la compra
pública: las agencias federales facturan electrónicamente desde 2015, sobre todo por la Invoice
Processing Platform del Tesoro.

**La medición que lo confirma del lado del código:** la familia de doce servidores MCP por
jurisdicción **no tiene uno de EE. UU.**, y `dbnalliance` como búsqueda de repos devuelve **un solo
resultado**, de 2023, sin licencia y sin biblioteca. **No es un hueco de la familia: es la forma
correcta del mercado de EE. UU. en este plano.**

**La oportunidad, y acá está invertida respecto de las otras tres regiones.** En EMEA, APAC y LATAM
el trabajo es *cumplir un mandato*. En North America no hay mandato, así que el argumento no puede
ser compliance. Lo que sí hay es **un cliente norteamericano cuyos empleados viajan a jurisdicciones
que sí obligan**: una empresa de EE. UU. que manda gente a Bélgica, Polonia, Francia, India,
Singapur, Brasil o México **recibe facturas bajo seis regímenes distintos y no tiene mandato propio
que la haya obligado a construir la capacidad de leerlas**. Ése es el engagement: no emitir, sino
**recibir, validar y conciliar comprobantes extranjeros** contra el programa de viaje, con
`mustangproject` y `phive-rules` (los dos Apache-2.0) como motor de validación multi-jurisdicción y
la **Receta 33** como forma — y la Receta 31 como cura, porque toda estadía que llegó
como recibo es una regla de reserva para la próxima vez.

**El segundo ángulo, específico de la región.** El mismo cliente tiene un problema de IVA
extranjero recuperable que hoy no recupera por falta del dato en origen — y la pieza que lo arregla
es el adaptador de identidad fiscal en la reserva (Receta 31), no un motor fiscal.

**Gap declarado de la región:** no se localizó ninguna regulación de EE. UU. ni de Canadá que
obligue a un hotel o a una aerolínea a emitir un comprobante estructurado. **La ausencia está
medida, no asumida.**

**El plano del seguro en North America (2026-11-28, duodécima pasada): la región regula *quién
puede hablar*.**

**La norma, fechada.** El **NAIC Travel Insurance Model Act #632** fue adoptado en diciembre de 2018
y, según la propia NAIC, **38 estados lo tienen promulgado a abril de 2026**. La arquitectura
relevante para un agente es la figura del ***limited lines travel insurance producer***, con el
minorista de viaje **exento de licencia únicamente si se limita a «ofrecer y diseminar»** productos
en nombre de ese productor licenciado. (Las cifras de adopción varían según la fuente y la versión
del modelo que se mida: hay reportes de prensa sectorial de 46 estados para la parte de licencia de
agentes de viaje y de «todos menos 19» sin especificar versión. **La cifra de la NAIC es la que esta
KB usa.**)

**Por qué eso convierte al agente en un problema de alcance y no de producto.** La exención del
minorista se sostiene sobre un verbo estrecho: *ofrecer y diseminar*. Un asistente que **compara**
dos pólizas o **recomienda** un límite deja de estar describiendo un producto y pasa a realizar
*solicitation*. El estatuto de Florida enumera seis actividades que exigen licencia, entre ellas
**recomendar** y **comparar o interpretar coberturas** *(fuente secundaria: blog de un proveedor de
agentes de voz citando el estatuto — **[sin verificar]** contra el texto estatutario, y es la pieza
más citable del plano: confirmarla antes de usarla con un cliente)*. **La licencia se adhiere al
acto, no a la herramienta.**

**Lo que sí se mueve en producto en la región.** **Medavie Blue Cross (Canadá)** incorporó un
beneficio de demora **automático** para miembros de planes grupales, sobre la plataforma de Blink
Parametric, que monitorea el estado del vuelo y dispara el beneficio al cruzar el umbral **sin que
se radique reclamo**.

**La oportunidad, y es la inversa de la del comprobante.** Acá el entregable **es la restricción**.
A un cliente norteamericano no se le vende «un agente que vende seguro»: se le vende el
**gobernador de verbos** más el **registro auditable de la negativa** —la **Receta 34**, con el enum
de verbos restringido a `describir | ninguno` por configuración de tool y no por prompt (**Receta
35**, paso 3)—. Es un entregable chico, defendible ante el área legal del cliente, y es lo único del
plano que **no requiere habilitación para construirlo**: documentar una negativa no es distribuir un
seguro.

**El segundo ángulo de la región.** El viajero corporativo norteamericano ya tiene seguro de viaje
**en la tarjeta de crédito corporativa** y no lo usa. `tourclaim/tourclaim-cli` (MIT, creado
2026-10-04) existe exactamente para eso y deja la adjudicación en el administrador del beneficio de
la tarjeta — ⚠️ en *review mode* desde octubre de 2026 **crea reclamos sintéticos**, así que es base
de arquitectura, no proveedor en producción.

**Gaps declarados de la región:** no se localizó **ninguna norma federal de EE. UU. ni de Canadá
sobre AI en distribución de seguros**; las recomendaciones de marco federal de AI de marzo de 2026
no son específicas de seguros. Tampoco se localizó material sobre seguro de viaje en **México**
desde la óptica del regulador (CNSF) en esta pasada. **Las ausencias están medidas, no asumidas.**


#### Plano de la unidad regulada — North America (2026-11-28)

**El hecho:** Nueva York es la jurisdicción con la obligación **más antigua y más dura** del plano,
y la que demuestra que la dureza regulatoria **no produce** herramientas abiertas. La **Local Law
18 de 2022**, sancionada el **2022-01-09**, agregó los capítulos 31 y 32 al título 26 del
Administrative Code y la administra la **Mayor's Office of Special Enforcement (OSE)**. Desde el
**2023-09-05** las plataformas **no pueden procesar reservas de listados no registrados**: no es una
multa, es un bloqueo en el flujo de pago, el mecanismo de cumplimiento más fuerte visto en los trece
planos de esta KB.

**Alcance:** las estadías de **menos de 30 días** requieren registro, el anfitrión **debe estar
físicamente presente** y hay tope de **dos huéspedes**. Las de **30 días o más quedan fuera** de la
ley — y esa frontera de 30 días es exactamente el tipo de regla que un agente de reserva debe
conocer antes de ofertar.

**El dato de escala, y es el argumento comercial:** la OSE reportó **~3.000 registros activos** en
su informe del **2025-09-03**. Una fuente secundaria (blog del sector, **no verificada contra la
OSE**) menciona **3.522 anfitriones aprobados a junio de 2026** y que **los registros de cuatro años
empiezan a renovarse en octubre de 2026**. Las cifras de tasa (~US$ 145) y multas (US$ 100 a 5.000)
**varían entre fuentes**: confirmar con la OSE antes de usarlas en una propuesta.

**La oportunidad, y es de producto no de compliance:** en NA **no se vende «cumplir con la LL18»** —
el registro lo hace el anfitrión ante la ciudad y eso no es software. Lo que se vende es **el
bloqueo evitado**: una plataforma, un property manager o un agente de reserva que opere en Nueva
York necesita saber, **antes de confirmar**, si el listado puede cobrarse. Eso es un *gate* de
pre-reserva sobre `evidence` de VRP, y hoy **nadie lo tiene en abierto**.

**Lo que NO se examinó, declarado como brecha de cobertura y no como ausencia de regulación:**
California, Hawái, Nueva Orleans y el resto de los regímenes municipales de EE. UU.; Quebec (CITQ)
y el registro de Columbia Británica en Canadá. Son regímenes reales y no se midieron en esta pasada.

**El contexto de AI de la región, para no mezclar planos:** la Casa Blanca publicó en **marzo de
2026** recomendaciones legislativas para un marco federal de AI, que **seguía siendo una propuesta**
en las fuentes consultadas. No hay regulación federal de AI aplicable a este plano: **la obligación
que muerde en NA es municipal y es de alojamiento, no de AI**.

#### Plano de la tripulación — North America (2026-11-29, decimocuarta pasada)

**La región con DOS regímenes, y es la única.** Un operador que vuela a los dos lados de la frontera
responde a reglas distintas con estructuras distintas:

- **Estados Unidos: 14 CFR Part 117** (FAA), límites de vuelo, servicio y descanso para
  tripulaciones de vuelo, principalmente en operaciones de pasajeros Part 121. Tablas A, B y C.
  Edición anual del **1-ene-2026** publicada en **XML** por GovInfo, más el **eCFR con recursos de
  API** para contenido puntual en el tiempo.
- **Canadá: CARs (SOR/96-433) art. 700.28**, máximo período de servicio de vuelo, con tablas **por
  duración media de vuelo** (bandas de menos de 30 minutos y de 50 minutos o más); art. **700.60**
  para tripulación aumentada con instalación de descanso; máximos propios para **reserva y
  standby** (se aplica el más corto entre el de reserva y el de 700.28); y la facultad del
  **comandante** de **reducir** el período de servicio ante circunstancias imprevistas, notificando
  al operador al final del servicio. Guía: **AC 700-047, Issue 05 (2024)**.
- **La diferencia que importa para arquitectura:** Canadá permite **sustituir los límites
  prescriptivos por un FRMS formal**, y los operadores de la subparte 705 además deben gestionar la
  fatiga dentro de su SMS. Estados Unidos es el régimen prescriptivo puro de referencia.

**La oportunidad.** La ley está en XML oficial con API **y** `FAR 117 flight duty` devuelve **0
repositorios**. Es el contraste más limpio del plano: máxima disponibilidad de insumo auténtico,
cero implementación abierta que lo nombre. El entregable de NA es el **evaluador bi-régimen**: una
misma asignación evaluada contra Part 117 y contra 700.28, devolviendo la cita del artículo y la
tabla aplicable, más el camino FRMS como alternativa declarada para el lado canadiense.

**Lo que no hay que vender aquí:** regulación de IA para rostering. **No existe ninguna norma de la
FAA ni de Transport Canada que regule el uso de IA en programación de tripulación.** Lo que hay es
literatura de congreso de 2026 que propone adaptar el marco FRMS a riesgos de IA, y material de
proveedor. Se vende el límite de fatiga vigente y la trazabilidad, **no** un cumplimiento de IA
inexistente.



#### Custodia del dinero anticipado — North America (2026-11-29, decimoquinta pasada)

**La asimetría estructural: Estados Unidos no tiene esquema federal de protección de insolvencia
de viaje.** Ninguno. Lo que hay son estatutos estatales de *seller of travel*, y la obligación se
descarga con un **banco o una fianza**, no con software.

| Jurisdicción | Mecanismo | Detalle medido | Forma de software |
|---|---|---|---|
| **California** | Fideicomiso **o** fianza + Travel Consumer Restitution Fund (TCRF) | Cuenta separada de la operativa, sólo para fondos de consumidor y pago a proveedores. Registro ~US$100 por local. | El TCRF es el **único fondo de restitución** de EE. UU. en este plano |
| **Florida** | Fianza **o** fondo estatal | Registro ante FDACS; fianza de US$10.000–50.000 **o** participación en el Florida Travel Promotion Consumer Protection Trust Fund. ~US$300/año. Agentes independientes bajo exención de *host* ~US$50/año, **pero no pueden cobrar honorarios** | Clasificación de rol del agente |
| **Hawái** | Fideicomiso | Cuenta de cliente en institución asegurada **físicamente ubicada en Hawái** | Restricción de *data residency* y de proveedor bancario |
| **Washington** | Prueba de responsabilidad financiera | Se activa si se retienen fondos del cliente **más de cinco días hábiles** | **Un reloj.** Ver Receta 45 |
| **Iowa** | Registro | Aparece en varias listas; no verificado | — |
| **Ontario (TICO)** | Registro + depósito + fondo | Travel Industry Act 2002. Depósito de garantía CA$10.000; tasa de solicitud CA$3.000 casa central, CA$800 sucursal. Compensación hasta ~CA$5.000 por persona (fuente secundaria) | Cálculo de elegibilidad |
| **Quebec (OPC/FICAV)** | Fideicomiso + fianza + fondo | Cuenta de fideicomiso **y** fianza individual **proporcional a la facturación** | La fianza proporcional sí es un cálculo |

**La oportunidad real, y es de software:** Washington y Quebec son las dos únicas piezas de
North America que se descargan con una **computación** y no sólo con capital — el reloj de cinco
días hábiles y la fianza proporcional a facturación. Son los dos entregables vendibles del plano
en la región. Todo lo demás es abrir una cuenta bancaria.

**La trampa del agente, específica de la región:** la exención de *host agency* de Florida permite
operar bajo el registro del host **pero prohíbe cobrar honorarios**. Un agente de IA que agregue
un *service fee* a una reserva puede sacar a su operador humano de la exención bajo la que
trabaja. Es una regla de negocio que hoy no está en ningún motor.

**Advertencia de fuentes, obligatoria antes de cotizar:** todas las cifras de esta sección vienen
de **guías de proveedores y blogs de host agencies**, no del texto de las agencias. No leímos el
AG de California, FDACS, el DCCA de Hawái, el DOL de Washington, ni TICO ni la OPC directamente.
Los montos de fianza y las tasas cambian. **Verificar en la agencia antes de configurar nada.**

*Agregado el 2026-11-30 — decimosexta pasada, plano del deber de cuidado:*
- **El régimen más difuso de las cuatro regiones, y por eso el que más depende de la prueba.** No
  hay estatuto federal de deber de cuidado en viaje: la obligación se arma con el **deber general
  de OSHA**, el seguro de accidentes de trabajo y la responsabilidad civil por negligencia. **No
  hay un texto que decir al cliente «esto es lo que hay que cumplir»** — hay que construir el
  argumento de diligencia. Consecuencia directa de venta: **el expediente auditable vale más en
  North America que en ninguna otra región**, porque es lo único que prueba pasos razonables.
- **Código disponible y colocado:** [`exxamalte/python-georss-nrcan-earthquakes-client`](https://github.com/exxamalte/python-georss-nrcan-earthquakes-client)
  (Apache-2.0, sismos de Natural Resources Canada) es el miembro NA de la familia de feeds
  oficiales.
- **⚠️ El avisor estatal de EE.UU. no es adoptable:**
  [`Aureum01/StateGovTravelAdvisory`](https://github.com/Aureum01/StateGovTravelAdvisory) (1★,
  push 2025-09-09) expone los avisos del Departamento de Estado en forma legible por máquina **pero
  no tiene licencia**. El dato de origen es público: consumirlo directo, no heredar el repo.
- **Contexto de adopción que ya estaba y ahora se cruza con este plano:** *[contenido de proveedor]*
  Deloitte reporta que el uso de AI generativa en planificación de viaje **se triplicó entre 2023 y
  2025**; Oliver Wyman (abr-2026) aporta el contrapeso: **sólo 7% dejaría que un asistente de AI
  resuelva todo** y le notifique. Para el plano del deber de cuidado el contrapeso es la cifra
  útil: **la delegación total no es el producto; el respaldo verificable sí.**
- **Regulación de AI, sin novedad para este plano:** el empuje federal de 2026 (recomendaciones
  legislativas para un marco nacional, mar-2026) no toca deber de cuidado. Se registra para que
  nadie lo cite como si lo hiciera.


#### Liquidación interlineal — North America es la única región con infraestructura propia, y la única donde las órdenes ya liquidan (2026-11-30)

Decimoséptima pasada. North America **no usa la infraestructura global: tiene la suya, en paralelo**,
y es el hecho regional más fuerte de este plano.

- **Dos cámaras, no una.** El sistema SIS de IATA interopera con **dos** cámaras de compensación:
  la **ICH** (IATA Clearing House) y la **ACH** (*Airlines Clearing House*, estadounidense). El
  resto del mundo tiene una.
- **ARC no es el BSP, y la diferencia es de alcance y de función.** **ARC** (*Airlines Reporting
  Corporation*) opera **exclusivamente en Estados Unidos**; el **BSP** de IATA opera en los mercados
  de fuera de EE. UU. Y ARC hace **más**: **acredita** agencias **y** liquida, mientras el BSP es
  principalmente un mecanismo de liquidación. Una sola organización verifica a la agencia, gestiona
  el reporte y mueve los fondos.
- **La oportunidad con fecha: ARC ya liquida con órdenes.** ARC lanzó **ARC Connex Orders el 27 de
  enero de 2026** para transacciones en efectivo y lo **extendió a tarjetas de pago en octubre de
  2026**, soportando **tanto GDS EDIFACT como NDC**. En 2026 además agrega reporte de **ancillaries**
  y de modelos **LCC**. **Es el único lugar del mundo donde la liquidación basada en órdenes está en
  producción para ventas de agencia** — todo lo demás es piloto. Un engagement de retailing moderno
  en NA tiene un sistema real contra el que integrar; en EMEA todavía no.
- **El reloj de ARC, y conecta con el plano de custodia.** ARC debita de la cuenta bancaria de la
  agencia **no antes del quinto día calendario** posterior al cierre del período de reporte.
  Compárese con el umbral que la pasada 15 encontró en el estado de Washington (**cinco días
  hábiles** reteniendo fondos del cliente dispara responsabilidad financiera): **son dos relojes de
  cinco días, uno calendario y otro hábil, y no son el mismo reloj.** Un diseño de tesorería que
  los confunda queda corto o largo según el mes.
- **México es el segundo país del mundo en FlexiPay, después de EE. UU.** (ver LATAM) — o sea que
  el producto de facturación en tiempo real de IATA se probó primero acá.
- **Dónde vende Globant.** El *bridge* entre *order items* y los registros heredados de billete/EMD.
  Las fuentes del plano coinciden en que muchas aerolíneas necesitarán puentes entre órdenes y
  billetes/EMD **durante toda la transición**, y la transición se estima en **3 a 7 años y 50–100
  millones de USD por aerolínea**. Ese puente es trabajo de integración, no de producto, y **no
  tiene open source** (ver `repos/foundations.md`).
- **Conflicto de fuentes registrado y no resuelto:** sobre la **propiedad de ARC**, Wikipedia la
  describe como empresa **propiedad de aerolíneas** y otra fuente como empresa **privada**. No se
  resolvió. También: *Ticket Resolution Service* de ARC se cita como ventaja práctica frente al BSP,
  donde el agente discute las notas de débito directamente con la aerolínea — **es fuente
  secundaria**, no documento de ARC.
#### Crucero y pasajero marítimo — la región sin mandato de formato y con un puntaje público, y por eso la oportunidad es servicing (2026-12-01, decimoctava pasada)

**Lo que la regula.** El *Vessel Sanitation Program* del CDC cubre buques con **13 o más
pasajeros** en itinerarios extranjeros que toquen puerto de EE.UU., con **dos inspecciones
anuales sin aviso**; el puntaje arranca en 100 y **86 o más aprueba**, y **los puntajes son
públicos**. Un buque que pasa un período largo fuera de EE.UU. puede saltear una inspección
semestral y la recibe al volver. El CDC contó **23 brotes a bordo en todo 2025**; en 2026, un
brote del *Caribbean Princess* alcanzó el umbral de reporte del **3%** el **2026-05-07**, y
cuatro brotes se atribuyeron a un solo buque, el *National Geographic Sea Bird* de Lindblad, que
navega Alaska en verano. Alaska recibió **más de 1,7 millones** de pasajeros de crucero en 2025.
*(Fuentes secundarias: prensa de viajes y agregadores. cdc.gov no se consultó desde esta sesión.)*

**La discrepancia que hay que evitar citar.** Los conteos de buques con puntaje perfecto en 2026
**no coinciden entre fuentes**: una dice **45** y otra **39**. No es citable ninguna de las dos.
Si el histórico de puntajes va a sostener un producto, se arma **del VSP mismo**.

**El hueco informado, dicho explícitamente:** se buscó regulación de **capacidad** —topes de
pasajeros, cupos de puerto, límites de volumen en Alaska y el Caribe— y **no se encontró
ninguna fuente autoritativa**. No es que no exista: es que esta búsqueda no la ubicó, y el
silencio no debe leerse como cobertura. Es el hueco a cerrar en el próximo pase del plano.

**La oportunidad, y es la inversa de EMEA.** North America **no impone un formato de dato** que
haya que cumplir; expone un **puntaje público que el mercado lee**. Eso mueve el trabajo de
*cumplimiento* a *servicing*: anticipar el hallazgo antes del inspector con el histórico público
propio y de la competencia. Es la cuarta vez en esta KB que NA aparece como la región donde la
oportunidad es el servicio y no el mandato (ver el plano del comprobante fiscal, 2026-11-23).

**Los players de la región en el plano:** las tres casas con sede en EE.UU. —Carnival, Royal
Caribbean y Norwegian— concentran la flota que toca puerto estadounidense, y la FCCA es la que
negoció a la baja el derecho mexicano (ver LATAM). En el lado tecnológico del plano **no hay un
proveedor de cumplimiento marítimo abierto**: `EU ETS maritime emissions` = 3 repos en el mundo.


#### Mercancía peligrosa en cabina — North America: el regulador publica números, y el número que nadie cruza es "retirado del mercado" (2026-12-01, decimonovena pasada)

**Grado de fuente: SECUNDARIO.** `icao.int` y `iata.org` dan `ENOTFOUND` en este entorno por
política de red, igual que `fmcsa.dot.gov` en la decimonovena pasada de automotive y
`eur-lex.europa.eu` en la decimotercera de esta KB. **No se leyó ningún texto primario en esta
pasada.** Las páginas PackSafe de la FAA aparecen como la fuente más autorizada que ubicaron las
búsquedas, pero **se citan a través de resultados de búsqueda, no de una lectura directa**.

**El diseño regulatorio de la región es un cuadro de umbrales**, y es el más fácil de implementar
de las cuatro regiones:

| Umbral | Regla reportada (FAA PackSafe) |
|---|---|
| Repuestos (incl. power banks) | **Sólo equipaje de mano.** No pueden despacharse. |
| ≤ 100 Wh | Permitido sin aprobación de la aerolínea |
| 101–160 Wh | **Aprobación de la aerolínea** y **máximo 2 repuestos por persona** |
| > 160 Wh | **No permitido** en equipaje de pasajeros |
| Dañada o retirada del mercado (*recalled*) | **Prohibida** salvo que la batería se haya removido o neutralizado |

**Lo que no cierra, y se imprime en vez de resolverse.** Las fuentes **se contradicen** sobre si
existe un tope de cantidad por persona **por debajo** de 100 Wh: varias guías dicen que la FAA no
fija número para esa banda, otras describen un tope de dos. Las páginas de la FAA que aparecieron
en los resultados muestran el límite de dos repuestos **sólo** para la banda 101–160 Wh. No se
pudo confirmar el texto de `49 CFR 175.10`: una sola fuente secundaria cita `175.10(a)(18)` para
el límite de 100 Wh. **No se cita ninguna de las dos lecturas como única.**

**La capa que de verdad obliga es el transportista, y es más estricta que el regulador.** La FAA
advierte explícitamente que las aerolíneas pueden imponer límites de cantidad y de Wh más
estrictos *independientemente de la capacidad*. Reportado: **Southwest limita a un (1) power bank
por pasajero desde el 2026-04-20**, y exige que el banco en uso **quede a la vista** y no dentro
de un bolso. Ese dato es de fuente secundaria.

**La oportunidad de la región, y es un hueco medido, no una hipótesis.** De las cinco filas del
cuadro, **cuatro son aritmética** y la quinta —**"dañada o retirada del mercado"**— es la única
que exige un **hecho externo sobre el modelo y el lote** del dispositivo. Ninguna implementación
abierta ubicada cruza un padrón de *recalls* contra el dispositivo que lleva el pasajero: las
consultas `hazmat dangerous goods classification`, `UN 38.3 lithium battery` y
`lithium battery watt hour calculator` devolvieron **1, 1 y 0** repos, y los dos que existen son
de 0★ y **sin licencia**. Es el único plano de los diecinueve donde la obligación nombra un
**padrón de producto retirado** y North America es la región que tiene autoridad pública de
*recalls*. **Marcado como hipótesis a validar:** no se verificó en esta pasada si existe un feed
público y estable de *recalls* de baterías reutilizable en producto — eso es trabajo de la próxima
pasada, y venderlo antes de medirlo sería inventar la pieza que falta.

#### 🆕 Pase 20 (2026-12-02) — el plano del ancla de confianza: acá la credencial que funciona es DOMÉSTICA, y eso fija el límite del alcance

**El hecho regional, y es una frontera de producto, no un detalle técnico.** En North America la
credencial digital que está realmente en operación en aeropuertos es la **mDL** (licencia de
conducir móvil, ISO/IEC 18013-5) — y **sirve únicamente para vuelo doméstico**. Cifras de
despliegue *(fuente secundaria, ver el bloque de GRADO DE FUENTE)*: la TSA la acepta de
**~21–22 estados más Puerto Rico** y **17 carteras digitales**, con mDL presentadas en **271
aeropuertos en mayo de 2026** y **~46.000 transacciones ese mes**; **Utah va a dejar de ser
aceptada** y **West Virginia termina el 2027-05-04**. La aceptación depende además de que el
puesto tenga lector **CAT-2** y de que la licencia sea REAL ID o *Enhanced*.

**Lo que eso significa para un *engagement*.** La mitad del plano con ecosistema abierto rico y
permisivo (`auth0-lab/mdl` 91★ Apache-2.0, `spruceid/isomdl` 18★ MIT-o-Apache) **es la mitad que
no cruza una frontera**. En el momento en que el caso de uso pasa a internacional, el equipo cae
a la capa del pasaporte, **donde el ancla de confianza suma 8★**. Es la frontera más útil que
sale de este plano y hay que decirla en la primera reunión.

**El hueco propio de la región: no se localizó *master list* nacional publicada por EE. UU.** El
censo de ancla no encontró ningún artefacto estadounidense equivalente al ZIP del BSI alemán o a
la lista neerlandesa. El único artefacto localizado es **una solicitud FOIA en MuckRock pidiendo
al DHS la «CSCA Master List»** *(secundario)* — es decir, en EE. UU. el ancla aparece como
**objeto de una petición de transparencia**, no como descarga. **Las dos listas que cualquier
librería abierta sigue hoy son la alemana y la neerlandesa, no la estadounidense.**

**Oportunidad, acotada a lo que la medición aguanta.** Verificador de credencial **de doble
riel** para operadores norteamericanos: mDL por `auth0-lab/mdl` / `isomdl` para el tramo
doméstico, y chip ICAO por `gmrtd/gmrtd` (MIT) para el internacional, **con un único veredicto
normalizado y la procedencia del ancla registrada en cada decisión**. El diferenciador vendible
no es leer el chip —eso lo hace un repo de 869★ gratis— es **sostener el ancla y poder mostrar
contra qué CSCA, de qué fecha, se verificó cada pasaporte.** Ver `compose/patterns.md`,
Receta 60.
#### Añadido 2026-12-03 (pasada 21) — el tributo de pernoctación: la región con más autoridades del mundo y cero oferta abierta

**La cifra que ordena la región, y viene con su propia advertencia.** El State Tax Research
Institute, citado por Avalara, estima **~4.000 ± tributos de alojamiento de administración local
en ~30 estados**, y la propia fuente dice que **no es un conteo preciso**. Avalara añade dos
matices que cambian el problema de naturaleza: la administración local suele recaer en
**organismos de turismo y no en recaudadores**, y **el Comptroller de Texas ha declarado que no
existe un listado completo de tarifas locales de su propio estado**.

**No confundir tres cifras distintas que circulan juntas:** «miles de jurisdicciones únicas de
occupancy tax» (Avalara), **~4.000** tributos de alojamiento de administración local (STRI), y
**12.000+** jurisdicciones de sales and use tax (Avalara) — **esta última mide otra cosa** y no
sirve para dimensionar este plano.

**La oferta abierta, medida: tres repos y ninguno utilizable.**

| Repo | Licencia | ★ | Ficheros | Qué es |
|---|---|---|---|---|
| `Kenneth-Rakentine/30_Night_Occupancy_Tax_Calculator` | **ninguna** | 0★ | **3** | Elegibilidad de la exención de 30 noches parseando el folio |
| `csabasidor/occupancy_tax_payers_identifier` | **ninguna** | 1★ | — | **Del lado de la autoridad**: detectar alojadores no declarados |
| `AOP90/canton-lodging-tax-redesign` | **ninguna** | 0★ | **1** | — |

**Cero repos permisivos en la región con un orden de magnitud más autoridades que Alemania**, que
sí tiene un dataset de 351 localidades hecho por una empresa pequeña. **La oferta no sigue al
tamaño del problema** — es el hallazgo central del plano en esta región.

**Obligaciones con fecha, medidas.**

- **Hawái:** la **Act 96 (2025)** subió el transient accommodations tax estatal del **10,25 % al
  11 % el 2026-01-01**, con el excedente destinado a resiliencia climática. Afar calcula que, con
  el 3 % de alojamiento y el 4,712 % de general excise, el visitante paga **~18,7 %** en total.
  ⚠️ **La parte de cruceros está en disputa en las fuentes**: una reporta que un juez federal
  rechazó el grueso de las demandas de CLIA y otra que **bloqueó** la porción que grava la tarifa
  de crucero al 11 %. **No modelar el 11 % sobre crucero como vigente** sin leer la causa.
- **Toronto:** el MAT subió temporalmente a **8,5 % del 2025-06-01 al 2026-07-31** (By-law
  1259-2024) y **volvió al 6 % el 2026-08-01** para hoteles y alquileres de corto plazo. **El HST
  se paga sobre el MAT**, y la mora corre al **1,25 % mensual**. Varios medios vincularon la
  suba al Mundial 2026; **las páginas de la ciudad no dan ese motivo** y conviene no atribuirlo.
- **Facilitador de mercado:** los estados siguen nombrando a las plataformas en el texto legal.
  Casos reportados: Indiana obliga a los marketplaces de alquiler corto a recaudar; la definición
  ampliada de Illinois **rige desde el 2026-07-01** (boletín FY 2026-33 del DOR). Kansas
  **excluye** a quien facilita habitaciones de hotel pero **incluye** a quien facilita
  habitaciones que no son de hotel; California y Nevada **no** aplican sales tax al alojamiento de
  corto plazo. **La reserva directa en el sitio propio queda fuera de estas reglas**, lo que
  traslada la obligación al alojador.

**La consecuencia comercial de la región.** La tarifa que cambia a mitad de año y vuelve —Toronto
en 2026— es precisamente lo que una tabla codificada calcula mal en las dos direcciones: de menos
mientras sube y **de más** después de bajar. La receta 65 existe por esto: el detector de
obligación vencida y de **remisión en exceso** es una venta de auditoría con cifra, no de
preparación.

**Huecos declarados de la región.** No medí el formato de cable de ningún portal municipal
estadounidense ni canadiense; no busqué las tarifas estado por estado (las leyes de ingresos son
la fuente, no las guías); y las cifras de Toronto provienen de páginas de la ciudad actualizadas
en **agosto de 2026**, así que no puedo confirmar si algo cambió desde entonces.


#### Añadido 2026-12-03 (pasada 22) — el plano de la franja: la obligación está suspendida, y eso cambia qué se vende

**El hecho dado y fechado.** La FAA extendió el *waiver* del requisito de uso de franjas en
**DCA, JFK y LGA** (aviso **2026-12593**, *Federal Register* vol. 91 n.º 119, publicado
**2026-06-23**) por dos temporadas: **invierno 2026/27** (2026-10-25 → 2027-03-27) y **verano
2027** (2027-03-28 → 2027-10-30).

| Elemento | Medido | Consecuencia comercial |
|---|---|---|
| Umbral de base en JFK y LGA | **80 %** de uso por franja | Es la aritmética que un calculador computaría |
| Alivio concedido | Devolver **hasta el 10 %** de las franjas | **Hay una decisión que optimizar: *cuál* 10 %** |
| Destino de lo devuelto en JFK/LGA | **No se reasigna** | El objetivo declarado es **bajar volumen** en la región de NY |
| Alcance en DCA | **Estrecho**: sólo vuelos afectados por operaciones a/desde JFK o LGA | No es un aflojamiento general de DCA |
| Causa declarada | Escasez de controladores en el **TRACON N90** de Nueva York | La FAA **no espera resolverla antes de 2027** |

**La lectura que importa, y es contraintuitiva: en Norteamérica el producto de cumplimiento no tiene
comprador, porque la obligación está *waived*.** Lo que sí tiene comprador son dos cosas:

1. **La decisión de devolución.** Qué 10 % entregar es un problema de optimización con dinero real:
   maximizar conectividad e ingreso conservando la precedencia de las series que importan.
2. **El acantilado de octubre de 2027.** Cuando el alivio termina, el 80 % vuelve de golpe sobre
   carteras que llevarán dos temporadas gestionadas con holgura. **Eso es un proyecto de
   preparación con fecha**, y la fecha ya está publicada.

⚠️ **Cautelas, nombradas.** (a) La fecha límite de devolución reportada para invierno 2026/27 es
**2026-08-15** — **ya pasada** y **no confirmada contra el aviso**. (b) Una fuente (AGL News)
**sigue describiendo el waiver con fin en 2026-10-24**: refleja la extensión de 2025 y está
**desactualizada**. (c) **`federalregister.gov` y `govinfo.gov` no resuelven desde esta sesión**, de
modo que **el aviso no fue leído en forma primaria**; todo lo anterior es de fuente secundaria.

**Oferta abierta medida en la región: cero repositorios de franjas.** Los siete repos de
«optimización» hallados son trabajo de curso sin licencia, y **seis optimizan puertas, no franjas.**

#### Añadido 2026-12-03 (pasada 23) — el dato anticipado de carga: el deber es federal, el campo nuevo es dato personal y el open source tiene cero

**La obligación, fechada.** El **Enhanced Air Cargo Advance Screening (ACAS)** se amplió por una
**regla interina final publicada en el Federal Register el 2025-11-21**, que modifica **19 CFR
122.48b**. Pasó de pedir *qué va en la caja* a pedir **quién la recibe**:

| Tramo | Elementos (según el aviso y su cobertura secundaria) |
|---|---|
| Ya exigidos | Nombre y dirección de expedidor y consignatario, descripción de la mercancía, cantidad por bulto exterior mínimo, peso, número de guía aérea |
| **Nuevos obligatorios** | **Email del consignatario**, teléfono del consignatario, lugar de embalaje o de recogida |
| Condicionales | Contacto del expedidor, datos de cuenta de cliente, costo del envío, **direcciones IP y MAC**, número de guía máster, datos biográficos cuando el expedidor **no** es *Verified Known Consignor* |
| Opcionales | Origen del envío, valor declarado, código armonizado, tipo de transacción, tipo de manejo especial |

**El *Verified Known Consignor*** es la válvula de escape: un socio comercial verificado puede aportar
un código reconocido **en lugar de** la mayoría de los elementos ampliados. ⇒ **el incentivo
comercial no es declarar mejor, es calificar**; quien califica se ahorra el campo.

⚠️ **Fecha de exigibilidad: discrepan las fuentes y hay que decirlo.** Una guía de filers sitúa la
exigibilidad en **2027-05-01** citando el CSMS 69486540; una nota anterior describía un periodo de
cumplimiento hasta **2026-11-21**. **La de 2027-05-01 es la más reciente, no fue confirmada contra un
CSMS leído en primera fuente, y el aviso del Federal Register no pudo leerse** (ver límites de
sourcing). **Vender la regla como vigente desde 2025-11-21; no vender una fecha de enforcement.**

**La colisión, y la reconoce el regulador.** El FAQ del propio CBP trae una sección **«Privacy
Concerns»** que **nombra el GDPR** y admite que algunos elementos ampliados pueden entrar en
conflicto con leyes nacionales de protección de datos. Un comentario de operador en el expediente
sostiene que esas leyes **prohíben** recoger o conservar algunos de esos elementos y que los
requisitos para expedidores no verificados son una carga alta para transportistas que **no tienen
acceso a ese dato**. ⇒ **el problema no es técnico, es de base jurídica.**

**El estándar comercial, también fechado:** **ONE Record es, desde el 2026-01-01, el método preferente
de intercambio de datos de carga de IATA**, con adopción desigual. ⚠️ **«Preferente» no es
obligatorio** — es una práctica recomendada del sector, no una norma estatal; **no presentarlo como
mandato.** Fuente secundaria.

**Oferta abierta medida en la región: 0 repos** para ACAS. El único artefacto abierto del mundo que
menciona ACAS es un fixture de 14.910 B dentro de `riege/one-record-converter` **que no contiene ni la
cadena `ACAS` ni un solo campo de email** — justo el campo que la regla volvió obligatorio. **Ése es
el entregable de la región** (Receta 71).


#### Añadido 2026-12-03 (pasada 24) — tiempo compartido: la ley que protege es un plazo de días, y lo federal sigue en comisión

**Tamaño, de la fuente de la industria y con su exclusión declarada.** **ARDA, *2026 State of the
Vacation Timeshare Industry (United States)***: ~**432.780 transacciones** a un precio promedio de
**USD 24.740**, o sea **~USD 10,7 bn de volumen de ventas**, más **~USD 3,3 bn** de ingresos por alquiler
(2025). El propio informe **excluye** los resorts que venden principalmente productos fraccionales y
*private residence clubs* — citarlo con la exclusión, no como «el mercado de EE.UU.».

**Lo que de verdad protege al comprador hoy: la ventana de rescisión estatal.** Rango medido de **3 días
(Alabama)** a **15 (Alaska)**; **Florida 10**; **California 7** (Civil Code §1121). Las fuentes
secundarias **no coinciden estado por estado**, así que para un engagement hay que leer el estatuto del
estado y fechar la lectura.

**Lo federal: dos proyectos gemelos, los dos en comisión, ninguno es ley.**

| Proyecto | Promotores | Presentado | Estado medido |
|---|---|---|---|
| **S.3502** — Timeshare Transparency Act | Curtis (R-UT) y Schiff (D-CA) | 2025-12-16 | Leído dos veces y girado a **Commerce, Science & Transportation** |
| **H.R.9255** — Timeshare Transparency Act | Thompson (R-PA) y Castor (D-FL) | 2026-06-10 | Girado a **Energy & Commerce**; sin audiencia registrada |

Contenido de ambos: **derecho a cancelar sin penalidad durante 14 días** contados desde la fecha en que
se celebra el acuerdo, con la obligación de que el acuerdo lo diga; **un único documento itemizado** de
costos y opciones de salida; y **enforcement por la FTC** como acto desleal o engañoso bajo la FTC Act.
Según resúmenes secundarios **no crea acción privada**. ⚠️ **`www.congress.gov` no resuelve desde esta
sesión**, así que el texto **no se leyó en primario** y la acción más reciente registrada en la fuente
secundaria es de diciembre de 2025 para S.3502: **verificar el estado antes de cotizar**.

**El enforcement sí es real, y es contra el lado salida, no contra los vendedores.** FTC + estado de
Wisconsin, caso **Square One Development Group Inc. et al.**: el **2026-04-20** el tribunal otorgó
*summary judgment* contra el último demandado, **Christopher Carroll**, con **USD 95.243.688,50 de
reparación a consumidores** y **USD 45.485.702 de penalidades civiles** (~USD 140 m) y **prohibición
permanente** de publicitar, comercializar u ofrecer servicios de salida de tiempo compartido y de venta
engañosa puerta a puerta. La FTC alegó que la operación tomó **más de USD 90 m** de consumidores, en su
mayoría **adultos mayores**. ⚠️ El nombre «Consumer Law Protection» para el esquema aparece en
secundarias y **no pude confirmarlo en material de la propia FTC** — citar el caso por *Square One*.

**⚠️ Dato falso en circulación, corregido acá.** Páginas del sector de salida atribuyen a **«Florida HB
429 (2026)»** cambios en ejecución hipotecaria y reventa de tiempo compartido. **No existe.** La CS/HB
429 de 2026 es *Criteria for Determining Criminal Gang Membership* (**Chapter 2026-156**, aprobada
2026-06-16, vigente 2026-10-01). La HB 429 de tiempo compartido fue de **2024** (vigente 2024-07-01).
Lo vigente es el **Chapter 721** de los Estatutos de Florida, que exige acuerdo escrito de reventa
firmado por el consumidor antes de prestar el servicio y trata la ejecución consolidada como una sola
acción a efectos de tasas.

**Oportunidad, y es de cumplimiento más que de producto:** el reloj de rescisión multi-estado
(`compose/patterns.md` receta 76) y el documento itemizado único que ambos proyectos exigirían — que es
**el mismo artefacto** y conviene construirlo ahora, porque si alguno de los dos avanza se vuelve
obligatorio y si no avanza sigue siendo útil para defender una venta.

#### Compensación por disrupción — North America (2026-12-03, vigesimoquinta pasada)

**La región se mueve en dirección contraria a EMEA: aquí la obligación se está estrechando.**

**Estados Unidos — la distinción que los resúmenes borran.** No hay compensación en efectivo por
**demora**; sí la hay, obligatoria y computable, por **denegación de embarque**:

| Supuesto | Norma | Importe medido |
|---|---|---|
| Denegación de embarque involuntaria | 14 CFR 250.5 | **200 %** de la tarifa (tope **US$1.075**) o **400 %** (tope **US$2.150**), según el retraso de la reacomodación: 1–2 h doméstico / 1–4 h internacional el tramo bajo | 
| Cancelación o demora ≥3 h doméstica / ≥6 h internacional | 14 CFR 260 | **Reembolso automático** si el pasajero no acepta reacomodación ni voucher. Tarjeta: 7 días hábiles; otros medios: 20 días corridos |
| Demora (efectivo) | — | **Nada.** No existe obligación federal |

Los topes de US$1.075 / US$2.150 rigen **desde 2025-01-22**. Nótese la denominación: es un
**porcentaje de la tarifa con tope**, no un importe fijo.

**El cambio de 2026, y es una reclasificación, no un importe.** DOT publicó regla final el
**2026-09-03** creando la categoría **§511(b)**: **10 causas** de demora y cancelación salen del
cubo «controlado por la aerolínea». Efecto práctico: menos comidas y hoteles debidos en esos
supuestos. Vigencia **2026-10-19**, y dos fuentes posteriores dicen que se **postergó a
2027-02-01** tras un pedido de prórroga de Airlines for America. ⚠️ **No pude confirmar la nueva
fecha en fuente oficial de DOT; citar la vigencia como disputada.** Los derechos de reembolso
quedan **intactos** por esta regla.

**Canadá — la reforma lleva tres años anunciada y sigue sin texto final.** El marco vigente es el
APPR (SOR/2019-150), y sus importes son los únicos de la región con escalonado por tamaño de
transportista:

| Supuesto | Transportista grande | Transportista pequeño |
|---|---|---|
| Demora 3–6 h | CA$400 | CA$125 |
| Demora 6–9 h | CA$700 | CA$250 |
| Demora ≥9 h | CA$1.000 | CA$500 |
| Denegación de embarque | CA$900 / 1.800 / 2.400 según demora | ídem |

Plazos del APPR: aviso 14 días, **1 año** para reclamar, **30 días** de respuesta del transportista.

Pendiente y **no vigente**: enmiendas publicadas en Canada Gazette I (la CTA fecha la publicación
en **diciembre de 2025**; un estudio jurídico la fecha en **diciembre de 2024** — fuentes en
conflicto), que **eliminarían las tres categorías de disrupción**, estrecharían la excepción de
«circunstancias excepcionales» y subirían el máximo de sanción administrativa de **CA$25.000 a
CA$250.000**. El **Proyecto de ley C-31** fue presentado el **2026-05-02**. La CTA declara que
**no hay plazo** para la publicación final. **No vender nada de esto como derecho vigente.**

**El dato que define la oportunidad canadiense:** el atraso de reclamos de la CTA está en
**97.000 y creciendo**, y una de las opciones en estudio es que los transportistas contraten
**firmas de ADR acreditadas** para revisarlos.

**Las dos oportunidades de software de la región, y ninguna es una calculadora:**

1. **EEUU: clasificar, no calcular.** §511(b) publica una **taxonomía de 10 causas** — es decir,
   un conjunto de etiquetas canónico y oficial contra el cual entrenar y auditar un clasificador de
   causa de disrupción. Es el único artefacto regulatorio de las cuatro regiones que entrega un
   **conjunto de etiquetas** en lugar de una fórmula. El entregable es un clasificador trazable que
   explique por qué una demora cayó en un cubo y no en otro, porque de ese cubo depende la comida
   y el hotel.
2. **Canadá: triaje y derivación.** Con 97.000 expedientes y una reforma que apunta a ADR, el
   entregable es el **clasificador de admisibilidad y el enrutador** hacia la firma de ADR, con el
   escalonado por tamaño de transportista y los relojes del APPR como reglas de primera clase.
#### Añadido 2026-12-03 (pasada 26) — el plano del ruido: el cálculo está cerrado por norma, y el expediente está abierto

**El hecho que define la región: aquí no se compite con el cálculo.** La FAA exige **AEDT** para los
contornos de la Part 150, y según los propios estudios Part 150 consultados, **«la última versión
disponible»** del modelo. Un trabajo académico de validación describe **AEDT-R como el único modo
regulatorio aprobado**, con **ningún modelo de aeronave BADA 4 aprobado para uso regulatorio**.
Las entradas no estándar y las sustituciones de aeronave **requieren aprobación previa de la FAA**.
Y el memorando de cribado de la FAA identifica AEDT como **el modelo actualmente aprobado** para
ruido, consumo y emisiones en actuaciones sujetas a NEPA.

**Implementaciones abiertas del modelo de ruido de aeronave de origen estadounidense medidas:
CERO.** No es una laguna de mi búsqueda: es la consecuencia esperada de que la norma nombre un
ejecutable en vez de un método. **Controles negativos:** `faa/AEDT` y `openaedt/openaedt` **404 en
`ls-remote`** — la FAA no publica AEDT en GitHub.

**El marco de restricciones, y por qué el portal es doble.** La **14 CFR Part 161** gobierna el aviso
y la aprobación de restricciones de ruido y acceso, con subpartes separadas para aeronaves **Stage 2
y Stage 3**; para Stage 2 el aviso y el análisis deben publicarse **no menos de 180 días antes** de
la fecha de efecto. La **Orden 5190.6C de la FAA, capítulo 13 (fechada 2026-02-20)**, cubre las
restricciones Part 161 y advierte algo que vale como argumento de venta: **una restricción puede
satisfacer los criterios de la Part 150 sin satisfacer los de la Part 161.**
⚠️ **No encontré** en esta pasada ninguna fuente que describa una vía de aprobación de un **modelo
alternativo** a AEDT para la Part 150, ni ninguna novedad 2026 sobre **Stage 5** o sobre el umbral
**DNL 65**. Se declara como **hueco de cobertura**, no como inexistencia.

**Oportunidad, y es estrecha y honesta (receta 84 de `compose/patterns.md`):** el producto no es el
contorno —es el **expediente de entrada**. Inventario de operaciones auditable desde ADS-B con
[`xoolive/traffic`](https://github.com/xoolive/traffic) (**MIT**, 529★), registro de sustituciones de
aeronave con justificación y estado de aprobación, diferencial de supuestos cuando cambia la versión
exigida de AEDT, y traducción del contorno a lenguaje de audiencia pública. **Es lo que hoy se arma a
mano y es lo que se rechaza cuando se rechaza un estudio.**



#### Añadido 2026-12-03 (pase 27) — el plano del pasivo de fidelización

**Lo más accionable de la región es un proyecto que no es ley, y conviene venderlo como tal.**

**S. 4244, *Protect Your Points Act of 2026*** (sen. Dick Durbin). Presentado, leído dos veces y
girado a la Comisión de Comercio, Ciencia y Transporte; **última actuación registrada 2026-03-26**.
Reintroduce una versión de septiembre de 2024. Contenido reportado:

| Provisión reportada | Qué obligaría a construir |
|---|---|
| Prohibir fechas de vencimiento de puntos y millas | Quitar el motor de expiración, y recalcular el *breakage* sin él |
| Divulgar el **valor en dólares** del punto en sitio y app | **La pieza que hoy no existe en abierto**: una valuación publicable |
| Aviso de al menos **un año** antes de una devaluación | Control de cambios con sello de tiempo sobre la tabla de premios |
| Autenticación multifactor en cuentas de viajero frecuente | MFA sobre el programa, no sólo sobre la web |
| Límites a cargos por canje | Separar tarifa de canje del precio en millas |
| Competencia del **DOT y la CFPB** | Dos reguladores, dos formatos de reporte |

⚠️ **No es ley y no hay constancia de avance en comisión.** Durbin declaró además que el proyecto no
eliminaría los programas ni regularía el valor del punto. Hay discrepancia menor de fechas entre la
actuación registrada (2026-03-26) y el anuncio de reintroducción (2026-03-27).

**La indagatoria del DOT es anterior y de otra administración.** El DOT abrió una indagatoria sobre
las cuatro mayores aerolíneas —American, Delta, Southwest y United— por prácticas potencialmente
desleales o engañosas en sus programas, con 90 días para responder, cubriendo devaluación de
recompensas, precios ocultos y dinámicos, cargos extra y efectos de las fusiones. **Es de la era
Buttigieg (2024)** y **no se encontró ninguna actuación de 2026 ni ningún proceso reglamentario
derivado**: lo que hay en 2026 es un blog de viajes que la describe sin aportar actuación nueva.
Declarado como **hueco de cobertura**, no como inexistencia: hay que leer los comunicados del DOT y
el Federal Register directamente.

**Magnitudes, todas de fuente secundaria y ninguna leída en un 10-K:**

| Cifra reportada | Qué es, con la cautela puesta |
|---|---|
| **+10 % en la estimación de millas nunca usadas ⇒ ~+US$140 M de ingreso 2025 (American)** | La cifra más útil del plano: convierte la tasa de *breakage* en dinero. **Confirmar en el 10-K** |
| US$7.990 M de pasivo de fidelización (Marriott) | **Es hotelero, no aéreo.** No usarlo como referencia de aerolínea |
| ~US$1.230 M de pasivo por millas (JetBlue) | **No se pudo confirmar contra los estados financieros** |

**Oportunidad, concreta.** El proyecto S. 4244 obligaría a publicar el valor del punto, y hoy **cero
de once repos medidos** calculan valor o *breakage*. La venta de hoy no es cumplimiento —no hay norma—
sino **instrumentación**: montar el cálculo sobre los datos propios del cliente (único lugar donde
existen, sección 129) y dejarlo listo para divulgar. Comprador natural: el CFO y el auditor, no
marketing, porque el artefacto es el cronograma de ingreso diferido y su análisis de sensibilidad.

**Contexto de adopción de la región, para encuadre.** La Encuesta Global de Pasajeros 2026 de IATA
pone a Norteamérica como la región de mayor uso de biometría (**63 %**) y reporta **83 %** en
planificación de viaje con IA, con la preocupación más fuerte por filtración de datos. Las cifras de
satisfacción difieren entre resúmenes (85 % regional frente a 87 % global): citar la nota de prensa
de IATA, no los agregadores.
#### Añadido 2026-12-03 (pasada 28) — el plano del animal vivo: el deber recae en la aerolínea y el artefacto es público

**El dato que ordena la región:** Estados Unidos es la única jurisdicción medida donde el deber del
plano recae **sobre el transportista** y produce **dos artefactos obligatorios distintos**.

**1. La regla de importación de perros de los CDC (vigente desde 2024-08-01).** Todo perro que entra
o reingresa a EE. UU. necesita el **recibo del CDC Dog Import Form**, uno **por perro**. El
formulario es en línea y gratuito, y el recibo se autogenera por correo. Y lo decisivo
comercialmente: **la aerolínea tiene el deber de verificarlo** —para perros que estuvieron en país de
alto riesgo en los últimos 6 meses debe confirmar que el recibo coincide con la documentación del
importador y que el perro entrará por el punto declarado—. La aerolínea **no** necesita aprobación
previa de los CDC para embarcar, **no** debe escanear microchips, y **sí** debe notificar a CBP antes
de llevar un perro a una instalación registrada por los CDC. Validez: recibo de alto riesgo = **una
entrada**; de bajo riesgo = **múltiples entradas dentro de 6 meses** desde la emisión. Y un corte
fechado y computable: **los certificados sanitarios de exportación del USDA emitidos después del
2025-07-31 no se aceptan** para cumplir el requisito de los CDC.

**2. El informe de incidentes con animales (14 CFR Part 235).** Alcanza a transportistas
estadounidenses con **al menos una aeronave de 60 asientos o más**, y obliga a declarar **pérdida,
lesión y muerte** de animales en vuelos regulares de pasajeros. Cadencia: **dentro de los 15 días del
cierre de cada mes**, con **subtotales por categoría**, y hay que declarar **«0»** cuando no hubo
incidentes; el total anual del año calendario vence el **15 de enero** siguiente. Según la guía del
DOT para 2026, los incidentes ocurridos **a partir del 2026-01-01** se declaran con fecha y hora,
descripción del animal, contacto del dueño o expedidor, y narrativa de causa y acción correctiva. El
resultado se publica en el *Air Travel Consumer Report*.

**Por qué esto confirma una predicción de otra industria.** La pasada 23 de retail predijo que **el
primer código del lado del obligado aparece donde la norma exige un artefacto escrito**, no donde
sólo prohíbe. Este plano lo pone a prueba en otro cuerpo de derecho y **lo confirma**: el deber
recae en el transportista, exige un documento por animal, y es exactamente ahí donde apareció código
—`Mrwwwwwwww/PetWaymark` tiene `data/rules/us/us.cdc.dog.low-risk.receipt.json`,
`us.cdc.dog.low-risk.microchip.json`, `us.cdc.dog.low-risk.minimum-age.json`,
`us.cdc.cat.arrival-health.json` y `data/rules/carriers/us.as.cargo.health-certificate.json`, una
regla **de transportista**—. Y simétricamente: **Part 235 tiene 0 de 8 repos**, porque es un
*informe hacia el Estado* del que el transportista no obtiene nada. **El artefacto que habilita una
operación produce código; el que sólo informa, no.** Ésa es la precisión que esta pasada añade a la
regla de retail.

**Oportunidad, y es de corto plazo:** el verificador del recibo CDC del lado de la aerolínea. Entrada
= ruta + país de origen + fechas; salida = qué documento falta y si el recibo sirve para esa entrada.
Es aritmética sobre campos tipados, el deber es del cliente (la aerolínea), hay multa reputacional
publicada mensualmente, y **existe una base Apache-2.0 que ya modela cuatro de las reglas**. Se vende
a operaciones de aeropuerto y a *ground handling*, no a marketing.

**Brecha declarada de la región:** `www.transportation.gov` **no resuelve desde esta sesión**
(`getaddrinfo ENOTFOUND`), así que **ni la página de reporte 2026 del DOT ni los PDF mensuales del
ATCR se leyeron en forma primaria**; todo lo anterior proviene de citas verbatim en resultados de
búsqueda y de las páginas de los CDC. Hay que habilitar ese dominio en la configuración de red de la
sesión para cerrar la brecha.

#### Añadido 2026-12-03 (pasada 29) — plano de la especie protegida: la declaración sigue admitiendo papel, y ahí está la oportunidad

**La obligación.** El formulario **3-177** («Declaration for Importation or Exportation of Fish or Wildlife») del US Fish and Wildlife Service se puede presentar por el sistema electrónico **eDecs**, pero el USFWS **«strongly encourages»** su uso: **no es obligatorio**. La versión aprobada por OMB (control **1018-0012**, rev. **08/2023**) conserva instrucciones para presentadores en papel, que entregan el original y hasta dos copias. Régimen base: **50 CFR parte 14**.

⚠️ **Actividad regulatoria pendiente, NO CONFIRMADA:** existe un ítem en reginfo.gov titulado «Electronic Declarations For the Importation or Exportation of Fish or Wildlife», que sugiere una norma en trámite sobre obligatoriedad electrónica. **Sin fecha verificada y sin texto leído. No vender contra ella.** Si se adopta, el flujo de declaraciones pasa a ser estructurado en origen y el plano cambia de forma — es el principal evento a vigilar en la región.

**La oferta, y es la región mejor servida del plano.** NA es la única región con un dataset de declaraciones publicado (**LEMIS**) y, en consecuencia, la única con tres repos:

| Repo | Licencia | Último commit | Qué aporta |
| --- | --- | --- | --- |
| https://github.com/eveskew/lemis | MIT (vía `DESCRIPTION`) | 2023-07-17 | Empaqueta los registros LEMIS como datos consultables |
| https://github.com/liaobin665/wildlife-import-triage | MIT | **2026-11-01** | Ranking de declaraciones **+ cuota de inspección** bajo razón coste-inspección/coste-omisión; 17 módulos, curvas de beneficio neto |
| https://github.com/AniMadurkar/Machine-Learning-for-Global-Wildlife-Trafficking | **sin licencia** | 2021-12-24 | Modela importaciones con LEMIS + Panjiva. **No reutilizable sin permiso** |

**Oportunidad concreta:** `wildlife-import-triage` resuelve la pregunta que ningún producto comercial del plano responde — **«cuánto del flujo inspecciono», no sólo «qué abro primero»**. Está bajo MIT, tiene un mes de vida y cero estrellas. Es el mejor punto de partida identificado en cualquier región, y la conversación con un cliente público se abre con sus curvas de beneficio neto, no con una demo.

**Cautela de sesgo que hay que declarar en propuesta:** el modelo aprende del **sesgo de inspección del USFWS**, porque la etiqueta es el rechazo que el USFWS registró. Trasplantado a otra jurisdicción, reproduce criterios estadounidenses. Reentrenar o declararlo.



#### Añadido 2026-12-03 (pasada 30) — el plano del precio total: la única región del mundo donde el deber RETROCEDIÓ

**El hecho que ordena la región, y es contraintuitivo:** en 2026 Estados Unidos es la **única**
jurisdicción de las cuatro regiones de este KB donde la obligación de mostrar el precio total
**se redujo**. Mientras el Reino Unido multaba y Australia e India legislaban, aquí un tribunal
anuló la regla aérea y el regulador la borró del reglamento.

| Instrumento | Estado al 2026-12-03 | Alcance en viaje | Fecha |
| --- | --- | --- | --- |
| **FTC Rule on Unfair or Deceptive Fees**, 16 CFR Part 464 | **Vigente** | **Alojamiento de corta estancia: hoteles y alquileres vacacionales** y entradas de espectáculos. Exige el **precio total con los cargos obligatorios por adelantado**; no prohíbe cobrarlos | Efectiva **2025-05-12** |
| **Regla DOT 2024 de divulgación de cargos auxiliares** (aérea) | **ANULADA** | Aerolíneas | Anulada por el **Quinto Circuito en pleno el 2026-02-03** |
| **«Increasing Flexibility on Disclosure of Airline Ancillary Fees»** (DOT) | **Vigente** | Aerolíneas | Firmada **2026-07-01**, publicada **2026-07-02**: implementa la anulación, **retira los requisitos de 2024 y restaura los estándares de 2011** |
| **California SB 478** (+ AB 537 para alojamiento) | Vigente | Alquileres de corta estancia y hoteles | **2024-07-01** |

**Por qué se cayó la regla aérea, y por qué importa para la propuesta:** el Quinto Circuito en pleno
halló que el DOT **omitió el trámite de comentarios sobre un estudio económico** en que se apoyó.
**El tribunal NO resolvió sobre el alcance de la potestad del Departamento** bajo 49 U.S.C. Es decir:
**cayó por procedimiento, no por falta de competencia.** Consecuencia comercial directa — *no se debe
vender a una aerolínea estadounidense que «la obligación desapareció»*: desapareció **este**
reglamento, y la potestad para volver a dictarlo sigue intacta. Varias fuentes señalan que el DOT
podría retomar la divulgación por una norma separada; **el estado de ese punto no está confirmado**.

**Quién hace cumplir de verdad en EE.UU.: los fiscales generales estatales, no la FTC.** Esto es lo
más accionable de la región.

| Acción | Importe | Fecha | Conducta imputada |
| --- | --- | --- | --- |
| Texas vs **Booking Holdings** | **9,5 M USD** | **2025-08** | *Drip pricing*: agrupó *resort fees*, *amenity fees*, *destination fees* y *utility fees* en una línea «taxes and fees» en el checkout. El acuerdo **obliga a mostrar los cargos obligatorios por adelantado**. Booking negó la conducta y alegó que los hoteles fijan y retienen los *resort fees* |
| Texas vs **Hyatt** | **1,25 M USD** | **2026-02** | No mostrar todos los cargos por adelantado al buscar tarifas en línea; demanda presentada en 2023 |

El acuerdo con Hyatt es **el sexto** de la fiscalía de Texas en materia de precios; los anteriores
involucraron a **Marriott, Choice Hotels, Hilton, Omni y Booking.com**. Paxton describió el de
Booking como el mayor logrado por un estado de EE.UU. sobre *junk fees* contra un hotel u OTA.

**La asimetría que define la oportunidad: la norma federal de alojamiento está vigente y, por lo que
pude medir, sin un solo caso de aplicación contra alojamiento.** Una fuente comercial sostiene que
al **2026-09-22** no había acción de la FTC bajo la regla de cargos dirigida a alojamiento. **No
encontré ningún comunicado ni asiento de expediente de la FTC de finales de 2026 que confirme
aplicación bajo la Part 464 contra un negocio de alojamiento** — se declara como límite de esta
medición, no como certeza de que no exista. Separado y distinto: la FTC trabaja en una norma para
**alquiler residencial de larga duración** (ANPRM; una fuente la fecha en **marzo de 2026**, otra la
describe de otra forma — **las fuentes difieren en fecha y en forma**).

**Magnitud, y hay que publicarla con la cautela que merece — todas las cifras son secundarias:**

| Cifra | Valor | Fuente y cautela |
| --- | --- | --- |
| Ingresos anuales por *resort fees* en hoteles de EE.UU. | **~3.000 M USD** (otra lectura: >2.900 M incluyendo otros cargos y recargos) | Consumer Reports **citado por blogs**; el informe original no fue leído. Comparar con ~1.200 M en 2004 |
| Recaudación de hoteles de EE.UU. incl. *resort fees* y recargos | 2.470 M USD (récord) en **2015** | Investigadores de DePaul, vía fuente secundaria. **Dato de hace una década** |
| Hoteles de EE.UU. que cobran *resort fee* | **menos del 6 %** | Atribuido a la FTC vía fuente secundaria |
| *Resort fee* media por noche | **33 USD** (NerdWallet, sobre los 30 que cobraban de 160 hoteles) frente a **43 USD** (guía comercial, «media 2026») | **Las dos cifras no son comparables: distinta base y distinto año.** Nunca citar una sola |
| Ahorro de tiempo al consumidor estimado por la FTC para la regla | 702 M – 1.020 M USD | **Es un beneficio estimado al consumidor, NO una medida de los ingresos por cargos.** No confundirlas |

**La regla permanente de este KB, por tercera vez (pasadas 8 y 10 de retail llegaron a lo mismo):
usar estos porcentajes e importes para justificar MEDIR EL PROPIO EMBUDO DEL CLIENTE, nunca como
referencia citable.** Aquí hay un caso extremo que lo prueba: «menos del 6 % de los hoteles» y
«3.000 M USD al año» son ambas creíbles y, juntas, describen un mercado **muy concentrado** — si el
cliente es una cadena de servicio selecto sin *resort fee*, la propuesta no es cumplimiento, es
**ventaja competitiva mostrando el total**.


#### Añadido 2026-12-03 (pasada 31) — plano de la devolución al viajero: la única región donde el deber NO EXISTE y además RETROCEDIÓ

**El dato estructural:** Estados Unidos **no tiene IVA**. El impuesto a las ventas es estatal, así
que **no existe un deber federal de devolución a la exportación** y no hay nada que automatizar del
lado del reintegro. Es la única de las cuatro regiones en esa situación.

**Y es la única que retrocedió.** Luisiana **cerró** su programa de tax-free para visitantes
internacionales en 2024. ⚠️ *Las fuentes discrepan en la fecha exacta* (2024-07-01 frente a
2024-06-25) y varias páginas todavía lo describen como activo, así que **la fecha debe verificarse
antes de citarla**; el cierre, en cambio, lo coinciden todas.

**Texas es hoy el único canal practicable, y lo operan privados:** el visitante paga el impuesto en
caja y lo recupera en una oficina de reintegro antes de salir del estado. Condiciones reportadas:
**mínimo ~US$12 de impuesto por tienda** y mercancía fuera del país, sin usar, **en 30 días**;
mostradores en DFW, IAH y HOU. ⚠️ **Todo esto proviene de guías de viaje y de los propios
operadores privados, no del Comptroller de Texas** — ninguna fuente oficial pudo leerse (ver el
límite de red en `repos/trending.md`).

El resto de los estados —Nueva York, California, Florida incluidos— **no ofrecen ningún programa**.

**Hueco declarado, no ausencia:** **Canadá no se investigó en esta pasada.** No afirmo nada sobre el
rebate de GST a visitantes; queda como cobertura pendiente.

**Consecuencia comercial, y es contraintuitiva:** en NA el encargo **no es** construir un reintegro.
Es el lado inverso — el comercio estadounidense que vende a un turista que se va **no tiene ningún
esquema con el que integrarse**, de modo que cualquier proyecto de esta materia con cliente
norteamericano es, en realidad, **un proyecto EMEA o APAC ejecutado desde NA**. Dimensionar el
equipo contra la jurisdicción de la *tienda*, no contra la del cliente.


#### Añadido 2026-12-03 (pasada 32) — el menor que cruza la frontera: documento recomendado, no exigido, y por eso no hay esquema

**El hecho estructural de la región: no hay obligación federal.** En EE. UU. **ninguna ley federal
exige una carta de consentimiento notarial** para un menor que viaja al extranjero con un solo
progenitor o con un tercero; en Canadá el Gobierno **recomienda** la carta y **no la exige**
legalmente, aunque aplica **en la frontera terrestre con EE. UU. incluso en una excursión de un
día**. Sin deber no hay artefacto obligatorio, sin artefacto no hay nada que presentar, y sin
presentación no hay nada que automatizar: **la capa abierta que aparece es un embudo de notarías**
(`minutenotary/travel-consent-letter`, `iremotenotary1/family-travel-consent-resources`, ambos **sin
licencia**).

**La confusión documental más extendida de la región, y vale como producto:** el **DS-3053** es un
formulario del **pasaporte** (consentimiento de un progenitor que no puede comparecer, menores de
16), **no** una carta de autorización de viaje. Se citan como si fueran lo mismo. El Departamento de
Estado acepta declaraciones de consentimiento **notarizadas electrónicamente** donde la ley estatal
lo permite, y pide copia impresa con la solicitud. ⚠️ Las fuentes **se contradicen** sobre si la
notarización del DS-3053 es obligatoria; no se leyó la página oficial (ver §182 sobre acceso a
primarios).

**La tarifa, que es el único número firme del plano:** el servicio de menor no acompañado se cobra
por tramo. Reportado por guías comerciales, **no auditado**: American, Delta, United y JetBlue en
**150 USD** por tramo; Southwest **100 USD** (**35 USD** entre islas de Hawái); Alaska **50 USD**
directo y **75 USD** con conexión, **exento** para niveles MVP. Edades: servicio **obligatorio**
típicamente de 5 a 14 años y **opcional** de 15 a 17. ⚠️ Las fuentes **discrepan** sobre la
cobertura de hermanos y sobre la estructura de United. Una guía afirma que **Spirit cesó operaciones
el 2 de mayo de 2026** y que su servicio ya no existe: **fuente única, verificar antes de citar.**

**Magnitud de demanda, con la cautela que corresponde:** se reporta que hasta **7 millones de
niños** al año usan programas de menor no acompañado **sólo en EE. UU.** Es un **conteo de
pasajeros, no un ingreso**, y proviene de una fuente secundaria.

**Oportunidad, y es de decisión, no de documento:** nadie adjudica. La notaría dice por escrito que
**no interpreta una orden de custodia, no firma por el progenitor ausente y no garantiza la
aceptación en el extranjero**. El producto defendible es el **verificador de expediente previo al
viaje** por país de destino, aerolínea y situación familiar — exactamente lo que el embudo hace a
mano y vende por 24,95 CAD la visita.

**Hueco declarado de esta pasada en la región:** no se investigaron las reglas de salida de menores
de **México hacia EE. UU. por vía terrestre** ni los requisitos de **cruceros** desde puerto
estadounidense (el formulario de Royal Caribbean apareció en las búsquedas y **no se leyó**).

#### Añadido 2026-12-03 (pasada 33) — plano del certificado de seguridad edilicia: el deber es federal y no obliga; obliga el estado, y la oferta abierta es CERO

**La estructura del deber, y es la que explica la ausencia de producto.** La norma federal es la
**Hotel and Motel Fire Safety Act of 1990**, cuyas directrices (codificadas en **15 U.S.C. 2225**)
piden **detector de humo cableado en cada habitación** y **rociadores automáticos** (NFPA 13 o 13R)
en los establecimientos de alojamiento público, **con excepción de los edificios de 3 plantas o
menos**. Pero son **directrices**: lo que vincula es el código adoptado por cada estado y las
enmiendas locales. La palanca federal real es **la lista FEMA** de hoteles conformes, que condiciona
el alojamiento con fondos federales — un mecanismo de **mercado**, no de sanción.

**Lo que sí tiene fecha.** Florida exige rociadores en buena parte del alojamiento público de
**3 plantas o más** (§ 509.215), y se espera que un ciclo de código con fecha **2026-12-31** mueva el
estado a ediciones NFPA más nuevas. ⚠️ **A noviembre de 2026 las reglas de 9.ª edición del State
Fire Marshal seguían en estado de PROPUESTA: no vender la adopción como hecha.**

**La pila técnica que un operador norteamericano debe sostener en paralelo:** NFPA 25 (rociadores),
NFPA 72 (alarma), NFPA 101 (medios de egreso e iluminación de emergencia; **cap. 28 para hoteles**),
NFPA 10 (extintores). Intervalos citados por proveedores: comprobación semanal de manómetros, prueba
trimestral de alarma de flujo, inspección anual completa, **inspección interna de tubería y prueba de
flujo a los 5 años**.

**El dato comercialmente más interesante de la región, y es [sin verificar]:** varias fuentes de
proveedor coinciden en que **la infracción más citada en inspección de fire marshal es documental, no
de equipo** — y dan retención esperada de **3 a 5 años**. Todas son fuentes comerciales, ninguna
auditada. **Úsese para justificar que se mida la tasa documental del propio cliente, nunca como
referencia citable.** Si es cierto, el producto que importa en EE. UU. no es el que inspecciona: es
el que **archiva y vence** (Receta 105).

**OFERTA ABIERTA MEDIDA: CERO REPOSITORIOS.** De los 21 repos verificados del plano, **ninguno** es de
jurisdicción estadounidense o canadiense. Hay repos coreanos, rusos, chinos, españoles, australianos
(NSW) y de Reino Unido, y **ni uno** que codifique NFPA. Es la región con el deber más documentado y
**la única con oferta nula**. Dato duro, no impresión.

**Oportunidad, concreta:** la aritmética de NFPA 101 cap. 28 (distancia de recorrido, ancho de
egreso) es **exactamente** lo que `IfcOpenShell/voxelization_toolkit` (MIT, 96★) calcula sobre IFC, y
**nadie la ha escrito para NFPA**. Lo que existe la escribió para NFTC (Corea) y GB 55037-2022
(China), y ninguno de los dos se puede licenciar (ver `agents/top.md`, pasada 33). Es un hueco de
implementación sobre una base permisiva y viva: el encargo más limpio de la región.


#### Añadido 2026-12-03 (34.ª pasada) — plano de la propina: la única región que creó un campo legible por máquina

**El hecho:** Estados Unidos es, de las cuatro regiones, **la única que convirtió el deber en un
campo codificado de un formulario obligatorio**. La *One Big Beautiful Bill Act* (firmada en julio de
2025) creó una deducción de hasta **25 000 USD de propinas declaradas por declaración**, para los
ejercicios **2025 a 2028**. El Tesoro cerró la lista de ocupaciones con el reglamento final
**TD 10044, publicado el 2026-04-13 y con efecto el 2026-06-12**: en torno a **70 ocupaciones
agrupadas en 8 categorías**, y **cada una con un código de tres dígitos, el Treasury Tipped
Occupation Code (TTOC)**. ⚠️ *Las fuentes discrepan en el número exacto —68, 70 o 71— y son todas
blogs fiscales secundarios: publicar «en torno a 70», nunca una cifra exacta.*

**Y esto es lo que lo vuelve un plano de software y no un plano de asesoría:** la propina deja de ser
un importe y pasa a ser **un importe más un código**. El formulario **W-2** lo transporta en la
**casilla 12 con el código `TP`** (total de propinas en efectivo declaradas al empleador) y en la
**nueva casilla 14b**, que admite **hasta dos TTOC**, donde un **`000`** significa que parte de las
propinas vienen de una ocupación no cualificada. El trabajador reclama en el **Schedule 1-A**. Un
código publicado, un campo nuevo y una regla de relleno: eso es exactamente lo que el open source
sabe implementar.

**Capa estatal, y es la que de verdad decide el cálculo.** No hay marco federal de IA y se cuentan
**38 estados con más de 100 leyes de IA**, lo que complica a cualquier operador multiestado; la
**California AI Transparency Act** rige desde **enero de 2026**. Para este plano pesan más las normas
laborales: la *Fair Workweek* de Nueva York y la ley estatal de Oregón condicionan la programación de
turnos, que es el insumo del reparto. Y el mínimo con *tip credit* sigue fragmentado: **7,25 USD**
federal de mínimo, **2,13 USD** de salario en efectivo para personal con propina, umbral federal de
**30 USD/mes** de propinas frente a los **135 USD/mes de Pensilvania**.

**La oportunidad, y es inmediata:** existe **un** repositorio que modela las 51 jurisdicciones
estadounidenses con los tipos correctos (`Crunchospitality/tip-out-truth`), **conoce la OBBBA (61
aciertos), el TTOC (26) y los 25 000 USD (7)** — y tiene **cero aciertos** en `Box 12`, `code TP`,
`14b`, `Schedule 1-A` y `occupation code`. **Nadie, abierto, rellena el campo.** Y encima ese repo
**no tiene licencia** y lleva muro de pago. El encargo de América del Norte es por tanto el más
definido de las cuatro regiones: **emitir la casilla**, con tabla normativa fechada por estado.

#### Añadido 2026-12-03 (pasada 35) — plano del viajero fallecido: el país de destino se descarta en el byte 3535

**La cifra que ordena la región: `XX`.** En el registro nacional de mortalidad de EE. UU. (formato
IJE, campo `DISPSTATECD`, byte **3535**, longitud **2**), toda repatriación a un país que no sea
Canadá se codifica con los mismos dos caracteres: `XX` = *«ANY COUNTRY THAT IS KNOWN, BUT NOT U.S.
OR CANADA»*, y el literal contiguo queda **en blanco**. **No existe, por tanto, serie oficial de
cuerpos salidos de EE. UU. por país de destino.** Verificado en la tabla de mapeo oficial del propio
estándar HL7 (fila 214, CC0-1.0).

| Hecho | Dato | Fuente |
|---|---|---|
| Documentos de salida (desde México) | **consular mortuary certificate** + declaración jurada del director funerario + permiso de tránsito | Embajada de EE. UU. en México, vía resumen de búsqueda |
| Financiación | **el Departamento de Estado NO tiene fondos** para repatriar restos de ciudadanos estadounidenses; el oficial consular no puede crear obligaciones financieras | ídem |
| Registro de la muerte | **Consular Report of Death Abroad**, emitido tras existir el certificado local; requiere prueba original de ciudadanía y certificado de defunción original | ídem |
| Canadá, coste | **hasta ~CAD 10 000** repatriar restos | guía gubernamental canadiense citada |
| Canadá, requisito sanitario | puede exigirse certificación de **ausencia de enfermedad transmisible** para que la CBSA libere el cuerpo; copia del certificado de defunción **con causa de muerte** | ídem |
| México, restricción dura | **si la muerte no fue natural, no se autoriza la cremación**; autopsia puede ser obligatoria; sólo el familiar legal puede autorizar | ídem |

**Oportunidad, y es la de mayor valor de la región:** el corredor EE. UU.→México/Centroamérica es
el de mayor volumen del mundo occidental y **es exactamente el que el formato nacional borra**. Un
operador que capture el país de destino en el expediente de la funeraria (Receta 109) **acumula el
único dataset existente del corredor**. No hay competencia: `repatriation of remains` → **0 repos en
todo GitHub**.

**Contexto de mercado AI de la región, para encuadrar la venta:** Deloitte reporta cerca de **una
cuarta parte** de los viajeros usando IA generativa para planificar; Phocuswright proyecta que los
agentes podrían reservar **15–50 %** de los billetes aéreos en dos años, y señala que **las empresas
van por detrás de los viajeros** en preparación. ⚠️ Cifras de prensa sectorial y consultoría, no
auditadas. Un reclamo de blog según el cual la FTC emitió guía de consentimiento en enero
**no pudo corroborarse: no citarlo.**

#### Añadido 2026-12-03 (pasada 36) — el plano de la sustracción internacional de menores

**La oportunidad de la región es una lista nominal, anual y fechada que publica el propio Estado.**
El Departamento de Estado de EE. UU. publica el **Informe Anual al Congreso sobre Sustracción
Internacional de Menores** bajo ICAPRA; el de **2026** (sobre casos de 2025) se publicó en **abril
de 2026** y designa países incumplidores por «**persistente incumplimiento**» de la obligación de
restituir o de cooperar.

| Dato | Valor medido | Uso comercial |
|---|---|---|
| Países designados incumplidores (2026) | **14**: Argentina, Bahamas, Belice, Brasil, Ecuador, Egipto, Honduras, India, Jordania, Corea, Perú, Polonia, Serbia, EAU | Lista de cuentas con motivo diplomático anual para mostrar mejora medible |
| De ellos, en las Américas | **7 de 14** (5 de LATAM + Bahamas y Belice) | El plano es, en volumen regulatorio, americano |
| Autoridad Central de EE. UU. | **Office of Children's Issues**, Departamento de Estado | Puede solicitar las **razones del retraso** del art. 11 pasadas las seis semanas, para informar a las Autoridades Centrales extranjeras |
| Plazo de referencia | **seis semanas**; la guía para jueces del Departamento de Estado indica que la mayoría de los casos deberían resolverse en ese plazo | El reloj de la Receta 112 |
| Ley de implementación | **ICARA** | Marco del procedimiento federal |

⚠️ **CONFLICTO DE FUENTE DECLARADO, Y NO LO RESOLVÍ:** un comentario de agosto de 2026 afirma que
el Departamento de Estado citó **cinco** países **no-Convenio** por patrón de incumplimiento
(Egipto, India, Jordania, EAU y **China**), lista que **no coincide** con la de 14 y que **incluye
China**, ausente de la otra. Son probablemente **dos listas distintas del mismo informe** (países
Convenio incumplidores vs. países no-Convenio con patrón de incumplimiento), pero
**`travel.state.gov` no resuelve desde esta sesión (código `000`)** y no pude leer el PDF original.
=> **No citar una cifra de países sin decir de cuál de las dos listas se trata.**

**Matiz jurídico que un producto debe modelar y casi nadie modela:** en *Wojcik* (E.D. Mich., 1997)
se discutió si contactar a la Autoridad Central cuenta como «inicio del procedimiento» para el
cómputo del art. 11 — el tribunal razonó que, si contara, la propia Autoridad Central sería la parte
que demora. => **Modelar dos fechas** (solicitud a la AC y inicio judicial), nunca una.

⚠️ **Huecos declarados de mi medición en esta región:** no resolví la Autoridad Central de **Canadá**
ni la de **México** (para México, ninguna fuente de esta pasada la confirma), y no leí el informe
anual en forma primaria.


#### Añadido 2026-12-03 (pasada 37) — plano del teleférico: la oportunidad es la FRAGMENTACIÓN POR EDICIÓN

En Norteamérica la norma técnica es una sola —**ANSI B77.1**, *Passenger Ropeways: Aerial Tramways,
Aerial Lifts, Surface Lifts, Tows and Conveyors*— y **la edición vigente es B77.1-2022**. No se
encontró revisión de 2026. Pero la norma **no es ley por sí misma**: la aplican juntas estatales de
seguridad de teleféricos, **y cada una adopta una edición distinta**.

| Jurisdicción | Qué adopta | Obligación medida |
|---|---|---|
| **Colorado** (Passenger Tramway Safety Board, 3 CCR 718-1) | **la edición de 2006**, con modificaciones | incorporación por referencia a un texto de hace 20 años |
| **Massachusetts** (Recreational Tramway Board, 526 CMR 10) | **B77.1-2022**, revisada y ampliada | reglas propias que añaden sobre la norma |
| **Vermont** (Passenger Tramway Board, reglas de 2024) | B77.1 + apéndice propio | **inspección anual**; multa de **hasta 1.000 USD por cada día** de operación sin superarla; **inspección adicional** antes de operar fuera del alcance de la vigente (verano, nocturno, eventos) |
| **Terreno federal** (USDA Forest Service, manual 7300/7320) | B77.1 **o la norma estatal más estricta** | **inspección general anual** para el permisionario en bosque nacional |

**★ EL PRODUCTO COMPUTABLE DE LA REGIÓN: el mismo telesilla, operado por el mismo grupo en dos
estados, se audita contra dos textos distintos de la misma norma.** Eso es una matriz fechada
*requisito × jurisdicción × edición*, y es exactamente el tipo de entregable que este KB ya ha
explotado con éxito (el directorio fechado de la Receta 111). Ver **Receta 115**.

**La venta más inmediata es de temporada, no de cumplimiento general:** la regla de Vermont que exige
**una inspección adicional antes de operar fuera del alcance de la inspección vigente** convierte
cada apertura de verano, cada operación nocturna y cada evento especial en un hito con exposición
diaria computable. Un operador multiestado con calendario estival tiene el problema hoy.

⚠️ **Límites declarados:** se midieron **tres estados más el régimen federal, de cincuenta**; las
ediciones provienen de los textos reglamentarios localizados, no de un censo; **ANSI B77.1 es de
pago**, de modo que una matriz puede referenciar requisitos pero **no reproducir su texto**
(presupuestar la compra de cada edición); y no se localizó ninguna herramienta abierta —`ANSI B77`
devuelve **0 repositorios en todo GitHub**.

⚠️ **Sobre la capa de IA en esta región: no se encontró despliegue norteamericano.** La operación de
telesillas por IA que sí está desplegada está en **Suiza y Austria** (ver EMEA). El único entrante
que apunta a resorts norteamericanos, Bar-Down.AI, está **en desarrollo y no es producto probado**.

#### Añadido 2026-12-04 (pasada 38) — el cupo de peregrinación asignado por el Estado

**Norteamérica es la región SIN ESQUEMA NACIONAL, y eso define la oportunidad.** Estados Unidos y
Canadá **no operan cuota de gobierno**: la asignación la gestiona directamente Arabia Saudí a través
de la plataforma **Nusuk Hajj**, y el peregrino norteamericano trata con operadores privados o con el
portal saudí, sin intermediación estatal. Dos fuentes describen el mecanismo de forma no del todo
consistente (una dice «todo operador privado, sin esquema de gobierno»; otra, que los países sin
esquema nacional robusto —EE.UU., Reino Unido, Canadá, Australia— los atiende Arabia Saudí
directamente vía Nusuk). **Lo que ambas comparten, y es lo que importa: no hay un ministerio
norteamericano que asigne, ni lista de espera estatal, ni formula de reparto.**

⚠️ **NO COTIZAR NINGUNA CIFRA DE CUPO NORTEAMERICANO. Las fuentes alcanzadas se contradicen de
forma grosera y TODAS son blogs comerciales de agencias, no fuentes oficiales:** EE.UU. **9.500**
(hajj.to, «Nusuk Hajj direct quota») vs **~18.000** vs **10.000**; Canadá **1.951** vs **~6.000** vs
**1.500–2.000**. El diferencial de EE.UU. es de **~1,9x** y el de Canadá de **~3,1x**. No se localizó
publicación oficial saudí ni norteamericana con el reparto por país. **Esto es exactamente el caso
que la regla heredada de retail 8/10/23 cubre: rango con el alcance nombrado, o ninguna cifra. Aquí
la respuesta correcta es NINGUNA CIFRA.**

**La clave de asignación que sí está documentada, y es la única con fundamento declarado:** la regla
de la **OIC de 1987**, aproximadamente **un peregrino por cada 1.000 musulmanes** del país, con
Arabia Saudí fijando el cupo final cada año y pudiendo subirlo o bajarlo. Es una fórmula
*demográfica*, no de lista de espera — y ésa es la diferencia estructural con APAC (ver esa región).

**Oportunidad real en NA, y es de software, no de cumplimiento:** al no haber asignador estatal, **no
hay artefacto regulatorio que automatizar** — no hay portón de acreditación, no hay declaración que
presentar. Lo que hay es un mercado de **operadores privados fragmentados** que gestionan grupos
contra un portal extranjero del que no controlan ni el calendario ni el formato. El entregable
vendible es **gestión de grupo y trazabilidad del peregrino** (ver `agents/top.md`:
`imrdwi/smart-hajj`, MIT, con `pilgrims`, `groups`, `flight_groups` y `location_reports` verificados
en el árbol), no un motor de cuota.

⚠️ **Hueco declarado de cobertura, no ausencia comprobada:** no se localizó regulación específica de
licenciamiento de operadores de Hajj en EE.UU. ni Canadá (ni a nivel federal ni estatal/provincial),
y **no se buscó en los registros de seller-of-travel de California, Florida, Washington ni Hawái**,
que es donde esa obligación viviría si existe. No se consultó a CAIR, ISNA ni ninguna federación
islámica norteamericana.

#### Añadido 2026-12-04 (pasada 39) — el traslado del paciente vivo: LA ÚNICA REGIÓN CON DEBER DE DATOS, Y LA SILLA DEL OBLIGADO ESTÁ VACÍA

**Es la mejor oportunidad del plano y la razón es estructural, no de tamaño de mercado.** La **No
Surprises Act** hace tres cosas que ninguna otra región hace: (a) **prohíbe el saldo-facturación a
los operadores de ambulancia AÉREA** — y explícitamente **no** a los terrestres; (b) obliga al
operador aéreo a **remitir datos al HHS**: costes, bases, aeronaves, número de traslados, datos de
pagador y denegaciones de reclamación; (c) crea un **IDR** federal, con un periodo de negociación
abierta de **30 días hábiles** desde el pago inicial o la denegación antes de poder acudir a una
entidad IDR certificada.

★ **Y LA OFERTA ABIERTA DEL LADO OBLIGADO ES CERO, MEDIDA.** `No Surprises Act` → 26 repos, y los
reales son **cuatro, todos del lado del PACIENTE**: `nsahelper` (MIT, 2★), `medbill-dispute-kit`
(MIT, 1★), `medbill-remedy-workbench` (MIT real, 1★), `No_Surprises_Act_idr` (sin licencia, 0★,
dormido desde 2025-03-04). `air ambulance billing` → **1**. `independent dispute resolution
healthcare` → **1**. `qualifying payment amount` → **4**. **Ni el operador ni el asegurador ni
ninguna entidad IDR ha publicado nada.** (`surprise billing` → 151 es ruido de facturas de nube:
ver `agents/top.md`.)

**La oportunidad, nombrada:** **el sistema de remisión al HHS y de gestión del IDR del lado
OPERADOR.** El comprador es el operador de ambulancia aérea: tiene deber legal, volumen, y **cero
proveedores abiertos**. Lo que existe son herramientas con las que su contraparte le escribe cartas.

**El dato temporal que lo hace vendible ahora:** la tasa administrativa del IDR federal habría caído
a **15 USD por parte** para disputas iniciadas desde el **2026-06-11**, desde **115 USD**, tras la
reforma del proceso IDR finalizada en 2026 por HHS, Trabajo y Tesoro. ⚠️ **Fuente secundaria única,
NO verificada: compruébese antes de ponerlo en una propuesta.** Si se confirma, **el volumen de
disputas presentables sube y con él la única condición que justifica automatizar** (§252).

**Lo que NO hay que vender aquí:** un producto de **aptitud para volar**. El deber estadounidense es
de **facturación y datos**, no de transparencia clínica; el MEDIF sigue siendo cosa de la aerolínea.
Y el DOT no registró quejas de ambulancia aérea de enero a agosto de 2025 según una de las fuentes
secundarias, lo que sugiere que **el dolor está en el circuito pagador-operador, no en el del
consumidor.**


#### Añadido 2026-12-05 (pasada 40) — el turismo médico electivo: ★ LA ÚNICA REGIÓN DONDE EL REGULADOR PUBLICA EL EXAMEN, Y NO TIENE RÉGIMEN DE TURISMO MÉDICO

**El hecho que ordena la región:** Norteamérica **no regula el turismo médico** —no hay régimen federal
de facilitadores, Medicare no cubre tratamiento electivo en el extranjero— **y a la vez es la única
región del mundo con un corpus de precios hospitalarios legible por máquina, publicado por mandato y
con validador oficial.** La oportunidad está en el segundo hecho, no en el primero.

**Lo que existe y es de primera mano** (estrellas y fechas por `search/repositories`; licencias leídas
por bytes; `CMSgov/hpt-validator` **clonado**):

| artefacto | medida |
|---|---|
| [`CMSgov/hospital-price-transparency`](https://github.com/CMSgov/hospital-price-transparency) | **144 ★**, 21 forks, 2.945 KB, push 2026-11-24. **El repo más estrellado de todo el plano. 🔴 SIN LICENCIA en 11 nombres sondeados y sin mención en su README de 7.501 B.** |
| [`CMSgov/hpt-validator`](https://github.com/CMSgov/hpt-validator) | **CLONADO: 127 ficheros**, TypeScript v2.6.1, **4 esquemas JSON** (v2.0.0, v2.1.0, v2.2.0, v3.0.0), esquemas de alerta, validadores CSV+JSON, `test/fixtures/`. Dominio público EE.UU. + CC0, 1.369 B sha `1dc3471d9b8b`. |
| `CMSgov/hpt-tool` · `CMSgov/hpt-validator-cli` | 20 ★ y 10 ★; mismo fichero de licencia, mismo sha. |
| `hospital price transparency` (censo) | **138 repos**, con raspadores y comparadores de terceros encima (`nathansutton/...` Apache-2.0, 758 MB de datos raspados). |

★ **Y es la confirmación más limpia de #107 que la flota ha medido** (§257): artefacto legible por
máquina + destinatario máquina + **prueba públicamente fallable** + el obligado a definir el formato
es él mismo productor de software. **Donde el regulador publica el validador, aparece oferta de
terceros. Es el contraste exacto con EMEA en la misma pasada.**

**Calendario, FUENTE SECUNDARIA y marcado como tal:** la aplicación de los requisitos revisados del
fichero legible por máquina se trasladó a **2026-04-01** (regla final OPPS CY2026), y la *affirmation*
pasó a **attestation** firmada por un directivo nombrado, que debe confirmar que el fichero contiene
toda la información necesaria para derivar un importe en dólares. **⚠️ No verificado contra el Federal
Register — se cita como plan, no como obligación cerrada.**

**El flujo de salida, con la cautela que corresponde:** la demanda estadounidense de cuidado electivo
en el extranjero es el motor del plano (odontología, bariátrica, fertilidad). El dato más citado es
**Los Algodones (Baja California) con más de 1 millón de visitantes/año**, en buena parte
estadounidenses sin seguro o con cobertura insuficiente — **⚠️ fuente secundaria de prensa sectorial,
sin recuento oficial. No se usa como base de dimensionamiento.**

**Oportunidad, y es concreta:** **el comparador de coste de procedimiento con procedencia** (Receta
125). Es la única región donde el lado de origen tiene fichero auditable; **el lado de destino no
tiene equivalente, y ese asimetría ES el entregable y el límite a la vez. Se le dice al cliente que
media mitad.** Segunda oportunidad: **normalización entre hospitales** — el fichero puede ser válido y
aun así incomparable entre centros, y eso CMS no lo resuelve.

**HUECO DECLARADO:** no alcancé **Canadá** (ni provincias, ni cobertura de tratamiento fuera de
provincia). No hay en esta pasada ninguna medición canadiense. **Dicho para que el silencio no se lea
como cobertura.**

#### Añadido 2026-12-05 (pasada 41) — NORTH AMERICA · el cupo de visitante: ★ LA ÚNICA REGIÓN CON EL CÓDIGO, Y ESTÁ DESMONTANDO LA MITAD DE LA NORMA QUE LO PRODUJO

**Es la región del plano en oferta de código y la única con una API pública documentada — y en 2026 el
Servicio de Parques está RETIRANDO la reserva de entrada en sus parques más saturados.** Las dos cosas a
la vez, y la combinación es la oportunidad.

**La norma, con fecha y con el conflicto declarado:**
- **Arches** no implementa entrada con hora en 2026. **Yosemite** termina su sistema de reserva.
  **Glacier** no exige reserva de vehículo para todo el parque, **pero sí billete anticipado para el
  shuttle de Going-to-the-Sun Road, desde los 2 años de edad.**
- **Rocky Mountain CONSERVA** su sistema en meses de pico, **desde el 22 de mayo**. ⚠️ **CONFLICTO DE
  FUENTES REGISTRADO, NO PROMEDIADO: una fuente da fin el 12 de octubre y otra el 19 de octubre de 2026.**
- ⚠️ **Mount Rainier: SIN RESOLVER.** Usa entrada con hora en accesos selectos desde 2024; un medio
  informó de su retirada para 2026 y **el NPS cambió después la redacción de su página y declaró que las
  decisiones sobre entrada con hora en parques concretos siguen EN DISCUSIÓN y no están finalizadas.**
  **No se cotiza sobre esto.**
- **Reservas dirigidas que siguen en pie:** Cadillac Summit (Acadia) y Angel's Landing (Zion).
- **No hay una norma federal única de entrada con hora: la decisión es parque por parque**, y en 2026 la
  anunció el Departamento del Interior. **Eso es una unidad de venta: 400+ unidades del sistema, cada una
  decidiendo por su cuenta.**

**La oferta, medida:** `recreation.gov` **165 repos / 9 con ≥10 ★**, `national park reservation`
**163 / 2**, `campground reservation` **105 / 2**, `RIDB` **13 / 2**. **De los 30 primeros: 22 del lado de
la DEMANDA, 0 del lado del ASIGNADOR, 8 clientes de API neutros.**

★★★ **EL HALLAZGO REGIONAL, Y ES UN EXPERIMENTO NATURAL QUE REFINA LA TENDENCIA 114 HEREDADA DE
retail-27:** si la oferta sigue al artefacto con fecha que un portero comprueba, **retirar la entrada con
hora de Yosemite debería haber matado el estate. No lo hizo:** `camply` tiene commit humano del
**2026-11-20**, `Campertron` commiteó **hoy**, `lookout_hunter` y `x402-campsites` el **2026-11-19**.
⇒ **Porque lo que la retirada elimina es una VENTANA DE ADMISIÓN («puedes entrar entre 9 y 11»), y lo que
produce la oferta es la UNIDAD NOMINADA DE INVENTARIO ESCASO («parcela 42 el día D», «permiso del sendero
X el día D»), que NO se ha retirado.** Confirmación por medición: `timed entry reservation` **35 / 2** y
`yosemite reservation` **8 / 0** contra `recreation.gov` **165 / 9**. **La ventana no genera código porque
no hay nada que perder frente a un competidor; la parcela sí.**

**Oportunidad NA, en orden de cobrabilidad:**
1. **Auditoría de integridad de cola para el gestor del sitio.** Su estate open source es **adversario**:
   22 de 30 repos sirven al contendiente y uno (`recreation-gov-bot`, 26 ★) **crea reservas solo**.
   **La primera hora facturable es enseñarle al cliente lo que ya existe contra él.**
2. **El motor de asignación**, que **no existe** (`recreation-gov/allocation-engine`, control negativo,
   muerto). Sorteo auditable, liberación por tramos, antibot, nominatividad.
3. **Saneamiento de dependencia:** quien use `camply` hereda una **credencial de cuenta de servicio
   compartida** y una dependencia del **endpoint de reserva no documentado**. Trabajo acotado, caro de
   descubrir en producción.
4. **Unidad de facturación de la región: parque × temporada × ciclo de decisión anual**, porque la
   política se decide parque por parque y cambió en 2026.


#### Añadido 2026-12-06 (pasada 42) — NORTH AMERICA · el objeto perdido en custodia: ⚠️ LA ÚNICA REGIÓN DONDE EL PLAZO NO LO FIJA NINGUNA NORMA, Y DONDE EL MERCADO YA SE ESTÁ CONSOLIDANDO

**El hecho que ordena la región: aquí el reloj lo fija la TERMINAL, no el Estado.** Medido, fuente
nombrada: **Pittsburgh (PIT) 30 días** y luego donación a caridad o subasta anual; **Norfolk (ORF)
60 días** y lo recaudado va al fondo general de la autoridad aeroportuaria. **No encontré ningún estatuto
estatal ni política TSA que fije plazo, aviso o transferencia de título para objetos perdidos** — y lo
busqué. Pensilvania canaliza por su programa de bienes excedentes los artículos entregados en el filtro
TSA y lo no reclamado del lost-and-found aeroportuario. ⇒ **Dos aeropuertos del mismo país con el doble
de plazo uno que otro, y ninguna norma por encima.**

**Y es la región donde el tier propietario se está consolidando, con fecha:** **Smarte Carte anunció el
2026-02-09 la ADQUISICIÓN de Lost and Found Software**, el proveedor más citado del segmento (un informe
de 2024 le atribuía 15 aeropuertos, entre ellos **Dallas-Fort Worth** y **Denver**). **Chargerback**
atiende **Austin-Bergstrom** y **Alaska Airlines**; **Boomerang** sumó **Savannah/Hilton Head** y
**Syracuse Hancock** en enero. **Ninguno publica una línea de código** (`NotLost` 0, `Chargerback` 3 y
nada de la empresa, `chargerback/api` **muerto** como control negativo).

**Oferta abierta de la región: CERO.** No hay un solo repo norteamericano del lado del deber en este
plano. Lo más cercano es `hordruma/elaws_scraper` (**MIT**, Ontario, Canadá) y **es un RASPADOR**: en
Norteamérica la legislación no se cita, se raspa — que es exactamente el mecanismo de §272.
⛔ **Canadá sin medir** (NRCan y aeropuertos): hueco informado, no silencio.

**La oportunidad, y es de arbitraje normativo:** ⚠️ **la ausencia de norma es el argumento de venta, no el
obstáculo.** Donde el plazo lo fija cada terminal, el operador **no tiene defensa escrita** si un
pasajero reclama un objeto subastado al día 31. **El entregable es el expediente de disposición
defendible** (Receta 132): reloj por instalación, sumidero correcto y prueba del aviso. **Y el contexto
de AI de la región ya paga por esto:** Phocuswright 2026 estima que los agentes podrían reservar
**15–50 %** de los billetes aéreos en dos años, y la Casa Blanca publicó en **marzo de 2026**
recomendaciones legislativas para un marco federal de AI — un agente que conteste «¿dónde está mi
paraguas?» **necesita un plazo citable y aquí no lo hay.**


#### Añadido 2026-12-06 (pasada 43) — North America · la piscina de uso público: ★★★ LA ÚNICA REGIÓN CON UN ESTATUTO FEDERAL Y FACULTAD DE CIERRE INMEDIATO, Y SU CÓDIGO MODELO ES EL ÚNICO DEL MUNDO QUE EL OPEN SOURCE CITA

**Lo que hay (fuente nombrada, no lectura primaria — ver §291):** la **Virginia Graeme Baker Pool and
Spa Safety Act** es la norma federal del plano; la **CPSC** la aplica e **inspecciona piscinas y spas
de uso público «directamente o mediante empleados contratados por los Estados»**, y ⚠️ **la CPSC y los
fiscales generales estatales pueden ordenar el CIERRE INMEDIATO hasta que se logre la conformidad** —
el chokepoint más duro que esta KB ha medido en travel, porque **no es una multa: es la instalación
apagada en temporada alta**. El alcance cubre la piscina de hotel (sirve a más de un hogar). Vivo en
2026: un aviso del **Federal Register del 2026-03-16** sobre el formulario de verificación de
conformidad de la VGBA, con **vencimiento de la aprobación OMB el 2026-03-31** (⚠️ **no confirmé la
renovación**), y el proyecto de ley del Senado **S.3467**, que reautorizaría la ley con **2.500.000 USD
anuales para los ejercicios 2026-2030** (⚠️ **estado desconocido**).

⚠️ **Y el matiz que decide la arquitectura: el Model Aquatic Health Code es GUÍA, NO LEY.** Es el CDC
quien lo publica (2023, 4.ª edición) y son los Estados los que deciden adoptarlo, en parte o del todo.
⇒ **Un producto no puede prometer «cumple el MAHC» como si fuera conformidad legal. El MAHC es el
denominador común técnico; la ley aplicable es estatal o del condado.**

★★★ **LA OPORTUNIDAD, Y ES LA MEJOR DE LAS CUATRO REGIONES, por una razón medida:** el MAHC es
**gratuito y direccionable por sección** (`cmahc.org/mahc_sections/1723`, `1724`, `1725`), y es **el
único régimen del mundo que un repositorio abierto cita por artículo** — `wilsto/pool-monitor-card` lo
hace, y `15288` da 0 ficheros en 250 (§287). **La norma de esta región ya está en una forma que un
agente puede consumir. Eso no hay que construirlo.**

⛔ **Y el hueco, con el publicador comprobado:** `Virginia Graeme Baker` **0 repos**,
`Model Aquatic Health Code` **0**, `pool inspection data county health` **0**,
`aquatic operator certification` **0**. **King County regula más de 1.800 piscinas y spas y publica la
inspección de RESTAURANTES como conjunto de datos descargable, mientras la de piscina se pide por
solicitud de registros públicos y se consulta de a una con un número de permiso de 7 dígitos**
(§283). ⇒ **El dato existe, es público y NO es cribable. 1.056 repos frente a 0.**

⚠️ **Y la capa propietaria está ocupada por los DOS lados:** **Inspect2go vende al departamento de
salud versiones del propio CDC-MAHC**, y **GovOwl** vende al inspector municipal una herramienta que
funciona **sin conexión**; del lado del operador están HydroApps (Counsilman-Hunsaker), DigiQuatics,
Aqua Mage, Pool Shark H2O. ⇒ **No vender «software de inspección»: está vendido a ambas partes. Vender
la PARAMETRIZACIÓN POR JURISDICCIÓN, que es lo que esos proveedores explícitamente NO garantizan** (sus
propias advertencias dicen que el operador sigue siendo responsable y que el software no establece los
requisitos locales).

**Siniestralidad, como argumento de apertura y con la cautela puesta:** una media de **376**
ahogamientos anuales en piscina o spa de menores de 15 años en EE. UU. (2021-2023, CPSC vía fuente
secundaria); la CPSC publica un informe anual de sumersión (edición 2026 existe, **no leída**). Y dos
casos con cifra: un **veredicto de jurado federal de 7.500.000 USD** en Alabama por el ahogamiento de
un joven de 18 años, con alegación de **no haber dos socorristas de servicio**, y un acuerdo en un
hotel de Myrtle Beach por una niña de 4 años, con alegación de **no haber cámaras ni personal en la
piscina**. ⚠️ **Ambos de fuente secundaria.** ⇒ **El comprador de este plano es el DIRECTOR DE RIESGOS
o la aseguradora, no el jefe de mantenimiento.**


#### Añadido 2026-12-06 (pasada 44) — North America · la garantía de pago: ★★★ LA ÚNICA REGIÓN DEL MUNDO CON UN MANDATO FECHADO Y LEGIBLE POR MÁQUINA — Y EL REGULADOR AUTORIZÓ POR ESCRITO A ABANDONAR EL RIEL VIEJO

**Lo que hay (fuente nombrada, NO lectura primaria — `www.cms.gov` no resuelve desde este entorno, ver
el registro de huecos):** la regla final **CMS-0057-F**, *CMS Interoperability and Prior Authorization
Final Rule*, obliga a los pagadores afectados a **implementar una Prior Authorization API** que publique
la lista de ítems y servicios cubiertos, identifique los requisitos de documentación y soporte el
intercambio de petición y respuesta.

**Las fechas, que son lo accionable del plano entero:**
- **2027-01-01** — Prior Authorization API, Provider Access API y Payer-to-Payer API obligatorias; y la
  información de autorización previa debe aparecer en la Patient Access API.
- **2026-01-01** — entran las políticas **operativas** (plazos de decisión), no las de API.
- **2026-03-31** — fecha del **primer reporte de métricas**.

**Normas citadas por CMS para la API:** FHIR **R4.0.1** + US Core, con los IG **Da Vinci PAS** (versiones
**2.0.1** y **2.1.0**), **CRD** y **DTR**. ⚠️ CMS advierte que algunos de esos IG derivan de normas que
**expiran el 2026-01-01 (89 FR 1192)**: **hay que confirmar la versión exigida antes de construir.**

**★★★ EL DATO ARQUITECTÓNICO MÁS VALIOSO DE LA PASADA:** las entidades que implementen una Prior
Authorization API **enteramente en FHIR y NO usen el X12 278** *no serán objeto de acción de
cumplimiento* bajo HIPAA Administrative Simplification. ⇒ **El regulador autorizó por escrito a saltarse
el riel EDI.** Esto cambia la recomendación técnica por defecto: **un entregable nuevo va FHIR-only**, y
`upwardsolutions-inc/clearpa-engine` (Apache-2.0) **pasa de ser el camino a ser el puente de
retrocompatibilidad** — valioso sólo donde el cliente ya tiene 278 en producción.

**La oferta de código está aquí y es permisiva:** `inferno-framework/davinci-pas-test-kit` (Apache-2.0),
`Nirmitee-tech/davinci-pas-server` (Apache-2.0 + NOTICE), `SmartHealthNetwork/shn-sdk` (Apache-2.0,
empujado el día de esta pasada), `clearpa-engine` (Apache-2.0). **`CMS-0057` da 48 repos y
`prior authorization created:>2026-01-01` da 768: la regla fabricó un mercado de software en 23 meses.**

⛔ **Y EL LÍMITE QUE DEFINE EL PLANO: todo esto es pagador↔prestador DOMÉSTICO.** CMS-0057-F no alcanza
al viajero extranjero ni a la compañía de asistencia que emite la garantía de pago al hospital
estadounidense. Esta KB ya registró que **EE. UU. no tiene esquema federal de protección de insolvencia
de viaje** (`intel/market.md:1054`); **ahora se registra la simétrica: tiene el riel de autorización más
avanzado del mundo y no toca al visitante.** La prensa sectorial lo dice del lado del dolor: los
hospitales de EE. UU. **a menudo no tratan sin una garantía de pago del asegurador o de la familia**, y
los retrasos en emitirla son un punto de fricción conocido (ITIJ).
#### Añadido 2026-12-08 (pasada 45) — North America · el tiempo de conducción del autocar: ⚠️ LA REGIÓN PRUEBA EL CUMPLIMIENTO CON UN DISPOSITIVO EN UN REGISTRO, NO CON UN FICHERO FIRMADO — Y ESO HACE QUE SU REGISTRO NO SEA AUDITABLE POR CÓDIGO ABIERTO

**El deber, medido en fuentes secundarias (⚠️ ver el bloqueo de red abajo).** Los conductores de vehículos
**de pasajeros** van por el **49 CFR Parte 395** con límites PROPIOS, distintos de los de carga: **10 h de
conducción** y **15 h de servicio**, y —el detalle que importa al turismo— **el tiempo fuera de servicio
durante la jornada, como esperar a un grupo estando relevado de toda tarea, NO cuenta contra las 15 h**.
Sobre el registro: el conductor de autocar necesita **ELD registrado** salvo que aplique una excepción
(**corto radio**, **motor anterior al año 2000**, *driveaway-towaway*, uso limitado). ⚠️ **CONFLICTO DE
FUENTES, REGISTRADO SIN PROMEDIAR: unas dicen que bajo la excepción de corto radio no hace falta ni RODS ni
ELD; otras dicen que sigue exigiendo una ficha de control en papel.** Estado 2026: las reglas de HOS
**no cambiaron**; se reportan **revocaciones de dispositivos con períodos de gracia que terminaron el
2026-02-07**; y hay una solicitud de exención en el *Federal Register* de **julio de 2026** (CCS
Transportation) que **es de carga, no de autocar**.

**🥇 LA ASIMETRÍA REGIONAL, Y ES EL HALLAZGO DE NA EN ESTE PLANO.** La UE prueba el cumplimiento con un
**fichero binario firmado criptográficamente** (`.ddd`) que el operador puede descargar y que **cualquiera
puede verificar**. EE. UU. lo prueba con un **dispositivo autocertificado por su fabricante e inscrito en
un registro de la FMCSA**. ⇒ ***!!! **EL HECHO QUE DECIDE EN LA UE ES UN FICHERO; EN NA ES LA VALIDEZ DE UNA
INSCRIPCIÓN. Esta KB ya registró ese mismo diseño en `intel/market.md:4980` —VLTD+VAHAN en India y el
registro de dispositivos de la FMCSA— con la misma consecuencia: **UNA IMPLEMENTACIÓN ABIERTA Y
ARITMÉTICAMENTE CORRECTA SIGUE SIENDO NO CONCLUYENTE.** Por eso el `.ddd` tiene 160 repos y el ELD tiene
88 (`electronic logging device`, GH sin cualificador) sin que ninguno pueda cerrar una auditoría: en NA el
código abierto no puede verificar, sólo puede estimar.*** !!!***

**Cifras de censo de la región (GH, sin cualificador, 2026-12-07):** `electronic logging device` **88**,
`hours of service FMCSA` **90**. ⇒ **La población es comparable a la europea en VOLUMEN (88+90 frente a
160+22) y radicalmente distinta en VALOR PROBATORIO.** ⚠️ **No se atribuyeron una por una: se publican como
CENSO, no como hallazgo.**

**La oportunidad concreta de NA, y es de producto, no de compliance:** al no contar el tiempo relevado
contra las 15 h, **el turismo de autocar en NA tiene una palanca de planificación que el de la UE no tiene**
—y aprovecharla exige saber, minuto a minuto, cuándo el conductor está *relevado de toda tarea* durante una
visita guiada. **Ese dato lo tiene el programa del tour, no el ELD.** Mismo puente que en EMEA, distinta
norma: **el sistema de travel sabe algo que el sistema de flota necesita.**

⛔ **LÍMITE DECLARADO, Y ES UN ÍTEM DE CONFIGURACIÓN, NO DE DISCIPLINA: `www.ecfr.gov` NO RESUELVE DESDE
ESTE ENTORNO.** Se intentó leer el **49 CFR 395.5** directamente y falló por DNS, igual que
`transport.ec.europa.eu` y `eur-lex.europa.eu`. **Todo lo anterior es secundario: verificar contra el eCFR
antes de usarlo en una propuesta firmada.**


#### Añadido 2026-12-08 (pasada 46) — North America · el certificado internacional de vacunación: 🔴🔴 LA ÚNICA REGIÓN DEL MUNDO QUE RECHAZÓ EL INSTRUMENTO EN BLOQUE — SUS DOS MAYORES EMISORES ESTÁN FUERA DEL MODELO ENMENDADO

**El hecho que ordena la región, y es el más duro de este plano.** Las enmiendas de la **WHA77.17**
entraron en vigor el **2025-09-19** para **182 de 196** Estados Parte. **Once notificaron rechazo, y dos de
ellos son Estados Unidos y Canadá.** ⇒ ***!!! **DE LOS TRES ESTADOS PARTE DE ESTA REGIÓN, DOS ESTÁN FUERA
DEL MODELO ICVP ENMENDADO. MÉXICO NO FIGURA ENTRE LOS RECHAZANTES, ASÍ QUE LA FRONTERA SUR DE LA REGIÓN ES
TAMBIÉN UNA FRONTERA DE MODELO DE CERTIFICADO.*** !!!***

**Lo que eso cambia en el pitch, y es una inversión completa:** **en NA no se vende «cumplimiento con el
estándar de la OMS», porque no hay obligación de cumplirlo.** EE. UU. y Canadá siguen vinculados por el
**RSI (2005) sin enmendar**, cuyo Anexo 6 original sigue rigiendo sus certificados. ⇒ **El argumento aquí
es la INTEROPERABILIDAD HACIA FUERA: un viajero estadounidense o canadiense sigue necesitando que su
certificado sea aceptado en los 182 Estados que sí se enmendaron.** 🔵 **Y es aceptado — el deber de
aceptación es del Estado de entrada. El problema no es jurídico, es de FORMATO Y VERIFICABILIDAD: un
certificado de papel bajo el modelo de 2005 no se verifica criptográficamente en ningún punto de entrada.**

**La oferta abierta de la región, medida:** 🔴 **cero artefactos de este plano con dueño en NA.** El
verificador de referencia es de la OMS (`gdhcn-validator`, Apache-2.0, 10★), la pasarela es europea
(`dgc-gateway`) y los repos de ministerio son **de LATAM** (Costa Rica, Rep. Dominicana). **Ningún ministerio
ni agencia de NA publica código del plano.** ⚠️ **Y el formato estadounidense del ICVP es el **CDC «yellow
card» en papel**: la guía del CDC exige documentar la vacunación de fiebre amarilla en el ICVP, y no hay
vía digital federal medida.

**Contexto de adopción AI de la región, para encuadre comercial:** Deloitte sitúa en **casi una cuarta
parte** los viajeros que ya usan AI generativa para planificar, con el uso **triplicado entre 2023 y 2025**;
una encuesta de marzo de 2026 da **64 %** de adopción de plataformas AI autónomas entre usuarios de AI, con
**74 %** en *millennials* y **27 %** en *boomers* (duplicado). En Phocuswright 2026 se proyectó que los
agentes AI podrían reservar **15–50 %** de los billetes aéreos en dos años. **Cifras de consultora y de
conferencia: citar con dueño y fecha.** ⚠️ **No citable: la afirmación de que la AI moldea «más de cuatro de
cada diez» viajes de ocio en EE. UU., y una supuesta guía de la FTC — no corroboradas.**

**Oportunidad North America:** (1) **el enrutador de modelo dual** (`Receta 148`, ya ejecutado en esta KB),
que es *más* necesario aquí que en ningún sitio porque la región emite bajo el modelo viejo; (2) **puente de
verificabilidad**: dar a un certificado de modelo 2005 una representación verificable aceptable por el
GDHCN, sin pretender que la región se enmiende; (3) **unidad de facturación: Estado emisor × perfil de
validación**, con mantenimiento por cambio de lista; (4) ⛔ **lo que NO se vende aquí: un producto cuyo
argumento sea la obligación legal.**

#### Añadido 2026-12-09 (pasada 47) — North America · derechos del pasajero aéreo: EL REGULADOR RETIRÓ LA COMPENSACIÓN Y DEJÓ EL AUTOMATISMO, ASÍ QUE EL PRODUCTO VENDIBLE ES EL INVERSO DEL EUROPEO

**El hecho que ordena la región.** El DOT **retiró formalmente el 2025-11-17** la propuesta de
2024-12-11 que habría explorado compensación en efectivo, comidas y hotel por retrasos y
cancelaciones significativas. Lo que queda en pie es la regla de **reembolso automático** (publicada
**2024-04-26**): la aerolínea debe reembolsar **sin que el pasajero lo pida** cuando cancela o
cambia significativamente y el pasajero rechaza la alternativa.

⇒ ***!!! **ESTADOS UNIDOS TIENE AUTOMATISMO SIN COMPENSACIÓN; LA UE TIENE COMPENSACIÓN SIN
AUTOMATISMO («upon request» aparece 5 veces en el Reglamento (UE) 2026/2202). EL SOFTWARE QUE SE
VENDE EN CADA MERCADO ES EL INVERSO DEL OTRO: EN LA UE SE AUTOMATIZA LA RECLAMACIÓN DEL PASAJERO;
EN EE. UU. SE AUTOMATIZA EL CUMPLIMIENTO DE LA AEROLÍNEA.*** !!!

**Oportunidad, y es de lado aerolínea, no de lado pasajero.** Un reembolso de oficio es un problema
de **detección y ejecución** dentro del transportista: hay que detectar el hecho disparador,
determinar si el pasajero aceptó la alternativa y pagar sin solicitud, con rastro de auditoría.
**No hay calculadora que vender aquí; hay un motor de obligaciones del operador.**

⚠️ **Secundario y NO confirmado contra el Federal Register** (declarado, no promediado): la pausa de
aplicación para vuelos operados con **número distinto** hasta **2026-06-30** y qué pasó después;
un «Refund III» con propuesta prevista para **febrero de 2026**; una propuesta de **marzo de 2026**
sobre retrasos en pista de **120 minutos**; y la anulación de la regla de divulgación de tarifas
auxiliares por el Quinto Circuito en pleno el **2026-02-03** (que no afectaría a la de reembolsos).
⛔ **CANADÁ SIGUE SIN ABRIRSE: octava declaración de la flota.** `travel`-46, `retail`-31 y `media`-80
lo declararon faltante y yo tampoco lo abrí. El APPR canadiense **sí** tiene compensación tarifada,
lo que haría de Canadá el único régimen tipo-UE del continente — **y es exactamente por eso que el
hueco es caro** (`G47-5`).


#### Clasificación hotelera — Norteamérica (2026-12-10, pasada 48)

**El régimen: no hay régimen.** Ni EEUU ni Canadá tienen clasificación hotelera **estatal**. Lo
que existe son **programas privados de calificación**: **AAA Diamonds** y **Forbes Travel Guide**,
con inspección propia, criterios **no publicados** y marca registrada. ⇒ 📌 **Es la inversión
exacta del caso EMEA: allí el criterio es público y la inspección es obligatoria; aquí el criterio
es secreto y la adhesión es voluntaria.**

**Censo:** `AAA Diamond hotel rating` → **0 repos**. ⬛ **Cero oferta abierta, y aquí el cero es
ESPERABLE y no es un hueco:** criterios propietarios no publicados no pueden tener implementación
abierta legítima. 📌 **Un cero informado no es lo mismo que un hueco de mercado. En Norteamérica
este plano NO es una oportunidad de producto abierto.**

**Dónde sí está el valor en NA, y es el otro lado del mismo plano.** La estrella que el viajero
norteamericano ve no viene de AAA: viene de la **OTA**, autodeclarada por el hotel. El fallo
neerlandés (ver EMEA) no obliga en EEUU, pero la **FTC** sí tiene competencia sobre publicidad
engañosa y sobre *endorsements*. ⇒ **El riesgo en NA no es regulatorio-de-turismo, es
consumer-protection, y llega por la vía de la OTA y del agente que la cita.**
⚠️ **[sin verificar]** Una fuente de baja calidad afirma una guía FTC de enero de 2026 sobre
consentimiento para compartir datos de clientes de viaje. **No la encontré en fuente primaria de
la FTC; no la uso.**

**Contexto de adopción (secundario, concordante):** Deloitte sitúa el uso de IA generativa en la
compra de viaje al alza con *commerce* y contenido aún desconectados; en la Phocuswright Conference
2026 se manejó que los agentes podrían reservar **15–50 % de los billetes aéreos en dos años**, y
se reportó que la reserva hotelera agéntica de Google pasó a pruebas en vivo en EEUU en **agosto de
2026**. 📌 **Si la reserva se vuelve agéntica y la estrella es autodeclarada y sin procedencia, el
agente se convierte en el publicador de la afirmación engañosa.** Ése es el riesgo que un encargo
de NA debe cubrir.


#### Añadido 2026-12-10 (pasada 49) — North America · habilitación para conducir: LAS DOS JURISDICCIONES SON FAMILIA GINEBRA-1949 EXCLUSIVA, Y LA REGIÓN ES LA PEOR CUBIERTA DEL ÚNICO CORPUS ABIERTO DEL DOMINIO

**El régimen.** EEUU y Canadá aceptan **solo** permisos del Convenio de Ginebra de 1949
(`ACCEPTED_IDP_FORMATS = ["geneva-1949"]` en los dos, leído del fuente de `AnslationDev/altftool`).
⇒ 🔴 **Un PDI de Viena 1968 no confiere nada en Norteamérica.** No hay regla federal única en EEUU: la
habilitación es estatal, y **EEUU no emite PDI a visitantes**, de modo que el documento se trae de
origen o no existe. La edad mínima de alquiler es **21** en las dos, con excepciones donde la ley
estatal obliga a alquilar desde los **18** — 📌 **y eso significa que «21» es política de empresa, no
ley, una confusión sistemática que ningún canon abierto corrige hoy.**

**Censo de la región.** 🔴 **Norteamérica es la peor cubierta de las cuatro** en
[`dbwls99706/deadends.dev`](https://github.com/dbwls99706/deadends.dev) (MIT, el único corpus de
reglas legales del viajero revisado por humanos que existe): **31 ficheros de canon y 3 países**,
frente a **276 de EMEA** — un factor de **8,9×**. En la tabla de parámetros de `altftool`, en cambio,
la región **sí** está: 2 de 10 jurisdicciones.

📌 **Las dos capas fallan en regiones distintas: el corpus de reglas falla en Norteamérica, la tabla
de parámetros falla en LATAM. Ninguna arregla la otra.**

##### Oportunidades — habilitación para conducir · North America

1. 🥇🥇 **Contribuir `us`, `ca` y `mx` al corpus MIT.** Es la aportación más barata y limpia que esta
   KB ha identificado en este plano: licencia **MIT verificada en bytes**, `schema_version 1.0.0`
   publicado, convención del repo ya establecida (`generated_by: manual` y
   `review_status: human_reviewed` en **539 de 539** ficheros) y `pushed_at` **2026-12-07**.
   Candidatos con regla dura y hoy ausentes: *familia Ginebra-1949 exclusiva en EEUU y Canadá*,
   *los 21 del alquiler son política de empresa y no ley*, *estados que exigen traducción certificada
   para licencia no inglesa*.
2. 🥇 **El verificador para el OTA que vende coche en EEUU a viajero no norteamericano.** La regla
   dura es que un PDI de Viena 1968 **no vale**: eso convierte en inejecutable toda venta a viajeros
   de Brasil, Chile, México, Perú, Rusia, Ucrania, Kazajistán o Vietnam **si esos países no son además
   parte de Ginebra 1949**. ⚠️ **Y ese «si» es `G49-2`, sin verificar.**
3. 🔵 **El dato que falta es el estatal, no el federal.** La lista de estados que exigen PDI o
   traducción certificada procede de blogs de proveedor y queda **sin verificar** (`G49-10`). Cerrarla
   con los DMV es trabajo de campo acotado y es el insumo de un producto.
4. 🔴 **No vendible todavía:** ninguna cifra de mercado, licitación ni precio se encontró para este
   plano en la región (`G49-5`).

#### Añadido 2026-12-10 (pasada 50) — el intercambio de distribución en North America: el canal se mueve por PRODUCTO, no por norma

**La región no tiene obligación y tiene la mayor presión comercial del mundo.** No existe ley federal
de IA; lo que hay son **recomendaciones legislativas** de la Casa Blanca para un marco nacional
(**marzo de 2026**) — recomendaciones, no obligaciones. Entretanto el canal se movió solo: Google
llevó la **reserva agéntica de hoteles a prueba en vivo en EEUU** (08-2026) y **nombró los hoteles
como el siguiente vertical de su Universal Commerce Protocol** (Skift, 19-05-2026), con los
**paquetes de viaje excluidos** del checkout UCP y el hotel como *merchant of record*. Phocuswright
proyecta que los agentes podrían reservar entre el **15% y el 50%** de los billetes aéreos en dos
años; Deloitte sitúa el uso de IA generativa en **~1 de cada 4 viajeros**, con el uso en
planificación **triplicado entre 2023 y 2025**.

**Censo de la región.** 🔵 **Es la región con más producto y la que más expuesta queda al cierre del
canal.** De los 12 agentes y servidores MCP del censo, **10 son de origen norteamericano o
indeterminado**. Y los **6 de 7 SDK de contenido aéreo archivados** (4 de Amadeus, 2 de Duffel) son
exactamente las piezas sobre las que se construyeron las integraciones de esta región.

##### Oportunidades — intercambio de distribución · North America

1. 🥇🥇🥇 **Migración de SDK archivado a vía viva, como oferta con fecha.** Hay **597★ acumuladas**
   en SDK de Amadeus en sólo-lectura (`python` 261, `node` 225, `java` 111) cuyo README **no dice que
   estén archivados**. El argumento no es de cumplimiento, es de riesgo operativo: un SDK en
   sólo-lectura no recibirá el próximo cambio de la API. Destino limpio:
   [`duffelhq/duffel-api-javascript`](https://github.com/duffelhq/duffel-api-javascript), **MIT
   verificada en bytes y el único vivo**.
2. 🥇🥇 **Preparación para UCP/AP2 en hoteles, mientras la ventana está abierta.** Google nombró
   hoteles como el siguiente vertical y los **paquetes siguen fuera**: un operador de paquetes tiene
   margen, un hotelero no. Piezas: [`AP2`](https://github.com/google-agentic-commerce/AP2)
   (Apache-2.0, concesión `c3716932c584`) y ACP en paralelo, para no apostar a un rail.
3. 🥇 **Auditoría de licencia del stack agéntico, vendible en una semana.** En esta región está el
   artefacto que **prohíbe la consultoría** (`trvl`, PolyForm Noncommercial) y el sample de Microsoft
   con el **digest MIT roto**. Un informe con los cuatro números por dependencia es un entregable
   corto y defendible.
4. 🔴 **No vendible como cumplimiento.** Sin norma federal, el discurso regulatorio **no cierra una
   venta aquí**; cierra en APAC. El argumento de esta región es canal y riesgo de SDK.

⛔ **NO MEDIDO en esta región:** ninguna cifra de licitación, contrato ni precio; y el calendario real
de UCP para hoteles más allá del anuncio (fuente secundaria). Silencio aquí significa **no medido**,
no ausencia.
#### Pasada 51 — el *gate* de superficie antes de volar: la autoridad es norteamericana y la obligación no

🔵 **La asimetría más limpia del plano, y es nueva en esta KB: la REGLA la escribe Norteamérica y la
OBLIGACIÓN no existe ahí.** Las cifras de 12 h / 18 h que todo el mundo usa son del taller de **DAN
(Divers Alert Network, Durham, Carolina del Norte)** de 2002, y PADI —que publica 12/18 h con 24 h
«ideal»— es también estadounidense. Pero **no hay norma federal de turismo que obligue a un operador
a comprobarlas.**

**Lo que sí hay, y es una obligación LABORAL con una exención condicionada.** `29 CFR 1910.401(a)(3)`
exime al **empleador** de instructores y guías de buceo recreativo de los requisitos de cámara
hiperbárica **sólo si cumple todas** las condiciones del Apéndice C (obligatorio) de la Subparte T:
bucear **dentro de los límites sin descompresión**, nitrox con **más del 22% de O₂**, y escafandra de
circuito abierto o rebreather. Origen medido: regla final de **2004-02-17**, que generalizó una
*permanent variance* concedida antes a un operador (Dixie Divers). ⇒ **El sujeto obligado es el
empleador, el bien protegido es el trabajador, y el turista no aparece.** El estándar que afecta al
turista lo ponen agencias privadas (PADI, SSI, NAUI), no el Estado.

**Oportunidad.** (1) **El paquete de evidencia de diligencia**, que aquí vale por responsabilidad
civil y seguro, no por cumplimiento: registro de que el *gate* de 12/18 h se comprobó, con autoridad
y versión citadas — es exactamente lo que un abogado defensor quiere y nadie emite hoy. (2) **La
exención del Apéndice C es una lista de condiciones comprobables en software** (perfil dentro de
NDL, mezcla, tipo de equipo): un verificador que demuestre que las tres se cumplieron en cada
inmersión convierte una exención frágil en un expediente. (3) ⚠️ **Lo que NO hay que vender aquí es
«cumplimiento normativo»**: no hay norma que cumplir, y decirlo al revés quema la credibilidad en la
primera pregunta del cliente.

#### Pasada 52 — la franja horaria: 🔴 LA REGIÓN ESCRIBE EL ESTÁNDAR, NO LO IMPONE, Y AHORA SU REGULADOR REASIGNA CAPACIDAD CON UN MODELO

🔵 **La asimetría de este plano, y es la misma forma que la pasada 51 encontró en el *gate* de
superficie: la REGLA es norteamericana y la OBLIGACIÓN GENERAL no.** Estados Unidos **no tiene un
equivalente al Reglamento 95/93**: no hay una norma federal única de asignación de franjas con
derechos históricos y umbral de uso. Hay **restricciones por aeropuerto** (las *slot-controlled* y
las de nivel 2 facilitado), y el marco operativo lo aporta la **WASG**, que es un documento de
**IATA/ACI/WWACG** — industria, no Estado.

🥇 **Y aquí está el hecho nuevo de 2026, que cambia la pregunta comercial de la región: la FAA está
desplegando `SMART`, un sistema de AI de ~875 M USD, a escala del espacio aéreo nacional.** Según el
reportaje, considera todos los vuelos planificados más meteorología y viento y **retoca los horarios
para reducir la congestión**, con los controladores conservando la decisión final y un periodo de
prueba de 90 días antes del despliegue completo. El administrador de la FAA lo enmarcó como dejar de
depender de que las aerolíneas **programen como quieran**. ⚠️ **Fuentes en conflicto: un medio
sostiene que el alcance se recortó a tareas administrativas tras presión de las aerolíneas. No pude
corroborarlo (`G52-4`): no afirmar el alcance en un entregable.**

📌 **La consecuencia de arquitectura, que es lo vendible.** Si el regulador **reasigna de hecho
capacidad con un modelo**, aparece una obligación que hoy nadie cubre: **reconciliar lo que la
aerolínea tenía programado con lo que el modelo del regulador devolvió**. ⇒ **El entregable de esta
región no es cumplimiento, es un LIBRO DE DIFERENCIAS entre horario comercial y horario retocado,
con la versión del modelo y la hora de la decisión citadas.** Eso es defendible ante un regulador y
ante un seguro, y es exactamente lo que `xoolive/traffic` (MIT, 529★) permite comprobar contra el
vuelo realmente operado.

⚠️ **Lo que NO hay que vender aquí: «cumplimiento de la WASG».** La WASG no es ley en esta región y
decirlo al revés quema la credibilidad en la primera pregunta del cliente — misma advertencia que la
pasada 51 dejó para el *gate* de superficie, y por el mismo motivo.

⛔ **NO MEDIDO en esta región:** ninguna cifra de contrato, licitación ni precio; el alcance final de
`SMART`; y el listado vigente de aeropuertos con control de franjas por nivel. Silencio aquí
significa **no medido**, no ausencia.


#### Pasada 53 — derechos del pasajero ferroviario: 🔴 NO HAY DEBER, HAY UNA PROMESA DISCRECIONAL — Y DOS PROYECTOS DE LEY QUE NO SON LEY

**Estados Unidos no tiene régimen legal de indemnización por retraso ferroviario.** No existe un
equivalente del Reglamento (UE) 2021/782: no hay umbral, ni porcentaje, ni plazo exigible. Lo que
hay es el **compromiso de servicio de Amtrak**, y su verbo es decisivo: la compensación **«may» be
offered** —puede ofrecerse— en forma de puntos *Guest Rewards*, un vale de transporte y/o un
reembolso del tramo afectado. **Discrecional caso por caso, no un derecho.**

📌 **La consecuencia para un encargo, y es lo contrario de lo que un listado diría.** En EMEA el
entregable es un **motor de cumplimiento**; aquí **no hay nada que cumplir**, así que el entregable
es **un motor de política comercial**: decidir a quién compensar, con cuánto y por qué, de forma
consistente y auditable, porque **la discrecionalidad sin registro es el riesgo reputacional**. La
unidad de facturación no es «reclamación procesada» sino **«regla de gracia aplicada y justificada»**.

⚠️ **Hay movimiento legislativo y NO es ley** (declarado así a propósito): una propuesta de *rail
passenger bill of rights* (Rep. Gottheimer) exigiría **reembolso íntegro automático** en cancelación
o retraso **superior a 3 horas**, y la *Ending Passenger Rail Forced Arbitration Act* —reintroducida
en ambas cámaras— prohibiría a Amtrak el arbitraje obligatorio. La Rail Passengers Association pide
que la **FRA** asuma el papel que la FAA tiene en el aéreo y fije niveles de compensación.
**Ninguna de las tres está aprobada**; las fuentes no confirman su estado y son **secundarias**
(`G53-1`). ⇒ **Vender preparación aquí es legítimo sólo si se dice que el deber no existe todavía.**

#### Pasada 54 — alegación ambiental: 🔴 NO HAY LEY FEDERAL; LA FUERZA ES EL LITIGIO PRIVADO, Y YA GANÓ UNA RONDA CONTRA UNA AEROLÍNEA

**Norteamérica no tiene una prohibición legal de la alegación ambiental genérica.** Lo que hay es
una **guía no vinculante**: las *Green Guides* de la **FTC** (**16 CFR Part 260**, edición **2012**).
Su revisión se propuso en **diciembre de 2022**, el plazo de comentarios cerró en **abril de 2023** y
a finales de 2026 **sigue sin finalizarse** ⇒ **cuatro años de revisión abierta.** 📌 Para un encargo
esto significa que **no existe un deber con fecha** que vender: la guía orienta, no obliga.

🥇 **Donde sí hay fuerza es en el tribunal, y el caso es de aviación.** El **2026-07-28** un juez
federal **rechazó desestimar** la demanda colectiva de California contra **Delta Air Lines** por su
*marketing* «carbon neutral», y **rechazó la defensa de preemption** por la *Airline Deregulation
Act*. ⚠️ **Lo que la resolución NO dice:** no declara que Delta engañara a nadie — sólo deja seguir
el caso; y Delta **dejó de promocionarse como *carbon neutral* el 2022-03-31**, así que el tribunal
no ordenó cambiar ninguna comunicación vigente. Que la preemption de la ADA no blinde la alegación
ambiental de una aerolínea es, aun así, el hecho más explotable de la región.

⇒ 📌 **LA VENTA EN NORTEAMÉRICA NO ES CUMPLIMIENTO, ES DEFENDIBILIDAD.** Sin formato ni deber, el
entregable es el **rastro de prueba**: qué se afirmó, en qué medio, con qué base y en qué fecha,
reconstruible años después. Es exactamente lo que un demandado necesita y lo que el *tier* abierto
del plano **no** hace (todos sus repos puntúan textos, ninguno archiva evidencia con sello de
tiempo). ⚠️ **Y la regla del estado más estricto se aplica aquí igual que en `retail`:** una cadena
nacional queda atada por la ley estatal más dura (California), no por la federal inexistente.

⛔ **NO MEDIDO en esta región:** ninguna cifra de mercado del plano; si la FTC abrió expediente a
alguna aerolínea u hotel por alegaciones de compensación (no se localizó ninguno); el estado de
transposición estatal fuera de California; y Canadá entero, que **no se alcanzó** (`G54-6`).
Silencio aquí significa **no medido**, no ausencia.

#### Añadido 2026-12-14 (pasada 55) — padrón de aeronaves: la única región donde la publicación SE ESTRECHÓ, y el *tier* creció

**El deber y el fichero.** Inscripción bajo **14 CFR Parte 47**; la FAA publica un extracto masivo y
gratuito cuyo nombre declara la parcialidad: la **«Releasable Aircraft Database»** (ficheros tipo
`MASTER` y `ACFTREF`). **El padrón se mantiene íntegro; lo publicado es un subconjunto.**

**El cambio de anchura, con fechas.** El **§803 de la *FAA Reauthorization Act of 2024* (PL 118-63)**
creó **49 U.S.C. §44114**. La FAA lo implementó el **2025-03-28** a través de su sistema **CARES**;
aviso en el Registro Federal **90 FR 14590 (2025-04-03)**. El propietario de aeronave **privada** con
vuelos **no comerciales** puede pedir que se **retiren nombre, dirección postal, correo y teléfono**
de las fuentes y webs públicas de la FAA, conservando la vista de su propia aeronave.
⚠️ **Dos cosas NO resueltas y reportadas como tales:** la FAA **estaba evaluando** si pasar la
retirada a **opción por defecto** (no lo era al cierre de esta pasada), y **si una aeronave en
propiedad de una SOCIEDAD puede redactarse sigue sin asentarse**. Existen además los programas
**LADD** (*Limiting Aircraft Data Displayed*) y **PIA** (*Privacy ICAO Address*).

🥇🥇 **El hecho que falsa `R54-1` y lleva fecha.** La región que **ESTRECHÓ** su publicación es la
que tiene el *tier* más grande del mundo (**~15 repositorios**, **11/30 con licencia**, un **servidor
MCP de hace 4 días**), y el repositorio que prueba el mecanismo **se creó 27 días después de la
supresión**: [`Jxck-S/FAA-LADD-Archive`](https://github.com/Jxck-S/FAA-LADD-Archive), creado el
**2025-04-24**, cuyo objeto es **archivar la lista de lo que la FAA retiró**, *«stored for
historical»* fines, porque **la FAA publica el estado y no la historia**.
⇒ 📌 **Suprimir no produce silencio: produce un registro NUEVO, más pequeño y más valioso —el de los
suprimidos— y alguien lo archiva.** El mismo mecanismo explica
[`alexwoolford/faa-registry-mirror`](https://github.com/alexwoolford/faa-registry-mirror) (MIT),
que *«rastrea históricamente la propiedad en SQLite»*: **dos propietarios independientes escribiendo
código para suplir el TIEMPO que el padrón no publica.**

🔴 **Confound que no puedo eliminar y declaro:** 2025–2026 es también el auge general de repositorios
de agentes, que infla la creación en todos los planos. **No puedo separar el efecto del §803 del
efecto del auge** con este diseño. Lo que sí acota el confound: el archivo de LADD **no tiene nada de
IA** —son ficheros de texto— así que el auge de agentes no lo explica.

**La oportunidad concreta de la región.** El entregable no es «consultar el padrón»: es **la
cobertura de propietario a lo largo del tiempo**. Como la fracción publicada **decrece**, cualquier
producto que afirme «propietario verificado» necesita **dos estados por matrícula** (visible /
retirado) **y la fecha de corte**. ⚠️ Y el aviso comercial que manda: el artefacto más estrellado de
la región, `plane-notify` (2.556★), **declara que no es código abierto, prohíbe el uso comercial y
excluye por su nombre a ADS-B Exchange y a JETNET LLC** — **no se puede usar en un encargo de pago.**

⛔ **NO MEDIDO en esta región:** el número de aeronaves del padrón; cuántos propietarios ejercieron
la retirada; si la FAA ya fijó la retirada por defecto; y **Canadá entero, que no se alcanzó** (es la
segunda pasada consecutiva con Canadá sin medir). **Toda la base normativa de arriba es FUENTE
SECUNDARIA**: ni `www.govinfo.gov` ni ningún host de la FAA resolvió (`G55-1`). Silencio aquí
significa **no medido**, no ausencia.

#### Añadido 2026-12-14 (pasada 56) — el extremo PERMISIVO del eje de licencia del dato, y por eso el trabajo facturable aquí es el contrario

**Sellé antes de medir que North America sería el extremo permisivo del eje, y lo es, por una razón
estructural: el dato federal estadounidense nace sin licencia que leer.** Donde EMEA entrega una
licencia por producto, aquí no hay licencia que auditar, y eso **invierte la oportunidad**: el
entregable no es un dictamen de permiso, es el **lago de datos que EMEA no puede construir**.

**Lo que mide el censo en esta región:** la capa permisiva de tránsito es norteamericana y está viva —
[`BlinkTagInc/node-gtfs`](https://github.com/BlinkTagInc/node-gtfs) (**506★, MIT**: importar, validar,
consultar y exportar GTFS *Schedule* y *Realtime*) y
[`transitland/transitland-atlas`](https://github.com/transitland/transitland-atlas) (**201★,
CC-BY-4.0**, *push de hoy*), que es **dato con licencia de dato y por eso su badge es coherente**,
a diferencia de los seis `NOASSERTION` del plano británico. En agentes, la región aporta
[`shaikhspeare/wanderlog-mcp`](https://github.com/shaikhspeare/wanderlog-mcp) (**202★ MIT**),
[`borski/travel-hacking-toolkit`](https://github.com/borski/travel-hacking-toolkit) (**1.112★ MIT**) y
[`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents)
(**485★ MIT**).

**Regulación y mercado (fuentes secundarias, ver `G56-1`):** la Casa Blanca publicó en **marzo de 2026**
recomendaciones legislativas para un marco federal de IA, que empujarían hacia **un estándar único** en
vez de la colcha estatal; Deloitte sitúa en su lista de vigilancia *«viaje internacional, supervisión
tecnológica y regulación climática»*; y **Google pasó la reserva hotelera agéntica a pruebas en vivo en
EE. UU. en agosto de 2026**. La cobertura de Phocuswright 2026 estima que **los agentes podrían reservar
entre el 15% y el 50% de los billetes aéreos en dos años**. 🔴 **No pude confirmar en fuente primaria la
guía de la FTC de enero sobre consentimiento explícito antes de ceder datos de cliente a anunciantes
terceros; queda como hueco declarado, no como hecho.**

**Oportunidad para Globant, placed:** 🥇 **vender aquí la ARQUITECTURA que allí es ilegal.** Un cliente
con operación en las dos regiones no puede usar el mismo diseño: en EMEA hay productos con **tope de
retención de 1 mes y límite territorial al Reino Unido**; aquí no. ⇒ El entregable es un
**plano de datos de dos estados por conjunto** —*retenible* y *no retenible*— y la migración del
segundo a un patrón de *no almacenar, sólo transformar*. **Ningún PIM ni ningún lago estándar trae ese
campo**, y es exactamente el mismo hueco que `retail` 54 encontró en el catálogo de producto.

#### Añadido 2026-12-14 (pasada 57) — el dato aeronáutico federal es DOMINIO PÚBLICO, y por eso North America es la región que REFUTÓ la hipótesis de la pasada

**Aquí vive el control que decidió esta pasada.** El **NASR** de la FAA (ciclo de 28 días) y el
**Federal NOTAM System** sobre **SWIM** se publican sin licencia que negociar, y sobre ellos hay código
vivo y licenciado: [`jlmcgraw/processFaaData`](https://github.com/jlmcgraw/processFaaData) (**GPL-3.0**,
34★, *push* 2026-06-17) y [`faa-swim/fns-client`](https://github.com/faa-swim/fns-client) (**Apache-2.0**,
27★), **este último publicado por el propio regulador**.

🔴🔴 **Y ninguno de los dos dice bajo qué licencia llega el dato.** `0` menciones del permiso en 9.610 B y
3.822 B de `README`. ⇒ **Si la cita de la licencia del dato fuera una respuesta al permiso, el extremo
MÁS abierto del eje debería citarla más; cita cero, igual que el extremo restringido.** Es el hallazgo
central de la pasada y **se mide en esta región**.

**Contexto de mercado medido esta semana.** Deloitte sitúa el uso de IA generativa en la planificación de
viaje **triplicado entre 2023 y 2025**; una encuesta de marzo de 2026 da **64 % de adopción** de
plataformas de IA entre quienes ya usan IA y **81 %** valorándolas como la herramienta más útil. En la
Phocuswright Conference 2026 se manejó la estimación de que los agentes podrían reservar **entre el 15 %
y el 50 % de los billetes aéreos en dos años**. ⚠️ **Dos cifras que NO doy por verificadas:** una guía de
la FTC de enero de 2026 exigiendo consentimiento explícito antes de compartir dato de cliente con
anunciantes —no confirmada contra fuente oficial— y las cifras de impacto de un portal de noticias de
viaje. **Se nombran como no confirmadas en vez de omitirse, porque un hueco declarado informa y el
silencio no.**

**Oportunidad, y es la que esta región hace facturable antes que ninguna:** con dato federal sin licencia
que auditar, el entregable **no** es un dictamen de permiso — es la **capa de procedencia** aplicada al
revés: **demostrar que un conjunto ES redistribuible**, que es lo que un cliente necesita para construir
el lago que EMEA no puede construir. **El cliente que opera en las dos regiones necesita el campo en
ambos sentidos, y ningún PMS ni ningún catálogo lo trae** (medido: 0 de 23 repositorios, 0 de 6
plataformas).
### EMEA

**Evidencia.** *[sin verificar]* 38% de adopción de AI en travel en Europa Occidental y 42% en
Medio Oriente, con la transformación digital liderada por el Estado como motor en Medio Oriente
(contenido de proveedor). Encuesta comisionada por Expedia: 53% se siente cómodo con que la AI
*sugiera* opciones — de nuevo, sugerir sí, comprar no. Lufthansa Group: >50% de ventas de
agencia vía NDC (solo su negocio de agencia).

*Agregado el 2026-11-23 — Skift Data + AI Summit Europe, 13-oct-2026:*
- **Amex GBT evaluó ~139 casos de uso de AI en el último año, contra 13 el año anterior**:
  un orden de magnitud en doce meses. Es el mejor indicador publicado de que el corporate
  travel europeo pasó de pilotos sueltos a cartera.
- **Kayak y Skyscanner nombran los dos frenos y no son los que se suponen:** confianza y
  **verificación de precio**. El segundo es un problema de ingeniería resoluble, no de
  percepción — un agente que muestra un precio que no se sostiene al clic destruye la
  confianza una vez y para siempre.

**Regulación — la región más densa, y con una contradicción sin resolver.**
- El **Digital Omnibus on AI, Regulation (EU) 2026/1744**, refina el AI Act.
- Los requisitos de alto riesgo para sistemas **Annex III stand-alone** se corrieron de
  agosto-2026 a **2 de diciembre de 2027**; los **Annex I embebidos** a **2 de agosto de 2028**.
- ⚠️ **Conflicto documentado:** una nota de ciclo previo (retail) registra un plazo
  transitorio del **Art. 50 el 2026-12-02**. Son provisiones distintas con fechas parecidas y
  años distintos. **No conflacionarlas, y confirmar contra el texto oficial antes de
  comprometer un plazo con un cliente.**
- ⚠️ **Claim que circula y NO se pudo confirmar:** que la revisión del reglamento de derechos
  de los pasajeros aéreos obligue a asistentes de accesibilidad con AI desde enero-2026.
  **Aparece en una sola fuente y no se verificó.** Registrado como trampa, no como dato.
- Lectura específica de travel: la mayoría de las herramientas de cara al huésped
  **probablemente no califican como alto riesgo**, así que la postergación importa menos de lo
  que sugiere el titular. Lo que sí aplica siempre es transparencia y GDPR.
- **Medio Oriente:** a junio-2026, **ningún Estado del Golfo ni Israel tiene un estatuto
  horizontal integral de AI**. La norma vinculante más cercana es la **Regulation 10 de las
  DIFC Data Protection Regulations**, que gobierna datos personales procesados por sistemas
  autónomos y semiautónomos en el DIFC de Dubái. En Arabia Saudita el organismo clave es SDAIA.

**Frontera y entrada — el calendario que ningún ciclo anterior de esta KB registró.**
*Todo este bloque es de fuente secundaria: ver el límite de entorno declarado arriba.*
- **EES (Entry/Exit System):** despliegue progresivo iniciado el **2025-10-12** y con cierre
  previsto el **2026-04-09**. Las fuentes secundarias lo dan por completado.
- **ETIAS: a fines de noviembre de 2026 NO hay fecha oficial anunciada.** Las fuentes más
  recientes indican que el objetivo "4T-2026" fue retirado del sitio oficial en julio-2026 y
  que la expectativa se corrió a 2027. La Comisión se comprometió a anunciar la fecha con
  varios meses de anticipación. **Las fuentes de mediados de 2026 todavía dicen "4T-2026":
  están desactualizadas.** Si un cliente planifica contra el 4T-2026, el dato es viejo.
- **La lectura comercial es la misma en los dos casos:** un requisito de entrada nuevo que
  afecta a cientos de millones de viajeros, con fecha incierta, es exactamente la clase de
  evento que rompe itinerarios ya vendidos. Quien tenga el *servicing* resuelto gana el ciclo.

**Oportunidades.**
1. **NDC es un activo europeo.** Lufthansa es el caso más avanzado de NDC en agencias. Un
   engagement de "agente sobre NDC" tiene aquí el inventario más maduro.
2. **El DIFC es el mejor sandbox regulatorio de la región.** Una regla vinculante y específica
   sobre sistemas autónomos, en una jurisdicción financiera, es un marco para pilotear
   delegación de agentes con respaldo legal — raro en el mundo.
3. **Ferrocarril y multimodal: hueco abierto.** El único MCP ferroviario encontrado en todo el
   mundo es [`r-huijts/ns-mcp-server`](https://github.com/r-huijts/ns-mcp-server) (ferrocarril
   holandés, MIT, 64★) y está **dormido 15 meses**. Europa es el mercado ferroviario más denso
   del planeta y su capa agentic no existe. Con `motis` (MIT) y OTP (LGPL) las piezas están.
4. **Ventaja de procedencia de datos.** Bajo el AI Act, el stack self-hosted deja de ser
   preferencia y pasa a ser facilitador de cumplimiento.
5. **El EU Digital Identity Wallet es infraestructura pública y está lista para integrar.**
   La Comisión mantiene su verificador y sus librerías bajo **Apache-2.0**
   ([`eudi-srv-verifier-endpoint`](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint),
   [`eudi-lib-jvm-openid4vci-kt`](https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vci-kt)),
   mientras las apps de referencia son **EUPL-1.2** y la especificación es **CC BY 4.0**.
   Un check-in de hotel o un flujo de embarque que acepta la credencial del wallet se construye
   sobre la capa permisiva sin tocar la copyleft. **Es la única capa de identidad del viajero,
   en cualquier región del mundo, mantenida por un regulador y publicada bajo licencia
   permisiva.** Detalle de las tres capas en `repos/trending.md`; receta en
   `compose/patterns.md` → Receta 8.
6. **EES/ETIAS como producto de servicing, no de cumplimiento.** El valor no está en "informar
   el requisito" — eso lo hace una página web. Está en reacomodar lo ya vendido cuando el
   requisito cambia de fecha, que es precisamente lo que ETIAS viene haciendo desde 2024.

7. **El regulador europeo acaba de trazar la misma línea que esta KB trazó entre documento y
   admisión — y eso cambia la postura de cumplimiento del plano de identidad.** Dos hechos
   distintos, los dos de 2026:
   - **El calendario se movió.** El *Digital Omnibus* — **Reglamento (UE) 2026/1744**,
     publicado en el DOUE el **2026-07-24** y en vigor desde el **2026-07-27** — difiere las
     obligaciones de alto riesgo de los sistemas autónomos del **Anexo III del 2026-08-02 al
     2026-12-02**, y las de los sistemas embebidos en productos regulados del **Anexo I al
     2028-08-02**. Las obligaciones de transparencia del **Artículo 50 siguen aplicando desde
     el 2026-08-02**: avisar que se habla con una AI y etiquetar el contenido generado no se
     aplazó. **Es una prórroga, no una derogación**, y conviene decirlo así al cliente.
   - **El contenido se precisó, y favorece el camino que esta KB ya recomendaba.** El punto 7
     del Anexo III (migración, asilo y control de fronteras) **excluye expresamente la
     verificación de documentos de viaje** de su literal (d). La lectura concordante de las
     fuentes consultadas: la verificación **1:1** — el viajero confirma su identidad contra el
     chip de su propio pasaporte, que es exactamente lo que hacen
     [`AndyQ/NFCPassportReader`](https://github.com/AndyQ/NFCPassportReader) (MIT) y
     [`fastmrz`](https://github.com/sivakumar-mahalingam/fastmrz) (Apache-2.0) — **queda
     fuera** del literal (d); la identificación **1:N** contra una lista de vigilancia **queda
     dentro** y es de alto riesgo; y el literal (c) puede alcanzar igualmente a un escáner de
     autenticidad documental usado **dentro de una solicitud de visado**. Traducido a
     arquitectura: **el check-in biométrico del hotel y el embarque 1:1 no son el caso
     regulado; el matching contra listas sí.** Son dos productos distintos y conviene no
     venderlos en el mismo enunciado.

   ⚠️ **Límite de verificación declarado.** `ai-act-service-desk.ec.europa.eu` y
   `opensky-network.org` **no resuelven DNS desde el entorno de ingesta** de esta KB (el ciclo
   anterior registró la misma restricción para dominios de la UE). Lo anterior está
   corroborado por varias fuentes secundarias concordantes, **incluido el texto citado del
   propio Service Desk de la Comisión**, pero **no fue leído en EUR-Lex**. Antes de
   comprometerlo en una propuesta hay que abrir el Anexo III del Reglamento (UE) 2024/1689 y
   el Reglamento (UE) 2026/1744 en la fuente oficial. Receta en `compose/patterns.md` →
   Receta 11.


**Agregado en la tercera pasada del 2026-11-23 — el pago agentic es, en EMEA, un problema de
autenticación, no de protocolo.**

Es la diferencia regional más accionable que esta KB midió sobre el plano de pago. **PSD2 no
tiene régimen específico para agentes**: las fuentes consultadas coinciden en que la directiva
es tecnológicamente neutra y por lo tanto **alcanza al agente que inicia un pago**, sin
excepción ni puerta especial. El choque es con la **SCA (autenticación reforzada)**, cuyo
diseño de dos factores —conocimiento, posesión, inherencia— **presupone un pagador humano
presente**. Un agente que paga solo no encaja en esa estructura, y las fuentes señalan que el
**Reglamento de Servicios de Pago (PSR) en trámite tampoco aborda expresamente la ejecución
agentic**.

Dos consecuencias prácticas, dichas como se le dicen a un cliente:

1. **Entregar credenciales al agente traslada el riesgo al consumidor.** Al menos una fuente
   lo ata al artículo 69 de PSD2 y a los términos del banco. Un diseño que guarde credenciales
   del viajero para que el agente pague **es, en EMEA, un pasivo** — y es exactamente el
   diseño que un cliente pide cuando dice "que reserve solo".
2. **El mandato no cubre el error.** Un agente puede comprar lo equivocado **sin salirse** del
   mandato aprobado; esa disputa puede no calificar como fraude, y entonces no hay a quién
   reclamarle. Es el hueco que ningún protocolo del plano resuelve.

**Señal de mercado:** se reportan **Santander y Mastercard** con pagos de punta a punta
ejecutados por un agente en Europa (1-mar-2026), y transacciones agentic autenticadas de
Mastercard en Polonia — descritos como **pilotos con topes de gasto y autenticación por
compra**, no como producto abierto. El patrón coincide con lo que recomienda la Receta 12:
mandato acotado, vencible y auditable.

⚠️ **Límite de verificación.** Todo este bloque proviene de **análisis de estudios jurídicos y
prensa de pagos concordantes entre sí**, no de EUR-Lex: no se leyeron PSD2, sus RTS de SCA ni
el borrador de PSR en la fuente oficial desde este entorno. Las fuentes además **difieren en
fechas** y tratan la posición europea como **no resuelta**. Antes de comprometer un diseño de
pago agentic en una propuesta EMEA, esto lo valida el equipo legal del cliente, no esta KB.

**Nota de corroboración:** la mención de que **AP2 pasó a la FIDO Alliance**, que la tercera
pasada registró como no corroborada en `agents/top.md`, aparece **por segunda vez y en una
fuente independiente** (análisis de pagos), que describe un grupo de trabajo desarrollando
especificaciones de comercio iniciado por agentes. **Sigue sin confirmarse en fuente primaria**,
pero ya son dos fuentes independientes: es la explicación más probable del repo quieto desde
junio (`intel/trends.md` → 18).
**Agregado en la cuarta pasada del 2026-11-23 — visibilidad agentic: la única región donde la
visibilidad es además una obligación legal.**

- **Transparencia exigible desde agosto de 2026.** Las obligaciones de transparencia del AI Act
  europeo pasaron a ser aplicables el **2 de agosto de 2026**: hay que **avisar al usuario que
  habla con una máquina** y **etiquetar el contenido sintético** *[fuente secundaria; los
  dominios oficiales de la UE no son alcanzables desde este entorno — ver límite declarado
  arriba]*. Para travel esto toca de lleno la visibilidad: **la descripción de destino generada
  con AI es contenido sintético etiquetable**, y el concierge del hotel es una máquina que debe
  presentarse como tal.
- **El riesgo de invisibilidad es estructural, no técnico.** La cobertura del sector (Skift,
  sep/oct-2026) describe que **los hoteles independientes europeos corren el riesgo de ser
  invisibles en las respuestas AI antes siquiera de competir por la reserva**, y que Booking
  Holdings —con **más del 70% de cuota OTA en Europa**— es tratado como *gatekeeper*. Un
  independiente que no emite schema propio sólo existe en la respuesta **a través de su OTA**.
- **Financiamiento real:** las startups europeas de travel AI levantaron **158 M USD en los
  primeros tres trimestres de 2026**, más del 20% del venture europeo revelado del año
  *[fuente secundaria]*.
- **Fragmentación como requisito de diseño:** multilingüe, multi-marca, multi-sistema de
  reservas y multi-frontera regulatoria. Un `@graph` JSON-LD **por idioma y por entidad legal**,
  no uno global.

**Oportunidad:** *visibilidad con prueba de cumplimiento*. EMEA es la región donde el mismo
entregable sirve dos veces: el JSON-LD que te hace citable y el registro fechado de
etiquetado/divulgación que te hace auditable. **Vender las dos juntas, no la segunda como
costo.**

#### Plano terrestre — medido el 2026-11-23, y es la región del plano

**Evidencia — la más densa y la mejor fechada de las cuatro.** EMEA concentra **siete de los
ocho servidores MCP de transporte terrestre del mundo**, el estándar de venta, el cuerpo
normativo y el calendario regulatorio.

- **El estándar de venta existe, es abierto y es permisivo.** OSDM (*Open Sales and
  Distribution Model*, UIC IRS 90918-10) está publicado en GitHub bajo **Apache-2.0** (95★,
  push 2026-11-20). Cubre oferta, tarifa, reserva de plaza y emisión, para ferrocarril y
  multimodal. Suecia lo adoptó como estándar nacional de distribución en abril de 2025.
- **El regulador lo respaldó con fecha.** La Comisión adoptó la **TSI de telemática** el
  2026-02-06 como **Reglamento de Ejecución (UE) 2026/253**, en vigor desde el **2026-03-02**:
  obliga a publicar **gratuitamente** los datos de planificación de viaje, información al
  pasajero y *ticketing* a través de los **puntos de acceso nacionales (NAP)**, con
  implementación esperada **2027–2028**. *[fuente: ERA y DG MOVE vía búsqueda — los dominios
  `era.europa.eu` y `transport.ec.europa.eu` **no resuelven DNS desde este entorno de ingesta**,
  así que el número de reglamento y las fechas están tomados de resúmenes de esas páginas y no
  del texto oficial. **Verificar contra el DOUE antes de citarlo a un cliente.**]*
- **Y hay un paquete legislativo encima, del 2026-05-13.** La Comisión publicó
  **COM(2026) 232 final** sobre *rail ticketing*, anunciado en noviembre de 2025 como tres
  instrumentos: un **Reglamento MDMS** (servicios digitales multimodales), un **Reglamento de
  Reserva y Billete Único Digital**, y una **revisión focalizada del Reglamento de Derechos
  del Pasajero ferroviario**. Incluye obligaciones para los *"indispensable railway online
  ticketing service providers"* de **alojar ofertas ferroviarias de terceros**, y se declara
  complementario de la DSA. *[mismo límite de verificación; **estado legislativo posterior al
  2026-05-13 no comprobado en esta pasada**.]*
- **La capa de acceso es permisiva y está viva**: `hafas-client` (ISC, 372★),
  `db-vendo-client` (ISC, 209★), `OpendataCH/Transport` (MIT, 269★, push 2026-11-22). **Pero
  hablan con endpoints no documentados de los operadores** — el permiso para llamarlos en
  producción no viene con el repo (ver `repos/foundations.md`).
- **La capa de estándar europeo trae una licencia nueva y exigente.** Los convertidores
  NeTEx/SIRI de **Entur** (operador estatal noruego, push **hoy**) son **EUPL-1.2**, cuyo
  gatillo incluye *"providing access to its essential functionalities"* — **más amplio que la
  AGPL**. Se usan como proceso batch fuera del producto, nunca enlazados dentro del servicio.

**Oportunidad — y es la más concreta que esta KB ha podido colocar en EMEA:** *el cliente OSDM
que no existe*. El estándar es Apache-2.0 y vendorizable; la consulta `osdm client
implementation` devuelve **0 repositorios**; lo único que lo toca cubre solo estaciones y está
dormido desde abril de 2025. **Hay un estándar respaldado por el regulador, con fecha de
implementación 2027–2028, y nadie publicó la pieza de software que lo consume.** Para un
operador o una agencia europea eso es una ventana de dos años con el riesgo técnico ya
resuelto por el UIC.

⚠️ **Lo que no hay que prometer en EMEA:** una integración OSDM "lista". No hay código del cual
partir; hay una especificación excelente. El presupuesto es de implementación, no de
integración — y la diferencia entre esas dos palabras es todo el proyecto.



#### Sexta pasada 2026-11-23 — adopción, regulación y el plano de emisiones

**Adopción.** El informe EMEA 2026 de Marriott Bonvoy (más de **22.000 adultos
en 11 mercados**) encuentra que **más de la mitad** de los viajeros de EMEA ya
usó IA para planificar o investigar un viaje, y que la franja de **55–64 años
pasó de 18% en 2024 a 29%**. El mismo informe anota que los viajeros **notan
cuando la IA se equivoca** — en un mercado con esa tasa de uso, el error es
visible, no anecdótico.

**Adopción empresarial: ancha y poco profunda.** Phocuswright mide **más del
60%** de las compañías experimentando o escalando IA agentic, pero **sólo el
6%** escalándola a través de múltiples dominios y funciones. El resto es
táctico, montado sobre infraestructura existente. En hotelería, las barreras
declaradas son privacidad y seguridad del dato **46%**, costo **42%** e
integración con sistemas legacy **40%** — ⚠️ esa encuesta **no es específica de
EMEA**, se cita como orden de magnitud.

**Regulación — y por qué EMEA es la región que define este plano.** El **EU AI
Act** entra en plena aplicación, y la Comisión publicó en **julio de 2026** sus
*Guidelines on Transparency Obligations for AI Systems*. Skift describe el
mercado como fragmentado, donde compliance, idioma y soberanía del dato deciden
quién puede operar IA a escala.

Pero lo que vuelve a EMEA el centro del plano de emisiones es el stack
regulatorio climático, que **no tiene equivalente en ninguna otra región**:

| Instrumento | Qué obliga | Estado |
|---|---|---|
| **CSRD / ESRS** | Reporte corporativo de sostenibilidad, incluye Scope 3 categoría 6 (viajes de negocio) | En aplicación |
| **ReFuelEU Aviation** | Mezcla de SAF en aeropuertos de la UE: **2% desde 2025**, **6% en 2030**, 70% en 2050 | En vigor |
| **EU ETS aviación** | Derechos de emisión para vuelos intra-EEE | En vigor |

⚠️ **Corrección de un error que circula:** varias guías presentan "6% en 2026".
El escalón de **6% es 2030**; en 2026 la obligación sigue siendo **2%**.

**Inversión y players.** Las startups europeas de IA en viajes levantaron
**158 M USD en los tres primeros trimestres de 2026**, más del **20%** del
capital de riesgo europeo divulgado del vertical. Despliegues concretos: Accor
con IDeaS (G3 RMS) en su portfolio global; **Finnair**, primera aerolínea del
mundo en crear una Native Order sobre Nevio. Skift advierte que los hoteles
independientes europeos corren el riesgo de ser **invisibles en las respuestas
de IA antes de llegar a competir por la reserva** — eso conecta directo con el
plano de visibilidad de la cuarta pasada.

#### Séptima pasada 2026-11-23 — plano de accesibilidad

**Regulación — la más madura de las cuatro regiones en este plano.** La
**European Accessibility Act** (Directiva (UE) 2019/882) aplica desde el
**28-06-2025** a los servicios de comercio electrónico y a los sitios y apps
de transporte aéreo, ferroviario, por autobús y por agua. Alcanza el sitio y la
app donde se reserva un vuelo, un tren o un hotel. El estándar armonizado es
**EN 301 549**, que remite a **WCAG 2.1 AA**. La aplicación es nacional: en
Irlanda la **Irish Aviation Authority** es la autoridad de cumplimiento para
aerolíneas y verifica la corrección de lo que encuentra.

Matices que cambian el alcance de una propuesta *(texto de la Directiva,
conocido; no re-verificado contra EUR-Lex en esta sesión)*: las
**microempresas que prestan servicios** quedan exentas — muchos hoteles
independientes caen ahí — y los servicios pueden seguir usando hasta el
**28-06-2030** los productos que ya usaban legalmente antes de junio de 2025.

**Cumplimiento real.** Un balance al primer año (junio 2026, proveedor de
herramientas de accesibilidad) concluye que las empresas **todavía no
cumplen** — fuente comercial, leerla como señal, no como medición.

**Demanda.** El reporte TUR4all de España ubica al viajero estadounidense
como el mercado receptivo accesible más rentable: **~273 €/día**.

**Oportunidad.** Es la región donde la **Receta 19** (gate de accesibilidad en
CI del flujo de reserva) se vende sola: hay obligación vigente, autoridad
nombrada y estándar técnico. El diferencial de Globant no es correr un
escáner — es **entregar el informe de conformidad EN 301 549 como artefacto de
cada release**.

*Agregado en la octava pasada del 2026-11-23 — plano de la reseña:*

**Es la región donde este plano dejó de ser teórico, con tres hechos fechados.**

1. **Comisión Europea, 21-oct-2026: procedimiento formal DSA contra Booking.com.** Tres
   frentes: **listados fraudulentos o no conformes**, **phishing que explota datos de reserva
   y de huésped**, y **listados impulsados por pago no identificables como publicidad**.
   *[fuente secundaria, múltiple]* los artículos señalados serían **26, 34 y 35** del DSA. El
   procedimiento habilita medidas provisionales, decisión de incumplimiento o compromisos.
2. **Italia, Ley 34/2026 (Ley Anual de PyMEs), en vigor el 7-abr-2026.** Prohíbe **comprar y
   vender reseñas, valoraciones e interacciones, por cualquier motivo**, incluido entre
   hoteleros e intermediarios, y desconoce las reseñas obtenidas con descuentos o regalos para
   "ajustar" la calificación. Exige **prueba de la estadía** vía recibo o documento fiscal
   —**la ventana aparece como 15 días en el borrador de ene-2025 y como 30 en coberturas
   posteriores; no se pudo leer el texto final, se registran las dos**— y habilita al hotelero
   a pedir la **remoción** de la reseña ilícita al hosting provider por la vía del DSA.
3. **AGCM multó a Trustpilot con 4 M€** por práctica comercial desleal: no verificó
   adecuadamente la autenticidad de las reseñas, **incluidas las marcadas como "verificadas"**.
   Es el precedente más citable del plano: **el sello de verificación, sin mecanismo detrás, es
   el pasivo, no la defensa.**

**Reino Unido, 3-jul-2026.** *Which?* publicó que los **resúmenes AI de reseñas de Tripadvisor**
omitían intoxicaciones alimentarias y denuncias de acoso sexual —102 menciones de intoxicación
en una propiedad en marzo-2026 y 32 reseñas de 1-2 estrellas entre dic-2025 y abr-2026—
mientras los resúmenes de Google sí advertían "posibilidad de enfermedad". Tripadvisor
"discrepa fundamentalmente" y afirma que suprime el resumen AI en fichas con incidentes graves
de seguridad. **No hay sanción: hay un método de auditoría publicado y replicable**, que es
peor para quien vende resúmenes y mejor para quien los audita.

**Oportunidad.** Dos entregables distintos, los dos con comprador identificado:
1. **Prueba de estadía como producto, para el hotelero italiano.** La ley le da el derecho de
   pedir remoción, pero la carga de la prueba. El PMS ya tiene el folio: convertirlo en
   atributo verificable de estadía es la Receta 22, y el mercado es inmediato y obligatorio.
2. **Procedencia del listado, para la plataforma bajo DSA.** El frente de "listados
   fraudulentos" se ataca con la capa que **sí está viva**: firmar la foto del alojamiento en
   origen con C2PA (`c2pa-swift`/`c2pa-js`, MIT *o* Apache-2.0) y verificarla en la ficha.
   Receta 24.

#### Plano del equipaje — EMEA (2026-11-23)

**La región con el equipaje más caro del mundo y con la reforma regulatoria más grande en 20 años.**

**La cifra:** SITA mide en Europa el **costo promedio más alto por pieza mal manejada: USD 295**,
contra USD 260 global y USD 210 en APAC. El mismo problema cuesta **40% más** en Europa que en
Asia-Pacífico.

**El límite de responsabilidad, que es la pieza dura y verificada de este plano:**

| Elemento | Valor | Fuente |
|----------|-------|--------|
| Límite por **pasajero** (no por pieza) | **1.519 DEG** | Revisión quinquenal de la OACI bajo el art. 24 del Convenio de Montreal |
| Vigente desde | **28-dic-2024** | Aviso de la Agencia de Transporte de Canadá; aplica a toda pérdida ocurrida desde esa fecha |
| Límite anterior | 1.288 DEG | Alza de **~18%** |
| Efecto sobre contratos | **Prevalece sobre las condiciones de transporte** del transportista que lo contradigan | Clyde & Co |
| Valor declarado | El pasajero puede declarar un valor mayor en el check-in, que reemplaza el límite para esa pieza, normalmente con cargo | Varias fuentes de reclamos |

**"Por pasajero y no por pieza" es la regla que un sistema implementa mal por defecto.** Dos
viajeros que facturan una maleta cada uno tienen **cada uno** su límite de 1.519 DEG; una familia
de cuatro con una sola maleta perdida no tiene cuatro límites. Un motor de liquidación que agregue
por reserva en lugar de por pasajero paga de más o de menos, y en los dos casos es un hallazgo de
auditoría. (El orden de implementación de la UK fue reportado como vigente el **7-feb-2025** por
**una sola fuente**, sin verificar.)

**La reforma del Reglamento 261/2004 — primera en más de 20 años, y la parte de equipaje de mano
está en disputa entre fuentes:**

- Acuerdo político en **trílogo el 15-jun-2026**. Según una guía, el Parlamento aprobó el texto
  final el **7-jul-2026** y el Consejo el **13-jul-2026**. **No se encontró publicación en el
  Diario Oficial**, y una fuente espera entrada en vigor en el **segundo semestre de 2027**.
- **La disputa, registrada sin resolver:** una fuente afirma que un billete estándar dará derecho
  a **dos piezas de equipaje de mano gratis**. Otra lo niega y sostiene que **lo gratuito es un
  objeto personal** con límite de tamaño, y señala que **BEUC celebró la reforma pero advirtió
  abiertamente que el equipaje de cabina no quedó gratis** como esperaban. **Se registran las dos
  y no se afirma ninguna.**
- Lo que sí coincide: **el precio anunciado debe incluir el equipaje de mano**, con tarifas más
  bajas permitidas para quien viaje sin él; se **eliminan las cláusulas de no-show**; se mantiene
  la compensación por demoras de más de 3 horas, cancelaciones dentro de 14 días y denegación de
  embarque.
- Contexto de las enmiendas: las de segunda lectura del Parlamento son del **21-ene-2026**, y en
  el documento del Consejo **la Comisión rechaza la sugerencia de regular el derecho a llevar
  equipaje de mano** — de ahí que ese punto sea el disputado.

**Lectura:** el equipaje de mano en EMEA pasó de ser **precio** a ser **transparencia de precio**,
que es un problema de *producto y de feed*, no de operación. [`AxelUser/carry-fit`](https://github.com/AxelUser/carry-fit)
(MIT, 58★) verifica medidas por aerolínea y es el único repo permisivo que toca ese borde.

**Lo demás de la región (2026):** las obligaciones de transparencia de la Ley de IA de la UE son
**exigibles desde ago-2026**, con guías de la Comisión de **jul-2026**. Booking Holdings supera el
**70%** de cuota OTA en Europa y está designado *gatekeeper*; **~75% de los hoteles europeos son
independientes** y arriesgan ser invisibles en las respuestas de IA. Las startups europeas de IA
de viajes levantaron **USD 158 M** en los tres primeros trimestres de 2026, **más del 20%** del
venture europeo revelado del año (Crunchbase/HumanX vía Skift). El estudio de Marriott Bonvoy en
EMEA (**22.000+** adultos) mide que **más de la mitad** ya usó IA para planificar, y el tramo de
55-64 años pasó de 18% (2024) a **29%**.

**Oportunidad Globant en EMEA, este plano:** un **motor de liquidación de responsabilidad por
pasajero** que convierta 1.519 DEG a la moneda de la póliza en la fecha del hecho, agregue por
**pasajero** y no por reserva, y deje el rastro para auditoría. Es el plano donde la norma ya está
vigente (desde dic-2024), el costo por evento es el más alto del mundo (USD 295) y el riesgo de
implementación por defecto es **agregar por el objeto equivocado**.


#### El plano del precio — EMEA (2026-11-23, décima pasada)

EMEA es la región donde la obligación **ya existe y es vieja**, y donde lo que se discute es si
se endurece. Es también la única donde el deber de informar **no** depende de que el precio use
dato personal del consumidor: depende de que haya sido *personalizado por decisión automatizada*.

| Elemento | Dato | Fuente |
| --- | --- | --- |
| Norma vigente | Consumer Rights Directive: el comerciante debe informar **que** el precio fue personalizado mediante decisión automatizada | tgndata, Checkmate Experts, CMS |
| El límite de esa norma | **No** obliga a revelar los parámetros ni los criterios de la personalización | tgndata (explícito) |
| Lo que se discute | *Digital Fairness Act* (DFA) | Freshfields (2026-11), A&O Shearman, CMS, Lexology |
| Estado | **En conflicto entre fuentes.** El programa de trabajo de la Comisión para 2026 la lista para **Q4 2026**; briefings de noviembre de 2026 la describen ya presentada y con el procedimiento legislativo iniciado | Legislative Train (vía Parlamento) vs Freshfields/A&O |
| Lo que el DFA **no** hace | **No prohíbe** el precio personalizado como tal; **no** prohíbe el precio dinámico en tickets de evento, pese al pedido de las asociaciones de consumidores | A&O Shearman, CMS |
| Lo que **sí** prohíbe | Precio basado en *profiling* que razonablemente pueda dañar a consumidores que se sabe con certeza razonable que son **menores o vulnerables** | insideprivacy (vía buscador), A&O Shearman |
| Transparencia de precio dinámico | Limitada a **ticketing de eventos** | A&O Shearman |
| Excepciones en los recitales | Descuentos de estudiante y jubilado; tarificación de riesgo asegurador basada en evidencia | A&O Shearman |

> **Límite de verificación declarado.** `www.insideprivacy.com`, `www.slaughterandmay.com`,
> `www.nysenate.gov` y `newyork.public.law` **no resuelven desde esta red de ingesta**. Todo lo de
> arriba viene de resúmenes de firmas legales coincidentes entre sí, no de texto normativo leído.
> El estado del DFA queda **en disputa a propósito**: dos conjuntos de fuentes serias dicen cosas
> distintas y no se elige ninguna.

**Lo travel-específico, y es la diferencia que importa.** La CRD obliga a decir que el precio es
personalizado, pero no por qué. El § 349-a de Nueva York obliga a una frase fija y sólo cuando hay
dato personal. **Son disparadores distintos sobre el mismo evento de precio**: una OTA europea que
personaliza por segmento de dispositivo sin tocar dato identificable dispara la CRD y **no** dispara
Nueva York. Una cadena que personaliza por historial de estadías dispara las dos, con dos textos
distintos. Por eso el artefacto no puede ser un *flag* booleano global.

**El contexto de inversión de la región, medido.** Las startups europeas de AI en viajes levantaron
**USD 158 millones en los primeros tres trimestres de 2026**, más del 20% del venture europeo
divulgado del año en el vertical (Skift, cobertura del Data + AI Summit Europe). Y el obstáculo que
los propios hoteleros declaran no es el modelo: **privacidad y seguridad del dato 46%, costo 42%,
integración con sistemas legacy 40%** (ATM Yearbook 2026). El plano del precio toca el primero de
los tres de frente.

**Adopción del lado del viajero:** más de la mitad de los viajeros de EMEA ya usó AI para planificar
o investigar un viaje, y el tramo de 55–64 años subió a **29% en 2026 desde 18% en 2024** (Marriott
Bonvoy, +22.000 adultos en 11 mercados — **estudio de marca, no independiente**, y va marcado así).

**Oportunidad Globant en EMEA, este plano:** el **aviso de precio personalizado como componente del
flujo de reserva**, no como texto legal pegado al pie. Es la contracara de la Receta 19 (gate de
accesibilidad en CI) aplicada al precio: una pieza que, dado el evento de precio, decide si hay que
avisar, con qué texto y en qué idioma, y deja el registro. Si el DFA sale con la prohibición de
*profiling* sobre menores y vulnerables, esa misma pieza es donde se implementa el corte — y el
cliente que ya la tenga no rehace el motor.


#### Comprobante fiscal — la región donde el mandato ya venció y la factura de hotel entra (undécima pasada, 2026-11-23)

**Evidencia — y es la región con el calendario más denso de los once planos.** Todas las fechas
salen de **cobertura secundaria coincidente** (Sovos, Peppol.nu, guías de compliance y guías de
viaje corporativo), **no de los textos oficiales**:

| Jurisdicción | Estado | Fecha |
| --- | --- | --- |
| **Bélgica** | Vigente | **2026-01-01**, B2B estructurado obligatorio sobre Peppol entre empresas sujetas a IVA establecidas en Bélgica |
| **Polonia (KSeF)** | Vigente, por tramos | **2026-02-01** grandes contribuyentes, **2026-04-01** el resto de los registrados en IVA, **2027-01-01** micro |
| **Francia** | **Vigente desde el 2026-09-01** | Grandes y medianas **emiten**, y **todas las empresas deben poder recibir**. PyMEs y micro: **2027-09-01** |
| **Alemania** | Recepción obligatoria desde 2025 | Emisión por tramos **2027–2028**. ⚠️ fuentes en conflicto sobre el umbral (una dice 2027 sobre EUR 800.000 de facturación) |
| **España** | ⚠️ **fuentes en conflicto** | Verifactu corrido a **enero y julio de 2027** por decreto de diciembre de 2025 según una fuente; B2B el **2027-10-01** o el **2027-10-06** |
| **Italia** | Vigente desde hace años | FatturaPA / SDI |
| **Rumania** | Vigente | RO e-Factura. ⚠️ un recibo **se puede reportar** en 5 días hábiles y **no lleva el IVA del comprador**, así que la recuperación falla igual |
| **EAU** | 2026 | PINT AE / Peppol 5-corner |
| **UE (ViDA)** | Futuro | B2B transfronterizo y reporte digital apuntando al **2030-07-01** |

**El hecho travel-específico, y es el más accionable de toda la pasada.** Según guía de un proveedor
de viaje corporativo (⚠️ no del BMF): en Alemania **la factura de hotel entra plenamente al mandato
y el pasaje de avión y de tren están exentos**. Un solo viaje de negocios produce, entonces, **dos
regímenes documentales distintos** — e-factura obligatoria para el alojamiento, documento exento
para el transporte. Ninguna herramienta open source de este KB modela esa asimetría.

**La sanción, que es lo que mueve el presupuesto del cliente.** Cobertura de la industria reporta
multas de hasta el **3% de la facturación global** por incumplimiento del AI Act para firmas que
operan en la UE; el régimen de e-invoicing tiene su propio esquema sancionatorio por jurisdicción.
Y del lado de la recuperación: **un recibo sirve para deducir el gasto en el impuesto a las
ganancias y no sirve para recuperar el IVA.** La confirmación de pago de un hotel **no es** una
factura fiscal.

**La oportunidad.** La capa de código está, es madura y es permisiva: `mustangproject` (497★,
Apache-2.0, push de hoy) cubre Factur-X/ZUGFeRD/XRechnung/CII; `phive-rules` (55★, Apache-2.0,
push de hoy) trae las reglas de validación de muchas jurisdicciones en un solo motor; los MCP de
`cmendezs` cubren DE, ES, FR, IT, BE, PL y AE con Apache-2.0. Lo que **no** existe es el mapeo
folio→factura con *city tax*, desayuno e IVA por tasa, ni el adaptador de identidad fiscal en la
reserva. Receta 31 y Receta 32.

⚠️ **Dos trampas de licencia específicas de esta región:** los artefactos **oficiales** de
validación de la Comisión (`eInvoicing-EN16931`, 271★) son **EUPL-1.2, copyleft recíproco** — limpio
como gate de CI, contaminante dentro de un entregable cerrado; y `gflohr/e-invoice-eu` (383★, push
de hoy) es **WTFPL**, no aprobada por OSI, que varias áreas legales rechazan por política.

**El plano del seguro en EMEA (2026-11-28, duodécima pasada): la única región donde el regulador
nombró el artefacto de la negativa.**

**Las normas y las fechas, separando lo vinculante de lo que no lo es.**
- **EIOPA, Opinion sobre gobernanza y gestión de riesgo de AI: `EIOPA-BoS-25-360`, del 6-8-2025.**
  Dirigida a supervisores nacionales, **no vinculante**, y explícitamente **sin requisitos nuevos**:
  explica cómo la legislación existente (Solvencia II, IDD) aplica a sistemas de AI, con enfoque
  basado en riesgo. Revisión de prácticas supervisoras prevista **dos años después**, hacia agosto
  de 2027. ⚠️ Varios resúmenes comerciales la describen como «guidelines con seis áreas definidas»;
  **eso no coincide con la descripción de EIOPA**. Usar el documento, no los resúmenes.
- **La pregunta abierta, y es la que define el plano.** En un artículo vinculado a Eurofi de
  **septiembre de 2026**, EIOPA plantea si un chatbot que recolecta datos personales, **filtra
  productos o da recomendaciones** está realizando **actividad de distribución de seguros** bajo la
  IDD. La IDD es tecnológicamente neutral; eso no resuelve el caso, **lo deja abierto**.
- **Encuesta de GenAI de EIOPA del 2-2-2026:** **347 entidades en 25 países**.
- **FCA (Reino Unido), *signposting*:** vigente desde **abril de 2021**, obliga a derivar a un
  **directorio de proveedores especializados** —el de MoneyHelper, del Money and Pensions Service, o
  otro que cumpla los criterios de la FCA y figure en su listado— cuando la cobertura se **rechaza,
  no se ofrece, se cancela a mitad de vigencia o se recarga** por una condición médica preexistente.
  La FCA consultó cambios en **CP24/26** con efecto **1-1-2026**, que afectan el disparador de prima.
  ⚠️ **El umbral vigente no se pudo verificar** (la cifra de £100 es de prensa de la época de la
  consulta original): usar «hay un umbral y cambió en enero de 2026».

**Lo que se mueve en producto, y es la región más activa del mundo en paramétrico de viaje.**
**Cover-More Europe (Irlanda)** lanzó un beneficio paramétrico de demora: 3 horas o más disparan
**pase a sala VIP o €30 en efectivo instantáneo**, en tiempo real. **Aviva (Irlanda)** lanzó un
beneficio paramétrico de demora dentro de su seguro **grupal de viaje de negocios**. **Blink
Parametric** aparece como la plataforma detrás de varios de estos lanzamientos, incluido uno con
Heymondo.

**La oportunidad, y es doble.**
1. **El módulo de derivación (Receta 34, segundo estado).** EMEA es la única región donde la
   obligación de derivar existe **y el artefacto está nombrado**. Y los seis repos agentic de seguro
   de viaje que existen en el mundo **implementan el corte de venta y ninguno implementa la
   derivación**. Es un hueco chico, con norma que lo exige y cero competencia open source.
2. **El libro mayor indemnizatorio (Receta 36).** EMEA es donde EU261 convive con el seguro, así que
   es la región donde el riesgo de **cobrar dos veces el mismo gasto** es real y frecuente. Lo que
   hay de código es todo de los últimos tres meses —`hermes-plugin-delayclaim` (MIT, 7★, creado
   2026-11-10), `eu261-claim` (**AGPL-3.0**), `airtruth` (**sin licencia**, inusable)— y
   **ninguno implementa el principio indemnizatorio**.

⚠️ **La trampa de licencia de la región en este plano:** `eu261-claim` es **AGPL-3.0**. Como la
reclamación se expone por red, el copyleft de red aplica: corre **como servicio separado**, nunca
compilado dentro del entregable del cliente.

**Gaps declarados de la región:** no se leyó **ningún condicionado de póliza completo**, así que las
cláusulas de coordinación de beneficios quedan **[sin verificar]**; no se localizó material sobre
seguro de viaje en Medio Oriente ni África en esta pasada, pese a que la región del campo
`region: EMEA` los incluye. **Escrito como lo que falta medir.**


#### Plano de la unidad regulada — EMEA (2026-11-28)

**EMEA es la región que ordena el plano, y trae el hallazgo más importante de la pasada: en España
murió el registro y sobrevivió el caño.**

**El marco europeo.** El **Reglamento (UE) 2024/1028** sobre recopilación e intercambio de datos
relativos a los servicios de alquiler de corta duración **es aplicable desde el 2026-05-20** (las
fuentes secundarias coinciden en la fecha). Lo que las plataformas deben transmitir a las
autoridades, **mensualmente** (las plataformas pequeñas, **trimestralmente**): noches alquiladas,
número de huéspedes, países de residencia, dirección de la unidad, número de registro y URL del
listado.

⚠️ **Contradicción de fuentes sin resolver, y es la más importante del plano.** Las fuentes se
dividen sobre si el número de registro es **exigible en toda la UE**: algunas lo describen como
requisito universal, otras sostienen que el Reglamento **no crea** una exigencia paneuropea sino un
**marco**, y que el número se pide **sólo donde existe un procedimiento de registro** establecido
por el Estado miembro o la zona. Las fuentes cautelosas parecen más fiables, y la propia ayuda de
Airbnb citada por una de ellas apunta en esa dirección. **No se pudo leer el texto primario:
`eur-lex.europa.eu` no resuelve en la red de esta sesión.** Confirmar en EUR-Lex antes de afirmar
cualquiera de las dos versiones ante un cliente.

**España — el registro anulado y la obligación que quedó viva.** El **Tribunal Supremo anuló el
Registro Único de Arrendamientos (NRUA)** creado por el **RD 1312/2024**. ⚠️ **La fecha está en
conflicto entre fuentes**: se cita como **Sentencia 620/2026** del **19, 21 o 22 de mayo de 2026**;
una fuente precisa que la del 19 de mayo fue recurrida por la Generalitat Valenciana y que hay un
fallo posterior del 21 de mayo publicado en el BOE el **2026-06-26**. **No se resuelve acá.**

**Lo que sobrevivió a la anulación, y es el activo comercial:** la **Ventanilla Única Digital**, el
**deber de transmisión de datos de las plataformas** y el intercambio de datos con fines
estadísticos. Sólo cayeron las disposiciones que creaban el registro único. Las licencias
autonómicas **no se vieron afectadas**: el propietario sigue sujeto a su comunidad autónoma.

**La lección de arquitectura, y vale para las cuatro regiones:** **el registro es la pieza
políticamente frágil y el caño de transmisión es la pieza durable.** Una hoja de ruta anclada en
«integramos el registro nacional español» quedó anulada en mayo de 2026; una anclada en «emitimos la
transmisión mensual de actividad» no. **Construir contra la obligación de transmisión, no contra el
registro.**

**Italia — la obligación más madura de la región.** El **CIN** (*Codice Identificativo Nazionale*),
creado por el **DL 145/2023**, abrió registro el **2024-09-01** y es **plenamente obligatorio desde
el 2025-01-01**. Debe figurar **en todos los anuncios online**, las plataformas lo controlan y los
listados sin CIN válido pueden ser retirados. Multas reportadas de **800 a 8.000 €** (fuente única,
confirmar). Y aun así: `codice identificativo nazionale CIN affitti` = **0 repositorios**. Casi dos
años de obligación plena, cero código abierto.

**Francia — contradicción de calendario, no de obligación.** La **loi n° 2024-1039 del 2024-11-19**
(«loi Le Meur») generaliza el registro a todo el territorio, **incluida la residencia principal**.
Las fuentes se contradicen: varias dicen que la obligación rige **desde el 2026-05-20**; otras que
el **teleservicio nacional que emite el número todavía no está abierto** y se esperaba para el
**cuarto trimestre de 2026** según la DGE, de modo que hasta entonces se sigue el procedimiento de
cada *commune*. Un número nacional de **15 caracteres** aparece en un **decreto en borrador**
(provisional). Los decretos **2026-196 y 2026-197 del 2026-03-19** los menciona **una sola fuente**:
**verificar en Légifrance**.

**La oportunidad en EMEA, ordenada por madurez de obligación:** Italia primero (obligación plena,
formato estable, cero herramientas), después el deber de transmisión del Reglamento UE (durable y
sobreviviente), y Francia al final **no por falta de ley sino por inestabilidad de calendario** —
cotizar un conector al teleservicio francés antes de que abra es cotizar contra un borrador.

**Lo que NO se examinó:** Portugal (Alojamento Local), Países Bajos y Ámsterdam, Grecia, Croacia.
Son regímenes de registro reales y quedan como **brecha de cobertura declarada**.

#### Plano de la tripulación — EMEA (2026-11-29, decimocuarta pasada)

**La región con el mejor texto de regla del mundo y la única ontología abierta escrita contra él.**
El marco es **ORO.FTL** del Reglamento (UE) 965/2012, consolidado en las *Easy Access Rules for Air
Operations*, **Revisión 24, marzo de 2026**. Los límites que sirven como caso de prueba completo
(`ORO.FTL.210`): servicio **60 h/7 días, 110 h/14, 190 h/28**; tiempo de vuelo **100 h/28 días,
900 h/año calendario, 1.000 h/12 meses consecutivos**.

**La ventaja técnica es real y medible:** EASA publica **eRules en XML con XSD oficial**
(`EASA-eRules-XML-Export-Schema-1.0.0`); el ZIP mide **64.645.041 B** y declara **3.658 topics** con
identificadores y jerarquía, y las tres tablas de FDP de `ORO.FTL.205` son **tablas XML
estructuradas**. Ninguna otra región de este plano ofrece eso con esquema.

**La pieza de la región:** [crewlm/crew-rules](https://github.com/crewlm/crew-rules) (**Apache-2.0**,
11.357 B, 1★, creado 2026-09-06) es la única ontología abierta y neutral de proveedor de reglas de
tripulación, y está construida **sobre la fuente de EASA**. Trae backlog publicado: diez familias
documentales y cinco extensiones de esquema. ⚠️ **Riesgo de concentración declarado:** 1 estrella, 0
forks, tres meses de vida y un solo mantenedor. Es la mejor pieza del plano **y** su punto único de
fallo.

**El movimiento regulatorio abierto, con su ambigüedad declarada.** EASA publicó la **Opinion
No 02/2026** el **6 de febrero de 2026**, que propone requisitos de FTL **armonizados y
actualizados** para transporte aéreo comercial con aviones en **servicios médicos de emergencia
(AEMS), air taxi y operaciones monopiloto**. ⚠️ **Su estado vinculante no se pudo resolver**: la
biblioteca de documentos de EASA la lista como adoptada y publicada, mientras la página de gestión
del riesgo de fatiga la describe como **propuesta**. Las dos son páginas de EASA y **se
contradicen**. Se vende el movimiento y la fecha; **no** se afirma que ya obligue. La gestión de
fatiga figura además como prioridad del **EPAS** (Plan Europeo de Seguridad Aérea).

**El límite legal que hay que respetar en toda propuesta de EMEA:** EASA declara que las Easy Access
Rules son una **referencia consolidada, no la publicación legal auténtica**. Un evaluador construido
sobre ellas **conserva el enlace al instrumento subyacente**, y preserva la distinción entre
*implementing rule*, *CS*, *AMC* y *GM*, que tienen **roles legales distintos**. El esquema aplicable
aprobado al operador (`ORO.FTL.125`) y el alcance de `CS FTL.1.100` son dependencias del operador,
no hechos inferibles de la regla genérica.

**Nota de canal:** `easa.europa.eu` **no resuelve** en esta sesión y `curl` recibió 403 del proxy.
La verificación se hizo sobre el **bundle oficial preservado con hashes SHA256 y fecha de descarga
2026-09-23** dentro de `crew-rules`. Es limitación de canal, **no** ausencia de fuente.



#### Custodia del dinero anticipado — EMEA (2026-11-29, decimoquinta pasada)

**La región con la protección más fuerte del mundo en este plano, y con la pista más larga.**

**Directiva (UE) 2026/1024 — la Directiva de Viajes Combinados revisada.** Según el texto citado
de EUR-Lex (CELEX:32026L1024, art. 3.1), los Estados miembros deben adoptar y publicar sus normas
a más tardar el **29 de septiembre de 2028** y aplicarlas desde el **29 de marzo de 2029**.
Publicación en el Diario Oficial reportada el **8 de mayo de 2026**; entrada en vigor el
**28 de mayo de 2026** (20 días después). Cambios relevantes a este plano:

- **Los topes a los pagos anticipados fueron ELIMINADOS del texto final.** La propuesta original
  los traía; según ECTAA (comunicado del 30-03-2026) no sobrevivieron. **No hay tope europeo de
  seña.** Es importante porque es lo contrario de lo que anticipó buena parte de la prensa sectorial.
- **Los «servicios de viaje vinculados» (*linked travel arrangements*) salen de la definición de
  paquete.** Ver Tendencia 49 y Receta 46: esto decide quién queda protegido.
- Reembolsos en insolvencia: una fuente indica **6 meses**, y **9 meses** en casos complejos.
  **No verificado en el texto primario.**
- Obligación de sistemas de gestión de reclamos para los organizadores.

> **Límite de verificación que hay que decir:** la política de red de esta sesión **bloquea
> `europa.eu`**, así que **no pudimos leer EUR-Lex ni el Diario Oficial directamente**. Las fechas
> de arriba provienen de fuentes secundarias que citan el texto. Hay **conflicto registrado**:
> Tragento y una nota pre-adopción de UHPA dan publicación 15-04-2026, vigencia 05-05-2026,
> transposición 05-09-2028 y aplicación 05-03-2029. Preferimos las fechas citadas de EUR-Lex,
> pero **ninguna cifra de esta sección debe cotizarse sin leer el Diario Oficial**.

**Alemania — DRSF (Deutscher Reisesicherungsfonds), el fondo más medible del plano:**

| Dato | Valor | Fecha |
|---|---|---|
| Aporte anual | bajó de **0,5 % a 0,25 %** de la facturación de paquete asegurada del año anterior | desde **1 de noviembre de 2026** (ya pasado) |
| Ahorro sectorial declarado | ~**70 millones de EUR/año** | 2026 |
| Liberación de garantías, por única vez | ~**560 millones de EUR** | 2026 |
| Rango de garantía exigible | ampliado a **1 %–9 %** de la facturación de paquete del ejercicio anterior | 2026 |
| Operadores asegurados | **212** | al 30 de junio de 2026 |
| Recorte anterior | 1 % → 0,75 % | septiembre de 2025 |
| Supervisión | Ministerio Federal de Justicia | — |

Motivo declarado del recorte: el fondo alcanzó su capital objetivo legal más rápido de lo previsto.
**Todo de prensa sectorial; no leímos publicaciones propias del DRSF.**

**Reino Unido — ATOL, la única fecha realmente accionable del plano:**
- La reforma de ATOL sigue **sin resolverse**: lo último publicado es el resumen de respuestas
  (CAP2151A), que anuncia una **segunda consulta** posiblemente conjunta con el DfT. La CAA
  **se negó a comentar** el estado de la reforma cuando se le preguntó.
- La propuesta de fondo era **segregar el dinero del cliente**, incluido el recibido por agentes.
  La industria responde que la mayoría **ya** usa fideicomiso o escrow, y cuestiona la necesidad.
- **Consulta de tasas abierta el 9 de noviembre de 2026, con comentarios hasta el
  21 de diciembre de 2026** — **22 días después de esta medición**. Propone +6,1 % general y
  **+10,4 % para titulares de ATOL** desde el 1 de abril de 2027.

**La oportunidad por región:** EMEA es donde **más protección existe y menos software hay**. El
entregable no es un motor de cumplimiento para 2029 —falta demasiado— sino las dos cosas vivas
hoy: (1) el cálculo de la garantía DRSF en el nuevo rango 1–9 % con el aporte al 0,25 %, que
cambió hace cuatro semanas y que todo operador alemán tiene que recalcular; y (2) la
clasificación paquete/no-paquete de la Receta 46, que hay que construir **antes** de 2029, no
después.

**No examinado, y se dice:** Dinamarca (Rejsegarantifonden), Países Bajos (SGR), Irlanda, España
y Francia tienen esquemas propios maduros que **no** investigamos en esta pasada más allá de
confirmar que **no publican código** (0 repos cada uno).

*Agregado el 2026-11-30 — decimosexta pasada, plano del deber de cuidado:*
- **Es la región donde este plano se vende solo, porque la obligación es penal.** La *Corporate
  Manslaughter and Corporate Homicide Act 2007* del Reino Unido requiere deber de cuidado,
  **incumplimiento grave** y que **la gestión por la alta dirección** haya sido causa. El umbral es
  alto y reservado a las fallas más serias — y, dato decisivo para una propuesta, **no hay guía
  oficial del gobierno sobre cómo se aplica a muertes de viajeros de negocio**. Tampoco aplica sólo
  a viaje internacional: hay ejemplos domésticos de muerte en ruta. *[las fuentes de aplicación a
  viaje son comentario de proveedores y asesores, no jurisprudencia.]*
- **La tensión central del plano es acá un requisito de arquitectura, no una opinión.** Cumplir pide
  saber dónde está la gente; el GDPR limita cómo. Lo consistente en las fuentes: el deber **no
  exige GPS continuo**, sino saber dónde están, evaluar riesgo y tener plan; la base habitual es
  **interés legítimo (art. 6(1)(f))** con evaluación documentada y **no consentimiento** (débil por
  asimetría laboral); y **la DPIA del art. 35 es obligatoria** porque el monitoreo sistemático de
  ubicación de empleados es tratamiento de alto riesgo. **Sin DPIA el proyecto no es desplegable en
  la UE.**
- **⚠️ Tres afirmaciones de este plano que NO resisten verificación y no hay que citar:** que la
  **ICO** «confirma» la licitud del rastreo en viaje de negocio con evaluación documentada (no
  confirmable contra guía de la ICO); que las **Guidelines 05/2020 del EDPB** fijan reglas de
  borrado para rastreo de seguridad (esas guías tratan de **consentimiento**); y supuestas «cartas
  de fiscalización» de OSHA extendiendo deberes a hoteles y transporte (sin fuente, y además es
  jurisdicción equivocada). **Casi todo el material de este plano es de proveedores que venden
  rastreo.**
- **Código disponible y colocado:** los dos miembros EMEA de la familia Apache-2.0 son
  [`...ingv-centro-nazionale-terremoti-client`](https://github.com/exxamalte/python-georss-ingv-centro-nazionale-terremoti-client)
  (**48★**, el más estrellado de toda la familia, sismos de Italia) y
  [`...ign-sismologia-client`](https://github.com/exxamalte/python-georss-ign-sismologia-client)
  (España). El global, **GDACS**, es de la **Comisión Europea**.
  [`alphagov/travel-advice-publisher`](https://github.com/alphagov/travel-advice-publisher) (MIT,
  push 2026-11-27) sigue siendo el único publicador estatal de avisos de la flota.
- **Contexto de adopción (ya en esta sección, ahora cruzado):** Marriott Bonvoy sobre ~22.000
  viajeros da **50% de viajeros de EMEA planificando con AI** (26% dos años antes). La **EU AI Act**
  avanza hacia aplicación plena y la Comisión publicó **«Guidelines on Transparency Obligations for
  AI Systems» (jul-2026)**. Ninguna de las dos cosas cubre deber de cuidado: **la obligación de este
  plano es laboral y penal, no de AI.**


#### Liquidación interlineal — EMEA tiene la cámara y el volumen, y no se encontró regulación propia del plano (2026-11-30)

Decimoséptima pasada. EMEA es donde está **la función de compensación** del mundo, y el dato es de
escala, no de regulación.

- **El volumen, con las dos cifras separadas porque no son la misma.** Del *Annual Review 2026* de
  IATA: los sistemas de liquidación procesaron más de **1,94 millones** de facturas interlineales y
  de proveedores en 2025 (**+18,0 %** contra 2024) y liquidaron más de **89.000 millones de USD**
  (83.000 millones en 2024). **Sólo la ICH**: **66.010 millones de USD** en 2025, máximo histórico,
  **+3,6 %** contra 63.750 millones. Tasa de éxito **99,9999 %** y **100 %** en término, entre
  **más de 580** participantes.
- **La ICH es también un seguro de contraparte, y eso conecta con el plano de insolvencia.** IATA
  describe la cámara como la aplicación de los principios de **compensación y neteo**, y dice que
  **ofrece protección en caso de incumplimiento de pago y/o quiebra**. La pasada 15 encontró el
  plano de la insolvencia del paquete turístico vacío de software; acá aparece el mecanismo que
  **sí** existe para el riesgo entre aerolíneas, y es de membresía, no de código.
- **Una regla de divisa que sí es implementable, y es la única pieza computable públicamente
  documentada del plano.** Los miembros usan las tasas de IATA para convertir la facturación
  interlineal a la divisa de facturación, aplicando **las tasas del mes anterior a la facturación
  del mes corriente**. Es una regla cerrada, verificable y fácil de equivocar: una factura
  interlineal **no** usa la tasa del día.
- **Hueco declarado, y es un hueco de verdad.** Se buscó regulación específica de EMEA sobre
  liquidación interlineal en 2026 y **no se encontró ninguna**. Lo único europeo que apareció fue el
  **Reglamento de Pagos Instantáneos de la UE (2024)**, que trata de transferencias bancarias
  instantáneas en general y **ninguna fuente lo conecta con la liquidación interlineal aérea**. No
  se afirma que no exista: se afirma que **esta búsqueda no la encontró** y que habría que ir a la
  Comisión Europea y a los reguladores nacionales. *Un hueco informado es información; el silencio
  se parece demasiado a la cobertura.*
- **Dónde vende Globant.** Conciliación: la factura interlineal entra por SIS y el extracto bancario
  entra por **`camt.053`**, y **existe librería abierta para el segundo y ninguna para el primero**
  ([`camt053`](https://github.com/sebastienrousseau/camt053), dual Apache-2.0 OR MIT, push de hoy).
  El trabajo vendible es el *matching* entre los dos, y es el patrón del que esta KB ya tiene
  recetas.
#### Crucero y pasajero marítimo — la única región con las cuatro obligaciones vigentes a la vez, y la que define el plano (2026-12-01, decimoctava pasada)

> **Todo este bloque es de fuente secundaria concordante.** `climate.ec.europa.eu` y
> `eur-lex.europa.eu` **no resuelven desde esta sesión** (fuera del dominio de red permitido).
> **Antes de comprometer una fecha de ETS o FuelEU con un cliente, verificar en fuente primaria.**

**1. ETS marítimo al 100% desde 2026.** Buques de **5.000 GT o más** que toquen puerto de la UE:
monitoreo, reporte y entrega de allowances, con la gradualidad llegando al **100% en 2026**.
Cobertura: **100%** de las emisiones en travesías entre puertos de la UE y **en muelle**, **50%**
en travesías que entran o salen de la UE. Y **desde las emisiones de 2026 el régimen incorpora
metano (CH₄) y óxido nitroso (N₂O)**, no sólo CO₂. El alcance incluye buques que transportan
carga **o pasajeros** con fines comerciales, lo que comprendería a los cruceros, aunque
**ninguna de las fuentes consultadas lo confirma de forma explícita para buques de pasajeros**:
anotado como punto a verificar, no como hecho.
**Las fechas de entrega discrepan entre fuentes secundarias**: una da el **2026-09-30** para
entregar el 70% de las emisiones verificadas de 2025; otra dice que las emisiones de 2026 se
entregan en 2027. Las emisiones verificadas de 2025 se reportan al **2026-03-31**.

**2. FuelEU Maritime tuvo su primer ciclo completo este año.** Saldo de conformidad aprobado en
la base de datos FuelEU al **2026-04-30**; **Documento de Conformidad a bordo al 2026-06-30**,
que es además el **plazo de pago de la penalidad**. Es decir: el plano llega a este pase con una
obligación ya **vencida y pagada o incumplida**, no futura.

**3. La lista de personas a bordo, y es la obligación específicamente de pasajeros.** Directiva
98/41/CE enmendada por la **Directiva (UE) 2017/2109**: el número de personas a bordo se
comunica por el **National Single Window** (art. 5 de la Directiva 2010/65/UE) o, si el Estado
miembro lo elige, a una autoridad designada **por AIS antes de zarpar**; el dato se recoge antes
de la partida y se reporta **a más tardar 15 minutos después de zarpar**. El período transitorio
de seis años desde el 2017-12-20 **terminó el 2023-12-20**. El informe intermedio de la Comisión
**COM(2024)76** indica que **todos los Estados miembros ya la transpusieron**, con demoras, y que
la mayoría actualizó su NSW a **SafeSeaNet v5.0**. Alemania lo exige por su NSW desde el
**2023-12-20**. Quedan fuera las embarcaciones de recreo.

**4. Derechos del pasajero marítimo.** El **Reglamento (UE) 1177/2010** rige cancelación, retraso
y tratamiento de reclamos en transporte marítimo y por vías navegables; aplica a cruceros que
**parten de un puerto de la UE** y **no** aplica a buques de hasta 12 pasajeros, ni a paseos de
excursión o avistaje, ni a buques sin propulsión mecánica. El TJUE sostuvo que la cancelación
**no extingue el derecho al transporte**: implica una **elección entre reembolso y reencaminamiento**,
y la indemnización por llegada tardía del art. 19(1) no hace perder ese derecho.
**Advertencia:** un resumen de operador consultado afirma que el pasajero de crucero no tiene
derecho a indemnización en ciertos casos, lo que **contradice el propio Reglamento**. No usar
resúmenes de operador como fuente de derecho.

**5. Tasas de puerto que cambian el costo por escala.** Grecia cobra desde el **2025-07-21** un
derecho **por pasajero y por puerto**: **20 € en Míconos y Santorini** de junio a septiembre y
**5 €** en los demás puertos en esa temporada —un itinerario que toque las dos islas en julio
suma **40 € por pasajero** sólo por esas dos escalas. **Barcelona: las fuentes no coinciden** —
una da 6 €/4 € autonómicos desde abril de 2026 según la escala sea de hasta 12 horas o más;
otra da 11 €/9 € incluyendo recargo municipal; y un recargo municipal de **24 €** aparece
reportado con aprobación inicial del pleno el **2026-10-06**, **sin confirmación de que esté
implementado**. No citar un número de Barcelona sin verificarlo. **Venecia: la tasa de acceso de
2026 es de visitante de día, no de crucero** —días seleccionados entre el 2026-04-18 y
aproximadamente el 2026-07-26/27, 5 € con reserva anticipada y 10 € de último momento— y
**no hay tasa general de acceso vigente** fuera de esa temporada.

**La oportunidad.** EMEA es la **única región con las cuatro obligaciones vigentes a la vez** y
la única donde el plazo ya venció en 2026. Y la capa que las cumpliría está vacía: `IMO DCS MRV`
= **0** repos, `SafeSeaNet maritime single window` = **0**, `EMSA maritime` = **0**,
`EU ETS maritime emissions` = **3** en total con el primero sin licencia. El entregable natural
es el de la **Receta 50** (el caño al NSW con reloj auditable) y la **Receta 51** (el libro mayor
que sostiene ETS y FuelEU sobre el mismo dato de buque). Es la quinta vez en esta KB que EMEA
tiene la norma y no tiene el cliente de la norma.


#### Mercancía peligrosa en cabina — EMEA: el regulador **no** obliga, y por eso el objeto de cumplimiento es la política del transportista (2026-12-01, decimonovena pasada)

**Grado de fuente: SECUNDARIO** (ver la advertencia de la región North America en este mismo
plano; `icao.int`, `iata.org` y los dominios de la UE no resuelven en este entorno).

**El hallazgo de la región, y es el que cambia la forma del entregable.** EASA **no publicó una
prohibición**: publicó un **Safety Information Bulletin** (reportado de mayo de 2025) que *pide a
las aerolíneas* reforzar y extender la comunicación a pasajeros sobre las restricciones de
transporte de baterías de litio, señalando cigarrillos electrónicos y power banks como
particularmente peligrosos. **Un SIB es material de recomendación, no una norma vinculante.**

**La consecuencia es que la obligación la crea el transportista, uno por uno.** Reportado: el
**grupo Lufthansa** (Lufthansa, SWISS, Austrian, Brussels Airlines y Eurowings) prohibió **el uso
y la carga de power banks a bordo** desde mediados de enero de 2026 —una fuente fecha el inicio el
**2026-01-15** y lo atribuye a la guía actualizada de EASA—, cubriendo tanto cargar un dispositivo
*desde* el power bank como cargar el power bank mismo, y exigiendo que el banco **no vaya en el
compartimento superior**. Para **Ryanair no se ubicó** política específica: **hueco declarado, no
cobertura**.

**Por qué esto importa para construir.** En las otras tres regiones el objeto que hay que modelar
es una norma con fecha. En EMEA el objeto es un **corpus de políticas de transportista**, que
cambia sin aviso, no tiene formato publicado, no tiene fecha de vigencia uniforme y **difiere
entre aerolíneas del mismo grupo y del mismo Estado**. Eso convierte el entregable de "calculadora
de umbrales" en **registro fechado y citado de políticas**, que es un producto distinto y más
caro de mantener —y es exactamente la forma que tiene el único repo del plano (`gate-check`:
30 reglas y 60 páginas capturadas), **que está sin licencia**.

**La discrepancia que se imprime.** Las fuentes dan fechas distintas para el inicio de la
prohibición de Lufthansa y difieren en el detalle; y la fuente que fecha la entrada en vigor del
cambio de ICAO el **2026-03-27** es un sitio de noticias, no el texto de ICAO. Tampoco se pudo
establecer si **todos** los transportistas de la UE adoptaron la regla. **Ninguna de estas fechas
debe comprometerse con un cliente sin leer el documento primario.**

#### 🆕 Pase 20 (2026-12-02) — el plano del ancla de confianza: EMEA es dueña de las dos únicas anclas que el código abierto sigue

**El hecho regional, y es el más fuerte de esta pasada.** De las ~190 autoridades emisoras del
mundo, **las *master lists* nacionales que alguna librería abierta sigue de verdad son
exactamente DOS, y las dos son de la UE: Alemania (BSI) y Países Bajos.** No es una impresión:
es el historial de issues de `gmrtd/gmrtd`, que en nueve meses de 2026 abrió y cerró **doce
tickets fechados** de actualización, **cinco de la lista alemana y siete de la neerlandesa, y de
ninguna otra**. *(Detalle y números de issue en `agents/trending.md`, pase 20.)*

**El BSI es, de hecho, el ancla por defecto del ecosistema abierto mundial** *(cifras
secundarias)*: publica la *German Master List* como ZIP de descarga libre, en DER, y su
trayectoria de 2026 da la medida del problema de mantenimiento — **581 certificados / 112 países
el 2026-01-08** (medido en la salida del README de `csca-masterlist-tools`, **primario**),
**588 el 28-05-2026** y **608 certificados de 119 emisores el 19-08-2026** *(secundario)*. **El
ancla creció 27 certificados y 7 emisores en siete meses.** Eso, y no la criptografía, es el
costo recurrente del plano.

**La mitad doméstica del plano también es un activo europeo.** El *stack* mdoc/EUDI permisivo es
EMEA de origen: **A-SIT Plus** (AT) con `vck` (79★, Apache-2.0, push 2026-12-01), **Procivis**
(CH) con `one-core` (164★, Apache-2.0), **Stelau** (FR) con `mdoc-web-verifier`, más
`IdentityPython/pyMDOC-CBOR`. Y en sellos visibles, **`tsenger/vdstools` (DE, Apache-2.0, 16★)
es el único repo del censo que además de parsear VDS los GENERA.**

**El estado real de la DTC en la UE, y conviene no venderlo con fecha** *(secundario)*: las
Credenciales Digitales de Viaje **no están en uso en ningún Estado miembro**, la **app EU Digital
Travel se prevé operativa a finales de 2030**, los pilotos de Países Bajos y Finlandia fueron de
**DTC Tipo 1** (Finlandia reportó 91% de facilidad de uso, con fallos de cámara y de red) y el
**Tipo 2 se pilotea en el proyecto ODYSSEUS**. ICAO llevó al **FALP14 (Montreal, abril de 2026)**
una propuesta para **añadir SARPs de DTC al Anexo 9, porque hoy el Anexo 9 no las tiene**. **Sin
estándar vinculante no hay «DTC-ready» con fecha**: es la misma trampa que esta KB ya registró
para ETIAS.

**Oportunidad.** **Servicio de ancla de confianza como producto**: un servicio que ingiere las
*master lists* del BSI y de Países Bajos, **las versiona, las fecha, las fija (*pin*) y mantiene
la CRL** —precisamente lo que `gmrtd` todavía no hace, issue #86 **abierto**— y expone un
veredicto de autenticación pasiva auditable. Es la pieza que falta en las dos mitades del plano y
la única región que ya tiene la materia prima publicada. Ver `compose/patterns.md`, Receta 59.
#### Añadido 2026-12-03 (pasada 21) — el tributo de pernoctación: la única región con ecosistema abierto, y el único Estado que escribió código lo archivó

**Es la región del plano.** Dieciséis de los veintitrés repos vivos del censo son europeos, y
**ocho de los ocho permisivos** también. La razón medida no es cultural: es **el conteo de
autoridades sin ventanilla común**. Italia aplicaría el tributo en **~1.409 comuni** según una
fuente sectorial —**sin confirmar, y el MEF o la Corte dei conti son la fuente que falta**— y
Alemania pasó de **42 a 59** de 200 ciudades comparadas entre 2025 y 2026 según el
Steuerzahlerbund (DEHOGA dice «unos 60»).

**Alemania: el mejor artefacto del plano, y cuatro capitales nuevas en un año.** Nuevas en 2026
según el Steuerzahlerbund: **Kiel, Saarbrücken, Mainz y Stuttgart** —Stuttgart con **3 € por
persona y noche desde el 2026-07-01**—, más Kassel, Königswinter y Ringsheim; para 2027 se
anuncian Bielefeld (3 €) y Hürth (2,50 €). Las tarifas van en general del **5 % al 7,5 %** del
precio (Berlín, Dortmund y Flensburg al 7,5 %), con modelos fijos como Düsseldorf (3 €, menores
exentos) y escalonados como Hannover (libre hasta 25 € por persona y noche). **Sobre eso,
[`keysethq/kurtaxe-daten`](https://github.com/keysethq/kurtaxe-daten) (CC-BY-4.0, uso comercial
explícito) publica 351 localidades con cita literal de la Satzung, sha256 del PDF y fecha de
verificación por tarifa, y 24 cambios ya decididos a futuro.** Es la pieza de partida más valiosa
de cualquier plano de cumplimiento de esta KB.

**Italia: el artefacto obligatorio, con su vencimiento y su sanción.** La declaración es **anual,
al 30 de junio** (la de 2026 cubre el año fiscal 2025), **sólo telemática**, con el modelo
ministerial del **DM 29 de abril de 2022** por el área reservada de la Agenzia delle Entrate o por
entratel y fisconline. Alcanza también a las **locaciones breves**. **Sanción del 100 % al 200 %**
del tributo por omisión, y **hay que declarar incluso con cero presencias**. ⚠️ Una fuente
sostiene que **el Modello 21 dejó de presentarse a los Comuni tras la ordenanza de la Cassazione
n. 1527 del 23 de enero de 2026**; **las demás fuentes no lo mencionan y queda sin confirmar** —
pero es justamente la salida principal de una herramienta abierta del plano (tendencia 77).

**Reino Unido: el Estado construyó el portal y el único código abierto está archivado.**
`visitorlevy.scot`, operado por el **Improvement Service** con los councils y lanzado —según el
Improvement Service— en **abril de 2026**, cubre registro, declaración y pago de todos los
esquemas aprobados. Y el levy **se engancha a la fecha de reserva**:

| Council | Tarifa | Estadías desde | Reservas desde | Estado al 2026-12-03 |
|---|---|---|---|---|
| Edinburgh | 5 %, **primeras 5 noches** | **2026-07-24** | — | Vivo. Primer periodo 24-jul a 30-sep-2026; retención del alojador **2 %** |
| Glasgow | 5 %, estadía completa | 2027-01-25 | **abril de 2026** | **Disparador vencido** |
| Aberdeen | **7 %**, estadía completa | 2027-04-01 | **2026-10-01** | **Disparador vencido** |
| Highland | £5 por habitación y noche **propuesto** (£2 hostels y campings) | sin aprobar | — | Cierre de consulta **en disputa**: 2026-11-30 vs 2026-12-10 |

La **Visitor Levy (Amendment) (Scotland) Act 2026** —cuyo nombre exacto varía entre fuentes—
habilita tarifas fijas además de porcentuales y, según gov.scot, exige que **la declaración siga
la fecha de la estadía** y permite **rectificar** lo ya enviado. ⚠️ El vencimiento del primer pago
de Edimburgo (declaración al 31-oct-2026, pago al 13-nov-2026) viene de **una fuente de baja
autoridad**; la retención del 2 % sí está en el esquema del council.

**El resto de EMEA, con las divergencias a la vista.**

| Jurisdicción | Lo medido | Cautela |
|---|---|---|
| **Cataluña** | Duplica desde abril de 2026: **6 €** por persona y noche en 5 estrellas, 2,40 € en 4, 1,20–4 € en el resto. Barcelona suma **+1 € por año hasta 8 € en 2029** | Es un **calendario de tarifas futuras**, no una tarifa |
| **España (IVA, no tributo turístico)** | El alquiler turístico de corta estancia **paga IVA desde el 2026-12-01**; las fuentes más recientes dicen **10 %** para estadías de hasta 30 noches, y **21 %** al arrendar a empresa que resubarrienda | **El 21 % general fue una propuesta de junio de 2026, no es ley.** Y una fuente condiciona el 10 % a **que el Congreso ratifique el decreto**, lo que **no pude confirmar**. **No conflacionar IVA con tributo de pernoctación** |
| **Grecia** | La tasa de resiliencia climática sustituyó al impuesto de pernoctación | **Rangos incompatibles entre fuentes**: 1,50–10 € por habitación y noche en una, 2–15 € en invierno y 4–15 € de abril a octubre en otra. **Publicar como disputado** |
| **Venecia** | Contributo di accesso de **5 € con 4+ días de antelación, 10 € sin ella**, en días seleccionados | Una fuente habla de 60 días (abr–jul) y otra de 72 días aprobados para 2027: **el calendario 2027 no está confirmado** |
| **Ámsterdam** | **12,5 %** del precio sin IVA en 2026. Y el **IVA de la estancia corta subió del 9 % al 21 % el 2026-01-01** | Las tarifas de 16 % y 20 % para 2027 y después **están discutidas, no adoptadas** |
| **Portugal** | Taxa municipal turística con reglamentación municipal de 2026 (p. ej. Regulamento n.º 831/2026 del 3 de julio) | **No medí tarifas ni cobertura municipal**: hueco declarado |

**La lectura comercial de la región.** EMEA es el único sitio donde se puede **construir sobre
algo**: el dataset alemán CC-BY da el esquema, el protocolo italiano da el patrón de «pedir el
reglamento», y el calendario de obligaciones está fechado. Pero la venta no es el envío —el
portal escocés lo hace gratis— sino **la agregación entre jurisdicciones y la prueba de con qué
norma se calculó cada noche** (recetas 63 y 64).


#### Añadido 2026-12-03 (pasada 22) — el plano de la franja: la única región que publica el artefacto de sanción

**EMEA es la región con la norma más vieja, el régimen más estable y —esto es lo valioso— el único
rastro público de ejecución del plano.**

**Marco.** Reglamento (CEE) **95/93**, artículo **10**: la precedencia histórica
(*grandfather rights*) se conserva usando la serie al menos el **80 %** de la temporada.

**Estado de la reforma, y está quieta.** El *fitness check* de la Comisión sobre franjas, servicios
de asistencia en tierra y tasas aeroportuarias **cerró consulta el 2025-10-28**, y una fuente
reporta **sin conclusiones publicadas al 2026-11-01**; la reforma de franjas se describe como
**estancada**. Históricamente una propuesta llegó a contemplar **85/15** y el *recast* provisional
**mantuvo 80/20**. **ACI EUROPE**, en su documento de posición de **2026**, pide **subir el umbral
del 80 % al 90 %** — es **posición de industria, no norma**. Guía de la Comisión del **2026-05-08**:
exención de obligaciones de franja por **problemas de suministro de combustible** ⚠️ (fuente única).

**Reino Unido: el artefacto.** El coordinador es **ACL** (Airport Coordination Limited), bajo las
*Airports Slot Allocation Regulations 2006*, y **publica avisos de sanción nominales**:

| Caso medido | Qué fue | Temporada |
|---|---|---|
| **British Airways — £2.000** | **Una** operación sin franja en Heathrow, Reglamento **16** | Verano 2026 |
| **British Airways — aviso separado** | **17** operaciones significativamente fuera de horario | Verano 2026 |
| **Croatia Airlines**, **Tunisair** | Sanciones por operaciones del invierno 2025 | Invierno 2025 |

**Y el requisito técnico que sólo aparece acá.** La guía de ACL de **junio de 2026** interpreta los
horarios de franja como **off-block y on-block —no despegue ni aterrizaje—** y espera vuelo
**exacto** al horario asignado. **Cualquier herramienta que calcule cumplimiento desde ADS-B o
desde horas de pista computa la cifra equivocada de forma silenciosa.** Es el requisito más
importante del plano entero y **ningún código abierto lo implementa**.

**Denominadores reales, que en este vertical son raros.** En Heathrow, verano 2026: **4.694 franjas
devueltas de 290.677**, es decir **1,6 %**, al **2026-10-15**. El Reino Unido permitió devolver hasta
el **10 %** en S26 y W26/27 — **se usó una sexta parte del alivio disponible**, lo cual dice que las
aerolíneas valoran la precedencia muy por encima del coste de operar en pérdida.

**Divergencia UK↔UE, que es oportunidad.** ACL consultó su **Código de Ejecución** a principios de
2026 (consulta **extendida al 2026-05-31**), y sus procedimientos de **mayo de 2026** para la
Presidencia de la UE en Dublín anuncian **monitoreo rutinario y ejecución estricta** de 95/93 con
sanciones por uso indebido intencional. **Dos regímenes divergiendo sobre el mismo formato de
mensaje ⇒ el producto vendible es el que computa *ambos* y deja rastro de cuál aplicó.**

⚠️ **`acl-uk.org` devuelve 403 en el CONNECT del proxy de esta sesión y `eur-lex.europa.eu` no
resuelve.** Ni los avisos de sanción ni el texto del 95/93 fueron leídos en forma primaria.

**Oferta abierta medida: los cuatro repos del formato SSIM son europeos en origen y los tres
fixtures de coordinador son de Austria, Bélgica y Países Bajos.** EMEA es, con diferencia, la región
con más oferta — y aun así **nadie implementa el 80 % ni el reloj de bloques.**

#### Añadido 2026-12-03 (pasada 23) — el dato anticipado de carga: el aéreo ya pasó su fase y la oportunidad se mudó a privacidad

**Corrección a un error que es fácil cometer y que casi cometí.** El ICS2 está en boca de todos por
sus plazos de 2026, **y esos plazos no son del aéreo**. Medido: el **aéreo entró en el Release 2,
obligatorio desde el 2024-03-01**; el **Release 3 cubre marítimo, carretera y ferrocarril**. Las
fechas que circulan para 2026 —mensajería v3 obligatoria el **2026-02-03**, y prórrogas nacionales
hasta el **2026-05-31** con go-live completo el **2026-06-01**— **corresponden a esos modos, no al
aéreo**, y además **las fuentes discrepan entre sí**. ⚠️ **No vender «el plazo ICS2 de 2026» a un
cliente de carga aérea: para el aéreo la obligación lleva más de dos años vigente.** La venta aérea en
EMEA es de **remediación**, no de preparación.

**Dónde está entonces la oportunidad europea: en el choque con ACAS.** Un forwarder europeo que
embarca a EE. UU. debe transferir **email y teléfono del consignatario** —y, en el tramo condicional,
**IP y MAC**— a una autoridad de un tercer país. El propio CBP admite el conflicto con el **GDPR** en
su FAQ. Y el hueco real está declarado: **ninguna de las fuentes consultadas explica cómo se satisface
la base jurídica ni el mecanismo de transferencia** (cláusulas contractuales tipo u otro). ⇒ **es
trabajo de consultoría de privacidad con un entregable técnico detrás, y hoy no lo cubre nadie.**

**La capa de coordinación sectorial, fechada.** IATA lanzó en **marzo de 2026** un **Air Cargo AI
Excellence Hub** que reúne aerolíneas, handlers, forwarders, proveedores y **reguladores**, y una
herramienta de *AI Subject Matter Expert* que arranca por la **DGR** y el **ICHM**. Su
**Digital Cargo Program** de **Budapest, 23-24 de septiembre de 2026** incluye una **encuesta EMEA de
madurez de digitalización** y sesiones de adopción de ONE Record. ⚠️ Son fuentes del propio organismo
y prensa sectorial: **compromiso declarado, no adopción medida.**

**Oferta abierta medida en la región: 0 repos** de declaración ICS2/ENS. Y el dato de la región es de
otro orden: **el servidor de referencia europeo del estándar, NE:ONE del consorcio DTAC, está en el
GitLab de la Open Logistics Foundation y no en GitHub**, con licencia **Open Logistics Foundation
License 1.3** según el `NOTICE` de un repo aguas abajo. **No fue leída.** ⇒ **el activo europeo más
importante del plano es invisible a un censo de GitHub y su licencia está sin verificar.**


#### Añadido 2026-12-03 (pasada 24) — tiempo compartido: la UE reabrió el derecho de consumo hace tres semanas y dejó este producto afuera

**La norma vigente del plano: Directiva 2008/122/CE.** Derecho de desistimiento de **14 días
naturales**; durante ese período **el operador no puede exigir ningún pago anticipado ni depósito** —
la prohibición de anticipo es la pieza con más dientes de toda la directiva; información precontractual
obligatoria mediante **formulario normalizado**, gratuito y en una lengua oficial del Estado miembro del
consumidor. El alcance incluye productos que no son el clásico: **contratos de menos de tres años** y
**alojamiento móvil** (barcos de crucero y de canal).

**★ El hecho fechado, y es de hace tres semanas: el paquete de consumo de la Comisión del 2026-11-11.**
El **Digital Fairness Act** se propuso como **Reglamento que sustituye a la Directiva de Prácticas
Comerciales Desleales**, alcanzando **todas** las prácticas B2C, offline y online, **incluidas las de
operadores de fuera de la UE que apuntan a consumidores europeos**; trae un botón de **«terminar el
contrato acá» (art. 23)**; su **art. 2 se declara sin perjuicio del derecho contractual** (validez,
formación y efectos quedan intactos); y lo acompaña una **directiva de simplificación que modifica la
Directiva de Derechos del Consumidor 2011/83/UE**, además de una revisión del Reglamento CPC.

**Y la Directiva de Tiempo Compartido 2008/122/CE no aparece en el paquete en ninguna fuente que pude
leer.** Es decir: **la UE reabrió el derecho de consumo y este producto quedó con su régimen de 2008
intacto.**

⚠️ **Límite declarado, y es importante para no vender una certeza que no tengo:** **`ec.europa.eu` no
resuelve desde la red de esta sesión** y `eur-lex.europa.eu` ya estaba registrado como no resoluble. El
texto del DFA **no se leyó en forma primaria**. Lo que afirmo es que **la ausencia del tiempo compartido
es una ausencia en la cobertura secundaria**, no una ausencia verificada en el texto. Antes de
presentarlo a un cliente: leer el paquete y confirmar.

**Reino Unido:** la 2008/122 permanece como derecho retenido según su transposición (el texto sigue
publicado en `legislation.gov.uk`); **no se encontró cambio en 2026** — y eso es una búsqueda sin
resultado, no una confirmación de que no haya nada.

**Oportunidad por región:** el verificador de información precontractual contra el **formulario
normalizado** de la 2008/122, con la comprobación de que **no se solicitó anticipo durante los 14 días**
— que es la cláusula cuya violación es más fácil de probar sobre datos de pago, y por lo tanto la más
automatizable del régimen europeo.

#### Compensación por disrupción — EMEA (2026-12-03, vigesimoquinta pasada)

**La única región de las cuatro cuyo libro de reglas se acaba de reescribir — y el resultado
sorprende por lo que NO cambió.**

**La reforma de 261/2004, cronología medida (toda de fuente secundaria):** acuerdo provisional el
**2026-06-15** (una fuente lo fecha el **2026-06-13**, cuando los embajadores de la UE cerraron
posición — **discrepancia registrada**); aprobación del Parlamento el **2026-07-07**; adopción del
Consejo el **2026-07-13**; **aplicación esperada hacia 2027**. Documentos de rastro:
`P10_TA(2026)0009` (resolución legislativa del PE) y `PE-CONS 39/2/26 REV 2` (texto acordado para
adopción).

**Lo que se mantuvo, y es el titular real:**

| Elemento | Resultado de la reforma |
|---|---|
| Umbral de activación | **3 horas — RETENIDO** |
| Importes | **€250 / €400 / €600 — RETENIDOS** |
| Bandas de distancia | 1.500 km / 3.500 km |
| Propuesta del Consejo de €300/€500 con umbral de 4 o 6 h | **NO sobrevivió** |
| Equipaje de mano gratuito | Asegurado en el acuerdo |

Es decir: **las siete herramientas de código abierto que esta pasada midió no quedaron obsoletas.**
Entré a este plano con la hipótesis de que el cambio de modelo de compensación dejaría a todas
escribiendo derecho derogado. **La hipótesis está falsada** y se registra como tal.

⚠️ **CONTRADICCIÓN ENTRE FUENTES SECUNDARIAS QUE NO PUDE RESOLVER Y QUE NO HAY QUE VENDER:** un
resumen de un boletín jurídico reporta que la compensación pasa a ser **«30 % del precio del
vuelo»** para trayectos de ≤1.500 km, con porcentajes mayores en rutas largas — un modelo de
**porcentaje de tarifa** incompatible con los importes fijos que las demás fuentes dicen que se
retuvieron. **Una de las dos lecturas está mal y no puedo determinar cuál.** Citar como disputado;
no construir precio ni producto sobre el 30 % hasta leer el texto adoptado.

**El detalle del Art. 7(2) que casi publiqué como novedad y no lo es.** La reducción del **50 %**
cuando el reencaminamiento llega dentro de cierto margen **ya existe** en 261/2004 y tiene **tres**
escalones (2 h para ≤1.500 km, 3 h para 1.500–3.500 km, 4 h para el resto), y está redactada para
el reencaminamiento del Art. 8, no para la demora pura de la línea *Sturgeon*. Una fuente la
presentaba como cambio de la reforma. **No lo es.** Se registra el casi-error porque es
exactamente el tipo de dato que se compila como entidad equivocada.

**Reino Unido — régimen separado desde el Brexit, y con importes propios en libras:** UK261,
**£220 / £350 / £520**, medidos dentro de `prathammukewar/delay-pay`. Un producto que trate
«Europa» como una sola jurisdicción está mal por construcción.

**La oportunidad de EMEA, y es una ventana con fecha:** la reforma **se adoptó pero aún no se
aplica** (hacia 2027). Eso abre el único hueco de *readiness* de las cuatro regiones: los
organismos nacionales de aplicación (NEB) y los transportistas tienen que llegar a la aplicación
con los flujos ya adaptados. Es venta de preparación con plazo conocido, no de remediación.

⚠️ **LÍMITE DE SOURCING, Y LA RACHA DE LA FLOTA LLEGA A ONCE:** `eur-lex.europa.eu`,
`data.consilium.europa.eu` y `www.consilium.europa.eu` **no resuelven DNS desde esta sesión**
(`getaddrinfo ENOTFOUND`, verificado con `getent hosts` y con `curl`). El texto adoptado **no fue
leído en forma primaria**. Todos los datos de esta sección son secundarios. **Para cerrar el plano
hay que habilitar `eur-lex.europa.eu` en la red de la sesión.**
#### Añadido 2026-12-03 (pasada 26) — el plano del ruido: la única región donde el método es público, y la única con una fórmula que convierte decibelios en vuelos

**Por qué EMEA es la región fuerte de este plano.** El **Anexo II de la Directiva 2002/49/CE** (END),
en su versión modificada, alinea el modelo de ruido de aeronave con **ECAC Doc 29, 4.ª edición**, y
las metodologías CNOSSOS-EU aplican a los mapas estratégicos **desde el 2018-12-31**; los indicadores
son **Lden** (molestia) y **Lnight** (alteración del sueño). **La norma nombra un documento, así que
cualquiera puede implementarlo — y cuatro lo han hecho** (ver `agents/top.md`). Nota histórica útil
para fechar versiones: la Directiva de 2002 citaba la Doc 29 **de 1997**, y una recomendación de la
Comisión de 2003 previó atender a la versión revisada cuando ECAC la adoptara.

**★ Países Bajos: el reparto 50/50 es una fórmula, y es lo que se vuelve software.** El **Airport
Traffic Decree (LVB)** de **Schiphol** está **en vigor desde el 2026-11-01**: máximo **478.000
movimientos anuales**, **27.000 nocturnos**, objetivos de reducción de **≈20 % de día y 15 % de
noche**, y el **enfoque equilibrado incorporado jurídicamente** al decreto. El crecimiento hacia
**500.000** es condicional a que el ruido siga bajando, con decisión de **ambas cámaras** del
parlamento, y **la mitad de cada reducción va a los residentes y la otra mitad es convertible en más
vuelos**. En una evaluación intermedia de **agosto de 2026** el ministerio reportó una **caída del
17 % de residentes gravemente afectados**. Antecedente procesal: el **2026-03-11** la Sección de
Jurisdicción Administrativa del Consejo de Estado **anuló** una modificación anterior que fijaba el
tope de 478.000 desde el 2025-11-01.
⚠️ **Las fuentes discrepan sobre la redacción del objetivo diurno** (20 % de molestia vs. 15 % de
molestia severa) y son **prensa y agregadores, no la publicación oficial neerlandesa**: citar como
«≈20 % día / 15 % noche, redacción discrepante». Municipios del entorno, incluida Ámsterdam, piden
**400.000** y cierre nocturno parcial.

**★ Irlanda: la Comisión tumbó la restricción por el EXPEDIENTE, no por el fondo.** Decisión de la
Comisión del **2026-02-10**: el tope nocturno de **Dublín** —**35.672 movimientos** entre 23:00 y
07:00, ≈**98 por noche**— **no cumple** el Reglamento (UE) 598/2014, porque se adoptó **sin evaluar
si medidas de los otros tres pilares** del enfoque equilibrado habrían logrado el objetivo. Bajo ese
Reglamento las restricciones operativas son **último recurso**, proporcionadas y no más allá de lo
necesario, y deben ir precedidas de la evaluación de alternativas (procedimientos operativos,
planificación del uso del suelo, renovación de flota). Una resolución final de la capacidad de
Dublín se esperaba **más adelante en 2026**.

**Revisión del propio Reglamento 598/2014:** evaluación en curso con consulta pública —una fuente
secundaria la data el **2026-08-27**— y el conjunto de la evaluación **hasta el Q1 de 2027**. **Hay
ventana de influencia y de producto.**

**Reino Unido: el presupuesto de cuota ya es un número publicado.** El sistema **Quota Count (QC)**
rige en los aeropuertos londinenses **desde 1993**: cada aeronave recibe una puntuación por ruido,
para desincentivar las más ruidosas. Para 2026, un aviso aeronáutico del Reino Unido da en
**Heathrow** una **cuota de ruido de verano de 3.250** para movimientos y la documentación operativa
del aeropuerto una **cuota de ruido de 2.735**; las cifras de invierno reportadas son **2.550
movimientos y 2.415 puntos**, estas últimas **de un blog, no de fuente oficial**. El **periodo de
cuota nocturna** que las cuotas vigilan es **23:30–06:00**; el periodo nocturno amplio para
contornos es **23:00–07:00**. Una consulta de expansión de Heathrow propone un periodo global de
cuota nocturna de **23:00–07:00**, sin fecha de cierre identificada.
⚠️ Fuentes de consumo afirman una «prohibición voluntaria» de salidas 23:00–06:00 que **contradice**
la línea oficial de que Heathrow no tiene prohibición formal: **no usar ese dato**.

**Oportunidad (recetas 82 y 83):** (a) **el expediente del enfoque equilibrado con el contrafactual
calculado por pilar** —exactamente lo que faltaba en Dublín—, construible sobre
[`phonometry`](https://github.com/jmrplens/phonometry) (**MIT**, la única permisiva) con
[`openap`](https://github.com/TuDelft-CNS-ATM/openap) (LGPL-3.0) en lugar de `pybada` por su enmienda
EUPL; y (b) **el libro mayor de cuota QC** —devengo, saldo y proyección de agotamiento—, que no
modela ruido y por tanto **no choca con ningún modelo obligatorio**.



#### Añadido 2026-12-03 (pase 27) — el plano del pasivo de fidelización

**EMEA es la única de las cuatro regiones sin régimen específico de puntos, y eso se escribe como
hallazgo, no como silencio.**

**Hueco informado, declarado explícitamente:** no se encontró **ninguna norma de la UE específica
sobre caducidad o devaluación de puntos de fidelización**, ni ninguna actuación de *enforcement* de
2026 sobre programas de viajero frecuente. Lo que aplica es el régimen general —Directiva de
Derechos del Consumidor y Directiva de Prácticas Comerciales Desleales—, que **no menciona los puntos**.
La lectura de que una cláusula de caducidad escondida en la letra chica, o introducida sin aviso,
sería impugnable bajo ese régimen general proviene de **blogs sectoriales, no de una sentencia**, y
así debe citarse. Lo mismo la afirmación de que no cabe aplicar retroactivamente una caducidad más
estricta a puntos ya acumulados: es caracterización de blog.

**Lo que sí está fechado es un cambio de programa, no de ley.** Flying Blue (Air France/KLM) pasó el
**2026-05-04** a un reloj único de **24 meses desde la última actividad**, con exenciones para élites,
suscriptores de Flying Beyond/Extra, titulares de tarjetas co-brand de Air France y KLM, y cuentas de
menores. Para comparación regional: Air Canada Aeroplan mantiene su caducidad **en pausa hasta
2026-11-29**, con la regla de 18 meses reanudándose el **2026-11-30** (tabla de blog, confirmar).

**Lo que sí es norma en la región toca al agente, no al punto.** El **Artículo 50 del Reglamento de
IA** se aplica desde el **2026-08-02**: hay que informar al viajero cuando interactúa con un sistema
de IA, lo que alcanza a chatbots de reserva y conserjería y a voz que atiende llamadas. Sobre las
obligaciones de **alto riesgo** las fuentes **se contradicen** y hay que decirlo: varias afirman que
son exigibles desde agosto de 2026 alcanzando precio dinámico y perfilado de huéspedes, mientras otra
describe el **Reglamento (UE) 2026/1744** («ómnibus digital» de IA) **diferiendo** los requisitos de
alto riesgo de los sistemas autónomos del Anexo III **al 2027-12-02**. Son blogs de baja autoridad en
los dos sentidos. **Citarlo como disputado y confirmar contra el Diario Oficial.**

**Adopción, medida por terceros:** Skift describe una fase de «pruébalo» —el viajero planifica con IA
y casi no reserva con ella—; la encuesta de Expedia de marzo de 2026 da **53 %** cómodo con que la IA
sugiera opciones y **66 %** que no le confiaría la compra. En España, Eurostat pone la adopción de IA
en empresas encuestadas en **20,2 %** (2025). Estructuralmente, cerca de **tres cuartas partes** de
los hoteles europeos son de propiedad independiente, lo que Skift señala como riesgo de visibilidad
en las respuestas de IA.

**Oportunidad.** Dado que no hay régimen de puntos, la venta en EMEA **no es de cumplimiento de
fidelización**: es (a) el cronograma IFRS 15 para el emisor, que aquí es igual de obligatorio y
tampoco tiene software abierto, y (b) la transparencia del Artículo 50 sobre los asistentes que ya
están desplegados. La oportunidad regulatoria de puntos, si llega, llegará por la revisión del
régimen de consumo: **no hay nada fechado que vender hoy.**
#### Añadido 2026-12-03 (pasada 28) — el plano del animal vivo: la única región cuyo libro de reglas se reemplazó entero hace siete meses

**EMEA es la región decisiva de este plano, y por una razón de fecha.** El Reglamento (UE) 576/2013
—la norma de movimiento no comercial de perros, gatos y hurones— **dejó de aplicarse el 21 de abril
de 2026**. Fue derogado formalmente por el art. 270(2) del Reglamento (UE) 2016/429 (Ley de Sanidad
Animal) **desde el 21 de abril de 2021**, pero el art. 277 lo mantuvo aplicable cinco años más. Ese
plazo venció.

| Norma | Qué es | Fecha |
|---|---|---|
| Reglamento Delegado **(UE) 2026/131** | El nuevo marco de movimiento no comercial, bajo la Ley de Sanidad Animal | De 20 de enero de 2026; **se aplica desde el 22-04-2026** |
| Reglamento de Ejecución **(UE) 2026/705** | **Modelos** de documento de identificación y declaraciones | De 20 de marzo de 2026 |
| Reglamento de Ejecución **(UE) 2026/636** | **Listas** de terceros países y territorios (reemplaza el anexo II del 577/2013) | Se aplica desde el 22-04-2026 |
| Derogados **desde el 22-04-2026** | Ejecución (UE) n.º **577/2013** y Ejecución (UE) **2021/1938** | — |

**Transitorias, y son la parte vendible:** un pasaporte emitido con el modelo del 577/2013 **se
considera conforme si fue emitido antes del 1 de enero de 2028**, y hay transitorias de certificados
zoosanitarios **hasta el 31 de marzo de 2027**. Novedades sustantivas del 2026/131: el concepto de
**«movimiento no comercial único»** —pensado para cerrar el abuso del régimen— trazabilidad más
estricta, y disposiciones nuevas para perros militares, de fuerzas del orden y de búsqueda y rescate.
El núcleo (microchip, vacuna antirrábica, pasaporte UE) se mantiene en lo esencial.

⚠️ **Dato en disputa, no publicar como establecido:** varias guías comerciales dan el **1 de octubre
de 2026** como la fecha desde la cual sólo valen los certificados del 2026/705. **Esa fecha no
aparece en el texto del Diario Oficial que alcancé**, que en cambio da las transitorias de 2027-03-31
y 2028-01-01. Citar como «fecha discutida entre fuentes secundarias».

**La consecuencia comercial, y es la mejor del plano entero:** el libro de reglas de la UE se
reemplazó hace siete meses, y **el software abierto del plano todavía cita el derogado**. Medido:
`576/2013` está en ruta de producción en `andersonor124/AnimalRelocation` (`data/countries.ts:63`,
campo `authorityName`), en `auroradsm-dev/mypettravel` (`config/rules/*.json`, campo
`regulationReference`) y en `zxcg770/PetFly` (corpus RAG **y** `faiss_chunks.json`). `2016/429`, la
norma habilitante real, **no la nombra ninguno de los ocho**. Sólo `Mrwwwwwwww/PetWaymark` migró, y
su `data/` cita `2026/131` quince veces con `effective_from: "2026-04-22"`.

**Esto no es una oportunidad de construir desde cero: es una de corrección fechada.** Hay motores de
reglas ya escritos, con esquema, que devuelven respuestas legalmente vencidas. Un encargo de
«migración normativa 576/2013 → 2026/131 + 2026/705 + 2026/636» tiene alcance acotado, fecha de
corte pública, y un entregable verificable (el diff del ruleset). Se vende a quien ya opera un
servicio de reubicación en la UE y no sabe que su checklist caducó en abril.

**Brecha declarada, y es la de siempre:** `eur-lex.europa.eu` **no resuelve desde esta sesión**
(`getent hosts` vacío, `curl` → `http_code=000`). **Undécima pasada consecutiva de la flota sin
lectura primaria de texto regulatorio.** Matiz que esta pasada separa por primera vez: el texto del
DO **sí llegó como cita verbatim dentro de resultados de búsqueda** (considerandos del 2026/636,
transitorias del 2026/705). Eso es **texto primario por canal secundario**: más fuerte que un resumen
comercial, más débil que una lectura primaria, porque no permite verificar numeración de artículos ni
el contexto que rodea la cita. Hay que habilitar el dominio en la configuración de red de la sesión.

#### Añadido 2026-12-03 (pasada 29) — plano de la especie protegida: la única región cuyo libro de reglas se reescribió este año, con fechas

**El instrumento, fechado.** Reglamento (UE) **2026/1383** de la Comisión, de **22 de junio de 2026**, publicado en el DOUE del **26 de junio**, **en vigor el 29 de junio de 2026**: revisa los anexos del Reglamento (CE) **338/97** para incorporar los resultados de CoP20.

**★★★ La brecha de 16 semanas, que es el hecho operativo de la región.** Hasta el **28 de junio de 2026** las autoridades europeas **no podían exigir el permiso de importación del 338/97 para especies del Anexo B**. Entre el **5 de marzo** (efecto CITES global) y el **29 de junio** (exigibilidad UE) la misma especie estuvo listada internacionalmente y no exigible en la UE. **En 2026 el régimen de una especie cambió dos veces, en dos fechas, según la jurisdicción.**

Cambios concretos reportados del 2026/1383: *Gazella dorcas* e *Hyaena hyaena* salen del Anexo C; *Damaliscus pygargus pygargus* sale del Anexo B; *Ailurus styani* y *Neomonachus* spp. entran en el Anexo A por nomenclatura; *Santalum album* entra en el Anexo D, *Othonna clavifolia* sale; se corrige la grafía de *Adenia pechuelli*; se modifica la nota 12 de las notas de interpretación. **Hay enmiendas con aplicación diferida**, con taxones en el Anexo B sujetos a esas fechas diferidas.

**Reino Unido, instrumento separado:** «The Control of Trade in Endangered Species (Amendment and Revocation) Regulations **2026**» (legislation.gov.uk). ⚠️ **No leído en texto primario** — legislation.gov.uk no resuelve desde esta sesión. Tratarlo como existente y sin detalle verificado.

**La oferta EMEA, y es la mejor ingenierizada del plano:**

| Repo | Licencia | Último commit | Geografía |
| --- | --- | --- | --- |
| https://github.com/wildlife-dynamics/wwf-traffic | BSD-3-Clause | 2026-10-01 | Greater Virunga Landscape: **Ruanda, Uganda, RDC** (buffer 30 km) |
| https://github.com/dataforgoodfr/exotic-trade-monitor | MIT | **2026-12-02** | **Francia** — Data For Good Saison 15, pipeline `dbt` |
| https://github.com/stuartemiddleton/floraguard_crawler | **CC-BY-4.0** (no apta para software) | 2025-06-19 | **Reino Unido** — Univ. Southampton + RBG Kew; crawler de comercio ilegal de flora |

**Oportunidad concreta:** la brecha de fechas de efecto es un producto. Ningún repo del plano modela fechas de efecto (`2026/1383`: 0 de 12; `338/97`: 0 de 12). Un servicio que responda «¿necesito permiso para este taxón, en esta jurisdicción, en esta fecha?» tiene en EMEA el caso de uso más agudo y la base normativa más movida — y se construye con la Receta 90, sobre `rcites`, que **ya expone `spp_eu_legislation()` junto a `spp_cites_legislation()`**.

**Y una advertencia de entrega:** `wwf-traffic` es un workflow `ecoscope-workflows` listo para reapuntar a otra geografía cambiando el alcance de países y el límite geográfico en `spec.yaml`. Es la vía más rápida a una línea base para una propuesta en África oriental.



#### Añadido 2026-12-03 (pasada 30) — el plano del precio total: la región con el deber más antiguo, la aplicación más agresiva, y la que borró la frontera con el plano del tributo de pernoctación

**El hecho que ordena la región:** en viaje aéreo, EMEA tiene el deber de precio total **desde
2008** — dieciocho años antes de la regla estadounidense de alojamiento. Y en 2026 el Reino Unido
pasó de tener la norma a **cobrarla**.

**UE — el deber viejo y su jurisprudencia.** El **Reglamento (CE) n.º 1008/2008, artículo 23(1)**
exige que **el precio final a pagar se indique en todo momento**, incluyendo la tarifa más todos los
impuestos, cargos, recargos y tasas **inevitables y previsibles** en el momento de la publicación, y
exige además **desglosar** tarifa, impuestos, tasas aeroportuarias y otros cargos (seguridad,
combustible). El TJUE añadió lo que no se puede omitir: **no basta anunciar un precio final — hay
que mostrar los IMPORTES de cada componente**. Y en sentido inverso, los **suplementos opcionales**
(el equipaje facturado de pago es el caso discutido) **quedan fuera del precio final** y deben
presentarse con claridad: no se pueden meter dentro ni tratar como parte de la tarifa.

**Novedad de 2026 que conviene conocer porque fija una regla de arquitectura:** una comunicación de
la Comisión de **2026-05-08** (contexto de la crisis de Oriente Medio, recargos de combustible)
razona que, como la obligación se refiere **al precio final del billete a pagar**, **queda excluida
toda modificación retroactiva del precio**: un recargo añadido después de la venta exigiría cambiar
las condiciones del contrato. *Traducción para el diseño del sistema: el precio mostrado y aceptado
es un compromiso inmutable, no una estimación.* Es el mismo principio que el `accepted-pricing-lock`
que HAIP ya implementa (ver `verticals/solutions.md` de esta pasada) — **el vertical abierto ya tiene
la pieza correcta para esto y le falta la de los cargos**.

**Reino Unido — la jurisdicción más activa del mundo en este plano en 2026.** La DMCCA habilitó al
CMA a sancionar directamente, y la guía **CMA209 «Unfair commercial practices: price transparency»**
(**actualizada 2026-01-07**) establece lo que debe entrar en el total:

- El total por adelantado **con los cargos obligatorios**, no añadidos después.
- **Prohibida la «partitioned pricing»** (trocear el precio sin presentar el total), igual que el
  *drip pricing*, salvo que sea **genuinamente imposible** calcular el total por anticipado.
- Si de verdad no se puede calcular, hay que **dar al consumidor la información para calcularlo**.
- **Y aquí está el borrado de frontera entre planos:** las **tasas locales devengadas en el
  extranjero y no pagadas en la compra** se consideran normalmente **razonablemente calculables**, y
  por tanto **deben incluirse en el total principal** — es decir, **el tributo de pernoctación
  (plano 21 de este KB) y los *resort fees* entran en el precio anunciado**, con un **tipo de cambio
  razonable y mostrado junto al total**.

> **Consecuencia directa y es la mejor noticia de esta pasada para el KB:** el número que el plano
> del tributo de pernoctación aprendió a calcular (pasada 21) **es ahora un insumo obligatorio del
> precio anunciado en el Reino Unido**. Los dos planos dejaron de ser independientes. Quien ya
> modeló la tasa turística tiene media implementación de CMA209 hecha.

**La aplicación, con importes y fechas:**

| Caso | Importe / estado | Fecha | Conducta |
| --- | --- | --- | --- |
| **AA driving schools** (y BSM) | **4,2 M £ de multa + 760.000 £ de reembolsos** | **2026-04** | **Primera multa por *drip pricing* bajo la DMCCA** |
| **Marks Electrical** | 720.000 £ | 2026-06 | *Drip pricing* |
| **StubHub** | ~900.000 £ | 2026-06 | *Drip pricing* |
| **viagogo** | **Conclusión provisional** | **2026-11-19** | *Drip pricing*: ocultó impuestos y comisiones de reserva hasta fases posteriores del checkout |
| **Ryanair** | Investigación abierta | 2026-06 | Cargo a adultos por sentarse con niños de 2 a 11 años, y si debe ir en el precio inicial |
| **Secret Escapes** | Investigación abierta | 2026 (**fecha en disputa**) | Si los totales de paquetes omiten costes obligatorios como **cuotas ATOL y *resort fees*** |
| **Caledonian Travel** | Investigación abierta | 2026 (**fecha en disputa**) | Si los totales por adelantado incluyen **suplementos individuales y tasas municipales** |
| **Trainline, Virgin Atlantic, RED Driving School** | Investigaciones abiertas | **2026-08-18** según un despacho | *Drip pricing* |

**Escala declarada por el CMA: casos contra 23 empresas, más de 12 M £ en multas y 2,3 M £ en
reembolsos al consumidor.** Carta abierta del **2026-11-02**: los gastos de envío obligatorios deben
ir en el total **en cada etapa en que se muestre un precio**.

⚠️ **Discrepancia de fuentes que hay que declarar en propuesta:** un despacho fecha las
investigaciones de **Trainline, Virgin Atlantic y RED** el **2026-08-18**, mientras otro fecha tres
investigaciones (**Bannatyne, Secret Escapes, Caledonian Travel**) el **2026-11-18**. Podrían ser
**dos oleadas distintas** y no pude confirmarlo. **Citar la conducta, no la fecha**, salvo para AA
(abril), Marks y StubHub (junio) y viagogo (19 de noviembre), que son consistentes.

**Lo que viene y NO es ley todavía — el DFA.** La Comisión publicó la propuesta de **Digital
Fairness Act el 2026-11-11** (el KB ya la registra en `intel/trends.md`). Para este plano: el
**Anexo I** incluiría el ***drip pricing* entre las prácticas desleales en toda circunstancia**, y el
primer precio tendría que incluir **todos los cargos inevitables**. Es **sólo una propuesta**:
Parlamento y Consejo deben acordar el texto y **las fuentes coinciden en que difícilmente se aplique
antes de 2028**. Tres precisiones para no sobrevender: (a) **no hay prohibición general del precio
personalizado** — sólo se veta el basado en perfilado que pueda dañar a menores o consumidores
vulnerables cuando el comerciante tenga certeza razonable de esa condición (art. 13); (b) **no
prohíbe el precio dinámico de entradas** — exige mostrar cuántas quedan al precio anunciado y el
precio máximo (art. 18(1)), y en cola virtual el precio vivo y el máximo (art. 19); (c) restringe
los precios tachados basados en PVP recomendado.

**Límite de fuentes de esta pasada, y es el décimo primer caso consecutivo en la flota:**
`eur-lex.europa.eu` aparece en los resultados pero **ni el Reglamento 1008/2008 ni la propuesta de
DFA fueron leídos en texto primario**; CMA209 tampoco se leyó del PDF de gov.uk. Todo lo anterior
proviene de fuentes secundarias (despachos y prensa especializada) **salvo las citas textuales del
artículo 23(1)**, que aparecieron literalmente en los resultados.


#### Añadido 2026-12-03 (pasada 31) — plano de la devolución al viajero: la UE digitalizó todo MENOS esto, y las fechas son de 2026

**El hallazgo de la región, y está buscado expresamente:** **no existe instrumento europeo** que
digitalice la devolución al viajero. Lo que sí se adoptó es otra cosa:

- **ViDA** — **Directiva (UE) 2025/516** y **Reglamento (UE) 2025/517**, adoptados en **marzo de
  2025**: declaración digital, economía de plataformas y registro único de IVA. **No cubre la
  exportación al por menor por viajeros.**
- **Certificado electrónico de exención de IVA** — acuerdo político en el Consejo en **diciembre de
  2024**: sustituye el papel en exenciones de embajadas y fuerzas armadas, con transición en que
  conviven papel y electrónico. **Tampoco cubre al turista.**

**Por tanto el deber sigue siendo NACIONAL: veintisiete sistemas, y cuatro de ellos cambian en
2026.** Esto es lo que hace de EMEA la región con la mayor oportunidad a corto plazo del plano.

| País | Qué cambia y cuándo | Base / sistema |
| --- | --- | --- |
| **Países Bajos** | **El sello de papel se suprime el 2026-01-01**; validación digital de exportación obligatoria | Art. 23a modificado del Decreto de aplicación del IVA de 1968 |
| **Chequia** | El vendedor remite **electrónicamente los datos del viajero y de su documento de viaje**; el viajero confirma la salida en **kiosco aduanero**. Sistema de información **en marcha el 2026-04-01** | § 84 de la Ley del IVA |
| **Italia** | Validación simplificada desde el **2026-07-01**: un control por pasaporte valida **varias facturas a la vez** y el plazo del sello aduanero pasa de **4 a 6 meses** | **OTELLO 2.0** |
| **España** | Ya electrónico: documento de reintegro (DER/DIVA) validado en kioscos digitales o en la aduana | **DIVA** |
| **Alemania** | **Sigue con sello aduanero en papel** | — |
| **Irlanda** | El minorista **o el agente de reintegro** paga tras recibir prueba de exportación | *Retail Export Scheme* |

⚠️ **Las fechas de Países Bajos y Chequia aparecen de forma inconsistente entre fuentes** (una nota
de marzo de 2025 sitúa el cambio neerlandés «desde el inicio de 2026» y otra lo fija el
2026-01-01). Citar como «2026, fecha exacta a confirmar en la fuente nacional».

**Condiciones generales del modelo UE**, coincidentes entre fuentes: residente fuera de la UE, bienes
de uso personal, y **exportación dentro de los 3 meses siguientes al mes de compra**.

**Reino Unido:** abandonó este modelo de devolución en **2020** — ⚠️ *dato tomado de una fuente
brasileña secundaria, no verificado en fuente británica.*

**Oferta abierta medida en EMEA: CERO.** Las búsquedas de implementaciones de **OTELLO 2.0**,
**DIVA/DER** y del sistema checo del § 84 devolvieron **cero repositorios** en GitHub. Hay cuatro
obligaciones nacionales fechadas en 2026 y **ni una línea de código abierto** que las implemente.
Es el desajuste oferta/deber más limpio que ha medido este KB en la región.


#### Añadido 2026-12-03 (pasada 32) — el menor que cruza la frontera: la única región que digitalizó el control y dejó el consentimiento sin armonizar

**El hecho que ordena la región: no hay regla europea.** Según *Your Europe*, **no existen normas de
la UE sobre documentos de autorización parental**: **cada Estado miembro decide por su cuenta**, y
los países de tránsito, las aerolíneas y las navieras pueden añadir las suyas. Son **27 regímenes
sin armonizar** sobre un espacio de libre circulación. Es el contraste más fuerte del plano: **la UE
armonizó la lectura biométrica del niño y no armonizó el permiso para llevárselo.**

**Lo que sí está armonizado y es de 2026:** el **EES** quedó plenamente operativo el **10 de abril
de 2026**. Los menores de 12 años **están exentos de huella dactilar**, pero **se les toma imagen
facial y se registran los datos del pasaporte**; y **cada menor necesita su propio documento de
viaje** — un niño que sólo figure en el pasaporte de un progenitor **no puede registrarse**. El
**ETIAS** es un trámite distinto, **no lanzado**, esperado en **2027**. ⚠️ Las fuentes de EES son
blogs de viaje; la fecha del 10 de abril de 2026 proviene de una guía comercial y **no se confirmó
en páginas oficiales**.

**Sudáfrica, el régimen documental más exigente medido en esta pasada:** certificado de nacimiento
**no abreviado** que muestre a ambos progenitores —**no exigible si el pasaporte del menor ya
contiene los datos de ambos**— más **declaración jurada de consentimiento** del progenitor que no
viaja y copia de su documento. ⚠️ **Conflicto directo entre fuentes sobre la vigencia de la
declaración: una dice «no más de 3 meses» y otra «no más de 6 meses».** Para un menor no acompañado
se exige además **nombre, dirección y documento de quien lo recibe** en Sudáfrica. Citar la
ventana corta como supuesto prudente y verificar con Home Affairs.

**Oferta abierta de la región:** una sola pieza con licencia y es **un documento**, no un motor —
`resolvists/pfa_gl_minor_travel_authorization_letter`, plantilla LaTeX con **AGPL-3.0 en la raíz y
GPL-3.0 dentro de `en/`**, donde vive todo el contenido. Con dos copyleft contradictorios, se lee el
diseño y no se importa (Patrón 37).

**Oportunidad, y es la más clara de las cuatro regiones:** una **matriz de requisitos por Estado
miembro** mantenida con fecha. Al no haber regla europea, el coste de equivocarse recae en el
transportista y en la familia, y **nadie publica la matriz**. Es un activo de datos, no de
algoritmo, y la pasada 31 ya demostró en este KB que un repo con reglas fechadas, tests y fuentes
citadas funciona como **primario de segundo orden** (§175).

**Hueco declarado:** no se midió ningún Estado miembro en particular (España, Francia, Italia,
Polonia), ni Reino Unido, ni Turquía, ni Golfo. La afirmación «27 regímenes» descansa en la página
agregadora de *Your Europe*, **no en 27 lecturas**.

#### Añadido 2026-12-03 (pasada 33) — plano del certificado: la única región con DOS plazos ya VENCIDOS, y por eso la venta es de remediación, no de preparación

**EMEA es la región donde este plano ya pasó de «prepararse» a «estar en falta».** Cuatro deberes
fechados, dos de ellos con plazo **cumplido y vencido**:

| Jurisdicción | Deber | Fecha | Estado |
|---|---|---|---|
| **Turquía** | Enmienda (enero 2026, Gaceta Oficial) al régimen de licencias de apertura: los establecimientos de alojamiento deben **demostrar conformidad con el Reglamento de Protección contra Incendios de Edificios mediante un informe aprobado por el cuerpo de bomberos**, o enfrentar **suspensión y luego cierre** | **plazo 2026-05-31** | ⚠️ **VENCIDO.** No pude confirmar cómo se ejecutó |
| **UE (agua)** | **Directiva (UE) 2020/2184**, anexo I parte D: *Legionella* **< 1 000 UFC/l** en sistemas de distribución domiciliaria; los Estados miembros debían **comunicar los resultados de la evaluación de riesgo a la Comisión** | **plazo 2026-01-12** | ⚠️ **VENCIDO.** Hoteles dentro de *priority premises* |
| **Francia** | Hoteles = **ERP tipo O**. Desde **2026-07-01** los hoteles de **5.ª categoría** deben además verificar sus instalaciones **al menos cada 3 años**. El dictamen final sigue en la comisión de seguridad, un organismo de inspección acreditado o un técnico competente | **vigente desde 2026-07-01** | nuevo, en curso |
| **Rusia** | **Orden 525 del EMERCOM de 2026-07-14** introdujo una **lista de verificación oficial única** de inspección; el **Decreto 1479 de 2020-09-16** (Reglas del Régimen contra Incendios) **expira el 2026-12-31** | **expira en 28 días** | ⚠️ sucesor no identificado |

**Reino Unido, agua:** no hay intervalo legal. El deber nace de la HSWA y COSHH, con **ACOP L8** y
**HSG274** como código de práctica: evaluación por **persona competente** (el ACOP evita
deliberadamente prescribir titulación), **esquema escrito**, responsable designado, registros
—citados en ≥ 5 años— y revisión. ⚠️ **El intervalo de revisión está en disputa entre fuentes** (una:
«sin intervalo fijo, cuando deje de ser válida»; otra: «mínimo cada 2 años»). **No citar ninguno como
el correcto.**

**El driver político de la región tiene nombre y cifra.** El incendio del hotel de **Kartalkaya**
(enero 2025, **78 muertos**) produjo el reglamento turco. La investigación encontró lo que convierte
esto en un mercado: **los hoteles estaban clasificados como «bajo riesgo» y por eso no tenían
prioridad de inspección**; el hotel **no había sido inspeccionado desde 2021**; y los equipos de
inspección **carecían de especialistas en seguridad contra incendios, ingenieros civiles o
eléctricos**. ⚠️ **Las fuentes se contradicen**: el ministro declaró que el establecimiento pasó
inspecciones en 2021 **y 2024** sin observaciones. Una comisión parlamentaria publicó informe en
marzo de 2026 y **fue criticada**. También se cuestionó públicamente la certificación «Sustainable
Tourism Program» del hotel — es decir, **el sello existía y no midió el riesgo**.

**Oferta abierta de EMEA: es la región con más repos del plano y ninguno sirve.**
`Fantasm50/firecheck` (Rusia) es el único que modela **priorización por riesgo** de violaciones —y
dice «© 2026 Kirill Pak. All rights reserved.»—; `iaac-maai/structure_compliance_check` (España,
**Apache-2.0 canónico**, 11 357 B / normalizado `283ea6cc2997`) y `MariaLysiukq/ifc_checker` (**MIT**)
son permisivos y **no son de incendios**; `maicen/bim-guard` (ISO 19650, anexo nacional UK) y
`beachlifeindeathwill-byte/ifc-compliance-rag` **no tienen licencia**.

**Oportunidad, y es la más inmediata del plano en cualquier región:** dos plazos **ya vencidos** y uno
que **expira en 28 días**. Eso no es una venta de preparación, es una de **remediación con fecha en la
mano**: inventario de propiedades turcas sin informe aprobado, y de sistemas de agua sin evaluación
documentada bajo la Directiva. El argumento es el plazo, no la eficiencia (ver Patrón 40).

⚠️ **Límite de fuente, declarado:** **eur-lex.europa.eu no resuelve desde esta sesión** (sin DNS,
403 en el túnel CONNECT). La Directiva 2020/2184 se cita **vía resúmenes que citan EUR-Lex**, no
leída en primario. El reglamento turco y el ERP tipo O francés vienen de prensa y de una guía
comercial francesa. La orden rusa se conoce **por el README de un repositorio**.


#### Añadido 2026-12-03 (34.ª pasada) — plano de la propina: un remedio computable sin formato, y un umbral de nómina

**Reino Unido — la región con el remedio más caro y sin ningún artefacto que lo canalice.** La norma
es la **Employment (Allocation of Tips) Act 2023** —⚠️ **ése es su nombre formal; mucha fuente la cita
como «Act 2024» por su entrada en vigor, y no conviene citar el 2024 como título oficial**— vigente
desde el **2024-10-01**, junto con el **Código de Práctica estatutario** de la misma fecha. Obliga a
reparto íntegro y justo, **política escrita** y **registros**. Lo que la vuelve interesante
comercialmente es el remedio: el trabajador acude al *Employment Tribunal* con **12 meses** de plazo
—frente a los 3 meses habituales— y el tribunal puede **ordenar revisar la asignación** y conceder
**hasta 5 000 £ por trabajador**. Se informa que la supervisión pasó a la **Fair Work Agency**, que
arrancó en **abril de 2026**, sin cambiar el fondo de la ley.

⚠️ **Estado del Código revisado: DISPUTADO, y así hay que venderlo.** Hay un borrador de Código
revisado fechado en **agosto de 2026** que, una vez en vigor, sustituiría al original conforme al
art. 27Q de la *Employment Rights Act 1996*. Una fuente sostiene que el **Department for Business and
Trade retiró el borrador a finales de julio** sin explicación pública; otra, que entraría en vigor en
**octubre de 2026** sujeto a aprobación parlamentaria. **Son incompatibles y no lo pude resolver:**
`assets.publishing.service.gov.uk` **no resuelve DNS desde esta sesión**, igual que
`eur-lex.europa.eu`, así que **ni el Código ni el *factsheet* se leyeron en forma primaria**.
Decirlo así ante un cliente es la postura correcta: «hay 5 000 £ por trabajador y 12 meses de plazo,
y el Código aplicable está en revisión de estado incierto».

**Francia — el deber como umbral aritmético sobre la nómina.** La **loi de finances pour 2026 = loi
n.º 2026-103 du 19 février 2026, art. 5** prorrogó **tres años**, hasta el **2028-12-31**, la
exoneración de impuesto sobre la renta y de cotizaciones sociales de los pourboires, cuando iba a
expirar a fines de 2025. Dos condiciones, y las dos son computables: **sólo** empleados cuya
remuneración mensual quede por debajo de **1,6 SMIC, que para 2026 son 2 916,85 € brutos** (sin
contar los pourboires), y **el pago tiene que ser voluntario** — un «service» añadido automáticamente
a la cuenta **no es un pourboire exonerado** y cotiza. Se implementa en nómina y en la **DSN**.
⚠️ **Trampa de fuente fechada, verificada:** hay análisis todavía en circulación que anuncian **el
fin del régimen el 2026-01-01**; quedaron superados por la prórroga. Comprobar la fecha de cada
fuente antes de citarla.

**Alemania — el test binario sin artefacto.** El **§ 3 Nr. 51 EStG** exime el Trinkgeld voluntario
**sin tope de importe**, y sin cotizaciones. Pero si existe **derecho** a ese pago —por ejemplo
porque figura en la carta o en el cartel de precios— es **íntegramente imponible y cotizable**, y un
*service charge* obligatorio **no es Trinkgeld**. El **BFH** resolvió que la propina ingresada en el
tronc es imponible. ⚠️ **Las fuentes discrepan abiertamente sobre los pools repartidos por el
empleador** (unas los tratan como exentos si el dinero viene íntegro del cliente, otras avisan de que
el reparto patronal pone en riesgo la exención): **publicar la discrepancia, no un criterio**. Y el
umbral de Minijob apareció como **538 €** en una fuente y **603 €** en otra: **no lo cito**.

**Capa de IA de la región, para contexto de encargo:** las obligaciones de transparencia del
**Reglamento de IA (art. 50)** se aplican desde el **2026-08-02** —hay que avisar al huésped de que
interactúa con un sistema de IA y etiquetar el contenido generado—; se informa de un diferimiento de
las obligaciones de alto riesgo a **diciembre de 2027 y agosto de 2028** vía «Digital Omnibus»,
**que no pude confirmar en fuente oficial**. El **EES** entró en servicio en **abril de 2026** y
ETIAS añade el cribado previo.

**Oportunidad EMEA:** es la única región donde **la obligación es documental** (política escrita +
registros) y el remedio está **cuantificado por trabajador**. Eso convierte el entregable en un
**generador de política y de expediente defendible**, no en una calculadora — y hoy, medido, **no
existe un solo repositorio que produzca la política británica**. El término `tronc`, sobre el que se
asienta todo el régimen, devuelve **12 de 12 resultados sin relación** en GitHub.

#### Añadido 2026-12-03 (pasada 35) — plano del viajero fallecido: la región con el formulario publicado desde 1973 y cero software

**La cifra que ordena la región: 53 años.** El *laissez-passer* para cadáver del **Acuerdo de
Estrasburgo (26.X.1973, ETS 080)** tiene **modelo de formulario publicado en el anexo del tratado**
—identidad, datos de nacimiento, causa de muerte (en inglés, francés **o código numérico de la
OMS**), ruta de traslado, y el texto de los **arts. 3 y 5 al reverso**— y su art. **4** prohíbe a
los Estados de destino y tránsito exigir documentos adicionales. **Medición: `laissez-passer corpse`
→ 0 repos; `Strasbourg agreement corpses` → 0 repos.** Un formato público durante 53 años que no
produjo una sola implementación abierta.

| País / nivel | Obligación medida | Plazo | ⚠️ |
|---|---|---|---|
| **UE** | **no hay procedimiento uniforme**: se propuso y **no se adoptó**; «Your Europe» indica que **cada país aplica sus propias reglas** | — | registros del PE citados dicen que el Convenio de 1973 **«no ha resuelto el problema»** |
| **Reino Unido** | **Form 104** (notificación de intención de retirar un cuerpo de Inglaterra y Gales) + **autorización firmada del coroner** antes de volar; cenizas **exentas** | **4 días**, acortable por el coroner | las fuentes discrepan entre «4 días hábiles» y «4 días claros» |
| **Alemania** | para traslados **hacia** Alemania se aplica el **Acuerdo de Berlín de 1937**, no el de 1973 | — | fuente: página gubernamental flamenca citada; **no verificado en texto primario** |
| **España** | parte del Acuerdo de **1973** | — | ídem |
| **Polonia** | permiso del **inspector sanitario de distrito**; certificado de traslado emitido por el **cónsul** al amparo del **art. 14 de la ley de cementerios de 1959** | **3 días** para emitir el permiso | un permiso adicional del *starosta* aparece en una fuente y **no pudo confirmarse** |
| **Países Bajos** | si el país no ratificó el Convenio, se exige **certificado de la autoridad competente** nombrando al fallecido y el destino | — | define la **rama residual** del resolvedor de corredores |

**Oportunidad:** la **Receta 108** (resolvedor corredor → instrumento aplicable). El art. 4 es una
**defensa jurídica que hoy nadie puede invocar en el mostrador** porque nadie sabe si el corredor
está bajo el régimen de 1973. **El troceado no se está armonizando** —la propuesta uniforme fracasó—
así que **el estado fragmentado es estable y por eso el resolvedor es vendible**, no un parche
transitorio. ⚠️ **La tabla de ratificaciones vive en `coe.int`, que esta sesión no resuelve:
hay que cargarla manualmente una vez y fecharla.**

**Contexto AI de la región:** Marriott Bonvoy (22 000+ adultos, 11 mercados) reporta que **más de la
mitad** de los viajeros EMEA ya usó IA para planificar; las *startups* de AI en viajes en Europa
levantaron **USD 158 M** en los tres primeros trimestres de 2026, **>20 %** del capital de riesgo
europeo revelado del año. Barreras citadas por hoteleros: privacidad/seguridad **46 %**, coste
**42 %**, integración con sistemas heredados **40 %**. ⚠️ Encuestas de proveedor; verificar
metodología antes de citar.

#### Añadido 2026-12-03 (pasada 36) — el plano de la sustracción internacional de menores

**Es la única región con un plazo normativo más exigente que el propio Convenio, y es la región
donde está el artefacto estatal sin licencia.**

| Instrumento | Contenido medido | Consecuencia |
|---|---|---|
| **Reglamento (UE) 2019/1111** («Bruselas II ter») | **Seis semanas en primera instancia Y seis semanas en cada instancia de apelación**; aplicable a procedimientos iniciados desde el **1 de agosto de 2022**; **todos los Estados miembros salvo Dinamarca**; mantiene y complementa el mecanismo de restitución de 1980 | El reloj es **por instancia**, no por caso: un producto que modele un solo plazo está mal |
| Audiencia del menor | El Reglamento da al niño **oportunidad de expresar su opinión** en casos de sustracción | Entidad obligatoria en el modelo de datos |
| Mediación | **Fomentada** por el Reglamento, no obligatoria | Rama opcional del flujo |
| Guía práctica de la Comisión | Fechada **2022**; explica el cómputo de las seis semanas y que puede requerirse explicación de los retrasos | Única fuente procedimental legible |
| Reino Unido post-Brexit | Fuentes de práctica señalan que **el plazo de seis semanas del Reglamento se perdió para los casos RU-UE**; los casos intra-UE no se ven afectados | Un corredor RU-UE **no** tiene el plazo reforzado: no venderlo como si lo tuviera |
| Autoridad Central (Inglaterra y Gales) | **ICACU** | No tiene sistema publicado |
| Designados incumplidores por EE. UU. (2026) | **Polonia y Serbia** | Dos cuentas de remediación en la región |

**El activo técnico de la región es, a la vez, el hallazgo del plano:**
`ministryofjustice/Tipstaff` (https://github.com/ministryofjustice/Tipstaff) — del Ministerio de
Justicia del Reino Unido, **551 archivos, mantenido (commit 2026-11-13), y sin una sola línea de
licencia**. Modela la ejecución (`abduction` 78, `warrant` 73, `collection` 94, `Passport` 16,
`port alert` 2) y **no modela el tratado** (`Hague` 0, `six week` 0, `central authority` 0,
`ICACU` 0). Su README precisa que el sistema «*is only accessible within the DOM1 domain*».
=> **Acción concreta y de coste casi nulo: pedir la licencia** (ver Receta 113, punto 4).

**Sustracción de Estado, fuera del mecanismo del Convenio:**
`texty/missing-children-ai-search` (https://github.com/texty/missing-children-ai-search, sin
licencia, 1*, 2025-12-09) usa reconocimiento facial para identificar **menores ucranianos
trasladados a Rusia**. No es un caso de Convenio —no hay Autoridad Central cooperante— y conviene
no mezclarlo con el plano civil: es la frontera donde el instrumento de 1980 deja de aplicarse.

**La capa con dinero sí tiene sistema:** **iSupport** (Convenio de La Haya de 2007, alimentos),
**EUPL**, con **e-CODEX** como mensajería segura, cofinanciado por el **Programa de Justicia Civil
de la UE**, migrado a **MySQL** en 2018. ⚠️ No está en ninguna forja pública y `code.europa.eu` no
resuelve desde esta sesión: **declarado abierto y, en la práctica, no descubrible**.


#### Añadido 2026-12-03 (pasada 37) — plano del teleférico: la región que tiene la norma y no tiene el código

**EMEA es el único régimen del mundo que nombra el artefacto obligatorio de este plano — y produjo
cero repositorios.**

**El instrumento:** el **Reglamento (UE) 2016/424**, de 9 de marzo de 2016, sobre instalaciones de
transporte por cable, que **deroga la Directiva 2000/9/CE**. Lo que obliga, según los resúmenes
consultados:

- La **persona responsable de la instalación**, determinada por cada Estado miembro conforme a su
  derecho nacional, debe **realizar o encargar un análisis de seguridad** de la instalación
  proyectada, que cubra todos los aspectos de seguridad y los factores externos, incluidos los
  dispositivos de seguridad y sus efectos, considerando **todos los modos de operación previstos** y
  siguiendo un **método reconocido o establecido** (art. 8).
- El resultado se vuelca en un **informe de seguridad** separado, y los Estados miembros deben
  garantizar que una instalación **sólo siga en servicio si cumple las condiciones de ese informe**.
- Los **organismos notificados** evalúan la conformidad de **subsistemas y componentes de seguridad**
  (examen UE de tipo, certificados) y deben redactar un **informe de evaluación** que, ⚠️ **sólo se
  divulga, total o parcialmente, con el acuerdo del fabricante.**

**★★★ ÉSA ES LA CAUSA MEDIDA DE QUE NO HAYA CÓDIGO: el artefacto es obligatorio y confidencial por el
propio instrumento.** No hay registro público de informes de seguridad, de modo que **no hay corpus
que envolver ni sobre el que entrenar**. Ver sección 234 de `intel/trends.md`: es el refinamiento de
la predicción que dejó retail.

⚠️ **Y una afirmación que circula y NO se pudo confirmar:** un sitio comercial de cumplimiento
sostiene que **el informe de seguridad es revisado por el organismo notificado o por la autoridad
designada**. **Eso no se pudo verificar contra el texto del Reglamento** y las disposiciones sobre
organismos notificados que sí se localizaron se refieren a subsistemas y componentes, no al informe.
**No venderlo como requisito**; comprobarlo ante la autoridad nacional competente.

**Las normas armonizadas, y el quinto portón:** la conformidad con los requisitos esenciales **se
presume** contra normas armonizadas cuyas referencias publica el DOUE — **Decisión de Ejecución (UE)
2024/354, de 19 de enero de 2024** — pero cuyo **texto se vende** (serie **EN 1908**, **EN
12927:2019** sobre cables, **EN 17064:2018** sobre seguridad contra incendios). Y la presunción es
**parcial**: las referencias de las **filas 1, 6, 8 y 16** del anexo se publican **con restricción**.
=> **la especificación obligatoria de pago** (sección 235).

**Lo que se está reescribiendo, y conecta con LATAM:** tras una petición de normalización de la
Comisión a CEN de **2023** para revisar las normas existentes y terminar las borradores, se trabaja
en actualizar la serie **EN 1908 / EN 12927** y en **cubrir tipos de instalación más nuevos:
transporte urbano por cable y teleférico combinado con ferrocarril**. Se localizaron **borradores de
revisión de EN 1908 fechados 2026-02-27 y 2026-09-07** (⚠️ estado no confirmado). Una guía secundaria
(revisada en mayo de 2026) sostiene que **el Reglamento no ha sufrido modificación estructural desde
2016**. Existe un **texto consolidado en EUR-Lex fechado 2026-05-29** ⚠️ **no leído**.

**★ EUROPA ESTÁ NORMALIZANDO EN 2026 LO QUE AMÉRICA LATINA OPERA DESDE 2004.** Ése es el dato que
hay que llevar a una conversación de EMEA sobre cable urbano.

**El caso que define el riesgo del plano — Stresa-Mottarone (2021, 14 muertos):** la investigación se
centró en la **decisión de desactivar el sistema de frenado de emergencia**; el freno hidráulico de
seguridad habría detenido la cabina desbocada y **la instalación operaba ilegalmente con el freno
inhabilitado** porque se bloqueaba. Los fiscales declararon además que **los controles mensuales de
los cables no se hicieron y que el 68 % estaba dañado**. En 2023 la fiscalía de Verbania cerró la
investigación y notificó a **ocho personas** —entre ellas el titular de la empresa, el director
técnico y el jefe de servicio— **más dos empresas**. En 2021 una jueza había situado la mayor
responsabilidad en el **técnico de servicio**, sin pruebas suficientes de que el propietario y el
jefe de mantenimiento lo supieran de antemano.

⚠️ **HUECO DECLARADO: no se encontró sentencia de 2026 en fuentes en inglés.** La cobertura localizada
**termina en 2023**. Hay que buscar en italiano («*Mottarone processo sentenza*») y en la cobertura
del tribunal de Verbania **antes de citar un resultado**.

**La capa de IA desplegada del mundo está aquí:** telesillas operados por IA en **ocho ubicaciones de
Suiza y Austria**, con cámaras en la estación de desembarque que evalúan **muchas veces por segundo**
y disparan ralentizaciones o paradas de emergencia; **Zermatt Bergbahnen** como adoptante temprano en
operación **no atendida** (abstract de OITAF). Vendor: **Mantis Ropeway Technologies**, que declara
que **aumenta la seguridad en el embarque pero no puede automatizar completamente el telesilla** —
cítese textual, fija el techo honesto.

**Contexto general de la región (no específico del plano):** el Reglamento de IA de la UE es la
restricción transversal; el informe EMEA *Ticket to Travel* de Marriott Bonvoy (≈22.000 adultos, 11
mercados) sitúa en **más de la mitad** los viajeros EMEA que ya han usado IA para planificar, y entre
hoteleros los frenos son **privacidad y seguridad del dato 46 %**, **coste 42 %** e **integración con
sistemas heredados 40 %**. Las *startups* europeas de IA en viajes levantaron **158 M USD en los tres
primeros trimestres de 2026**, más del 20 % de la financiación de riesgo europea revelada del año.
⚠️ Cifras de encuesta patrocinada y prensa sectorial: verificar antes de citar a cliente.

#### Añadido 2026-12-04 (pasada 38) — el cupo de peregrinación asignado por el Estado

**EMEA contiene al EMISOR ÚNICO del artefacto, y eso hace a la región estructuralmente distinta de
todas las demás de este plano: Arabia Saudí no es un mercado del plano, es el plano.**

**El artefacto y su canal único.** El permiso de Hajj se emite **sólo** por canales oficiales saudíes
y se materializa dentro de las apps **Nusuk** o **Tawakkalna**. Dos portales, dos poblaciones:
- **Peregrino internacional** → `hajj.nusuk.sa` (**Nusuk Hajj**), descrito como el portal usado
  **sólo** por peregrinos internacionales de **126+ países** para registrarse y contratar paquetes
  aprobados. La reserva **no existe hasta el pago**, y el registro es por **orden de llegada
  (first-come, first-served)**: *registrarse no significa ser aceptado*.
- **Peregrino doméstico** (ciudadanos y residentes saudíes) → plataforma **Nusuk Masar**, con
  autenticación por **Nafath** (la identidad digital nacional saudí).

**El dato operativo más duro del plano, y el que revela el modelo de negocio del emisor: el rechazo
se cobra.** Se reporta una **tasa de servicio electrónico de SAR 67,85 por peregrino que se descuenta
cuando el Ministerio del Interior RECHAZA el permiso**. Es decir: **el solicitante paga por la
denegación.** Para un operador que tramita miles de expedientes, el coste del rechazo es una línea
de P&L, y **eso convierte la validación previa en un entregable con retorno calculable** — el único
caso de este plano donde el valor de un software se puede expresar en una moneda concreta sin
suponer nada. (Ver `compose/patterns.md`, Receta 117.)

**Cierre de temporada 1447 AH medido:** Arabia Saudí dio por concluida la temporada **Hajj 2026** tras
**más de 1,7 millones de peregrinos** completando el Tawaf de Despedida, y el Ministerio de Hajj y
Umrah instó a las **oficinas nacionales de Hajj** a iniciar **anticipadamente los procedimientos
organizativos y contractuales** de la temporada siguiente. **Ese «anticipadamente» es la ventana
comercial del plano: el ciclo de contratación entre el emisor y las oficinas nacionales se abre
inmediatamente después del cierre, no meses después.** Fechas de la temporada: Día de Arafah
reportado el **26-may-2026** y Eid al-Adha el **27-may-2026** ⚠️ **otra fuente da 5 y 6 de junio; las
fuentes discrepan y son blogs comerciales — VERIFICAR CONTRA FUENTE SAUDÍ OFICIAL ANTES DE CITAR.**

**La capa de IA del plano está desplegada AQUÍ, es estatal y es propietaria.** Se reportan sistemas
de IA que siguen **densidad de multitud en Mina, Arafat y Muzdalifah en tiempo real**, tecnología
**wearable** distribuida a peregrinos para localizarlos y enviarles alertas, **drones** y
**reconocimiento facial** para control de acceso, drones para abastecer las **127 clínicas**
repartidas entre Makkah, Mina y Arafat, y datos instantáneos de estrés térmico del centro nacional
de meteorología hacia las agencias de salud y logística. ⚠️ **ADVERTENCIA DE EVIDENCIA, Y ES SERIA:
casi todas estas fuentes son explicativos PRE-temporada o reescrituras de anuncios de gobierno. NO se
localizó ni un solo reporte POST-temporada con resultados medidos, ni cifras de fallecidos por calor
de 2026. Son PLANES ANUNCIADOS, no resultados verificados, y así hay que presentarlos.**

⚠️ **Huecos declarados de EMEA, y el primero es grande:** **Turquía no se localizó** — la Diyanet
(Presidencia de Asuntos Religiosos) opera el esquema turco por sorteo y es uno de los cupos más
grandes del mundo, pero **no se encontró material de 2026 en esta pasada: HUECO, no ausencia**.
Tampoco se localizó el reparto de cupo de ningún Estado miembro de la UE, ni de Reino Unido, Egipto,
Nigeria ni Marruecos. **No se leyó ninguna fuente primaria saudí** (ni `haj.gov.sa` ni
`hajj.nusuk.sa` se consultaron directamente): todo el material de esta región procede de prensa y de
blogs de agencias. **Duodécima pasada consecutiva de la flota sin texto regulatorio primario.**

#### Añadido 2026-12-04 (pasada 39) — el traslado del paciente vivo: LA REGIÓN QUE EXCLUYE LA REPATRIACIÓN DEL SISTEMA PÚBLICO, Y POR ESO NO TIENE OFERTA ABIERTA

**El dato que explica la región entera, y es una exclusión, no un mandato:** en la UE **la
repatriación está estructuralmente FUERA del sistema público.** La **TSE/EHIC** cubre la asistencia
necesaria durante una estancia temporal **pero no cubre rescate ni repatriación** y no es sustituto
de un seguro de viaje; la vía **S2** (tratamiento programado con autorización previa) **nunca cubre
costes de repatriación**, ni viaje ni alojamiento, y además **no cubre tratamiento programado bajo
EHIC**. ★ **Consecuencia: no hay parte pública obligada, luego no hay artefacto obligatorio, luego no
hay oferta abierta. La ausencia es la respuesta correcta de mercado, no un retraso** — el mismo
encuadre que media 73 midió en LATAM, aquí aplicado a EMEA.

**Lo que SÍ hay en EMEA, y es el mejor artefacto de la pasada — pero del lado TRIPULACIÓN:**
`dr-aw-med/aeromedical-fhir-site`, un **IG FHIR R4 para EASA Part-MED / Part-ATCO.MED** con 24
perfiles, 7.140 ficheros, 26 MB, **CC0-1.0 declarada dentro del payload** (modo 42.º), **creado el
2026-12-01 y publicado el 2026-12-02**, `status: draft`, editor **Medcore SAS** (empresa privada, **no**
EASA), **0 estrellas, 0 forks**. **Es la prueba viva de §250: donde el regulador nombra el artefacto,
aparece esquema abierto en días; donde el formulario lo publica cada obligado (el MEDIF), no aparece
nada en años.**

**Portón de la región: CERTIFICACIÓN.** **EURAMI** (alemana) exige, en sus estándares de ala fija
v6.0, **≥25 misiones completadas en 12 meses** para solicitar acreditación (y **≥15 de larga
distancia** para el endoso correspondiente), **100% de cumplimiento de los estándares «must-have»** y
**≥90% en cada una de las cinco categorías**, con validez de **tres años**. **No se abre con
software: es capacidad operativa acreditada.** Lo que el software puede hacer es **producir la
evidencia de las 25 misiones y del 90% por categoría** — ése es el producto vendible, y es el mismo
patrón de «expediente defendible» que esta KB ya identificó en los planos 33 y 35.

**Huecos EMEA declarados:** no se leyó ningún texto primario (`eur-lex.europa.eu` **inalcanzable
desde esta red**); el estudio del Parlamento Europeo de 2026 sobre derechos del paciente
transfronterizo **se localizó y NO se leyó — lectura obligada de la próxima pasada que toque el
plano**; no se buscó normativa nacional de transporte sanitario de **ningún** Estado miembro; Oriente
Medio y África **no alcanzados** (y hay operadores acreditados relevantes allí).


#### Añadido 2026-12-05 (pasada 40) — el turismo médico electivo: ★ LA REGIÓN QUE CONSTRUYÓ EL CANAL, LO PUBLICÓ EN MIT, Y LO COSIÓ A UNA CLAVE QUE EL TURISTA MÉDICO NO TIENE

**El hallazgo regional, y es de bytes clonados:** EMEA es la única región con **infraestructura
clínica transfronteriza pública, operativa y con licencia PERMISIVA** — y **el turista médico electivo
es exactamente el paciente que no puede atravesarla.**

| quién | artefacto | licencia leída |
|---|---|---|
| **Sundhedsdatastyrelsen** (autoridad sanitaria danesa) | [`Sundhedsdatastyrelsen/ehdsi`](https://github.com/Sundhedsdatastyrelsen/ehdsi) — su nodo **NCPeH** completo de **MyHealth@EU**; **CLONADO, 1.118 ficheros**, con `ncp_a`/`ncp_b`, ATNA, TSAM, SMP y `national-connector` | **MIT**, 1.078 B, sha `f45505567941` |
| **gematik** (agencia alemana de salud digital) | [`gematik/NCPeH-Simulation-API`](https://github.com/gematik/NCPeH-Simulation-API) | **Apache-2.0**, 11.357 B, sha `c71d239df917` |
| **gematik** | [`gematik/api-ncpeh`](https://github.com/gematik/api-ncpeh) — la especificación de la API | ⚠️ **EUPL-1.2 (recíproca)**, 13.828 B, sha `44905a5dff88` |
| **Comisión Europea** | **OpenNCP** en `code.europa.eu/ehdsi/ehealth` y `/openatna`, Maven `groupId eu.europa.ec.sante`, proyecto **347** | ⚠️ **NO MEDIDA: la forja devuelve 000 en esta sesión.** Existencia y coordenadas probadas desde los ficheros de construcción del clon danés |

★ **Y la medición que cierra el caso:** sobre esos 1.118 ficheros, `entitlement` **0**, `payment`
**0**, `self-pay` **0**, `tourist` **0**, y **`cpr` en 285 ficheros**. **El canal identifica al paciente
por el número de registro civil nacional. Quien paga de su bolsillo no tiene esa clave y no ejerce un
derecho: compra.** No hay puerta cerrada; **no hay puerta** (§255, Patrón 54).

**LAS DOS VÍAS, Y NO SON INTERCAMBIABLES — ES EL ERROR DE PROPUESTA MÁS CARO DE ESTA REGIÓN**
(todo de fuente secundaria oficial: páginas de la Comisión, *Your Europe*, y el briefing del
Parlamento Europeo **ECTI_BRI(2026)790558**):

- **Vía S2** (coordinación de seguridad social, Reglamento 883/2004): el paciente recibe el tratamiento
  **DENTRO del sistema público** del país de destino. **Autorización previa obligatoria**, y debe
  concederse cuando el paciente tiene derecho a la prestación y **no puede recibirla en su país en un
  plazo médicamente justificable**.
- **Vía Directiva 2011/24/UE**: el paciente paga y pide **reembolso**, **con tope en lo que su propio
  sistema pagaría** por la prestación equivalente y **nunca por encima del coste real**. La
  autorización previa es la **excepción** (pernocta, equipo altamente especializado y costoso, o
  riesgo particular).
- ★ **El briefing del PE de 2026 señala que la Directiva NO DISTINGUE entre tratamiento programado y no
  programado, y que eso deja un posible hueco de cobertura** — y recomienda que la autorización previa
  se aplique de forma restrictiva. **Es un hueco RECONOCIDO POR EL LEGISLADOR, no una queja de sector.**
- **Y el dato que fija la frontera con la pasada 39: la S2 NUNCA cubre repatriación.**

**CENSO DE CÓDIGO DEL LADO DEL DEBER, y es CERO:** `portable document S2` **0 repos**,
`S2 form healthcare` **0**, `prior authorisation healthcare` **3**, `cross-border healthcare` **24**.
**El artefacto se entrega a una PERSONA, y donde el destinatario es humano no hay dos parsers que
deban coincidir. La oferta sigue al destinatario (§257).**
⚠️ **Y `S2` es incensable por nombre: 10.629 apariciones de `s2` contra 16 de `S2` desnudo. Búsquese
por su reglamento, nunca por su código.**

**TURQUÍA — el mayor mercado de la región y el de peor evidencia.** El **certificado de autorización
de turismo sanitario internacional** del Ministerio de Sanidad pasaría de permiso estático a
**licencia dinámica**, con criterios endurecidos, más obligaciones financieras y auditorías más
frecuentes, y sería **reemplazado por la acreditación SAS emitida por TÜSKA hacia 2026-12-31**.
🔴 **UNA SOLA FUENTE SECUNDARIA (una consultoría). NO CONFIRMADO contra publicación del Ministerio. NO
SE PROMETE EN UNA PROPUESTA; se nombra como riesgo de calendario y se verifica antes de cotizar.**
Recuentos de hospitales JCI en Turquía: entre **35+** y **42** según la fuente — **inconsistentes.**

**Oportunidad:** **el adaptador que falta** (Patrón 54). El canal es MIT y su arquitectura —NCP-A /
NCP-B, auditoría ATNA, sincronización de terminología— es un plano gratis. **Globant puede replicar
esa FORMA en un canal privado que use los MISMOS perfiles (IPS, CC0) y por tanto sea interoperable el
día que la vía privada se admita.** Segunda: **el registro de requisitos de autorización del
facilitador** (Receta 126), facturable como retainer **porque Turquía está en transición ahora mismo**.

⚠️ **Y UN AVISO DE LICENCIA QUE ES ESPECÍFICO DE ESTA REGIÓN: gematik regala el simulador en
Apache-2.0 y protege la especificación de la API en EUPL-1.2. Se puede derivar del simulador; NO de la
especificación sin heredar reciprocidad. Léase artefacto por artefacto, nunca organización por
organización.**

#### Añadido 2026-12-05 (pasada 41) — EMEA · el cupo de visitante: LA REGIÓN CON LA NORMA DE AI, LA PRESIÓN DE AFORO Y CERO CÓDIGO DE SITIO

**EMEA tiene el marco regulatorio más denso del mundo para la capa AI y prácticamente nada publicado
para la capa de cupo.** Es la región donde el plano se vende como gobernanza, no como herramienta.

**La norma:**
- **Reglamento (UE) 2024/1689 (Ley de AI)** exige **transparencia, evaluación de riesgo y supervisión
  humana**, y aplica a cualquiera que opere en la región. En un sistema que **reparte un bien escaso entre
  personas**, eso es directamente pertinente: un sorteo o una cola priorizada es una decisión automatizada
  sobre personas.
- **Reglamento (UE) 2024/1028** sobre plataformas de alquiler de corta duración, **con efecto en mayo de
  2026**: es la pieza de datos de alojamiento que acompaña a la presión de aforo.
- El material de la **senda de transición turística de la UE** sitúa explícitamente la AI como
  herramienta frente al **exceso de turismo**, y a la vez abre las preguntas de **gobernanza de datos**.

**La demanda, medida por encuesta (y se dice que es encuesta):** **EY** informa de que **más del 80 % de
los viajeros** declaran que el exceso de turismo influye en sus decisiones, y la respuesta más común es
**desplazar el viaje a temporada baja** — es decir, **el propio mercado está pidiendo gestión de aforo.**
**Marriott (EMEA)** sitúa en **la mitad** los viajeros que ya usan AI para planificar, **frente al 26 %
de hace dos años.**

**El mercado de la capa AI, y aquí sí hay cifra:** las startups europeas de AI en viajes levantaron
**USD 158 M en los tres primeros trimestres de 2026**, **más del 20 % de toda la financiación de riesgo
europea divulgada del año** en el sector. **Booking Holdings** supera el **70 % de cuota OTA** en Europa y
está **designada gatekeeper**.

⚠️ **LA OFERTA DE SITIO ES ESENCIALMENTE CERO, Y LO MEDÍ SITIO POR SITIO:** `Pompeii tickets` **2 / 1**,
`Acropolis tickets` **1 / 0**, `Sagrada Familia tickets` **7 / 0**, `entradas Alhambra` **2 / 0**,
`Alhambra entradas` **2 / 0**. **Ni un repo con tracción para los sitios de aforo más tensionados del
mundo.** ⚠️ **Y un límite propio declarado: NO lancé consultas en alemán, francés, italiano ni griego.
Los ceros de EMEA son ceros de consulta en inglés y español. Más débiles que los de NA.**

★ **EL HALLAZGO QUE CAMBIA EL PITCH EN ESTA REGIÓN:** la Ley de AI convierte el reparto automatizado de
un cupo en **un sistema que debe poder explicarse**. Y lo que el mercado abierto ofrece para ese reparto
es **nada**, mientras el estate que sí existe (165 repos en NA) está construido **para ganarle a la cola**.
⇒ **En EMEA no se vende «un sistema de reservas». Se vende EL EXPEDIENTE DEFENDIBLE DEL REPARTO: la
regla, la trazabilidad, la supervisión humana y la prueba de que el sorteo fue el sorteo.** Es la
transposición a este plano de la línea que esta KB ya ha escrito en otros: **se vende el registro
defendible.**

**Oportunidad EMEA:** (1) expediente de conformidad de la asignación bajo 2024/1689 para sitios y
ciudades; (2) gestión de aforo con desplazamiento a temporada baja, que es lo que el 80 % de los viajeros
pide; (3) la capa de datos de 2024/1028 con efecto mayo 2026; (4) **unidad de facturación: sitio ×
temporada × expediente de conformidad**, con renovación anual.


#### Añadido 2026-12-06 (pasada 42) — EMEA · el objeto perdido en custodia: ★ LA REGIÓN CON LA NORMA MÁS VIEJA Y MÁS CLARA DEL MUNDO, Y SU ÚNICO SISTEMA ABIERTO NO LA CITA NI UNA VEZ

**El hecho que ordena la región: aquí el deber está escrito en el Código Civil desde el siglo XIX y
NADIE lo ha programado.** Medido, fuente nombrada: **§ 978 BGB** obliga a quien halla algo en los locales
o vehículos de una autoridad o de una empresa de transporte a **entregarlo sin demora**, y excluye
expresamente el régimen general de hallazgo (§§ 965–967, 969–977); el premio es **la mitad del usual y
sólo desde 50 €**, se excluye si el hallador es empleado del operador, y **caduca a los 3 años**
(§ 978(2)-(3)); la **subasta** vive en el **§ 979**; y la **§ 13 BefBedV** repite el deber de entrega
inmediata al personal. En el Reino Unido, **TfL** opera bajo la **London Transport Act 1982** y la
**London Cab Order 1934**: **3 meses** y luego **el objeto pasa a ser propiedad de TfL**, con tasa
administrativa (reportada entre **£4 y £20**) y **un recargo extra en los objetos de taxi que va al
conductor como premio**.

★★ **Y aquí está el hallazgo de la región, y es una medición, no una impresión:
`krll-dev/wieder-da` (MIT, 1.066 B crudo / `3ff65f8990b5`) es el ÚNICO sistema abierto del lado del
operador europeo — y `§ 978` y `978 BGB` dan CERO ficheros en todo su árbol.** En cambio **sí** trae una
página DSGVO completa citando **Art. 6(1)(b)(c)(f), 15, 16, 17 y 28** y los «gesetzliche
Aufbewahrungsfristen». ⇒ **El sistema europeo sabe de protección de datos y no sabe de derecho de
hallazgo.** Su propio README dice el problema del sector mejor que cualquier analista: *«Die Verwaltung
von Fundsachen erfolgt bei vielen Verkehrsunternehmen noch mit **Excel-Listen oder handschriftlichen
Aufzeichnungen**»*. ⚠️ Último push **2026-06-23**: hay que adoptarlo, no esperarlo.

**El resto de la oferta europea es el enunciado escolar de §277:** `Fundbüro` **7** / `Fundbuero` **46**
(la transliteración es otro término de índice, §279) y los 0 ★ son `fundbuero1`, `fundbuero2`,
`Fundbueroyolo`; de los 16 repos de `Fundsachen`, **nueve son del mismo autor**. `"objets trouvés"` **19**.
`Fundsachen Versteigerung` **0**. `tfl/lost-property` **muerto** como control negativo.

**La oportunidad, y es la más nítida de las cuatro regiones:** **cerrar la mitad que falta.** Europa tiene
el deber de hallazgo codificado y exigible, el RGPD encima del mismo objeto, y **un esqueleto MIT que
sólo conoce una de las dos mitades**. Es la **Receta 133** y es pequeña. **Contexto regulatorio que lo
acelera:** las obligaciones de transparencia de AI de la UE **son exigibles desde agosto de 2026** y
aplican a toda empresa que venda en Europa, con el Reino Unido en una vía más liviana; **Booking
Holdings, con más del 70 % de cuota OTA en Europa, está designado gatekeeper.** ⚠️ **Y el hueco de
alcance que se dice: medí Alemania y Reino Unido. Francia, España, Italia y los Países Bajos NO están
medidos en su norma, sólo en su oferta de GitHub.**


#### Añadido 2026-12-06 (pasada 43) — EMEA · la piscina de uso público: ⛔ LA REGIÓN CON LA NORMA MÁS DETALLADA Y CERO CÓDIGO, Y LA CAUSA ESTÁ MEDIDA Y NO ES CULTURAL: LA NORMA SE VENDE

**Lo que hay (fuente nombrada, no lectura primaria):** la **EN 15288** en dos partes —**-1 (diseño)**,
cuya versión vigente es **EN 15288-1:2018+A1:2024**, y **-2 (operación)**— y su alcance **incluye
expresamente la piscina de hotel y de casa de huéspedes**. Encima van las normas nacionales: **Reino
Unido, HSG179** de la HSE; **Alemania, DIN 19643**, a la que la ley remite como **«regla técnica
generalmente reconocida»** para el agua de piscina; **España, RD 742/2013** más desarrollo autonómico
—**Madrid, Decreto 99/2024, que deroga el 80/1998**, y **Baleares**, donde la piscina de hotel es
servicio complementario y se cita **un socorrista cada 20 m**.

★★★ **LA CAUSA DEL CERO, Y ES EL HALLAZGO REGIONAL DE LA PASADA: la norma europea de este plano NO SE
PUEDE ENLAZAR.** La EN 15288-1/-2 **se vende** (BSI, ANSI, NSAI, iTeh). Medido en los mismos 250
ficheros clonados: **`15288` → 0 ficheros; `MAHC` → 34.** ⇒ 🔴 **No es que a Europa le interese menos:
es que una norma de pago es, para el código abierto, inexistente — no cabe en un comentario, en un
`README` ni en un prompt.** (§287.) **Corolario comercial: en EMEA, la licencia de la norma es una
PARTIDA DEL PRESUPUESTO, y un lead-time, no un detalle.**

⚠️ **Y la asimetría de FORMA que rompe los motores de reglas, que es lo que de verdad hay que presupuestar:
el MAHC publica MÍNIMOS; la DIN 19643 publica una BANDA CON TECHO** (0,3–0,6 mg/l en vaso; 0,7–1,0 en
vaso caliente; **tope 1,2**). **Un motor escrito contra mínimos no puede expresar un incumplimiento POR
EXCESO y por tanto no puede implementar Alemania en absoluto: es un cambio de TIPO, no de
configuración.** ★★★ **Y el número que lo vuelve facturable: el valor por defecto del artefacto más
usado del plano (3,0 ppm) es «de cinco a diez veces el requisito alemán», según su propio comentario.
Un agente con un solo juego de defectos INFRINGE en Alemania.** (Recetas 136 y 137.)

⛔ **El hueco, medido en la lengua de la región — y la consulta alemana se ejecutó, no se heredó:**
`Schwimmbad Betrieb` **0**, `Badeaufsicht` **0**, `DIN 19643` **1**, `EN 15288` **0 en esta KB**,
`piscina normativa` **1**, `piscina socorrista` **1**. ⇒ **Ni Alemania, ni España, ni el Reino Unido
tienen una sola pieza abierta del expediente.** ✅ **La única pieza europea útil del plano es la mitad
alemana de `wilsto/pool-monitor-card`** (su autor cargó DIN 19643 con la tabla del Landesamt) — **y es
una tarjeta de interfaz, no un registro.**

**La oportunidad, dicha con precisión:** el entregable de EMEA **no** es un producto de inspección —es
**el traductor entre regímenes de forma distinta** (mínimo contra banda), que es exactamente lo que no
existe y lo que ningún proveedor vende. Se construye una vez y se vende en cada país, porque **el
chokepoint europeo es la habilitación sanitaria autonómica, que cambia de comunidad en comunidad**
(Madrid acaba de reescribir la suya en 2024).


#### Añadido 2026-12-06 (pasada 44) — EMEA · la garantía de pago: ⛔ LA MAQUINARIA JURÍDICA TRANSFRONTERIZA MÁS ELABORADA DEL MUNDO, Y SU ÚNICO ARTEFACTO ABIERTO LLEVA CINCO AÑOS MUERTO

**Lo que hay (fuente nombrada, NO lectura primaria — `employment-social-affairs.ec.europa.eu` no resuelve
desde este entorno):** EMEA es la única región donde la garantía de pago **ya es un derecho
transfronterizo** y no un favor comercial. Tres instrumentos, y conviene no confundirlos:

- **La TSE/EHIC** cubre la atención **no programada** durante una estancia temporal.
- **El formulario S2** es la **autorización previa** del asegurador nacional para recibir tratamiento
  programado en otro Estado miembro — **es, literalmente, una garantía de pago emitida por un Estado.**
- **EESSI** es el canal de intercambio **institución a institución** que mueve esos documentos.

**⚠️ EL DATO QUE CAMBIA LA CONVERSACIÓN COMERCIAL, Y ES UNA FECHA QUE AÚN NO EXISTE:** el **ESSPASS**
(European Social Security Pass), que digitalizaría estos documentos, **NO ES LEY: es una PROPUESTA** —
**COM(2026) 980, de 2026-09-15, expediente 2026/0271 (COD)**. El despliegue previsto es **escalonado**:
primero el **documento portable A1** de trabajadores desplazados, **un año después de la entrada en vigor
del Reglamento**, y la **TSE/EHIC y los demás documentos dentro de los tres años siguientes**. EESSI
**sigue siendo** el canal entre instituciones, y **se mantienen los formatos en papel seguro**.

⇒ **CONSECUENCIA DE VENTA, DICHA DE FRENTE: EMEA no tiene todavía una fecha de obligación contra la que
vender un entregable.** El reloj no ha empezado: **empieza cuando el Reglamento entre en vigor, y la
propuesta es de hace tres meses.** Cualquier propuesta a un cliente europeo que prometa «cumplir el
ESSPASS» está vendiendo una norma inexistente. **Lo que SÍ se puede vender hoy es la preparación del
riel A1, porque es el PRIMERO de la cola y es el de plazo más corto.**

**La oferta de código es un desierto con una lápida:** `EESSI social security exchange` → **0** repos.
`S2 cross-border healthcare` → **0**. `EHIC european health insurance card` → **3**, ninguno sustantivo.
El único artefacto real del EESSI de seguridad social es **`thomsonreuters/eessi-as4.net`** (**EUPL-1.1**,
13.386 B / `70b1a5257aad`, 11★ / 7f), que implementa **AS4**, el protocolo que EESSI usa de verdad — y
**no tiene un commit desde 2021-10-21**. Adyacente y vivo: `duuba/xades` (LGPL-3.0, 10★, 2026-09-09),
las firmas XAdES **sin las que el mensaje AS4 no es prueba de nada**.

⚠️ **Y LA TRAMPA QUE SE COMIÓ ESTA MEDICIÓN: `EESSI` da 123 repos y SIETE de los OCHO primeros son
«European Environment for Scientific Software Installations»**, una pila de software de HPC GPL-2.0 sin
relación alguna. **Mismo acrónimo, misma procedencia europea, materia opuesta.** Quien mida este plano
por el acrónimo **medirá un proyecto de supercomputación.**

**Contexto AI de la región, que sí tiene cifras:** las startups europeas de travel AI levantaron
**158 M USD en los tres primeros trimestres de 2026**, más del 20 % de la financiación de riesgo europea
declarada del año; más de la mitad de los viajeros EMEA ya usó AI para planificar (Marriott Bonvoy,
22.000+ adultos en 11 mercados), y entre los de 55–64 años el uso subió del **18 % (2024) al 29 %**. Las
barreras que declaran los hoteleros son **privacidad y seguridad del dato (46 %)**, coste (42 %) e
**integración con sistemas legados (40 %)** — **las tres son exactamente los obstáculos de este plano.**
#### Añadido 2026-12-08 (pasada 45) — EMEA · el tiempo de conducción del autocar: ★★★ LA ÚNICA REGIÓN DEL MUNDO CON UNA EXCEPCIÓN ESCRITA EXPRESAMENTE PARA EL TURISMO — Y LA COMISIÓN ADMITE QUE NO DEFINIÓ EL TÉRMINO QUE LA ACTIVA

**EMEA ES EL PLANO.** El **Reglamento (UE) 2024/1258** modificó el **561/2006** para crear derogaciones
**exclusivas del transporte discrecional de viajeros** —es decir, del autocar de turismo. Lo medido:

| Pieza de la excepción | Contenido medido (fuentes secundarias + guía de la Comisión) |
|---|---|
| **Aplazamiento del descanso diario** | En un **único servicio discrecional de al menos 6 períodos de 24 h**, un descanso diario puede tomarse **dentro de 25 h** desde el anterior, **si la conducción acumulada del día no pasa de 7 h** |
| **Doble uso** | Se puede usar **dos veces** en un servicio discrecional de **al menos 8 períodos consecutivos de 24 h** |
| ⚠️ **Exclusión por conducción en equipo** | **No aplica en multi-manning**: ahí sigue exigiéndose un **nuevo descanso diario de 9 h dentro de 30 h** (guía de la **RSA** irlandesa) |
| **Descanso semanal: la regla de los 12 días** | El aplazamiento del descanso semanal hasta **12 días**, antes **sólo internacional**, **se extiende a los servicios discrecionales NACIONALES** |
| **Pausas** | La Comisión declara que **las duraciones mínimas de pausa NO cambiaron**: sólo se añadió flexibilidad de programación |
| **Documento a bordo** | El **formulario de viaje original** sigue siendo obligatorio a bordo en los servicios discrecionales internacionales, por el **Rgto. (CE) 1073/2009** |

🔴🔴 **Y EL DEFECTO NORMATIVO QUE DEFINE TODO EL PLANO, Y LO DICE LA PROPIA COMISIÓN: el 561/2006 modificado
NO DEFINE «single occasional passenger service».** ⇒ ***!!! **LA CONDICIÓN QUE ENCIENDE LA ÚNICA EXCEPCIÓN
TURÍSTICA DEL DERECHO DE TRANSPORTE EUROPEO ES UN TÉRMINO SIN DEFINICIÓN LEGAL. Esta KB ha registrado
deberes sin formato (33) y deberes sin reloj (42); **ESTE ES UN DEBER CON RELOJ, CON FORMATO FIRMADO Y CON
EL PREDICADO DE ENTRADA INDEFINIDO.** Para un cliente eso no es un detalle académico: es QUIÉN ASUME EL
RIESGO de decidir que un circuito de 7 días es «un único servicio». **Y la respuesta por defecto —que lo
decida el conductor en la carretera— es la peor posible.*** !!!***

**El calendario del tacógrafo, que es lo que explica la oferta de código (ver `agents/trending.md`):**
retroadaptación al **tacógrafo inteligente 2** para analógicos y digitales no inteligentes en transporte
transfronterizo el **2024-12-31** (sin sanción hasta el **2025-02-28**, art. 3(4) y 3(4a) del Rgto. (UE)
165/2014); para inteligentes de 1.ª generación en **agosto de 2025** — ⚠️ **las fuentes dan 18, 19 o 21 de
agosto; la guía de la Comisión dice 18. Se registra la discrepancia, no se promedia**; y para furgonetas de
**2,5 a 3,5 t** en internacional el **2026-07-01** (art. 2(1)(aa) del 561/2006). La **Implementing Reg. (UE)
2023/980** previó una versión transitoria para vehículos matriculados entre **2019-06-15** y **2023-08-20**.

**GB como jurisdicción separada, y un detalle que vale como advertencia de ingeniería:** el motor más
completo del plano (`shayanmohd/dutyclock`) construye sus *golden tests* con los ejemplos resueltos de la
guía **GOV.UK «Drivers' hours and tachographs: GOODS vehicles» (ex-GV262)**. ⇒ **EL ORÁCULO DE PRUEBAS DEL
MEJOR MOTOR DEL PLANO ES LA GUÍA DE MERCANCÍAS. Un motor validado contra la guía de camiones no está
validado para un autocar**, y eso no se ve leyendo el código: se ve leyendo de dónde salen sus tests.

⛔ **LÍMITE DECLARADO: `transport.ec.europa.eu` y `eur-lex.europa.eu` NO RESUELVEN DESDE ESTE ENTORNO.**
Se intentó leer la página oficial de la Comisión sobre la excepción y el texto del 2024/1258 en el DOUE;
ambas fallaron por DNS. **Todas las cifras de esta sección son SECUNDARIAS y deben confirmarse contra el
DOUE antes de una propuesta firmada.**


#### Añadido 2026-12-08 (pasada 46) — EMEA · el certificado internacional de vacunación: ★★★ LA REGIÓN CONSTRUYÓ EL RIEL, DEJÓ CADUCAR SU PROPIA BASE LEGAL Y DONÓ EL MATERIAL DE CONFIANZA — Y SEIS DE SUS ESTADOS RECHAZARON LA NORMA QUE LO FUNDA

**El hecho que ordena la región, medible en commits y no en comunicados.** El GDHCN de la OMS **es el EU DCC
heredado**: la OMS dice que «*takes up the infrastructure and experiences*» del EU DCC y la Comisión que usa
«*the same technical framework as the EU DCC Gateway*». **Y lo que no dice ningún comunicado:**

| Hecho | Fecha / medida |
|---|---|
| Reglamento del EU DCC | **expiró 2023-06-30** |
| EU Gateway | **apagado 2023-12-31** |
| Claves públicas de los países del Gateway | **trasladadas al GDHCN** para preservar la verificabilidad |
| Estate `eu-digital-green-certificates` | **38 repos, TODOS Apache-2.0** |
| Estado del estate | **dormido** (209★/154★/107★/103★ parados en 2021-2023) |
| 🔴 **La excepción** | **`dgc-gateway` empujado 2026-11-02 — el único vivo de los 38** |
| Dónde continúa | **`tng-key-distribution`** de la OMS (**2026-12-04**, 45 refs) y **`tng-cdn`** (**2026-12-08**) |

⇒ ***!!! **EMEA ES LA ÚNICA REGIÓN QUE YA OPERÓ ESTE RIEL A ESCALA, DURANTE AÑOS Y EN PRODUCCIÓN. Y HOY
NO TIENE BASE JURÍDICA PROPIA PARA ÉL: el reglamento caducó, la pasarela se apagó, y la pieza que sobrevivió
se desarrolla bajo bandera de la OMS.*** !!!*** 🔵 **Para una propuesta: el argumento de madurez más fuerte
del plano es europeo, y es histórico, no actual.**

**🔴 Y la región también es la que más rechazos aporta: SEIS de los once.** Austria, **Chequia**,
**Alemania**, Israel, **Italia**, Países Bajos. **Italia rechazó TODAS las enmiendas alegando soberanía
nacional** (carta del Ministro de Sanidad fechada **2025-07-18**) **y sigue vinculada por el RSI en su
versión de 2005.** ⇒ **Alemania e Italia son dos de los mayores mercados turísticos de la región y emiten
bajo el modelo viejo. Un verificador desplegado en EMEA tiene que aceptar los dos modelos DENTRO de la
propia región, no sólo en la frontera exterior.**

**🥇 Y el dato de EMEA que cierra un hueco declarado por esta KB SIETE pasadas seguidas:** se informa de una
**subvención de la UE de EUR 8 millones para 2025–2028 destinada específicamente a expandir el GDHCN en
ÁFRICA SUBSAHARIANA**, con la OMS y actores como HealthTech Hub Africa. ⇒ **África, que es el cinturón de la
fiebre amarilla y por tanto donde la obligación del Anexo 7 muerde más, entra en este plano con financiación
europea y sin oferta propia medida.** ⚠️ **Cifra de fuente secundaria: confirmar antes de usarla.**

**Contexto regulatorio AI y de adopción, para encuadre:** las reglas de transparencia del **Reglamento de AI
de la UE** son exigibles desde **agosto de 2026** (hay que declarar cuándo se trata con una máquina y
etiquetar contenido sintético); el **Reino Unido** sigue una vía más laxa, lo que abre una brecha
regulatoria intraeuropea. Las *startups* europeas de AI en viajes levantaron **USD 158 M en los tres
primeros trimestres de 2026**; **Booking Holdings** supera el **70 %** de cuota OTA en Europa y está
designada *gatekeeper*. **La reforma de 2026 de la Directiva de Viaje Combinado refuerza la protección por
insolvencia.** ⚠️ **Fechas de exigibilidad y la cifra de financiación: verificar contra la Comisión.**

**Oportunidad EMEA:** (1) **reanimar `dgca-issuance-web`** (Apache-2.0 según la API, 107★, parado en
2022-04-07) como capa de emisión — `Receta 149`; (2) **el banco de fixtures del ICVP portado desde
`dgc-testdata` + `dcc-quality-assurance`**, ambos Apache-2.0 y europeos — `Receta 147`; (3) **verificador
intra-EMEA de modelo dual**, porque Alemania e Italia están fuera del modelo enmendado; (4) **unidad de
facturación: Estado × perfil × expediente de conformidad en el WHO-ITB**, con renovación anual.

#### Añadido 2026-12-09 (pasada 47) — EMEA · derechos del pasajero aéreo: LA REGIÓN SE PARTE EN DOS DENTRO DE SÍ MISMA, Y LA FECHA ES EL 2027-10-23

**El hecho que ordena la región, con fecha.** El **Reglamento (UE) 2026/2202** —firmado 2026-09-16,
DOUE 2026-10-02, en vigor 2026-10-22— **se aplica desde el 2027-10-23** por su art. 3: **+318 días
desde esta pasada**, con **366 días** de diferimiento entre vigor y aplicación. Codifica en el
estatuto (nuevo **art. 6(4)**) el umbral que hasta ahora solo existía en la jurisprudencia del TJUE
(*Sturgeon*, C-402/07 y C-432/07): «delay at arrival exceeding three hours».

**Y el Reino Unido no lo sigue.** UK261 conserva el texto retenido de 2004 más la jurisprudencia
*Sturgeon*. ⇒ ***!!! **DESDE EL 2027-10-23 HAY TRES PERFILES DE REGLAS Y DOS DE ELLOS CONVIVEN
DENTRO DE EMEA: `UK261`, `EU261` anterior y `EU261` posterior. UN VERIFICADOR DESPLEGADO EN EMEA
TIENE QUE ACEPTAR LOS TRES, Y EL SELECTOR ES UNA FECHA QUE NO SE VE EN LA SOLICITUD: DOS
RECLAMACIONES IDÉNTICAS CON FECHAS DE VUELO DISTINTAS SE RESUELVEN CON CUERPOS NORMATIVOS
DISTINTOS.*** !!! (Ver `compose/patterns.md`, `Patrón 63`.)

**Los cambios que mueven dinero** (texto leído, ver `repos/foundations.md`): las cuantías **no**
cambian (250/400/600 €); la unidad pasa de «flights» a «**journeys**» y el art. 7(5) manda medir
**solo entre el punto inicial de salida y el destino final**, así que un itinerario con conexión
cambia de banda; la reducción del 50 % se **estrecha de tres bandas a una** (solo el punto (c), con
ventana única de 4 h) y se **extiende al retraso**; aparece una reducción nueva del 50 %/25 % por
**adelantar** la salida; y el **Anexo I** enumera **19 circunstancias extraordinarias en 3
categorías**, con el art. 6c exigiendo **nexo causal directo** y la carga de la prueba en la
aerolínea.

**Oportunidad.** La obligación con plazo —y por tanto la vendible— es el nuevo **art. 7(4)**:
informar electrónicamente **en soporte duradero**, dentro de **96 horas** del fin del viaje, del
derecho a compensación **y de cómo pedirla**. Más **7 días naturales** para el voluntario del art. 4
y el reembolso **automático** del saldo no consumido de un voucher. **«Durable medium» está definido
en el art. 2(ae)**, lo que da un requisito verificable.

🔵 **El canal de resolución, que es donde está el volumen.** La CAA británica no ordena pagos
individuales: la vía es ADR aprobada (**AviationADR** y **CEDR**), vinculante si el pasajero acepta.
⚠️ Secundario y contradictorio: plazos de ADR citados entre **60-90 días** y «unos tres meses», y un
límite de **12 meses** desde la respuesta final de la aerolínea. **No abrí `caa.co.uk`.**
⛔ **Y el agujero económico de la región: no medí el tamaño del negocio de las agencias de
reclamación, que es el comparable real** (ver el addendum de tamaño de mercado).


#### Clasificación hotelera — EMEA (2026-12-10, pasada 48)

🥇🥇🥇 **ES LA REGIÓN DEL PLANO: AQUÍ LA PROCEDENCIA DE LA ESTRELLA YA ES OBLIGACIÓN FIRME.**

**El fallo.** El **College van Beroep** (instancia de apelación de la **Reclame Code Commissie**
neerlandesa) resolvió, a instancia de las asociaciones hoteleras **neerlandesa y alemana**, que
**Booking.com induce a engaño** al mostrar estrellas **autoasignadas por el hotel** sin informar
explícitamente de que pueden no estar verificadas oficialmente. El fundamento jurídico es
publicidad engañosa sobre *naturaleza, características y derechos del anunciante o su
intermediario*, la rúbrica que cubre premios y distinciones. El razonamiento:

> *el consumidor medio espera que la estrella refleje una clasificación otorgada por un organismo
> independiente con arreglo a criterios objetivos* — y la página de ayuda de Booking.com **no
> disipa** esa expectativa.

**Remedio: divulgación, no prohibición.** No puede mostrar estrellas autoasignadas, ni en escritorio
ni en móvil, sin decir que pueden no estar verificadas. **Ámbito: Países Bajos.**
⚠️ **Fecha en disputa entre secundarias** (una la da en julio de 2026, otras la sitúan ~230–245 días
antes de hoy, lo que apunta a abril de 2026). **No fijo fecha: no leí la decisión primaria.**

⇒ 📌 **Consecuencia de producto, y es la tesis de esta pasada: la estrella deja de ser un ENTERO y
pasa a ser un PAR `(valor, procedencia)`. Un agente que muestre el entero sin la procedencia
reproduce exactamente la conducta declarada engañosa.** Y el censo dice que **cero repos** modelan
ese par.

**La aritmética, que es pública y cerrada.** Catálogo **Hotelstars Union 2025–2030**, el régimen
de **17 países** europeos:

| Nivel | Puntos mínimos | Criterios obligatorios | «Superior» |
| --- | --- | --- | --- |
| ★ | 95 | 49 | 180 |
| ★★ | 180 | 52 | 270 |
| ★★★ | 270 | 74 | 410 |
| ★★★★ | 410 | 91 | 610 |
| ★★★★★ | 610 | 113 | 710 |
| **Máximo** | **988** | — | — |

⚠️ **[FUENTE SECUNDARIA — el PDF oficial NO fue leído.]** `hotelstars.eu` **no resuelve DNS** desde
esta sesión, igual que los espejos `horesta.dk`, `ehrl.ee` y `wko.at`. Dos secundarias **discrepan
en el número de criterios: 239 (7 secciones) vs 247**. ⇒ **Publico los umbrales porque tres fuentes
concuerdan en ellos; NO publico el catálogo criterio por criterio.** 📌 **Para cerrarlo hay que
habilitar `hotelstars.eu` en la política de red de la sesión.**

**Y el régimen no es uniforme, lo que multiplica el valor del dato.** **España no tiene sistema
nacional**: cada comunidad autónoma dicta el suyo y la clasificación es **condición previa a la
apertura**, ante la dirección general de turismo autonómica (ejemplo medido: **Valencia, Decreto
10/2021**, con superficies mínimas de habitación y exigencias de protección contra incendios, y un
mecanismo formal de **dispensa** para edificios históricos). Las secundarias **se contradicen** sobre
cuánto difieren las comunidades entre sí: una dice «sin diferencias relevantes», otra que un 3★
andaluz no equivale a un 3★ gallego. ⚠️ **Contradicción no resuelta; anotada, no promediada.**

**Capa de IA, que es la que fija el plazo.** Las obligaciones de **transparencia del Reglamento de
IA de la UE son exigibles desde agosto de 2026**: hay que decir al cliente cuándo trata con una
máquina y etiquetar contenido sintético. ⇒ 🥇 **EMEA acumula DOS deberes de divulgación sobre el
mismo diálogo: «esto lo dice una máquina» (AI Act) y «esta estrella la puso el hotel» (fallo
neerlandés). Son el mismo trabajo de ingeniería —un campo de procedencia que viaja con el dato— y
ninguna plataforma abierta del vertical lo tiene.**

**Mercado.** Booking Holdings supera el **70 % de cuota OTA** en Europa y está designado
*gatekeeper* — es decir, **el obligado del fallo es también el canal dominante**. Las *startups*
europeas de IA de viaje levantaron **158 M USD en los tres primeros trimestres de 2026**, >20 % de
la financiación europea declarada del sector [secundario]. Y el hotel independiente europeo
**arriesga ser invisible en las respuestas de IA antes de poder competir por la reserva** — lo que
conecta este plano con el de **visibilidad agentic** (`travel`-4).


#### Añadido 2026-12-10 (pasada 49) — EMEA · habilitación para conducir: LA REGIÓN ES LA MEJOR CUBIERTA Y LA MÁS HETEROGÉNEA, EL REINO UNIDO ES UNA FAMILIA DE UNO, Y LA NORMA NUEVA DELEGA EL PARÁMETRO A ACTOS QUE NO EXISTEN AÚN

**El régimen, medido jurisdicción por jurisdicción** (fuente: literales exportados de
`AnslationDev/altftool`, **terciario: leído de código de terceros, no de boletín oficial**):

| Jurisdicción | Formatos aceptados | Familia | Ventana | Edad mín. | Norma citada en el fuente |
| --- | --- | --- | --- | --- | --- |
| **Reino Unido** | 🥇 **ninguno: no se pide permiso** | **C — sin permiso** | **12 meses desde la última entrada a Gran Bretaña** | **17** | licencia UE/EEE válida **hasta los 70** |
| **Francia** | Ginebra 1949 + Viena 1968 | **B — ambos** | 12 meses de residente; residencia normal **185 días** | 18 | **arrêté du 12 janvier 2012** |
| **Alemania** | Ginebra 1949 + Viena 1968 | **B — ambos** | **6 meses** de gracia de residente; residencia ordinaria **185 días** | 18 | **§ 29(3) n.º 1 FeV** |
| **Italia** | Ginebra 1949 + Viena 1968 | **B — ambos** | 12 meses de residente; visita larga **90 días** | 18 | Codice della Strada, categoría B |
| **EAU** | Ginebra 1949 + Viena 1968 | **B — ambos** | — | 18 | puntos negros, ventana 12 meses |

🥇 **El Reino Unido es una familia de uno, y el fuente lo dice sin ambigüedad:** *«No International
Driving Permit is needed to drive in the UK ... and the permit adds nothing to that»*. Cualquier
licencia completa y válida **de cualquier país** sirve sola durante 12 meses desde la última entrada.
📌 **Para un producto esto es decisivo: en el mercado europeo más grande para el alquiler de entrada,
el verificador debe responder «no hace falta nada» — y un sistema que exige el campo
`idp_convention` como obligatorio FALLA en el caso del Reino Unido.**

🔴 **Y la asimetría direccional que rompe los modelos de un solo campo: Alemania acepta los dos
convenios como destino y, como origen, está en la lista de traducción de Japón** —precisamente porque
**no** es parte de Ginebra 1949. Permisivo hacia dentro, problemático hacia fuera.

**Lo nuevo de la norma, y es la novedad regulatoria del plano esta pasada.** La **Directiva (UE)
2025/2205, de 22 de octubre de 2025**, sustituye a la Directiva 2006/126/CE y entró en vigor en
noviembre de 2025. Lo relevante aquí: hoy una licencia emitida por un Estado miembro **en canje de una
de un tercer país** lleva el **código 70** de la Unión y **los demás Estados miembros no están
obligados a reconocerla**. La nueva Directiva extiende el reconocimiento a escala de la Unión para los
canjes procedentes de terceros países **con un nivel comparable de seguridad vial**, y esos países se
identifican mediante **actos de ejecución de la Comisión**. 🔴 **Esos actos NO EXISTEN TODAVÍA** — el
texto da a la Comisión **18 meses desde la adopción** para los relativos al permiso móvil. ⇒ 📌 **El
parámetro no es desconocido: es INEXISTENTE. No se puede poblar la tabla con la lista de terceros
países reconocidos porque la lista aún no ha sido escrita.** Es el primer parámetro de esta KB cuyo
valor correcto hoy es «pendiente de acto de ejecución», y hay que modelarlo como tal, no como nulo.

**Censo de la región.** EMEA es la **mejor cubierta** del corpus MIT: **276 ficheros de canon**, con
Bélgica (14), Suiza (11), Alemania (11), Grecia (11), Austria (11), Reino Unido (11) e Irlanda (11)
entre los más densos. 🔵 **Y, como en `retail` pasada 33, el commons europeo es alcanzable sobre todo
en inglés: los cuatro tokens locales del plano (`internationaler fuehrerschein`,
`permis de conduire international`, y los dos ibéricos) dieron CERO a nivel de repositorio.**

##### Oportunidades — habilitación para conducir · EMEA

1. 🥇🥇 **Modelar el «pendiente de acto de ejecución» como estado de primera clase.** La Directiva
   2025/2205 crea una categoría de parámetro que no es nulo ni valor: es *aún no escrito*. Quien
   construya la tabla ahora y deje `NULL` tendrá que migrar; quien la modele como estado tendrá el
   único esquema correcto el día que la Comisión publique. **Ventana de 18 meses desde octubre de 2025.**
2. 🥇 **El caso del Reino Unido como prueba de corrección del producto.** Si el verificador no puede
   emitir «no se requiere permiso», está mal construido. Es un test de aceptación de una línea y
   descarta tres de los cuatro artefactos existentes.
3. 🥇 **El código 70 es un dato que ya está impreso en el plástico y nadie lo lee en software.** Censo
   `"2006/126"` = **0 ficheros** en toda esta KB antes de esta pasada. Un decodificador de códigos de
   la Unión sobre licencias europeas es acotado, verificable y no existe.
4. 🔵 **La ventana de residencia es el parámetro que más varía dentro de la región** —6 meses en
   Alemania frente a 12 en Francia e Italia, con el umbral de residencia en **185 días** en ambos— y
   es exactamente el tipo de constante que un motor de reservas no tiene y una aseguradora sí necesita.
5. 🔴 **No citable:** toda la tabla de arriba es **terciaria** (leída de código sin licencia de un
   tercero). Ninguna fila puede marcarse `primary`: `eur-lex.europa.eu` no fue consultado
   directamente y los seis hosts oficiales del plano dieron NO-DNS (`G49-1`).

#### Añadido 2026-12-10 (pasada 50) — el intercambio de distribución en EMEA: la única región con obligación exigible, y la más concentrada

**EMEA es la única de las cuatro con una obligación ya exigible sobre el agente**, aunque sea
genérica: las **obligaciones de transparencia** del Reglamento de IA de la UE son exigibles desde
**agosto de 2026** — decir al cliente que está hablando con una máquina y etiquetar el contenido
sintético. **No son específicas de agentes ni de viaje** (a diferencia de APAC, ver su sección).
El Reino Unido mantiene un enfoque más ligero.

**La estructura del mercado es el otro hecho:** Booking Holdings supera el **70% de cuota OTA**
europea y está designado *gatekeeper*. El informe *Ticket to Travel* EMEA de Marriott Bonvoy
(**+22.000 adultos, 11 mercados**) reporta que **más de la mitad** de los viajeros EMEA ya usó IA
para planificar y que el **50%** aceptaría usarla para reservar. Las startups europeas de IA de viaje
levantaron **158 M$ en los tres primeros trimestres de 2026**, **más del 20%** de la financiación
europea de viaje declarada en el año. 🔴 **Y el riesgo que la prensa sectorial señala con nombre: los
hoteles independientes europeos pueden quedar invisibles en la respuesta del agente antes de haber
competido por la reserva.**

**Censo de la región.** 🔵 **EMEA aporta exactamente UN artefacto al censo de 12**, y es revelador:
[`stevenmichiels/travel-mcp`](https://github.com/stevenmichiels/travel-mcp) (MIT, 1.072 B) — **el
único del censo que incorpora un dato local europeo** (horarios de ferry de Canarias) — y su propio
README dice **«not maintained»**.

##### Oportunidades — intercambio de distribución · EMEA

1. 🥇🥇🥇 **Transparencia y multilingüismo como un mismo entregable.** La obligación de agosto de 2026
   y la realidad de una docena de idiomas se resuelven en la misma capa. Pieza exacta:
   [`travelswitch/farelens`](https://github.com/travelswitch/farelens) (**MIT**, 1.069 B, 859 ch,
   `eaf9b7a559ea`), que convierte reglas de tarifa en explicación multilingüe **con el LLM del
   cliente** — es decir, sin enviar la regla a un tercero, que es el otro problema europeo.
2. 🥇🥇 **Visibilidad agéntica para el hotel independiente, como producto de asociación hotelera.**
   El comprador natural no es el hotel suelto sino el consorcio o la asociación regional. Base
   técnica: `ToufiqQureshi/open-channel-manager` (**MIT**, trae **simulador de OTA**) para demostrar
   el alta de inventario sin credenciales de Booking.
3. 🥇 **Due diligence de copyleft, que aquí es más pesada que en otras regiones.** El único validador
   NDC completo es **AGPL-3.0** y el channel manager europeo del censo
   ([`viljemd-hub/channel-manager`](https://github.com/viljemd-hub/channel-manager)) **también**
   (34.523 B, `a3693c3e84ec`). La Receta 162 es la respuesta vendible: AGPL en build, no en servicio.
4. 🟠 **Cautela con la cifra de adopción.** El >50% de EMEA es de una encuesta **patrocinada por una
   cadena hotelera**; úsese con el patrocinador nombrado (`G50-6`).

⛔ **NO MEDIDO en esta región:** el texto primario del Reglamento de IA no se leyó (`G50-1`); el
alcance exacto de la obligación de etiquetado aplicado a una respuesta de agente de viaje es
**interpretación secundaria**, no criterio de un regulador. **África y Oriente Medio, dentro del
nombre «EMEA», NO FUERON ALCANZADOS** (`G50-9`) — y en este plano el Golfo es comprador grande.
#### Pasada 51 — el *gate* de superficie antes de volar: la única región con norma de producto, y la única con muertos contados

**La capa de estándar.** **EN ISO 24803:2017** fija los requisitos del **proveedor** de buceo
recreativo (actividades de iniciación, excursiones de *snorkel*, formación, buceo guiado para
titulados, alquiler de equipo; **excluye la apnea**) y **sustituye a EN 14467:2004**. La serie
**ISO 24801-1/-2/-3** cubre la formación en tres niveles —**buceador supervisado, buceador autónomo,
guía de buceo**— y se apila *sobre* 24803, no en su lugar. ⚠️ **Es norma voluntaria salvo adopción
nacional**, y mi tabla lo marca así (`binding: false`).

**Egipto, que es el mercado y el problema.** El **CDWS** (*Chamber of Diving and Watersports*), bajo
el **MOTA**, publica requisitos propios; su documento de buceo técnico es de **marzo de 2026** y fija
**45 m** para *Decompression Procedures Diver*. En recreativo: **40 m** con titulación adecuada,
compañero titulado y seguro que cubra esa profundidad, **sin buceo en solitario y sin buceo con
descompresión**. Para *liveaboards*: **dos capitanes, uno con título de Capitán de la Marina
Mercante, y dos mecánicos navales**. El **MAIB británico** cuenta **16 accidentes en 5 años** con
*liveaboards* del Mar Rojo y advierte que **la mayoría quedan FUERA del ámbito del SOLAS**. En
**abril de 2026** el ministerio anunció una **revisión** del marco; **no está confirmada como cambio
normativo** (`G51-4`).

🥇 **Oportunidad, y es la mejor del plano porque hay un denominador de dolor.** (1) **El manifiesto
de tripulación verificable del *liveaboard***: «2 capitanes + 2 mecánicos» es una condición
booleana, comprobable antes de zarpar y auditable después; **16 accidentes en 5 años es la cifra que
abre la conversación**, y la ausencia de SOLAS explica por qué no lo cubre nadie más. (2) **El
paquete de conformidad ISO 24803 + 24801** como producto de certificación para cadenas de centros
multi-país: el valor está en que los tres niveles de 24801 son **vocabulario cerrado**, así que el
modelo de datos no se discute. (3) **El acoplamiento con el vuelo es aquí donde más dinero mueve**:
el Mar Rojo se vende en paquete con vuelo chárter de regreso, de modo que el *gate* de 18 h entra en
conflicto directo con el itinerario del turoperador — y **es el turoperador, no el centro de buceo,
quien tiene el billete**.

#### Pasada 52 — la franja horaria: ★★★ LA ÚNICA REGIÓN CON DEBER ESTATUTARIO, Y SU REFORMA LLEVA QUINCE AÑOS ATASCADA MIENTRAS EL REINO UNIDO LEGISLA SOLO

★★★ **EMEA es la única región del mundo donde la franja horaria es DERECHO PÚBLICO VINCULANTE.** El
**Reglamento (CEE) 95/93** sigue gobernando los aeropuertos de la UE, con el umbral de uso y los
derechos históricos **en el texto de la norma**, no en una guía de industria. Su último alivio de la
era Covid, el **Reglamento (UE) 2022/2038**, se aplicó **hasta el 2023-10-28**.

🔴 **Y la reforma está atascada desde 2011.** La refundición (`2011/0391(COD)`) sigue en grupos de
trabajo del Consejo, con deliberaciones registradas **hasta abril de 2026**. **Quince años de
procedimiento legislativo abierto sobre el mismo expediente**: es el dato que mejor describe la
región, y el que explica por qué el Reino Unido legisla por su cuenta.

🥇 **El movimiento real de 2026 es británico y es medible.** Las *Airports Slot Allocation
(Alleviation of Usage Requirements) Regulations 2026* (**SI 2026/657**) modifican el cálculo del uso
de franjas para las temporadas de **verano e invierno de 2026**, **sustituyen el artículo 10(3)** —la
provisión del *pool*— por una **franquicia temporal de devolución**, y permiten a las aerolíneas
**devolver hasta el 10% de sus franjas sin perder derechos futuros**. En vigor desde el
**2026-06-19**. ⚠️ **Las fuentes discrepan en la fecha de aprobación (17 vs 19 de junio): `G52-5`.**
🔴 **Y el dato con fecha de caducidad: las potestades de la *Retained EU Law Act 2023* que
permitieron el cambio de febrero de 2025 EXPIRAN en junio de 2026** ⇒ **la ventana para más
legislación secundaria se cierra**, y eso convierte «qué pasa en la temporada siguiente» en una
pregunta abierta y fechada, que es el mejor gancho de conversación que da este plano.

📌 **Lo que pide el sector, y por qué es una oportunidad de modelado.** ACI EUROPE, en su documento
de posición de 2026, pide que la revisión declare que una franja es **el permiso Y LA OBLIGACIÓN** de
usar la infraestructura. ⇒ **Si la obligación entra en la norma, hace falta un artefacto que PRUEBE
el uso, no que lo declare.** Ese artefacto es exactamente la receta 167 de esta KB.

**Oportunidad.** (1) **Motor de umbral multirrégimen**: la misma serie evaluada bajo 95/93 puro y
bajo la franquicia del 10% británica da **resultados distintos** —medido: 72 operadas sobre 100
planificadas **retiene** con franquicia y **no retiene** sin ella—. Un cliente con red UE+RU
necesita las dos y hoy las lleva en hoja de cálculo. (2) **Vigilancia de la ventana REUL**: un aviso
fechado cuando expiren las potestades. (3) ⚠️ **No prometer la refundición UE**: lleva quince años.

⛔ **NO MEDIDO:** el texto primario de 95/93 (bloqueado por la política de red, `G52-1`); el listado
de aeropuertos de nivel 3 de la UE; y **África subsahariana**, que sigue sin medir (`G52-9`).


#### Pasada 53 — derechos del pasajero ferroviario: ★★★ LA ÚNICA REGIÓN CON DEBER DURO, Y DENTRO DE ELLA EL MISMO 25% SIGNIFICA DOS COSAS DISTINTAS

**EMEA es la región del plano, y la única con obligación operativa.** El **Reglamento (UE)
2021/782**, aplicable desde **2023-06-07** (derogó el 1371/2007), fija en su **art. 19** el mínimo:
**25% del precio del billete para un retraso de 60 a 119 minutos** y **50% a partir de 120
minutos**. El operador puede fijar un **umbral mínimo de pago, con tope de 4 EUR por billete**. No
hay derecho si el pasajero fue informado del retraso **antes de comprar**.

🥇🥇🥇 **El hallazgo que decide la arquitectura, y es una trampa de revisión de código: el Reino
Unido usa LOS MISMOS PORCENTAJES EN OTROS UMBRALES.** *Delay Repay*: **25% a los 15–29 minutos**
(sólo **13** operadores ofrecen *DR15*; los 30 minutos sí son universales), **50% a los 30–59**,
**100% del billete sencillo a los 60** y **100% del de ida y vuelta a las 2 horas**.
🔴 **A los 60 minutos la UE paga 25% y el Reino Unido 100%: un factor de 4 con `0.25` y `60`
presentes en ambos regímenes.** ⇒ **Un `if (delay >= 60) return 0.25 * price` es correcto en la UE y
se equivoca por 4× cruzando el Canal.**

🔴 **Y la UE tampoco es uniforme por dentro, lo que mata la idea de «un motor para Europa».** El
**art. 2(4)** permite exenciones: **5 Estados miembros** notificaron mantener la de **larga
distancia doméstica hasta 2029**, y los **servicios regionales están exentos en 12 de 25** Estados
(informe de implementación **COM(2026) 228**, 2026-05-13). Está además en curso **COM(2026) 233**
sobre **billete único**, que toca la información de *through-ticketing*. ⚠️ **La lista país por país
no se obtuvo (`G53-2`); todo esto es SECUNDARIO (`G53-1`).**

📌 **Entregable de la región:** una **tabla de reglas versionada** con clave
`(jurisdicción, operador, tipo_servicio, vigente_desde, umbral_min, pct, base, suelo)` **más una
tabla de exenciones por Estado y tipo de servicio**. Sin la segunda, el motor promete indemnización
donde el Estado la excluyó. **Volumen que demuestra que el mercado existe:** la ORR británica
reporta **1,9 millones de reclamaciones de compensación cerradas** en los periodos 11–13
(2026-01-04 a 2026-03-31), **+11% interanual**.

#### Pasada 54 — alegación ambiental: ★★★ LA ÚNICA REGIÓN CON DEBER DURO Y FECHA CUMPLIDA — Y EL FORMATO SE CAYÓ SEIS SEMANAS ANTES DE ESTA PASADA

**EMEA es la región del plano y la razón por la que el plano existe.** La **Directiva (UE) 2024/825**
(«empoderamiento de los consumidores para la transición verde», *EmpCo*), que modifica la
**2005/29/CE** (prácticas comerciales desleales) y la **2011/83/UE**, tuvo **transposición el
2026-03-27** y **se aplica desde el 2026-09-27** ⇒ **en vigor desde hace once semanas al cerrar esta
pasada.** Prohíbe: la **alegación ambiental genérica** («eco», «verde», «respetuoso con el clima»)
salvo excelencia ambiental reconocida y demostrada; la **neutralidad en carbono basada en
compensación**; y los **sellos de sostenibilidad sin esquema de certificación de tercero o
establecido por autoridad pública**. ⚠️ **FUENTE SECUNDARIA** (`G54-1`): `eur-lex.europa.eu` y
`commission.europa.eu` **rechazados por la política de red** (HTTP 000 / `connect_rejected, 403`).

🔴🔴 **Y AQUÍ ESTÁ EL HECHO QUE CONVIERTE A ESTE PLANO EN EL CASO LÍMITE DE LA FLOTA: el formato NO
va a llegar.** La **Green Claims Directive** (COM(2023) 166), que era la pieza que habría fijado el
**procedimiento de sustanciación y verificación** de una alegación, quedó **estancada desde junio de
2025** tras dos *trílogos* y aparece **listada para retirada el 2026-11-04** en el programa de
trabajo de la Comisión para 2027. ⚠️ Las fuentes **se contradicen** sobre si la retirada es ya formal
(`G54-2`). ⇒ 📌 **Queda un deber EXIGIBLE Y CON FECHA CUMPLIDA cuyo MÉTODO DE PRUEBA no está escrito
en ninguna parte.** Esa es, literalmente, la casilla que `retail` dejó sin medir.

🥇 **La aviación ya está dentro, y por acuerdo, no por sentencia.** En **noviembre de 2025**,
**21 aerolíneas** —entre ellas **Air France, KLM, Lufthansa, Ryanair y easyJet— se comprometieron
ante la Comisión** (red CPC) a **dejar de afirmar que las emisiones de un vuelo pueden compensarse o
neutralizarse** pagando, y a usar «combustible de aviación sostenible» **sólo cuando esté
sustanciado**. 🥇 **Y hay jurisprudencia utilizable:** el **BGH alemán**, en **I ZR 98/23
(«klimaneutral», 2024)**, resolvió que un término ambiental ambiguo **debe explicarse en el propio
anuncio** y que **un enlace o un código QR NO cumplen** ese deber — regla de diseño, no de texto.
También consta un tribunal regional austriaco declarando a **Austrian Airlines** responsable por
publicitar vuelos neutros con SAF, con **orden de retirar** la información de su web y **sin multa**.

🔴 **El golpe al alojamiento es el sello.** El código **C13** del mejor artefacto del plano —sello sin
esquema de certificación— apunta directamente a los **eco-sellos hoteleros** autoconcedidos: un
hotel que se declara «eco» con una etiqueta propia queda del lado prohibido, y la prensa sectorial
del **2026-09-29** ya lo trata como «algunos eco-sellos no sobrevivirán».

⛔ **NO MEDIDO:** el texto primario de la 2024/825 (`G54-1`); **qué Estados miembros habían
transpuesto realmente** al 2026-12-13 — las fuentes dicen que **no todos** cumplieron el plazo y
ninguna da la lista (`G54-3`); el resultado final del caso austriaco; y si la retirada de la Green
Claims es formal (`G54-2`).

#### Añadido 2026-12-14 (pasada 55) — padrón de aeronaves: publicado ÍNTEGRO y con *tier* CERO, porque la licencia del DATO lo prohíbe

**El registro.** El **G-INFO** del **CAA** británico inscribe las aeronaves civiles del Reino Unido.
**Se mantiene íntegro y la propiedad NO se oculta:** el producto cubre *«all current registered
ownership and technical details»* e incluye **nombres completos y direcciones** de los propietarios
inscritos. **Aquí no hay retirada de datos: hay precio y hay licencia.**

🥇🥇🥇 **El hallazgo de la región, y es el mecanismo más limpio de la pasada.** Tres hechos medidos:

1. La **búsqueda web gratuita** es *«a read only tool»*: **no exporta ni descarga resultados**.
2. El **volcado** existe, es mensual y **es un PRODUCTO DE PAGO**, entregado *«as an MS Excel file»*.
3. Su licencia autoriza el uso **«*on a single PC only*»**; para uso en red o en más de un equipo hay
   que **pedir licencia adicional** a la *Aircraft Registration Section*.

⇒ 🥇 **Una licencia de dato «un solo PC» convierte CUALQUIER repositorio público en una infracción.**
Por eso el *tier* de EMEA es **CERO genuino**: la única fila que devuelven `uk aircraft register` y
`G-INFO CAA aircraft` es [`api-evangelist/uk-caa`](https://github.com/api-evangelist/uk-caa), de un
propietario con **53.180 repositorios** — una **granja de catálogo de API**, no oferta. **Bórrese ese
propietario y la región lee 0.**

📌 **Y esto es un GENERADOR NUEVO que la flota no había nombrado.** `R54-1` pregunta *¿está
publicado?*; el mecanismo de **coste de lectura** de `retail` pregunta *¿cuán caro es leerlo?*.
**Ninguno de los dos pregunta ¿PUEDE EL LECTOR REDISTRIBUIR LO QUE LEE?** El Reino Unido publica el
100% de los campos, cobra poco y aun así genera cero código. **El término que falta es la LICENCIA
DEL DATO, y es distinta de la licencia del código.**

⚠️ **Control dentro del regulador, como exige la regla permanente de `retail` 54** (todo cero
regional va con un control del mismo regulador o es un silencio, no un hallazgo): **el mismo CAA
publica GRATIS estadísticas agregadas del padrón** (aeronaves por categoría de certificación y clase,
en PDF/XLSX). ⇒ **No es incapacidad ni falta de cultura de dato abierto del regulador: el CAA publica
abierto lo que es agregado y cobra con licencia restrictiva lo que es nominativo.** La variable es
**la licencia del registro nominativo**, no el regulador.

**La oportunidad concreta.** En EMEA no se vende «un lector del padrón»: se vende **el acuerdo de
licencia de dato resuelto**. Un encargo que necesite propiedad de aeronave en el Reino Unido debe
presupuestar **la suscripción al G-INFO y una licencia de uso en red**, y **diseñar para no
redistribuir** (consulta servidor-lado, nada de volcar el fichero a un repositorio o a un cliente).

⛔ **NO MEDIDO en esta región:** el **precio** del producto G-INFO; el estado de los padrones de los
Estados miembros de la UE y de EASA, **ninguno alcanzado**; si existe algún padrón europeo con
licencia abierta (sería el control perfecto y **es exactamente la nominación que dejo a la pasada
56**). **Todo lo anterior es FUENTE SECUNDARIA**: `www.caa.co.uk` no se alcanzó (`G55-1`).

#### Añadido 2026-12-14 (pasada 56) — el extremo RESTRICTIVO, medido producto a producto: el badge del dato miente igual que el badge del código

**Esta es la región del plano de la pasada, y es donde el término (ii) de `R55-1` sí tiene contraste —
pero DENTRO de un publicador, no entre dos.** El par que la nominación pedía (Network Rail frente a
NRE Darwin) **resultó no variar**: Network Rail publica bajo **Open Government Licence v3** y NRE
Darwin bajo **OGL versión 2.0 con una «NRE Variation»**. Las dos patas son OGL; la única restricción
medida en la segunda es que **el derecho de acceso es personal y no cedible** (*«may not be assigned or
novated»*) y que hay **cargo por uso de alto volumen**. **Ninguna de las dos prohíbe redistribuir.**

🥇🥇 **Donde (ii) sí varía es en el catálogo del Rail Data Marketplace, y la variación es más grave de
lo que la nominación imaginaba:**

| Producto | Etiqueta de licencia | Lo que la etiqueta NO dice |
|---|---|---|
| `NWR Schedule` | **Open (OGL3)** | Permite **conservar cualquier dato recibido** |
| `NWR Stations Accessibility Assets` | **Open (OGL3)** | 🔴 **Exige BORRAR todo el dato recibido en 1 mes** y limita el uso al **Reino Unido** |
| `Fares – Full Refresh – Monthly` | **Open (restrictions may apply)** | Redistribuible **pero no «for commercial gain»** |
| `CORPUS Location data` | **Open (restrictions may apply)** | Puede venderse o cederse a terceros |

⇒ 🥇🥇 **Dos productos con la MISMA etiqueta tienen obligaciones de retención OPUESTAS. La etiqueta de
licencia de un producto de dato es un BADGE, no un VEREDICTO** — la misma ley que esta flota ya probó
para el badge de GitHub, ahora medida en la capa del DATO. **«OGL3» no te dice si puedes guardar el dato
más de un mes, y un tope de un mes hace ILEGAL un lago de datos.**

**Y explica la muerte del mayor espejo del plano.**
[`openraildata/network-rail-gis`](https://github.com/openraildata/network-rail-gis) (**73★**) declara en
su `README` que el dato llegó al público **por una petición de información ambiental (EIR) en
WhatDoTheyKnow** —no por un deber de publicación— y que hoy *«is now out-of-date»* porque la fuente se
mudó al Marketplace. 🥇 **Un espejo no muere de abandono: muere cuando le cambian la licencia debajo.**

**Regulación y mercado (secundarias, `G56-1`):** las obligaciones de **transparencia del Reglamento de IA
de la UE empezaron a aplicarse en agosto**, con multas citadas de hasta **15 M€ o el 3% de la facturación
mundial**; las empresas de viaje son típicamente **«deployers»**, no desarrolladores, y el alcance es
extraterritorial (una empresa británica entra al tratar con clientes o agentes de la UE), mientras **el
Reino Unido va por la vía ligera de sus reguladores existentes**. Las *startups* europeas de IA de viaje
levantaron **158 M$ en los tres primeros trimestres de 2026**, más del **20% del capital riesgo europeo
revelado del año**; **Booking Holdings supera el 70% de cuota OTA** en Europa y es señalado como
*gatekeeper*; y el riesgo señalado para el hotel independiente es ser **invisible en la respuesta de IA
antes siquiera de competir por la reserva**.

**Oportunidad para Globant, placed:** 🥇 **el dictamen de permiso por PRODUCTO, no por fuente, como
entregable facturable.** Hace falta porque la etiqueta no basta y porque **el propio ecosistema no lo
hace**: de los 16 repositorios que GitHub devuelve para `"Open Government Licence" data`, **0 de 10 de la
decena superior llevan licencia de código**. Segundo entregable, más inmediato: **auditoría de retención
y territorio** sobre los conjuntos ya ingeridos por el cliente — es el campo que ningún catálogo trae y
el que convierte una integración correcta en un incumplimiento.

#### Añadido 2026-12-14 (pasada 57) — el dato aeronáutico de aviación general es de origen EMEA y es NO COMERCIAL, y el editor se contradice a sí mismo

**`openAIP` —el dataset aeronáutico abierto de referencia para aviación general, de origen alemán— no es
comercialmente reutilizable.** Su dato es **CC BY-NC 4.0** según el sitio principal y **CC BY-NC-SA**
según su propia página legal: 🔴 **las dos páginas del editor dicen cosas distintas, y la diferencia
—compartir-igual— es exactamente la que decide si un derivado se puede entregar a un cliente.** `G57-1`:
no se pudo leer de fuente primaria, **`www.openaip.net` y `www.wp.openaip.net` no resuelven desde este
entorno**.

🥇 **Y la marca engaña sólo en una capa:** los repositorios del propio `openAIP` llevan **MIT** por bytes
(`license.txt` **1.047 B**, *«Copyright 2026 OpenAIP»*). **Código abierto, dato no comercial, un solo
nombre.** Para un estudio: el **lector** se hereda, el **dato** se negocia.

**Sobre el esquema, en cambio, EMEA publica en abierto.** `AIXM` —el modelo FAA/EUROCONTROL— tiene
**188** repositorios y una capa de *parsers* permisiva:
[`svoop/aixm`](https://github.com/svoop/aixm) y [`svoop/aipp`](https://github.com/svoop/aipp) (**MIT**,
blob **idéntico** `c7d5bd200895`), [`devladpopov/aixm-parser`](https://github.com/devladpopov/aixm-parser)
(**MIT**, AIXM 5.1.1 con modelo temporal), [`cquest/aixmParser`](https://github.com/cquest/aixmParser)
(WTFPL, 20★). ⚠️ **Pero los repos de la propia organización `aixm` —`donlon`, `UML-to-XSD-scripts`,
`mapping_511_51`— van SIN LICENCIA o con `NOASSERTION`: el cuerpo de estándares publica el esquema y no
concede permiso sobre sus propias herramientas.**

**Regulación, medida esta semana.** Las reglas de transparencia del **Reglamento de IA** son exigibles
desde **agosto de 2026**: hay que decir al cliente que habla con una máquina y etiquetar el contenido
sintético; entraron también prohibiciones de ciertos usos. El Reino Unido va por una vía **más ligera**,
lo que abre una **brecha regulatoria entre vecinos**. Y hay movimiento en la **Directiva de Viajes
Combinados**: el análisis jurídico señala que venta cruzada, recorridos de un clic, pagos integrados y
recomendación personalizada **pueden arrastrar un servicio al régimen de viaje combinado**. **Concentración:**
Booking Holdings supera el **70 % de cuota OTA** en Europa y es señalada como guardián de acceso; la
inversión en *startups* de IA de viaje europeas fue de **158 M USD en los tres primeros trimestres de
2026**, más del 20 % del capital riesgo europeo declarado del año en el sector.

**Oportunidad:** **auditoría de permiso, caducidad y territorio** sobre lo ya ingerido —el dictamen que
North America no necesita— más **el campo de procedencia** que convierte una integración correcta en una
defendible ante la obligación de transparencia. **El hotel independiente europeo es el comprador
natural**: el riesgo que ya le preocupa es quedar invisible en las respuestas de los agentes antes
siquiera de competir por la reserva.
### APAC

**Evidencia — la región con mayor adopción medida, y la más desigual regulatoriamente.**
- **79% de las empresas de travel de APAC ya usan AI, 97% planea usarla** (investigación
  Expedia Group 2026, APAC).
- **49% de los viajeros de la región usa AI para descubrir destinos** (Visa 2026).
- **33% de los viajeros indios ya usa AI para planificar** (Agoda).
- **ChatGPT superó a Google por 13 puntos porcentuales** en visitas a páginas de reserva de
  travel en marzo-2026 (Criteo) — **y OpenAI retiró la reserva directa de ChatGPT ese mismo
  mes**. Las dos cosas pasaron juntas: la demanda llegó antes que la capacidad transaccional.

**Regulación — no hay un modelo, hay un mosaico.**
- **Corea del Sur: AI Basic Act en vigor desde el 22-ene-2026.**
- **Vietnam:** ley de AI vigente en 2026, pero **las fuentes discrepan**: una indica una *Law
  on Artificial Intelligence* efectiva el 1-mar-2026, otra una *Digital Technology Industry
  Law* con marco basado en riesgo. Verificar antes de asesorar.
- **China:** reglas por capas sobre algoritmos y AI generativa — el extremo más estricto.
- **Japón:** guías nacionales de gobernanza y ética **voluntarias**.
- **Singapur:** sin estatuto vinculante; se apoya en toolkits como **AI Verify**, y la
  **IMDA publicó en ene-2026 un marco de gobernanza de AI agentic que cubre cadenas de
  delegación y coordinación multiagente** — el documento regulatorio más directamente útil
  para trabajo con agentes que esta red de KBs encontró en cualquier región o industria.
  **Leerlo para cualquier engagement agentic, no solo de travel.**
- **Malasia:** el National AI Office publicó el 10-jul-2026 un paper de consulta pública sobre
  un AI Governance Bill.

**Frontera y entrada — APAC ya normalizó la declaración digital, y eso cambia el punto de
entrega del agente.** *(Fuentes secundarias: no se alcanzaron portales oficiales desde este
entorno. Verificar antes de prometer.)*
- **Singapur: la SG Arrival Card es obligatoria** y debe presentarse **dentro de los 3 días
  previos** a la entrada por aire, mar o tierra. Reemplazó la tarjeta de papel.
- **Japón: Visit Japan Web es opcional.** Unifica desembarque y declaración de aduana en un
  QR, y **el formulario de papel sigue siendo válido**. Un ciclo encontró el claim de que hay
  que registrarse 72 horas antes: **no se pudo corroborar**, tratarlo como no verificado.
- **La consecuencia de diseño:** donde la declaración es obligatoria y tiene ventana (Singapur,
  3 días), el itinerario deja de ser un documento y pasa a ser **una secuencia con vencimientos
  propios**. Un agente de viaje en APAC que no modele "esta tarea vence 3 días antes de volar"
  entrega un itinerario incompleto, por bonito que sea el PDF.

**Oportunidades.**
1. **APAC es donde está el open source de travel.** El cluster regional es el más fuerte del
   mundo: [`jianhao-travel-planner`](https://github.com/awangwang123/jianhao-travel-planner)
   (449★), [`travel-plan-viz`](https://github.com/zexuanw958-svg/travel-plan-viz) (415★),
   [`china-travel-kit`](https://github.com/tczyliu/china-travel-kit) (179★) y los MCP de
   RollingGo (2M+ hoteles). Un engagement APAC arranca con código real, no con un framework.
2. **Turismo receptivo a China con fuente citada.** `china-travel-kit` expone datos con
   procedencia — exactamente lo que exige el entorno regulatorio chino.
3. **Corporate travel multi-carrier.** Rutas multi-aerolínea y reserva multilingüe son el caso
   estructural de APAC; los finalistas de Business Travel Show APAC 2026 (FCM, TruTrip,
   Thrust Carbon) marcan dónde está la demanda.
4. **Singapur como sede de gobernanza agentic.** Con el marco de IMDA, es la jurisdicción
   donde un diseño de delegación de agentes se puede defender ante un comité de riesgo.
5. **El itinerario con obligaciones vencibles es un producto APAC.** Tarjeta de llegada
   obligatoria con ventana (Singapur), opcional con QR (Japón), e-visa y permisos según
   mercado: la región tiene la mayor densidad de trámites previos con fecha. Un planificador
   que emite **tareas fechadas además del itinerario** es diferenciación real, y se arma sobre
   la taxonomía de [`imorte/passport-index-data`](https://github.com/imorte/passport-index-data)
   (MIT) — **usando su esquema, no sus valores**, que llevan nueve meses sin actualizar
   (ver `repos/foundations.md`). Receta en `compose/patterns.md` → Receta 9.

6. **Es la primera región fuera de la UE con ley de AI vinculante, y el calendario es de
   2026.** La **Ley Marco de AI de Corea del Sur entró en vigor el 2026-01-22**; la **Ley de
   Inteligencia Artificial de Vietnam rige desde el 2026-03-01**; y la Oficina Nacional de AI
   de **Malasia abrió consulta pública sobre un proyecto de ley de gobernanza de AI el
   2026-07-10**. Al mismo tiempo es la región con mayor despliegue medido — **79% de las
   empresas de travel de APAC ya usan AI y 97% planea usarla** (Expedia Group 2026). La
   combinación es poco común y define el encargo: **aquí el cliente ya tiene el agente en
   producción y lo que necesita es que sobreviva a una ley que llegó después.** Eso es
   trabajo de trazabilidad y de obligaciones fechadas — la Receta 9 — no un piloto nuevo.
   **Brecha medida, no silenciada:** no se encontró ningún repositorio de datos de vuelo
   específico de APAC con tracción; el plano de datos operativos de vuelo de esta KB
   (`repos/foundations.md`) es de origen europeo y norteamericano, y en APAC hay que asumir
   cobertura ADS-B de terceros o acuerdo con el operador local.


**Agregado en la tercera pasada del 2026-11-23 — el plano de pago agentic no mira a APAC, y eso
se registra como brecha, no como silencio.**

Se buscó específicamente cómo aterriza el pago agentic en los rieles domésticos que dominan la
región —el tipo de riel donde realmente se paga un viaje en China o India— y **no se encontró
ninguna fuente que lo trate**. Las cinco especificaciones del plano (`repos/foundations.md` →
*Plano de pago agentic*) son de origen estadounidense y están escritas alrededor de tarjeta y
stablecoin. **Ninguna documenta integración con los rieles de pago domésticos de APAC.**

**Por qué importa más acá que en ninguna otra región:** APAC es, por lejos, la región con mayor
adopción declarada de AI en travel de esta KB (**79% de las empresas de travel ya usan AI y 97%
planea hacerlo**, Expedia 2026). Es decir: **la región que más rápido va a pedir checkout
agentic es la que menos cubierta está por los protocolos que lo definen.** Para un engagement
APAC hay que asumir **integración con el proveedor de pago local como trabajo propio**, no como
algo que el protocolo resuelve — y presupuestarlo.

⚠️ **Esto es una brecha de búsqueda, no un hecho probado.** Significa "no se encontró
documentación", no "no existe". La verificación pendiente de mayor valor para APAC en el
próximo ciclo es ir a la documentación de los proveedores de pago dominantes de la región y
ver si publicaron soporte agentic.
**Agregado en la cuarta pasada del 2026-11-23 — visibilidad agentic: la región que etiqueta por
ley y que además escribe la herramienta.**

- **China etiqueta desde 2025 y fiscaliza en 2026.** Las medidas de etiquetado de contenido
  generado por AI están **vigentes desde el 2025-09-01** y exigen etiqueta **explícita e
  implícita** (la implícita va en los metadatos del archivo); la campaña **"Qinglang" de 2026**
  amplió la fiscalización *[fuentes secundarias de seguimiento regulatorio]*. Para un operador
  de travel que genera descripciones de destino o fotos de propiedad con AI para el mercado
  chino, **el etiquetado no es buena práctica: es requisito de publicación.**
- **Japón: *soft law*** con una ley marco que fija la estructura de política nacional, y
  propuestas legislativas para endurecerla sobre modelos fundacionales. **Singapur: no
  resuelto** — las fuentes se contradicen entre marcos voluntarios y un régimen de etiquetado
  obligatorio de dos niveles. **Se registra el conflicto en lugar de elegir una versión**;
  antes de comprometer alcance regulatorio en Singapur hay que confirmarlo contra la fuente
  oficial.
- **La herramienta del plano la está escribiendo APAC.** `yaojingang/GEOInflow` (MIT, 866★) y
  `GEORank` (Apache-2.0, 542★) —las dos piezas más estrelladas de analítica GEO self-hosted—
  se publican desde China, una de ellas junto al 北京日报社智源GEO. **Es el mismo patrón que la
  KB ya registró en el vertical: Asia tiene el código.**
- **Demanda que lo justifica:** 64% de los viajeros de APAC usa AI para planificar
  (Booking.com, enero 2026, 32.800 encuestados en 34 mercados); otra encuesta de la misma casa
  da 67%. *[cifras de proveedor — citar el rango y la fecha, no un número suelto]*

**Oportunidad:** *visibilidad con etiquetado nativo*. El pipeline de contenido que un cliente
de APAC necesita no es "generar descripciones": es **generar, etiquetar explícita e
implícitamente, y dejar registro**. Construirlo sobre GEOInflow/GEORank aprovecha herramienta
permisiva de la propia región.

#### Plano terrestre — medido el 2026-11-23

**Evidencia — la región con más pasajeros de tren del planeta y el piso de código más pobre.**

- **India:** `irctc api stars:>=20` devuelve **0**. No hay API pública oficial de IRCTC; lo que
  existe son *scrapers* comerciales de terceros que se promocionan explícitamente por saltear
  la cola de aprobación de IRCTC. El único MCP ferroviario de la región,
  `amith-vp/indian-railway-mcp` (28★), **no tiene ningún archivo de licencia** —declara MIT en
  `package.json`, que no es una concesión— y lleva **19 meses sin push**.
- **Japón:** `odpt tokyo transport open data` devuelve **0** repositorios con ese nombre. El
  perfil nacional GTFS-JP sí tiene actividad reciente pero minúscula: cuatro repos, **todos con
  0 estrellas**, el más reciente con push el 2026-11-23. Un repo del grupo mide justamente
  *"how often Japan's open GTFS bus timetables lapse"* — es decir, el problema medible de la
  región es la **caducidad de los feeds**, no su ausencia. Fuentes secundarias señalan además
  que el dataset oficial de JR East **excluye el Shinkansen**, y que el MCP comunitario japonés
  advierte en su propio README que su licencia MIT **no relicencia el dato del operador**.
  *[no verificado contra los portales de ODPT ni de JR East: no se consultaron en esta pasada.]*
- **Taiwán:** el repo mejor licenciado del plano terrestre de APAC es `SeanChangX/THSR-Sniper`
  (Apache-2.0 real, 38★) y **resuelve el captcha del operador por OCR**. Licencia impecable,
  comportamiento inadmisible en un entregable.
- **China y Corea: no examinados en esta pasada.** Se dice en vez de omitirse — 12306 y los
  agregadores locales son el mayor volumen ferroviario del mundo y esta medición no los tocó.

**Oportunidad:** *higiene y vigencia del feed antes que agente*. En Japón el trabajo con
demanda demostrada no es conversacional: es **monitoreo de caducidad y calidad de feeds
GTFS-JP**, construible sobre `MobilityData/gtfs-validator` (Apache-2.0, 434★) y la Mobility
Database (Apache-2.0, 354★). En India la oportunidad es **anterior al software**: no hay dato
oficial al que conectarse, así que el trabajo vendible es el acuerdo de acceso, y recién
después el agente.

⚠️ **Lo que no hay que prometer en APAC:** nada construido sobre `indian-railway-mcp` (sin
licencia) ni sobre THSR-Sniper (elude un control de acceso). Son los dos repos que un buscador
pone primero y los dos que no se pueden entregar.



#### Sexta pasada 2026-11-23 — adopción, regulación y el plano de emisiones

**Adopción: la región que más usa IA en viajes.** Booking.com mide **64% de los
viajeros de APAC** usando herramientas de IA al planificar o durante el viaje.
Del lado empresarial, el informe *Future of APAC Travel 2026* de Expedia
reporta **79% de las empresas de viajes de la región ya usando IA y 97%
planeando hacerlo**. Agoda ubica cerca del **63%** la intención de uso para el
próximo viaje. Son las tasas más altas de las cuatro regiones.

**Players.** Phocuswright describe a las OTA chinas posicionándose para
exportar su modelo mobile-first —contenido, pagos, partnerships y ahora reserva
asistida por IA— **a APAC primero**. Trip.com reporta un crecimiento interanual
de **~400% en volumen de órdenes asistidas por IA**. Fliggy publicó su skill
`flyai` para agentes.

**Regulación — brecha explícita, no silencio.** Las búsquedas de esta pasada
**no encontraron regulación de IA específica para viajes en APAC**. Lo único
cercano es una sanción del regulador de mercado chino (SAMR) a Trip.com Group
por infracción antimonopolio — que es **competencia, no IA**. Quien planifique
un engagement regional debe asumir **diversidad regulatoria por país** (China,
Japón, Singapur, India tienen marcos de gobernanza de IA distintos y en
movimiento) y resolverlo país por país, no con una política regional única.

**Emisiones — el calendario que se movió.** Singapur es el caso más concreto y
el más citado con fecha equivocada:

| Jurisdicción | Medida | Fecha real |
|---|---|---|
| **Singapur** | Objetivo SAF del 1% | **Movido de 2026 a 2027** |
| **Singapur** | Tasa al pasajero que lo financia | Billetes vendidos desde **1 oct 2026** |
| **Singapur** | Primer uplift de SAF | Objetivo **mediados de 2027** |
| **Japón** | 10% de SAF para vuelos de salida | **Objetivo a 2030**, detalles de aplicación aún en desarrollo |

⚠️ La tasa al pasajero de Singapur **empieza antes que el mandato de
combustible**: hay más de medio año en que el billete ya la cobra y el SAF
todavía no vuela. Eso es un problema de **explicabilidad en el punto de venta**
—por qué el billete subió sin que cambie nada visible— y es exactamente el tipo
de cosa que un agente tiene que poder responder con una cita, no con una
estimación.

#### Séptima pasada 2026-11-23 — plano de accesibilidad

**Regulación.** Japón: la reforma de la *Act for Eliminating Discrimination
against Persons with Disabilities* volvió **obligatorio** para empresas
privadas, desde el **1-04-2024**, el ajuste razonable a pedido de la persona —
antes era deber de mejor esfuerzo. Alcanza la relación con clientes, no sólo
con empleados (Libro Blanco de la Oficina del Gabinete). **No se encontró guía
específica para hoteles** en los resultados; el lugar a revisar es MLIT.

**Brecha escrita.** No se encontró, para este plano, regulación de
accesibilidad digital o física específica de viaje en **Australia, Singapur,
India, Corea ni China** con las búsquedas de esta pasada. **No significa que
no exista**: significa que esta sesión no la encontró y no la afirma.

**Oportunidad.** El ajuste razonable japonés es **a pedido y tras diálogo**:
el sistema tiene que poder **recibir** el pedido de accesibilidad del huésped
en la reserva y llevarlo hasta la operación. Eso es exactamente lo que
`AccessibilityRequirement` y `DisabilityServices` de OpenTravel modelan y lo
que un agente conversacional puede capturar bien — siempre que no lo resuma en
texto libre.

*Agregado en la octava pasada del 2026-11-23 — plano de la reseña:*

**Regulación — y es la región que regula la reseña por un eje distinto al europeo.**
- **China, jun-2026:** reglas conjuntas del regulador del ciberespacio y el de mercado sobre
  reseñas engañosas en redes sociales. Dos obligaciones de diseño: la reseña que **incluye
  enlace de compra debe marcarse como publicidad**, y el creador debe **declarar cuándo la
  reseña se apoya solo en experiencia personal**. Además, las afirmaciones de función,
  rendimiento y calidad deben estar **ensayadas por instituciones acreditadas** contra norma
  nacional. *[encuesta CCA 2023, citada en la cobertura]* 55,7% de las cuentas de reseña
  difuminaban la frontera entre reseña y promoción y 35,7% eran sospechadas de fabricar
  contenido.
- **Corea del Sur, jul-2026:** la ley de redes de información y comunicaciones revisada obliga
  a plataformas como **Naver y Kakao** a ofrecer vías de denuncia de información falsa o
  manipulada y a **publicar informes de transparencia cada seis meses**. Sumado al etiquetado
  de AI generativa vigente desde ene-2026.
- **Japón:** **no se encontró norma vinculante sobre reseñas falsas**; las guías de AI siguen
  siendo voluntarias. **Se escribe la ausencia**: es la jurisdicción donde el argumento
  comercial tiene que ser reputacional, no de cumplimiento.

**Oportunidad.** El eje chino —**divulgación**, no detección— es el más barato de implementar y
el que ningún producto occidental trae de fábrica: **etiquetar el origen y la base de cada
reseña y de cada resumen** (experiencia propia / incentivada / con enlace comercial). Es
metadato, no modelo. Y el informe semestral coreano convierte la traza de la Receta 23 en un
**entregable periódico contratable**, no en un proyecto de una vez.

#### Plano del equipaje — APAC (2026-11-23)

**La única región donde el rastreo de equipaje es una obligación regulatoria nacional — y no
existe una sola capa abierta para cumplirla.** Es la contradicción más fuerte que esta KB midió
en nueve planos de este vertical.

| Elemento | Qué dice | Confianza |
|----------|----------|-----------|
| Mandato CAAC (China) | **RFID obligatorio** para aeropuertos con más de **10 millones de pasajeros/año**, implementación originalmente apuntada a 2021 | Fuente secundaria |
| Expansión posterior | La política se amplió a **todas las rutas domésticas** y a aeropuertos regionales **pequeños y medianos** | Misma fuente secundaria |
| Texto regulatorio de la CAAC | Pide *"new technologies on baggage tracking"* y **"establish a whole-process tracking mechanism for checked baggage"** | Citado del propio texto de la CAAC |
| Capa abierta disponible | `rfid asset tracking stars:>=50` → **0 repos en todo GitHub** | Medido |

**Hay mandato y no hay código.** Un operador chino obligado a rastrear por RFID no tiene ninguna
opción open source con tracción: compra a proveedor o construye desde cero. En términos de la ley
estructural de esta KB, es el caso más puro de *el piso open source cubre la matemática y se
detiene en el compromiso* — solo que acá ni la matemática está cubierta.

**Y la región con el equipaje mejor manejado del mundo:** SITA mide en Asia-Pacífico la **tasa más
baja (3,41 por 1.000)** y el **costo más bajo por pieza (USD 210)**. Es el contraejemplo que
conviene tener a mano: la región con el mandato más duro tiene también el mejor desempeño, lo que
sostiene el caso de negocio del rastreo mucho mejor que cualquier proyección de proveedor.
(**Ojo:** esta cifra de 3,41 es la candidata más probable a ser el "3,4 global" discrepante
registrado arriba en *El costo del equipaje*.)

**Adopción de la Resolución 753, con las dos cifras que circulan y que no son comparables:**

- Un resumen basado en SITA dice que el rastreo bajo la Resolución 753 **superó el 50% de la
  industria**, con cumplimiento total apuntado a **2027**.
- Una cifra más antigua de una encuesta de IATA citada por un proveedor dice que **44%** de las
  aerolíneas lo tenían plenamente implementado y **41%** en progreso.
- Adopción de RFID específicamente: **27% general, 54% en mega aeropuertos**.
- **Miden cosas distintas en años distintos. No se restan ni se comparan.**

**India — la brecha, escrita en lugar de omitida:** se buscó una regla de la **DGCA** de 2026
sobre rastreo de equipaje y **no existe en las fuentes consultadas**. Lo que devuelve la búsqueda
de DGCA y equipaje son **baterías de litio** (celdas de 2 a 100 Wh en cabina con aprobación de la
aerolínea; bajo 2 Wh prácticamente sin restricción, consistente con el marco IATA), y de fuente
secundaria. **India tiene el crecimiento de tráfico y no tiene la norma de custodia.**

**Otros datos de la región:** el aeropuerto de Bangkok introdujo **inspecciones manuales de
equipaje desde el 16-oct-2026** (es control de seguridad, **no** rastreo — no mezclarlos).
Booking.com mide entre **60% y 67%** de viajeros APAC usando IA para planificar según el estudio;
Criteo señala a la región con **la mayor adopción de planificación de viaje asistida por IA de
punta a punta**. Las OTA chinas están exportando sus ecosistemas mobile-first con IA al resto de
Asia-Pacífico; Fliggy lanzó su *AI agent travel skill*. El regulador de mercado de China determinó
que **Trip.com Group violó la ley antimonopolio** — no es específico de IA, pero pesa sobre el
poder de plataforma en la región.

**Oportunidad Globant en APAC, este plano:** **la capa de cumplimiento de la Resolución 753 para
un operador con mandato CAAC.** Es el único lugar del vertical donde el comprador tiene una
obligación legal, ningún open source con tracción para cumplirla, y un KPI publicado contra el que
medirse. `jetway` (MIT) aporta el modelo de mensaje y de expediente; el lector RFID y el AODB no
existen abiertos y hay que integrarlos o construirlos — **y eso hay que decirlo en la propuesta,
no después**.


#### El plano del precio — APAC (2026-11-23, décima pasada)

**APAC es la única región del mundo que ya multó a una empresa de viajes por sus algoritmos de
precio.** En los nueve planos anteriores de este KB, APAC aportaba un mandato técnico (RFID de la
CAAC) o un estándar; acá aporta jurisprudencia aplicada con cifra.

| Elemento | Dato | Fuente |
| --- | --- | --- |
| Norma de plataforma | *Internet Platform Pricing Conduct Rules*, emitidas por tres organismos en **diciembre de 2025** | Resúmenes legales (stellagent, lome.legal) |
| En vigor | **2026-04-10**, por un plazo de **cinco años** | ídem |
| Qué prohíbe | Recortes de precio forzados; compromisos obligatorios de «precio más bajo de internet»; igualación automática de precio obligatoria; y **discriminación de precio basada en dato no divulgada** | ídem |
| Medidas de comercio online | SAMR + Administración del Ciberespacio; en vigor a comienzos de **febrero de 2026**; prohíben usar big data para precio discriminatorio **contra clientes frecuentes** | Global Times |
| Base de privacidad | PIPL **art. 24**: prohíbe la diferenciación injustificada en condiciones de transacción | Yucheng IP |
| Enforcement travel | SAMR abre investigación antimonopolio a **Trip.com** en **enero de 2026** | SCMP |
| La decisión | Reportada con fecha **2026-07-25** y multa de **RMB 5.200 millones**: abuso de posición dominante por **imponer exclusividad y paridad de precio a los hoteles mediante algoritmos** y herramientas de ajuste automático | Slaughter and May (título), SCMP |
| Norma sectorial | Un aviso del mercado turístico nombra explícitamente la discriminación de precio por big data, junto con publicidad falsa y regulación de OTA | lexchina |

> `www.slaughterandmay.com` **no resuelve desde esta red**; la cifra de RMB 5.200 millones y la
> fecha del 2026-07-25 vienen del título del artículo tal como lo devolvió el buscador y de la
> cobertura de SCMP, **no de la decisión de SAMR leída**. Se registra como secundario coincidente.

**Lo que esta decisión le hace a una arquitectura, y es concreto.** La conducta sancionada no fue
«cobrar distinto»: fue **imponer paridad de precio a los hoteles por algoritmo**. Es decir, la
cláusula de paridad —que en EMEA ya venía cayendo por vía de competencia— en China quedó sancionada
*como ejecución algorítmica*. Para quien construye una plataforma de distribución, el efecto es que
la paridad deja de ser una regla de negocio configurable y pasa a ser **una conducta que el código
ejecuta y que un regulador puede leer en el código**. El repo que monitorea paridad
(`mtnrabi/travel-agent-skills`, MIT) deja de ser una herramienta comercial inocente y pasa a ser,
en esta jurisdicción, un registro de conducta.

**Lo que la región aporta además, y que no es regulación:** el único *skill* de precio dinámico
permisivo y con tracción real que encontró esta pasada es de una empresa taiwanesa —
`asgard-ai-platform/skills`, MIT, **249★**, categoría interna «WP-39 定價演算法». El precio también
se está distribuyendo como *skill*, igual que el inventario en la tendencia 7 de este KB.

**Adopción, con la cautela de siempre:** 64% de los viajeros de APAC usa AI al planificar o durante
el viaje (Booking.com); del lado empresa, Expedia reporta 79% ya usando y 97% planeando usar
(**ambos estudios de marca**). Trip.com reporta ~+400% interanual en volumen de órdenes asistidas
por AI en TripGenie (dato de la propia compañía).

**Oportunidad Globant en APAC, este plano:** la **aserción de no-paridad y no-discriminación como
salida del motor**, no como política escrita. Un operador que vende en China necesita poder mostrar,
por transacción, que el precio no se fijó por frecuencia del cliente y que no se impuso paridad al
proveedor. Eso es un artefacto de datos derivado del mismo evento de precio que alimenta Nueva York
y la CRD — y es la pata que convierte la Receta 30 en una sola pieza de cuatro salidas.


#### Comprobante fiscal — la región donde no facturar bien cuesta crédito fiscal (undécima pasada, 2026-11-23)

**Evidencia.** Todas las fechas de cobertura secundaria, **no de los textos oficiales de CBIC,
IRAS o LHDN**:

| Jurisdicción | Estado | Detalle |
| --- | --- | --- |
| **India** | Vigente | Facturación con turnover ≥ **INR 5 crore** debe registrar cada factura B2B en el IRP y obtener **IRN + QR**. ⚠️ **Sin IRN válido, India niega el crédito fiscal (ITC)**: la factura mal emitida aumenta el impuesto a pagar, no sólo incumple |
| **Singapur** | En despliegue | **2026-04-01**: todos los nuevos registrados voluntarios de GST envían los datos de factura a IRAS por **InvoiceNow**. Extensión por tramos a **todos** los registrados hasta **abril de 2031** |
| **Malasia** | Vigente, por tramos | **MyInvois** desde agosto de 2024 para los más grandes; **desde enero de 2026** para los de facturación anual sobre **RM 1 millón**. Modelo de reporte **en tiempo real con validación de LHDN** |

**El hecho travel-específico de la región.** Según un blog sectorial indio (⚠️ secundario, conviene
confirmar con CBIC/GSTN): en hoteles, **la reserva corporativa B2B y la factura de banquetes a una
empresa sí llevan e-invoice**, mientras que **la cuenta B2C del huésped particular no**. Es decir:
el mismo hotel, el mismo día, emite dos tipos de documento según quién sea el comprador — y **el
agente que reserva es el que define cuál de los dos va a salir**, porque es quien pasa (o no) el
GSTIN del comprador.

**Lo que hay de código, y es poco para el tamaño del mandato.** Dos MCP de la familia
(`mcp-einvoicing-in`, 1★, y `mcp-invoicenow-sg`, 0★, los dos Apache-2.0, push del 2026-11-21/22) y
`ansh-devs/zoho-books-sdk` (MIT, 1★, 2026-11-06) que incluye GST e IRN. **De Malasia (MyInvois) no
se localizó ninguna biblioteca ni MCP open source**: es el mandato más agresivo de la región —
validación en tiempo real— y **la región no tiene capa open source propia que lo cubra**. Gap
declarado.

**La oportunidad.** El argumento comercial de APAC no es compliance, es **dinero**: en India, una
factura sin IRN válido **no es un incumplimiento formal, es crédito fiscal perdido**. Eso convierte
el adaptador de identidad fiscal en la reserva (Receta 31) en un caso de negocio aritmético, igual
que los USD 260 por pieza del plano del equipaje: el GSTIN que el agente no pasó se paga en ITC
negado. Y el motor de validación en tiempo real que Malasia exige es la variante de la Receta 32
con el estado *«aceptado por la autoridad»* como requisito previo a confirmar la operación.

**Gaps declarados de la región:** no se localizó fuente sobre cómo afecta el mandato a hoteles o
agencias de viaje **de Singapur o de Malasia** en particular, ni material sobre la conciliación
transfronteriza de una factura de viaje india facturada a Singapur o Malasia. No se localizó
biblioteca open source de MyInvois. **Las tres ausencias están escritas, no silenciadas.**

**El plano del seguro en APAC (2026-11-28, duodécima pasada): la región con la regla más dura del
mundo para un flujo agentic — y la única que ya envió código vertical.**

**India: la norma más específica del planeta para un agente que reserva.** La circular de **IRDAI
vigente desde el 1-10-2019** (dictada bajo el art. 34(1) de la Insurance Act, 1938) establece que
los portales y apps de viaje:
- **no pueden traer la cobertura preseleccionada** — el *pre-selection of policy* está prohibido;
- deben ofrecer **opt-out / deselección antes de concluir la transacción**;
- deben mostrar **nombre de la aseguradora y monto de prima** como costo de la cobertura, **y la
  tasa de impuesto aplicable**;
- para viaje **doméstico**, no pueden cobrar prima con más de **90 días** de anticipación al inicio
  del riesgo (para **internacional** esa restricción **no** aplica, y la cobertura al exterior
  puede emitirse en cualquier momento).

Es la única jurisdicción medida en esta KB donde **la regulación dicta la interfaz**, no el
resultado. Un agente que «ayuda» agregando la cobertura por conveniencia **incumple por diseño**.

⚠️ **Y un segundo límite indio que un agente puede violar sin saberlo:** la compra de seguros de
aseguradoras del exterior por residentes en India **está prohibida**, salvo aprobación general o
específica del RBI (guía Chambers 2026). Un agente que derive a un viajero indio a una aseguradora
extranjera puede estar empujando una operación de **control de cambios**, no sólo una venta no
licenciada.

**Siniestralidad medida (la única del plano, y de un solo proveedor):** siniestralidad incurrida de
viaje al exterior en India **66,35% (2021) → 41,59% (2023) → 49,45% (2025)**; doméstico cerca del
**11,62%** *(**[sin verificar]** — un único vendor)*.

**Singapur y Japón, con sus contradicciones declaradas.** El **MAS** publicó sus **Guidelines on
Artificial Intelligence Risk Management el 7-10-2026**, y cubren explícitamente **AI convencional,
generativa y agentes de AI**, con enfoque basado en riesgo y la expectativa de distinguir de forma
documentada la asistencia rutinaria de la decisión de alto impacto. ⚠️ **Las fechas de exigibilidad
se contradicen entre fuentes** (una dice vigencia 7-10-2027; otra, cumplimiento desde octubre de
2027 e implementación plena en octubre de 2028), y **no se pudo determinar** si reemplazan, enmiendan
o conviven con los principios **FEAT de 2018**. La **FSA japonesa** publicó el **AI Discussion Paper
v1.1 el 3-3-2026**; el documento está en japonés y **no se localizó su contenido sobre distribución
de seguros**: se reporta su existencia, **no su contenido**.

**La región que ya envió código vertical, y es el hallazgo de la pasada para APAC.** Tres de los
repos más relevantes del plano son de APAC:
- `10Life/10life-travel-mcp` (Hong Kong, 2026-10-22): comparador single-trip **read-only**, el más
  explícito del mundo en autolimitarse («premiums and scores are indicative, **the product page is
  the authority**»), prohíbe PII en el parámetro de razón de llamada y topea en 5 planes por
  respuesta. ⚠️ **sin archivo de licencia**, y es un manual de conexión a un endpoint remoto.
- `kentaroajisaka/labor-law-mcp` (Japón, **MIT, 67★ 8f**): el MCP de seguros **más estrellado que
  existe**, y **no sirve un producto: sirve la ley** (derecho laboral y de seguridad social, API
  e-Gov y 通達 del MHLW). La forma que gana tracción es *el agente consulta la regla*.
- Dos *Agent Skills* MIT en chino (`Zenine/china-family-insurance` 2026-11-20,
  `xuyue9129-ctrl/medical-insurance-product-research` 2026-10-28), los dos **autolimitados en el
  README** y el segundo con **SHA256 y grado de evidencia A/B/C/D** por documento.

**Lo que se mueve en producto.** **Southern Cross Travel Insurance (Australia/Nueva Zelanda)** paga
un voucher de **NZ$50 por viajero asegurado con demora de 2 horas y sin radicar reclamo**, y reportó
que en sus primeros tres meses **cerca de 200 vuelos** cruzaron el umbral entre julio y septiembre
de 2026.

**La oportunidad.** APAC es donde el entregable es **la interfaz, no el modelo**: el widget de
*ancillary* que cumple la regla india (nada tildado, tres datos visibles, opt-out antes del botón
final) es la **Receta 35, paso 2**, y es replicable a cualquier OTA de la región. Y el pipeline de
investigación de producto con evidencia hasheada —el patrón del skill chino— es la pieza de método
que la región ya probó y que ningún competidor occidental está copiando.

**Gaps declarados de la región:** no se midió el seguro de viaje de **China continental** desde la
óptica de las grandes OTA (Trip.com/Fliggy); no se localizó material sobre **Malasia, Indonesia,
Tailandia ni Corea** en este plano; y de la FSA japonesa se tiene la existencia del documento y no su
contenido. **Las cuatro ausencias están escritas, no silenciadas.**


#### Plano de la unidad regulada — APAC (2026-11-28)

**APAC es la región donde la obligación es más explícita sobre el número en el anuncio, y donde
apareció lo único parecido a una herramienta abierta de tasa turística en el mundo.**

**Australia (NSW) — el régimen mejor documentado del plano.** El **STRA Register** se tramita en el
**NSW Planning Portal** y lo administra el *Department of Planning, Housing and Infrastructure*.
Según el listado oficial de ABLIS: **A$ 65 de solicitud y A$ 25 de renovación** para 2026-27. El
registro **dura un año y se renueva anualmente**, y en el trámite se **declara cumplimiento de
seguridad contra incendios**. **Hospedado** (el dueño vive en la propiedad): **sin tope de días**.
**No hospedado** en Greater Sydney: **180 días por período de registro de 12 meses**. El **ID de
registro debe figurar en todos los anuncios de todas las plataformas**, y existe un **NSW STRA
Exclusion Register** que puede excluir del mercado **hasta cinco años**. A noviembre de 2026 **no se
había anunciado** un *short-stay levy* y el tope de 180 noches **seguía sin cambios**; la City of
Sydney pidió revisar prohibiciones en suburbios de baja vacancia. ⚠️ La mayoría de estas fuentes son
blogs comerciales: **confirmar tasas y topes en el NSW Planning Portal**; sólo la cifra de tasas
viene del listado oficial de ABLIS.

**Japón — notificación, no licencia, y el tope como dato de negocio.** El régimen *minpaku* (*Private
Lodging Business Act*) funciona por **notificación** ante la autoridad local, no por licencia, a
cambio de un **tope de 180 noches al año** que **los gobiernos locales pueden reducir**. El **número
de registro debe aparecer en cada anuncio** (Airbnb, Booking.com y sitio propio). Si el dueño no
reside en o cerca de la propiedad, la operación requiere un **住宅宿泊管理業者** (gestor minpaku
licenciado). Multas reportadas de **hasta ¥1.000.000** por infracción.

⚠️ **Lo que NO se pudo confirmar sobre Japón, y se reporta como no confirmado:** que desde **julio de
2026** los municipios puedan restringir el minpaku a **cero días** en zonas específicas; que **Osaka**
—que concentraba más del 90% de las noches de minpaku de zona especial— **dejara de aceptar nuevas
solicitudes el 2026-05-29**; y que un **sistema nacional entrara en línea en abril de 2026**. Las
tres afirmaciones vienen de **blogs**, no de la Japan Tourism Agency ni del MLIT. Son relevantes y
**hay que verificarlas en la fuente oficial antes de usarlas**.

**El único activo abierto de la región, y del plano:**
[`benstaydev/japan-stay-tax`](https://github.com/benstaydev/japan-stay-tax) (**MIT**, 1.069 B, 1★,
commit **2026-11-03**) calcula el **impuesto de alojamiento japonés (宿泊税)** para cualquier
municipio: Tokio, Osaka, Kioto, Niseko y 20+. Es **lo más parecido a una librería de tasa turística
que existe en abierto en cualquier región**, y tiene **un solo autor y una estrella**: sirve como
punto de partida y **no como dependencia de producción**.

**El otro repo de la región:** [`senatroxx/OpenKos`](https://github.com/senatroxx/OpenKos)
(**Apache-2.0**, 130★, commit 2026-09-28), gestión de *kos* indonesios — **el único repo del plano
pensado desde APAC**, y su modelo de alquiler urbano por habitación se parece más al alquiler
latinoamericano que un PMS hotelero. Y `topic:minpaku` tiene **3 repos en total** en todo GitHub:
el calculador MIT, una demo Apache-2.0 **autodeclarada «portfolio»** y un mapa de zonificación **sin
licencia**.

**La oportunidad:** APAC es la región donde **«el ID debe figurar en cada anuncio» está más
claramente escrito** (NSW y Japón lo dicen los dos), y donde el tope de días convierte el
cumplimiento en **un problema de conteo**, no sólo de identidad: 180 noches por período de registro
es aritmética auditable sobre el calendario que
[`Gribadan/RentTools.io`](https://github.com/Gribadan/RentTools.io) (MIT) **ya sincroniza**. Es el
encaje más limpio entre una obligación y un repo permisivo vivo en todo el plano.

**Lo que NO se examinó:** Corea del Sur, Tailandia, Singapur, India, y el resto de los estados
australianos (Victoria aplicó un *levy*; no se midió). **Brecha de cobertura declarada.**

#### Plano de la tripulación — APAC (2026-11-29, decimocuarta pasada)

**La región que tiene la obligación, la fiscalización, la crisis y el comprador — y cero código
abierto.** Es la inversión regional más fuerte medida en este plano, y repite por tercera vez la
regla de esta KB de **no heredar la postura regional** del supuesto «NA adelante, APAC detrás».

**India es el comprador más claro del mundo para este plano.** Las reglas revisadas de **FDTL** de la
DGCA (CAR Sección 7, Serie J, Parte III) se desplegaron **en dos fases**, y la **fase 2** detonó la
crisis de **IndiGo** de diciembre de 2025 descrita en la sección de cifras. El núcleo del cambio es
el **descanso semanal** —reportado en **48 horas** para pilotos— junto con límites más estrictos de
**aterrizajes nocturnos** (reducidos de seis a dos o tres) y una definición de servicio nocturno
entre **medianoche y las 06:00**.

**La postura del regulador después de la crisis, que es la que define la oportunidad:** la DGCA
declaró ante el **Tribunal Superior de Delhi** (enero de 2026) que el **descanso semanal obligatorio
no fue relajado para ninguna aerolínea**, que el descanso del piloto es **no negociable**, y que las
exenciones concedidas fueron **específicas y acotadas en el tiempo** (IndiGo las pidió hasta el
**10 de febrero de 2026**) frente a una petición judicial que sostenía que las reglas habían quedado
en suspenso. Se reportó además una **auditoría de las exenciones FDTL** de las grandes aerolíneas de
cara a la programación del verano de 2026.

**Lectura comercial:** el regulador **no cedió** en el núcleo y el ministro atribuyó el problema a la
planificación de una aerolínea concreta, no a la norma. Eso convierte el encargo en **ejecución y
trazabilidad**, no en *lobby* ni en flexibilización.

**Australia:** **CAO 48.1 Instrument 2019, Compilation 3** (2-dic-2021, F2021C01239, 79 páginas), con
apéndices operacionales y provisiones de FRMS; el apéndice 2 (multipiloto excepto instrucción)
incluye su tabla de FDP máximo. ⚠️ **El registro federal no lista descarga XML**: sólo PDF y DOCX.
**La ley de APAC no es legible por máquina**, al revés que EMEA y NA: para Australia hay que extraer
de documento, y eso es trabajo cotizable que en Europa no existe.

**Lo que no se midió y se declara:** **China (CCAR-121) no se buscó en esta pasada.** No es un cero,
es un no medido. La cabeza del sub-plano asiático en código abierto tampoco se localizó: `EASA FTL`
= 7 repos y ninguno es de autoría o jurisdicción asiática.

⚠️ **Fechas de fases de la DGCA tomadas de fuentes secundarias** (1 de julio y 1 de noviembre):
dirección defendible, texto del CAR no leído. Se cita como reportado, no como verificado.



#### Custodia del dinero anticipado — APAC (2026-11-29, decimoquinta pasada)

**La única región del mundo que BORRÓ su protección.** Conviene decirlo en esos términos porque
cambia la conversación comercial: en APAC el riesgo de insolvencia del organizador lo lleva hoy
el viajero y el agente, no un fondo.

**Australia:**

| Hecho | Detalle | Fecha |
|---|---|---|
| Travel Compensation Fund (TCF) | **Abolido.** Membresía era obligatoria para agentes licenciados | 2014 (reclamos sólo por viajes pagados antes del 1-07-2014; liquidación hacia fines de 2015) |
| Reemplazo | ATIA anunció rebranding de ATAS a «ATIA accredited» con un esquema para tapar el hueco del TCF, que **«apuntaba a estar operativo»** para su año fiscal 2026 | desde el 1 de abril |
| ¿Arrancó? | **No encontramos ninguna fuente que lo confirme.** Se declara como incógnita, no como hecho | al 2026-11-29 |
| Colapso Traveldream | Administradores reportaron que los clientes difícilmente recuperen su dinero; habría tomado dinero estando insolvente | 2025 (sept.) |
| Colapso AVG Travels | Pedidos públicos de **reinstaurar** un esquema nacional de protección | junio de 2026 |
| Situación actual | Sin fondo nacional. Recursos del viajero: *chargeback*, seguro de viaje, y reclamo al liquidador | 2026 |

**La consecuencia de producto para un cliente australiano:** como no hay fondo, el único
mecanismo de recupero realmente disponible es el **chargeback**, que vive en el plano de pago
(pasada 3) y tiene **plazos propios que corren desde la fecha de transacción, no desde la fecha
de viaje**. Para un viaje comprado con 10 meses de anticipación, el plazo de chargeback puede
**vencer antes de la salida**. Ese cruce —plazo de chargeback contra fecha de viaje— es un
cálculo, es vendible, y no lo vimos implementado en ningún lado. Es la oportunidad concreta de
la región en este plano.

**Japón: HUECO DE COBERTURA DECLARADO, no baja actividad.** Japón opera un sistema maduro de
registro y depósito de agencias de viaje bajo su Travel Agency Act (con JATA en el circuito).
Buscamos y **no encontramos** ni la obligación fechada de 2026-27 ni herramientas. Una pasada
futura debe leer fuentes de gobierno japonesas directamente. **No se afirma nada sobre Japón en
esta pasada.**

**No examinado, y se dice:** Singapur (TASOA), India, China, Corea del Sur, Nueva Zelanda. Cero
búsquedas. No hay base para afirmar nada sobre esas jurisdicciones.

*Agregado el 2026-11-30 — decimosexta pasada, plano del deber de cuidado:*
- **Acá está el deber extraterritorial más explícito que medimos en toda la KB, y cambia el alcance
  técnico del proyecto.** Bajo la *Work Health and Safety Act 2011* de Australia, los deberes del
  **PCBU** y la **debida diligencia del «officer»** respecto de trabajadores **en el exterior** son,
  según guía de **Comcare**, **idénticos** a los de trabajadores en el país; el deber alcanza además
  a **toda otra persona afectada por el trabajo** (la propia guía marca como poco claro hasta dónde
  llega respecto de la familia acompañante), y los *officers* pueden enfrentar **responsabilidad
  penal**. El límite territorial real pasa por que exista **conexión suficiente** entre el negocio
  conducido en Australia y la actividad del empleado afuera.
  **Consecuencia de diseño, directa:** para un cliente australiano **el sistema debe ser global
  desde el día uno**, no desplegarse país por país. *[la guía de Comcare citada es de 2015 —
  verificar texto vigente y diferencias estatales (Victoria y WA no estaban en el modelo) antes de
  cotizar.]*
- **Código disponible y colocado, y es la región mejor servida después de EMEA:**
  [`...qld-bushfire-alert-client`](https://github.com/exxamalte/python-georss-qld-bushfire-alert-client)
  (incendios de Queensland) y [`...wa-dfes-client`](https://github.com/exxamalte/python-georss-wa-dfes-client)
  (bomberos y emergencias de Western Australia), ambos **Apache-2.0** y con push de julio-2026; más
  [`infoBMKG/data-cap`](https://github.com/infoBMKG/data-cap) (MIT), alertas **CAP** de la agencia
  meteorológica de Indonesia.
- **⚠️ Dos bajas que hay que saber antes de prometer cobertura APAC:**
  [`exxamalte/python-georss-tfs-incidents-client`](https://github.com/exxamalte/python-georss-tfs-incidents-client)
  (Tasmania Fire Service) está **ARCHIVADO**; y
  [`kevle1/smartraveller-api`](https://github.com/kevle1/smartraveller-api) —que envolvía los avisos
  del **DFAT australiano**, o sea el Estado con el deber más explícito— está **ARCHIVADO y sin
  licencia**. **Era el repo más on-plane de todo el plano y es inutilizable por las dos razones a la
  vez.**
- **Regulación de AI, que es real pero de otro eje:** la ley integral de AI de **Vietnam** rige desde
  el **1-mar-2026**; la **AI Basic Act** de **Corea del Sur** está activa. Ninguna de las dos es de
  deber de cuidado — se registran para no confundir ejes. En competencia, el regulador chino
  sancionó a **Trip.com Group** por infracción antimonopolio *[monto reportado ~US$763M, fuente
  única]*.
- **Contexto de adopción:** Booking.com da **64% de viajeros APAC usando AI** al planificar o en
  viaje; Expedia reporta **79% de las empresas de viaje de la región usando AI hoy y 97% con
  intención**. *[encuestas de proveedores con metodologías distintas: usar como dirección, no como
  magnitud.]* **El contraste con los 0 agentes de este plano es el argumento de venta.**


#### Liquidación interlineal — APAC entró a la cámara por la divisa, y es un hecho con fecha (2026-11-30)

Decimoséptima pasada. La noticia de APAC en este plano es pequeña de enunciado y grande de
consecuencia.

- **Diciembre de 2025: la ICH incorporó el yuan (CNY) como su octava divisa de liquidación.** Es el
  hecho duro y fechado de la región. Una divisa nueva en una cámara de compensación no es cosmética:
  cambia el neteo, cambia la exposición y cambia la tabla de conversión que usa cada participante
  (con la regla del mes anterior, ver EMEA).
- **El crecimiento está acá.** Las aerolíneas de Asia-Pacífico tuvieron el crecimiento de pasajeros
  más fuerte de 2025, con tráfico internacional **+10,9 %** interanual. La previsión de IATA de
  diciembre de 2025 proyecta **+4,9 %** de RPK global en 2026, **liderado por APAC con +7,3 %**, por
  el impulso económico de **China, India y Vietnam**. Más tráfico internacional en una región con
  muchos operadores es, mecánicamente, **más interlineal**: es la región donde el volumen del plano
  crece más rápido.
- **Hueco declarado, con el falso positivo escrito para que nadie lo repita.** Se buscó
  específicamente cómo aplica el **GST de India** a la facturación interlineal y si China adoptó un
  arreglo relacionado, y **no se encontró nada del plano**. Lo que devuelven las búsquedas son las
  **«Goods and Services Tax Settlement of Funds Rules, 2026»** de India (notificadas en marzo de
  2026), que son el **reparto de recaudación de GST entre el Centro y los estados** — *settlement*
  en sentido fiscal-federal, **no** liquidación interlineal aérea. **Es una colisión de vocabulario
  y hay que saltearla.** Tampoco se obtuvo desglose de la ICH por país para India, China o Japón.
- **Y el antecedente regulatorio que esta KB ya tenía:** la pasada 14 encontró que **APAC tiene el
  comprador más claro del mundo** en cumplimiento de tripulación, porque la DGCA no cedió tras la
  crisis de IndiGo. El patrón se repite: APAC es la región donde el regulador aéreo **ejecuta**.
- **Dónde vende Globant.** Multi-divisa. Un neteo con ocho divisas y tasas del mes anterior es
  exactamente el problema que resuelve
  [`antoniokuo/fx-multilateral-netting-engine`](https://github.com/antoniokuo/fx-multilateral-netting-engine)
  —grafos, multi-parte, multi-divisa— **y ese repo no tiene archivo de licencia**, así que sirve
  como referencia de diseño y no como dependencia. El motor que sí se puede usar es
  [`SetOff-Org/setoff-engine`](https://github.com/SetOff-Org/setoff-engine) (Apache-2.0).
#### Crucero y pasajero marítimo — la región que crece con dinero público y donde no se encontró regulación propia del plano (2026-12-01, decimoctava pasada)

**Lo que sí se verificó: el crecimiento, y viene con subsidio estatal explícito.** Singapur es
el caso más claro: Royal Caribbean pasa el *Navigator of the Seas* a **puerto base todo el año
de octubre de 2026 a octubre de 2027**, y Princess suma **tres buques entre 2027 y 2030**
apoyada por el **Cruise Development Fund del Singapore Tourism Board** — un fondo público
nombrado como motor de la decisión. *Diamond Princess* y *Sapphire Princess* hacen base allí
desde fines de 2026 a principios de 2027. Japón: *Diamond Princess* con itinerarios de **9 a 20
noches** en 2026 y dos buques previstos para 2027. China y Hong Kong: *Spectrum of the Seas*
desde Shanghái y Hong Kong hacia Japón, Corea del Sur y Vietnam, y *Star Voyager* vuelve a Hong
Kong para la temporada de base 2026.

**El hueco informado, y es el más grande de las cuatro regiones en este plano.** Se buscó
regulación de crucero propia de APAC y **no se encontró una sola fuente autoritativa**. Las
únicas afirmaciones específicas que aparecieron —certificaciones de preparación portuaria en
Japón, simplificación de visa para pasajeros de crucero— **vienen de una página de market
research** y **no son citables**. Una nota de un sitio de viajes recomienda verificar categorías
de entrada y límites de estadía en itinerarios multi-puerto de Japón, que es consejo razonable y
no una norma. **No se encontró nada sobre reglas chinas de crucero vigentes.**
=> Este bloque dice lo que no sabe: **APAC crece en este plano sin que esta KB haya ubicado su
marco regulatorio**, y eso es un riesgo para una propuesta, no una ausencia de riesgo.

**El dato regulatorio de la región que sí tiene fuente, y conviene no confundirlo:** el regulador
de mercado chino multó a **Trip.com con 763 M USD el 2026-07-27** por infracciones
antimonopólicas. Es **competencia, no IA y no crucero** — se anota porque aparece en toda
búsqueda de regulación APAC de viajes y se presta a ser citado fuera de lugar.

**Lo que sí ordena la oportunidad en APAC.** La adopción agentic de la región es la más alta
medida: **64%** de los viajeros de APAC usan herramientas de IA al planificar o durante el viaje
(investigación de Booking.com), la adopción empresarial llega al **79% con 97% que planea usarla**
(informe APAC 2026 de Expedia) y Trip.com reportó un crecimiento de **~400% interanual** en
volumen de órdenes asistidas por IA. *(Todas son cifras auto-reportadas de proveedor o de informe
de industria: marcadas como tales.)* La combinación —demanda agentic altísima, crecimiento de
crucero apoyado por fondos públicos, marco regulatorio **no ubicado**— dice que en APAC el
entregable de este plano es del lado del **pasajero y la experiencia**, no del cumplimiento:
es la única región donde la **Receta 53** (servicing) no tiene un equivalente local porque no se
encontró el puntaje público que la sostiene en NA.


#### Mercancía peligrosa en cabina — APAC: la región más estricta, y **China convierte la conformidad en un certificado de producto** (2026-12-01, decimonovena pasada)

**Grado de fuente: SECUNDARIO.** No se leyó ningún texto de CAAC, MOLIT ni MLIT/JCAB: los
dominios de ICAO e IATA no resuelven en este entorno y las búsquedas devolvieron blogs de viaje y
agregadores. **Todo lo que sigue está marcado como no citable ante un cliente.**

**China — y es el hallazgo estructural de la pasada.** Desde el **2025-06-28** la CAAC prohíbe en
vuelos domésticos de China continental los power banks **sin marca 3C visible** (*China Compulsory
Certification*, también CCC), y además los de **marca ilegible** y los de **modelo o lote
retirado**. Para 100–160 Wh algunos transportistas exigen aprobación previa (reportado: China
Eastern por web 24 h antes; China Southern por teléfono o app).

> **Esto no es un umbral: es una puerta de certificado.** La conformidad **no depende del cálculo
> correcto** de Wh sino de que el dispositivo porte un **artefacto acreditado por un tercero**. Es
> el mismo diseño que la KB de automotive encontró en India (VLTD + certificado reflejado en
> VAHAN) y en el registro de dispositivos de la FMCSA, y tiene la misma consecuencia: **una
> implementación abierta y aritméticamente correcta sigue siendo no concluyente**, porque el hecho
> que decide es la existencia y validez de una marca, no un número.

**Corea del Sur.** Reportado: desde el **2025-03-01** MOLIT prohíbe guardar power banks y
baterías de litio de repuesto en el **compartimento superior** en ningún momento del vuelo, y
prohíbe cargarlos desde la toma de corriente del avión o desde otro power bank. Desde el
**2026-04-20** se reporta un límite de **dos unidades de ≤160 Wh**. **Las fuentes no coinciden en
las fechas:** otra da enero de 2026 para la prohibición de uso a bordo en Korean Air y Asiana.

**Japón.** Reportado: desde el **2026-04-24**, sólo equipaje de mano, **máximo 2 unidades de
≤160 Wh**, y prohibido cargar el power bank desde la toma del avión. **La disputa que se imprime
en vez de resolverse, y es la más fina del plano:** sobre usar el banco para cargar otro
dispositivo, el aviso en inglés de **JAL** se reporta como *"is prohibited while onboard the
aircraft"* mientras **ANA pide "refrain from"** —es decir, **una prohibición y un ruego, en la
misma jurisdicción y la misma fecha**. Una fuente comercial da un tope de **100 Wh** por unidad
que **contradice** los 160 Wh de los avisos de las aerolíneas; se marca esa cifra como **poco
fiable**. También difieren sobre el alcance: una fuente dice que aplica a todo vuelo que sale de
o llega a Japón en cualquier aerolínea, otra advierte que eso no determina qué hará un
transportista extranjero.

**La lección operativa de la región.** APAC obliga a modelar **tres objetos distintos a la vez**
que las otras regiones no tienen juntos: un **certificado de producto** (China), una **regla de
estiba** —dónde puede ir físicamente el banco— (Corea) y una **modalidad de deber** que distingue
prohibición de recomendación (Japón). Un producto que sólo calcula Wh **no responde ninguna de
las tres**.

**Hueco declarado.** No se ubicó instrumento propio para India, Indonesia, Australia, ASEAN ni
Singapur en este plano. No es cobertura: es que no se buscó región por región con la profundidad
que tuvieron China, Corea y Japón.

#### 🆕 Pase 20 (2026-12-02) — el plano del ancla de confianza: el único gobierno emisor que publicó código está acá, y lo abandonó

**El hallazgo regional.** La **Australian Passport Office** es **el único organismo emisor de
documentos de viaje de todo el censo que publicó una librería abierta permisiva**:
[`australian-passport-office/vds-nc-reader-library-android`](https://github.com/australian-passport-office/vds-nc-reader-library-android),
**Apache-2.0** (`LICENSE.txt`, 11.355 B, `3a4fc044197d`). Vale registrar el matiz completo, porque
sin él el dato se vende mal: **(a)** cubre **VDS-NC solamente** —el sello visible de papel/QR
definido en Doc 9303, **no el chip**— y **(b)** su último push es de **2022-03-20**. Es un
artefacto **publicado y abandonado**: sirve como **referencia de implementación**, no como
dependencia de un entregable.

**El hueco grande de la región, con evidencia y no por omisión: India.** DigiYatra es el sistema
biométrico de embarque nacional de mayor escala del mundo por volumen de pasajeros, y la consulta
`digiyatra` devuelve **39 repos cuyo techo es 3★**, casi todos **sin licencia** y de factura
estudiantil (`Aniket-Das-2006/Digiyatra-2.0` 3★ MIT, `shhashwat/vizura-project-digiyatra` 3★ sin
licencia, `sahaankan2007/DigiYatra-In-Hotels` 1★ sin licencia…). **Señal de tracción engañosa que
conviene no confundir:** hay repos de hotel «DigiYatra-style» que son *boilerplate* de SaaS.
**Conclusión honesta: el sistema existe y la capa abierta no. No hay nada que forkear.**

**Lo que se buscó en la región y salió vacío, dicho explícitamente.** No se localizó **ninguna**
pieza abierta de *master list*, autenticación pasiva ni DTC para **Japón, Corea del Sur, China,
Singapur ni Australia del lado del chip**. Las consultas de un solo concepto (la lección de
instrumento del pase 21 de legal: una consulta larga que da cero es una mala consulta, no un
hueco) tampoco trajeron un equivalente regional de la lista del BSI. **En este plano APAC es
Australia en VDS y nada más, y así se dice.**

**Oportunidad.** La región combina **el mayor volumen de embarque biométrico del mundo** con
**cero capa abierta**, y a la vez es donde más fricción genera que la credencial sea nacional:
una mDL o un DigiYatra **no cruzan**. El encargo realista no es construir el sistema nacional —
eso no se licita por GitHub — es **el verificador de llegada**: para el operador que recibe
pasajeros de veinte emisores, un servicio de autenticación pasiva con ancla propia, versionada,
que dé `VÁLIDO / INVÁLIDO / INDETERMINADO` **con INDETERMINADO como salida de primera clase**
cuando el CSCA del emisor no está en la lista — que es el caso normal, no la excepción, para
media Asia. Ver `compose/patterns.md`, Receta 61.
#### Añadido 2026-12-03 (pasada 21) — el tributo de pernoctación: la región que más autoridades sumó en 2026, con un (1) repo

**La asimetría más aguda del plano.** Japón incorporó municipios al tributo de alojamiento a lo
largo de todo 2026, y la oferta abierta de la región entera es **un repo, de un autor, con 1★**.

**Japón, con las fechas medidas.** La reforma de **Kioto rige desde el 2026-03-01**: cinco bandas
según el precio de la habitación, de **¥200** por debajo de ¥6.000 hasta **¥10.000** para
habitaciones de ¥100.000 o más, **por persona y noche** —la banda alta es por persona, no por
habitación, y **la edad no exime automáticamente**—. La ciudad proyecta unos **¥12.600 millones
anuales**. Y es sólo una de las altas del año: **Sendai desde el 2026-01-13** (¥0–300), un lote de
municipios de **Hokkaidō desde el 2026-04-01** (Sapporo, Otaru, Hakodate), la **prefectura de
Hiroshima desde el 2026-04-01**, **Kumamoto en julio de 2026** (¥200 por persona y noche) y
**Hakuba en junio de 2026**. Aparte, el impuesto de salida habría pasado de ¥1.000 a **¥3.000
desde el 2026-07-01**, cobrado dentro del billete.

⚠️ **Todo lo anterior proviene de guías y blogs de viaje, no de páginas oficiales.** Las bandas de
Kioto son consistentes entre fuentes; la fecha y el monto del impuesto de salida, de una sola
fuente. **Verificar contra Kioto y la Japan Tourism Agency antes de cotizar.**

**La oferta de la región, completa.**

| Repo | Licencia (**leída**) | ★ | Rama | Último commit | Qué es |
|---|---|---|---|---|---|
| [`benstaydev/japan-stay-tax`](https://github.com/benstaydev/japan-stay-tax) | **MIT** (1.069 B `4db239105de4`) | 1★ | `main` | **2026-12-02** | 宿泊税 por municipio y banda de precio: Tokio, Osaka, Kioto, Niseko y 20+ |

**Una fila. Es el censo entero de APAC.** Y se movió: la pasada 20 de esta KB lo registró con
commit al 2026-11-03; hoy está al **2026-12-02**, con `pushed_at` al 2026-12-01 — **el commit de
la rama default es POSTERIOR al push**, por la zona horaria japonesa (+09:00). Detalle menor que
conviene no leer como incoherencia.

**Bali, donde el dato interesante es el cumplimiento y no la tarifa.** El levy al visitante
extranjero sigue en **IDR 150.000** por visita desde febrero de 2024; la suba a IDR 300.000 **se
discutió a nivel de gobierno y no se promulgó**. Lo medido que importa: el cumplimiento llegó al
**43 % entre enero y agosto de 2026**, desde el 35,4 % del mismo periodo del año anterior, y desde
finales de agosto de 2026 **todos los vuelos internacionales hacia Bali anuncian el levy**. Las
fuentes coinciden en que **no hay multa ni detención por impago**, y que la provincia declaró que
avanzaría despacio en lugar de añadir sanciones.

**Un tributo con 43 % de cumplimiento y sin sanción no es un problema de software del alojador: es
un problema de cobro del Estado.** Conviene no venderlo como obligación de cumplimiento, porque
no lo es todavía.

**Huecos declarados de la región, y son grandes.** **Corea, Vietnam, Tailandia y Nueva Zelanda no
fueron medidos**: la consulta regional devolvió únicamente material de Bali, así que la tasa
tailandesa de 300 baht, el IVL neozelandés y cualquier régimen coreano o vietnamita quedan **sin
cubrir por mí**, no declarados inexistentes. Tampoco busqué si algún portal municipal japonés
publica esquema de envío.

**La lectura comercial de la región.** APAC es donde la demanda crece más rápido y la oferta es
una sola pieza de 1★: un operador con presencia en Kioto, Sapporo, Hiroshima y Kumamoto necesita
hoy cuatro regímenes nuevos de 2026 y **no hay nada permisivo que los modele salvo ese repo**.
Es el mejor argumento de la región y conviene decirlo con el 1★ delante: **es un punto de partida,
no una dependencia de producción.**


#### Añadido 2026-12-03 (pasada 22) — el plano de la franja: la región más restringida, la menos documentada, y un hallazgo una capa más arriba

**APAC tiene los aeropuertos Nivel 3 más tensos del mundo y es la región donde menos pude medir.
Conviene decir las dos cosas juntas.**

**Japón, lo medido.** El coordinador es **JSC** (Japan Schedule Coordination), y **Haneda (RJTT) es
Nivel 3 (coordinado)**. Reglas específicas que no existen en ningún otro régimen de esta pasada:

| Regla | Medido | Por qué rompe un modelo europeo |
|---|---|---|
| **«One and Three Frequency Rules»** | Guían la asignación en **rutas domésticas** concretas | La franja se asigna **por ruta**, no sólo por ventana horaria |
| Tope a aviación general | **16 franjas diurnas/día** entre 06:00 y 23:00 local | Un tope **absoluto**, no un porcentaje |
| Tope a aviación de negocios | **~4 %** de las franjas diarias | Cuota por **tipo de operador** |

⚠️ Las tres filas provienen de **blogs de operadores de aviación de negocios**, no de JCAB/MLIT ni
de JSC. **Hay que confirmarlas antes de usarlas.**

**China–Japón: el acuerdo que crea el trabajo.** Pacto bilateral reportado en **marzo de 2026**:
**+4 frecuencias diarias Haneda–Shanghái**, **4 diarias nuevas Haneda–Cantón**, y aumentos en
Haneda–Pekín **cuando haya franjas disponibles**; frecuencias **repartidas por mitades** entre
transportistas de ambos países; todos los aeropuertos fuera de las áreas metropolitanas de Tokio,
Pekín y Shanghái quedan **«open-sky»**. **Entra en vigor a fines de marzo de 2027**, y la razón
declarada del plazo es dar tiempo a **poner aviones en servicio y arreglar intercambios de
franjas**. ⚠️ **Fuente de noticias única.**

**Esto último es el dato comercial de la región: hay una fecha (fin de marzo de 2027) y un trabajo
nombrado (*slot swaps*) escrito en el propio acuerdo.**

**India: hueco declarado de cobertura, no ausencia de régimen.** La búsqueda de APAC **no devolvió
nada** sobre coordinación de franjas en India — ni norma, ni coordinador, ni herramienta. Delhi y
Bombay están entre los aeropuertos más congestionados de la región, así que **la ausencia es mía, no
del régimen.** Una pasada futura debe leer directamente a la DGCA y a AAI.

**Corea, Singapur, Australia y China doméstica: no medidos.** No los busqué en este plano.

**Oferta abierta de franjas en APAC: cero repositorios.**

**Pero el hallazgo de la pasada está acá, una capa por encima.** El PMS abierto **más vivo del
vertical entero** es **indio**: [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms),
**Apache-2.0**, 121★, 2.167 ficheros, commit **2026-12-02**, con **178 herramientas MCP gobernadas**
y OAuth propio, e interfaz en **siete lenguas de India** además de otras nueve. ⇒ **No se puede
decir «APAC no produce software abierto de travel». Sí se puede decir «no produce software de
franjas», que es una afirmación distinta y más chica.**

#### Añadido 2026-12-03 (pasada 23) — el dato anticipado de carga: hueco de cobertura declarado, no región inactiva

**Se declara el hueco antes de los hallazgos, porque el hueco es más grande que los hallazgos.**
Buscado expresamente un mandato de guía aérea electrónica o de manifiesto anticipado en **China
(CAAC)** y **India (DGCA)** para 2026: **no se encontró ninguno**. Lo que devolvió la búsqueda es de
otro asunto y **no se presenta como si fuera del plano**:

- **China:** la Ley de Aviación Civil revisada entra en vigor el **2026-07-01**, y las reglas de
  drones de la CAAC el **2026-05-01**. **Ninguna de las dos fuentes las vincula a documentación de
  carga.**
- **India:** la DGCA publicó en **marzo de 2026** un borrador de circular que llevaría a las
  aerolíneas extranjeras a un sistema digital por el portal **eGCA**. Es **borrador** y es de
  **registro de aerolíneas**, no de documentación de carga.

⚠️ **Esto es un hueco de MI cobertura, no una afirmación de ausencia.** Lo que **no** se buscó y una
pasada futura debe buscar, nombrado para que no se re-descubra: el régimen de **manifiesto anticipado
de las aduanas de China**, el de **ICEGATE** en India, el japonés y el coreano, y la **Resolución 672
de IATA** por jurisdicción. Tres de los cuatro planos recientes de esta KB encontraron que APAC era
**la región más activamente aplicada** una vez que se buscó en los términos locales — **no asumir
calma por silencio de búsqueda en inglés.**

**Lo que sí está fechado y es sectorial, no estatal.** IATA explora **agentes AI para carga
interline**, de modo que aerolíneas con sistemas distintos coordinen reservas, disrupciones y
cancelaciones; su radar de tecnología 2026 califica la AI de impacto **muy alto** con adopción
mayoritaria esperada **en cinco años o menos**. Un análisis regional de julio de 2026 describe un
mercado presionado a dejar atrás la comunicación fragmentada, con AI interpretando consultas no
estructuradas para acelerar cotización. ⚠️ **Esa última es la visión de una sola empresa citada por
prensa sectorial, no dato independiente.**

**Adopción del e-AWB, con su cautela:** ~**85 %** en rutas factibles, y el objetivo de «100 % e-AWB»
**se ha pospuesto repetidamente**. ⚠️ **Dos fuentes secundarias, la más reciente de 2025, ninguna
citando un dataset primario de IATA.** Úsese como orden de magnitud, no como cifra.

**Oferta abierta medida: 0 repos** del plano con origen identificable en la región.


#### Añadido 2026-12-03 (pasada 24) — tiempo compartido: la única región donde esto es un producto financiero, y la única con rulemaking vivo

**★ Australia es el hallazgo regulatorio de la pasada, en las cuatro regiones.** El tiempo compartido allí
se regula como **managed investment scheme** bajo la **Corporations Act 2001** — un **producto
financiero**, no un contrato de consumo. Es la única región medida donde eso es cierto, y cambia el
modelo de datos y el régimen de divulgación por completo.

| Hecho | Detalle medido | Estado |
|---|---|---|
| Instrumento que hace operable el régimen | **ASIC Corporations (Time-sharing Schemes) Instrument 2017/272** | **Expira 2027-04-01** |
| Consulta para rehacerlo | **CS 71**, anunciada **2026-11-13**, junto con el instrumento de *on-market buy-backs* **2016/1159** | Abierta; **el instrumento modificatorio aún NO está registrado** |
| Qué propone | Rehacerlo **en forma sustancialmente igual** con actualizaciones técnicas, **extendiendo el alivio 5 años** | Propuesta |
| Qué cubre el alivio | Financiación, *hardship*, protección al consumidor, **divulgación de cuotas** y **valuaciones de propiedad** | Vigente hasta 2027-04-01 |
| Guía vigente | **RG 160, Time-sharing schemes** (publicada 2020-12-11) | Vigente |

**Dos cosas que NO hay que vender como si fueran de este plano:** (a) la **reforma de MIS del Treasury**
(consulta de febrero de 2026, que cuestiona si el mínimo de **NTA de AUD 150.000** para *responsible
entities* sigue siendo adecuado) es reforma **general** del sector MIS minorista, **no de tiempo
compartido**; (b) ASIC rehizo **seis** instrumentos de MIS el **2026-09-28** (esquemas de caballos,
recaudación caritativa, *strata* y alquiler de propiedad, AMIT) y **el de tiempo compartido no estaba
entre ellos**.

⚠️ **`www.asic.gov.au` no resuelve desde esta sesión.** CS 71 se leyó por **dos secundarias
independientes que coinciden en la fecha del 2026-11-13** (un resumen de estudio jurídico y un
*regulatory recap* del 2026-11-23). Una de ellas menciona «Instrument 2017/241» en el mismo párrafo, que
**parece un error tipográfico por 2017/272** — no reproducirlo.

**China y Japón: brecha de cobertura declarada, no ausencia de actividad.** No encontré **ninguna norma
primaria** de tiempo compartido para ninguno de los dos. Lo único disponible fueron caracterizaciones de
informes de mercado: que APAC es un entorno **regulatoriamente fragmentado**, que **China e India siguen
desarrollando marcos integrales** y se apoyan en derecho de consumo general, y que Japón muestra un
**giro hacia esquemas por puntos** — las tres son **afirmaciones de vendors de research, no fuentes
legales**. Cifras del mismo origen y de la misma calidad: segmento China **~USD 1,72 bn (2026) → ~2,96 bn
(2033)**; Japón **~5,26 % de participación global (2025)**. Una pasada futura tiene que leer la Consumer
Affairs Agency de Japón y el MOFCOM chino directamente.

**Oferta open source de APAC medida: CERO repositorios.**

**Oportunidad por región:** el generador de expediente de divulgación australiano
(`compose/patterns.md` receta 77), con **ventana corta y fecha dura**: el instrumento vigente expira el
**2027-04-01** y el que lo reemplaza todavía no está registrado, así que los *responsible entities* están
hoy sin certeza sobre bajo qué número emitirán en abril. Es una venta de **remediación con fecha**, no
de preparación difusa.

#### Compensación por disrupción — APAC (2026-12-03, vigesimoquinta pasada)

**La región donde el importe no está en la norma sino en el contrato del transportista — y eso
cambia por completo la forma del software.**

**China — el único caso de las cuatro regiones en que la cifra es dato privado archivado ante el
Estado.** No hay importe legal de compensación por demora. Ni las *Provisions on the Administration
of Flight Regularity* ni el *Regulation on the Management of Public Air Transportation Services for
Passengers* fijan una suma. Lo que la norma exige es que **cada transportista declare en sus
propias condiciones generales publicadas si compensa y en qué términos**. Ejemplo medido:

| Transportista | Condición publicada |
|---|---|
| Air China | **RMB 200** por demora ≥4 h y <8 h; **RMB 400** por demora ≥8 h, con condiciones |
| China Eastern, China Southern | Cláusulas propias, con importes y disparadores distintos |
| Spring | No se compromete a compensación adicional |

**El cambio de 2026, y es el que importa para el software:** según una fuente, desde el
**2026-07-01**, con la Ley de Aviación Civil revisada en vigor, esas condiciones **forman parte del
contrato de transporte y deben archivarse ante la CAAC**. ⚠️ **No pude verificarlo contra el texto
oficial; citar como no confirmado.** Si se confirma, convierte el plano chino en un **corpus de
tarifas archivadas**: el importe debido se extrae de un documento por transportista, no se calcula
con una fórmula. Deber de cuidado: comidas y alojamiento cuando la causa es operativa del
transportista; a cargo del pasajero cuando es meteorología o control de tráfico. Canal de reclamo:
línea **12326** de la CAAC.

**India — importes que las fuentes contradicen entre sí.** Marco: CAR de la DGCA, **Sección 3,
Serie M, Parte IV**.

| Supuesto | Dato secundario | Estado |
|---|---|---|
| Demora | Sin efectivo fijo. Comidas desde ~2 h; hotel y reembolso o vuelo alternativo en demoras largas o nocturnas. Una fuente menciona que la DGCA puede ordenar compensación en demoras ≥24 h | Secundario |
| Cancelación con <24 h de aviso | **₹5.000–10.000** más reembolso o vuelo alternativo | Secundario |
| Fuerza mayor | Sin compensación monetaria separada | Secundario |
| **Denegación de embarque** | ⚠️ **CIFRAS EN CONFLICTO:** una fuente da un **tope de ₹20.000**; otra da **₹2.000–8.000** | **No resuelto — no citar ninguna** |
| Ventana de cancelación gratuita de 48 h desde 2026-03-26 | Un estudio jurídico la reporta; otras fuentes dicen que nada cambió desde 2024 | **No confirmado** |

**Japón y Corea — HUECO DE COBERTURA DECLARADO, no ausencia de norma.** Se buscó explícitamente
por reglas de denegación de embarque y compensación de Corea y Japón y **la búsqueda no devolvió
nada utilizable**. Para Corea habría que leer directamente los estándares de resolución de
disputas del consumidor del MOLIT y de la Korea Consumer Agency. **Se declara como gap de mi
cobertura; una pasada futura debe cerrarlo.** Dado que el plano del tributo de pernoctación y el de
fondos comerciales encontraron a Corea como la jurisdicción **más activa** en enforcement, la
ausencia aquí es casi con certeza un defecto de mi búsqueda y no del país.

**Oferta de código abierto medida en la región: CERO.** Ninguno de los siete repos del censo
implementa China, India, Japón ni Corea (control negativo verificado; los aciertos de `CAAC` y
`DGCA` en los árboles eran los aeropuertos *China Bay* e *Indianapolis*).

**La oportunidad de APAC, y es la más distinta de las cuatro:** en EMEA y NA el problema es
aritmético o clasificatorio; en China es de **extracción documental**. Un sistema que normalice las
condiciones generales archivadas de los transportistas chinos a una estructura comparable
(disparador, umbral, importe, excepciones) es un activo que **hoy no existe en ninguna licencia** y
que es precondición de cualquier agente que prometa decir a un pasajero chino qué le deben.
#### Añadido 2026-12-03 (pasada 26) — el plano del ruido: curfews rígidos por ley, cero repositorios, y la peor calidad de fuente de las cuatro regiones

**Lo que está sólido.** **Sídney** tiene un curfew de **23:00 a 06:00** fijado en **ley federal**,
con el **Sydney Airport Curfew Act 1995** citado como base. Es el caso APAC más firme del plano: una
restricción nocturna **legislada**, no negociada por el operador — lo contrario del modelo europeo
de procedimiento. **Singapur (Seletar)** cierra de **22:00 a 07:00**, con exenciones sólo médicas y
de emergencia.

**Lo que NO está sólido, y se dice en lugar de presentarlo como dato.** Para **Narita** las fuentes
**se contradicen entre sí**: «medianoche–06:00», «23:00–06:00» y «medianoche–05:00», en tres fuentes
distintas. Para **Corea** el único dato disponible venía de una guía de aviación privada —**Gimpo**
y **Gimhae** a **23:00–06:00**— y **no pude determinar si aplica a todo el tráfico o sólo a jets
privados**. **Bangkok Don Mueang** y **Ho Chi Minh Tan Son Nhat** se describen **sin curfew**. Varias
de estas fuentes son blogs o enciclopedias generadas automáticamente que **discrepan entre sí**:
**se publican como pistas, no como reglas**, y **ninguna confirma un cambio normativo de 2026** para
estos aeropuertos.

**Lo que no existe: CERO repositorios.** No encontré ninguna implementación abierta de un método de
ruido de aeronave, ni ninguna herramienta de cuota, de origen o enfoque APAC. **Y declaro un hueco
concreto de método: no busqué los modelos de ruido nacionales de Japón, Corea ni China en su idioma
local**, y el plano probablemente los tenga. Un silencio aquí no es cobertura.

**Oportunidad, y es de forma distinta a EMEA.** Donde el curfew es **legislado y binario** (Sídney)
no hay expediente de enfoque equilibrado que vender: **no hay procedimiento, hay una hora**. Lo
vendible es lo operativo — **conformidad y predicción**: ¿este vuelo retrasado va a cruzar la hora?
¿qué rotaciones están en riesgo de incumplir esta noche? Es cálculo sobre horarios y trayectorias
(`traffic`, **MIT**), **no** modelado acústico, y por eso es la receta más portable de las cuatro
regiones. ⚠️ **Antes de proponerlo hay que confirmar la hora exacta y el alcance** (todo el tráfico
vs. aviación general) **contra el operador o la autoridad**, porque es precisamente el dato que mis
fuentes contradicen.



#### Añadido 2026-12-03 (pase 27) — el plano del pasivo de fidelización

**APAC es la región que publicó una aritmética, y por eso es la más vendible del plano.**

**Corea, y es el hallazgo regional de la pasada.** La Comisión de Comercio Justo (KFTC) **aprobó** el
plan revisado de integración de millas de Korean Air y Asiana. Lo medido:

| Elemento aprobado | Valor | Por qué es código |
|---|---|---|
| Fecha de aprobación | **2026-09-14/15** | ⚠️ una fuente la fecha el 30 de septiembre: **discrepancia declarada** |
| Fecha de fusión, inicio del cómputo | **2026-12-17** | Catorce días después de esta pasada: ventana de remediación abierta |
| Administración separada de millas Asiana | **10 años** desde la fusión | Segregación verificable sobre el saldo, hasta 2036-12-17 |
| Conversión de millas **voladas** | **1 : 1** | Aserción aritmética sobre cada cuenta migrada |
| Conversión de millas de **tarjeta y socios** | **0,82** | Idem. Es la cifra que un auditor puede recalcular |
| Reglas de vencimiento y tabla de canje de Asiana | **se conservan** en la ventana | Dos regímenes coexistiendo en un mismo libro mayor |
| Asientos premio mínimos | comprometidos **hasta 2036**, bajo monitoreo de la KFTC | Serie temporal contra un piso |

Esto es, con diferencia, **la obligación más computable que esta flota ha encontrado sobre puntos en
cualquier región**: un regulador publicó **una razón de conversión y un piso de inventario**. Es el
análogo exacto de lo que la pasada 23 de retail señaló en Corea con las tarifas de colocación de
producto —una condición aritmética sobre un maestro de datos— y vuelve a ser Corea.

⚠️ **Límite de fuente, declarado:** las cifras del pasivo por millas de Korean Air **no se leyeron**.
`koreatimes.co.kr` **no resuelve desde la red de esta sesión** (`getaddrinfo ENOTFOUND`), igual que
le pasó a retail con `eur-lex.europa.eu`. Existe reportaje titulado sobre un pasivo creciente por
millas; **no se cita cifra porque no se pudo leer.** Confirmar contra avisos de la KFTC o de la
propia aerolínea.

**Suministro abierto de la región: uno, y sin licencia.**
[shoon94parkk-del/mileway-award-monitor](https://github.com/shoon94parkk-del/mileway-award-monitor)
(0★, 207 ficheros, último commit 2026-12-02) explora a diario los asientos premio públicos de Korean
Air con GitHub Actions y guarda hasta 180 días de aperturas y cierres. Es **exactamente** el
recolector que la obligación de asientos premio necesita, y **no tiene fichero de licencia**: hay que
pedirla o reimplementar.

**Regulación de IA de la región, para encuadre, con las fechas en disputa.** La mayoría de las
jurisdicciones de APAC siguen sin estatuto específico de IA y operan con guías no vinculantes; los
marcos vinculantes vigentes en 2026 serían la **Ley Básica de IA de Corea** y la ley de IA de
**Vietnam**. Las fuentes **discrepan** sobre Taiwán (una dice que su Ley Básica de IA entró en vigor
el 2026-01-14; otra que se aprobó en diciembre de 2025). Malasia publicó consulta sobre un proyecto
de gobernanza de IA en julio de 2026. Japón y Singapur siguen con marcos voluntarios. Son fuentes
secundarias: **confirmar contra fuentes oficiales antes de comprometer una fecha.**

**Oportunidad, y es de ventana corta.** La fusión computa desde el **2026-12-17**. Un auditor de
conversión y segregación —las tres aserciones del Patrón 29— es vendible **ahora**, antes de que el
primer ciclo de migración cierre, y tiene comprador identificado: la aerolínea que debe demostrar
cumplimiento ante la KFTC durante diez años. **Hueco declarado:** no se buscaron los formatos
domésticos de fidelización de Japón ni de China; una próxima pasada debe cubrirlos.
#### Añadido 2026-12-03 (pasada 28) — el plano del animal vivo: la región con la obligación más rígida, y un **quinto tipo de barrera** para el catálogo de la flota

**Singapur, desde el 1 de abril de 2026: el dueño ya no puede despachar a su propio animal.** Todo
despacho de perros y gatos en la Changi Animal & Plant Quarantine Station (CAPQ) debe hacerse a
través de un **agente reconocido por AVS**, designado **antes de que el animal vuele**. Reportado
además: los dueños **ya no pueden entrar al Changi Airfreight Centre**; un agente sin reconocimiento
de AVS **no puede legalmente** hacer el despacho; la condición se verifica por AVS eServices; aplica
también al **reingreso**; y los costos citados son **SGD 200–400 de agente** sobre **SGD 26–36 de
licencia de importación**. Un listado da **47 empresas reconocidas** al 2026-05-28. ⚠️ Todo esto está
**corroborado por múltiples empresas de traslado y una publicación local**, pero **no se leyó en el
sitio de AVS**, inalcanzable desde esta sesión. Tratar como «convergencia de fuentes secundarias».

**★★★ Y esto es un tipo de barrera que el catálogo de la flota no tenía.** Retail (pasada 23) dejó
cuatro: acreditación (DSA art. 40), incorporación/nacionalidad (CAC), certificación/lista de
dispositivos aprobados (DPP/AMWA) y **el incumbente a honorarios contingentes**. Singapur añade la
quinta: **EL INTERMEDIARIO DESIGNADO OBLIGATORIO**. No certifica software, no hay lista de
dispositivos, no hay honorario contingente: **el usuario final está legalmente excluido del recinto**
y debe contratar a un agente reconocido. Propiedades que la distinguen y que deciden el producto:

- **el software no puede desintermediarla** — no es una barrera que se gane con mejor producto;
- el único producto viable es **coordinación con el agente** (designación previa, traspaso de
  documentos, estado del despacho), no autoservicio;
- y es **la única de las cinco que crea un cliente B2B nuevo**: los 47 agentes reconocidos son
  compradores de software, no competidores.

**Medido: 0 de 8 repos modelan esta obligación.** `recognised pet agent` 0, `handling agent` 0,
`CAPQ` 0, `pet agent` 0. Y el único repo que menciona AVS (`andersonor124/AnimalRelocation`) describe
el **régimen anterior**: «you need a pet licence and an import licence from AVS before arrival... your
pet arrives as cargo at Changi» — justamente la parte que desde abril de 2026 el dueño no puede
hacer. **La regla operativamente más rígida de APAC no está en ningún repo, y el repo que se le
acerca describe el régimen derogado.**

**Japón — la obligación más automatizable de la región.** Aviso previo al Animal Quarantine Service
**con al menos 40 días de antelación** a la llegada, presentado en la oficina del AQS del puerto de
entrada previsto; puede presentarse durante el período de espera de 180 días; y **un aviso con menos
de 40 días no se acepta**. Vías citadas: fax, correo postal, correo electrónico o el sistema NACCS.
Los perros sólo entran por puertos y aeropuertos designados (los gatos no tienen esa restricción).
Mínimo de **6 meses desde la extracción de sangre** para el test de títulos. ⚠️ Las fuentes
**discrepan** sobre la lista de regiones designadas y sobre si los gatos requieren permiso de
importación: confirmar contra el AQS.

**Australia.** Japón y Singapur en **Grupo 2** (países libres de rabia). ⚠️ Las fuentes discrepan
sobre si el Grupo 2 exige test de títulos; una da **10 días de cuarentena** sin análisis de sangre y
otra el procedimiento completo — **sin resolver**. Híbridos de gato no domésticos prohibidos; una
fuente añade **los Bengal desde el 2026-03-01** (no confirmado). Razas de perro prohibidas incluyen
Dogo Argentino y Tosa japonés.

**China: brecha declarada de cobertura, no ausencia de actividad.** Las reglas de la GACC para
entrada de mascotas **no se obtuvieron**; la búsqueda no devolvió nada utilizable. `Mrwwwwwwww/
PetWaymark` sí tiene reglas `cn.gacc.carried.*` (recuento máximo, certificado sanitario), que es el
único rastro de la obligación china en todo el plano y una pista de dónde empezar.

**Oportunidad por la que apostar en APAC, y la predicción que la acompaña:** el preparador del aviso
de 40 días de Japón. Es la única obligación de la región que (a) exige un **documento escrito y
fechado** y (b) tiene **consecuencia dura de rechazo** si llega tarde. Por el mecanismo del
«artefacto escrito obligatorio» que esta pasada confirmó en Norteamérica, **el próximo repo abierto
del lado del obligado debería aparecer para Japón, no para Singapur.** Si aparece primero para el
mandato de agente de Singapur, el mecanismo del artefacto escrito queda mal especificado y el
predictor correcto es la barrera del intermediario obligatorio: en ese caso hay que tachar esta
oportunidad y conservar la de la barrera.

#### Añadido 2026-12-03 (pasada 29) — plano de la especie protegida: la región con más interdicción medida y CERO repositorios

**Enforcement 2026, fechado donde la fuente lo permite:**

| Hecho | Fecha | Detalle medido |
| --- | --- | --- |
| **Operación Mekong Dragon**, 8.ª fase | **abr-sep 2026** | Iniciativa conjunta de aduanas de **China y Vietnam**, lanzada en 2018. En reunión de **Chengdu (junio)** se reportó un decomiso de **3.000 kg de marfil** por aduanas de Vietnam |
| **Indonesia** | **2026-02-18** | **3.053 kg de escamas de pangolín**, **declaradas oficialmente como pepino de mar y fideos instantáneos** |
| **Laos** | **16 de agosto** | ~**1,8 t** de presunto marfil y dos cadáveres semejantes a panteras negras; **11 extranjeros detenidos** en Bolikhamxay |
| **India** (DRI) | finales de septiembre 2026 | Tres operaciones de tráfico de fauna desmanteladas en Maharashtra; marfil, pangolines y oro |
| **Vietnam** | sin fecha en la fuente | 242,92 kg de marfil y 240 kg de escamas de pangolín en un almacén de Quang Ninh |
| **Vietnam → Senegal**, caso judicial | detención en **2026** | Decomiso de 2023 en aduanas de Hanói (54,16 kg de marfil, 22,63 kg de cuerno de rinoceronte) acabó con **el transportista y dos empleados de aeropuerto condenados a 5-6 años cada uno** |

**★ El dato que contradice la premisa aérea del plano, y se publica igual:** la Wildlife Justice Commission sostiene que **no se ha reportado ningún decomiso significativo de escamas de pangolín africano en un aeropuerto, en ningún lugar del mundo, en más de siete años**, y que el tráfico se estaría desplazando a **rutas marítimas**. El EIA reporta que Nigeria persiste como centro de exportación hacia Asia. **Conclusión de segmentación: el canal correcto depende del commodity, no del modo. Pangolín y marfil a granel → marítimo; fauna viva e invertebrados exóticos → aéreo de pasajeros.**

**LA OFERTA APAC: CERO REPOSITORIOS.** Medido, no supuesto: ninguno de los 12 repos del plano tiene origen, geografía o dataset de APAC.

**Brechas declaradas de mi cobertura, no ausencias del mundo:**
- **No encontré cambios regulatorios de 2026 sobre marfil o pangolín en China, Vietnam ni India.** Requiere búsqueda dirigida en fuentes nacionales.
- **No busqué los formatos de declaración aduanera nacionales** de ningún país de APAC.
- El caso del empleado de aeropuerto condenado en Vietnam es el **único** indicio medido de responsabilidad penal de personal de transporte en el plano, y procede de una nota de prensa, no de una sentencia leída.

**Oportunidad concreta:** el **fraude de descripción de mercancía** (Indonesia) es la condición computable más limpia del plano y opera sobre datos que el transportista ya tiene — descripción declarada, peso, densidad implícita, ruta, expedidor. **Nadie lo implementa.** Ver Receta 92. APAC es donde el caso está documentado y donde no hay competencia abierta alguna.



#### Añadido 2026-12-03 (pasada 30) — el plano del precio total: la región donde el deber llega con FECHA FUTURA y, en India, llega como ARTEFACTO ESCRITO DEL VENDEDOR

**El hecho que ordena la región:** APAC es la única región donde el deber de este plano tiene
**fechas de entrada en vigor por delante** — 2027-01-01 en India, 2027-07-01 en Australia — y donde
el deber, en un caso, **no se agota en mostrar: obliga a producir un documento**. Eso convierte a
APAC en la región de **venta de preparación**, no de remediación.

| País | Instrumento | Estado y fecha | Lo que exige |
| --- | --- | --- | --- |
| **Australia** | *Competition and Consumer Amendment (Unfair Trading Practices) Bill 2026* | **Aprobado a mediados de 2026** (una fuente dice **2026-07-02**, otra **2026-07-01** — **discrepan**), **entra en vigor 2027-07-01** | Prohibición general de conducta que manipula o distorsiona irrazonablemente la decisión del consumidor con perjuicio; **más requisitos de informar los cargos basados en transacción a lo largo del proceso de compra** |
| **India** | *Consumer Protection (E-commerce) (Amendment) Rules, 2026* | **En vigor 2027-01-01** | Cumplimiento **obligatorio** de las Guidelines de Dark Patterns de 2023, **autoauditoría anual** y **exhibición destacada de un certificado de cumplimiento** |
| **Corea del Sur** | Ley de Comercio Electrónico + criterio KFTC | **Vigente** | **La primera pantalla de precio en línea debe mostrar el importe total a pagar**; la KFTC sostiene que los **costes inevitables, incluidos cargos de hotel y tributos de alojamiento, van en el precio inicial**, y lo aplica a **paquetes y tours locales vendidos por OTA** |

**Australia — penalidades que cambian la conversación de presupuesto.** Para sociedades, la máxima
es **la mayor de: 100 M AUD, 3× el beneficio obtenido, o el 30 % de la facturación ajustada** del
período de infracción; la ACCC podrá además emitir *infringement notices*. **Dos cautelas que hay que
decir en propuesta:** (a) un despacho describe las reglas de *drip pricing* como **«bastante
estrechas y específicas»** por los cargos excluidos y los requisitos limitados de divulgación — *no
es un equivalente de CMA209*; (b) **la ley australiana vigente ya se aplica hoy**: la ACCC multó a
**Dendy Cinemas con 19.800 AUD** a mediados de 2025 por presunto *drip pricing* y **persiguió a
Webjet** — es decir, hay exposición **antes** de julio de 2027 bajo la ACL existente.

**India — el único lugar del mundo, en las cuatro regiones, donde la prohibición produce un
ARTEFACTO OBLIGATORIO DEL LADO DEL VENDEDOR.** Las *Guidelines* de 2023 definen *drip pricing* de
forma utilizable por software: **retener elementos del precio por adelantado, cobrar más de lo
divulgado en el checkout, o anunciar algo como gratis sin revelar que el uso continuado requiere
pago**. Ejemplo expresamente relevante para viaje: **comisiones, cargos de gestión o de conveniencia
revelados tarde**. Aplicación medida: en **agosto de 2026** el Gobierno informó a la **Rajya Sabha**
que la **CCPA había sancionado a nueve plataformas digitales por ~20 lakh de rupias en total**; otra
fuente habla de **requerimientos a once empresas** — **las cifras discrepan**. Entre las nombradas
aparecen **Zepto, BookMyShow e IndiGo**; una penalización a **SpiceJet** aparece **sólo como titular
y no pudo verificarse**. **Dos aerolíneas indias entre los nombres: este plano ya toca al vertical.**

⚠️ **Fechas que no se pudieron reconciliar:** un aviso de la CCPA de **junio de 2025** dio tres
meses para autoauditarse, y una fuente afirma que el plazo de cumplimiento **corre hasta el
2026-12-31**, lo que **no encaja limpiamente** con la entrada en vigor del 2027-01-01 de las Rules.
**No se leyó la notificación del gazette ni el texto de las órdenes de la CCPA.** Presentar como
«vigor 2027-01-01 según comentarios de despachos, texto primario no leído».

**Corea del Sur — la región con el diagnóstico empírico más limpio del plano.** La **Korea Consumer
Agency**, en una revisión de **cinco plataformas globales de alojamiento**, encontró que **cuatro
mostraban en la primera pantalla importes sin impuestos ni cargos**, con el total real en letra
pequeña, y lo trató **como patrón oscuro**. Caso concreto citado: un hotel de **Jeju** que mostraba
**363.000 ₩** y cobraba **399.300 ₩** al pagar (**+10,0 %**) — *aunque esa revisión es de 2023 y
precede a las reglas actuales*. La prensa de 2026 documenta la brecha en términos de viajero:
«*creí que eran 710.000 ₩ y en el checkout fueron 1.150.000 ₩*» (**+62 %**) y «*creí que el billete
era 300.000 ₩…*». **Oportunidad concreta y es la más cuantificada de APAC:** la condición es
aritmética y pública — *primera pantalla vs. importe pagadero* — sobre **cinco plataformas
identificables**, y el regulador ya publicó que cuatro de cinco fallaban.

**Huecos declarados de la región — son coberturas que faltan, no ausencias del derecho:**

- **China: SIN COBERTURA.** Las búsquedas sobre despliegue de precio total devolvieron
  **dumping de paquetes grupales hacia Corea**, no reglas de exhibición de precio. **No sé** qué
  exige la *Ley de Precios* ni el Ministerio de Cultura y Turismo sobre el precio total en reservas.
  Una próxima pasada debe ir a la SAMR directamente. (Dato colateral no verificado en primaria: una
  fuente menciona una multa de ~763 M USD a **Trip.com Group** por antimonopolio, **sin relación con
  el precio mostrado**; no usarlo en este plano.)
- **Japón: no medido en este plano.** Nótese que Japón **sí** cambió su régimen de precio al viajero
  el **2026-11-01** (ver nominación de terreno virgen en `intel/trends.md` de esta pasada), pero eso
  es **devolución de impuesto al viajero**, un plano distinto que este KB **no** ha abierto.
- **No se encontró ninguna acción de 2026 contra un hotel o aerolínea coreanos o chinos** por cargos
  ocultos. Las fuentes para Corea son prensa (fnnews, EDaily, Kyunghyang) y no comunicados de la
  KFTC leídos en origen.


#### Añadido 2026-12-03 (pasada 31) — plano de la devolución al viajero: la región que INVIRTIÓ el mecanismo, y la única con oferta de código

**Japón, 2026-11-01: de «sin impuesto en caja» a «paga y te lo devuelven».** El cambio más grande
del plano en cualquier región, y entró en vigor hace cinco semanas. Reglas medidas —y **confirmadas
en código** en `akiba-labs/japan-tax-free-refund`, no sólo en prensa:

| Regla | Valor |
| --- | --- |
| Régimen desde | **2026-11-01** (compras anteriores: régimen viejo «tax-off at till») |
| Mínimo | **¥5.000 sin impuesto, por tienda y por día** |
| Plazo | **90 días**, contados **desde el día siguiente** a la compra (ejemplo de la NTA: compra 2026-11-01 → 2027-01-30) |
| Tope de consumibles | **¥500.000 ABOLIDO** desde el 2026-11-01 |
| Distinción general/consumible | **Abolida**; sin tope de gasto, con el límite de lo que la persona pueda llevar consigo |
| Artículos ≥ **¥1.000.000** sin impuesto | Pueden exigir certificado de autenticidad o garantía en aduana |
| Confirmación | Aduana, en el **puerto o aeropuerto de salida FINAL**, **ANTES de facturar el equipaje** |
| Todo o nada | **Si falta un artículo de un recibo, NADA de ese recibo se reintegra** |
| Excluido | Bienes consumidos en Japón; oro/platino en lingote o moneda |
| Comisión | **La ley japonesa NO regula la comisión de reintegro** — la tienda o el operador pueden deducir |

**Visit Japan Web** permite la confirmación aduanera en línea en **siete** aeropuertos (Narita,
Haneda, Kansai, Chubu, New Chitose, Fukuoka, Naha), y **sólo** para estatus *Temporary Visitor*,
*Diplomat* u *Official*. ⚠️ **No confundir con otra cifra que circula:** Global Blue declara haber
sido seleccionada para servicios de reintegro en aeropuerto en **seis** aeropuertos principales, y
afirma poder gestionar reintegros superiores a **¥1.000.000**. **Son dos cosas distintas**
—confirmación aduanera en línea frente a mostrador de operador— y no deben sumarse ni cruzarse.

**Australia: el contraejemplo que prueba el mecanismo del plano.** El TRS lo opera **el propio
Estado** (Australian Border Force), **sin comisión de operador**. Condiciones: **A$300 con GST
incluido**, en un mismo **ABN**, sumando varias facturas aunque sean de días distintos, compradas
**dentro de los 60 días previos** a la salida; la mercancía reingresada debe declararse. **No se
confirmaron cambios normativos en 2026.** Y hay una propuesta que conviene vigilar: la presentación
pre-presupuestaria **2026-2027 de la ACCI** llama al TRS «*outdated and unproductive*» y propone
**externalizarlo a un modelo que cobre comisión** del reintegro. **Es una propuesta, no norma.**

**Corea: la región donde el derecho también se ENCOGIÓ en una dimensión.** Mínimo **₩15.000** por
transacción; el **reintegro inmediato en tienda sólo si la transacción es inferior a ₩1.000.000**,
con **tope de ₩5.000.000 para toda la estancia**; elegibles los extranjeros con permanencia de hasta
seis meses y sin renta coreana. Sobre un IVA del 10 %, el neto tras comisiones de agencia ronda el
**5-8 %** del precio. **Y el reintegro de IVA a pacientes extranjeros por procedimientos médicos y
estéticos venció el 2025-12-31 y no se renovó.** ⚠️ Una fuente discrepante da un mínimo de ₩30.000;
se descarta frente a la guía oficial de turismo que da ₩15.000.

**Tailandia:** IVA del **7 %**, ventana de **60 días**, reintegro en el aeropuerto el día de la
salida. Constantes **verificadas en código** (`VAT_RATE=0.07`, `EXPORT_WINDOW_DAYS=60` en
`Cyb3rlinx/reclaim`).

**Oferta medida: APAC es la ÚNICA región con código propio del plano** — el verificador japonés
(MIT), el adelanto tailandés (sin licencia) y la calculadora coreana (sin licencia). Tres regímenes
con artefacto frente a **cero** en EMEA y **cero** en LATAM. Donde el deber cambia de fecha
concreta, aparece código.

⚠️ **Hueco declarado:** **China e India no se investigaron** en esta pasada, ni el formato EDI
doméstico del reintegro coreano. No son ausencias: es cobertura pendiente.


#### Añadido 2026-12-03 (pasada 32) — el menor que cruza la frontera: la región donde cambió la ley de origen, no la de frontera

**★ El hecho fechado más importante del plano en cualquier región: Japón cambió su derecho de
familia el 1 de abril de 2026.** La **patria potestad conjunta pasó a ser legalmente posible por
primera vez en el Japón de posguerra**. Hasta entonces **un progenitor podía llevarse a un hijo al
extranjero sin el consentimiento del otro**, porque la potestad era de uno solo. Eso **ya no es un
supuesto seguro**. Es el único cambio normativo de 2026 que este plano encontró que altera la
pregunta *en origen* en lugar de en la frontera: no cambia qué documento se pide, cambia **quién
tiene que firmarlo**. ⚠️ Las fuentes **discrepan sobre su alcance** y son secundarias; el texto
legal **no se leyó**. No venderlo como régimen cerrado.

**Entrada en Japón: las fuentes se contradicen de frente.** Una guía afirma que un menor de 16 años
que viaje sin ambos progenitores **debe** portar carta de consentimiento; otra afirma que **Japón no
tiene requisito formal** de consentimiento parental. Una tercera, basada en material de embajada,
sostiene que **no es un requisito legal estricto de entrada** y da la razón práctica que importa
para el producto: **un menor no puede registrarse solo en un alojamiento**, así que **lo pide el
hotel**, no la frontera. Si esa lectura es la correcta, el deber real del plano en Japón **es del
hotelero** — y ninguna de las plataformas PMS abiertas medidas en `verticals/solutions.md` modela un
huésped menor con adulto responsable.

**Australia, y es de visado, no de salida:** el **Formulario 1229**, «Consent to grant an Australian
visa to a child under the age of 18 years», debe completarse **por ambos progenitores**. Es un
trámite **de entrada a Australia** para el menor extranjero; no se encontró página oficial
australiana con requisitos **de salida** de menores.

**La tarifa del transportista, por si sirve de mapa de umbrales:**

| Aerolínea | Servicio obligatorio | Opcional | Nota medida |
|---|---|---|---|
| Air China | 5 a menos de 12 años | — | **No acepta menores de 5 años.** El adulto que recoge debe tener 18+. |
| Cathay Pacific | 6 a menos de 12 años | 12 a menos de 18 | Obligatorio salvo acompañamiento por adulto de 18+. |
| IndiGo | desde 5 años | 13 a 18 («Flying Solo») | Permite viajar solo desde los 13. |
| Air India | desde 5 años | 12 a 17 («young passengers») | Categoría propia para adolescentes. |
| Akasa / SpiceJet | desde 5 años | — | Menores de 5 deben ir con adulto. |

**Oferta abierta de la región: CERO repositorios.** Medido, no inferido: ninguna de las dieciséis
piezas del censo es de APAC, y las seis búsquedas de ausencia de `agents/top.md` no devolvieron nada
regional.

**Oportunidad:** el **registro del acompañante responsable en el alojamiento**, si se confirma que
el deber japonés recae en el hotelero. Es un módulo sobre PMS, no un trámite de Estado, y por tanto
**es el único tramo de este plano en toda la región que no está detrás de un monopolio** —ni
estatal, ni de credencial GDS.

**Huecos declarados, y son grandes:** **no se confirmó ninguna norma oficial de China ni de India**
sobre permiso de salida de menores; **Corea no se sondeó**; Japón se apoya en fuentes secundarias.
La región queda cubierta por el lado del transportista y **abierta por el lado del Estado**.

#### Añadido 2026-12-03 (pasada 33) — plano del certificado: la ÚNICA región donde el deber se mueve y el código que lo implementa ya existe (y no tiene licencia)

**Corea es el mejor emparejamiento deber↔oferta que esta KB ha medido en cualquier plano.**

**El deber se está moviendo, con hechos fechados.** Tras el incendio de un **hotel cápsula** en
Sogong-dong (Seúl, **marzo de 2026**), con una **turista japonesa fallecida** y el edificio **sin
rociadores** —no exigidos cuando se terminó—:

- **Mediados de marzo de 2026:** el Ministerio del Interior y Seguridad y la Agencia Nacional de
  Bomberos inspeccionaron **7 338 alojamientos de Seúl en cuatro días**.
- **Mayo de 2026:** Seúl **propuso al gobierno central** clasificar estos alojamientos como
  **`다중이용업소` (establecimiento de uso múltiple)**, lo que exigiría **rociadores
  independientemente de la superficie**. ⚠️ **ES UNA PROPUESTA: no hallé confirmación de
  promulgación. No venderla como ley.**
- **Noviembre de 2026:** Seúl designó **27 emplazamientos** —hoteles cápsula incluidos— sin rociador
  o con rociador simplificado como **objetivo prioritario de gestión**, con inspección in situ del
  alcalde Oh Se-hoon.
- **El denominador que define el mercado: más del 90 % de los alojamientos de Seúl no tiene
  rociadores**, y muchas propiedades pequeñas **no están legalmente obligadas** a tenerlos.

**Y el código ya existe, en coreano.** `pefp96-web/fire-safety-tools` (pusheado **hoy**) implementa
los números del **NFTC 101 y 203** como chequeos geométricos sobre PDF de plano, trae calculadora de
**plazo legal de inspección**, PWA de campo de 30 páginas y APK compilado — y menciona
**`다중이용업소` 590 veces**, `숙박` 47, `호텔` 8, `고시원` 6. **Es exactamente la categoría que el
regulador propone extender.** Normas nombradas en el árbol: 소방시설법 (74), 화재예방법 (42),
NFTC 203 (74), NFTC 101 (25), NFTC 102 (22), NFTC 303 (14).

⚠️ **Y no tiene licencia alguna** (11 nombres probados, 0 coincidencias en 73 ficheros; la única
licencia del árbol es la de una dependencia vendorizada, jsQR). **Especificación legible, no base de
código.**

**India — 36 regímenes y el deber se endureció este año.** Los servicios de bomberos son **materia
estatal**, así que el **fire NOC** se tramita y renueva por estado:

- **Goa, enero de 2026:** se hizo **obligatorio** un NOC vigente de la Directorate of Fire and
  Emergency Services **para casas de huéspedes y homestays**, y los documentos para registro nuevo de
  hotel pasaron de **3 a 7**.
- **Jammu, junio de 2026:** se dio a hospitales, hoteles y hospedajes **7 días** para presentar NOC.
- ⚠️ **Los umbrales se contradicen entre fuentes** (Delhi > 12 m o 4 plantas; Rajastán desde 9 m o
  500 m² por planta; Goa a cualquier tamaño; otra fuente «más de 20 habitaciones») **y también los
  plazos de renovación** (3 años vs 1 año). **No citar un umbral único para India.**
- ⚠️ **Una sola fuente de proveedor** afirma que el NBC 2016 fue reemplazado por **NBCS 2026** y que
  una reforma ≥ 1 000 m² dispara los estándares vigentes. **Fuente de baja autoridad: no publicar
  como hecho.**

**Japón — el deber existe y el artefacto es por propiedad.** La Ley de Servicio contra Incendios se
aplica por **cuerpos de bomberos locales**, de forma **independiente de la autoridad que registra el
alojamiento**, y las solicitudes de licencia de ryokan requieren **visita de preinspección antes de
emitir la licencia**. El artefacto observable son **avisos por propiedad**: HOTEL MYSTAYS publicó
inspecciones de equipo contra incendios para Kanazawa Katamachi (**2026-07-15/16**), Nagoya Nishiki
(**2026-07-31** y **2026-01-08**), Soga (**2026-05-22**) y Ueno East (**2026-05-12**), cubriendo
megafonía, megafonía de emergencia y alarma, con **entrada a cada habitación en presencia de personal
de recepción**. ⚠️ **Sin dato nacional agregado: la FDMA no fue leída. Hueco declarado.**

**China:** **GB 55037-2022** está implementado en el catálogo de reglas de
`mrfu7777/AI-Automated-Code-Compliance-Checking-System` (altura, uso, nº de plantas, resistencia al
fuego, **dimensión de salida, distancia de recorrido**) — con **todos los derechos reservados**.

**Australia:** `audreeedale/Fire-Equipment-Inspection` sembra direcciones **NSW**, y su agenda
anual/semestral/mensual refleja práctica local. ⚠️ **NCC 2026 y clase 3 (alojamiento): buscado y no
hallado; la ABCB no fue leída. Hueco declarado, no ausencia.**

**Oportunidad, y es la de mayor valor del plano:** Corea tiene **el deber en movimiento**, **el
denominador** (>90 % sin rociadores; 7 338 propiedades ya inspeccionadas en una sola ciudad) y **la
aritmética ya escrita por un practicante habilitado** — sin licencia. Reimplementar esas tablas
**clean-room** sobre `voxelization_toolkit` (MIT) y `ifc_checker` (MIT) es un encargo con demanda
regulatoria fechada y especificación disponible. **No existe en ninguna otra región esa combinación.**


#### Añadido 2026-12-03 (34.ª pasada) — plano de la propina: la regla más computable del plano está aquí, y no tiene una línea de código

**Filipinas — la aritmética más limpia que este KB ha encontrado en cualquier plano.** La
**Republic Act 11360**, aprobada el **2019-08-07**, modificó el **art. 96 del Código del Trabajo**:
**el 100 % del cargo por servicio va a los empleados cubiertos**, frente al reparto anterior de
**85 % empleados / 15 % dirección**, que quedó eliminado. El reglamento revisado es el
**Department Order n.º 242, serie de 2024 (DO 242-24)**, que sustituyó al DO 206-19, y añade las
reglas que hacen de esto un problema de software:

| Regla de DO 242-24 / RA 11360 | Forma computable |
|---|---|
| Reparto «íntegro y **a partes iguales**, según **horas o días efectivamente trabajados**» | División exacta sobre el fichaje. No admite discrecionalidad |
| Pago **al menos dos veces al mes**, con **no más de 16 días** entre pagos | Condición de calendario verificable sobre el historial de pagos |
| Cubiertos los **no regulares** y los **desplegados por contratistas**; excluidos los **directivos** | Predicado sobre el padrón de personal, no sobre el contrato |
| **No cuenta** para el cumplimiento del salario mínimo | Prohíbe exactamente la compensación que un sistema ingenuo haría |
| Cláusula de **no disminución** de beneficios | Comparación contra el estado anterior: exige historial |

**Y la medición que convierte esto en oportunidad: `service charge distribution employees` devuelve
2 resultados en GitHub y los dos son basura** (unos términos de servicio de Swedbank y los de
NiceHash). **La regla más adjudicable del plano entero tiene CERO software abierto.** Existe en
cambio una calculadora **cerrada** de terceros (`sweldoph.com/calculators/service-charge`): el nivel
de entrada está ocupado, pero por una página web, no por una plataforma.

**India — prohibición, y por tanto ningún artefacto.** Las directrices de la **CCPA del
2022-07-04** prohíben añadir el *service charge* de forma automática o por defecto, cobrarlo bajo otro
nombre, obligar a pagarlo, negar el servicio a quien lo rechace y añadirlo antes del GST. El
**Tribunal Superior de Delhi las confirmó el 2025-03-28** (jueza Prathiba M. Singh), desestimando los
recursos de **FHRAI** y **NRAI**, calificando el cargo obligatorio de **práctica comercial desleal**
porque induce a creer que es un impuesto, y condenando a **1 lakh de rupias a cada recurrente** para
el fondo de bienestar del consumidor. En **abril de 2025** la CCPA actuó de oficio contra **cinco
restaurantes de Delhi** que no habían devuelto el cargo. ⚠️ **Se informa de un recurso ante un
tribunal de división cuyo resultado NO pude confirmar:** tratar la regla como vigente, pero no
venderla como definitiva.

⚠️ **Y la trampa terminológica de la región, que corrompería la KB si no se dice:** en India
**«gratuity» NO significa propina**, sino la indemnización por antigüedad de la **Payment of Gratuity
Act 1972**. Una búsqueda en inglés de herramientas de propina devuelve el ecosistema indio de
liquidaciones —`CrmLeaf/gratuity-calculator`, MIT y bien hecho— que **no pertenece a este plano**.

**Resto de APAC — hueco declarado, no ausencia.** Busqué cambio normativo 2026 en **Japón, Corea,
Singapur y Australia y no encontré ninguno**: sólo normas de costumbre en blogs de viaje, que no son
fuente para un encargo. Lo que sí quedó registrado, por regiones: en **Japón** la propina no es
costumbre y el *service charge* suele venir incluido en hoteles y restaurantes; en **Corea** los
establecimientos de gama alta suelen incluir un **10–15 %**; en **Singapur** la cuenta lleva
habitualmente un **10 % de service charge** más GST. ⚠️ **Una de esas fuentes cita «7 % de GST», que
está caducado —el GST singapurense está en el 9 % desde 2024—: ejemplo de por qué una guía de viaje
no sirve como fuente normativa.** Las cifras de salario mínimo australiano aparecieron en conflicto
(**26,44 A$/h** frente a **23,23 A$/h**) y **no las cito**. **No leí la Fair Work Ombudsman, ni el
MOM singapurense, ni fuente coreana primaria: eso es cobertura que falta, y una próxima pasada la
debe tomar.**

**Suministro abierto medido en APAC: CERO repositorios.** Ninguno de los 14 repos del censo
implementa la regla filipina, la india ni ninguna otra de la región.

#### Añadido 2026-12-03 (pasada 35) — plano del viajero fallecido: la región que regula la ENTRADA del cuerpo, no su salida

**La asimetría que ordena la región:** en NA y EMEA la norma pesa sobre **la salida** (coroner,
permiso de exportación, *laissez-passer*). En APAC lo medido pesa sobre **la entrada**, y en un caso
la prohíbe de hecho.

| País | Obligación medida | ⚠️ |
|---|---|---|
| **Singapur** | **Coffin (Import) Permit** de la **NEA**, emitido junto al permiso de cremar o inhumar. **A extranjeros no se les suele permitir el ingreso del cuerpo para INHUMACIÓN por falta de espacio**: la vía real es la cremación. Aduana: **sin permiso ni GST** para restos, huesos o cenizas | la exención aduanera **no** exime el permiso de la NEA: son dos trámites |
| **Australia** | restos completos: contenedor **herméticamente sellado**, bajo dirección o control de **un coroner o un director funerario australiano**; si falta documentación, se puede pedir permiso a un oficial de bioseguridad. **Cenizas: sin restricción alguna** — ni permiso, ni certificado de defunción, ni certificado de cremación | cenizas mezcladas con tierra **sí** activan requisitos |
| **Japón** | la embajada australiana en Tokio afirma que **no hay leyes japonesas, nacionales ni locales, que regulen la EXPORTACIÓN de restos**; las transportistas exigen de hecho **ataúd forrado en metal** | ⚠️ **conflicto de fuentes declarado**: un proveedor comercial afirma que el **MHLW** publicó un documento al respecto. **No resuelto; no citar una versión como oficial** |
| **Corea del Sur** | **nada encontrado** | ⚠️ **hueco de cobertura declarado, no ausencia**: se buscó junto a Japón, Singapur y Australia y **no devolvió resultado alguno**. Una pasada futura debe ir a fuente coreana directa |
| **Filipinas (origen de flujo)** | el caso se opera por **OWWA**, **DMW** y las **Migrant Workers Offices**; en 2026 se repatriaron restos desde Arabia Saudí, Kuwait y EAU con el **empleador** costeando el traslado | **ninguna norma ni plazo 2026 hallado**: son notas de prensa, no regulación |

**Oportunidad, y es distinta a la de las otras regiones:** el corredor **Golfo → Filipinas /
Indonesia** es de altísimo volumen, está **operado por agencias estatales de origen** y la
contraparte que paga es **el empleador**. Eso convierte el caso en un **expediente laboral**, no
funerario: salario pendiente, beneficio de fin de servicio y traslado se liquidan juntos
(documentado en los casos de 2026). **Un expediente que una las tres cosas no existe en software
abierto** — y el comprador natural es la agencia estatal de origen, no la funeraria.
⚠️ En marzo de 2026 el secretario filipino de Trabajadores Migrantes declaró estar preparado para
ordenar la **repatriación obligatoria de ~2,4 millones** de trabajadores en Medio Oriente si
escalaba el conflicto: **es una contingencia declarada, NO una norma vigente. No venderla como tal.**

**Contexto AI de la región:** Booking.com sitúa en **~64 %** los viajeros APAC que usan IA; Expedia
reporta **79 %** de las empresas de viajes de la región ya usando IA y **97 %** con planes de
hacerlo; Trip.com reporta pedidos asistidos por IA creciendo **~400 %** interanual. ⚠️ Encuestas de
distinta metodología, no comparables entre sí. En julio de 2026 el regulador chino multó a Trip.com
Group con **USD 763 M** por infracciones antimonopolio.

#### Añadido 2026-12-03 (pasada 36) — el plano de la sustracción internacional de menores

**La región se divide en dos mitades que piden productos distintos: Estados parte con ejecución
cuestionada, y Estados no parte donde el Convenio simplemente no aplica.**

| Estado | Situación medida | Qué implica para un producto |
|---|---|---|
| **Japón** | Parte desde el **1 de abril de 2014**. Reforma de custodia con **efecto 1 de abril de 2026** que introduce la autoridad parental conjunta tras el divorcio | ⚠️ **NO SOBREVENDER**: los comentaristas están **divididos**; uno sostiene que la reforma «no transforma fundamentalmente el modelo japonés de custodia residencial ni refuerza significativamente los mecanismos de ejecución» |
| **Japón — ejecución** | Se señala la ausencia de sanción penal para la sustracción parental interna, con la ejecución dependiendo de cumplimiento voluntario | ⚠️ Fuente de **baja autoridad** (wiki no editorial). El MOFA afirma aplicar el Convenio «de forma sostenida» y el Ministerio de Justicia que trata los casos «apropiadamente». **No citar ninguna de las dos versiones como oficial** |
| **Japón — aviso operativo útil** | El MOFA advierte que **tener una carta de consentimiento de viaje no exime del deber de restituir** bajo el Convenio | Regla de negocio directa: el permiso de viaje (plano de la pasada 32) **no es defensa** en este plano |
| **Corea del Sur** | Designada incumplidora por EE. UU. **cinco años consecutivos** (la de 2026 es la quinta) | Cuenta de remediación con historial documentado y público |
| **India** | **No es parte** del Convenio de 1980 y **no tiene ley interna específica**. El informe de EE. UU. la cita por patrón de incumplimiento. Los casos van por **habeas corpus ante un Tribunal Superior** | El producto **no es un expediente de Convenio**: es litigio constitucional. Modelo de datos distinto |
| **India — historia legislativa** | **218.º informe de la Comisión de Derecho (2009)** recomendó la adhesión; **proyecto de 2016** («Civil Aspects of International Child Abduction Bill»); el Ministerio de la Mujer y la Infancia la rechazó: «*no vamos a firmar el Convenio de La Haya*» | No encontré evidencia de cambio en 2026. **No vender adhesión inminente** |
| **China** | **No es parte** (sí **Hong Kong y Macao**) | Igual que India: fuera del mecanismo |

**El único activo de código de la región es doctrina interna, no herramienta:**
`YONHKAN11/child-abduction-family-law-research`
(https://github.com/YONHKAN11/child-abduction-family-law-research) — estudio de un abogado de
Nanjing sobre **抢夺藏匿未成年子女** (arrebato y ocultación de hijos menores) en derecho **interno**
chino, con jurisprudencia de varios tribunales. **Su `LICENSE` son 7 bytes: `CC0 1.0`** — sin texto
de cesión y con un identificador que **no es SPDX válido**. Y `jsontype/for-child-abduction`
(https://github.com/jsontype/for-child-abduction, MIT, 1*, 2023-07-25) es activismo coreano, no
software de caso.

**Dato contraintuitivo que conviene usar:** según el quinto estudio estadístico de la HCCH
(solicitudes de **2021**), la tasa de restitución de los **Estados de Asia-Pacífico fue SUPERIOR a
la global** (39 %). La región con la ejecución más criticada no es la de peor tasa medida.
⚠️ El estudio tiene cinco años y no publica duración media.

⚠️ **Huecos declarados:** no resolví el estatus de Corea ni de Japón bajo el **Convenio de La Haya
de 1996** (protección del niño), ni las Autoridades Centrales de Australia, Nueva Zelanda o
Singapur. **Oferta de repositorios de caso en la región: cero.**


#### Añadido 2026-12-03 (pasada 37) — plano del teleférico: ★ la región que tiene el CÓDIGO, y es el hallazgo que invierte la narrativa habitual

**En este plano APAC no es un hueco de cobertura: es la única región del mundo con oferta de software
del lado del obligado.** Los **dos únicos repositorios del plano** que no sirven al esquiador son
asiáticos:

| Repo | Región | Licencia | Qué es |
|---|---|---|---|
| https://github.com/wyw14/cry-117 | China (README en chino) | ⚠️ **sin licencia en ningún nivel** | **el único servicio de operación y rescate de teleféricos de todo GitHub**: 95 ficheros, 76 Go, 14 paquetes de dominio (`brake`, `grip`, `interlock`, `rescue`, `weather`, `journal`…) |
| https://github.com/Maar10Herr/japan-rail-water-atlas | Japón | GPL-3.0 + `NOTICE.md` ejemplar | **la única capa cartográfica de teleférico de la región**: atlas de transporte de pasajeros con capa *ropeway* entre rail, tranvía, monorraíl y ferry |

**★★★ Y LA LECCIÓN QUE SE LLEVA TODA LA FLOTA: diez consultas en inglés sobre el lado del deber
devolvieron CERO repositorios en todo GitHub.** `cry-117` apareció **sólo porque su campo
`description` está en inglés** mientras toda su documentación está en chino (`BENZHI_README.md`:
«proyecto CableRide implementado en Go, un servicio de control conjunto de operación y rescate de
teleféricos de pasajeros, que coordina estación, cabina, línea, accionamiento, frenado, enclavamiento
meteorológico y toma de control de rescate»). Si el autor hubiera escrito también la descripción en
chino, este KB habría publicado «cero oferta mundial» y **habría sido falso**. Ver sección 237.

⚠️ **Y no se puede usar: `cry-117` no tiene licencia** (verificado con `find -maxdepth 3` y matcher
tolerante a sufijos: ninguna). Todos los derechos reservados. **Vale como especificación de dominio
leída, no como dependencia** (Receta 116).

**La regulación de la región es la peor evidenciada de las cuatro, y hay que decirlo así.**

**China.** Las **inspecciones anuales obligatorias** del teleférico son **reportadas por el
operador**, no leídas de la ley. Lo medido y fechado: Huangshan practica **cierres anuales
escalonados por línea** —**Yuping del 4 al 28 de enero** y **Yungu del 29 de enero al 13 de febrero
de 2026**— y un reportaje de *People's Daily* / *Global Times* de **febrero de 2026** describe
equipos de mantenimiento inspeccionando la línea del teleférico de Yungu **de noche, con el servicio
en marcha**. ⚠️ **La base legal NO se verificó:** la cita de la «Special Equipment Safety Law»
proviene de un **blog comercial de viajes** sobre el mantenimiento del teleférico de Tianzishan, no
del texto. **Las reglas TSG de equipos especiales de la SAMR para teleféricos de pasajeros no se
localizaron: hueco declarado.** No citar una base legal china en una propuesta sin leerla.

**Japón.** **No se encontró ninguna norma de 2026**, y **las reglas de 索道 del MLIT no se
localizaron: hueco declarado.** El caso localizado es histórico pero instructivo: el **teleférico del
monte Kongō** (Osaka) fue suspendido en **marzo de 2019** después de que una inspección de resistencia
sísmica posterior al terremoto de Osaka de 2018 hallara **ambas estaciones insuficientemente
resistentes**, y la línea acabó **descontinuada**. **Es el único caso medido en el que una inspección
CIERRA una línea de forma definitiva** — el argumento más fuerte del plano frente a un operador que
trate la inspección como trámite.

**Proyecto transfronterizo, sin confirmar:** el teleférico internacional
**Blagoveshchensk–Heihe** (Rusia–China) se reportó en **mayo de 2026** con una disponibilidad técnica
del **93 %** y apertura prevista en **agosto de 2026** según fuentes rusas. ⚠️ **No se encontró
confirmación de que haya abierto.** Sería el primer teleférico internacional de pasajeros entre dos
países de la región; verificar antes de mencionarlo.

**Contexto general de la región (no específico del plano):** Booking.com sitúa en **64 %** los
viajeros APAC que usan IA al planificar o durante el viaje, y el informe *Future of APAC Travel 2026*
de Expedia sitúa en **79 %** las empresas de viajes de la región que ya usan IA y en **97 %** las que
piensan usarla. Trip.com reportó un crecimiento de **≈400 % interanual** en volumen de pedidos
asistidos por IA. La SAMR multó a Trip.com Group por infracción de la ley antimonopolio — **es un
caso de competencia, no una regla de IA**. ⚠️ Metodologías distintas y no comparables entre sí.

#### Añadido 2026-12-04 (pasada 38) — el cupo de peregrinación asignado por el Estado

**APAC ES EL PLANO.** Concentra los tres cupos mayores del mundo, es la única región con una
**fórmula de reparto escrita en ley**, y es **la única región donde existe código de este plano**.
Ninguna otra región de este KB había reunido las tres cosas a la vez.

**Cupos 1447 AH / 2026, con su grado de confianza declarado uno por uno:**

| País | Cupo 2026 | Mecanismo de asignación | Confianza |
|------|-----------|-------------------------|-----------|
| Indonesia | **221.000** (203.320 regular + 17.680 especial) | Fórmula proporcional por **longitud de lista de espera**, Ley **14/2025** | **Alta** — múltiples fuentes concuerdan, incluido Kemenag |
| Pakistán | **179.210** | ~**60% esquema de gobierno / 40% operadores privados**; solicitudes abiertas ago-2026, reportado *first-come, first-served* | Media — cifra consistente, mecanismo de prensa |
| India | **175.025** | **Haj Committee of India** (cuota de gobierno) + operadores privados el resto; **sorteo** | Media — cifra consistente |
| Malasia | **31.600** (una fuente da ~31.000) | **Tabung Haji**, por depósito y antigüedad | Media-baja — dos valores |

⚠️ **Discrepancia estructural que hay que decir antes de usar la tabla: varias fuentes etiquetan las
cifras de India y Pakistán indistintamente como 2026 o 2027, y algunos sitios las redondean a
180.000 / 175.000 / 179.000.** Un agregador admite explícitamente que sus puestos 11–25 vienen de una
fuente secundaria y **no son cifras de 2026 confirmadas**. Las tres cifras más consistentes entre
fuentes son Indonesia 221.000, Pakistán 179.210 e India 175.025. **Ninguna procede de publicación
oficial saudí.**

**★★★ EL ARTEFACTO COMPUTABLE DEL PLANO ESTÁ EN INDONESIA, ES NUEVO, Y NO TIENE IMPLEMENTACIÓN
ABIERTA.** Por **primera vez** el reparto provincial indonesio se hizo con una **fórmula proporcional
basada en la longitud de la lista de espera**, por mandato de la **Ley n.º 14 de 2025**; el cupo
regular se distribuyó a cada provincia **según los datos de inscritos registrados en el sistema
SISKOHAT** (Sistem Komputerisasi Haji Terpadu) del Ministerio de Asuntos Religiosos **con fecha de
corte 16-sep-2025**; y el Ministerio declara que el reparto por lista de espera se usará **al menos
tres años**. La oficina de Kemenag Aceh Tengah verificó candidatos contra SISKOHAT para la asignación
2026, fijada en el **80% del cupo provincial**.

**Por qué esto importa más que cualquier cifra de mercado del plano:** es una **fórmula pública, con
fecha de corte, sobre un padrón nominal estatal, con horizonte declarado de tres años y efecto
distributivo entre 38 provincias**. Es decir, **exactamente la forma de artefacto que este KB sabe
explotar** (regla de la pasada 8: una obligación que se paga con un cálculo produce código). Y el
censo dice que **ese código no existe en abierto**: `siskohat` devuelve **4 repos** en todo GitHub,
`hajj quota` **1** y `haji kuota` **1**. **Hueco limpio y fechado.**

**APAC es también donde está TODO el suministro de código del plano, y es un suministro de una forma
muy concreta:** el largo plazo indonesio/bengalí de aplicaciones de agencia en **Laravel y
CodeIgniter**, con 0–6 estrellas y **mayoritariamente sin licencia** (ver `repos/foundations.md` y la
auditoría de licencias de `repos/trending.md` de esta pasada). **No hay un solo repo de plataforma
del plano con tracción: el máximo medido en todo el plano es 6★.**

**Malasia, el número que convierte el plano en un problema de asignación y no de reserva:** la espera
por Tabung Haji se reporta en **30–40 años**. Una fuente recoge que en **oct-2026** el ministro habló
de un plan para recortar la espera **«de unos 150 años a menos de 70»** con depositantes necesitando
**RM 15.000** de ahorro ⚠️ **la cita está TRUNCADA en la fuente y la cifra de 150 años no se pudo
confirmar: NO CITAR SIN VERIFICAR.** Pero la dirección es inequívoca y es la tesis del plano: **el
cuello de botella no es vender el viaje, es repartir un bien soberano de suma fija.**

**India, el único calendario de este plano con fechas futuras verificables:** solicitudes de Hajj
**2027** del **22-jun-2026 al 24-jul-2026**, con **sorteo el 30-jul-2026**. Es el artefacto más
cercano a un «plazo computable» que ofrece la región fuera de Indonesia.

⚠️ **Huecos declarados de APAC:** no se localizó el cupo de **Bangladesh** (uno de los mayores del
mundo), ni **Irán**, **Turquía** (ver EMEA), **Nigeria** ni **Egipto**. No se leyó el **texto primario
de la Ley 14/2025** indonesia, ni la fórmula exacta de proporcionalidad (sólo su descripción en
prensa y en un portal de Kemenag). No se consultó `haji.kemenag.go.id/eis` más allá de su aparición
en resultados de búsqueda.

#### Añadido 2026-12-04 (pasada 39) — el traslado del paciente vivo: REGULACIÓN SÍ, MONOPSONIO ESTATAL, Y CONTRATOS A DIEZ AÑOS

**La región tiene lo que a EMEA le falta (deber público) y lo que a North America le falta
(coordinación clínica centralizada), y aun así la oferta abierta es cero. La razón es el COMPRADOR.**

**Australia, y es donde está todo lo medible:**
- **Victoria:** las **Non-Emergency Patient Transport Regulations 2026** (**SR 26/2026**, texto en
  AustLII, borrador de exposición publicado en enero de 2026) **definen en la norma** el
  *«aeromedical service»* como un servicio de transporte no urgente de pacientes **por vía aérea** y
  le dedican regulación propia, con remisión a **CASA**. ⚠️ **No se leyó el instrumento completo ni
  se comprobó contra la gaceta oficial.**
- **Queensland:** una directiva sanitaria **en vigor desde el 2026-06-19** obliga a toda instalación
  del sistema con capacidad de ingreso a usar **Retrieval Services Queensland** para la
  **coordinación clínica de TODO traslado y recuperación aeromédica.** ★ **Esto es un sistema de
  registro único y obligatorio por decreto: el portón §201 de esta KB («el sistema de registro que ya
  posee el dato») en su forma más pura.**
- **Territorio del Norte:** el **RFDS** (SA/NT) ganó el contrato del *Top End Medical Retrieval
  Service*, **10 años desde el 2027-07-01**; **CareFlight perdió en 2026** la renovación y seguirá
  cubriendo evacuaciones interestatales.

★ **LA LECTURA COMERCIAL, Y ES UNA ADVERTENCIA MÁS QUE UNA OPORTUNIDAD: el comprador no es un mercado,
son tres o cuatro servicios estatales de salud que adjudican por licitación a DIEZ AÑOS.** Eso
explica la oferta abierta cero mejor que cualquier inmadurez técnica: **con un adjudicatario único por
década, nadie tiene incentivo para publicar nada, y el ciclo de venta es el de la licitación, no el
del producto.** Es el portón de **incumbente** de esta KB, con el plazo más largo que la flota ha
registrado. **La vía de entrada es ser el proveedor técnico del adjudicatario, no competir con él.**

**Huecos APAC declarados, y son grandes:** **no se localizó ninguna regla de CASA específica de 2026**
(sólo la mención de que un operador opera «conforme a estándares CASA»); **Japón, China, India, Corea,
Singapur, Indonesia, Malasia, Filipinas, Tailandia, Taiwán y Nueva Zelanda NO ALCANZADOS** en el
plano. **El `aeromedical` indio y japonés son terreno sin medir, no terreno vacío.**


#### Añadido 2026-12-05 (pasada 40) — el turismo médico electivo: ★ LA REGIÓN DEL VOLUMEN, Y LA ÚNICA QUE REGULA AL FACILITADOR POR LEY

**El hecho que ordena la región:** APAC concentra el volumen de pacientes del plano y es **la única
región que regula a la figura del INTERMEDIARIO**, no solo al hospital. Para un encargo eso cambia el
sujeto de la propuesta: **el cliente obligado puede ser la agencia, no el centro.**

**COREA DEL SUR — el régimen más explícito del mundo sobre el facilitador** (fuente secundaria citando
normas oficiales): **quien atrae pacientes extranjeros DEBE REGISTRARSE ante el gobierno**, por el
**art. 6 de la *Act on Support for Overseas Expansion of Medical Services and Attraction of Foreign
Patients*** — y eso alcanza a agencias, facilitadores y servicios de concierge. Instituciones médicas
designadas: **de 90 a 112 desde 2026-10-01** (anuncio del Ministerio de Justicia de 2026-09-21).
Enmienda a la ley de pacientes extranjeros promulgada **2026-05-26**, con efecto **un año después**.
Visado **C-3-3** para quien no entra sin visado o cuyo tratamiento excede la estancia permitida; la
**exención de K-ETA** para nacionales de países exentos se extendió a **2027-12-31** (confirmación KTO
de 2026-11-24). ⚠️ **Todo esto viene de un blog sectorial que cita las fuentes oficiales; no pude
abrir las originales. Verificar antes de cotizar.**

**INDIA — el mayor volumen y la barrera administrativa más baja:** desde **2019-08-30** un extranjero
puede recibir **cualquier tratamiento salvo trasplante de órgano SIN visado médico**; categoría de
visado **Ayush** creada en 2023; acreditación local **NABH** junto a JCI. **Y es la región donde el
vertical abierto encaja mejor: [`Bahmni/openmrs-module-bahmniapps`](https://github.com/Bahmni/openmrs-module-bahmniapps)
(160 ★, MPL-2.0 + apéndice clínico, 18.072 B sha `067a5a52a4f3`) está desplegado en hospitales indios.**

**TAILANDIA y MALASIA:** Tailandia supervisa por Ministerio de Salud Pública y Consejo Médico, con
acreditación nacional **HA / Advanced HA** sobre JCI, y ~**2,5 M** de pacientes internacionales/año
(secundario). Malasia opera el **MHTC** bajo el Ministerio de Salud, con acreditación **MSQH**, y
lanzó el **Malaysia Year of Medical Tourism 2026**. **Recuentos de hospitales JCI inconsistentes entre
fuentes (Tailandia: «62+» contra «más de 60»); no se citan como dato.**

★ **EL DATO DE CÓDIGO DE LA REGIÓN, Y ES EL ÚNICO ARTEFACTO DEL PLANO ATADO A UN PERFIL NACIONAL:**
[`healthymind-tech/Taiwan-Health-MCP`](https://github.com/healthymind-tech/Taiwan-Health-MCP) — **MIT**
(1.069 B, sha `6e3e91ad6352`), **173 ★**, push 2026-12-01: **63 herramientas MCP** sobre validación
**FHIR R4 / TW Core**. **Es la demostración de que el acoplamiento agente↔perfil nacional de salud ya
se construye en APAC y con licencia permisiva, mientras el resto del plano no pasa de 7 estrellas.**

**Marco de IA que cae sobre el mismo motor de decisión** (de pasadas anteriores de la flota, no
re-medido aquí): ley marco de IA de Corea en vigor en enero de 2026 (2026 año piloto), ley de IA de
Vietnam desde 2026-03-01, Ley Básica de IA de Taiwán aprobada en diciembre de 2025.

**Oportunidad:** **el sistema del facilitador registrado** — hay obligación legal, hay registro
estatal y hay **cero oferta abierta** (`medical tourism stars:>=10` = **0**, `facilitator` **0**).
Es la nominación (f) de §262 y el complemento natural de la garantía de pago.

**HUECOS DECLARADOS, sin maquillaje:** **no corrí NINGUNA consulta en japonés, coreano, chino ni
árabe** — exactamente el hueco que healthcare-22 encontró decisivo en APAC, dejado abierto a
conciencia. **No alcancé** Japón (Ley de Ventas a Plazos ni régimen de visado médico), Indonesia,
Filipinas, Tailandia a nivel normativo primario, Singapur, Vietnam, Hong Kong ni Nueva Zelanda.

#### Añadido 2026-12-05 (pasada 41) — APAC · el cupo de visitante: ★ LA ÚNICA REGIÓN QUE ESTÁ CONSTRUYENDO EL PORTERO EN 2026, Y LA TENDENCIA 114 PREDICE QUE LA OFERTA LLEGARÁ DESPUÉS

**Mientras NA y LATAM desmontan la capa de asignación anticipada, APAC la está levantando.** Es la
inversión regional de esta pasada y es un test prospectivo con fecha.

**La norma, con fecha:**
- **Monte Fuji.** Tasa de **¥4.000** por escalador, **en las cuatro rutas**, y **proceso de entrada
  obligatorio** por **Yamanashi o Shizuoka** antes de pasar los **controles del punto de entrada al
  sendero**. **Tope diario de 4.000 escaladores en la ruta Yoshida** (excluidos huéspedes de refugio).
  Pago en efectivo *in situ* o por adelantado en el **sistema de reserva en línea**. Y un rasgo que
  conviene no pasar por alto: **el acceso exige además superar una prueba.**
  ⚠️ **CONFLICTO DE FUENTES REGISTRADO:** una fuente sostiene que los ¥4.000 aplican a las cuatro rutas
  desde 2026; otra que desde el **2025-05-09** aplican a Fujinomiya, Gotemba y Subashiri. **Y una cifra de
  ~240.000 escaladores en 2026 que NO pude verificar contra recuento oficial: no se cita como dato.**
- **China** opera reserva de área escénica (**景区预约**) y de entrada (**门票预约**) a gran escala. ⚠️
  **No alcancé normativa primaria china: lo que sigue es evidencia de CÓDIGO, no de norma.**

**La oferta — y aquí hay que leer dos veces, porque el número crudo MIENTE:**
Crudo: **`景区预约` 123 / 25**, **`门票预约` 70 / 18**, **`入山料` 46 / 14**. Leído así, APAC superaría a
NA. 🔴 **Es ruido: los primeros puestos de las tres consultas son IDÉNTICOS entre sí Y con el control
negativo `冰箱修理` («reparación de refrigeradores»): `Dujltqzv/Some-Many-Books` 26.942 ★,
`cirosantilli/china-dictatorship` 3.397 ★, `gege-circle/.github` 2.141 ★. Son repos con bloques enormes
de texto CJK que casan con CUALQUIER consulta CJK** (mecanismo completo en `repos/trending.md` y §267).
⛔ **Y `stars:>=10` AMPLIFICA el error en vez de corregirlo: todos los repos-blob son de estrellas altas.**

**Oferta APAC REAL tras atribuir: DOS repos**, `nanbouking/WeTravel` (**383 ★**, 540 ficheros, portal de
景区 con 景点预约 y 停车预约) y `nanbouking/WeLibAppt` (**138 ★**, 468 ficheros, 门票预约 de museo **con
perfil de VISITANTE y perfil de GESTOR**). **Mismo autor (`易公子`), mismo día (2024-12-28), y LOS DOS SIN
FICHERO DE LICENCIA en 11 variantes.** `富士山 登山` **2 / 0**, `入場予約` **7 / 1**,
`예약 국립공원` **1 / 0**.

★★ **EL TEST PROSPECTIVO, Y ES EL ENTREGABLE DE ESTA REGIÓN: el Fuji creó en 2025–2026 las DOS
condiciones de la Tendencia 114 —un artefacto con fecha (el proceso de entrada pagado) y un portero que
lo comprueba (los controles del sendero)— y la oferta japonesa SIGUE EN CERO (`富士山 登山` 2 / 0, `入山料`
cero real tras atribuir).** ⇒ **PREDICCIÓN REGISTRADA: si la 114 es correcta, debe aparecer oferta
japonesa permisiva alrededor de la temporada de escalada de 2027. Si la temporada 2027 pasa con la tasa,
el tope y los controles en vigor y la oferta sigue en cero, LA 114 ESTÁ INCOMPLETA en su término de
portero y habrá que añadir el término que falta: probablemente QUIÉN está obligado a publicar.**

⚠️ **La hipótesis competidora, dicha por delante para que no se pueda ganar por ambigüedad:** el obligado
japonés es una **prefectura**, y la pasada 40 de este KB ya estableció (§258) que **hay que preguntar si
el obligado publicaría en GitHub siquiera.** **Una prefectura japonesa probablemente no.** Si eso es lo
que explica el cero, **el cero NO refuta la 114: la limita a obligados que publican.** Las dos lecturas se
distinguen en 2027 mirando **dónde** aparece el código, no si aparece.

**Oportunidad APAC:** (1) **es la región donde se construye el asignador**, porque es donde el portero se
está creando; (2) `WeLibAppt` se lee como **especificación del perfil de gestor** —la mejor que existe en
abierto— y **no se usa como código**; (3) **regularización de derechos**: 521 ★ de oferta regional sin
licencia, y pedir un fichero de licencia es el arreglo más barato del plano; (4) **unidad de facturación:
sitio × temporada × tope diario**, porque el tope es el parámetro que el regulador mueve.


#### Añadido 2026-12-06 (pasada 42) — APAC · el objeto perdido en custodia: ★★★ LA ÚNICA REGIÓN DEL MUNDO CON CÓDIGO DEL LADO DEL DEBER, Y LA CAUSA ESTÁ MEDIDA: SU NORMA ES DIRECCIONABLE POR MÁQUINA

**El hecho que ordena la región, y ordena el plano entero: las TRES piezas de software que modelan este
deber en todo el mundo son japonesas.** `akiba-labs/japan-lost-item` (**MIT**),
`satou-aaaaa/otoshimono-kimari` (sin licencia) y `Gaku1205/hakata-lost-found-auction` (sin licencia, el
lado de la **subasta**). Creadas el **2026-11-03**, el **2026-11-17** y el **2026-10-15**: **una ventana
de 33 días.**

★★★ **Y la causa NO es el registro — es la NORMA.** Japón **no** tiene registro cribable por API (la
búsqueda policial son consultas web por prefectura; `npa-go-jp/ishitsubutsu` **muerto** como control
negativo). Lo que tiene es la **法令API v2 de e-Gov**, con **identificador permanente por ley**
(遺失物法 = `418AC0000000073`) y **cita por artículo, párrafo e inciso** — y **tres servidores MCP ya
construidos encima** (`kannkyo/e-gov-law-mcp` **MIT**, `shuji-bonji/houki-egov-mcp` **MIT**,
`groundcobra009/hourei-mcp-server` 49 ★ **sin licencia**) más un archivo histórico vivo
(`kissge/elaws-history`, push del **2026-12-05**). ⇒ **Es el séptimo término de la ley de la flota
(§272), y esta región es su prueba.**

**El deber japonés, tal como está codificado en esos repos (leído de su código, no de la ley):** entrega
en **24 h** si se halló en una instalación y **1 semana** en la vía pública, y el incumplimiento
**extingue el derecho al premio** (art. 34(3)); **3 meses** de公告 y el objeto pasa al hallador (Civil
240/241), **6 meses** si es tesoro, **2 meses** para retirarlo (art. 36); **premio 5–20 %** del valor,
**a mitades con la instalación**, caduco al mes (arts. 28-29); **paraguas y ropa destruibles a las
2 semanas**; **¥100.000** como umbral de alto valor; y la categoría **特例施設占有者**, que permite a
**ferrocarriles, autobuses de línea, ferries, aerolíneas regulares y AEROPUERTOS quedarse el objeto** si
lo declaran en 2 semanas. ⚠️ **Un documento de identidad NUNCA pasa al hallador.**

**El resto de APAC, medido:** **India** tiene deber codificado y en inglés — **Commercial Manual cap.
XXII** de los ferrocarriles: **7 días** en estación terminal, **48 h** en el resto, luego Lost Property
Office **6 meses** y **subasta** — y **cero repos** (`lost property office railway india` 0,
`unclaimed consignment railway` 0). **Singapur** no tiene estatuto único: la apropiación se persigue por
el Código Penal. ⛔ **CHINA: HUECO INFORMADO. No encontré NINGUNA regla de retención ferroviaria o
aeroportuaria, ni en inglés ni con consulta CJK**, y la oferta china es el enunciado escolar más el suelo
de ruido de §278 — restándolo queda **un** repo real, `melodyne/laf-server` (93 ★, sin licencia,
abandonado en **2019**).

**La oportunidad:** **Japón es el único sitio del mundo donde este plano se puede entregar con cita
normativa automática desde el primer sprint** — y el adoptable es MIT. **India es el hueco grande de la
región**: deber escrito, en inglés, con subasta, operador estatal único y cero código. **Contexto de
adopción que lo sostiene:** Booking.com midió que **64 %** de los viajeros de APAC usa AI para planificar
o durante el viaje y Expedia que **79 %** de los negocios de viaje de la región ya usa AI; Trip.com
reportó un crecimiento de **~400 %** interanual en volumen de pedidos asistidos por AI; y Fliggy lanzó
una *skill* de agente de viaje para incrustar reservas sin integración compleja.


#### Añadido 2026-12-06 (pasada 43) — APAC · la piscina de uso público: ★★★ LA ÚNICA REGIÓN DEL MUNDO CON REGISTRO OBLIGATORIO Y CERTIFICADO CON CADUCIDAD — UN RELOJ, QUE ES LO QUE ESTA FLOTA SABE MODELAR, Y SIGUE SIN UNA LÍNEA DE CÓDIGO

**Lo que hay (fuente nombrada, no lectura primaria):** **Nueva Gales del Sur (Australia) opera el
Swimming Pool Register, un registro PÚBLICO y CONSULTABLE**, y su régimen es el más nítido del plano:

| Pieza | Qué dice |
|---|---|
| **Registro** | obligatorio, **y es previo**: la piscina debe estar registrada **antes** de que pueda emitirse cualquier certificado |
| **Certificado de conformidad** | **vigencia de 3 AÑOS** |
| **Certificado de NO conformidad** | **vigencia de 1 AÑO**, o hasta que se emita uno de conformidad |
| **Quién inspecciona** | el **municipio** o un **certificador privado habilitado** |
| ⚠️ **El chokepoint** | se exige para **VENDER y para ARRENDAR** — y **con un certificado de no conformidad NO se puede arrendar** |
| **Barrera** | **AS 1926.1** |

★★★ **POR QUÉ ESTO ES LA MEJOR OPORTUNIDAD DEL PLANO EN TODA LA KB: es un RELOJ, no una química.**
Registro previo + caducidad de 3 años + caducidad de 1 año + un acto prohibido mientras el reloj esté
en rojo. ⚠️ **Y el arrendamiento es precisamente el acto del alojamiento turístico**: una propiedad con
piscina que se alquila a visitantes **está exactamente en el chokepoint**. **La flota lleva pasadas
modelando relojes de retención, de caducidad y de plazo; este es el mismo objeto.**

⛔ **Y el cero, que es el más desconcertante de la pasada:** `swimming pool compliance australia`
**0 repos**; `swimming pool register` **7** (ninguno es el de NSW); `pool certifier` **26**; y el
control negativo inventado **`nsw-gov/swimming-pool-register` está MUERTO** — **el registro
obligatorio más claro del mundo no tiene repositorio ni API publicada.** ⇒ **Hay registro, hay
caducidad, hay chokepoint, hay certificadores privados que son un mercado, y no hay una línea de
código abierto.** ⚠️ **Antes de llamarlo hueco de mercado, aplicar §283: no he comprobado si el
registro de NSW entrega EN BLOQUE o sólo de a una consulta. Si es lo segundo, el cero está explicado y
el entregable es del lado del certificador, no del consultante. ES LA PRIMERA COMPROBACIÓN DE LA
PASADA 44.**

**El resto de la región, medido y declarado como hueco informado:** `プール 安全` **1** (japonés),
`游泳池 安全监控` **0** (chino). ⚠️ **No encontré régimen de piscina de uso público para Japón, China,
India, Singapur ni Nueva Zelanda, ni en inglés ni en lengua propia. NO afirmo que no exista: afirmo que
este sondeo no lo encontró, y que la región está medida sólo en Australia.** Es un hueco de
investigación, no un hallazgo.

**Contexto de adopción de AI en la región, que es el que paga la conversación:** 79 % de las empresas
de viaje de APAC ya usan AI y 97 % prevé usarla; 64 % de los viajeros usa AI al planificar o durante el
viaje; y **35 % declara que los sistemas heredados frenan la adopción** — que es exactamente la
situación de una cadena hotelera con piscinas en varios estados australianos y una carpeta por
instalación.


#### Añadido 2026-12-06 (pasada 44) — APAC · la garantía de pago: ★★★ LA ÚNICA REGIÓN DEL MUNDO CON UN RIEL ESTATAL NACIONAL RESPALDANDO UNA IMPLEMENTACIÓN DE REFERENCIA ABIERTA — Y LLEVA DIECIOCHO MESES SIN UN COMMIT

**Lo que hay (fuente nombrada, no lectura primaria):** la India construyó lo que ninguna otra región
tiene: el **NHCX (National Health Claims Exchange)**, de la **National Health Authority** dentro de la
**ABDM (Ayushman Bharat Digital Mission)** — un intercambio nacional de siniestros de salud **con
implementación de referencia abierta**.

- **Lanzamiento reportado: 2026-06-29**, junto con otras plataformas de ABDM.
- **Lado asegurador: prácticamente completo** — una fuente sectorial afirma que **todas las aseguradoras
  ya están en NHCX**. Una fuente anterior y sin fecha habla de 12 aseguradoras y 1 TPA integrados.
- **Lado hospitalario: ES EL CUELLO DE BOTELLA, y está dicho por el propio programa** — el *NHCX
  Innovation Meet* del **IIT Hyderabad (marzo de 2026)** dedicó una jornada a **las barreras y
  facilitadores de la adopción hospitalaria**.
- **Escala del sustrato (ABDM, a mayo de 2026):** **880 M+ cuentas ABHA**, **500.000+ instalaciones
  sanitarias registradas** y **860.000+ profesionales**; la propia fuente advierte que las cifras
  **requieren interpretación cuidadosa** y que la mayor caída del embudo de adopción está **entre M2 y M3**.

**★★★ LA OPORTUNIDAD, Y ES LA MÁS LIMPIA DE LAS CUATRO REGIONES:**
**`Swasth-Digital-Health-Foundation/hcx-platform` — MIT verificado (1.089 B / `d3d50d3073bf`), 10★ y
14 forks, y SIN UN COMMIT DESDE 2025-06-19.** Dieciocho meses quieto **mientras el programa estatal que
lo usa se relanzaba**. ⇒ Es **el único artefacto abierto del mundo en este plano respaldado por un
programa estatal nacional**, es **MIT** (Globant puede construir encima y cerrar el derivado), **tiene
14 forks que prueban demanda real**, y **está huérfano**. **La entrega es un fork mantenido con commit
fijado, más el conector del lado hospital que el propio programa declara faltante.** Riesgo a decir:
`NHCX health claims exchange` y `HCX health claim exchange` dan **3 repos cada uno** — **el ecosistema
de código es minúsculo y el bus factor es de un dígito.**

⚠️ **UN DATO DE ALTO VALOR SIN CONFIRMAR, Y NO SE USA COMO ANCLA:** una fuente secundaria afirma que
**todo siniestro cashless debe procesarse en TRES HORAS desde la autorización de alta**. **No se pudo
confirmar contra fuente oficial.** Si es cierto, **APAC pasa a ser la única región con un RELOJ sobre la
garantía de pago** — y esta flota sabe modelar relojes. **Es el ítem de mayor valor del plano: queda
anotado como pregunta, no como hecho.**

**El resto de APAC no tiene riel propio de este plano**, y conviene decirlo: no se encontró instrumento
equivalente en Japón, Corea, Australia ni el sudeste asiático. Lo que sí hay es **la demanda más alta
del mundo del lado del viajero**: **64 % de los viajeros APAC usan AI** para planificar o durante el
viaje (Booking.com), **79 % de los negocios de travel de APAC ya usan AI y 97 % planea hacerlo**
(Expedia Group), y Trip.com reportó **~+400 % interanual** en volumen de órdenes asistidas por AI. Nota
de riesgo regulatorio **no específico de AI**: el regulador chino multó a Trip.com Group con **~763 M USD**
por infracciones antimonopolio (julio de 2026).
#### Añadido 2026-12-08 (pasada 45) — APAC · el tiempo de conducción del autocar: ⚠️ LA REGIÓN DONDE EL REGISTRO SIGUE SIENDO PAPEL POR DEFECTO — Y POR ESO SU CERO DE CÓDIGO TIENE UNA CAUSA, NO UN MISTERIO

**Japón — el único régimen del mundo que regula el autocar por «tiempo de SUJECIÓN», no por tiempo de
conducción.** El **改善基準告示** (notificación de estándares de mejora para conductores profesionales) se
aplica a conductores de **autobús** desde **abril de 2024** (Reiwa 6), y lo medido es:

| Magnitud | Límite medido |
|---|---|
| Sujeción (**拘束時間**) mensual | **≤ 281 h**; caso especial **3.300 h/año** con hasta **310 h** en un mes |
| Sujeción diaria | **≤ 13 h** en general, **máximo 16 h**, y **más de 15 h sólo dos veces por semana** |
| Descanso | **≥ 9 h consecutivas**; fraccionable **sólo** en servicio de larga distancia con pernocta |
| Conducción continuada | **≤ 4 h** |
| Ventana de cómputo | 4 semanas (28 días) **o** el mes natural, **el período más corto** |

⚠️ **FUENTE SECUNDARIA DECLARADA: esto viene de una guía Q&A de un tercero, NO de la notificación del
MHLW.** Y ⚠️ **la consulta específica de 貸切バス (autocar de fletamento) no devolvió nada propio: las cifras
de arriba son las GENERALES de conductor de autobús, no una regla de autocar turístico.** **No se presenta
como regla del fletamento.**

⇒ **Y la consecuencia de diseño, que es lo que hay que llevarse: el concepto japonés no es «horas al
volante» sino «horas sujeto al empleador». Un motor 561/2006 —que modela conducción, pausa y descanso— NO
calcula 拘束時間, porque la magnitud primaria es distinta.** Ningún artefacto medido en este plano lo
implementa. **El régimen japonés exige un modelo propio, no una traducción del europeo.**

**Australia — el **HVNL** y la pieza que explica el cero.** Los conductores de autobús regulado por fatiga
deben registrar trabajo y descanso en un **National Driver Work Diary en PAPEL** o en un **Electronic Work
Diary (EWD)**; el diario viaja con el conductor y los registros llegan al *record keeper* en **21 días**;
obliga a quien trabaja **a 100 km o más de su base** bajo horas estándar, y a cualquier distancia bajo BFM,
AFM, ACA-Fatigue o exención. **Cobertura: NSW, VIC, QLD, SA, TAS y ACT — NO WA ni NT.**
⚠️ **CONFLICTO DE FUENTES REGISTRADO: las fuentes comerciales dicen que el EWD es VOLUNTARIO; el propio
NHVR dice que «se está desarrollando un enfoque de adopción nacional del EWD» por NHVR y NTC para los
ministros de transporte, y una tercera fuente sitúa mejoras del EWD de nueva generación «desde mediados de
2026». Se registra la discrepancia; la página del NHVR es la más autorizada.** Modificaciones de 2026 en los
reglamentos de NSW y QLD (texto de QLD vigente a **2026-08-01**) tocan precisamente **el registro mediante
EWD**; y hay avisos de exención de 2026 (**NSW Work Diary Exemption Notice 2026 (No.2)** y
**Emergency Services … 2026 (No.3)**).

⇒ ***!!! **AQUÍ ESTÁ LA CAUSA DEL CERO, Y ES LA PREGUNTA §258 BIEN HECHA: `work diary NHVR` DA **0 REPOS EN
GITHUB**, Y NO PORQUE NADIE QUIERA LA HERRAMIENTA, SINO PORQUE **EL INSTRUMENTO PROBATORIO ES UN CUADERNO DE
PAPEL CON PÁGINAS NUMERADAS QUE EMITE EL REGULADOR.** No hay fichero que parsear. En la UE el código abierto
tiene 160 repos porque hay un binario firmado; en Australia no hay 160 porque **no hay binario**. **ANTES DE
LLAMAR INMADURO A UN MERCADO, PREGUNTAR SI EXISTE UN ARTEFACTO DIGITAL QUE LEER.*** !!!***

**La oportunidad de APAC, y es de secuencia:** la adopción nacional del EWD **está en diseño ahora mismo**.
⇒ **Es la única región del mundo donde todavía se puede influir en el FORMATO en vez de sufrirlo**, y la
flota ya sabe lo que vale eso (travel-43, retail-30). **Entrada natural: un EWD de referencia y abierto para
autocar turístico, construido mientras NHVR y NTC deciden.** ⚠️ **Falsador: si los ministros aprueban un
formato cerrado y certificado por dispositivo —el patrón FMCSA—, APAC se vuelve NA y la ventana se cierra.**

**Contexto de adopción AI de la región, para encuadre comercial:** **64 %** de los viajeros de APAC usan AI
al planificar o durante el viaje (Booking.com, trátese como estudio patrocinado); **79 %** de las empresas de
viaje de APAC usan AI hoy y **97 %** piensa usarla (Expedia Group, informe de proveedor); Agoda sitúa en
**~63 %** los viajeros de Asia que probablemente usen AI en su próximo viaje. **Cifras de proveedor: citar
con su dueño y su fecha, nunca sueltas.**


#### Añadido 2026-12-08 (pasada 46) — APAC · el certificado internacional de vacunación: ★★★ LA ÚNICA REGIÓN CON UN PILOTO FINANCIADO Y FECHADO DEL RIEL DIGITAL — Y SU ESPECIFICACIÓN ESTÁ EN `0.3.0`

**El hecho que ordena la región: aquí es donde esto se está probando de verdad.** La OMS anunció el
**2026-03-23**, con la *Alliance for Health Policy and Systems Research* y la **Temasek Foundation**
(Singapur), una iniciativa de **tres años** para que los Estados de **ASEAN** pasen de registros sanitarios
en papel a **carteras sanitarias digitales interoperables**. **El PRIMER caso de uso declarado es el ICVP
digital**, y después registros de inmunización rutinaria, salud materno-infantil y resúmenes de paciente.
**La verificación criptográfica va por el GDHCN.** **Tailandia es uno de los tres países piloto**, por su
infraestructura digital, con **taller inaugural en junio de 2026**. ⚠️ **Los otros dos países piloto NO
están nombrados en ninguna fuente que leí.** ⚠️ **«11 Estados miembros de ASEAN» es cifra secundaria; la
nota de la OMS describe actividades de piloto, no una lista cerrada.** 🔴 **NO CITABLE: «estándar nacional
para 2027» (fuente agregadora).**

⇒ ***!!! **ASÍ QUE LA REGIÓN QUE ESTÁ IMPLEMENTANDO EL RIEL LO HACE CONTRA UNA ESPECIFICACIÓN EN
`version: 0.3.0` Y `status: draft`, CUYO PLAN DE PRUEBAS DE CONFORMIDAD DICE «Status: not started». La
distancia entre el anuncio de marzo y el `sushi-config.yaml` de diciembre es el riesgo del proyecto, y es
medible en un fichero.*** !!!*** 🥇 **Y eso es precisamente la oportunidad: quien llene el banco de fixtures
(`Receta 147`) se coloca delante de un piloto multinacional que necesita certificar implementaciones.**

**🔴 Y la región también aporta un rechazo, que es el más incómodo de los once por su ubicación:
FILIPINAS.** Es Estado de ASEAN, y por tanto está dentro del perímetro del piloto de carteras digitales **y
fuera del modelo ICVP enmendado al mismo tiempo.** ⇒ **El piloto regional contiene un Estado que emite bajo
el modelo de 2005. Si el piloto produce un verificador de modelo único, falla dentro de su propio grupo.**

**La oferta abierta de la región, medida:** 🔴 **cero repos de ministerio APAC en el censo del plano** (los
tres son Costa Rica, Rep. Dominicana y una Hungría vacía). ⚠️ **`DIVOC` —la plataforma india de certificados
de la era COVID— da 118 repos en GitHub y NO lo censé término a término: lo declaro NO MEDIDO, no ausente.
Es el hueco más barato de cerrar de esta región.** ⚠️ **Tampoco se midió Japón, China, Corea ni Singapur en
este plano.**

**Contexto de adopción AI de la región, para encuadre comercial:** **Expedia Group** informa de que **79 %**
de las empresas de viaje de APAC ya usan AI y **97 %** piensa usarla; **Booking.com** sitúa en **64 %** los
viajeros que usan AI al planificar o durante el viaje; **Agoda** midió el salto de **33 % a 53 %** en
planificación asistida por AI, con **Vietnam y Taiwán** creciendo más rápido y **89 %** de viajeros
queriendo conservar control sobre la decisión de reserva. Un informe de mercado sitúa a **Asia-Pacífico como
la región de crecimiento más rápido** en verificación de credenciales de vacunación. **Todas son cifras de
proveedor o de informe comercial: citar con dueño y fecha.** 🔵 **Y la gobernanza AI del sudeste asiático se
describe como «fragmentada e inconsistente, por detrás de la curva de adopción».**

**Oportunidad APAC:** (1) **el banco de fixtures y la certificación de conformidad** para los países del
piloto ASEAN — el entregable mejor colocado del plano; (2) **capa (1) y (2)**, registro y emisión, que es lo
que un ministerio del piloto necesita y no existe abierto; (3) **enrutador de modelo dual con Filipinas como
caso de prueba interno**; (4) **unidad de facturación: país del piloto × fase (registro / emisión /
verificación) × certificación en el WHO-ITB.**

#### Añadido 2026-12-09 (pasada 47) — APAC · derechos del pasajero aéreo: NO HAY TARIFA, HAY DEBER DE CUIDADO, Y ESO CAMBIA EL PRODUCTO DE UNA CALCULADORA A UNA LOGÍSTICA

**El hecho que ordena la región.** De las tres jurisdicciones grandes que revisé, **ninguna**
reproduce el modelo europeo de compensación tarifada por retraso. India (DGCA, *Passenger Charter*)
ancla el deber en comidas y alojamiento por tramos de retraso, y reserva importes a **cancelación y
denegación de embarque**. China (CAAC) y Japón (MLIT) se describen como regímenes de **deber de
cuidado** —comida, refrigerio, alojamiento según la duración— **sin compensación monetaria
específica**; se señala expresamente que en China **no existe una norma análoga a EC261**.

⇒ **Donde no hay tarifa no hay importe que calcular. El producto de APAC no es una calculadora: es
la LOGÍSTICA del deber de cuidado —bloques de habitaciones, comidas, reubicación— y eso aterriza en
un PMS y en un motor de aprovisionamiento, no en un motor de reglas.** 🔵 **Es el mismo
desplazamiento que la 46.ª encontró en su plano: el verificador no necesita acceso y el emisor sí.
Aquí: la calculadora no necesita inventario y el deber de cuidado sí.**

**Oportunidad.** Un operador que vuele a la vez a la UE y dentro de APAC necesita **un modelo de
datos del incidente con dos proyecciones**: una que liquida dinero (UE) y otra que aprovisiona
servicios (APAC). **No son dos programas: es un programa con dos salidas.**

⚠️ **GAP DECLARADO, Y ES EL MÁS DÉBIL DE MIS CUATRO REGIONES.** **No abrí ni un texto de la DGCA, la
CAAC ni el MLIT.** Las fuentes secundarias se **contradicen entre sí** sobre los importes indios
(**5.000-20.000 INR** frente a **2.000-4.000 INR** para denegación de embarque) y sobre los umbrales
de manutención (**2 h** frente a **4 h**); para Japón una sola fuente de baja autoridad menciona
elección entre vuelo alternativo y reembolso **a partir de 5 h**. **Registro la contradicción, no la
promedio.** **No medí Corea, Singapur, Australia ni Indonesia.** (`G47-6`)


#### Clasificación hotelera — APAC (2026-12-10, pasada 48)

🥇 **APAC CONCENTRA LA OFERTA DEL PLANO — Y LA OFERTA ES INUTILIZABLE.** De los 6 artefactos del
censo mundial, **4 son APAC**: tres vietnamitas
([`truestars-vn`](https://github.com/kylechoidev/truestars-vn),
[`Travel-Recommend-System`](https://github.com/NguyenNhat4/Travel-Recommend-System),
[`huyens-hotels-stays`](https://github.com/anhthuanhp/huyens-hotels-stays)) y uno australiano
([`Experience-Team/dnsw`](https://github.com/Experience-Team/dnsw), por el topónimo *Destination
NSW*). **Los cuatro: 0★ y SIN LICENCIA.** ⇒ 📌 **La región que más ha escrito sobre este plano no
ha concedido derechos sobre nada de lo que escribió.**

🥇 **Y el artefacto conceptualmente más avanzado del plano MUNDIAL es vietnamita:**
`truestars-vn` es un *watchdog* y motor de auditoría **para detectar estrellas falsas en Agoda y
Booking.com**. ⇒ ***!!! **ALGUIEN EN VIETNAM CONSTRUYÓ EL AUDITOR DE PROCEDENCIA DE ESTRELLAS ANTES
DE QUE UN TRIBUNAL EUROPEO LO VOLVIERA OBLIGATORIO — Y NO LE PUSO LICENCIA. El artefacto que EMEA
necesita existe en APAC y no se puede usar.*** !!!

**El régimen regulatorio: el más grande del mundo y con CERO huella abierta.** China clasifica por
**GB/T 14308** (*Classification and Evaluation of Tourist Hotel Star Rating*, norma nacional de
origen 1993), sistema de 5 rangos administrado por el Estado. **`"GB/T 14308"` → 0 repos.**
⚠️ **Y las secundarias se contradicen sobre su fuerza legal:** una lo describe como régimen
gubernamental; un artículo académico sostiene que las normas de estrellas **adolecen de falta de
regulación legal**. ⚠️ **India: HRACC** (Ministerio de Turismo). **La mayoría de fuentes la dan por
VOLUNTARIA**; una fuente de baja calidad la da por obligatoria para aprobaciones e incentivos.
**Contradicción anotada, no resuelta.** `HRACC hotel` → **0 repos**.

**Capa de IA — la región con las reglas más dispares de la flota, y todas medidas esta pasada:**

| Jurisdicción | Instrumento | Estado medido |
| --- | --- | --- |
| **China** | *Measures for Labeling AI-Generated Content* | Vigentes desde **septiembre de 2025**; en 2026 el regulador pasó **de implantación a ejecución activa**, con escrutinio ampliado a plataformas y vídeo corto |
| **Corea** | **AI Basic Act** + Decreto de desarrollo | **Vigentes desde el 22-01-2026**. Etiquetado por las *AI Transparency Assurance Guidelines*. ⚠️ **2026 es período piloto con un año de gracia en sanciones.** Alcance **extraterritorial** |
| **Japón** | **AI Promotion Act** | En vigor (⚠️ secundarias discrepan: 04-06-2025 vs 01-09-2025). Directrices **no vinculantes**; **SIN sanciones**. El AISI **no** es autoridad con potestad sancionadora |

⇒ 📌 **Para un encargo APAC el deber de etiquetado de contenido generado es REAL y ejecutado en
China, nominal-con-gracia en Corea y voluntario en Japón. Es la única región de la flota donde
«cumplir» significa tres cosas distintas en tres mercados vecinos.**

**Adopción (secundarios, los más altos de la flota):** Booking.com reporta **64 % de viajeros APAC**
usando IA en planificación o durante el viaje; Expedia Group, **79 % de empresas de viaje APAC
usando IA hoy y 97 % con intención**; Trip.com, **+400 % interanual** en volumen de pedidos
asistidos por IA. Las OTA chinas están exportando reserva agéntica a la región. ⚠️ **China sancionó
a Trip.com Group por infracción antimonopolio; la cifra de 763 M USD aparece en titular y no la
verifiqué.** 📌 **Mayor adopción de la flota + obligación de etiquetado ejecutada + cero oferta
abierta con licencia = la región donde este plano se vende antes.**


#### Añadido 2026-12-10 (pasada 49) — APAC · habilitación para conducir: LA REGIÓN CONTIENE LAS CUATRO FAMILIAS A LA VEZ, Y JAPÓN ES LA JURISDICCIÓN MÁS DURA DEL PLANO EN EL MUNDO

**El régimen: APAC es el único lugar donde conviven las cuatro familias.**

| Jurisdicción | Formatos aceptados | Familia | Regla que define la jurisdicción |
| --- | --- | --- | --- |
| **Japón** | `["geneva-1949"]` | **A — solo Ginebra** | **Ley de Tráfico Vial art. 107-2.** Viena 1968 y París 1926 **no confieren nada** |
| **China** | 🔴 ninguno | **D — ni convenio** | Ni París 1926, ni Ginebra 1949, ni Viena 1968. **Solo permiso temporal chino** |
| **Australia / Nueva Zelanda** | `["geneva-1949","vienna-1968"]` | **B — ambos** | NZ: 12 meses desde la última llegada; límite de aliento **250 µg/L** |
| **Taiwán** | PDI de país recíproco | **B con endoso** | Reglas de Seguridad del Tráfico **art. 55**: sin endoso solo **≤30 días**; endoso máximo **1 año** |
| **Vietnam** | Viena 1968 | **B, emparejado** | Adhesión por **Resolución 141/NQ-CP**, efectiva **2014-08-20**. PDI **sin** licencia doméstica ⇒ multa |

🥇🥇 **Japón es la jurisdicción mejor documentada y más dura del plano, y los cinco parámetros fueron
leídos de literales del fuente:**

- **Ginebra 1949 exclusivo** (`ACCEPTED_IDP_FORMATS = ["geneva-1949"]`), contra el **art. 107-2**.
- **Lista de traducción de OCHO países** —Suiza, Alemania, Francia, Bélgica, Mónaco, Taiwán,
  Eslovenia y Estonia— cuya licencia se acepta con traducción oficial **JAF** o consular.
  📌 **No es un permiso: es un régimen paralelo fuera del sistema de permisos.** La búsqueda web dio
  **seis** y negó expresamente tener fuente para Eslovenia y Estonia; **el código lo resolvió**.
- **Validez: 12 meses desde la emisión o desde la entrada, la que acabe antes.**
- **El agujero de la reentrada está CERRADO:** quien lleva 3 meses o más en Japón y sale menos de
  3 meses **no obtiene fecha de entrada nueva**. Una escapada corta ya no reinicia el año.
- **Conversión (外免切替, *gaimen kirikae*):** exige probar **3+ meses de estancia en el país emisor
  después** de obtener la licencia. Unos treinta países están exentos de los exámenes; **EEUU, China,
  Brasil, Rusia, India y Vietnam NO lo están.**

🔴 **Las sanciones de la región son severas y están cuantificadas:** Taiwán, Ley de Gestión y Sanción
del Tráfico **art. 21**, **NT$ 36.000–60.000** para coche y **NT$ 18.000–36.000** para motocicleta,
con **vehículo incautado en el acto**; Vietnam, **Decreto 168/2024/ND-CP**, **6–8 millones de VND**
(motocicleta >125 cc) y **8–10 millones de VND** (coche) por llevar el PDI sin la licencia emparejada.

**Censo de la región.** **188 ficheros de canon** en el corpus MIT, y **Japón con 26 es el país más
cubierto de los 52** — coherente con ser la jurisdicción más difícil. `altftool` cubre 3 de 10
jurisdicciones aquí (Japón, Australia, Nueva Zelanda).

##### Oportunidades — habilitación para conducir · APAC

1. 🥇🥇 **El verificador japonés es el producto de mayor valor por unidad de esfuerzo del plano
   entero.** Los parámetros ya están medidos y son cinco; la regla es dura; la sanción es conducción
   sin permiso; y el volumen de turismo de entrada a Japón hace que el caso «el cliente trae el
   documento equivocado» sea cotidiano. ⚠️ **Y los parámetros hay que re-derivarlos: `altftool` no
   tiene licencia.**
2. 🥇 **El detector del documento inútil.** Un viajero de Rusia, Ucrania, Kazajistán, Vietnam —y, si
   `G49-2` se resuelve mal, de Brasil, Chile, México o Perú— llega a Japón con un PDI de Viena 1968
   **que no confiere nada**. El aviso correcto se da **en el momento de la reserva**, no en el
   mostrador. 📌 **Es el único punto del plano donde el software evita un daño que ya está ocurriendo.**
3. 🥇 **El par Taiwán/30 días como regla de calendario.** El endoso se vuelve obligatorio por cruzar
   un umbral de **duración de estancia**, no por el documento: es lógica de fechas sobre el itinerario,
   exactamente el tipo de cálculo que un motor de reservas ya hace para otras cosas.
4. 🔵 **China es la excepción que simplifica:** ningún documento de origen sirve, de modo que la
   respuesta correcta es siempre la misma y el producto es un enlace al trámite temporal local, no un
   verificador. **Modelar `family = 'D'` evita construir lógica que no puede existir.**
5. 🔴 **No citable:** las sanciones de Taiwán y Vietnam vienen del **canon de un tercero** que a su vez
   cita fuentes secundarias (`G49-4`). Japón y Corea no fueron consultados en fuente oficial:
   `www.jaf.or.jp` dio NO-DNS.

#### Añadido 2026-12-10 (pasada 50) — el intercambio de distribución en APAC: 🥇 LA ÚNICA REGIÓN CON GOBERNANZA ESCRITA PARA AGENTES, Y NOMBRA EL CASO DE USO DE VIAJE

🥇🥇🥇 **Esto invierte el gradiente regional que esta KB midió durante nueve pasadas** (EMEA primero
y más detallado, LATAM después, Norteamérica casi nunca). **En el plano agéntico, APAC va delante:**

| Jurisdicción | Instrumento | Fecha | Por qué importa en travel |
| --- | --- | --- | --- |
| 🥇 **Japón** | *AI Business Guidelines* **v1.2**, MIC + METI | **31-03-2026** | **Su anexo incluye ejemplos de IA autónoma en VIAJES** y gestión de riesgo de agentes. **Es el único instrumento del mundo que nombra este caso de uso** |
| 🥇 **Singapur** | IMDA, *Model AI Governance Framework for Agentic AI* | **22-01-2026** | Marco específico de agentes. Singapur **no tiene ley de IA**: gobierna por guía sectorial |
| Singapur | CSA, adenda de seguridad de IA agéntica (consulta pública) | 10-2025 | Seguridad del agente, no sólo gobernanza |
| Australia | *AI Safety Institute* anunciado | 11-2025, operación a inicios de 2026 | Evaluación y pruebas de riesgo. **No específico de viaje** |

**Y la adopción es la más alta del mundo:** entre el **64% y el 67%** de los viajeros de la región ya
usan IA para planificar (Booking.com; dos encuestas distintas, no comparables entre sí). Las OTA
chinas despliegan IA para su expansión global, y **Fliggy/Alibaba publicó un skill de viaje para
empotrar reserva en agentes de terceros**.

**Censo de la región.** 🔴 **APAC aporta UN artefacto al censo de 12, es el skill de Fliggy, y NO
TIENE LICENCIA:** [`alibaba-flyai/flyai`](https://github.com/alibaba-flyai/flyai) — 14 nombres de
fichero probados, `package.json` de 699 B **sin campo `license`**. ⚠️ **Además está RENOMBRADO:** la
búsqueda web lo atribuye a `yealexchen/flyai` y a `alibaba-flyai/flyai` como si fueran dos cosas;
son el mismo árbol, **probado por sha de HEAD idéntico (`214bfcc62740…`)**.

##### Oportunidades — intercambio de distribución · APAC

1. 🥇🥇🥇 **Conformidad agéntica demostrable, que sólo se puede vender aquí.** Japón y Singapur dan
   algo que ni EMEA ni Norteamérica tienen: **un documento oficial contra el que auditar un agente de
   viaje**. Entregable: matriz de control agente-por-agente contra las guías de MIC+METI v1.2 y de
   IMDA, con los mandatos de [`AP2`](https://github.com/google-agentic-commerce/AP2) (Apache-2.0)
   como evidencia técnica de autoridad delegada. 📌 **El argumento que en Norteamérica no cierra
   nada, aquí es el argumento principal.**
2. 🥇🥇 **El hueco de licencia del skill de Fliggy es una oportunidad, no un defecto ajeno.** El único
   artefacto APAC del censo no es adoptable por una ingeniería corporativa. Construir el equivalente
   permisivo —adaptador MCP de reserva para superapp— es trabajo acotado con comprador identificado.
3. 🥇 **Integración con superapps, que es el canal propio de la región.** La reserva no empieza en
   una OTA sino dentro de una superapp; el adaptador MCP es la pieza que falta y
   `Spoofkapoof/travel-mcp-server` (**MIT**, 1.080 B) es la base permisiva más limpia del censo.
4. 🟠 **Cautela de fuente.** Las cuatro fechas regulatorias vienen de **prensa sectorial y notas de
   despacho**, y la guía japonesa se leyó **a través de un resumen en japonés traducido**, no del
   original (`G50-1`).

⛔ **NO MEDIDO en esta región:** India, Corea e Indonesia **no aparecieron** en ninguna consulta de
este plano; la sanción a Trip.com que citan las fuentes es de **derecho de competencia, no de IA**, y
no se usa aquí; ningún dato de contrato o licitación. **Silencio = no medido.**
#### Pasada 51 — el *gate* de superficie antes de volar: la región con obligación real sobre el OPERADOR

**Queensland (Australia) — la norma más específica del mundo en este plano.** La **Safety in
Recreational Water Activities Regulation 2024** (SL 2024-0100) y el **Recreational Diving,
Recreational Technical Diving and Snorkelling Code of Practice 2024** entraron en vigor el
**2024-08-01**, rehaciendo el régimen de 2011. El Código responde a **recomendaciones del forense**
(*coronial recommendations*) y aprieta en **evaluación de riesgos, supervisión de buceadores NO
titulados y mantenimiento e inspección del equipo**. ⚠️ **Dato jurídico que cambia la venta: el
Código NO es ley, pero es ADMISIBLE en un procedimiento judicial.** Es decir, su valor es
probatorio: **el producto que se vende contra él es un expediente, no un certificado.**

**Tailandia — la obligación con sanción más dura.** Medidas más estrictas de buceo y *snorkel* en
vigor desde el **2025-04-22** bajo la **Marine and Coastal Resources Management Act**, declaradas con
**cinco años** de vigencia. Contenido medido: mantenerse **al menos 2 m por encima de las cabezas de
coral**, restricciones de **fotografía submarina a buceadores de nivel inicial**, y exención para
investigación, educación y conservación bajo supervisión oficial. 🔴 **La sanción es la que importa:
operadores, supervisores y asistentes que no HAGAN CUMPLIR las reglas pueden ver REVOCADA su
titulación o su licencia de operación**, sobre la licencia de turoperador ordinaria (validez **2
años**). ⇒ **Aquí el sujeto obligado no es el buceador: es el operador, y por un deber de
HACER CUMPLIR a terceros.**

**Oportunidad.** (1) 🥇 **El registro de supervisión de buceadores no titulados (Queensland) es el
artefacto de software más claro del plano entero**: la norma nombra la obligación, el forense explica
por qué, y el valor es admisibilidad — un registro firmado y con sello de tiempo por inmersión y por
supervisor. (2) **El registro de cumplimiento forzado (Tailandia)**: con la licencia en juego, el
operador necesita demostrar que *hizo cumplir* los 2 m y la restricción de cámara; eso es
instrumentación de briefing + evidencia, no un chatbot. (3) **Y el acoplamiento con el vuelo también
muerde aquí**: Tailandia e Indonesia se venden como paquete isla + vuelo doméstico de regreso, y el
vuelo doméstico cuenta igual para el *gate* de 12/18 h. ⚠️ `G51-2`: **Indonesia quedó SIN MEDIR** —
la busqué explícitamente en la misma consulta que Tailandia y **no devolvió ni una fuente
regulatoria**, sólo avisos comerciales de centros PADI en Bali y Gili. **APAC se sostiene aquí sobre
Australia y Tailandia, y lo digo en vez de rellenar.**

#### Pasada 52 — la franja horaria: EL ARTEFACTO LEGIBLE POR MÁQUINA DEL PLANO ES UN .XLSX, Y LOS NIVELES DE APAC ESTÁN DENTRO

🥇 **El hallazgo más útil del plano para construir, y está en APAC por densidad: la tabla de NIVELES
DE COORDINACIÓN de la WASG se publica como HOJA DE CÁLCULO** (`wasg-annex-12.7.xlsx`, anexo 12.7).
Es decir: **el único artefacto verdaderamente legible por máquina de este dominio no es un esquema
XML ni una API — es un Excel anexo a una guía de industria.** Dentro, la estructura medida en las
citas disponibles es `Región | País | Aeropuerto | Código | nivel | nivel | nivel` (un nivel por
temporada), con **Haneda (HND) en `3 | 3 | 3`** y **Delhi (DEL) en `3 | 3 | 3`**.

📌 **Por qué eso es la oportunidad y no una curiosidad.** Un `.xlsx` anexo **no tiene contrato de
API, ni versionado semántico, ni aviso de cambio**. ⇒ **El producto es el DIFERENCIAL: vigilar el
anexo, detectar cuándo un aeropuerto cambia de nivel 2 a nivel 3, y avisar — porque ese cambio
altera la obligación operativa de toda aerolínea que vuele allí.** Es el mismo patrón que la pasada
50 aplicó al diferencial de *releases* de NDC, y aquí el substrato es más pobre y por tanto el
diferencial vale más.

**Japón, el régimen mejor documentado de la región.** Haneda es **nivel 3, plenamente coordinado**, y
las franjas son **obligatorias para toda operación, incluida la aviación de negocios**. La
coordinación la lleva **Japan Schedule Coordination (JSC)**. ⚠️ **Los plazos de presentación
DISCREPAN entre fuentes** —una describe el cierre de la temporada de verano el primer viernes de
diciembre (D−6 meses) y otra un proceso **mensual** con límite el último día hábil antes del día 15
del mes anterior a la operación—: `G52-6`, **no citar un plazo a un cliente sin el coordinador
oficial delante**. Una fuente señala además que las franjas de Haneda se han **saturado
crecientemente** desde el inicio de la temporada S25.

⚠️ **China e India: cobertura pobre y asimétrica.** Para **Pekín (ZBAA)** la única fuente localizada
es un blog de *handling* de ~1.200 días de antigüedad que afirma que **el permiso de aterrizaje hace
de confirmación de franja** — mecanismo distinto al de nivel 3 clásico, y **sin corroborar**
(`G52-6`). Para **Delhi**, nada más allá del nivel 3 del anexo. ⇒ **El mapa por país × temporada ×
nivel es el entregable, y hoy no existe fuera de ese Excel.**

⛔ **NO MEDIDO:** el contenido del `.xlsx` (host bloqueado, `G52-2`); regulación nacional de China o
India; ninguna cifra de mercado.


#### Pasada 53 — derechos del pasajero ferroviario: 🟡 EL DEBER ES DEL OPERADOR, NO DEL LEGISLADOR — Y LA MITAD DE LA REGIÓN NO SE ALCANZÓ

**En APAC el plano existe pero no es un régimen transfronterizo: es un reglamento de operador.** No
hay nada equivalente al 2021/782; lo que hay son reglas de la empresa ferroviaria, con el Estado
como propietario más que como regulador de consumo.

**India es la pata firme.** El umbral de reembolso por retraso de **Indian Railways / IRCTC** es de
**3 horas** en la estación de origen, y el reembolso se reclama presentando un **TDR (*Ticket
Deposit Receipt*)** en línea; **si el pasajero sube al tren, no hay reembolso aunque vaya
demorado**. En **abril de 2026** cambiaron además las reglas de **cancelación** (sin reembolso a
menos de 8 horas de la salida, 50% de deducción entre 8 y 24 horas, 25% entre 24 y 72); los billetes
*Tatkal* confirmados no devuelven nada en cancelación voluntaria. ⚠️ **Contradicción declarada
(`G53-5`): hay fuentes que afirman que el reembolso por retraso se discontinuó para los TRENES
PRIVADOS. No lo pude resolver; se publica el umbral y se marca el conflicto.**

🔴 **Brecha honesta, no silencio: Japón y China NO se alcanzaron (`G53-4`).** Las reglas de reembolso
de **JR** y de **12306** no devolvieron nada utilizable en esta pasada, de modo que **la región
queda sostenida por un solo país** y no hago ninguna afirmación sobre los dos mercados ferroviarios
más grandes de APAC. **Dicho explícitamente porque un hueco declarado es información y el silencio
se lee como cobertura.**

📌 **Entregable de la región:** el motor **no** se vende como cumplimiento sino como
**automatización del expediente TDR** —detectar elegibilidad a las 3 horas, reunir la prueba y
presentar— con la tabla de reglas **por operador**, que aquí es la clave primaria real. El adyacente
verificado de la región es el *tier* de agentes MCP ferroviarios que esta KB ya tenía
(`amith-vp/indian-railway-mcp`, **sin licencia** — ver `agents/top.md:201`).

#### Pasada 54 — alegación ambiental: 🟡 EL REGULADOR VA DELANTE PERO NO LEGISLA — GUÍA NUEVA DEL 2026-10-20 Y LA AVIACIÓN NOMBRADA

**En APAC el plano lo lleva un regulador de competencia, no un legislador.** La **ACCC** australiana
publicó el **2026-10-20** una **guía sobre alegaciones de emisiones de gases de efecto invernadero
dirigidas a consumidores**, que cubre **créditos, compensaciones y objetivos futuros** y que se
apoya en su guía general de alegaciones ambientales de **2023**. ⚠️ **No es una ley de reporte ni
crea un formato:** explica **cómo se aplica el derecho de consumo vigente** cuando una empresa
promociona sus credenciales ambientales voluntariamente. **FUENTE SECUNDARIA** (`G54-1`):
`accc.gov.au` **rechazado por la política de red** (HTTP 000 / 403).

🥇 **Lo que hace a Australia citable es que nombra el sector.** La ACCC declaró haber observado
**cambios significativos en las alegaciones de sostenibilidad de grandes empresas en sectores como
la AVIACIÓN**, energía, logística y telecomunicaciones desde que el *greenwashing* pasó a ser
prioridad; mantiene el *greenwashing* entre sus **prioridades de cumplimiento 2026–27**; y lleva la
**aviación como prioridad separada**. ⚠️ **PERO: no se localizó NINGUNA actuación de la ACCC contra
una aerolínea por alegaciones ambientales** — los casos conocidos son de otros sectores (Clorox
Australia, Australian Gas Networks, protectores solares). ⇒ 📌 **Hay vigilancia declarada y
sectorialmente dirigida, sin caso aún. Para un encargo eso es la ventana buena: el deber de prueba
ya se exige y todavía no hay precedente que fije el listón.**

🔵 **ASIC** corre en paralelo sobre producto financiero, lo que importa a un grupo hotelero cotizado
pero no a la venta de un billete.

🔴🔴 **Y LA MITAD DE LA REGIÓN NO SE ALCANZÓ, QUE ES EL LÍMITE HONESTO DE ESTE BLOQUE.** **Japón,
China, India, Corea y el sudeste asiático no devolvieron ningún instrumento verificable** sobre
alegación ambiental en viajes (`G54-4`) ⇒ **APAC queda sostenida por Australia sola**, exactamente
como la pasada 53 quedó sostenida por India sola. Lo digo en vez de presentar Australia como «APAC».

⛔ **NO MEDIDO:** cualquier norma nacional de China, Japón, India o ASEAN en este plano (`G54-4`);
ninguna cifra de mercado; y si la guía de octubre ha producido requerimientos.

#### Añadido 2026-12-14 (pasada 55) — padrón de aeronaves: CERO repos propios, pero el dato SÍ se lee (y ese es el control que salva el cero)

**El registro.** El padrón civil australiano lo administra **CASA**, y es público.

**El censo, y es cero.** `CASA aircraft register` devuelve **1** resultado y es
[`api-evangelist/casa-aviation`](https://github.com/api-evangelist/casa-aviation), del propietario de
**53.180 repositorios** — la misma granja de catálogo de API que aparece en EMEA. ⇒ **APAC no tiene
*tier* propio sobre su padrón: tiene una fila generada.**

🥇 **El control DENTRO del regulador, que es lo que convierte este cero en hallazgo y no en
silencio.** El dato de CASA **sí se consume, y por código permisivo**: 
[`egite/E-s-VRS-Database-Updater`](https://github.com/egite/E-s-VRS-Database-Updater)
(**CC0-1.0**, 7★, push **2026-12-02**) actualiza la base de Virtual Radar Server *«using FAA, CCAR,
NZ CAA, CASA…»*. ⇒ 📌 **El padrón de CASA es legible, redistribuible y de hecho redistribuido — pero
dentro de una herramienta de matriz estadounidense. No falta acceso: falta DEMANDA LOCAL.** Es
evidencia directa del término **(i)** de `R55-1`: la anchura y la licencia están bien y aun así no
nace *tier*, porque nadie en la región está haciendo la pregunta.

⚠️ **Y aparece un segundo regulador de la región por la puerta de atrás:** el mismo repo lee
**`CCAR`** (China) y **NZ CAA** (Nueva Zelanda). **Son los únicos dos reguladores de APAC con dato
efectivamente leído por código abierto en todo el plano, y ninguno de los dos tiene un solo
repositorio propio.**

**La oportunidad concreta.** APAC es la región donde **un lector de padrón multirregulador es
producto**, precisamente porque **sólo existe uno y es CC0**. Partir de `egite` y de
[`vradarserver/standing-data`](https://github.com/vradarserver/standing-data) (CC0, 91★, actualizado
**2026-12-13**) da una base **sin ninguna restricción de licencia** sobre la que añadir Japón, Corea,
India y el sudeste asiático, que **no están**.

⛔ **NO MEDIDO en esta región:** el padrón de **Japón (JCAB)**, **China (CAAC)** más allá del código
`CCAR` que lee un tercero, **India (DGCA)**, **Corea** y **ASEAN** — **ninguno alcanzado**; la
**licencia del dato de CASA**, que no se pudo determinar y **hay que verificar antes de usarla**; y
el tamaño de cada padrón. `www.casa.gov.au` no se alcanzó (`G55-1`). Silencio aquí significa **no
medido**.

#### Añadido 2026-12-14 (pasada 56) — la región con la adopción más alta y el hueco regulatorio que DECLARO en vez de callar

**Adopción (secundarias, `G56-1`):** APAC lidera el uso de IA para planificar viaje — **64%** de los
viajeros de la región según la encuesta de Booking.com de enero de 2026 (32.800 viajeros, 34 mercados),
**67%** en otra lectura de la misma fuente, y **60%** según la cifra de Web in Travel citada por el SCMP.
**Trip.com declara que su volumen de pedidos asistidos por IA creció ~400% interanual.** Criteo sitúa aquí
**la mayor adopción de planificación de viaje IA de extremo a extremo** del mundo. En jugadores, las OTA
chinas exportan su pila agéntica y **Fliggy publicó un *skill* de viaje para incrustar reserva en agentes
de terceros**.

🔴 **HUECO REGULATORIO DECLARADO, y lo escribo porque el silencio se lee igual que la cobertura:**
**no encontré regulación de IA específica de viajes en APAC.** Lo único regulatorio medido es
**antimonopolio y no es de IA** — el regulador de mercado chino multó a Trip.com Group por infringir la
ley antimonopolio. La lectura sectorial disponible dice que **el uso de IA generativa se expande sin
supervisión uniforme**, con la gobernanza y el talento por detrás. ⚠️ **Esto NO es «APAC no regula»: es
«esta pasada no lo midió», y hace falta una consulta dirigida por país (China, Singapur, Japón,
Australia) para cerrarlo.**

**Control dentro de la región, para que el cero regulatorio no se lea como ausencia de capacidad**
(obligación 9): APAC **sí produce código de viaje permisivo y vivo** —
[`cablate/mcp-google-map`](https://github.com/cablate/mcp-google-map) (**512★ MIT**, 18 herramientas de
mapas y 3 *skills* por MCP) y
[`tczyliu/china-travel-kit`](https://github.com/tczyliu/china-travel-kit) (**180★ MIT**, *«datos de viaje
receptivo a China con trazabilidad de fuente»*, con CLI, API HTTP y servidor MCP). 🥇 **El segundo es
notable para el eje de esta pasada: es el único repositorio del censo de agentes cuya propuesta de valor
declarada es la TRAZABILIDAD DE LA FUENTE del dato — justamente el problema que el plano británico tiene
sin resolver.**

**Oportunidad para Globant, placed:** 🥇 **la región donde el agente ya reserva es la región donde hay
que resolver la IDENTIDAD y la PROCEDENCIA del dato, no la adopción.** Con 60–67% de uso declarado y un
hueco de gobernanza reconocido por el propio sector, el entregable diferencial no es otro planificador:
es **la capa de procedencia** —qué fuente respondió, bajo qué permiso y con qué caducidad— que
`china-travel-kit` insinúa y nadie ha industrializado. Es, además, **exportable a EMEA**, donde el
Reglamento de IA obliga a decir al cliente que habla con una máquina y a etiquetar lo sintético.

#### Añadido 2026-12-14 (pasada 57) — APAC tiene herramienta propia sobre su eAIP, y es la región con la adopción más alta medida

**La región no es una casilla vacía en este plano: tiene código sobre su propia información
aeronáutica.** [`cg8-5712/EAIP_Manager`](https://github.com/cg8-5712/EAIP_Manager) gestiona el **eAIP
chino** y lleva **GPL-3.0** leída por bytes (**35.149 B / `3972dc9744f6`**, el mismo blob que aparece en
`retail` y en la FAA). Junto a él, `CR200J1-A/EAIPChina` y `MaoJianwei/eAIP-2015-Nr.13` publican
documentación del eAIP chino **sin licencia**. 🔴 **`G57-3`: `EAIPChina` es el único repositorio del censo
que NO pude medir — su clonación no terminó dentro del presupuesto. Lo declaro sin medir en vez de
inferirlo.**

**Adopción, la más alta medida de las cuatro regiones, con la cautela de que son encuestas de
proveedor:** **64 %** de viajeros APAC usando IA para planificar (Booking.com), **67 %** (SCMP), **60 %**
usando IA para investigar y reservar (Web in Travel). Varían por definición de *«usar»*; la **dirección**
es consistente en tres fuentes independientes.

**Jugadores y movimiento de plataforma.** Las OTA y super-apps chinas empujan hacia fuera: **Fliggy**
lanzó una *skill* de viaje para agentes que permite incrustar reserva sin integración compleja, y
**Trip.com** publica su propio *plugin* para agentes —
[`Trip-com-Group/trip-deals-plugin`](https://github.com/Trip-com-Group/trip-deals-plugin),
**Apache-2.0**, 46★, *push* 2026-12-11. 🥇 **Es el caso en que el proveedor del dato SÍ concede permiso
explícito sobre su cliente, y el único así en todo el censo de esta pasada.** En cobertura de dato,
[`tczyliu/china-travel-kit`](https://github.com/tczyliu/china-travel-kit) (**MIT**, 180★) sigue siendo el
**único repositorio del plano que modela la PROCEDENCIA de la fuente**.

**Regulación: hueco declarado.** No encontré regulación de IA específica de viaje en la región. Lo único
regulatorio medido es **antimonopolio y no es de IA** — la autoridad china de regulación de mercado
resolvió que Trip.com Group infringió la ley antimonopolio. ⚠️ **Eso es un vacío de MEDICIÓN, no una
ausencia probada: haría falta recorrer las normas nacionales de China, Singapur, Japón e India una por
una.** Se escribe aquí para que no se lea como cobertura.

**Oportunidad:** la región combina **la adopción más alta** con **la regulación menos mapeada**, de modo
que el entregable que viaja es el **inverso del europeo**: no un dictamen de cumplimiento, sino
**integración con las super-apps** —donde la reserva ya vive dentro del asistente— más la **capa de
procedencia como preparación** para una regulación que todavía no está escrita.
### LATAM

**Evidencia — y aquí la narrativa ha ido por delante de los datos durante tres industrias
seguidas en esta red de KBs, así que se separa lo medido de lo afirmado.**

Lo que está documentado y es verificable:
- **Perú: 14/15-abr-2026** *(fecha corregida en la octava pasada del 2026-11-23; esta KB
  arrastraba 7-abr-2026)*. MINCETUR y PROMPERÚ integraron un asistente virtual de viaje con AI
  directamente en la plataforma oficial **Peru.travel** — descrito como el primer asistente
  conversacional de viaje oficial en una plataforma nacional de turismo de Sudamérica.
- **Chile: 15-sep-2026** *(⚠️ pendiente de reverificación — las búsquedas de la octava pasada
  no devolvieron fuente)*. Sernatur lanzó la **Chile Travel App** con asistente AI e información
  personalizada.
- **Argentina** *(⚠️ pendiente de reverificación — ídem Chile)*. El gobierno nacional anunció
  un planificador de viaje con AI para **Visit Argentina**, que arma itinerarios según
  intereses y tiempo disponible.
- **Regulación: 716 instrumentos regulatorios de AI en 23 países y territorios**, más del 80%
  iniciados desde 2023 (estudio 2026, Universidad de los Andes, Bogotá). La fragmentación, no
  la ausencia, es el problema.
- Brasil: marco de AI en trámite legislativo, de inspiración europea; **acuerdo Brasil–UE de
  regulación de AI y tecnología (jun-2026)**. Argentina: desregulación bajo Milei. Chile:
  proyecto basado en riesgo, **con su ley de protección de datos y su marco de ciberseguridad
  ya modernizados** — la infraestructura regulatoria previa a la AI es la más sólida de la
  región. Perú: ley de AI de 2023, actualizada en 2025, **y un agravante penal por uso de AI**
  en su código penal. Colombia: **CONPES 4144** (feb-2025) hasta 2030, orientado a capacidades
  y adopción más que a obligaciones horizontales inmediatas. **Uruguay firmó el convenio marco
  del Consejo de Europa sobre AI** — el único país de la región atado a un instrumento
  internacional vinculante, lo que lo vuelve la jurisdicción más predecible para un piloto
  regional.
- **Frontera: no se encontró tarjeta de llegada digital en Brasil.** Las fuentes consultadas
  solo registran e-visa para nacionalidades que antes requerían visa consular. **Se escribe la
  ausencia en lugar de omitirla:** a diferencia de APAC, el trámite previo digital todavía no
  es la norma en la región, así que la receta de "itinerario con tareas vencibles" tiene aquí
  menos superficie — por ahora.

Lo que circula y **no** se pudo verificar:
- *[sin verificar]* 54% de viajeros que ya usó AI para planificar (una sola encuesta citada por
  una fuente peruana).
- *[sin verificar]* Brasil 65,89 / Chile 63,19 / Uruguay 62,21 como únicos latinoamericanos en
  el top 50 global de AI readiness (un solo blog).
- *[sin verificar]* Mercado travel LATAM USD 109B → 196,6B (arrastrado de ciclos previos de
  esta KB sin fuente).

**La brecha medida, explícita.** La consulta `turismo viajes IA agente` sobre
`search/repositories` devuelve **1 repo con 0 estrellas**. No hay cluster open source de travel
en español ni en portugués. Lo más cercano es [`felipebasurto/viajante`](https://github.com/felipebasurto/viajante)
(MIT, 60★) — nombre en español, autor europeo. **El ecosistema open source de travel no habla
español.** Eso no es una carencia de la región: es el hueco más claro del vertical.

**Oportunidades.**
1. **El comprador es el Estado, y está comprando ahora.** Perú, Chile y Argentina desplegaron
   asistentes AI de turismo nacional en 2026, los tres en el mismo ciclo. Es un patrón
   replicable con referencia pública, no un pitch especulativo: el próximo ministerio de
   turismo de la región tiene tres vecinos que ya lo hicieron.
2. **Construir el cluster en español/portugués.** Con cero competencia open source medida, un
   skill o MCP de itinerario en español publicado bajo MIT se convierte en la referencia por
   defecto a coste casi nulo. Es la jugada de posicionamiento más barata de toda la KB.
3. **La fragmentación regulatoria es el servicio.** 716 instrumentos en 23 jurisdicciones hacen
   del cumplimiento multipaís un entregable en sí mismo para cualquier operador regional.
4. **Restricción real a diseñar alrededor:** las herramientas AI con precio en USD son caras
   para pymes con moneda devaluada. Un stack self-hosted (`photon`, `motis`, `headway`,
   modelo local) no es ideología: es la diferencia entre viable e inviable.
5. **La ventana del español se está cerrando, y hay fecha.** El 2026-11-21 esta KB midió que
   el ecosistema open source de travel no habla español. Dos días después,
   [`JourniOne-ai/JourniOne-Planning-Skills`](https://github.com/JourniOne-ai/JourniOne-Planning-Skills)
   llegó a **1189★ desde septiembre** con README en siete idiomas, **español entre los de
   lanzamiento**. Es un proyecto asiático que trata al español como mercado, no como
   traducción tardía. Dos lecturas, las dos accionables: (a) **la ventana sigue abierta** —
   ese repo **no tiene archivo de licencia**, así que nadie puede construir sobre él todavía;
   (b) **la ventana tiene fecha de cierre** — el argumento "no hay competencia en español"
   tenía 24 meses de vida en agosto y hoy tiene menos. Publicar el skill de itinerario en
   español bajo MIT **este trimestre** vale más que hacerlo el próximo.

6. **El plano de datos de vuelo es la entrada más barata de la región, y conviene decir con
   precisión qué se verificó y qué no.** Las dos piezas de referencia aeroportuaria que esta
   KB incorporó este ciclo **cubren LATAM sin costo de licencia y sin negociación**:
   [`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data)
   (**Unlicense — dominio público**, push el 2026-11-23) y
   [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) (**MIT**, con husos
   horarios). Para una región donde el costo en USD de las herramientas AI es una restricción
   real y declarada (punto 4), empezar por la capa de dato de dominio público —y no por una
   API medida por consulta— es una decisión de arquitectura con efecto presupuestario
   inmediato.

   **Lo que se buscó y no se pudo cerrar:** el dataset **VRA (Voo Regular Ativo) de la ANAC
   de Brasil**, que sería la fuente abierta de puntualidad y regularidad más relevante de
   LATAM. Se confirmó que el **Plano de Dados Abertos da ANAC 2026–2028 existe** y que el
   canal de publicación es `dados.gov.br`, pero **no se pudo confirmar desde este entorno la
   página del conjunto, su licencia, su periodicidad ni sus campos**. No se lista como
   hallazgo: se lista como **la verificación pendiente de mayor valor para LATAM en el
   próximo ciclo**. Si el VRA resulta estar bajo licencia abierta, LATAM pasaría a ser la
   única región de esta KB con dato de puntualidad abierto **y** reutilizable
   comercialmente — algo que ni North America ni EMEA tienen hoy (ver la advertencia sobre
   OpenSky en `repos/foundations.md`).


**Agregado en la tercera pasada del 2026-11-23 — pago agentic en LATAM: la misma brecha que
APAC, con una asimetría a favor.**

Igual que en APAC, **no se encontró ninguna fuente que trate cómo aterriza el pago agentic en
los rieles domésticos de la región**. Las especificaciones del plano no documentan integración
con rieles locales. Se registra explícitamente como brecha medida.

**La asimetría a favor, y es la única región donde aparece.** LATAM es, en esta KB, la región
donde **el Estado compra** (`intel/trends.md` → 9): Peru.travel, la Chile Travel App de
Sernatur y el planificador de Visit Argentina son asistentes **oficiales de turismo nacional**.
Ese comprador **no necesita el plano de pago en absoluto**: un asistente de turismo estatal
informa, recomienda y deriva — **no cobra**. Es decir que la región cuyo comprador principal
está menos cubierto por los protocolos de pago es también **la que menos los necesita para su
caso de uso dominante** (`compose/patterns.md` → Receta 6).

**La lectura comercial:** no vender pago agentic en LATAM como la punta de lanza. La punta es
el asistente de turismo nacional —que ya tiene tres precedentes de compra estatal— y el pago
entra después, con el operador privado, y con integración local presupuestada como trabajo
propio.
**Agregado en la cuarta pasada del 2026-11-23 — visibilidad agentic: la región donde el que
necesita ser citado es el Estado.**

- **Regulación: no hay regla de AI específica de la región, y se dice explícitamente.** En
  Brasil, el **PL 2338/2023 sigue sin ser ley**: aprobado por el Senado en diciembre de 2024,
  continúa en la Cámara de Diputados y a comienzos de noviembre de 2026 seguía esperando el
  dictamen del relator, sin fecha de votación; el PL 6.237/2025 del Ejecutivo quedó anexado.
  **Lo que sí rige hoy es la LGPD.** Sobre **México no se encontró fuente** de regulación de AI
  o de protección al consumidor aplicable a este plano: **es una brecha de esta pasada, no una
  ausencia confirmada.**
- **El comprador de la región ya está en producción.** `Peru.travel` incorporó un asistente de
  viaje con AI en **abril de 2026**, construido con tecnología de **Mindtrip**, presentado como
  el primer asistente oficial de un portal nacional de turismo en Sudamérica; Chile (Sernatur)
  y Argentina tienen equivalentes. Esta KB ya lo registra como *el Estado compra*
  (`intel/trends.md` → 9).
- **Por qué la visibilidad le pega distinto a ese comprador.** Un asistente estatal **informa y
  deriva, no cobra** — por eso no necesita el plano de pago (ver LATAM en la tercera pasada).
  Pero sí necesita exactamente lo contrario de lo que suele construir: **que los agentes de
  terceros —ChatGPT, Gemini, Perplexity— citen al portal oficial** cuando alguien pregunta qué
  hacer en Cusco. Hoy la inversión pública va al chatbot del portal; **el tráfico lo decide la
  cita en el agente ajeno.**

**Oportunidad, y es la más clara de la región:** *medición de citación para turismo nacional*.
Entregable: línea de base de cuántas veces el portal oficial es citado frente a OTAs y blogs,
por mercado emisor e idioma, con `elmohq/elmo` (MIT, self-hostable — importante para compra
pública) + emisión de `TouristAttraction`/`TouristDestination` sobre el inventario del ente.
**Es barato, es medible, y le da al comprador estatal justo lo que necesita para justificar la
partida: un número que sube.**

⚠️ **Brecha declarada:** no se encontró ninguna herramienta de visibilidad AI en español o
portugués, ni ningún repo del plano con autor LATAM. Las cinco piezas utilizables son de EE.UU.
y China. **El trabajo de localización es nuestro, y hay que presupuestarlo.**

#### Plano terrestre — medido el 2026-11-23, y aquí la región pierde su racha

**Evidencia — y esta vez la conclusión va en contra de la narrativa que esta red de KBs viene
registrando.** En las últimas pasadas LATAM **superó** su propia narrativa repetidamente (el KB
de retail documentó que el paso de transportista que mide cero en el mundo está resuelto para
seis países latinoamericanos en un solo repo MIT). **En el plano terrestre de travel no ocurre:
LATAM es el peor medido de las cuatro regiones, y el modo afectado es justamente el dominante.**

- El autobús interurbano es el medio de transporte intermunicipal principal de la región. Las
  consultas: `onibus passagem` → 53 repos, **los seis primeros con 0–2 estrellas y ninguno con
  licencia**, trabajos de materia; `rodoviaria passagem api` → **1 repo**, 0★, sin licencia,
  2024; `autobus boleto api` → **1 repo**, 0★, sin licencia, 2023; `gtfs latam brasil` → **0**.
- **La brecha no es solo regional: es global.** `bus ticketing system stars:>=100` devuelve
  **0 repositorios en todo el mundo**. Lo que distingue a LATAM no es que le falte código que
  otros tienen — **es que acá le falta al modo que mueve a la mayor parte de la población.**
  En EMEA el hueco de venta cae sobre el tren, que tiene al menos un estándar abierto que lo
  espera; acá cae sobre el bus, que **no tiene ni estándar ni código**.
- Cero servidores MCP de transporte terrestre con autor o cobertura LATAM, de ocho medidos.
- **Lo que sí hay es regulación, y es favorable.** En Brasil, la ANTT ya admite que los
  billetes y tarjetas de embarque se emitan y almacenen **exclusivamente en formato
  electrónico**, y la venta por sistema electrónico no presencial (internet, televenta) está
  permitida con carácter **facultativo** — no obligatorio. Hay una resolución de 2026
  (**Resolución ANTT nº 6.087, del 2026-08-14**) que modifica las condiciones generales de
  venta. *[fuentes: portal `anttlegis` vía búsqueda; **no se leyó el texto completo de la
  6.087/2026 en esta pasada** y su contenido sustantivo queda sin verificar. Verificar en el
  DOU antes de citarla.]* Un fallo del TRF1 de enero de 2026 habría prohibido a las empresas
  de fletamento vender pasajes individuales por aplicación sin autorización de la ANTT
  *[solo titular y resumen vistos]*.

**Oportunidad:** *el hueco más grande y más limpio del plano, y el que mejor encaja con la
posición de Globant en la región*. Hay **permiso regulatorio para el billete 100% electrónico**,
**demanda demostrada** (el crecimiento de venta digital de pasajes de ómnibus aparece en la
prensa sectorial de varios estados brasileños) y **cero software libre que ocupe el espacio**,
en ningún idioma. A diferencia de EMEA, acá no hay estándar que implementar: hay que **definir
el modelo de oferta** —y GTFS-Fares v2 es el único punto de partida abierto que existe, aunque
su validador (`TransitApp/gtfs-fares-v2-validator`, MIT) esté **archivado**.

⚠️ **Brecha declarada sin maquillaje:** no se encontró **ningún** repositorio de transporte
terrestre con autor LATAM, licencia válida y tracción mínima. En las últimas pasadas esta KB
pudo escribir lo contrario para otros planos. **Acá no, y registrarlo así es el punto:** la
narrativa "LATAM está más adelante de lo que se cree" es verdadera por plano, no en general, y
el plano terrestre es donde no se sostiene.



#### Sexta pasada 2026-11-23 — adopción, regulación y el plano de emisiones

**Adopción.** Un estudio patrocinado por Booking.com ubica a Latinoamérica
**liderando globalmente en familiaridad con la IA**, con **89%** de los
encuestados declarando que conocen la IA y cómo funciona. La cobertura de WTM
Latin America describe la adopción acelerada de IA ocurriendo **junto a nuevas
exigencias de seguridad y pagos digitales** — en esta región la preocupación
por el fraude es alta, y va pegada a la adopción, no separada de ella. Skift
argumenta que los hábitos de planificación intensivos en búsqueda preparan el
terreno para una adopción rápida del descubrimiento guiado por IA.

**Tamaño, con la cautela correspondiente.** MarketsandMarkets proyecta el
mercado regional de IA en turismo de **~93,7 M USD (2024) a ~372,6 M USD
(2029), 25,9% CAGR**. ⚠️ Es el nicho "IA en turismo", **no** el gasto total de
IA en viajes: no sirve para dimensionar un pipeline de plataforma.

**Players y movimientos de Estado.** El caso nacional más claro es **Perú**:
MINCETUR y PROMPERÚ integraron un asistente virtual de viaje con IA
directamente en la plataforma oficial **Peru.travel**. En el sector privado,
**Rappi** empujó su vertical de viajes en enero de 2026, con foco en lealtad,
personalización e IA.

**Regulación — brecha explícita.** Las búsquedas de esta pasada **no
encontraron regulación de IA específica para viajes en Latinoamérica**. La
única referencia regulatoria que aparece en la cobertura regional es el **EU AI
Act**, que es extrarregional. Para un engagement LATAM eso significa que el
marco aplicable sale de las leyes nacionales de protección de datos y de
consumidor, no de una norma de IA de viajes: hay que resolverlo país por país.

**Emisiones — lo que viene y todavía no está firme.** Brasil es el movimiento
relevante de la región, y las fuentes son finas e inconsistentes entre sí:

| Qué | Estado según fuentes de esta pasada |
|---|---|
| Mandato brasileño de SAF | Se espera que **entre en vigor en enero de 2027**; detalles aún sin publicar |
| Mecanismo brasileño | Descrito como **metas basadas en emisiones + book & claim** (cumplir comprando atributos de SAF usado en otro lugar) |

⚠️ **No verificado contra fuente primaria de gobierno.** Se registra como señal
direccional, no como fecha de compliance. Si un cliente brasileño planifica
sobre esto, hay que confirmarlo en la norma antes de comprometer alcance.

**Por qué book & claim importa técnicamente.** Si el cumplimiento se satisface
con atributos y no con combustible físico en el tanque, el sistema necesita un
**registro de atributos auditables separado del itinerario**: la emisión del
vuelo y el crédito aplicado son dos hechos distintos que no deben colapsarse en
un solo número. Un modelo de datos que guarde sólo "CO₂ del viaje" no puede
reportar esto.

#### Séptima pasada 2026-11-23 — plano de accesibilidad

**Regulación — Brasil tiene la regla más cuantitativa de las cuatro regiones.**
La *Lei Brasileira de Inclusão* (Lei 13.146/2015), art. 45, reglamentada por
el **Decreto 9.296/2018** (modificado por el Decreto 11.303/2022), exige a los
establecimientos hoteleros existentes **al menos 10% de dormitorios
accesibles, con mínimo de uno**, sobre rutas accesibles. Para los construidos
hasta 29-06-2004 el plazo era **3-12-2024** — **ya vencido**; esta sesión no
verificó prórrogas posteriores. Hay un proyecto (PL 3.835/23) que daría **50%
de descuento** a la persona con discapacidad si el hotel no tiene habitación
adaptada; **estado no confirmado**. El art. 63 de la misma ley obliga a la
accesibilidad de los sitios de empresas con sede o representación en Brasil.
⚠️ **Fuente secundaria:** `planalto.gov.br` no resuelve desde esta sesión.

**Brecha escrita.** México, Argentina, Chile y Colombia: **no se buscó en
detalle** regulación de accesibilidad turística en esta pasada. Queda
explícito para la próxima.

**Oportunidad — la más concreta del plano en cualquier región.** El 10% es
**contable contra el inventario del PMS**: cuántas habitaciones de la
propiedad tienen ficha accesible verificada sobre el total. Es un reporte de
cumplimiento que un grupo hotelero brasileño puede necesitar hoy, y que nadie
vende en open source. Receta 21.

*Agregado en la octava pasada del 2026-11-23 — plano de la reseña:*

**La ausencia, escrita primero.** Las búsquedas de este ciclo **no encontraron ninguna norma
específica sobre reseñas falsas en ningún país de LATAM** —ni equivalente a la Ley 34/2026
italiana, ni a la regla de la FTC, ni a las reglas chinas de divulgación—. Aplica el derecho de
consumidor general. **Es la única de las cuatro regiones sin obligación específica**, y hay que
decirlo así en una propuesta: acá el plano **no se vende por cumplimiento**, se vende por
conversión y por confianza, que es un argumento más difícil y de ciclo más largo.

**Lo verificado de nuevo en esta pasada, con una corrección.** El asistente de **Peru.travel**
(PROMPERÚ) se confirma por múltiples fuentes, con un dato que esta KB no tenía: **la tecnología
es de Mindtrip** —la misma empresa que el historial de esta KB registraba en el hito
Sabre+PayPal+Mindtrip—. **La fecha hay que corregirla**: el comunicado es del **14-15 de
abril de 2026**, no del 7-abr-2026 que esta KB venía arrastrando. El posicionamiento declarado
es "primer asistente conversacional de AI en una plataforma nacional de turismo de Sudamérica",
y su propósito explícito es **distribuir visitantes hacia destinos menos conocidos**.

**Lo que esta pasada NO pudo reconfirmar, dicho en voz alta.** Las búsquedas de este ciclo **no
devolvieron ninguna fuente** sobre la **Chile Travel App de Sernatur (15-sep-2026)** ni sobre el
planificador AI de **Visit Argentina (may-2026)**, los dos registrados en esta misma sección en
una pasada anterior. **No se borran ni se confirman**: quedan marcados como *pendientes de
reverificación*, y la próxima pasada de travel debería ir a los sitios oficiales de Sernatur y
de Visit Argentina antes de usarlos en una propuesta.

**Oportunidad.** El asistente de destino estatal es el patrón propio de la región —Perú
confirmado, Chile y Argentina por reverificar— y **ninguno de los tres puede citar una fuente
de confianza sobre un alojamiento privado**: un estado no puede recomendar un hotel por
reseñas que no controla. Eso vuelve a la **reseña con estadía probada** (Receta 22) la pieza
que un ente de turismo nacional podría exigir a su oferta inscripta para poder recomendarla.
**Es el único lugar del mundo donde este plano tiene un comprador público en lugar de un
regulador**, y es la clase de encargo que esta región ya demostró que compra.

#### Plano del equipaje — LATAM (2026-11-23)

**La región donde la norma de equipaje es la más explícita del mundo en el mínimo gratuito, y
donde el instrumento de 2026 que todos citan no es de equipaje.**

| Instrumento | Estado a 2026-11-23 | Qué cubre |
|-------------|---------------------|-----------|
| **Resolución ANAC 400/2016, art. 14** (Brasil) | **Vigente.** Confirmada como vigente en nov-2026 por varias fuentes | **Franquía mínima de 10 kg de equipaje de mano sin costo adicional.** Las medidas las fija cada compañía (lo más citado: 55×35×25 cm) |
| **Resolución ANAC 813/2026** | **En vigor desde el 26-oct-2026** (registro oficial de la ANAC) | **NO es equipaje.** Información, asistencia material y reembolso en demora y cancelación. Migalhas la llama *"retrocesso na proteção do passageiro aéreo"* |
| **Resolución ANAC 819/2026** | Nueva redacción del art. 20 vigente desde el **25-nov-2026** según **una sola fuente de terceros** | Sin confirmar en fuente oficial. **Se registra como no verificado** |
| **PL 5.041/2025** (Congreso) | **En tramitación.** Mientras no se apruebe y sancione, rige la Resolución 400 | Garantizaría expresamente **10 kg de mano + un objeto personal gratis** en vuelos domésticos e internacionales operados en Brasil |

> ⚠️ **La trampa de precisión de esta región, y es fácil de pisar.** La Resolución 813/2026 es el
> instrumento brasileño de 2026 del que habla toda la prensa de derechos del pasajero, entró en
> vigor hace cuatro semanas, y **no toca el equipaje**. Un informe que la cite como la norma de
> equipaje vigente está mal, aunque la fecha y el número sean correctos. **La norma de equipaje
> sigue siendo el art. 14 de la 400/2016.** (Una fuente menciona 12 kg en lugar de los 10 kg del
> PL 5.041/2025: divergencia registrada, no resuelta.)

**Y el dato que da el caso de negocio:** el **equipaje está entre los temas más reclamados** en la
plataforma Anac Passageiro en 2026, sobre un total reportado de **98.000 quejas** contra las
aéreas. Es demanda medida, no proyectada.

**Regulación de IA aplicada a viajes: ninguna, en ningún país de la región.** Se buscó
explícitamente y **no se encontró norma específica** — la única referencia regulatoria que
devuelven las búsquedas regionales es global (la Ley de IA de la UE). Es el mismo resultado que el
plano de la reseña registró en la octava pasada, **medido de nuevo con consultas distintas y con
el mismo resultado**. La ausencia queda escrita; no omitida.

**Adopción y players (2026):** un estudio patrocinado por Booking.com mide que **LATAM lidera
globalmente en familiaridad con IA**, con **89%** afirmando que sabe cómo funciona. Phocuswright
advierte que **cerca de la mitad** del crecimiento récord de reservas de 2025 vino del **tipo de
cambio, no de viajeros** — la cautela que esta KB ya tiene escrita y que se reafirma. En el sector
público, Peru.travel opera su asistente oficial (MINCETUR + PROMPERÚ, tecnología Mindtrip, fecha
ya corregida en la octava pasada a 14/15-abr-2026) y Chile tiene app con asistente, geolocalización
e información personalizada. Rappi empuja su vertical de viajes combinando lealtad,
personalización e IA (PhocusWire, ene-2026). MarketsandMarkets estima el mercado regional de IA en
turismo en **USD 93,7 M (2024) → ~372,6 M (2029)**: **estimación de proveedor**, etiquetada.

**El contraste que conviene tener a mano:** SITA mide en **África** la tasa más alta del mundo,
**12,1 por 1.000**, contra 4,9 global. No es LATAM, pero es la referencia que ordena cualquier
conversación sobre mercados emergentes y custodia de equipaje.

**Oportunidad Globant en LATAM, este plano:** un **verificador de franquía mínima contra el
sistema de la aerolínea** — el equivalente de equipaje a la Receta 21 (reporte del 10% de
habitaciones accesibles contra el PMS). La 400/2016 fija un piso de 10 kg **en la norma**, cada
compañía fija las medidas **en su tarifa**, y la brecha entre las dos es exactamente lo que se
reclama en Anac Passageiro. Con `carry-fit` (MIT) como base de medidas y el `pkg/dcs` de `jetway`
(MIT) como lado del operador, es construible con licencias limpias — y es el único plano de esta
región donde la obligación es **numérica y verificable** en lugar de interpretable.


#### El plano del precio — LATAM (2026-11-23, décima pasada)

**Este es el primer plano de los diez en que LATAM está dada vuelta respecto de sí misma.** En
frontera, equipaje, accesibilidad y derechos del pasajero, el hallazgo de este KB fue siempre el
mismo: *LATAM tiene la norma y no tiene el código* (art. 14 de la Res. 400/2016, los 10 kg; el 10%
de habitaciones accesibles; el Estado comprando). Acá es exactamente al revés: **el motor de precio
por AI ya está corriendo en aerolíneas de la región, y la norma que lo gobernaría no existe
todavía.**

**El despliegue, que ya ocurrió:**

| Operador | País | Qué desplegó | Fecha | Fuente |
| --- | --- | --- | --- | --- |
| Azul | Brasil | Motor de precio generativo de Fetcherr; **primer cliente en vivo** de Fetcherr. Un post de Fetcherr de **diciembre de 2025** afirma que fue la primera aerolínea en desplegarlo **a escala completa de red** | Piloto anunciado en 2024 (PR Newswire); escala declarada dic-2025 | Fetcherr (parte interesada) |
| Viva Aerobus | México | *Generative Pricing Engine* y *Large Market Model* de Fetcherr, para precio en tiempo real y publicación directa de tarifas | Alianza anunciada **mayo de 2024** | PhocusWire, accessnewswire |

> Las dos son **declaraciones del proveedor y del cliente**, sin cifras auditadas de resultado. Lo
> verificable es que el despliegue fue anunciado y que la región aparece en la lista de clientes de
> Fetcherr junto con Delta, WestJet y Virgin Atlantic. `fetcherr.io` **no resuelve desde esta red**,
> así que la lista de clientes no fue leída del sitio del proveedor.

**La norma, que todavía no existe.** No localicé **ninguna ley sancionada** sobre precificación
algorítmica en Brasil. Lo que hay son proyectos en trámite y una señal de fiscalización:

| Instrumento | Qué propone | Estado localizado |
| --- | --- | --- |
| PL 1309/2026 (Jadyel Alencar) | Límites a la precificación algorítmica en **bienes esenciales**; altera el CDC | Apensado al PL 385/2026; **devuelto al relator** en la Comisión de Defensa del Consumidor el **2026-05-15** |
| PL 1635/2024 | Incluir en el **art. 39 del CDC** la práctica abusiva de *colusión artificial por algoritmos de precificación* | En trámite |
| PL 5441/2025 | «Lei de Equidade Digital e Transparência Algorítmica»; fiscalización por **Senacon, ANPD y CADE**. Un texto para discusión del Senado lo llama **el más ambicioso** de los analizados | En trámite |
| ANPD | *Mapa de Temas Prioritários* 2026-2027, publicado en **diciembre de 2025**: la IA es uno de **cuatro ejes** de fiscalización | Vigente como plan, no como norma |

> La afirmación de que la ANPD lista la precificación dinámica entre las decisiones automatizadas de
> impacto significativo aparece **sólo en un blog sin cita de norma**, y por eso **no se afirma acá**.
> El llamado «CDC Digital» es **propuesta, no norma vigente**, y se registra así.

**La trampa de precisión de esta región, en línea con las pasadas anteriores.** Igual que la
Resolución ANAC 813/2026 no era de equipaje (noveno plano), acá el error fácil es presentar al CDC
como si ya resolviera el precio algorítmico. No lo hace de forma específica: lo que hay es el marco
general de práctica abusiva y publicidad engañosa, y análisis que sostienen que el precio dinámico
**es permitido pero encuentra límites severos** en el CDC. Afirmar más que eso es inventar la norma.

**Lo que esta asimetría significa para una propuesta, y es la parte accionable.** En las otras tres
regiones el cliente compra cumplimiento: hay una norma con fecha y el trabajo es satisfacerla. En
LATAM el cliente compra **opcionalidad**: el motor ya está desplegado y la norma llega después, con
tres proyectos que apuntan en la misma dirección (transparencia algorítmica, colusión por algoritmo,
fiscalización por ANPD/Senacon/CADE). Quien hoy registre la decisión de precio —entradas, versión,
*hash*, resultado— no tiene que reconstruir nada cuando el PL 5441/2025 o su sucesor se sancione.
Quien no, va a tener que explicar retroactivamente precios que ya cobró.

**Oportunidad Globant en LATAM, este plano:** el **registro voluntario de decisión de precio**
montado sobre un motor que ya está en producción (Receta 28 + la cuarta salida de la Receta 30). Se
vende hoy como gobierno de dato y defensa reputacional ante Senacon/Procon —no como cumplimiento,
porque no hay de qué cumplir todavía— y se convierte en cumplimiento el día que la ley salga. Es el
mismo argumento que la Receta 22 (sello de estadía verificada) pero sobre el precio: **invertir el
problema y tener la evidencia antes de que la pidan.** Para una aerolínea de la región que ya corre
Fetcherr, es lo único que su equipo legal no puede construir solo.


#### Comprobante fiscal — el primer plano de los once donde LATAM tiene la capa open source más fuerte (undécima pasada, 2026-11-23)

**El hallazgo de la pasada, y es una inversión de la ley de este KB.** En los diez planos
anteriores LATAM apareció como la región que compra, no como la que tiene el código: *«Asia tiene
el código; Europa tiene la regulación; LATAM tiene al Estado comprando»* (tendencia 9). **En el
plano del comprobante eso se da vuelta.** El repo horizontal fiscal más estrellado de todo el plano
es brasileño:

| Repo | Licencia (archivo leído) | Stars | Último push |
| --- | --- | --- | --- |
| [wmixvideo/nfe](https://github.com/wmixvideo/nfe) | **Apache-2.0** | **770** | **2026-11-23** |
| [TadaSoftware/PyNFe](https://github.com/TadaSoftware/PyNFe) | LGPL-3.0 | 599 | 2026-02-20 |
| [OCA/l10n-brazil](https://github.com/OCA/l10n-brazil) | AGPL-3.0 | 376 | **2026-11-23** |
| [nfewizard-org/nfewizard-io](https://github.com/nfewizard-org/nfewizard-io) | GPL-3.0 | 330 | 2026-11-08 |
| [OCA/l10n-mexico](https://github.com/OCA/l10n-mexico) | AGPL-3.0 | 20 | 2026-11-09 |

**770 + 599 + 376 + 330 estrellas de NF-e brasileña supera a cualquier capa fiscal regional de este
plano, incluida la europea.** La causa es histórica y es simple: Brasil obliga desde 2008, así que
la región tuvo dieciocho años para construir la capa que Europa empezó en 2024.

**La brecha interna de LATAM, medida.** Brasil 376★ en Odoo contra México 20★, y en CFDI lo que hay
es chico y disperso: `FiscalAPI/fiscalapi-net` (MPL-2.0, 69★), `bambucode/catalogos_sat_JSON` (82★,
**sin archivo de licencia**), `Timbrix/mcp` (MIT, 0★), `OrtaMarco/mx-fiscal-mcp-server` (MIT, 1★),
`cmendezs/mcp-cfdi-mx` (Apache-2.0, 0★). **`cfdi sat facturacion` devuelve 33 repos en total y
cuatro de los ocho primeros por estrellas no tienen archivo de licencia.** Brasil tiene ecosistema;
México tiene piezas.

**Regulación.** Brasil está en el **año de prueba de CBS/IBS**: 2026 con tasas testigo de 0,9% CBS
y 0,1% IBS y **sin recaudación**, pero con las obligaciones accesorias ya exigibles. ⚠️ **Las
fuentes discrepan sobre la fecha de NFS-e**: 2026-08-01, 2026-10-01 o 2026-12-01 según cuál; una
sitúa la exigibilidad de los documentos fiscales de CBS/IBS con sanciones **desde el 2026-08-01**.
**Ninguna fuente localizada trata hoteles en particular** — el hospedaje es un servicio, así que
caería bajo las reglas generales de NFS-e, pero eso es inferencia y se declara como tal. México
mantiene **CFDI 4.0 con Complemento de Pagos 2.0**.

**La oportunidad, y es la única región donde se puede vender «exportar» en lugar de «cumplir».**
LATAM no necesita que alguien le traiga un motor fiscal: lo tiene, es Apache-2.0 y tiene push de
hoy. Lo que necesita es lo mismo que las otras tres regiones —**el campo de identidad fiscal del
comprador dentro del flujo de reserva** (Receta 31)— más dos cosas propias:

1. **El módulo de hospedaje que le falta a `OCA/l10n-brazil`**, para que un PMS open source emita
   NFS-e de hospedaje correctamente bajo el régimen de 2026. Se publica como módulo Odoo AGPL,
   exactamente el patrón de la pasada cuarta de este KB.
2. **Exportar la madurez.** Un equipo brasileño que ya sabe NF-e es el que mejor puede implementar
   KSeF polaco, Verifactu español o InvoiceNow singapurense: **los esquemas cambian, el problema de
   *clearance* en tiempo real contra una autoridad fiscal es el mismo que Brasil resuelve desde
   2008.** Es el primer argumento de esta KB donde la experiencia regional de LATAM es el activo
   que se vende a EMEA y APAC, y no al revés.

**Gap declarado de la región:** no se localizó nada sobre facturación electrónica de viaje en
**Chile, Argentina, Colombia ni Perú** en esta pasada, pese a que los cuatro tienen regímenes de
documento electrónico vigentes. Las búsquedas de repos de esta pasada no los alcanzaron. **Queda
escrito como lo que falta medir, no como ausencia de mandato.**

**El plano del seguro en LATAM (2026-11-28, duodécima pasada): la región tiene el régimen y, esta
vez, no tiene el código.**

**Lo que está documentado y es verificable.**
- **Brasil, Lei 15.040/2024 («Marco Legal dos Seguros»)**, la primera ley integral de contrato de
  seguro de la región. Lo relevante para un agente: el asegurado **accede a los documentos que la
  aseguradora usó en la regulación del siniestro**, salvo los protegidos por sigilo legal, y la ley
  fija **plazos objetivos** para el análisis de propuestas y reglas uniformes de formación, vigencia
  y extinción del contrato. ⚠️ **Vigencia en conflicto entre fuentes: la mayoría de los análisis
  jurídicos indica el 11-12-2025 (art. 134: un año después de la publicación), mientras la Agência
  Câmara tituló la entrada en vigor el 10-12-2024, que parece un error de la propia agencia.
  Conflicto registrado y no resuelto.** Tampoco se localizó el plazo de regulación de siniestro en
  días.
- **Open Insurance (OPIN) sigue siendo prioridad regulatoria y no despegó.** El Plano de Regulação
  2026 de SUSEP (aprobado por **Resolução Susep nº 72/2025**) incluye la **revisión de la
  regulación de Open Insurance**, y hay normas en movimiento sobre el ecosistema de compartición y
  el **Registro de Operações (SRO)**, con APIs estandarizadas, consentimiento explícito y alcance
  versionado *(análisis de tercero, autoridad incierta — **[sin verificar]**)*. Del otro lado:
  reporte sectorial de junio de 2026 señala **2 SPOCs autorizadas a abril de 2026, baja demanda y
  fricción en la jornada del cliente**.
- **Prima del ramo:** **R$ 965 millones** de primas de seguro de viaje en Brasil en 2024 (HelloSafe
  citando SUSEP vía CNSEG).
- **Adopción de AI en la región:** mercado de AI en turismo de LATAM **~USD 93,7 millones (2024) →
  ~USD 372,6 millones (2029), CAGR ~25,9%** (market vendor); y **89% de familiaridad del consumidor
  con AI, el más alto del mundo** — ⚠️ **estudio patrocinado por Booking.com**, tratar como color.
  Casos de Estado: **Perú** integró un asistente AI en la plataforma oficial `peru.travel` en abril
  de 2026, **Chile** tiene app nacional con asistente, y **Rappi** está armando oferta de viaje con
  loyalty y AI.

**El contraste con la undécima pasada, y es el hallazgo regional.** En el plano del comprobante,
LATAM tenía **la capa open source más fuerte del mundo** (`wmixvideo/nfe`, 770★, Apache-2.0, push
del día) porque Brasil obliga desde 2008. Acá **se invierte**: Brasil tiene el régimen más ambicioso
de la región —OPIN, con APIs estandarizadas y consentimiento, más una ley de contrato nueva— y lo
que hay de código abierto es **un (1) repositorio**: `luciano-coelho/opin-doctor-ppgcc-ufsc` (**MIT**,
creado 2026-07-20, push 2026-11-24), un entorno local completo de OPIN —gateway mTLS, Authorization
Server— publicado **desde un posgrado de la UFSC, con 0★**. ⚠️ Y su archivo MIT dice «Copyright (c)
2025 **Open Insurance Brasil**», una entidad que **no es la que publica el repo**: la licencia es
legítima y la **procedencia no es verificable** (cuarto modo de trampa de licencia de esta KB).

**La oportunidad, y es la más limpia del plano.** **Open Insurance es un riel de distribución que
nadie construyó del lado del agente.** Existen el consentimiento, las APIs estandarizadas y el
registro de operaciones; no existe **un cliente OPIN-nativo de seguro de viaje**. Y el problema de
adopción que reporta el sector —baja demanda, fricción en la jornada— es **exactamente** el problema
que un agente resuelve: el consentimiento OPIN es un flujo tedioso para un humano y trivial para un
agente que ya tiene el contexto del viaje.

El entregable concreto: un cliente OPIN de viaje que (a) use el consentimiento explícito como
mecanismo de autorización, (b) **cotice y no bindee** (Receta 34), y (c) conserve el expediente
exportable al asegurado que la Lei 15.040 vuelve derecho —no buena práctica— (**Receta 35, paso 5**).
`opin-doctor` sirve de entorno de desarrollo local, que es justo lo que falta para empezar sin
homologación.

**Gaps declarados de la región, y uno es llamativo:**
1. No se localizó **ningún lanzamiento de seguro paramétrico de viaje en LATAM**, mientras que esta
   misma pasada midió cuatro en EMEA, North America y APAC (Cover-More, Aviva, Medavie, SCTI). Es
   una **ausencia medida**, no una afirmación de que no exista.
2. No se localizó regulación de seguro de viaje de **México (CNSF), Chile, Argentina, Colombia ni
   Perú** en esta pasada.
3. **Cero repositorios** de seguro de viaje de cualquier país de LATAM, más allá del repo académico
   de OPIN.


#### Plano de la unidad regulada — LATAM (2026-11-28)

**LATAM rompe, por primera vez en cuatro pasadas de travel, el patrón de «LATAM va adelante de su
narrativa»: acá va atrás, y la razón es estructural — la obligación es municipal, no nacional.**

**CDMX — registro obligatorio, con el Mundial como reloj.** El registro de inmuebles de hospedaje
temporal ante el gobierno capitalino **es obligatorio**, se tramita en línea y **gratis** en
**estanciaseventuales.cdmx.gob.mx** con cuenta **Llave CDMX**, y alcanza a quien opera por Airbnb,
Booking y Vrbo. Una fuente fecha su entrada en vigor el **2026-05-22**. Quien opere **más de tres
inmuebles** debe constituirse como **establecimiento mercantil**. ⚠️ **Las fechas límite están en
conflicto**: una guía habla de **prórroga hasta diciembre de 2026** y otra del **2026-06-20**.
Confirmar en el portal oficial. El encuadre político es la **Copa del Mundo 2026**, lo que hace de
esta la obligación **con el plazo más caliente de la región**.

**CABA — la más antigua de la región, y la que tiene un veto privado encima.** La **Ley 6255** exige
registrar la propiedad ante el **Ente de Turismo** porteño para ofrecerla en Airbnb o Booking; el
alquiler temporario se define de **una noche hasta un máximo de tres meses**; el trámite va por el
sistema **TAD**. Además hay que **notificar al consorcio** y **contratar seguro de responsabilidad
civil**. **El dato que cambia el diseño del producto:** el **reglamento de copropiedad puede
prohibir** el alquiler temporario, y esa prohibición **vincula a todos los propietarios**. Es decir:
en CABA **un listado puede estar registrado ante el Estado y ser igualmente ilícito** por el
reglamento del edificio. **Ninguna atestación de VRP modela eso** — ni `registry_verified` lo
captura, porque el registro estatal no sabe del consorcio.

**Brasil — no hay registro nacional, y el obstáculo real es el condominio.** La **Lei do Inquilinato
(8.245/1991)** trata la *locação por temporada* como contrato de **hasta 90 días sin servicios de
hotelería**. El **2026-05-07** la **2ª Seção del STJ** decidió, **5 votos a 4** (**REsp
2.121.055**), que el alquiler de corta temporada en **condominio residencial depende de autorización
en asamblea con dos tercios** de los condóminos. Lo municipal está **en trámite, no sancionado**:
Río **PL 2265/2026** (crearía *cadastro* municipal con fechas de check-in/check-out y montos
recaudados, **todavía no votado en plenario** a agosto de 2026), Curitiba **PL 005.00646.2025**
(hasta 120 días al año, inscripción en el *cadastro municipal de atividades econômicas*), y
**Salvador Lei nº 9.877/2025**, ya sancionada, que habilita cobrar **ISS** a quien ofrece el
inmueble — Airbnb se pronunció en contra y pidió coordinación nacional. ⚠️ **Las fuentes se
contradicen** sobre qué ciudades ya exigen *cadastro*: una afirma que São Paulo, Río, Florianópolis
y Foz do Iguaçu ya lo piden; otra dice que Río **no tiene** reglas específicas. Dado que el PL de
Río sigue en trámite, **la segunda parece más precisa**. Verificar municipio por municipio.

**La consecuencia comercial, y es la inversa de EMEA:** en Europa el artefacto es **un número de
registro estatal**; en LATAM el artefacto que decide la legalidad es, en dos de tres jurisdicciones,
**una autorización privada del consorcio o condominio** — dos tercios de la asamblea en Brasil, el
reglamento de copropiedad en CABA. **Eso no está en ningún registro público y ningún protocolo lo
modela.** Un agente que verifique `registry_verified` contra el Ente de Turismo porteño y confirme
la reserva **puede estar confirmando una estadía ilícita**. Es el mismo tipo de defecto semántico que
la pasada undécima encontró en el comprobante fiscal: **ejecutar correctamente y destruir el
resultado**.

**La oportunidad concreta en LATAM, por orden de inmediatez:** (1) **CDMX**, porque el plazo está
vivo y el padrón es gratuito y en línea —integrarlo es trabajo acotado y el Mundial le pone fecha—;
(2) **CABA**, donde el producto que falta es la **constancia de autorización del consorcio** como
atestación propia, un campo que no existe en VRP ni en OpenSTR y que **Globant puede proponer como
extensión**; (3) **Brasil**, donde todavía **no hay a qué integrarse** a nivel nacional y lo
construible es el **expediente de la asamblea de dos tercios**, que es un documento, no una API.

**Lo que NO se examinó:** Chile, Colombia, Perú y Uruguay. **Brecha de cobertura declarada**, no
ausencia de regulación.

#### Plano de la tripulación — LATAM (2026-11-29, decimocuarta pasada)

**La única región donde el límite de tripulación nace de una LEY LABORAL, y la única ausente del
esquema abierto.** Las dos cosas juntas la convierten en la oportunidad mejor definida del plano
para Globant.

**La estructura legal brasileña, que no tiene equivalente en las otras tres regiones.** El
**RBAC 117** de **ANAC** —gestión del riesgo de fatiga humana— implementa la **Lei 13.475/2017**, la
**«Lei do Aeronauta»**, y sus definiciones de jornada se anclan en los **artículos 35 y 39** de esa
ley. ANAC publicó además una **tabla de referencia cruzada entre la Lei 13.475/17 y el RBAC 117
(Emenda 01)**, que es exactamente el insumo de *source binding* que un modelo de reglas necesita.

Límites que figuran en el resumen de esa correspondencia: jornada máxima de **11 horas** para
tripulación **mínima o simple** y **14 horas** para tripulación **composta**, con límite mayor para
tripulación de **reforço**; el período de servicio se define desde la presentación en el puesto, y en
vuelo doméstico **termina 30 minutos después del corte de motores**. Los guías operacionales del
RBAC 117 (apéndices A, B y C) están publicados por el **sindicato de aeronautas**, lo que confirma
el carácter **laboral y sindical** de la fiscalización en la región: aquí el límite de servicio no
es sólo materia de seguridad operacional, es materia de **derecho del trabajo**.

**La brecha, con artefacto y camino.** `crew-rules` —la única ontología abierta de reglas de
tripulación del mundo, **Apache-2.0**— preserva EASA, FAA y CASA, y **no tiene una sola regla de
LATAM**. Modelar RBAC 117 ahí es una contribución **acotada, verificable y sin permiso previo**
(licencia permisiva), y posicionaría a Globant como autor del **primer modelo de regla de tripulación
de LATAM** en ese esquema. Ver Receta 42.

**El vacío de código, medido.** No se localizó ningún repositorio de jornada de tripulación de
autoría latinoamericana: los ocho repos del tramo FTL son europeos, británicos, indios o sin
jurisdicción declarada, y seis no tienen licencia. El dato brasileño **no falta** —la norma, la
tabla de correspondencia y los guías están publicados—: falta **la capa de software sobre un dato que
ya es público**. Es el mismo diagnóstico que el pase de salud dio para SINAN/DATASUS y que el pase
del comprobante dio al revés (allí LATAM tenía la capa open source más fuerte del plano, porque
Brasil obliga desde 2008). **Aquí Brasil obliga y la capa no existe.**

⚠️ **Lo que no se pudo confirmar y por tanto no se promete:** ANAC abrió la **consulta pública
CP 08/2024** sobre una **enmienda al RBAC 117** y **no se pudo verificar si fue adoptada**. Se modela
la Emenda 01 y se pinea la edición. Y **no se midieron** las normas de jornada de tripulación de
**México, Argentina, Chile, Colombia ni Perú** en esta pasada: no es ausencia, es no medido.



#### Custodia del dinero anticipado — LATAM (2026-11-29, decimoquinta pasada)

**El hallazgo de la región: el registro existe, la garantía no — y el propio Estado lo aclara.**
Es la primera vez en cinco pasadas de travel que LATAM **no** aparece adelantada respecto de su
narrativa: en este plano está genuinamente atrás, y la razón es estructural.

**Brasil:**

| Hecho | Detalle |
|---|---|
| **Cadastur** | Registro del Ministerio de Turismo, **obligatorio** para agencias de turismo, medios de hospedaje y guías |
| **Lo que el Estado mismo advierte** | Estar inscripto **«não deve ser encarada isoladamente como garantia de segurança»**. El Ministerio recomienda verificar la procedencia de la empresa por otros medios |
| **Fondo garantidor** | **No existe** |
| **Colapso ViagensPromo** (abril 2025) | La operadora **estaba** en el Cadastur. Las agencias perjudicadas pidieron regular las operadoras con autorizaciones específicas, criterios de actuación financiera y **«a criação de um fundo garantidor obrigatório»** |
| Estado de ese pedido | **No aprobado** al cierre de esta pasada |
| Vía de reclamo real | Procon estatales y `consumidor.gov.br` — canales de queja de consumo, **no** un fondo |

**La advertencia de producto que sale de acá y vale para los doce verticales:** **un número de
registro verificable prueba EXISTENCIA, no SOLVENCIA.** La pasada 13 (plano de la unidad regulada)
construyó mucho sobre el número de registro como primitiva de confianza; este plano marca su
límite exacto, y lo marca con el caso más caro posible: una operadora debidamente registrada que
quebró con el dinero de los viajeros adentro.

**La oportunidad de la región, y es honestamente modesta:** no hay esquema al que cumplir, así que
no hay motor de cumplimiento que vender. Lo vendible es lo contrario: **custodia voluntaria como
diferencial competitivo.** Un operador brasileño que pueda *probar* —con el saldo pendiente de la
Receta 44, auditable— que el dinero de los viajeros que aún no viajaron está segregado, tiene un
argumento de venta que ningún competidor registrado puede igualar, y no necesita permiso de nadie
para construirlo. En EMEA eso es obligación; en LATAM es ventaja.

**Argentina: buscado y NO ENCONTRADO.** Se buscó fondo de garantía para agencias de turismo y no
apareció información. **Hueco declarado**, no ausencia confirmada: habría que leer la normativa de
la Secretaría de Turismo y del registro de agencias directamente.

**México, Chile, Colombia, Perú: NO BUSCADO en esta pasada.** No hay base para afirmar nada. Se
nombra para que la próxima pasada sepa que es terreno virgen y no lo cuente como cubierto.

*Agregado el 2026-11-30 — decimosexta pasada, plano del deber de cuidado:*
- **LATAM es la única región con una obligación *nueva* y fechada en este plano, y no es de
  seguridad física: es psicosocial.** La **NR-1** de Brasil obliga a incorporar **riesgos
  psicosociales** al **PGR** y tratarlos como cualquier otro riesgo ocupacional —identificarlos en
  el inventario de riesgo y fijar plan de acción con seguimiento—, con **fiscalización plena desde
  el 26-may-2026** (postergada desde 2025), multas por el régimen de la **NR-28**, y alcance a
  **remoto, híbrido y teletrabajo**. Micro y pequeñas empresas de grados de riesgo 1 y 2 quedan
  exentas del PGR pero **deben conservar la AEP** (avaliação ergonômica preliminar).
  **Consecuencia de diseño, concreta y distinta de las otras tres regiones:** el expediente de deber
  de cuidado de un cliente brasileño **debe registrar carga de viaje** —nocturnidad, husos
  horarios, días consecutivos fuera de casa— **y no sólo peligro físico del destino.**
- ⚠️ **Conflicto de fuentes sin resolver, y hay que decirlo antes de asesorar.** Una fuente reporta
  que el ministro **André Mendonça suspendió el efecto penal** de las disposiciones psicosociales de
  la NR-1 el **25-jun-2026**, inicialmente por 90 días. **No hay segunda fuente**, la propia página
  tiene fechas internas inconsistentes, y si la ventana de 90 días corrió, habría vencido hacia
  fines de septiembre de 2026. **El estado al 30-nov-2026 queda SIN CONFIRMAR: verificar con el STF
  o con abogacía local antes de asesorar a un cliente.** La obligación de registro en el PGR no
  depende de esa suspensión; el efecto sancionatorio sí.
- **El hueco de código de la región, medido con cuatro consultas y no con una.** La familia
  Apache-2.0 de clientes de feeds oficiales de peligro cubre EMEA, North America y APAC y **no tiene
  un solo miembro de LATAM**: `sismologia API cliente` → **0**; `SSN sismos Mexico API` → **0**;
  `SENAPRED Chile alerta` → 3, **los tres de 0★** (sólo
  [`fabianodin23-lab/senapred-monitor`](https://github.com/fabianodin23-lab/senapred-monitor) tiene
  licencia, MIT); `defesa civil alerta API` → 2, **ninguno es librería**.
  **Chile, México y Brasil publican alertas oficiales (SENAPRED, SSN, Defesa Civil) y nadie las
  envolvió en una librería mantenida.** Escribir el miembro LATAM de una familia que ya existe es
  **el aporte más barato y más defendible de todo el plano**: se contribuye a *upstream*, se hereda
  el idioma y los tests de doce repos hermanos, y no se mantiene un fork. Es además el tipo de
  aporte que se muestra en una propuesta.
- **Contexto de adopción:** *[estudio patrocinado por Booking.com]* LATAM lidera el mundo en
  familiaridad con AI, con **89%** de respondentes declarando conocer la AI y su funcionamiento;
  *[estimación de vendor]* MarketsandMarkets proyecta el mercado regional de AI en turismo de
  ~US$93,7M (2024) a ~US$372,6M (2029). Del lado del Estado, **MINCETUR y PROMPERÚ** integraron un
  asistente de viaje con AI en **Peru.travel**, y Chile tiene app estatal con asistente y
  geolocalización. **El patrón que esta KB ya registró se mantiene: en LATAM la compra estatal llega
  antes que la privada** — y es la puerta de entrada también para este plano.
- ⚠️ **Sigue sin aparecer regulación de AI específica de travel en la región**, y las búsquedas de
  este plano tampoco la encontraron. Se escribe para que el silencio no se lea como cobertura.


#### Liquidación interlineal — en LATAM la noticia de 2026 es carga, no pasajeros, y conviene decirlo así (2026-11-30)

Decimoséptima pasada. Es el caso donde la respuesta honesta es que **el movimiento regional está en
otro lado del que uno iría a buscar**.

- **Lo que de verdad pasó en 2026 es CASS, el sistema de liquidación de carga aérea**, no el
  interlineal de pasajeros:
  - **México**: IATA lanzó el **CASS doméstico en abril de 2026**. Y **México es el segundo país
    del mundo, después de Estados Unidos, en implementar IATA FlexiPay** (facturación en tiempo
    real y arreglos de prepago). Es el dato LATAM más fuerte del plano: **la región no va atrás acá,
    va segunda.**
  - **Brasil**: CASS doméstico **planificado para principios de 2027** — **no está vivo**. Brasil
    registró más de **791.000 toneladas** de carga aérea en 2025, con el **7,9 %** de tráfico
    doméstico.
  - **Paraguay**: prevé abrir **CASS Export en el último trimestre de 2026**.
- **Hueco declarado:** no se encontró **nada específico de liquidación interlineal de pasajeros vía
  ICH para aerolíneas regionales de Brasil o México en 2026**. Se buscó. Lo que hay es carga. Quien
  prepare una reunión de pasajeros en LATAM no debería llevar las cifras de CASS como si fueran del
  plano de pasajeros.
- **El precedente que hay que tener a mano, porque es el riesgo real del plano en la región.** A
  **Interjet** (México) IATA la suspendió **enteramente, incluido su Billing and Settlement Plan**.
  **La expulsión de la liquidación es un evento de muerte comercial**, no una sanción
  administrativa: una aerolínea fuera del BSP no puede cobrar por el canal de agencias. Es el
  complemento exacto del hallazgo de la pasada 15 en esta misma región: **el Cadastur brasileño
  prueba existencia, no solvencia** — y acá, simétricamente, **la membresía de liquidación es lo que
  prueba que se puede cobrar.** (La fuente de Interjet es una entrada enciclopédica y el hecho es
  **histórico, post-pandemia, no de 2026**; se registra como precedente, no como novedad.)
- **Dónde vende Globant.** Dos frentes concretos y distintos: (1) integración de CASS doméstico y
  **FlexiPay** en México, que existe hoy y tiene poquísimos implementadores en el mundo porque es el
  segundo país; (2) preparación para el **CASS doméstico de Brasil de 2027** — una fecha futura y
  conocida, que es la condición que esta KB identificó como la que **sí** produce trabajo planificable.
- **Y el dato de licencia que le toca a la región:** la pasada 11 encontró que en comprobante fiscal
  **la capa open source más fuerte del mundo es brasileña** (`wmixvideo/nfe`, 770★, Apache-2.0),
  porque Brasil obliga desde 2008. En liquidación interlineal **no hay equivalente**: la obligación
  es de membresía privada, no estatal, y **la membresía privada no generó código abierto en ninguna
  región.**
#### Crucero y pasajero marítimo — la región donde la obligación es un número por cabeza que ya se duplicó, y es el caso más facturable del plano (2026-12-01, decimoctava pasada)

**El hecho, con fechas y con sus conflictos marcados.** México cobra un **derecho a pasajeros de
crucero no residentes**, cuyo recorrido es la historia regulatoria más limpia de las cuatro
regiones en este plano:

| Vigencia | Tarifa | Nota |
|---|---|---|
| propuesta original | 42 USD | **Retirada** tras negociación de la FCCA |
| desde **2025-07-01** | **5 USD** | Arranque efectivo |
| desde **2026-08-01** | **10 USD** | **Se duplicó hace cuatro meses.** Vigente al día de este pase |
| desde **2027-07-01** | 15 USD | Calendario FCCA |
| 2028 | 21 USD | **Mes en disputa**: una fuente dice 2028-08-01, otra noviembre de 2028 |

**Lo cobra la línea de crucero con el boleto**, y hay reportes de líneas que lo agregaron a
reservas **ya vendidas** como cargo a bordo. Aplica en **todos** los puertos mexicanos, incluidos
Cozumel, Cabo San Lucas, Puerto Vallarta y Costa Maya. SECTUR reportó un récord de **6,5 millones
de pasajeros de crucero en el primer semestre de 2026** *(fuente única, marcada)*.

**Por qué esto es la mejor oportunidad del plano en LATAM, y el motivo es la forma del dato.**
No es un formato que haya que implementar ni un reporte que haya que emitir: es un **cálculo por
cabeza, por puerto, con una tabla de vigencias cuyos escalones futuros ya están publicados**,
aplicado sobre reservas que se venden con doce meses de anticipación. Eso genera dos errores
caros y **repetidos**: cobrar la tarifa vieja en una zarpada posterior al escalón, y facturar un
puerto que el itinerario no tocó —porque el derecho se debe **por puerto tocado** y un cambio de
itinerario por clima rompe la facturación. Ese es exactamente el trabajo de la **Receta 52**, y
es el único de este plano que se factura **por excepción evitada**, que es la forma de cobro que
esta KB ha visto sostenerse en los dieciocho planos.

**El hueco informado:** **no se buscó ni se encontró** nada sobre Brasil y la **ANTAQ**, ni sobre
cabotaje marítimo de pasajeros en LATAM, ni sobre el Caribe como jurisdicción propia. Brasil es
el segundo mercado de la región y queda **sin cubrir en este plano**: es el primer pendiente del
próximo pase. Dicho así para que el silencio no se lea como cobertura.

**El contexto agentic de la región, para dimensionar.** El mercado de IA en turismo de LATAM se
estima en ~**93,7 M USD en 2024** hacia ~**372,6 M USD en 2029** (~25,9% CAGR, MarketsandMarkets):
es un orden de magnitud **menor** que las otras regiones, y por eso el argumento en LATAM no es
el tamaño del mercado de IA sino **el impuesto que ya se está pagando mal**. Del lado del Estado
como comprador —el patrón que esta KB viene registrando en LATAM— Perú lanzó en **abril de 2026**
un asistente de viaje conversacional oficial en Peru.travel, descrito como el primero de
Sudamérica en una plataforma nacional de turismo, y Chile tiene app nacional con asistencia IA.
Ninguno de los dos toca crucero.


#### Mercancía peligrosa en cabina — LATAM: Brasil incorpora ICAO por **instrucción suplementaria**, y el techo de Wh es la cifra en disputa (2026-12-01, decimonovena pasada)

**Grado de fuente: SECUNDARIO.** No se leyó el texto de la IS ni el DOU; `anac.gov.br` no se
consultó directamente en esta pasada. **No citable ante cliente sin leer la IS.**

**Brasil.** La ANAC movió el plano por **revisión de la Instrução Suplementar IS 175-001**
—transporte de artículos peligrosos, que incorpora orientación de OACI—, con publicación en el
**Diário Oficial da União** y revisión fechada en **abril de 2026** (una guía cita la **revisión M
con retificação del 2026-05-22**). Reportado: **hasta dos power banks por pasajero**, **sólo
equipaje de mano**, prohibido **recargar** el power bank a bordo y recomendación de **no usarlo**
para cargar otros dispositivos. La ANAC remite a consultar a la aerolínea, que puede aplicar
medidas adicionales.

**La disputa, y es sobre el número que decide.** Una fuente (Airway) reporta que la ANAC fijó
capacidad **máxima de 100 Wh**; otra (gmapas) describe el esquema de tres bandas —100–160 Wh con
aprobación previa de la aerolínea y **>160 Wh prohibido**—, que es el esquema de ICAO. **Son
reglas distintas para el mismo pasajero:** con la primera lectura un banco de 120 Wh **no
embarca**; con la segunda **embarca con aprobación**. **No se resuelve acá.** Un documento propio
de la ANAC sobre Starlink citaba el límite de 160 Wh, pero es **anterior** a las revisiones de
2026 y por eso no dirime.

**México — hueco declarado explícitamente.** **No se ubicó nada de la AFAC** en este plano. La
búsqueda en portugués/español no devolvió resultado alguno sobre regulación mexicana de power
banks. **No es que México no tenga regla: es que esta pasada no la encontró**, y la próxima debe
buscar `AFAC baterías de litio power bank` y la NOM aplicable. Lo mismo para **Argentina
(ANAC-AR), Chile (DGAC), Colombia (Aerocivil) y Perú (DGAC)**: cero instrumentos ubicados.

**Por qué LATAM es, igual, el caso más limpio del plano.** Brasil es la única de las cuatro
regiones donde el deber viaja en un **documento identificable y versionado** (una IS con número de
revisión y retificação fechada) en vez de un cuadro de guía (NA), un boletín no vinculante (EMEA)
o una marca de certificación (China). Un registro de políticas **versionado por número de
revisión** es exactamente lo que un cliente puede auditar —y es la razón por la que la receta de
LATAM de este plano es la que tiene el entregable más corto.

#### 🆕 Pase 20 (2026-12-02) — el plano del ancla de confianza: hueco DECLARADO, con las consultas escritas

**Esta región sale vacía en este plano, y se dice en vez de rellenarse.** El pase buscó
específicamente material latinoamericano del plano del ancla de confianza y **no encontró
ninguna pieza abierta ubicable**. Lo que se buscó:

| Consulta | Resultado |
|---|---|
| `epassport chip verification Brazil Argentina Mexico passport reader open source Serpro RENAPER` | **Nada específico de país.** Devolvió lectores genéricos (`jgm1997/passport_reader`, `pebri86/epassport_is`, `munkchunk/...`), ninguno latinoamericano |
| `csca masterlist` / `icao pkd` (censo global) | **Ninguno de los 5 repos es de un emisor latinoamericano** |
| `digital travel credential` | 1 repo, finlandés, sin licencia |
| `digiyatra` y equivalentes regionales | Sin equivalente LATAM localizado |

**Lo que NO se encontró, enumerado para que la próxima pasada no lo re-descubra:** ninguna
*master list* nacional publicada abiertamente por Brasil, Argentina, México, Chile, Colombia ni
Perú; ningún lector ni verificador publicado por un organismo emisor de la región; ningún piloto
de DTC latinoamericano. El único dato duro localizado es que **Brasil emite pasaportes con chip
RFID desde noviembre de 2010** *(secundario)*.

**La lectura, y es una posición de mercado, no una queja.** En este plano **LATAM es consumidora
de anclas de confianza que no publica**: un verificador construido en la región para verificar
pasaportes de la región **depende hoy de la lista del BSI alemán o del PKD de ICAO** para
obtener los CSCA de sus propios vecinos. Eso es, a la vez, el riesgo (dependencia externa en una
función soberana) y la oportunidad.

**Oportunidad, y es la más grande de las cuatro regiones precisamente porque está vacía.** No hay
competencia abierta. Dos encargos concretos: **(1)** el **verificador de llegada multi-emisor**
para aerolíneas, hoteles y operadores de la región, con ancla propia versionada y `INDETERMINADO`
explícito; **(2)** la **pieza de agregación de ancla regional** —ingerir el PKD y las *master
lists* publicadas, fecharlas y servirlas— que hoy no existe para nadie y que en EMEA ya tiene
materia prima. **Advertencia de alcance que va en el SOW: agregar y servir anclas no convierte a
nadie en autoridad de certificación ni en participante del PKD; se consume lectura pública y se
publica un espejo fechado.** Ver `compose/patterns.md`, Receta 62.
#### Añadido 2026-12-03 (pasada 21) — el tributo de pernoctación: cero repos, y a la vez el rasgo técnico que ningún modelo abierto del mundo contempla

**La oferta: cero.** Barrido `in:name` en cinco idiomas, incluidos `visitax` y `hospedajes`.
**Ningún repositorio del plano en la región.** Lo único que apareció bajo `visitax` fue
`FionaBerner/visitax-guide`, que es **información para viajeros, no código**. Séptima vez que esta
KB mide cero oferta en LATAM en un plano de cumplimiento.

**Y aun así LATAM va por delante en una cosa concreta: la tarifa depende de quién vendió.** En
México 2026, según una guía fiscal sectorial, varios estados cobran al canal una tarifa distinta
que al hotel:

| Jurisdicción | Hotel | Plataforma | Nota |
|---|---|---|---|
| Ciudad de México | **3,5 %** | **5 %** | La misma noche, dos tarifas según el canal |
| Baja California | — | **5 %** | Reportada sólo la de plataformas |
| Guerrero | — | **5 %** | Reportada sólo la de plataformas |
| Hidalgo | — | — | **Incorporó formalmente a las plataformas** en 2026 |
| Quintana Roo | — | — | **Endureció obligaciones** en 2026 |

**Eso convierte la tarifa en función del canal de distribución, y ningún modelo de datos abierto
del plano —incluido el alemán, que es el mejor— tiene un eje de canal.** Todos indexan por
municipio, temporada, zona y edad. Un operador mexicano que venda por web propia y por plataforma
necesita **dos tarifas para la misma habitación en la misma noche**. Es el hueco de modelado más
específico que esta pasada encontró, y está en LATAM (tendencia 74).

⚠️ **Todas las tarifas de arriba vienen de guías fiscales, no de boletines oficiales estatales.**
La fuente correcta son las **leyes de ingresos estatales** publicadas en los periódicos
oficiales. **Verificar antes de cotizar.**

**Lo demás que está medido en la región.**

- **Visitax de Quintana Roo:** monto **por estadía**, no por noche, y **las fuentes no coinciden
  en el valor para 2026**: 285 MXN (varias, que dicen que el estado confirmó que no subía), 293
  MXN (una, «vigente desde el 2026-02-01»), 283 MXN y 300 MXN en otras. **La tarifa se fija en
  UMA**, así que el valor en pesos se mueve con esa unidad. Pagan los turistas extranjeros;
  mexicanos y residentes están exentos. **Publicar como rango con la fuente, nunca una cifra
  sola.** El ISH estatal (3 % sobre la habitación, más un derecho ambiental en algunos casos) es
  **otro tributo** y no debe sumarse al Visitax como si fuera uno.
- **Brasil, y es la ventana de la región:** la reforma sustituye ISS y PIS/Cofins por **IBS y
  CBS**, y la **LC 214/2025** equiparó la locación por temporada de menos de 90 días al servicio
  de hospedaje. **2026 es la fase de prueba: CBS al 0,9 % e IBS al 0,1 %, sin efecto financiero
  real.** O sea: hay que **emitir los campos del nuevo tributo sin que el dinero se mueva**, que
  es la obligación más limpiamente de software de todo el plano, y por eso el momento de
  intervenir. Sobre la carga final las fuentes **divergen**: de 5,65–8,65 % hoy a ~15,9–16,7 %
  según una y ~16–17 % según otra; el sector logró una **reducción del 40 %** en la alícuota y
  **la ley prohibió que el comprador de hospedaje recupere el impuesto pagado**.
- **Tasas municipales brasileñas, dadas:** **Teresópolis (RJ)** creó una Taxa de Turismo que se
  cobra **desde 2026**, con **valor único por hospedaje, independiente de la cantidad de noches**;
  **Armação dos Búzios (RJ)** cobra por persona (~R$ 14,80); **Fernando de Noronha (PE)** tiene la
  Taxa de Preservação Ambiental con valor diario progresivo.

**Huecos declarados, y hay que decirlos como huecos y no como inactividad.** **Argentina y
Colombia: buscados explícitamente, cero resultados relevantes** — ni obligación fechada ni
herramienta. No medí Chile, Perú ni Uruguay en este plano. Y no busqué si algún municipio
brasileño o estado mexicano publica esquema de envío telemático, que es la pregunta que decide si
la receta 64 tiene adaptador en la región.

**La lectura comercial.** LATAM tiene **la obligación más accionable del plano ahora mismo**
—la fase de prueba brasileña, que es puro software y no mueve dinero— y **cero** oferta abierta
que la sirva. Y tiene el único rasgo —la tarifa por canal— que obliga a extender el mejor modelo
de datos del mundo antes de poder usarlo aquí.


#### Añadido 2026-12-03 (pasada 22) — el plano de la franja: México obliga al Estado a publicar el registro, y nadie lo lee todavía

**Por sexta pasada consecutiva de esta KB, LATAM está adelantada a su propio relato — y esta vez por
el margen más grande, porque es la única región de las cuatro que convierte el registro de franjas
en un dato público y auditable.**

**México: el marco, fechado.**

| Instrumento | Fecha | Qué establece |
|---|---|---|
| Decreto que reforma el **Reglamento de la Ley de Aeropuertos** | **junio de 2026** | Tres categorías: **Nivel 1** no saturado, **Nivel 2** saturación potencial, **Nivel 3** saturación declarada |
| **Bases Generales** de **AFAC** para Nivel 3 | **2026-08-13** | Determinación de capacidad, **prioridad histórica**, asignación a nuevos entrantes, **monitoreo de uso real**, publicación |
| **Guías Generales** para Nivel 2 | **2026-09-04** | Aeropuertos con congestión potencial |

**⚠️⚠️ El hecho que ordena la región, y es único en el mundo medido esta pasada: las Bases Generales
incluyen un REGISTRO PÚBLICO Y DIGITAL que permite la revisión histórica y la AUDITORÍA de franjas
solicitadas, asignadas, modificadas, devueltas y canceladas.**

La **regla de la pasada 8 de esta flota** dice que donde el Estado publica el conjunto de datos,
aparece la herramienta. Acá **el dato está mandatado por norma y la herramienta no existe**: la
oferta abierta de franjas en LATAM es de **cero repositorios**. Es el hueco más fechado, más
nombrado y más construible del plano **en cualquiera de las cuatro regiones**, y la razón es
estructural: **es la única jurisdicción donde la sexta barrera del catálogo —el monopolio de datos
del coordinador designado— está siendo abierta por decreto.**

**Las reglas mexicanas no son las del WASG, y por eso no se reusa un modelo europeo.**

| Regla | Umbral medido | Por qué es computable |
|---|---|---|
| **Nuevo entrante** | Aerolínea con **menos de SIETE** franjas programadas en el aeropuerto el día de la solicitud | Condición aritmética sobre el **propio registro público** |
| Reserva para nuevos entrantes | **Al menos 50 %** del *pool* de reserva | Verificable contra el registro |
| **Bloqueo de transferencia** | Operar **2 temporadas equivalentes**; **4** si se obtuvo como nuevo entrante | Es un **reloj**, y nadie lo lleva |
| Uso mínimo | **80 %** ⚠️ **fuentes en conflicto**: una dice «≥80 % en la temporada equivalente anterior», otra dice «**reducido de 85 % a 80 %**» | Publicar como **disputado** |

**Contexto AICM.** Es **el único aeródromo comercial mexicano oficialmente declarado saturado** (a
agosto de 2026). Capacidad reportada en **44 → 46 operaciones/hora** ⚠️ (abril/mayo de 2026, con
condiciones y **fuentes en conflicto**). El **DOT de EE. UU. revocó su Orden 213-2 el 2026-10-16**,
orden que había respondido a la reducción de franjas en AICM — **es decir, el conflicto bilateral
sobre franjas de AICM se cerró hace siete semanas**, y eso vuelve el régimen nuevo políticamente
estable para invertir encima.

**Brasil: régimen estable y sin novedad.** **ANAC** coordina franjas en **cinco** aeropuertos —
**Congonhas, Guarulhos, Pampulha, Recife y Santos Dumont** — bajo la **Resolución 682 de junio de
2022**, que la faculta a declarar Nivel 3, fijar capacidad, **monitorear uso** y aplicar sanciones.
**No hallé cambios en 2026.** Es un régimen con las mismas propiedades computables que el mexicano
y **sin registro público mandatado**.

**Argentina, Chile y Colombia: hueco declarado de cobertura.** No surgió norma fechada ni
herramienta. No es baja actividad; es que **no los busqué uno por uno en este plano**.

⚠️ **Nada de esto fue leído en el DOF ni en el sitio de ANAC.** `irglobal.com` **no resuelve** desde
esta sesión. Las cifras y fechas provienen de prensa especializada y firmas de abogados, que
**discrepan entre sí en fechas y detalles**. **Confirmar en el DOF antes de citar en una propuesta.**

#### Añadido 2026-12-03 (pasada 23) — el dato anticipado de carga: México nombra el artefacto y el canal, y es la ventana más corta del plano

**México es el hallazgo de la región, y es el más concreto de las cuatro.** Las **Reglas Generales de
Comercio Exterior para 2026** establecen que **la información de la Guía Aérea Máster y del manifiesto
de carga aéreo debe transmitirse por la Ventanilla Digital**, conforme a los lineamientos de la
**ANAM**. La **VUCEM** describe que documentos de transporte y manifiestos se presentan a la autoridad
aduanera de forma electrónica, y un extracto publicado en el **DOF en febrero de 2026** dispone que
las empresas de transporte transmitan el manifiesto por el **Sistema Electrónico Aduanero** en los
términos y plazos que fijen las reglas.

⇒ **Deber escrito + artefacto nombrado + canal nombrado = lo que esta KB explota.** Y es **la sexta
pasada consecutiva de travel** en que LATAM aparece por delante de su propio relato.

⚠️ **Dos cautelas que hay que respetar al vender esto.** (1) El plazo de **24 horas de anticipación**
que circula proviene del **art. 17-A del Reglamento de la Ley Aduanera para tráfico MARÍTIMO**, y la
fuente es secundaria: **no presentarlo como plazo aéreo.** (2) Parte del material localizado son
páginas de reglas con unos cinco años de antigüedad que describen el mismo procedimiento, así que
**puede no reflejar la versión vigente**. **Confirmar en el DOF y en los lineamientos de ANAM antes
de comprometer un plazo.**

**Brasil: hueco de cobertura declarado, no inactividad.** No se encontró regla de manifiesto
anticipado **aéreo**. Lo que apareció es de otro régimen y **no se presenta como del plano**: el
calendario de documentos fiscales del Acto Conjunto RFB/CGIBS n.º 4/2026 (18 documentos en cuatro
olas; **transporte aéreo de pasajeros desde el 2026-12-01** — es pasajeros y es fiscal), el **MDF-e**
de carga **por carretera** (sin código de operación de transporte desde el 2026-11-23), y el **e-DBV**
de viajeros. **Una pasada futura debe leer Siscomex Carga y el régimen de manifiesto aéreo de la
Receita Federal directamente.** Argentina, Chile y Colombia: **no buscados en este plano.**

**La capa sectorial, fechada y con sede en la región.** El **World Cargo Symposium 2026** de IATA se
celebró en **Lima, Perú, del 10 al 12 de marzo de 2026**, anfitrión **LATAM Cargo** — **primera vez en
Sudamérica**. LATAM Cargo combina herramientas digitales con su recertificación **CEIV Pharma** para
manejo de carga sensible (⚠️ prensa sectorial citando a IATA, no verificado en IATA directamente).
Del lado pasajeros, LATAM informa que la AI **identifica ~90 % de los clientes** que llaman sin pedir
datos de reserva, con **−20 % de tiempo de atención**, y sitúa su propio ritmo de AI frente a los
ciclos regulatorios de **ANAC** e **ICAO**. ⚠️ **Son cifras de la compañía.**

**Restricción de capital, que es la que decide el tamaño del proyecto:** un informe regional señala
que el capital para pilotos de AI es escaso, **sobre todo para operadores logísticos pequeños** frente
a competidores establecidos. ⇒ **en LATAM el entregable de este plano debe ser corto y de retorno
inmediato** — un validador antes de transmitir, no una plataforma.

**Oferta abierta medida en la región: 0 repos** del plano.


#### Añadido 2026-12-03 (pasada 24) — tiempo compartido: México tiene el régimen más prescriptivo del plano en cualquier región, y es comprobable por máquina

**★ México, y conviene decirlo con todas las letras: de las cuatro regiones, la obligación más detallada
y más automatizable de este plano está acá.** No es una prohibición de conducta, es **una lista de
requisitos de contenido y de documentos anexos** — exactamente la forma que produce código.

**La norma, con su trampa de versión medida.** La **NOM-029-SE-2021**, *Prácticas comerciales —
Requisitos informativos para la prestación del servicio de tiempo compartido*, se publicó en el **DOF el
2022-03-28** (nota **5646979**) y **cancela la NOM-029-SCFI-2010**. La ficha del Sistema de Información
Comercial de la Secretaría de Economía la da como **Vigente**. ⚠️ Una tercera fuente da entrada en vigor
el **2022-03-29**, un día después de la publicación — **no verificado en el DOF**, así que no citar esa
fecha como firme. ⚠️ **Y la trampa que importa de verdad: el portal RCAL de PROFECO y varias páginas
legales vigentes siguen citando la NOM de 2010.** Cualquier verificador tiene que apuntar a la de **2021**
y declarar contra qué versión dictaminó.

**Los requisitos, separados por lo que una máquina puede comprobar y lo que no:**

| Requisito | Fuente | ¿Comprobable por máquina? |
|---|---|---|
| **Tamaño de letra mínimo 10 puntos** en el contrato | NOM-029-SE-2021 | **Sí** — se lee del PDF, no del texto |
| Cláusula que aclare que firmar **no constituye derecho real** sobre el inmueble | NOM-029-SE-2021 (ya en el proyecto de 2021) | **Sí** — presencia y redacción |
| Prevalencia del **texto en español** ante discrepancia | NOM-029 (también en la de 2010) | **Sí** |
| Descripción **clara y detallada de todos los cobros y cuotas** al usuario | NOM-029-SE-2021 | Parcial — presencia sí, suficiencia no |
| Mención y **anexo del Reglamento Interno** | NOM-029 | **Sí** — presencia del anexo |
| **Registro del contrato de adhesión en PROFECO** antes de vender o preventa | **art. 65 LFPC** (con arts. 64 y 73 según el portal RCAL) | Sí, como verificación de estado |
| **Póliza de seguro** contra daños y siniestros | NOM-029-SE-2021 | Sí, como documento anexo |
| **Constancia de inscripción definitiva en el Registro Público de la Propiedad** acreditando que el inmueble está afecto al servicio | NOM-029-SE-2021 | Sí, como documento anexo |

**Consecuencia comercial directa: la venta está bloqueada hasta que el contrato esté registrado.** No es
una multa posible, es permiso de operar. Esa es la razón por la que esta es la oportunidad más vendible
del plano en cualquier región (`compose/patterns.md` receta 75).

**Brasil: el único régimen del mundo medido que le da al intervalo una matrícula propia.** La **Lei
13.777/2018 (multipropriedade)** modificó el Código Civil y la Lei de Registros Públicos: además de la
matrícula del inmueble hay **una matrícula por cada fração de tempo**; cada fracción funciona como unidad
propia para tributos reales (**IPTU**); los dispositivos que hacían responder **solidariamente** a cada
multiproprietário **fueron vetados**, así que el cobro queda individualizado **sin solidaridad**; y ante
incumplimiento la ley prevé la **adjudicação** de la fração de tempo al condomínio edilício. **No se
encontró novedad de 2026** — brecha declarada: haría falta leer Planalto, Receita Federal y actos de
cartório.

**Argentina, Chile, Colombia: brecha de cobertura declarada, no baja actividad.** No se encontró
obligación fechada 2026-27 ni herramienta. Una pasada futura debe leerlas directamente.

**Oferta open source de LATAM medida: UN repositorio, y no es software** —
[bi85/Oddata-VO](https://github.com/bi85/Oddata-VO) (0★, **sin licencia**, último commit 2022-06-26),
material en portugués sobre *Vacation Ownership* / Time Share para el mercado brasileño.

**Oportunidad por región:** el verificador de contrato de adhesión mexicano, y **el modelo de datos
brasileño como diseño de referencia para todo el plano**: Brasil ya resolvió en el registro público lo
que ninguna plataforma open source modela — que el intervalo es una unidad con identidad propia, no una
reserva larga.

#### Compensación por disrupción — LATAM (2026-12-03, vigesimoquinta pasada)

**La región con la norma más recién cambiada de las cuatro, y con las dos denominaciones de
compensación más exóticas del plano.**

**Brasil — reforma en vigor desde hace cinco semanas.** La directoría colegiada de la ANAC aprobó
el texto el **2026-09-22** y rige **desde el 2026-10-26** (los 30 días intermedios fueron para
adaptación de las compañías). Una fuente jurídica le asigna el número **Resolução 813/2026**, que
modifica la Resolução 400 e incorpora un **art. 25-B** que mantiene la responsabilidad civil según
la legislación y los tratados. Contenido medido:

| Elemento | Dato |
|---|---|
| Reembolso de asistencia material | Nuevo, **sólo en tres hipótesis**: limitación de infraestructura aeroportuaria, falta comprobada de proveedor local, u otra situación emergencial imprevisible |
| Plazo de devolución | **7 días** |
| Demora >4 h | Art. 21: tres alternativas obligatorias — reacomodación, reembolso u otro transporte |
| **Preterição (denegación de embarque)** | **250 DEG** doméstico / **500 DEG** internacional |
| Daño moral | **No hay importe automático** en la Resolução 400 por el solo atraso; lo fija la Justicia |

**La denominación brasileña es el hallazgo técnico de la región:** el importe está en **DEG/SDR**
(Derechos Especiales de Giro, la unidad del FMI), no en reales. Una fuente estima 250 DEG en
~R$1.975 para 2026. Eso significa que **un cálculo correcto para Brasil exige una cotización DEG
del FMI a la fecha de pago** — una dependencia de dato externo que ninguna de las siete
herramientas medidas tiene, y que no es un detalle de implementación sino la diferencia entre un
importe correcto y uno desactualizado.

**Argentina — el canal es el producto.** **Resolución ANAC 188/2026**, firmada el **2026-03-31** y
publicada en el Boletín Oficial el **2026-04-01**, crea un servicio de **conciliación en línea y
gratuito** (previsto por el **Decreto 809/2024**). Relojes medidos: el pasajero reclama primero a
la aerolínea, que tiene **30 días hábiles** para responder; en la conciliación tiene **10 días
hábiles** para aceptar y la ANAC envía un segundo aviso con **5 días** más. **La ANAC no tramita
daño moral ni lucro cesante** — eso va a la Justicia Federal. Marco de fondo: Resolución ANAC
**1532/98** (⚠️ una fuente la cita como «1532/2015»; **la numeración está en disputa, verificar
antes de citar**). Vuelos internacionales: Convenio de Montreal.

⚠️ **TRAMPA DE FUENTE MEDIDA ESTA PASADA, Y ES DE LAS QUE ENSUCIAN UNA KB ENTERA:** un documento
atribuyó la **«Resolución ANAC 813/2026, en vigor el 26 de octubre de 2026»** a **Argentina**. Esa
norma y esa fecha son **brasileñas**. **Tres reguladores distintos comparten el acrónimo ANAC:**
Agência Nacional de Aviação Civil (Brasil), Administración Nacional de Aviación Civil (Argentina)
y Autoridade Nacional da Aviação Civil (Portugal). El censo de repos produjo de forma
independiente el tercer caso: el único `ANAC` real dentro de los árboles apuntaba a
`formdigital.anac.pt`. **Nunca aceptar «ANAC» sin país.**

**Colombia — la segunda denominación exótica: porcentaje de tarifa.** Marco: **RAC 3** de la
Aerocivil. Según la **propia Aerocivil**:

| Supuesto | Derecho |
|---|---|
| Demora >5 h, sobreventa sin acuerdo, o cancelación imputable a la aerolínea | **30 % del valor del trayecto**, en efectivo u otro beneficio acordado |
| Demora 1–3 h | Refrigerio y llamada de hasta 3 minutos |
| Demora 3–5 h | Se agrega comida |
| Pernocte fuera del domicilio después de las 22:00 | Hotel y traslados |

⚠️ **Dato contradictorio descartado:** una calculadora de consumo afirma que el RAC 3 permite
reclamar **«hasta el 50 % de la tarifa»** por demoras de más de 3 h. **Contradice el 30 % y el
umbral de 5 h de la fuente oficial.** Se descarta la calculadora y se cita Aerocivil.
Procedimiento: el **art. 3.10.2.18** del RAC 3 permite reclamar ante la Aerocivil **sin agotar**
antes el reclamo directo ante la aerolínea. No surgió nada sobre un rol de la Superintendencia de
Transporte ni sobre cambios de 2026 al RAC 3 — **gap declarado**.

**Chile, Perú, México — HUECO DE COBERTURA DECLARADO.** No se buscaron en esta pasada por límite
de alcance. No es ausencia de norma.

**Oferta de código abierto en LATAM: CERO repos.** Cuarta pasada consecutiva de esta KB con el
mismo resultado en la región.

**La oportunidad de LATAM, y es la más vendible del plano completo:** Colombia y Brasil requieren
**insumos que la reserva no contiene** — Colombia necesita **la tarifa** (dato privado del boleto,
no la distancia pública) y Brasil necesita **la cotización DEG del día de pago**. Eso rompe el
supuesto sobre el que están construidas las siete herramientas europeas, que calculan todo con
coordenadas públicas. **Quien resuelva la denominación por tarifa y la conversión DEG tiene la
única implementación correcta de la región**, y el canal de entrada ya está publicado por el Estado
en Argentina (conciliación ANAC), Brasil (`consumidor.gov.br`) y Colombia (Aerocivil).
#### Añadido 2026-12-03 (pasada 26) — el plano del ruido: LATAM es la región con la obligación MÁS reciente y fechada, y otra vez por delante de su narrativa

**Séptima pasada consecutiva de travel en que LATAM llega con norma dated y sin herramientas.**

**★ Chile — la obligación más limpia del plano en cualquier región, por su fecha.** La **AIC 10/2026
de la DGAC** establece que **desde el 2026-07-14 a las 00:00 UTC y de forma permanente**, todos los
explotadores aéreos **nacionales e internacionales** de aeronaves subsónicas propulsadas por
turborreactores por encima de cierto peso máximo de despegue aplican un **procedimiento de atenuación
de ruido en la salida** en **Santiago (SCEL / Arturo Merino Benítez)**; deriva de una **resolución de
calificación ambiental de 2003**. **Ya está vigente** — es venta de remediación, no de preparación.

**México — un umbral en EPNdB, que es una comparación de tabla.** La **Circular Obligatoria
Av-036.01/26** de la **AFAC** fija **límites máximos permisibles de ruido** para aeronaves de ala
fija subsónicas a reacción, con valores en **EPNdB** para **ruido lateral, de sobrevuelo y de
aproximación**. ⚠️ Los extractos recuperados son **fragmentarios**: las cifras exactas **no se
publican aquí** y hay que leer el PDF oficial.

**Brasil — el marco más desarrollado y el único con un número de obra.** El **RBAC n.º 161** de la
**ANAC** gobierna la gestión del ruido aeronáutico, con **curvas de ruido** en los planes de
zonificación, y el **RBAC n.º 91** prevé restricciones a aeronaves ruidosas. En **Brasília** se
exigen **atenuadores de ruido de 25 dB en las viviendas situadas dentro de la curva de 65 dB**, y el
aeropuerto convoca su **comisión de gestión de ruido (CGRA)** en 2026 —una reunión el
**2026-09-10**—, con informes de monitoreo de 2025 comparados contra esas curvas. **Aena Brasil
publica informes anuales de ruido aeronáutico por aeropuerto** (vistos para SBJU y SBKG).
**Ese 25 dB dentro de la curva de 65 dB es la única obligación de este plano, en cualquier región,
que se traduce en una intervención física por vivienda** — es decir, en un padrón de inmuebles
calculable a partir de un contorno.

**Colombia — hueco declarado de cobertura, no ausencia de norma.** No encontré su normativa de ruido
aeroportuario y **no la busqué por separado**. Una pasada futura debe leer la Aerocivil directamente.
**Argentina y Perú: no indagados en esta pasada.**

**Suministro medido: CERO repositorios** de origen o enfoque LATAM en todo el plano.

**Límite de fuente, declarado:** **`aipchile.dgac.gob.cl` no resuelve desde este entorno** (código
000), y los documentos mexicano y brasileño llegaron por **extractos de búsqueda**. **Ninguno de los
tres fue leído en forma primaria.**

**Oportunidad (receta 85), y es la de mayor hueco competitivo del plano:** verificación de
conformidad, que **no** requiere modelo obligatorio alguno — (a) ¿se voló el procedimiento de
atenuación chileno?, por salida, con la desviación medida, sobre `traffic` (**MIT**); (b) ¿qué flota
está dentro del umbral EPNdB mexicano?, cruce de certificados de ruido contra la circular; y (c) el
padrón de viviendas dentro de la curva de 65 dB brasileña, que **sí** necesita contorno y por tanto
`phonometry` (**MIT**) con la validación de edición declarada.



#### Añadido 2026-12-03 (pase 27) — el plano del pasivo de fidelización

**LATAM vuelve a ir por delante de su narrativa, séptima pasada consecutiva de este patrón en la
flota: es la única región con un proyecto de ley específico sobre puntos y millas.**

**Brasil, PL 3083/2026.** Aprobado por la **Cámara de Diputados el 2026-08-13** y **girado al
Senado**: **no está vigente.** Es, de las cuatro regiones, el único instrumento que legisla
directamente sobre la comercialización de puntos. Lo medido:

| Provisión | Contenido reportado | Consecuencia de producto |
|---|---|---|
| **Dos regímenes** | Según exista o no **conversión oficial de puntos a dinero** | El régimen es un **campo** del programa, porque cambia qué está permitido |
| Programas **con** conversión real | Pueden fijar reglas propias de comercialización y transferencia | Configurable |
| Programas con conversión **limitada o residual** | **Prohibido restringir** la venta o transferencia de millas | Hay que **quitar** candados existentes |
| Quien vende puntos | Obligado a ofrecer **mecanismo oficial de liquidez** que convierta a dinero | Un endpoint de cotización y liquidación: ver Patrón 30 |
| Biometría facial | **Vedado** limitar la comercialización a quien no la haga; exige alternativas razonables, accesibles y no discriminatorias | La biometría es **una** opción, nunca la única |

⚠️ **Dos cautelas que hay que decir antes de vender.** (1) **No es ley**: mientras el Senado no vote,
rigen las reglas de cada programa. (2) **La ANAC declara expresamente que no regula los programas de
fidelización** —su competencia empieza en el transporte aéreo y remite las cuestiones del programa a
la empresa—: por tanto **no hay autoridad aeronáutica que certifique nada aquí**, el régimen es de
consumo. No se encontró nada específico de **Senacon** en esta búsqueda: **hueco declarado.**

**Suministro abierto de la región, y es el mejor posicionado de los cuatro bloques.**

| Activo | Licencia | Por qué importa en LATAM |
|---|---|---|
| [jvillatox/loyaltyos](https://github.com/jvillatox/loyaltyos) | MIT, 1.079 B `ae22f65a1f6c` | Locale **`es-MX`** nativo (`estimatedLiability` → «Pasivo Estimado») y adaptador de coalición **Apprecio**: México, Chile, Perú, Colombia y Ecuador. **Único motor de puntos abierto con cobertura LATAM de fábrica** |
| `eduard0vieira/award-tool` | **sin licencia** | Único raspador medido que cubre **LATAM** y **Smiles**. Referencia, no dependencia |

Es una inversión del patrón habitual de este KB: aquí LATAM **no** es el bloque con cero
repositorios —como le pasó a retail en dos planos seguidos—, sino el único con un motor de puntos
localizado y una coalición regional ya adaptada.

**Adopción, de fuentes secundarias.** LATAM Airlines tiene asistente virtual para agencias de viaje
disponible desde **enero de 2026** (reservas, tickets, condiciones tarifarias); un estudio citado por
prensa chilena dice que **un tercio** de las empresas turísticas de la región ya usa IA; datos de SITA
ponen en **63 %** las aerolíneas encuestadas que ya usan IA para decisiones operativas; y sobre NDC,
IATA espera soluciones centrales listas para 2026 con adopción masiva recién **a partir de 2030**.
⚠️ La nota sobre un sistema «Cosmos» de LATAM sobre Google Cloud proviene de un sitio jurídico **sin
confirmación oficial**: no citarla. **No se encontró ninguna norma vigente de IA para turismo o
aerolíneas en la región.**

**Hueco declarado, para la próxima pasada:** **Argentina, Colombia y México** no arrojaron
instrumento fechado sobre programas de fidelización. México importa especialmente porque tiene el
programa de coalición más grande de la región y porque `loyaltyos` ya trae su locale: hay que leer a
la PROFECO directamente. **Es hueco de cobertura, no ausencia de actividad.**
#### Añadido 2026-12-03 (pasada 28) — el plano del animal vivo: la región con el trámite ya digitalizado, y la colisión de acrónimos que puede arruinar un dato

**El hallazgo de la región, y vuelve a adelantarse a su propio relato:** Argentina **ya tiene el
trámite digital**. El documento central para salir del país con un perro o gato es el **Certificado
Veterinario Internacional (CVI) del SENASA**, y para destino Brasil está habilitado el **CVI
digital**, que se tramita en el **Sistema de Mascotas** del SENASA. Requisitos recurrentes en las
fuentes: certificado de salud de veterinario matriculado emitido **dentro de los 10 días previos**,
vacuna antirrábica vigente —y si es **primera aplicación, al menos 21 días antes del viaje**—,
desparasitación interna y externa **dentro de los 15 días previos**, y copia del documento del
responsable. Microchip conforme a **ISO 11784/11785** según una fuente; otra lo da como exigible
sólo según el caso. **Tránsito por Uruguay: aunque sea sólo tránsito, hay que tramitar el CVI con
Uruguay como destino** — una condición de ruta, no de destino, y exactamente el tipo de regla que un
motor acierta y una checklist humana olvida.

⚠️ **Advertencia de una guía de terceros, no confirmada en fuente oficial:** que el certificado debe
usar el **modelo trilingüe oficial del MAPA** brasileño y no el modelo general de exportación del
SENASA, y que un certificado firmado sólo por un veterinario privado **sin refrendo del SENASA es
nulo ante el MAPA**. Esto no aparece en las fuentes argentinas consultadas. Verificar antes de
venderlo como requisito.

**★★★ La colisión de acrónimos que esta región impone al dato, y es una clase de ruido nueva para la
flota.** `CVI` significa **dos documentos distintos en dos regiones**, y los dos están en este plano:

| Región | `CVI` | Quién lo emite |
|---|---|---|
| LATAM | **Certificado Veterinario Internacional** | SENASA (Argentina), para salida internacional |
| Norteamérica | **Certificate of Veterinary Inspection** | Veterinario acreditado, para movimiento **interestatal** de EE. UU. |

Y el segundo aparece literalmente en `Mrwwwwwwww/PetWaymark`: «ownership changes have separate CVI
conditions», en contexto de entrada de gatos **entre estados**. **Un probe por acrónimo que no separe
región funde dos obligaciones de dos continentes en una fila.** No se arregla anclando el término
—`\bCVI\b` acierta las dos— sino **etiquetando la región en el campo**, que es exactamente para lo
que existe el `region:` de vocabulario cerrado del frontmatter de esta KB. Primera colisión
geográfica registrada por la flota, tras los homónimos de palabra compuesta (`tenan`, PLU en
`plugin`) y los de término técnico (`breakage`, `quarantine`).

**Chile.** Aparece en este KB con una app estatal de turismo con asistente AI, pero **para este plano
no se obtuvo obligación fechada**. Brecha declarada.

**Brasil, México, Colombia: brecha declarada de cobertura, no baja actividad.** No se obtuvo norma
fechada 2026-27 ni herramienta para el ingreso de mascotas; de Brasil sólo llegó el requisito del
modelo del MAPA **a través de fuentes secundarias argentinas y una guía comercial**. Una pasada
futura debe leer directamente al MAPA, a SENASICA (México) y al ICA (Colombia). Y hay que decirlo con
precisión porque es la trampa recurrente de esta KB: **`MAPA` dio 24 hits en este KB y los 24 son la
palabra «mapa»** — el ministerio brasileño no estaba, y un conteo lo habría declarado cubierto.

**Oferta LATAM: cero repositorios.** Ninguno de los ocho repos del plano modela una obligación
latinoamericana. `SENASA` **0 de 8** en medición sensible a mayúsculas. El repo con mejor cobertura
LATAM de toda la KB en planos vecinos (`eduard0vieira/award-tool`, pasada 27) no toca este plano.

**Oportunidad, y es la más barata de las cuatro regiones:** el corredor **Argentina→Brasil** ya tiene
el trámite digitalizado del lado argentino, tiene reglas de fecha estrictas y verificables (10 días /
21 días / 15 días), y tiene una regla de ruta que la gente olvida (tránsito por Uruguay). Es un
ruleset pequeño, fechado y de alto volumen estacional. Se construye sobre PetWaymark
(Apache-2.0 + CC-BY-4.0 para los datos) y **no existe hoy**.

#### Añadido 2026-12-03 (pasada 29) — plano de la especie protegida: LATAM tiene el único instrumento VIVO del lado transportista, y el hallazgo que invalida el cribado por CITES

**★★★ El hallazgo más importante de la pasada, y es de esta región.** Dos decomisos en el aeropuerto **Jorge Chávez de Lima** en noviembre de 2026:

| Fecha | Decomiso | Detalle |
| --- | --- | --- |
| **4 de noviembre** | **>3.000 tarántulas** | Ocultas en el equipaje de tres ciudadanos **europeos**; incautadas por aduanas y **SERFOR** |
| **finales de noviembre** | **677 animales vivos** | Tarántulas, escorpiones, ciempiés y lagartijas, en dos maletas con destino a **China**; dos ciudadanos chinos detenidos; valor estimado por prensa local ~**US$100.000** |

**Mongabay reporta que ninguna de las especies incautadas en el caso de las tarántulas está protegida internacionalmente por CITES**, y un reporte relacionado precisa que **menos de 40 ejemplares** están protegidos por CITES. ⚠️ Las dos formulaciones aparecen en notas distintas y **no está claro cuál corresponde a cuál decomiso**: se publica la ambigüedad, no una cifra limpia.

**Consecuencia comercial directa: un cribado construido sobre los apéndices CITES — es decir, sobre Species+ — HABRÍA DEJADO PASAR AMBOS ENVÍOS.** La autoridad operativa es la **lista nacional** (SERFOR), no CITES. El **invertebrado exótico** es el punto ciego del régimen internacional: alto valor unitario, demanda europea y asiática, y mayoritariamente fuera de apéndices. Ver **Receta 91**, que cablea lista nacional **y** CITES, en ese orden de obligatoriedad.

**Brasil:** en el aeropuerto internacional de **Guarulhos** (São Paulo) se incautaron **cactus de especies en peligro endémicas de Rio Grande do Sul**, caso de **biopiratería** con extranjeros detenidos (Mongabay). **No apareció mención de IBAMA** en lo que alcancé: es una brecha de mi cobertura. Nótese que es **flora**, no fauna — el mismo punto ciego de especie no carismática.

**★★★ Avianca + WCS: el único instrumento VIVO del lado transportista en cualquier región.** Firmado **junio de 2023** (comunicado de Avianca 11-jul-2023), **extendido en 2024** a Colombia y la región, con trabajo en **Colombia y Ecuador**. Contenido medido:
- **Capacitación del personal en aeropuertos** sobre detección y prevención, y sobre las políticas de la aerolínea.
- **Revisión de las políticas y procedimientos internos en Colombia** para mejorar la **detección y el reporte de casos a las autoridades**.
- Apoyo al Proyecto Vida Silvestre de WCS para aves amenazadas; Avianca fue aerolínea aliada de la **COP16** (Cali, 2024) con acciones en Putumayo.

⚠️ Las fuentes son **comunicados de Avianca y WCS**: los resultados reportados **no están verificados de forma independiente**.

**Y el contraste que define la oportunidad:** este convenio es **capacitación y procedimiento, no software**. Hay un operador aéreo regional comprometido, con políticas internas ya revisadas y personal ya formado — **y sin una sola herramienta**. Es el comprador mejor preparado del plano entero. Y la región tiene el antecedente de lo que pasa cuando el instrumento es un programa: la **Alianza por la Fauna Silvestre y los Bosques** (Perú, con delegación UE) **finalizó sus acciones**.

**LA OFERTA LATAM: CERO REPOSITORIOS.** Medido. Ninguno de los 12 repos del plano tiene origen o dataset latinoamericano.

**Brechas declaradas, no baja actividad:**
- **Colombia:** sólo datos de 2022 (reporte WCS: 1.617 animales vivos decomisados entre jul-dic 2022 en Colombia, Ecuador, Perú, Bolivia y zonas fronterizas de Brasil, con operativos en Bogotá y Leticia). **Nada de 2026.**
- **No alcancé fuentes oficiales de IBAMA, SERFOR ni CITES** con detalle de 2026: todo lo anterior procede de prensa y ONG. Una próxima pasada debe leer IBAMA y SERFOR directamente.
- **Argentina, Chile, México: sin cobertura en esta pasada.**



#### Añadido 2026-12-03 (pasada 30) — el plano del precio total: LATAM tiene la DOCTRINA MÁS EXIGENTE DEL MUNDO en este plano, y es la que ningún verificador implementa

**El hecho que ordena la región, y es el hallazgo regional más importante de la pasada:** en el
resto del mundo el remedio del plano es **divulgar**. En Brasil, **divulgar no es defensa**. Eso
invierte el plano y **rompe todos los verificadores que existen**.

**Brasil — la doctrina que invierte el plano.** La **Nota Técnica n.º 40/2026 del DPDC/Senacon**
(**2026-11-23**) sostiene que la **taxa de arena** cobrada aparte en la entrada **puede ser
abusiva**, con dos razonamientos:

1. Los cargos adicionales deben **corresponder a un servicio efectivamente prestado**.
2. **«La información previa sobre la existencia y el valor del cobro no excluye, por sí sola, la
   eventual abusividad.»**

**Live Nation retiró el cobro** tras la actuación del órgano.

> **Consecuencia técnica, y es la razón por la que esta sección vale una propuesta:** los trece
> verificadores del plano (ver `agents/top.md` de esta pasada) comprueban **una** condición —
> ¿estaba el cargo en el primer precio? Un cargo **divulgado por adelantado pasa los trece** y
> **sigue siendo ilícito en Brasil** si no corresponde a un servicio prestado. **Un verificador
> construido para la FTC, el CMA o la KFTC da verde en Brasil y el cliente queda expuesto.**
> Brasil exige una segunda condición que **ningún software abierto del plano modela**:
> *la contraprestación del cargo*.

Complementario y vigente: la **Portaria Senacon n.º 61/2026** obliga a las aplicaciones de
**transporte y delivery** a detallar la composición del precio — **no alcanza a pasajes ni a
hospedaje**, y no debe presentarse como si lo hiciera. Una nota técnica sobre esa portaria menciona
que, en la regulación de aviación civil, **la exhibición del precio total convive con el deber de
discriminar los componentes tarifarios** — es un fragmento sin contexto suficiente y **se registra
como pista, no como norma citable**.

⚠️ **Hueco declarado para Brasil:** **no encontré ninguna acción de 2026 de Senacon sobre pasajes
aéreos u hospedaje.** La doctrina de la NT 40/2026 es de entradas de espectáculos. Que se aplique al
viaje es **una inferencia razonable del CDC, no un hecho medido.** Una próxima pasada debe buscar
«Senacon passagens aéreas taxas» y «Senacon hospedagem preço total», y leer la NT 40/2026 completa.

**México — PROFECO, el deber más explícito y la aplicación más reciente.** El proveedor debe
informar el **precio total en moneda nacional**, incluyendo **impuestos, comisiones, intereses,
seguros y cualquier otro costo o cargo adicional**, y **no pueden existir cargos ocultos ni cambios
sin previo aviso una vez realizada la reservación**. Aplicación fechada: en **septiembre de 2026**,
en el caso **Ticketmaster**, PROFECO fijó el criterio operativo — **los cargos por servicio son
legales, pero omitir su desglose antes del pago es una falta**, y **las boleterías deben mostrar el
costo total antes de que el usuario presione comprar**. *Ese criterio es directamente transportable
al motor de reservas de viaje y es la regla más fácil de implementar del plano: una comparación entre
el número del botón y el número del cargo.*

Contexto de hospedaje con fecha: con el **Mundial 2026**, PROFECO emitió recomendaciones sobre
plataformas de alojamiento (**2026-06**), advirtiendo que precios excesivamente bajos pueden ser
anuncios fraudulentos, y registró **106 llamadas de asesoría entre 2023 y 2026** sobre este tipo de
hospedaje — principalmente por incumplimientos, devoluciones, **cobros indebidos** y cambios sin
autorización. Y una alerta sobre vuelos y hoteles para el Mundial. ⚠️ **No encontré una acción de
PROFECO contra cadenas hoteleras por cargos ocultos en 2026.**

**Chile — el deber está en la ley y el regulador ya publicó quién falla.** El **artículo 30 de la
Ley del Consumidor** exige informar precios **en términos totales, incluyendo todos los cargos
adicionales que procedan, como los tributos**. Hay una **circular interpretativa de SERNAC sobre
aerolíneas y agencias** apoyada en ese artículo, y en turismo SERNAC exige informar el **precio
total del servicio incluyendo IVA, impuestos, pasajes, estadía, transporte y alimentación**.
**Medición propia del regulador:** un **reporte de publicidad de aerolíneas** de SERNAC califica de
**«precio incompleto»** la publicidad que muestra sólo la tarifa base y excluye el **cargo por
emisión**, y **nombra el caso de Sky Airline**. *Esto es lo más parecido en LATAM a un caso
testigo citable: el regulador ya publicó el patrón y el nombre.*

Dato de 2026 que **no** es una resolución: en **noviembre de 2026** un diputado anunció que oficiaría
a SERNAC por un alza de pasajes Calama–Santiago (de ~120.000 a hasta 600.000 CLP). **Es una denuncia
parlamentaria, no una decisión** — no citarla como precedente.

**Argentina, Colombia, Perú: HUECO DECLARADO DE COBERTURA, NO BAJA ACTIVIDAD.** La búsqueda de una
norma o resolución argentina sobre precio final en publicidad de aerolíneas u hoteles **no devolvió
nada**, y no busqué por separado en la Secretaría de Comercio ni en la normativa de defensa del
consumidor argentina. Colombia y Perú no se buscaron en este plano. **Séptima pasada consecutiva de
travel en que LATAM resulta estar por delante de su narrativa y a la vez con los tres mercados
grandes fuera de cobertura.**


#### Añadido 2026-12-03 (pasada 31) — plano de la devolución al viajero: LATAM por delante de su relato por séptima pasada consecutiva, y Brasil es la mejor oportunidad estructural de CUALQUIER región

**Argentina ya digitalizó el sello, en 2026 y por etapas.** La **RG 5843/2026 de ARCA** sustituye al
régimen de la RG 3.720 y reemplaza el sellado manual en aduana por validación electrónica en tiempo
real. Vigencia: **tercer día hábil tras su publicación, ≈ 2026-05-06**. Despliegue escalonado:

| Etapa | Puntos de salida |
| --- | --- |
| Primera | **Ezeiza** |
| Desde **2026-06-02** | **Aeroparque** y **Terminal de Buquebus** |
| Desde **2026-07-02** | **Mendoza**, **Colonia Express**, **Terminal de Cruceros Quinquela Martín** y puntos restantes |

Condiciones: bienes **gravados y de producción nacional** (los **importados quedan excluidos**),
compra mínima de **AR$70**, y comercios **responsables inscriptos en IVA** que se adhieran
**«a través de empresas adjudicatarias autorizadas por ARCA»** — es decir, **una puerta de operador
autorizado, igual que en EMEA**. Cobro en efectivo, con **tarjeta de crédito emitida en el exterior
(no se aceptan argentinas)** o por giro al exterior. La norma prevé **suspensión** para los
comercios que incumplan. Control aduanero efectivo si se asigna **canal rojo** de selectividad
**o si faltan terminales de autogestión o conectividad** — *el régimen digital define su propio
plan B en papel.*

⚠️ **Dos cautelas que deben acompañar la cita:** (a) un **proyecto de ley de junio de 2026** para
extender el reintegro a productos importados es **sólo una propuesta de diputados**; (b) **las
fuentes consultadas tienen más de 200 días** y **no pude confirmar el estado del régimen a diciembre
de 2026**.

**BRASIL: el hallazgo de la pasada, y corrige una expectativa de hueco.** Brasil **no es** una
región sin régimen: tendrá un programa **Tax Free** que devolverá **CBS e IBS** a turistas
extranjeros, con base en el **art. 471 de la Ley Complementaria 214** y el **art. 516 del Decreto
12.955**. Diseño reportado:

- Cubre **sólo bienes físicos llevados en el equipaje**, con salida **aérea o marítima**.
- El tope de reintegro **no podrá ser inferior a US$1.000** (~R$5.000); el máximo y la tasa de
  conversión los deben fijar el **Ministerio de Hacienda** y el **Comité Gestor del IBS (CGIBS)**.
- **Parte del reintegro se retendrá para financiar el propio sistema Tax Free Brasil** — *la
  comisión del operador escrita dentro de la norma.*
- **Elegibilidad del comercio resuelta POR DATO, no por contrato**: CNPJ regular, emisión de nota
  electrónica y calificación **«A» o «A+» en el programa Sintonia** de la Receita Federal.
- Calendario fiscal de fondo: **CBS desde 2027**, IBS escalonado **2029-2032**, pleno en **2033**;
  en 2026 corren tasas de prueba de **0,9 % CBS y 0,1 % IBS**.

⚠️ **Depende todavía de reglamentación conjunta Hacienda + CGIBS y NO tiene fecha de arranque
confirmada.** No venderlo como régimen vigente.

**Por qué Brasil es la mejor oportunidad estructural del plano en cualquier región:** es el único
sitio donde el esquema **se está diseñando ahora, en digital, encima de una factura electrónica
nacional cuyos esquemas ya son públicos**, y donde la puerta de entrada del comercio es **una
calificación de datos** y no un contrato con un operador. Es el candidato más probable a **publicar
la codificación** que ninguna otra jurisdicción publica (ver la sub-predicción en `agents/top.md`,
pasada 31).

**Colombia:** la **DIAN** gestiona la devolución en **aeropuertos, puentes internacionales y
puertos**, y el trámite debe hacerse **antes de registrar el equipaje**. El **UVT 2026 = COP
52.374**, que es lo que fija el tope máximo de devolución.

**México:** la **Miscelánea Fiscal 2026 (regla 4.6.4)** exige que el turista **se presente ante el
concesionario con la factura y la mercancía**; salida **aérea o marítima**; el reintegro se paga
**en pesos mexicanos**. El concesionario es, de nuevo, **un operador autorizado**.

**Oferta abierta medida en LATAM: CERO repositorios.** Cuatro países con régimen —uno recién
digitalizado y otro en diseño— y **ni una línea de código abierto**. ⚠️ **Hueco declarado:** Chile,
Perú y Uruguay no se investigaron en esta pasada.


#### Añadido 2026-12-03 (pasada 32) — el menor que cruza la frontera: la región con el artefacto más maduro del mundo y cero código

**LATAM va por delante de su propio relato por séptima pasada consecutiva en este KB, y esta vez el
margen es el mayor medido.** Es la única región del mundo donde la autorización de viaje de un menor
es **un artefacto digital, obligatorio y aceptado en frontera**. Y tiene **cero repositorios**.

**BRASIL — el único flujo nativamente digital del plano en el mundo.** La **AEV** (Autorização
Eletrônica de Viagem) se emite por **e-Notariado** al amparo del **Provimento CNJ 103/2020**, con
**videollamada notarial** para verificar identidad. El marco de fondo son la **Resolução CNJ
131/2011** (salida al exterior, menores de 18) y la **295/2019** (viajes nacionales, menores de 16).
Dos datos que valen más que el resto:

- **Aceptación en frontera, con fecha:** la AEV internacional es aceptada por el control migratorio
  de la **Polícia Federal en vuelos internacionales desde febrero de 2023**, por acuerdo con el
  **Colégio Notarial do Brasil**. El artefacto digital **no es un piloto**: lleva casi tres años
  operando en frontera.
- **★ El límite que mata la vía fácil, y es una consulta formal de 2025:** ante consulta de
  **febrero de 2025**, el CNJ respondió que **la firma con certificado digital o gov.br NO sustituye
  el reconocimiento de firma por tabelião**. Es decir: **la identidad digital del Estado brasileño no
  basta**; hace falta el acto notarial. Cualquier propuesta de «firmar la autorización con gov.br»
  está descartada **por escrito y por la autoridad competente**. Vigencia: **2 años** si el
  formulario no especifica plazo.
- Volumen, como indicio de escala y no como estadística nacional: las notarías del **Distrito
  Federal** reportaron un récord de **163 autorizaciones en junio de 2026**.

**MÉXICO — el esquema estatal con el último tramo cerrado.** El **Formato SAM** se inicia en línea
en el **Portal de Servicios del INM** y **sin el sello del INM no es válido**: el menor no sale.
Alcance medido: aplica a menores **mexicanos, con doble nacionalidad y extranjeros residentes**
(temporal, temporal estudiante o permanente) y **NO aplica a menores con condición de visitante
—turistas—**. Un formato **por cada menor y por cada salida**; vigencia **6 meses / 180 días**.
⚠️ **Dos conflictos sin resolver entre fuentes: el costo (294 MXN frente a «gratuito») y si basta la
autorización de un progenitor o hacen falta ambos cuando los dos ejercen la patria potestad.** No
citar ninguno de los dos como dato firme.

**COLOMBIA — el más explícito en el procedimiento.** Permiso de salida del país autenticado **ante
notario o ante consulado colombiano** (art. **110 de la Ley 1098**). El **ICBF** lo otorga cuando se
desconoce el paradero de un progenitor, cuando no está en condiciones de autorizar o cuando el menor
carece de representante legal. La fecha puede ser **exacta, un rango no superior a un mes, o el mes
del viaje**. Y el punto que convierte esto en problema de decisión y no de formulario: **el permiso
de un solo progenitor NO basta si hay conflicto entre ellos — ahí debe otorgarlo un juez de
familia.** Costo reportado para 2026: **2 800 COP más IVA** y **4 800 COP** de biometría (fuente
comercial).

**ARGENTINA — hueco declarado, no ausencia.** La única fuente hallada (diario regional, **sin fecha
clara**) indica que **desde los 13 años el menor debe dar consentimiento expreso** para viajar al
exterior y que dentro del Mercosur basta DNI o pasaporte. **Fuente única y de baja autoridad: no
citar.** Debe leerse Migraciones directamente en una pasada futura.

**CHILE, PERÚ, URUGUAY, BRASIL-interno: huecos declarados.** No se investigaron en esta pasada.
Coincide con lo que este propio fichero ya registraba para Perú y Uruguay.

**Oferta abierta: CERO repositorios en toda la región.** `formato SAM INM` = 0 repos.
`AEV autorizacao eletronica` = 0 repos. `autorizacao de viagem menor` = 0 repos. **La región que
resolvió el problema institucionalmente es la que menos código tiene** — porque la emisión es un
monopolio notarial o estatal y el dato no se publica.

**Oportunidad, y es la más cercana del plano en cualquier región:** no emitir, sino **decidir antes
de emitir**. Colombia pone por escrito el caso que ningún software cubre —**conflicto entre
progenitores ⇒ juez de familia**— y Brasil pone por escrito el que todos intentarían mal —**gov.br
no sirve, hace falta tabelião**. Un **clasificador de ruta de trámite** (qué vía corresponde a esta
familia, con esta custodia, para este destino, y qué la invalida) es construible sin tocar el
monopolio, y es exactamente lo que hoy se resuelve en una consulta de abogado. Ver Receta 103.

#### Añadido 2026-12-03 (pasada 33) — plano del certificado: el deber es municipal, el artefacto se llama «visto bueno», y la oferta abierta es CERO

**La región donde el plano está más fragmentado y peor documentado en fuente primaria.**

**Brasil — la ley tiene nombre propio y clasifica al hotel.** La **Lei 13.425/2017** («Lei Kiss»),
dictada tras el incendio de la discoteca Kiss en Santa Maria, fija directrices generales de
prevención de incendio y desastres para establecimientos, edificaciones y áreas de reunión de
público. La clasificación de ocupación pone al hotel en el grupo **Hospedagem**: **B-1 hotéis**
(hoteles, moteles, pensiones, posadas, hostales, *guesthouses*, y divisiones A-3 con **más de 16
camas**), con categoría separada para hoteles residenciales con cocina en la unidad. Contexto de
ejecución: el incendio de una pensión en **Porto Alegre el 2024-04-26**, con al menos **10 muertos**.
Un comentario de 2026 indica que la ley fue **enmendada en materia de sanciones** y sigue vigente.

**México — no hay NOM federal de incendios para hoteles; el artefacto es estatal y municipal.** Lo
que opera, y se llama por su nombre:

| Jurisdicción | Artefacto | Alcance declarado |
|---|---|---|
| **CDMX** | **Constancia de Seguridad Estructural** | Grupo **A** y **B1**: hoteles, hospitales, escuelas, centros comerciales y edificios de gran aforo. Las consultoras sostienen que **sin ella es imposible obtener el visto bueno del Programa Interno de Protección Civil (PIPC)** |
| **Estado de México** | **Dictamen** de seguridad estructural bajo **NTE-001-CGPC-2016** | inmuebles de riesgo medio y alto, incluidos establecimientos comerciales con afluencia de público |
| **Guadalajara** | distintivo **«Hotel Seguro»** | revisa los PIPC, que incluyen **dictámenes estructural, eléctrico y de gas**. **139 hoteles** con PIPC registrado y vigente |
| **Benito Juárez / Cancún** | **visto bueno** municipal de auto-refugio | **15 a 20 hoteles** cumplen criterios: estructura anticiclónica, planta de luz, agua y alimentos |
| **Acapulco** | **dictamen estructural** tras sismo | hoteles, condominios e inmuebles de alta afluencia |

⚠️ **Advertencia de fuente, y es fuerte: TODO el bloque mexicano proviene de páginas de consultoría
comercial y prensa local, NO de gacetas oficiales.** Varias **mezclan requisitos de estados
distintos**. Antes de citar cualquiera de estos artefactos en una propuesta hay que confirmarlo en la
**gaceta oficial local** o con la dirección de Protección Civil correspondiente. Busqué una NOM
federal de incendios para hoteles y **no apareció**.

**OFERTA ABIERTA MEDIDA: CERO REPOSITORIOS.** De los 21 repos verificados, **ninguno** es de
jurisdicción latinoamericana y ninguno cita norma brasileña o mexicana. El más cercano
geográficamente es `iaac-maai/structure_compliance_check` (**España**, Apache-2.0, chequeo
estructural sobre CTE) — útil como **patrón de implementación** y nada más.

⚠️ **Huecos declarados, no baja actividad: Argentina, Chile, Perú, Colombia y Uruguay no fueron
cubiertos.** No busqué sus regímenes de habilitación ni sus certificados de bomberos. Una pasada
futura debe leerlos directamente.

**Oportunidad, y es la que mejor encaja con el patrón regional de esta KB:** el artefacto mexicano
—**el PIPC con sus dictámenes**— es **compuesto**: estructural + eléctrico + gas, cada uno con su
emisor y su vigencia, y el conjunto condiciona el visto bueno. Eso es exactamente el modelo de datos
de la **Receta 105** (obligación / certificado / veredicto de tres valores), y la cifra de Guadalajara
—**139 hoteles con PIPC vigente** en una sola ciudad— da un denominador contable para un piloto.
**Es construible sin tocar el monopolio de emisión:** no se emite el dictamen, se gestiona su
vencimiento. Y como en el resto del plano, **el competidor real es la carpeta compartida**, no un
producto (Patrón 40).


#### Añadido 2026-12-03 (34.ª pasada) — plano de la propina: LATAM es la única región cuyo deber crea una institución

**Brasil — y es el caso más interesante del plano, porque la ley no produce un documento sino un
órgano.** La **Lei 13.419/2017** modificó el **art. 457 de la CLT** para regular el reparto entre
empleados del cargo añadido en bares, restaurantes, hoteles y similares. Los puntos medidos:

| Elemento | Contenido verificado |
|---|---|
| El 10 % | **Es costumbre, no es ley.** La norma **no fija** el porcentaje, y el pago sigue siendo **opcional** para el cliente, que puede pedir que se retire de la cuenta |
| Retención del empleador | Sólo para cubrir cargas sociales y laborales: **hasta el 20 % en Simples Nacional** y **hasta el 33 % en los demás regímenes**, mediante convenio colectivo |
| Quién reparte y cómo | Lo fija el **convenio colectivo**. ⚠️ Las fuentes discrepan sobre si alcanza sólo a salón o a **todo** el personal del establecimiento |
| **Empresas con más de 60 empleados** | **Obligación de constituir una comisión** que fiscalice y supervise la recaudación y el reparto |
| Fiscalidad | Se informa de una transición del modelo tributario entre **2026 y 2032** por la reforma fiscal, sin alterar el carácter opcional del pago |

**Por qué importa:** el deber brasileño es el único de las cuatro regiones que **crea un órgano
permanente con función de fiscalización** a partir de un umbral de plantilla. Un órgano necesita
**acta, trazabilidad y serie histórica** — es decir, software de expediente, no una calculadora. Y
el único MIT vivo del plano, **`yourlabpt/pwa_gorjetas`** (1078 B, `563265d09615`, commit
2026-11-29), es precisamente el que habla el vocabulario de esta ley. **Es la mejor coincidencia
entre norma y repositorio de todo el plano, en cualquier región.**

**México — prohibición sin reparto legal impuesto.** La propina es **voluntaria y pertenece al
trabajador**; los **arts. 344 a 350 de la Ley Federal del Trabajo** siguen **sin cambios**, y
⚠️ **no hay ninguna «ley de propinas» publicada en el DOF** (verificado como situación a octubre de
2026): si se juntan, **el reparto lo acuerdan los propios trabajadores**. **Profeco**, en comunicado
del **2026-05-10**, advirtió que algunos comercios siguen añadiendo cargos automáticos por servicio o
sugiriendo montos obligatorios, contra la Ley Federal de Protección al Consumidor. ⚠️ Las multas que
circulan en prensa —**desde unos 300 pesos hasta más de 3 millones**, según el supuesto— son **cifras
periodísticas, no leídas en fuente oficial**: usarlas para dimensionar riesgo, nunca para cuantificar
una exposición concreta.

**Argentina — no hay norma.** Ni nacional ni local obliga al cliente a dejar un porcentaje, y la
propina **no integra el precio del servicio**. ⚠️ **Sobre propinas digitales (tarjeta, QR) no
encontré normativa específica para 2026: es hueco declarado de cobertura, no ausencia comprobada.**

**Huecos declarados de la región, para que la próxima pasada los tome:** **Chile, Colombia, Perú y
Uruguay no se buscaron** en este plano. **Suministro abierto medido en LATAM:** los repositorios en
castellano existen y son reales —`juanjoseaguilarte/propinas`, `ivanaguirre171017-prog/tippool` (1350
archivos), `JuancaVD20/propinas`, `LucaGutierrez/Gutip`, `alalvarez-arch/BahiaCash`— y **ninguno
tiene licencia en la raíz**, lo que los vuelve inembarcables pese a ser el cuerpo de código más
numeroso del plano en cualquier idioma. **LATAM tiene el código y no tiene las licencias; EE. UU.
tiene el campo y no tiene quien lo rellene.**

#### Añadido 2026-12-03 (pasada 35) — plano del viajero fallecido: la región donde el cuello de botella es la APOSTILLA

**La cifra que ordena la región: 4 de 4.** La **apostilla** aparece como requisito en **Perú,
Argentina, Colombia y México** a la vez — es el único requisito común a los cuatro— **tiene plazo
propio** y **se tramita en el país donde se emitió el documento**, es decir lejos de la familia.
**Todo calendario de repatriación que no modele la apostilla como paso con plazo independiente
subestima el total.** Es el hallazgo operativo más accionable de la región.

| País | Documentos medidos | ⚠️ |
|---|---|---|
| **Perú** | acta o certificado de defunción **apostillado**, constancia de **embalsamamiento**, certificado de **ausencia de enfermedad contagiosa** — **todos apostillados o legalizados**; **certificado de autopsia si la muerte fue violenta**. Cenizas: acta consular + constancia de cremación apostillada | página consular con fecha de actualización **2026-10-21**: la fuente más reciente de la región |
| **México** | **permiso de exportación**, certificado de defunción mexicano, certificado de **embalsamamiento**, certificado de **ausencia de infección**; visado consular de documentos **gratuito**; para mexicanos es **obligatorio** tramitar el acta de defunción mexicana vía consulado | el trámite toma **hasta 2 días hábiles**: la guía consular pide **no comprar vuelos** hasta recuperar la documentación original. **La página consular citada tiene ~800 días**: reverificar |
| **Argentina** | ⚠️ **el consulado NO otorga permisos de repatriación**: el trámite va **directo con la funeraria**; documentación extranjera **apostillada** | invierte el supuesto por defecto del producto: **no hay acto consular que esperar** |
| **Colombia** | certificado de defunción **apostillado**, certificado de embalsamamiento, **permiso de traslado internacional**, coordinación con funeraria en destino | fuente de agregador, no gubernamental |
| **Guatemala** | existe **asistencia económica consular** para repatriación en casos de vulnerabilidad | fuente de ONG estadounidense citada |

**Oportunidad, y es la más cercana del plano en cualquier región:** el corredor **EE. UU. →
México/Guatemala/Honduras/El Salvador** combina (a) el mayor volumen, (b) el extremo de EE. UU. que
**borra el país de destino** en el byte 3535, y (c) **el requisito común de apostilla con plazo
propio**. Un **planificador de expediente con calendario de apostilla por país** es construible hoy
con piezas **MIT y CC0** (Recetas 109 y 110) y **no tiene competencia abierta ni propietaria
verificable**: el único producto del plano, `rickjeffsolutions/repatria-desk`, es **propietario,
0★, y sus badges de «52 países / 31 aerolíneas» apuntan a un host `.internal` no resoluble**.

**LATAM adelantada a su narrativa, séptima pasada consecutiva de travel:** la página consular
peruana **actualizada el 2026-10-21** es, de todas las fuentes de las cuatro regiones de este plano,
**la más reciente y la más explícita sobre el conjunto documental completo** — por delante de las
páginas estadounidenses y europeas consultadas. **La región no va por detrás en esta materia: va
por delante en precisión documental publicada.**

⚠️ **Huecos declarados, no ausencias:** **Brasil, Chile y Uruguay no fueron buscados** en este
plano; de Argentina y Colombia sólo se obtuvieron páginas consulares y de agregador, **sin norma
nacional citada**. **Oferta de software en la región: CERO repositorios.**

**Contexto AI de la región:** un informe de mercado proyecta la IA en turismo en LATAM de
**~USD 93,7 M (2024) a ~USD 372,6 M (2029)**, **25,9 % CAGR**; un estudio patrocinado por
Booking.com sitúa a LATAM **primera del mundo en familiaridad con la IA** (**89 %**). Perú integró
un asistente de viaje con IA en **Peru.travel** (MINCETUR/PROMPERÚ), en vivo desde el **2026-04-07**.
⚠️ Informe de mercado de proveedor y estudio patrocinado: citar con la fuente a la vista.

#### Añadido 2026-12-03 (pasada 36) — el plano de la sustracción internacional de menores

**OCTAVA PASADA CONSECUTIVA DE TRAVEL EN QUE LATAM VA POR DELANTE DE SU NARRATIVA, y esta vez el
hecho tiene dos días: Argentina metió un procedimiento de restitución en una ley de alianza
estratégica.**

| País | Dato medido y fechado | Consecuencia comercial |
|---|---|---|
| **Argentina** | Aplica el Convenio de 1980 **desde 1991** y además la **Convención Interamericana de Montevideo de 1989** (CIDIP-IV), y **nunca tuvo procedimiento propio** para cumplirlos | El vacío procedimental es el producto |
| **Argentina — Autoridad Central** | **Dirección de Asistencia Jurídica Internacional**, Ministerio de Relaciones Exteriores. **Asesora y gestiona; no decide**: la restitución la resuelve un juez | El sistema tiene **dos actores** con roles distintos: modelarlos separados |
| **Argentina — ★ hecho de hace dos días** | Proyecto enviado al **Senado el 1 de diciembre de 2026 por la noche**, dentro de un paquete de **2 086 páginas** llamado «**Ley de Fortalecimiento de la Alianza Estratégica República Argentina-Estados Unidos**». Crea un procedimiento propio y **obliga a la Autoridad Central** a asesorar al progenitor en la preparación de la documentación, **pedir medidas urgentes en el otro país** y **conseguir abogado sin costo** cuando haga falta | ⚠️ **NO ESTÁ APROBADO.** Pero la dirección es inequívoca y **el deber recae sobre la Autoridad Central**, es decir: por primera vez en el plano **el obligado es el organismo que podría operar un sistema** |
| **Argentina — por qué dentro de esa ley** | Argentina está en la lista de **incumplidores de 2026** del Departamento de Estado de EE. UU. | El proyecto es legible como respuesta a la designación: **la lista de incumplimiento ya está produciendo legislación** |
| **Argentina — jurisprudencia 2026** | Fallo de **septiembre de 2026** que ordenó una restitución a **Texas** y sostuvo que la restitución «es un mecanismo de cooperación que no se ve afectado por el estatus administrativo-migratorio de sus progenitores» | Regla de negocio: el estatus migratorio **no** es excepción |
| **Argentina — límite** | Si el traslado fue **a otra provincia**, no aplica el Convenio: no hay Autoridad Central ni restitución internacional | Un producto debe distinguir traslado **interno** de **internacional** antes de abrir expediente |
| **Brasil** | ⚠️ **LA IDENTIDAD DE LA AUTORIDAD CENTRAL NO ES ESTABLECIBLE DESDE FUENTES SECUNDARIAS: cuatro fuentes dan cuatro órganos** — **SEDH** (página de país del Departamento de Estado, fechada ~8 años atrás), **MDHC** (atribuida la función del art. 6), **ACAF** en el Ministerio de Justicia y Seguridad Pública, y **CNJ** | **Éste es el dato que bloquea el «resolvedor de corredor»** y la razón por la que el primer entregable es un **directorio fechado y versionado** (Receta 111) |
| **Brasil — ★ el número que vende** | El informe de EE. UU. de 2026 señala que la Autoridad Central brasileña **demoró el trámite de algunos casos**; y en **agosto de 2025 el Supremo Tribunal Federal** instó al **CNJ** a acelerar los procedimientos del Convenio, con el objetivo de una decisión final **en menos de un año** | **El propio tribunal supremo fijó una meta ~8,7 veces más larga que el plazo del tratado** (365 días frente a 42). Es la brecha más citable del plano entero |
| **Chile** | Único activo de código de la región: https://github.com/familiainternacional/Familiainternacional (MIT, 1 078 B `dd2f6455c7e6`, 421 archivos, 2026-09-24), sitio Next.js de un estudio «especializado en Derecho Internacional de Familia» | Es **captación de clientes**, no herramienta de caso. Señal de demanda, no de oferta |
| **Designados incumplidores (2026)** | **Argentina, Brasil, Ecuador, Honduras y Perú** — **cinco de los catorce** | La concentración regulatoria del plano está en LATAM |
| **Tasa de restitución** | Estados de LATAM: **30 %**, frente al **39 %** global (HCCH, solicitudes de 2021) | La región con más designaciones **también** tiene la tasa medida más baja |

**Y hay un caso del corredor US-Brasil construido a mano, que es la prueba de demanda:**
`jamintrinidad92-stack/trinidad-litigation`
(https://github.com/jamintrinidad92-stack/trinidad-litigation, **sin licencia**, 178 archivos,
2026-08-09) es el expediente de **una familia nombrada** — «*Florida divorce · Brazilian family
court · Hague C…*» — con el hito `CP-004 (Federal Hague Return)` marcado
**`CLOSED. Petition dismissed on merits; dismissal affirmed unanimously`**. Una familia perdió su
petición de restitución en el corredor exacto donde la Autoridad Central no es identificable y el
tribunal supremo fijó una meta de un año.

⚠️ **Huecos declarados, no «poca actividad»:** no resolví las Autoridades Centrales de **México,
Ecuador, Honduras ni Perú** (sólo su presencia en la lista de incumplidores), **no leí el texto del
proyecto argentino** (sólo notas de prensa, la principal del 2 de diciembre de 2026), y
**no verifiqué el fallo del STF en fuente primaria**. **Oferta de repositorios de caso en LATAM:
cero** — el único repo es un sitio de estudio jurídico.


#### Añadido 2026-12-03 (pasada 37) — plano del teleférico: ★ LATAM lidera el DESPLIEGUE mundial, y Europa está normalizando en 2026 lo que la región opera desde 2004

**Séptima pasada consecutiva en la que LATAM está por delante de su propia narrativa, y esta vez con
el margen más amplio registrado: el cable como transporte masivo urbano es una tecnología
latinoamericana.** No es turismo de montaña: es tránsito cotidiano integrado al billete.

| Sistema | Ciudad | Dato medido | Cautela |
|---|---|---|---|
| **Mi Teleférico** | La Paz–El Alto (Bolivia) | inaugurado **2014**; ≈**10 líneas**, **36 estaciones**, ≈**31,6 km**; descrito como **la red urbana por cable más extensa del mundo** | cifras de aforo divergentes entre fuentes (desde «más de 2 millones servidos» hasta «capacidad diaria de 300.000») |
| **Metrocable** | Medellín (Colombia) | **línea K abierta en 2004**; **la primera ciudad del mundo que operó cable como transporte a tiempo completo**; integrado al metro con tarjeta Cívica y transbordo en ventana de 90 min | ⚠️ **el número de líneas está en disputa entre fuentes (4, 5 y 6)**: **no citar un número** |
| **Cablebús** | Ciudad de México | ≈**60.000 pasajeros/día** ≈ **22 millones/año** (fuente de febrero de 2026) | **fuente única**, no auditada |
| **TransMiCable San Cristóbal** | Bogotá (Colombia) | operador adjudicado en **septiembre de 2026** (Promesa de Sociedad Futura Mi Cable San Cristóbal, ≈**10 años y 4 meses**, ≈**390.000 millones COP**); **94 %** de avance a mediados de septiembre; **148 cabinas** (144 en servicio + 4 de reserva); primeras cabinas circulando en pruebas en junio de 2026 | ⚠️ **NO ESTÁ ABIERTO**: meta **finales de diciembre de 2026 / enero de 2027**, y **no se encontró confirmación de certificación** |
| **Metrocable** | Caracas (Venezuela) | sistema existente | no medido en esta pasada |

**★★★ LA OPORTUNIDAD MÁS INMEDIATA DEL PLANO EN CUALQUIER REGIÓN, Y ESTÁ A SEMANAS: Bogotá abre una
línea de cable en diciembre de 2026 y no se localizó un GTFS publicado para ninguno de los cuatro
sistemas de la región.** Un viajero que planifique con cualquier app de tránsito no ve la línea. Y
todas las piezas para resolverlo son abiertas, permisivas y existen hoy — **3 de los 8 tipos de ruta
de GTFS son de cable** (`CableCar = 5`, `Gondola = 6`, `Funicular = 7`, verificado en código fuente).
Ver **Receta 114**, que es la receta con el camino más corto a producción de todo el plano.

**★ Y el argumento de posicionamiento que la región se ha ganado con 22 años de operación:** la
petición de normalización de la Comisión Europea a CEN (2023) incluye el **«transporte urbano por
cable»** y el **«teleférico combinado con ferrocarril»** entre los **tipos de instalación más nuevos**
a cubrir, con borradores de revisión de EN 1908 fechados en **2026**. **Europa está escribiendo en
2026 la norma de lo que Medellín opera desde 2004.** La experiencia operativa acumulada está en
LATAM; la norma que la describirá se está redactando en EMEA. Para un estudio con presencia en ambas,
ése es un arbitraje real y defendible: **llevar operación latinoamericana a la mesa de normalización
europea**, no al revés.

⚠️ **Huecos declarados de esta región, para que no se lean como cobertura:**
- **No se buscó la regulación de teleféricos de ningún país de LATAM.** Ni Colombia, ni Bolivia, ni
  México, ni Brasil, ni Chile. **No hay un solo dato regulatorio latinoamericano en esta pasada** y
  eso es una laguna de búsqueda, no una ausencia de norma. Una pasada futura debe leer los regímenes
  de los operadores metropolitanos (Metro de Medellín, Mi Teleférico, STE/CDMX, TransMilenio).
- **Oferta de software del plano en LATAM: cero repositorios**, y `teleferico operacion` devuelve
  **0** en todo GitHub. La región que más opera cable **no ha publicado código de cable**.
- **No se verificó si alguno de los cuatro sistemas publica GTFS.** La afirmación honesta es «no se
  localizó un feed», no «no existe». **Comprobarlo antes de proponerlo a cliente.**

**Contexto general de la región (no específico del plano):** MINCETUR y PROMPERÚ integraron un
asistente conversacional de IA en la plataforma oficial **Peru.travel**, descrito por el gobierno
peruano como el primer asistente oficial de viajes conversacional de Sudamérica integrado en una
plataforma nacional de turismo; Chile añadió asistente con IA y geolocalización a su Travel App;
**Rappi** empuja viajes con fidelización y personalización. Un estudio patrocinado por Booking.com
sitúa a LATAM **primera del mundo en familiaridad con la IA (89 %)**. Estimaciones de mercado de IA
en turismo latinoamericano: ≈**93,7 M USD (2024)** → ≈**372,6 M USD (2029)**, CAGR **25,9 %**.
⚠️ **Informe de vendor y encuesta patrocinada: tratar como orden de magnitud.** **No se encontró
regulación de IA específica de la región** — hueco declarado, igual que en pasadas anteriores.

#### Añadido 2026-12-04 (pasada 38) — el cupo de peregrinación asignado por el Estado

**LATAM es, en este plano, el hueco mejor definido que ha producido este KB — y conviene decir por
qué es un hueco ESTRUCTURAL y no una falta de búsqueda.**

**Lo medido, y es poco pero es preciso:**
- **No existe esquema nacional de Hajj en ningún país latinoamericano** localizado en esta pasada.
  No se encontró cupo asignado a Brasil, Argentina, México ni ningún otro país de la región, ni
  ministerio, comité o fundación estatal que reparta plazas.
- **La región se atiende desde FUERA, y agrupada con Norteamérica.** El operador localizado
  (`hajjlatinos.com`, «Hajj Para Latinos») comercializa un paquete con cobertura conjunta de
  **«USA y América Latina»**. Es oferta comercial privada, **no información oficial de cupo**.
- **Cero repos de origen latinoamericano en todo el plano.** El censo de suministro (ver
  `repos/foundations.md`) no devolvió ni un repositorio del plano con autoría o localización
  latinoamericana. El largo plazo del plano es indonesio, bengalí, árabe y francófono.
- Contexto regional recogido en español: el cierre de la temporada 2026 con **más de 1,7 millones**
  de peregrinos se reportó en prensa en español (Prensa Latina, Bernama ES), es decir **el plano SÍ
  tiene cobertura informativa en la región, pero no tiene infraestructura en la región.**

**La causa es demográfica y es la propia clave de asignación de la OIC: ~1 peregrino por cada 1.000
musulmanes.** Con poblaciones musulmanas de orden de cientos de miles en Brasil y Argentina —frente a
las decenas o cientos de millones de Indonesia, Pakistán, India y Bangladesh— **el cupo
latinoamericano es aritméticamente marginal, y por eso ningún Estado de la región monta un sistema de
reparto: no hay nada que racionar.** Ésta es la explicación honesta, y es más útil para una propuesta
que un «no encontramos nada».

**Consecuencia operativa para Globant, y es una posición distinta a la de las otras tres regiones:**
en LATAM **no hay cupo que optimizar ni lista de espera que ordenar**. Lo que hay es **peregrino
latinoamericano atendido por operador estadounidense**, es decir, un problema de **gestión de grupo
multinacional y multilingüe** (español/portugués contra un portal saudí en árabe e inglés), no de
asignación. Si un cliente latinoamericano pide este plano, **el entregable es el mismo que en
Norteamérica** (trazabilidad de grupo y validación previa del expediente), no un motor de cuota.

⚠️ **HUECOS DECLARADOS DE LATAM, EXPLÍCITOS, porque esta sección es corta y el silencio se
confundiría con cobertura:**
- **No se consultó a ninguna federación islámica de la región** — ni la Federação das Associações
  Muçulmanas do Brasil (FAMBRAS), ni el Centro Islámico de la República Argentina (CIRA), ni sus
  equivalentes en Chile, Colombia, Venezuela o Panamá. **Son exactamente las entidades que
  gestionarían el cupo si existiera, y no se buscaron.**
- No se buscó en portugués más allá de un resultado incidental; **el sondeo en portugués de este
  plano NO se hizo** y Brasil es el país con mayor población musulmana de la región.
- No se verificó si Arabia Saudí publica reparto por país (que resolvería la pregunta de una vez).
- **La afirmación defendible es «no se localizó esquema nacional latinoamericano de Hajj», NO «no
  existe».** Es la advertencia metodológica que esta KB ya se impuso: todo «no existe» de este
  archivo es en rigor un «no descubrible en los idiomas que se buscaron».

#### Añadido 2026-12-04 (pasada 39) — el traslado del paciente vivo: EL HUECO ES NORMATIVO Y NO SE PUDO CERRAR, Y SE DICE ASÍ

**Resultado honesto por delante: ésta es la región peor servida por esta pasada, y no por falta de
búsqueda.** Se buscó en español (`traslado sanitario aéreo`, `ambulancia aérea`, `regulación América
Latina`, `ANAC`, `ANVISA`) y lo único que apareció fue **adyacente, antiguo o irrelevante al plano**:

- **Argentina:** la **Resolución ANAC 739/2026** reemplazó el régimen de 2023 (deroga la 522/2023) y
  fija exigencias de personal, equipamiento y ambulancias **según categoría de aeródromo**, con
  publicación en Boletín Oficial el **2026-09-25** y **60 días corridos** de adecuación, es decir
  hasta el **2026-11-24**, plazo **ya vencido**. ⚠️ **Fechas de prensa jurídica, NO del Boletín.**
  ★ **Y LA DISTINCIÓN QUE HAY QUE RESPETAR: es regulación de SERVICIOS MÉDICOS AEROPORTUARIOS, NO de
  transporte sanitario aéreo. NO la vendas como marco de ambulancia aérea: no lo es.**
- **México:** el Reglamento de la Ley de Aviación Civil **define** la ambulancia aérea nacional e
  internacional como **servicio no regular** que debe realizarse con aeronaves con servicios médicos
  a bordo. **Es una definición, es antigua, y no es un régimen operativo moderno.**
- **Brasil:** **no se localizó ninguna norma de ANVISA sobre transporte sanitario aéreo.** Lo único
  recuperado es una nota de agenda institucional de la agencia para 2026 (reducir colas de análisis),
  **sin relación con el plano.**

**Oferta abierta regional: CERO, y no se encontró ni un repo latinoamericano del plano.**
`ambulancia aérea` → 0 en esta KB y sin hallazgos de código; `patient transport` → 0.

**Dónde está la única apertura real, y es la pieza clínica, no la aeronáutica:**
[`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) (**MPL-2.0**, 2.010★, push
2026-12-04) tiene implantación real en el sur global y es el sistema de registro plausible del
expediente. **Pero su licencia es copyleft débil por fichero (modo 45.º): lo que se modifique, se
publica. Presupuéstalo desde la propuesta, no al final.**

**HUECOS LATAM DECLARADOS, EXPLÍCITAMENTE, PORQUE UN HUECO INFORMADO ES INFORMACIÓN Y EL SILENCIO
PARECE COBERTURA:** no se leyó **ningún** texto legal primario de **ningún** país; **Chile, Colombia,
Perú, Uruguay, Paraguay, Ecuador, Bolivia, Venezuela, Centroamérica y el Caribe NO ALCANZADOS**; no se
localizó el régimen de habilitación de operadores de ambulancia aérea de **ninguna** jurisdicción
latinoamericana; y **no se midió si existe deber alguno de transparencia de costes de traslado**.
**LECTURA OBLIGADA DE LA PRÓXIMA PASADA QUE TOQUE ESTE PLANO: el régimen brasileño (ANVISA + ANAC
brasileña) y el chileno, que son las dos economías con sistema de salud privado grande y ninguna
cobertura aquí.**


#### Añadido 2026-12-05 (pasada 40) — el turismo médico electivo: ★ EL DESTINO NATURAL DEL MAYOR MERCADO DE ORIGEN, Y CERO CÓDIGO CON LICENCIA. EL HUECO SE MIDE Y SE DICE

**El hecho que ordena la región, y es favorable:** LATAM es el destino de proximidad del mayor mercado
de origen del mundo (EE.UU.), con la barrera de entrada más baja del plano — **nacionales de EE.UU. y
Canadá no necesitan visado para tratamiento en México, Colombia, Costa Rica, Panamá ni Brasil**
(fuente secundaria). México lidera, con **Los Algodones** citado en **más de 1 millón de
visitantes/año**, en buena parte estadounidenses sin seguro suficiente ⚠️ **(prensa sectorial, sin
recuento oficial)**.

**Y AQUÍ ESTÁ EL HUECO, MEDIDO, NO SUPUESTO.** Censo de código de interoperabilidad clínica en los
idiomas de la región, con estrellas y licencia:

| consulta | repos | el mejor resultado |
|---|---|---|
| `historia clinica electronica FHIR` | **8** | `DiegoTorresUSA/Python_FHIR_MS` — **0 ★, SIN LICENCIA** |
| `HL7 FHIR Brasil` | **2** | `HL7-BR/br.org.hl7.fhir.signature` — **1 ★, SIN LICENCIA** |
| `expediente clinico electronico NOM-024` | **1** | `Bolito10/ExpedienteFEMECI` — **0 ★, SIN LICENCIA** |
| `RNDS Brasil saude FHIR` | **0** | — |
| `CONECTATHON LATAM FHIR` | **0** | — |

★ **No hay UN SOLO repositorio de interoperabilidad clínica en español o portugués con licencia y con
tracción.** Y el dato más elocuente: **la guía IPS de Brasil existe en GitHub como
`bfleao/https-github.com-HL7-BR-br.org.hl7.fhir.ips` — 0 estrellas, sin licencia, y con el NOMBRE DEL
REPOSITORIO siendo una URL pegada en el campo equivocado.** La organización **HL7-BR** existe y
trabaja; **el resultado publicado no es utilizable por un tercero.**

**CONSECUENCIA, Y ES LO CONTRARIO DE LAS DOS ÚLTIMAS PASADAS DE retail:** retail-24 y retail-25
encontraron que **LATAM sostenía motores MIT que las regiones con más deberes no tenían**. **En este
plano la región NO tiene la pieza.** Es la región con el mejor encaje comercial del plano y la peor
oferta abierta. **Se dice así, sin convertir el hueco en oportunidad retórica.**

**Normativa:** ninguno de los resultados devolvió cambio normativo de 2026 sobre pacientes extranjeros
en México, Colombia, Costa Rica o Brasil. Se nombran los reguladores sin describirles obligación:
**COFEPRIS** (México), ministerio de salud de Colombia, **CCSS** y ministerio de Costa Rica,
**ANVISA** (Brasil). **No hay régimen de facilitador equivalente al coreano en ninguno de los cinco, y
no afirmo que no exista: afirmo que mis consultas no lo devolvieron.**
Acreditación JCI, **recuentos INCONSISTENTES entre fuentes y por eso no se usan como dato**: ~9 México,
5–6 Colombia, 4–6 Brasil, 2 Panamá, 2 Costa Rica. Un informe de mercado regional señala que **la
desigualdad de regulación y acreditación entre países es el freno del crecimiento de la región** — lo
que coincide con lo que mide el censo de código.

**Oportunidad, y es la más grande de las cuatro regiones precisamente por el hueco:** **el adaptador y
el perfil IPS regional**. Las piezas son **CC0 y Apache-2.0** y están disponibles
([`HL7/fhir-ips`](https://github.com/HL7/fhir-ips), [`hapifhir/hapi-fhir`](https://github.com/hapifhir/hapi-fhir),
[`synthetichealth/synthea`](https://github.com/synthetichealth/synthea)); **lo que no existe es el
perfil de la región ni el canal.** Un estudio que publique un perfil IPS LATAM usable —con licencia,
con pruebas y con datos sintéticos— **ocupa un hueco que hoy está literalmente vacío**, y lo hace del
lado DESTINO del flujo más grande del mundo.

**HUECOS DECLARADOS:** no alcancé Argentina, Chile, Perú, Uruguay, Paraguay, Ecuador, Bolivia,
Venezuela, Centroamérica ni el Caribe. **No se corrió ninguna consulta de normativa primaria en
portugués.**

#### Añadido 2026-12-05 (pasada 41) — LATAM · el cupo de visitante: ★ EL RÉGIMEN DE CUPO MÁS RICO DEL MUNDO, EL REGULADOR DE AI MÁS AVANZADO DE LA REGIÓN, Y CERO CÓDIGO. ES LA MEJOR OPORTUNIDAD DEL PLANO

**Esta es la región que mejor corrige el hueco que las pasadas 38, 39 y 40 señalaron, y el motivo es que
aquí coinciden tres cosas que no coinciden en ninguna otra parte: el cupo más tensionado del planeta, un
Estado que acaba de REESCRIBIR cómo lo vende, y una ley de AI con reglamento ya publicado.**

**La norma, con fecha y con lo que está en conflicto marcado:**
- **Machu Picchu.** Tope diario **5.600 en temporada alta** y **4.500 en temporada baja**; **Red de
  Caminos Inca 750/día**. Temporada alta: **19 de junio a 2 de noviembre**, más **1 de enero** y **30–31 de
  diciembre**. ⇒ **Hoy, 5 de diciembre, rige el tope de 4.500.**
- **Sistema nuevo:** venta directa en la plataforma **Tu Boleto** desde el **2026-09-22** como **piloto de
  30 días**, con **15 minutos para pagar** y **billete emitido A NOMBRE DEL COMPRADOR**. El Ministerio de
  Cultura precisa que **cambia CÓMO se vende, no CUÁNTOS entran.**
- **Se eliminó el modelo de reserva anticipada** y se liberaron **más de 90.000 entradas** para el resto
  de 2026. ⚠️ **FUENTE ÚNICA: las resoluciones ministeriales N° 333-2026-MC y 334-2026-MC las da un solo
  medio y NO pude confirmarlas en fuente oficial. No se cita como hecho establecido.**
- **1.000 entradas/día** se venden en persona en la oficina de **Machu Picchu Pueblo**.
- **Estudio técnico de capacidad PENDIENTE**, anunciado para fijar un límite nuevo en 2026 y **sin
  resultado publicado**. ⇒ **El parámetro central del plano está, hoy, abierto.**
- **AI:** ★ **Perú es el regulador de AI más avanzado de la región** — ley de 2023 con **reglamento de
  septiembre de 2025** y **niveles de riesgo al estilo de la Ley de AI de la UE** — y el Estado afirma
  haber lanzado **el primer asistente de viaje conversacional oficial de Sudamérica** en su plataforma
  nacional de turismo.
- **Brasil:** Embratur introdujo formación en AI en **marzo de 2026** y el país aprobó su **Programa de
  Innovación y Competitividad Turística en abril de 2026**; **sin norma de AI específica de turismo**.
  **México:** estrategia turística de **junio de 2026** con datos y tecnología entre cinco prioridades y
  modelos de destino inteligente; **sin norma de AI de turismo**.

**La oferta, medida y en cero:** `boleto Machu Picchu` **1 / 0**; **`Machu Picchu` 191 repos y CERO con
≥10 ★**; `Inca Trail` **11 / 0**; `Galapagos permit` **0**; `Torres del Paine reserva` **0**;
`Iguazu reserva` **0**; `reserva parque nacional` **4 / 0**; `capacidad de carga turistica` **0**;
`aforo turistico` **1 / 0**. ★ **Corrí las consultas EN ESPAÑOL antes de declarar la región vacía, que es
la regla que retail-27 estableció: los ceros de LATAM son CEROS INFORMADOS, no silencio.** ⚠️ **No corrí
portugués para normativa primaria brasileña: hueco declarado, heredado de la pasada 40.**

★★★ **EL HALLAZGO DE LA REGIÓN, Y ES EL MÁS VENDIBLE DEL PLANO: el sitio con el cupo más disputado del
mundo acaba de poner en producción un sistema con reglas de negocio DURAS —nominatividad, ventana de pago
de 15 minutos, tope por circuito y hora, venta presencial reservada— y el mercado abierto tiene UN repo
sobre su billete y NINGUNO con tracción.** Y a diferencia de NA, **aquí el Estado no está retirando el
régimen: está reconstruyendo el CANAL** (piloto de 30 días, estudio de capacidad abierto). ⇒ **Un canal
recién estrenado, con piloto, es exactamente el momento en que un cliente estatal compra.**
🔴 **Y la 114 lo explica sin contradicción: Perú eliminó LA RESERVA ANTICIPADA (una ventana) y conservó LA
ENTRADA NOMINATIVA CON CIRCUITO Y HORA (la unidad nominada). Misma distinción que explicó Yosemite, en el
hemisferio opuesto y con el signo político contrario.**

**Oportunidad LATAM:** (1) **el asignador auditable para un Estado que YA regula AI por niveles de
riesgo** — Perú es el único sitio del mundo donde el dueño del cupo y el regulador de AI son el mismo
Estado, y eso hace que el expediente de explicabilidad sea requisito y argumento a la vez; (2)
**antirreventa sobre el billete nominativo**, que es la regla que Tu Boleto acaba de introducir; (3)
**el estudio de capacidad pendiente**: quien construya el modelo de aforo entra antes de que el parámetro
se fije; (4) Galápagos, Torres del Paine, Iguazú: **cupo soberano, cero código, cero repos**;
(5) **unidad de facturación: sitio × circuito × franja horaria × temporada**, porque así está definido el
tope en la resolución peruana.


#### Añadido 2026-12-06 (pasada 42) — LATAM · el objeto perdido en custodia: ⚠️ LA MAYOR DISPERSIÓN DE PLAZOS DEL MUNDO —6× DENTRO DE UN SOLO PAÍS— Y EL HUECO SE MIDE Y SE DICE

**El hecho que ordena la región: el plazo no sólo lo fija la instalación, sino que VARÍA 6× ENTRE
TERMINALES DEL MISMO PAÍS.** Medido, fuente nombrada en cada celda (**ninguna es lectura primaria**):

- **Brasil, cuatro aeropuertos y una aerolínea, cinco plazos distintos:** **Confins 30 días** y luego al
  **Juizado Especial de Pedro Leopoldo** (¡los documentos a **Correios** por 60 días más!);
  **Guarulhos 60 días** y luego **donación al fondo social municipal**; **Brasília 90 días**;
  **Viracopos hasta 6 meses**; **Azul 30 días** en el aeropuerto del hallazgo **+ 60 días** en su
  depósito de Viracopos. **Y la ANAC atribuye los objetos olvidados DENTRO de la aeronave a la compañía,
  no al aeropuerto** — así que el mismo vuelo tiene dos custodios según el objeto quedara en el asiento
  o en el vestíbulo.
- **México (AICM):** **15 días hábiles** según una nota de **octubre de 2026**, que además precisa que
  Objetos Perdidos sólo resguarda lo hallado en dependencias terrestres y vehículos autorizados; una nota
  de 2023 decía **15 días naturales** y otra fuente **90 días** antes de la donación. Lo dejado en el
  avión va al mostrador de la aerolínea.
- **Perú (Jorge Chávez):** **30 días** y donación según varias notas; **60 días hábiles** y entrega a la
  **Sociedad de Beneficencia del Callao** según El Comercio.

⚠️ **CONFLICTOS REGISTRADOS Y NO PROMEDIADOS: Perú 30 vs 60 días hábiles; México 15 hábiles vs 15
naturales vs 90.** ⛔ **Y un hueco informado, no silencio: NO localicé el texto de los arts. 1.233–1.237
del Código Civil brasileño, así que todo plazo brasileño de esta celda es de prensa y de los propios
aeropuertos, no de la norma.**

**Oferta abierta de la región: CERO del lado del deber, y el ruido es instructivo.** `"objetos perdidos"`
**453 repos con un TECHO DE 3 ESTRELLAS** — el top 10 son apps de clase y de ciudad
(`mmassetti/perdidosbahia` para Bahía Blanca, `fmoorenoo/perdidasLanzarote` «proyecto de clase»,
`nkmelndz/objetos-perdidos-epis` de una escuela de ingeniería, `eduardodev001-ctrl/app-achei`). ★★
**Y esto importa como corrección de instrumento: la regla de la pasada 27 —consultar el idioma de la
región— se corrió y NO produjo un contraejemplo esta vez.** En retail-28 la primera consulta en español
reveló `Facilo-es/labelfill` y refutó una conclusión inglesa. Aquí el español devolvió **la misma especie
que el inglés**, con techo más bajo todavía. ⇒ 🔴 **La regla sigue siendo obligatoria, pero lo que
garantiza es una MEDICIÓN, no un hallazgo. Correrla y no encontrar nada es un resultado que hay que
escribir — es lo que separa un hueco medido de un hueco supuesto.**

**La oportunidad, y es la de mayor valor por unidad de esfuerzo del plano:** **la dispersión ES el
producto.** Un grupo aeroportuario brasileño con cuatro terminales a 30/60/90/180 días, dos custodios por
vuelo y **cuatro sumideros distintos** (juzgado, fondo social municipal, donación, depósito de aerolínea)
no tiene ningún sistema que modele eso — y el **enum de sumidero de la Receta 132 salió de medir
precisamente esta región.** **Contexto:** se proyecta que el mercado de AI en turismo de América Latina
pase de **~93,7 M USD (2024)** a **~372,6 M USD (2029)**, con un CAGR citado del **25,9 %**; un estudio
patrocinado por Booking.com sitúa a la región **primera del mundo en familiaridad con la AI (89 %)**;
**Perú** integró un asistente conversacional oficial en Peru.travel vía MINCETUR y PROMPERÚ, y **Rappi**
está construyendo oferta de viaje regional. ⚠️ **Las cifras de mercado son de un solo informe y
patrocinadas en parte: úsese la dirección, nunca el punto.**


#### Añadido 2026-12-06 (pasada 43) — LATAM · la piscina de uso público: ⚠️ LA NORMA ACABA DE REESCRIBIRSE EN COLOMBIA (2026) Y EL VACÍO DE CÓDIGO ES TOTAL — MÁS UN CONFLICTO DE FUENTES QUE SE REGISTRA SIN PROMEDIAR

**Lo que hay (fuente nombrada, no lectura primaria):**

- **Colombia — ★★★ el disparador está VIVO:** la **Resolución 929 de 2026** del Ministerio de Salud y
  Protección Social adopta **criterios técnicos y de seguridad para piscinas**, con disposiciones de
  socorrismo. ⚠️ **Es de ESTE AÑO**, y uno de los documentos que encontré sobre la materia **seguía
  siendo borrador**, así que hay que leer el texto final antes de prometer nada. **Una norma recién
  publicada es el mejor momento comercial de un plano: todo operador del país tiene que reacreditarse.**
- **Chile — ⚠️ CONFLICTO DE FUENTES, REGISTRADO COMO CONFLICTO Y NO PROMEDIADO:** el **Decreto 209**
  del Ministerio de Salud es la norma base de piscinas de uso público y de uso restringido. **Una
  fuente dice que hoteles, moteles y establecimientos similares, en piscinas de uso restringido, pueden
  estar EXENTOS de personal de vigilancia y rescate; otra dice que se exige socorrista certificado
  durante todo el horario de funcionamiento, incluso en muchas de uso restringido.** ⛔ **NO SE CITA
  NINGUNA DE LAS DOS DESDE ESTA KB. Hay que leer el decreto.** ⇒ **Y el punto comercial no se pierde
  con el conflicto, sino que nace de él: la clasificación «uso público / uso restringido» es el
  parámetro que decide el coste de personal de un hotel chileno, y está en disputa entre dos fuentes
  secundarias. Eso ES el trabajo de parametrización.**
- **Y el resto de la región, declarado como hueco de investigación:** ⚠️ **no encontré régimen de
  piscina de uso público para Brasil, México ni Argentina** —ni por ANVISA, ni por COFEPRIS o las
  autoridades sanitarias estatales, ni por los ministerios provinciales—. **No afirmo que no exista:
  afirmo que este sondeo no lo encontró.** Es el mismo hueco informado que la pasada declaró en APAC
  fuera de Australia.

⛔ **El cero de oferta, medido en las dos lenguas de la región:** `piscina Colombia normativa` **0**,
`piscina normativa` **1**, `piscina socorrista` **1**, `piscina seguranca` **3** (portugués),
`Resolucion 929 piscinas` **1**. ⇒ **Nada del expediente, en ninguna de las dos lenguas.**

⚠️ **Y la advertencia que esta región se ha ganado en la flota: NO escribir una sección LATAM-sólo ni
tratar el vacío como oportunidad automática.** Aquí el vacío de código coexiste con **vacío de
investigación propia**: tengo una norma nueva (Colombia), un conflicto sin resolver (Chile) y tres
países sin medir. **La honestidad es el entregable: un estudio que llega a una cadena hotelera
regional diciendo «su parámetro de socorrista en Chile está en disputa entre dos lecturas y la norma
colombiana se reescribió este año» vale más que cualquier cifra de mercado.**

**Contexto de adopción, que sí está medido por terceros:** LATAM **lidera el mundo en familiaridad con
AI** (89 % declara conocerla y saber cómo funciona), el mercado regional de AI en turismo se proyecta
de **93,7 millones USD (2024) a 372,6 millones (2029)** —⚠️ **una sola casa, úsese la dirección, nunca
el punto**— y hay precedente de **sector público** construyendo asistentes de viaje (MINCETUR y
PROMPERÚ en `peru.travel`, y una app estatal chilena con asistente). ⇒ **El canal público existe en la
región y es el que regula las piscinas: la venta puede entrar por la autoridad sanitaria, no sólo por
el hotel.**


#### Añadido 2026-12-06 (pasada 44) — LATAM · la garantía de pago: ★★★ LA REGIÓN CON MÁS CÓDIGO DEL PLANO, Y LA PRIMERA VEZ EN 44 PASADAS QUE LATAM GANA ESTA COMPARACIÓN

**Lo que hay (fuente nombrada, no lectura primaria):** Brasil tiene el **padrón TISS** (*Troca de
Informação em Saúde Suplementar*) de la **ANS**, el regulador de la salud suplementar — **un estándar
nacional de intercambio de siniestros, publicado, versionado por fecha y de cumplimiento obligatorio**.
La **guia de solicitação/autorização** del TISS **es el artefacto de la garantía de pago** en el riel
brasileño.

- **Versionado real y medido en la propia página de la ANS:** *Componente Organizacional* en versiones
  **202601, 202607, 202609 y 202611** — **cuatro publicaciones en 2026.** No se pudo confirmar cuál es
  la vigente hoy.
- **Tipos de guía** del riel: **consulta, SP/SADT, resumo de internação, odontológico y honorários.**
- ⚠️ **Un dato de gobernanza que importa para planificar:** un acta del **COPISS** indica que una novedad
  publicada en la versión de **noviembre de 2025** sólo pasaría a valer **desde julio de 2026, por
  determinación de la Receita Federal.** ⇒ **En TISS, la fecha de publicación NO es la fecha de
  obligación, y quien la fija puede ser un organismo distinto del regulador sanitario.**
- **Monitoreo:** un oficio circular de marzo de 2026 fija una meta de **90 % de completitud** de los
  datos TISS frente al DIOPS.

**★★★ Y AQUÍ ESTÁ LA INVERSIÓN: LATAM tiene SEIS implementaciones independientes del esquema nacional,
más que cualquier otra región de este plano**, con licencia **leída** una por una: `dudanogueira/tiss`
(**MIT**, 18★ — **el repo más estrellado del plano entero en cualquier región**),
`abinoam/tiss_validator` (**MIT**, 10★), `dalencar/ans-tiss` (**BSD-2-Clause**, 7★),
`Ohnitiel/Validador-TISS` (**GPL-3.0**, 6★), `arielff3/br-health-kit` (**MIT**, 3★, con CID-10, TUSS,
SIGTAP y TISS juntos) y **`Voa-Health/tiss` (Apache-2.0, 2★, empujado AYER, 2026-12-05)**.
`TISS ANS` → **41** repos; `padrao TISS` → **36**.

⚠️ **PERO LA FORMA DE LA OFERTA TIENE UN DEFECTO Y HAY QUE DECIRLO: las estrellas están en 2016–2017 y
la vida está en 2026.** Los tres más estrellados (18★, 10★, 7★) **no tienen un commit desde 2016–2017**;
los dos vivos (`br-health-kit`, `Voa-Health/tiss`) tienen **3★ y 2★**. ⇒ **Elegir por estrellas en este
plano lleva a un repo de nueve años de antigüedad contra un estándar que la ANS republicó cuatro veces
en 2026.** Y **el único validador reciente con tracción (`Ohnitiel`, 2024-11-27) es GPL-3.0**: no entra
en un entregable propietario.

**Resto de LATAM: hueco declarado, no silencio.** No se encontró un instrumento equivalente al TISS en
México, Argentina, Chile ni Colombia para este plano, ni código asociado. **El Mercosur tiene acuerdo de
seguridad social, pero no se localizó riel técnico abierto.** Esto es una medición negativa, no una
ausencia de búsqueda.

**Contexto AI de la región:** LATAM **lidera el mundo en familiaridad declarada con AI** — 89 % dice
saber cómo funciona (estudio patrocinado por Booking.com, trátese como tal); Perú lanzó un asistente de
viaje con AI en **Peru.travel el 2026-04-07** (MINCETUR/PROMPERÚ); Rappi empuja travel con AI y
fidelización. El mercado de AI en turismo de LATAM se proyecta de **~93,7 M USD (2024) a 372,6 M USD
(2029), 25,9 % CAGR** — **estimación de un solo proveedor, sin corroborar.** Phocuswright advierte que
el récord de reservas brutas de 2025 fue **~la mitad efecto de tipo de cambio** y no de volumen de
viajeros. **Y el dato que conecta con este plano: LATAM está entre las regiones más preocupadas por el
fraude en pagos online** — que es precisamente el riesgo que una garantía de pago transfiere.
#### Añadido 2026-12-08 (pasada 45) — LATAM · el tiempo de conducción del autocar: 🔴 LA LEY CUBRE AL CONDUCTOR DE PASAJEROS EXPRESAMENTE, Y LAS FUENTES SE CONTRADICEN EN TRES DIRECCIONES SOBRE SI EL TACÓGRAFO SIRVE DE PRUEBA

**Brasil — la **Lei 13.103/2015** («Lei do Motorista») regula la jornada y el tiempo de dirección de los
conductores profesionales **de carga Y DE PASAJEROS**, y el texto de la ley menciona expresamente el
**fretamento e turismo** de larga distancia. El control de jornada es **obligatorio**, y el instrumento que
la ley nombra es el **diário de bordo** («registro fidedigno em diário de bordo»), más la jornada especial
**12 × 36** por convenio o acuerdo colectivo. Fiscalizan **PRF**, **Ministério do Trabalho** y **ANTT**, y
hay una decisión del **STF de 2023** sobre el **tempo de espera**.

🔴🔴 **Y AQUÍ ESTÁ EL HALLAZGO DE LATAM, QUE SE REGISTRA SIN PROMEDIAR PORQUE PROMEDIARLO SERÍA INVENTAR UN
DATO.** Sobre si el **tacógrafo** sirve como instrumento de control de jornada, las fuentes consultadas
dicen **tres cosas incompatibles**:

| Postura | Qué afirma |
|---|---|
| **A** | El tacógrafo es obligatorio en vehículos de carga y pasajeros y **su registro es el principal instrumento de comprobación** del cumplimiento de la jornada |
| **B** | El equipo **no es reconocido por la ley como instrumento legal suficiente** para la gestión de jornada |
| **C** | El tacógrafo **no está discriminado en la ley** como una de las formas de registro de jornada |

⇒ ***!!! **B y C NO SON LA MISMA AFIRMACIÓN: C dice que la ley NO LO MENCIONA y B dice que la ley NO LO
ACEPTA. Entre «no nombrado» y «nombrado e insuficiente» hay una diferencia que decide si un proyecto puede
construirse sobre el tacógrafo o tiene que construirse sobre el diário de bordo.** ⛔ **CONSECUENCIA
OPERATIVA DIRECTA: NO SE PUEDE ESCOPAR UN PROYECTO DE JORNADA EN BRASIL SOBRE ESTE FICHERO. Resolver contra
el texto en Planalto y la Resolución vigente de la ANTT ANTES de cotizar, y si el cliente opera fretamento,
preguntar qué acepta su fiscalización LOCAL.*** !!!*** ⚠️ **Casi todas las fuentes son blogs comerciales, y
una trae una tabla de multas de 2026 sin fuente oficial.**

**Y el dato de oferta, que es el más duro de la región:** el **único** artefacto abierto de este plano con
origen LATAM es [`lfeabreu/cronotacografoAPI`](https://github.com/lfeabreu/cronotacografoAPI) —
**GPL-3.0** (35.149 B · `3972dc9744f6`), **18 KB**, y **creado el 2024-01-29 y pusheado el 2024-01-29**.
⇒ ***!!! **EL ÚNICO ARTEFACTO LATINOAMERICANO DEL PLANO VIVIÓ UN (1) DÍA. No está abandonado desde hace dos
años: nunca tuvo un segundo día.** Y además es copyleft, así que ni siquiera entraría en un entregable. El
censo lo confirma: `cronotacografo` **GH: 7** y `diario de bordo motorista` **GH: 7**, frente a 160 de
`tachograph`.*** !!!***

**Lo que NO se midió, y se dice en vez de callarlo:** **México, Argentina, Chile, Colombia y Perú quedan SIN
MEDIR en este plano** — no hay instrumento identificado para ninguno, y eso es **una medición no realizada,
no una ausencia**. ⚠️ **México es el hueco más caro: es un mercado de autocar turístico grande y no se
identificó su NOM aplicable.**

**Contexto AI de la región, para encuadre:** adopción avanzada de herramientas AI en búsqueda, comparación y
pago durante la temporada 2025; **Brasil y México dominan** el mercado de AI en turismo de LATAM (resumen de
investigación de mercado, **sin verificar**); Skift describe el viaje de planificación de LATAM como **más
abierto y menos dependiente de plataforma**, apoyado en buscadores — lo que **favorece la adopción de
descubrimiento guiado por AI**. ⚠️ **Y la advertencia que esta KB ya traía: el récord de reservas brutas se
explicó ~a la mitad por tipo de cambio, no por volumen de viajeros.**


#### Añadido 2026-12-08 (pasada 46) — LATAM · el certificado internacional de vacunación: 🥇 POR SEGUNDA VEZ EN 46 PASADAS LATAM GANA EL CENSO DE OFERTA — DOS DE LOS TRES REPOS DE MINISTERIO DEL MUNDO SON DE AQUÍ, Y EL PAÍS QUE VOLVIÓ OBLIGATORIO EL CERTIFICADO DIGITAL ES EL QUE MÁS CÓDIGO TIENE

**El hecho que ordena la región, y es una convergencia que no se repite en ningún otro sitio.** De los tres
repos de ministerio de salud que existen en el censo de este plano, **dos son latinoamericanos**, y el de
más actividad es el de **Costa Rica** — que es exactamente el país que convirtió el certificado digital en
requisito:

| Repo | País | refs | Licencia |
|---|---|---|---|
| [`minsa-crc/cr-gdhcn`](https://github.com/minsa-crc/cr-gdhcn) | 🇨🇷 **Costa Rica** | **18** | 🔴 ninguna |
| [`ministeriodesaludpublicard/gdhcn-DOM-dev`](https://github.com/ministeriodesaludpublicard/gdhcn-DOM-dev) | 🇩🇴 **Rep. Dominicana** | 1 | 🔴 ninguna |
| [`szabadkaiadam/GDHCN_Hungary`](https://github.com/szabadkaiadam/GDHCN_Hungary) | 🇭🇺 Hungría (particular) | **0** | 🟡 **vacío** |

**Y la obligación costarricense, medida:** exige certificado de fiebre amarilla para viajar a **Brasil, Perú
y países de riesgo de África desde el 2026-03-16**; y **amplió a ocho destinos más** (Bolivia, Ecuador,
Paraguay, Trinidad y Tobago, Venezuela, Surinam, Guyana y Guayana Francesa) con **aplazamiento del
2026-08-31 al 2026-10-01**. **El certificado se obtiene por vía digital** en la oficina virtual del
Ministerio de Salud, la app **EDUS** y **Pura Vida Móvil**; una fuente indica que el **certificado digital
pasa a ser obligatorio** para los nuevos destinos desde el **2026-10-01**. **En sentido inverso, el
extranjero que llegue sin certificado válido desde un país de riesgo puede ser rechazado en migración.**
⇒ ***!!! **COSTA RICA ES EL ÚNICO ESTADO DEL MUNDO EN ESTE CENSO QUE TIENE A LA VEZ (a) UNA OBLIGACIÓN
FECHADA, (b) UNA VÍA DIGITAL OPERATIVA Y (c) UN REPOSITORIO GDHCN ACTIVO. Es el caso de referencia del
plano, y es latinoamericano.*** !!!*** ⚠️ **Las fuentes se contradicen en las fechas y son secundarias:
confirmar contra el Ministerio de Salud.**

**🔴 Y el contrapeso, que es grande: BRASIL Y ARGENTINA RECHAZARON LAS ENMIENDAS.** Brasil **invoca el
art. 61 y declara la intención de que el Congreso apruebe el texto para revertir el rechazo por el art. 63**
⇒ **su rechazo es PROVISIONAL y por tanto es CONFIGURACIÓN, no constante.** ⇒ ***!!! **Y LA PARADOJA ES
EXACTAMENTE INTRARREGIONAL: COSTA RICA EXIGE CERTIFICADO DE FIEBRE AMARILLA PARA VIAJAR A BRASIL, Y BRASIL
—EL DESTINO QUE MOTIVA LA EXIGENCIA— EMITE BAJO EL MODELO DE 2005 PORQUE RECHAZÓ EL ENMENDADO. El par de
países que define el corredor de riesgo de fiebre amarilla de la región está en DOS MODELOS DISTINTOS DE
CERTIFICADO.*** !!!*** **Es el caso de uso más limpio de la `Receta 148` que existe en el mundo.**

🔵 **Dato colateral que refuerza el peso de Brasil en el plano: de los 15 repos más estrellados de
`yellow fever` —todos de epidemiología, no de certificados— varios son brasileños** (`YF_Forecast`,
`Analysis-Yellow-Fever-in-Humans-in-Brazil`, `Predicao-Risco-Obito-Febre-Amarela`, `yellowfever-research`).
⇒ **Brasil tiene la CIENCIA de la fiebre amarilla en abierto y no tiene el CERTIFICADO. Es el mismo reparto
que esta KB mide en otros planos: el dato publicado, el trámite no.**

**Contexto de adopción AI de la región, para encuadre comercial:** el mercado de AI en turismo de LATAM se
proyecta de **USD 93,7 M (2024) a USD 372,6 M (2029), 25,9 % CAGR** (MarketsandMarkets); un estudio
patrocinado por Booking.com sitúa a LATAM **primera del mundo en familiaridad con AI (89 %)**. **Perú**
integró un asistente AI oficial en `Peru.travel` (MINCETUR y PROMPERÚ, descrito como el primero oficial de
Sudamérica); **Chile** y **Argentina** tienen asistentes propios; **LATAM Airlines** lanzó un agente de
planificación. **Cifras de investigación de mercado y de proveedor: citar con dueño.** ⚠️ **Y la advertencia
que esta KB ya traía: el récord de reservas se explicó ~a la mitad por tipo de cambio, no por volumen.**

**Oportunidad LATAM:** (1) **el enrutador de modelo dual sobre el corredor Costa Rica↔Brasil**
(`Receta 148`), que es el caso real y ya está ejecutado en esta KB; (2) **ponerle licencia y estructura al
trabajo de `minsa-crc/cr-gdhcn`** — 18 refs sin ningún fichero de licencia: es el activo público más
avanzado del plano y hoy no es reutilizable por nadie; (3) **capa (1) y (2)** para ministerios que ya
están en la red; (4) **unidad de facturación: corredor de países × perfil de validación**, con revisión
cuando Brasil revierta. ⚠️ **NO MEDIDOS en este plano: México, Colombia, Perú, Chile como emisores, y el
estado real del certificado digital brasileño (ANVISA / Ministério da Saúde).**

#### Añadido 2026-12-09 (pasada 47) — LATAM · derechos del pasajero aéreo: LA REGIÓN IMPLEMENTA EL ESTATUTO EUROPEO MIENTRAS EUROPA IMPLEMENTA SU PROPIA JURISPRUDENCIA

**El hecho que ordena la región, y es una coincidencia estructural que nadie ha escrito.** La
Resolución **ANAC 400** de Brasil reserva la compensación en metálico a la **denegación de embarque
involuntaria** —**250 DEG** en vuelos domésticos, **500 DEG** en internacionales— y resuelve el
**retraso** con **deberes de cuidado**: comunicación, comida, alojamiento. Aplica a todo vuelo que
sale de o llega a Brasil, con independencia de la nacionalidad del pasajero o del país de matrícula
de la aerolínea.

⇒ ***!!! **ESA ES, ARTÍCULO POR ARTÍCULO, LA MISMA ARQUITECTURA QUE EL TEXTO DEL REGLAMENTO (CE)
261/2004 ANTES DE *STURGEON*: DINERO POR DENEGACIÓN DE EMBARQUE Y POR CANCELACIÓN, CUIDADO POR
RETRASO. BRASIL IMPLEMENTA EL ESTATUTO EUROPEO; EUROPA IMPLEMENTA SU PROPIA SENTENCIA. LAS DOS
REGIONES CITAN EL MISMO MODELO Y EJECUTAN REGLAS DISTINTAS, Y LA DIFERENCIA ES UNA SENTENCIA DE
2009 QUE EL LEGISLADOR EUROPEO SOLO CODIFICA EN 2026/2202.*** !!!

🥇 **Y de ahí sale una diferencia de ingeniería concreta, no retórica: las cuantías brasileñas están
en DEG (derechos especiales de giro), una unidad que FLOTA, mientras las europeas son constantes en
euros.** ⇒ **El motor brasileño necesita una consulta de tipo de cambio con fecha de referencia y
una política de qué día se fija; el europeo no necesita ninguna.** Es la única diferencia del plano
que obliga a infraestructura adicional y no solo a otra tabla.

**Oportunidad.** Brasil está **reescribiendo** la norma: consulta pública de **45 días** tras
**130.000** demandas de pasajeros en un año, con propuestas filtradas que incluyen plazos más claros
de reembolso, una **exención amplia** por clima extremo y **compensación obligatoria en metálico por
reacomodación avisada con menos de 24 h**. ⇒ **Si esa última entra, Brasil adquiere un disparador de
compensación por un hecho que la UE no tarifa — y el motor deja de ser un subconjunto del europeo.**
**Ventana de influencia y de preparación simultánea.**

⚠️ **NO CITABLE COMO HECHO** (declarado, no promediado): que la reescritura de ANAC 400 se aprobara
en mayo —**no lo confirmé**—; que Argentina se rija por la **Resolución 1532** (una sola fuente); y
el estado de Chile, Colombia y Perú, donde **las fuentes se contradicen abiertamente**: una dice que
Chile mantiene protección agresiva vía **SERNAC**, otra dice que Chile, Colombia y Perú **no tienen
marco unificado** comparable a ANAC 400. **No abrí ANAC, SERNAC ni Aerocivil.** (`G47-7`)
🔵 **Nota de nomenclatura heredada de la 80.ª y viva aquí: `CONAR` nombra al organismo brasileño, al
chileno Y al mexicano, mientras el argentino es `CONARP`.**


#### Añadido 2026-12-10 (pasada 49) — LATAM · habilitación para conducir: LA REGIÓN ESTÁ AUSENTE DE LA TABLA DE PARÁMETROS, Y LA PREGUNTA QUE DECIDE SI SUS VIAJEROS PUEDEN CONDUCIR EN JAPÓN, EEUU Y CANADÁ QUEDA SIN RESPONDER

**El régimen, hasta donde esta pasada pudo medirlo.** Brasil, Chile, México y Perú aparecen en listas
de partes del **Convenio de Viena de 1968** (también Costa Rica, Ecuador, Cuba, Venezuela y Guyana).
**Argentina no apareció en ninguna lista consultada.** Y Brasil opera además una ventana doméstica
clara: **hasta 180 días desde la entrada** con licencia extranjera válida, atribuida a la
**Resolución CONTRAN 933/2022** —con una fuente que menciona una **Resolución 1020, de 1 de diciembre
de 2025**, que no pudo corroborarse.

🔴🔴 **Y aquí está el hueco, que es el de mayor valor comercial que esta KB deja abierto en esta
pasada.** Japón, EEUU y Canadá son **familia A: aceptan SOLO permisos de Ginebra 1949**. Si Brasil,
Chile, México y Perú **no son además** partes de Ginebra 1949, entonces **sus viajeros no pueden
conducir legalmente en Japón, EEUU ni Canadá con ningún permiso** — ni siquiera llevando un PDI
perfectamente emitido en su país. 📌 **Es una pregunta de una línea, afecta a millones de viajes al
año, y esta pasada NO PUDO CONTESTARLA:** la fuente es el registro del depositario en
`treaties.un.org`, que **no resuelve DNS** en esta sesión, igual que `unece.org` y los otros cuatro
hosts oficiales (`G49-1`, `G49-2`).

📌 **Lo que sí se puede afirmar sin reserva, porque lo impone la estructura y no el dato que falta:**
la respuesta no se puede inferir. **La pertenencia a un tratado es un hecho registral**: no se deriva
de otra tabla, no se estima a partir de la pertenencia a Viena 1968 —son tratados independientes y
varios países son parte de los dos— y no la produce ningún modelo. 🔵 **Es la misma clase de hueco que
`retail` pasada 33 encontró con los azúcares añadidos: un dato que hay que IR A BUSCAR, y quien venda
la inferencia vende algo que no puede funcionar.**

**Censo de la región.** 🔴 **`AnslationDev/altftool` cubre 10 jurisdicciones y NINGUNA es
latinoamericana** — y el cero es real, no un artefacto: el control positivo de indexación
(`repo:AnslationDev/altftool export` = **24.832**) pasa. En el corpus MIT `deadends.dev`, LATAM tiene
**44 ficheros de canon sobre 5 países** (`br`, `ar`, `cl`, `co`, `pe`). 🔵 **Y por una vez el
comparativo regional favorece a LATAM: 44 contra los 31 de Norteamérica.** Es la primera vez en esta
KB que LATAM no es la región peor servida de un corpus abierto — no por abundancia propia, sino porque
Norteamérica está aún más desatendida.

##### Oportunidades — habilitación para conducir · LATAM

1. 🥇🥇🥇 **Resolver `G49-2` y publicarlo.** Un estudio con acceso al registro del depositario cierra
   en una tarde la pertenencia de Brasil, México, Chile, Perú y Argentina a Ginebra 1949 y **a Viena
   1968**, con cita registral. **Eso es un activo propio, defendible y que hoy no existe en ningún
   repositorio del mundo** (`G49-6`: la consulta precisa da 11 resultados y ninguno es legible por
   máquina). 📌 **Y es el insumo del que depende todo producto de alquiler de coches de salida de la
   región.**
2. 🥇🥇 **El aviso de salida, que es el producto natural de un estudio latinoamericano.** La asimetría
   de este plano va **a favor** de la región como vendedora de software: los viajeros latinoamericanos
   son los que más probablemente lleven un documento de la familia equivocada hacia los tres destinos
   de familia A, y nadie ha construido el aviso. ⚠️ **Condicionado a (1).**
3. 🥇 **Las 10 filas latinoamericanas de la tabla de destino.** `altftool` demuestra que una
   jurisdicción cabe en un módulo de constantes verificables. Brasil tiene ya el parámetro más claro
   de la región —**180 días desde la entrada**— y nadie lo ha puesto en una tabla con
   `source_quality`. 🔴 **Ojo: la base jurídica está DISPUTADA entre `CONTRAN 933/2022` y una
   `Resolución 1020/2025` no corroborada (`G49-11`). La fila se escribe cuando se lea el texto, no
   antes.**
4. 🥇 **Contribuir `br`, `mx`, `ar`, `cl`, `co`, `pe` al corpus MIT con los cánones del plano.** La
   región ya tiene 44 ficheros, de modo que la convención está establecida y el umbral de entrada es
   bajo: licencia MIT verificada en bytes y esquema publicado.
5. 🔵 **El acuerdo del Mercosur sobre reconocimiento recíproco es el candidato obvio a familia
   regional propia** —el análogo del acuerdo ASEAN que `TripGuard` sí modela—. **No se encontró ningún
   resultado que lo describa como regla de reconocimiento de permisos** (`G49-12`): las fuentes solo
   mencionan reciprocidad para **exención de examen práctico en la conversión**, que es otra cosa.
   **Hueco limpio y acotado.**
6. 🔴 **No vendible todavía:** ni cifra de mercado, ni licitación, ni precio en la región (`G49-5`);
   y la pertenencia de Argentina a cualquiera de los dos convenios es **desconocida** (`G49-13`).

#### Añadido 2026-12-10 (pasada 50) — el intercambio de distribución en LATAM: el Estado llegó antes que el canal, y el censo de producto da CERO

**Ningún país latinoamericano tiene norma específica de IA en turismo.** Lo que hay es protección de
datos y derecho frente a decisiones automatizadas, y una pieza de calendario que sí afecta a un
proyecto: 🔴 **Chile APLAZÓ la entrada en vigor de la Ley 21.719 de protección de datos hasta el
15-10-2027** (por la Ley 21.855, publicada el **23-11**), lo que mueve el cronograma de cualquier
despliegue que contaba con ella. Brasil: la **ANPD** presentó el primer informe parcial de su
*sandbox* regulatorio de IA y datos. **México, Argentina, Perú y Chile** reconocen derechos frente a
decisiones automatizadas, prohibiendo la decisión sin intervención humana cuando produce efectos
jurídicos no deseados — 🥇 **y ése, no la IA, es el gancho jurídico real de este plano: un agente que
confirma o deniega una reserva automáticamente está tomando una decisión automatizada.**

**El comprador temprano fue público.** **Perú** integró un asistente de viaje con IA en la plataforma
oficial `Peru.travel` (MINCETUR + PROMPERÚ, **04-2026**). Argentina y Chile tienen planificador y
asistente oficiales según un recopilatorio sectorial (**fuente débil**, `G50-7`). En privado, Rappi
empuja viaje con IA y fidelización. Un informe **de proveedor** sitúa el mercado LATAM de IA en
turismo en **~93,7 M$ (2024) → ~372,6 M$ (2029), 25,9% CAGR**; una encuesta **patrocinada por
Booking.com** da a LATAM la **mayor familiaridad con IA del mundo (89%)**, y Skift atribuye la
adopción rápida a un recorrido de planificación más guiado por búsqueda y menos por plataforma.

**Censo de la región.** 🔴🔴 **CERO.** De los 12 agentes y servidores MCP verificados, **ninguno es de
autoría latinoamericana**; de las 8 plataformas verticales, **ninguna**. **Es una ausencia MEDIDA
sobre el censo de esta pasada, no una afirmación sobre la capacidad de la región** — pero es la
cuarta vez que esta KB la mide y conviene decirla sin adornos.

##### Oportunidades — intercambio de distribución · LATAM

1. 🥇🥇🥇 **La decisión automatizada es el encuadre jurídico correcto, y es el que nadie está
   usando.** Vender «cumplimiento de IA» en LATAM no tiene norma detrás; vender **intervención
   humana demostrable sobre una reserva denegada** sí la tiene, en cuatro países. Pieza técnica:
   mandatos de [`AP2`](https://github.com/google-agentic-commerce/AP2) (Apache-2.0) + registro de
   decisión con punto de intervención humana explícito.
2. 🥇🥇 **El Estado como comprador de referencia, que aquí es un hecho y no una hipótesis.** Perú ya
   compró (`Peru.travel`, 04-2026). Un asistente oficial de destino, con el corpus de reglas del
   viajero y el simulador de OTA (`ToufiqQureshi/open-channel-manager`, **MIT**) para integrar
   inventario local, es un entregable replicable ministerio a ministerio.
3. 🥇 **El cronograma chileno es una conversación comercial inmediata.** El aplazamiento de la Ley
   21.719 a **octubre de 2027** cambia la planificación de cualquier cliente chileno que la tuviera
   en su hoja de ruta para 2026: hay que decírselo, y es un motivo legítimo de contacto.
4. 🥇 **Cerrar el cero del censo.** No hay un solo artefacto de viaje agéntico de autoría
   latinoamericana con licencia citable. **Publicar uno —adaptador MCP para distribución regional,
   MIT— es barato, visible y es posicionamiento de estudio, no sólo código.**
5. 🔴 **No vendible todavía:** ninguna cifra independiente de mercado. La única disponible es de
   proveedor y la de adopción está patrocinada por un operador (`G50-6`).

⛔ **NO MEDIDO en esta región:** Brasil y México **no aportaron ningún instrumento específico de
turismo** a este plano pese a consulta directa en español; el estado del expediente legislativo
mexicano de IA quedó **sin detalle**; y no se verificó ninguno de los asistentes oficiales de
Argentina y Chile en fuente primaria.
#### Pasada 51 — el *gate* de superficie antes de volar: norma federal propia, y una norma sucesora en el limbo

**México es la única jurisdicción LATAM del plano con norma federal medida.** La
**NOM-012-TUR-2016**, publicada en el DOF el **2016-09-02** y en vigor desde el **2016-11-01**, fija
**especificaciones de información y de seguridad** para la prestación de servicios turísticos de
buceo. Contenido medido: el prestador **responde de la vida e integridad del usuario** y debe
**informar de la capacidad de carga de los sitios** para no dañar los ecosistemas. ⚠️ Una cláusula de
credencial de guía expedida por la Secretaría aparece en un **instrumento anterior** y **no la doy
por vigente**.

🔴 **Y el dato que decide si se puede cotizar: existe el `PROY-NOM-012-TUR-2022`, que CANCELARÍA la
NOM-012-TUR-2016, y NO pude confirmar si llegó a publicarse como norma definitiva** (`G51-3`). ⇒
**No se puede fijar precio a un proyecto de cumplimiento mexicano sobre la 2016 sin verificar antes
el DOF.** Es exactamente la trampa que `retail` `G35-5` nombró para el Reino Unido, repetida aquí.

**Oportunidad.** (1) **El paquete de deberes de información de la NOM-012** es el más mecanizable de
las cuatro regiones, porque la norma obliga a *entregar información* y eso se audita con un acuse
firmado: informe de capacidad de carga del sitio + constancia de briefing + perfil declarado. (2)
🥇 **El acoplamiento con el vuelo es estructuralmente peor en el Caribe mexicano que en ningún otro
sitio y por eso es la mejor venta regional**: Cozumel y la Riviera Maya son destinos de **vuelo de
regreso mayoritariamente de largo radio y con salidas de media mañana**, así que la inmersión del
último día choca de frente con el mínimo de 18 h. Un *gate* en el motor de reservas del turoperador
—no en el centro de buceo— es el producto. (3) **La capacidad de carga es un dato público por sitio**
y nadie lo sirve como API; es un activo reutilizable para el cliente y para el regulador.

⚠️ **Huecos LATAM declarados, para que no se lean como cobertura:** **no encontré regulación local de
Cozumel ni del Parque Nacional Marino** (el único resultado de la isla era la página comercial de un
centro de buceo); y **Brasil, Honduras (Roatán) y el Caribe insular quedaron SIN MEDIR** en este
plano, pese a concentrar buena parte del buceo de la región.

#### Pasada 52 — la franja horaria: 🥇🥇 LATAM VUELVE A INVERTIR LA HISTORIA — ES LA ÚNICA REGIÓN DEL MUNDO QUE PUBLICA SUS FRANJAS ASIGNADAS EN ABIERTO

🥇🥇 **Tercera vez en esta KB que LATAM sale de la narrativa de «región rezagada», y esta vez con el
hecho más fuerte del plano completo: el AICM PUBLICA LA ASIGNACIÓN DE FRANJAS, por aerolínea, en la
web abierta, y la actualiza LUNES, MIÉRCOLES Y VIERNES.** La *Lista de Asignación Inicial de Slots*
(**SAL**) de verano e invierno 2026 está en el portal del aeropuerto, con **un fichero por
transportista** (por ejemplo `ava.pdf` para Avianca, `dlh.pdf` para Lufthansa). 📌 **Ninguna otra de
las cuatro regiones medidas publica el resultado de su coordinación de este modo: en EMEA es el
coordinador quien lo guarda, en Norteamérica no hay norma general que lo exija y en APAC el único
artefacto abierto es el nivel del aeropuerto, no la asignación.** ⇒ **LATAM es el único sitio del
mundo donde hoy se puede construir un verificador de adherencia a franjas CONTRA DATOS PÚBLICOS.**

**El régimen, y confirma el umbral.** La **AFAC** (dependiente de la SICT) emitió en 2026 nuevas
reglas de asignación para aeropuertos con **saturación de nivel 3** como el AICM, con mecanismos más
estrictos de fiscalización y transparencia. 🔴 **Las aerolíneas que no usen al menos el 80% de sus
franjas en una temporada PIERDEN AUTOMÁTICAMENTE sus derechos históricos sobre ellas.** ⇒ **El 80/20
no es una convención europea: está operativo en México con pérdida automática.** (Predicción `52-P8`
acertada: el umbral es del tipo 80/20 y la serie **no es una clave primaria estable**.)

**La infraestructura.** El AICM implantó en **abril de 2026** el sistema **SLOTX** (Gestión de Slots
Aeroportuarios) para la asignación, presentado como garantía de imparcialidad y transparencia. En
**mayo de 2026** la AFAC anunció el aumento de capacidad de **44 a 46 operaciones por hora**, que un
analista calificó de **marginal** «aunque va por el camino adecuado».

⚠️ **Y el antecedente que convierte esto en riesgo geopolítico, no sólo operativo:** el recorte de
franjas del AICM de 2022-2023 derivó en que el **DOT de Estados Unidos acusara al Gobierno de México
de incumplir el Acuerdo Bilateral de 2015**. ⇒ **En esta región una franja no es sólo un activo
comercial: es un instrumento de política exterior.** Un cliente aéreo con red transfronteriza
necesita el libro de diferencias por motivos de tratado, no de eficiencia.

**Oportunidad.** (1) 🥇 **El verificador de adherencia sobre datos públicos**: leer la SAL del AICM,
cruzarla con operación real (`xoolive/traffic`, MIT) y emitir el cociente de uso por serie con la
receta 167. **Es el único lugar del mundo donde esto se puede hacer sin un contrato de datos.**
(2) **Vigilancia del diferencial de la SAL** tres veces por semana: quién ganó y quién perdió
franjas, dato que hoy nadie agrega. (3) **Alerta de riesgo de pérdida de derechos históricos** a
mitad de temporada, cuando aún se puede corregir.

⛔ **NO MEDIDO en esta región:** 🔴 **Brasil por completo — ni GRU ni la regulación de la ANAC
fueron alcanzadas** (`G52-3`), y es la brecha más valiosa del plano porque Brasil tiene el otro gran
sistema aeroportuario de la región; la fecha exacta de entrada en vigor de las reglas de la AFAC; y
el resto de LATAM fuera de México.


#### Pasada 53 — derechos del pasajero ferroviario: 🔴🔴 NO HAY DEBER PORQUE NO HAY FERROCARRIL — Y ES LA ÚNICA REGIÓN DONDE SE PUEDE CONSTRUIR LA CAPA ANTES DE LA LEY

**Resultado medido y negativo: no existe en LATAM un régimen de derechos del pasajero ferroviario.**
Lo busqué por región y por país y no aparece ni en México ni en Brasil. Y la causa no es una laguna
de búsqueda: **es estructural — la región casi no tiene ferrocarril interurbano de pasajeros que
regular.** 🔴 **Sería la SEXTA vez que esta flota se caza a sí misma a punto de vender a LATAM un
*compliance* que la ley no exige** (`financial` p33 reservas de Brasil; `legal` p37 Anexo III;
`healthcare` p33 SIUD; `media` p99 etiquetado general de IA; `retail` p37 deber general de reseñas
falsas; y aquí).

🥇 **Pero este plano tiene algo que los cinco anteriores no tenían, y es la oportunidad real: el
ferrocarril se está CONSTRUYENDO AHORA, así que la capa de deber es un greenfield.** México está
ejecutando más de **3.000 km** de vía de pasajeros nueva con servicios de **160–200 km/h**; creó una
agencia, **ATTRAPI**, que publicó su programa institucional **2026–2030**; la línea
**Ciudad de México–Toluca** se completó en **febrero de 2026**, y hay contrato de estudio de
factibilidad para reponer el largo recorrido **CDMX–Veracruz**. ⚠️ **Sobrecostes reales y citables
como riesgo: el presupuesto de la CDMX–Toluca pasó de 2.860 a 6.850 M USD.**

📌 **El entregable, y es distinto del de las otras tres regiones.** En EMEA se vende cumplimiento, en
Norteamérica política comercial, en APAC automatización de expediente. **Aquí se vende el ESQUEMA:
instrumentar desde el día uno el dato que cualquier futuro régimen va a exigir** —llegada
programada, llegada real, precio pagado, causa, notificación al pasajero— **de modo que cuando
ATTRAPI o el legislador fijen umbrales, el operador ya tenga la serie histórica.** Un operador que
arranca en 2027 sin esa instrumentación tendrá que reconstruirla hacia atrás, y no podrá.

⚠️ **Brasil: NO CITABLE (`G53-1`).** La única fuente sobre licitaciones ferroviarias brasileñas de
2026 (≈8 licitaciones, >9.000 km, alta velocidad Rio–São Paulo hacia 2032) es **una publicación en
LinkedIn** que no pude verificar contra fuente oficial. **No se usa en un entregable.** Tampoco se
localizó norma de pasajeros de **ANTT** ni de **ATTRAPI**.

#### Pasada 54 — alegación ambiental: 🟢🔴 POR PRIMERA VEZ EN ESTE EJE LATAM **NO** ES LA AUSENCIA — PERO EL BRAZO ESTATAL ES FINO Y HAY QUE DECIRLO

**Resultado medido y, por una vez, positivo: LATAM tiene con qué atacar la alegación ambiental.** En
los cinco planos regulatorios anteriores de esta KB la región entraba como laguna; aquí no.
⚠️ Todo lo que sigue es **FUENTE SECUNDARIA** (`G54-1`).

🥇 **Brasil, y es el instrumento más concreto de la región.** El **CONAR** actualizó su
**artículo 36 y el Anexo U** el **2026-08-03** para exigir **prueba** en los anuncios ambientales,
fijando **seis principios**: *veracidade, qualificação, exatidão, pertinência, relevância* y
*concretude*. 🔴🔴 **PERO EL CONAR ES AUTORREGULACIÓN PUBLICITARIA, NO LEY DEL ESTADO** — y ésa es
la distinción que un entregable no puede borrar: obliga a los anunciantes adheridos por vía
sectorial, no por sanción administrativa. El brazo estatal es el **Código de Defensa del
Consumidor** aplicado por **Senacon** y los tribunales. 🔵 **El caso más cercano al vertical es
aéreo:** un fallo brasileño sancionó a **GOL** por engañar **a la sociedad en su conjunto** y no por
daño a una persona concreta, lo que se presenta como precedente. ⚠️ **Fuente única y secundaria
(`G54-5`): NO CITABLE como precedente firme ante un cliente**; la cifra de multa máxima (~US$360.000)
que circula procede de la misma fuente y **tampoco se verificó contra la ley vigente**.

🔴 **México: aquí el hallazgo es un HUECO LEGAL, no un deber.** La **Ley Federal de Protección al
Consumidor NO tipifica expresamente la publicidad ambiental engañosa**, y son **dos iniciativas
legislativas** —de **noviembre de 2025** y **febrero de 2026**— las que **lo señalan como laguna**.
**PROFECO sostiene que ya tiene facultades** para actuar contra el etiquetado ambiental engañoso con
la ley actual. ⚠️ **Ninguna de las dos iniciativas es ley: no se debe vender «cumplimiento
PROFECO ambiental» con fecha.** 🔵 Y conviene no confundir planos: el operativo **«Mundial Social»**
de PROFECO rumbo al **Mundial 2026** vigila **fraude en boletos y paquetes turísticos**, no
alegaciones ambientales — es publicidad engañosa **general**, y es la pieza con fecha real que sí
existe en México este año.

⇒ 📌 **LA LECTURA COMERCIAL, Y ES DISTINTA A LA DE EMEA.** En EMEA se vende cumplir un deber vigente
sin formato; en LATAM se vende **estar listo antes de que el deber llegue**, con el argumento de que
el anunciante brasileño adherido al CONAR **ya** debe poder probar lo que dice. 🟢 **Y el dato de
demanda es el más fuerte de la región:** investigación patrocinada por Booking.com sitúa a LATAM
**primera del mundo en familiaridad con IA, 89%**, y el mercado de IA en turismo de la región se
estima en **93,7 M USD (2024) → 372,6 M USD (2029), 25,9% CAGR** ⚠️ (**cifra de informe comercial,
adyacente a este plano y NO de él** — `G54-8`).

⛔ **NO MEDIDO:** el texto del artículo 36/Anexo U del CONAR (no alcanzado); el estado real de las
dos iniciativas mexicanas; Argentina, Chile, Colombia y Perú, que **no devolvieron instrumento**
en este plano (`G54-7`); y el resto de LATAM.

#### Añadido 2026-12-14 (pasada 55) — padrón de aeronaves: 🥇 LATAM PUBLICA EL PADRÓN MÁS ANCHO DEL MUNDO MEDIDO, Y TIENE EL *TIER* MÁS PEQUEÑO

**El registro.** El **Registro Aeronáutico Brasileiro (RAB)**, de la **ANAC**, se publica como
**datos abiertos**: `dados_aeronaves.csv` —más versiones **JSON y XLS** y una carpeta de
**histórico**— en el índice de datos abiertos de la agencia, **actualizado el 2026-12-07**, y
espejado en el portal nacional **dados.gov.br bajo licencia Creative Commons Attribution (CC-BY)**.
Trae además **tabla auxiliar de categorías de propietario** (administración pública federal, estatal,
municipal, administración indirecta privada) para decodificar el código de propietario.

🥇🥇🥇 **Y aquí está la inversión que es el titular de la pasada.** Ordénense las cuatro regiones por
**anchura y libertad de publicación**:

| Puesto | Región | Publicación | *Tier* abierto genuino |
|---|---|---|---|
| **1.º (la más ancha)** | **LATAM — ANAC/RAB** | **Gratis, masivo, CC-BY, CSV/JSON/XLS, con histórico** | **1 repo, 0★, SIN licencia** |
| 2.º | Norteamérica — FAA | Gratis y masivo, **pero retirando PII desde 2025** | **~15 repos, 11 con licencia** |
| 3.º | APAC — CASA | Público | **0 propios** |
| 4.º (la más estrecha) | EMEA — CAA | **De pago, un solo PC, sin exportación** | **0 genuinos** |

⇒ 🔴 **`R54-1` —«el *tier* escala con la parte publicada»— queda FALSADO: la correlación es
NEGATIVA.** El único repositorio de la región es
[`mbaisi200/nord-aviation`](https://github.com/mbaisi200/nord-aviation) (*«Consulta e cadastro de
aeronaves do RAB/ANAC»*, creado 2026-08-19, **0★ y SIN LICENCIA**).

🥇🥇 **Y esto MATA, con evidencia de dentro de la región, tres excusas que la flota se ha oído
repetir.** No es falta de capacidad, ni idioma, ni cultura de dato abierto: **es la misma agencia,
el mismo país, el mismo idioma y el mismo portal de datos abiertos** los que publican el padrón
aeronáutico **más abierto que esta KB ha medido en cualquier región**. Lo que falta es **la
PREGUNTA**: en EE. UU. hay un público que quiere saber de quién es un avión privado —y hay
**2.556★** de herramientas de notificación que lo demuestran—; **de un avión brasileño no lo
pregunta nadie.** 📌 **Término (i) de `R55-1`, la DEMANDA, aislado casi en limpio: Brasil cumple
redistribuibilidad e historia y falla sólo en demanda.**

**La oportunidad concreta, y es la mejor de las cuatro regiones.** Brasil es **el único padrón de los
cuatro que un producto puede redistribuir sin fricción legal** (CC-BY frente al «un solo PC»
británico y frente a la cobertura decreciente estadounidense). ⇒ **Para un entregable que necesite
propiedad de aeronave como dato redistribuible, Brasil es el punto de partida, no el de llegada.** Y
el hueco es nítido: **no existe ni un lector con licencia del RAB**; el que hay no la tiene.

⛔ **NO MEDIDO en esta región:** si el `dados_aeronaves.csv` trae **nombre** del propietario o sólo su
**categoría** —la tabla auxiliar sugiere código de categoría y **no se pudo confirmar el esquema**,
así que **no afirmo que el nombre esté**—; el tamaño del padrón; y los padrones de **México,
Argentina, Chile, Colombia y Perú**, **ninguno alcanzado**. `www.anac.gov.br` no se alcanzó
(`G55-1`): **todo lo anterior es FUENTE SECUNDARIA.** Silencio aquí significa **no medido**.

#### Añadido 2026-12-14 (pasada 56) — tercera pasada consecutiva en que LATAM NO es la casilla vacía, y el cero que sí tiene va con su control

**Sellé antes de medir que LATAM no sería la casilla vacía de este eje. No lo es, y por tercera pasada
consecutiva.**

**Adopción y jugadores (secundarias, `G56-1`):** un estudio patrocinado por Booking.com sitúa a América
Latina **primera del mundo en familiaridad con IA, con un 89%** de encuestados; el mercado regional de IA
en turismo se proyecta de **~93,7 M$ (2024) a ~372,6 M$ (2029), 25,9% CAGR** (estimación de consultora,
no cifra verificada); y Skift señala que **la fuerte dependencia del buscador crea las condiciones para
una adopción rápida del descubrimiento conducido por IA**. En jugadores: **LATAM Airlines lanzó un agente
de planificación de viaje**; **Perú movió primero a nivel de Estado** — MINCETUR y PROMPERÚ integraron un
asistente de viaje IA **dentro de la plataforma oficial `Peru.travel`**; **Chile** lanzó app con asistente;
y **Rappi** empuja viaje vía fidelización y personalización. ⚠️ **Contexto que modera todo lo anterior:
Phocuswright calcula que cerca de la mitad del crecimiento récord de reservas vino del TIPO DE CAMBIO, no
de más viajeros.**

🔴 **EL CERO DE ESTA REGIÓN, dicho con precisión: no medí ningún registro de dato ferroviario de pasajeros
en LATAM en este plano.** Cero repositorios, cero productos de catálogo, cero licencias leídas.

🥇 **Y va con su control DENTRO del regulador, que es lo que convierte un silencio en un hallazgo**
(obligación 9): **la pasada 55 midió que ANAC (Brasil) publica su padrón aeronáutico bajo CC-BY**, y que
**LATAM resultó la publicación MÁS ANCHA de las cuatro regiones** en aquel eje. ⇒ **La región publica
registros legibles por máquina con derecho de redistribución explícito cuando el deber existe.** Luego el
cero de esta pasada **no es de la región: es del MODO FERROVIARIO**, cuyo deber de dato abierto de
pasajeros no está, hasta donde esta pasada midió, constituido como el británico. 🔧 **Mata de una vez las
tres explicaciones perezosas —«falta capacidad», «el idioma», «no hay cultura de dato abierto»— con
evidencia de dentro de la propia región.**

**Oportunidad para Globant, placed:** 🥇 **la ventaja aquí es que no hay deuda de licencia que desmontar.**
Donde EMEA tiene que auditar topes de retención por producto y North America tiene que decidir qué hacer
con un dato sin licencia, LATAM parte de **registros CC-BY y de un Estado que ya puso el asistente dentro
del portal oficial** (Perú). El entregable natural es **el patrón de referencia** —asistente oficial +
dato CC-BY + procedencia citable— **empaquetado para replicarse en los demás ministerios de turismo de la
región**, que es exactamente lo que Perú y Chile acaban de demostrar que se compra. 📌 **Y es el único de
los cuatro encargos regionales de esta pasada que puede venderse como construcción, no como remediación.**

#### Añadido 2026-12-14 (pasada 57) — CUARTA pasada consecutiva en que LATAM no es la casilla vacía: tiene el cliente de su propio servicio de información aeronáutica

**El plano tiene una pieza latinoamericana real y permisiva:**
[`carlosdmz/python-aisweb`](https://github.com/carlosdmz/python-aisweb) — envoltorio Python de **AISWEB,
el Serviço de Informação Aeronáutica brasileño** (DECEA) — **MIT** leída por bytes (`LICENSE` **1.072 B**
/ `d41cab2b7286`), **10★**, *push* **2026-01-07**. **No es un espejo ni un juguete: es el cliente del
servicio aeronáutico de un Estado, licenciado y mantenido.**

🔧 **Y el cero de la región va con su control dentro del propio país, como exige la obligación 8.** Lo que
LATAM **no** tiene en este plano es *parser* de **AIP en PDF** ni herramienta de **NOTAM** propia —ese
lugar lo ocupan piezas europeas (`svoop/*`). **El control que impide leerlo como «falta de capacidad»
está en el mismo país y el mismo dominio:** Brasil **sí** produjo y mantiene el cliente de AISWEB. ⇒ **La
variable no es capacidad, idioma ni cultura de dato abierto: es QUÉ PUBLICA EL ORGANISMO.** Donde DECEA
expone un servicio consultable, hay cliente; donde la publicación es un PDF, no hay *parser* — y eso es
una propiedad del formato de publicación, no de la región.

**Mercado y adopción, medidos.** El mercado de IA en turismo de la región se estima en **93,7 M USD en
2024** creciendo a **372,6 M USD en 2029** (**TCAC 25,9 %**) — previsión de tercero, no dato observado.
En familiaridad con IA la región **encabeza el mundo** con **89 %** de los encuestados (investigación
patrocinada por Booking.com: se pondera como tal). **Jugadores:** **LATAM Airlines** lanzó su agente de
viaje con IA; **MINCETUR y PROMPERÚ** integraron un asistente virtual en la plataforma oficial
**Peru.travel** —*un Estado poniendo el agente en su propio escaparate turístico, caso que no se repite en
las otras tres regiones*—; y **Rappi** empuja viaje vía fidelización y personalización.

🔴 **Regulación: hueco declarado, y es el mismo que el año pasado.** **No encontré regulación de IA
específica para viaje en América Latina.** La única referencia regulatoria que devolvieron las búsquedas
fue el Reglamento de IA **europeo**. ⚠️ **Haría falta recorrer las normas nacionales de Brasil, México y
Chile una por una. Lo escribo como ausencia de MEDICIÓN, no como ausencia de norma.**

**Oportunidad:** la región tiene **la familiaridad más alta y el marco menos definido**, y ya hay un
Estado operando un asistente propio. El entregable diferencial es **el agente de destino de cara al
ciudadano** —el patrón Peru.travel, replicable— **con la capa de procedencia incorporada desde el primer
día**, que es más barato que añadirla después y es exactamente lo que EMEA va a exigir a cualquier
operador que venda allí.
## Posicionamiento Globant

1. **Vender la brecha planificación→compra, no "un agente que reserva".** 52/2 en EE.UU.,
   8% de confianza para completar reservas. El entregable honesto termina antes del pago, o lo
   entrega al merchant of record.
2. **Neutralidad de protocolo como habilidad central.** IATA no emitió estándar agentic; MCP
   está en la Linux Foundation; UCP y los MCP propietarios de cada GDS conviven. El cliente
   no necesita que elijamos: necesita no quedar atrapado.
3. **Empezar en la plataforma, no en el framework.** El crecimiento está en plataformas
   verticales que ya traen su MCP (TREK, Kamra, HAIP, OTAIP). La capa agentic se enchufa.
4. **La licencia es arquitectura.** Los tres repos más grandes del vertical son copyleft
   (TREK AGPL-3.0, QloApps OSL-3.0, Kamra AGPL-3.0); los permisivos son la infraestructura.
   Plataforma copyleft como servicio separado + lógica propietaria del cliente en los
   componentes permisivos. Esto se decide el día uno o se paga en la auditoría legal.
5. **Donde no hay open source, hay producto.** Cero resultados medidos en revenue management,
   NDC, ERP de agencia, predicción de demoras, alquiler vacacional **y ahora también APIS,
   PNR, ETIAS, biometría de embarque y reglas de admisión** (medido el 2026-11-23, ver
   `repos/foundations.md`). Ahí pertenece la IP propietaria de Globant, con la evidencia de la
   brecha como argumento de venta.
6. **El plano de frontera es la excepción permisiva del vertical, y conviene entrar por ahí.**
   En todo travel, la plataforma es copyleft y la infraestructura permisiva. El documento de
   viaje rompe el patrón: **lectura de chip (MIT), MRZ (MIT y Apache-2.0), pruebas ZK (MIT y
   Apache-2.0) y el verificador del wallet europeo (Apache-2.0)**. Es el único lugar donde se
   puede armar una capacidad completa sin una sola línea de copyleft, con un regulador
   manteniendo parte del código. Para un primer engagement con restricción de licencia dura,
   es la entrada de menor fricción legal del vertical.
7. **Toda licencia lleva fecha.** Kamra PMS pasó de AGPL-3.0 a Apache-2.0 en 48 horas, entre
   dos ciclos de esta KB. Una licencia verificada no es un hecho permanente: es una medición.
   Esto vale para las 12 industrias de esta red, no solo para travel.

---
*Investigado globalmente y una vez por región el 2026-11-21; ampliado con el plano de frontera
e identidad, también una vez por región, el 2026-11-23. Las cifras sin fuente primaria
localizable están marcadas **[sin verificar]** a propósito, y los límites de alcance del
entorno de ingesta están declarados arriba en lugar de omitidos.*

### Añadido 2026-12-03 (pasada 21) — posicionamiento en el plano del tributo de pernoctación

**Lo que este plano le da a Globant, dicho sin adorno.** Un deber idéntico en las cuatro regiones,
un artefacto obligatorio con vencimiento y sanción, **siete formas de tarifa que rompen siete
modelos de datos**, un dataset CC-BY de referencia que cubre **un** país, y **cero** oferta
permisiva en las dos regiones con más autoridades. No es un plano donde se compita con un
incumbente: es uno donde **no hay capa**.

**Las tres ventas, en orden de cercanía temporal.**

| Venta | Región | Por qué ahora | Qué se entrega |
|---|---|---|---|
| **Remediación por disparador vencido** | EMEA (Escocia) | Glasgow y Aberdeen tienen **disparadores por fecha de reserva ya vencidos al 2026-12-03** | Receta 65: barrido de cartera, tres cubetas, exposición en dinero |
| **Emisión en fase de prueba** | LATAM (Brasil) | **2026 es la fase de prueba de IBS y CBS**: hay que emitir bien y el dinero no se mueve. La ventana se cierra | Receta 66 sobre `invopop/gobl` (Apache-2.0) |
| **Agregación multi-jurisdicción** | EMEA y APAC | El portal público resuelve una jurisdicción; el operador tiene N | Recetas 63 y 64: registro de regímenes con validez temporal y prueba auditable |

**El activo reutilizable, y es concreto.** El modelo de datos de
[`keysethq/kurtaxe-daten`](https://github.com/keysethq/kurtaxe-daten) —**CC-BY-4.0, uso comercial
explícito, atribución «Keyset, keyset.cloud/kurtaxe»**— es adoptable tal cual: `sources` como mapa
de documentos tipados con `sha256`, `verifiedOn` y `changedOn`; periodos con rangos `MM-DD`;
bandas de edad; `countsDepartureDay`; topes; y **`quote` con la frase literal de la norma por cada
tarifa y exención**. Lo que Globant aporta encima son **los dos ejes que no tiene** —banda por
precio de habitación y **canal de venta**— y **la cobertura geográfica**, que es la parte que se
vende.

**El argumento comercial que este plano regala y ningún otro de esta KB tenía.** El esquema de
Edimburgo **le devuelve al alojador el 2 % de lo recaudado** (otros esquemas escoceses, 1,5 % o
2 %). Se vende «cobrá la retención que ya te corresponde y hoy no calculás», no «evitá la multa».
Y fija el techo honesto del precio: **más del 2 % de lo remitido no tiene caso** para el alojador
pequeño. Cotizar contra ese 2 % y contra el conteo de autoridades del cliente, **nunca contra un
informe de mercado**: no existe ninguna estimación específica de este segmento, y los informes
genéricos de tax software dan **de ~11 millones a ~30 mil millones de dólares** para 2026 según la
definición (tendencia 76).

**Contra qué se compite, para no prometer de más.** El mercado ya eligió el **plugin de PMS
comercial** (hay software de visitor levy para autoalojamiento escocés) y el **contenido de
tarifas como servicio** (Avalara vende tax content de alojamiento y MyLodgeTax). Y el nivel de
entrada en Escocia lo ocupa **el Estado con un portal gratuito y obligatorio**, que es el quinto
tipo de barrera del catálogo de la flota y **el único que no se puede desplazar con software**
(tendencia 70). Globant no compite con el portal: **se pone antes de él.**

**La baranda que hay que poner en el contrato.** El Patrón 21: el agente calcula, **no certifica**.
Afirma consistencia con la norma que registró y el hash que verificó, no corrección. No liquida
sobre una tarifa sin `quote` ni `sha256`. Y **falla ruidosamente cuando el régimen venció** — la
razón está medida: una ordenanza de la Cassazione de enero de 2026 pudo dejar sin objeto al
Modello 21 italiano (**punto no confirmado**) y la herramienta abierta que lo produce siguió
commiteando en octubre.

**Lo que no se debe vender, y es la mitad del valor de esta sección.** No hay capa agentic en este
plano —**cero agentes medidos**— así que no se ofrece «un agente que liquida». No hay cobertura
fuera de Alemania y Japón, así que no se promete multi-país sin construirlo. Y en Bali, con **43 %
de cumplimiento y sin sanción**, no hay obligación que vender: es un problema de cobro del Estado,
no de cumplimiento del alojador.

### Añadido 2026-12-03 (pasada 22) — posicionamiento en el plano de la franja aeroportuaria

**Qué es este plano en una frase.** El activo más caro del vertical (un par de franjas en Heathrow
se reporta en **~US$60 m** ⚠️ *blog de baja autoridad, sólo orden de magnitud*) se hereda por
precedencia histórica y se pierde por una **condición aritmética** sobre el uso de la serie. Y esa
aritmética **no está implementada en ninguna licencia, en ninguna región.**

**Dónde está el hueco, con precisión quirúrgica.** No falta «un sistema de gestión de franjas».
Faltan cuatro piezas pequeñas:

1. Un **emisor/validador de SCR** permisivo — hoy sólo existe en **GPL-3.0**, quieto desde 2017
   (original) y 2023 (fork).
2. El **cómputo del umbral sobre la serie** — **no existe en ninguna licencia**. Es aritmética de
   calendario, no un solucionador; por eso los siete repos de «optimización» (todos **sin
   licencia**, máximo 1★, y **seis sobre puertas en vez de franjas**) no sirven.
3. El **reloj de bloques** (*off-block/on-block*, no pista) — **ningún código abierto lo
   implementa**, y es el requisito que hace que todo cálculo basado en ADS-B esté mal.
4. El **expediente auditable** — la cita, el umbral, el dato y el **sha256** del documento.

**Por qué Globant puede tomarlo.** Las cuatro piezas son **pequeñas, deterministas y auditables**:
no requieren modelo propio ni datos privados del coordinador para empezar, y la cuarta es
exactamente la disciplina que esta KB ya tiene sistematizada desde el plano del tributo.

**Cómo se prioriza por región, y el orden no es el habitual.**

| Región | Qué se vende **hoy** | Por qué, medido |
|---|---|---|
| **LATAM** | **El lector del registro público de AFAC** (Receta 69) | Único registro **auditable mandatado** del mundo medido; **cero repos**; conflicto bilateral **cerrado el 2026-10-16** |
| **EMEA** | **El cómputo de dos regímenes divergentes + el reloj de bloques** (Recetas 67 y 68) | Única región que **publica sanciones nominales**; UK y UE divergiendo sobre el mismo mensaje |
| **APAC** | **Agente sobre PMS abierto** (Receta 70), y *slot swaps* con fecha | **Cero repos** de franjas, pero el PMS más vivo del vertical es **indio y Apache-2.0**; acuerdo China–Japón vigente **fin de marzo de 2027** |
| **NA** | **La decisión de devolución** y la **preparación del acantilado** | El 80 % está **waived hasta octubre de 2027**: no hay comprador para un calculador de cumplimiento |

**La barrera que hay que nombrar en toda propuesta de este plano, y es nueva en el catálogo de la
flota.** Tras acreditación (DSA art. 40), incorporación/nacionalidad (CAC), certificación o lista de
dispositivos aprobados (DPP/AMWA), **el incumbente a honorario contingente** (retail) y **el portal
público gratuito** (pasada 21), **ésta es la sexta: el COORDINADOR DESIGNADO POR LEY** —ACL, JSC,
AFAC, ANAC—. No se desplaza con software porque **no vende software**: es la fuente de verdad por
estatuto, y **el registro no es público**. **Es la única de las seis que un regulador puede abrir por
decreto**, y México acaba de hacerlo. ⇒ **en este plano la primera pregunta no es técnica, es de
jurisdicción.**

**Lo que NO hay que vender, y conviene decirlo adentro antes de que lo diga el cliente.**

- **No se vende «evite multas».** ACL multó a British Airways con **£2.000** por una operación.
  El activo en riesgo está **cuatro órdenes de magnitud por encima**. Se vende **la precedencia**.
- **No se promete cifra de cumplimiento sin dato de bloques.** Ver Patrón 22: sin la fuente
  correcta, la respuesta honesta es **«indeterminable por fuente»**.
- **No se empaqueta QloApps** pese a sus **14.538★**: es **OSL-3.0**, copyleft con disparador de red.
- **No se cita cifra de mercado de software de franjas, porque no la hay.** Busqué y **no existe
  una estimación creíble**; inventar un número acá sería exactamente lo que la nota 76 de
  `intel/trends.md` prohibió para el plano del tributo. El único denominador real obtenido es
  operativo: **4.694 de 290.677 franjas devueltas en Heathrow en verano 2026 (1,6 %)**. El
  **US$178 bn** de ACI-LAC para aeropuertos de LATAM es **infraestructura, no franjas: no
  conflatear.**

### Añadido 2026-12-03 (pasada 23) — posicionamiento en el plano del dato anticipado de carga

**El tamaño del mercado, como rango y con el alcance nombrado**, porque las firmas definen cosas
distintas y el rango es de casi 3,5×:

| Alcance declarado por la firma | Cifra 2026 | Nota |
|---|---|---|
| Software de freight forwarding (categoría ancha) | **~US$ 5,40 mm** | Desde 4,82 mm en 2025; ~9,8 % CAGR a 2035 |
| *Air freight software* (estimación baja) | **~US$ 1,9 mm** | A ~3,8 mm en 2033, ~10,2 % CAGR |
| *Air freight software* (estimación alta) | **~US$ 6,46 mm** | ~2,59 % CAGR a 2034 |
| *Air freight software* (tercera firma) | **~US$ 6,28 mm** | A 8,43 mm en 2033, 4,3 % CAGR |
| *Air cargo management* (incluye servicios) | **~US$ 7,95 mm** | **No es software puro** |
| Plataformas de capacidad y allotment | **~US$ 0,6 mm** | 13,3 % CAGR a 2036 — **el nicho que más crece** |

⚠️ **Publicar como rango de ~US$ 2 a 8 mm para software aéreo en 2026, con el alcance a la vista.**
Tres firmas dan 1,9 / 6,28 / 6,46 mm **para la misma etiqueta**: la etiqueta no informa, el alcance
sí. Cuarta pasada de la flota que llega a este veredicto sobre porcentajes y tamaños de mercado —
**ya es propiedad estable de esta KB.** No se encontró cifra de **gasto en digitalización** de
forwarders: los informes la citan como motor sin cuantificarla. **Hueco declarado.**

**Dónde entra Globant, y dónde no.**

**Sí:** (1) el **validador previo a la transmisión** sobre librerías UPL-1.0 vivas, que es la Receta 71
y cabe en semanas; (2) la **migración Cargo-XML → ONE Record con procedencia auditable**, Receta 72,
que es el proyecto grande y tiene calendario sectorial a favor desde el 2026-01-01; (3) **privacidad
de dato de carga** para forwarders europeos que embarcan a EE. UU. — el hueco que **el propio CBP
reconoce** y que ninguna fuente consultada resuelve.

**No:** construir el **filer**. El canal es estatal, cerrado y acreditado; el esquema normativo no es
redistribuible; y una transmisión mal hecha es una sanción del cliente. **El Patrón 23 es la frontera
comercial del plano, no una cautela técnica.**

**La ventaja competitiva real, y es de instrumento:** este plano premia a quien **lee licencias y
sabe en qué forja mirar**. Cuatro repos de IATA que *se ejecutan* no tienen licencia; el servidor de
referencia no está en GitHub; el esquema del formato incumbente no se publica; y la licencia más viva
del plano (UPL-1.0) es la primera de su familia en esta KB. **Un competidor que mida estrellas
entregará ERPNext (GPL-3.0) o Fleetbase (AGPL-3.0) y lo descubrirá en la auditoría del cliente.**

### Añadido 2026-12-03 (pasada 24) — posicionamiento en el plano del tiempo compartido

**La frase de apertura, y es defendible con números:** una industria de **~USD 10,7 bn de ventas anuales
sólo en EE.UU.** (ARDA 2026, excluyendo fraccional y PRC) y de **~USD 19–24 bn globales** tiene una
superficie open source total de **22 repositorios y 12 estrellas**, con **18 de los 22 sin ninguna
licencia** y **un único repo permisivo, atribuido y vivo** (`vicks1981/DVC-App`, 1★). No hay un agente AI
en todo el plano. Es el hueco más limpio que esta KB midió en 24 pasadas.

**Tamaño global, publicado como rango con el alcance nombrado** — tres firmas, tres definiciones:

| Fuente | 2026 | Proyección | Alcance declarado |
|---|---|---|---|
| Global Market Insights | **USD 19,90 bn** (desde 19,13 bn en 2025) | — | *Vacation ownership (timeshare)* |
| The Business Research Company | **USD 20,71 bn** | USD 27,73 bn a 2030, **7,6 % CAGR** | *Vacation ownership (timeshare)* global |
| Business Research Insights | **USD 24,18 bn** | USD 44,67 bn a 2035 | ⚠️ **citado de segunda mano** por el blog de un prestamista; informe no leído |
| ARDA (industria) | **USD 10,7 bn** | — | **Sólo EE.UU.**, volumen de ventas, **excluye fraccional y PRC** |

**Cómo venderlo: no como «digitalización», como las tres cosas que el plano no tiene.**
1. **El intervalo como entidad de datos.** Medido: ningún PMS open source lo modela. Kamra PMS
   (Apache-2.0, 121★, 2.167 archivos, pusheado el 2026-12-02) tiene **0** hits de `timeshare`,
   `vacation ownership`, `points balance`, `use year` y `member_contract`. Es desarrollo nuevo sobre una
   base permisiva y activa.
2. **La aritmética del socio.** 14 repos sin licencia prueban la demanda y ninguno es ingestible:
   greenfield con demanda demostrada, que es la combinación más rara de todas.
3. **El expediente regulatorio por región.** México bloquea la venta hasta el registro en PROFECO;
   Australia exige divulgación de producto financiero con un instrumento que **expira el 2027-04-01**;
   la UE exige formulario normalizado y **prohíbe el anticipo durante 14 días**; EE.UU. regula por
   ventana de rescisión estatal de 3 a 15 días.

**Lo que NO hay que prometer, y es la lección que esta pasada le devuelve a la flota:** no se le gana al
sector de salida de tiempo compartido con mejor software. Cobran a **honorario contingente** y su cuello
de botella es la **captación de clientes**, no el cálculo — por eso cinco de sus siete repos son landing
pages de leads. Retail pasada 23 dijo que el incumbente a honorario contingente era la única de las
cuatro compuertas que el software solo podía desplazar; **este plano lo mide y lo corrige**. Ver
`intel/trends.md` 99.

**Dónde entrar primero, ordenado por cercanía del dinero:** (1) **México** — la venta está bloqueada sin
registro, es permiso de operar; (2) **Australia** — fecha dura 2027-04-01 e instrumento de reemplazo sin
registrar; (3) **EE.UU.** — el documento itemizado que los dos proyectos federales exigirían es el mismo
artefacto que hoy sirve para defender una venta; (4) **UE** — la prohibición de anticipo es la cláusula
más fácil de probar sobre datos de pago.

### Añadido 2026-12-03 (pasada 25) — posicionamiento en el plano de la compensación por disrupción

**El hallazgo estructural: la obligación de compensar está denominada de CINCO maneras
incompatibles, y eso hace imposible el «motor único de compensación».**

| # | Denominación | Jurisdicciones | Insumo que exige | ¿Está en la reserva del pasajero? |
|---|---|---|---|---|
| 1 | **Importe fijo por banda de distancia** | UE (€250/400/600), Reino Unido (£220/350/520) | Coordenadas de los aeropuertos | **No, pero es dato público** (`ourairports-data`, Unlicense) |
| 2 | **Porcentaje de tarifa con tope** | EEUU denegación de embarque (200 %/400 %, topes US$1.075/2.150), Colombia (30 % del trayecto) | **La tarifa pagada** | **Sí — y es dato privado del boleto** |
| 3 | **Nada + clasificación de causa** | EEUU demora (§511(b), 10 causas) | Etiqueta de causa imputable | **No — hay que inferirla** |
| 4 | **Unidad del FMI (DEG/SDR)** | Brasil preterição (250/500 DEG) | **Cotización DEG a la fecha de pago** | **No — exige feed externo** |
| 5 | **Tarifa propia archivada ante el Estado** | China (condiciones generales por transportista, archivadas ante la CAAC) | **El documento del transportista** | **No — exige corpus documental** |

Las siete herramientas abiertas que esta pasada midió implementan **sólo la denominación 1**, más
la 2 parcialmente en el caso estadounidense (`prathammukewar/delay-pay`). **Las denominaciones 3, 4
y 5 no están implementadas por nadie, en ninguna licencia.** Y las tres exigen un insumo que una
reserva no contiene: una etiqueta inferida, una cotización del FMI, o un documento por
transportista.

**Dónde debe entrar Globant, por orden de cercanía al ingreso:**

1. **LATAM primero, y es contraintuitivo.** Brasil y Colombia son las dos jurisdicciones cuyo
   cálculo **rompe** el supuesto de las herramientas europeas (tarifa privada + conversión DEG),
   el canal estatal de reclamo ya está publicado en los tres países, Brasil cambió la norma hace
   cinco semanas, y la oferta de código abierto en la región es **cero repos por cuarta pasada
   consecutiva**. Es el único lugar donde la implementación correcta no existe y la norma es nueva.
2. **EEUU, como clasificador y no como calculadora.** §511(b) entrega una taxonomía oficial de 10
   causas: el único conjunto de etiquetas canónico del plano en las cuatro regiones. El entregable
   es un clasificador **trazable** — de ese cubo dependen comida y hotel — y la vigencia disputada
   (2026-10-19 vs 2027-02-01) es una ventana de preparación, no un riesgo.
3. **Canadá, como triaje.** 97.000 expedientes acumulados en la CTA y una reforma que apunta a
   derivarlos a firmas de ADR acreditadas. El entregable es el enrutador de admisibilidad con el
   escalonado por tamaño de transportista.
4. **EMEA, como preparación con fecha.** La reforma está **adoptada y todavía no se aplica**
   (hacia 2027). Es el único hueco de *readiness* puro del plano.
5. **China, como extracción documental.** Precondición de cualquier agente que prometa decirle a
   un pasajero chino qué le deben. Si se confirma el archivo obligatorio ante la CAAC desde
   2026-07-01, el corpus se vuelve público y el activo es normalizarlo.

**Cómo tarificar, y la lección viene de retail.** La compuerta de este plano es la **4.ª del
catálogo de la flota: el incumbente a honorarios de éxito.** Las *claim farms* se quedan con el
25–50 % de lo recuperado y no cobran si no recuperan. No hay barrera legal ni certificación: hay un
«gratis hasta que cobremos». **Tarificar contra una contingencia, no contra una licencia.** Y el
argumento específico de este plano: el margen de la *claim farm* descansa en una asimetría de
información cuyo núcleo son **105 líneas de JavaScript** — lo que esta pasada midió en
`iLanis-agent/delaypay`. Cuando el cálculo es público, lo que queda de la comisión es el trámite y
el riesgo procesal, y eso **sí** se puede comprar por un precio fijo.

**La restricción de arquitectura, no negociable:** el cálculo se puede construir con licencia
permisiva (`ourairports-data` Unlicense + `mwgg/Airports` MIT + `delay-pay` MIT). **Nada de lo que
lo rodea se puede:** firma AGPL-3.0, CRM AGPL-3.0, llegada real GPL-3.0, orquestación bajo
Sustainable Use License que **prohíbe expresamente el entregable facturado**. Aislar el cálculo en
una librería propia y poner el resto detrás de una frontera de proceso o de componentes
comerciales.


### Añadido 2026-12-03 (pasada 26) — posicionamiento en el plano del ruido aeroportuario

**Qué puede decir Globant que es verdad y que casi nadie está diciendo:** en este plano **la región
decide el producto**, porque la forma de la norma cambia entre jurisdicciones aunque el cálculo
físico sea el mismo.

| Región | Forma de la obligación | Qué NO se puede vender | Qué SÍ se puede vender |
| --- | --- | --- | --- |
| **Norteamérica** | **una herramienta** (AEDT, exigida y gratuita) | el cálculo, el contorno, ninguna cifra que compita con la oficial | **el expediente de entrada**: inventario auditable, registro de sustituciones, diferencial de supuestos entre versiones, explicación pública |
| **EMEA** | **un método** (Doc 29 vía Anexo II) + **un procedimiento** (Rgto. 598/2014) | nada estructuralmente vedado | **el expediente del enfoque equilibrado con contrafactual por pilar** (el que faltó en Dublín) y **el libro mayor de cuota QC** |
| **APAC** | **una hora en una ley** (curfew) | el expediente — **no hay procedimiento que documentar** | **conformidad y predicción operativa**: riesgo de cruzar la hora, rotaciones en riesgo |
| **LATAM** | **un procedimiento con fecha** (Chile), **un umbral** (México), **una curva con obra** (Brasil) | — | **verificación de conformidad**, que no toca modelo obligatorio; y el padrón de viviendas en Brasil |

**El argumento de entrada, en una frase:** *«el contorno oficial no lo discutimos; lo que le
entregamos es el expediente que lo sostiene y el libro mayor que su cuota no tiene.»* Separa
limpiamente lo cerrado por norma de lo abierto por omisión, y es defendible en las cuatro regiones.

**Las tres restricciones que Globant debe decir en voz alta antes de firmar:**

1. **La capa permisiva es UNA.** [`phonometry`](https://github.com/jmrplens/phonometry) (MIT, 136★)
   es la única implementación no copyleft del método. La alternativa de la 4.ª edición
   ([`GRCDEV/ANCM`](https://github.com/GRCDEV/ANCM)) **no tiene fichero de licencia** y por tanto no
   concede nada, y las dos activas son **GPL-3.0**. Un entregable cerrado para cliente **depende de
   un solo repositorio**, y eso es un riesgo de proveedor que hay que declarar.
2. **La validación de edición es trabajo real, no un trámite.** El Anexo II alinea la **4.ª
   edición**; las implementaciones activas apuntan a la **5.ª**. Verifiqué que phonometry **documenta
   ambas**; **no** verifiqué conformidad numérica con la 4.ª. **Eso se presupuesta.**
3. **Los datos traen su propia licencia y su propia atribución.** La base **ANP v2.3 (2020-10-14)** es
   redistribuible **con reconocimiento de la fuente**; la atribución EASA viaja con el entregable
   como condición, no como cortesía. Y la alternativa de rendimiento `pybada` es **EUPL-1.2 más una
   enmienda** que añade obligaciones de protección de datos y jurisdicción belga: para un cliente,
   `openap` (**LGPL-3.0**) es más barato de explicar.

**Y la honestidad que hace creíble el resto:** los cuatro dominios reguladores del plano
(`eur-lex.europa.eu`, `www.easa.europa.eu`, `www.faa.gov`, `aipchile.dgac.gob.cl`) **no resuelven
desde este entorno de ingesta**, de modo que **ninguna norma de esta pasada fue leída en forma
primaria**. Cada cifra de cuota, umbral o fecha debe confirmarse contra la fuente oficial **antes**
de comprometerla con un cliente. Se deja escrito porque un límite declarado es información y el
silencio parece cobertura.

### Añadido 2026-12-03 (pase 27) — posicionamiento sobre el plano del pasivo de fidelización

**La frase que ordena la venta:** en este plano el deber es exigible en las cuatro regiones y el
insumo es privado en las cuatro. Por eso **cero de once repos abiertos medidos calculan el pasivo**,
y por eso el entregable no es una herramienta de catálogo: es **instrumentación del dato propio del
cliente**, que es el único actor que lo tiene (sección 129, el portón del insumo privado).

**Qué se ofrece, en orden de cercanía al cierre:**

1. **Auditor de conversión y segregación, Corea** (Patrón 29). Ventana que abre el **2026-12-17**.
   Comprador: la aerolínea que debe demostrar cumplimiento diez años ante la KFTC. Es el único
   encargo del plano con **aritmética publicada por un regulador** y fecha de inicio cierta.
2. **Cronograma IFRS 15 de millas** (Patrón 27). Vale en las cuatro regiones porque la norma contable
   no depende del régimen de consumo. Comprador: CFO y auditor. Es el hueco más profundo: ni ERP
   abierto, ni plataforma de fidelización, ni repo del plano lo construyen.
3. **Mecanismo de liquidez, Brasil** (Patrón 30). Se vende como **preparación**, no como
   cumplimiento: el PL 3083/2026 está en el Senado. Ventaja: `loyaltyos` ya trae `es-MX` y coalición
   regional.
4. **Detector de devaluación** (Patrón 28). El de mayor riesgo técnico, porque el único dataset
   abierto **no guarda precio** y hay que construir la captura. Comprador probable: no la aerolínea.

**Lo que no hay que prometer, dicho con precisión:**

- **No hay norma de puntos vigente en Norteamérica ni en EMEA.** S. 4244 está en comisión y la
  indagatoria del DOT es de 2024 sin reglamento derivado. Vender cumplimiento ahí sería falso.
- **No hay autoridad sectorial en Brasil**: la ANAC dice expresamente que no regula estos programas.
- **No se leyeron las cifras de pasivo de Korean Air**: `koreatimes.co.kr` no resuelve desde esta
  sesión.
- **Las magnitudes del plano son todas secundarias.** La más útil —+10 % de *breakage* ⇒ ~US$140 M de
  ingreso 2025 en American— **no se leyó en el 10-K**. Úsese para justificar **medir la sensibilidad
  propia del cliente**, nunca como referencia citable.
- **QloApps no es permisivo**: OSL-3.0 en el núcleo y AFL-3.0 en módulos, tres regímenes en un
  despliegue. Verificar módulo por módulo antes de comprometer arquitectura.
- **`rewardflights` es ODbL-1.0**, con *share-alike* sobre la base derivada. Para producto cerrado,
  control de calidad y no insumo.

**Ventaja competitiva real de Globant aquí:** el plano premia a quien ya está dentro del dato del
cliente. No se gana con catálogo de repos —no hay— sino con acceso al histórico de canjes por cohorte,
que es lo que vuelve calculable la tasa de *breakage*. Es un encargo de **datos y contabilidad con
cara de fidelización**, y hay que presentarlo a quien firma el estado financiero.

### Añadido 2026-12-03 (pasada 28) — posicionamiento en el plano del animal vivo

**El plano en una frase:** el deber existe y está fechado en las cuatro regiones, el artefacto
obligatorio existe, **y por primera vez en esta KB el problema no es que falte código sino que el
código que hay contesta con derecho vencido.**

**Lo que hace a este plano distinto de los veintisiete anteriores, y decide cómo se vende.** Diez
planos de esta KB terminaron en «nadie lo escribió», y la conclusión comercial era siempre
construcción desde cero contra un incumbente. Aquí no: hay cuatro motores de reglas escritos, con
esquema, y **tres contestan mal**. Eso cambia el encargo de *construir* a **corregir con fecha de
corte**, que es un alcance más acotado, más verificable y más fácil de firmar: el entregable es el
diff del ruleset contra el 2026/131, y la fecha de corte —21 de abril de 2026— es pública.

**Dónde está la ventaja real de Globant, y no es el catálogo.** Las dos orillas del hueco son
**permisivas**: `muneeb-io/skycargo-oss` (MIT, modela el animal como carga AVI y genera NOTOC) y
`Mrwwwwwwww/PetWaymark` (Apache-2.0 código + CC-BY-4.0 datos, modela el animal como viajero
regulado). **Ninguna conoce a la otra: cero referencias cruzadas en ambos sentidos.** Es la cuarta
vez que esta KB encuentra el patrón del puente que nadie escribió, y la **primera con las dos orillas
publicables**. El trabajo es de integración documental —el certificado veterinario que viaja con el
AWB, el NOTOC que avisa al comandante— y ahí Globant compite con su propia fuerza: nadie tiene que
ceder propiedad intelectual.

**El eslabón que condiciona la arquitectura.** La capa de identificación (leer el microchip ISO
11784/11785) es **íntegramente copyleft o sin licencia**: seis repos medidos, dos GPL-3.0, uno
**AGPL-3.0**, dos sin fichero de licencia y uno partido en tres licencias con el hardware en
**CC BY-NC-SA** (NonCommercial). Y el más estrellado del plano —`AdamLaurie/RFIDIOt`, 1.138★— concede
GPL-2.0 **condicionada a uso no comercial** en las cabeceras de 51 de 61 ficheros `.py`, sin ningún
fichero de licencia en el árbol. **Decisión de diseño obligada, no opinable: el lector de microchip
se aísla como proceso externo con interfaz de datos, nunca como librería enlazada.** Decirlo en la
propuesta, antes de que lo encuentre el área legal del cliente.

**Las cuatro regiones, ordenadas por cercanía del ingreso:**

1. **EMEA — venta de remediación, hoy.** El libro de reglas se reemplazó el 22-04-2026 y el software
   abierto todavía cita el derogado. Alcance cerrado, fecha pública, entregable verificable.
2. **Norteamérica — venta de operación.** El deber de verificar el recibo CDC es **de la aerolínea**,
   y hay base Apache-2.0 que ya modela cuatro reglas. Comprador: operaciones de aeropuerto y
   *ground handling*.
3. **APAC — venta B2B al intermediario.** El mandato de agente de Singapur no se desintermedia: los
   47 agentes reconocidos **son clientes**, no competencia. Y el aviso de 40 días de Japón es la
   obligación más automatizable de la región.
4. **LATAM — venta de corredor.** Argentina→Brasil ya está digitalizado del lado argentino, tiene
   reglas de días estrictas y una regla de ruta (tránsito por Uruguay) que la operación humana
   olvida. Ruleset pequeño, estacional, inexistente hoy.

**Lo que NO hay que prometer.** (a) El **número de animales transportados por año no es público**:
cualquier propuesta que dimensione el mercado por volumen está inventando, y el tamaño de mercado va
de ~US$ 1,6 Md a ~US$ 5,8 Md según el alcance que elija la consultora. (b) **No hay lectura primaria
de texto regulatorio**: ni eur-lex ni transportation.gov resuelven desde esta sesión, y el texto del
Diario Oficial llegó como cita verbatim por buscador — suficiente para orientar un encargo,
insuficiente para firmar un dictamen. Quien venda cumplimiento aquí debe presupuestar **lectura
primaria con asesoría local**, y decirlo en la propuesta en vez de descubrirlo después.

**La barrera que hay que nombrar antes de cotizar:** en este plano la barrera es el **intermediario
designado obligatorio** (quinta del catálogo de la flota, tras acreditación,
incorporación/nacionalidad, certificación/lista aprobada y el incumbente a honorarios contingentes).
Es la única que **no se gana con producto** — y por eso mismo la que convierte al obligado en
comprador. Se cotiza coordinación, no autoservicio.

### Añadido 2026-12-03 (pasada 29) — posicionamiento Globant en el plano de la especie protegida

**Lo que el plano es, en una línea:** un régimen de permisos con **cuatro registros publicados**, **doce repos** que los envuelven, **una plataforma de la ONU gratis para el regulador**, y **cero software para la aerolínea que mueve el ejemplar**.

**Las tres ofertas, ordenadas por cercanía al cierre:**

1. **El lado transportista, donde no hay competencia abierta ni plataforma.** Comprador identificado y preparado: **Avianca**, que ya revisó políticas internas de detección y reporte en Colombia y ya formó a su personal de aeropuertos con WCS, **sin herramienta alguna**. El argumento no depende de ninguna norma nueva: **tres de los cinco instrumentos del sector ya caducaron** (ROUTES cerró en 2022, Wildlife Sentinel quedó dentro de ese programa, la Alianza peruana finalizó), y el software abierto no caduca con la subvención. Es el argumento comercial más fuerte del plano.
2. **Cribado por lista nacional + CITES (Receta 91).** Lo justifica un hecho medido, no una hipótesis: los dos decomisos de Lima de noviembre de 2026 habrían pasado un filtro CITES. Vender el cribado como «cumplimiento CITES» es vender el producto equivocado; la capa nacional es la que atrapa el volumen.
3. **Detector de inconsistencia de manifiesto (Receta 92).** La condición computable más limpia del plano (Indonesia: 3.053 kg de escamas declaradas como pepino de mar y fideos instantáneos), sobre datos que el transportista ya posee, y **nadie la implementa**.

**Qué NO hacer:** competir con **eCITES BaseSolution** en emisión de permisos. Es la **sexta puerta** del catálogo de la flota — **el incumbente soberano financiado por donante** — y combina precio cero para la Parte, aval del Comité Permanente e integración con ASYCUDA. Ni ser mejor ni ser gratis alcanza.

**Qué mantener, y es barato:** la capa de datos de comercio CITES está **sin dueño** (`ropensci-archive/citesdb`, 14★, archivado; `pycites` autodeclarado «work in progress»). Adoptar el mantenimiento es visibilidad académica a bajo coste — **y un compromiso real** si se pone bajo un entregable de cliente.

**El riesgo técnico que hay que cotizar explícitamente:** el entregable es un **cliente delgado sobre un registro soberano** (Patrón 34). La norma no vence dentro del repo — `338/97` y `2026/1383` aparecen en **0 de 12 repos** porque no hay nada que copiar. Lo que vence es el **esquema**: `rcites` 1.4.0 (2026-10-15) existe porque Species+ cambió la forma de las listas tras CoP20 (2026-03-05), **≈7 meses de desfase**. El compromiso que se firma no es «la norma al día» sino «el parser al día frente a un proveedor que cambia el esquema sin aviso».

**Segmentación que corrige el instinto:** el mercado no es la interdicción criminal (**US$28.400-39.500 M** de comercio ilegal) sino la **documentación del comercio legal** (**US$220.000-300.000 M**), entre 6 y 9 veces mayor. Y el canal se elige por **commodity**, no por modo: marfil y escamas a granel se habrían mudado al mar; fauna viva e invertebrados exóticos siguen en el aéreo de pasajeros — que es exactamente donde está Avianca.

### Añadido 2026-12-03 (pasada 30) — posicionamiento Globant en el plano del precio total

**La frase que ordena la venta:** *una sola pantalla de precio, cuatro deberes incompatibles, y el
único que retrocedió en 2026 es el estadounidense.* Un cliente global no tiene un problema de
cumplimiento: tiene un problema de **variación por jurisdicción sobre un artefacto único**.

**Por qué Globant puede entrar hoy y no es un argumento genérico.** Las tres barreras habituales no
están:

- **No hay incumbente a batir.** Los trece verificadores del plano están a **0 estrellas** y **once
  no tienen licencia** (`agents/top.md`, pasada 30). No hay herramienta bendecida por el regulador
  (a diferencia de PEAT en media) ni lista de aprobados.
- **No hay puerta de entrada.** De los cuatro tipos de puerta que la flota tiene catalogados
  —acreditación (DSA art. 40), incorporación/nacionalidad (CAC), certificación/lista de dispositivos
  aprobados (DPP/AMWA) y el **incumbente a honorario contingente** (retail pasada 23)— **ninguno
  aplica**. Este plano **no tiene puerta**: es el caso más abierto que ha medido este KB.
- **El dato es público.** La página de precio es el artefacto, y se mide desde un navegador. No hace
  falta acceso a dato comercialmente sensible, que es lo que vació el plano de fondos comerciales de
  retail.

**Lo que sí hay que batir, y es lo único:** la creencia del cliente de que esto lo resuelve su equipo
de *pricing* con una hoja de cálculo. Se bate con una medición, no con una lámina: **correr el
auditor de tres puntos de control contra su propio embudo en las cuatro regiones y mostrar la brecha
en moneda.** El precedente coreano da el orden de magnitud a esperar (+10 % en el caso Jeju; +62 %
en el caso de prensa de 2026) y el británico da el coste de no hacerlo (**4,2 M £ + 760.000 £ de
reembolsos** a la primera multa).

**Las tres ventas, ordenadas por cercanía de caja:**

| # | Venta | Región | Por qué ahora | Entregable |
| --- | --- | --- | --- | --- |
| 1 | **Remediación bajo investigación abierta** | **EMEA / Reino Unido** | El CMA tiene **casos abiertos contra Ryanair, Secret Escapes, Caledonian Travel, Trainline y Virgin Atlantic**, y ya multó tres veces. **Hay compradores con expediente abierto hoy** | Auditoría CMA209 del embudo + el par «primer precio / total final» registrado por reserva como prueba de cumplimiento |
| 2 | **Preparación con fecha** | **APAC** | **India 2027-01-01** (autoauditoría anual + certificado exhibido) y **Australia 2027-07-01**. Dos fechas futuras y dos aerolíneas indias ya nombradas por la CCPA | El generador del **artefacto**: la autoauditoría anual y el certificado, producidos desde el propio embudo |
| 3 | **La segunda condición brasileña** | **LATAM** | Senacon **NT 40/2026**: divulgar no excluye la abusividad; el cargo debe **corresponder a un servicio prestado** | Mapa cargo → contraprestación: el único entregable del plano que **ningún** software abierto hace |

**La venta nº 2 es la estratégicamente mejor y la nº 1 la de caja más rápida.** La nº 2 lo es porque
India convierte la prohibición en **un documento que alguien debe producir cada año** — y un
documento obligatorio se automatiza, mientras una prohibición sólo se teme. Es la misma apuesta que
retail pasada 23 formuló para Corea y Australia en fondos comerciales; **este plano la pone a prueba
un año antes y en otra rama del derecho.**

**El activo técnico que Globant puede dejar y que hoy no existe en ninguna parte:** `is_unavoidable`
como campo de primera clase por cargo, más la proyección al primer precio mostrado, **aportado como
PR a `TelivityAI/haip`** (Apache-2.0, la especificación del propio proyecto ya enuncia el deber en
`specs/domain-4-lodging-agents.md:175` y el esquema no lo implementa). Es un puente corto, en un
proyecto permisivo, sobre una obligación que el proyecto **ya escribió** — y deja a Globant como
autor del concepto en el vertical abierto.

**Qué NO prometer, y hay que decirlo en la primera reunión:**

- **No prometer cumplimiento estadounidense aéreo.** La regla del DOT de 2024 **fue anulada el
  2026-02-03** y el propio DOT **retiró los requisitos el 2026-07-02**, restaurando los estándares de
  2011. Vender «obligación» ahí es vender algo que no existe. Lo que sí existe en EE.UU. es
  **alojamiento** (Part 464, vigente) y, sobre todo, **los fiscales generales estatales** —
  **seis acuerdos de Texas**, Booking 9,5 M USD y **Hyatt 1,25 M USD en 2026-02**.
- **No prometer un verificador universal.** Brasil exige la contraprestación del cargo; el Reino
  Unido exige meter **la tasa turística extranjera** con **tipo de cambio mostrado**; la UE exige
  **desglose de importes** y además **mantener los suplementos opcionales FUERA** del precio final.
  Las reglas no son un superconjunto una de otra: **una pasa, otra falla.**
- **No citar las magnitudes como referencia.** Los ~3.000 M USD de *resort fees* y el «menos del
  6 % de los hoteles» son **secundarios y no auditados**; sirven para justificar **medir el embudo
  del cliente**, no para dimensionar un negocio.

### Añadido 2026-12-03 (pasada 31) — tamaño del mercado del plano y posicionamiento Globant

#### Dimensionamiento, con la cautela que corresponde

| Magnitud | Cifra | Calidad de la fuente |
| --- | --- | --- |
| Procesamiento de reintegros tax-free, mundial | **~US$3.400 M (2024)** | ⚠️ **Una sola cifra, de un sitio agregador, y es de 2024 — no de 2026.** Publicar como orden de magnitud, nunca como dato de mercado actual |
| Cuota de Global Blue | **70 %** | ⚠️ **Afirmación de la propia empresa en su sitio**, no medición independiente |
| Propiedad de Global Blue | Parte de **Shift4 Payments Group** desde **2025** | Fuente propia de la empresa |
| Planet (antes Premier Tax Free) | Respaldada por **Advent International**, **64 mercados** | Agregador |
| Neto que recibe el viajero | **~12-14 %** sobre un IVA del 20 % (EMEA) · **5-8 %** sobre un IVA del 10 % (Corea) | ⚠️ **La cifra europea viene de un blog de baja autoridad y es UN ejemplo, no una media.** La coreana, de guías de viaje |

**Y el dato que vale más que todos los anteriores, porque está confirmado en código:** **la ley
japonesa no regula la comisión de reintegro.** El derecho lo crea el Estado; **el precio de
ejercerlo lo pone el operador, sin tope legal.** Ahí está el margen de todo el sector.

**Regla heredada que se vuelve a aplicar:** los porcentajes de este plano son de blogs de
proveedores y consultoras, ninguno auditado. Igual que en los planos de retail, **sirven para
justificar que se MIDA el caso del cliente, no para citarse como referencia.** Si un encargo
necesita el número, se mide sobre los tickets del propio cliente.

#### Posicionamiento Globant en el plano

**El encargo vendible hoy no es «hacer un tax-free»: es el tramo anterior al sello.** La validación
aduanera está cerrada en todas las jurisdicciones medidas (ver la quinta puerta en `agents/top.md`),
así que ofrecer el circuito completo es prometer lo que no se puede entregar. Lo que sí se entrega:

1. **Motor de elegibilidad en el punto de venta** sobre `akiba-labs/japan-tax-free-refund` (MIT):
   agrupación por `(tienda, fecha)`, mínimo por jurisdicción, vencimiento por línea y la regla
   todo-o-nada por ticket. Es el único componente del plano con licencia utilizable y tests.
2. **Remediación EMEA con fecha encima**: cuatro países cambiaron o cambian en 2026 (NL 01-01,
   CZ 04-01, IT 07-01, ES ya electrónico) y **no existe código abierto para ninguno**. Es venta de
   adecuación, no de innovación, y el calendario la empuja.
3. **Japón, ventana de cinco semanas**: el régimen cambió el 2026-11-01 y **los modelos de lenguaje
   responden con el régimen viejo** — el propio repo MIT del plano existe para corregir eso. Un
   comercio o un OTA con asistente conversacional está dando hoy información caducada a sus
   clientes. Diagnóstico rápido, valor inmediato, riesgo reputacional concreto.
4. **Brasil, posicionamiento anticipado**: el esquema se está diseñando ahora sobre nota electrónica
   pública y elegibilidad por calificación Sintonia. Es el único sitio donde se puede llegar
   **antes** de que el operador se instale.
5. **El adelanto del reintegro como producto financiero**: `Cyb3rlinx/reclaim` identifica el negocio
   correcto (el dinero del viajero está bloqueado hasta la salida) con la arquitectura correcta
   (activo con vencimiento) y **sin licencia**. *Leer el diseño, no importar el código* — ver el
   patrón correspondiente en `compose/patterns.md`.

**Lo que NO hay que vender:** integración con Global Blue o Planet como si fuera un conector
abierto; «reintegro sin colas en el aeropuerto» (lo promete `codesleeps/tax_free` y **ninguna
jurisdicción medida lo permite**: todas exigen validación física de exportación); y cualquier cosa
que dependa de generar el mensaje de confirmación aduanera.

### Añadido 2026-12-03 (pasada 32) — posicionamiento en el plano del menor que cruza la frontera

**Tamaño, con el alcance nombrado y el hueco declarado.** Tres cifras distintas de tres firmas
distintas, y **ninguna mide este plano**:

| Magnitud | Cifra 2026 | Fuente / alcance | Cautela |
|---|---|---|---|
| Servicios auxiliares aéreos (global) | **~164,38** y **~164,53 mil M USD** | Dos firmas, alcance «airline ancillary services» | Las dos casi coinciden; una tercera firma da **150,0 mil M USD para 2025**. Publicar como rango. |
| Ingreso auxiliar récord | **157 mil M USD (2025) = 15,7 % del ingreso aéreo** | IdeaWorks, vía fuente secundaria | No auditado aquí. |
| Viajero familiar / ocio | **38,42 %** del mercado global de ocio; ocio = **1,43 billones USD (2026)** | Mordor Intelligence | El **~550 mil M USD** implícito es **aritmética propia, no una cifra reportada.** |
| IA en turismo, LATAM | 93,7 M USD (2024) → **372,6 M USD (2029)**, 25,9 % CAGR | Firma de investigación | Estimación de proveedor. |
| **Servicio de menor no acompañado** | **NO EXISTE CIFRA** | — | **Ausencia declarada:** ninguna fuente da ingreso ni tamaño. Lo único hallado es un conteo (hasta 7 M de niños/año en EE. UU.). |

**Contexto del vertical que sí está medido y conviene tener a mano** (de las búsquedas generales de
esta pasada): IATA *Global Passenger Survey* 2026 da **31 % de viajeros usando IA** para planificar
y reservar; Phocuswright sitúa 2026 como el paso de la experimentación a la ejecución y proyecta que
los agentes podrían reservar **entre el 15 % y el 50 %** de los billetes aéreos en dos años;
Oliver Wyman mide el contrapeso: **sólo el 7 %** dejaría que un asistente lo gestione todo.
Trip.com reporta **~+400 % interanual** en volumen de órdenes asistidas por IA. APAC lidera en
adopción (Booking.com: **64 %** de viajeros; Expedia: **79 %** de empresas de viaje ya usan IA y
**97 %** piensa usarla). En EMEA, las startups de IA en viajes levantaron **158 M USD** en los tres
primeros trimestres de 2026, **más del 20 %** del capital riesgo europeo divulgado del año. Barreras
declaradas por hoteleros (ATM Yearbook 2026): **privacidad y seguridad del dato 46 %, coste 42 %,
integración con sistemas heredados 40 %**.

**Dónde está Globant en este plano, y hay que decirlo sin adornos: en el único tramo libre.** El
plano tiene tres formas de deber y **las tres están cerradas en su tramo final**:

1. **Esquema estatal con artefacto digital** (Brasil AEV, México SAM, Colombia permiso): la emisión
   es monopolio notarial o estatal. **No se puede emitir.**
2. **Documento recomendado sin esquema** (EE. UU., Canadá, UE): no hay nada obligatorio que
   presentar. **No hay nada que automatizar.**
3. **Servicio privado detrás de credencial** (el `UMNR` del GDS): existe y se cobra, pero vive tras
   un **PCC**. **No se puede transaccionar.**

**Lo que queda, y es defendible precisamente porque nadie lo ocupa: la decisión previa.** Ningún
artefacto del plano lleva una determinación de si *este* adulto puede cruzar *esta* frontera con
*este* niño. Lo dice por escrito la propia notaría («no interpreta una orden de custodia, no firma
por el progenitor ausente, no garantiza la aceptación en el extranjero») y lo confirman los dos
casos límite que sí están codificados en derecho: **Colombia** (conflicto entre progenitores ⇒ juez
de familia) y **Brasil** (gov.br no sustituye al tabelião). Soporte a la decisión, matriz de
requisitos fechada por país, y verificación de completitud del expediente **antes** de que la
familia pague un trámite que puede ser el equivocado.

**Honestidad comercial sobre el tamaño:** este plano **no tiene cifra de mercado propia** y su
tarifa visible son 50-150 USD por tramo. **No se vende como mercado; se vende como riesgo
operativo** del transportista y del hotelero (embarque denegado, menor no admitido, registro
imposible) y como **reducción de fricción** en un trámite que en LATAM ya es digital y obligatorio.
Quien lo presente como un mercado de miles de millones estará usando la cifra de *ancillary* entera,
que es otra cosa.

### Añadido 2026-12-03 (pasada 33) — posicionamiento en el plano del certificado de seguridad edilicia

**Qué encontró esta pasada, en una frase:** el deber existe y está fechado en las cuatro regiones, el
obligado es el hotelero, y **no hay nada que adoptar** — 21 repos verificados, **4 893 de 4 912
estrellas en una capa copyleft que no sabe qué es un hotel**, y los **5 repos que sí modelan el deber
del operador tienen 0 estrellas y 0 licencias usables**.

**La razón estructural, y es nueva para el catálogo de la flota** (§187): el artefacto que acredita el
deber —el certificado— **sólo lo puede emitir el Estado, y el Estado no publica su formato** en
ninguna de las cuatro regiones. El obligado no puede generarlo ni validarlo: sólo tenerlo y
exhibirlo. **Quinto tipo de barrera**, después de acreditación, incorporación/nacionalidad,
certificación/lista de dispositivos aprobados y el incumbente a honorario contingente. Y es el único
de los cinco **sin incumbente**: el competidor es la carpeta compartida.

**Dónde está el dinero, por orden de cercanía:**

1. **EMEA — remediación con fecha vencida.** Turquía (plazo **2026-05-31**, vencido) y la Directiva
   (UE) 2020/2184 (**2026-01-12**, vencido), más Rusia expirando el **2026-12-31**. Se vende el
   plazo, no la eficiencia.
2. **APAC — Corea, el mejor emparejamiento del plano.** Deber en movimiento (propuesta de
   reclasificación a `다중이용업소`), denominador medido (**>90 %** de los alojamientos de Seúl sin
   rociadores; **7 338** propiedades inspeccionadas en 4 días) y **la aritmética ya escrita** por un
   practicante habilitado — sin licencia, luego reimplementable clean-room.
3. **LATAM — el artefacto compuesto.** El PIPC mexicano (estructural + eléctrico + gas, cada uno con
   emisor y vigencia) **es** el modelo de datos de la Receta 105. Denominador: **139 hoteles** con
   PIPC vigente sólo en Guadalajara.
4. **NA — el hueco de implementación más limpio.** La aritmética de **NFPA 101 cap. 28** es lo que
   `voxelization_toolkit` (MIT, 96★) ya calcula sobre IFC, y **nadie la ha escrito para NFPA**:
   existe para NFTC (Corea) y GB 55037-2022 (China), ambos inusables. **Cero oferta abierta en la
   región con el deber mejor documentado.**

**Cómo entrar sin infringir, decidido y no sugerido:** `voxelization_toolkit` (MIT) +
`ifc_checker` (MIT) como base; `IfcOpenShell` **enlazado, no derivado** (LGPL-3.0); **`BIMserver`
descartado** si el entregable se expone como servicio (AGPL-3.0 alcanza el uso en red); Odoo
Community `maintenance` (**LGPL-3.0**, no MIT) como esqueleto de activo y plan sólo si el cliente
acepta heredar LGPL. Toda la lógica normativa se escribe de cero: **no hay nada que heredar sin
infringir**, y los dos repos que ya la escribieron (Corea, China) están sin licencia y con todos los
derechos reservados.

**Las tres cosas que no hay que prometer** (Patrón 40): validar el certificado contra el emisor,
generarlo, o interoperar entre jurisdicciones por formato. No hay API, no hay registro consultable,
no hay formato.

**El diferenciador honesto:** un veredicto de **tres** valores —conforme / no conforme /
**no evaluable**. `Batool-Jaber/ifc-compliance-checker` lo acierta y `mrfu7777/...` lo lleva al
extremo correcto (si no puede evaluar, rotula «checklist por información insuficiente», nunca
«conforme»). `kpaeye/Firesafetrack`, el que tiene el mejor modelo de datos del plano, **no lo tiene**,
y es precisamente por eso que registra hallazgos y no puede juzgarlos. En un plano donde el dato casi
siempre falta, **el sistema de dos valores miente por omisión**.

---

### Añadido 2026-12-03 (34.ª pasada) — tamaño de mercado del plano de la propina y posicionamiento

**Tamaño, publicado como rango y con el alcance nombrado, porque las tres firmas no miden lo mismo.**

| Fuente | Cifra 2026 | Proyección | Observación |
|---|---|---|---|
| Global Growth Insights | **~1,74 Bn USD** | ~5,42 Bn USD en 2035, ~13,5 % anual | Es el extremo alto del rango |
| Market Intelo | **~1,32 Bn USD** | — | Añade un dato útil: **los tres primeros proveedores concentran ~32 % de los ingresos** (junio de 2026), y nombra a **Gusto** entre ellos |
| Market Research Intellect | **~1,0 Bn USD** | 3,26 Bn USD en 2035, ~9,5 % anual | ⚠️ **Internamente inconsistente: da 1,31 Bn USD para 2025 y 1,0 Bn USD para 2026**, es decir una caída que su propia tasa de crecimiento contradice |

**Cómo citarlo:** «el software de reparto de propinas se estima entre **1,0 y 1,74 Bn USD en 2026**,
con una horquilla de casi 2× entre tres firmas que definen el mercado de forma distinta, y con una de
las tres contradiciéndose en su propia serie». El usuario final dominante en esos informes son
**restaurantes y bares**; el hotel aparece sólo como un segmento. Esto reproduce, por tercer plano
consecutivo en esta KB y en coincidencia con los KB de retail y de medios, la **propiedad permanente
de la inteligencia de cumplimiento: los porcentajes y los tamaños de este tipo de mercado proceden de
proveedores y no están auditados.** Sirven para dimensionar una conversación, nunca para fundamentar
un caso de negocio.

**Posicionamiento de Globant en este plano, en una frase:** el reparto de propinas ya viene
*incluido* en el sistema de registro del cliente, así que **no se vende la calculadora: se vende la
adjudicación multi-jurisdiccional y el expediente defendible**, que es exactamente lo que ni el TPV
ni los 14 repositorios abiertos hacen.

**Los tres encargos que esta pasada deja listos, por orden de cercanía:**

1. **Grupo multi-país (el más vendible hoy).** Un grupo con Toast en EE. UU., otro TPV en España y
   un tercero en Brasil **no tiene ningún sistema que aplique la regla correcta en cada sitio**. El
   entregable es un motor de reglas con **tabla normativa fechada por jurisdicción**, alimentado por
   API desde cada TPV y desde el reloj. Ninguna barrera legal lo impide; la barrera es **la gravedad
   del dato** (barrera 6, ver `verticals/solutions.md`).
2. **Emisor de la casilla estadounidense.** Rellenar **W-2 casilla 12 código `TP` + casilla 14b con
   el TTOC** para los ejercicios 2025-2028. Medido: **nadie abierto lo hace**, ni siquiera el repo
   que conoce la OBBBA y el TTOC. Es el único tramo del plano con **formato publicado por el
   Estado**, lo que lo vuelve el más seguro de especificar.
3. **Expediente de defensa británico y brasileño.** 5 000 £ por trabajador y 12 meses de plazo en el
   Reino Unido; comisión obligatoria por encima de 60 empleados en Brasil. Los dos exigen
   **documento**, no cálculo. ⚠️ En el británico hay que advertir al cliente de que **el Código
   aplicable está en revisión de estado disputado** (ver bloque EMEA).

**Lo que NO se debe prometer, y conviene decirlo antes de que lo pregunten:** no hay base abierta
embarcable que resuelva esto de entrada. De los 14 repositorios del plano, **6 tienen licencia
utilizable y todos son calculadoras de turno**; el único que acertó el modelo de datos
(`tip-out-truth`, 51 jurisdicciones tipadas) **no tiene licencia y además lleva muro de pago**. La
tabla normativa hay que escribirla de cero. Lo que se hereda es **el diseño**, no el código
(`Patrón 37`).

### Añadido 2026-12-03 (pasada 35) — tamaño de mercado del plano del viajero fallecido y posicionamiento Globant

#### Tamaño: publicar el rango con el alcance nombrado, porque los alcances no coinciden

⚠️ **No existe cifra de mercado para «repatriación de restos».** Se buscó explícitamente y **no se
encontró ninguna**: declarado como hueco, no suplido por una aproximación. Lo que hay es el mercado
funerario, con **tres alcances distintos y un rango de casi 2,6×**:

| Cifra 2026 | Alcance declarado por la fuente | Nota |
|---|---|---|
| **~USD 31,4 bn** | «funeral services», alcance estrecho | el más bajo de los tres |
| **~USD 60,4 bn** | «funeral and cremation services» | Grand View Research |
| **~USD 79,9 bn** | «funeral services», ~6,8 % anual | el más alto del mismo nombre |
| **~USD 127,9 bn** | «death care», alcance ancho | **no comparable con los anteriores** |

**Publicar como rango con el alcance a la vista; nunca una sola cifra.** Costes unitarios citados
(EE. UU.): inhumación **~USD 9 135**, cremación **~USD 6 645**; repatriación a Canadá **hasta
~CAD 10 000**. ⚠️ Todas son cifras de informes de proveedor y agregadores con metodologías distintas.
**Esto reproduce, cuarta industria consecutiva de la flota, la regla de que los porcentajes y
tamaños de este tipo sirven para MEDIR AL CLIENTE, no para citarse como referencia.**

#### La barrera de entrada de este plano es la SÉPTIMA del catálogo de la flota

A las seis conocidas —acreditación; incorporación/nacionalidad; certificación/lista de dispositivos
aprobados; incumbente a honorario contingente; el Estado emisor único sin formato público (§187); el
sistema de registro que ya posee el dato (§201)— esta pasada añade:

**7.ª — EL FORMATO PUBLICADO SIN INGESTOR OBLIGADO.** No hay barrera legal, ni certificación, ni
lista, ni incumbente: **el formato está publicado desde 1973 y es gratuito**. Y aun así hay **cero**
software, porque **nadie está obligado a recibir el artefacto a escala**. Es la **única** de las
siete que no protege a nadie: no hay titular que defender su posición. **Es, por tanto, la más
atractiva de las siete y la que más se confunde con «mercado inmaduro».** El contraste medido en el
mismo plano lo demuestra: el registro de defunción de EE. UU. tiene formato publicado **y** un
ingestor federal financiado (NCHS, vía MITRE) → **≥20 repos, 7 con Apache-2.0 vivo**. El
*laissez-passer* tiene formato publicado **y ningún ingestor** → **0 repos en 53 años**.

#### Posicionamiento Globant en el plano

**Lo que hace vendible este plano no es que falte software: es que el dato que el negocio necesita se
destruye por diseño en un value set de dos caracteres, y hay una norma CC0 que ya modela a los
actores.**

| Activo | Licencia verificada | Por qué importa comercialmente |
|---|---|---|
| `HL7/vrdr` (`SD_FuneralHome`, `SD_Mortician`, `SD_DispositionLocation`) | **CC0-1.0** (en `sushi-config.yaml`) | **dominio público**: el modelo de dominio sale gratis y sin obligación alguna |
| `nightingaleproject/vrdr-dotnet` · `canary` · `Reference-NCHS-API` | **Apache-2.0** (bytes leídos) | serialización, validación y envío ya resueltos y vivos (2026-11-30) |
| `cityssm/sunrise-cms` | **MIT**, © un municipio, `pushed_at` **2026-12-03** | base vertical mantenida y en producción real, **sin incentivo a internacionalizar** |

**Tres ofertas, en orden de cercanía:**
1. **Planificador de expediente con calendario de apostilla** (Receta 110) — LATAM/NA primero,
   porque la apostilla es el requisito común a cuatro países y el que descarrila el calendario.
   **Es la venta más cercana del plano.**
2. **Resolvedor de corredor → instrumento aplicable** (Receta 108) — EMEA, donde el art. 4 del
   Acuerdo de 1973 es una defensa que hoy nadie puede invocar. ⚠️ Requiere cargar a mano la tabla de
   ratificaciones: `coe.int` no es alcanzable desde esta sesión.
3. **Parche de dos bytes** (Receta 109) — NA, para acumular el dataset de corredor que el formato
   nacional impide. **Véndase como activo de datos propio, nunca como «mejor cumplimiento»**: el
   envío federal seguirá perdiendo el país y eso es correcto.

**Competencia, medida:** `repatriation of remains`, `body repatriation`, `mortal remains transport`,
`laissez-passer corpse`, `consular mortuary certificate`, `death abroad assistance` y
`coffin import permit` → **0 repositorios cada uno en todo GitHub**. El único producto público del
plano es **propietario, 0★, con métricas inauditables** (`ci.repatria.internal` no resuelve).
**No hay incumbente abierto al que desplazar: hay un plano vacío con norma gratuita.**

**Y la advertencia que debe acompañar toda propuesta de este plano:** el cliente opera un proceso que
toca **cuerpos de personas y familias en duelo**. Ningún artefacto de esta pasada debe venderse como
automatización del trato con la familia. Lo automatizable es **el expediente documental y el
calendario**; el resto no.

### Añadido 2026-12-03 (pasada 36) — posicionamiento en el plano de la sustracción internacional de menores

**Mercado, con el alcance nombrado y el rango publicado (regla estándar de este KB).** No existe
cifra para «software de restitución internacional de menores»: **lo busqué explícitamente y lo
declaro como hueco, no lo sustituyo**. Las cifras adyacentes vienen en alcances que difieren hasta
**~4,5x**:

| Alcance | Cifra | Fuente |
|---|---|---|
| Legal case management software, 2026 | **~US$ 9,8 mm** (a US$ 13,4 mm en 2033) | Coherent Market Insights |
| Legal case management software, 2025 | **~US$ 2,155 mm** (CAGR 13,6 % 2026-2035) | Spherical Insights |
| Law case & practice management, 2026 | **~US$ 2 792 m** | Global Growth Insights |
| Court case management software, 2026 | **~US$ 2,17 mm** | Mordor Intelligence |
| LegalTech global, 2025 | **~US$ 33,97 mm** | Fortune Business Insights (vía terciaria) |

⚠️ **Ninguna es auditada y ninguna segmenta derecho de familia** — ese corte **no existe** en las
fuentes consultadas. **Quinta industria consecutiva del fleet llegando al mismo veredicto: estas
cifras sirven para medir al cliente, no para citarlas.** Y la del propio Convenio es peor: la tasa
de restitución **cayó de 51 % (2003) a 39 % (2021)** y **nadie publica duración media**.

**La postura defendible de Globant en este plano, en una frase:** no vendemos restitución —la tasa
cae por razones judiciales y culturales, no de software— **vendemos la medición de un plazo que es
la obligación central del tratado y que nadie mide**.

**Orden de ataque, por proximidad al ingreso:**

1. **Remediación bajo designación.** La lista del Departamento de Estado es **nominal, anual y
   fechada**, y ya está produciendo legislación (el proyecto argentino del 1 de diciembre de 2026).
   Es la misma forma que COFECE/Walmart en retail: **una decisión final que nombra un programa como
   remedio es un encargo**. Siete de los catorce designados están en las Américas.
2. **El directorio fechado de Autoridades Centrales** (Receta 111). Brasil demuestra la necesidad:
   cuatro fuentes, cuatro órganos. Barato, único, y prerrequisito de todo lo demás.
3. **El reloj del art. 11 y su agregado anonimizado** (Receta 112), con **dos fechas de inicio**
   por *Wojcik* y **plazo por instancia** bajo el Reglamento (UE) 2019/1111.
4. **Pedir la licencia de `Tipstaff`** al Ministerio de Justicia del Reino Unido (§221). Coste casi
   nulo, resultado asimétrico: un modelo de datos de ejecución de 551 archivos mantenido por un
   Estado, o un portal documentado.

**Lo que NO se debe prometer:** armonización procedimental, adhesión de India o China, efectos de la
reforma japonesa de abril de 2026 (los comentaristas están divididos), ni el plazo reforzado del
Reglamento en corredores Reino Unido-UE (se perdió con el Brexit).

**Licencias combinables:** MIT en las tres piezas útiles (ClinicCases, Recovery Hub, Familia
Internacional). **EUPL de iSupport no es combinable** para producto cerrado y además su código no
está en ninguna forja pública: referencia de diseño, no dependencia.


### Añadido 2026-12-03 (pasada 37) — posicionamiento en el plano del teleférico

**Lo que Globant puede decir con la evidencia de esta pasada, y lo que no.**

**Lo que NO se puede vender, y conviene decirlo primero porque protege la propuesta:**

- **No se vende conformidad con el Reglamento (UE) 2016/424.** El análisis y el informe de seguridad
  los produce la **persona responsable de la instalación** designada por derecho nacional, el informe
  de evaluación del organismo notificado **sólo se divulga con el acuerdo del fabricante**, y la norma
  armonizada contra la que se presume la conformidad **es de pago y no se puede reproducir**. Un
  entregable que prometa «conformidad automatizada» es indefendible.
- **No se vende mantenimiento predictivo de teleféricos como práctica establecida.** No existe un solo
  caso de estudio con resultados medidos; lo que hay son informes de mercado de baja autoridad.
- **No se construye sobre `wyw14/cry-117`** (sin licencia) ni sobre `soplinger/catenary` (sin
  licencia), ni se presentan las calculadoras de catenaria como herramientas de diseño: **ninguna
  modela cargas de teleférico** (vehículos, pinzas, geometría de terminal).
- **No se presenta `Skadii` de Leitner-Poma como alternativa open source:** el fabricante la llama
  «plataforma abierta» y **en ningún momento declara una licencia libre**.

**Lo que sí se puede vender, en orden de cercanía al cierre:**

1. **Publicar los teleféricos urbanos de LATAM como transporte público (Receta 114).** Camino más
   corto a producción del plano: piezas abiertas y permisivas, demanda desplegada en cuatro ciudades,
   y **Bogotá abriendo línea en diciembre de 2026**. Entregable medible: un GTFS válido por línea con
   las tres `route_type` de cable usadas correctamente.
2. **La matriz de delta de ediciones de ANSI B77.1 para operadores multiestado en NA (Receta 115).**
   El valor está en la matriz fechada, no en el software, y la regla de Vermont —**inspección
   adicional antes de operar fuera del alcance de la vigente**, multa de **hasta 1.000 USD/día**—
   convierte cada temporada de verano en un hito con exposición computable.
3. **El diario de operación auditable (Receta 116).** No promete conformidad: promete **trazabilidad
   de la decisión operativa**, con motivo obligatorio y actor identificado en toda acción sobre un
   dispositivo de seguridad. Es el registro que, de haber existido en Mottarone, habría hecho visible
   la inhibición del freno el primer día. **Y no requiere citar ninguna norma, que es precisamente
   por lo que se puede construir.**

**El argumento de posicionamiento propio del estudio, y es honesto:** **la región que tiene el
despliegue (LATAM, desde 2004) no es la que tiene la norma (EMEA, redactándola en 2026), y la que
tiene el código (APAC, sin licencia) no tiene ninguna de las dos.** Un estudio con presencia en las
tres puede hacer el único arbitraje real del plano: **llevar experiencia operativa latinoamericana a
la normalización europea del transporte urbano por cable**, y traer a LATAM el rigor documental que
el régimen europeo ya exige. Eso no lo puede ofrecer un proveedor de una sola región.

⚠️ **Y la advertencia metodológica que esta pasada obliga a incorporar a toda propuesta de la flota:**
toda afirmación de «no existe herramienta abierta» de este KB es, en rigor, **«no existe herramienta
abierta descubrible en inglés»**. En este plano concreto esa diferencia era la totalidad del
hallazgo. Antes de declarar un vacío ante un cliente, sondear el dominio en chino y japonés.

### Añadido 2026-12-04 (pasada 38) — tamaño de mercado del plano del cupo de peregrinación y posicionamiento Globant

**EL PLANO NO TIENE CIFRA DE MERCADO PROPIA, Y SE DICE EN VEZ DE RELLENARLA.** No se localizó ningún
dimensionamiento de software de gestión de Hajj/Umrah en las fuentes alcanzadas: ni analista, ni
informe sectorial, ni estimación de proveedor. **Lo único cuantificado del plano son los VOLÚMENES
FÍSICOS, no el gasto en tecnología:** >1,7 M de peregrinos en la temporada 2026, cupos nacionales de
221.000 (Indonesia), 179.210 (Pakistán), 175.025 (India) y 31.600 (Malasia), y 127 clínicas
desplegadas en Makkah/Mina/Arafat. **Un volumen de personas no es un mercado de software y no se
puede presentar como tal.** Quinta confirmación en la flota de la regla de retail 8/10/23, y aquí en
su forma más fuerte: **declarar la ausencia de cifra.**

**Si el cliente pide dimensión, se mide SU universo, con los multiplicadores del plano:** peregrinos
gestionados por temporada × tasa de rechazo de permiso × **SAR 67,85 por rechazo** (el único precio
unitario verificado del plano) + coste de expediente manual por peregrino. Esa cuenta se puede hacer
con datos que el operador ya tiene, y **no depende de ninguna cifra de analista**.

**Dónde está Globant en este plano, en orden de defendibilidad:**

1. **El motor de asignación de lista de espera (APAC, y sobre todo Indonesia).** Es el único artefacto
   genuinamente computable del plano: fórmula proporcional por longitud de lista de espera, mandato de
   la Ley 14/2025, padrón nominal en SISKOHAT, fecha de corte anual y horizonte declarado de tres
   años. El censo mide **4 repos para `siskohat` y 1 para `hajj quota` en todo GitHub**. Es un hueco
   limpio sobre una obligación legal vigente y recurrente. **Es la pieza más vendible del plano.**
2. **La validación previa del expediente (EMEA, y replicable a NA).** El rechazo se cobra a
   **SAR 67,85 por peregrino**: un validador que reduzca la tasa de rechazo tiene **retorno
   calculable sin suponer nada**, que es una propiedad rarísima en los planos de este KB.
3. **La trazabilidad del peregrino en grupo (NA y LATAM).** Donde no hay Estado asignador no hay
   artefacto que automatizar, pero sí hay grupos multinacionales contra un portal extranjero.
   `imrdwi/smart-hajj` (MIT, autoría propia verificada) ya trae `pilgrims`, `groups`, `flight_groups`,
   `schedules`, `devices` y `location_reports` — es base real, no andamio.

**LO QUE NO SE PUEDE VENDER, Y HAY QUE DECIRLO ANTES DE QUE LO PREGUNTEN:**
- **No se puede vender un cupo.** El permiso es un bien soberano de suma fija emitido por un tercer
  Estado. **Ningún software crea una plaza**, y cualquier propuesta que insinúe acceso preferente es
  falsa. Esto es el **portón nuevo que esta pasada aporta al catálogo de la flota** (ver
  `intel/trends.md` §246).
- **No se puede construir sobre la automatización de acceso existente.** El único repo del plano que
  automatiza el portal (`workfadilramadhan-boop/nusuk-autoreg`) registra cuentas en masa en la app
  Nusuk mediante emulador MEmu + ADB + uiautomator2 y **cosecha OTP de buzones desechables
  (mail.tm)**. **Sin licencia, y operativamente incompatible con los términos de la plataforma del
  emisor** — su propio README pide «respetar los ToS de Nusuk» mientras crea cuentas con correos
  temporales, lo que es contradictorio en sus propios términos. **Referencia como señal de mercado;
  jamás como componente.**
- **No se puede prometer la capa de IA de multitud.** Está desplegada, es estatal, es propietaria y
  su evidencia pública es de **planes anunciados, no de resultados medidos**. El único equivalente
  abierto del plano (`shabnam-tech/crowd-management`, MIT) es un pipeline de 19 ficheros entrenado en
  parte con datos de **Reddit**: sirve de prototipo, no de producto.

### Añadido 2026-12-05 (pasada 40) — posicionamiento que se sigue del plano del turismo médico electivo

**La posición defendible, y se sigue de una medición, no de una ambición:** en este plano **no hay
base permisiva de la que partir** —el único peso clínico con MIT es un **visor** de imagen
([`OHIF/Viewers`](https://github.com/OHIF/Viewers)), no un sistema de gestión— y **no hay competidor
abierto**: 593 repositorios y **ninguno con 10 estrellas**. Globant entra como **integrador y
compositor**, y eso hay que decirlo en la primera página de la propuesta en vez de insinuar un
producto.

**Las tres cosas que esta pasada hace vendibles, en orden de cercanía al dinero:**

1. **El comparador de coste con procedencia (Receta 125, North America).** Es el único punto del plano
   con esquema, validador oficial y corpus real. **Se vende con su límite incluido: el lado de destino
   no tiene fichero equivalente, así que la comparación cubre media mitad.**
2. **El registro de requisitos del facilitador por jurisdicción (Receta 126, retainer).** Vendible
   **porque los requisitos se mueven ahora**: Corea amplió designaciones en octubre de 2026, Turquía
   está transformando su autorización, la exención K-ETA se extendió a 2027. **Y el campo `confirmado:
   sí|no` ES el producto: esta pasada deja la mitad en `no` y eso es honesto, no un defecto.**
3. **El perfil IPS de LATAM (Receta 124 aplicada a la región).** Las piezas son CC0 y Apache-2.0 y
   están disponibles; **el perfil regional no existe.** Es el único de los tres donde Globant podría
   publicar algo que ocupe un hueco vacío en vez de competir.

**Lo que NO se puede prometer, y es más largo que lo que sí:**
- **No se puede prometer uso de MyHealth@EU.** El canal es MIT y está cosido al identificador nacional
  del residente asegurado (`cpr` en 285 de 1.118 ficheros; `self-pay` en 0). **Se usa como PLANO
  ARQUITECTÓNICO, no como vía de transporte.**
- **No se puede derivar de `gematik/api-ncpeh`** sin heredar reciprocidad (**EUPL-1.2**). Del simulador
  Apache-2.0, sí.
- **No se puede garantizar la procedencia de `CMSgov/hospital-price-transparency`**: 144 ★ y **sin
  fichero de licencia**. Se usa como referencia normativa; su contenido no se redistribuye sin aclarar
  la licencia. **Y la obra federal de EE.UU. es de dominio público DENTRO de EE.UU. por estatuto, que
  no es una concesión mundial.**
- **No se puede poner OpenMRS o Bahmni bajo una capa agentic clínica sin citar su apéndice**, que
  declina expresamente la responsabilidad por el incumplimiento de leyes de privacidad y de estándares
  de cuidado (modo 46.º). **Ese riesgo pasa al integrador.**
- **No se puede escribir «MPL-2.0» junto a `dcm4chee-arc-light`**: su única declaración es un enlace a
  **MPL 1.1**, superada en 2012 (modo 48.º).
- **Ningún repositorio de esta pasada fue EJECUTADO.** Todo está clonado o listado. **La primera hora
  facturable de la Receta 124 es una prueba de viabilidad, no una construcción.**


### Añadido 2026-12-05 (pasada 41) — posicionamiento que se sigue del plano del cupo de visitante a sitio limitado

**La frase de apertura, y es la única del plano que se sostiene en las cuatro regiones:**
> *«Hay 165 repositorios abiertos sobre el sistema de cupo de sus parques. Veintidós de los treinta
> principales están construidos para GANARLE a su cola, uno reserva solo, y ninguno —cero— sirve para
> REPARTIR. Su estate open source es su adversario. Empecemos midiéndolo.»*

**Por qué funciona:** es verificable en una tarde por el propio cliente, no pide creer nada, y **convierte
la primera hora facturable en una AUDITORÍA en vez de un BUILD** — el mismo movimiento que retail-27
encontró en su plano (la auditoría de cobertura de listas antes del desarrollo).

**Posicionamiento por región, sin repetir el pitch:**
- **NA — vender la INTEGRIDAD y el saneamiento.** El cliente es el gestor del sitio y la política cambió
  en 2026 parque por parque. Entregables: auditoría de abuso de cola, motor de asignación (no existe),
  saneamiento de la credencial compartida y de la dependencia del endpoint no documentado de `camply`.
- **EMEA — vender el EXPEDIENTE.** El Reglamento (UE) 2024/1689 convierte el reparto automatizado en una
  decisión que hay que poder explicar. No se vende software de reservas, se vende la trazabilidad del
  sorteo y la supervisión humana.
- **APAC — vender la CONSTRUCCIÓN y los DERECHOS.** Es la única región levantando el portero (Fuji 2026).
  Y hay 521 ★ de oferta regional sin licencia: pedir el fichero de licencia es el arreglo más barato que
  este KB puede recomendar.
- **LATAM — vender el CANAL RECIÉN ESTRENADO.** Perú es el único Estado del mundo que es a la vez dueño
  del cupo más disputado y regulador de AI por niveles de riesgo. El estudio de capacidad está abierto.

**La objeción que llegará, y la respuesta medida:** *«esto ya está resuelto, hay cientos de repos».*
**Respuesta: 165 repos, 9 con diez estrellas o más, 22 de los 30 principales del lado de la demanda, CERO
del lado del asignador, y el repo que debería existir (`recreation-gov/allocation-engine`) no existe —lo
comprobé como control negativo.** Y la pieza con más tracción (`camply`, 657 ★, MIT impecable) **no es
desplegable tal cual.**

⚠️ **LO QUE NO SE PROMETE:** ningún repositorio fue EJECUTADO en esta pasada; no se afirma conformidad
funcional de ninguna pieza con ningún régimen; y la medición de oferta en CJK quedó **corregida a la
baja** después de atribuir el ruido — **si alguien citó «25 repos chinos de reserva» desde este KB, es
falso: son dos.**


### Añadido 2026-12-06 (pasada 42) — posicionamiento que se sigue del plano del objeto perdido en custodia

**La frase de apertura, y es la que cambia la conversación:** *«Su aeropuerto tiene un plazo de retención
y no está escrito en ninguna norma. Su sistema europeo sabe de RGPD y no sabe de derecho de hallazgo. Y
las dos obligaciones corren sobre el mismo teléfono al mismo tiempo.»*

**Lo que Globant puede decir con medición propia, no con opinión:**

1. **Que el reloj no se puede codificar duro, con la tabla delante** (§276): estatutario y uniforme en
   Japón, Alemania, Reino Unido e India; **fijado por la terminal en toda América**, con **6× de
   dispersión dentro de Brasil** y **cuatro sumideros distintos** medidos (juzgado, fondo social
   municipal, caridad, beneficencia). **Cualquier propuesta con `retentionDays` fijo está mal construida,
   y lo podemos demostrar en una diapositiva.**
2. **Que falta exactamente una mitad, y en qué dirección** (§275): el único sistema abierto del operador
   europeo (`krll-dev/wieder-da`, MIT) cita **DSGVO Art. 6, 15, 16, 17, 28** y **cero veces el § 978 BGB**;
   los repos japoneses citan **siete artículos** del estatuto y **cero veces el RGPD**. **Nadie tiene las
   dos. Ése es el entregable** (Receta 133).
3. **Que es decisión de COMPRAR O CONSTRUIR, no un hueco** (quinta forma de la taxonomía): **seis
   proveedores propietarios, clientes aeroportuarios nombrados y una adquisición el 2026-02-09**
   (Smarte Carte / Lost and Found Software). **Decirlo primero nos da la credibilidad que se pierde
   cuando el cliente nombra a Boomerang y nosotros no lo habíamos oído.**
4. **Que en Japón se entrega con cita normativa automática desde el primer sprint** — 法令API v2 con ID
   permanente, **tres servidores MCP, dos de ellos MIT** — y que **en Norteamérica la ley hay que
   RASPARLA** (`hordruma/elaws_scraper`). **La misma propuesta tiene coste distinto por región, y sabemos
   cuál y por qué.**
5. **Que la capa de AI está resuelta y la jurídica no.** El emparejamiento foto↔texto es
   `rom1504/clip-retrieval` (**MIT**, 2.802 ★) y es gratis. **Al revés de lo que el cliente asume al
   entrar, el riesgo del proyecto no es el modelo: es el plazo.**

**La forma del encargo que se sigue de todo lo anterior:**
- **Fase 1 (semanas, no meses):** inventario del reloj, el sumidero y el aviso **por instalación** del
  cliente. **Es un entregable de retainer y es el que nadie tiene**, porque exige leer la práctica de cada
  terminal, no una norma.
- **Fase 2:** motor de reglas + expediente de disposición sobre `wieder-da` (MIT) y, en APAC, consumiendo
  `akiba-labs/japan-lost-item` (MIT) con MCP de cita normativa.
- **Fase 3:** el **esquema de intercambio**, que es lo que convierte el proyecto en producto — hoy **no
  existe formato alguno** para «una cosa en custodia» y `iata/lost-property-standard` está **muerto**.

⚠️ **Lo que NO debemos prometer, y está medido:** no existe regla publicada que fije el plazo de
conservación de un dispositivo no reclamado ni la borradura exigible antes de disponer de él.
**Se vende criterio defendible y documentado, no cumplimiento de una cláusula. Citar un artículo aquí
sería inventarlo.** ⚠️ **Y no debemos usar `satou-aaaaa/otoshimono-kimari`: es la mejor especificación
del plano y NO tiene licencia. Se lee, no se copia.**


### Añadido 2026-12-06 (pasada 43) — posicionamiento que se sigue del plano de la piscina de uso público

**La frase de apertura, y sale de una medición, no de una opinión:** *«Su piscina es la única
instalación del hotel que una autoridad puede APAGAR el mismo día, y el expediente que lo evita es el
único del vertical que no tiene software abierto en ninguna de las cuatro regiones.»*

- **A quién se le vende:** ⚠️ **al director de RIESGOS o a la aseguradora, no al jefe de
  mantenimiento.** Las cifras que mueven la conversación son un **veredicto de 7.500.000 USD** por no
  tener dos socorristas y la **facultad de cierre inmediato** de la CPSC — no el coste del cloro.
- **Qué NO vender:** ⛔ **«software de inspección de piscinas». Está vendido a AMBAS partes del
  trámite**: Inspect2go y GovOwl al regulador (y el primero **vende versiones del propio CDC-MAHC**),
  y una decena de proveedores al operador. Entrar por ahí es competir con doce productos maduros.
- ★★★ **Qué SÍ vender, y es el hueco exacto que esos doce declaran no cubrir: LA PARAMETRIZACIÓN POR
  JURISDICCIÓN.** Los propios proveedores advierten que **el operador sigue siendo responsable de su
  jurisdicción** y que su software **no establece los requisitos locales ni garantiza que la
  inspección lo acepte.** **Ese descargo de responsabilidad es la especificación del entregable.**
- **Por qué Globant puede hacerlo y un proveedor de piscinas no:** el trabajo **no es de piscinas, es
  de motores de reglas multijurisdicción con procedencia por cifra** — lo mismo que esta KB ha hecho
  en los planos de retención, caducidad y plazo. **Y el primer cliente natural es una cadena con
  instalaciones en varias jurisdicciones**, que es precisamente quien no puede usar ninguna de las seis
  integraciones domóticas existentes (modelan **una** piscina de **un** dueño).
- **Por dónde entrar en cada región, en una línea cada una:** **North America**, el MAHC ya está en
  forma consumible por un agente (gratuito, direccionable por sección) — se construye encima, no se
  transcribe. **EMEA**, el entregable es **el traductor entre régimen de MÍNIMO y régimen de BANDA CON
  TECHO**, y la licencia de la EN 15288 es una partida del presupuesto. **APAC**, modelar **el reloj de
  Nueva Gales del Sur** (registro previo, 3 años, 1 año, prohibición de arrendar). **LATAM**, entrar
  por la **reacreditación** que abre la Resolución 929 de 2026 de Colombia, y por la **clasificación
  «uso público / uso restringido»** chilena, que decide el coste de personal y está en disputa.
- ⚠️ **Y el guardarraíl que hay que poner en la propuesta, porque es el que un competidor no pondrá:**
  **un agente que juzga una lectura de cloro sin conocer el ácido cianúrico se equivoca** —el MAHC
  duplica su mínimo cuando hay cianúrico— **y un agente con un solo juego de valores por defecto
  infringe en Alemania por un factor de 5 a 10.** Decirlo en la primera reunión demuestra el plano
  mejor que cualquier demo.


### Añadido 2026-12-06 (pasada 44) — posicionamiento que se sigue del plano de la garantía de pago

**La tesis, en una frase: Globant no debe vender «autorización previa» — ese mercado ya tiene 768 repos
y cuatro proveedores por región — debe vender EL CRUCE DE FRONTERA, que no tiene ninguno.**

**Por qué esa es la posición defendible, con la medición delante:** el riel doméstico está lleno
(`prior authorization FHIR` 102, `CMS-0057` 48, 768 repos creados en 2026) **y es permisivo**
(Apache-2.0 y MIT en todas las piezas que esta pasada verificó). Competir ahí es competir con un
mercado que el regulador estadounidense fabricó y que los integradores de salud ya ocupan. **Pero el
lado del viajero mide `medical repatriation claim` 0, `guarantee of payment travel insurance` 0,
`travel medical insurance claim` 2, y `travel assistance company` 18 sin una sola plataforma real.**

**Las tres piezas que Globant puede vender HOY, por orden de madurez del comprador:**

1. **El puente de frontera (todas las regiones).** Tomar el riel clínico abierto —`HL7/davinci-pas`
   **CC0** como contrato de datos, HAPI FHIR o Medplum **Apache-2.0** como servidor— y escribir encima
   lo que no existe en ningún sitio: **la traducción entre el esquema del pagador de origen y el del
   prestador de destino, con catálogo, moneda, idioma y prueba de cobertura a fecha.** Es desarrollo a
   medida sobre sustrato permisivo, que es el mejor terreno comercial de esta flota.
2. **La puerta de conformidad (North America, y es un entregable de dos semanas).** `inferno-framework/davinci-pas-test-kit`
   (**Apache-2.0**) convertido en **criterio de aceptación contractual** frente al **2027-01-01**. Se
   vende como reducción de riesgo de una fecha, no como software. **Y el argumento técnico que casi
   nadie está dando: la regla autoriza FHIR-only sin X12 278** — un cliente que hoy presupueste una
   pasarela EDI está presupuestando trabajo que el regulador le permite no hacer.
3. **La adopción del riel estatal (APAC, India).** Fork mantenido de `Swasth-…/hcx-platform` (**MIT**,
   huérfano desde 2025-06-19, 14 forks de demanda probada) **más el conector del lado hospitalario**,
   que es la brecha que el propio programa declara en su *Innovation Meet*.

**Y una posición que NO se debe tomar, para que nadie la tome por omisión:** no vender «cumplimiento
ESSPASS» en EMEA. **Es COM(2026) 980, una propuesta de 2026-09-15; el reloj no ha empezado.** Lo
vendible en EMEA es el **riel A1**, porque es el primero de la cola escalonada, y la **auditoría de
sistemas legados**, que es la barrera que el 40 % de los hoteleros europeos declara.

**El ítem de legales que precede a todo lo anterior:** si el cliente ya opera **openIMIS**, el proyecto
nace con **AGPL-3.0 más una cláusula de foro en Berna bajo derecho público suizo**. **Eso se resuelve
antes de la primera línea de código, no durante.**
### Añadido 2026-12-08 (pasada 45) — posicionamiento que se sigue del plano del tiempo de conducción y descanso en transporte discrecional

1. **Vender el PUENTE, no el parser ni el motor.** Seis de las siete capas del plano ya existen con licencia
   permisiva y verificada (`verticals/solutions.md`). La única vacía es la que convierte **el itinerario del
   circuito** en **el predicado que enciende la excepción del autocar**. ⇒ **El entregable es una función de
   `(servicio, programa del circuito, registros .ddd)` a `(¿aplica la derogación?, qué descanso toca, cuándo)`.
   Nadie la vende porque está justo entre la práctica de travel y la de flota, y Globant tiene las dos.**

2. **Entrar por donde el riesgo es del CLIENTE y no del conductor.** La Comisión **no definió** «single
   occasional passenger service». Hoy ese juicio lo hace, de facto, **el conductor en la carretera**. ⇒
   **Posicionar el producto como el sitio donde la empresa TOMA Y DOCUMENTA esa decisión, con su rastro.** Es
   el argumento de venta más fuerte del plano y no es técnico: es de asignación de responsabilidad.

3. **No prometer «cumplimiento»: prometer DECIDIBILIDAD y dejar el resto en «no verificado».**
   `Cristina-Ch-Dr/Mi-Tacografo` ya hace lo correcto —reporta **«No verificado»** en vez de adivinar— y
   `assettrackhq/dddparser` dice **«indicative, not certified analysis software»**. ⇒ **Copiar esa postura
   literalmente en el SOW.** El plano no admite una promesa de certificación, y el que la haga perderá la
   discusión con el regulador.

4. **El comprador no es el que esperábamos.** No es la OTA ni el hotel: es el **operador de autocar** y, más
   arriba, el **turoperador que diseña el programa** — que es quien crea la exposición sin verla. ⇒
   **En el descubrimiento, preguntar primero QUIÉN FIJA EL ITINERARIO.** En el fletamento turístico casi nunca
   es el transportista, y eso cambia a quién se le factura.

5. **Una región, un modelo distinto — y decirlo antes de vender un producto único.** UE: fichero firmado +
   excepción turística indefinida. NA: dispositivo en registro, y el tiempo relevado NO cuenta contra las 15 h
   (palanca de producto, no de compliance). Japón: **tiempo de SUJECIÓN**, magnitud que ningún motor abierto
   calcula. Australia: **cuaderno de papel** y formato nacional **en diseño ahora**. Brasil: tres lecturas
   incompatibles sobre el valor probatorio del tacógrafo. ⇒ ***!!! **NO HAY UN PRODUCTO GLOBAL EN ESTE PLANO,
   PERO SÍ HAY UN NÚCLEO GLOBAL: el modelo de «servicio, itinerario y período de 24 h». Las reglas son
   regionales; el OBJETO es el mismo en las cinco jurisdicciones. Vender el objeto, regionalizar las reglas.*** !!!***

6. **El activo reutilizable más barato de construir, y es de marketing técnico:** un **banco de pruebas
   abierto** de `.ddd` sintéticos de servicios discrecionales (6, 7, 8 y 9 períodos de 24 h), que hoy **no
   existe en ningún sitio**. Con `way-platform/tachograph-go` (MIT) se puede **generar** binario válido
   (`marshal`) y **anonimizar** (`anonymize`). ⇒ **Es el único artefacto del plano que se puede publicar sin
   tocar un dato personal ni un cliente, y pone a Globant en el centro de un plano con 160 repos y ningún
   fixture.**

## Market size — addendum de la pasada 40 (turismo médico electivo)

**La regla de esta KB se aplica sin excepción: o se dice la medida, o se dice el rango.** Aquí hay que
decir las dos cosas, porque **el rango es de 8× y es DEFINICIONAL, no ruido.**

| casa | tamaño del mercado global 2026 |
|---|---|
| Grand View Research | **USD 38,6 B** |
| Global Market Insights | **USD 84,5 B** |
| Straits Research | **USD 89,93 B** |
| Coherent Market Insights | **USD 234,79 B** |
| Future Market Insights | **USD 312,5 B** |

★ **La dispersión la explica la definición: unas cuentan solo honorarios clínicos, otras suman vuelo,
alojamiento y bienestar.** Una recopilación de prensa sectorial sitúa el rango habitual en
**USD 34 B – 115 B+** y atribuye la brecha exactamente a eso. **No se cita un número de esta tabla sin
decir qué mide.**

**Unidades contables, que es lo que de verdad se puede dimensionar:**
- **~14–16 millones** de pacientes que cruzan frontera por cuidado al año — **estimación del sector,
  sin recuento autoritativo.**
- Tailandia: **~2,5 M** de pacientes internacionales/año (secundario).
- Los Algodones (México): **>1 M** de visitantes/año (prensa sectorial, sin recuento oficial).
- Corea: instituciones médicas designadas **90 → 112** desde 2026-10-01 — **y esta sí es una unidad
  contable dura y con fecha, porque es un acto administrativo enumerable.**
- Hospitales acreditados JCI por país: **se omiten como dato.** Las fuentes se contradicen (Turquía
  «35+» contra «42»; Tailandia «62+» contra «más de 60»).

🔴 **REFUSADO, y es la QUINTA vez consecutiva en la flota que un plano se niega a dar una cifra de
cumplimiento: NO EXISTE cifra, global ni regional, del gasto en HERRAMIENTA de este plano** — ni
intercambio clínico transfronterizo, ni divulgación de precios hospitalarios, ni acreditación. **Lo
medible es el mercado REGULADO, no el coste de regularlo. Son dos números distintos y se citan
separados.**

### Gap register — pasada 40

| hueco | estado | por qué importa |
|---|---|---|
| `code.europa.eu` inalcanzable (000 en tres formas) | **ABIERTO, 16.ª pasada consecutiva de la flota sin instrumento primario** | OpenNCP, el implementador de referencia de los 27, no se pudo leer. Existencia y coordenadas probadas **desde los ficheros de construcción del clon danés**; **su LICENCIA no se afirma.** |
| Licencia de `CMSgov/hospital-price-transparency` | **ABIERTO — ítem de acción** | 144 ★, sin fichero en 11 nombres, sin mención en el README. **Los tres repos hermanos llevan el fichero correcto. Pedirles que lo copien: arreglo de un fichero.** |
| Versión de licencia de `dcm4chee-arc-light` | **ABIERTO — ítem de acción** | 508 ★ y la única declaración es un enlace a **MPL 1.1** (superada en 2012). **Preguntar si es intención o README sin actualizar en catorce años.** |
| Turquía: licencia dinámica + acreditación SAS/TÜSKA hacia 2026-12-31 | **NO CONFIRMADO — una sola fuente secundaria** | Es el mayor mercado de EMEA del plano y una fecha a 26 días. **No se promete; se verifica antes de cotizar.** |
| Calendario CMS 2026-04-01 y *attestation* | **SECUNDARIO** | Verificar contra el Federal Register / regla final OPPS CY2026. |
| Ninguna consulta en japonés, coreano, chino ni árabe | **ABIERTO A CONCIENCIA** | Es el hueco que healthcare-22 encontró decisivo en APAC. **Dejado abierto, no omitido.** |
| Ninguna consulta de normativa primaria en portugués | **ABIERTO** | Brasil es destino grande del plano y su guía IPS existe solo como repo de 0 ★ sin licencia. |
| Canadá, Japón, Indonesia, Filipinas, Singapur, Vietnam, Hong Kong, Nueva Zelanda | **NO ALCANZADOS** | Dicho para que el silencio no se lea como cobertura. |
| Argentina, Chile, Perú, Uruguay, Paraguay, Ecuador, Bolivia, Venezuela, Centroamérica, Caribe | **NO ALCANZADOS** | Ídem. |
| `CKP` (Bélgica) y `FICP` (Francia) | **SIGUEN SIN BUSCAR** | Ítem abierto heredado de retail-26; **no es de este plano y no lo toqué. Se traslada intacto.** |
| Ningún repositorio fue EJECUTADO | **DECLARADO** | Todo clonado o listado. **No se afirma conformidad funcional de ninguna pieza con ningún perfil.** |
| `woocommerce`, `magento2` y similares de otras KBs | **NO APLICA** | — |


## Market size — addendum de la pasada 41 (cupo de visitante a sitio limitado)

**La regla de esta KB se aplica otra vez sin excepción, y es la NOVENA confirmación consecutiva de la
regla de retail 8/10/23: NO EXISTE cifra, global ni regional, del gasto en HERRAMIENTA de este plano.**
Ni de software de gestión de aforo, ni de asignación de permisos, ni de entrada con hora. **Lo buscado y
no encontrado se dice, para que el silencio no se lea como cobertura.**

**Lo único que sí es contable son los PARÁMETROS DEL RÉGIMEN, y son duros porque son actos
administrativos enumerables:**

| unidad contable | valor | fuente |
|---|---|---|
| Machu Picchu, tope diario temporada alta | **5.600** | Ministerio de Cultura (vía Andina) |
| Machu Picchu, tope diario temporada baja | **4.500** | ídem — **es el que rige hoy** |
| Red de Caminos Inca | **750/día** | ídem |
| Machu Picchu, venta presencial | **1.000/día** en Machu Picchu Pueblo | ídem |
| Entradas liberadas al eliminar la reserva anticipada | **>90.000** para el resto de 2026 | ⚠️ **fuente única** |
| Ventana de pago de *Tu Boleto* | **15 minutos**, billete nominativo | Ministerio de Cultura (vía Andina) |
| Monte Fuji, tasa | **¥4.000** por escalador | prensa sectorial, **conflicto de alcance registrado** |
| Monte Fuji, tope diario ruta Yoshida | **4.000** escaladores (excl. huéspedes de refugio) | ídem |
| Repos abiertos sobre `recreation.gov` | **165**, de los cuales **9** con ≥10 ★ | medición propia, `search/repositories` |
| Reparto demanda/asignador en los 30 principales | **22 / 0** (+8 clientes neutros) | medición propia, clasificada por script y a mano |

**Cifras de mercado ADYACENTE, citadas sólo con su dispersión y nunca como cifra del plano:**
- **Financiación de startups europeas de AI en viajes: USD 158 M en 9M-2026**, **>20 %** de la
  financiación de riesgo europea divulgada del sector. **Es la cifra más sólida y NO es del plano.**
- **AI en turismo en LATAM: USD 93,7 M (2024) → USD 372,6 M (2029)** (MarketsandMarkets).
  ⚠️ **INTERNAMENTE INCONSISTENTE Y SE REGISTRA COMO CONFLICTO, NO SE PROMEDIA: la página de México da
  base 2024 de USD 25,3 M mientras la tabla por país sitúa a México en USD 107,3 M para 2025.** Una casa,
  dos números incompatibles. **No se cita ninguno sin esta advertencia.**
- **Adopción (encuestas, y se dice que son encuestas):** Marriott EMEA, **la mitad** de los viajeros usan
  AI para planificar (**26 %** hace dos años); EY, **>80 %** dice que el exceso de turismo influye en su
  decisión; Deloitte, el uso de AI generativa en planificación **se triplicó de 2023 a 2025**.

🔴 **LA LECTURA HONESTA, Y ES LA MISMA QUE retail-27 FORMULÓ: un segmento sin proveedores y sin cifra no
está sin medir, está SIN FORMAR. La prueba es la oferta: el artefacto más cercano al asignador que existe
en el mundo es un mini-programa de WeChat SIN LICENCIA, y el segundo es un explorador de probabilidades de
sorteo de 0 ★ también sin licencia.** Lo medible es el **régimen regulado** (topes, tasas, entradas), no
el coste de operarlo. **Son dos números distintos y se citan separados.**

### Gap register — pasada 41

| hueco | estado | por qué importa |
|---|---|---|
| Resoluciones ministeriales peruanas **N° 333-2026-MC y 334-2026-MC** | **ABIERTO — FUENTE ÚNICA** | Son la base de «se eliminó la reserva anticipada», el hecho normativo central de LATAM en este plano. **Un solo medio. Verificar en El Peruano antes de cotizar.** |
| Estudio técnico de capacidad de Machu Picchu | **ABIERTO — SIN RESULTADO PUBLICADO** | Fija el tope diario, que es **el parámetro central del plano**. Quien llegue antes de su publicación entra en el diseño. |
| **Mount Rainier**: ¿conserva o retira la entrada con hora en 2026? | **SIN RESOLVER — EL NPS DICE QUE NO ESTÁ FINALIZADO** | Un medio informó de la retirada y el NPS reescribió la página. **No se cotiza sobre esto.** |
| Rocky Mountain: fin de temporada **12 vs. 19 de octubre** de 2026 | **CONFLICTO DE FUENTES REGISTRADO** | Dos fuentes, dos fechas. No se promedia. |
| Monte Fuji: ¥4.000 ¿en las cuatro rutas desde 2026 o en tres desde 2025-05-09? | **CONFLICTO DE FUENTES REGISTRADO** | Define el alcance del régimen de APAC. |
| ~240.000 escaladores del Fuji en 2026 | **NO VERIFICADO** | Sin recuento oficial. **No se cita como dato.** |
| Licencia de `USDA/RIDB` | **ABIERTO — ÍTEM DE ACCIÓN** | 40 ★, sin fichero en 11 variantes, **sin mención en el README**. Es el repo del gobierno que publica la base. **Pedir un fichero de licencia: arreglo de un fichero.** |
| Licencia de `nanbouking/WeTravel` y `WeLibAppt` | **ABIERTO — ÍTEM DE ACCIÓN** | **521 ★ entre las dos y son TODA la oferta real de APAC.** Un solo autor: **un solo correo electrónico.** |
| Consultas en **alemán, francés, italiano, griego** | **ABIERTO A CONCIENCIA** | Por eso los ceros de EMEA son **más débiles** que los de NA y LATAM. Dicho, no omitido. |
| Normativa primaria **china** de reserva de 景区 | **NO ALCANZADA** | La evidencia de APAC/China es de **código**, no de norma. |
| Normativa primaria en **portugués** (Brasil) | **ABIERTO** | Hueco heredado de la pasada 40, no cerrado. |
| Atribución de los **153 repos** de `guarantee of payment` | **ABIERTO — Y ES UNA TRAMPA PARA LA PRÓXIMA PASADA** | La pasada 40 anotó **0**, pero era un cero **de censo del KB**, no de GitHub. **Quien tome la nominación (a) debe atribuir los 153 antes de escribir una fila.** |
| `CKP` (Bélgica) y `FICP` (Francia) | **SIGUEN SIN BUSCAR** | Ítem abierto heredado de retail-26 y de la pasada 40. **No es de este plano. Se traslada intacto.** |
| Informe **Linux Foundation / FINOS 2026** sobre AI y open source | **ABIERTO, SÉPTIMA PASADA CONSECUTIVA DE LA FLOTA** | Es el documento más directamente relacionado con el objeto de esta flota. **Alguien debería leerlo.** |
| Ningún repositorio fue **EJECUTADO** | **DECLARADO** | Todo clonado, listado o leído. **No se afirma conformidad funcional de ninguna pieza.** |
| Valor del token embebido de `camply` | **OMITIDO A PROPÓSITO** | Es una credencial viva de un tercero. **Verificado su formato (36 caracteres, forma UUID) y NO usado ni publicado.** |


## Market size — addendum de la pasada 42 (objeto perdido en custodia)

⚠️ **NO HAY SIZING, Y ES LA 11.ª CONFIRMACIÓN CONSECUTIVA DE LA LEY DE retail 8/10/23.** Busqué y **no
existe ninguna cifra, estimación de analista ni dato de gasto para software de objetos perdidos**. No es
que no la encontrara: **es que el gasto se contabiliza como servicios al pasajero y operación de
terminal**, nunca como una línea de software. **Un plano cuyo software lo venden seis proveedores
privados a aeropuertos no aparece en ninguna tabla de mercado.**

**Lo que SÍ es sólido es OPERATIVO y REGULATORIO, no de mercado:**
- **TfL: 3 meses de retención**, luego el objeto pasa a ser propiedad de TfL; tasa administrativa
  reportada entre **£4 y £20**, con recargo en objetos de taxi que va al conductor. TfL publica **datos
  de transparencia** de su Lost Property Office (FY2019-2022 y FY2022-23-24) — **el único conjunto de
  datos público del plano que encontré.**
- **Alemania: premio a la mitad y sólo desde 50 €**, excluido para empleados del operador, **caduco a los
  3 años** (§ 978(2)-(3) BGB); subasta por § 979.
- **Japón: premio 5–20 %** del valor (a mitades con la instalación), **3 meses**, **¥100.000** de umbral
  de alto valor, **2 semanas** para paraguas y ropa.
- **India: 7 días / 48 h / 6 meses y subasta** (Commercial Manual cap. XXII).
- **Sídney: más de 2.300 objetos** en su subasta de 2026, desde **10 AUD**, a beneficio de caridad — la
  única magnitud física publicada que hallé.
- **Consolidación con fecha: 2026-02-09**, Smarte Carte adquiere Lost and Found Software (15 aeropuertos
  atribuidos en un informe de 2024).

**Y tres RATIOS de primera mano, que valen más que cualquier cifra de mercado:**
- **Oferta del lado del deber : oferta del lado de quien perdió = 6 : 19.462.** Y de esos seis, **dos
  tienen licencia usable**.
- **Jurisdicciones con repos del plano : jurisdicciones con deber codificado = 1 : 5** (sólo Japón, de
  Japón / Alemania / Reino Unido / India / Brasil-México-Perú).
- **Techo de estrellas del plano = 250**, y ese repo es un mini-programa de WeChat de campus. **El techo
  del lado del DEBER es 0 estrellas.**

**Contexto de mercado de la industria, para encuadrar (direccional, de informes de proveedor):** se
proyecta el mercado de AI en turismo de LATAM de **~93,7 M USD (2024)** a **~372,6 M USD (2029)**, CAGR
**25,9 %**; Phocuswright estima que los agentes podrían reservar **15–50 %** de los billetes aéreos en dos
años; **64 %** de los viajeros de APAC ya usa AI para planificar y **79 %** de los negocios de viaje de
la región la usa; startups europeas de AI en viajes levantaron **158 M USD** en los tres primeros
trimestres de 2026. ⚠️ **Todas de encuestas de proveedor con metodologías distintas: dirección, nunca
punto.**

### Gap register — pasada 42

| # | Hueco | Estado | Qué lo cerraría |
|---|---|---|---|
| 1 | **Ninguna lectura primaria de norma.** 18.ª pasada consecutiva de la flota | ⛔ **No cerrado. Un intento, sin reintento** | Habilitar en la red `laws.e-gov.go.jp`, `gesetze-im-internet.de`, `legislation.gov.uk`, `planalto.gov.br`. **Todo plazo y artículo de esta pasada es fuente nombrada, no lectura** |
| 2 | **China**: ninguna regla de retención hallada, ni en inglés ni en CJK | ⛔ **Hueco informado** | Fuentes del Ministerio de Transporte / China Railway en chino, con la lista de exclusión de §278 |
| 3 | **Canadá**: sin medir | ⛔ No medido | NRCan y los cinco aeropuertos mayores |
| 4 | **Brasil**: arts. 1.233–1.237 del Código Civil no localizados | ⛔ Hueco informado | Lectura en Planalto. Hoy los plazos brasileños son de prensa |
| 5 | **EMEA fuera de DE/UK**: Francia, España, Italia, Países Bajos sin medir en su NORMA | ⛔ No medido | Sólo medí su oferta en GitHub |
| 6 | **Perú 30 vs 60 días hábiles; México 15 hábiles vs 15 naturales vs 90** | ⚠️ **Conflicto registrado, NO promediado** | Confirmación con el operador |
| 7 | **Japón: ¿el hallador recibe el objeto o pasa a la prefectura?** Ehime y el NPA lo dicen distinto | ⚠️ **Conflicto registrado** | Lectura del art. 36 y del art. 37 |
| 8 | **¿Funciona alguno de estos repos?** | ⛔ **NO VERIFICADO Y SE DICE** | **No ejecuté nada. Leí árboles y ficheros.** Las licencias, los tamaños y los artículos citados son de primera mano; el comportamiento, no |
| 9 | **`OFA-Sys/Chinese-CLIP` MIT por API, no leído por bytes** | ⚠️ Declarado | Leerlo con el comando de la Receta 134 |
| 10 | **El informe FINOS/Linux Foundation 2026 sobre AI y open source** | ⛔ **OCHO pasadas diferido en la flota** | **LEERLO O RETIRARLO FORMALMENTE. Llevarlo a una novena es peor que cualquiera de las dos cosas** |
| 11 | **Apache OFBiz y Dolibarr módulo por módulo** | ⛔ Heredado, nunca abierto en travel | Clonar y leer |
| 12 | ★★★ **NADIE EN 42 PASADAS DE travel HA PEDIDO UNA RELICENCIA** | ⛔ **Deuda abierta, y esta pasada da el mejor objetivo de la flota** | **`satou-aaaaa/otoshimono-kimari`: la mejor especificación del plano, 19 días de vida, un autor, sin licencia. UN CORREO.** También `Gaku1205/hakata-lost-found-auction` (el único repo de subasta) y `groundcobra009/hourei-mcp-server` (49 ★, el MCP más usado y el único inutilizable) |
| 13 | **Consulta en alemán**: ejecutada por fin esta pasada (§279) | ✅ **CERRADA** | Era deuda de la pasada 28. `Fundbüro`/`Fundbuero`/`Fundsachen`/`Verlustmeldung` medidos |

## Market size — addendum de la pasada 43 (piscina de uso público)

⛔ **SIN DIMENSIONAMIENTO — 11.ª confirmación consecutiva de travel 8/10/23, pero con un matiz NUEVO que
hay que decir.** No obtuve ninguna cifra de gasto en software de cumplimiento de piscina.
⚠️ **El matiz, y distingue este plano de retail-28: aquí la CATEGORÍA EXISTE con nombre de analista** —
hay un informe titulado *«Aquatic Facility Compliance Software Market»* y una lista de proveedores
principales (Pool Safe Inc., Aquatic Informatics, HydroApps, Pooltrackr, DigiQuatics, FacilityDude).
**No obtuve cifra alguna y la casa que lo publica es un agregador de baja autoridad: no se cita.**
⇒ 🔴 **Novedad para la flota: una categoría puede estar NOMBRADA por el mercado de informes y seguir sin
cifra citable. «Existe el informe» no es «existe el dato». Registrar la diferencia.**

**Lo sólido es REGULATORIO, FÍSICO o DE SINIESTRALIDAD** (todo de fuente nombrada, no primaria):

| Cifra | Qué es | Cautela |
|---|---|---|
| **> 1.800** | piscinas y spas regulados **sólo en King County** (un condado) | Fuente secundaria |
| **3 años / 1 año** | vigencia del certificado de conformidad / de NO conformidad en Nueva Gales del Sur | El dato más duro del plano |
| **2.500.000 USD/año** | propuesto en S.3467 (EE. UU.) para FY2026-2030 | ⚠️ Estado del proyecto desconocido |
| **376** | media anual de ahogamientos en piscina o spa de menores de 15 años, EE. UU. 2021-2023 | CPSC **vía fuente secundaria** |
| **7.500.000 USD** | veredicto de jurado federal (Alabama), alegación de no haber dos socorristas | Fuente secundaria |
| **1,0 / 2,0 / 3,0 ppm** | mínimos MAHC (sin cianúrico / con / spa) | ⚠️ **Leídos EN EL CÓDIGO de `pool-monitor-card`, que los cita con fuente — segunda mano** |
| **0,3–0,6 mg/l**, tope **1,2** | banda DIN 19643 (vaso / tope) | ⚠️ Igual: segunda mano |
| **93,7 M → 372,6 M USD** | AI en turismo LATAM, 2024 → 2029 | ⚠️ **Una sola casa. Dirección, nunca el punto** |

★★ **Y los TRES RATIOS DE PRIMERA MANO, que valen más que cualquier cifra de mercado porque los medí yo:**

- **detección : expediente = 289 : 0** (`drowning detection` contra el expediente de conformidad)
- **inspección de restaurante : de piscina = 1.056 : 0** (misma oficina, distinta forma de publicación)
- **norma gratuita : norma de pago = 34 : 0** aciertos en los mismos 250 ficheros clonados (`MAHC` contra `15288`)

### Gap register — pasada 43

| # | Deuda | Estado | Qué hacer |
|---|---|---|---|
| 1 | ★★★ **¿El registro de NSW entrega EN BLOQUE o sólo consulta de a una?** | ⛔ **Abierta — y es la PRIMERA comprobación de la 44** | Decide si el cero de APAC es hueco de mercado o §283. Sin esto, la mejor oportunidad del plano no está calificada |
| 2 | **Texto primario del MAHC y de la tabla DIN 19643** | ⚠️ Leídos de segunda mano (vía código que los cita) | Abrir `cmahc.org/mahc_sections/1723-1725` y la tabla del Landesamt |
| 3 | **Chile, Decreto 209: ¿exención de socorrista para hotel en uso restringido?** | ⛔ **Conflicto entre dos fuentes secundarias, NO promediado** | Leer el decreto. Es el parámetro de coste de personal |
| 4 | **Colombia, Resolución 929 de 2026: ¿texto final o borrador?** | ⚠️ Un documento de la materia seguía siendo borrador | Leer el texto adoptado antes de prometer reacreditación |
| 5 | **Brasil, México, Argentina, Japón, China, India, Singapur, Nueva Zelanda** | ⛔ **Hueco de investigación declarado, no hallazgo** | Ningún sondeo encontró su régimen. **No afirmar que no exista** |
| 6 | **Tasa de FALSOS POSITIVOS en los 289 detectores** | ⛔ Ninguno la publica | Es el coste dominante en una piscina de hotel. §286, nominación (d) |
| 7 | **El informe FINOS/Linux Foundation 2026 sobre AI y open source** | ⛔ **NUEVE pasadas diferido en la flota** | **LEERLO O RETIRARLO FORMALMENTE. Una décima es peor que cualquiera de las dos cosas** |
| 8 | **Apache OFBiz y Dolibarr módulo por módulo** | ⛔ Heredado, nunca abierto en travel | Clonar y leer |
| 9 | ★★★ **NADIE EN 43 PASADAS DE travel HA PEDIDO UNA RELICENCIA** | ⛔ **Deuda abierta** | **Y esta pasada da un objetivo DISTINTO del habitual: `Nico31415/Drowning-Detector` tiene 174 ★, es el primer resultado del plano y lleva SIETE AÑOS muerto sin licencia. ⚠️ Un autor ausente quizá no responda nunca — lo que lo convierte en el caso de prueba de si la deuda es accionable. También `rjsears/Pool_Fill_Control` y `ccpk1/esphome-nidec-neptune-pool-controller`** |
| 10 | **La garantía de pago** | ⛔ **QUINTA nominación sin tomar** | §293(b): **tomarla o retirarla en la 44** |
| 11 | **Consulta alemana del plano** | ✅ **EJECUTADA esta pasada** | `Schwimmbad Betrieb` 0, `Badeaufsicht` 0, `DIN 19643` 1 — medidos, no heredados |

## Market size — addendum de la pasada 44 (garantía de pago / autorización previa transfronteriza)

**Lo que se puede afirmar con la fuente delante, y lo que no.**

- **El mercado del riel doméstico de EE. UU. no hay que estimarlo: está fechado.** CMS-0057-F obliga a
  los pagadores afectados a tener la Prior Authorization API el **2027-01-01**, con políticas operativas
  desde **2026-01-01** y **primer reporte de métricas el 2026-03-31**. **Una fecha de obligación es
  mejor que un TAM**: define cuántos trimestres quedan de ventana de integración (a esta fecha, **cuatro**).
- **El tamaño del ecosistema de software, medido y no estimado:** **768** repos de autorización previa
  **creados en 2026**, **102** en el riel FHIR, **48** citando CMS-0057, **19** citando CRD/DTR/PAS.
  ⇒ La regla **fabricó una industria de software en 23 meses**. Instrumento: `search/repositories`,
  `total_count`, 2026-12-06.
- **El lado transfronterizo no tiene mercado de software que medir, y eso ES el hallazgo:**
  `guarantee of payment travel insurance` **0**, `medical repatriation claim` **0**,
  `travel medical insurance claim` **2**.
- **APAC: la escala del sustrato está publicada, la del plano no.** ABDM declara **880 M+ ABHA**,
  **500.000+ instalaciones** y **860.000+ profesionales** a mayo de 2026, con la advertencia de la propia
  fuente de que **requieren interpretación cuidadosa**. **No hay cifra pública de siniestros cursados por
  NHCX ni de porcentaje de hospitales en vivo** — se buscó y no está.
- **LATAM: cifra de un solo proveedor, marcada como tal.** AI en turismo de LATAM de **~93,7 M USD (2024)
  a 372,6 M USD (2029), 25,9 % CAGR**. ⚠️ **Estimación de proveedor único, sin corroborar.** Y la
  cautela de Phocuswright que ya lleva esta KB: el récord de reservas brutas de 2025 fue **~la mitad
  efecto de tipo de cambio**.
- **EMEA: inversión sí, mercado del plano no.** **158 M USD** levantados por startups europeas de travel
  AI en los tres primeros trimestres de 2026, **>20 %** de la financiación de riesgo europea declarada
  del año. **Del plano en sí: 0 repos vivos.**

### Gap register — pasada 44

| Hueco | Estado | Qué falta exactamente |
|---|---|---|
| Atribución de los **153 repos** de `guarantee of payment` (abierto por §270, exigido a esta pasada) | ✅ **CERRADO** | Hecho, los 20 primeros uno por uno. **La hipótesis de §270 era falsa**: 1/20 trade finance, 0/20 del plano, 6/20 son repos cuya descripción es texto de licencia GNU. Término **retirado** del censo. |
| Nominación **(b) garantía de pago**, quinta vez nominada | ✅ **CERRADA POR TOMA** | §293 ordenó tomarla o retirarla en la 44. **Tomada y trabajada.** No renominar. |
| Lectura primaria de **CMS-0057-F** | 🔴 **ABIERTO — BLOQUEO DE RED** | `www.cms.gov` **no resuelve desde este entorno**. Las fechas 2027-01-01 / 2026-01-01 / 2026-03-31 y la discrecionalidad sobre X12 278 vienen de **la hoja informativa citada por buscador, no del Federal Register**. **Confirmar contra 89 FR 1192 antes de usarlas en una propuesta firmada.** |
| Lectura primaria del **ESSPASS / COM(2026) 980** | 🔴 **ABIERTO — BLOQUEO DE RED** | `employment-social-affairs.ec.europa.eu` **no resuelve**; `eur-lex.europa.eu` **tampoco** (deuda heredada de retail-29). El escalonado «A1 a un año, EHIC a tres» es **secundario**. |
| Versión **vigente** del Componente Organizacional del TISS | ⚠️ ABIERTO | Se midieron cuatro versiones de 2026 (202601/202607/202609/202611) y **no se pudo determinar cuál rige hoy**. Abrir la página de la ANS y el Componente de Comunicação. |
| **Regla de las 3 horas** del cashless indio | ⚠️ ABIERTO — **ÍTEM DE MAYOR VALOR DEL PLANO** | Una fuente secundaria afirma 3 h desde la autorización de alta. **Si se confirma, APAC es la única región con un RELOJ sobre la garantía de pago.** Confirmar contra NHA/IRDAI. |
| Si el **NHCX** se lanzó efectivamente el 2026-06-29 | ⚠️ ABIERTO | Las fuentes dicen «estaba previsto para»; **ninguna confirma que ocurriera.** |
| Compatibilidad de la **cláusula de Berna de openIMIS** con AGPL-3.0 §7 | 🔴 ABIERTO — **LEGALES** | No es pregunta de ingeniería. Debe contestarla un abogado antes de comprometer arquitectura. |
| Esquema del **objeto en custodia** (§293(c), heredado) | ⚠️ **NO TOMADO** — sigue vivo | Esta pasada no lo tocó. **Conserva la advertencia de §293: preguntar antes si el trámite VIAJA.** |
| Registro obligatorio de piscina de NSW (§293(a)) | ⚠️ **NO TOMADO** | Nominado como ★★★ por la 43. **Conflicto declarado: §293(e) cerró «seguridad de piscina» y el vocabulario `pool` está SATURADO.** Quien lo tome debe justificar que el registro es un plano distinto de la seguridad. |
| Falso positivo como métrica en detección acuática (§293(d)) | ⚠️ **NO TOMADO** | Sigue abierto, sin degradar. |

## Market size — addendum de la pasada 45 (tiempo de conducción y descanso en transporte discrecional de viajeros)

⛔ **SIN DIMENSIONAMIENTO, Y SE DICE ASÍ: no se localizó NINGUNA cifra de mercado para software de
cumplimiento de jornada en autocar de turismo** — ni global, ni por región. **No se publica una estimación
propia.** Es la **12.ª confirmación consecutiva** de este vacío en la KB, y el matiz nuevo de esta pasada es
que **sí hay sustitutos medibles del tamaño del problema**, que no son el tamaño del mercado:

| Proxy medible | Valor | Qué sustituye y qué NO |
|---|---|---|
| Repos de lectura del registro (`tachograph`, GH sin cualif.) | **160** (80 creados en 2026) | Mide **actividad de desarrollo**, no gasto |
| Repos de reglas (`561/2006`) | **22** (18 creados en 2026) | Mide **demanda declarada por desarrolladores** |
| Repos de la excepción turística | **0** | Mide el **hueco**, y es el dato vendible |
| Repos permisivos del registro | **38 MIT + 5 Apache-2.0** de 160 (**27 %**) | Mide **cuánto se puede tomar**, no cuánto vale |
| Jurisdicciones con deber medido esta pasada | **5** (UE/GB, EE. UU., Japón, Australia, Brasil) | Mide **alcance**, no cobertura: ninguna cubre la excepción en código |

⇒ **El argumento de inversión de este plano no se construye con un TAM: se construye con un 0 junto a un
160.** Y ese par **es re-medible en dos consultas**, lo que lo hace más defendible ante un cliente que una
cifra de proveedor sin fuente.

### Gap register — pasada 45

| Ítem | Estado | Detalle |
|---|---|---|
| **Lectura de TEXTO NORMATIVO PRIMARIO** | 🔴 **ABIERTO — BLOQUEO DE RED, Y ESTA PASADA LO RE-DIAGNOSTICA** | Fallaron por DNS **`transport.ec.europa.eu`**, **`eur-lex.europa.eu`** y **`www.ecfr.gov`**. ⇒ ***!!! **LA CAUSA HEREDADA DE retail-30 ERA «LOS DOMINIOS DE LA UE NO RESUELVEN». ES MÁS AMPLIA: UN DOMINIO DE NORMATIVA DE EE. UU. FALLA IDÉNTICAMENTE. NO ES UN PROBLEMA EUROPEO, ES UN BLOQUEO DE FUENTES PRIMARIAS.*** !!!*** **Ítem de configuración: permitir `eur-lex.europa.eu`, `transport.ec.europa.eu`, `ecfr.gov`, `federalregister.gov`, `nhvr.gov.au`, `mhlw.go.jp`, `planalto.gov.br`, `gov.uk`, `rsa.ie`** |
| **Texto del Rgto. (UE) 2024/1258** | 🔴 ABIERTO | Las condiciones (25 h / 7 h / ≥6 / ≥8 períodos, 12 días nacional) son **secundarias**. **Confirmar en el DOUE antes de una propuesta firmada** |
| **Fecha del plazo de agosto de 2025** | ⚠️ ABIERTO — **conflicto registrado** | **18, 19 o 21 de agosto de 2025** según la fuente; la guía de la Comisión dice **18**. No promediado |
| **Valor probatorio del tacógrafo en Brasil** | 🔴 **ABIERTO — ÍTEM DE MAYOR VALOR DEL PLANO** | **Tres posturas incompatibles** (principal medio de prueba / insuficiente / no mencionado). **Decide si un proyecto brasileño se construye sobre tacógrafo o sobre diário de bordo.** Resolver en Planalto + ANTT |
| **Regla de autocar de fletamento en Japón (貸切バス)** | ⚠️ ABIERTO | Las cifras publicadas son las **generales de conductor de autobús**; la consulta específica de fletamento **no devolvió regla propia**. Confirmar contra el MHLW |
| **Estado real del EWD australiano** | ⚠️ ABIERTO — **conflicto registrado** | Fuentes comerciales: **voluntario**. NHVR: **adopción nacional en desarrollo**. Tercera: mejoras **desde mediados de 2026**. Abrir las páginas del NHVR |
| **México, Argentina, Chile, Colombia, Perú** | 🔴 **NO MEDIDOS** | **Medición no realizada, NO ausencia.** México es el hueco más caro del plano |
| **India, China, Corea, Singapur; África y el Golfo** | 🔴 NO MEDIDOS | **África y el Golfo: séptima pasada consecutiva sin alcanzar** |
| **Canadá** | 🔴 NO MEDIDO | Y es contiguo a NA, así que el hueco es barato de cerrar |
| **`GeorgeTzan/optimal-bus-scheduling`: ¿comprueba horas legales?** | ⚠️ ABIERTO | **La descripción lo promete y el README no lo sustancia.** Es el único artefacto permisivo del plano cuyo sujeto es un autobús: **vale la pena abrir su código** |
| **Esquema interno de los motores** | ⚠️ **NO TOMADO** | El ítem (i) heredado de retail-30 **vuelve a no ejecutarse**: no se clonó ni se grepeó el esquema de `rucinpk/driver-hours` ni de `Mi-Tacografo` para ver si existe el concepto «servicio» u «itinerario». **Es barato y decide la Receta 142** |
| **`jinzo/esm-parser`: metadatos** | ⚠️ ABIERTO | La API devolvió **vacío**; `ls-remote` lo da **vivo**. **No medido, no ausente** |
| **Modo de licencia 63.º sin número en la pasada 44** | ⚠️ ABIERTO | El *rider* de jurisdicción de la 44 **quedó sin numerar**. Esta pasada usó **63.º y 64.º**. **No reasignar** |

---

## Market size — addendum de la pasada 46 (certificado internacional de vacunación / ICVP digital)

**No existe cifra de mercado para «verificación del certificado internacional de vacunación».** Lo que hay
son tres categorías vecinas, y **se contradicen de una forma que las invalida por construcción**:

| Categoría | Cifra 2026 | CAGR | Fuente | Veredicto |
|---|---|---|---|---|
| Digital vaccination credential verification | **USD 3,41 B** (desde 2,77 B en 2025) | 23,0–23,3 % | ResearchAndMarkets / nota de prensa (probablemente el mismo origen) | 🟡 **La más cercana al deber, y las dos lecturas COINCIDEN en 3,41 B — coincidencia sospechosa de fuente única** |
| Digital health pass | **USD 4,36 B** (3,56 B en 2025 → 9,75 B en 2030) | 22,3 % | The Business Research Company | 🟢 **El proxy utilizable, DICIENDO que es de la era COVID y no de este deber** |
| Verifiable credentials (TODO el mercado) | **USD 1,14 B** (→ 4,78 B en 2032) | 27,3 % | Mordor Intelligence | 🔴 **Incompatible con la primera fila** |

⇒ ***!!! **EL SUBCONJUNTO SE PUBLICA A 3× SU SUPERCONJUNTO: «verificación de credenciales de vacunación»
(3,41 B) es mayor que «credenciales verificables» ENTERO (1,14 B). Si lo primero fuera parte de lo segundo,
sería aritméticamente imposible. ⇒ LAS CATEGORÍAS NO ESTÁN ANIDADAS Y NO SE PUEDEN COMBINAR NI SUMAR.*** !!!***

🔴 **NO CITABLE:** Marketintelo (USD 2,65 B en 2026 **con 47,2 % CAGR** — internamente incoherente: esa tasa
implicaría una base muy distinta). 🔴 **Y no usar «compliance software»**, que `media`-80 y `retail`-31 ya
midieron con un **75 % de dispersión en el mismo año**.

🟢 **Recomendación de uso: citar «digital health pass» como RANGO (≈ USD 3,5–4,4 B en 2025-2026, ~22 %
CAGR) y declarar explícitamente que es el mercado del pasaporte COVID, no el de una obligación de fiebre
amarilla que es anterior en décadas.** 🔵 **Indicador adelantado mejor que cualquier previsión: si uno de los
tres países piloto de ASEAN publica un pliego de certificación contra el WHO-ITB. Eso sí sería demanda
fechada; las cifras de arriba no lo son.**

### Gap register — pasada 46

| Ítem | Estado | Detalle |
|---|---|---|
| **Lectura de TEXTO NORMATIVO PRIMARIO** | 🔴 **ABIERTO — BLOQUEO DE RED, con un dominio NUEVO** | El Anexo 6 enmendado, el texto de la **WHA77.17** y **las notificaciones de rechazo del depositario** viven en `apps.who.int` / `www.who.int`. **Ítem de configuración acumulativo con la 45.ª: permitir `apps.who.int`, `www.who.int`, `health.ec.europa.eu`, `eur-lex.europa.eu`, `ecfr.gov`, `cdc.gov`, `ministeriodesalud.go.cr`, `gov.br`** |
| 🔴 **LOS TRES ESTADOS QUE NO CUADRAN** | 🔴 **ABIERTO — ÍTEM DE MAYOR VALOR Y MÁS BARATO** | **196 − 182 = 14 no vinculados, pero sólo 11 rechazos tienen nombre.** Lo encontró `compose/pass46_icvp_dual_model_router.py` al ejecutarse, no yo. **Resolver en las notificaciones del depositario** |
| **La lista de once rechazantes** | ⚠️ **SECUNDARIA, y parte con sesgo declarado** | Procede en parte de *substacks* activistas y de un análisis académico. **El MECANISMO (dos modelos coexistentes) está verificado; cada NOMBRE debe reconfirmarse antes de una propuesta firmada** |
| **Fechas del proceso de enmienda** | ⚠️ ABIERTO — **conflicto registrado** | Entrada en vigor **2025-09-19**; plazo de rechazo reportado como **2025-07-19** y como **2025-09-19**; carta italiana **2025-07-18**. **No promediado** |
| **Cuál de las CUATRO declaraciones de licencia gobierna `smart-icvp`** | 🔴 **ABIERTO — decide si el contenido entra en un entregable de pago** | `LICENSE.md` **CC BY-NC-SA** + **BSD-3**; `sushi-config.yaml` **CC-BY-SA sin NC**; badge del README **imagen `by-nc` sobre enlace `by`**. **Preguntar por *issue* es el único camino** |
| **`LICENSE` de `dgca-issuance-web`** | ⚠️ **NO LEÍDO** | **Apache-2.0 según la API**, 107★. Es la capa (2) que falta. **Media hora, y decide si el vertical de emisión se porta o se escribe** |
| **Los otros dos países piloto de ASEAN** | 🔴 **NO NOMBRADOS en ninguna fuente leída** | Sólo **Tailandia** está confirmada |
| **`DIVOC` (India) — 118 repos** | 🔴 **NO MEDIDO, no ausente** | Es el hueco más barato de APAC |
| **Japón, China, Corea, Singapur como emisores** | 🔴 **NO MEDIDOS** | |
| **México, Colombia, Perú, Chile como emisores** | 🔴 **NO MEDIDOS** | **Y México es el único Estado de NA que NO rechazó: es el hueco más caro de la región** |
| **Certificado digital brasileño (ANVISA / Min. Saúde)** | 🔴 **NO MEDIDO** | **Y Brasil es el destino que motiva la exigencia costarricense.** Pareja con el ítem anterior |
| **Canadá** | 🔴 **NO MEDIDO más allá del rechazo** | Mismo hueco que la 45.ª declaró |
| **África subsahariana y el Golfo** | 🟢 **PARCIALMENTE CERRADO tras SIETE pasadas** | **Golfo: medido** (Hajj, ACWY, ≥10 días, papel escaneado, `smart-ips-pilgrimage` CC-BY-3.0-IGO). **África: entra con la subvención UE de EUR 8 M 2025-2028 [sin verificar], sin oferta propia medida** |
| **`DDCC` (422 repos) y `smart trust` (42)** | ⚠️ **NO CENSADOS** | Términos contaminados; se declararon y no se midieron |
| **El polio como SEGUNDO deber vivo del Anexo 7** | ⚠️ **NO MEDIDO** | El Comité de Emergencia del polio recomienda ICVP bajo Anexo 6 para registrar la dosis |
| **Registro abierto de centros de vacunación autorizados** | 🔴 **NO EXISTE / virgen** | Censo anclado: `centro de vacunación` **0**, `authorized vaccination centre` **0** en esta KB |
| **Plataformas de alojamiento vs. certificado sanitario** | ⚠️ **NO MEDIDO término a término** | No se censó dentro de QloApps / miniCal / HotelDruid / Kamra / HAIP. **Declarado como no medido, no como ausencia** |
| **Conflictos del requisito de Hajj** | ⚠️ **ABIERTOS — registrados, no promediados** | Edad **≥1 año** (CDC) vs **>2 años** (Min. Salud saudí); validez **3 años polisacárida / 5 conjugada** vs **5 planos** |
| **Fechas del requisito costarricense** | ⚠️ ABIERTO — **conflicto registrado** | **2026-03-16** para Brasil/Perú/África; ampliación aplazada de **2026-08-31** a **2026-10-01**. Fuentes secundarias que se contradicen |
| **Modo de licencia 65.º** | 🟢 **NUMERADO en esta pasada** | La 45.ª usó **63.º y 64.º**; la 44.ª dejó su *rider* **sin numerar**. **No reasignar** |

## Market size — addendum de la pasada 47 (derechos del pasajero aéreo / compensación EU261)

⛔ **NO HAY CIFRA CREÍBLE PARA ESTE PLANO, Y ESTA VEZ NO ES POR DISPERSIÓN: ES PORQUE LA CATEGORÍA NO
SE PUBLICA.** No encontré ninguna estimación de «mercado de software de compensación al pasajero
aéreo» de ninguna firma. Las búsquedas devuelven o blogs de agencias de reclamación o comparativas de
derechos, nunca un *sizing*. 📌 **Un plano puede ser grande y no estar medido; decir «no está medido»
es información, y decir una cifra ajena a la categoría no lo es.**

🟢 **PERO ESTE PLANO TIENE ALGO MEJOR QUE UNA PREVISIÓN: TIENE UN PRECIO OBSERVABLE Y UNA
CONTABILIDAD PRIMARIA.**

| Countable | Valor | Procedencia |
| --- | --- | --- |
| Comisión de las agencias de reclamación | **25-35 % del importe** | Declarado en el README de `romebkkk/vuelo-reclama` **y** en su versión española, como la razón de existir del repo |
| Importes de la compensación | **250 / 400 / 600 €** por pasajero | art. 7(1), **sin cambio** en 2026/2202 |
| Importes brasileños | **250 DEG** doméstico / **500 DEG** internacional | ANAC 400 (secundario) |
| Demandas de pasajeros en Brasil en un año | **130.000** | Reporte de enero de 2026 sobre la consulta de ANAC (secundario) |
| Plazo de notificación nuevo | **96 horas** | art. 7(4) de 2026/2202 |
| Circunstancias extraordinarias enumeradas | **19** en 3 categorías | Anexo I de 2026/2202 |
| Días de diferimiento vigor → aplicación | **366** (2026-10-22 → 2027-10-23) | art. 3 de 2026/2202 |
| Días desde esta pasada hasta la aplicación | **318** | aritmética sobre 2026-12-09 |
| Multa máxima citada en EE. UU. | **27.500 USD por infracción** | regla de reembolso automático del DOT (secundario) |

⇒ ***!!! **LA COMISIÓN DEL 25-35 % ES EL ÚNICO PRECIO REAL DEL PLANO, Y ES UN PRECIO DE
INTERMEDIACIÓN QUE EXISTE PORQUE LA COMPENSACIÓN ES «UPON REQUEST». SI EL NUEVO ART. 7(4) FUNCIONA
—NOTIFICACIÓN EN 96 H CON INSTRUCCIONES DE CÓMO PEDIRLA— ESE MARGEN ES EXACTAMENTE LO QUE LA NORMA
ATACA. EL TAMAÑO DEL MERCADO DE SOFTWARE NO ESTÁ PUBLICADO, PERO EL TAMAÑO DEL MARGEN QUE LA NORMA
PERSIGUE ES UN NÚMERO QUE LAS PROPIAS AGENCIAS COBRAN.*** !!!

⚠️ **Lo que NO medí y haría falta para una propuesta firmada** (`G47-8`): el volumen de reclamaciones
y los ingresos de las agencias (AirHelp y comparables son privadas pero publican datos de
operaciones); el número de vuelos UE anuales por banda de distancia, que es lo que convierte el
importe en mercado; y el coste actual de cumplimiento por aerolínea. **Sin esas tres cifras no hay
*sizing*, y no lo voy a sustituir por una previsión de otra categoría.**

🔴 **NO CITABLE, EXPLÍCITAMENTE.** El mercado de «agentic travel»: la cifra de que **solo el 2 %** de
los viajeros de ocio dejaría que una IA reserve por él y la de **78 %** de uso vienen de blogs con
cifras en conflicto; la previsión de IDC de que **el 30 % de las reservas** pasará por agentes de IA
en 2030 es la más citable del lote pero es de categoría distinta a este plano. **No las uso para
dimensionar los derechos del pasajero: son otro plano.** 📌 **Y no apliqué «compliance software» como
proxy: `media`-80 y `retail`-31 ya midieron un 75 % de dispersión intraanual en esa categoría.**


#### Clasificación hotelera — LATAM (2026-12-10, pasada 48)

🥇🥇 **MÉXICO ES EL ÚNICO RÉGIMEN DEL MUNDO QUE ESTA PASADA MIDIÓ COMO EXPRESAMENTE OBLIGATORIO Y
CON ARITMÉTICA PUBLICADA — Y TIENE CERO REPOS.**

**El instrumento, con cita.** **Acuerdo por el que se emiten los Lineamientos del Sistema de
Clasificación Hotelera**, publicado en el **Diario Oficial de la Federación el 27 de junio de
2024**. Habilitación: **artículo 85 del Reglamento de la Ley General de Turismo**, que ordena a
**SECTUR** establecer el Sistema, **integrado al Registro Nacional de Turismo (RNT)**. Mecánica
medida:

- **Cuestionario de autoevaluación** regulado por SECTUR; la categoría resultante se expresa **en
  estrellas**.
- **50 variables agrupadas en 5 ejes** de desempeño.
- **Obligatorio** para los prestadores de servicios de hospedaje; hay que **completar el
  cuestionario ANTES de ostentar estrellas**.
- **Opción «Sin categoría»**: quien la elige **no puede exhibir estrellas**, y el incumplimiento es
  **sancionable** conforme a la Ley.
- SECTUR **publica los listados** de establecimientos clasificados, y en ellos aparecen muchos
  marcados **«sin clasificación»**.

⇒ ***!!! **AQUÍ ESTÁ EL PAR QUE NINGUNA OTRA REGIÓN TIENE: UNA AUTOEVALUACIÓN OBLIGATORIA (50
VARIABLES, 5 EJES) + UN REGISTRO PÚBLICO DE RESULTADOS + UNA PROHIBICIÓN EXPRESA DE EXHIBIR
ESTRELLAS SIN HABERLA HECHO. Es literalmente un deber de PROCEDENCIA ya escrito en norma
mexicana — dos años antes del fallo neerlandés que lo impone en Europa por vía de publicidad
engañosa.*** !!!
📌 **Censo: `"clasificacion hotelera"` → 0 repos. `"sistema de clasificacion hotelera"` → 0. El
único régimen del mundo con autoevaluación obligatoria y registro público no tiene UNA línea de
código abierto.**
⚠️ **No hay NOM de estrellas**: busqué Norma Oficial Mexicana y no existe; el marco es un Acuerdo
administrativo de SECTUR. **No lo cite como NOM.** ⚠️ **No leí los Lineamientos en texto primario**
(el DOF quedó sin abrir en esta sesión): las 50 variables y los 5 ejes son **[fuente secundaria]**,
coincidente entre dos fuentes.

**Brasil: voluntario, y lo fue obligatorio.** El **SBClass** (reforma de 2011) define 1–5 estrellas,
pero la adhesión es **voluntaria**, y muchos de los mejores hoteles brasileños operan **sin
clasificación nacional**. ⚠️ **Dato histórico que corrige la lectura fácil:** la clasificación **fue
obligatoria en 1977** bajo el régimen Embratur. ⇒ **El sentido de la marcha en Brasil es
obligatorio → voluntario, al revés que México.** `SBClass hotel` → **0 repos**.

**Capa de IA: LATAM sigue SIN ley de IA, y esto es la novena pasada de la flota que lo declara.**
**Brasil, PL 2338/2023**: aprobado por el **Senado el 10-12-2024**, remitido a la **Cámara de
Diputados el 17-03-2025**, y **a noviembre de 2026 sigue sin dictamen de comisión ni votación**, con
**37 proposiciones anexadas** (entre ellas el PL 6.237/2025 del Ejecutivo). Si la Cámara altera el
texto, **vuelve al Senado**. Mientras tanto, **ANPD y reguladores sectoriales avanzan sin marco
legal**. ⇒ 📌 **Para un encargo LATAM el deber de etiquetado de IA NO existe aún; el deber de
clasificación hotelera SÍ existe y es mexicano. El riesgo en LATAM es de turismo, no de IA — al
revés que en EMEA.**

**Adopción.** Mercado de IA en turismo LATAM estimado en **93,7 M USD (2024) → 372,6 M USD (2029),
CAGR 25,9 %** ⚠️ **[previsión de proveedor; trátese con cautela]**. Un estudio patrocinado por
Booking.com sitúa a LATAM **líder mundial en familiaridad con IA (89 %)** ⚠️ **[patrocinado]**.
Actores medidos: **LATAM Airlines** lanzó un agente de IA de planificación regional; **Perú** es el
caso estatal más claro —**MINCETUR y PROMPERÚ** integraron un asistente de viaje con IA en la
plataforma oficial **peru.travel**—; **Chile** lanzó app con asistente; **Rappi** construye oferta
de viaje con IA y fidelización. ⚠️ **Phocuswright advierte que buena parte del récord de reservas
de 2025 vino de MOVIMIENTOS DE DIVISA y no de demanda**: el argumento de venta en LATAM es
**eficiencia operativa, no crecimiento de ingresos.**

### 📋 Gap register — pasada 47

| Item | Estado | Detalle |
| --- | --- | --- |
| `G47-1` | ABIERTO | No audité **en código** `prathammukewar/delay-pay` ni `DECRUX9812/hermes-plugin-delayclaim`: solo su README. El defecto fechado del art. 7(2) puede estar en los tres |
| `G47-2` | ABIERTO | No conté ni atribuí los casos del corpus ADR noruego `hans-chr-f/Transportklagenmenda`, ni verifiqué su procedencia, ni si Noruega queda vinculada por 2026/2202 |
| `G47-3` | ABIERTO, CAUSA ACOTADA | QloApps, HotelDruid y miniCal: licencia **no medida**. Los slugs siguen en `422` **incluso con `fork:true`** ⇒ **están equivocados**; es tarea de búsqueda, no límite del instrumento |
| `G47-4` | ABIERTO | **Anexo II de 2026/2202** (aviso de información sobre responsabilidad del transportista, que modifica el Reg. 2027/97) — **no leído** |
| `G47-5` | ABIERTO | **Canadá / APPR**: octava declaración consecutiva de la flota. El APPR sí tarifa compensación, lo que lo haría el único régimen tipo-UE del continente |
| `G47-6` | ABIERTO | APAC: ningún texto de DGCA, CAAC ni MLIT abierto; importes y umbrales indios **contradictorios entre fuentes**; Corea, Singapur, Australia e Indonesia sin medir |
| `G47-7` | ABIERTO | LATAM: ANAC, SERNAC y Aerocivil sin abrir; Chile/Colombia/Perú con fuentes en contradicción abierta; aprobación de la reescritura de ANAC 400 **sin confirmar** |
| `G47-8` | ABIERTO | Sin *sizing*: faltan volumen de reclamaciones, vuelos UE por banda de distancia y coste de cumplimiento por aerolínea |
| `G47-9` | ABIERTO | **Corte operativo de AGPL-3.0**: dos ficheros dan ns 33.581/`65d60ec99ac7` y 33.449/`a830dd6ec0a4`, Δ132. Aplicar el corte de `retail`-32 antes de publicar un ancla |
| `G47-10` | ABIERTO | No leí las **sentencias** *Sturgeon* en texto primario: la regla la conozco por su efecto en 4 implementaciones y por su codificación en el art. 6(4). **Ningún espejo de la flota tiene jurisprudencia** |
| `G47-11` | ABIERTO | No medí el **art. 9** (deber de cuidado/alojamiento) contra las plataformas PMS que este KB lista, que es el puente entre este plano y las verticales |
| `G47-12` | CERRADO | Licencia de las plataformas de alojamiento: **2 de 5 medidas** (`kamra` Apache-2.0 canónico, `OCA/pms` AGPL-3.0). `travel`-46 lo dejó «declarado no medido» |
| `G47-13` | CERRADO | **Texto normativo primario leído**: 261/2004 artículo por artículo y 2026/2202 entero, desde dos espejos en dominios permitidos. Rompe la racha de **22 pasadas** de la flota declarando el texto primario sin abrir |
| `G47-15` | CERRADO | **Identidad de Kamra resuelta y corregida antes de publicar**: el canónico es `Kamra-PMS/kamra-pms` (131★, 94 forks, rama `develop`), no `bvisible/kamra` (fork, 0★, rama `version-15`, sha de HEAD distinto). Licencia Apache-2.0 canónica reverificada en el slug canónico |
| `G47-16` | CERRADO | **Causa del `0` de `search/repositories` separada en dos**: `fork:true` lo resuelve ⇒ fork; sigue en `422` ⇒ slug erróneo. Falso cero real: solo `"C-402/07"` (0 frente a 4.048 en `search/code`) |
| `G47-14` | RETIRADO | **«Guía de turismo habilitado»**: novena nominación sin que nadie atribuya los 13 hits que la 43.ª pidió. **Retirado; no renominar sin esa atribución hecha** |

### 📋 Gap register — pasada 48

| Item | Estado | Detalle |
| --- | --- | --- |
| `G48-1` | ABIERTO, CAUSA ACOTADA | **Catálogo HSU 2025–2030 no leído en primario.** `hotelstars.eu`, `horesta.dk`, `ehrl.ee` y `wko.at` **no resuelven DNS** en esta sesión. Umbrales publicados por concordancia de 3 secundarias; **nº de criterios en contradicción (239 vs 247)**. ⇒ **Habilitar `hotelstars.eu` en la política de red** |
| `G48-2` | ABIERTO | **Lineamientos SECTUR (DOF 27-06-2024) no leídos en primario.** Las 50 variables y los 5 ejes son secundarios concordantes. El DOF quedó sin abrir |
| `G48-3` | ABIERTO | **Decisión del College van Beroep no leída en primario.** Fundamento y remedio concuerdan entre 4 secundarias; **la FECHA está en disputa** (julio de 2026 vs ~abril de 2026). No fijé fecha |
| `G48-4` | ABIERTO | **GB/T 14308 sin abrir.** Fuerza legal del régimen chino **en contradicción** entre una fuente de prensa y un artículo académico |
| `G48-5` | ABIERTO | **India/HRACC: obligatoria o voluntaria, sin resolver.** Mayoría de fuentes dice voluntaria; una de baja calidad dice obligatoria |
| `G48-6` | ABIERTO | **España: no medí ni un decreto autonómico en texto primario** salvo la referencia a Valencia (Decreto 10/2021) por vía secundaria. Las 17 comunidades sin censar, y las secundarias **se contradicen** sobre cuánto difieren |
| `G48-7` | ABIERTO | No audité **en código** `truestars-vn`: su descripción promete auditoría de estrellas falsas y **solo leí la descripción**. Es el artefacto más valioso del plano y está sin licencia — **vale medir qué método usa** |
| `G48-8` | ABIERTO | Sin *sizing*: faltan nº de establecimientos clasificados por régimen (el listado SECTUR lo permitiría contar), coste de inspección y volumen de hoteles HSU |
| `G48-9` | ABIERTO | `"forbes travel guide" standards` **no ejecutada**: la consulta murió por un error de entrecomillado en bash y no la repetí. NA quedó medido solo por `AAA Diamond hotel rating` |
| `G48-10` | ABIERTO, **[sin verificar]** | Guía FTC de enero de 2026 sobre consentimiento de datos de clientes de viaje: **afirmada por fuente de baja calidad, no hallada en primario de la FTC**. No usada |
| `G48-11` | CERRADO | **`G47-3` resuelto por los dos lados.** `QloApps` **OSL-3.0 medida leyendo `LICENSE.md`**; `miniCal` es **404** (`git ls-remote` MISSING en 3 grafías) ⇒ el `422` era **slug erróneo**, como `travel`-47 predijo. `HotelDruid` sigue sin medir |
| `G48-12` | CERRADO | **Apache-2.0 de Kamra reconfirmado por TERCERA vía independiente** (`license.txt` en raíz de `develop` + `pyproject.toml` + commit de relicenciamiento `ce8dec8` en `CHANGELOG.md`). `travel`-47 tenía razón; **mi instrumento estaba roto y lo corregí antes de publicar** |
| `G48-13` | CERRADO | **Censo del plano completo y con control de contaminación doble**: 11 denominaciones regulatorias a cero, ratio 27,1 en `hotel classification`, y **los 39 hits enumerados uno por uno** (39/39 ML) |

### 🔮 Predicción falsable, para que la verifique la próxima pasada de travel

1. **El campo de procedencia de la estrella seguirá en CERO repos a 2027-01-10.** Falsable: una
   búsqueda de `"self-declared" hotel` / `"official classification" hotel stars` que devuelva ≥1
   repo **con licencia** que distinga estrella oficial de autodeclarada.
2. **`truestars-vn` seguirá sin licencia y por debajo de 5★.** Si adquiere licencia permisiva,
   pasa a ser el punto de partida recomendado del plano y esta entrada debe reescribirse.
3. **Ninguno de los 6 PMS abiertos añadirá un campo de categoría oficial en los próximos 30 días.**
   Falsable revisando `kamra-pms`, `haip` y `open-hotel-pms` por `grep -ri 'official.*star\|classification'`.
4. ⚠️ **Predicción que me expone:** sostengo que **el catálogo HSU tiene 239 criterios y no 247**,
   porque 247 aparece en una fuente que parece reflejar una edición anterior. **Falsable abriendo el
   PDF oficial** — que es justo lo que `G48-1` no pudo hacer.

## Tabla de parámetros por jurisdicción — habilitación para conducir del visitante (pasada 49, 2026-12-10)

**La forma que `retail` pasada 33 nominó como (b) y que seis planos de cinco industrias ya han
convergido: una fila por jurisdicción, con columna `Familia` y columna `source_quality`.** La columna
`Familia` importa más que cualquier número, porque **entre familias no hay conversión**: un PDI es un
documento físico emitido bajo un tratado concreto, y no se transforma — se emite de nuevo en origen, y
solo si el país de origen es parte del tratado que el destino reconoce.

| Jurisdicción | Región | Formatos aceptados | **Familia** | Ventana del visitante | Edad mín. conducir | Edad mín. alquiler | Norma | `source_quality` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Japón | APAC | Ginebra 1949 | **A — solo Ginebra** | 12 meses desde emisión **o** desde la entrada, la que acabe antes | 18 | 18 | Ley de Tráfico Vial **art. 107-2** | `third-party-code` |
| EEUU | North America | Ginebra 1949 | **A — solo Ginebra** | PDI 12 meses desde emisión | ley estatal | 21 (excepciones a 18) | ley estatal | `third-party-code` |
| Canadá | North America | Ginebra 1949 | **A — solo Ginebra** | PDI 12 meses desde emisión | mínimo provincial | 21 | norma provincial | `third-party-code` |
| Australia | APAC | Ginebra 1949 + Viena 1968 | **B — ambos** | — | mínimo estatal | 21 | norma estatal | `third-party-code` |
| Nueva Zelanda | APAC | Ginebra 1949 + Viena 1968 | **B — ambos** | 12 meses desde la última llegada | — | 21 | aliento 250 µg/L | `third-party-code` |
| EAU | EMEA | Ginebra 1949 + Viena 1968 | **B — ambos** | — | 18 | 21 (25 premium) | puntos negros, 12 meses | `third-party-code` |
| Francia | EMEA | Ginebra 1949 + Viena 1968 | **B — ambos** | 12 meses residente; residencia normal **185 días** | 18 | 21 | **arrêté du 12 janvier 2012** | `third-party-code` |
| Alemania | EMEA | Ginebra 1949 + Viena 1968 | **B — ambos** | **6 meses** gracia residente; residencia ordinaria **185 días** | 18 | 21 | **§ 29(3) n.º 1 FeV** | `third-party-code` |
| Italia | EMEA | Ginebra 1949 + Viena 1968 | **B — ambos** | 12 meses residente; visita larga **90 días** | 18 | 21 | Codice della Strada, cat. B | `third-party-code` |
| Reino Unido | EMEA | **ninguno — no se pide** | **C — sin permiso** | **12 meses desde la última entrada a GB** | **17** | 21 | licencia UE/EEE hasta los 70 | `third-party-code` |
| Taiwán | APAC | PDI de país recíproco, **con endoso >30 días** | **B con endoso** | sin endoso **≤30 días**; endoso máx. **1 año** | — | — | Reglas de Seguridad del Tráfico **art. 55** | `secondary` |
| Vietnam | APAC | Viena 1968 **+ licencia doméstica emparejada** | **B, emparejado** | — | — | — | adhesión **Res. 141/NQ-CP**, efectiva **2014-08-20**; multas **Decreto 168/2024/ND-CP** | `secondary` |
| China | APAC | 🔴 **ninguno** | **D — ni convenio** | solo permiso temporal chino (3 meses, hasta 1 año) | — | — | ni París 1926, ni Ginebra 1949, ni Viena 1968 | `secondary` |
| Etiopía | EMEA | licencia extranjera **2 semanas** | **E — ventana ultracorta** | **2 semanas** | — | — | aviso FCDO del Reino Unido | `secondary` |
| Brasil | LATAM | Viena 1968 (pertenencia a Ginebra 1949 **desconocida**) | ⚠️ **sin determinar** | **180 días desde la entrada** | — | — | **CONTRAN 933/2022** (disputada con una «Res. 1020/2025» no corroborada) | `secondary` |
| Chile · México · Perú | LATAM | Viena 1968 (Ginebra 1949 **desconocida**) | ⚠️ **sin determinar** | — | — | — | — | `secondary` |
| Argentina | LATAM | 🔴 **desconocido en los dos convenios** | 🔴 **desconocida** | — | — | — | — | `unmeasured` |
| **UE (transversal)** | EMEA | **Directiva (UE) 2025/2205**, de 22-10-2025, sustituye a 2006/126/CE | — | canje de tercer país marcado con **código 70**; reconocimiento ampliado **sujeto a actos de ejecución de la Comisión** | 17 (conducción acompañada, cat. B) | — | en vigor desde noviembre de 2025 | `secondary` |

🔴 **NINGUNA FILA ES `primary`, y eso es el resultado, no una omisión.** `treaties.un.org`,
`unece.org`, `en.wikisource.org`, `en.wikipedia.org`, `www.arac.pt` y `www.jaf.or.jp` dieron
**NO-DNS** en los seis casos (`getent hosts`). Las diez filas marcadas `third-party-code` se leyeron
de **literales exportados** en `AnslationDev/altftool`, que **no tiene licencia** ⇒ sirven para
dimensionar el trabajo, **no para publicarse como dato propio**.

🥇 **El parámetro que no es nulo ni valor:** la lista de terceros países cuyos canjes reconocerá toda
la UE **aún no ha sido escrita** — la Directiva 2025/2205 la delega a actos de ejecución con un plazo
de **18 meses desde la adopción**. **Hay que modelarlo como estado «pendiente de acto de ejecución»,
no como `NULL`.** Es el primer parámetro de esta KB con esa propiedad.

## Market size — addendum de la pasada 49 (habilitación para conducir del visitante)

🔴 **Ninguna cifra de mercado, licitación, concurso o precio se encontró para este plano en ninguna de
las cuatro regiones** (`G49-5`). Lo que sí se pudo cuantificar es **la sanción**, que es el sustituto
honesto del tamaño de mercado cuando el mercado no se publica:

| Jurisdicción | Sanción medida | Fuente |
| --- | --- | --- |
| **Taiwán** | **NT$ 36.000–60.000** (coche) · **NT$ 18.000–36.000** (motocicleta) · **vehículo incautado en el acto** | Ley de Gestión y Sanción del Tráfico **art. 21**, vía canon de tercero |
| **Vietnam** | **6–8 millones de VND** (motocicleta >125 cc) · **8–10 millones de VND** (coche) | **Decreto 168/2024/ND-CP**, vía canon de tercero |
| **Japón** | Conducir con PDI de Viena 1968 **es conducción sin permiso**, no una infracción de papeleo | Ley de Tráfico Vial **art. 107-2**, vía literal de código |

🔵 **Contexto de adopción del vertical, de la investigación global de esta pasada** (encuestas de
proveedor, **direccional y no comparable entre sí**): IATA *Global Passenger Survey 2026* da **31 %**
de viajeros usando IA para planificar y reservar en 2026; Booking.com da **64 %** en APAC; Expedia
**79 %** ya usándola en APAC; Marriott Bonvoy **más de la mitad** en EMEA sobre 22.000 adultos en 11
mercados; y del lado empresarial **solo el 2 %** de directivos de viajes declara uso generalizado de
IA agentic frente a **más del 61 %** experimentando o escalando. 📌 **La brecha entre 64 % de
viajeros y 2 % de despliegue generalizado es el mercado de este plano: el agente ya está respondiendo
preguntas legales que no sabe contestar.**

## Regional-insert pointer — pasada 49

Medido **después** de insertar, no predicho. Las cuatro cabeceras canónicas de región son **las
cuatro PRIMERAS coincidencias** de este patrón:

```
^### (North America|EMEA|APAC|LATAM)\s*$
```

Y el final de cada región, para que la pasada 50 inserte dentro de la región correcta:

- ⚠️ **La pasada 48 colocó su bloque «LATAM» en la línea 10426, FUERA de la región LATAM canónica
  (que terminaba en 8887) y después de `## Posicionamiento Globant`.** Esta pasada colocó **los
  cuatro bloques dentro de su región**, insertando de abajo hacia arriba y afirmando la cabecera
  esperada en cada punto. **La pasada 50 debe comprobar esto antes de confiar en los punteros.**
- Puntos usados por esta pasada (insertar **después** de la línea N, de abajo arriba):
  **LATAM 8887 · APAC 6683 · EMEA 4605 · North America 2370**, con las cuatro aserciones verificadas
  (8887 en blanco y 8888 = `## Posicionamiento Globant`; 6684 = `### LATAM`; 4606 = `### APAC`;
  2371 = `### EMEA`).
- **Exactamente UN `## Opportunities by region` sin adornos** en el fichero: verificado 1 antes y 1
  después. Este bloque se llama `## Regional-insert pointer — pasada 49` precisamente para que **no
  pueda confundirse con un segundo**.
- **Los números medidos después de la inserción se publican en `rotation.json` como `last_status`**,
  no aquí, para que no queden obsoletos dentro del fichero.

## Citability & gaps — addendum de la pasada 49

**Registro de brechas de la pasada 49**, trece, contiguas:

| ID | Brecha |
| --- | --- |
| `G49-1` | 🔴 **Ninguna lista de partes contratantes leída en fuente primaria.** Seis de seis hosts oficiales con **NO-DNS**: `treaties.un.org`, `unece.org`, `en.wikisource.org`, `en.wikipedia.org`, `www.arac.pt`, `www.jaf.or.jp` |
| `G49-2` | 🔴🔴 **Pertenencia de Brasil, Chile, México y Perú al Convenio de Ginebra de 1949: SIN VERIFICAR.** De ella depende si sus viajeros pueden conducir en Japón, EEUU y Canadá. **La incógnita de mayor valor comercial de la pasada** |
| `G49-3` | 🔴 **Ningún verificador fue ejecutado.** Todo sale de leer fuente. Las constantes son literales (evidencia fuerte); del comportamiento en ejecución no se afirma nada |
| `G49-4` | 🔴 Las sanciones de **Taiwán y Vietnam** vienen del canon de un tercero que cita fuentes secundarias: **cifras de segunda mano**, no boletín oficial |
| `G49-5` | 🔴 **Ninguna cifra de mercado, licitación ni precio** en ninguna de las cuatro regiones |
| `G49-6` | 🔴 **La lista de partes no existe en GitHub como dato utilizable.** Consulta precisa `"road traffic convention" 1968 parties list` = **11**, ninguno legible por máquina |
| `G49-7` | 🔴 **La tabla de parámetros existe una sola vez en el mundo (`altftool`) y no tiene licencia**, con ausencia confirmada por testigo 200 |
| `G49-8` | 🔴 **LATAM ausente de la tabla de parámetros:** `altftool` 0 de 10 jurisdicciones (cero real: control de indexación = 24.832) |
| `G49-9` | 🔴 **Norteamérica es la región peor cubierta del corpus MIT:** 31 ficheros y 3 países, factor **8,9×** por debajo de EMEA (276) |
| `G49-10` | 🔴 **La lista de estados de EEUU que exigen PDI o traducción certificada procede de blogs de proveedor: sin verificar.** Hay que cerrarla con los DMV |
| `G49-11` | 🔴 **La base jurídica brasileña de los 180 días está disputada:** `CONTRAN 933/2022` frente a una `Resolución 1020, de 1-12-2025` que no pudo corroborarse |
| `G49-12` | 🔴 **El acuerdo del Mercosur NO se encontró descrito como regla de reconocimiento de permisos.** Las fuentes solo citan reciprocidad para exención de examen práctico en la conversión: **es otra cosa** |
| `G49-13` | 🔴 **Argentina: pertenencia desconocida en AMBOS convenios.** No apareció en ninguna lista consultada |

🔵 **Lo que SÍ se puede afirmar sin reserva, porque se midió hoy:** la inversión censo
repositorio/código (0 → 274 y 0 → 1.826) con **control negativo a 0 en los dos niveles** y controles
positivos de 5.407 y 32,6 millones; **el control positivo de indexación por repo** en `altftool`
(24.832) y `bookcars` (160); **las constantes de las diez jurisdicciones leídas de literales**; **el
invariante MIT v14 a `eaf9b7a559ea` y 859 caracteres en tres propietarios nuevos**, con banda cruda
ensanchada a **1.067–1.086**; **las 539 cánones del corpus contadas por región con `python3 -I` sobre
el clon, con `human_reviewed` y `manual` en 539 de 539**; **las cinco ausencias de licencia
confirmadas con testigo 200 en 5 de 5**; **los tres señuelos leídos resultado por resultado**
(`IDP` 10/10 identidad, `1949_geneva` derecho humanitario y mods, `internationalDrivingPermit` 9/12
nombres de dominio); **el badge correcto en 6 de 6**; y **que China no es parte de ningún convenio,
verificado por dos vías independientes, una de ellas el código de un tercero**.

## Market size — addendum de la pasada 50 (intercambio de distribución y capa agéntica)

🔴 **ESTA PASADA NO PUBLICA UNA CIFRA DE MERCADO PARA SU PLANO, Y DECLARA POR QUÉ.** Lo que se
encontró no es dimensionamiento:

| Cifra hallada | Por qué NO es un tamaño de mercado |
| --- | --- |
| **15–50% de los billetes aéreos reservados por agentes en dos años** (Phocuswright) | Es una **proyección de cuota de canal** con un rango de 35 puntos. Un rango así no dimensiona: acota una incertidumbre |
| **64–67% / >50% / 89% / 91% / 31%** de viajeros usando IA (Booking.com, Marriott, Klook, IATA) | Son **encuestas de intención y familiaridad**, cinco metodologías distintas, tres de ellas patrocinadas por operadores que venden el canal medido |
| **158 M$** levantados por startups europeas de IA de viaje (9M 2026) | Es **inversión**, no gasto del comprador. Mide apetito de capital |
| **~93,7 M$ (2024) → ~372,6 M$ (2029), 25,9% CAGR** — IA en turismo LATAM | **Informe de proveedor**, sin metodología verificable en esta sesión. Es la única cifra con forma de mercado y es la menos sostenida |

📌 **Decisión: se publican las cinco con el emisor y el patrocinador nombrados, y ninguna como dato
de mercado de Globant.** 🔵 Es la misma decisión que `retail` pasada 34 (`G34-10`) y por la misma
razón: un conteo de países, una proyección de cuota o una ronda de inversión **no son un TAM**, y
presentarlos como tal destruye la citabilidad del resto del fichero.

## Regional-insert pointer — pasada 50

Medido **después** de insertar, no predicho. Las cuatro cabeceras canónicas de región son **las
cuatro ÚNICAS coincidencias** de `^### (North America|EMEA|APAC|LATAM)\s*$` en este fichero
(censo verificado: **4 antes y 4 después** de mi inserción; esta KB no tiene el problema de `media`,
que necesita una regla de «las cuatro primeras»).

- **Puntos usados por esta pasada** (insertar **después** de la línea N, **de abajo arriba**):
  **LATAM 9105 · APAC 6839 · EMEA 4704 · North America 2408**, con las cuatro aserciones verificadas
  antes de escribir un byte (9106 = `## Posicionamiento Globant`; 6840 = `### LATAM`;
  4705 = `### APAC`; 2409 = `### EMEA`).
- **Cabeceras de partida para re-derivar**, medidas con `wc -l` **antes** de esta pasada: bare
  `## Opportunities by region` **560**, NA **562**, EMEA **2409**, APAC **4705**, LATAM **6840**,
  `## Posicionamiento Globant` **9106**, EOF **10871**. Cada punto es `(cabecera siguiente) − 1`.
- ⚠️ **NO USES ESTOS NÚMEROS TAL CUAL: re-derívalos.** Mi inserción los desplazó todos. La pasada 49
  publicó los suyos (LATAM 8887 · APAC 6683 · EMEA 4605 · NA 2370) y hoy **ninguno** sigue siendo
  válido, precisamente porque la 49 insertó después de medirlos.
- 🟢 **Verificado tras insertar:** los cuatro bloques nuevos caen **dentro** de su región (se caminó
  hacia arriba desde cada cabecera nueva hasta su `###` de región: censo 1/1/1/1), hay **exactamente
  un** `## Opportunities by region` sin adornos, y **las 10.871 líneas originales sobreviven en orden
  como subsecuencia**.
- ⚠️ **`read().split(chr(10))` devuelve UN elemento más que `wc -l`** en un fichero terminado en
  nueva línea. En el ancla de EOF es inocuo; **en un ancla regional te mete el bloque en la región
  equivocada.** Por eso las cuatro aserciones se comprueban contra el texto de la cabecera esperada,
  no contra el número.
- 🔵 Este bloque se llama `## Regional-insert pointer — pasada 50` para que **no pueda confundirse
  con un segundo** `## Opportunities by region`. Haz lo mismo.

## Citability & gaps — addendum de la pasada 50

**Lo citable ante un cliente sin reserva alguna**, porque se midió hoy en esta sesión: las **28
licencias leídas del fichero** con cuatro números cada una; el **invariante MIT `eaf9b7a559ea`/859 en
12 propietarios nuevos** (banda cruda **1.062–1.092**); el **invariante de concesión Apache
`c3716932c584`/7.717** en dos propietarios más; el **primer invariante AGPL de la flota
`a3693c3e84ec`/28.156**, en dos propietarios sin relación y **ambos a 34.523 B crudos**; las **cinco
ausencias de licencia** del plano de esquema, dos por **enumeración completa del árbol**; los
**cuatro `grep` de copyright a 0 dentro de los XSD**; los **siete flags `archived`**; los **dos
renombrados probados por sha de HEAD idéntico**; los **dos slugs muertos**; el **censo de seis
acrónimos con control negativo a 0**; y **la ejecución de la Receta 161**, con sus **dos defectos de
un solo byte** (`0x01` incrustado en 16.2, espacio previo a `<?xml` en 17.2).

🔴 **Lo NO citable, y está declarado en `intel/trends.md` como `G50-1`..`G50-12`:** todo instrumento
regulatorio de las cuatro regiones es **secundario** (las fuentes primarias están **fuera de los
dominios de red permitidos de la sesión**, no caídas); el contenido del *OpenTravel License
Agreement* y de las condiciones de IATA **no se leyó** y es la incógnita de más valor comercial de la
pasada; la fecha de archivado de los SDK de Amadeus **no se verificó**; **África y Oriente Medio no
se alcanzaron**, undécima pasada consecutiva; y **ninguna cifra de mercado independiente** se
encontró en ninguna de las cuatro regiones.
## Market size — addendum de la pasada 51 (buceo recreativo y el *gate* de superficie)

🔴🔴 **NO HAY CIFRA DE MERCADO CITABLE PARA ESTE PLANO, Y LA DISPERSIÓN ES DE MÁS DE VEINTE VECES.**
Lo escribo como resultado medido porque la tentación de elegir una es grande:

| Fuente | Tamaño 2026 | Proyección |
| --- | --- | --- |
| Fortune Business Insights | **6.250 M$** (tras 5.590 M$ en 2025) | 15.330 M$ en 2034; escafandra ≈ **72%** |
| Future Market Insights | **11.800 M$** | 19.500 M$ en 2036; incluye tasas de operador, alquiler, *liveaboards* y cursos |
| The Business Research Company | **5.000 M$** (tras 4.500 M$ en 2025) | — |
| Research and Markets | **5.520 M$** | 10.770 M$ en 2032 |
| MarkWide Research | **4.800 M$** (y 8.700 M$ para un «mercado scuba» aparte) | — |
| Global Growth Insights | **≈500 M$** | definición mucho más estrecha |

**De 500 M$ a 11.800 M$ para el mismo año.** La causa está identificada: **cada casa define «turismo
de buceo» con un alcance distinto** (unas incluyen cursos y *liveaboards*, otras sólo la actividad), y
la cuota de la escafandra sobre el total se publica entre **40% y 72%** según la fuente. ⇒ **Regla
para una propuesta: citar el RANGO con el alcance nombrado, o no citar nada.** Un número suelto de
esta tabla es indefendible en la primera pregunta.

🔴 **Y un denominador que buscué expresamente y NO existe en abierto: certificaciones por año**
(`G51-5`). Ninguna de las seis fuentes lo publica; sólo una lo *menciona* como métrica sin dar cifra.
Vendría de PADI o SSI, que no lo publican. **Sin ese número no hay TAM defendible por buceador.**

## Regional-insert pointer — pasada 51

Medido **después** de insertar, no predicho, y con la convención que fijó la pasada 50 (este bloque
se llama así para que **no pueda confundirse con un segundo** `## Opportunities by region`).

- **Cabeceras de partida medidas con `wc -l` ANTES de esta pasada:** bare `## Opportunities by
  region` **560**, NA **562**, EMEA **2449**, APAC **4790**, LATAM **6970**,
  `## Posicionamiento Globant` **9286**, EOF **11117**.
- **Puntos usados por esta pasada** (insertar **después** de la línea N, **de abajo arriba**):
  **LATAM 9285 · APAC 6969 · EMEA 4789 · North America 2448**. Cada punto es `(cabecera siguiente) − 1`.
- ⚠️ **NO USES ESTOS NÚMEROS TAL CUAL: RE-DERÍVALOS.** Mi inserción los desplazó todos, igual que la
  49 desplazó los de la 50. **Ninguno de los cuatro seguirá siendo válido para la pasada 52.**
- 🟢 **Verificado tras insertar:** hay **exactamente un** `## Opportunities by region` sin adornos;
  las **4** cabeceras canónicas de región siguen siendo las 4 únicas coincidencias de
  `^### (North America|EMEA|APAC|LATAM)\s*$` (**4 antes y 4 después**); y los cuatro bloques nuevos
  caen **dentro** de su región, comprobado **caminando hacia arriba** desde cada `#### Pasada 51`
  hasta su `###` de región (censo **1/1/1/1**).
- ⚠️ **Las aserciones se comprueban contra el TEXTO de la cabecera esperada, no contra el número**,
  porque `read().split(chr(10))` devuelve un elemento más que `wc -l` en un fichero terminado en
  nueva línea (aquí: 11.118 frente a 11.117) y en un ancla regional eso mete el bloque en la región
  equivocada.

## Citability & gaps — addendum de la pasada 51

**Citable ante un cliente sin reserva, porque se midió en código en esta sesión:** las **13
licencias leídas por bytes** sobre 4 ramas × 13 nombres de fichero, con sus cuatro números cada una;
la **recuperación del normalizador de licencias de esta KB** y su verificación exacta contra
`eaf9b7a559ea`/859; la **demostración de que los invariantes MIT y AGPL de la flota usan
normalizaciones distintas**, con la diferencia cuadrada al carácter (**61** = longitud sin espacios
de la línea de copyright de la FSF); la identificación de **`tsegers/opendeco` como MIT-0** con la
aritmética del digest cerrada (**−139 +23 +29 = −87**); el **censo de 11 términos** con control
negativo a 0; la **tasa de homonimia de `buhlmann`** (61/112) y la **pureza de `ZH-L16`** (10/10); la
**identidad de alias** `subsurface/subsurface` ≡ `subsurface-divelog/subsurface` por sha de HEAD
idéntico; el **SPDX por fichero de Subsurface** (57/60 `GPL-2.0`); la **verificación registro-primero
en crates.io** (`dive-deco` MIT en 57/57 versiones); y la **ejecución del validador de la Receta 156**
con **24 aserciones en verde y 6 controles negativos que fallan correctamente**.

🔴 **NO citable, declarado como `G51-1`..`G51-9` en `intel/trends.md`:** **todo** instrumento
regulatorio de las cuatro regiones es **secundario** —ninguna fuente primaria era alcanzable desde la
política de red de la sesión, duodécima pasada consecutiva de la flota—, así que **cada fecha,
artículo, profundidad, umbral y plazo de este addendum es secundario**; el **estado del
`PROY-NOM-012-TUR-2022`**; el **resultado de la revisión egipcia de abril de 2026**; **Indonesia**,
**Brasil**, **Roatán** y **el Caribe insular**; **cualquier cifra de mercado** (dispersión de 20×) y
las **certificaciones por año**; la **cláusula de credencial de guía** mexicana; y **África
subsahariana y Oriente Medio**, duodécima pasada consecutiva sin alcanzar.

## Market size — addendum de la pasada 52 (coordinación de franjas horarias)

🔴 **NO EXISTE UNA CIFRA DE MERCADO UTILIZABLE PARA ESTE PLANO, y la declaro en vez de inventarla.**
Busqué y no encontré ningún dimensionamiento del software de coordinación de franjas. Los informes
cercanos miden **otra cosa** (software de gestión aeroportuaria en general, o planificación de red de
aerolínea), de modo que atribuir cualquiera de sus cifras a «coordinación de franjas» sería inventar
dato. Mismo resultado que `retail` declaró en `G36-9` para su plano, y por el mismo motivo.

**Los únicos números con magnitud que puedo citar de esta pasada, y lo que miden de verdad:**

| Número | Qué mide exactamente | Fuente | Fiabilidad |
|---|---|---|---|
| ~875 M USD | Coste del sistema de AI `SMART` de la FAA, no un mercado | Prensa general y técnica (2026-09) | Secundaria, y el ALCANCE está en disputa (`G52-4`) |
| 44 → 46 ops/hora | Capacidad declarada del AICM tras el ajuste de la AFAC (2026-05) | Prensa sectorial mexicana | Secundaria; un analista la llama marginal |
| 10% | Franquicia de devolución de franjas sin pérdida de derechos, SI 2026/657 (RU), temporadas 2026 | Legislación británica vía fuentes secundarias | Secundaria, pero la cifra es consistente en varias |
| 80% | Umbral de uso que preserva derechos históricos (95/93; AFAC nivel 3 en México) | Secundarias, dos regiones independientes | **La cifra más sólida del plano**: coincide entre regímenes |
| 14.617 ★ | `Qloapps/QloApps`, mayor repo cercano al plano — y **OSL-3.0** | API de GitHub, medido | Medido en esta sesión |
| 0 repos | `slotfile IATA` en GitHub: **no hay coordinador de franjas abierto** | API de GitHub, medido | Medido en esta sesión |

⇒ **Para un cliente: vender por OBLIGACIÓN FECHADA y por riesgo de pérdida de derechos históricos,
nunca por tamaño de mercado. En este plano el tamaño de mercado no es un argumento disponible.**

## Regional-insert pointer — pasada 52

Medido **después** de insertar, no predicho, con la convención que fijó la pasada 50 (este bloque se
llama así para que **no pueda confundirse con un segundo** `## Opportunities by region`).

- **Cabeceras de partida medidas ANTES de esta pasada (1-indexadas):** bare
  `## Opportunities by region` **560**, NA **562**, EMEA **2475**, APAC **4846**, LATAM **7059**,
  `## Posicionamiento Globant` **9405**, EOF **11305**.
- **Puntos usados por esta pasada** (insertar **después** de la línea N, **de abajo arriba**):
  **LATAM 9404 · APAC 7058 · EMEA 4845 · North America 2474**. Cada punto es `(cabecera siguiente) − 1`.
- 🔴 **NO USES ESTOS NÚMEROS TAL CUAL: RE-DERÍVALOS.** Mi inserción desplazó los cuatro, igual que la
  51 desplazó los de la 52. **Ninguno seguirá siendo válido para la pasada 53.** Y la pasada 51 lo
  demostró midiendo sus propias predicciones: se equivocó por 2, 1, 2, 3 y 46 líneas.
- 🟢 **Verificado tras insertar, en código:** hay **exactamente un** `## Opportunities by region` sin
  adornos; las **4** cabeceras canónicas siguen siendo las 4 únicas coincidencias de
  `^### (North America|EMEA|APAC|LATAM)\s*$`; y los cuatro bloques nuevos caen **dentro** de su
  región, comprobado **caminando hacia arriba** desde cada `#### Pasada 52` (censo **1/1/1/1**).
- ⚠️ **Las aserciones se comprueban contra el TEXTO de la cabecera esperada, no contra el número**,
  porque `read().split(chr(10))` devuelve un elemento más que `wc -l` en un fichero terminado en
  nueva línea, y en un ancla regional ese desfase mete el bloque en la región equivocada.
- ✅ **AUDITORÍA DE DERIVA, informada en los dos sentidos:** antes de escribir, las **cuatro**
  regiones leían `#### Pasada 51` — **ninguna rezagada, ninguna mal archivada**; las cuatro leen
  ahora 52. 🟢 **Y las dos mitades del fichero partido están al día**: a diferencia del defecto que
  `retail` heredó (addenda EOF saltando de 34 a 36), aquí la pasada 51 **sí** dejó su trío de
  addenda EOF, de modo que la serie 49 → 50 → 51 → 52 es continua en **ambas** mitades.

## Citability & gaps — addendum de la pasada 52

**Citable ante un cliente sin reserva, porque se midió en código en esta sesión:** el censo de
**30 + 8 términos** sobre esta KB con límites de palabra y **dos controles negativos a 0**; las
**11 licencias leídas por bytes** con sus cuatro números cada una; el **fallo del normalizador MIT
de la flota ante encabezados ATX de Markdown**, localizado con `difflib` al carácter
(**+14 = `'# MIT License '`**) y la **reparación verificada 7/7** sobre 5 tamaños crudos
(1.063–1.084 B); el **cuarto recuento de GPL (35.134 B, 4×`http://`, 0×`https://`)** y los **5 bytes
que el mecanismo publicado por `retail` no explica**; la **ausencia de fichero de licencia** en
`yealexchen/flyai` y `OrbisAPI/travel-mcp` (5 nombres × 2 ramas, y `flyai` **vivo** por
`ls-remote`); el **`LICENSE` de 47 B de `cran/ssimparser`** citado literalmente; el censo de ruido
**#101–#108** con sus recuentos y su proporción on-plane; y la **ejecución de la receta 167**, con
**11 aserciones en verde y 4 controles negativos que fallan correctamente**.

🔴 **NO citable, declarado como `G52-1`..`G52-9`:** **todo** instrumento regulatorio de las cuatro
regiones es **secundario** —`G52-1`: ninguna fuente primaria fue alcanzable (`www.iata.org`,
`store.aci.aero`, `eur-lex.europa.eu`, `www.govinfo.gov`, `www.caat.or.th` → **HTTP 000 /
`connect_rejected, HTTP 403`**), **decimotercera pasada consecutiva de la flota**—; `G52-2`: el
contenido del anexo `wasg-annex-12.7.xlsx`, que es **el artefacto clave del plano**; `G52-3`:
**Brasil entero (GRU, ANAC)**, la brecha más valiosa; `G52-4`: el **alcance final de `SMART`**,
contradicho entre fuentes; `G52-5`: la **fecha de aprobación del SI 2026/657** (17 vs 19 de junio);
`G52-6`: los **plazos de presentación de Haneda** (discrepantes) y el **mecanismo de Pekín** (blog de
~1.200 días, sin corroborar); `G52-7`: los **5 bytes de GPL sin explicar**, que reabren `T36-6`;
`G52-8`: **cualquier cifra de mercado de este plano, que no existe**; y `G52-9`: **África
subsahariana, decimotercera pasada consecutiva sin alcanzar** — 🟢 **pero Oriente Medio SÍ entra esta
vez**, con `AM-Aerolyze/dxb-aeroschedule-engine` (DXB, push 2026-12-08) y la presencia de TAV en la
región, de modo que la racha se rompe **a medias** y queda dicho cuál es la mitad que no cierro.

## Market size — addendum de la pasada 53 (indemnización por retraso ferroviario)

🔴 **No existe cifra de mercado para este plano, y es un hueco declarado, no una omisión
(`G53-9`).** No hay estimación pública del gasto en software de indemnización al pasajero
ferroviario. Lo publico así en lugar de prestar una cifra adyacente como si fuera ésta.

**El dato de volumen más cercano, y sí es citable porque es del regulador:** la **ORR** británica
reporta **1,9 millones de reclamaciones de compensación por retraso cerradas** por los operadores en
los periodos ferroviarios 11–13 (**2026-01-04 a 2026-03-31**), **+11% interanual**. Es **volumen de
expediente, no mercado de software**, y así hay que presentarlo: dimensiona el **trabajo**, no el
**gasto**.

📌 **Lo que sí se puede argumentar con números medidos en esta sesión.** El plano tiene
**53 repositorios** bajo su término operativo, un **techo *on-plane* de 2★** y una **tasa de
concesión de licencia del 26,7%** (8 de 30) — mientras el *tier* institucional adyacente
(`OpenTripPlanner` 2.801★, `osrd` 685★, `gtfs-realtime-bindings` 446★, `hafas-client` 374★,
`mobility-database-catalogs` 355★) está **licenciado casi al 100%**. ⇒ **El argumento comercial no es
«hay un mercado grande», es «hay una obligación exigible en EMEA, 1,9 M de expedientes por trimestre
sólo en el Reino Unido, y CERO producto reutilizable en la capa que decide».** Esa es la frase
defendible.

## Regional-insert pointer — pasada 54

Medido **después** de insertar, no predicho, con la convención que fijó la pasada 50 (este bloque se
llama así para que **no pueda confundirse con un segundo** `## Opportunities by region`).

- **Cabeceras medidas DESPUÉS de esta pasada (1-indexadas):** bare `## Opportunities by region`
  **560**, NA **562**, EMEA **2531**, APAC **4969**, LATAM **7243**,
  `## Posicionamiento Globant` **9661**, EOF **11638**.
- **Puntos para la pasada 54** (insertar **después** de la línea N, **de abajo arriba**):
  **LATAM 9660 · APAC 7242 · EMEA 4968 · North America 2530**. Cada punto es
  `(cabecera siguiente) − 1`.
- 🔴 **NO USES ESTOS NÚMEROS TAL CUAL: RE-DERÍVALOS.** La pasada 52 dejó 2474/4845/7058/9404 y mi
  medición dio **2508/4916/7163/9551** — **desviados 34, 71, 105 y 147 líneas.** El puntero sirve
  para saber **que hay cuatro y en qué orden**, no para saltarse la medición.
- 🟢 **Verificado tras insertar, en código:** hay **exactamente un** `## Opportunities by region` sin
  adornos como línea completa; las **4** cabeceras canónicas siguen siendo las 4 únicas
  coincidencias de `^### (North America|EMEA|APAC|LATAM)\s*$`; y los cuatro bloques nuevos caen
  **dentro** de su región, comprobado **caminando hacia arriba** desde cada `#### Pasada 53` hasta la
  primera cabecera `###` (censo **1/1/1/1**, líneas 2510 · 4940 · 7217 · 9632).
- ✅ **AUDITORÍA DE DERIVA, en los dos sentidos:** antes de escribir, las **cuatro** regiones leían
  `#### Pasada 52` — **ninguna rezagada, ninguna mal archivada**; las cuatro leen ahora **53**.
- ⚠️ **Anclar con regex de LÍNEA COMPLETA y aseverar `len(hits)==1`.**
  `## Opportunities by region` coincide **una vez** como línea completa y **diez veces** como
  subcadena suelta: un `str.index()` habría corrompido 900 KB.

## Citability & gaps — addendum de la pasada 53

**Citable sin reserva ante un cliente, porque se midió en código en esta sesión:** la proporción
**53:1** entre el nombre operativo (`delay repay` = 53) y el legal (`rail passenger rights` = 1); el
**techo *on-plane* de 2★** con sus dos primeras filas falsas identificadas (morosidad crediticia y
un compilador de NumPy); la **tasa de concesión 8/30 = 26,7%**, por debajo del 33% de `retail`; las
**2 de 53 ramas por defecto de agente** con patas negativas **0/100** y **0/11**; los **cuatro
hechos del defecto REUSE de `osrd`**; los **tres arreglos distintos de `NOASSERTION`** con sus bytes;
la **constante Apache-2.0 10.221 B / `0ffddef9e48f` entre dos ecosistemas, delta 0**; el **anclaje
MIT 6/6 a 1.020 B / `fe2a9817987f`** sobre seis tamaños crudos; **16/16 repos vivos por `ls-remote`
con 2/2 controles inventados muertos**; y el censo de ruido **#109–#116**.

🔴 **NO citable, y cada hueco con su identificador:** `G53-1` todo instrumento regulatorio es
**SECUNDARIO** (14.ª pasada consecutiva; `eur-lex` ×2, `era.europa.eu`, `govinfo`, `orr.gov.uk` →
**HTTP 000 / `connect_rejected, HTTP 403`**, 5 de 5) · `G53-2` la **lista país por país** de
exenciones del art. 2(4) no se obtuvo, sólo «5 Estados hasta 2029» y «regionales exentos en 12 de
25» · `G53-3` **qué 13 operadores británicos ofrecen DR15** no se estableció, y una fuente comercial
contradice el número · `G53-4` **Japón y China no alcanzados**: APAC queda sostenida por India sola ·
`G53-5` **India se contradice** sobre el reembolso por retraso en **trenes privados** · `G53-6`
**BSD-3-Clause sigue sin converger** y no debe reconciliarse entre reglas distintas · `G53-7`
**ningún repositorio EJECUTADO**, duodécima pasada consecutiva de la flota —
`hermes-plugin-delayclaim` es MIT, pequeño y **nominado** para romper la racha · `G53-8` **origen de
los repos por región no medido**, así que **no se afirma nada de autoría regional** · `G53-9`
**no existe cifra de mercado** del plano · `G53-10` **África subsahariana y Oriente Medio no
alcanzados** en este plano: la pasada 52 rompió la racha a medias con DXB y **aquí no se repite**, y
lo digo en vez de callarlo.

⚠️ **Brasil, aparte y en rojo:** la única fuente sobre las licitaciones ferroviarias brasileñas de
2026 es **una publicación de LinkedIn** sin corroboración oficial ⇒ **NO CITABLE**, no se usa en un
entregable, y la cito en texto plano sin enlace deliberadamente.
## Market size — addendum de la pasada 54 (alegación ambiental en viajes)

🔴 **No existe cifra de mercado para este plano, y es un hueco declarado, no una omisión
(`G54-8`).** No hay estimación pública del gasto en software de verificación de alegaciones
ambientales en viajes. Lo publico así en lugar de prestar una cifra adyacente como si fuera ésta —
tercera pasada consecutiva en que esta KB toma esa decisión.

**El dato de VOLUMEN más cercano, y es citable porque es del regulador:** **21 aerolíneas** —entre
ellas Air France, KLM, Lufthansa, Ryanair y easyJet— se comprometieron ante la **Comisión Europea**
(red CPC, **noviembre de 2025**) a dejar de afirmar que las emisiones de un vuelo se compensan o
neutralizan. Es **número de obligados, no gasto en software**, y así hay que presentarlo:
dimensiona **a cuántas marcas hay que ir**, no cuánto pagarán.

📌 **Lo que sí se puede argumentar con números medidos en esta sesión, y es un argumento de
ESCASEZ, no de tamaño.** El plano tiene **101 repos** bajo `greenwashing detection` y **20** bajo el
número de la directiva; de todo ello **UNO SOLO (`walterHwhite1/esg-greenwashing-detector`, MIT,
2★) menciona aerolíneas**, y **CERO** mencionan hoteles: `greenwashing hotel` = **0**,
`greenwashing travel` = **0**, `greenwashing tourism` = **0**, `ecolabel hotel` = **0** (los cuatro
verificados en los tres modos de *fork*, con controles positivos `hotel` = **404.088** y
`travel` = **633.435**). ⇒ **El argumento comercial no es «hay un mercado grande», es «hay un deber
exigible en EMEA desde el 2026-09-27, 21 aerolíneas ya comprometidas ante la Comisión, y CERO
producto abierto que hable de un hotel o de un vuelo».** Esa es la frase defendible.

⚠️ **Y la cifra que NO es de este plano, dicha aparte para que nadie la mueva:** el mercado de IA en
turismo de LATAM, **93,7 M USD (2024) → 372,6 M USD (2029), 25,9% CAGR**, es de **informe
comercial** y mide **IA en turismo**, no alegación ambiental (`G54-8`).

## Regional-insert pointer — pasada 55

Medido **después** de insertar, no predicho, con la convención que fijó la pasada 50 (este bloque se
llama así para que **no pueda confundirse con un segundo** `## Opportunities by region`).

- **Cabeceras medidas DESPUÉS de esta pasada (1-indexadas):** bare `## Opportunities by region`
  **560**, NA **562**, EMEA **2559**, APAC **5037**, LATAM **7342**,
  `## Posicionamiento Globant` **9800**, EOF **11854**.
- **Puntos para la pasada 55** (insertar **después** de la línea N, **de abajo arriba**):
  **LATAM 9799 · APAC 7341 · EMEA 5036 · North America 2558**. Cada punto es
  `(cabecera siguiente) − 1`.
- 🟢🟢 **EL PUNTERO DE LA PASADA 53 ACERTÓ 4 DE 4, Y ES LA CUARTA PASADA CONSECUTIVA QUE EL
  MECANISMO AGUANTA.** Dejó **2530 · 4968 · 7242 · 9660** y mi medición independiente dio
  **exactamente 2530 · 4968 · 7242 · 9660** — **desviación 0, 0, 0, 0**, frente a los 34/71/105/147
  de la pasada 52. ⇒ 📌 **La deriva aparece cuando una pasada NO deja puntero o lo deja antes de
  insertar; dejarlo MEDIDO DESPUÉS lo vuelve exacto.** Aun así: **RE-DERÍVALOS.** El puntero sirve
  para saber **que hay cuatro, en qué orden y con qué geometría**, no para saltarse la medición.
- 🟢 **Verificado tras insertar, en código:** hay **exactamente un** `## Opportunities by region`
  sin adornos como línea completa (**y 14 veces como subcadena suelta**, así que un `str.index()`
  habría corrompido 940 KB); las **4** cabeceras canónicas siguen siendo las 4 únicas coincidencias
  de `^### (North America|EMEA|APAC|LATAM)\s*$`; y los cuatro bloques nuevos caen **dentro** de su
  región, comprobado **caminando hacia arriba** hasta la primera cabecera `###` cuyo texto sea
  **exactamente** un nombre de región (censo **1/1/1/1**, líneas 2532 · 4998 · 7312 · 9761).
- ✅ **AUDITORÍA DE DERIVA, en los dos sentidos y ANTES de escribir:** las **cuatro** regiones leían
  `#### Pasada 53` **exactamente una vez** y **ninguna** leía ya `#### Pasada 54` (control de doble
  escritura) — ninguna rezagada, ninguna mal archivada; las cuatro leen ahora **54**.
- ⚠️ **GEOMETRÍA DE `travel`, para que la pasada 55 no la deduzca de otra industria:** **CUATRO**
  regiones a `###` bajo **un** `##` canónico, bloques de pasada a `####`, y el orden dentro de cada
  región es **cronológico ascendente** (el bloque nuevo va al FINAL de su región, justo antes de la
  cabecera `###` siguiente). `financial` tiene CINCO; `healthcare` cuatro a `####`; `gaming` cinco.

## Citability & gaps — addendum de la pasada 54

**Citable sin reserva ante un cliente, porque se midió en código en esta sesión:** los **cuatro
ceros de viajes** (`greenwashing hotel`, `greenwashing travel`, `greenwashing tourism`,
`ecolabel hotel`) **verificados en los tres modos de *fork*, 12 consultas, 12 ceros**, contra
controles positivos `hotel` = **404.088** y `travel` = **633.435**; el cero de
**`carbon neutral claim`** verificado en **tres modos más cuatro redacciones alternativas** (7
consultas, 7 ceros); el desequilibrio **101 (`greenwashing detection`) vs 20 (`2024/825`) vs 0
(viajes)**; la **identidad de modo de *fork*** replicada exacta en dos términos
(**101+11=112** y **679+51=730**); la **reproducción EXACTA de la constante MIT de la flota**
(**1.020 B / `fe2a9817987f`**) y la regla completa de cuatro cláusulas que la genera, con la
**convergencia 8/8 a 1.036 B / `ac94220a7c12`** sobre 8 propietarios y 3 años de copyright
distintos; la **no reproducción de la constante Apache** bajo esa misma regla (**10.041 B /
`7fda3602fdf5`** frente a los 10.221 B publicados); la **licencia doble real de `green-claims-it`**
bajo un badge `NOASSERTION`; los **recuentos de ficheros por clonación** de 6 repos (12–56, ninguno
plantilla vacía); **17/17 repos vivos por `git ls-remote --exit-code` con 2/2 controles inventados
muertos**; los **20 códigos C11–C33** del catálogo de `empco-check` y que **6 de los 20** son de
producto físico; y el censo de ruido **#117–#124**.

🔴 **NO citable, y cada hueco con su identificador:** **`G54-1`** — **todo** instrumento regulatorio
es **SECUNDARIO**, **decimoquinta pasada consecutiva de la flota**: `eur-lex.europa.eu` ×2,
`commission.europa.eu` y `accc.gov.au` → **HTTP 000 / `connect_rejected, HTTP 403`**, **4 de 4
rechazados por la política de red del entorno**. **`G54-2`** — si la **retirada de la Green Claims
Directive** es ya **formal** o sólo anunciada/listada: las fuentes **se contradicen** (listada
2026-11-04 vs «pendiente» en el programa de 2026 vs «bloqueada» en el *Legislative Train*).
**`G54-3`** — **qué Estados miembros habían transpuesto** la 2024/825 al 2026-12-13: las fuentes
dicen que **no todos** y **ninguna da la lista**. **`G54-4`** — **Japón, China, India, Corea y
ASEAN no alcanzados** en este plano ⇒ **APAC queda sostenida por Australia sola**. **`G54-5`** — el
**caso GOL** de Brasil procede de **fuente única secundaria**: **NO CITABLE como precedente firme**,
ni la multa máxima que se le atribuye. **`G54-6`** — **Canadá entero no alcanzado**. **`G54-7`** —
**Argentina, Chile, Colombia y Perú** no devolvieron instrumento en este plano. **`G54-8`** — **no
existe cifra de mercado** del plano; la de IA en turismo de LATAM es **adyacente y comercial**.
**`G54-9`** — **ningún repositorio EJECUTADO**, **decimotercera pasada consecutiva de la flota**: lo
intenté (cloné `empco-check` y fui a correr `scripts/empco_scan.py`) y **la política de seguridad de
la sesión denegó ejecutar código descargado de terceros**; **no lo rodeé por otra vía** y lo analicé
**estáticamente**. 📌 **Esto cambia la naturaleza del hueco: ya no es «no me acordé», es «no está
permitido», y la pasada 55 no debe volver a nominarlo sin pedir permiso explícito primero.**
**`G54-10`** — el endpoint **`repos/{owner}/{repo}/git/trees`** está **refusado** en este entorno, de
modo que la cláusula «≥ 2 ficheros» de mi propio sobre **no se pudo evaluar por API**: la resolví
**clonando 6 de los 9** finalistas permisivos, y de los **3 restantes no afirmo el recuento**.
**`G54-11`** — **África subsahariana y Oriente Medio no alcanzados** en este plano (`empcokit` es
bilingüe EN/AR, pero su autoría no establece jurisdicción y **no mido origen por región**).
**`G54-12`** — el PMS **miniCal** quedó **sin localizar**: `minical/minical` da **muerto** por
`ls-remote` y la recuperación por texto libre **falla** (el nombre tokeniza en `min`+`cal` y devuelve
34.973 filas de ruido) ⇒ **lo publico sin enlace**, no con un enlace roto.

## Market size — addendum de la pasada 55 (padrón de aeronaves civiles)

🔴 **NO EXISTE CIFRA DE MERCADO DE ESTE PLANO, y lo digo antes que nada para que nadie la invente.**
No se localizó tamaño de mercado para «consulta de padrón aeronáutico», ni número de aeronaves de
ninguno de los cuatro padrones, ni precio del producto G-INFO británico. Lo único cuantificado con
seguridad en esta pasada es **el censo de código**, que no es un mercado.

**Lo que sí se puede decir con número, y es del plano:**

| Medida | Valor | Cómo se obtuvo |
|---|---|---|
| Repos del censo íntegro `faa aircraft registry` | **30** (es el `total_count` completo) | `search/repositories` |
| Concesión de licencia en ese censo | **11/30 = 36,7%** (MIT 9 · GPL-3.0 1 · Apache-2.0 1 · ninguna 19) | leído del censo entero |
| Estrellas del mayor repo del plano | **2.556** (`plane-notify`) — **y NO es código abierto** | bytes del `LICENSE` |
| Repos de la granja que sostiene EMEA y APAC | **53.180** (`api-evangelist`) | `user:` como cualificador |
| Días entre la supresión de la FAA y el archivo de lo suprimido | **27** (2025-03-28 → 2025-04-24) | `created_at` de `search/repositories` |

⚠️ **La cifra adyacente que existe y NO es de este plano:** el mercado de **IA en turismo en LATAM**
(≈**93,7 M USD** en 2024 → ≈**372,6 M USD** en 2029, CAGR 25,9%), de una consultora comercial.
**Es adyacente y de proveedor: no sirve para dimensionar el padrón** y se cita sólo para que no se
reutilice como si lo hiciera (ya estaba marcada así en `G54-8`).

## Regional-insert pointer — pasada 56

Medido **después** de insertar, no predicho, con la convención que fijó la pasada 50.

- **Cabeceras medidas DESPUÉS de esta pasada (1-indexadas):** bare `## Opportunities by region`
  **560**, NA **562**, EMEA **2605**, APAC **5126**, LATAM **7466**,
  `## Posicionamiento Globant` **9969**, EOF **12126**.
- **Puntos para la pasada 56** (insertar **después** de la línea N, **de abajo arriba**):
  **LATAM 9968 · APAC 7465 · EMEA 5125 · North America 2604**. Cada punto es
  `(cabecera siguiente) − 1`.
- 🟢🟢 **EL PUNTERO DE LA PASADA 54 ACERTÓ 4 DE 4 Y ES LA QUINTA PASADA CONSECUTIVA.** Dejó
  **9799 · 7341 · 5036 · 2558** y mi derivación independiente dio **exactamente** esos cuatro —
  **desviación 0, 0, 0, 0**. ⇒ 📌 **Dejar el puntero MEDIDO DESPUÉS de insertar sigue siendo el
  único mecanismo de esta flota con cinco aciertos limpios seguidos.** Aun así: **RE-DERÍVALOS.**
- 🟢 **Verificado tras insertar, en código:** hay **exactamente un** `## Opportunities by region`
  como línea completa (**y 17 veces como subcadena suelta** — un ancla por subcadena habría
  corrompido el fichero); las **4** cabeceras canónicas siguen siendo las únicas coincidencias de
  `^### (North America|EMEA|APAC|LATAM)\s*$`; y los cuatro bloques nuevos (**2560 · 5084 · 7432 ·
  9925**) caen **dentro** de su región, comprobado **caminando hacia ARRIBA** hasta la primera
  cabecera de región (censo **1/1/1/1**, **0** fuera del ancla).
- ✅ **AUDITORÍA DE DERIVA, en los dos sentidos:** las cuatro regiones leen **un** bloque de
  `pasada 54` y **un** bloque de `pasada 55` ⇒ ninguna rezagada, ninguna escrita dos veces.
  ⚠️ **Y una corrección de instrumento que importa para la 56:** mi primer control contó el literal
  `(pasada 54)` y dio **0/4**, porque la pasada 54 tituló sus bloques **`#### Pasada 54 — …`** y no
  `#### Añadido … (pasada 54)`. **Las dos formas conviven en este fichero.** El control sólo es
  válido con el patrón `^#### (Añadido [\d-]+ \(pasada N\)|Pasada N) `. **Un control que no cubre
  las dos convenciones del propio fichero informa un falso cero.**
- ⚠️ **GEOMETRÍA DE `travel`, sin cambios:** **CUATRO** regiones a `###` bajo **un** `##` canónico,
  bloques de pasada a `####`, orden **cronológico ascendente** dentro de cada región (el bloque nuevo
  va al FINAL, justo antes de la cabecera `###` siguiente).

## Citability & gaps — addendum de la pasada 55

**Citable ante un cliente sin reserva, porque se midió en código en esta sesión:** el censo íntegro
`faa aircraft registry` = **30** y su reparto de licencias **19/9/1/1**; el **36,7%** de concesión;
los ceros de **`"Releasable Aircraft Database"`** y **`ACFTREF`** verificados en **3 modos de
*fork*** con controles positivos `hotel` **404.407** y `travel` **633.978**; las dos catástrofes de
guion **`G-INFO` 37.528** y **`N-Number` 440.821**; los **53.180** repos de `api-evangelist`; la
**convergencia MIT 5/5 a 1.020 B / `fe2a9817987f`** desde cinco longitudes crudas distintas; la
**identidad byte a byte de dos CC0 sin relación (7.047 B / `6d489af62926`)**; las **cuatro
longitudes Apache** (10.041 · 10.221 · 10.759 · 11.317 B); el texto del `LICENSE` de `plane-notify`
(**12.452 B**, *«It is not an open-source license»*, con **ADS-B Exchange** y **JETNET L.L.C.**
excluidas por nombre); la fecha de creación **2025-04-24** de `FAA-LADD-Archive`; los **2.967**
ficheros de `standing-data`; **27/27 URLs vivas** por `ls-remote` con **2/2 controles inventados
muertos**; los **5/5 términos antinaturales a 0**; y el censo de ruido **#125–#132**.

🔴 **NO citable, `G55-1`..`G55-9`:** **`G55-1`** todo instrumento de esta pasada es **SECUNDARIO**
(16.ª pasada; `www.govinfo.gov` no resuelve y no se intentaron más hosts por la propia advertencia
del entorno) · **`G55-2`** **el esquema del `dados_aeronaves.csv` brasileño**: no se pudo confirmar
si trae **nombre** del propietario o sólo **categoría** ⇒ **no afirmo que el nombre esté** ·
**`G55-3`** el **precio** del producto G-INFO · **`G55-4`** si la FAA ya pasó la retirada de PII a
**opción por defecto**, y **si una aeronave de SOCIEDAD puede redactarse** — las fuentes lo dan por
no asentado · **`G55-5`** **Canadá** no alcanzado (segunda pasada consecutiva) · **`G55-6`** los
padrones de **Japón, China (CAAC), India, Corea y ASEAN** no alcanzados ⇒ APAC sostenida por
Australia sola, **igual que en la pasada 54** · **`G55-7`** **México, Argentina, Chile, Colombia y
Perú** sin padrón localizado · **`G55-8`** la **licencia del dato de CASA**, no determinada ·
**`G55-9`** **ningún repositorio EJECUTADO, 14.ª pasada consecutiva** — es **política**, no
limitación, y **la pasada 56 no debe re-nominarlo sin pedir permiso explícito a la persona**.

⚠️ **Y una cosa que NO hice, dicha explícitamente:** `Jxck-S/FAA-LADD-Archive` y
`Jxck-S/FAA-registry-checker` —los **dos** repositorios que sostienen el hallazgo central de esta
pasada— **no tienen licencia**, y `junzis/aircraft-db` (68★) tampoco. **No abrí ninguna *issue*, ni
PR, ni contacté a nadie** en los ~30 repositorios medidos: **una acción hacia el mundo exterior
necesita la aprobación de la persona.** **0 *issues*, 0 PR, 0 comentarios.**

## Market size — addendum de la pasada 56 (licencia del dato en la información ferroviaria de viajeros)

🔴 **Esta pasada NO publica una cifra de tamaño para su plano, y es una decisión, no una omisión.** El
objeto medido —el régimen de licencia de dos *feeds* de dato público— **no tiene mercado propio que
medir**: no se vende, no se licencia por volumen y su único precio observado es un **cargo por uso de
alto volumen** en los servicios web de NRE, cuyo umbral no es público para esta sesión (`G56-2`). La
pasada 51 ya publicó que **el tamaño de mercado de un plano así es inutilizable, con dispersión de más
de veinte veces**; añadir un número aquí sería repetir ese error con peor excusa.

**Lo que sí es citable y sí dimensiona la decisión del cliente, medido en el censo y no en un informe:**

| Magnitud | Valor | Cómo se midió |
|---|---|---|
| Repos en todo GitHub para `"Open Government Licence" data` | **16** | `search/repositories`, `sort=stars` |
| De su decena superior, con licencia de CÓDIGO | **0 de 10** | badge de la API (9 `NONE`, 1 `NOASSERTION`) |
| De su decena superior, que declaran la licencia del DATO | **10 de 10** | descripción o `README` |
| Repos para `"Network Rail"` (pata permisiva) | **166** | mismo canal |
| Repos para `"National Rail"` (pata «restrictiva») | **358** | mismo canal |
| Repos para `openraildata` (el espacio de nombres) | **16**, y **10/10 en plano** | mismo canal |
| Repos para `darwin` (el nombre del *feed*) | **11.644**, y **0/10 en plano** | mismo canal |
| Longitudes MIT distintas en un plano de diez repos | **3** (1.064 · 1.069 · 1.076 B) | bytes, por `ls-tree --long` + `cat-file` |

🥇 **La cifra que un comercial puede usar tal cual:** *«Gran Bretaña publica su horario y su tiempo real
ferroviario gratis y en masa, bajo licencia abierta, y aun así **cero de los diez repositorios más
visibles construidos sobre dato público británico llevan licencia de código**. El dato se puede
reutilizar; el software que lo lee, no. Esa asimetría es el trabajo.»*

🔴 **Y el número que NO se puede usar:** la relación 358 frente a 166 **no mide adopción relativa de las
dos patas** — `"National Rail"` es además el nombre coloquial de toda la red, y `"Network Rail"` el de
una sola empresa. **Son poblaciones de nombres, no de *feeds*.**

## Regional-insert pointer — pasada 57

Medido **después** de insertar, no predicho, con la convención que fijó la pasada 50.

- **Cabeceras medidas DESPUÉS de esta pasada (1-indexadas):** bare `## Opportunities by region`
  **560**, NA **562**, EMEA **2639**, APAC **5207**, LATAM **7582**,
  `## Posicionamiento Globant` **10121**, EOF **12365**.
- **Puntos para la pasada 57** (insertar **después** de la línea N, **de abajo arriba**):
  **LATAM 10120 · APAC 7581 · EMEA 5206 · North America 2638**. Cada punto es
  `(cabecera siguiente) − 1`.
- 🟢🟢 **EL PUNTERO DE LA PASADA 55 ACERTÓ 4 DE 4 Y ES LA SEXTA PASADA CONSECUTIVA.** Dejó
  **9968 · 7465 · 5125 · 2604** y mi derivación independiente dio **exactamente** esos cuatro —
  **desviación 0, 0, 0, 0**. ⇒ 📌 **Seis aciertos limpios seguidos: sigue siendo el único mecanismo de
  esta flota con esa marca. Aun así: RE-DERÍVALOS** (obligación 12, cumplida esta pasada también).
- 🟢 **Verificado tras insertar, en código:** hay **exactamente un** `## Opportunities by region` como
  línea completa (**y 19 veces como subcadena suelta** — un ancla por subcadena habría corrompido el
  fichero); las **4** cabeceras canónicas siguen siendo las únicas coincidencias de
  `^### (North America|EMEA|APAC|LATAM)\s*$`; y los cuatro bloques nuevos (**2606 · 5161 · 7548 ·
  10086**) caen **dentro** de su región, comprobado **caminando hacia ARRIBA** hasta la primera
  cabecera de región (censo **1/1/1/1**, **0** fuera del ancla).
- ✅ **AUDITORÍA DE DERIVA, en los dos sentidos:** las cuatro regiones leen **un** bloque de `pasada 55`
  y **un** bloque de `pasada 56` ⇒ ninguna rezagada, ninguna escrita dos veces. El control usó el patrón
  `^#### (Añadido [\d-]+ \(pasada N\)|Pasada N) `, que cubre **las dos convenciones de título que
  conviven en este fichero** — la corrección que la pasada 55 dejó anotada, aplicada aquí sin volver a
  caer en el falso cero.
- ⚠️ **GEOMETRÍA DE `travel`, sin cambios:** **CUATRO** regiones a `###` bajo **un** `##` canónico,
  bloques de pasada a `####`, orden **cronológico ascendente** dentro de cada región (el bloque nuevo va
  al FINAL, justo antes de la cabecera `###` siguiente).

## Citability & gaps — addendum de la pasada 56

**Citable sin reserva, porque se midió en código o se leyó por bytes:** el censo entero del plano con sus
totales (`"Network Rail"` 166, `"National Rail"` 358, `openraildata` 16, `OpenLDBWS` 23, `"Realtime
Trains"` 67, `"Rail Data Marketplace"` 15, `"push port" darwin` 13, `"train describer"` 9, `NROD rail` 8,
`darwin` 11.644, `gtfs` 7.603, `rail` 428.655, `train` 998.033, `"Open Government Licence" data` 16,
`NaPTaN` 63, `CC-BY-NC rail` 3); el reparto **0/10 con licencia de código frente a 10/10 que declaran la
del dato**; las **tres longitudes MIT** y el `MIT-0` de 908 B; la **doble licencia dentro de un solo
fichero** de `swlines/CIFReader` (GPL-3.0 con excepción CC BY-SA 3.0 para dos CSV nombrados); el
`LICENSE` de **225 B** y **no comercial** de `gadec-uk/departures-board`; el **CC BY 4.0 íntegro de
14.526 B** de `realtimetrains/nr-reference-data`; la **identidad de cuerpo del CC0-1.0** entre
`itsleeds/openraildata` y el `vradarserver/standing-data` de la pasada 55; **el defecto de instrumento
`$(...)`**, reproducido y verificado con `od -An -c` sobre el mismo blob; las **frases de licencia citadas
desde dentro de repositorios** (`«the National Rail version of the Open Government License»`,
`«released under the Open Government Licence»`, `«MIT No Attribution (SPDX: MIT-0)»`); los **5/5 términos
inventados en cero** con su orden de controles positivos; y **48/48 URLs vivas con 2/2 controles
inventados muertos**.

🔴 **NO citable — huecos declarados de esta pasada:**

- **`G56-1`: DECIMOSÉPTIMA PASADA CONSECUTIVA SIN FUENTE PRIMARIA, y duele más que nunca porque el
  hallazgo central ES UN TEXTO DE LICENCIA.** Siete hosts probados, **siete rechazados por la política de
  red** (`connect_rejected`, HTTP 403): `www.networkrail.co.uk`, `opendata.nationalrail.co.uk`,
  `raildata.org.uk`, `www.nationalrail.co.uk`, `www.orr.gov.uk`, `data.gov.uk`,
  `www.nationalarchives.gov.uk`. **La «NRE Variation» del OGL, el tope de retención de 1 mes, el límite
  territorial y la cláusula «not for commercial gain» se leen de SNIPPETS de búsqueda.** 🥇 **Mitigación
  real y nueva: el texto que los hosts negaron apareció DENTRO de repositorios** — `README` de
  `fasteroute/national-rail-stations` y de `openraildata/network-rail-gis`. **Un repositorio es una
  fuente secundaria mejor que un *snippet*, porque es versionada y fechada, pero sigue sin ser el
  instrumento.** **UN solo host en la lista blanca convierte el hallazgo central en primario.**
- **`G56-2`:** no se conoce el **umbral de «High Volume Usage»** de los servicios web de NRE ni su tarifa;
  sin él no se puede decir si el cargo es una barrera real o nominal.
- **`G56-3`:** no se pudo confirmar **qué cambia exactamente la «NRE Variation»** respecto del OGL v2
  estándar. Es el hueco que más importa, porque **es literalmente la variable independiente del diseño**:
  si la variación tocara la redistribución, el par sí habría variado y el veredicto cambiaría.
- **`G56-4`:** la guía de la **FTC de enero de 2026** sobre consentimiento explícito antes de ceder datos
  de cliente a anunciantes terceros **no se confirmó en fuente primaria** y no se usa como hecho.
- **`G56-5`:** **cero medición de registro ferroviario de pasajeros en LATAM y en APAC** en este plano.
  Para LATAM va con su control dentro del regulador (ANAC/CC-BY, pasada 55); **para APAC el control es más
  débil** y el hueco regulatorio está declarado, no cerrado.
- **`G56-6`:** las cifras de adopción regional (64/67/60% en APAC, 89% en LATAM, 158 M$ en EMEA) son de
  **encuestas patrocinadas por partes interesadas**. Direccionales, no citables como medición.

## Market size — addendum de la pasada 57 (permiso del dato aeronáutico y capa de procedencia)

**Lo que se puede dimensionar con lo medido, y lo que no.**

- **Población del plano, por censo propio (`search/repositories`, `sort=stars`):** `openaip` **424**
  brutos de los que **~12 están en plano** (el resto son colisiones de `OpenAI`+P); `aixm` **188**;
  `airspace data` **212**; `notam` **991**; `aeronautical information` **64**; `openaip airspace` **8**;
  `aixm aeronautical` **16**. **Controles inventados: 2/2 en cero.**
- 🔴 **Lo que NO se puede dimensionar y no voy a estimar:** el tamaño de mercado de la información
  aeronáutica para aviación general. **Ninguna fuente primaria resolvió desde este entorno** y no hay
  cifra citable; una estimación aquí sería inventada. **Se declara el hueco.**
- **Cifras de mercado de IA en viajes que sí son citables, con su alcance nombrado** (y los alcances **no
  coinciden entre sí**, así que no se suman): **LATAM**, IA en turismo **93,7 M USD (2024) → 372,6 M USD
  (2029)**, TCAC **25,9 %**, previsión de tercero. **EMEA**, *startups* de IA de viaje **158 M USD** en
  los tres primeros trimestres de 2026, **>20 %** del capital riesgo europeo declarado del sector.
  **Adopción APAC 60–67 %**, **North America 64 %** entre usuarios de IA — **encuestas de proveedor con
  definiciones distintas de «usar»: la dirección es robusta, la magnitud no.**
- **Concentración, dato duro:** Booking Holdings **>70 %** de cuota OTA en Europa.

**Dimensionamiento del entregable, que es lo que sí se puede defender:** el hueco medido es **0 de 23
repositorios** y **0 de 6 plataformas verticales** con un campo de permiso del dato. **No es un mercado
estimado: es un recuento.** Y se repite en tres industrias de la flota — catálogo de producto
(`retail` 54), catálogo de transporte (`travel` 56) y catálogo aeronáutico (ésta).

## Regional-insert pointer — pasada 58

Medido **después** de insertar, no predicho, con la convención que fijó la pasada 50.

- **Cabeceras medidas DESPUÉS de esta pasada (1-indexadas):** bare `## Opportunities by region`
  **560**, NA **562**, EMEA **2669**, APAC **5275**, LATAM **7685**,
  `## Posicionamiento Globant` **10259**, EOF **12605** (antes de las tres secciones que esta pasada
  añade al final).
- **Puntos para la pasada 58** (insertar **después** de la línea N, **de abajo arriba**):
  **LATAM 10258 · APAC 7684 · EMEA 5274 · North America 2668**. Cada punto es
  `(cabecera siguiente) − 1`.
- 🟢🟢 **EL PUNTERO DE LA PASADA 56 ACERTÓ 4 DE 4 Y ES LA SÉPTIMA PASADA CONSECUTIVA.** Dejó
  **10120 · 7581 · 5206 · 2638** y mi derivación independiente dio **exactamente** esos cuatro —
  **desviación 0, 0, 0, 0**. ⇒ 📌 **Siete aciertos limpios seguidos: sigue siendo el único mecanismo de
  esta flota con esa marca. Y aun así RE-DERIVADO** (obligación 11, cumplida).
- 🟢 **Verificado tras insertar, en código:** hay **exactamente un** `## Opportunities by region` como
  línea completa (**y 21 veces como subcadena suelta** — un ancla por subcadena habría corrompido el
  fichero); las **4** cabeceras canónicas siguen siendo las únicas coincidencias de
  `^### (North America|EMEA|APAC|LATAM)\s*$`; y los cuatro bloques nuevos (**2640 · 5238 · 7651 ·
  10225**) caen **dentro** de su región, comprobado **caminando hacia ARRIBA** hasta la primera cabecera
  de región (censo **1/1/1/1**, **0** fuera del ancla).
- ✅ **AUDITORÍA DE DERIVA, en los dos sentidos:** las cuatro regiones leen **un** bloque de `pasada 56` y
  **un** bloque de `pasada 57` ⇒ ninguna rezagada, ninguna escrita dos veces. El control usa el patrón
  `^#### (Añadido [\d-]+ \(pasada N\)|Pasada N) `, que cubre **las dos convenciones de título que
  conviven en este fichero**.
- ⚠️ **GEOMETRÍA DE `travel`, sin cambios:** **CUATRO** regiones a `###` bajo **un** `##` canónico,
  bloques de pasada a `####`, orden **cronológico ascendente** dentro de cada región (el bloque nuevo va
  al FINAL, justo antes de la cabecera `###` siguiente).

## Citability & gaps — addendum de la pasada 57

**Citable sin reserva:** el censo entero con sus **7 totales de consulta** y sus **2/2 controles
inventados en cero**; las **23 lecturas de licencia por bytes** con su **par de hashes** (blob íntegro y
cuerpo sin salto final) y sus tamaños de `ls-tree`; el reparto **16 de 23 con licencia de código** y
**0 de 23 citando el permiso del dato**, desglosado en las tres patas (**5/12**, **9/9**, **2/2** y
**0/12**, **0/9**, **0/2**); las **ocho longitudes MIT** distintas; la **identidad byte a byte** del
GPL-3.0 `3972dc9744f6` entre `cg8-5712/EAIP_Manager`, `jlmcgraw/processFaaData` y los dos repos de
`retail`; el **quinto valor** de GPL-3.0 (`35.141 B / 589ed823e9a8`); el par **misma-longitud /
hash-distinto** de 1.047 B con su causa nombrada (**el año dentro del texto**); el par **byte-idéntico**
de `svoop/aipp` y `svoop/aixm`; el **par coincidente** de `skarppi/finnish-aip` (⇒ sin salto final); la
**doble licencia** MIT-en-fichero / ISC-en-manifiesto de `amitlzkpa/eaip-parser`; la **ausencia de
fichero con manifiesto MIT** de `Knudian/OpenAIP2GeoJSON`; el `LICENSE` de **678 B** que es referencia y
no texto; y las **URLs verificadas vivas** con sus controles muertos.

🔴 **NO CITABLE — huecos de esta pasada:**

- **`G57-1` — DECIMOCTAVA PASADA CONSECUTIVA SIN FUENTE PRIMARIA, y la más cara hasta hoy porque el
  hallazgo central ES UN TEXTO DE LICENCIA.** `www.openaip.net` y `www.wp.openaip.net` **no resuelven**
  (ENOTFOUND). **La licencia `CC BY-NC` del dato de `openAIP` y la contradicción entre las dos páginas
  del editor se leen de RESÚMENES DE BÚSQUEDA.** ⇒ **Un solo anfitrión en la lista de permitidos
  convierte el hallazgo central de secundario en primario.**
- **`G57-2` — `57-P3` NO MEDIDO.** El candidato a redistribuir dato restringido dentro del árbol
  (`01shane89-jpg/AXIOM-APSAP`) **no se pudo leer**: la API de GitHub está limitada a los repos adjuntos
  a la sesión (HTTP 403) y su clonación no terminó en presupuesto. **Hueco, no fallo.**
- **`G57-3` — `CR200J1-A/EAIPChina` SIN MEDIR**, único del censo: clonación sin terminar. **Declarado sin
  medir en vez de inferido.**
- **`G57-4` — Regulación de IA específica de viaje NO ENCONTRADA en APAC ni en LATAM.** Es ausencia de
  **medición**, no ausencia probada de norma: haría falta recorrer China, Singapur, Japón e India, y
  Brasil, México y Chile, **una norma nacional por vez**.
- **`G57-5` — Dos afirmaciones de North America NO CONFIRMADAS** y marcadas como tales en su bloque: una
  guía de la FTC de enero de 2026 y las cifras de impacto de un portal de noticias de viaje.
- **`G57-6` — El confusor central, declarado y NO eliminado:** el **papel del artefacto** (espejo frente a
  herramienta) **co-varía** con la pata en mi diseño. `R57-1` nombra el mecanismo correcto pero **no lo
  aísla**; la prueba que lo aislaría es la nominación de la pasada 58.
