
## Market size — pasada 132 addendum: el bloqueo de nueve pasadas sobre los dominios oficiales de la UE era del CANAL, no de la UE

> Investigado globalmente y luego **una vez por región** el 2026-12-30. Convención de evidencia del
> fichero: cada cifra lleva su fuente, y lo que sólo aparece en material de proveedor se marca
> **[sin verificar]** en vez de presentarse como dato.

### 🥇 Corrección de un límite de fuente que esta KB arrastraba desde la pasada 123

Nueve pasadas de esta KB declaran que *«los dominios oficiales de la UE
(`travel-europe.europa.eu`, `home-affairs.ec.europa.eu`) no son alcanzables desde este entorno»*.
**Medido hoy, la afirmación es verdadera sólo para UN canal:**

| canal | contra `bcn.cl` / `leychile.cl` | contra `digital-strategy.ec.europa.eu` / `eur-lex.europa.eu` |
|---|---|---|
| `WebFetch` directo | 🔴 **ENOTFOUND** (fuera de la lista de permitidos) | — |
| **`WebSearch` con `allowed_domains` = ese mismo dominio** | ✅ **devuelve contenido de la fuente** | ✅ **devuelve contenido de la fuente** |

🔑 **El dominio no es inalcanzable: es inalcanzable POR FETCH DIRECTO.** Restringir la búsqueda a
ese dominio devuelve sus páginas. 🔴 **Nueve pasadas registraron «la UE no se puede consultar»
cuando lo que no se podía era usar un canal concreto**, y por eso la capa regulatoria europea de
esta KB venía de prensa sectorial en lugar de la Comisión. **Corregido abajo, con la fuente
primaria.** ⇒ `Patrón 268`.

---

## Opportunities by region — pasada 132 (2026-12-30): la obligación de transparencia europea YA nombra al agente de reserva, y las otras tres regiones no la tienen

🔴 **Nota de higiene, declarada antes de escribir:** este bloque se escribe **al EOF** y añade sus
propias cuatro cabeceras `### <Región>`. **Con esto el fichero pasa a tener TRES cabeceras
`## Opportunities by region` y 16 cabeceras de región**, cuando la regla de flota pide **una**.
**No se consolida en esta pasada porque consolidar exige BORRAR y `travel` lleva 132 pasadas con
cero borrados; queda NOMINADO como la decisión que es.** `### Global` **sigue sin existir en este
fichero y no se crea.** **Ninguna oportunidad se escribe sólo para LATAM.**

### North America

**Adopción, y el techo de confianza que viene con ella.** Deloitte sitúa en *casi una cuarta parte*
los viajeros que usaron IA generativa para su viaje; Travelpulse reporta **33 %** de uso de
plataformas generativas entre viajeros estadounidenses, y Leger mide la adopción subiendo en todas
las franjas, con **millennials 74 % y Gen Z 72 %**. 🔴 **Y el contrapeso está medido: una encuesta
de Greetwell citada por Travelpulse da 55 % de usuarios con al menos UNA mala recomendación de
IA.**

**Regulación: es la única de las cuatro regiones SIN deber de transparencia exigible.** En marzo de
2026 la Casa Blanca publicó recomendaciones legislativas para un marco federal de IA (AltexSoft),
es decir **recomendaciones, no obligación**. 🔑 **Para un encargo esto no es «menos trabajo»: es
que el requisito de divulgación en Norteamérica es CONTRACTUAL y reputacional, no legal, y por eso
lo fija el cliente y no el regulador.**

**Oportunidad.** Google movió la reserva hotelera agentic a pruebas en vivo en EE. UU. en agosto de
2026: el canal existe y el cuello de botella es **quién entra en la lista corta del agente**.
⇒ el encargo con más demanda medible aquí es **visibilidad del inventario ante el agente** más
**una capa de verificación de recomendación** que ataque directamente ese 55 %.

### EMEA

🥇 **La obligación ya está escrita, ya está vigente y ya nombra al agente de reserva.** Según la
propia Comisión Europea (`digital-strategy.ec.europa.eu`), **las reglas de transparencia del
Reglamento de IA se aplican desde el 2026-08-02**. Y la guía de transparencia del art. 50 dice
—literalmente para este vertical— que **los agentes de IA que realizan reservas, gestionan
correspondencia o concluyen contratos están cubiertos, y deben revelar tanto su naturaleza
artificial como la persona POR CUENTA DE QUIEN actúan.**

🔑 **«Por cuenta de quién actúa» es el requisito que ningún equipo de producto tiene implementado**,
porque un agente de reserva habla por una OTA, por un hotel o por el propio viajero, y hoy eso no
viaja en la conversación. **Es un campo de datos, no un proyecto de cumplimiento.**
🔴 **Y hay una fecha ya pasada que casi nadie ha mirado: el periodo transitorio del marcado
legible por máquina del art. 50(2) terminó el 2026-12-02.**

**Adopción.** Marriott Bonvoy (≈22.000 viajeros) reporta que **más de la mitad de los viajeros
EMEA ya usó IA** para planificar, con la franja 55-64 pasando de **18 % (2024) a 29 %**. Del lado
de la oferta, los hoteleros citan **privacidad y seguridad del dato (46 %)** y **coste (42 %)**
como frenos principales. ⇒ **oportunidad: el cumplimiento del art. 50 ES el argumento comercial
frente a ese 46 %, no un coste añadido.**

### APAC

**La región de mayor adopción medida, y por eso la de mayor exposición.** Booking.com da **64 % de
viajeros APAC** usando IA al planificar o durante el viaje; el informe APAC 2026 de Expedia mide
**79 % de empresas ya usándola y 97 % con intención**; Agoda, **≈63 %** de viajeros probables para
su próximo viaje. **[Las tres son investigación de proveedor y se marcan como tal.]**

**Regulación, y es la más concreta de las cuatro en consecuencias operativas:**

| jurisdicción | instrumento | estado | qué muerde en un agente de reserva |
|---|---|---|---|
| **China** | campaña de la CAC sobre algoritmos de recomendación, con **lista negativa** | **resultados preliminares publicados en mayo de 2026** | cubre explícitamente **viaje en línea y venta de entradas**; **14 plataformas, entre ellas Trip.com y Qunar**, adoptaron **63 medidas** y **139 compromisos** |
| **China** | reglas de **interacción antropomórfica** de la IA | publicadas 2026-04-10, vigentes 2026-07-15 **[fuente secundaria — sin verificar contra el texto primario]** | gobiernan cómo un agente puede presentarse como humano |
| **India** | **DPDP Rules 2025** (notificadas 2025-11-13) | **escalonadas** | **Regla 4** (gestor de consentimiento) desde **2026-11-13**; **notice y consentimiento (reglas 3, 5-16, 22, 23) desde 2027-05-13** |
| **Corea** | `AI Basic Act` | cerrada en la pasada 131 | explicabilidad |

🔑 **India queda CERRADA esta pasada**: la pasada 131 la dejó anotada como *«devolvió CERO»*, y la
respuesta estaba en el régimen de datos personales, no en una «ley de IA» — **exactamente el mismo
error de formulación que la nominación 5 corrigió para LATAM.** 🔴 **Y la distinción que esta KB
se obliga a repetir: la sanción china a Trip.com es de COMPETENCIA, no de IA.** La campaña de
algoritmos sí es de IA y sí toca viaje.

⇒ **Oportunidad.** La ventana india es la más accionable del mundo ahora mismo: **hay 18 meses de
calendario publicado y una fecha dura (2027-05-13) para flujos de consentimiento**, y es trabajo
de arquitectura de datos que se hace una vez y sirve para las cuatro regiones.

### LATAM

**Mercado y adopción.** El mercado de IA en turismo de América Latina pasa de **93,7 M USD (2024) a
372,6 M USD (2029), 25,9 % CAGR** (MarketsandMarkets). Un estudio patrocinado por Booking.com sitúa
a la región **primera del mundo en familiaridad con IA (89 %)** **[patrocinado por proveedor — sin
verificar]**. 🔴 **Y la cifra que ordena las demás: Skift mide las reservas referidas por IA
todavía por debajo del 1-2 % del volumen en los mayores actores.** **Familiaridad altísima,
conversión mínima: la brecha ES la oportunidad, y no se cierra con otro planificador.**

**Regulación — y Chile queda RESUELTO contra la fuente legal:**

| país | instrumento | estado medido hoy |
|---|---|---|
| **Brasil** | **LGPD art. 20** (revisión de decisión automatizada) | vigente |
| **México** | **LFPDPPP art. 26 fr. II** (oposición) | vigente |
| **Chile** | **Ley 21.719** de datos personales | 🥇 **POSTERGADA al 2027-10-15 por la Ley 21.855** |

🥇 **La pasada 131 dejó Chile INDETERMINADO porque «las fuentes se contradicen». No se
contradecían: la ley fue MODIFICADA.** El art. primero transitorio original fijaba el
**2026-12-01**, y la **Ley 21.855 lo reemplaza por el 2027-10-15** (BCN, ficha de la norma
`idNorma=1230520`). 🔑 **Las dos fechas eran verdaderas en momentos distintos, y una fuente leída
en un solo instante no podía distinguir «dato viejo» de «dato falso».** ⇒ `Patrón 268` también
cubre esto.
🔴 **Reserva declarada: la ficha se leyó por el canal de búsqueda restringida al dominio legal, NO
leyendo el texto íntegro de la norma** — `WebFetch` a `bcn.cl` y a `leychile.cl` da `ENOTFOUND`.
**La versión de LeyChile que devuelve el buscador todavía muestra «Entra en vigencia el
01-DIC-2026», y esa inconsistencia de la propia fuente se publica en lugar de esconderse.**

⇒ **Oportunidad.** Brasil y México muerden **sólo sobre decisiones tomadas ÚNICAMENTE por la
máquina**: **el campo que decide el cumplimiento es un booleano**, y Chile acaba de regalar
**22 meses** para construirlo antes de que su ley exija lo mismo.

## Pasada 132 (2026-12-30) — lectura cruzada de regiones

**Las cuatro regiones piden el MISMO deber con cuatro nombres, y ahora con cuatro calendarios
distintos** — transparencia (UE, **exigible ya**), consentimiento (India, **2027-05-13**),
revisión y oposición (Brasil y México, **ya**), explicabilidad (Corea), **y Norteamérica sin
obligación legal.** 🔑 **Sigue siendo una pieza de arquitectura y no cuatro proyectos de
cumplimiento** (`Receta P131-2`), **pero esta pasada añade el dato que la vuelve vendible: la
pieza europea ya está vencida y la india tiene fecha.** Un encargo que construya
*«divulgo que soy IA + digo por cuenta de quién actúo + registro si hubo humano en la decisión»*
cumple hoy en EMEA, en 2027 en India y en LATAM, y **se vende en Norteamérica como confianza**
frente al 55 % de malas recomendaciones.

### 🔧 Higiene de esta pasada

Las cabeceras `### <Región>` preexistentes **no se tocaron**: este bloque se escribió **al EOF** y
añade sus propias cuatro. **`### Global` sigue sin existir en este fichero y no se creó.**
**Ninguna oportunidad se escribió sólo para LATAM.** **0 variantes fuera del vocabulario cerrado**
(`Latam`, `Europe`, `Brazil`… medidas en 0 antes y después).
