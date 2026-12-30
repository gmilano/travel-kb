## 2026-12-30 — pasada 137: 🥇🥇 **La rama por defecto de 16 repositorios de esta KB es `develop`, `dev-2.x` o `next`, y la licencia que el estudio usaría se leyó de `main` o de `master`, que no es donde el proyecto vive**

> **Serie de ruido #77** (publicación canónica en `agents/trending.md`).

`137-P4` resolvió **216 de 221 slugs** con `git ls-remote --symref` (**0 sin resolver** de los 216;
5 no tienen slug recuperable y se declaran, no se adivinan). **Predicción sellada: 30 cuerpos mal
archivados. Medido: 65. Bar [15, 60] ⇒ REFUTADA por 5.**

**El reparto real de ramas por defecto sobre los 216:** `main` **133** · `master` **58** ·
`develop` **11** · `19.0` 2 · `dev-2.x` 2 · `dev` 2 · `design-consid-multiversion` 2 ·
`python-port` 1 · `v2.4` 1 · `developMain` 1 · `next` 1 · `20.0` 1 · `beta` 1.
🔑 **`main`+`master` sólo cubren 191 de 216: 25 repositorios (11,6 %) tienen por defecto otra cosa**,
y esta KB ha estado archivando sus cuerpos bajo los dos nombres que conoce.

### Los 65, partidos en dos clases que NO tienen la misma consecuencia

| clase | n | qué significa | qué hacer |
|-------|---|---------------|-----------|
| **A — duplicado fantasma** | **34** | existe el hermano del MISMO fichero bajo la rama real. Es el fantasma del alias de `raw` que la 135 midió, ahora **con su rama real nombrada una a una** | borrar el fantasma; **no se pierde contenido** |
| **B — única copia, MAL NOMBRADA** | **31** | **no hay hermano**: el cuerpo es real, lo sirvió el alias, y lleva impresa una rama que **no lo sirve** | **renombrar**; tampoco se pierde contenido |

🔴 **La clase B es la que importa, porque en 16 de sus 31 la rama real no es `main` ni `master`:**

| repo | archivada | rama REAL | cuerpos afectados |
|------|-----------|-----------|-------------------|
| [`medusajs/medusa`](https://github.com/medusajs/medusa) | `master` | **`develop`** | `LICENSE`, `README.md` |
| [`openimis/openimis-be_py`](https://github.com/openimis/openimis-be_py) | `main` | **`develop`** | `LICENSE.md`, `README.md` |
| [`openimis/openimis-fe_js`](https://github.com/openimis/openimis-fe_js) | `main` | **`develop`** | `LICENSE.md`, `README.md` |
| [`openimis/openimis-dist_dkr`](https://github.com/openimis/openimis-dist_dkr) | `main` | **`develop`** | `LICENSE.md`, `README.md` |
| [`ushahidi/platform`](https://github.com/ushahidi/platform) | `main` | **`develop`** | `LICENSE.md`, `README.md` |
| [`openscope/openscope`](https://github.com/openscope/openscope) | `master` | **`develop`** | `LICENSE.md`, `README.md` |
| [`NOAA-EMC/NCEPLIBS-bufr`](https://github.com/NOAA-EMC/NCEPLIBS-bufr) | `master` | **`develop`** | `LICENSE.md`, `README.md` |
| [`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) | `main` | **`develop`** | `LICENSE` |
| [`bis-med-it/pysdmx`](https://github.com/bis-med-it/pysdmx) | `main` | **`develop`** | `LICENSE` |
| [`OpenTripPlanner/OpenTripPlanner`](https://github.com/OpenTripPlanner/OpenTripPlanner) | `master` | **`dev-2.x`** | `LICENSE`, `README.md` |
| [`novuhq/novu`](https://github.com/novuhq/novu) | `main` | **`next`** | `LICENSE`, `README.md` |
| [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) | `master` | **`dev`** | `COPYING`, `LICENSE`, `README.md` |
| [`odoo/odoo`](https://github.com/odoo/odoo) | `master` | **`20.0`** | `README.md` |
| [`oijauregui/ehdsimaging-r4`](https://github.com/oijauregui/ehdsimaging-r4) | `master` | **`design-consid-multiversion`** | `LICENSE` |
| [`oijauregui/ehdsimaging-r5`](https://github.com/oijauregui/ehdsimaging-r5) | `master` | **`design-consid-multiversion`** | `LICENSE` |
| [`egite/E-s-VRS-Database-Updater`](https://github.com/egite/E-s-VRS-Database-Updater) | `master` | **`python-port`** | `LICENSE.txt` |
| [`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr) | `main` | **`v2.4`** | `README.md` |

🔑 **Lo que esto cambia para un estudio:** la licencia de `medusajs/medusa`, de los tres `openimis`,
de `ushahidi/platform` y de `wiedehopf/readsb` se leyó de una rama **que no es la por defecto del
proyecto**. El alias de `raw` devuelve 200 igualmente —la 136 ya midió que **un 200 no prueba que la
rama exista**—, así que **nada en el canal avisa del desfase**. Para una pieza que se va a
facturar, la concesión hay que leerla de la rama que el proyecto declara, y `--symref` es lo que lo
dice. ⇒ `Patrón 281`.

### Y un hallazgo de higiene que ninguna cota pedía

🔴 **`OpenTripPlanner/OpenTripPlanner` y `opentripplanner/OpenTripPlanner` son EL MISMO repositorio
bajo dos prefijos.** Los owners de GitHub **no distinguen mayúsculas**, así que el corpus tiene este
repositorio contado dos veces y las dos entradas resuelven a `dev-2.x`. **Los 221 prefijos son 220
repositorios distintos.** Es la familia de `89-D4` de `retail` (un recuento de contenido duplicado
leído como doble conteo): aquí el doble conteo **sí** es real, y se encontró comparando
`slug.lower()`, no leyendo filas.

---
