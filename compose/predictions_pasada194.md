# Sobre sellado — pasada 194 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada194.md` = vacío.
> **Serie de ruido #479.**

Regla de sellado heredada (nominación 10 de la 193): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **auditar todo extremo antes del titular** (`184-D3`),
**comprobar con `ls` toda ruta declarada** (`184-D1`), **declarar la métrica y comprobar que no esté
jubilada** (`185-D3`), **leer toda cifra de control corriendo el instrumento viejo** (`185-D2`),
**re-correr todo instrumento que cite `fichero:linea`** (`186-D3`), **una cota nombra un NÚMERO que
puede salir del lado malo** (`187-D7`), **toda sonda de red que alimente un recuento se REPITE**
(`187-D3`), **la PRIMERA PIERNA es el DENOMINADOR** (`Patrón 482`), **todo control negativo va con un
POSITIVO en la MISMA corrida** (`189-D1`), **se puntúa sobre disparos ADJUDICADOS A MANO** (`190-P1`),
**un control positivo se VERIFICA antes de usarlo** (`Patrón 488`), **todo patrón lleva frontera
derecha** (`190-D1`), **`pgrep -f` antes de cada barrido** (`191-D3`), **`</dev/null` en todo comando de
red dentro de un bucle** (`191-D4`), **`cd "$(git rev-parse --show-toplevel)"` en todo instrumento**
(`191-D5`), **un no-dato NO entra en un vocabulario de valores** (`191-P1`), **una cota nombra UN SOLO
número medible** (`192-D3`), **el clasificador de la medida final es el MISMO que el de la línea base**
(`192-D6`), **una AUSENCIA no se clasifica como un VALOR** (`192-D2`), **toda sustitución respeta la
fila cuyo SUJETO es lo sustituido y todo patrón de slug lleva frontera derecha** (`192-D5`), **el
vocabulario del instrumento se comprueba contra lo que el corpus ALMACENA** (`192-D1`), **el intervalo
no se mueve por costumbre** (`192-P1`), **y las tres cláusulas que compró la 193:**
- **`193-D3`:** 🔴 **antes de escribir un defecto o un hallazgo en el sobre, `grep` la KB.** Un hallazgo
  que ya es patrón **se cita, no se re-descubre**. **Esta pasada convierte esa cláusula en `194-P1`.**
- **`193-D5`:** **el clasificador de la medida final se compara LÍNEA A LÍNEA con el de la línea base
  antes de leer el veredicto.**
- **`193-D6`:** **toda cota de recuento declara, ANTES de sellar, la distribución por miembro.** Si un
  miembro puede aportar más del 50 %, **la cota se sella con el dominante EXCLUIDO y declarado** —
  nunca sobre el total a secas. **`194-P5` se sella así, por construcción.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

Commit medido: **`055a9fa`** (`ls-remote origin refs/heads/main` == HEAD local, verificado).

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO.** El `last_status` de `rotation.json` lo sigue
   escribiendo **`retail`** (pasada 89), en inglés, con unidad `pass NN`, ids `NN-Fn`/`NN-Rn`, patrones
   `P{NN}-{n}` y targets `make gate`/`make accuse` **que no existen aquí**. Medido:
   - Unidad **`pasada NNN`**, máxima **193** ⇒ ésta es la **194**.
     `ls compose/predictions_pasada*.md | grep -oE '[0-9]+' | sort -n | tail -1` → `193`
   - Patrones: **secuencia GLOBAL**, máxima **507** ⇒ los nuevos son **508+**.
     `grep -rhoE '^#+ *Patrón [0-9]+' --include='*.md' . | grep -oE '[0-9]+' | sort -n | tail -1` → `507`
   - Ids: **`194-Pn`** (cotas), **`194-Dn`** (defectos), **`194-Gn`** (huecos).
   - **Seis ficheros de contenido APENDAN AL FINAL**; los **dos `trending.md` PREPENDEN** sobre el `##`
     más reciente: línea **17** en `agents/trending.md`, **16** en `repos/trending.md` (re-medido hoy:
     el número de línea es estable porque la sección nueva entra encima de la anterior).
   - **`intel/market.md`: CUATRO `###` de región, sin `### Global`** (`grep -c '^### Global'` → `0`, y
     **sale con código 1 al contar 0**, `89-D1`). Cada región: **65** apariciones (era 64 en la 193).
   - **NO hay `Makefile`** (`ls Makefile` → no existe): cualquier `make …` aquí es control fabricado.
   - **Serie de ruido: ancla a la ETIQUETA `Serie de ruido #N`** (`144-D6`). Máximo por etiqueta
     **#478**; el campo `travel` de `rotation.json` dice **23** — **455 ids por debajo, novena pasada
     que la trampa se evita por no leer el campo a secas.** ⇒ esta pasada publica **#479–#486**;
     **el sobre comparte id con `agents/top.md` (#479)**, que es lo que hizo la 193 con el #471
     (verificado con `grep -rl 'Serie de ruido #471'` → `agents/top.md` + el sobre).

2. **Canales de entorno, re-sondados HOY, idénticos a los de la 193:**
   ```
   gh api -X GET search/repositories -f q="repo:valhalla/valhalla"   → 200, trae .archived, .pushed_at, .license.spdx_id
   gh api repos/valhalla/valhalla                                    → 403 ("not enabled for this session")
   curl -s -o /dev/null -w '%{http_code}' <raw 404 conocida>          → 404   ✅ canal correcto
   curl -sI <la MISMA url> | head -1                                 → HTTP/1.1 200 Connection Established
   ```
   ⚠️ **`193-D1` se REPRODUCE exactamente y NO se declara como hallazgo: es `139-P7` + `Patrón 305`,
   de hace 55 pasadas.** Se cita. **Esta es la primera vez que el sobre hace el `grep` ANTES.**

3. **Poblaciones medidas antes de sellar** (`Patrón 443`), con el comando al lado (`183-D6`):
   - **Cuerpos de concesión locales:** 17 directorios `cuerpos*`, **674 ficheros**, **651 slugs
     distintos por nombre**, **425 contenidos distintos**.
     (`compose/code/p194-cuerpo/poblacion194.py`, cero red)
   - **Denominador de `194-P3`: 86 de los 651 NO resuelven familia por TÍTULO**; **0 están vacíos**.
     (`compose/code/p194-cuerpo/denominador194.py`, canal `CABECERA` copiado LITERAL de
     `p169-cabecera/lector_cabecera169_v2.py`)
   - **Pares de renombrado conocidos: 22** (`compose/code/p192-renombrados/correcciones192.tsv`,
     23 líneas − 1 cabecera).
   - **Censo de `repos/foundations.md`: 1.169 slugs**; **300 ya barridos** por `.archived` en la 193
     ⇒ **869 sin barrer.**
   - **Menciones en prosa medidas por la 193: 244, de ellas 152 (62,3 %) de `yealexchen/flyai`.**

4. 🔴 **`194-G1`, re-medido hoy: la rotación, DECIMOCUARTA pasada consecutiva de `travel`.**
   `next: 6`, `last_updated: 2026-12-28`, `last_industry: retail` — **sin cambio**. Y la rama a la que
   esta sesión puede empujar es **`claude/ecstatic-mccarthy-z1gobw`**, **distinta de la `tzmu15` de la
   193 y de la `tm9heo` de la 192** ⇒ **tercera confirmación de que cada sesión recibe una rama nueva.**
   **No se puntúa** (observación de entorno, no falsable por esta pasada).

## Las cinco cotas

### `194-P1` — El paso de `grep` previo, convertido en cota (nominación 1) 🥇🥇🥇

**Operación:** antes de escribir **cada** hallazgo candidato de esta pasada en cualquier fichero, correr
un paso de `grep` sobre el árbol buscando si la KB ya lo tiene. Los que ya estén **se citan con
`fichero:línea` y NO se re-publican como nuevos**.
**Número que puntúa (UNO): hallazgos candidatos de la 194 que el paso de `grep` encuentra YA PRESENTES
en la KB.**
- ✅ **ACIERTO si cae en `[1,6]`.**
- 🔴 **Perdible por abajo:** `0` ⇒ **la 193 fue una anomalía y esta línea se cierra**; el modo de fallo
  dominante que la 193 declaró no existe.
- 🔴 **Perdible por arriba:** `> 6` ⇒ **el problema no es de disciplina sino de que la KB no es
  recuperable por `grep` y necesita un índice.** Eso cambiaría la nominación, no el hábito.
- **Cero red.** **Adjudicado A MANO** (`190-P1`).
- **Distribución por miembro (`193-D6`):** el miembro es *un hallazgo candidato* y **cada uno cuenta
  exactamente 1 por construcción**, así que **ningún miembro puede pasar del 50 %** salvo que el total
  sea 1. **Declarado: si el total sale 1, se publica como total 1 y se dice.**

### `194-P2` — La tabla de alias canónicos, reconstruida desde el árbol (nominación 2) 🥇🥇🥇

**Operación:** reconstruir la tabla `viejo → nuevo` **desde el árbol**, no desde el fichero de la 192, y
publicarla en `repos/foundations.md` con el recuento de menciones en prosa de cada par.
**Número que puntúa (UNO): pares `viejo → nuevo` distintos en la tabla reconstruida.**
- ✅ **ACIERTO si cae en `[22,30]`.**
- 🔴 **Perdible por abajo:** `< 22` ⇒ **alguno de los 22 pares que la 192 dio por verificados no se
  sostiene hoy**, y hay que re-verificar el mapa entero.
- 🔴 **Perdible por arriba:** `> 30` ⇒ **el mapa de la 192 estaba incompleto y hay renombrados sin
  mapear**; hay que re-barrer la firma de renombrado sobre los 1.169.
- **Cero red** para el recuento. ⚠️ **La VERIFICACIÓN de cada par es heredada de la 192 y NO se
  re-hace**: se declara como tal y **no se presenta como verificación de esta pasada.**
- 🔴 **NO se sustituye ni una línea de prosa fechada** (`Patrón 507`): la tabla pone **ALIAS**.
- **Distribución por miembro (`193-D6`):** el número que puntúa son **PARES**, no menciones; cada par
  cuenta 1. **El miembro dominante de las MENCIONES (`flyai`, 152 de 244 = 62,3 %) no puede sesgar el
  número sellado**, y el recuento de menciones se publica **por par** al lado, nunca agregado a secas.

### `194-P3` — Clasificar por la CLÁUSULA, no por el título, a escala de corpus (nominación 5) 🥇🥇

**Operación:** correr el canal **`CLAUSULA`** de `p169-cabecera/lector_cabecera169_v2.py` sobre los
**86** cuerpos que no resuelven por título. ⚠️ **El instrumento YA EXISTE desde la pasada 169; lo que
nunca se hizo fue correrlo a escala: su única corrida fue sobre `filas50.txt` (50 filas, verificado con
`wc -l`).** **Esto se declara aquí, ANTES de medir, y cuenta como disparo de `194-P1`.**
**Número que puntúa (UNO): de esos 86, cuántos resuelven a una familia por el canal `CLAUSULA`.**
- ✅ **ACIERTO si cae en `[2,20]`** (el intervalo de la nominación, conservado).
- 🔴 **Perdible por abajo:** `0–1` ⇒ **el título basta en este corpus** y la nominación era falsa.
- 🔴 **Perdible por arriba:** `> 20` ⇒ **toda medida de familia de esta KB está sesgada** y hay que
  re-clasificar el corpus entero.
- **Cero red.** **Línea base = canal `CABECERA`, copiado LITERAL; la medida final AÑADE `CLAUSULA` y no
  toca `CABECERA`** (`192-D6`, comparado línea a línea antes de leer el veredicto, `193-D5`).
- **Distribución por miembro (`193-D6`):** el miembro es *un cuerpo* y cuenta 1. **Pero la CLASE puede
  dominar:** se declara de antemano que **se publicará el desglose por clase resuelta** (MIT sin título,
  BSD sin título, Unlicense, puntero) **y si una clase pasa del 50 % se dice en el titular.**
- **Controles en la misma corrida** (`189-D1`): **positivo** un cuerpo MIT con título conocido (debe
  resolver por `CABECERA`, no por `CLAUSULA`); **negativo** un cuerpo sin cláusula ni título (debe
  devolver `NO_RESUELVE`). **El positivo se verifica antes de usarse** (`Patrón 488`).

### `194-P4` — Completar el barrido de `.archived` sobre los 869 restantes (nominación 3) 🥇🥇

**Operación:** `gh api -X GET search/repositories -f q="repo:$slug"` sobre los **869 slugs sin barrer**,
leyendo `.archived`, con la **FORMA comprobada antes de contar** (`188-D4`/`89-D8`: `total_count`
ausente ⇒ `ERR`, no dato).
**Número que puntúa (UNO): TOTAL de archivados sobre los 1.169** (los 15 de la 193 + los nuevos).
- ✅ **ACIERTO si cae en `[35,75]`** (el intervalo de la nominación, conservado).
- 🔴 **Perdible por abajo:** `< 35` ⇒ **el subconjunto de 300 no era representativo y la extrapolación
  de la 193 (5,05 % ⇒ ≈ 59) era mala.**
- 🔴 **Perdible por arriba:** `> 75` ⇒ **higiene de catálogo a escala mayor de la estimada.**
- **Comparativa sellada:** **tasa del subconjunto de 300 (5,05 %) contra tasa del resto (869)**. Si las
  dos tasas difieren en más de **3 puntos**, el `head -300` de la 193 **no era un muestreo neutral** y
  se dice, gane o pierda la cota.
- **Red: ~869 consultas a 2,2 s ≈ 32 min.** `pgrep -f` antes (`191-D3`), `</dev/null` en el bucle
  (`191-D4`), `OUT` **NUEVO y propio de la 194** (`193-D7`: jamás re-correr un instrumento heredado
  sobre el `OUT` de su dueño), y **no se consume la salida sin `FIN` en su log** (`193-D8`).
- **Controles positivo y negativo en la misma corrida** (`189-D1`): `ropensci-archive/citesdb`
  (archivado, ya verificado) y `valhalla/valhalla` (vivo, re-verificado hoy: `archived=false`).
- **Distribución por miembro (`193-D6`):** se declara de antemano que **se cuenta por separado cuántos
  YA estaban marcados en su fila y cuántos son NUEVOS**, porque en los 300 de la 193 **11 de 15 (73 %)
  ya estaban marcados**. **El número sellado es el TOTAL; el número HONESTO es el de nuevos, y se
  publican los dos.**

### `194-P5` — El canal regional en lengua local, con el DOMINANTE EXCLUIDO (`193-P1` reproducido) 🥇🥇

**Operación:** correr las consultas mandadas por región **en inglés** y **además en una lengua local
NO usada antes para esa región**: **North America → francés (Canadá)**, **EMEA → italiano**,
**APAC → coreano**, **LATAM → español**. Adjudicar **a mano** exigiendo **nombre propio Y fecha**
(`190-P1`), y **descartar todo hecho que el paso de `grep` de `194-P1` encuentre ya en la KB.**
**Número que puntúa (UNO): hechos estrictos nuevos aportados por la lengua local, EXCLUIDA la región
que más aporta.**
- ✅ **ACIERTO si cae en `[3,18]`.**
- 🔴 **Perdible por abajo:** `0–2` ⇒ **el sesgo «monolingüe ⇒ no hay regulación» que la 193 declaró no
  se reproduce fuera de francés/chino/portugués, y era un artefacto de qué tres lenguas se eligieron.**
- 🔴 **Perdible por arriba:** `> 18` ⇒ **el canal inglés es mucho peor de lo medido** y toda la
  inteligencia regional de las 193 pasadas anteriores está infra-poblada.
- **Sellado con el dominante EXCLUIDO por construcción** (`193-D6`), no sobre el total: **el total se
  publica al lado, y se nombra qué región quedó excluida.**
- ⚠️ **El español se usa para LATAM aunque la 191 ya lo probó como lengua**: la 193 dejó su material
  español **publicado y fuera del número**. **Aquí cuenta sólo lo que el `grep` de `194-P1` NO
  encuentre ya en la KB** — ése es el guardia, y se declara.

## Lo que esta pasada responde SIN cota (declarado para no contarlo como acierto)

- **Nominación 6 — qué es `Quittio/quittio`** (MIT verificado, 53★). **Una lectura.** Se clasifica como
  vertical / agente / infraestructura **o se descarta por no pertenecer al dominio**. **Categórico, no
  numérico ⇒ no es cota** (`192-D3`).
- **Nominación 4 — los 79 `SIN DATO`.** **NO se mide esta pasada**: son ~3.160 sondas y `194-P4` ya
  consume ~869. **Se re-nomina, no se intenta a medias.**

## Lo que esta pasada NO vuelve a medir (nominación 7 de la 193, respetada)

- **El canal mandado global como fuente de FILAS** — 0 de 5, **cuatro pasadas seguidas**. Las consultas
  **se corren igual** porque la rutina las manda, pero **se sirven como inteligencia** y **el cero, si
  sale, se escribe** en vez de rellenar hasta el mínimo de 5.
- **El ERP/CRM de viaje permisivo** — cuarta pasada con el mismo resultado: **no existe**; el camino es
  **ERP genérico permisivo + módulos**.
- **El canal regional como fuente de REPOSITORIOS** — cerrado en la 192 en dos lenguas y confirmado en
  la 193 en otras tres. **Queda como canal de INTELIGENCIA.**
- **La firma de renombrado como método de DESCUBRIMIENTO** — cerrada en la 192.
