#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Appendea al EOF de `intel/market.md` el addendum, la lectura entre regiones, la higiene y el
PUNTERO para la 113. CERO RED.

🔴 ARREGLO DE `112-M1`: el puntero NO se escribe y luego se mide. Se appendea con un MARCADOR de
   una sola linea, se MIDE el fichero releido, se SUSTITUYE el marcador por las cifras (misma
   linea, mismo recuento de lineas) y se VUELVE A MEDIR para comprobar que no se movio nada.
   Asi el numero publicado es necesariamente post-append, en vez de ser una afirmacion."""
import json, re
RUTA = "intel/market.md"
MARCA = "PUNTERO_113_MARCADOR_DE_UNA_LINEA"

def fronteras(txt):
    out = {}
    for i, l in enumerate(txt.splitlines(), 1):
        m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
        if m: out[m.group(1)] = i
        if re.match(r'^## Posicionamiento Globant\s*$', l): out["FIN"] = i
    return [out["North America"], out["EMEA"], out["APAC"], out["LATAM"], out["FIN"]]

antes = open(RUTA, encoding="utf-8").read()
p_antes = fronteras(antes)

BLOQUE = r"""
## Market size — addendum de la pasada 112 (2026-12-29): la adopción declarada depende del VERBO de la pregunta, y hay un caso con el encuestador fijo

🥇🥇🥇 **Esta pasada añade el control que faltaba.** Desde la pasada 110 esta KB venía diciendo que las cifras
de adopción no son comparables porque los cuestionarios preguntan cosas distintas. Hasta hoy eso era una
inferencia sobre **tres encuestadores distintos**. Ahora hay un caso con el **encuestador fijo**:
**Phocuswright publica en 2026, para EE. UU., 19 % («ha usado gen-AI para planificar al menos un viaje») y
«más de la mitad» («usa AI para planificar, reservar o navegar»).** Mismo instituto, mismo año, mismo país:
**la cifra se triplica según el verbo.**

| Cifra | Fuente | Qué pregunta exactamente | Clase de dato |
|---|---|---|---|
| **91 %** global | Klook *Travel Pulse 2026* (11.000) | «usa AI» — **sobre su propia base de clientes**, mayoría millennials/Gen Z | ⚠️ techo, muestra auto-seleccionada |
| **> 50 %** EE. UU. | Phocuswright, *The AI Surge* | planificar, reservar **o navegar** | ⚠️ secundaria (no verificada) |
| **> 50 %** EMEA | Marriott Bonvoy (22.000, 11 mercados) | «planificar **o investigar**» — base de fidelidad propia | ⚠️ cifra de parte, **con muestra y serie publicadas** |
| **64 %** APAC | Booking.com | al planificar o durante el viaje | ⚠️ cifra de parte |
| **~63 %** APAC | Agoda | «**probable** que la use» | ⚠️ **intención, no uso** |
| **39 %** APAC | Phocuswright | uso declarado | conservadora |
| **30 %** Francia · **19 %** RU · **19 %** EE. UU. · **16 %** Alemania | Phocuswright, *Europe Consumer Travel Report 2026* | 🥇 **la MISMA pregunta en varios países** | ⚠️ secundaria, **pero es la única comparación con instrumento fijo** |
| **89 %** LATAM | patrocinada por Booking.com | «**familiaridad** con AI» | ⚠️ el indicador más blando |
| **< 1–2 %** del volumen | Skift | **reservas efectivamente cerradas vía AI** | 🔑 **el único dato de VOLUMEN, y lleva cinco pasadas sin moverse** |

🔑 **La lectura para una reunión de cliente: el rango 16 %–91 % no mide países ni años, mide preguntas.** Lo
único comparable entre regiones es la fila de Phocuswright Europe (mismo cuestionario) y lo único que mide
dinero es la de Skift. **Todo lo demás se cita con su pregunta pegada o no se cita.**
⚠️ **`www.phocuswright.com` NO RESUELVE desde este entorno de ingesta**, igual que `*.europa.eu` (novena
pasada) y que `camara.leg.br`/`senado.leg.br`: las cifras de Phocuswright entran por prensa sectorial y
**ninguna está verificada contra fuente primaria** (obligación 82). **Es bloqueo de ENTORNO.**

## Pasada 112 (2026-12-29) — lectura entre regiones

1. **El inventario nuevo de esta pasada no tiene región: tiene NORMA.** Las tres capas del documento que viaja
   (`BCBP` = Resolución 792 de IATA, Montreal; `eMRTD` = ICAO 9303, Montreal; `.pkpass` = formato de Apple,
   Cupertino) son **normas de organismos o empresas norteamericanas implementadas por autores dispersos**
   (Polonia, Chequia, Corea, Uzbekistán, España, Reino Unido). 📌 **Se escribe así y no «NA tiene
   inventario»**, igual que en la 111.
2. **La barrera declarada número uno coincide en EMEA y LATAM, y ahora las dos tienen fuente:** integración
   con **sistemas heredados** (40 % de los hoteleros en EMEA; *Expansión* sobre empresas mexicanas en LATAM).
   **Es la venta de un estudio de integración, dicha por el comprador.**
3. **APAC sigue siendo la única región donde la OFERTA va por delante de la demanda** (79 % de empresas contra
   39–91 % de viajeros según quién pregunte).
4. **El emisor público LATAM desplegó antes que casi todo el sector privado de la región (abril de 2026) y
   sigue sin conceder código.** Quinta pasada con la misma asimetría.
5. 🔴 **Ninguna región aporta regulación de AI específica de viaje.** EE. UU./Canadá: no hallada. APAC: no
   hallada, cuarta pasada. LATAM: no hallada, cuarta pasada. EMEA: el AI Act, **no verificable desde aquí**.
   **Cuatro huecos informados, cero ausencias afirmadas.**

### 🔧 Higiene de esta pasada

- 🥇🥇🥇 **`112-M1` — EL PUNTERO REGIONAL SE REFUTA A LA TRECEAVA MEDIDA, Y NO POR DERIVA DEL CORPUS.**
  La 111 publicó `puntero_112 = 562 · 4282 · 8903 · 13048 · **17619**` y escribió, **dentro de este mismo
  fichero**, que *«los valores de arriba son post-append»* y que *«esta pasada lo COMPRUEBA en vez de
  advertirlo»*. **Medido hoy sobre el fichero tal como quedó commiteado en `bcfe15f`: la quinta frontera está
  en la 17625.** Desfase **`0 · 0 · 0 · 0 · 6`**. 🔑 **Las seis líneas que faltan son el párrafo que anuncia
  la comprobación: la 111 midió, después appendeó ese párrafo, y no volvió a medir.** El texto que afirma que
  el número es post-append **es exactamente lo que lo volvió pre-append.** ⇒ `Patrón 174` no estaba
  *mejorado*: estaba **enunciado una línea antes de incumplirse**.
  📌 **Y la pieza que lo cazó es una predicción que esta pasada selló NO PUNTUABLE** (`112-P4b`, obligación
  139, margen 0 tras doce pasadas en cero). **De las cuatro mitades que esta pasada renunció a cobrarse,
  una es el hallazgo.** La racha honesta es **12, no 13.**
  ✅ **Arreglo aplicado aquí y no prometido:** el puntero se appendea como un **marcador de una sola línea**,
  se mide el fichero releído, se **sustituye** el marcador por las cifras sin cambiar el recuento de líneas y
  se **vuelve a medir** para comprobar que nada se movió. El número publicado es post-append **por
  construcción**, no por afirmación.
- ✅ **Las cuatro cabeceras regionales siguen siendo exactamente cuatro y no existe `### Global`** (aserción
  en el insertador; vocabulario cerrado).
- ✅ **La serie de ruido `#52` se publica UNA sola vez, en `agents/trending.md`** (comprobado por conteo en los
  ocho ficheros; `111-D6a` cayó justo ahí).
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA pasada sin concesión.** Decenas de miles de
  filas publicadas bajo ninguna. **Bloqueo nombrado, decisión del dueño.**

**Puntero regional para la pasada 113** (`### North America` · `### EMEA` · `### APAC` · `### LATAM` ·
`## Posicionamiento Globant`), medido con `re.match` sobre el fichero releído DESPUÉS de este append:
PUNTERO_113_MARCADOR_DE_UNA_LINEA
"""
open(RUTA, "a", encoding="utf-8").write(BLOQUE)

medio = open(RUTA, encoding="utf-8").read()
p_post = fronteras(medio)
linea_cifras = ("**" + " · ".join(str(x) for x in p_post) + "** — y la comprobación de que no se movió "
                "nada al sustituir este propio renglón está en `pasada112_insercion_regional.json`.")
nuevo = medio.replace(MARCA, linea_cifras)
assert nuevo.count(linea_cifras) == 1 and MARCA not in nuevo, "ABORTA: la sustitucion no fue unica"
assert len(nuevo.splitlines()) == len(medio.splitlines()), "ABORTA: la sustitucion cambio el recuento"
open(RUTA, "w", encoding="utf-8").write(nuevo)
p_final = fronteras(open(RUTA, encoding="utf-8").read())
print(f"=== fronteras antes del append EOF : {p_antes}")
print(f"=== fronteras tras el append EOF   : {p_post}")
print(f"=== fronteras tras SUSTITUIR cifras: {p_final}  -> {'ESTABLE' if p_final == p_post else '🔴 SE MOVIO'}")
assert p_final == p_post, "ABORTA: sustituir el marcador movio una frontera"

d = json.load(open("compose/pasada112_insercion_regional.json", encoding="utf-8"))
d["112-M1"] = {
 "puntero_publicado_por_la_111": [562,4282,8903,13048,17619],
 "medido_en_el_fichero_commiteado_bcfe15f": [562,4282,8903,13048,17625],
 "desfase": [0,0,0,0,6],
 "causa": "la 111 midio, despues appendeo el parrafo que anuncia la comprobacion (6 lineas) y no "
          "volvio a medir; el texto que afirma que el numero es post-append es lo que lo volvio pre-append",
 "racha_honesta_de_desfase_cero": 12,
 "cazado_por": "112-P4b, sellada NO PUNTUABLE por la obligacion 139",
 "arreglo": "marcador de una linea -> medir -> sustituir sin cambiar el recuento -> volver a medir"}
d["puntero_113"] = p_post
d["comprobacion_post_sustitucion"] = {"tras_append": p_post, "tras_sustituir": p_final,
                                      "estable": p_final == p_post}
json.dump(d, open("compose/pasada112_insercion_regional.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"=== {len(antes.splitlines())} -> {len(open(RUTA,encoding='utf-8').read().splitlines())} lineas")
