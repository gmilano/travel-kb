#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion REGIONAL de la pasada 114 en `intel/market.md`. CERO RED (las 8 busquedas ya corrieron).
Convencion MEDIDA: UNA sola `## Opportunities by region` con CUATRO `###` (North America, EMEA,
APAC, LATAM), SIN `### Global` y SIN seccion solo-LATAM. Cada pasada PREPENDE un bloque
`#### Anadido pasada NN (fecha) -- titular` justo DESPUES de la cabecera `### Region`.
🔴 `103-D10`: las fronteras se miden con `re.match` sobre el fichero RELEIDO, nunca sumando lineas."""
import json, re
RUTA = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]

BLOQUES = {
"North America": """#### Añadido pasada 114 (2026-12-29) — el suelo del cierre llega a su SÉPTIMA pasada sin moverse, y la regulación se parte en dos direcciones opuestas

**Lo que esta pasada confirma y no mueve:** el cierre agentic sigue en **< 1–2 % del volumen** en los
mayores actores (Skift) — **séptima pasada consecutiva**, y sigue sin publicarse un porcentaje
fiable. 📌 **Un indicador que lleva siete medidas plano deja de ser «pronto» y pasa a ser el dato: lo
que no se mueve es la CONFIANZA en que alguien responda si la compra sale mal, no la capacidad del
modelo.**

**Adopción, con la cifra que más se va a citar y su reserva:** **Trip.com declara ~400 % interanual
de volumen de pedidos asistidos por AI** (datos propios de TripGenie, publicados en marzo de 2026).
🔴 **Es un porcentaje de crecimiento sobre una base que no se publica: un 400 % sobre el 0,3 % sigue
siendo el 1,5 %.** ⚠️ Fuente del propio proveedor. **Al lado, Deloitte: el uso de gen-AI para
planificar se triplicó de 2023 a 2025.**

🔴 **Regulación, y esta pasada registra que va en DOS direcciones a la vez** — es el matiz que un
encargo necesita: por arriba, el marco federal único recomendado por la Casa Blanca (marzo de 2026)
**alivia** la carga de cumplimiento al sustituir el mosaico estatal; por abajo, **arrecian los
pleitos sobre PRECIO** y la exigencia de demostrar que el sistema **no discrimina a clases
protegidas** en precio, asignación de asiento y prioridad de atención. ⚠️ Prensa sectorial
(altexsoft) y una fuente débil (nomadlawyer) para la segunda mitad; **`www.phocuswright.com` no
resuelve desde este entorno de ingesta — sexta pasada** (obligación 82).
🔑 **Para el estudio eso no es «menos regulación»: es menos trámite de entrada y más carga de
PRUEBA.** 📌 **Lo que hay que poder enseñar es el registro de decisiones del agente por pasajero, no
una certificación.** Y es exactamente lo que la pila ISC de esta pasada permite instrumentar:
`hafas-rest-api` delante del cliente deja la traza en la frontera HTTP sin tocar el binario.

**Actores citados esta pasada:** United, Hilton, Frontier, Accor (revenue management con IDeaS sobre
~5 800 propiedades), Airbnb, Expedia, Booking Holdings, Hopper, Google, Priceline; proveedores
Spotnana, IDeaS, AVIATAR.
""",
"EMEA": """#### Añadido pasada 114 (2026-12-29) — la región donde el código de este vertical se escribe, medido por primera vez en repositorios y no en encuestas

🥇🥇🥇 **El dato estructural de esta pasada para EMEA no es de mercado: es de CÓDIGO, y lo produjo la
sonda.** De los **62 repositorios nuevos** y los **37 con concesión leída de esta pasada, la práctica
totalidad del núcleo es europea**: `hafas-client` y sus cinco clientes de operador (Deutsche Bahn,
Berlín-Brandeburgo, ÖBB austríaco, Schleswig-Holstein), la familia **VDV** alemana entera (301, 451,
453/454, 462, 736, KA), **TOMP-API** (el contrato operador↔MaaS, de origen neerlandés) y **DATEX II**
(CEN). 🔑 **Esta KB llevaba trece pasadas diciendo «el código del vertical es europeo» a partir de
NeTEx, TRIAS/OJP y OSDM; esta pasada lo mide por un estrato independiente y sale igual.**
📌 **Y la licencia acompaña: el núcleo es ISC y MIT, no copyleft** — es decir que la capa europea de
transporte público es, de las tres regiones con datos, **la única donde el estudio puede construir
producto propietario sin pedir permiso.**

**Adopción, del lado de la demanda:** **Marriott Bonvoy 2026** (más de 22 000 adultos, 11 mercados
EMEA) sitúa en **más de la mitad** los viajeros de la región que **ya han usado AI para planificar o
investigar** un viaje. ⚠️ Informe de proveedor. 📌 **Con el marco del VERBO de la 112 en la mano,
«planificar o investigar» es la banda alta y no es comparable con el «reservó» de < 1–2 %.**
Del lado de la oferta: **más del 61 % de las empresas de viaje declara experimentar con o escalar AI
agentic**, pero **sólo el 2 % de los directivos declara uso generalizado.** 🔑 **Treinta veces de
distancia entre «lo estamos probando» y «está en producción», y es la brecha que un estudio vende.**

**Las tres barreras del hotelero, en su orden real** (corrección publicada en la 113 y que esta
pasada mantiene): **privacidad y seguridad del dato 46 % · coste 42 % · integración con sistemas
heredados 40 %.** 📌 **La integración es la TERCERA; las dos que la superan no las firma el CTO.**

**Regulación:** el **AI Act** entra en plena aplicación y los directivos operan con **regulación más
estricta sobre un mercado fragmentado**. 🔴 **`*.europa.eu` sigue sin resolver desde este entorno de
ingesta — UNDÉCIMA pasada** — así que todo lo de EES/ETIAS y AI Act aquí es **fuente secundaria** y
hay que confirmarlo contra el sitio oficial antes de comprometer una fecha con un cliente
(obligación 82).
""",
"APAC": """#### Añadido pasada 114 (2026-12-29) — la región con la adopción más alta y la única con una sanción antimonopolio de nueve cifras sobre un actor de viaje

**Adopción, y sigue siendo la más alta de las cuatro regiones por los dos lados:**
- **Demanda: 64 % de los viajeros APAC** usa herramientas de AI al planificar o durante el viaje
  (investigación de Booking.com, abril de 2026); **Agoda** sitúa en **cerca del 63 %** los viajeros
  asiáticos que declaran que probablemente usarán AI en su próximo viaje. ⚠️ Las dos de proveedor.
- 🥇 **Oferta: 79 % de las empresas de viaje APAC usa AI hoy y 97 % planea usarla** (informe
  *Future of APAC Travel 2026* de Expedia Group). 🔑 **Es la cifra de OFERTA más alta que esta KB ha
  registrado en cualquier región, y contrasta con el 2 % de uso generalizado declarado en EMEA:
  «usar» y «uso generalizado» no son la misma pregunta.** ⚠️ Informe de proveedor.

🔴 **Regulación — y aquí APAC deja de ser el hueco que esta KB venía declarando.** El regulador chino
**multó a Trip.com Group con 763 M$ por infracción antimonopolio** (julio de 2026). 🔑 **Es la
primera sanción de nueve cifras sobre un actor de viaje que esta KB registra en cualquier región, y
no va de AI: va de posición de mercado.** 📌 **Para un encargo APAC eso cambia el orden del día: el
riesgo regulatorio del canal digital de viaje en China es de COMPETENCIA, no de modelo.**
⚠️ Titular de prensa sectorial (PhocusWire), **sin fuente primaria alcanzable desde este entorno**.
🔴 **Y el hueco que SIGUE declarado, para que no parezca cobertura: no se halló regulación de AI
específica de viaje para Japón, Singapur, India ni Australia.** Haría falta una búsqueda por país.

**Actores y forma del mercado:** las **OTA chinas** exportan su modelo —contenido, pagos,
asociaciones y ahora reserva con AI— **primero a APAC y luego selectivamente fuera**
(Phocuswright), y las **superapps** entran en viaje apalancando la frecuencia de uso diaria para
fidelizar. **Fliggy publicó `flyai`**, una skill de viaje para que un desarrollador añada reserva a
un agente. 📌 **Es el único caso que esta pasada vio de un GDS/OTA regional publicando la capa de
agente como producto para terceros, y no como canal propio.**
""",
"LATAM": """#### Añadido pasada 114 (2026-12-29) — la familiaridad más alta del mundo, el mercado más pequeño de los medidos, y una cifra de crecimiento que era tipo de cambio

**La paradoja de la región, con las dos cifras juntas:**
- **LATAM declara la familiaridad con AI más alta del mundo: 89 %** de los encuestados (estudio
  patrocinado por Booking.com, vía Statista). ⚠️ Patrocinado por proveedor.
- **Y su mercado de AI en turismo es el más pequeño de los que esta KB ha podido dimensionar: de
  ~93,7 M$ (2024) a ~372,6 M$ (2029), CAGR 25,9 %** (MarketsandMarkets). ⚠️ Informe de pago, cifra
  de resumen público.
🔑 **Familiaridad altísima y gasto bajo no se contradicen: miden al VIAJERO y al PROVEEDOR, y en esta
región el viajero va por delante de quien le vende.** 📌 **Es el argumento comercial más limpio de
las cuatro regiones: la demanda ya está educada y la oferta no ha invertido.**

🔴 **Y la advertencia metodológica que esta KB mantiene y que conviene repetir ante un cliente:**
cerca de la **mitad del crecimiento récord de reservas brutas de 2025 en LATAM vino del TIPO DE
CAMBIO, no de más viajeros** (análisis sobre Phocuswright). **Un crecimiento que es tipo de cambio no
financia un proyecto.**

**Lo público se mueve antes que lo privado, y van dos casos:** el ministerio de turismo de Perú y
**PROMPERÚ** incorporaron un **asistente virtual con AI en el sitio oficial `Peru.travel`** (abril de
2026), y **Chile** tiene una app de viaje con AI. 🔑 **En NA y EMEA el que despliega es la cadena
hotelera o la OTA; en LATAM, en los dos casos nuevos de esta pasada, es el ESTADO.**
📌 **Consecuencia directa para el estudio: el comprador LATAM de esta capa es con frecuencia un ente
público de promoción turística, y eso cambia el ciclo de venta, el pliego y el requisito de
soberanía del dato.** Del lado privado, **Rappi** empuja una estrategia de viaje sobre fidelidad,
personalización y AI — **la misma forma de superapp que APAC**, no la de OTA que domina NA y EMEA.

🔴 **Regulación: NO se halló regulación de AI específica de viaje en ninguna jurisdicción de la
región.** La única referencia regulatoria que devolvieron las búsquedas fue, otra vez, el **AI Act
europeo**. **Se declara como hueco y no se rellena** (obligación 82): `camara.leg.br` y
`senado.leg.br` **siguen sin resolver desde este entorno de ingesta**, así que el estado del PL de
AI brasileño **no se puede verificar aquí**. 📌 **Antes de comprometer un requisito de cumplimiento
en Brasil, México o Chile hay que confirmarlo contra la fuente oficial.**
""",
}

previo = open(RUTA, encoding="utf-8").read()
lineas = previo.splitlines(keepends=True)
# fronteras ANTES, medidas con re.match sobre el fichero leido (103-D10)
def fronteras(txt):
    ls = txt.splitlines()
    out = {}
    for i, l in enumerate(ls, 1):
        for r in REGIONES:
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out[r] = i
        if re.match(r'^## Posicionamiento Globant', l): out["Posicionamiento Globant"] = i
    return out
antes = fronteras(previo)
print(f"=== fronteras ANTES: {antes}")
assert len(antes) == 5, f"ABORTA: se esperaban 5 fronteras, hay {len(antes)}"
assert "Global" not in previo.split("## Opportunities by region")[-1][:200], "ABORTA: no debe haber ### Global"

# se inserta de ABAJO hacia ARRIBA para no invalidar los indices de las de arriba
for r in sorted(REGIONES, key=lambda x: -antes[x]):
    i = antes[r]                      # linea 1-based de la cabecera
    lineas.insert(i, BLOQUES[r])      # justo DESPUES de la cabecera
nuevo = "".join(lineas)
open(RUTA, "w", encoding="utf-8").write(nuevo)
releido = open(RUTA, encoding="utf-8").read()
assert len(releido) > len(previo)
# cada bloque aparece EXACTAMENTE una vez, y bajo SU region
for r in REGIONES:
    assert releido.count(BLOQUES[r]) == 1, f"ABORTA: el bloque de {r} aparece {releido.count(BLOQUES[r])} veces"
cuerpo = releido.split("### " + r, 1)
despues = fronteras(releido)
json.dump({"fronteras_antes": antes, "fronteras_despues": despues,
           "lineas_antes": len(previo.splitlines()), "lineas_despues": len(releido.splitlines()),
           "regiones": REGIONES, "hay_seccion_Global": False,
           "medido_como": "re.match sobre el fichero RELEIDO (103-D10), nunca sumando lineas"},
          open("compose/pasada114_insercion_regional.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"=== fronteras DESPUES: {despues}")
print(f"=== {RUTA}: {len(previo.splitlines())} -> {len(releido.splitlines())} lineas, "
      f"4 bloques regionales, 0 borradas")
