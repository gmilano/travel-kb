#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 100 (travel).

OBLIGACION 85 (`88-D4`): LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL INSERTADOR,
EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. No se hereda del puntero (`92-D5`).
Obligacion 113 (`93-D7`): guarda de idempotencia anclada a CABECERA PROPIA.
🔴 `99-D8`: el puntero se publica MEDIDO DESPUES de la escritura, y la quinta
   frontera es el FIN del bloque, no el inicio.

🔴 VOCABULARIO DE REGION CERRADO: North America · EMEA · APAC · LATAM · Global.
   `Global` NO recibe insercion y `### Global` NO debe existir en el bloque.

🥇 Y ESTA PASADA ROMPE, POR PRIMERA VEZ EN CUATRO, LA DECLARACION DE "SIN CORTE
   REGIONAL DEL PLANO PRINCIPAL": la **EUPL** es la unica familia de licencia que
   SI trae region, y la recuperacion de version de `100-P2` produjo **5 celdas
   EUPL, las 5 resueltas a EUPL-1.2 y las 5 de organismos publicos de la UE**.
"""
import re, sys

P = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
CAB = "### Añadido pasada 100 (2026-12-29)"

TEXTO = {
"North America": """
### Añadido pasada 100 (2026-12-29) — **la región se sigue midiendo en PRENSA, y lo que esta pasada aporta es una REGLA DE DILIGENCIA con número: el 95 % de una familia desnuda se puede versionar leyendo el fichero**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios,
decimoséptima pasada consecutiva**):

| qué | cifra | fuente |
|---|---|---|
| uso de AI generativa en planificación, 2023 → 2025 | **se triplicó**, liderado por millennials | Deloitte |
| reservas referidas por AI sobre el volumen de los mayores actores | **< 1–2 %** | Skift |
| previsión de billetes aéreos reservados por agentes a dos años | **15–50 %** | Phocuswright 2026 — ⚠️ **proyección, no resultado medido** |
| marco federal de AI | **recomendaciones legislativas de la Casa Blanca, marzo de 2026** | AltexSoft |
| foco declarado del regulador | **no discriminación en PRECIO, ASIENTO y PRIORIZACIÓN DE ATENCIÓN** | prensa sectorial — ⚠️ **[sin verificar]** |

📌 **Lo accionable para un engagement en esta región, y es nuevo:**
- 🥇🥇 **UNA FILA QUE DICE «Apache» NO PERMITE FIRMAR NADA, Y ARREGLARLO CUESTA UNA LECTURA.** Esta pasada tomó
  los **60 repositorios** citados en las **95 celdas** que publican una familia **sin versión** y les leyó la
  versión en sus propios bytes: **57 de 60 (95,0 %) resueltos**, **83 de 87 filas corregibles**. **29 son
  `Apache-2.0`, 11 `GPL-3.0`, 4 `AGPL-3.0`, 4 `MPL-2.0`, 1 `BSD-3-Clause`.** 🔑 **Para diligencia esto importa
  en la dirección cara: `GPL-2.0` y `GPL-3.0` son INCOMPATIBLES entre sí, y `-only` contra `-or-later` cambia
  quién puede relicenciar.** **11 filas que decían `GPL` son `GPL-3.0`: recíproca fuerte, y ahora nombrada.**
- 🥇 **Y LA CLÁUSULA DE UNA BSD NO ESTÁ EN SU TÍTULO.** `digitalbazaar/jsonld.js` publicaba `BSD` a secas y es
  **BSD-3-Clause**, leído **contando las condiciones numeradas y detectando la cláusula de no-endoso** — un
  canal estructural, distinto del de título. 🔴 **`BSD` a secas cubre desde 2-Clause (permisiva) hasta 4-Clause
  (con cláusula de publicidad, incompatible con la GPL).**
- 🔴 **HUECO DECLARADO, Y ES EL PROPIO DE ESTA PASADA:** el plano es **integridad de huellas y versión de
  licencia**, y **ni un `rstrip()` ni un título de licencia traen código de país.** De las **30** afirmaciones
  re-comprobadas, **ninguna** se asigna a esta región por su huella. **Lo que esta pasada aporta aquí es de
  inventario y sirve igual en las cuatro** — con **una excepción medida, y es de EMEA, no de aquí** (ver
  `### EMEA`).
- 🔴 **La consulta regional no devolvió ni un repositorio por decimoséptima vez.** Se declara, no se rellena.
""",
"EMEA": """
### Añadido pasada 100 (2026-12-29) — 🥇🥇🥇 **LA EXCEPCIÓN QUE ROMPE CUATRO PASADAS DE «EL PLANO PRINCIPAL NO TIENE CORTE REGIONAL»: la EUPL es la única familia de licencia que SÍ trae región, y esta pasada resolvió cinco**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| viajeros EMEA que han usado AI para planificar o investigar | **>50 %** (~22.000 viajeros, 11 mercados) | Marriott Bonvoy, *Ticket to Travel 2026* |
| abiertos a reservar alojamiento con AI en el futuro | **50 %** | ídem |
| barreras citadas por hoteleros | privacidad/seguridad **46 %** · coste **42 %** · integración con heredados **40 %** | ídem |
| financiación de startups de AI de viaje en Europa, 9M 2026 | **158 M USD**, **>20 %** del capital riesgo europeo revelado | Skift |
| despliegues nombrados | **Accor** con IDeaS G3 · **Finnair**, primera aerolínea con *Native Order* sobre Nevio | prensa sectorial |
| marco regulatorio | **EU AI Act, camino de plena aplicación** | — |

### 🥇🥇🥇 El hallazgo regional de esta pasada: **la licencia que trae región**

Cuatro pasadas seguidas esta KB ha sellado, **antes de medir**, que su plano principal **no tiene corte
regional**: una huella sha256 no trae país, ni un SPDX, ni un `REUSE.toml`, ni un `rstrip()`. **Esta pasada
encontró la excepción, y no la buscaba.**

Al devolver la versión a las 95 celdas de familia desnuda (`100-P2`), **5 resolvieron a `EUPL-1.2`** — y la
**European Union Public Licence es, por construcción, un instrumento de la UE**. Las cinco, sin excepción, son
**organismos públicos europeos o sus contratistas**:

| repositorio | versión leída | ruta | quién publica |
|---|---|---|---|
| [`eurostat/eurostat-map`](https://github.com/eurostat/eurostat-map) | **EUPL-1.2** | `master/LICENSE`, 14.147 B | Eurostat (Comisión Europea) |
| [`es-ine/mcp`](https://github.com/es-ine/mcp) | **EUPL-1.2** | `main/LICENSE.md`, 14.167 B | **INE de España** |
| [`gematik/api-ncpeh`](https://github.com/gematik/api-ncpeh) | **EUPL-1.2** | `master/LICENSE`, 13.828 B | **gematik, Alemania** (sanidad digital) |
| [`tmfg/digitraffic-road`](https://github.com/tmfg/digitraffic-road) | **EUPL-1.2** | `master/LICENSE.txt`, 13.827 B | **Fintraffic, Finlandia** |
| [`datex2-tools/datex2-xml2json`](https://github.com/datex2-tools/datex2-xml2json) | **EUPL-1.2** | `main/LICENSE.md`, 13.818 B | ecosistema **DATEX II** (norma europea de tráfico) |

🔑 **La inferencia va en una sola dirección y se declara así:** ver EUPL **implica** origen UE con altísima
probabilidad; **NO verla no implica nada.** 🔴 **No es un clasificador de región — es un indicio con una cola
muy limpia**, y el resto del corpus sigue sin corte regional.
📌 **Y lo accionable:** las cinco estaban publicadas en esta KB como **`EUPL` a secas**. **La EUPL-1.1 y la
EUPL-1.2 difieren en el artículo de compatibilidad y en la lista de licencias con las que se puede combinar**;
para un engagement con sector público europeo, **«EUPL» sin versión no permite decidir si se puede combinar con
AGPL-3.0, y la 1.2 sí la admite.** **Cinco filas corregidas nombrándolas.**
- 🔴 **Nótese el tamaño como observable secundario, NO como identificador** (obligación 22): las cinco pesan
  entre **13.818 y 14.167 B** y **ninguna coincide con otra**. **El par (bytes, hash) no identifica la licencia.**
""",
"APAC": """
### Añadido pasada 100 (2026-12-29) — **la región con la adopción empresarial más alta medida, y la única con una sanción regulatoria de nueve cifras sobre un actor de viajes**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| viajeros APAC que usan AI al planificar o durante el viaje | **64 %** | Booking.com vía Skift, abril de 2026 |
| empresas de viaje de APAC que **ya** usan AI | **79 %**, y **97 %** planean usarla | Expedia, *Future of APAC Travel 2026* |
| frenos declarados por esas empresas | **35 %** señala **sistemas heredados** | ídem |
| 🔴 sanción antimonopolio | **763 M USD a Trip.com Group** | regulador de mercado de China vía PhocusWire, julio de 2026 |
| serie previa comparable | **39 %** usaba AI para investigar y planificar | Phocuswright 2025 |

🔑 **La brecha entre 79 % de empresas usando AI y 64 % de viajeros usándola es la inversa de la de North
America**, donde el consumidor va por delante de la reserva real (**<1–2 %** de reservas referidas). ⚠️ **Las
dos cifras vienen de encuestas de proveedor con muestras distintas: la comparación es direccional, no métrica.**

📌 **Lo accionable para un engagement en esta región:**
- 🥇 **El único repositorio de esta pasada con origen APAC identificable y versión recuperada es
  [`Trip-com-Group/trip-deals-plugin`](https://github.com/Trip-com-Group/trip-deals-plugin)**, que publicaba
  **`Apache`** a secas y es **`Apache-2.0`** (`main/LICENSE`, 11.358 B). 🔑 **Para integrar con un actor que
  acaba de recibir una sanción antimonopolio de nueve cifras, que su plugin sea Apache-2.0 —con su concesión
  expresa de patentes— no es un detalle de cumplimiento: es la diferencia entre poder y no poder redistribuir.**
- 🔴 **`35 %` de sistemas heredados es la cifra que más se parece a un encargo de estudio**, y coincide con el
  **40 %** que EMEA declara por la misma causa. **Dos regiones, dos encuestas, el mismo cuello de botella.**
- 🔴 **La consulta regional no devolvió ni un repositorio.** Se declara, no se rellena.
""",
"LATAM": """
### Añadido pasada 100 (2026-12-29) — **la región donde el Estado publica el asistente y el repositorio no aparece: adopción declarada alta, inventario abierto nulo, y esta pasada mide el sesgo que lo haría invisible**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| mercado de AI en turismo LATAM | **93,7 M USD (2024) → 372,6 M USD (2029)**, CAGR **25,9 %** | MarketsandMarkets — ⚠️ **previsión de proveedor, [sin verificar]** |
| familiaridad declarada con AI | **89 %**, la más alta del mundo | estudio **patrocinado por Booking.com** — ⚠️ **[sin verificar]** |
| despliegues **de Estado** nombrados | **Perú**: asistente de viaje AI integrado en `Peru.travel` (MINCETUR/PROMPERÚ) · **Chile**: asistente en *Travel App* | prensa sectorial |
| plataformas privadas | **Rappi** (fidelidad, personalización, AI) | ídem |
| 🔴 regulación de AI específica de viajes | **NINGUNA ENCONTRADA** | — |

🔴 **EL HUECO REGULATORIO SE ESCRIBE, NO SE RELLENA.** Las fuentes de esta pasada **no devuelven ni una norma
de AI aplicada a viajes en LATAM**. Lo único que aparece es el **EU AI Act** como referencia externa. **Un
hueco informado es información; el silencio parece cobertura.** 📌 **Lo que haría falta para cerrarlo está
nombrado desde pasadas anteriores: la ley de AI de Brasil, los marcos de México y Chile, y la protección al
consumidor en reservas** — **ninguna de las ocho consultas obligadas de esta pasada las alcanza.**

### 🔴 Y el sesgo que esta pasada SÍ midió, que es de método y afecta a esta región más que a ninguna

La sonda de pertenencia de esta KB decide que un repositorio es de la industria si una palabra de dominio
aparece **en el slug**. Esta pasada encontró el contraejemplo con el único repositorio nuevo de las ocho
consultas: [`imcody/ASP.NET-MVC-Customer-Billing-Management`](https://github.com/imcody/ASP.NET-MVC-Customer-Billing-Management)
**no tiene ni una palabra de dominio en su nombre** y es, por su propio README, *«CRM, Ticketing, Billing,
Accounts & Payroll software for Retail & Business Travel Agencies»* **con integración Amadeus / Galileo /
Sabre**. 🔑 **La regla `pertenece()` lo clasifica `FUERTE = False` y la sonda de ruido lo habría descartado.**

🔴 **Por qué esto es LATAM y no una nota general:** el corpus de esta KB declara su deuda de idioma en
**castellano y portugués** (`99-D2`), y **un back-office de agencia publicado por un equipo hispanohablante
rara vez se llama `travel-*`: se llama `facturacion-*`, `gestion-*`, `reservas-*` o, como éste, por su stack.**
**El filtro que mira el slug en inglés es exactamente el que vuelve invisible al inventario de esta región**, y
eso **no** es lo mismo que que no exista. ⚠️ **Medido como mecanismo sobre UN caso, no como tasa: no se sabe
cuántos repositorios de la región pierde, y declararlo cuantificado sería inventarlo.**
""",
}

src = open(P, encoding="utf-8").read()
lineas = src.split("\n")

# --- guarda de idempotencia ANCLADA A CABECERA PROPIA (93-D7) -------------
ya = [i+1 for i, l in enumerate(lineas) if l.strip().startswith(CAB)]
if ya:
    print(f"🔴 YA INSERTADO: `{CAB}` aparece en {ya}. No se escribe nada.")
    sys.exit(0)
sueltas = sum(1 for l in lineas if "pasada 100" in l)
print(f"  📌 la cadena suelta `pasada 100` aparece {sueltas} vez/veces ANTES de "
      f"escribir un byte (la guarda NO se ancla a ella: `93-D7`)")

anclas = [i+1 for i, l in enumerate(lineas) if l.strip() == "## Opportunities by region"]
assert len(anclas) == 1, f"`## Opportunities by region` aparece {len(anclas)} veces"
ini = anclas[0]
fin = next((i+1 for i, l in enumerate(lineas) if i+1 > ini and re.match(r'^## (?!#)', l)),
           len(lineas))

medidas = {}
for r in REGIONES:
    idx = [i+1 for i, l in enumerate(lineas) if l.strip() == f"### {r}"]
    assert len(idx) == 1, f"`### {r}` aparece {len(idx)} veces, debe ser 1"
    medidas[r] = idx[0]
assert not [l for l in lineas if l.strip() == "### Global"], \
    "🔴 `### Global` NO debe existir: no es un cajon de sastre"

print("\n  FRONTERAS MEDIDAS EN EL FICHERO VIVO (obligacion 85), no heredadas:")
for r in REGIONES:
    print(f"    ### {r:<16} linea {medidas[r]}")
print(f"  bloque `## Opportunities by region`: lineas {ini}..{fin-1}")
print(f"  total de lineas ANTES de escribir: {len(lineas)}")

# 🔴 `99-D8`: la QUINTA frontera es el FIN del bloque, no el inicio.
PUNTERO_99 = [562, 3984, 8221, 12034, 16181]
vivas = [medidas[r] for r in sorted(REGIONES, key=lambda x: medidas[x])] + [fin]
print(f"\n  🥇 DESFASE contra el puntero que la 99 dejo MEDIDO DESPUES de su escritura:")
print(f"     la 99 declaro: {PUNTERO_99}")
print(f"     medido vivo:   {vivas}")
desf = [v-p for v, p in zip(vivas, PUNTERO_99)]
print(f"     desfase:       {desf}")
if all(d == 0 for d in desf):
    print("     ✅ CERO EN LAS CINCO, Y ESTA VEZ ES UN CERO REAL: la 99 midio DESPUES de")
    print("        escribir, asi que no puede ser el cero espurio de la 98 (`99-D8`).")

fines, orden = {}, sorted(REGIONES, key=lambda r: medidas[r])
for i, r in enumerate(orden):
    sig = medidas[orden[i+1]] if i+1 < len(orden) else fin
    fines[r] = sig - 1

for r in sorted(REGIONES, key=lambda x: -medidas[x]):
    corte = fines[r]
    while corte > medidas[r] and lineas[corte-1].strip() == "":
        corte -= 1
    bloque = TEXTO[r].rstrip("\n").split("\n")
    lineas[corte:corte] = bloque
    print(f"  insertadas {len(bloque)} lineas al final de `### {r}` (tras {corte})")

open(P, "w", encoding="utf-8").write("\n".join(lineas))
print(f"\n  ESCRITO {P}: {len(lineas)} lineas (antes {len(src.split(chr(10)))})")

# --- puntero para la 101: MEDIDO DESPUES de escribir (`99-D8`) -----------
nl = open(P, encoding="utf-8").read().split("\n")
m2 = {r: [i+1 for i, l in enumerate(nl) if l.strip() == f"### {r}"][0] for r in REGIONES}
ini2 = [i+1 for i, l in enumerate(nl) if l.strip() == "## Opportunities by region"][0]
fin2 = next((i+1 for i, l in enumerate(nl) if i+1 > ini2 and re.match(r'^## (?!#)', l)), len(nl))
post = [m2[r] for r in sorted(REGIONES, key=lambda x: m2[x])] + [fin2]
print(f"\n  🔴 PUNTERO PARA LA 101, MEDIDO **DESPUES** DE LA INSERCION (`99-D8`):")
print(f"     {' · '.join(str(x) for x in post)}")
