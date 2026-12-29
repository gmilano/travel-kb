#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion REGIONAL de la pasada 113 en `intel/market.md`. CERO RED.
Convencion MEDIDA: UNA sola `## Opportunities by region` con CUATRO `###` (North America, EMEA,
APAC, LATAM), SIN `### Global` y SIN seccion solo-LATAM. Cada pasada PREPENDE un bloque
`#### Anadido pasada NN (fecha) -- titular` justo DESPUES de la cabecera `### Region`.
🔴 `103-D10`: las fronteras se miden con `re.match` sobre el fichero RELEIDO, nunca sumando lineas.
🔴 `92-D5`: el puntero heredado NO estima: COMPRUEBA el desfase."""
import json, re
RUTA = "intel/market.md"
BLOQUES = {
"North America": r"""#### Añadido pasada 113 (2026-12-29) — la primera proyección con un rango de 35 puntos, y el suelo que lleva seis pasadas sin moverse

🥇🥇 **El dato nuevo de esta pasada para NA, y viene con su propia advertencia incorporada.** En
**The Phocuswright Conference 2026** se proyectó que **los agentes de AI podrían reservar entre el
15 % y el 50 % de los billetes aéreos en dos años**. 🔴 **No es una medida: es un pronóstico, y un
rango de 35 puntos sobre un mercado del tamaño del aéreo norteamericano es la confesión de que nadie
lo sabe.** Se publica porque es lo que un cliente va a citar en la reunión, **y con el rango pegado
para poder responderlo**. ⚠️ Prensa sectorial (hospitalitynet); `www.phocuswright.com` **no resuelve
desde este entorno de ingesta** (quinta pasada), así que es **secundaria** (obligación 82).

**La única cifra de uso declarado nueva, y es más baja que casi todas las que esta KB arrastra:**
**Deloitte** sitúa en **cerca de un cuarto** los viajeros que declaran usar gen-AI para planificar, y
señala que **el uso se triplicó entre 2023 y 2025**, con los millennials al frente.
📌 **Encaja exactamente con el marco que la 112 estableció:** un cuarto está en la banda del
*«planificó al menos un viaje con AI»* (Phocuswright 19 %) y muy lejos del *«más de la mitad»* de
*«planifica, reserva **o** navega»*. **Con el verbo de la pregunta en la mano, las tres cifras dejan
de contradecirse.**

**Lo que NO se movió, y van seis pasadas:** el **cierre sigue siendo el suelo — < 1–2 % del
volumen** en los mayores actores (Skift), y Skift sigue sin publicar un porcentaje fiable. Google
mantiene en prueba viva en EE. UU. la reserva hotelera agentic desde agosto de 2026.
🔑 **Y el marco de 2027 ya está escrito:** Skift titula que **los agentes de AI se vuelven
mainstream y la mayor parte de la industria no está preparada**, y que el crecimiento de 2026 vino
de **precios más altos pagados por viajeros más ricos, no de más viajes.** 📌 **Para un estudio eso
cambia el argumento de venta: no es «captar más demanda», es «defender margen por viajero».**

**Regulación — y aquí sí hay movimiento respecto de la 112:** además del marco federal único
recomendado por la Casa Blanca en marzo de 2026, se registra que **el empuje desregulador federal
podría ALIVIAR las reglas de tecnología de viaje mientras ARRECIAN los pleitos sobre precio**
(altexsoft). 🔑 **Las dos presiones van en direcciones opuestas: menos obligación de cumplimiento
de AI y más litigio sobre fijación de precios.** El foco de las autoridades sigue siendo la
**discriminación en precio, asignación de asiento y prioridad de atención**. 🔴 **Ninguna norma de
AI específica de viaje hallada en EE. UU. ni Canadá: hueco declarado, no ausencia afirmada.**

📌 **Consecuencia para AI Studios en NA:** el inventario de esta pasada toca la región por la
**norma de distribución** —`EDIFACT` es el canal histórico del GDS y hay base permisiva **leída del
fichero** para parsearlo ([`AmadeusITGroup/Edison`](https://github.com/AmadeusITGroup/Edison), MIT,
publicado por un GDS)—. 🔴 **Y el aviso que esta pasada midió: `NDC`, la norma de distribución
insignia de IATA, es INENCONTRABLE por búsqueda directa** (`total_count` 3998, 0 de 11 miembros que
esta KB ya publica recuperados). **Quien entre a NDC por `search/repositories` concluirá que no hay
ecosistema, y hay once repositorios.**
""",
"EMEA": r"""#### Añadido pasada 113 (2026-12-29) — la cifra de DINERO de la región, y las tres barreras del hotelero por fin ordenadas

🥇🥇🥇 **Por primera vez esta KB tiene la cifra de inversión de EMEA, y es desproporcionada.** Las
**startups europeas de AI de viaje levantaron 158 M$ en los tres primeros trimestres de 2026** —
**más del 20 % de todo el capital riesgo europeo declarado del año**. 🔑 **Un vertical se lleva uno
de cada cinco dólares de riesgo declarados en el continente: eso no es un nicho, es el sitio donde
está el presupuesto.** ⚠️ Prensa sectorial, **sin fuente primaria verificada.**

🥇🥇 **Y las tres barreras del hotelero, ordenadas con número — lo que esta KB venía citando suelto:**

| Barrera declarada | % |
|---|---|
| Privacidad y seguridad del dato | **46 %** |
| Coste | **42 %** |
| Integración con sistemas heredados | **40 %** |

📌 **Corrige una lectura que esta KB repitió cinco pasadas.** Se venía diciendo que *«la barrera
número uno de EMEA es la integración con sistemas heredados (40 %)»*. **Con la tabla entera, la
integración es la TERCERA**: delante van la privacidad y el coste. 🔑 **Para un estudio cambia
quién firma: el bloqueo principal no lo resuelve un arquitecto de integración, lo resuelve un
encargo de gobierno del dato.** ⚠️ Cifra de informe de proveedor.

**Adopción, y el dato interesante está en la cola de edad:** **29 % de los viajeros de 55–64 usa AI
de viaje en 2026, frente al 18 % en 2024** (Marriott Bonvoy, 22.000 adultos, 11 mercados) — **once
puntos en dos años en el tramo que se da por perdido**. Se mantiene *«más de la mitad de los
viajeros EMEA ha usado AI para planificar o investigar»* de la misma fuente, **con su pregunta
pegada** (base de fidelidad propia), y la única comparación entre países con un solo cuestionario
sigue siendo Phocuswright Europe: **Francia 30 · RU 19 · EE. UU. 19 · Alemania 16**. ⚠️ Todas de
parte o secundarias. 🔴 **Y Skift añade el marco europeo del año: *«Europa es donde la AI de viaje
tiene que demostrar que funciona a través de fronteras»*** — fragmentación de mercado bajo
regulación más estricta.

**🥇 El hallazgo de código de esta pasada es europeo y cambia una línea de esta KB:** la **Unión
Internacional de Ferrocarriles publica el modelo abierto de venta y distribución bajo Apache-2.0**
([`UnionInternationalCheminsdeFer/OSDM`](https://github.com/UnionInternationalCheminsdeFer/OSDM),
96★, más `OSDM-testing` y `OSDM-Converter`, **las tres leídas del fichero**). 🔑 **Es el PRIMER
organismo de norma del vertical que esta KB halla CONCEDIENDO**, tras cuatro pasadas de
`Patrón 173` con la OACI y la IATA publicando esquema sin licencia. Y hay implementación de tercero
([`mainmatter/reStations`](https://github.com/mainmatter/reStations), Apache-2.0, sobre el padrón de
estaciones de Trainline EU). 📌 **El `OSDM-Converter` ataca precisamente la barrera del dato
heredado: convierte el formato tarifario antiguo al nuevo.**

**Regulación:** el **EU AI Act** sigue siendo la restricción central, con la plataforma de turismo
de la propia UE defendiendo que sus reglas digitales construyen confianza sin cerrar la innovación.
🔴 **DÉCIMA pasada consecutiva con `*.europa.eu` INALCANZABLE desde este entorno**: el calendario de
aplicación **no se verifica contra fuente primaria y se declara.** **Es bloqueo de ENTORNO, no
ausencia de norma.**

📌 **Consecuencia para AI Studios en EMEA:** se entra por **norma y dato heredado**, hay **inventario
permisivo leído y publicado por el propio organismo**, y el riesgo de licencia de esta capa tiene
nombre: las **aplicaciones terminadas son copyleft** (`bustimes.org` MPL-2.0,
`enroute-mobi/chouette-core` AGPL-3.0) **y las librerías no** — cuarta capa consecutiva con la misma
forma. **Se compra la librería y se construye el producto.**
""",
"APAC": r"""#### Añadido pasada 113 (2026-12-29) — la oferta sigue siendo el comprador, y el inventario nuevo de la región es el horario

**Sin cifra de adopción nueva verificable esta pasada, y se dice en vez de rellenarlo.** Las cuatro
medidas que la 112 dejó pegadas a su cuestionario siguen siendo las vigentes y **ninguna fuente
alcanzable las actualizó**: **Klook 91 %** (11.000 encuestados de **su propia base de clientes**,
mayoría millennials/Gen Z — ⚠️ techo auto-seleccionado), **Booking.com 64 %** (al planificar o
durante el viaje), **Agoda ~63 %** (*«probable que la use»* — **intención, no uso**) y
**Phocuswright 39 %**. 🔴 **De 39 a 91 son 75 puntos sobre la misma región y el mismo año: ninguna
se usa sin su pregunta al lado y ninguna se promedia con otra.** Regla sostenida desde la 112.

**Oferta por delante de demanda, sin cambios y es lo que paga:** **79 % de las empresas de viaje de
APAC ya usa AI y 97 % planea hacerlo** (Expedia, *Future of APAC Travel 2026*) — ⚠️ cifra de parte.
📌 **Nuevo matiz de esta pasada, y es un argumento de venta:** la cobertura sectorial recoge que
**la mayoría de los profesionales de viaje de APAC espera crecimiento pero señala las BRECHAS
TECNOLÓGICAS como preocupación** (Travel Weekly / Expedia). 🔑 **Expectativa de crecimiento más
brecha tecnológica reconocida es exactamente la forma de un encargo de integración.**

**Actores:** las **OTA chinas** siguen exportando el modelo *mobile-first*, primero dentro de APAC y
luego selectivamente fuera (Phocuswright); **TripGenie de Trip.com declara que el volumen de pedidos
asistidos por AI creció ~400 % interanual** (⚠️ cifra de parte); las **superapps** entran por
frecuencia de uso. 🥇 **Y una pieza de código nueva y relevante: Fliggy publicó `flyai`, una skill
de viaje para empotrar reserva en un agente sin integración compleja** — 📌 **es el mismo patrón que
el `OSDM` europeo pero de origen privado: el que tiene el inventario publica el contrato.**

**Regulación:** 🔴 **QUINTA pasada consecutiva sin hallar regulación de AI específica de viaje** por
país en China, Japón, Singapur, India ni Australia. El hecho duro sigue siendo la **multa de 763 M$
a Trip.com Group** del regulador chino de mercado por infracción antimonopolio — **regulación de
PLATAFORMA, no de AI.** **Buscado y no hallado ≠ inexistente** (obligación 82).

📌 **Consecuencia para AI Studios en APAC:** el comprador con presupuesto sigue siendo **la oferta
(79 %)**, no el viajero. Del inventario de esta pasada, lo que aplica a la región es el **horario y
la tarifa**: `GBFS` (movilidad compartida, con `MobilityData` publicando esquema y validador en
Apache-2.0) y los conversores de norma nacional. 🔴 **Y el aviso medido: `SSIM`, el formato de
horarios de IATA, devuelve 30 de 30 fichas de métricas de calidad de imagen y 0 de los 7
repositorios que esta KB ya publica. La capa existe y su sigla no la encuentra** — misma forma que
`rms` en la 112.
""",
"LATAM": r"""#### Añadido pasada 113 (2026-12-29) — el primer operador privado grande de la región con agente propio, y el 57 % que declara necesitar formación

🥇🥇 **La asimetría que esta KB lleva tres pasadas describiendo acaba de moverse por el lado
privado.** Hasta la 112 la región tenía al **emisor público desplegando antes que el privado**
(`Peru.travel` de MINCETUR+PROMPERÚ en abril de 2026, Chile Travel App en septiembre). Esta pasada
registra que **LATAM Airlines lanzó su propia herramienta de planificación de viaje con AI** — un
agente virtual que busca destinos y cotiza vuelos (altexsoft). 🔑 **Es el primer operador privado
grande de la región con agente propio en esta KB, y sigue la misma pauta que el público: NO CONCEDE
CÓDIGO.** ⚠️ Prensa sectorial. 🔴 **La asimetría estructural, por tanto, no se cerró: cambió de
dueño. Ni el emisor público ni la aerolínea publican repositorio.**

🥇 **Y la cifra que mejor describe el mercado atendible, porque mide la carencia y no el
entusiasmo:** **57 % de las empresas turísticas declara necesitar formación en AI para adaptarse al
nuevo entorno digital** (travel2latam). 📌 **Es la primera cifra de la región que apunta a la
CAPACIDAD INTERNA del operador y no al comportamiento del viajero** — y, junto al *Expansión*
(México) de la 112 sobre sistemas rezagados, deja dos datos locales consecutivos señalando lo mismo:
**el cuello de botella de LATAM está dentro de la empresa.** 🔑 **Eso es exactamente lo que un
estudio vende, y se vende como capacitación + integración, no como producto de cara al viajero.**

**Adopción, con el encuestador pegado y el indicador blando marcado:**
- **~7 de cada 10 encuestados de LATAM y APAC usan AI para planificar** (Statista, **patrocinado por
  Booking.com**) — ⚠️ **cifra de parte y las dos regiones agregadas**, que es justo lo que la 112
  demostró que no se debe hacer: son mercados con rangos de 75 puntos entre sí.
- **89 % de familiaridad declarada con AI**, la más alta del mundo — ⚠️ encuesta patrocinada por
  Booking.com, y *«familiaridad»* es el indicador más blando que esta KB sigue.
- **Mercado de AI en turismo de LATAM: ~93,7 M$ (2024) → ~372,6 M$ (2029), 25,9 % CAGR**, con
  **Brasil y México** como mercados líderes (MarketsandMarkets) — ⚠️ estimación de proveedor de
  informes; **no se usa como base de ningún cálculo.**
- 🔴 **El cierre real: < 1–2 % del volumen, igual que NA** (Skift). **Mismo suelo en las dos
  Américas, SEXTA pasada consecutiva.**
- 📌 **La advertencia metodológica de la región, que se repite porque sirve:** del récord de reservas
  brutas, **aproximadamente la mitad vino del tipo de cambio, no de más viajeros** (Phocuswire).
  **Skift lo enmarca igual para 2026: crecimiento «pero no a cualquier precio».**

**Regulación:** 🔴 **buscada por QUINTA pasada consecutiva y NO HALLADA.** No hay regulación de AI
específica de viaje en LATAM en las fuentes alcanzables, y el bloqueo es **en parte de entorno** —
`camara.leg.br` y `senado.leg.br` siguen inalcanzables, así que el estado del proyecto de ley
brasileño **no se verifica contra fuente primaria**. **Hueco informado, no ausencia afirmada.**

📌 **Consecuencia para AI Studios en LATAM:** se entra por **la capacidad interna del operador** —que
ahora tiene dos fuentes locales y un número (57 %)— y no por producto de cara al viajero, donde la
aerolínea nacional ya se ha movido sola. Del inventario de esta pasada lo que aplica es lo que
**funciona sin acuerdo con una OTA ni con un GDS**: los conversores de norma de horario y
[`mtransitapps/mtransit-for-android`](https://github.com/mtransitapps/mtransit-for-android)
(Apache-2.0, 45★), aplicación de transporte multi-agencia **en producción** y con concesión leída.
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
PUNTERO_112 = [562, 4319, 8981, 13164, 17780]
desfase = [a - b for a, b in zip(medido, PUNTERO_112)]
print(f"=== puntero sellado por la 112 para la 113: {PUNTERO_112}")
print(f"=== medido con re.match en el fichero VIVO:  {medido}")
print(f"=== desfase: {desfase}  => {'desfase 0 en las cinco' if all(d==0 for d in desfase) else '🔴 DESFASE'}")
print("    (NO PUNTUABLE: la 112 refuto la racha de 13 y la dejo en 12; esto la lleva a 13 honestas)")
assert not re.search(r'^### Global\s*$', texto, re.M), "ABORTA: existe `### Global`, vocabulario cerrado"
assert len(re.findall(r'^## Opportunities by region\s*$', texto, re.M)) == 1, "ABORTA: no hay UNA sola"
assert len([k for k in f_antes if k != "FIN"]) == 4, "ABORTA: no hay exactamente 4 cabeceras regionales"
assert not re.search(r'^## .*s[oó]lo[- ]LATAM', texto, re.M | re.I), "ABORTA: seccion solo-LATAM"

for idx, region in sorted(((f_antes[r], r) for r in BLOQUES), reverse=True):
    lineas.insert(idx, BLOQUES[region].rstrip("\n") + "\n\n")
    print(f"  insertado en {region:<14} tras la linea {idx}")
open(RUTA, "w", encoding="utf-8").write("".join(lineas))

relec = open(RUTA, encoding="utf-8").read().splitlines(keepends=True)
f_desp = fronteras(relec)
print(f"\n=== fronteras tras la insercion regional (AUN NO es el puntero de la 114: falta el "
      f"append al EOF, que esta pasada hace DESPUES): "
      f"{[f_desp['North America'], f_desp['EMEA'], f_desp['APAC'], f_desp['LATAM'], f_desp['FIN']]}")
json.dump({"puntero_112_para_113": PUNTERO_112, "medido_antes": medido, "desfase": desfase,
  "pasadas_consecutivas_desfase_cero": 13 if all(d == 0 for d in desfase) else 0,
  "nota_112-M1": "la 112 refuto su propia racha: publico 17619 como post-append y quedo en 17625, "
                 "porque el parrafo que anunciaba la comprobacion se escribio DESPUES de medir. "
                 "Esta pasada NO publica el puntero aqui: lo publica el insertador del EOF, que "
                 "corre el ULTIMO, con marcador de una linea -> medir -> sustituir sin cambiar el "
                 "recuento -> volver a medir.",
  "cabeceras_regionales": 4, "existe_Global": False,
  "medido_como": "re.match sobre el fichero RELEIDO tras escribir (103-D10)"},
 open("compose/pasada113_insercion_regional.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"=== {len(texto.splitlines())} -> {len(relec)} lineas")
