# Sobre sellado — pasada 197 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> HEAD -- compose/predictions_pasada197.md` = vacío.
> **Serie de ruido #503.**

Regla de sellado heredada (acumulada hasta la 196): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **auditar todo extremo antes del titular** (`184-D3`),
**comprobar con `ls` toda ruta declarada** (`184-D1`), **leer toda cifra de control corriendo el
instrumento viejo** (`185-D2`), **re-correr todo instrumento que cite `fichero:línea`** (`186-D3`),
**una cota nombra UN SOLO número medible que puede salir del lado malo** (`187-D7`, `192-D3`), **toda
sonda de red que alimente un recuento se REPITE** (`187-D3`), **la PRIMERA PIERNA es el DENOMINADOR**
(`Patrón 482`), **todo control negativo va con un POSITIVO en la MISMA corrida** (`189-D1`), **se puntúa
sobre disparos ADJUDICADOS A MANO** (`190-P1`), **todo patrón lleva frontera derecha** (`190-D1`),
**`pgrep -f` antes de cada barrido** (`191-D3`), **`</dev/null` en todo comando de red dentro de un
bucle** (`191-D4`), **`cd "$(git rev-parse --show-toplevel)"` en todo instrumento** (`191-D5`), **un
no-dato NO entra en un vocabulario de valores** (`191-P1`, `192-D2`), **el clasificador de la medida
final es el MISMO que el de la línea base, comparado LÍNEA A LÍNEA** (`192-D6`, `193-D5`), **el
intervalo no se mueve por costumbre** (`192-P1`), **`grep` la KB antes de escribir un defecto o un
hallazgo** (`193-D3`, `Patrón 508`), **toda cota de recuento declara la distribución por miembro**
(`193-D6`), **jamás re-correr un instrumento heredado sobre el `OUT` de su dueño** (`193-D7`), **no
consumir una salida sin `FIN` en su log** (`193-D8`), **un contador nuevo se compara con el de la línea
base en sus CUATRO ejes** (`Patrón 509`), **todo des-duplicador lleva control positivo Y negativo
escritos a mano** (`194-D1`, `194-D4`), **auditar los dos extremos y todo `SIN ENTRADA`/`0`/`ninguno`
ANTES de leer el veredicto, también —sobre todo— cuando el veredicto sale A FAVOR** (`Patrón 516`),
**todo filtro anti-ruido se ancla por los DOS lados (`^…$`)** (`Patrón 517`), **una regla de pertenencia
sellada se prueba contra un POSITIVO antes de aplicarla al corpus** (`195-D1`), **y las tres cláusulas
que compró la 196:**
- **`Patrón 518`:** 🔴 **toda cita `fichero:línea` se verifica por CONTENIDO, no por existencia** — y si
  el fichero PREPENDE, el número de línea **no es una referencia estable** y hay que anclar por texto.
- **`196-D1`:** 🔴 **un control positivo se ESCRIBE A MANO; jamás se toma del dato.** Tomar *«el primer
  miembro que cumple»* importa al control los defectos de la población, y entonces **pasa cuando no
  debía**, que es peor que fallar.
- **`Patrón 520` / `196-D3`:** **una sonda de presencia se redacta con las palabras DEL FICHERO, no con
  las mías, y se corre en ≥ 3 redacciones antes de declarar `SIN ENTRADA`.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

Commit medido: **`2d97824`** (`ls-remote origin refs/heads/main` == HEAD local, verificado).

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO** (el `last_status` de `rotation.json` lo sigue
   escribiendo `retail` en la pasada 89, en inglés, con unidad `pass NN` y targets `make gate`/`make
   accuse` **que aquí no existen**):
   - Unidad **`pasada NNN`**, máxima **196** ⇒ ésta es la **197**.
     `ls compose/predictions_pasada*.md | grep -oE '[0-9]+' | sort -n | tail -1` → `196`
   - Patrones: **secuencia GLOBAL**, máxima **520** ⇒ los nuevos son **521+**.
     `grep -rhoE 'Patrón [0-9]+' --include='*.md' . | grep -oE '[0-9]+' | sort -n | tail -1` → `520`
   - Ids: **`197-Pn`** (cotas), **`197-Dn`** (defectos), **`197-Gn`** (huecos).
   - **Seis ficheros de contenido APENDAN AL FINAL; los dos `trending.md` PREPENDEN** sobre el `##` más
     reciente: **línea 17** en `agents/trending.md`, **línea 16** en `repos/trending.md`
     (`head -20` verificado: el `## 2027-01-02 — pasada 196` está en esas líneas exactas).
   - **`intel/market.md`: CUATRO `###` de región, sin `### Global`.** Contador **ANCLADO**
     (`grep -c '^### North America$'`) → **68**, idéntico en las cuatro; `^### Global$` → **0**
     **y sale con código 1 al contar 0** (`89-D1`). ⚠️ **`Patrón 509`: la forma laxa cuenta otra cosa;
     se declara que se usa la ANCLADA.**
   - **NO hay `Makefile`** (`ls Makefile` → no existe): cualquier `make …` aquí es control fabricado.
   - **Serie de ruido: ancla a la ETIQUETA `Serie de ruido #N`** (`144-D6`). Máximo por etiqueta **#502**.
     🔴 **El campo `travel` de `rotation.json` dice `23` — 479 ids por debajo — y `noise_series_next`
     dice `515`, que es el contador de `retail`.** ⇒ esta pasada publica **#503–#510**, uno por fichero
     de contenido en el orden del prompt; **el sobre comparte id con `agents/top.md` (#503)**.
     **Duodécima pasada que la trampa se evita por no leer el campo a secas.**

2. **Canales de entorno, re-sondados HOY, idénticos a los de la 196** (`139-P7` / `Patrón 305`: **no se
   declara como hallazgo, se cita**):
   ```
   curl -s -o /dev/null -w '%{http_code}'  <raw 200 conocida>  → 200   ✅ canal correcto
   curl -s -o /dev/null -w '%{http_code}'  <raw 404 conocida>  → 404   ✅
   curl -sI <la MISMA url 404> | head -1   → HTTP/1.1 200 Connection Established   🔴 inservible
   git ls-remote https://github.com/valhalla/valhalla HEAD → 1a1a072e38e8  ✅ no gasta cuota de gh
   gh api repos/valhalla/valhalla → 403 "GitHub access ... is not enabled for this session"
   ```
   🔴 **Decimoctava pasada con `curl -sI` inservible, y la rutina manda EXACTAMENTE ese comando para
   «verificar cada URL».** Se usa `-o /dev/null -w '%{http_code}'`.

3. **Poblaciones medidas antes de sellar** (`Patrón 443`), con el comando al lado (`183-D6`):
   - **Índice de entidades de la 195: 5.081 filas** — `SLUG` **4.337**, `CIFRA` **712**, `NORMA` **32**
     (`awk -F'\t' 'NR>1{print $1}' compose/code/p195-indice/entidades195.tsv | sort | uniq -c`).
   - **Línea base de `197-P1`: 722 loci rotos de 5.081**, reproducida HOY con
     `compose/code/p197-ancla/integridad197.py`, **copia LITERAL de `integridad196.py`** (`diff` VACÍO,
     publicado, `193-D7`) y **`FIN` leído en el log** (`193-D8`). **Sale idéntica: 657 `SLUG` + 61
     `CIFRA` + 4 `NORMA`.**
   - **Denominador de `197-P3`: 571 repositorios** (`wc -l compose/code/p195-cuerpo/dedup651_195.tsv`
     → 572 − 1 cabecera).
   - **Denominador de `197-P4`: 30 instrumentos EJECUTABLES** de las pasadas 190–196 que nombran un
     control (`grep -lE 'CTL\+|control positivo|CONTROL|POSITIVO' compose/code/p19[0-6]-*/*.py
     compose/code/p19[0-6]-*/*.sh | wc -l` → `30`). ⚠️ **El `grep` de la nominación (`p19*/*`, sin
     extensión) devuelve 51 porque admite `.log`, `.tsv` y `.json`, que son SALIDAS y no instrumentos.
     Se declara el denominador 30 y por qué, antes de medir** (`196-G2` fue exactamente esto en la 195).
   - **Línea base de `197-P5`: 142 filas de MAPA, 7 filas HUÉRFANAS, 4 grupos, 5 filas con el mismo slug
     a ambos lados**, leídas del log de la 196 (`compose/code/p196-huerfanas/baseline196.log`, con `FIN`).
   - **Denominador de `197-P6`: 73** citas EVALUABLES de prosa hacia los dos ficheros que PREPENDEN, de
     **116** citas hacia ellos y **936** citas `fichero:línea` escritas a mano en los ocho ficheros de
     contenido (`compose/code/p197-citas/poblacion_citas197.py` y `evaluables197.py`, ambos con `FIN`).

4. 🔴🔴🔴 **`197-G1` — LOS 722 NO SON UN DESFASE: SON UN TECHO. Medido HOY, cero red, antes de sellar.**

   La 196 publicó *«el reparto por fichero es una frontera, no un reparto: `agents/trending.md` 400,
   `repos/trending.md` 322, los otros seis CERO»*. **Lo que no publicó es el DENOMINADOR por fichero**, y
   con él la frase cambia de significado (`compose/code/p197-ancla/reparto197.py`, con `FIN`):

   | Fichero | loci del índice | rotos | % | Veredicto |
   |---|---|---|---|---|
   | `agents/top.md` | 1.661 | 0 | 0,0 % | limpio |
   | `repos/foundations.md` | 1.002 | 0 | 0,0 % | limpio |
   | `intel/market.md` | 867 | 0 | 0,0 % | limpio |
   | `intel/trends.md` | 453 | 0 | 0,0 % | limpio |
   | **`agents/trending.md`** | **400** | **400** | **100,0 %** | 🔴 **SATURADO** |
   | **`repos/trending.md`** | **322** | **322** | **100,0 %** | 🔴 **SATURADO** |
   | `compose/patterns.md` | 204 | 0 | 0,0 % | limpio |
   | `verticals/solutions.md` | 172 | 0 | 0,0 % | limpio |

   ⇒ **No es que 722 loci se hayan desfasado: es que los DOS ficheros que prependen tienen el 100 % de
   sus loci rotos y los otros seis el 0 %.** 🔑 **Y de ahí sale la consecuencia que nadie ha escrito:
   722 es el MÁXIMO que esa métrica puede dar; prepender otra vez NO puede subirla.** Por eso
   `integridad197.py` devuelve **exactamente 722** hoy, después de que la 196 prependiera ~73 líneas más
   en cada uno de esos dos ficheros: **un locus roto no se rompe más.**
   ⚖️ **La métrica de la 196 está saturada, así que no puede detectar si el problema empeora** — sólo
   puede detectar que se arregla, que es justo lo que `197-P1` le pide. **Se declara antes de sellar
   para que el 722 de la línea base no se lea como una medida de magnitud.**

5. 🔴 **`197-G2` — el `README.md` vuelve a estar caduco, y es la MISMA nominación que la 190 cerró.**
   Medido: **el bloque de estado más reciente es el de la pasada 191** y **las pasadas 192, 193, 194,
   195 y 196 no prependieron ninguno** (`for p in 192 193 194 195 196; do grep -q "^## Estado al
   .*(pasada $p)" README.md; done` → las cinco AUSENTES) ⇒ **5 pasadas de desfase.**
   🔑 **La 190 lo encontró a 46 pasadas, lo arregló y lo nominó; la 191 midió «0 pasadas» y lo mantuvo;
   y en cuanto dejó de estar en la lista de nominaciones volvió a caducar.** ⇒ **Un arreglo que depende
   de que alguien lo recuerde no es un arreglo.** **No se puntúa** (defecto de pasadas anteriores, no
   cota de ésta); **se corrige en esta pasada prependiendo el bloque de la 197.**

6. 🔴 **`197-G3` — la rotación, DECIMOSÉPTIMA pasada consecutiva de `travel`.** Medido hoy:
   `git show FETCH_HEAD:rotation.json` sobre `origin/main` de `globant-kb` → **`next: 6`,
   `last_updated: 2026-12-28`, `last_industry: retail`**, sin cambio desde la 181.
   `git ls-remote --heads origin 'refs/heads/claude/*' | wc -l` → **3.457**, el mismo número que midió
   la 196 **porque la rama de esta sesión aún no tiene nada empujado.** Rama de esta sesión:
   **`claude/ecstatic-mccarthy-xemuh8`**, distinta de `mwg5lw` (196), `g3fsn0` (195), `z1gobw` (194),
   `tzmu15` (193) y `tm9heo` (192) ⇒ **sexta confirmación de que cada sesión recibe una rama nueva.**
   **No se puntúa** (observación de entorno, no falsable por esta pasada).

## Las seis cotas

### `197-P1` — Reconstruir el índice anclando por CONTENIDO (nominación 1) 🥇🥇🥇

**Operación:** reconstruir el índice de entidades emitiendo, además del número de línea, un **ANCLA DE
TEXTO** (fragmento citado de la línea), y re-correr el comprobador de integridad sobre el índice nuevo.
**Número que puntúa (UNO): cuántos loci del índice nuevo NO contienen su entidad.**
- ✅ **ACIERTO si cae en `[0,20]`** — **el intervalo de la nominación, CONSERVADO** (`192-P1`).
- 🔴 **Perdible por arriba:** `> 20` ⇒ **el prepend no era la única causa**, hay una segunda, y el
  índice no es reparable reconstruyéndolo.
- **Cero red.**
- **COMPARATIVA SELLADA** (`Patrón 443`) con los cuatro ejes de `Patrón 509` declarados: contra los
  **722 de 5.081** de la línea base. **Alcance:** las mismas 8 rutas de contenido. **Unidad:** un locus
  de entidad, igual. **Exclusiones:** ninguna, igual. **Fronteras:** la línea base ancla por NÚMERO, la
  medida nueva por CONTENIDO ⇒ **es una CORRECCIÓN del mismo número, no una serie.**
- **Controles ESCRITOS A MANO en la misma corrida** (`189-D1`, `196-D1`: **el positivo NO se toma del
  dato**): **positivo** una entidad escrita a mano cuyo texto SÍ está en la línea que se le asigna
  (debe dar OK); **negativo** una entidad escrita a mano cuyo texto NO está en ninguna parte del fichero
  (debe dar NO_CONTIENE). **Los dos se escriben en el instrumento, no se eligen de la población.**
- 🔴 **`Patrón 516`:** se auditan **los dos extremos** —los loci que queden rotos Y una muestra de los
  que salgan OK— **también si el veredicto sale a favor**, y se publican 5 de cada clase.
- **Distribución por miembro** (`193-D6`): el miembro es *un locus* y cuenta 1. **Se publica el desglose
  por fichero y por clase (`SLUG`/`CIFRA`/`NORMA`)**; si un fichero aporta > 50 % del numerador **se
  dice en el titular.**

### `197-P2` — Dar POLARIDAD al índice por la CELDA DE VEREDICTO (nominación 2) 🥇🥇🥇

**Operación:** sobre las **4.337** filas `SLUG`, adjudicar polaridad leyendo **la celda de veredicto /
causa de la fila de tabla** donde vive la cita (no por co-ocurrencia de línea, que `196-D2` ya midió y
REFUTÓ con precisión 1 de 18).
**Número que puntúa (UNO): de los 4.337, cuántos reciben polaridad NO VACÍA por esa vía.**
- ✅ **ACIERTO si cae en `[2.000,3.800]`** — **el intervalo de la nominación, CONSERVADO** (`192-P1`).
- 🔴 **Perdible por abajo:** `< 2.000` ⇒ **la mayoría de las citas de slug no están en tabla con
  veredicto** y la polaridad no es recuperable por estructura.
- 🔴 **Perdible por arriba:** `> 3.800` (de 4.337) ⇒ **casi todo tiene veredicto y la cota era floja**;
  lo que falta entonces no es extraer la polaridad sino **decidir cuál de los veredictos manda** cuando
  un slug aparece con varios.
- **Cero red.**
- 🔴 **Dependencia declarada:** esta cota se corre sobre el índice RECONSTRUIDO de `197-P1`, **cuyos
  loci de los dos ficheros que prependen están rotos al 100 %** (`197-G1`). **Si `197-P1` sale mal, el
  numerador de `197-P2` hereda el defecto y se dice en el titular, no se publica como medida limpia.**
- **Controles ESCRITOS A MANO en la misma corrida** (`189-D1`, `196-D1`): **positivo** una fila escrita
  a mano con columna `Veredicto` rellena (debe dar polaridad no vacía); **negativo** una fila de prosa
  sin tabla (debe dar polaridad VACÍA).
- **Distribución por valor de polaridad** (`193-D6`): se publica el desglose; **si un solo valor pasa
  del 50 % se dice en el titular.**

### `197-P3` — Sacar el ANDAMIAJE del corpus de cuerpos (nominación 3) 🥇🥇

**Operación:** excluir por **regla de pertenencia explícita** los **7** miembros de andamiaje nombrados
por la 196 (`CTRL_odoo_odoo__20.0__LICENSE`, `CTRL_valhalla_valhalla__master__LICENSE.md`,
`CTRL_OpenCPN_OpenCPN__master__data_license.txt`, `ARB_odoo_odoo__master__README.md`,
`ARB_nvaccess_nvda__master__readme.md`, `t2`, `tmp`) y re-des-duplicar.
**Número que puntúa (UNO): cuántos repositorios quedan tras la exclusión.**
- ✅ **ACIERTO si cae en `[560,564]`** — **el intervalo de la nominación, CONSERVADO** (`192-P1`).
- 🔴 **Perdible por abajo:** `< 560` ⇒ **hay más andamiaje del hallado** y la lista de 7 estaba
  incompleta.
- 🔴 **Perdible por arriba:** `> 564` ⇒ **`repo()` colapsa algo que yo creía distinto** y el
  des-duplicador, no el corpus, es lo que hay que arreglar.
- ⚠️ **Los ficheros NO se borran: el corpus es histórico.** Se excluyen por regla.
- **Cero red.**
- **La regla se prueba contra un POSITIVO ESCRITO A MANO antes de aplicarla** (`195-D1`, `196-D1`):
  **positivo** `odoo_odoo__20.0__LICENSE` (sin prefijo de control: **debe SOBREVIVIR** a la exclusión);
  **negativo** `CTRL_odoo_odoo__20.0__LICENSE` (**debe ser excluido**). 🔑 **Son el mismo repositorio con
  y sin prefijo: es el par que distingue «excluir andamiaje» de «excluir `odoo`».**
- **Distribución por causa** (`193-D6`): se publica cuántos salen por prefijo `CTRL_`, cuántos por
  `ARB_` y cuántos por no tener separador.

### `197-P4` — ¿Cuántos controles positivos se TOMARON DEL DATO? (nominación 4) 🥇

**Operación:** auditar **a mano** los **30** instrumentos ejecutables de las pasadas 190–196 que nombran
un control, y clasificar su control positivo en **ESCRITO A MANO** o **TOMADO DEL DATO**.
🔴 **Regla de pertenencia, escrita ANTES de adjudicar y probada contra un POSITIVO** (`195-D1`): un
control positivo está **`TOMADO_DEL_DATO`** si y sólo si **su identidad la elige el código en tiempo de
ejecución a partir de la población** — *«el primer miembro que cumple»*, un `next(...)`, un `[0]` sobre
una lista filtrada, un `sort | head -1`. **Está `ESCRITO_A_MANO` si su identidad es un literal en el
fuente**, aunque luego se busque en la población para verificarlo (`Patrón 488` manda justamente eso).
**Número que puntúa (UNO): de los 30, cuántos resultan `TOMADO_DEL_DATO`.**
- ✅ **ACIERTO si cae en `[3,15]`** — **el intervalo de la nominación, CONSERVADO** (`192-P1`).
- 🔴 **Perdible por abajo:** `< 3` ⇒ **`196-D1` es un desliz aislado y no una costumbre**, y la cláusula
  nueva de la 196 no hacía falta.
- 🔴 **Perdible por arriba:** `> 15` ⇒ **la MAYORÍA de los controles positivos de esta KB heredan los
  defectos de su población**, y entonces **ningún control positivo de las pasadas 190–196 vale como
  prueba** hasta re-auditarlo.
- **Cero red.** **Adjudicado A MANO** (`190-P1`), los 30, **publicando la clase y la línea de cada uno,
  incluidos los que salgan limpios** (`Patrón 516`).
- ⚠️ **NO ES CIEGA DEL TODO Y SE DICE:** **`196-D1` ya establece que `sujeto196.py` tomó su CTL+ del
  dato.** Ese instrumento está en la población de 30 ⇒ **el numerador empieza en 1 y se declara aquí.**
- **Distribución por pasada** (`193-D6`): se publica el desglose por pasada; **si una sola pasada aporta
  más del 50 % del numerador se dice en el titular.**

### `197-P5` — Arreglar la MÉTRICA de huérfanas, no las filas (nominación 6) 🥇🥇

**Operación:** añadir a `verifica192.py` la **prueba de catálogo que su propia cabecera declara y su
código no implementa** (hoy sólo comprueba `ln.startswith("|")`): una fila es de **CATÁLOGO** sólo si la
cabecera de su tabla **no** tiene columna de `Veredicto`/`Causa`/`Significa`.
**Número que puntúa (UNO): cuántos GRUPOS huérfanos quedan tras añadir la prueba.**
- ✅ **ACIERTO si `= 0`.**
- 🔴 **Perdible por arriba:** `> 0` ⇒ **la prueba de catálogo no explica todas las huérfanas**, hay una
  segunda causa y `196-P1` clasificó la nominación 3 de la 195 como `PREMISA_FALSA` antes de tiempo.
- 🔴 **GUARDIA SELLADA, y es la pierna que hace que la cota no sea gratis:** el instrumento **aborta y la
  cota se da por REFUTADA** si las filas de **MAPA** dejan de ser **142**. **Bajar las huérfanas a 0
  rompiendo el pareado sería mover la portería**, y por eso el 142 se comprueba en la misma corrida.
- **Cero red.**
- **COMPARATIVA SELLADA** (`Patrón 509`): contra **7 filas huérfanas / 4 grupos / 142 MAPA** de la línea
  base de la 196. **Alcance, unidad y exclusiones idénticos; frontera:** se añade una prueba. ⇒
  **CORRECCIÓN del mismo número.**
- **Controles ESCRITOS A MANO en la misma corrida** (`189-D1`, `196-D1`): **positivo** una fila escrita a
  mano bajo una cabecera SIN columna de veredicto (debe contar como CATÁLOGO); **negativo** una fila
  escrita a mano bajo `| Grafía | raw | refs | search | Veredicto |` (debe NO contar).
- **Distribución** (`193-D6`): se publica qué grupo cae por qué cabecera, los cuatro.

### `197-P6` — Las citas de PROSA hacia los ficheros que prependen 🥇🥇🥇 (cota NUEVA, intervalo propio)

🔑 **`Patrón 518` se midió sobre el ÍNDICE, que lo escribe una máquina. Esta cota lo mide sobre la PROSA
PUBLICADA, que la escribe el curador a mano, y nadie lo ha preguntado nunca.** Población medida antes de
sellar: **936** citas `fichero:línea` escritas a mano en los ocho ficheros de contenido, de las cuales
**116** apuntan a uno de los dos que PREPENDEN y **73** son EVALUABLES.

**Operación:** para cada cita `F:N` escrita en la línea `L` del fichero `O`, extraer los tokens citados
en `L` (texto entre acentos graves o entre `«»`, descartando el propio `fichero:línea` y los ids de
cota/patrón) y comprobar si **alguno** aparece en la línea `N` de `F`.
- **`SOPORTADA`**: al menos un token aparece. **`NO_SOPORTADA`**: ninguno aparece.
- **`NO_EVALUABLE`**: `L` no tiene ningún token extraíble ⇒ **no entra en el numerador ni en el
  denominador** (`191-P1`, `192-D2`: un no-dato no entra en un vocabulario de valores). **Son 43 y se
  publican aparte.**

**Número que puntúa (UNO): de las 73 evaluables hacia los dos ficheros que PREPENDEN, cuántas son
`NO_SOPORTADA`.**
- ✅ **ACIERTO si cae en `[30,70]`.**
- 🔴 **Perdible por abajo:** `< 30` ⇒ **el desfase del prepend NO alcanza a la prosa escrita a mano**, y
  `Patrón 518` se queda confinado al índice de máquina: el curador, al citar, acierta.
- 🔴 **Perdible por arriba:** `> 70` (de 73) ⇒ **el canal de prosa está tan saturado como el índice**, y
  entonces **ninguna de las 116 citas de esta KB hacia `agents/trending.md` o `repos/trending.md` vale
  como referencia**, incluidas las que esta misma pasada está a punto de escribir.
- **Cero red.**
- **COMPARATIVA SELLADA, y va DENTRO de la misma corrida** (`Patrón 443`, `Patrón 509`): las **537**
  citas evaluables hacia los **seis ficheros que APENDAN**. **Alcance:** los mismos 8 ficheros.
  **Unidad:** una cita, igual. **Exclusiones:** las `NO_EVALUABLE`, igual en los dos grupos.
  **Frontera:** la convención del fichero citado (prepende / apenda). 🔑 **Es el control que decide si
  lo que se mide es el PREPEND o simplemente un extractor de tokens malo:** si los dos grupos salen
  igual de rotos, **el instrumento es el defecto y se publica como tal, no como hallazgo.**
- **Controles ESCRITOS A MANO en la misma corrida** (`189-D1`, `196-D1`): **positivo** un par
  `(línea con token, línea citada que lo contiene)` escrito a mano (debe dar `SOPORTADA`); **negativo**
  un par escrito a mano cuyo token no está en la línea citada (debe dar `NO_SOPORTADA`).
- 🔴 **`Patrón 517`:** el extractor de tokens se ancla por los dos lados y lleva **control de
  monotonía**: **ensanchar lo que cuenta como token sólo puede BAJAR las `NO_SOPORTADA`**; el
  instrumento **aborta si la versión ensanchada devuelve MÁS.**
- **Distribución por fichero citado y por fichero citante** (`193-D6`); **si un citante aporta > 50 %
  del numerador se dice en el titular.**

## Lo que esta pasada responde SIN cota (declarado para no contarlo como acierto)

- **Las ocho consultas mandadas por la rutina se corren enteras**, año **calculado** (`2027`), y se
  sirven como **INTELIGENCIA** por región, **incluidas las regiones que devuelvan nada: un hueco
  informado se escribe** (`192-D3`: categórico, no numérico ⇒ no es cota).
- **El `grep` previo de cada hallazgo candidato contra `compose/INDICE.md`** se mantiene como **HÁBITO**
  (`194-P1`, `Patrón 508`), **con ≥ 3 redacciones y con las palabras DEL FICHERO** (`Patrón 520`).
  **Los descartes se publican con `fichero:línea`.**
- **El `README.md` se pone al día** (`197-G2`). **No es cota: es una corrección.**

## Lo que esta pasada NO vuelve a medir (nominación 5 de la 196, respetada)

- **El canal mandado global como fuente de FILAS** — **0, séptima pasada**; como fuente de
  **REPOSITORIOS**, **0 de 11 nuevos**; como fuente de **HECHOS**, **1 de 20** (`Patrón 515`). Las
  consultas se corren porque la rutina las manda; **el cero, si sale, se escribe** en vez de rellenar
  hasta el mínimo de 5.
- **El ERP/CRM de viaje permisivo** — **octava pasada**: no existe; el camino es ERP genérico permisivo
  + módulos.
- **El canal regional como fuente de REPOSITORIOS** — cerrado en la 192, confirmado en 193/194/195/196.
  **Queda como canal de INTELIGENCIA.**
- **La firma de renombrado como método de DESCUBRIMIENTO** — cerrada en la 192.
- **Los 79 `SIN DATO`** — cerrado en la 195, `0 de 79` medido dos veces.
- **La franja *source-available* en el catálogo** — 🔴 **CERRADA en la 196:** los 11 ya están marcados
  (2–8 filas cada uno) y `adjudica182.tsv` adjudicó 9 a mano en la pasada 182.
- **`Quittio/quittio`** — cerrado en la 194: no es del dominio.
