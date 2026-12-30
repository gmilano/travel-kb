## 2026-12-30 — pasada 136: 🥇🥇 **El alias de `raw` NO es asimétrico: en un repositorio cuyas ramas son `v2.4` y `v2.5-wip`, `main` y `master` devuelven los DOS un 200, y el corpus guarda dos cuerpos que nombran ramas inexistentes**

> **Serie de ruido #76** (publicación canónica en `agents/trending.md`).

### 1. 🥇🥇 La corrección a `135-D1`, medida sobre un repositorio que la contradice

La 135 publicó que `raw.githubusercontent.com` **sirve `master` como alias de la rama por defecto
y NO sirve `main`**, y lo tituló *«`main` y `master` NO son dos ramas»*. La asimetría se midió
sobre **un** repositorio: `Project-OSRM/osrm-backend`, donde `main` → 404.

Medido hoy sobre [`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr),
cuyas ramas reales son `v2.4` (por defecto), `v2.5-wip` y ocho de trabajo —
**ni `main` ni `master` existen**:

| sonda | resultado |
|-------|-----------|
| `main` (no existe) | **200** |
| `master` (no existe) | **200** |
| `v2.4` (la real) | **200** |
| md5 de los dos cuerpos guardados en el corpus | **idéntico** (`fff7b3bb…`) |

⇒ 🔴 **El alias cubre LOS DOS nombres.** La asimetría de la 135 era real en su repositorio y
**se generalizó de una sola medición**. Lo que sí se sostiene, y es lo que importa:
**un 200 en `main` o en `master` no es prueba de que esa rama exista, y el nombre de un fichero del
corpus no es prueba de nada.** Este repositorio aporta **2 cuerpos cuyos dos nombres de fichero
nombran ramas que no existen**.

### 2. 🥇🥇 Una sonda en vez de dos: `ls-remote --symref` resuelve 70 de 70

La nominación 2 pedía resolver la rama por defecto con **una** petición. Medido:

| medida | resultado |
|--------|-----------|
| repos sondeados con `git ls-remote --symref <url> HEAD` | **70** |
| resueltos con **UNA** sonda | **70 de 70 (100 %)** |
| sin resolver | **0** |
| acuerdo con la 135 sobre los guardados con par (`master` no es el defecto) | **37 de 37 (100 %)** |

**La mitad de peticiones y el doble de verdad**, tal cual lo nominó la 135.

### 3. 🔴 Y lo que la enumeración `{main, master}` no puede ver: el 7,1 %

| rama por defecto | repos de 70 |
|------------------|-------------|
| `main` | 54 |
| `master` | **11** |
| `develop` | 2 |
| `19.0` | 2 |
| `v2.4` | 1 |

**5 de 70 (7,1 %) tienen por defecto una rama que no es ninguna de las dos** que esta KB lleva
pasadas barriendo. Y **4 cuerpos commiteados están archivados bajo una rama que NO es la por
defecto de su repositorio**:

| cuerpo | archivado como | rama por defecto real |
|--------|----------------|-----------------------|
| `etalab/transport-profil-netex-fr` `README.md` | `__main__` **y** `__master__` | **`v2.4`** |
| [`NOAA-EMC/NCEPLIBS-bufr`](https://github.com/NOAA-EMC/NCEPLIBS-bufr) `LICENSE.md`, `README.md` | `__master__` | **`develop`** |

🔑 **Es una clase de fantasma que la 135 no podía ver**, porque resolvió los suyos preguntando
«¿existe `master`?» y no «¿cuál es el defecto?».

🔴 **Y el matiz honesto sobre `master`: no está muerto.** La 135 midió `master_real = 0` y era
cierto **de los 41 repos guardados con par**. Sobre los 70 de esta muestra, **11 tienen `master`
como rama por defecto de verdad**. La afirmación era correcta y su titular se lee más ancho de lo
que se midió.

### 4. El corpus, reconciliado a cero

Dos instrumentos commiteados por la **misma** pasada publicaban dos corpus y nada los reconciliaba.
Atribuido fichero a fichero:

| definición | nombres | fantasmas | objetos reales |
|------------|---------|-----------|----------------|
| **SELLADA** (`denominadores.py`, excluye `pasada135_cuerpos`) | 396 | 36 | **360** |
| **ANCHA** (`fantasmas.py`, los 6 directorios) | 405 | 36 | **369** |
| delta | **+9** | **0** | **+9** |

**Los 9 son exactamente los cuerpos que trajo la 135** y están nombrados uno a uno en
`pasada136_corpus.json`. **Las dos cifras son correctas y miden poblaciones distintas: 0 sin
explicar.**

🔴 **Pero `pasada135_fantasmas.json` dice `nombres_corpus: 415` y `cuerpos_fantasma: 46`, y ese
estado NO existe en ningún commit** — ni en el de la propia 135 (419 ficheros / 405 nombres) ni en
`HEAD`. Los **10** que sobran son los gemelos `__master__` de los 5 repos que la 135 trajo: los
**creó, los contó y acertó al no commitearlos**, porque eran los fantasmas que acababa de
descubrir. **Aquí se cancelan (415−46 = 405−36 = 369) y por eso no hizo daño; en general no se
cancelan.** ⇒ `obligación 127`: **un JSON de denominadores es una foto del árbol de trabajo a mitad
de pasada salvo que se recuente después del commit.** Y la comprobación `CONSISTENCIA: OK` de
`denominadores.py` no lo vio porque sólo compara `396 − 36 = 360` consigo misma: **una comprobación
de consistencia que no cruza los dos instrumentos no es una comprobación de consistencia.**
