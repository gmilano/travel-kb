#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PREPEND en los dos `trending.md` -- pasada 110 (travel).
🔴 Obligacion 113: toda edicion se ancla con un CONTEO de coincidencias.
🔴 `108-D8`: APPEND-ONLY no significa "subcadena contigua": un PREPEND parte el cuerpo por
   disenyo. Lo que debe quedar intacto es LA HISTORIA DESDE LA SECCION FECHADA ANTERIOR A EOF.
"""
import os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

AGENTES = """## 2026-12-29 — pasada 110: 🥇🥇🥇 **la receta que la 109 publicó como norma de admisión rechaza 13 de 16 repositorios reales en cuanto se la saca de su muestra, y la 109 la publicó con «FN 0,0000»**

> **Serie de ruido #50** (`compose/pasada110_serie_ruido.py`), **obligación 124**:
> `compose/pasada109_ruido_resultado.json` campo `serie` = **49**, y el máximo LEÍDO en los ocho
> ficheros es también **49** ⇒ **#50**. **No del campo `travel: 23`** (26 ids por debajo).
> Agujas de esta pasada: **`TRIAS`**, **`OJP`** y **`CIF`**, las tres de la nominación 2.

### 🥇🥇🥇 `110-M2` — El hallazgo de la pasada, y NO estaba sellado: *fuera de muestra* no es un matiz, es un factor de ocho

La 109 cerró recomendando, con negrita y como **«la receta que gobierna este archivo desde hoy»**,
`pertenece_v2` con los 11 términos descontaminados y sin el `OR capa` — **«FN 0,0000 y FP 0,0000 en las dos
clases»**. Las dos clases eran el **oro ciego de la 108** y **`SIRI-29`**, y las dos estaban ya sobre la mesa
cuando se eligieron los 11 términos.

🔑 **Esta pasada le dio a esa receta 16 repositorios de dominio que no había visto nunca** —los positivos
etiquetados a mano de las agujas `TRIAS` y `OJP`— **y rechazó 13.**

| Clase | Procedencia | FN de `pertenece_v2(11)` |
|---|---|---|
| Oro ciego de la 108 (55 positivos) | **en muestra**: los 11 términos se eligieron con ella delante | **0,0000** |
| `SIRI-29` (29 negativos) | **en muestra** | FP **0,0000** |
| **`TRIAS` + `OJP` (16 positivos a mano)** | 🥇 **FUERA DE MUESTRA, sondeada hoy** | 🔴 **0,8125 — 13 de 16** |

**Y la causa se puede nombrar, que es lo que la convierte en arreglable:** los 11 términos cubren el
**vehículo y el horario** (`bus`, `coach`, `metro`, `tube`, `timetable`, `stop`, `route`, `departure`,
`arrival`) pero **no cubren la capa de NORMA DE PLANIFICACIÓN DE VIAJE**. Cada repositorio de `OJP` se
describe como *«Open Journey Planner»*, y **`journey` no está en el vocabulario**. De los 16, los únicos 3
que pasan lo hacen por la palabra `transport`, y ninguno por las otras diez.

🔴 **Lo que esto le hace a `109-P1a`:** aquel acierto ya se publicó como HUECO porque el oro ciego no podía
ver el desplazamiento de error. **Ahora se sabe que tampoco podía ver el falso negativo**, y que el 0,0000
que lo coronó era una propiedad **de la muestra**, no del filtro. ⇒ **OBLIGACIÓN 138, propuesta: ninguna
receta se publica como norma de admisión sin una clase FUERA DE MUESTRA, y la clase fuera de muestra se
obtiene DESPUÉS de congelar el vocabulario.**

### 🥇🥇 `110-P2` — La fábrica de negativos existe, y la aguja que la surte yerra en LAS DOS DIRECCIONES a la vez

La nominación 2 pidió sondear tres siglas homónimas y preguntar cuántas fabrican ≥ 10 negativos difíciles.

| Aguja | `total_count` | devueltos | positivos **a mano** | negativos | **DIFÍCILES** | nuevos de dominio | firma `Patrón 164` |
|---|---|---|---|---|---|---|---|
| **`TRIAS`** | 899 | 30 | 4 | 26 | 🥇 **11** | **4** | 🔴 no |
| **`OJP`** | 635 | 30 | **12** | 18 | 0 | 🥇 **10** | 🔴 no |
| **`CIF`** | **40.729** | 30 | **0** | **30** | 0 | 0 | ✅ **sí** |

- ✅ **`110-P2b` ACIERTO:** `TRIAS` fabrica **11 negativos difíciles**, exactamente como `SIRI` fabricó 11.
  **Es la segunda aguja homónima que surte una clase de prueba, y la fábrica queda demostrada.**
- 🔴 **`110-P2a` REFUTADA, 1 de 3:** sólo `CIF` presenta la firma de `Patrón 164`. 🔑 **Y la refutación
  enseña algo: `TRIAS` y `OJP` son homónimas Y PRODUCTIVAS A LA VEZ** — 899 y 635 resultados, con 4 y 12
  artefactos reales dentro. **La homonimia no implica `total_count` alto, y `Patrón 164` sólo reconoce a las
  homónimas MASIVAS.** ⇒ `Patrón 172`.
- ✅ **`110-P2d` ACIERTO (y es la cláusula de la obligación 137): 14 repositorios de dominio nuevos**, el
  mismo día en que las ocho consultas obligadas dan **0** por **undécima** vez.

### 🔴 Y la medida que la obligación 137 obliga a poner al lado: `capa_de()` yerra en las DOS direcciones, en la MISMA sonda

| Aguja | `capa_de` dice dominio | a mano son | error |
|---|---|---|---|
| `TRIAS` | 15 | **4** | 🔴 **+11 FALSOS POSITIVOS** (todos por el token `trias`) |
| `OJP` | 5 | **12** | 🔴 **−7 FALSOS NEGATIVOS** |
| `CIF` | 0 | 0 | ✅ coinciden |

🔑 **Trece pasadas de esta KB han discutido `capa_de` midiendo UNA dirección cada vez. En una sola sonda de
60 fichas yerra en las dos, y en sentidos opuestos según la aguja.** 📌 **Los 11 falsos positivos de `TRIAS`
son el caso `siri` otra vez, con otra sigla: `trias-lab`, `triasteam` (blockchain), `lareaulab/Trias` (mRNA),
`trias-project/trias` (especies invasoras), `rjoberon/trias-algorithm` (conceptos triádicos) y
`dwb/trias` (**un proxy HTTP sobre SSH**).**

### ✅ `110-P3` — Y el arreglo, que esta vez SÍ se midió en las dos direcciones antes de publicarse

Barrido término a término de los **128** de `CAPAS` contra `SIRI-29`, con el FN sobre los 55 positivos del
oro ciego **en la columna de al lado** (obligación 137, estrenada en esta pasada):

| Término quitado | FP estrato DIFÍCIL (11) | FN de 55 | veredicto |
|---|---|---|---|
| — (base) | **11/11 = 1,0000** | 9/55 | — |
| 🥇 **`siri`** | ✅ **0/11 = 0,0000** | ✅ **9/55, SIN CAMBIO** | ✅ **gratis** |
| `ndc` | 11/11 | 🔴 10/55 | empeora las dos |
| `transxchange` | 11/11 | 🔴 **23/55** | empeora mucho |

✅ **`110-P3b` y `110-P3c` ACIERTO: un solo término explica el 100 % del falso positivo del estrato difícil, y
quitarlo no cuesta ni una recuperación.** 🔑 **Esta vez el par se selló junto, y por eso se puede publicar la
receta sabiendo que no es un desplazamiento de error** — que es literalmente para lo que nació la 137.

🔴 **Pero el barrido trae su propio límite, y se dice:** de los **128** términos, **sólo 3** cambian algo al
quitarse. **Los otros 125 no están limpios: están SIN EXAMINAR**, porque no hay clase negativa que los
ejercite. **`110-P3d` REFUTADA**: las **10 de 10** siglas que la nominación 3 señaló a ojo (`siri`, `otp`,
`h3`, `trias`, `crs`, `rms`, `ota`, `pms`, `gds`, `visa`) **sí están** en el vocabulario — yo predije ≤ 7.
📌 **Y `trias` acaba de pasar de «sospechosa a ojo» a «11 falsos positivos medidos»: la lista a ojo iba bien
encaminada y el vocabulario tiene 39 términos de ≤ 5 caracteres (0,3047), no los 20 que yo supuse.**
"""

REPOS = """## 2026-12-29 — pasada 110: **el estrato de la NORMA DE PLANIFICACIÓN DE VIAJE (`OJP` / `TRIAS`): 11 repositorios nuevos con la concesión LEÍDA, y los DOS repos del organismo de norma sin concesión en 44 rutas**

### `110-P2d` — Lo que las dos agujas productivas devolvieron, con la licencia leída DEL FICHERO

**`OJP`** es **CEN/TS 17118** (*Open Journey Planning*) y **`TRIAS`** es **VDV 431-2**, la norma alemana de
información al viajero. **Esta KB tenía 2 de los 16 artefactos reales que las dos agujas devuelven.**
Barrido de concesión: **22 nombres × 2 ramas = 44 rutas por repo**, con control positivo y negativo del canal
`raw` antes de juzgar.

| Repo | Licencia (**leída del fichero**) | ★ | Último push | Qué es |
|------|-----------------|---|-------------|--------|
| [openTdataCH/ojp-demo-app-src](https://github.com/openTdataCH/ojp-demo-app-src) | **MIT** (`LICENSE.txt`@main, 1.121 B) | 20 | 2026-12-11 | GUI de demostración de OJP del open-data suizo |
| [andaryjo/trias-client](https://github.com/andaryjo/trias-client) | **ISC** (`LICENSE.md`@main, 720 B) | 21 | 2023-10-10 | Cliente Node.js ligero para APIs TRIAS de transporte público |
| [openTdataCH/ojp-ios](https://github.com/openTdataCH/ojp-ios) | **MIT** (`LICENSE`@main, 1.122 B) | 10 | 2026-11-03 | SDK de Open Journey Planner para iOS y el resto de plataformas Apple |
| [openTdataCH/ojp-js](https://github.com/openTdataCH/ojp-js) | **MIT** (`LICENSE`@main, 1.068 B) | 7 | 2026-12-04 | SDK JavaScript de OJP |
| [JonasJoKuJonas/homeassistant-trias](https://github.com/JonasJoKuJonas/homeassistant-trias) | **MIT** (`LICENSE`@main, 1.062 B) | 7 | **2026-12-18** | Salidas en tiempo real y planificación de viaje (ÖPNV) vía API TRIAS para Home Assistant |
| [openTdataCH/ojp-sdk](https://github.com/openTdataCH/ojp-sdk) | **MIT** (`LICENSE`@main, 1.068 B) | 6 | 2025-06-06 | Meta-repo del SDK de OJP |
| [openTdataCH/ojp-adapter](https://github.com/openTdataCH/ojp-adapter) | 🥇 **Apache-2.0** (**`LICENCE`**@main, 11.357 B, + `NOTICE` 408 B) | 6 | 2025-03-20 | Librería OJP que simplifica el manejo de petición/respuesta |
| [kiliankoe/Trias](https://github.com/kiliankoe/Trias) | **MIT** (`LICENSE`@master, 1.073 B) | 4 | 2020-12-20 | Librería cliente de TRIAS |
| [bliksemlabs/ojp-java-model](https://github.com/bliksemlabs/ojp-java-model) | **EUPL-1.2** (`LICENSE.txt`@master, 13.793 B) | 3 | 2024-04-19 | Genera las clases Java de los XSD de OJP |
| [openTdataCH/ojp-android](https://github.com/openTdataCH/ojp-android) | **MIT** (`LICENSE`@main, 1.068 B) | 2 | 2026-11-10 | SDK Android de OJP |
| [schlpbch/ojp-rest-api](https://github.com/schlpbch/ojp-rest-api) | **Apache-2.0** (`LICENSE`@main, 11.367 B) | 1 | 2021-07-02 | Expone parte de la API OJP como servicio REST |

⚠️ **Nueve de las once tienen menos de 25 estrellas y se publican igual, con el dato delante:** son
**implementaciones de norma**, no productos. **Cinco tienen push de los últimos dos meses de 2026.**
📌 **Nueve de las once son MIT, ISC o Apache-2.0: el estrato es construible.** La excepción es
`bliksemlabs/ojp-java-model` (**EUPL-1.2**, copyleft europeo con cláusula de compatibilidad).

### 🥇 `110-D9` arreglado ANTES de publicar: `LICENCE` con C, y es la tercera KB de la flota que lo paga

`openTdataCH/ojp-adapter` envía su Apache-2.0 en **`LICENCE`** — **el deletreo británico**. Un barrido de
cuatro nombres lo habría publicado como **sin concesión**, que es exactamente el `89-D9` de `retail`
(*«`gs1/GS1DigitalLinkToolkit.js` ships `LICENCE`, the BRITISH spelling»*). ✅ **Esta pasada barrió 22 × 2
desde el principio y lo cazó.** 🔑 **La lección estaba comprada por otra KB de la flota y esta vez se aplicó
antes de pagarla otra vez.**

### 🔴 Y el hallazgo incómodo: **el ORGANISMO DE NORMA publica y NO concede**, por segunda pasada seguida

| Repo | Qué es | Concesión |
|---|---|---|
| [VDVde/TRIAS](https://github.com/VDVde/TRIAS) | **VDV 431-2 TRIAS**, la norma misma | 🔴 **NINGUNA en 22 nombres × 2 ramas = 44 rutas** |
| [VDVde/OJP](https://github.com/VDVde/OJP) | **CEN/TS 17118:2017**, API abierta de planificación de viaje distribuida | 🔴 **NINGUNA en 44 rutas** |
| [openmove/ojp-middleware](https://github.com/openmove/ojp-middleware) | Middleware de OJP a OpenTripPlanner | 🔴 **NINGUNA en 44 rutas** |

🔑 **Los dos repositorios del `VDVde` —el organismo que PUBLICA las normas— son precisamente los dos sin
concesión.** La 109 encontró lo mismo en `openTdataCH/siri-sx` y `hfjelstad/Profile_Documentation_SIRI`.
📌 **El patrón, ya con cinco casos: en esta industria la NORMA se publica en abierto y NO SE CONCEDE, mientras
las IMPLEMENTACIONES de terceros sí llevan MIT.** ⇒ `Patrón 173`. **Para un encargo: el XSD normativo se lee
del repo del organismo pero NO se redistribuye; lo redistribuible es el SDK de tercero.**

### 📌 El campo `license` de la API, contra el fichero: 11 de 11 de acuerdo

`Patrón 166` advierte que el campo `license` de la API es **una aserción de tercero**. Esta pasada **coincidió
con el fichero en las 11 filas**, y se dice igual que se dicen los desacuerdos. 🔴 **La única discrepancia es
de MI lector, no de la API:** la API resuelve **`EUPL-1.2`** y mi `familia_de()` devuelve **`EUPL`** sin
versión (`110-D8`). **Se publica la versión de la API con la procedencia dicha.**
"""

def prepend(fichero, bloque, ancla):
    t = open(fichero, encoding="utf-8").read()
    n = len(re.findall(ancla, t, re.M))
    print(f"=== {fichero}: ancla `{ancla}` -> {n} coincidencia(s)")
    if n != 1: sys.exit(f"🔴 ABORTA: se esperaba 1 coincidencia, hay {n} (obligacion 113)")
    hist_antes = t[re.search(ancla, t, re.M).start():]
    lineas_antes = len(t.split("\n"))
    nuevo = re.sub(ancla, bloque.rstrip() + "\n\n" + r"\g<0>", t, count=1, flags=re.M)
    if hist_antes not in nuevo: sys.exit("🔴 ABORTA: la historia previa no sobrevive intacta")
    open(fichero, "w", encoding="utf-8").write(nuevo)
    print(f"    ✅ {lineas_antes} -> {len(nuevo.split(chr(10)))} lineas; historia previa INTACTA "
          f"({len(hist_antes.split(chr(10)))} lineas desde la seccion de la 109 a EOF)")

prepend("agents/trending.md", AGENTES, r'^## 2026-12-29 — pasada 109: 🥇🥇🥇')
prepend("repos/trending.md",  REPOS,   r'^## 2026-12-29 — pasada 109: \*\*una aguja desambiguada')
