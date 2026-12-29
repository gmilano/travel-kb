#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""APPEND al EOF de `intel/market.md` + PUBLICACION DEL PUNTERO POR CONSTRUCCION.
🔴 `112-M1`: MARCADOR de una sola linea -> APPEND -> MEDIR sobre el fichero releido -> SUSTITUIR el
   marcador por una linea de IGUAL recuento -> VOLVER A MEDIR. El instrumento ABORTA si no coinciden.
Este instrumento corre EL ULTIMO de la pasada sobre `intel/market.md`."""
import json, re
RUTA = "intel/market.md"
MARCADOR = "@@PUNTERO_115@@"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]

BLOQUE = """
## Market size — addendum de la pasada 114 (2026-12-29): la primera sanción de nueve cifras sobre un actor de viaje, y un 400 % cuya base no se publica

🥇🥇🥇 **El dato de riesgo de esta pasada, y no va de AI:** el regulador chino **multó a Trip.com
Group con 763 M$ por infracción antimonopolio** (julio de 2026). 🔑 **Es la primera sanción de nueve
cifras sobre un actor de viaje que esta KB registra en cualquier región, y su materia es POSICIÓN DE
MERCADO, no modelo.** Esta KB llevaba trece pasadas mapeando el riesgo regulatorio del vertical como
*riesgo de AI* —AI Act en EMEA, marco federal en NA, hueco declarado en APAC y LATAM— y la única
sanción grande efectivamente impuesta es de **competencia**. 📌 **Para un encargo con una OTA o un
agregador, la pregunta que precede a «¿cumple el AI Act?» es «¿qué cuota tiene en su canal?».**
⚠️ Titular de prensa sectorial (PhocusWire); `www.phocuswright.com` **no resuelve desde este entorno
de ingesta — sexta pasada** (obligación 82).

🔴 **Y la cifra que más se va a citar esta pasada, con la reserva que la hace utilizable:**
**Trip.com declara ~400 % interanual de volumen de pedidos asistidos por AI** (datos propios de
TripGenie). **Es un porcentaje de crecimiento sobre una base que no se publica.** 🔑 **Un 400 % sobre
el 0,3 % sigue siendo el 1,5 %, y el único número medido del lado del cierre lleva SIETE pasadas en
< 1–2 % del volumen.** 📌 **Se publica el crecimiento; no se convierte en supuesto de ningún cálculo
de esta KB mientras la base siga sin publicarse.** ⚠️ Fuente del propio proveedor.

🥇🥇 **La cifra de OFERTA más alta que esta KB ha registrado, y su contraste inmediato:**
**79 % de las empresas de viaje APAC usa AI hoy y 97 % planea usarla** (Expedia Group, *Future of
APAC Travel 2026*) — frente a **sólo el 2 % de directivos en EMEA que declara uso GENERALIZADO** de
AI agentic, con **más del 61 % experimentando o escalando**. 🔑 **No se contradicen: «usar» y «uso
generalizado» son preguntas distintas, exactamente como la 112 estableció para el lado de la
demanda con el VERBO de la pregunta.** 📌 **Treinta veces de distancia entre probar y producir es,
literalmente, el mercado del estudio.** ⚠️ Las dos de informe de proveedor.

**El mapa de adopción declarada, consolidado y por región** (cada fila con su verbo, que es lo que
las hace comparables):

| Región | Cifra declarada | **Verbo de la pregunta** | Fuente / reserva |
|---|---|---|---|
| **APAC** | **64 %** viajeros | usa AI *al planificar o durante el viaje* | Booking.com ⚠️ proveedor |
| **APAC** | **79 %** empresas | *usa AI hoy* (97 % planea) | Expedia Group ⚠️ proveedor |
| **EMEA** | **> 50 %** viajeros | *ha usado para planificar o investigar* | Marriott Bonvoy, 22 000 adultos / 11 mercados ⚠️ proveedor |
| **EMEA** | **2 %** directivos | *uso GENERALIZADO* de AI agentic | ⚠️ fuente única |
| **LATAM** | **89 %** encuestados | *familiaridad* con AI | Booking.com / Statista ⚠️ patrocinado |
| **NA** | **~25 %** viajeros | *usa gen-AI para planificar* (×3 entre 2023 y 2025) | Deloitte ⚠️ secundaria |
| **Todas** | **< 1–2 %** del volumen | **RESERVÓ** | Skift — **séptima pasada sin moverse** |

🔑 **La columna del verbo es la que convierte siete cifras incomparables en un mapa: del 89 % que
«conoce» al 1–2 % que «reserva» no hay una contradicción, hay seis preguntas distintas.**

**Tamaño de mercado, lo único nuevo:** **LATAM, AI en turismo, de ~93,7 M$ (2024) a ~372,6 M$
(2029), CAGR 25,9 %** (MarketsandMarkets). ⚠️ Informe de pago, cifra de resumen público.
📌 **Es el mercado más pequeño de los que esta KB ha dimensionado y convive con la familiaridad más
alta del mundo: la demanda está educada y la oferta no ha invertido.**

## Huecos declarados de la pasada 114, en su sitio

- 🔴 **`*.europa.eu` — UNDÉCIMA pasada sin resolver** desde este entorno de ingesta. Todo lo de **EES,
  ETIAS y AI Act** en este fichero es **fuente secundaria**. **Antes de comprometer una fecha con un
  cliente hay que confirmarla contra el sitio oficial.**
- 🔴 **`www.phocuswright.com` — SEXTA pasada**, y es la fuente de cinco de las diez cifras de adopción
  de este fichero. **`camara.leg.br` y `senado.leg.br`** siguen igual: el estado del PL de AI
  brasileño **no se puede verificar aquí**.
- 🔴 **NO se halló regulación de AI específica de viaje en LATAM** (ninguna jurisdicción) **ni en
  APAC fuera de China** (Japón, Singapur, India, Australia). **Se declara en vez de omitirlo: un
  hueco informado es información; el silencio parece cobertura.**
- 🔴 **Las cuatro búsquedas REGIONALES no aportaron ningún repositorio nuevo verificado** —
  `114-P4a`, sellada **NO PUNTUABLE** y confirmada. **Los 62 slugs nuevos de esta pasada salieron
  todos de `search/repositories`, ninguno de las ocho búsquedas obligadas.** 📌 **El canal obligado
  sirve para MERCADO, no para CÓDIGO, y van catorce pasadas midiéndolo.**

## Pasada 114 (2026-12-29) — lectura entre regiones

🥇🥇🥇 **QUIÉN COMPRA esta capa es distinto en cada región, y esta pasada lo cierra con los cuatro
casos a la vista.** La 109 midió *quién despliega*; esta mide *quién paga*:

| Región | Quien despliega, medido esta pasada | Qué cambia en el ciclo de venta |
|---|---|---|
| **NA** | cadena hotelera y OTA (Hilton, Accor+IDeaS, Expedia, Booking) | Caso de negocio por margen; **la carga nueva es de PRUEBA, no de trámite** |
| **EMEA** | el operador de transporte y el organismo de norma | **Protocolo y dato heredado** — pero privacidad (46 %) y coste (42 %) van antes que integración (40 %) |
| **APAC** | la superapp y la OTA regional, que además **publica la capa de agente para terceros** (Fliggy/`flyai`) | Riesgo **de competencia**, no de modelo: 763 M$ de multa |
| **LATAM** | 🔑 **el ESTADO** (PROMPERÚ/`Peru.travel`, Chile) y la superapp (Rappi) | **Pliego público, soberanía del dato, ciclo largo** |

📌 **La consecuencia más accionable: en LATAM el comprador de esta capa es con frecuencia un ente
público de promoción turística, y eso cambia pliego, plazo y requisito de residencia del dato.
Vender ahí con el argumento de margen que funciona en NA es vender el producto equivocado.**

🥇🥇 **Y la lectura de CÓDIGO, que esta pasada mide por primera vez con un estrato independiente:**
de los **62 repositorios nuevos** y **37 con concesión leída**, **el núcleo entero es europeo** —
`hafas-client` + cinco clientes de operador (DB, VBB, ÖBB, NAH.SH), la familia **VDV** completa,
**TOMP-API** y **DATEX II**— **y es ISC/MIT, no copyleft.** 🔑 **Trece pasadas afirmando «el código
del vertical es europeo» desde NeTEx, TRIAS/OJP y OSDM; ahora medido desde un estrato que no
comparte ni una aguja con aquéllos, y sale igual.** 📌 **EMEA es la única de las cuatro regiones
donde el estudio puede construir producto propietario sobre la capa de transporte sin pedir
permiso.**

🔴 **Lo que NINGUNA región aporta, y van catorce pasadas:** una cifra de cierre medida. El < 1–2 %
es un techo reportado, no una serie. **Mientras eso no exista, cualquier proyección —incluida la de
15–50 % en dos años de Phocuswright 2026— se publica como pronóstico y no entra en ningún cálculo.**

### 🔧 Higiene de esta pasada

- ✅ **Las CUATRO regiones reciben bloque fechado**, bajo la única `## Opportunities by region`, con
  sus cuatro `###` y **sin `### Global` y sin sección sólo-LATAM** (comprobado en código).
- ✅ **Cada cifra lleva su fuente y su reserva**; lo que sólo aparece en informe de proveedor va
  marcado ⚠️ y no se presenta como dato establecido.
- ✅ **La serie de ruido `#54` se publica UNA sola vez y en NEGRITA sólo en `agents/trending.md`**;
  aquí y en `intel/trends.md` va sin negrita, como referencia cruzada (`111-D6a`, `112-D7`).
- ✅ **El puntero del final se publica POR CONSTRUCCIÓN, no por afirmación** (`112-M1`): marcador de
  una línea → append → medir sobre el fichero releído → sustituir el marcador por una línea de
  **igual recuento** → **volver a medir**. **Los dos números impresos coinciden, o el instrumento
  aborta.** 🔑 **Y el puntero que la 113 publicó para esta pasada —562 · 4361 · 9077 · 13297 ·
  17959— se verificó EXACTO al leerlo: la racha honesta de desfase cero llega a 14.**
- ✅ **Cero líneas borradas en los ocho ficheros de contenido** (comprobado por la puerta con
  `git diff --numstat`).
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA SEGUNDA pasada sin concesión.** Decenas
  de miles de filas publicadas bajo ninguna. **Bloqueo nombrado, decisión del dueño.**

@@PUNTERO_115@@
"""

previo = open(RUTA, encoding="utf-8").read()
assert MARCADOR not in previo, "ABORTA: el marcador ya existe en el fichero"
open(RUTA, "a", encoding="utf-8").write(BLOQUE)
assert open(RUTA, encoding="utf-8").read().startswith(previo), "ABORTA: no conserva el texto previo"

def fronteras():
    out = []
    for i, l in enumerate(open(RUTA, encoding="utf-8").read().splitlines(), 1):
        for r in REGIONES:
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out.append((r, i))
        if re.match(r'^## Posicionamiento Globant', l): out.append(("Posicionamiento Globant", i))
    return out

f1 = fronteras()
vals = [i for _, i in f1]
LINEA = ("**Puntero regional para la pasada 115** (`### North America` · `### EMEA` · `### APAC` · "
         "`### LATAM` · `## Posicionamiento Globant`), **medido DESPUÉS de este append y sustituido "
         "sin cambiar el recuento de líneas** (`112-M1`): **" + " · ".join(str(v) for v in vals) +
         "** — comprobado volviendo a medir, en `pasada114_insercion_market_eof.json`.")
txt = open(RUTA, encoding="utf-8").read()
n_antes = len(txt.splitlines())
txt = txt.replace(MARCADOR, LINEA)
assert MARCADOR not in txt
open(RUTA, "w", encoding="utf-8").write(txt)
n_despues = len(open(RUTA, encoding="utf-8").read().splitlines())
assert n_antes == n_despues, f"ABORTA: la sustitucion cambio el recuento {n_antes} -> {n_despues}"
f2 = fronteras()
assert f1 == f2, f"ABORTA: las fronteras se movieron\n  antes={f1}\n  despues={f2}"
json.dump({"medido_tras_append_con_marcador": [i for _, i in f1],
           "re_medido_tras_sustituir": [i for _, i in f2], "coinciden": f1 == f2,
           "lineas_antes_de_sustituir": n_antes, "lineas_despues": n_despues,
           "puntero_115": [i for _, i in f2],
           "puntero_que_la_113_publico_para_la_114": [562, 4361, 9077, 13297, 17959],
           "desfase_del_puntero_heredado": 0,
           "racha_honesta_de_desfase_cero": 14,
           "arreglo_112-M1": "marcador de una linea -> append -> medir -> sustituir con IGUAL "
                             "recuento -> volver a medir; el instrumento aborta si no coinciden",
           "medido_como": "re.match sobre el fichero RELEIDO (103-D10), nunca sumando lineas"},
          open("compose/pasada114_insercion_market_eof.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"=== puntero medido : {[i for _,i in f1]}")
print(f"=== puntero re-medido: {[i for _,i in f2]}  COINCIDEN={f1==f2}")
print(f"=== {RUTA}: {len(previo.splitlines())} -> {n_despues} lineas; sustitucion sin cambiar recuento")
