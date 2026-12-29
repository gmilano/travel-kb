#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion en los dos `trending.md` -- pasada 98 (travel).

🔴 LOS DOS FICHEROS SON APPEND-ONLY CON SECCION NUEVA ARRIBA. NO se escribe el
numero de linea a mano: se LOCALIZA la primera cabecera `## YYYY-MM-DD — pasada
N:` y se inserta ENCIMA, con `assert` de conteo (obligacion 113 / `96-D2`).
"""
import re, sys

TEXTO = {}

TEXTO["agents/trending.md"] = """## 2026-12-29 — pasada 98: **el normalizador que arregla el recuento ajeno no sabía leer SEIS familias que estas mismas tablas publican** — 13 «múltiples» caen a 5, y 8 de las 13 eran una licencia escrita dos veces

> **Serie de ruido #38** (`compose/pasada98_serie_ruido.py`). 🔴 **El id se DERIVA en código, no se lee del
> campo de flota:** `rotation.json` decía `travel: 23` y el máximo local LEÍDO EN LOS FICHEROS era **#37**. Se
> publica desde `max(23, 37) + 1`. **Undécima pasada consecutiva de flota en que el campo miente** (gaming 322
> abajo · enterprise 30 arriba · media 568 abajo · retail 281 abajo · travel 14 abajo).

### 🆕 Serie de ruido #38 — **0 FUERTE en las dos agujas, y el cero DICE algo sobre la obligación 114, no sobre el canal**

Agujas selladas sobre el plano de esta pasada: `spdx-tools` (nombre propio largo) contra `spdx` (acrónimo
corto), continuando la **ley del acrónimo** que la 97 vio invertirse por primera vez en seis mediciones.

| aguja | `total_count` | página | FUERTE | DÉBIL |
|---|---|---|---|---|
| `spdx-tools` (largo) | 129 | 30 | **0** | **0** |
| `spdx` (corto) | 1.817 | 30 | **0** | **0** |

🔴 **Cero en las dos, así que la ley del acrónimo NO ES MEDIBLE esta pasada: no hay nada que ordenar.**
⇒ **`98-P4` REFUTADA** (el falsador era «0 fuertes»). Se publica el cero.

🔑 **Y el cero tiene una causa estructural que vale más que el resultado: la obligación 114 manda sacar la aguja
del plano de la pasada, y el plano de ESTA pasada no es de viaje — es de LICENCIAS.** Un filtro de dominio
travel sobre consultas SPDX devuelve cero **por construcción**, y habría devuelto cero con cualquier aguja.
⇒ **La obligación 114 asume tácitamente que el plano de la pasada es un plano de INDUSTRIA.** Cuando el plano es
transversal (licencias, tipos, instrumentos), la sonda de ruido mide el filtro, no el canal. **Se declara como
límite de la obligación, no como fallo de la sonda.** ⇒ `Patrón 129`.

### ✅ `Patrón 126` en código, y la fixtura que lo prueba

El autotest incluye el caso que refutó a la 96: `pertenece("transitive-bullshit/create-react-library")` devuelve
**`NO`**, porque `transit` cae en la mitad **`owner`**, que se evalúa **por palabra**. 🥇 **Y la fixtura que más
enseñó fue la que escribí mal:** puse `public-transport/transitous` esperando `DÉBIL` y el código devolvió
`FUERTE` **con razón** — `transitous` contiene `transit` en la mitad **`repo`**, que es justo donde la subcadena
es correcta. **La fixtura estaba mal, no el código** (`98-D1`). Se conservó como caso de PRECEDENCIA.

### 🔴 Y las ocho consultas obligadas: CERO repositorios nuevos, **por segunda vez consecutiva en las dos mitades**

| canal | veredicto | detalle |
|---|---|---|
| **4 consultas REGIONALES** | 🔴 **SATURADAS, decimoquinta pasada consecutiva** | Skift · Phocuswright · Deloitte · Expedia · Marriott Bonvoy · MarketsandMarkets · PhocusWire. **Prensa, no código.** ⇒ `98-P3(a)` **ACIERTO** |
| **4 consultas GLOBALES** | 🔴 **CERO, segunda vez** | ⇒ `98-P3(b)` **REFUTADA** |

Los dos candidatos que parecían nuevos **ya estaban publicados en esta KB**, y se comprobó con `grep` sobre los
8 ficheros **antes** de escribir una fila:

| candidato devuelto hoy | API | estado real en esta KB |
|---|---|---|
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) — *«Open Travel AI Platform»* | 50★, Apache-2.0 | 🔴 **39 coincidencias en el corpus**: ya publicado |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) — *«AI travel planning engine»* | 54★, MIT | 🔴 **32 coincidencias en el corpus**: ya publicado |

Y el resto de lo devuelto fue **framework general, no viaje** (OpenHands, Browser-Use, MetaGPT, AutoGPT), **o
estaba fuera de GitHub** (ICARO en SourceForge bajo GPLv2, `travelcrm` en PyPI, Travilo en SourceForge), **o ya
medido como inexistente** (`pydevcasts/travelai`, que esta KB midió así en la pasada 87 y el agregador sigue
sirviendo, **once pasadas después**).

🔑 **La lección de la 97 se confirma en vez de refinarse: un canal saturado no deja de responder, empieza a
devolverte tu propio trabajo.** Esta pasada añade el método que lo hace barato: **`grep` del slug sobre los 8
ficheros ANTES de escribir la fila.** Sin ese paso, `otaip` y `Yuntu` se publican hoy como hallazgos.

"""

TEXTO["repos/trending.md"] = """## 2026-12-29 — pasada 98: **8 de 13 «licencias múltiples» eran UNA licencia escrita dos veces** — el recuento cae de 13 a 5 al normalizar, y la API de GitHub falla en 5 de 5 sobre los que quedan

> Barrido del estrato **COMPLETO** `98-M2` = **105 repositorios** (≥5 ficheros de contenido lo citan, **sin
> tope**, desempate `s.lower()` == `sort -f`) con **3.594 sondas de red**
> (`compose/pasada98_lector_mapa.py` + `compose/pasada98_normalizador.py`).
> Denominadores sellados antes de medir: `98-M1` **1.710** enumerados · `98-M2` **105** · `98-M3` **105**
> existen · `98-M4` **92** resolvieron · `98-M5` **13** múltiples en CRUDO · `98-M6` **5** tras NORMALIZAR.

### 🥇 El recuento que la nominación 1 pedía

| | antes de normalizar | después |
|---|---|---|
| slugs con más de un valor de licencia | **`98-M5` = 13** | **`98-M6` = 5** |
| **disueltos** | — | **8 de 13 = 61,5 %** |

⇒ **`98-P1(a)` ACIERTO** (el sello exigía reducción estricta sobre `98-M4` ≥ 60; salió **92**).
🔑 **La 97 escribió la receta (`Patrón 125`) y midió «7 de 12»; implementarla sobre el estrato completo da
8 de 13 por CUATRO mecanismos distintos**, y la distinción importa porque sólo dos son ruido tipográfico:

| mecanismo | n | ejemplo medido |
|---|---|---|
| **misma licencia, otra GRAFÍA** | 3 | `Apache v2.0` ≡ `Apache-2.0` (`openlr`) · `Apache License, Version 2.0` ≡ `Apache-2.0` (`nfe`) · `GNU GPL v3` ≡ `GPL-3.0` (`pyModeS`) |
| **misma familia, sufijo de ALCANCE redundante** | 2 | `AGPL-3.0` + `AGPL-3.0-only` (`flightfabric-desktop`) · `EUPL-1.2` + `EUPL-1.2 with modifications` (`netex-gtfs-converter-java`) |
| 🥇 **EXPRESIÓN, no dos licencias** | 2 | `Apache-2.0 OR MIT` (`camt053`) → el licenciatario **elige** · `MIT AND LicenseRef-EASA-ANP` (`phonometry`) → la referencia **no es SPDX y hay que leerla** |
| 🔴 **DOS DECLARACIONES DE AUSENCIA leídas como dos licencias** | 1 | `lyestarzalt/x-dispatch`: `LICENSE` dice **PROPIETARIA** y `package.json` dice **UNLICENSED** ⇒ **CERO licencias, no dos** |

🔑 **El cuarto mecanismo es el caro y es el que el paso 3 de `Patrón 125` existe para atrapar:** `UNLICENSED`
es el marcador de npm para **ausencia de concesión**, no una licencia, y un `len(set(...))` lo cuenta como «una
más». **Para un estudio, `PROPIETARIA` y `UNLICENSED` no son dos permisos: son dos maneras de decir que no hay
permiso**, y archivarlas juntas con `MIT` es un error de tipo, no de conteo.

### 🥇🥇 Los 5 que SOBREVIVEN — y por qué ninguno de los tres «nuevos» contesta la pregunta del sobre

| Repo | mapa normalizado | ★ | dirección DATO vs CÓDIGO |
|------|------------------|---|--------------------------|
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | `AGPL-3.0-only` (código) · **`ODbL-1.0`** (`data/LICENSE`) | **1.693** | 🥇 **DATO MÁS PERMISIVO** |
| [public-transport/transitous](https://github.com/public-transport/transitous) | 7 licencias en 12 rutas vía `REUSE.toml` + `LICENSES/` | **794** | **IGUAL** (ambos en clase 0) |
| [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | `AGPL-3.0-only` + `AGPL-3.0-or-later` + **`CC-BY-4.0` sin ruta** | 1 | **SIN RUTA DE DATOS** |
| 🔴 [datex2-tools/datex2-xml2json](https://github.com/datex2-tools/datex2-xml2json) | **CONTRADICCIÓN: `OSL-2.1` vs `EUPL-1.2`** | 3 | **SIN RUTA DE DATOS** |
| [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | `GPL-3.0-only` (`COPYING`) + **`GPL-3.0-or-later`** (el AVISO en `LICENSE.md`) | 17 | **SIN RUTA DE DATOS** |

🔴 **`98-P1(c)` REFUTADA, y el sello cerró esa puerta por adelantado.** Exigía una dirección distinta de `IGUAL`
y de `SIN-RUTA-DE-DATOS` **sin poder usar `openflights` ni `transitous`** (ya leídos y publicados por la 97), y
**los otros tres son los tres `SIN-RUTA-DE-DATOS`.** La respuesta volvió a estar donde ya estaba.

🔴 **`98-P1(b)` REFUTADA, y la refutación mide la COTA, no el mundo.** Sólo **1** de los 13 estaba fuera de las
12 entradas que la 97 ya había leído —**`mgoberfield/GIFTs`**— y **sobrevive** (su `-or-later` es alcance real,
no grafía): **0 de 1 disueltos, contra el ≥ 1/3 sellado.** 🔑 **Una cota cuyo denominador lo decide la lista de
publicaciones de la pasada anterior no es una cota.** Es `89-P1` de `retail` con el signo cambiado: allí la cota
se cumplió al doble y no midió nada; aquí se refuta sobre **n = 1** y tampoco mide nada. **Se puntúa REFUTADA
porque el falsador disparó, y se declara que el denominador es 1.**

### 🥇🥇🥇 `98-D5` — **EL INSTRUMENTO NO SABÍA LO QUE SUS PROPIAS TABLAS SABEN**

Los **dos únicos** cuerpos del estrato que el lector devolvió como `ILEGIBLE` son
[riege/cargoxml-jaxb](https://github.com/riege/cargoxml-jaxb) (2★) y
[riege/one-record-converter](https://github.com/riege/one-record-converter) (13★), los dos del plano de **carga
aérea** (Cargo-XML / IATA ONE Record). Leídos a mano: **los dos son `UPL-1.0`, la Universal Permissive License —
de las más permisivas que existen, más que MIT en materia de patentes.**

🔴 **Y no es una familia nueva: `agents/top.md` y `repos/foundations.md` las publican COMO `UPL-1.0` desde
pasadas anteriores, con tamaño y huella.** El lector de mapa de la 97 y el de esta pasada devolvían `ILEGIBLE`
**sobre los mismos ficheros que las tablas ya tenían resueltos.**

Medida sistemática de la brecha, con el **normalizador** como juez:

| | n | ejemplos |
|---|---|---|
| familias que el lector **reconoce** | **33** | — |
| 🔴 **familias que estas tablas PUBLICAN y el lector NO resolvía** | **6** | **`UPL-1.0` · `MIT-0` · `Etalab-2.0` · `CC-BY-3.0-IGO` · `EUPL-1.1` · `OLFL-1.3`** (+ `BSL-1.1`, grafía de Business Source) |

**Las seis están ahora en `FAMILIAS_DE_TABLA`, con una fixtura por familia y colocadas LAS ÚLTIMAS en la cadena
de resolución, para no cambiar ni un veredicto heredado.** Re-barridos los 15 no-resolutores: **2 resuelven**,
y `98-M4` sube de **90 a 92 de 105 (87,6 %)**.

🔑 **Es `96-D4` por tercera vez consecutiva y en su forma más pura.** La 96 lo dijo así: *«"añádase el canal X"
casi siempre quiere decir "impleméntese la receta X que ya está escrita"»*. **Aquí no era una receta escrita:
era un DATO ya publicado, con huella sha256, que el instrumento no consultaba.**
📌 **La contramedida es barata y queda nominada: sembrar la tabla de familias DESDE lo que las tablas publican,
y que la puerta lo compruebe.** ⇒ `Patrón 130`.

### 🔴 `98-D7` — **UNA HUELLA PUBLICADA QUE NO REPRODUCE, Y ES LA PRIMERA VEZ QUE SE RE-COMPRUEBA UNA**

`agents/top.md:1944-1945` publica los dos ficheros de `riege` como **1.873 B, sha256 `a217930c3503`**, y dice
expresamente *«los mismos bytes»*. **Medido hoy: 1.871 B, sha256 `d4a5559ce0ab`** — los dos ficheros siguen
siendo idénticos **entre sí**, pero **no a lo publicado**.

🔑 **Dos bytes y una huella distinta. No se puede decidir desde aquí si el fichero cambió o si la medida
anterior estaba mal, y se declara así.** 🔴 **Lo que sí se puede decir es que ésta es la PRIMERA vez en esta KB
que una huella publicada se vuelve a comprobar: una huella sirve exactamente para esto y llevaba pasadas sin
usarse.** ⇒ Nominado: re-comprobar las huellas publicadas, que es **cero descubrimiento y todo verificación**.

### 🔴 El campo `license` de la API sobre los 5 de `98-M6`: **5 de 5 mal, y 2 de ellos CIEGOS**

| Repo | mapa leído | API dice | veredicto |
|---|---|---|---|
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | AGPL-3.0-only **+ ODbL-1.0** | `AGPL-3.0` | **INCOMPLETO** — esconde el dato usable |
| [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | AGPL-3.0-or-later **+ CC-BY-4.0** | `AGPL-3.0` | **INCOMPLETO** — y pierde el `-or-later` |
| [datex2-tools/datex2-xml2json](https://github.com/datex2-tools/datex2-xml2json) | **OSL-2.1 vs EUPL-1.2** | `EUPL-1.2` | **INCOMPLETO** — elige una de una contradicción y no dice que eligió |
| [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | GPL-3.0-or-later | `NOASSERTION` | 🔴 **CIEGO** |
| [public-transport/transitous](https://github.com/public-transport/transitous) | 7 licencias en 12 rutas | `null` | 🔴 **CIEGO** |

⇒ **`98-P6` ACIERTO** (el sello pedía > 50 % mal reportados sobre un `98-M6` ≥ 4; salió **5 de 5 = 100 %**).
🔴 **Las tres incompletitudes van TODAS en la dirección cara: ocultan la licencia MÁS PERMISIVA del repositorio.**

🥇 **Y la inversión que esta pasada tiene que declarar contra sí misma: sobre los dos `riege`, la API acertó
(`UPL-1.0` en los dos) y el lector de esta KB estuvo CIEGO.** Veintidós pasadas midiendo que el campo de la API
es un aserto de tercero incompleto, y **el primer caso en que uno de los dos canales es claramente mejor que el
otro, el mejor es la API.** **Se publica porque es verdad, no porque convenga.**

"""


def insertar(path, bloque):
    src = open(path, encoding="utf-8").read()
    lineas = src.split("\n")
    propias = [i for i, l in enumerate(lineas)
               if re.match(r'^## 2026-12-29 — pasada 98: ', l)]
    if propias:
        print(f"  ABORTA {path}: la cabecera propia ya existe en {[i+1 for i in propias]}")
        return False
    sueltas = src.count("pasada 98")
    print(f"  {path}: la cadena suelta `pasada 98` aparece {sueltas} vez/veces "
          f"ANTES de escribir un byte (la guarda NO se ancla a ella)")
    fechadas = [i for i, l in enumerate(lineas)
                if re.match(r'^## \d{4}-\d{2}-\d{2} — pasada \d+:', l)]
    assert fechadas, f"{path}: no hay ninguna cabecera fechada que anclar"
    corte = fechadas[0]
    print(f"    {len(fechadas)} cabeceras fechadas; la primera en la linea "
          f"{corte+1} -> se inserta ENCIMA")
    assert lineas[corte - 1].strip() == "", (
        f"{path}: la linea {corte} deberia estar en blanco, trae {lineas[corte-1]!r}")
    nuevas = bloque.rstrip("\n").split("\n")
    lineas[corte:corte] = nuevas + [""]
    open(path, "w", encoding="utf-8").write("\n".join(lineas))
    print(f"    insertadas {len(nuevas)+1} lineas; fichero {len(lineas)} lineas "
          f"(antes {len(src.split(chr(10)))})")
    return True


if __name__ == "__main__":
    ok = all(insertar(p, t) for p, t in TEXTO.items())
    sys.exit(0 if ok else 1)
