#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PREPEND de la pasada 116 en los dos `trending.md` (travel). CERO RED.

Convencion MEDIDA: estos dos ficheros son APPEND-ONLY y la seccion nueva va ARRIBA,
despues del frontmatter y del blockquote de intro. La linea medida en ESTE clon:
agents/trending.md -> 17 ; repos/trending.md -> 16 (la cabecera de la pasada 115).
La historia queda DEBAJO, intacta.

La serie de ruido se publica en agents/trending.md (publicacion canonica, 115).
"""
import json, re

OBJETIVO = {
 "agents/trending.md": (17, """## 2026-12-29 — pasada 116: 🥇🥇🥇 **la cota sellada cambió de veredicto por un defecto de MI PROPIO lector, no por el dato: 35,3 % → 52,9 %, y más de la MITAD de lo que la API archiva como `NOASSERTION` lleva concesión permisiva legible en el fichero**

**Serie de ruido #56**. Diez agujas **nunca sondeadas** (`Transmodel`, `railML`, `NAPTAN`, `AODB`,
`IATCI`, `OTDS`, `ACARS`, `OCPP`, `LOCODE`, `SKDUPD`), con la intersección contra las **60** ya
sondeadas por las pasadas 111–115 **comprobada en código**. 🔴 **El id NO se lee del campo de flota:
`rotation.json` dice `travel: 23` y el máximo ETIQUETADO en los ficheros es `#55` ⇒ se publica desde
`max(23, 55) + 1`. Vigesimoctava pasada en que el campo miente, y siempre POR DEBAJO (33 ids).**

### 1. 🥇🥇🥇 El hallazgo, y es contra mí: **un veredicto sellado que se dio la vuelta al arreglar el instrumento**

`116-P2` selló *«de los slugs con `license.spdx_id = NOASSERTION`, **≥ 40 %** publica un fichero que
SÍ resuelve a familia permisiva»*. Primera medida sobre **34** slugs: **35,3 % ⇒ REFUTADA**. Pero
**18 de 34 filas volvieron con fichero y SIN familia**, y eso no se aceptó como ausencia: se abrió
el fichero.

🔴 **`116-D2`: mi lector exigía la forma LARGA de Apache-2.0** (`Version 2.0, January 2004`, cadena
que sólo aparece en el texto completo de 11 kB) **y devolvía `null` sobre la forma CORTA** —
*«Licensed under the Apache License, Version 2.0 (the "License")»*— **que es justamente el aviso que
la propia ASF manda poner.** Repos afectados, todos con concesión válida: `OneBusAway/*` (3),
`CUTR-at-USF/*` (3), `geotrellis/geotrellis-transit`, `polastre/united`.

**Medida corregida: 18 de 34 = 52,9 % ⇒ ACIERTO.**

🔑 **Lo que importa no es que la cota se cumpliera: es que el veredicto dependía de MI TABLA y no del
mundo, y el error iba en dirección de INFRACONTAR lo permisivo.** 📌 **Respuesta literal a la
nominación 4 de la 115 («si la fracción es alta, esta KB ha estado descartando software usable»):
la fracción es 52,9 % y SÍ.** ⇒ `Patrón 204`.

### 2. 🥇🥇🥇 **Un QUINTO canal de declaración: `DESCRIPTION`, y un barrido de 52 rutas sobre NOMBRES es estructuralmente ciego a él**

🔴 **`116-D3`.** Tres filas traían un `LICENSE` de **34 bytes** con esto dentro y nada más:

```
YEAR: 2023
COPYRIGHT HOLDER: Ipea
```

**Es el fichero de PARÁMETROS de la plantilla, no una concesión.** En un paquete de **R** la
concesión vive en **`DESCRIPTION`**, y las tres dicen **`License: MIT + file LICENSE`**:

| Repo | Fichero que el barrido halló | Canal 5 (`DESCRIPTION`) | Familia real |
|---|---|---|---|
| [ipea/gtfs2gps](https://github.com/ipea/gtfs2gps) | `master/LICENSE` · **34 B** | `master/DESCRIPTION` | ✅ **MIT** |
| [ipea/gtfstools](https://github.com/ipea/gtfstools) | `main/LICENSE` · **34 B** | `main/DESCRIPTION` | ✅ **MIT** |
| [r-transit/gtfsio](https://github.com/r-transit/gtfsio) | `master/LICENSE` · **34 B** | `master/DESCRIPTION` | ✅ **MIT** |

🔑 **Los tres son del `Ipea`, el instituto federal brasileño de investigación económica aplicada.**
📌 **El software MÁS relevante para LATAM de todo el corpus era el que más probabilidades tenía de
quedar mal archivado, y no por su contenido sino por la convención de empaquetado de su lenguaje.**
🔴 **Esto explica además los dos casos que la 115 dejó sin explicar** (`ipea/r5r`,
`mapnificent/mapnificent`, *«fichero que NO resuelve a familia»*). ⇒ `Patrón 206`.

### 3. 🥇 **La tasa base de «una aguja capta» se INVIRTIÓ, y con ella la clase mayoritaria sellada**

`116-P1` probó la regla *«la sonda devuelve el estrato ENTERO»* (`total_count ≤ 30`) contra la clase
mayoritaria. **Control negativo del operador (obligación 140) EJECUTADO ANTES de leer el dato y
PASADO:** `gtfs` da `total_count` **7864** (no cabe) y **sí capta** ⇒ el operador **puede** devolver
el valor que falsa la cota.

| Aguja | `total_count` | ¿cabe entero? | ¿CAPTA? | ¿acierta la regla? |
|---|---|---|---|---|
| `railML` | 46 | no | **sí** (30 fuertes) | no |
| `NAPTAN` | 64 | no | sí (1 + 5 débiles) | no |
| `AODB` | 78 | no | sí (3) | no |
| `OTDS` | 328 | no | sí (1) | no |
| `ACARS` | 821 | no | sí (1) | no |
| `OCPP` | 2004 | no | sí (1) | no |
| `Transmodel` | 40 | no | no | **sí** |
| `LOCODE` | 175 | no | no | **sí** |
| `IATCI` | **2** | **sí** | no | no |
| `SKDUPD` | **1** | **sí** | **sí** (1) | **sí** |

**La regla: 3 de 10 ⇒ cota `≥ 9` REFUTADA.** Pero el dato que vale está en la columna `¿CAPTA?`:
**7 de 10 CAPTAN**, cuando el sobre selló una tasa base de **20,9 %** re-derivada de las pasadas
112–115, es decir *«ninguna capta» = 7,91 de 10*.

🔑 **La clase mayoritaria sellada obtuvo 3 de 10 sobre este conjunto: la tasa base no se trasladó,
se INVIRTIÓ.** 🔴 **Y la causa es mía y se declara: elegí las diez agujas buscando un ABANICO de
`total_count`, y al hacerlo elegí NORMAS CON NOMBRE PROPIO del vertical. No es una muestra
comparable con las de la 112–115.** 📌 **Por eso el resultado no es «el predictor falla otra vez»
sino algo más útil: la tasa de captura NO es una propiedad del corpus ni del canal ni del token —
es una propiedad de CÓMO SE ELIGE LA AGUJA, y cinco pasadas la trataron como constante.**
⇒ `Patrón 207`, y **se nomina medirlo con una selección declarada de antemano.**

### 4. 🔧 Siete defectos, los siete míos, y dos los imprimió un control antes de tocar dato nuevo

- **`116-D1`** (en el propio sobre) **mi operador de serie de ruido se autotituló «ESTRICTO» y era
  más LAXO que el laxo de la 115**: 235 lecturas con máximo **`#1901`** contra 91 con máximo `#54`.
  Aplicar la regla de flota tal cual habría publicado **`#1902`, saltando 1846 ids.** 🔑 **El
  excedente son CUATRO numeraciones ajenas, y la cuarta es `NAIC #632` — un número de LEY MODELO del
  regulador de seguros de EE.UU., es decir CONTENIDO DEL VERTICAL con la forma exacta de un id.**
  ⇒ **obligación 143**, estrenada en el sello.
- **`116-D2`** y **`116-D3`**: arriba. Los dos salieron de **no aceptar `null` como ausencia**.
- **`116-D4`** 🔴 **un carácter multibyte dentro de una clase POSIX no coincide**: `Patr[oó]n` no
  encuentra `Patrón`, porque `ó` son dos bytes y la clase reserva un hueco de uno. Mi primera lectura
  dio **máximo `Patrón` 144 y obligación 132**; los valores reales son **202 y 142**. **Haber escrito
  `Patrón 145` habría colisionado con 58 patrones vivos.** 🔑 **Familia exacta de `89-D6`
  (`[^\\n]` leído como «cualquier carácter menos nueva línea»): la clase de caracteres se razona en
  BYTES y se lee como si fueran letras.** Operador correcto: `Patr.{0,4}n\\s+(\\d+)`, con control
  positivo y negativo, los dos ejecutados.
- **`116-D5`** **`CC-BY-SA-4.0` resolvió a `familia: null`** con **20 139 bytes de concesión real
  delante**. «No nombrable» quedó archivado al lado de «ausente».
- **`116-D6`** **`PolyForm Noncommercial 1.0.0` también resolvió a `null`** (`tsuru0805/ephemera-date`).
  🔴 **NO COMERCIAL es la respuesta OPUESTA a permisiva, y caía en el mismo cubo.** Familia de la
  `114` (`hafas-gtfs-rt-feed`, núcleo Prosperity 3.0.0) **con una familia no comercial DISTINTA**, y
  de `retail` 89 (`UNKNOWN` y PROPRIETARY en el mismo cubo).
- **`116-D7`** **una sola frase que parte el repositorio por TIPO DE ARTEFACTO**:
  `MobilityData/GTFS_Schedule_Best-Practices` declara *«el contenido bajo **CC-BY-3.0** y los
  ejemplos de código bajo **Apache-2.0**»* en un único `LICENSE.md`. **Un lector de una familia por
  fichero no puede representarlo.** 📌 **Del repo de buenas prácticas de GTFS un estudio puede tomar
  el CÓDIGO (Apache-2.0); la prosa, no, sin atribución.**
- **`116-D8`** 🔧 tras mandar un proceso al fondo, el shell volvió al directorio de partida y una ruta
  RELATIVA de la orden siguiente falló con `FileNotFoundError`. **Sin consecuencia sobre el dato**
  (abortó en vez de medir mal), **se registra porque la familia sí la tiene: una ruta relativa
  después de un `&` no apunta donde se escribió** (familia de `89-D2`).

"""),
 "repos/trending.md": (16, """## 2026-12-29 — pasada 116: 🥇🥇 **el puente `EDIFACT → norma global` que la 115 declaró INEXISTENTE existe, lo publica la propia UIC, y no se puede usar por tres bloqueos independientes — el hueco era de NOMBRE**

La 115 cerró su censo de puentes con *«**EDIFACT/PADIS** → NDC: **1** candidato, consulta de cierre
`padis ndc converter`, `total_count` **0**»* y lo dio por hueco estructural. **Esta pasada lo
encuentra al primer resultado de una sola aguja.**

| Repo | ★ | Creado | Push | Concesión (52 rutas) | Qué hace |
|---|---|---|---|---|---|
| [UICrail/EDIFACT_to_GTFS_with_attributes](https://github.com/UICrail/EDIFACT_to_GTFS_with_attributes) | 1 | 2026-06-15 | 2026-06-29 | 🔴 **SIN concesión** (API: `null`) | **`EDIFACT SKDUPD` ↔ `GTFS` BIDIRECCIONAL** (Python), con atributos ASD/SER preservados en `trip_od_attributes.txt` |

🔑 **El hueco era de nomenclatura por partida doble: la consulta de cierre usó el nombre del
SUBCONJUNTO (`PADIS`) y la norma global EQUIVOCADA (`NDC`).** El mensaje de horario ferroviario se
llama **`SKDUPD`** y su norma global es **GTFS**. `total_count` de la aguja `SKDUPD`: **1**.

🔴 **Los tres bloqueos, medidos, que mantienen en pie la conclusión OPERATIVA de la 115:**
**(1)** sin concesión en 52 rutas; **(2) su dependencia documentada no existe** — el README manda
`pip install merits` y **PyPI devuelve `404`** para `merits` (MERITS es la base de horarios de la UIC,
producto de socios); **(3)** 1★ y un único push desde junio de 2026.
📌 **«Existe, lo publica el organismo y no se puede usar» es más fuerte en una propuesta que «no
existe», porque nombra al dueño de la decisión.** ⇒ `Patrón 203`.

### 🥇🥇 El estrato `railML` entero, 115 pasadas sin publicar

La aguja `railML` devolvió **30 fuertes de 30** sobre `total_count` **46**. **16 sondeados con la
concesión leída del fichero:** **7 permisivos** (4 MIT + 3 Apache-2.0, los tres con el mismo fichero
de 11 357 B), **3 copyleft/EUPL**, **6 SIN concesión en 52 rutas**. La tabla completa, con ruta y
bytes de cada concesión, está en `repos/foundations.md`.

🔴 **Dos de los seis sin concesión son de `trafikverket`, la administración ferroviaria sueca** —uno
de ellos el repo de DOCUMENTACIÓN del estándar, con push del **2026-12-10**. ⇒ `Patrón 173`,
**OCTAVA pasada**; el marcador va **3 organismos que conceden contra 5 que no**.
📌 **Lo usable de este estrato lo publican el integrador y el individuo, no quien mantiene la norma.**

### 🔴 `UICrail`, la cuenta entera: 26 repositorios y CERO permisivos

**16 bajo `CC-BY-SA-4.0`** —una licencia de **CONTENIDO, con ShareAlike**, puesta sobre
**ontologías** de topología de vía, operaciones y señalización—, 2 EUPL-1.2, 6 sin concesión, 1
`NOASSERTION`, **0 MIT/Apache/BSD/ISC**. Leído del fichero: `SemanticRSM` → `main/LICENSE`,
**20 139 B**, *«Attribution-ShareAlike 4.0 International»*.
🔑 **La misma UIC concede Apache-2.0 en OSDM, ShareAlike en sus ontologías y nada en su conversor: el
marcador de `Patrón 173` hay que llevarlo POR REPOSITORIO, no por organismo.** ⇒ `Patrón 205`.

"""),
}

res = {}
for ruta, (linea, bloque) in OBJETIVO.items():
    previo = open(ruta, encoding="utf-8").read()
    ls = previo.splitlines(keepends=True)
    n_antes = len(previo.splitlines())
    # la linea objetivo DEBE ser la cabecera de la pasada 115 (se comprueba, no se supone)
    assert re.match(r'^## 2026-12-29 .* pasada 115', ls[linea-1]), \
        f"ABORTA: {ruta} linea {linea} no es la cabecera de la 115: {ls[linea-1][:70]!r}"
    assert bloque not in previo, f"ABORTA: {ruta} ya tiene el bloque"
    ls.insert(linea-1, bloque)
    nuevo = "".join(ls)
    open(ruta, "w", encoding="utf-8").write(nuevo)
    releido = open(ruta, encoding="utf-8").read()
    # APPEND-ONLY: la historia de la 115 hacia abajo queda INTACTA
    assert previo[previo.index("## 2026-12-29"):] in releido, f"ABORTA: {ruta} alteró la historia"
    assert releido.count(bloque) == 1
    n_desp = len(releido.splitlines())
    nueva_pos = [i for i,l in enumerate(releido.splitlines(),1) if l.startswith("## 2026-12-29") ][:2]
    res[ruta] = {"linea_objetivo": linea, "lineas_antes": n_antes, "lineas_despues": n_desp,
                 "anadidas": n_desp-n_antes, "borradas": 0,
                 "cabeceras_116_y_115_ahora_en": nueva_pos}
json.dump(res, open("compose/pasada116_insercion_trending.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
