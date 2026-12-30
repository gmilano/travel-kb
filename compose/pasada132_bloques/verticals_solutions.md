
## Pasada 132 (2026-12-30) — una primitiva de reserva permisiva, y un BSD de nueve años que NO es una vertical de viaje

> Verificadas el 2026-12-30. Concesión **leída del fichero** con `lector_concesion_v5.py`.

### Nueva pieza vertical: la primitiva de reserva

| Plataforma | Repo | Licencia (verificada) | ★ | Stack | Caso de uso |
|---|---|---|---|---|---|
| **thebookingkit** | [`zainalshanan/thebookingkit`](https://github.com/zainalshanan/thebookingkit) | **MIT** ✅ leída | 15 | TypeScript, *headless* | esquema de base, scheduling y disponibilidad para construir un motor de reserva propio |
| **konaklamaflow** | [`erenariel/konaklamaflow`](https://github.com/erenariel/konaklamaflow) | **MIT** ✅ leída | 15 | privacidad primero | revisión de operación de reservas hoteleras |

🔴 **Las dos son piezas, no plataformas, y las dos están poco mantenidas** (`konaklamaflow`:
ocho días de actividad; `thebookingkit`: vivo pero 15★). **No sustituyen a un PMS.**

### 🔴 `phpvms/phpvms`: 204★, BSD-3-Clause verificada, y aun así NO entra en esta lista

[`phpvms/phpvms`](https://github.com/phpvms/phpvms) es un sistema maduro —**2017, push de hoy,
204★**— de **gestión de aerolíneas VIRTUALES**: la comunidad de simulación de vuelo. Su
`LICENSE` es un **BSD-3-Clause verbatim** y esta pasada lo verificó leyéndolo.

🔑 **No se recomienda como vertical de partida de viaje porque no opera viaje: opera un hobby.**
Aparece en esta KB por otra razón —es el fichero que destapó el fallo del lector (`132-D1`)— y se
deja escrito aquí **para que una búsqueda futura por «airline management, BSD, 204★» no lo
encuentre en `verticals/` y lo tome por lo que no es.** **Dominio primero, licencia después.**

### Lo que sigue vigente

**La recomendación de esta KB para un núcleo hotelero permisivo sigue siendo
[`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms)** (Apache-2.0 verificada, rama por
defecto `develop`, **190★ y push del 2026-12-30** — comprobado hoy). **Y sigue vigente la
corrección de la pasada 123: los 24 módulos hoteleros de QloApps traen un EULA comercial de Webkul
que PROHÍBE las obras derivadas, y CERO de ellos son AFL-3.0.**
