#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion al EOF de la pasada 116 (travel): agents/top.md, repos/foundations.md,
verticals/solutions.md. CERO RED (todas las sondas ya corrieron).

Convencion MEDIDA en esta pasada (no copiada de retail ni de media): estos tres
ficheros APPEND al final. La puerta ABORTA si borra una sola linea.
"""
import json, os

BLOQUES = {
"agents/top.md": """

## Agentes nuevos — pasada 116 (2026-12-29): el estrato que llega con la concesión LEÍDA, y la fila que la API habría hecho descartar

> **Toda fila de abajo:** existencia por `git ls-remote`, estrellas y `pushed_at` por
> `search/repositories`, **y licencia leída del fichero en 52 rutas** (26 nombres × 2 ramas),
> nunca del badge ni del campo `license` de la API. **Cero filas de ejemplo.**

| Agente / skill | Repo | Licencia (LEÍDA) | Ruta · bytes | ★ | Push | Qué es, y por qué importa |
|---|---|---|---|---|---|---|
| **`flyai` de Fliggy** | [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** | `main/LICENSE` · 1070 B | **1322** | 2026-11-30 | **La skill de reserva de viaje de Fliggy (grupo Alibaba) publicada como producto para terceros.** 🔑 **El actor regional no publica un canal: publica la CAPA DE AGENTE para que otro la monte** |
| **Yuntu** | [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | ✅ **MIT** | `main/LICENSE` · 1066 B | 54 | 2026-11-23 | Motor de planificación con **ruteo determinista, POIs verificados y generación anclada en hechos** (Python). 📌 **Es la arquitectura que esta KB lleva recomendando: el LLM redacta, el solver decide** |
| Travel Guide (ZTM) | [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | ✅ **MIT** | `main/LICENSE` · 1072 B | 120 | 2026-12-24 | Guía de actividades por destino (TypeScript). ⚠️ **Proyecto de COMUNIDAD DE APRENDIZAJE, no de producto: útil como UI de partida, no como motor** |
| Trip Optimizer | [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | 🔴 **SIN concesión en 52 rutas** (la API también dice `null`) | — | 36 | 2026-04-02 | Optimiza planes con patrón *autoresearch*. 🔴 **NO USABLE en un entregable: se publica la fila para que nadie la vuelva a buscar, con el motivo al lado** |

🔑 **Los tres primeros son los únicos repositorios de AGENTE genuinamente nuevos que las ocho
consultas obligadas produjeron esta pasada, y los tres vienen de la mitad GLOBAL del canal.** Las
cuatro consultas regionales dieron **0** (decimosexta pasada consecutiva, ver
`verticals/solutions.md`).

📌 **Y la lección de `retail` 89 aplicada aquí en vez de citada:** las búsquedas globales también
devolvieron agentes de propósito general con licencia verificada (OpenHands, browser-use, CrewAI,
Agno). **No son de viaje y NO se escriben en esta tabla.** Padding con concesión verificada sigue
siendo padding.

### 🔴 La fila que la API habría hecho descartar, y van dos independientes

| Repo | Dice la **API** | Dice el **FICHERO** | Ruta · bytes | Consecuencia |
|---|---|---|---|---|
| [pedrordgs/RailML-Utilities](https://github.com/pedrordgs/RailML-Utilities) | `None` | ✅ **MIT** | `master/LICENSE` · 1072 B | **Es el repo MÁS ESTRELLADO del estrato railML (15★) y la API lo deja sin licencia** |
| [SebAlbert/osm2railML](https://github.com/SebAlbert/osm2railML) | `NOASSERTION` | 🔴 **GPL-3.0** | `master/LICENSE` · 32 892 B | La API oculta un copyleft FUERTE: el error va en dirección **permisiva** |

🔑 **Las dos discrepancias van en direcciones OPUESTAS y por eso ninguna regla de «fíate de la API»
sirve:** una haría descartar software usable, la otra haría **embarcar GPL-3.0 en un entregable
creyéndolo sin licencia.** ⇒ `Patrón 204`.
""",

"repos/foundations.md": """

## Estrato railML — pasada 116 (2026-12-29): el formato de intercambio ferroviario europeo, 115 pasadas sin publicar

> La aguja `railML` devolvió **30 fuertes de 30 devueltos** sobre un `total_count` de **46**: el
> estrato cabe casi entero en una sonda. **16 sondeados con la concesión leída del fichero en 52
> rutas.** Es el estrato que cierra el hueco `NeTEx`/`railML` que la 115 dejó abierto.

| Repo | Licencia (LEÍDA) | Ruta · bytes | ★ | Push | Qué hace | ¿Base para AI? |
|---|---|---|---|---|---|---|
| [pedrordgs/RailML-Utilities](https://github.com/pedrordgs/RailML-Utilities) | ✅ **MIT** 🔴 *(la API dice `None`)* | `master/LICENSE` · 1072 B | 15 | 2021-06-23 | Validador de railML | **sí, sin condiciones**; 66 meses sin push |
| [tomjamesis/RailML](https://github.com/tomjamesis/RailML) | ✅ **Apache-2.0** | `master/LICENSE` · 11 357 B | 2 | 2022-12-08 | Pila completa para varias versiones del estándar | **sí, con patente** |
| [Matdata-eu/raillML-to-ERA](https://github.com/Matdata-eu/raillML-to-ERA) | ✅ **Apache-2.0** | `main/LICENSE` · 11 357 B | 5 | 2026-03-06 | **railML 3 → el registro de infraestructura de la ERA** (la agencia ferroviaria europea) | **sí, con patente** — y es el puente a norma de la UE |
| [sesam-community/railml-elements](https://github.com/sesam-community/railml-elements) | ✅ **Apache-2.0** | `master/LICENSE` · 11 357 B | 1 | 2023-07-17 | Extrae elementos de lotes de ficheros railML | **sí, con patente** |
| [keepsky/Railml_simulator](https://github.com/keepsky/Railml_simulator) | ✅ **MIT** | `main/LICENSE` · 1072 B | 0 | 2026-01-29 | Simulador sobre railML | **sí, sin condiciones** |
| [keepsky/Railml_editor](https://github.com/keepsky/Railml_editor) | ✅ **MIT** | `main/LICENSE` · 1067 B | 0 | 2026-03-19 | Editor de railML | **sí, sin condiciones** |
| [stefan-panescu/py-qt-railml-cad](https://github.com/stefan-panescu/py-qt-railml-cad) | ✅ **MIT** | `main/LICENSE.md` · 1065 B | 0 | 2026-10-29 | CAD de topología en PyQt | **sí, sin condiciones** |
| [finnishtransportagency/infra2railml](https://github.com/finnishtransportagency/infra2railml) | 🔴 **EUPL-1.2** | `master/LICENSE` · 13 958 B | 11 | 2023-12-15 | Infraestructura finlandesa → railML (**agencia nacional**) | sí, **pero EUPL-1.2** |
| [SebAlbert/osm2railML](https://github.com/SebAlbert/osm2railML) | 🔴 **GPL-3.0** *(la API dice `NOASSERTION`)* | `master/LICENSE` · 32 892 B | 5 | 2017-03-24 | OpenStreetMap → infraestructura railML | sí, **copyleft fuerte** |
| [atilli/RailMLViewer](https://github.com/atilli/RailMLViewer) | 🔴 **GPL-3.0** | `master/LICENSE` · 35 147 B | 1 | 2022-02-22 | Visor de datos railML | sí, **copyleft fuerte** |

### 🔴 Los seis del mismo estrato que NO conceden, medidos en 52 rutas cada uno

| Repo | ★ | Push | Quién lo publica |
|---|---|---|---|
| [trafikverket/railML-implementation-ertms-interlocking](https://github.com/trafikverket/railML-implementation-ertms-interlocking) | 1 | **2026-11-13** | 🔴 **Trafikverket, la ADMINISTRACIÓN FERROVIARIA SUECA** |
| [trafikverket/railML-docs](https://github.com/trafikverket/railML-docs) | 1 | **2026-12-10** | 🔴 **Trafikverket** — y es el repo de DOCUMENTACIÓN del estándar |
| [fuzzysolutions/RailQGIS](https://github.com/fuzzysolutions/RailQGIS) | 3 | 2017-09-05 | Plugin de import/export para QGIS |
| [simulate-digital-rail/railml-exporter](https://github.com/simulate-digital-rail/railml-exporter) | 0 | 2025-11-06 | Proyecto académico alemán |
| [Moritz-Schmidt/dtakt-railml2netzgrafik](https://github.com/Moritz-Schmidt/dtakt-railml2netzgrafik) | 0 | 2025-06-20 | **Deutschlandtakt → editor de netgraph de SBB** |
| [crahmig/railML3](https://github.com/crahmig/railML3) | 1 | 2014-12-15 | Desarrollo de la versión 3 del estándar |

🔑 **`Patrón 173`, OCTAVA pasada, y esta vez con las dos de la autoridad sueca, una de ellas con push
de hace diecinueve días.** El marcador queda **3 organismos que conceden** (UIC/OSDM Apache-2.0,
IATA-Cargo/ONE-Record MIT, MobilityData) **contra 5 que no** (HTNG, VDV, ACI, ITxPT, **Trafikverket**).

📌 **Lectura de vertical, y contradice la intuición:** de los 16, **7 son permisivos con la concesión
leída** y los tres `Apache-2.0` comparten el mismo fichero de **11 357 B** — pero **los que mantienen
el estándar (Trafikverket, crahmig/railML3) son justo los que no conceden.** **Lo usable lo publican
el integrador y el individuo; la autoridad publica y no otorga.**

## 🔴 El puente EDIFACT → norma global EXISTE, y la 115 lo declaró inexistente por un problema de NOMBRE

La 115 cerró el censo de puentes con *«**EDIFACT/PADIS** → NDC: **1** candidato examinado, consulta de
cierre `padis ndc converter`, `total_count` **0**»* y concluyó que el puente no existe. **Existe.**

| Repo | Licencia (LEÍDA, 52 rutas) | ★ | Creado | Push | Qué hace |
|---|---|---|---|---|---|
| [UICrail/EDIFACT_to_GTFS_with_attributes](https://github.com/UICrail/EDIFACT_to_GTFS_with_attributes) | 🔴 **SIN concesión en 52 rutas** (API: `null`) | 1 | 2026-06-15 | 2026-06-29 | **Conversor BIDIRECCIONAL `EDIFACT SKDUPD` ↔ `GTFS`** (Python), **de la cuenta propia de la UIC**, con preservación de atributos ASD/SER en `trip_od_attributes.txt` |

🔑 **El hueco era de NOMENCLATURA, por partida doble:** la consulta de cierre usó el nombre del
**subconjunto** EDIFACT (`PADIS`) y la **norma global equivocada** (`NDC`). El mensaje de horario
ferroviario se llama **`SKDUPD`** y su norma global es **`GTFS`, no NDC**. La aguja `SKDUPD`
—`total_count` **1**— lo devuelve en el primer resultado.

🔴 **Y aun así, la conclusión OPERATIVA de la 115 sobrevive entera, por tres bloqueos independientes
y los tres medidos:**
1. **No publica concesión en 52 rutas** y la API dice `null`.
2. **Su dependencia documentada no es instalable:** el README manda `pip install merits`, y
   **`https://pypi.org/pypi/merits/json` devuelve `404 Not Found`** (MERITS es la base de horarios
   de la UIC, producto de socios).
3. **1 estrella y un solo push** desde su creación en junio de 2026.

📌 **Para una propuesta eso se dice así y no de otra manera: «el conversor existe, lo publica el
propio organismo, y no se puede usar» — que es MÁS fuerte que «no existe», porque nombra al dueño de
la decisión.** ⇒ `Patrón 203`.
""",

"verticals/solutions.md": """

## Pasada 116 (2026-12-29) — el organismo que sí publica, la licencia que no es de software, y lo que esta pasada NO halló

### 🔴 `UICrail`: 26 repositorios, CERO permisivos, y 16 bajo una licencia de CONTENIDO

La 113 estableció que **la UIC concede OSDM bajo Apache-2.0** y la registró como *«el primer
organismo de norma del vertical que concede»*. Esta pasada mide **la cuenta entera** y el resultado
obliga a matizar esa frase:

| Licencia que declara la API | Repos | Ejemplos |
|---|---|---|
| **`CC-BY-SA-4.0`** | **16** | `SemanticRSM`, `RSM-Topology`, `RSM-OPE`, `CDM-RSM`, `RSM-GEO`, `RSM-LRS`, `CDM-Signalling` |
| `EUPL-1.2` | 2 | `CDM-MOTIONAL`, `OntoRailAppUserWiki` |
| `null` (sin concesión) | 6 | **`EDIFACT_to_GTFS_with_attributes`**, `SFERA-public`, `FRMCSSandbox`, `RSM`, `IRSe50405` |
| `NOASSERTION` | 1 | `CDM-EULYNX` (versión OWL del modelo de señalización EULYNX) |
| ✅ **MIT / Apache-2.0 / BSD / ISC** | 🔴 **0** | **ninguno** |

**Verificado leyendo el fichero, no el badge:** `UICrail/SemanticRSM` → `main/LICENSE`, **20 139 B**,
primera línea *«Attribution-ShareAlike 4.0 International»*; `UICrail/CDM-MOTIONAL` → `main/LICENSE`,
**13 800 B**, *«EUROPEAN UNION PUBLIC LICENCE v. 1.2»*.

🔑 **`CC-BY-SA-4.0` no es una licencia de software: es una licencia de CONTENIDO, y lleva
ShareAlike.** Lo que está bajo ella son **ontologías** (topología de vía, operaciones de tren,
señalización, referenciación lineal ISO 19148) — exactamente el tipo de artefacto que un estudio
**embebe** en un entregable. 📌 **Un modelo semántico con ShareAlike no se «usa»: se hereda.**
🔴 **Antes de meter una ontología RSM en una entrega hay que leer esa cláusula, porque Creative
Commons no fue escrita para código y no resuelve patentes ni distribución de binarios.**

⇒ **El marcador correcto de `Patrón 173` no es «el organismo concede o no concede», es
POR REPOSITORIO:** la misma UIC concede Apache-2.0 en OSDM, CC-BY-SA en sus ontologías y **nada** en
su conversor EDIFACT↔GTFS. ⇒ `Patrón 205`.

### Lo que esta pasada NO halló, y lo dice (obligación 82)

- 🔴 **Ninguna plataforma vertical nueva de hotel o agencia: DECIMOSEXTA pasada consecutiva.** La
  consulta global `open source platform travel ERP CRM MIT Apache` devolvió **exactamente lo de
  siempre**: **Icaro (GPLv2)**, **Travilo** (licencia no declarada en la fuente), **`travelcrm`** (sin
  licencia en la fuente) y **PHPTravels** (producto comercial de pago). **Ninguna MIT/Apache
  verificable y ninguna nueva respecto de QloApps/Odoo.** Lo permisivo que devolvió es **genérico, no
  de viaje**: Huly (Apache-2.0), Krayin (MIT), Apache OFBiz (Apache-2.0).
- 🔴 **Las CUATRO consultas regionales devolvieron 0 repositorios nuevos verificados: DECIMOSEXTA
  pasada consecutiva.** Se declara con el número delante para que **no parezca cobertura**.
- 🔴 **El directorio sectorial `aiagentsdirectory.com/category/travel` publica literalmente
  «0 agentes, 0 gratuitos, 0 open source»**: es una página PLANTILLA sin datos. 📌 **Una fuente que
  devuelve ceros no es una medida de que no haya nada; es una fuente vacía, y se distingue.**
- 🔴 **`*.europa.eu` (DECIMOTERCERA pasada), `camara.leg.br`, `senado.leg.br` y
  `www.phocuswright.com` siguen inalcanzables desde este entorno de ingesta.** Declarado, no omitido.
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA CUARTA pasada sin concesión.**
""",
}

res = {}
for ruta, bloque in BLOQUES.items():
    previo = open(ruta, encoding="utf-8").read()
    n_antes = len(previo.splitlines())
    assert bloque not in previo, f"ABORTA: el bloque de {ruta} ya esta"
    nuevo = previo.rstrip("\n") + "\n" + bloque
    open(ruta, "w", encoding="utf-8").write(nuevo)
    releido = open(ruta, encoding="utf-8").read()
    n_desp = len(releido.splitlines())
    # la puerta: ni una linea borrada, y el prefijo intacto
    assert releido.startswith(previo.rstrip("\n")), f"ABORTA: {ruta} perdio prefijo"
    assert n_desp > n_antes, f"ABORTA: {ruta} no crecio"
    assert releido.count(bloque) == 1, f"ABORTA: {ruta} duplico el bloque"
    res[ruta] = {"lineas_antes": n_antes, "lineas_despues": n_desp,
                 "anadidas": n_desp - n_antes, "borradas": 0}
json.dump(res, open("compose/pasada116_insercion_eof.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
