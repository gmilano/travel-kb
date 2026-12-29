#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 97 (travel).

OBLIGACION 85 (`88-D4`): LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL INSERTADOR,
EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. No se hereda del puntero (`92-D5`).

Obligacion 113 (`93-D7`): guarda de idempotencia anclada a CABECERA PROPIA, con
assert de coincidencias -- NO a la cadena suelta `pasada 97`, que la 94 publico
como falso positivo. Se DECLARA cuantas veces aparece la suelta antes de escribir.

🔴 Las cuatro regiones van DENTRO del bloque unico `## Opportunities by region`,
una `### Añadido pasada 97` al final de cada `### <Region>`, insertadas DE ABAJO
HACIA ARRIBA para que los indices de las de arriba no se muevan.

🔴 VOCABULARIO DE REGION CERRADO: las cinco del sobre, exactas. Aqui se usan las
cuatro con contenido; `Global` no recibe insercion porque NO es un cajon de
sastre.

🔴 Y SE DECLARA LO QUE ESTA PASADA NO PUEDE HACER: el plano del mapa de licencias
NO TIENE ATRIBUCION REGIONAL -- un `REUSE.toml` no trae codigo de pais -- y el
sobre lo sello ANTES de medir (obligacion 59). Por eso estas cuatro secciones se
escriben con lo que devolvieron las CONSULTAS REGIONALES, y el hueco del plano de
licencias se declara region por region en vez de repartirse a ojo.
"""
import re, sys

P = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]

# Lo que la 96 declaro MEDIDO al cerrar (su puntero, literal). 🔴 NO se usa para
# estimar: se usa para COMPROBAR el desfase y poder declararlo.
DECLARADO_POR_LA_96 = {
    "North America": 562, "EMEA": 3894, "APAC": 8033, "LATAM": 11752,
    "## Posicionamiento Globant": 15771,
}

TEXTO = {
"North America": """
### Añadido pasada 97 (2026-12-29) — **la región donde el agente ya reserva y la cuota sigue por debajo del 2 %**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| reservas referidas por AI sobre el volumen de los mayores actores | **< 1–2 %** | Skift |
| uso de AI generativa en planificación, 2023 → 2025 | **se triplicó**, liderado por millennials | Deloitte, *Travel outlook 2026* |
| reserva hotelera **agentic** de Google | **en pruebas en vivo en EE. UU. desde agosto de 2026** | Skift |
| previsión de billetes aéreos reservados por agentes a dos años | **15–50 %** | The Phocuswright Conference 2026 |
| marco federal de AI | **recomendaciones legislativas de la Casa Blanca, marzo de 2026** — empuja hacia **un estándar federal único** | — |

🔑 **La tenaza que define la región: la capacidad agentic ya está desplegada (Google reservando en vivo) y la
conversión sigue por debajo del 2 %.** Es la misma forma que esta KB lleva registrando desde la primera pasada
—*el viajero planifica con AI y no compra con AI*— **pero ahora el límite ya no es la capacidad.**

📌 **Lo accionable para un engagement en esta región:**
- 🔴 **El estándar federal único es una oportunidad de arquitectura y un riesgo de cronograma.** Un diseño
  multi-jurisdicción construido para la UE **no se amortiza aquí**; uno construido sólo para EE. UU. **no viaja**.
- **Es la región con el comprador más maduro para el tramo que esta KB tiene mejor medido**: datos de
  aeropuertos y rutas. 🥇 **Y esta pasada le quita un bloqueo:**
  [jpatokal/openflights](https://github.com/jpatokal/openflights) (1.693★) **tiene los DATOS en ODbL-1.0 aunque
  su código sea AGPL-3.0**, y la API de GitHub publica sólo `AGPL-3.0`. **Un equipo que filtró por la API lo
  descartó sin motivo.**
- 🔴 **Hueco declarado:** la consulta regional **no devolvió ni un repositorio**, decimocuarta pasada
  consecutiva. **Lo que hay aquí es prensa de conferencia.** El sustrato de código de esta región ya está en
  `repos/foundations.md` y **no se renueva por esta vía.**
""",
"EMEA": """
### Añadido pasada 97 (2026-12-29) — **más de la mitad de los viajeros ya usa AI, y el AI Act entra en aplicación plena mientras el permiso de los datos sigue sin leerse**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| viajeros EMEA que ya usaron AI para planificar o investigar | **> 50 %** (11 mercados, **22.000+** adultos) | Marriott Bonvoy, *Ticket to Travel 2026* |
| de 18–24 años que la usan «todo el tiempo» | **> 70 %** | ídem |
| de 55–64 años | **29 %**, desde **18 %** en 2024 | ídem |
| barreras citadas por hoteleros | privacidad/seguridad **46 %** · coste **42 %** · integración con sistemas heredados **40 %** | ídem |
| financiación de startups de AI de viaje en Europa, 9M 2026 | **158 M USD** — **> 20 %** del capital riesgo europeo revelado del año | Skift (Crunchbase/HumanX) |
| regulación | **EU AI Act camino de aplicación plena** | — |

🔑 **La barrera número 3 que declaran los hoteleros —integración con sistemas heredados, 40 %— es exactamente
donde vive el trabajo de un estudio**, y es la única de las tres que no se resuelve con política de empresa.

📌 **Lo accionable:**
- 🥇 **La región sigue siendo donde el PR corto rinde más, y esta pasada cambia cuál es.** Ya no es «adóptese
  `licenses.txt`» (medido a 0) ni «léase `feed_license`» (medido vacío): es **«escríbase un `REUSE.toml` que
  anote `data/`»**. Medido: **de 104 repositorios del sustrato, 2 usan REUSE**, y el mejor ejemplar es europeo
  —[public-transport/transitous](https://github.com/public-transport/transitous), 794★, datos **CC0-1.0** y
  código **AGPL-3.0-or-later**—. **Es un fichero de 321 B y resuelve la pregunta que el AI Act y la diligencia
  de datos van a hacer igualmente.**
- 🔴 **Y el contraejemplo también es europeo:**
  [datex2-tools/datex2-xml2json](https://github.com/datex2-tools/datex2-xml2json) declara **OSL-2.1** en
  `LICENSE.md` y **EUPL-1.2** en `pyproject.toml`. **Dos copyleft de familias distintas sobre el mismo
  artefacto: no hay elección segura y no se incorpora sin preguntar al autor.**
  [DATEX-II-EU/Extensions](https://github.com/DATEX-II-EU/Extensions) —el estándar vial europeo— **no concede
  nada en 34 rutas.**
- 🔴 **Hueco declarado:** la fragmentación de 54 países sigue haciendo cara la diligencia por fuente, y
  **ninguno de los dos mecanismos normativos la abarata todavía.**
""",
"APAC": """
### Añadido pasada 97 (2026-12-29) — **la región con la adopción empresarial más alta del mundo, y el único acto regulatorio DURO del año**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| empresas de viaje APAC que **ya** usan AI | **79 %** · **97 %** planea usarla | Expedia, *Future of APAC Travel 2026* |
| viajeros APAC que usan AI al planificar o en viaje | **64 %** | Booking.com |
| ídem, otras lecturas | **39 %** (Phocuswright) · **~63 %** «probable en el próximo viaje» (Agoda 2026) | Web in Travel |
| adopción por país | **China 81 % · Arabia Saudí 76 % · India 71 % · EAU 64 %** | Simon-Kucher |
| 🔴 **regulación — el único acto DURO de 2026** | **multa de 763 M USD a Trip.com Group** por infracciones antimonopolio del regulador chino | PhocusWire, 2026-07-27 |
| volumen de pedidos asistidos por AI de TripGenie | **+~400 % interanual** | Trip.com, marzo de 2026 |

🔑 **Y la inversión que importa para un estudio: APAC es la única región donde la brecha entre adopción
EMPRESARIAL (79 %) y adopción del VIAJERO (64 %) va en este sentido.** En todas las demás el viajero va por
delante de la empresa. **Aquí el comprador ya compró.**

🔴 **El acto regulatorio del año en todo el vertical mundial no es una ley de AI: es una multa de competencia.**
763 M USD a la mayor OTA de la región. **Para un engagement eso cambia la pregunta de la primera reunión:**
no «¿cumple el modelo?» sino **«¿el agente favorece inventario propio, y se puede demostrar que no?»**.

📌 **Lo accionable:**
- **El canal agentic de la región tiene puerta de entrada declarada:** Fliggy publicó su skill `flyai` para que
  un desarrollador añada reserva a un agente. 🔴 **Y la pieza open source asociada sigue sin conceder nada:**
  [yealexchen/flyai](https://github.com/yealexchen/flyai), **medido hoy, decimoctava vez: no se encontró
  concesión en 34 rutas**, mientras los agregadores siguen publicándolo como MIT. **No se importa.**
- 🔴 **Hueco declarado, y es el mismo de cuatro pasadas:** no hay reglas de AI **específicas de APAC** en las
  fuentes alcanzables desde este entorno, sólo casos de aplicación. **Se declara el hueco; no se rellena con la
  extrapolación del AI Act, que es de otra jurisdicción.**
""",
"LATAM": """
### Añadido pasada 97 (2026-12-29) — **la región que lidera el mundo en FAMILIARIDAD con la AI y no aparece en el plano de licencias de esta pasada**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| 🥇 **familiaridad con la AI: LATAM lidera el mundo** | **89 %** dice saber cómo funciona | Booking.com (patrocinado), vía Statista |
| mercado de AI en turismo de LATAM | **93,7 M USD (2024) → 372,6 M USD (2029)**, CAGR **25,9 %** | MarketsandMarkets — ⚠️ **[sin verificar]**, previsión de proveedor |
| 🥇 **primer asistente conversacional oficial de un Estado sudamericano** | **Peru.travel**, abril de 2026, MINCETUR + PROMPERÚ | — |
| Chile | app de viaje con asistente AI y geolocalización, septiembre de 2026 | ⚠️ **[sin verificar]**: una sola fuente, no confirmada |
| contexto | **~la mitad** del récord de reservas brutas de 2025 vino del **tipo de cambio**, no de más viajeros | Phocuswright |
| fricción | LATAM entre las regiones con **mayor preocupación por fraude en pagos** | — |

🔑 **La inversión que esta pasada añade a la lectura de la región: LATAM lidera en FAMILIARIDAD declarada (89 %)
y su mercado medido es de 93,7 M USD.** Saber cómo funciona una tecnología **no es comprarla**, y la distancia
entre las dos cifras es el tamaño real de la oportunidad **y del riesgo de sobreprometer**.

🔴 **HUECO DECLARADO, Y ES EL PRINCIPAL DE ESTA PASADA PARA LA REGIÓN:** el plano del mapa de licencias **NO
TIENE ATRIBUCIÓN REGIONAL** —un `REUSE.toml` no trae código de país— **y el sobre lo selló así ANTES de medir**
(obligación 59: no se sella un orden regional sobre un plano sin atribución regional). **Por eso esta pasada no
puede decir nada sobre cómo licencia LATAM, y no lo dice.** 🔴 **Es la primera pasada desde la 86 que se cierra
sin corte regional del plano principal, y se declara en vez de repartirse a ojo.**

📌 **Lo accionable, heredado y todavía abierto:**
- 🔴 **La nominación 7 de la pasada 96 —buscar OTRO artefacto para LATAM, un censo regional o un agregador
  nacional brasileño o mexicano— NO se tocó esta pasada.** El censo mundial de movilidad tiene **31 feeds LATAM
  en todo el mundo** contra 968 de North America: **no es un hueco de medición, es un hueco de población**, y
  sigue siéndolo. **Se declara sin excusa nueva.**
- 🥇 **Lo único del sustrato de esta pasada con raíz LATAM sigue siendo el plano fiscal**
  ([wmixvideo/nfe](https://github.com/wmixvideo/nfe), **Apache-2.0**, push reciente), y esta pasada lo
  reconfirma: su `pom.xml` dice `Apache License, Version 2.0` y su `LICENSE` dice `Apache-2.0` — **la misma
  licencia escrita dos veces, no dos licencias** (`97-D4`). **Permisivo y usable, sin letra pequeña.**
- 🔴 [LAX0509/prospeccion-datos-abiertos](https://github.com/LAX0509/prospeccion-datos-abiertos) y
  [JEYFAR/datos-abiertos-rnt-mvc](https://github.com/JEYFAR/datos-abiertos-rnt-mvc) siguen en el sustrato; el
  primero **no concede nada en 34 rutas**. ⚠️ **Y la deuda de `retail` muerde justo aquí, décima pasada de
  flota: un lector que no reconozca `PROPIETARIO` ni `TODOS LOS DERECHOS RESERVADOS` sesga LATAM hacia
  «desconocido», y ese sesgo PARECE un fallo de descarga.** `travel` lo tiene arreglado en su propio lector; la
  flota no.
""",
}

src = open(P, encoding="utf-8").read()
lineas = src.split("\n")

# --- GUARDA DE IDEMPOTENCIA, ANCLADA A CABECERA PROPIA --------------------
propias = [i for i, l in enumerate(lineas)
           if re.match(r'^### Añadido pasada 97 \(2026-12-29\) — ', l)]
if propias:
    print(f"ABORTA: la cabecera propia ya existe en {len(propias)} sitio(s): "
          f"{[i+1 for i in propias]}")
    sys.exit(1)
sueltas = src.count("pasada 97")
print(f"  📌 la cadena suelta `pasada 97` aparece {sueltas} vez/veces ANTES de "
      f"escribir un byte (la guarda NO se ancla a ella: `93-D7`)")

# --- FRONTERAS MEDIDAS EN EL FICHERO VIVO (obligacion 85) -----------------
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
pos = [i + 1 for i, l in enumerate(lineas)
       if l.strip() == "## Posicionamiento Globant"]
assert len(pos) == 1
medidas["## Posicionamiento Globant"] = pos[0]

print("\n  FRONTERAS VIVAS contra lo que la 96 DECLARO MEDIDO al cerrar:")
desf = {}
for k, v in medidas.items():
    d = v - DECLARADO_POR_LA_96[k]
    desf[k] = d
    print(f"    {k:<30} vivo {v:>6}   la 96 declaro {DECLARADO_POR_LA_96[k]:>6}"
          f"   desfase {d:+d}")
print(f"  => patron del desfase: {[desf[r] for r in REGIONES]} y "
      f"{desf['## Posicionamiento Globant']:+d} en Posicionamiento Globant")
print(f"  bloque `## Opportunities by region`: lineas {ini}..{fin-1}")
print(f"  total de lineas ANTES de escribir: {len(lineas)}")

fines, orden = {}, sorted(REGIONES, key=lambda r: medidas[r])
for i, r in enumerate(orden):
    sig = medidas[orden[i + 1]] if i + 1 < len(orden) else fin
    fines[r] = sig - 1
    print(f"    `### {r}` ocupa {medidas[r]}..{fines[r]}")

# --- INSERCION DE ABAJO HACIA ARRIBA --------------------------------------
for r in sorted(REGIONES, key=lambda x: -medidas[x]):
    corte = fines[r]
    while corte > medidas[r] and lineas[corte - 1].strip() == "":
        corte -= 1
    bloque = TEXTO[r].rstrip("\n").split("\n")
    lineas[corte:corte] = bloque
    print(f"  insertadas {len(bloque)} lineas al final de `### {r}` "
          f"(tras la linea {corte})")

open(P, "w", encoding="utf-8").write("\n".join(lineas))
print(f"\n  ESCRITO {P}: {len(lineas)} lineas (antes {len(src.split(chr(10)))})")
print(f"  🔴 Las fronteras TRAS esta insercion se declaran MEDIDAS en la seccion")
print(f"     de higiene, no estimadas desde el puntero (`92-D5`).")
