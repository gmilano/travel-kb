# Sobre sellado — pasada 135 (`travel`)

**Sellado ANTES de la primera búsqueda y de la primera lectura de un cuerpo de esta pasada.**
Este fichero **no se anota nunca**: el marcador va en
`compose/predictions_pasada135_scored.md`, en su propio commit, y la comprobación es
`git diff <este commit> -- compose/predictions_pasada135.md` = vacío.

Ids de esta pasada: **`135-Pn`** (cotas) · **`135-Dn`** (defectos) · **`135-Mn`** (higiene/medidas).

**Serie de ruido de esta pasada: `#75`**, publicada desde
`max(campo de flota 23, máximo local LEÍDO 74) + 1`. 🔴 **El campo `travel` de `rotation.json`
dice 23 y el máximo local realmente publicado es 74: el campo va 51 ids por debajo,
VIGÉSIMA PRIMERA pasada consecutiva.**

🔑 **Y medido otra vez al abrir: esta KB lleva DOS series con la misma forma tipográfica.**
`Serie de ruido #N` (la viva, cabeza **#74**) y `Censo de ruido #N` (cabeza **#241**). Un
`grep -o 'ruido #[0-9]*'` ingenuo devuelve **241** y habría saltado la serie viva **167 ids**.
Es `obligación 124` («una forma tipográfica no identifica una serie») **medida por segunda vez,
y esta vez antes de publicar nada**.

## Estado de la rotación al abrir esta pasada, medido

`rotation.json` de `globant-kb` dice `next: 6` (`travel`), `last_industry: retail`,
`last_updated: 2026-12-28`, **idéntico en `HEAD`, en `origin/claude/ecstatic-mccarthy-u75r9r`
y en `origin/main`** (los tres hashes comprobados). Mientras tanto las pasadas **130, 131, 132,
133 y 134 se publicaron todas hoy, 2026-12-30**.

⇒ 🔴 **CINCO pasadas consecutivas de `travel` actualizaron la KB y NINGUNA avanzó la rotación.**
La 134 escribió en su propio sobre que «cierra la rotación en 7 (`technology`) al terminar» y
el fichero de rotación demuestra que **no lo hizo**. No es una observación sobre la 134: es la
razón por la que esta industria se ha corrido cinco veces seguidas mientras otras once esperan.
Esta pasada toma `travel` por lo que dice el fichero, y **cierra la rotación en 7 con `ls-remote`
como prueba** (`135-P7`).

## Poblaciones enumeradas ANTES de sellar (denominadores, no resultados)

Contado con `python3` sobre nombres de fichero y sobre artefactos JSON ya publicados por la
134, **sin abrir un solo cuerpo**:

- Corpus de cuerpos: **408 ficheros en 5 directorios** (`pasada126/127/128/132/133_cuerpos`),
  **396 nombres distintos**, **12 nombres en más de un directorio** (408 − 396 = 12, cuadra).
- Residuo `CONCEDE + familia None`: **16 con `v5`, 12 con `v6`** (`pasada134_tabla.json`).
  Los 12 son el denominador de `135-P2`.
- **5 desacuerdos** título↔articulado, ya nombrados en `pasada134_articulado.json`:
  `ZUGFeRD/mustangproject` (Apache-2.0 ↔ BSD-3), `Hsuant/LifeLens` (CC-BY-NC-4.0 ↔ MIT-0),
  `hyperknot/openfreemap` (BSD-3 ↔ MIT), `ryersondmp/sa11y` (GPL ↔ MIT),
  `ushahidi/platform` (AGPL-3.0 ↔ GPL-3.0). Denominador de `135-P1`.
- **323 filas publicadas** llevan marcador de no-concesión y un slug de GitHub; de ellas
  **102 celdas** las contradice el fichero del repositorio, repartidas
  `agents/top.md` 29 · `repos/foundations.md` 29 · `repos/trending.md` 18 ·
  `verticals/solutions.md` 12 · `agents/trending.md` 10 · `compose/patterns.md` 2 ·
  `intel/market.md` 1 · `intel/trends.md` 1 (suma 102, cuadra). Denominador de `135-P3`.
- **8 repositorios** del aviso corto de la FSF, **4 Creative Commons NO COMERCIALES**
  nombradas, **0 regresiones** de familia y de concesión en la 134. Conjunto de regresión.

## Las cotas

**`135-P1` — EL LECTOR DE TRES CANALES CON BANDERA DE DESACUERDO.** Un
`compose/lector_concesion_v7.py` versionado corre los tres canales (**título**, **articulado**,
**concede**) sobre los **396** y emite `(titulo, articulado, concede, DESACUERDO)`.
*Bar: los **5** desacuerdos salen nombrados por el instrumento, **0** cuerpos que hoy nombran
familia cambian de familia, **0** contradicciones nuevas, y **≥ 4 de los 5 desacuerdos quedan
RESUELTOS**: dicho cuál de los dos canales acierta y **citada la cláusula que lo decide**.*
**CERO RED.**
🔴 **Sellada A PROPÓSITO MÁS DURA que la nominación 1.** La nominación pedía que «los 5
desacuerdos salgan nombrados» — y los 5 **ya están nombrados en un JSON commiteado por la 134**.
Una cota cuya respuesta ya está en el repositorio no es una cota: es la lección de `89-P1` de
`retail` (bar cumplida al doble, explicó cero) y del «acierto vacío» de la 134, **dos veces
comprada**. Lo que esta pasada no sabe es **cuál de los dos canales acierta en cada uno de los 5**.
Falsador: menos de 4 resueltos con cláusula citada, o cualquier regresión de familia.

**`135-P2` — NOMBRAR LO QUE LA TABLA DE TÍTULOS NO PUEDE.** *Bar: el residuo
`CONCEDE + familia None` sobre los 396 baja **por debajo de 5** (hoy **12**), con los **6 cuerpos
sin título** nombrados **por cláusula** (`osrm-backend`, `ledger`, `phpvms`, `python-metar`,
`go-bcbp`, el BSD-3 canónico de SPDX) y **0 regresiones de familia**.* **CERO RED.**
🔴 **El `Unlicense` del conjunto de validación de SPDX NO cuenta en el numerador** (`Patrón 276`):
es un fichero de datos del propio corpus, no una concesión de un repositorio de viaje.
Falsador: residuo ≥ 5, o una sola regresión.

**`135-P3` — LA TABLA DE DESMENTIDO DE LAS 102 CELDAS, SIN BORRAR NADA.** *Bar: una tabla
**añadida** (append-only) que liste **las 102** con `fichero:línea`, lo que la celda publica y la
familia **leída del cuerpo**, y **cero borrados** en los ocho ficheros de contenido
(`git diff --numstat` con `0` en la columna de borrados para los ocho).* **CERO RED.**
🔑 Es la forma de ejecutar la nominación 4 de la 133 sin chocar con la regla de cero borrados:
**no se corrige la celda, se publica el desmentido.**
Falsador: menos de 102 filas, o un solo borrado.

**`135-P4` — LOS DENOMINADORES EN UN FICHERO VERSIONADO.** *Bar: un `compose/denominadores.py`
en el repositorio que imprima **todos** los denominadores que esta pasada publica (408, 396, 12,
102, 323, 51, 5, 8, 4) y que **cada número impreso coincida con el escrito en los ficheros**.*
**CERO RED.** Motivo medido por la 134: el sobre de la 133 citó **289 filas** y la 134 midió
**323** sobre ficheros sin cambios, porque la 133 lo contó con un `scratchpad/enum.py` **que no
está en el repositorio**. Falsador: un solo número que no cuadre.

**`135-P5` — REGULACIÓN LATAM PAÍS POR PAÍS, CON EL CANAL QUE ACABA DE FUNCIONAR.**
*Bar: una norma o proyecto de IA aplicable al sector viaje, **fechada y citada de dominio
oficial**, para **≥ 2 de Brasil / México / Chile**.* Canal: `allowed_domains` contra dominios
oficiales **antes** que cualquier consulta regional, que es lo que sacó 2 de 3 en APAC en la 134.
Falsador: ≤ 1 país con norma fechada y oficial.

**`135-P6` — ¿SE AGOTÓ EL CANAL GLOBAL DE REPOSITORIOS, O SÓLO ESTÁ SECO?** La 134 lo declaró
agotado y «que no se rellena». *Bar, predicción de SATURACIÓN: las 8 consultas mandadas
devuelven **0** repositorios de viaje nuevos para esta KB **con su fichero de concesión LEÍDO**.*
Falsador: **≥ 1**. 🔑 **Las dos salidas valen**: una refutación dice que el canal se rellena y que
hay que seguir consultándolo; un acierto dice que el presupuesto de búsqueda de las próximas
pasadas va a regulación y a lectura de cuerpos, no a descubrimiento.
🔴 **Y la cota exige la concesión LEÍDA: un repositorio nuevo con licencia de badge no cuenta**,
porque el campo `license` de la API ya salió mal 2 de 11 veces en esta flota, **las dos hacia lo
permisivo**.

**`135-P7` — LA ROTACIÓN, QUE ES UNA OBLIGACIÓN Y SE SELLA COMO COTA PORQUE HA FALLADO CINCO
VECES SEGUIDAS.** *Bar: al cerrar, `rotation.json` de `globant-kb` dice `next: 7`,
`last_industry: travel`, `last_updated: 2026-12-30`, el campo `travel` de
`noise_series_by_industry` dice **75**, y **`git ls-remote` confirma el commit en el remoto**.*
Falsador: cualquier otra cosa, incluido «commiteado pero no empujado», que es exactamente lo que
las cinco pasadas anteriores dejaron.

## Controles obligatorios antes de leer cualquier veredicto

1. `V6.autotest()` y los controles del articulado **tienen que pasar** antes de medir nada
   (`89-D2`: una aserción negativa sola no es un control — al lado tiene que pasar algo positivo).
2. Todo instrumento de esta pasada vive en **`compose/`**, no en el scratchpad (`134-M1`).
3. `curl -sI` es **403** en esta flota: se mide con `curl -s -o /dev/null -w '%{http_code}'`.
4. `gh api repos/{slug}` es **403**; `gh api search/repositories` y `raw.githubusercontent.com`
   funcionan.
5. Ningún número de este sobre se reescribe después. Si una población estaba mal contada, el
   error se publica en el marcador como defecto, **no se corrige aquí**.
