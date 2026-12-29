#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional en `intel/market.md` -- pasada 108 (travel).
🔴 LAS CINCO FRONTERAS SE MIDEN EN EL FICHERO VIVO, NO SE ESTIMAN (`92-D5`, `103-D10`).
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
PUNTERO_107 = [562, 4180, 8686, 12715, 17160]
medido = [F["North America"], F["EMEA"], F["APAC"], F["LATAM"], F["FIN"]]
desfase = [a-b for a, b in zip(medido, PUNTERO_107)]
print(f"=== PUNTERO: publicado por la 107 {PUNTERO_107}")
print(f"             medido en el fichero  {medido}")
print(f"             DESFASE               {desfase}  => "
      f"{'✅ CERO EN LAS CINCO (9.a consecutiva)' if not any(desfase) else '🔴 DESPLAZAMIENTO'}")
n3 = sum(1 for l in lin if re.match(r'^### (North America|EMEA|APAC|LATAM)$', l))
print(f"=== cabeceras regionales de nivel `###`: {n3} (se esperan 4)")
if n3 != 4: sys.exit("🔴 ABORTA: nivel de encabezado distinto del medido")

B = {}
B["North America"] = """
#### Añadido pasada 108 (2026-12-29) — la banda de pronóstico más ancha que esta KB ha recogido, y por qué no se puede presupuestar contra ella

- **Lo que NO devolvió esta pasada, primero:** la consulta regional de NA **no devolvió ni un solo repositorio**
  (**novena pasada consecutiva**, `108-P5a`). La prensa es en buena parte la ya publicada en la 106 y la 107
  (Deloitte, Skift < 1–2 %, AltexSoft sobre el empuje federal). 🔑 **Saturación del canal a esta formulación,
  no cobertura, y se declara.**
- 🥇 **El dato nuevo, y es una ADVERTENCIA más que un dato:** en The Phocuswright Conference 2026 se pronosticó
  que **los agentes AI podrían reservar entre el 15 % y el 50 % de los billetes de avión en dos años**.
  🔴 **Es una proyección de conferencia, no una medición, y la banda es de 35 puntos: el extremo bajo y el alto
  describen dos industrias distintas.** 📌 **Para un engagement NA: esta cifra NO se usa para dimensionar nada.
  Se cita, con su banda y su origen, como prueba de que el sector todavía no sabe el tamaño de lo que viene.**
- **Y el contraste que la hace legible, de la misma región y el mismo trimestre:** Skift sostiene que las
  **reservas referidas por AI siguen por debajo del 1–2 % del volumen** en los mayores actores, y que **ninguna
  cifra concreta está sostenida por reporting**. 🔑 **El suelo medido es < 2 % y el techo pronosticado es 50 %.
  Esa distancia ES el estado del vertical en NA.**
- **Adopción, con la mejor fuente de la región:** Deloitte mide que **el uso de gen AI en la planificación de
  viaje se TRIPLICÓ entre 2023 y 2025**, liderado por millennials. **Es una derivada, no un nivel**, y coincide
  en dirección con la cohorte 55–64 de EMEA: **la adopción crece por donde esta KB no estaba mirando.**
- **Regulación, re-confirmada sin cambios:** recomendación legislativa federal (marzo 2026), **no norma**; el
  foco real es **equidad algorítmica** en precio, asiento y prioridad de atención. **Google puso la reserva
  agéntica de hotel en pruebas en vivo en EE. UU. en agosto de 2026.**
- 📌 **Consecuencia sin cambios, y por eso más fiable: lo presupuestable en NA sigue siendo REGISTRO Y AUDITORÍA
  DE LA DECISIÓN DE PRECIO**, no documentación de modelo.
"""
B["EMEA"] = """
#### Añadido pasada 108 (2026-12-29) — 🥇🥇 la VISIBILIDAD EN LA RESPUESTA AI como capa competitiva, y es un entregable que esta KB no tenía

- 🥇🥇 **El hallazgo de la pasada para EMEA, y es accionable tal cual:** Skift documenta que **los hoteles
  independientes de Europa corren el riesgo de ser INVISIBLES en las respuestas de AI de viaje antes siquiera
  de competir por una reserva.** 🔑 **Es una capa de competencia nueva y distinta del SEO: no se trata de
  posicionar una página, sino de EXISTIR en el corpus con el que responde un agente.** 📌 **Para un partner:
  es un entregable nombrable —auditoría de presencia en respuesta agéntica, datos estructurados, feeds— y
  tiene un comprador claro: los ~ 60 % de la planta hotelera europea que no es cadena.**
- 🥇 **Y la tesis regional que lo enmarca, con fuente:** *«Europa es donde la AI de viaje tiene que demostrar
  que funciona ATRAVESANDO FRONTERAS»* (Skift, 09-2026). **Cumplimiento, IDIOMA y soberanía del dato son lo que
  decide quién puede escalar en travel europeo** — no la calidad del modelo. 🔑 **Esta KB ya midió ese mismo
  mecanismo en su propio canal: la 103 descubrió que su cobertura era función del IDIOMA de la consulta. La
  restricción que la 103 encontró en el instrumento es la que el mercado encuentra en el producto.**
- **Nuevo en el calendario del sector:** Skift llevó su **Data + AI Summit a Europa por primera vez** (2026) y
  publicó *«cinco decisiones en la sala»*. 📌 **Dato de agenda comercial: es el foro donde se concentra el
  comprador europeo de esta capa.**
- **Despliegues nombrables, los dos nuevos en esta KB:** **Finnair** es la **primera aerolínea del mundo en
  crear una *Native Order* sobre Nevio** (Amadeus), y **Accor** opera **IDeaS G3 RMS en su cartera global**.
  🔑 **Los dos son del lado de la OFERTA y del núcleo transaccional —orden y precio—, no del chat al viajero.**
- **Re-confirmado de la 106 y la 107, sin repetir cifras:** transparencia del Reglamento de IA exigible desde
  agosto de 2026 y multas de hasta el 3 %; **EMEA sigue siendo la única región donde la norma MUERDE**;
  Marriott Bonvoy EMEA (> 22.000 adultos, 11 mercados, cohorte 55–64 del 18 % al 29 %); 158 M USD levantados
  por startups europeas de AI de viaje en los tres primeros trimestres de 2026; y las tres barreras de los
  propietarios de hotel (**privacidad 46 % · coste 42 % · integración con heredados 40 %**).
- 🔴 **Límite de entorno, SEXTA pasada declarándolo:** los dominios `*.europa.eu` **siguen sin ser alcanzables**
  desde esta sesión. Todo lo normativo de arriba se apoya en prensa sectorial. **Confirmar contra el DOUE antes
  de usarlo en una propuesta.**
"""
B["APAC"] = """
#### Añadido pasada 108 (2026-12-29) — el PRIMER número de VOLUMEN transaccional de toda la KB, y viene de aquí

- 🥇🥇 **Lo nuevo y lo más importante: Trip.com reporta que el volumen de pedidos asistidos por AI creció
  ~ 400 % interanual** (dato de uso de TripGenie). 🔑 **Es la PRIMERA cifra de VOLUMEN TRANSACCIONAL que entra
  en esta KB.** Todo lo demás que esta KB publica sobre adopción —52 %, 64 %, 79 %, 91 %— mide **intención o
  uso declarado en encuesta**; esto mide **pedidos**. ⚠️ **Y por eso hay que decir sus dos límites: es
  **autorreportado por la plataforma** y es un **crecimiento RELATIVO sin base publicada** — un 400 % sobre una
  base pequeña sigue siendo una base pequeña, y es compatible con el < 1–2 % que Skift mide en NA.**
  📌 **Se cita como la mejor señal disponible de que el cierre SÍ se está moviendo en APAC, y como la peor
  base posible para dimensionar un negocio.**
- 🔴 **Una CORRECCIÓN a lo que esta KB publicó en la 107:** la 107 escribió *«53 % Agoda»*. La fuente de esta
  pasada dice **cerca del 63 % de los viajeros de Asia con probabilidad de usar AI en su próximo viaje**
  (Agoda, perspectiva 2026). 🔑 **No se promedian ni se eligen: se publican las dos con su fecha, porque la KB
  no tiene el instrumento para decidir cuál es la buena.** ⚠️ **Y la lección de método es la de siempre aquí:
  una cifra de encuesta citada de segunda mano se mueve entre pasadas sin que nada avise.**
- **Re-confirmado, y el reparto oferta/demanda sigue siendo el mismo:** **79 % de los NEGOCIOS de viaje de APAC
  ya usa AI y 97 % piensa usarla** (Expedia Group, *Future of APAC Travel 2026*) contra **64 % de los
  VIAJEROS** (Booking.com). **Son denominadores distintos y no se promedian.** La oferta declara más adopción
  que la demanda, y **el 89 % de los viajeros quiere la última palabra sobre la reserva**.
- **Actores:** las OTAs chinas exportan su modelo *mobile-first* a la región antes que a Occidente
  (Phocuswright); **Fliggy** mantiene su *skill*
  ([`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill), **1.322★, MIT leída de los
  bytes**, ya publicada y re-verificada); **HBX Group** describe *diversidad regulatoria, infraestructura
  desigual y adopción digital rápida* como las tres presiones operativas de la región.
- 🔴 **Regulación: el hueco SIGUE, TERCERA pasada consecutiva declarándolo con las manos vacías.** **No se
  localizó marco de AI específico de viaje en APAC.** La única acción concreta sigue siendo la sanción
  **antimonopolio de 763 M USD a Trip.com Group** (SAMR, julio 2026). **No es que no se haya mirado.**
"""
B["LATAM"] = """
#### Añadido pasada 108 (2026-12-29) — la proyección de la región ya tiene su CAGR explícito, y el hueco regulatorio cumple tres pasadas

- 🥇 **Lo nuevo, y es prensa PROPIA de la región y no traducida:** `travel2latam` publica *«la AI redefine el
  comportamiento del viajero latinoamericano»*. 🔑 **Importa como CANAL antes que como dato: es la primera vez
  en tres pasadas que una fuente regional propia entra en esta sección sin pasar por Skift o Phocuswire.**
  📌 **Y conecta con lo que la 103 midió en el instrumento: el canal en español existe y devuelve; el canal en
  inglés no lo ve.**
- **La proyección de mercado, ahora con su tasa explícita:** de **~ 93,7 M USD (2024) a ~ 372,6 M USD (2029)**,
  **CAGR 25,9 %** (MarketsandMarkets). ⚠️ **Proyección de consultora: orden de magnitud utilizable, el decimal
  no.** 🔑 **Con la tasa a la vista se puede decir algo que la cifra sola no dejaba: 25,9 % es crecimiento de
  mercado NACIENTE —es la forma de una base pequeña, no la de un mercado que se está tomando.**
- **Re-confirmado de la 107, y sigue siendo el patrón de entrada de la región:** **TRES estados con despliegue
  propio** — **Perú** (MINCETUR y PROMPERÚ integraron el asistente virtual directamente en la plataforma
  oficial `Peru.travel`), **Chile** (app nacional con asistente) y **Argentina** (planificador que cubre las 24
  jurisdicciones). 📌 **El canal de entrada es la LICITACIÓN PÚBLICA y ya hay tres precedentes nombrables.**
  **Rappi** sigue construyendo viaje sobre su *super app*, con lealtad y personalización.
- **El freno contable, re-confirmado y sin cifra nueva:** cerca de **la mitad del crecimiento récord vino del
  TIPO DE CAMBIO**, no de viajeros (Phocuswire), y **las empresas arrastran sistemas heredados**
  (Expansión MX). Skift lo titula *«crecimiento, pero no a cualquier precio»*.
- 🔴 **Regulación: hueco declarado por TERCERA pasada consecutiva.** **No se localizó regulación de AI
  específica de viaje en América Latina.** Las únicas referencias normativas que devolvieron las consultas
  fueron al Reglamento europeo, **que está fuera de la región.**
- 🔴 **Bloqueo de canal, sin gasto nuevo de esfuerzo esta pasada, como se selló:** `camara.leg.br` y
  `senado.leg.br` **no son alcanzables desde esta sesión. Es configuración del entorno, no ausencia de norma.
  Decisión del dueño.**
- ⚠️ **Sigue descartada por fuente:** «LATAM lidera globalmente en familiaridad con AI, 89 %» —
  **estudio patrocinado por Booking.com. No se usa como dato.**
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

lin2 = open(M, encoding="utf-8").read().split("\n")
def linea_de2(p):
    for i, l in enumerate(lin2, 1):
        if re.match(p, l): return i
nuevo = [linea_de2(r'^### North America'), linea_de2(r'^### EMEA'), linea_de2(r'^### APAC'),
         linea_de2(r'^### LATAM'), linea_de2(r'^## Posicionamiento Globant')]
print(f"\n=== PUNTERO para la pasada 109, MEDIDO tras escribir: {nuevo}")
json.dump({"puntero_107": PUNTERO_107, "medido_antes": medido, "desfase": desfase,
           "puntero_para_109": nuevo,
           "regla": "re.match sobre el fichero releido tras escribir, nunca sumando lineas (103-D10)"},
          open("compose/pasada108_insercion_regional.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("  escrito compose/pasada108_insercion_regional.json")
