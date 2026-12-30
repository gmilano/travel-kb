
## Pasada 132 (2026-12-30) — la capa geoespacial de esta KB ya tiene su licencia legible, y dos repos de ruteo con estrellas no tienen ninguna

> Verificado el 2026-12-30 con `compose/lector_concesion_v5.py`. **Concesión leída del fichero**,
> nunca del badge ni del campo `license` de la API.

### 🥇 `ODbL-1.0`: la licencia que sostiene esta sección ya se lee como lo que es

Toda la capa de ruteo y geocoding de este fichero —`photon`, `valhalla`, `motis`,
`openrouteservice`, `OpenTripPlanner`, `osrm-backend`— se apoya, directa o indirectamente, en
**dato de OpenStreetMap, que se distribuye bajo `ODbL-1.0`**. Hasta esta pasada el lector de
producción de esta KB **no veía su concesión en absoluto**: 0 de 13 verbos, 0 punteros, 0
negaciones. La familia se reconocía por el título y la concesión era invisible.

**Ya no.** El verbo operativo es su §3.1 — *«grants **to You** a worldwide, royalty-free,
non-exclusive, terminable (but only under Section 9) license to Use the Database»* — y el patrón
que lo reconoce **no toca ninguno de los otros 23 textos canónicos** (medido, no supuesto).

🔑 **Importa más allá del instrumento: cuando un estudio pregunta «¿puedo construir sobre esto?»
sobre la capa geoespacial, la respuesta ya no depende de un `familia:` sin `CONCEDE`.**
🔴 **Y `ODbL-1.0` NO es permisiva**: es *share-alike de base de datos*. Reconocerla no la vuelve
MIT; la obligación de compartir la base derivada sigue intacta y hay que decirla en el encargo.

### 🔴 Dos bases de ruteo con estrellas y sin concesión localizable

Barrido de **15 grafías × 2 ramas** (`LICENSE`, `LICENCE`, `COPYING`, `LICENSE-MIT`, minúsculas…)
más lectura del README. **30 sondas por repositorio, cero resultados:**

| Repo | ★ | Qué es | Grafías probadas | Veredicto |
|---|---|---|---|---|
| [`planarnetwork/raptor`](https://github.com/planarnetwork/raptor) | 122 | algoritmo **RAPTOR** de ruteo de transporte público | 30 | 🔴 **SIN CONCESIÓN** |
| [`planarnetwork/gb-transit`](https://github.com/planarnetwork/gb-transit) | 40 | feeds DTD → GTFS (Gran Bretaña) | 30 | 🔴 **SIN CONCESIÓN** |

🔑 **`raptor` es exactamente la pieza que esta KB recomienda construir en la capa de planificación
multimodal, y con 122★ parece una base consolidada.** No lo es en el sentido que importa: **no hay
licencia que compatibilizar porque no hay licencia.** El campo `license` de la API devuelve `null`
para los dos **y esta vez coincide con la lectura del fichero** — se deja constancia del acierto
del canal, porque esta KB lleva varias pasadas registrando sus fallos.

**La recomendación de esta KB para ruteo multimodal sigue siendo
[`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) y
[`motis-project/motis`](https://github.com/motis-project/motis)**, cuyas concesiones ya están
leídas en pasadas anteriores.

### 🔴 Aviso sobre tres filas de esta sección: su «cuerpo de licencia» es un README sin licencia

El censo de esta pasada (`compose/pasada132_p2p3.py`) encontró que los cuerpos cacheados de
`Project-OSRM/osrm-backend`, `motis-project/motis` y `opentripplanner/OpenTripPlanner`
**son `README.md` que no mencionan la palabra «licencia» ni una sola vez**, y el de
`GIScience/openrouteservice` sólo trae un **badge de shields.io**. 🔑 **Eso no dice que esos
repositorios no tengan licencia —la tienen, y este fichero la publica desde pasadas anteriores—;
dice que el CUERPO que esta KB archivó para ellos no es su concesión.** ⇒ es un fallo de
**pertenencia al corpus**, y está contado entero en `repos/trending.md` de hoy.
