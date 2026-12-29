#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional en `intel/market.md` -- pasada 106 (travel).
🔴 LAS CINCO FRONTERAS SE MIDEN EN EL FICHERO VIVO, NO SE ESTIMAN (`92-D5`, `103-D10`).
🔴 Las cuatro cabeceras regionales son `###` -- MEDIDO contando, no supuesto (`103-D9`).
🔴 Obligacion 113: toda edicion se ancla con un CONTEO de coincidencias.
"""
import os, re, sys, json
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M = "intel/market.md"
lin = open(M, encoding="utf-8").read().split("\n")
def linea_de(p):
    for i, l in enumerate(lin, 1):
        if re.match(p, l): return i
F = {"North America": linea_de(r'^### North America'), "EMEA": linea_de(r'^### EMEA'),
     "APAC": linea_de(r'^### APAC'), "LATAM": linea_de(r'^### LATAM'),
     "FIN": linea_de(r'^## Posicionamiento Globant')}
PUNTERO_105 = [562, 4145, 8608, 12597, 16995]
medido = [F["North America"], F["EMEA"], F["APAC"], F["LATAM"], F["FIN"]]
desfase = [a-b for a, b in zip(medido, PUNTERO_105)]
print(f"=== PUNTERO: publicado por la 105 {PUNTERO_105}")
print(f"             medido en el fichero  {medido}")
print(f"             DESFASE               {desfase}  => "
      f"{'✅ CERO EN LAS CINCO (7.a consecutiva)' if not any(desfase) else '🔴 DESPLAZAMIENTO'}")
n3 = sum(1 for l in lin if re.match(r'^### (North America|EMEA|APAC|LATAM)$', l))
print(f"=== cabeceras regionales de nivel `###`: {n3} (se esperan 4)")
if n3 != 4: sys.exit("🔴 ABORTA: nivel de encabezado distinto del medido")

B = {}
B["North America"] = """
#### Añadido pasada 106 (2026-12-29) — el marco federal sigue siendo una RECOMENDACIÓN y la brecha de reserva no se cierra

- **Adopción, con la cifra que no se mueve:** el uso de gen AI para planificar viaje **se triplicó entre 2023 y
  2025** (Deloitte, *Travel & Hospitality Industry Outlook*), y en Phocuswright 2026 se proyectó que los agentes
  podrían gestionar **del 15 al 50 %** de los billetes aéreos en dos años. 🔴 **Pero Skift sigue midiendo las
  reservas REFERIDAS por AI por debajo del 1–2 % del volumen en los mayores actores.** **Tercera pasada
  consecutiva en que la brecha intención/reserva se mide y no se estrecha.**
- **Google puso la reserva de hotel dentro de AI Mode en EE. UU. (agosto 2026), con el hotel o la OTA como
  *merchant of record* — y NO ha lanzado la de vuelo.** 🔑 **El corte está exactamente donde esta KB lo viene
  nombrando: quien asume el cobro.**
- **Regulación:** el marco federal avanza como **recomendaciones legislativas de la Casa Blanca para un estándar
  nacional** (marzo 2026), **no como norma vigente**. El foco regulatorio real es **equidad algorítmica**:
  precio, asignación de asiento y prioridad de atención sin discriminación de grupos protegidos.
- 📌 **Consecuencia para un engagement NA:** un piloto agentic aquí **no choca con una norma de AI**, choca con
  **demostrabilidad de no discriminación en el pricing**. Eso es *logging* y auditoría de decisión, no *model
  cards* — y se diseña desde el día uno, no al final.
- ⚠️ **[sin verificar]** la cifra «60 % de los pilotos de AI nunca llegan a producción» circula en cobertura de
  evento sin fuente primaria localizable. **No se usa como dato.**
"""
B["EMEA"] = """
#### Añadido pasada 106 (2026-12-29) — la transparencia del AI Act ya es exigible, y es la única región donde la norma MUERDE

- 🔴 **Las obligaciones de transparencia del Reglamento de IA son exigibles desde agosto de 2026**: hay que
  **declarar que se habla con una máquina** y **etiquetar el contenido sintético**. **Multas de hasta el 3 % del
  volumen global**, y **alcanzan a empresas del Reino Unido que sirven a clientes de la UE**. **El precio
  discriminatorio está directamente prohibido.**
- **Clasificación práctica:** asistentes de viaje y personalización de fidelidad caen en general en **riesgo bajo
  o limitado** (ABTA) ⇒ **la carga es de DIVULGACIÓN, no de certificación.** 🔑 **Para un entregable: un banner
  honesto y el etiquetado del contenido generado cubren la mayor parte del cumplimiento de un asistente de
  viaje. Eso es barato y hay que presupuestarlo igual.**
- **Capital y actores:** las *startups* de AI de viaje en Europa levantaron **158 M USD en los tres primeros
  trimestres de 2026**, **más del 20 % de la financiación de riesgo europea declarada del sector** (Skift).
  **Booking Holdings supera el 70 % de cuota OTA europea** y es quien puede financiar la transición.
  **Finnair lanzó un flujo de pedido nativo con Nevio** (NDC/offer-order real, no un chatbot).
- **PYMES y sector público:** el **Tourism Data Space** y el proyecto **Tourbit** dan formación en AI a PYMES
  turísticas (Comisión Europea, *Transition Pathway for Tourism*). 📌 **Es la única región con un canal público
  de capacitación al que un partner puede engancharse en vez de competir.**
- 🔴 **Límite de entorno, cuarta pasada declarándolo:** los dominios oficiales de la UE
  (`travel-europe.europa.eu`, `home-affairs.ec.europa.eu`) **siguen sin ser alcanzables desde este entorno de
  ingesta**. Lo de arriba sale de prensa sectorial y de `transition-pathways.europa.eu`, **no del texto
  normativo**. **Las fechas de aplicación deben confirmarse contra el DOUE antes de usarse en una propuesta.**
"""
B["APAC"] = """
#### Añadido pasada 106 (2026-12-29) — la región con MÁS adopción declarada y MENOS regulación de AI

- **Adopción, y las cifras NO coinciden entre sí — se dan las tres con su fuente, no una media:**
  **53 %** de viajeros asiáticos planifica con AI (**Agoda**, *2027 Asia Travel Pulse*, **>3.300 viajeros en 11
  mercados** — la única con muestra declarada); **64 %** (**Booking.com** vía Skift); **60 %** (Web in Travel,
  Singapur, vía SCMP). 🔑 **Tres cifras con 11 puntos de separación y metodologías distintas: la dispersión ES
  el dato, y promediarlas sería inventar una cuarta.**
- 🔴 **Y el contrapeso, de la misma fuente con muestra: el 89 % quiere LA ÚLTIMA PALABRA sobre la reserva de
  hotel.** **La adopción es de PLANIFICACIÓN, no de ejecución** — el mismo corte que NA y EMEA, medido aquí con
  la cifra más alta de intención y la misma resistencia a ceder el cierre.
- **Actores:** las plataformas chinas salen al exterior con ecosistemas agentic (ITIJ, Phocuswright);
  **Fliggy publicó una *skill* de viaje para agentes** —**[alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill)**,
  **1.322★, MIT leída de los bytes**, la única pieza de esta pasada que viene de un incumbente de la región—.
  **Trip.com reporta ~400 % interanual de volumen de pedido asistido por AI.** **OTAs, superapps, pagos y
  plataformas sociales convergen en poseer la interfaz del viajero** (Phocuswright).
- **Regulación: es el hueco, y se escribe como hueco.** **No se localizó ningún marco regulatorio de AI
  específico de viaje en la región.** La gobernanza en el Sudeste Asiático se describe como **fragmentada e
  inconsistente**, por detrás de la curva de adopción. **La única acción regulatoria concreta encontrada es la
  sanción de 763 M USD de China a Trip.com Group, y es ANTIMONOPOLIO, no AI.**
- 📌 **Consecuencia: APAC es la región donde un piloto agentic tiene MENOS fricción normativa y MÁS fricción de
  confianza del usuario final.** El presupuesto va a *human-in-the-loop* en el cierre, no a cumplimiento.
"""
B["LATAM"] = """
#### Añadido pasada 106 (2026-12-29) — el sector público se mueve antes que el privado, y eso es la oportunidad

- **Mercado:** la AI en turismo en América Latina se proyecta de **~93,7 M USD (2024) a ~372,6 M USD (2029)**
  (MarketsandMarkets). 📌 **Es una PROYECCIÓN de consultora y se marca como tal; el orden de magnitud —decenas
  a centenas de millones— es lo utilizable, no el decimal.**
- 🥇 **Lo que de verdad distingue a la región en esta pasada: los ESTADOS van por delante de las plataformas.**
  **Perú** incorporó un asistente de AI conversacional al sitio oficial **Peru.travel** (abril 2026), descrito
  por su propio gobierno como **el primero oficial de Sudamérica en una plataforma nacional de turismo**;
  **Chile** opera una app nacional de viaje con asistencia AI, geolocalización y personalización.
  🔑 **En NA y EMEA el sector público REGULA; en LATAM DESPLIEGA. Para un partner, eso es un canal de entrada
  distinto: la licitación, no el *pitch* al retail.**
- **Privado:** **Rappi** empuja estrategia de viaje sobre *super app* con fidelidad, personalización y AI.
  **Skift** señala que el viaje de planificación en la región es **más abierto y menos dominado por plataforma**,
  apoyado en buscador — lo que **acelera la adopción de descubrimiento guiado por AI**.
- 🔴 **El freno, y es contable antes que tecnológico:** Phocuswire midió que **cerca de la mitad del crecimiento
  del récord de viaje regional vino del TIPO DE CAMBIO, no de más viajeros.** **Un caso de negocio construido
  sobre el crecimiento nominal en dólares de esta región es frágil.** **Expansión (MX) añade el otro freno: las
  empresas arrastran sistemas rezagados** — el proyecto real suele ser integración, no agentes.
- **Regulación: hueco declarado.** **No se localizó regulación de AI específica de viaje en América Latina.**
  Las únicas referencias normativas de las consultas fueron al Reglamento europeo, **que está fuera de la
  región**. 🔴 **Y sigue abierto el bloqueo de la nominación 3: `camara.leg.br` y `senado.leg.br` —los dos
  canales donde viviría el dato normativo brasileño— NO son alcanzables desde esta sesión. Es configuración del
  entorno, no ausencia de norma, y es la única nominación de esta KB que no se cierra escribiendo mejor código.**
- ⚠️ **[sin verificar]** «LATAM lidera globalmente en familiaridad con AI, 89 %»: es un **estudio patrocinado por
  Booking.com**. **No se usa como dato.**
"""

def inserta(reg, bloque):
    t = open(M, encoding="utf-8").read()
    ancla = f"\n### {reg}\n"
    n = t.count(ancla)
    print(f"  {reg}: ancla -> {n} coincidencia(s) (se espera 1)")
    if n != 1: sys.exit(f"🔴 ABORTA obligacion 113: {n} coincidencias para {reg}")
    open(M, "w", encoding="utf-8").write(t.replace(ancla, ancla + bloque, 1))

print("\n=== INSERCION (obligacion 113)")
for reg in ("North America", "EMEA", "APAC", "LATAM"):
    inserta(reg, B[reg])

# ---- puntero RE-MEDIDO sobre el fichero RELEIDO tras escribir (nunca sumando lineas) --
lin2 = open(M, encoding="utf-8").read().split("\n")
def linea_de2(p):
    for i, l in enumerate(lin2, 1):
        if re.match(p, l): return i
nuevo = [linea_de2(r'^### North America'), linea_de2(r'^### EMEA'), linea_de2(r'^### APAC'),
         linea_de2(r'^### LATAM'), linea_de2(r'^## Posicionamiento Globant')]
print(f"\n=== PUNTERO para la pasada 107, MEDIDO tras escribir: {nuevo}")
json.dump({"puntero_105": PUNTERO_105, "medido_antes": medido, "desfase": desfase,
           "puntero_para_107": nuevo,
           "regla": "re.match sobre el fichero releido tras escribir, nunca sumando lineas (103-D10)"},
          open("compose/pasada106_insercion_regional.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("  escrito compose/pasada106_insercion_regional.json")
