# Sobre sellado — pasada 154 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera búsqueda y de la primera sonda de red.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada154.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` (pasada 89, OTRO idioma, OTRA numeración, OTROS ids) ni de `media`.
Medidas en ESTE repositorio, con el comando al lado:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **153**
  (`git log --format=%s -1` → *«153: marcador - 3 ACIERTO 3 REFUTADA…»*). Esta es la **154**.
- rama de `gmilano/travel-kb` = **`main`** (`git ls-remote --symref origin HEAD` → `ref: refs/heads/main`).
- **NO hay `Makefile`** (`ls Makefile` → *No such file or directory*, re-medido esta pasada).
  `make gate` / `make accuse` / `make coverage180` son de **`media`**; invocarlos aquí sería un control
  **FABRICADO**.
- los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
  **16** (`grep -n '^## ' <f> | head -1`, re-medido esta pasada).
- los otros seis **APPEND al final**: `## Pasada 154 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 154) — titular` en
  `intel/trends.md`, con `###` numerados **desde el 24** (la 153 cerró en el 23) y cerrando con
  `### 🥇 NOMINACIONES PARA LA PASADA 155`.
- `intel/market.md`: `## Oportunidades por región — pasada 154 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, precedido de `## Tamaño de mercado —
  pasada 154 addendum` y seguido de `## Pasada 154 — lectura cruzada entre regiones` y
  `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local **359**, medido con
  `grep -ohE '^## Patrón [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`) y
  **`## Receta P154-{n}` por pasada** (máxima local `P153-3`).
- Ids de esta pasada: cotas **`154-Pn`**, defectos **`154-Dn`**, huecos **`154-Gn`**.
  **NO existen `154-Fn` ni `154-Rn`** — ésos son de `media`.
- Instrumentos en **`compose/code/p154-dos-canales/`**.

### Serie de ruido: `#94`, por continuidad y por PRESENCIA

Cabeza viva **`#93`**, contada por **PRESENCIA**: `#92` presente en **8 de 8** entregables, `#93` en
**8 de 8**, `#94` en **0 de 8**, `#95` en **0 de 8** (bucle sobre los ocho ficheros con
`grep -qiE "ruido .?#N([^0-9]|$)"`). Esta pasada consume **`#94`**, **un solo id presente en los ocho**,
no ocho ids.

🔴 **NO se publica desde el máximo del fichero** (la numeración `#245` de las pasadas 76–77 está
**ABANDONADA**). 🔴 **Tampoco desde `noise_series_next` de `rotation.json`, que vale `515` y es la serie
de `retail`**; ni desde el campo `travel` de `noise_series_by_industry`, que **sigue valiendo 23** —
**70 ids POR DEBAJO de la cabeza viva**, y **la 146 ya lo denunció y el campo no se corrigió**. Leerlo
solo habría re-emitido 70 ids ya en uso. Es la misma trampa que `gaming` (322 por debajo),
`enterprise` (30 por encima), `media` (568 por debajo) y `retail` (281 por debajo): **sexta medición.**

## Censo de población, hecho ANTES de sellar y con CERO red

- `repos/foundations.md`: **1.084 slugs** distintos con forma `github.com/<owner>/<repo>`
  (volcado en `compose/code/p154-dos-canales/poblacion154.txt`). **Coincide con el censo de la 153**:
  la cifra es reproducible y esta pasada no la hereda, la vuelve a contar.
- **Catálogo completo, los 8 entregables: 2.089 slugs distintos.** Es el padrón contra el que se
  comprueba todo candidato **ANTES de puntuarlo** (`153-D1`: *un hallazgo no verificado contra el propio
  catálogo es un recuerdo, no una medición*).
- Cuerpos cacheados en disco: **408** (`p150-concesion/cuerpos` 249 + `p151-ambito/cuerpos151` 4 +
  `p152-fecha/cuerpos152` 15 + `p152-fecha/cuerpos_nuevos` 10 + `p153-grafias/cuerpos153` 130).
  **`154-P4` y `154-P5` corren enteras sobre estos 408 y no tocan la red ni una vez.**

### La población de `154-P1`, contada y SELLADA aquí

Las **22 ausencias** que publicó la 153 están en `p153-grafias/muestra_resultado153.tsv` (`$7 ~ AUSENTE`).
Repartidas por el campo `license` de la API (`$4`), **contadas, no recordadas**:

```
19  SIN_SPDX
 1  NOASSERTION   nvaccess/nvda
 1  GPL-2.0       OpenCPN/OpenCPN
 1  BSD-2-Clause  Project-OSRM/osrm-backend
```

🔴 **El marcador de la 153 dice que la API «decía que había licencia en 4 de las 22». Su propio TSV dice
2** (SPDX real), **o 3 contando `NOASSERTION`, que no es una concesión sino la ausencia de una**.
**Ninguna lectura da 4.** Se sella la discrepancia ANTES de medir nada para que no se pueda recolocar
después. **No se arregla el número de la 153 en su marcador: los marcadores no se anotan.**

## Las seis cotas

### `154-P1` — La regla de DOS CANALES para toda ausencia (nominación 1, 🥇🥇🥇)

Dos mitades. **La (b) se sella contra mí mismo**, que es lo único que salvó la 153.

**(a) La regla quita exactamente las que la API contradice.** Regla nominada: *una ausencia sólo se
publica si `raw` da 404 en las grafías **Y** el campo `license` de la API dice `SIN_SPDX` o
`NOASSERTION`.* Aplicada a las 22 del censo de arriba, las publicables deben bajar a **20**, y las **2**
que se caen deben quedar NOMBRADAS: `OpenCPN/OpenCPN` (GPL-2.0) y `Project-OSRM/osrm-backend`
(BSD-2-Clause, **ya demostrada falsa en `153-D2`**, `LICENSE.TXT`, 1.297 B).
**ACIERTO si el número es 20 y las dos se nombran. REFUTADA con cualquier otro número.**

**(b) EL FALSADOR: ¿tiene la regla falsos negativos?** La regla sólo atrapa la ausencia que la API
**contradice**. No dice nada de las **19 `SIN_SPDX`**: si alguna de esas 19 sirve una concesión de
verdad, entonces la regla **publica ausencias falsas igual** y es **necesaria pero NO suficiente**.
Se barren **las 19 enteras** (no una muestra: la población cabe) con **las 18 grafías de `Patrón 343`
enmendado × la rama por defecto**, más el **canal del badge del README** y el **directorio `LICENSES/`**
de REUSE (quinto canal, `Patrón 331`).
**ACIERTO para (b) si ≥ 1 de las 19 sirve concesión** —lo que prueba la insuficiencia y obliga a un
tercer canal—. **REFUTADA si las 19 están limpias**, y entonces la regla ES suficiente sobre esta
población y eso es la buena noticia. **Las dos direcciones informan; ninguna es vacía.**

🔴 **Prohibido a mí mismo en esta cota:** contar `NOASSERTION` como «la API afirma concesión».
`NOASSERTION` **es** la ausencia; meterlo en el numerador es cómo se fabrica un «4 de 22».

### `154-P2` — `153-G1`: `OpenCPN` y `nvda` tras 27 grafías (nominación 4, 🥇🥇)

Los dos vivos, los dos con licencia según la API (`GPL-2.0`, `NOASSERTION`), **ninguna de 27 grafías en
200 en la rama por defecto**. Se prueban los canales que la 153 **no** probó en ellos: `LICENSES/`,
badge del README, `setup.py`/`pyproject.toml`/`package.json`, subdirectorios con licencia propia, y
**ramas distintas de la por defecto**.
**ACIERTO si ≥ 1 de los 2 queda resuelto con BYTES A LA VISTA** (ruta exacta + tamaño + familia leída),
**o demostrado que no concede en la raíz nombrando todos los canales probados.**
**REFUTADA si los dos siguen sin resolver.**

### `154-P3` — El canal obligado del prompt, en sus DOS mitades (continuación de `153-P5`)

**(a) Regional.** Las 4 consultas obligadas `AI travel {región} 2026 adoption regulation players`
(North America · EMEA · APAC · LATAM) devolvieron **0 slugs nuevos** 16 veces seguidas.
**ACIERTO si vuelven a devolver 0 slugs nuevos al catálogo de 2.089** (17ª saturación).
**REFUTADA si alguna devuelve ≥ 1 slug nuevo** — y entonces la saturación nunca fue tal.
**(b) Global.** Las 4 consultas globales obligadas.
**ACIERTO si ≥ 1 repositorio NUEVO AL CATÁLOGO se publica tras leer su concesión EN BYTES.**
**REFUTADA si 0.**
🔴 **Todo candidato se busca en los 2.089 ANTES de puntuarlo** (`153-D1`). 🔴 **Y un repositorio que no
sea de travel no se escribe en `agents/top.md` aunque traiga licencia verificada: `retail` 89 midió que
rellenar con una licencia verificada sigue siendo rellenar.**

### `154-P4` — Portar v4.1 al resto de la flota (nominación 5, 🥇) — **CERO RED**

`153-P4` midió que la ventana de versión sangraba a la concesión siguiente y que un detector de
`-or-later` sobre el fichero entero acierta **4 y falla 50** de 54. `lector_v3_150.py`, `censo151.py`,
`censo152.py` y `fechas152.py` **siguen con la lógica vieja**.
Se re-leen los **408 cuerpos en disco** con `lector_v4_1_153.py` y con el lector viejo, y se difieren.
**ACIERTO si se publica el número de cuerpos cuyo veredicto CAMBIA y cada cambio se verifica en los
bytes, con 0 regresiones en el control positivo. REFUTADA si hay ≥ 1 regresión** (un cuerpo que el
lector viejo acertaba y el nuevo falla) **que no se pueda explicar.**

### `154-P5` — Deduplicar el catálogo por CONTENIDO (nominación 2, 🥇🥇🥇) — **CERO RED**

Sobre los 408 cuerpos: agrupar por `sha256` del cuerpo de concesión.
🔴 **La trampa, escrita por la nominación y confirmada en `retail` `89-D4`: 45 repositorios pueden
compartir el texto verbatim de la GPL-3.0 sin ser el mismo repositorio.** Así que el bar **exige separar
los dos grupos**: (i) grupos cuyo cuerpo es un **texto estándar verbatim** —que NO son evidencia de nada—
y (ii) grupos cuyo cuerpo lleva **nombre propio** (titular del copyright, nombre del proyecto).
**ACIERTO si se publican los dos números por separado Y ≥ 1 grupo del tipo (ii) resulta ser un
renombrado o un duplicado real, nombrado. REFUTADA si 0 grupos del tipo (ii) resultan serlo**, o si el
número se publica sin separar los verbatim.

### `154-P6` — El control, leído ANTES que cualquier veredicto

**Positivo:** un slug que esta KB sabe que sirve concesión en una grafía conocida debe dar **200** y la
**familia correcta leída de los bytes**. **Negativo:** un slug que esta KB sabe muerto
(`pydevcasts/travelai`) debe dar **404 en las grafías Y 404 en el README en las dos ramas**.
**ACIERTO sólo si el positivo pasa Y el negativo pasa.** 🔴 **`153-D2` del `retail` 89: tres
aserciones negativas pasaron mientras el instrumento no leía NINGÚN fichero. Un control negativo sólo es
un control si algo POSITIVO pasa a su lado, en la misma corrida y con el mismo código.**

## Lo que esta pasada NO va a poder hacer, declarado antes de empezar

- **`144-G1`, undécima pasada:** la región vive en el **frontmatter** y no en la **fila**, así que el
  reparto regional no se puede agregar. **Es un cambio de esquema del compilador, no de esta KB.**
- **El bloqueo de rotación, decimocuarta vez:** la rama de esta sesión es
  **`claude/ecstatic-mccarthy-0rffv9`**, nombre nuevo otra vez. `origin/main` de `gmilano/globant-kb`
  lee **`"next": 6`**. **Hace falta rama fija o permiso sobre `main`: es permiso de escritura, no código.**
- **La licencia propia de `gmilano/travel-kb`, octogésima segunda pasada.** Decenas de miles de filas
  bajo **ninguna concesión**. **Decisión del dueño.**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)`** otra vez antes de poder publicar: el paso
  **sigue haciendo falta** y está presupuestado.

## Límites de fuente que se dan por medidos y se re-verifican en la corrida

- **FUNCIONA:** `gh api search/repositories`, `raw.githubusercontent.com` (incluido `README.md` como
  árbitro de existencia, `Patrón 356`), `WebSearch`.
- **NO FUNCIONA:** `gh api repos/{slug}` → **403**; `https://github.com/{slug}` por HTML → **403**.
- `curl -sI` **no está roto** (`Patrón 305`) pero se usa `-o /dev/null -w '%{http_code}'`.
- **El JSON de error `422` sale por STDOUT** (`152-D3`): se valida por **FORMA DE SLUG**, nunca con
  `[ -n "$api" ]`. **Desde la primera línea del instrumento.**
- **`grep -c` imprime `0` y sale con 1** (`retail` `89-D1`): nunca `$(grep -c … || echo 0)`.
- **`cd X && cmd &` pone en segundo plano la lista ENTERA** (`153-D3`): el `cd` ocurre en una subshell.
