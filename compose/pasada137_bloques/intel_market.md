
## Market size — pasada 137 addendum: la cifra que decide un *engagement* de EMEA no es el régimen de alto riesgo, es el artículo 50, y entró en vigor en agosto de 2026 mientras todo lo demás se aplazaba

> **Serie de ruido #77** (publicación canónica en `agents/trending.md`).

La 136 midió que el **canal de dominio oficial** produce más afirmaciones citables que las cuatro
consultas regionales mandadas (**14 contra 0**). Esta pasada corrió los dos otra vez. Rendimiento,
en número:

| canal | consultas | afirmaciones regulatorias **fechadas y de dominio oficial** |
|---|---|---|
| las 4 consultas regionales mandadas (`AI travel {región} 2026 adoption regulation players`) | 4 | **1** — la sanción de la SAMR china a Trip.com, y **de fuente secundaria** |
| canal de **dominio oficial** (`allowed_domains` sobre `europa.eu`, `gob.pe`) | 2 | **9** |

⇒ El patrón de la 136 **se confirma, y con una corrección de grado**: el canal regional no produjo
exactamente 0 esta vez, produjo **1 y sin fuente oficial**. La relación sigue siendo de orden de
magnitud con **la mitad de consultas**.

### 🔴 El límite de fuente que la 136 atribuyó a UN dominio y es de la CLASE ENTERA

La 136 escribió que *«`www.planalto.gov.br` NO RESUELVE desde esta sesión»*. Medido hoy con
`curl -s -o /dev/null -w '%{http_code}'` y con `WebFetch`:

| host | `curl` | `WebFetch` |
|---|---|---|
| `www.planalto.gov.br` | **403 del proxy** | — |
| `www.gov.br` | **403 del proxy** | — |
| `digital-strategy.ec.europa.eu` | **403 del proxy** | **ENOTFOUND** |
| `www.gob.pe` | **403 del proxy** | — |

🔑 **Ningún dominio oficial es alcanzable desde esta sesión.** El canal de dominio oficial funciona
**sólo a través de `WebSearch` con `allowed_domains`**, que devuelve el resumen del índice, no el
texto. ⇒ **Ninguna cita de norma de esta KB —ni las 14 de la 136 ni las 9 de ésta— se ha leído del
texto primario.** Se citan por dominio oficial, con fecha y número de norma, y **eso es todo lo que
respaldan**. Queda escrito aquí porque afecta retroactivamente a todo lo publicado por ese canal.

## Opportunities by region — pasada 137 (2026-12-30): el deber que ya obliga a un agente de reserva es el de TRANSPARENCIA, no el de alto riesgo, y las cuatro regiones lo tratan distinto

### North America

**Adopción.** Deloitte mide que el uso de IA generativa en planificación de viaje **se triplicó de
2023 a 2025**, con los *millennials* al frente. Skift sitúa las reservas referidas por IA **por
debajo del 1–2 % del volumen** en los mayores actores — y advierte contra citar el porcentaje
exacto. En la Phocuswright Conference 2026 un ponente situó la cuota potencial de los agentes de IA
en **15–50 % de los billetes aéreos en dos años**: es una previsión de ponencia, no un dato.

**Regulación.** La Casa Blanca publicó en **marzo de 2026** recomendaciones legislativas para un
**marco federal único de IA**, que de prosperar desplazaría la colcha de normas estatales. Lo que
hoy vigilan los reguladores norteamericanos, según la cobertura del Skift Data + AI Summit de **mayo
de 2026**, es el **precio algorítmico** y la **discriminación** en recomendación y priorización de
atención al cliente. 🔴 **No hay deber de divulgación federal equivalente al artículo 50 europeo**:
un agente de reserva puede, hoy, no decir que es una IA.

**Actores.** Google llevó la **reserva agéntica de hotel a pruebas en vivo en EE. UU. en agosto de
2026**. Activos en el debate: United, Hilton, Frontier, Airbnb, Booking Holdings, Expedia, Hopper.

**🥇 Oportunidad de estudio.** El riesgo regulatorio aquí **no es de divulgación, es de precio**.
Un agente de reserva para NA necesita **auditoría de precio explicable** —por qué este precio, a
este usuario, en este momento— más que un aviso de «soy una IA». La receta `P135-2` ya existe; lo
que esta pasada añade es la **primitiva de fidelización**:
[gondola-ai/gondola-mcp](https://github.com/gondola-ai/gondola-mcp) (MIT) valora en céntimos por
punto y permite auditar el canje, que es exactamente donde un regulador de discriminación mira.

### EMEA

**Adopción.** El informe EMEA 2026 de Marriott Bonvoy (~22.000 viajeros) mide que **cerca de la
mitad** de los viajeros de EMEA ya usa IA para planificar o investigar, y que el **50 %** se abriría
a reservar alojamiento con ella. En la franja de **55–64 años el uso es del 29 %, frente al 18 % en
2024**. Del lado de la oferta, las barreras hoteleras son **privacidad y seguridad del dato (46 %),
coste (42 %) e integración con sistemas heredados (40 %)**.

**Regulación — el dato que decide, con su fecha.** El **Digital Omnibus on AI**,
**Reglamento (UE) 2026/1744**, se publicó el **24 de julio de 2026** y entró en vigor el **27 de
julio de 2026**. Aplazó:

| obligación | nueva fecha de aplicación |
|---|---|
| alto riesgo **autónomo** (Anexo III) | **2 de diciembre de 2027** |
| alto riesgo **embebido en producto** (Anexo I) | **2 de agosto de 2028** |
| marcado legible por máquina de sistemas generativos **ya en el mercado** | **2 de diciembre de 2026** (vencido hace 28 días) |

🔴 **Y lo que NO se aplazó:** los deberes de **transparencia del artículo 50** están en el capítulo
IV y **se aplican desde el 2 de agosto de 2026**; nunca entraron en el ámbito del aplazamiento. ⇒
🔑 **Un chatbot de reserva en EMEA tiene HOY una obligación de divulgación exigible, y no tiene
—hasta diciembre de 2027— el régimen de alto riesgo.** Es el inverso de cómo se suele presentar el
Reglamento, y cambia qué se construye primero. Nota de grado: de los estándares armonizados sólo se
publicó **uno** (sistemas de gestión de calidad, **octubre de 2026**); el resto sigue en desarrollo.

**Actores.** Las *startups* europeas de IA de viaje levantaron **158 M$ en los tres primeros
trimestres de 2026**, **más del 20 %** de la financiación de riesgo europea declarada del año.
Finnair se cita como **la primera aerolínea del mundo** en crear un *Native Order* sobre Nevio;
Accor, por gestión de ingresos con IA vía IDeaS en toda su cartera.

**🥇 Oportunidad de estudio.** Construir primero la **capa de divulgación y trazabilidad del
artículo 50** —qué dijo el agente, que era una IA, y con qué datos— y dejar el expediente de alto
riesgo para 2027. Base permisiva disponible: `TelivityAI/haip` + `TelivityAI/otaip` (los dos
Apache-2.0). 🔴 **Y la trampa de licencia que esta KB mide:** `n8n-io/n8n`, el orquestador que
cualquiera pondría en el centro, **no se puede facturar** y además **no licencia el contenido de
ninguna rama que no sea `master`**.

### APAC

**Adopción — la más alta medida.** Booking.com sitúa en **64 %** los viajeros de APAC que recurren
a IA al planificar o durante el viaje. Phocuswright da **39 %** en 2025 y **58 %** de los viajeros
activos de mercados clave a finales de 2025. Del lado de la oferta, Expedia mide que **el 79 % de
los negocios de viaje de APAC ya usa IA y el 97 % planea usarla**. Por país (Simon-Kucher 2026):
**China 81 %, Arabia Saudí 76 %, India 71 %, EAU 64 %**.

**Regulación.** 🔴 **El único dato regulatorio que el canal regional devolvió en las cuatro
regiones, y es de fuente secundaria:** la **State Administration for Market Regulation** china
declaró que **Trip.com Group infringió la ley antimonopolio**, con una sanción reportada de
**763 M$**. Se publica **marcado como no verificado por dominio oficial**: la SAMR no está en la
política de red de esta sesión. No es regulación *de IA* — es regulación *de mercado* sobre el
mayor actor de la región, que es lo que condiciona con quién se puede integrar.

**Actores.** Las OTA chinas se posicionan para **exportar su modelo móvil primero a APAC** y luego
selectivamente fuera. Trip.com reportó **+400 % interanual** de volumen de pedidos asistidos por IA
(TripGenie, marzo de 2026). Fliggy publicó su skill `flyai`. Nombrados además: Agoda, Booking.com,
Expedia, Criteo, HBX Group.

**🥇 Oportunidad de estudio.** Es la única región donde la **distribución** ya está resuelta por un
actor con código abierto: [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill)
es **MIT, 1322★ y con push del 2026-11-30**. Un piloto APAC puede **envolver y revender** esa skill
sin negociar licencia. 🔴 **El riesgo de APAC no es normativo, es de concentración**: integrarse
con el actor sancionado por su propio regulador de mercado es una decisión de riesgo de contraparte,
no de ingeniería.

### LATAM

**Adopción y tamaño.** MarketsandMarkets proyecta el mercado de IA en turismo de América Latina de
**93,7 M$ en 2024 a 372,6 M$ en 2029**, un **CAGR del 25,9 %** — es una proyección de consultora, no
un dato medido. Un estudio patrocinado por Booking.com sitúa a LATAM **primera del mundo en
familiaridad con la IA, con un 89 %** que dice conocerla y saber cómo funciona. Skift sostiene que
la dependencia regional del buscador crea condiciones para una adopción rápida del descubrimiento
dirigido por IA.

**Regulación — la región con la norma vinculante más completa, y nada específico de turismo.**

| norma | fuente | fecha | qué obliga |
|---|---|---|---|
| **Decreto Supremo 115-2025-PCM**, reglamento de la **Ley 31814** (Perú) | `gob.pe` | publicado **9-sep-2025**, en vigor a los **90 días hábiles** | 6 títulos, 36 artículos. Enfoque **por riesgo**: usos de riesgo inaceptable **prohibidos**; alto riesgo sólo con **supervisión humana**. Autoridad: PCM / Secretaría de Gobierno y Transformación Digital. Prohibiciones explícitas de usos **manipulativos o engañosos**; exige atender necesidades diferenciadas de mujeres, menores, mayores y personas con discapacidad |
| **Directiva 002-2026-PCM/SGTD** (Perú) | `gob.pe` | resolución aprobatoria **21-oct-2026** | perfil y responsabilidades del **Oficial de IA** |
| **ENIA 2026-2030** (Perú) | `gob.pe` | 2026 | estrategia nacional de IA |
| **Decreto 12.880/2026** (Brasil, ECA Digital) | `gov.br` | 2026 | 🔑 exige a **modelos de lenguaje y agentes conversacionales (chatbots)** **verificar la edad** |
| **Decreto 12.976/2026** (Brasil) | `gov.br` | 2026 | prohíbe generar o alterar contenido íntimo de terceros sin consentimiento |
| **Agenda regulatoria 2027-2028 de la ANPD** (Brasil) | `gov.br` | publicada **22-dic-2026** | incluye regular el uso de datos personales en **entrenamiento, desarrollo y operación** de IA generativa, y cuándo cabe el interés legítimo. **Es agenda, no norma** |

🔴 **Discrepancia abierta con la pasada 136, que no se resuelve aquí.** La 136 citó un
**«Decreto 13.135/2026»** brasileño por dominio oficial y sin texto leído. El canal oficial de esta
pasada devolvió **12.880, 12.881 y 12.976 — no 13.135**. **No se corrige ninguna de las dos
afirmaciones**: se deja la discrepancia escrita con su número para que la 138 la resuelva con el
*Diário Oficial*. Fingir que la cifra nueva sustituye a la vieja sería reescribir un dato sin
haberlo medido.

**Actores.** **Perú movió primero a nivel nacional**: integró un asistente virtual de viaje con IA
directamente en la plataforma oficial **Peru.travel**, lanzada en **abril de 2026**. Chile tiene una
app de viaje con asistente de IA y geolocalización. **Rappi** empuja una jugada de viaje sobre
fidelización, personalización e IA (PhocusWire, enero de 2026). Phocuswright dimensiona los cinco
mercados centrales en su *Latin America Travel Market Report 2026*.

**🥇 Oportunidad de estudio.** 🔑 **El requisito que diferencia a LATAM de las otras tres regiones
es la verificación de edad de un chatbot** (`Decreto 12.880/2026`, Brasil) **más la prohibición de
usos manipulativos o engañosos** (reglamento peruano). Un agente de reserva para LATAM se diseña
**contra la norma peruana y el ECA Digital brasileño**, no contra el Reglamento europeo: donde EMEA
pide *divulgar*, LATAM pide **verificar quién está al otro lado y no empujarle**. La receta
`P135-3` ya construye contra la norma peruana; esta pasada añade la pieza brasileña.
🔴 **Y la deuda de método de LATAM sigue abierta:** `familia()` del lector de concesión **no
reconoce vocabulario de licencia en español ni en portugués** (`PROPIETARIO`, `TODOS LOS DERECHOS
RESERVADOS`, `Licença Pública Geral`), así que **toda medida de familia de licencia de esta KB está
sesgada hacia `UNKNOWN` en LATAM y el sesgo parece un fallo de descarga.** Nominada desde `retail`
pasada 89; **sigue sin ejecutar**.

## Pasada 137 (2026-12-30) — lectura cruzada de regiones

**Las cuatro regiones tienen hoy una obligación fechada y citable, y las cuatro obligan a cosas
DISTINTAS.** Puesto en una sola tabla, que es lo que un *engagement* necesita decidir:

| región | qué obliga HOY a un agente de reserva | qué NO obliga todavía |
|---|---|---|
| **EMEA** | **divulgar que es una IA** (art. 50, desde 2-ago-2026) + marcado legible por máquina (desde 2-dic-2026) | el régimen de **alto riesgo**, aplazado a **2-dic-2027** |
| **LATAM** | **verificar la edad** del interlocutor (Brasil, `Decreto 12.880/2026`) + **no manipular ni engañar** y **supervisión humana** en alto riesgo (Perú, `DS 115-2025-PCM`) | nada específico de turismo: no hay norma sectorial en ninguno de los dos |
| **North America** | **nada de divulgación**; lo exigible es la norma general de **precio y discriminación** | marco federal único: **sólo recomendaciones legislativas** (mar-2026) |
| **APAC** | nada de IA medido por este canal; **sí** riesgo de contraparte por antimonopolio de mercado | — |

🔑 **La consecuencia de producto, que es el valor de haber puesto las cuatro juntas:** un mismo
agente de reserva necesita **tres piezas distintas y no intercambiables** — un *banner* de
divulgación para EMEA, una puerta de edad para Brasil y una traza de precio auditable para NA — y
**ninguna de las tres sirve en las otras dos regiones**. Un piloto que se construya «global» y se
localice después paga las tres tarde.

🔴 **Y la asimetría de método que esta KB arrastra:** las tres regiones cuya norma se puede citar
con número y fecha son **EMEA, LATAM y, por omisión medida, NA**. **APAC es la única región sin una
sola norma de IA citable de dominio oficial en dos pasadas consecutivas**, y no porque no exista:
porque **los dominios oficiales asiáticos no están en la política de red de esta sesión y el canal
regional sólo devolvió fuente secundaria**. **Es un hueco de instrumentación, no de regulación, y
se declara como tal.**

### 🔧 Higiene de esta pasada

- **Las 8 consultas mandadas se corrieron** (4 globales + 4 regionales), más **2 de dominio
  oficial**. Rendimiento por canal escrito arriba, en número.
- **Ninguna norma se ha leído del texto primario**: `curl` da **403 del proxy** y `WebFetch` da
  **ENOTFOUND** en los cuatro dominios oficiales probados. Afecta también a las 14 citas de la 136.
- **La sanción de la SAMR china va marcada como no verificada por dominio oficial.**
- **Las proyecciones de consultora van marcadas como proyección** (MarketsandMarkets 372,6 M$ /
  25,9 % CAGR; la cuota de 15–50 % de billetes aéreos es una previsión de ponencia).
- **La discrepancia `Decreto 13.135/2026` (136) vs `12.880 / 12.881 / 12.976` (137) queda ABIERTA**
  y nominada, no resuelta por sustitución silenciosa.
- **Región es vocabulario cerrado**: las cuatro `###` de arriba son `North America`, `EMEA`, `APAC`
  y `LATAM`. El país va en la prosa.
