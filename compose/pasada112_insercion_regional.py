#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion REGIONAL de la pasada 112 en `intel/market.md`. CERO RED.
Convencion MEDIDA: UNA sola seccion `## Opportunities by region` con CUATRO `###` (North America,
EMEA, APAC, LATAM), SIN `### Global` y SIN seccion solo-LATAM. Cada pasada PREPENDE un bloque
`#### Añadido pasada NN (fecha) — titular` justo DESPUES de la cabecera `### Region`.
🔴 `103-D10`: las fronteras se miden con `re.match` sobre el fichero RELEIDO, nunca sumando lineas.
🔴 `92-D5`: el puntero heredado NO estima: COMPRUEBA el desfase.
🔴 `112-P4b` es NO PUNTUABLE (obligacion 139, margen 0 tras doce pasadas): se ejecuta y se publica
   como comprobacion; solo una refutacion seria noticia."""
import json, re
RUTA = "intel/market.md"
BLOQUES = {
"North America": r"""#### Añadido pasada 112 (2026-12-29) — el mismo encuestador da 19 % y «más de la mitad» para el MISMO país, y la diferencia es la pregunta

🥇🥇🥇 **El hallazgo de mercado de esta pasada, y cierra con un control lo que la 111 sólo pudo sospechar.**
La 111 registró 25 puntos de rango entre tres encuestadores de APAC y escribió que *«"usar AI" no significa lo
mismo en los tres cuestionarios»*. Esta pasada encuentra la misma discrepancia **dentro de un solo
encuestador y para un solo país**: **Phocuswright publica, en 2026, que el 19 % de los viajeros de EE. UU. ha
usado gen-AI para planificar al menos un viaje** (*Europe Consumer Travel Report 2026*, comparativa por país)
**y, en su informe estadounidense del mismo año, que «más de la mitad» de los viajeros de ocio de EE. UU. usa
AI para planificar, reservar o navegar** (*The AI Surge: Travel's Fastest Behavioral Shift in a Decade*).
🔑 **Mismo instituto, mismo año, mismo país, 19 % contra > 50 %: la variable no es la región ni la muestra, es
la DEFINICIÓN** —«planificó al menos un viaje» contra «planifica, reserva **o navega»**. **Con el encuestador
fijo, la cifra se triplica según cómo se pregunte.** ⚠️ **Ninguna de las dos se verificó contra fuente
primaria: `www.phocuswright.com` NO RESUELVE desde este entorno de ingesta** (igual que `*.europa.eu`); las
dos cifras entran por prensa sectorial y **se marcan como secundarias** (obligación 82).

**Lo que esto cambia para un encargo:** cuando un cliente de NA cita una cifra de adopción, **la pregunta
útil no es de quién es el estudio sino qué verbo usaba el cuestionario.** Las dos cifras son compatibles y
describen mercados distintos: *«planifica un viaje entero con AI»* es un quinto del mercado; *«toca AI en
algún punto del viaje»* es la mitad.

**Lo que no se movió y lleva cinco pasadas igual:** el **cierre sigue siendo el suelo — < 1–2 % del volumen**
en los mayores actores (Skift), y Skift sigue diciendo expresamente que **no se ha publicado un porcentaje
fiable**. Google mantiene en prueba viva en EE. UU. la reserva hotelera agentic desde agosto de 2026. En
**The Phocuswright Conference 2026** el cierre de agenda fue **crecimiento B2B, reserva por AI y presión
sobre el viaje a EE. UU.** (hospitalitynet) — 📌 **el B2B subiendo mientras el cierre B2C no se mueve es la
señal de dónde está el presupuesto.**

**Regulación:** sin novedad verificable respecto de la 111 — marco federal único recomendado por la Casa
Blanca en marzo de 2026, y **ninguna norma de AI específica de viaje** hallada en EE. UU. ni Canadá. 🔴 Hueco
declarado, no ausencia afirmada.

📌 **Consecuencia para AI Studios en NA:** el inventario nuevo de esta pasada es **norteamericano por la
norma**: `BCBP` es la **Resolución 792 de IATA** (sede en Montreal, igual que la ICAO 9303 de la 111), y hay
**base permisiva leída** para codificar y decodificar la tarjeta de embarque
([`georgesmith46/bcbp`](https://github.com/georgesmith46/bcbp), MIT, 65★). **El estrato entero son 96
repositorios en todo GitHub: es pequeño, es viejo y es estable — y eso lo hace barato de dominar.**
""",
"EMEA": r"""#### Añadido pasada 112 (2026-12-29) — la única comparación entre países con un solo cuestionario, y Francia va por delante

🥇🥇 **La cifra más útil de esta pasada para EMEA, y es útil porque mantiene el instrumento fijo.** El
*Europe Consumer Travel Report 2026* de **Phocuswright** mide con la **misma pregunta** («¿ha usado gen-AI
para planificar al menos un viaje?») en varios países: **Francia 30 % · Reino Unido 19 % · EE. UU. 19 % ·
Alemania 16 %**. 🔑 **Es la primera vez que esta KB puede ordenar países sin cambiar de encuestador, y el
orden sorprende: Francia está 14 puntos por encima de Alemania y el Reino Unido empata con EE. UU.**
⚠️ **No verificada contra fuente primaria: `www.phocuswright.com` NO RESUELVE desde este entorno** — entra por
prensa sectorial y se marca. 🔴 **Y la cifra conviene contrastarla con la de la 111**, que daba *«> 50 % de
viajeros EMEA»* (Marriott Bonvoy, 22.000 adultos en 11 mercados): **la diferencia entre 30 % y > 50 % no es
geográfica, es de definición y de muestra** — Marriott pregunta por *«planificar o investigar»* y encuesta a
su propia base de fidelidad. **Las dos se publican, con su pregunta pegada.**

**Dos actores nuevos y verificables, los dos tocando la capa que esta KB lleva midiendo:**
- 🥇 **Finnair aparece citada como la primera aerolínea del mundo en crear una *Native Order* con Nevio**
  (Amadeus). **Es ONE Order llegando a producción**, que es exactamente la pieza que el plano del prorrateo
  (pasada 17) identificó como la que mueve el valor de liquidación *«de después del vuelo al momento de
  buscar»*. ⚠️ cifra de prensa sectorial, proveedor nombrado, **sin fuente primaria verificada**.
- **Accor despliega el revenue management G3 de IDeaS en su cartera** — ejemplo a escala de empresa de la capa
  `RMS`, y 📌 **nótese que la sigla `rms` fue de las podadas esta pasada por devolver *root mean square*: la
  capa existe y la sigla no la encuentra.**

🔴 **Y la advertencia de visibilidad, que es vendible:** Skift sostiene que **los hoteles independientes
europeos corren el riesgo de ser invisibles en las respuestas de AI antes incluso de competir por una
reserva.** Es el plano de visibilidad que esta KB ya inventarió, con comprador identificado.

**Inventario de código de esta pasada con raíz europea:** el estrato `.pkpass` aporta
[`edutap-eu/edutap.wallet_apple`](https://github.com/edutap-eu/edutap.wallet_apple) — **EUPL-1.2, la primera y
única licencia EUPL de todo el inventario de esta KB**, y la que una administración pública de la UE suele
exigir — y [`tutu-wallet/passes-android`](https://github.com/tutu-wallet/passes-android) (Apache-2.0, 197★),
el núcleo que **verifica la firma** del pase.

**Regulación:** el **EU AI Act** sigue siendo la restricción central. 🔴 **NOVENA pasada consecutiva con
`*.europa.eu` INALCANZABLE desde este entorno de ingesta**: el calendario no se verifica contra fuente
primaria y **se declara** (obligación 82). **Es bloqueo de ENTORNO, no ausencia de norma.**

📌 **Consecuencia para AI Studios en EMEA:** se entra por **protocolo y dato heredado** (barrera declarada
número uno: integración con sistemas heredados, 40 %), hay inventario permisivo leído, y en esta capa el
riesgo de licencia tiene nombre: **`fosswallet` es GPL-3.0 y `edutap` es EUPL-1.2** — las dos aplicaciones
terminadas de la capa del pase **no se pueden cerrar**.
""",
"APAC": r"""#### Añadido pasada 112 (2026-12-29) — la cuarta medida llega al 91 % y el rango de la región pasa de 25 a 75 puntos

🥇🥇 **La discrepancia que la 110 abrió y la 111 no cerró ahora tiene un cuarto dato, y la ENSANCHA.**
**Klook *Travel Pulse 2026*: «la AI es usada ya por el 91 % de los viajeros globales»**, sobre **11.000
consumidores** de ~19 mercados (Hong Kong, Taiwán, China continental, Japón, Corea, Singapur, Malasia,
Vietnam, Tailandia, Filipinas, Indonesia, Australia, Nueva Zelanda, India y cinco europeos).
🔴 **Y su propio metadato la descalifica como medida de población: los encuestados salen de la BASE DE
CLIENTES de Klook, «principalmente millennials y Gen Z».** Es decir: **una app de experiencias de viaje
preguntando a sus propios usuarios jóvenes si usan AI.**

**El rango de adopción declarada sobre la misma región, con los cuatro instrumentos pegados:**

| Cifra | Encuestador | Pregunta / muestra | Qué vale |
|---|---|---|---|
| **91 %** | Klook, *Travel Pulse 2026* | 11.000, **su propia base de clientes**, mayoría millennials/Gen Z | ⚠️ techo; muestra auto-seleccionada |
| **64 %** | Booking.com | viajeros APAC, al planificar o durante el viaje | ⚠️ cifra de parte |
| **~63 %** | Agoda (vía Web in Travel) | «probable que la use en su próximo viaje» | ⚠️ **intención, no uso** |
| **39 %** | Phocuswright | uso declarado | el más conservador |

🔑 **De 39 % a 91 % son 75 puntos sobre la misma región y el mismo año.** La 111 escribió que la lectura
correcta no es promediarlas; esta pasada lo demuestra con el caso de NA, donde **el mismo encuestador da 19 %
y > 50 % según el verbo de la pregunta**. 🔴 **Regla para una reunión de cliente: ninguna cifra de adopción
de esta tabla se usa sin su pregunta al lado, y ninguna se promedia con otra.**

**Oferta por delante de demanda, sin cambios:** **79 % de las empresas de viaje de APAC ya usa AI y 97 %
planea hacerlo** (Expedia, *Future of APAC Travel 2026*) — ⚠️ cifra de parte. Las **OTA chinas** siguen
exportando el modelo *mobile-first*; las **superapps** entran por frecuencia de uso.

**Regulación:** el hecho duro del año sigue siendo la multa de **763 M$ a Trip.com Group** del regulador
chino de mercado (julio de 2026) — **regulación de PLATAFORMA, no de AI**. 🔴 **Hueco declarado, CUARTA
pasada consecutiva:** no se halló regulación de AI específica de viaje por país en China, Japón, Singapur,
India ni Australia. **Buscado y no hallado ≠ inexistente.**

📌 **Consecuencia para AI Studios en APAC:** el comprador con presupuesto sigue siendo **la oferta (79 %)**, no
el viajero; y el inventario nuevo de esta pasada toca la región por el lado del documento: el **chip del
pasaporte** (`eMRTD`) es donde se juega el control fronterizo automatizado, y hay **seis lectores NFC nuevos
MIT/Apache-2.0** leídos del fichero.
""",
"LATAM": r"""#### Añadido pasada 112 (2026-12-29) — las dos fechas del emisor público quedan resueltas, y el hueco regulatorio cumple CUATRO pasadas

🥇 **Se cierra una línea que esta KB arrastraba declarada como conflicto desde la pasada 110.** La ficha decía
que había *«fuentes en conflicto sobre la fecha»* de la app nacional chilena. El canal de esta pasada da las
dos fechas con el mismo nivel de detalle: **el asistente de viaje con AI de `Peru.travel` (MINCETUR +
PROMPERÚ) se integró en abril de 2026**, y la **Chile Travel App, con AI, geolocalización y personalización,
se lanzó en septiembre de 2026**. ⚠️ Las dos entran por **prensa sectorial**, no por fuente primaria, y así se
marcan — **pero el conflicto de fechas deja de estar abierto y pasa a ser una cifra con su reserva.**
🔑 **Y el orden importa: el emisor público LATAM desplegó antes (abril) que la mayoría de los actores
privados de la región, y sigue SIN CONCEDER CÓDIGO.** Ni `Peru.travel` ni la app chilena publican
repositorio: la asimetría estructural de la región sigue exactamente igual que en la 111.

**Adopción, con el encuestador pegado y el indicador blando marcado:**
- **89 % de familiaridad declarada con AI**, la más alta del mundo — ⚠️ **encuesta patrocinada por
  Booking.com**, y *«familiaridad»* es el indicador más blando que esta KB sigue. 📌 **Y ahora se lee mejor:
  con el caso de NA medido (19 % contra > 50 % del mismo encuestador según el verbo), «familiaridad» no es
  comparable con «ha planificado un viaje» ni de lejos.**
- **Mercado de AI en turismo de LATAM: ~93,7 M$ (2024) → ~372,6 M$ (2029), 25,9 % CAGR**
  (MarketsandMarkets) — ⚠️ estimación de proveedor de informes; **no se usa como base de ningún cálculo.**
- 🔴 **El cierre real: < 1–2 % del volumen, igual que NA** (Skift). **Mismo suelo en las dos Américas, quinta
  pasada consecutiva.**
- 📌 **La advertencia metodológica de la región, que se repite porque sirve:** del récord de reservas brutas
  de 2025, **aproximadamente la mitad vino del tipo de cambio, no de más viajeros** (Phocuswire).
- **Nuevo esta pasada, y es fuente en español:** *Expansión* (México, 12 de octubre de 2026) publica que **la
  AI está cambiando el viaje mientras las empresas arrastran sistemas rezagados** — 🔑 **es la misma barrera
  que EMEA declara como número uno (integración con sistemas heredados, 40 %), dicha por un medio mexicano
  sobre empresas mexicanas.** Es el primer dato de la región que apunta al **sistema heredado** y no al
  viajero, y es exactamente lo que un estudio de integración vende.

**Regulación:** 🔴 **buscada por CUARTA pasada consecutiva y NO HALLADA**: no hay regulación de AI específica
de viaje en LATAM en las fuentes alcanzables, y el bloqueo es **en parte de entorno** — `camara.leg.br` y
`senado.leg.br` siguen inalcanzables, así que el estado del proyecto de ley brasileño **no se verifica contra
fuente primaria**. **Hueco informado, no ausencia afirmada** (obligación 82).

📌 **Consecuencia para AI Studios en LATAM:** se entra por el **emisor público** (aceptando que no concede
código) y por el **sistema heredado** del operador privado, que ahora tiene fuente local. **Del inventario de
esta pasada, lo que aplica a la región es el contenedor del pase** —`.pkpass` funciona sin acuerdo con una OTA
ni con un GDS— y hay **nueve librerías permisivas leídas** para emitirlo.
"""
}
texto = open(RUTA, encoding="utf-8").read()
lineas = texto.splitlines(keepends=True)

def fronteras(ls):
    out = {}
    for i, l in enumerate(ls, 1):
        m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
        if m: out[m.group(1)] = i
        if re.match(r'^## Posicionamiento Globant\s*$', l): out["FIN"] = i
    return out
f_antes = fronteras(lineas)
medido = [f_antes["North America"], f_antes["EMEA"], f_antes["APAC"], f_antes["LATAM"], f_antes["FIN"]]
PUNTERO_111 = [562, 4282, 8903, 13048, 17619]
desfase = [a - b for a, b in zip(medido, PUNTERO_111)]
print(f"=== puntero sellado por la 111 para la 112: {PUNTERO_111}")
print(f"=== medido con re.match en el fichero VIVO:  {medido}")
print(f"=== desfase: {desfase}  => `112-P4b` {'desfase 0' if all(d==0 for d in desfase) else 'DESFASE'} "
      f"(NO PUNTUABLE, obligacion 139: la base son DOCE pasadas con desfase 0)")
assert not re.search(r'^### Global\s*$', texto, re.M), "ABORTA: existe `### Global`, vocabulario cerrado"
assert len([k for k in f_antes if k != "FIN"]) == 4, "ABORTA: no hay exactamente 4 cabeceras regionales"

for idx, region in sorted(((f_antes[r], r) for r in BLOQUES), reverse=True):
    lineas.insert(idx, BLOQUES[region].rstrip("\n") + "\n\n")
    print(f"  insertado en {region:<14} tras la linea {idx}")
open(RUTA, "w", encoding="utf-8").write("".join(lineas))

relec = open(RUTA, encoding="utf-8").read().splitlines(keepends=True)
f_desp = fronteras(relec)
puntero_113 = [f_desp["North America"], f_desp["EMEA"], f_desp["APAC"], f_desp["LATAM"], f_desp["FIN"]]
print(f"\n=== puntero para la 113, MEDIDO sobre el fichero releido: {puntero_113}")
json.dump({"puntero_111_para_112": PUNTERO_111, "medido_antes": medido, "desfase": desfase,
  "112-P4b": {"resultado": "desfase 0" if all(d == 0 for d in desfase) else "DESFASE",
              "puntuable": False,
              "motivo": "obligacion 139: margen 0 -- la tasa base (doce pasadas con desfase 0) ya "
                        "satisface la cota; se cobra como COMPROBACION, no como acierto"},
  "pasadas_consecutivas_desfase_cero": 13 if all(d == 0 for d in desfase) else 0,
  "puntero_113": puntero_113, "cabeceras_regionales": 4,
  "medido_como": "re.match sobre el fichero RELEIDO tras escribir (103-D10)",
  "aviso_caducidad": "Patron 174: la 112 appendea al EOF a continuacion; se COMPRUEBA abajo que un "
                     "append terminal no mueve las cinco fronteras"},
 open("compose/pasada112_insercion_regional.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"=== {len(texto.splitlines())} -> {len(relec)} lineas")
