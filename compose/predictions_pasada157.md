# Sobre sellado — pasada 157 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera búsqueda y de la primera sonda de red de contenido.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada157.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` (pasada 89, OTRO idioma, OTROS ids) ni de `media`. Medidas en ESTE repositorio,
en esta pasada, **sin confiar en la prosa del sobre de la 156** — y una de ellas salió distinta:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **156**
  (`ls compose/ | grep -o 'predictions_pasada[0-9]*' | grep -o '[0-9]*' | sort -n | tail -1` → `156`,
  y existe `compose/predictions_pasada156_scored.md`). Ésta es la **157**.
- rama de `gmilano/travel-kb` = **`main`** (`git ls-remote --symref origin HEAD`). **Declarado: ésta es
  la ÚNICA llamada de red anterior al sello, y es de convención, no de contenido.**
- **NO hay `Makefile`** (`ls Makefile` → *No such file or directory*, re-medido). `make gate` /
  `make accuse` / `make coverage180` son de **`media`**: invocarlos aquí sería un control **FABRICADO**.
  **Tampoco hay `LICENSE`** (`ls LICENSE*` → nada) — nominación 7, octogésima quinta pasada.
- los dos `trending.md` **PREPEND**: `agents/trending.md` línea **17**, `repos/trending.md` línea **16**
  (`grep -n '^## ' <f> | head -1`, re-medido).
- los otros seis **APPEND al final**: `## Pasada 157 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 157) — titular` en
  `intel/trends.md`, con `###` numerados **desde el 41** (la 156 cerró en el **40**, medido con
  `grep -nE '^### [0-9]+\.' intel/trends.md | tail -1`) y cerrando con
  `### 🥇 NOMINACIONES PARA LA PASADA 158`.
- `intel/market.md`: `## Oportunidades por región — pasada 157 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, precedido de `## Tamaño de mercado —
  pasada 157 addendum` y seguido de `## Pasada 157 — lectura cruzada entre regiones` y
  `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** y **`## Receta P157-{n}` por pasada**
  (máxima local `P156-3`).
  🔴 **CORRECCIÓN DE CONVENCIÓN MEDIDA: el sobre de la 156 escribió «máximo local 371 ⇒ abre en 372».
  El máximo local HOY es `375`** (`grep -ohE '^## Patrón [0-9]+' compose/patterns.md | grep -oE '[0-9]+'
  | sort -n | tail -1` → **375**), porque la 156 publicó `372`–`375`. **Esta pasada abre en `376`.**
  Copiar la cifra de la prosa del sobre anterior en vez de re-medirla habría **re-emitido cuatro ids de
  patrón ya usados** — exactamente la trampa de la serie de ruido, en otro contador.
- Ids: cotas **`157-Pn`**, defectos **`157-Dn`**, huecos **`157-Gn`**. **NO existen `157-Fn` ni
  `157-Rn`** — ésos son de `media`.
- Instrumentos en **`compose/code/p157-ausencia/`**.

### Serie de ruido: `#97`, por PRESENCIA

Cabeza viva **`#96`**, contada por **PRESENCIA** sobre los ocho entregables con
`grep -qiE "ruido .?#N([^0-9]|$)"`: `#94` **8/8**, `#95` **8/8**, `#96` **8/8**, `#97` **0/8**,
`#98` **0/8**. Esta pasada consume **`#97`**, **un solo id presente en los ocho**, no ocho ids.
La correspondencia `pasada NN → #(NN−60)` se cumple otra vez: **157 − 60 = 97**.

🔴 **NO se publica desde el máximo del fichero** (`#245` de las pasadas 76–77 está **ABANDONADA**), **ni
desde `noise_series_next`** de `rotation.json` (vale `515`, es la serie de `retail`), **ni desde el campo
`travel`**, que **SIGUE VALIENDO 23** — **73 ids por debajo de la cabeza viva**. Ver `157-P1`.

---

## Cotas

### `157-P1` — CERO RED. El arreglo de rotación de la 156 tampoco existe (nominación 8)

**Observación PRE-SELLO, declarada para que la cota no sea vacua:** ya leí `rotation.json` de
`gmilano/globant-kb` al abrir la pasada y el campo `travel` vale **`23`**, `next` vale **`6`** y
`last_industry` vale **`retail`**. Eso NO es la cota; es el punto de partida.

**Lo que NO he mirado todavía y es la cota:** el **historial** de ese fichero.

*Cota: `git log --oneline -- rotation.json` en `gmilano/globant-kb` **no contiene ninguna entrada de la
pasada 156 de `travel`**, de modo que la frase de la 156 «**esta pasada lo corrige a 96 y LO VERIFICA
LEYENDO EL REMOTO**» es falsa en los mismos términos en que lo fue la de la 155, y van **TRES pasadas
seguidas**.*

- **ACIERTO** si la última entrada del log sigue siendo la de `retail` y no hay commit de la 156.
- **REFUTADA** si el commit de la 156 **sí existe** — y entonces la historia es otra y más interesante:
  el commit existió y algo lo revirtió o lo pisó, y hay que ir a buscar qué.

🔴 **Compromiso de esta pasada, verificable por la 158:** el commit de rotación de la 157 se verifica
**leyendo el remoto después del push** (`git ls-remote` + releer el campo), y el marcador cita el sha.
**Si no se puede, se escribe que no se pudo. No se marca `✅ CERRADA` sin sha.**

### `157-P2` — CERO RED. Afirmaciones de ausencia que el propio fichero desmiente (nominación 1)

La 156 dejó un hallazgo con consecuencia no recogida: la fila `repos/foundations.md:11297` afirma
*«No aparecen en NINGÚN entregable | 18 | …»* y los 18 están publicados **en ese mismo fichero**. La
pregunta de esta pasada no es ésa —ya está contestada— sino **si hay MÁS**.

*Cota: recorriendo los ocho entregables con el censo arreglado (que acepta `https://github.com/‹o›/‹r›`
**y** `` `github.com/‹o›/‹r›` `` desnudo, `156-D2`), aparecen **≥ 3 filas publicadas** que afirman una
ausencia, un «no aparece», un «ningún entregable» o un «sin fila» **sobre un slug que el propio corpus de
los ocho publica**. ACIERTO si ≥ 3 y tras la corrección quedan **0**.*

🔴 **Trampa declarada antes de medir:** el propio texto que DOCUMENTA el error contiene los slugs, así que
el instrumento se contará a sí mismo. **Hay que excluir las líneas de narrativa de la 156 y de ésta, y
decir cuántas se excluyeron.** Es `152` y es la corrección `d2b826a` de la 156: documentar la ceguera
reintroduce la ceguera.

### `157-P3` — RED. Una sola afirmación de canonicidad para OTAIP (nominación 2)

`repos/trending.md:885` y `agents/top.md:6550` dicen lo contrario sobre el mismo repositorio.

*Cota: la grafía canónica se resuelve con `search/repositories` (`full_name`, `fork`, `created_at`) y
`git ls-remote --symref`, se escribe en UNA fila y se RETIRA la otra. ACIERTO si al cerrar la pasada
`grep` de afirmaciones de canonicidad contradictorias sobre OTAIP = **0** y la tercera grafía
`shakguru/otaip` queda **registrada o explícitamente declarada como no registrada, con motivo**.*

### `157-P4` — RED. La grafía británica CON extensión, barrida sobre las ausencias (nominación 3)

`trainline-eu/stations` concede en **`LICENCE.txt`** y la sonda de 5 grafías de la 156 no la vio;
`retail` compró esta lección en `89-D9` y `travel` la volvió a pagar en `156-D5`.

*Cota: re-sondear los slugs que esta KB publica como **sin concesión** / **ausencia**, con
`LICENCE.txt`, `LICENCE.md`, `COPYING.LESSER` y `COPYING.LGPL` **añadidas** a la lista. ACIERTO si
aparecen **≥ 2 concesiones** donde la KB publica ausencia.*

🔴 Dos reglas obligatorias, compradas en la 156 y que esta sonda DEBE respetar:
1. **NO parar en el primer 200** (`156-D3`): todo proyecto LGPL envía también un `COPYING` con texto GPL.
   Se recogen **todas** las grafías que den 200 y se decide después.
2. **La familia se decide por el TÍTULO, no por una mención** (`156-D4`): el texto de la GPL-2 contiene
   la palabra «Lesser».

### `157-P5` — CASI CERO RED. La concesión ACOTADA como clase (nominación 4)

`trainline-eu/stations` concede sobre `stations.csv`; `retail` midió `MIT (code only)` y módulos
`Enterprise License` dentro de un núcleo MIT.

*Cota: buscar en los cuerpos ya descargados y en los README la frase que ACOTA el alcance
(«the file X is distributed under», «code only», «excluding», «sólo el código»). ACIERTO si **≥ 3 filas**
publicadas en esta KB como licencia **plana** resultan **ACOTADAS**.*

### `157-P6` — RED. Las consultas mandatadas: regional saturado, global no (par de cotas, se puntúa junta)

Las 4 regionales llevan **17 pasadas** devolviendo 0 repositorios nuevos. Esa mitad es casi segura y
**enseña poco**: se declara así antes de puntuarla, para no cobrarse un acierto barato (`89-P1` de
`retail`, `156-P5` de aquí: *«el único ACIERTO es el que menos enseña»*).

*Cota, ACIERTO sólo si se cumplen LAS DOS: (a) las 4 consultas regionales devuelven **0 repositorios
nuevos verificados en bytes** — decimoctava medición; y (b) las 4 consultas globales devuelven **≥ 2
repositorios nuevos verificados en bytes Y del vertical de viajes**.*

🔴 **(b) es la mitad incierta y la restricción «del vertical» es parte de la cota**: `retail` cerró su
pasada 89 con dos repos verificados que **no eran de retail** y acertó por padding. **Un repo con
licencia verificada que no es de viajes NO cuenta para esta cota y NO entra en `agents/top.md`.**

🔴 **Control obligatorio para (a):** que las 4 regionales den 0 repos **no** significa que no den nada.
Se registra explícitamente si dieron **inteligencia regional publicable**, y si una región no devuelve
nada relevante **se escribe eso** — un hueco declarado es información; el silencio parece cobertura.

---

## Lo que esta pasada NO va a hacer, declarado

- **No añade grafías nuevas de fichero de licencia más allá de las cuatro de `157-P4`.** La 156 añadió
  una y ganó una; 49 canales y ~50 sondas antes no movieron nada (nominación 5).
- **No vuelve a sondear las 12 ausencias que son software real** salvo por `157-P4`. Preguntar no es
  sondear y esta pasada no abre issues en repositorios de terceros.
- **No toca el esquema del compilador** (`144-G1`, nominación 6): la región vive en el frontmatter y no
  en la fila, y eso es un cambio de esquema que no se decide dentro de una pasada de ingesta.
