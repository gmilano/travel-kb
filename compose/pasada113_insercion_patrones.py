#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""APPEND de patrones. Convencion MEDIDA: `## Patron N` es una SERIE GLOBAL (no por pasada).
Ultimo publicado antes de esta pasada: 182 => la 113 abre en 183. Se comprueba en codigo."""
import os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUTA = "compose/patterns.md"
previos = [int(n) for n in re.findall(r'^## Patrón (\d+)', open(RUTA, encoding="utf-8").read(), re.M)]
assert max(previos) == 182, f"ABORTA: ultimo patron {max(previos)}, se esperaba 182"
PRIMERO = max(previos) + 1
print(f"=== serie GLOBAL: {len(previos)} cabeceras numeradas, ultima {max(previos)} => abre en {PRIMERO}")

BLOQUE = """
## Patrón 183 — Toda cota exige un control negativo DEL OPERADOR, y el margen solo no lo da

**El caso.** La obligación 139 (pasada 112) exige declarar el MARGEN entre la tasa base y la cota.
`112-P4a` lo tenía enorme —cota 50 %, medido 100 %— y **no midió nada**, porque `git log -S` sobre
un numeral desnudo devuelve algo en casi cualquier fichero: **el operador era incapaz de devolver
el valor que falsaba la cota.** El margen y la capacidad de fallar son propiedades distintas.

**La regla.** Junto a cada cota se sella un **control negativo del OPERADOR**: un caso construido o
ya etiquetado donde el operador **DEBE** devolver el valor falsador, ejecutado e impreso **antes**
de leer el dato nuevo. Y, al lado, un **control positivo** (`retail` `89-D2`: un control negativo
sólo es control si algo positivo pasa a su lado). Si el negativo no fira, la predicción se declara
**NO MEDIBLE** y no se cobra, aunque su margen sea enorme. ⇒ **obligación 140.**

**Medido en esta misma pasada, y da un caso de cada clase:**

| Predicción | Margen | ¿El operador puede fallar? | Resultado |
|---|---|---|---|
| `112-P4a` (numeral desnudo) | enorme (50 % → 100 %) | 🔴 **NO** (373 de 373) | acierto **vacío** |
| `113-P5a` (cifra CON su unidad) | enorme (60 → 251) | ✅ **SÍ** (`999999 fichas` → 0 commits) | acierto **legítimo** |

🔑 **La 139 sola no distingue las dos filas; la 140 sí.** Las dos obligaciones juntas son lo que
separa un acierto de una tautología cara.

**Y su mitad barata, que se pagó sola la primera vez que corrió:** antes de sellar, comprobar **en
código** que el nombre de la aguja de validación no está en el vocabulario de la receta que se
juzga (`112-D4`). En esta pasada esa comprobación sacó **4 de las 12 agujas** del denominador
(`GBFS`, `NDC`, `NeTEx`, `TransXChange`) **antes** de medir, no después.

## Patrón 184 — Dos arreglos de la misma pasada pueden CANCELARSE, y puntuarlos por separado lo oculta

**El caso.** La pasada 112 produjo dos resultados independientes: `112-D2` identificó **13 filas que
sólo casan en plural** y proponía arreglar la frontera de palabra; `112-P1` **ejecutó la poda** de
8 términos del vocabulario. La nominación para la 113 se escribió con el número de `112-D2` (13) y
se selló como *«≥ 10 de las 13»*. Medido: **9 recuperadas**, `113-P2a` **REFUTADA**.

**La causa no es el arreglo: es la interacción.** De las 13 filas, **2 dependían de términos que la
poda de la misma pasada eliminó** (`ayushsharma82/AsyncElegantOTA` por `ota`, `harryjo97/GDSS` por
`gds`). El universo recuperable no era 13 sino **11**, y sobre 11 el arreglo recupera **9 de 9
posibles, el 100 %**. **El arreglo funcionó perfectamente y la predicción cayó.**

**La regla.** Cuando una pasada publica dos hallazgos que tocan el mismo artefacto, el denominador
de cualquier nominación derivada **se re-deriva DESPUÉS de aplicar el otro hallazgo**, no antes.
Puntuar los dos por separado hace invisible la intersección, porque **cada uno es correcto en su
propia hoja**. 🔑 Es un pariente de la obligación 116 (re-derivar el denominador con su FILTRO y no
con su NOMBRE), extendido a: **re-derivarlo también contra los arreglos hermanos.**

## Patrón 185 — Para un token corto y homónimo, `search/repositories` no es un canal de descubrimiento

**El caso, con el recall medido contra un patrón de oro propio.** Esta KB publica **25
repositorios** cuyo nombre contiene el token de cuatro agujas de artefacto (`NDC` 11, `SSIM` 7,
`VDS` 4, `SSM` 3). Se sondearon las cuatro agujas desnudas y **devolvieron 0 de los 25**. Se
probaron las cuatro configuraciones posibles de la consulta:

| Configuración | Recall |
|---|---|
| `q=<token>&sort=stars` | **0 de 25** |
| `q=<token> in:name&sort=stars` | **0 de 25** |
| `q=<token>` sin `sort` (relevancia por defecto) | **1 de 15** medidos |
| `q=<token> in:name` sin `sort` | **0 de 15** medidos |

**El mecanismo NO es el alcance del match.** `in:name` redujo el denominador un 3 % en `NDC`
(3998 → 3878) y **no cambió el recall en ninguna**. El mecanismo es **el orden por estrellas
combinado con una ventana de 30**: los repositorios de dominio de este vertical tienen **0–5
estrellas**, y basta un homónimo con 20 para sepultarlos.

**La regla.** Antes de concluir *«el estrato no existe»* o *«la aguja no capta»*, **mídase el
recall contra los miembros que la propia KB ya publica.** Si el recall es 0 y la precisión es 0, lo
que falla es la RECUPERACIÓN, no el estrato. Y la ruta que sí funciona está medida: los 25 se
hallaron por un **token VECINO del mismo estrato** —`li0ard/vds` entró por `emrtd` en la 112, no
por `vds`—. 📌 **Corolario barato: `total_count` llega en la misma llamada y antes de etiquetar una
sola ficha.** En esta pasada, las 2 agujas con `total_count < 100` son exactamente las 2 que
superan el 50 % de precisión. 🔴 **Ese umbral se eligió DESPUÉS de ver los datos y NO se cobra: va
sellado para la 114 con prueba fuera de muestra.**

## Patrón 186 — El lector de FICHERO y el campo de la API fallan en sitios distintos, y el fichero falla en el TÍTULO

**El caso.** Veinte pasadas de esta KB tratan el campo `license` de la API como *aserción de
tercero* y el fichero como la verdad (`Patrón 166`). Esta pasada mide, por fin, **la dirección de
fallo del lector de fichero** — y en 2 de 44 repositorios **la API acertó y el fichero no**:

| Repo | Fichero dijo | Verdad | API dijo |
|---|---|---|---|
| `Price-Win/pricewin-skills-hub` | `MIT` | **`MIT-0`** (título: *MIT No Attribution*) | `MIT-0` ✅ |
| `marcplouhinec/opentravelmate` | `GPL-3.0` | **`LGPL-3.0`** (`COPYING.LESSER`, 7651 B, 200) | `LGPL-3.0` ✅ |

**Las dos en dirección RESTRICTIVA**, el inverso exacto de `Patrón 182` (donde el fichero era más
permisivo que la API). **La API, en cambio, falla por `NOASSERTION` sobre concesiones reales: 2
casos esta pasada** (`gcaguilar/bizidashboard` GPL-3.0, `OpenTravel-Forum-2016/otaforum-tooling`
Apache-2.0).

**La regla.** No hay canal bueno y canal malo: hay **dos canales con fallos complementarios**. El
fichero falla en la **resolución de título** (variantes nombradas: `MIT No Attribution`,
`BSD-3-Clause` frente a `BSD`) y en la **lista de nombres**. La API falla en **ausencia de match**.
⇒ **Cuando discrepan, la pregunta útil no es cuál gana sino en cuál de los dos modos estamos**, y
se resuelve leyendo los dos primeros renglones del fichero y comprobando si hay un SEGUNDO fichero.

## Patrón 187 — El barrido completo de nombres es NECESARIO y NO SUFICIENTE: `COPYING.LESSER` cambia el significado de `COPYING`

**El caso.** `Patrón 182` (pasada 112) estableció que no hay que parar en el primer fichero de
concesión con HTTP 200, porque una disyunción (`LICENSE-MIT` **y** `LICENSE-APACHE`) necesita verse
entera. Esta pasada aplicó esa regla a rajatabla —**44 rutas por repositorio, 2 ramas × 22 nombres,
sin parar nunca**— y **aun así publicó una concesión equivocada**, porque `COPYING.LESSER` **no
estaba en la lista de 22 nombres**.

**Por qué este caso es peor que una disyunción.** `marcplouhinec/opentravelmate` publica `COPYING`
con el **texto literal de la GPL-3.0**. Leído solo, es GPL-3.0 y el lector no se equivoca al
clasificarlo. Pero el repositorio publica **además** `COPYING.LESSER`, y la LGPL-3.0 **incorpora el
texto de la GPL por referencia**: el segundo fichero **no añade una alternativa, REDEFINE el
primero**. 🔑 **Una disyunción se ve contando ficheros; esto sólo se ve conociendo la relación
entre dos nombres concretos.**

**La regla.** La lista de nombres es el límite real del lector, no el criterio de parada. Mínimo
obligatorio a partir de aquí: **`COPYING.LESSER`, `COPYING.LIB`, `LICENSE.LESSER`** junto a
`COPYING`, y toda la familia de ortografía británica (`LICENCE`, `111-D9`/`112-D7`, tercera pasada
que lo cobra). 📌 **Y el aviso de forma: esta KB ha barrido 12, 15, 22, 26, 41, 44 y 45 nombres en
distintas pasadas. El número no es la medida — la COBERTURA DE FAMILIAS lo es.**

## Patrón 188 — La cifra CON SU UNIDAD colapsa la historia de un denominador; el numeral desnudo no

**El caso.** `112-D5` dejó medido que `git log -S` sobre un numeral desnudo fecha **373 de 373
(100 %)** de los denominadores del corpus, pero sólo **49 (13,1 %)** con origen inequívoco (≤ 3
commits): `7` y `221` aparecen en casi cualquier commit de cualquier fichero. Esta pasada repitió
la búsqueda sobre los **324 ambiguos** usando la cifra **con su unidad** (`«242 fichas»`, no `242`).

**Medido: 251 de 324 pasan a inequívocos (77,5 %)**, con colapsos de historia de dos órdenes:

| Fila | Cadena | Commits con numeral desnudo | Con la unidad pegada |
|---|---|---|---|
| `agents/top.md:2261` | `5 slugs` | 114 | **1** |
| `agents/top.md:1569` | `7 filas` | 112 | **2** |
| `agents/top.md:2013` | `22 slugs` | 75 | **1** |
| `agents/top.md:3342` | `404 filas` | 28 | **1** |

Total del corpus: **49 → 300 de 373 inequívocos (80,4 %)**.

**La regla.** Un denominador se fecha por **la cifra y su unidad juntas**, nunca por la cifra sola.
🔑 **Y el matiz que importa para la obligación 140: con la unidad pegada el operador SIGUE
devolviendo ≥ 1 commit en las 324 filas reales —no elimina ninguna—, pero DEVUELVE 0 para una
cadena fabricada que no existe (`999999 fichas`).** Ésa es exactamente la diferencia entre el
operador de `113-P5a` y el de `112-P4a`: el primero **puede** fallar y no falla; el segundo no
podía.
"""
antes = open(RUTA, encoding="utf-8").read()
with open(RUTA, "a", encoding="utf-8") as fh:
    fh.write(BLOQUE if antes.endswith("\n") else "\n" + BLOQUE)
txt = open(RUTA, encoding="utf-8").read()
assert txt.startswith(antes), "ABORTA: no es un APPEND puro"
ahora = [int(n) for n in re.findall(r'^## Patrón (\d+)', txt, re.M)]
nuevos = sorted(set(ahora) - set(previos))
assert nuevos == list(range(PRIMERO, PRIMERO + len(nuevos))), f"ABORTA: serie con hueco: {nuevos}"
print(f"=== publicados {nuevos} (sin huecos); total {len(ahora)} cabeceras numeradas")
