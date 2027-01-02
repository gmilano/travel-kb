# Sobre sellado — pasada 195 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> HEAD -- compose/predictions_pasada195.md` = vacío.
> **Serie de ruido #487.**

Regla de sellado heredada (acumulada hasta la 194): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **auditar todo extremo antes del titular** (`184-D3`),
**comprobar con `ls` toda ruta declarada** (`184-D1`), **declarar la métrica y comprobar que no esté
jubilada** (`185-D3`), **leer toda cifra de control corriendo el instrumento viejo** (`185-D2`),
**re-correr todo instrumento que cite `fichero:línea`** (`186-D3`), **una cota nombra UN SOLO número
medible que puede salir del lado malo** (`187-D7`, `192-D3`), **toda sonda de red que alimente un
recuento se REPITE** (`187-D3`), **la PRIMERA PIERNA es el DENOMINADOR** (`Patrón 482`), **todo control
negativo va con un POSITIVO en la MISMA corrida** (`189-D1`), **se puntúa sobre disparos ADJUDICADOS A
MANO** (`190-P1`), **un control positivo se VERIFICA antes de usarlo** (`Patrón 488`), **todo patrón
lleva frontera derecha** (`190-D1`), **`pgrep -f` antes de cada barrido** (`191-D3`), **`</dev/null` en
todo comando de red dentro de un bucle** (`191-D4`), **`cd "$(git rev-parse --show-toplevel)"` en todo
instrumento** (`191-D5`), **un no-dato NO entra en un vocabulario de valores** (`191-P1`), **una
AUSENCIA no se clasifica como un VALOR** (`192-D2`), **el clasificador de la medida final es el MISMO
que el de la línea base, comparado LÍNEA A LÍNEA** (`192-D6`, `193-D5`), **el vocabulario del
instrumento se comprueba contra lo que el corpus ALMACENA** (`192-D1`), **el intervalo no se mueve por
costumbre** (`192-P1`), **`grep` la KB antes de escribir un defecto o un hallazgo** (`193-D3`), **toda
cota de recuento declara la distribución por miembro** (`193-D6`), **jamás re-correr un instrumento
heredado sobre el `OUT` de su dueño** (`193-D7`), **no consumir una salida sin `FIN` en su log**
(`193-D8`), **y las tres cláusulas que compró la 194:**
- **`Patrón 508`:** 🔴 **antes de nominar una CAPACIDAD, `grep` el árbol por la operación Y por el
  nombre que tendría la función, y `wc -l` la entrada del instrumento que ya exista.** **Esta pasada
  aplicó esa cláusula a las CINCO nominaciones antes de sellar, y una de ellas se cayó: ver abajo.**
- **`Patrón 509` / `194-D2`:** **un contador nuevo se compara con el de la línea base en sus CUATRO
  ejes** (alcance de ficheros, unidad de conteo, exclusiones, fronteras) **antes de publicar cualquier
  comparación temporal.**
- **`194-D1` + `194-D4`:** **todo des-duplicador lleva control positivo Y negativo en la misma corrida,
  con casos escritos a mano**, y 🔑 **cuando un arreglo cambia un recuento, se comprueba que lo cambia
  en la DIRECCIÓN POSIBLE** (ensanchar un filtro sólo puede mover filas en un sentido). **`195-P5` lleva
  el control de monotonía dentro del instrumento.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

Commit medido: **`60b7089`** (`ls-remote origin refs/heads/main` == HEAD local, verificado).

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO** (el `last_status` de `rotation.json` lo sigue
   escribiendo `retail` en la pasada 89, en inglés, con unidad `pass NN`, ids `NN-Fn`/`NN-Rn` y targets
   `make gate`/`make accuse` **que aquí no existen**):
   - Unidad **`pasada NNN`**, máxima **194** ⇒ ésta es la **195**.
     `ls compose/predictions_pasada*.md | grep -oE '[0-9]+' | sort -n | tail -1` → `194`
   - Patrones: **secuencia GLOBAL**, máxima **512** ⇒ los nuevos son **513+**.
     `grep -rhoE '^#+ *Patrón [0-9]+' --include='*.md' . | grep -oE '[0-9]+' | sort -n | tail -1` → `512`
   - Ids: **`195-Pn`** (cotas), **`195-Dn`** (defectos), **`195-Gn`** (huecos).
   - **Seis ficheros de contenido APENDAN AL FINAL; los dos `trending.md` PREPENDEN** sobre el `##` más
     reciente (línea **17** en `agents/trending.md`, **16** en `repos/trending.md`). **Medido por el id
     de ruido de la 194: `head -1` da el más NUEVO en los dos `trending` y el más VIEJO en los otros
     seis** (`top` 479 … 479 al final, `agents/trending` 480 al principio, etc.).
   - **`intel/market.md`: CUATRO `###` de región, sin `### Global`.** `grep -c '^### Global'` → `0`
     **y sale con código 1 al contar 0** (`89-D1`). Anclado: **66 apariciones EXACTAS por región, las
     cuatro iguales** (`grep -c '^### North America'` → 66, idem EMEA/APAC/LATAM).
     ⚠️ **`Patrón 509` aplicado a este contador:** la forma **laxa** `^### .*<región>` da **87/88/88/88**
     porque admite la convención vieja `### Añadido pasada NN — <región>:`. **Son dos unidades de conteo
     distintas y se declara cuál se usa: la ANCLADA.**
   - **NO hay `Makefile`** (`ls Makefile` → no existe): cualquier `make …` aquí es control fabricado.
   - **Serie de ruido: ancla a la ETIQUETA `Serie de ruido #N`** (`144-D6`). Máximo por etiqueta **#486**.
     🔴 **El campo `travel` de `rotation.json` dice `23` — 463 ids por debajo — y `noise_series_next`
     dice `515`, que es el contador de `retail`.** `noise_series_semantics` prohíbe leerlo como global.
     ⇒ esta pasada publica **#487–#494**, uno por fichero de contenido en el orden del prompt;
     **el sobre comparte id con `agents/top.md` (#487)**, como la 194 con el #479 y la 193 con el #471.
     **Décima pasada que la trampa se evita por no leer el campo a secas.**

2. **Canales de entorno, re-sondados HOY, idénticos a los de la 194** (`139-P7` / `Patrón 305`: **no se
   declara como hallazgo, se cita**):
   ```
   curl -s -o /dev/null -w '%{http_code}'  <raw 200 conocida>   → 200   ✅ canal correcto
   curl -s -o /dev/null -w '%{http_code}'  <raw 404 conocida>   → 404   ✅
   curl -sI <la MISMA url 404> | head -1   → HTTP/1.1 200 Connection Established   🔴 inservible
   gh api -X GET search/repositories -f q="repo:valhalla/valhalla"  → total_count 1
   gh api repos/valhalla/valhalla          → "GitHub access to this repository is not enabled"
   git ls-remote https://github.com/valhalla/valhalla HEAD → 1a1a072e38e8…  ✅ y no gasta cuota de gh
   ```

3. **Poblaciones medidas antes de sellar** (`Patrón 443`), con el comando al lado (`183-D6`):
   - **Corpus de cuerpos: 17 directorios `cuerpos*`, 674 ficheros, 651 slugs distintos por nombre,
     425 contenidos distintos.** Reproducido HOY con `compose/code/p195-cuerpo/poblacion195.py`, que es
     `poblacion194.py` **con la sola ruta de salida cambiada** (`diff` publicado, `193-D7`): **los cuatro
     números salen idénticos a los de la 194.**
   - **Denominador de `195-P3`: 35 filas `NINGUNO`** de las 86 sin título
     (`awk -F'\t' 'NR>1 && $3=="NINGUNO"' compose/code/p194-cuerpo/clausula194.tsv | wc -l` → `35`),
     frente a **39 `CLAUSULA`**, 6 `SUBCADENA_CUERPO`, 3 `PRIMERA_FRASE`, 2+1 `PUNTERO`.
   - **Denominador de `195-P4`: 22 pares** (`compose/code/p192-renombrados/correcciones192.tsv`,
     23 líneas − 1 cabecera).
   - **Denominador de `195-P5`: 651 slugs** (arriba).
   - **Denominador de `195-P1`: 10 candidatos** (los que el `grep` de la 194 halló ya presentes).
   - **Instrumentos del árbol: 876 ficheros `.py`/`.sh`** bajo `compose/`
     (`find compose -type f \( -name '*.py' -o -name '*.sh' \) | wc -l` → `876`), de los cuales **584**
     casan vocabulario de concesión, **298** vocabulario de red y **245** vocabulario de tabla.
     🔑 **Un índice de 876 entradas no es un índice: `195-P1` indexa CAPACIDADES, no ficheros.**

4. 🔴🔴🔴 **`195-G1` — LA NOMINACIÓN 2 YA ESTABA CONTESTADA, Y LA CONTESTÓ LA PASADA QUE LA ESCRIBIÓ.**
   La nominación 2 de la 194 pedía *«barriendo 20 grafías × 2 ramas sobre los 79, entre 3 y 25 resultan
   tener concesión»* y se presentó como *«la única nominación de la 193 que sigue intacta, y se dice»*.
   **No está intacta.** Medido HOY, cero red, antes de sellar:
   - `compose/code/p193-concesion/grafias193.sh:8` barre **exactamente 20 grafías** (`wc -w` de
     `$GRAFIAS` → 20) **× 2 ramas** (`HEAD`, `master`) — **la operación literal de la nominación.**
   - Su entrada fue `solo_fichero84.txt` (**84 slugs**, `wc -l`) y su salida `grafias193.tsv`.
   - **Los 79 `sin_dato` son un SUBCONJUNTO de esos 84: intersección = 79, sin barrer = 0.**
   - **El conjunto de los 79 `NADA` de `grafias193.tsv` es IDÉNTICO al conjunto `sin_dato`** (igualdad
     de conjuntos en Python → `True`), y **los 5 `CONCEDE` son exactamente los 5 que SALIERON de la
     clase** (`Esri/nautical-chart-symbols`, `Quittio/quittio`, `supercoderz/pyflightdata`,
     `wcampbell0x2a/asterix-rs`, `y8y-hq/llms-txt-for-hotels`) — **ninguno de los 5 está en `sin_dato`.**
   ⇒ **La respuesta sellada de la nominación 2 es `0 de 79`, y lleva dos pasadas en el árbol.** 🔑 **Es
   `Patrón 508` al precio máximo: no un hallazgo re-descubierto, sino una MEDIDA re-nominada tres veces
   (193, 194, 195) con su fichero de salida al lado del fichero de evidencia que la nominación cita.**
   **Y el presupuesto que iba a consumir: ~3.160 sondas.** **Se declara aquí, antes de sellar, y
   cambia `195-P2` de medida ciega a REPRODUCCIÓN — ver la cota.**

5. 🔴 **`195-G2` — la 194 se contradice a sí misma en el número de `194-P1`.** El cuaderno dice
   **«10 de 20»** en el marcador y lista **10 filas** (`C1,C2,C3,C6,C7,C8,C9,C10,C11,C12`); la
   nominación 1 dice **«9 de 20 candidatos ya estaban»** y **«entre 7 y 10 de los 10»** en la misma
   frase. **El 10 es el correcto** (la tabla se cuenta). **El denominador de `195-P1` es 10 y se declara
   por qué, antes de medir.** **No se puntúa** (defecto de la 194, no cota de la 195).

6. ⚠️ **Lo ya visto del corpus de `195-P3`, declarado para que la cota NO se presente como ciega:** se
   leyeron **los nombres de slug y la columna de bytes** de las 35 filas `NINGUNO` (no los cuerpos).
   **Cuatro filas miden 14 B** (`Esri_public-transit-tools`, `t2`, `tmp`, `yealexchen_flyai`) y
   **`404: Not Found` son 14 bytes**. 🔴 **Y el `grep` de `193-D3`, corrido ANTES de escribir esto,
   encuentra que la KB YA tiene las dos clases:** el cuerpo de 404 de 14 B entrando al corpus como
   licencia está en **`agents/top.md:6132`** y **`agents/trending.md:5188`**; el fichero de PARÁMETROS
   de plantilla que no es concesión está en **`agents/top.md:12187`** y **`:12059`**. ⇒ **Ninguna de las
   dos clases es nueva. Lo nuevo sería el RECUENTO sobre este corpus, y eso es lo que se sella.**

7. 🔴 **`195-G3` — la rotación, DECIMOQUINTA pasada consecutiva de `travel`.** `next: 6`,
   `last_updated: 2026-12-28`, `last_industry: retail` — **sin cambio desde la 181**. La rama a la que
   esta sesión puede empujar es **`claude/ecstatic-mccarthy-g3fsn0`**, distinta de la `z1gobw` de la
   194, la `tzmu15` de la 193 y la `tm9heo` de la 192 ⇒ **cuarta confirmación de que cada sesión recibe
   una rama nueva.** **No se puntúa** (observación de entorno, no falsable por esta pasada).

## Las cinco cotas

### `195-P1` — El ÍNDICE de capacidades (nominación 1) 🥇🥇🥇

**Operación:** construir `compose/INDICE.md` que mapee **CAPACIDAD → `fichero:línea`** cubriendo, como
mínimo, **los clasificadores de licencia, los canales de red y los lectores de tabla**, y re-correr
contra él los **10** candidatos que el `grep` de la 194 halló ya presentes.
**Número que puntúa (UNO): de esos 10, cuántos recupera una consulta al índice.**
- ✅ **ACIERTO si cae en `[7,10]`.**
- 🔴 **Perdible por abajo:** `< 7` ⇒ **el índice no sirve y el problema es más profundo que la
  recuperabilidad** — habría que indexar por otra cosa que la capacidad.
- **Cero red.** **Adjudicado A MANO** (`190-P1`), candidato por candidato, publicando los fallos.
- 🔴 **NO ES CIEGA Y SE DICE:** **los 10 loci están escritos en el cuaderno de la 194 y yo los he
  leído.** Lo que la cota mide **no es si yo sé dónde están**, sino si **un índice construido
  ENUMERANDO EL ÁRBOL** (no la lista de los 10) **contiene una entrada que apunte a ese locus**. El
  constructor se publica y es re-ejecutable: cualquiera puede comprobar que la entrada sale del árbol.
- **Regla de adjudicación, declarada antes de medir:** un candidato cuenta como **recuperado** sólo si
  el índice tiene una entrada cuya **frase de capacidad** contiene el vocabulario que usaría quien
  busca **sin conocer el nombre del código** (p. ej. *«clasificar por el cuerpo, no por el título»* debe
  llevar a `CLAUSULA`), **y** esa entrada cita un `fichero:línea` que **existe** (`184-D1`, comprobado
  con `sed -n`).
- **Distribución por miembro (`193-D6`):** el miembro es *un candidato* y cuenta **exactamente 1 por
  construcción**; ningún miembro puede pasar del 50 % salvo que el total sea 1. **Si sale 1 se publica
  como 1 y se dice.**
- **Denominador: 10** (no 9 — ver `195-G2`).

### `195-P2` — Los 79 `SIN DATO`, RE-barridos hoy (nominación 2, ya contestada) 🥇🥇🥇

**Operación:** re-correr el barrido de **20 grafías × 2 ramas** sobre los **79** con el instrumento de
la 193 **copiado literalmente, cambiando sólo la ruta de salida** (`192-D6`, `193-D5`, `193-D7`).
⚠️ **Declarado en `195-G1`: la 193 ya lo corrió y dio `0 de 79`.** **La cota deja de ser descubrimiento
y pasa a ser REPRODUCCIÓN, que es lo único que queda por medir aquí.**
**Número que puntúa (UNO): de los 79, cuántos tienen concesión HOY bajo las mismas 20 grafías × 2 ramas.**
- ✅ **ACIERTO si cae en `[3,25]`** — **el intervalo de la nominación, CONSERVADO** (`192-P1`: el
  intervalo no se mueve por costumbre, **ni siquiera cuando sé que probablemente lo voy a perder**).
- 🔴 **Perdible por abajo:** `0–2` ⇒ **la nominación queda CERRADA y queda escrito que tres pasadas
  re-nominaron una medida hecha.** **Es el desenlace que espero, y decirlo antes es el precio de no
  moverlo.**
- 🔴 **Perdible por arriba:** `> 25` ⇒ **el corpus se movió muchísimo en dos pasadas** y toda medida de
  concesión de esta KB caduca más rápido de lo que se creía.
- **Comparativa sellada** (`Patrón 443`): **tasa de la 193 (0/79 = 0,0 %) contra la tasa de hoy**, mismo
  instrumento, mismas grafías, mismas ramas. **Si difieren en más de 3 puntos, la medida de concesión
  tiene una vida útil menor de dos pasadas y se dice, gane o pierda la cota.**
- **Red: ≤ 79 × 20 × 2 = 3.160 sondas**, con corte al primer `200`. `pgrep -f` antes (`191-D3`),
  `</dev/null` en el bucle (`191-D4`), **`OUT` nuevo y propio de la 195** (`193-D7`), **y la salida no se
  consume sin `FIN n=79` en su log** (`193-D8`).
- **Toda sonda que alimente el recuento se REPITE** (`187-D3`): **cada `200` se re-sonda** antes de
  contarlo.
- **Controles positivo y negativo en la MISMA corrida** (`189-D1`), **el positivo verificado antes de
  usarse** (`Patrón 488`): `valhalla/valhalla HEAD/LICENSE.md` → `200` (re-verificado hoy) y
  `valhalla/valhalla HEAD/NO_SUCH_xyz.md` → `404` (re-verificado hoy).
- **Distribución por miembro (`193-D6`):** el miembro es *un slug* y cuenta 1.

### `195-P3` — Las 35 filas `NINGUNO`: cuántas NO son concesiones (nominación 3) 🥇🥇

**Regla de pertenencia al corpus, escrita ANTES de abrir un solo cuerpo** (lo que pedía la nominación):
> Un fichero pertenece al **corpus de concesiones** si y sólo si **otorga permisos a un tercero sobre
> la obra**. **NO pertenecen:** (a) respuestas de red almacenadas (`404: Not Found` y similares);
> (b) ficheros de **parámetros** de plantilla (`YEAR:` / `COPYRIGHT HOLDER:` y nada más);
> (c) `NOTICE` y avisos de copyright **sin cláusula de permiso**; (d) manifiestos (`pyproject.toml`,
> `Cargo.toml`) y `README`, que **declaran SOBRE** una concesión pero no la otorgan (`Patrón 279`);
> (e) ficheros vacíos. **Una ausencia no se clasifica como un valor** (`192-D2`).

**Número que puntúa (UNO): de las 35 filas `NINGUNO`, cuántas NO pertenecen al corpus de concesiones.**
- ✅ **ACIERTO si cae en `[20,35]`** — intervalo de la nominación, conservado.
- 🔴 **Perdible por abajo:** `< 20` ⇒ **sí son concesiones y el lector es insuficiente**; el trabajo
  vuelve al clasificador y no a la pertenencia.
- **Cero red.** **Adjudicado A MANO**, fila por fila, publicando la clase de cada una.
- ⚠️ **No es ciega en parte y se dice:** ver el punto 6 de arriba (bytes y nombres leídos; las dos clases
  ya están en la KB y **se citarán con `fichero:línea`, no se re-anunciarán**).
- **Distribución por clase, declarada de antemano** (`193-D6`): se publica el desglose por clase
  (404 almacenado / parámetros / `NOTICE` / aviso de copyright / manifiesto / `README` / vacío /
  concesión real) **y si una clase pasa del 50 % se dice en el titular.**
- **Controles en la misma corrida** (`189-D1`): **positivo** un cuerpo que la KB ya tiene clasificado
  como concesión real (debe salir PERTENECE) — **verificado antes de usarse** (`Patrón 488`);
  **negativo** una de las filas de 14 B (debe salir NO PERTENECE).

### `195-P4` — Re-verificar los 22 pares heredados con `ls-remote` (nominación 4) 🥇🥇

**Operación:** `git ls-remote <viejo> HEAD` y `git ls-remote <nuevo> HEAD` para los **22** pares de
`correcciones192.tsv`. **HEAD idéntico ⇒ renombrado; HEAD distinto ⇒ NO es renombrado.**
⚠️ **Comprobado antes de sellar (`Patrón 508`) que ningún instrumento del árbol los había verificado por
`ls-remote`:** `grep -ln 'ls-remote' compose/code/p19*/*` devuelve cuatro instrumentos, **los cuatro
sobre OTRAS poblaciones** (`p191-homonimos`, `p191-renombrado`, `p191-urls`, `p192-archivados`);
`verifica192.py` mide **filas de prosa**, no HEAD. **La nominación 4 SÍ está intacta.**
**Número que puntúa (UNO): de los 22, cuántos resultan NO ser renombrados (HEAD distinto).**
- ✅ **ACIERTO si cae en `[0,3]`** — intervalo de la nominación, conservado.
- 🔴 **Perdible por arriba:** `> 3` ⇒ **el mapa de la 192 mezcla renombres con sucesiones**, como ya
  pasó con `apache/ofbiz`, **y las 32 filas de alias que la 194 publicó hay que rehacerlas.**
- **Red: 44 sondas, REPETIDAS ⇒ 88** (`187-D3`). Sin cuota de `gh`.
- **Un par cuyo viejo O nuevo no resuelva se clasifica `NO_RESUELVE` y NO entra en el numerador**
  (`191-P1`, `192-D2`: un no-dato no entra en un vocabulario de valores). **Se publica aparte.**
- **Controles en la misma corrida** (`189-D1`): **positivo** `pytorch/torchrec` vs
  `meta-pytorch/torchrec` (renombrado, HEAD idéntico, verificado por la 194 — **se re-verifica antes de
  usarlo**, `Patrón 488`); **negativo** `valhalla/valhalla` vs `graphhopper/graphhopper` (HEAD distinto).
- **Distribución por miembro (`193-D6`):** el miembro es *un par* y cuenta 1.

### `195-P5` — Des-duplicar los 651 cuerpos por repositorio (nominación 5) 🥇

**Operación:** aplicar `repo()` de **`compose/code/p194-cuerpo/dedup194.py:16`**, **copiado LITERAL**
(`192-D6`, comparado línea a línea antes de leer el veredicto, `193-D5`), a los **651** slugs del corpus.
**Número que puntúa (UNO): repositorios distintos tras des-duplicar los 651.**
- ✅ **ACIERTO si cae en `[560,640]`** — intervalo de la nominación, conservado.
- 🔴 **Perdible por abajo:** `< 560` ⇒ **la duplicación es mayor que la estimada y todo denominador de
  cuerpos de esta KB está inflado** — incluidos los 651 y los 86 que `194-P3` usó.
- 🔴 **Perdible por arriba:** `> 640` ⇒ **la doble convención casi no duplica** y `194-D1` era un caso
  aislado, no una propiedad del corpus.
- **Cero red.**
- **Control positivo Y negativo en la misma corrida, casos escritos a mano** (`194-D1`): los **4 casos**
  del control de `dedup194.py` se conservan **sin tocar** (3 positivos + 1 negativo) **y se añaden 2
  positivos nuevos del corpus real** (`oracle__hospitality-api-docs__main__LICENSE.txt`,
  `visa_trusted-agent-protocol__main__LICENSE.md`), **escritos a mano y verificados con `grep` sobre
  `poblacion195.tsv` antes de usarse** (`Patrón 488`).
- 🔑 **Control de MONOTONÍA dentro del instrumento** (`194-D4`, cláusula nueva de esta pasada):
  **ensanchar el normalizador sólo puede BAJAR el número de repositorios distintos, nunca subirlo.**
  El instrumento corre `repo()` **y** una versión ensanchada, y **aborta si la ensanchada devuelve MÁS**.
- **`Patrón 509`, los cuatro ejes contra la línea base**, declarados antes de medir: **alcance** = los
  651 del corpus entero (la línea base de `194-D1` fueron **39 filas `CLAUSULA`**); **unidad** =
  repositorio; **exclusiones** = ninguna; **fronteras** = las 4 sustituciones de `repo()` sin cambio.
  🔴 **No se publica ninguna comparación temporal contra el «4 repositorios duplicados» de la 194 sin
  decir que su alcance era 39 filas y éste es 651.**
- **Distribución por miembro (`193-D6`):** el miembro es *un slug* y cuenta 1. ⚠️ **Pero un repositorio
  puede dominar el lado DUPLICADO:** se declara que **se publicará el repositorio con más ficheros** y,
  si aporta más del 50 % de los duplicados, **se dice en el titular.**

## Lo que esta pasada responde SIN cota (declarado para no contarlo como acierto)

- **Las ocho consultas mandadas por la rutina se corren enteras**, año **calculado** (`2027`), y se
  sirven como **INTELIGENCIA** por región. **Categórico, no numérico ⇒ no es cota** (`192-D3`).
- **El `grep` previo de cada hallazgo candidato** (`194-P1`) **se mantiene como HÁBITO y no como cota**:
  esta pasada lo convierte en el índice de `195-P1`. **Los descartes se publican.**

## Lo que esta pasada NO vuelve a medir (nominación 6 de la 194, respetada)

- **El canal mandado global como fuente de FILAS** — **0 de 17, quinta pasada**. Las consultas se corren
  porque la rutina las manda; **el cero, si sale, se escribe** en vez de rellenar hasta el mínimo de 5.
- **El ERP/CRM de viaje permisivo** — **quinta pasada**: no existe; el camino es ERP genérico permisivo
  + módulos.
- **El canal regional como fuente de REPOSITORIOS** — cerrado en la 192 y confirmado en la 193 y la 194
  en siete lenguas. **Queda como canal de INTELIGENCIA.**
- **La firma de renombrado como método de DESCUBRIMIENTO** — cerrada en la 192.
- **`Quittio/quittio`** — cerrado en la 194: no es del dominio.
