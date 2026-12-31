# Sobre sellado — pasada 153 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera búsqueda y de la primera sonda de red.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada153.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` (pasada 89, OTRO idioma, OTRA numeración, OTROS ids) ni de `media`.
Medidas en ESTE repositorio, con el comando al lado:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **152**
  (`git log --format=%s -1` → *«152: marcador - 4 ACIERTO 1 REFUTADA 1 ACIERTO VACIO…»*). Esta es la **153**.
- rama de `gmilano/travel-kb` = **`main`** (`git ls-remote --symref origin HEAD` → `ref: refs/heads/main`).
- **NO hay `Makefile`** (`ls Makefile` → *No such file or directory*, re-medido esta pasada).
  `make gate` / `make accuse` / `make coverage180` son de **`media`**; invocarlos aquí sería un control
  **FABRICADO**.
- los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
  **16** (`grep -n '^## 2026-' <f> | head -1`, re-medido).
- los otros seis **APPEND al final**: `## Pasada 153 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 153) — titular` en
  `intel/trends.md`, cerrando con `### 🥇 NOMINACIONES PARA LA PASADA 154`.
- `intel/market.md`: `## Oportunidades por región — pasada 153 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, precedido de `## Tamaño de mercado —
  pasada 153 addendum` y seguido de `## Pasada 153 — lectura cruzada entre regiones` y
  `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local **353**, medido con
  `grep -ohE '^## Patrón [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`) y
  **`## Receta P153-{n}` por pasada** (máxima local `P152-3`).
- Ids de esta pasada: cotas **`153-Pn`**, defectos **`153-Dn`**, huecos **`153-Gn`**.
  **NO existen `153-Fn` ni `153-Rn`** — ésos son de `media`.
- Instrumentos en **`compose/code/p153-grafias/`**.

### Serie de ruido: `#93`, por continuidad y por PRESENCIA

Cabeza viva **`#92`**, contada por **PRESENCIA**: `#91` presente en **8 de 8** entregables, `#92` en
**8 de 8**, `#93` en **0 de 8** (bucle sobre los ocho ficheros con
`grep -qiE "ruido #N([^0-9]|$)"`). Esta pasada consume **`#93`**, **un solo id presente en los ocho**,
no ocho ids.

🔴 **NO se publica desde el máximo del fichero** (la numeración `#245` de las pasadas 76–77 está
**ABANDONADA**). 🔴 **Tampoco desde `noise_series_next` de `rotation.json`, que vale `515` y es la serie
de `retail`**; ni desde el campo `travel` de `noise_series_by_industry`, que vale **23** — **69 ids POR
DEBAJO de la cabeza viva**. Leerlo solo habría re-emitido 69 ids ya en uso. Es la misma trampa que
`gaming` (322 por debajo), `enterprise` (30 por encima), `media` (568 por debajo) y `retail` (281 por
debajo): **es la quinta industria que la encuentra.**

## Censo de población, hecho ANTES de sellar y con CERO red

`repos/foundations.md` tiene **1.084 slugs distintos** con forma `github.com/<owner>/<repo>`
(`re.findall`, deduplicado, ordenado; volcado en `compose/code/p153-grafias/poblacion153.txt`).
🔴 **La nominación 2 de la 152 decía «1.073». Son 1.084**: la propia 152 publicó filas nuevas después de
contar. **La cifra heredada de una nominación es un dato viejo, no un dato.**

**Muestra de esta pasada: `random.Random(153).sample(poblacion_ordenada, 150)`.** La semilla es **153**,
la población es el fichero volcado arriba, y el orden es `sorted()`. 🔴 **Es ALEATORIA a propósito:**
`152-D7` selló como población *el primer centenar alfabético* (`0chu0/…` → `JSOS-SA/…`), que por
construcción no podía contener el único slug que esta KB sabía muerto. **Un tramo no es una muestra.**

Cuerpos cacheados disponibles para las cotas de CERO RED: **249** en `compose/code/p150-concesion/cuerpos`
+ **15** en `compose/code/p152-fecha/cuerpos152` + **10** en `compose/code/p152-fecha/cuerpos_nuevos`
= **274**. El `LICENSE` de `OpenTripPlanner` (**2.195 B**, ramas `master` y `dev-2.x`) **ya está cacheado**,
así que `153-P4` no toca la red ni una vez.

## Las seis cotas

### `153-P1` — La grafía 16 (`license.txt`) y la 17 (`licence.txt`)

Nominación 1 de la 152. `Patrón 343` lista **15** grafías y `license.txt` **no está** (medido en
`cachea152.sh`: `GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.txt License
License.md license license.md LICENSE-MIT MIT-LICENSE Licence NOTICE"`).

**Bar: sobre los 150 muestreados, ¿aparece algún cuerpo que se sirva SÓLO en `license.txt` o
`licence.txt` — es decir, las 15 de `Patrón 343` dan 404 y la 16 ó la 17 da 200?**
**ACIERTO si ≥ 1. REFUTADA si 0.**

🔴 **`Kamra-PMS/kamra-pms` NO CUENTA**: ya está medido en `152-D4`. La cota pide un caso **nuevo**.

### `153-P2` — `default_branch` de la API, y si de verdad cambia algo

Nominación 2 de la 152. `search/repositories` devuelve `default_branch` gratis y esta KB nunca lo usó.
Dos preguntas, y **la segunda es la que puede refutar**:

**(a) ¿Cuántos de los 150 tienen `default_branch` ∉ {`main`, `master`}?** Se publica el número.
**(b) ¿Aparece algún cuerpo en `default_branch` que NO aparezca ni en `main` ni en `master`?**

**ACIERTO si se publica (a) Y además (b) ≥ 1. REFUTADA si (b) = 0** — en cuyo caso la rama por defecto
es **cosmética** para esta KB y hay que decirlo con el número delante.

🔴 **Aviso sellado contra mi propio sesgo:** en `152-D5` supuse que la rama explicaba la ausencia de
Kamra **y era la grafía**; para OTP el fichero es **byte-idéntico** en `master` y en `dev-2.x`.
**La hipótesis cara fue la correcta y la barata fue la mía.**

### `153-P3` — La tasa de `422` transitorio, CON verificación de clases

Nominación 3 de la 152 (`152-D3`, `Patrón 350`). Cada slug de los 150 se lee **tres veces** en
`search/repositories`, validando por **FORMA DE SLUG** y no por `[ -n "$api" ]` (el error 422 sale por
**stdout**).

**Bar, en dos mitades, y las dos tienen que cumplirse:**
- **(a)** se publica con un número la tasa de `422` transitorio: de los que dan `422` en la primera
  lectura, cuántos resuelven en la segunda o la tercera.
- **(b)** 🔴 **se verifica A MANO ≥ 1 miembro de CADA clase emitida** (`INDEXADO`, `MOVIDO`, `NO_ESTA`)
  y la clasificación resulta **correcta**.

**ACIERTO sólo si (a) y (b). REFUTADA si alguna clase verificada está mal.**

🔑 **(b) existe por `Patrón 353`, que esta pasada se aplica a sí misma:** `152-P5` cumplió un bar que
pedía **SEPARAR** clases con **3 de 5 clasificaciones falsas**. Un bar de clasificación sin bar de
verificación al lado es un bar que no puede fallar.

### `153-P4` — v4.1 resuelve la versión desde la concesión CORRECTA · **CERO RED**

Nominación 5 de la 152 (`152-D6`). El `LICENSE` de `OpenTripPlanner` dice *«Lesser General Public
License … either version 3 … or (at your option) any later version»* y **v4 devuelve `LGPL-2.1`**,
porque la ventana de ±300 caracteres **abarca una SEGUNDA concesión** (obra Apache-2.0 incorporada,
línea 23 del cuerpo).

**Bar: v4.1 devuelve `LGPL-3.0-or-later` para OTP CON 0 REGRESIONES sobre los 274 cuerpos cacheados.**
**ACIERTO si ambas. REFUTADA si hay ≥ 1 regresión, aunque OTP salga bien.**

### `153-P5` — El canal obligado: regionales contra geografía, decimosexta vez

Las 4 consultas regionales obligadas llevan **15 pasadas devolviendo 0 slugs**; la 151 explicó por qué
(piden *«players»*, y players son **empresas**, que no tienen repositorio: desajuste de categoría escrito
en el propio prompt) y la 152 midió **0 regionales contra 11 por geografía**.

**Bar: (a) las 4 regionales devuelven `0` slugs nuevos — ACIERTO si 0, REFUTADA si ≥ 1.
(b) las consultas de GEOGRAFÍA devuelven ≥ 3 slugs nuevos publicables.**
Se puntúan **por separado**: si (a) se refuta, es una **buena** noticia y hay que escribirla como tal.

🔴 **Un slug nuevo con licencia verificada que NO es de travel es relleno igual.** La 89 de `retail`
rechazó dos repos de 82.891★ y 18.488★ por esto. **El rechazo se declara con su motivo.**

### `153-P6` — Controles, DENTRO de la corrida que produce el número

`143-D2`: un control que no atraviesa la ruta que produce el número no es un control.
`152-D2`: un instrumento roto devuelve *«cero contradicciones»*, el número más halagador posible.

- **Positivo:** `odoo/odoo` tiene que dar ≥ 1 grafía en 200 y resolver `LGPL-3.0` por bytes.
- **Negativo:** un slug inventado tiene que dar **404 en las 17 grafías** y **`NO_ESTA`** en los 3 canales.
- **De instrumento:** cada script imprime su `stderr` y su código de salida; **`grep -c` imprime `0` y
  sale con 1** (`89-D1`, `152-D9`), así que **ninguna cadena `&&` cuelga de un `grep -c`**.

**ACIERTO si los tres controles corren y aciertan EN LA MISMA CORRIDA que produce los números.**

## Lo que esta pasada NO va a hacer, dicho antes

- **No** va a cerrar `144-G1` (la región vive en el frontmatter y no en la fila): **es un cambio de
  esquema del compilador**, no un instrumento. Décima pasada que se declara.
- **No** va a arbitrar `152-G3` (`422` + `raw` 200 no demuestra renombrado): desde este entorno
  `https://github.com/<slug>` da **403 incluso para repos vivos** — es el proxy, no el repositorio.
- **No** va a resolver la licencia propia de `gmilano/travel-kb`: **decisión del dueño**, 81ª pasada.
