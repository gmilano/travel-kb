
## Pasada 137 (2026-12-30) — la fila fundacional cuya licencia esta KB nunca leyó, y las ramas que no eran la rama

### 🔴 `komoot/photon` — una fila FUNDACIONAL apoyada en una mención de README

La fila de la línea 29 de este fichero publica `komoot/photon` como **`Apache-2.0`**, y
`compose/patterns.md:302` la reutiliza en la receta de «resolución de lugares desde texto libre».
**`137-P1` midió que el único cuerpo de `photon` en este corpus es su `README.md`**, y que la
familia se obtiene porque el README la **menciona**: no hay `LICENSE` de `photon` guardado, leído
ni citado en ninguna pasada.

**No se corrige la fila, porque no hay evidencia de que esté mal** — `photon` es casi con certeza
Apache-2.0. **Se corrige la EVIDENCIA declarada**, que es lo que esta KB promete en su cabecera
(*«licencia leyendo el archivo de licencia, no el badge de GitHub»*):

| repo | licencia publicada | canal real de la evidencia | qué falta |
|------|--------------------|----------------------------|-----------|
| [`komoot/photon`](https://github.com/komoot/photon) | `Apache-2.0` | **mención en `README.md`** | leer `LICENSE` de la rama por defecto (`master`, confirmada por `--symref`) |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | `AGPL-3.0` + `CC0-1.0` | **mención en `README.md`** (dos cuerpos, `main` y `master`) | 🔴 la rama real es **`main`**; el cuerpo `__master__` es un **fantasma** |

### Las ramas: `main` y `master` cubren 191 de 216, no los 221

`137-P4` resolvió **216 de 221** slugs con `git ls-remote --symref`. **25 repositorios (11,6 %)
tienen por defecto algo que no es `main` ni `master`** — y entre ellos hay piezas fundacionales:

| repo fundacional | rama bajo la que se archivó | rama por defecto REAL | consecuencia |
|------------------|-----------------------------|-----------------------|--------------|
| [`OpenTripPlanner/OpenTripPlanner`](https://github.com/OpenTripPlanner/OpenTripPlanner) | `master` | **`dev-2.x`** | el `LICENSE` leído no es el de la rama que el proyecto declara |
| [`medusajs/medusa`](https://github.com/medusajs/medusa) | `master` | **`develop`** | ídem, sobre una pieza que esta KB propone para comercio |
| [`odoo/odoo`](https://github.com/odoo/odoo) | `master` | **`20.0`** | Odoo versiona por rama: `master` es desarrollo, no la serie publicada |
| [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) | `master` | **`dev`** | 3 cuerpos (`COPYING`, `LICENSE`, `README.md`) |
| [`novuhq/novu`](https://github.com/novuhq/novu) | `main` | **`next`** | `LICENSE` + `README.md` |
| [`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) | `main` | **`develop`** | `LICENSE` |

🔑 **La regla de método:** el alias de `raw` devuelve **200 igualmente** para una rama que no existe
(medido en la 135 y re-medido en la 136), así que **el canal no avisa nunca**. La rama por defecto
se pregunta con `git ls-remote --symref`, que **sí funciona desde este entorno** y costó una sonda
por repositorio.

### 🔧 Dos convenciones de nombre conviven en este corpus

**9 de los 405 cuerpos** no parten en `owner_repo__rama__FICHERO`: llevan la convención **antigua**
`owner_repo_FICHERO` (`odoo_odoo_COPYRIGHT`, `Qloapps_QloApps_LICENSE.md`,
`GIScience_openrouteservice_NOTICE.md`, `opentripplanner_OpenTripPlanner_LICENSE`,
`OneBusAway_onebusaway-application-modules_LICENSE.txt`, `ZUGFeRD_mustangproject_NOTICE`,
`TaskarCenterAtUW_workspaces-backend_LICENSE.template`, `TelivityAI_haip_THIRD_PARTY_LICENSES`,
`liketrek_TREK_NOTICE.md`). Se resuelven por **prefijo conocido más largo**, no partiendo por el
primer `_`: **ni el owner ni el repo tienen prohibido llevar `_`**
(`Matdata-eu_slides-telematics-xsd-source-issues`), y partir por el primero habría **inventado
slugs**. Los 9 quedan atribuidos; **0 cuerpos sin repo**.
