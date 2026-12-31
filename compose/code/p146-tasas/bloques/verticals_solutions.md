
## Pasada 146 (2026-12-31) — `camunda/camunda` no es Apache-2.0: su núcleo lleva `Camunda License 1.0`, y esta KB lo proponía como motor BPMN del flujo de adjudicación

> **Censo de ruido #86** (publicación canónica en `agents/top.md`).

La celda de esta KB decía: *«`spdx = null`, **no leída** … Licencia sin determinar: no usar hasta
leerla»*. **Leída.** `main`, **20 grafías de raíz: 0**. El README sí declara, y lo que declara es:

> **`Camunda License Version 1.0`** (`/licenses/CAMUNDA-LICENSE-1.0.txt`) *«except for the parts listed
> below, which are made available under the Apache License, Version 2.0»* … *«See individual source files
> for details.»*

🔴 **`Camunda License 1.0` es fuente disponible, NO open source**, y la frontera **no está en el
repositorio: está en el fichero**. ⇒ **el veredicto de la celda —*«no usar hasta leerla»*— era el
correcto, y ahora que está leída sigue siendo «no usar» para el núcleo.** Es exactamente la frontera que
`retail 89` midió en `open-mercato/open-mercato` (núcleo MIT + cuatro paquetes `Enterprise Module
License`) y que la 145 volvió a ver en `n8n-io/n8n` (`Sustainable Use License`): **tres plataformas
verticales, tres licencias de fuente disponible, y las tres llegaron a esta KB con la insignia de
permisiva o con `NOASSERTION`.**

### Las nueve verticales de la clase `SIN MEDIR`, con su veredicto de tomabilidad

| Plataforma | Repo | Rama | Licencia (BYTES o canal) | ¿Tomable por un estudio? |
|---|---|---|---|---|
| Camunda | [`camunda/camunda`](https://github.com/camunda/camunda) | `main` | 🔴 **`Camunda License 1.0`** + partes Apache-2.0 (README → `licenses/`) | 🔴 **NO el núcleo.** Frontera **por fichero** |
| KDE Itinerary | [`KDE/itinerary`](https://github.com/KDE/itinerary) | `master` | ✅ **Apache-2.0 + CC0-1.0 + BSD-3-Clause** vía **REUSE** (`LICENSES/`) | ✅ **Sí**, leyendo la cabecera SPDX del fichero que se toque |
| phpVMS | [`nabeelio/phpvms`](https://github.com/nabeelio/phpvms) | `main` | ✅ **BSD-3-Clause**, 1.508 B | ✅ **Sí**, con atribución y cláusula de no-endoso |
| openScope | [`openscope/openscope`](https://github.com/openscope/openscope) | 🔴 **`develop`** | ✅ **MIT**, `LICENSE.md`, 1.184 B | ✅ **Sí** |
| Krayin CRM | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | 🔴 **`2.2`** | ✅ **MIT**, 1.078 B | ✅ **Sí** — **la rama por defecto es una VERSIÓN, no una rama de línea** |
| Apache OFBiz | [`apache/ofbiz`](https://github.com/apache/ofbiz) | 🔴 **`trunk`** | ✅ **Apache-2.0**, 13.759 B (+ `NOTICE` 166 B, que **no** es concesión) | ✅ **Sí** |
| Navitia | [`hove-io/navitia`](https://github.com/hove-io/navitia) | 🔴 **`dev`** | ⚠️ **AGPL-3.0**, `COPYING`, 34.520 B | ⚠️ **Con obligación de red**: AGPL alcanza al SaaS |
| cron-alloggiati-web | [`darkrei08/cron-alloggiati-web`](https://github.com/darkrei08/cron-alloggiati-web) | 🔴 **`dev`** | ⚠️ **AGPL-3.0**, 34.523 B | ⚠️ **Obligación de red.** Automatiza el padrón **Alloggiati** italiano |
| DatiAlloggiatiWeb | [`lob3l/DatiAlloggiatiWeb`](https://github.com/lob3l/DatiAlloggiatiWeb) | `main` | 🔴 **NADA**: 20 grafías, `LICENSES/`, README — nada | 🔴 **NO.** Sin concesión no hay permiso |

🔑 **Los dos repositorios de `Alloggiati` —el padrón de huéspedes obligatorio de la policía italiana— son
el mismo problema de negocio y licencias opuestas: uno AGPL-3.0 y el otro SIN NINGUNA.** Para un
compromiso EMEA que tenga que declarar huéspedes en Italia, **sólo uno de los dos es un punto de partida
legal**, y hasta esta pasada esta KB no podía decir cuál.
