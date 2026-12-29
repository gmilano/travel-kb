#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 102 (travel).

OBLIGACION 85 (`88-D4`): LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL INSERTADOR, EN EL
FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. No se hereda del puntero (`92-D5`).
Obligacion 113 (`93-D7`): guarda de idempotencia anclada a CABECERA PROPIA.
🔴 `99-D8`: el puntero se publica MEDIDO DESPUES de la escritura, y la quinta frontera
   es el FIN del bloque, no el inicio.
🔴 VOCABULARIO DE REGION CERRADO: North America · EMEA · APAC · LATAM · Global.
   `Global` NO recibe insercion y `### Global` NO debe existir en el bloque.

🥇 ESTA PASADA ROMPE LA SEXTA DECLARACION CONSECUTIVA DE "SIN CORTE REGIONAL DEL PLANO
   PRINCIPAL", y esta vez SI por un plano propio: el barrido en castellano y portugues
   (nominacion 2) devolvio 56 repositorios de la industria que 19 pasadas no vieron, y
   DOS de ellos se atribuyen a LATAM POR SU PROPIO ARTEFACTO. Es la primera vez que el
   cero de LATAM de esta KB se falsa con una medicion y no se declara como hueco.
"""
import re, sys

P = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
CAB = "### Añadido pasada 102 (2026-12-29)"

TEXTO = {
"North America": """
### Añadido pasada 102 (2026-12-29) — **la región sigue midiéndose en PRENSA por decimonovena pasada, y lo que esta pasada aporta es una regla de diligencia sobre la MÉTRICA: una cifra de riesgo dominada por una clase que no puede tener el defecto no mide riesgo**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios,
decimonovena pasada consecutiva**):

| qué | cifra | fuente |
|---|---|---|
| uso de AI generativa en planificación, 2023 → 2025 | **se triplicó**, liderado por millennials | Deloitte, *Travel & Hospitality Industry Outlook* |
| reservas referidas por AI sobre el volumen de los mayores actores | **< 1–2 %**, y Skift dice que **no existe un porcentaje único fiable** | Skift |
| previsión de billetes aéreos reservados por agentes a dos años | **15–50 %** | Phocuswright 2026 — ⚠️ **proyección, no resultado medido** |
| marco federal de AI | **recomendaciones legislativas de la Casa Blanca, marzo de 2026** | AltexSoft |
| foco declarado del regulador | **no discriminación en PRECIO, ASIENTO y PRIORIZACIÓN DE ATENCIÓN** | cobertura sectorial — ⚠️ **[sin verificar]** |
| reserva hotelera agentic en pruebas reales | **Google, EE.UU., agosto de 2026** | prensa sectorial |
| actores en el escenario de Phocuswright 2026 | United, Hilton, Airbnb, Priceline, Spotnana, Booking Holdings | hospitalitynet |
| 🔴 *«60 % de los pilotos de AI nunca llegan a producción»* | **aparece en UN SOLO agregador** | ⚠️ **[sin verificar] — no se usa como dato** |

📌 **Lo accionable para un engagement en esta región, y es de método y nuevo:**
- 🥇🥇🥇 **ANTES DE REPORTAR UNA CIFRA DE RIESGO, COMPRUÉBESE QUE LA POBLACIÓN MEDIDA PUEDE TENER EL DEFECTO.**
  Esta pasada arregló el lector de licencias de la KB y la cifra de «componentes sin versión de licencia» cayó
  de **93 a 10 celdas**. Pero el hallazgo que importa para un informe es el otro: de las **1.264** celdas que
  el lector *todavía* clasifica como «familia desnuda», **1.215 (96,1 %) son `MIT` — y MIT no tiene versión que
  declarar**. 🔑 **Una métrica de «licencias infraespecificadas» que incluye MIT, ISC y Unlicense no mide
  infraespecificación: mide cuántas dependencias MIT hay.** 🔴 **Para un due diligence en esta región ése es el
  error caro en las DOS direcciones:** sobre-reporta riesgo donde no lo hay y, al inflar el denominador, esconde
  las **10 celdas reales** entre 1.264. ⇒ **se parte la cifra en VERSIONABLES / NO VERSIONABLES** y la cota se
  pone sólo sobre las primeras.
- 🥇 **Y una regla de contratación que sale de la misma pasada:** *el arreglo que un informe anterior propone no
  es el arreglo.* Las **dos** correcciones que la pasada anterior dejó nominadas se implementaron y **las dos
  fallaron fixturas** (una deja fuera `CC BY 4.0`, la otra fragmenta 141 celdas). **Lo que funcionó salió de una
  propiedad del corpus del cliente —aquí la cifra de bytes nunca lleva coma— y no de la tipografía del
  estándar.** **Presupuéstese medir el arreglo, no sólo aplicarlo.**
- 🔴 **La consulta regional no devolvió ni un repositorio por decimonovena vez.** **Y esta pasada ya sabe que el
  canal, no el inventario, es lo que está agotado:** ver `### LATAM` y `repos/trending.md` §Pasada 102.
""",
"EMEA": """
### Añadido pasada 102 (2026-12-29) — 🥇🥇🥇 **la concesión partida en el TIEMPO deja de ser una frase del `LICENSE` y pasa a ser un TAG CON NOMBRE — y la frontera es DISTINTA en dos repositorios del mismo autor**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios por el
canal obligado**):

| qué | cifra | fuente |
|---|---|---|
| viajeros EMEA que han usado AI para planificar o investigar | **>50 %** | Marriott Bonvoy, *Ticket to Travel 2026* (~22.000 adultos, 11 mercados) |
| abiertos a reservar alojamiento con AI | **50 %** | ídem |
| 🆕 franja 55–64 que usa AI este año | **29 %**, desde **18 % en 2024** | ídem |
| barreras citadas por hoteleros | privacidad/seguridad **46 %** · coste **42 %** · integración con heredados **40 %** | ídem |
| financiación de startups de AI de viaje en Europa, 9M 2026 | **158 M USD**, **>20 %** del capital riesgo europeo revelado | Skift |
| despliegues nombrados | **Accor** con IDeaS G3 · **Finnair**, primera aerolínea con *Native Order* sobre Nevio | prensa sectorial |
| foro de la región | **Skift Data + AI Summit Europe**, Londres, **6 de octubre de 2026**, 250 ejecutivos | Skift |
| 🆕 guía de transparencia | **orientación de la Comisión Europea, julio de 2026** | vía Skift — ⚠️ **fuente secundaria** |
| marco regulatorio | **EU AI Act, camino de plena aplicación** | — |

🆕 **El dato nuevo es la franja mayor:** la 101 publicó la trayectoria agregada (26 % → >50 % en dos años);
ahora hay un corte por edad, **18 % → 29 % en los 55–64**. 🔑 **La adopción no está creciendo sólo por abajo**,
que es lo que un diseño «AI para el viajero joven» da por supuesto.

### 🥇🥇🥇 El hallazgo regional de esta pasada: **la receta de la 101 ya es EJECUTABLE, y por poco no lo es**

La 101 midió que [`sepehr071/snapptrip-mcp`](https://github.com/sepehr071/snapptrip-mcp) (MCP de **SnappTrip**,
la OTA iraní) cambió de MIT a **PolyForm Noncommercial**, y publicó la frase del fichero: *«Versions released
before this license change were published under the MIT license and **stay under it**»*. **De ahí salió
`Patrón 140`: anclar a un tag anterior al cambio.** 🔴 **Pero la 101 no comprobó que hubiera tags, ni cuál.**

**Esta pasada lo comprobó leyendo `git ls-remote --tags` y el fichero EN CADA TAG:**

| repo | tags | último tag **MIT** | primer tag **PolyForm** | concesión en `HEAD` |
|---|---|---|---|---|
| [`sepehr071/snapptrip-mcp`](https://github.com/sepehr071/snapptrip-mcp) | 4 | **`v0.1.0`** | **`v0.1.1`** | PolyForm-NC |
| [`sepehr071/iran-insurance-mcp`](https://github.com/sepehr071/iran-insurance-mcp) | 6 | **`v0.2.0`** | **`v0.2.1`** | PolyForm-NC |

Concesiones **leídas**, con ruta y rama (obligación 117): **MIT idéntico en los dos, `1.071 B`,
`beb1c534b373`** (`v0.1.0/LICENSE` y `v0.2.0/LICENSE`); **PolyForm `4.956 B`, `97432b428378`**
(`main/LICENSE`) — **la huella reproduce exacto la que la 101 publicó.**

🔑🔑 **Y aquí está lo que convierte un patrón en una trampa: la frontera NO es la misma en los dos.** Un
`snapptrip-mcp@v0.1.1`, que en el otro repositorio todavía sería MIT, **ya es PolyForm Noncommercial**. ⇒
**quien aplique `Patrón 140` fijando «la v0.1.1 de los dos» se lleva una dependencia no comercial creyéndola
MIT.** 🔴 **La frontera se BISECA POR REPOSITORIO, nunca por autor ni por fecha.**
📌 **Y lo accionable es favorable:** `snapptrip-mcp@v0.1.0` e `iran-insurance-mcp@v0.2.0` **son MIT y esa
concesión es irrevocable** — con el fichero de esa versión archivado junto al lockfile, que es el paso 5 de
`Patrón 140`.

- 🔴 **Límite de fuente que sigue en pie:** los dominios oficiales de la UE (`travel-europe.europa.eu`,
  `home-affairs.ec.europa.eu`) **no son alcanzables desde este entorno de ingesta**. **Séptima pasada
  declarándolo.**
""",
"APAC": """
### Añadido pasada 102 (2026-12-29) — **la región mantiene la brecha invertida, y el barrido en castellano y portugués devuelve CERO de APAC: el canal nuevo tiene idioma, y el idioma es una frontera**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios por el
canal obligado**):

| qué | cifra | fuente |
|---|---|---|
| viajeros APAC que usan AI al planificar o durante el viaje | **64 %** | Booking.com vía Skift, abril de 2026 |
| empresas de viaje de APAC que **ya** usan AI | **79 %**, y **97 %** planean usarla | Expedia, *Future of APAC Travel 2026* |
| frenos declarados por esas empresas | **35 %** señala **sistemas heredados** | ídem |
| 🔴 sanción antimonopolio | **763 M USD a Trip.com Group** | SAMR de China vía PhocusWire, 27 de julio de 2026 — ⚠️ **una sola fuente** |
| estrategia de los OTA chinos | **exportar el modelo mobile-first a APAC primero** | Phocuswright |
| 🆕 plataforma de agente | **Fliggy** publica una *skill* de viaje para empotrar reserva en agentes sin integración compleja | PhocusWire |
| presión estructural de la región | **diversidad regulatoria, infraestructura desigual, adopción digital rápida** | HBX Group vía e27 |

🔑 **La brecha 79 % empresas / 64 % viajeros sigue siendo la INVERSA de North America y EMEA.** ⚠️ **Encuestas
de proveedor con muestras distintas: direccional, no métrica.**

### 📌 Lo que esta pasada mide de APAC **por ausencia**, y por qué la ausencia aquí sí dice algo

La 101 rompió 18 pasadas de «APAC no devuelve repositorios» con un barrido de `gh api` + `pushed:>` **en
inglés**, que destapó dos agentes chinos (113★ y 23★, los dos **sin concesión en 16 grafías × 2 ramas**).
**Esta pasada corrió el mismo canal en CASTELLANO y PORTUGUÉS** (nominación 2) y devolvió **56 repositorios de
la industria — y CERO de APAC.**

🔑 **Eso no es una contradicción: es la confirmación de que el canal tiene IDIOMA.** El barrido en inglés
alcanza China e Irán; el barrido en castellano y portugués alcanza Brasil y Perú; **ninguno de los dos alcanza
al otro.** ⇒ **la cobertura regional de esta KB es una función del idioma de la consulta, no del inventario**, y
eso es medible y arreglable. 📌 **Lo que falta nombrado, para APAC: un barrido con `q=` en chino
(`旅游`, `酒店`, `机票`), japonés y coreano.** **Séptima región-idioma sin instrumento, declarada.**

📌 **Lo accionable para un engagement en esta región, heredado y todavía vigente:** el inventario APAC de
agentes de viaje **existe, tiene tracción y no es utilizable** — los dos repositorios destapados están sin
concesión. **Para un estudio eso no es «no hay nada»: es «hay producto y falta el permiso», que se resuelve con
un correo al autor y no con ingeniería.**
""",
"LATAM": """
### Añadido pasada 102 (2026-12-29) — 🥇🥇🥇 **EL CERO DE LATAM SE ROMPE: 19 pasadas lo declararon como hueco y esta lo FALSA con dos repositorios atribuidos por su propio artefacto — y el mismo barrido destapa CUATRO colisiones de dominio nuevas, en castellano y portugués**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios por el
canal obligado**):

| qué | cifra | fuente |
|---|---|---|
| mercado de AI en turismo LATAM | **93,7 M USD (2024) → 372,6 M USD (2029)**, CAGR **25,9 %** | MarketsandMarkets — ⚠️ **previsión de proveedor, [sin verificar]** |
| familiaridad declarada con AI | **89 %**, la más alta del mundo | estudio **patrocinado por Booking.com** — ⚠️ **[sin verificar]** |
| **Perú** | asistente AI en `Peru.travel`, **abril de 2026** | MINCETUR / PROMPERÚ vía prensa sectorial |
| **Chile** | **Chile Travel App** con asistente AI y personalización | prensa sectorial |
| plataformas privadas | **Rappi** (fidelidad, personalización, AI) · **Civitatis** | PhocusWire |
| 🆕 lo que explica el récord de reservas de 2025 | **~la mitad del crecimiento es efecto de DIVISA** | Phocuswright vía PhocusWire |
| 🔴 regulación de AI específica de viajes | **NO EXISTE O NO ES ALCANZABLE DESDE ESTE ENTORNO** | — |

🆕 **El dato nuevo y el más incómodo para un plan de negocio: ~la mitad del crecimiento récord de reservas de
2025 es efecto de tipo de cambio, no de más viajes.** 🔑 **Phocuswright saca de ahí una conclusión que conviene
copiar: si el crecimiento es monetario, el valor temprano de la AI está en el LADO HUMANO de la operación
—atención, reacomodo, postventa— y no en inflar la conversión.**
🔴 **EL HUECO REGULATORIO SE ESCRIBE, NO SE RELLENA — CUARTA PASADA.** Ni una norma de AI aplicada a viajes en
LATAM; lo único que devuelven las fuentes es el **EU AI Act** como referencia externa. **Lo que haría falta
sigue nombrado y ninguna de las 8 consultas obligadas lo alcanza:** la ley de AI de Brasil, los marcos de México
y Chile, la protección al consumidor en reservas.

### 🥇🥇🥇 El cero de 19 pasadas, FALSADO — y con qué exactamente

La nominación 2 de la 101 pedía repetir el barrido de API **con `q=` en castellano y portugués**, y la selló
como *«la primera vez que el cero de LATAM se puede falsar con un instrumento que ya existe»*. **Se corrió:**
`reservas · agencia de viajes · facturacion · turismo · passagens · hospedagem`, con `pushed:>2026-06-01`.

| magnitud | valor |
|---|---|
| items devueltos, **brutos** | **122** repositorios no publicados aún en esta KB |
| descartados por **colisión de dominio** | **31** |
| descartados por **no llevar palabra de viaje propiamente dicha** | **35** |
| **`102-P1a` de la industria** | **56** (suma: 31 + 35 + 56 = 122, obligación 118) |
| **`102-P1b` atribuibles a una región POR SU ARTEFACTO** | **2, las dos LATAM** |
| **`102-P1c` con slug SIN palabra de dominio** | **48 de 56 (85,7 %)** |

**Los dos de LATAM, atribuidos por el artefacto y nunca por antropónimo:**

| repo | ★ | qué es | atribución | concesión, **leída** |
|---|---|---|---|---|
| [`Sagitaurus3/JOYWASI-PER-TRAVEL`](https://github.com/Sagitaurus3/JOYWASI-PER-TRAVEL) | 1 | agencia de viajes, asesoría de destinos | **Perú**, dicho en su descripción | ⛔ **SIN CONCESIÓN LEGIBLE EN 32 SONDAS** |
| [`danpiz/MilhasAlerta`](https://github.com/danpiz/MilhasAlerta) | 1 | monitor de ofertas de pasajes aéreas y millas con alerta en Telegram | **Brasil**, dicho en su descripción | ⛔ **SIN CONCESIÓN LEGIBLE EN 32 SONDAS** |

🔴 **Y la declaración honesta que obliga a hacer esta KB: los dos tienen 1★, y el sobre de esta pasada NO selló
un piso de estrellas.** **Si se aplicara ahora un piso de 5★ —que es lo que la propia auditoría de la 101
recomienda contra el ruido— `102-P1b` pasaría de ACIERTO a REFUTADA.** 🔑 **Se puntúa contra lo SELLADO y el
piso se declara aparte, porque introducir un filtro después de ver el resultado es exactamente cómo se fabrica
un veredicto.** ⇒ **la conclusión defendible no es «LATAM tiene inventario» ni «LATAM está vacío», sino: el
inventario LATAM alcanzable por este canal EXISTE y está POR DEBAJO DEL PISO DE CALIDAD — y eso se acciona
distinto.**

### 🔴 Las cuatro colisiones de dominio nuevas, y la que encabeza el ranking por estrellas

**La sonda de ruido `#42` se corrió ANTES del barrido** (obligación 114) justamente para poder leerlo. Midió la
aguja `reservas`: **`total_count` 37.184**, y el filtro de pertenencia de esta KB la dio **FUERTE en 26 de 30**
— *reserva de aulas, de laboratorios y de salas de reunión*.

| colisión | mecanismo | medido |
|---|---|---|
| `turismo` ⊂ **`Gran Turismo`** | el videojuego de coches | **31 descartes**; `gt4-decomp`, `gt7-datalogger`, `Gran-Turismo-4-ReGPU`… |
| `hospedagem` = alojamiento **y HOSPEDAJE WEB** | palabra única en portugués para las dos cosas | `hospedagemdesitesbrasil`, `planos-hospedagem` |
| `reservas` = reservar **CUALQUIER recurso** | aula, laboratorio, sala, cancha, turno médico | **26 de 30** en la sonda `#42` |
| `passagens` = pasajes aéreos **y PASAJES BÍBLICOS** | palabra única en portugués | **3** supervivientes: `site-ensinamentos`, `Sao-Miguel-Arcanjo` |

🥇🥇 **Y el remate: el repositorio MÁS ESTRELLADO de todo el barrido es una colisión.**
[`ghosthack/turismo`](https://github.com/ghosthack/turismo) — **36★, Apache-2.0 leída (588 B, `d62d89bd518a`,
`master/LICENSE.txt`)** — es ***un framework web de Java estilo Sinatra***. 🔴 **La colisión no está en la
descripción: está en el NOMBRE DEL REPOSITORIO**, así que `pertenece()` lo marca FUERTE y **un pipeline que
ordene por estrellas lo pone PRIMERO.** 🔑 **Es el reverso exacto de `family-book` y la confirmación en
castellano de `Patrón 136`: `travel` ⊂ `time travel` en inglés, `turismo` ⊂ `Gran Turismo` en castellano. El
mecanismo no era del idioma: es de la palabra corta.**

📌 ⇒ **nominación para la 103, y es la primera que esta KB puede escribir con una lista cerrada medida:**
el filtro de pertenencia necesita un **diccionario de ANTI-dominio por idioma**, no más palabras de dominio.
""",
}

src = open(P, encoding="utf-8").read()
lineas = src.split("\n")

ya = [i+1 for i, l in enumerate(lineas) if l.strip().startswith(CAB)]
if ya:
    print(f"🔴 YA INSERTADO: `{CAB}` en {ya}. No se escribe nada."); sys.exit(0)
sueltas = sum(1 for l in lineas if "pasada 102" in l)
print(f"  📌 la cadena suelta `pasada 102` aparece {sueltas} vez/veces ANTES de "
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

PUNTERO_101 = [562, 4046, 8372, 12256, 16482]
vivas = [medidas[r] for r in sorted(REGIONES, key=lambda x: medidas[x])] + [fin]
desf = [v-p for v, p in zip(vivas, PUNTERO_101)]
print(f"\n  DESFASE contra el puntero que la 101 dejo MEDIDO DESPUES de su escritura:")
print(f"     la 101 declaro: {PUNTERO_101}")
print(f"     medido vivo:    {vivas}")
print(f"     desfase:        {desf}")
if all(d == 0 for d in desf):
    print("     ✅ CERO EN LAS CINCO. TERCERA pasada independiente consecutiva.")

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
print(f"\n  🔴 PUNTERO PARA LA 103, MEDIDO **DESPUES** DE LA INSERCION (`99-D8`):")
print(f"     {' · '.join(str(x) for x in post)}")
