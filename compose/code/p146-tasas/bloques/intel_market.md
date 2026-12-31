
## Tamaño de mercado — pasada 146 addendum: las dos únicas cifras regionales nuevas son de pago o de patrocinador, y se marcan como tales

| cifra | fuente | estado |
|---|---|---|
| **LATAM: AI en turismo de ~93,7 M USD (2024) → 372,6 M USD (2029)** | MarketsandMarkets, página regional | 🔴 **[sin verificar]** — estimación de vendedor, informe de pago |
| **LATAM lidera el mundo en familiaridad con AI: 89 %** | encuesta **patrocinada por Booking.com** (vía Statista) | ⚠️ **patrocinada por un actor del mercado**; se cita con el patrocinio delante |
| **Europa: startups de AI en viajes levantaron 158 M USD en los 3 primeros trimestres de 2026**, > 20 % de la financiación de riesgo europea revelada del año | Skift | ⚠️ fuente secundaria, prensa sectorial |
| **Trip.com: volumen de pedidos asistidos por AI ~+400 % interanual** | Skift / prensa sectorial | ⚠️ cifra de compañía, no auditada |
| **Reservas referidas por AI: todavía < 1–2 % del volumen en los mayores actores** | Skift | 🔑 **la cifra que mejor enmarca todas las demás** |

🔑 **El contraste que define el año y que esta KB viene publicando desde la pasada 1: la adopción de
PLANIFICACIÓN con AI es masiva (52–91 % según la encuesta) y la de RESERVA sigue por debajo del 2 %.**
Esta pasada no encontró ninguna fuente que cierre esa brecha; encontró **dos más que la confirman**.

## Oportunidades por región — pasada 146 (2026-12-31): la regulación es la variable que separa las cuatro regiones, y en una de ellas no se encontró NINGUNA

### North America

- **Regulación:** el WTTC registra que **EE. UU. no tiene marco nacional de AI**; el empuje federal va
  hacia **un estándar único** que relajaría las reglas para travel tech. **Biométrica, rastreo de
  ubicación y decisión algorítmica** son los tres frentes que decidirán qué escala.
- **Adopción:** el dato más sólido sigue siendo de **2024** (Oliver Wyman: **41 %** de ~2.100 viajeros
  norteamericanos usaron AI generativa en marzo de 2024, desde 34 % en agosto de 2023). 🔴 **Hueco
  declarado: no se encontró una cifra de adopción NORTEAMERICANA de 2026 en fuente primaria.** Lo más
  específico que devolvió la consulta regional (un blog con cifras del WTTC y una supuesta guía de la FTC)
  **no se pudo verificar contra fuente primaria y NO se publica como dato.**
- **Señal contraria, y es la útil:** Booking.com mide a Norteamérica como **la región más escéptica del
  mundo**, con **32 % de desconfianza** en la información generada por AI — **el nivel más alto medido**.
- **Movimiento de plataforma:** Google pasó la **reserva hotelera agentic a pruebas en vivo en EE. UU.**
  en agosto de 2026.
- 🎯 **Oportunidad para el estudio:** con 41 % usando AI y 32 % desconfiando de ella, **el producto que
  falta no es más agente: es TRAZA**. Un agente que **muestre de dónde sale cada precio y cada
  disponibilidad** ataca la objeción medida, no la supuesta. Base: `google/transit` (Apache-2.0,
  11.328 B leídos esta pasada) para el suelo de datos y `nabeelio/phpvms` (**BSD-3-Clause**, leído esta
  pasada) como modelo de dominio de aerolínea.

### EMEA

- **Regulación:** el **EU AI Act entra en aplicación plena**, y Skift plantea el problema europeo como
  *«si un despliegue sobrevive al contacto con un regulador, una docena de idiomas y una exigencia
  interna de ROI»*. 🔴 **Límite de este entorno, declarado por tercera pasada: los dominios oficiales de
  la UE no son alcanzables desde aquí**, así que todo lo de EES/ETIAS sigue siendo **fuente secundaria**.
- **Adopción:** Marriott Bonvoy 2026 EMEA — **más de la mitad** de los viajeros EMEA ya usó AI para
  planificar, **50 %** abierto a reservar con ella, y **más del 70 % de los de 18–24 la usan «todo el
  tiempo»**.
- **Fricción medida en el lado del operador:** entre hoteleros, las barreras son **privacidad y seguridad
  del dato 46 %**, **coste 42 %**, **integración con sistemas heredados 40 %**.
- **Actores nombrados:** **Accor** con IDeaS en revenue management; **Finnair**, primera aerolínea del
  mundo con *Native Order* sobre **Nevio**. **Riesgo nombrado:** los **hoteles independientes europeos
  corren el riesgo de ser invisibles en las respuestas de AI antes de competir por una reserva.**
- 🎯 **Oportunidad para el estudio, y esta pasada le puso repositorio:** el padrón obligatorio de huéspedes
  **Alloggiati** (policía italiana) tiene **dos implementaciones abiertas con licencias OPUESTAS** —
  `darkrei08/cron-alloggiati-web` (**AGPL-3.0**, 34.523 B leídos) y `lob3l/DatiAlloggiatiWeb`
  (🔴 **sin concesión en ningún canal**). **Para un compromiso que deba declarar huéspedes en Italia sólo
  uno es un punto de partida legal, y hasta hoy esta KB no podía decir cuál.** Y para el cumplimiento
  multi-idioma: `KDE/itinerary`, ahora confirmado **Apache-2.0 + CC0-1.0 + BSD-3-Clause vía REUSE**.

### APAC

- **Adopción, la más alta medida:** Booking.com **64 %** de viajeros APAC usan AI al planificar o durante
  el viaje; **Expedia: 79 % de las EMPRESAS de viaje de APAC ya usan AI y 97 % planea usarla**; Agoda
  ~**63 %** probable para el próximo viaje. 🔑 **Es la única región donde la adopción EMPRESARIAL medida
  (79 %) supera a la de consumidor.**
- **Regulación, y es la única acción regulatoria concreta de las cuatro regiones:** la **SAMR china
  determinó que Trip.com Group violó la ley antimonopolio**, con una **sanción reportada de 763 M USD**.
  ⚠️ cifra de prensa, no de documento oficial alcanzable desde aquí.
- **Actores:** las **OTA chinas están exportando** su modelo *mobile-first* a APAC primero; **Fliggy**
  publicó la skill **`flyai`** para incrustar reserva en agentes — el repositorio que esta KB ya tiene
  publicado en sus dos mitades (`yealexchen/flyai` sin concesión, `alibaba-flyai/flyai-skill` MIT leída).
  **Superapps** entrando en viaje apoyándose en frecuencia de uso.
- 🎯 **Oportunidad para el estudio:** con el 79 % empresarial, APAC es donde la pieza que falta es
  **integración, no demostración**. `OFA-Sys/Chinese-CLIP` (**MIT**, 1.264 B leídos esta pasada, grafía
  `MIT-LICENSE.txt`) es el componente de visión en chino para catálogo e inventario visual de hotelería.

### LATAM

- 🔴 **Hueco declarado, y es el hallazgo regional de la pasada: NO se encontró NINGUNA regulación de AI
  específica de América Latina aplicable a viajes.** La consulta regional devolvió adopción y actores, y
  **cero regulación**; la única referencia regulatoria que apareció fue **el EU AI Act, que no es de la
  región**. **No se encontró cobertura de las leyes nacionales de AI de Brasil, México o Colombia
  aplicadas a travel.** 🔑 **Esto se escribe como hueco informado y no como silencio: el silencio se lee
  igual que la cobertura.**
- **Adopción:** LATAM **lidera el mundo en familiaridad con AI (89 %)** — con el patrocinio de Booking.com
  delante. **Skift:** la fuerte dependencia de la búsqueda crea las condiciones para una adopción rápida
  del descubrimiento guiado por AI.
- **Sector público, que es donde LATAM va por delante:** **Perú** integró un asistente de viaje AI en el
  **Peru.travel** oficial (MINCETUR + PROMPERÚ). **Chile** lleva asistente AI en la **Chile Travel App**
  ⚠️ (las fuentes **se contradicen** sobre la fecha de lanzamiento: una da septiembre de 2026).
- **Sector privado:** **Rappi** entrando en viaje apoyado en lealtad y personalización; **Civitatis**
  publicando sobre *AI-powered, human-led*.
- **Fricción:** LATAM está entre las regiones con **mayor preocupación por fraude en pagos online**.
- 🎯 **Oportunidad para el estudio, con la medición de esta pasada detrás:** la aguja **`roteiro de
  viagem`** devuelve **248 repositorios, 15 de 15 en dominio y techo de 4★**. **La población lusófona de
  travel existe, está en dominio y no tiene estrellas** ⇒ **el inventario abierto de travel en portugués
  y castellano está sin consolidar, y consolidarlo es trabajo de estudio, no de búsqueda.** Y el residuo
  medido de `146-P3` es **el trío SENAPRED de Chile** (`senapred-monitor` + `archivo-senapred` +
  `visor-chile-alerta`): **alerta de emergencia ligada a viaje, en castellano, sin consolidar.**

## Pasada 146 — lectura cruzada entre regiones

1. 🔑 **La regulación es lo único que separa de verdad a las cuatro regiones, y sólo dos tienen algo
   concreto:** EMEA (AI Act en aplicación plena) y APAC (la sanción antimonopolio a Trip.com). **North
   America tiene la AUSENCIA de marco como hecho regulatorio** y **LATAM tiene un hueco medido.**
   **Para un estudio global eso invierte el orden de dificultad habitual: el compromiso difícil no es
   LATAM, es EMEA.**
2. **La brecha planificar/reservar es global y ninguna región la ha cerrado.** 52–91 % planifica, < 2 %
   reserva. **Las cuatro regiones tienen el mismo cuello de botella y tres causas distintas:** confianza
   (NA, 32 % de desconfianza), regulación (EMEA), y **pago** (LATAM, fraude).
3. **La única región donde la adopción EMPRESARIAL supera a la de consumidor es APAC** (79 % vs 64 %).
   **En las otras tres el consumidor va por delante del operador**, y eso es exactamente la forma que
   tiene un mercado donde falta integración, no demanda.
4. 🔴 **Y una advertencia de método sobre esta misma sección: tres de las cinco cifras de arriba vienen de
   un vendedor o de un patrocinador del mercado que miden.** Se publican con el patrocinio delante
   porque **la alternativa —no publicarlas— deja el hueco con la misma forma que la cobertura.**

### 🔧 Higiene de esta pasada

- **Las cuatro consultas regionales se corrieron completas** y las cuatro devolvieron **cero
  repositorios** y **sí** inteligencia de mercado. ⇒ `146-P4` **ACIERTO** en sus dos mitades.
- **El año se calculó** (`date -u +%Y` → **2026**), no se escribió a mano.
- **`region:` del frontmatter sigue siendo `Global`** y **no se inventó un `region:` por sección**: el
  vocabulario cerrado de cinco valores se respeta. 🔴 **`144-G1` SIGUE ABIERTO, tercera pasada:** el
  reparto regional de la obligación de producto **no se puede medir** porque la región vive en el
  frontmatter y 99 de 103 filas no traen columna de región.
- 🔴 **NO se declara ningún ordinal nuevo de «saturación regional»**: la nominación 8 de la 145
  (dos contadores independientes para el mismo hecho) **sigue sin unificar**, y añadir un tercero sería
  empeorarlo.
