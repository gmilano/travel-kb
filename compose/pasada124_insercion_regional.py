#!/usr/bin/env python3
"""pasada 124 (travel) -- inserta un bloque en CADA UNA de las cuatro regiones de
intel/market.md. Inserta de ABAJO ARRIBA. VERIFICA las cuatro cabeceras y los dos
controles ANTES de escribir un solo byte y ABORTA si alguna no coincide.
Punteros heredados de la 123: 562 / 4663 / 9739 / 14300, controles 560 y 19351.
"""
import os, sys

REGIONES = [
    (562,   "### North America"),
    (4663,  "### EMEA"),
    (9739,  "### APAC"),
    (14300, "### LATAM"),
]
CONTROLES = [(560, "## Opportunities by region"), (19351, "## Posicionamiento Globant")]

NA = """
#### Añadido pasada 124 (2026-12-30) — North America: **la horquilla más ancha que esta KB ha publicado sobre un mismo hecho — 15–50 % frente a «menos del 1–2 %» — y las dos cifras son del mismo trimestre**

- 🔴 **DOS cifras sobre la misma pregunta, separadas por un orden de magnitud y medio.** Phocuswright
  (conferencia 2026) estima que los agentes de AI podrían reservar **entre el 15 % y el 50 %** de los
  billetes aéreos **en dos años**; Skift mide que las reservas **referidas por AI** siguen **por
  debajo del 1–2 %** del volumen en los mayores actores. **No se contradicen: una es PROYECCIÓN a
  dos años y la otra es MEDIDA de hoy.** 🔑 **Se publican juntas y etiquetadas precisamente porque
  separadas cada una vende un pliego distinto.** Y la propia fuente de Skift advierte que **de su
  reporte no puede extraerse un porcentaje fiable**: la etiqueta va puesta.
- **Adopción del lado del viajero:** Deloitte mide que el uso de AI generativa en la planificación
  de viaje **se triplicó de 2023 a 2025**, con los *millennials* al frente. **Es crecimiento de
  PLANIFICACIÓN, no de reserva** — que es justo la brecha que la cifra de Skift cuantifica.
- **El canal, en pruebas vivas:** Google movió la **reserva hotelera agentic a pruebas en vivo en
  EE. UU. en agosto de 2026**.
- **Regulación: la dirección es DESREGULATORIA y el pleito está en el PRECIO.** La Casa Blanca
  publicó en **marzo de 2026** recomendaciones legislativas para un **marco federal único** de AI.
  La materia viva no es «AI»: es **discriminación en precio, asignación de asiento y prioridad de
  atención**. ⚠️ **La fuente que detalla esa lista es un agregador de baja calidad y se etiqueta
  como tal**; lo que sí sostiene Deloitte es que la supervisión tecnológica está entre sus puntos de
  vigilancia para 2026.
- **Comprador de referencia:** **OTA y motor de búsqueda.** En el escenario de Phocuswright 2026
  estaban United Airlines, Hilton, Airbnb, Priceline, Booking Holdings y Google.
- 🔴 **Hueco declarado:** **cero repositorios nuevos** de esta región en las consultas obligadas
  (**décima saturación consecutiva**, `124-P4`). **No se miró** el estado de las normas estatales de
  AI (California, Colorado) frente al marco federal propuesto, y **se dice en vez de callarse**.
"""

EMEA = """
#### Añadido pasada 124 (2026-12-30) — EMEA: **la primera cifra de esta KB que mide el FRENO en vez del interés, y los tres frenos son de ingeniería, no de mercado**

- 🥇 **Los obstáculos, medidos y ordenados** (encuesta a propietarios hoteleros): **privacidad y
  seguridad del dato 46 %**, **coste 42 %**, **dificultad de integrar AI con sistemas heredados
  40 %**. 🔑 **Ninguno de los tres es «no vemos el valor».** Los tres son **entregables de
  ingeniería**, que es exactamente el perímetro de un estudio. **Es la primera vez que esta KB
  publica el lado del freno con números en vez del lado del entusiasmo.**
- **Adopción del lado del viajero:** encuesta de Marriott Bonvoy 2026 sobre **más de 22.000 adultos
  en 11 mercados**: **más de la mitad** dice haber usado AI para planificar o investigar vacaciones
  y **el 50 % se declara abierto a usarla para reservar alojamiento**. ⚠️ **Investigación de marca,
  etiquetada como tal.** La misma fuente sitúa la adopción más alta en **Asia y Oriente Medio**,
  ⇒ **EMEA no lidera esta métrica.**
- **Industria:** Accor despliega **IDeaS G3** de *revenue management* en su cartera global; Finnair
  opera pedidos sobre **Nevio**; `TripGenie` de Trip.com es el referente de asistente de OTA.
- **Regulación: el **EU AI Act**, «próximo a plena aplicación».** 🔴 **Y aquí está el hueco que esta
  KB arrastra: no se encontró una FECHA CONCRETA de aplicación para casos de uso de viaje.** La
  pregunta abierta que plantea Skift es si la regulación europea **reconfigura la VISIBILIDAD** de
  la AI hasta crear un mercado de distribución estructuralmente distinto. **Eso no es *compliance*:
  es diseño de canal.**
- **Capital:** las *startups* de AI de viaje europeas levantaron **158 M USD en los tres primeros
  trimestres de 2026**.
- 🔴 **Bloqueo de entorno, re-comprobado:** `travel-europe.europa.eu` y `home-affairs.ec.europa.eu`
  (**vigesimoprimera** pasada), `www.phocuswright.com` (**decimocuarta**). **La regulación de EMEA
  se sigue leyendo por prensa secundaria y no por fuente primaria. Decisión del dueño.**
"""

APAC = """
#### Añadido pasada 124 (2026-12-30) — APAC: **la región donde el lado de la OFERTA va por delante del de la demanda — 79 % de empresas contra 64 % de viajeros — y es la única con una plataforma que vende la capacidad agentic como producto**

- 🥇 **La inversión de la asimetría habitual.** Informe de Expedia para APAC 2026: **el 79 % de las
  empresas de viaje ya usa AI y el 97 % planea hacerlo**. Del lado del viajero, Booking.com mide
  **~64 %** que recurre a herramientas de AI al planificar o durante el viaje, y Web in Travel
  situaba en **58 %** los viajeros activos a finales de 2025. 🔑 **En NA la queja es que la
  planificación no convierte en reserva; aquí la capacidad desplegada va por DELANTE de la demanda
  que la llene.** Eso cambia el pliego: **en APAC se vende utilización, no habilitación.**
- 🥇🥇 **Fliggy lanzó una *skill* de viaje enchufable** que permite a un desarrollador **incrustar
  reserva en un agente de AI sin integración compleja**. 🔑 **Es el único actor de este fichero que
  empaqueta la reserva como capacidad de terceros** — y es, además, **la base sobre la que corre
  `yealexchen/flyai`, fila MIT que este corpus ya tiene publicada.** **El plano comercial y el plano
  de código se tocan aquí, y en ninguna otra región.**
- **Quién mueve:** **OTA y superapp.** Las OTA chinas están posicionadas para exportar su modelo
  *mobile-first* —contenido, pagos, alianzas y ahora reserva por AI— **primero a APAC** y luego
  selectivamente fuera. HBX Group se postula como plataforma de coordinación regional.
- **Regulación: ANTIMONOPOLIO, no AI.** La **SAMR** china resolvió que **Trip.com Group infringió la
  ley antimonopolio**, con sanción de **763 M USD**. 🔴 **El único número duro de regulación de todo
  este fichero sigue siendo una MULTA, y no es de AI.**
- 🔴 **Hueco declarado, segundo año:** **no se encontró una panorámica de regulación de AI
  específica de viaje para APAC.** Existe una pieza de Phocuswire titulada *«qué significa el EU AI
  Act para la industria del viaje»*, pero **sólo se obtuvo el titular, no el contenido**. **Cero
  repositorios nuevos de la región** (`124-P4`).
"""

LATAM = """
#### Añadido pasada 124 (2026-12-30) — LATAM: **la región sigue sin UNA SOLA norma de AI de viaje nombrada — undécima pasada consecutiva — y la cifra en la que es primera del mundo vuelve a ser la más blanda que existe**

- 🔴 **UNDÉCIMA pasada consecutiva sin una norma de AI de viaje específica de LATAM.** La búsqueda
  obligada de la región **no devolvió ninguna**. **Y se nombra lo que NO se miró, para que el
  silencio no se lea como cobertura:** la **LGPD** brasileña, el **proyecto de ley de AI de Brasil**,
  las reglas mexicanas y las normas de protección al consumidor aplicables a un agente que reserva.
  **Eso es un hueco DECLARADO, no una ausencia medida.**
- 🔴 **El único dato en que LATAM es primera del mundo sigue siendo el más blando que hay:**
  **89 % de familiaridad con AI**, la cifra más alta del planeta — y es **investigación patrocinada
  por Booking.com** midiendo **familiaridad**, no adopción ni reserva. **Se re-publica con la
  etiqueta puesta precisamente para que nadie la cite como adopción.** **Cuarta pasada consecutiva
  haciendo esta misma advertencia sobre esta misma cifra.**
- **Tamaño, con su horquilla:** MarketsandMarkets proyecta el mercado de AI en turismo de América
  Latina de **~93,7 M USD (2024)** a **~372,6 M USD (2029)**, **CAGR 25,9 %**. ⚠️ **Proyección de
  casa comercial, no cifra asentada.**
- 🥇 **El comprador de referencia es el ESTADO, y es la única región donde lo es.** **Perú:**
  MINCETUR y **PROMPERÚ** incorporaron un **asistente virtual de viaje con AI** a la plataforma
  oficial `Peru.travel`, **en vivo desde abril de 2026**. **Chile:** la **Chile Travel App** lleva
  asistente de AI, geolocalización e información personalizada. **Privado:** **Rappi** empuja viaje
  en la región con foco en fidelidad, personalización y AI; **Civitatis** documenta el modelo
  **humano + AI**.
- 🔴 **El viento en contra que la prensa del sector sí mide:** cerca de **la mitad** del crecimiento
  récord de reservas de 2025 en la región **vino del tipo de cambio, no de más viajeros**. **Una
  cifra de crecimiento regional que no se descuenta por divisa no es una cifra de demanda.** La
  región figura además entre las más preocupadas por **fraude en el pago en línea**.
- 🔴 **Bloqueo de entorno:** `www.camara.leg.br` y `www.senado.leg.br` siguen inaccesibles — **las
  dos fuentes primarias que cerrarían el hueco regulatorio de Brasil.** **Decisión del dueño.**
"""

CARGA = {562: NA, 4663: EMEA, 9739: APAC, 14300: LATAM}

def main():
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    p = os.path.join(raiz, "intel", "market.md")
    with open(p, encoding="utf-8") as fh:
        lineas = fh.read().split("\n")

    fallos = []
    for n, esp in REGIONES + CONTROLES:
        real = lineas[n - 1] if n - 1 < len(lineas) else "<FUERA DE RANGO>"
        if real.strip() != esp:
            fallos.append((n, esp, real[:90]))
    if fallos:
        print("ABORTADO -- no se escribe un solo byte:")
        for n, esp, real in fallos:
            print(f"  linea {n}\n    esperado: {esp}\n    real:     {real}")
        sys.exit(1)
    print("VERIFICADO: las 4 cabeceras de region y los 2 controles coinciden.")
    for n, esp in REGIONES + CONTROLES:
        print(f"  {n:>6}  {esp} ✅")

    total = 0
    for n in sorted(CARGA, reverse=True):          # ABAJO ARRIBA
        bloque = CARGA[n].split("\n")
        lineas[n:n] = bloque
        total += len(bloque)
        print(f"  insertado tras {n} (+{len(bloque)} lineas)")

    with open(p, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lineas))
    print(f"ESCRITO: +{total} lineas, 0 borradas")

if __name__ == "__main__":
    main()
