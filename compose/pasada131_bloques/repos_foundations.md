
## Pasada 131 (2026-12-30) — la familia que el lector no sabía nombrar, y la única que sigue sin arreglo

> **Serie de ruido #71.** Instrumentos: `compose/pasada131_familia_verbo.py`,
> `compose/pasada131_reI.py`. **Cero red en esta sección.**

### 🔴 `ODbL-1.0` es la familia que importa en travel y es la que el arreglo NO toca

La 130 midió **4 de 24 familias canónicas que no conceden** según el lector de esta KB. La 131 aplica
la bandera `re.I` que la 130 dejó identificada y sin aplicar, y mide:

| Familia | ¿Concede SIN `re.I`? | ¿Concede CON `re.I`? | Relevancia en travel |
|---|---|---|---|
| `EPL-2.0` | no | **sí** | baja — herramienta Java |
| `BUSL-1.1` | no | **sí** | media — fuente-disponible, aparece en motores |
| `Elastic-2.0` | no | **sí** | media — búsqueda/observabilidad |
| **`ODbL-1.0`** | no | 🔴 **NO** | 🔴 **ALTA — es la licencia de OpenStreetMap** |

🔑 **Tres de las cuatro se arreglan con un flag y la cuarta es la única que esta KB usa de verdad.**
`repos/foundations.md` se apoya en la capa geoespacial de OSM (`graphhopper`, `photon`, `valhalla`,
`motis`, `openrouteservice`), y **el dato de OSM es `ODbL-1.0`**. ⇒ `Patrón 263`: *cuando se prioriza
un arreglo de clasificador, ordénese por la frecuencia de la familia EN EL CORPUS, no por el número
de familias que el arreglo toca.*

### ✅ `BSD-2-Clause`, `BSD-3-Clause` y `Unlicense`: nombradas por el verbo, 3 de 3

`Patrón 257` quedó enunciado en la 130 y **se implementa aquí**. Las tres no contienen su propio
nombre en su texto canónico, así que `familia()` devolvía `None`. Medido sobre los **24** textos:

- **Recuperadas: 3 de 3** — `BSD-2-Clause` → `BSD-2`, `BSD-3-Clause` → `BSD-3`, `Unlicense` → `Unlicense`.
- **Falsos positivos sobre las otras 21: 0.**
- **`familia_v5()` no devuelve `None` para ninguno de los 24.**

🔴 **El discriminante NO es el verbo**, porque `BSD-2` y `BSD-3` comparten el verbo palabra por
palabra. Es **la cláusula de no-endoso** (*«Neither the name of … nor the names of its contributors
may be used to endorse»*), presente sólo en la de 3 cláusulas. **Un arreglo «por verbo» a secas
habría devuelto una familia ambigua y el bar se habría cumplido a medias.** ⇒ `Receta P131-1`.

### 🔴 Una entrada de la población de ausencia NO es un repositorio — `131-M2`

`compose/pasada130_poblacion.json` declara **98** entradas (la 130 publicó **97** en prosa). La
entrada número 98 es **`GPL/LGPL`**, y **casa `[A-Za-z0-9._-]+/[A-Za-z0-9._-]+` perfectamente**: no
hay prueba de forma que la rechace. Su origen real no es ni siquiera una celda de tabla, sino
**PROSA**: `repos/foundations.md`, línea **5466**, *«tres son GPL/LGPL»*.

🔑 **Es `89-D7` de `retail` con ropa de `travel`: `owner/repo` y `FAMILIA/FAMILIA` son LA MISMA
FORMA.** Y explica la discrepancia 98/97 sin suponer ningún error de recuento. ⇒ `Patrón 264`:
*una cadena con forma de slug no es evidencia de un slug; para una familia de licencia con barra
(`GPL/LGPL`, `MIT/X11`, `AGPL/Commercial`) la forma es indistinguible y hay que excluirla por
VOCABULARIO, no por patrón.*
