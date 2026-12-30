
---

## Pasada 126 (2026-12-30) — 🥇🥇🥇 El mismo repositorio devuelve TRES licencias por TRES canales, y la concesión verdadera es la del medio

> **Serie de ruido #66.** Instrumentos: `compose/pasada126_transcripciones.py`,
> `compose/pasada126_mismo_objeto.py`, `compose/pasada126_cuerpos.sh`,
> `compose/pasada126_caja.sh`. Sobre sellado en `compose/predictions_pasada126.md`,
> **commiteado antes de la primera búsqueda** (`2d0a0e5`).
> **Cero repositorios nuevos publicados esta pasada**, y el porqué está medido abajo.

### 🥇 `GIScience/openrouteservice`: tres canales, tres respuestas, y las dos equivocadas fallan en DIRECCIONES OPUESTAS

| Canal | Qué dice | Dirección del error |
|---|---|---|
| `gh api search/repositories` (hoy, 2.020★, `pushed_at` 2026-12-28) | **`GPL-3.0`** | 🔴 **RESTRICTIVA** — descalifica como GPL una dependencia que SÍ se puede enlazar |
| `NOTICE.md` (1.590 B, HTTP 200, leído esta pasada) | *«The source code of OpenRouteService is licensed under the [Apache license, Version 2.0]»* ⇒ **`Apache-2.0`** | 🔴 **PERMISIVA** — publica como Apache lo que es copyleft débil |
| `LICENSE` + `LICENSE.LESSER` (la concesión real, ya publicada en `repos/foundations.md:742`) | **`LGPL-3.0`** (cabeceras Java: LGPL-2.1-or-later) | ✅ **la buena** |

🔑 **Para un pliego esto es material y es accionable: la respuesta correcta es la INTERMEDIA, y
ninguno de los dos canales automáticos la da.** Un inventario construido sobre la API rechaza
`openrouteservice` por GPL cuando era enlazable; uno construido sobre el `NOTICE` lo integra como
Apache y **sub-cumple** la obligación de publicar fuente modificado de la biblioteca.
**Sólo leer `LICENSE.LESSER` acierta** — que es exactamente lo que `122-D6` dejó escrito en el
módulo y lo que esta pasada vuelve a confirmar por un camino nuevo.

### 🔴 Y el aviso nuevo: un `NOTICE` de Apache es un PUNTERO, no una concesión

`ZUGFeRD/mustangproject` (535★, `pushed_at` 2026-12-27) publica un `NOTICE` de **2.425 B** cuyo
encabezado dice *«Licensed under the Apache License, Version 2.0 (the "License"); you may not use
this file except in compliance with the License»*. **Eso es el boilerplate del apéndice de
Apache-2.0: SEÑALA la licencia, no la contiene.** La concesión vive en `LICENSE`.
⇒ **Una regla que admita «el título nombra una familia ⇒ concede» convierte un puntero en una
concesión.** Medido en `compose/pasada126_cuerpos.tsv`.

### Re-lectura de los 5 ficheros que la 125 rechazó por la grafía de la ruta

| Slug | Ruta | HTTP | Bytes | Familia (título) | ¿Concede de verdad? | ★ hoy |
|---|---|---|---|---|---|---|
| [TaskarCenterAtUW/workspaces-backend](https://github.com/TaskarCenterAtUW/workspaces-backend) | `LICENSE.template` | 200 | 1.074 | **MIT** | ✅ **SÍ — MIT íntegra, titular nombrado** | 4 |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | `NOTICE` | 200 | 2.425 | Apache-2.0 | ❌ **NO — boilerplate puntero** | 535 |
| [GIScience/openrouteservice](https://github.com/GIScience/openrouteservice) | `NOTICE.md` | 200 | 1.590 | *(«Apache license» en minúscula)* | ❌ **NO — y ADEMÁS CONTRADICE la concesión real** | 2.020 |
| [liketrek/TREK](https://github.com/liketrek/TREK) | `NOTICE.md` | 200 | 6.876 | DESCONOCIDA | ❌ NO — atribución de datos de terceros (geoBoundaries) | 16.677 |
| [odoo/odoo](https://github.com/odoo/odoo) | `COPYRIGHT` | 200 | 433 | DESCONOCIDA | ❌ NO — aviso de titularidad | 56.758 |

**1 de 5 era una concesión mal archivada.** Las otras cuatro **no conceden aunque se les lea el
cuerpo entero** — la lección de `retail` pasada 89, confirmada aquí con cuerpos leídos y no inferidos.

### ⬜ Cero agentes nuevos, y qué se buscó exactamente

Las cuatro consultas globales obligatorias (`top open source AI agents travel 2026 github MIT`,
`github trending travel AI 2026`, `open source platform travel ERP CRM MIT Apache`,
`AI travel industry trends 2026`) devolvieron **diez slugs candidatos y los DIEZ ya están en este
corpus**: `yealexchen/flyai`, `virajmishra1/wander-agent`, `alibaba-flyai/flyai-skill`,
`michaelpersonal/trip-optimizer`, `mater1996/travel-planning`, `Danceiny/gotry`,
`Trunks820/Yuntu`, `pydevcasts/travelai`, `apache/ofbiz-framework`, `Qloapps/QloApps`
(verificado con `grep -ril` sobre los `.md`: entre 7 y 12 ficheros cada uno).
🔑 **Cuarta pasada consecutiva con el canal global agotado. No se añade ninguna fila: una fila
repetida con licencia verificada sigue siendo padding.**
