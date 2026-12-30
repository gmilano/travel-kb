
## Pasada 131 (2026-12-30) — el vertical de operación turística abierta: un candidato nuevo y por qué NO se recomienda

> **Serie de ruido #71.** Existencia por `ls-remote --symref`; metadatos por
> `gh api search/repositories`; **concesión por lectura del fichero, 15 grafías.**

### Candidato medido y DESCARTADO, con el número delante

| Plataforma | Repo | Rama | Licencia | Stars | Último push | Veredicto |
|---|---|---|---|---|---|---|
| **TourGeek** | [`tourgeek/tourgeek`](https://github.com/tourgeek/tourgeek) | `master` | **`null`** (API) · **0 de 15 grafías servidas** | 4 | **2023-04-01** | 🔴 **DESCARTADO: muerto hace 3 años y 9 meses, y sin concesión** |

`tourgeek` apareció como *«open source tour operation system»* con reserva y contabilidad — **el
único slug genuinamente nuevo que devolvió la consulta obligada de plataformas verticales.** Existe
(`ls-remote` resuelve `master` en `c32282e9`), pero **lleva sin un commit desde el 1 de abril de
2023** y **no sirve fichero de licencia en ninguna de las 15 grafías**.
🔑 **Se publica como descarte MEDIDO y no se omite:** la consulta de verticales lleva varias pasadas
devolviendo el mismo conjunto, y **decir cuál es el candidato nuevo y por qué no sirve es
información; callarlo se parece demasiado a no haber buscado.**

**Sus repositorios hermanos tampoco salvan el caso:** `tourgeek/tourgeek-parent` (0★, 2023),
`tourgeek/workspace` (0★, 2023) y `tourgeek/docker-tourgeek` (**Apache-2.0**, 0★, **2019**).
🔴 **El único de la familia que declara Apache-2.0 es el envoltorio de Docker, no el sistema** —
**que es exactamente la trampa de QloApps al revés**: allí lo permisivo eran los módulos de tienda
heredados y no el motor hotelero; aquí lo permisivo es el `Dockerfile` y no la aplicación.

### Pieza nueva utilizable, en el lado del hotel independiente

| Plataforma | Repo | Licencia (LEÍDA) | Stars | Último push | Dónde encaja |
|---|---|---|---|---|---|
| **govisit-toolkit** | [`inhotel-io/govisit-toolkit`](https://github.com/inhotel-io/govisit-toolkit) | **MIT** · `CONCEDE: true` · `LICENSE` 1.070 B @`main` | 8 | **2026-12-30** | Capa de visita/estancia para hotelería independiente; **8★, así que es pieza de composición, no plataforma** |

🔴 **No sustituye a un PMS y no se presenta como tal.** La recomendación de esta KB para un núcleo
hotelero permisivo **sigue siendo [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms)**
(Apache-2.0 verificada, rama por defecto `develop`), y **sigue vigente la corrección de la pasada
123: los 24 módulos hoteleros de QloApps traen un EULA comercial de Webkul que PROHÍBE las obras
derivadas, y CERO de ellos son AFL-3.0.** Ver `Receta P123-1`.
