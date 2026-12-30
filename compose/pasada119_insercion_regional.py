#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion REGIONAL de la pasada 119 en `intel/market.md`. CERO RED (las 8 busquedas ya corrieron).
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
"North America": """#### Añadido pasada 119 (2026-12-29) — el suelo del cierre agentic cumple DIEZ pasadas sin moverse, y por primera vez se publica junto al único número de esta KB que sí se mueve

**Sin cambio, décima pasada consecutiva:** el cierre agentic sigue en **< 1–2 % del volumen** en los
mayores actores (Skift). 🔑 **Diez medidas planas. Esta KB deja de llamarlo «es pronto» y pasa a
tratarlo como el DATO ESTRUCTURAL del vertical: el embudo se rompe en el pago, no en la planificación.**

📌 **Y el contraste que lo hace accionable, medido esta misma pasada en el plano del código:** mientras
el cierre no se mueve, [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) tiene **27 de 27
adaptadores con test y 20 invocando su kit de conformidad**, y aun así **su propia documentación los
declara *«not supplier-certified in CI»***. 🔑 **El cuello de botella de NA y el estado del mejor
repositorio del vertical dicen lo mismo desde dos sitios distintos: lo que falta no es software de
reserva, es CERTIFICACIÓN con credenciales vivas.** ⇒ `Receta P119-1`.

**Adopción, sin novedad:** **Deloitte** mantiene que el uso de gen-AI para planificar **se triplicó
entre 2023 y 2025**. La proyección de Phocuswright de **15–50 % de billetes aéreos por agentes en dos
años** sigue siendo **un rango de 35 puntos: su propio ancho es la advertencia**. ⚠️ Prensa sectorial.

🔴 **Regulación, sin cambio de fondo y todavía partida en dos direcciones opuestas:** recomendaciones
legislativas de la Casa Blanca (marzo de 2026) hacia **un marco federal único** que alivian el
trámite, contra **exigencia creciente de PRUEBA de no discriminación algorítmica** en precio, asiento
y prioridad de atención. 📌 **Menos trámite de entrada, más carga de prueba: lo que hay que poder
enseñar sigue siendo el registro de decisiones del agente por pasajero.**

⚠️ **`www.phocuswright.com` sigue bloqueado — NOVENA pasada, y esta vez con la causa exacta en vez de
una impresión:** `curl` devuelve **000** y el proxy del entorno imprime
*«connect_rejected, HTTP 403 — this session's network settings don't allow this host»*. 🔑 **No es
que el sitio no responda: es que esta sesión tiene prohibido el host. Las dos cosas se escribían igual
en las dieciocho pasadas anteriores y no son lo mismo.**

""",
"EMEA": """#### Añadido pasada 119 (2026-12-29) — la mejor encuesta regional que esta KB ha citado (22.000 adultos, 11 mercados) y el dato que de verdad sorprende está en la cohorte de 55–64

🥇 **Marriott Bonvoy, informe EMEA 2026: más de 22.000 adultos encuestados en 11 mercados**, y **más
de la mitad de los viajeros de EMEA ya han usado AI para planificar o investigar un viaje**; **el
50 % se declara dispuesto a usarla para reservar alojamiento** en el futuro. ⚠️ Encuesta de marca,
pero **con tamaño de muestra y número de mercados publicados — es la de mayor trazabilidad de las que
esta KB ha citado para la región.**

🥇 **El dato que reencuadra la segmentación: la cohorte de 55–64 años sube a 29 % desde 18 % en
2024.** 🔑 **El crecimiento porcentual mayor no está en los jóvenes. Un piloto EMEA dirigido sólo a
*millennials* está optimizando el segmento que YA convirtió.**

**Contexto global que la región confirma:** Simon-Kucher sitúa el uso de AI para itinerarios en
**42 %**, con picos en **Arabia Saudí (76 %)** y **Emiratos (64 %)** — ambos dentro de EMEA y **por
encima de cualquier cifra europea de este bloque**. 📌 **«EMEA» agrega dos mercados que van 30 puntos
por delante con la Europa que va por detrás; para un encargo, la región no es una unidad.**

🔴 **Las tres barreras que declaran los propios hoteleros, y son de INTEGRACIÓN, no de modelo:**
privacidad y seguridad del dato **46 %**, coste **42 %**, dificultad de integrar AI con **sistemas
heredados 40 %**. 🔑 **Dos de las tres son exactamente el trabajo que vende un estudio.**

**Regulación:** el **AI Act** entra en plena aplicación, y la pregunta de despliegue que plantea la
cobertura del sector es si una implantación aguanta *«el escrutinio de un regulador, una docena de
idiomas y la exigencia interna de ROI»*. **Inversión:** las *startups* europeas de AI de viaje
levantaron **USD 158 millones en los tres primeros trimestres de 2026**. ⚠️ Prensa sectorial.

⚠️ **`*.europa.eu` sigue bloqueado — DECIMOSEXTA pasada, con la causa exacta:** `curl` da **000** y el
proxy imprime **`connect_rejected, HTTP 403`** para `travel-europe.europa.eu` y
`home-affairs.ec.europa.eu`. 🔴 **Mientras siga, todo lo que esta KB diga de EES/ETIAS y del AI Act es
de FUENTE SECUNDARIA, y «no hay regulación hallada» significa «no la he podido leer».**

""",
"APAC": """#### Añadido pasada 119 (2026-12-29) — la región con la adopción más alta del mundo publica, además, el único número de OFERTA: 79 % de las EMPRESAS de viaje ya usan AI

🥇🥇 **El dato nuevo y es de oferta, no de demanda:** el informe *Future of APAC Travel 2026* de
Expedia Group mide que **el 79 % de las empresas de viaje de APAC usa AI hoy** y que **el 97 % prevé
usarla**. 🔑 **Todas las cifras que esta KB ha publicado en 119 pasadas sobre adopción son de
VIAJEROS. Ésta es de PROVEEDORES, y es la que determina si hay con quién integrar.** 📌 **Para un
encargo APAC, la pregunta deja de ser «¿lo aceptará el viajero?» y pasa a ser «¿con qué sistema del
operador me conecto?».**

**Demanda, consistente con lo anterior:** Booking.com mide **64 % de viajeros de APAC** usando AI al
planificar o durante el viaje. Phocuswright describe la adopción regional como *«una progresión
natural»* más que una ruptura.

🥇 **Y el enchufe existe y está en esta KB con licencia leída:** **Fliggy** (Alibaba) publicó su
*skill* `flyai` para que un desarrollador añada búsqueda y reserva a un agente —
[`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill), **MIT**, **1322★**,
incorporado en la pasada 118. 🔑 **APAC es la única región donde esta KB puede nombrar, a la vez, la
adopción del proveedor (79 %) y el repositorio MIT por el que se entra.**

🔴 **Regulación: la búsqueda obligada NO encontró marco específico de AI para viaje en APAC**, y se
dice en vez de omitirlo. Lo único regulatorio que devolvió es **antimonopolio y no AI**: la
Administración Estatal de Regulación del Mercado de China determinó que **Trip.com Group infringió la
ley antimonopolio**. 📌 **Un hallazgo antimonopolio sobre el mayor OTA de la región es material para
una propuesta —condiciona a quién se puede recomendar como socio de distribución—, pero NO es
regulación de AI y no se archiva como tal.**

""",
"LATAM": """#### Añadido pasada 119 (2026-12-29) — el primer asistente conversacional OFICIAL de un Estado sudamericano ya está en producción, y el tamaño del mercado regional cabe en el presupuesto de un solo cliente grande

🥇🥇 **El hecho nuevo, y es de sector público:** **MINCETUR y PROMPERÚ integraron un asistente de
viaje con AI directamente en la plataforma oficial `peru.travel`**, presentado como **el primer
asistente conversacional oficial de AI en una plataforma nacional de turismo de Sudamérica**.
**Chile** añadió asistencia con AI, geolocalización e información personalizada a su *Travel App*.
🔑 **Durante dieciocho pasadas esta KB escribió que en LATAM el comprador es privado. Dos Estados
acaban de aparecer como compradores con producto en producción.**

🔴 **El tamaño, y es la cifra que hay que poner delante de cualquier entusiasmo:** el mercado de AI
en turismo de LATAM se proyecta de **USD 93,7 millones (2024)** a **USD 372,6 millones (2029)**,
**25,9 % CAGR**. 🔑 **El mercado REGIONAL ENTERO de 2024 es menor que el presupuesto anual de AI de
una sola cadena hotelera grande. Un CAGR del 25,9 % sobre 93,7 millones sigue siendo un mercado
pequeño, y presentarlo sólo por su porcentaje de crecimiento es el error que esta KB viene
señalando.** ⚠️ Informe de analista de pago, visto en resumen.

**Adopción:** un estudio **patrocinado por Booking.com** sitúa a LATAM **primera del mundo en
familiaridad con AI (89 %)**. ⚠️ **Patrocinado por un actor con interés directo: se cita con esa
etiqueta y no se usa como dato de planificación.** Skift añade que la fuerte dependencia del buscador
en el viaje de planificación regional **acelera la adopción del descubrimiento vía AI** — y sitúa el
cierre, igual que en NA, **por debajo del 1–2 %**.

**Actores:** **Rappi** construye oferta de viaje sobre fidelización y personalización; **Civitatis**
aparece en la cobertura del sector; y un análisis en castellano insiste en que **las empresas
latinoamericanas arrastran sistemas rezagados** — que es, otra vez, la partida de integración.

🔴 **Regulación: la búsqueda obligada NO encontró marco regional de AI para viaje**, y además
`camara.leg.br` y `senado.leg.br` siguen **bloqueados — con causa exacta esta vez:** `curl` **000** y
`connect_rejected, HTTP 403` del proxy. 🔑 **«No hay regulación hallada» en LATAM sigue significando
«no la he podido leer», y ahora consta POR QUÉ.**

""",
}

def fronteras(txt):
    out = {}
    for i, l in enumerate(txt.splitlines(keepends=True), 1):
        for r in REGIONES:
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out[r] = i
        if re.match(r'^## Posicionamiento Globant', l): out["Posicionamiento Globant"] = i
    return out

previo = open(RUTA, encoding='utf-8').read()
lineas = previo.splitlines(keepends=True)
antes = fronteras(previo)
print("=== fronteras ANTES:", antes)
assert len(antes) == 5, f"ABORTA: se esperaban 5 fronteras, hay {len(antes)}"
assert len(re.findall(r'^## Opportunities by region', previo, re.M)) == 1, "ABORTA: no hay UNA sola cabecera"
assert len(re.findall(r'^### Global\b', previo, re.M)) == 0, "ABORTA: existe ### Global"
for r in REGIONES:
    assert BLOQUES[r] not in previo, f"ABORTA: el bloque de {r} ya esta"

for r in sorted(REGIONES, key=lambda x: -antes[x]):
    lineas.insert(antes[r], BLOQUES[r])
open(RUTA, 'w', encoding='utf-8').write("".join(lineas))

rel = open(RUTA, encoding='utf-8').read()
for r in REGIONES:
    assert rel.count(BLOQUES[r]) == 1, f"ABORTA: {r} duplicado"
    cab = len(re.findall(r'^### ' + re.escape(r) + r'\s*$', rel, re.M))
    assert cab == 1, f"ABORTA: {r} tiene {cab} cabeceras ancladas"
    seg = re.split(r'^### ' + re.escape(r) + r'\s*$', rel, maxsplit=1, flags=re.M)[1]
    assert seg.lstrip().startswith("#### Añadido pasada 119"), f"ABORTA: {r} no abre con el bloque 119"
assert len(re.findall(r'^## Opportunities by region', rel, re.M)) == 1
assert len(re.findall(r'^### Global\b', rel, re.M)) == 0
b119 = len(re.findall(r'^#### Añadido pasada 119\b', rel, re.M))
assert b119 == 4, f"ABORTA: hay {b119} bloques 119"
faltan = [l for l in previo.splitlines() if l not in rel.splitlines()]
assert not faltan, f"ABORTA: {len(faltan)} lineas previas desaparecieron"
despues = fronteras(rel)
res = {"fronteras_antes": antes, "fronteras_despues": despues,
       "lineas_antes": len(previo.splitlines()), "lineas_despues": len(rel.splitlines()),
       "borradas": 0, "bloques_119": b119, "secciones_Global": 0,
       "cabeceras_opportunities_by_region": 1,
       "control_116_D9": {"subcadena_###_EMEA": rel.count("### EMEA"),
                          "cabeceras_ANCLADAS_A_LINEA": 1}}
json.dump(res, open(os.path.join(RAIZ, "compose/pasada119_insercion_regional.json"), "w",
                    encoding="utf-8"), ensure_ascii=False, indent=1)
print("=== fronteras DESPUÉS:", despues)
print(json.dumps(res, ensure_ascii=False, indent=1))
