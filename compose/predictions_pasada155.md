# Sobre sellado — pasada 155 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera búsqueda y de la primera sonda de red.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada155.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` (pasada 89, OTRO idioma, OTRA numeración, OTROS ids) ni de `media`.
Medidas en ESTE repositorio, con el comando al lado:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **154**
  (`ls compose/ | grep -o 'predictions_pasada[0-9]*' | grep -o '[0-9]*' | sort -n | tail -1` → `154`,
  y existe `compose/predictions_pasada154_scored.md`). Esta es la **155**.
- rama de `gmilano/travel-kb` = **`main`** (`git ls-remote --symref origin HEAD` → `ref: refs/heads/main`).
- **NO hay `Makefile`** (`ls Makefile` → *No such file or directory*, re-medido esta pasada).
  `make gate` / `make accuse` / `make coverage180` son de **`media`**; invocarlos aquí sería un control
  **FABRICADO**. **Tampoco hay `LICENSE`** (`ls LICENSE*` → nada): ver nominación 9 de la 154.
- los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
  **16** (`grep -n '^## ' <f> | head -1`, re-medido esta pasada).
- los otros seis **APPEND al final**: `## Pasada 155 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 155) — titular` en
  `intel/trends.md`, con `###` numerados **desde el 29** (la 154 cerró en el **28**, medido con
  `grep -nE '^### [0-9]+\.' intel/trends.md | tail -1`) y cerrando con
  `### 🥇 NOMINACIONES PARA LA PASADA 156`.
- `intel/market.md`: `## Oportunidades por región — pasada 155 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, precedido de `## Tamaño de mercado —
  pasada 155 addendum` y seguido de `## Pasada 155 — lectura cruzada entre regiones` y
  `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local **365**, medido con
  `grep -ohE '^## Patrón [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`) y
  **`## Receta P155-{n}` por pasada** (máxima local `P154-3`).
- Ids de esta pasada: cotas **`155-Pn`**, defectos **`155-Dn`**, huecos **`155-Gn`**.
  **NO existen `155-Fn` ni `155-Rn`** — ésos son de `media`.
- Instrumentos en **`compose/code/p155-caja-y-cabecera/`**.

### Serie de ruido: `#95`, por continuidad y por PRESENCIA

Cabeza viva **`#94`**, contada por **PRESENCIA**: `#93` presente en **8 de 8** entregables, `#94` en
**8 de 8**, `#95` en **0 de 8**, `#96` en **0 de 8** (bucle sobre los ocho ficheros con
`grep -qiE "ruido .?#N([^0-9]|$)"`). Esta pasada consume **`#95`**, **un solo id presente en los ocho**,
no ocho ids. La correspondencia medida es `pasada NN → #(NN-60)`, comprobada en las pasadas 150–154.

🔴 **NO se publica desde el máximo del fichero** (la numeración `#245` de las pasadas 76–77 está
**ABANDONADA**). 🔴 **Tampoco desde `noise_series_next` de `rotation.json`, que vale `515` y es la serie
de `retail`**; ni desde el campo `travel` de `noise_series_by_industry`, que **sigue valiendo 23** —
**71 ids POR DEBAJO de la cabeza viva `#94`**, y **la 146 y la 154 ya lo denunciaron y el campo no se
corrigió**. Leerlo solo habría re-emitido 71 ids ya en uso. Es la **séptima** industria/pasada que
encuentra esta trampa (gaming −322, enterprise +30, media −568, retail ×3, travel −71).

---

## Las seis cotas de esta pasada

Las cotas 1, 2 y 6 salen de las nominaciones de la 154 marcadas 🥇🥇🥇 y 🥇; las 3 y 4 de las marcadas
🥇🥇; la 5 es la medición regional obligada. **Las cotas 1 y 2 son CERO RED.**

### `155-P1` — Plegar el catálogo por CAJA y arreglar las 5 parejas en su línea

**Nominación 1 de la 154, `Patrón 365`.** Los slugs de GitHub resuelven sin distinguir mayúsculas, así
que las 5 parejas que la 154 **nombró con fichero y línea sin reescribir ninguna fila** son **un solo
repositorio contado dos veces**, cinco veces.

*Cota: editar las **10 grafías a una sola por repositorio** y re-censar. **ACIERTO si el censo
fundacional baja de 1.084 a 1.080** (`wc -l` sobre la población re-enumerada; la 154 midió que **4 de
las 5** viven dentro de `repos/foundations.md`) **Y el censo del catálogo de los 8 entregables baja en
exactamente 5** respecto de su valor pre-edición medido en la MISMA corrida, **Y** el falsador
`tolower | uniq -d` sobre la población plegada devuelve **sólo marcadores de posición** (o nada).*

**CERO RED.** 🔴 **Ojo: `OWNER/REPO` y `owner/repo` NO son slugs** cuando aparecen como plantilla —
`154-D3`. 🔴 **Control positivo obligatorio en la misma corrida:** un repositorio con **una sola
grafía** no puede cambiar de cuenta; si el censo baja más de 5, el instrumento está plegando lo que no
debe y el veredicto no vale.

### `155-P2` — La cabecera autoritativa manda sobre el apéndice (lector v4.2)

**Nominación 2 de la 154, `Patrón 363`**, medido en `nvaccess/nvda` con dos offsets: **71** (cabecera
propia) contra **48.643** (apéndice *«How to Apply These Terms»* del texto GPL verbatim). `Patrón 355`
—la ventana que la 153 introdujo para matar **50 falsos `-or-later` de 54**— **ciega al lector ante la
cabecera donde la versión SÍ está**.

*Cota: implementar en **v4.2** que una cabecera de **≤ 2.000 B** que declare «version N … or later» y se
declare autoritativa **gana al apéndice**, y **re-correr los cuerpos GPL verbatim de la 153 como
falsador EN LA MISMA CORRIDA**. **ACIERTO si `nvaccess/nvda` sale `GPL-2.0-or-later` Y los cuerpos
verbatim que la 153 dejó sin disparar siguen sin disparar (cero regresiones).***

**CERO RED.** El cuerpo está en disco:
`compose/code/p154-dos-canales/cuerpos154/nvaccess_nvda__master__copying.txt`.
🔴 **Sin el falsador de los verbatim al lado, este cambio resucita los 50 falsos que la 153 mató: no se
sella uno sin el otro.** 🔴 **Y si el falsador dispara aunque sea una vez, la cota es REFUTADA aunque
`nvda` salga bien**: un lector que acierta uno y rompe cincuenta es peor que el que no se tocó.

### `155-P3` — El canal de EMPAQUETADO da la RUTA; enumerar grafías no

**Nominación 3 de la 154.** Medido: `pyproject.toml:22` resolvió lo que **27 grafías** no pudieron
(`license = {file = "copying.txt"}`).

*Cota: barrer `pyproject.toml`, `setup.py`, `package.json`, `DESCRIPTION`, `Cargo.toml` y
`composer.json` sobre las **19 ausencias publicables** de `compose/code/p154-dos-canales/ausencias19.tsv`
y extraer **el campo de licencia o la RUTA que nombre**. **ACIERTO si ≥ 1 ausencia se cae con una ruta o
un campo leído EN BYTES.***

**RED acotada: 19 × 6 = 114 sondas** + controles. 🔴 **Dejar de añadir grafías de una en una: la 150,
151, 152, 153 y 154 lo han hecho (5→6→15→16→18→19) y la caja siempre gana.**
🔴 **El fichero se llama `ausencias19.tsv` y tiene 19 filas; la nominación de la 154 dice «20 ausencias
publicables». Se sella la cifra MEDIDA EN EL FICHERO (19), no la de la prosa.**

### `155-P4` — La concesión en SUBDIRECTORIO

**Nominación 4 de la 154, `Patrón 361`:** `OpenCPN` concede en `data/license.txt` y **ningún barrido de
raíz lo ve** (cuerpo en disco: `OpenCPN_OpenCPN__master__data_license.txt`).

*Cota: sobre las mismas 19 ausencias, probar `data/`, `doc/`, `docs/`, `legal/`, `licenses/` y `res/`
× las **4 grafías más frecuentes** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`).
**ACIERTO si ≥ 1 concede en subdirectorio.***

**RED acotada: 19 × 24 = 456 sondas.**

### `155-P5` — Las 4 consultas regionales obligadas, decimosexta medición

Las 4 consultas regionales del prompt (`AI {industry} {region} {year} adoption regulation players`)
han devuelto **0 slugs nuevos publicables quince veces seguidas**; las consultas con forma de
**GEOGRAFÍA** devolvieron 11 el mismo día y el mismo presupuesto (`152`).

*Cota: correr las **8 consultas obligadas** (4 globales + 4 regionales). **ACIERTO si las 4 REGIONALES
devuelven 0 slugs nuevos publicables** (decimosexta saturación). **REFUTADA si ≥ 1.***

🔴 **Control obligatorio en la misma corrida, antes de leer el veredicto:** las 4 consultas regionales
**sí tienen que devolver inteligencia de mercado por región** (regulación, players, adopción). *Un 0 de
slugs con 0 de inteligencia es un fallo del canal, no saturación* — y **un hueco regional se DECLARA**.

### `155-P6` — El árbitro de existencia es sensible a la CAJA

**Nominación 5 de la 154, `154-D5`:** `README.md` da **404** y `readme.md` da **200** en el mismo commit
de `nvda`. **`Patrón 356` declararía muerto un repositorio vivo.**

*Cota: re-correr el árbitro de existencia sobre los slugs que **este catálogo publica como MUERTOS**,
probando las **4 cajas de README** (`README.md`, `readme.md`, `Readme.md`, `README.rst`) × las 2 ramas.
**ACIERTO si ≥ 1 «muerto» del catálogo revive** con bytes leídos y guardados en disco.*

**RED acotada.** 🔴 **Control positivo al lado:** un slug vivo y conocido (`odoo/odoo`) tiene que dar
**200** por el mismo código, y el negativo (`pydevcasts/travelai`) **404 en las 4 cajas y las 2 ramas**.
**Sin el positivo, «0 revividos» es indistinguible de un instrumento roto** (`89-D2` de `retail`).

---

## Lo que esta pasada NO va a hacer, declarado por adelantado

- **`144-G1`** sigue abierto, **duodécima** pasada: la región vive en el **frontmatter** y no en la
  **fila**, así que las cuatro secciones regionales de `intel/market.md` **no se pueden agregar**. Es un
  **cambio de esquema del compilador**, no de esta KB. **No se intenta.**
- La **licencia propia de `gmilano/travel-kb`** — **octogésima tercera** pasada. **Decisión del dueño.**
- **No se añade ninguna grafía nueva al enumerador.** Las cotas 3 y 4 existen precisamente para
  sustituir esa costumbre por los canales de EMPAQUETADO y SUBDIRECTORIO.

## Lo que haría FALSA a esta pasada entera

1. Publicar una fila sin haber **leído los bytes** de su concesión (no el badge, no el campo `license`
   de la API, que lleva **cuatro mediciones y cuatro direcciones distintas**).
2. Escribir una cifra **a ojo** y no contarla con un comando (`154-D2`).
3. Dar un veredicto **negativo sin un control positivo en la misma corrida y con el mismo código**.
4. **Anotar este sobre** después de medir.
