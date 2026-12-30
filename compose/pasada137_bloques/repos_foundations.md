
## Pasada 137 (2026-12-30) — 🥇🥇 **25 de 221 repositorios de este corpus tienen por defecto una rama que NO es `main` ni `master`, y entre ellos están Odoo, OpenTripPlanner, Medusa y QloApps**

> **Serie de ruido #77** (publicación canónica en `agents/trending.md`).
> `137-P4` **ACIERTO al 100 %**: la 136 resolvió **70 de 221** con una sonda; esta pasada resolvió
> **221 de 221**, con **0 desaparecidos** y **0 fallos de transporte**.

### 1. El reparto completo de ramas por defecto, resuelto con UNA sonda por repositorio

`git ls-remote --symref https://github.com/<slug>.git HEAD` devuelve `ref: refs/heads/<rama>` en
una petición. Sobre los **221** slugs del corpus:

| rama por defecto | repositorios |
|---|---|
| `main` | 137 |
| `master` | 59 |
| `develop` | 11 |
| `19.0` | 2 · `dev-2.x` 2 · `dev` 2 · `design-consid-multiversion` 2 |
| `20.0` · `v2.4` · `next` · `beta` · `developMain` · `python-port` | 1 cada una |

🔴 **25 de 221 (11,3 %) no son `main` ni `master`.** Toda sonda de esta KB que probara «main y
después master» los daba por inalcanzables o leía el fichero equivocado. Los que importan para
estas tablas:

| repositorio de esta KB | rama por defecto REAL | consecuencia |
|---|---|---|
| [odoo/odoo](https://github.com/odoo/odoo) | **`20.0`** | el `LICENSE` que esta KB cita (LGPL-3.0) es el de **la versión 20.0**, no el de un tronco perenne. La fila es correcta y ahora está fechada por rama |
| [opentripplanner/OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) | **`dev-2.x`** | LGPL leída por CABECERA en `dev-2.x`; `master` no es donde vive el proyecto |
| [medusajs/medusa](https://github.com/medusajs/medusa) | **`develop`** | — |
| [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | **`develop`** | la vertical insignia; `LICENSE.md` OSL-3.0 de 10365B se lee ahí |
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | **`develop`** | Apache-2.0 en `license.txt` (minúscula), 11358B, confirmado |
| [hove-io/navitia](https://github.com/hove-io/navitia) | **`dev`** | — |
| [wiedehopf/readsb](https://github.com/wiedehopf/readsb) | **`dev`** | — |
| [novuhq/novu](https://github.com/novuhq/novu) | **`next`** | — |
| [etalab/transport-profil-netex-fr](https://github.com/etalab/transport-profil-netex-fr) | **`v2.4`** | confirma la medida de la 136: ni `main` ni `master` existen |
| [openscope/openscope](https://github.com/openscope/openscope) · [usdot-jpo-ode/wzdx](https://github.com/usdot-jpo-ode/wzdx) · [ushahidi/platform](https://github.com/ushahidi/platform) · [bis-med-it/pysdmx](https://github.com/bis-med-it/pysdmx) · [NOAA-EMC/NCEPLIBS-bufr](https://github.com/NOAA-EMC/NCEPLIBS-bufr) · los tres `openimis/*` | **`develop`** | — |
| [OCA/l10n-brazil](https://github.com/OCA/l10n-brazil) · [OCA/l10n-mexico](https://github.com/OCA/l10n-mexico) | **`19.0`** | los módulos LATAM de Odoo van por versión, no por tronco |
| [sozialhelden/wheelmap-frontend](https://github.com/sozialhelden/wheelmap-frontend) | **`beta`** | — |

### 2. **69 cuerpos del corpus están archivados bajo una rama que no es la de su repositorio**

`137-P4` los nombra uno a uno en `compose/pasada137_symref.json`. No es un error de contenido
—`raw.githubusercontent.com` sirve la rama por defecto como alias, así que los bytes son los
buenos— sino de **etiqueta**: el nombre de fichero afirma una rama que no es la del repositorio.
Los casos con fila publicada: `odoo/odoo` (`master` → `20.0`), `opentripplanner/OpenTripPlanner`
(`master` → `dev-2.x`, en **tres** cuerpos y bajo **dos** cajas de `owner`), `medusajs/medusa`,
`novuhq/novu`, `openscope/openscope`, `wiedehopf/readsb`, `GIScience/openrouteservice`,
`headwaymaps/headway`, `public-transport/transitous`, `noi-techpark/transmodel-api`.

### 3. 🔴 El mismo repositorio de GitHub guardado DOS VECES con distinta caja de `owner`

De los 221 slugs, **220 son distintos ignorando mayúsculas**. El par:

```
OpenTripPlanner/OpenTripPlanner   ->  dev-2.x
opentripplanner/OpenTripPlanner   ->  dev-2.x
```

**Son el mismo repositorio.** GitHub no distingue la caja del `owner`; este corpus sí. La misma
firma apareció al verificar `OAI/sig-travel`: consultado como `oai/sig-travel`, el índice devuelve
`full_name: OAI/sig-travel`. ⇒ **la caja del slug no es dato, es ruido de captura**, y cualquier
recuento por slug la debe normalizar.

### 4. Bases re-verificadas sobre su rama por defecto REAL — ninguna cambió de licencia

| base | rama | fichero leído | familia | vía |
|---|---|---|---|---|
| [graphhopper/graphhopper](https://github.com/graphhopper/graphhopper) | `master` | `LICENSE.txt` 11359B | **Apache-2.0** | CABECERA |
| [valhalla/valhalla](https://github.com/valhalla/valhalla) | `master` | `LICENSE.md` **44B** → `COPYING` 1135B | **MIT** | TÍTULO |
| [motis-project/motis](https://github.com/motis-project/motis) | `master` | `LICENSE` 1070B | **MIT** | TÍTULO |
| [opentripplanner/OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) | `dev-2.x` | `LICENSE` 2195B | **LGPL** | CABECERA |
| [komoot/photon](https://github.com/komoot/photon) | `master` | `LICENSE` 11357B | **Apache-2.0** | CABECERA |

🔑 **`valhalla/valhalla`: el puntero son 44 bytes, no 45**, como venía escrito. Y `LICENSE.md` por
sí solo **no concede** (control negativo de v9): la concesión está en `COPYING`.

### 5. 🔴 El límite de una cota de CERO RED, dicho con su caso

`137-P1` clasificó [komoot/photon](https://github.com/komoot/photon) como **«SÓLO DECLARACIÓN DE
README»**: su familia `Apache-2.0` sale de una **mención** en el README y el corpus no guarda
ningún fichero de concesión suyo. **Verificado contra la fuente en esta misma pasada: `photon` SÍ
tiene un `LICENSE` Apache-2.0 de 11357B en `master`.** ⇒ **«no hay concesión propia EN ESTE
CORPUS» no es «no hay concesión».** La cota medía la membresía del corpus, no el repositorio, y
así queda escrito en su veredicto.

### 6. Bases genéricas verificadas que el vertical de viaje puede usar como tronco

No son de viaje; entran porque el vertical **no tiene** ERP/CRM propio permisivo y esta KB lo
viene declarando desde la pasada 125.

| repo | licencia (LEÍDA) | rama por defecto | ★ | por qué importa |
|------|------------------|------------------|---|-----------------|
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (`LICENSE` 11906B, CABECERA) | 🔴 **`trunk`** | — | ERP completo bajo Apache-2.0: contabilidad, pedidos, compras, inventario, CRM. La licencia más permisiva del segmento ERP |
| [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** (`LICENSE` 1078B, TÍTULO) | 🔴 **`2.2`** | 24468 | CRM MIT sobre Laravel. La alternativa permisiva a un CRM de agencia, sin copyleft |
| [hcengineering/platform](https://github.com/hcengineering/platform) (Huly) | 🔴 **EPL-2.0** (`LICENSE` 14197B, TÍTULO) | `develop` | 28417 | **La búsqueda lo daba como «fully open-source under the Apache License 2.0». Leído el fichero: es Eclipse Public License 2.0** — copyleft débil por fichero, no Apache. Se publica la corrección, no la fila |

🔴 **Dos de las tres tienen por defecto una rama que no es `main` ni `master`** (`trunk`, `2.2`).
Una sonda «main y luego master» habría declarado a Apache OFBiz sin licencia.
