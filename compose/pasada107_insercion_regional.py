#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional en `intel/market.md` -- pasada 107 (travel).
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
PUNTERO_106 = [562, 4164, 8649, 12660, 17084]
medido = [F["North America"], F["EMEA"], F["APAC"], F["LATAM"], F["FIN"]]
desfase = [a-b for a, b in zip(medido, PUNTERO_106)]
print(f"=== PUNTERO: publicado por la 106 {PUNTERO_106}")
print(f"             medido en el fichero  {medido}")
print(f"             DESFASE               {desfase}  => "
      f"{'✅ CERO EN LAS CINCO (8.a consecutiva)' if not any(desfase) else '🔴 DESPLAZAMIENTO'}")
n3 = sum(1 for l in lin if re.match(r'^### (North America|EMEA|APAC|LATAM)$', l))
print(f"=== cabeceras regionales de nivel `###`: {n3} (se esperan 4)")
if n3 != 4: sys.exit("🔴 ABORTA: nivel de encabezado distinto del medido")

B = {}
B["North America"] = """
#### Anyadido pasada 107 (2026-12-29) -- el marco sigue sin morder y la presion se desplaza al PRECIO

- **Lo que esta pasada NO encontro, dicho primero:** la consulta regional de NA **no devolvio ni un solo
  repositorio** (octava pasada consecutiva) y **la prensa que devolvio es en su mayor parte la MISMA que la 106
  ya publico** (Deloitte, Skift < 1-2 %, Phocuswright 2026). 🔑 **Eso no es cobertura: es saturacion del canal
  a esta formulacion de consulta, y se declara.**
- **Lo unico nuevo y accionable:** la cobertura de politica apunta a que el empuje federal pro-AI **podria
  aliviar la carga regulatoria de la tecnologia de viaje mientras CRECEN los litigios por PRECIO**
  (AltexSoft). 🔑 **La direccion importa: en NA el riesgo se mueve de «cumplir una norma de AI» a «defender un
  precio ante un regulador de competencia o consumo».** Es el mismo vector que la 106 ya habia nombrado como
  auditabilidad del pricing, ahora con senyal de prensa propia.
- **Sigue vigente y re-confirmado:** el marco federal es **recomendacion legislativa (marzo 2026), no norma**;
  el foco real es **equidad algoritmica** en precio, asiento y prioridad de atencion.
- 📌 **Consecuencia sin cambios para un engagement NA, y por eso mismo mas fiable:** el entregable que hay que
  presupuestar es **registro y auditoria de la decision de precio**, no documentacion de modelo.
"""
B["EMEA"] = """
#### Anyadido pasada 107 (2026-12-29) -- la primera muestra grande de la region, y la cohorte que mas crece es la de 55-64

- 🥇 **El dato nuevo de esta pasada, y es el de mejor muestra que esta KB tiene para EMEA:** el **Marriott
  Bonvoy 2026 *Ticket to Travel* EMEA** encuesta **mas de 22.000 adultos en 11 mercados**. **Mas de la mitad de
  los viajeros de EMEA ya ha usado AI para planificar o investigar un viaje**, y **el 50 % esta abierto a usarla
  para reservar alojamiento.** 🔑 **Es la primera cifra regional de EMEA en esta KB con muestra declarada de
  cinco cifras: las de la 106 (158 M USD de financiacion) median DINERO, no viajeros.**
- 🥇 **Y la derivada temporal, que vale mas que el nivel:** en la cohorte **55-64 anyos el uso pasa del 18 %
  (2024) al 29 % (2026)**. **La adopcion no esta saturando por arriba en jovenes: esta ENTRANDO por la cohorte
  de mayor gasto.** 📌 **Para un engagement: el diseno por defecto «asistente para nativos digitales» esta
  apuntando a la cohorte equivocada.**
- 🔴 **El freno, con cifras y del lado de la OFERTA, no de la demanda:** las tres barreras declaradas por
  propietarios de hotel son **privacidad y seguridad del dato (46 %)**, **coste (42 %)** e **integracion con
  sistemas heredados (40 %)**. 🔑 **Dos de las tres son de INGENIERIA DE INTEGRACION, no de AI** -- y eso es
  exactamente lo que un estudio como este vende. **La barrera declarada es el alcance del proyecto.**
- **Sigue vigente de la 106 y no se repite aqui:** transparencia del Reglamento de IA exigible desde agosto de
  2026, multas de hasta el 3 %, y **EMEA como unica region donde la norma MUERDE hoy**.
- 🔴 **Limite de entorno, QUINTA pasada declarandolo:** los dominios normativos `*.europa.eu` **siguen sin ser
  alcanzables**. Todo lo normativo de arriba se apoya en prensa sectorial. **Confirmar contra el DOUE antes de
  usarlo en una propuesta.**
"""
B["APAC"] = """
#### Anyadido pasada 107 (2026-12-29) -- la adopcion de EMPRESA, que es otro denominador y esta KB no lo tenia

- 🥇 **El dato nuevo, y hay que leerlo con cuidado porque cambia el DENOMINADOR:** el *Future of APAC Travel
  Report 2026* de **Expedia Group** mide que **el 79 % de los NEGOCIOS de viaje de APAC ya usa AI hoy** y el
  **97 % piensa usarla**. 🔑 **Las cifras que esta KB publico en la 106 (53 % Agoda, 64 % Booking.com, 60 % WiT)
  son de VIAJEROS. Esta es de EMPRESAS. No son comparables y no se promedian** -- y el error de mezclarlas
  seria del mismo tipo que la 106 evito al no promediar las tres de viajeros.
- 📌 **Y juntas dicen algo util: la oferta declara MAS adopcion (79 %) que la demanda (53-64 %), mientras el
  89 % de los viajeros quiere la ultima palabra sobre la reserva.** **La AI ya esta desplegada del lado del
  operador; lo que no esta cedido es el cierre.** Mismo corte que NA y EMEA, por tercera fuente independiente.
- **Actores, re-confirmado:** las OTAs chinas exportan su modelo *mobile-first* a la region antes que a
  Occidente (Phocuswright); **Fliggy** mantiene su *skill* de viaje para agentes
  ([`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill), **1.322★, MIT leida de los
  bytes**, ya publicada en la 106 y **re-verificada esta pasada**).
- **Regulacion: el hueco SIGUE, y se vuelve a escribir como hueco.** **No se localizo marco de AI especifico de
  viaje en APAC.** La unica accion concreta sigue siendo la sancion **antimonopolio** de 763 M USD a Trip.com
  Group. 🔴 **Segunda pasada declarando este hueco con las mismas manos vacias: no es que no se haya mirado.**
"""
B["LATAM"] = """
#### Anyadido pasada 107 (2026-12-29) -- el tercer despliegue estatal, y el canal publico se confirma como LA via de entrada

- 🥇 **Lo nuevo: Argentina suma un planificador de viaje con AI que cubre las 24 jurisdicciones del pais.**
  Con **Peru.travel** (abril 2026, asistente conversacional oficial) y la **app nacional de Chile**, son **TRES
  estados de la region con despliegue propio**. 🔑 **La 106 llamo a esto «el sector publico despliega antes que
  la plataforma» con DOS casos; con TRES deja de ser anecdota y pasa a ser el patron de entrada de la region.**
  📌 **Para un partner: el canal es la LICITACION PUBLICA, y ya hay tres precedentes nombrables que citar en
  una.**
- **Re-confirmado de la 106, sin cifra nueva:** proyeccion de **~93,7 M USD (2024) a ~372,6 M USD (2029)**
  (MarketsandMarkets, **proyeccion de consultora, orden de magnitud utilizable y no el decimal**); **Rappi**
  sobre *super app*; y el freno contable -- **cerca de la mitad del crecimiento record vino del TIPO DE CAMBIO**
  (Phocuswire) y **las empresas arrastran sistemas heredados** (Expansion MX).
- **Regulacion: hueco declarado por segunda pasada consecutiva.** **No se localizo regulacion de AI especifica
  de viaje en America Latina.** Las unicas referencias normativas que devolvieron las consultas fueron al
  Reglamento europeo, **que esta fuera de la region**.
- 🔴 **Y el bloqueo de canal, SIN CAMBIOS y sin gasto nuevo de esfuerzo esta pasada, como se sello:**
  `camara.leg.br` y `senado.leg.br` **no son alcanzables desde esta sesion**. **Es configuracion del entorno, no
  ausencia de norma.** **Decision del duenyo.**
- ⚠️ **Sigue descartada por fuente:** «LATAM lidera globalmente en familiaridad con AI, 89 %» -- **estudio
  patrocinado por Booking.com**. **No se usa como dato.**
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
print(f"\n=== PUNTERO para la pasada 108, MEDIDO tras escribir: {nuevo}")
json.dump({"puntero_106": PUNTERO_106, "medido_antes": medido, "desfase": desfase,
           "puntero_para_108": nuevo,
           "regla": "re.match sobre el fichero releido tras escribir, nunca sumando lineas (103-D10)"},
          open("compose/pasada107_insercion_regional.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("  escrito compose/pasada107_insercion_regional.json")
