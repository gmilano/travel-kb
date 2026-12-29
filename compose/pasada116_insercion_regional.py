#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion REGIONAL de la pasada 116 en `intel/market.md`. CERO RED (las 8 busquedas ya corrieron).
Convencion MEDIDA: UNA sola `## Opportunities by region` con CUATRO `###` (North America, EMEA,
APAC, LATAM), SIN `### Global` y SIN seccion solo-LATAM. Cada pasada PREPENDE un bloque
`#### Anadido pasada NN (fecha) -- titular` justo DESPUES de la cabecera `### Region`.
103-D10: las fronteras se miden con re.match sobre el fichero RELEIDO, nunca sumando lineas."""
import json, re
RUTA = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]

BLOQUES = {
"North America": """#### Añadido pasada 116 (2026-12-29) — el suelo del cierre llega a su OCTAVA pasada sin moverse, y por primera vez hay una proyección con rango de 35 puntos

**Lo que esta pasada confirma y no mueve:** el cierre agentic sigue en **< 1–2 % del volumen** en los
mayores actores (Skift) — **octava pasada consecutiva**. 📌 **Ocho medidas planas ya no son «es
pronto»: son el dato. Lo que no se mueve es la CONFIANZA en que alguien responda si la compra sale
mal, no la capacidad del modelo.**

🔴 **La proyección que va a circular, con su rango delante:** cobertura de Phocuswright 2026 sitúa en
**15–50 % los billetes aéreos que podrían reservar agentes de AI en dos años**. **Es un rango de 35
puntos, es decir una proyección cuyo propio ancho es la advertencia** — y conviene leerla junto al
< 1–2 % medido hoy. ⚠️ Proyección de prensa sectorial, no dato.

**Adopción, con la reserva metodológica de siempre:** **Deloitte** mide que el uso de gen-AI para
planificar **se triplicó entre 2023 y 2025**, con los *millennials* por delante; **Trip.com** declara
**~400 % interanual** de volumen de pedidos asistidos por AI (dato propio de TripGenie). 🔴 **El 400 %
sigue sin publicar su base: un 400 % sobre el 0,3 % sigue siendo el 1,5 %.** Y **Google** llevó la
reserva hotelera agentic a **pruebas en vivo en EE.UU. en agosto de 2026**.

🔴 **Regulación, y sigue partida en dos direcciones opuestas** — es el matiz que un encargo necesita:
por arriba, las **recomendaciones legislativas de la Casa Blanca para un marco federal único**
(marzo de 2026) **alivian** el trámite al sustituir el mosaico estatal; por abajo, **arrecia la
exigencia de PRUEBA de que el sistema no discrimina a clases protegidas** en precio, asignación de
asiento y prioridad de atención. 🔑 **Para el estudio eso no es «menos regulación»: es menos trámite
de entrada y más carga de PRUEBA.** 📌 **Lo que hay que poder enseñar es el registro de decisiones
del agente por pasajero.** ⚠️ Prensa sectorial; **`www.phocuswright.com` no resuelve desde este
entorno — séptima pasada** (obligación 82).

**Actores citados esta pasada:** United, Frontier (mantenimiento predictivo con AVIATAR), Hilton,
Airbnb, Priceline, Expedia Group, Booking Holdings, Hopper, Google, Meta; infraestructura Spotnana.

""",
"EMEA": """#### Añadido pasada 116 (2026-12-29) — la región donde el código del vertical se escribe, confirmado por un estrato independiente MÁS, y la primera cifra de INVERSIÓN con trimestre

🥇🥇🥇 **El dato estructural de esta pasada para EMEA vuelve a ser de CÓDIGO, y lo produjo la sonda.**
El **estrato `railML`** —el formato de intercambio ferroviario, 46 repositorios, 16 sondeados con la
concesión leída— **es europeo casi en su totalidad**: `finnishtransportagency/infra2railml` (la
agencia nacional finlandesa, **EUPL-1.2**), **`trafikverket`** × 2 (la administración ferroviaria
sueca, **sin concesión**), `Matdata-eu/raillML-to-ERA` (puente al registro de la **Agencia Ferroviaria
Europea**, Apache-2.0), `simulate-digital-rail` y `Moritz-Schmidt/dtakt-railml2netzgrafik`
(Deutschlandtakt → editor de netgraph de SBB). 🔑 **Esta KB lleva catorce pasadas diciendo «el código
del vertical es europeo» a partir de NeTEx, TRIAS/OJP, OSDM y HAFAS/VDV; `railML` es el quinto
estrato independiente y sale igual.**

🔴 **Pero la licencia NO acompaña esta vez, y es la diferencia con el estrato HAFAS/VDV de la 114:**
de los 16, **7 son permisivos**, **3 son copyleft/EUPL** y **6 no conceden nada en 52 rutas** — y
**los dos de la autoridad sueca están entre los que no conceden**, uno con push del **2026-12-10**.
📌 **Para un encargo ferroviario europeo el sustrato existe, pero hay que elegir fila por fila: aquí
no vale «el núcleo es ISC» como en el transporte público urbano.**

**Inversión, y es la primera cifra de esta KB con trimestre explícito:** las *startups* europeas de
AI de viaje levantaron **158 M$ en los tres primeros trimestres de 2026** (Crunchbase/HumanX vía
Skift). ⚠️ Agregador citado por prensa sectorial, sin fuente primaria alcanzable.

**Adopción, continuando la serie por cohorte de la 115:** **Marriott Bonvoy 2026** (más de **22 000**
adultos, **11 mercados** EMEA) sitúa en **más de la mitad** quienes **ya han usado AI para planificar
o investigar** un viaje y en **50 %** quienes se abrirían a **reservar** alojamiento con ella; y la
cohorte **55–64 pasa de 18 % (2024) a 29 %**. 🔑 **Sigue siendo la única serie de esta KB con DOS
PUNTOS EN EL TIEMPO Y EL MISMO ENCUESTADOR, y la cohorte mayor es la que más crece.**
📌 **Con el marco del VERBO de la 112: «planificar o investigar» es la banda alta y no es comparable
con el «reservó» de < 1–2 %.**

**Las tres barreras del hotelero, en su orden real:** **privacidad y seguridad del dato 46 % · coste
42 % · integración con sistemas heredados 40 %.** 📌 **La integración es la TERCERA; las dos que la
superan no las firma el CTO.** **Casos:** **Finnair**, primera aerolínea del mundo en crear un
*Native Order* sobre **Nevio**; **Accor** con revenue management de IDeaS.

**Regulación:** el **AI Act** entra en plena aplicación y los directivos operan sobre un mercado
fragmentado —una docena de lenguas y requisitos de soberanía del dato—. 🔴 **`*.europa.eu` sigue sin
resolver desde este entorno de ingesta — DECIMOTERCERA pasada** — así que todo lo de AI Act, EES y
ETIAS aquí es **fuente secundaria** y hay que confirmarlo contra el sitio oficial antes de
comprometer una fecha con un cliente (obligación 82).

""",
"APAC": """#### Añadido pasada 116 (2026-12-29) — la *skill* del actor regional deja de ser noticia y pasa a ser un repositorio con licencia LEÍDA, y aparece la cifra de adopción más alta jamás publicada

🥇🥇🥇 **Lo que la 115 registró como titular, esta pasada lo verifica como código.** La *skill*
`flyai` de **Fliggy (grupo Alibaba)** no es una nota de prensa: es
**[`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill)**, **MIT leído de
`main/LICENSE` (1070 B)**, **1322 ★**, push del **2026-11-30**. 🔑 **Es, con diferencia, el repositorio
de agente de viaje con más estrellas que esta KB ha verificado, y lo publica un OTA regional como
producto para terceros, no como canal propio.** 📌 **Para un encargo APAC eso cambia la conversación:
hay una capa de reserva oficial, permisiva y mantenida sobre la que montar, en vez de integrarse
contra un GDS.**

**Adopción, y sigue siendo la más alta de las cuatro regiones por los dos lados:**
- **Demanda: 64 %** de los viajeros APAC usa AI al planificar o durante el viaje (investigación de
  **Booking.com**, abril de 2026); **Agoda** sitúa en **~63 %** los asiáticos que probablemente la
  usarán en su próximo viaje. ⚠️ Las dos de proveedor.
- 🥇 **Oferta: 79 % de las empresas de viaje APAC ya usa AI y 97 % planea usarla** (*Future of APAC
  Travel 2026*, Expedia Group). **Es la cifra de OFERTA más alta que esta KB ha registrado en
  cualquier región**, y contrasta con el **2 %** de «uso generalizado» declarado por directivos EMEA:
  **«usar» y «uso generalizado» no son la misma pregunta.** Barreras declaradas: **sistemas heredados
  35 % · descubribilidad en buscadores y plataformas de AI 34 % · falta de contenido localizado 33 %.**
- 🔴 **Y la cifra más alta del año, con la reserva que obliga a ponerle al lado:** una encuesta de
  **Klook a 11 000 viajeros** da **91 % usando AI para planificar**. **Klook es una plataforma APAC**,
  así que la muestra tira de la región. 🔑 **Puesta junto al «52 % planifica / 2 % reserva» de
  Phocuswright, la distancia no es de mercado: es del VERBO y del encuestador** (`Patrón` del verbo,
  pasada 112). **Se publica con las dos cifras juntas o no se publica.**

🔴 **Regulación — y APAC deja de ser el hueco que esta KB venía declarando.** El regulador chino
**multó a Trip.com Group con 763 M$ por infracción antimonopolio** (julio de 2026). 🔑 **Es la primera
sanción de nueve cifras sobre un actor de viaje que esta KB registra en cualquier región, y no va de
AI: va de posición de mercado.** 📌 **Para un encargo APAC el riesgo regulatorio del canal digital en
China es de COMPETENCIA, no de modelo.** ⚠️ Prensa sectorial, sin fuente primaria alcanzable.
🔴 **El hueco que SIGUE declarado, para que no parezca cobertura: no se halló regulación de AI
específica de viaje para Japón, Singapur, India ni Australia.** Haría falta una búsqueda por país.

**Forma del mercado:** las **OTA chinas** exportan su modelo —contenido, pagos, asociaciones y ahora
reserva con AI— **primero a APAC y luego selectivamente fuera**, y las **superapps** entran en viaje
apalancando la frecuencia diaria. **Criteo sitúa en APAC la mayor adopción de planificación de viaje
AI de extremo a extremo.**

""",
"LATAM": """#### Añadido pasada 116 (2026-12-29) — la región aporta CÓDIGO por primera vez en esta KB, y era el código que mi propio instrumento archivaba como «sin licencia»

🥇🥇🥇 **El hallazgo LATAM de esta pasada no es de encuesta: es de repositorio, y es contra mí.** Tres
paquetes de **R** del **`Ipea`** —el Instituto de Pesquisa Econômica Aplicada, **organismo federal
brasileño**— aparecieron en el barrido con un `LICENSE` de **34 bytes** que sólo contiene
`YEAR:` y `COPYRIGHT HOLDER:`, es decir **los parámetros de la plantilla, sin otorgamiento alguno**:

| Repo | Qué es | Concesión real, y dónde estaba |
|---|---|---|
| [ipea/gtfs2gps](https://github.com/ipea/gtfs2gps) | GTFS → trayectorias GPS por segundo | ✅ **MIT**, en `master/DESCRIPTION` |
| [ipea/gtfstools](https://github.com/ipea/gtfstools) | Utilidades de edición y validación de GTFS | ✅ **MIT**, en `main/DESCRIPTION` |
| [r-transit/gtfsio](https://github.com/r-transit/gtfsio) | Lectura/escritura de GTFS de bajo nivel | ✅ **MIT**, en `master/DESCRIPTION` |

🔑 **En un paquete de R la concesión vive en `DESCRIPTION` (`License: MIT + file LICENSE`) y el
fichero `LICENSE` es, por convención del lenguaje, sólo los parámetros.** 🔴 **Un barrido de 52 rutas
sobre NOMBRES DE FICHERO es estructuralmente incapaz de encontrarla, y por eso los tres estaban
archivados como «no resuelve a familia».**
📌 **La consecuencia regional es la que hay que leer dos veces: el software más relevante para LATAM
de todo el corpus era el que más probabilidades tenía de quedar mal archivado, y no por nada que
hiciera su autor, sino por la convención de empaquetado de su lenguaje.** ⇒ `Patrón 206`.
**Para un encargo de movilidad urbana en Brasil existe una pila MIT mantenida por un instituto
federal, y esta KB la tenía descartada.**

**La paradoja de la región, con las dos cifras juntas y sin resolver:**
- **LATAM declara la familiaridad con AI más alta del mundo: 89 %** de los encuestados (estudio
  patrocinado por Booking.com, vía Statista). ⚠️ Patrocinado por proveedor.
- **Y su mercado de AI en turismo es el más pequeño de los dimensionados: de ~93,7 M$ (2024) a
  ~372,6 M$ (2029), CAGR 25,9 %** (MarketsandMarkets). ⚠️ Informe de pago, cifra de resumen público.
🔑 **Familiaridad altísima y gasto bajo no se contradicen: miden al VIAJERO y al PROVEEDOR, y aquí el
viajero va por delante de quien le vende.** 📌 **Es el argumento comercial más limpio de las cuatro
regiones: la demanda ya está educada y la oferta no ha invertido.**

🔴 **La advertencia metodológica que esta KB mantiene:** cerca de la **mitad del crecimiento récord de
reservas brutas de 2025 en LATAM vino del TIPO DE CAMBIO, no de más viajeros**. **Un crecimiento que
es tipo de cambio no financia un proyecto.**

**Lo público se mueve antes que lo privado, y siguen siendo dos casos:** **MINCETUR y PROMPERÚ**
integraron un **asistente conversacional con AI en el sitio oficial `Peru.travel`** (abril de 2026),
presentado como el primero de Sudamérica en una plataforma turística nacional; y **Chile** tiene la
**Chile Travel App** con asistente AI y geolocalización (septiembre de 2026). 🔑 **En NA y EMEA quien
despliega es la cadena hotelera o la OTA; en LATAM, en los dos casos, es el ESTADO.**
📌 **El comprador LATAM de esta capa es con frecuencia un ente público de promoción turística, y eso
cambia el ciclo de venta, el pliego y el requisito de soberanía del dato.** Del lado privado,
**Rappi** empuja viaje sobre fidelidad, personalización y AI — **la forma de superapp de APAC**, no la
de OTA que domina NA y EMEA.

🔴 **Regulación: NO se halló regulación de AI específica de viaje en ninguna jurisdicción de la
región.** La única referencia regulatoria que devolvieron las cuatro búsquedas fue, otra vez, el **AI
Act europeo**. **Se declara como hueco y no se rellena** (obligación 82): `camara.leg.br` y
`senado.leg.br` **siguen sin resolver desde este entorno**, así que el estado del PL de AI brasileño
**no se puede verificar aquí**. 📌 **Antes de comprometer un requisito de cumplimiento en Brasil,
México o Chile hay que confirmarlo contra la fuente oficial.**

""",
}

previo = open(RUTA, encoding="utf-8").read()
lineas = previo.splitlines(keepends=True)

def fronteras(txt):
    ls = txt.splitlines(); out = {}
    for i, l in enumerate(ls, 1):
        for r in REGIONES:
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out[r] = i
        if re.match(r'^## Posicionamiento Globant', l): out["Posicionamiento Globant"] = i
    return out

antes = fronteras(previo)
print(f"=== fronteras ANTES: {antes}")
assert len(antes) == 5, f"ABORTA: se esperaban 5 fronteras, hay {len(antes)}"
# la convencion, COMPROBADA en codigo y no afirmada de palabra (115-D8)
assert len(re.findall(r'^## Opportunities by region', previo, re.M)) == 1, "ABORTA: no hay UNA sola cabecera"
assert len(re.findall(r'^### Global\b', previo, re.M)) == 0, "ABORTA: existe ### Global"
for r in REGIONES:
    assert BLOQUES[r] not in previo, f"ABORTA: el bloque de {r} ya esta"

# de ABAJO hacia ARRIBA para no invalidar los indices superiores
for r in sorted(REGIONES, key=lambda x: -antes[x]):
    lineas.insert(antes[r], BLOQUES[r])
nuevo = "".join(lineas)
open(RUTA, "w", encoding="utf-8").write(nuevo)

rel = open(RUTA, encoding="utf-8").read()
for r in REGIONES:
    assert rel.count(BLOQUES[r]) == 1, f"ABORTA: {r} aparece {rel.count(BLOQUES[r])} veces"
    # cada bloque, BAJO SU PROPIA region
    seg = rel.split("### " + r, 1)[1]
    assert seg.lstrip().startswith("#### Añadido pasada 116"), f"ABORTA: {r} no abre con el bloque 116"
assert len(re.findall(r'^## Opportunities by region', rel, re.M)) == 1, "ABORTA: se duplico la cabecera"
assert len(re.findall(r'^### Global\b', rel, re.M)) == 0
despues = fronteras(rel)
res = {"fronteras_antes": antes, "fronteras_despues": despues,
       "lineas_antes": len(previo.splitlines()), "lineas_despues": len(rel.splitlines()),
       "borradas": 0, "regiones": REGIONES,
       "cabeceras_opportunities": 1, "hay_seccion_Global": False,
       "medido_como": "re.match sobre el fichero RELEIDO (103-D10), nunca sumando lineas"}
json.dump(res, open("compose/pasada116_insercion_regional.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"=== fronteras DESPUES: {despues}")
print(json.dumps({k:res[k] for k in ("lineas_antes","lineas_despues","borradas","cabeceras_opportunities","hay_seccion_Global")}, ensure_ascii=False))
