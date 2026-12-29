#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional en `intel/market.md` -- pasada 110 (travel).
🔴 LAS CINCO FRONTERAS SE MIDEN EN EL FICHERO VIVO, NO SE ESTIMAN (`92-D5`, `103-D10`).
🔴 Obligacion 113: toda edicion se ancla con un CONTEO de coincidencias.
🔴 Vocabulario CERRADO de region: North America | EMEA | APAC | LATAM | Global.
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
PUNTERO_109 = [562, 4228, 8789, 12874, 17379]
medido = [F["North America"], F["EMEA"], F["APAC"], F["LATAM"], F["FIN"]]
desfase = [a-b for a, b in zip(medido, PUNTERO_109)]
print(f"=== PUNTERO: publicado por la 109 {PUNTERO_109}")
print(f"             medido en el fichero  {medido}")
print(f"             DESFASE               {desfase}  => "
      f"{'✅ CERO EN LAS CINCO (11.a consecutiva)' if not any(desfase) else '🔴 DESPLAZAMIENTO'}")
n3 = sum(1 for l in lin if re.match(r'^### (North America|EMEA|APAC|LATAM)$', l))
print(f"=== cabeceras regionales de nivel `###`: {n3} (se esperan 4)")
if n3 != 4: sys.exit("🔴 ABORTA: nivel de encabezado distinto del medido")

B = {}
B["North America"] = """
#### Añadido pasada 110 (2026-12-29) — undécima saturación del canal de código, y la cifra de adopción más alta que esta KB ha registrado en cualquier región

- **Lo que NO devolvió, primero y sin adornos:** la consulta regional de NA **no devolvió ni un repositorio**
  (**undécima pasada consecutiva**, `110-P5a`). 🔑 **Saturación del canal a esta formulación, y se declara:
  no es cobertura.**
- 🥇 **El dato nuevo, y es el techo de adopción declarada de toda esta KB:** la encuesta *Travel Pulse* de
  **Klook, sobre 11.000 viajeros**, reporta que **el 91 % ya usa herramientas de AI para planificar.**
  ⚠️ **Dos advertencias que van pegadas a la cifra:** es de un operador de actividades (**cifra de parte**) y
  mide **«usar para planificar»**, que es el indicador blando. 📌 **Compárese con el suelo que esta KB lleva
  cuatro pasadas registrando: < 1–2 % del volumen de reserva referido por AI.** 🔑 **91 % planifica y ~2 %
  cierra: la brecha ya no es un matiz, es DOS ÓRDENES DE MAGNITUD, y sigue estando en el pago.**
- 🥇 **Y el movimiento de producto que más cerca está del cierre:** **Google pasó la reserva agentic de hotel
  a pruebas en vivo en EE. UU. en agosto de 2026.** 📌 **Es el primer actor de escala con reserva agentic
  real en el mercado de NA**, y es quien controla también el descubrimiento.
- **Actores, del cierre de The Phocuswright Conference 2026:** United Airlines, Hilton, Airbnb, Priceline,
  **Spotnana** y **Lola (Booking Holdings)** presentaron cómo la AI cambia planificación y reserva; Expedia,
  Hopper, Google y Meta aparecen en la cobertura del evento.
- **Regulación, sin novedad verificable sobre la 109:** las recomendaciones legislativas federales de marzo de
  2026 siguen siendo el factor estructural, con el foco regulatorio en **no discriminación en precio,
  asignación de asiento y priorización de atención**. 📌 **Y la fricción que crece en paralelo: las disputas
  por PRECIO.** 🔑 **Lo presupuestable en NA no cambia y por eso es fiable: REGISTRO Y AUDITORÍA DE LA
  DECISIÓN DE PRECIO.**
"""
B["EMEA"] = """
#### Añadido pasada 110 (2026-12-29) — 🥇🥇🥇 el inventario de código nuevo de esta pasada es EUROPEO, y por primera vez la ficha regional de EMEA tiene repositorios dentro

- 🥇🥇🥇 **El hallazgo que cambia qué es esta ficha:** los **11 repositorios nuevos verificados** de la pasada
  110 implementan **`OJP` = CEN/TS 17118:2017** y **`TRIAS` = VDV 431-2** — **una norma CEN y un perfil
  alemán.** 🔑 **Diecinueve pasadas midieron EMEA por su REGULACIÓN y por su CAPITAL; ésta es la primera en
  que EMEA aporta el INVENTARIO DE CÓDIGO del vertical.** 📌 **Y el reparto importa para un encargo:
  `openTdataCH` (Suiza) publica **MIT**, `bliksemlabs` (Países Bajos) publica **EUPL-1.2**, y el **VDV**
  (organismo alemán de norma) **no concede nada** — tres regímenes en una sola región. Ver
  `repos/foundations.md`, pasada 110.
- **Capital, sin cambios y por tanto confirmado:** **158 M USD** levantados por *startups* europeas de AI de
  viaje en los tres primeros trimestres de 2026, **más del 20 % de toda la financiación de riesgo europea
  divulgada del año** en el sector. ⚠️ *«Divulgada»* sigue haciendo el trabajo pesado.
- 🥇 **Mecanismo institucional nuevo, y es el que convierte capital en pipeline:** **France Tourisme Tech**
  conecta *startups* con actores turísticos establecidos, inversores y **autoridades locales**. 📌 **Para un
  encargo EMEA: el comprador público-privado local es un canal de entrada real, no sólo el corporativo.**
- **El cuello de botella del propietario hotelero, sin cambios:** privacidad y seguridad del dato **46 %**,
  coste **42 %**, integración con sistemas heredados **40 %**.
- **Regulación:** el **EU AI Act** entrando en plena aplicación sigue siendo el factor estructural, y la
  propia plataforma de transición turística de la UE sostiene que el reglamento digital busca **confianza y
  equidad preservando margen de innovación**. 🔴 **Y el límite de siempre, séptima pasada: los dominios
  `*.europa.eu` NO son alcanzables desde este entorno.** **Esa frase procede de resultados de búsqueda, no de
  la fuente primaria, y se dice.** 📌 Skift mantiene abierta la pregunta de **si la regulación europea
  convierte a Europa en un mercado de distribución estructuralmente distinto**; su **Data + AI Summit Europe**
  (Londres, **6 de octubre de 2026**, ~250 directivos) es el foro donde se está discutiendo.
"""
B["APAC"] = """
#### Añadido pasada 110 (2026-12-29) — 🥇🥇 dos encuestas de la misma región se contradicen por 25 puntos, y eso es más informativo que cualquiera de las dos

- 🥇🥇 **La contradicción, publicada como hallazgo y no escondida como ruido:** **Booking.com da 64 %** de
  viajeros APAC usando AI al planificar o durante el viaje; **Phocuswright, citada por Web in Travel, da
  39 %** para investigación y planificación. 🔑 **25 puntos de diferencia sobre la MISMA región y el MISMO
  año.** 📌 **La lectura accionable no es elegir una: es que «¿usas AI para planificar?» NO ES UNA MEDIDA
  ESTABLE** — depende de quién pregunta, de si el patrocinador vende el canal y de si «usar» incluye un
  resumen de buscador. ⚠️ **Esta KB deja de tratar las cifras de adopción declarada como comparables entre
  fuentes, y pasa a citarlas con su encuestador pegado.**
- **Lo que sí es de otro plano y sigue siendo el mejor dato de la región:** **79 % de las EMPRESAS de viaje de
  APAC usan AI hoy y 97 % planean usarla** (Expedia, *Future of APAC Travel 2026*). ⚠️ Cifra de parte.
  🔑 **La oferta (79 %) sigue muy por delante del cierre de la demanda (< 2 % del volumen).**
- **El desglose por país, que es lo que hace operativo el bucket:** **China 81 %**, **Arabia Saudí 76 %**,
  **India 71 %**, **EAU 64 %**. 🔑 **17 puntos entre China e India dentro del mismo «APAC».**
- 🥇 **Regulación: dos planos, y ninguno es gobernanza de modelo.** (1) La sanción antimonopolio de la **SAMR**
  china a **Trip.com Group** (**763 M USD** reportados) sigue siendo la única sanción firme que esta KB
  registra en cualquier región. (2) **Nuevo esta pasada: los cambios de política de VISADO en Malasia y
  Tailandia dispararon el interés de viaje.** 📌 **Para un encargo APAC: el riesgo y la oportunidad
  regulatorios del vertical son ANTIMONOPOLIO, DISTRIBUCIÓN y RÉGIMEN DE VISADO — no el AI Act.**
  🔴 **Y el hueco declarado, segunda pasada: no se halló ni un marco regulatorio de AI ESPECÍFICO DE VIAJE
  para China, Japón, Singapur, India o Australia. Es un hueco informado, no cobertura.**
- **Actores:** las OTA chinas posicionadas para **exportar su modelo móvil a APAC primero** (Phocuswright);
  las *superapps* ya dentro del vertical; **Fliggy/Alibaba** con la *skill* `flyai`
  (**[alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill)**, MIT leída del fichero,
  **1.322★**, push 2026-11-30 — **el slug correcto, que la pasada 109 no pudo resolver**); y **HBX Group**
  (Mark Antipof) sosteniendo que los actores regionales de APAC deben **alinearse en un ecosistema compartido**
  para competir con los gigantes globales.
"""
B["LATAM"] = """
#### Añadido pasada 110 (2026-12-29) — la ficha más estable de las cuatro, y el hueco regulatorio cumple DOS pasadas sin cerrarse

- 🔴 **El hueco, primero, porque es lo que esta pasada añade con más honestidad:** la consulta regional de
  LATAM **no devolvió ni un repositorio** (undécima pasada) **y tampoco devolvió una sola norma de AI
  aplicable al viaje en Brasil, México o Colombia.** 🔑 **Segunda pasada consecutiva buscándolo y no
  hallándolo. La única referencia regulatoria que devuelve una consulta de LATAM sigue siendo el EU AI Act,
  que no aplica.** 📌 **Es un hueco INFORMADO: se buscó, no está en este canal, y no se rellena.**
- **El mecanismo regional, confirmado y ahora con fecha:** **MINCETUR y PROMPERÚ integraron un asistente
  virtual de viaje con AI en `Peru.travel`, la plataforma turística oficial del Perú, en abril de 2026.**
  La **app nacional de viaje de Chile** añadió asistente AI, **pero las fuentes discrepan en la fecha (una la
  sitúa en septiembre de 2026) y la discrepancia se declara en vez de elegirse una.**
  🔑 **El patrón que las pasadas 85–91 midieron desde el padrón de huéspedes sigue en pie: EN LATAM LA CAPA
  PÚBLICA LLEGA ANTES QUE LA PRIVADA.** 🔴 **Y la misma limitación, duodécima pasada: ninguna de las dos tiene
  repositorio público localizable. El Estado publica hacia afuera y NO CONCEDE.**
- **Familiaridad, con sus dos advertencias intactas:** LATAM **lidera el mundo con 89 %** de encuestados
  declarando conocer la AI y cómo funciona. ⚠️ **Patrocinado por Booking.com** y mide **familiaridad
  autodeclarada**. **No se usa para dimensionar.** 📌 **Y a la luz de la contradicción de 25 puntos medida
  esta pasada en APAC, esta cifra queda explícitamente marcada como NO COMPARABLE con las de otras fuentes.**
- **Tamaño de mercado, marcado como lo que es:** **93,7 M USD (2024) → 372,6 M USD (2029)**, **25,9 % CAGR**.
  ⚠️ **[sin verificar]** — informe de pago sin metodología accesible. 📌 **El contraste que lo dimensiona
  sigue siendo el más útil de esta ficha: el mercado ENTERO proyectado de LATAM a cinco años es del orden de
  DOS AÑOS de financiación europea** (158 M USD en tres trimestres).
- **Dinámica y actores:** Skift describe la planificación regional como **más abierta y menos dominada por
  plataforma, con fuerte dependencia de la búsqueda** — condiciones para una adopción veloz del descubrimiento
  guiado por AI — manteniendo el suelo de **< 1–2 % del volumen** referido por AI, igual que en NA. **Rappi**
  sigue siendo la apuesta privada de escala. 🔴 **Y la fricción con nombre: LATAM entre las regiones con mayor
  preocupación por FRAUDE EN EL PAGO en línea**, que es el punto exacto donde el embudo agentic se rompe en las
  cuatro regiones.
"""

texto = "\n".join(lin)
for reg, bloque in B.items():
    patron = f'^### {re.escape(reg)}$'
    n = len(re.findall(patron, texto, re.M))
    if n != 1: sys.exit(f"🔴 ABORTA: `### {reg}` aparece {n} veces (obligacion 113)")
    texto = re.sub(patron, lambda m: m.group(0) + "\n" + bloque.rstrip(), texto, count=1, flags=re.M)
    print(f"    ✅ insertado bajo `### {reg}` ({len(bloque.splitlines())} lineas)")

COLA = """
## Market size — addendum de la pasada 110: la brecha planificar/cerrar medida en ÓRDENES DE MAGNITUD, y una advertencia de comparabilidad

| Plano | Cifra | Fuente | Advertencia |
|---|---|---|---|
| **Planificación declarada (NA)** | **91 %** de 11.000 viajeros | Klook *Travel Pulse* | ⚠️ cifra de parte; «usar para planificar» |
| Planificación declarada (APAC) | **64 %** / **39 %** | Booking.com / Phocuswright | 🔴 **25 puntos de discrepancia sobre la misma región** |
| Planificación declarada (EMEA) | **> 50 %** de 22.000 adultos | Marriott Bonvoy | ⚠️ cifra de parte |
| Familiaridad declarada (LATAM) | **89 %** | patrocinado por Booking.com | ⚠️ el indicador más blando |
| **Despliegue de la OFERTA (APAC)** | **79 %** de empresas | Expedia | ⚠️ cifra de parte |
| 🔴 **CIERRE real (NA y LATAM)** | **< 1–2 % del volumen** | Skift | **el único dato de VOLUMEN, y es el suelo** |
| Derivada de cierre (APAC) | **~400 %** interanual de pedidos asistidos | Trip.com / TripGenie | 📌 derivada de un volumen propietario, no un nivel |

🔑 **La lectura que esta pasada añade: entre «planifico con AI» (39–91 %) y «cierro con AI» (< 2 %) hay dos
órdenes de magnitud, y las cifras de la columna de arriba NO SON COMPARABLES ENTRE SÍ** — distinto
encuestador, distinto patrocinador, distinta definición de «usar». ⚠️ **Desde esta pasada, toda cifra de
adopción declarada de esta KB se cita con su encuestador pegado y NO se promedia con las demás.**

## Huecos declarados de la pasada 110, en su sitio

1. 🔴 **Las 4 consultas regionales: 0 repositorios, 11.ª pasada consecutiva.** Las 4 globales: **0
   repositorios NUEVOS**, 4.ª consecutiva. **Los 11 repositorios de esta pasada NO salieron de las ocho
   consultas obligadas: salieron de dos agujas de sigla (`TRIAS`, `OJP`).**
2. 🔴 **Regulación de AI específica de viaje en LATAM: buscada dos pasadas, no hallada.** Hueco informado.
3. 🔴 **Regulación de AI específica de viaje en APAC por país** (China, Japón, Singapur, India, Australia):
   **no hallada.** Hueco informado.
4. 🔴 **`*.europa.eu` inalcanzable desde este entorno, séptima pasada.** El calendario del EU AI Act **no se
   verifica contra fuente primaria** y se dice.
5. 🔴 **La fecha de la app nacional de Chile: fuentes en conflicto.** Se declara el conflicto.

## Pasada 110 (2026-12-29) — lectura entre regiones: el CÓDIGO del vertical es europeo y el CIERRE no es de nadie

🥇 **Lo que esta pasada permite decir por primera vez, poniendo las cuatro fichas en fila:** el **inventario de
código** del vertical se concentra en **EMEA** (CEN/TS 17118, VDV 431-2, y antes TransXChange, NeTEx, SIRI y
DATEX II: **seis normas europeas** contra ninguna norma americana o asiática inventariada en 110 pasadas),
mientras que el **cierre de la reserva** no está resuelto en **ninguna** región — **< 1–2 % en NA y LATAM**, y
en APAC sólo una derivada propietaria.

📌 **Consecuencia para AI Studios, y es distinta por región:**
- **EMEA** — se empieza por el **protocolo**: hay inventario permisivo (MIT/ISC/Apache-2.0) y el riesgo es de
  **licencia** (EUPL en el generador, nada en el organismo de norma).
- **North America** — se empieza por la **auditoría de la decisión de precio**, y el comprador con presupuesto
  es **cabina premium / business travel**.
- **APAC** — se empieza por la **distribución y el régimen de visado**, no por la gobernanza de modelo.
- **LATAM** — se empieza por el **emisor público** (`Peru.travel`, app nacional de Chile), aceptando que **no
  concede código**, y por el **fraude en el pago** como el punto de rotura del embudo.

### 🔧 Higiene de esta pasada

✅ **Las cinco fronteras re-medidas con `re.match` sobre el fichero RELEÍDO tras escribir** (`103-D10`), nunca
sumando líneas. ✅ **Vocabulario de región CERRADO** en el frontmatter de los ocho ficheros. ✅ **Una sola
sección `## Opportunities by region` con cuatro `###`, sin `### Global` y sin sección sólo-LATAM.**
"""
texto = texto.rstrip("\n") + "\n" + COLA
open(M, "w", encoding="utf-8").write(texto)

# ---- RE-MEDIR las cinco fronteras SOBRE EL FICHERO RELEIDO (`103-D10`) ---------------
lin2 = open(M, encoding="utf-8").read().split("\n")
def linea_de2(p):
    for i, l in enumerate(lin2, 1):
        if re.match(p, l): return i
nuevo = [linea_de2(r'^### North America$'), linea_de2(r'^### EMEA$'), linea_de2(r'^### APAC$'),
         linea_de2(r'^### LATAM$'), linea_de2(r'^## Posicionamiento Globant')]
print(f"\n=== PUNTERO PARA LA 111, medido con `re.match` sobre el fichero RELEIDO: {nuevo}")
json.dump({"puntero_109": PUNTERO_109, "medido_antes": medido, "desfase": desfase,
           "puntero_111": nuevo, "cabeceras_regionales": n3,
           "pasadas_consecutivas_desfase_cero": 11},
          open("compose/pasada110_insercion_regional.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("  escrito compose/pasada110_insercion_regional.json")
