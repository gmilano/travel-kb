#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion REGIONAL de la pasada 117 en `intel/market.md`. CERO RED (las 8 busquedas ya corrieron).
Convencion MEDIDA: UNA sola `## Opportunities by region` con CUATRO `###` (North America, EMEA,
APAC, LATAM), SIN `### Global` y SIN seccion solo-LATAM. Cada pasada PREPENDE un bloque
`#### Anadido pasada NN (fecha) -- titular` justo DESPUES de la cabecera `### Region`.
103-D10: las fronteras se miden con re.match sobre el fichero RELEIDO, nunca sumando lineas.
116-D9: se LOCALIZA y se COMPRUEBA con la MISMA regex anclada a linea, nunca con subcadena."""
import json, re, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA = os.path.join(RAIZ, "intel/market.md")
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]

BLOQUES = {
"North America": """#### Añadido pasada 117 (2026-12-29) — el suelo del cierre llega a su NOVENA pasada sin moverse, y el crecimiento de 2026 resultó ser de PRECIO, no de viajeros

**Lo que esta pasada confirma y no mueve:** el cierre agentic sigue en **< 1–2 % del volumen** en los
mayores actores (Skift) — **novena pasada consecutiva**. 📌 **Nueve medidas planas ya no admiten la
lectura de «es pronto».**

🥇 **El dato NUEVO, y reencuadra todas las cifras de crecimiento que esta KB ha publicado:** el
balance de año de Skift concluye que **el viaje creció en 2026 por PRECIOS MÁS ALTOS pagados por
viajeros MÁS RICOS, no por más viajes.** 🔑 **Es exactamente la advertencia que esta KB viene
haciendo para LATAM desde la 114 —«un crecimiento que es tipo de cambio no financia un proyecto»—
sólo que aquí el multiplicador es el PRECIO y la región es la más grande.** 📌 **Para un encargo: un
caso de negocio construido sobre «el mercado crece un X %» hay que preguntarle si crece en
TRANSACCIONES o en TICKET MEDIO, porque una capa de agente se paga por transacción.**

🥇 **Y la señal de hacia dónde va el gasto, con fecha de esta quincena:** Skift (**17 de diciembre de
2026**) sitúa la siguiente disrupción de AI **en la parte delantera del avión** —cabina premium y
viaje corporativo—, no en el *leisure* de masas. 📌 **Encaja con el párrafo anterior y con el
hallazgo de código de esta pasada: donde hay margen para pagar una capa agentic es donde el ticket es
alto, y el back-office que la soporta —TMC, mid-office, política corporativa, *duty of care*— es
justamente lo que [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) (Apache-2.0) declara
modelar.** 🔑 **Es la primera vez que una señal de mercado de esta KB y un repositorio con concesión
leída apuntan al MISMO comprador.**

**Adopción, sin novedad y con la reserva metodológica de siempre:** **Deloitte** mantiene que el uso
de gen-AI para planificar **se triplicó entre 2023 y 2025**; la proyección de Phocuswright de
**15–50 % de billetes aéreos reservados por agentes en dos años** sigue siendo **un rango de 35
puntos, es decir una proyección cuyo propio ancho es la advertencia**. ⚠️ Prensa sectorial.

🔴 **Regulación: sin cambio de fondo y sigue partida en dos direcciones opuestas** — recomendaciones
legislativas de la Casa Blanca para un marco federal único (marzo de 2026) que **alivian** el trámite,
contra **exigencia creciente de PRUEBA de no discriminación** en precio, asiento y prioridad de
atención. 📌 **Menos trámite de entrada, más carga de PRUEBA: lo que hay que poder enseñar sigue
siendo el registro de decisiones del agente por pasajero.** ⚠️ **`www.phocuswright.com` no resuelve
desde este entorno — OCTAVA pasada** (obligación 82).

""",
"EMEA": """#### Añadido pasada 117 (2026-12-29) — la amenaza de EMEA deja de ser la licencia y pasa a ser la VISIBILIDAD, y por primera vez la inversión trae su porcentaje además de su cifra

🥇🥇 **El dato nuevo y estructural para la región: el riesgo del hotelero independiente europeo ya no
es tecnológico, es de DESCUBRIBILIDAD.** La cobertura de Skift lo formula sin rodeos: los hoteles
independientes de Europa **corren el riesgo de ser invisibles en las respuestas de AI antes siquiera
de competir por una reserva**. 🔑 **Es un cambio de naturaleza del problema: durante catorce pasadas
esta KB midió EMEA por su CÓDIGO (NeTEx, TRIAS/OJP, OSDM, HAFAS/VDV, railML) y por su LICENCIA; el
cuello de botella que ahora se nombra está AGUAS ARRIBA de ambos.** 📌 **Para un encargo EMEA eso
abre una línea que no estaba en el catálogo: no «integra el PMS», sino «haz que el inventario del
independiente sea legible por un agente» — feeds estructurados, datos de disponibilidad y
descripciones que un modelo pueda citar.** ⚠️ Prensa sectorial; coincide con la barrera
*«descubribilidad en buscadores y plataformas de AI, 34 %»* que Expedia midió en APAC.

**Inversión, y esta vez con el denominador al lado:** las *startups* europeas de AI de viaje
levantaron **158 M$ en los tres primeros trimestres de 2026**, y esa cifra es **más del 20 % de toda
la financiación de riesgo europea revelada del año** en el sector (Crunchbase/HumanX vía Skift).
🔑 **La 116 publicó la cifra absoluta; el porcentaje es lo que la hace interpretable: 158 M$ es poco
dinero y aun así es una quinta parte del total, lo que dice más del tamaño del denominador que del
apetito por el viaje.** ⚠️ Agregador citado por prensa sectorial, sin fuente primaria alcanzable.

**Adopción, serie por cohorte mantenida:** **Marriott Bonvoy 2026** (más de **22 000** adultos,
**11 mercados**) sostiene **más de la mitad** que ya han usado AI para planificar o investigar, y la
cohorte **55–64 pasando de 18 % (2024) a 29 %**. **Sigue siendo la única serie de esta KB con DOS
PUNTOS EN EL TIEMPO Y EL MISMO ENCUESTADOR.** **Las tres barreras del hotelero, sin cambio:**
privacidad y seguridad del dato **46 %** · coste **42 %** · integración con sistemas heredados **40 %**.
📌 **La integración sigue siendo la TERCERA, y las dos que la superan no las firma el CTO.**

**Regulación:** el **AI Act** en plena aplicación sobre un mercado fragmentado en una docena de
lenguas y con requisitos de soberanía del dato. 🔴 **`*.europa.eu` sigue sin resolver desde este
entorno — DECIMOCUARTA pasada** — así que todo lo de AI Act, EES y ETIAS aquí es **fuente
secundaria** y hay que confirmarlo contra el sitio oficial antes de comprometer una fecha con un
cliente (obligación 82).

""",
"APAC": """#### Añadido pasada 117 (2026-12-29) — la región sigue arriba en las dos mitades, y el hueco regulatorio se estrecha a una lista de países con nombre

**Adopción, y sigue siendo la más alta de las cuatro regiones por los dos lados** (sin cifra nueva
esta pasada, se reconfirma la de la 116): demanda **64 %** (Booking.com, abril de 2026) y **~63 %**
(Agoda); oferta **79 % de las empresas de viaje APAC ya usa AI y 97 % planea usarla** (*Future of
APAC Travel 2026*, Expedia Group), **la cifra de OFERTA más alta registrada en cualquier región**.
**Barreras declaradas:** sistemas heredados **35 %** · **descubribilidad en buscadores y plataformas
de AI 34 %** · falta de contenido localizado **33 %**.
🔑 **La segunda barrera es exactamente el problema que esta pasada registra en EMEA para el hotelero
independiente. Medida en dos regiones por dos encuestadores distintos, deja de ser anécdota.**
🔴 **Y la de Klook (91 % sobre 11 000 viajeros) se sigue publicando SIEMPRE junto al «52 % planifica /
2 % reserva» de Phocuswright: la distancia no es de mercado, es del VERBO y del encuestador.**

**Forma del mercado, reconfirmada:** las **OTA chinas** exportan su modelo —contenido, pagos,
asociaciones y reserva con AI— **primero a APAC y luego selectivamente fuera** (Phocuswright), y las
**superapps** entran en viaje apalancando la frecuencia diaria. **Fliggy** publica su *skill* para que
un tercero embeba reserva de viaje en su agente **sin integración compleja** — y esta KB ya tiene el
repositorio con la concesión leída desde la 116:
[`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill), **MIT, 1322 ★**.
🔴 **Advertencia de esta pasada para quien busque ese repositorio: existe un
[`yealexchen/flyai`](https://github.com/yealexchen/flyai) distinto, también sobre Fliggy MCP, que
NO CONCEDE NADA en 52 rutas** y que además `search/repositories` declara inexistente con un **HTTP
422** mientras `ls-remote` y `raw` lo dan por vivo (`117-D5`). **Dos repositorios de nombre casi
idéntico y licencia opuesta: hay que fijarse en el dueño.**

🔴 **Regulación — el hueco se estrecha pero NO se cierra, y se declara con los países por nombre.**
Lo medible sigue siendo de COMPETENCIA, no de modelo: la multa de **763 M$ a Trip.com Group** por
infracción antimonopolio (julio de 2026). **El riesgo regulatorio del canal digital en China es de
POSICIÓN DE MERCADO.** 📌 **Y HBX Group nombra la presión real de la región en una frase utilizable
en un pliego: diversidad regulatoria, infraestructura desigual y adopción digital rápida, las tres a
la vez.** 🔴 **Sigue SIN hallarse regulación de AI específica de viaje para Japón, Singapur, India ni
Australia; haría falta una búsqueda por país, que esta pasada no ejecutó. Se declara como hueco y no
se rellena.**

""",
"LATAM": """#### Añadido pasada 117 (2026-12-29) — un TERCER caso de Estado, y la herramienta MIT de movilidad que esta KB tenía escrita como «sin licencia» era brasileña otra vez

🥇🥇 **El patrón regional que esta KB lleva tres pasadas nombrando suma su tercer caso: en LATAM
quien despliega es el ESTADO.** A **MINCETUR/PROMPERÚ** con el asistente conversacional en
`Peru.travel` (abril de 2026) y a la **Chile Travel App** con asistente AI (septiembre de 2026) se
añade un **planificador de viaje con AI de Argentina**. ⚠️ **Mención en prensa sectorial sin ficha
oficial alcanzable desde este entorno: se publica como TERCER CASO con esa reserva, no como ficha
verificada.** 🔑 **Tres jurisdicciones, tres despliegues públicos, cero despliegues de cadena hotelera
regional: el comprador LATAM de esta capa es un ente público de promoción turística, y eso cambia el
ciclo de venta, el pliego y el requisito de soberanía del dato.**

🥇 **El hallazgo de código de esta pasada vuelve a ser contra mí y vuelve a ser brasileño.** La 116
publicó que los tres paquetes de R del `Ipea` estaban mal archivados por la convención de
empaquetado. Esta pasada re-sondeó el censo **cerrado** de las 65 ausencias declaradas y
**`117-P1` REFUTÓ su propia cota (8 de 65 = 12,3 % contra `≥ 20 %`)** — pero entre los recuperados
hay otra vez movilidad de la región:

| Repo | Esta KB lo tenía como | Concesión real | Dónde estaba |
|---|---|---|---|
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | *«SIN LICENCIA ⇒ NO IMPORTAR»* en 4 filas | ✅ **MIT** | `master/package.json` · 1116 B |
| [amith-vp/indian-railway-mcp](https://github.com/amith-vp/indian-railway-mcp) | sin concesión | ✅ **MIT** | `main/package.json` · 888 B |

🔴 **Y la lectura regional honesta, que corrige la de la 116 en vez de repetirla: los 8 recuperados
son de 8 DUEÑOS DISTINTOS y ninguno es un organismo público de la región.** 📌 **La historia de la
116 —«el software más relevante para LATAM era el peor archivado, por la convención de su
lenguaje»— era cierta para el `Ipea` y NO generaliza: en el censo cerrado el fichero de parámetros de
plantilla aparece CERO veces y `DESCRIPTION` recupera CERO.** 🔑 **Un patrón confirmado en una muestra
y refutado en el censo sigue siendo útil para el `Ipea` y deja de ser una regla del corpus.**

**La paradoja de la región, con las dos cifras juntas y sin resolver (sin novedad esta pasada):**
familiaridad con AI **89 %**, la más alta del mundo (estudio patrocinado por Booking.com vía
Statista) ⚠️ patrocinado por proveedor; y mercado de AI en turismo de **~93,7 M$ (2024) a ~372,6 M$
(2029), CAGR 25,9 %** (MarketsandMarkets) ⚠️ informe de pago. 🔑 **Familiaridad altísima y gasto bajo
no se contradicen: miden al VIAJERO y al PROVEEDOR, y aquí el viajero va por delante de quien le
vende.** 📌 **Sigue siendo el argumento comercial más limpio de las cuatro regiones.**
🔴 **Y la advertencia metodológica se mantiene y esta pasada la generaliza:** cerca de la mitad del
crecimiento récord de reservas brutas de 2025 en LATAM vino del **TIPO DE CAMBIO**; el balance de
2026 de Skift dice que el crecimiento global vino del **PRECIO**. **Dos regiones, dos multiplicadores
que no son más viajeros.**

🔴 **Regulación: NO se halló regulación de AI específica de viaje en ninguna jurisdicción de la
región, decimoquinta pasada.** La única referencia regulatoria que devolvieron las búsquedas fue otra
vez el **AI Act europeo**. **Se declara como hueco y no se rellena** (obligación 82):
`camara.leg.br` y `senado.leg.br` **siguen sin resolver desde este entorno**, así que el estado del
PL de AI brasileño **no se puede verificar aquí**. 📌 **Antes de comprometer un requisito de
cumplimiento en Brasil, México o Chile hay que confirmarlo contra la fuente oficial.**

""",
}

previo = open(RUTA, encoding="utf-8").read()
lineas = previo.splitlines(keepends=True)

def fronteras(txt):
    out = {}
    for i, l in enumerate(txt.splitlines(), 1):
        for r in REGIONES:
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out[r] = i
        if re.match(r'^## Posicionamiento Globant', l): out["Posicionamiento Globant"] = i
    return out

antes = fronteras(previo)
print(f"=== fronteras ANTES: {antes}")
assert len(antes) == 5, f"ABORTA: se esperaban 5 fronteras, hay {len(antes)}"
assert len(re.findall(r'^## Opportunities by region', previo, re.M)) == 1, "ABORTA: no hay UNA sola cabecera"
assert len(re.findall(r'^### Global\b', previo, re.M)) == 0, "ABORTA: existe ### Global"
for r in REGIONES:
    assert BLOQUES[r] not in previo, f"ABORTA: el bloque de {r} ya está"

# de ABAJO hacia ARRIBA para no invalidar los indices superiores
for r in sorted(REGIONES, key=lambda x: -antes[x]):
    lineas.insert(antes[r], BLOQUES[r])
nuevo = "".join(lineas)
open(RUTA, "w", encoding="utf-8").write(nuevo)

rel = open(RUTA, encoding="utf-8").read()
# 116-D9: se COMPRUEBA con la MISMA regex anclada a linea con que se LOCALIZA
for r in REGIONES:
    assert rel.count(BLOQUES[r]) == 1, f"ABORTA: {r} aparece {rel.count(BLOQUES[r])} veces"
    cab = len(re.findall(r'^### ' + re.escape(r) + r'\s*$', rel, re.M))
    assert cab == 1, f"ABORTA: {r} tiene {cab} cabeceras ancladas a línea"
    seg = re.split(r'^### ' + re.escape(r) + r'\s*$', rel, maxsplit=1, flags=re.M)[1]
    assert seg.lstrip().startswith("#### Añadido pasada 117"), f"ABORTA: {r} no abre con el bloque 117"
assert len(re.findall(r'^## Opportunities by region', rel, re.M)) == 1, "ABORTA: cabecera duplicada"
assert len(re.findall(r'^### Global\b', rel, re.M)) == 0, "ABORTA: apareció ### Global"
bloques_117 = len(re.findall(r'^#### Añadido pasada 117\b', rel, re.M))
assert bloques_117 == 4, f"ABORTA: hay {bloques_117} bloques 117, se esperaban 4"
despues = fronteras(rel)

# 116-D9 reproducido como CONTROL: la subcadena contaria de mas
subcadena_EMEA = rel.count("### EMEA")
res = {"fronteras_antes": antes, "fronteras_despues": despues,
       "lineas_antes": len(previo.splitlines()), "lineas_despues": len(rel.splitlines()),
       "borradas": 0, "regiones": REGIONES,
       "cabeceras_opportunities_by_region": 1, "secciones_Global": 0, "bloques_117": bloques_117,
       "control_116_D9": {"menciones_de_'### EMEA'_como_SUBCADENA": subcadena_EMEA,
                          "cabeceras_reales_ANCLADAS_A_LINEA": 1,
                          "la_subcadena_habria_contado": subcadena_EMEA,
                          "por_eso_se_ancla_a_linea": True},
       "medido_como": "re.match/re.findall anclado a línea sobre el fichero RELEÍDO (103-D10, 116-D9)"}
json.dump(res, open(os.path.join(RAIZ,"compose/pasada117_insercion_regional.json"),"w",
                    encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"=== fronteras DESPUÉS: {despues}")
print(json.dumps({k: res[k] for k in ("lineas_antes","lineas_despues","borradas",
      "cabeceras_opportunities_by_region","secciones_Global","bloques_117","control_116_D9")},
      ensure_ascii=False, indent=1))
