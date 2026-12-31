# Sobre sellado — pasada 147 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera sonda y de la primera búsqueda.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada147.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` ni de `media`. Medidas en ESTE repositorio, con el comando al lado:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **146** (`git log -1` → *«146: corregido 63 ->
  62 ids por debajo»*).
- rama de `gmilano/travel-kb` = **`main`** (`git ls-remote --symref origin HEAD` → `ref: refs/heads/main`).
- **NO hay `Makefile`** (`ls Makefile` → *No such file or directory*). `make gate` / `make accuse` son de
  `media`; invocarlos aquí sería un control **FABRICADO**.
- los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
  **16** (`grep -n '^## 2026-' <f> | head -1`).
- los otros seis **APPEND al final**: `## Pasada 147 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 147) — titular` en
  `intel/trends.md`, cerrando con `### 🥇 NOMINACIONES PARA LA PASADA 148`.
- `intel/market.md`: `## Oportunidades por región — pasada 147 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`** (`sed -n` sobre el bloque de la 146 →
  exactamente esos cuatro), precedido de `## Tamaño de mercado — pasada 147 addendum` y seguido de
  `## Pasada 147 — lectura cruzada entre regiones` y `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local **317**, 290 patrones) y
  **`## Receta P147-{n}` por pasada** (máxima local `P146-2`).
- Ids de esta pasada: cotas **`147-Pn`**, defectos **`147-Dn`**, huecos **`147-Gn`**.
- Instrumentos en **`compose/code/p147-lusofona/`**.

### `147-D1`, atrapado ANTES del sello: un `#NNN` sin rango lee sólo el extremo izquierdo

La etiqueta de ruido de esta KB se publica **también en forma de RANGO** (`Serie de ruido #84–#85`,
`Censo de ruido #241–#245`). El extractor obvio, `grep -oE 'ruido #[0-9]+'`, **captura sólo el número
IZQUIERDO del rango**. Corrido así sobre los ocho entregables reportó:

- **la cabeza viva `#85` AUSENTE de los ocho ficheros** (`0 de 8`) — cuando está en **cinco**;
- **el máximo bajo etiqueta = `#241`** — cuando es **`#245`**.

🔑 **Los dos errores apuntan en dirección de AUSENCIA**, que es la que no se cuestiona. Es la familia de
`146-D4` / `Patrón 317` en otra forma: **una grafía que no se nombra a sí misma es invisible por
construcción**, y aquí la grafía es el guión del rango. Corregido con `#[0-9]+(–#[0-9]+)?` + expansión
(`compose/code/p147-lusofona/ruido147.sh`), y la cifra se re-midió antes de sellar.

### Serie de ruido: `#87`, por continuidad

Cabeza viva **`#86`**, publicada por la 146 en **6 de 8** entregables (medido con el extractor **con
rango**; falta en `intel/market.md` y en `compose/patterns.md`). Esta pasada consume **`#87`**.

🔴 **NO se publica desde el máximo del fichero (`#245`, numeración ABANDONADA de las pasadas 76–77), ni
desde el campo de flota de `rotation.json` (que sigue diciendo `23`, **63 ids por debajo de `#86`**).**
**Convención de `travel` re-confirmada (`139-D1`): ids por PASADA, repetidos en cada fichero que la pasada
toca — no uno por fichero, que es `retail`.**

## Censo PRE-SELLO (`censo147.py`, **4/4 controles**, CERO RED)

**La nominación 1 de la 147 manda publicar el recuento de la población CON EL COMANDO QUE LO PRODUCE
antes de proponer el bar**, porque tres pasadas seguidas (144, 145, 146) perdieron su nominación estrella
en el paso de población. Se aplica:

```
python3 -I compose/code/p147-lusofona/censo147.py > compose/code/p147-lusofona/censo147.json
```

| magnitud | valor medido |
|---|---|
| entregables leídos | **8 de 8** |
| slugs distintos en los ocho | **2.049** |
| líneas que afirman ausencia **y** traen slug | **428** |
| de ellas, fila de tabla | **411** |
| de ellas, con ≥2 slugs | **5** |
| **slugs distintos en afirmación de ausencia** | **262** |

Controles: **POSITIVO** — el trío SENAPRED se recupera con sus **3** slugs (lección de `retail 89-D2`:
una aserción negativa sola no es control) · **NEGATIVO** — el frontmatter no trae slug · **NEGATIVO 2** —
una frase inventada (*«sin concesión galáctica»*) no aparece.

**Muestra SELLADA para `147-P3`**, generada antes del sello y commiteada **con** él:
`compose/code/p147-lusofona/muestra147.tsv`, regla deterministica **publicada**
`sorted(slugs_ausencia)[::8][:30]` → **30 slugs**, lista entera a la vista. 🔑 **Estrechar la población
después de ver el resultado (`retail 89-D5`, `146-D5`) queda imposible sin que se note en el diff.**

### Nominación 4 — CERRADA EN EL CENSO, y por eso NO se sella como cota

La nominación 4 pide *«cuál de los tres slugs del ecosistema SENAPRED es el sujeto de la celda de
ausencia, resuelto leyendo la celda»*, **CERO RED**. El control positivo del censo **tuvo que leer esa
celda** para existir. Leída, la celda dice (forma estable **slug + contenido**, `146-D3` / nominación 5):

> `SENAPRED Chile alerta | 3 | los tres de 0★`: **`fabianodin23-lab/senapred-monitor` (MIT, 2026-01-08)
> es el único con licencia**; `ranieto/archivo-senapred` (**sin licencia**, push 2026-11-30);
> `avclqyz/visor-chile-alerta` (**sin licencia**, 2026-11-24)

🔑 **La respuesta no es «uno de los tres» ni «los tres»: son DOS, y la celda ya decía cuáles.** La
pregunta de la nominación presupone un sujeto único y el objeto no lo tiene. **Se publica como resultado
de censo, NO como cota**: sellar un bar cuya respuesta ya se ha leído es `146-D5` al revés, y esta pasada
no se lo cobra. ⇒ `Receta P147-1`.

---

**Regla heredada de la 142 (de `141-D1`), aplicada a las cinco cotas: las zonas de ACIERTO y de REFUTADA
cubren la RECTA ENTERA. Ningún resultado puede caer en un hueco.** Comprobado cota a cota, abajo.

🔴 **`Patrón 305` desde el minuto cero: `curl -sI` detrás de este proxy devuelve la respuesta CONNECT del
túnel.** Toda sonda de red usa `curl -s -o /dev/null -w '%{http_code}'`. **QUINTA pasada pidiendo la
corrección del prompt de ingesta, que sigue mandando `curl -sI`: se desobedece a propósito.**

🔴 **`Receta P146-1` aplicada antes de barrer: la rama por defecto se resuelve con `git ls-remote
--symref` ANTES de cualquier barrido de grafías.** Pagó en 6 de 26 repos la pasada pasada.

🔴 **`Patrón 313`: ningún instrumento que escribe su `.json` se re-corre para verificar ese `.json`.**

🔴 **Lección de `retail 89` mantenida: ninguna de las cinco cotas es de CONCENTRACIÓN sobre una taxonomía
con clase residual.**

---

## `147-P1` — La aguja lusófona aguanta al triple de N, o el 15 de 15 era el tamaño de la muestra

`146-G1` midió `roteiro de viagem`: **248 items, 15 de 15 en dominio, techo 4★**, y concluyó que **el
filtro de `stars`, no la aguja, es lo que llevaba cuatro pasadas borrando LATAM**. Un `15 de 15` es un
dato de 15 observaciones. Esta cota lo somete a **30**.

**Procedimiento:** `gh api search/repositories` con `q=roteiro de viagem`, **ordenado por `updated`, NO
por `stars`** (la consecuencia de método de la nominación 2), y se clasifican **los 30 primeros** por
dominio leyendo nombre + descripción.

- **ACIERTO** si **≥ 25 de 30** son de dominio travel.
- **REFUTADA** si **≤ 24 de 30**.
- Si la población re-enumerada es **menor de 30**, se enumera entera y el bar se lee sobre la
  proporción **≥ 83,3 %**. Si sale **vacía**, cuenta como **REFUTADA** (una cota no se cobra por vacío:
  lección de `retail 89-P1`).

🔑 **El `248` es una cifra HEREDADA de la 146 y esta pasada NO la ha re-derivado todavía** (es red, y el
sello precede a la primera sonda). Si la re-enumeración devuelve una población muy distinta, **eso es el
hallazgo** y se publica junto al veredicto, no en su lugar.

**RED: una consulta de enumeración.**

## `147-P2` — Cuántos de la población lusófona traen concesión LEÍDA EN BYTES

Bar de la nominación 2, sellado antes de sondear. Sobre los **20 primeros** de la misma enumeración
por `updated` (los mismos de `147-P1`, truncados a 20), con **rama resuelta primero** (`Receta P146-1`)
y barrido de grafías de fichero de concesión; **sólo cuenta lo leído en bytes**, nunca la insignia ni el
campo `license` de la API (que `retail 89` midió equivocado en 2 de 11, **las dos en dirección
permisiva**).

- **ACIERTO** si **≥ 10 de 20** entregan un fichero de concesión leído en bytes.
- **REFUTADA** si **≤ 9 de 20**, vacío incluido.

**RED: una sonda de rama + N de grafía por repo.**

## `147-P3` — El quinto canal en la población donde un falso negativo hace daño

`Patrón 316` (la 146) encontró `LICENSES/` + `REUSE.toml` en `KDE/itinerary`. La nominación 3 manda
barrerlo **empezando por los repositorios que esta KB publica como SIN CONCESIÓN**, que es donde un
falso negativo cambia un veredicto. Población medida y sellada arriba: **262 slugs**, muestra **30**.

Un directorio no se sondea: se sondean **nombres dentro de él**. Grafías selladas, 9 por repo:
`REUSE.toml` · `.reuse/dep5` · `LICENSES/MIT.txt` · `LICENSES/Apache-2.0.txt` ·
`LICENSES/BSD-3-Clause.txt` · `LICENSES/GPL-3.0-or-later.txt` · `LICENSES/AGPL-3.0-or-later.txt` ·
`LICENSES/CC0-1.0.txt` · `LICENSES/CC-BY-4.0.txt`.

- **ACIERTO** si **≥ 1 de los 30** sirve alguna de las 9 grafías ⇒ esta KB tiene un **falso negativo del
  quinto canal** y se nombra con slug + grafía.
- **REFUTADA** si **0 de 30**, es decir si el quinto canal **no aparece** en la población de ausencia.

🔑 **Una REFUTADA aquí es informativa y se dice ya: significaría que `Patrón 316` es real pero
IRRELEVANTE para la población de ausencia de travel, y que el barrido de raíz no estaba perdiendo nada
en estos 30.**

**RED: 30 sondas de rama + 270 de grafía.**

## `147-P4` — El canal obligado sale a cero por TERCERA pasada consecutiva, en las dos mitades

Las 8 consultas obligadas se corren igual, completas: globales y una por región (North America, EMEA,
APAC, LATAM). La 145 y la 146 dieron **doble cero**.

- **ACIERTO** si regional = **0** repositorios de travel nuevos y verificados **Y** global = **0**.
- **REFUTADA** si **cualquiera** de las dos mitades devuelve **≥ 1** repositorio de travel nuevo,
  verificado **leyendo su fichero de concesión** y no publicado ya en esta KB.

🔑 **Un generalista con licencia verificada NO cuenta** (OpenClaw, OpenHands, LangChain, CrewAI,
browser-use, n8n): la obligación sellada los excluye y rellenar con ellos sigue siendo relleno. Es la
lección que `retail 89-P5` compró y publicó.

## `147-P5` — El bloqueo de rotación, OCTAVA pasada medida

- **ACIERTO** si, DESPUÉS del push de esta pasada, `git show origin/main:rotation.json` de
  `gmilano/globant-kb` sigue leyendo **`next: 6`**.
- **REFUTADA** si `next` cambia en `main`.

🔑 **Cota de información baja y se declara como tal**, igual que la 146: su valor no es la sorpresa, es
dejar el bloqueo como **línea PUNTUADA** en vez de como queja en prosa. La sesión programada sólo puede
escribir en su rama `claude/*`; `main` no la integra. **Mientras no se haga, once industrias no se
tocan.**

---

## Nominaciones que esta pasada NO va a correr, dicho ANTES de empezar

- **Nominación 6 (clasificador de familia por frase canónica, `Patrón 317`)**: **NO se corre como cota.**
  Se aplica como **regla de instrumento** en `147-P2` (resolver por frase, nunca por sigla), pero no se
  re-clasifica la KB entera. Sigue **ABIERTA**.
- **Nominación 5 (dejar de publicar `fichero:línea` como estable)**: **se APLICA en esta pasada** — todas
  las referencias nuevas de los ocho ficheros se emiten como **slug + contenido** — pero **no se corrige
  el pasado**: las referencias ya publicadas siguen caducando. Sigue **ABIERTA como deuda estructural**.
- **Nominación 7 (corregir el prompt de ingesta)**: **quinta pasada pidiéndolo.** No es código: es el
  dueño del prompt.
- **Nominación 8 (bloqueo de rotación)**: se **mide** (`147-P5`), no se **levanta**. Es permiso de
  escritura.
- **Nominación 9 (licencia propia de `gmilano/travel-kb`)**: **SEPTUAGÉSIMA QUINTA pasada.** Decisión del
  dueño.
- **Nominación 6 de la 143 (cabecera SPDX con población explícita)**: **sexta pasada sin correrse.**
- **Nominación 8 de la 145 (unificar los dos contadores de saturación regional)**: **tercera pasada sin
  tocarse.** Por eso esta pasada **NO declara ningún ordinal nuevo de saturación**.
