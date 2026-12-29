#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional en `intel/market.md` -- pasada 109 (travel).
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
F = {"North America": linea_de(r'^### North America$'), "EMEA": linea_de(r'^### EMEA$'),
     "APAC": linea_de(r'^### APAC$'), "LATAM": linea_de(r'^### LATAM$'),
     "FIN": linea_de(r'^## Posicionamiento Globant')}
PUNTERO_108 = [562, 4204, 8738, 12795, 17268]
medido = [F["North America"], F["EMEA"], F["APAC"], F["LATAM"], F["FIN"]]
desfase = [a-b for a, b in zip(medido, PUNTERO_108)]
print(f"=== PUNTERO: publicado por la 108 {PUNTERO_108}")
print(f"             medido en el fichero  {medido}")
print(f"             DESFASE               {desfase}  => "
      f"{'✅ CERO EN LAS CINCO (10.a consecutiva)' if not any(desfase) else '🔴 DESPLAZAMIENTO'}")
n3 = sum(1 for l in lin if re.match(r'^### (North America|EMEA|APAC|LATAM)$', l))
print(f"=== cabeceras regionales de nivel `###`: {n3} (se esperan 4)")
if n3 != 4: sys.exit("🔴 ABORTA: nivel de encabezado distinto del medido")

B = {}
B["North America"] = """
#### Añadido pasada 109 (2026-12-29) — décima saturación consecutiva del canal, y el único dato nuevo mueve la disrupción a la CABINA DELANTERA

- **Lo que NO devolvió, primero y sin adornos:** la consulta regional de NA **no devolvió ni un repositorio**
  (**décima pasada consecutiva**, `109-P5a`) y la prensa es **en su mayoría la ya publicada en las pasadas
  106–108** (Deloitte sobre el triplicado 2023–2025, Skift sobre < 1–2 % del volumen, la recomendación
  legislativa federal de marzo de 2026, la equidad algorítmica en precio y asiento). 🔑 **Saturación del canal
  a esta formulación, y se declara: no es cobertura.**
- 🥇 **El dato nuevo, y reencuadra dónde empieza la disrupción:** Skift (**17-12-2026**) sostiene que *la
  próxima disrupción AI del viaje **empieza por la parte delantera del avión***. 📌 **Para un engagement NA
  esto cambia el comprador:** no es el motor de reservas de masas, es **cabina premium / business travel**,
  donde el ticket soporta el coste de un agente y el cliente ya espera trato diferenciado.
- **Y el contexto macro que lo hace creíble, de la misma fuente y el mismo trimestre:** Skift apunta que **el
  crecimiento del viaje en 2026 vino de PRECIOS MÁS ALTOS pagados por viajeros más ricos, no de más viajes.**
  🔑 **Las dos frases encajan: si el crecimiento está en el gasto alto y no en el volumen, la AI se paga antes
  arriba que abajo.** ⚠️ **Es una lectura de esta KB uniendo dos piezas de Skift, no una tesis de Skift: se
  dice.**
- **Mirando a 2027, declarado como PRONÓSTICO y no como medida:** Skift espera *agentes AI entrando en el
  circuito principal con la mayor parte de la industria no preparada*. **Es expectativa de cierre de año, sin
  cifra. No se presupuesta contra ella** — misma disciplina que con la banda 15–50 % de Phocuswright que esta
  KB recogió en la 108 y marcó como no presupuestable.
- 📌 **Consecuencia sin cambios respecto a la 108, y por eso más fiable: lo presupuestable en NA sigue siendo
  REGISTRO Y AUDITORÍA DE LA DECISIÓN DE PRECIO.** **Lo que esta pasada añade es a QUIÉN vendérselo primero:
  al producto de cabina premium.**
"""
B["EMEA"] = """
#### Añadido pasada 109 (2026-12-29) — 🥇🥇 la primera cifra de DINERO del vertical en la región, y el cuello de botella medido en porcentajes

- 🥇🥇 **El dato que esta KB no tenía: inversión, con denominador.** Las *startups* europeas de AI de viaje
  levantaron **158 millones de USD en los tres primeros trimestres de 2026**, y eso es **más del 20 % de toda
  la financiación de riesgo europea divulgada del año** en el sector. 🔑 **Es la primera vez que esta KB puede
  poner una cifra de capital al lado de las cifras de adopción.** ⚠️ **«Divulgada» hace el trabajo pesado en
  esa frase: el denominador excluye rondas no anunciadas.**
- 🥇 **El cuello de botella, y viene en porcentajes accionables.** Para el propietario hotelero las barreras
  son **privacidad y seguridad del dato 46 %**, **coste 42 %** e **integración con sistemas heredados 40 %**.
  📌 **Las tres son entregables de estudio, no objeciones de venta:** *DPIA* y residencia del dato para la
  primera, **un piloto de alcance cerrado** para la segunda, y **la capa de integración sobre el PMS existente**
  para la tercera — que es exactamente lo que `verticals/solutions.md` recomienda hacer sobre `QloApps`/`Odoo`.
- **Adopción, con el matiz generacional que la 108 ya había detectado y esta pasada confirma con número:** más
  de la mitad de los viajeros EMEA ya han usado AI para planificar (Marriott Bonvoy, **> 22.000 adultos,
  11 mercados**), y la cohorte **55–64 está en el 29 %, desde el 18 % en 2024**. 🔑 **La adopción crece por la
  cohorte que nadie estaba midiendo**, y es +11 puntos en dos años.
- 🥇 **Y el plano de pedido se estrena en la región, que es el `IATA ONE Order` de esta KB hecho producto:**
  **Finnair es la primera aerolínea del mundo en crear un *Native Order* con Amadeus Nevio.** 🔑 **El
  `Native Order` sustituye al PNR y al billete por un pedido único — es el modelo que `IATA ONE Order` lleva
  años especificando y que la pasada 108 midió con `total_count` = 2 en GitHub.** 🔴 **Propietario de punta a
  punta: la norma tiene corpus abierto de CERO y su primera implementación real es cerrada.** En hotel, el
  equivalente de escala es **Accor desplegando IDeaS G3 RMS** en su cartera.
- **Regulación, sin novedad verificable:** el **EU AI Act** entrando en plena aplicación sigue siendo el factor
  estructural, y Skift plantea la pregunta abierta de **si la regulación europea convierte a Europa en un
  mercado de distribución estructuralmente distinto**. 🔴 **Los dominios oficiales de la UE siguen sin ser
  alcanzables desde este entorno (séptima pasada): no se verifica calendario contra fuente primaria y se dice.**
"""
B["APAC"] = """
#### Añadido pasada 109 (2026-12-29) — 🥇🥇🥇 el primer número del lado de la OFERTA, y la asimetría de instrumental que esta KB denunció queda rota por él

- 🥇🥇🥇 **El hallazgo de la pasada, y corrige un hueco que esta KB nombró en la 108.** La tendencia 14 cerró
  diciendo que *«ninguna de las cinco fuentes mide el cierre: cuatro miden intención»* — **todas del lado del
  VIAJERO.** El informe *Future of APAC Travel 2026* de Expedia mide **el otro lado**: **79 % de las EMPRESAS
  de viaje de APAC usan AI hoy y 97 % planean usarla.** 🔑 **La adopción de la oferta (79 %) va MUY por delante
  del cierre de la demanda (< 2 % del volumen): el embudo no está tapado por falta de despliegue, sino por
  falta de CONFIANZA EN EL PAGO.** ⚠️ **Es un informe de Expedia sobre el sector en que Expedia compite: cifra
  de parte, publicada con eso dicho.**
- 🥇 **Y el único número de VOLUMEN real que esta KB ha conseguido en diez pasadas:** Trip.com publicó tres
  años de datos de uso de **TripGenie** (marzo de 2026) con un **crecimiento del volumen de pedidos asistidos
  por AI de ~400 % interanual**. 🔑 **Es una DERIVADA de un volumen propietario, no un nivel**, y por tanto no
  se puede comparar con el < 2 % de Skift; **pero es lo más cerca de «cierre» que el sector ha publicado.**
- **Adopción de la demanda, consolidada:** **64 %** de los viajeros APAC usan AI al planificar o durante el
  viaje (Booking.com) y **~63 %** dicen que la usarán en el próximo viaje (Agoda). **Y el desglose por país,
  que es lo que convierte «APAC» en algo operativo:** **China 81 %**, **Arabia Saudí 76 %**, **India 71 %**,
  **EAU 64 %** — contra **más del 50 %** de EMEA. 🔑 **La región no es homogénea y el techo mundial está en
  China; «APAC» como un solo bucket oculta 17 puntos entre China e India.**
- 🥇 **Regulación: la primera SANCIÓN firme que esta KB registra en cualquier región.** La **State
  Administration for Market Regulation** de China determinó que **Trip.com Group violó la ley antimonopolio**,
  con una penalización reportada de **763 millones de USD**. 🔑 **Nótese el plano: no es regulación DE AI, es
  derecho de la competencia aplicado a una OTA — y pega en la misma compañía que publica el mejor dato de
  adopción de AI de la región.** 📌 **Para un engagement APAC: el riesgo regulatorio del vertical es
  ANTIMONOPOLIO Y DISTRIBUCIÓN antes que gobernanza de modelo.**
- **Actores:** las OTA chinas están posicionadas para **exportar su modelo móvil —contenido, pagos, alianzas y
  ahora reserva con AI— a APAC primero**; las *superapps* han entrado en viaje; y **Fliggy (Alibaba) publicó la
  skill `flyai`** para flujos de agente, **ya inventariada en los ocho ficheros de esta KB** (MIT, 1.322★).
"""
B["LATAM"] = """
#### Añadido pasada 109 (2026-12-29) — 🥇🥇 la región lidera el mundo en FAMILIARIDAD con la AI, y quien despliega la capa de turismo es el ESTADO

- 🥇🥇 **El dato que da la vuelta al relato de esta KB sobre LATAM:** según un estudio patrocinado por
  Booking.com, **América Latina LIDERA EL MUNDO en familiaridad con la AI, con un 89 % de los encuestados
  declarando que conocen la AI y cómo funciona.** 🔑 **Diecinueve pasadas de esta KB midieron LATAM como «el
  hueco» del plano del CÓDIGO. En el plano de la FAMILIARIDAD la región va primera.** ⚠️ **Patrocinado por
  Booking.com y mide *familiaridad autodeclarada*, que es el indicador más blando de toda esta ficha: se
  publica con las dos advertencias y NO se usa para dimensionar.**
- 🥇 **Y el mecanismo regional, que confirma lo que las pasadas 85–91 venían midiendo desde el padrón:
  EL EMISOR ES EL ESTADO.** **MINCETUR y PROMPERÚ integraron un asistente de viaje AI directamente en
  `Peru.travel`, la plataforma turística oficial del Perú**, y **la app nacional de viaje de Chile añadió un
  asistente AI** junto a geolocalización e información personalizada. 🔑 **Es el mismo patrón que esta KB
  midió con el padrón de huéspedes: en LATAM la capa pública llega antes que la privada.**
  🔴 **Y la misma limitación de siempre, sin cambios: NINGUNA de las dos tiene repositorio público
  localizable.** **El Estado publica hacia afuera y NO concede — undécima pasada consecutiva.**
- **Tamaño del mercado, marcado como lo que es:** un informe de consultora proyecta la AI en turismo de LATAM
  de **93,7 M USD (2024) a 372,6 M USD (2029)**, un **25,9 % CAGR**. ⚠️ **[sin verificar]** — informe de pago
  de proveedor, sin metodología accesible. **Se cita como orden de magnitud y nada más.** 📌 **Compárese con
  los 158 M USD de inversión de UN SOLO AÑO en EMEA: el mercado entero proyectado de LATAM a cinco años vista
  es del orden de dos años de financiación europea.**
- **Dinámica de distribución, y es la que explica por qué la adopción podría ser rápida:** Skift describe la
  planificación en la región como **más abierta y menos dominada por plataforma, con fuerte dependencia de la
  búsqueda** — lo que crea las condiciones para una adopción veloz del descubrimiento guiado por AI. **Y el
  mismo artículo mantiene el suelo: < 1–2 % del volumen referido por AI en los mayores actores**, igual que
  en NA.
- **Actores privados y fricción:** **Rappi** (la *superapp* regional) tiene una apuesta de viaje montada sobre
  lealtad, personalización y AI. 🔴 **Y la fricción con nombre: LATAM está entre las regiones con mayor
  preocupación por FRAUDE EN EL PAGO en línea** — que es precisamente el punto donde el embudo agentic se
  rompe en las cuatro regiones. 📌 **En una cumbre del WTTC, representantes de Google y Microsoft situaron a
  *retail* y *salud* por delante del viaje en adopción de AI** (Expansión, 10-2026): **el vertical va por
  detrás, y eso se dice aunque sea incómodo para una KB de viaje.**
"""

texto = "\n".join(lin)
for reg, bloque in B.items():
    patron = f'^### {re.escape(reg)}$'
    n = len(re.findall(patron, texto, re.M))
    if n != 1: sys.exit(f"🔴 ABORTA: `### {reg}` aparece {n} veces (obligacion 113)")
    texto = re.sub(patron, lambda m: m.group(0) + "\n" + bloque.rstrip(), texto, count=1, flags=re.M)
    print(f"    ✅ insertado bajo `### {reg}` ({len(bloque.splitlines())} lineas)")
open(M, "w", encoding="utf-8").write(texto)

# ---- RE-MEDIR las cinco fronteras SOBRE EL FICHERO RELEIDO (`103-D10`) ---------------
lin2 = open(M, encoding="utf-8").read().split("\n")
def linea_de2(p):
    for i, l in enumerate(lin2, 1):
        if re.match(p, l): return i
nuevo = [linea_de2(r'^### North America$'), linea_de2(r'^### EMEA$'), linea_de2(r'^### APAC$'),
         linea_de2(r'^### LATAM$'), linea_de2(r'^## Posicionamiento Globant')]
print(f"\n=== PUNTERO PARA LA 110, medido con `re.match` sobre el fichero RELEIDO: {nuevo}")
json.dump({"puntero_108": PUNTERO_108, "medido_antes": medido, "desfase": desfase,
           "puntero_110": nuevo, "cabeceras_regionales": n3},
          open("compose/pasada109_insercion_regional.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("  escrito compose/pasada109_insercion_regional.json")
