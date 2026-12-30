
## Pasada 131 (2026-12-30) — tres agentes de viaje nuevos con la concesión LEÍDA, y dos que no declaran nada en NINGÚN canal

> **Serie de ruido #71.** Instrumentos: `compose/pasada131_concesiones.py`,
> `compose/pasada131_reI.py`, `compose/pasada131_familia_verbo.py`, `compose/pasada131_unidad.py`.
> Sobre sellado en `bccb572`, **antes de la primera búsqueda**.
> **Rama resuelta con `ls-remote --symref` ANTES de leer el fichero** (`Receta P123-2`), y
> **15 grafías de fichero de concesión probadas por repositorio**, no 4 (`89-D9` de `retail`:
> un barrido corto no es evidencia de ausencia).

### Filas nuevas — concesión leída del FICHERO, no del badge ni del campo `license` de la API

| Agente | Repo | Licencia (LEÍDA) | Fichero servido | Stars | Último push | Qué hace | ¿Base para AI? |
|---|---|---|---|---|---|---|---|
| **govisit-toolkit** | [`inhotel-io/govisit-toolkit`](https://github.com/inhotel-io/govisit-toolkit) | **MIT** · `CONCEDE: true` · 1.070 B | `LICENSE` @`main` | 8 | **2026-12-30** | Toolkit de visita/estancia para hotelería independiente | Sí — MIT íntegro, verbo «Permission is hereby granted» presente |
| **travel-story-dsh** | [`wang-bool/travel-story-dsh`](https://github.com/wang-bool/travel-story-dsh) | **MIT** · `CONCEDE: true` · 1.066 B | `LICENSE` @`main` | 9 | 2026-11-17 | Generación y estructurado de relato de viaje sobre itinerario | Sí — capa de contenido, sin copyleft |
| **hotel-booking-assistant** | [`ran-net/hotel-booking-assistant`](https://github.com/ran-net/hotel-booking-assistant) | **MIT** · `CONCEDE: true` · 1.088 B | **`LICENSE.txt`** @`main` | 2 | 2026-07-19 | Asistente de reserva hotelera sobre LLM | Sí, pero **2★**: pieza de referencia, no de producción |

🔴 **`ran-net/hotel-booking-assistant` NO sirve `LICENSE`: sirve `LICENSE.txt`.** La grafía que
acertó es la tercera de las 15 probadas. **Esta KB ya se quemó con `LICENCE` (británica) y con
`COPYING@master`; la lección se compró y hay que seguir aplicándola aunque cueste 15 peticiones.**

### 🔑 Los dos que no declaran NADA, en NINGÚN canal — y uno tiene 85★

| Repo | Stars | Último push | Fichero de concesión | Badge en README | Campo `license` de la API | Veredicto |
|---|---|---|---|---|---|---|
| [`shouzhuoshouzhuo/FloatTrip`](https://github.com/shouzhuoshouzhuo/FloatTrip) | **85** | 2026-12-16 | **0 de 15 grafías** @`main` | **README servido (200, 10.605 B) y SIN una sola mención de licencia** | `null` | 🔴 **SIN CONCESIÓN. No usable por un estudio.** |
| [`nbellocam/travel-agent`](https://github.com/nbellocam/travel-agent) | 11 | 2026-09-23 | **0 de 15 grafías** @`main` | **README servido (200, 8.170 B) y sin mención** | `null` | 🔴 **SIN CONCESIÓN.** |

🔑 **Esto es una ausencia MEDIDA, no una ausencia supuesta.** `retail` descubrió en su pasada 89 un
**cuarto canal de declaración — el badge del README** — que convertía en «propietario» a un repo sin
fichero. **Aquí se probaron los dos canales y los dos callan**, así que la ausencia es del
repositorio y no del instrumento. 🔴 **`FloatTrip` encabeza una de las búsquedas obligadas con 85★ y
push de este mes: es exactamente el repo que un estudio apurado copiaría.** Sin concesión, el riesgo
no es de licencia incompatible: **es que no hay licencia que compatibilizar.**
