## 2026-12-30 — pasada 126: 🥇🥇🥇 **Una tasa de fallo del 91,7 %, luego del 100 %, y la verdad era 1 de 6: los tres números salen del mismo corpus y de instrumentos que corrieron sin error**

> **Serie de ruido #66.** Nominación 1 de la 125, **ejecutada y REFUTADA**; nominación 2,
> **ejecutada, y su propia regla resultó fabricar una concesión**.
> Instrumentos: `compose/pasada126_transcripciones.py`, `compose/pasada126_mismo_objeto.py`,
> `compose/pasada126_cuerpos.sh`, `compose/pasada126_caja.sh`.
> **Cero repositorios nuevos**: las cuatro consultas globales devolvieron 10 slugs y los 10 ya
> estaban publicados aquí.

### 🥇🥇🥇 El mismo test, tres unidades de comparación, tres verdades incompatibles

| Unidad | Desajustes | Diagnóstico |
|---|---|---|
| reclamo × **cada** fichero citado en el bloque | **11 de 12** (91,7 %) | 🔴 producto cartesiano: «30 slugs» acusa a los 3 ficheros del bloque y 2 acusaciones son inventadas |
| reclamo con **vinculación inequívoca** | **6 de 6** (100 %) | 🔴 la regla **excluyó el único `COINCIDE` del corpus** y devolvió un 100 % limpio |
| **lectura a mano de los 6** | ✅ **1** | 5 no afirmaban transcribir nada: citaban el instrumento que hizo el barrido |

🔑 **El 100 % era más convincente que el 91,7 %, y estaba más lejos de la verdad.** Un filtro más
estricto produjo un número más limpio y más falso, porque **lo que quitó fue justamente la
evidencia en contra.** ⇒ `Patrón 244`.

**Los cinco falsos positivos, con fichero y línea:** `pasada97_insercion_trending.py:75` ·
`pasada98_insercion_trending.py:74` · `pasada119_insercion_trending.py:13` ·
`pasada111_agujas14.py:1` · `pasada106_obligacion130.py:40` — **y este último contradice la
acusación DOS LÍNEAS MÁS ABAJO en su propio comentario**, donde `106-D1` ya dejó escrito que el
artefacto citado *«guarda CIFRAS, no items»*.

### Frescura del estrato insignia, re-medida hoy

| Repo | ★ | `pushed_at` | Licencia REAL (fichero) | Licencia que da la API |
|------|---|-------------|-------------------------|------------------------|
| [odoo/odoo](https://github.com/odoo/odoo) | 56.758 | **2026-12-30** (hoy) | **LGPL-3.0** | 🔴 `NOASSERTION` |
| [liketrek/TREK](https://github.com/liketrek/TREK) | 16.677 | 2026-12-29 | **AGPL-3.0** | ✅ `AGPL-3.0` |
| [GIScience/openrouteservice](https://github.com/GIScience/openrouteservice) | 2.020 | 2026-12-28 | **LGPL-3.0** | 🔴 `GPL-3.0` |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | 535 | 2026-12-27 | **Apache-2.0** | ✅ `Apache-2.0` |
| [TaskarCenterAtUW/workspaces-backend](https://github.com/TaskarCenterAtUW/workspaces-backend) | 4 | 2026-12-28 | **MIT** (`LICENSE.template`) | ✅ `MIT` |

**Cuatro de cinco tocadas en los últimos tres días** — el estrato está vivo. **Y la API acierta 3
de 5: falla en Odoo (`NOASSERTION` sobre una LGPL clara) y en openrouteservice (`GPL-3.0` donde se
concede `LGPL-3.0`).** 🔑 **En la fila de `workspaces-backend` la API ACIERTA donde el clasificador
de esta KB falló** (`125-D1`): leyó el `LICENSE.template` que mi regla de grafía descartó.

---
