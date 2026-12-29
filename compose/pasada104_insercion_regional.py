#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional en `intel/market.md` -- pasada 104 (travel).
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
PUNTERO_103 = [562, 4104, 8506, 12451, 16783]
medido = [F["North America"], F["EMEA"], F["APAC"], F["LATAM"], F["FIN"]]
desfase = [a-b for a, b in zip(medido, PUNTERO_103)]
print(f"=== PUNTERO: publicado {PUNTERO_103}\n          medido    {medido}\n          DESFASE   {desfase}"
      f"  => {'✅ CERO EN LAS CINCO (5.ª consecutiva)' if not any(desfase) else '🔴 DESPLAZAMIENTO'}")
# conteo de cabeceras `###` regionales (obligacion 113 / `103-D9`)
n3 = sum(1 for l in lin if re.match(r'^### (North America|EMEA|APAC|LATAM)$', l))
print(f"=== cabeceras regionales de nivel `###`: {n3} (se esperan 4)")
if n3 != 4: sys.exit("🔴 ABORTA: nivel de encabezado distinto del medido")

BLOQ = {}
BLOQ["North America"] = """
#### Añadido pasada 104 (2026-12-29) — la brecha entre USAR y RESERVAR, con las dos cifras al lado

- **Uso**: Deloitte sitúa en **cerca de una cuarta parte** los viajeros que usan IA generativa para planificar,
  con un uso **triplicado entre 2023 y 2025** y encabezado por *millennials* ([Deloitte 2026 travel outlook](https://www.deloitte.com/us/en/insights/industry/transportation/travel-hospitality-industry-outlook.html)).
- 🔴 **Reserva**: Skift sitúa las reservas referidas por IA **por debajo del 1–2 % del volumen** en los mayores
  actores ([Skift](https://skift.com/2026/02/12/the-ai-use-cases-travel-companies-are-actually-scaling-in-2026/)).
  🔑 **Es la misma brecha que la tendencia 1 de esta KB nombró hace trece pasadas, y sigue abierta: el agente
  planifica y el humano paga.**
- ⚠️ **Pronóstico, NO medición**: en The Phocuswright Conference 2026 se afirmó que los agentes podrían reservar
  **entre el 15 % y el 50 %** de los billetes aéreos en dos años ([Hospitality Net](https://www.hospitalitynet.org/news/4135583/ai-agents-and-the-battle-for-the-traveler-dominate-day-1-of-the-phocuswright-conference-2026.html)).
  **Un rango de 15 a 50 no es una previsión, es una declaración de no saber**, y así se registra.
- **Movimiento de plataforma**: Google llevó la **reserva hotelera agéntica a prueba en vivo en EE. UU. en
  agosto de 2026**.
- **Regulación**: la Casa Blanca publicó **recomendaciones legislativas para un marco federal de IA en marzo de
  2026**; el foco declarado del escrutinio es **la no discriminación en precio, asignación de asiento y
  prioridad de atención** ([AltexSoft](https://www.altexsoft.com/travel-industry-news/trump-ai-push-may-ease-travel-tech-rules-price-fights-grow/)). **Fuente secundaria.**
- 📌 **Medido por esta pasada, no citado**: el estrato nuevo de **agent skills** de viaje se escribe
  mayoritariamente contra **Claude Code, Codex y OpenClaw** —ecosistema de herramienta, no de OTA—. **La
  distribución del viaje por agente se está construyendo en el repositorio del DESARROLLADOR, no en el del
  proveedor de viaje**, y esta KB puede nombrar 14 piezas de esa capa por primera vez.
"""
BLOQ["EMEA"] = """
#### Añadido pasada 104 (2026-12-29) — 🥇🥇 **la hipótesis institucional de la 103 es FALSA, y su MECANISMO es cierto**

La 103 dejó el hueco mejor planteado de su pasada: **EMEA sale 0 en inglés, 0 en castellano y 0 en CJK**, y
propuso que *«el inventario de EMEA es INSTITUCIONAL y no está en GitHub»*. **Se midió, y la hipótesis se parte
en dos mitades con veredictos opuestos.**

| mitad sellada | bar | medido | veredicto |
|---|---|---|---|
| `104-P3a` proporción de *owners* institucionales entre los **85** repos de EMEA que esta KB publica | ≥ 0,50 | **V1 12/85 = 0,1412 · V2 19/85 = 0,2235** | 🔴 **REFUTADA por las dos variantes** |
| `104-P3b` **mediana de estrellas** de ese subconjunto institucional | < 100 | **17,0** (n = 12 resueltos) | ✅ **ACIERTO** |

🔑 **El inventario de EMEA NO es mayoritariamente institucional —es privado y disperso— pero el MECANISMO que
lo vuelve invisible sí es el que la 103 describió, y no depende de quién sea el dueño:** las cuatro consultas
obligadas regionales ordenan **`sort=stars&order=desc` y leen 30 por página**. **Un inventario cuya mediana es
17★ no aparece en la primera página de nada.** No es que el canal no llegue: **llega ORDENADO POR LO QUE ESE
INVENTARIO NO TIENE.** ⇒ `Patrón 151`.
🥇 **Y la segunda vía, que esta pasada abrió sin buscarla: EMEA sí aparece — en el estrato de DATOS.** El
barrido de corpus trajo `qandos-git/AFRD-arabic-fake-reviews-dataset` (primer patrón-oro de reseña falsa en
**árabe**, 🔴 **sin concesión**) y `Small-Voyage/turkey-travel-places` (**CC-BY-4.0**). **Tres idiomas de
búsqueda de CÓDIGO dieron 0; una consulta de DATO dio inventario de EMEA a la primera.**

- **Adopción**: el *Ticket to Travel Report* 2026 de Marriott Bonvoy, sobre **más de 22.000 adultos en 11
  mercados**, sitúa en **más de la mitad** los viajeros de EMEA que ya han usado IA para planificar o
  investigar, y en **50 %** los abiertos a reservar alojamiento con ella ([Travel Agent Central](https://www.travelagentcentral.com/data-trends/marriott-bonvoy-2026-report-ai-trip-planning-lux-scaping-and-passion-pursuits-define)).
- **Freno declarado por el lado de la oferta**: entre hoteleros, **privacidad y seguridad del dato 46 %, coste
  42 %, integración con sistemas heredados 40 %**. 🔑 **Los tres frenos son de INGENIERÍA, no de modelo.**
- **Inversión**: las *startups* de IA de viaje europeas levantaron **158 M$ en los tres primeros trimestres de
  2026**, **más del 20 % de la financiación de riesgo europea declarada** del año ([Skift](https://skift.com/2026/09/29/travel-ai-in-europe-across-borders/)).
- **Regulación**: el **AI Act** entra en aplicación plena; el marco se lee como **restricción de despliegue**, no
  como prohibición. 🔴 **OCTAVA pasada con los dominios oficiales de la UE inalcanzables desde este entorno**
  (`travel-europe.europa.eu`, `home-affairs.ec.europa.eu`): **todo lo de EES/ETIAS y AI Act aquí es de fuente
  secundaria, y se dice en cada pasada.**
- **Operadores**: **Finnair**, primera aerolínea del mundo en crear un *Native Order* sobre **Nevio**; **Accor**
  despliega el **G3 RMS de IDeaS** en su cartera global.
"""
BLOQ["APAC"] = """
#### Añadido pasada 104 (2026-12-29) — el inventario que la 103 destapó ya tiene CAPA DE PRODUCTO, y se puede nombrar

- **Adopción, por los dos lados del mercado**: Booking.com sitúa en **64 %** los viajeros de APAC que usan IA al
  planificar o durante el viaje ([Skift](https://skift.com/2026/04/27/64-of-apac-travelers-use-ai-to-plan-trips-booking-com-laura-houldsworth-on-what-that-means/));
  el informe *Future of APAC Travel* 2026 de Expedia sitúa en **79 %** las empresas de viaje de la región que
  **ya** usan IA y en **97 %** las que planean hacerlo ([Expedia Group](https://partner.expediagroup.com/en-us/resources/research-insights/mapping-future-of-apac-travel)).
  🔑 **Es la única región donde la cifra de la OFERTA supera a la de la DEMANDA**, y eso invierte el cuello de
  botella que el resto de la KB describe.
- **Por mercado** (del mismo informe de Marriott citado en EMEA, que cubre estos mercados): **China 81 %,
  Arabia Saudí 76 %, India 71 %, EAU 64 %**. ⚠️ **Comparación DIRECCIONAL, no métrica**: muestras distintas.
- **Plataforma**: **Fliggy (飞猪) publicó una *skill* de viaje `flyai` para agentes**, que permite incrustar
  reserva en un agente sin integración compleja ([Phocuswright](https://www.phocuswright.com/Travel-Research/Market-Overview-Sizing/Chinese-OTAs-Deploy-AI-for-Big-Global-Push)).
  🥇 **Esta pasada LEE esa capa en código**: de las 14 filas nuevas de `agents/top.md`, siete integran servicio
  regional —**Amap (高德), 12306, Xiaohongshu, Meituan, Ctrip (携程), Fliggy**—. **La 103 midió que el inventario
  existía; la 104 puede decir CONTRA QUÉ SERVICIOS se enchufa.**
- **Trip.com**: volumen de pedidos asistidos por IA **≈ +400 % interanual** (marzo de 2026).
- **Corpus**: `robotumbel/IndoHotelABSA`, **primer *benchmark* ABSA hotelero a gran escala en indonesio**, MIT
  leído del fichero. **APAC es también la región mejor servida del estrato de DATOS.**
- 🔴 **Regulación de IA de viajes a escala APAC: sin cobertura en el canal, CUARTA pasada.** Lo único duro
  sigue siendo la sanción antimonopolio de la SAMR a Trip.com, **que no es regulación de IA**. **Hueco
  declarado, no ausencia** (obligación 82), **y medido en inglés y en chino** (obligación 127).
"""
BLOQ["LATAM"] = """
#### Añadido pasada 104 (2026-12-29) — 🥇🥇 **el hueco regulatorio de CINCO pasadas se abre: Brasil tiene expediente, número y fecha — y NO es ley**

🔑 **Las cinco pasadas anteriores escribieron *«regulación de IA aplicada a viajes en LATAM: no existe o no es
alcanzable»*. La 103 nombró el instrumento que faltaba —buscar en fuente primaria el proyecto de ley de IA de
Brasil— y esta pasada lo corrió.**

- **Brasil, `PL 2338/2023` (Marco Legal da IA)**: **aprobado por el Senado en diciembre de 2024** y **pendiente
  en la Cámara de Diputados**. La Cámara **aprobó la URGENCIA el 16/12/2026 por 298 votos contra 154 y 2
  abstenciones**, lo que permite llevarlo directo al pleno; el relator **Aguinaldo Ribeiro** presentó un
  **parecer preliminar el 16 de diciembre**. 🔴 **Las fuentes NO coinciden sobre si la votación final llegó a
  producirse**: unas la daban programada para el **21 de diciembre**, otra lo situaba **aún pendiente de pleno
  el 22 de diciembre de 2026**. **Si la Cámara altera el texto, vuelve al Senado antes de sanción presidencial.**
  ⇒ **A 29 de diciembre de 2026, `PL 2338/2023` NO ES LEY.**
- 🔴 **LÍMITE DE LA FUENTE, DECLARADO:** **todo lo anterior es de fuente SECUNDARIA** (blogs jurídicos y de
  cumplimiento brasileños). **La ficha oficial de la Cámara no se leyó en esta pasada**, y mientras no se lea,
  la fecha de la votación final **queda como contradicción registrada, no como dato**. **El hueco pasa de
  "no alcanzable" a "alcanzable y PARCIALMENTE leído", que no es lo mismo que cerrado.**
- 🔴 **México y Perú: la consulta no devolvió NADA sobre ley de IA.** **Sexta pasada.** **Hueco declarado, y
  ahora con el idioma del canal escrito** (obligación 127): **medido en CASTELLANO y en portugués**, que es el
  idioma correcto para esta región — **de modo que esta vez la ausencia no se explica por el idioma.**
- **Sector público, que es donde LATAM va por delante**: **Perú integró un asistente de viaje con IA en la
  plataforma oficial `Peru.travel`, lanzado en abril de 2026**; **Chile** incorporó un asistente de IA en su app
  nacional de viaje (una fuente la fecha en septiembre de 2026, **con conflicto de fechas entre fuentes**).
  🔑 **Es el único plano donde LATAM lidera: el ESTADO como desplegador de IA de viaje, no la OTA.**
- **Tamaño**: el mercado de IA en turismo de América Latina pasaría de **≈ 93,7 M$ (2024)** a **372,6 M$ (2029)**,
  **TCAC 25,9 %** ([MarketsandMarkets](https://www.marketsandmarkets.com/Market-Reports/geography/ai-in-tourism-market/Latin-America)).
  ⚠️ **[estimación de nicho de un proveedor de informes]**, no dato verificado.
- **Familiaridad**: un estudio patrocinado por Booking.com sitúa a LATAM **primera del mundo en familiaridad
  con la IA, 89 %** ⚠️ **[encuesta de proveedor]**. 🔑 **Contrasta con el 1–2 % de reserva: familiaridad alta,
  conversión nula. La brecha de esta KB es más ancha en LATAM que en ninguna otra región.**
- 📌 **Medido, no citado:** el re-corrido del barrido es/pt (nominación 1b) devolvió **24 repositorios de viaje
  nuevos**, pero **23 de 24 tienen 1–4 estrellas y son trabajo de clase**. **El único con forma de producto
  —`cgarza880615/erp-agencia-viajes`, ERP/CRM de agencia con asistente IA— es PolyForm NONCOMMERCIAL y no se
  puede usar en trabajo de cliente.** 🔴 **Esa es la textura real del inventario abierto de LATAM, y conviene
  escribirla sin adornos: hay volumen y no hay base reutilizable.**
"""
t = open(M, encoding="utf-8").read()
orden = ["North America", "EMEA", "APAC", "LATAM"]
sig = {"North America": "### EMEA", "EMEA": "### APAC", "APAC": "### LATAM",
       "LATAM": "## Posicionamiento Globant"}
for reg in orden:
    ancla = "\n" + sig[reg]
    n = t.count(ancla)
    print(f"  {reg}: ancla «{sig[reg]}» -> {n} coincidencia(s) (se espera 1)")
    if n != 1: sys.exit(f"🔴 ABORTA: {n} coincidencias para {reg} (obligacion 113)")
    t = t.replace(ancla, BLOQ[reg] + ancla, 1)
open(M, "w", encoding="utf-8").write(t)
# re-medicion DESPUES de escribir, para el puntero de la 105 (NUNCA estimado: `103-D10`)
lin2 = open(M, encoding="utf-8").read().split("\n")
def l2(p):
    for i, l in enumerate(lin2, 1):
        if re.match(p, l): return i
nuevo = [l2(r'^### North America'), l2(r'^### EMEA'), l2(r'^### APAC'), l2(r'^### LATAM'),
         l2(r'^## Posicionamiento Globant')]
print(f"\n=== PUNTERO PARA LA 105, MEDIDO EN EL FICHERO VIVO DESPUES DE ESCRIBIR: {' · '.join(map(str,nuevo))}")
json.dump({"puntero_103": PUNTERO_103, "medido_antes": medido, "desfase": desfase,
           "puntero_para_la_105_MEDIDO": nuevo},
          open("compose/pasada104_insercion_regional.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
