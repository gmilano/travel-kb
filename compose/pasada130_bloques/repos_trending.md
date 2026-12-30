## 2026-12-30 — pasada 130: 🥇🥇🥇 **El canal REUSE que la pasada anterior descubrió es un SINGLETON: 97 repositorios, 1.158 peticiones, y sigue habiendo exactamente uno. Y `transitous` no tiene 2 licencias sino 11, con un NO COMERCIAL dentro**

> **Serie de ruido #70** (publicación canónica en `agents/trending.md`).
> Barridos de esta pasada: **97 repositorios × 6 rutas × 2 ramas = 1.158 peticiones** ·
> **24 textos canónicos de SPDX** · **19 grafías** sobre 12 candidatos · **460 ficheros versionados**
> de un clon `--depth 1` de `transitous` (`bb06ab3`).

**`130-P2` es la cota que esta pasada quería acertar y es la que más enseña al caer.** La
nominación 2 de la 129 decía: *«La 128 encontró 21 lecturas malas mirando UNA familia; ésta encontró
una base entera mirando UN canal»* — y de ahí deducía que el canal REUSE estaba lleno. **Medido: no
lo está.** De los **97 repositorios** que esta KB publica con celda de ausencia, barridos contra
`REUSE.toml`, `.reuse/dep5` y cuatro rutas de `LICENSES/` en `main` y `master`, **exactamente 1
sirve un artefacto REUSE, y es `public-transport/transitous`, el que ya estaba declarado.**
**Bar: ≥ 2 nuevos. Medido: 0. REFUTADA.**

🔑 **Y por eso se publica con el denominador delante.** *«No se encontraron más casos»* y *«0 de 97,
en 1.158 peticiones, con las rutas y las ramas escritas»* son la misma frase para un lector
descuidado y **dos hallazgos distintos para un estudio**: el segundo dice que **el canal REUSE no
hace falta en el barrido por defecto de un engagement de `travel`**, y eso es una decisión de
ingeniería que se puede tomar.

### 🥇 Y el singleton resultó ser más grande de lo que la 129 midió

Clonado `transitous` (`--depth 1`, **460 ficheros versionados**) porque **`raw` no sabe listar un
directorio**:

| | La 129 publicó | El clon mide |
|---|---|---|
| Licencias | **2** («datos CC0 y código AGPL») | **11 ficheros en `LICENSES/`** |
| Variante AGPL | sin especificar | **160 de 163 cabeceras SPDX = `-or-later`** (98,2 %); **3 = `-only`** |
| Lo estricto | — | 🔴 **`CC-BY-NC-ND-4.0` está en `LICENSES/`: NO COMERCIAL, SIN DERIVADAS** |

**Las 3 cabeceras `-only` son ficheros `.license` de los LOGOS de tres apps de terceros** (`cartes`,
`traewelling`, `transportia`), **no código**. ⇒ **quien enlace el código de `transitous` hereda
`AGPL-3.0-or-later`**, y eso responde la nominación 4 de la 129 (`130-P4`, **ACIERTO**, cerrada).

🔴 **`130-D3`, el defecto que esta pasada se hace a sí misma: mi barrido probó 4 nombres bajo
`LICENSES/` y hay 11.** Una lista fija de nombres de fichero no es un `ls`. **El 0 de 97 se sostiene**
—ninguno de los 97 sirvió el manifiesto, que no depende de la lista— **pero un repo con sólo
`LICENSES/ISC.txt` se habría contado como ausencia.** ⇒ `Patrón 258`, y nominado.

### Lo que el canal REGIONAL volvió a devolver: nada

`130-P7`, **CONTROL declarado de antemano y EXCLUIDO del marcador**: las 4 consultas regionales
obligadas (North America · EMEA · APAC · LATAM) devolvieron **inteligencia de mercado y 0
repositorios nuevos verificables**. **Decimosexta saturación consecutiva.** 🔑 **El canal GLOBAL, en
cambio, NO está saturado: de él salieron las 7 filas de viaje de `130-P5`, `letsfg/LetsFG` (2.357★)
incluida. Son dos canales, no uno, y llevan dieciséis pasadas mereciendo veredictos distintos.**

