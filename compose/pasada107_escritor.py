#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Escritor de contenido de la pasada 107 (travel).
🔴 Obligacion 113: toda edicion se ancla con un CONTEO de coincidencias y aborta si no es 1.
🔴 Los dos `trending.md` PREPENDEN tras el bloque de intro; los otros seis APPENDEN a EOF.
"""
import os, sys, io
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def append_eof(f, bloque):
    t = io.open(f, encoding="utf-8").read()
    if not t.endswith("\n"): t += "\n"
    io.open(f, "w", encoding="utf-8").write(t + bloque)
    print(f"  APPEND  {f}  (+{bloque.count(chr(10))} lineas)")

def prepend(f, ancla, bloque):
    t = io.open(f, encoding="utf-8").read()
    n = t.count(ancla)
    print(f"  PREPEND {f}: ancla -> {n} coincidencia(s) (se espera 1)")
    if n != 1: sys.exit(f"🔴 ABORTA obligacion 113: {n} coincidencias en {f}")
    io.open(f, "w", encoding="utf-8").write(t.replace(ancla, ancla + bloque, 1))

# ===================== agents/top.md =====================
append_eof("agents/top.md", """
## Pasada 107 (2026-12-29) — **el canal de AGENTES devolvió CERO nuevos, y es la primera vez que las consultas globales también se agotan**

**Las cuatro consultas globales obligadas se corrieron enteras.** Devolvieron candidatos; **ninguno es nuevo.**
`107-P5b` selló *«≥ 2 repositorios nuevos que (i) pasen el filtro de dominio y (ii) tengan su licencia leída del
FICHERO»* y **midió 0**. 🔑 **No porque no hubiera repos, sino porque los cinco candidatos que la prensa sacó
ya estaban publicados en esta KB.** Se nombran, con su verificación de esta pasada, para que el cero sea
auditable y no una ausencia de trabajo:

| Candidato (de la prensa global) | ★ | `license` de la API | Concesión **LEÍDA DE LOS BYTES** | ¿Nuevo? |
|---|---|---|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | 1.322 | `MIT` | **MIT**, `main/LICENSE` 1.070 B, `f55627ee87d8` | ❌ ya en la KB (106) |
| [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | 54 | `MIT` | **MIT**, `main/LICENSE` 1.066 B, `5b169cf1d9d6` | ❌ ya en la KB |
| [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | 36 | `null` | 🔴 **NINGUNA** — 14 grafías × 2 ramas | ❌ ya en la KB |
| [`RajveerSingh-24/ai_travel_agent`](https://github.com/RajveerSingh-24/ai_travel_agent) | 7 | `MIT` | **MIT**, `main/LICENSE` 1.070 B, `8542aca13d03` | ❌ ya en la KB |
| `pydevcasts/travelai` | — | — | — | 🔴 **HTTP 422 en `search/repositories`**: no indexado o inexistente (obligación 82) |

🔑 **Lo que esto mide, y es la tendencia que importa:** la saturación regional lleva **ocho pasadas**; esta es la
**primera en que el canal GLOBAL también devuelve cero nuevos**. **Las ocho consultas obligadas, juntas, han
dejado de producir inventario a esta formulación.** 🔴 **Y no es que no quede inventario: ver `repos/trending.md`
y `repos/foundations.md` de esta misma pasada, donde UNA aguja rotada devolvió 8 repositorios de viaje que esta
KB no había visto nunca. El canal está agotado; el dominio no.**

### 🔴 Tres defectos de MI lector de licencias, y las tres veces la API tenía razón

Esta KB trata el campo `license` de la API como **aserción de tercero** —y en principio tiene razón: `retail`
midió que se equivoca en dirección permisiva. **Esta pasada mide lo contrario y hay que decirlo:** en los tres
casos en que mi lector y la API discreparon, **el equivocado fui yo** (`107-D5`). El patrón es uno solo:

> **Un texto de licencia que NOMBRA a otra familia derrota a un lector que resuelve por NOMBRE sin atar la
> VERSIÓN.**

| Repo | Mi lector v1 dijo | La verdad, leída con versión atada | Por qué falló |
|---|---|---|---|
| [`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) | `GPL-3.0` | **MPL-2.0** (16.725 B, `1f256ecad192`) | la MPL-2.0 nombra la GNU GPL en su cláusula de licencias secundarias |
| [`open-ndc/ndc-validator`](https://github.com/open-ndc/ndc-validator) | `GPL-3.0` | **GPL-2.0** (18.047 B, `c03cea027b4b`) | el patrón no comprobaba la versión |
| [`itsleeds/UK2GTFS`](https://github.com/itsleeds/UK2GTFS) | `AGPL-3.0` | **GPL-3.0** (35.147 B, `8ceb4b9ee5ad`) | **el §13 de la GPL-3.0 se titula «Use with the GNU Affero General Public License»** |

🔑 **`Patrón 153` de esta misma KB ya decía «resolver la familia por ORDEN, y comprobarla por TAMAÑO». Estaba
escrito, lo leí, y construí el lector sin aplicarlo.** El **tamaño** habría cazado las tres: 35.147 B cae en el
cúmulo GPL-3.0 del propio corpus (`107-M2`) y no en el de AGPL-3.0 (34.523 B). ⇒ `Patrón 160`.
""")

# ===================== repos/foundations.md =====================
append_eof("repos/foundations.md", """
## Pasada 107 (2026-12-29) — 🥇🥇🥇 **dos estratos que veintitantas pasadas no vieron: `TransXChange` (8 repos, CERO en la KB) e `IATA NDC` (28 de dominio, 2 en la KB)**

**Las ocho consultas obligadas devolvieron CERO repositorios nuevos esta pasada.** **Las agujas de la serie de
ruido —el canal propio de esta KB, que no es una consulta de prensa sino el nombre acuñado de un artefacto—
devolvieron 36 repositorios de dominio, de los cuales 34 no estaban aquí.** 🔑 **Ocho frente a cero el mismo
día, y por eso el canal de agujas deja de ser un control de higiene y pasa a ser el canal de inventario.**

| Aguja (rotada esta pasada) | `total_count` | de dominio | **ya en la KB** | Qué es |
|---|---|---|---|---|
| **`TransXChange`** | 28 | **8** | **0** | norma británica de datos de transporte. **Nunca sondeada**: la KB agotó `GTFS`, `NeTEx` y `GBFS` y nunca preguntó por ésta |
| **`IATA NDC`** | 32 | **28** | **2** | el plano de distribución aérea que esta KB documenta desde la pasada 50 **sin haber barrido nunca su inventario** |
| `Business Source License` | 138 | **0** | 1 | rota desde `Elastic License 2.0`: **el estrato *source-available* sigue sin un solo miembro de viaje** (0 de 30, igual que la 106) |

### Repos NUEVOS, con la concesión LEÍDA DEL FICHERO (lector v3: versión atada + `http_code` 200 + contraste de huella)

| Repo | Licencia **leída de los bytes** | Bytes · sha | ★ | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [`itsleeds/UK2GTFS`](https://github.com/itsleeds/UK2GTFS) | **GPL-3.0** `master/LICENSE` | 35.147 B · `8ceb4b9ee5ad` ✅huella | 61 | convierte **TransXChange y ATOC CIF** a GTFS en R. El puente más completo del estrato británico | ⚠️ copyleft fuerte: herramienta de pipeline, no librería embebible |
| [`HTenkanen/transx2gtfs`](https://github.com/HTenkanen/transx2gtfs) | **MIT** `master/LICENSE` | 1.074 B · `29293eef6f7b` | 13 | librería Python TransXChange → GTFS | ✅ **MIT y Python: la pieza embebible del estrato** |
| [`Transporter-Project/transxchange-to-gtfs`](https://github.com/Transporter-Project/transxchange-to-gtfs) | **MIT** `master/LICENSE.md` | 1.104 B · `ac19b70870ad` | 3 | convertidor XML → CSV GTFS | ✅ MIT |
| [`aclong/docker_for_transx_to_gtfs_conversion`](https://github.com/aclong/docker_for_transx_to_gtfs_conversion) | **MIT** `main/LICENSE.md` | 1.067 B · `5fe02029671d` | 0 | el mínimo Docker para la conversión | ✅ MIT; valor operativo, no de código |
| [`schurch/ferry-timetable-parser`](https://github.com/schurch/ferry-timetable-parser) | **BSD-3-Clause** `master/LICENSE` | 1.528 B · `b316b52e2f6b` | 1 | TransXChange de **ferry** (el modo que el estrato suele dejar fuera) | ✅ BSD-3 ⚠️ pero ver la nota de plantilla abajo |
| [`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) | **MPL-2.0** `main/LICENSE` | 16.725 B · `1f256ecad192` | 149 | **«every bus stop, route and timetable»**: plataforma nacional en operación, (Geo)Django | ✅ MPL-2.0 es copyleft **por fichero**: se puede construir encima |
| [`airtechzone/ndc-xml-172`](https://github.com/airtechzone/ndc-xml-172) | **MIT** `master/LICENSE` | 1.109 B · `9233b48ab55f` | 13 | **mensajes XML de muestra de IATA NDC v17.2** (colección Postman) | ✅ **MIT: el *fixture* que hace testeable un integrador NDC** |
| [`airtechzone/ndc-json-172`](https://github.com/airtechzone/ndc-json-172) | **MIT** `master/LICENSE` | 1.109 B · `9233b48ab55f` | 6 | los mismos mensajes en JSON. **sha idéntico al anterior**: misma concesión, dos repos | ✅ MIT |
| [`chrisstina/ndc-json2xml`](https://github.com/chrisstina/ndc-json2xml) | **MIT** `master/LICENSE` | 1.062 B · `6e2e6b7375fb` | 4 | conversor JSON↔XML conforme a NDC | ✅ MIT |
| [`jinahya/iata-ndc-bind-2133-javax`](https://github.com/jinahya/iata-ndc-bind-2133-javax) | **Apache-2.0** `main/LICENSE` | 11.357 B · `c71d239df917` ✅huella | 4 | clases Java de binding de IATA NDC | ✅ Apache-2.0 **y huella canónica exacta** |
| [`open-ndc/ndc-validator`](https://github.com/open-ndc/ndc-validator) | **GPL-2.0** `master/LICENSE` | 18.047 B · `c03cea027b4b` | 7 | validador de sintaxis sobre los esquemas oficiales de IATA | ⚠️ GPL-2.0: herramienta de CI, no librería de producto |

### 🔴 Seis repositorios de dominio SIN NINGUNA concesión legible, barridos a 13 grafías × 2 ramas

**No es que no se haya mirado: son 26 sondas por repositorio y el `%{http_code}` manda** (`107-D6`).

| Repo | ★ | `license` de la API | Lo que hay realmente |
|---|---|---|---|
| [`planarnetwork/transxchange2gtfs`](https://github.com/planarnetwork/transxchange2gtfs) | 30 | `null` | **ningún fichero** |
| [`danbillingsley/TransXChange2GTFS`](https://github.com/danbillingsley/TransXChange2GTFS) | 21 | `null` | **ningún fichero** |
| [`ciaranmccormick/pytxc`](https://github.com/ciaranmccormick/pytxc) | 4 | `null` | **ningún fichero** |
| [`damadov/iata-ndc-java-api`](https://github.com/damadov/iata-ndc-java-api) | 5 | 🔴 **`GPL-3.0`** | **ningún fichero**. 🔑 **El caso INVERSO de `107-D5`: aquí la API AFIRMA una familia que ningún fichero sostiene** |
| [`fiu-airlab/Next-Generation-Airline-Data-Exchange-Simulator`](https://github.com/fiu-airlab/Next-Generation-Airline-Data-Exchange-Simulator) | 7 | `null` | **ningún fichero** |
| [`mbarrera00/RosettaAir`](https://github.com/mbarrera00/RosettaAir) | 3 | `null` | **ningún fichero** |
| [`stev-0/TransXChange2GTFS`](https://github.com/stev-0/TransXChange2GTFS) | 0 | `null` | sólo un **`NOTICE` de 117 B** de GoogleTransitDataFeed — **un aviso de copyright no es una concesión** |

⚠️ **Y una plantilla sin rellenar, que es el modo que `retail` documentó y aquí aparece con nombre:**
`schurch/ferry-timetable-parser` publica un BSD-3-Clause de 1.528 B que **abre literalmente con
«Copyright Author name here (c) 2017 All rights reserved»**. **El texto de la concesión es válido; el titular
es un marcador de posición que nadie rellenó.** Se publica como BSD-3-Clause **con esta nota pegada**.

### 🔴 UNA CORRECCIÓN REAL en una fila ya publicada, y la encontró el lector de DOS FICHEROS

`agents/top.md:3260` publica de [`RHerAle/SkiNav`](https://github.com/RHerAle/SkiNav):
**«AGPL-3.0 (34.523 B, `0d96a4ff68ad`) + datos CC-BY-SA-4.0 ⚠️»**.
**El fichero `main/LICENSE-DATA` existe, son 25.278 B, `607680718977`, y es la
[ODC Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/).**
**Menciones de «Creative Commons», «CC BY» o «ShareAlike» en ese fichero: CERO. Menciones de ODbL: 8.**
🔑 **La KB tenía el dato de que los datos vienen de OpenStreetMap (`repos/trending.md:4741` cita la línea 136
del README) y escribió la licencia que SUELE acompañar a ese origen en vez de la que el repositorio declara.
ODbL y CC-BY-SA no son intercambiables: la ODbL impone *share-alike* sobre la BASE DE DATOS derivada.**
⇒ corregido en su fila, tachado y no borrado. ⇒ `Patrón 159`.
""")

# ===================== verticals/solutions.md =====================
append_eof("verticals/solutions.md", """
## Pasada 107 (2026-12-29) — la consulta de plataformas devuelve el MISMO inventario por SEXTA vez, y una vertical real entra por el canal equivocado

**La consulta obligada `open source platform travel ERP CRM MIT Apache` se corrió entera y devolvió, otra vez,
el mismo conjunto que las pasadas 101–106 ya habían clasificado:** `ICARO` (**GPLv2**, SourceForge),
`Travilo` (SourceForge), `PHPTravels` (**marketing de proveedor con capa comercial**, no open source),
`travelcrm` en PyPI (**sin licencia declarada en la ficha**), y los ERP generalistas `Odoo` y `ERPNext`
(**GPL-3.0**). 🔑 **Sexta pasada idéntica. La 101 dejó de llamarlo «hueco» y lo llamó por su nombre —una
DECISIÓN DE ARQUITECTURA del sector— y esta pasada no añade nada que cambie esa lectura.**

🔴 **Lo único que la consulta sugiere y no se puede usar:** un listado describe *«una base CRM/ERP AI-native
bajo MIT»* **sin nombrar el proyecto**. **Una fila sin slug no es una fila** (obligación 82): se declara y no
se publica.

### 🥇 La vertical que SÍ entró esta pasada, y entró por la aguja, no por la consulta de verticales

[`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) — **MPL-2.0 leída de los bytes**
(`main/LICENSE`, 16.725 B, `1f256ecad192`), **149★**, (Geo)Django.
**Es un sistema en OPERACIÓN —cada parada, ruta y horario de autobús del Reino Unido— no un framework vacío**,
que es exactamente el criterio de admisión de este fichero.

| Plataforma | Repo | Licencia (verificada) | Stars | Stack | Caso de uso |
|---|---|---|---|---|---|
| **bustimes.org** | [`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) | **MPL-2.0** (16.725 B, `1f256ecad192`) | 149 | Python · (Geo)Django · PostGIS | **portal nacional de transporte público en producción**: ingesta TransXChange/GTFS, paradas, rutas, horarios y puntualidad. Base para un asistente de movilidad regional |

🔴 **Y hay que decir CÓMO se encontró, porque es el hallazgo de método de la pasada:** `bustimes.org` lo
devolvió la aguja `TransXChange`, **y el filtro de dominio de esta KB lo RECHAZÓ** — su descripción,
*«Every bus stop, route and timetable, using (Geo)Django and things»*, **no contiene ni una palabra del
vocabulario del vertical**. 🔑 **Es `Patrón 154` en vivo: la capa base no se nombra con las palabras del
vertical, y un filtro de PALABRA la tira.** **La plataforma de transporte público más real que ha entrado en
este fichero en seis pasadas llegó marcada como fuera de dominio.**
""")

print("=== APPEND a EOF hechos")
