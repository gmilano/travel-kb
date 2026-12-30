
---

## Pasada 126 (2026-12-30) — tres recetas, y la primera existe porque el ARREGLO que esta KB se ordenó a sí misma fabricaba una licencia

## Patrón 243 — la regla que repara una ceguera de GRAFÍA convierte un PUNTERO en una concesión, y el único freno es una minúscula

**Enunciado.** Cuando un clasificador falla por leer el NOMBRE del fichero en vez del cuerpo
(`Patrón 239`), la reparación evidente es *«si el título nombra una familia y el fichero pesa lo
suficiente, concede»*. **Esa regla admite como concesión el boilerplate que sólo SEÑALA la
licencia**, porque el boilerplate nombra la familia y pesa más que el umbral.

**Medido, pasada 126, sobre los 5 ficheros que la 125 rechazó por grafía:** la regla hizo pasar a
`CONCESION` **2 de 5**, y **sólo 1 de los 2 es una concesión**:

| Fichero | Bytes | ¿La regla concede? | ¿Es una concesión? |
|---|---|---|---|
| `TaskarCenterAtUW/workspaces-backend/LICENSE.template` | 1.074 | SÍ | ✅ **sí** — MIT íntegra |
| `ZUGFeRD/mustangproject/NOTICE` | 2.425 | SÍ | 🔴 **NO** — apéndice Apache, *«you may not use this file except in compliance with the License»* |

🔴 **Y el filo: `GIScience/openrouteservice/NOTICE.md` (1.590 B) dice «licensed under the Apache
license, Version 2.0» y NO pasó — únicamente porque `familia()` compara con `*"Apache License"*`
y el fichero escribe `license` en minúscula.** Con el matcher insensible a caja —que es
precisamente el arreglo que `122-D4` aplicó a las GRAFÍAS— **la regla habría publicado
`Apache-2.0` sobre un repositorio que esta KB publica como `LGPL-3.0`**, en la dirección
PERMISIVA. Control en `compose/pasada126_caja.sh`.

🔑 **Dos defectos míos en direcciones contrarias se cancelaron y el veredicto salió bien por
accidente — la misma mecánica que `125-D2`, dos pasadas seguidas.**

⇒ **Regla.** El umbral de una regla de concesión **no es el tamaño ni el título: es la presencia
del VERBO DE OTORGAMIENTO** (*«Permission is hereby granted»*, *«is licensed under … you may»* en
primera persona del otorgante, el articulado de la GPL). **Un fichero que REMITE a una licencia no
la concede, aunque la nombre y aunque pese 2 KB.**

## Patrón 244 — un barrido mecánico dio 11, luego 6, luego 1; sólo LEER adjudicó

**Enunciado.** Un test de *«¿la cardinalidad declarada coincide con la del fichero citado?»* parece
mecánico y no lo es: **el resultado depende por completo de la UNIDAD DE COMPARACIÓN**, y cada
unidad plausible da un número distinto sobre los mismos datos.

**Medido, pasada 126, sobre 429 instrumentos:**

| Unidad de comparación | Desajustes | Qué estaba mal |
|---|---|---|
| reclamo × **cada** fichero que el bloque menciona | **11 de 12** | 🔴 **producto cartesiano**: «30 slugs» se compara contra los 3 ficheros del bloque y acusa 2 desajustes inventados |
| reclamo con **vinculación inequívoca** (el bloque cita UN solo fichero comparable) | **6 de 6** | 🔴 la regla **excluyó el único `COINCIDE`** y devolvió un 100 % |
| **lectura a mano de los 6** | ✅ **1** | el resto no afirma haber transcrito nada: cita el instrumento que HIZO el barrido, no una lista |

**Los cinco falsos positivos, nombrados:** `pasada97_insercion_trending.py:75` («104 repositorios»
es lo barrido, el fichero es el instrumento) · `pasada98_insercion_trending.py:74` (igual) ·
`pasada119_insercion_trending.py:13` (dos hallazgos sobre `otaip` y un fichero citado por la serie
de ruido) · `pasada111_agujas14.py:1` (afirma misma FORMA, no misma lista) ·
`pasada106_obligacion130.py:40` (**el propio comentario, dos líneas más abajo, YA dice que ese
artefacto guarda cifras y no items** — `106-D1`).

🔑 **Una tasa de fallo del 91,7 %, luego del 100 %, y la verdad era 1 de 6. Los tres números salen
del mismo corpus y de instrumentos que corrieron sin error.**

⇒ **Regla.** Antes de publicar una tasa, **enséñese la unidad que la produce y pruébese al menos
otra**. Si dos unidades plausibles dan 11 y 1, **la tasa no es el hallazgo: la unidad lo es.**

## Patrón 245 — un caso único ascendido a PATRÓN y a NOMINACIÓN no tenía hermanos: 429 instrumentos, 0

**Enunciado.** `Patrón 240` («una transcripción a mano se convierte en patrón publicado») se
escribió desde **un** caso. La nominación 1 de la 125 ordenó barrer el resto del corpus
preguntando *«¿cuántas más hay?»*. **Barrido completo: 429 instrumentos, 415 bloques con verbo de
reclamo, 174 que citan otro fichero, 39 que declaran una cardinalidad, 12 comparables — y
exactamente 1 desajuste real, EL YA CONOCIDO.**

🔑 **`Patrón 240` no es una clase: es un caso.** La nominación daba por hecha la generalización y
el barrido la refuta. **`126-P1` y `126-P2` se sellaron prediciendo ACIERTO las dos y las dos
salieron REFUTADAS** — el valor de la pasada está ahí, no en los aciertos.

⇒ **Regla.** Un patrón derivado de UN caso se publica con **el tamaño de su evidencia en el
título**. Y una nominación que ordena barrer *«cuántas más hay»* debe admitir **«ninguna»** como
resultado publicable — si no, el barrido sólo puede confirmar.

### 🧪 Receta P126-1 — inventario de licencias que no se puede engañar con un `NOTICE`

**Repos:** [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) (LGPL-3.0),
[`ZUGFeRD/mustangproject`](https://github.com/ZUGFeRD/mustangproject) (Apache-2.0),
[`odoo/odoo`](https://github.com/odoo/odoo) (LGPL-3.0) como banco de pruebas.
**Módulo:** `compose/lector_concesion_v2.py`.

1. Resolver la rama por defecto con `git ls-remote --symref` **antes de nada** (`Patrón 238`:
   `odoo/odoo` vive en `20.0`).
2. Barrer las **36 grafías** de `NOMBRES` — no 4, no 21 (`Patrón 240`).
3. **Excluir del corpus de concesiones** `NOTICE*`, `COPYRIGHT*` y `THIRD_PARTY_LICENSES`
   **por lo que contienen, no por el nombre**: se descartan si el cuerpo no trae verbo de
   otorgamiento (`Patrón 243`).
4. Si existe `LICENSE.LESSER` o `COPYING.LESSER`, **manda** (`MANDA_SI_EXISTE`, `122-D6`).
5. 🔴 **Nunca** cerrar una celda con `license.spdx_id` de la API: hoy mismo dice `GPL-3.0` donde
   la concesión es `LGPL-3.0` y `NOASSERTION` sobre la LGPL de Odoo.
6. Control obligatorio: un MIT íntegro **debe** salir `CONCEDE` y un `NOTICE` de Apache **debe**
   salir `NO CONCEDE`, **en la misma tabla de pruebas**.

### 🧪 Receta P126-2 — cumplir la licencia del CÓDIGO y la atribución de los DATOS, que son dos

**Repo:** [`liketrek/TREK`](https://github.com/liketrek/TREK) (AGPL-3.0, 16.677★, MCP server incluido).

1. `LICENSE` ⇒ **AGPL-3.0**: si se ofrece como servicio, el fuente modificado se publica.
2. `NOTICE.md` (6.876 B) ⇒ **obligación SEPARADA**: atribuir **geoBoundaries** (fronteras
   admin-0 y admin-1) en el producto.
3. Componer: TREK como planificador + su MCP server como herramienta del agente; el motor de
   ruteo **no** se toma de TREK sino de [`valhalla/valhalla`](https://github.com/valhalla/valhalla)
   (**MIT**) o [`graphhopper/graphhopper`](https://github.com/graphhopper/graphhopper)
   (**Apache-2.0**), para que **el plano de ruteo quede fuera del copyleft de red**.
4. 🔑 **Entregable de compliance: DOS listas, no una.** Licencias de código y atribuciones de
   datos. Esta KB tenía la primera y no la segunda.

### 🧪 Receta P126-3 — auditar un corpus de instrumentos sin fabricar la tasa

**Instrumentos:** `compose/pasada126_transcripciones.py` + `compose/pasada126_mismo_objeto.py`.

1. Contar la **población** antes de poner ningún bar (`126-M1`: 429 / 415 / 174 / 39).
2. Quitar del regex de números **los dígitos del nombre del fichero citado** (`126-D1`) y los de
   `coding: utf-8`, `pasada NNN`, `Obligacion NNN` (`126-D2`). Sin esto la población es 100 % por
   construcción.
3. Exigir **mismo objeto**: el sustantivo declarado debe aparecer DENTRO del fichero citado.
4. 🔴 **Exigir vinculación inequívoca** y, aun así, **leer los supervivientes a mano**: el paso 3
   dejó 12, el 4 dejó 6 y la lectura dejó **1** (`Patrón 244`).
5. Publicar **las tres cifras y la unidad de cada una**, nunca sólo la última.
