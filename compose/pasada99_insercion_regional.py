#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 99 (travel).

OBLIGACION 85 (`88-D4`): LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL INSERTADOR,
EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. No se hereda del puntero (`92-D5`).
Obligacion 113 (`93-D7`): guarda de idempotencia anclada a CABECERA PROPIA.

🔴 VOCABULARIO DE REGION CERRADO: North America · EMEA · APAC · LATAM · Global.
   `Global` NO recibe insercion: no es un cajon de sastre, y `### Global` NO debe
   existir dentro del bloque de oportunidades.
🔴 Y SE DECLARA, SELLADO ANTES DE MEDIR: una HUELLA SHA256 NO TRAE CODIGO DE
   PAIS, igual que un identificador SPDX en la 98 y un `REUSE.toml` en la 97.
   **TERCERA pasada consecutiva sin corte regional del plano principal.** Se
   contesta region por region con lo que haya y EL HUECO SE ESCRIBE.
"""
import re, sys

P = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
CAB = "### Añadido pasada 99 (2026-12-29)"

TEXTO = {
"North America": """
### Añadido pasada 99 (2026-12-29) — **la región sigue midiéndose en PRENSA, y esta pasada lo que aporta es de INVENTARIO: la API que la describe es CIEGA, no mentirosa**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios, decimosexta pasada consecutiva**):

| qué | cifra | fuente |
|---|---|---|
| uso de AI generativa en planificación, 2023 → 2025 | **se triplicó**, liderado por millennials | Deloitte |
| reservas referidas por AI sobre el volumen de los mayores actores | **< 1–2 %** | Skift |
| previsión de billetes aéreos reservados por agentes a dos años | **15–50 %** | Phocuswright 2026 — ⚠️ **proyección, no resultado medido** |
| 🆕 reserva hotelera agéntica en pruebas reales | **Google, EE. UU., agosto de 2026** | prensa sectorial |
| 🆕 volumen de pedidos asistidos por AI | **Trip.com, ~+400 % interanual** | ídem — ⚠️ **cifra de la propia compañía** |
| marco federal de AI | **recomendaciones legislativas de la Casa Blanca, marzo de 2026** | — |
| foco declarado del regulador | **no discriminación en PRECIO, ASIENTO y PRIORIZACIÓN DE ATENCIÓN** | prensa sectorial — ⚠️ **[sin verificar]** |

🔑 **Lo nuevo de esta pasada para la región no es una cifra de adopción: es que el canal con el que se INVENTARÍA
el software de esta región tiene un modo de fallo medido.** Sobre 23 repositorios con huella re-comprobada, el
`license.spdx_id` de la API **acierta 16 de 16 donde afirma y NO AFIRMA 7 veces — con 0 discrepancias.**
🔴 **Para un engagement eso cambia la pregunta de diligencia: no es «¿miente la API?» sino «¿cuántos de mis
candidatos caen en su silencio?»** — y tres de los siete silencios llevan un título MIT o GPL canónico **en sus
propios bytes**.

📌 **Lo accionable para un engagement en esta región:**
- 🥇 **Si el escrutinio cae sobre precio/asiento/atención, la pregunta de arquitectura sigue siendo la
  TRAZABILIDAD de la decisión**, no la del modelo. Sin cambios respecto a la 98: **la cifra no se ha movido y se
  dice que no se ha movido.**
- 🥇 **Y una regla de diligencia barata que esta pasada mide:** **nunca cerrar «sin licencia» con menos de ~19
  grafías × 2 ramas.** `unseen1980/awesome-travel` (421★) declara MIT en **`LICENCE`**, la grafía británica, y
  apareció **en el intento 20 de 38**.
- 🔴 **HUECO DECLARADO, Y ES EL PROPIO DE ESTA PASADA:** el plano es de **huellas e integridad**, y **una huella
  sha256 no trae código de país.** De las **26** afirmaciones re-comprobadas, **ninguna** se puede asignar a esta
  región por su licencia ni por su huella. **Lo que esta pasada aporta aquí es de inventario, no regional, y
  sirve igual en las cuatro.**
- 🔴 **La consulta regional no devolvió ni un repositorio por decimosexta vez.** Se declara, no se rellena.
""",
"EMEA": """
### Añadido pasada 99 (2026-12-29) — **la región donde el PR corto cambia otra vez, y esta vez es la GRAFÍA del fichero**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| viajeros EMEA que usan AI para planificar — **serie de dos puntos** | **>50 % hoy, desde 26 % hace dos años** (~22.000 adultos, 11 mercados) | Marriott Bonvoy, *Ticket to Travel 2026* |
| 🆕 franja 18–24 | **>70 % la usa «todo el tiempo»** para planificar | ídem |
| barreras citadas por hoteleros | privacidad/seguridad **46 %** · coste **42 %** · integración con heredados **40 %** | ídem |
| financiación de startups de AI de viaje en Europa, 9M 2026 | **158 M USD**, **>20 %** del capital riesgo europeo revelado | Skift |
| 🆕 ejecutivos que declaran uso agéntico **generalizado** | **2 %**, contra **61 %+** experimentando o escalando | prensa sectorial — ⚠️ **encuesta, no censo** |
| regulación | **EU AI Act camino de aplicación plena**; soberanía del dato e idioma como restricción operativa | — |

🔑 **La serie EMEA ya tiene dos puntos y esta pasada le añade el corte de edad**, que es lo que convierte «más
de la mitad» en algo accionable: **la adopción no está repartida, está concentrada en 18–24.** Y el contraste
que la región ofrece sola: **2 % de uso agéntico generalizado contra >50 % de uso para planificar** — *el
agente planifica; el humano todavía paga*, undécima confirmación.

📌 **Lo accionable:**
- 🥇 **El PR corto de esta región cambia por cuarta pasada y ahora es el más barato de todos: ESCRIBIR BIEN LA
  GRAFÍA DEL FICHERO.** `LICENCE` es **la grafía británica y europea**, y esta pasada vuelve a medir que una
  sonda estrecha la pierde: **`unseen1980/awesome-travel` sólo apareció en el intento 20 de 38.**
  🔴 **`eurocontrol/pybada` —EUROCONTROL, una agencia europea— publica `LICENCE.txt`, no `LICENSE`.** Un
  inventario que sólo prueba la grafía estadounidense **declara ausente a media Europa.**
- 🔴 **Y un aviso técnico que esta región paga más que ninguna:** el apéndice de compatibilidad de la
  **EUPL-1.2 CITA GPL/AGPL/LGPL/MPL/EPL**, así que **un lector que detecte la familia barriendo el cuerpo lee
  la EUPL como GPL** (`99-D7`, medido sobre `eurocontrol/pybada`). **Hay que leer el TÍTULO, no el cuerpo** —
  y la EUPL es la licencia europea por excelencia, así que el error cae justo aquí.
- 🔴 **HUECO DECLARADO:** el plano de esta pasada es de integridad y **no tiene atribución regional**; de las 26
  huellas, **ninguna** se asigna a EMEA por su licencia. Lo europeo de arriba sale de la **grafía** y de la
  **EUPL**, no de un corte regional del plano.
""",
"APAC": """
### Añadido pasada 99 (2026-12-29) — **la región con los números de adopción más altos del mundo y, otra vez, sin un solo repositorio por la vía regional**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada; **prensa y encuestas, cero repositorios**):

| qué | cifra | fuente |
|---|---|---|
| viajeros APAC que usan AI para planificar | **64 %** | Booking.com (Laura Houldsworth), abril 2026 |
| lectura alternativa, otra metodología | **53 %** planifica con AI, pero **89 % quiere la última palabra** en la reserva de hotel | Agoda, *2027 Asia Travel Pulse* (3.300+ viajeros, 11 mercados) |
| tercera lectura | **casi la mitad** usa AI para investigar destino | Visa, *Global Travel Intentions 2026* (17.000+ encuestados APAC) |
| 🆕 **lado de la OFERTA, que es el que importa para un estudio** | **79 % de los negocios de viaje de APAC ya usa AI; 97 % prevé usarla** | Expedia Group, *Future of APAC Travel 2026* |
| cómo se usa | **para VALIDAR opciones conocidas**, no para descubrir | dentsu, Q1 2026 |
| regulación | 🔴 **nada sustantivo**: la única fuente es una opinión de que la gobernanza va *«fragmentada e inconsistente, por detrás de la curva de adopción»* | ⚠️ **[sin verificar]** |

🔑 **El dato que esta pasada añade y que ninguna otra región tiene: el 79 % es del lado de la OFERTA.** Las tres
cifras de demanda (64 / 53 / ~50 %) miden viajeros; **la de Expedia mide negocios, y es la que dice si hay
comprador.** 🔴 **Y el 89 % de Agoda es el techo, no el suelo: la región que más usa AI para planificar es la
que más explícitamente se reserva la decisión de reservar.**

📌 **Lo accionable:**
- 🥇 **Si el 79 % de la oferta ya usa AI y el 89 % de la demanda quiere la última palabra, el producto vendible
  no es el que reserva: es el que PREPARA la reserva y la deja firmada por el humano.** Coincide con el patrón
  base del vertical y lo refuerza con cifras de 2026.
- 🔴 **HUECO REGULATORIO DECLARADO, Y ES EL MÁS GRANDE DE LAS CUATRO REGIONES:** la consulta no devolvió **ni
  una** norma, jurisdicción ni texto primario — sólo una opinión de prensa. **Las otras tres regiones tienen al
  menos un instrumento nombrado (EU AI Act, recomendaciones de la Casa Blanca); APAC no tiene ninguno aquí.**
  **Se escribe el cero en vez de dejar el silencio, que se parece demasiado a cobertura.**
- 🔴 **Cero repositorios por la vía regional, decimosexta pasada.** El sustrato de código de esta región ya está
  en `repos/foundations.md` y **no se renueva por esta vía.**
- 🔴 **DEUDA DE IDIOMA, DUODÉCIMA PASADA DE FLOTA:** el censo mundial tiene **1.539 feeds japoneses** y esta KB
  **no ha medido una sola vez en japonés, coreano, tailandés, vietnamita ni indonesio.** 🔑 **Y esta pasada
  demuestra que la deuda de idioma no es cosmética: `99-D2` midió que el normalizador BORRABA los acentos en
  vez de plegarlos, sesgando hacia `DESCONOCIDO` todo término acentuado. Un alfabeto no latino no se arregla
  plegando: se arregla midiendo, y aquí no se ha medido.**
""",
"LATAM": """
### Añadido pasada 99 (2026-12-29) — **la región cuyo IDIOMA resultó ser un defecto del instrumento, medido al byte**

**Lo medido por las fuentes de esta pasada** (consulta regional obligada, **corrida en castellano y portugués**):

| qué | cifra | fuente |
|---|---|---|
| viajeros que ya usaron AI en alguna parte del viaje | **69 %** | Booking.com, citado por prensa sectorial argentina |
| inversión anual declarada en AI, personalización y automatización | **100 M USD/año** | **Despegar** — ⚠️ **cifra de la propia compañía** |
| conversaciones mensuales de su asistente **SOFIA** | **>1 millón/mes** | ídem — ⚠️ **[sin verificar]**, titular de prensa |
| mercado de AI en turismo | **>1.200 M USD en 2026** | IndustryArc vía Viajala — ⚠️ **estimación de tercero** |
| aportación prevista de la AI al PIB regional | **5 % para 2030** | UN Tourism (Natalia Bayona) — ⚠️ **previsión** |
| 🆕 programa público con AI | **Colombia, Chile, Perú y Ecuador: cursos por WhatsApp para guías y pequeños vendedores** | UN Tourism |
| regulación | 🔴 **cero**: ninguna fuente de esta pasada aborda regulación de AI en turismo en la región | — |

🥇🥇🥇 **LO QUE ESTA PASADA APORTA A LATAM NO ES PRENSA: ES UN DEFECTO MEDIDO EN EL INSTRUMENTO, Y ES EL MÁS
CARO DE LA PASADA.** `99-D2`: el normalizador de licencias que esta KB arrastra desde la 98 hacía
`re.sub(r'[^a-z0-9]+','',s)` sobre los valores — lo que **BORRA los acentos en vez de plegarlos**:

| valor publicado | «forma normal» que producía | la misma palabra sin tilde |
|---|---|---|
| `SIN CONCESIÓN` | `sinconcesin` | `sinconcesion` |
| `canónica` | `cannica` | `canonica` |
| `Ningún fichero de licencia` | `ningnficherodelicencia` | `ningunficherodelicencia` |

🔑 **Dos formas normales distintas para LA MISMA PALABRA, y la tilde es exactamente lo que distingue al
castellano y al portugués del inglés.** 🔴 **Consecuencia medida: TODO término acentuado caía en `DESCONOCIDO`,
y el sesgo PARECE un fallo de descarga** — que es justo lo que la 98 advirtió que pasaría y lo que nadie
comprobó. **Arreglado plegando con NFKD; la ausencia legible pasó de 53 a 505 celdas.**
🔑 **Y la lección de tipo: la deuda de idioma de esta flota no vivía en la lista de palabras —la 98 ya había
añadido `PROPIETARIO` y `TODOS LOS DERECHOS RESERVADOS`— sino en la FUNCIÓN QUE COMPARA. Añadir vocabulario
castellano a un comparador que mutila las tildes no arregla nada, y durante una pasada entera pareció
arreglado.**

📌 **Lo accionable para un engagement en esta región:**
- 🥇 **El primer test de cualquier pipeline de licencias que toque LATAM es un término ACENTUADO.** Si
  `SIN CONCESIÓN` y `sin concesion` no dan el mismo resultado, **la medición regional entera está sesgada y
  parece un problema de red.** Es un test de una línea.
- 🥇 **Y la segunda mitad de la deuda, también medida aquí: el OPERADOR.** `MIT o Apache-2.0` es una
  **disyunción** que AMPLÍA lo utilizable, y el parser sólo entendía `OR`. **La `o` castellana valía 13 celdas**
  y el sentido del error era el caro: **una opción permisiva, invisible.**
- 🔴 **Y la contramedida trajo su propio falso positivo, declarado** (`99-D4`): partir por `y`/`o` convirtió
  prosa en expresiones —*«AUSENTE y sin concesión en README»*— y **partió una lista de números**: *«§§6, 8 y 9
  ALTERADOS»*. **La guarda exige que TODOS los operandos resuelvan a una licencia. Cuesta 4 celdas y se dice.**
- 🔴 **HUECO REGULATORIO DECLARADO, SEGUNDA PASADA:** cero fuentes sobre regulación de AI en turismo en la
  región. **Habría que ir a protección de datos y consumo por país; no se hizo y se dice que no se hizo.**
- 🔴 **La nominación 7 de la 96 (un artefacto CON atribución regional para LATAM) sigue abierta, CUARTA
  pasada.** El plano de ésta es de huellas y **una huella no tiene país**. **Mientras no se mida otro artefacto,
  LATAM se contesta con prensa y con el defecto de idioma de arriba — que, al menos, es código.**
""",
}

src = open(P, encoding="utf-8").read()
lineas = src.split("\n")

propias = [i+1 for i, l in enumerate(lineas) if l.startswith(CAB)]
if propias:
    print(f"ABORTA: la cabecera propia ya existe en {propias}")
    sys.exit(1)
sueltas = src.count("pasada 99")
print(f"  📌 la cadena suelta `pasada 99` aparece {sueltas} vez/veces ANTES de "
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

PUNTERO_98 = [562, 3922, 8093, 11842, 15900]
vivas = [ini] + [medidas[r] for r in sorted(REGIONES, key=lambda x: medidas[x])]
print(f"\n  🔴 DESFASE contra lo que la 98 dejo escrito en su puntero:")
print(f"     la 98 declaro: {PUNTERO_98}")
print(f"     medido vivo:   {vivas}")
print(f"     desfase:       {[v-p for v, p in zip(vivas, PUNTERO_98)]}")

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
