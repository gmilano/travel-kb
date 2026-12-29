#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion en los dos `trending.md` -- pasada 99 (travel). APPEND-ONLY.

Obligacion 85: la frontera se MIDE EN EL FICHERO VIVO, justo antes de escribir.
Obligacion 113: guarda de idempotencia anclada a CABECERA PROPIA.
Los dos ficheros PREPENDEN: seccion fechada nueva ARRIBA, historia debajo. El
punto de insercion es la PRIMERA cabecera `## ` del fichero (tras frontmatter e
intro), medido, NO heredado de un numero de linea escrito en otra pasada.
"""
import re, sys

CAB = "## 2026-12-29 — pasada 99:"

def inserta(ruta, bloque):
    lineas = open(ruta, encoding="utf-8").read().split("\n")
    propias = [i+1 for i, l in enumerate(lineas) if l.startswith(CAB)]
    if propias:
        print(f"  ABORTA {ruta}: la cabecera propia ya existe en {propias}")
        return False
    idx = [i for i, l in enumerate(lineas) if re.match(r'^## ', l)]
    if not idx:
        print(f"  ABORTA {ruta}: no hay ninguna cabecera `## `")
        return False
    corte = idx[0]
    print(f"  {ruta}: primera `## ` MEDIDA en la linea {corte+1} "
          f"(total vivo {len(lineas)} lineas)")
    b = bloque.strip("\n").split("\n") + [""]
    lineas[corte:corte] = b
    open(ruta, "w", encoding="utf-8").write("\n".join(lineas))
    print(f"    insertadas {len(b)} lineas ANTES de la linea {corte+1}; "
          f"total ahora {len(lineas)}")
    return True

AGENTES = """
## 2026-12-29 — pasada 99: **la huella que la 98 declaró rota REPRODUCE — y el fallo era `rstrip()` de dos saltos de línea**: 26 de 26 huellas publicadas se re-comprueban al byte

> **Serie de ruido #39** (`compose/pasada99_serie_ruido.py`). 🔴 **El id se DERIVA en código, no se lee del
> campo de flota:** `rotation.json` dice `travel: 23`, el máximo **de la serie VIVA** leído en los ficheros es
> **#38** ⇒ se publica **#39**. **Undécima pasada de flota en que el campo va por debajo.**
> 🔑 **Y esta vez la regla de flota necesitó un refinamiento que cuesta declarar** (`99-D5`): aplicada
> literal —*«el máximo LEÍDO EN LOS FICHEROS»*— mi primera versión leyó **#238** y habría saltado la serie de
> #39 a **#239**. No por la numeración abandonada de la pasada 77, sino porque **leyó una FRASE QUE ADVIERTE
> sobre ella** (*«la serie de ruido salió #238 y es de una numeración ABANDONADA»*) **como si fuera el dato
> contra el que advierte.** Es `96-D10`/`95-D8`: **un chequeo de vocabulario no distingue cometer un error de
> denunciarlo.** Anclado ahora en la FORMA DE PUBLICACIÓN del rótulo vivo y acotado por *una por pasada*.

### 🥇🥇🥇 Lo que esta pasada retira de la KB: **`98-D7` era un defecto del RE-CHEQUEO, no del fichero**

La 98 publicó, como primera re-comprobación de una huella en la historia de esta KB, que
`agents/top.md:1944-1945` afirmaba **1.873 B / sha256 `a217930c3503`** para los dos ficheros de `riege` y que
«medido hoy» daban **1.871 B / `d4a5559ce0ab`**. Y declaró honestamente que *«no se puede decidir desde aquí si
el fichero cambió o si la medida anterior estaba mal»*.

**Medido hoy, por bytes, con la ruta y la rama que la propia fila publica:**

| qué | valor |
|---|---|
| `riege/one-record-converter` → `main/LICENSE.md` | **1.873 B · sha256 `a217930c3503`** ✅ **reproduce** |
| `riege/cargoxml-jaxb` → `main/LICENSE` | **1.873 B · sha256 `a217930c3503`** ✅ **reproduce** |
| el fichero termina en | `…S IN THE SOFTWARE.\\n\\n` (**dos saltos finales**) |
| `rstrip()` del contenido y vuelto a medir | **1.871 B · sha256 `d4a5559ce0ab`** ⇐ **la cifra exacta de la 98** |

🔑 **El mecanismo queda identificado al byte: el re-chequeo de la 98 recortó los blancos finales antes de
calcular el hash.** El fichero no ha cambiado, la huella publicada era y es correcta, y **la medida que falló
fue la que denunciaba el fallo.** 🔴 **La 98 planteó el dilema como {cambió el fichero} vs {estaba mal la medida
vieja} y la respuesta es una TERCERA opción que ninguna de las dos ramas nombraba: estaba mal la medida NUEVA.**
⇒ `Patrón 131`. **Una huella se calcula sobre LOS BYTES TAL COMO SE SIRVEN; cualquier normalización previa
—`strip`, modo texto, conversión de saltos— destruye la única propiedad por la que existe un hash.**

**Y el resultado completo de la nominación 2 de la 98:** de las **26** afirmaciones de huella auditadas
(19 por enlace `github.com/…`, 7 por slug en prosa), **reproducen las 26 = 100,0 %**, bytes Y hash.
`n_min` sellado antes de tocar la red: **18**. **No falló ninguna.**

| repositorio | ruta real | bytes | sha256-12 |
|---|---|---|---|
| [riege/one-record-converter](https://github.com/riege/one-record-converter) | `main/LICENSE.md` | 1.873 | `a217930c3503` |
| [IATA-Cargo/ONE-Record](https://github.com/IATA-Cargo/ONE-Record) | `master/LICENSE` | 1.067 | `ab47bc573d9e` |
| [eurocontrol/pybada](https://github.com/eurocontrol/pybada) | `main/LICENCE.txt` | 13.826 | `469bc06528d4` |
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | `main/license.txt` | 11.358 | `cfc7749b96f6` |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | `master/LICENSE.md` | 4.445 | `d2f621f59aa4` |
| [russellporter/openskimap.org](https://github.com/russellporter/openskimap.org) | `master/LICENSE` | 11.357 | `c71d239df917` |

📌 **Las 20 restantes están en `compose/pasada99_huellas_resultado.json`, con ruta, rama e intentos.**

### 🔴 `99-P1c` quedó INPUNTUABLE, y la condición estaba declarada ANTES

Sellé que las afirmaciones **sin ruta publicada** reproducirían MENOS que las que sí la traen, **y declaré en
el sobre que podía quedar impuntuable si el barrido de grafías resolvía la ruta en todas.** Medido:
**17/17 con ruta y 9/9 sin ruta, 100 % las dos.** 🔑 **La condición de impuntuabilidad se escribió antes y se
cumplió tal cual; es la primera vez que esta KB declara una y acierta en declararla.**
**Coste real del barrido:** `ramonvanschaik/ssim` e `IATA-Cargo/one-record-server-java` necesitaron **21
intentos** cada uno y `Kamra-PMS/kamra-pms` **9** — las demás, 1 o 2.

### ⚠️ `yealexchen/flyai`, vigésima medición

La consulta global volvió a devolver que `flyai` *«is fully open source under the MIT license»*. **Sigue sin
fichero de concesión: ni una de las 38 sondas (19 grafías × 2 ramas) resuelve.** 🔴 **Sexto locus, sexta pasada,
misma respuesta: el README no es vinculante y el agregador no lo comprueba.**
"""

REPOS = """
## 2026-12-29 — pasada 99: **la API de GitHub no se EQUIVOCA: se CALLA** — 16 de 16 aciertos donde afirma, 0 discrepancias, 7 silencios; y el único repo nuevo del mes declaraba en `LICENCE`, la grafía británica

### 🥇🥇 `99-P5` REFUTADA, y la refutación corrige el relato de esta propia KB

Sellé que el `license.spdx_id` de la API **discreparía** de la familia leída de los bytes en **≥1** de los
repositorios con huella re-comprobada. **Medido sobre 23 repositorios:**

| estado | n | qué significa |
|---|---|---|
| **COINCIDE** | **16** | la API afirma y acierta |
| **LA API NO AFIRMA** | **7** | `NOASSERTION` (4), sin item en `search` (2), error de la API (1) |
| **DISCREPA** | **0** | 🔴 **ninguna** |

🔑 **La 98 escribió *«el campo `license` de la API sobre `98-M6`: 5 de 5 MAL»* y `retail` `89` lo registró
«equivocado en la dirección permisiva». Sobre este estrato el modo de fallo es OTRO: la API es CIEGA, no
mentirosa.** Y la ceguera es cara igual pero de forma distinta: **tres de los siete silencios
—[slasert/DarkPatternGuard](https://github.com/slasert/DarkPatternGuard),
[muneeb-io/skycargo-oss](https://github.com/muneeb-io/skycargo-oss) y
[rok/ssim](https://github.com/rok/ssim)— llevan en sus bytes un título MIT o GPL perfectamente canónico.**
⚠️ **Se declara el alcance: 23 repositorios de los que esta KB ya tenía huella, no el corpus entero.**
**Y los dos `riege` son el caso inverso que la 98 encontró y que aquí se confirma: `UPL-1.0` por la API y
`UPL-1.0` por el título.**

### 🔴 El defecto más peligroso de la pasada fue MÍO, y apuntaba hacia donde esta KB ya cree

`99-D6`: la primera versión del instrumento dejó un bucle muerto que hacía `api.pop(slug)` **sobre el propio
diccionario de respuestas y lo vaciaba**. Imprimió **«DISCREPAN 23 de 23»**. 🔑 **Una cifra dramática,
verosímil, completamente falsa — y en la dirección que CONFIRMA el prejuicio de esta KB sobre la API.**
**Un fallo que concuerda con lo que ya se cree es el que menos preguntas recibe**, y éste sólo cayó porque
23 de 23 es demasiado redondo. 🔴 **Y un segundo, `99-D7`:** detectaba la familia barriendo **el cuerpo entero
a primera coincidencia**, y los textos de licencia **citan otras licencias** — el apéndice de compatibilidad de
la EUPL-1.2 lista GPL/AGPL/LGPL/MPL/EPL, así que `eurocontrol/pybada` salía **GPL**. **Esta KB YA TIENE un
lector por TÍTULO (`pasada78_licencia_por_titulo.py`) y escribí uno peor teniendo el bueno: `Patrón 130`
otra vez, y van tres pasadas.**

### 🆕 El único repositorio nuevo que sobrevivió al `grep`: `unseen1980/awesome-travel`

De **12 candidatos** devueltos por las ocho consultas, **11 ya estaban publicados aquí** (comprobado con
`grep` ANTES de escribir fila: `flyai` 96 coincidencias, `alibaba-flyai/flyai-skill` 53, `TelivityAI/haip` 46,
`wander-agent` 29, `otaip` 29, `michaelpersonal/trip-optimizer` 25, `Yuntu` 21, `pydevcasts/travelai` 20,
`zero-to-mastery/travel-guide` 15, `Danceiny/gotry` 15, `RajveerSingh-24/ai_travel_agent` 14).

| Repo | Licencia (leída por bytes) | ★ | `pushed_at` | Qué es, y qué NO |
|---|---|---|---|---|
| [unseen1980/awesome-travel](https://github.com/unseen1980/awesome-travel) | **MIT** — `master/LICENCE`, **1.077 B, sha256 `7eabcc6d4b52`**, «Copyright (c) 2022 Christos Koutsiaris» | **421** | 2026-12-03 | Índice curado de APIs y recursos para construir una app de viaje. 🔴 **Es DOCUMENTACIÓN, no código ejecutable** — mismo caso que `ddoeppner/awesome-one-record`. Se publica como índice, no como base |

🔴 **Y trae la lección que esta KB compró y vuelve a pagar: `LICENCE`, LA GRAFÍA BRITÁNICA, en `master`.**
Las tres primeras grafías dieron 404; **apareció en el intento 20 de 38** (19 grafías × 2 ramas). **Una sonda
de 3 grafías habría publicado «sin concesión» sobre un MIT perfectamente válido de 421★.** Es `89-D9` de
`retail` y `98-D9` de aquí, **tercera repetición**. 🥇 **Y en este caso la API acertaba (`MIT`) y una sonda
estrecha propia habría fallado: segundo caso en 23 pasadas en que el mejor de los dos canales es la API.**

### 🔑 Nominación 3 de la 98, medida: **el arreglo de `98-D3` sigue SIN un solo caso que lo ejercite**

Barrido el estrato `99-M2` = **105 repositorios** × 9 manifiestos × 2 ramas:

| magnitud | valor |
|---|---|
| repos con **≥1** manifiesto legible | **65 de 105** |
| repos con **≥2** manifiestos | 🔴 **3** (`99-P3` sellaba ≥8: **REFUTADA**) |
| de ésos, con **licencias que discrepan** tras normalizar | 🔴 **0** (`99-P3b`: **REFUTADA**) |

| repo | manifiestos | qué declara cada uno |
|---|---|---|
| [Danceiny/gotry](https://github.com/Danceiny/gotry) | `package.json` + `pyproject.toml` | **MIT** · *(sin campo)* |
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | `package.json` + `pyproject.toml` | *(sin campo)* · **Apache-2.0** |
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | `package.json` + `composer.json` | *(sin campo)* · **AGPL-3.0-only** |

🔑 **El arreglo del `break` sigue siendo una HIPÓTESIS, pero ahora es una hipótesis CON DENOMINADOR, y el
porqué se ve: cuando un repo trae dos manifiestos, sólo UNO lleva el campo de licencia.** **En los tres casos,
exactamente uno declara.** 🔴 **Para que el `break` importara haría falta un repo donde los dos declaren, y en
105 no hay ninguno.** **Dos pasadas afirmando que el arreglo hacía falta; ésta mide que, sobre este estrato,
no tiene a qué aplicarse.**
"""

if __name__ == "__main__":
    ok1 = inserta("agents/trending.md", AGENTES)
    ok2 = inserta("repos/trending.md", REPOS)
    sys.exit(0 if (ok1 and ok2) else 1)
