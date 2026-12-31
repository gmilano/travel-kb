# Sobre sellado — pasada 149 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera búsqueda y de la primera sonda de población.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada149.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` ni de `media`. Medidas en ESTE repositorio, con el comando al lado:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **148** (`git log --format=%s -1` → *«148:
  marcador - 3 ACIERTO 3 REFUTADA…»*).
- rama de `gmilano/travel-kb` = **`main`** (`git ls-remote --symref origin HEAD` → `ref: refs/heads/main`).
- **NO hay `Makefile`** (`ls Makefile` → *No such file or directory*). `make gate` / `make accuse` son de
  `media`; invocarlos aquí sería un control **FABRICADO**.
- los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
  **16** (`grep -n '^## 2026-' <f> | head -1`).
- los otros seis **APPEND al final**: `## Pasada 149 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 149) — titular` en
  `intel/trends.md`, cerrando con `### 🥇 NOMINACIONES PARA LA PASADA 150`.
- `intel/market.md`: `## Oportunidades por región — pasada 149 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, precedido de `## Tamaño de mercado —
  pasada 149 addendum` y seguido de `## Pasada 149 — lectura cruzada entre regiones` y
  `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local **328**) y
  **`## Receta P149-{n}` por pasada** (máxima local `P148-3`).
- Ids de esta pasada: cotas **`149-Pn`**, defectos **`149-Dn`**, huecos **`149-Gn`**.
- Instrumentos en **`compose/code/p149-matriz/`**.

### Serie de ruido: `#89`, por continuidad y por PRESENCIA

Cabeza viva **`#88`**, medida con el extractor **con rango** (`ruido #[0-9]+(–#[0-9]+)?`) y contada por
**PRESENCIA**: **presente en los 8 entregables** (`grep -cE 'ruido #88([^0-9]|$)'` ≥ 1 en los ocho, por
primera vez en esta KB; la 148 cerró el hueco de `compose/patterns.md`). Esta pasada consume **`#89`**.

🔴 **NO se publica desde el máximo del fichero.** El máximo bajo etiqueta en los dos `trending.md` sigue
siendo **`#245`** y en `intel/trends.md` **`#207`**: numeración **ABANDONADA** de las pasadas 76–77. Leer
el máximo habría saltado 156 ids. Tampoco desde el campo de flota de `rotation.json`, que sigue diciendo
**`23`**, **65 ids por debajo de `#88`**.
**Convención de `travel` re-confirmada (`139-D1`): ids por PASADA, repetidos en cada fichero que la pasada
toca — no uno por fichero, que es `retail`.**

## Batería de controles de canal, corrida ANTES del sello y declarada aquí

| # | canal | resultado | consecuencia para esta pasada |
|---|---|---|---|
| C1 | `git ls-remote --symref` | `refs/heads/main` | rama de push resuelta, no supuesta |
| C2 | `ls Makefile` | ausente | ningún `make` se invoca |
| C3 | `grep -n '^## 2026-'` | 17 / 16 | los dos `trending.md` PREPEND ahí |
| C4 | extractor de ruido con rango, por presencia | `#88` en **8/8** | cabeza = `#88` ⇒ consume `#89` |
| C5 | `gh api search/repositories` | **200**, `total_count=5.919` | **VIVO**: da `default_branch`, `license.spdx_id`, `stargazers_count`, `pushed_at` |
| C6 | `raw.githubusercontent.com` | POS **200** / NEG **404** | canal de concesión en bytes, con control negativo al lado |
| C7 | `curl` a `www.sernatur.cl` | **403 `connect_rejected`** | 🔴 **fuera de la política de red de esta sesión, igual que en la 148** |

🔴 **C7 vuelve a cerrar la nominación 6 antes de poder sellarla.** El hueco `148-G1` (Chile) pedía *«una
fuente primaria de Sernatur o del sitio oficial»*. **Ese canal no existe en esta sesión**: el cliente HTTP
rebota contra la política de red, no contra el sitio. **Sellar esa cota sería sellar un instrumento que no
puede correr**, así que NO se sella y el hueco se re-declara con su causa medida — que es exactamente la
disciplina que `Patrón 301` dejó escrita tras el desastre de la 143.

## Censo pre-sello, CERO RED, declarado en vez de escondido

Para dimensionar la nominación 1 se corrió un censo **local** sobre los ocho entregables (`censo.py`,
sin una sola petición de red), **antes** de escribir las cotas:

- **2.066** slugs distintos de `github.com` citados en los ocho ficheros.
- **3.331** filas de tabla que llevan slug **y** al menos dos celdas.
- **1.083** slugs con **celda de familia de licencia** publicada — ésta es la población de `149-P1`.
- **31** slugs con **más de una familia distinta registrada** en la KB (contradicción interna ya visible
  sin red).
- Reparto: `MIT` 569 · `Apache-2.0` 256 · `GPL-3.0` 72 · `AGPL-3.0` 62 · `CC-BY-4.0` 21 ·
  `BSD-3-Clause` 18 · `GPL-2.0` 18 · `LGPL-3.0` 14 · `ISC` 14 · `MPL-2.0` 10 · `PolyForm` 8.

**El censo no toca ninguna cota: ninguna cota de abajo predice un recuento de celdas, todas predicen el
resultado de LEER LOS BYTES**, que es lo único que el censo no puede saber.

## Contaminación declarada del control C5

`C5` corrió con `per_page=2` sobre la aguja `itinerary planner travel` y por tanto **vio 1 item**
(`adl1995/trip-planner`, `BSD-2-Clause`, 373★, `master`, `pushed_at` 2024-02-26). **Ese slug ya está
publicado en esta KB.** Se declara en vez de esconderse: no determina ninguna de las tasas de abajo.

---

# COTAS SELLADAS

## `149-P1` — la matriz de las DOS DIRECCIONES sobre la KB entera (nominación 1, 🥇🥇🥇)

**Pregunta:** cuando esta KB publica una familia de licencia equivocada, ¿se equivoca en las **dos**
direcciones, o el error tiene un solo signo?
**Bar:** sobre una muestra **determinista** de la población censada, ¿salen **no vacías las dos** columnas
—celdas publicadas **más permisivas** que los bytes, y celdas publicadas **más restrictivas** que los
bytes?

- **Población:** los **1.083** slugs con celda de familia (censo de arriba, `pairs.tsv`).
- **Muestra sellada:** **cada cuarto slug** de la lista ordenada (`sort -u`), es decir
  `NR % 4 == 1` ⇒ **271 slugs**. Determinista y reproducible; sin aleatoriedad sin semilla.
- **Lectura de bytes:** `lector_v2_148.sh`'s `fam_of()` **sin cambiar el vocabulario** (es el arreglo ya
  probado 6/6 que la nominación 8 pide correr), sobre las grafías **`LICENSE`, `LICENSE.md`,
  `LICENSE.txt`** en las ramas **`main`** y **`master`**. 🔴 **Esta poda a 3 grafías es una DECISIÓN, no un
  descuido: `148-D7` midió que 8 de 10 grafías pagaron cero, y `149-P5` existe para medir lo que la poda
  cuesta. Se sella la poda Y su falsador en la misma pasada.**
- **Escalera sellada de permisividad** (rango 0 = más permisivo): `0` CC0, Unlicense · `1` MIT, ISC, BSD,
  Apache · `2` MPL, EUPL, CC-BY · `3` LGPL · `4` GPL · `5` AGPL, SSPL · `6` PolyForm, BSL, Elastic,
  no-comercial · `7` Proprietary, SIN-CONCESION.
- **Dirección:** `rango(registrado) < rango(leído)` ⇒ **la KB publicó MÁS PERMISIVO de lo que dicen los
  bytes** (columna peligrosa). `rango(registrado) > rango(leído)` ⇒ **MÁS RESTRICTIVO** (columna que
  pierde oportunidad). Las celdas donde no hay concesión legible **no entran en ninguna columna**: son
  `149-P3`.
- **ACIERTO** si **las dos** columnas salen **≥ 1**. **REFUTADA** si **cualquiera** sale en **0** —
  porque entonces el error es de un solo signo y `Patrón 322` **no se generaliza a esta KB**.
- **Controles obligatorios, los tres antes de leer el veredicto:** positivo
  `caiofelipe04/Roteiro-de-Viagem` (debe leer familia MIT); negativo `inventado/no-existe-9999` (debe dar
  404 en las 3 grafías × 2 ramas); **negativo-con-positivo-al-lado** `ticiacruzcosta/planejador-viagem`
  (la 147 y la 148 lo midieron sin concesión: debe seguir sin ella). 🔑 **`89-D2` de `retail`: una
  aserción negativa sola no es un control.**
- **RED:** hasta ~1.600 sondas.

## `149-P2` — ¿el sesgo de `stars` es de `travel` o de la FLOTA? (nominación 2, 🥇🥇🥇)

**Pregunta:** el hallazgo bueno de la 148 —**`stars` no ordena por calidad donde el techo son 4★, ordena
por antigüedad**— ¿vale fuera de `travel`?
**Bar:** en una aguja castellana de **otra** industria, **`gestion de inventario`**, enumerada por
`updated` y por `stars` (30 + 30, `gh api search/repositories`): ¿el **techo de estrellas** de la
población por `updated` es **< 10** **Y** la **mediana de `pushed_at`** del lote por `stars` es **≥ 2
años** más vieja que la del lote por `updated`?

- **ACIERTO** si **las dos** condiciones se cumplen. **REFUTADA** si cualquiera falla.
- 🔴 **Obligación sellada: los repositorios que devuelva esta cota NO SE PUBLICAN como filas de `travel`.**
  No son de esta industria. **Rellenar las tablas con ellos sería exactamente el relleno que la obligación
  de la 147 prohíbe.** El resultado va a `intel/trends.md` como hallazgo **de método**, no de catálogo.
- **RED:** 2 consultas.

## `149-P3` — partir el residuo en dos clases (nominación 3, 🥇🥇)

**Pregunta:** las celdas que esta KB publica como «sin familia» / «desconocida», ¿son **ignorancia** o son
**prohibición leída**?
**Bar:** de los slugs de la muestra de `149-P1` que **no** devuelven concesión legible, ¿qué fracción el
lector v2 clasifica como **`SIN-CONCESION (reservados)`** —es decir, **hay fichero y dice que NO**— contra
**`NINGUNA`** —no hay fichero en ninguna grafía ni rama?

- **ACIERTO** si **≥ 10 %** del residuo sale como **`SIN-CONCESION` leída**. **REFUTADA** si **< 10 %**.
- 🔑 **El bar es deliberadamente BAJO y el sello dice por qué: `148` encontró 2 de 2 en una muestra
  diminuta y un bar alto sobre N=2 sería sellar una anécdota. Aquí la pregunta es si la clase EXISTE a
  escala, no cuán grande es.**
- 🔴 **Y el residuo de esta cota NO es el de `149-P1`: aquí entran sólo los que la poda de 3 grafías dejó
  sin fichero, así que `149-P5` puede mover este denominador. Se declara antes de medir.**
- **RED:** cero adicional (reusa las sondas de `149-P1`).

## `149-P4` — el canal WhatsApp del comprador público de LATAM (nominación 4, 🥇🥇)

**Pregunta:** de los asistentes turísticos nacionales de LATAM, ¿cuántos usan **WhatsApp como canal
primario**?
**Bar:** de los **6 países con asistente CONFIRMADO en la 148** —**Perú, México, Colombia, Costa Rica,
Brasil, República Dominicana**— ¿para cuántos `WebSearch` **reporta WhatsApp como canal disponible** del
asistente oficial?

🔴 **Los dos sustantivos son distintos y el sello lo dice antes de medir: la pregunta dice *canal
primario*, el bar dice *canal disponible reportado*.** No hay canal de sonda a los sitios (`C7`), así que
**este bar no puede establecer primacía** y no se le permite afirmarla. **Se sella igual porque cambia la
arquitectura del entregable —un agente que entra por WhatsApp no es el mismo producto que uno que entra
por web— y porque un hueco informado es información mientras el silencio parece cobertura.**

- **ACIERTO** si **≥ 3 de 6**. **REFUTADA** si **≤ 2**.
- **Lo ya sabido y declarado antes de medir:** la 148 ya publicó WhatsApp para **ColombIA** (Colombia,
  nacional) y para **Balam** (México, **Chiapas — subnacional, NO cuenta para este bar**). Arrancar
  contando los dos como aciertos sería contar la celda que vine a medir.
- **RED:** hasta 6 consultas.

## `149-P5` — lo que cuesta podar (falsador de `148-D7`, en la MISMA pasada que la poda)

**Pregunta:** las **8 grafías que la 148 midió a cero**, ¿pagan algo sobre una población **5× mayor y
mucho más diversa** que la lusófona?
**Bar:** sobre los slugs de la muestra de `149-P1` que salgan **`NINGUNA`** con 3 grafías × 2 ramas, se
re-sondean **`LICENCE`, `COPYING`, `LICENSE-MIT`** (las tres que `retail` `89-D9` y la historia de esta KB
señalan como las que sí aparecen). ¿Aparece **alguna** concesión?

- **ACIERTO** con **≥ 1** concesión recuperada ⇒ 🔴 **la poda de `148-D7` es INCORRECTA y se retira.**
- **REFUTADA** con **0** ⇒ la poda queda justificada **para esta población** y se dice con ese alcance.
- 🔑 **`89-D9` de `retail` costó dos repositorios Apache-2.0 publicados como «sin licencia» por sondar
  cuatro grafías. Esta cota es esa lección convertida en falsador en vez de en recuerdo.**
- **RED:** hasta ~3 sondas por slug residual.

## `149-P6` — el canal obligado, tramo REGIONAL

Las **4 consultas regionales** del prompt de ingesta (`AI travel {región} 2026 adoption regulation
players`) devuelven **0 slugs NUEVOS de `github.com`** (nuevos = no presentes ya en los ocho entregables,
medido con `grep -rilF` y con control de novedad al lado).
- **ACIERTO** en **0**. **REFUTADA** con **≥ 1**.
- **Control de novedad obligatorio:** un slug inventado (`zzz-no-existe-jamas-9999/xyz`) debe dar **0**
  ficheros en `grep -rlF`. **Sin él, un cero no se distingue de un `grep` roto** (`148-D6`).

## `149-P7` — el canal obligado, tramo GLOBAL

Las **4 consultas globales** del prompt devuelven **≥ 1** repositorio **NUEVO** que supere el filtro de
esta KB (existe por `search/repositories`, en dominio, y con **concesión leída en bytes**).
- **ACIERTO** con ≥ 1. **REFUTADA** en **0** — que sería la **quinta** pasada de doble cero y la
  **segunda** por redundancia (`Patrón 328`).
- 🔴 **Obligación sellada:** un repositorio que venga de una consulta global **no se mezcla** con la
  población de `149-P1` para inflar ninguna de las dos cuentas.

---

## Obligaciones de esta pasada (se cumplen aunque las cotas fallen)

1. **Ninguna fila sin URL real, licencia leída y descripción propia.** Cero filas de ejemplo, cero
   cabeceras publicadas como datos.
2. **Toda celda de ausencia lleva su fecha de lectura** (`Receta P142-2`).
3. **Ninguna referencia nueva en forma `fichero:línea`** (`Patrón 319`): slug + contenido.
4. **Las cuatro regiones se escriben las cuatro**, y si una no da nada se dice que no dio nada.
5. **Ninguna cifra se convierte en tasa si el numerador y el denominador son de objetos distintos**
   (`146-D2` / `Patrón 315`).
6. **El bloqueo de rotación se mide, no se narra**: se lee `origin/main` de `gmilano/globant-kb` y se
   publica el valor leído.
7. 🔴 **Las filas que `149-P1` encuentre mal publicadas SE CORRIGEN en su sitio, con la celda vieja
   citada.** Es la primera pasada de esta KB que puede descubrir filas MAL PUBLICADAS y no sólo filas que
   faltan: **encontrarlas y no arreglarlas sería peor que no buscarlas.**
