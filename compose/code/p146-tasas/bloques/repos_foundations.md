
## Pasada 146 (2026-12-31) — Un QUINTO canal de declaración de licencia: el directorio `LICENSES/` de REUSE, que ningún barrido de raíz puede ver

> **Censo de ruido #86** (publicación canónica en `agents/top.md`).

Esta KB tenía cuatro canales de declaración medidos: el **fichero de concesión**, la **insignia del
README**, el **`package.json`** y el **título de alcance recortado** (*«MIT License (code only)»*).
La pasada 146 añade el quinto, y lo añade porque un barrido de **20 grafías** sobre la **rama por defecto
real** devolvió `0` para seis repositorios y **cuatro de los seis sí declaran**.

### `KDE/itinerary` — el caso que nombra el canal

`master`, **20 grafías de raíz: 0**. Y sin embargo:

| Ruta | Estado |
|---|---|
| `LICENSES/Apache-2.0.txt` | ✅ 200 |
| `LICENSES/CC0-1.0.txt` | ✅ 200 |
| `LICENSES/BSD-3-Clause.txt` | ✅ 200 |
| `REUSE.toml` | ✅ 200 — `SPDX-PackageName = "KDE Itinerary"`, `SPDX-License-Identifier: CC0-1.0` en la cabecera del propio fichero |

**`KDE/itinerary` cumple REUSE**: la concesión no vive en la raíz, vive **por fichero** en cabeceras
SPDX y el directorio `LICENSES/` guarda los textos. La celda de esta KB decía *«badge `NOASSERTION`, **no
leída por bytes**»* — y era verdad que no se había leído, pero **no porque no hubiera nada que leer**.
⇒ **`Patrón 316`.** 🔑 **KDE es el adoptante canónico de REUSE: no es un caso raro, es el caso que
cualquier barrido de raíz va a seguir fallando en todo proyecto KDE, Linux Foundation o FSFE.**

### Los otros tres que declaran fuera del fichero

| Repo | Canal | Lo que declara |
|---|---|---|
| [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata) | README | **CC-BY-4.0** — y es una licencia de **DATO**, no de código. Lo que publica son padrones de aeropuertos y ciudades |
| [`kat-djc/aphis-inspection-citations-flags`](https://github.com/kat-djc/aphis-inspection-citations-flags) | README | **TRES concesiones en un repo**: informes originales en **dominio público**, los CSV generados en **CC-BY-SA-4.0**, el **código en MIT** |
| [`camunda/camunda`](https://github.com/camunda/camunda) | README → `licenses/` | 🔴 **`Camunda License 1.0`** (*fuente disponible*, **no** open source) **excepto partes bajo Apache-2.0**. Ver `verticals/solutions.md` |

🔑 **`kat-djc/...` es el `Patrón 312` de la 145 al revés**: allí una FUENTE DE DATOS (`OpenStreetMap`) se
trató como familia de licencia; aquí un solo repositorio lleva **licencia de código, licencia de dato y
dominio público a la vez**, y una celda con un solo campo de licencia **no puede decir la verdad sobre
él**. ⇒ se anota con los tres, no con el primero.

### Los seis fundacionales de la clase, leídos

| Repo | Rama | Ruta | Licencia (BYTES) | Bytes |
|---|---|---|---|---|
| [`google/transit`](https://github.com/google/transit) | `master` | `LICENSE` | ✅ **Apache-2.0** | 11.328 |
| [`MobilityData/gbfs-json-schema`](https://github.com/MobilityData/gbfs-json-schema) | `master` | `LICENSE` | ✅ **Apache-2.0** | 11.358 |
| [`OFA-Sys/Chinese-CLIP`](https://github.com/OFA-Sys/Chinese-CLIP) | `master` | **`MIT-LICENSE.txt`** | ✅ **MIT** | 1.264 |
| [`cquest/aixmParser`](https://github.com/cquest/aixmParser) | `master` | `LICENSE.txt` | ✅ **WTFPL v2** | 484 |
| [`ClickHouse/adsb.exposed`](https://github.com/ClickHouse/adsb.exposed) | `main` | `LICENSE` | ✅ **Creative Commons** (cuerpo de 16.696 B) | 16.696 |
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | 🔴 **`trunk`** | `LICENSE` + `NOTICE` | ✅ **Apache-2.0** | 13.759 + 166 |

✅ **Se cierra una línea que esta KB llevaba abierta.** La 145 publicó que `cquest/aixmParser` *«lleva
WTFPL por badge y nunca por bytes»*. **Ahora está por bytes**: `master/LICENSE.txt`, **484 B**, *«DO WHAT
THE FUCK YOU WANT TO PUBLIC LICENSE, Version 2, December 2004»*. **La insignia tenía razón.**

🔴 **Y el `NOTICE` de `apache/ofbiz` NO es una concesión**: 166 B que dicen *«Apache OFBiz, Copyright
2001-2017 The Apache Software Foundation»*. Es la lección de `retail 89` —*«21 de 38 miembros del residuo
no son concesiones: 14 son ficheros de PARÁMETROS de plantilla, 3 son `NOTICE`»*— y por eso el `NOTICE`
se cuenta aparte y no como segundo hallazgo.
