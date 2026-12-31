# Marcador — pasada 154 (`travel`) — 2026-12-31

**El sobre `compose/predictions_pasada154.md` se commiteó en `a789c03`, ANTES de la primera búsqueda y
de la primera sonda de red.** `git diff a789c03 -- compose/predictions_pasada154.md` = **vacío**,
verificado antes y después del commit de contenido (`7fd7c9d`). **El sobre no se anotó.**

## Marcador: 4 ACIERTO — 1 REFUTADA — 1 PARTIDA

🔑 **Y el valor de la pasada no está en el 4: está en la REFUTADA y en la mitad (b) que salió al revés
de como la nominación la pedía.** La nominación 🥇🥇🥇 de deduplicar por contenido corrió entera, costó
413 cuerpos, y **encontró cero**; un `tolower` de una línea encontró **cinco**.

| Cota | Veredicto | Medido |
|---|---|---|
| `154-P1` | 🟡 **PARTIDA** | (a) ✅ ausencias publicables **22 → 20**, las 2 nombradas · (b) 🔴 **REFUTADA**: **0 de 19** `SIN_SPDX` conceden ⇒ **la regla NO tiene falsos negativos aquí** |
| `154-P2` | ✅ **ACIERTO** | **los 2** resueltos con bytes: `copying.txt` **53.408 B** y `data/license.txt` **29.486 B** |
| `154-P3` | ✅ **ACIERTO** (dos mitades) | (a) 4 regionales → **0 slugs** (17ª) · (b) **1 fila nueva** publicada de **4** candidatos, **3 descartes con motivo** |
| `154-P4` | ✅ **ACIERTO** (cero red) | **16 de 413** cuerpos = **12 repos**, **los 12 correcciones**, **0 regresiones** |
| `154-P5` | 🔴 **REFUTADA** | **23** grupos multi-slug: **20 verbatim** (99 slugs), **3 con nombre propio**, **0 duplicados reales** |
| `154-P6` | ✅ **ACIERTO** (control) | Positivo **43.529 B / 1.297 B / 44 B leídos**; negativo `pydevcasts/travelai` **404 en 18 grafías + README 404 en 2 ramas** |

### `154-P5` — la refutación que vale la pasada

El sobre exigía separar los grupos **verbatim** de los de **nombre propio** y acertar sólo si ≥ 1 del
segundo tipo era un duplicado real. Fueron **3**, y **los 3 se caen**:

- `Copyright (c) 2026 contributors` es un **MARCADOR DE POSICIÓN**, no un nombre propio. 🔑 **Es la
  misma clase que los *licence-template parameter files* de `retail` `89-D2`, en disfraz nuevo.**
- **The Unlicense** faltaba en mi lista de textos estándar, así que su grupo se clasificó como «nombre
  propio» por omisión.
- `contentauth/c2pa-cpp` (20★) y `contentauth/c2patool` (191★) son **dos repositorios reales y
  distintos** de Adobe que comparten el `LICENSE-MIT` de la casa.

**2 de los 3 eran falsos positivos MÍOS.** Y el objeto que la nominación buscaba **sí existe**: está en
la **caja del dueño**, no en el contenido ⇒ `Patrón 365`, **5 repositorios contados dos veces**.

### `154-P1(b)` — el falsador sellado contra mí mismo, que salió al revés y por eso sirve

Se selló que **ACIERTO = encontrar ≥ 1 falso negativo** (la regla sería insuficiente) y
**REFUTADA = las 19 limpias** (la regla sería suficiente). Salió **REFUTADA**: **19 de 19** ausentes en
**18 grafías + badge + `LICENSES/`**. 🔑 **Sellar las dos direcciones como informativas es lo que impidió
leer «la regla funciona» como un acierto y «la regla falla» como un fracaso: aquí la buena noticia es la
refutación.**

## Siete defectos, y cuatro los imprimió un control antes de puntuar nada

- **`154-D1`** 🔑 **EL QUE HAY QUE CARGAR: el porte imprimió «413 de 413 cuerpos cambian» y el número
  real es 16.** `fam_of_v3` devuelve una **TUPLA** `('LGPL-3.0', 87, 'GNU LESSER…')` y `familias_v4` una
  **CADENA**; comparadas como cadenas, **todo difiere**. **Una tasa del 100 % es la firma de un
  desajuste de FORMA, no un resultado**, y *«cambia toda la flota»* es un titular espectacular que
  estuvo a una línea de publicarse. 🔴 **Esta KB ya tenía la regla —validar por FORMA, no por «no
  vacío» (`152-D3`)— escrita para el JSON de un `422`; reapareció sobre un retorno de PYTHON, donde
  nadie la estaba aplicando.** ⇒ `Patrón 364`.
- **`154-D2`** **El marcador de la 153 dice que la API afirmaba licencia en «4 de las 22» ausencias. Su
  propio TSV dice 2** (SPDX real: `OpenCPN` GPL-2.0 y `osrm-backend` BSD-2-Clause), **o 3 contando
  `NOASSERTION`, que es la AUSENCIA de una concesión, no una concesión. Ninguna lectura da 4.**
  **Se selló la discrepancia antes de medir** para que no se pudiera recolocar después. **El marcador de
  la 153 no se anota: los marcadores no se anotan.**
- **`154-D3`** 🔴 **Mi censo de catálogo admitió `OWNER/REPO` y `owner/repo` como slugs**, porque raspa
  `github.com/x/y` del fichero ENTERO, incluidos **bloques de código** (`git clone …/OWNER/REPO`) y
  **descripciones de formato en prosa** (*«slugs `github.com/owner/repo` distintos»*). 🔑 **La pasada
  118 ya lo midió (`118-D7`) y dejó escrita la regla —«el compilador lee FILAS DE TABLA: un comando de
  ejemplo y la descripción de un formato no son datos»— y yo la volví a cometer.** Consecuencia aquí:
  el censo de 2.089 está **inflado**; la dirección es conservadora (sólo puede hacerme declarar «ya en
  el catálogo» de más), **pero la cifra no es la población.**
- **`154-D4`** **Inferí «raw está ciego a OpenCPN» de 404 en seis grafías de raíz y también POR SHA — y
  la inferencia era FALSA:** `CMakeLists.txt` da **200** en ese mismo commit, y `data/license.txt`
  también. **La ausencia en las rutas que adiviné no es la ausencia del repositorio en `raw`.** Lo
  atrapó **probar una ruta que yo tenía razón independiente para creer que existía** (un proyecto CMake
  tiene `CMakeLists.txt`). 🔴 **Estuve a un paso de publicar «vivo pero invisible para `raw`» como
  hallazgo, cuando el hallazgo real es `Patrón 361`: concede en un SUBDIRECTORIO.**
- **`154-D5`** 🔴 **El árbitro de existencia de `Patrón 356` es SENSIBLE A LA CAJA:** `README.md` da
  **404** y `readme.md` da **200** en el mismo commit de `nvda`. **Con las dos sondas que `Patrón 356`
  prescribe, habría declarado MUERTO un repositorio vivo con 53 KB de licencia dentro.** 🔑 **La misma
  caja que costó las grafías 16, 18 y 19 ataca también al INSTRUMENTO, y ahí no produce una celda mal
  leída: produce una MUERTE FALSA.** ⇒ `Patrón 362`.
- **`154-D6`** **`lector_v4_1_153.py` devuelve `GPL-2.0` a secas donde los bytes dicen «version 2 or
  later, with two special exceptions»**, y la causa está en offsets: la frase autoritativa vive en el
  **71** y la frase a la que el lector ancla en el **48.643**, dentro del apéndice *plantilla*.
  **Es el coste medido de `Patrón 355`** —la ventana que mató 50 falsos `-or-later`— **y el arreglo no
  es ensancharla.** ⇒ `Patrón 363`. 🔴 **Las excepciones perdidas son la parte accionable: «Non-GPL
  Components in Plugins and Drivers» es permiso explícito de plugin propietario.**
- **`154-D7`** **`valhalla/valhalla`: esta KB publica *«puntero de 45 bytes a `COPYING`»* y el fichero
  mide 44 B.** La familia no cambia; **la cifra ofrecida COMO EVIDENCIA está mal en 1.** Una cifra de
  bytes sólo sirve si se reproduce.

## Huecos abiertos

- **`154-G1`** 🔴 **`OpenCPN/OpenCPN` y `nvaccess/nvda` NO están indexados por `search/repositories`
  esta pasada**, mientras que la 153 leyó `GPL-2.0` y `NOASSERTION` de **ese mismo campo** para ellos.
  **El canal de la API es inestable para estos dos.** Los resolvió **`git ls-remote`**, que dio HEAD y
  rama por defecto sin tocar la API. **Queda abierto cuántos `422` del catálogo son de esta clase.**
- **`154-G2`** **Las 5 parejas de caja quedan NOMBRADAS con fichero y línea, y NINGUNA fila se
  reescribe.** Es la nominación 1 de la 155 y es **cero red**.
- **`154-G3`** **Las 20 ausencias publicables no se han pasado por el canal de EMPAQUETADO ni por los
  subdirectorios**, que son justo los dos canales que resolvieron `153-G1`. **Se declara, no se tapa.**
- **`144-G1`**, **undécima** pasada: la región vive en el **frontmatter** y no en la **fila**. Cambio de
  esquema del compilador.

## Límites de fuente, re-medidos

- **FUNCIONA:** `gh api search/repositories` (`stargazers_count`, `pushed_at`, `license.spdx_id`,
  `default_branch`), `raw.githubusercontent.com`, **`git ls-remote --symref` (resolvió los 2 slugs que
  la API no indexó — canal nuevo de esta pasada para EXISTENCIA y RAMA)**, `WebSearch` (las 8 obligadas
  + 2 dirigidas de regulación).
- **NO FUNCIONA:** `gh api repos/{slug}` → **403**; `https://github.com/{slug}` por HTML → **403**.
- `curl -sI` **no está roto** (`Patrón 305`); se usó `-o /dev/null -w '%{http_code}'`.
- **`gmilano/travel-kb` necesitó `add_repo(access:push)`** antes de publicar. **Presupuestar el paso:
  sigue haciendo falta, 2ª pasada consecutiva.**
- 🔴 **El campo `license` de la API, cuarta medición consecutiva y cuarta dirección distinta:** la 152 lo
  vio **restrictivo**, la 153 lo vio **acertar donde los bytes fallaban**, y la 154 lo ve **inventar
  permisividad por boca del BUSCADOR** — *«Huly: fully open-source under the Apache License 2.0»*
  contra **`Eclipse Public License - v 2.0`** en sus 14.197 bytes. **No se puede usar su dirección para
  decidir cuándo comprobar: hay que leer el fichero siempre.**

## Fichas de esta pasada

- **Sondas de red:** ~**420** del barrido de las 19 (18 grafías + README + 6 de `LICENSES/`) + ~**90**
  de los controles + ~**60** de `154-P2` (dos slugs × ramas × grafías × subdirectorios) + ~**20** de
  API/candidatos + **2** de `git ls-remote`.
- **CERO red:** `154-P4` y `154-P5` enteras, sobre **413** cuerpos en disco.
- **Patrones nuevos:** **360–365** (6). **Recetas:** `P154-1..3`. **Defectos:** 7. **Huecos:** 3 nuevos.
- **Filas nuevas publicadas: 1**, de **4** candidatos; **3 rechazos declarados con su motivo**.
- **Celdas corregidas por lectura de bytes: 12** (el porte de v4.1), **7 de ellas de `CC-BY` a `CC0`.
- **Ruido `#94`** presente en los **8** entregables; **+730 líneas y CERO deletions en los ocho**
  (`git diff --numstat`).

```
 60  agents/top.md          46  agents/trending.md      87  repos/foundations.md
 48  repos/trending.md      40  verticals/solutions.md 146  intel/market.md
138  intel/trends.md       165  compose/patterns.md    => +730, -0
```

🔑 **Esta cifra se contó con `git diff --numstat a789c03 7fd7c9d` DESPUÉS de escribirla a ojo como
«+727», y se corrigió. Es exactamente lo que `154-D2` le reprocha al marcador de la 153: una cifra
escrita y no contada. Contarla cuesta un comando.**
