
---

## Pasada 127 (2026-12-30) — una base recomendada por esta KB publica su CÓDIGO y sus DATOS bajo licencias distintas, y sólo una está en las tablas

### 🥇🥇🥇 `jpatokal/openflights`: AGPL-3.0 el código, **ODbL los datos**

Esta KB publica [`jpatokal/openflights`](https://github.com/jpatokal/openflights) con licencia
**AGPL-3.0**, leída de su `LICENSE`. Es correcta — **y es la mitad del fichero de la verdad.**

El repositorio publica además **`data/LICENSE`, de 25.313 B: la ODbL íntegra**, que gobierna la
base de datos de aeropuertos, aerolíneas y rutas — **que es exactamente lo que un estudio viene a
buscar aquí.** Son **dos concesiones distintas sobre dos objetos distintos en el mismo repo**, y
la celda de licencia de esta KB recoge una.

🔴 **Consecuencia operativa, no teórica:** la ODbL **§4.2 «Notices»** y **§4.3** obligan a
*«Keep intact any copyright or Database Right notices»* y, si la estructura del fichero no lo
permite, *«You must include the notices»* en la obra derivada. **Un itinerario generado a partir
de estos datos y servido a un cliente es una *Produced Work*, y §4.3 le aplica.** Nada de esto se
deduce del `AGPL-3.0` que la tabla publica.

### 🔴 `127-D7` — el barrido dijo 0 y la verdad era 1, porque la ODbL no usa la palabra «atribución»

El barrido de `127-P3` buscaba el deber con patrones tipo *«must attribute»*, *«attribution is
required»*, *«© OpenStreetMap contributors»*. **La ODbL no dice ninguna de esas cosas**: articula
el deber como *«notices»*. Resultado: **`data/LICENSE` de `openflights`, 25 KB de ODbL pura,
puntuó como SIN OBLIGACIÓN.** Corregido el patrón, el barrido pasa de **0 a 1**.
🔑 **Un barrido de obligaciones que busca la palabra en vez del articulado mide el vocabulario del
que lo escribió, no el corpus.**

### Barrido de atribución de datos — 14 slugs, el resultado completo

| Slug | Fichero de datos | Señal | ¿Obliga? |
|---|---|---|---|
| [`liketrek/TREK`](https://github.com/liketrek/TREK) | `NOTICE.md` (6.876 B) | OpenStreetMap · geoBoundaries · CC | ✅ **sí** |
| [`jpatokal/openflights`](https://github.com/jpatokal/openflights) | `data/LICENSE` (25.313 B) | ODbL / OpenStreetMap | ✅ **sí** (§4.2–4.3) |
| `headwaymaps/headway` · `hove-io/navitia` · `GIScience/openrouteservice` · `opentripplanner/OpenTripPlanner` · `Project-OSRM/osrm-backend` · `komoot/photon` · `valhalla/valhalla` · `motis-project/motis` · `OneBusAway/...` · `enroute-mobi/ara` · `TelivityAI/haip` · `embabel/tripper` | — | — | sin señal |

🔴 **`127-D6`: la primera versión imprimía «sin fichero de datos» para esas doce filas, y eso era
FALSO.** `GIScience/openrouteservice` **tiene** un `NOTICE.md` — está guardado en
`compose/pasada126_cuerpos/` desde la pasada anterior, en este mismo repositorio. Lo que el
barrido medía era *«sin SEÑAL de datos»*. **Ausencia de señal impresa como ausencia de fichero**
— la misma clase que esta KB lleva registrando desde que un sondeo de 4 grafías se tomó por
prueba de que no había licencia.

**Lectura honesta del barrido:** las bases de ruteo puras (`valhalla`, `photon`, `osrm`, `motis`,
`navitia`) **no empaquetan datos**: los consumes tú, y la obligación ODbL de OpenStreetMap te la
trae **el extracto que descargues**, no el repo. **Por eso el barrido sale casi vacío y eso NO es
una buena noticia: significa que la obligación no está en ningún fichero que esta KB pueda
leer.** ⇒ `Receta P127-1`.

### 🔧 `Patrón 234` (divergencia por rama) — BARRIDO POR FIN, y retirado

Nominación 3 de la 124, 4 de la 125 y 4 de la 126: **no intentada tres pasadas seguidas.** Hecho:
**35 filas publicadas** (las 29 del TSV de cardinalidad + 6 de este fichero), **0 errores de red**.

| Unidad de comparación | Filas que divergen | Qué eran |
|---|---|---|
| **línea de título** (2 primeras líneas no vacías) | **2 de 35** | `AxelUser/carry-fit`: *«Aleksey»* vs *«Alexey» Maltsev* · `motis-project/motis`: *«Copyright (c) **2024**»* vs *«**2020**»* |
| **familia de licencia** | ✅ **0 de 35** | — |

🔑 **Las dos divergencias están en la línea de COPYRIGHT: una grafía de un nombre propio y un
año.** MIT en las dos, en todas las ramas, mismos bytes. **`Patrón 234`, que tres pasadas
aplazaron como riesgo serio, no tiene en este corpus ni una sola consecuencia de licencia.**
⇒ **se retira; no se re-nomina sin un caso con cambio de FAMILIA.**

🔴 **`127-D5`: la unidad «línea de título» incluía la línea de copyright**, así que editar un
nombre registraba como divergencia de licencia. **2 por título, 0 por familia — `Patrón 244` otra
vez, tercera vez en esta pasada.**

🔴 **`127-D4`, defecto del SOBRE, no del instrumento:** el bar sellado dice *«barriendo **≥ 30**
filas»* y el TSV que el propio bar nombra tiene **29** — **un bar cuya precondición excede al
corpus que cita, sellado sobre un fichero que yo ya había leído.** Se cumplió ampliando el corpus
a 35, que es trabajo, no argumento; pero el sobre estaba mal escrito.

> **Serie de ruido #67** — ver `agents/trending.md`.
