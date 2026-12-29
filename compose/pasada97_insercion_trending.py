#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion en los dos `trending.md` -- pasada 97 (travel).

🔴 LOS DOS FICHEROS SON APPEND-ONLY CON SECCION NUEVA ARRIBA. Medido con
`grep -n '^## '`: la primera seccion fechada esta en la linea 17 de
`agents/trending.md` y en la 16 de `repos/trending.md`. NO se escribe esa cifra
a mano: se LOCALIZA la primera cabecera `## YYYY-MM-DD` y se inserta ENCIMA.

🔴 OBLIGACION 113: toda edicion de texto se ancla con un CONTEO DE COINCIDENCIAS,
y el conteo va en un `assert`, no en un comentario (`96-D2`).
🔴 OBLIGACION 113 / `93-D7`: guarda de idempotencia anclada a CABECERA PROPIA, no
a la cadena suelta `pasada 97` -- que la 94 publico como falso positivo. Se
DECLARA cuantas veces aparece la cadena suelta antes de escribir.
"""
import re, sys

TEXTO = {}

TEXTO["agents/trending.md"] = """## 2026-12-29 — pasada 97: **el `break` del lector de mapas** — el instrumento escrito para demostrar «no pares en la primera ruta» paraba en la primera ruta, y por eso una especificación de 933★ llevaba publicada como «ilegible»

> **Serie de ruido #37** (`compose/pasada97_serie_ruido.py`). 🔴 **El id se DERIVA en código, no se lee del
> campo de flota:** `rotation.json` decía `travel: 23` y el máximo local LEÍDO EN LOS FICHEROS era **#36**
> (`agents/trending.md:77`). Se publica desde `max(23, 36) + 1`. **Décima pasada consecutiva de flota en que el
> campo miente** (gaming 322 abajo · enterprise 30 arriba · media 568 abajo · retail 281 abajo · travel 13
> abajo).

### 🆕 Serie de ruido #37 — **la ley del acrónimo se INVIRTIÓ por primera vez en seis mediciones, y el único «acierto» es un falso positivo DENTRO DEL SLUG**

Agujas selladas: `reuse-tool` (nombre propio largo) contra `reuse` (palabra común corta), elegidas sobre el
plano de esta pasada. La ley que esta KB lleva cinco mediciones sosteniendo —*cuanto más largo el acrónimo,
más limpio el canal*— predice que la primera gane.

| aguja | `total_count` | página | FUERTE | precisión de página |
|---|---|---|---|---|
| `reuse-tool` (largo) | 5.357 | 30 | **0** | **0,0 %** |
| `reuse` (corto) | 135.688 | 30 | 1 | 3,3 % |

🔴 **La aguja larga quedó POR DEBAJO de la corta: primera inversión de la ley en seis mediciones.**
🥇 **Y el único FUERTE de las dos páginas es un falso positivo:**
[transitive-bullshit/create-react-library](https://github.com/transitive-bullshit/create-react-library)
(4.742★), que entró porque **`transit` está dentro de `transitive`**.

🔑 **Esto es `96-D5` reproducido EN EL CANAL QUE LA 96 DECLARÓ SEGURO.** La regla que la 96 cerró es **«SLUG
por SUBCADENA · DESCRIPCIÓN por PALABRA»**, y la compró de un solo caso (`tilltnet/mobilityfeed`, que sólo la
subcadena recupera). **Un slug de GitHub lleva el handle del dueño, y un handle es prosa igual que una
descripción.** `transitive-bullshit` es una palabra inglesa. ⇒ `Patrón 126`.
⇒ **`97-P6` REFUTADA: 0 repositorios nuevos.** Se publica el cero, no se maquilla.

### 🔴 Y las ocho consultas obligadas: CERO repositorios nuevos, por primera vez en las DOS mitades

| canal | veredicto | detalle |
|---|---|---|
| **4 consultas REGIONALES** | 🔴 **SATURADAS, decimocuarta pasada consecutiva** | Skift, Phocuswire, Deloitte, Expedia, Marriott Bonvoy, MarketsandMarkets. **Prensa, no código.** ⇒ `97-P4` **ACIERTO** |
| **4 consultas GLOBALES** | 🔴 **CERO, y es la PRIMERA VEZ** | ⇒ `97-P5` **REFUTADA** |

Los cinco candidatos que las consultas globales devolvieron **ya estaban todos en el corpus, con el cuerpo de
su licencia leído en pasadas anteriores**:

| candidato devuelto hoy | estado en esta KB |
|---|---|
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | 36★, ya publicado en **7 ficheros**: *«sin licencia ⇒ NO IMPORTAR»* |
| [virajmishra1/wander-agent](https://github.com/virajmishra1/wander-agent) | 11★, ya publicado: **MIT**, cuerpo 1.032 B, huella `69539425723b` |
| [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | 7★, ya publicado: **MIT** |
| [mater1996/travel-planning](https://github.com/mater1996/travel-planning) | ya publicado: **PolyForm-Noncommercial-1.0.0** (reclasificado en la 96) |
| `pydevcasts/travelai` | 🔴 **NO EXISTE O ES PRIVADO** — y esta KB ya lo midió así **en la pasada 87**. El agregador lo sigue sirviendo como proyecto vivo **diez pasadas después** |

🔑 **El hallazgo no es que las consultas fallaran: es que devolvieron EXACTAMENTE el inventario que esta KB ya
tenía medido mejor que la fuente.** Un canal saturado no deja de responder — **empieza a devolverte tu propio
trabajo**, y sin un corpus contra el que contrastar se publicaría como novedad. **El cero se mide desde el
corpus, y por eso se puede afirmar.**

"""

TEXTO["repos/trending.md"] = """## 2026-12-29 — pasada 97: **los cinco locus nuevos resolvieron 0 de 60 y los dos heredados 50 de 50** — el «séptimo paso» que la 96 nominó añade cero cobertura sobre el sustrato que esta KB más cita

> Barrido de **siete locus** sobre **104 repositorios** con **1.596 sondas de red**
> (`compose/pasada97_lector_mapa.py`). Denominadores sellados antes de medir: `97-M1` 1.699 enumerados ·
> `97-M2` 60 sorteados · `97-M3` 60 existen · `97-M4` **50 resolvieron** · `97-M5` 2 con más de una licencia.

| locus | resolvió sobre `97-M3` = 60 | |
|---|---|---|
| 1 — fichero de concesión en la raíz | **50** | heredado |
| 2 — manifiesto del ecosistema | **22** | heredado (`96-D4`) |
| 3 — `REUSE.toml` | **0** | **nuevo** |
| 4 — `.reuse/dep5` | **0** | **nuevo** |
| 5 — `LICENSES/<SPDX>.txt` | **0** | **nuevo** |
| 6 — subpaquete con fichero propio | **0** | **nuevo** |
| 7 — directorio de datos con fichero propio | **0** | **nuevo** |

⇒ **`97-P2` REFUTADA.** 🔴 **Y el sello ya había medido el mecanismo antes de empezar:** en los 6.966.380 B del
corpus, **fuera** de la ventana de procedencia de la 96, `REUSE.toml` pega **39** veces, `LICENSES/` **36** y
`.reuse/dep5` **13**. **El canal estaba nombrado, tabulado y medido desde la 96; lo que no estaba era en el
instrumento.** Es `96-D4` por segunda vez, y la lección es la misma: **con 7 MB y veintiún pasadas de
vocabulario propio, «añádase el canal X» casi siempre quiere decir «impleméntese la receta X que ya está
escrita».**

### 🥇 El control positivo, y por qué el 0 de 60 es una medida y no un instrumento roto

[public-transport/transitous](https://github.com/public-transport/transitous) (**794★**, push de hoy) devuelve
**7 licencias en 12 rutas** vía `REUSE.toml` + `LICENSES/`: `feeds/**.json` y `website/data/*.json` en
**CC0-1.0**, y siete ficheros en `LICENSES/`. ✅ **El parser lee REUSE.** 🔴 **REUSE es REAL y es RARO: 2 de 104
repositorios del sustrato lo usan.**

### 🥇 Repos nuevos publicados esta pasada — los que el mapa resolvió y el escalar no habría visto

| Repo | Licencia (leída, por ruta) | ★ | Último push | Por qué importa |
|------|---------------------------|---|-------------|-----------------|
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | **código AGPL-3.0** (`LICENSE`) · 🥇 **datos ODbL-1.0** (`data/LICENSE`) | **1.693** | 2026-12-03 | Aeropuertos, aerolíneas y rutas. **El único caso del sustrato donde el dato es más permisivo que el código** — y la API publica `AGPL-3.0` a secas, escondiendo la mitad usable |
| [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | **AGPL-3.0-or-later** el código vía `REUSE.toml`; **CC-BY-4.0 declarada en `LICENSES/` y SIN RUTA** | 1 | 2026-12-28 | Segundo usuario de REUSE del sustrato. Su `REUSE.toml` dice literal que `data/` *«keeps each source catalog's license»* ⇒ **el mapa apunta FUERA del repositorio** |
| [jmrplens/phonometry](https://github.com/jmrplens/phonometry) | **`MIT AND LicenseRef-EASA-ANP`** (`pyproject.toml`) + **MIT** (`LICENSE`) | 148 | 2026-12-29 | Ruido aeroportuario con el modelo ANP de EASA. **Conjunción, no disyunción: las dos aplican**, y `LicenseRef-` no es un identificador SPDX registrado |
| 🔴 [datex2-tools/datex2-xml2json](https://github.com/datex2-tools/datex2-xml2json) | 🔴 **CONTRADICCIÓN: `LICENSE.md` = OSL-2.1 · `pyproject.toml` = EUPL-1.2** | 3 | 2026-12-19 | DATEX II a JSON. **No es un mapa de rutas: es un defecto del repositorio**, y las dos son copyleft de familias distintas. **No incorporar sin preguntar al autor cuál rige** |
| [MobilityData/gbfs](https://github.com/MobilityData/gbfs) | 🥇 **CC-BY-3.0** (corregido: estaba como «ilegible») | **933** | 2026-12-17 | **La especificación GBFS.** La API dice `NOASSERTION`; el fichero dice `Creative Commons Legal Code / Attribution 3.0 Unported` en dos líneas |
| [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | 🥇 **GPL-3.0-or-later** (corregido: estaba como «ilegible») | 17 | 2025-12-29 | IWXXM desde TAC meteorológico. **El `-or-later` sólo vive en el AVISO; el título de una GPL nunca lo dice** |

🔴 **`gbfs` llevaba publicada como «fichero sin concesión legible» siendo CC-BY-3.0, que es incorporable con
atribución.** Es una especificación de 933★ de la que cuelga medio plano de movilidad de esta KB, y **la
clasificación errónea iba en la dirección que hace descartar algo usable.**

"""


def insertar(path, bloque):
    src = open(path, encoding="utf-8").read()
    lineas = src.split("\n")

    # --- GUARDA DE IDEMPOTENCIA, ANCLADA A CABECERA PROPIA (`93-D7`) -------
    propias = [i for i, l in enumerate(lineas)
               if re.match(r'^## 2026-12-29 — pasada 97: ', l)]
    if propias:
        print(f"  ABORTA {path}: la cabecera propia ya existe en "
              f"{[i+1 for i in propias]}")
        return False
    sueltas = src.count("pasada 97")
    print(f"  {path}: la cadena suelta `pasada 97` aparece {sueltas} vez/veces "
          f"ANTES de escribir un byte (la guarda NO se ancla a ella)")

    # --- ANCLA MEDIDA, CON CONTEO EN `assert` (obligacion 113 / `96-D2`) ---
    fechadas = [i for i, l in enumerate(lineas)
                if re.match(r'^## \d{4}-\d{2}-\d{2} — pasada \d+:', l)]
    assert fechadas, f"{path}: no hay ninguna cabecera fechada que anclar"
    corte = fechadas[0]
    print(f"    {len(fechadas)} cabeceras fechadas; la primera en la linea "
          f"{corte+1} -> se inserta ENCIMA")
    assert lineas[corte - 1].strip() == "", (
        f"{path}: la linea {corte} deberia estar en blanco, trae "
        f"{lineas[corte-1]!r}")

    nuevas = bloque.rstrip("\n").split("\n")
    lineas[corte:corte] = nuevas + [""]
    open(path, "w", encoding="utf-8").write("\n".join(lineas))
    print(f"    insertadas {len(nuevas)+1} lineas; fichero {len(lineas)} lineas "
          f"(antes {len(src.split(chr(10)))})")
    return True


if __name__ == "__main__":
    ok = all(insertar(p, t) for p, t in TEXTO.items())
    sys.exit(0 if ok else 1)
