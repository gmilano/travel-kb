## 2026-12-30 — pasada 137: 🥇🥇 **Esta KB recomienda DIEZ repositorios ARCHIVADOS y ninguna de sus tablas lo dice; dos de ellos están cableados en recetas de `compose/patterns.md`**

> **Serie de ruido #77** (publicación canónica en `agents/trending.md`).

### 1. 🥇🥇 Diez repositorios archivados, y los ocho ficheros de contenido los citan como vivos

Barrido de `137-P6` sobre los **221** slugs del corpus con `gh api search/repositories`
(`.items[0].archived`). Un repositorio archivado es **de sólo lectura**: no acepta issues, PRs ni
commits. Para un estudio que arranca un *engagement* eso no es un matiz, es la diferencia entre una
base y un fósil.

| repositorio archivado | en qué ficheros de esta KB aparece |
|---|---|
| [entur/osm-to-netex](https://github.com/entur/osm-to-netex) | 🔴 **7 de 8**, `compose/patterns.md` incluido |
| [judsonmitchell/ClinicCases](https://github.com/judsonmitchell/ClinicCases) | 🔴 **7 de 8**, `compose/patterns.md` incluido |
| [nick-knowles/NeTEx-XML](https://github.com/nick-knowles/NeTEx-XML) | 5, `compose/patterns.md` incluido |
| [aisstream/example](https://github.com/aisstream/example) | 3, `compose/patterns.md` incluido |
| [TransmodelEcosystem/NeTEx-Profile-EPIP](https://github.com/TransmodelEcosystem/NeTEx-Profile-EPIP) | 4 |
| [cascadiacollections/citibike.php](https://github.com/cascadiacollections/citibike.php) | 4 |
| [ciaranmccormick/transidate](https://github.com/ciaranmccormick/transidate) | 3 |
| [aisstream/aisstream](https://github.com/aisstream/aisstream) | 3 |
| [CUTR-at-USF/gtfs-realtime-validator](https://github.com/CUTR-at-USF/gtfs-realtime-validator) | 3 |
| [CUTR-at-USF/GTFS-OSM-Sync](https://github.com/CUTR-at-USF/GTFS-OSM-Sync) | 1 |

🔑 **El patrón es de dominio, no de azar: siete de los diez son de datos de transporte público
(NeTEx, GTFS, AIS).** Es la capa que esta KB declara «fundacional y no AI», y es también la que más
proyectos de referencia tiene detenidos. **Cuatro están dentro de recetas** — una receta que
arranca en un repositorio archivado es una receta que no arranca.

⇒ `obligación 132`: **`archived` se lee y se escribe en la fila.** Es un campo de un canal que esta
KB ya corría y nunca pidió, a coste cero sobre la misma petición.

### 2. 🔴 Dos slugs resuelven por `git` y NO ESTÁN en el índice de búsqueda — la firma de `89-P3` de `retail`, medida aquí por primera vez

| slug | `ls-remote --symref` | `search/repositories repo:` | `raw` README en la rama por defecto |
|---|---|---|---|
| `yealexchen/flyai` | **200**, `ref: refs/heads/main` | 🔴 **HTTP 422** | **200** |
| `osama-ata/Awesome-AECO` | **200**, `ref: refs/heads/main` | 🔴 **HTTP 422** | 404 |

El mensaje del índice es literal: *«The listed users and repositories cannot be searched either
because the resources do not exist or you do not have permission to view them.»*

🔑 **Lo que esta medida SÍ establece:** `git` y el índice de búsqueda discrepan sobre 2 de 221
slugs, y `raw` confirma que al menos uno de los dos repositorios sirve contenido.
🔴 **Lo que NO establece, y por eso no se publica como renombre:** `ls-remote` **sigue los
redirecciones de renombre de GitHub**, así que resolver no prueba que el slug sea el canónico. Las
tres causas compatibles con lo medido —**renombre**, **bloqueo de indexación**, **repositorio aún
no indexado**— no se distinguen con los canales que esta flota tiene (`gh api repos/{slug}` es
**403**). Queda como **divergencia de canal con tres causas abiertas**, no como hallazgo cerrado.

### 3. 0 renombres reales, y la caja del slug es ruido de captura

De los 219 slugs que el índice sí devolvió, **3 tienen un `full_name` distinto del consultado y los
3 son sólo cambio de caja**:

```
CUTR-at-USF/GTFS-OSM-Sync        ->  CUTR-at-USF/gtfs-osm-sync
OpenTripPlanner/OpenTripPlanner  ->  opentripplanner/OpenTripPlanner
virajmishra1/wander-agent        ->  VirajMishra1/wander-agent
```

**Renombres reales: 0.** La firma de renombre que `retail` midió en 4 de 50 slugs **no aparece en
este corpus**, y eso es publicable: el corpus de `travel` es estable de nombre. 🔴 **Pero los 221
slugs son sólo 220 ignorando mayúsculas**: `OpenTripPlanner/OpenTripPlanner` y
`opentripplanner/OpenTripPlanner` son **el mismo repositorio** guardado dos veces. La caja del slug
no es dato.
