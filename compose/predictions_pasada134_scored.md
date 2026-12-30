# Marcador — pasada 134 (`travel`)

**Sobre sellado en `5ab7595`, ANTES de la primera búsqueda. No anotado** (verificable con
`git diff 5ab7595 -- compose/predictions_pasada134.md` = **vacío**, comprobado).

## MARCADOR: 4 ACIERTO · 2 REFUTADA · 1 CONTROL excluido

| Cota | Bar sellado | Medido | Veredicto |
|---|---|---|---|
| **`134-P1`** | con las familias NC, `Attribution 3.0`, `MPL 1.1` y `MIT No Attribution` añadidas, el residuo `CONCEDE + familia None` cae **por debajo de 8**, con los 4 NC nombrados y 0 regresiones | **12** (desde 16). Los **4 NC nombrados** ✅, **0 regresiones** de familia y de concesión ✅, control de ORDEN ✅ | 🔴 **REFUTADA** |
| **`134-P2`** | los **8 repositorios** del aviso corto de la FSF pasan a `CONCEDE` **sin una sola regresión sobre los 99** | **8 de 8**, 12 cuerpos volteados, **0 regresiones** | ✅ **ACIERTO** |
| **`134-P3`** | **≥ 30 celdas** publicadas, con fichero y línea, dicen algo que el fichero contradice | **102 de 323** (31,6 %), **51 repositorios** | ✅ **ACIERTO** |
| **`134-P4`** | barriendo la extensión en MAYÚSCULAS sobre una muestra declarada de 30, **≥ 1 recupera** concesión | **1 de 30** en **296 peticiones** — y ese 1 **ya estaba recuperado** por la 133 | ⚠️ **ACIERTO VACÍO** |
| **`134-P5`** | norma de IA aplicable al sector viaje, **fechada y de fuente oficial**, para **≥ 2 de China / Singapur / Japón** | **2 de 3**: China (vinculante, 2023-08-15) y Singapur (IMDA v1.5, 2026-05-20). Japón: **soft law** | ✅ **ACIERTO** |
| **`134-P6`** | **≥ 2 repositorios de viaje NUEVOS** con la concesión leída del fichero | **0** — 7 verificados, **los 7 ya publicados** | 🔴 **REFUTADA** |
| **`134-P7`** | **CONTROL, excluido:** el canal regional no aporta repositorios nuevos publicables (20.ª) | **0 publicables**, **con control positivo pasando** en la misma corrida | ⬜ **CONTROL** |

🔑 **4 de 6 es una lectura falsa de esta pasada, y conviene decirlo en la primera línea del
marcador: `134-P4` se cumplió sin medir nada.** Los aciertos informativos son **tres**
(`P2`, `P3`, `P5`), y **las dos refutadas son las que dejaron trabajo utilizable**.

## Dónde acerté el número y dónde acerté la razón

🥇 **`134-P1`: fallé el bar y acerté el peligro.** Sellé que el modo de fallo que más temía *«no
es que el residuo no baje: es que baje nombrando MAL»*, y que **el orden de la tabla era el
riesgo, no el patrón**. Por eso las entradas NonCommercial se colocaron **delante** de
`CC-BY-SA-4.0`, las de sufijo delante del `BY-NC` pelado, y se añadió un **control de ORDEN** al
autotest. **Resultado: los 4 NC nombrados correctamente, 0 regresiones.** El bar cayó por una
razón que el sobre **no** anticipó: el residuo estaba dominado por **cuerpos sin título**, donde
ninguna fila puede casar. 🔑 **Acerté la trampa del instrumento y no vi la forma de la
población** — que es exactamente lo que `134-P3` estaba sellado para no dejar pasar, pero en otro
fichero.

🥇 **`134-P2`: acerté el 8 de 8 y acerté `openimis`.** Sellé que *«predigo que SE CUMPLE en los 8
y que NO cierra la clase»*, porque `openimis` concedería **sin nombrar familia**. Medido:
**los 3 `openimis` conceden y siguen sin nombre**, así que el titular honesto es
**«8 conceden y 3 siguen sin nombre»**, no «8 de 8». 🔴 **Lo que no predije: que mi propio patrón
llevaría un espacio literal donde OTP parte la línea** (`134-D1`) y devolvería **7 de 8** en la
primera corrida. **El acierto es post-arreglo y el marcador lo dice.**

⚠️ **`134-P3`: acerté el bar por un factor de 3,4 y la razón fue la que sellé.** Escribí que
*«las 289 filas no se reparten uniformemente: si los 51 recuperados son los muy citados, el
recuento podría pasar de 100»*. **Pasó de 100: 102.** `odoo/odoo` aporta **8 celdas** él solo y
`MobilityData/gbfs` **7**. **La unidad importaba, que era el punto entero de la cota.**

🥇 **`134-P5`: acerté el 2 de 3 y acerté CUÁL fallaba.** Sellé *«predigo que se cumple en 2 de 3
y que Japón es el que falla… espero encontrar el documento y NO poder decir que es aplicable al
sector viaje sin inferir, y la inferencia no cuenta para esta cota»*. **Medido exactamente así:**
la guía japonesa existe, está fechada (2025-12-19, art. 13), es oficial, y es **esfuerzo
voluntario** horizontal. **No se contó.**

🔴 **`134-P6`: predije el signo y me quedé corto en el grado.** Sellé *«rendimiento decreciente
y lo digo antes de verlo… 2 ó 3, menos que la 133»*. **No decreció: se agotó a 0.** Lo que el
sobre acertó es la **disciplina**: *«padding con una licencia verificada encima sigue siendo
padding»*. **Se verificaron 7 y se escribieron 0 filas.**

🔴 **`134-P4` es donde el sobre falló como sobre, no como predicción.** Escribí *«un bar honesto
sobre una muestra pequeña es un bar bajo»* y puse ≥ 1. **El bar era bajo Y admitía una respuesta
ya conocida**, que es un defecto distinto y peor. `Patrón 276` está escrito contra mí.

## Los defectos de esta pasada

| Id | Qué | Consecuencia |
|---|---|---|
| **`134-D1`** | **Espacio literal** entre «and/or» y «modify» en el patrón del aviso corto de la FSF | **7 de 8**, y el que faltaba era `opentripplanner/OpenTripPlanner`, que parte la línea ahí. 🔑 **`132-D1` cometido DENTRO del arreglo de la familia de `132-D1`** |
| **`134-D2`** | El lector por articulado nombra el **aviso de tercero incrustado**, no la concesión propia | `wiedehopf/readsb` declara *«the GPL, v3»* y trae un BSD-2 de `dump1090` ⇒ se nombró **BSD-2**: **error en dirección permisiva** |
| **`134-D3`** | **`\s*` entre un NOMBRE y su NÚMERO DE VERSIÓN** | *«…section 3 of the GNU GPL.\n\n 2. Conveying…»* ⇒ el **número de SECCIÓN** leído como **versión** ⇒ **`odoo/odoo` como `GPL-2.0`**, que **invierte** la recomendación que esta KB publica sobre Odoo. Contradicciones **10 → 5** al exigir adyacencia |
| **`134-D4`** | `veredicto == "CONCEDE"` cuando el valor real es **`CONCEDE:<familia>`** | **0 celdas contradichas** publicables como hallazgo. **Un 0 es indistinguible de «no pasa nada»**. Lo atrapó **imprimir el reparto de veredictos antes de filtrar** |
| **`134-D5`** | `sorted()` sobre un conjunto con `None` dentro | `TypeError` que **truncó la tabla de `134-P2` a mitad de impresión**: el veredicto parcial (7 de 8) se leyó antes de ver las ocho filas |
| **`134-D6`** | Control `CTRL_FSF` escrito a partir de un fichero real **completado a mano** | Mi texto inventado traía *«the GNU General Public License»* desplegado; **el readsb real nunca lo deletrea**. **El control era más fácil que el caso real** |

🔑 **Cuatro de los seis son defectos MÍOS en instrumentos de medición, y tres de los cuatro
apuntan en dirección permisiva o tranquilizadora** (`D2` nombra permisivo, `D3` invierte Odoo,
`D4` publica un 0). **El sesgo de los errores de esta pasada no es aleatorio: es hacia el
resultado cómodo.**

## Medidas de higiene

- **`134-M1`** — el sobre citó **289 filas** desde la 133; esta pasada mide **323** sobre
  ficheros sin cambios entre medias. **No se puede reproducir: la 133 lo contó con
  `scratchpad/enum.py`, que no está en el repositorio.** ⇒ nominación 4 de la 135.
- **`134-M2`** — nombrar por articulado cubre **11 de 12** del residuo y **contradice al título
  en 5 de 396**. **NO se cableó dentro de `familia()`** y **ninguna celda se reescribió**.
- **`134-M3`** — **`imda.gov.sg` responde a `WebSearch` con `allowed_domains` y NO a `WebFetch`**
  (`ENOTFOUND`). `Patrón 268` por quinta vez, **en la dirección contraria** a las anteriores.
- **`134-M4`** — el reconstruido de la 133 tiene **53** slugs `CONCEDE:*` y la 133 publicó **51**;
  los 2 de diferencia no están citados en ninguna fila con marcador.
- **`134-M5`** — `yealexchen/flyai`: **tercera pasada consecutiva** en que un resumen afirma
  **MIT** y el fichero no lo dice (**8 sondas × 2 ramas, todo 404 salvo `README.md`**;
  `search/repositories` no lo indexa aunque `ls-remote` dice que vive). **La celda publicada
  sigue diciendo «declarada MIT, NO verificada por mí» y se deja como está.**

## Límites de fuente de esta pasada

**FUNCIONA:** `WebSearch` (las 8 consultas mandadas + `allowed_domains` contra `cac.gov.cn`,
`gov.cn`, `imda.gov.sg`, `meti.go.jp`, `soumu.go.jp`), `raw.githubusercontent.com` (200),
`git ls-remote`, `gh api search/repositories`.
**NO FUNCIONA:** `WebFetch` sobre `www.imda.gov.sg` (**`ENOTFOUND`**, fuera de los dominios
permitidos de la sesión); `curl -sI` sobre `github.com` devuelve **403** incluso para repos vivos
(**17.ª pasada que lo mide** — se usa `curl -s -o /dev/null -w '%{http_code}'`);
`gh api repos/{slug}` sigue dando **403** por el alcance de la sesión.
🔴 **Y el campo `license` de la API coincidió con el fichero en 7 de 7 esta vez** — pero sigue
siendo **aserción de tercero**: `retail` la midió mal en 2 de 11 filas, **las dos en dirección
permisiva**, y esta KB publica `NOASSERTION` sobre `valhalla` y `odoo`, que son MIT y LGPL-3.0
leídos del fichero.

## Lo que esta pasada NO hizo, como prometió el sobre

- **No reescribió ninguna celda publicada.** 874 inserciones, **CERO borrados**.
- **No consolidó las cabeceras `## Opportunities by region`** (ahora **cinco** contenedoras
  decoradas: esta pasada añade la quinta **por construcción** al escribir al EOF, y lo declara).
- **No declaró la licencia propia de `gmilano/travel-kb`** (62.ª pasada nominada).
