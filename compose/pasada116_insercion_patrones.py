#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Patrones 203-208 de la pasada 116 (travel) -> compose/patterns.md (APPEND al EOF).
CERO RED. La serie de patrones se midio en codigo: maximo 202 => el siguiente es 203
(116-D4: `Patr[oó]n` NO coincide con `Patrón`; el operador correcto es `Patr.{0,4}n`)."""
import json, re

BLOQUE = """

## Patrón 203 — El puente a norma global se busca por el NOMBRE DEL MENSAJE, no por el de la familia ni el de la norma de destino

**Qué pasó:** la 115 censó el puente `EDIFACT/PADIS → NDC` con la consulta `padis ndc converter`,
obtuvo `total_count` **0** y lo declaró hueco estructural. La 116 preguntó por **`SKDUPD`** —el nombre
del MENSAJE de horario— y lo encontró en el **primer resultado**, publicado por la propia UIC.

**La receta, para no repetirlo en ningún vertical:**

```
MAL:  <familia EDIFACT> + <norma de destino que yo supongo>   ->  padis ndc converter      => 0
BIEN: <NOMBRE DEL MENSAJE> + <norma de destino REAL del modo>  ->  SKDUPD                  => 1 (acierto)
```

1. **Averigua el nombre del MENSAJE antes de buscar.** EDIFACT no es una norma: es un sobre. Lo que
   se convierte es `SKDUPD` (horario ferroviario), `SSIM` (horario aéreo), `SSM`/`ASM` (cambios
   aéreos). **Buscar «EDIFACT» es buscar el sobre.**
2. **No supongas la norma de destino.** El horario ferroviario sale a **GTFS**; el aéreo, a **NDC**.
   La consulta de la 115 pedía rail→NDC, un par que no existe por construcción.
3. **Un `total_count` de 0 sobre una consulta mal nombrada NO es un hueco: es una consulta vacía.**
   Antes de escribir «no existe», cambia el nombre y vuelve a preguntar. **Mínimo dos nombres.**

**Y el entregable que sale de aplicarlo, con los tres bloqueos al lado:**

```
[MERITS / SKDUPD .r]   (horario ferroviario UIC, EDIFACT)
        ↓   ✅ EXISTE y es BIDIRECCIONAL
   UICrail/EDIFACT_to_GTFS_with_attributes   (Python)
        ↓   🔴 BLOQUEO 1: sin concesión en 52 rutas (API: null)
        ↓   🔴 BLOQUEO 2: `pip install merits` -> PyPI 404 (MERITS es producto de socios)
        ↓   🔴 BLOQUEO 3: 1★, un solo push desde 2026-06-15
   [GTFS + trip_od_attributes.txt]
        ↓
   motis / OpenTripPlanner / gtfs-via-postgres (Apache-2.0)   <- aquí ya es terreno conocido
```

📌 **Cómo se dice en la propuesta:** *«el conversor existe, lo publica el propio organismo de norma,
y no es utilizable: no concede licencia y su dependencia no es pública. Lo que el estudio entrega es
el conversor con concesión propia y la dependencia reimplementada o licenciada a la UIC.»*
🔑 **Eso nombra al dueño de la decisión; «no existe» no nombra a nadie.**

## Patrón 204 — El campo `license` de la API se contrasta SIEMPRE, porque falla en las DOS direcciones

**Medido esta pasada, con los dos sentidos en el mismo estrato:**

| Repo | API | Fichero (leído) | Dirección del error | Qué habría pasado |
|---|---|---|---|---|
| [pedrordgs/RailML-Utilities](https://github.com/pedrordgs/RailML-Utilities) | `None` | ✅ **MIT** (`master/LICENSE`, 1072 B) | **restrictiva** | descartar el repo MÁS estrellado del estrato |
| [SebAlbert/osm2railML](https://github.com/SebAlbert/osm2railML) | `NOASSERTION` | 🔴 **GPL-3.0** (`master/LICENSE`, 32 892 B) | **permisiva** | **embarcar GPL-3.0 creyéndolo sin licencia** |

**Y la medida agregada que lo cuantifica:** sobre **34** slugs con `license.spdx_id = NOASSERTION`,
**18 (52,9 %) publican un fichero que SÍ resuelve a familia permisiva**.

**La receta:**

1. **Nunca decidas con el campo de la API.** Ni para incluir ni para excluir.
2. **`NOASSERTION` y `null` NO significan «sin licencia»:** significan *«GitHub no supo clasificar»*.
   **Más de la mitad de las veces hay una concesión permisiva en el fichero.**
3. **El contraste es barato y asimétrico:** una lectura de `raw` evita o bien perder software usable,
   o bien meter copyleft fuerte en un entregable. **El segundo error se paga en abogados.**
4. **Publica las dos columnas** (API y fichero) en la tabla, para que la discrepancia se vea.

## Patrón 205 — `Patrón 173` se lleva POR REPOSITORIO, no por organismo

La 113 registró *«la UIC concede OSDM bajo Apache-2.0: primer organismo de norma del vertical que
concede»*. La 116 midió **la cuenta `UICrail` entera, 26 repositorios**:

| Licencia | Repos | Qué hay debajo |
|---|---|---|
| `CC-BY-SA-4.0` | **16** | ontologías RSM: topología de vía, operaciones, señalización, ISO 19148 |
| `EUPL-1.2` | 2 | modelo de datos conceptual, documentación del motor |
| `null` | 6 | **el conversor `EDIFACT↔GTFS`**, SFERA, FRMCS |
| `NOASSERTION` | 1 | EULYNX en OWL |
| ✅ MIT/Apache/BSD/ISC | 🔴 **0** | — |

🔑 **El mismo organismo concede Apache-2.0 en una norma, ShareAlike en sus ontologías y nada en su
conversor.** ⇒ **la pregunta «¿este organismo concede?» no tiene respuesta; la que sí la tiene es
«¿concede ESTE repositorio?».**

🔴 **Y el aviso que cuesta dinero: `CC-BY-SA-4.0` no es una licencia de software.** Es de CONTENIDO y
lleva **ShareAlike**. Lo que cubre aquí son **ontologías**, el artefacto que un estudio **embebe** en
el modelo de datos del cliente. **Un modelo semántico con ShareAlike no se usa: se hereda.** No
resuelve patentes ni distribución de binarios. 📌 **Antes de meter RSM en una entrega: leer esa
cláusula con el cliente delante.**

## Patrón 206 — Un barrido de rutas sobre NOMBRES DE FICHERO es ciego al canal del EMPAQUETADO

**El quinto canal de declaración de esta KB**, tras (1) fichero de concesión, (2) campo de la API,
(3) badge del README y (4) licencia con alcance de módulo:

> **(5) el manifiesto del empaquetador del lenguaje.**

**Medido:** tres repos devolvieron un `LICENSE` de **34 bytes** con `YEAR:` y `COPYRIGHT HOLDER:` y
nada más —**el fichero de PARÁMETROS de la plantilla, que no contiene ningún otorgamiento**— mientras
su `DESCRIPTION` declaraba **`License: MIT + file LICENSE`**: `ipea/gtfs2gps`, `ipea/gtfstools`,
`r-transit/gtfsio`. **Los tres son MIT y los tres estaban mal archivados.**

**La receta, por lenguaje:**

| Lenguaje | Dónde vive de verdad la concesión | Qué añadir al barrido |
|---|---|---|
| **R** | `DESCRIPTION` → campo `License:` | `DESCRIPTION` |
| Python | `pyproject.toml` → `[project].license` · `setup.cfg` | `pyproject.toml`, `setup.cfg` |
| JS/TS | `package.json` → `"license"` | `package.json` |
| Java | `pom.xml` → `<licenses>` | `pom.xml` |
| Rust | `Cargo.toml` → `license` | `Cargo.toml` |
| .NET | `*.csproj` → `PackageLicenseExpression` | `*.csproj` |

🔴 **Y la clase que hay que separar en vez de clasificar:** un fichero de PARÁMETROS de plantilla
(`YEAR:` / `COPYRIGHT HOLDER:`, 34–64 B) **no es una concesión y no se puede clasificar, porque no
contiene otorgamiento alguno.** Es un problema de **pertenencia al corpus**, no de clasificación
—exactamente lo que `retail` midió en su pasada 89— y **aquí reaparece con la convención de R como
causa, que es una causa NUEVA y sistemática, no un descuido del autor.**

📌 **Consecuencia LATAM, y es la que más pesa:** los tres son del **`Ipea`**, el instituto federal
brasileño de investigación económica aplicada. **El software más relevante para la región de todo el
corpus era el que más probabilidades tenía de quedar archivado como «sin concesión», por la
convención de empaquetado de su lenguaje y no por nada que hiciera su autor.**

## Patrón 207 — La tasa de captura de una aguja es propiedad de CÓMO SE ELIGE LA AGUJA, no del canal ni del token

**Medido, y en contra de lo sellado:** el sobre de la 116 re-derivó de las pasadas 112–115 una tasa
base de *«una aguja capta» = **9 de 43 = 20,9 %***, y de ahí una clase mayoritaria de *«ninguna
capta» = 7,91 de 10*. **Sobre las diez agujas de esta pasada captaron 7 de 10** y la clase mayoritaria
sellada acertó **3 de 10**.

🔴 **La causa es del método y se declara: las diez agujas se eligieron buscando un ABANICO de
`total_count` (de 1 a 2004) y al hacerlo se eligieron NORMAS CON NOMBRE PROPIO** (`railML`,
`Transmodel`, `NAPTAN`, `AODB`, `IATCI`, `OTDS`, `ACARS`, `OCPP`, `LOCODE`, `SKDUPD`). **No es una
muestra comparable con la de las pasadas anteriores, que mezclaba palabras comunes y homónimos.**

**La receta, y es una obligación de método más que un patrón de dominio:**

1. **Declara la REGLA DE SELECCIÓN de las agujas en el sobre, antes de elegirlas**, igual que se
   declara la cota. Sin ella, la tasa base no es comparable entre pasadas.
2. **La tasa base se re-deriva sobre agujas elegidas CON LA MISMA REGLA**, no sobre «todas las
   anteriores».
3. **Tres pasadas (113, 114, 115) concluyeron «el descubrimiento por token no tiene predictor»
   comparando predictores contra una mayoritaria del 21 %.** Con una regla de selección distinta la
   mayoritaria es del 70 % y **la dirección del empate cambia de signo**. 🔑 **No estaban midiendo
   predictores: estaban midiendo su propia cesta de agujas.**

## Patrón 208 — Los cinco parsers de SSIM cubren la FOTO del horario; ninguno cubre el CAMBIO, y ahí está el entregable

**Medido leyendo los cinco README (obligación: del fichero, no del nombre).** `116-P4` selló *«≥ 3 de
5 declaran explícitamente el CAPÍTULO o los TIPOS DE REGISTRO»* y salieron **4 de 5**:

| Parser | Licencia | Qué declara cubrir, literal | Lee | Escribe |
|---|---|---|---|---|
| [Avionworx/Gna.Iata](https://github.com/Avionworx/Gna.Iata) | MIT | **capítulo 6 (slots) y capítulo 7** | sí | ✅ **sí** |
| [skhrvg/iata-ssim](https://github.com/skhrvg/iata-ssim) | MIT | **cap. 7 implementado**; 4 (SSM), 5 (ASM), 6 (SCR) *«coming soon»* | sí | no |
| [wcagreen/rusty-ssim](https://github.com/wcagreen/rusty-ssim) | MIT | **registros tipo 2 (carrier), 3 (flight), 4 (segment)** | sí | no |
| [sthonnard/ssimparser](https://github.com/sthonnard/ssimparser) | MIT | **capítulo 7** | sí | no |
| [ezzaze/ssim-parser](https://github.com/ezzaze/ssim-parser) | MIT | — *(no nombra capítulo ni registro)* | sí | no |

🔑 **La unión de los cinco cubre el capítulo 7 (la FOTO completa del horario) y, sólo en `Gna.Iata`,
el capítulo 6 (slots). Los capítulos 4 y 5 —`SSM` y `ASM`, que son los mensajes de CAMBIO— están
«coming soon» en el único que los nombra e implementados en NINGUNO.**

📌 **Traducido a negocio: con open source puedes CARGAR un horario aéreo; no puedes PROCESAR sus
actualizaciones.** Y un horario sin mensajes de cambio se queda viejo en días. **Ese es el entregable
facturable, y ahora tiene nombre de capítulo y no «integración».**

🔴 **Y la advertencia de riesgo que hay que leerle al cliente, en palabras del propio autor:**
`skhrvg/iata-ssim` declara en su README que **«este paquete es en gran parte GENERADO POR AI»** y que
está **validado contra la edición de MARZO DE 2012** del manual, pidiendo explícitamente una edición
más reciente. 📌 **Es el parser más explícito del lote sobre lo que cubre Y el que más reservas
declara: las dos cosas van juntas y es buena señal, pero no se embarca sin revalidar contra la
edición vigente.**
"""

RUTA = "compose/patterns.md"
previo = open(RUTA, encoding="utf-8").read()
# la serie se COMPRUEBA, no se supone (116-D4)
nums = sorted({int(x) for x in re.findall(r'Patr.{0,4}n\s+(\d+)', previo)})
assert nums[-1] == 202, f"ABORTA: el maximo de la serie es {nums[-1]}, se esperaba 202"
for n in (203,204,205,206,207,208):
    assert n not in nums, f"ABORTA: Patron {n} ya existe"
n_antes = len(previo.splitlines())
nuevo = previo.rstrip("\n") + "\n" + BLOQUE
open(RUTA,"w",encoding="utf-8").write(nuevo)
releido = open(RUTA, encoding="utf-8").read()
assert releido.startswith(previo.rstrip("\n"))
nums2 = sorted({int(x) for x in re.findall(r'Patr.{0,4}n\s+(\d+)', releido)})
assert nums2[-1] == 208
cab = re.findall(r'^## Patr.{0,4}n (\d+)', releido, re.M)
res = {"lineas_antes": n_antes, "lineas_despues": len(releido.splitlines()),
       "anadidas": len(releido.splitlines())-n_antes, "borradas": 0,
       "maximo_antes": 202, "maximo_despues": nums2[-1],
       "cabeceras_de_patron_nuevas": cab[-6:]}
json.dump(res, open("compose/pasada116_insercion_patrones.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
