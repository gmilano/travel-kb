# Sobre sellado — pasada 69 (travel)

**Sellado 2026-12-14T17:36Z, ANTES de la primera llamada a `WebSearch` y ANTES de la primera a
`search/code` y `search/repositories`.** Copia fuera del repositorio verificada byte-idéntica con `cmp`.

## Encargo heredado de la pasada 68

🎯 **La LEY nominada, no el ejemplo:** *cuando un emisor publica A LA VEZ una **clave sustituta estable** y un
**identificador legible mutable**, ¿por cuál indexan los consumidores, y qué PREDICE la elección?*

- **(H1)** indexan por el identificador **legible** pase lo que pase ⇒ la clave sustituta es **decorativa**.
- **(H2)** la elección sigue a si el consumidor **cruza con dato de terceros** ⇒ la contaminación viene del
  **JOIN externo**.
- **(H3)** la elección sigue a si el emisor **DOCUMENTA** la clave sustituta como estable ⇒ **el arreglo es
  barato y es del emisor**.

## Corpus elegido, y por qué NO es el de la pasada 68

**Emisor: [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs)** — la especificación GBFS y su
`systems.csv`. El ⛔ de la 68 cierra **OurAirports** (re-claveo, reutilización de 77 identificadores, reparto
altas/bajas). Se honra la ley y se cambia el ejemplo: **otro emisor, otro dato, otra licencia, otro nivel de
clave** (estación de micromovilidad, no aeropuerto).

🥇 **Y además cierra un HUECO DECLARADO Y NO CERRADO EN CUATRO PASADAS**: la obligación heredada de la 64 dice
que **`gbfs python` = 134 y `citibike api` = 77 siguen sin medir salvo su cabeza**. Esta pasada los mide.

⚠️ **Solapamiento declarado por adelantado:** la pasada 64 midió *«el feed GBFS y sus nueve versiones»* — eso
es la pregunta del CONTENEDOR y está ⛔. **Lo virgen, y lo único que se mide aquí, es la IDENTIDAD DE CLAVE**
(`station_id` frente a `name`/`short_name`, y `System ID` frente a `Name`). Si al medir resulta que la 64 ya
tocó la clave, se dice y se abandona el plano.

### DADOS (leídos por bytes ANTES de sellar; no son predicciones)

| Fichero | Bytes | `sha256₁₂` |
| --- | --- | --- |
| `MobilityData/gbfs:gbfs.md` | 130.028 | `bf9af6a90c96` |
| `MobilityData/gbfs:systems.csv` | 187.528 | `fb72de065db3` |
| `MobilityData/gbfs:LICENSE` | 19.467 | `e6bc9e9c4747` |
| `jakehadar/gbfs-client:gbfs/static/systems.csv` | 187.261 | `c6c618ec884b` |
| `jakehadar/gbfs-client:gbfs/client.py` | 2.163 | `08271577bc9b` |
| `jakehadar/gbfs-client:gbfs/services.py` | 2.129 | `7cc5ff1bc7aa` |
| `jakehadar/gbfs-client:gbfs/data/providers.py` | 1.060 | `c946acf8b126` |
| `jakehadar/gbfs-client:LICENSE.txt` | 1.068 | `80355e628199` |

**Dado 1 — licencia del emisor leída por bytes:** `Creative Commons Legal Code` / `Attribution 3.0 Unported`.
⚠️ **CC-BY 3.0, NO 4.0.** Es un dado, no un hallazgo: ninguna predicción se apoya sólo en esto.

**Dado 2 — cabecera literal de `systems.csv` del emisor (10 columnas):**
`Country Code,Name,Location,System ID,URL,Auto-Discovery URL,Supported Versions,Authentication Info URL,Authentication Type,Authentication Parameter Name`
con filas `AE,Careem BIKE,Dubai,careem_bike,…` y `AE,Dott Abu Dhabi,Abu Dhabi,dott-abu-dhabi,…`.
**1.290 líneas en el emisor / 1.288 en la copia vendorizada del consumidor.**

**Dado 3 — el `HEAD` de cada repositorio al sellar:** emisor `317e57f633760a` (2026-12-11, *«Add 1 feed from
Flamingo in Sydney, AU (#975)»*); consumidor `0856f72a5942` (2026-11-30, *«Update bundled systems.csv from
upstream NABSA/gbfs (#33)»*).

**Dado 4 — `MobilityData/gbfs` resuelve `HEAD` a `refs/heads/master`**, no `main`.

**Dado 5 — MUERTOS al sellar** (`git ls-remote`, única prueba de existencia aceptable, obligación 17):
`ubahnverleih/GBFS`, `interline-io/transitland-atlas`, `fitnr/gbfs`, `sfyc23/gbfs` — **0 refs los cuatro.**

---

## Predicciones

**`69-P1` — EL EMISOR PUBLICA LAS DOS CLAVES AL NIVEL DE ESTACIÓN, Y LO DOCUMENTA.**
`gbfs.md` define `station_id` **y** `name`, y **además** dice con palabras que `station_id` debe ser estable
entre actualizaciones. **Se refuta si** `gbfs.md` no contiene ninguna afirmación de estabilidad sobre
`station_id`. ⚠️ **Rama (d) de la nominación:** si el emisor no publica clave sustituta al nivel de estación,
**no hay elección que medir** y se dice, no se fuerza.

**`69-P2` — LA VARIABLE INDEPENDIENTE VARÍA EN LA POBLACIÓN (obligación 4, medir ANTES del contraste).**
De los consumidores que lleguen al censo, **≥2 indexan por `station_id` y ≥1 por el campo legible**.
🔴 **Se refuta si todos resultan del mismo tipo** — y entonces **es la obligación 4 otra vez** (rama (e)):
**se cambia de población antes de montar el contraste, no después**, y el contraste H1/H2/H3 NO se publica
como resuelto.

**`69-P3` — H3 GANA EN ESTE PLANO.** Porque el emisor documenta la estabilidad (`69-P1`), **la mayoría de los
consumidores clasificables indexan por la clave sustituta `station_id`** (**≥60 %**). **Se refuta si** <60 %.

**`69-P4` — H2 SE SEPARA DE H3 SÓLO EN LOS QUE CRUZAN.** Todo consumidor que **cruce con dato de terceros**
(OSM, portal municipal, otro feed) usará el campo **legible** en el punto del cruce, **aunque indexe por
`station_id` internamente**. **Se refuta si** aparece un consumidor que cruza con terceros por `station_id`.
⚠️ **Celda nombrada por adelantado que puede quedar vacía: «ningún consumidor cruza con terceros».**

**`69-P5` — AL NIVEL DE SISTEMA LA CLAVE «ID» NO ES SUSTITUTA, ES LEGIBLE (y eso invierte la pregunta).**
`System ID` trae valores como `careem_bike` y `dott-abu-dhabi`: **es un slug derivado del nombre**, luego al
nivel de sistema **el emisor NO ofrece clave sustituta ninguna** y la rama (d) se dispara **en un nivel y no
en el otro, dentro del mismo emisor**. **Se refuta si** `System ID` resulta ser opaco/numérico en la mayoría
de las 1.289 filas. 🥇 **Si se cumple, el emisor es su propio control: dos niveles, dos diseños de clave.**

**`69-P6` — LA COPIA VENDORIZADA ESTÁ MÁS VIEJA POR CONTENIDO QUE POR COMMIT (obligación 3).**
Los 267 B y las 2 filas de diferencia **no** se explican por el commit del 2026-11-30: **la antigüedad medida
por CONTENIDO será mayor que la que sugiere la fecha del commit**. **Se refuta si** el contenido vendorizado
coincide con algún estado del emisor del 2026-11-30 o posterior. ⚠️ **Rama indecidible: si el emisor reescribió
filas sin cambiar su número, el delta de filas no data nada y hay que datar por fila concreta.**

**`69-P7` — EL EMISOR DESMIENTE «LATAM = 0» DESDE SUS PROPIOS BYTES, Y ES UN CONTROL INTRA-FUENTE.**
`systems.csv` trae `Country Code` para las 1.289 filas: **LATAM (BR, MX, CO, CL, AR, PE, UY) aparecerá con
≥10 sistemas**, mientras la pasada 68 midió **LATAM = 0 en cuatro tokens de GitHub**. 🥇 **Si se cumple, el
cero de la 68 era un cero DEL CANAL (búsqueda de código en inglés), no del MUNDO** — y el control está dentro
de un solo fichero, no entre regiones. **Se refuta si** LATAM <10 filas.

**`69-P8` — EL HUECO DE CUATRO PASADAS CIERRA EN DELGADO.** `gbfs python` (134) y `citibike api` (77):
**la mayoría de la cabeza no serán consumidores de identidad de estación** sino clientes de demostración,
cuadernos y proyectos de curso. **Se refuta si** ≥5 repositorios con ≥50★ resultan consumidores reales que
persisten estaciones.

**`69-P9` — LONGITUDES COMO INSTANCIA, NUNCA COMO CONSTANTE (obligación 15, séptima vez).**
`LICENSE.txt` = **1.068 B** es una **MIT nueva** para la flota (que ya tiene 1.056 · 1.061 · 1.065 · 1.067 ·
1.069 · 1.071 · 1.073 · 1.074 · 1.078 · 1.118). **Se predice que el blob es MIT íntegra** y **se prohíbe por
adelantado** promover 1.068 ni 19.467 a constante. **Se refuta si** el blob no es MIT.

### ⚠️ Ramas INDECIDIBLES pre-declaradas (heredadas de la nominación, más una propia)

- **(a)** consumidor que **no guarda clave ninguna** (sirve el fichero tal cual) **se excluye** del contraste y
  **no se cuenta como apoyo de nada**.
- **(b)** consumidor cuya clave es un **tercer campo** se clasifica **aparte**, no se fuerza a H1/H2/H3.
- **(c)** la elección se lee del **código o del esquema de salida**, **nunca** del README.
- **(d)** **emisor que no publica clave sustituta** ⇒ no hay elección que medir, y se dice.
- **(e)** **todos los consumidores del mismo tipo** ⇒ obligación 4, cambiar de población ANTES.
- **(f) PROPIA, rama INCONTESTABLE de altitud** (obligación heredada de la flota): **si el censo de
  consumidores legibles por árbol queda en ≤2 repositorios, toda comparación de «altitud» entre niveles de
  clave es INCONTESTABLE y no se publica verdicto** — se publica el censo crudo y el hueco.

### 🔒 Cláusula de puerta

La puerta de esta pasada va **como código** (`compose/pasada69_puerta.py`, obligación 7), con **controles
positivos y negativos asertados ANTES del escaneo del corpus** (obligación 10: toda sonda que hashea **falla
ruidosamente** si la entrada no existe; `e3b0c44298fc1c149afbf4c8` es el hash del vacío y **parece un dato**).
Los **controles positivos son los 8 blobs de la tabla DADOS**, bytes de terceros tomados **antes de sellar**
(obligación 6).

### 🧮 Auditoría interna del sobre (obligación 1 — contradicción **E** implicación)

- **Contradicción:** `69-P1` (emisor documenta la clave sustituta) y `69-P5` (al nivel de sistema no hay clave
  sustituta) **no se contradicen**: hablan de **niveles distintos** del mismo emisor, y esa es justamente la
  afirmación. `69-P3` (H3 gana) y `69-P4` (H2 se separa en los que cruzan) **tampoco**: `69-P4` restringe el
  ÁMBITO de `69-P3` al punto del cruce, no su dirección. **0 parejas incompatibles.**
- **Implicación:** `69-P3` **presupone** `69-P1` y `69-P2`. Se declara por adelantado: **si `69-P1` se refuta,
  `69-P3` no se evalúa** (no hay documentación cuyo efecto medir); **si `69-P2` se refuta, `69-P3` no se
  evalúa** (no hay variación). Ninguna de las dos cuenta como acierto por defecto.
- **Predicción vacía retirada antes de sellar:** se redactó y se eliminó *«el emisor tendrá más de 1.000
  sistemas»* — ya está en los DADOS (1.290 líneas), **no es una predicción, es una lectura**.
- **Carga:** 9 predicciones, **6 refutables por bytes del propio plano** (`P1 P5 P6 P7 P9` y la parte medible
  de `P2`), 2 por censo (`P3 P8`), 1 condicional (`P4`).
