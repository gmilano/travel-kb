#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 95 (travel).

Escribe UNA subseccion `### Anyadido pasada 95 (2026-12-28) -- <Region>:` AL FINAL
de cada uno de los CUATRO bloques `### <Region>` que viven DENTRO del bloque unico
`## Opportunities by region` de `intel/market.md`.

OBLIGACION 85 (`88-D4`) HECHA CODIGO: LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL
INSERTADOR, EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. El puntero de la 94 se usa
SOLO para comparar y declarar el desfase.
Se inserta DE ABAJO HACIA ARRIBA para que una insercion no desplace las fronteras
de las que quedan por hacer.
Obligacion  59: vocabulario CERRADO, las cuatro regiones y ninguna mas. Esta pasada
  deriva la region del CAMPO `country_code` del censo (no del nombre de fichero como
  la 94), y lo DICE: la region se DERIVA de un pais, no viene dada.
Obligacion 104/112: toda proporcion lleva su denominador PEGADO, y se nombra CUAL
  de los tres denominadores anidados es (`D1` enumerados / `D2'` descargados /
  `D3'` abiertos).
Obligacion 106: cada region cae por debajo de `n_min_adopcion = 30` por separado y
  se declara INPUNTUABLE por region, con el agregado SI puntuable (D3' = 80).
Obligacion 113 (`93-D7`): guarda de idempotencia anclada a CABECERA, con assert de
  conteo de coincidencias, nunca a la cadena suelta (`94` publico el falso positivo).
"""
import re, sys

P = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
DECLARADO_POR_LA_94 = {"North America": 562, "EMEA": 3847, "APAC": 7940,
                       "LATAM": 11612, "## Posicionamiento Globant": 15570}

TEXTO = {
"North America": """
### Añadido pasada 95 (2026-12-28) — North America:

🥇🥇 **LA REGIÓN DONDE EL FEED NO SE DEJA ABRIR POR LA PUERTA DE DELANTE.** La pasada midió, por primera vez
en esta KB, **la ADOPCIÓN REAL del `licenses.txt` que la 94 encontró en la norma** — y lo hizo por DOS canales,
con los denominadores separados y nombrados:

| canal | qué se pide | `D2` descargados | `D3` abiertos | con `licenses.txt` |
|---|---|---:|---:|---:|
| **DIRECTO** (dominio del operador) | la URL que publica la agencia | **1 de 45** | **1 de 45** | **0** |
| **ESPEJO** (`storage.googleapis.com/mdb-latest`) | la copia que aloja MobilityData | **21 de 22** | **21 de 22** | **0** |

🔑 **El mismo feed, dos rutas, y la diferencia es de 1 a 21.** La región concentra operadores con dominio
propio (`uiowaniteride.com`, `api3.ottop.org`, `gtfs-source-feeds.transit.land`) y **este entorno los rechaza
a todos**; el espejo del catálogo responde **200 `application/zip`** sin excepción.
⚠️ **Lo que esto NO dice:** que los feeds de North America estén caídos. Dice que **la ruta obvia no sirve
desde aquí y la ruta del espejo sí** — `95-D4` deja escrito que en este entorno un `000` **no distingue «no
existe» de «rechazado»**, de modo que leer esos ceros como salud del operador sería un error de canal.
📌 **Para un encargo en la región el corolario es operativo:** *no se construya el pipeline contra la URL del
productor.* **Constrúyase contra `urls.latest` del catálogo, y trátese la URL del productor como la fuente de
verdad a reconciliar, no como el canal de ingesta.**
🔴 **Y la diligencia de permiso de la región sigue resolviéndose FUERA del feed:** de los feeds abiertos de la
muestra transversal, **12 de 28 (`D3''`) traen `urls.license` en el CATÁLOGO** —`bctransit.com/open-data/terms-of-use`
es el caso canadiense leído— y **0 traen `licenses.txt` dentro del zip**. **El permiso lo afirma un tercero,
no el productor.**
""",
"EMEA": """
### Añadido pasada 95 (2026-12-28) — EMEA:

🥇🥇🥇 **LA REGIÓN QUE ENSEÑA DÓNDE VIVE DE VERDAD EL PERMISO, Y NO ES DONDE LA NORMA LO PUSO.** EMEA aporta
los casos que hacen legible el hallazgo central de la pasada: de los feeds abiertos que traen `feed_info.txt`,
**6 de 17 publican una columna `feed_license`** — y **`feed_license` NO EXISTE EN LA NORMA GTFS**: aparece
**0 veces** en los **152.127 B** de `gtfs/spec/en/reference.md` leídos de `google/transit`.

| declaración | dónde vive | presencia medida | ¿la define la norma? |
|---|---|---:|---|
| **`feed_license`** | columna de `feed_info.txt` | **6 de 17 feeds con `feed_info.txt`** | 🔴 **NO — 0 menciones en la referencia** |
| **`licenses.txt`** | fichero propio del zip | **0 de 80 (`D3'`)** | ✅ **SÍ — 3 menciones, opcional** |
| **`urls.license`** | campo del CATÁLOGO, no del feed | **12 de 28 (`D3''`)** | n/a — no es GTFS |

🔑 **El campo que la industria usa no está en la norma, y el fichero que la norma define no lo usa nadie.**
Los ejemplos leídos son de la región: **`creativecommons.org/licenses/by/3.0/es/`** (España, `mdb 796`),
**`transport.data.gouv.fr`** (Francia, `mdb 1895` y `2458`), **`data.brno.cz`** (Chequia, `mdb 2155`) y
**`peatus.ee/content/teenusest`** (Estonia, `mdb 3047`).
📌 **La región donde el arreglo barato rinde, por segunda pasada consecutiva y ahora con un PR concreto que
escribir:** el camino corto no es pedir a 136 operadores que adopten `licenses.txt`; es **que la cadena de
herramientas LEA el `feed_license` que ya está escrito**. 🔴 **Pero con la direccion declarada (obligación
110): `feed_license` es una declaración de ORIGEN, no una concesión de USO — dice bajo qué términos se
publica, y NO autoriza por sí solo un producto cerrado.**
⚠️ **`G94-2` sigue abierto y no lo toca esta pasada:** las 7 fuentes austríacas sin código de país siguen
infracontando EMEA en el catálogo. **El `136` sigue siendo SUELO.**
""",
"APAC": """
### Añadido pasada 95 (2026-12-28) — APAC:

🥇 **POR FIN PUNTUABLE EN ALGO, Y LA CIFRA ES CERO.** APAC llevaba **dos pasadas INPUNTUABLE** en este plano
(3 fuentes < `n_min = 100`). Esta pasada cambia el denominador —ya no son fuentes de un registro de licencias,
son **feeds abiertos**— y la región aporta **21 de 22 descargados y 21 abiertos**, el mejor rendimiento de
canal de las cuatro:

| región | `D1` muestra | `D2'` descargados | `D3'` abiertos | con `licenses.txt` |
|---|---:|---:|---:|---:|
| **APAC** | 22 | **22** | **21** | **0** |
| North America | 22 | 21 | 21 | 0 |
| EMEA | 22 | 22 | 18 | 0 |
| LATAM | 22 | 21 | 20 | 0 |

🔴 **Sigue siendo INPUNTUABLE POR REGIÓN** —`21 < n_min_adopcion = 30`, umbral **sellado en el sobre antes de
conocer el dato**— y el agregado de las cuatro (`0 de 80`) **sí** puntúa. **Decirlo así es el resultado: la
región no sostiene una tasa propia, la suma sí.**
📌 **Japón domina el censo de la región por un margen que importa para dimensionar un encargo:** **1.539 feeds
japoneses** en el censo de 17.079 registros de `gtfs-zone/gtfs-zone-feed-list`, por detrás sólo de **US 5.195**
y **FR 2.207**. 🔑 **Y el canal japonés es de los limpios: `api.gtfs-data.jp` aparece como `producer_host` en
el censo de caducidad, con un espejo que responde.**
⚠️ **Lo que esta pasada NO midió de la región:** si los feeds japoneses usan `feed_license`. **La muestra
transversal de 28 no estratificó por región** (`G95-6`), así que la columna `feed_license` está medida
globalmente y **no** por región. **Un hueco declarado vale más que un reparto a ojo (obligación 59).**
""",
"LATAM": """
### Añadido pasada 95 (2026-12-28) — LATAM:

🥇🥇🥇 **LA MEJOR NOTICIA REGIONAL EN CINCO PASADAS: LATAM DEJA DE SER UN HUECO LITERAL.** La 94 cerró con
*«🔴🔴 HUECO literal por cuarta pasada (0 fuentes)»*. Esta pasada **abre 20 feeds latinoamericanos y los mide**:

| pasada | plano | LATAM |
|---|---|---|
| 91–94 | fuentes del registro de licencias | 🔴 **0 fuentes — HUECO literal, cuatro pasadas** |
| **95** | **feeds abiertos del catálogo** | ✅ **21 descargados · 20 ABIERTOS · 0 con `licenses.txt`** |

🔑 **El hueco no era de la región: era del ARTEFACTO por el que se la miraba.** Un registro de licencias de
transporte europeo-norteamericano no tiene entradas latinoamericanas; el catálogo mundial de feeds **sí tiene
feeds latinoamericanos y se dejan abrir**. 📌 **Cambiar de artefacto hizo más por la cobertura de LATAM que
cuatro pasadas de insistir con el mismo.**
🔴 **Y sin embargo se queda INPUNTUABLE por región: `20 < n_min_adopcion = 30`.** El umbral estaba **sellado
antes de ver el dato** y no se relaja ahora que incomoda — **relajarlo aquí sería exactamente el defecto que
`92-D3` compró caro.** **Faltan 10 feeds abiertos para que LATAM sostenga una tasa propia, y eso es un
objetivo concreto para la 96, no una queja.**
📌 **Dimensión del censo en la región, para calibrar expectativas:** `gtfs-zone/gtfs-zone-feed-list` enumera
**83 feeds latinoamericanos con URL descargable** de un `D1` de **6.958** — **1,19 %**. Por países:
**BR 33 · MX 23 · CL 14 · CO 10 · NI 9 · AR 5 · BO 5 · CR 5 · PE 5 · EC 1 · GT 1 · PR 1 · UY 2 · DO 2 · HN 2 · VE 1**.
🥇 **El entregable que no depende de nadie, heredado de la 94 y ahora con una corrección importante:** la 94
recomendó que un operador latinoamericano publicase `licenses.txt` en su propio feed. **Esta pasada mide que
NADIE en el mundo lo lee todavía (`G94-5` extendido a un TERCER artefacto) y que el campo que la cadena de
herramientas SÍ encuentra es `feed_license`.** ⇒ **La recomendación cambia: publíquense LOS DOS** — `feed_license`
porque es lo que hoy se lee, y `licenses.txt` porque es lo que la norma pide. **Coste: dos líneas de CSV.**
""",
}

src = open(P, encoding="utf-8").read()
lineas = src.split("\n")

# --- GUARDA DE IDEMPOTENCIA, ANCLADA A CABECERA (obligacion 113, `94` fallo aqui)
cab_propias = [i for i, l in enumerate(lineas)
               if re.match(r'^### Añadido pasada 95 \(2026-12-28\) — ', l)]
if cab_propias:
    print(f"ABORTA: la cabecera propia ya existe en {len(cab_propias)} sitio(s): "
          f"{[i+1 for i in cab_propias]}")
    sys.exit(1)
sueltas = src.count("pasada 95")
print(f"  📌 la cadena suelta `pasada 95` aparece {sueltas} vez/veces ANTES de escribir "
      f"(la guarda NO se ancla a ella: `94` publico ese falso positivo)")

# --- FRONTERAS MEDIDAS EN EL FICHERO VIVO (obligacion 85)
anclas = [i + 1 for i, l in enumerate(lineas) if l.strip() == "## Opportunities by region"]
assert len(anclas) == 1, f"`## Opportunities by region` aparece {len(anclas)} veces, debe ser 1"
ini_bloque = anclas[0]
fin_bloque = next((i + 1 for i, l in enumerate(lineas)
                   if i + 1 > ini_bloque and re.match(r'^## (?!#)', l)), len(lineas))

medidas = {}
for r in REGIONES:
    idx = [i + 1 for i, l in enumerate(lineas) if l.strip() == f"### {r}"]
    assert len(idx) == 1, f"`### {r}` aparece {len(idx)} veces"
    medidas[r] = idx[0]
pos_glob = [i + 1 for i, l in enumerate(lineas) if l.strip() == "## Posicionamiento Globant"]
assert len(pos_glob) == 1
medidas["## Posicionamiento Globant"] = pos_glob[0]

print("\n  FRONTERAS MEDIDAS EN EL FICHERO VIVO contra lo DECLARADO por la 94:")
desfase = 0
for k, v in medidas.items():
    d = v - DECLARADO_POR_LA_94[k]
    desfase += abs(d)
    print(f"    {k:<28} vivo {v:>6}   declarado {DECLARADO_POR_LA_94[k]:>6}   desfase {d:+d}")
print(f"  => desfase total en las CINCO: {desfase}")
print(f"  bloque `## Opportunities by region`: lineas {ini_bloque}..{fin_bloque-1}")
print(f"  total de lineas ANTES de escribir: {len(lineas)}")

# fin de cada bloque de region = la linea anterior a la siguiente cabecera `###`/`##`
fines = {}
orden = sorted(REGIONES, key=lambda r: medidas[r])
for i, r in enumerate(orden):
    ini = medidas[r]
    sig = medidas[orden[i + 1]] if i + 1 < len(orden) else fin_bloque
    fines[r] = sig - 1
    print(f"    `### {r}` ocupa {ini}..{fines[r]}")

# --- INSERCION DE ABAJO HACIA ARRIBA
for r in sorted(REGIONES, key=lambda x: -medidas[x]):
    corte = fines[r]
    while corte > medidas[r] and lineas[corte - 1].strip() == "":
        corte -= 1
    bloque = TEXTO[r].rstrip("\n").split("\n")
    lineas[corte:corte] = bloque
    print(f"  insertadas {len(bloque)} lineas al final de `### {r}` (tras la linea {corte})")

open(P, "w", encoding="utf-8").write("\n".join(lineas))
print(f"\n  ESCRITO {P}: {len(lineas)} lineas (antes {len(src.split(chr(10)))})")
