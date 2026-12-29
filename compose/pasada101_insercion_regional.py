#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 101 (travel).

OBLIGACION 85 (`88-D4`): LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL INSERTADOR,
EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. No se hereda del puntero (`92-D5`).
Obligacion 113 (`93-D7`): guarda de idempotencia anclada a CABECERA PROPIA.
🔴 `99-D8`: el puntero se publica MEDIDO DESPUES de la escritura, y la quinta
   frontera es el FIN del bloque, no el inicio.
🔴 VOCABULARIO DE REGION CERRADO: North America · EMEA · APAC · LATAM · Global.
   `Global` NO recibe insercion y `### Global` NO debe existir en el bloque.

🥇 ESTA PASADA ROMPE LA QUINTA DECLARACION CONSECUTIVA DE "SIN CORTE REGIONAL DEL
   PLANO PRINCIPAL", pero NO por el plano: el plano (celdas de version) no trae
   pais. Lo rompe el CANAL NUEVO: un barrido de API con `pushed:>` devolvio 7
   repos de travel que 18 pasadas de consultas no vieron, y 3 de ellos declaran
   origen EN SU PROPIO ARTEFACTO (2 APAC, 1 EMEA/Iran).
"""
import re, sys

P = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
CAB = "### Añadido pasada 101 (2026-12-29)"

TEXTO = {
"North America": """
### Añadido pasada 101 (2026-12-29) — **la región sigue midiéndose en PRENSA, y lo que esta pasada aporta es una regla de diligencia AL REVÉS: antes de leer una licencia, compruébese que el lector sabe leerla**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios,
decimoctava pasada consecutiva**):

| qué | cifra | fuente |
|---|---|---|
| uso de AI generativa en planificación, 2023 → 2025 | **se triplicó**, liderado por millennials | Deloitte, *Travel Industry Outlook* |
| reservas referidas por AI sobre el volumen de los mayores actores | **< 1–2 %** | Skift |
| previsión de billetes aéreos reservados por agentes a dos años | **15–50 %** | Phocuswright 2026 — ⚠️ **proyección, no resultado medido** |
| volumen de pedidos asistidos por AI, interanual | **≈ +400 %** | Trip.com vía consultoría — ⚠️ **cifra de actor, [sin verificar]** |
| marco federal de AI | **recomendaciones legislativas de la Casa Blanca, marzo de 2026** | AltexSoft |
| foco declarado del regulador | **no discriminación en PRECIO, ASIENTO y PRIORIZACIÓN DE ATENCIÓN** | cobertura del Skift Data + AI Summit — ⚠️ **[sin verificar]** |
| reserva hotelera agentic en pruebas reales | **Google, EE.UU., agosto de 2026** | prensa sectorial |

📌 **Lo accionable para un engagement en esta región, y es nuevo y de método:**
- 🥇🥇🥇 **ANTES DE AUDITAR 95 LICENCIAS, AUDÍTESE EL LECTOR CON 7 FIXTURAS.** Esta pasada iba a escribir la
  versión en 78 celdas y descubrió que **77 de 95 ya la traían**: el extractor heredado convertía
  `Apache-2.0, 11.357 B` en `Apache` porque su regex de bytes se comía el `2` de la versión. **Coste de
  detectarlo: 7 fixturas, dos minutos. Coste de no detectarlo: dos pasadas de auditoría de licencias sobre una
  cifra inventada, y un informe de diligencia que dice «44 componentes Apache sin versión» a un cliente cuyos
  componentes SÍ la declaran.** 🔑 **Para un due diligence de M&A o de compliance en esta región, ése es
  exactamente el error que no se puede cometer: sobre-reportar riesgo es tan caro como ocultarlo, porque quema
  la credibilidad del informe entero.**
- 🥇 **Y una regla de contratación que sale del mismo hallazgo:** *una coincidencia EXACTA con la medición
  anterior es motivo de sospecha, no de confianza.* **95 y 95 no fue reproducibilidad: fue el mismo defecto
  determinista corriendo dos veces.**
- 🔴 **La consulta regional no devolvió ni un repositorio por decimoctava vez.** **Y esta pasada ya sabe que eso
  no significa que no haya inventario:** ver `### APAC` y `repos/foundations.md` §Pasada 101. **Se declara, no
  se rellena.**
""",
"EMEA": """
### Añadido pasada 101 (2026-12-29) — 🥇🥇 **el PRIMER repositorio iraní de este corpus, y con él la primera concesión partida EN EL TIEMPO: MIT antes del cambio, PolyForm Noncommercial después**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios por el
canal obligado**):

| qué | cifra | fuente |
|---|---|---|
| viajeros EMEA que han usado AI para planificar o investigar | **>50 %**, desde **26 % hace dos años** | Marriott Bonvoy, *Ticket to Travel 2026* (~22.000 viajeros, 11 mercados) |
| abiertos a reservar alojamiento con AI | **50 %** | ídem |
| barreras citadas por hoteleros | privacidad/seguridad **46 %** · coste **42 %** · integración con heredados **40 %** | ídem |
| 🔴 ejecutivos que declaran AI agentic **ya en uso extendido** | **2 %** | prensa sectorial — ⚠️ **[sin verificar]** |
| financiación de startups de AI de viaje en Europa, 9M 2026 | **158 M USD**, **>20 %** del capital riesgo europeo revelado | Skift |
| despliegues nombrados | **Accor** con IDeaS G3 · **Finnair**, primera aerolínea con *Native Order* sobre Nevio | prensa sectorial |
| foro de la región | **Skift Data + AI Summit Europe**, Londres, **6 de octubre de 2026**, 250 ejecutivos | Skift |
| marco regulatorio | **EU AI Act, camino de plena aplicación** | — |

🥇 **La trayectoria es el dato nuevo, no el punto:** la 100 publicó *«>50 %»* sin su base. **26 % → >50 % en dos
años** es casi un doblaje, y **convive con un 2 % de uso empresarial extendido**. 🔑 **La brecha
consumidor/empresa de EMEA es la misma forma que North America (52 % planifica / 2 % reserva) y la INVERSA de
APAC.** ⚠️ **Tres encuestas de proveedor con muestras distintas: la comparación es direccional, no métrica.**

### 🥇🥇 El hallazgo regional de esta pasada: **una concesión con eje temporal**

[`sepehr071/snapptrip-mcp`](https://github.com/sepehr071/snapptrip-mcp) (9★, push 2026-12-14) es un MCP de
solo-lectura para **SnappTrip, la OTA iraní** — **el primer repositorio iraní de este corpus, y el primero de
EMEA que entra desde fuera de la Unión Europea.** La API dice `NOASSERTION`; **el fichero
(`main/LICENSE`, 4.956 B, `97432b428378`) dice PolyForm Noncommercial License 1.0.0**, que ⛔ **prohíbe el uso
comercial**.

**Eso no es lo nuevo** —esta KB ya lo tenía medido en `MikkoParkkola/trvl` y en el **mismo autor**
(`sepehr071/iran-insurance-mcp`)—. **Lo nuevo es la quinta línea:**

> *«Versions released before this license change were published under the MIT license and **stay under it**.»*

🔴 **Esa frase está también en el fichero que esta KB citó textualmente, y la cita se cortó con puntos
suspensivos UNA FRASE ANTES.** `stay under it` y `before this license change`: **0 apariciones en los 8
ficheros** antes de hoy.

🔑 **Añade una coordenada al modelo de locus de la 97:** de `ruta → EXPRESIÓN` a **`(ruta, MOMENTO) → EXPRESIÓN`**.
📌 **Y lo accionable es favorable y concreto: la concesión MIT de las versiones previas es IRREVOCABLE.**
⇒ **los dos repositorios de este autor SÍ son usables comercialmente, anclados a un tag anterior al cambio y
nunca a `HEAD`.** 🔴 **Pero exige una práctica que esta KB no tenía escrita: fijar la versión Y archivar el
fichero de licencia de esa versión**, porque el `LICENSE` de `HEAD` ya no prueba lo que concedía el tag.

- 🔴 **Nótese el límite de fuente que sigue en pie:** los dominios oficiales de la UE
  (`travel-europe.europa.eu`, `home-affairs.ec.europa.eu`) **no son alcanzables desde este entorno de ingesta**.
  **Sexta pasada declarándolo.**
""",
"APAC": """
### Añadido pasada 101 (2026-12-29) — 🥇🥇 **la región que 18 pasadas declararon vacía de repositorios resulta tener los dos agentes de viaje más estrellados de la pasada — y ninguno de los dos concede nada**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios por el
canal obligado**):

| qué | cifra | fuente |
|---|---|---|
| viajeros APAC que usan AI al planificar o durante el viaje | **64 %** | Booking.com vía Skift, abril de 2026 |
| empresas de viaje de APAC que **ya** usan AI | **79 %**, y **97 %** planean usarla | Expedia, *Future of APAC Travel 2026* |
| frenos declarados por esas empresas | **35 %** señala **sistemas heredados** | ídem |
| probabilidad declarada de usar AI en el próximo viaje | **≈63 %** | Agoda, vía Web in Travel |
| 🔴 sanción antimonopolio | **763 M USD a Trip.com Group** | SAMR de China vía PhocusWire, julio de 2026 — ⚠️ **una sola fuente** |
| estrategia de los OTA chinos | **exportar el modelo mobile-first a APAC primero** | Phocuswright |

🔑 **La brecha 79 % empresas / 64 % viajeros es la INVERSA de North America y EMEA**, donde el consumidor va por
delante de la reserva real. ⚠️ **Encuestas de proveedor con muestras distintas: direccional, no métrica.**

### 🥇🥇 Y el hallazgo que rompe 18 pasadas de «esta región no devuelve repositorios»

**La consulta regional obligada devolvió cero por decimoctava vez. Un barrido de `gh api search/repositories`
con filtro `pushed:>2026-10-01` devolvió, en la misma pasada, los dos agentes de viaje más estrellados del
barrido — los dos de APAC:**

| repo | ★ | qué es | concesión, **leída** |
|---|---|---|---|
| [`yichunfu5-prog/travel-agent`](https://github.com/yichunfu5-prog/travel-agent) | **113★** | planificador multi-agente con **MCP de 高德地图 (Amap)**, CLI + web | ⛔ **SIN CONCESIÓN LEGIBLE EN 16 SONDAS** (16 grafías × 2 ramas) |
| [`0chu0/Triply-travel-planner`](https://github.com/0chu0/Triply-travel-planner) | 23★ | asistente multi-agente **+ RAG** | ⛔ **SIN CONCESIÓN LEGIBLE EN 16 SONDAS** |

🔴 **La región no estaba vacía: el canal no la alcanzaba.** 🔑 **Y el mecanismo es banal y arreglable: las 8
consultas obligadas son lenguaje natural sobre buscador web y NO TIENEN EJE TEMPORAL, así que devuelven los
mismos *roundups* cada pasada. Lo que faltaba no era una palabra clave mejor: era `pushed:>` y un piso de
estrellas.**
📌 **La atribución regional NO es por antropónimo** (esta KB no atribuye por nombre de autor): es por el
**artefacto** — uno integra un servicio chino y publica su README en chino, el otro publica descripción y README
en chino.

📌 **Lo accionable para un engagement en esta región:**
- 🔴 **El inventario APAC de agentes de viaje existe, tiene tracción y NO ES UTILIZABLE: los dos están sin
  concesión.** **Para un estudio eso no es «no hay nada»: es «hay producto y falta el permiso», que es una
  conversación con el autor, no un problema de ingeniería.** **Es el único tipo de bloqueo que se resuelve con
  un correo.**
- 🥇 **Y el patrón de integración que el `113★` enseña: el planificador chino no se apoya en Google Maps sino en
  el MCP de Amap.** **Un agente de viaje para APAC que asuma el stack geoespacial occidental está mal cableado
  desde la primera llamada.**
""",
"LATAM": """
### Añadido pasada 101 (2026-12-29) — **el Estado sigue siendo el que publica, y esta pasada le pone FECHA a los dos despliegues; el hueco regulatorio se declara por tercera vez y el inventario abierto sigue en cero MEDIDO POR DOS CANALES**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| mercado de AI en turismo LATAM | **93,7 M USD (2024) → 372,6 M USD (2029)**, CAGR **25,9 %** | MarketsandMarkets — ⚠️ **previsión de proveedor, [sin verificar]** |
| familiaridad declarada con AI | **89 %**, la más alta del mundo | estudio **patrocinado por Booking.com** — ⚠️ **[sin verificar]** |
| 🆕 **Perú** | asistente conversacional AI en `Peru.travel`, **7 de abril de 2026** — declarado *el primero oficial de Sudamérica en una plataforma nacional de turismo* | MINCETUR / PROMPERÚ vía prensa sectorial |
| 🆕 **Chile** | **Chile Travel App**, **septiembre de 2026**, con AI, geolocalización y personalización | prensa sectorial |
| plataformas privadas | **Rappi** (fidelidad, personalización, AI; PhocusWire, enero de 2026) · **Civitatis** | ídem |
| riesgo adyacente | LATAM entre las regiones con **mayor preocupación por fraude en pagos online** | ídem |
| 🔴 regulación de AI específica de viajes | **NO EXISTE O NO ES ALCANZABLE DESDE ESTE ENTORNO** | — |

🆕 **Lo nuevo de esta pasada son las FECHAS.** La 100 nombró los dos despliegues de Estado sin datarlos; ahora
están datados (**Perú 2026-04-07**, **Chile 2026-09**). 🔑 **Un despliegue datado se puede seguir: permite
preguntar por resultados a los seis meses, que es lo que un engagement con sector público necesita y una mención
sin fecha no sostiene.**

🔴 **EL HUECO REGULATORIO SE ESCRIBE, NO SE RELLENA — TERCERA PASADA.** Las fuentes no devuelven **ni una norma
de AI aplicada a viajes en LATAM**; lo único que aparece es el **EU AI Act** como referencia externa.
📌 **Lo que haría falta está nombrado desde pasadas anteriores y ninguna de las 8 consultas obligadas lo
alcanza:** la ley de AI de Brasil, los marcos de México y Chile, la protección al consumidor en reservas.
**Un hueco informado es información; el silencio parece cobertura.**

### 🔴 Y esta vez el cero de inventario está medido por DOS canales, que es lo que lo hace decir algo

La 100 midió que el filtro de pertenencia de esta KB —palabra de dominio **en el slug**— vuelve invisible al
inventario hispanohablante, *«que se llama `facturacion-*`, `gestion-*`, `reservas-*`»* (`100-D5`). **Esta pasada
añade el otro lado de la pinza y el resultado no se mueve:**

- 🔴 **Canal obligado (8 consultas de buscador):** **0 repositorios de LATAM**, decimoctava pasada.
- 🔴 **Canal nuevo (`gh api` + `pushed:>`, el que SÍ rompió la saturación en APAC y EMEA):** de los **7
  repositorios de travel nuevos**, **0 son de LATAM** — 2 APAC, 1 EMEA/Irán, 4 sin atribuir.

🔑 **Esto es más fuerte que lo que la 100 pudo decir, y también más incómodo:** el canal que acaba de demostrar
que *sí* alcanza inventario regional invisible —destapó Irán y China en un solo barrido— **tampoco devuelve nada
de LATAM**. 🔴 **Pero NO se concluye que no exista:** el barrido se hizo con **consultas en inglés**
(`travel agent AI`, `hotel booking agent`), y la deuda de idioma de esta KB (`99-D2`: falta castellano y
portugués en el lector de familias) **aplica igual al canal de búsqueda**. ⚠️ **Lo medido es que dos canales
independientes dan cero; lo NO medido es si un barrido con `q=` en castellano y portugués daría lo mismo.**
📌 ⇒ **nominación para la 102, y es barata: repetir el barrido con `reservas`, `agencia de viajes`,
`facturacion`, `turismo`, `passagens`, `hospedagem`.** **Es la primera vez que esta KB puede nominar el cierre
de su propio punto ciego regional con un instrumento que ya existe y una consulta de una línea.**
""",
}

src = open(P, encoding="utf-8").read()
lineas = src.split("\n")

ya = [i+1 for i, l in enumerate(lineas) if l.strip().startswith(CAB)]
if ya:
    print(f"🔴 YA INSERTADO: `{CAB}` en {ya}. No se escribe nada."); sys.exit(0)
sueltas = sum(1 for l in lineas if "pasada 101" in l)
print(f"  📌 la cadena suelta `pasada 101` aparece {sueltas} vez/veces ANTES de "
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
for r in REGIONES: print(f"    ### {r:<16} linea {medidas[r]}")
print(f"  bloque `## Opportunities by region`: lineas {ini}..{fin-1}")

PUNTERO_100 = [562, 4015, 8293, 12132, 16313]
vivas = [medidas[r] for r in sorted(REGIONES, key=lambda x: medidas[x])] + [fin]
desf = [v-p for v, p in zip(vivas, PUNTERO_100)]
print(f"\n  DESFASE contra el puntero que la 100 dejo MEDIDO DESPUES de su escritura:")
print(f"     la 100 declaro: {PUNTERO_100}")
print(f"     medido vivo:   {vivas}")
print(f"     desfase:       {desf}")
if all(d == 0 for d in desf):
    print("     ✅ CERO EN LAS CINCO. Segunda pasada independiente que cierra `99-D8`.")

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

nl = open(P, encoding="utf-8").read().split("\n")
m2 = {r: [i+1 for i, l in enumerate(nl) if l.strip() == f"### {r}"][0] for r in REGIONES}
ini2 = [i+1 for i, l in enumerate(nl) if l.strip() == "## Opportunities by region"][0]
fin2 = next((i+1 for i, l in enumerate(nl) if i+1 > ini2 and re.match(r'^## (?!#)', l)), len(nl))
post = [m2[r] for r in sorted(REGIONES, key=lambda x: m2[x])] + [fin2]
print(f"\n  🔴 PUNTERO PARA LA 102, MEDIDO **DESPUES** DE LA INSERCION (`99-D8`):")
print(f"     {' · '.join(str(x) for x in post)}")
