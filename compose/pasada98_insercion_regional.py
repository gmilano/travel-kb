#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 98 (travel).

OBLIGACION 85 (`88-D4`): LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL INSERTADOR,
EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. No se hereda del puntero (`92-D5`).
Obligacion 113 (`93-D7`): guarda de idempotencia anclada a CABECERA PROPIA.

🔴 VOCABULARIO DE REGION CERRADO. `Global` NO recibe insercion: no es un cajon
   de sastre.
🔴 Y SE DECLARA LO QUE ESTA PASADA NO PUEDE HACER, SELLADO ANTES DE MEDIR
   (seccion 3 del sobre): un identificador SPDX NO TRAE CODIGO DE PAIS, igual
   que un `REUSE.toml` no lo traia en la 97. Segunda pasada consecutiva sin
   corte regional del plano principal. Se DECLARA region por region.
"""
import re, sys

P = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]

TEXTO = {
"North America": """
### Añadido pasada 98 (2026-12-29) — **la región donde el regulador ya nombró QUÉ mirar, y el plano de licencias de esta pasada no la distingue**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios, decimoquinta pasada consecutiva**):

| qué | cifra | fuente |
|---|---|---|
| uso de AI generativa en planificación, 2023 → 2025 | **se triplicó**, liderado por millennials | Deloitte |
| reservas referidas por AI sobre el volumen de los mayores actores | **< 1–2 %** | Skift |
| previsión de billetes aéreos reservados por agentes a dos años | **15–50 %** | The Phocuswright Conference 2026 — ⚠️ **proyección de conferencia, no resultado medido** |
| marco federal de AI | **recomendaciones legislativas de la Casa Blanca, marzo de 2026** | — |
| 🆕 **foco declarado del regulador norteamericano** | **no discriminación en PRECIO, ASIGNACIÓN DE ASIENTO y PRIORIZACIÓN DE ATENCIÓN** | prensa sectorial — ⚠️ **[sin verificar]**: encuadre de la fuente, no una norma confirmada |

🔑 **Lo que esta pasada añade a la lectura de la región es el OBJETO del escrutinio, no su volumen.** Las cifras
de adopción son las de la 97 y no se han movido. **Lo nuevo es que el foco regulatorio se nombra sobre tres
decisiones concretas de un motor de reservas** —precio, asiento, cola de atención— que son exactamente las tres
que un agente automatiza primero.

📌 **Lo accionable para un engagement en esta región:**
- 🥇 **Si el escrutinio cae sobre precio/asiento/atención, la pregunta de arquitectura es la TRAZABILIDAD de la
  decisión, no la del modelo.** Un sistema que no puede reconstruir por qué asignó un asiento no se audita
  aunque el modelo sea explicable.
- 🔴 **HUECO DECLARADO, Y ES EL PROPIO DE ESTA PASADA:** el plano de licencias **no tiene atribución regional**
  —un identificador SPDX no trae código de país— y **el sobre lo selló antes de medir.** De los **92** slugs de
  `98-M4` **ninguno** se puede asignar a esta región por su licencia. Lo que esta pasada aporta aquí **no es
  regional: es de inventario**, y sirve igual en las cuatro.
- 🔴 **Y la consulta regional no devolvió ni un repositorio por decimoquinta vez.** El sustrato de código de
  esta región ya está en `repos/foundations.md` y **no se renueva por esta vía.** Se declara, no se rellena.
""",
"EMEA": """
### Añadido pasada 98 (2026-12-29) — **la serie de adopción por fin tiene DOS PUNTOS, y el PR corto que esta pasada recomienda cambia otra vez**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| 🥇 **viajeros EMEA que usan AI para planificar — DOS PUNTOS** | **~50 % hoy, desde 26 % hace dos años** (~22.000 viajeros) | Marriott Bonvoy, *Ticket to Travel 2026* |
| lectura alternativa, otra metodología | **42 %** usan AI para itinerario | Simon-Kucher |
| barreras citadas por hoteleros | privacidad/seguridad **46 %** · coste **42 %** · integración con heredados **40 %** | Marriott Bonvoy |
| financiación de startups de AI de viaje en Europa, 9M 2026 | **158 M USD** — **> 20 %** del capital riesgo europeo revelado | Skift |
| 🆕 primer pedido nativo de una aerolínea | **Finnair, primera del mundo con un Native Order sobre Nevio** | prensa sectorial |
| 🆕 AI de revenue management a escala | **Accor con IDeaS** | ídem |
| regulación | **EU AI Act camino de aplicación plena** | — |

🔑 **La 97 publicó «> 50 %» como una fotografía; la misma fuente da ahora el PUNTO ANTERIOR: 26 % hace dos
años.** Es la diferencia entre una cifra y una **serie**, y esta KB lleva desde la 92 sosteniendo que *la serie,
no la fotografía* es lo que se puede defender. **Casi el doble en dos años, sobre la misma metodología y el
mismo panel.**

📌 **Lo accionable:**
- 🥇 **El PR corto de esta región cambia por tercera pasada, y ahora es más barato que nunca: AÑADIR LA FAMILIA
  QUE FALTA AL LECTOR, NO UN FICHERO AL REPOSITORIO.** Medido esta pasada: **`Etalab-2.0`, `CC-BY-3.0-IGO`,
  `EUPL-1.1` y `OLFL-1.3` —las cuatro europeas— son familias que las tablas de ESTA KB ya publican y que su
  propio lector NO resolvía** (`98-D5`). 🔴 **Antes de pedirle a un tercero que declare su licencia, hay que
  saber leer la que ya declaró.**
- 🔴 **El contraejemplo europeo de la 97 SIGUE EN PIE Y AHORA ESTÁ CONFIRMADO POR NORMALIZACIÓN:**
  [datex2-tools/datex2-xml2json](https://github.com/datex2-tools/datex2-xml2json) declara **OSL-2.1** en
  `LICENSE.md` y **EUPL-1.2** en `pyproject.toml`, y **es uno de los 5 que SOBREVIVEN a la normalización**: no
  es ruido de grafía, son dos copyleft de familias distintas. **No se incorpora sin preguntar al autor.**
  📌 Y la API de GitHub publica sólo **`EUPL-1.2`** sobre ese repositorio: **elige una de las dos y no dice que
  eligió.**
- 🔴 **Hueco declarado:** la fragmentación de 54 países sigue sin abaratarse, y el plano de esta pasada **no
  reparte por región** (ver el hueco declarado en North America).
""",
"APAC": """
### Añadido pasada 98 (2026-12-29) — **el comprador sigue por delante del viajero, y el canal de exportación tiene por fin una dirección nombrada**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| empresas de viaje APAC que **ya** usan AI | **79 %** · **97 %** planea usarla | Expedia, *Future of APAC Travel 2026* |
| viajeros APAC que usan AI al planificar o en viaje | **64 %** | Booking.com |
| 🔴 **el único acto regulatorio DURO del año en el vertical mundial** | **multa de 763 M USD a Trip.com Group** por antimonopolio | PhocusWire — 📌 la cifra aparece **sólo en titular** en las fuentes alcanzables hoy; **se vuelve a marcar como pendiente de la resolución original** |
| 🆕 **dirección del canal de exportación** | las plataformas chinas posicionan **contenido, pagos, alianzas y ahora reserva por AI** **para exportar a APAC primero** | Phocuswright |
| 🆕 superapps | entran en viaje desde comercio, reparto y mensajería | prensa sectorial |
| lectura del analista regional | el uso de AI en viaje es **«una progresión natural»**, no una ruptura | Phocuswright |

🔑 **La brecha que define la región se mantiene y sigue yendo al revés que en el resto del mundo: la EMPRESA
(79 %) va por delante del VIAJERO (64 %).** En las otras tres regiones el viajero va primero. **Aquí el
comprador ya compró, y lo que falta es ejecución.**

🥇 **Y lo nuevo es la DIRECCIÓN:** que el canal chino exporte *a APAC primero* convierte la región en el banco
de pruebas de la reserva agentic antes que EMEA o North America. **Para un estudio eso cambia el orden de la
hoja de ruta, no su contenido.**

📌 **Lo accionable:**
- **La puerta de entrada declarada sigue siendo la misma y sigue sin conceder nada:** Fliggy publicó su skill
  `flyai`, y [yealexchen/flyai](https://github.com/yealexchen/flyai) **no resolvió licencia en 34 rutas,
  decimonovena medición**, mientras los agregadores lo siguen publicando como MIT. 🔴 **Esta pasada lo vuelve a
  medir dentro de `98-M3` (existe) y fuera de `98-M4` (no concede): las dos cosas a la vez. No se importa.**
- 🔴 **Hueco declarado, quinta pasada:** no hay reglas de AI **específicas de APAC** en las fuentes alcanzables
  desde este entorno, sólo **casos de aplicación**. **No se rellena con el AI Act, que es de otra
  jurisdicción.**
""",
"LATAM": """
### Añadido pasada 98 (2026-12-29) — **la región gana su primer actor privado nombrado, y la fecha que la 97 dejó [sin verificar] queda fijada**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| 🥇 **familiaridad con la AI: LATAM lidera el mundo** | **89 %** | Booking.com (patrocinado), vía Statista |
| mercado de AI en turismo de LATAM | **CAGR 25,9 %** (2024→2029) | MarketsandMarkets — ⚠️ **[sin verificar]**, previsión de proveedor |
| 🥇 primer asistente conversacional oficial de un Estado sudamericano | **Peru.travel, 7 de abril de 2026** (MINCETUR + PROMPERÚ) | — **la fecha exacta queda fijada esta pasada** |
| ✅ **Chile — la 97 lo marcó [sin verificar] y ahora tiene fecha y alcance** | **Chile Travel App, septiembre de 2026**: AI, geolocalización y personalización | prensa sectorial |
| 🆕 **primer actor PRIVADO regional nombrado** | **Rappi** construye viaje sobre **fidelización, personalización y AI** | PhocusWire, enero de 2026 |
| dónde ve el analista el valor temprano | **la capa HUMANA**, no la automatización | Phocuswright 2026 |
| fricción | LATAM entre las regiones con **mayor preocupación por fraude en pagos** | — |

🔑 **Tres pasadas describiendo LATAM como «el Estado comprando» y esta añade la otra mitad: un actor privado
regional con distribución propia.** Rappi no es una OTA: es fidelización y pagos con viaje encima, que es
exactamente la forma que esta KB lleva nombrando desde la tendencia 2 (*el merchant of record es la decisión de
arquitectura*). 🔴 **Y la lectura del analista va en contra del discurso agentic: el valor temprano está en la
capa humana.** Se publica porque contradice la dirección de las otras tres regiones, no a pesar de ello.

📌 **Lo accionable, y la deuda que esta pasada SÍ puede pagar en parte:**
- 🥇 **El plano fiscal con raíz LATAM sigue siendo lo mejor medido y esta pasada lo CONFIRMA POR
  NORMALIZACIÓN:** [wmixvideo/nfe](https://github.com/wmixvideo/nfe) devolvía **dos** valores
  (`Apache License, Version 2.0` en `pom.xml` y `Apache-2.0` en `LICENSE`) y **al normalizar es UNA sola
  licencia: `Apache-2.0`**. **Permisivo, usable, sin letra pequeña — y la duplicidad era de grafía, no de
  permiso.**
- 🔴 **LO NUEVO Y CARO PARA LA REGIÓN:** [prhost/fnrh-sdk](https://github.com/prhost/fnrh-sdk) —SDK de la
  **Ficha Nacional de Registro de Hóspedes** brasileña— **declara `proprietary` en su `composer.json`**, y
  **`lyestarzalt/x-dispatch` declara `PROPIETARIA` en `LICENSE` y `UNLICENSED` en `package.json`**. 🔑 **Un
  recuento ingenuo lee ese segundo caso como "dos licencias"; tras el paso 3 de `Patrón 125` son DOS
  DECLARACIONES DE AUSENCIA y CERO licencias.** Son **estados opuestos archivados juntos**, y para un estudio
  la diferencia es «pedir permiso» contra «no hay a quién pedírselo».
- ⚠️ **LA DEUDA DE `retail` ESTÁ PAGADA EN EL LECTOR DE `travel` Y SE VERIFICA POR FIXTURA ESTA PASADA:**
  `PROPIETARIO`, `PROPIETARIA` y `TODOS LOS DERECHOS RESERVADOS` resuelven a `AUSENCIA:PROPIETARIA` con test
  propio. 🔴 **Sigue siendo SÓLO el de `travel`, undécima pasada de flota.** Sin el español, **`fnrh-sdk` y
  `x-dispatch` habrían caído en «desconocido» y el sesgo PARECE un fallo de descarga.**
- 🔴 **LA NOMINACIÓN 7 DE LA 96 (un artefacto CON atribución regional para LATAM) SIGUE SIN TOCARSE, TERCERA
  PASADA, Y SIN EXCUSA NUEVA.** El plano de esta pasada es de licencias y **las licencias no tienen país**.
  **Mientras no se mida otro artefacto, LATAM se contesta con prensa y con los dos repos de arriba.**
""",
}

src = open(P, encoding="utf-8").read()
lineas = src.split("\n")

propias = [i for i, l in enumerate(lineas)
           if re.match(r'^### Añadido pasada 98 \(2026-12-29\) — ', l)]
if propias:
    print(f"ABORTA: la cabecera propia ya existe en {[i+1 for i in propias]}")
    sys.exit(1)
sueltas = src.count("pasada 98")
print(f"  📌 la cadena suelta `pasada 98` aparece {sueltas} vez/veces ANTES de "
      f"escribir un byte (la guarda NO se ancla a ella: `93-D7`)")

anclas = [i + 1 for i, l in enumerate(lineas)
          if l.strip() == "## Opportunities by region"]
assert len(anclas) == 1, f"`## Opportunities by region` aparece {len(anclas)} veces"
ini = anclas[0]
fin = next((i + 1 for i, l in enumerate(lineas)
            if i + 1 > ini and re.match(r'^## (?!#)', l)), len(lineas))

medidas = {}
for r in REGIONES:
    idx = [i + 1 for i, l in enumerate(lineas) if l.strip() == f"### {r}"]
    assert len(idx) == 1, f"`### {r}` aparece {len(idx)} veces, debe ser 1"
    medidas[r] = idx[0]
assert not [l for l in lineas if l.strip() == "### Global"], \
    "🔴 `### Global` NO debe existir: no es un cajon de sastre"

print("\n  FRONTERAS MEDIDAS EN EL FICHERO VIVO (obligacion 85), no heredadas:")
for r in REGIONES:
    print(f"    ### {r:<16} linea {medidas[r]}")
print(f"  bloque `## Opportunities by region`: lineas {ini}..{fin-1}")
print(f"  total de lineas ANTES de escribir: {len(lineas)}")

fines, orden = {}, sorted(REGIONES, key=lambda r: medidas[r])
for i, r in enumerate(orden):
    sig = medidas[orden[i + 1]] if i + 1 < len(orden) else fin
    fines[r] = sig - 1

for r in sorted(REGIONES, key=lambda x: -medidas[x]):
    corte = fines[r]
    while corte > medidas[r] and lineas[corte - 1].strip() == "":
        corte -= 1
    bloque = TEXTO[r].rstrip("\n").split("\n")
    lineas[corte:corte] = bloque
    print(f"  insertadas {len(bloque)} lineas al final de `### {r}` (tras {corte})")

open(P, "w", encoding="utf-8").write("\n".join(lineas))
print(f"\n  ESCRITO {P}: {len(lineas)} lineas (antes {len(src.split(chr(10)))})")
