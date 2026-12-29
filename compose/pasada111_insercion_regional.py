#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion REGIONAL de la pasada 111 en `intel/market.md`. CERO RED.

Convencion MEDIDA en travel: UNA sola seccion `## Opportunities by region` con CUATRO `###`
(North America, EMEA, APAC, LATAM), SIN `### Global` y SIN seccion solo-LATAM. Cada pasada
PREPENDE un bloque `#### Añadido pasada NN (fecha) — titular` justo DESPUES de la cabecera
`### Region`, de modo que lo ultimo quede arriba dentro de cada region.

🔴 `103-D10`: las fronteras se miden con `re.match` sobre el fichero RELEIDO tras escribir,
   NUNCA sumando lineas.
🔴 `92-D5`: el puntero heredado NO se usa para estimar: se usa para COMPROBAR el desfase.
"""
import json, re

RUTA = "intel/market.md"
FECHA = "2026-12-29"
N = 111

BLOQUES = {
"North America": r"""#### Añadido pasada 111 (2026-12-29) — el estrato de código que SÍ es norteamericano, y es el documento de frontera

🥇 **Lo que esta pasada añade y es nuevo para la ficha de NA:** la 110 cerró diciendo que *«el código del
vertical es europeo»* (seis normas europeas, ninguna americana). **Esta pasada encuentra el estrato que
contradice parcialmente esa lectura, y no es de transporte: es de DOCUMENTO.** La **ICAO 9303 / MRZ** es norma
de la OACI —organismo con sede en **Montreal**— y alrededor de ella hay **27 repositorios de dominio, 22
nuevos para esta KB, 14 de ellos MIT o Apache-2.0** (`repos/foundations.md`, pasada 111).
📌 **Matiz honesto:** los repositorios en sí son de autoría dispersa (Polonia, Brasil, España, India); **lo
norteamericano es la NORMA, no el código.** Se escribe así y no «NA tiene inventario».

**Adopción medida este trimestre, con su encuestador pegado (⚠️ obligación de la 110):**
- **~25 %** de viajeros declara usar gen-AI para planificar, y su uso **se triplicó de 2023 a 2025**
  (Deloitte, *2026 travel industry outlook*) — ⚠️ encuesta de consultora.
- 🔴 **El cierre sigue siendo el suelo: < 1–2 % del volumen** en los mayores actores (Skift), **y Skift dice
  expresamente que no se ha publicado un porcentaje fiable**, así que toda cifra superior que circule es
  estimación. **Es el único dato de VOLUMEN y lleva cuatro pasadas sin moverse.**
- ⚠️ **Proyección, no medida:** en The Phocuswright Conference 2026 se afirmó que los agentes podrían reservar
  **15–50 % de los billetes de avión en dos años**. **Se registra como proyección de parte y no se promedia.**
- **Google pasó la reserva hotelera agentic a prueba en vivo en EE.UU. en agosto de 2026.**

**Regulación:** el movimiento federal es hacia **un marco único**: la Casa Blanca publicó en **marzo de 2026**
recomendaciones legislativas para un marco nacional de AI, cuyo efecto esperado es **facilitar el despliegue**
al sustituir el mosaico estatal. 🔴 **Hueco declarado:** no se halló regulación de AI *específica de viaje* en
EE.UU. o Canadá; lo que sí aparece es **presión sobre la fijación de precios** (altexsoft), que es la palanca
regulatoria real sobre un agente que cotiza.

📌 **Consecuencia para AI Studios en NA:** el encargo entra por **documento y frontera** —hay base permisiva
leída y verificada— y por la **auditoría de la decisión de precio**. 🔴 **El agente de trámite de visado más
capaz del inventario (`jeangnc/us-visa-bot`, 295★) es PolyForm NONCOMMERCIAL: inservible para un encargo de
pago, y conviene saberlo antes de la semana 3.**
""",
"EMEA": r"""#### Añadido pasada 111 (2026-12-29) — la cifra europea más sólida del año, y el estrato de visado Schengen

🥇 **La ficha de EMEA es la que mejor evidencia tiene, y esta pasada la refuerza con denominador:** el
*Ticket to Travel Report 2026* de **Marriott Bonvoy** cubre **más de 22.000 adultos en 11 mercados** y mide
**> 50 % de viajeros EMEA que ya han usado AI para planificar o investigar un viaje**, con **> 70 % entre los
18–24** usándola *«todo el tiempo»* y **29 % entre los 55–64, frente a 18 % en 2024** — ⚠️ cifra de parte
(cadena hotelera), **pero es la única de las cuatro regiones con tamaño de muestra y serie temporal
publicados**, y eso se dice.

🔴 **Y el contraste que importa para un estudio:** frente a ese > 50 % de demanda, **sólo el 2 % de los
directivos de viaje dice que la AI agentic esté en uso generalizado**, y los hoteleros nombran como barreras
**privacidad y seguridad del dato (46 %), coste (42 %) e integración con sistemas heredados (40 %)**.
🔑 **La barrera declarada número uno de EMEA no es el modelo: es el dato y el sistema heredado — que es
exactamente lo que un estudio de integración vende.**

**Inventario de código nuevo de esta pasada, y es europeo otra vez:** el estrato de **trámite de visado
Schengen** ([`byigitt/visa-checker`](https://github.com/byigitt/visa-checker) MIT 408★,
[`bilaltosungit/schengen-visa-appointment-bot`](https://github.com/bilaltosungit/schengen-visa-appointment-bot)
MIT 218★, [`vxwong/spain-visa-monitor`](https://github.com/vxwong/spain-visa-monitor) 140★ **sin concesión**)
y el **OCR-B de Tesseract para MRZ** ([`Shreeshrii/tessdata_ocrb`](https://github.com/Shreeshrii/tessdata_ocrb),
Apache-2.0). **Séptima norma de raíz europea o aplicada a Europa en el inventario de esta KB.**

**Financiación:** las startups europeas de AI de viaje levantaron **158 M$ en los tres primeros trimestres de
2026**, *«más del 20 % de la financiación de riesgo europea revelada del año»* (Skift) — ⚠️ **cifra de prensa
sectorial sin fuente primaria enlazada; se marca y no se construye nada encima.**

**Regulación:** el **EU AI Act** sigue siendo la restricción central y entra en plena aplicación.
🔴 **Octava pasada consecutiva con `*.europa.eu` INALCANZABLE desde este entorno de ingesta** (`travel-europe.europa.eu`,
`home-affairs.ec.europa.eu`): **el calendario del AI Act no se verifica contra fuente primaria y se declara**
(obligación 82). **Es bloqueo de ENTORNO, no ausencia de norma, y no debe leerse como lo segundo.**

📌 **Consecuencia para AI Studios en EMEA:** se empieza por el **protocolo y el dato heredado**, hay inventario
permisivo leído, y el riesgo es de **licencia** — en este estrato, **AGPL-3.0 en `alsenet-labs/mrz-scanner`**
y **GPL-3.0 en `uwolfer/mrz-scanner`**, dos lectores de MRZ que **contaminarían un SaaS entero**.
""",
"APAC": r"""#### Añadido pasada 111 (2026-12-29) — la discrepancia de 25 puntos se mantiene, y la oferta sigue por delante de la demanda

🥇 **Lo que esta pasada confirma y no inventa:** APAC es la **única región donde el despliegue de la OFERTA va
por delante de la adopción declarada de la demanda**. **79 % de las empresas de viaje de la región ya usa AI y
97 % planea hacerlo** (Expedia, *Future of APAC Travel 2026*) — ⚠️ cifra de parte — contra **64 % de viajeros
que la usan al planificar** (Booking.com) y **~63 % de asiáticos que la usarían en su próximo viaje**
(Agoda, vía Web in Travel).

🔴 **Y la discrepancia que la 110 abrió sigue abierta, con una tercera medida que no la cierra:** sobre la
MISMA región conviven **64 %** (Booking.com), **39 %** (Phocuswright) y **~63 %** (Agoda). **Tres
encuestadores, 25 puntos de rango.** 🔑 **La lectura correcta no es promediarlas: es que «usar AI» no significa
lo mismo en los tres cuestionarios, y una cifra de adopción sin su definición no es un dato.**

**Actores:** las **OTA chinas** exportan su modelo *mobile-first* —primero dentro de APAC, luego
selectivamente fuera (Phocuswright)—; **Trip.com / TripGenie** declara **~400 % interanual** de pedidos
asistidos (📌 derivada de un volumen propietario: es una tasa, no un nivel); y **Fliggy publicó `flyai`, una
*skill* de viaje que deja a un desarrollador incrustar la reserva dentro de un agente** —
[`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill), **MIT, 1.322★, concesión leída del
fichero**. 🔑 **Es la pieza de APAC más reutilizable del inventario: una OTA grande publicando el enchufe
agentic bajo licencia permisiva.**
📌 **Superapps**: plataformas de uso diario (mensajería, comida, e-commerce) que entran en viaje apalancando
frecuencia — es el canal de distribución propio de la región.

**Regulación:** el hecho regulatorio duro del año sigue siendo la multa de **763 M$ a Trip.com Group** por el
regulador chino de mercado por infracción antimonopolio (julio de 2026) — **no es regulación de AI, es
regulación de PLATAFORMA, y para un estudio pesa más.**
🔴 **Hueco declarado, TERCERA pasada consecutiva:** no se halló regulación de AI *específica de viaje* por país
(China, Japón, Singapur, India, Australia). **Buscado y no hallado ≠ inexistente**, y se dice.

📌 **Consecuencia para AI Studios en APAC:** se empieza por **distribución y régimen de visado**, no por
gobernanza de modelo; el comprador con presupuesto es la **oferta** (79 %), no el viajero.
""",
"LATAM": r"""#### Añadido pasada 111 (2026-12-29) — el rail de pago aparece en el inventario de código, y el hueco regulatorio cumple TRES pasadas

🥇 **Lo que esta pasada añade a la ficha de LATAM, y es la primera pieza de CÓDIGO que la región aporta en
varias pasadas:** la aguja `pix` devolvió **[`bacen/pix-api`](https://github.com/bacen/pix-api) (3.034★)**, la
API del **Arranjo de Pagamentos Instantâneos** del **Banco Central do Brasil**. 📌 **Se clasifica como
ADYACENTE y no como positivo de viaje** —es un rail de pago, no una pieza de viaje— **pero es exactamente la
capa que esta KB venía nombrando como el punto de rotura del embudo LATAM.** La frontera se declara en vez de
estirarse.

**Adopción, con el encuestador pegado y el indicador más blando marcado como tal:**
- **89 % de familiaridad declarada con AI**, la más alta del mundo — ⚠️ **encuesta patrocinada por
  Booking.com**, y *«familiaridad»* es el indicador más blando de los cuatro que esta KB sigue.
- **Mercado de AI en turismo de LATAM: ~93,7 M$ (2024) → ~372,6 M$ (2029), 25,9 % CAGR**
  (MarketsandMarkets) — ⚠️ **estimación de proveedor de informes; se cita con la fuente pegada y no se usa
  como base de ningún cálculo.**
- 🔴 **El cierre real: < 1–2 % del volumen, igual que NA** (Skift). **Es el mismo suelo en las dos regiones de
  América, cuarta pasada consecutiva.**
- 📌 **Phocuswire, sobre el récord de reservas brutas de 2025: aproximadamente la mitad vino del tipo de
  cambio, no de más viajeros.** **Es la advertencia metodológica más útil de la región y se repite.**

**Emisor público y actores:** **MINCETUR y PROMPERÚ** integraron un asistente de viaje con AI **dentro de la
plataforma oficial `Peru.travel`**; **Chile** mantiene su app nacional con asistencia AI y geolocalización
(🔴 **fuentes en conflicto sobre la fecha, declarado desde la 110 y sin resolver**); **Rappi** empuja viaje con
foco en fidelidad y personalización; **Civitatis** publicó sobre AI y confianza.
🔑 **El emisor público LATAM despliega AI y NO CONCEDE CÓDIGO: ni `Peru.travel` ni la app chilena publican
repositorio.** Es la asimetría estructural de la región y lleva varias pasadas igual.

**Regulación:** 🔴 **buscada por TERCERA pasada consecutiva y NO HALLADA**: no hay regulación de AI específica
de viaje en LATAM en las fuentes alcanzables. **Y el bloqueo es en parte de entorno:** `camara.leg.br` y
`senado.leg.br` **siguen inalcanzables**, así que el estado del proyecto de ley brasileño de AI **no se
verifica contra fuente primaria**. **Hueco informado, no ausencia afirmada** (obligación 82).
📌 **Dato de riesgo, sí verificado como preocupación declarada:** LATAM está entre las regiones con mayor
inquietud por **fraude en el pago en línea** — y ahí es donde `pix` y la fila de arriba se tocan.

📌 **Consecuencia para AI Studios en LATAM:** se empieza por el **emisor público** (aceptando que no concede
código) y por el **fraude en el pago**; el rail (`pix`) ahora **sí** tiene una pieza leída y verificada.
"""
}

texto = open(RUTA, encoding="utf-8").read()
lineas = texto.splitlines(keepends=True)

# --- (1) COMPROBAR el desfase del puntero heredado, con `re.match`, ANTES de escribir ------
def fronteras(ls):
    out = {}
    for i, l in enumerate(ls, 1):
        m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
        if m: out[m.group(1)] = i
        if re.match(r'^## Posicionamiento Globant\s*$', l): out["FIN"] = i
    return out
f_antes = fronteras(lineas)
medido = [f_antes["North America"], f_antes["EMEA"], f_antes["APAC"], f_antes["LATAM"], f_antes["FIN"]]
PUNTERO_110 = [562, 4251, 8837, 12950, 17484]
desfase = [a - b for a, b in zip(medido, PUNTERO_110)]
print(f"=== puntero sellado por la 110 para la 111: {PUNTERO_110}")
print(f"=== medido con re.match en el fichero VIVO: {medido}")
print(f"=== desfase: {desfase}  => `111-P4b` {'ACIERTO' if all(d==0 for d in desfase) else 'REFUTADA'}")
if "Global" in texto.split("## Opportunities by region")[1][:4000]:
    print("  aviso: revisar que no exista `### Global`")
assert not re.search(r'^### Global\s*$', texto, re.M), "ABORTA: existe `### Global`, vocabulario cerrado"
assert len([k for k in f_antes if k != "FIN"]) == 4, "ABORTA: no hay exactamente 4 cabeceras regionales"

# --- (2) INSERTAR, de abajo arriba para no mover los indices de las de arriba --------------
orden = sorted(((f_antes[r], r) for r in BLOQUES), reverse=True)
for idx, region in orden:
    bloque = BLOQUES[region].rstrip("\n") + "\n\n"
    lineas.insert(idx, bloque)          # justo DESPUES de la cabecera `### Region`
    print(f"  insertado en {region:<14} tras la linea {idx}")
open(RUTA, "w", encoding="utf-8").write("".join(lineas))

# --- (3) RE-MEDIR sobre el fichero RELEIDO (`103-D10`), nunca sumando lineas ---------------
relec = open(RUTA, encoding="utf-8").read().splitlines(keepends=True)
f_desp = fronteras(relec)
puntero_112 = [f_desp["North America"], f_desp["EMEA"], f_desp["APAC"], f_desp["LATAM"], f_desp["FIN"]]
print(f"\n=== puntero para la 112, MEDIDO sobre el fichero releido: {puntero_112}")
json.dump({"puntero_110_para_111": PUNTERO_110, "medido_antes": medido, "desfase": desfase,
           "111-P4b": {"veredicto": "ACIERTO" if all(d == 0 for d in desfase) else "REFUTADA"},
           "pasadas_consecutivas_desfase_cero": 12 if all(d == 0 for d in desfase) else 0,
           "puntero_112": puntero_112, "cabeceras_regionales": 4,
           "medido_como": "re.match sobre el fichero RELEIDO tras escribir (103-D10)",
           "aviso_caducidad": "Patron 174: este puntero CADUCA si la 111 escribe algo mas en "
                              "intel/market.md despues de este punto; la 111 SI appendea al EOF "
                              "a continuacion, asi que el valor que vale es el que la 112 MIDA"},
          open("compose/pasada111_insercion_regional.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"=== {len(texto.splitlines())} -> {len(relec)} lineas")
