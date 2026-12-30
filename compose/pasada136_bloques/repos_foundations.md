
## Pasada 136 (2026-12-30) — RAMA POR DEFECTO Y ALCANCE: los cuatro cuerpos archivados bajo una rama que no es la de su repositorio, y los dos casos de alcance cerrados

**Cero repositorios fundacionales nuevos** (canal global saturado, séptima pasada). Lo que se
añade es **procedencia verificada de lo ya publicado**, con una sonda por repositorio en vez de dos.

### Rama por defecto resuelta con UNA sonda (`git ls-remote --symref <url> HEAD`)

| medida | resultado |
|--------|-----------|
| repos del corpus sondeados | **70** |
| resueltos con una sola petición | **70 de 70** |
| sin resolver | **0** |
| acuerdo con la medición de dos sondas de la 135 | **37 de 37 (100 %)** |

| rama por defecto | repos |
|------------------|-------|
| `main` | 54 |
| `master` | 11 |
| `develop` | 2 |
| `19.0` | 2 |
| `v2.4` | 1 |

🔴 **5 de 70 (7,1 %) no son `main` ni `master`.** Cuerpos del corpus archivados bajo una rama que
**no** es la por defecto de su repositorio:

| repo | cuerpo archivado como | rama por defecto real | ramas que SÍ existen |
|------|-----------------------|-----------------------|----------------------|
| [`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr) | `__main__README.md` **y** `__master__README.md` | **`v2.4`** | `v2.4`, `v2.5-wip` + 8 de trabajo — **ni `main` ni `master`** |
| [`NOAA-EMC/NCEPLIBS-bufr`](https://github.com/NOAA-EMC/NCEPLIBS-bufr) | `__master__LICENSE.md`, `__master__README.md` | **`develop`** | — |

Para `etalab`, las tres sondas (`main`, `master`, `v2.4`) devuelven **200** y los dos cuerpos
guardados son **byte-idénticos**. ⇒ El alias de `raw` **cubre los dos nombres**, no sólo `master`
como publicó la 135. **Un 200 no prueba que la rama exista.**

### Los dos casos de alcance que la nominación 3 dejó abiertos — CERRADOS, con fichero y línea

**1. [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) — `SPDX: CC0-1.0` ↔ título `AGPL-3.0`: NO es una contradicción.**

| byte | qué dice | a qué alcanza |
|------|----------|---------------|
| `README.md` **línea 4** | `SPDX-License-Identifier: CC0-1.0` (en comentario HTML) | **ese fichero** — la documentación |
| `README.md` **línea 9** | insignia `REUSE Compliance` | **declara la convención usada** |
| `README.md` **línea 93** | *«The code in this project is licensed under the GNU AFFERO GENERAL PUBLIC LICENSE Version 3 license.»* | **el código** |

⇒ **CC0-1.0 para la documentación, AGPL-3.0 para el código.** Es la especificación **REUSE**: una
cabecera `SPDX` dentro de un fichero declara **ese fichero**, no el repositorio. El propio
repositorio lo anuncia cuatro líneas debajo de la cabecera. 🔴 **Para un estudio el que manda es el
AGPL-3.0 del código.** El campo `license` de la API devuelve **`null`** para este repo: no sabe
expresar dos alcances.

**2. [`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053) — dual `Apache-2.0 OR MIT`, publicada como simple.**

| byte | qué dice |
|------|----------|
| `LICENSE` **línea 1** | *«This project is dual-licensed under either of:»* → `Apache-2.0` (`LICENSE-APACHE`) **o** `MIT` (`LICENSE-MIT`) |
| `README.md` **línea 1** | `<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->` |
| `README.md` **línea 462** | repite el dual en prosa |
| `LICENSE-MIT` **línea 1** | `MIT License` — el texto íntegro, es un fichero por rama del dual |

⇒ **Los tres canales coinciden: es un `OR` genuino.** En un `OR` **elige quien recibe**, así que
para el estudio es **más permisiva** que cualquiera de las dos por separado. La celda correcta es
`Apache-2.0 OR MIT`. Publicarla como simple **subestimaba** los derechos disponibles — el error
raro en esta KB, que casi siempre se equivoca hacia lo permisivo.

### El corpus, con sus dos definiciones y el delta atribuido

| definición | nombres | fantasmas `main`+`master` | objetos reales |
|------------|---------|---------------------------|----------------|
| **SELLADA** — `denominadores.py`, 5 directorios (excluye `pasada135_cuerpos`) | 396 | 36 | **360** |
| **ANCHA** — los 6 directorios | 405 | 36 | **369** |

**Delta = +9 nombres, 0 fantasmas**, y los 9 son exactamente los cuerpos que trajo la 135, listados
en `compose/pasada136_corpus.json`. **0 sin explicar.** Las dos cifras son correctas; miden
poblaciones distintas y **hay que decir cuál se usa cada vez**.
