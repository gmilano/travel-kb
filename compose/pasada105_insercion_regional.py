#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional en `intel/market.md` -- pasada 105 (travel).
🔴 LAS CINCO FRONTERAS SE MIDEN EN EL FICHERO VIVO, NO SE ESTIMAN (`92-D5`, `103-D10`).
🔴 Las cuatro cabeceras regionales son `###` -- MEDIDO contando, no supuesto (`103-D9`).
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
PUNTERO_104 = [562, 4125, 8562, 12529, 16897]
medido = [F["North America"], F["EMEA"], F["APAC"], F["LATAM"], F["FIN"]]
desfase = [a-b for a, b in zip(medido, PUNTERO_104)]
print(f"=== PUNTERO: publicado por la 104 {PUNTERO_104}")
print(f"             medido en el fichero  {medido}")
print(f"             DESFASE               {desfase}  => "
      f"{'✅ CERO EN LAS CINCO (6.ª consecutiva)' if not any(desfase) else '🔴 DESPLAZAMIENTO'}")
n3 = sum(1 for l in lin if re.match(r'^### (North America|EMEA|APAC|LATAM)$', l))
print(f"=== cabeceras regionales de nivel `###`: {n3} (se esperan 4)")
if n3 != 4: sys.exit("🔴 ABORTA: nivel de encabezado distinto del medido")

B = {}
B["North America"] = """
#### Añadido pasada 105 (2026-12-29) — el marco federal sigue siendo una RECOMENDACIÓN, y la brecha de reserva no se mueve

- **Regulación, estado real:** lo publicado sigue siendo **recomendaciones legislativas de la Casa Blanca para
  un marco federal de IA (marzo de 2026)**, no una norma en vigor. **No se ha encontrado ninguna regulación de
  IA específica de viaje en EE. UU. ni en Canadá**; lo que hay es el marco general más escrutinio de
  **no discriminación en precio, asignación de asiento y prioridad de atención**
  ([AltexSoft](https://www.altexsoft.com/travel-industry-news/trump-ai-push-may-ease-travel-tech-rules-price-fights-grow/)).
  **Fuente secundaria, y se dice.**
- 🔴 **La brecha planificar/reservar, re-medida y SIN MOVIMIENTO:** Skift mantiene las reservas referidas por IA
  **por debajo del 1–2 % del volumen** en los mayores actores, **y advierte explícitamente contra citar un
  porcentaje concreto** ([Skift](https://skift.com/plan-for-2027-with-skift-intelligence/)).
  **Esta KB lleva catorce pasadas registrando esa brecha y catorce pasadas sin verla cerrarse.**
- **Adopción:** Deloitte mantiene que el uso de IA generativa en planificación **se triplicó entre 2023 y 2025**
  ([Deloitte](https://www.deloitte.com/us/en/insights/industry/transportation/travel-hospitality-industry-outlook.html)).
- 📌 **Medido por esta pasada, no citado:** el estrato de **servidores MCP de viaje** sigue siendo norteamericano
  en herramienta (Claude Code, Codex) pero **ya no en inventario**: de los 6 publicados hoy, **uno es europeo
  multimodal** (Omio) y **otro ruso** (`travel-search-ru-mcp`). **La capa de agente se está desacoplando del
  mercado de la herramienta.**
"""
B["EMEA"] = """
#### Añadido pasada 105 (2026-12-29) — 🥇 **el primer inventario de RESERVA multimodal europeo, y su licencia lo saca del SaaS**

- 🥇🥇 **Hallazgo de inventario, no de prensa:** [`cotletdev/omio-api-mcp-server`](https://github.com/cotletdev/omio-api-mcp-server)
  (5★, push **2026-11-23**) conecta un agente a **Omio** —tren, bus y vuelo europeos— con reserva y gestión de
  viajeros. **Es el eslabón de inventario MULTIMODAL de EMEA que esta KB no tenía en 105 pasadas.**
  ⛔ **Y su licencia decide el encuadre: `Elastic License 2.0`, leída del fichero (3.860 B, `48255018b41f`).
  Prohíbe ofrecer el software a terceros como servicio alojado o gestionado.** ⇒ **PoC e interno sí; SaaS a
  cliente no.** 🔴 **La API de GitHub decía `NOASSERTION` y el lector heredado habría dicho
  `SIN FAMILIA RECONOCIDA`: sin el lector extendido de esta pasada, esta fila se habría publicado como
  "licencia dudosa" en vez de "prohibido el modelo de negocio".**
- **Adopción:** el informe EMEA de Marriott Bonvoy (**> 22.000 adultos, 11 mercados**) sitúa en **más de la
  mitad** los viajeros que ya han usado IA para planificar, con el tramo **55–64 subiendo del 18 % (2024) al
  29 %** ([Travel Agent Central](https://www.travelagentcentral.com/data-trends/marriott-bonvoy-2026-report-ai-trip-planning-lux-scaping-and-passion-pursuits-define)).
- **Barreras declaradas por hoteleros:** privacidad y seguridad **46 %**, coste **42 %**, integración con
  sistemas heredados **40 %**. 🔑 **Las tres son de INTEGRACIÓN, no de modelo — que es justo donde un estudio
  vende.**
- **Regulación:** el **AI Act** entrando en plena aplicación y guía de transparencia de la Comisión; Skift
  enmarca el problema como **fragmentación** y se pregunta si la regulación europea hará de EMEA un mercado de
  distribución **estructuralmente distinto** ([Skift](https://skift.com/2026/09/29/travel-ai-in-europe-across-borders/)).
  ⚠️ **Límite heredado y NO resuelto: los dominios oficiales de la UE siguen sin ser alcanzables desde este
  entorno.** Todo lo anterior es **fuente secundaria**.
- **Financiación:** las *startups* europeas de IA en viaje levantaron **158 M$ en los tres primeros trimestres
  de 2026**, **> 20 % de la financiación de riesgo europea declarada del año** — **[sin verificar]**, cifra de
  cobertura de evento.
"""
B["APAC"] = """
#### Añadido pasada 105 (2026-12-29) — la región con la adopción más alta y el único regulador que ya ha sancionado

- **Adopción, dos fuentes y dos sujetos distintos:** **64 % de los viajeros** de APAC usan IA al planificar o
  durante el viaje (Booking.com, [Skift](https://skift.com/2026/04/27/64-of-apac-travelers-use-ai-to-plan-trips-booking-com-laura-houldsworth-on-what-that-means/));
  **79 % de las EMPRESAS** de viaje de APAC ya usan IA y **97 % planea usarla**
  ([Expedia Group, *Future of APAC Travel 2026*](https://partner.expediagroup.com/en-us/resources/research-insights/mapping-future-of-apac-travel)).
  🔑 **Viajero y empresa son denominadores distintos y aquí van separados; mezclarlos es el error de encuadre
  más común de este vertical.**
- 🥇 **Regulación — el dato duro de la región:** la **SAMR** china declaró que **Trip.com Group infringió la ley
  antimonopolio**. **Es el único acto regulatorio CONSUMADO contra un actor de viaje grande en todo lo medido
  esta pasada, en cualquier región.** Mientras Norteamérica tiene recomendaciones y EMEA un marco entrando en
  vigor, **APAC ya tiene una sanción.**
- **Actores:** convergen OTAs, *superapps*, pagos y plataformas sociales sobre el mismo interfaz de viajero
  ([PhocusWire](https://www.phocuswire.com/news/technology/apac-travel-trends-technology-part-2-2026)); **Fliggy
  lanzó `flyai`**, *skill* enchufable para incrustar reserva de viaje en agentes — **y esta KB ya publica la
  pieza**. Trip.com declara **~400 % interanual** en volumen de pedidos asistidos por IA (**dato de la propia
  compañía**).
- 📌 **Medido, no citado:** la aguja `语料` de la 104 (**3.248** repos) y las de artefacto de esta pasada
  confirman que **el canal CJK es grande y mayoritariamente NO de viaje**. **APAC no es un hueco de inventario:
  es un hueco de AGUJA.**
"""
B["LATAM"] = """
#### Añadido pasada 105 (2026-12-29) — 🔴 **la ficha parlamentaria primaria NO es alcanzable, y se escribe así**

- 🔴 **`105-P6a` REFUTADA, y la refutación es información.** La nominación 3 de la 104 pedía **leer una ficha
  parlamentaria PRIMARIA, algo que esta KB nunca ha hecho**. Se intentó con **dos canales independientes** y
  los dos fallaron:
  | canal | host | resultado |
  |---|---|---|
  | `curl` vía proxy | `www.camara.leg.br`, `dadosabertos.camara.leg.br`, `www25.senado.leg.br` | **`connect_rejected`, HTTP 403** — *«this session's network settings don't allow this host»* |
  | *fetch* de contenido | `www.camara.leg.br` | **`ENOTFOUND`** — fuera de los dominios permitidos de la sesión |
  ⇒ **NO ALCANZABLE DESDE ESTE ENTORNO** (obligación 82: nunca «no existe»). **Idioma del canal medido:
  portugués** (obligación 127). 🔑 **Es un BLOQUEO DE CONFIGURACIÓN, no de disponibilidad, y por tanto es
  accionable: `camara.leg.br` y `senado.leg.br` tienen que añadirse a los dominios permitidos de la sesión.
  Hasta entonces, ninguna pasada podrá cerrar esta nominación por mucho que lo intente.**
- **Lo que SÍ se pudo establecer, y sigue siendo SECUNDARIO.** La contradicción de fechas que la 104 dejó
  abierta **converge** en fuentes secundarias múltiples: **urgencia aprobada el 16/12/2026 por 298–154**, y el
  **mérito NO deliberado**; el **21/12/2026** el presidente de la Cámara anunció **aplazamiento a la primera
  semana de febrero de 2027**, con retorno al Senado si hay cambios. Relator: **Aguinaldo Ribeiro**,
  con sustitutivo que instituye la **Lei Geral de Inteligência Artificial**.
  🔴 **Convergencia de secundarias NO ES una ficha primaria**, y por eso `105-P6b` queda **IMPUNTUABLE** y la
  nominación **ABIERTA**.
- **Adopción:** LATAM encabeza la **familiaridad** declarada con la IA (**89 %** dice saber cómo funciona,
  Booking.com/Statista), por delante de APAC. ⚠️ **Familiaridad declarada no es uso y menos aún reserva.**
- **Actores públicos, que es la especificidad de la región:** **Perú** lanzó asistente oficial en `Peru.travel`
  (Mincetur + PROMPERÚ, abril de 2026) y **Chile** tiene *Chile Travel App* con asistencia IA; **Rappi** empuja
  oferta de viaje con fidelización y personalización. 🔑 **En LATAM el que despliega agentes de viaje es, en
  parte, el ESTADO — un comprador que ninguna otra región de este mapa tiene.**
- ⚠️ **Mercado:** proyección de **93,7 M$ (2024) → 372,6 M$ (2029), CAGR 25,9 %** — **[sin verificar]**,
  previsión de consultora.
"""
for region, bloque in B.items():
    t = open(M, encoding="utf-8").read()
    anclas = [l for l in t.split("\n") if l.strip() == f"### {region}"]
    print(f"  ancla «### {region}»: {len(anclas)} coincidencia(s) (se espera 1)")
    if len(anclas) != 1: sys.exit("🔴 ABORTA: obligacion 113")

lin2 = open(M, encoding="utf-8").read().split("\n")
salida, orden = [], ["North America", "EMEA", "APAC", "LATAM"]
i = 0
while i < len(lin2):
    salida.append(lin2[i])
    actual = lin2[i].strip()[4:] if lin2[i].startswith("### ") else None
    if actual in orden:
        j = i + 1
        while j < len(lin2) and not (lin2[j].startswith("### ") or lin2[j].startswith("## ")):
            salida.append(lin2[j]); j += 1
        salida.extend(B[actual].split("\n")); i = j; continue
    i += 1
open(M, "w", encoding="utf-8").write("\n".join(salida))
print(f"  ✅ cuatro bloques regionales insertados")

lin3 = open(M, encoding="utf-8").read().split("\n")
def ldq(p):
    for i, l in enumerate(lin3, 1):
        if re.match(p, l): return i
nuevo = [ldq(r'^### North America'), ldq(r'^### EMEA'), ldq(r'^### APAC'),
         ldq(r'^### LATAM'), ldq(r'^## Posicionamiento Globant')]
print(f"=== PUNTERO PARA LA 106, MEDIDO en el fichero releido (nunca sumando lineas): {nuevo}")
json.dump({"puntero_104": PUNTERO_104, "medido_antes": medido, "desfase": desfase,
           "puntero_para_la_106": nuevo, "cabeceras_###": n3},
          open("compose/pasada105_insercion_regional.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
